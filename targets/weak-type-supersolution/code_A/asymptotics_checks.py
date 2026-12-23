# Curated by Paata Ivanisvili
# Checks for constructor_A_asymptotics.md (C(Q) ~ 4/(8-e) Q log Q).  Long double arithmetic; about 6 minutes on one core.
# Part 1: the extremal profile and the threshold theta* = 4/(8-e).
# Part 2: the supersolution of section 4: parameter conditions (P0)-(P5), one-step inequality on random and adversarial splittings,
#         and mutation tests (the inequality must fail when a condition is violated).
# Names: s.t = r, s.Gmax = G_*, s.k1 = kappa_1, s.x0 = x_0, s.k = k of the report; U is B_1 with F = |x|m, divided by Qm, minus k|x|.
import numpy as np
LD = np.longdouble
E = np.exp(LD(1)); LOG2 = np.log(LD(2)); THS = LD(4)/(8-E)

def logp(z, B):                      # log p, p(s)=s exp(-s/B) on (0,B], (2B-s) exp(s/B-2) on [B,2B)
    lo = np.minimum(z, B); hi = np.maximum(z, B)
    return np.where(z <= B, np.log(lo)-lo/B, np.log(2*B-hi)+hi/B-2)

def part1():
    print("Part 1. theta* =", float(THS))
    for B in (0.7, 0.8, 0.95):
        s = np.linspace(LD(0), LD(2*B), 20001)[1:-1]; p = np.exp(logp(s, LD(B)))
        for sg in (1, -1):
            f = p*np.exp(sg*s/B); d2 = f[2:]-2*f[1:-1]+f[:-2]
            print(f"  theta={B}: max second difference of p exp({'+' if sg > 0 else '-'}s/theta): {float(d2.max()):.1e} (>0 only by rounding)")
    for B in (THS-LD(1e-6), THS, THS+LD(1e-6)):
        # max over 0<s'<=s<=1 of n(s')/n(s), n=p exp(-s/theta): attained at s'=theta/2, s=1
        s = np.linspace(LD(0), LD(1), 400001)[1:]; n = logp(s, B)-s/B
        r = np.exp((np.maximum.accumulate(n)-n).max())
        print(f"  theta-theta*={float(B-THS):+.0e}: max n(s')/n(s) - 2 = {float(r-2):+.3e}   closed form {float(B*E/(2*(2*B-1))-2):+.3e}")

class Sup:
    def __init__(s, th, thp, eps1, tau, om0, Q, drop=None):
        s.th, s.thp, s.e1, s.tau, s.om0, s.Q = map(LD, (th, thp, eps1, tau, om0, Q))
        assert 1+om0+tau < 2*thp                                                              # (P0)
        g = np.linspace(LD(0), 1+s.om0, 200001); s.shift = LD(0)
        G = s.G(g); s.shift = -G.min(); G = s.G(g); gp = s.Gp(g)
        s.Gmax = G.max(); CG = np.abs(g*gp-G).max()
        f = s.G(g[g <= 1])-(1+s.e1)*g[g <= 1]
        s.mu = s.th*LOG2-(np.maximum.accumulate(f)-f).max()                                   # (P2)
        mu = s.mu if s.mu > 0 else LD(0.01)
        s.delta = s.e1/2; s.M1 = (1+s.e1)/s.delta
        s.c = s.e1/8; s.b = s.c*s.om0/4
        s.t = min(s.e1/2, mu/(4*max(s.Gmax, LD(1))))
        s.x0 = min(s.e1*s.th/(16*s.M1), mu/(4*s.M1), LD(1)/9)
        s.P1 = (1-s.t/2)*(s.th-2*s.M1*s.x0)-(1+s.e1)**2*s.thp                                 # (P1)
        eta = LD(0.13)
        while s.Gmax*(1.5*eta+s.t/2)+s.th*eta*np.log(1/eta)+s.M1*s.x0+2*eta+s.c/s.Q > mu: eta /= LD(1.05)
        s.eta = eta                                                                           # (P3)
        s.k1 = max(s.Gmax, CG, (2/s.om0)*(s.Gmax*(1/eta+1.5)+3*(1+1/eta)))                    # (P4)
        s.C2 = max(2*s.th, 16*s.M1, 8*s.M1/s.b, 16/s.t, 8*s.Gmax/s.t, 8*(3*s.Gmax/s.t+2*s.M1+16*s.M1/(s.c*s.om0)))   # (P5)
        s.k = s.k1+s.C2+s.th*np.log(s.Q)+2/s.x0
        s.ok = bool(s.mu > 0 and s.P1 >= 0 and 1/s.Q < s.x0 and not drop)
        if drop == "C2": s.C2 = 2*s.th
        print(f"  theta={th} theta'={thp} eps1={eps1} tau={tau} om0={om0} Q={Q:.0e}: (P1) slack {float(s.P1):.1e}, (P2) mu={float(s.mu):.3f}, "
              f"G_max={float(s.Gmax):.2f}, eta={float(eta):.1e}, x0={float(s.x0):.1e}, kappa1={float(s.k1):.1e}, C2={float(s.C2):.1e}; conditions hold: {s.ok}")
    def G(s, sig): return s.thp*logp(sig+s.tau, s.thp)+s.shift
    def Gp(s, sig):
        z = sig+s.tau; B = s.thp
        return np.where(z <= B, B/z-1, 1-B/(2*B-z))
    def al(s, y):
        a = np.abs(y); return (1+s.e1)*np.where(a <= s.delta, y*y/(2*s.delta), a-s.delta/2)
    def rho(s, x):
        a = np.abs(x); r = s.t/s.Q; return np.where(a <= r, a*a/(2*r), a-r/2)
    def Psi(s, x):
        a = np.abs(x); Q, th, C2, X3 = s.Q, s.th, s.C2, 3*s.x0
        am = np.minimum(np.maximum(a, 1/Q), X3)
        mid = th*am*np.log(Q*am)+(C2-th)*am+(th-C2/2)/Q
        return s.k1*a+np.where(a <= 1/Q, C2*Q*a*a/2, mid+np.maximum(a-X3, 0)*(C2+th*np.log(Q*X3)))
    def v(s, x, y, sig): return s.al(y)*(sig-(s.c+s.b*sig**2)/s.Q)+s.rho(x)*s.G(sig)-s.Psi(x)
    def U(s, x, y, sig): return np.minimum(sig-s.k*np.abs(x), s.v(x, y, sig))      # B_1 with F=|x|m, divided by Qm, minus k|x|

