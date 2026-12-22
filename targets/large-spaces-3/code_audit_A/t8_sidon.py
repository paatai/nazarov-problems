"""Section 4(d) of the report: Lambda = union of [2^n-r_n, 2^n+r_n], r increasing, 0 < r_n < 2^(n-10).  If r_N <= 2^(N-3k-2) and n_i = N-3(k-i), i=1..k, then no sum
sum_i d_i 2^(n_i), d_i in {-1,0,1}, lies in Lambda except the single frequencies 2^(n_i).  Exact integers; the worst admissible r (all r_n with n <= N as large as allowed)."""
import itertools, random
random.seed(8)
def in_Lambda(x, r):
    if x <= 0: return False
    b = x.bit_length()
    return any(n in r and abs(x-2**n) <= r[n] for n in (b-1, b))
bad = tot = 0
for k in (1, 2, 3, 4, 5, 6, 7):
    for N in (3*k+12, 3*k+17, 3*k+40):
        for _ in range(3):
            top = 2**(N-3*k-2); r = {n: min(top, 2**(n-10)-1) for n in range(11, N+1)}                 # the largest admissible values
            for n in range(N+1, N+12): r[n] = 2**(n-10)-1
            if _: r = {n: max(1, int(v*random.random())) for n, v in r.items()}
            f = [N-3*(k-i) for i in range(1, k+1)]
            for d in itertools.product((-1, 0, 1), repeat=k):
                x = sum(a*2**n for a, n in zip(d, f)); tot += 1; single = sum(map(abs, d)) == 1 and sum(d) == 1
                bad += in_Lambda(x, r) and not single
print('%d frequencies of Riesz products tested, %d in Lambda besides the k single ones' % (tot, bad))
