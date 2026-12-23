# Curated by Paata Ivanisvili
# Independent mechanical check of the local arguments at a corner of the triangle (Section 2 and 3.3).
# The side lengths are unknown; every branch is a system of linear equations and strict inequalities for them (closing
# condition included), tested by a linear program (floating point, margin 1e-7).
# Event: a ray from a vertex with a piece on its right and a piece on its left; the two sides on the ray have (remaining)
# lengths X, Y.  Branches: X < Y, X > Y, X = Y; then all fillings of the open angle at the new vertex by corners.
# Constraints that the program ignores (overlaps, several events at one vertex, the boundary as a barrier) can only leave
# more branches alive.  So "all branches die" proves (numerically) that the order is impossible for every n.
import sys, math, random
import numpy as np
from scipy.optimize import linprog

EPS = 1e-9


class Search:
    def __init__(self, ang, budget, maxnodes=200000):
        self.a, self.k = list(ang), len(ang)
        k = self.k
        d = [0.0]
        for j in range(1, k):
            d.append(d[-1] + 180 - self.a[j])
        self.eq = [[math.cos(math.radians(x)) for x in d], [math.sin(math.radians(x)) for x in d]]
        self.budget, self.maxnodes, self.nodes = budget, maxnodes, 0
        self.memo = {}
        self.alive = []

    # corner j has the sides j-1 and j; o = +1 direct, -1 reflected.  Seen from the vertex, counterclockwise:
    # right ray first, then left ray.  direct: right = side j, left = side j-1.
    def right(self, j, o):
        return j if o == 1 else (j - 1) % self.k

    def left(self, j, o):
        return (j - 1) % self.k if o == 1 else j

    def other_corner(self, j, side):
        """the other end of the side that starts at corner j"""
        return (j + 1) % self.k if side == j else (j - 1) % self.k

    def unit(self, side):
        v = np.zeros(self.k)
        v[side] = 1
        return v

    def fillings(self, rest):
        """ordered lists of (corner, orientation) with angle sum rest"""
        key = round(rest, 6)
        if key in self.memo:
            return self.memo[key]
        out = []
        if abs(rest) < 1e-7:
            out = [()]
        elif rest > 0:
            for j in range(self.k):
                if self.a[j] <= rest + 1e-7:
                    for tail in self.fillings(rest - self.a[j]):
                        for o in (1, -1):
                            out.append(((j, o),) + tail)
        self.memo[key] = out
        return out

    def feasible(self, eqs, ins):
        k = self.k
        # maximise t: s_j >= t, forms >= t, sum s = 1
        A_eq = [row + [0] for row in self.eq] + [list(e) + [0] for e in eqs] + [[1] * k + [0]]
        b_eq = [0] * (len(A_eq) - 1) + [1]
        A_ub = [[-x for x in f] + [1] for f in ins] + [[-(i == j) for i in range(k)] + [1] for j in range(k)]
        r = linprog([0] * k + [-1], A_ub=A_ub, b_ub=[0] * len(A_ub), A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * k + [(None, 1)], method='highs')
        return r.status == 0 and -r.fun > 1e-7

    def chain(self, seq, first=None, last=None):
        """events between consecutive corners of a fan.  first/last: (length form, corner, orientation-aware end data) of the
        bounding sides on the right of the first and on the left of the last corner."""
        ev = []
        prev = first
        for (j, o) in seq:
            s = self.right(j, o)
            cur = (self.unit(s), self.other_corner(j, s), o)
            if prev is not None:
                ev.append(('ray', prev, cur))
            s = self.left(j, o)
            prev = (self.unit(s), self.other_corner(j, s), o)
        if last is not None:
            ev.append(('ray', prev, last))
        return ev

    # a side description is (length form, corner at its far end, orientation of the piece)
    def next_right(self, side):
        """piece on the right of the ray, at its far end: its next side, on the left ray of its corner there"""
        f, j, o = side
        s = self.left(j, o)
        return (self.unit(s), self.other_corner(j, s), o)

    def next_left(self, side):
        f, j, o = side
        s = self.right(j, o)
        return (self.unit(s), self.other_corner(j, s), o)

    def expand(self, ev):
        """list of (new equations, new inequalities, new events, text)"""
        out = []
        if ev[0] == 'ray':
            R, L = ev[1], ev[2]
            aR, aL = self.a[R[1]], self.a[L[1]]
            # the right side ends first: fan on the right: R's corner, new corners, last one along the line
            for seq in self.fillings(180 - aR):
                if not seq:
                    continue
                e = self.chain(seq, first=self.next_right(R))
                j, o = seq[-1]
                s = self.left(j, o)
                e.append(('ray', (self.unit(s), self.other_corner(j, s), o), (L[0] - R[0], L[1], L[2])))
                out.append(([], [L[0] - R[0]], e, 'R<L %s' % (seq,)))
            for seq in self.fillings(180 - aL):
                if not seq:
                    continue
                e = self.chain(seq, last=self.next_left(L))
                j, o = seq[0]
                s = self.right(j, o)
                e.append(('ray', (R[0] - L[0], R[1], R[2]), (self.unit(s), self.other_corner(j, s), o)))
                out.append(([], [R[0] - L[0]], e, 'R>L %s' % (seq,)))
            for seq in self.fillings(360 - aR - aL):
                e = self.chain(seq, first=self.next_right(R), last=self.next_left(L)) if seq else [('ray', self.next_right(R), self.next_left(L))]
                out.append(([R[0] - L[0]], [], e, 'R=L full %s' % (seq,)))
            if aR + aL <= 180 + 1e-7:
                for seq in self.fillings(180 - aR - aL):
                    for cut in range(len(seq) + 1):
                        e = []
                        if cut:
                            e += self.chain(seq[:cut], first=self.next_right(R))
                        if cut < len(seq):
                            e += self.chain(seq[cut:], last=self.next_left(L))
                        out.append(([R[0] - L[0]], [], e, 'R=L half %s|%s' % (seq[:cut], seq[cut:])))
        elif ev[0] == 'bndL':             # piece on the left of a side of the triangle that runs forward
            L = ev[1]
            for total in (180, 60):
                if self.a[L[1]] > total + 1e-7:
                    continue
                for seq in self.fillings(total - self.a[L[1]]):
                    if total == 180:
                        e = self.chain(seq, last=self.next_left(L)) if seq else []
                        if seq:
                            j, o = seq[0]
                            s = self.right(j, o)
                            e.append(('bndL', (self.unit(s), self.other_corner(j, s), o)))
                    else:
                        e = self.chain(seq, last=self.next_left(L)) if seq else []
                    out.append(([], [], e, 'bnd%d %s' % (total, seq)))
        else:                             # 'bndR': mirror image
            R = ev[1]
            for total in (180, 60):
                if self.a[R[1]] > total + 1e-7:
                    continue
                for seq in self.fillings(total - self.a[R[1]]):
                    e = self.chain(seq, first=self.next_right(R)) if seq else []
                    if total == 180 and seq:
                        j, o = seq[-1]
                        s = self.left(j, o)
                        e.append(('bndR', (self.unit(s), self.other_corner(j, s), o)))
                    out.append(([], [], e, 'bnd%d %s' % (total, seq)))
        return out

    def run(self):
        """start with all fillings of a corner of the triangle"""
        for seq in self.fillings(60):
            e = self.chain(seq)
            j, o = seq[0]
            s = self.right(j, o)
            e.append(('bndL', (self.unit(s), self.other_corner(j, s), o)))
            j, o = seq[-1]
            s = self.left(j, o)
            e.append(('bndR', (self.unit(s), self.other_corner(j, s), o)))
            self.rec([], [], e, 0, ['start %s' % (seq,)])
            if self.alive and self.stop:
                return False
        return not self.alive

    stop = True

    def rec(self, eqs, ins, events, used, log):
        self.nodes += 1
        if self.nodes > self.maxnodes:
            self.alive.append(('node limit', eqs, ins, log))
            return
        if self.alive and self.stop:
            return
        # choose the event with the fewest feasible branches
        best = None
        for i, ev in enumerate(events):
            br = []
            for b in self.expand(ev):
                if self.feasible(eqs + b[0], ins + b[1]):
                    br.append(b)
                    if best is not None and len(br) >= len(best[1]):
                        break
            else:
                best = (i, br)
                if not br:
                    return                # dead
        if used >= self.budget or best is None:
            self.alive.append(('alive', eqs, ins, log))
            return
        i, br = best
        rest = events[:i] + events[i + 1:]
        for b in br:
            self.rec(eqs + b[0], ins + b[1], rest + b[2], used + 1, log + [b[3]])


def test(name, ang, budget, maxnodes=4000):
    S = Search(ang, budget, maxnodes)
    dead = S.run()
    print('%-28s %-42s %s (nodes %d)' % (name, tuple(round(x, 3) for x in ang), 'ALL BRANCHES DIE' if dead else 'alive: ' + S.alive[0][0], S.nodes), flush=True)
    return dead, S


if __name__ == '__main__':
    import itertools
    print('pentagons 30, 90, 120, 135, 165: all 12 cyclic orders')
    n = 0
    for perm in itertools.permutations((90, 120, 135, 165)):
        if perm[0] < perm[-1]:
            n += test('', (30,) + perm, 6)[0]
    print('orders in which all branches die:', n, 'of 12')
