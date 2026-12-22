# Hostile audit A: own exact verification of Propositions 4.1 and 5.1.
# Written from the text (formulas (2.1), (2.2), (2.7), (2.10)); the only input from the constructor are the numbers beta(u,v) and the pairs (s,d).
# Positivity is proved by other methods than in the report: Sturm sequences for every single l (or n), and exact Bernstein expansions with subdivision in two variables.
import json, sys, time
from math import comb
from fractions import Fraction as Fr
import flint
from flint import fmpq, fmpz, fmpq_poly, fmpq_mpoly_ctx, Ordering
HERE=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../code_A/'
def q(x):
    f=Fr(x); return fmpq(f.numerator,f.denominator)

# ---------- Laurent polynomials in P,Q,R : dict (a,b,c)->fmpq
def add(D,k,v):
    w=D.get(k,fmpq(0))+v
    if w==0: D.pop(k,None)
    else: D[k]=w
def make_L(beta,H):
    L={}
    for (u,v),b in beta.items():
        add(L,(u-H,v-H,1-u-v),b); add(L,(v-H,u-H,1-u-v),-b)
    return L
def V(L):                                   # V = P d_P - Q d_Q + (P-Q) d_R
    B={}
    for (a,b,c),k in L.items():
        add(B,(a,b,c),k*(a-b)); add(B,(a+1,b,c-1),k*c); add(B,(a,b+1,c-1),-k*c)
    return B
def vertex_sum(B):                          # B(P,Q,R)+B(P,R,Q)+B(Q,R,P)
    S={}
    for (a,b,c),k in B.items():
        add(S,(a,b,c),k); add(S,(a,c,b),k); add(S,(c,a,b),k)
    return S
def p_s(H):                                 # 1/2[(P+Q-R)(PQ)^-H+(P+R-Q)(PR)^-H+(Q+R-P)(QR)^-H]
    S={}; h=fmpq(1,2)
    for k,v in (((1-H,-H,0),h),((-H,1-H,0),h),((-H,-H,1),-h),((1-H,0,-H),h),((-H,0,1-H),h),((-H,1,-H),-h),((0,1-H,-H),h),((0,-H,1-H),h),((1,-H,-H),-h)): add(S,k,v)
    return S
def check_K1(beta,H):
    L=make_L(beta,H); B=V(L)
    assert all(B.get((b,a,c))==k for (a,b,c),k in B.items())          # symmetric in P,Q
    assert all(a+b+c==-(2*H-1) for (a,b,c) in B)
    S=vertex_sum(B); T=p_s(H); k0=next(iter(T)); c=S.get(k0,fmpq(0))/T[k0]
    assert set(S)==set(T) and all(S[k]==c*T[k] for k in T), 'vertex sum'
    return c

