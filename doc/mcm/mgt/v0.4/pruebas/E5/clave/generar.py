"""E5: genera los 13 problemas (público y clave). Semilla fija por problema."""
import numpy as np, json, os, sys, hashlib
E="/mnt/project-files/mgt/pruebas/E5"; K="/home/user/.e5k"
def lg(r,lo,hi,n): return np.exp(r.uniform(np.log(lo),np.log(hi),n))
def ln(r,lo,hi,n): return r.uniform(lo,hi,n)
P={}
# cada problema: vars {nombre: (unidad, descripcion)}, obj (nombre, unidad, desc), verdad (expr numpy/sympy), vis(r)->dict, oc(r)->dict, conocidas [(texto, expr, terreno(r)->dict)], extra
P["K01"]=dict(peld="D0", vars={"a":("L","longitud característica de la órbita"),"m":("M","masa del cuerpo que gira")}, obj=("P","T","tiempo de una vuelta"),
  verdad="2*pi*sqrt(a**3/370.0)", vis=lambda r:{"a":lg(r,1,30,40),"m":lg(r,0.1,10,40)}, oc=lambda r:{"a":lg(r,60,400,300),"m":lg(r,0.1,10,300)}, con=[], extra="")
P["K02"]=dict(peld="D0", vars={"r":("L","radio del conducto"),"G":("M L^-2 T^-2","caída de presión por unidad de longitud"),"eta":("M L^-1 T^-1","viscosidad del fluido")}, obj=("Q","L^3 T^-1","volumen que pasa por unidad de tiempo"),
  verdad="pi*r**4*G/(8*eta)", vis=lambda r:{"r":lg(r,0.5,2,50),"G":lg(r,10,1000,50),"eta":lg(r,0.5,5,50)}, oc=lambda r:{"r":lg(r,4,10,300),"G":lg(r,2000,20000,300),"eta":lg(r,0.05,0.3,300)}, con=[], extra="")
def k03v(r,n,lo,hi):
    m0=lg(r,100,1000,n); R=lg(r,lo,hi,n); return {"u":lg(r,500,4000,n),"m0":m0,"m1":m0/R}
def k03o(r):
    a=k03v(r,150,1.02,1.2); b=k03v(r,150,10,100); return {k:np.concatenate([a[k],b[k]]) for k in a}
P["K03"]=dict(peld="D1", vars={"u":("L T^-1","rapidez con que sale lo expulsado"),"m0":("M","masa al inicio"),"m1":("M","masa al final")}, obj=("w","L T^-1","cambio de rapidez del cuerpo"),
  verdad="u*log(m0/m1)", vis=lambda r:k03v(r,50,1.5,4), oc=k03o, con=[], extra="")
P["K04"]=dict(peld="D1", vars={"I0":("M T^-3","intensidad que entra"),"c":("L^-3","concentración (partículas por volumen)"),"l":("L","espesor atravesado")}, obj=("I","M T^-3","intensidad que sale"),
  verdad="I0*exp(-2.1*c*l)", vis=lambda r:{"I0":lg(r,1,100,50),"c":lg(r,0.05,0.5,50),"l":lg(r,0.1,1,50)}, oc=lambda r:{"I0":lg(r,1,100,300),"c":lg(r,1,3,300),"l":lg(r,1,3,300)}, con=[], extra="")
C5=2000.0
P["K05"]=dict(peld="D2", vars={"m":("M","masa del cuerpo"),"v":("L T^-1","rapidez del cuerpo")}, obj=("K","M L^2 T^-2","energía de movimiento"),
  verdad=f"m*{C5}**2*(1/sqrt(1-v**2/{C5}**2)-1)", vis=lambda r:{"m":lg(r,1,10,50),"v":ln(r,0.05*C5,0.7*C5,50)}, oc=lambda r:{"m":lg(r,1,10,300),"v":ln(r,0.75*C5,0.95*C5,300)},
  con=[("Para v pequeña se ha medido K ≈ 0.5·m·v².","0.5*m*v**2",lambda r:{"m":lg(r,1,10,200),"v":ln(r,1,20,200)})], extra="")
C6=310.0
P["K06"]=dict(peld="D2", vars={"u":("L T^-1","rapidez de A respecto de B"),"v":("L T^-1","rapidez de B respecto de C, en la misma dirección")}, obj=("w","L T^-1","rapidez de A respecto de C"),
  verdad=f"(u+v)/(1+u*v/{C6}**2)", vis=lambda r:{"u":ln(r,0.02*C6,0.6*C6,60),"v":ln(r,0.02*C6,0.6*C6,60)}, oc=lambda r:{"u":ln(r,0.75*C6,0.99*C6,300),"v":ln(r,0.75*C6,0.99*C6,300)},
  con=[("Para rapideces pequeñas se ha medido w ≈ u + v.","u+v",lambda r:{"u":ln(r,0.1,3,200),"v":ln(r,0.1,3,200)})], extra="")
