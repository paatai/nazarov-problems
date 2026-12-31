# Curated by Paata Ivanisvili : test of the transplantation bound (S2) with one-sided profiles, bounds larger than 1/2
# B=(-1/2,1/2); profile l(y) on R\B (steps); p_x^2 = sup |F(x)|^2 / int_{R\B}|F|^2 e^{-2 pi t l}, F in PW_{t Sigma}, |Sigma|=1
import numpy as np, sys, time
from flint import arb, acb, acb_mat, ctx
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
ctx.prec=420
BAD=[0,0,0.]
pi=arb.pi()
def GL(n):
    X=[];W=[]
    for k in range(n):
        x,w=arb.legendre_p_root(n,k,weight=True); X.append(x);W.append(w)
    return X,W
def expo(t,Sg,steps,xs,extra=34):
    # steps: list (alpha,beta,s): profile s on (alpha,beta), outside B.  returns log p_x^2/(2 pi t)
    t=arb(t); nodes=[];wt=[]
    span=float(max([.5]+[b for a,b,s in steps])-min([-.5]+[a for a,b,s in steps]))
    for a,b in Sg:
        n=int(1.4*float(t)*(b-a)*span+extra); X,W=GL(n); a=arb(a)*t;b=arb(b)*t
        nodes+=[(a+b)/2+(b-a)/2*x for x in X]; wt+=[((b-a)/2*w).sqrt() for w in W]
    N=len(nodes); pcs=[(arb(-.5),arb(.5),arb(1))]+[(arb(a),arb(b),1-(-2*pi*t*arb(s)).exp()) for a,b,s in steps]
    A=[[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(i,N):
            d=nodes[i]-nodes[j]; z=acb(0)
            for a,b,c in pcs:
                L=b-a; z+=c*L*(L*d).sinc_pi()*acb(0,-pi*d*(a+b)).exp()
            z=-z*wt[i]*wt[j]; 
            if i==j: z+=1
            A[i][j]=z; 
            if i!=j: A[j][i]=z.conjugate()
    M=acb_mat(A); R=acb_mat([[acb(0,-2*pi*nodes[i]*arb(x)).exp()*wt[i] for x in xs] for i in range(N)])
    S=M.solve(R,nonstop=True); out=[]
    for k,x in enumerate(xs):
        v=sum((R[i,k].conjugate()*S[i,k] for i in range(N)),acb(0)); r=(v.real.log()/(2*pi*t)) if v.real>0 else arb('nan'); BAD[0]+=1; BAD[1]+=(not r.is_finite()); BAD[2]=max(BAD[2],float(r.rad())) if r.is_finite() else BAD[2]; out.append(float(r.mid()) if r.is_finite() else float('nan'))
    return np.array(out)
def V(x,steps):
    u=np.sqrt(.25-x*x); tot=u
    for a,b,s in steps:
        if a>=.5: f=lambda th: u/np.pi*2*(1/np.sqrt(( .5+th*th)+.5))/( .5+th*th-x); I=quad(f,np.sqrt(a-.5),np.sqrt(b-.5))[0]
        else: f=lambda th: u/np.pi*2*(1/np.sqrt((.5+th*th)+.5))/(.5+th*th+x); I=quad(f,np.sqrt(-b-.5),np.sqrt(-a-.5))[0]
        tot+=s*I
    return tot
def Vmax(steps):
    X=np.linspace(-.499,.499,400); v=[V(x,steps) for x in X]; i=int(np.argmax(v)); return max(v),X[i]
if __name__=="__main__":
    xs=[-.3,0.,.15,.3,.4,.48]
    SG={'interval':[(-.5,.5)],'2 eq, gap .02':[(-.51,-.01),(.01,.51)],'2 eq, gap .1':[(-.55,-.05),(.05,.55)],'2 eq, gap .5':[(-.75,-.25),(.25,.75)],'.9+.1, gap .05':[(-.5,.4),(.45,.55)],'.8+.2, gap .1':[(-.5,.3),(.4,.6)],'3 eq, gap .2':[(-.7,-1.1/3),(-.5/3,.5/3),(1.1/3,.7)]}
    for steps in ([(.5,1.,.7)],[(.5,.7,1.)],[(.5,.52,1.2)],[(.5,.9,.6),(-.7,-.5,.9)],[(.5,.6,1.1),(.6,1.2,.55)]):
        vm,xm=Vmax(steps); print('profile',steps,' V at x:',np.round([V(x,steps) for x in xs],3),' max V=%.4f at %.2f'%(vm,xm),flush=True); ref=None
        for nm,Sg in SG.items():
            t0=time.time(); e1=expo(8,Sg,steps,xs); e2=expo(16,Sg,steps,xs); sl=2*e2-e1
            if ref is None: ref=(e2,sl)
            print('   %-15s t=16:'%nm,np.round(e2,3),' slope 8->16:',np.round(sl,3),' max(slope-V)=%.3f  max(e16-e16 interval)=%.3f'%(np.nanmax(sl-np.array([V(x,steps) for x in xs])),np.nanmax(e2-ref[0])),'%.0fs'%(time.time()-t0),flush=True)
