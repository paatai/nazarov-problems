# Hostile auditor H -- evidence only (not proof).
# Euler-Maruyama particles (planar, Cartesian) for the linear flow dX = grad Phi~(X,u) du + sqrt(2) dW in a prescribed radial,
# piecewise-constant, nonincreasing-in-time rho2(r,u) with eaten mass <= pi theta/2 (the bathtub constraint up to tau_C).
# Tests, term by term (theta = 1, chi = gamma), for starts |x| = 1/2 and x = 0 on [0, w], w = gamma/4:
#   Lemma 3.2(a)  E int chi A = 2w - (E|X_T|^2 - |x|^2)/2                       (virial identity)
#   Lemma 3.2(b)  chi E J = E int |b|^2 + E int d_u Phi~ + Phi~(x,0) - E Phi~(X_T,T)   (potential identity)
#   Lemma 3.2(c)  (E int chi A)^2 <= E int R^2 * E int |b|^2                       (Cauchy-Schwarz)
#   Lemma 3.1     max_u E|X_u|^2 <= 2.01;     Prop 3.3(a)  E J / (theta w / gamma) >= 1.66.
import sys
import numpy as np

GAMMA = 100.0
R1 = 2 ** -0.5
RG = np.linspace(0.0, 8.0, 8001)


def tables(bps, vals, gamma):
    """rho2 = vals[j] on [bps[j], bps[j+1]) (theta = 1), 0 beyond bps[-1]. Returns rho2, G = chi A / r^2, Phi~ on RG."""
    rho2 = np.zeros_like(RG)
    A = np.zeros_like(RG)
    for j, v in enumerate(vals):
        lo, hi = bps[j], bps[j + 1]
        rho2[(RG >= lo) & (RG < hi)] = v
        A += v * (np.clip(RG, lo, hi) ** 2 - lo ** 2) / 2.0
    G = np.empty_like(RG)
    G[1:] = gamma * A[1:] / RG[1:] ** 2
    G[0] = G[1]
    f = np.zeros_like(RG)
    f[1:] = A[1:] / RG[1:]
    phi = -gamma * np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(RG))])
    return rho2, G, phi, A


def hist_thinning(u):
    rc = 0.75
    qinf = 1.0 - 0.5 / rc ** 2
    q = qinf + (1.0 - qinf) * np.exp(-u / 2.0)
    return [0.0, rc, 1.0], [q, 1.0]


def hist_hole(u):
    rc = R1 * min(1.0, u / 5.0) ** 0.5
    return [0.0, rc, 1.0], [0.0, 1.0]


def hist_narrow(u):
    a = 2.0 / np.sqrt(GAMMA)
    b = np.sqrt(a * a + 0.5 * min(1.0, u / 5.0))
    return [0.0, a, b, 1.0], [1.0, 0.0, 1.0]


def hist_static_thinned(u):
    q = 0.131
    rc = np.sqrt(0.5 / (1.0 - q))
    return [0.0, rc, 1.0], [q, 1.0]


HISTS = {"thinning core (rc=0.75, q->0.111)": hist_thinning,
         "expanding hole (rc->r1 by u=5)": hist_hole,
         "narrow core 2/sqrt(gamma), eaten annulus growing": hist_narrow,
         "static thinned core q=0.131 (worst static, gamma=100)": hist_static_thinned}


def eaten(bps, vals):
    m = 0.0
    for j, v in enumerate(vals):
        m += np.pi * (1.0 - v) * (bps[j + 1] ** 2 - bps[j] ** 2)
    return m


def simulate(hist, x0, w, gamma=GAMMA, npart=4000, dt=5e-4, seed=1):
    rng = np.random.default_rng(seed)
    X = np.tile(np.array(x0, float), (npart, 1))
    steps = int(round(w / dt))
    J = np.zeros(npart); IA = np.zeros(npart); Ib2 = np.zeros(npart); Idu = np.zeros(npart); IR2 = np.zeros(npart)
    rho2, G, phi, A = tables(*hist(0.0), gamma)
    R = np.hypot(X[:, 0], X[:, 1])
    phi_start = np.interp(R, RG, phi).mean()
    maxR2 = (R ** 2).mean()
    max_eaten = 0.0
    sq = np.sqrt(2.0 * dt)
    for k in range(steps):
        u = k * dt
        bps, vals = hist(u + dt)
        max_eaten = max(max_eaten, eaten(bps, vals))
        rho2n, Gn, phin, An = tables(bps, vals, gamma)
        g = np.interp(R, RG, G)
        Ar = g * R ** 2
        J += np.interp(R, RG, rho2) * dt
        IA += Ar * dt
        Ib2 += g * g * R ** 2 * dt
        IR2 += R ** 2 * dt
        Idu += np.interp(R, RG, phin) - np.interp(R, RG, phi)
        X += -g[:, None] * X * dt + sq * rng.standard_normal(X.shape)
        R = np.hypot(X[:, 0], X[:, 1])
        maxR2 = max(maxR2, (R ** 2).mean())
        rho2, G, phi = rho2n, Gn, phin
    phi_end = np.interp(R, RG, phi).mean()
    x2 = float(np.dot(x0, x0))
    se = lambda a: a.std() / np.sqrt(npart)
    out = dict(EJ=J.mean(), seJ=se(J), EA=IA.mean(), seA=se(IA), Eb2=Ib2.mean(), Edu=Idu.mean(), ER2int=IR2.mean(),
               ERT2=(R ** 2).mean(), phi_start=phi_start, phi_end=phi_end, maxR2=maxR2, x2=x2, max_eaten=max_eaten)
    out["virial_rhs"] = 2 * w - (out["ERT2"] - x2) / 2
    out["pot_rhs"] = out["Eb2"] + out["Edu"] + phi_start - phi_end
    return out


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    names = list(HISTS)
    sel = names if which == "all" else [names[int(c)] for c in which]
    w = GAMMA / 4.0
    print(f"# gamma={GAMMA:g}, theta=1, w={w:g}, Euler-Maruyama dt=5e-4, 4000 paths; +- = one standard error")
    for name in sel:
        for x0, lab in [((0.5, 0.0), "|x|=1/2"), ((0.0, 0.0), "x=0")]:
            o = simulate(HISTS[name], x0, w)
            cs = o["EA"] ** 2 / (o["ER2int"] * o["Eb2"])
            print(f"{name}, start {lab}: max eaten mass/(pi/2) = {o['max_eaten']/(np.pi/2):.4f}")
            print(f"   (a) E int chiA = {o['EA']:.4f} +- {o['seA']:.4f}   vs 2w-(E|X_T|^2-|x|^2)/2 = {o['virial_rhs']:.4f}")
            print(f"   (b) chi E J = {GAMMA*o['EJ']:.4f} +- {GAMMA*o['seJ']:.4f}   vs E int|b|^2 + E int d_uPhi + Phi(x,0) - E Phi(X_T,T) = "
                  f"{o['Eb2']:.4f} + {o['Edu']:.4f} + ({o['phi_start']:.4f}) - ({o['phi_end']:.4f}) = {o['pot_rhs']:.4f}")
            print(f"   (c) (E int chiA)^2 / (E int R^2 * E int |b|^2) = {cs:.4f} (<= 1)")
            print(f"   Lemma 3.1: max_u E|X_u|^2 = {o['maxR2']:.4f} (<= 2.01);  Prop 3.3(a): E J/(theta w/gamma) = {GAMMA*o['EJ']/w:.3f} (>= 1.66)")
            sys.stdout.flush()
