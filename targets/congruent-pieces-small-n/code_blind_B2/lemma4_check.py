# Curated by Paata Ivanisvili
# Independent numerical check of Lemma 4 for p = 5 (n = 10): quadrilaterals (15,90,120,135) and (15,90,135,120), chi(e^{i15}) = zeta_8.
# All pairs P = sum P_j zeta^j, R = sum R_j zeta^j with sum|P_j| + sum|R_j| <= n and the parity of n are listed.
# For a real shape (s3 : s4) one needs Im M = 0 and 9 n A = (Re M)^2, M = P l + R conj(l).
# (i) If Im M is not identically 0, the shape is determined by Im M = 0 and the second equation is tested.
# (ii) If Im M = 0 identically, the quadratic equation for s4/s3 must have a root in K = Q(sqrt2, sqrt3): its discriminant
#      must be a square in K; tested by its four conjugates (all >= 0) and by an exact search (norm a square).
import itertools, math, sys
import numpy as np


def geometry(a, k=1):
    """k: conjugation 15m -> 15km on the elements of K (sines divided by sin 60, cosines)"""
    d = [0]
    for j in range(1, 4):
        d.append(d[-1] + 180 - a[j])
    r = lambda x: math.radians(k * x)
    s2 = np.array([-math.sin(r(d[2])) / math.sin(r(d[1])), -math.sin(r(d[3])) / math.sin(r(d[1]))])
    s1 = -s2 * math.cos(r(d[1])) - np.array([math.cos(r(d[2])), math.cos(r(d[3]))])
    S = np.array([s1, s2, [1, 0], [0, 1]])
    C = np.zeros(3)
    for i, j in itertools.combinations(range(4), 2):
        w = math.sin(r(d[j] - d[i])) / math.sin(r(60))
        C += w * np.array([S[i][0] * S[j][0], S[i][0] * S[j][1] + S[i][1] * S[j][0], S[i][1] * S[j][1]])
    return d, S, C


def points(n):
    """integer points of Z^8 with |x|_1 <= n, parity of n, in blocks"""
    half = [np.array(v) for v in itertools.product(range(-n, n + 1), repeat=2) if sum(map(abs, v)) <= n]
    four = {}
    for u in half:
        for v in half:
            w = abs(u).sum() + abs(v).sum()
            if w <= n:
                four.setdefault(int(w), []).append(np.concatenate([u, v]))
    four = {w: np.array(v) for w, v in four.items()}
    for w1, A in four.items():
        for w2, B in four.items():
            if w1 + w2 <= n and (w1 + w2 - n) % 2 == 0:
                yield A, B


def main(p):
    n = 2 * p
    z = np.exp(1j * np.pi / 4)
    pw = np.array([1, z, z ** 2, z ** 3])
    for a in ((15, 90, 120, 135), (15, 90, 135, 120)):
        d, S, C = geometry(a)
        eta = np.array([z ** ((x // 15) % 8) for x in d])
        l = eta @ S
        tot = found = ident = 0
        bad = []
        quad = []
        for A, B in points(n):
            for blk in range(0, len(A), 400):
                P = (A[blk:blk + 400] @ pw)[:, None]
                R = (B @ pw)[None, :]
                m0 = P * l[0] + R * np.conj(l[0])
                m1 = P * l[1] + R * np.conj(l[1])
                tot += m0.size
                i0, i1 = m0.imag, m1.imag
                zero = (abs(i0) < 1e-9) & (abs(i1) < 1e-9)
                v0, v1 = i1, -i0
                q = 9 * n * (C[0] * v0 ** 2 + C[1] * v0 * v1 + C[2] * v1 ** 2)
                M = m0.real * v0 + m1.real * v1
                hit = (~zero) & (abs(q - M ** 2) < 1e-7 * (1 + abs(q)))
                for i, j in zip(*np.nonzero(hit)):
                    bad.append((A[blk + i].tolist(), B[j].tolist()))
                for i, j in zip(*np.nonzero(zero)):
                    quad.append((A[blk + i].tolist(), B[j].tolist()))
        print(a, 'p =', p, ': pairs (P,R):', tot, '; Im M not identically 0 and all conditions hold:', len(bad))
        print('     of these with P, R not divisible by p:', [b for b in bad if any(x % p for x in b[0] + b[1])][:5])
        # (ii) discriminant of 9nA - M^2 as an element of K: all four real conjugates and the norm
        surv = []
        geo = {k: geometry(a, k) for k in (1, 5, 7, 11)}
        for Pc, Rc in quad:
            if not any(Pc) and not any(Rc):
                continue
            co = [x + 1j * 0 for x in Pc]
            P, R = np.dot(Pc, pw), np.dot(Rc, pw)
            ds = []
            for k, (dd, SS, CC) in geo.items():
                # conjugate the K-part (k) and also the cyclotomic part consistently: use the automorphism w -> w^k of Q(e^{i15}),
                # zeta_8 = w^3 -> zeta_8^k
                zk = z ** k
                pk = np.array([1, zk, zk ** 2, zk ** 3])
                Pk, Rk = np.dot(Pc, pk), np.dot(Rc, pk)
                ek = np.array([zk ** ((x // 15) % 8) for x in dd])
                lk = ek @ SS
                m = Pk * lk + Rk * np.conj(lk)
                q = 9 * n * CC - np.array([m[0] ** 2, 2 * m[0] * m[1], m[1] ** 2])
                D = q[1] ** 2 - 4 * q[0] * q[2]
                ds.append(D.real)
            nm = np.prod(ds)
            if min(ds) > -1e-6:
                r = math.isqrt(max(0, round(nm))) if nm < 1e15 else round(math.sqrt(nm))
                surv.append((Pc, Rc, [round(x, 6) for x in ds]))
        print('     Im M identically 0:', len(quad), 'pairs; discriminant totally non-negative:', len(surv),
              '; of these with P, R not divisible by p:', sum(any(x % p for x in s[0] + s[1]) for s in surv))
        # square test: sqrt(D) in K <=> some sign choice of the four square roots gives algebraic integers up to the denominators 2, 3
        sq = []
        for Pc, Rc, ds in surv:
            rt = [math.sqrt(max(0, x)) for x in ds]
            for e in itertools.product((1, -1), repeat=3):
                x = [rt[0], e[0] * rt[1], e[1] * rt[2], e[2] * rt[3]]       # conjugations 1, 5, 7, 11
                # signs of (sqrt2, sqrt3): 1:(+,+) 5:(-,-) 7:(+,-) 11:(-,+)
                c = [sum(x) / 4, (x[0] - x[1] + x[2] - x[3]) / 4 / math.sqrt(2), (x[0] - x[1] - x[2] + x[3]) / 4 / math.sqrt(3),
                     (x[0] + x[1] - x[2] - x[3]) / 4 / math.sqrt(6)]
                if all(abs(12 * y - round(12 * y)) < 1e-5 for y in c):
                    sq.append((Pc, Rc))
                    break
        print('     discriminant a square in K:', len(sq), '; not divisible by p:', [s for s in sq if any(x % p for x in s[0] + s[1])][:5])


if __name__ == '__main__':
    main(int(sys.argv[1]))
