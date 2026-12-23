# Curated by Paata Ivanisvili
"""Exact verification (rational arithmetic only) that (s,60) is positive for s = 17, 19, 21, 31, 33, 35, 37.
cert_s.json: H=(s+1)/2, L = sum_{k<=K} (D/(PQ))^k sum beta_k(u,v) e(u,v), e(u,v)=(P^{u-H}Q^{v-H}-P^{v-H}Q^{u-H})R^{1-u-v}, integers u>v>=0, u+v<=H+k.
Checked: (1) sum_u beta_k(u,0)=0 for every k; (2) vertex sum of B=VL equals 2(s-1)p_s as Laurent polynomials;
(3) the polynomial P(X,e) of the report is positive for X=X_l=(l-1)(l+d-1)/4, all integers l>=0 and all real e>=0:
    l>=l0: P(X_{l0}+X',e) has only coefficients >=0 and a positive constant term;  l<l0: positive Bernstein coefficients on finitely many intervals and positive Taylor coefficients on the last half-line."""
import json, os, sys, time
from fractions import Fraction as Fr
from math import comb
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx, Ordering
HERE=os.path.dirname(os.path.abspath(__file__)); q_=lambda x: fmpq(x.numerator,x.denominator); d=60
MC=fmpq_mpoly_ctx.get(('X','e'),Ordering.lex); GX,GE=MC.gens(); ONE=MC.constant(1); ZERO=MC.constant(0)
def expand(k,u,v):              # (D/PQ)^k e(u,v) = sum of w e(u',v'), u'>v'
    E={(u,v):1}
    for _ in range(k):
        N={}
        for (a,b),x in E.items():
            for (i,j),y in (((1,-1),1),((-1,1),1),((-1,-1),1),((0,0),-2),((-1,0),-2),((0,-1),-2)):
                p,q,s=a+i,b+j,1
                if p==q: continue
                if p<q: p,q,s=q,p,-1
                N[(p,q)]=N.get((p,q),0)+s*x*y
        E={t:x for t,x in N.items() if x}
    return E
def vertex_sum(H,mono):
    B={}
    for (u,v),be in mono.items():
        c=1-u-v
        for a,b,sg in ((u-H,v-H,1),(v-H,u-H,-1)):        # V(P^aQ^bR^c)=(a-b)P^aQ^bR^c+c(P-Q)P^aQ^bR^{c-1}
            for key,x in (((a,b,c),sg*(a-b)),((a+1,b,c-1),sg*c),((a,b+1,c-1),-sg*c)): B[key]=B.get(key,0)+be*x
    assert all(B.get((b,a,c),0)==x for (a,b,c),x in B.items())
    S={}
    for (a,b,c),x in B.items():
        for key in ((a,b,c),(a,c,b),(c,a,b)): S[key]=S.get(key,0)+x
    return {k:v for k,v in S.items() if v}
def ps(H):
    s=2*H-1; S={}
    for t in range(3):
        for key,x in (((1-H,-H,0),s-1),((-H,1-H,0),s-1),((-H,-H,1),1-s)): key=key[t:]+key[:t]; S[key]=S.get(key,0)+Fr(x)
    return S
def Ppoly(H,K,mono):            # sum beta' r(u+v) prod_{-K<=j<v}|a_j|^2 Im(prod_{v<=j<u}a_j)/eta, a_j=X+e+j(d/2-j)+i eta(d/2-2j)
    hd=d//2; top=max(u+v for u,v in mono); assert top<hd+1
    r={top:Fr(1)}
    for n in range(top-1,1,-1): r[n]=r[n+1]*(hd-n)*(n-1)
    a={j:(GX+GE+j*(hd-j),MC.constant(hd-2*j)) for j in range(-K,max(u for u,v in mono))}
    pre=ONE; tot=ZERO
    for v in range(-K,max(v for u,v in mono)+1):
        us={u:c for (u,vv),c in mono.items() if vv==v and u+v>=2}
        if us:
            re,im=ONE,ZERO
            for u in range(v+1,max(us)+1):
                x,y=a[u-1]; re,im=re*x-GE*im*y,re*y+im*x
                if u in us: tot+=pre*im*q_(us[u]*r[u+v])
        x,y=a[v] if v in a else (ONE,ZERO); pre=pre*(x*x+GE*y*y)
    return tot
def bern_positive(p,a,b):       # all Bernstein coefficients of p on [a,b] positive?
    n=p.degree(); sh=p(fmpq_poly([a,b-a])); c=[sh[i] for i in range(n+1)]
    return all(sum((c[j]*fmpq(comb(i,j),comb(n,j)) for j in range(i+1)),fmpq(0))>0 for i in range(n+1))
def positive_halfline(p):       # p>0 on [0,oo)
    E=fmpq(1)
    while True:
        sh=p(fmpq_poly([E,1])); 
        if sh[0]>0 and all(sh[i]>=0 for i in range(sh.degree()+1)): break
        E*=2
        if E>10**12: return None
    st=[(fmpq(0),E)]; cnt=1
    while st:
        a,b=st.pop(); cnt+=1
        if bern_positive(p,a,b): continue
        if p(a)<=0 or p(b)<=0 or b-a<fmpq(1,10**9): return None
        m=(a+b)/2; st+=[(a,m),(m,b)]
    return cnt
def check(s):
    t0=time.time(); D=json.load(open(os.path.join(HERE,f'cert_{s}.json'))); assert D['s']==s and D['d']==d; H=(s+1)//2; K=D['K']; beta={(k,u,v):Fr(b) for k,u,v,b in D['beta']}
    assert all(0<=k<=K and u>v>=0 and u+v<=H+k for k,u,v in beta)
    for k in range(K+1): assert sum(b for (kk,u,v),b in beta.items() if kk==k and v==0)==0
    mono={}
    for (k,u,v),b in beta.items():
        for t,w in expand(k,u,v).items(): mono[t]=mono.get(t,0)+w*b
    mono={t:x for t,x in mono.items() if x}; assert vertex_sum(H,mono)==ps(H)
    P=Ppoly(H,K,mono); XL=lambda l: Fr((l-1)*(l+d-1),4)
    l0=None
    for l in range(2,400):
        Q=P.compose(GX+q_(XL(l)),GE,ctx=MC); dc={tuple(m):c for m,c in Q.terms()}
        if all(c>=0 for c in dc.values()) and dc.get((0,0),0)>0: l0=l; break
    assert l0 is not None; tot=0
    for l in range(l0):
        U=P.compose(MC.constant(q_(XL(l))),GE,ctx=MC); co=[fmpq(0)]*(max(m[1] for m,c in U.terms())+1)
        for m,c in U.terms(): assert m[0]==0; co[m[1]]=c
        n=positive_halfline(fmpq_poly(co)); assert n is not None,(s,l); tot+=n
    print(f's={s} (H={H}, K={K}, {len(beta)} coefficients, {len(mono)} monomials): vertex sum = {2*(s-1)} p_{s}; P has degree {P.total_degree()} and {len(P.terms() if isinstance(P.terms(),list) else list(P.terms()))} terms; P>0 for all l>={l0} (coefficients) and for l=0,...,{l0-1} ({tot} intervals). ({s},60) IS POSITIVE. time {time.time()-t0:.0f}s',flush=True)
if __name__=='__main__':
    for s in (17,19,21,31,33,35,37): check(s)
    print('ALL CHECKS PASSED')
