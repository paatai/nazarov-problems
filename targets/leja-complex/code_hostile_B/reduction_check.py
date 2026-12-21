"""Hostile audit B, check of Lemma C-B1 (constructor_B.md section 3):  I_1(y^(L)) >= 3^{-L} prod_i g(N_i).

For each switching sequence n we form the target map t(j) = n_{l+1} for n_l <= j < n_{l+1} and test, with
c_j = |y_{t(j)} - y_j| / 3^i for j in ring i:
  (a) identity (2):  log R_n = log(|y_{t(0)}| / 3^{L+1}) + sum_i sum_{j in ring i} log c_j   (direct evaluation);
  (b) escapes (t(j) beyond ring i) form a nonempty suffix of ring i;
  (c) the internal points of ring i are grouped by target; every group is a run of consecutive offsets ending
      just before its target, and its product of c_j equals P_len(alpha) (Sudler) -- this includes the first
      group of a ring, whose block [n_l, n_{l+1}) may start in an earlier ring or at y_0 (straddling block);
  (d) the group lengths form a composition of N_i - e_i;
  (e) every escape has c_j >= 2;
  (f) sum_{j in ring i} log c_j >= log f(N_i - e_i) + e_i log 2 >= log g(N_i).
Switching sequences tested: random ones of several densities, ones whose switch points avoid whole rings (so
blocks straddle 2..L rings), per-ring Zeckendorf ones, and the DP optimum.  Then the table exact vs bound.
"""
import sys
import math
import numpy as np
from common import (configuration, log_sudler_table, log_f_table, log_g, log_itau_blockdp, log_R, PF, zeck)

TOL = 1e-9


def analyse(y, n, blocks, L, logP, lf):
    q = len(y) - 1
    t = np.empty(q, dtype=np.int64)
    for l in range(len(n) - 1):
        t[n[l]:n[l + 1]] = n[l + 1]
    stats = {"straddle": 0, "multi": 0}
    total = math.log(abs(y[t[0]])) - (L + 1) * math.log(3.0)
    assert math.log(abs(y[t[0]])) >= math.log(3.0) - TOL            # j = 0 term, fact (a)
    ring_of = np.zeros(q + 1, dtype=np.int64)                        # 0 for y_0, L+1 for y_q
    for i, (s, e) in enumerate(blocks, start=1):
        ring_of[s:e] = i
    ring_of[q] = L + 1
    for i, (s, e) in enumerate(blocks, start=1):
        r = 3.0 ** i
        idx = np.arange(s, e)
        logc = np.log(np.abs(y[t[idx]] - y[idx]) / r)
        total += float(np.sum(logc))
        esc = t[idx] >= e
        ne = int(esc.sum())
        assert ne >= 1 and np.all(esc[len(idx) - ne:]) and not np.any(esc[:len(idx) - ne]), "escapes not a suffix"
        assert np.all(logc[esc] >= math.log(2.0) - TOL), "escape cost < 2"
        internal = idx[~esc]
        comp = []
        for target in np.unique(t[internal]):
            grp = internal[t[internal] == target]
            assert np.all(np.diff(grp) == 1) and grp[-1] == target - 1, "group not a run ending before target"
            ell = len(grp)
            comp.append(ell)
            lc = float(np.sum(np.log(np.abs(y[target] - y[grp]) / r)))
            assert abs(lc - logP[ell]) < 1e-8 * max(1.0, abs(logP[ell])), "internal block is not a Sudler product"
            first_of_block = max(p for p in n if p < target)
            if first_of_block < s:
                stats["straddle"] += 1
                if ring_of[first_of_block] < i - 1:
                    stats["multi"] += 1
        assert sum(comp) == (e - s) - ne
        ring_sum = float(np.sum(logc))
        assert ring_sum >= lf[(e - s) - ne] + ne * math.log(2.0) - 1e-8
        assert ring_sum >= log_g(e - s, lf) - 1e-8
    direct = log_R(y, n)
    assert abs(direct - total) < 1e-8 * max(1.0, abs(direct)), "identity (2) fails"
    return direct, stats


def zeckendorf_parts(M):
    fs = [1, 2]
    while fs[-1] <= M:
        fs.append(fs[-1] + fs[-2])
    parts = []
    for f in reversed(fs):
        if f <= M:
            parts.append(f)
            M -= f
    return parts


if __name__ == "__main__":
    Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    rng = np.random.default_rng(20261220)
    y_all = {}
    print("(A) adversarial switching sequences (identity (2) + per-ring bounds), L = 1..6")
    for L in range(1, 7):
        y, ms, Ns, blocks = configuration(L)
        q = len(y) - 1
        logP = log_sudler_table(max(Ns))
        lf = log_f_table(max(Ns), logP)
        ntest, nstr, nmulti, worst_margin = 0, 0, 0, np.inf
        seqs = []
        for dens in (0.002, 0.01, 0.05, 0.2, 0.5, 0.9):
            for _ in range(40):
                inner = np.nonzero(rng.random(q - 1) < dens)[0] + 1
                seqs.append([0] + inner.tolist() + [q])
        for _ in range(60):                                   # switch points only inside a random subset of rings
            keep = rng.random(L) < 0.4
            pts = []
            for i, (s, e) in enumerate(blocks, start=1):
                if keep[i - 1]:
                    pts += (np.nonzero(rng.random(e - s) < 0.3)[0] + s).tolist()
            seqs.append([0] + sorted(set(pts) - {0, q}) + [q])
        for _ in range(20):                                   # Zeckendorf blocks for N_i - e_i, random e_i
            pts = []
            for i, (s, e) in enumerate(blocks, start=1):
                N = e - s
                ei = int(rng.integers(1, min(N, 4) + 1))
                off = 0
                for part in zeckendorf_parts(N - ei)[::-1]:
                    off += part
                    pts.append(s + off)          # reference at ring offset 'off' closes a block of length 'part'
            seqs.append([0] + sorted(set(pts) - {0, q}) + [q])
        val_opt, path = log_itau_blockdp(y, return_path=True)
        seqs.append(path)
        lb = -L * math.log(3.0) + sum(log_g(N, lf) for N in Ns)
        for n in seqs:
            v, st = analyse(y, n, blocks, L, logP, lf)
            ntest += 1
            nstr += st["straddle"]
            nmulti += st["multi"]
            worst_margin = min(worst_margin, v - lb)
        print("  L=%d q=%4d: %4d sequences OK; straddling blocks seen: %5d (of which spanning >=3 rings: %4d); "
              "min over tests of log R_n - bound = %.4f" % (L, q, ntest, nstr, nmulti, worst_margin))
    print()
    print("(B) exact log I_1 vs the reduction bound  -L log3 + sum_i log g(N_i)")
    print("   L       q   exact log I_1   reduction LB      gap   e_i of the DP optimum")
    for L in range(1, Lmax + 1):
        y, ms, Ns, blocks = configuration(L)
        logP = log_sudler_table(max(Ns))
        lf = log_f_table(max(Ns), logP)
        v, path = log_itau_blockdp(y, return_path=True)
        lb = -L * math.log(3.0) + sum(log_g(N, lf) for N in Ns)
        q = len(y) - 1
        t = np.empty(q, dtype=np.int64)
        for l in range(len(path) - 1):
            t[path[l]:path[l + 1]] = path[l + 1]
        es = [int(np.sum(t[s:e] >= e)) for (s, e) in blocks]
        print("  %2d  %6d  %13.4f  %13.4f  %8.4f   %s" % (L, q, v, lb, v - lb, es), flush=True)
        assert v >= lb - 1e-9
