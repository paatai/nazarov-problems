"""Rigorous bounds for the constants of Lemma 5.1, used in Theorem 5.3 (radius 0.26), Theorem 7.1 and Corollary 7.2
(repulsion from a cluster) and in the remark after Theorem 7.1.

For s > 0 put v = 4 s^2 / 3, m1 = sqrt(v) and
    tau_s(t) = min{ 1, v / t^2, exp(-(t - m1)_+^2 / (48 s^2)) }        (t > 0),
    beta(s)  = 1 - v/2 - int_0^oo (e^t - 1 - t) tau_s(t) dt,
    B2(s)    = 1 + int_0^oo e^t tau_s(t) dt.
(The Gaussian factor is the Meckes-Meckes bound P(|T| >= E|T| + t) <= exp(-n t^2 / (12 L^2)) with L = 2 sqrt(n) s.)

Upper bounds for the integrals are obtained with interval arithmetic (mpmath.iv, outward rounding) as follows.
For any q in (0, oo) and t* >= q we have tau_s <= 1, tau_s <= v/t^2 and tau_s <= g(t) := exp(-(t - m1)_+^2/(48 s^2)),
so, with f(t) = e^t - 1 - t or f(t) = e^t,
    int_0^oo f tau_s <= int_0^q f + v int_q^t* f(t)/t^2 dt + int_t*^T f g + int_T^oo e^t g.
  * int_0^q f: closed form.
  * int_q^t* (e^t-1-t)/t^2 dt = sum_{k>=2} (t*^(k-1) - q^(k-1)) / ((k-1) k!): series with an explicit tail bound;
    int_q^t* e^t/t^2 dt = (same series) + (1/q - 1/t*) + log(t*/q).
  * int_t*^T f g: upper Riemann sum on a dyadic grid (f increasing; g decreasing for t >= m1, and t* >= m1).
  * int_T^oo e^t g <= int_T^oo e^-t dt = e^-T, valid when (t - m1)^2 >= 96 s^2 t for all t >= T (checked).
The split points q (close to m1) and t* (close to the crossing of v/t^2 and g) are exact dyadic numbers; their
choice affects only the sharpness of the bound, not its validity.
"""
from mpmath import iv, mp, mpf, sqrt, exp, log, findroot

iv.dps = 30
mp.dps = 30


def dyadic(x, bits=20):
    """Exact dyadic rational close to the float x."""
    return mpf(int(round(float(x) * 2 ** bits))) / 2 ** bits


def series_int(q, ts, terms=80):
    """Interval enclosure of int_q^ts (e^t - 1 - t)/t^2 dt for 0 < q <= ts <= 10."""
    q, ts = iv.mpf(q), iv.mpf(ts)
    total = iv.mpf(0)
    fact = iv.mpf(1)  # k!
    for k in range(1, terms + 1):
        fact = fact * k
        if k >= 2:
            total += (ts ** (k - 1) - q ** (k - 1)) / ((k - 1) * fact)
    # tail: sum_{k>terms} ts^(k-1)/((k-1) k!) <= ts^terms/(terms+1)! / (1 - ts/(terms+2))
    tail = ts ** terms / (fact * (terms + 1)) / (1 - ts / (terms + 2))
    return total + iv.mpf([0, tail.b])


