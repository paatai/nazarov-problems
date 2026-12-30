# Curated by Paata Ivanisvili
# Second paper audit of N121: (9.11) in its ORIGINAL form for 1 < D <= 1.2 (the paper uses the simpler (9.12) there), integers only.
# Here lam >= lam(1.2) > 1, Phi(m) = A(m)-lam*m, and D >= sqrt(1+m^2).  The left side is nonincreasing in lam and the right side increases in D.
# Proved: (9.11) for sqrt(1+m^2) <= D <= 1.2, 0 <= m <= 85/128, 0 <= t <= 1, V <= 20 without the corner {m <= 1/64, V <= 3/32};
# for V >= 20 by hand: L <= A(m)+(pi/2)t-(1-t)A(20)-20t^2 <= 0.59-1.52+3.1t-20t^2 < 0.
import n121_sec95_integer as M
ONE, Q = M.ONE, M.Q
D12 = 12*ONE//10+1
def bound(b):
    D1, D2, m1, m2, V1, V2, t1, t2 = b
    if M.mul_lo(m1, m1) > M.mul_hi(D2, D2)-ONE: return True
    low = max(D1, M.sq_lo(ONE+M.mul_lo(m1, m1)))                      # D >= sqrt(1+m^2) on the part of the box that matters
    if low > D2: return True
    c = (low, D2, m1, m2, V1, V2, t1, t2)
    return M.bound911(c)
if __name__ == "__main__":
    a = [(ONE, D12, 0, Q(1, 64), Q(3, 32), Q(20), 0, ONE), (ONE, D12, Q(1, 64), Q(85, 128), 0, Q(20), 0, ONE)]
    ok = M.prove("(9.11), 1 <= D <= 1.2, V <= 20, without the corner", bound, a, [lambda b: 1]*4)
    print("PROVED" if ok else "NOT PROVED")
