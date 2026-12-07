"""Smallest zero modulus of phi(w)=E e^{i w d_n} (Hermite-Genocchi; p_0 has n-1 zeros at 0) vs eps*sqrt(n).
Zeros found as roots of the Taylor polynomial in the scaled variable v = w/Rs (mpmath coefficients, numpy roots),
cross-checked by evaluating phi at the root with mpmath. Numerical evidence only."""
import numpy as np, mpmath as mp
mp.mp.dps = 60
rng = np.random.default_rng(7)

def phi_coeffs(lam, D):
    n = len(lam); lamm = [mp.mpc(complex(l)) for l in lam]
    h = [mp.mpc(1)] + [mp.mpc(0)] * D
    for l in lamm:
        for m in range(1, D + 1):
            h[m] = h[m] + l * h[m - 1]
    return [(mp.mpc(0, 1) ** m) * h[m] * mp.factorial(n - 1) / mp.factorial(m + n - 1) for m in range(D + 1)]

def first_zero(lam):
    n = len(lam); Rs = 1.5 * n + 5; D = int(4 * np.e * Rs + 40)
    c = phi_coeffs(lam, D)
    sc = np.array([complex(c[m] * mp.mpf(Rs) ** m) for m in range(D + 1)])
    mx = np.abs(sc).max(); last = max(i for i in range(D + 1) if abs(sc[i]) > 1e-25 * mx)
    r = np.roots(sc[:last + 1][::-1]) * Rs
    r = r[np.abs(r) < 0.9 * Rs]
    best = np.inf
    for z in sorted(r, key=abs):
        val = mp.fsum([c[m] * mp.mpc(z) ** m for m in range(D + 1)])
        scale = mp.fsum([abs(c[m]) * abs(z) ** m for m in range(D + 1)])
        if abs(val) < 1e-8 * scale:
            best = abs(z); break
    return best

for n in [4, 9, 16, 25, 36, 49, 64]:
    res = []
    z = rng.uniform(-1, 1, 8 * n) + 1j * rng.uniform(-1, 1, 8 * n); z = z[np.abs(z) <= 1][:n]
    res.append(("rand", first_zero(z)))
    k = int(np.ceil(np.sqrt(n))); g = np.array([a + 1j*b for a in np.linspace(-.7,.7,k) for b in np.linspace(-.7,.7,k)])[:n]
    res.append(("grid", first_zero(g)))
    res.append(("circle", first_zero(np.exp(2j*np.pi*np.arange(n)/n))))
    res.append(("real", first_zero(np.linspace(-1,1,n)+0j)))
    two = np.concatenate([0.99*np.ones(n//2), -0.99*np.ones(n-n//2)]) + 1e-3*rng.standard_normal(n)
    res.append(("2pts", first_zero(two)))
    print(n, "0.05*sqrt(n)=%.3f" % (0.05*np.sqrt(n)), [(a, round(float(b), 2)) for a, b in res], flush=True)
