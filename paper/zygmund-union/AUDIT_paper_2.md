# Paper audit 2 — paper/zygmund-union

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: `main.tex` md5 d7cbbd2c0620040a1cebfb286aaf6c9e (630 lines), `main.pdf` md5 e5bccf15bc70e7ee86bf7c10f446f8c7 (15 pp.).
Nazarov's draft: `paper.tex` fetched into `/tmp` from the 2022 and the 22 March 2023 archive snapshots; both identical
(md5 347f6f8b717c4c5e0c658726c2e49bb3, 5506 lines). Line numbers below refer to this file ("draft l. N") and to `main.tex` ("l. N").

Status: IN PROGRESS.

## Summary

(to be written)

## FINAL VERDICT

(to be written)

## Detailed checks

(in progress)

## Item 2: my own derivation (Corollary 1.4, Remark 5.5, Corollary 5.3, Example 5.4)

**Disclosure.** I read `main.tex` from top to bottom in sequential chunks before starting item 2, so I had seen the paper's
proofs of Corollary 1.4 and Remark 5.5 before writing this. The derivation below was written from the definitions only and uses a
different (sharper) count — the sign of the difference fixes which element is the larger one. It was compared with the paper
afterwards (comparison at the end of this section).

Notation: S ⊂ ℕ is *q0-lacunary* if λ' ≥ q0·λ for consecutive elements λ < λ' of S. Subsets of q0-lacunary sets are
q0-lacunary (the next element of the subset is ≥ the next element of S). Throughout, q0 > 1.

**(L0) Counting in a window.** If 0 < a < b and x_1 < … < x_N are the elements of S in (a, b], then
b ≥ x_N ≥ q0^{N−1} x_1 > q0^{N−1} a, so N − 1 < t := log(b/a)/log q0, hence N ≤ ⌈t⌉ ≤ 1 + t.
If two elements x < y of S lie in an open interval (a, b) with b/a ≤ q0, then y ≥ q0x > q0a ≥ b, a contradiction: such an
interval contains at most one element of S.

**(L1) R(Λ_i).** Let λ − λ'' = r > 0 with λ, λ'' ∈ Λ_i. Then λ'' ≤ λ/q0 (λ'' is at most the predecessor of λ), so
r ≥ λ(1 − 1/q0), i.e. λ ≤ rq0/(q0 − 1); and λ > r because λ'' ≥ 1. λ determines λ'' = λ − r. By (L0),
N_{Λ_i}(r) ≤ ⌈log(q0/(q0−1))/log q0⌉ ≤ ⌊1 + log(q0/(q0−1))/log q0⌋ = R_0 (paper's R_0; mine is sharper, e.g. 1 instead of
2 for q0 = 2). Negative r by symmetry.

