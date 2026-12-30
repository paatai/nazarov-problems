# Curated by Paata Ivanisvili
# D(x) = d/dsigma log|q_sigma(x_sigma)/q_sigma(x*)| when the left block of E moves with the zeros of the L2-extremal q in it; list = two clusters
import numpy as np, sys
from flint import acb_mat, acb, arb, ctx
from kern import moments
I_=acb(0,1)
def setup(cl,E,prec=1500,x0=0.0):
    ctx.prec=prec; idx=[(i,a) for i,(f,k) in enumerate(cl) for a in range(k)]; mom={}
    for i in range(len(cl)):
        for j in range(len(cl)):
            s=None
            for (A,B) in E:
                v=moments(cl[i][0]-cl[j][0],A,B,cl[i][1]+cl[j][1]-2); s=v if s is None else [x+y for x,y in zip(s,v)]
            mom[i,j]=s
    G=acb_mat([[mom[i,j][a+b] for (j,b) in idx] for (i,a) in idx])
    e=ev(cl,idx,x0); X=G.solve(acb_mat([[v] for v in e])); c=[X[r,0].conjugate() for r in range(len(idx))]
    return idx,c
def ev(cl,idx,x,der=0):
    x=arb(x) if not isinstance(x,arb) else x; X=x-arb(.5); out=[]
    ex=[(I_*arb(f)*X).exp() for f,k in cl]
    for (i,a) in idx:
        f=arb(cl[i][0]); v=acb(X**a)
        if der==0: out.append(v*ex[i])
        else: out.append(((acb(a)*X**(a-1) if a>0 else acb(0))+I_*f*v)*ex[i])
    return out
def val(cl,idx,c,x,der=0): return sum((u*w for u,w in zip(ev(cl,idx,x,der),c)),acb(0))
def realzeros(cl,idx,c,A,B,N):
    xs=np.linspace(A,B,N); v=[float(val(cl,idx,c,float(x)).real.mid()>0) for x in xs]; z=[]
    for i in range(N-1):
        if v[i]!=v[i+1]:
            a,b=arb(float(xs[i])),arb(float(xs[i+1])); fa=v[i]
            for _ in range(80):
                m=(a+b)/2; m=arb(m.mid()); fm=float(val(cl,idx,c,m).real.mid()>0)
                if fm==fa: a=m
                else: b=m
            z.append((a+b)/2)
    return z
def main(s,k,E,x0=0.0):
    m=2*k-1; S=round(s*m*16)/16; cl=[(-S/2,k),(S/2,k)]; idx,c=setup(cl,E,x0=x0)
    print("two clusters k=%d s=%g E=%s: max |Im q/Re q| at 0.05: %.1e"%(k,s,E,abs(float((val(cl,idx,c,.05).imag/val(cl,idx,c,.05).real).mid()))))
    zE=[]; 
    for (A,B) in E: zE.append(realzeros(cl,idx,c,A,B,1500))
    zall=realzeros(cl,idx,c,-.5,1.5,6000); print("  zeros of q in the blocks:",[len(z) for z in zE],"m =",m," all real zeros in [-.5,1.5]:",len(zall), "outside E:",[round(float(z.mid()),3) for z in zall if not any(A<=float(z.mid())<=B for A,B in E)][:12])
    return cl,idx,c,zE
if __name__=="__main__":
    for s in (1.,2.,3.,4.,6.): main(s,12,[(.1,.3),(.7,1.)])
