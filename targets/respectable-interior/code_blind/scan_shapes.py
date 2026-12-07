"""Search BNP-type weird functions with a larger weirdness gap 1 - ||H_U|| (evidence only).
B = [[alpha, beta], [conj(beta), 1 - alpha]], alpha = 1/2 + Re(sum_{k=1}^d a_k z^k), beta = sum_{k=-d}^d b_k z^k, B > 0 on T.
U = conj(z) Q^{-1} A built as in BNP (bnp_weird.py); ||H_U|| estimated with hankel.py; d_U = 1 always (G_U = A U^*).
"""
import sys
import warnings
warnings.filterwarnings("ignore")
import numpy as np
import bnp_weird as bw
from hankel import HankelProblem

p = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
ntrials = int(sys.argv[2]) if len(sys.argv) > 2 else 60
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
q = 2 * p / (p - 2)
M = 4096
zeta = np.exp(2j * np.pi * np.arange(M) / M)
rng = np.random.default_rng(seed)


def build_general(acoef, bcoef, d):
    Bk = []
    for k in range(d + 1):
        if k == 0:
            Bk.append(np.array([[0.5, bcoef[d]], [np.conj(bcoef[d]), 0.5]], dtype=complex))
        else:
            Bk.append(np.array([[acoef[k - 1] / 2, bcoef[d + k]], [np.conj(bcoef[d - k]), -acoef[k - 1] / 2]], dtype=complex))
    R = bw.left_spectral_factor(Bk, d)
    R = bw.newton_refine(Bk, R, iters=6)
    Psi = bw.poly_eval(R, zeta)
    A = Psi @ np.conj(np.transpose(Psi, (0, 2, 1)))
    Ak = {k: sum(R[i] @ R[i - k].conj().T for i in range(d + 1) if 0 <= i - k <= d) for k in range(-d, d + 1)}
    Ck = {k: sum(Ak[i] @ Ak[k - i] for i in range(-d, d + 1) if -d <= k - i <= d) for k in range(-2 * d, 2 * d + 1)}
    Cpk = [np.conj(Ck[-k]) for k in range(2 * d + 1)]
    R2 = bw.left_spectral_factor(Cpk, 2 * d)
    R2 = bw.newton_refine(Cpk, R2, iters=6)
    Q = bw.poly_eval([r.T for r in R2], zeta)
    U = zeta.conj()[:, None, None] * np.linalg.solve(Q, A)
    err = np.max(np.abs(np.conj(np.transpose(U, (0, 2, 1))) @ U - np.eye(2)))
    errA = np.max(np.abs(Q @ np.conj(np.transpose(Q, (0, 2, 1))) - A @ A))
    return U, A, Q, max(err, errA)


def detB(acoef, bcoef, d):
    alpha = 0.5 + np.real(sum(acoef[k - 1] * zeta ** k for k in range(1, d + 1)))
    beta = sum(bcoef[d + k] * zeta ** k for k in range(-d, d + 1))
    return alpha * (1 - alpha) - np.abs(beta) ** 2


results = []
for trial in range(ntrials):
    d = int(rng.integers(1, 4))
    acoef = (rng.normal(size=d) + 1j * rng.normal(size=d)) * 0.2
    bcoef = (rng.normal(size=2 * d + 1) + 1j * rng.normal(size=2 * d + 1)) * 0.2
    # scale into the positive region with margin
    for scale in np.linspace(1.5, 0.05, 60):
        if detB(acoef * scale, bcoef * scale, d).min() > 0.03:
            acoef, bcoef = acoef * scale, bcoef * scale
            break
    else:
        continue
    try:
        U, A, Q, err = build_general(acoef, bcoef, d)
    except Exception as e:
        continue
    if err > 1e-8:
        continue
    cU = np.fft.fft(U, axis=0) / M
    if np.max(np.abs(cU[M // 4: 3 * M // 4])) > 1e-10:
        continue
    h, _, vals = HankelProblem(U, q, 96).maximize(restarts=3, seed=trial)
    results.append((1 - h, d, acoef, bcoef, vals.max() - vals.min()))
    print(f"trial {trial}: d={d}, gap={1 - h:.5f} (spread {vals.max() - vals.min():.1e}), min det B={detB(acoef, bcoef, d).min():.3f}", flush=True)
results.sort(key=lambda t: -t[0])
print("\nBEST:")
for g, d, a, b, s in results[:5]:
    print(f"gap={g:.5f} d={d} a={np.array2string(a, precision=4)} b={np.array2string(b, precision=4)}")
np.save(f"scan_shapes_best_p{p:g}_s{seed}.npy", np.array([(results[0][1], results[0][2], results[0][3])], dtype=object), allow_pickle=True)
