"""Independent check of the constants of Theorem 4.5 / 2.6 (constructor_A).

c_m(s)  := -(radial field at |x'|=1) of the homogeneous density |y'|^{s-m} on R^m, computed shell by shell
           (sphere of radius t in R^m, uniform, total mass sigma_{m-1}), i.e.
           c_m(s) = int_0^inf t^{s-1} k(1,t) dt,  k(1,t) = -int_{S^{m-1}} (t w_1 - 1)|t w - e_1|^{-s-1} dsigma(w).
           (Direct quadrature of the shell sum; NOT via the Riesz composition formula / analytic continuation.)
c'_m(s) := int_{R^m} (|y'|^2+1)^{-(s+1)/2} |y'|^{s-m} dy'  (normal field at height 1).
Compare c'/c with rho_m(s) = Gamma((m-s)/2)Gamma((m+1)/2)/(Gamma(m/2)Gamma((m+1-s)/2)).
Singularities at t = 1 (|1-t|^{m-1-s}) and t = 0 (t^{s-1}) are removed by power substitutions.
Single-threaded, mpmath.
"""
import mpmath as mp

mp.mp.dps = 20


def sigma(m):  # |S^{m-1}|
    return 2 * mp.pi ** (mp.mpf(m) / 2) / mp.gamma(mp.mpf(m) / 2)


def rho_closed(m, s):
    return mp.gamma((m - s) / 2) * mp.gamma((m + 1) / mp.mpf(2)) / (mp.gamma(mp.mpf(m) / 2) * mp.gamma((m + 1 - s) / 2))


def c_closed(m, s):
    return mp.pi ** ((m + 1) / mp.mpf(2)) * mp.gamma((m - s + 1) / 2) * mp.gamma(s / 2) / (
        mp.gamma((s + 1) / 2) * mp.gamma((m - s) / 2) * mp.gamma((m + 1) / mp.mpf(2)))


def radial_field_shell(m, s, t, dl=None):
    """e_1-component at e_1 of the uniform measure of total mass sigma_{m-1} on {|y|=t} in R^m (t != 1).
    dl = t - 1 passed exactly when t is close to 1 (avoids cancellation)."""
    if dl is None:
        dl = t - 1
    if m == 1:
        return mp.sign(dl) * abs(dl) ** (-s) - (2 + dl) ** (-s)
    if m == 2:
        # phi = 2 psi; t^2+1-2t cos(phi) = (1-t)^2 + 4 t sin^2 psi ; t cos(phi) - 1 = (t-1) - 2 t sin^2 psi
        f = lambda ps: (dl - 2 * t * mp.sin(ps) ** 2) * (dl ** 2 + 4 * t * mp.sin(ps) ** 2) ** (-(s + 1) / 2)
        pts = [mp.mpf(0)]
        x = abs(dl) / (2 * mp.sqrt(t))
        while x < mp.pi / 4:
            pts.append(x)
            x *= 8
        pts += [mp.pi / 4, mp.pi / 2]
        return 4 * mp.quad(f, pts)          # int_0^{2pi} dphi = 4 * int_0^{pi/2} dpsi
    if m == 3 and (t < mp.mpf(1) / 4 or t > 4):
        # direct quadrature (the closed form below cancels catastrophically for small/large t)
        return 2 * mp.pi * mp.quad(lambda u: (t * u - 1) * (t * t + 1 - 2 * t * u) ** (-(s + 1) / 2), [-1, 0, 1])
    if m == 3:
        q = (s + 1) / 2
        lo, hi = dl ** 2, (2 + dl) ** 2
        I1 = (hi ** (1 - q) - lo ** (1 - q)) / (1 - q)
        I2 = (hi ** (2 - q) - lo ** (2 - q)) / (2 - q)
        return 2 * mp.pi * (dl * (2 + dl) * I1 - I2) / (4 * t)
    raise ValueError


def c_numeric(m, s):
    s = mp.mpf(s)
    p = max(mp.mpf(2), 1 / (m - s))          # removes |1-t|^{m-1-s}
    q0 = max(mp.mpf(1), 1 / s)               # removes t^{s-1} at 0
    half = mp.mpf(1) / 2
    # [0,1/2]: t = half v^{q0},  t^{s-1} dt = half^s q0 v^{q0 s - 1} dv
    I0 = mp.quad(lambda v: -radial_field_shell(m, s, half * v ** q0) * half ** s * q0 * v ** (q0 * s - 1), [0, 1])
    # [1/2,1]: t = 1 - half v^p ;  [1,3/2]: t = 1 + half v^p
    def side(sg):
        def fn(v):
            dl = sg * half * v ** p
            t = 1 + dl
            return -t ** (s - 1) * radial_field_shell(m, s, t, dl) * half * p * v ** (p - 1)
        return mp.quad(fn, [0, 1])
    I1, I2 = side(-1), side(+1)
    I3 = mp.quad(lambda t: -t ** (s - 1) * radial_field_shell(m, s, t), [mp.mpf(3) / 2, 3, 10, 100, mp.inf])
    return I0 + I1 + I2 + I3


def cprime_numeric(m, s):
    s = mp.mpf(s)
    q0 = max(mp.mpf(1), 1 / s)
    h = lambda t: t ** (s - 1) * (t * t + 1) ** (-(s + 1) / 2)
    I0 = mp.quad(lambda v: (v ** q0 * v ** q0 + 1) ** (-(s + 1) / 2) * q0 * v ** (q0 * s - 1), [0, 1])
    return sigma(m) * (I0 + mp.quad(h, [1, 10, mp.inf]))


import sys
if __name__ == "__main__":
    cases = [(1, 0.25), (1, 0.5), (1, 0.75), (1, 0.9), (2, 1.0), (2, 1.25), (2, 1.5), (2, 1.75), (2, 1.9),
             (3, 1.5), (3, 2.0), (3, 2.5), (3, 2.9)]
    if len(sys.argv) > 1:
        cases = [c for c in cases if c[0] == int(sys.argv[1])]
    for m, s in cases:
        s = mp.mpf(s)
        cn, cpn = c_numeric(m, s), cprime_numeric(m, s)
        print(f"m={m} s={float(s):.2f}  c_num={mp.nstr(cn, 12)}  c_closed={mp.nstr(c_closed(m, s), 12)}  "
              f"c'={mp.nstr(cpn, 12)}  c'/c={mp.nstr(cpn / cn, 12)}  rho_closed={mp.nstr(rho_closed(m, s), 12)}  "
              f"(1+rho^2)^1/2={mp.nstr(mp.sqrt(1 + rho_closed(m, s) ** 2), 6)}", flush=True)
