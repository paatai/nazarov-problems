# Curated by Paata Ivanisvili
"""own proofs of the scalar facts behind a(K)<=a_n (PROOF_n14_n40.md 6.2: (T3), (T4)) and B>=1-.35e (6.3: (e1)-(e3))"""
from consts import *
R = r
# ---- (T3): f(a,v)=C1(v+a^2-1)+d1(a-1)+D1-log(a^2+v/3)/2>=0 for a>=1, v>=0
C1, d1, D1, B1_, et = map(R, ('.1389', '.5848', '.00783', '.18147', '.012247'))
# in v: derivative C1-1/(6a^2+2v)=0 at v0=1/(2C1)-3a^2 (>=0 iff a^2<=1/(6C1)); convex in v. For a^2>=1/(6C1): v=0 is the minimum
def T3(a):          # minimum over v>=0
    v0 = 1/(2*C1)-3*a*a
    if bool(v0 > 0): return C1*(v0+a*a-1)+d1*(a-1)+D1-(1/(6*C1)).log()/2
    if bool(v0 < 0): return C1*(a*a-1)+d1*(a-1)+D1-a.log()
    return None
def pos(f, lo_, up_, start=200, tol=1e-9):
    st = [(lo_+(up_-lo_)*i/start, lo_+(up_-lo_)*(i+1)/start) for i in range(start)]
    while st:
        x, y = st.pop(); v = f(cell(x, y))
        if v is not None and bool(v > 0): continue
        if float(y-x) < tol: return float(x)
        m = (x+y)/2; st += [(x, m), (m, y)]
    return True
ast = (1/(6*C1)).sqrt()          # at the crossing both formulas agree; treat a small interval directly
g1 = lambda a: C1*((1/(2*C1)-3*a*a)+a*a-1)+d1*(a-1)+D1-(1/(6*C1)).log()/2; g2 = lambda a: C1*(a*a-1)+d1*(a-1)+D1-a.log()
print('(T3)', pos(g1, arb(1), hi(ast)), pos(g2, low(ast), arb(10)), bool(C1*99+d1*9+D1 > arb(10).log()) and bool(2*C1*10+d1 > R('.1')))
# ---- (T4)
X = [q(z) for z in '0 .08 .25 .5 .8 1 1.5 2 3 4'.split()]; W = [q(z) for z in '.254248 .365123 .476913 .600668 .729678 .811045 1.009007 1.199330 1.745 2.205'.split()]
S = [(W[i+1]-W[i])/(X[i+1]-X[i]) for i in range(9)]; I = [W[i]-S[i]*X[i] for i in range(9)]; assert all(s > 0 for s in S) and all(i_ > 0 for i_ in I)          # w increases, w/x decreases
P_ = lambda i, x: I[i]**2*x+I[i]*S[i]*x*x+S[i]**2*x**3/3; F = [fmpq(0)]
for i in range(9): F.append(F[-1]+P_(i, X[i+1])-P_(i, X[i]))
Hn = [None]*10; Hn[5] = arb(0)
for i in range(5, 9): Hn[i+1] = Hn[i]+arb(S[i])*arb(X[i+1]-X[i])+arb(I[i])*(arb(X[i+1])/arb(X[i])).log()
for i in range(4, 0, -1): Hn[i] = Hn[i+1]-arb(S[i])*arb(X[i+1]-X[i])-arb(I[i])*(arb(X[i+1])/arb(X[i])).log()
def t4(i):
    j = i if i > 0 else 0
    def f(x):
        H = Hn[i]+arb(S[i])*(x-arb(X[i]))+arb(I[i])*(x/arb(X[i])).log() if i > 0 else Hn[1]+arb(S[0])*(x-arb(X[1]))+arb(I[0])*(x/arb(X[1])).log(); Fx = arb(F[i]-P_(i, X[i]))+arb(I[i])**2*x+arb(I[i]*S[i])*x*x+arb(S[i])**2*x**3/3
        return B1_+H*H-Fx/x/2+et*H-C1*(x*x-1)-d1*(x-1)+x.log()
    return f
