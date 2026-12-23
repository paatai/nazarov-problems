# Curated by Paata Ivanisvili
# Hostile audit A5, evidence only: the combinatorial part (5.3)-(5.5) and (6.1) of constructor_A5.md, tested on random and on adversarial sequences.
# Model: integers j = 0..J; each j is 'g' (good), 'b' (beta-bad) or 'c' (gamma-bad); integers U_j in [0,d] with U_j >= max(U_{j-2},U_{j-3}) if j is good;
# in units of log R:  v_j = log_R(omega_{j+1}/omega_j) >= -s for all j, by (2.3).  Good and U_j = U_{j-2} = k:  |v_j-(k-s)| <= c.  Other good j:  -s <= v_j <= G+q, G = log_R Gamma.
# beta-bad and gamma-bad j: -s <= v_j <= m-s.  All omega are kept as logarithms (base R).
import random, math
print('Curated by Paata Ivanisvili')
random.seed(11)
def run(d, s, m, G, J, mode):
    c = .5 * min(s - math.floor(s), math.ceil(s) - s); q = d + 1 - s
    U = [random.randint(0, d) for _ in range(3)]; typ = ['b'] * 3; v = [0.0] * 3
    pbad = random.choice([.02, .1, .3])
    for j in range(3, J):
        t = 'g' if random.random() > pbad else random.choice('bc')
        lo = max(U[j - 2], U[j - 3])
        if t == 'g': u = lo if random.random() < .7 else random.randint(lo, d)
        else: u = random.randint(0, d)
        U.append(u); typ.append(t)
        if t == 'g' and u == U[j - 2]:
            v.append(max(-s, (u - s) + (c if (mode == 'up' or (mode == 'mix' and random.random() < .5)) else -c)))   # always v_j >= -s by (2.3)
        elif t == 'g': v.append(G + q if (mode == 'up' or (mode == 'mix' and random.random() < .5)) else -s)
        else: v.append(random.choice([-s, m - s]))
    return c, q, U, typ, v
worst4 = worst5 = -1e9; viol = 0; n4 = n5 = 0; maxexc = 0; slack61 = -1e9
for trial in range(60000):
    d = random.randint(1, 5); s = random.uniform(0.02, d - .02)
    if abs(s - round(s)) < .02: continue
    m = 40; G = random.choice([3., 8., 20.]); mode = random.choice(['up', 'down', 'mix'])
    c, q, U, typ, v = run(d, s, m, G, 40, mode)
    om = [0.0]
    for x in v: om.append(om[-1] + x)
    j = 3
    while j < 40:
        if typ[j] != 'g': j += 1; continue
        a = j
        while j < 40 and typ[j] == 'g': j += 1
        b = j - 1
        exc = sum(1 for i in range(a, b + 1) if U[i] != U[i - 2]); maxexc = max(maxexc, exc / d)
        if exc > 2 * d: viol += 1
        j0 = next((i for i in range(a, b + 1) if U[i] > s), None)
        if j0 is not None and any(U[i] < s for i in range(j0 + 2, b + 1)): viol += 1
        for i in range(a, (b if j0 is None else j0) + 1):
            w = om[i] - ((G + q + c) * 2 * d - c * (i - a) + om[a]); worst4 = max(worst4, w); n4 += 1
        if j0 is not None and b < 39:
            for i in range(j0, b + 2):
                w = om[i] - ((s + c) * (2 * d + 1) - c * (b + 1 - i) + om[b + 1]); worst5 = max(worst5, w); n5 += 1
print('runs: (5.4) tested %d times, (5.5) %d times; violations of the count 2d or of "U_j > s for j >= j_0+2": %d; largest number of exceptional j / d: %.2f' % (n4, n5, viol, maxexc))
print('largest value of log_R(left/right): (5.4) %.3f, (5.5) %.3f  (must be <= 0)' % (worst4, worst5))
# (6.1): the part beyond L blocks.  eta = G^{-1}: cL eta >= 4d+1, sum_{n>=L} R^{-2cn} (Gamma R^{q+c})^{4d} <= 2 Gamma^{-4d-2} R^{4d(q+c)} if R^c >= 2
bad = 0
for trial in range(20000):
    d = random.randint(1, 8); c = random.uniform(.001, .25); eta = random.uniform(.001, 1); L = math.ceil((4 * d + 1) / (c * eta)); lR = math.log(2) / c * random.uniform(1, 5)
    lhs = (4 * d / eta - 2 * c * L) * lR - math.log(1 - math.exp(-2 * c * lR)); rhs = math.log(2) + (-4 * d - 2) / eta * lR
    bad += lhs > rhs + 1e-9
print('sum beyond L blocks: violations %d of 20000' % bad)
