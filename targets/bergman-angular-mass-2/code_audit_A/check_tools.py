"""Hostile audit A, N062: independent numerical checks of the elementary tools used in Lemma 1.
(a) half disc HD = {|w|<3/2, Im w>0}: Green function / Poisson kernel at 3i/4, lower bound 1/6 on [-1/2,1/2];
(b) hyperbolic distance d_HD(i h1, 3i/4) <= log(1/h1) for 0<h1<=1/2 (computed from a conformal map, not from the text's formula);
(c) harmonic measure H_lambda of {it: |t|>lambda} in the right half-plane: H>=1/2 for |z|>=lambda, H<=(8/pi)|z|/lambda;
(d) overlap number N of the sets B(Q);
(e) density bound (3.1)."""
import numpy as np, mpmath as mp
rng=np.random.default_rng(1)

# (a) Poisson kernel from the conformal map w -> J(w) = -(w/rho+rho/w) of HD onto the upper half-plane
rho=1.5; h=0.75
J=lambda w:-(w/rho+rho/w)
dJ=lambda w:-(1/rho-rho/w**2)
def pk_map(x):           # Poisson kernel of HD at 3i/4 via the map: P_H(J(ih),J(x))*|J'(x)|
    c=J(1j*h); return (1/np.pi)*c.imag/((J(x)-c.real)**2+c.imag**2)*abs(dJ(x))
def pk_text(x): return (1/np.pi)*(h/(x*x+h*h)-rho**2*h/(x*x*h*h+rho**4))
x=np.linspace(-0.5,0.5,200001); x=x[abs(x)>1e-9]
print("(a) max |map-text| =",np.max(abs(pk_map(x)-pk_text(x)))," min over [-1/2,1/2] =",pk_text(x).min()," 1/6 =",1/6)

# (b)
def dH(a,b): return np.arccosh(1+abs(a-b)**2/(2*a.imag*b.imag))
h1=np.geomspace(1e-8,0.5,4001)
d=dH(J(1j*h1),J(1j*h))
print("(b) max of d_HD(ih1,3i/4)-log(1/h1) =",np.max(d-np.log(1/h1)))

# (c)
def H(z,lam):   # 1-(angle of [-i lam,i lam] seen from z)/pi
    a=np.angle((1j*lam-z)/(-1j*lam-z)); return 1-abs(a)/np.pi
z=np.exp(rng.uniform(-6,6,400000))*np.exp(1j*rng.uniform(-np.pi/2,np.pi/2,400000)*(1-1e-9))
lam=np.exp(rng.uniform(-3,3,400000)); Hv=H(z,lam)
print("(c) min H on |z|>=lam:",Hv[abs(z)>=lam].min(),"  max of H*lam/|z|:",np.max(Hv*lam/abs(z)),"  8/pi =",8/np.pi)
# independent check of H by quadrature
for zz,ll in [(0.3+0.2j,1.0),(2+1j,0.7),(0.01-0.4j,0.5)]:
    q=(mp.quad(lambda t:zz.real/abs(zz-1j*t)**2,[ll,2*ll,10*ll,mp.inf])+mp.quad(lambda t:zz.real/abs(zz+1j*t)**2,[ll,2*ll,10*ll,mp.inf]))/mp.pi
    print("    quad",float(q)," formula",float(H(np.array(zz),ll)))

# (d) overlap: count the boxes Q of generation n with (u,v) in B(Q)
for k in (1,2,3,4):
    best=0
    n0=k
    while 2**(k+2)*2*np.pi*2.0**(-n0)>1: n0+=1
    for _ in range(4000):
        n=n0+rng.integers(0,2*k+8); v=2*np.pi*2.0**(-n)*np.exp(rng.uniform(-1,1)); u=rng.uniform(0,2*np.pi)
        c=0
        for m in range(n0,n+3*k+12):
            l=2*np.pi*2.0**(-m)
            if 2.0**(-k-2)*l<v<2.0**(k+2)*l:
                j=np.arange(2**m) if m<16 else None
                if j is None: break
                s=(u/l-j); s=(s+2**(m-1))%(2**m)-2**(m-1)
                c+=int(np.sum(abs(s)<2.0**(k+1)))
        best=max(best,c)
    print("(d) k=%d n0=%d max overlap found %d, bound N=%d"%(k,n0,best,(2*k+5)*(2**(k+2)+1)))
# (e)
v=np.geomspace(1e-9,1,100001)
for b in (-0.9,-0.5,0,1,3):
    r=(-np.expm1(-2*v))**b*np.exp(-2*v)/v**b; print("(e) beta=%.1f: omega/v^beta in [%.4f,%.4f]"%(b,r.min(),r.max()))
# (f) averaging step for infinite norm and -1<beta<0 (audit, section 2, item 4):
#     (1/s) int_{1-2s}^{1-s} (1-x^2/rho^2)_+^beta d rho <= C (1-x^2)^beta, C independent of x in (0,1), 0<s<=1/4
from scipy.special import roots_jacobi
def mean(x,s,b,N=400):
    a=max(x,1-2*s); e=1-s
    if a>=e: return 0.0
    X,W=roots_jacobi(60,0,b) if a==x else np.polynomial.legendre.leggauss(60)   # weight (1+X)^b at the singular end rho=x
    r=a+(e-a)*(X+1)/2; g=(1-x*x/r**2)**b
    return ((g/(1+X)**b if a==x else g)*W).sum()*(e-a)/2/s
for b in (-0.9,-0.5,-0.1):
    m=max(mean(x,s,b)/(1-x*x)**b for s in np.geomspace(1e-6,0.25,40) for x in np.concatenate([1-np.geomspace(1.0001,1e4,60)*s,[0.0,0.3,0.6,0.9]]) if 0<=x<1)
    print("(f) beta=%.1f: sup of mean/(1-x^2)^beta = %.3f"%(b,m))
