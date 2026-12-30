# Curated by Paata Ivanisvili
# R(f) = int log(f hh^(d+1)) dm - int log(g k^(d+1)) dm' - log(|Pi L|/|L|), every d; dm = f hh/(d|L|), dm' = g k/(d|L|), L = Z(f). Zonal f, floating point.
# For solutions R(f_K) = S(K)-S(Pi K). Second variation at f = 1 for a harmonic of degree l is printed too.
import numpy as np
src=open('../integration/n108/paper/projection-body-entropy/code/test_monotone_revolution.py').read().split("bad=0;tot=0")[0]
exec(src)
rng=np.random.default_rng(4242)
for d in range(3,9):
    s=setup(d,Lmax=240,n=700);t=s['t'];w=s['w']
    def R(f):
        k,g,a,b=cosine(s,f)
        if min(a,b)<=0 or g.min()<1e-13: return None
        hh,gg,a2,b2=cosine(s,g)
        if min(a2,b2)<=0: return None
        V=(w*k*g).sum();V2=(w*hh*gg).sum();m=w*f*hh/(w*f*hh).sum();mp=w*g*k/V
        return (m*np.log(f*hh**(d+1))).sum()-(mp*np.log(g*k**(d+1))).sum()-np.log(V2/V)
    out=[]
    for kk in range(600):
        kind=kk%4
        if kind==0: q=sum(rng.normal()*rng.uniform(0,3)/(j+1)*eval_gegenbauer(2*(j+1),0.5,t) for j in range(7))
        elif kind==1: q=np.log(rng.uniform(.001,.1)+np.exp(-((abs(t)-rng.uniform(0,1))/rng.uniform(.05,.4))**2))
        elif kind==2: q=np.log(1e-3+np.exp(-(t/rng.uniform(.06,.4))**2)+rng.uniform(.1,40)*np.exp(-((1-abs(t))/rng.uniform(.05,.3)**2)))
        else: q=rng.uniform(-3,3)*np.log(rng.uniform(.02,1)+t*t)+rng.normal()*np.cos(rng.integers(2,8)*np.arccos(t)*2)
        r=R(np.exp(q-q.mean()))
        if r is not None: out.append(r)
    A=2.0; ell=R((1+(A*A-1)*t*t)**(-(d+1)/2))
    var=[]
    for i,l in ((1,2),(2,4),(3,6)):
        psi=s['P'][i];nrm=(w*psi**2).sum();e=1e-3;var.append(R(1+e*psi)/e**2/nrm)
    print('d',d,'samples',len(out),'min R %.6f'%min(out),' ellipsoid density: %.1e'%ell,' second-order coefficient l=2,4,6:',np.round(var,4))
