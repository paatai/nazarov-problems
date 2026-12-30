# Curated by Paata Ivanisvili
# Lemma 4.1 (a), (c) with log1p (no cancellation); the first run of test_line.py had rounding errors for ab/t^2 < 1e-12
import numpy as np
rng=np.random.default_rng(6);N=4000000
def lg(w): # log|1+w| for complex w, accurate for small w
    return .5*np.log1p(2*w.real+abs(w)**2)
for trial in range(3):
    a=np.exp(rng.uniform(-12,0,N));b=np.exp(rng.uniform(-12,0,N));al=b/(a+b);be=a/(a+b)
    xi=.8*b*np.exp(rng.exponential([.05,1.5,6][trial],N)); eta=rng.uniform(-1,1,N)*xi*(1/200)/np.sqrt(1-1/200**2); x=xi+1j*eta;t=abs(x)
    F=al*lg(a/x)+be*lg(-b/x); q=F*t*(t+a)/(a*b); i=np.nanargmax(q)
    print('(a) max Phi t(t+a)/(ab) = %.6f (bound -0.05) at a=%.3g b=%.3g x/b=%.4f+%.4fi'%(q[i],a[i],b[i],xi[i]/b[i],eta[i]/b[i]))
    z=np.exp(rng.uniform(-14,4,N)+1j*rng.uniform(-np.pi,np.pi,N));t=abs(z);F=al*lg(a/z)+be*lg(-b/z); r=F*2*t*t/(a*b); j=np.nanargmax(r)
    print('(c) max Phi 2t^2/(ab) = %.9f (bound 1); relative rounding there: ab/t^2 = %.2g'%(r[j],(a*b/t**2)[j]))
