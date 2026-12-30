# Curated by Paata Ivanisvili
# Tests of identities used in constructor_B.md (N082): matrix A, Lemma 7 (cancellation) in the image plane by Taylor series.
import numpy as np, mpmath as mp
rng=np.random.default_rng(1)
err=0
for _ in range(200):
    m=0.6*rng.random()*np.exp(2j*np.pi*rng.random()); c=(rng.normal()+1j*rng.normal())
    f=lambda v:c*(v+m*np.conj(v))
    D=np.array([[f(1).real,f(1j).real],[f(1).imag,f(1j).imag]])
    A=np.linalg.det(D)*np.linalg.inv(D.T @ D)
    v=rng.normal()+1j*rng.normal(); w=A @ np.array([v.real,v.imag])
    err=max(err,abs(w[0]+1j*w[1]-((1+abs(m)**2)*v-2*m*np.conj(v))/(1-abs(m)**2)))
print('matrix A: max error',err)
mp.mp.dps=40
def expser(p,n):           # Taylor coefficients of exp(sum p_k z^k)
    e=[mp.mpf(0)]*n; e[0]=mp.exp(p[0])
    for k in range(1,n): e[k]=sum(j*p[j]*e[k-j] for j in range(1,k+1) if p[j]!=0)/k
    return e
n=420
for a,Ns in((mp.mpf(1)/2,(2,9)),(mp.mpf(1)/4,(3,11,40))):
    Lam=1/(4*a); mu={0:mp.mpf(1)}
    for N in Ns:
        new={}
        for k,v in mu.items():
            for s,cf in((0,mp.mpf(1)),(N,a/2),(-N,a/2)): new[k+s]=new.get(k+s,0)+v*cf
        mu=new
    H=[mp.mpf(0)]*n; H[0]=mp.mpf(1)
    for k,v in mu.items():
        if 0<k<n: H[k]=2*v
    S=expser([-x for x in H],n)
    b=[mp.mpf(0)]*n
    for k in range(1,n-1): b[k+1]=-Lam*k*S[k]/(k+1)
    E=expser(b,n); Zc=[mp.mpf(0)]+[E[k]/(k+1) for k in range(n-1)]
    ev=lambda c,x: mp.polyval(c[::-1],x)
    p0=mp.mpc('0.8','0.36'); w0=ev(Zc,p0); h=mp.mpf('1e-7')
    def Zinv(w):
        x=p0
        for _ in range(30):
            d=(ev(Zc,x)-w)/ev(E,x); x-=d
            if abs(d)<mp.mpf(10)**-34: break
        return x
    psi=lambda w: Lam*mp.re(ev(H,Zinv(w))); th=lambda w:-mp.log(abs(Zinv(w)))
    d1=lambda F:((F(w0+h)-F(w0-h))/(2*h)-1j*(F(w0+1j*h)-F(w0-1j*h))/(2*h))/2
    def d2(F):
        c=F(w0); xx=(F(w0+h)-2*c+F(w0-h))/h**2; yy=(F(w0+1j*h)-2*c+F(w0-1j*h))/h**2
        xy=(F(w0+h+1j*h)-F(w0+h-1j*h)-F(w0-h+1j*h)+F(w0-h-1j*h))/(4*h*h)
        return (xx-yy-2j*xy)/4
    Zp=ev(E,p0); f0=ev(S,p0)/Zp
    lhs=(f0*d1(psi)-d2(th))*Zp**2
    print('a=',a,'lhs',mp.nstr(lhs,12),'-1/(2z^2)',mp.nstr(-1/(2*p0**2),12),'|f0 dpsi0 Z^2|=',mp.nstr(abs(f0*d1(psi)*Zp**2),5))
