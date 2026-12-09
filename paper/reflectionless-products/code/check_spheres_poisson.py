"""Concentric spheres mu = sum_j lam^{j kappa} sigma_{lam^j} in R^d, s = d-1+beta.  Evidence only.
Paper numbering (version 3): Theorems N and P, Section 9 (M_d = Mellin transform M, Sigma = Sigma_lam).

f(1, rho) = radial component, at a point of radius 1, of the field of sigma_rho (principal value if rho = 1):
  rho > 1:  f(1,rho) = -(beta*w/d) rho^(-1-beta) F2(rho^-2)
  rho < 1:  f(1,rho) =  w rho^(d-1) [F0(rho^2) + (beta/d) rho^2 F2(rho^2)]
  rho = 1:  f(1,1)   =  (w/2) F0(1)          (= (1/2) int |x-y|^{1-s} d sigma_1(y))
  w = |S^{d-1}|, F0 = 2F1((s-1)/2, beta/2; d/2; .), F2 = 2F1((s+1)/2, 1+beta/2; 1+d/2; .)
  (from the spherical average of |r e_1 - theta|^{1-s}, a Gegenbauer generating-function identity).
Sigma(lam, kappa) = sum_m lam^{m kappa} f(1, lam^m);  reflectionless (kappa_H < kappa < 1+beta) iff Sigma = 0.
M_d(z) = int_0^oo f(1,rho) rho^{z-1} drho
       = C0 Gamma((z+d-1)/2) Gamma((1+beta-z)/2) / [Gamma((1-z)/2) Gamma((z+d+1-beta)/2)],
       C0 = pi^{d/2} Gamma(1-beta/2)/Gamma((s+1)/2).
Checks:
 (1) hypergeometric f(1,rho) vs direct theta-quadrature; f(1,1) two ways; signs; even-part limit at rho = 1;
 (2) Mellin integral of f(1,.) vs M_d at several z (real and complex);
 (3) Re M_d(1+iw) > 0 on a grid (normalised by w^2/(1+w^(4-beta))); M_d(1+beta/2) < 0;
 (4) Sigma direct vs Poisson form (1/L) sum_n Re M_d(kappa + 2 pi i n/L);
 (5) kappa*(lam): unique root of the decreasing Sigma; kappa* > 1; behaviour as lam -> 1 and lam -> oo.
"""
import sys
import mpmath as mp

mp.mp.dps = 25


def omega(n):  # surface area of S^n
    return 2 * mp.pi ** (mp.mpf(n + 1) / 2) / mp.gamma(mp.mpf(n + 1) / 2)


def F0(x, d, s):
    return mp.hyp2f1((s - 1) / 2, (s - d + 1) / 2, mp.mpf(d) / 2, x)


def F2(x, d, s):
    return mp.hyp2f1((s + 1) / 2, 1 + (s - d + 1) / 2, 1 + mp.mpf(d) / 2, x)


def f1(rho, d, s):
    b = s - d + 1
    w = omega(d - 1)
    if rho == 1:
        return w / 2 * F0(1, d, s)
    if rho > 1:
        return -(b * w / d) * rho ** (-1 - b) * F2(rho ** -2, d, s)
    return w * rho ** (d - 1) * (F0(rho ** 2, d, s) + (b / d) * rho ** 2 * F2(rho ** 2, d, s))


def f1_quad(rho, d, s):
    """Direct theta-quadrature of the radial field (rho != 1); 1-cos written as 2 sin^2 to avoid cancellation."""
    g = lambda th: ((1 - rho) + 2 * rho * mp.sin(th / 2) ** 2) * mp.sin(th) ** (d - 2) / (
        (1 - rho) ** 2 + 4 * rho * mp.sin(th / 2) ** 2) ** ((s + 1) / 2)
    h = abs(1 - rho)
    pts = sorted(set([0] + [x for x in [h / 4, h, 4 * h, 0.5] if x < mp.pi] + [mp.pi]))
    return omega(d - 2) * rho ** (d - 1) * mp.quad(g, pts)


def f11_beta(d, s):
    """(1/2) int |x-y|^{1-s} d sigma_1(y), evaluated as a Beta integral."""
    return omega(d - 2) * 2 ** (d - 2 - s) * mp.beta((d - s) / 2, mp.mpf(d - 1) / 2)


