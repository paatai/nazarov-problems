# Curated by Paata Ivanisvili
"""The matrices and the table printed in Section 4.2 are parsed from main.tex and checked; also the polynomials of Section 4.4,
the identity (5.1), the example in the plane and its projections."""
import re, sympy as sp
from fractions import Fraction as F
from itertools import permutations, combinations
from verify_own import kappa_formula, minors_positive, graphs
tex = open('../main.tex').read()
sec = tex[tex.index("Let $\\lambda=0.92$. We write"):tex.index("For example, let $\\Gamma$ be the graph $001102$")]
def num(s):
    s = s.strip().replace('$','')
    m = re.fullmatch(r'(-?)\\t?frac\{(\d+)\}\{(\d+)\}', s)
    if m: return F(int(m[2]), int(m[3]))*(-1 if m[1] else 1)
    return F(s)
A = {}
def put(l,j,idx,M):
    ok,mi = minors_positive(M); print('A^{%d,%d}'%(l,j), idx, 'positive definite', ok, 'minors', [float(x) for x in mi]); assert ok
    for x,I in enumerate(idx):
        for y,J in enumerate(idx):
            assert M[x][y]==M[y][x]
            for s in (0,1):
                for t in (0,1):
                    I2=(I[1],I[0],I[2]) if s else I; J2=(J[1],J[0],J[2]) if t else J
                    A[l,j,I2,J2]=M[x][y]*(-1)**(j*(s*(I[0]!=I[1])+t*(J[0]!=J[1])))
tr = lambda s: tuple(int(c) for c in s)
n=0
for m in re.finditer(r'A\^\{(\d),(\d)\}=\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}_\{([\d,\\ ]+)\}', sec, re.S):
    M=[[num(x) for x in row.split('&')] for row in m[3].split('\\\\')]; idx=[tr(x) for x in re.findall(r'\d{3}',m[4])]
    put(int(m[1]),int(m[2]),idx,M); n+=1
for m in re.finditer(r'A\^\{(\d),(\d)\}_\{(\d{3}),(\d{3})\}=(\\tfrac\{\d+\}\{\d+\}|[\d.]+?)(?=[,.]?\\|,\\|\.\n|,)', sec):
    assert m[3]==m[4]; put(int(m[1]),int(m[2]),[tr(m[3])],[[num(m[5].rstrip('.'))]]); n+=1
