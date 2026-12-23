# Curated by Paata Ivanisvili
"""Paper audit 1: independent exact verification of the finite computations of main.tex (own code; nothing is imported from ../code/check.py).
1. certificates.json: full matrices A^{l,j} over all ordered triples I_l are built by (4.1); semidefiniteness by exact symmetric elimination that allows
   zero pivots; equation (1.6) for ALL graphs of G_{d,D} (not only one per class), with kappa_j obtained from a generating function, not from (1.4).
2. The matrices and the table printed in Section 4.2 are read from main.tex and compared with the file and with a direct evaluation of P.
3. The table of Theorem 2, the counts of Section 4.3, the bounds 0.81 d, 0.92 d and 0.96 r, and the polynomials of Section 4.4 are read from main.tex and checked."""
import json, os, re, sys
from fractions import Fraction as Q
from itertools import permutations
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here); tex = open(os.path.join(root, "main.tex"), encoding="utf-8").read()
data = json.load(open(os.path.join(root, "code", "certificates.json"))); good = True
def report(name, ok):
    global good
    good &= bool(ok); print(("ok     " if ok else "FAILED ")+name, flush=True)
_k = {}
def kappa(j, a, b, c, e):
    """kappa_j for k13=a, k24=b, k14=c, k23=e: j-th coefficient of exp-type generating functions M_{a,b}(x) M_{c,e}(-x), M_{a,b}(x)=sum r! C(a,r) C(b,r) x^r (matchings of K_{a,b});
    M is computed by the recursion M_{a,b} = M_{a-1,b} + x b M_{a-1,b-1}"""
    def M(a, b):
        if (a, b) not in _k:
            if a == 0 or b == 0: _k[a, b] = [1]
            else:
                p, q = M(a-1, b), [0]+[b*t for t in M(a-1, b-1)]; n = max(len(p), len(q)); _k[a, b] = [(p[i] if i < len(p) else 0)+(q[i] if i < len(q) else 0) for i in range(n)]
        return _k[a, b]
    P, R = M(a, b), M(c, e); return sum(P[r]*(-1)**(j-r)*R[j-r] for r in range(j+1) if r < len(P) and j-r < len(R))
def psd(M):
    """exact: a symmetric matrix is psd iff elimination meets only pivots > 0, or pivots 0 with a zero row"""
    M = [r[:] for r in M]; n = len(M)
    for i in range(n):
        if M[i][i] < 0: return False
        if M[i][i] == 0:
            if any(M[i][k] for k in range(i+1, n)): return False
            continue
        for r in range(i+1, n):
            f = M[r][i]/M[i][i]
            if f: M[r] = [x-f*y for x, y in zip(M[r], M[i])]
    return True
