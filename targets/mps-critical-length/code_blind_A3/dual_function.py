"""Numerical check of the dual function F of the report (Sections 2 and 4); floating point, evidence only.

For a set of frequencies: biorthogonal functions g_n on |t| <= L/2 (inverse Gram matrix), G_n = (phi e(lambda_n .)) * g_n, blocks
4^k <= n < 4^(k+1), f_k = 4^-k sum eps_n G_n, h_k = |f_k| + i H|f_k| with spectrum in (-inf, 0], F = sum_k f_k exp(-eps sum_{i>k} h_i).
Printed: the lower Riesz bound A, sup|F| against the bound B of the report, the largest error |4^l Fhat(lambda_n) - eps_n| over n in S,
the largest n |Fhat(lambda_n)| over n not in S, and the largest |Fhat| caused by a wrong choice of the half-line (spectrum in [0, inf)).
The line R is replaced by a circle of length PER; the period is much longer than the support."""
import numpy as np
rng = np.random.default_rng(3)
T, PER, M = 1.0, 32.0, 1 << 17
t = (np.arange(M) - M // 2) * PER / M; dt = PER / M
e = lambda x: np.exp(2j * np.pi * x)


def bump(rho):
    x = t / rho; f = np.zeros(M); m = abs(x) < 1; f[m] = np.exp(-1 / (1 - x[m] ** 2)); return f / (f.sum() * dt)


def completion(u, sign=-1):
    U = np.fft.fft(u); fr = np.fft.fftfreq(M); keep = (fr * sign > 0); V = np.where(keep, 2 * U, 0); V[0] = U[0]; return np.fft.ifft(V)


def test(name, lam, S, L, eps):
    lam = np.asarray(lam, float); N = len(lam); S = np.asarray(S); rho = (T - L) / 2
    D = lam[S][:, None] - lam[S][None, :]; Gram = L * np.sinc(D * L); w = np.linalg.eigvalsh(Gram); A = w[0]
    inside = abs(t) <= L / 2; ti = t[inside]; Ex = e(lam[S][:, None] * ti)                       # rows e(lambda_n t)
    g = np.linalg.solve(Gram, Ex)                                                               # g_n = sum_m (Gram^-1)_nm e(lambda_m t)
    phi = bump(rho); half = int(np.ceil(rho / dt)); u = np.arange(-half, half + 1); ph = phi[M // 2 + u]
    J = int(np.floor(np.log(N) / np.log(4) + 1e-9)); ep = e(rng.random(N)); f = []; C1 = 0
    pos = {int(s): i for i, s in enumerate(S)}
    for k in range(J + 1):
        fk = np.zeros(M, complex)
        for n in range(4 ** k, min(4 ** (k + 1), N + 1)):
            if n - 1 in pos:
                full = np.zeros(M, complex); full[inside] = g[pos[n - 1]]
                Gn = np.fft.ifft(np.fft.fft(full) * np.fft.fft(np.fft.ifftshift(phi * e(lam[n - 1] * t)))) * dt
                C1 = max(C1, abs(Gn).max()); fk += 4.0 ** -k * ep[n - 1] * Gn
        f.append(fk)
    out = []
    for sign in (-1, 1):
        P = f[0].copy()
        for k in range(1, J + 1): P = P * np.exp(-eps * completion(abs(f[k]), sign)) + f[k]
        co = np.array([(P * e(-x * t)).sum() * dt for x in lam]); lv = np.floor(np.log(np.arange(1, N + 1)) / np.log(4) + 1e-9); sc = 4.0 ** lv * co
        inS = np.zeros(N, bool); inS[S] = True
        out.append((abs(P).max(), abs(P[abs(t) > T / 2 + 2 * dt]).max(), abs(sc - ep)[inS].max(), (abs(co) * np.arange(1, N + 1))[~inS].max() if (~inS).any() else 0))
    s0 = max(abs(x).max() for x in f); B = s0 / (1 - np.exp(-eps * s0))
    a, b = out
    print('%-34s N=%3d A=%.4f sup|f_k|=%.2f | sup|F|=%.2f <= B=%.2f, off I: %.0e | error on S %.4f, n|Fhat| off S %.3f | wrong half-line: %.3f'
          % (name, N, A, s0, a[0], B, a[1], a[2], a[3], b[2]))


def thin(N, theta, R0):
    """1-separated, at most theta*R0 points in every interval of length R0: runs of theta*R0 points with gap 1, then a hole"""
    m = int(theta * R0); lam = []; x = 0.0
    while len(lam) < N: lam += [x + i for i in range(m)]; x += R0 + 1e-9
    return np.array(lam[:N])


if __name__ == '__main__':
    for eps in (.2, .05):
        print('eps =', eps)
        test('N = 1', [3.7], [0], .7, eps)
        test('two points, distance 0.3', [0, .3], [0, 1], .7, eps)
        for N in (16, 64): test('density 2/3, R0 = 3', thin(N, 2 / 3 + 1e-9, 3), range(N), .8, eps)
        x = np.cumsum(1.35 + .3 * rng.random(64)); test('random gaps in [1.35,1.65]', x, range(64), .8, eps)
        test('same, shifted by 10^4', x + 1e4 / 7, range(64), .8, eps)
        # R7: sparse set, a long run, sparse set, a run, sparse set
        s1 = np.cumsum(np.full(12, 1.5)); r1 = s1[-1] + 1.25 + np.arange(22); s2 = r1[-1] + np.cumsum(np.full(10, 1.5)); r2 = s2[-1] + 1.1 + np.arange(9); s3 = r2[-1] + np.cumsum(np.full(11, 1.6))
        lam = np.concatenate([s1, r1, s2, r2, s3]); S = np.concatenate([np.arange(12), np.arange(34, 44), np.arange(53, 64)])
        test('S with two runs', lam, S, .8, eps)
