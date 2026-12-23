# Curated by Paata Ivanisvili
#
# Implementation of the bisection algorithm of constructor_A.md, Section 4.1, for the
# first steps (all N <= L_MAX <= 999, where every set M_N^{(k)} consists of forced
# sequences only, since beta_N = 0 for N <= 999).
#
#   I = [17/4, 19/4];  family k >= 1:  phi = theta^{k/2},
#   phi0 = (17/4)^{k/2}, phi1 = (19/4)^{k/2}, A = 1.5 phi1 + 0.5,
#   N_0(k) = 40 * 2^(k-1),  doubled interval radius  2 rho_N = (1+A) phi0^{1-N}.
#   Forced sequence: 1 <= m0 <= phi1 + 1/2, 1 <= m1 <= phi1^2 + 1/2,
#   m_{n+2} = the integer at distance < 1/2 from m_{n+1}^2 / m_n (sequence dies on a tie).
#   U_L = union over k with N_0(k) <= L and N_0(k) <= N <= L of
#         pi_k^{-1}( (x_N - 2rho_N, x_N + 2rho_N) ),  x_N = m_N / m_{N-1}.
#   tau(L) = 70 y/(1-y), y = exp(3.84 - 0.69 (L+1))   (tail bound, Lemma 3(d)).
#   Step i: L_i = least L >= 39 with tau(L) <= 2^{-i-6} |J_i|; keep the half of J_i
#   whose (over-estimated) measure of U_{L_i} is smaller (left half on ties).
#
# Endpoints are enclosed with mpmath interval arithmetic at PREC bits and the outer
# endpoints are converted exactly to rationals; measures are computed exactly with
# Fractions.  The over-estimate is checked against the allowed slack 2^{-i-6}|J_i|.
#
# Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 compute_theta.py [L_MAX]
import sys, time
from fractions import Fraction
from mpmath import iv, mp, mpf, exp, log

L_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 320
assert 39 <= L_MAX <= 999
PREC = 1100
iv.prec = PREC
mp.prec = 200

TH0, TH1 = Fraction(17, 4), Fraction(19, 4)

def to_frac(x):
    m, e = mpf(x).man_exp
    return Fraction(m) * (Fraction(2) ** e)

def iv_frac(fr):
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)

def N0(k):
    return 40 * 2 ** (k - 1)

def tau(L):
    y = exp(mpf('3.84') - mpf('0.69') * (L + 1))
    return 70 * y / (1 - y)

t_start = time.time()
intervals = []          # (left_outer, right_outer, N) as Fractions, in theta-space
ks = [k for k in range(1, 20) if N0(k) <= L_MAX]
for k in ks:
    ivk = iv.mpf(k)
    phi0 = iv_frac(TH0) ** (ivk / 2)
    phi1 = iv_frac(TH1) ** (ivk / 2)
    A = 1.5 * phi1 + 0.5
    # integer bounds for m0, m1 (phi1^2 = (19/4)^k is rational)
    m0max = int((phi1 + 0.5).b)          # floor of an upper bound; refine exactly below
    while iv.mpf(m0max) > phi1 + 0.5:
        m0max -= 1
    phi1sq = TH1 ** k
    m1max = int(phi1sq + Fraction(1, 2))
    lo_phi = to_frac((phi0 - 1).a)
    hi_phi = to_frac((phi1 + 1).b)
    count_seq = 0
    for m0 in range(1, m0max + 1):
        for m1 in range(1, m1max + 1):
            seq_prev, seq_cur = m0, m1
            n = 1                       # seq_cur = m_n
            alive = True
            while n < L_MAX:
                q, r = divmod(seq_cur * seq_cur, seq_prev)
                if 2 * r < seq_prev:
                    nxt = q
                elif 2 * r > seq_prev:
                    nxt = q + 1
                else:
                    alive = False
                    break
                if nxt < 1:
                    alive = False
                    break
                seq_prev, seq_cur = seq_cur, nxt
                n += 1
                if n >= N0(k):
                    # x_N = m_N / m_{N-1} with N = n
                    x = Fraction(seq_cur, seq_prev)
                    if not (lo_phi <= x <= hi_phi):
                        # the doubled interval has radius < 1, so it cannot meet [phi0, phi1]
                        continue
                    xi = iv_frac(x)
                    rad = (1 + A) * phi0 ** (1 - n)
                    left = xi - rad
                    right = xi + rad
                    if left.b <= 0:
                        continue
                    lt = left ** (2 / ivk)
                    rt = right ** (2 / ivk)
                    lo_f = to_frac(lt.a)
                    hi_f = to_frac(rt.b)
                    if hi_f < TH0 or lo_f > TH1:
                        continue
                    intervals.append((lo_f, hi_f, n))
            count_seq += 1
    print("family k=%d: %d start pairs, intervals so far %d, t=%.1fs" % (k, count_seq, len(intervals), time.time() - t_start), flush=True)

intervals.sort()
print("total intervals meeting I:", len(intervals))

def measure_in(J_lo, J_hi, L):
    # exact measure of [J_lo, J_hi] intersected with the union of the outer intervals with N <= L
    segs = [(max(a, J_lo), min(b, J_hi)) for (a, b, N) in intervals if N <= L and b > J_lo and a < J_hi]
    segs.sort()
    tot = Fraction(0)
    cur_a = cur_b = None
    for a, b in segs:
        if cur_b is None or a > cur_b:
            if cur_b is not None:
                tot += cur_b - cur_a
            cur_a, cur_b = a, b
        else:
            cur_b = max(cur_b, b)
    if cur_b is not None:
        tot += cur_b - cur_a
    return tot

lo, hi = TH0, TH1
steps = []
i = 0
while True:
    length = hi - lo
    slack = mpf(2) ** (-i - 6) * mpf(length.numerator) / mpf(length.denominator)
    L = 39
    while tau(L) > slack:
        L += 1
    if L > L_MAX:
        break
    # over-estimate from interval enclosures: each outer interval is wider than the true
    # one by < 2 * 2^{-PREC+10} (relative) -> absolute < 2^{-PREC+14}; check against slack
    over = len(intervals) * mpf(2) ** (-PREC + 14)
    assert over < slack, "precision too low"
    mid = (lo + hi) / 2
    u1 = measure_in(lo, mid, L)
    u2 = measure_in(mid, hi, L)
    if u1 <= u2:
        hi = mid
        side = 'L'
    else:
        lo = mid
        side = 'R'
    steps.append((i, L, side, float(u1), float(u2)))
    i += 1

print("steps performed:", i, " (last L used = %d)" % steps[-1][1])
nonzero = [s for s in steps if s[3] > 0 or s[4] > 0]
print("steps where U_L met J_i:", len(nonzero))
for s in nonzero[:40]:
    print("  step %d  L=%d  choose %s  u'=%.3e  u''=%.3e" % s)
print("sides:", ''.join(s[2] for s in steps))
mp.dps = 60
print("J_m = [%s, %s]" % (mp.nstr(mpf(lo.numerator) / lo.denominator, 50), mp.nstr(mpf(hi.numerator) / hi.denominator, 50)))
# common decimal prefix
def dec(fr, n):
    s = str((fr.numerator * 10 ** n) // fr.denominator)
    return s[0] + '.' + s[1:]
nd = 1
while dec(lo, nd + 1) == dec(hi, nd + 1) and nd < 80:
    nd += 1
print("certified decimal digits of theta*: %s..." % dec(lo, nd))
print("a* = theta*^(-1/2) ~", mp.nstr((mpf(lo.numerator) / lo.denominator) ** -0.5, 30))
print("time %.1fs" % (time.time() - t_start))
