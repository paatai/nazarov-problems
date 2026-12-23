# Curated by Paata Ivanisvili
# Separation index r(K) = min{r : k_i - k_{i-1} > k_{i-r} for all i} (k_j = 0 for j <= 0), exact integer arithmetic.
from fractions import Fraction
import math

def rsep(K):
    K = sorted(K); r = 1
    while True:
        if all(K[i] - (K[i-1] if i >= 1 else 0) > (K[i-r] if i - r >= 0 else 0) for i in range(len(K))):
            return r
        r += 1

def R(theta):            # least r with (theta-1) theta^(r-1) > 1
    r = 1
    while (theta - 1) * theta ** (r - 1) <= 1:
        r += 1
    return r

seq = []
x = Fraction(3, 2)
for j in range(1, 401):
    seq.append(math.floor(x ** j))
seq = sorted(set(seq))
print("floor((3/2)^j), j=1..400 (distinct values %d): r(K) = %d" % (len(seq), rsep(seq)))
fib = [1, 2]
while len(fib) < 300:
    fib.append(fib[-1] + fib[-2])
print("Fibonacci 1,2,3,5,... (300 terms): r(K) =", rsep(fib))
for th in (1.1, 1.25, 1.5, 1.618, 2.0, 2.5, 3.0):
    print("theta=%.3f: R(theta) = %d" % (th, R(th)))
print("2^j (j=1..60): r =", rsep([2 ** j for j in range(1, 61)]), "; 2^j - 1:", rsep([2 ** j - 1 for j in range(1, 61)]), "; 3^j:", rsep([3 ** j for j in range(1, 40)]))
