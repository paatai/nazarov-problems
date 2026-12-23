# AUDIT — saw-maximal-paths (P121-Q1 / N210)

(Added on 22 December 2026, 16:18 PT.) Since 16:10 PT the conjecture N210 is proved for every d >= 2 and every law with finite support, and so is (ML-Sat): sheet N210, Theorem 1 and Corollary 2; AUDIT.md of `targets/saw-maximal-paths-2` to `-5`. The entries below describe the state of 6-8 December 2026 ("Q1 open", "(ML-Sat) open", "N210 stays PARTIAL").

## Claims under audit (constructor A, written 2026-12-06 18:52 PT; `constructor_A.md`; never audited before 2026-12-08)
S1–S3 (M_n ≥ μn; every maximal SAW has ≥ κ_0 n turns, failure ≤ e^{−κ_0 n}); S4 (k bifurcations ⇒ |Π_max| ≥ 2^{⌈k/(2d+1)⌉}); S5–S7 (multi-valued map
principle; SAW-local maps with K options; counting bound); S8 ((Sat) ⇒ near-saturated case); S9–S11 (comparison identity, neutralising surgery, end
reservoir); S12 (combs), E1, E2 (explicit non-locality examples), S13 (tree no-go); S14 (d = 2, ν({max Θ}) ≥ 0.99: P(M_n ≤ n+1−m) ≤ 40^{−(m−1)} and
Q1 ⟺ (Sat)); S15 (conditional assembly (Sat) + (ML-A) + (ML-B) ⇒ Q1); §5.2 ((Sat) when (2d−1)q < 1 or q < p_c).

