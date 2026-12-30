# Curated by Paata Ivanisvili
# n = 3, second order Riesz transforms R_jR_k f = d_j d_k g, f = -Laplace g: a certificate for the UNBOUNDED weight u = v = |x|^{-a}, 0 < a < 1.
# N comes from  int E : cof(D^2 g) dx = 0,  E = sym grad w,  w = x|x|^{-a},  E = |x|^{-a}(I - a xx^T/|x|^2).
import numpy as np
rng=np.random.default_rng(0)
def cof(G): # symmetric 3x3
    t=np.trace(G); return G @ G-t*G+.5*(t*t-(G*G).sum())*np.eye(3)
print('pointwise: smallest eigenvalue of  C(tr G)^2 - |G|^2 - M E:cof G  on symmetric G (6-dim.), |x| = 1, several directions')
B=[];s=1/np.sqrt(2)
for i in range(3):
    for j in range(i,3):
        H=np.zeros((3,3)); 
        if i==j: H[i,i]=1
        else: H[i,j]=H[j,i]=s
        B.append(H)
def form(E,C,M):
    q=lambda G:C*np.trace(G)**2-(G*G).sum()-M*(E*cof(G)).sum()
    return np.array([[ (q(P+Q)-q(P-Q))/4 for Q in B] for P in B])
for a in (.25,.5,.9,-1.,-2.5,1.1):
    best=None
    for M in (5,10,20,50,100,400):
        for C in (10,100,1000,1e4,1e5):
            m=1e9
            for _ in range(4):
                e=rng.normal(size=3); e/=np.linalg.norm(e); m=min(m,np.linalg.eigvalsh(form(np.eye(3)-a*np.outer(e,e),C,M))[0])
            if m>0 and best is None: best=(M,C,m)
    print(f'  a={a:5.2f}: ', 'certificate with M=%g, C=%g, min eigenvalue %.3f'%best if best else 'no certificate of this form (tried M<=400, C<=1e5)')
# the identity for random g (grid shifted so that the origin is not a grid point; the integrand is bounded by |x|^{-a})
G,X=128,9.; h=2*X/G; x=-X+h*(np.arange(G)+.5); xs=np.meshgrid(x,x,x,indexing='ij'); k=np.fft.fftfreq(G,d=h)*2*np.pi; ks=np.meshgrid(k,k,k,indexing='ij'); r=np.sqrt(sum(y*y for y in xs))
for trial in range(2):
    g=np.zeros_like(r)
    for _ in range(3):
        c=rng.normal(size=3); c*=2.5/np.linalg.norm(c); x0=rng.normal(size=3)*.4
        g+=rng.normal()*np.exp(-.5*sum((xs[i]-x0[i])**2 for i in range(3)))*np.cos(sum(c[i]*xs[i] for i in range(3))+rng.uniform(0,6))
    gh=np.fft.fftn(g); H=[[np.fft.ifftn(-ks[i]*ks[j]*gh).real for j in range(3)] for i in range(3)]
    tr=sum(H[i][i] for i in range(3)); sq=sum(H[i][j]**2 for i in range(3) for j in range(3))
    H2=[[sum(H[i][l]*H[l][j] for l in range(3)) for j in range(3)] for i in range(3)]
    for a in (.5,-1.):
        val=0;ab=0
        for i in range(3):
            for j in range(3):
                E=r**(-a)*((i==j)-a*xs[i]*xs[j]/r**2); c_=H2[i][j]-tr*H[i][j]+(.5*(tr**2-sq) if i==j else 0)
                val+=(E*c_).sum()*h**3; ab+=np.abs(E*c_).sum()*h**3
        print(f'trial {trial}, a={a}: int E:cof D^2g = {val:.2e}  (integral of absolute values {ab:.2e});  int u|D^2g|^2 / int u|Lap g|^2 = {(r**(-a)*sq).sum()/(r**(-a)*tr**2).sum():.3f}')
