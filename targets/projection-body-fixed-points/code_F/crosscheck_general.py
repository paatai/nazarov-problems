"""General-N checks (N = n - 1 lines) supporting the all-n theorem of constructor_F.md.

(1) The residuals of verify_F.py (thetas variables, then specialized to random integers; masses variables) coincide, up to the
    sign convention, with the hostile auditor E's independent residuals (code_hostile_E/hv_cert.py, whose formulas the
    auditor's exact discrete model of K, Pi K, Pi^2 K confirms; model_Pn_ext.py runs that model for n = 7, 8, 9), N = 2..8.
(2) Every residual is homogeneous for the Z^(2+N) grading of section 1.2 (so the masses can be normalized to 1), N = 2..9.
(3) Line equations: each (L^0_l), (L^p_l), (L^e_l) has the form kappa * u - P with P a nonzero polynomial with nonnegative
    coefficients containing d0 or e_l (constructor E, Lemma 1.1(c)), N = 2..9 (masses variables, thetas variables).
(4) Locality of the auditor's implementation: setting its index-N variables (body variables and s_N) to zero gives its residuals
    for N - 1 lines (theta restricted), N = 3..8.
Prints ALL GENERAL CHECKS PASS.
"""
import os
import sys
import json
import random
import subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sysF  # noqa: E402


def weight(nm, N):
    """Z^(2+N) weight of a variable (table of constructor_F.md 1.2)."""
    z = [0] * (2 + N)
    if nm in ('sq', 'k0', 'z3'):
        z[1] = 1
    elif nm in ('a0', 'd0'):
        z[0] = 2
    elif nm[0] == 't' and len(nm) == 3:
        z[1 + int(nm[1])] -= 1
        z[1 + int(nm[2])] -= 1
    else:
        base, j = nm[:-1], 1 + int(nm[-1])
        z[0], z[1], z[j] = {'s': (1, 0, 1), 'w': (1, 0, 1), 'k': (1, 0, -1), 'x': (1, 0, -1), 'y': (1, 0, -1),
                            'a': (1, 1, 1), 'e': (1, 1, -1), 'v': (0, 1, 0)}[base]
    return tuple(z)


def mono_weight(m, W):
    return tuple(sum(ex * W[i][j] for i, ex in enumerate(m) if ex) for j in range(len(W[0])))


ok = True
# (1)
sys.path.insert(0, os.path.join(HERE, '..', 'code_hostile_E'))
from hv_cert import RingSP, residuals, all_names  # noqa: E402
rng = random.Random(2026)
for N in range(2, 9):
    th = [[0] * N for _ in range(N)]
    for l in range(N):
        for m in range(l + 1, N):
            th[l][m] = th[m][l] = rng.randint(2, 30)
    names_h = all_names(N)
    Ph = residuals(RingSP(names_h), N, th)
    out = subprocess.run([sys.executable, os.path.join(HERE, 'verify_F.py'), '--dump', str(N)], capture_output=True,
                         text=True, check=True).stdout
    D = json.loads(out)
    same = True
    for r, p in Ph.items():
        hv = {}
        for m, c in p.d.items():
            key = tuple(sorted((names_h[i], ex) for i, ex in enumerate(m) if ex))
            hv[key] = hv.get(key, 0) + c
        hv = {k: v for k, v in hv.items() if v}
        mine = {}
        for m, c in D[r]:
            cf, rest = c, []
            for nm, ex in m:
                if nm[0] == 't' and len(nm) == 3:
                    cf *= th[int(nm[1]) - 1][int(nm[2]) - 1] ** ex
                else:
                    rest.append((nm, ex))
            key = tuple(sorted(rest))
            mine[key] = mine.get(key, 0) + cf
        mine = {k: v for k, v in mine.items() if v}
        if mine != hv and mine != {k: -v for k, v in hv.items()}:
            same = False
            print('  differs:', N, r)
    print(f'(1) N={N}: verify_F residuals = hostile auditor E residuals (up to sign), random integer theta: {same}', flush=True)
    ok &= same
    if N >= 3:
        # (4) locality of the auditor's implementation: index-N variables set to zero gives its residuals for N - 1 lines
        names_m = all_names(N - 1)
        Pm = residuals(RingSP(names_m), N - 1, [row[:N - 1] for row in th[:N - 1]])
        drop = {i for i, nm in enumerate(names_h) if nm not in ('k0', 'a0', 'd0', 'z3', 'sq') and nm[-1] == str(N)}
        loc = True
        for r, p in Pm.items():
            restr = {}
            for m, c in Ph[r].d.items():
                if any(m[i] for i in drop):
                    continue
                key = tuple(sorted((names_h[i], ex) for i, ex in enumerate(m) if ex))
                restr[key] = restr.get(key, 0) + c
            restr = {k: v for k, v in restr.items() if v}
            low = {}
            for m, c in p.d.items():
                key = tuple(sorted((names_m[i], ex) for i, ex in enumerate(m) if ex))
                low[key] = low.get(key, 0) + c
            low = {k: v for k, v in low.items() if v}
            loc &= restr == low
        print(f'(4) N={N}: auditor residuals with index-{N} variables set to 0 = auditor residuals for N-1 lines: {loc}',
              flush=True)
        ok &= loc

# (2), (3)
for N in range(2, 10):
    P, ring = sysF.build(N, 'vars', 'vars')
    W = [weight(nm, N) for nm in ring.names]
    homog = all(len({mono_weight(m, W) for m in p}) == 1 for p in P.values())
    idx = {nm: i for i, nm in enumerate(ring.names)}
    good = True
    for l in range(1, N + 1):
        for res, kap, u, need in ((f'L0_{l}', 'k0', f'x{l}', ('d0', f'e{l}')), (f'Lp{l}', f'k{l}', f'w{l}', ('d0', f'e{l}')),
                                  (f'Le{l}', f'k{l}', f'v{l}', ('d0', f'e{l}'))):
            p = P[res]
            e = [0] * len(ring.names)
            e[idx[kap]] += 1
            e[idx[u]] += 1
            lead = tuple(e)
            if p.get(lead) != 1:
                good = False
            rest = {m: c for m, c in p.items() if m != lead}
            if not rest or any(c > 0 for c in rest.values()):
                good = False
            if not any(m[idx[nd]] == 1 and sum(m) == 1 for m in rest for nd in need):
                good = False
    print(f'(2) N={N}: all residuals homogeneous: {homog};  (3) line equations kappa*u = P(>=0, contains d0 or e_l): {good}',
          flush=True)
    ok &= homog and good
print('ALL GENERAL CHECKS PASS' if ok else 'GENERAL CHECK FAILURE')
