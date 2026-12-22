Curated by Paata Ivanisvili

# AUDIT — target `beurling-malliavin-real-variable` (N151; 21–22 December 2026, PT)

**Question.** J. Mashreghi, F. L. Nazarov, V. P. Havin, *Beurling–Malliavin multiplier theorem: the seventh proof* [MNH], §3.4 (pp. 729–730 of the translation) and §0.7: prove the energy theorem of Beurling and Malliavin by the elementary real-variable approach of the paper. The theorem: if L(Ω) < ∞ and E(Ω/x) < ∞, then for every p ∈ [1,∞) there is a non-zero f with f/ω ∈ L^p and spectrum of arbitrarily small width, and every regularized majorant ω_ε = e^{−P_ε*Ω} is fully admissible.

## Verdict (22 December 2026, 00:16 PT): VERIFIED — N151 SOLVED (answer: yes)
Notation: dP = dx/(π(1+x²)); h is the Hilbert transform of [MNH] on L¹(P); (hu)′ ≥ −η means that hu+ηx is a.e. equal to a nondecreasing function.
1. **Theorem A (energy theorem).** For Ω ≥ 0 measurable with L(Ω), E(Ω/x) < ∞, all σ > 0, 1 ≤ q < ∞, M ≥ 1 there is a non-zero f ∈ L² with spectrum in [0,σ], ∫|f|^pω^{−p} < ∞ for 1 ≤ p ≤ q, and |f| ≤ C_ε(1+|x|)^{−M}ω_ε for every ε > 0.
2. **Theorem B (explicit one-sided majorant).** For every η > 0: a continuous Ω₁ ∈ L¹(P), given by an explicit formula, with (hΩ₁)′ ≥ −Cη and Ω₁ ≥ ⟨Ω⟩_I on the intervals I of a partition of {|x| ≥ 2^N} into arbitrarily small dyadic intervals.
3. **Theorem B′ (exact form).** If Ω = 0 on [−1,1], there is u ≥ Ω with (hu)′ ≥ −η, η = C(∫Ωx^{−2}+E(Ω/x)^{1/2}), ∫u dP ≤ ∫Ω dP+η.
4. **Theorem C (one-sided test).** If u ≥ 0, (hu)′ ≥ −η and σ > η/π, there is a non-zero f ∈ L² with spectrum in [0,σ], |f| ≤ C_ε(1+|x|)^{−M}e^{−P_ε*u} for every ε > 0, and ∫|f|^pe^{pθu}(1+|x|)^M < ∞ for pθ < 1.
5. **Corollary D.** Theorem BM1 (Lipschitz Ω) follows.

The proof of Theorem A from B and C is a real-variable proof in the sense of [MNH, §§0.5–0.6]: no function of a complex variable, no harmonic or superharmonic function, no potential theory, no Dirichlet integral, no extremal problem, no weak compactness; f is given by the formula of [MNH].

*Is the question answered completely?* Yes. [MNH, §3.4] states two theorems, one for 1 ≤ p < ∞ and one for p = ∞ (the weights ω_ε), under L(Ω) < ∞ and E(Ω/x) < ∞ alone, and asks for a proof by the approach of the paper. Theorem A contains both with exactly these hypotheses, and its proof uses only tools that [MNH] allow. Nothing of the question is left over.

*Not claimed:* anything for ω itself when p = ∞ (false without regularization); novelty of the theorem (1962).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 4c347a17a64c7c11d5eeb56123bdc0cb (audited); 40274c27c0fec6670e1699025f801aec (now) | complete proofs; since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 96ab0d5fce16a8aa425369c3aa6bd1fe | hostile audit |
| `blind_statements_A.md`, `blind_reconstruction_A.md` | 03138c7ea5ad4dfc004cc939772944e4, 4169e76b3f8163d27810e138c179dd25 | blind reconstruction, level 1, with complete proofs |

