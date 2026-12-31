import { limitaZoom } from "../../logic/camara.ts";
import { deslizador, eleccion } from "../molecules/select.js";

export function instalarCamara(HS) {
  HS.CAMARAS = [
    ["Frente", [0, 0], "square"],
    ["Reverso", [Math.PI, 0], "square-rotated"],
    ["Izquierda", [-Math.PI / 2, 0], "arrow-left"],
    ["Derecha", [Math.PI / 2, 0], "arrow-right"],
    ["Superior", [0, -Math.PI / 2], "arrow-up"],
    ["Inferior", [0, Math.PI / 2], "arrow-down"],
    ["Libre", [-Math.PI / 4, Math.asin(1 / Math.sqrt(3))], "cube"],
  ];
  /** El origen al centro, con todo a la vista. Lo único más que mueve el centro es el paneo. */
  HS.centra = () => {
    const [y, p] = HS.enCero() ? HS.CAMARAS[HS.VT.cam][1] : [HS.YAW, HS.PITCH];
    HS.centro = {
      z: HS.zoom, z1: HS.enCero() ? HS.encuadre() : 1, x: HS.panX, y: HS.panY,
      y0: HS.yaw, dy: ((y - HS.yaw) % HS.TAU + HS.TAU * 1.5) % HS.TAU - Math.PI,
      p0: HS.pitch, p1: p, p: 0,
    };
  };
  HS.$("c").onclick = () => HS.centra();

  const orientacion = eleccion(HS, "fov", "cam", "Orientación", HS.CAMARAS.map(([n, , i]) => [n, i]), k => {
    HS.VT.cam = k;
    HS.centra();
    HS.ponCam();
  });
  HS.ponCam = () => orientacion(HS.VT.cam);
  HS.ponCam();

  const fov = deslizador(HS, "persp", "FOV", v => { HS.VT.fov = v; });
  HS.ponFov = () => {
    const activo = HS.enCero() && HS.ESP.en && HS.ESP.d >= 3;
    HS.$("persp").hidden = !activo;
    fov(HS.VT.fov, activo);
  };
  HS.ponFov();

  HS.centrar = dt => {
    if (!HS.centro) return;
    const c = HS.centro;
    c.p = Math.min(1, c.p + dt / HS.DIS);
    const e = HS.ease(c.p);
    HS.zoom = limitaZoom(c.z ** (1 - e) * c.z1 ** e);
    HS.panX = c.x * (1 - e);
    HS.panY = c.y * (1 - e);
    HS.yaw = c.y0 + c.dy * e;
    HS.pitch = c.p0 + (c.p1 - c.p0) * e;
    if (c.p === 1) HS.centro = null;
  };

  HS.tg = (id, get, set, on, off) => {
    const el = HS.$(id);
    const show = () => {
      const t = get() ? on : off, l = el.querySelector("span");
      el.setAttribute("aria-pressed", String(!!get()));
      if (l) l.textContent = t;
      else HS.rotula(el, t);
    };
    el.onclick = () => { set(!get()); show(); };
    show();
    return show;
  };

  HS.GIROS = [
    ["Levógiro", "arrow-left", -1, 0, 0], ["Dextrógiro", "arrow-right", 1, 0, 0],
    ["Ascendente", "arrow-up", 0, -1, 0], ["Descendente", "arrow-down", 0, 1, 0],
    ["Sinistroascendente", "arrow-up-left", -1, -1, 0], ["Dextroascendente", "arrow-up-right", 1, -1, 0],
    ["Sinistrodescendente", "arrow-down-left", -1, 1, 0], ["Dextrodescendente", "arrow-down-right", 1, 1, 0],
    ["Centrípeto", "arrows-minimize", 0, 0, 1], ["Centrífugo", "arrows-maximize", 0, 0, -1],
  ];
  HS.GIRO_DEF = 1;
  HS.giro = HS.GIRO_DEF;
  const camBloqueada = () => HS.enCero() && (!HS.ESP.en || HS.ESP.d < 2);

  const sentido = eleccion(HS, "p", "giro", null, HS.GIROS, k => { HS.giro = k; HS.camara(); });
  const [botonGiro, menuGiro] = HS.$("p").children;
  // Acercarse y alejarse: solo con profundidad.
  const deFondo = [...menuGiro.querySelectorAll("button")].slice(8);
  HS.camara = () => {
    const d3 = !HS.enCero() || HS.ESP.en && HS.ESP.d >= 3;
    for (const x of deFondo) { x.hidden = !d3; x.disabled = !d3; }
    if (!d3 && HS.giro >= 8) HS.giro = HS.GIRO_DEF;
    sentido(HS.giro);
    HS.apaga(botonGiro, menuGiro, !camBloqueada());
  };

  HS.play = (() => {
    const boton = HS.$("run");
    const pon = () => {
      const off = camBloqueada();
      HS.apaga(boton, null, !off);
      if (off) HS.run = false;
      const on = !!HS.run;
      boton.setAttribute("aria-pressed", String(on));
      HS.fundeIcono(boton, on ? "ti ti-player-pause" : "ti ti-player-play");
      if (!off) HS.rotula(boton, on ? "Pausa" : "Play");
    };
    boton.onclick = () => { if (camBloqueada()) return; HS.run = !HS.run; pon(); };
    pon();
    return pon;
  })();

  function giro(id, clave, bloqueado, activo = "Pausar Giro", inactivo = "Giro") {
    const boton = HS.$(id);
    const pinta = HS.tg(id, () => HS[clave], v => { HS[clave] = v && !bloqueado(); }, activo, inactivo);
    return () => {
      const off = bloqueado();
      if (off) HS[clave] = false;
      pinta();
      HS.apaga(boton, null, !off);
    };
  }
  HS.giro4 = giro("g", "run4", () => HS.enCero() && (!HS.ESP.en || HS.ESP.d !== 4));
  HS.giroForma = giro("b", "sweep", () => HS.tab !== 1);
  const giros = () => { HS.camara(); HS.play(); HS.giro4(); HS.giroForma(); };
  const pintaPanel = HS.sbPinta;
  HS.sbPinta = () => { pintaPanel(); giros(); HS.ponCam(); HS.ponFov(); };
  giros();
  HS.tg("f", () => HS.flow, v => { HS.flow = v; }, "Detener flujo", "Flujo de direcciones");
}
