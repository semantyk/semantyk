import numpy as np, itertools
rng=np.random.default_rng(0)
def d(): return 10**rng.uniform(-12,-4)
# element: (name, sampler)
def el(a,s):
    if a=='inf': return lambda: s/d()
    return lambda: a+s*d()
E={'0':el(0,0),'+0':el(0,1),'-0':el(0,-1),'5':el(5,0),'5+':el(5,1),'5-':el(5,-1),
   '-2+':el(-2,1),'+inf':el('inf',1),'-inf':el('inf',-1)}
def classify(x):
    if abs(x)>1e3: return '+inf' if x>0 else '-inf'
    a=round(x,2); r=x-a
    if abs(a)<1e-15: a=0.0
    s='' if abs(r)<1e-300 else ('+' if r>0 else '-')
    return f"{a:g}{s}" if a!=0 else (s+'0' if s else '0')
def outcomes(f,*names,n=3000):
    out=set()
    for _ in range(n):
        try:
            with np.errstate(all='raise'):
                x=f(*[E[k]() for k in names])
            out.add(classify(x))
        except (ZeroDivisionError,FloatingPointError): out.add('sin definir')
    return sorted(out)
def show(op,f,pairs):
    for p in pairs: print(f"{op}{p}: {outcomes(f,*p)}")
show('+',lambda x,y:x+y,[('5','+0'),('5','-0'),('5','0'),('+0','+0'),('+0','-0'),('5+','5-'),('5+','-2+'),('+inf','+inf'),('+inf','-inf'),('+inf','5-'),('+inf','-0')])
show('x',lambda x,y:x*y,[('+0','5'),('+0','-2+'),('+0','-0'),('-0','-0'),('5+','5+'),('5+','-2+'),('5-','-2+'),('+0','+inf'),('-0','+inf'),('0','+inf'),('+inf','-inf'),('5+','+inf')])
show('1/',lambda x:1/x,[('+0',),('-0',),('0',),('+inf',),('-inf',),('5+',),('-2+',)])
show('-',lambda x:-x,[('+0',),('+inf',),('5+',)])
show('^2',lambda x:x*x,[('-0',),('-2+',),('-inf',)])
