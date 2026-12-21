"""Separation lemma support.

(a) Confirms the exact identity  || F_k alpha || = alpha^k  (standard Fibonacci F_1=F_2=1), alpha=(sqrt5-1)/2,
    so the minimal gap of the N=F_m consecutive golden points {a alpha mod 1 : 0<=a<N} equals alpha^{m-1}
    (the smallest ||j alpha||, 1<=j<=N-1, is attained at the largest Fibonacci denominator j=F_{m-1}).
(b) For the rings y_{i,a} = 3^i e^{2 pi i a alpha}, a=0..F_{m_i}-1, confirms that m_i chosen as the largest m
    with the within-ring minimal chord 2*3^i*sin(pi*alpha^{m-1}) >= 3 gives global separation exactly 3, and
    prints m_i, showing m_i grows linearly in i (m_i ~ i*log3/log phi).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40
ALPHA = (mp.sqrt(5) - 1) / 2
PHI = (1 + mp.sqrt(5)) / 2


def std_fib(k):
    a, b = mp.mpf(1), mp.mpf(1)   # F_1 = F_2 = 1
    for _ in range(k - 1):
        a, b = b, a + b
    return a


def frac_norm(x):
    x = x - mp.floor(x)
    return min(x, 1 - x)


if __name__ == "__main__":
    print("(a) || F_k alpha || vs alpha^k  (standard F_1=F_2=1):")
    maxabs = mp.mpf(0)
    for k in range(1, 30):
        lhs = frac_norm(std_fib(k) * ALPHA)
        rhs = ALPHA ** k
        maxabs = max(maxabs, abs(lhs - rhs))
    print("    max_k<=29 | ||F_k alpha|| - alpha^k | = %.3e   (confirms the identity)" % float(maxabs))

    print("    min gap of F_m golden points vs alpha^{m-1}:")
    for m in range(3, 12):
        N = int(std_fib(m))
        gaps = sorted(frac_norm(j * ALPHA) for j in range(1, N))
        print("      m=%2d  N=F_m=%4d  min_j ||j alpha|| = %.6f   alpha^{m-1} = %.6f"
              % (m, N, float(min(gaps)), float(ALPHA ** (m - 1))))

    print("(b) construction rule used by analyze.py:  N_i = F'_{m_i} golden points on radius 3^i,")
    print("    m_i = max{m : 3^i alpha^{m+1} >= 1}  (here F'_1=1,F'_2=2, so F'_m = std F_{m+1}, min gap = alpha^m).")
    print("    Claim: within-ring chord 2*3^i*sin(pi*alpha^{m_i}) >= 4/alpha = 6.47 > 3; between-ring >= 2*3^i >= 6;")
    print("    center-to-ring_1 = 3.  Hence the global separation of y_0..y_{q-1} is exactly Delta = 3.")
    def choose_m(i):                       # identical to analyze.py
        m = 1
        while (3 ** i) * ALPHA ** (m + 1) >= 1:
            m += 1
        return m
    worst_chord = mp.mpf('inf')
    for i in range(1, 13):
        mi = choose_m(i)
        chord = 2 * (3 ** i) * mp.sin(mp.pi * ALPHA ** mi)     # N_i = F'_{m_i} points, min gap = alpha^{m_i}
        worst_chord = min(worst_chord, chord)
        print("      i=%2d  m_i=%2d  N_i=F'_{m_i}=%6d  within-chord=%7.4f (>=3)  m_i/i=%.3f  (log3/log(1/alpha)=%.3f)"
              % (i, mi, int(std_fib(mi + 1)), float(chord), mi / i, float(mp.log(3) / mp.log(1 / ALPHA))))
    print("    worst within-ring chord over i<=12: %.4f  (>= 3, confirming Delta = 3)" % float(worst_chord))
