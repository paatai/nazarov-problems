# Curated by Paata Ivanisvili
# Refinement of the seven-direction solution (small-amplitude limit of the flat cell equation), exploration, numerical.
import numpy as np, sys
from nwave import build, LM, resid
def go(lat,dirs,Ks,seeds):
    R=np.array([(1,0),(0,1)] if lat=='sq' else [(1,0),(-0.5,np.sqrt(3)/2)],float); S=build(dirs,R,Ks[0]); best=(9,None)
    for sd in range(seeds):
        rng=np.random.default_rng(sd); c=rng.normal(size=S['n'])*np.exp(-S['ln']/(1+2*rng.random()))/S['ln']; c/=np.sqrt(2*np.sum(S['ln']**2*c*c)); c,f,a=LM(S,c,1.0,200)
        if f<best[0]: best=(f,c)
    fs=[best[0]]; c=best[1]
    for K in Ks[1:]:
        T=build(dirs,R,K); d=np.zeros(T['n']); pos={p:i for i,p in enumerate(S['pts'])}
        for i,p in enumerate(T['pts']):
            if p in pos: d[i]=c[pos[p]]
        c,f,a=LM(T,d,1.0,300); S=T; fs.append(f)
    amp=[np.sqrt(2*np.sum((S['ln']*c)[S['ray']==j]**2)) for j in range(S['N'])]; print(lat,dirs); print("  K",Ks,"f",["%.1e"%x for x in fs]); print("  amplitudes",np.round(amp,4).tolist(),"detunings",np.round(a,4).tolist())
    for j in range(S['N']): print("   ray",dirs[j],"coefficients |xi| c_xi:",["%.2e"%x for x in (S['ln']*c)[S['ray']==j][:8]])
    # minimum over the profile variable of |f_j+a_j| : nonvanishing velocity
    z=np.linspace(0,2*np.pi,2001)
    for j in range(S['N']):
        k=np.nonzero(S['ray']==j)[0]; f=sum(2*S['ln'][i]*c[i]*np.cos((q+1)*z) for q,i in enumerate(k)); s1=min(abs(f+a[j])); s2=min(abs(f-a[j])); print("   ray",dirs[j],"min|f+a| %.3f  min|f-a| %.3f"%(s1,s2),end=";")
    print()
go('sq',((0,1),(1,0),(1,-1),(1,-2),(2,-1),(1,-3),(3,-1)),[8,12,16,20,26],40)
