"""Arithmetic of the constants used in blind_reconstruction_H.md (bookkeeping only; floating point, not certified).

Run: python3 constants.py
"""
import math
from scipy.special import exp1
from scipy.integrate import quad

print("=== R1 (long windows), Lemma C with the split at |x| = 1 ===")
# E int_t^T |X|^2 <= K (T-t) + d0,  K = g/(g-16), d0 = 1/(16(g-16));  start in B_{1/2}, T <= tau_C
for g in [200.0, 1000.0, 1e4]:
    K = g / (g - 16.0)
    d0 = 1.0 / (16.0 * (g - 16.0))
    worst = 1e9
    w = g / 4.0
    while w < 1e4 * g:
        wp = w / 2.0                                  # worst case w' = w/2
        e1 = 2.0 / w * (K * w + d0)                   # E|X_{t+w'}|^2 <= e1
        Emu = 2 * wp - e1 / 2.0                       # E int mu >= 2w' - e1/2
        fisher = Emu ** 2 / (K * wp + d0)             # Cramer-Rao
        gain = fisher - g / 16.0                      # minus the well depth U <= g|x|^2/4 <= g/16
        worst = min(worst, gain / w)
        w *= 1.01
    print(f"gamma={g:8.0f}: K={K:.5f}; min over w in [g/4, 1e4 g] of chi E int rho2 / w >= {worst:.4f}  (claim: >= 1)")
# analytic version used in the report (gamma >= 200, w' >= 25):
K = 200 / 184; e1 = 2 * K + 8 / (16 * 184 * 200)
ratio = (2 - (e1 / 2) / 25) ** 2 / (K + 1 / (16 * 184 * 25))
print(f"analytic: e1 <= {e1:.5f}; Fisher/w' >= {ratio:.4f}; chi E int rho2 >= ({ratio / 2:.4f} - 0.25) w = {ratio / 2 - 0.25:.4f} w")

print("\n=== R2 (unit windows) ===")
def m2star_bound(g):
    return 0.5 + 4 * math.sqrt(8 * math.pi / (3 * g)) + 32 * (2 / math.e) ** (g / 8) / (g - 16)

def m2star_quad(g):
    r1 = 1 / math.sqrt(2)
    def eH(r):   # e^{H - H(0)}
        if r < r1:
            return 1.0
        if r < 1:
            return math.exp(g / 4 * (math.log(math.sqrt(2) * r) + 0.5 - r * r))
        return r ** (-g / 4) * (2 / math.e) ** (g / 8)
    pts = [0, 0.5, r1, r1 + 5 / math.sqrt(g), 1, 2, 10]
    num = sum(quad(lambda r: r ** 3 * eH(r) * 2 * math.pi, a, b, limit=200)[0] for a, b in zip(pts[:-1], pts[1:]))
    num += quad(lambda r: r ** 3 * eH(r) * 2 * math.pi, 10, math.inf)[0]
    den = sum(quad(lambda r: r * eH(r) * 2 * math.pi, a, b, limit=200)[0] for a, b in zip(pts[1:-1], pts[2:]))
    den += quad(lambda r: r * eH(r) * 2 * math.pi, 10, math.inf)[0]
    return num / den

for g in [1e3, 1e4, 1e5, 1e6, 1e8]:
    m2b = m2star_bound(g)
    Fstar = (1 - m2b / 2) ** 2 / (m2b / 2)
    delta2 = 1 / g
    twoa = (0.5 + math.sqrt(delta2)) ** 2 / 2
    phit_num = exp1(twoa)                               # P(hit) >= E1(2a)/(1+log(2/delta^2))
    gain = (Fstar - 0.25) * phit_num
    print(f"gamma={g:10.0f}: m2* <= {m2b:.4f} (quadrature {m2star_quad(g):.4f}); F* >= {Fstar:.4f}; "
          f"E1({twoa:.5f}) = {phit_num:.4f}; chi E int_t^(t+1) rho2 >= {gain:.4f}/(1+log 2g); "
          f"1+log(2g) <= g: {1 + math.log(2 * g) <= g}")
print("E1(0.13005) =", exp1(0.51 ** 2 / 2))

print("\n=== R3 with c1 = 1, C3 = 8/c3 ===")
q = 1 - math.exp(-1)
print("case A: (1-1/e)*(c3/2)*C3 =", q * 4, "> pi/2 =", math.pi / 2)
print("case B: (1-1/e)/4 * c3*C3 * e/2 =", q / 4 * 8 * math.e / 2, "> pi/2 =", math.pi / 2)
print("min_{x>0} e^{x/2}/x =", min(math.exp(x / 2) / x for x in [i / 1000 for i in range(1, 20000)]), "(e/2 =", math.e / 2, ")")
print("c3*C3 = 8 >= pi:", 8 >= math.pi)

print("\n=== R4 ===")
print("8+8log2 =", 8 + 8 * math.log(2), "; 128*(8+8log2) =", 128 * (8 + 8 * math.log(2)), "-> c0 = 1/1735")
print("e^{m/2} > m^2/4 on (0,400]:", all(math.exp(m / 2) > m * m / 4 for m in [i / 100 for i in range(1, 40001)]))

print("\n=== R5: c = 4(1-16/gamma) ===")
for g in [100.0, 1000.0, 1e4]:
    print(f"gamma={g:7.0f}: E_pi|X|^2 <= {g / (g - 16):.4f}, c = {4 * (1 - 16 / g):.4f}")
