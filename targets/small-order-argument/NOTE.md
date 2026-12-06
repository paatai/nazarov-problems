# small-order-argument — κ(ρ) → 1 as ρ → 0 in coarse equidistribution of the argument (P031-Q1, N061)

Status (2026-12-06, note-writer/constructor A, **audit pending**): constructor A claims a proof of the conjecture with a linear
rate, 1 − κ*(ρ) ≤ Cρ (C explicit, ≈ 150), and a rigorous example showing 1 − κ*(ρ) ≥ e^{−C'/ρ} > 0 for every ρ ∈ (0,1/2].
The true rate is open (heuristics point to ρ²). See `constructor_A.md`.

## 1. Source
- F. Nazarov, M. Sodin, *Coarse equidistribution of the argument of entire functions of finite order*, Mat. Fiz. Anal. Geom. 11
  (2004), no. 4, 492–506; arXiv:math/0410341; Zbl 1076.30031. TeX: `data/src/P031/main.tex`, lines 79–94 (Section 1, sentence
  after Theorem 1.1; p. 2 of arXiv v1). Catalogue: `catalog/papers/P031.md` (P031-Q1). Openness: `catalog/openness/C1_random_zeros.md`
  (P031-Q1: STILL OPEN; 0 citing works). Problem sheet: `problems/N061-*/problem.tex`.
- Verbatim (after defining A(r,S,f) = Area(f^{−1}S ∩ rD)/Area(rD) for S = {θ₁ < arg w < θ₂}, α = θ₂ − θ₁):
  > **Theorem 1.** Let f be an entire function of finite positive order ρ. Then there exist arbitrarily large r such that for
  > every sector S of opening α, we have A(r,S,f) ≥ α·κ(ρ)/(2π), where κ(ρ) > 0 depends only on ρ, and κ(ρ) ∼ const ρ^{−1}
  > for ρ → ∞.
  >
  > Plausibly, the statement of Theorem 1 can be complemented by κ(ρ) → 1 as ρ → 0. For entire functions of order zero the
  > equidistribution pattern is more visible since they behave like monomials z^n on a sequence of wide annuli.

## 2. Precise statement (fixed interpretation)
- f non-constant entire; S = {w ≠ 0 : θ₁ < arg w < θ₁ + α}, α ∈ (0, 2π]; A(r,S,f) as above.
- κ*(ρ) := sup of κ ≥ 0 such that **every** entire f of order ρ has arbitrarily large r with A(r,S,f) ≥ κα/(2π) for **all**
  sectors S simultaneously (same r for all S). Trivially κ*(ρ) ≤ 1 (partition C into congruent sectors).
- **Conjecture (NS04):** κ*(ρ) → 1 as ρ → 0+.
- "Order" = upper order ρ = limsup log log M(r)/log r. For ρ < 1, f = c z^m ∏(1 − z/a_k) (genus 0, Hadamard), and only the
  upper growth n(t) = O(t^{ρ+ε}) of the zero-counting function is used. The question is about small ρ, so assume ρ < 1.
- Ambiguities fixed: (i) "κ(ρ)" is read as the optimal constant κ*(ρ) (the paper's κ(ρ) is just some admissible constant).
  (ii) Arbitrary openings α, including α → 0, so the constant must be **multiplicative**, uniformly in α.

## 3. Known results (verified in the source TeX)
- NS04 Thm 1.1: κ*(ρ) > 0 for all ρ > 0, and A ≳ α/ρ for ρ ≥ 2. The proof goes through a Main Lemma on Ω(r,f) (oscillation of
  arg f). No explicit small-ρ constant is given.
- NS04 Thm 1.2 (order zero): for every ε there are arbitrarily large r with (α−ε)/2π ≤ A(r,S,f) ≤ (α+ε)/2π for all S. This is
  an **additive** error. The proof chooses r_δ maximizing n(r)/r^δ, splits the zeros into three groups (f₁, f₂, f₃) and bounds
  ∬|z||∇arg f|. The middle group costs an additive error 2(U^{3δ} − 1).
- Fryntov's example f = 1 + ∏(1 − z/T^k)^{[T^{kρ}]} (ρ ≤ 1/2), and for ρ > 1/2 a function tending to 1 in an angle, show that
  liminf_r A(r,S,f) need not be small for small α. Only the "arbitrarily large r" version is meaningful.
- No later literature (openness block).

## 4. Case split / sub-questions
- (Q-a) Prove κ*(ρ) → 1 with an explicit rate. Route: per-circle push-forward density of dθ under θ ↦ arg f(se^{iθ}) mod 2π.
- (Q-b) Upper bound: show κ*(ρ) < 1 for each ρ > 0 and find the true order of 1 − κ*(ρ).
- (Q-c) Order zero: multiplicative strengthening of NS Thm 1.2 (follows from (Q-a) with ρ = 0).

## 5. Forbidden / false routes
- The NS Thm 1.2 method (an L¹ bound on ∇arg f from the middle zeros) gives only an **additive** error ≍ #mid/n ≍ ρ log U, and that
  error does not scale with α. It cannot give a multiplicative κ for small α. (own observation)
- liminf_r statements are false (Fryntov). κ*(ρ) = 1 for some ρ > 0 is also false: Fryntov-type examples with the complementary
  sector give 1 − κ*(ρ) ≥ e^{−C/ρ} (constructor A, Thm B).
- A Chebyshev threshold on the middle zeros alone, with sup-norm bounds on the good set, loses √μ (μ = #mid/#inner). The
  coordinator's step (3) as written therefore gives only 1 − C(ρ log 1/ρ)^{1/2}. Bounded-variation counting removes this loss.

## 6. Claims ledger
| # | Claim | Tag | Pointer |
|---|---|---|---|
| A0 | Per-circle lemma: if s is not a zero modulus, N′ = #zeros in \|z\|<s/K, M = #zeros in s/K ≤ \|z\| ≤ Ks, and the far sum Σ_{\|a\|>Ks} s/\|a\| ≤ (1+μ₀)N′/K, then the push-forward of dθ/2π has density ≥ (1 − C₁M/N′ − C₂/N′)/2π at every point | [proved — audit pending] | constructor_A.md §3 |
| A1 | Thm A: for f of order ρ < 1 and every ε > 0 there are arbitrarily large r such that, for every measurable Ω ⊂ R/2πZ, Area{z ∈ rD : arg f ∈ Ω} ≥ (1 − Cρ − ε)\|Ω\|r²/2. Hence κ*(ρ) ≥ 1 − Cρ, so κ*(ρ) → 1 | [proved — audit pending] | constructor_A.md §4–5 |
| A2 | Simpler variant (a single "forward peak" radius): κ*(ρ) ≥ 1 − C ρ log(1/ρ) | [proved — audit pending] | constructor_A.md §6 |
| A3 | Order zero, multiplicative: A(r,S,f) ≥ (1−ε)α/2π and ≤ α/2π + ε for all S at the same r (strengthens NS Thm 1.2) | [proved — audit pending] | constructor_A.md Cor. 5.2 |
| B1 | Thm B: 1 − κ*(ρ) ≥ c₀(ρ) ≥ e^{−C′/ρ} > 0 for ρ ∈ (0, 1) (Fryntov-type f = 1 + ∏(1 − z/T^k)^{m_k}) | [proved — audit pending] | constructor_A.md §7 |
| H1 | True rate 1 − κ*(ρ) ≍ ρ² ("Faraday-cage" zero clusters making f ≈ const on discs of relative size ≍ ρ at every scale) | [heuristic only] | constructor_A.md §8 |
| N1 | Numerical sanity checks of A0 (push-forward densities for random and adversarial zero sets) | [numerical] | constructor_A.md §9, code_A/ |
