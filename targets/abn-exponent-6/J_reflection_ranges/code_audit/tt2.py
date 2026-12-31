# Curated by Paata Ivanisvili : adversarial search for Theorem 1, for the comparison claim of 1.2 [u(p) J_M <= M(p) int_E X_T, stronger than (1.1)] and for Theorem 2; comb constant.
import numpy as np,sys,time
from tt1 import *
rng=np.random.default_rng(int(sys.argv[1])); TT=float(sys.argv[2])
# parameters: logs of lengths and gaps, index i, log distances: p=b_i-end..., delta
def unpack(z,n):
    L=np.exp(np.clip(z[:n],-9,9)); g=np.exp(np.clip(z[n:2*n-1],-9,9)); x=0.; c=[]
    for i in range(n): c.append((x,x+L[i])); x+=L[i]+(g[i] if i<n-1 else 0)
    return c
def R(z,n,i,mode):
    c=unpack(z,n); fr=1/(1+np.exp(-np.clip(z[2*n-1],-12,12))); a,b=c[i]; d=fr*(b-a)+np.exp(np.clip(z[2*n],-9,9))
    try: r,D=ratio1(c,i,fr,d)
    except np.linalg.LinAlgError: return -1
    if D is None: return -1
    if mode==0: return r
    M,p,d,I,m=D; Mp2,J2,E=comparison(M,p,d); return M.u(p)*np.sqrt(J2/Mp2)/I
for mode,name in ((0,'(1.1): u(p)(m/s)^{1/2}/int_E X_T'),(1,'claim of 1.2: u(p)J_M/(M(p) int_E X_T)')):
    t0=time.time(); res={}; ev=0
    while time.time()-t0<TT/3:
        n=int(rng.integers(1,6)); i=int(rng.integers(0,n)); z=rng.normal(size=2*n+1)*1.2; s=R(z,n,i,mode); st=1.; ft=0
        while st>1e-3 and time.time()-t0<TT/3:
            y=z+rng.normal(size=2*n+1)*st*(rng.random(2*n+1)<.5); q=R(y,n,i,mode); ev+=1
            if q>s: z,s=y,q; st*=1.3; ft=0
            else: ft+=1; st*=.93
        # is there at least one component of T inside the window (L not empty)?
        c=unpack(z,n); fr=1/(1+np.exp(-z[2*n-1])); a,b=c[i]; d=fr*(b-a)+np.exp(z[2*n]); 
        if s>res.get(n,(-1,))[0]: res[n]=(s,[tuple(np.round(x,4)) for x in c],i,round(a+fr*(b-a),4),round(d,4))
    print(name,' evaluations',ev); 
    for n in sorted(res): print('   n=%d  largest value %.6f'%(n,res[n][0]),res[n][1:],flush=True)
# comb: period a, gaps 2 w d, v=u at distance (1-w)d from the gap ; formula (2/pi) w arccosh(1/w)
for w in (.3,.552,.8):
    d=1.; a=60.; K=31; c=[(j*a,j*a+a-2*w*d) for j in range(K)]; M=Mart(c); j=K//2; p=c[j][1]-(1-w)*d; v=M.u(p); T=sum(y-x for x,y in c)
    print('comb, 31 periods, period 60, w=%.3f: v/(delta) at the middle gap * |N|/|T| = %.4f ; formula (2/pi) w arccosh(1/w) = %.4f'%(w,v/d*(2*w*d*(K-1))/T,2/np.pi*w*np.arccosh(1/w)))
W=np.linspace(.01,.99,981); f=2/np.pi*W*np.arccosh(1/W); print('maximum of the formula: %.4f at w=%.3f'%(f.max(),W[f.argmax()]))
