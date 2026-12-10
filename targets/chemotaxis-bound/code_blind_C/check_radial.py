"""Numerical checks with the symmetric finite-volume radial solver (radial.py):
 (a) R4: max over u of D_u(x,x) / (4/x^2 + 2 sqrt2/(x sqrt u)) for several gamma, x;
 (b) Lemma E: phi(1) = int_{r1}^1 M(z)/m(z) dz (exact quadrature) vs 1.5 log(g)/g;
 (c) R3: density of tau_a under P_{r0}, r0 in (a,1], on [1/4, inf) (killed solver);
 (d) R6: excess E(u) = D_u(a,a) - D^tr_u (kill at a'=(r1+a)/2) for large a, two ways
     (difference of kernels; first-passage convolution), and the ratio to e^{-c(H(0)-H(a))}(1+u^{-1/2})."""
import sys
import numpy as np
from scipy.integrate import quad
from radial import Radial, make_grid, H, logm, R1


def lemmaE(g):
    m = lambda r: np.exp(logm(np.array([r]), g)[0])
    # M(z) = int_z^inf m
    def M(z):
        v1 = quad(lambda y: m(y), z, 1, limit=200, epsabs=0, epsrel=1e-11)[0] if z < 1 else 0.0
        v2 = 1.0 / (g / 4 - 2) if z <= 1 else z ** (2 - g / 4) / (g / 4 - 2)
        return v1 + v2
    phi1 = quad(lambda z: M(z) / m(z), R1, 1, limit=200, epsabs=0, epsrel=1e-9, points=[R1 + 1 / g ** 0.5])[0]
    return phi1


def part_a():
    print("(a) R4 check: max_u D_u(x,x)/(4/x^2+2sqrt2/(x sqrt u))")
    for g in [20.0, 100.0, 1e4]:
        r = make_grid(0.02, 4.0, [(R1, 0.02 / g ** 0.5), (1.0, 0.005), (0.02, 0.002)], n_per=400)
        S = Radial(g, r)
        us = np.exp(np.linspace(np.log(1e-5), np.log(50), 120))
        out = []
        for x in [0.05, 0.3, R1, R1 + 1 / g ** 0.5, R1 + 3 / g ** 0.5, 0.85, 1.0, 1.5, 3.0]:
            i = S.idx(x)
            xx = S.r[i]
            rat = max(S.D(u, i, i) / (4 / xx ** 2 + 2 * 2 ** 0.5 / (xx * u ** 0.5)) for u in us)
            out.append(f"x={xx:.4f}:{rat:.3f}")
        print(f"  gamma={g:g} (N={len(S.r)}): " + "  ".join(out))


def part_b():
    print("(b) Lemma E: phi(1)*g/log(g) (bound 1.5)")
    for g in [100, 300, 1e3, 1e4, 1e5, 1e6]:
        p = lemmaE(float(g))
        print(f"  gamma={g:g}: phi(1)={p:.5g}  phi(1) g/log g = {p*g/np.log(g):.4f}")


def part_c():
    print("(c) R3: sup_{s>=1/4} density of tau_a under P_r0 (r0 in (a,1])")
    for g in [100.0, 200.0, 400.0]:
        a2 = R1 + 1 / g ** 0.5
        for a in [a2, R1 + 2 / g ** 0.5, 0.8, 0.95]:
            r = make_grid(0.02, 4.0, [(a, 0.002 / g ** 0.5 * 10), (1.0, 0.003)], n_per=400)
            S = Radial(g, r, kill_below=a)
            best = 0.0
            for r0 in [a + 0.5 / g, a + 2 / g ** 0.5, (a + 1) / 2, 1.0]:
                if r0 <= a or r0 > 1.0:
                    continue
                i = S.idx(r0)
                s = np.linspace(0.25, 1.0, 16)
                d = S.hit_density(i, s)
                best = max(best, float(np.max(d)))
            lam0 = S.lam[0]
            print(f"  gamma={g:g} a={a:.4f}: max density on [1/4,1] = {best:.3e}; principal killed eigenvalue = {lam0:.2f} (={lam0/g:.3f} gamma)")


def part_d():
    print("(d) R6: excess E(u)=D_u(a,a)-D^tr_u, a' = (r1+a)/2")
    for g in [100.0, 200.0]:
        H0 = g / 8 * (1 - np.log(2))
        for a in [1.5, 2.0, 4.0, 8.0, 16.0]:
            ap = (R1 + a) / 2
            rmax = 3 * a
            r = make_grid(0.03, rmax, [(R1, 0.05 / g ** 0.5), (1.0, 0.005), (ap, 0.003 * a), (a, 0.003 * a)], n_per=300)
            F = Radial(g, r)
            K = Radial(g, r, kill_below=ap)
            iF = F.idx(a)
            iK = K.idx(F.r[iF])
            assert abs(K.r[iK] - F.r[iF]) < 1e-12
            Ha = H(np.array([F.r[iF]]), g)[0]
            Hap = H(np.array([ap]), g)[0]
            us = a * a * np.exp(np.linspace(np.log(1e-3), np.log(2.0), 60))
            ex = np.array([F.D(u, iF, iF) - K.D(u, iK, iK) for u in us])
            j = int(np.argmax(ex))
            # first-passage convolution check at the maximizing u: E(u) = int_0^u f_{a->a'}(s) D_{u-s}(a',a) ds
            u = us[j]
            iap = F.idx(ap)
            ss = np.linspace(0, u, 801)[1:-1]
            fs = K.hit_density(iK, ss)
            Dv = np.array([F.D(u - s, iap, iF) for s in ss])
            conv = np.trapezoid(fs * Dv, ss)
            Dfull = F.D(u, iF, iF)
            for c in [0.05, 0.1, 0.16, 0.3]:
                pass
            rat = {c: np.max(ex / ((1 + us ** -0.5) * np.exp(-c * (H0 - Ha)))) for c in [0.04, 0.08, 0.16, 0.5]}
            ratc = {c: np.max(ex / ((1 + us ** -0.5) * np.exp(-c * (Hap - Ha)))) for c in [0.16, 0.5, 1.0]}
            print(f"  gamma={g:g} a={a:5.2f}: max_u E={ex[j]:.3e} at u/a^2={u/a/a:.3g} (conv check {conv:.3e}; D_u(a,a)={Dfull:.3e}); a^2*maxE={a*a*ex[j]:.3e}; "
                  f"H0-H(a)={H0-Ha:.2f}, H(a')-H(a)={Hap-Ha:.2f}")
            print("      ratio E/((1+u^-1/2)e^{-c(H0-Ha)}): " + ", ".join(f"c={c}:{v:.3e}" for c, v in rat.items()))
            print("      ratio E/((1+u^-1/2)e^{-c(H(a')-Ha)}): " + ", ".join(f"c={c}:{v:.3e}" for c, v in ratc.items()))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "abcd"
    for p in which:
        {"a": part_a, "b": part_b, "c": part_c, "d": part_d}[p]()
        sys.stdout.flush()
