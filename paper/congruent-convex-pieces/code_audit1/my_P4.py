"""Curated by Paata Ivanisvili
Paper audit 1, check 7: case (P4) of Proposition 5.2.  Every comparison of lengths that the proof uses, as a linear program over ALL pentagons with the
given cyclic order of the angles (closing equations, sides >= 0, perimeter 1).  'max of X' <= 0 means that X > 0 is impossible for sides > 0.
Also: all vertex types with 135 or 165, all half types, all corner types (complete enumeration)."""
import cmath, math, itertools
import numpy as np
from scipy.optimize import linprog
ANG = dict(a=30, b=90, c=120, d=135, e=165); D = math.pi / 180; ok = True
def say(c, *t):
    global ok; ok &= bool(c); print("ok   " if c else "FAILS", *t)
T = lambda tau: ["".join(k * n for k, n in zip("abcde", m)) for m in itertools.product(range(13), repeat=5) if sum(ANG[k] * n for k, n in zip("abcde", m)) == tau]
say(sorted(T(60)) == ["aa"] and sorted(T(180)) == sorted(["aaaaaa", "aaab", "bb", "aac"]), "corner types", T(60), " half types", T(180))
full = [t for t in T(360) if "d" in t or "e" in t]; say(sorted(full) == sorted(["aee", "aade", "bdd", "aaadd"]) and not any("c" in t for t in full), "full types with d or e:", full)
def order(w):
    u = [1]
    for x in w[1:]: u.append(u[-1] * cmath.exp(1j * (180 - ANG[x]) * D))
    ix = {}
    for i in range(5): ix[w[i] + w[(i + 1) % 5]] = ix[w[(i + 1) % 5] + w[i]] = i
    def mx(obj, eq=()):
        """max of a linear form (dict side -> coefficient) subject to extra equations"""
        vec = lambda f: np.array([sum(v for k, v in f.items() if ix[k] == i) for i in range(5)], float)
        A = [[x.real for x in u], [x.imag for x in u], [1.] * 5] + [vec(f) for f in eq]; r = linprog(-vec(obj), A_eq=np.array(A), b_eq=[0., 0., 1.] + [0.] * len(eq), bounds=(0, None), method="highs")
        return None if r.status == 2 else -r.fun
    return mx
neg = lambda v: v is None or v <= 1e-9
for w, x in (("abdec", "e"), ("abedc", "d")):
    m = order(w); say(neg(m({"c" + x: 1, "ca": -1})) and neg(m({"c" + x: 1, "ab": -1})), w, ": |ca| > |c%s| and |ab| > |c%s|" % (x, x))
m = order("abecd"); say(all(neg(m(f)) for f in ({"ec": 1, "da": -1}, {"ec": 1, "ab": -1}, {"cd": 1, "ab": -1})), "abecd : |da| > |ec|, |ab| > |ec|, |ab| > |cd|")
m = order("abdce"); say(neg(m({"dc": 1, "ab": -1})), "abdce : |ab| > |dc|, so the side of X' along cd is not ab"); say(neg(m({"ea": 1, "ab": -1}, [{"ea": 1, "dc": -1}])), "abdce : if |ea| = |dc|, then |ab| > |ea|")
m = order("abcde"); say(neg(m({"de": 1, "ab": -1}, [{"ea": 1, "de": -1}])), "abcde : if |ea| = |de|, then |ab| > |de|")
m = order("abced"); say(neg(m({"ed": 1, "ab": -1})), "abced : |ab| > |ed|")
print("ALL OK" if ok else "SOMETHING FAILS")
