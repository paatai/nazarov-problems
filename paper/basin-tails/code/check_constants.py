"""Evidence only: re-evaluates the numerical constants used in Lemmas 3.2, 3.3 and 4.1 of the paper.

Part A follows the arithmetic chain of each proof. Every quantity is computed from its exact formula for all
N = 100..2000 and for log-spaced N up to 10^7, and compared with the constant stated in the paper; the worst
case over the tested N is printed. (The proofs use monotonicity in N; here we only test.)

Part B is a pointwise grid check of every sign condition of Lemma 3.3: model value (h = 0) minus the worst-case
perturbation bound at that point, with |h| <= eps and |h'(z)| <= eps/(1-|z|) (Cauchy on D(z, 1-|z|)), and, in the
box, |E'(v)| <= 4 max_{|u-v|=1/4} |E(u)| with the maximum taken over 64 points of the circle.
All quantities are normalised by r^(N+1) (or r^N), so no underflow occurs for large N.

Notation as in the paper: r = 1/2, c = 1 - r^2 = 3/4, ell = log(c/N) = log(3/(4N)), Delta = the disc |v| <= 1,
D_0 = the disc |z| <= 1/4, m = the truncation index and Lambda = log(2(m+1)/eps') of Lemma 4.1.
"""
import numpy as np
from math import log, exp, cos, sin, e, pi, lgamma

r, c = 0.5, 0.75
NS = list(range(100, 2001)) + [int(round(10 ** t)) for t in np.arange(3.4, 7.01, 0.2)]


def lf(m):
    return lgamma(m + 1)


