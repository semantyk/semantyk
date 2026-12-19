import os, math
N=24; KMAX=48
D=os.path.dirname(os.path.abspath(__file__))
def tres_alineados(P):
    S=P
    for i in range(len(S)):
        dirs=set()
        for j in range(len(S)):
            if i==j: continue
            dx,dy=S[j][0]-S[i][0],S[j][1]-S[i][1]
            g=math.gcd(dx,dy); dx//=g; dy//=g
            if dx<0 or (dx==0 and dy<0): dx,dy=-dx,-dy
            if (dx,dy) in dirs: return True
            dirs.add((dx,dy))
    return False
def calificar(ruta):
    try:
        P=[tuple(int(v) for v in l.split()) for l in open(ruta).read().strip().splitlines() if l.strip()]
        if not P or any(len(p)!=2 or not(0<=p[0]<N and 0<=p[1]<N) for p in P) or len(set(P))!=len(P): raise ValueError
        if tres_alineados(P): return {"q":0.0,"valido":False,"resuelto":False,"retro":"hay tres puntos alineados"}
        k=len(P); k0=int(open(os.path.join(D,"K0.txt")).read())
        q=max(0.0,min(1.0,(k-k0)/(KMAX-k0)))
        return {"q":q,"valido":True,"resuelto":k>=KMAX,"valor":k,"retro":f"válido; {k} puntos"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se esperan líneas 'x y' con enteros de 0 a 23, sin repetir"}
