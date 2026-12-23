# Counts the longest passages of the 20-site rooms used in constructor_A.md (three positions of the chamber).
def room(c):
    return {(a, k) for a in (0, 1) for k in (1, 2)} | {(a, k) for a in range(c, c + 4) for k in range(3, 7)}

def passages(c):
    U = room(c)
    best, count = 0, 0
    stack = [((0, 1), frozenset([(0, 1)]))]
    while stack:
        (a, k), seen = stack.pop()
        if (a, k) == (1, 1):
            n = len(seen)
            if n > best:
                best, count = n, 1
            elif n == best:
                count += 1
            continue
        for q in ((a + 1, k), (a - 1, k), (a, k + 1), (a, k - 1)):
            if q in U and q not in seen:
                stack.append((q, seen | {q}))
    return len(U), best, count

for c in (-2, -1, 0):
    print("c =", c, "sites, longest passage (sites in U), number of longest passages:", passages(c))
