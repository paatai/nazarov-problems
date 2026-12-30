# Curated by Paata Ivanisvili
import numpy as np, sys
from dc2 import grid,solve
p=float(sys.argv[1]); pp=p/(p-1); rng=np.random.default_rng(int(sys.argv[2])); worst=9
sg=np.array([.005,.02,.035,.05,.08,.11,.14,.17,.24,.31,.38,.45,.6,.75,.9])
trip=[(0,1,2),(1,2,3),(3,4,5),(4,5,6),(5,6,7),(7,8,9),(8,9,10),(9,10,11),(11,12,13),(12,13,14)]
for tr in range(int(sys.argv[3])):
    M=int(rng.integers(1,5)); kind=int(rng.integers(0,5)); f={}
    for k in range(-M,M+1): f[k]=(rng.normal()+1j*rng.normal())*rng.choice([.2,1,1,3])
    if kind in(1,3):
        for k in range(1,M+1): f[-k]=np.conj(f[k])
        f[0]=f[0].real
    if kind in (2,3): f[0]=0
    if kind==4:
        for k in range(-M,1): f[k]=0
    L=[]; bad=0
    for s in sg:
        x0=None; a=None
        for D in (M+1,M+3):
            m=np.arange(-D,D+1); fv=np.array([f.get(-k,0) for k in m],complex); Y=grid(96,40)
            if a is not None:
                b=np.zeros(len(m),complex)
                for k,v in zip(m0,a): b[k+D]=v
                b=b*np.exp(pp*m**2*s/2); x0=np.concatenate([b.real,b.imag])
            l,x,i,dec,K=solve(fv,m,s,pp,Y,x0,it=40); a=(x[:len(m)]+1j*x[len(m):])*np.exp(-pp*m**2*s/2); m0=m
        L.append(l); bad=max(bad,dec if i>=39 else 0)
    L=np.array(L); sl=-(L[1]-L[0])/(sg[1]-sg[0])
    dd=[]
    for i,j,k in trip:
        s1=(L[j]-L[i])/(sg[j]-sg[i]); s2=(L[k]-L[j])/(sg[k]-sg[j]); dd.append(2*(s2-s1)/(sg[k]-sg[i]))
    dd=np.array(dd); r=dd.min()/sl**2; sl_end=-(L[-1]-L[-2])/(sg[-1]-sg[-2]); smax=max(-(L[i+1]-L[i])/(sg[i+1]-sg[i]) for i in range(len(sg)-1))
    worst=min(worst,r)
    print('p',p,'tr',tr,'M',M,'kind',kind,'slope0 %.3f end %.3f max/first %.4f'%(sl,sl_end,smax/sl),'min d2/slope^2 %.5f'%r,'d2',np.round(dd,3),'bad %.0e'%bad,'worst %.5f'%worst,flush=True)
