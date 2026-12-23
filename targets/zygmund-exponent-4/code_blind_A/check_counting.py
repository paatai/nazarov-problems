# Section 6 (Theorem 2): counting of the relevant holes, exact integer arithmetic, one period.
#   mu_j = |I without the holes of scales 1..j|,  m*_j = number of holes of scale j that are not covered by larger holes
#   (6.1) m*_j <= 2 mu_{j-1}/d_j     (6.2) mu_j >= (1-2 rho_j) mu_{j-1}     (6.3) 1+m*_1+...+m*_i <= 3 mu_i/d_i
#   (6.4) |E_i(e)| >= (7/8) mu_i for e = d_{i+1}/6
#   (6.5) if every cell has a hole of length rho_j d_j:  sum rho_j/mu_j <= 4/mu
import random
import bisect
from fractions import Fraction as Fr
random.seed(4)


def union(iv):
    iv = sorted(iv)
    out = []
    for a, b in iv:
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def length(u, lo, hi):
    return sum(max(0, min(b, hi)-max(a, lo)) for a, b in u)


def run(Q, rho, M, mode):
    L = len(rho)
    d = [0]*(L+1)
    d[L] = 7680
    for j in range(L-1, 0, -1):
        d[j] = d[j+1]*Q[j-1]
    I = M*d[1]
    U, mu, S, res = [], [I], 0, []
    worst = dict(a=0.0, b=9.0, c=0.0, d=9.0)
    tele = Fr(0)
    for j in range(1, L+1):
        r = int(rho[j-1]*d[j])
        st = [a for a, b in U]
        new, rel = [], 0
        for k in range(I//d[j]):
            lo, hi = k*d[j], (k+1)*d[j]
            p = lo+random.randrange(d[j]-r+1)
            if mode == 'greedy':                 # place the hole in the free part of a cell that is cut by a larger hole
                q = max(0, bisect.bisect_right(st, hi)-1)
                near = [u for u in U[max(0, q-1):q+2] if u[0] < hi and u[1] > lo]
                if near and near[0][0] > lo:
                    p = max(lo, min(near[0][0]-r, hi-r))
                elif near and near[-1][1] < hi:
                    p = min(hi-r, max(near[-1][1], lo))
            elif mode == 'ends':
                p = lo if k % 2 else hi-r
            q = bisect.bisect_right(st, p)-1
            if not (q >= 0 and U[q][0] <= p and p+r <= U[q][1]):
                rel += 1
            new.append((p, p+r))
        U = union([tuple(u) for u in U]+new)
        S += rel
        m = I-length(U, 0, I)
        worst['a'] = max(worst['a'], rel*d[j]/(2*mu[-1]))
        worst['b'] = min(worst['b'], float(Fr(m, mu[-1])/(1-2*Fr(rho[j-1]))))
        worst['c'] = max(worst['c'], (S+1)*d[j]/(3*m))
        e = (d[j]//Q[j-1])//6 if j < L else 0
        En = union([(a-e, b+e) for a, b in U]+[(-e, e), (I-e, I+e)])
        worst['d'] = min(worst['d'], (I-length(En, 0, I))/m/(7/8))
        tele += Fr(rho[j-1])/Fr(m, I)
        mu.append(m)
    return worst, mu[-1]/I, float(tele*Fr(mu[-1], I))/4


print("columns: A = |I|/mu; (6.1) lhs/rhs <= 1; (6.2) lhs/rhs >= 1; (6.3) lhs/rhs <= 1; (6.4) lhs/rhs >= 1; (6.5) lhs/rhs <= 1")
for Q, rho, M in [([8]*4, [Fr(1, 64)]*5, 4), ([8]*4, [Fr(1, 8)]*5, 4), ([8, 16, 8, 32], [Fr(1, 64), Fr(1, 100), Fr(1, 64), Fr(1, 300), Fr(1, 64)], 5),
                  ([12, 9, 10], [Fr(1, 10)]*4, 6)]:
    for mode in ('random', 'ends', 'greedy'):
        w, m, tel = run(Q, rho, M, mode)
        print(" Q=%-14s rho=%-6s %-7s A=%.3f  %.3f  %.4f  %.3f  %.4f  %.3f" % (Q, max(rho), mode, 1/m, w['a'], w['b'], w['c'], w['d'], tel))
