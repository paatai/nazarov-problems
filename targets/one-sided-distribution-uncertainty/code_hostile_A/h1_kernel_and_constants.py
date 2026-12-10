"""Hostile audit A, script h1: half-disc kernel and every elementary constant of Theorem M.

Checks (evidence only):
 1. Harmonic measure of D_U^+ = {|w|<U, Im w>0} at w=i, with k_U, a_U as in constructor_A.md section 2,
    tested on harmonic functions that are NOT odd under u -> -u (the constructor's tests Re w^3, Im w^2,
    Re 1/(w+3i) vanish by symmetry for any symmetric kernel).
 2. Kernel bounds: 0 <= k_U <= 1/(pi(1+u^2)), k_U >= (1/pi)(1/(1+u^2) - 1/U^2), a_U <= 8 sin(t)/(3 pi U) (U>=2).
 3. sup_s (2 pi eta s - B s^p) = c_p(B) eta^q and Lemma 2.3.
 4. b_2(p) = b_2(p'), max_p b_2(p) = pi at p=2 (so Prop. 1.1 (ii)+(iii) give C >= 2 pi, consistent with (i)).
 5. Remark 2.8 (half-plane constant) re-derived from Carleman's half-plane formula; ratio to b_2(p).
 6. Elementary bounds used in Steps 4a, 4b, 4c, 6, Prop. 1.2: MVT bound, concavity bound,
    int_0^pi sin(t) log(pi/(pi-t)) dt <= pi, r^(q-1)/(1+r^(2q)) <= 1, arctan u >= pi u/4 on [0,1],
    k_U(r^q) q r^(q-1) >= m_R(r), m_R non-increasing, the Step-6 lower bound.
 7. Remark 2.7 exact formulas: arc term of pi Re w is 0 for every U; ray term in closed form.
"""
import numpy as np
from scipy import integrate, optimize

PI = np.pi


def kU(u, U):
    return (1 / PI) * (1 / (1 + u * u) - U * U / (U ** 4 + u * u))


def aU(t, U):
    Y = 0.5 * (U - 1 / U)
    return Y * np.sin(t) / (PI * (np.cos(t) ** 2 + Y * Y))


def quad(f, a, b, pts=None):
    return integrate.quad(f, a, b, points=pts, limit=2000, epsabs=1e-13, epsrel=1e-13)[0]


def b2(p):
    q = p / (p - 1)
    return 2 * PI * np.sin(PI / q) / (p ** (1 / p) * q ** (1 / q))


def cp(p, B):
    q = p / (p - 1)
    return (p - 1) * (2 * PI / p) ** q * B ** (-1 / (p - 1))


print("1. Half-disc harmonic measure at w=i, asymmetric harmonic test functions")
w1 = 0.4 - 0.9j
w2 = -0.6 - 0.2j
tests = {
    "1": lambda w: 1.0 + 0 * np.real(w),
    "Im w": lambda w: np.imag(w),
    "Re w^2": lambda w: np.real(w * w),
    "Im (w-0.37)^3": lambda w: np.imag((w - 0.37) ** 3),
    "log|w-(0.4-0.9i)|": lambda w: np.log(np.abs(w - w1)),
    "Re 1/(w-(-0.6-0.2i))": lambda w: np.real(1 / (w - w2)),
    "Re exp((0.3+0.8i)w)": lambda w: np.real(np.exp((0.3 + 0.8j) * w)),
}
worst = 0.0
for U in [2.0, 7.5, 50.0, 1000.0]:
    for name, F in tests.items():
        if name.startswith("Re exp") and U > 50:
            continue
        pts = [p for p in [-1.0, 0.0, 1.0, 0.4, -0.6] if -U < p < U]
        val = quad(lambda u: F(u + 0j) * kU(u, U), -U, U, pts) + \
            quad(lambda t: F(U * np.exp(1j * t)) * aU(t, U), 0, PI, [PI / 2])
        exact = F(1j)
        err = abs(val - exact)
        scale = max(1.0, abs(exact))
        worst = max(worst, err / scale)
        print(f"   U={U:7.1f} {name:22s} quadrature={val: .15f} exact={exact: .15f} err={err:.1e}")
print(f"   worst relative error {worst:.1e}")

