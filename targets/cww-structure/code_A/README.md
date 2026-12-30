Curated by Paata Ivanisvili

# Programs for `constructor_A.md` (N034)

Needed: Python 3 with python-flint (ball arithmetic, class `arb`); `selfcheck.py` also uses mpmath, and the three `recheck_*.py` use numpy, scipy and mpmath but not python-flint. Everything runs on one core.
Start every program from this directory, for example `OMP_NUM_THREADS=1 nice -n 10 python3 cert_zones.py > cert_zones_output.txt`.

Certified programs (every line marked ok/True is an inequality between balls, i.e. a rigorous statement; a comparison with an undefined ball counts as false, and an undefined ball in a minimum or maximum stops the program):

| program | statement in the text | log | time |
|---|---|---|---|
| `cert_fourpoint.py` | Lemma 2.2: (B'), (FI) and the constants used there | `cert_fourpoint_output.txt` | 1 min |
| `cert_chain.py` | Proposition 3.1 (contact chain, T_j, z_j, V_j^*, c_*) | `cert_chain_output.txt` | 5 s |
| `cert_zones.py` | (Z0)-(Z12) for the zones i=0,...,9 one by one and for all i>=10 at once: Prop. 4.1, 5.1, 6.3, 7.2 | `cert_zones_output.txt` | 4-15 min |
| `cert_left.py` | (G1), (G2) and p_c in Theorem 8.1 ((G0) is an additional check that is not used) | `cert_left_output.txt` | 10 s |

`zonelib.py` is the library of the scaled functions: with a=√3-Tθ_a, b=√3-Tθ_b it encloses R/T⁴, P/T⁴, (√3-M)/T, ψ/(φ(√3)T⁵), their derivatives, in a form that is regular at T=0; the ball T∈[0,T_10] is allowed.
`cert_zones.py 0 1` runs only the zones 0 and 1.

Names in `cert_zones.py` and in the text: `zm`=z^-, `zL`=z^L, `zrho`=z^ρ, `zc`=z^c, `zeta`=ζ, `yh`,`yq`=the points y,y' for p_{1/2},p_{3/4}; `Lam`=Λ_i, `Lp`=Λ'_i, `V`=V_i^*/(φ(√3)T⁵), `rat`=T_{i+1}/T_i, `thm`=(√3-M)/T.
What is checked: (Z0) K_i>20 sup|g_a|; (Z1) curvature of H_{i+1} on J_{i+1}; (Z1b) a(b) stays in J_i^R; (Z2) K_{i+1}, window of J_{i+1}^R; (Z3a)-(Z3g) curvature on all levels, single crossing, M-concavity; (Z4) q_{i+1}<ρ_{i+1}; (Z5),(Z5a),(Z5b),(Z5c) λ(r_i)≤Λ'_i, r_i>a_i, size of P, gains;
(Z6) left end of J_{i+1}; (Z7) right end of J_{i+1}^L; (Z8),(Z8b),(Z9) a∈I_i, b≥√3; (Z10) a in the gap, b≥√3; (Z11) b between J_{i+1}^L and √3; (Z12) a∈I_{i+1} to the left of J_{i+1}^R.

Numerical programs (floating point, not part of the proof):

| program | purpose | log |
|---|---|---|
| `arcs.py` | construction of the arcs I_s with 50 digits (module) | - |
| `arc_table.py` | end points of the arcs of level ≤2 (table in section 11) | `arc_table_output.txt` |
| `table_values.py` | 𝔹(x) at 14 points, compared with the certified enclosures of the earlier paper | `table_values_output.txt` |
| `check_defect.py` | direct test of the Bellman inequality for the constructed function: minimum over all pairs (a,b) for 96 points x | `check_defect_output.txt` |
| `recheck_zones.py` | second, independent implementation of the zone inequalities (Z1),(Z2),(Z4)-(Z12) for i=0,1,2,3 with plain unscaled formulas; prints the true margins | `recheck_zones_output.txt` |
| `recheck_limit.py` | the same for the limit i→∞ (polynomial formulas) | `recheck_limit_output.txt` |
| `recheck_trees.py` | Lemma 5.1 (curvature, single crossing, M-concavity) computed directly on the levels 1-5 (it imports the two programs above; the log contains only its own lines) | `recheck_trees_output.txt` |
| `selfcheck.py` | random tests of the identities and inequalities of sections 1, 2, 5 | `selfcheck_output.txt` |