def triples(d, D, l): return [(a, b, (a+b-l)//2) for a in range(d, D+1) for b in range(d, D+1) if (a+b-l) % 2 == 0 and 0 <= (a+b-l)//2 <= min(a, b)]
def graphs(d, D):
    """all graphs, listed by adjacency numbers k12,k34 and the other four"""
    out = []
    for k12 in range(D+1):
        for k34 in range(D+1):
            for k13 in range(D+1):
                for k14 in range(D+1):
                    if not d <= k12+k13+k14 <= D: continue
                    for k23 in range(D+1):
                        if not d <= k13+k23+k34 <= D: continue
                        for k24 in range(D+1):
                            if d <= k12+k23+k24 <= D and d <= k14+k24+k34 <= D: out.append({(0, 1): k12, (0, 2): k13, (0, 3): k14, (1, 2): k23, (1, 3): k24, (2, 3): k34})
    return out
def e(G, i, j): return G[(i, j) if i < j else (j, i)]
def Pvalue(A, G, v):
    """P of the graph in which the vertices v[0],v[1],v[2],v[3] of G play the roles 1,2,3,4"""
    k12, k13, k14, k23, k24, k34 = e(G, v[0], v[1]), e(G, v[0], v[2]), e(G, v[0], v[3]), e(G, v[1], v[2]), e(G, v[1], v[3]), e(G, v[2], v[3]); l = k13+k14+k23+k24
    I, J = (k12+k13+k14, k12+k23+k24, k12), (k13+k23+k34, k14+k24+k34, k34); return sum((A[l, j][I][J]*kappa(j, k13, k24, k14, k23) for j in range(l//2+1) if (l, j) in A), Q(0))
full, info = {}, {}
for c in data:
    d, D = c["window"]; lam = Q(c["lambda"]); A = {}; ok = True
    for b in c["blocks"]:
        l, j, L = b["l"], b["j"], [tuple(t) for t in b["I"]]; T = triples(d, D, l); ok &= all(t in T for t in L) and 0 <= 2*j <= l and (l, j) not in A
        ent = {}
        for x in range(len(L)):
            ok &= len(b["A"][x]) == x+1
            for y in range(x+1): ent[L[x], L[y]] = ent[L[y], L[x]] = Q(b["A"][x][y])
        def entry(I, J):
            s = 1
            if I[0] < I[1]: I, s = (I[1], I[0], I[2]), s*(-1)**j
            if J[0] < J[1]: J, s = (J[1], J[0], J[2]), s*(-1)**j
            return s*ent.get((I, J), Q(0))
        F = {I: {J: entry(I, J) for J in T} for I in T}
        ok &= all(F[(I[1], I[0], I[2])][J] == (-1)**j*F[I][J] == (-1)**j*F[J][I] for I in T for J in T) and psd([[F[I][J] for J in T] for I in T]); A[l, j] = F
    G, S = graphs(d, D), list(permutations(range(4))); classes = set(); eq = True
    for g in G:
        classes.add(min(tuple(e(g, v[i], v[k]) for i in range(4) for k in range(i+1, 4)) for v in S)); eq &= sum(Pvalue(A, g, v) for v in S)/24 == Q(sum(g.values()), 2)-lam
    full[d, D] = (A, lam); info[d, D] = (len(classes), len(c["blocks"]), max(len(b["I"]) for b in c["blocks"]), max(len(z) for b in c["blocks"] for r in b["A"] for z in r))
    report("window (%d,%d): lambda=%s, %d matrices psd and symmetric: %s, equation (1.6) for all %d graphs: %s, classes %d" % (d, D, c["lambda"], len(A), ok, len(G), eq, len(classes)), ok and eq)
# --- 2. window (1,3) as printed
def num(s):
    s = s.strip(); m = re.fullmatch(r"(-?)\\t?frac\{?(\d+)\}?\{?(\d+)\}?", s); return Q(s) if not m else (-1 if m[1] else 1)*Q(int(m[2]), int(m[3]))
sec = tex[tex.index("\\label{ss:13}"):tex.index("\\label{ss:others}")]; A13 = full[1, 3][0]; printed = {}
for l, j, body, ind in re.findall(r"A\^\{(\d),(\d)\}=\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}_\{([\d,\\ ]*)\}", sec, re.S):
    I = [tuple(map(int, t)) for t in re.findall(r"\d{3}", ind)]
    for x, row in enumerate(body.split("\\\\")):
        for y, z in enumerate(row.split("&")): printed[int(l), int(j), I[x], I[y]] = num(z)
for l, j, I, J, z in re.findall(r"A\^\{(\d),(\d)\}_\{(\d{3}),(\d{3})\}=(\\tfrac\{\d+\}\{\d+\}|[\d.]+\d)", sec[:sec.index("All other entries")]): printed[int(l), int(j), tuple(map(int, I)), tuple(map(int, J))] = num(z)
report("the printed entries (%d) and zeros of Section 4.2 agree with certificates.json" % len(printed), all(A13[k[0], k[1]][k[2]][k[3]] == z for k, z in printed.items()) and
       all(A13[l, j][I][J] == printed.get((l, j, I, J), 0) for (l, j) in A13 for I in A13[l, j] for J in A13[l, j] if I[0] >= I[1] and J[0] >= J[1]))
B = [[printed[2, 0, I, J] for J in ((1, 1, 0), (2, 2, 1), (3, 1, 1), (3, 3, 2))] for I in ((1, 1, 0), (2, 2, 1), (3, 1, 1), (3, 3, 2))]
def det(M): return M[0][0] if len(M) == 1 else sum((-1)**k*M[0][k]*det([r[:k]+r[k+1:] for r in M[1:]]) for k in range(len(M)))
print("       leading minors of A^{2,0}:", [float(det([r[:k] for r in B[:k]])) for k in range(1, 5)])
rows = re.findall(r"(\d{6})&\$(.*?)\$&\$(.*?)\$&\$(.*?)\$&\$(.*?)\$", sec); ok = len(rows) == 18; seen = set()
for r in rows:
    k = list(map(int, r[0])); g = {(0, 1): k[0], (0, 2): k[1], (0, 3): k[2], (1, 2): k[3], (1, 3): k[4], (2, 3): k[5]}; v = [Pvalue(A13, g, (0, 1, 2, 3)), Pvalue(A13, g, (0, 2, 1, 3)), Pvalue(A13, g, (0, 3, 2, 1))]
    t = [num(z) for z in r[1:]]; good_row = v == t[:3] and sum(v) == t[3] == 3*(Q(sum(k), 2)-Q("0.92"))
    if not good_row: print("       row", r, [str(x) for x in v])
    ok &= good_row; seen.add(min(tuple(e(g, w[i], w[m]) for i in range(4) for m in range(i+1, 4)) for w in permutations(range(4))))
report("the table of Section 4.2: 18 rows, %d different classes, all entries and sums correct" % len(seen), ok and len(seen) == 18 == info[1, 3][0])
# --- 3. tables
W = [(1, 3), (1, 5), (2, 4), (2, 6), (3, 5), (3, 7), (4, 6), (5, 7)]; t = tex[tex.index("\\label{thm:eight}"):tex.index("For each of these windows")]
lam = [Q(x) for x in re.findall(r"\$([\d.]+)\$", t[t.index("$\\lambda$&"):t.index("$r$&")])]; r = [Q(x) for x in re.findall(r"\$([\d.]+)\$", t[t.index("$r$&"):])][:8]
report("Theorem 2: lambda as certified, lambda/d between %s and %s, min lambda/r = %.5f > 0.96" % (min(l/w[0] for l, w in zip(lam, W)), max(l/w[0] for l, w in zip(lam, W)), min(l/x for l, x in zip(lam, r))), lam == [full[w][1] for w in W] and all(l > Q(96, 100)*x for l, x in zip(lam, r)) and min(l/w[0] for l, w in zip(lam, W)) == Q("0.81") and max(l/w[0] for l, w in zip(lam, W)) == Q("0.92"))
t = tex[tex.index("equations&"):]; t = t[:t.index("\\end{tabular}")]; nums = list(map(int, re.findall(r"\$(\d+)\$", t))); report("Section 4.3: numbers of equations, matrices, sizes; longest entry %d characters" % max(info[w][3] for w in W), [nums[:8], nums[8:16], nums[16:]] == [[info[w][i] for w in W] for i in range(3)] and max(info[w][3] for w in W) == 18)
def gauss(p):                                    # E p(x): moments (2i-1)!!
    s, m = Q(0), 1
    for i in range(0, len(p), 2): s += p[i]*m; m *= i+1
    return s
def mul(a, b):
    h = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for k, y in enumerate(b): h[i+k] += x*y
    return h
def He(n):
    from math import factorial as f
    p = [Q(0)]*(n+1)
    for i in range(n//2+1): p[n-2*i] = Q((-1)**i*f(n), f(i)*f(n-2*i)*2**i)
    return p
def quotient(c):                                 # through E g^2 g'^2: E g^3 L g = 3 E g^2 (g')^2, an independent formula
    N = max(c); g = [Q(0)]*(N+1)
    for n, x in c.items():
        for i, y in enumerate(He(n)): g[i] += x*y
    dg = [i*g[i] for i in range(1, N+1)]; g2 = mul(g, g); return 3*gauss(mul(g2, mul(dg, dg)))/gauss(mul(g2, g2))
t = tex[tex.index("\\label{ss:upper}"):tex.index("A function of one variable is also")]; cells = re.findall(r"\$\((\d),(\d)\)\$&\$(.*?)\$&\$([\d.]+)\$", t); ok = len(cells) == 8
for a, b, g, q in cells:
    c = {int(n): Q(s.replace("\\,", "").replace("+", "") or 1) if s.replace("\\,", "") not in ("-", "+", "") else Q(1) for s, n in re.findall(r"([+-]?[\d.]*(?:\\,)?)He_(\d)", g)}; x = quotient(c); w = (int(a), int(b)); ok &= min(c) >= w[0] and max(c) <= w[1] and abs(x-Q(q)) <= Q(1, 2*10**6) and x < r[W.index(w)] and x >= full[w][1]
report("Section 4.4: the eight quotients, by 3 E g^2 g'^2, agree with the printed ones and are < r", ok)
if __name__ == "__main__": print("ALL OK" if good else "FAILURE"); sys.exit(0 if good else 1)
