# Curated by Paata Ivanisvili
import numpy as np
def run(G,X,a,seed=3):
    rng=np.random.default_rng(seed); h=2*X/G; x=-X+h*(np.arange(G)+.5); xs=np.meshgrid(x,x,x,indexing='ij'); k=np.fft.fftfreq(G,d=h)*2*np.pi; ks=np.meshgrid(k,k,k,indexing='ij'); r=np.sqrt(sum(y*y for y in xs))
    g=0
    for _ in range(3):
        c=rng.normal(size=3); c*=2.5/np.linalg.norm(c); x0=rng.normal(size=3)*.4
        g=g+rng.normal()*np.exp(-.5*sum((xs[i]-x0[i])**2 for i in range(3)))*np.cos(sum(c[i]*xs[i] for i in range(3))+rng.uniform(0,6))
    gh=np.fft.fftn(g); H=[[np.fft.ifftn(-ks[i]*ks[j]*gh).real for j in range(3)] for i in range(3)]
    tr=sum(H[i][i] for i in range(3)); sq=sum(H[i][j]**2 for i in range(3) for j in range(3)); val=ab=0
    for i in range(3):
        for j in range(3):
            E=r**(-a)*((i==j)-a*xs[i]*xs[j]/r**2); c_=sum(H[i][l]*H[l][j] for l in range(3))-tr*H[i][j]+(.5*(tr**2-sq) if i==j else 0)
            val+=(E*c_).sum()*h**3; ab+=np.abs(E*c_).sum()*h**3
    return val,ab
for a in (.5,.9):
    p=None
    for G in (48,72,96,144,192):
        v,ab=run(G,8.,a); print('a=%.1f G=%3d  int = %+.3e  (abs %.1e)'%(a,G,v,ab), '' if p is None else ' observed order %.2f (expected 3-a = %.1f)'%(np.log(abs(p[1]/v))/np.log(G/p[0]),3-a)); p=(G,v)
