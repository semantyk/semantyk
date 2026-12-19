// ---------- letras con contorno (Inter Regular) y geometría de contacto ----------
// Cada letra de LETRAS trae su avance y su contorno, en unidades de la fuente (UPM por em, y hacia arriba); una letra que
// no está se dibuja con la caja de .notdef. Las letras se dibujan con sus curvas. Para medir, cada curva se aproxima con
// una poligonal inscrita que no se aparta de ella más de TOL unidades (con la escala de inicio, a unos 23 px por em, menos de 0,003 px), y de cada letra
// cuentan solo los contornos de fuera: a sus huecos no se llega desde fuera. Sin interletrado (kerning).
const UPM=2048,TOL=.25,
 contornos=d=>{const C=[],n=d.match(/[MLHVCZ]|-?[\d.]+/g)||[];let c=null,x=0,y=0,i=0;const v=()=>+n[i++],
  // una cúbica se aparta de su cuerda a lo más 3/4 de lo que se apartan de ella sus controles: se parte a la mitad hasta que eso es ≤ TOL
  cub=(x0,y0,x1,y1,x2,y2,x3,y3)=>{const dx=x3-x0,dy=y3-y0,l=Math.hypot(dx,dy)||1,e=Math.max(Math.abs((x1-x0)*dy-(y1-y0)*dx),Math.abs((x2-x0)*dy-(y2-y0)*dx))/l;
   if(e*.75<=TOL){c.push([x3,y3]);return}
   const ax=(x0+x1)/2,ay=(y0+y1)/2,bx=(x1+x2)/2,by=(y1+y2)/2,cx=(x2+x3)/2,cy=(y2+y3)/2,px=(ax+bx)/2,py=(ay+by)/2,qx=(bx+cx)/2,qy=(by+cy)/2,mx=(px+qx)/2,my=(py+qy)/2;
   cub(x0,y0,ax,ay,px,py,mx,my);cub(mx,my,qx,qy,cx,cy,x3,y3)};
  while(i<n.length){const k=n[i++];
   if(k==='M'){x=v();y=v();C.push(c=[[x,y]])}else if(k==='L'){x=v();y=v();c.push([x,y])}else if(k==='H'){x=v();c.push([x,y])}else if(k==='V'){y=v();c.push([x,y])}
   else if(k==='C'){const a=v(),b=v(),e=v(),f=v(),g=v(),h=v();cub(x,y,a,b,e,f,g,h);x=g;y=h}}
  // el último punto repite el primero cuando la curva cierra en él
  for(const Q of C){const[a,b]=Q[0],[e,f]=Q[Q.length-1];if(Q.length>1&&a===e&&b===f)Q.pop()}
  return C},
 dentro=([x,y],Q)=>{let w=false;for(let i=0,j=Q.length-1;i<Q.length;j=i++){const[a,b]=Q[i],[c,d]=Q[j];if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)w=!w}return w},
 memo=f=>{const M=new Map;return k=>{if(!M.has(k))M.set(k,f(k));return M.get(k)}},
 // un texto en unidades de la fuente: su trazo (la d de un path), sus contornos de fuera y su caja
 letras=memo(t=>{let pen=0,d='';const F=[];
  for(const ch of t){const g=LETRAS[ch]||LETRAS[''],C=contornos(g[1]);let k='',j=0;
   d+=g[1].replace(/[MLHVCZ]|-?[\d.]+/g,tk=>{if(/[A-Z]/.test(tk)){k=tk;j=0;return tk}const x=k==='H'||k!=='V'&&j%2===0;j++;return x?String(+tk+pen):tk});
   for(const Q of C)if(!C.some(R=>R!==Q&&dentro(Q[0],R)))F.push(Q.map(([x,y])=>[x+pen,y]));pen+=g[0]}
  const P=F.flat();return{d,F,box:P.length?[Math.min(...P.map(p=>p[0])),Math.min(...P.map(p=>p[1])),Math.max(...P.map(p=>p[0])),Math.max(...P.map(p=>p[1]))]:null}});
