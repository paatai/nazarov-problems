# Curated by Paata Ivanisvili
# Random families of slices (bodies in E + F that are O(F)-invariant in y, |y| = rho): quotient of the right side of the relation for c2-c1 and (P_K-A_K)(q)
# for m = 4 (C4, (5.1)) and m = 8 (C5, (5.2), (5.3)); also the quotients in (3.1), tau_0^2 int z^11/int z^12, and Borell's lemma.
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(5); xg,wg=leggauss(160); xr,wr=leggauss(60)
def fam(k,kind):
    n=rng.integers(1,6); b=rng.uniform(-1,1,n)/np.sqrt(3); c=rng.uniform(0,2,n)*(k>0); a=rng.uniform(0.6,1.6,n)
    if kind==1: b=np.sign(b)/np.sqrt(3)*rng.uniform(0.9,1,n)
    f=lambda e,r: np.min(a[:,None]-b[:,None]*e-c[:,None]*r**(1+0*r),axis=0)
    if kind==2:
        g=rng.uniform(-0.5,0.5); f=lambda e,r: np.sqrt(np.maximum(1.0-r**2-(e-g*(1-r))**2,0))*0.55+0.6-0.3*r-0.2*e
    E=[];W=[];X=[];XP=[]
    rs=(xr+1)/2*2.0; wrs=wr*1.0
    for r,w in zip(rs,wrs) if k>0 else [(0.0,1.0)]:
        F=lambda e: f(np.atleast_1d(e),r)
        if F(0.0)[0]<=1e-6: continue
        lo,hi=0,3.0
        for _ in range(60):
            m=(lo+hi)/2; lo,hi=(m,hi) if F(m)[0]>np.sqrt(3)*m else (lo,m)
        ep=lo; lo,hi=0,3.0
        for _ in range(60):
            m=(lo+hi)/2; lo,hi=(m,hi) if F(-m)[0]>np.sqrt(3)*m else (lo,m)
        em=-lo; e=(ep-em)/2*xg+(ep+em)/2; h=1e-6
        x=F(e); xp=(F(e+h)-F(e-h))/(2*h)
        E.append(e);X.append(x);XP.append(np.clip(xp,-1/np.sqrt(3),1/np.sqrt(3)));W.append(wg*(ep-em)/2*w*(r**(k-1) if k>0 else 1))
    return map(np.concatenate,(E,X,XP,W))
phi=np.polynomial.Polynomial([34171/528,0,16836/528,0,-3558/528,0,1044/528,0,-189/528]); dphi=phi.deriv()
best4=best8=0; q31=q32=t0=0; bad=0
for trial in range(400):
    k=int(rng.choice([0,1,2,3,5,10,20])); e,x,xp,w=fam(k,trial%3); z=np.maximum(x*x-3*e*e,0); I=lambda g: float((w*g).sum())
    if I(z**11)<=0: continue
    L=x*xp+e; v=e/np.maximum(x,1e-12); ww=-xp
    S=I(z**5); J=I(e*z**5); t=-J/S
    rel=112/729*t*t*S-10/243*I(z**4*((t+2*e)**4-16*e**4)); PA=I(x*x*z**4*L*L*(66-9*(ww*ww+2*ww*v+3*v*v)))/1920
    if PA>1e-9*S: best4=max(best4,rel/PA)
    S8=I(421*z**11+11286/5*z**10*e**2+3168*z**9*e**4); J8=I(e*(386*z**11+8712/5*z**10*e**2+2112*z**9*e**4)); t=-J8/(2*S8)
    p2p=I(4.5*z**11*(34*e-70*t)+6.6*z**10*(1892*e**3+3990*e**2*t+3840*e*t*t+1456*t**3)+176*z**9*(86*e**5+210*e**4*t+240*e**3*t*t+112*e*e*t**3))
    p2pp=I(4.5*z**11*(-70)+6.6*z**10*(3990*e**2+7680*e*t+4368*t*t)+176*z**9*(210*e**4+480*e**3*t+336*e*e*t*t))
    p3p=I(105/8*z**11*(50*e+26*t)+33/4*z**10*(1204*e**3+2814*e*e*t+3072*e*t*t+1568*t**3)-44/3*z**9*(33390*e**5+96810*e**4*t+114720*e**3*t*t+70560*e*e*t**3+23520*e*t**4+3360*t**5))
    H=-32768/2066715*I(z**11*(13831*e*t+13028*t*t))-720896/1148175*I(z**10*(3694*e**3*t+4236*e*e*t*t+1455*e*t**3+399*t**4))-360448/688905*I(z**9*(16064*e**5*t+22608*e**4*t*t+15160*e**3*t**3+6636*e*e*t**4+1470*e*t**5+175*t**6))-22528/2187*I(z**8*((t+2*e)**8-(2*e)**8))
    t1=p2p/(2*S8); rel=H+3008/229635*S8*t1*t1-128/229635*(p3p*t1+0.5*p2pp*t1*t1)
    d=ww-v; B=np.where(np.abs(d)>1e-5,(phi(ww)-phi(v)-dphi(v)*d)/np.where(np.abs(d)>1e-5,d,1)**2,0.5*dphi.deriv()(v)); PA=0.5*I(x**6*z**8*L*L*B)
    if PA>1e-9*S8: best8=max(best8,rel/PA)
    E8=I(x**6*z**8*L*L/(1+e*e/np.maximum(z,1e-300)))
    if PA<14*E8*(1-1e-6): bad+=1
    q31=max(q31,I(z**10)*I(z**12)/I(z**11)**2); q32=max(q32,I(z**9)*I(z**12)**2/I(z**11)**3); t0=max(t0,t*t*I(z**11)/I(z**12))
print('m=4: max quotient %.4f ; m=8: max quotient %.4f ; violations of Lemma 30: %d'%(best4,best8,bad))
print('(3.1): %.4f <= 1.1948, %.4f <= 1.7356 ; tau0^2 int z^11/int z^12 <= %.4f (bound 0.0331)'%(q31,q32,t0))
