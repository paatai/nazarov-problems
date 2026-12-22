# Curated by Paata Ivanisvili
# Hostile audit B: estimate (4.5).  Its proof uses only (F2) (differences of S_delta), so it can be tested for any finite measure mu with S_delta = R^s_delta mu + const:
#   |V_delta(x)-V_delta(z)| <= C (rho/R)[N(x,rho)+N(z,rho)+|S_rho(z)|],  rho=|x-z| >= delta,  V_delta = R^s_delta(chi_R mu)-chi_R S_delta.
# mu = many equal point masses on multi-scale random sets with theta <= 1 enforced; delta runs down to the smallest distances.  A constant C that grows as delta -> 0 or rho/R -> 0 would be a gap.
import numpy as np
rng = np.random.default_rng(4); d, s = 3, 1.25
def Kd(v, dl): r = np.maximum(np.linalg.norm(v, axis=-1), dl); return v/r[..., None]**(s+1)
def chi(x, R): t = np.clip(2-np.linalg.norm(x, axis=-1)/R, 0, 1); return t*t*(3-2*t)
def cloud(kind, R):
    if kind == "sheet": g = np.linspace(-6*R, 6*R, 61); P = np.array([[a, b, 0.] for a in g for b in g])
    elif kind == "line+sheet": g = np.linspace(-6*R, 6*R, 41); P = np.concatenate([np.array([[a, b, .5*R] for a in g for b in g]), np.c_[np.linspace(-6*R, 6*R, 1500), np.zeros(1500), np.zeros(1500)]])
    else:
        P = np.zeros((1, 3)); L = 6*R
        for _ in range(5): P = np.concatenate([P+L*rng.normal(size=3)*.6 for _ in range(5)]); L *= .28
        P = P-P[rng.integers(len(P))]
    return P
rad = lambda R: np.geomspace(1e-5*R, 40*R, 260)
for kind in ("sheet", "line+sheet", "random fractal 1", "random fractal 2", "random fractal 3"):
    for R in (1.0,):
        P = cloud(kind, R); n = len(P); rr = rad(R); idx = rng.choice(n, min(n, 400), replace=False); D = np.linalg.norm(P[idx][:, None]-P[None], axis=-1); cnt = np.array([(D < r).sum(1) for r in rr[60:]]); m = 1/(cnt/(rr[60:, None]**s)).max()*1.0
        c0 = rng.normal(size=3); worst = {}; used = 0
        th = lambda x: np.array([(np.linalg.norm(P-x, axis=1) < r).sum() for r in rr])*m/rr**s
        for _ in range(500):
            i = rng.integers(n); x = P[i]
            if np.linalg.norm(x) >= 2*R: continue
            q = np.argsort(np.linalg.norm(P-x, axis=1)); z = P[q[min(n-1, int(np.exp(rng.uniform(0, np.log(n)))))]]; rho = np.linalg.norm(x-z)
            if rho == 0 or np.linalg.norm(z) >= 2*R: continue
            used += 1; tx, tz = th(x), th(z); dl = np.log(rr[1]/rr[0]); N = lambda t: (t*np.minimum(1, R/rr)*(rr >= rho)).sum()*dl+(t*rr*(rr <= 6*rho)).sum()*dl/rho
            for de in (rho, .1*rho, 1e-3*rho, 1e-6*rho):
                S = lambda y, e: m*Kd(y-P, e).sum(0)+c0; V = lambda y: m*(Kd(y-P, de)*chi(P, R)[:, None]).sum(0)-chi(y, R)*S(y, de)
                q0 = np.linalg.norm(V(x)-V(z))/((rho/R)*(N(tx)+N(tz)+np.linalg.norm(S(z, rho)))); worst[round(np.log10(de/rho))] = max(worst.get(round(np.log10(de/rho)), 0), q0)
        print(f"{kind:16s} n={n}, pairs {used}: max of LHS/RHS for delta/rho = 1, 0.1, 1e-3, 1e-6: {[round(float(worst[k]), 3) for k in (0, -1, -3, -6)]}", flush=True)