// Una figura en el plano: círculos [x, y, r] y polígonos cerrados (cada uno, una lista de [x, y]), con sus segmentos y
// su caja. Sus segmentos se guardan por franjas de y para buscar rápido los que cruzan una altura.
const NB=256,
 figura=(c,P)=>{const s=[];for(const Q of P)for(let i=0;i<Q.length;i++){const a=Q[i],b=Q[(i+1)%Q.length];s.push([a[0],a[1],b[0],b[1]])}
  let x0=Infinity,y0=Infinity,x1=-Infinity,y1=-Infinity;const v=P.flat();
  for(const[x,y]of v){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}
  for(const[x,y,r]of c){if(x-r<x0)x0=x-r;if(x+r>x1)x1=x+r;if(y-r<y0)y0=y-r;if(y+r>y1)y1=y+r}
  return{c,P,s,v,box:x0<=x1?[x0,y0,x1,y1]:null,bk:null}},
 // las franjas se arman la primera vez que se buscan
 franjas=F=>{const box=F.box,h=(box[3]-box[1])/NB||1,b=Array.from({length:NB},()=>[]);
  for(const q of F.s){const i=Math.max(0,Math.floor((Math.min(q[1],q[3])-box[1])/h)),j=Math.min(NB-1,Math.floor((Math.max(q[1],q[3])-box[1])/h));for(let k=i;k<=j;k++)b[k].push(q)}
  return F.bk={y0:box[1],h,b}},
 // Los vértices que pueden ser el primer encuentro al avanzar hacia la derecha (sg = 1) son los que tienen fuera de la
 // figura justo a su derecha (el fin de un tramo de la figura en su altura); hacia la izquierda, los de sg = −1. Se
 // cuentan los cruces del rayo (paridad); un vértice de más no cambia el resultado, uno de menos sí, y no falta ninguno.
 lado=(F,sg)=>{const k=sg>0?'ld':'li';if(F[k])return F[k];const w=F.box?(F.box[2]-F.box[0]+F.box[3]-F.box[1])*1e-9:0;
  return F[k]=F.v.filter(([x,y])=>{const X=x+sg*w;let n=0;for(const[x0,y0,x1,y1]of cruzan(F,y))if((y0<=y)!==(y1<=y)&&sg*(x0+(x1-x0)*(y-y0)/(y1-y0)-X)>0)n++;return n%2===0})},
 // mover y escalar (k > 0) conserva qué vértices dan a cada lado; unir puede dejar vértices de más, que no estorban
 mueve=(F,k,dx,dy)=>{const G=figura(F.c.map(([x,y,r])=>[x*k+dx,y*k+dy,r*k]),F.P.map(Q=>Q.map(([x,y])=>[x*k+dx,y*k+dy]))),t=([x,y])=>[x*k+dx,y*k+dy];
  if(F.ld)G.ld=F.ld.map(t);if(F.li)G.li=F.li.map(t);return G},
 une=(...G)=>{const U=figura(G.flatMap(F=>F.c),G.flatMap(F=>F.P));U.ld=G.flatMap(F=>lado(F,1));U.li=G.flatMap(F=>lado(F,-1));return U},
 gira=F=>F.g||(F.g=figura(F.c.map(([x,y,r])=>[y,-x,r]),F.P.map(Q=>Q.map(([x,y])=>[y,-x])))),   // (x, y) → (y, −x): subir es ir a la derecha
 cruzan=(F,y)=>{if(!F.s.length)return[];if(!F.bk)franjas(F);const k=Math.floor((y-F.bk.y0)/F.bk.h);return k<0||k>=NB?(k===NB&&y<=F.box[3]?F.bk.b[NB-1]:[]):F.bk.b[k]},
 enX=([x0,y0,x1,y1],y)=>y0===y1||(y<Math.min(y0,y1)||y>Math.max(y0,y1))?null:x0+(x1-x0)*(y-y0)/(y1-y0);
