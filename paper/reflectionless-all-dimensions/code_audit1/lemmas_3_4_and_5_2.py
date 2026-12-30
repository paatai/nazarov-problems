# Curated by Paata Ivanisvili
# Remark 3.5 (q_n(y) <= 1 for the larger range of kappa), Lemma 3.4 with the constants of its proof, sign of the form in Lemma 5.2 for s > 3.
import mpmath as mp, random, numpy as np
random.seed(4)
# Remark 3.5: l=(s+1)/2, c=h-1+j, 4<=kappa<=2+2sqrt(j(s-2))-2j, j even, 4j<=s+1:  q_n(y)<=1 for n>=j
def q(n,y,l,h,j):
    c=h-1+j; M=(l+n)/2; bm=(j+c)/2; bp=(c-j)/2
    lg=lambda z: mp.re(mp.loggamma(z))
    return mp.e**(-j*mp.log(2)+mp.loggamma(n+1)-mp.loggamma(n-j+1)+lg(M-bm+1j*y)+lg(M+bp+1j*y)-2*lg(M+1j*y))
mx=0; cnt=0
for tr in range(400):
    s=mp.mpf(random.uniform(7,80)); js=[j for j in range(2,40,2) if 4*j<=s+1]; j=random.choice(js); kmax=2+2*mp.sqrt(j*(s-2))-2*j
    if kmax<4: continue
    ka=mp.mpf(random.uniform(4,float(kmax))) if tr%2 else kmax; h=ka/2; l=(s+1)/2; cnt+=1
    assert h-1+j<l
    for n in [j,j+1,j+2,j+5,j+20,j+200]:
        for y in (0,.5,3): mx=max(mx,q(n,mp.mpf(y),l,h,j))
print("Remark 3.5: tests",cnt," max q_n(y) =",mp.nstr(mx,8))
best=min(max(2+2*mp.sqrt(j*(s-2))-2*j for j in range(2,60,2) if 4*j<=s+1)-(s+1)/2 for s in [mp.mpf(7)+mp.mpf(i)/50 for i in range(6000)])
print("best j: min of (largest kappa)-(s+1)/2 over s in [7,127]:",mp.nstr(best,6))
# Lemma 3.4 fine check of (3.8) at the constants of the proof for h=2..6
for h in (2,3,4,5.5,6):
    j=2*int(h//2); c=h-1+j; w1=np.arccosh(2); w=np.linspace(1e-3,w1,4000); C1=((np.cosh(h*w)-np.cosh((h-1)*w))/(np.cosh(w)-1)).max()
    eps=min(1/(2*j*(C1+1)),1/(2*j+1)); eta=min(eps,(1-eps)/j-C1*eps,(1-eps)/(4*j),.5)
    W=np.linspace(0,10,4001)[:,None]; T=np.linspace(-1,1,2001)[None]
    d=np.cosh((h-1)*W)-T*np.cosh(h*W)-(1-eps)/j*(1-T**j*np.cosh(c*W))-eta*(np.cosh(W)-T)
    print("Lemma 3.4 with the constants of the proof: h=%.1f C1=%.1f eps=%.2e eta=%.2e min(lhs-rhs)/cosh(hw)=%.2e"%(h,C1,eps,eta,(d/np.cosh(h*W)).min()))
# Lemma 5.2: quadratic form sign on random clouds with Gaussian smoothing built in by extra dimensions
rng=np.random.default_rng(0); worst=9
for tr in range(300):
    d=rng.integers(2,7); s=rng.uniform(1.05,d-.05); n=30; x=rng.normal(size=(n,d)); a=rng.normal(size=(n,d)); 
    z=x[:,None]-x[None]; r2=(z**2).sum(-1)
    # mollify: replace |z|^{1-s} by average over a small Gaussian: use the multiplier form int_0^inf t^{(s-3)/2} e^{-t|z|^2} dt truncated at t<=T (still positive definite)
    t=np.exp(np.linspace(-14,7,400)); wt=t**((s-1)/2)*(np.log(t[1])-np.log(t[0]))
    G=np.exp(-np.multiply.outer(t,r2)); H0=np.tensordot(wt,G,1)   # ~ |z|^{1-s} Gamma((s-1)/2) mollified
    az=(a[:,None]*z).sum(-1); bz=(a[None]*z).sum(-1); off=~np.eye(n,dtype=bool)
    if s>3.05:
        w2=t**((s-3)/2)*(np.log(t[1])-np.log(t[0])); # f=int t^{(s-3)/2} e^{-t r^2} dt/t ~ |z|^{3-s}; D^2 f=int w2(-2t I+4t^2 zz)G
        A=np.tensordot(w2*(-2*t),G,1); B=np.tensordot(w2*4*t*t,G,1); val=((a @ a.T)*A+az*bz*B).sum()/(3-s); scale=abs((a @ a.T)*A).sum()
        worst=min(worst,val/scale)
print("Lemma 5.2 (s>3, mollified kernel): min of form/scale =",worst)
