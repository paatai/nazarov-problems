"""Independent recount for B5 (pure Python, iterative stack enumeration, dict weights)."""


def saws(n):
    steps = ((1, 0), (-1, 0), (0, 1), (0, -1))
    stack = [((0, 0),)]
    while stack:
        w = stack.pop()
        if len(w) == n + 1:
            yield w
            continue
        x, y = w[-1]
        for dx, dy in steps:
            v = (x + dx, y + dy)
            if v not in w:
                stack.append(w + (v,))


def wt(w, ones):
    return sum(1 for v in w if v in ones)


def corner(w, j):
    return (w[j - 1][0] + w[j + 1][0] - w[j][0], w[j - 1][1] + w[j + 1][1] - w[j][1])


def is_free_turn(w, j):
    if not (0 < j < len(w) - 1):
        return False
    a = (w[j][0] - w[j - 1][0], w[j][1] - w[j - 1][1])
    b = (w[j + 1][0] - w[j][0], w[j + 1][1] - w[j][1])
    return a != b and corner(w, j) not in w


if __name__ == "__main__":
    # E1
    pi1 = ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2))
    ones1 = set(pi1[:7])
    B1 = {(x, y) for x in (2, 3, 4) for y in (-1, 0, 1)}
    onesD = (ones1 - B1) | ((set(pi1) & B1) | {(2, 1)})
    L8 = list(saws(8))
    M1 = max(wt(w, ones1) for w in L8)
    MD = max(wt(w, onesD) for w in L8)
    print("E1: #SAW_8 =", len(L8), " M_8 =", M1, " |Pi_max| =", sum(wt(w, ones1) == M1 for w in L8),
          " M_8(omega^D) =", MD, " W^D_pi =", wt(pi1, onesD), " |Pi_max(omega^D)| =", sum(wt(w, onesD) == MD for w in L8))

    # E2
    pi2 = ((0, 0), (1, 0), (2, 0), (3, 0)) + tuple((3, j) for j in range(1, 8))
    ones2 = {(0, 0), (1, 0), (2, 0), (3, 0), (3, 2), (3, 3)}
    B2 = {(x, y) for x in (2, 3, 4) for y in (-1, 0, 1)}
    yv, ysv = (3, 0), (2, 1)
    ones2p = (ones2 - B2) | ((set(pi2) & B2) - {yv})
    L10 = list(saws(10))
    M2 = max(wt(w, ones2) for w in L10)
    M2p = max(wt(w, ones2p) for w in L10)
    max2 = [w for w in L10 if wt(w, ones2) == M2]
    max2p = [w for w in L10 if wt(w, ones2p) == M2p]
    print("E2: #SAW_10 =", len(L10), " M_10(omega) =", M2, " |Pi_max(omega)| =", len(max2),
          " M_10(omega') =", M2p, " W'_pi =", wt(pi2, ones2p), " |Pi_max(omega')| =", len(max2p))
    print("    omega' ones:", sorted(ones2p))
    print("    all omega-maximal walks visit y:", all(yv in w for w in max2))
    sigma = ((0, 0), (1, 0), (2, 0), (2, -1), (3, -1), (4, -1), (4, 0), (4, 1), (3, 1), (3, 2), (3, 3))
    print("    sigma omega'-weight:", wt(sigma, ones2p), " omega-weight:", wt(sigma, ones2))
    taus = []
    for w in max2:
        j = w.index(yv)
        if is_free_turn(w, j):
            sw = w[:j] + (corner(w, j),) + w[j + 1:]
            if sw == sigma:
                taus.append((w, corner(w, j)))
    print("    omega-maximal tau with tau^y = sigma:")
    for w, c in taus:
        print("      ", w, " corner of tau at y:", c)
