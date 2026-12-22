# Curated by Paata Ivanisvili
"""Numerical checks for the hostile audit of constructor_A.md (evidence only; no proof depends on them).
A. Relations (1)-(3) on finite levels, in exact rational arithmetic.
B. Semi-invariance of the outer measure g(lam) = Leb(outer approximation of C_a + lam C_b).
C. The survey claims of Section 5.1 for 1/a = 1+sqrt 2, 1/b = 5, 6, 7 (own program: merging from the smallest scale).
D. Data of the table in Section 5.2 (thickness products, Pisot property) and the rational model of 5.1.
E. The arithmetic condition in the last paragraph of the proof of Corollary 4."""
from fractions import Fraction as Fr
import numpy as np, itertools, math

print('Curated by Paata Ivanisvili')
def digits(r,n): return [(1-r)*sum(w*r**j for j,w in enumerate(W)) for W in itertools.product((0,1),repeat=n)]
# A: left end points; C_a at level n, C_b at level m
ok=True
for a,b,lam in((Fr(1,3),Fr(1,4),Fr(7,5)),(Fr(2,7),Fr(3,8),Fr(-5,3)),(Fr(5,12),Fr(1,5),Fr(9,2))):
    n,m=5,4
    L=lambda la,n,m: sorted(x+la*y for x in digits(a,n) for y in digits(b,m))
    D=L(lam,n,m)
    r1=sorted([z for z in L(b*lam,n,m-1)]+[z+lam*(1-b) for z in L(b*lam,n,m-1)])
    r2=sorted([a*z for z in L(lam/a,n-1,m)]+[a*z+1-a for z in L(lam/a,n-1,m)])
    # (3): C_b = 1 - C_b holds for the level sets of intervals; for left end points: reflect y -> 1 - b^m - y
    r3=sorted(z-lam*(1-b**m) for z in D)
    ok&=(D==r1)and(D==r2)and(L(-lam,n,m)==r3)
print('A. relations (1), (2), (3) on finite levels (exact):',ok)

def outer(a,b,lam,N,M):
    """union of the 2^(N+M) intervals [x,x+a^N]+lam[y,y+b^M], lam>0, built from the inside with merging"""
    ops=[];pa,pb=1.,lam;n=m=0
    while n<N or m<M:
        if n<N and(m>=M or pa>=pb): ops.append('a');n+=1;pa*=a
        else: ops.append('b');m+=1;pb*=b
    s=np.zeros(1);e=np.array([pa+pb])
    na,nb=N,M
    for op in reversed(ops):
        if op=='a': na-=1;sh=(1-a)*a**na
        else: nb-=1;sh=lam*(1-b)*b**nb
        s=np.concatenate([s,s+sh]);e=np.concatenate([e,e+sh]);o=np.argsort(s,kind='stable');s,e=s[o],e[o]
        E=np.maximum.accumulate(e);br=np.nonzero(s[1:]>E[:-1])[0]
        s,e=np.concatenate([[s[0]],s[br+1]]),np.concatenate([E[br],[E[-1]]])
    return s,e
g=lambda a,b,l,N,M:(lambda se:(se[1]-se[0]).sum())(outer(a,b,l,N,M))
rng=np.random.default_rng(3);bad=0
for _ in range(60):
    a,b=rng.uniform(.15,.48,2);l=math.exp(rng.uniform(-1.5,1.5));N,M=7,7
    x=g(a,b,l,N,M);tol=1e-9
    bad+=g(a,b,b*l,N,M-1)>x+tol or x>2*g(a,b,b*l,N,M-1)+tol or a*g(a,b,l/a,N-1,M)>x+tol or x>2*a*g(a,b,l/a,N-1,M)+tol
print('B. g(b lam) <= g(lam) <= 2 g(b lam) and a g(lam/a) <= g(lam) <= 2 a g(lam/a): violations',bad,'of 60')

a=math.sqrt(2)-1
for q,lams in((5,(3.42885,1.,5.)),(6,(2.11,)),(7,(1.63,))):
    for l in lams:
        r=[]
        for N,M in((11,6),(15,8),(19,11),(25,14)):
            s,e=outer(a,1/q,l,N,M);r.append(f'({N},{M}): {(e-s).max():.4f} [{len(s)} comp., measure {(e-s).sum():.4f}]')
        print(f'C. q={q} lam={l}: longest component '+'; '.join(r))
