"""Exact evaluation of the five conditions of Nazarov--Treil--Volberg for step weights on a dyadic tree.

A pair (v, w) is given by its values on the 2^N cells of [0,1).  Any dyadic window [0, 2^m) can be rescaled to
[0,1): all five normalized quantities below are invariant under dilation by powers of 2.  All arithmetic is exact
when the inputs are fractions.Fraction.

Node (k, i) is the dyadic interval [i 2^-k, (i+1) 2^-k); its children are (k+1, 2i) (left half I_-) and
(k+1, 2i+1) (right half I_+).  Notation of the paper:
  a = <v>_I, b = <w>_I, s = ab, <v>_{I-} = a(1+x), <v>_{I+} = a(1-x), <w>_{I-} = b(1+y), <w>_{I+} = b(1-y),
  K_I  = |I|^-1 sum_{I' subset I} |D_I' v| |D_I' w| |I'|,
  ell_I = 16 x^2 y^2 s + 4|xy| (K_{I-} + K_{I+}),
  M_I = |I|^-1 int_I F_I^2 v,  N_I = |I|^-1 int_I G_I^2 w,
  P_I = |I|^-1 sum_{I' subset I} (D_I' w)^2 <v>_I' |I'|,  R_I = |I|^-1 sum (D_I' v)^2 <w>_I' |I'|,
and the strict versions (I' a proper subinterval of I): Ms, Ns, Ps, Rs.
Normalized left-hand sides: c11 = s, c12 = P/b, c13 = R/a, t1 = M/b, t2 = N/a (and c12s, c13s, t1s, t2s).
"""
from fractions import Fraction


def build(v, w):
    """Node quantities from the recursions of Lemma 2.1 (exact for Fraction input)."""
    n = len(v)
    N = n.bit_length() - 1
    assert n == 2 ** N == len(w)
    zero = v[0] * 0
    nodes = {}
    for i in range(n):
        a, b = v[i], w[i]
        nodes[(N, i)] = dict(a=a, b=b, s=a * b, x=zero, y=zero, K=zero, ell=zero,
                             M=zero, N=zero, P=zero, R=zero, Ms=zero, Ns=zero, Ps=zero, Rs=zero)
    for k in range(N - 1, -1, -1):
        for i in range(2 ** k):
            L, Rt = nodes[(k + 1, 2 * i)], nodes[(k + 1, 2 * i + 1)]
            a = (L["a"] + Rt["a"]) / 2
            b = (L["b"] + Rt["b"]) / 2
            x = (L["a"] - Rt["a"]) / (2 * a)
            y = (L["b"] - Rt["b"]) / (2 * b)
            s = a * b
            axy = abs(x * y)
            K = 4 * axy * s + (L["K"] + Rt["K"]) / 2
            ell = 16 * axy * axy * s + 4 * axy * (L["K"] + Rt["K"])
            Ms = (L["M"] + Rt["M"]) / 2
            Ns = (L["N"] + Rt["N"]) / 2
            Ps = (L["P"] + Rt["P"]) / 2
            Rs = (L["R"] + Rt["R"]) / 2
            nodes[(k, i)] = dict(a=a, b=b, s=s, x=x, y=y, K=K, ell=ell,
                                 M=b * ell + Ms, N=a * ell + Ns,
                                 P=4 * y * y * s * b + Ps, R=4 * x * x * s * a + Rs,
                                 Ms=Ms, Ns=Ns, Ps=Ps, Rs=Rs)
    for nd in nodes.values():
        a, b = nd["a"], nd["b"]
        nd.update(c11=nd["s"], c12=nd["P"] / b, c13=nd["R"] / a, t1=nd["M"] / b, t2=nd["N"] / a,
                  c12s=nd["Ps"] / b, c13s=nd["Rs"] / a, t1s=nd["Ms"] / b, t2s=nd["Ns"] / a)
    return nodes, N


def subtree(N, k, i):
    """All nodes (k2, i2) of the tree of depth N contained in node (k, i), including (k, i)."""
    for k2 in range(k, N + 1):
        span = 2 ** (k2 - k)
        for i2 in range(i * span, (i + 1) * span):
            yield (k2, i2)


