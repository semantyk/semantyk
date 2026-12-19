exec(open('g.py').read().split('cand=np.where')[0])
print(np.histogram(p2,bins=10,range=(0,1))[0]); print(np.histogram(pn,bins=10,range=(0,1))[0])
print('hn hist',np.histogram(hn,bins=10,range=(0,1))[0]); print('h on E1',np.histogram(h[ya==1],bins=10,range=(0,1))[0])
