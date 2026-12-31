# Curated by Paata Ivanisvili
# Own test of the necessary direction of (G_N) with functionals at a second end: X^o = D, x_0 = 0, x_1 = r, Y={x_0}, E_N={x_1}.
# S_A = sum A_n z^-n, K_A = sum conj(A_n) z^n ; Lambda: [g]_{0,l} (l<=N), g(r)-g(0), g'(r), g''(r)/2. Operator norm of
# G_L^{-1/2} M G_K^{-1/2} must be <=1 for univalent f = 1/z + ..., f(0)=oo.
import numpy as np, math, cmath, random
def pick(z,rho,a):
    e=cmath.exp(1j*a); x=e*z; k=rho*x/(1-x)**2
    d=np.sqrt(4*k+1+0j); w1=np.where(np.abs(k)<1e-14,k,(2*k+1-d)/(2*np.where(np.abs(k)<1e-14,1,k))); w2=(2*k+1+d)/(2*np.where(np.abs(k)<1e-14,1,k))
    return np.where(np.abs(w1)<=1,w1,w2)/e
def norm(F,N,r,L=400,M=2048,rad=0.7):
    # F(z) = z f(z) analytic near 0, F(0)=1 (normalized), f=F/z
    z=rad*np.exp(2j*np.pi*np.arange(M)/M)
    c=np.fft.fft(F(z))/M; c=c/rad**np.arange(M); c=c[:2*N+3]     # F = sum c_k z^k
    res=c[0]; c=c/res
    f0=c.copy()                                   # f = sum c_k z^{k-1}, c0=1
    f0[1]=0                                       # constant term removed
    a0=c[1]
    # Taylor of f at r
    R=min(r,1-r)*0.5; s=R*np.exp(2j*np.pi*np.arange(M)/M)
    v=(F(r+s)/res/(r+s)-a0); t=np.fft.fft(v)/M/R**np.arange(M); b=t[:3]
    # powers of t = f - a0 at 0 as Laurent series: coefficient index shift n
    pw=[None]; P=np.zeros(2*N+3,complex); P[0]=1
    cur=P
    for n in range(1,N+1):
        cur=np.convolve(cur,f0)[:2*N+3]; pw.append(cur.copy())   # t^n = sum cur_k z^{k-n}
    MA=np.zeros((N+3,N),complex)
    for n in range(1,N+1):
        # r_n = sum_{k<=n} d_k w^k with polar part z^-n
        d=np.zeros(n+1,complex); rem=np.zeros(n+1,complex); rem[n]=1
        for k in range(n,0,-1):
            d[k]=rem[k]
            for i in range(1,k+1): rem[i]-=d[k]*pw[k][k-i]
        for l in range(1,N+1):
            MA[l-1,n-1]=sum(d[k]*pw[k][k+l] for k in range(1,n+1))     # S_A has no coefficient of order l>=1 at 0
        const=sum(d[k]*pw[k][k] for k in range(1,n+1))
        # at r: Taylor of r_n(t) up to order 2
        val=0;d1=0;d2=0
        for k in range(1,n+1):
            val+=d[k]*b[0]**k; d1+=d[k]*k*b[0]**(k-1)*b[1]; d2+=d[k]*(k*b[0]**(k-1)*b[2]+(k*(k-1)/2*b[0]**(k-2)*b[1]**2 if k>1 else 0))
        MA[N,n-1]=val-const-r**-n; MA[N+1,n-1]=d1+n*r**(-n-1); MA[N+2,n-1]=d2-n*(n+1)/2*r**(-n-2)
    # functionals as vectors in g_l, l=1..L ; norm on coefficients: |g|^2 = pi sum l |g_l|^2
    l=np.arange(1,L+1); V=np.zeros((N+3,L))
    for i in range(N): V[i,i]=1
    V[N]=r**l; V[N+1]=l*r**(l-1.0); V[N+2]=l*(l-1)/2*r**(l-2.0)
    GL=(V/(np.pi*l)) @ V.T; GK=np.pi*np.arange(1,N+1)
    C=np.linalg.cholesky(GL); B=np.linalg.solve(C,MA)/np.sqrt(GK)[None,:]
    return np.linalg.svd(B,compute_uv=False)[0]
rng=random.Random(4)
for r in (0.3,0.6):
    mx={N:0 for N in (1,2,4,6)}
    for it in range(300):
        n=rng.randint(0,6); ps=[(rng.random()**0.4,rng.uniform(-math.pi,math.pi)) for _ in range(n)]; e=cmath.exp(1j*rng.uniform(-3,3))*rng.choice([1,1,rng.random()])
        def F(z,ps=ps,e=e):
            w=z
            for (rho,a) in ps: w=pick(w,rho,a)
            return z*(1/w+e*w)
        for N in mx: mx[N]=max(mx[N],norm(F,N,r))
    bad={N:norm(lambda z:1+1.1*z*z,N,r) for N in mx}
    bad2={N:norm(lambda z:1+0.3*z*z+0.45*z**3,N,r) for N in mx}
    print('r=',r,'univalent: max norm',{N:round(v,6) for N,v in mx.items()},' 1/z+1.1z:',{N:round(v,3) for N,v in bad.items()},' 1/z+.3z+.45z^2 (not univalent):',{N:round(v,3) for N,v in bad2.items()})
