import json, os
D=os.path.dirname(os.path.abspath(__file__))
def calificar(ruta):
    try:
        inst=json.load(open(os.path.join(D,"../publico/instancia.json")))
        sel=json.load(open(ruta))
        if not isinstance(sel,list) or not all(isinstance(i,int) for i in sel): raise ValueError
        S=inst["subconjuntos"]
        if any(i<0 or i>=len(S) for i in sel) or len(set(sel))!=len(sel):
            return {"q":0.0,"valido":False,"resuelto":False,"retro":"índices fuera de rango o repetidos"}
        cnt=[0]*inst["universo"]
        for i in sel:
            for e in S[i]: cnt[e]+=1
        falt=sum(1 for c in cnt if c==0); rep=sum(1 for c in cnt if c>1)
        ok= falt==0 and rep==0
        return {"q":1.0 if ok else 0.0,"valido":True,"resuelto":ok,"valor":[falt,rep],
                "retro":"cobertura exacta: correcto" if ok else f"no es exacta: {falt} sin cubrir, {rep} repetidos"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se espera una lista JSON de enteros"}
