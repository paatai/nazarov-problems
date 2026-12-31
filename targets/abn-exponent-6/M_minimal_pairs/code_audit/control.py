# Curated by Paata Ivanisvili
# control for island.py: a NON-convex p (bump in the middle of the gap) must give an island; the same height made convex must not
import numpy as np
from island import lam,solve,comps
n=1500;B=3.;dx=2*B/n;x=-B+(np.arange(n)+.5)*dx;S=[(-1.5,-1.),(1.,1.5)];inS=((x>-1.5)&(x<-1))|((x>1)&(x<1.5));g=.6;M=.2;A=lam(n,dx)
for nm,p in (('bump 1.3g in the middle (not convex)',.3*g+g*np.exp(-(x/.15)**2)),('bump .97g (below the threshold, not convex)',.0*x+.97*g*np.exp(-(x/.15)**2)),('constant .97g in the gap (convex)',np.where(np.abs(x)<1,.97*g,0.)),('convex, 1.3g at the ends, .3g in the middle',np.where(np.abs(x)<1,.3*g+g*x**2,0.))):
    f=np.where(inS,g+M,np.minimum(g+M,p))-g; Om,act,it=solve(A,f); ch=np.diff(np.r_[0,act.astype(int),0]); iv=[(round(x[i],2),round(x[j-1],2)) for i,j in zip(np.where(ch==1)[0],np.where(ch==-1)[0])]; print(nm,'-> components of Z:',iv)
