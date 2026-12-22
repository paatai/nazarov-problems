# Curated by Paata Ivanisvili
# Paper audit 1, evidence for Lemma 3.2 (one cell) at levels l != 0; m = 2, spectral measure uniform on the unit disc, K(x) = 2 J_1(|x|)/|x|. Own program, written from the statement.
# For G^1 = sqrt(t) F + lam F', G^2 = sqrt(t) F + lam F'' (lam = sqrt(1-t)) and y = x + rho e_1 the program computes
#   E theta_t(x) theta_t(y) = E[ |det D^2G^1(x)| |det D^2G^2(y)| delta(U_{G^1}(x)-(l,0)) delta(U_{G^2}(y)-(l,0)) ]
# from the exact covariances (60 digits, Taylor series) and a Monte Carlo mean over the conditional Gaussian Hessians, and prints the quotient by lam^{-1}(lam+rho)^{-2}, which must stay bounded.
import mpmath as mp, numpy as np, itertools, math
mp.mp.dps=60; rng=np.random.default_rng(1)
# K(x,y) = sum_k (-1)^k (r/2)^{2k}/(k!(k+1)!) with r^2 = x^2+y^2; derivatives d_x^a d_y^b K at (h,0)
def dK(a,b,h):
    if b%2: return mp.mpf(0)
    s=mp.mpf(0)
    for k in range(0,45):                       # coefficient of x^{2i} y^{2j} in r^{2k}: binom(k,i), i+j=k
        j=b//2; i=k-j
        if i<0 or 2*i<a: continue
        c=mp.binomial(k,i)*(-1)**k/(mp.mpf(4)**k*mp.factorial(k)*mp.factorial(k+1)); s+=c*mp.factorial(b)*mp.ff(2*i,a)*(h**(2*i-a) if 2*i>a else 1)
    return s
A=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]          # value, gradient, Hessian
def cov(h):                                       # E d^a F(x) d^b F(x+h e1) = (-1)^{|a|} (d^{a+b}K)(h)
    return mp.matrix(6,6)+mp.matrix([[(-1)**sum(a)*dK(a[0]+b[0],a[1]+b[1],h) for b in A] for a in A])
C0=cov(mp.mpf(0)); worst={}
for l in (0,1.5,3):
    for rho in (1,.3,.1,.03,.01,.001):
        Cr=cov(mp.mpf(rho)); row=[]
        for lam in (.9,.3,.1,.03,.01,.001,.0001):
            t=1-mp.mpf(lam)**2; S=mp.matrix(12,12)
            for i in range(6):
                for j in range(6): S[i,j]=C0[i,j]; S[6+i,6+j]=C0[i,j]; S[i,6+j]=t*Cr[i,j]; S[6+j,i]=t*Cr[i,j]
            U=[0,1,2,6,7,8]; H=[3,4,5,9,10,11]; SU=mp.matrix([[S[i,j] for j in U] for i in U]); SH=mp.matrix([[S[i,j] for j in H] for i in H]); SX=mp.matrix([[S[i,j] for j in U] for i in H])
            z=mp.matrix([l,0,0,l,0,0]); inv=SU**-1; dens=mp.exp(-(z.T*inv*z)[0]/2)/mp.sqrt((2*mp.pi)**6*mp.det(SU)); mean=SX*inv*z; cond=SH-SX*inv*SX.T
            m=np.array([float(v) for v in mean]); V=np.array([[float(cond[i,j]) for j in range(6)] for i in range(6)]); w,Q=np.linalg.eigh((V+V.T)/2); X=m+rng.normal(size=(20000,6))@(Q*np.sqrt(np.maximum(w,0))).T
            e=np.mean(np.abs(X[:,0]*X[:,2]-X[:,1]**2)*np.abs(X[:,3]*X[:,5]-X[:,4]**2)); row.append(float(dens)*e*lam*(lam+rho)**2)
        worst[l]=max(worst.get(l,0),max(row)); print('l=%.1f rho=%6.3f: quotient for lambda=.9,.3,.1,.03,.01,.001,.0001: '%(l,rho)+' '.join('%.2e'%q for q in row),flush=True)
print('largest quotient for l = 0, 1.5, 3: '+', '.join('%.1e'%worst[l] for l in worst)+' (bounded, as Lemma 3.2 states)')
