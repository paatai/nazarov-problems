#!/usr/bin/env python3
"""Paper auditor 2, version 4: further checks of Section 4.10 with the residuals of a2v4_uniform.py
(typeset formulas of Proposition 4.18; nothing imported from code/ or the target folders).

1. Lemma 4.35: weights in Z^2 x Z^N, masses as variables, N = 2..6: every monomial of every residual has the
   printed weight.
2. The kappa-forms (4.19) as polynomial identities, masses and t_lm variables, N = 2..6.
3. Definition 4.37 versus counting every injective map: negative coefficients at N = 2.
4. Sign perturbations of the typeset formulas: the certificate must fail (negative coefficients) at N = 2, 3.
"""
import sys, time
from collections import Counter
from a2v4_uniform import Ring, Poly, psum, build, load_entries, multipliers, certificate

CERT = '../code/cert_uniform.json'


def weight_of_var(name, N):
    z = [0] * N
    def e(l, s=1):
        v = [0] * N; v[l - 1] = s; return v
    if name in ('s0', 'k0', 'z3'):
        return (0, 1, tuple(z))
    if name in ('a0', 'd0'):
        return (2, 0, tuple(z))
    kd = name[0]
    if kd == 't':
        l, m = map(int, name[1:].split('_'))
        v = [0] * N; v[l - 1] -= 1; v[m - 1] -= 1
        return (0, 0, tuple(v))
    l = int(name[1:])
    if kd == 'v':
        return (0, 1, tuple(z))
    if kd in ('s', 'w'):
        return (1, 0, tuple(e(l)))
    if kd in ('k', 'x', 'y'):
        return (1, 0, tuple(e(l, -1)))
    if kd == 'a':
        return (1, 1, tuple(e(l)))
    if kd == 'd':
        return (1, 1, tuple(e(l, -1)))
    raise ValueError(name)


def printed_weight(lab, N):
    z = (0,) * N
    def e(l, s):
        v = [0] * N; v[l - 1] = s; return tuple(v)
    kd, l = lab
    return {'C': (2, 1, z), 'At0': (2, 2, z), 'D0': (2, 2, z), 'At': (3, 1, e(l, 1) if l else z),
            'L0': (1, 1, e(l, -1) if l else z), 'Le': (1, 1, e(l, -1) if l else z), 'Lp': (2, 0, z),
            'D': (3, 1, e(l, -1) if l else z)}[kd]


