# Exact test (rational numbers) of the two-path cluster identity (2.2) of the report, for toy variables.
# Noise: independent fair bits u_l, one per time block. Factor alpha has a base block k, a cover c(alpha) (interval of blocks)
# and is an arbitrary function of the bits in its cover. "Class F" covers {k,k+1}; "class M" covers {k-i-1..k+i+1}, i = 0,1.
from fractions import Fraction as Fr
import itertools, random
def run(kind, I, I2, seed):
    rnd = random.Random(seed)
    def cov(a): return (a[0], a[0]+1) if kind == 'F' else (a[0]-a[1]-1, a[0]+a[1]+1)
    fam  = [(k,0) for k in I ] if kind == 'F' else [(k,i) for k in I  for i in (0,1)]
    fam2 = [(k,0) for k in I2] if kind == 'F' else [(k,i) for k in I2 for i in (0,1)]
    lo = min(cov(a)[0] for a in fam+fam2); hi = max(cov(a)[1] for a in fam+fam2); L = hi-lo+1
    def table(a):
        c = cov(a); return {b: Fr(rnd.randint(-9,9),20) for b in itertools.product((0,1), repeat=c[1]-c[0]+1)}
    Z = {(0,a): table(a) for a in fam}; Z.update({(1,a): table(a) for a in fam2})
    bits = list(itertools.product((0,1), repeat=L)); w = Fr(1, len(bits))
    vals = {key: [t[u[cov(key[1])[0]-lo:cov(key[1])[1]-lo+1]] for u in bits] for key, t in Z.items()}
    memo = {}
    def E(S):
        S = frozenset(S)
        if S not in memo:
            p = [Fr(1)]*len(bits)
            for key in S: v = vals[key]; p = [x*y for x, y in zip(p, v)]
            memo[S] = sum(p)*w
        return memo[S]
    left = [Fr(1)]*len(bits)
    for key in Z: left = [x*(1+y) for x, y in zip(left, vals[key])]
    left = sum(left)*w
    allf = list(Z)
    def comps(S):
        cs = sorted((cov(k[1]), k) for k in S); out = []
        for c, k in cs:
            if out and c[0] <= out[-1][0][1]: out[-1][0][1] = max(out[-1][0][1], c[1]); out[-1][1].append(k)
            else: out.append([[c[0], c[1]], [k]])
        return out
    C = {}                                        # coupled cluster weights C_J = sum of covariances
    for r in range(1, len(allf)+1):
        for S in itertools.combinations(allf, r):
            cc = comps(S)
            if len(cc) == 1:
                J = tuple(cc[0][0]); a = [k for k in S if k[0] == 0]; b = [k for k in S if k[0] == 1]
                C[J] = C.get(J, 0) + E(S) - E(a)*E(b)
    def A(G, which):                              # A[G; path]: all sets with covers inside G
        F = [k for k in allf if k[0] == which and cov(k[1])[0] >= G[0] and cov(k[1])[1] <= G[1]]
        p = [Fr(1)]*len(bits)
        for k in F: p = [x*(1+y) for x, y in zip(p, vals[k])]
        return sum(p)*w
    Js = [J for J in C if C[J] != 0]
    def rec(start):                               # sum over J_1<...<J_m and gaps, starting after block start-1
        tot = A((start, 10**6), 0)*A((start, 10**6), 1)
        for J in Js:
            if J[0] >= start: tot += A((start, J[0]-1), 0)*A((start, J[0]-1), 1)*C[J]*rec(J[1]+1)
        return tot
    right = rec(-10**6)
    return left == right, len(Js), float(left)
print('F, I=I\'={1..5}      ', run('F', range(1,6), range(1,6), 1))
print('F, I\' shorter       ', run('F', range(1,7), range(1,4), 2))
print('F, I\' broken        ', run('F', range(1,7), [1,2,5,6], 3))
print('M, I=I\'={1..3}      ', run('M', range(1,4), range(1,4), 4))
print('M, I\' broken        ', run('M', range(1,5), [1,4], 5))