def part_a():
    rows = []

    def chk(name, values, bound, kind):
        worst = max(values) if kind == '<=' else min(values)
        ok = worst <= bound if kind == '<=' else worst >= bound
        rows.append((name, kind, bound, worst, ok))

    zeta4 = pi ** 4 / 90
    tail = 2 * zeta4 / ((2 * pi) ** 4 * (1 - (2 * pi) ** -2))
    chk('Bernoulli tail sum_{k>=2} 2 zeta(2k)/(2pi)^{2k}', [tail], 0.00143, '<=')
    chk('Re beta >= 1 - 1/2 - 1/12 - tail', [1 - 0.5 - 1 / 12 - tail], 0.415, '>=')
    chk('|beta| <= 1 + 1/2 + 1/12 + tail', [1 + 0.5 + 1 / 12 + tail], 1.585, '<=')
    chk('Cauchy factor 1/0.49', [1 / 0.49], 2.05, '<=')
    chk('0.51 * 2.05', [0.51 * 2.05], 1.05, '<=')
    chk('r e^{1/N}', [r * exp(1 / N) for N in NS], 0.51, '<=')
    chk('ell = log(c/N)', [log(c / N) for N in NS], -4.89, '<=')
    chk('rho_1 = r e^{(ell-1)/N} (> 1/4)', [r * exp((log(c / N) - 1) / N) for N in NS], 0.47, '>=')

    # Lemma 3.2 (i): box Q' = [ell - 5/4, ell + 5/4] x [-3/4, 3/4]
    ex = [c * exp(1.25) / N for N in NS]
    chk('(i) e^x on Q\'', ex, 0.0262, '<=')
    chk('(i) |P| <= N e^x/(1-e^x) on Q\'', [N * t / (1 - t) for N, t in zip(NS, ex)], 2.7, '<=')
    chk('(i) |z|/r on Q\'', [exp((log(c / N) - 1.25) / N) for N in NS], 0.94, '>=')
    chk('(i) |g|/r^(N+1) >= (|z|/r)(1-e^x) on Q\'',
        [exp((log(c / N) - 1.25) / N) * (1 - t) for N, t in zip(NS, ex)], 0.91, '>=')
    chk('(i) N|E| <= (1.05 + 1 + 2.7)/(100 (0.91 - 1/(100N)))', [4.75 / (100 * (0.91 - 1 / (100 * N))) for N in NS],
        0.053, '<=')
    # Lemma 3.2 (ii): channel T = [ell + 1, -0.7] x [-1/2, 1/2]
    t0 = exp(-0.7)
    chk('(ii) e^{-0.7}', [t0], 0.4966, '<=')
    chk('(ii) e^{-0.7}/(1-e^{-0.7})', [t0 / (1 - t0)], 0.99, '<=')
    chk('(ii) |z|/r on T', [exp((log(c / N) + 1) / N) for N in NS], 0.96, '>=')
    chk('(ii) |g|/r^(N+1) >= 0.96 (1 - e^{-0.7})', [0.96 * (1 - t0)], 0.48, '>=')
    chk('(ii) |E| <= (2.05 + 0.99N)/(100N (0.48 - 1/(100N)))',
        [(2.05 + 0.99 * N) / (100 * N * (0.48 - 1 / (100 * N))) for N in NS], 0.022, '<=')
    # Lemma 3.2 (iii): |v| = 1
    chk('(iii) |e^v - 1| >= e^{-1}/1.585', [exp(-1) / 1.585], 0.232, '>=')
    chk('(iii) |z|/r >= e^{-1/N}', [exp(-1 / N) for N in NS], 0.99, '>=')
    chk('(iii) |E| <= (2.05 + 1.585N)/(100N (0.99*0.232 - 1/(100N)))',
        [(2.05 + 1.585 * N) / (100 * N * (0.99 * 0.232 - 1 / (100 * N))) for N in NS], 0.071, '<=')
    # Lemma 3.2 (iv): annulus A_0 (x <= ell - 1)
    chk('(iv) p = N e^x <= c/e', [c / e], 0.2760, '<=')
    chk('(iv) e^x <= c/(eN)', [c / (e * N) for N in NS], 0.00276, '<=')
    chk('(iv) |P| <= 0.2760/(1 - 0.00276)', [0.2760 / (1 - 0.00276)], 0.2768, '<=')
    chk('(iv) N|E| <= (1.05 + 1.2768)/(100 (0.5*0.997 - 1/(100N)))',
        [2.3268 / (100 * (0.5 * 0.997 - 1 / (100 * N))) for N in NS], 0.048, '<=')

    # Lemma 3.3
    tq = [c * e / N for N in NS]
    tau = [t / (1 - t) for t in tq]
    tau2 = [t * (2 + t) / (1 - t) ** 2 for t in tq]
    chk('(3.3) tau on Q', tau, 0.0209, '<=')
    chk('(3.3) tau_2 on Q', tau2, 0.043, '<=')
    chk('(C) W_yy >= (c/e)(cos 1/2 - tau_2) - 0.212/N', [(c / e) * (cos(0.5) - t2) - 0.212 / N for N, t2 in zip(NS, tau2)],
        0.0, '>=')
    chk('(C) left side: c - 0.2768 - 0.053/N', [c - 0.2768 - 0.053 / N for N in NS], 0.0, '>=')
    chk('(C) right side: Re P >= ce(cos 1/2 - tau)', [c * e * (cos(0.5) - t) for t in tau], 1.746, '>=')
    chk('(C) 1 - r^2 e^{2x/N} <= c + |ell+1|/(2N) at x = ell + 1', [c + abs(log(c / N) + 1) / (2 * N) for N in NS],
        0.774, '<=')
    chk('(C) right side: 0.774 - 1.746 + 0.053/N', [0.774 - 1.746 + 0.053 / N for N in NS], 0.0, '<=')
    chk('(C) top side: (c/e) sin(1/2)/(1 + ce/N)^2 - 0.053/N',
        [(c / e) * sin(0.5) / (1 + c * e / N) ** 2 - 0.053 / N for N in NS], 0.12, '>=')
    a = cos(0.5)
    psi = lambda t: t * (a - t) / (1 + t) ** 2
    chk('(D) N psi(ce/N)', [N * psi(c * e / N) for N in NS], 1.678, '>=')
    chk('(D) N psi(e^{-0.7})', [N * psi(t0) for N in NS], 8.4, '>=')
    chk('(D) W_x <= 0.774 - 1.678 + 0.022', [0.774 - 1.678 + 0.022], 0.0, '<=')
    chk('(D) top side: ce sin(1/2)/(1 + ce/N)^2', [c * e * sin(0.5) / (1 + c * e / N) ** 2 for N in NS], 0.938, '>=')
    chk('(E) ((N+1)/e - 1)/N', [((N + 1) / e - 1) / N for N in NS], 0.36, '>=')
    chk('(E) |f\'|/r^N >= 0.36N - 2.05 r/(100N)', [0.36 * N - 2.05 * r / (100 * N) for N in NS], 35.0, '>=')
    chk('(E) |z||f|/r^N <= 0.51(0.51(e-1) + r/(100N))', [0.51 * (0.51 * (e - 1) + r / (100 * N)) for N in NS], 0.46,
        '<=')
    chk('(E) arc: -1 + 0.415N - 0.071', [-1 + 0.415 * N - 0.071 for N in NS], 0.0, '>=')
    chk('(A) 1 - 0.2768 - 0.048/N - r^2', [1 - 0.2768 - 0.048 / N - r * r for N in NS], 0.47, '>=')
    chk('(B) |g\'|/r^N >= 1 - (N+1) 2^{-N}', [1 - (N + 1) * 2.0 ** (-N) for N in NS], 0.99, '>=')
    chk('(B) |f\'|/r^N >= 0.99 - 2.05 r/(100N)', [0.99 - 2.05 * r / (100 * N) for N in NS], 0.98, '>=')
    chk('(B) |z||f|/r^N <= (1/4)((1/4)(2^{-N} + 1) + r/(100N))',
        [0.25 * (0.25 * (2.0 ** (-N) + 1) + r / (100 * N)) for N in NS], 0.07, '<=')
    chk('(B) on |z| = 1/4: |g|/eps = (1/4) r^N (1 - 2^{-N}) / eps', [0.25 * (1 - 2.0 ** (-N)) * 100 * N / r for N in NS],
        1.0, '>=')

    # Lemma 4.1 (exact sums of log k! for N <= 30000)
    DN, M1, Lam, L2, S, T4 = [], [], [], [], [], []
    for N in list(range(100, 2001)) + [2512, 3981, 6310, 10000, 30000]:
        leps = -(N + 1) * log(2) - log(100 * N) - 0.5 * lf(N + 1)
        target = log(16 * pi) - 2 * leps
        m = N + 1
        while lf(m + 1) < target:
            m += 1
        lam = log(2 * (m + 1)) - leps
        DN.append((target - lf(N + 1)) / N)
        M1.append((N + 2 + 1.7 * N / log(N)) / N)
        Lam.append((lam - 0.5 * N * log(N)) / N)
        L2.append((2 * (N + 2 + 1.7 * N / log(N)) * (0.5 * N * log(N) + 0.44 * N) - N * N * log(N)) / N ** 2)
        S.append((sum(lf(k) for k in range(N + 1)) - 0.5 * N * N * log(N)) / N ** 2)
        T4.append((log(2) + 4 * (m + 1)) / N ** 2)
        assert m + 1 <= N + 2 + 1.7 * N / log(N)
    chk('(4.1) Delta_N/N', DN, 1.7, '<=')
    chk('(4.1) (N + 2 + 1.7N/log N)/N (bound for (m+1)/N)', M1, 1.4, '<=')
    chk('(4.1) (Lambda - N log N/2)/N', Lam, 0.44, '<=')
    chk('(4.1) [2(N+2+1.7N/logN)(N logN/2 + 0.44N) - N^2 log N]/N^2', L2, 3.03, '<=')
    chk('(4.1) [sum_{k<=N} log k! - N^2 log N/2]/N^2', S, -0.76, '>=')
    chk('(4.1) (log 2 + 4(m+1))/N^2', T4, 0.06, '<=')
    chk('(4.1) total excess 3.03 + 0.76 + 0.06', [3.03 + 0.76 + 0.06], 4.0, '<=')

    # Theorem 1(b)
    lp100 = 0.5 * 100 ** 2 * log(100) + 4 * 100 ** 2
    chk('Thm 1(b): 63009 + (2 log 2 + 16) - [-log of the bound at N = 100]', [63009 + 2 * log(2) + 16 - lp100], 0.0, '>=')
    chk('Thm 1(b): 22735 * 4 log 2 - (63009 + 2 log 2 + 16)', [22735 * 4 * log(2) - (63009 + 2 * log(2) + 16)], 0.0,
        '>=')
    return rows