def main():
    ok = True
    t0 = time.time()
    # 1. weights
    for N in range(2, 7):
        R = Ring(N, mv=True)
        P, aux = build(R)
        W = [weight_of_var(nm, N) for nm in R.names]
        bad = 0
        for lab, p in P.items():
            want = printed_weight(lab, N)
            for m in p.d:
                a = b = 0; v = [0] * N
                for q, ex in R.decode(m):
                    a += ex * W[q][0]; b += ex * W[q][1]
                    for i in range(N):
                        v[i] += ex * W[q][2][i]
                if (a, b, tuple(v)) != want:
                    bad += 1
        print(f'1. Lemma 4.35 weights, N={N}, masses variables: monomials with a wrong weight: {bad}', flush=True)
        ok = ok and bad == 0
    # 2. kappa-forms
    for N in range(2, 7):
        R = Ring(N, mv=True)
        P, X = build(R)
        L = range(1, N + 1)
        s0, s, t, x, y, v, w, d, d0, xi, eta, k0, k = (X[n] for n in ('s0', 's', 't', 'x', 'y', 'v', 'w', 'd', 'd0', 'xi', 'eta', 'k0', 'k'))
        good = True
        for l in L:
            r1 = k0 * x[l] - (d[l] + 4 * s0 * y[l] + 4 * v[l] * xi[l])
            r2 = k[l] * v[l] - (d[l] + 4 * x[l] * eta[l] + 4 * psum(t[l, m] * s[m] * (eta[l] - v[m]) for m in L if m != l))
            r3 = k[l] * w[l] - (d0 + 4 * psum(w[m] * (x[m] + y[m]) for m in L if m != l)
                                + 4 * psum(t[m, mm] * w[m] * w[mm] for m in L for mm in L if m < mm and l not in (m, mm))
                                + 4 * psum(s[m] * (xi[m] - t[l, m] * w[l]) for m in L if m != l))
            good = good and P[('L0', l)] == r1 and P[('Le', l)] == r2 and P[('Lp', l)] == r3
        print(f'2. kappa-forms (4.19), N={N}, masses and t variables: P(L0_l), P(Le_l), P(Lp_l) equal the printed forms: {good}', flush=True)
        ok = ok and good
    # 2b. S_N-equivariance pi P_r = P_{pi r} (masses 1), generators (1 2) and the N-cycle
    for N in (4, 5, 6):
        R = Ring(N)
        P, _ = build(R)
        good = True
        for perm in ({1: 2, 2: 1}, {l: l % N + 1 for l in range(1, N + 1)}):
            pi = lambda l: perm.get(l, l)

            def img(name):
                if name in ('k0', 'a0', 'd0', 'z3'):
                    return name
                if name[0] == 't':
                    l, m = map(int, name[1:].split('_'))
                    a_, b_ = sorted((pi(l), pi(m)))
                    return f't{a_}_{b_}'
                return f'{name[0]}{pi(int(name[1:]))}'
            for lab, p in P.items():
                lab2 = (lab[0], pi(lab[1]) if lab[1] else 0)
                q = {}
                for m, c in p.d.items():
                    q[R.mono([(img(R.names[i]), e) for i, e in R.decode(m)])] = c
                good = good and q == P[lab2].d
        print(f'2b. S_N-equivariance pi P_r = P_(pi r), N={N}, generators (1 2) and the N-cycle: {good}', flush=True)
        ok = ok and good
    # 3. orbit convention
    ents, _ = load_entries(CERT)
    for N in (2, 3):
        R = Ring(N)
        P, _ = build(R)
        Qs = certificate(R, P, multipliers(R, ents))
        Qe = certificate(R, P, multipliers(R, ents, every_map=True))
        negs = [c for c in Qe.d.values() if c < 0]
        print(f'3. N={N}: Definition 4.37 (each image once): negatives {sum(1 for c in Qs.d.values() if c < 0)}; '
              f'every injective map counted: {len(negs)} negative coefficients, smallest {min(negs) if negs else None}', flush=True)
        if N == 2:
            ok = ok and len(negs) == 53 and min(negs) == -6144
    # 4. sign perturbations.  Flipping the -16 tails of (D_0), (D_l) lowers P_D by a polynomial with positive
    # coefficients; since lambda_D < 0 this only adds positive terms to Q (the one-sided use of Remark 4.43(a)),
    # so these two flips are expected NOT to break the certificate; all other flips must break it.
    perts = ['At_A0Al', 'Le_s0', 'L0_eta', 'Lp_sxi', 'S_beta_eta', 'D_sig2a', 'D0_sig2a', 'D_tail', 'D0_tail']
    one_sided = {'D_tail', 'D0_tail'}
    for pz in perts:
        res = []; dpos = True
        for N in (2, 3):
            R = Ring(N)
            P, _ = build(R, pert=frozenset([pz]))
            Q = certificate(R, P, multipliers(R, ents))
            neg = sum(1 for c in Q.d.values() if c < 0)
            res.append((N, neg, min(Q.d.values())))
            if pz in one_sided:
                P0, _ = build(R)
                Q0 = certificate(R, P0, multipliers(R, ents))
                dpos = dpos and all(c > 0 for c in (Q - Q0).d.values()) and len((Q - Q0).d) > 0
        broken = all(r[1] > 0 for r in res)
        if pz in one_sided:
            print(f'4. perturbation {pz}: (N, negative coefficients, smallest) = {res}; not broken, and Q_pert - Q has only '
                  f'positive coefficients (one-sided use of (D)): {dpos}', flush=True)
            ok = ok and (not broken) and dpos
        else:
            print(f'4. perturbation {pz}: (N, negative coefficients, smallest) = {res}; certificate broken: {broken}', flush=True)
            ok = ok and broken
    print('ALL EXTRA CHECKS PASS' if ok else 'SOME EXTRA CHECK FAILED', f'({time.time() - t0:.1f}s)')
    return ok


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
