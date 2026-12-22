"""Curated by Paata Ivanisvili

Compares the formulas PRINTED in section_R26.tex with exact computations. The formulas are read from the TeX source.
usage: python3 check_r26_text.py section_R26.tex r26.py   (r26.py: the exact program; its variables psi, H, phi, p1..p4, L, kS are used)
"""
import re, sys, io, contextlib
import sympy as sp
R = sp.Rational
g = {"__name__": "r26"}
with contextlib.redirect_stdout(io.StringIO()): exec(open(sys.argv[2]).read(), g)
tau, z, et, r, v = g["tau"], g["z"], g["et"], g["r"], g["v"]
t = open(sys.argv[1]).read()
def ev(x, var):
    """TeX polynomial -> sympy"""
    x = re.sub(r"\\int|\\dd\\eta|\\big|\\Big|\\left|\\right|\\,|&|\\\\|\\ldots|\.\s*$|,\s*$", " ", x)
    x = re.sub(r"\\t?frac\{([^{}]*)\}\{([^{}]*)\}", r"(R(\1,\2))", x); x = re.sub(r"\\t?frac\{([^{}]*)\}(\d)", r"(R(\1,\2))", x)
    x = re.sub(r"\\t?frac(\d)\{([^{}]*)\}", r"(R(\1,\2))", x); x = re.sub(r"\\t?frac(\d)(\d)", r"(R(\1,\2))", x)
    x = x.replace("\\cdot", "*").replace("[", "(").replace("]", ")")
    x = re.sub(r"\^\{(\d+)\}", r"**\1", x); x = re.sub(r"\^(\d)", r"**\1", x)
    x = re.sub(r"\\eta(?![a-z])", " E ", x); x = re.sub(r"\\tau(?![a-z])", " T ", x)
    x = re.sub(r"\s+", " ", x).strip()
    tok = re.findall(r"R\(\d+,\d+\)|\*\*\d+|\d+\.\d+|\d+|[A-Za-z]+|[()+\-*]", x); out = ""
    for k in tok:
        if out and re.match(r"[A-Za-z0-9(]", k) and re.search(r"[A-Za-z0-9)]$", out) and not k.startswith("**"): out += "*"
        out += k
    return sp.expand(eval(out, {"R": R, "E": et, "T": tau, "z": z, "r": r, "v": v, "sp": sp}))
def between(a, b, start=0):
    i = t.index(a, start) + len(a); return t[i:t.index(b, i)]
n = 0
def ok(name, e):
    global n
    n += 1; c = sp.simplify(e) == 0; print(("ok   " if c else "FAIL ") + name); assert c
psi, H = g["psi"], g["H"]
SS = ev(between("\\mathcal S=\\int", "\\qquad"), 0); II = ev(between("\\mathcal I=\\int", ".\n"), 0)
ok("psi_1", psi[1] + SS*tau**2 + II*tau)
for k, end in ((2, "\\Big]\\dd\\eta,"), (3, "\\Big]\\dd\\eta,"), (4, "\\Big]\\dd\\eta .")):
    ok(f"psi_{k}", psi[k] - ev(between("\\psi_%d(\\tau)=\\int\\Big[" % k, end), 0))
ok("H", H - ev(between("H(\\tau)=", "\\end{aligned}"), 0))
ok("phi", g["phi"][0] - ev(between("\\varphi(v)=", ".\n"), 0))
ok("phi''", sp.diff(g["phi"][0], v, 2) - ev(between("$\\varphi''(v)=", "\\ge"), 0))
ok("p1", g["p1"] - ev(between("$p_1(r)=", "$"), 0)); ok("p3", g["p3"] - ev(between("p_3(r)=", "\\qquad"), 0)); ok("p4", g["p4"] - ev(between("p_4(r)=", ".\n"), 0))
P2 = ev(between("$p_2(r)\\le", "$"), 0); c2 = sp.Poly(g["p2"], r).all_coeffs(); C2 = sp.Poly(P2, r).all_coeffs()
print("     p2 <= printed bound:", all(0 < sp.N(a, 30) <= sp.nsimplify(b) for a, b in zip(c2, C2))); assert all(0 < a <= sp.nsimplify(b) for a, b in zip(c2, C2))
for k in range(1, 5): ok(f"L_{k}", g["L"][k] - ev(between("L_%d=" % k, ",\\quad" if k < 4 else ".\n"), 0))
ok("kappa", g["kS"] - R(32768*13028, 2066715*421)); assert "\\frac{32768\\cdot13028}{2066715\\cdot421}=0.4906" in t and abs(float(g["kS"]) - .4906) < 1e-4
two = between("for all real $\\tau$ and $\\eta$\n\\begin{gather*}", "\\end{gather*}")
a = two.split("\\ge"); k = g["kS"]
f2 = sp.expand(ev(a[0], 0)*et**0 - R(11286, 5)*k*et**2); f3 = sp.expand(ev(a[1].split("\\\\")[1], 0) - 3168*k*et**4)
y = sp.symbols("y", real=True)
for nme, f in (("quadratic", f2), ("quartic", f3)):
    h = sp.Poly(sp.expand(f.subs({tau: y, et: 1})), y); assert h.count_roots() == 0 and h.eval(0) > 0; print("ok   " + nme + " form positive")
