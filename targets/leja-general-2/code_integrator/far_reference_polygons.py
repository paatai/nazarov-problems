# Curated by Paata Ivanisvili
# The test of far_reference_square.py for other sets: a triangle with a small angle, a bent segment (corner and end point).
# Evidence only. For the base point y at distance rho from the vertex v on a side, with q+- = y +- h nu, z0 = v - rho e, z1 = v - rho e/2,
# prints the smallest value of gain (rho+t)/h over the mesh, with and without the restart.
import numpy as np, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + '/far_reference_square.py').read(); exec(src[:src.index("def run(")])

def test(name, pts, closed, k, rho, fr, toward, e, nu):
    # y lies on the segment pts[k] -> pts[k+1] at distance rho from pts[k] (toward = 0) or from pts[k+1] (toward = 1)
    n = len(pts); segs = [(pts[i], pts[(i + 1) % n]) for i in range(n if closed else n - 1)]
    sm = 1e-4 * rho; a, b = [], []
    for i, (A, B) in enumerate(segs):
        brk = [(0, sm), (1, sm)]
        if i == k:
            s = rho / abs(B - A); s = s if toward == 0 else 1 - s
            brk.append((s, .02 * fr * rho))
        p = side(A, B, brk); a.append(p[:-1]); b.append(p[1:])
    a = np.concatenate(a); b = np.concatenate(b); mid = (a + b) / 2; m = len(mid)
    M = np.zeros((m + 1, m + 1))
    for i in range(m): M[i, :m] = seglog(mid[i], a, b)
    M[:m, m] = 1; M[m, :m] = 1; Mi = np.linalg.inv(M)
    def harm(q):
        s = Mi @ np.append(np.log(abs(mid - q)), 1.0); return s[:m], s[m]
    A, B = segs[k]; d = (B - A) / abs(B - A); v = A if toward == 0 else B; y = v + rho * d * (1 if toward == 0 else -1)
    h = fr * rho; w0, g0 = harm(v - rho * e); w1, _ = harm(v - .5 * rho * e)
    wp, gp = harm(y + h * nu); wm, _ = harm(y - h * nu)
    r = (wp / w0)[w0 > 1e-12].min() / fr; eps = max(r, 0) / 4; t = abs(mid - y)
    f = lambda lam: ((np.log(t) + .5 * np.log(1 + h * h / t ** 2) - M[:m, :m] @ lam) * (rho + t) / h).min()
    lam = .5 * (wp + wm) - eps * fr * (w0 - w1)
    print('%-28s rho %.4f  Harnack constant %.3f  min gain(rho+t)/h with restart %.4f, without %.4f' % (name, rho, r, f(lam), f(.5 * (wp + wm))))

u = lambda deg: np.exp(1j * np.pi * deg / 180)
# triangle 0, 1, p with the angle 20 degrees at 0; the outer normal of the side [0,1] is -i
T = [0, 1, .9 * u(20)]; print('triangle with an angle of 20 degrees')
for rho in [.1, .01, .001]:
    test('small angle, side [0,1]', T, True, 0, rho, .1, 0, u(10), -1j)
ang1 = np.angle((T[2] - 1) / (0 - 1)); print('angle at 1: %.1f degrees' % abs(np.degrees(ang1)))
for rho in [.1, .01, .001]:
    test('vertex 1, side [0,1]', T, True, 0, rho, .1, 1, -np.exp(1j * ang1 / 2), -1j)
for beta in [30, 150]:
    G = [u(beta), 0, 1]; print('bent segment, beta = %d' % beta)
    for rho in [.1, .01, .001]:
        test('corner, side [0,1]', G, False, 1, rho, .1, 0, u(beta / 2), -1j)
    for rho in [.1, .01, .001]:
        test('end point 1', G, False, 1, rho, .1, 1, -1 + 0j, 1j)
