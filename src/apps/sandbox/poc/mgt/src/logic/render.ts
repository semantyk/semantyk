import {
  attribute, Discard, dot as dot3, Fn, If, float, length, max, mix, mod,
  positionGeometry, smoothstep, step, uniform, vec3,
} from "three/tsl";
import * as THREE from "three/webgpu";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { LA, LB } from "../data/visual";
import type { Vec } from "./algebra";
import { distVista, fovPerspectiva, fuga, nearVista, R0, rot, type Camara } from "./camara";
import type { EsferaVista, FlechaVista } from "./escena";
import { creaRellenos, type Relleno } from "./rellenos";
import { DOT, fogDe, lodEfectivo, LUZ_FONDO, luzDe, puntosReticula, TOPE, zoomEjes } from "./reticula";

type TrazoVista = { pts: Vec[]; col: string; op: number; dotted?: boolean };
type MarcaVista = { x: number; y: number; r: number; col: string; op: number; fill?: boolean };
type Cuadro = {
  S?: EsferaVista[]; A?: FlechaVista[]; trazos?: TrazoVista[]; marcas?: MarcaVista[]; rellenos?: Relleno[]; relleno?: string;
  reticula?: { d: number; al: number; cam: Camara } | null; wire?: string;
};

/** three.js toma el color sin su transparencia. */
function tinta(col: string) {
  const [, rgb, a] = col.match(/^rgba\((.+), ([\d.]+)\)$/) ?? [];
  return { color: new THREE.Color(rgb ? `rgb(${rgb})` : col), alpha: a ? Number(a) : 1 };
}

/** Un color sólido, entre el del fondo y el dado. */
function tintaLlena(col: string, fuerza: number) {
  const fondo = getComputedStyle(document.documentElement).getPropertyValue("--bg");
  const [de, a] = [fondo, col].map((c) => tinta(c).color.convertLinearToSRGB());
  return de.lerp(a, THREE.MathUtils.clamp(fuerza, 0, 1)).convertSRGBToLinear();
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

/** Un cilindro y su punta, desde `c` hacia `a`. */
function flechaGpu({ c, a, L, hl, rh, rs }: FlechaVista, cam: Camara) {
  return mergeGeometries([
    new THREE.CylinderGeometry(rs, rs, L - hl, 48).translate(0, (L - hl) / 2, 0),
    new THREE.ConeGeometry(rh, hl, 48).translate(0, L - hl / 2, 0),
  ]).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(THREE.Object3D.DEFAULT_UP, new THREE.Vector3(...rot(cam, a))))
    .translate(...rot(cam, c) as [number, number, number]);
}

