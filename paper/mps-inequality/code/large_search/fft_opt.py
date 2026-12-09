"""Hostile audit C: independent FFT-based optimiser of rho(Lambda, a) for Lambda in (1/q)Z (q = 1 or 2).

With k_j = q*lambda_j in Z and P(s) = sum a_j e(k_j s):  int_I |f| = q * int_{|s| <= 1/(2q)} |P(s)| ds.
Objective sqrt(|P|^2 + eps^2) on a midpoint grid of K points of [-1/2, 1/2), gradient by FFT, L-BFGS-B, eps decreased,
final value unsmoothed on a 4x finer grid. Used for (i) the integer references C_{Z,N} and (ii) the fixed dyadic twist 1/2
family of constructor_C.md sec. 2.4(j) (Question 7.2 of the paper).
"""
import numpy as np, sys, json, time
from scipy.optimize import minimize


class FFTObj:
    def __init__(self, k, q, K):
        self.k = np.asarray(k, int)
        self.q, self.K = q, K
        s = -0.5 + (np.arange(K) + 0.5) / K
        self.win = (np.abs(s) <= 1.0 / (2 * q)).astype(float)
        self.s = s
        self.ph = np.exp(2j * np.pi * self.k * s[0])  # e(k s_0)
        self.N = len(k)
        self.jw = 1.0 / np.arange(1, self.N + 1)

    def P(self, a):
        A = np.zeros(self.K, complex)
        np.add.at(A, self.k % self.K, a * self.ph)
        return np.fft.ifft(A) * self.K  # P(s_m) = sum_j a_j e(k_j s_0) e(k_j m/K)

    def l1(self, a):
        return self.q * float(np.sum(self.win * np.abs(self.P(a)))) / self.K

    def val_grad(self, v, eps, eps_a=1e-12):
        N = self.N
        a = v[:N] + 1j * v[N:]
        p = self.P(a)
        mod = np.sqrt(np.abs(p) ** 2 + eps ** 2)
        Phi = self.q * float(np.sum(self.win * mod)) / self.K
        Q = self.win * np.conj(p) / mod
        Gj = self.q / self.K * self.ph * np.conj(np.fft.fft(np.conj(Q)))[self.k % self.K]
        am = np.sqrt(np.abs(a) ** 2 + eps_a ** 2)
        Wv = float(np.sum(self.jw * am))
        gx = (Gj.real * Wv - Phi * self.jw * a.real / am) / Wv ** 2
        gy = (-Gj.imag * Wv - Phi * self.jw * a.imag / am) / Wv ** 2
        return Phi / Wv, np.concatenate([gx, gy])


def W(a):
    return float(np.sum(np.abs(a) / np.arange(1, len(a) + 1)))


def optimise(k, q, a0, K, eps_seq=(1e-3, 1e-4, 1e-5), maxiter=5000):
    ob = FFTObj(k, q, K)
    a = np.asarray(a0, complex) / W(a0)
    for e in eps_seq:
        ee = e * np.sum(np.abs(a)) / np.sqrt(len(a))
        r = minimize(lambda v: ob.val_grad(v, ee), np.concatenate([a.real, a.imag]), jac=True, method="L-BFGS-B",
                     options=dict(maxiter=maxiter, maxfun=2 * maxiter))
        a = (r.x[:len(a)] + 1j * r.x[len(a):])
        a = a / W(a)
    fine = FFTObj(k, q, 4 * K)
    return fine.l1(a) / W(a), a


def hardy(N):
    n = (N + 1) // 2 + 1
    x = 1.0 / np.sqrt(np.arange(1, n + 1))
    return np.convolve(x, x)[:N]


def gradcheck():
    rng = np.random.default_rng(0)
    k = np.sort(rng.choice(200, 30, replace=False))
    ob = FFTObj(k, 2, 4096)
    v = rng.normal(size=60)
    f0, g0 = ob.val_grad(v, 1e-3)
    h = 1e-6
    num = np.array([(ob.val_grad(v + h * e, 1e-3)[0] - ob.val_grad(v - h * e, 1e-3)[0]) / (2 * h) for e in np.eye(60)])
    return np.max(np.abs(num - g0)) / np.max(np.abs(g0))


if __name__ == "__main__":
    mode = sys.argv[1]
    rng = np.random.default_rng(77)
    out = open("fft_opt_%s.txt" % mode, "a")
    if mode == "check":
        out.write("gradient check rel err %.2e\n" % gradcheck())
    if mode in ("int", "int2"):
        res = {}
        for N in ([31, 63, 64, 127, 128, 255, 256, 511, 512, 1023] if mode == "int" else [192, 384]):
            t0 = time.time()
            k = np.arange(N)
            K = max(4096, 16 * N)
            best = (np.inf, None)
            h = hardy(N)
            for name, a0 in [("hardy", h), ("ones", np.ones(N)), ("hardy-rand", h * np.exp(0.3j * rng.normal(size=N)))]:
                r, a = optimise(k, 1, a0.astype(complex), K)
                if r < best[0]:
                    best = (r, name)
            res[N] = best[0]
            out.write("integer N=%4d  C_ZN <= %.5f (start %s)  t=%.0fs\n" % (N, best[0], best[1], time.time() - t0))
            out.flush()
        json.dump(res, open("fft_%s.json" % mode, "w"))
    if mode == "dyad":
        ints = {int(k): v for k, v in json.load(open("fft_int.json")).items()}
        prev = None
        for m in range(5, 11):
            t0 = time.time()
            N = 2 ** m - 1
            R = np.arange(1, N + 1)
            blk = np.floor(np.log2(R)).astype(int)
            lam = (R - 1) + 0.5 * blk
            k = np.round(2 * lam).astype(int)
            K = max(8192, 32 * N)
            h = hardy(N).astype(complex)
            starts = [("hardy", h), ("alt", h * (-1.0) ** R), ("endp", h * np.exp(-1j * np.pi * lam)),
                      ("endpblk", h * np.exp(-1j * np.pi * lam) * (-1.0) ** blk), ("ones", np.ones(N, complex)),
                      ("rand", h * np.exp(2j * np.pi * rng.random(N))),
                      ("shiftq", h * np.exp(2j * np.pi * 0.25 * lam)), ("shift3q", h * np.exp(2j * np.pi * 0.75 * lam))]
            if prev is not None:
                No = len(prev)
                ext = np.concatenate([prev[No // 2:], prev[No // 2:]])[:N - No]
                ro = np.concatenate([np.arange(No // 2 + 1, No + 1)] * 2)[:N - No]
                starts.append(("cont", np.concatenate([prev, ext * ro / np.arange(No + 1, N + 1)])))
            rows = []
            best = (np.inf, None, None)
            for name, a0 in starts:
                r, a = optimise(k, 2, a0, K)
                rows.append("%s=%.4f" % (name, r / ints[N]))
                if r < best[0]:
                    best = (r, a, name)
            prev = best[1]
            out.write("dyadic beta=1/2 m=%2d N=%4d rho=%.5f  C_ZN=%.5f ratio=%.4f (best start %s) | %s  t=%.0fs\n" %
                      (m, N, best[0], ints[N], best[0] / ints[N], best[2], " ".join(rows), time.time() - t0))
            out.flush()
    out.close()
