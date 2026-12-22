"""Exact dynamic programming check of the stopped-walk scheme of Section 4 (toy model).

A state is (gadget, node j, move number n); the node is at distance delta=L*2^-n*r^-j from the
absorption value a, on the side sigma. At a node: toward (prob 1-pi) j->j+1, away (prob pi) j->j-1,
away from j=0 = exit: a_new = current W, sigma -> -sigma, j=0. Every move n->n+1. Stop when delta<=1.
(A,g): in a run A += g*dW; at a node toward: g- = A/(W-a), away: g+ = (g-(1-pi) g-)/pi.
We compute sup over all birth states of E|g_end|^s + E|A_end|^s, with L=2^N.
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

def run(N, s, nu):
    pi = 2.0**(-nu); lr = nu + 2                # r = 2^lr = 4/pi
    logd = lambda j, n: N - n - lr*j            # log2(delta)
    @lru_cache(None)
    def killed(j, n):
        """state sitting at node (j,n) with h=0, g=1 (A = W-a = sigma*delta)"""
        ld = logd(j, n)
        if ld <= 0: return 1.0 + 2.0**(ld*s)    # stop: |g|^s+|A|^s
        t = killed(j+1, n+1)
        if j >= 1: aw = killed(j-1, n+1)
        else:      aw = enter(1.0, 1.0, n+1, 2.0**ld)   # exit: A = sigma*delta, sigma_new=-sigma
        return (1-pi)*t + pi*aw
    def enter(A, g, n, A_scale):
        """entrance of a new gadget at W=a. A is measured in units A_scale and signed by the OLD sigma,
        i.e. true A = sigma_old*A*A_scale; the new sigma is -sigma_old. run to the start node."""
        ld = N - n; delta = 2.0**ld
        y = -A*A_scale/delta                    # y = sigma_new*A/delta
        a1 = y + g                              # sigma_new*A/delta at the start node
        return start(a1, g, n)
    def start(a1, g, n):
        """at start node j=0, A = sigma*delta*a1 (loop over consecutive direct exits)"""
        tot = 0.0; c = pi**(1.0/s)              # the weight pi is absorbed in the vector (a1,g)
        while True:
            ld = N - n; delta = 2.0**ld
            if ld <= 0:
                return tot + abs(g)**s + abs(a1*delta)**s
            gm = a1; gp = (g-(1-pi)*gm)/pi
            tot += (1-pi)*abs(gm)**s*killed(1, n+1)
            # exit: A=sigma*delta*a1 -> new gadget with sigma'=-sigma, delta'=delta/2
            n += 1
            a1, g = c*(-2*a1 + gp), c*gp
    best = 0.0; arg = None
    # births: in a run towards node (j,n), W_P-a = sigma*x*delta with x in the range allowed, A=A0, g=1
    for n in range(0, N+1):
        for j in range(0, n+1):
            ld = logd(j, n)
            if ld < -lr-1: continue
            xs = [0, .25, .5, .75, 1.0]
            if j >= 1: xs += [1+(2*2**lr-1)*k/6 for k in range(1, 7)]   # came from the outer node
            for x in xs:
                for A0 in (-1.0, 0.0, 1.0):
                    delta = 2.0**ld
                    # arrive: A = A0 + sigma*(1-x)*delta (take sigma=1), g=1
                    A = A0 + (1-x)*delta; g = 1.0
                    if ld <= 0: val = abs(g)**s + abs(A)**s
                    else:
                        val = 0.0; c = pi**(1.0/s); jj, nn, a1 = j, n, A/delta
                        while True:
                            l2 = logd(jj, nn)
                            if l2 <= 0: val += abs(g)**s + abs(a1*2.0**l2)**s; break
                            if jj == 0: val += start(a1, g, nn); break
                            gm = a1; gp = (g-(1-pi)*gm)/pi
                            val += (1-pi)*abs(gm)**s*killed(jj+1, nn+1)
                            # away: move to node jj-1, distance grows by r/2 on the same side
                            d0 = 2.0**l2; d1 = 2.0**logd(jj-1, nn+1)
                            a1 = c*(a1*d0 + gp*(d1-d0))/d1; g = c*gp; jj -= 1; nn += 1
                    if val > best: best, arg = val, (j, n, x, A0)
    return best, arg

if __name__ == "__main__":
    for s, nu in [(1.1, 5), (1.2, 6), (1.5, 12), (1.7, 20), (1.8, 30)]:
        print("s=%.2f pi=2^-%d" % (s, nu), [(N, round(run(N, s, nu)[0], 3)) for N in (10, 20, 40, 80, 120)], flush=True)
    print("control, s>=2 must blow up:")
    for s, nu in [(2.0, 6), (2.2, 6)]:
        print("s=%.2f pi=2^-%d" % (s, nu), [(N, "%.3g" % run(N, s, nu)[0]) for N in (10, 20, 40, 80, 120)], flush=True)