def local_sups(nodes, N, keys):
    """For every node J: the maximum of each key over the nodes I contained in J (computed bottom-up)."""
    loc = {}
    for k in range(N, -1, -1):
        for i in range(2 ** k):
            nd = nodes[(k, i)]
            cur = {key: nd[key] for key in keys}
            if k < N:
                for c in ((k + 1, 2 * i), (k + 1, 2 * i + 1)):
                    for key in keys:
                        if loc[c][key] > cur[key]:
                            cur[key] = loc[c][key]
            loc[(k, i)] = cur
    return loc


def brute(v, w):
    """The five normalized left-hand sides computed literally from the definitions (exact).

    For every node J: averages, D_I v, D_I w and alpha_I = |D_I v/<v>_I| |D_I w/<w>_I| |I| for I subset J; the
    function sum_{I subset J} |I|^-1 <w>_I alpha_I chi_I is evaluated cell by cell and integrated against v.
    Returns dict J -> dict(c11, c12, c13, t1, t2, c12s, c13s, t1s, t2s).
    """
    n = len(v)
    N = n.bit_length() - 1
    cell = Fraction(1, n)
    info = {}
    for k in range(N + 1):
        L = 2 ** (N - k)
        for i in range(2 ** k):
            lo, hi = i * L, (i + 1) * L
            a = sum(v[lo:hi]) / L
            b = sum(w[lo:hi]) / L
            if L >= 2:
                h = (lo + hi) // 2
                dv = sum(v[lo:h]) / (L // 2) - sum(v[h:hi]) / (L // 2)
                dw = sum(w[lo:h]) / (L // 2) - sum(w[h:hi]) / (L // 2)
            else:
                dv = dw = Fraction(0)
            info[(k, i)] = (lo, hi, a, b, dv, dw, Fraction(L, n))
    out = {}
    for (k, i), (lo, hi, aJ, bJ, _, _, lenJ) in info.items():
        res = {}
        for strict in (False, True):
            S12 = S13 = Fraction(0)
            F = [Fraction(0)] * n
            G = [Fraction(0)] * n
            for (k2, i2) in subtree(N, k, i):
                if strict and (k2, i2) == (k, i):
                    continue
                lo2, hi2, a, b, dv, dw, lenI = info[(k2, i2)]
                if dv == 0 and dw == 0:
                    continue
                S12 += dw * dw * a * lenI
                S13 += dv * dv * b * lenI
                alpha = abs(dv / a) * abs(dw / b) * lenI
                for c in range(lo2, hi2):
                    F[c] += b * alpha / lenI
                    G[c] += a * alpha / lenI
            t1 = sum(F[c] ** 2 * v[c] for c in range(lo, hi)) * cell / lenJ / bJ
            t2 = sum(G[c] ** 2 * w[c] for c in range(lo, hi)) * cell / lenJ / aJ
            suf = "s" if strict else ""
            res["c12" + suf] = S12 / lenJ / bJ
            res["c13" + suf] = S13 / lenJ / aJ
            res["t1" + suf] = t1
            res["t2" + suf] = t2
        res["c11"] = aJ * bJ
        out[(k, i)] = res
    return out


def from_cascade(N, xy):
    """Leaf values of the pair with root averages (1,1) and relative jumps xy(k, i) = (x, y) at node (k, i)."""
    A = {(0, 0): Fraction(1)}
    B = {(0, 0): Fraction(1)}
    for k in range(N):
        for i in range(2 ** k):
            x, y = xy(k, i)
            a, b = A[(k, i)], B[(k, i)]
            A[(k + 1, 2 * i)], A[(k + 1, 2 * i + 1)] = a * (1 + x), a * (1 - x)
            B[(k + 1, 2 * i)], B[(k + 1, 2 * i + 1)] = b * (1 + y), b * (1 - y)
    return [A[(N, i)] for i in range(2 ** N)], [B[(N, i)] for i in range(2 ** N)]


def sqrt_le(lhs, c, d):
    """Exact test of lhs <= c * sqrt(d) for rationals lhs, c >= 0, d >= 0."""
    if lhs <= 0:
        return True
    return lhs * lhs <= c * c * d
