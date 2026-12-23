"""Checks for audit_hostile_F.md (Theorem 5 = thm:every of paper/boltzmann-shock-profiles). Evidence only.
Everything in the normalisation a = P = j = 1.  Usage: python3 checks.py"""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(7)
import functools, builtins
print = functools.partial(builtins.print, flush=True)
GL = np.polynomial.legendre.leggauss(200)
Th = lambda N, z: N * z / (N + z)
ph = lambda N, z: z * z / (N + z)
La = lambda N, z: N * z * z / (N + z) ** 2
hN = lambda N, z: z ** 1.5 / (N + z)


def A_int(N, z):
    """int_0^z h_N(t) dt/t = int_0^z t^(1/2)/(N+t) dt = 2 sqrt z - 2 sqrt N arctan(sqrt(z/N))"""
    s = np.sqrt(z)
    return 2 * s - 2 * np.sqrt(N) * np.arctan(s / np.sqrt(N))


chi = lambda N, z: hN(N, z) + 2 * A_int(N, z)


def mu_mean(Psi, S, a, n=4001):
    """E_sigma[Psi(|v'|^2)+Psi(|v*'|^2)] = int_{-1}^1 Psi(S/2 + a mu) dmu, a = 2 r |V|"""
    x, w = GL
    return float(np.sum(w * Psi(S / 2 + a * x)))


# 1. (ev7) and (ev10) for Theta_N, and the case z* <= min(z,N)/100
worst7 = worst10 = worst_c1 = np.inf
for _ in range(20000):
    N = 10 ** rng.uniform(0, 5)
    v = rng.normal(size=3) * 10 ** rng.uniform(-1, 3)
    vs = rng.normal(size=3) * 10 ** rng.uniform(-3, 3)
    if vs @ vs > v @ v:
        v, vs = vs, v
    z, zs = v @ v, vs @ vs
    S = z + zs
    a = np.linalg.norm(v - vs) * np.linalg.norm(v + vs) / 2
    Psi = lambda t: Th(N, np.maximum(t, 0))
    E = mu_mean(Psi, S, a)
    worst7 = min(worst7, (E - 2 / S * (N * S - N * N * np.log1p(S / N))) / Th(N, S))
    I = E - Psi(z) - Psi(zs)
    worst10 = min(worst10, (I - (La(N, z) / 3 - 4 * z * zs / (N + z))) / Th(N, z))
    if zs <= min(z, N) / 100:
        worst_c1 = min(worst_c1, I / La(N, z))
print(f"(ev7)  min of [E - (2/S) int Theta]/Theta(S)      = {worst7:.2e}  (must be >= 0)")
print(f"(ev10) min of [I - (Lambda/3 - 4zz*/(N+z))]/Theta = {worst10:.2e}  (must be >= 0)")
print(f"case z* <= min(z,N)/100: min I/Lambda_N(z)        = {worst_c1:.4f}  (claimed >= 1/6)")

# 2. (ev12) and (ev13)
m12 = m13a = m13b = 0
for _ in range(1000):
    N, z = 10 ** rng.uniform(0, 5), 10 ** rng.uniform(-2, 7)
    lhs = chi(N, z) - 2 / z ** 2 * quad(lambda t: t * chi(N, t), 0, z, limit=300, epsabs=0, epsrel=1e-10)[0]
    m12 = max(m12, abs(lhs / hN(N, z) - 1))
    dz = z * 1e-6
    chip = (chi(N, z + dz) - chi(N, z - dz)) / (2 * dz)
    m13a = max(m13a, (chi(N, z) + z * abs(chip)) / hN(N, z))
    dN = N * 1e-6
    dchi = N * (chi(N + dN, z) - chi(N - dN, z)) / (2 * dN)
    m13b = max(m13b, abs(dchi) / min(z ** 1.5 / N, N ** 0.5))
print(f"(ev12) max relative error of the identity         = {m12:.1e}")
print(f"(ev13) max (chi+z|chi'|)/(z^1.5/(N+z))            = {m13a:.3f}  (claimed bounded)")
print(f"(ev13) max |N dchi/dN|/min(z^1.5/N, N^.5)         = {m13b:.3f}  (claimed bounded)")

# 3. (ev14): g I[xi chi_{N,M}] = -xi (phi_N - phi_M) + O(|v*| z^2/(N+z)); exact for v* = 0
x, w = np.polynomial.legendre.leggauss(60)
ang = np.linspace(0, 2 * np.pi, 121)[:-1]