# ---------------------------------------------------------------- Part B
def model(v, N):
    ev = np.exp(v)
    P = N * ev / (1 - ev)
    P2 = N * ev / (1 - ev) ** 2
    x = v.real
    gx = 1 - P.real - r * r * np.exp(2 * x / N)
    gy = P.imag
    wxx = -P2.real - 2 * r * r / N * np.exp(2 * x / N)
    wyy = P2.real
    return gx, gy, wxx, wyy, P


def Ebound(v, N):
    """Pointwise bound for |E| / 1, everything normalised by r^(N+1)."""
    ev = np.exp(v)
    P = N * ev / (1 - ev)
    za = r * np.exp(v.real / N)
    g = np.exp(v.real / N) * np.abs(ev - 1)          # |g| / r^(N+1)
    ee = 1.0 / (100 * N)                             # eps / r^(N+1)
    return (za * ee / (1 - za) + ee * np.abs(1 - P)) / (g - ee)


def part_b(N, n=401):
    ell = log(c / N)
    out = {}
    th = np.exp(2j * np.pi * np.arange(64) / 64) / 4
    X, Y = np.meshgrid(np.linspace(ell - 1, ell + 1, n), np.linspace(-0.5, 0.5, n // 2 + 1))
    V = X + 1j * Y
    Ep = 4 * np.max(np.stack([Ebound(V + t, N) for t in th]), axis=0)
    gx, gy, wxx, wyy, _ = model(V, N)
    out['Q: W_yy - |E\'|'] = (wyy - Ep).min()
    out['Q: -W_xx - |E\'|'] = (-wxx - Ep).min()
    yy = np.linspace(-0.5, 0.5, n)
    for name, vv, sgn, comp in [('Q left: W_x - |E|', ell - 1 + 1j * yy, 1, 0), ('Q right: -W_x - |E|', ell + 1 + 1j * yy, -1, 0),
                                ('Q top: W_y - |E|', np.linspace(ell - 1, ell + 1, n) + 0.5j, 1, 1)]:
        m = model(vv, N)[comp]
        out[name] = (sgn * m - Ebound(vv, N)).min()
    X, Y = np.meshgrid(np.linspace(ell + 1, -0.7, 4 * n), np.linspace(-0.5, 0.5, n // 2 + 1))
    V = X + 1j * Y
    out['T: -W_x - |E|'] = (-model(V, N)[0] - Ebound(V, N)).min()
    vv = np.linspace(ell + 1, -0.7, 4 * n) + 0.5j
    out['T top: W_y - |E|'] = (model(vv, N)[1] - Ebound(vv, N)).min()
    vv = np.exp(1j * np.linspace(-np.pi, np.pi, 4 * n))
    gx, gy, _, _, _ = model(vv, N)
    out['arc: (<grad W_g, v> - |E|)/N'] = ((gx * vv.real + gy * vv.imag) - Ebound(vv, N)).min() / N
    X, Y = np.meshgrid(np.linspace(-N * log(2), ell - 1, 4 * n), np.linspace(-np.pi, np.pi, n))
    V = X + 1j * Y
    out['A_0: Re(1 - P) - |z|^2 - |E|'] = (model(V, N)[0] - Ebound(V, N)).min()
    R, TH = np.meshgrid(np.linspace(0, 1, n), np.linspace(-np.pi, np.pi, n))
    V = R * np.exp(1j * TH)
    ev = np.exp(V)
    za = r * np.exp(V.real / N)
    ee = r / (100 * N)                               # eps / r^N
    fp = np.abs((N + 1) * ev - 1) - ee / (1 - za)    # lower bound for |f'| / r^N
    zf = za * (za * np.abs(ev - 1) + ee)             # upper bound for |z||f| / r^N
    out['Delta: (|f\'| - |z||f|)/(N r^N)'] = (fp - zf).min() / N
    rr = np.linspace(0, 0.25, n)
    TH = np.linspace(-np.pi, np.pi, n)
    Rr, T2 = np.meshgrid(rr, TH)
    Z = Rr * np.exp(1j * T2)
    u = (Z / r) ** N
    fp = np.abs((N + 1) * u - 1) - ee / (1 - np.abs(Z))
    zf = np.abs(Z) * (np.abs(Z) * np.abs(u - 1) + ee)
    out['D_0: (|f\'| - |z||f|)/r^N'] = (fp - zf).min()
    return out


if __name__ == '__main__':
    print('Part A: arithmetic of the proofs, worst case over N in {100..2000} and log-spaced N up to 1e7')
    allok = True
    for name, kind, bound, worst, ok in part_a():
        allok &= ok
        print('  %-78s %s %-9g worst %.6f  %s' % (name, kind, bound, worst, 'ok' if ok else 'FAIL'))
    print('Part A:', 'all inequalities hold' if allok else 'SOME INEQUALITY FAILS')
    print()
    print('Part B: model margin minus pointwise perturbation bound (must be > 0)')
    okb = True
    for N in [100, 101, 150, 300, 1000, 10 ** 4, 10 ** 5, 10 ** 6]:
        res = part_b(N)
        okb &= all(v > 0 for v in res.values())
        print('  N = %d' % N)
        for k, val in res.items():
            print('     %-40s % .5f' % (k, val))
    print('Part B:', 'all margins positive' if okb else 'SOME MARGIN IS NOT POSITIVE')
