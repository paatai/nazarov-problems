"""Remark 10.4(d): every integer m with 2 <= m <= 3000 divides one of the numbers floor((3/2)^j), 1 <= j <= 45259.

Exact integer arithmetic, Python standard library only, a few seconds.  This statement only explains why Remark 10.3
does not cover the head {N - floor((3/2)^j)}; no proof in the paper depends on it.
"""

M, J = 3000, 45259

left = set(range(2, M + 1))
first = {}
power = 1
for j in range(1, J + 1):
    power *= 3
    value = power >> j          # floor(3^j / 2^j)
    hit = [m for m in left if value % m == 0]
    for m in hit:
        first[m] = j
    left.difference_update(hit)

last = max(first, key=first.get)
print("m in [2, %d] that divide none of the numbers with j <= %d: %s" % (M, J, sorted(left) or "none"))
print("largest first index: j = %d, for m = %d" % (first[last], last))
print("PASS" if not left and first[last] == J else "FAIL")
