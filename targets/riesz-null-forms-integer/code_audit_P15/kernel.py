# Curated by Paata Ivanisvili
# Own exact arithmetic for kernels B = V L that are finite sums of monomials P^a Q^b R^c (a,b,c in (1/2)Z), a+b+c=-s.
# Exponents are stored doubled. Nothing here uses formula (3.1)/(4.1) of the text.
#  Multiplier of a monomial: on P=e^t, Q=e^-t, R=2cosh t-C the coefficient of C^n of R^c is ((-c)_n/n!)(2cosh t)^{c-n}, and
#  int e^{(a-b)t}(2cosh t)^{-nu}e^{-i tau t}dt = Gamma((nu+a-b)/2-i eta)Gamma((nu-a+b)/2+i eta)/(2 Gamma(nu)), nu=n-c, eta=tau/2. Hence
#  (*)  n! m_n(tau) = (1/2) sum coef(a,b,c) Gamma((n+s)/2+a-i eta) Gamma((n+s)/2+b+i eta)/Gamma(-c).
import json
from fractions import Fraction as Fr
from collections import defaultdict
def load(path):
    out=[]
    for k,u,v,b in json.load(open(path)): out.append((k,int(2*Fr(u)),int(2*Fr(v)),Fr(b)))
    return out
def mul(f,g):
    h=defaultdict(Fr)
    for (a,b,c),x in f.items():
        for (p,q,r),y in g.items(): h[a+p,b+q,c+r]+=x*y
    return {m:x for m,x in h.items() if x}
def add(*fs):
    h=defaultdict(Fr)
    for f in fs:
        for m,x in f.items(): h[m]+=x
    return {m:x for m,x in h.items() if x}
def scal(t,f): return {m:t*x for m,x in f.items()}
P,Q,R=[{m:Fr(1)} for m in ((2,0,0),(0,2,0),(0,0,2))]
Dd=add(mul(P,P),mul(Q,Q),mul(R,R),scal(-2,mul(P,Q)),scal(-2,mul(Q,R)),scal(-2,mul(R,P)))   # D=C^2-4PQ
def V(f):                                        # P d_P - Q d_Q + (P-Q) d_R
    h=defaultdict(Fr)
    for (a,b,c),x in f.items():
        h[a,b,c]+=Fr(a-b,2)*x
        if c: h[a+2,b,c-2]+=Fr(c,2)*x; h[a,b+2,c-2]-=Fr(c,2)*x
    return {m:x for m,x in h.items() if x}
def L_of(beta,twoH):                             # (2.1): sum_k (D/(PQ))^k sum beta_k(u,v) e(u,v)
    tot={}; K=max(k for k,*_ in beta); pw={(0,0,0):Fr(1)}
    for k in range(K+1):
        e=defaultdict(Fr)
        for kk,u,v,b in beta:
            if kk==k: r=2-u-v; e[u-twoH,v-twoH,r]+=b; e[v-twoH,u-twoH,r]-=b
        tot=add(tot,mul(pw,{m:x for m,x in e.items() if x})); pw=mul(pw,mul(Dd,{(-2,-2,0):Fr(1)}))
    return tot
def perm(f,which):                               # B(P,R,Q) and B(Q,R,P)
    if which==1: return {(a,c,b):x for (a,b,c),x in f.items()}
    return {(c,a,b):x for (a,b,c),x in f.items()}
def p_s(twoH):
    h=twoH; Cc=lambda A,B,Z:add(A,B,scal(-1,Z))
    t=lambda X,ex:mul(X,{ex:Fr(1,2)})
    return add(t(Cc(P,Q,R),(-h,-h,0)),t(Cc(P,R,Q),(-h,0,-h)),t(Cc(Q,R,P),(0,-h,-h)))
def vertex_sum(B): return add(B,perm(B,1),perm(B,2))
if __name__=='__main__':
    beta=load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','code_P15','form15.json'))
    print('Curated by Paata Ivanisvili'); H2=16
    print('number of beta:',len(beta),' max|beta| = %.4g'%max(abs(float(b)) for *_,b in beta),' distinct pairs:',len({x[:3] for x in beta}))
    print('u>v>=0:',all(u>v>=0 for _,u,v,_ in beta),' u+v<=8+k:',all(u+v<=16+2*k for k,u,v,_ in beta),' max u:',max(u for _,u,_,_ in beta)/2,' k:',sorted({x[0] for x in beta}))
    print('lcm of denominators has the prime factors only 2,5,7?', all((lambda q:[q:=q//p for p in (2,5,7) for _ in range(200) if q%p==0] and True)(b.denominator) for *_,b in beta))
    for k in (0,1,2):
        E1=sum(b for kk,u,v,b in beta if kk==k and v==0); half=sum(b for kk,u,v,b in beta if kk==k and v==1); b0=sum(b for kk,u,v,b in beta if kk==k and (u,v)==(1,0))
        print('k=%d: (E1) sum beta(u,0) = %s ; (E2) beta(1/2,0)-sum beta(u,1/2) = %s'%(k,E1,b0-half))
    L=L_of(beta,H2); B=V(L); print('monomials of B:',len(B),' degree -15:',all(sum(m)==-30 for m in B),' symmetric in P,Q:',all(B.get((b,a,c),0)==x for (a,b,c),x in B.items()))
    print('smallest exponents of P and R in B:',min(m[0] for m in B)/2,min(m[2] for m in B)/2)
    print('(E0) B(P,Q,R)+B(P,R,Q)+B(Q,R,P)-28 p_15 =',add(vertex_sum(B),scal(-28,p_s(H2))) or 0)
