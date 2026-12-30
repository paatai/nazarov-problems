# Curated by Paata Ivanisvili
"""Own tests (floating point, no proof): Lemma 4 (a), (b), (c); Proposition 5 (cost of one step - log(4/|E|)) with small sets E adapted to the zeros of p or to |p~/p|."""
import numpy as np, sys
sys.path.insert(0, __file__.replace("n129_Z_audit_code/z1_lemma4_step.py", "n129_C2b_audit_code")); from t1_canonical_and_B import nodes, randE
rng = np.random.default_rng(12); lo = {}
def note(k, v): lo[k] = min(lo.get(k, 9e9), v)
for _ in range(1500):                                                                                       # Lemma 4: poles in the closed lower half plane, some of them in E
    d = 10**rng.uniform(-2.5, -.05); E = randE(rng.integers(1, 5), d); t, w, e = nodes(E, 600); N0 = rng.integers(1, 12); N = N0*rng.choice([1, 1.5]); near = E[rng.integers(len(E), size=N0)]
    ze = np.where(rng.random(N0) < .6, near[:, 0]+rng.random(N0)*(near[:, 1]-near[:, 0]), rng.uniform(-1, 2, N0))-1j*rng.choice([0, 1], N0)*10**rng.uniform(-4, 0, N0); q = (1/(t[:, None]-ze+1e-13j)).sum(1)
    c = rng.choice([-1, 1])*N/d*10**rng.uniform(-3, 2); note("(a) for c", np.log(4*N/d+2*abs(c))-(w*np.log(np.abs(q-c)+1e-300)).sum())
    C2 = N/d*10**rng.uniform(-3, 1); C1 = C2*rng.uniform(.01, 1); note("(b)", np.log(4*N/d)+np.sqrt(C2*d/N)+C1**2/2/C2**2-(w*np.log(np.abs(q)+C1)).sum()); z = rng.uniform(-.2, 1.2)-1j*rng.choice([0, .01]); note("(c)", (w*np.log(np.abs(t-z)+1e-300)).sum()-np.log(d/4))
print("Lemma 4, smallest slack:", {k: round(float(v), 4) for k, v in lo.items()}, "(quadrature error about 1/600*log at zeros in E)")
worst = {}; skipped = 0
for tr in range(700):
    m = rng.integers(1, 9); f = rng.choice([3., 3.3, 4., 6., 12.]); S = f*m; kind = tr % 3
    if kind == 0: lam = f*np.arange(m+1); zz = np.exp(1j*f*(rng.random()+rng.normal(size=m)*rng.choice([1e-3, .02, .3]))); c = np.ones(1)          # progression with zeros clustered at one point: product formula
    elif kind == 1: lam = np.sort(np.r_[0, S, rng.uniform(0, S, m-1)]); c = None
    else: lam = np.sort(np.r_[0, S, S*rng.beta(.3, .3, m-1)]); c = None
    if c is None:                                                                                          # coefficients with m prescribed zeros
        s = np.clip(rng.random()+rng.normal(size=m)*rng.choice([.01, .1, .5]), 0, 1)+1j*rng.choice([0, 1])*rng.normal(size=m)*.01+1e-5*np.arange(m); u, sv, vh = np.linalg.svd(np.exp(1j*np.outer(s, lam))); c = vh[-1].conj()
    P = (lambda x: np.prod(np.exp(1j*f*np.asarray(x))[:, None]-zz, axis=1)) if kind == 0 else (lambda x: np.exp(1j*np.outer(x, lam)) @ c); dP = (lambda x: P(x)*(1j*f*np.exp(1j*f*np.asarray(x))[:, None]/(np.exp(1j*f*np.asarray(x))[:, None]-zz)).sum(1)) if kind == 0 else (lambda x: np.exp(1j*np.outer(x, lam)) @ (1j*lam*c)); b = rng.random() if tr % 2 else np.linspace(0, 1, 2001)[np.abs(P(np.linspace(0, 1, 2001))).argmax()]
    if abs(P([b])[0]) < 1e-9*np.abs(c).sum()*(kind > 0) or P([b])[0] == 0: skipped += 1; continue
    L = [lam[0], lam[-1]][int(abs(dP([b])[0]/P([b])[0]-1j*lam[-1]) >= abs(dP([b])[0]/P([b])[0]-1j*lam[0]))]; d = rng.choice([.01, .03, .1, .3]); x = np.linspace(0, 1, 40001)[1:-1]; v = np.abs(dP(x)/P(x)-1j*L) if rng.random() < .6 else -np.abs(P(x)); on = v >= np.quantile(v, 1-d)
    ch = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0])); E = np.c_[x[ch[::2]]-1.2e-5, x[ch[1::2]-1]+1.2e-5]; E = E[np.argsort(E[:, 0]-E[:, 1])[:60]]; E = E[np.argsort(E[:, 0])]; t, w, e = nodes(E, 160); dd = 2*e
    if np.abs(P(t)).min() < 1e-12*np.abs(c).sum()*(kind > 0) or np.abs(P(t)).min() == 0: skipped += 1; continue
    cost = (w*np.log(np.abs(dP(t)/P(t)-1j*L)+1e-300)).sum()-np.log(abs(dP([b])[0]/P([b])[0]-1j*L)); k = (f, d); worst[k] = max(worst.get(k, -99), cost-np.log(4/dd))
print("skipped (rounding):", skipped); print("Proposition 5: largest cost - log(4/|E|) for (S/m, |E|):"); [print("   S/m = %4.1f: "%f, {d: round(float(worst[(f, d)]), 3) for d in (.01, .03, .1, .3) if (f, d) in worst}) for f in (3., 3.3, 4., 6., 12.)]
