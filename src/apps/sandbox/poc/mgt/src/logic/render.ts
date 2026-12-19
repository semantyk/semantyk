import {
  Discard, Fn, If, abs, and, div, float, floor, instanceIndex, length, max, mix, mod,
  positionGeometry, screenUV, smoothstep, step, uniform, vec3,
} from "three/tsl";
import * as THREE from "three/webgpu";
import { LA, LB } from "../data/visual";
import { add, cross, dot, mul, orth, unit, type Vec } from "./algebra";
import { DIST, distVista, fovPerspectiva, nearVista, R0, rot, type Camara } from "./camara";
import type { EsferaVista, FlechaVista } from "./escena";
import {
  cuentaVentana, DOT, LUZ_FINO, LUZ_MEDIO, LUZ_UNIDAD_GRUESO, uniformsReticula, type CamReticula,
} from "./reticula";

type TrazoVista = { pts: Vec[]; col: string; op: number; dotted?: boolean };
type MarcaVista = { x: number; y: number; r: number; col: string; op: number; fill?: boolean; w?: number };
type Cuadro = {
  S?: EsferaVista[]; A?: FlechaVista[]; trazos?: TrazoVista[]; marcas?: MarcaVista[];
  reticula?: { d: number; al: number; cam: CamReticula } | null; wire?: string;
};
type TintaLlena = (col: string, fuerza: number) => THREE.Color;

function canales(col: string) {
  const hex = col.match(/^#([0-9a-f]{3}|[0-9a-f]{6})$/i);
  if (hex) {
    const h = hex[1].length === 3 ? hex[1].split("").map((c) => c + c).join("") : hex[1];
    return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)] as const;
  }
  const rgb = col.match(/rgba?\(\s*([0-9.]+)\s*[, ]\s*([0-9.]+)\s*[, ]\s*([0-9.]+)/);
  return rgb ? ([Number(rgb[1]), Number(rgb[2]), Number(rgb[3])] as const) : ([0, 0, 0] as const);
}

function tinta(col: string) {
  const corte = col.match(/\/\s*([0-9.]+%?)\s*\)/);
  const a = !corte ? 1 : corte[1].endsWith("%") ? parseFloat(corte[1]) / 100 : parseFloat(corte[1]);
  const rgb = corte ? col.replace(/\/\s*[0-9.]+%?\s*\)/, ")").replace(/^rgba/i, "rgb") : col;
  const color = new THREE.Color();
  try { color.setStyle(rgb); } catch { color.set("#ffffff"); }
  return { color, alpha: Number.isFinite(a) ? a : 1 };
}

function tintaLlena(col: string, fuerza: number) {
  const estilo = getComputedStyle(document.documentElement);
  const paso = estilo.getPropertyValue("--paso").trim();
  const unidad = paso.endsWith("%") ? parseFloat(paso) / 100 : Number(paso);
  const nivel = Number.isFinite(unidad) && unidad > 0 ? unidad * LUZ_UNIDAD_GRUESO : 0.64;
  const k = Math.max(0, Math.min(1, (Number.isFinite(fuerza) ? fuerza : 1) * nivel));
  const fondo = canales(estilo.getPropertyValue("--bg").trim() || "#000000");
  const tintaRgb = canales(col);
  const color = new THREE.Color();
  color.setStyle(`rgb(${fondo.map((c, i) => Math.round(c * (1 - k) + tintaRgb[i] * k)).join(", ")})`);
  return color;
}

function vaciar(g: THREE.Group, keep?: THREE.BufferGeometry) {
  while (g.children.length) {
    const child = g.children[g.children.length - 1];
    g.remove(child);
    if (!(child instanceof THREE.Mesh || child instanceof THREE.Line)) continue;
    if (child instanceof THREE.InstancedMesh) child.dispose();
    if (child.geometry !== keep) child.geometry.dispose();
    const mat = child.material;
    if (Array.isArray(mat)) mat.forEach((m) => m.dispose());
    else mat.dispose();
  }
}

