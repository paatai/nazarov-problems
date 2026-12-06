# small-order-argument — κ(ρ) → 1 as ρ → 0 in coarse equidistribution of the argument (P031-Q1, N061)

Status (2026-12-06, note-writer/constructor A, **audit pending**). Constructor A claims:
- a proof of the conjecture with a linear rate, **1 − κ*(ρ) ≤ C_Aρ with C_A ≈ 85.2 < 86**, valid for all ρ ∈ (0,1);
- a rigorous example showing **1 − κ*(ρ) ≥ exp(−3.85/ρ − 3.5)** for ρ ≤ 1/2 (and > 0 for every ρ < 1).
The true rate is open; a heuristic with numerical support points to ρ². See `constructor_A.md`.

## 1. Source
- F. Nazarov, M. Sodin, *Coarse equidistribution of the argument of entire functions of finite order*, Mat. Fiz. Anal. Geom.
  11 (2004), no. 4, 492–506; arXiv:math/0410341; Zbl 1076.30031.
  - TeX: `data/src/P031/main.tex`, lines 79–94 (Section 1, the sentence after Theorem 1.1; p. 2 of arXiv v1).
  - Catalogue: `catalog/papers/P031.md` (P031-Q1).
  - Openness: `catalog/openness/C1_random_zeros.md` (P031-Q1: STILL OPEN; 0 citing works).
  - Problem sheet: `problems/N061-*/problem.tex`.
- Verbatim (after defining A(r,S,f) = Area(f^{−1}S ∩ rD)/Area(rD) for S = {θ₁ < arg w < θ₂}, α = θ₂ − θ₁):
  > **Theorem 1.** Let f be an entire function of finite positive order ρ. Then there exist arbitrarily large r such that for
  > every sector S of opening α, we have A(r,S,f) ≥ α·κ(ρ)/(2π), where κ(ρ) > 0 depends only on ρ, and κ(ρ) ∼ const ρ^{−1}
  > for ρ → ∞.
  >
  > Plausibly, the statement of Theorem 1 can be complemented by κ(ρ) → 1 as ρ → 0. For entire functions of order zero the
  > equidistribution pattern is more visible since they behave like monomials z^n on a sequence of wide annuli.

## 2. Precise statement (fixed interpretation)
- f is non-constant entire; S = {w ≠ 0 : θ₁ < arg w < θ₁ + α}, α ∈ (0, 2π]; A(r,S,f) is as above.
- κ*(ρ) := sup of κ ≥ 0 such that **every** entire f of order ρ has arbitrarily large r with A(r,S,f) ≥ κα/(2π) for **all**
  sectors S simultaneously (the same r for all S). Trivially κ*(ρ) ≤ 1 (partition C into congruent sectors).
- **Conjecture (NS04):** κ*(ρ) → 1 as ρ → 0+.
- "Order" means upper order: ρ = limsup log log M(r)/log r.
  - For ρ < 1, f = c z^m ∏(1 − z/a_k) has genus 0 (Hadamard).
  - Only the upper growth n(t) = O(t^{ρ+ε}) of the zero-counting function is used.
  - The question concerns small ρ, so we assume ρ < 1.
- Ambiguities fixed:
  - (i) "κ(ρ)" is read as the optimal constant κ*(ρ); the paper's κ(ρ) is just some admissible constant.
  - (ii) Openings α are arbitrary, including α → 0, so the constant must be **multiplicative** and uniform in α.

## 3. Known results (verified in the source TeX)
- **NS04 Thm 1.1:** κ*(ρ) > 0 for all ρ > 0, and A ≳ α/ρ for ρ ≥ 2. The proof goes through a Main Lemma on Ω(r,f), the
  oscillation of arg f. No explicit small-ρ constant is given.
- **NS04 Thm 1.2 (order zero):** for every ε there are arbitrarily large r with (α−ε)/2π ≤ A(r,S,f) ≤ (α+ε)/2π for all S.
  This is an **additive** error.
  - The proof chooses r_δ maximizing n(r)/r^δ, splits the zeros into three groups (f₁, f₂, f₃) and bounds ∬|z||∇arg f|.
  - The middle group costs an additive error 2(U^{3δ} − 1).
- **Fryntov's example** f = 1 + ∏(1 − z/T^k)^{[T^{kρ}]} (ρ ≤ 1/2), and for ρ > 1/2 a function tending to 1 in an angle: these
  show that liminf_r A(r,S,f) need not be small for small α. Only the "arbitrarily large r" version is meaningful.
- No later literature exists (openness block).

## 4. Case split / sub-questions
- (Q-a) Prove κ*(ρ) → 1 with an explicit rate. Route: per-circle push-forward density of dθ under θ ↦ arg f(se^{iθ}) mod 2π,
  then averaging over radii.
