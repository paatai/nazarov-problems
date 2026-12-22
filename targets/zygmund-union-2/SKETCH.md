Curated by Paata Ivanisvili

# SKETCH, target zygmund-union-2 (N132; backup N127 (i)); 22 December 2026, started 04:06 PT, final version 05:25 PT

Main problem: N132 (union of two Zygmund spectra). N127 (i) was not attempted: last night's report ties it to a small-ball lemma for random
subsets of the cube, and nothing new came up for it. Outcome: a uniform bound for all sets of measure > 1/2 (Theorem 1 in `constructor_A.md`);
the open part of the question is now exactly μ(E) ≤ 1/2, see `NOTE_below_half.md`.
Notation of `paper/zygmund-union`: R(Λ), C(E,Λ), U_R, Φ_R(m), T_E = P_Λ χ_E P_Λ, A_i = P_{Λ_i} χ_E P_{Λ_i} = mI + Q_i with
‖Q_i‖²_HS ≤ R m(1−m), cross compression X = P_{Λ_2} χ_E P_{Λ_1}.

## Idea 1: worked — parallelogram law plus Nazarov's count, for μ(E) > 1/2
∫_E|g+h|² + ∫_E|g−h|² = 2∫_E|g|² + 2∫_E|h|² ≈ 2m‖f‖² off a subspace of dimension ≤ R/(2η²) (Hilbert–Schmidt count for each spectrum),
and ∫_E|g−h|² ≤ ‖f‖². So Nazarov's counting hypothesis holds for all E with μ(E) > 1/2, uniformly in E. For J spectra: averages over
J-th roots of unity, threshold 1 − 1/J. Nazarov's expansion step, with intersections of translates that keep almost all of the
measure, finishes the proof. (First version of the idea: X*X ≤ A_1 − A_1², because χ_E is a projection; this gives the same threshold.)

## Idea 2: the borderline m = 1/2 (rigidity) — not enough
At m = 1/2 bad directions are the g ∈ L²_{Λ_1} with σg ≈ L²_{Λ_2}, σ = 2χ_E − 1. Exact case with unique sums a + b: at most one
direction. The approximate version loses control for spread-out g. A uniform count here would push the threshold below 1/2
(`NOTE_below_half.md`, Sections 2 and 5).

## Idea 3: counterexample direction — no mechanism
A counterexample needs sets of measure ≤ 1/2, heavy cross differences with Fourier mass of χ_E, no bounded clustering of the heavy graph,
no large Hilbert cubes or progressions, and (cube model) points at relative Hamming distance tending to 0 (separated unions satisfy a
power small-ball bound by item (6b) of N127; Proposition 4 of the report). Soft averaging arguments cannot go below 1/2, and 1 − 1/J is
sharp for orthogonal equidistributed pieces (Proposition 3).

## Idea 4: two dissociate spectra
Each piece has R ≤ 1 or 2, so Idea 1 covers μ(E) > 1/2. Below 1/2 it is part of the open question "uniform Zygmund theorem for Sidon sets".