print("2. Kernel bounds")
bad = 0
for U in [2.0, 2.5, 10.0, 1e3, 1e6]:
    u = np.linspace(-U, U, 200001)
    k = kU(u, U)
    up = 1 / (PI * (1 + u * u))
    lo = (1 / PI) * (1 / (1 + u * u) - 1 / U ** 2)
    t = np.linspace(1e-9, PI - 1e-9, 200001)
    a = aU(t, U)
    ab = 8 * np.sin(t) / (3 * PI * U)
    ok = (k >= -1e-18).all() and (k <= up + 1e-15).all() and (k >= lo - 1e-15).all() and (a <= ab * (1 + 1e-12)).all()
    bad += (not ok)
    print(f"   U={U:9.1f}: min k={k.min():.2e}, max(k-1/(pi(1+u^2)))={np.max(k-up):.2e}, "
          f"min(k-lower)={np.min(k-lo):.2e}, max a_U/(8 sin/(3 pi U))={np.max(a/ab):.6f}")
print(f"   all kernel bounds hold: {bad == 0}  (ratio = 1 exactly at U = 2, tau = pi/2: the bound is sharp)")

print("3. c_p identity and Lemma 2.3")
w_id = 0.0
w_l23 = 0.0
for p in [1.05, 1.3, 1.5, 2.0, 3.0, 7.0, 25.0]:
    q = p / (p - 1)
    for B in [0.2, 1.0, 5.0]:
        for eta in [0.1, 1.0, 10.0]:
            s0 = (2 * PI * eta / (B * p)) ** (1 / (p - 1))
            res = optimize.minimize_scalar(lambda x: -(2 * PI * eta * s0 * np.exp(x) - B * (s0 * np.exp(x)) ** p),
                                           bounds=(-5, 5), method="bounded", options={"xatol": 1e-12})
            sup = -res.fun
            w_id = max(w_id, abs(sup - cp(p, B) * eta ** q) / (cp(p, B) * eta ** q))
        lhs = (cp(p, B) * np.sin(PI / q) ** q) ** (1 / q)
        w_l23 = max(w_l23, abs(lhs - b2(p) * B ** (-1 / p)) / lhs)
print(f"   max rel. error of sup identity: {w_id:.1e};  of Lemma 2.3: {w_l23:.1e}")

print("4. b_2 symmetry and maximum")
ps = np.concatenate([np.linspace(1.0005, 3, 400001), np.geomspace(3, 1e4, 20001)])
vals = b2(ps)
sym = np.max(np.abs(b2(ps) - b2(ps / (ps - 1))))
i = np.argmax(vals)
print(f"   max |b2(p)-b2(p')| = {sym:.1e};  max b2 = {vals[i]:.15f} at p = {ps[i]:.6f};  pi = {PI:.15f}")
print(f"   b2(1.25)={b2(1.25):.6f} b2(1.5)={b2(1.5):.6f} b2(2)={b2(2.0):.6f} b2(3)={b2(3.0):.6f} b2(10)={b2(10.0):.6f}")

print("5. Remark 2.8: half-plane threshold (Carleman's formula in C_+) versus b_2(p)")
for p in [1.25, 1.5, 2.0, 3.0, 5.0, 10.0]:
    q = p / (p - 1)
    Jq = quad(lambda th: np.sin(th) ** (q + 1), 0, PI)
    # Carleman in C_+: arc <= (c R^(q-1)/pi) J_q, axis <= -B' R^(q-1)/(pi (q^2-1)) + O(1)
    # contradiction iff B' > c (q^2-1) J_q; with c = c_p(B) this is B^(1/p) B'^(1/q) > (c_p(1)(q^2-1)J_q)^(1/q)
    derived = (cp(p, 1.0) * (q * q - 1) * Jq) ** (1 / q)
    stated = (2 * PI / p) * ((p - 1) * (q * q - 1) * Jq) ** (1 / q)
    Rb = 1e30
    axis_exact = ((Rb ** (q - 1) - 1) / (q - 1) - (Rb ** (q + 1) - 1) / ((q + 1) * Rb ** 2)) / Rb ** (q - 1)
    print(f"   p={p:5.2f}: stated={stated:.10f} derived={derived:.10f} ratio to b2={stated/b2(p):.4f};"
          f" int_1^R (x^-2-R^-2)x^q dx / R^(q-1) at R=1e30: {axis_exact:.6f} vs 2/(q^2-1)={2/(q*q-1):.6f}")

