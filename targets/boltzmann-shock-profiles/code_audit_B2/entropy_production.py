# Curated by Paata Ivanisvili
# Lemmas 6.1 and 6.2: the entropy production must diverge if (a) all mass, (b) a fixed fraction of the mass concentrates on the plane xi = 0
# (not as a Dirac mass), (c) fast particles of fixed density cross a cold gas of density rho -> infinity with bounded energy density.
# For a density h: D(h) = (1/4) int |g|(h'h*'-hh*)log(h'h*'/hh*) = (1/2) E |g| log(h h*/(h' h*')) for v,v* ~ h, sigma uniform (Monte Carlo).
import numpy as np
rng=np.random.default_rng(7); N=400000
def g3(v,s1,s2): return np.exp(-v[:,0]**2/2/s1**2-(v[:,1]**2+v[:,2]**2)/2/s2**2)/((2*np.pi)**1.5*s1*s2**2)
class Mix:
    def __init__(s,w,c,s1,s2): s.w=np.array(w)/sum(w); s.c=np.array(c,float); s.s1=s1; s.s2=s2
    def sample(s,n):
        k=rng.choice(len(s.w),n,p=s.w); z=rng.standard_normal((n,3)); z[:,0]*=np.array(s.s1)[k]; z[:,1:]*=np.array(s.s2)[k][:,None]; return z+s.c[k]
    def logpdf(s,v):
        L=np.stack([np.log(w)-(v[:,0]-c[0])**2/2/a**2-((v[:,1]-c[1])**2+(v[:,2]-c[2])**2)/2/b**2-np.log((2*np.pi)**1.5*a*b*b) for w,c,a,b in zip(s.w,s.c,s.s1,s.s2)]); m=L.max(0); return m+np.log(np.exp(L-m).sum(0))
def D(h):
    v,w=h.sample(N),h.sample(N); s=rng.standard_normal((N,3)); s/=np.linalg.norm(s,axis=1)[:,None]; g=np.linalg.norm(v-w,axis=1); c=(v+w)/2; a=c+g[:,None]/2*s; b=c-g[:,None]/2*s
    X=0.5*g*(h.logpdf(v)+h.logpdf(w)-h.logpdf(a)-h.logpdf(b)); return X.mean(),X.std()/np.sqrt(N)
eps=[0.3,0.1,0.03,0.01,0.003,0.001]
print("eps:                                        "+"".join(f"{e:>14}" for e in eps))
def row(name,f): print(f"{name:44s}"+"".join("%9.3f(%.3f)"%f(e) for e in eps))
row("Maxwellian (check, 0)",lambda e:D(Mix([1],[[0.3,0,0]],[1],[1])))
row("(a) all mass near xi=0",lambda e:D(Mix([1],[[0,0,0]],[e],[1])))
row("(b) half of the mass near xi=0",lambda e:D(Mix([1,1],[[0,0,0],[0,0,0]],[e,1],[1,1])))
row("(b') 5% of the mass near xi=0",lambda e:D(Mix([1,19],[[0,0,0],[0,0,0]],[e,1],[1,1])))
def c(e):   # rho = 1/eps^2: cold part density rho, temperature eps^2 (energy density 3), fast part density 1 at velocity 2
    r=1/e**2; d,se=D(Mix([r,1],[[0,0,0],[2,0,0]],[e,1],[e,1])); return ((r+1)*d,(r+1)*se)
row("(c) D(f) = rho D(f/rho), rho = 1/eps^2",c)
