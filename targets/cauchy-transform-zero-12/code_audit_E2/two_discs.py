# Curated by Paata Ivanisvili
# Audit of constructor_A_ends (Theorem E1): own example, Om = sphere minus one or two closed discs, x_1 = 0, x_2 = oo, q = w.
# Odd functions on the double cover tau^2 = w: P = h(w)/tau, h(w) = e + sum_k sum_n c_{k,n} (r_k/(w-w_k))^n, h(0) = 1.
# P: Im P = const on every boundary component (horizontal slits), Q: Re Q = const (vertical slits).  Least squares on the circles.
import numpy as np
class Dom:
    def __init__(s,discs,N=150,M=1000):
        s.d=discs; s.N=N; t=2*np.pi*(np.arange(M)+.5)/M; s.t=t; s.w=[c+r*np.exp(1j*t) for c,r in discs]
        s.tau=[np.sqrt(c)*np.sqrt(w/c) for (c,r),w in zip(discs,s.w)]            # continuous branch on the circle (0 is outside of the disc)
        for (c,r) in discs: assert abs(c)>r
    def basis(s,w):                                                             # columns (r/(w-c))^n - (r/(0-c))^n ; so h = 1 + sum c_{k,n} column
        return np.concatenate([np.stack([(r/(w-c))**n-(r/(-c))**n for n in range(1,s.N+1)],-1) for c,r in s.d],-1)
    def solve(s,kind):                                                          # kind 0: Im P const, 1: Re Q const
        rows=[];rhs=[]; K=len(s.d)
        for k,(w,ta) in enumerate(zip(s.w,s.tau)):
            B=s.basis(w)/ta[:,None]; f=1/ta; C=np.zeros((len(w),K)); C[:,k]=-1
            A=np.concatenate([B.imag,B.real,C],1) if kind==0 else np.concatenate([B.real,-B.imag,C],1); rows.append(A); rhs.append(-(f.imag if kind==0 else f.real))
        A=np.concatenate(rows); b=np.concatenate(rhs); x,res,rk,sv=np.linalg.lstsq(A,b,rcond=1e-14); n=s.N*K
        return x[:n]+1j*x[n:2*n],abs(A @ x-b).max()
    def h(s,c,w): return 1+s.basis(np.asarray(w,complex)) @ c
    def dh0(s,c):
        o=[];
        for a,r in s.d: o+= [n*(r/(-a))**n/a for n in range(1,s.N+1)]            # d/dw (r/(w-a))^n at 0 = -n r^n/(-a)^{n+1} = n (r/(-a))^n / a
        return np.array(o) @ c