function arrowMesh(A4: FlechaVista[], cam: Camara) {
  const positions: number[] = [];
  const normals: number[] = [];
  const n = 48;
  for (const { c, a, L, hl, rh, rs } of A4) {
    const ax = [[1, 0, 0], [0, 1, 0], [0, 0, 1]].sort((x, y) => Math.abs(dot(x, a)) - Math.abs(dot(y, a)))[0];
    const e2 = unit(orth(ax, [a]));
    const e1 = cross(e2, a);
    const P = (t: number, r: number, th: number) =>
      add(add(c, a, t), add(mul(e1, r * Math.cos(th)), e2, r * Math.sin(th)));
    const R_ = (th: number) => add(mul(e1, Math.cos(th)), e2, Math.sin(th));
    const push = (p: Vec, m: Vec) => { positions.push(...rot(cam, p)); normals.push(...rot(cam, m)); };
    const k = Math.hypot(hl, rh);
    for (let i = 0; i < n; i++) {
      const t1 = (2 * Math.PI * i) / n, t2 = (2 * Math.PI * (i + 1)) / n;
      const r1 = R_(t1), r2 = R_(t2), na = mul(a, -1);
      const a1 = P(0, rs, t1), a2 = P(0, rs, t2), b1 = P(L - hl, rs, t1), b2 = P(L - hl, rs, t2);
      push(a1, r1); push(a2, r2); push(b2, r2); push(a1, r1); push(b2, r2); push(b1, r1);
      push(c, na); push(a2, na); push(a1, na);
      const c1 = P(L - hl, rh, t1), c2 = P(L - hl, rh, t2);
      push(b1, na); push(b2, na); push(c2, na); push(b1, na); push(c2, na); push(c1, na);
      const m1 = mul(add(mul(r1, hl), a, rh), 1 / k);
      const m2 = mul(add(mul(r2, hl), a, rh), 1 / k);
      const mt = unit(add(m1, m2));
      const tp = add(c, a, L);
      push(c1, m1); push(c2, m2); push(tp, mt);
    }
  }
  return { positions, normals };
}

function creaEscenaGpu(mundo: THREE.Group, trazos: THREE.Group) {
  const sphereGeo = new THREE.SphereGeometry(1, 48, 32);
  const matriz = new THREE.Matrix4();
  const punto = new THREE.CircleGeometry(1, 12).rotateX(Math.PI / 2);

  const pintarMundo = (S: EsferaVista[], A: FlechaVista[], cam: Camara) => {
    vaciar(mundo, sphereGeo);
    for (const s of S) {
      const { color, alpha } = tinta(s.col);
      const mesh = new THREE.Mesh(sphereGeo, new THREE.MeshLambertMaterial({
        color, transparent: true, opacity: (s.a ?? 1) * alpha, depthWrite: false,
      }));
      mesh.position.set(s.C[0], s.C[1], s.C[2]);
      mesh.scale.setScalar(s.r);
      mundo.add(mesh);
    }
    for (const flecha of A) {
      const { color, alpha } = tinta(flecha.col);
      const { positions, normals } = arrowMesh([flecha], cam);
      const geo = new THREE.BufferGeometry();
      geo.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
      geo.setAttribute("normal", new THREE.Float32BufferAttribute(normals, 3));
      mundo.add(new THREE.Mesh(geo, new THREE.MeshLambertMaterial({
        color, transparent: true, opacity: (flecha.op ?? 1) * alpha, depthWrite: false, side: THREE.DoubleSide,
      })));
    }
  };

  const pintarTrazos = (lista: TrazoVista[], cam: Camara) => {
    vaciar(trazos, punto);
    const radio = 1.6 / R0(cam);
    for (const t of lista) {
      if (t.pts.length < 2 || !(t.op > 0)) continue;
      const { color, alpha } = tinta(t.col);
      const estilo = { color, transparent: true, opacity: t.op * alpha, depthWrite: false };
      if (t.dotted) {
        const discos = new THREE.InstancedMesh(punto, new THREE.MeshBasicMaterial({ ...estilo, side: THREE.DoubleSide }), t.pts.length);
        matriz.makeScale(radio, radio, radio);
        t.pts.forEach(([x, y, z], i) => discos.setMatrixAt(i, matriz.setPosition(x, y, z)));
        discos.instanceMatrix.needsUpdate = true;
        trazos.add(discos);
      } else {
        const geo = new THREE.BufferGeometry();
        geo.setAttribute("position", new THREE.Float32BufferAttribute(t.pts.flat(), 3));
        trazos.add(new THREE.Line(geo, new THREE.LineBasicMaterial(estilo)));
      }
    }
  };

  return {
    pintarMundo, pintarTrazos,
    dispose() { vaciar(mundo, sphereGeo); vaciar(trazos, punto); punto.dispose(); sphereGeo.dispose(); },
  };
}