`code_A/`, `code_audit_A/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit A** (23:32 PT–00:04 PT). All claims VALID, every step re-derived. Theorem A is exactly the statement asked for, and Sections 3 and 4 of the file are real-variable in the sense of the source; Section 5 (duality) is not. Four fixes of credit and wording (below). Tests: the construction of Theorem B on 12 examples ((HF)′ ≥ −3.2η, Ω₁ ≥ 1.5⟨Ω⟩_I, all intermediate bounds), Theorem C for a measure with atoms up to 89, formula (3.6) by FFT, the identities of the duality proof.
- **Blind reconstruction A** (level 1, statements only; first complete version 00:06 PT, completed 00:14 PT). All five statements VALID, with own complete proofs and no correction. The proofs are different: (i) the one-sided condition is equivalent to u ≥ P_ε*u−ηε for all ε; applied to −log|f| it gives the pointwise bound of Theorem C at once, and the integral bound follows from Zygmund's exponential estimate for h of a bounded function; (ii) the majorant is the limit of the iteration F ↦ max(F, P_ε*F−ηε), with an a priori bound for its integral and a comparison argument that localizes it; so Theorem B′ has a proof without functional analysis, even with ∫u dP ≤ η.
- **Comparison of the statements** (word by word): S1 = Theorem C, S2 = Theorem B, S3 = Theorem A, S4 = Corollary D, S5 = Theorem B′; same definitions, hypotheses and conclusions. The only difference: the words "given by an explicit formula" in Theorem B are not in S2; that the majorant is explicit was checked by the audit alone (formula (4.10)). The majorant of the reconstruction is a limit of an explicit iteration.
- **Third reading** by the recorder (author of the audit; the audit report was finished before the reconstruction was opened): Sections 1–8 of the reconstruction read line by line, no gap. Checked in particular: the change of the functional J_ε in one step of the iteration; the least element for all ε = 2^{−k}; both competitors in the localization ((ε/π)(1/4+64/400)η ≤ εη; ηr/16 > 21ηr/400); the constant 82 ≥ 256/π in the sum over blocks; the exponents in S1(b). The iteration was also tested numerically (`code_audit_A/check_sweeping.py`).

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1 | credit to Koosis (Ann. Inst. Fourier 33 (1983), Lemma 5 and §5) for the existence of one-sided majorants in potential-theoretic form | on the sheet, errata |
| F2 | closest real-variable tests: [MNH, §1.11], mainly increasing functions (Havin–Mashreghi 2003, Baranov–Havin 2006) | on the sheet, errata |
| F3 | the Poisson kernel is used as a convolution kernel; the duality proof is not of the kind asked for | on the sheet, errata |
| F4 | wording of the sheet | on the sheet |

The sheet prints the proof of Theorem C from the reconstruction (complete up to standard facts), Theorem B with the constructor's proof in brief, and Theorem B′ with the iteration of the reconstruction in brief.

## Known and new
- *Known:* Theorem A (A. Beurling, P. Malliavin, 1962), with proofs by potential theory, energy or complex analysis. One-sided majorants in potential-theoretic form: Koosis 1983; N. Makarov, A. Poltoratski, Invent. Math. 180 (2010), §5.1–5.2, after L. de Branges, with an extremal problem in the Dirichlet space and a complex-analytic test for exponents p < 1. The formula for f and the maximal essential intervals: [MNH] (Nazarov), I. Vasilyev (2024).
- *New as far as we can tell:* a real-variable proof of the energy theorem; the explicit one-sided majorant; the real-variable test without an upper bound for (hu)′.
- *Relation to the first pass* (`targets/bm-energy-real-variable/`): there it was shown that a majorant with (hΩ₁)′ bounded above does not exist for some weights of finite energy. This stands; the new proof does without that bound. The "missing lemma" (QN) of the first pass is now proved: take Ω₁ = −log|f|.

## What stays open
Nothing of the question. Two natural further questions were answered later in the same night, see problem N150 (`../bm-common-approach/`, `../beurling-malliavin-common-method/`): majorants that vanish on a discrete set (the second theorem of Beurling and Malliavin), and a description of the weights for which all e^(−P_ε*Ω) are fully admissible.

## Record
Sheet N151 (status solved; new section, earlier results kept after it), openness file `catalog/openness/E2_approx_fourier.md` (P038-Q2), index entry N151.
*Paper.* `paper/bm-energy-real-variable/`, version 2 (final, 22 December 2026, 16 pages; both paper audits ACCEPT WITH FIXES, all fixes applied), replaces the version of 10 December, which called the question open. It prints the test in the form of the reconstruction; a new, shorter proof of Theorem B′ (the iteration of the reconstruction, applied to the odd function Ω/x as in the constructor's remark at the end of § 5.4; no blocks); and a simplified form of the explicit majorant (measures on the maximal heavy cells, only the truncation lengths are regularized). These two arguments were not part of the checks above; both paper audits have checked them line by line. Theorem 1.7 of the paper (phases with τ′ ≥ δ|x|^ν, the more general theorem of Makarov and Poltoratski) is not part of this target: found by the second paper auditor, checked at the merge. No other paper is concerned.
