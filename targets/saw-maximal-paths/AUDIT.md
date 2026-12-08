# AUDIT — saw-maximal-paths (P121-Q1 / N210)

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
Status: blind B done; hostile audit running.

