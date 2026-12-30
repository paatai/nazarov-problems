# Curated by Paata Ivanisvili
# checks for Theorem 16: (a) second quadrature for sigma; (b) reduction to the canonical shape and monotonicity in the gaps on random three-interval sets; (c) eigenvalues
import numpy as np, mpmath as mp
from combn import comb_n
from thm16b import sigma, canon
from ss_scale import E
rng=np.random.default_rng(3)
print('(a) sigma(canon): tanh-sinh / Chebyshev')
for g,d in ((.0002,.0112),(.0002,.0033),(.002,.0123),(.002,.0036),(.01,.0167),(.01,.01)):
    L=1.00062; S=canon('.2498',mp.mpf(str(g))/mp.mpf('1.00062'),mp.mpf(str(d))/mp.mpf('1.00062')); print('   ',g,d,mp.nstr(sigma(S),9),'%.7f'%(1-2*comb_n([(float(a),float(b)) for a,b in S],20000)),flush=True)
bad=0;mn=9
for t in range(400):
    while True:
        l=rng.dirichlet([1,1,1]); 
        if l.min()>=.25: break
    a,b=np.exp(rng.uniform(np.log(1e-3),np.log(.3),2)); S=[(0,l[0]),(l[0]+a,l[0]+a+l[1]),(l[0]+a+l[1]+b,1+a+b)]; s=1-2*comb_n(S,3000)
    a2,b2=a*rng.uniform(.3,1),b*rng.uniform(.3,1); C=[(0,.25),(.25+a2,.75+a2),(.75+a2+b2,1+a2+b2)]; s2=1-2*comb_n(C,3000); mn=min(mn,s-s2); bad+=(s<s2-1e-4)
print('(b) 400 random shapes: violations of sigma(S)>=sigma(canon, smaller gaps):',bad,' smallest difference %.5f'%mn,flush=True)
res=[]
for t in range(40):
    q=int(rng.integers(3,5)); l=np.ones(4)/4 if q==4 else None
    if q==3:
        while True:
            l=rng.dirichlet([1,1,1])
            if l.min()>=.25: break
    g=np.exp(rng.uniform(np.log(5e-4),np.log(.15),q)); x=0.;S=[]
    for i in range(q): S.append((x,x+l[i])); x+=l[i]+g[i]
    W=rng.uniform(7,10); n=int(rng.integers(1,4)); w=rng.dirichlet(np.ones(n)*.7)*W; g=np.exp(rng.uniform(np.log(.01),np.log(1.),n)); x=0.;Sg=[]
    for i in range(n): Sg.append((x,x+w[i])); x+=w[i]+g[i]
    e=E(S,Sg,14); res.append((e/np.pi/W,q,n,round(W,2)))
res.sort(reverse=True); print('(c) 40 random pairs, largest E/(pi|S||Sigma|):',[(round(r[0],3),)+r[1:] for r in res[:6]])
