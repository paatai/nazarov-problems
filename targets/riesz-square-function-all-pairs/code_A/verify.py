# Curated by Paata Ivanisvili
# Rigorous (ball arithmetic, python-flint/arb) check that the multiplier of B = B0 + eps*B^{(k)} is >= 0
# on the compact region  0<=l<=Lmax, 0<=tau<=T0, s in [sa,sb]   (the complement is handled by Lemma T in constructor_A.md).
#   b_l(tau) = 2 Re G,  G = i tau M1 + eps Q(k-i tau) Mk,
#   M_k = C_{s-k} Gamma((l+s-i tau)/2) Gamma((l-k+i tau)/2) / [Gamma((l+d-s+i tau)/2) Gamma((l+d+k-i tau)/2)],
#   C_g = pi^{d/2} Gamma((d-g)/2)/Gamma(g/2),   Q(w) = q0 (1-w/2) - w(w-1)/2,  q0 = -k(k-1)/(k-2).
# Near tau=0 (l != 1) we use Re G(0)=Re G'(0)=0 and check Re G''/2 > 0 on [0,tau1] (Taylor, ball series).
# usage: python3 verify.py d k_num k_den eps_num eps_den sa sb Lmax T0 [lmin lmax_run]
import sys, time, math
from flint import arb, acb, acb_series, ctx, fmpq
ctx.prec = 80
I = acb(0, 1)

def gam(z):
    """Gamma(z) for an acb ball, shifting to Re z >= 1.5 first"""
    x = float(z.real.mid())
    if x >= 1.5:
        return z.gamma()
    m = int(math.ceil(1.5 - x))
    p = acb(1)
    for j in range(m):
        p = p * (z + j)
    return (z + m).gamma() / p

def gam_s(z, n):
    """Gamma of an acb_series (length n), with shift"""
    x = float(z.coeffs()[0].real.mid())
    if x >= 1.5:
        return z.gamma()
    m = int(math.ceil(1.5 - x))
    p = acb_series([1], prec=n)
    for j in range(m):
        p = p * (z + j)
    return (z + m).gamma() / p

class Setup:
    def __init__(self, d, k, eps):
        self.d = arb(d); self.k = k; self.eps = eps
        self.q0 = -k * (k - 1) / (k - 2)
        self.pid2 = arb.pi() ** (self.d / 2)

    def C(self, g):
        return self.pid2 * ((self.d - g) / 2).gamma() / (g / 2).gamma()

    def G(self, l, s, tau):
        """G as an acb ball; s, tau arb balls"""
        d, k = self.d, self.k
        it = I * tau
        z1 = (l + s - it) / 2; z3 = (l + d - s + it) / 2
        E = gam(z1) / gam(z3)
        z4 = (l + d + 1 - it) / 2
        if l == 1:
            A = 2 * gam(1 + it / 2) / gam(z4)          # i tau Gamma(i tau/2) = 2 Gamma(1+i tau/2)
        else:
            A = it * gam((l - 1 + it) / 2) / gam(z4)
        y2 = (l - k + it) / 2; y4 = (l + d + k - it) / 2
        w = k - it
        Q = self.q0 * (1 - w / 2) - w * (w - 1) / 2
        B = Q * gam(y2) / gam(y4)
        return E * (self.C(s - 1) * A + self.eps * self.C(s - k) * B)

    def G2(self, l, s, tau_ball, n=3):
        """Taylor coefficients (series in h, tau = tau_ball + h) of G; returns list of acb"""
        d, k = self.d, self.k
        h = acb_series([acb(tau_ball), 1], prec=n)   # tau as a series
        ih = h * I
        S = acb(s)
        z1 = (l + S - ih) / 2; z3 = (l + d - S + ih) / 2
        z4 = (l + d + 1 - ih) / 2
        E = gam_s(z1, n) / gam_s(z3, n)
        A = ih * gam_s((l - 1 + ih) / 2, n) / gam_s(z4, n)
        y2 = (l - k + ih) / 2; y4 = (l + d + k - ih) / 2
        w = k - ih
        Q = self.q0 * (1 - w / 2) - w * (w - 1) / 2
        B = Q * gam_s(y2, n) / gam_s(y4, n)
        Gs = E * (self.C(S - 1) * A + self.eps * self.C(S - k) * B)
        return Gs.coeffs()

def iv(a, b):
    """rigorous arb ball containing the interval [a,b]; a,b are floats (exact dyadic numbers)"""
    return arb(a).union(arb(b))