# ---------- (K2): own linear algebra for the polynomials W_k
def check_K2(beta,H,K):
    """N=(PQ)^(H+K) R^(H-1+K) L/(P-Q) must equal sum_k D^k (PQR)^(K-k) W_k, W_k symmetric in P,Q, homogeneous of degree H-1+k, W_k(1,0,1)=0. Returns True if such W_k exist."""
    ctx=fmpq_mpoly_ctx.get(('P','Q','R'),Ordering.lex); P,Q,R=ctx.gens(); L=make_L(beta,H)
    num=ctx.from_dict({(a+H+K,b+H+K,c+H-1+K):k for (a,b,c),k in L.items()})
    N,rem=divmod(num,P-Q); assert rem==0
    Dd=P**2+Q**2+R**2-2*P*Q-2*Q*R-2*R*P
    basis=[]
    for k in range(K+1):
        deg=H-1+k
        for c in range(deg+1):
            m=deg-c
            for a in range(m//2,m+1):
                b=m-a
                if a<b: continue
                mon=P**a*Q**b*R**c+(P**b*Q**a*R**c if a!=b else 0)
                val=(1 if b==0 else 0)+(1 if (a==0 and a!=b) else 0)   # value at (1,0,1)
                if a==b==0: val=1
                basis.append((k,mon,val))
    cols=[(Dd**k*(P*Q*R)**(K-k)*mon) for k,mon,val in basis]
    mons=set(N.to_dict())
    for c in cols: mons|=set(c.to_dict())
    mons=sorted(mons); idx={m:i for i,m in enumerate(mons)}
    M=flint.fmpq_mat(len(mons)+K+1,len(cols)+1)
    for j,c in enumerate(cols):
        for m,v in c.to_dict().items(): M[idx[m],j]=v
        M[len(mons)+basis[j][0],j]=fmpq(basis[j][2])
    for m,v in N.to_dict().items(): M[idx[m],len(cols)]=v
    A=flint.fmpq_mat(M.nrows(),len(cols),[M[i,j] for i in range(M.nrows()) for j in range(len(cols))])
    return A.rank()==M.rank()

# ---------- the polynomials Pi(x,e) of (2.7) and P(X,e) of (2.10): pairs (re, im/eta), eta^2=e
ctx2=fmpq_mpoly_ctx.get(('x','e'),Ordering.lex); X_,E_=ctx2.gens(); ONE=ctx2.from_dict({(0,0):fmpq(1)}); ZERO=ctx2.from_dict({})
def mul(z,w): return (z[0]*w[0]-E_*z[1]*w[1], z[0]*w[1]+z[1]*w[0])
def poly_from_factors(beta,fac,lo,coef):
    """sum beta(u,v) coef(u+v) prod_{lo<=j<v}|f_j|^2 * (1/eta) Im prod_{v<=j<u} f_j"""
    S=ZERO; us=sorted(set(u for u,v in beta)); 
    norm={}; acc=ONE; vmax=max(v for u,v in beta); umax=max(us)
    f={j:fac(j) for j in range(lo,umax+1)}
    for v in range(lo,vmax+1):
        norm[v]=acc; acc=acc*(f[v][0]**2+E_*f[v][1]**2)
    for v in sorted(set(v for u,v in beta)):
        z=(ONE,ZERO)
        for u in range(v,umax+1):
            if u>v: z=mul(z,f[u-1])
            b=beta.get((u,v))
            if b is not None and u+v>=2: S+=norm[v]*z[1]*(b*coef(u+v))
    return S
def Pi_poly(beta,H,K):
    def coef(n):                            # Gamma(H-1)/Gamma(n-1)
        r=fmpq(1)
        for i in range(n,H): r*=(i-1)
        for i in range(H,n): r/=(i-1)
        return r
    return poly_from_factors(beta,lambda j:(X_+j,ONE),-K,coef)
def P_poly(beta,H,d):
    hd=fmpq(d,2)
    def coef(n):
        r=fmpq(1)
        for i in range(n,H): r*=(hd-i)*(i-1)
        return r
    return poly_from_factors(beta,lambda j:(X_+E_+j*(hd-j),ONE*(hd-2*j)),0,coef)
def at_x(pol,x):                            # univariate polynomial in e
    c={}
    for (i,j),v in pol.to_dict().items(): c[j]=c.get(j,fmpq(0))+v*x**i
    n=max(c) if c else 0
    return fmpq_poly([c.get(k,fmpq(0)) for k in range(n+1)])

# ---------- Sturm: number of distinct zeros of p in [0,infinity)
def sturm_count_nonneg(p):
    assert p(fmpq(0))!=0
    seq=[p,p.derivative()]
    while seq[-1].degree()>0:
        r=-(seq[-2]%seq[-1])
        if r==0: break
        seq.append(r)
    if seq[-1]==0: seq.pop()
    def ch(vals):
        s=[1 if v>0 else -1 for v in vals if v!=0]; return sum(a!=b for a,b in zip(s,s[1:]))
    return ch([f(fmpq(0)) for f in seq])-ch([f[f.degree()] for f in seq])
def positive_on_halfline(p):
    if p.degree()==0: return p[0]>0
    return p[0]>0 and p[p.degree()]>0 and sturm_count_nonneg(p)==0

# ---------- Bernstein on a simplex with subdivision (X=r1*l1/l0, e=r2*l2/l0), exact integers
def to_int(cs):
    den=fmpz(1)
    for c in cs.values(): den=den.lcm(c.q)
    return {k:int((c*den).p) for k,c in cs.items()}
def split(b,m,axis):
    """b[(i,j,k)], i+j+k=m, weights of vertices A,B,C; bisect the edge of the two axes given; returns the nets of both halves (scaled by 2^m)"""
    (a1,a2)=axis; a3=3-a1-a2; L={};Rr={}
    for k in range(m+1):
        n=m-k; row=[]
        for t in range(n+1):
            key=[0,0,0]; key[a1]=n-t; key[a2]=t; key[a3]=k; row.append(b[tuple(key)])
        left=[];right=[]; cur=row
        for r in range(n+1):
            left.append(cur[0]<<(n-r)); right.append(cur[-1]<<(n-r)); cur=[cur[i]+cur[i+1] for i in range(len(cur)-1)]
        # cur after r steps carries 2^r ; left[r]=cur_r[0]/2^r * 2^n
        for t in range(n+1):
            key=[0,0,0]; key[a1]=n-t; key[a2]=t; key[a3]=k; L[tuple(key)]=left[t]<<k
            Rr[tuple(key)]=right[n-t]<<k
    return L,Rr
def positive_simplex(pol,x0,r1,r2,maxdepth=60):
    """proves pol(x0+X,e)>0 for all X>=0,e>=0 (and positivity of the leading form)"""
    p=pol.compose(X_+x0,E_); dct=p.to_dict(); m=max(i+j for i,j in dct)
    from math import factorial as F
    b={}
    for i in range(m+1):
        for j in range(m+1-i):
            c=dct.get((i,j),fmpq(0)); b[(m-i-j,i,j)]=c*r1**i*r2**j/fmpq(F(m),F(i)*F(j)*F(m-i-j))
    b=to_int(b); st=[(b,0)]; n=0; deep=0
    axes=((0,1),(1,2),(0,2))
    while st:
        b,dep=st.pop(); n+=1; deep=max(deep,dep)
        if min(b[(m,0,0)],b[(0,m,0)],b[(0,0,m)])<=0: return False,n,deep,m
        if min(b.values())>=0: continue
        if dep>=maxdepth: return False,n,deep,m
        L,R=split(b,m,axes[dep%3]); st+= [(L,dep+1),(R,dep+1)]
    return True,n,deep,m
def positive_tensor(pol,x0,maxdepth=40):
    """for Pi of order 13: e=(x0+X)^2 w ; proves positivity for X>=0,w>=0 with Bernstein coefficients on [0,inf]^2"""
    p=pol.compose(X_+x0,(X_+x0)**2*E_); dct=p.to_dict(); m1=max(i for i,j in dct); m2=max(j for i,j in dct)
    B=[[dct.get((i,j),fmpq(0))/fmpq(comb(m1,i)*comb(m2,j)) for j in range(m2+1)] for i in range(m1+1)]
    den=fmpz(1)
    for row in B:
        for c in row: den=den.lcm(c.q)
    B=[[int((c*den).p) for c in row] for row in B]
    def halves(row):
        n=len(row)-1; l=[];r=[];cur=row
        for k in range(n+1):
            l.append(cur[0]<<(n-k)); r.append(cur[-1]<<(n-k)); cur=[cur[i]+cur[i+1] for i in range(len(cur)-1)]
        return l,r[::-1]
    st=[(B,0)]; n=0;deep=0
    while st:
        B,dep=st.pop(); n+=1; deep=max(deep,dep)
        if min(B[0][0],B[0][-1],B[-1][0],B[-1][-1])<=0: return False,n,deep,(m1,m2)
        if min(min(r) for r in B)>=0: continue
        if dep>=maxdepth: return False,n,deep,(m1,m2)
        if dep%2:
            h=[halves(r) for r in B]; st+=[([a for a,b in h],dep+1),([b for a,b in h],dep+1)]
        else:
            cols=list(zip(*B)); h=[halves(list(c)) for c in cols]
            st+=[([list(r) for r in zip(*[a for a,b in h])],dep+1),([list(r) for r in zip(*[b for a,b in h])],dep+1)]
    return True,n,deep,(m1,m2)

# ---------- all real x beyond the last critical point: the number of zeros of p(x,.) in [0,inf) is constant where lc_e, p(x,0), disc_e do not vanish
def largest_root_bound(f):
    """an integer N>=0 such that the univariate polynomial f has no zero in [N,infinity): certified isolation of all complex zeros in ball arithmetic"""
    if f.degree()==0: return 0
    den=fmpz(1)
    for c in f.coeffs(): den=den.lcm(c.q)
    g=flint.fmpz_poly([(c*den).p for c in f.coeffs()]); N=0
    rts=g.complex_roots(); assert sum(m for r,m in rts)==g.degree()
    for r,m in rts:
        z=flint.acb(r)
        if z.imag.contains(0): N=max(N,int(float(z.real.mid())+float(z.real.rad()))+2) if float(z.real.mid())>-1 else N
    return N
def uni_x(pol): 
    c={i:v for (i,j),v in pol.to_dict().items()}; assert all(j==0 for (i,j) in pol.to_dict()); return fmpq_poly([c.get(k,fmpq(0)) for k in range(max(c)+1)])
def positive_all_n(Pi):
    dct=Pi.to_dict(); de=max(j for i,j in dct)
    lc=ctx2.from_dict({(i,0):v for (i,j),v in dct.items() if j==de}); c0=ctx2.from_dict({(i,0):v for (i,j),v in dct.items() if j==0})
    parts={'lc_e':uni_x(lc),'Pi(x,0)':uni_x(c0)}
    if de>1: parts['disc_e']=uni_x(Pi.discriminant('e'))
    N={k:largest_root_bound(f) for k,f in parts.items()}; X0=max(N.values())
    n1=2*X0+1                                    # x_n=X0
    single=all(positive_on_halfline(at_x(Pi,fmpq(n-1,2))) for n in range(0,n1+1))
    return single,N,n1

if __name__=='__main__':
    t0=time.time(); ok=True
    A=json.load(open(HERE+'forms_alldim.json'))
    print('--- forms for all dimensions (Proposition 4.1); only beta is read')
    for key in A:
        H=(int(key)+1)//2; K=A[key]['K']; beta={tuple(map(int,k.split(','))):q(v) for k,v in A[key]['beta'].items()}
        assert all(u>v>=-K for u,v in beta)
        c=check_K1(beta,H); k2=check_K2(beta,H,K); Pi=Pi_poly(beta,H,K)
        sing=[positive_on_halfline(at_x(Pi,fmpq(n-1,2))) for n in range(0,60)]
        a1,N,n1=positive_all_n(Pi)               # method 1: critical points in x
        r=positive_tensor(Pi,fmpq(1,2)) if K==0 else None   # method 2 (K=0): Bernstein in (x,w), e=x^2 w
        good=(c==2*(int(key)-1)) and k2 and all(sing) and a1 and (r is None or r[0]); ok&=good
        print(f's={key:>2}: vertex sum = {c} p_s; (K2) with K={K}: {k2}; deg Pi = ({max(i for i,j in Pi.to_dict())},{max(j for i,j in Pi.to_dict())}); no zero of lc_e, Pi(x,0), disc_e for x >= {N}; Pi(x_n,e)>0 on e>=0 for n=0..{max(59,n1)} one by one: {all(sing) and a1} => for all n'+('' if r is None else f'; second proof for real x>=1/2 (Bernstein, {r[1]} boxes): {r[0]}'),flush=True)
    C=json.load(open(HERE+'certificates_fd.json'))
    print('--- fixed dimension (Proposition 5.1)')
    for rec in C:
        s=int(rec['s']);d=int(rec['d']);H=(s+1)//2; beta={tuple(map(int,k.split(','))) if isinstance(k,str) else tuple(k):q(v) for k,v in (rec['beta'].items() if isinstance(rec['beta'],dict) else [((b[0],b[1]),b[2]) for b in rec['beta']])}
        assert all(u>v>=0 and u+v<=H for u,v in beta) and sum((b for (u,v),b in beta.items() if v==0),fmpq(0))==0 and H<fmpq(d,2)+1
        c=check_K1(beta,H); P=P_poly(beta,H,d); l0=8
        Xl=lambda l: fmpq((l-1)*(l+d-1),4)
        sing=[positive_on_halfline(at_x(P,Xl(l))) for l in range(0,l0+12)]
        sc=fmpq(d*d,8); r=positive_simplex(P,Xl(l0),sc,sc)
        good=(c==2*(s-1)) and all(sing) and r[0]; ok&=good
        print(f's={s}, d={d}: vertex sum = {c} p_s; Sum_u beta(u,0)=0; P(X_l,e)>0 on e>=0 for l=0..{l0+11} one by one: {all(sing)}; for all X>=X_{l0}, e>=0: {r[0]} (triangles {r[1]}, depth {r[2]}, degree {r[3]})  [{time.time()-t0:.0f}s]',flush=True)
    print('ALL VERIFIED' if ok else 'FAILURE')
