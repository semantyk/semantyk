declare module "verovio/wasm" {
  const createVerovioModule: (options?: object) => Promise<unknown>;
  export default createVerovioModule;
}

declare module "verovio/esm" {
  export class VerovioToolkit {
    constructor(module: unknown);
    destroy(): void;
    setOptions(options: Record<string, string | number | boolean>): void;
    loadData(data: string): boolean;
    renderToSVG(page: number): string;
  }
}
