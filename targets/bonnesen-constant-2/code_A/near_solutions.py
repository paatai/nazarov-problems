# Curated by Paata Ivanisvili
# d = 3.  phi(theta) = (1/lam) sqrt(3/J) sum_j sin(lam <theta,eta_j>), eta_j = union of J/3 random orthonormal bases.
# V_phi(u) = int_{C_u} (d_u phi)^2 - (1/2pi) (int_{C_u} d_u phi)^2 ; prints min and max of V_phi/pi over many directions u
# (random ones and the critical directions eta_j, eta_j +- eta_k), to be compared with the limit 1.
import numpy as np
rng = np.random.default_rng(3)
def V(eta, lam, u):
    n = int(5*lam)+64
    e1 = np.cross(u, [0.3, 0.5, 0.81]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
    t = np.arange(n)*2*np.pi/n; th = np.cos(t)[:, None]*e1+np.sin(t)[:, None]*e2
    g = np.cos(lam*(th@eta.T))@(eta@u)*np.sqrt(3/len(eta))
    return 2*np.pi*(np.mean(g*g)-np.mean(g)**2)
for nb, lam in ((2, 100.), (6, 200.), (18, 400.), (54, 800.)):
    eta = np.vstack([np.linalg.qr(rng.normal(size=(3, 3)))[0] for _ in range(nb)]); J = len(eta)
    U = rng.normal(size=(60, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
    crit = [eta[j] for j in range(min(J, 10))]
    for _ in range(20):
        j, k = rng.choice(J, 2, replace=False)
        for s in (1, -1):
            w = eta[j]+s*eta[k]; crit.append(w/np.linalg.norm(w))
    v1 = np.array([V(eta, lam, u) for u in U])/np.pi; v2 = np.array([V(eta, lam, u) for u in crit])/np.pi
    print("J=%4d lambda=%6.0f: V/pi in [%.3f, %.3f] at 60 random u, in [%.3f, %.3f] at critical u" % (J, lam, v1.min(), v1.max(), v2.min(), v2.max()))
