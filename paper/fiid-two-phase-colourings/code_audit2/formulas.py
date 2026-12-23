# Curated by Paata Ivanisvili
# Own evaluation of the formulas of Sections 2 and 3 (floating point), written from the text of the paper only.
# Checks: (1) meaning of the numbers: edge identity sum over compatible pairs of types = 1-2*density(I);
#         (2) largest spectral radius of M(x(t),t) and where; (3) density of I, average degree of F, P_J, number of types.
import sys, numpy as np
from math import comb
from mpmath import mp, mpf
mp.dps=400
def phase1(d,th):
    """th: thresholds as numbers with at most three decimals; the recursion is evaluated with 400 decimal digits, because it amplifies errors"""
    J=len(th); T=[int(round(1000*c)) for c in th]; pq=[[mpf(min(1000,max(0,c-1000*i)))/1000 for i in range(d+1)] for c in T]
    p=[mpf(0)]*(d+1); p[d]=mpf(1); rows=[]; P=mpf(1)
    for n in range(J):
        P0=sum(p); l=[z/P0 for z in p]; q=pq[n]
        a=sum(l[i]*q[i] for i in range(1,d+1)); g=sum(l[i]*q[i]*(1-a)**(i-1) for i in range(1,d+1)); b=a-g
        s=sum(l[i]*(1-q[i])*(1-g)**(i-1) for i in range(1,d+1)); de=1-a-s
        new=[mpf(0)]*(d+1)
        for k in range(1,d+1): new[k]=sum(p[i]*(1-q[i])*comb(i-1,k-1)*s**(k-1)*(b+de)**(i-k) for i in range(k,d+1))
        p=new; P*=s; rows.append(tuple(float(z) for z in (a,g,b,de,s,P)))
    return np.array([[float(z) for z in r] for r in pq]),rows
def H(d,pi,rows,y,nu):
    """y: dict with arrays r,b,c,s (length J) and number e; returns the same structure and R_0(d)"""
    J=len(rows); W=[None]*(J+1); w=np.zeros(d+1); w[d]=1; W[0]=w; E=[];HH=[]
    out={k:np.zeros(J) for k in 'rbcs'}
    for n in range(1,J+1):
        a,g,b,de,s,P=rows[n-1]; e=de*y['r'][n-1]+b*y['b'][n-1]; h=1-nu[n-1]+nu[n-1]*y['s'][n-1]; E.append(e); HH.append(h)
        new=np.zeros(d+1)
        for k in range(1,d+1): new[k]=sum(W[n-1][i]*(1-pi[n-1][i])*comb(i-1,k-1)*s**(k-1)*e**(i-k) for i in range(k,d+1))
        W[n]=new
    R=np.array([y['e']**i for i in range(d+1)]); out['e']=sum(W[J][i]*y['e']**(i-1) for i in range(1,d+1))
    for n in range(J,0,-1):
        a,g,b,de,s,P=rows[n-1]; e=E[n-1]; h=HH[n-1]; z=a*y['c'][n-1]; f=s*h+e; m=s*h+de*y['r'][n-1]; q=pi[n-1]
        out['s'][n-1]=sum(W[n][i]*R[i-1] for i in range(1,d+1))
        out['r'][n-1]=sum(W[n-1][i]*(1-q[i])*((f+g)**(i-1)-f**(i-1)) for i in range(1,d+1))
        out['b'][n-1]=sum(W[n-1][i]*q[i]*((m+z)**(i-1)-m**(i-1)) for i in range(1,d+1))
        out['c'][n-1]=sum(W[n-1][i]*q[i]*(m+z)**(i-1) for i in range(1,d+1))
        R=np.array([q[i]*((m+z)**i-m**i)+(1-q[i])*((f+g)**i-f**i+sum(comb(i,k)*s**k*e**(i-k)*R[k] for k in range(i+1))) for i in range(d+1)])
    return out,R[d]
def ones(J): return {**{k:np.ones(J) for k in 'rbcs'},'e':1.0}
def setup(d,th):
    pi,rows=phase1(d,th); J=len(th); h1,R0=H(d,pi,rows,ones(J),np.ones(J)); nu=np.array([h1['s'][n]/rows[n][5] for n in range(J)])
    return pi,rows,h1,nu,R0
def vec(o): return np.concatenate([o['r'],o['b'],o['c'],o['s'],[o['e']]])
def unvec(v,J): return {'r':v[:J],'b':v[J:2*J],'c':v[2*J:3*J],'s':v[3*J:4*J],'e':v[4*J]}
class Model:
    def __init__(s,d,q,th):
        s.d,s.q,s.J=d,q,len(th); s.pi,s.rows,s.h1,s.nu,s.R0=setup(d,th); s.v1=vec(s.h1); s.live=s.v1>1e-14
    def Phi(s,y):
        o,_=H(s.d,s.pi,s.rows,unvec(y,s.J),s.nu); w=vec(o); r=np.zeros_like(w); r[s.live]=w[s.live]/s.v1[s.live]; return r
    def G(s,x,t):
        return (1-t)*sum((-1)**j*(j-1)*comb(s.q,j)*s.Phi((1-t)**3*(1-j/s.q*(1-x))) for j in range(2,s.q+1))
    def Mv(s,x,t,v,h=1e-6):
        return (s.G(x+h*v,t)-s.G(x-h*v,t))/(2*h)
def radius(M,x,t):
    v=np.ones(4*M.J+1); v[~M.live]=0; lam=0
    for it in range(400):
        w=M.Mv(x,t,v); n=np.max(np.abs(w)); 
        if n==0: return 0
        if abs(n-lam)<1e-7*n: return n
        lam=n; v=w/n
    return lam
if __name__=='__main__':
    d,q,f=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    L=[int(x) for l in open(f) if l[0]!='#' for x in l.split()]; th=[c/1000 for c in L[1:]]; assert len(th)==L[0]
    M=Model(d,q,th); h=M.h1; dens=1-M.R0
    edges=sum((h['r'][n]+h['b'][n]+h['s'][n])**2-h['b'][n]**2-h['s'][n]**2+h['c'][n]**2 for n in range(M.J))+h['e']**2
    print('d',d,'q',q,'J',M.J,'live types',int(M.live.sum()),'P_J %.6f'%M.rows[-1][5]); print('density of I %.6f'%dens,' 1-2 density %.10f'%(1-2*dens),' sum over pairs of types %.10f'%edges,' average degree of F %.4f'%(d*(1-2*dens)/(1-dens)))
    grid=[float(x) for l in open(sys.argv[4]) if l[0]!='#' for x in l.split()]
    x=np.ones(4*M.J+1); x[~M.live]=0; best=(0,0)
    for t in grid[:-1]:
        for it in range(4000):
            z=M.G(x,t); 
            if np.max(np.abs(z-x))<1e-11: break
            x=z
        r=radius(M,x,t)
        if r>best[0]: best=(r,t)
    print('largest spectral radius on the grid %.4f at t=%.6f'%best)
