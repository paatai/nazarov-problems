# Curated by Paata Ivanisvili
# Test of Theorem 1.1 for few frequencies: sets with density delta in every cell of length 1/M; LP for max|p(x)| under |p|<=1 on E
import sys; sys.path.insert(0,'/tmp/py')
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(5)
def ratio(fr,tE,xs,K=16):
    A=np.exp(1j*np.outer(tE-.5,fr)); B=np.exp(1j*np.outer(xs-.5,fr)); ph=np.exp(-2j*np.pi*np.arange(K)/K); best=0
    MM=np.vstack([np.hstack([(u*A).real,-(u*A).imag]) for u in ph])
    for b in B:
        r=linprog(-np.hstack([b.real,-b.imag]),A_ub=MM,b_ub=np.ones(len(MM)),bounds=[(None,None)]*(2*len(fr)),method='highs')
        if r.status==0: best=max(best,-r.fun)
    return best
def beta(d,n=20000):
    v=(np.arange(n)+.5)/n*d; return np.mean(-np.log(np.sin(np.pi*v/2)))
M=10
for d in (.3,.5,.8):
    for n in (2,3,4,5):
        best=(-1,'')
        for it in range(40):
            kind=('periodic','random place in each cell','two pieces in each cell')[it%3]; t=[]; xs=[0.,1.]
            for c in range(M):
                g=(1-d)/M
                if kind=='periodic': a=(c+.5)/M-g/2; G=[(a,a+g)]
                elif kind[0]=='r': a=(c+rng.uniform(0,d))/M; G=[(a,a+g)]
                else: u=rng.uniform(0,1); G=[(c/M,c/M+u*g),((c+1)/M-(1-u)*g,(c+1)/M)]
                y=(c+(np.arange(9)+.5)/9)/M; ok=np.ones(9,bool)
                p=np.concatenate([np.linspace(c/M,(c+1)/M,14)]+[np.array(q) for q in G])
                keep=np.array([not any(q0<z<q1 for q0,q1 in G) for z in p]); t.append(p[keep]); xs+= [(q0+q1)/2 for q0,q1 in G]
            t=np.concatenate(t); r=it%4
            fr=np.arange(n)*2*np.pi*M if r==0 else np.sort(rng.uniform(0,10**rng.uniform(.5,2.1),n)) if r<3 else np.sort(2*np.pi*M*rng.integers(0,4,n)+rng.uniform(0,3,n))
            R=ratio(fr,t,np.array(xs)); best=max(best,(np.log(max(R,1e-9))/(n-1),kind+', list '+str(r)))
        print(f'delta={d} n={n}: largest log(ratio)/(n-1) = {best[0]:.4f} ({best[1]}); beta = {beta(d):.4f}; log cot = {np.log(1/np.tan(np.pi*d/4)):.4f}; one full period: {np.log(np.cosh((n-1)*np.arccosh(1/np.sin(np.pi*d/2))))/(n-1):.4f}')
