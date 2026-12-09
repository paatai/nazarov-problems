"""Hostile audit B, item 3: symbolic check of the share identities of Theorem R (constructor_B.md 3.1)
and of the self-similarity / perspective identities of 1 and 3.4."""
import sympy as sp

s, t, u, m, v, Gm, Gp = sp.symbols('s t u m v Gamma_m Gamma_p', real=True)

# definitions: Gamma^- = u - s t, Gamma^+ = v - s(1-t), u + m + v = 1
defs = {Gm: u - s*t, Gp: v - s*(1 - t)}
vsub = {v: 1 - u - m}

def chk(name, expr):
    e = sp.simplify(sp.expand(expr.subs(defs).subs(vsub)))
    print(f"{name:55s} -> {e}")
    return e == 0

ok = True
# bookkeeping
ok &= chk("Gamma^- + m + Gamma^+ - (1-s)", Gm + m + Gp - (1 - s))
# Case L (3.2): (1-s)(m+v) - m = (1-s)v - s m = -s(1-s)t + s Gamma^- + Gamma^+ = s(u-t) + Gamma^+
ok &= chk("L: (1-s)(m+v)-m - ((1-s)v - s m)", (1 - s)*(m + v) - m - ((1 - s)*v - s*m))
ok &= chk("L: (1-s)v - s m - (-s(1-s)t + s G- + G+)", (1 - s)*v - s*m - (-s*(1 - s)*t + s*Gm + Gp))
ok &= chk("L: (1-s)v - s m - (s(u-t) + G+)", (1 - s)*v - s*m - (s*(u - t) + Gp))
# Case R (3.3): (1-s)(u+m) - m = (1-s)u - s m = s(t-(1-v)) + Gamma^-
ok &= chk("R: (1-s)(u+m)-m - ((1-s)u - s m)", (1 - s)*(u + m) - m - ((1 - s)*u - s*m))
ok &= chk("R: (1-s)u - s m - (s(t-(1-v)) + G-)", (1 - s)*u - s*m - (s*(t - (1 - v)) + Gm))
# Case I: J^- has W = t, w = t - u : (1-s)t - w = Gamma^- ; J^+ has W = 1-t, w = 1-t-v : (1-s)(1-t) - w = Gamma^+
ok &= chk("I-: (1-s)t - (t-u) - G-", (1 - s)*t - (t - u) - Gm)
ok &= chk("I+: (1-s)(1-t) - (1-t-v) - G+", (1 - s)*(1 - t) - (1 - t - v) - Gp)
ok &= chk("I: w- + w+ - m", (t - u) + (1 - t - v) - m)
print("all share identities hold:", ok)

# Equality analysis (3.3): zero slack forces
#  L: s(u-t)+G+ = 0 with u>=t, G+>=0  => t=u, G+=0 ; R: t=1-v, G-=0 ; I: G-=G+=0.  (pure sign argument)

# model identities
k, eta, xi, d = sp.symbols('kappa eta xi delta', positive=True)
S = lambda z: (1 - k*z)**(1/k)
lhs = (1 - k*(eta + (1 - k*eta)*xi))
rhs = (1 - k*eta)*(1 - k*xi)
print("self-similarity base identity:", sp.simplify(sp.expand(lhs - rhs)) == 0)
# (M2): phi(S(xi)) = S(delta xi), phi(w) = (delta w^k + 1 - delta)^(1/k): compare k-th powers
print("(M2) on k-th powers:", sp.simplify(d*(1 - k*xi) + 1 - d - (1 - k*d*xi)) == 0)
# 3.4: W*nu((0, delta xi0)) with W = S(eta_y), xi0 = (eta0-eta_y)/(1-k eta_y) equals nu((eta_y, eta_y + delta(eta0-eta_y)))
ey, e0 = sp.symbols('eta_y eta_0', positive=True)
xi0 = (e0 - ey)/(1 - k*ey)
# S(ey)*S(delta xi0) should equal S(ey + delta (e0-ey)); compare k-th powers
print("3.4 global-coordinate identity (k-th powers):",
      sp.simplify(sp.expand((1 - k*ey)*(1 - k*d*xi0) - (1 - k*(ey + d*(e0 - ey))))) == 0)
# T_- = T_+ o R with R(eta) = S^{-1}(1 - S(eta)) is a nu-preserving decreasing involution: check numerically for a few kappa
import mpmath as mp
for kk in [-1.5, -0.3, 0.25, 0.7]:
    Sf = lambda z: (1 - kk*z)**(1/kk)
    Sinv = lambda w: (1 - w**kk)/kk
    R = lambda z: Sinv(1 - Sf(z))
    for z in [0.1, 0.5, 1.0]:
        if kk > 0 and z >= 1/kk:
            continue
        assert abs(R(R(z)) - z) < 1e-12
print("R is an involution (numerical spot checks): True")