def bounds(s_str, h_bits=14, T=40):
    s = iv.mpf(s_str)
    v = 4 * s ** 2 / 3
    m1 = iv.sqrt(v)
    sig = 48 * s ** 2
    # float helpers to place the split points
    sf = mpf(s_str)
    vf = 4 * sf ** 2 / 3
    m1f = sqrt(vf)
    gf = lambda t: exp(-(t - m1f) ** 2 / (48 * sf ** 2))
    tc = findroot(lambda t: log(vf) - 2 * log(t) + (t - m1f) ** 2 / (48 * sf ** 2), (m1f * 1.5, 30), solver='bisect')
    q = dyadic(m1f)
    ts = dyadic(tc, 10)
    assert ts >= m1.b, "t* must be >= m1"
    # check the tail condition (t - m1)^2 >= 96 s^2 t on [T, oo): k(T) > 0 and k increasing beyond m1 + 48 s^2
    kT = (T - m1) ** 2 - 96 * s ** 2 * T
    assert kT.a > 0 and (m1 + 48 * s ** 2).b < T
    tail = iv.exp(-iv.mpf(T))
    # piece A
    qi = iv.mpf(q)
    A_beta = iv.exp(qi) - 1 - qi - qi ** 2 / 2
    A_B2 = iv.exp(qi) - 1
    # piece B
    ser = series_int(q, ts)
    B_beta = v * ser
    B_B2 = v * (ser + (1 / qi - 1 / iv.mpf(ts)) + iv.log(iv.mpf(ts) / qi))
    # piece C: dyadic grid on [t*, T]: step 2^-h_bits on [t*, t*+8], step 2^-8 on [t*+8, T]
    C_beta = iv.mpf(0)
    C_B2 = iv.mpf(0)
    grid = []
    for (lo, hi_end, hb) in ((ts, ts + 8, h_bits), (ts + 8, mpf(T), 8)):
        h = mpf(1) / 2 ** hb
        N = int((hi_end - lo) / h)
        grid.extend(lo + i * h for i in range(N))
    grid.append(ts + 8 + int((mpf(T) - ts - 8) * 2 ** 8) * mpf(1) / 2 ** 8)
    for a_, b_ in zip(grid[:-1], grid[1:]):
        a, b = iv.mpf(a_), iv.mpf(b_)
        ga = iv.exp(-(a - m1) ** 2 / sig)
        eb = iv.exp(b)
        C_beta += (eb - 1 - b) * ga * (b - a)
        C_B2 += eb * ga * (b - a)
    Tend = iv.mpf(grid[-1])
    # the tail bound is applied from Tend on; recheck the tail condition there
    kE = (Tend - m1) ** 2 - 96 * s ** 2 * Tend
    assert kE.a > 0 and (m1 + 48 * s ** 2).b < Tend.a
    tail = iv.exp(-Tend)
    I_beta = A_beta + B_beta + C_beta + tail
    I_B2 = A_B2 + B_B2 + C_B2 + tail
    beta_lower = mpf((1 - v / 2 - I_beta).a)
    B2_upper = mpf((1 + I_B2).b)
    return dict(s=s_str, q=q, tstar=ts, tc=tc, beta_lower=beta_lower, B2_upper=B2_upper,
                pieces_beta=[float(x.b) for x in (A_beta, B_beta, C_beta, tail)])


if __name__ == "__main__":
    print(__doc__)
    res = {}
    for s in ("0.05", "0.1", "0.25", "0.26", "0.265", "0.267"):
        r = bounds(s)
        res[s] = r
        print("s = %-6s  q = %.6f  t* = %.6f (crossing %.6f)" % (s, float(r['q']), float(r['tstar']), float(r['tc'])))
        print("    pieces of the beta integral (upper bounds): A %.6g  B %.6g  C %.6g  tail %.3g" % tuple(r['pieces_beta']))
        print("    beta(s) >= %s" % mp.nstr(mpf(r['beta_lower']), 10))
        print("    B2(s)   <= %s" % mp.nstr(mpf(r['B2_upper']), 10))
    b26 = res["0.26"]["beta_lower"]
    print("\nLemma 5.1 / Theorem 5.3: beta(0.26) >= %s > 0.1273 : %s" % (mp.nstr(b26, 8), b26 > mpf("0.1273")))
    print("            beta(0.267) > 0 : %s" % (res["0.267"]["beta_lower"] > 0))
    C26 = iv.log(iv.mpf(res["0.26"]["B2_upper"]) / iv.mpf(b26))
    print("Remark after Theorem 7.1 (s_a <= 0.26): log(B2/beta) <= %s < 3.06 : %s" % (mp.nstr(mpf(C26.b), 8), mpf(C26.b) < mpf("3.06")))
    b, B2 = res["0.1"]["beta_lower"], res["0.1"]["B2_upper"]
    C1 = iv.log(iv.mpf(B2) / iv.mpf(b))
    print("Theorem 7.1 (s_a <= 0.1): log(B2/beta) <= %s <= 0.28 : %s" % (mp.nstr(mpf(C1.b), 8), mpf(C1.b) <= mpf("0.28")))
    b, B2 = res["0.05"]["beta_lower"], res["0.05"]["B2_upper"]
    C1 = iv.log(iv.mpf(B2) / iv.mpf(b))
    print("            (s_a <= 0.05): log(B2/beta) <= %s <= 0.13 : %s" % (mp.nstr(mpf(C1.b), 8), mpf(C1.b) <= mpf("0.13")))
    delta = 1 / (2 * iv.e + iv.mpf("0.28") / iv.mpf("0.26"))
    print("Corollary 7.2: delta = 1/(2e + 0.28/0.26) in [%s, %s]; > 0.1535 : %s" % (mp.nstr(mpf(delta.a), 8), mp.nstr(mpf(delta.b), 8), mpf(delta.a) > mpf("0.1535")))