def Md(z, d, s):
    b = s - d + 1
    C0 = mp.pi ** (mp.mpf(d) / 2) * mp.gamma(1 - b / 2) / mp.gamma((s + 1) / 2)
    return C0 * mp.gamma((z + d - 1) / 2) * mp.gamma((1 + b - z) / 2) * mp.rgamma((1 - z) / 2) * mp.rgamma((z + d + 1 - b) / 2)


def Md_quad(z, d, s):
    """int_R e^{zu} f(1,e^u) du = int_0^oo [g(u)+g(-u)] du; the even combination is continuous at 0, with a
    |u|^(1-beta) cusp there.  On [0,1e-6] we substitute u = v^(1/(1-beta)) and work at 40 digits, since forming
    1-e^(-2u) inside 2F1 loses digits for tiny u."""
    b = s - d + 1
    g = lambda u: mp.e ** (z * u) * f1(mp.e ** u, d, s)
    ge = lambda u: g(u) + g(-u)
    p = 1 / (1 - b)
    with mp.workdps(40):
        head = mp.quad(lambda v: ge(v ** p) * p * v ** (p - 1), [0, mp.mpf("1e-6") ** (1 - b)])
    return +head + mp.quad(ge, [mp.mpf("1e-6"), mp.mpf("1e-3"), mp.mpf("0.1"), 1, 5, 20, 80, 400])


def tail_integral(f, N, b):
    """int_N^oo f(x) dx for f smooth with f(x) = c x^(b-2) (1 + O(1/x)): int_{log N}^{log N+50} f(e^t) e^t dt
    plus the asymptotic remainder f(X) X/(1-b), X = N e^50 (relative error O(1/X))."""
    a = mp.log(N)
    T = a + 50
    X = mp.e ** T
    return mp.quad(lambda t: f(mp.e ** t) * mp.e ** t, [a, a + 2, a + 6, a + 20, T]) + f(X) * X / (1 - b)


def Sigma_direct(lam, kap, d, s, tol=mp.mpf("1e-28")):
    """sum_m lam^{m kappa} f(1,lam^m); the geometric leading parts of both tails are summed in closed form."""
    b = s - d + 1
    w = omega(d - 1)
    q = lam ** (kap - 1 - b)
    up = q / (1 - q)
    m = 1
    while True:
        t = q ** m * (F2(lam ** (-2 * m), d, s) - 1)
        up += t
        if abs(t) < tol * (1 + abs(up)) and m > 3:
            break
        m += 1
    p = lam ** (-(kap + d - 1))
    lo = p / (1 - p)
    n = 1
    while True:
        x = lam ** (-2 * n)
        t = p ** n * (F0(x, d, s) - 1 + (b / d) * x * F2(x, d, s))
        lo += t
        if abs(t) < tol * (1 + abs(lo)) and n > 3:
            break
        n += 1
    return f1(1, d, s) - (b * w / d) * up + w * lo


def Sigma_poisson(lam, kap, d, s, N=300):
    """Computed at 40 digits: at large |Im z|, Re M_d is a small fraction of |M_d| and 25 digits lose ~1e-9."""
    with mp.workdps(40):
        L = mp.log(lam)
        w = 2 * mp.pi / L
        f = lambda x: mp.re(Md(kap + 1j * w * x, d, s))
        part = mp.fsum(f(n) for n in range(1, N))
        tail = tail_integral(f, N, s - d + 1) + f(N) / 2 - mp.diff(f, N) / 12 + mp.diff(f, N, 3) / 720
        res = (Md(kap, d, s) + 2 * (part + tail)) / L
    return +res


def bisect_root(F, a, c, it=80):
    fa = F(a)
    for _ in range(it):
        m = (a + c) / 2
        fm = F(m)
        if fm == 0:
            return m
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            c = m
    return (a + c) / 2


def log(msg, fh):
    print(msg)
    sys.stdout.flush()
    fh.write(msg + "\n")
    fh.flush()