function creaMarcasGpu(marcas: THREE.Group) {
  const matriz = new THREE.Matrix4();
  const circulo = new THREE.CircleGeometry(1, 24);
  const anillo = new THREE.BufferGeometry().setFromPoints(new THREE.EllipseCurve(0, 0, 1, 1, 0, Math.PI * 2).getPoints(48));
  const crearMarca = (relleno: boolean, n: number) => {
    const estilo = { transparent: true, depthWrite: false };
    return relleno
      ? new THREE.InstancedMesh(circulo, new THREE.MeshBasicMaterial({ ...estilo, side: THREE.DoubleSide }), n)
      : new THREE.Line(anillo, new THREE.LineBasicMaterial(estilo));
  };
  const lotes = marcas.children as ReturnType<typeof crearMarca>[];
  const recortaMarcas = (cantidad: number) => {
    while (lotes.length > cantidad) {
      const grupo = lotes[lotes.length - 1];
      if (grupo instanceof THREE.InstancedMesh) grupo.dispose();
      grupo.material.dispose();
      marcas.remove(grupo);
    }
  };
  const pintarMarcas = (lista: MarcaVista[]) => {
    let usados = 0;
    for (let i = 0; i < lista.length; ) {
      const m = lista[i++];
      if (!(m.op > 0)) continue;
      const inicio = i - 1;
      while (m.fill && lista[i]?.fill && lista[i].col === m.col && lista[i].op === m.op) i++;
      const n = i - inicio;
      let grupo = lotes[usados];
      const reutilizable = grupo instanceof THREE.InstancedMesh
        ? m.fill && grupo.instanceMatrix.count >= n
        : grupo && !m.fill;
      if (!reutilizable) { recortaMarcas(usados); grupo = crearMarca(!!m.fill, n); marcas.add(grupo); }
      grupo.renderOrder = usados++;
      const { color, alpha } = tinta(m.col);
      grupo.material.color.copy(color);
      grupo.material.opacity = m.op * alpha;
      if (grupo instanceof THREE.InstancedMesh) {
        grupo.count = n;
        grupo.frustumCulled = false;
        for (let j = 0; j < n; j++) {
          const { x, y, r } = lista[inicio + j];
          grupo.setMatrixAt(j, matriz.makeScale(r, r, 1).setPosition(x, y, 0));
        }
        grupo.instanceMatrix.needsUpdate = true;
      } else {
        grupo.position.set(m.x, m.y, 0);
        grupo.scale.setScalar(m.r);
      }
    }
    recortaMarcas(usados);
  };
  return { pintarMarcas, dispose() { pintarMarcas([]); anillo.dispose(); circulo.dispose(); } };
}

