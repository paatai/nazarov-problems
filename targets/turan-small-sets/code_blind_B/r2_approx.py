"""Evidence for Lemma AP (relative polynomial approximation), used in the proof of R2.

f in E_s with smallest frequency 0, spread Lam.  Factor f(1/2+z) = g(z) Q(z), Q = prod over zeros with
|Re z| <= 2 (Lemma F with W=2).  Lemma AP's ingredients, checked here:
  (i)   deg Q <= N0 = s-1+2 Lam/pi                         (Lemma F(i));
  (ii)  |g'/g| <= K1 = 6.72(s-1)+5.56 Lam on |z|<=1          (Lemma F(iii)-(v));
  (iii) Taylor polynomial T_D of e^psi = g/g(0) at 0 with D = ceil(2a)+12, a = 1.5 K1/ln 2, gives
        |e^psi - T_D| <= |e^psi|/10 and |(e^psi - T_D)'| <= |e^psi|/10 on [-1/2,1/2].
We also report the smallest D for which (iii) holds numerically (it is much smaller than the proof's D).
Frequencies on a lattice delta*Z make f a polynomial in w = e^{i delta z}, so all zeros are computable.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 50
rng = np.random.default_rng(99)


def zeros_of_f(nk, ck, delta, re_lo, re_hi):
    N = max(nk)
    coeffs = [mp.mpc(0)] * (N + 1)
    for n, c in zip(nk, ck):
        coeffs[N - n] += mp.mpc(c)
    roots = mp.polyroots(coeffs, maxsteps=400, extraprec=400)
    zs = []
    for w in roots:
        im = -mp.log(abs(w)) / delta
        arg = mp.arg(w)
        lo = int(mp.floor((re_lo * delta - arg) / (2 * mp.pi))) - 1
        hi = int(mp.ceil((re_hi * delta - arg) / (2 * mp.pi))) + 1
        for l in range(lo, hi + 1):
            re = (arg + 2 * mp.pi * l) / delta
            if re_lo <= re <= re_hi:
                zs.append(complex(re, im))
    return zs


def run(s, Lam, N=24, polylike=False):
    delta = Lam / N
    inner = sorted(rng.choice(np.arange(1, N), size=s - 2, replace=False).tolist()) if s > 2 else []
    nk = [0] + inner + [N]
    if polylike:
        # coefficients that make f close to a polynomial with zeros near I: f = prod (u - z_j) style is not on
        # the lattice, so instead use random coefficients scaled to produce cancellation
        ck = [complex(rng.standard_normal(), rng.standard_normal()) * 10 ** rng.uniform(-1, 1) for _ in nk]
    else:
        ck = [complex(rng.standard_normal(), rng.standard_normal()) for _ in nk]
    f = lambda z: sum(c * np.exp(1j * delta * n * z) for n, c in zip(nk, ck))
    df = lambda z: sum(c * 1j * delta * n * np.exp(1j * delta * n * z) for n, c in zip(nk, ck))
    zs = zeros_of_f(nk, ck, delta, 0.5 - 2, 0.5 + 2)
    zc = np.array([z - 0.5 for z in zs])  # centred zeros
    N0 = s - 1 + 2 * Lam / np.pi
    K1 = 6.72 * (s - 1) + 5.56 * Lam

    def g(zeta):
        return f(0.5 + zeta) / np.prod(zeta[..., None] - zc, axis=-1) if len(zc) else f(0.5 + zeta)

    def gl(zeta):  # g'/g
        val = df(0.5 + zeta) / f(0.5 + zeta)
        if len(zc):
            val = val - np.sum(1 / (zeta[..., None] - zc), axis=-1)
        return val

    # (ii) sample |g'/g| on the closed unit disc (avoid exact zeros of f inside: g'/g is analytic there,
    # we evaluate on a polar grid that avoids them generically)
    rr = np.linspace(0.01, 1.0, 60)
    th = np.linspace(0, 2 * np.pi, 241)
    Z = (rr[:, None] * np.exp(1j * th[None, :])).ravel()
    maxgl = np.max(np.abs(gl(Z)))
    # Taylor coefficients of e^psi = g/g(0) by FFT on the circle |z| = 1
    M = 2048
    circ = np.exp(2j * np.pi * np.arange(M) / M)
    g0 = g(np.array([0.0 + 0j]))[0]
    a = np.fft.fft(g(circ) / g0) / M  # a_k for k < M/2
    x = np.linspace(-0.5, 0.5, 2001).astype(complex)
    ex = g(x) / g0
    dex = gl(x) * ex
    a_proof = 1.5 * K1 / np.log(2)
    D_proof = int(np.ceil(2 * a_proof)) + 12
    D_min = None
    for D in range(0, 400):
        k = np.arange(D + 1)
        TD = np.polyval(a[:D + 1][::-1], x)
        dTD = np.polyval((k[1:] * a[1:D + 1])[::-1], x) if D >= 1 else 0 * x
        e1 = np.max(np.abs(ex - TD) / np.abs(ex))
        e2 = np.max(np.abs(dex - dTD) / np.abs(ex))
        if max(e1, e2) <= 0.1:
            D_min = D
            break
    return dict(s=s, Lam=Lam, nzeros=len(zc), N0=N0, maxgl=maxgl, K1=K1, D_min=D_min, D_proof=D_proof)


if __name__ == "__main__":
    print("s  Lam  #strip zeros  N0   max|g'/g| on disc   K1   D_min(rel err<=0.1)  D_proof")
    for s, Lam in [(2, 3.0), (3, 6.0), (4, 10.0), (6, 12.0), (8, 20.0), (5, 30.0)]:
        for rep in range(3):
            r = run(s, Lam, polylike=(rep == 2))
            print(f"{r['s']:2d} {r['Lam']:5.1f} {r['nzeros']:6d} {r['N0']:8.2f} {r['maxgl']:12.3f} {r['K1']:10.2f} "
                  f"{str(r['D_min']):>8s} {r['D_proof']:8d}", flush=True)
