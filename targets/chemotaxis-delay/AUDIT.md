Curated by Paata Ivanisvili

# Audit record: target `chemotaxis-delay` (N179, part (b): the log γ in the delay)

**Theorem.** Theorem 6.2 of A. Kiselev, F. Nazarov, L. Ryzhik, Y. Yao, *Chemotaxis and reactions in biology* (J. Eur. Math. Soc. 25 (2023), arXiv:2004.06441) holds with t₁ = C(1 + log σ⁻¹) in place of t₁ = C(1 + log σ⁻¹ + log γ): for all γ ≥ γ₀, all σ in (0,1), all bounded data (signed, not only radial) and all t > t₁; γ₀, C, c are absolute. Exact statement: `blind_statements_A.md`.

**Status: verified (passed hostile audit and blind reconstruction), 31 December 2026, 06:01 PT.** It answers the open half of part (b) of problem N179, and Problem 12.5 of `paper/chemotaxis-bound`. The complete proof is printed in the appendix of the sheet N179; there is no separate paper.

## What was checked, and by whom (automated readers; all times PT, 31 December 2026)

| Step | File | md5 | Time | Result |
|---|---|---|---|---|
| Idea | sketch of the second reader of N179 in `catalog/recheck/strict_1231_older_disks.md`; then a sketch of all steps with numbers by the lead (`SKETCH_lead.md`, not kept in the repository) | | before 05:50 | |
| Statement | `blind_statements_A.md` | b0433e471437aa4da7dcc752a6c433f6 | 05:49 | |
| Proof (constructor A) | the text that was audited | 5d5a33ee2cd8fa26e25abacb51f2115e | frozen 05:55 | complete proof |
| | `constructor_A.md`: this text with the fixes F1 and F2 and a new status line | 5af3fe4b394393166c769515d063b2af | 06:04 | changed by the integrator |
| Hostile audit | `audit_hostile_A.md` | d897d4fc0ac10cfcf30757b91ab67063 | 05:51 to 06:01 | **VALID WITH FIXES** (F1, F2, one line each); every line derived again; own numerical tests |
| Blind reconstruction | `blind_reconstruction_A.md` | 7162a22e208351089a3b04b5af728b49 | 05:49 to 06:01 | **PROVED, level 1** (from the statement alone), with another proof |
| Appendix of the sheet | `problem.tex` of N179 | fb80d351fc533ea036ecd3ccecf39e38 | 06:04 | the audited text in LaTeX, with F1, F2 and O1; compared line by line by the integrator, who also tested the numbers and exponents with a program of his own. Nobody else has read this wording |

The auditor had seen a draft of the proof before it was frozen and did not open the reconstruction. The blind reader opened only the statement.

## Fixes of the hostile audit

* **F1** (end of the proof of Lemma 3). *Old:* "for large γ this is (K). For τ > γ: […] so the left side is at most its value at τ = γ, and e^{−4γ} ≤ e^{−γ/300}." This gives 2C₃ in place of C₃. *New:* "for large γ this is (K) for 1 ≤ τ ≤ γ, with ½C₃ in place of C₃. For τ > γ: […] the left side is at most its value at τ = γ, which is at most ½C₃e^{−H(0)}(e^{−4γ}+e^{−γ/300}) ≤ C₃e^{−H(0)}e^{−γ/300}."
* **F2** (constants of the theorem). *Added:* γ₀ is the maximum of the threshold of Theorem 6.2 (the source takes γ large and gives no number), of γ₁ in Lemma 3, and of the thresholds for "large γ" in 5.2 and 5.3.
* **O1** (optional; on the sheet as a remark): the direct proof needs only C₃e^{−γ/300} ≤ σ/32, so Theorem 6.2 of the source is needed only for exponentially small σ.
* **O2** (not used): with the new t₁, Section 8 of the source gives the half-time bound of its Theorem 1.1 without + log γ. The auditor read this once, nobody else did. The half-time is settled in another way (N178, seventh pass; Theorem 7.3 of the source and the remark after it).

## The two proofs

*Constructor.* For σ ≤ 1/γ the claim is Theorem 6.2 of the source. For σ > 1/γ: H is concave in the unit disc, so for the process that is reflected at the unit circle Wang's Harnack inequality bounds the kernel, and the spectral gap is at least π²/4; the true process leaves the disc from |z|² ≤ 4/5 only with an exponentially small probability, which absorbs the factor γ of Theorem 3.1. Paths that have not reached |z|² ≤ 4/5 in time are estimated by comparison with an explicit hitting law, data in {|x|² > max(1, γ(t − t₁))} by the measure e^H dx of this set.
*Blind reader.* A potential that is convex in the whole plane replaces the reflection; Lyapunov functions give the exit and entry times; the solution is cut at the height C e^{−H(0)}‖f₀‖_{L¹(μ)}, and a Poincaré inequality for bounded functions gives the decay. Theorem 6.2 of the source is used for σ < 1/γ and for t − t₁ > γ^{1/8}.

## Consequences

Theorems 6.4 and 6.7 of the source hold with the same t₁, because t₁ enters their proofs only through Theorem 6.2. Constructor and auditor read these proofs line by line.

## Quoted, not checked again

Theorems 3.1 and 6.2 of the source; the inequality of Payne and Weinberger for log-concave weights; existence and uniqueness for reflected equations, Girsanov's theorem. Wang's Harnack inequality is quoted, and a short proof by coupling is given.

## Novelty and what is not claimed

New as far as we can tell. The titles of the 18 works that cite the source (citation index, 31 December 2026, 05:58 PT) and three searches on arXiv show nothing on this question; there was no longer search. No constant was computed, and γ₀ is not explicit.