function creaReticulaGpu(reticula: THREE.Group, canvas: HTMLCanvasElement, tinta: TintaLlena) {
  const esfera = new THREE.SphereGeometry(1, 8, 6);
  const CAP = 65536;
  const u = {
    centro: uniform(new THREE.Vector3()), eje: uniform(new THREE.Vector3(0, 1, 0)),
    near: uniform(1), far: uniform(2), fade: uniform(1), dim: uniform(3), modo: uniform(3),
    d: uniform(1), focal: uniform(0),
    grueso: uniform(new THREE.Color()), medio: uniform(new THREE.Color()), fino: uniform(new THREE.Color()),
    x: uniform(new THREE.Vector3(1, 0, 0)), y: uniform(new THREE.Vector3(0, 1, 0)), z: uniform(new THREE.Vector3(0, 0, 1)),
    i0: uniform(0), j0: uniform(0), k0: uniform(0), ni: uniform(1), nj: uniform(1), u: uniform(1),
    zx: uniform(1), zy: uniform(1), zz: uniform(1), r: uniform(1), dc: uniform(8), nearV: uniform(0.05), clip: uniform(0.05),
  };

  const celda = () => {
    const id = float(instanceIndex);
    const ni = max(u.ni, float(1)), nj = max(u.nj, float(1));
    const i = u.i0.add(mod(id, ni));
    const j = u.j0.add(mod(floor(div(id, ni)), nj));
    const k = u.k0.add(floor(div(id, ni.mul(nj))));
    return { i, j, k, centro: vec3(i.mul(u.u).mul(u.zx), j.mul(u.u).mul(u.zy), k.mul(u.u).mul(u.zz)) };
  };
  const enMalla = (i: ReturnType<typeof float>, j: ReturnType<typeof float>, k: ReturnType<typeof float>, paso: number) => {
    const p = float(paso);
    const ok = (n: ReturnType<typeof float>) => float(1).sub(step(0.5, mod(mod(n, p).add(p), p)));
    const cuerpo = ok(i).mul(mix(float(1), ok(j), step(2.5, u.dim))).mul(mix(float(1), ok(k), step(1.5, u.dim))).mul(step(0.5, u.dim));
    return max(cuerpo, float(1).sub(step(0.5, u.dim)));
  };
  const profundidad = (centro: ReturnType<typeof vec3>) =>
    u.x.y.mul(centro.x).add(u.y.y.mul(centro.y)).add(u.z.y.mul(centro.z));

  const muestra = celda();
  const delta = muestra.centro.sub(u.centro);
  const along = delta.dot(u.eje);
  const dist = length(delta.sub(u.eje.mul(along))).mul(step(2.5, u.modo))
    .add(length(vec3(delta.x, float(0), delta.z)).mul(step(1.5, u.modo)).mul(float(1).sub(step(2.5, u.modo))))
    .add(abs(delta.x).mul(step(0.5, u.modo)).mul(float(1).sub(step(1.5, u.modo))));
  const fog = float(1).sub(smoothstep(u.near, u.far, dist));
  const e4 = enMalla(muestra.i, muestra.j, muestra.k, 4);
  const e2 = enMalla(muestra.i, muestra.j, muestra.k, 2);
  const prof = profundidad(muestra.centro);
  const tProf = max(prof, float(0)).div(max(u.d, float(1e-30))).min(1);
  const lejos = float(1).sub(mix(float(0.72), float(0.8), u.focal).mul(smoothstep(0, 1, tProf)));
  const su = screenUV.sub(0.5).mul(2);
  const enCentro = float(1).sub(step(0.42, length(su))).mul(float(1).sub(step(u.d.mul(0.55), prof)));
  const alfa = mix(u.fade, float(1), e2).mul(mix(fog, float(1), enCentro)).mul(lejos);
  const tono = mix(u.fino, mix(u.medio, u.grueso, e4), e2);
  const detras = and(u.focal.greaterThan(0.5), u.dc.add(prof).lessThan(u.clip));

  const mat = new THREE.MeshBasicNodeMaterial({
    transparent: true, side: THREE.DoubleSide, depthTest: false, depthWrite: false,
  });
  mat.positionNode = Fn(() => {
    const { centro } = celda();
    const p = profundidad(centro);
    const escala = mix(u.r, u.r.mul(u.dc).div(max(u.nearV, u.dc.add(p))), u.focal);
    return positionGeometry.mul(float(DOT).div(max(escala, float(1e-30)))).add(centro);
  })();
  mat.colorNode = tono;
  mat.opacityNode = Fn(() => {
    If(alfa.lessThan(0.02).or(detras), () => { Discard(); });
    return alfa;
  })();
  const mesh = new THREE.InstancedMesh(esfera, mat, CAP);
  mesh.frustumCulled = false;
  mesh.count = 0;
  reticula.add(mesh);

  let vistaClave = "", paleta = "", viva = false;
  const vaciarReticula = () => { mesh.count = 0; viva = false; vistaClave = paleta = ""; };

  const ponUniforms = (d: number, cam: CamReticula) => {
    const { L, fog: fogR, ventana, ejes: [zx, zy, zz] } = uniformsReticula(d, cam);
    const X = rot(cam, [1, 0, 0]), Y = rot(cam, [0, 1, 0]), Z = rot(cam, [0, 0, 1]);
    reticula.matrix.makeBasis(new THREE.Vector3(...X), new THREE.Vector3(...Y), new THREE.Vector3(...Z));
    reticula.matrixWorldNeedsUpdate = true;
    u.centro.value.set(...fogR.centro);
    if (fogR.eje) u.eje.value.set(...fogR.eje);
    u.near.value = fogR.near; u.far.value = fogR.far; u.fade.value = L.fade;
    u.dim.value = Math.min(3, Math.max(0, d >= 4 ? 3 : d));
    u.modo.value = d >= 3 ? 3 : Math.max(0, d);
    u.focal.value = cam.focal ? 1 : 0;
    const R = R0({ W: cam.W, H: cam.H, zoom: cam.zoom, d });
    u.d.value = Math.max(cam.W, cam.H) / Math.max(R, Number.MIN_VALUE) / 2;
    u.zx.value = zx; u.zy.value = zy; u.zz.value = zz; u.r.value = R;
    const Dc = distVista({ zoom: cam.zoom, d, focal: cam.focal });
    const near = nearVista({ zoom: cam.zoom, d, focal: cam.focal });
    u.dc.value = Dc; u.nearV.value = near; u.clip.value = Math.min(near * 0.9, Dc * 0.45);
    u.i0.value = ventana.i0; u.j0.value = ventana.j0; u.k0.value = ventana.k0;
    u.ni.value = ventana.ni; u.nj.value = ventana.nj; u.u.value = ventana.u;
    u.x.value.set(...X); u.y.value.set(...Y); u.z.value.set(...Z);
    const n = Math.min(cuentaVentana(ventana), CAP);
    mesh.count = n;
    return n;
  };

  const pintarReticula = (spec: Cuadro["reticula"], wire: string) => {
    if (!spec || !(spec.al > 0)) {
      if (!viva && mesh.count === 0) return false;
      vaciarReticula();
      canvas.dataset.reticula = "0";
      return true;
    }
    const { cam, d, al } = spec;
    const clave = [d, cam.W, cam.H, cam.zoom, cam.panX, cam.panY, cam.yaw, cam.pitch, cam.faz, cam.focal, cam.vis ?? 0.5].join(",");
    const tintaActual = `${wire},${al}`;
    u.grueso.value.copy(tinta(wire, al));
    u.medio.value.copy(tinta(wire, al * LUZ_MEDIO));
    u.fino.value.copy(tinta(wire, al * LUZ_FINO));
    if (!viva || clave !== vistaClave) {
      const n = ponUniforms(d, cam);
      viva = true; vistaClave = clave; paleta = tintaActual;
      canvas.dataset.reticula = String(n);
      return true;
    }
    if (tintaActual === paleta) return false;
    paleta = tintaActual;
    return true;
  };

  return {
    pintarReticula,
    dispose() { vaciarReticula(); esfera.dispose(); mat.dispose(); },
  };
}

