# Curated by Paata Ivanisvili
"""Independent check of the proof of Theorem 13 / Corollary 14 in constructor_A4.md (floating point, evidence only).

Differences from the constructor's program: Psi_lambda is computed from a linear system (frequencies in -(m(S) u {sigma}), biorthogonality on S,
sum (-1)^n a_n = 0), not from the product formula; the two are compared; all pairings int_I F e(lambda t) dt are computed from Fourier
coefficients (sum c_k sinc(k+lambda)), not by quadrature; m and sigma are produced by the rule of Section 3 and (M1)-(M3) are verified.
Printed quotients (left side)/(bound) must be <= 1."""
import sys
import numpy as np

KAP = 2 + 2 ** .5


def build(blocks):
    """blocks: list of ('R', length) or ('S', [fractional parts]); minimal 1-separated placement from left to right."""
    pts, last = [], 0.
    for kind, arg in blocks:
        if kind == 'R':
            n = np.floor(last + 1 + 1e-12) if pts and abs(last - round(last)) < 1e-15 else np.ceil(last + 1)
            n = n if pts else 0
            pts += list(n + np.arange(arg)); last = pts[-1]
        else:
            for f in arg:
                x = np.floor(last + 1) + f if pts else f
                x = x if x >= last + 1 or not pts else x + 1
                pts.append(x); last = x
    lam = np.array(pts, float); assert np.diff(lam).min() >= 1 - 1e-9, np.diff(lam).min()
    return lam


def matching(lam, K0):
    """rule of Section 3; returns S indices, m, sigma, and the verified constants K1, K2, K3"""
    N = len(lam); isR = np.abs(lam - np.round(lam)) < 1e-13; R = set(int(round(x)) for x in lam[isR]); S = np.where(~isR)[0]; m = {}; s = 0.; i = 0
    while i < N:
        if isR[i]:
            i += 1; continue
        j = i
        while j < N and not isR[j]:
            j += 1
        B = lam[i:j]; L = j - i; assert L <= K0
        d = -np.sum(B - np.floor(B)); p = next(q for q in range(L + 1) if abs(s + d + q) <= .5 + 1e-12)
        for k in range(L):
            m[i + k] = int(np.floor(B[k])) if k < L - p else int(np.ceil(B[k]))
        s += d + p; i = j
    mm = np.array([m[k] for k in S]); used = R | set(mm.tolist()); assert np.all(np.diff(mm) > 0) and not (set(mm.tolist()) & R)
    sg = []
    for k in S:
        n = int(np.round(lam[k])); cand = [n] if n not in used else sorted((q for q in range(n - K0 - 3, n + K0 + 4) if q not in used), key=lambda q: abs(q - lam[k]))
        sg.append(cand[0])
    sg = np.array(sg); D = np.cumsum(mm - lam[S]) if len(S) else np.zeros(1)
    return S, isR, mm, sg, (np.abs(mm - lam[S]).max(), np.abs(D).max(), np.abs(sg - lam[S]).max())


def psi_coeffs(ls, mm, sg):
    """row lambda: coefficients of e(-n t), n in m(S) u {sigma}"""
    n0 = len(ls); base = np.sinc(ls[:, None] - mm[None, :]); out = []
    for i in range(n0):
        P = np.append(mm, sg[i]); A = np.zeros((n0 + 1, n0 + 1)); A[:n0, :n0] = base; A[:n0, n0] = np.sinc(ls - sg[i]); A[n0] = (-1.) ** np.abs(P % 2)
        b = np.zeros(n0 + 1); b[i] = 1; out.append((P, np.linalg.solve(A, b)))
    return out


def psi_product(ls, mm, sg, i, y):
    q = np.ones_like(y); c = 1.
    for k in range(len(ls)):
        if k != i:
            q = q * (y - ls[k]) / (y - mm[k]); c *= (ls[i] - ls[k]) / (ls[i] - mm[k])
    return q * np.sin(np.pi * y) / (y - mm[i]) / (y - sg[i]) * (ls[i] - mm[i]) * (ls[i] - sg[i]) / np.sin(np.pi * ls[i]) / c


