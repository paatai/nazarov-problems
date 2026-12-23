Curated by Paata Ivanisvili

# AUDIT_paper_2: paper/reflectionless-cubic-identity

*Reflectionless measures for Riesz transforms of non-integer dimension: non-existence for 1 < s ≤ 4/3, and growth.*
Audited file: `main.tex`, md5 fba249c8b6e8bc3d7c32f597df70a1bf (24 pages, 17 references), the same at the start (11:45 PT) and at the end (12:17 PT). 22 December 2026. Final version.
Independent of audit 1: no file of the other auditor was opened before this report was final.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 4. All statements are correct as printed, and all proofs are complete and correct. The four fixes concern one hypothesis in a definition, two sentences on the literature, and comment lines in the source. They are in `code_audit2/fixes.diff` (tested, see below).

## 1. Proofs

I read every proof line by line and derived every displayed formula again. The statements are those of the record (`targets/reflectionless-square-function/AUDIT.md`) and of the sheets N052, N047, N055; the paper does not claim more.

| Item | What was checked | Result |
|---|---|---|
| 1.1, 1.2 | convergence of (1.2), independence of g; exponents in Theorem 3 and Corollary 4; the three ranges; no range for k ≥ 5; the third range forces d ≤ 11 | correct |
| Lemma 2.1 | against the source; the kernel of [JN18] for Hölder exponent 1 is K_{s,δ}; sign; (c) holds for all Lipschitz f with compact support, not only for those with mean 0 | correct |
| Lemma 2.2 (new form) | varying exponents s_n; the functions f_n have bounded Lipschitz constants, so linearity gives the hypothesis; order of the limits n, τ, T | complete and correct |
| 2.2 (new weight w) | ranges of s', σ, γ; (2.5); (2.6) with 1/log 2 ≤ 2 | correct |
| Theorem 7(a), (b) | antisymmetry; coordinates; bounds for α; multiplier (3.2) and its continuation to Re ζ = −κ/2, also for l = 0; constant in β_l | correct |
| Theorem 7(c) | 0 < Θ_l < π in the three cases; the case d ≤ 11 with (3.6) and (3.7), value 4 log 2 − π + 199/420 = 0.1048 for d = 11 | correct |
| Lemmas 3.1, 3.2 | uniformity for κ in [0, κ_c], large and small ξ, separately l = 0 and l ≥ 1; Plancherel | correct |
| Lemma 4.1 (new weight) | symmetrization (4.3); kernel bound with c_0 = min{3γ/2, 1/2}, both cases; Schur's test; near pairs, both parts | complete and correct |
| Lemmas 5.1, 5.2 | the two terms with T_δ(z) cancel; the pairs with |x−z| < δ; (5.5), (5.6) and the exponents of R and η | correct |
| Lemma 6.1 (other hypothesis than in [RSF]) | homogeneity (6.2); no atoms; the group of translations; dimension | complete and correct |
| Lemma 6.2, Prop. 6.3 (growth t^{k+1}, bad pairs with exponent 1/4) | compactness; a point mass in the limit contradicts (iii); upper and lower bad pairs; covering (6.4); range of the scales for good pairs; Step 1 | complete and correct |
| Lemma 7.1, Props. 7.2, 7.3, Remark 7.4, Theorem 5 | absorption with H_ε < ∞; Step 1 gives τ ≥ 2τ_0, a contradiction; the induction reaches every κ < κ_c; both terms are a^b; density theorem | correct |
| Lemma 8.1, Prop. 8.2 (passage to σ = k) | first ε_j → 0 (needs Prop. 7.2 for each κ < κ_c), then κ → κ_c with Fatou; constants independent of κ; b_κ in a compact part of (0,2); exponent −κ | complete and correct |
| Lemma 8.3, Prop. 8.4 | choice of T; (8.5); Hardy's inequalities; iteration for q(R); exponents in Steps 3 and 4 | complete and correct |
| Theorem 8.5 (merged proof) | the case s ≤ g occurs only for k = 2, s ≤ 4/3; (8.12) from F_r = ∫_r^∞ U_t dt/t; the three ranges of t in (8.13); g + 2(g−k) = 0; end of the proof | complete and correct |
| Theorems 1, 3 | sequence s_n ↓ 4/3 with Lemma 2.2; κ < s; limit exponent 2k/(3s+3−2k) | correct |
| Theorem 2 | (9.1) is [MP, Theorem E(a), (b)]; scaling; sign and size of the pairing; Lemma 2.2 with ε_n(T) ≤ C_2T^{s+1}/n | correct |
| 10.1–10.4 | averaging operator, constant 3/τ; Lemmas 10.2, 10.3; I_ε < ∞; absorption with η = 1/(2C_1); passage from ν to μ | correct |
| 10.5 | the limit is a multiple of ℋ^k on a k-plane through 0; δ_i → 0 | correct |
| Lemma 10.5 | both cases in (a); sums in (b); (c) with constants independent of q | complete and correct |
| Lemma 10.6 | bounds for F with ϱ = t²; both integrals; the claim (10.13) in both cases; gain t^{2−τ/2} | complete and correct |
| Lemma 10.7 | (10.16); bound for h_i; the error b_i → 0; restriction to L | complete and correct |
| Lemmas 10.8–10.10, Section 10.10 | form of the limit; both terms of (10.18); degree 1 gives constant density, degrees 1 and 3 give affine heights, h(0) = 0; contradiction | correct |

**Points that STATUS.md asks to check first (1–7):** all correct; see the lines above.

## 2. Quotations and literature

