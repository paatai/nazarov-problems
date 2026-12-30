# Curated by Paata Ivanisvili
"""Certified (ball arithmetic) inequalities for the pairs (a,b) with 0 <= a < 1 < M(a,b) (section on the left part of the line).
 K(a) = 1/(1+a^2).
 (G0) K(a) <= c_* Phi(a) on [0,1].
 (G1) p_min (1+bh) phi(m)/d^{3/2} > 2a/(1+a^2)^2  for 1 <= b <= 3.5, 1/b <= a <= 1   (h=(b-a)/2, d=1+h^2, m=M(a,b)),
      p_min = c_* exp(-0.169 (sqrt3-1)^4)  (lower bound for -B'/phi on (1,sqrt3), from (Z5) for i=0).
 (G2) a^2/(1+a^2) > 2 p_c (Phi(1)-Phi(m)) + c_* Phi(b)  for 3.5 <= b <= 20, 1/b <= a <= 1,
      p_c = (1/2 - B(a_1))/(Phi(1)-Phi(a_1)) with B(a_1) = c_*(Phi(a_1)-V_1);  m <= a_1 there.
 For b >= 20 the inequality (G2) is proved by hand in the text (p_c phi(1) < 0.76 is checked here).
"""
import time
import zonelib as zl
from zonelib import *
import cert_chain

def ph(x):
    return (-(x * x) / 2).exp()

def main():
    t0 = time.time()
    d = cert_chain.run(verbose=False)
    zl.init(100)
    c = +d['c']; T0 = zl.S3 - 1; T1 = +d['T'][1]; a1 = zl.S3 - T1
    V1 = +d['V'][1] * zl.PH3 * T1 ** 5
    pmin = c * (-arb("0.169") * T0 ** 4).exp()
    B1 = c * (Phi(a1) - V1)
    pc = (arb("0.5") - B1) / (Phi(arb(1)) - Phi(a1))
    print("chain ok:", d['ok'], " c_* =", c.str(20), " B(a_1) =", B1.str(15), " p_min =", pmin.str(8), " p_c =", pc.str(10))
    ok = d['ok']
    # (G0)
    g0 = all(bool(1 / (1 + x * x) < c * Phi(x)) for x in [hull(arb(k) / 200, arb(k + 1) / 200) for k in range(200)])
    print("(G0)", g0); ok = ok and g0
    # (G1): boxes in (b, s) with a = 1/b + s (1-1/b)
    def adaptive(test, box, maxdepth=40):
        st = [(box, 0)]; n = 0
        while st:
            (u, v), dep = st.pop(); n += 1
            r = test(hull(*u), hull(*v))
            if r: continue
            if dep > maxdepth: return False, n, (u, v)
            wu = float(u[1] - u[0]) / float(box[0][1] - box[0][0]); wv = float(v[1] - v[0]) / float(box[1][1] - box[1][0])
            if wu >= wv:
                m = (u[0] + u[1]) / 2; st += [(((u[0], m), v), dep + 1), (((m, u[1]), v), dep + 1)]
            else:
                m = (v[0] + v[1]) / 2; st += [((u, (v[0], m)), dep + 1), ((u, (m, v[1])), dep + 1)]
        return True, n, None
    def geom(b, s):
        a = 1 / b + s * (1 - 1 / b)
        a = hull(max(a.lower(), arb(0)), min(a.upper(), arb(1).upper()))
        h = (b - a) / 2; dd = 1 + h * h
        m2 = 1 + s * (b - 1) / dd             # m^2 - 1 = (ab-1)/d and ab - 1 = s(b-1)
        return a, h, dd, m2.sqrt(), s * (b - 1) / dd
    def t1(b, s):
        a, h, dd, m, e = geom(b, s)
        return bool(pmin * (1 + b * h) * ph(m) / (dd * dd.sqrt()) - 2 * a / ((1 + a * a) * (1 + a * a)) > 0)
    r1 = adaptive(t1, ((arb(1), arb("3.5")), (arb(0), arb(1))))
    print("(G1)", r1[0], "boxes", r1[1]); ok = ok and r1[0]
    P1 = Phi(arb(1)); f1 = ph(arb(1))
    mmax = (1 + arb("3.5")) / (4 + arb("2.5") ** 2).sqrt()
    print("m <= M(1,3.5) =", mmax.str(8), "< a_1:", mmax < a1); ok = ok and bool(mmax < a1)
    def t2(b, s):
        a, h, dd, m, e = geom(b, s)
        # U >= (Phi(1)-Phi(m))/a^2 ; e/a^2 = (m^2-1)/a^2
        U1 = f1 * e / (1 + m)
        U2 = P1 - Phi(m)
        U = arb(min(U1.upper(), U2.upper()))
        return bool(1 / (1 + a * a) - (2 * pc * U + c * Phi(b)) / (a * a) > 0)
    r2 = adaptive(t2, ((arb("3.5"), arb(20)), (arb(0), arb(1))))
    print("(G2)", r2[0], "boxes", r2[1], "" if r2[0] else [x.str(6) for y in r2[2] for x in y]); ok = ok and r2[0]
    print("p_c phi(1) =", (pc * f1).str(6), "< 0.76:", pc * f1 < arb("0.76")); ok = ok and bool(pc * f1 < arb("0.76"))
    print("LEFT PART CERTIFIED:", ok, " (%.0f s)" % (time.time() - t0))
    return ok

if __name__ == "__main__":
    main()
