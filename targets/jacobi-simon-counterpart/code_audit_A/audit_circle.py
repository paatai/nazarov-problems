# Curated by Paata Ivanisvili
"""Independent check of Theorem 4: (i) the local density h from the Schur recursion, (ii) H(alpha) = -int |P|^2 log(1-|f|^2) dm,
(iii) L(zeta) >= sum D_k |zeta_k|^4 for random and resonant sets of points, (iv) global coercivity H/(Q+|alpha|_4^4) by minimisation."""
import numpy as np, itertools
from scipy.optimize import minimize

def coefP(th):
    P = np.array([1.0 + 0j])
    for t in th: P = np.convolve(P, [-np.exp(1j * t), 1])     # ascending powers
    N = len(th); c = {}
    for j in range(-N, N + 1):                                 # |P|^2 = sum c_j e^{ij th}
        c[j] = sum(P[a] * np.conj(P[a - j]) for a in range(N + 1) if 0 <= a - j <= N)
    return P, c

def schur_series(al, n, M):
    """Taylor coefficients 0..M-1 of f_n for a finitely supported list al (f=0 beyond)"""
    f = np.zeros(M, complex)
    for k in range(len(al) - 1, n - 1, -1):
        a = al[k]; zf = np.concatenate([[0], f[:-1]])
        num = zf.copy(); num[0] += a
        den = np.conj(a) * zf; den[0] += 1
        q = np.zeros(M, complex)
        for i in range(M): q[i] = num[i] - np.dot(den[1:i + 1], q[i - 1::-1][:i]) if i else num[0]
        f = q
    return f

def logser(e):
    """log(1+e), e_0=0, power series"""
    M = len(e); g = np.zeros(M, complex)
    for n in range(1, M):
        g[n] = e[n] - sum(k * g[k] * e[n - k] for k in range(1, n)) / n
    return g

def H_local(al, th):
    P, c = coefP(th); N = len(th); al = np.concatenate([np.zeros(N), al, np.zeros(N + 1)])
    tot = 0
    for n in range(len(al)):
        f = schur_series(al, n + 1, N + 1)
        E = logser(np.conj(al[n]) * np.concatenate([[0], f[:-1]]))
        tot += -c[0].real * np.log(1 - abs(al[n]) ** 2) + 2 * sum((c[-j] * E[j]).real for j in range(1, N + 1))
    return tot

def H_int(al, th, M=4096):
    t = 2 * np.pi * np.arange(M) / M; z = np.exp(1j * t); F = np.zeros(M, complex); G = np.ones(M, complex); lg = np.zeros(M)
    for a in al[::-1]:
        F, G = (z * F + a * G) / np.sqrt(1 - abs(a) ** 2), (np.conj(a) * z * F + G) / np.sqrt(1 - abs(a) ** 2)
        m = abs(G); big = m > 1e50
        if big.any(): F[big] /= m[big]; G[big] /= m[big]; lg[big] += np.log(m[big])
    w = np.ones(M)
    for tk in th: w = w * abs(z - np.exp(1j * tk)) ** 2
    return np.mean(w * 2 * (np.log(abs(G)) + lg))

def Qf(al, th):
    x = al.astype(complex)
    for tk in th:                                             # (S - e^{-i th})
        x = np.concatenate([[0], x, [0]]); x = x[1:] - np.exp(-1j * tk) * x[:-1]
    return np.sum(abs(x) ** 2)



if __name__ == '__main__':
    rng = np.random.default_rng(3)
    for th in ([0.3, 1.7, 4.0], [0, 2 * np.pi / 3, 4 * np.pi / 3], [0, np.pi / 2, np.pi, 3 * np.pi / 2], [0.2, 0.9, 1.6, 5.0], [0, 1.0, 2.0, 3.0, 4.0]):
        al = 0.6 * (rng.random(12) * np.exp(2j * np.pi * rng.random(12)))
        print('N=%d  H_local=%.12f  H_int=%.12f' % (len(th), H_local(al, th), H_int(al, th)))
    # limiting ratio on long plane waves: R^{-1} eps^{-3} H -> L(zeta) >= sum D|zeta|^4
    print('--- long wave test: H(eps-wave)/(eps^4 * length) versus sum D_k |zeta_k|^4')
    for th in ([0.3, 1.7, 4.0], [0, 2 * np.pi / 3, 4 * np.pi / 3], [0, np.pi / 2, np.pi, 3 * np.pi / 2], [0, 1.0, 2.0, 3.0]):
        D = [np.prod([abs(np.exp(1j * a) - np.exp(1j * b)) ** 2 for b in th if b != a]) for a in th]
        worst = 9
        for tr in range(6):
            ze = rng.normal(size=len(th)) + 1j * rng.normal(size=len(th)); ze /= np.linalg.norm(ze)
            eps = 0.05; T = 40; n = np.arange(int((T + 2) / eps)); s = eps * n
            chi = np.clip(np.minimum(s, T + 2 - s), 0, 1); chi = chi ** 3 * (10 - 15 * chi + 6 * chi ** 2)
            al = eps * chi * sum(zz * np.exp(-1j * t * n) for zz, t in zip(ze, th))
            H = H_int(al, th, M=1 << 15); Q = Qf(al, th)
            worst = min(worst, (H - Q) / (eps ** 3 * np.sum(chi ** 4) * eps) / sum(d * abs(z) ** 4 for d, z in zip(D, ze)))
        print('N=%d  min over zeta of (H-Q)/(eps^4 sum chi^4)/sum D|zeta|^4 = %.4f' % (len(th), worst))
    print('--- coercivity: min H/(Q+|al|_4^4), n=16, sup norm <= amp')
    for th in ([0, 2 * np.pi / 3, 4 * np.pi / 3], [0, np.pi / 2, np.pi, 3 * np.pi / 2], [0, 1.0, 2.0, 3.0]):
        best = 9
        for tr in range(5):
            def obj(v, amp=0.2):
                a = amp * np.tanh(v[:16]) * np.exp(1j * v[16:]); return H_int(a, th, 512) / (Qf(a, th) + np.sum(abs(a) ** 4))
            r = minimize(obj, rng.normal(size=32), method='L-BFGS-B', options=dict(maxiter=60)); best = min(best, r.fun)
        print('N=%d min ratio %.4f' % (len(th), best))
