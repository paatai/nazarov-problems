#!/usr/bin/env python3
"""Hostile audit C: dimension-one checks (constructor_C §5).
Paper numbering (version 3): symbol H of Section 10, Theorems Q and S (D = D(kappa) of Lemma geometric).  Evidence only.

(1) Lemma 5.1: Beta form vs product form of H at complex z in 0<Re z<beta.
(2) Lemma 5.3: Re H > 0 on a fine grid of the closed strip beta <= Re z <= 1+beta/2 (incl. near the pole and large Im).
(3) Lemma 5.2 / Theorem C5: D(kappa) by direct summation (cancellation-free form) vs the Poisson formula;
    D > 0 on a fine grid of (beta, 1+beta/2] for lam in {1.01, 1.1, 2, 10, 1e3, 1e6}; zero of D above 1+beta/2.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 20


def H_closed(b, z):
    cb = 2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b)
    return cb * mp.gamma(z) * mp.gamma(b - z) * mp.rgamma(b / 2 - z) * mp.rgamma(1 + z - b / 2)


def H_beta(b, z):
    return mp.beta(z, 1 - b) - mp.beta(b - z, 1 - b)


def D_direct(b, lam, kap):
    """D = sum_m lam^{m kap}[k(lam - lam^m) - k(1 - lam^m)], k(0)=0, in double precision, stable forms."""
    L = np.log(lam)
    M1 = int(np.ceil(40 / (kap * L))) + 5
    M2 = int(np.ceil(40 / ((1 + b - kap) * L))) + 5
    tot = (lam - 1) ** (-b) * (1 + lam ** kap)          # m = 0 and m = 1
    m = np.arange(-M1, 0)
    q = np.exp(m * L)
    tot += np.sum(np.exp(m * L * kap) * ((lam - q) ** (-b) - (1 - q) ** (-b)))
    m = np.arange(2, M2 + 1)
    q = np.exp(m * L)
    # (q-1)^{-b} - (q-lam)^{-b} = (q-lam)^{-b} * expm1(-b*log1p((lam-1)/(q-lam)))  [negative]
    br = np.exp(-b * np.log(q - lam)) * np.expm1(-b * np.log1p((lam - 1) / (q - lam)))
    # summand = lam^{m kap} * br ; compute in log form to avoid overflow
    tot += np.sum(np.sign(br) * np.exp(m * L * kap + np.log(np.abs(br))))
    # tail m > M2: ~ -b(lam-1) q^{kap-1-b}
    r = np.exp((kap - 1 - b) * L)
    tot += -b * (lam - 1) * r ** (M2 + 1) / (1 - r)
    return tot


def D_poisson(b, lam, kap, N=4000):
    eps = mp.log(lam)
    tot = H_closed(b, mp.mpf(kap))
    terms = []
    for n in range(1, N + 1):
        t = mp.re(H_closed(b, mp.mpc(kap, -2 * mp.pi * n / eps)))
        terms.append(t)
        tot += 2 * t
    # tail: Re H(kap - i xi) ~ C xi^{b-2}; fit C from last term
    C = terms[-1] / (2 * mp.pi * N / eps) ** (b - 2)
    tail = 2 * C * (2 * mp.pi / eps) ** (b - 2) * mp.zeta(2 - b, N + 1)
    return float((mp.power(lam, kap - b) - 1) / eps * (tot + tail))


if __name__ == "__main__":
    out = ["# halfline_direct.py (hostile audit C)"]
    for b in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8'), mp.mpf('0.95')]:
        # (1)
        errs = []
        for z in [mp.mpc(b / 5, 0.7), mp.mpc(b / 2, -3), mp.mpc(0.9 * b, 11)]:
            errs.append(float(abs(H_closed(b, z) - H_beta(b, z)) / abs(H_beta(b, z))))
        out.append(f"beta={b}: (1) rel err product vs Beta form at 3 points: {max(errs):.2e}")
        # (2) Re H on strip
        mn, arg_at = mp.inf, None
        neg = 0
        kgrid = [b + (1 + b / 2 - b) * mp.mpf(i) / 60 for i in range(0, 61)]
        xis = [mp.mpf(10) ** e for e in np.linspace(-6, 5, 111)]
        for k in kgrid:
            for xi in xis:
                if k == b and xi < mp.mpf('1e-12'):
                    continue
                v = mp.re(H_closed(b, mp.mpc(k, -xi)))
                # normalise by the asymptotic size xi^{b-2} for large xi
                scale = 1 if xi < 1 else xi ** (b - 2)
                if v <= 0:
                    neg += 1
                if v / scale < mn:
                    mn, arg_at = v / scale, (float(k), float(xi))
        out.append(f"   (2) Re H on 61x111 grid of strip (xi in [1e-6,1e5]): #nonpositive={neg}, min normalised Re H={mp.nstr(mn,5)} at {arg_at}")
        # Re H(kappa) on real line, near right edge and near pole
        out.append(f"   (2') H(beta+1e-6)={mp.nstr(H_closed(b, b+mp.mpf('1e-6')),6)}, H(1+beta/2-1e-6)={mp.nstr(H_closed(b,1+b/2-mp.mpf('1e-6')),6)}, H(1+beta/2)={mp.nstr(H_closed(b,1+b/2),3)}")
        # (3) D
        bf = float(b)
        for lam in [1.01, 1.1, 2.0, 10.0, 1e3, 1e6]:
            ks = np.linspace(bf + 1e-3, 1 + bf / 2, 80)
            Dd = np.array([D_direct(bf, lam, k) for k in ks])
            msg = f"   (3) lam={lam:g}: min D_direct on 80-pt grid of (beta,1+beta/2] = {Dd.min():.6e}"
            if lam in (1.1, 2.0, 10.0):
                kk = [bf + 0.05, 1 + bf / 2, 1 + 0.75 * bf]
                cmp_ = [(D_direct(bf, lam, k), D_poisson(bf, lam, k, N=1500)) for k in kk]
                msg += "; direct vs Poisson at kappa=beta+.05,1+beta/2,1+.75beta: " + "; ".join(f"{x:.10f}/{y:.10f}" for x, y in cmp_)
            # sign change above 1+beta/2
            kk2 = np.linspace(1 + bf / 2 + 1e-4, 1 + bf - 1e-3, 60)
            D2 = np.array([D_direct(bf, lam, k) for k in kk2])
            sc = np.where(np.diff(np.sign(D2)) != 0)[0]
            msg += f"; sign changes on (1+beta/2,1+beta): {len(sc)}" + (f" near {kk2[sc[0]]:.4f}" if len(sc) else "")
            out.append(msg)
    # paper's value kappa* = 1.27094647737 for beta=0.5, lam=2
    out.append(f"D_direct(0.5, 2, 1.27094647737) = {D_direct(0.5, 2.0, 1.27094647737):.3e}")
    print("\n".join(out))
