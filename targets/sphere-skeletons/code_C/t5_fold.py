"""Numerical (no rigour): at fold points c*(w0) (paper Lemma lem:chord(c); degenerate critical point exactly at w0),
(1) follow the two branches of the strong unstable manifold of w0 for the descending field and record their endpoints;
(2) in the eigenframe (x = centre direction, y = strong unstable direction) at w0, find the largest box
    Q = {|x| <= a, |y| <= b} (a = 0.6 b, so sigma b < a) on which the cone condition  sigma (A22 - A11) > |sigma^2 A21 - A12|  (sigma = 1/2,
    A = DV in that frame) holds on a 41x41 grid, and on which V_y > 0 on y = b, V_y < 0 on y = -b; repeat for parameters
    c on the segment beyond and before the fold (fr = 0.99, 1.01) with the same box.
usage: python3 t5_fold.py nsamples"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from clib import field, klein_to_uhs, in_Ch, W, OM

ZS = [1.0 + 0j, OM, OM ** 2]


def jac(w, wc, rho):
    D = abs(w - wc) ** 2 + rho ** 2
    al = 3 * rho ** 2 / D ** 2
    be = -3 * (w - wc) ** 2 / D ** 2 + 3 * np.conj(w * (w ** 3 + 2) / (w ** 3 - 1) ** 2)
    return al, be


def param(w0, fr):
    k = 2 * abs(w0) * (1 + abs(w0) ** 2) / (1 + abs(w0) ** 4)
    lam = fr / (1 + k)
    return klein_to_uhs((1 - lam) * W(w0) + lam * W(1 / w0 ** 2))


def endpoint(z0, wc, rho, tmax=60.0):
    def f(t, y):
        v = field(y[0] + 1j * y[1], wc, rho)
        v = v / (abs(v) + 1e-300)
        return [v.real, v.imag]
    def near(t, y):
        w = y[0] + 1j * y[1]
        return min(abs(w - z) for z in ZS) - 2e-3
    near.terminal = True
    sol = solve_ivp(f, (0, tmax), [z0.real, z0.imag], events=near, rtol=1e-9, atol=1e-12, max_step=0.01)
    w = sol.y[0, -1] + 1j * sol.y[1, -1]
    d = [abs(w - z) for z in ZS]
    j = int(np.argmin(d))
    return ['1', 'w', 'w2'][j] if d[j] < 3e-3 else f'stall@{w:.3f}'


def frame_A(w, wc, rho, eu):
    """DV as a real 2x2 matrix in the frame (e_c, e_u), e_c = i e_u."""
    al, be = jac(w, wc, rho)
    ec = 1j * eu
    cols = []
    for e in (ec, eu):
        dv = al * e + be * np.conj(e)
        cols.append([(dv * np.conj(ec)).real, (dv * np.conj(eu)).real])
    return np.array(cols).T


def box_ok(w0, eu, wc, rho, b, sigma=0.5, n=41):
    a = 0.6 * b; ec = 1j * eu
    for x in np.linspace(-a, a, n):
        for y in np.linspace(-b, b, n):
            w = w0 + x * ec + y * eu
            A = frame_A(w, wc, rho, eu)
            if not sigma * (A[1, 1] - A[0, 0]) > abs(sigma ** 2 * A[1, 0] - A[0, 1]):
                return False
    for x in np.linspace(-a, a, n):
        for s in (1, -1):
            v = field(w0 + x * ec + s * b * eu, wc, rho)
            if not s * (v * np.conj(eu)).real > 0:
                return False
    return True


if __name__ == '__main__':
    n = int(sys.argv[1])
    rng = np.random.default_rng(3)
    res = []
    while len(res) < n:
        w0 = np.sqrt(rng.uniform(0, 1)) * np.exp(1j * rng.uniform(0, np.pi / 3))
        wc, rho = param(w0, 1.0)
        if not in_Ch(wc, rho):
            continue
        al, be = jac(w0, wc, rho)
        eu = np.exp(0.5j * np.angle(be))
        e1 = endpoint(w0 + 1e-6 * eu, wc, rho); e2 = endpoint(w0 - 1e-6 * eu, wc, rho)
        bmax = 0.0
        for b in (0.2, 0.1, 0.05, 0.025, 0.0125):
            if all(box_ok(w0, eu, *param(w0, f), b) for f in (1.0, 0.99, 1.01) if in_Ch(*param(w0, f))):
                bmax = b; break
        res.append((abs(w0), np.degrees(np.angle(w0)), rho, abs(al - abs(be)), sorted([e1, e2]), bmax))
        print(f"|w0|={abs(w0):.3f} arg={np.degrees(np.angle(w0)):6.2f} rho={rho:.3f} ends={sorted([e1, e2])} box b={bmax}", flush=True)
    ok = sum(r[4] == ['1', 'w'] for r in res)
    print(f"endpoints {{1, omega}}: {ok}/{len(res)};  cone box found (b >= 0.0125): {sum(r[5] > 0 for r in res)}/{len(res)}")
