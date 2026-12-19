export function instalarDemosDibujo(HS) {
 HS.pre=([x,y,z])=>{if(z>=0){const k=1/Math.sqrt(2*(1+z));return[Math.sqrt((1+z)/2),0,x*k,-y*k]}const k=1/Math.sqrt(2*(1-z));return[x*k,y*k,Math.sqrt((1-z)/2),0]},
 HS.fase=(q,a)=>{const c=Math.cos(a),s=Math.sin(a);return[q[0]*c-q[1]*s,q[0]*s+q[1]*c,q[2]*c-q[3]*s,q[2]*s+q[3]*c]},   // e^{ia}·q: correr a por su fibra
 HS.argip=(x,y)=>Math.atan2(x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2],HS.dot(x,y)),   // el ángulo de ⟨x, y⟩ = x̄₁y₁ + x̄₂y₂
 HS.vuelta=a=>(a%HS.TAU+HS.TAU)%HS.TAU;
HS.levanta=function levanta(P){const Q=[HS.pre(P[0])];for(let k=1;k<P.length;k++){const t=HS.pre(P[k]);Q.push(HS.fase(t,HS.argip(t,Q[k-1])))}return{Q,D:HS.argip(Q[0],Q[Q.length-1])}}
 HS.NL=720;   // pasos de cada lazo; el último punto es el primero

 HS.VER={si:'#33cc66',medio:'#cc9433',no:'#cc3333'},   // los colores del operador: tonos 140, 38 y 0, a 60 % y 50 %
HS.SB={e:8,d:0,sg:0,p:0,to:0,sep:0,f:[{b:0,ph:0},{b:0,ph:180}],m:{dp:0,n:1,a:90,i:0,g:0,c:-.4,u:1/3}},
 HS.DD=.4,HS.monopolo=()=>{const M=HS.SB.m;
  if(!M.dp){const a=M.a*HS.RAD,i=M.i*HS.RAD,g=M.g*HS.RAD,c=[Math.sin(i)*Math.cos(g),Math.sin(i)*Math.sin(g),Math.cos(i)],e1=HS.unit(Math.abs(c[2])<.9?HS.cross([0,0,1],c):HS.cross([1,0,0],c)),e2=HS.cross(c,e1),
    P=Array.from({length:HS.NL+1},(_,k)=>{const u=HS.TAU*(k%HS.NL)/HS.NL;return HS.add(HS.mul(c,Math.cos(a)),HS.add(HS.mul(e1,Math.cos(u)),e2,Math.sin(u)),Math.sin(a))}),
    {Q,D}=HS.levanta(P),fr=(1-Math.cos(a))/2;return{P,Q,D,fr,med:HS.vuelta(M.n*D),cal:HS.vuelta(M.n*HS.TAU*fr)}}
  const r=.02*1000**M.u,om=x=>{const h=M.c-x;return(1-h/Math.hypot(h,r))/2},fm=om(-HS.DD),fn=om(HS.DD),Xs=[[-HS.DD,0,0],[HS.DD,0,0]];let D=0,ant=null;
  const P=Array.from({length:HS.NL+1},(_,k)=>{const u=HS.TAU*(k%HS.NL)/HS.NL;return[M.c,r*Math.cos(u),r*Math.sin(u)]});
  for(const x of P){const t=Xs.map(X=>HS.pre(HS.unit(HS.add(x,X,-1))));if(ant)D+=HS.argip(t[0],ant[0])-HS.argip(t[1],ant[1]);ant=t}
  return{P,r,fm,fn,med:HS.vuelta(D),cal:HS.vuelta(HS.TAU*(fm-fn))}},
 HS.sbCompara=()=>{const[a,b]=HS.SB.f,p=HS.fib(HS.B[a.b].w,a.ph*HS.RAD/2),q=HS.fib(HS.B[b.b].w,b.ph*HS.RAD/2),misma=a.b===b.b,igual=misma&&HS.cerca(a.ph-b.ph,720);
  return{p,q,misma,v:!misma?'no':igual?'si':'medio',ang:igual?0:Math.acos(Math.max(-1,Math.min(1,HS.dot(p,q))))}};
