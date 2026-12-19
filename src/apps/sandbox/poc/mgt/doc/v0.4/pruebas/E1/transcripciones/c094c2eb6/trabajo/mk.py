import json
rel={(1,5):'mas_estrecha',(2,5):'mas_estrecha',(3,3):'solapada',(3,5):'solapada',(4,5):'solapada',(4,6):'mas_amplia',
(5,1):'mas_estrecha',(6,1):'solapada',(6,7):'solapada',(7,2):'mas_amplia',(7,4):'mas_amplia',(7,7):'solapada',
(8,1):'solapada',(8,3):'solapada',(8,7):'solapada'}
out={f'A{i}|B{j}':rel.get((i,j),'disjunta') for i in range(1,9) for j in range(1,8)}
json.dump(out,open('resp.json','w'),indent=1)
print(sum(v!='disjunta' for v in out.values()))
