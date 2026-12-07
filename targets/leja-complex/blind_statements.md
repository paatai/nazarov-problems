# Blind reconstruction — statements only (target leja-complex, problem N162)

Allowed reading: `NOTE.md` §§1–3 only (source, definitions — Leja and τ-Leja sequences, Lagrange polynomials L_{k,n}, Lebesgue constant
Λ_n, regular sets, G(δ), the AN ratio and I_τ — the reductions (R1), (R2), and the known results, including the real Key Lemma of
Andrievskii–Nazarov), the source `data/src/P129/` (arXiv TeX of Andrievskii–Nazarov), and published literature with precise references
(download to /tmp only). Forbidden: `NOTE.md` §4 and later (case split, routes, ledger), `constructor_A.md`, `code_A/`, every audit file,
and `AUDIT.md`.

Notation. For distinct y_0, …, y_q ∈ ℂ (q ≥ 1) and a switching sequence 𝐧 = (0 = n_0 < n_1 < … < n_m = q),
R_𝐧(y) = ∏_{l<m} ∏_{n_l ≤ j < n_{l+1}} |y_{n_{l+1}} − y_j| / ∏_{j=1}^q |y_0 − y_j|, and I_τ(y) = min_𝐧 τ^{−m(𝐧)} R_𝐧(y). κ = κ_AN(τ) =
9/8 + (2/λ) log(1/τ), λ = 0.24566… the root of e^{e^λ}(e^λ − 1) = 1, the exponent of the real Key Lemma [AN, Lemma 2]: for distinct real
t_0, …, t_q with |t_j − t_0| ≤ D (1 ≤ j ≤ q) and |t_j − t_0| ≥ Δ (1 ≤ j ≤ q−1), I_τ(t) ≤ (2/τ²)(D/Δ)^κ. You may use [AN] Lemma 1 (separation:
|x_i − x_j| ≥ τδe^{−nG(δ)} for a τ-Leja sequence on a regular K ⊂ ℂ — check that its proof works in ℂ) and the estimate
|L_{k,n}(x)| ≤ I_τ(x_k, …, x_{n−1}, x) of [AN] §3 (check that it works in ℂ).

## Claims to reconstruct (prove or refute each, with your own proof)

**L1 (Möbius transfer).** (a) For a Möbius map φ finite at y_0, …, y_q and every switching sequence 𝐧,
R_𝐧(y) = R_𝐧(φ(y)) ∏_{i=1}^q (|φ′(y_0)|/|φ′(y_i)|)^{e_i/2} for some integers e_i ≥ 0 (depending on 𝐧) with Σ e_i = q − 1.
(b) Let S = {|z − c| = r}, y_0, …, y_q ∈ S distinct, p ∈ S ∖ {y_i}, and φ a Möbius map with φ(p) = ∞ and φ(S ∖ {p}) ⊂ ℝ. Then
I_τ(y) ≤ (2r/|y_0 − p|)^{q−1} I_τ(φ(y)); in particular, for p = 2c − y_0 (the antipode of y_0), I_τ(y) ≤ I_τ(φ(y)).

**L2 (antipode-free subsets of circles).** Let K be a regular compact subset of a circle S of radius r, and d*(K) := min_{x∈K} dist(2c − x, K) > 0
(e.g. K inside a closed arc of angle Θ < π, where d*(K) ≥ 2r cos(Θ/2)). For τ ∈ (0,1], every τ-Leja sequence (x_j) in K, n ≥ 2 and δ > 0:
Λ_n ≤ (2n/τ²)[(2r diam K/d*(K)) · e^{nG(δ)}/(τδ)]^κ. Consequently, for a circular arc of angle < π, Λ_n = O(n^{1+2κ}); in particular
Λ_n = O(n^{13/4}) for Leja sequences (τ = 1). (You need G(δ) = O(δ^{1/2}) for arcs: prove or cite precisely.)

**L3 (separated Key Lemma on circles; all subsets of circles).** (a) Let y_0, …, y_q (q ≥ 1) be distinct points on a circle of radius r with
|y_i − y_j| ≥ Δ > 0 for 0 ≤ i < j ≤ q − 1 and |y_i − y_0| ≤ D for 1 ≤ i ≤ q (y_q need not be separated). Then
I_τ(y) ≤ (2.6/τ²)(50πr²/Δ²)^κ and I_τ(y) ≤ (2.6/τ²)(17πD²/Δ²)^κ. (b) For every regular compact K ⊂ S, every τ-Leja sequence in K, n ≥ 2, δ > 0:
Λ_n ≤ (2.6n/τ²)[√(17π) diam K · e^{nG(δ)}/(τδ)]^{2κ}; in particular Λ_n is polynomial in n for τ-Leja sequences on the unit circle 𝕋 (any τ ∈ (0,1]),
on finite unions of arcs and on uniformly perfect Cantor subsets of circles. (If a constant is off but the form holds, say so.)

**L4 (disc with an interior starting point).** Let K be compact with 𝕋 ⊂ K ⊂ closed unit disc, and (x_j) a Leja sequence (τ = 1) in K with x_0 = a,
|a| < 1. Put τ_a = (1 − |a|)/(1 + |a|) and let Λ′_{n−1} be the Lebesgue constant (on 𝕋) of the nodes x_1, …, x_{n−1}. Then (1) x_k ∈ 𝕋 for k ≥ 1
and (x_1, x_2, …) is a τ_a-Leja sequence on 𝕋; (2) Λ_n ≤ (1 + Λ′_{n−1})^{1+4|a|/(1−|a|²)} + τ_a^{−1}Λ′_{n−1}; (3) hence Λ_n = O(n^{A(a)}) for some A(a) < ∞.

**L5 (the AN form fails without mutual separation; identity part).** Let y_0 = 0 and y_j = e^{2πi(j−1)α}, 1 ≤ j ≤ q, α irrational. Then
I_1(y) = min{∏_i P_{ℓ_i}(α) : ℓ_1 + … + ℓ_m = q − 1, ℓ_i ≥ 1}, where P_ℓ(α) = ∏_{d=1}^{ℓ} |2 sin πdα| (Sudler products). Note |y_j − y_0| = 1 for all j ≥ 1,
so D/Δ = 1 in the AN Key Lemma's hypotheses (which do not require mutual separation of the y_j); decide whether I_1(y) is bounded in q for the
golden-ratio α (numerics as evidence only; say what is proved).

## Output
Write `targets/leja-complex/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim,
with the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