- (Q-b) Upper bound: show κ*(ρ) < 1 for each ρ > 0 and find the true order of 1 − κ*(ρ).
- (Q-c) Order zero: a multiplicative strengthening of NS Thm 1.2, which follows from (Q-a) with ρ = 0.

## 5. Forbidden / false routes
- The NS Thm 1.2 method (an L¹ bound on ∇arg f from the middle zeros) gives only an **additive** error ≍ #mid/n ≍ ρ log U,
  and that error does not scale with α. It cannot give a multiplicative κ for small α. (own observation)
- liminf_r statements are false (Fryntov).
- κ*(ρ) = 1 for some ρ ∈ (0,1) is false: Fryntov-type examples combined with the complementary sector give
  1 − κ*(ρ) ≥ e^{−C/ρ} (constructor A, Thm B).
- A Chebyshev threshold on the middle zeros alone, with sup-norm bounds on the good set, loses √μ (μ = #mid/#inner). The
  coordinator's step (3) as written therefore gives only 1 − C(ρ log 1/ρ)^{1/2}. Bounded-variation counting (Lemma 3.1)
  removes the √.
- A single good window (the coordinator's window lemma, or a forward peak) loses T^{−2} + ρ log T, so at best
  1 − Cρ log(1/ρ). Averaging over the radius removes the log.
- Lemma 3.2 is sharp for a single circle but not for averages over circles. Getting beyond O(ρ) requires using that
  per-circle deficiency needs zero alignments or clusters, which are rare after radial averaging.

## 6. Claims ledger
| # | Claim | Tag | Pointer |
|---|---|---|---|
| A0 | Per-circle lemma (Lemma 3.2): for every circle with no zeros on it, the push-forward of dθ/2π under arg f mod 2π has density ≥ (1−δ)/2π at every point, with δ = μ/η + 2μ/(1−η−β) + 12ημ/(1−η−β)² + O(1/(KN′)). Here μ = #{s/K ≤ \|a\| ≤ Ks}/#{\|a\| < s/K} and β ≤ (1 + K·far-sum/N′)/(K−1) | [proved — audit pending] | constructor_A.md §2–3 |
| A1 | Thm A: for f of order ρ < 1 and every ε > 0 there are arbitrarily large r such that, for every measurable Ω ⊂ R/2πZ, Area{z ∈ rD : arg f ∈ Ω} ≥ (1 − C_Aρ − ε)\|Ω\|r²/2, with C_A ≈ 85.19. Hence κ*(ρ) ≥ 1 − 86ρ and κ*(ρ) → 1 (the conjecture) | [proved — audit pending] | constructor_A.md §4–5 |
| A2 | Forward-peak variant (one explicit window): κ*(ρ) ≥ 1 − (C₁/2 + o(1))ρ log(1/ρ); superseded by A1 | [proved — audit pending] | constructor_A.md §6 |
| A3 | Order zero, multiplicative: (1−ε)α/2π ≤ A(r,S,f) ≤ α/2π + ε for all S at the same r (strengthens NS Thm 1.2) | [proved — audit pending] | constructor_A.md Cor. 5.2 |
| B1 | Thm B: 1 − κ*(ρ) ≥ c₀(ρ) > 0 for ρ ∈ (0,1); c₀(ρ) ≥ exp(−3.85/ρ − 3.5) for ρ ≤ 1/2 (Fryntov-type f = 1 + ∏(1 − z/T^k)^{⌊T^{kρ}⌋} with the complementary sector) | [proved — audit pending] | constructor_A.md §7 |
| H1 | True rate 1 − κ*(ρ) ≍ ρ²: "Faraday-cage" zero clusters (≍ Nℓ zeros) make f ≈ const on discs of relative size ℓ ≍ ρ at every scale | [heuristic] | constructor_A.md §8 |
| N1 | Numerical checks of A0: δ_obs ≤ δ in all tests. For aligned near-circle zeros δ_obs ≈ μ/2, so O(μ) is sharp per circle; regular zero sets give δ_obs ≈ 0.002 | [numerical] | constructor_A.md §9, code_A/percircle.py, aligned.py |
| N2 | A single cage (p ≈ 2.4NR zeros on \|z−1\| = R around z^N) makes arg f constant to 10^{−8}–10^{−12} on \|z−1\| ≤ 0.8R | [numerical] | constructor_A.md §8.2, code_A/cage.py |
| G1 | Missing for H1: the glued cage lemma (cages at all scales e^k cancelling each other's fields; weakly coupled fixed point with positivity slack) | [open] | constructor_A.md §8.4 |
| G2 | Missing for a better lower bound: a radially averaged per-circle lemma that charges only clustered or aligned middle zeros | [open] | constructor_A.md §8.4 |
