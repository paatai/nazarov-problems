"""Hostile audit P: numerical tests of Lemma P.7 and Proposition P.4 (evidence only).

Kernel k(z) = sign(z)|z|^{-beta}, sigma = beta/2, interval (c,d) = (-1,1).
G(t) = int k(t-y) u(y) dy.

Test 1 (P.7 identity c_0 = -R_0): u_d(y) = (1+y)^sigma (1-y)^(sigma-1) (Martin kernel with pole at d=1).
  R_0 = int (y+1)^{-beta} u_d = pi/sin(pi sigma) < infinity, L_0 = infinity.  P.7's first half predicts G = -R_0 a.e.
Test 2 (mirror c_0 = +L_0): u_c(y) = (1+y)^(sigma-1) (1-y)^sigma; predicts G = +pi/sin(pi sigma).
Test 3: u = (1-y^2)^(sigma-1) (constant field 0, R_0 = L_0 = infinity: P.7 not applicable, consistent).
Test 4 (P.4 at a soft edge): f(y) = (1-y^2)^(beta/2); k*f(t) = lam*t on (-1,1) (equilibrium for U = lam t^2/2,
  so F(t) = -U'(t) = -lam t, F(-1) = lam); P.4 predicts Pi(-1) = int (y+1)^{-beta} f <= F(-1) = lam, with equality
  expected at a soft edge (P' continuous at alpha).
Test 5: a generic density (not sigma-harmonic) has a non-constant field (control).
"""
import sys
import mpmath as mp

mp.mp.dps = 20


def G(u, t, beta):
    left = mp.quad(lambda y: (t - y) ** (-beta) * u(y), [-1, t])
    right = mp.quad(lambda y: (y - t) ** (-beta) * u(y), [t, 1])
    return left - right


def main():
    beta = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf("0.5")
    s = beta / 2
    ts = [mp.mpf(v) for v in ("-0.95", "-0.6", "-0.2", "0.3", "0.7", "0.95")]
    pred = mp.pi / mp.sin(mp.pi * s)
    print(f"beta = {beta}, sigma = {s}, pi/sin(pi sigma) = {mp.nstr(pred, 12)}")

    ud = lambda y: (1 + y) ** s * (1 - y) ** (s - 1)
    R0 = mp.quad(lambda y: (y + 1) ** (-beta) * ud(y), [-1, 1])
    print(f"Test 1  R_0 = {mp.nstr(R0, 12)}")
    print("        G(t) = " + ", ".join(mp.nstr(G(ud, t, beta), 10) for t in ts) + "   (predicted -R_0)")

    uc = lambda y: (1 + y) ** (s - 1) * (1 - y) ** s
    L0 = mp.quad(lambda y: (1 - y) ** (-beta) * uc(y), [-1, 1])
    print(f"Test 2  L_0 = {mp.nstr(L0, 12)}")
    print("        G(t) = " + ", ".join(mp.nstr(G(uc, t, beta), 10) for t in ts) + "   (predicted +L_0)")

    um = lambda y: (1 - y * y) ** (s - 1)
    print("Test 3  G(t) = " + ", ".join(mp.nstr(G(um, t, beta), 8) for t in ts) + "   (predicted 0)")

    f = lambda y: (1 - y * y) ** (beta / 2)
    lams = [G(f, t, beta) / t for t in ts]
    lam = lams[2]
    Pi = mp.quad(lambda y: (y + 1) ** (-beta) * f(y), [-1, 1])
    print("Test 4  (k*f)(t)/t = " + ", ".join(mp.nstr(v, 10) for v in lams))
    print(f"        Pi(-1) = {mp.nstr(Pi, 12)}  vs  F(-1) = lam = {mp.nstr(lam, 12)}  (P.4: Pi <= F; soft edge: equal)")
    for tt in ("-1.001", "-1.01", "-1.1"):
        tt = mp.mpf(tt)
        Pit = mp.quad(lambda y: (y - tt) ** (-beta) * f(y), [-1, 1])
        print(f"        t = {tt}: Pi(t) = {mp.nstr(Pit, 10)}, F(t) = -lam t = {mp.nstr(-lam * tt, 10)}, F-Pi = {mp.nstr(-lam * tt - Pit, 6)}")

    ug = lambda y: 1 + 0 * y
    print("Test 5  G(t) for u=1: " + ", ".join(mp.nstr(G(ug, t, beta), 8) for t in ts) + "   (control: not constant)")


if __name__ == "__main__":
    main()
