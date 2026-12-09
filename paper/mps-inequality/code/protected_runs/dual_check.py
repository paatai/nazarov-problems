"""Numerical check of the dual functions used in constructor_B.md (two-block theorem).

Lower block A subset [1, M] (integers), upper block theta + B, B subset [M+1, oo) (integers).
T^A = sum_j f_j g_j v_j  (MPS dual of A with cutoffs v_j = (1+z)/(1+z+delta_j) at z = -1, delta_j = eps^2 2^-j),
T^B = e_{-theta} S,  S = sum_j f_j g_j  (MPS dual of B with global ranks R(n) = |A| + r_B(n)).

Reported quantities
  supT  : max |T| on the grid (theory: <= 1/(1-exp(-eta)))
  diag  : max_n rank(n) |T^(-n) - u_n/rank(n)|   (theory: <= 4(eps + 3.414 eta) for T^A, 13.66 eta for S)
  leakA : sum_{n in B} |int_I e_{theta+n} T^A|  (theory: <= (1/pi)[1/eps^2 + 3.9 + 2 log(1+1/eps^2)], uniform in M)
  leakB : sum_{n in A} |int_I e_n T^B|           (theory: <= 0.842 + 37.5 eta)
  'nocut' rows: the same T^A without cutoffs (v_j = 1); theory predicts leakage growing like log M log(1+L/M).
Usage: nice -n 10 python dual_check.py   (writes dual_check.txt)
"""
import sys
import numpy as np
from scipy.signal import fftconvolve

NG = 2 ** 20
Z = np.exp(2j * np.pi * np.arange(NG) / NG)


def poly_from_coeffs(freqs, coeffs):
    c = np.zeros(NG, dtype=complex)
    np.add.at(c, np.asarray(freqs) % NG, coeffs)
    return np.fft.ifft(c) * NG


def coeffs_of(samples):
    return np.fft.fft(samples) / NG


