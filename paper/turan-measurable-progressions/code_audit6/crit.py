# Curated by Paata Ivanisvili
# Proposition 12.2: first conjugate point of the constant coefficient operator with the frequencies Lambda.
# A nonzero real f in H_Lambda with n zeros in an interval [0,l] exists for l = first conjugate point; there it has zeros of order k and n-k at the two end points.
# So eta = min over k of the first zero of the two-point determinant W_k(l). Compared with 2 pi / max D_i.
from flint import acb_mat, acb, arb, ctx
import math, sys
ctx.dps=120
def lst(K,D,N): return [arb(k)*1+arb(D)*(arb(2*j-(N-1))/2) for k in K for j in range(N)]
def nodes(L):
    # group equal elements -> (lambda, multiplicity)
    out=[]
    for x in L:
        for o in out:
            if abs(float(o[0]-x))<1e-25: o[1]+=1; break
        else: out.append([x,1])
    return out
def rows(nd,x,order):
    # derivatives 0..order-1 at x of x^r e^{i lam x}
    I=acb(0,1); R=[]
    for m in range(order):
        r_=[]
        for lam,mult in nd:
            e=(I*lam*x).exp()
            for r in range(mult):
                s=acb(0)
                for q in range(0,min(r,m)+1):
                    # d^m (x^r e^{ilx}) = sum C(m,q) r!/(r-q)! x^{r-q} (il)^{m-q} e
                    s+=acb(math.comb(m,q)*math.factorial(r)//math.factorial(r-q))*(acb(x)**(r-q) if r-q>0 else acb(1))*((I*lam)**(m-q) if m-q>0 else acb(1))
                r_.append(s*e)
        R.append(r_)
    return R
def W(nd,n,k,l):
    M=rows(nd,arb(0),k)+rows(nd,arb(l),n-k)
    return acb_mat(M).det()/(arb(l)**(k*(n-k)))
def first(L,lmax,step=0.02):
    # first zero of W_k for every k, also zeros of even order (local minima of |W_k| that reach 0)
    nd=nodes(L); n=len(L); best=None; kk=None
    for k in range(1,n):
        if k>n-k: break            # symmetric lists: k and n-k give the same
        ref=W(nd,n,k,step/4); f=lambda l: float((W(nd,n,k,l)/ref).real)
        q0=q1=1.0; l=step
        while l<=lmax and (best is None or l<=best+step):
            q2=f(l); hit=None
            if q2<=0:
                a,b=l-step,l
                for _ in range(40):
                    c=(a+b)/2
                    if f(c)<=0: b=c
                    else: a=c
                hit=a
            elif q1<q0 and q1<=q2:     # local minimum in (l-2 step,l)
                a,b=l-2*step,l; g=(5**.5-1)/2
                for _ in range(60):
                    c=b-g*(b-a); d=a+g*(b-a)
                    if f(c)<f(d): b=d
                    else: a=c
                m=(a+b)/2
                if f(m)<1e-12*max(q0,q2): hit=m
            if hit is not None:
                if best is None or hit<best-1e-9: best=hit; kk=k
                break
            q0,q1=q1,q2; l+=step
    return (best,kk)
if __name__=='__main__':
    two=2*math.pi
    print('one list, D = 1; eta/(2 pi) must be >= 1')
    for K in ([0],[-.1,.1],[-.25,.25],[-.4,.4],[-.49,.49],[-.45,0,.45],[-.1,0,.1],[-.45,-.4,.4,.45],[-.3,-.05,.05,.3],[-.48,-.24,0,.24,.48]):
        out=[]
        for N in (1,2,3,4,5):
            n=len(K)*N
            if n<2 or n>12: continue
            e,k=first(lst(K,1,N),3.2*two if len(K)>1 else 1.2*two)
            out.append('N=%d: %s'%(N,'>3.2' if e is None else '%.4f (k=%d)'%(e/two,k)))
        print(K,' '.join(out)); sys.stdout.flush()
    print('unions with one centre; eta*max D/(2 pi) must be >= 1')
    for desc in ([([0],1,3),([0],.7,3)],[([-.2,.2],1,2),([0],.8,3)],[([-.3,.3],1,2),([-.3,.3],.9,2)],[([-.45,.45],1,3),([0],1,3)],[([0],1,4),([0],1,4)],[([-.4,.4],1,2),([-.1,.1],.5,2),([0],.9,2)],[([-.2,.2],1,3),([-.2,.2],1,2)]):
        L=[]
        for K,D,N in desc: L+=lst(K,D,N)
        e,k=first(L,2.2*two); print(desc,'n=%d'%len(L),'eta/(2pi) =','>2.2' if e is None else '%.4f (k=%d)'%(e/two,k)); sys.stdout.flush()
    print('control: clusters that are longer than the period (not covered)')
    for K,N in (([-.6,.6],1),([-.6,.6],2),([-.8,.8],3),([-1.3,1.3],2)):
        e,k=first(lst(K,1,N),2.2*two); print(K,'N=%d'%N,'eta/(2pi) =','>2.2' if e is None else '%.4f (k=%d)'%(e/two,k))
