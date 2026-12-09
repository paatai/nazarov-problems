"""Auditor 1 (v2): hypothesis (b) of Prop. K2 in the setting of Remark 8.11(b),(c).

mu = Unif(0,1) x Exp(1), C = {x2 >= h(x1)}, T1' = e^{-h}/s, D = T1 - id, T2 = x2 - h.
Phi(x1,lam) = (x1 + lam D, (1-lam) h),  |det DPhi| = (h + D h') + lam (h D' - D h')   (if positive),
rho(lam) = e^{-(1-lam) h} |det DPhi|,  rho'(lam) e^{(1-lam)h} = h |det DPhi| + (h D' - D h'),
which is affine in lam.  So (b) <=> V0 >= 0 and V1 >= 0, where
  V1 = T1' h (1+h) - h - D h'          (the criterion stated in Remark 8.11(c)),
  V0 = h (h + D h') + h D' - D h'  =  V1 + h (D h' - h D').
We (1) compute both minima for the four shapes of Remark 8.11(c) (sympy-checked derivative), and
(2) search for h with D h' >= 0 and min V1 >= 0 but min V0 < 0.
"""
import numpy as np
import sympy as sp

lam, h0, h1, D0, D1, x = sp.symbols("lam h hp D Dp x", real=True)
Phi1 = x + lam * sp.Function("Dfun")(x)
Phi2 = (1 - lam) * sp.Function("hfun")(x)
J = sp.Matrix([[sp.diff(Phi1, x), sp.diff(Phi1, lam)], [sp.diff(Phi2, x), sp.diff(Phi2, lam)]]).det()
subs = {sp.Derivative(sp.Function("Dfun")(x), x): D1, sp.Derivative(sp.Function("hfun")(x), x): h1,
        sp.Function("Dfun")(x): D0, sp.Function("hfun")(x): h0}
absdet = sp.expand(-J.subs(subs))
rho = sp.exp(-(1 - lam) * h0) * absdet
bracket = sp.simplify(sp.diff(rho, lam) * sp.exp((1 - lam) * h0))
print("|det DPhi| =", absdet)
print("rho'(lam) e^{(1-lam)h} =", sp.expand(bracket))
V1s = sp.expand(bracket.subs(lam, 1))
V0s = sp.expand(bracket.subs(lam, 0))
print("V1 =", V1s, "  [paper: T1' h(1+h) - h - D h' with T1' = 1 + D']")
print("V0 =", V0s)
print("V0 - V1 =", sp.factor(V0s - V1s))
ident = sp.simplify(V0s - ((1 + D1) * h0 ** 3 + (1 - h0) * V1s))
print("identity V0 = T1' h^3 + (1-h) V1 (T1' = 1 + D'):", "OK" if ident == 0 else f"FAILS ({ident})")
print("hence, with D h' >= 0: h <= 1 gives V0 >= T1' h^3 > 0 if V1 >= 0, and h >= 1 gives")
print("V0 = h(h-1+T1') + D h'(h-1) > 0; so (b) <=> V1 >= 0, as stated in Remark 8.11(c).")


def analyse(hf, hpf, n=200001):
    X = np.linspace(0, 1, n)
    H, Hp = hf(X), hpf(X)
    w = np.exp(-H)
    W = np.concatenate([[0], np.cumsum((w[1:] + w[:-1]) / 2 * np.diff(X))])
    s = W[-1]
    T1 = W / s
    T1p = w / s
    D = T1 - X
    Dp = T1p - 1
    V1 = T1p * H * (1 + H) - H - D * Hp
    V0 = H * (H + D * Hp) + H * Dp - D * Hp
    return s, V1.min(), V0.min(), (D * Hp).min(), X[np.argmin(V0)]


shapes = [
    ("0.3+1.2x", lambda x: 0.3 + 1.2 * x, lambda x: 1.2 + 0 * x),
    ("0.3+2|x-1/2|", lambda x: 0.3 + 2 * np.abs(x - 0.5), lambda x: 2 * np.sign(x - 0.5)),
    ("1.4-4(x-1/2)^2", lambda x: 1.4 - 4 * (x - 0.5) ** 2, lambda x: -8 * (x - 0.5)),
    ("0.1+2.5x", lambda x: 0.1 + 2.5 * x, lambda x: 2.5 + 0 * x),
]
print("\nshape            s          min V1     min V0     min D h'   argmin V0")
for name, hf, hpf in shapes:
    s, v1, v0, dh, am = analyse(hf, hpf)
    print(f"{name:15s} {s:.6f}  {v1:9.6f}  {v0:9.6f}  {dh:9.2e}  {am:.4f}")

print("\nsearch: h = c + a x (a>0, so D>=0, D h' >= 0), and h = c + a x^p")
found = []
for c in np.linspace(0.01, 3.0, 60):
    for a in np.linspace(0.05, 6.0, 60):
        for p in (1.0, 0.5, 2.0, 3.0):
            hf = lambda x, c=c, a=a, p=p: c + a * x ** p
            hpf = lambda x, a=a, p=p: a * p * np.maximum(x, 1e-300) ** (p - 1)
            s, v1, v0, dh, am = analyse(hf, hpf, n=4001)
            if dh >= -1e-12 and v1 >= 0 and v0 < 0:
                found.append((c, a, p, v1, v0, am))
print(f"configurations with D h' >= 0, min V1 >= 0 and min V0 < 0: {len(found)}")
for f in found[:8]:
    print("  c=%.3f a=%.3f p=%.1f  minV1=%.4f  minV0=%.4f at x=%.3f" % f)
if found:
    c, a, p = found[0][:3]
    s, v1, v0, dh, am = analyse(lambda x: c + a * x ** p, lambda x: a * p * np.maximum(x, 1e-300) ** (p - 1))
    print(f"recheck at n=200001: min V1 = {v1:.6f}, min V0 = {v0:.6f} at x = {am:.4f}")
