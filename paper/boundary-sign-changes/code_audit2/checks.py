# Curated by Paata Ivanisvili
"""Numerical checks for paper audit 2 of "Sign changes of harmonic functions near the boundary: the square Dini condition".
Evidence only; no proof of the paper uses a computation.
A. Lemma 5.4: first-order displacement psi of the sign-change line {x_1=0} of x_1 z caused by a row of bumps (one step, sigma=1, tau -> 0):
   psi(p) = (1/2 pi) int x_1 phi(x) / |x-p|^3 dx (normal derivative of the Poisson integral of the boundary values x_1 phi).
B. Facts (a), (b) of Section 5.1 on the harmonic measure of a disc.
C. Lemma 2.3: the recursion L(r/2) >= 2^-j L(r), U(r/2) <= 2^-(j+1) U(r) and its consequences for rho in the flat case (tau = 0),
   for random odd harmonic polynomials in R^3 (norms of the parts enter only through the Parseval formula (2.1)).
D. Elementary numbers used in the proofs."""
import numpy as np, math
rng=np.random.default_rng(1)
# A
def bump(r):                                   # B = 1 for r<=1/4, 0 for r>=1/2, smooth in between
    f=lambda s: np.where(s>0,np.exp(-1/np.where(s>0,s,1)),0.)
    return f(.5-r)/(f(.5-r)+f(r-.25))
n=400; g=(np.arange(n)+.5)/n-.5; X,Y=np.meshgrid(g,g,indexing='ij'); W=bump(np.hypot(X,Y))/n**2
def psi(s,b,N=2000):                           # point (0,s) on the line; bumps centred at (2, i b)
    i=np.arange(-N,N+1); tot=0.
    near=np.abs(i*b-s)<60
    for k in i[near]: tot+=((2+X)*W/((2+X)**2+(k*b+Y-s)**2)**1.5).sum()
    d=np.abs(i[~near]*b-s); return (tot+2*W.sum()*(1/d**3).sum())/(2*math.pi)
for b in (40,80,160):
    p,m=psi(0,b),psi(b/2,b); print(f'A. b={b}: psi(p_i)/(tau sigma) = {p:.5f}, psi(m_i)/(tau sigma) = {m:.2e}, ratio {m/p:.1e}')
s=np.linspace(0,40,801); v=np.array([psi(t,40,300) for t in s]); print(f'A. b=40: gain of length per unit length / tau^2 = {.5*np.trapezoid(np.gradient(v,s)**2,s)/40:.2e} > 0')
# B
def om(x,z,s,n=1500):
    r=(np.arange(n)+.5)/n*s; t=(np.arange(720)+.5)/720*2*math.pi; R,T=np.meshgrid(r,t,indexing='ij')
    return (z*R/((x-R*np.cos(T))**2+(R*np.sin(T))**2+z*z)**1.5).sum()*(s/n)*(2*math.pi/720)/(2*math.pi)
bad=0
for _ in range(60):
    s0=rng.uniform(.3,2); th=rng.uniform(0,math.pi/2-.02); R=s0*rng.uniform(2,8); x,z=R*math.sin(th),R*math.cos(th); bad+=om(x,z,s0)>4*s0**2*z/R**3*(1+1e-6)
print('B. fact (b): violations',bad,'of 60; fact (a) at z=s\'/2:',round(1-.5/math.sqrt(1.25),4),'>= 1/2; numerical',round(om(0,.5,1),4))
# C
bad=0
for _ in range(20000):
    c=np.abs(rng.standard_normal(9))*10.**rng.uniform(-3,3,9)      # norms ||P_l^+||, l=1..9
    j=rng.integers(1,8); l=np.arange(1,10); f=lambda r:(math.sqrt(((c*r**l)[:j]**2).sum()),math.sqrt(((c*r**l)[j:]**2).sum()))
    (L,U),(l2,u2)=f(1.),f(.5)
    bad+= l2<2.**-j*L*(1-1e-12) or u2>2.**-(j+1)*U*(1+1e-12) or L/U>.5*l2/u2*(1+1e-12)
print('C. violations',bad,'of 20000')
# D
print('D.',6/11*13/12<1, 6/11<2/3, 13/24<2/3, 1/math.sqrt(2)-1/48>=1/4, 1/math.log(2)<2, 9-4==5)