// El primer t con el que A, subida dy y corrida (t, 0) desde la izquierda, toca a B: el menor de los encuentros entre un
// vértice de una y un segmento de la otra, un círculo y un segmento o un vértice, y dos círculos. Infinity si no se tocan.
function choca(A,B,dy=0){let t=Infinity;const m=x=>{if(x<t)t=x};
 const AV=lado(A,1),BV=lado(B,-1);for(let i=0;i<AV.length;i++){const px=AV[i][0],py=AV[i][1]+dy,S=cruzan(B,py);for(let j=0;j<S.length;j++){const x=enX(S[j],py);if(x!==null&&x-px<t)t=x-px}}
 for(let i=0;i<BV.length;i++){const qx=BV[i][0],qy=BV[i][1]-dy,S=cruzan(A,qy);for(let j=0;j<S.length;j++){const x=enX(S[j],qy);if(x!==null&&qx-x<t)t=qx-x}}
 // un círculo y un segmento: tangentes a la recta del segmento, con el pie dentro de él; se saltan los segmentos que no
 // pueden dar un encuentro más temprano que el mejor hasta ahora (el borde de su x ya queda detrás)
 const cs=(cx,cy,r,S,sg)=>{for(let i=0;i<S.length;i++){const[x0,y0,x1,y1]=S[i];if((y0>cy+r&&y1>cy+r)||(y0<cy-r&&y1<cy-r)||(sg>0?Math.min(x0,x1)-cx-r:cx-r-Math.max(x0,x1))>=t)continue;
   const dx=x1-x0,dz=y1-y0,l=Math.hypot(dx,dz);if(!l)continue;const nx=-dz/l,nz=dx/l;if(Math.abs(nx)<1e-15)continue;
   for(let u=r,n=0;n<2;n++,u=-r){const w=(u-(nx*(cx-x0)+nz*(cy-y0)))/nx,X=cx+w,s=((X-x0)*dx+(cy-y0)*dz)/(l*l);if(s>=0&&s<=1)m(sg*w)}}},
  cp=(cx,cy,r,px,py,sg)=>{const h=r*r-(py-cy)*(py-cy);if(h>=0)m(sg*(px-cx)-Math.sqrt(h))};
 for(const[cx,c0,r]of A.c){const cy=c0+dy;for(const[px,py]of lado(B,-1))cp(cx,cy,r,px,py,1);cs(cx,cy,r,B.s,1);
  for(const[bx,by,rb]of B.c){const h=(r+rb)**2-(by-cy)**2;if(h>=0)m(bx-cx-Math.sqrt(h))}}
 for(const[cx,cy,r]of B.c){for(const[px,p0]of lado(A,1))cp(cx,cy,r,px,p0+dy,-1);cs(cx,cy-dy,r,A.s,-1)}
 return t}
