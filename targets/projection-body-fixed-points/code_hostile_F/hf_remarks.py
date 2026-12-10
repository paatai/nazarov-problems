"""Hostile audit F: the exact facts of constructor_F.md 5.5 about the certificate files, with my orbit expansion.
  - cert_uniform.json, N = 2..10: lambda_D0 = -12 A_0 and lambda_Dl = -12 A_l - 24 alpha_l (masses 1), and the multipliers of
    D0, D_l, Lp_l have only nonpositive coefficients;
  - cert_P5_free.json: multipliers of D_l nonpositive, D0 unused.
"""
import hf_poly as hp
import hf_system as hs
import hf_verify as hv

cert, keys5, _ = hv.load_cert('../code_F/cert_uniform.json')
entries = [(hs.from_F_res(r), tuple((keys5[i], ex) for i, ex in enumerate(vec) if ex), cf)
           for r, vec, cf in cert['orbit_multipliers']]
ok = True
for N in range(2, 11):
    ring = hp.Ring(hs.all_keys(N, 'one'))
    V = ring.var
    L = range(1, N + 1)
    mult = hv.expand_orbits(entries, N)
    lam = {rk: {ring.mono_from_exps(m): c for m, c in d.items()} for rk, d in mult.items()}
    A0 = hp.add(V(('a', 0)), hp.scal(4, hp.psum(V(('x', l)) for l in L)),
                hp.scal(4, hp.psum(V(('t', l, m)) for l in L for m in L if l < m)))
    c0 = lam.get(('D0',), {}) == hp.scal(-12, A0)
    cl = all(lam.get(('D', l), {}) == hp.add(hp.scal(-12, hp.add(V(('a', l)), hp.scal(4, V(('w', l))), hp.scal(4, V(('v', l))),
                                                                hp.const(4))),
                                             hp.scal(-24, hp.add(hp.const(1), V(('v', l))))) for l in L)
    sg = all(c <= 0 for rk, d in lam.items() if rk[0] in ('D0', 'D', 'Lp') for c in d.values())
    ok &= c0 and cl and sg
    print(f'N = {N}: lambda_D0 = -12 A0: {c0}; lambda_Dl = -12 A_l - 24 alpha_l for all l: {cl}; '
          f'D0, D_l, Lp_l multipliers nonpositive: {sg}')
cert1, keys1, _ = hv.load_cert('../code_F/cert_P5_free.json')
m1 = hv.multipliers(cert1, keys1, 4)
d_nonpos = all(c <= 0 for rk, d in m1.items() if rk[0] == 'D' for c in d.values())
d0_unused = not m1.get(('D0',))
ok &= d_nonpos and d0_unused
print(f'cert_P5_free.json: D_l multipliers nonpositive: {d_nonpos}; D0 unused: {d0_unused}')
print('REMARKS 5.5 CONFIRMED' if ok else 'REMARKS 5.5 NOT CONFIRMED')
