# Curated by Paata Ivanisvili
# Hostile audit of N066 A3, Lemma 35: V_g(r)=int_{-inf}^r e^{-2u} d[h(gamma)], h=g/f, at a nearly degenerate saddle s (delta=|F(s)|-1 small):
# claim V_g(r) = lambda*eta_* h'(s) e_b/delta + O(1), eta_* = lim e^{-lambda r}|gamma(r)-s| (clock at rho0). f = random polynomial (truncated GEF),
# recentred at s=0 with f'(0)=0; |F(0)|=1+delta is prescribed by scaling the second coefficient. V_g for r<0 is computed with the analytic tail.
import numpy as np, math, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1); N = 14; rho0 = .02; sq = np.sqrt([float(math.factorial(k)) for k in range(N + 1)])
def P(c, z): return np.polyval(c[::-1], z)
def D(c): return c[1:] * np.arange(1, len(c))
rows = []
for delta in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
    for rep in range(3):
        while True:
            xi = (rng.standard_normal(N + 1) + 1j * rng.standard_normal(N + 1)) / 2 ** .5; xi[1] = 0; xi[2] *= (1 + delta) * abs(xi[0]) / (2 ** .5 * abs(xi[2])); f = xi / sq
            F = 2 * f[2] / f[0]; lam = 1 + abs(F); f1 = D(f)
            eb = np.exp(1j * (np.pi - np.angle(F)) / 2)                       # conj(F e_b) = -|F| e_b: eigenvalue 1+|F| of v -> v-conj(F v)
            assert abs(eb - np.conj(F * eb) - lam * eb) < 1e-9
            X = lambda z: z - np.conj(P(f1, z) / P(f, z))
            z = 1e-7 * eb; r = 0.; dt = 1e-3; Z = [z]; ok = True
            while r < 40:                                                       # follow the unstable manifold up to 3 units of time after leaving D(s,rho0)
                a = X(z); b = X(z + dt / 2 * a); c = X(z + dt / 2 * b); d = X(z + dt * c); z = z + dt / 6 * (a + 2 * b + 2 * c + d); r += dt; Z.append(z)
                if abs(z) < rho0: n0 = len(Z)
                if len(Z) - n0 > 1500: break
                if abs(X(z)) > 5: ok = False; break
            if ok: break
        Z = np.array(Z); t = (np.arange(len(Z)) - n0) * dt; g = (rng.standard_normal(N + 1) + 1j * rng.standard_normal(N + 1)) / 2 ** .5 / sq; g1 = D(g)
        hp = (P(g1, Z) * P(f, Z) - P(g, Z) * P(f1, Z)) / P(f, Z) ** 2; integrand = np.exp(-2 * t) * hp * X(Z)
        tail = hp[0] * X(Z[0]) * np.exp(-2 * t[0]) / (lam - 2)                 # exact for the linear part, error O(1e-7/...)
        V = tail + np.concatenate([[0], np.cumsum((integrand[1:] + integrand[:-1]) / 2 * dt)])
        eta = abs(Z[0]) * np.exp(-lam * t[0]); pred = lam * eta * (g1[0] / f[0]) * eb / delta
        i0 = n0; err = [abs(V[i] - pred) for i in (i0, i0 + 500, i0 + 1000, len(Z) - 1)]
        rows.append((delta, abs(pred), eta / rho0, max(err)))
        print("delta=%.0e  |main term|=%.3e  eta_*/rho0=%.3f  max|V-main| on [0,1.5]=%.3f  relative %.1e" % (delta, abs(pred), eta / rho0, max(err), max(err) / abs(pred)))
print("largest |V - main term| over all delta: %.3f (claim: O(H^2), independent of delta)" % max(r[3] for r in rows))