r4 = [pos(t4(i), arb(X[i]) if i else R('1e-5'), arb(X[i+1]) if i < 8 else arb(200), 400) for i in range(9)]
# x<=1e-5: L=-log x>=11.5; H=-(I0 L+k), 0<=..: H^2+et H+log x-C1(x^2-1)-d1(x-1)-F/(2x)+B1; F/x<=w(x)^2.  x>=200: H>=S8(x-4), F/x<=(S8 x+I8)^2/3...
L_ = -(R('1e-5')).log(); k0 = -(Hn[1]-arb(S[0])*arb(X[1])-arb(I[0])*arb(X[1]).log()); i0 = arb(I[0])          # H(x)=S0x+I0 log x-k0
h = lambda l: i0*l+k0-R('1e-5')*arb(S[0]); left = bool(h(L_) > 0) and bool(2*h(L_)*i0-et*i0-1 > 0) and bool(h(L_)**2-et*(i0*L_+k0)-L_+C1+d1-(i0+R('.00002'))**2/2+B1_ > R('1e-4'))
s8, i8 = arb(S[8]), arb(I[8]); x = arb(200); right = bool(s8*s8*(1-4/x)**2-(s8*s8/3+s8*i8/x+(i8/x)**2+arb(F[9])/x**3)/2-C1-d1/x > 0)          # H>=S8(x-4); F<=F(4)+int_0^x (S8u+I8)^2; every correction decreases in x
print('(T4)', r4, 'x<=1e-5:', left, 'x>=200:', right, ' (1/2)log(2 pi e)-B1-D1 =', (1+(2*PI).log())/2-B1_-D1, bool((1+(2*PI).log())/2-B1_-D1 > R('1.2296')))
# ---- (e1)-(e3)
f1 = [('1.10', '.0070970'), ('1.15', '.0276661'), ('1.20', '.0092189'), ('1.25', '.0151073'), ('1.30', '.0088128'), ('1.35', '.0102719'), ('1.40', '.0063512'), ('1.45', '.0071013'), ('1.50', '.0044272'), ('1.55', '.0044563'), ('1.60', '.0033289'), ('1.65', '.0023614')]; f2 = [('1.05', '.0418351'), ('1.10', '.0004013')]
f1, f2 = [(q(a), q(b)) for a, b in f1], [(q(a), q(b)) for a, b in f2]; c0, la, t_ = q('.33297'), fmpq(6, 5), fmpq(1, 2); s2 = sum((w for _, w in f2), fmpq(0)); B0 = sum((w for _, w in f1), fmpq(0))+la**2*s2; Bj = lambda j: la**2*t_**j*s2
nodes = sorted({b for b, _ in f1+f2}|{fmpq(60)})
def q0(x, a):          # x in a piece whose left end is >=a: active terms b<=a
    v = x-1-x.log()-arb(c0)*(x-1)**2
    for b, w in f1:
        if b <= a: v += arb(w)*((x-arb(b))**2-(x**3-arb(b)**3)/(6*x))
    for b, w in f2:
        H = (x*x-arb(b)**2)/2 if b <= a else arb(0); U = (x**5-arb(b)**5)/(5*x) if b <= a else arb(0); J = H-arb(la)*(x-1); v += arb(w)*(H*H-U/2-J*J/(1+(x-1)/2))
    return v
# [1,1.05]: divide by (x-1)^2: phi/(x-1)^2>=1/2-(x-1)/3
e = [bool(arb(fmpq(1, 2)-fmpq(1, 60)-la**2*s2-c0) > 0)]+[pos(lambda x: q0(x, a), arb(a), arb(b), 100) for a, b in zip(nodes, nodes[1:])]
# x>=60: first family terms>0, second >=.14x^4 w
e.append(bool((1-arb(R('1.65'))/60)**2 > arb(1)/6) and bool(arb(s2)*((1-R('1.21')/3600)**2/4*29/30-arb(1)/10)*3600 > arb(c0)) and bool(arb(1)*59/60*fmpq(6, 5) < 30))
print('(e1)', e); print('(e2)', fmpq(1, 2)-c0-B0 >= 0, all(fmpq(1, j+2) >= Bj(j) for j in range(1, 60)))
P = lambda d: 1+6*arb(c0)+arb(fmpq(1, 2)-3*c0)*d+sum((arb(fmpq(1, j+2)-Bj(j))*d**(j+1) for j in range(1, 12)), arb(0))-arb(20)/7; print('(e3)', pos(P, arb(0), arb(1), 200))
