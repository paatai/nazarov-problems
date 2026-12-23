# Dudik-Schulman 2003, Lemma 11 with t = 1 (credit in Section 1.4, "The method"): if x, y have the same number of occurrences of every subword of length <= k
# (letters not necessarily consecutive) and sigma has k+1 vanishing moments, then the words built from x, y with the signs sigma agree for all lengths <= 2k+1.
import itertools
def occ(u, x):                                   # number of occurrences of u in x as a scattered subword
    t = [1] + [0] * len(u)
    for a in x:
        for i in range(len(u), 0, -1):
            if u[i - 1] == a: t[i] += t[i - 1]
    return t[-1]
def agree(x, y): 
    k = 0
    while all(occ(u, x) == occ(u, y) for u in itertools.product((0, 1), repeat=k + 1)): k += 1
    return k
def step(x, y, s): return sum((x if c >= 0 else y for c in s), []), sum((y if c > 0 else x for c in s), [])
x, y = [0], [1]; print('letters: length 1, agree for k =', agree(x, y))
for s in ((1, -1), (1, -1, -1, 1), (1, -1, -1, 0, 1, 0, 0, 1, 0, -1, -1, 1)):
    v = 0
    while sum(c * i ** v for i, c in enumerate(s)) == 0: v += 1
    x, y = step(x, y, s); print('pattern of length %d with %d vanishing moments: words of length %d agree for all subwords of length <= %d' % (len(s), v, len(x), agree(x, y)))
