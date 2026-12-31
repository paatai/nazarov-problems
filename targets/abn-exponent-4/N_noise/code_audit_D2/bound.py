# Curated by Paata Ivanisvili
# The bounds of BOUND_FINAL_D.md, own implementation. clusters: list of lists of intervals; cluster 0 is K_1 (longest hull).
import math, numpy as np
hul = lambda K: (min(a for a, b in K), max(b for a, b in K))
dist = lambda p, q: max(q[0]-p[1], p[0]-q[1])
logcot = lambda x: math.log(1/math.tan(x))
def levels(C):
    H = [hul(K) for K in C]; h1 = H[0][1]-H[0][0]; sg = [b-a for a, b in H[1:]]; M = max(sg); assert M <= h1+1e-12; brk = sorted(set(sg)); out = []; lo = 0.
    for t in brk:
        A = [H[i+1] for i in range(len(sg)) if sg[i] >= t-1e-13]; X = min(dist(H[0], q) for q in A); g = min([X]+[dist(A[i], A[j]) for i in range(len(A)) for j in range(i)]); out.append((lo, t, X, g)); lo = t
    return h1, sg, M, out
def partA(C):                                       # Theorem 1(a): list for i >= 2 (exact integrals)
    h1, sg, M, L = levels(C); return [.5*sum(math.sqrt((X+h1)/(X+M))*(g+M)*math.log((g+b)/(g+a)) for a, b, X, g in L if b <= s+1e-13) for s in sg]
def partB(C, ts):                                   # Theorem 1(b): beta(tau_*)
    h1, sg, M, L = levels(C)
    if ts >= M: return max(partA(C))
    tot = 0.
    for a, b, X, g in L:
        V = math.sqrt((X+h1)/(X+M))
        if ts >= b: tot += .5*V*(g+M)*math.log((g+b)/(g+a))
        elif ts >= a: return tot+.5*V*(g+M)*math.log((g+ts)/(g+a))+V*(g+M)/math.pi*logcot(math.pi*(g+ts)/(4*(g+M)))
def bestB(C, n=60): M = levels(C)[2]; return min((partB(C, float(t)), float(t)) for t in np.linspace(0, M, n))
def cor2(C):
    H = sorted((hul(K) for K in C), key=lambda p: p[0]-p[1]); h1, h2 = H[0][1]-H[0][0], H[1][1]-H[1][0]; g = min(dist(H[i], H[j]) for i in range(len(H)) for j in range(i)); E = math.sqrt((g+h1)*(g+h2)); return E/math.pi*logcot(math.pi*g/(4*(g+h2))), h1-h2, E/g
def factorD(C): h1, sg, M, L = levels(C); a, b, X, g = L[0]; return math.sqrt((X+h1)/(X+M))*(g+M)/g
