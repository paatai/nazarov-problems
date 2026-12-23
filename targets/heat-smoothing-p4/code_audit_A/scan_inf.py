# Curated by Paata Ivanisvili.
# D = infinity: one variable against functions Y_l(x)g(|x|) in R^m
import sys,time
from power_method import *
ps=[float(z) for z in sys.argv[1].split(',')]; bad=0; ming=9
for p in ps:
    for d in (2,3,4,6,8,12,16,24,32):
        for tau in (.3,1.0,3.0):
            t=tau/d; res={}
            M=900 if d<=8 else 1500
            for (m,l) in [(1,0),(1,1),(2,0),(2,1),(2,2),(3,0),(3,1),(4,0),(8,0),(8,1),(20,0)]:
                best=-9
                try:
                    o=Prob(p,d,t,m,l,M=M)
                    for e in (.3,-.6):
                        s=o.x**2/2; k0=max(0,(d-l+1)//2); L=lagq(k0+3,m/2-1+l,s); f0=(L[k0]+e*L[k0+1])*o.x**l; o.c[:]=0
                        v=o.run(f0,it=250,tol=1e-10)
                        if o.orth<1e-6: best=max(best,v)
                except Exception as ex: pass
                res[(m,l)]=best
            one=max(res[(1,0)],res[(1,1)]); oth={k:v for k,v in res.items() if k[0]>1}; km=max(oth,key=oth.get); gap=(one-oth[km])/max(one,1e-9); ming=min(ming,gap)
            fl='' if gap>-1e-6 else '  <<<<<< HIGHER DIMENSION WINS'; bad+=fl!=''
            print("p=%-4g d=%-2d dt=%-3g one variable %.6f (even %.6f odd %.6f), best other (m,l)=%s: %.6f, relative gap %.4f%s"%(p,d,tau,one,res[(1,0)],res[(1,1)],km,oth[km],gap,fl),flush=True)
print("violations",bad,"smallest relative gap",ming)