HS.vista3=function vista3(){const S=[],A=[],F4=[],Ln=[],Rg=[],Tx=[],Cv=[],Pt=[],
  esfera=(c,r,col)=>S.push({col,C:HS.rot(c),r}),punto0=(c,col)=>Pt.push({C:HS.rot(c),col}),
  rotulo=(c,t,col)=>{const q=HS.scr(HS.rot(c));Tx.push({x:q.x,y:q.y,t,col,sz:HS.FT})},
  foco4=(c,R,col,tq,lab)=>{esfera(c,R,col);punto0(c,col);A.push(HS.arrow(c,HS.eje(tq),R,col,1));F4.push({c,R,col,tq});rotulo(c,lab,col)},
  fibra=k=>{const K=HS.circle(HS.B[k].u,HS.B[k].v);if(K&&K.rx<=HS.LIM){Ln.push({K,col:HS.B[k].c,w:HS.WF});Tx.push({x:K.p0.x,y:K.p0.y,t:HS.B[k].n,col:HS.B[k].c,sz:HS.FT})}},
  punto=(X,t,col,dy,a=1,rc=col)=>{const c=HS.rot(HS.st(X)),sp=HS.scr(c);Rg.push({q:c,col:rc,a});Tx.push({x:sp.x,y:sp.y+dy*(HS.RP+10),t,col,sz:HS.FG,a})},
  camino=(K,...pqm)=>{if(K&&K.rx<=HS.LIM)Ln.push({K,col:HS.SINF,w:HS.WF,...pqm.length?HS.tramo(K,...pqm):{}})},
  curva=(X,col,w,R3)=>{let Q=[];const fin=()=>{if(Q.length>1)Cv.push({Q,col,w});Q=[]};
   for(const x of X){const c=HS.rot(R3?x:HS.st(x)),q=HS.scr(c);if(Math.abs(q.x)>HS.LIM||Math.abs(q.y)>HS.LIM)fin();else Q.push(c)}fin()};
 if(HS.SB.d===3){const M=HS.SB.m,m=HS.monopolo(),col=Math.min(m.med,HS.TAU-m.med)<1e-3?HS.VER.si:HS.VER.medio;
  if(!M.dp){const{P,Q,D}=m,q0=Q[0],q1=HS.fase(q0,D),K=HS.circle(q0,HS.fase(q0,Math.PI/2));
   for(let j=0;j<12;j++){const u=HS.pre(P[j*HS.NL/12]),Kj=HS.circle(u,HS.fase(u,Math.PI/2));if(Kj&&Kj.rx<=HS.LIM)Ln.push({K:Kj,col:HS.SINF,w:HS.WF,a:HS.BACK})}
   if(K&&K.rx<=HS.LIM){Ln.push({K,col:HS.SINF,w:HS.WF});if(Math.abs(D)>1e-3)Ln.push({K,col,w:HS.WN,...HS.tramo(K,q0,q1,HS.fase(q0,D/2))})}
   curva(Q,HS.TXT,HS.WF);for(let k=1;k<Math.abs(M.n);k++)punto(HS.fase(q0,HS.TAU*k/Math.abs(M.n)),'',HS.TXT,-1,HS.BACK);
   punto(q0,'salida',HS.TXT,-1);punto(q1,'llegada',col,1)}
  else{const K=HS.circ3([M.c,0,0],[0,1,0],[0,0,1],m.r);for(const[x,t]of[[-HS.DD,'+1'],[HS.DD,'−1']]){const c=[x,0,0],q=HS.scr(HS.rot(c));punto0(c,HS.TXT);Tx.push({x:q.x,y:q.y-HS.RP-10,t,col:HS.TXT,sz:HS.FG})}
   Ln.push({K,col,w:HS.WN});Rg.push({q:K.cam(0),col:HS.TXT});const q=K.at(0);Tx.push({x:q.x,y:q.y-HS.RP-10,t:'salida y llegada',col:HS.TXT,sz:HS.FG})}
  return{S,A,F4,Ln,Rg,Tx,Cv,Pt}}
 if(HS.SB.d===0){const s=HS.ease(HS.SB.p),Q1=[1,0,0,0],I=[0,1,0,0],J=[0,0,1,0],Kq=[0,0,0,1];
  if(HS.SB.sg){const u=HS.unit([0,1,1,0]),r=t=>HS.add(HS.mul(Q1,Math.cos(Math.PI*t/2)),u,Math.sin(Math.PI*t/2)),gira=(x,t)=>HS.qm(HS.qm(r(t),x),HS.cj(r(t))),a=gira(I,s),b=gira(J,s);
   fibra(1);fibra(0);camino(HS.por3(HS.st(I),HS.st(gira(I,.5)),HS.st(J)));camino(HS.circle(Kq,gira(Kq,.5)),Kq,HS.mul(Kq,-1),gira(Kq,.5));
   punto(Kq,'k',HS.B[0].c,1,HS.BACK);punto(HS.mul(Kq,-1),'−k',HS.B[0].c,1,HS.BACK);punto(a,'i',HS.B[1].c,-1);punto(b,'j',HS.B[0].c,-1);punto(HS.qm(a,b),HS.SB.to?'ji':'ij',HS.B[0].c,-1)}
  else{const e=t=>[Math.cos(t),Math.sin(t),0,0],a=e((30+30*s)*HS.RAD),b=e((60-30*s)*HS.RAD);
   fibra(1);punto(a,'a',HS.B[1].c,-1);punto(b,'b',HS.B[1].c,1);punto(HS.qm(a,b),HS.SB.to?'ba':'ab',HS.B[1].c,-1)}}
 else{const{p,q,misma,v}=HS.sbCompara(),col=HS.VER[v],[a,b]=HS.SB.f;
  if(HS.SB.d===1){
   if(v==='no'){const Q=HS.sphere(HS.unit(HS.add(p,q,-1)));if(Q)esfera(Q.c,Q.r,col)}
   for(const k of misma?[a.b]:[a.b,b.b])fibra(k);
   if(v!=='si'){const tp=a.ph*HS.RAD/2,d=((b.ph-a.ph)*HS.RAD/2%HS.TAU+HS.TAU+Math.PI)%HS.TAU-Math.PI,
     K=misma?HS.circle(HS.B[a.b].u,HS.B[a.b].v):HS.circle(p,HS.unit(HS.orth(q,[p]))),m=misma?HS.fib(HS.B[a.b].w,tp+d/2):HS.unit(HS.add(p,q));
    if(K&&K.rx<=HS.LIM)Ln.push({K,col,w:HS.WN,...HS.tramo(K,p,q,m)})}
   punto(p,'A',HS.B[a.b].c,-1,1,col);punto(q,'B',HS.B[b.b].c,1,1,col)}
  else{const rs=.3,re=.4,s=HS.ease(HS.SB.sep),tA=a.ph*HS.RAD/2,tB=b.ph*HS.RAD/2,cA=HS.B[a.b].c,cB=HS.B[b.b].c,O=[0,0,0],K=HS.circ3(O,[0,0,1],[-1,0,0],re);
   foco4([-re-rs,0,0],rs,cA,tA,HS.B[a.b].n);foco4([re+rs+.3*s,0,0],rs,cB,tB,HS.B[b.b].n);
   esfera(O,re,col);punto0(O,col);A.push(HS.arrow(O,HS.eje(tA),re,cA,1),HS.arrow(O,HS.eje(tB),re,cB,1));
   Ln.push({K,col,w:HS.WN});Rg.push({q:K.cam(tA),col:cA},{q:K.cam(tB),col:cB},{q:HS.rot([-re,0,0]),col},{q:HS.rot([re,0,0]),col,a:1-s});rotulo(O,v==='no'?'≠':'=',col)}}
 return{S,A,F4,Ln,Rg,Tx,Cv,Pt}}
HS.drawSandbox=function drawSandbox({S,A,F4,Ln,Rg,Tx,Cv,Pt}){const occ=HS.oclusion(S,A),L=[],P=Pt.map(p=>HS.foco0(p.C,p.col,1,occ));
 for(const o of F4)HS.circulo4(o,1,occ,L,P);
 for(const l of Ln)L.push({z:l.K.C[1],c:l.col,w:l.w,a:l.a,...HS.pieces(l.K,occ,l.t1,l.t2)});
 for(const c of Cv)L.push({z:c.Q.reduce((s,q)=>s+q[1],0)/c.Q.length,c:c.col,w:c.w,...HS.trazos(c.Q,occ)});
 for(const r of Rg)P.push(HS.anillo(r.q,r.col,r.a??1,occ));
 return HS.layers(L,P,Tx.map(t=>HS.txt(t.x,t.y,t.t,t.sz,t.col,t.a??1)).join(''))}
}