// El círculo más chico que contiene a una figura: el de sus círculos y los vértices de su envolvente convexa (un vértice es
// un círculo de radio 0), con el algoritmo de Welzl para círculos (como pack-enclose de d3): cada círculo que queda fuera
// entra a la base (de uno, dos o tres círculos que tocan al que encierra) y se empieza de nuevo.
const envuelve=P=>{const p=[...P].sort((a,b)=>a[0]-b[0]||a[1]-b[1]),x=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),lo=[],hi=[];
  for(const q of p){while(lo.length>1&&x(lo[lo.length-2],lo[lo.length-1],q)<=0)lo.pop();lo.push(q)}
  for(const q of p.reverse()){while(hi.length>1&&x(hi[hi.length-2],hi[hi.length-1],q)<=0)hi.pop();hi.push(q)}
  return lo.slice(0,-1).concat(hi.slice(0,-1))},
 b2=(a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],dr=b[2]-a[2],l=Math.hypot(dx,dy);return l?[(a[0]+b[0]+dx/l*dr)/2,(a[1]+b[1]+dy/l*dr)/2,(l+a[2]+b[2])/2]:[a[0],a[1],Math.max(a[2],b[2])]},
 b3=(a,b,c)=>{const[x1,y1,r1]=a,[x2,y2,r2]=b,[x3,y3,r3]=c,a2=x1-x2,a3=x1-x3,b2_=y1-y2,b3_=y1-y3,c2=r2-r1,c3=r3-r1,d1=x1*x1+y1*y1-r1*r1,d2=d1-x2*x2-y2*y2+r2*r2,d3=d1-x3*x3-y3*y3+r3*r3,
  ab=a3*b2_-a2*b3_,xa=(b2_*d3-b3_*d2)/(ab*2)-x1,xb=(b3_*c2-b2_*c3)/ab,ya=(a3*d2-a2*d3)/(ab*2)-y1,yb=(a2*c3-a3*c2)/ab,A=xb*xb+yb*yb-1,B=2*(r1+xa*xb+ya*yb),C=xa*xa+ya*ya-r1*r1,
  r=-(Math.abs(A)>1e-6?(B+Math.sqrt(B*B-4*A*C))/(2*A):C/B);return[x1+xa+xb*r,y1+ya+yb*r,r]},
 tiene=(e,c)=>{const dr=e[2]-c[2]+Math.max(e[2],c[2],1)*1e-9;return dr>0&&dr*dr>(c[0]-e[0])**2+(c[1]-e[1])**2},
 noTiene=(e,c)=>{const dr=e[2]-c[2];return dr<0||dr*dr<(c[0]-e[0])**2+(c[1]-e[1])**2},
 base=B=>B.length===1?B[0]:B.length===2?b2(...B):b3(...B),
 amplia=(B,p)=>{if(B.every(b=>tiene(p,b)))return[p];
  for(const b of B)if(noTiene(p,b)&&B.every(c=>tiene(b2(b,p),c)))return[b,p];
  for(let i=0;i<B.length-1;i++)for(let j=i+1;j<B.length;j++)if(noTiene(b2(B[i],B[j]),p)&&noTiene(b2(B[i],p),B[j])&&noTiene(b2(B[j],p),B[i])&&B.every(c=>tiene(b3(B[i],B[j],p),c)))return[B[i],B[j],p];
  throw Error('sin base')},
 minimo=F=>{const C=[...F.c,...envuelve(F.v).map(([x,y])=>[x,y,0])];let e=null,B=[];for(let i=0;i<C.length;){if(e&&tiene(e,C[i]))i++;else{B=amplia(B,C[i]);e=base(B);i=0}}return e};
// ---------- el cero semiótico: piezas y vistas ----------
// Un compuesto es lo que se dibuja de un foco, en cada vista: sus piezas (E: {A, k, t, x, y, s, al}, con s el radio de una
// esfera o el em de un texto, y al su opacidad), su figura para tocar (F), sus contenedores (C, [x, y, r]) y su caja.
const figuraDe=memo(k=>{const[t,em]=k.split('\u0001'),u=+em/UPM;return figura([],letras(t).F.map(Q=>Q.map(([x,y])=>[x*u,y*u])))}),
 VACIO={E:[],F:figura([],[]),C:[],box:null},
 pieza=(A,em,rr)=>{if(A.k==='esfera'){const E=[{A,k:'esfera',x:0,y:0,s:rr,al:1}],F=figura([[0,0,rr]],[]),c={E,F,C:[],box:F.box};return[c,c,c]}
  const t=A.t.trim();if(!t){const c={E:[],F:figura([],[]),C:[],box:null};return[c,c,c]}
  const E=[{A,k:'texto',t,x:0,y:0,s:em,al:1}],F=figuraDe(t+'\u0001'+em),c={E,F,C:[],box:F.box};return[c,c,c]},
 corre=(c,k,dx,dy,al=1)=>({E:c.E.map(e=>({...e,x:e.x*k+dx,y:e.y*k+dy,s:e.s*k,al:e.al*al})),F:c.F&&mueve(c.F,k,dx,dy),C:c.C.map(([x,y,r,a,n])=>[x*k+dx,y*k+dy,r*k,a*al,n]),
  box:c.box&&[c.box[0]*k+dx,c.box[1]*k+dy,c.box[2]*k+dx,c.box[3]*k+dy]}),
 cajas=(...B)=>{B=B.filter(Boolean);return B.length?[Math.min(...B.map(b=>b[0])),Math.min(...B.map(b=>b[1])),Math.max(...B.map(b=>b[2])),Math.max(...B.map(b=>b[3]))]:null};
