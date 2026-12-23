Curated by Paata Ivanisvili

# AUDIT — target `bandlimited-variance-lebesgue` (N094; follow-up to item (9))

Origin: remark R3 of hostile audit A of `targets/bandlimited-variance-upper/` (VERIFIED 11:33 PT as N094 item (9)): the first bound
of (9), Var N(f_T) ≤ CT^m(1 + T^m∬|K̃_T|), gives T^{(3m−1)/2} on every closed manifold once the Lebesgue constants of the band
projector are ≲ T^{(m−1)/2}. Constructor A is the constructor of `bandlimited-variance-upper` (bc-e521c3b0), sent at 11:31 PT.

## Constructor A (bc-e521c3b0; delivered 11:45 PT)
`constructor_A.md` md5 1d2e9fb440c6cd7f61aa50d3ca15d4d3, 428 lines; code `code_A/tail_check_s2.py` (md5 a280010e…) with output
`code_A/tail_check_s2_output.txt` (md5 3b89ca3c…).

**STATUS: PROVED** for (L1) and (L2) on every closed manifold, every smooth V, every 0 ≤ α < 1 (both conventions at α = 0); (L3)
conditional on (V1), which is now verified (N094 item (9)).

**Theorem L.** (L1) sup_x ∫_M |K_T(x,y)| dV(y) ≤ CT^{(m−1)/2} for T ≥ 1. (L2) min_x K_T(x,x) > 0 and ∬|K̃_T| ≤ CT^{−(m+1)/2} for
T ≥ T_1. (L3) Var N(f_T), Var Ω(f_T) ≤ CT^{(3m−1)/2} for T ≥ T_0.

