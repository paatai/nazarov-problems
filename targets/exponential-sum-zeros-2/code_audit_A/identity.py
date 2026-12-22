# Curated by Paata Ivanisvili
# Audit, independent test of Lemma 2.1, Lemma 2.2 and of all estimates (a)-(d) of Step 1 and Step 2 (mpmath, 120 digits). Written from the statements of the lemmas.
# p[z_1..z_N,w] is computed from the divided differences of e^{mu z}; the functional modulo Q from the coefficients of G_w mod Q via the companion matrix, with G_w(x)=sum_m x^{N+m} h_m(z_1..z_N,w)/(N+m)!  (h_m complete homogeneous polynomials).
import mpmath as mp, random, sys
mp.mp.dps=120; random.seed(4)
def disc(r): 
    while True:
        z=complex(random.uniform(-1,1),random.uniform(-1,1))
        if abs(z)<=1: return mp.mpc(z)*r
def poly(roots):
    c=[mp.mpf(1)]
    for a in roots: c=[ (c[i-1] if i>0 else 0)-a*(c[i] if i<len(c) else 0) for i in range(len(c)+1)]
    return c                                   # c[i] coefficient of x^i
def homog(nodes,m):                            # complete homogeneous symmetric polynomials h_0..h_m
    h=[mp.mpf(1)]+[mp.mpf(0)]*m
    for a in nodes:
        for i in range(1,m+1): h[i]+=a*h[i-1]
    return h
def reduce_powers(Q,L):                        # x^k mod Q for k<L: rows of coefficients
    n=len(Q)-1; R=[]; v=[mp.mpf(0)]*n; v[0]=mp.mpf(1)
    for k in range(L):
        R.append(v[:]); t=v[-1]; v=[(v[i-1] if i>0 else 0)-t*Q[i] for i in range(n)]
    return R
def run(n,q,r,mult,name):
    N=n+q; mu=[disc(1) for _ in range(n)]; z=[disc(r) for _ in range(N)]
    if mult and n>=3: mu[1]=mu[0]; mu[2]=mu[0]; z[1]=z[0]; 
    if mult and N>=5: z[4]=z[3]
    mb=sum(mu)/n; zb=sum(z)/N; mu=[a-mb for a in mu]; z=[a-zb for a in z]; Q=poly(mu); beta=mp.mpf(1)/60; M=mp.sqrt(beta*n/r); rho=mp.sqrt(beta*n*r); L=N+150
    R=reduce_powers(Q,L+1); w=rho*mp.expjpi(mp.mpf(random.random())*2); h=homog(z+[w],L-N)
    F=[mp.fsum(h[m]*R[N+m][k]/mp.factorial(N+m) for m in range(L-N)) for k in range(n)]
    # random p in V_Q: random initial data p^{(k)}(0)=d_k; Taylor coefficients by the recursion; then p[z_1..z_N,w]=sum_j p^{(j)}(0)/j! h_{j-N}
    d=[mp.mpc(random.gauss(0,1),random.gauss(0,1))*mp.factorial(k) for k in range(n)]
    for j in range(n,L): d.append(-mp.fsum(Q[i]*d[j-n+i] for i in range(n)))
    lhs=mp.fsum(d[j]/mp.factorial(j)*h[j-N] for j in range(N,L)); rhs=mp.fsum(F[k]*d[k] for k in range(n)); err=abs(lhs-rhs)/(abs(lhs) if lhs != 0 else 1)
    # estimates
    T=[mp.expjpi(2*mp.mpf(i)/400) for i in range(400)]; qa=[abs(mp.polyval(Q[::-1],M*t)) for t in T]; B=poly(z); ba=[abs(mp.polyval(B[::-1],rho*t)) for t in T]
    S=mp.fsum((n-k)*(beta*n)**(N-k)*mp.factorial(k)/mp.factorial(N) for k in range(n)); G=max(abs(mp.fsum((M*t)**(N+m)*h[m]/mp.factorial(N+m) for m in range(L-N))) for t in T[:80])*mp.factorial(N)/M**N
    Tn=mp.fsum(abs(F[k])*mp.factorial(k)*rho**-k for k in range(n))*max(ba)      # true size of the operator h(w)<-h at this w
    print('%-10s n=%d q=%d r=%.4g: identity rel.err %.1e | log(Q+/Q-)=%.3f <= %.3f | log(B+/rho^N)=%.3f <= %.3f | |G|N!/M^N=%.3f <= Phi bound %.3f | sum=%.3e <= 4e beta^(q+1)=%.3e | norm %.2e <= S bound %.2e'%(name,n,q,r,err,mp.log(max(qa)/min(qa)),480*r,mp.log(max(ba)/rho**N),240*r*(1+mp.mpf(q)/n),G,mp.exp(beta+beta**2+4*beta*r),S,4*mp.e*beta**(q+1),Tn,mp.exp(480*r)*mp.exp(240*r*(1+mp.mpf(q)/n))*mp.exp(mp.mpf('.02')+r)*4*mp.e*beta**(q+1)))
for n,q,r in ((1,0,.001),(1,2,.001),(2,0,.002),(3,1,.003),(6,0,.002),(12,1,.01),(30,2,.02),(60,3,.05)):
    for mult in (False,True): run(n,q,r,mult,'multiple' if mult else 'simple')