// Una altura y entre a y b donde f cambia de signo: se busca en N tramos cada cambio y se cierra con regula falsi
// (Illinois; a la mitad si un lado es infinito). f puede saltar: si en ningún cambio llega a cero, se queda el que deja la
// menor diferencia (el objeto toca a uno y queda lo más cerca posible del otro). null si f es infinita o indefinida en todo.
function raices(f,a,b,N=16){const tol=(b-a)*1e-13,X=[],Y=[];for(let i=0;i<=N;i++){X.push(a+(b-a)*i/N);Y.push(f(X[i]))}
 let mejor=null,dm=Infinity;
 for(let i=0;i<N;i++){let x0=X[i],x1=X[i+1],f0=Y[i],f1=Y[i+1];if(isNaN(f0)||isNaN(f1)||(f0<=0)===(f1<=0))continue;
  let ld=0;for(let k=0;k<80&&x1-x0>tol;k++){const xc=isFinite(f0)&&isFinite(f1)?(x0*f1-x1*f0)/(f1-f0):(x0+x1)/2,fc=f(xc);if(isNaN(fc))break;
   if(fc===0){x0=x1=xc;f0=f1=0;break}if((fc<=0)===(f0<=0)){x0=xc;f0=fc;if(ld===1)f1/=2;ld=1}else{x1=xc;f1=fc;if(ld===-1)f0/=2;ld=-1}}
  const x=(x0+x1)/2,d=Math.abs(f(x));if(d<dm){dm=d;mejor=x}if(dm<=tol)break}
 // sin cambio de signo (cuando las piezas son tan chicas que la diferencia queda bajo la precisión): la muestra más pareja
 if(mejor==null)Y.forEach((y,i)=>{if(Math.abs(y)<dm){dm=Math.abs(y);mejor=X[i]}});
 return mejor}
// Si a ninguna altura entre a y b el objeto O toca a S y a M a la vez (cuando es chico junto a ellos), la altura en que, al
// avanzar, toca a uno y queda lo más cerca posible del otro: d es lo que le falta, subiendo o bajando, para tocarlo (o la
// diferencia de sus dos encuentros, si toca a los dos). Se busca en N tramos y se afina con sección áurea; null si no toca
// a ninguno.
function cerca(O,S,M,a,b,N=64){const d=y=>{const s=choca(O,S,y),m=choca(O,M,y);if(isFinite(s)&&isFinite(m))return Math.abs(s-m);
  const t=isFinite(s)?s:m,Y=isFinite(s)?M:S;if(!isFinite(t))return Infinity;const P=mueve(O,1,t,y);
  return Math.min(...[choca(gira(Y),gira(P)),choca(gira(P),gira(Y))].filter(x=>x>=0))};
 const X=[];let i0=-1,dm=Infinity;for(let i=0;i<=N;i++){X.push(a+(b-a)*i/N);const v=d(X[i]);if(v<dm){dm=v;i0=i}}if(i0<0)return null;
 let lo=X[Math.max(0,i0-1)],hi=X[Math.min(N,i0+1)];const g=(Math.sqrt(5)-1)/2;
 for(let k=0;k<80&&hi-lo>(b-a)*1e-13;k++){const x1=hi-g*(hi-lo),x2=lo+g*(hi-lo);if(d(x1)<=d(x2))hi=x2;else lo=x1}
 return(lo+hi)/2}
