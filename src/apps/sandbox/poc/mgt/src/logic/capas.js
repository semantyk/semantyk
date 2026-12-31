export function instalarCapas(HS) {
 const parte = (ok, lo, hi) => {
  for (let k = 0; k < 26; k++) { const m = (lo + hi) / 2; if (ok(m)) lo = m; else hi = m; }
  return [lo, hi];
 };
HS.tramo=function tramo(K,p,q,m){const par=X=>{const r=HS.add(HS.rot(HS.st(X)),K.C,-1);return Math.atan2(HS.dot(r,K.V),HS.dot(r,K.U))},va=x=>(x%HS.TAU+HS.TAU)%HS.TAU,t1=par(p),t2=par(q);
 return va(par(m)-t1)<va(t2-t1)?{t1,t2:t1+va(t2-t1)}:{t1:t2,t2:t2+va(t1-t2)}}
 HS.hide=a=>1-a*(1-HS.BACK);
HS.muestras=function muestras(K,a,b,vuelta=72){const n=Math.max(2,Math.ceil(vuelta*(b-a)/HS.TAU)),pts=[];for(let i=0;i<=n;i++)pts.push(K.cam(a+(b-a)*i/n));return pts}
HS.pieces=function pieces(K,occ,t1=0,t2=HS.TAU){const N=Math.max(1,Math.ceil(180*(t2-t1)/HS.TAU)),cut=[],o0=occ(K.cam(t1));let prev=o0;
 for(let i=1;i<=N;i++){const t=t1+(t2-t1)*i/N,o=occ(K.cam(t));let a=t1+(t2-t1)*(i-1)/N;
  while(o!==prev){const[lo,hi]=parte(m=>occ(K.cam(m))===prev,a,t);const v=occ(K.cam(hi));cut.push([(lo+hi)/2,v]);prev=v;a=hi}}
 const seg=[[t1,o0],...cut].map(([t,v],i,c)=>[t,i+1<c.length?c[i+1][0]:t2,v]),B=new Map,fr=[];
 for(const[a,b,v]of seg){const pts=HS.muestras(K,a,b);if(v===1)fr.push(pts);else{const L=B.get(v)||[];L.push(pts);B.set(v,L)}}
 return{bk:[...B],fr}}

HS.trazos=function trazos(Q,occ){const B=new Map,en=(a,b,t)=>HS.add(a,HS.add(b,a,-1),t),fr=[],chunk=[Q[0]];let v=occ(Q[0]);
 const deja=()=>{if(chunk.length>1){if(v===1)fr.push(chunk.slice());else{const L=B.get(v)||[];L.push(chunk.slice());B.set(v,L)}}chunk.length=0};
 for(let i=1;i<Q.length;i++){const a=Q[i-1],b=Q[i],o=occ(b);let t0=0;
  while(o!==v){const[lo,hi]=parte(m=>occ(en(a,b,m))===v,t0,1);chunk.push(en(a,b,(lo+hi)/2));deja();v=occ(en(a,b,hi));chunk.push(en(a,b,hi));t0=hi}
  chunk.push(b)}
 deja();return{bk:[...B],fr}}
 HS.esc=t=>String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'),
 HS.txt=(x,y,t,sz,c,op,fam='')=>`<text x="${HS.f(x)}" y="${HS.f(y)}" fill="${c}"${op<1?` opacity="${op}"`:''} font-size="${sz}"${fam?` font-family="${fam}"`:''} font-weight="400" text-anchor="middle" dominant-baseline="central" filter="url(#ol)">${HS.esc(t)}</text>`,
 HS.MAS='\ueb0b',HS.MENOS='\ueaf2';
HS.marks=function marks(b,t0,occ,al){
 return HS.dots(b,[0,.25,.5,.75].map((g,j)=>({cam:HS.rot(HS.st(HS.fp(b,t0+HS.TAU*g))),main:j<2,lab:j%2?HS.MENOS:HS.MAS})),occ,al)}
HS.dots=function dots(b,M,occ,al=1){let pb='',pf='';
 M.forEach(({cam,main,lab})=>{const q=HS.scr(cam),k=occ(cam);
  const o=HS.txt(q.x,q.y,lab,HS.FD,b.c,(main?1:HS.BACK)*k*al,'tabler-icons');
  if(k<1)pb+=o;else pf+=o});return{pb,pf}}
HS.capas=function capas(L){for(const l of L){const op=l.a??1;for(const[k,polys]of l.bk||[])for(const pts of polys)HS.TRAZOS.push({pts,col:l.c,op:k*op,dotted:false});for(const pts of l.fr||[])HS.TRAZOS.push({pts,col:l.c,op,dotted:false})}}
HS.layers=function layers(L,P,T){L.sort((a,b)=>b.z-a.z);HS.capas(L);return (P||[]).map(p=>(p.pb||'')+(p.pf||'')).join('')+T}
 HS.label=(x,y,t,c,al=1)=>HS.txt(x,y,t,HS.FT,c,al);
 const occS=S=>q=>S.reduce((m,s)=>{const dx=q[0]-s.C[0],dz=q[2]-s.C[2],h=s.r*s.r-dx*dx-dz*dz;return h>0&&q[1]>s.C[1]-Math.sqrt(h)+HS.EPS?Math.min(m,HS.hide(s.a??1)):m},1);
 HS.oclusion = (S, A) => {
   const esferas = occS(S), flechas = HS.arrowOcc(A);
   return q => Math.min(esferas(q), flechas(q));
 };
 const qle=(A,B,C)=>{const M=Math.max(Math.abs(A),Math.abs(B),Math.abs(C));if(Math.abs(A)<=1e-12*M){if(Math.abs(B)<=1e-12*M)return C<=0?[[-Infinity,Infinity]]:[];const r=-C/B;return B>0?[[-Infinity,r]]:[[r,Infinity]]}
 const D=B*B-4*A*C;if(D<0)return A>0?[]:[[-Infinity,Infinity]];const q=Math.sqrt(D),r1=(-B-q)/(2*A),r2=(-B+q)/(2*A),lo=Math.min(r1,r2),hi=Math.max(r1,r2);
 return A>0?[[lo,hi]]:[[-Infinity,lo],[hi,Infinity]]};
 const lin=(t0,tD,lo,hi)=>{if(Math.abs(tD)<1e-15)return t0>=lo&&t0<=hi?[-Infinity,Infinity]:null;const s1=(lo-t0)/tD,s2=(hi-t0)/tD;return[Math.min(s1,s2),Math.max(s1,s2)]};
HS.arrowOcc=function arrowOcc(A4){const D=HS.unrot([0,1,0]);return q=>{const sd=q[1]-HS.EPS,y0=HS.unrot([q[0],0,q[2]]);let m=1;
 for(const{c,a,L,hl,rh,rs,op}of A4){const w0=HS.add(y0,c,-1),t0=HS.dot(w0,a),tD=HS.dot(D,a),ww=HS.dot(w0,w0),wD=HS.dot(w0,D),DD=HS.dot(D,D),k=rh/hl;
  const parts=[[qle(DD-tD*tD,2*(wD-t0*tD),ww-t0*t0-rs*rs),lin(t0,tD,0,L-hl)],
   [qle(DD-tD*tD-k*k*tD*tD,2*(wD-t0*tD)+2*k*k*(L-t0)*tD,ww-t0*t0-k*k*(L-t0)**2),lin(t0,tD,L-hl,L)]];
  if(parts.some(([I,J])=>J&&I.some(([lo,hi])=>Math.max(lo,J[0])<Math.min(hi,J[1],sd))))m=Math.min(m,HS.hide(op))}
 return m}}
 HS.direcciones=o=>HS.circ3(o.c,[0,0,1],[-1,0,0],o.R);
 HS.anillo=(qc,col,al,occ)=>{const qs=HS.scr(qc),oc=occ(qc),k=oc*al;if(k>0)HS.MARCAS.push({x:qs.x,y:qs.y,r:HS.RP,col,op:k,fill:false,w:HS.WF});return{pb:'',pf:''}};
}
