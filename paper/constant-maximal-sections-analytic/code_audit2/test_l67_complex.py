# Curated by Paata Ivanisvili
# Lemma 6.7(a),(b) and (6.14) in complex directions: f real on the sphere, g in SO(d,C) with tau(g) = 1.2, F = f o g (complex on Sigma).
# F(z) = sum c ((g^T a).z)^k. eps = sup |F| on Q_r is set to 0.03 r^2. Tested: the critical value D(g) satisfies |D(g) - V_F(1)/2| <= C eps r^-2 int |beta|^2.
# Reported: C needed; max|q|/r; the critical point |s_f|/(c r); D(g) is also compared with an independent evaluation: analytic continuation of the real function
# u -> P_K - M_K along the one-parameter group exp(i t L), computed by a Cauchy integral over real rotations of the period (d=3, small t).
import numpy as np
from scipy.linalg import expm
from bodies import *
rng=np.random.default_rng(11)
def gen(d):
    A=rng.normal(size=(d,d));A=A-A.T; return A/np.linalg.norm(A,2)
def supQr(terms,d,r,N=20000):
    A=rng.normal(size=(N,d));A/=np.linalg.norm(A,axis=1)[:,None];B=rng.normal(size=(N,d));B-=A*(A*B).sum(1)[:,None];B/=np.linalg.norm(B,axis=1)[:,None]; Z=np.cosh(r)*A+1j*np.sinh(r)*B
    return abs(sum(c*(Z @ a)**k for c,a,k in terms)).max()
for d,m in ((3,120),(4,30)):
    X,W=sphere(d-1,m)
    for r,ks in ((1.,(2,3)),(.5,(3,4)),(.25,(4,7)),(.125,(8,11))):
        res=[]
        for rep in range(4):
            g=expm(1j*1.2*gen(d)) @ expm(gen(d)); T=[]
            for k in ks:
                a=null(rng,d);c=rng.normal()+1j*rng.normal(); w=np.exp(-1.2*k); T+=[(c*w/2,g.T @ a,k),(np.conj(c)*w/2,g.T @ np.conj(a),k)]
            e0=supQr(T,d,r); eps=.03*r*r; T=[(c*eps/e0,a,k) for c,a,k in T]; K=Body(T,real=False)
            P,b=projection(K,X,W); V=(W*b*b).sum()-(W*b).sum()**2/W.sum(); I2=(W*abs(b)**2).sum(); M,s=critical(K,X,W,(W*b).sum()/W.sum()); q=section(K,X,W,s)[1]
            res.append((abs(P-M-V/2)/(eps/r**2*I2),abs(q).max()/r,abs(s)/r,abs(V)/I2))
        R=np.array(res); print('d=%d r=%-5g degrees %-8s needed C: %.3f, max|q|/r %.1e, |s_f|/r %.1e, |V|/int|beta|^2 between %.2f and %.2f'%(d,r,ks,*R[:,:3].max(0),R[:,3].min(),R[:,3].max()),flush=True)
# independent check of the continuation: the real function u -> P_K - M_K on a circle of directions, continued by its Fourier series.
# Amplitude 1e-3, so that mu_f(t+delta) is small as the lemma demands. (With amplitude 1e-2 the coefficients decay only like exp(-0.77 k): the continued function
# has a singularity near t = 0.77, where mu_f is about 0.25; this is outside the hypothesis |f| <= c_1 r^2, and the comparison fails there, as it must.)
d=3;X,W=sphere(2,120); L=np.zeros((3,3));L[0,2]=-1;L[2,0]=1
a=[null(rng,3) for _ in range(3)];ks=(2,3,4);c0=[rng.normal()+1j*rng.normal() for _ in a]
for amp in (1e-3,1e-4):
    cs=[amp*c for c in c0]
    def Dg(g):
        T=[]
        for c,aa,k in zip(cs,a,ks): T+=[(c/2,g.T @ aa,k),(np.conj(c)/2,g.T @ np.conj(aa),k)]
        K=Body(T,real=False);P,b=projection(K,X,W);M,s=critical(K,X,W,(W*b).sum()/W.sum());return P-M,((W*b*b).sum()-(W*b).sum()**2/W.sum())/2
    n=96;v=np.array([Dg(expm(2*np.pi*j/n*L))[0] for j in range(n)]);c=np.fft.fft(v)/n;fr=np.fft.fftfreq(n,1/n)
    print('amplitude %g, |Fourier coefficients| at k=0,4,8,12,16: %s'%(amp,' '.join('%.0e'%abs(c[k]) for k in (0,4,8,12,16))))
    for t,kc in ((.3,16),(.6,12),(1.,12)):
        cont=sum(cj*np.exp(1j*k*(1j*t)) for cj,k in zip(c,fr) if abs(k)<=kc); D,V2=Dg(expm(1j*t*L)); print('   t=%.1f: D(exp(itL)) = %.8g%+.8gi, relative difference to the continuation %.1e, relative difference to V/2 %.1e'%(t,D.real,D.imag,abs(D-cont)/abs(D),abs(D-V2)/abs(D)))