// Desagregada (v = 0) y Agregada (v = 1): el significado M bajo el símbolo S, alineados a la izquierda por su tinta, sube
// hasta tocarlo; el objeto O, a la izquierda, se pone a la altura en que, al avanzar hacia ellos, los toca a los dos a la
// vez (la raíz de la diferencia de sus dos encuentros; si no la hay, la de cerca), y avanza hasta ahí. Si falta uno de los dos, O se pone a la
// altura del centro del otro y avanza hasta tocarlo. Todo se centra en el círculo más chico que lo contiene, que en
// Agregada se dibuja (una esfera con el mismo centro y radio, que lleva su forma n) y es la figura con la que el compuesto
// toca a otros. En d, lo que se corrió cada una de las tres (o, s y m).
function trio(O,S,M,n){let om=[0,0];if(S.F.box&&M.F.box){const dx=S.F.box[0]-M.F.box[0],t=choca(mueve(gira(M.F),1,0,-dx),gira(S.F));M=corre(M,1,dx,t);om=[dx,t]}
 else if(!S.F.box&&M.F.box){S=M;M=null}
 if(M&&!M.F.box)M=null;
 let y=0,t=0;
 if(S.F.box&&O.F.box){if(M){const f=y=>choca(O.F,S.F,y)-choca(O.F,M.F,y),G=cajas(S.F.box,M.F.box),a=G[1]-O.F.box[3],b=G[3]-O.F.box[1];
   const r=raices(f,a,b)??cerca(O.F,S.F,M.F,a,b);if(r==null)throw Error('sin altura de contacto');y=r}
  else y=(S.F.box[1]+S.F.box[3]-O.F.box[1]-O.F.box[3])/2;
  t=choca(O.F,une(S.F,...M?[M.F]:[]),y)}
 const o=corre(O,1,t,y),P=[o,S,...M?[M]:[]],U=une(...P.map(c=>c.F)),e=U.box?minimo(U):[0,0,0],Q=P.map(c=>corre(c,1,-e[0],-e[1]));
 const E=Q.flatMap(c=>c.E),C=Q.flatMap(c=>c.C),D=une(...Q.map(c=>c.F)),K=figura([[0,0,e[2]]],[]),d={o:[t-e[0],y-e[1]],s:[-e[0],-e[1]],m:[om[0]-e[0],om[1]-e[1]]};
 return[{E,F:D,C,box:D.box,d},{E,F:K,C:[...C,[0,0,e[2],1,n]],box:K.box,d}]}
// Unificada (v = 2): el objeto con su centro en el origen, el símbolo encima como etiqueta (también centrado) y el
// significado debajo como subetiqueta, a g de él; si no hay símbolo, el significado va centrado. En d, lo que se corrió cada
// una de las tres.
function trio2(O,S,M,g){const al=b=>b?[-(b[0]+b[2])/2,-(b[1]+b[3])/2]:[0,0],dO=al(O.box),dS=al(S.box),o=corre(O,1,...dO),s=corre(S,1,...dS);
 let dM=[0,0];if(M.box)dM=S.box?[-(M.box[0]+M.box[2])/2,s.box[1]-g-M.box[3]]:al(M.box);const m=corre(M,1,...dM);
 return{E:[...o.E,...s.E,...m.E],F:null,C:[],box:cajas(o.box,s.box,m.box),d:{o:dO,s:dS,m:dM}}}