def gI(v, vs, N, M):
    g = np.linalg.norm(v - vs)
    if g == 0:
        return 0.0
    V, r = (v + vs) / 2, g / 2
    n = (v - vs) / g
    e1 = np.cross(n, [1.0, 0, 0]) if abs(n[0]) < 0.9 else np.cross(n, [0, 1.0, 0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(n, e1)
    psi = lambda u: u[..., 0] * (chi(N, np.sum(u * u, -1)) - chi(M, np.sum(u * u, -1)))
    tot = 0.0
    for mu, wt in zip(x, w):
        s = np.sqrt(1 - mu * mu)
        sig = mu * n + s * (np.cos(ang)[:, None] * e1 + np.sin(ang)[:, None] * e2)
        tot += wt / 2 * np.mean(psi(V + r * sig) + psi(V - r * sig))
    return g * (tot - psi(v[None])[0] - psi(vs[None])[0])


e0, eC = 0, 0
for _ in range(600):
    N = 10 ** rng.uniform(0, 4)
    M = N * 10 ** rng.uniform(0, 3)
    v = rng.normal(size=3) * 10 ** rng.uniform(-0.5, 2.5)
    z = v @ v
    main = -v[0] * (ph(N, z) - ph(M, z))
    e0 = max(e0, abs(gI(v, np.zeros(3), N, M) - main) / (np.sqrt(z) * ph(N, z)))
    vs = rng.normal(size=3)
    vs *= np.sqrt(z) * 10 ** rng.uniform(-3, 0) / np.linalg.norm(vs)
    eC = max(eC, abs(gI(v, vs, N, M) - main) / (np.linalg.norm(vs) * z * z / (N + z)))
print(f"(ev14) v*=0: max relative error                   = {e0:.1e}  (exact formula)")
print(f"(ev14) max |error|/(|v*| z^2/(N+z)), |v*|<=|v|    = {eC:.3f}  (claimed bounded, uniformly in M)")

# 4. moments after a collision with the cut weight Psi (q=9/4, q'=5): I[psi]/Psi(z) for |v*| <= lam|v|
q, qp = 2.25, 5.0
for lam in (0.2, 0.05, 0.01):
    worst = -np.inf
    for _ in range(4000):
        N = 10 ** rng.uniform(0, 4)
        Psi = lambda t: np.where(t <= N, np.maximum(t, 0) ** (qp / 2), N ** ((qp - q) / 2) * np.maximum(t, 0) ** (q / 2))
        v = rng.normal(size=3) * 10 ** rng.uniform(-1, 3)
        vs = rng.normal(size=3)
        vs *= np.linalg.norm(v) * lam * rng.uniform() / np.linalg.norm(vs)
        z, zs = v @ v, vs @ vs
        E = mu_mean(Psi, z + zs, np.linalg.norm(v - vs) * np.linalg.norm(v + vs) / 2)
        worst = max(worst, (E - Psi(z) - Psi(zs)) / Psi(z))
    print(f"all moments: q={q}, q'={qp}, |v*|<={lam}|v|: max I/Psi(z) = {worst:.3f}  (limit 4/(q+2)-1 = {4/(q+2)-1:.3f})")

# 5. Lemma l:K and Lemma l:K0
rK = 0
for _ in range(300):
    S, tau = 10 ** rng.uniform(-2, 4), 10 ** rng.uniform(-3, 2)
    s = rng.uniform(2, 30)
    f = lambda t: (1 / t) * max((ww := np.linspace(t, np.sqrt(S), 400)) ** s * np.exp(-tau * ww / (2 * t)))
    val = 2 * quad(f, 0, np.sqrt(S), limit=400, points=[min(tau, 1) * np.sqrt(S)] if tau < 1 else None)[0]
    K = (1 + max(np.log(1 / tau), 0)) * np.exp(-tau / 4)
    rK = max(rK, val / (S ** (s / 2) * K))
print(f"Lemma l:K:  max ratio over s in [2,30]            = {rK:.2f}  (claimed bounded uniformly in s)")
rK0 = 0
for _ in range(300):
    m, r, tau = rng.normal() * 10 ** rng.uniform(-2, 2), 10 ** rng.uniform(-2, 2), 10 ** rng.uniform(-3, 2)
    Vp = 10 ** rng.uniform(-3, 2)
    ph_ = np.linspace(0, 2 * np.pi, 400, endpoint=False)

    def inner(t):
        rt = np.sqrt(max(r * r - (t - m) ** 2, 0))
        vp = np.sqrt((Vp + rt * np.cos(ph_)) ** 2 + (rt * np.sin(ph_)) ** 2)
        return np.mean(np.exp(-tau * np.sqrt(t * t + vp ** 2) / (2 * abs(t)))) / abs(t)
    val = quad(inner, m - r, m + r, limit=800, points=[p for p in (0, -min(tau * r, r), min(tau * r, r)) if m - r < p < m + r] or None)[0]
    rK0 = max(rK0, val / ((1 + tau ** -0.5) * np.exp(-tau / 4)))
print(f"Lemma l:K0: max ratio                             = {rK0:.2f}  (claimed bounded)")

# 6. the recursion of the Gaussian bound: B_k <= C3 (sum B_i B_{k-i} + B_{k-1})
c4 = max(k * k * sum(1 / (i * i * (k - i) ** 2) for i in range(1, k)) for k in range(2, 2000))
C3, B1, B2 = 50.0, 20.0, 100.0
om = 1 / (2 * C3 * c4)
K0 = max(8 * C3, B1 / om, np.sqrt(4 * B2 / om))
b = [0, B1 / (om * K0), B2 / (om * K0 ** 2)]      # b_k = B_k / (omega_0 K_0^k)
for k in range(3, 400):
    b.append(C3 * (om * sum(b[i] * b[k - i] for i in range(1, k)) + b[k - 1] / K0))
lb = max(b[k] * k * k for k in range(1, 400))
print(f"recursion: C_4 = {c4:.3f}; max of B_k k^2/(omega_0 K_0^k) for k < 400 = {lb:.4f}  (must be <= 1)")
