import sys,pickle;sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
from PIL import Image,ImageDraw
z=pickle.load(open(sys.argv[1],'rb'))
s,w,mn=check(z); z=z.copy(); z[:N]-=mn[0]; z[N:2*N]-=mn[1]
S=120; im=Image.new('RGB',(int(s*S)+20,int(s*S)+20),'white'); d=ImageDraw.Draw(im)
T=lambda p:(10+p[0]*S,10+(s-p[1])*S)
d.rectangle([T((0,s)),T((s,0))],outline='black')
x,y,t=unpack(z)
for k,P in enumerate(corners(z)):
    ang=(t[k]%(np.pi/2))
    col='lightblue' if min(ang,np.pi/2-ang)<0.01 else 'salmon'
    d.polygon([T(p) for p in P],fill=col,outline='black')
    d.text(T((x[k],y[k])),str(k),fill='black')
im.save(sys.argv[2]); print(s)
