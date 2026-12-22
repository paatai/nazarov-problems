# Curated by Paata Ivanisvili
# Audit, test of the logic of Lemma 2.2 on functions that really have many zeros: if p in V_Q vanishes at z_1..z_N, then h=p/B satisfies h(w)=sum_k F_k(w) p^{(k)}(0),
# hence for EVERY M>max|mu| and EVERY rho the number T = max_{|w|=rho} sum_k |F_k(w)| k! rho^{-k} max_{|z|=rho}|B| must be >= 1 (T <= S, so S >= 1 as well).
# Printed: relative error of the identity, min of T over a grid of (M,rho) (must be >= 1), and for comparison the same minimum for random zero sets of the same size in the same disc.
import mpmath as mp, random
mp.mp.dps=60; random.seed(7)
def poly(roots):
    c=[mp.mpf(1)]
    for a in roots: c=[(c[i-1] if i>0 else 0)-a*(c[i] if i<len(c) else 0) for i in range(len(c)+1)]
    return c
def homog(nodes,m):
    h=[mp.mpf(1)]+[mp.mpf(0)]*m
    for a in nodes:
        for i in range(1,m+1): h[i]+=a*h[i-1]
    return h
def reduce_powers(Q,L):
    n=len(Q)-1; R=[]; v=[mp.mpf(0)]*n; v[0]=mp.mpf(1)
    for k in range(L): R.append(v[:]); t=v[-1]; v=[(v[i-1] if i>0 else 0)-t*Q[i] for i in range(n)]
    return R
def F_of(zc,w,R,n,N,L):
    h=homog(zc+[w],L-N); return [mp.fsum(h[m]*R[N+m][k]/mp.factorial(N+m) for m in range(L-N)) for k in range(n)]
def centre(mu,c,z):
    n=len(mu); N=len(z); mb=sum(mu)/n; zb=sum(z)/N
    return [a-mb for a in mu],[ck*mp.exp(a*zb) for ck,a in zip(c,mu)],[a-zb for a in z]
def test(name,mu,c,z,r):
    n=len(mu); N=len(z); mu,c,z=centre(mu,c,z); Q=poly(mu); L=N+90; R=reduce_powers(Q,L+1)
    d=[mp.fsum(ck*a**k for ck,a in zip(c,mu)) for k in range(n)]; mm=max(abs(a) for a in mu); err=mp.mpf(0)
    p=lambda w: mp.fsum(ck*mp.exp(a*w) for ck,a in zip(c,mu)); B=lambda w: mp.fprod(w-a for a in z)
    for t in range(6):
        w=mp.mpf(r)*mp.mpf(1.3)*mp.expjpi(mp.mpf(random.random())*2); lhs=p(w)/B(w); F=F_of(z,w,R,n,N,L); rhs=mp.fsum(F[k]*d[k] for k in range(n)); err=max(err,abs(lhs-rhs)/abs(lhs))
    def Tmin(zs):
        best=(mp.inf,0,0)
        for rho in [mp.mpf(r)*2**(mp.mpf(j)/2) for j in range(-4,9)]:
            Bp=max(abs(mp.fprod(rho*mp.expjpi(mp.mpf(j)/32)-a for a in zs)) for j in range(64))
            for w in [rho*mp.expjpi(mp.mpf(j)/16) for j in range(32)]:
                F=F_of(zs,w,R,n,N,L); v=mp.fsum(abs(F[k])*mp.factorial(k)*rho**-k for k in range(n))*Bp
                if w==rho or v>cur: cur=v
            if cur<best[0]: best=(cur,rho)
        return best
    T=Tmin(z); rnd=[]
    for _ in range(3):
        zz=[]
        while len(zz)<N:
            q=complex(random.uniform(-1,1),random.uniform(-1,1))
            if abs(q)<=1: zz.append(mp.mpc(q)*r)
        zb=sum(zz)/N; rnd.append(Tmin([a-zb for a in zz])[0])
    print('%-34s n=%d N=%d r=%.4f max|mu|=%.3f: identity rel.err %.1e | min T over rho = %.4f at rho=%.3f (must be >= 1) | random zero sets: %s'%(name,n,N,r,mm,err,T[0],T[1],' '.join('%.3g'%x for x in rnd)),flush=True)
pi=mp.pi
test('sin z, zeros 0,pi',[1j,-1j],[1,-1],[mp.mpf(0),pi],float(pi/2))
test('sin z, zeros -2pi..2pi',[1j,-1j],[1,-1],[k*pi for k in range(-2,3)],float(2*pi))
for n in (3,4,5,6):
    g=lambda t: mp.fsum((-1)**j*t**j*mp.factorial(n-1)/mp.factorial((j+1)*n-1) for j in range(60))
    t0=mp.findroot(g,mp.factorial(2*n-1)/mp.factorial(n-1)*mp.mpf('1.02')); R1=t0**(mp.mpf(1)/n)
    om=[mp.expjpi(2*mp.mpf(k)/n) for k in range(n)]; z=[mp.mpf(0)]*(n-1)+[R1*mp.expjpi((2*mp.mpf(j)+1)/n) for j in range(n)]
    test('roots of unity, order n-1 at 0, n on a circle',om,om,z,float(R1))