- [JN18] (arXiv version compiled): Definition 3.4, (3.16), (3.18), (4.1), Lemmas 5.2 and 7.1, Sections 3, 5, 8: numbers and content agree. [JN19]: Question 1.2 and Question 10.4 are quoted verbatim; Section 2.3, Propositions 3.3 and 10.2 agree. [EN18]: Conjecture 1.1, Theorem 2.3, Sections 1 and 2 agree. [PT15]: boundedness on L²(μ) is part of the definition there, as the paper says. [JNT18, Theorem 3.2], [JN16], [CPT16], [CGLT16], [Tol09]: used only for credit, correct. [Mat95, Theorem 6.9]: correct.
- [Vih96, Theorem 5]: if 0 < lower s-density ≤ upper s-density < ∞ μ-almost everywhere and the maximal truncated transform (over radii less than 1) is finite μ-almost everywhere, then s is an integer. This is what Section 1.5 needs (M2).
- Companion papers: [RSF, Theorem 1.1, (3.3), (4.1), Lemmas 4.2, 6.1] and [MP, Theorem E] agree with the final versions named in STATUS.md; the factor 2(s−1) in the limit κ → 0 is right. The descriptions of [PG], [Flat], [HC], [FV] are right.
- Bibliographic data of the ten published papers: compared with Crossref and arXiv, all correct.
- Search (arXiv, OpenAlex lists of the works that cite [JN18], [JN19], [EN18], [PT15], web; 22 December 2026): nothing on Question 1.2(a) or Question 10.4 for 1 < s < d−1 and nothing on the maximum principle for 1 ≤ s < d−1. The closest recent preprint, arXiv:2609.32179, treats integer dimension. The claims of novelty are fair.

## 3. Issues (all MINOR), with exact replacements

Each old text occurs exactly once in `main.tex`.

**M1 (Section 1.1, definition).** Reflectionless measures are defined only for s > 1, but Sections 1.5 and 1.6 use the notion for 0 < s < 1 and for all s in (0,d). The definition and the reason given for the convergence hold for all s in (0,d), as in [JN18, Sections 3, 4].
Old: `Let $s>1$, let $\mu$ be nice, and let $f$ be a real-valued Lipschitz function`
New: `Let $\mu$ be nice, and let $f$ be a real-valued Lipschitz function`

**M2 (Section 1.5, AD-regular measures).** The potentials in [JN18, Lemma 7.1] are renormalized at infinity; for the truncated transforms themselves the sentence is not correct, since the integral over large |x−y| need not converge. The conclusion is right, because differences of two truncations are bounded and [Vih96, Theorem 5] needs only the truncations at radii less than 1.
Old: `the truncated Riesz transforms of $\mu$ are uniformly bounded \cite[Lemma~7.1]{JN18}, and by a theorem of Vihtil\"a \cite{Vih96} this is impossible for $\mu\ne0$.`
New: `the truncated Riesz transforms of $\mu$, suitably renormalized at infinity, are uniformly bounded \cite[Lemma~7.1]{JN18}, and by a theorem of Vihtil\"a \cite[Theorem~5]{Vih96} this is impossible for $\mu\ne0$.`

**M3 (Section 1.5, credit).** For d−1 < s < d the maximum principle is due to Eiderman, Nazarov and Volberg; [EN18, Section 1] only reports it.
Old: `and for $d-1\le s<d$ \cite[Section~1]{EN18}; the companion paper \cite{MP}`
New: `and for $d-1\le s<d$ (for $s>d-1$ by Eiderman, Nazarov and Volberg; see \cite[Section~1]{EN18}); the companion paper \cite{MP}`

**M4 (source file).** Delete the three comment lines about a planned section (`% [Place for one sentence with a reference to the section "Limits of the method".]`, `% [Place for the section "Limits of the method".]`, `% \section{Limits of the method}\label{s:limits}`).

**Considered, no change.**
- The decimals in Section 1.2: 1.808, 2.561, 3.288 are rounded down (1.80814, 2.56155, 3.28849), as on the sheet N055. So the intervals are contained in the true ones.
- "For 0 < s < 1 … for measures whose Riesz transform is bounded on L²(μ)" is exactly what [PT15] states. (By [JN18, Lemma 7.1] and the T(1) theorem this condition should hold for every nice reflectionless measure. This remark is not needed and is not proposed.)

## 4. Style

Author line, `pdfauthor`, and the single disclosure sentence are as required. "As far as we know" is used for novelty. No internal words, no e-mail addresses, no names of tools elsewhere. Three runs: no warnings, no overfull or underfull boxes. The pages were looked at.

## 5. Numerical checks (`code_audit2/`, evidence only)

- `check_identity_b.py`: Theorem 7(b) in d = 3 for signed sums of Gaussians with different centres (all degrees l occur), three pairs (s,κ): both sides agree to 10–13 digits, and every term of the sum is nonnegative. The formula for the transform of α_l for six choices of (s,κ,l,ξ): relative errors 1e-11 to 6e-7.
- `check_signs_exponents.py`: twelve identities between exponents (symbolically); 0 < Θ_l < π for random parameters in the range of Theorem 7(c), and a failure outside of it (d = 16, s = 8, κ = 0.02); the constants in Lemma 10.10(ii) are positive.
- The two programs in `code/` were run again in a copy: same output.

## 6. For the coordinator

- After acceptance two earlier final papers contain outdated sentences, as STATUS.md says: `paper/riesz-max-principle` (abstract, lines 143, 618, 674) and `paper/reflectionless-growth` (abstract, lines 151, 268, 1091). They are not part of this audit.
- `fixes.diff` was applied with `patch -p1` to a copy and compiled three times: no warnings.
