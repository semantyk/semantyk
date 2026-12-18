const fs=require('fs');const h=fs.readFileSync(process.argv[2],'utf8');let js=h.split('<script>\n')[1].split('</script>')[0];if(process.argv[3])js=js.replace('setTab(1);\n','setTab('+process.argv[3]+');\n');
global.innerWidth=800;global.innerHeight=600;global.devicePixelRatio=2;global.addEventListener=()=>{};global.performance={now:()=>0};let frames=0;global.requestAnimationFrame=cb=>{if(frames++<4)cb(frames*400)};
const ctx=new Proxy({},{get:(o,k)=>k in o?o[k]:()=>{},set:(o,k,v)=>(o[k]=v,true)});
const el=()=>({setAttribute(){},classList:{toggle(){}},style:{},addEventListener(){},getContext:()=>ctx,set innerHTML(v){this.h=v},get innerHTML(){return this.h},set textContent(v){}});
const els={};global.document={getElementById:id=>els[id]||(els[id]=el()),createElement:()=>el()};
const t0=Date.now();eval(js);const o=els.s.h;console.log('len',o.length,'bad',/NaN|undefined|Infinity/.test(o),'arcs',(o.match(/A/g)||[]).length,'ms',Date.now()-t0);
