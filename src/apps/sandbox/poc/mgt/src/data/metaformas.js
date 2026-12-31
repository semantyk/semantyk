/** Clave, nombre, dimensión (N: cualquiera), papeles y de cuál es subtipo. En cada dimensión: primero su espacio y luego sus formas, en el orden del menú. */
export const METAFORMAS = [
  ["foco", "Foco", 0], ["punto", "Punto", 0],
  ["flujo", "Flujo", 1], ["recta", "Recta", 1],
  ["faz", "Faz", 2], ["curva", "Curva", 2], ["sector", "Sector", 2], ["poligono", "Polígono", 2],
  ["circulo", "Círculo", 2], ["triangulo", "Triángulo", 2, null, "poligono"],
  ["cuadrado", "Cuadrado", 2, null, "poligono"], ["pentagono", "Pentágono", 2, null, "poligono"],
  ["hexagono", "Hexágono", 2, null, "poligono"],
  ["volumen", "Volumen", 3], ["helice", "Hélice", 3], ["cono", "Cono", 3], ["poliedro", "Poliedro", 3],
  ["esfera", "Esfera", 3], ["tetraedro", "Tetraedro", 3, null, "poliedro"], ["cubo", "Cubo", 3, null, "poliedro"],
  ["octaedro", "Octaedro", 3, null, "poliedro"], ["dodecaedro", "Dodecaedro", 3, null, "poliedro"],
  ["icosaedro", "Icosaedro", 3, null, "poliedro"],
  ["signo", "Semiótica", 3, ["Referente", "Significado", "Significante"]],
  ["hipervolumen", "Hipervolumen", 4], ["hiperhelice", "Hiperhélice", 4], ["hipercono", "Hipercono", 4],
  ["policoro", "Polícoro", 4], ["hiperesfera", "Hiperesfera", 4], ["pentacoron", "Pentácoron", 4, null, "policoro"],
  ["hipercubo", "Hipercubo", 4, null, "policoro"], ["hexadecacoron", "Hexadecacoron", 4, null, "policoro"],
  ["icositetracoron", "Icositetracoron", 4, null, "policoro"], ["cuaternion", "Cuaternión", 4, ["1", "i", "j", "k"]],
  ["volumenN", "N-volumen", "N"], ["heliceN", "N-hélice", "N"], ["conoN", "N-cono", "N"], ["politopo", "Politopo", "N"],
  ["esferaN", "N-esfera", "N"], ["simplex", "Símplex", "N"], ["cuboN", "N-cubo", "N"], ["ortoplex", "Ortoplex", "N"],
  ["escalar", "Escalar", 0], ["vector", "Vector", 1], ["matriz", "Matriz", 2], ["tensor3", "Tensor 3", 3], ["tensor4", "Tensor 4", 4],
  ["tensorN", "Tensor N", "N"],
  ["mgt", "MGT", null, ["Foco", "Forma inicial", "Forma final"]], ["enfoque", "Enfoque", null],
  ["enfocar", "Enfocar", null], ["conformacion", "Conformación", null], ["conformar", "Conformar", null],
];

export const SIN = new Set(["foco", "flujo", "faz", "volumen", "hipervolumen", "volumenN"]);

/** Su dimensión es su orden. */
export const TENSORES = new Set(["escalar", "vector", "matriz", "tensor3", "tensor4", "tensorN"]);

export const FILOSOFICAS = new Set(["signo", "mgt", "enfoque", "enfocar", "conformacion", "conformar"]);

export const PRUEBA = {
  1: { d: 4, F: "signo" },
  2: {},
  3: { d: 0 },
  4: { d: 1 },
  5: { d: 2 },
  6: { d: 3 },
  7: { d: 4 },
  8: {},
};

export const PIEZA = new Set(["punto", "recta", "curva", "helice", "hiperhelice", "esfera"]);
/** Las que unen puntos. */
export const SERIE = new Set(["recta", "curva", "helice", "hiperhelice"]);
export const CHICAS = { mgt: [1], signo: [1] };
