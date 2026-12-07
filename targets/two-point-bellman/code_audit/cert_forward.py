"""Hostile audit: independent re-computation of the §8(3a) dyadic chain (constructor A) by FORWARD propagation of
S-weighted mass (the constructor used a backward recursion).  Also re-checks the exact down-move identity
(r_i - a_i)/sqrt(1+a_i^2) = r_{i-1} and r_4 = 1 at the root theta of r_4(theta) = 1 (mpmath findroot, 60 digits).
Evidence only (non-interval); the constructor's interval certificate is the rigorous statement.
"""
import mpmath as mp

mp.mp.dps = 60
K, Mtop, T = 4, 6, 1000


def chain(theta):
    r = [mp.mpf(0), theta]
    a = [theta / mp.sqrt(1 - theta ** 2), theta]
    while len(r) <= Mtop:
        i = len(r) - 1
        if i >= 2:
            # smaller root of (r_i - a)^2 = r_{i-1}^2 (1 + a^2), solved by the quadratic formula (different form)
            A = 1 - r[i - 1] ** 2
            disc = r[i - 1] ** 2 * (1 + r[i] ** 2 - r[i - 1] ** 2)
            if abs(A) > mp.mpf(10) ** -40:
                a.append((r[i] - mp.sqrt(disc)) / A)
            else:
                a.append((r[i] ** 2 - r[i - 1] ** 2) / (2 * r[i]))
        r.append((r[i] + a[i]) / mp.sqrt(1 + a[i] ** 2))
    return r, a[:Mtop]


theta = mp.findroot(lambda t: chain(t)[0][K] - 1, mp.mpf("0.2963"))
r, a = chain(theta)
print("theta =", mp.nstr(theta, 30), " r_4 - 1 =", mp.nstr(r[K] - 1, 5))
for i in range(1, Mtop):
    down = (r[i] - a[i]) / mp.sqrt(1 + a[i] ** 2)
    print(f"i={i}: a_i={mp.nstr(a[i], 15)}, r_i - a_i = {mp.nstr(r[i]-a[i], 10)} (>0 needed), "
          f"down-move error {mp.nstr(down - r[i-1], 5)}")
print("a_0 move: a_0/sqrt(1+a_0^2) - r_1 =", mp.nstr(a[0] / mp.sqrt(1 + a[0] ** 2) - r[1], 5))
c = [mp.sqrt(1 + x ** 2) for x in a]

W = [mp.mpf(0)] * (Mtop + 1)
W[K] = mp.mpf(1)  # after the first increment +-1: S = 1, ratio r_4 = 1
stopS, stopX, stopP = mp.mpf(0), mp.mpf(0), mp.mpf(0)
P = [mp.mpf(0)] * (Mtop + 1)
P[K] = mp.mpf(1)
for t in range(T):
    W2 = [mp.mpf(0)] * (Mtop + 1)
    P2 = [mp.mpf(0)] * (Mtop + 1)
    W2[1] += c[0] * W[0]
    P2[1] += P[0]
    for i in range(1, Mtop):
        W2[i - 1] += c[i] * W[i] / 2
        W2[i + 1] += c[i] * W[i] / 2
        P2[i - 1] += P[i] / 2
        P2[i + 1] += P[i] / 2
    stopS += W2[Mtop]
    stopX += r[Mtop] * W2[Mtop]
    stopP += P2[Mtop]
    W2[Mtop] = mp.mpf(0)
    P2[Mtop] = mp.mpf(0)
    W, P = W2, P2
ES = stopS + sum(W)
EX = stopX + sum(r[i] * W[i] for i in range(Mtop + 1))
print(f"forward: P(stopped at r_6 by step {T}) = {mp.nstr(stopP, 15)}, mass left = {mp.nstr(sum(P), 5)}")
print(f"forward: E|g| = {mp.nstr(EX, 25)}, E S(g) = {mp.nstr(ES, 25)}, ratio = {mp.nstr(EX/ES, 20)}")
print(f"sqrt(pi/2) = {mp.nstr(mp.sqrt(mp.pi/2), 20)}, Davis s_1 (zero of 1F1(-1/2,1/2,x^2/2)) = "
      f"{mp.nstr(mp.findroot(lambda x: mp.hyp1f1(-0.5, 0.5, x**2/2), 1.3), 15)}")