def run(discs,name):
    D=Dom(discs); cP,eP=D.solve(0); cQ,eQ=D.solve(1); p,pp=D.dh0(cP),D.dh0(cQ); cs,R=-(p+pp),p-pp
    print('%s: boundary error %.0e %.0e; p=%.8f%+.8fi, p\'=%.8f%+.8fi; p-p\' = %.10f%+.1ei; centre c_*=%.6f%+.6fi, R=%.8f'%(name,eP,eQ,p.real,p.imag,pp.real,pp.imag,R.real,R.imag,cs.real,cs.imag,R.real))
    I=0                                                                         # (1/2pi) int_{X^} |(P-Q)'|^2 dA = -(1/2pi)(1/2i) oint conj(f) df over the 2 K ovals (positively oriented)
    for w,ta in zip(D.w,D.tau):
        f=D.h(cP-cQ,w)/ta-1/ta; F=np.fft.fft(f)/len(f); k=np.fft.fftfreq(len(f),1/len(f)); I+=-np.pi*(k*abs(F)**2).sum()*2
    print('   (0.3): (1/2pi) int|(P-Q)_phi|^2 = %.10f'%(I/2/np.pi))
    rng=np.random.default_rng(0); w=rng.normal(size=60000)*1.2+1j*rng.normal(size=60000)*1.2+.5; w=np.concatenate([w,np.exp(rng.uniform(-6,6,20000))*np.exp(2j*np.pi*rng.uniform(size=20000))])
    for a,r in discs: w=w[abs(w-a)>r*1.0005]
    ta=np.sqrt(w)*rng.choice([-1,1],len(w)); hP,hQ=D.h(cP,w)/ta,D.h(cQ,w)/ta; S,Kf=(hP+hQ)/2,(hP-hQ)/2; q=1
    for _ in range(40):
        i=rng.permutation(len(w)); q=min(q,(1-abs(Kf-Kf[i])/abs(S-S[i])).min())
    print('   Lemma 9 on %d random pairs of points of the double cover: min(1-|K-K\'|/|S-S\'|) = %.2e (> 0)'%(40*len(w),q))
    W=np.concatenate(D.w+D.w); TA=np.concatenate(D.tau+[-t for t in D.tau]); lab=np.concatenate([np.full(len(D.t),k) for k in range(2*len(discs))]); S=(D.h(cP,W)+D.h(cQ,W))/2/TA; Kf=(D.h(cP,W)-D.h(cQ,W))/2/TA
    d=abs(S[:,None]-S[None,:]); g=abs(Kf[:,None]-Kf[None,:]); same=lab[:,None]==lab[None,:]; od=~np.eye(len(S),dtype=bool)
    print('   boundary points: same component ||S-S\'|-|K-K\'|| <= %.1e (equality expected), different components: min(|S-S\'|-|K-K\'|) = %.4f'%(abs(d-g)[same].max(),(d-g)[~same].min()))
    out=[]
    for lam in (0,.5,-.9j,.95*np.exp(1j)):                                       # injective: argument principle at random points of the image; area identity (5.1)
        z=S+lam*Kf; hol=0; n=len(D.t); ar=0
        for k in range(2*len(discs)): F=np.fft.fft(z[k*n:(k+1)*n])/n; ar+=np.pi*(np.fft.fftfreq(n,1/n)*abs(F)**2).sum()
        i=rng.integers(0,len(w),40); zz=(D.h(cP,w[i])*(1+lam)+D.h(cQ,w[i])*(1-lam))/2/ta[i]; ind=[sum(np.sum(np.angle((np.roll(z[k*n:(k+1)*n],-1)-a)/(z[k*n:(k+1)*n]-a)))/2/np.pi for k in range(2*len(discs))) for a in zz]
        out.append((lam,abs(ar)/ (np.pi*R.real/2*(1-abs(lam)**2)),max(abs(np.round(ind)))))
    print('   lam, a(Z_lam)/(pi del(1-|lam|^2)), max |total index of the boundary about image points| (0 = injective):',[(str(np.round(l,2)),round(a,8),float(i)) for l,a,i in out]); return D,cP,cQ,cs,R.real
if __name__=='__main__':
    run([(1.0+0j,.8)],'one disc |w-1|<0.8')
    run([(1.0+.3j,.6),(-.7+.5j,.5)],'two discs')
    run([(1.0+.3j,.9),(-1.1-.2j,1.0)],'two discs, close to 0')
    # closed form for one disc |w-1|<r (elliptic integrals of modulus r; equivalent to the classical disc for z g''(z)/g'(z), g univalent in |z|>1, z = -1/r)
    from scipy.special import ellipk,ellipe
    for r in (.5,.8,.9):
        D=Dom([(1+0j,r)]); cP,_=D.solve(0); cQ,_=D.solve(1); p,pp=D.dh0(cP),D.dh0(cQ); q=ellipe(r*r)/ellipk(r*r)
        print('r=%.1f: c_* = %.10f, closed form 2+r^2/(1-r^2)-2(E/K)/(1-r^2) = %.10f;  R = %.10f, closed form 2(1-E/K)/(1-r^2) = %.10f'%(r,-(p+pp).real,2+r*r/(1-r*r)-2*q/(1-r*r),(p-pp).real,2*(1-q)/(1-r*r)))
