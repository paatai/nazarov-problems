# Curated by Paata Ivanisvili
# Hostile audit A of N067(b), N066: independent numerical tests (evidence only, no proof).
#  (1) (F2): |grad e^U| = |f' - conj(z) f| e^{-|z|^2/2}; covariance of f# : |1-t^2| e^{-t^2/2}
#  (2) Lemma 2(ii): largest eigenvalue of the covariance matrix of (3^-k xi_k(w_j)) for a block of lattice points against S_0
#  (3) Lemma 5: P{I_w <= eps} for one cell, compared with C eps^{1/4} (true decay is much faster)
#  (4) Lemma 7: sup of q_k(r) over |r-R|<=D against exp(3mD/R - m^2/(8R^2)), and a_j <= 2
#  (5) Proposition 4 / Lemma 6: area of the ascending set of the maximum of F, by the ascending flow, against |S|, and the resulting bound M >= |S|/pi
import numpy as np, math
rng=np.random.default_rng(31); K=120; lg=np.array([math.lgamma(k+1) for k in range(K+1)])
def draw(n): return (rng.normal(size=(n,K+1))+1j*rng.normal(size=(n,K+1)))/np.sqrt(2)
def TT(c,z):
    k=np.arange(K+1); e=np.exp(-0.5*lg); p=np.polynomial.polynomial
    a=c*e; return p.polyval(z,a),p.polyval(z,p.polyder(a))
# (1)
c=draw(1)[0]; er=0
for _ in range(100):
    z=complex(*rng.normal(size=2)); h=1e-5; E=lambda w: abs(TT(c,w)[0])*math.exp(-abs(w)**2/2)
    g=math.hypot((E(z+h)-E(z-h))/(2*h),(E(z+1j*h)-E(z-1j*h))/(2*h)); f,f1=TT(c,z)
    er=max(er,abs(g-abs(f1-np.conj(z)*f)*math.exp(-abs(z)**2/2)))
C=draw(40000); t=1.7
a=C[:,1]; k=np.arange(K+1); w=t**k*np.exp(-0.5*lg); fz=(C*w).sum(1); f1=(C[:,1:]*(k[1:]*t**(k[1:]-1)*np.exp(-0.5*lg[1:]))).sum(1); b=(f1-t*fz)*math.exp(-t*t/2)
print("(1) max |difference| = %.1e;  |cov f#| at t=1.7: MC %.4f, formula %.4f"%(er,abs((a*np.conj(b)).mean()),abs(1-t*t)*math.exp(-t*t/2)))
# (2)
def covblock(L,k0=10):
    pts=[i+1j*j for i in range(L) for j in range(L)]; n=len(pts); M=np.zeros((n*k0,n*k0),complex)
    for p,x in enumerate(pts):
        for q,y in enumerate(pts):
            d=x-y; ph=np.exp(1j*(x*np.conj(y)).imag-abs(d)**2/2)
            for l in range(k0):
                for m in range(k0):
                    s=0
                    for e in range(min(l,m)+1): s+=(-np.conj(d))**(l-e)*d**(m-e)/(math.factorial(e)*math.factorial(l-e)*math.factorial(m-e))
                    M[p*k0+l,q*k0+m]=ph*s*math.sqrt(math.factorial(l)*math.factorial(m))*3.0**(-l-m)
    return M
S0=1+sum(math.exp(-(i*i+j*j)/4) for i in range(-30,31) for j in range(-30,31))/(1-math.sqrt(5)/3)
for L in (2,4,6): print("(2) %dx%d block: largest eigenvalue %.3f <= S_0 = %.1f"%(L,L,np.linalg.eigvalsh(covblock(L)).max(),S0))
# (3)
rho=np.linspace(0.5,1.5,41); u=np.linspace(-1,1,60,endpoint=False); sq=np.concatenate([1+1j*u,-u+1j,-1-1j*u,u-1j]); I=[]
for c in draw(6000):
    Z=(rho[:,None]*sq[None,:]); f,f1=TT(c,Z); s=np.abs(f1-np.conj(Z)*f)*np.exp(-np.abs(Z)**2/2); m=s.min(1); I.append(np.trapezoid(m,rho))
I=np.array(I); print("(3) P{I_w<=eps}:",{e:round(float((I<=e).mean()),4) for e in (0.2,0.1,0.05,0.025)}," median I_w = %.3f"%np.median(I))
# (4)
bad=0; mx=0
for R in (20,60,200):
    n=R*R; d=math.sqrt(math.log(R)); D=d+1; Lg=[math.lgamma(k+1) for k in range(4*n)]
    for k in range(0,3*n,max(1,n//400)):
        if k==n: continue
        m=abs(k-n); r=R+D if k>n else R-D; q=0.5*(Lg[n]-Lg[k])+(k-n)*math.log(r)
        if m<=n: bad+=(q>3*m*D/R-m*m/(8*R*R)+1e-9)
        else: bad+=(q>-R*R/16+(m-n)*math.log(0.8)+1e-9) and R>=200
        mx=max(mx,q/math.log(R))
    aj=max((-j*math.log(R)-math.lgamma(j+1)+0.5*(math.lgamma(n+j+1)-math.lgamma(n+1))) for j in range(0,3*n)); assert math.exp(aj)<=2
print("(4) violations:",bad," max log q_k/log R = %.1f (bound 72)"%mx)
# (5)
for R in (10,20,40):
    n=R*R; d=math.sqrt(math.log(R)); G=lambda z: n/np.conj(z)-z+1/R
    X=np.linspace(-R-3*d-3,R+3*d+3,420); z=(X[:,None]+1j*X[None,:]).ravel(); w=z[(np.abs(z)>1)]; cell=(X[1]-X[0])**2; z=w.copy(); T=0
    for _ in range(int(60*R*1.0)):
        g=G(z); h=0.02*np.minimum(1.0,1/(1+np.abs(n/np.conj(z)**2)*0.5)); z=z+h*g
    near=np.abs(np.abs(z)-R)<0.5
    print("(5) R=%d: |S|/pi = %.1f; area/pi of points attracted by the crest circle within radius R+3d+3: %.1f; 3R sqrt(log R) = %.1f"%(R,(2-1/(5*math.pi))*2*R*d,near.sum()*cell/math.pi,3*R*d))
