"""Curated by Paata Ivanisvili.  Hostile audit of supplement_D.md (N013): identities on random discrete measures (independent of code_A).

Checked: (D2), (D3), (D1) for random commutators of rank r with sum conj(a_j) b_j = 0; the converse (rank <= r+1); Lemma D0 (trace formula);
the conjugation J f = exp(-ix) conj(f) with J U J = U*, J V J = V* and J a(V) J = a(V)* (own proof of Corollary D2);
the truncated Toeplitz case r = 2, a_1 = e_{-1}, b_1 = f, a_2 = e_{-1} conj f, b_2 = -1: then alpha_1 is constant, X = g(U) + h(V).
Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -u check_D.py   (uses the class Dual of check_A3.py)
"""
import numpy as np
from check_A3 import Dual

rng = np.random.default_rng(11); cn = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)


class Ops:
    """functions on the atoms are column vectors of values; adjoints with respect to mu, nu."""
    def __init__(s, n):
        d = s.d = Dual(list(rng.uniform(-3, 3, n)), rng.exponential(1, n)); s.x = np.array([float(a) for a in d.x]); s.m, s.nu, s.w = d.m, d.nu, d.w
        s.Ps = d.Phs * np.sqrt(np.outer(1 / d.nu, d.m)); s.P = d.Phs.conj().T * np.sqrt(np.outer(1 / d.m, d.nu))      # Phi^*, Phi on values
        s.e = lambda k: np.exp(1j * k * s.x); s.U = np.diag(s.e(1)); s.one = np.ones(n)
        s.V = s.U - 2 * np.outer(s.one, s.m * s.e(1))                                                                   # V f = U f - 2 (f, e_{-1}) 1

    def ip(s, f, g): return (f * g.conj() * s.m).sum()
    def fV(s, al): return s.P @ np.diag(al) @ s.Ps


def data(o, r):
    n = len(o.x); a, b = cn(n, r), cn(n, r); b[:, -1] = -(a.conj() * b)[:, :-1].sum(1) / a[:, -1].conj(); return a, b


def alphas(o, a):
    A = [0.5 * o.e(1) * a[:, j] - o.ip(o.e(1) * a[:, j], o.one) for j in range(a.shape[1])]; return [(o.Ps @ v).conj() for v in A]


for n, r in ((8, 2), (15, 3), (25, 4), (25, 5)):
    o = Ops(n); a, b = data(o, r); K = (b @ a.conj().T) * o.m[None, :]; z = o.e(1); D = z[None, :] - z[:, None]; np.fill_diagonal(D, 1)
    X = K / D; np.fill_diagonal(X, cn(n)); al = alphas(o, a); m = X @ o.one
    e1 = np.abs(X @ o.U - o.U @ X - K).max(); vv = np.abs(o.V - o.P @ np.diag(np.exp(1j * o.w)) @ o.Ps).max()
    e2 = max(np.abs(o.P @ al[j] + 0.5 * o.e(-1) * a[:, j].conj()).max() for j in range(r)); e3 = e4 = 0
    for k in range(-4, 5):
        p = o.e(k); e4 = max(e4, np.abs(X @ p - m * p - sum(b[:, j] * (o.fV(al[j]) @ p) for j in range(r))).max())
        for j in range(r): e3 = max(e3, np.abs(o.fV(al[j]) @ (o.U @ p) - o.U @ (o.fV(al[j]) @ p) - 2 * o.ip(p, o.e(-1)) * (o.P @ al[j]) - o.ip(p, a[:, j])).max())
    zt = 0.6 * np.exp(0.7j); R = 1 / (1 - np.conj(zt) * z); om = (1 - np.conj(zt) * z) / (1 - zt / z)
    G = (1 - abs(zt) ** 2) * np.diag(om * R) @ K @ np.diag(R); q = np.ones(n) * (a.conj() * cn(n, r)).sum(1)
    b2 = cn(n, r); K2 = (b2 @ a.conj().T) * o.m[None, :]; G2 = (1 - abs(zt) ** 2) * np.diag(om * R) @ K2 @ np.diag(R)
    tr = abs(np.trace(G2) - ((1 - abs(zt) ** 2) / abs(1 - np.conj(zt) * z) ** 2 * (a.conj() * b2).sum(1) * o.m).sum())
    Y = np.diag(cn(n)) + sum(np.diag(cn(n)) @ o.fV(cn(n)) for _ in range(r)); C = (Y @ o.U - o.U @ Y) * np.sqrt(np.outer(o.m, 1 / o.m)); s = np.linalg.svd(C, compute_uv=False)
    f = cn(n); J = lambda g: o.e(-1) * g.conj(); aV = o.fV(cn(n)); adj = lambda T: (T.conj().T * o.m[None, :]) / o.m[:, None]
    j1 = np.abs(J(o.U @ J(f)) - adj(o.U) @ f).max(); j2 = np.abs(J(o.V @ J(f)) - adj(o.V) @ f).max(); j3 = np.abs(J(aV @ J(f)) - adj(aV) @ f).max()
    print(f"n={n} r={r}: commutator {e1:.0e}, V=Phi M Phi* {vv:.0e}, (D2) {e2:.0e}, (D3) {e3:.0e}, (D1) {e4:.0e}, trace in D0 {tr:.0e}, converse: s_(r+1)={s[r]:.1e} s_(r+2)={s[r + 1]:.0e}, JUJ-U* {j1:.0e}, JVJ-V* {j2:.0e}, Ja(V)J-a(V)* {j3:.0e}")
o = Ops(14); f = cn(14); a = np.stack([o.e(-1), o.e(-1) * f.conj()], 1); al = alphas(o, a)
print("truncated Toeplitz case: alpha_1 constant:", np.round(al[0][:4], 12), " spread", f"{np.ptp(al[0].real) + np.ptp(al[0].imag):.0e}")