print('matrices read:', n)
def P(k):   # k = (k12,k13,k14,k23,k24,k34)
    k12,k13,k14,k23,k24,k34=k; l=k13+k14+k23+k24; I=(k12+k13+k14,k12+k23+k24,k12); J=(k13+k23+k34,k14+k24+k34,k34)
    return sum((A.get((l,j,I,J),F(0))*kappa_formula(j,k13,k14,k23,k24) for j in range(l//2+1)),F(0))
def swap(k,x,y):
    pr=[(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]; K=dict(zip(pr,k)); s={x:y,y:x}
    g=lambda a,b: K[tuple(sorted((s.get(a,a),s.get(b,b))))]
    return tuple(g(a,b) for a,b in pr)
rows=re.findall(r'(\d{6})&(\$[^&]+\$)&(\$[^&]+\$)&(\$[^&]+\$)&(\$[^&\\]+\$)', sec)
print('rows read:', len(rows)); classes=set(); allok=True
def canon(k):
    pr=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; K=dict(zip(pr,k)); g=lambda a,b:K[(a,b) if a<b else (b,a)]
    return min(tuple(g(t[a],t[b]) for a,b in pr) for t in permutations(range(4)))
for r in rows:
    k=tuple(int(c) for c in r[0]); v=[num(x) for x in r[1:]]
    w=[P(k),P(swap(k,2,3)),P(swap(k,2,4))]; ok = w==v[:3] and sum(w)==v[3]==3*(F(sum(k),2)-F('0.92')); allok&=ok
    if not ok: print('MISMATCH', r[0], [str(x) for x in w], [str(x) for x in v])
    classes.add(canon(k))
allc={canon(tuple(g[p] for p in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)])) for g in graphs(1,3)}
print('table correct:', allok, '| 18 different classes:', len(classes)==18, '| all classes of G_{1,3}:', classes==allc, len(allc))
# Section 4.4
x=sp.symbols('x'); He=lambda n: sp.expand(sum(sp.Integer((-1)**k)*sp.factorial(n)/(sp.factorial(k)*sp.factorial(n-2*k)*2**k)*x**(n-2*k) for k in range(n//2+1)))
def E(p):
    p=sp.Poly(sp.expand(p),x); return sum(c*sp.factorial2(m[0]-1) for m,c in p.terms() if m[0]%2==0)
def quot(c):
    g=sum(sp.Rational(a)*He(n) for n,a in c.items()); Lg=sum(n*sp.Rational(a)*He(n) for n,a in c.items()); return E(g**3*Lg)/E(g**4)
sec4=tex[tex.index("The following polynomials $g\\in V_{d,D}(\\R)$"):tex.index("A function of one variable is also a function")]
for m in re.finditer(r'\$\((\d),(\d)\)\$&\$(He[^$]*)\$&\$([\d.]+)\$',sec4):
    c={}
    for s,a,k in re.findall(r'([+-]?)([\d.]*)\\?,?He_(\d)',m[3]): c[int(k)]=(s if s=='-' else '')+(a or '1')
    q=quot(c); print((int(m[1]),int(m[2])),c,'quotient %.7f'%float(q),'printed',m[4],'ok' if abs(float(q)-float(m[4]))<=5.1e-7 else 'WRONG')
# identity (5.1)
a,b,c=sp.symbols('a b c'); g=a*He(4)+b*He(5)+(c-a)/24*He(6); Lg=4*a*He(4)+5*b*He(5)+6*(c-a)/24*He(6)
lhs=sp.expand(E(sp.expand(g**3*Lg))-sp.Rational(41,12)*E(sp.expand(g**4)))
rhs=sp.Rational(1,64)*c**2*(9085325*c**2+18700*a*c+10*a**2)+sp.Rational(1,64)*a**2*(4511300*c**2+107020*a*c+18701*a**2)+15*b**2*(1465375*c**2+293170*a*c+177103*a**2)+106088400*b**4
print('identity (5.1):', sp.expand(lhs-rhs)==0)
# the plane, integrated directly in x1,x2
X,Y=sp.symbols('X Y'); R=X**2+Y**2; f=sp.expand(248-272*R+43*R**2-R**3)
Lf=sp.expand(-sp.diff(f,X,2)-sp.diff(f,Y,2)+X*sp.diff(f,X)+Y*sp.diff(f,Y))
def E2(p): return sum(co*sp.factorial2(m[0]-1)*sp.factorial2(m[1]-1) for m,co in sp.Poly(sp.expand(p),X,Y).terms() if m[0]%2==0 and m[1]%2==0)
u,v=E2(f**3*Lf),E2(f**4); print('plane quotient', sp.nsimplify(u/v), float(u/v), 'printed 8728812/2564777:', u/v==sp.Rational(8728812,2564777))
f4=sp.expand((6*f-Lf)/2); f6=sp.expand((Lf-4*f)/2); L=lambda h: sp.expand(-sp.diff(h,X,2)-sp.diff(h,Y,2)+X*sp.diff(h,X)+Y*sp.diff(h,Y))
print('f in V_{4,6}: ', L(f4)-4*f4==0, L(f6)-6*f6==0)
pr=sum(co*X**m[0]*sp.factorial2(m[1]-1) for m,co in sp.Poly(f,X,Y).terms() if m[1]%2==0); print('projection = 25He4-He6:', sp.expand(pr-(25*He(4)-He(6)).subs(x,X))==0, ' its quotient', float(quot({4:25,6:-1})))
