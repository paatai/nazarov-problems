"""Hostile audit B: independent check of Lemma C of constructor_B.md (evidence only).

Differences from code_B/check_lemmaC.py:
  * E_j is seeded from the Bessel form E_j(t) = j! (2/x)^j J_j(x), x = sqrt(lam t) (I_j for lam < 0), at j = N, N+1, and then
    obtained by the (stable, downward) recurrence E_{j-1} = E_j - lam t/(4 j (j+1)) E_{j+1}, checked against the series;
  * u_z is obtained by high-precision central differences of u = F/phi (mpmath, 80 digits), not from the closed formula of
    Lemma C, Step 1;
  * phi = c * J0(sqrt(lam)|z|) (or c * I0) with c chosen so that beta = |m(z*)| is large (about 0.6). This makes the term
    m * (phase error of u_z) visible. With beta ~ 0.01 (as in the lam = 0.5 run of code_B) the ratio Q is dominated by
    |grad m| and says little about the N-dependence;
  * we report eta := u_z / (e^{i alpha} delta^{-N} zeta^{N-1} / (2 phi)) - 1 itself, against the proved bound a(delta/r + r),
    and Q = |mu - b (conj(zeta)/zeta)^{N-1}| / (delta/r + r) against the proved A, for N up to 2000, at radii r in the proved
    range [C1 delta, r1] and also on [2 delta, 1/4].
Usage: python3 lemmaC_indep.py
"""
import random
import mpmath as mp

mp.mp.dps = 80
ZS = mp.mpc("0.3", "0.1")
S_RAD = mp.mpf("0.5")


def make_phi(lam, c):
    lam = mp.mpf(lam)
    k = mp.sqrt(abs(lam))
    if lam > 0:
        return lambda z: c * mp.besselj(0, k * abs(z))
    return lambda z: c * mp.besseli(0, k * abs(z))


def E_top(j, t, lam):
    x = mp.sqrt(abs(lam) * t)
    if lam > 0:
        return mp.factorial(j) * (2 / x) ** j * mp.besselj(j, x)
    return mp.factorial(j) * (2 / x) ** j * mp.besseli(j, x)


def E_all(N, t, lam):
    """[E_0(t), ..., E_{N+1}(t)]."""
    lam = mp.mpf(lam)
    E = [mp.mpf(0)] * (N + 2)
    E[N + 1] = E_top(N + 1, t, lam)
    E[N] = E_top(N, t, lam)
    for j in range(N, 0, -1):
        E[j - 1] = E[j] - lam * t / (4 * j * (j + 1)) * E[j + 1]
    return E


def E_series(j, t, lam, K=60):
    y = -mp.mpf(lam) * t / 4
    return mp.fsum(mp.factorial(j) / (mp.factorial(k) * mp.factorial(j + k)) * y ** k for k in range(K))


def F(z, N, alpha, delta, lam):
    zeta = z - ZS
    E = E_all(N, abs(zeta) ** 2, lam)
    ea = mp.expj(alpha)
    return mp.re(mp.fsum(ea / j * (zeta / delta) ** j * E[j] for j in range(1, N + 1)))


def quantities(N, alpha, delta, r, th, lam, c):
    phi = make_phi(lam, c)
    zeta = r * mp.expj(th)
    z = ZS + zeta
    hstep = r * mp.mpf(10) ** (-25)
    u = lambda w: F(w, N, alpha, delta, lam) / phi(w)
    ux = (u(z + hstep) - u(z - hstep)) / (2 * hstep)
    uy = (u(z + 1j * hstep) - u(z - 1j * hstep)) / (2 * hstep)
    uz = (ux - 1j * uy) / 2
    model_uz = mp.expj(alpha) * delta ** (-N) * zeta ** (N - 1) / (2 * phi(z))
    eta = uz / model_uz - 1
    pz = phi(z)
    m = (1 - pz ** 2) / (1 + pz ** 2)
    mu = m * mp.conj(uz) / uz
    ps = phi(ZS)
    ms = (1 - ps ** 2) / (1 + ps ** 2)
    b = ms * mp.expj(-2 * alpha)
    mu0 = b * (mp.conj(zeta) / zeta) ** (N - 1)
    e = delta / r + r
    return abs(eta) / e, abs(mu - mu0) / e, float(ms)