/** Radio de los puntitos de un trazo, en px. */
const PUNTEO = 1.6;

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
      mundo.add(new THREE.Mesh(flechaGpu(flecha, cam), new THREE.MeshLambertMaterial({
        color, transparent: true, opacity: (flecha.op ?? 1) * alpha, depthWrite: false, side: THREE.DoubleSide,
      })));
    }
  };

  const pintarTrazos = (lista: TrazoVista[], cam: Camara) => {
    vaciar(trazos, punto);
    for (const t of lista) {
      if (t.pts.length < 2 || !(t.op > 0)) continue;
      const { color, alpha } = tinta(t.col);
      const estilo = { color, transparent: true, opacity: t.op * alpha, depthWrite: false };
      if (t.dotted) {
        const discos = new THREE.InstancedMesh(punto, new THREE.MeshBasicMaterial({ ...estilo, side: THREE.DoubleSide }), t.pts.length);
        // Del mismo tamaño en pantalla, cerca o lejos.
        t.pts.forEach(([x, y, z], i) => {
          const radio = PUNTEO / (R0(cam) * fuga(cam, y));
          discos.setMatrixAt(i, matriz.makeScale(radio, radio, radio).setPosition(x, y, z));
        });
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

function creaReticulaGpu(reticula: THREE.Group, canvas: HTMLCanvasElement) {
  const lugares = new THREE.InstancedBufferAttribute(new Float32Array(3 * TOPE), 3).setUsage(THREE.DynamicDrawUsage);
  const disco = new THREE.InstancedBufferGeometry();
  const circulo = new THREE.CircleGeometry(1, 12);
  disco.setIndex(circulo.index).setAttribute("position", circulo.getAttribute("position")).setAttribute("lugar", lugares);
  const u = {
    centro: uniform(new THREE.Vector3()),
    near: uniform(1), far: uniform(2), fade: uniform(1),
    d: uniform(1), focal: uniform(0), fuga: uniform(0),
    grueso: uniform(new THREE.Color()), medio: uniform(new THREE.Color()), fino: uniform(new THREE.Color()),
    x: uniform(new THREE.Vector3(1, 0, 0)), y: uniform(new THREE.Vector3(0, 1, 0)), z: uniform(new THREE.Vector3(0, 0, 1)),
    paso: uniform(new THREE.Vector3(1, 1, 1)), r: uniform(1), dc: uniform(8), nearV: uniform(0.05),
  };

  const lugar = attribute<"vec3">("lugar", "vec3"), centro = lugar.mul(u.paso);
  /** 1 si sus tres coordenadas son múltiplos de `n`. */
  const enMalla = (n: number) => {
    const fuera = step(0.5, mod(mod(lugar, n).add(n), n));
    return float(1).sub(max(fuera.x, max(fuera.y, fuera.z)));
  };
  const fog = float(1).sub(smoothstep(u.near, u.far, length(centro.sub(u.centro))));
  const prof = dot3(vec3(u.x.y, u.y.y, u.z.y), centro);
  const tProf = max(prof, float(0)).div(max(u.d, float(1e-30))).min(1);
  const lejos = mix(float(1), float(LUZ_FONDO), smoothstep(0, 1, tProf));
  // Lo que llega a la cámara se disuelve antes de atravesarla.
  const cerca = mix(float(1), smoothstep(0, u.dc.mul(0.3), u.dc.add(prof)), u.fuga);
  // Al cambiar de nivel, cada punto toma la fuerza del siguiente y los de en medio se disuelven.
  const [e2, e4, e8] = [2, 4, 8].map(enMalla);
  type Peso = ReturnType<typeof enMalla>;
  const fuerza = (medio: Peso, grueso: Peso) => mix(u.fino, mix(u.medio, u.grueso, grueso), medio);
  const tono = mix(fuerza(e4, e8), fuerza(e2, e4), u.fade);
  const alfa = mix(u.fade, float(1), e2).mul(fog).mul(lejos).mul(cerca);

  const mat = new THREE.MeshBasicNodeMaterial({
    transparent: true, side: THREE.DoubleSide, depthTest: false, depthWrite: false,
  });
  mat.positionNode = Fn(() => {
    const escala = mix(u.r, u.r.mul(u.dc).div(max(u.nearV, u.dc.add(prof))), u.focal);
    // El disco siempre de frente a la cámara, gire como gire la retícula.
    const frente = vec3(u.x.x, u.y.x, u.z.x).mul(positionGeometry.x).add(vec3(u.x.z, u.y.z, u.z.z).mul(positionGeometry.y));
    return frente.mul(float(DOT).div(max(escala, float(1e-30)))).add(centro);
  })();
  mat.colorNode = tono;
  mat.opacityNode = Fn(() => {
    If(alfa.lessThan(0.02), () => { Discard(); });
    return alfa;
  })();
  const mesh = new THREE.Mesh(disco, mat);
  mesh.frustumCulled = false;
  mesh.visible = false;
  reticula.add(mesh);

  let vistaClave = "", paleta = "", viva = false;
  const vaciarReticula = () => { mesh.visible = viva = false; vistaClave = paleta = ""; };

  const ponUniforms = (d: number, cam: Camara) => {
    const L = lodEfectivo(d, cam), fogR = fogDe(d, cam), [zx, zy, zz] = zoomEjes(d, cam.zoom);
    const ejes = [u.x.value, u.y.value, u.z.value] as const;
    ejes.forEach((eje, i) => eje.fromArray(rot(cam, [0, 1, 2].map((j) => +(i === j)))));
    reticula.matrix.makeBasis(...ejes);
    reticula.matrixWorldNeedsUpdate = true;
    u.centro.value.set(...fogR.centro);
    u.near.value = fogR.near; u.far.value = fogR.far; u.fade.value = L.fade;
    u.focal.value = cam.focal ? 1 : 0;
    u.fuga.value = cam.focal ? Math.min(1, cam.fov) : 0;
    const R = R0(cam);
    u.d.value = Math.max(cam.W, cam.H) / R / 2;
    u.paso.value.set(zx, zy, zz).multiplyScalar(L.uf); u.r.value = R;
    u.dc.value = distVista(cam); u.nearV.value = nearVista(cam);
    const n = puntosReticula(d, cam, lugares.array as Float32Array, L);
    lugares.clearUpdateRanges();
    lugares.addUpdateRange(0, 3 * n);
    lugares.needsUpdate = true;
    disco.instanceCount = n;
    mesh.visible = n > 0;
    return n;
  };

  const pintarReticula = (spec: Cuadro["reticula"], wire: string) => {
    if (!spec || !(spec.al > 0)) {
      if (!viva) return false;
      vaciarReticula();
      canvas.dataset.reticula = "0";
      return true;
    }
    const { cam, d, al } = spec;
    const clave = [d, cam.W, cam.H, cam.zoom, cam.panX, cam.panY, cam.yaw, cam.pitch, cam.focal, cam.fov, cam.vis].join(",");
    const tintaActual = `${wire},${al}`;
    const luz = luzDe(d);
    u.grueso.value.copy(tintaLlena(wire, al * luz.grueso));
    u.medio.value.copy(tintaLlena(wire, al * luz.medio));
    u.fino.value.copy(tintaLlena(wire, al * luz.fino));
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
    dispose() { vaciarReticula(); disco.dispose(); mat.dispose(); },
  };
}

/** three.js usa WebGPU y, si no hay, WebGL 2. */
export async function crearRender(canvas: HTMLCanvasElement) {
  const renderer = new THREE.WebGPURenderer({ canvas, antialias: true, alpha: true });
  await renderer.init();
  renderer.setClearColor(0x000000, 0);
  const { backend } = renderer;
  const motor = "isWebGPUBackend" in backend && backend.isWebGPUBackend ? "webgpu" : "webgl2";
  canvas.dataset.motor = motor;

  const scene = new THREE.Scene();
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.01, 160);
  camera.position.set(0, -40, 0); camera.up.set(0, 0, 1); camera.lookAt(0, 0, 0);
  const focal = new THREE.PerspectiveCamera();
  focal.up.set(0, 0, 1);
  let vista: THREE.Camera = camera;

  const overlay = new THREE.Scene();
  const cam2 = new THREE.OrthographicCamera(0, 1, 0, 1, -10, 10);
  cam2.position.z = 1;

  const mundo = new THREE.Group(), trazos = new THREE.Group(), marcas = new THREE.Group(), reticula = new THREE.Group(), rellenos = new THREE.Group();
  reticula.matrixAutoUpdate = false;
  scene.add(rellenos, mundo, trazos, reticula);
  overlay.add(marcas);
  scene.add(new THREE.AmbientLight(0xffffff, LA));
  const light = new THREE.DirectionalLight(0xffffff, LB);
  light.position.set(0, -1, 0);
  scene.add(light);

  const escenaGpu = creaEscenaGpu(mundo, trazos);
  const marcasGpu = creaMarcasGpu(marcas);
  const rellenosGpu = creaRellenos(rellenos);
  const reticulaGpu = creaReticulaGpu(reticula, canvas);

  let tamano = "", proyeccion = "", pendiente = true, antes = false;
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
    const clave = [tamano, R, cam.panX, cam.panY, cam.focal, cam.fov, cam.zoom].join(",");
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
    focal.far = D * 1e6;
    focal.position.set(0, -D, 0);
    focal.lookAt(0, 0, 0);
    focal.setViewOffset(w, h, -cam.panX, -cam.panY, w, h);
    focal.updateProjectionMatrix();
    vista = cam.focal ? focal : camera;
    canvas.dataset.proy = cam.focal ? "focal" : "isometrica";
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
    escenaGpu.pintarMundo(cuadro.S ?? [], cuadro.A ?? [], cam);
    escenaGpu.pintarTrazos(cuadro.trazos ?? [], cam);
    marcasGpu.pintarMarcas(cuadro.marcas ?? []);
    const { color, alpha } = tinta(cuadro.relleno ?? "black");
    rellenosGpu.pinta(cuadro.rellenos ?? [], color, alpha);
    const reticulaViva = reticulaGpu.pintarReticula(cuadro.reticula, cuadro.wire || "#8b93a7");
    const vivo = [rellenos, mundo, trazos, marcas].some((g) => g.children.length);
    if (vivo || antes || reticulaViva || cuadro.reticula || pendiente) pintaEscena();
    antes = vivo;
  };

  return {
    motor, resize, frame,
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
      reticulaGpu.dispose(); rellenosGpu.dispose(); escenaGpu.dispose(); marcasGpu.dispose();
      return renderer.dispose();
    },
  };
}
