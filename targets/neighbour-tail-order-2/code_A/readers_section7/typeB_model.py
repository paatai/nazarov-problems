# Curated by Paata Ivanisvili
"""Linear model near a stop (Section 7.9, type B).

Units: Lambda = 1 (so |zeta| is of order 1, lengths are in units of 1/Lambda).
Stop at r = 0, q = 0:  X_a = (x_c/sqrt2) e^{-lp r},  X_b = (x_c/sqrt2) e^{lam r},  lam = lp + 2,
direction X = X_a e_a + X_b e_b,  e_a = 1, e_b = i*kappa,  zeta e_a = zeta = a + i b.
h = e^{zeta (z-q)} (z-q)^m.   V(0) = 0; from the right for r<0, from the left for r>0.
W = w^{1/2} V,  w^{1/2} = e^r/x = e^rho;   Q = int [ Im(conj(W) g) + |W|^2 alpha' ] dr,  g = w^{1/2} V'.
"""
import numpy as np

S2 = np.sqrt(2.0)


def curve(r, xc, lp, kappa):
    lam = lp + 2.0
    Xa = xc / S2 * np.exp(-lp * r)
    Xb = xc / S2 * np.exp(lam * r)
    if abs(lp) > 1e-12:
        a_disp = -xc / S2 * np.expm1(-lp * r) / lp      # int_0^r Xa
    else:
        a_disp = xc / S2 * r
    b_disp = xc / S2 * np.expm1(lam * r) / lam          # int_0^r Xb
    X = Xa + 1j * kappa * Xb
    d = a_disp + 1j * kappa * b_disp                    # gamma - q
    x = np.abs(X)
    aldot = kappa * 2 * (1 + lp) * Xa * Xb / x ** 2     # c_I = kappa |F| sin(2 beta), |F| = 1+lp
    cR = (1 + lp) * (Xa ** 2 - Xb ** 2) / x ** 2
    return X, d, x, aldot, cR


def side(r, xc, lp, kappa, zeta, ms, backward):
    """r: increasing grid on one side of 0 (excluding 0). returns dict of per-m arrays"""
    X, d, x, aldot, cR = curve(r, xc, lp, kappa)
    rho = r - np.log(x)
    out = []
    logd = np.log(np.abs(d))
    argd = np.unwrap(np.angle(d))
    for m in ms:
        J = (zeta * d).real - r + m * logd
        y = zeta * X + m * X / d
        ph = (zeta * d).imag + m * argd
        out.append((J, y, ph))
    return X, d, x, aldot, cR, rho, out


