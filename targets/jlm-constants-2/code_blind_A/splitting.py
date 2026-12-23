# Rare-event Monte Carlo (adaptive multilevel splitting in the radius) for log P{n(r)>=N} and log P{n(r)<=N}.
# Nested events: {n(rho)>=N} decreases as rho decreases to r;  {n(rho)<=N} decreases as rho increases to r.
# MCMC moves preserve the Gaussian law of the coefficients coordinatewise (pCN), rejected if the constraint fails.
# Zeros are counted by the winding number on |z|=rho (FFT), with refinement when a phase step is large.
import sys
import time
import numpy as np
from scipy.special import gammaln
from bounds import S, lb_point, ub_tail


class Sampler:
    def __init__(self, r, N, P, seed):
        self.r, self.N, self.P = r, N, P
        self.rng = np.random.default_rng(seed)
        top = max(r * r, N)
        self.D = int(top + 9 * np.sqrt(top) + 12)
        self.k = np.arange(self.D)
        self.lf = gammaln(self.k + 1) / 2

    def cn(self, shape):
        return (self.rng.standard_normal(shape) + 1j * self.rng.standard_normal(shape)) / np.sqrt(2)

    def count(self, z, rho, M=256):
        lb = self.k * np.log(rho) - self.lf
        w = np.fft.ifft(z * np.exp(lb - lb.max()), n=M, axis=1)
        d = np.angle(np.roll(w, -1, axis=1) * np.conj(w))
        n = np.rint(d.sum(axis=1) / (2 * np.pi)).astype(int)
        if M < 60000:
            bad = np.abs(d).max(axis=1) > 2.0
            if bad.any():
                n[bad] = self.count(z[bad], rho, M * 8)
        return n

    def ok(self, z, rho):
        n = self.count(z, rho)
        return n >= self.N if self.over else n <= self.N

    def run(self, steps=40, keep=0.35, verbose=False):
        self.over = self.N > self.r**2
        z = self.cn((self.P, self.D))
        rho = np.sqrt(self.D) * 1.5 if self.over else 1e-3
        logp, c, lev = 0.0, 1.0, 0
        good = self.ok(z, rho)
        logp += np.log(good.mean())
        z = z[good][self.rng.integers(0, good.sum(), self.P)]
        while rho != self.r:
            lev += 1
            if self.ok(z, self.r).mean() >= keep:
                new = self.r
            else:
                a, b = rho, self.r  # fraction(a)=1 , fraction(b)<keep
                for _ in range(12):
                    mid = (a + b) / 2
                    if self.ok(z, mid).mean() >= keep:
                        a = mid
                    else:
                        b = mid
                new = a if a != rho else b
            good = self.ok(z, new)
            logp += np.log(good.mean())
            rho = new
            z = z[good][self.rng.integers(0, good.sum(), self.P)]
            acc = 0.0
            for t in range(steps):
                sig = np.sqrt(np.minimum(1.0, np.mean(np.abs(z) ** 2, axis=0)))
                s = np.minimum(1.0, c * sig)
                mask = self.rng.random((self.P, self.D)) < 0.35
                prop = np.where(mask, np.sqrt(1 - s**2) * z + s * self.cn((self.P, self.D)), z)
                g = self.ok(prop, rho)
                z[g] = prop[g]
                acc += g.mean() / steps
                c = min(3.0, max(0.05, c * np.exp(0.3 * (g.mean() - 0.3))))
            if verbose:
                print("   level %d rho=%.4f frac=%.3f logp=%.2f acc=%.2f c=%.2f" % (lev, rho, good.mean(), logp, acc, c))
                sys.stdout.flush()
        self.z = z
        return logp

    def eig_check(self, nmax=60):
        """fraction of final samples whose winding count agrees with companion eigenvalues (basis z^k/sqrt(k!))."""
        n = self.count(self.z[:nmax], self.r)
        good = 0
        for i in range(min(nmax, self.P)):
            D = self.D
            C = np.zeros((D - 1, D - 1), complex)
            C[np.arange(1, D - 1), np.arange(0, D - 2)] = np.sqrt(np.arange(1, D - 1))
            C[:, -1] -= np.sqrt(D - 1) * self.z[i, :-1] / self.z[i, -1]
            good += np.sum(np.abs(np.linalg.eigvals(C)) < self.r) == n[i]
        return good / min(nmax, self.P)


if __name__ == "__main__":
    P, steps, reps = 500, 25, 2
    cases = [(2.0, [0, 1, 8, 14]), (3.0, [0, 3, 15, 18, 22]), (4.0, [4, 8, 24, 28, 32]), (6.0, [18, 24, 48, 54])]
    print("columns: r N X | MC log P (mean of %d runs, spread) | explicit LB(point), UB(tail) | -S_r(N) | (-logP-S)/m, m=#{k:b_k>b_N} | conditional check | eig agreement | time" % reps)
    sys.stdout.flush()
    for r, Ns in cases:
        for N in Ns:
            t0 = time.time()
            runs = [Sampler(r, N, P, 1000 * i + N) for i in range(reps)]
            est = [q.run(steps) for q in runs]
            k = runs[0].k
            lb = 2 * (k * np.log(r) - runs[0].lf)
            W = np.where(lb > lb[N])[0]
            m, s, mean = len(W), S(r, N), np.mean(est)
            # mechanism: mean over the suppressed k of log E|zeta_k|^2 - log(b_N^2/b_k^2)
            prof = np.mean(np.log(np.mean(np.abs(np.concatenate([q.z for q in runs])) ** 2, axis=0))[W] + (lb - lb[N])[W])
            print("%g %3d %+4d | %9.3f (%.2f) | %9.3f %9.3f | %9.3f | %6.3f (m=%d) | %6.3f | %.3f | %.0fs" % (r, N, N - r * r, mean, np.ptp(est), lb_point(r, N), ub_tail(r, N)[0], -s, (-mean - s) / max(m, 1), m, prof, runs[0].eig_check(), time.time() - t0))
            sys.stdout.flush()