**(L2) Clusters.** Put θ = √q0 and call (λ, λ') ∈ Λ1 × Λ2 *close* if max/min < θ. For fixed λ, a close λ' lies in the open
interval (λ/θ, λθ) of endpoint ratio θ² = q0, so by (L0) there is at most one; symmetrically for fixed λ'. So the close pairs
form a (partial) matching. Clusters: the close pairs and the remaining singletons. Every cluster has ≤ 2 elements, and for a
2-element cluster {λ, λ'} and g = a e_λ + b e_λ', ∫_{E'}|g|² = ∫_{E'}|a + b e_{λ'−λ}|² ≥ (m' − s(E'))(|a|² + |b|²) ≥ β(m')‖g‖²
(m' = μ(E'); Lemma 2.3(a),(c)); for singletons the constant is m' ≥ β(m'). So c = β(m') works for all clusters, uniformly.

**(L3) Cross multiplicity.** Fix r ≠ 0 and count pairs (ν, ν') ∈ Λ² with ν − ν' = r lying in different clusters.
(i) ν, ν' in the same Λ_i: always different clusters (a cluster has ≤ 1 element of each Λ_i); at most R_0 for each i, so ≤ 2R_0.
(ii) ν ∈ Λ1, ν' ∈ Λ2: a close pair is a matched pair, hence in one cluster; so only non-close pairs count. For them
M := max(ν, ν') ≥ θ·min, so |r| = M − min ≥ M(1 − 1/θ), i.e. M ≤ |r|θ/(θ − 1); and M > |r| since min ≥ 1. The sign of r
decides which of ν, ν' is M (M = ν if r > 0, M = ν' if r < 0), and M determines the pair. By (L0) there are at most
k(q0) := ⌈log(θ/(θ−1))/log q0⌉ = ⌈log(√q0/(√q0 − 1))/log q0⌉ such pairs.
(iii) ν ∈ Λ2, ν' ∈ Λ1: the same bound k(q0).
Hence N'(r) ≤ 2R_0 + 2k(q0) for every r ≠ 0.

**(L4) Conclusion.** Lemma 5.1 (clusters lemma) with R' = 2R_0 + 2k(q0) and c = β(m') gives (N2) with
N(m') = ⌊4R'm'(1 − m')/β(m')²⌋ and K(m') = 2/β(m'); Λ1 ∪ Λ2 ∈ 𝒰_{R_0}, so Lemma 2.2 gives (N1) with μ_* = μ_{R_0},
K_* = 2; Proposition 3.4 gives C(E, Λ1 ∪ Λ2) ≤ H_{q0}(μ(E)). The reduction to disjoint sets (Λ2 ↦ Λ2 \ Λ1, still q0-lacunary)
is Lemma 2.1(d). The only input from N93 is Corollary 3.5′ inside Proposition 3.4; N93 Theorem 3.6 and Theorem 1.4 are not used
(clusters have ≤ 2 elements, so Lemma 2.4 is only used for J ≤ 2, where it is Lemma 2.3). **Corollary 1.4 is correct.**

**Remark 5.5 (nearest-point anchoring).** Let Λ1 ≠ ∅, let φ(λ') be a nearest point of Λ1 to λ' (any tie-breaking), and let
(λ, λ') ∈ Λ1 × Λ2 be unanchored with λ − λ' = r (the convention of (1.5)); ρ := |r|. Since |φ(λ') − λ'| ≤ ρ, the points λ and
φ(λ') are distinct elements of Λ1 with |λ − φ(λ')| ≤ 2ρ. Let u < w be these two points; w ≥ q0u gives
w − u ≥ w(1 − 1/q0), so λ ≤ w ≤ 2ρq0/(q0 − 1) =: Y.
- r > 0 (λ > λ'): λ ∈ Λ1 ∩ (ρ, Y] (λ > ρ because λ' ≥ 1), at most ⌈log(2q0/(q0−1))/log q0⌉ choices, each determining the pair.
- r < 0 (λ' > λ): λ' = λ + ρ ∈ Λ2 ∩ (ρ, Y + ρ], at most ⌈log((3q0−1)/(q0−1))/log q0⌉ choices, each determining the pair.
Hence K_φ ≤ ⌈log((3q0−1)/(q0−1))/log q0⌉ ≤ 1 + log((3q0−1)/(q0−1))/log q0. **Remark 5.5 is correct** (and with Theorem 1.3
for R = R_0, K = ⌊1 + log((3q0−1)/(q0−1))/log q0⌋, it reproves Corollary 1.4 via N93 Theorem 3.6).
"R({4^k} ∪ {4^k + 1}) = ∞": the difference 1 has infinitely many representations; both sets are q0-lacunary for some q0 > 1
(e.g. q0 = 2.5 for k ≥ 0). Correct.

**Corollary 5.3.** H = {r : ρ12(r) > K}, #H ≤ T. With φ as in the paper (subtract the least r ∈ H with λ' − r ∈ Λ1, if any), fix
r and count unanchored (λ' − r, λ'). If r ∉ H: ≤ ρ12(r) ≤ K pairs at all. If r ∈ H: r ∈ H(λ'), so r_0 = min H(λ') ∈ H \ {r}
(unanchored) and (λ' − r_0, λ' − r) ∈ Λ1² has difference r − r_0 ≠ 0; for each of ≤ T − 1 values of r_0 at most R values of λ'.
So K_φ ≤ max{K, R(T − 1)} ≤ K + RT. The sign convention (λ' − λ here, λ − λ' in (1.5)) is immaterial because K_φ is a sup over
all r; the exchange Λ1 ↔ Λ2 (needed when Λ1 = ∅) maps ρ12(r) to ρ12(−r) and keeps #H. **Correct.**

**Example 5.4.** With M_k = N_k + j_k: N_{k+1}/N_k > 4 and M_{k+1} > N_{k+1} > 4M_k, so both sets are strictly 4-lacunary.
R(Λ_i) ≤ 1: for l < k, N_l < N_k/4, so N_k − N_l ∈ (3N_k/4, N_k), and these intervals are disjoint (3N_{k+1}/4 > 3N_k); same for
(M_k). Disjointness: M_k ≠ N_k (j_k ≥ 1), N_l > 4M_k for l > k, N_l < N_k < M_k for l < k. R(Λ1 ∪ Λ2) = ∞ since every j occurs as
M_k − N_k infinitely often. Unanchored pairs (N_l, M_k), l ≠ k, difference N_l − M_k: for l > k it is in (3N_l/4, N_l) (as
M_k < N_{k+1}/4 ≤ N_l/4); for l < k it is in (−M_k, −M_k + N_k/4) ⊂ (−5N_k/4, −3N_k/4) (as j_k < N_k/4 and 1 ≤ N_l < N_k/4).
The positive intervals are pairwise disjoint, the negative ones too (N_{k+1} > 5N_k/3), so each r determines one index and then
the other: K_φ ≤ 1. Non-containment in J translates of a Γ with R(Γ) < ∞: pick j ∈ ℕ outside the finite set {s_b − s_a};
pigeonhole over the infinitely many k with j_k = j gives one pair (a, b) with N_k − s_a, N_k + j − s_b ∈ Γ for infinitely many k,
so N_Γ(j + s_a − s_b) = ∞ with j + s_a − s_b ≠ 0. Such sequences exist (enumerate ℕ with infinite repetition and choose N_k
growing fast). **Correct.**

**Comparison with the paper (after the derivation).** The paper's proof of Corollary 1.4 (l. 391–402) uses the threshold
|λ − λ'| < max/K_0 with K_0 = 1 + ⌈1/(√q0 − 1)⌉ (so (K_0/(K_0−1))² ≤ q0 — checked: K_0 − 1 ≥ 1/(√q0 − 1) ⇔ K_0/(K_0−1) ≤ √q0),
and does not use the sign of r, so it gets N'(r) ≤ 2R_0 + 4(1 + log K_0/log q0) instead of my 2R_0 + 2k(q0). Both are valid; the
paper's constants are larger but every step is correct. The paper's Remark 5.5 uses r = λ' − λ (opposite sign to (1.5)); its two
cases match mine with the signs exchanged, and the bound is the same. Corollary 5.3 and Example 5.4 match my derivations.

**Numerics (evidence only; `/tmp/audit2/lac_check.py`, `/tmp/audit2/kphi_search.py`).** Random and adversarial q0-lacunary pairs
for q0 ∈ {1.02, 1.05, 1.1, 1.25, 1.3, 1.5, 2, 3, 4, 10} (up to 60 elements each, integers up to 10^12): close pairs always form a
matching; max R(Λ_i), max N'(r) and max K_φ (nearest-point, worst tie-breaking in the search) always below R_0, R'(q0) and
1 + log((3q0−1)/(q0−1))/log q0 respectively (e.g. q0 = 2: R ≤ 1 vs R_0 = 2, N' ≤ 4 vs R' = 16, K_φ ≤ 2 vs 3.32; q0 = 1.05:
R ≤ 35 vs 63, N' ≤ 46 vs 436, K_φ ≤ 14 vs 78).

## Required changes

(in progress)

## Optional suggestions

(in progress)
