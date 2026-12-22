"""Second paper auditor, check of code_audit1_v2/optional.diff (Section "Complements") before the merge (own code).
1. Exact identities (sympy): derivative of Psi_{i,j}; per-site form of the contraction identity; numbers.
2. Computed solutions (RK4, copy closure): contraction identity, decay for constant forcing, u_j <= 3/4+sqrt(9/16+2t), growth of Psi."""
import sympy as sp, numpy as np
n=5; u=sp.symbols('u0:%d'%(n+3),nonnegative=True); x=sp.symbols('x',nonnegative=True)            # window i..j = sites 0..n-1, left neighbour x, right neighbours u[n],u[n+1]
U=lambda k:x if k<0 else u[k]; du=lambda k:U(k-1)**2-u[k]*u[k+1]
for m in range(1,n+1):
    d=sum((2*u[k]-1)*du(k) for k in range(m))-du(m)/2; a,b,z,w=u[0],u[m-1],u[m],u[m+1]
    r=x**2*(2*a-1)-a**2/2+z*(b-2*b**2+w/2)-sp.Rational(1,2)*sum((u[k-1]-u[k])**2 for k in range(1,m))
    print("Psi', window of",m,"sites: residual",sp.expand(d-r),end='; ')
v=sp.symbols('v0:4'); s=[u[k]+v[k] for k in range(4)]; e=[u[k]-v[k] for k in range(4)]
print("\ncontraction, site k: residual",sp.expand(2*e[1]*(u[0]**2-v[0]**2-u[1]*u[2]+v[1]*v[2])-(2*s[0]*e[0]*e[1]-s[1]*e[1]*e[2]-s[2]*e[1]**2)))
f,g=sp.symbols('f g'); print("contraction, site 0: residual",sp.expand(2*e[0]*(f-g-u[0]*u[1]+v[0]*v[1])-(2*(f-g)*e[0]-s[0]*e[0]*e[1]-s[1]*e[0]**2)))
q=sp.symbols('q'); print("q+2(q^2-q)-1-(2q+1)(q-1) =",sp.expand(q+2*(q*q-q)-1-(2*q+1)*(q-1)),"; 9/16+2*4925-99.25^2 =",sp.Rational(9,16)+9850-sp.Rational(397,4)**2,"; 1/2+sqrt(13/16) =",float(sp.Rational(1,2)+sp.sqrt(sp.Rational(13,16))),"; 1/8+1.41/2 =",1/8+1.41/2)
def rhs(U,F): return np.concatenate([[F],U[:-1]**2])-U*np.concatenate([U[1:],U[-1:]])
def step(U,F,h):
    k1=rhs(U,F);k2=rhs(U+h/2*k1,F);k3=rhs(U+h/2*k2,F);k4=rhs(U+h*k3,F); return U+h/6*(k1+2*k2+2*k3+k4)
def psi(U):                                                                                         # sup over windows, Kadane
    p=U**2-U; b=-1e9; m=-1e9
    for k in range(len(U)-1): b=max(b,0)+p[k]; m=max(m,b-U[k+1]/2)
    return m
rng=np.random.default_rng(3); h=.005; N=240; W=.5**np.arange(N)
gap=1e9; gr=-1e9; cid=0; mono=-1e9; dec=-1e9; l2=-1e9
for case in range(8):
    u1=[rng.random(N),(rng.random(N)<.5)*1.,np.zeros(N),np.ones(N)][case%4]; v1=rng.random(N); c=[1,.8,.5,.3][case%4]; w1=np.where(np.arange(N)<12,rng.random(N),c); V=((w1-c)**2).sum(); P=psi(u1); F=1.
    for i in range(int(60/h)):
        if i%100==0: F=1. if case<2 else float(rng.random()<.6)
        if i%20==0:
            t=i*h; gap=min(gap,(.75+np.sqrt(9/16+2*t)-u1[:N-20].max())); Q=psi(u1[:N-20]); gr=max(gr,(Q-P)/(20*h)) if i else gr; P=Q
            D=(W*(u1-v1)**2).sum(); up=step(u1,F,h);vp=step(v1,F,h); um=step(u1,F,-h);vm=step(v1,F,-h); num=((W*(up-vp)**2).sum()-(W*(um-vm)**2).sum())/(2*h); ex=-(W[:-1]*(u1[1:]+v1[1:])*(u1[:-1]-v1[:-1])**2).sum(); cid=max(cid,abs(num-ex)); mono=max(mono,num)
            k=np.arange(N-20); dec=max(dec,(np.abs(w1[:N-20]-c)-2**((k+1)/2)*np.exp(-c*t/2)).max()); l2=max(l2,((w1[:N-20]-c)**2).sum()-V)
        u1=step(u1,F,h); v1=step(v1,F,h); w1=step(w1,c*c,h)
print(f"8 runs, {N} sites, t<=60: min of 3/4+sqrt(9/16+2t)-max u = {gap:.3f}; largest growth rate of Psi = {gr:.3f} (proved: 2); contraction identity: error {cid:.1e} (central difference, h={h}), largest derivative {mono:.1e}")
print(f"constant forcing: max of |u_k-c|-2^((k+1)/2)exp(-ct/2) = {dec:.3f} (<=0); max of sum (u_k-c)^2 - V = {l2:.1e} (<=0)")