## Launched (2026-12-08 04:10 PT)
- Hostile audit (all claims + literature): bc-35020d9b… → `audit_hostile.md`.
- Blind reconstruction A, level 1 (A1 = S1–S3, A2 = S4, A3 = S5–S7, A4 = S8, A5 = S14; statements in the task message): bc-7ecd5acc… → `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (B1 = S10, B2 = S11, B3 = S12, B4 = S13, B5 = E1/E2, B6 = S15): bc-82d4d21b… → `blind_reconstruction_B.md`.
- Constructor B on the missing lemma (ML-Sat): bc-c4196916… → `constructor_B.md`.

## Blind reconstruction A, level 1 (bc-7ecd5acc…, `blind_reconstruction_A.md`), finished 2026-12-08 04:30 PT — recorded by the coordinator
All five claims **VALID** with complete own proofs (numerical checks found no counterexample):
- A1 (S1–S3) VALID: staircase + Hoeffding even gives e^{−0.17Δ²n} (stronger than Δ²n/16).
- A2 (S4) VALID: conflict degree ≤ 2d (two path neighbours, ≤ 2d − 2 turns sharing y*); greedy colouring.
- A3 (S5–S7) VALID once three implicit conditions are stated: 𝒮(ω) ≠ ∅, ε > 0, K ≥ 1; the exponent 2d + 3 + log_2 K comes out exactly.
- A4 (S8) VALID for every d and every ν.
- A5 (S14) VALID: (a) even in the stronger form P(M_n ≤ n+1−m) ≤ 92^{−m} (m disjoint closed *-connected barriers around 0; the outer-boundary lemma is
  proved in the file); (b) follows from A4 and (a).
No constant or hypothesis had to be weakened. Status: blind A passed.

## Blind reconstruction B, level 1 (bc-82d4d21b…, `blind_reconstruction_B.md`), finished 2026-12-08 04:40 PT — recorded by the coordinator
Own proofs and two independent exhaustive enumerations (#SAW_8 = 5916, #SAW_10 = 44100 reproduced):
- B1 (S10, neutralising surgery (a)–(f)) **VALID**.
- B2 (S11, end reservoir) **VALID** (cosmetic: Ψ is a partial operation; extend it by the identity to a map SAW_n → SAW_n).
- B3 (S12, combs) **VALID**. B4 (S13, tree no-go) **VALID** (needs only bq < 1 and finite Θ, via Cramér).
- B5 (E1, E2) **INVALID as stated**: all numbers hold (E1: |Π_max(ω)| = 19, |Π_max(ω^D)| = 2; E2: 230 and 364; Π_max(ω') = 210 walks through y + 138
  switches through (π_2, y*, π_4) + 16 of class (f)), but the E2 sub-claim "σ is not a switch at y of any ω-maximal walk" is FALSE: σ = τ^y for three ω-maximal
  walks τ (corners (2,−1), (4,−1), (4,1)). Correct wording: σ is not a switch σ̃^y of an ω-maximal σ̃ through (π_2, y, π_4) and is not ω-maximal (class (f)).
  What survives: failure of DKNPS-type locality (σ's excursion has ω-weight 0 ≠ 1); the same configuration has 14 class-(f) walks that are not a single switch
  of any ω-maximal walk at any vertex (e.g. (0,0),(1,0),(2,0),(2,1),(1,1),(1,2),(2,2),(2,3),(3,3),(3,2),(3,1)).
- B6 (S15) **VALID as an implication** (constants chosen R → δ_2 → c → K → δ), and the unconditional claim holds (bifurcations of π in ω' outside S are
  bifurcations in ω; (L1) ⟺ π ∈ Π_max(ω')). **But (ML-B) is FALSE as stated**, already for S = {y} (exhaustive check, d = 2, R = 2, n = 10, Θ = {0,1}:
  π = (0,0),…,(4,0),(4,1),…,(4,6), ω = 1 exactly on (0,0),(1,0),(3,0),(4,0),(4,1),(4,2),(2,−5),…,(2,−8), y = (4,0): y is 2-clean, g_y = 1 ≥ ω_y, yet
  σ = (0,0),(1,0),(2,0),(2,−1),…,(2,−8) passes through the corridor's deficit site and beats π after the surgery). A two-sided-deficit repair also fails
  ("U-turn" example, `uturn_example.json`). So S15 rests on a false hypothesis; the missing lemma is a cleanliness condition guaranteeing D(σ) + ℒ(σ) ≥ ω_y for
  every σ ∌ y.
Consequence for the claims: S10–S13 and E1 stand; E2's sub-claim must be reworded (its role as an obstruction is reduced to DKNPS-type non-locality); S15 is a
valid but (as formulated) vacuous implication. The reduction S14 does not use S15 (it uses S8 and the Peierls bound only) and is unaffected.
Status: blind B done.

## Hostile audit (bc-35020d9b…, `audit_hostile.md`), finished 2026-12-08 04:59 PT — recorded by the coordinator
No fatal error in any proved lemma. S1–S3, S4, S8, S12, S13, E1, S14 **VALID**; S5–S7 VALID (cosmetic F1); S9–S11 **VALID WITH FIXES** (F2, F3: two overstatements
in the surrounding text, including the claim that (ML-B) is proved for walks through y); E2 VALID WITH FIXES (F3; numbers re-verified); §5.2 VALID WITH FIXES (F6,
citation precision). S15: the implication is VALID (minor fixes F4, F5) but **(ML-B) is FALSE** (counterexample H1; still false on the event where S15 uses it,
family H1''), so C7b is vacuous and must be withdrawn or restated with a safe-selection hypothesis. Recommended strengthening with full proof: **S14'** — for every
d ≥ 2 and finite Θ with q := ν({max Θ}), P(M_n ≤ n+1−m) ≤ (1 − θ_d(q))^{m−1} (outer vertex boundaries of the sets A_j are disjoint closed cutsets between 0 and
{‖x‖_1 = n}; van den Berg–Kesten); hence Q1 ⟺ (Sat) for every law with θ_d(q) > 0, in particular for q > p_c^{site}(ℤ^d), in every d ≥ 2 (checked by the coordinator;
blind check pending). Novelty: Q1 open (NEW AFAWCT); (Sat)/(ML-Sat) open; S1–S8 routine transfers of DKNPS; S9–S14, E1, E2 new as statements but of modest weight
(closest: Nakajima 2019, Zhang 2019, Lacoin 2014, Fukushima–Junk 2022; none implies Q1 or these statements).

## Coordinator's verdict (2026-12-08 04:59 PT)
**VERIFIED (hostile audit + blind reconstructions A and B):** S1–S3 (maximal SAWs have ≥ κ_0 n turns), S4 (k bifurcations ⇒ 2^{⌈k/(2d+1)⌉} maximal SAWs), S5–S7
(multi-valued map principle and counting for SAW-local maps; state 𝒮 ≠ ∅, ε > 0, K ≥ 1), S8 ((Sat) ⇒ near-saturated case), S9–S11 (comparison identity,
neutralising surgery, end reservoir; with F2, F3 and the total-map extension), S12 (combs), S13 (tree no-go), E1, E2 (reworded as in blind B §B5 / F3: σ is not a
switch through (π_2, y, π_4) and not ω-maximal; the configuration has 14 class-(f) walks that are not single switches of maximal walks), §5.2 (F6), and **S14**
(d = 2, ν({max Θ}) ≥ 0.99: P(M_n ≤ n+1−m) ≤ 40^{−(m−1)} (blind A: even 92^{−m}), and Q1 ⟺ (Sat)). **Withdrawn:** S15 / C7b (its hypothesis (ML-B) is false:
blind B §B6.4, hostile H1, H1''). **Pending:** S14' (blind check). No case of Q1 is proved: this is a reduction (Q1 ⟺ the percolation statement (Sat) when the top
weight percolates) plus obstructions, so N210 keeps progress none (red disk) unless (ML-Sat) is proved for some regime (constructor B running).
- Blind check of S14', level 1 (statement only): bc-125ef045… → `blind_reconstruction_C.md` (launched 05:02 PT).

## Blind check of S14', level 1 (bc-125ef045…, `blind_reconstruction_C.md`), finished 2026-12-08 05:09 PT — recorded by the coordinator
**VALID**, no hypothesis changed; even stronger: P(M_n ≤ n+1−m) ≤ (1 − θ_n)^m ≤ (1 − θ_d(q))^m with θ_n = P(0 ↔ {‖x‖_1 = n}) (m disjoint closed cutsets;
van den Berg–Kesten for decreasing events on the finite ball; any d ≥ 1; finiteness of Θ not needed for (a)); (b) follows from (a) and S8 (Q1 ⇒ (Sat) is trivial).
Exact checks (|Λ_n| ≤ 25) and Monte Carlo agree.
**Coordinator: S14' VERIFIED (hostile audit, where it was proposed with a proof, + blind check C)** — for every d ≥ 2 and every finite law whose top value
percolates (θ_d(q) > 0, e.g. q > p_c^{site}(ℤ^d)), Q1 ⟺ (Sat). N210 still has no proved case of Q1 (progress none).

## Constructor B (bc-c4196916…, `constructor_B.md`, finished 2026-12-08 05:22 PT) — claims under audit
(ML-Sat) not closed. Proved (unaudited): Theorem B1 ((ML-Sat) with an exponential rate on {0 ↔ ∂B_{⌊n/136⌋}}: DKNPS Thm 1 for open NE paths (Lemma B3),
gluing (B4, B5), Peierls bounds (B6), an oriented-contour bound (B7)); Corollary B2 (P(1 ≤ N_n ≤ 2^{δ_1 n}) ≤ e^{−2√n}); Proposition B8 ((ML-Sat) ⟺ the confined
case; reduction to fat enclosed regions I(Γ)); Lemmas B9, B11 (local moves: switches/bumps, U-turn shortcuts); **Theorem B10 (weak Q1): for every finite law
with ν({max Θ}) ≥ 0.99 in d = 2, P(|Π_max| ≤ 2^{c_Θ√n/ln n}) ≤ e^{−3c_Θ√n/ln n}** (B2 fed into S8 with an n-dependent δ, plus S14(a)). Numerics: 2–3 well-placed
holes force a unique longest walk in 5×5 and 6×6 boxes. Main gap (ML-NM): near-longest open walks in fat enclosed regions are exponentially many except with
probability e^{−δn}.

## Launched (2026-12-08 05:24 PT)
- Hostile audit B (all of constructor B + literature): bc-b88b8cde… → `audit_hostile_B.md`.
- Blind reconstruction D, level 1 (C1 = B1, C2 = B2, C3 = B10, C4 = B9 + B11): bc-4ef34322… → `blind_reconstruction_D.md`.

## Hostile audit B (bc-b88b8cde…, `audit_hostile_B.md`, constructor B), finished 2026-12-08 05:52 PT — recorded by the coordinator
No fatal error; **overall VALID WITH FIXES** (all cosmetic). VALID: A0, B3, B4, B5, B6, B7, **B1**, **B2**, B8, B9, B11. **B10** VALID WITH FIXES: F1 the binomial-sum
bound is true but its stated justification loses a factor ≈ s_n (absorbed); F2 state the normalisation min Θ = 0, max Θ = 1. §5: F3 the rate for (ML-Sat) must
also include B1's δ₁. Cited statements (DKNPS Thm 1; Timár Lemma 2 / Thm 4) quoted correctly. ≈ 34,000 random tests of the deterministic steps (incl. 40,200 glued
walks): no failure. Novelty: B1, B2, B10 NEW AS FAR AS WE CAN TELL but modest (closest: Lacoin 2014; Garet–Gouéré–Marchand 2017; Fukushima–Junk 2022 —
polynomial or directed, no exponential lower-tail bound). Q1, (ML-Sat), (ML-NM) open.
Status: hostile B passed.

## Blind reconstruction D, level 1 (bc-4ef34322…, `blind_reconstruction_D.md`), finished 2026-12-08 07:53 PT — recorded by the coordinator
All four claims **VALID**: C1 (= B1) VALID with δ₁ = 10⁻³ uniformly in q ∈ [0.99, 1), by an independent proof not using DKNPS Theorem 1 (walk right from 0 along a
horizontal line, detour around closed clusters, loop-erase: ≥ n/100 bumps in the first half, then C4(a)); the constant 136 can be replaced by any 1/ε. C2 (= B2)
VALID, the finite-cluster bound even gives exponent ≈ 3.05√n. C3 (= B10, weak Q1) VALID from C2, (G1) with ε = 1 and (G2). C4(b) (= B11) VALID. C4(a) (= B9) VALID
provided the support of a switch includes its two path neighbours π_{k±1} (as in constructor B's definition); with support {π_k, π_k*} only it is false (three
consecutive switches on a staircase, n = 12: N₁₂ = 7 < 8; checked exhaustively).

## Coordinator's verdict on constructor B (07:53 PT)
**VERIFIED (hostile audit B + blind reconstruction D): Theorem B1** ((ML-Sat) with an exponential rate on {0 ↔ ∂B_{⌊n/136⌋}}; any fixed fraction of n works),
**Corollary B2** (P(1 ≤ N_n ≤ 2^{δ₁n}) ≤ e^{−2√n}), **Theorem B10** (weak Q1: for every finite law with ν({max Θ}) ≥ 0.99 in d = 2,
P(|Π_max| ≤ 2^{c_Θ√n/ln n}) ≤ e^{−3c_Θ√n/ln n}), Proposition B8, Lemmas B9 (switch supports include the path neighbours), B11; fixes F1–F3 of hostile B.
Together with constructor A's verified reduction (S14': Q1 ⟺ (Sat) when the top weight percolates) and obstructions, **N210 PARTIAL**: a weak form of Q1 for a
class of laws; the exponential count ((ML-Sat) in the confined case, (ML-NM)) remains open.


## Third pass (constructor C, condition (NM); finished 2026-12-08 15:18 PT; `constructor_C.md`, md5 5c242fc8cce25ac9c67fca19231cef20)
Outcome: (NM) still open. Claims [proved]: Lemma 2.1 (a set system in which every element has k neighbours with pairwise disjoint differences has
≥ 2^k elements) and Lemma 2.2 (averaged/entropy version); Lemma 3.2 (re-linking a longest path inside a window it fully covers before time n changes
only the window's edges in its n-prefix) with Propositions 3.4–3.5 (log₂ N_n^I ≥ the average number of flexible tiles over n-prefixes of longest paths;
no sites opened, no opening map or locality needed); **Theorem 5.3** (obstruction: "staircase" Hamiltonian paths with no re-linkage in any bulk window of
any size, so no argument can assume every longest path has many local moves); Lemma 5.1 (the boustrophedon has ≈ m²/9 disjoint re-linkages).
[conditional on AvgFlex]: (NM) and (Fat) when |I(Γ)| ≤ (1+a)n and |Γ| ≤ ηn, including lattice squares (Theorem 4.2). [failed]/[numerical]: a fixed K×K
window is not always re-linkable (92%, 61%, 19% rigid for K = 2, 3, 4); annealing (14×14, 18×18) found no paths with few flexible windows.
Missing lemma: AvgFlex (except with probability e^{−δn}, typical longest-path prefixes are locally flexible).
Launched 15:21 PT: hostile audit C (bc-5a42c90d…, `audit_hostile_C.md`) and blind reconstruction C, level 1 (bc-fe400eb4…, `blind_reconstruction_C.md`;
H1 = Lemma 2.1 and its averaged form, H2 = Theorem 5.3).
- Hostile audit C (bc-5a42c90d…, `audit_hostile_C.md`), finished 15:52 PT: overall **VALID WITH FIXES**. VALID: Lemmas 2.1, 2.2, 3.2, 5.1, Propositions
  3.4–3.5, Theorem 5.3; Theorem 4.2 a valid implication; Corollary 5.4 needs a fix (it gives disjoint windows, Prop 3.4 needs disjoint differences);
  AvgFlex must list all parameters with a uniform n₀ and assume δ₀ ≤ ln(1/q) (and it is stronger than the conclusion). Novelty: Lemmas 2.1–2.2 and
  Theorem 5.3 KNOWN IN SUBSTANCE (Harper 1964; the standard entropy proof; frozen six-vertex configurations); Lemma 3.2, Props 3.4–3.5 NEW AS FAR AS WE
  CAN TELL (elementary). **Main finding:** the staircase region has exactly one Hamiltonian path (exhaustive counts up to 306 sites and a proof), so the
  all-open region has N_n = 1 — this refutes Remark 4.3(b)–(c) and forces δ ≤ ln(1/q) in (Fat), (NM) and AvgFlex. Numerics reproduced (two 18×18
  annealing seeds not completed within the time cap).
- Blind reconstruction C, level 1 (bc-fe400eb4…, third-pass section of `blind_reconstruction_C.md`), finished 15:59 PT: H1 (Lemma 2.1) **VALID** for
  nonempty families (split by an element of S △ S₁; each set loses at most one witness; induction on k); the averaged version INCONCLUSIVE (no
  counterexample in exhaustive/random searches; naive induction fails). H2 INCONCLUSIVE — but the coordinator's statement asked about Hamiltonian paths
  of the full m × m grid, whereas constructor C's Theorem 5.3 concerns the staircase region (which, by the hostile audit, has a unique Hamiltonian path);
  the reconstructor proved that the diagonal staircase path is rigid in every window inside it, and that such a pattern cannot be followed near the
  boundary of an m × m square for m ≥ 4w + 8 (exhaustive: H2 holds for m ≤ 7).

## Coordinator's verdict, third pass (15:59 PT)
No new verified result. Lemma 2.1 is verified (hostile + blind) but KNOWN (Harper 1964); Theorem 5.3 (staircase rigidity) is hostile-VALID and KNOWN IN
SUBSTANCE (frozen six-vertex configurations), its blind check was posed on a different statement and is not repeated; Lemma 3.2 and Propositions 3.4–3.5
(new, elementary) are hostile-only. Useful correction for the record: the staircase region has exactly one Hamiltonian path, so the all-open region can
have N_n = 1 — any exponential rate in (Fat), (NM) and AvgFlex must satisfy δ ≤ ln(1/q) (Remark 4.3(b)–(c) of constructor C is false). (NM) remains
open; the missing lemma AvgFlex (with all parameters, a uniform n₀ and δ₀ ≤ ln(1/q)) is recorded. **N210 stays PARTIAL.**