**Ledger:** L0 band projector = difference of two spectral projectors of Q = (P+c)^{1/2} [proved]; A sharp local Weyl law for Q
(Avakumović, Levitan, Hörmander 1968, with Seeley 1967 for Q a classical ψDO) and its unit-window bound W_k(x) ≤ C(1+k)^{m−1}
[cited; theorem numbers not checked in the sources]; L-FPS finite propagation speed for cos(tQ) [proved, energy method]; L-M
multiplier bound and L-S support of the smoothed kernel in d ≤ r/2 [proved]; L-T L² tail ∫_{d>r/2}|χ_λ(x,·)|² ≤ Cλ^{m−1}/r for
1/λ ≤ r ≤ r_0 [proved, given A]; L1 Cauchy–Schwarz on dyadic shells [proved, given A]; LW K_T(x,x) = (2π)^{−m}ω_m(1−α^m)T^m + O(T^{m−1})
[proved, given A]; L2 [proved, given A]; L3 [conditional on (V1), now verified]; numerics on S² (tail ratio 0.137;
Λ(λ)/λ^{1/2} from 1.39 to 1.57, towards Gronwall's constant 1.596) [numerical].

**Route:** the finite-propagation-speed argument of Sogge (Math. Res. Lett. 9 (2002), §3) at δ = 0, p = 1, on a closed manifold:
smoothing at every dyadic scale r ∈ [1/λ, r_0] with Fourier support in |t| < r/2, orthogonality with the unit-window Weyl bound, and
Cauchy–Schwarz on shells. The Hadamard parametrix suggested by audit R3 is not needed.

**Literature (constructor):** (L1) KNOWN (classical: Hörmander's method; Colzani–Travaglini, J. Funct. Anal. 96 (1991), per the zbMATH
review — primary source NOT read; Sogge 2002 for the method). (L3) NEW AS FAR AS WE CAN TELL (combines the verified (V1) with (L1)).

**Proposed sheet text (§8):** an upgrade of item (9) rather than a new item: the statement becomes sup_x∫|K_T| ≲ T^{(m−1)/2}, so
∬|K̃_T| ≲ T^{−(m+1)/2} and Var N, Var Ω ≲ T^{(3m−1)/2} on every closed manifold; proof in brief, credit, "What remains", header and
audit-record line adjusted; bibitem Sze deleted (no longer cited), Hor68, See67, Sog02 added.

**Launched 11:48 PT:** hostile audit A (bc-12209c6d, fresh auditor) → `audit_hostile_A.md`, `code_audit_A/`; blind reconstruction A, level 1
(bc-56786bad, fresh), brief `blind_statements_A.md` (claims P1–P5) → `blind_reconstruction_A.md`, `code_blind_A/`. Both due about 13:15 PT.

## Blind reconstruction A, level 1 (bc-56786bad; delivered 12:08 PT)
`blind_reconstruction_A.md` md5 cb958aa45ca22823e8c22ec9e6bdfd8f, 326 lines; code `code_blind_A/sphere_lebesgue.py` and
`code_blind_A/torus_potential_lebesgue.py`, each with its `.out`. Reading record: the brief, `ROLES.md` and the N094 sheet only (file
names listed, none opened, in the two allowed verified folders); third-party sources kept in /tmp. No forbidden file opened.

- **P1 VALID** (own proof, independent route in its details): Q = (P+c)^{1/2}; 1_{[0,λ]}(Q) = smoothed part (multiplier with Fourier
  support in |t| < ε) + remainder concentrated within O(1) of λ. Remainder: Cauchy–Schwarz on M with the sharp cluster bound
  Σ_{a≤ν_j<a+1} φ_j(x)² ≤ C(1+a)^{m−1}, from Hörmander, Acta Math. 121 (1968), Theorem 5.1 (5.3) / Theorem 1.1, applied to the
  order-2 operator −Δ+V+c (hypotheses checked against the journal version). Smoothed part: finite propagation speed (own energy
  proof) puts it in d < ε; a second use shows that off B(x,r) it equals a multiplier of size O(log(2/r)(1+r|τ−λ|)^{−k}), so its L²
  mass outside B(x,r) is O(log²(2/r)λ^{m−1}/r); Cauchy–Schwarz on dyadic shells gives λ^{(m−1)/2}. No parametrix, no hypothesis on
  geodesics; constants depend on (M,g,V) only.
- **P2 VALID**: the same theorem of Hörmander gives K_T(x,x) = (2π)^{−m}ω_m(1−α^m)T^m + O(T^{m−1}) uniformly in x (both α = 0
  conventions); then |K̃_T| ≤ |K_T|/min K_T(x,x) and P1 give ∬|K̃_T| ≤ CT^{−(m+1)/2}.
- **P3 VALID** given the first bound of item (9) (verified 11:33 PT; not re-verified by the blind, as the brief allowed). For Ω the
  blind does not import item (7): a.s. 0 is a regular value (Sard, using K_T(x,x) > 0), and deterministically 0 ≤ N − Ω + 1 ≤ b_1(M;ℚ)
  (graph of nodal components and domains, injective map of its cycle space into H_1(M;ℚ)); hence Var Ω ≤ 2 Var N + 2b_1².
- **P4 VALID** (own proof): the kernel is c_n P_n^{(m/2,m/2−1)}(x·y), c_n ≍ n^{m/2}; Darboux's formula (DLMF 18.15.4_5, v1.2.9) on
  [π/4, 3π/4] gives ∫|K_T| ≥ c n^{(m−1)/2}. Exact citation also found and checked: Kushpel, arXiv:1505.00190, Theorem 1 (sharp
  asymptotics on S^d, d ≥ 2).
- **P5:** the P3 part is confirmed (no published o(T^{2m}) bound with a rate for Var N(f_T) on a general closed manifold; web
  searches and OpenAlex, 111 works citing Nazarov–Sodin 2016 matching "variance", 50 titles checked). The P1 part is **not certified**:
  Colzani–Travaglini (J. Funct. Anal. 96 (1991), 1–30) could not be obtained (publisher blocks automated access, no open copy); by
  its zbMATH review, its Theorems 1–2 give sharp L¹/L^∞ estimates of Riesz means R^δ_Λ, δ ≥ 0, for positive self-adjoint elliptic
  second-order operators on compact manifolds without boundary, which would cover P+c, but no statement or theorem number is
  certified. Verified print sources cover special manifolds only (Kushpel: compact rank-one symmetric spaces; Gronwall 1914 for 𝕊²
  as cited by Kushpel; Giulini–Travaglini 1986, compact Lie groups, abstract only).
- Numerics (evidence only): S², S³ reproducing identity to 6 digits; L¹/n^{(m−1)/2} at n = 256: 1.562 (m = 2; Kushpel's constant
  1.596), 0.815 (m = 3; 0.811). Flat T² with V = 2cos x₁ + cos(x₁+2x₂), exact diagonalization: at α = 0, max_x L¹/T^{1/2} stays in
  1.95–1.97 for T = 4..20; at α = 0.5 it creeps from 2.03 to 2.19 (pre-asymptotic, within the triangle-inequality bound from α = 0).

**Coordinator note on P5.** P1 is a credit question, not a mathematical one: both the constructor and the blind prove it, by
independent write-ups of the same finite-propagation-speed method. Until a primary source is read, the sheet must not attribute P1
to a theorem number; it may say that bounds of this order are classical (Hörmander's method; Sogge 2002 for the dyadic argument;
special manifolds: Gronwall, Kushpel) and that Colzani–Travaglini 1991 treat the general case according to its review.

## Hostile audit A (bc-12209c6d; delivered 12:18 PT)
`audit_hostile_A.md` md5 adac7a02e06c0795b2226a6f3fb086be, 387 lines; code `code_audit_A/` (`sphere_bands.py`, `torus_potential.py`,
`torus_tail_v0.py`, each with its output). md5 of `constructor_A.md` unchanged from start to end.

**VALID WITH FIXES.** (L1), (L2), (L3) hold on every closed manifold, for every smooth V and every 0 ≤ α < 1, with the sheet's band.
Every step of §§2–5 was checked line by line; no gap. (L3) is unconditional, since (V1) is the verified first bound of item (9). All
six fixes concern the proposed sheet text:
- **F1** cite the sharp local Weyl law as [Hörmander 1968, Theorem 1.1] for the second-order operator −Δ_g + V + c (elliptic, formally
  positive); Seeley's theorem is not needed.
- **F2** the multiplier to be smoothed is the even indicator 1_{[−λ,λ]} (with 1_{[0,λ]} the kernel of g(Q) is not supported near the
  diagonal); the lower projector is strict, onto [0, λ_−); window bound (1+k)^{m−1}.
- **F3** the old sentence on the blind reconstruction is restricted to the first bound of (9).
- **F4** credit: the L² bound is [Hörmander 1969, Theorem 6.1] with the remainder of [Hörmander 1968, Theorem 1.1]; (L1) itself is in print
  in [Seeger 1991, p. 472] (Riesz means of the square root of a positive second-order elliptic operator, order 0 ≤ δ < (m−1)/2, after
  Christ–Sogge); Colzani–Travaglini 1991 described neutrally (primary source still not read).
- **F5** keep "The same bounds hold for Var Ω" (both bounds). **F6** bibliography: Sze out; Hor68, Hor69, Sog02, Seeg91 in.
Remarks R1–R6 optional; R5: on round spheres with α = 0 the Lebesgue constants are of exact order T^{(m−1)/2}.
Numerics reproduced and extended (𝕊², 𝕊³ bands; 𝕋² with a potential that has 4 negative eigenvalues; negative controls grow at the
predicted rates). Novelty of (L3): fresh searches of 21 December 2026, NEW AS FAR AS WE CAN TELL.

## Coordinator verdict (12:35 PT): VERIFIED
Both checks passed: hostile audit A (VALID WITH FIXES, sheet text only) and blind reconstruction A, level 1 (P1–P4 VALID with its own
proofs). The credit question left open by the blind (P5, the source of the L¹ bound) is settled by the audit's reading of
Hörmander 1968/1969 and Seeger 1991. The two proofs of (L1) use the same method (finite propagation speed, unit-window Weyl bound, dyadic
Cauchy–Schwarz) in different arrangements: the constructor smooths at every dyadic scale r, the blind once at a fixed scale with a
second use of finite propagation speed for the L² mass outside B(x, r).

**Recorded:** N094 item (9) upgraded: sup_x∫|K_T(x,y)|dV(y) ≤ CT^{(m−1)/2}, hence ∬|K̃_T| ≤ CT^{−(m+1)/2} and Var N(f_T), Var Ω(f_T) ≤
CT^{(3m−1)/2} on every closed manifold. All corrections (a)–(j) of `audit_hostile_A.md` §6 applied. Two additions by the coordinator: the
multiplier is called h (the letter g is the metric), and a sentence says that the L¹ bounds are sharp on 𝕊^m for V = 0, α = 0 (claim P4 of
the blind; Gronwall 1914 for m = 2, Kushpel, arXiv:1505.00190, Theorem 1), so that this route gives no smaller exponent there. The sheet
stays half: the order of the variance between T^m and T^{(3m−1)/2} is open. TARGET CLOSED.
