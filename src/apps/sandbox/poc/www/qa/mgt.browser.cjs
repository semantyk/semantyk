// bun src/apps/sandbox/poc/www/qa/mgt.browser.cjs [webgpu|webgl2|webkit|touch]
// PW_PATH: optional path to an existing Playwright installation.
// PW_CHROME: optional Chromium executable. MGT_URL and MGT_SHOTS are optional.
const assert = require("node:assert/strict");
const { mkdirSync } = require("node:fs");
const { resolve } = require("node:path");
const pw = process.env.PW_PATH || "playwright";
const { chromium, webkit, devices } = require(pw);
const { PNG } = require(`${pw}-core/lib/utilsBundle.js`);
const mode = process.argv[2] || "webgpu";
const url = process.env.MGT_URL || "http://localhost:3000";
const dir = resolve(process.env.MGT_SHOTS || "/tmp/mgt-regression");
const shotPath = name => `${dir}/${mode}-${name}.png`;
mkdirSync(dir, { recursive: true });

async function main() {
  const webKit = mode === "webkit", touch = mode === "touch";
  const browser = await (webKit ? webkit.launch() : chromium.launch({
    executablePath: process.env.PW_CHROME,
    args: ["--enable-gpu", ...(process.platform === "darwin" ? ["--use-angle=metal"] : []),
      ...(mode === "webgl2" ? ["--disable-features=WebGPUService,WebGPU"] : [])],
  }));
  try {
    const ctx = await browser.newContext(touch ? { ...devices["iPhone 13"], defaultBrowserType: undefined }
      : { viewport: { width: 1120, height: 760 }, colorScheme: "light" });
    const page = await ctx.newPage(), q = s => page.locator(s);
    const errors = [];
    page.on("pageerror", e => errors.push(e.message));
    page.on("console", m => { if (m.text().includes("No se pudo componer el SVG")) errors.push(m.text()); });
    page.setDefaultTimeout(7500);
    const wait = (fn, arg) => page.waitForFunction(fn, arg);
    const listo = () => wait(() => document.documentElement.dataset.motor &&
      document.documentElement.classList.contains("mgt-listo"));
    const quiet = () => wait(() => !document.querySelector("#repVieja,.morph.suelto"));
    const click = s => touch ? q(s).tap() : q(s).click();
    const menu = async (trigger, option) => { await click(trigger); await click(option); };
    const prueba = n => menu("#ex>button", `#exP [data-e="${n}"]`);
    const dim = async n => { await q("#dimN").fill(String(n)); await q("#dimN").press("Enter"); };
    const btn = (row, suffix) => row.locator(`:scope > :is(.izq,.der) button[data-k$="${suffix}"]`).first();
    const curva = () => q("#lista3>.plega>div>.forma").filter({
      has: q(".meta>button>span").filter({ hasText: /^Curva$/ }),
    });
    const state = () => page.evaluate(() => JSON.parse(localStorage.hiperesfera ?? "null"));
    const assertGiros = async (rot, giro) => {
      assert.equal(await q("#p>button").isEnabled(), rot);
      assert.equal(await q("#run").isEnabled(), rot);
      assert.equal(await q("#g").isEnabled(), giro);
    };
    const open = async n => {
      await q("#ex>button").press("Enter");
      await q(`#exP [data-e="${n}"]`).press("Enter");
    };
    async function drag(k, x, y, keys) {
      await click("#pM");
      const el = q(`#mfP [data-meta="${k}"]`);
      await el.scrollIntoViewIfNeeded();
      const b = await el.boundingBox();
      await page.mouse.move(b.x+b.width/2,b.y+b.height/2);
      await page.mouse.down();
      await page.mouse.move(x, y, { steps: 10 });
      assert.equal(await q(".fantasma.meta").count(), 1);
      if (keys) await page.keyboard.press(keys);
      await page.mouse.up();
      await quiet();
      assert.equal(await q(".fantasma").count(), 0);
    }
    const glifo = q("#s g path").last();
    const cajaGlifo = async () => {
      await wait(() => document.querySelector("#s g path")?.getBoundingClientRect().width > 5);
      return glifo.evaluate(el => el.getBoundingClientRect().toJSON());
    };
    const snaps = (clip, name) => page.screenshot({clip, ...(name ? { path: shotPath(name) } : {})});
    const pix = async (clip, name) => PNG.sync.read(await snaps(clip, name)).data;
    const region = { x: 290, y: 210, width: 530, height: 390 };
    function delta(a,b) {
      let n = 0;
      for (let i=0;i<a.length;i+=4) if (Math.abs(a[i]-b[i])>6) n++;
      return n;
    }
    await page.goto(`${url}/mgt`, { waitUntil: "domcontentloaded" });
    await listo();
    const motor = await q("html").getAttribute("data-motor");
    assert.equal(motor, webKit || mode === "webgl2" ? "webgl2" : "webgpu");
    if (touch) {
      const cdp = await ctx.newCDPSession(page);
      await cdp.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
      const send = (type, pts = []) => cdp.send("Input.dispatchTouchEvent", {
        type, touchPoints: pts.map(([x,y],id) => ({x,y,id})),
      });
      await prueba(7); await quiet();
      await wait(() => JSON.parse(localStorage.hiperesfera || "{}").e === 7);
      const inicial = await state();
      await send("touchStart",[[160,420],[220,420]]);
      for(let i=1;i<=7;i++) await send("touchMove",[[160-6*i,420],[220+6*i,420]]);
      await send("touchEnd");
      await wait(z => JSON.parse(localStorage.hiperesfera).zoom > z*1.3, inicial.zoom);
      await click("#t4"); await quiet();
      await dim(2); await quiet();
      await click("#pM");
      const point = q('#mfP [data-meta="punto"]');
      await point.scrollIntoViewIfNeeded();
      const b = await point.boundingBox(), x = b.x+b.width/2, y = b.y+b.height/2;
      const slide = async () => {
        await send("touchStart",[[x,y]]);
        for(let i=1;i<=10;i++) await send("touchMove",[[x+(285-x)*i/10,y+(440-y)*i/10]]);
        assert.equal(await q(".fantasma.meta").count(), 1);
      };
      await slide(); await send("touchCancel");
      await quiet(); assert.equal(await q("#lista3>.plega").count(), 0);
      await click("#pM"); await point.scrollIntoViewIfNeeded();
      await slide(); await send("touchEnd");
      await wait(() => document.querySelectorAll("#lista3>.plega").length === 1);
      assert.equal(await q(".fantasma").count(), 0);
      await q("#esp").evaluate(e => Promise.allSettled(e.getAnimations({subtree:true}).map(a=>a.finished)));
      await snaps(undefined, "pinza-y-punto");
      assert.deepEqual(errors, []);
      console.log(`${mode}: pinza, pointercancel y arrastre sobre el dibujo`);
      return;
    }

    assert.equal(await q("#ex>button").getAttribute("aria-label"), "Fondo");
    await assertGiros(false,false);
    assert.ok(await q("#b").isDisabled());
    const blanco = await pix(region);
    await q("#ex>button").press("Enter");
    const opciones = q('#exP button:visible');
    assert.deepEqual(await opciones.allTextContents(), ["Fondo","Foco","Flujo","Faz","Volumen","Hipervolumen"]);
    await page.keyboard.press("ArrowDown");
    assert.equal(await q("#exP button:focus").getAttribute("data-e"), "3");
    await page.keyboard.press("Escape"); await quiet();
    assert.equal(await q("#ex>button:focus").count(), 1);
    await q("#fov>button").press("Enter");
    const pistas = await q("#fov").evaluate(e => e.getAnimations({subtree:true}).map(a =>
      [a.effect.getTiming().duration, a.effect.getTiming().easing]));
    assert.ok(pistas.length > 2 && pistas.every(([d,e])=>d===200&&e===pistas[0][1]),JSON.stringify(pistas));
    await page.keyboard.press("Escape"); await quiet();
    for (const n of [3,4,5,6,7]) {
      await prueba(n); await quiet();
      await assertGiros(n>=5,n===7);
      assert.ok(delta(blanco, await pix(region)) > 3);
      if(n===4) {
        const contraste = async (x, tema) => {
          const a = await pix({ x:x-2,y:378,width:4,height:4 });
          return Math.max(...a.filter((_,i)=>i%4===0).map(v=>Math.abs(v-tema)));
        };
        for(const [fondo,nombre] of [[255,"clara"],[0,"oscura"]]){
          const [central,fuerte] = [await contraste(560,fondo),await contraste(624,fondo)];
          console.log(`Retícula 1D ${nombre} centro/fuerte`,central,fuerte);
          assert.ok(Math.abs(central-82)<=8 && Math.abs(fuerte-163)<=8, `${central}/${fuerte}`);
          await snaps(undefined,`reticula-${nombre}`);
          await click("#tema");
          await page.evaluate(() => new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok))));
        }
      }
    }
    for (const [s,lado] of [["#or>button","der"],["#fov>button","izq"]]) {
      await q(s).hover();
      const tip = await q(`#tip.on.${lado}`).boundingBox(), b = await q(s).boundingBox();
      assert.ok(tip && (lado === "der" ? tip.x >= b.x+b.width : tip.x+tip.width <= b.x), `${s}: ${JSON.stringify(tip)}`);
    }
    for(let i=0;i<6;i++) await menu("#or>button",`#or [data-or="${i}"]`);
    await wait(() => JSON.parse(localStorage.hiperesfera).ro === 5);
    for(let i=0;i<7;i++) await menu("#fov>button",`#fov [data-cam="${i}"]`);
    await menu("#fov>button", '#fov [data-fov="0"]');
    await wait(() => document.querySelector("#cv").dataset.proy === "isometrica");
    await menu("#fov>button", '#fov [data-fov="1"]');
    await wait(() => document.querySelector("#cv").dataset.proy === "focal");
    await wait(() => JSON.parse(localStorage.hiperesfera).cam === 6);
    assert.equal(await q("#p").evaluate(e => e.classList.contains("sel") && e.classList.contains("morph")), true);
    await click("#p>button");
    assert.deepEqual(await q("#p .menu button").allTextContents(),
      ["Ascendente","Descendente","Dextrógiro","Levógiro","Sinistroascendente","Dextroascendente","Sinistrodescendente","Dextrodescendente","Centrípeto","Centrífugo"]);
    assert.equal(await q("#p [data-d3]:visible").count(), 2);
    await click('#p [data-giro="2"]');
    assert.ok(await q("#p>button i.ti-arrow-right").count());
    if (!(await state()).run) await click("#run");
    assert.ok(await q("#run i.ti-player-pause").count());
    const yaw = (await state()).yaw;
    await wait(y => JSON.parse(localStorage.hiperesfera).yaw < y-.03, yaw);
    await click("#run");
    assert.ok(await q("#run i.ti-player-play").count());
    await click("#run");
    await menu("#p>button", '#p [data-giro="0"]');
    assert.ok(await q("#p>button i.ti-arrow-up").count());
    await menu("#p>button", '#p [data-giro="8"]');
    assert.ok(await q("#p>button i.ti-zoom-in").count());
    assert.equal(await q("#repVieja").count(),0);

    await prueba(6); await quiet();
    await click("#mas3");
    await q('.morph.suelto [data-meta="punto"]').waitFor({ state:"visible" });
    await page.keyboard.press("Escape"); await quiet();
    await q("#lista3>.plega>div>.forma").first().press("Enter");
    await q('#lista3 [aria-label="Desenfocar"]:visible').first().click();
    await wait(() => !document.querySelector("#lista3>.plega"));
    await drag("punto",780,495);
    const fila = q("#lista3>.plega .forma").first();
    await fila.press("Enter");
    const campo = fila.locator('input[aria-label="Punto"]').first();
    await campo.fill("A");
    await click("#geo");
    await wait(() => document.querySelector("#cv").dataset.reticula === "0");
    const antesDeCentrar = await cajaGlifo();
    await click("#c");
    await page.evaluate(() => new Promise(ok => {
      let anterior, estables=0, inicio=performance.now();
      const mira = t => {
        const w=document.querySelector("#s g path:last-child")?.getBoundingClientRect().width;
        estables=w>30&&Math.abs(w-anterior)<.03?estables+1:0;
        anterior=w;
        if(estables>=4||t-inicio>1400) ok(); else requestAnimationFrame(mira);
      };
      requestAnimationFrame(mira);
    }));
    // El caso de interrupción debe seguir siendo un glifo sin retícula.
    const box = await cajaGlifo();
    console.log("Volumen A: ancho antes/después de Centrar",antesDeCentrar.width,box.width);
    assert.ok(box.width>antesDeCentrar.width);
    assert.equal(await q("#repVieja").count(),0);
    const clip = {x:Math.floor(box.x-5), y:Math.floor(box.y-5), width:Math.ceil(box.width+10), height:Math.ceil(box.height+10)};
    const letra = await pix(clip,"letra-salida");
    await page.evaluate(() => {
      window.capas = [];
      const mira = () => {
        if (!window.capas) return;
        const c = document.querySelector("#repVieja");
        window.capas.push([c?.querySelectorAll("canvas").length ?? 0,c?.querySelectorAll("svg").length ?? 0]);
        requestAnimationFrame(mira);
      };
      requestAnimationFrame(mira);
    });
    const registros = [];
    for (const [k,n] of [8,5,4].entries()) {
      const a = await pix(clip,`fundido-${k}-antes`);
      await open(n);
      registros.push([a, await pix(clip,`fundido-${k}-despues`)]);
      await page.waitForTimeout(90);
    }
    await quiet();
    const capas = await page.evaluate(() => { const x=window.capas; delete window.capas; return x; });
    assert.ok(capas.length>8 && capas.every(([cv,svg])=>cv<=1&&svg<=1),JSON.stringify(capas));
    const vacio = await pix(clip), mezcla = img => {
      let s=0,p=0;
      for(let i=0;i<img.length;i+=4){
        const d=letra[i]-vacio[i];
        if(Math.abs(d)>20){s+=d*(img[i]-vacio[i]);p+=d*d}
      }
      assert.ok(p>1000);
      return s/p;
    };
    const pesos = registros.map(xs => xs.map(mezcla));
    assert.ok(pesos[1][0] > .20 && pesos[2][0] > .04, JSON.stringify(pesos));
    for(const [a,b] of pesos) assert.ok(b <= a+.055 && b >= a-.25, JSON.stringify(pesos));
    console.log("Contraste relativo en cortes encadenados", pesos);

    await click("#t4"); await quiet();
    for(let n=0;n<=4;n++){ await dim(n); await quiet(); await assertGiros(n>=2,n===4); }
    await drag("punto",790,510);
    const punto = q("#lista3>.plega>.forma,#lista3>.plega>div>.forma").first();
    await punto.press("Enter");
    await punto.locator('input[aria-label="Punto"]').first().fill("A");
    await drag("curva",850,455);
    await click("#geo");
    await page.mouse.move(800,560); await page.mouse.down(); await page.mouse.move(930,610,{steps:10}); await page.mouse.up();
    await click("#g");
    const gira = await pix(region,"giro-1");
    await page.waitForTimeout(900);
    const despues = await pix(region,"giro-2");
    await click("#g");
    assert.ok(delta(gira,despues)>30,"Giro 4D debe mover la salida visible");
    await wait(() => JSON.parse(localStorage.hiperesfera).canvas.a4 > 0 &&
      !JSON.parse(localStorage.hiperesfera).canvas.run4);
    const quieto = await pix(region);
    await page.waitForTimeout(280);
    assert.ok(delta(quieto,await pix(region))<15,"Pausar debe detener la salida");
    await drag("punto",880,520,"Escape");
    assert.equal(await q("#lista3>.plega").count(),2);
    await btn(punto,"D").click();

    for(let i=0;i<16;i++) await menu("#mas3", '.morph.suelto .menu:not([inert]) [data-meta="punto"]');
    await quiet();
    for(const [width,height] of [[1120,760],[375,812]]) {
      await page.setViewportSize({width,height});
      for(const r of ["u1","u2","u0"]) {
        await click(`#${r}`);
        const c = curva();
        if (await c.getAttribute("aria-expanded") !== "true") await c.press("Enter");
        await btn(c,"A").click();
        const hijo = c.locator(":scope>.hijos .forma:not(.espacio)").last();
        await hijo.press("Enter");
        if (width===375 && r==="u2") {
          await q("#esp").evaluate(e => Promise.allSettled(e.getAnimations({subtree:true}).map(a=>a.finished)));
          await snaps(undefined,"375-curva-unificada");
        }
        await btn(hijo,"X").click();
        await page.waitForFunction(() => !document.querySelector("#lista3 .hija.fuera"));
        assert.equal(await c.locator(":scope>.hijos>div>.col>.hija").count(),2);
      }
      const scroller = q("#esp");
      assert.ok(await scroller.evaluate(e => e.scrollHeight > e.clientHeight));
      const fin = q("#lista3>.plega>div>.forma").last();
      await fin.click();
      assert.ok(await scroller.evaluate(e => e.scrollTop>0));
      const b = await scroller.boundingBox(), bars = await q("#formas").boundingBox();
      assert.ok(b.y + b.height <= bars.y);
      await snaps(undefined,`${width}-claro`);
      for(let i=0;i<3 && await q("html").getAttribute("data-tema")!=="dark";i++) await click("#tema");
      assert.equal(await q("html").getAttribute("data-tema"),"dark");
      await snaps(undefined,`${width}-oscuro`);
      await click("#tema");
    }
    await q('[data-k="espX"]').click();
    await assertGiros(false,false);
    await dim(4); await quiet(); await assertGiros(true,true);
    await dim(1); await quiet(); await assertGiros(false,false);
    await wait(() => JSON.parse(localStorage.hiperesfera).canvas.esp.d === 1);
    const otra = await ctx.newPage();
    await otra.goto(`${url}/mgt`,{waitUntil:"domcontentloaded"});
    await otra.waitForFunction(() => document.documentElement.classList.contains("mgt-listo"));
    await page.bringToFront();
    await click("#tema");
    const tema = await q("html").getAttribute("data-tema");
    await wait(t=>JSON.parse(localStorage.hiperesfera).tema===t,tema);
    await otra.bringToFront();
    await otra.locator("#dimN").fill("2"); await otra.locator("#dimN").press("Enter");
    await otra.waitForFunction(() => JSON.parse(localStorage.hiperesfera).canvas.esp.d === 2);
    assert.equal((await state()).tema,tema);
    await otra.close();
    await page.bringToFront();
    await click("#inicio"); await page.waitForURL(`${url}/`);
    await page.locator('a[href="/mgt"]').click(); await listo();
    assert.equal(await q("#dimN").inputValue(),"2");
    assert.equal(await q("html").getAttribute("data-tema"),tema);
    assert.deepEqual(errors, []);
    console.log(`${mode}: pruebas, controles, fundidos, panel desplazable y vuelta SPA`);
  } finally { await browser.close(); }
}
main().catch(e => { console.error(e); process.exitCode = 1; });
