"""2D experiments: e(t) = t |{M_S chi_E > t}| / |E| (rigorous bracket, continuous M_S of the pixel set)
for sets built from the integer hierarchical set A = hier_int(2, delta, K, q):
  product   E = A x A
  stripes   E = {(r,c): r+c in A, |r-c| <= L}            (45-degree stripes, truncated)
  diamond   E = {(r,c): r+c in A, r-c+off in A}           (45-degree rotated product)
compared with the 1D curves of A: continuous box operator (exact) and discrete trapezoid operator.
Also the truncated integral R_p(t0) = int_{t0}^1 p t^(p-2) e(t) dt divided by its ideal value."""
import sys, time
import numpy as np
from strong2d import strong_bracket, e_bracket, touches
from trap1d import hier_int, trap_max, e_curve, Rp
from oned import level_data


def build(kind, A_cells, ell, margin, L=None):
    inA = np.zeros(4 * ell + 8 * margin + 10, bool)
    for (a, b) in A_cells:
        inA[a:b] = True
    if kind == "product":
        N = ell + 2 * margin
        row = np.zeros(N, bool); row[margin:margin + ell] = inA[:ell]
        return np.outer(row, row).astype(float)
    if kind == "stripes":
        u0 = L + 2 * margin
        N = 2 * margin + (ell + 2 * L) // 2 + 2
        r = np.arange(N)[:, None]; c = np.arange(N)[None, :]
        u = r + c - u0
        ok = (u >= 0) & (u < ell) & (np.abs(r - c) <= L)
        return (ok & inA[np.clip(u, 0, len(inA) - 1)]).astype(float)
    if kind == "diamond":
        N = ell + 2 * margin
        r = np.arange(N)[:, None] - margin; c = np.arange(N)[None, :] - margin
        u = r + c - ell // 2; v = r - c + ell // 2
        ok = (u >= 0) & (u < ell) & (v >= 0) & (v < ell)
        f = (ok & inA[np.clip(u, 0, len(inA) - 1)] & inA[np.clip(v, 0, len(inA) - 1)]).astype(float)
        return f
    raise ValueError(kind)


if __name__ == "__main__":
    delta, K, q = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    kinds = sys.argv[4].split(",")
    Lfac = float(sys.argv[5]) if len(sys.argv) > 5 else 3.0
    A, ell, gaps = hier_int(2, delta, K, q)
    EA = 2 ** K * q
    rhoK = EA / ell
    ts = np.linspace(max(0.3, 1.05 * rhoK), 0.99, 200)
    tshow = [0.95, 0.9, 0.85, 0.8, 0.75, 0.7, 0.65, 0.6, 0.5, 0.4]
    tshow = [t for t in tshow if t >= ts[0]]
    # 1D reference curves
    s = np.array([a for a, b in A], float); e = np.array([b for a, b in A], float)
    ebox = np.array([t * level_data(s, e, t)[2] / EA for t in ts])
    g = np.zeros(3 * ell); g[ell:2 * ell] = 0
    for (a, b) in A:
        g[ell + a: ell + b] = 1.0
    etrap = e_curve(trap_max(g, ell + 2, False), EA, ts)
    print(f"A: delta={delta} K={K} q={q} ell={ell} |A|={EA} rho_K={rhoK:.3f} gaps={gaps}")
    print("   t        :", " ".join(f"{t:6.3f}" for t in tshow))
    idx = [int(np.argmin(abs(ts - t))) for t in tshow]
    print("   1D box   :", " ".join(f"{ebox[i]:6.3f}" for i in idx))
    print("   1D trap  :", " ".join(f"{etrap[i]:6.3f}" for i in idx))
    res = {"1D box": (ebox, ebox), "1D trap": (etrap, etrap)}
    for kind in kinds:
        margin = int(0.6 * ell) if kind != "stripes" else int(0.4 * ell)
        L = int(Lfac * ell)
        f = build(kind, A, ell, margin, L)
        Em = f.sum()
        t0 = time.time()
        lo, hi = strong_bracket(f)
        elo, ehi = e_bracket(lo, hi, Em, ts)
        tch = touches(hi, ts[0])
        print(f"   {kind:8s} (N={f.shape[0]}, |E|={Em:.0f}, {time.time()-t0:.1f}s, boundary_touch@t0={tch}"
              + (f", L={L}" if kind == "stripes" else "") + ")")
        print("      low   :", " ".join(f"{elo[i]:6.3f}" for i in idx))
        print("      up    :", " ".join(f"{ehi[i]:6.3f}" for i in idx), flush=True)
        res[kind] = (elo, ehi)
    for p in (1.5, 2.0, 3.0):
        ideal = p * (1 - ts[0] ** (p - 1)) / (p - 1)
        cells = "  ".join(f"{k}: [{Rp(ts, a, p)/ideal:.4f}, {Rp(ts, b, p)/ideal:.4f}]" for k, (a, b) in res.items())
        print(f"   p={p} R_p(t0={ts[0]:.3f})/ideal: {cells}")
