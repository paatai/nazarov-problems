# Blind reconstruction — statements only (target semi-one-sided, problem N134)

Allowed reading: `NOTE.md` §§1–5 (source, precise statement Q5, known results, case split, false routes — NOT §6, the claim ledger); Nazarov's paper
(*Local estimates of exponential polynomials and their applications to inequalities of the uncertainty principle type*, St. Petersburg Math. J. 5 (1994);
source under `data/src/P005/` or `data/pdf/` if present — you may cite its numbered results, in particular Theorem 2.4 and Lemma 2.5); the published
literature (download to /tmp only). Forbidden: `constructor_A.md`, `code_A/`, NOTE §6, every audit file, `AUDIT.md`.

Notation (NOTE §2). f ∈ L²(ℝ), f̂(ξ) = ∫ f(x) e^{−2πixξ} dx. α_f(a) := min_{|E|≤a} ∫_{ℝ∖E} |f|² = ∫_a^∞ (f*)²; β_f(b) := min_{Σ⊂ℝ_−, |Σ|≤b} ∫_{ℝ_−∖Σ} |f̂|²;
τ(Λ) := ∫_{−∞}^{−Λ} |f̂|². A decreasing Φ: (0, ∞) → [0, ∞] majorizes |f| in distribution if |{t: |f(t)| > y}| ≤ |{t > 0: Φ(t) > y}| for all y > 0;
Φ_a² := ∫_a^∞ Φ². Q5: is there an absolute C with liminf_{a,b→∞} e^{Cab}(α_f(a) + β_f(b)) = 0 ⇒ f ≡ 0? (Nazarov proves this with e^{97 ab log ab}.)
𝒮_n := {h ∈ H²(𝔻): ‖h‖_2 ≤ 1, at most n nonzero Taylor coefficients below a position N}; c_N(h) the N-th coefficient.

## Claims to reconstruct (prove or refute each, with your own proof)

**P1 (Gaussian threshold).** If Q5 holds with constant C, then C > π; for f(x) = e^{−πx²}, liminf e^{πab}(α_f(a) + β_f(b)) = 0.

**P2 (log-free with the actual tail).** If Φ majorizes |f| in distribution on ℝ and liminf_{a,Λ→∞} e^{CaΛ}(Φ_a² + τ(Λ)) = 0 for some C > 48 log 2, then f ≡ 0.
Consequently, if Ψ is decreasing with |f̂(ξ)| ≤ Ψ(|ξ|) for a.e. ξ < 0 and liminf e^{Cab}(Φ_a² + Ψ_b²) = 0 with C > 48 log 2, then f ≡ 0 (Q5 holds for
pointwise monotone majorants of f̂ on ℝ_−).

**P3 (Nazarov's theorem with 64 + ε).** If liminf_{a,b→∞} e^{Cab log(ab)}(α_f(a) + β_f(b)) = 0 with C > 64, then f ≡ 0.

**P4 (polynomially close spectra: log log).** If a_k, b_k → ∞, Σ_k ⊂ [−b_k(a_k b_k)^K, 0) with |Σ_k| ≤ b_k (K fixed), and
exp(C_0 a_k b_k log log(a_k b_k)) (α_f(a_k) + ∫_{ℝ_−∖Σ_k} |f̂|²) → 0 with C_0 > 1600, then f ≡ 0.

**P5 (the missing lemma suffices).** Consider (L*): there are absolute C, ϑ > 0 such that for h ∈ 𝒮_n and F ⊂ 𝕋 with |F| ≥ 1/2 and ∫_F |h|² ≤ ρ²,
|c_N(h)| ≤ C^n ρ^ϑ. Then (L*) implies Q5 (with some absolute constant). [Do not try to prove (L*) itself unless you see how; it is open.]

Decide each claim. Pay attention to: the passage from the distribution hypotheses to pointwise/L² information (rearrangements; the random periodization of
Nazarov's proof), the Turán-type estimates in H²(𝔻) you use (state them exactly, e.g. Nazarov's Lemma 2.5 |c_n| ≤ e^n (1 + log(1/G))^n G), where the logarithm
enters and why the claimed hypotheses avoid it, and every constant in P2–P4.

## Output
Write `targets/semi-one-sided/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with the key
idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
