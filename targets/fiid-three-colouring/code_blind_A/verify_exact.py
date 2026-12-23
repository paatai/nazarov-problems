"""Exact checks (rational arithmetic only) for the report blind_reconstruction_A.md.

(1) g_{d,k}(x) = P(at most k-2 distinct colours among d-1 independent children), child uncoloured
    with probability x, otherwise uniform colour.  Computed as a polynomial with rational
    coefficients in two independent ways (sequential recursion; inclusion-exclusion).
(2) g - x g' for (d,k) = (4,3), (5,4), (6,4): the polynomials printed in the report, and the
    certificates of positivity on [0,1].
(3) The derivative formula  g' = (d-1)(2/k) P(|N_{d-2}| = k-2).
(4) The integer inequalities behind the consequences of Theorem 2.
(5) Consistency: for every pair (d,k), d <= 60, forbidden by Theorem 2, the hypothesis
    x g'(x) < g(x) on (0,1] fails at an explicit rational point.
(6) For information only: for d <= 15 the smallest k for which the hypothesis holds, decided with
    Sturm chains in rational arithmetic.
"""
from fractions import Fraction as Fr
from math import comb

def padd(a,b):
    n=max(len(a),len(b)); return [ (a[i] if i<len(a) else Fr(0))+(b[i] if i<len(b) else Fr(0)) for i in range(n)]
