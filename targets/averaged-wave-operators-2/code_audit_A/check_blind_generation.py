"""Curated by Paata Ivanisvili
Recorder's repetition of the only finite computation used in blind_reconstruction_A.md (Section 6.1),
written without looking at the script of that report. Exact rational arithmetic, no libraries."""
from fractions import Fraction as F

t = [0, 9, 10, 12]
a, g, h = [132, -105, 48, 0], [0, 1, 2, -4], [-2058, 291, 67, 0]
R = range(4)

def K(a, g, h):
    return [[F(0) if i == j else F(a[i] - a[j] + h[j] * (g[i] - g[j]), t[i] - t[j]) for j in R] for i in R]

def Lam(a, g, h):
    k = K(a, g, h)
    return [sum(k[i][j] for j in R) / 4 for i in R] + [sum(k[i][j] for i in R) / 4 for j in R]

k = K(a, g, h)
print('K =')
for row in k:
    print('  ', [str(x) for x in row])
print('row and column sums (times 1/4):', [str(x) for x in Lam(a, g, h)])
S = sum(k[i][j] * (1 if t[i] > t[j] else -1) for i in R for j in R if i != j)
print('S =', S)

# derivative of Lam at z0: Lam is affine in a, in g and in h separately, so the partial differences are exact
base, D = Lam(a, g, h), []
for block in range(3):
    for m in R:
        z = [list(a), list(g), list(h)]
        z[block][m] += 1
        D.append([x - y for x, y in zip(Lam(*z), base)])

def rank(M):
    M, r = [row[:] for row in M], 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                q = M[i][c] / M[r][c]
                M[i] = [x - q * y for x, y in zip(M[i], M[r])]
        r += 1
    return r

print('rank of the derivative (12 parameters):', rank(D))
print('rank of the numerator n_ij + diagonal zero, as a sum a*1 - 1*(a+gh) + g*h: at most 3 by its form')
