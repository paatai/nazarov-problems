Curated by Paata Ivanisvili

# AUDIT — target `semi-one-sided-7` (problem N134; 29 December 2026, PT)

**Subject.** F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, end of § 2.3. Theorem 2.4: if Φ majorizes the distribution of |f| on ℝ, Ψ majorizes the distribution of |f̂| on ℝ₋, and liminf_{a,b→∞} e^{97ab log ab}(∫_a^∞Φ² + ∫_b^∞Ψ²) = 0, then f = 0. Nazarov adds that "even the logarithmic factor might have been superfluous". Question of the sheet: is e^{Cab} with an absolute constant C enough?

## Verdict (29 December 2026, 17:26 PT): VERIFIED (hostile audit and blind reconstruction passed). The answer is YES.

The two checks are independent, and they contain two different complete proofs of the main theorem.

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| **Theorem A.** If f ∈ L²(𝕋) has at most n negative frequencies, then \|f̂(−k)\| ≤ exp(C_A(n + ∫log⁺\|f\|)) for all k ≥ 0, C_A absolute | VALID | PROVED (level 1), by another proof |
| **Corollary B.** Coefficient of h ∈ H² that is small on a set F with \|F\| ≥ 1 − β and has at most n lower coefficients: \|ĥ(N)\| ≤ e^{C_A(n+1)}ρ^{1−C_Aβ} | VALID | PROVED |
| **Theorem C.** liminf e^{Cab}(α_f(a) + β_f(b)) = 0 for some C > 128C_A² implies f = 0 | VALID | PROVED, for every C > 32C_A², by another reduction |
| Consequence for the majorants in Nazarov's Theorem 2.4 | VALID | correct |
| **Corollary D.** cost_μ(K) ≤ exp(C_A(#K + μ(𝕋) + 1)) for all μ, K | VALID (I2) | PROVED |
| **Corollary E.** Uniqueness if the negative coefficients decrease exponentially in their number | VALID (I1 for the more general form) | PROVED |

Third reading by the integrator (17:05 to 17:50 PT): every line of both proofs of Theorem A, of both reductions to the circle and of all corollaries was derived again; no error found in the proofs. The numerical facts of both proofs were checked in interval arithmetic.

**One wrong sentence outside the proofs was found and corrected.** The draft said that Theorem I of `paper/semi-one-sided` (item (8)(b) of the sheet) is now a special case of Theorem C. It is not: in that theorem the number and the total length of the short intervals in the spectral sets are not bounded, while Theorem C needs |Σ| ≤ b. The other results on the line in that paper (Theorems A–C, F, Corollaries A.1, A.2, B.1, D.1, D.2, F.1) are special cases of Theorem C, apart from the values of the constants; this was compared with their statements one by one. The corrected text is in Section 1.4 of the paper and at the beginning of “Earlier partial results” on the sheet. Copies of this folder made before 17:50 PT on 29 December contain the wrong sentence.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 9caeda4cb7d8e2bb286d7161f1771861 | the audited text (final version, 16:01 PT) |
| `blind_statements_A.md` | 02574dcd19a35e633eb6e520b88ef1a9 | statements given to the blind reader |
| `audit_hostile_A.md` | eee2c9af959d8a6fba2ae6c218d6a873 | hostile audit (16:06 to about 16:53 PT, report finished 17:45 PT): all claims VALID, no fatal issue, issues I1–I5 |
| `blind_reconstruction_A.md` | ea4101009672fa100f249eae2d82c730 | blind reconstruction, level 1 (finished 17:12 PT) |

## Which proof is printed

Paper: `paper/semi-one-sided-sharp/main.tex` (new).

- **Theorem A, main text (Sections 2–4): the proof of the blind reconstruction.** It is about half as long as the constructor's proof and has a simpler structure: the frequencies are removed in blocks by subtraction, a threshold t for the coefficients is raised when a large coefficient appears, and each raise is paid by a decrease of ∫(log|f| − t)⁺ on a slightly smaller circle. The bookkeeping is an induction of a few lines. One lemma at one scale (Harnack, Cauchy's estimates, two constants, an ordinary differential equation in the radial direction, Turán's lemma for measurable sets) does the work.
- **Theorem A, appendix: the constructor's proof**, which is the one that the hostile auditor has checked line by line. It gives the better constant (8·10¹¹ instead of 2·10¹⁶) and a bound for the highest block of coefficients that may be of independent interest.
- **Theorem C (Section 6): the reduction of the blind reconstruction** (periodization with a random shift of the frequencies instead of a random dilation, exact identities instead of weighted estimates, Lebesgue points at the end). It is shorter and gives C > 32C_A² instead of C > 128C_A²; Theorem C is stated with 32C_A².
- **Corollary D: the duality argument of the blind reconstruction**, written for a slightly more general weight (see below). Corollary E: the general form of I1.

The proof in the main text has been read by its author and by the integrator, but not by the hostile auditor. The paper auditors should check it first. *(Added on 31 December 2026: both auditors of `paper/semi-one-sided-sharp` derived it again, line by line: valid. The paper is final since 29 December 2026, 18:55 PT.)*

## Issues of the hostile audit and where they are settled

| Issue | What was asked | Where |
|---|---|---|
| I1 | The sheet states Corollary E for sequences that only *contain* the negative frequencies; the proof needs a remark (some τ_l may be 0) | Corollary E is stated and proved in this form (Section 5.3 of the paper); sheet, consequence (iii) |
| I2 | Continuity of cost_μ(K) in μ̂(1), …, μ̂(max K) was only quoted | not needed any more: general measures are reached by a weak limit of the extremal functions (Section 5.2) |
| I3 | Sheet text: (a) the height in the first step is allowed; (b) the inequality for the potential holds only for nonempty blocks; (c) 0 < ρ ≤ 1 | the sheet now outlines the other proof, so (a), (b) disappear there; both points are written out in the appendix of the paper (Step C of Proposition A.5; Lemma A.10); (c) is in the statement |
| I4 | α_f here is A_f in `paper/distributional-uncertainty-tail`; reference for C ≥ π² | after Theorem C, and Section 7 |
| I5 | double use of letters | renamed (upright i for the imaginary unit; d_i, γ₀, γ, χ, Γ in the appendix) |

## Changes of statements and additions by the integrator

1. Theorem C with 32C_A² in place of 128C_A² (blind reconstruction).
2. Corollary C.1 (majorants O(e^{−Bt^p}), O(e^{−B't^{p'}}) with conjugate exponents and B^{1/p}B'^{1/p'} > 16C_A²): mentioned in Section 11 of the constructor's text without a proof; the short proof is in Section 6.5.
3. Propositions 5.1 and 5.2: Corollary D for a general weight w with log w ∈ L¹(𝕋), and its meaning for linear prediction with missing observations. The proof is that of Corollary D. *Added by the integrator; not seen by the two checks.*
4. Remarks 4.3, 4.4, 4.5 and 5.3 (both terms in Theorem A are necessary; the logarithm in Nazarov's Lemma 2.5 is necessary; Theorem A for L¹ and for the Smirnov class; decay e^{−c√q} of all coefficients does not imply uniqueness). *Added by the integrator; elementary, with proofs.*
5. The constants of the main proof are q = 3·10⁸, c₁ = 1/(4·10⁵q) (blind text: q = 2·10⁸, c₈ = 1/(339968q)); all conditions were verified again.

## Known and new

New as far as we can tell: Theorem A, Corollaries B, D, E, Theorem C (searches of the constructor, of the auditor and of the integrator, 29 December 2026; the literature sweeps of 21–23 and 29 December found nothing on the question). Nazarov's: the passage from the line to the circle, Turán's lemma for measurable sets (Theorem 1.4 of the paper), and the idea to pay a constant for each low coefficient. The periodization with a shift is the one of Benedicks. For low coefficients in one block next to N an inequality of the kind of Corollary B is due to Beauzamy and Enflo (1985) and Beauzamy (1992, 1995); this credit was found in the sweep of 29 December. Not claimed: a reasonable value of the constant (necessary is C ≥ π²); the lemma for sets F of measure ½; the sharp conjecture cost_μ(K) ≤ D(μ(𝕋), #K); anything on the question with both conditions on half-lines (N130).

All checks were made by automated readers.
