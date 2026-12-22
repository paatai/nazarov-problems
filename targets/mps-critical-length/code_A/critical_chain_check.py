# Curated by Paata Ivanisvili
# Dual function of Theorem 13 (constructor_A4.md) on the critical chains: runs of length 2^i, i = 1..imax, alternately in Z and theta+Z
# (Question 9.2 of the paper), where (M3) fails for long runs.  FFT evaluation on a midpoint grid.  Usage: critical_chain_check.py 5,6,7,8 0.5
# Printed: max rank*error on R and S, sup|F|, the error on S without the correction, and the errors by dyadic rank block.
import sys, time
import numpy as np
sys.path.insert(0, '/agent/repos/nazarov-problems/targets/mps-critical-length/code_A')
from lattice_defect_dual_check import completion, matching

def e(x): return np.exp(2j * np.pi * x)

class Grid:
    def __init__(self, Mg):
        self.M = Mg; self.k = np.arange(Mg); self.t = (self.k + 0.5) / Mg - 0.5
    def at(self, G, lam):
        """int_I G(t) e(lam t) dt for lam all with the same fractional part."""
        f = lam[0] - np.floor(lam[0]); n = np.round(lam - f).astype(int)
        S = np.fft.ifft(G * e(f * self.t)) * self.M
        return (-1.0) ** n * e(n / (2 * self.M)) * S[n % self.M] / self.M
    def at_all(self, G, lam):
        out = np.zeros(len(lam), complex); fr = np.round(lam - np.floor(lam), 9)
        for f in np.unique(fr):
            i = np.where(fr == f)[0]; out[i] = self.at(G, lam[i])
        return out
    def synth(self, c, lam):
        """sum c_l e(-lam_l t) on the grid (lam with one fractional part)."""
        f = lam[0] - np.floor(lam[0]); n = np.round(lam - f).astype(int); a = np.zeros(self.M, complex)
        np.add.at(a, n % self.M, c * (-1.0) ** n * e(-n / (2 * self.M)))
        return np.fft.fft(a) * e(-f * self.t)

def damped(blocks, eps, A0):
    F = np.zeros(len(blocks[0]), complex); tail = np.zeros(len(blocks[0]), complex)
    for p in reversed(blocks):
        F += p * np.exp(-eps * tail); tail += completion(np.abs(p) / A0)
    return F

def psi_coeff_arrays(lam, S, m, spare):
    lS = lam[S]; mi = m[S]
    LS = np.log(np.abs(lS[:, None] - lS[None, :]) + np.eye(len(S))); SS = np.sign(lS[:, None] - lS[None, :]) + np.eye(len(S))
    out = []
    for a, j in enumerate(S):
        P = np.append(mi, spare[j]); d = lam[j] - P
        logc = np.log(np.abs(d)).sum() - np.log(abs(np.sin(np.pi * lam[j]))) - LS[a].sum()
        sgc = np.prod(np.sign(d)) * np.sign(np.sin(np.pi * lam[j])) * np.prod(SS[a])
        num = P[:, None] - np.delete(lS, a)[None, :]; den = P[:, None] - P[None, :] + np.eye(len(P))
        x = sgc * np.prod(np.sign(num), axis=1) * np.prod(np.sign(den), axis=1) * np.pi * (-1.0) ** (P.astype(int) % 2) \
            * np.exp(logc + np.log(np.abs(num)).sum(1) - np.log(np.abs(den)).sum(1))
        out.append((P.astype(int), x))
    return out

def chain(imax, theta=0.5):
    L = []; x = 1.0
    for i in range(1, imax + 1):
        run = x + np.arange(2 ** i) + (0.0 if i % 2 else theta); L += list(run); x = np.ceil(L[-1] - 1e-9) + 1
    return np.array(L)

def test(lam, name, phases, Mg, eps=0.05, eta=0.015, eps2=0.05, rng=None):
    t0 = time.time(); g = Grid(Mg); N = len(lam); isR = np.abs(lam - np.round(lam)) < 1e-9
    R = np.where(isR)[0]; S = np.where(~isR)[0]; r = np.arange(1, N + 1); blk = np.floor(np.log2(r)).astype(int); nb = blk.max() + 1
    m, spare = matching(lam, isR)
    Psi = np.empty((Mg, len(S)), complex)
    for a, (P, x) in enumerate(psi_coeff_arrays(lam, S, m, spare)):
        Psi[:, a] = g.synth(x.astype(complex), P.astype(float))
    supPsi = np.abs(Psi).max()
    print(f"{name}: N={N}, |S|={len(S)}, max|Psi|={supPsi:.2f}, setup {time.time()-t0:.0f}s", flush=True)
    for kind in phases:
        u = {'random': e(rng.random(N)), 'alternating': np.exp(1j * np.pi * lam),
             'block-sign': np.exp(1j * np.pi * lam) * (-1.0) ** blk}[kind]
        tgt = np.conj(u) / r
        fR = [g.synth(tgt[R[blk[R] == q]], lam[R[blk[R] == q]]) if np.any(blk[R] == q) else np.zeros(Mg, complex) for q in range(nb)]
        FR = damped(fR, eps, 1.0)
        tk = g.at_all(FR, lam[S])
        pS = [Psi[:, blk[S] == q] @ tk[blk[S] == q] for q in range(nb)]
        M1 = max(max(np.abs(p).max() for p in pS), 1e-300); FS1 = damped(pS, eta, M1)
        pS2 = [Psi[:, blk[S] == q] @ tgt[S][blk[S] == q] for q in range(nb)]
        FS2 = damped(pS2, eps2, max(np.abs(p).max() for p in pS2))
        F = FR - FS1 + FS2; P1 = g.at_all(F, lam); P0 = g.at_all(FR + FS2, lam)
        err = r * np.abs(P1 - tgt); err0 = r * np.abs(P0 - tgt)
        byblk = ' '.join(f"{err[blk == q].max():.3f}" for q in range(nb))
        print(f"  {kind:12s} sup|F|={np.abs(F).max():6.2f} err R={err[R].max():.3f} err S={err[S].max():.3f} no F_S': S={err0[S].max():.2f} | by rank block: {byblk}", flush=True)
    print(f"  total {time.time()-t0:.0f}s", flush=True)

if __name__ == '__main__':
    rng = np.random.default_rng(5); th = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
    for imax in [int(x) for x in sys.argv[1].split(',')]:
        test(chain(imax, th), f'chain jump {th}, runs up to 2^{imax}', ['random', 'alternating', 'block-sign'], 2 ** (14 if imax >= 9 else 13), rng=rng)