D = sp.expand((1 + 3*r)**3)
maj = between("we take for $\\sum_jh_jr^j$ the polynomials\n\\begin{gather*}", "\\end{gather*}").split("\\qquad"); maj = [q for part in maj for q in part.split("\\\\\n")]
M = [sp.nsimplify(ev(q, 0)) for q in maj]
P2x = sp.nsimplify(P2); G = [g["p1"]**2, R(2, 5)*g["p1"]**2 + R(5, 8)*P2x**2, g["p3"]**2, g["p4"]**2]
for nme, m, q in zip(("p1", "p1,p2", "p3", "p4"), M, G):
    d = sp.Poly(sp.expand(m*D - q*(1 + r)), r).all_coeffs(); assert all(c >= 0 for c in d), (nme, d); print("ok   majorant " + nme)
# G(tau) and the constants 1634, 3571, 11735
d2 = sp.expand(sp.diff(psi[2], tau)); GG = sp.expand((d2 - d2.subs(tau, 0))/tau)
txt = between("\\mathcal G(\\tau)=-315M_0", ".\n"); txt = "-315z^{11}" + txt.replace("M_1", "z^{10}\\eta^2").replace("M_2", "z^9\\eta^4")
ok("G(tau)", GG - ev(txt, 0))
rest = [float(x) for x in re.findall(r"rests ([\d.]+) ([\d.]+) ([\d.]+)", open(sys.argv[2].replace(".py", ".txt")).read())[0]]; print("     rests", rest); assert rest[0] < 1634 and rest[1] < 3571 and rest[2] < 11735
# numbers in the last proof
s = sp.sqrt; T0, T1 = R(261, 100), R(147, 10)
assert s(R(272, 10))/2 < T0 and s(185)/2 + 3*T0 < T1 and g["L"][3] < R(1310, 10**5) and -g["L"][4] < R(558, 10**6) and s(5900) < 77
assert R(1310, 10**5)*T1**2 < R(284, 100) and R(558, 10**6)*((77 + 44*T0)*T1 + 5*T1**2) < R(22, 10) and 8 + R(284, 100) + R(22, 10) == R(1304, 100); print("ok   numbers in the last proof")
# phi directly from the law of Lemma l:law8: Theta(1,tau) = E[(al+be)/2] (1/4 + zeta^2 - zeta^4/2 + zeta^6/5 - zeta^8/28) 35/32, density const (al+be) w^3 on [0,1]^2
import mpmath as mp
mp.mp.dps = 20
x, wt = zip(*[((1 + a)/2, b/2) for a, b in mp.calculus.quadrature.GaussLegendre(mp.mp).calc_nodes(5, 80)])
def E(f): return sum(wa*wb*(a*b*(1 - a*a)*(1 - b*b))**3*f(a, b) for a, wa in zip(x, wt) for b, wb in zip(x, wt))
m0 = E(lambda a, b: a + b); co = [mp.mpf(1)/4, 1, -mp.mpf(1)/2, mp.mpf(1)/5, -mp.mpf(1)/28]
cf = [mp.mpf(35)/32/2*co[j]*3**j*E(lambda a, b: (a + b)**2*((a - b)/(a + b))**(2*j))/m0 for j in range(5)]
want = [R(5, 2048)*g["phi"][0].coeff(v, 2*j) for j in range(5)]
print("     Theta(1,tau) from the law:", [mp.nstr(c, 12) for c in cf]); assert all(abs(c - mp.mpf(w.p)/w.q) < 1e-10 for c, w in zip(cf, want)); print("ok   Theta(1,tau) = (5/2048) phi")
# unit ball: xi^2 + eta^2 = 1, z = 1 - 4 eta^2, |eta| < 1/2; k from vol B^26 = k int_Omega Pi^8
q = lambda e: sp.integrate(sp.expand(e), (et, -R(1, 2), R(1, 2)))
k26 = sp.pi**13/sp.factorial(13)*1248/(R(35, 128)*sp.pi); k25 = 2**13*sp.pi**12/sp.factorial2(25); U = 5*k26/32768; zb = 1 - 4*et**2; xb2 = 1 - et**2
ok("unit ball: a_tt(0,0)", U*q(SS.subs(z, zb)) - R(25, 2)*k25)
fb = sp.expand(sum(g["phi"][0].coeff(v, 2*j)*et**(2*j)*xb2**(4 - j) for j in range(5)))
ok("unit ball: P_K(q)", k26/32*R(5, 2048)*q(zb**8*fb) - k25)
print(n, "identities, all formulas of the text agree with the exact computation")
# the final inequality for random polygons xi(eta) = min(a_i + s_i eta), |s_i| <= 1/sqrt3 (numerical, a test)
import numpy as np
fn = [None] + [sp.lambdify((tau, z, et), psi[i], "numpy") for i in range(1, 5)]
dfn = {(i, j): sp.lambdify((tau, z, et), sp.diff(psi[i], tau, j), "numpy") for i, j in ((2, 1), (3, 1), (2, 2))}
fS, fI = sp.lambdify((z, et), SS, "numpy"), sp.lambdify((z, et), II, "numpy"); L = [0] + [float(x) for x in g["L"][1:]]
ph = np.polynomial.Polynomial([float(g["phi"][0].coeff(v, j)) for j in range(9)]); dph = ph.deriv(); gx, gw = np.polynomial.legendre.leggauss(40)
rng = np.random.default_rng(1); worst = wl = 0; c3 = 1/np.sqrt(3)
for trial in range(2000):
    m = rng.integers(1, 6); sl = rng.uniform(-c3, c3, m)*(1 if trial % 2 else .999); ai = rng.uniform(1, 1 + rng.choice([.05, .3, 1.5]), m)
    X = lambda y: np.min(ai[:, None] + sl[:, None]*y, axis=0)
    ends = [max(-a/(s + np.sqrt(3)) for a, s in zip(ai, sl)), min(a/(np.sqrt(3) - s) for a, s in zip(ai, sl))]
    br = [ends[0], ends[1]] + [(ai[j] - ai[i])/(sl[i] - sl[j]) for i in range(m) for j in range(i) if sl[i] != sl[j]]
    br = np.array(sorted(b for b in br if ends[0] <= b <= ends[1])); e = np.concatenate([(a + b)/2 + (b - a)/2*gx for a, b in zip(br, br[1:])]); w = np.concatenate([(b - a)/2*gw for a, b in zip(br, br[1:])])
    x = X(e); i = np.argmin(ai[:, None] + sl[:, None]*e, axis=0); dx = sl[i]; zz = x*x - 3*e*e
    J = lambda f: float(np.sum(w*f)); S_, I_ = J(fS(zz, e)), J(fI(zz, e)); t0 = -I_/(2*S_); t1 = J(dfn[2, 1](t0, zz, e))/(2*S_)
    N = [0, J(fn[1](t0, zz, e)), J(fn[2](t0, zz, e)), J(fn[3](t0, zz, e)) + S_*t1**2, J(fn[4](t0, zz, e)) + J(dfn[3, 1](t0, zz, e))*t1 + J(dfn[2, 2](t0, zz, e))*t1**2/2]
    sg, ta = e/x, -dx; PA = J(x**8*zz**8*(ph(ta) - ph(sg) - dph(sg)*(ta - sg)))/2; om = x*dx + e; EE = J(x**6*zz**8*om**2/(1 + e*e/zz))
    worst = max(worst, sum(L[k]*N[k] for k in range(1, 5))/PA); wl = max(wl, 14*EE/PA)
print(f"     2000 random polygons: max of U sum L_k N_k/(P_K-A_K)(q) = {worst:.4f} (proof: 13.04/14 = {13.04/14:.4f}), max of 14 U E/(P_K-A_K)(q) = {wl:.4f}"); assert worst < 13.04/14 and wl <= 1