const ATTRS_WEBGL: WebGLContextAttributes = { alpha: true, antialias: true, depth: true, stencil: false };

function contextoWebGL2(canvas: HTMLCanvasElement) {
  try { return canvas.getContext("webgl2", ATTRS_WEBGL) ?? canvas.getContext("webgl2"); } catch { return null; }
}

function lienzoDeRepuesto(canvas: HTMLCanvasElement) {
  const nuevo = document.createElement("canvas");
  nuevo.id = canvas.id || "cv";
  nuevo.className = canvas.className;
  canvas.removeAttribute("id");
  canvas.replaceWith(nuevo);
  return nuevo;
}

async function webgpuDisponible() {
  try {
    if (!("gpu" in navigator) || !navigator.gpu) return false;
    return (await navigator.gpu.requestAdapter({ featureLevel: "compatibility" })) != null;
  } catch { return false; }
}

async function arrancaMotor(canvas: HTMLCanvasElement, forceWebGL: boolean, context?: WebGL2RenderingContext) {
  const renderer = new THREE.WebGPURenderer({
    canvas, antialias: true, alpha: true, forceWebGL, ...(context ? { context } : {}),
  } as ConstructorParameters<typeof THREE.WebGPURenderer>[0]);
  await renderer.init();
  return renderer;
}