if __name__ == "__main__":
    fh = open(__file__.replace(".py", "_output.txt"), "w")
    for d in [2, 3, 4]:
        for b in [mp.mpf("0.3"), mp.mpf("0.7")]:
            s = d - 1 + b
            kH = (b + 1 - d) / 2
            log(f"=== d={d} beta={b} s={s} kappa_H={kH}", fh)
            log(f" (1) f(1,1): hypergeometric={mp.nstr(f1(1,d,s),15)}  Beta-integral={mp.nstr(f11_beta(d,s),15)}", fh)
            for r in ["0.01", "0.3", "0.9", "0.999", "1.001", "1.1", "3", "100"]:
                r = mp.mpf(r)
                a, c = f1(r, d, s), f1_quad(r, d, s)
                log(f"     rho={mp.nstr(r,5)}: f hyp={mp.nstr(a,12)} quad={mp.nstr(c,12)} rel.diff={mp.nstr(abs(a-c)/abs(a),3)}", fh)
            for u in [mp.mpf("1e-2"), mp.mpf("1e-4"), mp.mpf("1e-6"), mp.mpf("1e-9")]:
                ge = (mp.e ** u * f1(mp.e ** u, d, s) + mp.e ** (-u) * f1(mp.e ** (-u), d, s)) / 2
                log(f"     even part g_e(u), kappa=1, u={mp.nstr(u,2)}: {mp.nstr(ge,14)}   f(1,1)={mp.nstr(f1(1,d,s),14)}", fh)
            for z in [mp.mpf(1) - d / mp.mpf(2) + mp.mpf("0.25"), mp.mpf("0.5"), mp.mpf(1), 1 + b / 2, mp.mpf("0.4") + 0.8j, 1 + 3j]:
                if mp.re(z) <= 1 - d or mp.re(z) >= 1 + b:
                    continue
                q = Md_quad(z, d, s)
                log(f" (2) z={mp.nstr(z,5)}: Mellin quad={mp.nstr(q,14)}  M_d={mp.nstr(Md(z,d,s),14)}  diff={mp.nstr(abs(q-Md(z,d,s)),3)}", fh)
            mn = min(mp.re(Md(1 + 1j * mp.mpf(w) / 10, d, s)) * (1 + (mp.mpf(w) / 10) ** (4 - b)) / (mp.mpf(w) / 10) ** 2
                     for w in range(1, 3001))
            log(f" (3) min_(w in [0.1,300]) Re M_d(1+iw)*(1+w^(4-beta))/w^2 = {mp.nstr(mn,6)};  M_d(1)={mp.nstr(Md(1,d,s),5)};"
                f"  M_d(1+b/2)={mp.nstr(Md(1+b/2,d,s),8)}", fh)
            for lam in [mp.mpf("1.5"), mp.mpf(2), mp.mpf(5)]:
                for kap in [kH + mp.mpf("0.1"), mp.mpf(1), 1 + b / 2, 1 + 0.9 * b]:
                    sd = Sigma_direct(lam, kap, d, s)
                    sp = Sigma_poisson(lam, kap, d, s)
                    log(f" (4) lam={lam} kappa={mp.nstr(kap,5)}: Sigma direct={mp.nstr(sd,15)} Poisson={mp.nstr(sp,15)} diff={mp.nstr(abs(sd-sp),3)}", fh)
            for lam in [mp.mpf("1.05"), mp.mpf("1.2"), mp.mpf("1.5"), mp.mpf(2), mp.mpf(5), mp.mpf(30), mp.mpf(1000), mp.mpf(10) ** 6]:
                grid = [kH + (1 + b - kH) * mp.mpf(i) / 200 for i in range(1, 200)]
                vals = [Sigma_direct(lam, k, d, s) for k in grid]
                changes = sum(1 for i in range(len(vals) - 1) if vals[i] * vals[i + 1] <= 0)
                mono = all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
                ks = bisect_root(lambda k: Sigma_direct(lam, k, d, s), mp.mpf(1), 1 + b - mp.mpf("1e-15"), it=60)
                log(f" (5) lam={mp.nstr(lam,6)}: kappa*={mp.nstr(ks,14)}  kappa*-1={mp.nstr(ks-1,6)}  1+beta-kappa*={mp.nstr(1+b-ks,6)}"
                    f"  Sigma(1)={mp.nstr(Sigma_direct(lam,1,d,s),8)}  sign changes on 199-pt grid of (kH,1+b): {changes}; strictly decreasing: {mono}", fh)
    fh.close()
