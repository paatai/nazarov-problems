"""Curated by Paata Ivanisvili

Independent numerical check of Theorem 1 of constructor_A.md (one choice a = 1/2).

1. Riesz product mu_n, S = exp(-H_n), phi' = exp(b), b = -Lambda * int w S'(w) dw, from power series.
2. sup (1-|z|^2)|grad P|/P, sup (1-|z|^2)|z phi''/phi'|, winding numbers of phi(|z|=rho).
3. The quantity f psi_zeta - Theta_zetazeta is computed in the zeta-plane by finite differences
   (phi inverted by Newton's method); it is compared with -1/(2 z^2) / phi'(z)^2.
4. Both sides of inequality (1) in the limit t -> 0, by quadrature.
"""
import numpy as np

a = 0.5
Lam = 1/(4*a)
Ns = [16, 16*24, 16*24*24]
M = 2**17
th = 2*np.pi*np.arange(M)/M

mu = np.ones(M)
for N in Ns:
    mu = mu*(1 + a*np.cos(N*th))
muh = np.fft.fft(mu)/M
deg = sum(Ns)
Hc = np.zeros(M, complex)
Hc[0] = 1.0
Hc[1:deg+1] = 2*muh[1:deg+1]
k = np.arange(M)

ev = lambda c, r: np.fft.ifft(c*np.where(k < M//2, r**np.minimum(k, 10**7), 0))*M
S1 = np.exp(-ev(Hc, 1.0))
Sc = np.fft.fft(S1)/M
Sc[M//2:] = 0
print("aliasing of S: ", np.abs(Sc[M//4:M//2]).max())
bc = np.zeros(M, complex)                       # b = -Lam * sum k s_k z^{k+1}/(k+1)
bc[1:M//2] = -Lam*(k[:M//2-1]*Sc[:M//2-1])/(k[:M//2-1] + 1)
phi1c = np.fft.fft(np.exp(ev(bc, 1.0)))/M       # coefficients of phi'
phi1c[M//2:] = 0
print("aliasing of phi':", np.abs(phi1c[M//4:M//2]).max())
phc = np.zeros(M, complex)
phc[1:M//2] = phi1c[:M//2-1]/k[1:M//2]

dH = np.zeros(M, complex); dH[:M//2-1] = Hc[1:M//2]*k[1:M//2]
dS = np.zeros(M, complex); dS[:M//2-1] = Sc[1:M//2]*k[1:M//2]

rs = 1 - np.concatenate([np.linspace(1, 0.05, 20), np.geomspace(0.05, 1e-6, 120)])
q = bk = sp = 0
for r in rs:
    P = ev(Hc, r).real
    q = max(q, ((1 - r*r)*np.abs(ev(dH, r))/P).max())
    s1 = (1 - r*r)*np.abs(ev(dS, r))
    sp = max(sp, s1.max())
    bk = max(bk, (s1*Lam*r*r).max())
print("a = %.2f, Lambda = %.2f, layers %s" % (a, Lam, Ns))
print("sup (1-|z|^2)|grad P|/P = %.4f  (claimed <= %.2f)" % (q, 5*a))
print("sup (1-|z|^2)|S'|       = %.4f  (claimed <= %.2f)" % (sp, 2*a))
print("sup (1-|z|^2)|z phi''/phi'| = %.4f  (claimed <= 0.5)" % bk)
print("fint sqrt(mu) = %.4f  (claimed <= %.4f)" % (np.sqrt(mu).mean(), (1 - a*a/20)**len(Ns)))

rng = np.random.default_rng(1)
curve = ev(phc, 0.9999)
pts = 1.5*(rng.uniform(-1, 1, 400) + 1j*rng.uniform(-1, 1, 400))
w = [int(np.rint(np.angle(np.roll(curve - p, -1)/(curve - p)).sum()/(2*np.pi))) for p in pts]
print("winding numbers of phi(|z|=0.9999) around 400 random points:", sorted(set(w)), " max|phi| = %.3f" % np.abs(curve).max())

# finite differences in the zeta plane
K = 40000
hp = lambda c, z: np.polyval(c[:K][::-1], z)


def inv(zeta, z):
    for _ in range(8):
        z = z - (hp(phc, z) - zeta)/hp(phi1c, z)
    return z


err = []
size = []
for _ in range(40):
    rho = 1 - 10**rng.uniform(-3.0, -0.31)
    z = rho*np.exp(2j*np.pi*rng.uniform())
    d = 1e-3*(1 - rho)*abs(hp(phi1c, z))
    z0 = hp(phc, z)
    g = {}
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            zz = inv(z0 + d*(i + 1j*j), z)
            g[i, j] = (Lam*hp(Hc, zz).real, -np.log(abs(zz)))
    psi = {ij: v[0] for ij, v in g.items()}
    T = {ij: v[1] for ij, v in g.items()}
    psi_z = 0.5*((psi[1, 0] - psi[-1, 0]) - 1j*(psi[0, 1] - psi[0, -1]))/(2*d)
    Txx = (T[1, 0] - 2*T[0, 0] + T[-1, 0])/d**2
    Tyy = (T[0, 1] - 2*T[0, 0] + T[0, -1])/d**2
    Txy = (T[1, 1] - T[1, -1] - T[-1, 1] + T[-1, -1])/(4*d*d)
    Tzz = 0.25*(Txx - Tyy - 2j*Txy)
    p1 = hp(phi1c, z)
    f = np.exp(-hp(Hc, z))/p1
    lhs = (f*psi_z - Tzz)*p1**2
    err.append(abs(lhs + 1/(2*z*z)))
    size.append(abs(f*psi_z*p1**2))
print("zeta-plane finite differences: max |(f psi_z - Theta_zz) phi'^2 + 1/(2z^2)| = %.2e; max |f psi_z phi'^2| = %.2f" % (max(err), max(size)))

# both sides of (1), t -> 0; chi(r) = log(1/r) for r >= 1/2, chi'(r) = -4r for r <= 1/2 (C^1; only sizes matter)
rq = np.concatenate([np.linspace(0, 0.5, 200), 0.5 + np.geomspace(1e-4, 0.4999, 600)])
rq = np.unique(np.concatenate([rq, 1 - np.geomspace(1e-6, 0.5, 600)]))
L1 = inner = lap = 0
prev = None
for r in rq:
    H = ev(Hc, r); P = H.real; Sv = np.exp(-H)
    p1 = np.exp(ev(bc, r))
    z = r*np.exp(1j*th)
    lhs = (np.abs(Sv)*Lam*P*np.abs(p1)).mean()*2*np.pi*r
    if r >= 0.5:
        rem = 2*np.pi*r/(2*r*r); lp = 0
    else:
        Xz = -2*np.conj(z)                      # chi' * conj(z)/(2r), chi' = -4r
        dSv = ev(dS, r)
        b1 = -Lam*z*dSv
        rem = np.abs(-0.5*Lam*dSv - 0 + b1*Xz).mean()*2*np.pi*r
        lp = 8*2*np.pi*r
    cur = (r, lhs, rem, lp)
    if prev is not None:
        dr = r - prev[0]
        L1 += dr*(lhs + prev[1])/2; inner += dr*(rem + prev[2])/2; lap += dr*(lp + prev[3])/2
    prev = cur
bd = 0.5*np.abs(np.exp(-ev(Hc, 1.0))*Lam*mu + 1/(2*np.exp(1j*th))).mean()*2*np.pi
print("left side of (1): %.4f = %.4f * Lambda" % (L1, L1/Lam))
print("right side of (1): ||Lap Theta|| = %.3f + %.3f (boundary), ||f psi_z - Theta_zz|| = %.3f + %.3f (boundary layer)" % (lap, 2*np.pi, inner, bd))

# many layers: mu_n = product of independent factors
print("many separated layers (Monte Carlo, 10^5 samples): Lambda * int mu e^{-mu} dtheta")
for aa in (0.5, 0.25, 0.1):
    for c in (10, 40, 100):
        n = int(c/aa**2)
        X = np.zeros(10**5)
        for _ in range(n):
            X += np.log1p(aa*np.cos(2*np.pi*rng.uniform(size=10**5)))
        m = np.exp(X)
        print("  a = %.2f, n = %5d: %.2e   (bound of the text: %.2e)" % (aa, n, 2*np.pi/(4*aa)*(m*np.exp(-m)).mean(), 2*np.pi/(4*aa)*(1 - aa**2/20)**n))
