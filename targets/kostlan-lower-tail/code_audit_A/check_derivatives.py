"""Hostile audit A: Lemma 7.2 and Corollary 8.2 of constructor_A.md with EXACT Taylor coefficients.  [numerical] evidence only.

Curated by Paata Ivanisvili.

For a unit c, a line x(t) through x(0) and z sampled from the tilted law |phi_c|^2 dgamma, the t-derivatives at 0 of
Xi_{x(t)}(z) / phi_c(z), Xi in {phi, Psi, Phi}, are computed exactly by truncated power-series ("jet") arithmetic in t up to
order 3 (no finite differences).  Then  || d^k/dt^k Xi_{x(t)} ||_H^2 = E_tilted | d^k/dt^k (Xi_{x(t)}/phi_c) |^2.

(D1) Centred chart (Lemma 7.2): x(t) = c + t a/sqrt(n), a ⊥ c unit.  By O(m+1)-invariance (Lemma 6.4) the value does not depend on
     the direction a, and by Banach's theorem on symmetric forms the mixed derivatives are bounded by the diagonal ones.
     Sampler validation: for the full kernel the exact value is k! n(n-1)...(n-k+1)/n^k.
(D2) Support claim: every derivative of order k>=1 of Phi vanishes on {kappa_c < 1}  (checked sample-wise, exact zeros).
(D3) Face chart (Corollary 8.2): x(t) = y_i((u0 + t e)/sqrt n) for u0 at the centre, at an edge midpoint and at a corner of
     [-sqrt n, sqrt n]^m, several unit directions e; this is the variance of the k-th directional derivative of G_r^{(i)} at u0.
     For f the exact value is also computed from the covariance kernel by jets (independent check of the sampler).

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 check_derivatives.py
"""
import math
import numpy as np

from common import top_eigvec, sample_tilted

K = 3  # jet order
rng = np.random.default_rng(5150)


# ---------- jet arithmetic: arrays (..., K+1) of Taylor coefficients f^(k)(0)/k! ----------
def jmul(a, b):
    c = np.zeros(np.broadcast(a, b).shape, dtype=np.result_type(a, b))
    for k in range(K + 1):
        for i in range(k + 1):
            c[..., k] += a[..., i] * b[..., k - i]
    return c


def jrecip(a):
    b = np.zeros_like(a)
    b[..., 0] = 1.0 / a[..., 0]
    for k in range(1, K + 1):
        s = 0
        for i in range(1, k + 1):
            s = s + a[..., i] * b[..., k - i]
        b[..., k] = -s / a[..., 0]
    return b


def jexp(a):
    e = np.zeros_like(a)
    e[..., 0] = np.exp(a[..., 0])
    for k in range(1, K + 1):
        s = 0
        for i in range(1, k + 1):
            s = s + i * a[..., i] * e[..., k - i]
        e[..., k] = s / k
    return e


def jlog(a):
    l = np.zeros_like(a)
    l[..., 0] = np.log(a[..., 0])
    for k in range(1, K + 1):
        s = 0
        for i in range(1, k):
            s = s + i * l[..., i] * a[..., k - i]
        l[..., k] = (a[..., k] - s / k) / a[..., 0]
    return l


def jconst(v, shape=()):
    out = np.zeros(shape + (K + 1,))
    out[..., 0] = v
    return out


def jaffine(a, alpha, beta):
    """jet of alpha + beta * a (the constant alpha enters the 0-th coefficient only)."""
    out = beta * a
    out[..., 0] = out[..., 0] + alpha
    return out


def jh(u):
    """jet of h(u) = exp(-1/u) (u>0), 0 (u<=0); flat at 0."""
    out = np.zeros_like(u)
    pos = u[..., 0] > 0
    if np.any(pos):
        out[pos] = jexp(-jrecip(u[pos]))
    return out


def jchi(kap):
    A = jh(jaffine(kap, 4.0 / 3.0, -1.0 / 3.0))
    B = jh(jaffine(kap, -1.0 / 3.0, 1.0 / 3.0))
    return jmul(A, jrecip(A + B))


def jbinom_pow(Bc, n):
    """jet of (1 + t*Bc)^n, Bc complex array (...,)."""
    out = np.zeros(Bc.shape + (K + 1,), dtype=complex)
    coef = 1.0
    for k in range(K + 1):
        out[..., k] = coef * Bc ** k
        coef = coef * (n - k) / (k + 1)
    return out


