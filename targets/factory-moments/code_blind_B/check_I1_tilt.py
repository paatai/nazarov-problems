"""I1 (tilt inequality), evidence only.

For random exactly computable factories, random x0 and random mean-zero discrete mu
(variance s2), check the chain

  |int f(x_v) dmu - f(x0)|  <=  E[(1 - M_N)_+]  <=  E[1 - exp(-N s2/8)]
                            <=  min_n { P(N>n) + (s2/8) E[N 1{N<=n}] }

where M_k = int exp(v S_k - k Lambda(v)) dmu(v).  Also check the change-of-measure
identity  int f(x_v) dmu - f(x0) = E_{x0}[Y (M_N - 1)]  on the fair-stop family
(where P_p(N > K) <= 2^-K for every p, so truncation is negligible).
"""
import numpy as np
from factories import random_factory, x_shift, Lam, MarkovFactory

rng = np.random.default_rng(20261221)


def random_mu(rng, vmax=None):
    m = int(rng.choice([2, 2, 3, 5, 10]))
    scale = 10 ** rng.uniform(-2, 1)
    v = rng.standard_normal(m) * scale
    if rng.random() < 0.3:
        v *= rng.pareto(2.5, m) + 1
    w = rng.dirichlet(np.ones(m))
    v = v - (w * v).sum()
    if vmax is not None:
        c = np.abs(v).max() / vmax
        if c > 1:
            v = v / c
    s2 = float((w * v * v).sum())
    return v, w, s2


def tilt_quantities(fac, x0, v, w, s2, P, tail):
    K = P.shape[0] - 1
    k = np.arange(K + 1)[:, None]
    s = np.arange(P.shape[1])[None, :]
    lam = Lam(x0, v)
    # M[k, s] = sum_i w_i exp(v_i s - k Lam(v_i))
    expo = v[None, None, :] * s[..., None] - k[..., None] * lam[None, None, :]
    expo = np.minimum(expo, 700)
    M = (w[None, None, :] * np.exp(expo)).sum(axis=2)
    PY = P.sum(axis=2)
    T1 = float((PY * np.clip(1 - M, 0, None)).sum()) + tail
    pN = PY.sum(axis=1)
    T2 = float((pN * (1 - np.exp(-np.arange(K + 1) * s2 / 8))).sum()) + tail
    tailN = 1 - np.cumsum(pN)  # P(N > n), n = 0..K
    tailN = np.clip(tailN, 0, None) + tail
    ENle = np.cumsum(np.arange(K + 1) * pN)  # E[N 1{N <= n}]
    RHS = float((tailN + s2 / 8 * ENle).min())
    ident = float((P[:, :, 1] * (M - 1)).sum())
    return T1, T2, RHS, ident


def main():
    worst = {"LHS/T1": 0, "T1/T2": 0, "T2/RHS": 0, "LHS/RHS": 0}
    viol = 0
    ntests = 0
    for trial in range(400):
        fac, name = random_factory(rng)
        x0 = rng.uniform(0.05, 0.95)
        P, tail = fac.joint_law(x0)
        if tail > 1e-12:
            continue
        f0 = fac.f(x0)[0]
        for _ in range(8):
            v, w, s2 = random_mu(rng, vmax=40)
            LHS = abs(float((w * fac.f(x_shift(x0, v))).sum()) - f0)
            T1, T2, RHS, _ = tilt_quantities(fac, x0, v, w, s2, P, tail)
            ntests += 1
            tol = 1e-10
            if not (LHS <= T1 + tol and T1 <= T2 + tol and T2 <= RHS + tol):
                viol += 1
                print("VIOLATION", name, x0, v, w, LHS, T1, T2, RHS)
            for key, (a, b) in {"LHS/T1": (LHS, T1), "T1/T2": (T1, T2), "T2/RHS": (T2, RHS),
                                "LHS/RHS": (LHS, RHS)}.items():
                if b > 1e-12:
                    worst[key] = max(worst[key], a / b)
    print(f"I1 chain checked on {ntests} (factory, x0, mu) triples; violations: {viol}")
    for k, val in worst.items():
        print(f"  max ratio {k:8s} = {val:.4f}")

    # identity check on the fair-stop family (truncation tail <= 2^-K under every p)
    maxdiff = 0.0
    for trial in range(150):
        fac = MarkovFactory(int(rng.integers(1, 6)), rng, fair_stop=True)
        x0 = rng.uniform(0.02, 0.98)
        P, tail = fac.joint_law(x0, Kmax=200, tol=1e-300)
        f0 = fac.f(x0)[0]
        for _ in range(5):
            v, w, s2 = random_mu(rng, vmax=6)
            signed = float((w * fac.f(x_shift(x0, v))).sum()) - f0
            _, _, _, ident = tilt_quantities(fac, x0, v, w, s2, P, tail)
            maxdiff = max(maxdiff, abs(signed - ident))
    print(f"identity  int f(x_v)dmu - f(x0) = E[Y(M_N-1)]  (fair-stop family, 750 cases): max |diff| = {maxdiff:.2e}")

    # sharpness illustration: f(p) = p (N = 1), symmetric two-point mu at x0 near the inflection
    from factories import FixedN
    fac = FixedN(1, [0.0, 1.0])
    best = 0
    for x0 in np.linspace(0.01, 0.99, 99):
        for t in np.geomspace(1e-3, 30, 200):
            for s in np.geomspace(1e-3, 30, 50):
                v = np.array([-s, t]); w = np.array([t, s]) / (s + t); s2 = s * t
                LHS = abs(float((w * fac.f(x_shift(x0, v))).sum()) - fac.f(x0)[0])
                best = max(best, LHS / min(1.0, s2 / 8))
    print(f"f(p)=p, two-point mu: max LHS / min(1, s2/8) = {best:.4f} (I1 asserts <= 1)")


if __name__ == "__main__":
    main()
