# Curated by Paata Ivanisvili
# Theorem 12.1: largest q(x0), |q| <= 1 on E, for real q in H_Lambda (omega = 0; enough for symmetric lists), by linear programming, I = [-1/2,1/2]
# (i) sup over x0 in I against c_n(1/|E|); (ii) x0 = right end point: random unions of intervals against the best interval of the same measure
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(3)
def lst(K,D,N): return [k+D*(j-(N-1)/2) for k in K for j in range(N)]
def basis(L,x):
    v=sorted(L); out=[]; i=0
    while i<len(v):
        m=sum(abs(w-v[i])<1e-9 for w in v)
        a=v[i]
        for r in range(m):
            if abs(a)<1e-9: out.append(x**r)
            elif a>0: out+=[x**r*np.cos(a*x),x**r*np.sin(a*x)]
        i+=m
    return np.array(out)
def solve(L,E,x0,M=240):
    T=sum(b-a for a,b in E); xs=np.concatenate([(a+b)/2+(b-a)/2*np.cos(np.linspace(0,np.pi,max(14,int(M*(b-a)/T)))) for a,b in E])
    A=basis(L,xs).T; Q,R=np.linalg.qr(A); c=np.linalg.solve(R.T,basis(L,np.array([x0]))[:,0])
    r=linprog(-c,A_ub=np.vstack([Q,-Q]),b_ub=np.ones(2*len(xs)),bounds=[(None,None)]*len(c),method='highs')
    return -r.fun
def cn(n,r):
    x=2*r-1; P=[1.0,x]
    for k in range(1,n): P.append(((2*k+1)*x*P[k]-k*P[k-1])/(k+1))
    return sum((2*k+1)*P[k]**2 for k in range(n))**.5
def rnd(d):
    k=rng.integers(2,4); le=rng.dirichlet(np.ones(k)*rng.choice([.5,2]))*d; ga=rng.dirichlet(np.ones(k+1)*rng.choice([.4,2]))*(1-d)
    p=-.5; E=[]
    for i in range(k): p+=ga[i]; E.append((p,p+le[i])); p+=le[i]
    return E
tp=2*np.pi
fam=[('pair .3, N=2, D=2pi',lst([-.3*tp,.3*tp],tp,2)),('pair .45, N=3, D=2pi',lst([-.45*tp,.45*tp],tp,3)),('pair .1, N=3, D=2pi',lst([-.1*tp,.1*tp],tp,3)),('K=3 points, N=2, D=5',lst([-2.2,0,2.2],5,2)),
     ('pair .4 D=2pi N=2 + progr. D=4 N=3',lst([-.4*tp,.4*tp],tp,2)+lst([0],4,3)),('pair .48, N=4, D=2pi',lst([-.48*tp,.48*tp],tp,4))]
for name,L in fam:
    n=len(L); 
    for d in (.35,.6,.85):
        bi=max(solve(L,[(s,s+d)],.5) for s in np.linspace(-.5,.5-d,12)); w=0; sup=0
        for t in range(60):
            E=rnd(d); w=max(w,solve(L,E,.5))
            if t<12: sup=max(sup,max(solve(L,E,x0) for x0 in np.linspace(-.5,.5,21)))
        print('%-36s n=%d |E|=%.2f  end point: union/best interval = %.4f;  sup over I / c_n = %.4f'%(name,n,d,w/bi,sup/cn(n,1/d)))
# control with a longer period interval: one progression, D|I| = 2.8 pi, two intervals at the distance of one period
D=2.8*np.pi; L=lst([0],D,5); e=.12; per=tp/D
E=[(.5-per-e/2-.0,.5-per-.0),(.5-e/2,.5)]
x=[solve(L,E,y) for y in np.linspace(-.5,.5-per-e/2,40)]; J=[(.5-e,.5)]; z=[solve(L,J,y) for y in np.linspace(-.5,.5-e,40)]
print('control D|I| = 2.8 pi: two intervals / one interval of the same measure at the right end = %.3f'%(max(x)/max(z)))
