"""R8 checks on PG(2,q), q = 2, 3 (exhaustive) and q = 4, 5 (VC only + spectral bound).

Families (sets of points / lines):
  NI_theta = {P \\ l : l line}          (theta-sections of the non-incidence blow-up)
  NI_omega = {L \\ pencil(x) : x point}  (omega-sections, dual)
  with or without the empty set (empty sections appear when mu0 < 1).
  INC_theta = {l : l line} (+ empty)   (incidence blow-up)
Max product: max |I||J| over incidence-free pairs (I points, J lines), exhaustive for q <= 3.
"""
import itertools, math, sys

def gf(q):
    # returns add, mul tables for GF(q), q in {2,3,4,5}
    if q in (2, 3, 5):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        return add, mul
    if q == 4:
        # elements 0,1,w,w^2 encoded 0,1,2,3 as polynomials over GF(2) mod x^2+x+1: 2=x, 3=x+1
        add = [[a ^ b for b in range(4)] for a in range(4)]
        def pm(a, b):
            r = 0
            for i in range(2):
                if (b >> i) & 1:
                    r ^= a << i
            if r & 4:
                r ^= 0b111
            return r
        mul = [[pm(a, b) for b in range(4)] for a in range(4)]
        return add, mul
    raise ValueError

def pg2(q):
    add, mul = gf(q)
    pts = []
    for v in itertools.product(range(q), repeat=3):
        if v == (0, 0, 0):
            continue
        # normalize: first nonzero coordinate = 1
        i = next(k for k in range(3) if v[k] != 0)
        if v[i] == 1:
            pts.append(v)
    lines = pts[:]  # dual coordinates
    def dot(a, b):
        s = 0
        for k in range(3):
            s = add[s][mul[a[k]][b[k]]]
        return s
    inc = [[dot(p, l) == 0 for l in lines] for p in pts]
    return pts, lines, inc

def vc_dim(family, ground):
    # family: list of frozensets over ground (list of elements)
    best = 0
    fam = list(set(family))
    for k in range(1, 6):
        found = False
        for S in itertools.combinations(ground, k):
            Sset = frozenset(S)
            pats = {Sset & F for F in fam}
            if len(pats) == 2 ** k:
                found = True
                break
        if found:
            best = k
        else:
            break
    return best

def main():
    out = []
    for q in (2, 3, 4, 5):
        pts, lines, inc = pg2(q)
        n = len(pts)
        assert n == q * q + q + 1
        P = list(range(n)); L = list(range(n))
        assert all(sum(inc[i][j] for i in P) == q + 1 for j in L)
        assert all(sum(inc[i][j] for j in L) == q + 1 for i in P)
        NI_theta = [frozenset(i for i in P if not inc[i][j]) for j in L]
        NI_omega = [frozenset(j for j in L if not inc[i][j]) for i in P]
        INC_theta = [frozenset(i for i in P if inc[i][j]) for j in L]
        INC_omega = [frozenset(j for j in L if inc[i][j]) for i in P]
        E = frozenset()
        r = dict(q=q, n=n,
                 vc_NI_theta=vc_dim(NI_theta, P), vc_NI_theta_empty=vc_dim(NI_theta + [E], P),
                 vc_NI_omega=vc_dim(NI_omega, L), vc_NI_omega_empty=vc_dim(NI_omega + [E], L),
                 vc_INC_theta_empty=vc_dim(INC_theta + [E], P), vc_INC_omega_empty=vc_dim(INC_omega + [E], L))
        if q <= 3:
            best = 0; arg = None
            for mask in range(1, 1 << n):
                I = [i for i in P if (mask >> i) & 1]
                J = [j for j in L if not any(inc[i][j] for i in I)]
                if len(I) * len(J) > best:
                    best = len(I) * len(J); arg = (len(I), len(J))
            r['max_IJ_incfree'] = best; r['arg'] = arg
            r['ratio_to_n2'] = best / n ** 2
        r['stated_bound q/(q+1)^2'] = q / (q + 1) ** 2
        r['spectral_bound q/(q+1+sqrt q)^2'] = q / (q + 1 + math.sqrt(q)) ** 2
        r['density 1-(q+1)/n'] = 1 - (q + 1) / n
        r['incidence: mu0 range (0,(q+1)/q^2]'] = (q + 1) / q ** 2
        out.append(r)
        print(r, flush=True)
    return out

if __name__ == '__main__':
    main()
