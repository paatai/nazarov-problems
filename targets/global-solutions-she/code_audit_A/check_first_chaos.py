# Curated by Paata Ivanisvili
"""Order beta^2 checks (first Wiener chaos) of Proposition 5 and Theorem 1 of N214; d = 3, covariance R(x) = exp(-|x|^2/2)
(not compactly supported, but every integral is explicit; numerical evidence only).

A first-chaos kernel is g(r,w) = int rho_r(z) phi(z-w) dz with a (signed) density rho_r; so
   <g,g'> = int dr E R(N - N'),  E R(N(m1,s1) - N(m2,s2)) = (1+s1+s2)^{-3/2} exp(-|m1-m2|^2/(2(1+s1+s2))).
Bridge (0,0)->(z,T): mean rz/T, variance r(T-r)/T.  Forward, drift b: mean rb, variance r.  Backward, drift b, ending at
(z,T): mean z-(T-r)b, variance T-r.

(1) Proposition 5: E(T,v) = || f_1 - g_1^{(b)} - h_1^{(b)} ||^2 with z = vT, horizon 0 for the backward and infinity for the forward
    function.  It should be O(T^{-2 theta_0}) = O(T^{-2/5}) for v = b (true order T^{-1/2}) and O(|v-b|^{2/3}) otherwise (true order |v-b|).
(2) Theorem 1 at first order in beta: D(T) = || (U^y - U^0) - (G^y - G^0) ||^2, U^z = int f_1^{x,0;z,T} q^z(dx), G^z = h_1^{(b)} ending at (z,T),
    for data f = exp(-b.x-|x|^2/(2L)) (velocity 0 for L fixed!), exp(-b.x) (velocity b: D = 0 exactly) and a mixture; D -> 0 only if b is the
    velocity of f.
"""
import numpy as np


def K(m1, s1, m2, s2):
    v = 1 + s1 + s2
    return v ** -1.5 * np.exp(-np.sum((m1 - m2) ** 2, axis=0) / (2 * v))


def quad(terms, r, w):
    """terms: list of (coef(r), mean(r) [3,n], var(r)); returns int dr sum c_i c_j K_ij."""
    tot = 0.0
    for c1, m1, s1 in terms:
        for c2, m2, s2 in terms:
            tot += np.sum(w * c1 * c2 * K(m1, s1, m2, s2))
    return tot


def grid(T, n=40000):
    """geometric refinement at 0 and T: nodes and weights for int_0^T dr."""
    e = np.concatenate([[0], np.geomspace(1e-7, T / 2, n)])
    e = np.concatenate([e, T - e[::-1][1:]])
    r = 0.5 * (e[1:] + e[:-1])
    return r, np.diff(e)


def prop5(T, v, b):
    z = v * T
    r, w = grid(T)
    one = np.ones_like(r)
    f = (one, np.outer(z, r / T), r * (T - r) / T)
    g = (-one, np.outer(b, r), r)
    h = (-one, z[:, None] - np.outer(b, T - r), T - r)
    a = quad([f, g, h], r, w)
    # forward function on (T, infinity): int_T^infty (1+2r)^{-3/2} dr
    return a + (1 + 2 * T) ** -0.5


def thm1(T, y, b, comps):
    """data f = sum_k exp(-c_k.x - |x|^2/(2 L_k)) (L_k = inf allowed); difference of first chaoses, squared norm."""
    r, w = grid(T)
    one = np.ones_like(r)
    terms = []
    for sgn, z in ((1.0, y), (-1.0, np.zeros(3))):
        lw, par = [], []
        for c, L in comps:
            s = T if np.isinf(L) else L * T / (L + T)      # variance of q^z in this component
            m = s * (z / T - c)                              # its mean
            lw.append(1.5 * np.log(s / T) + np.dot(m, m) / (2 * s) - np.dot(z, z) / (2 * T))
            par.append((m, s))
        lw = np.array(lw)
        p = np.exp(lw - lw.max())
        p /= p.sum()
        for pk, (m, s) in zip(p, par):
            mean = np.outer(m, 1 - r / T) + np.outer(z, r / T)
            var = r * (T - r) / T + (1 - r / T) ** 2 * s
            terms.append((sgn * pk * one, mean, var))
        terms.append((-sgn * one, z[:, None] - np.outer(b, T - r), T - r))
    return quad(terms, r, w)


def main():
    b = np.array([0.7, -0.2, 0.1])
    e = np.array([1.0, 2.0, -2.0]) / 3
    print("(1) first-chaos error of Proposition 5; columns T = 1e2, 1e3, 1e4, 1e5")
    Ts = [1e2, 1e3, 1e4, 1e5]
    print("  v=b        : E*T^(1/2)      ", " ".join("%.4f" % (prop5(T, b, b) * T ** .5) for T in Ts))
    print("  v=b, b=(9,0,0): the same    ", " ".join("%.4f" % (prop5(T, np.array([9., 0, 0]), np.array([9., 0, 0])) * T ** .5) for T in Ts))
    for a in (0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0):
        print("  |v-b|=%-5g: E             " % a, " ".join("%.4f" % prop5(T, b + a * e, b) for T in Ts),
              "  E/min(1,|v-b|)^(2/3) at T=1e5: %.3f" % (prop5(1e5, b + a * e, b) / min(1, a) ** (2 / 3)))
    print("(2) first-chaos form of Theorem 1, y = (1,1,0); columns as above")
    y = np.array([1.0, 1.0, 0])
    inf = np.inf
    zero = np.zeros(3)
    show = lambda name, bb, comps: print("  %-58s" % name, " ".join("%.2e" % abs(thm1(T, y, bb, comps)) for T in Ts))
    show("f=exp(-b.x), G^(b)", b, [(b, inf)])
    show("f=exp(-|x|^2/2) (velocity 0), G^(0)", zero, [(zero, 1.0)])
    show("f=exp(-b.x-|x|^2/20) (velocity 0), G^(0)", zero, [(b, 10.0)])
    show("the same data, G^(b): wrong velocity", b, [(b, 10.0)])
    c = 0.5 * b
    show("f=exp(-b.x)+exp(-b.x/2) (velocity b), G^(b)", b, [(b, inf), (c, inf)])
    show("the same data, G^(b/2): wrong velocity", c, [(b, inf), (c, inf)])
    bb = -b
    show("f=exp(-b.x)+exp(b.x) (no velocity), G^(b)", b, [(b, inf), (bb, inf)])


if __name__ == "__main__":
    main()
