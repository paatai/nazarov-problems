# Curated by Paata Ivanisvili
"""Exact test of (1.2) for the operation # of Theorem 1.3 in dimension one, K=(0,1), A = complement of finitely many closed intervals.

Condition (5.1) at x (left side): nu(B n [y,x)) + nu([x,z])^delta <= 1 for ALL y<=x<=z and ALL log-concave nu on [y,z].
Reductions (proved in AUDIT_paper_2.md; no grid in the condition):
 1. localization (Theorem 2.1): only log-affine nu = c e^{sr} on segments [y,z] containing x;
 2. for fixed s, y the left side is G(t)=rho(1-t)+t^delta, t=nu([x,z]); G is concave, G(0)<=1, G(1)=1; so G(t0)<=1 implies G<=1 on [0,t0]:
    the worst z is the end point 1 of K;
 3. for fixed s, z=1 the worst y is the left end c_i of a component of B (moving y through A helps, through B hurts).
So x in a component (p,q) of A satisfies the left condition iff x >= x_i(s) for all i with c_i<p and all real s, where
    int_{x_i(s)}^1 e^{sr} dr = m,  m = [ (M-b) M^{delta-1} ]^{1/delta},  M = int_{c_i}^1 e^{sr} dr,  b = int_{B n [c_i,p]} e^{sr} dr.
As s -> -infinity, x_i(s) -> c_i + (d_i-c_i)/delta. The supremum over s is computed by bracketing every local maximum and golden section.
The right condition is the mirror image. Hence A^# n (p,q) is one interval [x_L,x_R] (or empty)."""
import mpmath as mp, numpy as np, math, sys
def E(a,b,s):                       # int_a^b e^{s(r-b)} dr / normalized later; here log-safe: returns value of int_a^b e^{sr} dr * e^{-s*ref} with ref chosen by caller
    return (b-a) if s==0 else (math.exp(s*b)-math.exp(s*a))/s
def xi(s,i,B,k,delta):              # threshold x_i(s) from components i..k-1 of B (all left of the A-component)
    c=B[i][0]; ref=c if s<0 else 1.
    def I(a,b): return (b-a)*math.exp(s*((a+b)/2-ref))*(math.sinh(s*(b-a)/2)/(s*(b-a)/2) if abs(s*(b-a))>1e-6 else 1+(s*(b-a))**2/24) if abs(s*(b-a))<700 else (math.exp(s*(b-ref))-math.exp(s*(a-ref)))/s
    M=I(c,1.); b=sum(I(*B[j]) for j in range(i,k)); g=M-b          # g = mass of A in (c,1)
    if s<0:                         # compute g without cancellation: A-part = gaps between the components
        g=0.; e=B[i][1]
        for j in range(i+1,k): g+=I(e,B[j][0]); e=B[j][1]
        g+=I(e,1.)
    if g<=0: return 1.
    m=math.exp((math.log(g)+(delta-1)*math.log(M))/delta)
    # solve int_x^1 e^{s(r-ref)} dr = m
    if abs(s)<1e-9: return 1-m
    v=math.exp(s*(1-ref))-s*m       # = e^{s(x-ref)}
    return ref+math.log(v)/s if v>0 else 1.
S=np.concatenate([-np.logspace(3.2,-3,260),[0.],np.logspace(-3,3.2,200)])
def sup_s(f):
    v=[f(s) for s in S]; best=max(v)
    for j in range(len(S)):
        if (j==0 or v[j]>=v[j-1]) and (j==len(S)-1 or v[j]>=v[j+1]) and v[j]>best-2e-2 and 0<j<len(S)-1:
            a,b=S[j-1],S[j+1]; g=(math.sqrt(5)-1)/2
            x1,x2=b-g*(b-a),a+g*(b-a); f1,f2=f(x1),f(x2)
            for _ in range(60):
                if f1>f2: b,x2,f2=x2,x1,f1; x1=b-g*(b-a); f1=f(x1)
                else: a,x1,f1=x1,x2,f2; x2=a+g*(b-a); f2=f(x2)
            best=max(best,f1,f2)
    return best
def left_threshold(B,k,p,delta):    # smallest x in the A-component after component k-1 (p = its left end) that satisfies the left condition
    x=p
    for i in range(k): x=max(x,B[i][0]+(B[i][1]-B[i][0])/delta,sup_s(lambda s:xi(s,i,B,k,delta)))
    return x
def core(B,delta):                  # list of intervals of A^# (exact up to the 1-d optimization in s)
    m=len(B); Bm=[(1-d,1-c) for c,d in reversed(B)]; out=[]
    for k in range(m+1):
        p=B[k-1][1] if k else 0.; q=B[k][0] if k<m else 1.
        if q<=p: continue
        a=left_threshold(B,k,p,delta); b=1-left_threshold(Bm,m-k,1-q,delta)
        if b>a: out.append((a,b))
    return out
def mass(L,s): return sum(E(a,b,s) for a,b in L)/E(0,1,s)
def quotient(B,delta,s):
    C=core(B,delta); w=mass(C,s) if C else 0.
    return ((1-mass(B,s))/w**delta if w>0 else math.inf),C
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 7); lo=math.inf; cnt=0
    for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 400):
        m=rng.integers(1,6); delta=rng.uniform(.05,.95); s=rng.choice([0.,rng.normal()*3,rng.normal()*15])
        pts=np.sort(rng.random(2*m)); sh=rng.uniform(.02,1.)          # shrink B so that the core is often large
        B=[(pts[2*i],pts[2*i]+sh*(pts[2*i+1]-pts[2*i])) for i in range(m)]
        q,C=quotient(B,delta,s)
        if q<math.inf: cnt+=1
        if q<lo: lo=q; arg=(m,round(delta,3),round(s,3),[(round(a,4),round(b,4)) for a,b in B],[(round(a,4),round(b,4)) for a,b in C])
    print(f'random sets: {cnt} with nonempty core; smallest quotient mu(A)/mu(A^#)^delta = {lo:.12f} at',arg)
