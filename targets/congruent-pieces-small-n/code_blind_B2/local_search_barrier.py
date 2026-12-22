# Curated by Paata Ivanisvili
# Extension of local_search.py: the program remembers which corners of which pieces lie on the boundary of the triangle.
# A ray that ends there cannot be continued (Lemma 1 (b)).  Extra inequalities (a bound for the length of a chain of equal
# sides) can be given.  Used for the pentagons (60,90,120,150,120) and (60,90,150,120,120).
import itertools
import numpy as np
from local_search import Search


class Barrier(Search):
    """side description: (length form, corner at the far end, orientation, piece id)"""
    counter = 0
    follow = False      # False: only the first vertex on each side of the triangle is used (fewer constraints, still sound)

    limit = 3000        # events with more branches than this are ignored (sound)

    def count(self, rest):
        if not hasattr(self, 'cnt'):
            self.cnt = {}
        key = round(rest, 6)
        if key not in self.cnt:
            self.cnt[key] = 1 if abs(rest) < 1e-7 else sum(2 * self.count(rest - a) for a in self.a if a <= rest + 1e-7)
        return self.cnt[key]

    def size(self, ev):
        """about the number of branches"""
        if ev[0] != 'ray':
            return self.count(180 - self.a[ev[1][1]])
        x, y = self.a[ev[1][1]], self.a[ev[2][1]]
        return self.count(180 - x) + self.count(180 - y) + self.count(360 - x - y) + (10 * self.count(180 - x - y) if x + y <= 180 else 0)

    def new(self):
        Barrier.counter += 1
        return Barrier.counter

    def chain(self, seq, first=None, last=None, ids=None):
        ev, prev = [], first
        ids = ids or [self.new() for _ in seq]
        for (j, o), q in zip(seq, ids):
            s = self.right(j, o)
            if prev is not None:
                ev.append(('ray', prev, (self.unit(s), self.other_corner(j, s), o, q)))
            s = self.left(j, o)
            prev = (self.unit(s), self.other_corner(j, s), o, q)
        if last is not None:
            ev.append(('ray', prev, last))
        return ev, ids

    def next_right(self, side):
        f, j, o, q = side
        s = self.left(j, o)
        return (self.unit(s), self.other_corner(j, s), o, q)

    def next_left(self, side):
        f, j, o, q = side
        s = self.right(j, o)
        return (self.unit(s), self.other_corner(j, s), o, q)

    def side(self, j, o, q, which):
        s = self.right(j, o) if which == 'r' else self.left(j, o)
        return (self.unit(s), self.other_corner(j, s), o, q)

    def expand(self, ev, bd):
        out = []                                   # (eqs, ineqs, events, new boundary corners, text)
        if ev[0] == 'ray':
            R, L = ev[1], ev[2]
            aR, aL = self.a[R[1]], self.a[L[1]]
            stopR, stopL = (R[3], R[1]) in bd, (L[3], L[1]) in bd
            if not stopR:
                for seq in self.fillings(180 - aR):
                    if seq:
                        e, ids = self.chain(seq, first=self.next_right(R))
                        e.append(('ray', self.side(*seq[-1], ids[-1], 'l'), (L[0] - R[0],) + L[1:]))
                        out.append(([], [L[0] - R[0]], e, (), 'R<L %s' % (seq,)))
            if not stopL:
                for seq in self.fillings(180 - aL):
                    if seq:
                        e, ids = self.chain(seq, last=self.next_left(L))
                        e.append(('ray', (R[0] - L[0],) + R[1:], self.side(*seq[0], ids[0], 'r')))
                        out.append(([], [R[0] - L[0]], e, (), 'R>L %s' % (seq,)))
            if stopR or stopL:
                # the common end lies on the boundary: angle sum 180 (or 60 at a corner of the triangle), nothing else is used
                if aR + aL <= 180 + 1e-7:
                    out.append(([R[0] - L[0]], [], [], ((R[3], R[1]), (L[3], L[1])), 'R=L on the boundary'))
                return out
            for seq in self.fillings(360 - aR - aL):
                if seq:
                    e, ids = self.chain(seq, first=self.next_right(R), last=self.next_left(L))
                else:
                    e = [('ray', self.next_right(R), self.next_left(L))]
                out.append(([R[0] - L[0]], [], e, (), 'R=L full %s' % (seq,)))
            if aR + aL <= 180 + 1e-7:
                for seq in self.fillings(180 - aR - aL):
                    for cut in range(len(seq) + 1):
                        e = []
                        if cut:
                            e += self.chain(seq[:cut], first=self.next_right(R))[0]
                        if cut < len(seq):
                            e += self.chain(seq[cut:], last=self.next_left(L))[0]
                        out.append(([R[0] - L[0]], [], e, (), 'R=L half %s|%s' % (seq[:cut], seq[cut:])))
            return out
        S = ev[1]
        for total in (180, 60):
            if self.a[S[1]] > total + 1e-7:
                continue
            for seq in self.fillings(total - self.a[S[1]]):
                e, new = [], [(S[3], S[1])]
                if seq:
                    if ev[0] == 'bndL':
                        e, ids = self.chain(seq, last=self.next_left(S))
                        nxt = self.side(*seq[0], ids[0], 'r')
                    else:
                        e, ids = self.chain(seq, first=self.next_right(S))
                        nxt = self.side(*seq[-1], ids[-1], 'l')
                    new += [(q, j) for q, (j, o) in zip(ids, seq)]
                    if total == 180:
                        if self.follow:
                            e.append((ev[0], nxt))
                        new.append((nxt[3], nxt[1]))      # the next side lies on the boundary, so its far end does
                out.append(([], [], e, tuple(new), 'bnd%d %s' % (total, seq)))
        return out

    def run(self, extra=()):
        for seq in self.fillings(60):
            e, ids = self.chain(seq)
            r, l = self.side(*seq[0], ids[0], 'r'), self.side(*seq[-1], ids[-1], 'l')
            e += [('bndL', r), ('bndR', l)]
            bd = frozenset([(r[3], r[1]), (l[3], l[1])] + [(q, j) for q, (j, o) in zip(ids, seq)])
            self.rec([], [np.array(x, float) for x in extra], e, 0, ['start %s' % (seq,)], bd)
            if self.alive:
                return False
        return True

    def rec(self, eqs, ins, events, used, log, bd):
        self.nodes += 1
        if self.nodes > self.maxnodes:
            self.alive.append(('node limit', eqs, ins, log))
            return
        if self.alive:
            return
        best = None
        for i in sorted(range(len(events)), key=lambda m: self.size(events[m])):       # small events first
            ev, z = events[i], self.size(events[i])
            if z > self.limit or (z > 300 and best is not None and len(best[1]) <= 2):
                break
            br = []
            for b in self.expand(ev, bd):
                if self.feasible(eqs + b[0], ins + b[1]):
                    br.append(b)
                    if best is not None and len(br) >= len(best[1]):
                        break
            else:
                best = (i, br)
                if not br:
                    return
        if used >= self.budget or best is None:
            self.alive.append(('alive', eqs, ins, log))
            return
        i, br = best
        for b in br:
            self.rec(eqs + b[0], ins + b[1], events[:i] + events[i + 1:] + b[2], used + 1, log + [b[4]], bd | set(b[3]))


