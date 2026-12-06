"""Brute-force check of the two explicit configurations of constructor_A.md §4 (d = 2, weights in {0,1}).
E1: DKNPS's box surgery (pi ∩ B and y* -> 1, rest of B -> 0) destroys the maximality of pi.
E2: the neutralising surgery (y, y* -> 0, corridor -> 1, rest of B -> 0) keeps pi maximal, makes y a bifurcation,
    and creates an omega'-maximal path that avoids y and y* and is shorter than pi "at the far end".
Run: python3 check_examples.py"""


def saws(n):
    out = []
    path = [(0, 0)]
    seen = {(0, 0)}

    def rec():
        if len(path) == n + 1:
            out.append(tuple(path))
            return
        x, y = path[-1]
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + d[0], y + d[1])
            if q not in seen:
                seen.add(q); path.append(q)
                rec()
                path.pop(); seen.discard(q)

    rec()
    return out


def weight(p, w):
    return sum(w.get(z, 0) for z in p)


def report(name, n, w, pi, extra):
    allp = saws(n)
    m = max(weight(p, w) for p in allp)
    mx = [p for p in allp if weight(p, w) == m]
    print(f"{name}: M_{n} = {m}, |Pi_max| = {len(mx)}, pi maximal: {pi in mx}")
    for label, p in extra:
        print(f"   {label}: weight {weight(p, w)}, in Pi_max: {p in mx}")
    return mx


def box(c, r):
    return {(c[0] + i, c[1] + j) for i in range(-r, r + 1) for j in range(-r, r + 1)}


# ---------- E1 ----------
n = 8
pi = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2))
w = {z: 1 for z in pi[:7]}                      # ones on pi_0..pi_6, zeros elsewhere
y, ystar = (3, 0), (2, 1)                        # turn y = pi_3, y* = pi_2 + pi_4 - pi_3
report("E1 omega ", n, w, pi, [])
B = box(y, 1)
w1 = dict(w)
for z in B:
    w1[z] = 1 if (z in pi or z == ystar) else 0  # DKNPS surgery
sigma = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (2, 1), (2, 2), (3, 2), (4, 2))
report("E1 omega'", n, w1, pi, [("pi", pi), ("sigma (visits y and y*)", sigma)])

# ---------- E2 ----------
n = 10
pi = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7))
w = {z: 1 for z in [(0, 0), (1, 0), (2, 0), (3, 0), (3, 2), (3, 3)]}   # (3,1) and pi_7..pi_10 are 0
y, ystar = (3, 0), (2, 1)
report("E2 omega ", n, w, pi, [])
B = box(y, 1)
w2 = dict(w)
for z in B:
    w2[z] = 0 if z in (y, ystar) else (1 if z in pi else 0)          # neutralising surgery
switch = tuple(ystar if z == y else z for z in pi)
sigma = ((0, 0), (1, 0), (2, 0), (2, -1), (3, -1), (4, -1), (4, 0), (4, 1), (3, 1), (3, 2), (3, 3))
mx = report("E2 omega'", n, w2, pi, [("pi", pi), ("pi^y (switch)", switch), ("sigma (detour, avoids y,y*)", sigma)])
print("   omega'-maximal paths avoiding both y and y*:", sum(1 for p in mx if y not in p and ystar not in p))