# the merging routine against direct enumeration of all 2^(N+M) intervals
def left(r,k):
    p=np.zeros(1)
    for j in range(k): p=np.concatenate([p,p+(1-r)*r**j])
    return p
for q,l,N,M in((5,3.42885,14,7),(7,1.63,14,7),(6,1.8514,15,8)):
    L=(left(a,N)[:,None]+l*left(1/q,M)[None,:]).ravel();L.sort();R=L+a**N+l*q**-M
    br=np.nonzero(L[1:]>R[:-1])[0];st=np.concatenate([[L[0]],L[br+1]]);en=np.concatenate([R[br],[R[-1]]])
    s,e=outer(a,1/q,l,N,M)
    print(f'C. direct enumeration, q={q} lam={l} ({N},{M}): components {len(st)} / {len(s)}, longest {(en-st).max():.6f} / {(e-s).max():.6f}, measure {(en-st).sum():.6f} / {(e-s).sum():.6f}')
# the grids of the constructor (65 scalings for q=5, 49 for q=6,7) and a second grid for q=6,7
for q,K,N,M in((5,65,15,8),(6,49,15,8),(7,49,16,8),(6,65,15,8),(6,65,16,8),(7,65,16,8)):
    v=[]
    for l in np.exp(np.linspace(0,math.log(q),K)):
        s,e=outer(a,1/q,l,N,M);v.append(((e-s).max(),l,len(s)))
    w=min(v);print(f'C. q={q}: smallest longest component over {K} scalings in [1,{q}], level ({N},{M}): {w[0]:.4f} at lam = {w[1]:.5f} ({w[2]} components)')
# D: data of the table in Section 5.2: thickness products and Pisot property
def pis(p):
    r=np.roots(p); r=r[np.argsort(-abs(r))]; return r[0].real, abs(r[1:]).max() if len(r)>1 else 0
P={'1+sqrt2':[1,-2,-1],'x^3-4x^2-x-4':[1,-4,-1,-4],'(3+sqrt5)/2':[1,-3,1],'x^3-3x^2-2x-1':[1,-3,-2,-1],'x^3-3x^2+x-1':[1,-3,1,-1],'(3+sqrt13)/2':[1,-3,-1]}
for u,v in(('1+sqrt2','x^3-4x^2-x-4'),('(3+sqrt5)/2','x^3-3x^2-2x-1'),('x^3-3x^2+x-1','(3+sqrt13)/2')):
    (x,mx),(y,my)=pis(P[u]),pis(P[v]); print(f'D. {u} = {x:.5f} (other roots <= {mx:.3f}), {v}: {y:.5f} (<= {my:.3f}); product of thicknesses {1/((x-2)*(y-2)):.4f}; log ratio {math.log(y)/math.log(x):.6f}')
for x,y,n in((1/.2826,1/.3755,'control, no Pisot numbers'),(1/.40,None,'a=0.40'),(1/.42,None,'a=0.42'),(1/.35,None,'a=0.35')):
    y=y or 2+1.006378/(x-2)
    print(f'D. ({x:.5f}, {y:.5f}) [{n}]: product of thicknesses {1/((x-2)*(y-2)):.4f}; log ratio {math.log(y)/math.log(x):.5f}')
print('D. rational model for (1+sqrt2,5): b~/b - 1 = %.2e'%(5*(math.sqrt(2)-1)**(42/23)-1))
# E: Corollary 4, last paragraph: 1/(p-1)+1/(q-1) < 1 iff (p-2)(q-2) > 1, and it holds for all p != q, p,q >= 3
print('E. equivalence for 3 <= p,q <= 60:',all((Fr(1,p-1)+Fr(1,q-1)<1)==((p-2)*(q-2)>1) for p in range(3,61) for q in range(3,61)),
      '| holds for all p != q:',all((p-2)*(q-2)>1 for p in range(3,61) for q in range(3,61) if p!=q))
