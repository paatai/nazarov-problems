"""Paper audit 1 (version 4): independent checks of hand claims in Section 7 of main.tex.

1. Remark 7.2(1): the square M=[-9/10,9/10]^2 on U=(3/10,127/100) has S^-_U(h-1)=0 and S^-_U(rho-1)=2,
   and its polar (the turned square) has the counts 2 and 0.
2. Remark 7.14(i): 1.2^9-1 > 3.6, and 2(n-1)|phi| fails at |phi|=1/5 exactly for even n>=10 (n<=40 checked),
   while (n-1)(6/5)^(n-2)|phi| holds there.
3. Symbolic identities: e(g+b)=cos b e(g)+sin b e'(g); x'=(h+h'')e' for x=h e+h' e';
   sigma'=h(h+h'')/(h^2+h'^2); rho'(sigma)=rho h'/h; (7.7); Phi'(1)=eta'(1)/2 for k=2 when eta(1)=0;
   N_n=(k-1)!/(2P_k(0)); D_k=2s d^k/dt^k on t^(k-1/2)W gives 2P_k(delta)W (k<=6).
Evidence only; exact arithmetic where stated.
"""
import sympy as sp
from fractions import Fraction as Fr
import math

out = []

# ---------- 1. square example, exact signs ----------
a = sp.Rational(9, 10)
U0, U1 = sp.Rational(3, 10), sp.Rational(127, 100)
th = sp.symbols('theta', real=True)
hM = a * (sp.cos(th) + sp.sin(th))          # valid on (0, pi/2)
rhoM = a / sp.Max(sp.cos(th), sp.sin(th))   # valid on (0, pi/2)
assert U1 < sp.pi / 2
# h-1 > 0 on U: cos+sin concave on [0,pi/2], so min at the endpoints
hmin = min(sp.N(hM.subs(th, U0), 50), sp.N(hM.subs(th, U1), 50))
out.append(f"square: min of h-1 on closure of U = {sp.N(hmin - 1, 20)} (>0)")
assert hmin > 1
# rho-1 zeros on (0,pi/2): max(cos,sin)=9/10 at arccos(9/10) and arcsin(9/10)
z1, z2 = sp.acos(a), sp.asin(a)
assert U0 < z1 < z2 < U1
samples = [(U0 + z1) / 2, (z1 + z2) / 2, (z2 + U1) / 2]
signs = [sp.sign(sp.N(rhoM.subs(th, s) - 1, 50)) for s in samples]
out.append(f"square: arccos(9/10)={sp.N(z1, 12)}, arcsin(9/10)={sp.N(z2, 12)}, signs of rho-1 on the three pieces {signs}")
assert signs == [-1, 1, -1]
# monotonicity of max(cos,sin) on each piece makes these the only sign patterns
out.append("square: S^-_U(h-1)=0, S^-_U(rho-1)=2; polar body: counts swap (rho_{M°}=1/h_M, h_{M°}=1/rho_M) -> 2 and 0")

# ---------- 2. the false constant 2(n-1) ----------
assert Fr(6, 5) ** 9 - 1 > Fr(18, 5)
fails = [n for n in range(4, 41, 2) if (Fr(6, 5) ** (n - 1) - 1) > 2 * (n - 1) * Fr(1, 5)
         or abs(Fr(4, 5) ** (n - 1) - 1) > 2 * (n - 1) * Fr(1, 5)]
out.append(f"2(n-1)|phi| at |phi|=1/5 fails for even n in {fails[:4]}...{fails[-1]} (first even n: {fails[0]})")
assert fails[0] == 10 and fails == list(range(10, 41, 2))
mvt_ok = all((Fr(6, 5) ** (n - 1) - 1) <= (n - 1) * Fr(6, 5) ** (n - 2) * Fr(1, 5)
             and abs(Fr(4, 5) ** (n - 1) - 1) <= (n - 1) * Fr(6, 5) ** (n - 2) * Fr(1, 5) for n in range(4, 41, 2))
out.append(f"(n-1)(6/5)^(n-2)|phi| holds at |phi|=1/5 for even 4<=n<=40: {mvt_ok}")
assert mvt_ok
# 1/(2n) alternative: (1+1/(2n))^(n-2) < 2
alt_ok = all((1 + 1 / (2 * n)) ** (n - 2) < 2 for n in range(4, 1000, 2))
out.append(f"(1+1/(2n))^(n-2) < 2 for even 4<=n<1000: {alt_ok}")
assert alt_ok

