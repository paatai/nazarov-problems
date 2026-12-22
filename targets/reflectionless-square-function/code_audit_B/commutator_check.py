# Curated by Paata Ivanisvili
# Hostile audit B: estimate (4.5).  Its proof uses only (F2) (differences of S_delta), so it can be tested for any finite measure mu with S_delta = R^s_delta mu + const:
#   |V_delta(x)-V_delta(z)| <= C (rho/R)[N(x,rho)+N(z,rho)+|S_rho(z)|],  rho=|x-z| >= delta,  V_delta = R^s_delta(chi_R mu)-chi_R S_delta.
# mu = equal point masses on multi-scale sets in R^3, normalized so that theta <= 1 at the sampled points and scales; R = 1.
# A quotient that grows as delta/rho -> 0 or as rho/R -> 0 would be a gap.
import numpy as np
rng = np.random.default_rng(4); R = 1.0
def Kd(v, dl, s): r = np.maximum(np.linalg.norm(v, axis=-1), dl); return v/r[..., None]**(s+1)
def chi(x): t = np.clip(2-np.linalg.norm(x, axis=-1)/R, 0, 1); return t*t*(3-2*t)
def fractal(ratio, V, lev, L):
    P = np.zeros((1, 3))
    for _ in range(lev): P = np.concatenate([P+L*np.array(v) for v in V]); L *= ratio
    return P-P[rng.integers(len(P))]
def cloud(kind):
    if kind == "plane, multi-scale": P = np.concatenate([np.c_[c+10**rng.uniform(-3.5, .8, (900, 1))*rng.normal(size=(900, 2)), np.zeros(900)] for c in ([0, 0], [.7, .4], [-.9, 1.1], [1.6, 0], [0, -1.8])]); return P
    if kind == "line and plane": t = 10**rng.uniform(-3.5, .8, 2000)*rng.choice([-1, 1], 2000); return np.concatenate([np.c_[t, 0*t, 0*t], np.c_[10**rng.uniform(-3, .8, (2000, 1))*rng.normal(size=(2000, 2)), .02*np.ones(2000)]])
    if kind == "Cantor set, ratio 1/4": return fractal(.25, [[0, 0, 0], [1, 0, 0], [.4, .9, 0], [.3, .3, .8]], 6, 5.)
    return fractal(.3, rng.normal(size=(5, 3))*.6, 5, 6.)
rr = np.geomspace(1e-6, 60, 420); dl = np.log(rr[1]/rr[0])
for s in (1.05, 1.25, 1.6):
    for kind in ("plane, multi-scale", "line and plane", "Cantor set, ratio 1/4", "random self-similar set"):
        P = cloud(kind); n = len(P); D = np.sort(np.linalg.norm(P[rng.choice(n, 500, replace=False)][:, None]-P[None], axis=-1), axis=1); m = 1/(np.array([[np.searchsorted(d, r) for r in rr[150:]] for d in D])/rr[None, 150:]**s).max()
        c0 = rng.normal(size=3); I = np.where(np.linalg.norm(P, axis=1) < 2*R)[0]; worst = np.zeros((4, 4)); num = np.zeros(4, int); tot = 0
        th = lambda x: np.searchsorted(np.sort(np.linalg.norm(P-x, axis=1)), rr)*m/rr**s
        for _ in range(700):
            x = P[rng.choice(I)]; dd = np.linalg.norm(P[I]-x, axis=1); z = P[I[np.argmin(np.abs(np.log(np.maximum(dd, 1e-12))-rng.uniform(np.log(1e-3), np.log(3))))]]; rho = np.linalg.norm(x-z)
            if rho < 1e-9: continue
            b = min(3, max(0, int(-np.log10(rho/(3*R))))); num[b] += 1; tot += 1; tx, tz = th(x), th(z); N = lambda t: (t*np.minimum(1, R/rr)*(rr >= rho)).sum()*dl+(t*rr*(rr <= 6*rho)).sum()*dl/rho
            for j, de in enumerate((rho, .1*rho, 1e-3*rho, 1e-6*rho)):
                S = lambda y, e: m*Kd(y-P, e, s).sum(0)+c0; V = lambda y: m*(Kd(y-P, de, s)*chi(P)[:, None]).sum(0)-chi(y)*S(y, de)
                worst[b, j] = max(worst[b, j], np.linalg.norm(V(x)-V(z))/((rho/R)*(N(tx)+N(tz)+np.linalg.norm(S(z, rho)))))
        print(f"s={s} {kind:24s} {tot} pairs; max quotient, rows rho/R ~ 1, 1e-1, 1e-2, 1e-3 (pairs {num.tolist()}), columns delta/rho = 1, .1, 1e-3, 1e-6: {np.round(worst, 2).tolist()}", flush=True)
