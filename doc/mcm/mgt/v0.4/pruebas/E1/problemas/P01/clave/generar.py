import random, json, os
D=os.path.dirname(os.path.abspath(__file__)); random.seed(20261215)
U=90; sets=[]
perm=list(range(U)); random.shuffle(perm)
# solución plantada: 15 subconjuntos de 6
sol=[sorted(perm[i*6:(i+1)*6]) for i in range(15)]
sets+= sol
while len(sets)<400:
    k=random.choice([4,5,6,7,8]); sets.append(sorted(random.sample(range(U),k)))
idx=list(range(len(sets))); random.shuffle(idx)
pub=[sets[i] for i in idx]
plant=sorted(idx.index(i) for i in range(15))
json.dump({"universo":U,"subconjuntos":pub},open(os.path.join(D,"../publico/instancia.json"),"w"))
json.dump(plant,open(os.path.join(D,"testigo.json"),"w"))