def sample(S, n, rng):
    Q = float(S.Q); x0 = float(S.x0); de = float(S.delta); lo = np.log(1e-4/Q); hi = np.log(3*x0)
    pm = lambda: rng.choice([-1., 1.], n)
    x = np.exp(rng.uniform(lo, hi, n)); x[rng.random(n) < .02] = 0
    r = rng.random(n)
    xi = np.where(r < .3, rng.uniform(-2, 2, n), np.where(r < .55, -1+pm()*np.exp(rng.uniform(-16, 0, n)), np.where(r < .75, -1., pm()*np.exp(rng.uniform(-10, 8, n)))))
    X = np.where(x > 0, x*xi, pm()*np.exp(rng.uniform(lo, hi, n)))
    r = rng.random(n)
    y = np.where(r < .4, rng.uniform(-1.05, 1.05, n), np.where(r < .8, pm()*np.exp(rng.uniform(-40, 0, n)), pm()*de*(1+np.exp(rng.uniform(-20, 0, n)))))
    Y = X*np.where(rng.random(n) < .7, pm(), rng.uniform(-1, 1, n))
    r = rng.random(n)
    sig = np.where(r < .4, rng.uniform(1/Q, 1, n), np.where(r < .65, np.exp(rng.uniform(np.log(1/Q), 0, n)), 1-np.exp(rng.uniform(-12, 0, n))*(1-1/Q)))
    sig = np.where(rng.random(n) < .15, 1., sig); dm = sig-1/Q
    r = rng.random(n)
    D = dm*np.where(r < .6, rng.random(n), np.where(r < .8, np.exp(rng.uniform(-14, 0, n)), 1-np.exp(rng.uniform(-12, 0, n))))
    return [LD(a) for a in (x, y, sig, X, Y, D)]

def test(S, n, rng):
    x, y, sig, X, Y, D = sample(S, n, rng); sp, sm = sig+D, np.maximum(sig-D, 1/S.Q); D = sig-sm; sp = sig+D
    one = np.ones(n, dtype=LD)
    up = np.where(sp <= 1, S.U(x+X, y+Y, np.minimum(sp, one)), sp*S.U(x+X, y+Y, one))
    um = S.U(x-X, y-Y, sm); u0 = S.U(x, y, sig)
    gap = u0-(up+um)/2
    tol = LD(1e-17)*(np.abs(u0)+np.abs(up)+np.abs(um)+sig+(S.k+S.C2)*(np.abs(x)+np.abs(X)))
    inside = u0 < sig-S.k*np.abs(x)-tol
    return int((gap < -tol).sum()), int(inside.sum()), int((inside & (sp > 1+S.om0)).sum()), int((inside & (sp > 1) & (sp <= 1+S.om0)).sum())

