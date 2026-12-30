# Curated by Paata Ivanisvili
# exact V of (18) for random polytopes against the lower bound W of s1_cover.cpp with random multipliers
import numpy as np, subprocess
T1=.5+np.pi/12; vp=.5-np.pi/12
def Gcl(s,sg): 
    u=s/np.sqrt(1+s*s); C=1/np.sqrt(1+s*s); return s*(1.5*(1-C**3)/3+sg/3*(u*C+np.arcsin(u))/2)-1.5*u**3/3-sg/3*u*u/2
from scipy.spatial import ConvexHull
rng=np.random.default_rng(11); nn=np.linspace(0,2*np.pi,181)[:-1]+.001; dirs=np.c_[np.cos(nn),np.sin(nn)]; x=np.linspace(0,1,1201); dx=x[1]; rows=[]; Vs=[]; info=[]
for T in range(400):
    k=rng.integers(4,9); sc=10**rng.uniform(-1.5,.4); P=rng.normal(size=(k,3))*np.array([sc*rng.uniform(.2,1),sc*rng.uniform(.2,1),1]); z=P[:,2]; P[:,2]=(z-z.min())/(z.max()-z.min())
    if rng.uniform()<.7: P[:,:2]=P[:,:2]*P[:,2:3]**rng.uniform(.5,1.5)+P[:,2:3]*rng.normal(size=2)*rng.uniform(0,1)
    P[:,:2]-=P[P[:,2].argmin(),:2]; W=np.full((len(nn),len(x)),-1e9)
    for a in range(k):
        for b in range(k):
            if P[b,2]>P[a,2]+1e-9:
                m=(x>=P[a,2]-1e-12)&(x<=P[b,2]+1e-12); t=(x[m]-P[a,2])/(P[b,2]-P[a,2]); q=P[a,:2]+(P[b,:2]-P[a,:2])*t[:,None]; W[:,m]=np.maximum(W[:,m],dirs @ q.T)
    s=np.diff(W,axis=1)/dx; g=(np.where(s<0,Gcl(np.maximum(-s,1e-12),1),-Gcl(np.maximum(s,1e-12),-1))).sum(1)*dx; G=(T1*W[:,-1]-vp*W[:,0]+g).mean()
    y0=P[P[:,2].argmax(),:2]; eta=np.hypot(*y0); om=W.mean(0); rho=np.interp(2/3,x,om)*1.5
    if G>=1/3 or rho>2.8 or eta>5.9: continue
    # perimeter measure by h+h'' on the grid, area = 1/2 int h dP
    d=nn[1]-nn[0]; dP=(np.roll(W,-1,0)+np.roll(W,1,0)-2*np.cos(d)*W)/(2*np.tan(d/2))/np.cos(d/2)*1.0; dP*=2*np.pi*om/np.maximum(dP.sum(0),1e-12); a=.5*(W*dP).sum(0); n1=dirs @ (y0/max(eta,1e-12)); L=((np.sqrt(1+(eta*n1)**2)-1)[:,None]*dP).sum(0)/(2*np.pi)
    xg=2/3+G; c=2/np.maximum(x,.05)**2-1; f=(2-3*x+3*G)*om-(x>xg)*(1.5*c*a/np.pi+3*(x-xg)*L); V=(f[1:]+f[:-1]).sum()*dx/2
    for r in range(3): rows.append((rho,eta,G,rho*10**rng.uniform(-1,.9),rho*rng.uniform(0,.3),rng.uniform(0,.4),max(.35,1-1.6/max(eta**2,1e-9)))); Vs.append(V)
out=subprocess.run(['./s1_cover'],input='\n'.join(' '.join('%.12g'%v for v in r) for r in rows),capture_output=True,text=True).stdout.split(); lb=np.array([float(o) for o in out]); V=np.array(Vs); rh=np.array([r[0] for r in rows]); q=(V-lb)/(1.5*rh**2)
print('bodies',len(V)//3,'min (V-lower bound)/(1.5rho^2)=%.4f'%np.nanmin(q),' min V/(1.5 rho^2)=%.4f'%(V/(1.5*rh**2)).min(),' violations',int((q<-1e-3).sum()))
