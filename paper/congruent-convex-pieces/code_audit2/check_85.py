# Curated by Paata Ivanisvili
"""Paper audit 2: Section 8.5 in detail.  Every shape with |g|+|h| <= 2p, all values of the sides, and all sums of sides equal to L."""
exec(open('check_2p.py').read().split("for p in (5, 7, 11, 13, 17, 19, 23):")[0])
for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
    n = 2*p; ev = [(g, h) for g in range(-n, n+1, 2) for h in range(-n, n+1, 2) if abs(g)+abs(h) <= n]
    for th in (30, 90, 150):
        eps = 1 if th == 90 else -1; al, be = {90: (Z(F(1, 2), F(1, 6)), Z(F(1, 2), F(-1, 6))), 30: (Z(1, F(1, 3)), Z(1, F(-1, 3))), 150: (Z(0, F(1, 3)), Z(0, F(-1, 3)))}[th]
        for g, h in ev:
            M, N = F(g+eps*h, 2), F(g-eps*h, 2)
            if M == 0: continue
            sq = sqrtZ((M*N-3*p)**2-M*M*N*N)
            if sq is None or sq.v == 0: continue
            for sg in (1, -1):
                rho = (Z(3*p-M*N)+sg*sq)*(1/M**2); X, Y = rho, Z(1); L3 = M*X+N*Y
                if not (rho.pos() and L3.pos()): continue
                ac, bd, a_c, b_d = al*Y, (al-1)*Y, be*X, (Z(1)-be)*X; s = [(ac+a_c)*F(1, 2), (b_d+bd)*F(1, 2), (ac-a_c)*F(1, 2), (b_d-bd)*F(1, 2)]
                if not all(q.pos() for q in s): continue
                assert abs(g)+abs(h) == n and p in (abs(M), abs(N)), (p, th, g, h)          # claim: equality, |M| = p or |M'| = p
                # sides with the value 1 on the boundary: type I (kappa = sgn g): a, d with value sgn g; type II: b has the value of eps*sgn h, c the opposite one
                allowed = [g > 0, eps*h > 0, eps*h < 0, g > 0]; S = [x for x in sums(s, L3*F(1, 3), n) if all(a or not y for a, y in zip(allowed, x))]
                least = min((sum(x) for x in S), default=None); pure = bool(S) and all(x[0] == x[3] == 0 or False for x in S)
                note = 'only sides %s' % '/'.join(c for c, a in zip('abcd', allowed) if a) if not (allowed[0]) else ''
                if allowed[0]: assert least is None or least >= p, (p, th, g, h, S)
                print('p=%d theta=%d g=%d h=%d  M=%s M\'=%s  sides allowed on the boundary %s  sums: %d, least number of sides %s %s' % (p, th, g, h, M, N, ''.join(c for c, a in zip('abcd', allowed) if a), len(S), least, note))
print('with sides a, d allowed: always at least p sides on every side of the triangle')
