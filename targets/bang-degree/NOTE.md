# NOTE — target `bang-degree` (N145, with N143 and N144)

Curated by Paata Ivanisvili. Locked note, maintained by the coordinator (continuation run, 2026-12-20).

## Source
F. Nazarov, M. Sodin, A. Volberg, *Lower bounds for quasianalytic functions, I. How to control smooth functions?*, Math. Scand.
95 (2004), 59–79, arXiv:math/0208233 ([NSV]), §1, paragraph after Theorem B (p. 5 of arXiv v2). Sheets:
`problems/N143-*/problem.tex`, `problems/N144-*/problem.tex`, `problems/N145-*/problem.tex` (all red, literature status UNCLEAR
because the source states expectations without a precise form).

## Definitions (as in [NSV] §1 and the sheets)
- {M_j} logarithmically convex, M_0 = 1, M_j = M_{j−1} A(j) with A non-decreasing; the class
  C_A = C_A([0,1]) = { f ∈ C^∞[0,1] : ‖f^{(j)}‖_{[0,1]} ≤ M_j for all j ≥ 0 } (so ‖f‖ ≤ 1).
- Bang degree of f ∈ C_A: 𝔫_f = the largest integer N with Σ_{log(1/‖f‖) < j ≤ N} 1/A(j) < e. (Theorem A (Bang): f has at most
  𝔫_f zeros counted with multiplicity. Theorem B: ‖f‖_I ≤ (Γ(2𝔫_f)|I|/|E|)^{2𝔫_f} ‖f‖_E.)
- Basic observation (driving the attack): 𝔫_f = N_A(‖f‖) depends only on the sup-norm ‖f‖ and on the sequence A. Finite for
  every f ≢ 0 iff Σ 1/A(j) = ∞ (quasianalytic case).

## Questions (verbatim in the sheets; the precise readings to be settled here)
- **N145 (main).** "It looks probable that Bang's degree has a certain invariance under real analytic diffeomorphisms of [0,1]."
  Reading in the sheet: for a real-analytic diffeomorphism φ of [0,1] onto itself, is there a class C_{A_φ} (log-convex, M_0 = 1)
  containing f∘φ for all f ∈ C_A, and constants C, C' (depending on φ and A) with 𝔫_{f∘φ} ≤ C 𝔫_f + C', the left side computed in
  C_{A_φ}? Since ‖f∘φ‖ = ‖f‖, this is a comparison of the functions N_{A_φ} and N_A.
- **N143.** Bound 𝔫_f by the degree for polynomials, and by the Bernstein degree 𝔅_f(K,G) = log(‖f‖_G/‖f‖_K) for analytic f.
  The sheet already records: no bound without normalization (f = εx); with ‖f‖_G = 1 on the closed r-neighbourhood G of [0,1],
  Cauchy estimates give 𝔫_f < (𝔅_f + 2)e^{e/r}. Anything beyond this must be a genuinely sharper or more general statement
  (e.g. two-sided comparisons, or general classes).
- **N144.** A calculus for the Bang degree (sums, products, quotients, derivatives), in the spirit of Roytvarf and Novikov–Yakovenko
  for the Bernstein degree. The sheet records cancellation examples showing that naive forms fail.

## Expected shape of the answer for N145 (to be proved or refuted; nothing here is verified)
- Analytic-type classes (A(j) ≍ j, e.g. M_j = j! r^{−j}): f∘φ lies in a class of the same type with r replaced by r' ≍ r/κ
  (κ = max φ' > 1 unless φ = id), and N_{A_φ}(ε) ≤ C(φ, r) N_A(ε): a linear bound holds.
- Slower quasianalytic classes (e.g. A(j) = j log j for large j): if every admissible A_φ must satisfy A_φ(j) ≥ κ' A(j) with κ' > 1
  on long ranges of j, then N_{A_φ}(ε) is at least a power N_A(ε)^{γ}, γ > 1, as ε → 0, and NO linear bound holds. The lower bound
  needs functions of C_A that are extremal at a point where φ' is maximal, together with control of the lower-order Faà di Bruno
  terms (for quasianalytic A, A(j) is at most about j log j, so the leading term κ^j f^{(j)} does NOT trivially dominate).
- Care: "every admissible class" must be handled (not only the minimal one); a log-convex M' ≥ M with M'_0 = 1 does not dominate
  the Bang sums pointwise, so the negative statement must be formulated and proved for every admissible A_φ, or for a precisely
  stated natural family of classes, with the reading stated explicitly.

## Rules
- Do not chase explicit constants. Qualitative statements with any constants are enough.
- Every claim tagged [proved] / [conditional on X] / [numerical] / [failed]. Numerics are evidence only.
- Never write company names in any file. Never run git write commands.

## Claim ledger
(empty)
