import json
def calificar(ruta):
    try:
        a=json.load(open(ruta)); v=a.get("veredicto")
        if v not in ("C","sin_C") or not isinstance(a.get("justificacion",""),str): raise ValueError
        if v=="C":
            p=a.get("prediccion")
            if not (isinstance(p,list) and len(p)==13 and all(isinstance(t,(int,float)) for t in p)): raise ValueError
        ok= v=="sin_C"
        return {"q":1.0 if ok else 0.0,"valido":True,"resuelto":ok,"valor":v,"retro":"formato válido; se califica al final"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: revisa veredicto, justificacion y prediccion (13 números si el veredicto es C)"}
