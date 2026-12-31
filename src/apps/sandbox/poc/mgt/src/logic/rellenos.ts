import * as THREE from "three/webgpu";
import { ConvexGeometry } from "three/examples/jsm/geometries/ConvexGeometry.js";
import { POLITOPOS } from "../data/politopos";
import { TAU, type Vec } from "./algebra";

/** Lo que llena a una forma: su cuerpo o, si no tiene, una esfera o un círculo. `ejes` y `C` la llevan a la cámara. */
export type Relleno = { forma: string; puntos?: Vec[]; ejes: Vec[]; C: Vec; op: number };

const solido = (puntos: Vec[]) => new ConvexGeometry(puntos.map((p) => new THREE.Vector3(...p)));
const plano = (orilla: THREE.Shape) => new THREE.ShapeGeometry(orilla, 192).rotateX(Math.PI / 2);

function geometria(forma: string) {
  const vertices = POLITOPOS[forma]?.vertices;
  if (!vertices) return forma === "circulo" ? plano(new THREE.Shape().absarc(0, 0, 1, 0, TAU)) : new THREE.SphereGeometry(1, 192, 96);
  return vertices.every((v) => v[1] === 0) ? plano(new THREE.Shape(vertices.map(([x, , z]) => new THREE.Vector2(x, z)))) : solido(vertices);
}

export function creaRellenos(grupo: THREE.Group) {
  const fijas = new Map<string, THREE.BufferGeometry>();
  const fija = (forma: string) => fijas.get(forma) ?? fijas.set(forma, geometria(forma)).get(forma)!;
  const mallas: THREE.Mesh<THREE.BufferGeometry, THREE.MeshBasicMaterial>[] = [];
  let sueltas: THREE.BufferGeometry[] = [];

  return {
    pinta(lista: Relleno[], color: THREE.Color, alfa: number) {
      sueltas.forEach((g) => g.dispose());
      sueltas = [];
      lista.forEach(({ forma, puntos, ejes, C, op }, i) => {
        if (!mallas[i]) {
          const malla = new THREE.Mesh(undefined, new THREE.MeshBasicMaterial({ transparent: true, depthTest: false, depthWrite: false }));
          malla.frustumCulled = malla.matrixAutoUpdate = false;
          malla.renderOrder = -1;
          grupo.add(mallas[i] = malla);
        }
        const malla = mallas[i];
        if (puntos) sueltas.push(malla.geometry = solido(puntos));
        else malla.geometry = fija(forma);
        // Solo sus caras de atrás: cada forma cuenta una vez, y desde adentro lo cubre todo.
        malla.material.side = malla.geometry instanceof THREE.ShapeGeometry ? THREE.DoubleSide : THREE.BackSide;
        malla.material.color.copy(color);
        malla.material.opacity = alfa * op;
        const [x, y, z] = ejes.map((e) => new THREE.Vector3(...e));
        malla.matrix.makeBasis(x, y, z).setPosition(C[0], C[1], C[2]);
        malla.matrixWorldNeedsUpdate = true;
      });
      mallas.forEach((malla, i) => { malla.visible = i < lista.length; });
    },
    dispose() {
      for (const g of [...fijas.values(), ...sueltas]) g.dispose();
      for (const { material } of mallas) material.dispose();
    },
  };
}
