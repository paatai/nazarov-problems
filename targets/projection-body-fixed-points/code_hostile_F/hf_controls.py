"""Hostile audit F: negative controls for my verifier on cert_uniform.json instantiated for N lines (default N = 5).
  (1) one orbit coefficient changed by +1 or -1 (random entries)  -> rejected, unless the perturbed certificate is itself
      valid (re-expanded with python-flint);
  (2) all multipliers of one residual type dropped                 -> must be rejected;
  (3) the residuals changed by a plausible derivation slip, certificate unchanged -> rejected if the certificate uses the term:
      noTAA     At0 without the pair term 4 sum t_lm A_l A_m of the face of Pi K at e3,
      Dsign     D_l with +16 sum t_lm s_m^2 zeta_m instead of -16,
      sigma0    L0_l with kappa_0 x_l instead of sigma_0 x_l,
      noGamDel  D_l without the cross term 4 gamma_l delta_l.
Usage: python3 hf_controls.py [N]
"""
import sys
import random
import hf_poly as hp
import hf_system as hs
import hf_verify as hv

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
cert, keys5, _ = hv.load_cert('../code_F/cert_uniform.json')
base = [(hs.from_F_res(r), tuple((keys5[i], ex) for i, ex in enumerate(vec) if ex), cf)
        for r, vec, cf in cert['orbit_multipliers']]
ring, P = hs.poly_system(N, 'one')
V = ring.var
L = range(1, N + 1)


def run(entries, Psys):
    Q, _ = hv.expand_own(ring, Psys, hv.expand_orbits(entries, N))
    neg = sum(1 for c in Q.values() if c < 0)
    return bool(Q) and neg == 0, neg, len(Q)


ok0, neg0, n0 = run(base, P)
print(f'baseline N = {N}: accepted {ok0} (negative coefficients {neg0}, {n0} monomials)')
rng = random.Random(20261210)
picks = rng.sample(range(len(base)), 30)
acc = []
for i in picks:
    for d in (1, -1):
        ent = list(base)
        r, it, c = ent[i]
        ent[i] = (r, it, c + d)
        ok, neg, _ = run(ent, P)
        if ok:
            acc.append((i, d, ent))
print(f'(1) 60 perturbed certificates (30 entries, coefficient +1 / -1): accepted {len(acc)} of 60')
for i, d, ent in acc:
    r, it, c = base[i]
    mult = hv.expand_orbits(ent, N)
    QB = hv.expand_flint(hs.all_keys(N, 'one'), 'one', N, mult)
    print(f'    accepted: entry {i} ({r}, {[(k, e) for k, e in it]}, c = {c} -> {c + d}); flint expansion: '
          f'{len(QB)} monomials, min coefficient {min(QB.values())} (a valid certificate as well: slack of the LP vertex)')
res2 = {}
for typ in ('C', 'At0', 'At', 'L0', 'Lp', 'Le', 'D0', 'D'):
    ok, neg, _ = run([e for e in base if e[0][0] != typ], P)
    res2[typ] = (ok, neg)
print('(2) one residual type dropped: ' + ', '.join(f'{t}: accepted {o} ({n} negative)' for t, (o, n) in res2.items()))


def th(l, m):
    return V(('t', min(l, m), max(l, m)))


Al = {l: hp.add(V(('a', l)), hp.scal(4, V(('w', l))), hp.scal(4, V(('v', l))), hp.const(4)) for l in L}
zeta = {l: hp.add(V(('e', l)), hp.psum(hp.mul(th(l, m), V(('a', m))) for m in L if m != l)) for l in L}
H0 = hp.add(V(('z', 3)), hp.psum(V(('v', l)) for l in L), hp.const(1))
xi = {l: hp.add(V(('y', l)), hp.psum(hp.mul(th(l, m), V(('w', m))) for m in L if m != l)) for l in L}
variants = {
    'noTAA': {('At0',): hp.scal(4, hp.psum(hp.mul(th(l, m), Al[l], Al[m]) for l in L for m in L if l < m))},
    'Dsign': {('D', l): hp.scal(-32, hp.psum(hp.mul(th(l, m), zeta[m]) for m in L if m != l)) for l in L},
    'sigma0': {('L0', l): hp.scal(-4, hp.mul(H0, V(('x', l)))) for l in L},
    'noGamDel': {('D', l): hp.scal(4, hp.mul(hp.scal(4, hp.add(V(('x', l)), V(('y', l)))), hp.scal(4, xi[l]))) for l in L},
}
for name, corr in variants.items():
    P2 = dict(P)
    for rk, dp in corr.items():
        P2[rk] = hp.add(P[rk], dp)
    ok, neg, nm = run(base, P2)
    print(f'(3) system variant {name}: accepted {ok} ({neg} negative coefficients of {nm})')