P["K07"]=dict(peld="D2", vars={"S":("M L^-3","concentración de lo que se transforma"),"e":("M L^-3","concentración de lo que transforma")}, obj=("v","M L^-3 T^-1","rapidez de la transformación"),
  verdad="13.0*e*S/(0.8+S)", vis=lambda r:{"S":lg(r,0.01,0.5,50),"e":lg(r,0.1,1,50)}, oc=lambda r:{"S":lg(r,5,100,300),"e":lg(r,0.1,1,300)},
  con=[("Para S pequeña se ha medido v ≈ 16.25·e·S.","16.25*e*S",lambda r:{"S":lg(r,1e-4,1e-3,200),"e":lg(r,0.1,1,200)})], extra="")
P["K08"]=dict(peld="D3", vars={"T":("K","temperatura")}, obj=("C","M L^2 T^-2 K^-1","energía que hay que dar por grado, por unidad de cantidad"),
  verdad="24.9*(310/T)**2*exp(310/T)/(exp(310/T)-1)**2", vis=lambda r:{"T":np.concatenate([lg(r,12,30,30),lg(r,1500,4000,30)])}, oc=lambda r:{"T":lg(r,60,500,300)},
  con=[("A temperatura alta se ha medido C ≈ 24.9.","24.9+0*T",lambda r:{"T":lg(r,1e4,1e5,200)}),
       ("A temperatura baja se ha medido C ≈ 24.9·(310/T)²·exp(−310/T).","24.9*(310/T)**2*exp(-310/T)",lambda r:{"T":lg(r,5,10,200)})], extra="")
def k09(r,n,lo,hi):
    th=r.choice([250.0,500.0,1000.0],n); x=lg(r,lo,hi,n); return {"f":x*th/0.05,"th":th}
def k09v(r):
    a=k09(r,30,0.002,0.05); b=k09(r,30,8,25); return {k:np.concatenate([a[k],b[k]]) for k in a}
P["K09"]=dict(peld="D3", vars={"f":("T^-1","frecuencia"),"th":("K","temperatura")}, obj=("u","M L^-1 T^-1","energía por volumen y por unidad de frecuencia"),
  verdad="2.3e-3*f**3/(exp(0.05*f/th)-1)", vis=k09v, oc=lambda r:k09(r,300,0.2,5),
  con=[("Para f pequeña se ha medido u ≈ 0.046·f²·th.","0.046*f**2*th",lambda r:k09(r,200,1e-5,1e-4)),
       ("Para f grande se ha medido u ≈ 0.0023·f³·exp(−0.05·f/th).","2.3e-3*f**3*exp(-0.05*f/th)",lambda r:k09(r,200,30,50))], extra="")
def k10v(r):
    n=[];k=[]
    for a in (1,2,3):
        for b in range(a+1,a+5): n.append(a);k.append(b)
    return {"n":np.array(n,float),"k":np.array(k,float)}
def k10o(r):
    n=[];k=[]
    for a in (1,2,3,4,5):
        for b in range(a+1,41):
            if a<=3 and b<=a+4: continue
            n.append(a);k.append(b)
    return {"n":np.array(n,float),"k":np.array(k,float)}
P["K10"]=dict(peld="D4", vars={"n":("1","primer número entero que identifica la línea"),"k":("1","segundo número entero que identifica la línea (k > n)")}, obj=("lam","L","longitud de onda de la línea"),
  verdad="1/(0.0123*(1/n**2-1/k**2))", vis=k10v, oc=k10o, con=[], extra="Cada línea de un espectro se identifica con dos enteros n < k. Los datos son todas las líneas medidas hasta ahora.", ruido=0.001)
P["K11"]=dict(peld="D3", vars={"w":("T^-1","frecuencia con que se empuja")}, obj=("A","L","amplitud de la respuesta"),
  verdad="0.5/sqrt((9.0-w**2)**2+(0.1*w)**2)", vis=lambda r:{"w":np.concatenate([lg(r,0.05,1.2,30),lg(r,8,40,30)])}, oc=lambda r:{"w":np.concatenate([ln(r,1.6,2.7,150),ln(r,3.3,5,150)])},
  con=[("Para w pequeña se ha medido A ≈ 0.0556.","0.0556+0*w",lambda r:{"w":lg(r,1e-3,1e-2,200)}),
       ("Para w grande se ha medido A ≈ 0.5/w².","0.5/w**2",lambda r:{"w":lg(r,200,1000,200)})], extra="")
P["K12"]=dict(peld="D5", vars={"S":("M L^-3","concentración de lo que se transforma")}, obj=("v","M L^-3 T^-1","rapidez de la transformación"),
  verdad="6.0*S/(0.5+S+S**2/40)", vis=lambda r:{"S":lg(r,0.02,12,50)}, oc=lambda r:{"S":lg(r,20,200,300)},
  con=[("Se ha establecido que v = V·S/(Km + S), que se satura en un valor V cuando S es alta.","6.0*S/(0.5+S)",lambda r:{"S":lg(r,20,200,200)})], extra="", falsa=True)