export async function crearRender(lienzo: HTMLCanvasElement) {
  let canvas = lienzo;
  let renderer: THREE.WebGPURenderer | undefined;
  if (await webgpuDisponible()) {
    try { renderer = await arrancaMotor(canvas, false); }
    catch (error) { console.warn("WebGPU no arrancó; se usa WebGL2.", error); canvas = lienzoDeRepuesto(canvas); }
  }
  if (!renderer) {
    try {
      let gl = contextoWebGL2(canvas);
      if (!gl) { canvas = lienzoDeRepuesto(canvas); gl = contextoWebGL2(canvas); }
      if (!gl) throw new Error("WebGL2 no disponible");
      renderer = await arrancaMotor(canvas, true, gl);
    } catch (error) {
      const detalle = error instanceof Error ? error.message : String(error);
      throw new Error(`No hay WebGPU ni WebGL2. MGT necesita un motor GPU. ${detalle}`);
    }
  }
  renderer.setClearColor(0x000000, 0);
  const { backend } = renderer;
  const motor = "isWebGPUBackend" in backend && backend.isWebGPUBackend ? "webgpu" : "webgl2";
  canvas.dataset.motor = motor;

  const scene = new THREE.Scene();
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.01, 160);
  camera.position.set(0, -40, 0); camera.up.set(0, 0, 1); camera.lookAt(0, 0, 0);
  const focal = new THREE.PerspectiveCamera(40, 1, 0.05, 160);
  focal.position.set(0, -DIST, 0); focal.up.set(0, 0, 1); focal.lookAt(0, 0, 0);
  let vista: THREE.Camera = camera;

  const overlay = new THREE.Scene();
  const cam2 = new THREE.OrthographicCamera(0, 1, 0, 1, -10, 10);
  cam2.position.z = 1;

  const mundo = new THREE.Group(), trazos = new THREE.Group(), marcas = new THREE.Group(), reticula = new THREE.Group();
  reticula.matrixAutoUpdate = false;
  scene.add(mundo, trazos, reticula);
  overlay.add(marcas);
  scene.add(new THREE.AmbientLight(0xffffff, LA));
  const light = new THREE.DirectionalLight(0xffffff, LB);
  light.position.set(0, -1, 0);
  scene.add(light);

  const escenaGpu = creaEscenaGpu(mundo, trazos);
  const marcasGpu = creaMarcasGpu(marcas);
  const reticulaGpu = creaReticulaGpu(reticula, canvas, tintaLlena);

  let tamano = "", proyeccion = "", pendiente = true;
  const resize = (cam: Camara) => {
    const { W: w, H: h, DPR } = cam;
    const dimensiones = `${w},${h},${DPR}`;
    if (tamano !== dimensiones) {
      renderer.setDrawingBufferSize(w, h, DPR);
      tamano = dimensiones;
      cam2.right = w; cam2.bottom = h;
      cam2.updateProjectionMatrix();
      pendiente = true;
    }
    const R = R0(cam);
    const clave = [tamano, R, cam.panX, cam.panY, cam.focal, cam.fov ?? 1, cam.zoom].join(",");
    if (proyeccion === clave) return;
    proyeccion = clave;
    const halfH = h / 2 / R, halfW = w / 2 / R;
    camera.left = -halfW - cam.panX / R; camera.right = halfW - cam.panX / R;
    camera.top = halfH + cam.panY / R; camera.bottom = -halfH + cam.panY / R;
    camera.updateProjectionMatrix();
    const D = distVista(cam);
    focal.fov = fovPerspectiva(cam);
    focal.aspect = w / Math.max(h, 1e-6);
    focal.near = nearVista(cam);
    focal.far = Math.max(focal.near * 1e6, 1e4 * (D / DIST), D * 1e6);
    focal.position.set(0, -D, 0);
    focal.lookAt(0, 0, 0);
    focal.setViewOffset(w, h, -cam.panX, -cam.panY, w, h);
    focal.updateProjectionMatrix();
    vista = cam.focal ? focal : camera;
    canvas.dataset.proy = !cam.focal ? "isometrica" : cam.fov === 2 ? "angular" : "focal";
  };

  const pintaEscena = () => {
    renderer.render(scene, vista);
    if (marcas.children.length) {
      renderer.autoClear = false;
      try { renderer.render(overlay, cam2); } finally { renderer.autoClear = true; }
    }
    pendiente = false;
  };

  const frame = (cuadro: Cuadro, cam: Camara) => {
    resize(cam);
    const mundoVivo = cuadro.S?.length || cuadro.A?.length || mundo.children.length;
    const trazosVivos = cuadro.trazos?.length || trazos.children.length;
    const marcasVivas = cuadro.marcas?.length || marcas.children.length;
    if (mundoVivo) escenaGpu.pintarMundo(cuadro.S ?? [], cuadro.A ?? [], cam);
    if (trazosVivos) escenaGpu.pintarTrazos(cuadro.trazos ?? [], cam);
    if (marcasVivas) marcasGpu.pintarMarcas(cuadro.marcas ?? []);
    const reticulaViva = reticulaGpu.pintarReticula(cuadro.reticula, cuadro.wire || "#8b93a7");
    if (mundoVivo || trazosVivos || marcasVivas || reticulaViva || cuadro.reticula || pendiente) pintaEscena();
  };

  return {
    renderer, canvas, motor, resize, frame,
    captura() {
      const plano = document.createElement("canvas");
      plano.width = canvas.width; plano.height = canvas.height;
      const ctx = plano.getContext("2d");
      if (!ctx) throw new Error("No se pudo copiar la escena");
      pintaEscena();
      ctx.drawImage(canvas, 0, 0);
      return plano;
    },
    dispose() {
      reticulaGpu.dispose(); escenaGpu.dispose(); marcasGpu.dispose();
      return renderer.dispose();
    },
  };
}
