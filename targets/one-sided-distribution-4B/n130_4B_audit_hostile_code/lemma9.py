# Curated by Paata Ivanisvili
# Simulation of Lemma 9 with exact rational arithmetic: E = random union of intervals in R_- on many scales.
# U(E) = {x : exists open I containing x with |E n I| > c|I|} = {x : max_{z>=x} F(z) > min_{y<=x} F(y)}, F(x) = |E n (-inf,x)| - c x.
from fractions import Fraction as Q
import random, bisect
c = Q(1, 100)
def comps(E):
    """components of U(E); E = sorted disjoint list of (l,r)"""
    # F is increasing (slope 1-c) on E and decreasing (slope -c) off E
    P = []  # breakpoints with F
    F = Q(0); P = [(E[0][0], F)]
    for i, (l, r) in enumerate(E):
        if i: F -= c*(l-E[i-1][1]); P.append((l, F))
        F += (1-c)*(r-l); P.append((r, F))
    out = []
    # each interval of E lies in U; component = union of maximal chains.  grow left/right from excess
    i = 0; n = len(E)
    mins = [P[2*i][1] for i in range(n)]; maxs = [P[2*i+1][1] for i in range(n)]
    # x between E_i and E_{i+1} is outside U iff max_{z>=x}F <= min_{y<=x}F.
    pre = []; cur = None
    for v in mins: cur = v if cur is None else min(cur, v); pre.append(cur)
    suf = [None]*n; cur = None
    for i in range(n-1, -1, -1): cur = maxs[i] if cur is None else max(cur, maxs[i]); suf[i] = cur
    # in gap i (between r_i and l_{i+1}): F(x) = maxs[i]-c(x-r_i). min_{y<=x}F = min(pre[i],F(x)), max_{z>=x}F = max(F(x),suf[i+1])
    left = E[0][0]-(suf[0]-0)/c   # to the left: F(x) = -c(x-l_0) >= suf[0]
    start = left
    for i in range(n-1):
        # non-U points x: F(x) <= pre[i] and F(x) >= suf[i+1]
        x1 = E[i][1]+(maxs[i]-pre[i])/c; x2 = E[i][1]+(maxs[i]-suf[i+1])/c
        if x1 <= x2: out.append((start, x1)); start = x2
    out.append((start, E[-1][1]+(maxs[-1]-pre[-1])/c))
    return out
def meas(E, s, t):
    return sum((min(r, t)-max(l, s) for l, r in E if r > s and l < t), Q(0))
def run(E, a, al, A0):
    U = comps(E)
    inU = lambda x: next((J for J in U if J[0] < x < J[1]), None)
    J = inU(-A0); T = [J[0] if J else -A0]; typ = []
    while True:
        Ti = T[-1]
        # tau = inf{s<Ti : |E n (s,Ti)| <= al}
        rest = al; tau = None
        for l, r in reversed(E):
            r2 = min(r, Ti)
            if r2 <= l: continue
            if r2-l > rest: tau = r2-rest; break
            rest -= r2-l
        if tau is None: typ.append('A'); break
        J = inU(tau)
        if J is None: T.append(tau); typ.append('A')
        elif J[1] < Ti: T += [J[1], J[0]]; typ += ['A', 'B']
        else:
            assert J[1] == Ti, "T_i inside a component"
            T.append(J[0]); typ.append('B')
    N = len(typ)
    assert len(T) == N and N <= 2*a/al+1, (N, a/al)
    for i in range(N):
        assert inU(T[i]) is None
        lo = T[i+1] if i+1 < N else -10**30
        if typ[i] == 'A': assert meas(E, lo, T[i]) <= al
        else: assert (T[i+1], T[i]) in U and T[i]-T[i+1] <= min(200*a, abs(T[i])/10)
    assert -A0-200*a <= T[0] <= -A0
    return N, float(2*a/al+1), typ.count('B')
random.seed(3); best = 0; tot = 0; nB = 0
for trial in range(3000):
    k = random.randint(1, 40); x = Q(-random.randint(0, 50)); E = []
    for _ in range(k):
        gap = Q(random.randint(1, 1000), 10**random.randint(0, 5))*10**random.randint(0, 2); ln = Q(random.randint(1, 1000), 10**random.randint(2, 6))
        E.append((x-gap-ln, x-gap)); x = x-gap-ln
    E.reverse(); a = sum(r-l for l, r in E); al = a/random.choice([Q(1, 2), 1, 2, 3, 5, 10, 30, 100]); A0 = 2000*a+Q(random.randint(0, 100), 7)*random.randint(0, 3)
    # shift E so that parts lie on both sides of -A0
    sh = Q(random.randint(0, 3000))*a; E2 = [(l-sh, r-sh) for l, r in E]
    N, bd, b = run(E2, a, al, A0); best = max(best, N/bd); tot += 1; nB += b
print("trials", tot, " max N/(2a/alpha_0+1) =", best, " steps of type B in total", nB)
