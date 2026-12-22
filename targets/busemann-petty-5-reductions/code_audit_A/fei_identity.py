# Curated by Paata Ivanisvili
# Numerical test (floating point, not a proof) of the exact identity behind Section 3 of constructor_A.md, written independently of code_A:
#   8 - 8 int_K h_{Pi T} = int_{dL} nu_L(dz) int_0^{2 pi} (Psi'^2 - Psi^2) d theta ,   T = (IK)^o, L = IK,
# where Psi''+Psi = -2 a R^3 (the angular form of (3.11)), a = <grad p(y), x>, x = grad H(z), R = rho |z|^{-1/2}.
# Also tested: solvability  \oint a y d tau = 0,  the two forms of (3.7), and the value 8 of Lemma 1 for the ball.
import numpy as np
PI=np.pi
def bodies():
    Q=np.array([[1.0,.3,-.2],[.3,1.4,.1],[-.2,.1,.8]])
    def quad(y,M): return sum(M[i,j]*y[i]*y[j] for i in range(3) for j in range(3))
    yield 'unit ball', lambda y: np.sqrt(y[0]**2+y[1]**2+y[2]**2)
    yield 'ellipsoid', lambda y: np.sqrt(quad(y,Q))
    yield 'quartic body', lambda y: (y[0]**4+1.6*y[1]**4+.7*y[2]**4+.9*y[0]**2*y[1]**2+.4*y[1]**2*y[2]**2+.6*y[0]**2*y[2]**2)**.25
    yield 'sum of three ellipsoidal norms', lambda y: np.sqrt(y[0]**2+.08*y[1]**2+.08*y[2]**2)+np.sqrt(.1*y[0]**2+y[1]**2+.05*y[2]**2)+np.sqrt(.06*y[0]**2+.1*y[1]**2+1.5*y[2]**2+.2*y[1]*y[2])
    yield 'l_4 ball', lambda y: (y[0]**4+y[1]**4+y[2]**4)**.25
def cross(a,b): return np.array([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]])
NT=128; th=2*PI*np.arange(NT)/NT; c,s_=np.cos(th),np.sin(th)
def H(p,z,cv):                                    # gauge of IK; analytic in z, so the complex step may be used
    w1=cross(cv,z); w2=cross(z,w1); lam=sum(w1*w1)
    Y=w1[:,None]*c+w2[:,None]*s_
    return 2/(lam*np.sum(p(Y)**-2)*2*PI/NT)
def frame(e):
    i=np.argmin(abs(e)); q=np.zeros(3); q[i]=1; b1=np.cross(q,e); b1/=np.linalg.norm(b1); return b1,np.cross(e,b1),q
def grad(fun,z,h=1e-30):
    g=np.zeros(3)
    for i in range(3):
        w=z.astype(complex); w[i]+=1j*h; g[i]=fun(w).imag/h
    return g
gl,wl=np.polynomial.legendre.leggauss(28); NP=56
for name,p in bodies():
    total=rem=I1=I2=0.; solv=0.; mn=1e9
    for zt,wz in zip(gl,wl):
        for f in 2*PI*(np.arange(NP)+.5)/NP:
            r=np.sqrt(1-zt*zt); e=np.array([r*np.cos(f),r*np.sin(f),zt]); w=wz*2*PI/NP
            b1,b2,q=frame(e)
            Y=b1[:,None]*c+b2[:,None]*s_; rho=1/p(Y); A=np.sum(rho**2)*PI/NT      # A_K(e)
            z=e*A; fun=lambda Z:H(p,Z,q.astype(complex)); x=grad(fun,z)
            y=Y*rho
            G=np.zeros((3,NT))
            for i in range(3):
                W=y.astype(complex); W[i]+=1e-30j; G[i]=p(W).imag/1e-30
            a=x@G; R=rho/np.sqrt(A)
            F=np.fft.fft(a*R**3)/NT; m=np.fft.fftfreq(NT,1/NT)
            solv=max(solv,abs(F[1]),np.max(abs(F[::2])))                         # solvability (|m|=1) and antiperiodicity (even m)
            k=(abs(m)>=3)&(abs(m)%2==1); val=2*PI*np.sum(4*abs(F[k])**2/(m[k]**2-1)); mn=min(mn,val)
            rem+=w*A**3*val
            # int_M omega^d omega = int nu_L(dz) \oint l d tau ,  l = D^2H(z)[s,s], s = x cross y  (first form of (3.7))
            sv=np.cross(np.tile(x,(NT,1)),y.T)
            B=np.array([[ (grad(fun,z+1e-4*np.eye(3)[j])-grad(fun,z-1e-4*np.eye(3)[j]))[i]/2e-4 for j in range(3)] for i in range(3)])
            l=np.einsum('ti,ij,tj->t',sv,B,sv); I1+=w*A**3*np.sum(l*R**2)*2*PI/NT
            # 8 int_K h_{Pi T} = 2 int rho_K(e)^4 h_{Pi T}(e) de , area of T|e^perp by the support function (second form)
            kk=np.array([fun0 for fun0 in [1/ (np.sum((1/p(frame(d)[0][:,None]*c+frame(d)[1][:,None]*s_))**2)*PI/NT) for d in Y.T[::4]]])
            n=len(kk); K=np.fft.fft(kk)/n; mm=np.fft.fftfreq(n,1/n); area=PI*np.sum((1-mm**2)*abs(K)**2)
            I2+=w*2*p(e)**-4*area
    print('%-30s 8 int_K h_PiT = %.8f (via D^2H) %.8f (via projections)   8-I = %.8f   remainder = %.8f   min fibre term %.1e   solvability defect %.1e'%(name,I1,I2,8-I2,rem,mn,solv))