def grid(a, b, n):
    """n+1 float endpoints; neighbouring boxes share identical endpoints, ends are exactly a and b"""
    e = [a + i * (b - a) / n for i in range(n + 1)]
    e[0] = a; e[-1] = b
    return e

def check_box(st, l, s0, s1, t0, t1):
    """True if Re G > 0 on the box (tau>0 boxes)"""
    S = iv(s0, s1); T = iv(t0, t1)
    g = st.G(l, S, T)
    # normalise by the modulus at the box centre to keep numbers O(1)
    gc = st.G(l, arb((s0 + s1) / 2), arb((t0 + t1) / 2))
    nrm = abs(gc).mid()
    re = g.real / nrm
    return re > 0, float(re.lower()), float(re.upper())

def check_strip(st, l, s0, s1, t1):
    """l != 1: Re G(0)=Re G'(0)=0; check Re of second Taylor coefficient > 0 on [0,t1]"""
    S = iv(s0, s1); T = iv(0.0, t1)
    c = st.G2(l, S, T, 3)
    gc = st.G2(l, arb((s0 + s1) / 2), arb(t1 / 2), 3)
    nrm = abs(gc[2]).mid() + abs(gc[1]).mid() * 0
    re = c[2].real / nrm
    return re > 0, float(re.lower())

def run(d, k, eps, sa, sb, lmin, lmax, T0, tau1=0.05, ds0=0.25, dt0=0.25, maxdepth=14, log=None):
    st = Setup(d, k, eps)
    tot_boxes = 0; fails = []
    t_start = time.time()
    for l in range(lmin, lmax + 1):
        nb = 0; worst = 1e9
        # strip near tau=0
        stack = []
        ns = int(math.ceil((sb - sa) / ds0))
        if l != 1:
            es = grid(sa, sb, ns)
            sst = [(es[i], es[i + 1], 0) for i in range(ns)]
            while sst:
                a, b, dep = sst.pop()
                ok, lo = check_strip(st, l, a, b, tau1); nb += 1
                if ok:
                    worst = min(worst, lo); continue
                if dep >= maxdepth:
                    fails.append(('strip', l, a, b)); continue
                m = (a + b) / 2
                sst += [(a, m, dep + 1), (m, b, dep + 1)]
            tstart = tau1
        else:
            tstart = 0.0
        nt = int(math.ceil((T0 - tstart) / dt0))
        es = grid(sa, sb, ns); et = grid(tstart, T0, nt)
        for i in range(ns):
            for j in range(nt):
                stack.append((es[i], es[i + 1], et[j], et[j + 1], 0))
        while stack:
            a, b, c, e, dep = stack.pop()
            ok, lo, hi = check_box(st, l, a, b, c, e); nb += 1
            if ok:
                worst = min(worst, lo); continue
            if dep >= maxdepth:
                fails.append(('box', l, a, b, c, e, lo, hi)); continue
            ms = (a + b) / 2; mt = (c + e) / 2
            # split the dimension with larger relative width in the parameter scale
            if (b - a) / ds0 >= (e - c) / dt0:
                stack += [(a, ms, c, e, dep + 1), (ms, b, c, e, dep + 1)]
            else:
                stack += [(a, b, c, mt, dep + 1), (a, b, mt, e, dep + 1)]
        tot_boxes += nb
        msg = f"l={l} boxes={nb} worst_lower={worst:.3e} fails={len(fails)} t={time.time()-t_start:.0f}s"
        print(msg, flush=True)
        if log: log.write(msg + "\n"); log.flush()
    return tot_boxes, fails

if __name__ == "__main__":
    d = int(sys.argv[1]); k = fmpq(int(sys.argv[2]), int(sys.argv[3])); eps = fmpq(int(sys.argv[4]), int(sys.argv[5]))
    k = arb(k); eps = arb(eps)
    sa = float(sys.argv[6]); sb = float(sys.argv[7]); Lmax = int(sys.argv[8]); T0 = float(sys.argv[9])
    lmin = int(sys.argv[10]) if len(sys.argv) > 10 else 0
    lmax = int(sys.argv[11]) if len(sys.argv) > 11 else Lmax
    nb, fails = run(d, k, eps, sa, sb, lmin, lmax, T0)
    print("TOTAL boxes", nb, "FAILS", len(fails))
    for f in fails[:50]:
        print("FAIL", f)
