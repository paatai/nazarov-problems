# Curated by Paata Ivanisvili
# weights rho_l^k = d w_l / d t_k for the extra real zeros w_l
import numpy as np, sys
from flint import acb_mat, acb, arb
from peaks import setup, ev, val, realzeros
def study(s,k,E,x0=0.0,win=(-1.2,2.2)):
    m=2*k-1; S=round(s*m*16)/16; cl=[(-S/2,k),(S/2,k)]; idx,c=setup(cl,E,1500,x0)
    t=[z for (A,B) in E for z in realzeros(cl,idx,c,A,B,1500)]; zall=realzeros(cl,idx,c,win[0],win[1],9000); ex=[z for z in zall if min(abs(float((z-w).mid())) for w in t)>1e-6]
    ga=[z for z in ex if E[0][1]<float(z.mid())<E[1][0]]; need=m-len(t)
    ga=sorted(ga,key=lambda z:-float(z.mid()))[:need]; t+=ga; ex=[z for z in ex if all(z is not g for g in ga)]
    if len(t)!=m: print("skip",s,len(t)); return
    # solve q-dot^{(k)}: rows t_1..t_m and one extra normalisation at x0
    A=acb_mat([ev(cl,idx,z) for z in t]+[ev(cl,idx,x0)]); rhs=acb_mat([[(-val(cl,idx,c,t[j],1) if i==j else acb(0)) for j in range(m)] for i in range(m+1)]); X=A.solve(rhs)
    tt=np.array([float(z.mid()) for z in t]); o=np.argsort(tt); print("s=%g E=%s  prescribed zeros %d, extra zeros %d"%(s,E,m,len(ex)))
    for w in ex:
        e=ev(cl,idx,w); d=val(cl,idx,c,w,1); r=np.array([-float((sum((e[i]*X[i,j] for i in range(m+1)),acb(0))/d).real.mid()) for j in range(m)])[o]; W=float(w.mid()); T=tt[o]
        pr=r*np.abs(W-T); pr=pr/pr.mean(); left=r[T<=E[0][1]].sum(); a=1/np.abs(W-T); a/=a.sum()
        print("   w=%.3f sum rho=%.3f min rho=%.4f  v(w)=influence of left block %.3f (1/|w-t| law: %.3f; equal weights %.3f)  rho*|w-t|/mean: first %.2f, last %.2f"%(W,r.sum(),r.min(),left,a[T<=E[0][1]].sum(),(T<=E[0][1]).mean(),pr[0],pr[-1]))
if __name__=="__main__":
    E=[(.1,.3),(.7,1.)]
    for s in (1.,2.,3.): study(s,12,E)
    study(2.,12,[(.3,.4),(.6,1.)])