def B1(S, F, f, lam, w, m):          # the function of Theorem B, in the original variables
    Q = S.Q; return np.minimum(w, Q*S.k*F+Q*m*S.v(f, 1-lam, w/(Q*m)))

def test_full(S, n, rng):            # B_1(V) >= (B_1(V_+)+B_1(V_-))/2 for V=(F,f,lambda,w,m), m=min(m_+,m_-), random F_+-, m_+-
    Q = S.Q; x, y, sig, X, Y, D = sample(S, n, rng); sm = np.maximum(sig-D, 1/Q); D = sig-sm; sp = sig+D
    wp, wm = Q*sp, Q*sm; lo = np.maximum(LD(1), sp)                       # m_- = 1, m_+ in [max(1,w_+/Q), w_+]
    r = rng.random(n); mp = np.where(r < .5, lo, lo*np.exp(LD(rng.random(n))*np.log(wp/lo))); mp = np.minimum(np.maximum(mp, wp/Q), wp)
    fp, fm = x+X, x-X; g = lambda: np.where(rng.random(n) < .5, LD(1), 1+LD(np.exp(rng.uniform(-10, 3, n))))
    Fp, Fm = np.abs(fp)*mp*g(), np.abs(fm)*g(); F = (Fp+Fm)/2; w = (wp+wm)/2; sc = LD(np.exp(rng.uniform(-3, 3, n)))   # homogeneity factor
    bp = B1(S, sc*Fp, fp, 1-(y+Y), sc*wp, sc*mp); bm = B1(S, sc*Fm, fm, 1-(y-Y), sc*wm, sc); b0 = B1(S, sc*F, x, 1-y, sc*w, sc)
    gap = b0-(bp+bm)/2; tol = LD(1e-16)*sc*(w+Q*(S.k+S.C2)*(np.abs(fp)*mp+np.abs(fm)+F))
    return int((gap < -tol).sum()), int((b0 < -tol).sum())

def cond_check(S, rng, n=10**6):     # (C0)-(C3) of section 4 on random points
    Q = float(S.Q); one = 1
    x = LD(np.exp(rng.uniform(np.log(1e-5/Q), 1, n))*rng.choice([-1., 1.], n)); y = LD(rng.uniform(-3, 3, n)); sig = LD(np.exp(rng.uniform(np.log(1/Q), np.log(1+float(S.om0)), n)))
    v = S.v(x, y, sig); tol = LD(1e-16)*S.k*(np.abs(x)+1/S.Q)
    c0 = (v+S.k*np.abs(x) >= -tol).all()
    out = (np.abs(y) >= 1) | (np.abs(x) >= S.x0); c1 = (v-sig+S.k*np.abs(x) >= -tol)[out].all()
    c2 = (S.v(x, 0*y, sig) <= tol).all()
    vs = S.al(y)*(1-2*S.b*sig/S.Q)+S.rho(x)*S.Gp(sig); c3 = (sig*vs-v >= -tol).all()
    return c0, c1, c2, c3

if __name__ == "__main__":
    rng = np.random.default_rng(20261222)
    part1()
    print("Part 2. Supersolution; conditions satisfied: no violation expected")
    for par in [(.95, .85, .04, .05, .2), (.9, .83, .035, .05, .1), (.8, .775, .012, .02, .05), (.77, .763, .004, .005, .02)]:
        for Q in (1e8, 1e14, 1e60):
            S = Sup(*par, Q); c = cond_check(S, rng); tot = np.zeros(4, dtype=int)
            for _ in range(4): tot += np.array(test(S, 5*10**5, rng))
            full = test_full(S, 5*10**5, rng)
            print(f"    (C0)-(C3) hold: {all(map(bool, c))}; reduced form: 2000000 splittings, violations {tot[0]} (B_1<w: {tot[1]}; of these sigma_+>1+om0: {tot[2]}, 1<sigma_+<=1+om0: {tot[3]}); "
                  f"original variables: 500000 splittings, violations {full[0]}, negative values {full[1]}")
    print("Part 2b. Mutations: violations expected")
    for par, drop, why in [((.74, .73, .004, .02, .05), None, "theta<theta*"), ((.70, .69, .004, .02, .05), None, "theta<theta*"),
                           ((.8, .9, .012, .02, .05), None, "profile violates (P1)"), ((.9, .83, .035, .05, .1), "C2", "C2 too small")]:
        print("  "+why); S = Sup(*par, 1e14 if drop else 1e60, drop=drop); tot = np.zeros(4, dtype=int)
        for _ in range(4): tot += np.array(test(S, 5*10**5, rng))
        print(f"    violations {tot[0]} of 2000000")
