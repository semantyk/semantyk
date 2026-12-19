export const METAFORMAS = [
  ["foco", "Foco", 0], ["flujo", "Flujo", 1], ["faz", "Faz", 2],
  ["punto", "Punto", 0], ["curva", "Curva", 1], ["superficie", "Superficie", 2],
  ["volumen", "Volumen", 3], ["esfera", "Esfera", 3], ["cubo", "Cubo", 3],
  ["mgt", "MGT", null, ["Foco", "Forma inicial", "Forma final"]],
  ["signo", "Semiótica", 3, ["Referente", "Significado", "Significante"]],
  ["cuaternion", "Cuaternión", 4, ["1", "i", "j", "k"]],
  ["hipervolumen", "Hipervolumen", 4], ["hiperesfera", "Hiperesfera", 4], ["hipercubo", "Hipercubo", 4],
  ["enfoque", "Enfoque", null], ["enfocar", "Enfocar", null],
  ["conformacion", "Conformación", null], ["conformar", "Conformar", null],
];

export const SIN = new Set(["foco", "flujo", "faz", "volumen", "hipervolumen"]);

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

export const PIEZA = new Set(["punto", "curva", "esfera"]);
export const CHICAS = { mgt: [1], signo: [1] };
