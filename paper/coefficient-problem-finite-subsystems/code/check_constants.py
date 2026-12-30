# Curated by Paata Ivanisvili
# Checks of explicit constants in the paper "Finite subsystems and large Banach spaces in the coefficient problem" (not used in the proofs).
import numpy as np
rng=np.random.default_rng(0); ok=True
def test(name,cond):
    global ok; ok=ok and bool(cond); print(('ok   ' if cond else 'FAIL ')+name)
# (2.3), (2.4): weights R_k
for M0 in (1.0,1.5,7.0):
    for e in (1.0,0.1):
        R=np.array([1+e]+[e*(4*M0)**(-(k-1)) for k in range(2,60)])
        tails=np.array([R[k+1:].sum() for k in range(len(R))])
        test('weights M0=%g e=%g'%(M0,e),(tails[1:40]<=R[1:40]/(3*M0)*(1+1e-12)).all() and M0*R[1:].sum()<=e/3*(1+1e-12) and M0*R.sum()<=M0*(1+2*e))
test('Section 3.2: sum 2*4^(-k-1) = 1/6',abs(sum(2*4.0**(-k-1) for k in range(1,60))-1/6)<1e-12)
# Section 4: norm of L, size of r, final constant
for C in (1.0,1.3,3.0,20.0):
    ka=4*C; e=1/(8*C); n=60; od=np.arange(1,2*n,2)
    L=np.zeros((n,n))
    for a,k in enumerate(od):
        for b,i in enumerate(od):
            L[a,b]=2.0**(-k-i)*e if i<=k-2 else (ka**(-(i-k)) if i>=k+2 else 0)
    nL=np.linalg.norm(L,2)
    test('Section 4, C=%g: ||L||=%.4f, bound %.4f'%(C,nL,1/(24*C)+1/(15*C*C)),nL<=1/(24*C)+1/(15*C*C) and (1+e)*C*nL<1/8)
    r=np.linalg.solve(np.eye(n)-(1+e)*C*L,(1+e)*C*np.eye(n)); test('  |r| <= 2C, r >= 0',np.linalg.norm(r,2)<=2*C and (r>=-1e-12).all())
    test('  1/(1-1/kappa)+kappa+e <= kappa+2 and final constant <= 1/C',1/(1-1/ka)+e<=2 and (1+e)/(ka+2)*(1/(1-ka**-2))**0.5<=1/C)
# (6.1): slowly decreasing weights
d=0.05/np.arange(1,200001); s=np.cumprod(1/(1+d)); c=d*s; test('(6.1): sum of c_1..c_n = 1 - s_n',abs(c.sum()-(1-s[-1]))<1e-9)
# Theorem 7: coefficients of (alpha,gamma) and norm of T for a_j = 1/(2j), n = 400
n=400; a=0.5/np.arange(1,n+1); G=np.tril(np.ones((n,n))).T*a[:,None]   # columns a^(1..n)
test('Theorem 7: columns of T have norm <= 1',(np.linalg.norm(G,axis=0)<=1).all())
# Section 9: 72*72*8, thresholds
for C in (1.0,2.0,5.0):
    ep=1/(48*C**6); test('Corollary 9, C=%g'%C,24*C**4*ep<=1 and 1/(4*C*C)-6*C**4*ep>=1/(8*C*C)-1e-15 and 4*C**2+4*C**3+16*C**4<=24*C**4 and 1/C-2*C*ep>=1/(2*C))
print('all checks passed' if ok else 'FAILED')
