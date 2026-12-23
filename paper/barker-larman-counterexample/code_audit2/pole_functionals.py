"""
Audit 2, part 5 (for the optional section on real-analytic bodies): the linear functionals of a pole.

y_+, y_-: the two loops of varphi_0 (closed up to an error exp(-pi^2/kappa), negligible here), y_sigma(0)=varpi/2.
K(u,c) = (N/2) (sin(Nu/2)/sin(Nc/2))^4 cot(N(u-c)/2).   For xi in the lower half plane, c = y_tau(xi):
   int_R K(y_sigma(x),c) y_tau'(xi) e^{-2 pi i k x} dx  =  -2 pi i psi'(xi) e^{-2 pi i k psi(xi)} + exponentially small,
where y_sigma(psi(xi)) = y_tau(xi).  Printed: both sides (relative difference), and the two exponents of (gap),
divided by b_0 tau_*:   Im(psi(xi)-xi) <= -0.6  at xi = -i h_+,   Im(psi^{-1}(xi)-xi) <= 0.4 at xi = 1/delta - i h_-.
"""
import mpmath as mp
from geometry_and_curves import Par

mp.mp.dps = 50


class Loops:
    def __init__(s, N, p, delta):
        P = s.P = Par(N, p, delta, K=30); s.x0 = {}
        for sg in (1, -1):                      # normalize: y(0) = varpi/2
            a = (-mp.log(mp.mpf(4) / N)) / P.kap
            s.x0[sg] = mp.findroot(lambda x: s.raw(sg, x) - P.per / 2, (a, a + 1), tol=1e-40)

    def raw(s, sg, x):
        P = s.P; n = 0
        while mp.exp(-P.kap * mp.re(x + n)) > mp.mpf('0.02') * 4 / P.N / max(1, P.tb): n += 1
        z = mp.exp(-P.kap * (x + n)); y1, y = P.Yz(sg, P.lam * z), P.Yz(sg, z)
        for _ in range(n): y1, y = y, y - P.gam(sg, P.Gam(sg, y1 - y) - P.phi0(y))
        return y

    def y(s, sg, x): return s.raw(sg, x + s.x0[sg])
    def dy(s, sg, x):
        h = mp.mpf(10) ** -12; return (s.y(sg, x + h) - s.y(sg, x - h)) / (2 * h)

    def orbit(s, sg, frac, X):                  # y(frac+n), |n| <= X
        P = s.P; x = frac + X; z = mp.exp(-P.kap * (x + s.x0[sg]))
        y1, y = P.Yz(sg, P.lam * z), P.Yz(sg, z); out = {}
        for n in range(X, -X - 1, -1):
            out[n] = y; y1, y = y, y - P.gam(sg, P.Gam(sg, y1 - y) - P.phi0(y))
        return out

    def psi(s, sg, tau, xi):
        c = s.y(tau, xi); g = mp.mpc(xi)
        for _ in range(12):
            f = s.y(sg, g) - c; g -= f / s.dy(sg, g)
            if abs(f) < 1e-30: break
        return g


def run(N, p, delta, ts):
    L = Loops(N, p, delta); P = L.P; d = P.d; ts = mp.mpf(ts); MM = 12; X = int(70 / (4 * P.kap)) + 5
    b0 = 8 * P.tb / (3 * N); hp = ts / d; hm = hp + b0 * ts / 2
    orb = {sg: [L.orbit(sg, mp.mpf(j) / MM, X) for j in range(MM)] for sg in (1, -1)}
    for tau, xi in ((1, mp.mpc(0, -hp)), (-1, mp.mpc(1 / d, -hm))):
        c = L.y(tau, xi); dc = L.dy(tau, xi); sc = mp.sin(N * c / 2); txt = []
        for sg in (tau, -tau):
            ps = xi if sg == tau else L.psi(sg, tau, xi); dps = 1 if sg == tau else dc / L.dy(sg, ps)
            for k in (1, 2):
                tot = mp.mpc(0)
                for j in range(MM):
                    e = mp.expjpi(-2 * k * mp.mpf(j) / MM)
                    tot += e * mp.fsum(mp.mpf(N) / 2 * (mp.sin(N * y / 2) / sc) ** 4 * mp.cot(N * (y - c) / 2) for y in orb[sg][j].values())
                tot *= dc / MM; ex = -2j * mp.pi * dps * mp.exp(-2j * mp.pi * k * ps)
                txt.append(mp.nstr(abs(tot - ex) / abs(ex), 2))
        gap = mp.im(ps - xi) / (b0 * ts)
        print(f"N={N:2d} p={p} delta={delta} tau_*={mp.nstr(ts, 3)} pole on the loop {tau:+d}: relative errors (own loop k=1,2; other loop k=1,2) "
              + " ".join(txt) + f" ; Im shift/(b_0 tau_*) = {mp.nstr(gap, 5)}", flush=True)


if __name__ == "__main__":
    print(__doc__)
    for N, p in ((4, 1), (6, 1), (8, 3), (12, 3)):
        run(N, p, '0.05', '0.1')
    run(6, 1, '0.025', '0.05')
