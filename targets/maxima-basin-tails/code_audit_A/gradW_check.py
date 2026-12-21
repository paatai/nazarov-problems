#!/usr/bin/env python3
"""Hostile audit A: finite-difference check (mpmath, 50 digits) of Lemma 5.2:
 (a) grad W_f(v) = conj(z f'/f) - |z|^2 for W_f(v) = N U_f(phi(v)), phi(v) = R e^{v/N}, U_f = log|f| - |z|^2/2,
     where grad = d/dx + i d/dy;
 (d) grad W_f - grad W_g = conj(E), E = (z h' - h Pi)/f, Pi = N e^v/(e^v - 1), g = z^N - R^N, h = f - g,
     hence W_{f,y} = W_{g,y} - Im E (the sign used in Lemma 5.5);
 (c) W_{g,x} = -N t (cos y - t)/|e^v-1|^2 - |z|^2,  W_{g,y} = N t sin y/|e^v-1|^2;
 also the real-gradient identity <grad U(z), z> = Re(z f'/f) - |z|^2 used in Lemma 5.4.
Random test functions h (polynomials with random complex coefficients), several N, R, v.
"""
import random

import mpmath as mp

mp.mp.dps = 50
random.seed(7)


def run_case(N, R, coeffs, v):
    def h(z):
        return sum(c * z**j for j, c in enumerate(coeffs))

    def hp(z):
        return sum(j * c * z ** (j - 1) for j, c in enumerate(coeffs) if j > 0)

    def g(z):
        return z**N - R**N

    def gp(z):
        return N * z ** (N - 1)

    f = lambda z: g(z) + h(z)
    fp = lambda z: gp(z) + hp(z)
    phi = lambda w: R * mp.e ** (w / N)

    def W(F, w):
        z = phi(w)
        return N * (mp.log(abs(F(z))) - abs(z) ** 2 / 2)

    d = mp.mpf("1e-20")
    num = lambda F: ((W(F, v + d) - W(F, v - d)) / (2 * d)) + 1j * ((W(F, v + 1j * d) - W(F, v - 1j * d)) / (2 * d))
    z = phi(v)
    formula_f = mp.conj(z * fp(z) / f(z)) - abs(z) ** 2
    formula_g = mp.conj(z * gp(z) / g(z)) - abs(z) ** 2
    ev = mp.e ** v
    Pi = N * ev / (ev - 1)
    E = (z * hp(z) - h(z) * Pi) / f(z)
    t, y = mp.e ** mp.re(v), mp.im(v)
    Wgx = -N * t * (mp.cos(y) - t) / abs(ev - 1) ** 2 - abs(z) ** 2
    Wgy = N * t * mp.sin(y) / abs(ev - 1) ** 2
    # <grad U, z> with grad U = conj(f'/f) - z, as a real gradient: compare with directional derivative d/ds U(z(1+s))
    U = lambda zz: mp.log(abs(f(zz))) - abs(zz) ** 2 / 2
    dirder = (U(z * (1 + d)) - U(z * (1 - d))) / (2 * d)
    return (abs(num(lambda zz: f(zz)) - formula_f), abs(num(lambda zz: g(zz)) - formula_g),
            abs((formula_f - formula_g) - mp.conj(E)), abs(mp.re(formula_g) - Wgx) + abs(mp.im(formula_g) - Wgy),
            abs(mp.im(formula_f) - (Wgy - mp.im(E))), abs(dirder - (mp.re(z * fp(z) / f(z)) - abs(z) ** 2)))


if __name__ == "__main__":
    worst = [0] * 6
    n = 0
    for N in (5, 7, 12, 30):
        for R in (mp.mpf("0.5"), mp.mpf("1.3"), mp.mpf("2.4")):
            for _ in range(6):
                deg = random.randint(0, 2 * N)
                scale = R**N * mp.mpf(random.choice(["1e-3", "1e-1", "0.5"]))
                coeffs = [scale * mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) / R**j / (deg + 1) for j in range(deg + 1)]
                v = mp.mpc(random.uniform(-3 * N ** 0.5, 1.0), random.uniform(-0.9, 0.9))
                res = run_case(N, R, coeffs, v)
                worst = [max(a, float(b)) for a, b in zip(worst, res)]
                n += 1
    names = ["(a) |FD grad W_f - formula|", "(a) |FD grad W_g - formula|", "(d) |grad W_f - grad W_g - conj E|",
             "(c) |W_g components - formula|", "(d) |W_fy - (W_gy - Im E)|", "5.4 |<grad U,z> - (Re(zf'/f)-|z|^2)|"]
    print("%d random cases (N in {5,7,12,30}, R in {0.5,1.3,2.4}, random h, random v); worst absolute errors:" % n)
    for nm, w in zip(names, worst):
        print("  %-42s %.3e   %s" % (nm, w, "OK" if w < 1e-12 else "CHECK"))