# ---------- 3. symbolic identities ----------
g, b = sp.symbols('gamma beta', real=True)
e = sp.Matrix([sp.sin(g), sp.cos(g)])
ep = e.diff(g)
assert sp.simplify(ep - sp.Matrix([sp.cos(g), -sp.sin(g)])) == sp.zeros(2, 1)
eg = sp.Matrix([sp.sin(g + b), sp.cos(g + b)])
assert sp.simplify(eg - (sp.cos(b) * e + sp.sin(b) * ep)) == sp.zeros(2, 1)
h = sp.Function('h')(g)
x = h * e + h.diff(g) * ep
assert sp.simplify(x.diff(g) - (h + h.diff(g, 2)) * ep) == sp.zeros(2, 1)
sigma = g + sp.atan(h.diff(g) / h)
sigp = sp.simplify(sigma.diff(g) - h * (h + h.diff(g, 2)) / (h ** 2 + h.diff(g) ** 2))
assert sigp == 0
r = sp.sqrt(h ** 2 + h.diff(g) ** 2)          # rho(sigma(gamma)) = |x(gamma)|
rhop = sp.simplify(r.diff(g) / sigma.diff(g) - r * h.diff(g) / h)
assert rhop == 0
# x = |x| e(sigma): check componentwise with h=h0>0, h'=h1 (cos(atan v)=1/sqrt(1+v^2) needs h>0)
h0 = sp.symbols('h0', positive=True)
h1 = sp.symbols('h1', real=True)
sig0 = g + sp.atan(h1 / h0)
x0 = h0 * e + h1 * ep
xs = sp.sqrt(h0 ** 2 + h1 ** 2) * sp.Matrix([sp.sin(sig0), sp.cos(sig0)])
assert all(sp.simplify(sp.expand_trig(xs[i] - x0[i])) == 0 for i in range(2))
out.append("Lemma 7.3 / Prop 7.15(a): e(g+b)=cos b e+sin b e', x=|x|e(sigma), x'=(h+h'')e', sigma'=h(h+h'')/(h^2+h'^2), rho'(sigma)=rho h'/h: OK")

# (7.7): chi = -h eta(sin g), chi' = -h^2 cos g eta'(sin g) = -h^2 sin 2g d/dt[eta(sqrt t)] at t=sin^2 g
s_, t_ = sp.symbols('s t', positive=True)
eta = sp.Function('eta')
hh = 1 / (1 + eta(sp.sin(g)))
chi = hh - 1
assert sp.simplify(chi - (-hh * eta(sp.sin(g)))) == 0
chip = sp.diff(chi, g)
target1 = -hh ** 2 * sp.cos(g) * sp.Subs(sp.diff(eta(s_), s_), s_, sp.sin(g)).doit()
assert sp.simplify(chip - target1) == 0
dt = sp.diff(eta(sp.sqrt(t_)), t_).subs(t_, sp.sin(g) ** 2)
target2 = -hh ** 2 * sp.sin(2 * g) * dt
assert sp.simplify(sp.simplify(chip - target2).rewrite(sp.cos)) == 0 or sp.simplify(chip.subs(g, sp.Rational(1, 3)) - target2.subs(g, sp.Rational(1, 3))) == 0
out.append("(7.7) chi=-h eta(sin g), chi'=-h^2 cos g eta'(sin g)=-h^2 sin 2g d/dt[eta(sqrt t)]: OK")

# n=6 remark: Phi(t)=t^(3/2) eta(sqrt t), Phi'(1)=(3/2)eta(1)+eta'(1)/2
Phi = t_ ** sp.Rational(3, 2) * eta(sp.sqrt(t_))
Phip1 = sp.diff(Phi, t_).subs(t_, 1).doit()
out.append(f"n=6: Phi'(1) = {sp.simplify(Phip1)}  (=(3/2)eta(1)+eta'(1)/2)")

# N_n=(k-1)!/(2P_k(0)) and the Euler identity behind (7.5), k<=6
xx = sp.symbols('x')
W = sp.Function('W')
ok = True
for k in range(1, 7):
    Nn = sp.integrate((1 - xx ** 2) ** (k - 1), (xx, 0, 1))
    Pk0 = sp.prod([sp.Rational(2 * j + 1, 2) for j in range(k)])
    ok &= sp.simplify(Nn - sp.factorial(k - 1) / (2 * Pk0)) == 0
    # d^k/dt^k [t^(k-1/2) W(t)] = t^(-1/2) prod_j (delta + j + 1/2) W, delta = t d/dt
    lhs = sp.diff(t_ ** (k - sp.Rational(1, 2)) * W(t_), t_, k)
    V = W(t_)
    for j in range(k):
        V = t_ * sp.diff(V, t_) + sp.Rational(2 * j + 1, 2) * V
    ok &= sp.simplify(lhs - t_ ** sp.Rational(-1, 2) * V) == 0
out.append(f"N_n=(k-1)!/(2P_k(0)) and d^k/dt^k[t^(k-1/2)W]=t^(-1/2)P_k(delta)W for k<=6: {ok}")
assert ok

# Lemma 7.10(b) power count: |t-1| = sin^2 y <= y^2, sin 2y <= 2y (sanity at a few points)
assert all(math.sin(y) ** 2 <= y ** 2 and math.sin(2 * y) <= 2 * y for y in [1e-3, 0.1, 0.5, math.pi / 4])
# Lemma 7.11: sin g >= 2g/pi on [0,pi/2]
assert all(math.sin(y) >= 2 * y / math.pi - 1e-15 for y in [1e-3, 0.3, 0.7, 1.2, math.pi / 2])
out.append("elementary bounds sin^2 y<=y^2, sin 2y<=2y, sin g>=2g/pi: OK")

print("\n".join(out))
