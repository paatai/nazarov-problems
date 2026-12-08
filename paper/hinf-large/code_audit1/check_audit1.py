"""Independent numerical checks for AUDIT_paper_1.md (paper/hinf-large).

Pure Python, single-threaded. Run: python3 check_audit1.py
"""
import math

c1 = math.pi / 4 - 0.5 * math.log(2)
c2 = 1 / (2 * c1)
K0 = 4 * (1 + 32 * math.sqrt(2) * c2**2 / math.e)
print(f"c1 = {c1:.10f}, c2 = {c2:.9f}, K0 = {K0:.8f}, (pi/2)K0 = {math.pi / 2 * K0:.6f}")
assert abs(K0 - 90.4547) < 1e-3 and math.pi / 2 * K0 < 143

R0 = 16 * math.sqrt(2) * c2 / math.e
print(f"16*sqrt(2)*c2/e = {R0:.5f}  (> 9, so R >= sqrt(2) for b <= 1)")
assert R0 > 9
assert abs(4 * math.sqrt(2) * c2 / (math.e * R0) - 0.25) < 1e-12
assert abs(4 * (1 + 2 * c2 * R0) - K0) < 1e-9

K = 16 * (1 + 8 * c2**2 / math.e) / (1 - math.tan(math.e / (32 * c2**2)) ** 2)
print(f"Remark 4.11 variant: K = {K:.6f}, (pi/2)K = {math.pi / 2 * K:.5f}")

print(f"(1+sqrt5)/(2sqrt2) = {(1 + math.sqrt(5)) / (2 * math.sqrt(2)):.7f}")
p_star = math.pi / math.asin(1 / 3)
print(f"1/sin(pi/p) = 3 at p = {p_star:.5f}")
print(f"Remark 9.5 margin: 143/((pi/2)K0) = {143 / (math.pi / 2 * K0):.5f} > 1")


def gram_eigs(n):
    """Eigenvalues of sum_j psi_j psi_j^T for psi_j = (2/n)^(1/2)(cos a_j, sin a_j), a_j = pi j/n.

    With this identification, ||sum_j c_j psi_j||_2^2 = |sum_j c_j psi_j|^2 in R^2 for real c,
    so (B_R) holds iff the largest eigenvalue is <= 1.
    """
    s = 2.0 / n
    a = sum(s * math.cos(math.pi * j / n) ** 2 for j in range(1, n + 1))
    b = sum(s * math.cos(math.pi * j / n) * math.sin(math.pi * j / n) for j in range(1, n + 1))
    d = sum(s * math.sin(math.pi * j / n) ** 2 for j in range(1, n + 1))
    mid, disc = (a + d) / 2, math.hypot((a - d) / 2, b)
    return mid - disc, mid + disc


for n in range(1, 9):
    lo, hi = gram_eigs(n)
    ok = hi <= 1 + 1e-12
    print(f"Prop 1.7(b), n = {n}: Gram eigenvalues {lo:.6f}, {hi:.6f} -> (B_R) {'holds' if ok else 'FAILS'}")
    assert ok == (n >= 2)

print("n = 1: psi_1 = sqrt(2)(cos pi + z sin pi) = -sqrt(2), ||psi_1||_2 = sqrt(2) > 1.")
print("All checks passed.")
