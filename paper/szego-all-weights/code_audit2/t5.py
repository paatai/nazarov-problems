# Curated by Paata Ivanisvili
# Theorem 1.7, first statement, for W with zeros on the circle, against the formulation of Byrnes-Georgiou-Lindquist-Megretski:
# a=A_B, b=zB, |a|^2-|b|^2=W, (b/a)(S)=T with T the Toeplitz matrix of zf.  Here: b = T a (their relation) for random B, W=prod(1-cos)
import numpy as np
rng=np.random.default_rng(3)
def spectral(c):                                  # c: coefficients of nonneg trig polynomial, index -L..L -> outer polynomial
    L=(len(c)-1)//2; N=1<<16; th=2*np.pi*np.arange(N)/N; v=sum(c[j+L]*np.exp(1j*j*th) for j in range(-L,L+1)).real
    lg=np.log(np.maximum(v,1e-300))/2; h=np.fft.fft(lg)/N; g=np.zeros(N,complex); g[0]=h[0]; g[1:N//2]=2*h[1:N//2]
    a=np.fft.fft(np.exp(np.fft.ifft(g)*N))/N; return a[:L+1]
mx=0
for tr in range(20):
    L=rng.integers(1,5); w=np.array([1.0+0j]); ths=rng.uniform(0,2*np.pi,L)
    for t in ths: w=np.convolve(w,[-np.exp(1j*t)/2,1,-np.exp(-1j*t)/2])
    B=(rng.normal(size=L)+1j*rng.normal(size=L))*rng.uniform(.1,2); BB=np.convolve(np.conj(B[::-1]),B)             # |B|^2, index -(L-1)..L-1
    c=w.copy(); c[1:-1]+=BB
    # exact factorisation through the roots
    r=np.roots(c[::-1]); r=r[np.argsort(-abs(r))][:L]; a=np.poly(r)[::-1]; a=a*np.exp(-1j*np.angle(a[0])); s=np.sqrt(c[L].real/np.sum(abs(a)**2)); a=a*s
    chk=np.max(abs(np.convolve(np.conj(a[::-1]),a)-c))
    f=np.zeros(L+1,complex)                        # Taylor coefficients of zB/a
    b=np.concatenate([[0],B])
    for n in range(L+1): f[n]=(b[n]-sum(f[j]*a[n-j] for j in range(n)))/a[0]
    T=np.array([[f[i-j] if i>=j else 0 for j in range(L+1)] for i in range(L+1)])
    mx=max(mx,chk,np.max(abs(T @ a-b))); assert np.linalg.norm(T,2)<1
print('20 random (W,B), W with L zeros on the circle: ||T||<1 always, max error of |a|^2-|b|^2=W and of b=Ta: %.1e'%mx)
