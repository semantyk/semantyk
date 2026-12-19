def prefijo_valido(x, C=2):
    """Largo del prefijo más largo de x (lista de ±1, x[0] es el término 1) con discrepancia <= C
    en todas las progresiones homogéneas d, 2d, 3d, ..."""
    n=len(x); s=[0]*(n+1)
    for m in range(1,n+1):
        v=x[m-1]
        # actualizar todas las d que dividen m
        d=1
        divs=[]
        while d*d<=m:
            if m%d==0:
                divs.append(d)
                if d*d!=m: divs.append(m//d)
            d+=1
        for d in divs:
            s[d]+=v
            if abs(s[d])>C: return m-1
    return n
