# Numerical checks for paper audit 2 (evidence only).
import numpy as np, math, itertools
from fractions import Fraction as Fr
np.set_printoptions(precision=5, suppress=True)

print("1. Theorem 5(b): best constants of mu and of its transpose, frequency by frequency")
def blocks(d, sign):
    """For mu (sign=-1) or its transpose (sign=+1) the form is a direct sum over 'frequencies' p of l2 -> l2 matrices
       (1/(l-j)) r_l^{s_j}, s_j = p + n_j (sign -1) or p - n_j (sign +1), s_j >= 0."""
    n=[4*16**(j-1) for j in range(1,d+1)]; r=[None,None]+[1-16.0**(1-l) for l in range(2,d+1)]
    lr=[None,None]+[math.log1p(-16.0**(1-l)) for l in range(2,d+1)]
    best=0
    if sign>0: ps=sorted(set([0]+[nj+e for nj in n for e in (0,1,2,5,nj//8,nj//4,nj//2,nj,2*nj,4*nj,8*nj)]))
    else: ps=sorted(set([0,1,2,5]+[-nj for nj in n]+[-nj+1 for nj in n]+[nj for nj in n]+[nj//2 for nj in n]+[-(nj//2) for nj in n]))
    for p in ps:
        M=np.zeros((d-1,d))
        for l in range(2,d+1):
            for j in range(1,l):
                s = p-n[j-1] if sign>0 else p+n[j-1]
                if s>=0: M[l-2,j-1]=math.exp(lr[l]*s)/(l-j)
        best=max(best,np.linalg.norm(M,2)**2)
    return best
for d in (2,4,8,12):
    f0=sum((sum(math.exp(math.log1p(-16.0**(1-l))*4*16**(j-1))/(l-j) for j in range(1,l)))**2 for l in range(2,d+1))/d
    print(d,'transpose <=10:',round(blocks(d,1),4),' mu:',round(blocks(d,-1),4),' value at f0:',round(f0,4),' log^2 d:',round(math.log(d)**2,4))

print("2. Lemma 8.3 and (8.2): exact enumeration")
def tree(n):
    V=[]
    def pre(v,order,out):
        if v: out.append(v)
        if len(v)<n:
            for c in order: pre(v+c,order,out)
    A=[];pre('', '01',A); B=[];pre('','10',B)
    return {v:i+1 for i,v in enumerate(A)},{v:i+1 for i,v in enumerate(B)}
for n in (1,2,3):
    a,b=tree(n); N0=len(a); leaves=[v for v in a if len(v)==n]
    # orders (8.1)
    for v in a:
        for w in a:
            if v!=w:
                anc=w.startswith(v)
                if anc: assert a[v]<a[w] and b[v]<b[w]
                elif not v.startswith(w): assert (a[v]<a[w])==(b[v]>b[w])
    worst=Fr(0)
    if n<=2:
        for al in range(N0+1):
            for be in range(N0+1):
                V=[u for u in leaves if a[u]>=al and b[u]>=be]
                for xb in itertools.product((0,1),repeat=al):
                    for yb in itertools.product((0,1),repeat=be):
                        tot=Fr(0)
                        for u in V:
                            pr=Fr(1)
                            for k in range(1,n+1):
                                v=u[:k]; dx=a[v]<=al; dy=b[v]<=be
                                if dx and dy:
                                    if (xb[a[v]-1]+yb[b[v]-1])%2: pr=Fr(0); break
                                else: pr*=Fr(1,2)
                            tot+=pr
                        worst=max(worst,tot)
    q=Fr(1)
    for _ in range(n): q=q*(1-q/4)
    print('n',n,'max nu0(Q x Q)/(|I||J|) over dyadic I,J:',worst if n<=2 else '-', ' |U| =',q,'<=',Fr(4,n+4),q<=Fr(4,n+4))

print("3. Harmonic measure in Appendix A: (4/pi) arctan sqrt(delta), compared with a random walk on spheres")
rng=np.random.default_rng(1)
def wos(delta,N=40000):
    hits=0
    for _ in range(N):
        t=0+0j
        while True:
            x=t.real; dslit=abs(t-min(max(x,delta),1.0)); dc=1-abs(t); r=min(dslit,dc)
            if r<1e-5:
                hits+= dc<dslit; break
            t+=r*np.exp(2j*np.pi*rng.random())
    return hits/N
for delta in (0.5,0.1,0.02): print(delta, round(4/math.pi*math.atan(math.sqrt(delta)),4), round(wos(delta,8000),4))

print("4. Remark 5.2: size of a normalized kernel on |z|<=1-e^{-d}")
for d in (5,10,20):
    e=math.exp(-d); print(d,'max |k| / e^{d/2} =',round((2*e-e*e)**.5/(1-(1-e)**2)/math.exp(d/2),4))

print("5. Identity (7.9) for a point mass (no smoothing): int d_zG(z,w)/l(w) conj(s z^{s-1}) dv = conj(w)^s")
w=0.55*np.exp(0.7j); lw=-np.log(abs(w)); nt=1024; t=(np.arange(nt)+0.5)/nt*2*np.pi
def lhs(s):
    tot=0
    for lo,hi in ((0,0.3),(0.3,0.55),(0.55,0.8),(0.8,1.0)):
        x,wt=np.polynomial.legendre.leggauss(300); r=lo+(hi-lo)*(x+1)/2; wt=wt*(hi-lo)/2
        for ri,wi in zip(r,wt):
            z=ri*np.exp(1j*t); dG=-(1-abs(w)**2)/(2*(1-np.conj(w)*z)*(z-w))
            tot+=wi*ri*2*(dG/lw*np.conj(s*z**(s-1))*2*(-np.log(ri))).mean()
    return tot
for s in (1,2,5): print(s, np.round(lhs(s),3), np.round(np.conj(w)**s,3))

print("6. Annuli instead of circles in (6.1): square of the Hilbert-Schmidt norm of the rows l<=k:",
      round(math.pi**2/6*sum(math.exp(-15/4*16**s) for s in range(4)),4),"-> C(transpose) <= pi^2 + this =",round(math.pi**2+math.pi**2/6*sum(math.exp(-15/4*16**s) for s in range(4)),3))