def proved_constants(lam, c):
    """G, a, A, k_phi, C1, r1 of (2.1). phi radial and |grad phi|/phi increasing in |z|, so G is attained at |z*| + s/2."""
    lamf = mp.mpf(lam)
    k = mp.sqrt(abs(lamf))
    rho = abs(ZS) + S_RAD / 2
    G = k * mp.besselj(1, k * rho) / mp.besselj(0, k * rho) if lamf > 0 else k * mp.besseli(1, k * rho) / mp.besseli(0, k * rho)
    phi = make_phi(lam, c)
    kphi = max(abs((1 - phi(mp.mpf(x) / 400) ** 2) / (1 + phi(mp.mpf(x) / 400) ** 2)) for x in range(401))
    Lam = abs(lamf) / 4 * mp.exp(abs(lamf) / 4)
    a = 4 + 24 * G
    A = G + 4 * a
    C1 = max(4 * a, 4 * A / (1 - kphi ** 2))
    r1 = min(S_RAD / 2, 1 / (1 + 3 * Lam), 1 / (4 * a), (1 - kphi ** 2) / (4 * A))
    return dict(G=float(G), a=float(a), A=float(A), kphi=float(kphi), C1=float(C1), r1=float(r1), Lam=float(Lam))


if __name__ == "__main__":
    random.seed(12345)
    lines = []
    # sanity: recurrence versus series
    for lam in [1.0, -1.0, 3.0]:
        E = E_all(40, mp.mpf("0.07"), lam)
        err = max(abs(E[j] - E_series(j, mp.mpf("0.07"), lam)) for j in range(0, 41))
        lines.append(f"recurrence vs series, lam={lam}, t=0.07, j<=40: max abs diff = {mp.nstr(err, 3)}")
    print("\n".join(lines), flush=True)
    for lam, c in [(1.0, 2), (-1.0, mp.mpf("0.5")), (3.0, 2)]:
        pc = proved_constants(lam, c)
        lines.append(f"lam={lam} phi={mp.nstr(c, 3)}*{'J0' if lam > 0 else 'I0'}: " + ", ".join(f"{k}={v:.4g}" for k, v in pc.items()))
        print(lines[-1], flush=True)
        delta_proved = mp.mpf(pc["r1"]) / (4 * pc["C1"])
        for N in [1, 2, 5, 20, 100, 500, 2000]:
            worst = {"proved": [0, 0], "wide": [0, 0]}
            for rng_name, delta in [("proved", delta_proved), ("wide", mp.mpf("1e-3"))]:
                if rng_name == "proved":
                    lo, hi = pc["C1"] * delta, mp.mpf(pc["r1"])
                else:
                    lo, hi = 2 * delta, mp.mpf("0.25")
                pts = [(lo * (hi / lo) ** mp.mpf(random.random()), 2 * mp.pi * random.random(), 2 * mp.pi * random.random())
                       for _ in range(8)]
                pts += [(lo, mp.mpf(0), mp.mpf(0)), (lo, mp.pi / max(N, 1), mp.mpf(0)), (hi, mp.mpf(1), mp.mpf(2)),
                        (lo, mp.mpf(0), mp.pi / 2)]
                for r, th, alpha in pts:
                    er, q, beta = quantities(N, alpha, delta, r, th, lam, c)
                    worst[rng_name][0] = max(worst[rng_name][0], float(er))
                    worst[rng_name][1] = max(worst[rng_name][1], float(q))
            lines.append(f"  N={N:5d} beta={abs(beta):.3f} | proved range [C1 d, r1], d={float(delta_proved):.2e}: "
                         f"max|eta|/(d/r+r)={worst['proved'][0]:.3f} (a={pc['a']:.2f}), maxQ={worst['proved'][1]:.3f} (A={pc['A']:.2f})"
                         f" | wide range [2d, 1/4], d=1e-3: max|eta|/(d/r+r)={worst['wide'][0]:.3f}, maxQ={worst['wide'][1]:.3f}")
            print(lines[-1], flush=True)
    with open(__file__.replace("lemmaC_indep.py", "out_lemmaC_indep.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
