# Curated by Paata Ivanisvili
# Numerical check of the slow-mode energies: for x_j = eps^2 U(eps j) (+ pi-mode correction
# (-1)^j eps^6 w(eps j), w = -U'^2/32), the exact functional H_A, A = (2-x)^4, divided by eps^11
# should tend to E(U) (without correction) and to F(U) = E(U) - (1/8) int U'^4 (with correction).
# All of H_A is evaluated with 60 significant digits (banded matrices stored by diagonals).
import numpy as np
import mpmath as mp
from effective_energy import parts, derivs
mp.mp.dps = 60

S = {0: 84, 1: -96, 2: -30, 3: 80, 4: -52, 5: 16, 6: -2}

def H_A(x, j0):
    # x: mpf array of x_j for j = j0..j0+len-1, zero outside. p_n = 1+x_{2n}/2, q_n = x_{2n+1}.
    M = 8
    jmin, jmax = j0, j0 + len(x) - 1
    nmin, nmax = (jmin - 1) // 2 - M, (jmax + 1) // 2 + M
    N = nmax - nmin + 1
    get = lambda j: x[j - j0] if jmin <= j <= jmax else mp.mpf(0)
    p = [1 + get(2 * n) / 2 for n in range(nmin, nmax + 2)]
    q = [get(2 * n + 1) for n in range(nmin, nmax + 1)]
    logs = mp.fsum(mp.log(v) for v in p[:-1])
    zero = mp.mpf(0)
    def J_times(T, p, q):
        # T: dict offset d -> list t_i = T[i, i+d]; returns J*T
        out = {}
        for d, t in T.items():
            for i in range(N):
                v = t[i]
                if v == 0:
                    continue
                for ii, c in ((i, q[i]), (i - 1, p[i]), (i + 1, p[i + 1])):
                    if 0 <= ii < N and c != 0:
                        dd = i + d - ii
                        out.setdefault(dd, [zero] * N)[ii] += c * v
        return out
    def traces(p, q):
        Tm = {0: [mp.mpf(2)] * N}
        T = {0: list(q), 1: [p[i + 1] if i + 1 < N else zero for i in range(N)],
             -1: [p[i] if i >= 1 else zero for i in range(N)]}
        tr = []
        for k in range(1, 7):
            tr.append(mp.fsum(T.get(0, [zero] * N)[k + 1:N - k - 1]))
            W = J_times(T, p, q)
            for d, t in Tm.items():
                w = W.setdefault(d, [zero] * N)
                for i in range(N):
                    w[i] -= t[i]
            Tm, T = T, W
        return tr
    p0 = [mp.mpf(1)] * (N + 1); q0 = [zero] * N
    a, b = traces(p, q), traces(p0, q0)
    return -S[0] * logs - mp.fsum(mp.mpf(S[k]) / k * (a[k - 1] - b[k - 1]) for k in range(1, 7)) / 2

if __name__ == "__main__":
    for A, s in [(1.0, 1.0), (-1.5, 1.2), (2.0, 0.8)]:
        U = lambda t: A * np.exp(-(t / s) ** 2 / 2) * np.cos(0.7 * t)
        L, n = 40.0, 2 ** 12
        t = np.linspace(-L / 2, L / 2, n, endpoint=False)
        E, F, N, _ = parts(U(t), L)
        D = derivs(U(t), L)
        for eps in [0.2, 0.1, 0.05]:
            R = int(12 * s / eps)
            j = np.arange(-R, R + 1)
            tj = eps * j
            u = U(tj)
            du = np.interp(tj, t, D[1])
            e = mp.mpf(eps)
            x0 = [e ** 2 * mp.mpf(v) for v in u]
            x1 = [a + (-1) ** int(jj) * e ** 6 * (-mp.mpf(d) ** 2 / 32) for a, jj, d in zip(x0, j, du)]
            h0, h1 = float(H_A(x0, -R) / e ** 11), float(H_A(x1, -R) / e ** 11)
            print(f"A={A} s={s} eps={eps}: H(slow)/eps^11={h0:.5f} vs E={E:.5f};  H(slow+pi)/eps^11={h1:.5f} vs F={F:.5f}")
