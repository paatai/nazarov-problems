"""Paper numbering: Theorem B2 = Theorem J.

Hostile audit B: direct evaluation of ell_nu(g) from (local1) for the mixed measure of Theorem B2,
nu = delta_{-1} + rho(t) dt,  rho = c_b t_+^{b/2} (1/(1+t) + (2-b)/(2b)),  c_b = sin(pi b/2)/pi,
and controls with the regular part's coefficient multiplied by (1+eps).

g = A*phi1 + phi2, phi1 = C^1 bump on [-1.5,-0.5] with phi1(-1) = 1, phi2 = C^1 bump on [-0.5, 2.5] times (x - m2);
A chosen so that int g dnu = 0. J = (-3, 4).
ell = [atom-density cross] + [density-density] + [far],
cross  = int_0^4 k(-1-tau)[g(tau) - g(-1)] rho(tau) dtau,
dd     = int_0^4 rho(tau) int_0^{4-tau} u^{-b}[g(tau) - g(tau+u)] rho(tau+u) du dtau,
far    = int_4^inf k(g nu)(t) rho(t) dt,  k(g nu)(t) = sum_{n>=1} c_n Mt_n t^{-b-n}, Mt_n = int tau^n g dnu (atom included).
"""
import mpmath as mp

mp.mp.dps = 16


def bump(x, a, c):
    y = (x - (a + c) / 2) / ((c - a) / 2)
    return (1 - y * y) ** 2 if abs(y) < 1 else mp.mpf(0)


def run(b, reg_factor=1, m2=None):
    cb = mp.sin(mp.pi * b / 2) / mp.pi
    c1 = cb * (2 - b) / (2 * b) * reg_factor
    rho = lambda x: (cb * x ** (b / 2) / (1 + x) + c1 * x ** (b / 2)) if x > 0 else mp.mpf(0)
    phi1 = lambda x: bump(x, mp.mpf("-1.5"), mp.mpf("-0.5"))
    if m2 is None:
        m2 = mp.mpf("0.8")
    phi2 = lambda x: bump(x, mp.mpf("-0.5"), mp.mpf("2.5")) * (x - m2)
    P = mp.quad(lambda x: phi2(x) * rho(x), [0, 1, 2, mp.mpf("2.5")])
    A = -P  # atom mass 1, phi1(-1) = 1
    g = lambda x: A * phi1(x) + phi2(x)
    g_at = g(mp.mpf(-1))
    cross = mp.quad(lambda tau: -(1 + tau) ** (-b) * (g(tau) - g_at) * rho(tau), [0, 1, 2, mp.mpf("2.5"), 4])

    def inner(tau):
        f = lambda u: u ** (-b) * (g(tau) - g(tau + u)) * rho(tau + u)
        cut = mp.mpf("2.5") - tau
        pts = [0, 4 - tau] if cut <= 0 else [0, cut, 4 - tau]
        return mp.quad(f, pts)

    dd = mp.quad(lambda tau: rho(tau) * inner(tau), [0, mp.mpf("0.5"), 1, 2, mp.mpf("2.5"), 4])
    far = mp.mpf(0)
    for n in range(1, 200):
        cn = mp.rf(b, n) / mp.factorial(n)
        Mt = (-1) ** n * g_at + mp.quad(lambda x: x ** n * g(x) * rho(x), [0, 1, 2, mp.mpf("2.5")])
        # regular part in closed form: int_4^inf t^{-b-n} t^{b/2} dt = 4^{1-n-b/2}/(n+b/2-1)
        In = c1 * mp.mpf(4) ** (1 - n - b / 2) / (n + b / 2 - 1) \
            + mp.quad(lambda t: t ** (-b - n) * cb * t ** (b / 2) / (1 + t), [4, 8, 16, 64, mp.inf])
        term = cn * Mt * In
        far += term
        if n > 5 and abs(term) < mp.mpf(10) ** (-mp.mp.dps):
            break
    mean = g_at + mp.quad(lambda x: g(x) * rho(x), [0, 1, 2, mp.mpf("2.5")])
    return cross + dd + far, mean, g_at


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        mp.mp.dps = int(sys.argv[1])
    print(f"dps = {mp.mp.dps}")
    for b in [mp.mpf("0.5"), mp.mpf("0.8")]:
        m0 = mp.sin(mp.pi * b / 2) / mp.pi * mp.beta(1 + b / 2, b / 2)
        ell, mean, gat = run(b)
        print(f"beta={b}: B2 measure: ell(g) = {mp.nstr(ell, 8)}   [int g dnu = {mp.nstr(mean, 3)}, g(-1) = {mp.nstr(gat, 6)}]")
        for f in [mp.mpf("1.1"), mp.mpf(0)]:
            ellc, _, gatc = run(b, reg_factor=f)
            # (H1) holds; W = W_+ on (0,inf) and W(-1) - W_+ = (f-1) m0, so ell = -g(-1)(f-1) m0
            print(f"           control, regular coefficient x{mp.nstr(f, 2)}: ell(g) = {mp.nstr(ellc, 10)}"
                  f"   predicted -(f-1) m0 g(-1) = {mp.nstr(-(f - 1) * m0 * gatc, 10)}")
        sys.stdout.flush()
