# Curated by Paata Ivanisvili
import numpy as np, sys
from scipy.spatial import ConvexHull
X=np.load(sys.argv[1]); H=ConvexHull(X); E=H.equations  # n.x+c<=0
def ray(p,dirs):
    out=[]
    for d in dirs:
        den=E[:,:3] @ d; num=-(E[:,3]+E[:,:3] @ p); m=den>1e-12; out.append((num[m]/den[m]).min())
    return np.array(out)
print('y   xmax(z=0)  sphere   zmax(x=0) z/y  | z at x=0.3,0.6,0.8 (z/y) ')
for y in (0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9):
    p=np.array([0,y,0.]); q=ray(p,[np.array([1,0,0.]),np.array([-1,0,0.]),np.array([0,0,1.]),np.array([0,0,-1.])])
    zz=[]
    for x in (0.3,0.6,0.8):
        pp=np.array([x,y,0]); 
        if (E[:,:3] @ pp+E[:,3]).max()<0: r=ray(pp,[np.array([0,0,1.])])[0]; zz.append('%.3f (%.3f)'%(r,r/y))
        else: zz.append('  -  ')
    print('%.2f  %.4f %.4f  %.4f  %.4f %.4f |'%(y,q[0],q[1],np.sqrt(1-y*y),q[2],q[2]/y),'  '.join(zz))
print('top',X[:,1].max(),'low',X[:,1].min())