def analytic_completion(u):
    c = coeffs_of(u)
    d = np.zeros(NG, dtype=complex)
    d[0] = c[0].real
    d[1:NG // 2] = 2 * c[1:NG // 2]
    return np.fft.ifft(d) * NG


def mps_dual(freqs, ranks, u, eta, eps=None):
    """sum_j f_j g_j v_j, f_j = sum_{rank in [2^j,2^{j+1})} (u/rank) z^{-freq}, g_j = exp(-eta sum_{r>j} h_r)."""
    freqs = np.asarray(freqs)
    ranks = np.asarray(ranks, dtype=float)
    blk = np.floor(np.log2(ranks)).astype(int)
    T = np.zeros(NG, dtype=complex)
    H = np.zeros(NG, dtype=complex)
    for j in sorted(set(blk), reverse=True):
        sel = blk == j
        fj = poly_from_coeffs(-freqs[sel], u[sel] / ranks[sel])
        g = np.exp(-eta * H)
        v = 1.0 if eps is None else (1 + Z) / (1 + Z + eps ** 2 * 2.0 ** (-j))
        T += fj * g * v
        H += analytic_completion(np.abs(fj))
    return T


def sinc_corr(Tc, shift, nmin, nmax):
    """X_n = sum_k Tc(k) sinc(shift + n + k) = int_I e_{shift+n} T, for n = nmin..nmax."""
    K = NG // 2 - 1
    ks = np.arange(-K, K + 1)
    a = Tc[ks % NG]
    L = nmax - nmin + 1
    m = np.arange(nmin - K, nmax + K + 1)
    b = np.sinc(shift + m)
    full = fftconvolve(b, a[::-1])
    return full[2 * K: 2 * K + L]


def lemma_R_check(rng, ntest=5):
    """int_I e_s h(e(t)) dt vs (sin pi s/pi) int_0^1 r^{s-1} h(-r) dr, h random analytic polynomial."""
    from scipy.integrate import quad
    out = []
    for _ in range(ntest):
        deg = int(rng.integers(3, 30))
        c = rng.normal(size=deg) + 1j * rng.normal(size=deg)
        s = float(rng.uniform(0.2, 6.0))
        hpoly = lambda x: np.polyval(c[::-1], x)
        lhs_re = quad(lambda t: (np.exp(2j * np.pi * s * t) * hpoly(np.exp(2j * np.pi * t))).real, -0.5, 0.5, limit=400)[0]
        lhs_im = quad(lambda t: (np.exp(2j * np.pi * s * t) * hpoly(np.exp(2j * np.pi * t))).imag, -0.5, 0.5, limit=400)[0]
        rhs_re = quad(lambda r: (r ** (s - 1) * hpoly(-r)).real, 0, 1, limit=400)[0]
        rhs_im = quad(lambda r: (r ** (s - 1) * hpoly(-r)).imag, 0, 1, limit=400)[0]
        lhs = lhs_re + 1j * lhs_im
        rhs = np.sin(np.pi * s) / np.pi * (rhs_re + 1j * rhs_im)
        out.append((deg, s, abs(lhs - rhs), abs(lhs)))
    return out


def run(A, B, theta, eta, eps, rng, log):
    A = np.array(sorted(set(A)))
    B = np.array(sorted(set(B)))
    a, b = len(A), len(B)
    rA = np.arange(1, a + 1)
    R = a + np.arange(1, b + 1)
    uA = np.exp(2j * np.pi * rng.random(a))
    uB = np.exp(2j * np.pi * rng.random(b))
    row = [f"M={A.max():5d} |A|={a:5d} |B|={b:5d} span(B)={B.max()-A.max():6d} theta={theta:.2f}"]
    for label, e in (("cut", eps), ("nocut", None)):
        TA = mps_dual(A, rA, uA, eta, e)
        TAc = coeffs_of(TA)
        diag = np.max(rA * np.abs(TAc[(-A) % NG] - uA / rA))
        X = sinc_corr(TAc, theta, B.min(), B.max())
        leak = np.sum(np.abs(X[B - B.min()]))
        row.append(f"T^A[{label}]: sup={np.max(np.abs(TA)):.3f} diag={diag:.3f} leakA={leak:.4f}")
    S = mps_dual(B, R, uB, eta, None)
    Sc = coeffs_of(S)
    diagB = np.max(R * np.abs(Sc[(-B) % NG] - uB / R))
    Y = sinc_corr(Sc, -theta, A.min(), A.max())
    leakB = np.sum(np.abs(Y[A - A.min()]))
    row.append(f"T^B: sup={np.max(np.abs(S)):.3f} diag={diagB:.3f} leakB={leakB:.4f}")
    msg = "\n    ".join(row)
    print(msg); log.write(msg + "\n"); log.flush()


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    eta, eps = 0.03, 0.25
    with open("dual_check.txt", "w") as log:
        log.write(f"NG={NG} eta={eta} eps={eps}; u_n random unimodular\n")
        for (deg, s, err, mag) in lemma_R_check(rng):
            m = f"Lemma R check: deg={deg} s={s:.3f} |lhs-rhs|={err:.2e} |lhs|={mag:.3e}"
            print(m); log.write(m + "\n")
        log.write("== full blocks A=[1,M], B=[M+1,M+L] ==\n")
        for M in (32, 128, 512, 2048):
            for L in (M, 4 * M):
                run(range(1, M + 1), range(M + 1, M + L + 1), 0.5, eta, eps, rng, log)
        log.write("== sparse random blocks ==\n")
        for M in (256, 2048):
            A = np.append(np.unique(rng.integers(1, M + 1, size=M // 3)), M)
            B = np.unique(rng.integers(M + 1, 4 * M, size=M))
            run(A, B, 0.25, eta, eps, rng, log)
        log.write("== theta dependence, A=[1,1024], B=[1025,3072] ==\n")
        for th in (0.05, 0.25, 0.75, 0.95):
            run(range(1, 1025), range(1025, 3073), th, eta, eps, rng, log)
        log.write("== small A, long B (A=[1,16], B=[17,16+L]) ==\n")
        for L in (64, 1024, 8192):
            run(range(1, 17), range(17, 17 + L), 0.5, eta, eps, rng, log)