// Tamaños: em del símbolo y del objeto (E1) y del significado (E2), radio de la esfera del objeto (RO; la de otro foco,
// en proporción a su em) y espacio de la subetiqueta (GU), todo en unidades del mundo; cada nivel de anidación, por KH.
const E1=.06,E2=.04,RO=.1,GU=.01,KH=.6,CHICO=1e-9,
 tam=(rol,lv)=>(rol==='g'?E2:E1)*KH**lv,
 // Desagregada y Agregada comparten la disposición cuando sus tres partes son las mismas (focos primarios)
 vistas=(O,S,M,lv,n)=>{const d=trio(O[0],S[0],M[0],n),a=O[1]===O[0]&&S[1]===S[0]&&M[1]===M[0]?d:trio(O[1],S[1],M[1],n);return[d[0],a[1],trio2(O[2],S[2],M[2],GU*KH**lv)]},
 // una forma sin formas adentro es su pieza. Con ellas (A.h), abierta (A.a = 1), su foco (f) va en su lugar y a su tamaño, y
 // su forma final (s, el símbolo) y su forma inicial (g, el significado) un nivel más adentro (lh), tocándose (vistas).
 // Cerrada (A.a = 0) es su forma final, a su tamaño, y cerrada también: m lleva cuánto está abierta la de afuera. Entre las
 // dos, cada vista va de una a otra con A.a, con la disposición de la abierta (d): la forma final pasa de su lugar y tamaño
 // cerrada a los de abierta; el foco y la forma inicial crecen desde su centro en su lugar y se encienden, y la esfera que
 // las contiene en Agregada crece desde el centro de la forma final y se enciende. Así los contactos son exactos al terminar
 // y la disposición no depende de piezas casi nulas. Una forma que se desenfoca encoge y se apaga con su e. Por debajo de
 // CHICO (una milmillonésima de su tamaño, mucho menos que un píxel) no está (VACIO): tan chica, su lugar ya no cabe en la
 // precisión de las posiciones de las demás y no hay contacto que calcular.
 compuesto=(A,rol,lv,lh=lv+1,m=1)=>{const em=tam(rol,lv);if(!A.h)return pieza(A,em,RO*em/E1);
  const a=A.a*m,ks=em/tam('s',lh),en=(B,c)=>B.e>CHICO?c().map(x=>corre(x,B.e,0,0,B.e)):[VACIO,VACIO,VACIO],S=en(A.h.s,()=>compuesto(A.h.s,'s',lh,lh+1,a));
  if(!(a>CHICO))return S.map(x=>corre(x,ks,0,0));
  const O=en(A.h.f,()=>compuesto(A.h.f,rol,lv)),M=en(A.h.g,()=>compuesto(A.h.g,'g',lh)),L=vistas(O,S,M,lv,A);if(a>=1)return L;
  const k=ks+(1-ks)*a,crece=(c,d)=>{if(!c.box)return c;const x=(c.box[0]+c.box[2])/2+d[0],y=(c.box[1]+c.box[3])/2+d[1];return corre(c,a,a*d[0]+(1-a)*x,a*d[1]+(1-a)*y,a)};
  return L.map(({d},v)=>{const s=corre(S[v],k,a*d.s[0],a*d.s[1]),P=[crece(O[v],d.o),s,crece(M[v],d.m)];let F=v<2?une(...P.map(c=>c.F)):null,C=v<2?P.flatMap(c=>c.C):[],box=cajas(...P.map(c=>c.box));
   if(v===1){const R=L[1].C.at(-1)[2],b=s.box,x=b?(1-a)*(b[0]+b[2])/2:0,y=b?(1-a)*(b[1]+b[3])/2:0,K=figura([[x,y,a*R]],[]);C=[...C,[x,y,a*R,a,A]];F=une(F,K);box=cajas(box,K.box)}
   return{E:P.flatMap(c=>c.E),F,C,box}})},
 // la forma de una fila: sus formas inicial y final van a su mismo tamaño (nivel 0); las de ellas, ya a KH
 forma3=T=>compuesto(T,'o',0,0);
