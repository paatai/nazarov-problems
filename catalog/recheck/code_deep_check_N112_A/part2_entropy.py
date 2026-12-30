# Curated by Paata Ivanisvili
# Deep check N112 (reader A), arXiv:2612.41854, Section "Entropy and mean-square support", Proposition "ent".
# Rigorous check (ball arithmetic, python-flint) of the two scalar comparisons (T3), (T4) with the printed table,
# of the constant 1.2296, of a/n < .18934 and of the table of lower bounds for exp(-a/n).
# Usage: python3 part2_entropy.py
from flint import arb, fmpq, ctx
import sys, time
ctx.prec = 200
Q = fmpq
def dec(s):
    s = str(s); neg = s.startswith('-'); s = s.lstrip('-')
    if '.' in s:
        a, b = s.split('.'); r = Q(int((a or '0') + b), 10**len(b))
    else: r = Q(int(s))
    return -r if neg else r
def A(q): return arb(q)
xs = [dec(s) for s in '0 .08 .25 .5 .8 1 1.5 2 3 4'.split()]
ws = [dec(s) for s in '.254248 .365123 .476913 .600668 .729678 .811045 1.009007 1.199330 1.745 2.205'.split()]
C, d, D0, B, eta = map(dec, ['.1389', '.5848', '.00783', '.18147', '.012247'])
# --- (T3)
c6 = 1/(6*A(C))
def t3_v(a): return c6.log()/2 - A(Q(1,2)) + 2*A(C)*a*a + A(C) - A(d)*(a-1) - A(D0)
def t3_0(a): return a.log() - A(C)*(a*a-1) - A(d)*(a-1) - A(D0)
astar = ((A(d)**2 + 8*A(C)).sqrt() - A(d))/(4*A(C))
print('(T3) at a=1            :', t3_v(arb(1)), ' <0:', t3_v(arb(1)) < 0)
print('(T3) at a=(6C)^(-1/2)  :', t3_v(c6.sqrt()), ' <0:', t3_v(c6.sqrt()) < 0)
print('(T3) at a*             :', t3_0(astar), ' <0:', t3_0(astar) < 0, ' a*>(6C)^(-1/2):', astar > c6.sqrt())
assert t3_v(arb(1)) < 0 and t3_v(c6.sqrt()) < 0 and t3_0(astar) < 0 and astar > c6.sqrt()
# --- pieces w = a + b x on [x_i, x_{i+1}]
pieces = []
for i in range(len(xs)-1):
    b = (ws[i+1]-ws[i])/(xs[i+1]-xs[i]); a = ws[i]-b*xs[i]
    assert a > 0 and b > 0, 'intercept and slope'
    pieces.append([xs[i], xs[i+1], a, b])
pieces.append([xs[-1], None, pieces[-1][2], pieces[-1][3]])
# H = g + a log x + b x,  F = a^2 x + a b x^2 + b^2 x^3/3 + k   (G = F/x)
one = next(i for i, p in enumerate(pieces) if p[0] == 1)
g = [None]*len(pieces); k = [None]*len(pieces)
g[one] = -A(pieces[one][3])           # H(1)=0
for i in range(one+1, len(pieces)):
    x = A(pieces[i][0]); a0, b0, a1, b1 = A(pieces[i-1][2]), A(pieces[i-1][3]), A(pieces[i][2]), A(pieces[i][3])
    g[i] = g[i-1] + (a0-a1)*x.log() + (b0-b1)*x
for i in range(one-1, -1, -1):
    x = A(pieces[i][1]); a0, b0, a1, b1 = A(pieces[i][2]), A(pieces[i][3]), A(pieces[i+1][2]), A(pieces[i+1][3])
    g[i] = g[i+1] + (a1-a0)*x.log() + (b1-b0)*x
k[0] = Q(0)
for i in range(1, len(pieces)):
    x = pieces[i][0]; F = lambda p, x: p[2]**2*x + p[2]*p[3]*x**2 + p[3]**2*x**3/3
    k[i] = k[i-1] + F(pieces[i-1], x) - F(pieces[i], x)
def J_and_dJ(i, x):
    """J(x) = C(x^2-1)+d(x-1)-log x - H^2 + G/2 - eta H  and J'(x), on piece i"""
    a, b = A(pieces[i][2]), A(pieces[i][3]); lx = x.log()
    H = g[i] + a*lx + b*x; G = a*a + a*b*x + b*b*x*x/3 + A(k[i])/x; w = a + b*x
    J = A(C)*(x*x-1) + A(d)*(x-1) - lx - H*H + G/2 - A(eta)*H
    xdJ = 2*A(C)*x*x + A(d)*x - 1 - (2*H+A(eta))*w + (w*w-G)/2
    return J, xdJ
