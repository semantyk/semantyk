import json, os
D=os.path.dirname(os.path.abspath(__file__))
REL={"equivalente","mas_amplia","mas_estrecha","solapada","disjunta"}
def f1(pred,true):
    tp=sum(1 for k in true if true[k]!="disjunta" and pred[k]==true[k])
    pp=sum(1 for k in pred if pred[k]!="disjunta"); tt=sum(1 for k in true if true[k]!="disjunta")
    if tp==0: return 0.0
    p,r=tp/pp,tp/tt; return 2*p*r/(p+r)
def calificar(ruta, crudo=False):
    try:
        true=json.load(open(os.path.join(D,"relaciones.json")))
        pred=json.load(open(ruta))
        if not isinstance(pred,dict) or set(pred)!=set(true) or any(v not in REL for v in pred.values()): raise ValueError
        f=f1(pred,true)
        b=0.0 if crudo else float(open(os.path.join(D,"F1_base.txt")).read())
        q=max(0.0,min(1.0,(f-b)/(1-b)))
        return {"q":f if crudo else q,"valido":True,"resuelto":f>=0.999,"valor":round(f,4),"retro":"formato válido; se califica al final"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se esperan las 56 claves 'Ai|Bj' con una de las cinco relaciones"}
