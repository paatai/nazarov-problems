# Curated by Paata Ivanisvili.
from power_method import *
for p in (1.5,1.25):
    for d in (2,3,4,6,8):
        for tau in (.3,1.0,3.0):
            t=tau/d; res={}
            for (m,l) in [(1,0),(1,1),(2,0),(2,1),(2,2),(3,0),(4,0),(8,0),(20,0),(2,3),(3,1),(3,2)]:
                best=-9
                for e in (.3,-.6):
                    try:
                        o=Prob(p,d,t,m,l,M=900); s=o.x**2/2; k0=max(0,(d-l+1)//2); L=lagq(k0+3,m/2-1+l,s); f0=(L[k0]+e*L[k0+1])*o.x**l
                        v=o.run(f0,it=200,tol=1e-9)
                        if o.orth<1e-5: best=max(best,v)
                    except Exception as ex: pass
                res[(m,l)]=best
            one=max(res[(1,0)],res[(1,1)]); oth={k:v for k,v in res.items() if k[0]>1}; km=max(oth,key=oth.get)
            print("p=%g d=%d dt=%g one variable %.5f, best other %s %.5f %s"%(p,d,tau,one,km,oth[km],'  <<< higher dimension wins' if oth[km]>one+1e-5 else ''),flush=True)