def go(name, ang, budget, extra=(), maxnodes=6000, limit=3000):
    S = Barrier(ang, budget, maxnodes)
    S.limit = limit
    dead = S.run(extra)
    print('%-52s %-26s budget %2d: %s (nodes %d)' % (name, tuple(ang), budget, 'ALL BRANCHES DIE' if dead else S.alive[0][0], S.nodes), flush=True)
    return dead, S


if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'control':
        for ang in ((60, 90, 120, 90), (60, 60, 120, 120), (60, 60, 60), (30, 60, 90), (60, 70, 120, 110)):
            go('control (must stay alive)', ang, 12)
    # sides a, b, c, d, e = s1, ..., s5; the bound for d limits the length of the chain of sides e along the side d
    if sys.argv[1] == 'P2':
        for m in (1.5, 2.5, 3.5):
            go('(60,90,120,150,120) with d < %.1f e' % m, (60, 90, 120, 150, 120), 14, extra=[(0, 0, 0, -1, m)], maxnodes=3000)
    if sys.argv[1] == 'P3':
        for m in (1.5, 2.5, 3.5):
            go('(60,90,150,120,120) with d < %.1f e' % m, (60, 90, 150, 120, 120), 22, extra=[(0, 0, 0, -1, m)], maxnodes=6000)
    if sys.argv[1] == 'Q':
        go('(30,45,120,165) with |ae| > |ec|', (30, 45, 120, 165), 8, extra=[(0, 0, -1, 1)], maxnodes=3000)
        go('(30,45,120,165) with |ae| < |ec|', (30, 45, 120, 165), 8, extra=[(0, 0, 1, -1)], maxnodes=3000)
        go('(30,45,120,165) without condition', (30, 45, 120, 165), 8, maxnodes=3000)
        go('(30,45,165,120)', (30, 45, 165, 120), 9, maxnodes=3000)