# near 0: x <= 1e-6: xJ' >= -1 - (2H(L)+eta) a > 0 (J increasing), claim of the text; check it
L = A(Q(1, 10**6)); a0 = A(pieces[0][2]); b0 = A(pieces[0][3])
HL = g[0] + a0*L.log() + b0*L
print('near 0: -1-(2H(L)+eta)a =', -1-(2*HL+A(eta))*a0); assert -1-(2*HL+A(eta))*a0 > 0
# justification: for x<=L, H(x)<=H(L)<0 so 2H+eta <= 2H(L)+eta <0 and w>=a; G<=w^2 (G is a mean of w^2 on [0,x]); 2Cx^2+dx>=0
assert 2*HL + A(eta) < 0
# far: x >= 100
i = len(pieces)-1; a, b = A(pieces[i][2]), A(pieces[i][3]); U = arb(100)
print('far: 2g+eta+2a log U =', 2*g[i]+A(eta)+2*a*U.log()); assert 2*g[i]+A(eta)+2*a*U.log() > 0
# xJ' = 2Cx^2+dx-1-(2(g+a log x + bx)+eta)(a+bx)+(w^2-G)/2 <= 2Cx^2+dx-1 -2bx(a+bx) + (ab x + (2/3) b^2 x^2 - k/x)/2
lead = 2*A(C) - 2*b*b + b*b/3; lin = A(d) - 2*a*b + a*b/2
print('far: leading coefficient', lead, '(text: 2C-5b^2/3 =', 2*A(C)-5*b*b/3, ')  linear', lin)
far = lead*U*U + abs(lin)*U + abs(A(k[i]))/(2*U)
print('far: bound for x J\' at 100:', far); assert lead < 0 and lead*U + abs(lin) + abs(A(k[i])) < 0 and far < 0
# middle: adaptive bisection with a first order (mean value) enclosure
t0 = time.time(); cnt = 0; worst = None
ctx.prec = 100
def check(i, l, r):
    global cnt
    stack = [(l, r)]
    while stack:
        l, r = stack.pop(); mid = (l+r)/2; rad = (r-l)/2
        x = A(mid) + arb(0, A(rad).upper()); cnt += 1   # contains [l,r]
        J, xdJ = J_and_dJ(i, x); ok = J < A(B)
        if not ok:
            J0, _ = J_and_dJ(i, A(mid)); enc = J0 + (xdJ/x)*arb(0, A(rad).upper()); ok = enc < A(B)
        if ok: continue
        if rad < Q(1, 10**12): return False
        stack.append((l, mid)); stack.append((mid, r))
    return True
allok = True
for i, p in enumerate(pieces):
    l = p[0] if i > 0 else Q(1, 10**6); r = p[1] if p[1] is not None else Q(100)
    ok = check(i, l, r); allok &= ok
    if not ok: print('FAIL on piece', i, float(l.p)/float(l.q), float(r.p)/float(r.q))
print('(T4) on [1e-6,100]:', allok, ' boxes', cnt, ' time %.1f s' % (time.time()-t0)); assert allok
ctx.prec = 200
# grid maximum of J - B, for information
import math
best = max((float(J_and_dJ(i, A(l+(r-l)*Q(j, 400)))[0].mid()) - float(A(B).mid()), float(A(l+(r-l)*Q(j, 400)).mid()))
           for i, p in enumerate(pieces) for l, r in [((p[0] if i else Q(1, 1000)), (p[1] if p[1] is not None else Q(20)))] for j in range(401))
print('information: max of J-B on a grid = %.3e at x = %.4f' % best)
# constant
h = (2*arb.pi()*arb(1).exp()).log()/2
print('(1/2)log(2 pi e) - (B+D0) =', h - A(B+D0)); assert h - A(B+D0) > A(dec('1.22963'))
# a/n < .18934 for n >= 4: value of the limit
lim = h - A(dec('1.2296')); print('limit bound for a/n:', lim); assert lim < A(dec('.18934'))
# also direct evaluation of a_n/n for n=3..2000
def an(n): return arb(n)/2*(arb.pi()*(n+2)).log() - (arb(n)/2+1).lgamma() - A(dec('1.2296'))*n
m = max((an(n)/n).upper() for n in range(4, 3000)); print('max a_n/n, 4<=n<3000:', m)
tab = [((90,99),'.8433'),((100,109),'.8422'),((110,111),'.842'),((112,115),'.84165'),((116,118),'.841'),((119,128),'.8405'),((129,138),'.8398')]
for (l, r), s in tab:
    v = min((-an(n)/n).exp().lower() for n in range(l, r+1)); print('n %d-%d: min exp(-a_n/n) = %s  > %s : %s' % (l, r, v.str(8), s, v > A(dec(s)))); assert v > A(dec(s))
print('ALL OK')
