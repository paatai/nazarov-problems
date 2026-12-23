# Curated by Paata Ivanisvili
# Independent Monte Carlo for nu_rho(0) and b_rho in the plane, by the Kac-Rice formula at the maximum of |g| inside a component:
#   nu_rho(0) = E[W Phi]/pi,   b_rho = E[W Phi X]/(24 pi),   W = |a_0^2-|a_2|^2|/4,  a_1 = 0,
#   X = H_4(P;V_e) + H_4(R;V_o) + 2 H_2(P;V_e) H_2(R;V_o), truncated at m modes (the limit m -> infinity is b_rho).
# usage: python3 palm_b_rho.py N seed        (nu_rho, b_rho)
#        python3 palm_b_rho.py N seed c2     (test: the coefficient of T^2, E[W Phi (P^2+R^2-V_e-V_o)]/E[W Phi], tends to 0)
import numpy as np, sys
from scipy.special import jv

N, seed = int(float(sys.argv[1])), int(sys.argv[2])
c2 = len(sys.argv) > 3 and sys.argv[3] == 'c2'
rng = np.random.default_rng(seed)
j0 = 2.404825557695773
rhos = np.array([5.0, 5.2, 5.5, 6.0, 6.5, 7.0]); rmax = rhos[-1]
MM = 18; ks = np.array([0] + list(range(2, MM + 1)))
nr, nt = 90, 64
r = np.linspace(0, rmax, nr + 1)[1:]; th = 2 * np.pi * np.arange(nt) / nt
Jr = np.array([jv(k, r) for k in ks]).astype(np.float32)               # (modes, nr)
E = np.exp(1j * np.outer(ks, th)).astype(np.complex64)                  # (modes, nt)
rot = 2 * np.pi * np.arange(48) / 48; Erot = np.exp(1j * np.outer(ks, rot))
ms = [3, 4, 5, 6, 7, 8, 9, 10]
sg = np.array([(-1) ** (k // 2) for k in ks])

tot = np.zeros((len(rhos), 1 + len(ms))); tot2 = np.zeros_like(tot); nacc = np.zeros(len(rhos)); nonstar = 0
B = 20000; coarse = np.arange(0, nt, 8)


def first_zero(A, idx):
    """radius of the first zero of f/a_0 along the directions th[idx]; inf if none before rmax"""
    C = 2 * (A[:, :, None] * E[None, :, idx]).real; C[:, 0, :] *= .5
    F = np.einsum('bkt,kr->btr', C, Jr, optimize=True)                   # (batch, nt, nr)
    neg = F <= 0; i = neg.argmax(2); has = neg.any(2)
    F1 = np.take_along_axis(F, i[:, :, None], 2)[:, :, 0]
    F0 = np.where(i > 0, np.take_along_axis(F, np.maximum(i - 1, 0)[:, :, None], 2)[:, :, 0], 1.0)
    r1 = r[i]; r0 = np.where(i > 0, r[np.maximum(i - 1, 0)], 0.0)
    return np.where(has, r0 + (r1 - r0) * F0 / (F0 - F1 + 1e-30), np.inf)


for b in range(N // B):
    a = np.empty((B, len(ks)), complex); a[:, 0] = np.abs(rng.standard_normal(B))
    a[:, 1:] = (rng.standard_normal((B, len(ks) - 1)) + 1j * rng.standard_normal((B, len(ks) - 1))) / np.sqrt(2)
    keep = a[:, 0] > np.abs(a[:, 1]); a = a[keep]
    A = (a / a[:, :1]).astype(np.complex64)
    q = first_zero(A, coarse); keep = (q + np.roll(q, len(coarse) // 2, 1)).max(1) <= rmax; a, A = a[keep], A[keep]
    if not len(a): continue
    q = first_zero(A, np.arange(nt)); keep = np.isfinite(q).all(1); a, A, q = a[keep], A[keep], q[keep]
    if not len(a): continue
    z = q * np.exp(1j * th)[None, :]
    diam = np.abs(z[:, :, None] - z[:, None, :]).max((1, 2))
    keep = diam <= rmax; a, A, q, diam = a[keep], A[keep], q[keep], diam[keep]
    if not len(a): continue
    # 0 must be the maximum of f on the component; crude test on the polar grid
    C = 2 * (A[:, :, None] * E[None, :, :]).real; C[:, 0, :] *= .5
    F = np.einsum('bkt,kr->btr', C, Jr, optimize=True); F[r[None, None, :] > q[:, :, None]] = -1
    keep = F.max((1, 2)) <= 1 + 1e-5; a, q, diam = a[keep], q[keep], diam[keep]
    if not len(a): continue
    nonstar += (np.abs(np.diff(q, axis=1)).max(1) > 1.0).sum()
    W = np.abs(a[:, 0].real ** 2 - np.abs(a[:, 1]) ** 2) / 4
    U = 2 * (a[:, :, None] * Erot[None] * sg[None, :, None]).real; U[:, 0, :] *= .5
    Xs = []
    for m in ms:
        ev = (ks % 2 == 0) & (ks <= m); od = (ks % 2 == 1) & (ks <= m)
        P, R = U[:, ev].sum(1), U[:, od].sum(1); Ve, Vo = 1 + 2 * (ev.sum() - 1), 2 + 2 * od.sum()
        Xs.append((P**2 + R**2 - Ve - Vo).mean(1) if c2 else (P**4 - 6*Ve*P**2 + 3*Ve**2 + R**4 - 6*Vo*R**2 + 3*Vo**2 + 2*(P**2 - Ve)*(R**2 - Vo)).mean(1))
    vals = np.stack([W] + [W * x for x in Xs], 1)
    for i, rho in enumerate(rhos):
        s = diam <= rho; tot[i] += vals[s].sum(0); tot2[i] += (vals[s] ** 2).sum(0); nacc[i] += s.sum()
n = (N // B) * B
mean = tot / n; err = np.sqrt(np.maximum(tot2 / n - mean ** 2, 0) / n)
if not c2: np.savez(f'/tmp/audit_nsc/palm_{seed}.npz', tot=tot, tot2=tot2, nacc=nacc, n=n)
print(f'N={n} seed={seed} jumps in the polar radius (not star-shaped): {nonstar} of {int(nacc[-1])}')
for i, rho in enumerate(rhos):
    if c2:
        print(f'rho={rho}: accepted {int(nacc[i])}, <P^2+R^2-V> for m={ms}: ' + ' '.join(f'{mean[i,1+q]/mean[i,0]:.3f}({err[i,1+q]/mean[i,0]:.3f})' for q in range(len(ms)))); continue
    print(f'rho={rho}: accepted {int(nacc[i])}, nu={mean[i,0]/np.pi:.3e}({err[i,0]/np.pi:.0e}); 10^4 b_rho for m={ms}: ' +
          ' '.join(f'{1e4*mean[i,1+q]/(24*np.pi):.2f}({1e4*err[i,1+q]/(24*np.pi):.2f})' for q in range(len(ms))))