def completion(x):
    M = len(x); c = np.fft.fft(x) / M; c[1:M // 2] *= 2; c[M // 2:] = 0
    return np.fft.ifft(c) * M


def pair(F, lam):
    """int_I F e(lam t) dt from the Fourier coefficients of F (grid t = j/M, period 1)"""
    M = len(F); c = np.fft.fft(F) / M; k = np.fft.fftfreq(M, 1 / M); idx = np.abs(c) > 1e-17
    return np.array([np.sum(c[idx] * np.sinc(k[idx] + x)) for x in lam])


def damped(p, eps, A):
    F = np.zeros_like(p[0]); tail = np.zeros_like(p[0]); norms = []
    for q in reversed(p):
        G = np.exp(-eps * tail); F = F + q * G; norms.append(np.sqrt(np.mean(np.abs(G - 1) ** 2))); tail = tail + completion(np.abs(q) / A)
    return F, norms[::-1]


def run(name, lam, K0, eps=.05, M=2 ** 14, seed=0, quiet=False, mat=None):
    lam = lam - np.floor(lam[len(lam) // 2]); N = len(lam); r = np.arange(1, N + 1); S, isR, mm, sg, K = matching(lam, K0) if mat is None else mat(lam); ls = lam[S]; rng = np.random.default_rng(seed)
    Rn = np.round(lam[isR]).astype(int); rR, rS = r[isR], r[S]; Q = int(np.log2(N)) + 1; t = np.arange(M) / M; out = {}
    co = psi_coeffs(ls, mm, sg); kk = np.arange(int(lam[0]) - K0 - 5, int(lam[-1]) + K0 + 6); C = np.zeros((len(kk), len(S)))
    for i, (P, a) in enumerate(co):
        C[P - kk[0], i] += a
    far = np.concatenate([lam[:1] - 30 + np.arange(30), lam[-1:] + np.arange(30)]); ys = np.concatenate([rng.uniform(lam[0] - 20, lam[-1] + 20, 3000), far]) if len(S) else far
    C1 = biorth = orth = prod = 0
    for i, (P, a) in enumerate(co):
        y = np.concatenate([ys, ls[i] + np.linspace(-4, 4, 401), P[np.abs(P - ls[i]) < 9] + 1e-7]); v = np.sinc(y[:, None] - P[None, :]) @ a
        C1 = max(C1, np.max(np.abs(v) * (1 + (y - ls[i]) ** 2))); e = np.sinc(ls[:, None] - P[None, :]) @ a; e[i] -= 1; biorth = max(biorth, np.abs(e).max())
        orth = max(orth, np.abs(np.sinc(Rn[:, None] - P[None, :]) @ a).max() if len(Rn) else 0); z = ys[:300]; prod = max(prod, np.max(np.abs(psi_product(ls, mm, sg, i, z) - np.sinc(z[:, None] - P[None, :]) @ a)))
    out.update({'K1': K[0], 'K2': K[1], 'K3': K[2], 'C1': C1, 'Bessel': np.linalg.norm(C, 2) if len(S) else 0, 'biorth': biorth, 'orth': orth, 'vs product': prod})
    Ps = np.zeros((M, len(S)), complex)
    for i, (P, a) in enumerate(co):
        c = np.zeros(M, complex); np.add.at(c, (-P) % M, a); Ps[:, i] = np.fft.ifft(c) * M
    out['sup Psi'] = np.abs(Ps).max() if len(S) else 0; worst = dict(errR=0, errS=0, supF=0, noCorr=0, q26=0, q25=0, tmax=0)
    for kind in ('random', 'constant', 'alternating', 'block signs', 'Hilbert'):
        u = {'random': np.exp(2j * np.pi * rng.random(N)), 'constant': np.ones(N, complex), 'alternating': np.exp(1j * np.pi * lam), 'block signs': np.exp(1j * np.pi * lam) * (-1.) ** np.floor(np.log2(r)),
             'Hilbert': np.exp(1j * np.pi * lam) * np.where(r < np.median(rS) if len(S) else r < N / 2, 1, -1)}[kind]
        fq = []
        for q in range(Q):
            c = np.zeros(M, complex); sel = (rR >= 2 ** q) & (rR < 2 ** (q + 1)); np.add.at(c, (-Rn[sel]) % M, u[isR][sel] / rR[sel]); fq.append(np.fft.ifft(c) * M)
        FR, nG = damped(fq, eps, 1.); worst['q25'] = max(worst['q25'], max(nG[q] / (KAP * eps * 2 ** (-q / 2)) for q in range(Q)))
        eR = pair(FR, lam[isR]); worst['q25'] = max(worst['q25'], np.max(np.abs(rR * eR - u[isR])) / (4 * KAP * eps)) if len(rR) else worst['q25']
        F = FR.copy()
        if len(S):
            tl = pair(FR, ls); worst['tmax'] = max(worst['tmax'], np.max(rS * np.abs(tl))); worst['noCorr'] = max(worst['noCorr'], np.max(np.abs(rS * tl - u[S])))
            for q in range(Q):
                sel = (rS >= 2 ** q) & (rS < 2 ** (q + 1)); worst['q26'] = max(worst['q26'], np.sqrt(np.sum(np.abs(tl[sel]) ** 2)) * 2 ** (q / 2) * eps / 9)
            A = max(1, out['sup Psi'])
            for b, eta, sign, beta in ((tl, .3 * eps, -1, None), (u[S] / rS, eps, 1, 1.)):
                p = [Ps[:, (rS >= 2 ** q) & (rS < 2 ** (q + 1))] @ b[(rS >= 2 ** q) & (rS < 2 ** (q + 1))] for q in range(Q)]; nrm = max(np.abs(x).max() for x in p); F = F + sign * damped(p, eta, max(nrm, 1e-300))[0]
        P = pair(F, lam); e = np.abs(r * P - u); worst['errR'] = max(worst['errR'], e[isR].max() if len(rR) else 0); worst['errS'] = max(worst['errS'], e[S].max() if len(S) else 0); worst['supF'] = max(worst['supF'], np.abs(F).max())
    out.update(worst)
    if not quiet:
        print("%-46s N=%4d |S|=%3d K1,K2,K3=%.2f %.2f %.2f | C1=%.2f Bessel=%.2f sup|Psi|=%.2f | biorth %.0e orth %.0e product %.0e | (2.5) %.2f (2.6) %.3f | max r|t|=%.2f | r*err R %.3f S %.3f (uncorrected %.2f) sup|F|=%.2f"
              % (name, N, len(S), *K, out['C1'], out['Bessel'], out['sup Psi'], biorth, orth, prod, out['q25'], out['q26'], out['tmax'], out['errR'], out['errS'], out['noCorr'], out['supF']), flush=True)
    return out


if __name__ == '__main__':
    rng = np.random.default_rng(2); only_last = len(sys.argv) > 1
    if only_last:
        bl = sum(([('R', 2 ** i), ('S', [.5] * 16)] for i in range(3, 10)), []); run("runs 2^i, blocks of 16", build(bl), 16, M=2 ** 15); sys.exit()
    print("A. one exception between two long runs, any position, also very close to the coset")
    for f in (1e-9, .1, .5, .9, 1 - 1e-9):
        run("run 60, f=%g, run 200" % f, build([('R', 60), ('S', [f]), ('R', 200)]), 1)
    print("B. the runs get longer (f=1/2)")
    for A in (15, 60, 250, 1000):
        run("run %d, f=.5, run %d" % (A, 3 * A), build([('R', A), ('S', [.5]), ('R', 3 * A)]), 1, M=2 ** 15)
    print("C. periodic exceptions")
    for l in (1, 3, 10, 40):
        run("(run %d, f=.5) periodic" % l, build([('R', l), ('S', [.5])] * int(300 / (l + 1))), 1)
    run("(run 3, f=.999, .001 alternately)", build([('R', 3), ('S', [.999]), ('R', 3), ('S', [.001])] * 35), 1)
    print("D. longer defect blocks, random fractional parts")
    for K0 in (2, 4, 8):
        bl = []
        for i in range(12):
            bl += [('R', int(rng.integers(1, 40))), ('S', list(np.sort(rng.random(K0))))]
        run("random runs, blocks of %d" % K0, build(bl), K0)
    print("E. dyadic runs with one defect block of K0 per dyadic scale, f=1/2")
    for K0 in (1, 4):
        bl = []
        for i in range(3, 10):
            bl += [('R', 2 ** i), ('S', [.5] * K0)]
        run("runs 2^i, blocks of %d" % K0, build(bl), K0, M=2 ** 15)
