# Curated by Paata Ivanisvili
# Hostile audit of N066 A3: a lower bound of the form c_eps exp(-(2+eps)T) for the event of Theorem 6. f0 = real polynomial (z+a1)(z-a2)((z-c)^2+d^2): the real
# axis is invariant, a saddle s on it has a separatrix that runs along the axis into a second saddle s1 with |F(s1)|-1 small. Then f0+i*eps: the life
# grows like log(1/eps)/lambda1, lambda1=1+|F(s1)|, and the curve ends near c-+id, at the distance > 1/2 from s1. mpmath arithmetic, RK4.
from mpmath import mp, mpf, mpc, log, sqrt, fabs, conj, arg, exp, pi, findroot
mp.dps = 60
def make(a1, a2, c, d, eps):
    r = [(-a1, 1), (a2, 1)]
    def ev(z):
        A = z + a1; B = z - a2; Q = (z - c) ** 2 + d * d; P = A * B * Q + mpc(0, eps); L1 = B * Q + A * Q + A * B * 2 * (z - c)
        L2 = 2 * Q + 2 * (A + B) * 2 * (z - c) + 2 * A * B; return P, L1, L2
    return ev
def crit(a1, a2, c, d):
    ev = make(a1, a2, c, d, 0); g = lambda x: ev(mpc(x))[1].real / ev(mpc(x))[0].real - x; xs = [-a1 + (a2 + a1) * mpf(k) / 400 for k in range(4, 397)]; out = []
    for u, v in zip(xs, xs[1:]):
        if g(u) * g(v) < 0: x = findroot(g, (u, v), solver='anderson'); P, D, E = ev(mpc(x)); out.append((x, (E / P - (D / P) ** 2).real))
    return out                                     # (position, F) on the axis; U_xx=F-1: F<-1: s (max along the axis, saddle); F>1: s1 (min along the axis, saddle)
if __name__ == "__main__":
    a1, a2, d = mpf('1.6'), mpf('1.6'), mpf('0.7')
    for c in (mpf('0.24'), mpf('0.2475'), mpf('0.25')):
        K = crit(a1, a2, c, d); s = [k for k in K if k[1] < -1]; s1 = [k for k in K if k[1] > 1]
        print("c=%s critical points on the axis (x,F):" % c, [(float(x), round(float(F), 4)) for x, F in K])
        if not s or not s1: continue
        s0 = s[0]; t0 = [k for k in s1 if k[0] > s0[0]][0]; lam1 = 1 + t0[1]; last = None
        for n in (8, 16, 24, 32, 40):
            eps = mpf(10) ** (-n); ev = make(a1, a2, c, d, eps); X = lambda z: z - conj(ev(z)[1] / ev(z)[0]); z = mpc(s0[0])
            for _ in range(30):
                P, D, E = ev(z); F = E / P - (D / P) ** 2; x = -X(z); z = z + (x + conj(F) * conj(x)) / (1 - abs(F) ** 2)
            s_ = z; z = s_ + mpf('1e-8') * exp(mpc(0, 1) * (pi - arg(F)) / 2) * (1 if exp(mpc(0, 1) * (pi - arg(F)) / 2).real > 0 else -1); r = mpf(0); r0 = None; path = []
            while True:
                x = X(z); path.append((r, z))
                if abs(x) > 40: break
                if r0 is None and abs(z - s_) > mpf('.05'): r0 = r
                h = mpf('.05') / (1 + abs(x) ** 2); k2 = X(z + h / 2 * x); k3 = X(z + h / 2 * k2); k4 = X(z + h * k3); z = z + h / 6 * (x + 2 * k2 + 2 * k3 + k4); r += h
            end = z; T = max(q - r0 for q, w in path if abs(w - end) >= mpf('.5')); msg = "" if last is None else "  T-increment/log(10^8)=%.4f (1/lambda1=%.4f)" % (float((T - last) / (8 * log(10))), float(1 / lam1)); last = T
            print("   eps=1e-%02d: time up to which the end is still >= 1/2 away: T=%.3f, end=(%.3f,%.3f)%s" % (n, float(T), float(end.real), float(end.imag), msg))
        print("   lambda1=%.4f: probability >= c exp(-lambda1 T)" % float(lam1))
