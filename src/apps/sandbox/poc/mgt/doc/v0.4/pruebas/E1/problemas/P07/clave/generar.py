import random, os, json, unicodedata
D=os.path.dirname(os.path.abspath(__file__)); pub=os.path.join(D,"../publico"); random.seed(101)
base=["Álamo","Bahía","Cañada","Encino","Fresno","Junco","Laurel","Mezquite","Nogal","Ocote","Palma","Roble","Sabino","Tule","Zapote","Huizache","Cedro","Pino","Ciprés","Olmo"]
pref=["Norte","Sur","Alto","Bajo"]
names=[]
while len(names)<40:
    n=f"{random.choice(base)} {random.choice(pref)}"
    if n not in names: names.append(n)
def plain(s): return unicodedata.normalize("NFKD",s).encode("ascii","ignore").decode().upper()
ids=[f"ST{100+i:03d}" for i in range(40)]
tC=[round(random.uniform(8,32),1) for _ in names]; pmm=[round(random.uniform(0,250),1) for _ in names]
A=[(random.choice([n, n.lower(), n.upper(), " "+n+" "]), round(t*9/5+32,2)) for n,t in zip(names,tC)]
B=[(i, plain(n), round(p/25.4,4)) for i,n,p in zip(ids,names,pmm)]
random.shuffle(A); random.shuffle(B)
with open(pub+"/tabla_A.csv","w") as f:
    f.write("estacion;temperatura_media_F\n"); [f.write(f"{n};{t}\n") for n,t in A]
with open(pub+"/tabla_B.csv","w") as f:
    f.write("id,nombre,precipitacion_in\n"); [f.write(f"{i},{n},{p}\n") for i,n,p in B]
json.dump({i:[t,p] for i,t,p in zip(ids,tC,pmm)},open(D+"/verdad.json","w"))
