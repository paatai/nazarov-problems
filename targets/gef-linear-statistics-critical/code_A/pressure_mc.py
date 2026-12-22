# Curated by Paata Ivanisvili
# Evidence only (no proof uses it): Monte Carlo values of a_L(s) = L^{-2} log E exp(s int_{[0,L]^2} (log|F|-|z|^2/2+gamma/2) dA).
# Checks: a_{2L}(s) >= a_L(s) for s < 0 (Lemma 4), and p(s) ~ (pi zeta(3)/8) s^2 for small s.
import numpy as np, math
rng = np.random.default_rng(78)
gam = 0.5772156649015329
ss = [-0.6, -0.5, -0.4, -0.25, 0.25, 0.4, 0.5, 0.6]
def fields(L, dx=0.1):
    n = int(round(L/dx)); x = (np.arange(n)+0.5)*dx-L/2
    X, Y = np.meshgrid(x, x); z = (X+1j*Y).ravel()
    R = L/math.sqrt(2); N = int((R+5.0)**2)+5
    B = np.zeros((N, z.size), dtype=complex); B[0] = np.exp(-np.abs(z)**2/2)
    for k in range(1, N): B[k] = B[k-1]*z/math.sqrt(k)
    return B, dx*dx
c2 = math.pi*1.2020569031595942/8
print("s-values:", ss); print("quadratic:", [round(c2*s*s, 4) for s in ss])
for L, ns in ((1.0, 200000), (2.0, 200000), (4.0, 120000), (6.0, 60000)):
    B, da = fields(L); I = []
    done = 0
    while done < ns:
        m = 2000
        ze = (rng.standard_normal((m, B.shape[0]))+1j*rng.standard_normal((m, B.shape[0])))/math.sqrt(2)
        F = ze@B
        I.append((np.log(np.abs(F))+gam/2).sum(axis=1)*da); done += m
    I = np.concatenate(I)
    out = []
    for s in ss:
        y = np.exp(s*I); mm = y.mean(); se = y.std()/math.sqrt(len(y))/mm
        out.append(f"{math.log(mm)/L**2:.4f}({se/L**2:.4f})")
    print(f"L={L} n={len(I)} mean={I.mean()/L**2:.4f} var/L^2={I.var()/L**2:.4f} (limit {2*c2:.4f}) a_L:", " ".join(out), flush=True)
