# Curated by Paata Ivanisvili
# Exponent count of Theorem H6 (N055), exact rational linear programs (vertex enumeration).
# Variables (powers of T): al = log a, tau = log t, l = log lambda, tau2 = log t_2, h1 = log of max(1,t^2/T), g = log M.
# Limits of all small parameters are set to 0. The inequalities are the ones PROVED in Section 7; the minimum of g is compared
# with s/2+3/(s^2-7).
from fractions import Fraction as F
from itertools import combinations
def solve(A, b):
    n = len(A); M = [row[:]+[x] for row, x in zip(A, b)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return None
        M[c], M[p] = M[p], M[c]; pv = M[c][c]; M[c] = [x/pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x-f*y for x, y in zip(M[r], M[c])]
    return [M[r][n] for r in range(n)]
def lp(obj, cons, n):   # minimize obj.x subject to rows (coef, rhs): coef.x >= rhs
    best = None
    for S in combinations(cons, n):
        x = solve([list(map(F, c)) for c, _ in S], [F(r) for _, r in S])
        if x is None: continue
        if all(sum(F(ci)*xi for ci, xi in zip(c, x)) >= F(r) for c, r in cons):
            v = sum(F(o)*xi for o, xi in zip(obj, x))
            if best is None or v < best[0]: best = (v, x)
    return best
def regimeD(s, case):
    # x = (al,tau); t3 = ((s+1)tau+1)/(s+2); alpha = al+2 t3-1; g = al+(s+1)tau; a <= 1/T; 0 <= tau <= 1
    t3 = (F(0), F(s+1, s+2)); t3c = F(1, s+2)
    cons = [((-1, 0), 1), ((0, 1), 0), ((0, -1), -1), ((1, 0), -s-2)]
    if case == "h1=t^2/T": cons.append(((0, 2), 1)); h = (F(0), F(2)); hc = F(-1)
    else: cons.append(((0, -2), -1)); h = (F(0), F(0)); hc = F(0)
    # (7.2): alpha + t3 + ((s-5)/2) h1 >= 0
    c = (F(1)+3*t3[0]+F(s-5, 2)*h[0], 3*t3[1]+F(s-5, 2)*h[1]); r = -(3*t3c-1+F(s-5, 2)*hc)
    cons.append((c, r))
    return lp((1, s+1), cons, 2)
def regimeF(s, case, caseA=False):
    # x = (al,l,tau2), l <= 0; (s+1)tau = (s+1)tau2+l; l+1 >= tau2; g = al+l+(s+1)tau2
    cons = [((-1, 0, 0), 1), ((0, -1, 0), 0), ((0, 1, -1), -1), ((0, 0, 1), 0), ((1, 0, 0), -s-2), ((0, 1, 0), -3)]
    if caseA: cons.append(((0, 1, 0), 0))
    tau = (F(0), F(1, s+1), F(1))
    if case == "h1=t^2/T": cons.append((tuple(2*x for x in tau), 1)); h = tuple(2*x for x in tau); hc = F(-1)
    else: cons.append((tuple(-2*x for x in tau), -1)); h = (F(0),)*3; hc = F(0)
    # (7.3): al+3 tau2-1+((s-5)/2)h1 >= 0
    c = (F(1)+F(s-5, 2)*h[0], F(s-5, 2)*h[1], F(3)+F(s-5, 2)*h[2]); cons.append((c, 1-F(s-5, 2)*hc))
    return lp((1, 1, s+1), cons, 3)
print("s | target s/2+3/(s^2-7) | D, h1=t^2/T | D, h1=1 | F, h1=t^2/T | F, h1=1 | F, case (A)")
for s in list(range(5, 21))+[25, 30, 50, 100]:
    tg = F(s, 2)+F(3, s*s-7); r = [regimeD(s, "h1=t^2/T"), regimeD(s, "h1=1"), regimeF(s, "h1=t^2/T"), regimeF(s, "h1=1"), regimeF(s, "h1=t^2/T", True)]
    print(s, "|", tg, "= %.5f" % float(tg), "|", " | ".join("empty" if x is None else "%s (%.5f)%s" % (x[0], float(x[0]), " =" if x[0] == tg else "") for x in r))
s = 6; print("extremal point s = 6, regime D: (log a, log t) =", regimeD(6, "h1=t^2/T")[1], " regime F: (log a, log lambda, log t_2) =", regimeF(6, "h1=t^2/T")[1])