def line_jets(z, c, x0, e, n, r, ell, normalize=True):
    """Jets in t of Xi_{x(t)}(z)/phi_c(z) for x(t) = (x0 + t e)/|x0 + t e| (normalize=True) or x(t) = x0 + t e
    (normalize=False, the ambient derivative of Lemma 7.2), Xi = phi, Psi, Phi.
    x0, e real vectors with x0 a positive multiple of the unit vector c used for the tilt."""
    if normalize:
        # (x0 + t e)/|x0 + t e| = (c + t e/|x0|)/|c + t e/|x0||: rescale to avoid |x0|^n overflow
        s0 = float(np.linalg.norm(x0))
        x0, e = c, e / s0
    N = z.shape[0]
    cz = z.conj() @ c            # c . conj z  (= conj w)
    x0z = z.conj() @ x0
    ez = z.conj() @ e
    # (x(t).conj z / c.conj z)^n with x(t) = x0 + t e (unnormalised), = (x0z/cz)^n (1 + t ez/x0z)^n
    lead = (x0z / cz) ** n
    P = jbinom_pow(ez / x0z, n) * lead[:, None]
    # |x0 + t e|^{-n} = exp(-(n/2) log(|x0|^2 + 2 t x0.e + t^2 |e|^2))
    q = jconst(float(x0 @ x0), (N,))
    q[:, 1] = 2 * float(x0 @ e)
    q[:, 2] = float(e @ e)
    if normalize:
        norm_jet = jexp(-(n / 2.0) * jlog(q))
        phi_ratio = jmul(P, norm_jet.astype(complex))
    else:
        phi_ratio = P
    # kappa(t) = (n/r^2)(1 - (x(t).ell)^2/|x(t)|^2)
    p0 = ell @ x0
    p1 = ell @ e
    num = np.zeros((N, K + 1))
    num[:, 0] = p0 ** 2
    num[:, 1] = 2 * p0 * p1
    num[:, 2] = p1 ** 2
    qq = jmul(num, jrecip(q))
    kap = jaffine(qq, n / r ** 2, -n / r ** 2)
    ch = jchi(kap)
    Psi = jmul(phi_ratio, ch.astype(complex))
    Phi = phi_ratio - Psi
    return phi_ratio, Psi, Phi, kap[:, 0]


def var_from_jet(J, k):
    return np.mean(np.abs(math.factorial(k) * J[:, k]) ** 2)


def D1_D2(N=200000):
    print("(D1) centred chart, k=0..3.  amb: Lemma 7.2 ambient V_k = ||n^{-k/2} d_a^k Xi_x|_{x=c}||^2 (full kernel exact k! n_(k)/n^k);")
    print("     chart: Corollary 7.3 V_k = Var d_1^k g^{c,O}(0) (full kernel exact value from the covariance kernel)")
    worst_support = 0.0
    for m in (2, 3, 5):
        d = m + 1
        c = np.zeros(d); c[0] = 1.0
        a = np.zeros(d); a[1] = 1.0
        for n in (12, 30, 300, 3000, 100000):
            z, w, zeta = sample_tilted(rng, n, c, N)
            ell, _ = top_eigvec(z)
            rows = []
            for normalize in (False, True):
                for r in (1.0, 2.0, 3.0, 4.0):
                    phi, Psi, Phi, kap0 = line_jets(z, c, c, a / math.sqrt(n), n, r, ell, normalize=normalize)
                    if r == 1.0:
                        full = [var_from_jet(phi, k) for k in range(K + 1)]
                        if normalize:
                            exact = [kernel_exact_var(n, c, a / math.sqrt(n), k) for k in range(K + 1)]
                        else:
                            exact = [math.factorial(k) * np.prod([(n - i) / n for i in range(k)]) for k in range(K + 1)]
                        psi1 = [var_from_jet(Psi, k) for k in range(K + 1)]
                        tag = "chart" if normalize else "amb  "
                        print(f"  m={m} n={n:6d} {tag}: full V_k = " + ", ".join(f"{v:.3f}" for v in full)
                              + "  (exact " + ", ".join(f"{v:.3f}" for v in exact) + ");  Psi(r=1) V_k = "
                              + ", ".join(f"{v:.3f}" for v in psi1))
                    vPhi = [var_from_jet(Phi, k) for k in range(K + 1)]
                    small = kap0 < 1.0
                    if np.any(small):
                        worst_support = max(worst_support, float(np.max(np.abs(Phi[small, :]))))
                    rows.append((normalize, r, vPhi))
            for normalize, r, vPhi in rows:
                tag = "chart" if normalize else "amb  "
                print(f"      {tag} Phi r={r}: V_0..V_3 = " + "  ".join(f"{v:.2e}" for v in vPhi)
                      + f"   e^(-r^2/32)={math.exp(-r * r / 32):.3f}")
    print(f"(D2) max |jet coefficient of Phi| over samples with kappa_c < 1: {worst_support:.3e}  (claim: exactly 0)")


def face_points(m, n):
    s = math.sqrt(n)
    pts = {"centre": np.zeros(m), "edge-mid": np.r_[s, np.zeros(m - 1)], "corner": s * np.ones(m),
           "near-corner": 0.9 * s * np.ones(m)}
    return pts