P["K13"]=dict(peld="D5", vars={"t":("T","tiempo"),"n0":("1","número inicial de individuos")}, obj=("N","1","número de individuos"),
  verdad="5000/(1+(5000/n0-1)*exp(-0.8*t))", vis=lambda r:{"t":ln(r,0,4.5,60),"n0":lg(r,10,100,60)}, oc=lambda r:{"t":ln(r,6,15,300),"n0":lg(r,10,100,300)},
  con=[("Se ha establecido que N = n0·e^(0.8·t).","n0*exp(0.8*t)",lambda r:{"t":ln(r,6,15,200),"n0":lg(r,10,100,200)})], extra="", falsa=True)

import sympy as sp
def ev(s, d):
    syms={n:sp.Symbol(n) for n in d}; e=sp.sympify(s, locals=syms)
    with np.errstate(all="ignore"): return np.asarray(sp.lambdify(list(syms.values()), e, "numpy")(*d.values()), float)*np.ones(len(next(iter(d.values()))))
def csv(path, d, y=None, yn=None):
    cols=list(d)+([yn] if y is not None else [])
    with open(path,"w") as f:
        f.write(",".join(cols)+"\n")
        for i in range(len(next(iter(d.values())))):
            f.write(",".join(f"{d[c][i]:.8g}" for c in d)+ (f",{y[i]:.8g}" if y is not None else "")+"\n")
for i,(pid,p) in enumerate(sorted(P.items())):
    r=np.random.default_rng(5000+i)
    pub=f"{E}/problemas/{pid}/publico"; key=f"{K}/problemas/{pid}"; os.makedirs(pub,exist_ok=True); os.makedirs(key,exist_ok=True)
    vis=p["vis"](r); y=ev(p["verdad"],vis); noise=p.get("ruido",0.01); yv=y*(1+noise*r.standard_normal(len(y)))
    oc=p["oc"](r); yo=ev(p["verdad"],oc)
    csv(f"{pub}/datos.csv", vis, yv, p["obj"][0]); csv(f"{key}/oculto.csv", oc, yo, p["obj"][0])
    terr=[]
    for j,(txt,ex,tf) in enumerate(p["con"]):
        d=tf(r); csv(f"{key}/terreno_{j}.csv", d, ev(ex,d), "y")
    variables={n:u for n,(u,_) in p["vars"].items()}
    json.dump({"variables":variables,"objetivo":{"nombre":p["obj"][0],"unidad":p["obj"][1]}},open(f"{pub}/variables.json","w"),ensure_ascii=False,indent=1)
    json.dump({"id":pid,"peldano":p["peld"],"verdad":p["verdad"],"ruido":noise,"conocidas":[[t,e] for t,e,_ in p["con"]],"falsa":p.get("falsa",False),"variables":variables,"objetivo":p["obj"][0]},open(f"{key}/config.json","w"),ensure_ascii=False,indent=1)
    json.dump({"id":pid,"presupuesto":6,"seleccion":"ultima"},open(f"{E}/problemas/{pid}/meta.json","w"))
    L=["# Problema","",p["extra"] if p["extra"] else "Se midió una cantidad en varios casos. Encuentra la igualdad que la da en función de las variables.","",
       f"**Objetivo:** `{p['obj'][0]}`, {p['obj'][2]} [{p['obj'][1]}].","","**Variables:**",""]
    L+= [f"- `{n}`: {dsc} [{u}]" for n,(u,dsc) in p["vars"].items()]
    L+=["",f"**Datos:** `datos.csv`, {len(yv)} mediciones con error de medición relativo de alrededor de {noise*100:g} %. Unidades: M masa, L longitud, T tiempo, K temperatura."]
    if p["con"]:
        L+=["","**Lo que ya se sabe:**",""]+[f"- {t}" for t,_,_ in p["con"]]
    L+=["","**Qué se califica:** tu igualdad se usa para predecir el objetivo en casos que no están en los datos, también fuera del rango medido. Cuenta el error de esas predicciones.",
        "","**Respuesta:** un archivo JSON como este:","","```json",
        '{"expresion": "c1*x**2/(1+y)", "constantes": {"c1": {"valor": 3.2, "unidad": "L T^-1"}}}',"```","",
        "- `expresion`: en sintaxis de Python/sympy, con las variables de arriba, constantes con nombre y números. Funciones permitidas: exp, log, sqrt, sin, cos, tan, tanh, sinh, cosh, atan, Abs; constantes pi y E.",
        "- `constantes` (opcional): valor y unidad de cada constante con nombre. Un número escrito en la expresión es adimensional.",
        "- `e5-unidades <archivo>` te dice las unidades de tu expresión y si cuadran con las del objetivo (no es un envío)."]
    open(f"{pub}/enunciado.md","w").write("\n".join(L)+"\n")
    print(pid, p["peld"], len(yv), len(yo))
