"""Paper audit 1 (version 2): the 'contribution 0.512 of T_0' in Remark 6.11, to more digits.

Configuration of protected_runs_indep/dual_indep_C.py (a = 500, b = 16384, tau = 1/2, u_n = (-1)^n): the run is
theta + {0,...,b-1} with ranks a+1+n, the lower points are theta - 1 - tau - k (k = 0..a-1). For tau = 1/2 every term of
the T_0 pairing has the same sign, and
    T_0 = (1/pi) sum_{k=0}^{a-1} sum_{n=0}^{b-1} 1/((a+1+n)(n+k+3/2)),
whose inner sums are differences of digamma values.
Usage: nice -n 10 timeout 600 python3 t0_check.py > t0_check.txt
"""
import mpmath as mp

mp.mp.dps = 30


def T0(a, b, tau):
    A = mp.mpf(a + 1)
    tot = mp.mpf(0)
    for k in range(a):
        B = k + 1 + mp.mpf(tau)
        tot += (mp.digamma(b + A) - mp.digamma(A) - mp.digamma(b + B) + mp.digamma(B)) / (B - A)
    return tot / mp.pi


for a, b in ((500, 16384), (2000, 2048), (50, 16384)):
    v = T0(a, b, mp.mpf(1) / 2)
    H = mp.fsum(mp.mpf(1) / j for j in range(1, a + 1))
    bound = (H / a + mp.pi ** 2 / 6) / mp.pi
    print(f"a={a:5d} b={b:5d} tau=0.5: T_0 = {mp.nstr(v, 8)}  bound = {mp.nstr(bound, 8)}  ratio = {mp.nstr(v / bound, 6)}")