def pmul(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def pscal(c,a): return [c*x for x in a]
def ptrim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0: a.pop()
    return a
def pder(a): return [i*a[i] for i in range(1,len(a))] or [Fr(0)]
def pev(a,x):
    r=Fr(0)
    for c in reversed(a): r=r*x+c
    return r
X=[Fr(0),Fr(1)]; ONE=[Fr(1)]; Y=[Fr(1),Fr(-1)]     # x, 1, 1-x

def law_num_colours(m,k):
    """list p[r] of polynomials: P(|N_m| = r)"""
    p=[ONE]+[[Fr(0)]]*k
    for _ in range(m):
        q=[]
        for r in range(k+1):
            s=pmul(p[r],padd(X,pscal(Fr(r,k),Y)))
            if r>0: s=padd(s,pmul(p[r-1],pscal(Fr(k-r+1,k),Y)))
            q.append(s)
        p=q
    return [ptrim(a) for a in p]

def g_rec(d,k):
    p=law_num_colours(d-1,k); s=[Fr(0)]
    for r in range(k-1): s=padd(s,p[r])
    return ptrim(s)

def g_ie(d,k):
    """P(|N|<=k-2) = 1 - P(|N|=k-1) - P(|N|=k); P(|N|=r)=C(k,r) sum_i (-1)^(r-i) C(r,i)(x+(1-x)i/k)^(d-1)"""
    def h(i):
        b=padd(X,pscal(Fr(i,k),Y)); r=ONE
        for _ in range(d-1): r=pmul(r,b)
        return r
    s=ONE
    for r in (k-1,k):
        for i in range(r+1):
            s=padd(s,pscal(Fr(-comb(k,r)*comb(r,i)*(-1)**(r-i)),h(i)))
    return ptrim(s)

def crit(g):  # g - x g'
    return ptrim(padd(g,pscal(Fr(-1),pmul(X,pder(g)))))

if __name__=="__main__":
    for d in range(3,13):
        for k in range(3,8):
            g=g_rec(d,k); assert g==g_ie(d,k)
            assert pev(g,Fr(1))==1 and pev(g,Fr(0))>0
            rhs=pscal(Fr(2*(d-1),k),law_num_colours(d-2,k)[k-2])
            assert ptrim(pder(g))==ptrim(rhs)
    print("(1),(3) two computations of g and the derivative formula agree for 3<=d<=12, 3<=k<=7")

    assert pscal(Fr(9),g_rec(4,3))==[1,6,12,-10] and pscal(Fr(3),crit(g_rec(3,3)))==[1,0,2]
    def pw(b,n):
        r=ONE
        for _ in range(n): r=pmul(r,b)
        return r
    for d in range(3,13):
        n=d-1
        h=padd(padd(pscal(Fr(6),pw([Fr(1,2),Fr(1,2)],n)),pscal(Fr(-8),pw([Fr(1,4),Fr(3,4)],n))),pscal(Fr(3),pw(X,n)))
        assert ptrim(h)==g_rec(d,4)
        h=padd(pscal(Fr(3),pw([Fr(1,3),Fr(2,3)],n)),pscal(Fr(-2),pw(X,n)))
        assert ptrim(h)==g_rec(d,3)
    print("(2) closed formulas for g_{d,3} and g_{d,4} (3<=d<=12), 9 g_{4,3} = 1+6x+12x^2-10x^3, 3(g-xg') = 1+2x^2 for (3,3)   OK")
    c43=crit(g_rec(4,3)); assert pscal(Fr(9),c43)==[1,0,-12,20]
    # 1-12x^2+20x^3 = 9/25 + 20 (x-2/5)^2 (x+1/5)
    a=[Fr(-2,5),Fr(1)]; rhs=padd([Fr(9,25)],pscal(Fr(20),pmul(pmul(a,a),[Fr(1,5),Fr(1)])))
    assert ptrim(rhs)==[1,0,-12,20]
    print("    d=4,k=3: 9(g-xg') = 1-12x^2+20x^3 = 9/25+20(x-2/5)^2(x+1/5)   OK")

    c54=crit(g_rec(5,4)); assert pscal(Fr(32),c54)==[11,0,-18,120,-81]
    print("    d=5,k=4: 32(g-xg') = 11-18x^2+120x^3-81x^4   OK")

    c64=crit(g_rec(6,4)); P=pscal(Fr(128),c64); assert P==[23,0,-150,60,855,-660]
    # P = 660 x^4 (1-x) + 60 (x-3/5)^2 (x+3/10) + 195 (x^2-16/65)^2 + c
    b=[Fr(-3,5),Fr(1)]; q=[Fr(-16,65),Fr(0),Fr(1)]
    s=padd(pmul([0,0,0,0,Fr(660)],Y),pscal(Fr(60),pmul(pmul(b,b),[Fr(3,10),Fr(1)])))
    s=padd(s,pscal(Fr(195),pmul(q,q)))
    diff=ptrim(padd(P,pscal(Fr(-1),s)))
    assert len(diff)==1 and diff[0]>0
    print("    d=6,k=4: 128(g-xg') = 23-150x^2+60x^3+855x^4-660x^5")
    print("             = 660x^4(1-x)+60(x-3/5)^2(x+3/10)+195(x^2-16/65)^2 +",diff[0],"  OK")

    assert 3*2**3<3**3 and 4*3**5<4**5 and 25*4**15<5**15
    assert 9*2**5>3**5 and 16*3**9>4**9 and 5*4**7>5**7 and 2*1<2**2
    print("(4) 3(2/3)^3=8/9<1, 4(3/4)^5=243/256<1, 25(4/5)^15=4^15/5^13<1; not excluded: (5,3),(9,4),(14,5)")

    # forbidden: k^2 (1-1/k)^d < 1
    n=0; ok=[]
    for d in range(3,61):
        for k in range(3,d+1):
            if k*k*(k-1)**d<k**d:
                c=crit(g_rec(d,k)); w=[j for j in range(1,60) if pev(c,Fr(j,60))<0]
                assert w, (d,k); n+=1
    print("(5) all",n,"pairs (d,k), 3<=k<=d<=60, forbidden by Theorem 2 violate the criterion at a point j/60")
    # k=3: fails at x=1/3 for all d>=5 (closed formula in the report)
    for d in range(5,61):
        m=d-1; val=-Fr(5,9)**(m-1)*Fr(2*m-5,3)+2*Fr(m-1)/Fr(3)**m
        assert val<0 and pev(crit(g_rec(d,3)),Fr(1,3))==val
    print("    k=3: the closed formula at x=1/3 is negative and correct for 5<=d<=60")

    # largest mean number of forced children for (4,3): x g'/g < 93/100, i.e. (g-xg') - (7/100) g > 0
    g=g_rec(4,3); q=pscal(Fr(900),padd(crit(g),pscal(Fr(-7,100),g))); assert ptrim(q)==[93,-42,-1284,2070]
    a=Fr(43,100)  # x^3 >= (3a/2)x^2 - a^3/2 for x>=0
    A=2070*Fr(3,2)*a-1284; B=Fr(-42); C=93-2070*a**3/2
    assert A>0 and B*B-4*A*C<0
    print("    (4,3): x g'(x)/g(x) < 0.93 on [0,1]")

    def rem(a,b):
        a=ptrim(a); b=ptrim(b)
        while len(a)>=len(b) and any(a):
            f=a[-1]/b[-1]; s=len(a)-len(b)
            a=[a[i]-(f*b[i-s] if i>=s else 0) for i in range(len(a))]; a.pop(); a=ptrim(a) if a else [Fr(0)]
        return a
    def changes(ch,x):
        v=[pev(c,x) for c in ch]; v=[c for c in v if c!=0]
        return sum(1 for i in range(len(v)-1) if v[i]*v[i+1]<0)
    def positive_on_01(c):
        """True iff c>0 on [0,1] (Sturm)"""
        if pev(c,Fr(0))<=0 or pev(c,Fr(1))<=0: return False
        ch=[c,ptrim(pder(c))]
        while len(ch[-1])>1:
            r=ptrim(rem(ch[-2],ch[-1]))
            if not any(r): break
            ch.append(pscal(Fr(-1),r))
        return changes(ch,Fr(0))==changes(ch,Fr(1))
    lst=[]
    for d in range(3,16):
        for k in range(3,d+2):
            if positive_on_01(crit(g_rec(d,k))): lst.append((d,k)); break
    print("(6) smallest k for which the criterion holds (Sturm chains, exact):",lst)