print("6. Elementary bounds")
q_list = [1.05, 1.25, 1.5, 2.0, 3.0, 6.0, 20.0]
mvt_bad = 0
for q in q_list:
    g = PI / q
    u = np.geomspace(1, 1e8, 4000)[:, None]
    eps = np.linspace(1e-6, 1, 50)[None, :]
    lhs = (u ** (1 / q) * np.sin(g) + eps) ** q
    rhs = u * np.sin(g) ** q + q * 2 ** (q - 1) * u ** (1 - 1 / q)
    mvt_bad += int(np.sum(lhs > rhs * (1 + 1e-12)))
print(f"   Step 4a MVT bound violations on grid: {mvt_bad}")
conc_bad = 0
for q in q_list:
    t = np.linspace(0, PI, 100001)
    conc_bad += int(np.sum(np.sin((PI - t) / q) < (PI - t) / PI * np.sin(PI / q) - 1e-15))
print(f"   Step 4b concavity bound violations: {conc_bad}")
I = quad(lambda t: np.sin(t) * np.log(PI / (PI - t)), 0, PI)
print(f"   int_0^pi sin(t) log(pi/(pi-t)) dt = {I:.12f} <= pi = {PI:.12f}: {I <= PI}")
mx = max(np.max(np.geomspace(1e-8, 1e8, 200001) ** (q - 1) / (1 + np.geomspace(1e-8, 1e8, 200001) ** (2 * q)))
         for q in q_list)
print(f"   max_r r^(q-1)/(1+r^(2q)) over q-list = {mx:.6f} <= 1")
u = np.linspace(0, 1, 100001)
print(f"   min_[0,1] (arctan u - pi u/4) = {np.min(np.arctan(u) - PI * u / 4):.2e} (>= 0, equality at 0 and 1)")
st6_bad = 0
for q in [1.05, 1.2, 1.5, 2.0, 3.5, 8.0]:
    for U in [1e2, 1e4, 1e8]:
        R = U ** (1 / q)
        r = np.geomspace(1, R, 20001)
        mR = (q / PI) * np.maximum(0, r ** (q - 1) * (1 / (1 + r ** (2 * q)) - 1 / R ** (2 * q)))
        lhs = kU(r ** q, U) * q * r ** (q - 1)
        # absolute tolerance: at r = R both sides vanish and k_U(U) evaluates to about -1e-20 in floating point
        st6_bad += int(np.sum(lhs < mR * (1 - 1e-12) - 1e-15)) + int(np.sum(np.diff(mR) > 1e-15))
        for t0 in [0.5, 1.0, 5.0]:
            r2 = max(2.0, 1 + t0)
            if R <= r2 * 4:
                continue
            val = quad(lambda x: (q / PI) * max(0.0, x ** (q - 1) * (1 / (1 + x ** (2 * q)) - 1 / R ** (2 * q)))
                       * (x - 1) ** q, 1 + t0, R, [r2, 10, 100, 1e3, 1e4, 1e5, 1e6])
            bound = (q / PI) * (np.log(R) - np.log(r2) - q / 2 - 1 - 1 / (2 * q))
            st6_bad += int(val < bound)
print(f"   Step 6: violations of k_U(r^q)qr^(q-1) >= m_R, of monotonicity, or of the integral bound: {st6_bad}")

print("7. Remark 2.7 (Gaussian): exact values")
for U in [2.0, 10.0, 1e3, 1e6]:
    arc = quad(lambda t: PI * U * np.cos(t) * aU(t, U), 0, PI, [PI / 2])
    ray = PI * quad(lambda u: u * kU(u, U), 0, U, [1.0])
    closed = 0.5 * np.log(1 + U * U) - 0.5 * U * U * np.log1p(1 / U ** 2)
    print(f"   U={U:9.1f}: arc={arc: .1e}  ray={ray:.12f}  closed form={closed:.12f}  ray-(log U-1/2)={ray-(np.log(U)-0.5): .2e}")