def matrix(xc, lp, kappa, zeta, ms, n=400001, exit_side=True, depth=60.0, rmin=None):
    """Return matrix Q_{jl} and main terms, all normalised by e^{-Psi_j - Psi_l}"""
    ms = list(ms)
    # coarse scan to find ranges
    rr = -np.geomspace(1e-6, 1e6 if lp < 1e-3 else min(1e6, 60.0 / lp + 200), 400001)[::-1]
    X, d, x, al, cR, rho, out = side(rr, xc, lp, kappa, zeta, ms, True)
    Jin = [o[0] for o in out]
    ranges = {}
    maxin = [np.nanmax(j) for j in Jin]
    if exit_side:
        rp = np.geomspace(1e-6, (np.log(1e4 * max(ms) / xc) + 5) / (lp + 2.0) * 1.0, 400001)
        X2, d2, x2, al2, cR2, rho2, out2 = side(rp, xc, lp, kappa, zeta, ms, False)
        Jex = [o[0] for o in out2]
        maxex = [np.nanmax(j) for j in Jex]
    else:
        maxex = [-np.inf] * len(ms)
    Psi = [max(a, b) for a, b in zip(maxin, maxex)]
    res = {}
    Q = np.zeros((len(ms), len(ms)), complex)
    Main = np.zeros(len(ms))
    Mdiag = np.zeros(len(ms))
    info = dict(maxin=maxin, maxex=maxex)

    def do(rgrid, backward):
        X, d, x, al, cR, rho, out = side(rgrid, xc, lp, kappa, zeta, ms, backward)
        dr = np.diff(rgrid)
        Ws, gs = [], []
        for k, (J, y, ph) in enumerate(out):
            amp = np.exp(J - Psi[k]) / x           # |w^{1/2} E| e^{-Psi}
            E = amp * np.exp(1j * ph)
            g = y * E
            W = np.zeros_like(g)
            f = np.exp(-np.diff(rho))             # e^{rho_n - rho_{n+1}}
            # stable blockwise cumulation: W' = rho' W + g
            nb = max(1, int(np.ceil((rho.max() - rho.min()) / 200.0)))
            edges = np.unique(np.linspace(0, len(rho) - 1, 4 * nb + 1).astype(int))
            W = np.zeros_like(g)
            if backward:
                acc = 0j
                for i1, i0 in zip(edges[:0:-1], edges[-2::-1]):
                    rb = rho[i0:i1 + 1]; er = np.exp(-(rb - rb[-1]))
                    S = er * g[i0:i1 + 1]
                    inc = 0.5 * dr[i0:i1] * (S[1:] + S[:-1])
                    C = np.concatenate([np.cumsum(inc[::-1])[::-1], [0]])
                    W[i0:i1 + 1] = (acc - C) / er
                    acc = W[i0]
            else:
                acc = 0j
                for i0, i1 in zip(edges[:-1], edges[1:]):
                    rb = rho[i0:i1 + 1]; er = np.exp(-(rb - rb[0]))
                    S = er * g[i0:i1 + 1]
                    inc = 0.5 * dr[i0:i1] * (S[1:] + S[:-1])
                    C = np.concatenate([[0], np.cumsum(inc)])
                    W[i0:i1 + 1] = (acc + C) / er
                    acc = W[i1]
            Ws.append(W)
            gs.append(g)
            dens = amp ** 2 * np.abs(y) ** 2 / np.abs(y - 2) ** 2 * (y.imag + al)
            Main[k] += np.sum(0.5 * dr * (dens[1:] + dens[:-1]))
            dd = amp ** 2 * (1 + x)
            Mdiag[k] += np.sum(0.5 * dr * (dd[1:] + dd[:-1]))
        for j in range(len(ms)):
            for l in range(len(ms)):
                q = (np.conj(Ws[j]) * gs[l] - Ws[l] * np.conj(gs[j])) / 2j + np.conj(Ws[j]) * Ws[l] * al
                Q[j, l] += np.sum(0.5 * dr * (q[1:] + q[:-1]))
        return Ws, gs, x

    # incoming fine grid
    keep = np.zeros_like(rr, bool)
    for k in range(len(ms)):
        keep |= (Jin[k] >= Psi[k] - depth)
    if keep.any():
        i0, i1 = np.where(keep)[0][[0, -1]]
        lo, hi = rr[max(i0 - 1, 0)], rr[min(i1 + 1, len(rr) - 1)]
        do(np.linspace(lo - 3.0, hi, n), True)
    if exit_side:
        keep = np.zeros_like(rp, bool)
        for k in range(len(ms)):
            keep |= (Jex[k] >= Psi[k] - depth)
        if keep.any():
            i0, i1 = np.where(keep)[0][[0, -1]]
            lo, hi = rp[max(i0 - 1, 0)], rp[min(i1 + 1, len(rp) - 1)]
            do(np.linspace(lo, hi + 1.0, n), False)
    return Q, Main, Mdiag, info


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    print("   lp      xc      kappa  zeta            m   side  Q/Main   sign(Q)*sign(b)   Q/Mdiag  maxin-maxex")
    bad = 0
    for trial in range(60):
        lp = rng.choice([0.0, 0.0, 0.01, 0.1, 0.5, 1.0, 3.0])
        kappa = rng.choice([-1, 1])
        mod = rng.uniform(1, 2)
        th = rng.uniform(0.05, np.pi / 2 - 0.05) * rng.choice([-1, 1])
        zeta = mod * np.exp(1j * th)          # a > 0
        a, b = zeta.real, zeta.imag
        m = int(rng.choice([20, 50, 200, 800]))
        if lp == 0:
            # need a - 1/Xa > 0 :  Xa = xc/sqrt2 > 1/a
            xc = S2 / a * rng.uniform(1.05, 6)
        else:
            xc = 10 ** rng.uniform(-6, 0.5)
        ex = (kappa * b > 0)
        Q, Main, Md, info = matrix(xc, lp, kappa, zeta, [m], exit_side=ex)
        q = Q[0, 0].real
        s = np.sign(q) * np.sign(b)
        if s <= 0:
            bad += 1
        print(f"{lp:6.3f} {xc:9.2e} {kappa:4d}  {zeta.real:6.3f}{zeta.imag:+6.3f}i {m:5d}  {'both' if ex else 'in  '} "
              f"{q/Main[0]:8.4f}   {s:4.0f}   {abs(q)/Md[0]:9.3e}   {info['maxin'][0]-info['maxex'][0]:9.2f}")
    print("number of sign violations:", bad)
