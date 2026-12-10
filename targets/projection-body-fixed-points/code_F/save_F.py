"""Write an exact orbit-form certificate (pickle from run_F1.py / run_Fn.py) as per-residual integer multipliers (JSON).

Usage: python3 save_F.py PICKLE OUT_JSON N [homog]
With 'homog', the masses sq, s_l are re-inserted: every multiplier term c*m of residual r is multiplied by the mass
monomial that makes m*P_r homogeneous of one common multidegree D in the Z^6 (generally Z^(2+N)) grading; D is chosen
minimal with all mass exponents >= 0.  The resulting identity holds for arbitrary masses (and arbitrary thetas).
"""
import sys
import json
import math
import pickle
import sysF
import lpF

pkl, out, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
homog = len(sys.argv) > 4 and sys.argv[4] == 'homog'
d = pickle.load(open(pkl, 'rb'))
names, rnames, cols, lam = d['names'], d['rnames'], d['cols'], d['lam']
den = 1
for v in lam.values():
    if v != 0:
        den = den * v.denominator // math.gcd(den, v.denominator)
lamI = {j: int(v * den) for j, v in lam.items() if v != 0}
g = 0
for v in lamI.values():
    g = math.gcd(g, v)
lamI = {j: v // g for j, v in lamI.items()}
mult = {n: {} for n in rnames}
for j, v in lamI.items():
    for r, m in cols[j]:
        dd = mult[rnames[r]]
        dd[m] = dd.get(m, 0) + v
mult = {n: {m: c for m, c in dd.items() if c} for n, dd in mult.items()}
VARS = list(names)
if homog:
    Pv, ringv = sysF.build(N, 'vars', 'vars')
    Wv = [lpF.weight(nm, N) for nm in ringv.names]
    RW = {}
    for nm, p in Pv.items():
        ws = {lpF.mono_weight(m, Wv) for m in p}
        assert len(ws) == 1
        RW[nm] = ws.pop()
    W = [lpF.weight(nm, N) for nm in names]
    tot = {}
    for nm, dd in mult.items():
        for m in dd:
            tot[(nm, m)] = [a + b for a, b in zip(lpF.mono_weight(m, W), RW[nm])]
    # mass monomial sq^j * prod s_l^{k_l} has weight (sum k, j; k_1..k_N): need D - tot = that, all >= 0
    Dr = [max(t[2 + l] for t in tot.values()) for l in range(N)]
    r0 = max(Dr)
    Dr = [r0] * N            # keep the target S_N-invariant
    BT = max(t[1] for t in tot.values())
    # BA - tot[0] = sum_l (r0 - tot[2+l]) must be constant (homogeneity) -> check
    BAs = {t[0] + sum(r0 - t[2 + l] for l in range(N)) for t in tot.values()}
    assert len(BAs) == 1, BAs
    BA = BAs.pop()
    VARS = list(names) + ['sq'] + [f's{l+1}' for l in range(N)]
    newmult = {}
    for nm, dd in mult.items():
        nd = {}
        for m, c in dd.items():
            t = tot[(nm, m)]
            j = BT - t[1]
            ks = [r0 - t[2 + l] for l in range(N)]
            assert j >= 0 and min(ks) >= 0
            nd[tuple(m) + (j,) + tuple(ks)] = c
        newmult[nm] = nd
    mult = newmult
    print(f'homogenized: Q has multidegree (BA, BT; r) = ({BA}, {BT}; {r0})')
outd = {'description': f'(P_n) certificate, N = {N} lines on E_3, theta_lm independent variables, '
                       f'masses {"variables (homogenized)" if homog else "equal to 1"}',
        'lines': N, 'theta': 'independent variables t_lm (l < m)', 'variables': VARS, 'equations': rnames,
        'multipliers': {n: [[list(m), c] for m, c in sorted(dd.items())] for n, dd in mult.items()}}
json.dump(outd, open(out, 'w'), separators=(',', ':'))
nterms = sum(len(v) for v in mult.values())
print(f'wrote {out}: {len(lamI)} orbit multipliers, {nterms} multiplier terms, max |coef| {max(abs(c) for c in lamI.values())}')
for n in rnames:
    print(f'  {n}: {len(mult[n])} terms', end=';' if n[-1] != str(N) else '\n')
print()
