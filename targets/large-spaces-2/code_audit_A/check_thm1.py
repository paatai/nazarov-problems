"""Audit check of Theorems 1 and 1' (numerical evidence only).
Theorem 1: Y complex, 2-uniformly PL-convex (constant k); phases zeta_j that are coordinatewise maximal for ||sum zeta_j a_j x_j||,
y* a norming functional of y.  Checked: q_j = |y*(x_j)| * 2||y|| / (k a_j ||x_j||^2) >= 1.
Theorem 1': Y real with modulus s; signs that are coordinatewise maximal.  Checked: q_j = y*(eps_j a_j x_j) ||y|| / (s a_j^2 ||x_j||^2) >= 1.
Spaces: l_q^d (1 <= q <= 2), trace class S_1^d, l_1 direct sums; k = q/2 for l_q, k = 1/2 for S_1; s = q-1."""
import numpy as np
rng=np.random.default_rng(20261221)
def lq(q):
    n=lambda v: (np.abs(v)**q).sum(-1)**(1/q)
    def dual(y):
        a=np.abs(y); ph=np.where(a>0,y/np.where(a>0,a,1),0)
        z=np.conj(ph)*(a**(q-1) if q>1 else (a>0)*1.0)
        return z/n(y)**(q-1)          # sum z_i y_i = ||y||, dual norm 1
    return n,dual
def s1(d):
    m=lambda v: v.reshape(v.shape[:-1]+(d,d))
    n=lambda v: np.linalg.svd(m(v),compute_uv=False).sum(-1)
    def dual(y):
        U,S,V=np.linalg.svd(m(y)); return np.conj(U@V).reshape(-1)   # sum conj(W)_ik Y_ik = tr(W^* Y) = ||Y||_1
    return n,dual
T=np.exp(2j*np.pi*np.arange(720)/720)
def maximize_c(x,a,norm):
    n=len(a); z=np.exp(2j*np.pi*rng.random(n)); y=(z*a)@x; best=norm(y)
    for sweep in range(400):
        old=best
        for j in range(n):
            w=y-z[j]*a[j]*x[j]; c=norm(w[None,:]+T[:,None]*a[j]*x[j][None,:]); i=int(np.argmax(c)); t=2*np.pi*i/720; h=2*np.pi/720
            for _ in range(30):      # local refinement
                ts=np.linspace(t-h,t+h,9); v=norm(w[None,:]+np.exp(1j*ts)[:,None]*a[j]*x[j][None,:]); t=ts[int(np.argmax(v))]; h/=3
            if v.max()>best: best=v.max(); z[j]=np.exp(1j*t); y=w+z[j]*a[j]*x[j]
        if best-old<1e-13*best: break
    return z,y,best
def test_c(x,a,norm,dual,k):
    z,y,N=maximize_c(x,a,norm); f=dual(y); assert abs((f*y).sum()-N)<1e-9*N
    return min(abs((f*x[j]).sum())*2*N/(k*a[j]*norm(x[j])**2) for j in range(len(a)))
def test_r(x,a,q):
    norm,dual=lq(q); n=len(a); e=rng.choice([-1.,1.],n); y=(e*a)@x
    ch=True
    while ch:
        ch=False
        for j in range(n):
            y2=y-2*e[j]*a[j]*x[j]
            if norm(y2)>norm(y)*(1+1e-13): y=y2; e[j]=-e[j]; ch=True
    f=dual(y); s=q-1
    return min((f*x[j]).sum()*e[j]*a[j]*norm(y)/(s*a[j]**2*norm(x[j])**2) for j in range(n))
def weights(n):
    a=np.maximum(rng.random(n)**rng.choice([0,1,4]),1e-3)   # smaller a_j: the maximality test is lost in rounding errors
    return a/np.linalg.norm(a)
if __name__=='__main__':
    for name,(norm,dual),k,dim in [('l_1',lq(1),.5,6),('l_1.3',lq(1.3),.65,6),('l_2',lq(2),1.,5),('S_1(3)',s1(3),.5,9)]:
        m=np.inf
        for trial in range(60 if name!='S_1(3)' else 25):
            n=int(rng.integers(1,9)); x=rng.normal(size=(n,dim))+1j*rng.normal(size=(n,dim))
            if trial%3==1: x*= (rng.random((n,dim))<.4); x[:,0]+=1e-3
            if trial%3==2: x=x[:1]+.05*x      # nearly parallel vectors
            m=min(m,test_c(x,weights(n),norm,dual,k))
        print(f'Theorem 1,  Y = {name:7s}: min of the quotient {m:.4f} (must be >= 1)')
    for q in (1.05,1.3,1.7,2.0):
        m=np.inf
        for trial in range(400):
            n=int(rng.integers(1,12)); x=rng.normal(size=(n,5))
            if trial%3==2: x=x[:1]+.05*x
            m=min(m,test_r(x,weights(n),q))
        print(f"Theorem 1', Y = real l_{q}: min of the quotient {m:.4f} (must be >= 1)")
    # PL-convexity of L_1 with k = 1/2: mean over t of |1+rho e^{it}|, compared with (1+rho^2/2)^{1/2}
    r=np.linspace(0,4,801); mean=np.abs(1+r[:,None]*np.exp(2j*np.pi*(np.arange(4096)+.5)/4096)[None,:]).mean(1)
    print('k = 1/2 for L_1: min of (mean^2-1-rho^2/2) over 0<=rho<=4:',f'{(mean**2-1-r**2/2).min():.2e}')