def kernel_exact_var(n, x0, e, k):
    """Exact Var of d^k/dt^k f(x(t)) at t=0 for x(t) = (x0+te)/|x0+te|, from the kernel K(s,t) = (x(s).x(t))^n.
    Uses a 2-variable expansion: coefficient of s^k t^k of K times (k!)^2."""
    # K(s,t) = ((x0+se).(x0+te))^n / (|x0+se| |x0+te|)^n ; expand with 1D jets in s and t separately by sampling a grid
    # exact via polynomial algebra in two variables up to degree k each.
    deg = K
    s0 = float(np.linalg.norm(x0))
    x0, e = x0 / s0, e / s0          # same normalised curve; avoids overflow of |x0|^n
    # numerator g(s,t) = A + B s + B t + C s t, with A=|x0|^2=1, B=x0.e, C=|e|^2
    A, B, C = float(x0 @ x0), float(x0 @ e), float(e @ e)
    # coefficients of g^n as 2D array up to degree deg in each variable: g = A(1 + u), u = (B s + B t + C s t)/A
    U = np.zeros((deg + 1, deg + 1)); U[1, 0] = B / A; U[0, 1] = B / A
    U[1, 1] = C / A

    def mul2(P, Q):
        R = np.zeros((deg + 1, deg + 1))
        for i in range(deg + 1):
            for j in range(deg + 1):
                if P[i, j] == 0:
                    continue
                R[i:, j:] += P[i, j] * Q[:deg + 1 - i, :deg + 1 - j]
        return R
    # log K(s,t) = n log(1+u) - (n/2) log(1 + 2Bs + Cs^2) - (n/2) log(1 + 2Bt + Ct^2)  (A = 1); computed as a 2D series
    # and exponentiated, which avoids the catastrophic cancellation of the binomial expansion for large n.
    Lg = np.zeros((deg + 1, deg + 1))
    Uj = np.zeros((deg + 1, deg + 1)); Uj[0, 0] = 1.0
    for j in range(1, 2 * deg + 1):
        Uj = mul2(Uj, U)
        Lg += ((-1) ** (j + 1) / j) * Uj
    q = np.zeros(K + 1); q[0] = A; q[1] = 2 * B; q[2] = C
    lq = jlog(q[None, :])[0][:deg + 1]
    Ls = np.zeros((deg + 1, deg + 1)); Ls[:, 0] = lq
    Lt = np.zeros((deg + 1, deg + 1)); Lt[0, :] = lq
    L = n * Lg - (n / 2.0) * (Ls + Lt)
    L[0, 0] = 0.0
    Kst = np.zeros((deg + 1, deg + 1)); Kst[0, 0] = 1.0
    Lj = np.zeros((deg + 1, deg + 1)); Lj[0, 0] = 1.0
    for j in range(1, 2 * deg + 1):
        Lj = mul2(Lj, L) / j
        Kst += Lj
    return (math.factorial(k) ** 2) * Kst[k, k]


def D3(N=200000):
    print("(D3) face charts: variance of the k-th directional derivative of g^{(i)}(u) = g(y_i(u/sqrt n)) at u0, k=0..3")
    for m in (2, 3):
        d = m + 1
        ei = np.zeros(d); ei[0] = 1.0
        dirs = [np.r_[1.0, np.zeros(m - 1)], np.ones(m) / math.sqrt(m), np.r_[1.0, -1.0, np.zeros(m - 2)] / math.sqrt(2)]
        for n in (12, 300, 100000):
            for name, u0 in face_points(m, n).items():
                x0 = ei + np.r_[0.0, u0 / math.sqrt(n)]
                c = x0 / np.linalg.norm(x0)
                z, w, zeta = sample_tilted(rng, n, c, N)
                ell, _ = top_eigvec(z)
                worst_f = worst_G2 = worst_G3 = 0.0
                maxrel = 0.0
                for e_m in dirs:
                    e = np.r_[0.0, e_m] / math.sqrt(n)
                    phi, Psi, Phi, kap0 = line_jets(z, c, x0, e, n, 2.0, ell)
                    _, _, Phi3, _ = line_jets(z, c, x0, e, n, 3.0, ell)
                    for k in range(K + 1):
                        vf = var_from_jet(phi, k)
                        ex = kernel_exact_var(n, x0, e, k)
                        maxrel = max(maxrel, abs(vf - ex) / max(ex, 1e-12))
                        worst_f = max(worst_f, ex)
                        worst_G2 = max(worst_G2, var_from_jet(Phi, k))
                        worst_G3 = max(worst_G3, var_from_jet(Phi3, k))
                print(f"  m={m} n={n:6d} {name:11s}: max_k,e Var d^k f^(i) = {worst_f:6.2f} (MC vs exact kernel: rel.err {maxrel:.3f});"
                      f"  max Var d^k G_r^(i): r=2 {worst_G2:.2e}, r=3 {worst_G3:.2e}")


if __name__ == "__main__":
    D1_D2()
    D3()
