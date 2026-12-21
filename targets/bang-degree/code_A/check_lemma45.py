"""Numerical sanity check (evidence only) of Lemma 4.5 in constructor_A.md.

phi(x) = x / (x + s(1-x)) (Moebius map of [0,1] onto itself), s = 2/3, so phi'(0) = 1/s = 1.5 = kappa.
A(j) = j log(j+e), M_k = prod_{i<=k} A(i).
Psi(x) = kappa' * int_0^x exp(-nu u^2) du (x0 = 0), theta = Psi o phi^{-1}, f_j = a Re(i^{-j} exp(i lambda theta)), lambda = A(j).

For y = phi(x_c) we compute D^k exp(i lambda theta)(y) through the x-variable: d/dy = q(x) d/dx with
q = 1/phi' = (s + (1-s) x)^2 / s, a quadratic polynomial, so k applications cost O(k) each on Taylor coefficients.
Everything is scaled by lambda (x = x_c + w/lambda) to avoid overflow.

Output, for each j: E_eff = max_k [log Q_k - log G(k)] (the loss actually needed so that f_j is in C_A on the grid,
checked for k <= K), and R_j = (a_max j! b_j / M_j)^(1/j), a numerical lower bound for (W_j/M_j)^(1/j)
(valid only up to the grid sampling of the sup over y and the truncation k <= K).
"""
import math
import sys

import numpy as np

S = 2.0 / 3.0
KAPPA = 1.0 / S
KAPPA_P = 1.4
NU = 4.0


def A(i):
    return i * math.log(i + math.e)


def logM(k):
    return sum(math.log(A(i)) for i in range(1, k + 1))


def check_constraint(npts=2001):
    xs = np.linspace(0.0, 1.0, npts)
    phip = S / (S + (1 - S) * xs) ** 2
    psip = KAPPA_P * np.exp(-NU * xs ** 2)
    return float(np.max(psip / phip))


def exp_series(c, K):
    """Coefficients of exp(sum_{m>=1} c_m w^m) up to order K (c[0] ignored), complex."""
    g = np.zeros(K + 1, dtype=complex)
    g[0] = 1.0
    kc = np.arange(len(c)) * c
    nz = np.nonzero(np.abs(kc) > 1e-300)[0]
    kmax = int(nz.max()) if len(nz) else 0
    for n in range(1, K + 1):
        lo = 1
        hi = min(n, kmax)
        if hi >= lo:
            g[n] = np.dot(kc[lo:hi + 1], g[n - lo::-1][: hi - lo + 1]) / n
    return g


def scale(K):
    # w-variable scaling x = xc + (cs/lam) w keeps Taylor coefficients ~ cs^n/n! inside double range
    return max(K / math.e, 1.0)


def psi_increment_series(xc, lam, K):
    """lam*(Psi(xc + sig w) - Psi(xc)) as a w-series up to order K (index 0 = 0), sig = cs/lam."""
    sig = scale(K) / lam
    # Psi'(xc + sig w) = kappa' exp(-nu xc^2) exp(-2 nu xc sig w - nu sig^2 w^2)
    c = np.zeros(K + 1)
    c[1] = -2 * NU * xc * sig
    if K >= 2:
        c[2] = -NU * sig ** 2
    e = exp_series(c.astype(complex), K).real * KAPPA_P * math.exp(-NU * xc ** 2)
    # integrate: coefficient m of Psi(xc+sig w)-Psi(xc) is sig * e_{m-1} / m
    p = np.zeros(K + 1)
    m = np.arange(1, K + 1)
    p[1:] = sig * e[:K] / m
    return lam * p


def Dk_at_point(xc, lam, K):
    """returns array of |(D/lam)^k G(0)|, k=0..K, where D = d/dy and G = exp(i lam (theta - theta(y)))."""
    cs = scale(K)
    sig = cs / lam
    p = psi_increment_series(xc, lam, K)
    G = exp_series(1j * p, K)
    # d/dy = q(x) d/dx = (q / sig) d/dw, so D/lam = (q / cs) d/dw with q(xc + sig w) = (a0 + a1 w)^2 / S
    a0 = S + (1 - S) * xc
    a1 = (1 - S) * sig
    q0, q1, q2 = a0 * a0 / (S * cs), 2 * a0 * a1 / (S * cs), a1 * a1 / (S * cs)
    out = np.empty(K + 1)
    cur = G.copy()
    out[0] = abs(cur[0])
    for k in range(1, K + 1):
        n = len(cur) - 1
        H = cur[1:] * np.arange(1, n + 1)  # derivative, length n
        new = q0 * H
        new[1:] += q1 * H[:-1]
        new[2:] += q2 * H[:-2]
        cur = new
        out[k] = abs(cur[0])
    return out


def b_coeff(lam, j):
    """log(j! b_j / lam^j) where b_j = [s^j] exp(lam kappa' int_0^s e^{nu v^2} dv)."""
    K = j
    cs = scale(K)
    sig = cs / lam
    # series of lam*kappa' * int_0^{sig w} e^{nu v^2} dv in w
    c = np.zeros(K + 1)
    for n in range(0, K // 2 + 1):
        m = 2 * n + 1
        if m <= K:
            c[m] = math.exp(math.log(lam * KAPPA_P) + n * math.log(NU) + m * math.log(sig)
                            - math.lgamma(n + 1) - math.log(m))
    g = exp_series(c.astype(complex), K).real
    # g_j = b_j sig^j ; j! b_j / lam^j = j! g_j / cs^j
    return math.lgamma(j + 1) + math.log(g[j]) - j * math.log(cs)


def run(j, K_factor=4.0, npts=401):
    lam = A(j)
    K = int(K_factor * j)
    xs = np.linspace(0.0, 1.0, npts)
    Q = np.zeros(K + 1)
    for xc in xs:
        Q = np.maximum(Q, Dk_at_point(xc, lam, K))
    lM = np.array([logM(k) for k in range(K + 1)])
    logG = (lM - np.arange(K + 1) * math.log(lam)) - (lM[j] - j * math.log(lam))
    E_eff = float(np.max(np.log(Q) - logG))
    kstar = int(np.argmax(np.log(Q) - logG))
    lb = b_coeff(lam, j)  # log(j! b_j / lam^j) >= j log kappa'
    # R_j = (a_max j! b_j / M_j)^{1/j}, a_max = M_j lam^{-j} e^{-E_eff}
    R = math.exp((lb - E_eff) / j)
    return dict(j=j, lam=lam, K=K, E_eff=E_eff, kstar=kstar, E_over_j=E_eff / j,
                log_jbj_over_j=lb / j, R=R)


if __name__ == "__main__":
    print("max theta' on [0,1] =", check_constraint())
    js = [int(a) for a in sys.argv[1:]] or [10, 20, 40, 80, 120, 160]
    print("kappa =", KAPPA, " kappa' =", KAPPA_P, " nu =", NU)
    for j in js:
        r = run(j)
        print("j={j:4d} lam={lam:8.2f} K={K:4d} E_eff={E_eff:8.3f} (at k={kstar:4d}) E/j={E_over_j:6.3f} "
              "(j!b_j/lam^j)^(1/j)={x:6.4f}  R_j={R:6.4f}".format(x=math.exp(r['log_jbj_over_j']), **r))
        sys.stdout.flush()
