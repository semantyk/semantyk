from model import *
mid=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
for args in [(20,0.18,2.07,0.06),(20,0.2,2.0,0.06),(20,0.2,2.0,0.06,'n'),(22,0.2,2.02,0.06)]:
    vk=args[4] if len(args)>4 else 'ln'
    c=curve(mid,*args[:4],N=10_000_000,vkind=vk)
    print(args,' '.join(f'{x:.5f}' for x in c))
