# Curated by Paata Ivanisvili
"""Check of the pairing with extra runs in Theorem 18 (constructor_A5.md).  Lambda = Lambda0 u R', the dual function F is built for Lambda0
only (R = integers of Lambda0, S = the rest, ranks counted in Lambda) and then evaluated at the points y of R'.
Printed for each extra run B': max r|F^(y)|, and the sum over y in B' of (|F^(y)| - 4/r(y))_+ (absorbed with Ingham's inequality).
FFT evaluation on a midpoint grid.  Floating point, evidence only."""
import numpy as np
from combined_dual_check import algo_matching, psi_coeffs
from lattice_defect_dual_check import completion


def e(x): return np.exp(2j * np.pi * x)


class Grid:
    def __init__(self, M): self.M = M; self.t = (np.arange(M) + 0.5) / M - 0.5
    def at(self, G, lam):
        out = np.zeros(len(lam), complex); fr = np.round(lam - np.floor(lam), 9)
        for f in np.unique(fr):
            i = np.where(fr == f)[0]; n = np.round(lam[i] - f).astype(int); S = np.fft.ifft(G * e(f * self.t)) * self.M
            out[i] = (-1.0) ** n * e(n / (2 * self.M)) * S[n % self.M] / self.M
        return out
    def synth(self, c, lam):
        out = np.zeros(self.M, complex); fr = np.round(lam - np.floor(lam), 9)
        for f in np.unique(fr):
            i = np.where(fr == f)[0]; n = np.round(lam[i] - f).astype(int); a = np.zeros(self.M, complex)
            np.add.at(a, n % self.M, c[i] * (-1.0) ** n * e(-n / (2 * self.M))); out += np.fft.fft(a) * e(-f * self.t)
        return out


def damped(bl, eps, A0):
    F = np.zeros(len(bl[0]), complex); tail = np.zeros(len(bl[0]), complex)
    for p in reversed(bl): F += p * np.exp(-eps * tail); tail += completion(np.abs(p) / A0)
    return F


def run(lam, extra, name, eps=0.05, eta=0.015, eps2=0.05, M=2 ** 14, rng=None):
    lam = np.array(lam); r = np.arange(1, len(lam) + 1).astype(float); inX = np.zeros(len(lam), bool)
    for lo, hi in extra: inX |= (lam >= lo) & (lam <= hi)
    keep = ~inX; L0, r0 = lam[keep], r[keep]; g = Grid(M)
    isR = np.abs(L0 - np.round(L0)) < 1e-9; m, spare = algo_matching(L0, isR); S = np.where(~isR)[0]; R = np.where(isR)[0]
    blk = np.floor(np.log2(r0)).astype(int); nb = blk.max() + 1
    Psi = np.column_stack([g.synth(np.array(list(c.values())), np.array(list(c.keys()), float)) for c in psi_coeffs(L0, S, m, spare)])
    for kind in ['random', 'alternating', 'constant']:
        u = {'random': e(rng.random(len(L0))), 'alternating': np.exp(1j * np.pi * L0), 'constant': np.ones(len(L0), complex)}[kind]
        tgt = np.conj(u) / r0
        fR = [g.synth(tgt[R[blk[R] == q]], L0[R[blk[R] == q]]) if np.any(blk[R] == q) else np.zeros(M, complex) for q in range(nb)]
        FR = damped(fR, eps, 1.0); tk = g.at(FR, L0[S])
        pS = [Psi[:, blk[S] == q] @ tk[blk[S] == q] for q in range(nb)]; FS1 = damped(pS, eta, max(np.abs(p).max() for p in pS))
        pS2 = [Psi[:, blk[S] == q] @ tgt[S][blk[S] == q] for q in range(nb)]; FS2 = damped(pS2, eps2, max(np.abs(p).max() for p in pS2))
        F = FR - FS1 + FS2; err = (r0 * np.abs(g.at(F, L0) - tgt)).max()
        out = []
        for lo, hi in extra:
            i = np.where((lam >= lo) & (lam <= hi))[0]; v = np.abs(g.at(F, lam[i])); out.append(f"run@{lo:.1f} (len {len(i)}): max r|F^|={ (r[i]*v).max():.2f}, excess sum={np.maximum(v - 4 / r[i], 0).sum():.3f}")
        print(f"{name} {kind:11s} N={len(lam)} sup|F|={np.abs(F).max():.2f} err on Lambda0={err:.3f} | " + " | ".join(out), flush=True)


if __name__ == '__main__':
    rng = np.random.default_rng(4)
    A = []; ex = []; x = 1.0
    for k in range(5):
        A += list(x + np.arange(12 * (k + 1))); A += [A[-1] + 1.4]; start = A[-1] + 1.2
        A += list(start + np.cumsum(np.concatenate([[0.0], np.resize([1.0, 1.5], 12)])))
        if k in (1, 3, 4):
            c = {1: 0.3, 3: 0.65, 4: 0.5}[k]; lo = np.ceil(A[-1]) + 1 + c; rr = lo + np.arange(40 + 10 * k); A += list(rr); ex.append((rr[0] - 0.01, rr[-1] + 0.01))
        x = np.ceil(A[-1]) + 1
    A = np.array(A); assert np.diff(A).min() >= 1 - 1e-12
    run(A, ex, 'one coset + defects + 3 long runs', rng=rng)
