STATUS: COMPLETE (paper auditor 2, 2026-12-07). Verdict: PASS WITH MINOR REVISIONS (required changes R1–R4).

# Paper audit 2: `paper/leja-complex/main.tex` (md5 ec66bcd9bb0309b8a33145205486b6a7)

Author: Curated by Paata Ivanisvili. Role: paper auditor 2 of 2 (independent; `AUDIT_paper_1.md` not read).

Read: `targets/ROLES.md`; `main.tex` (all 700 lines), `main.pdf`, `STATUS.md`, `code/`; `targets/leja-complex/` (`NOTE.md`,
`constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `blind_statements.md`, `AUDIT.md`); `data/src/P129/and.naz.21.1.tex`.
Third-party sources were downloaded to `/tmp/audit2/src` only: arXiv:2111.12974v1 (PDF and TeX), arXiv:2607.01836v2 (TeX and .bbl),
arXiv:1607.02006, arXiv:1503.01731 and arXiv:1411.5527 (TeX), arXiv:2111.04607v1 (PDF), and arXiv metadata from the arXiv API.
Web look-ups: journal records for [Ha], [Ir], [Ch15], [CT], [TT], [To]; the published text of [Ir]; the contents page of [Ra];
arXiv:1612.00519 (for the scope of [TT]); arXiv:2610.40177. Scratch work in `/tmp/audit2/`. No repository file other than this one
was changed.

## Summary

I checked every proof line by line, with emphasis on §6 (Theorem C) and §7, and found no mathematical error. No statement goes
beyond the verified list in substance: the paper never claims polynomial growth for general regular compact sets in the plane
(that case is Question 1.1 and Problem 9.1, and Proposition 7.2 is explicitly conditional on the separated complex Key Lemma).
The hostile fixes F1–F6 are all applied. Every use of Hauke's computer-assisted bound is labelled conditional. Build, PDF,
metadata and hygiene pass, and the numerics reproduce exactly.

Four local corrections are required; none affects a theorem.
- R1: Remark 7.9 cites equation numbers of [Ha] that do not match arXiv v1, the version the bibliography fixes.
- R2: one sentence after Theorem A uses Pouchol's unrefereed exponent without saying that the result is conditional.
- R3: three bibliography entries ([Ha], [Ir], [Ch15]) are listed as preprints, but all three have been published.
- R4: the novelty paragraph says that polynomial bounds for "Leja-type sequences" in the plane were known only on the disc.
  Irigoyen, who is already cited, proved a polynomial bound for conformal images of disc Leja points on sets bounded by
  Alper-smooth Jordan curves. The novelty claims about Theorems A–C are unaffected.

## Duty 1: statements, proofs, fixes F1–F6, conditional labels

Checked line by line (all correct unless noted):

- §2. Lemma 2.1 (Bernstein–Walsh). Lemmas 2.2 and 2.3 (the two reductions): the argument of [AN, §3] uses no property of R, and
  the case n′ = 0 is handled. Theorem 2.4 is [AN, Lemma 2] (checked against `data/src/P129`, lines 309–320: D ≥ Δ > 0, no separation
  required for x_q). Remark 2.5: γ_τ is used only in remarks, and the arithmetic 1 + 2γ* = 2.2609, 1 + 4γ* = 3.5218 is right.
  Lemma 2.6: the Joukowski comparison; the ellipse distance ≥ a − 1, which gives g_{[−1,1]}(w) ≤ √(2 dist(w, [−1,1])); the bound
  |T(z) − T(x)| ≤ 3δ; the constant √(6δ)/sin(Θ/4); the extension to unions of arcs and to regularity. Lemma 2.7: r_0 = 1 after
  enlarging C; the nearest point of E lies on ∂Ω; G_E(δ) ≤ 2^β C δ^β for δ ≤ 1/2.
- §3. Lemma 3.1 (Möbius covariance: the c_i, the exponents e_i ≥ 0 with Σ e_i = q − 1, log W), Lemma 3.2 (pole choice), and the
  Cayley map φ_p(z) = i(p + z − 2c)/(p − z) with φ_p(e^{iθ}) = −cot(θ/2) in the normalized case and |A| = 2r.
- §4. Theorem A(i); Corollary 4.1; Theorem A(ii), including unions of arcs and the explicit constant (d*(K) ≥ 2r cos(Θ/2),
  diam(K) ≤ 2r sin(Θ/2), δ = r/n²). Remark 4.2 is correct but worded loosely (O1).
- §5. Lemma 5.1, all steps (Thales reformulation; reflection so that y_+ ≠ y_q; the arc of length θ_Δ/2; covering with ε = θ_Δ/8;
  sin(x/8) ≥ sin(x)/8). Proposition 5.2 (16rD/Δ² ≥ 8 for q ≥ 2; 32r²/Δ²; antipodal pole with 2rD/(Δ√(4r² − D²)); (2D/Δ)^κ for
  D ≤ √3 r; crossing at s² = 256/65, which gives √65). Remark 5.3 (q = 1 excluded). Theorem B(i)–(iv), including the small-n case
  of (iv). Remark 5.4 (lower Lipschitz constant 2r/π; γℓ/L). Remark 5.5 ((4/c)(r/Δ)^{1+s}).
- §6 (Theorem C). (i) x_k ∈ T for k ≥ 1 by the maximum principle, and (x_k)_{k≥1} is τ_a-Leja on T with τ_a = (1 − |a|)/(1 + |a|),
  by the Poisson bounds τ_a ≤ P_a ≤ 1/τ_a. (ii) ‖Q‖_T ≤ 1 + Λ′_{n−1}, and |Q(a)| ≥ ‖Q‖_T^{1−1/τ_a} by the Poisson representation of
  log|Q| (the radial limit with |ρζ − x|² = (1 − ρ)² + ρ|ζ − x|² and dominated convergence are correct); the case n = 2.
  (iii) The exponent (1 + 2κ_a)/τ_a and the constant (1 + τ_a^{−1})(2c_a)^{1/τ_a}. Remark 6.1 (1) and (2) (O4). For a = 0, the
  bound Λ_n ≤ 2n − 1 (line 146) follows from (ii) with τ_a = 1 and Ounaïes's Λ′_{n−1} ≤ n − 1, because (x_k)_{k≥1} is then a Leja
  sequence of T.
- §7. Definition 7.1 and Propositions 7.2–7.4 (packing q ≤ (1 + 2D/Δ)² ≤ 9(D/Δ)²; (A, C) ↦ (3A, 9^A C)). Proposition 7.5 (Sudler
  identity, including the empty composition for q = 1). Corollary 7.6: an independent brute force over the four switching
  sequences gives I_1 = min(P_2, P_1²) = P_2(α) = 2.5183… > 2. Lemma 7.7: each rule preserves the sum and raises the multiplicity
  vector lexicographically from the top index, and terminal multisets are Zeckendorf representations. Proposition 7.8:
  z(F_m − 1) = ⌊m/2⌋ (checked for m = 1, …, 6), F_m ≤ φ^m, ρ^{−1/2} q^{log ρ/(2 log φ)}. Remark 7.9: the mathematical reading of
  [Ha] is right, but the equation numbers are wrong (R1). With ρ_H = 1.13 the exponent log ρ_H/(2 log φ) = 0.127 is right.

Verified list. No theorem, proposition, lemma or corollary claims polynomial growth for general regular K ⊂ C. Theorem B covers
regular subsets of circles only (F6). Proposition 7.2 is conditional on CKL_sep. The abstract, §1 and §9 say that the general
case is open.

Hostile fixes. F1: q ≥ 2 in Proposition 5.2, and Remark 5.3. F2: [CT, Theorem 1.7] and pp. 562–563 in Lemma 2.7. F3: [Po, Lemma 1.1]
and [Po, Remark 1.1] are cited correctly (checked in the TeX source of v2). F4: (3A, 9^A C) in Proposition 7.3. F5: the growth in
Remark 7.10 is called numerical evidence, and the identity is proved. F6: Theorem B is stated for regular subsets of circles. All
six are applied.

Conditional labels. Hauke: the abstract ("under a lower bound … implicit in a computer-assisted proof of Hauke"), the
introduction (line 152), Proposition 7.8 ("Assume (H)"), Remark 7.9 ("conditional on it") and §9 ("under (H)") are all labelled.
Pouchol: Remark 2.5 and the related-work paragraph are labelled; the sentence at line 120, right after Theorem A, is not (R2).

## Duty 2: the 13 items beyond the verified list

| Item | Verdict |
|---|---|
| 1. Lemma 2.6: Steps 1–4, unions, regularity | Correct. |
| 2. Lemma 2.7: passage from [CT] to G_E(δ) ≤ 2^β C δ^β | Correct. The passage from uniform Hölder continuity to the bound is elementary and right. The reading of [CT] itself rests on `audit_hostile.md` (the PDF of [CT] is restricted to the Szeged network, so I could not re-read it); [AN] cites the same pp. 562–563. |
| 3. Lemma 5.1: (V1), (V2) with Δ/8 | Correct. |
| 4. Proposition 5.2 constants, including 65^{1/4} in Theorem B(i) and Proposition 7.4 | Correct. |
| 5. Theorem A(ii) for unions of arcs, with the explicit constant | Correct. |
| 6. Theorem B(ii)–(iv) constants and the small-n case of (iv) | Correct. |
| 7. Theorem C(ii) exponent 1/τ_a; constant in C(iii) | Correct. |
| 8. Remark 6.1 (1), (2) | Correct (optional O4). |
| 9. Corollary 7.6 | Correct (independent brute force). |
| 10. Lemma 7.7; explicit bound in Proposition 7.8 | Correct. |
| 11. Remark 7.9: the reading of Hauke | Mathematics correct; equation numbers do not match arXiv v1 (R1). STATUS item 11 has the same error, with different wrong numbers. |
| 12. Remarks 5.4 and 5.5 | Correct. |
| 13. Remark 2.5 arithmetic | Correct, and labelled conditional there (but see R2 for line 120). |

Detail for item 11. In the arXiv v1 PDF of [Ha] (the only arXiv version), the decomposition
P_N(φ) = P_{F_n}(φ) ∏ P_{F_{n_i}}(φ, ε_i) is an unnumbered display in §2.2, the formula for ε_i is (19), and the bounds ε_i < 0.3
and ε_i > −0.19 are (20) and (21). Pseudo-concavity is (28), the minorant P_β is (29) (P*_β is (30)), and its parameters are fixed
by Corollary 5(i). Section 3 proves (31), (32) and (33). The evaluation min{P(−0.19), P(0.3)} ≈ 1.13 is in the proof of (32), and §3
says: "We verify (31) – (33) for all n ⩽ 7 and hence, N < F_8 = 21, by explicit computations, so we will assume throughout the rest
of this section that n ⩾ 8, N ⩾ 22." Equations (46)–(54) belong to §4 (the case b = 5). Theorem 2(ii), equation (7), states
min_{N≥1} P_N(β) = P_1(β) for 1 ≤ b ≤ 5, so [Ha, Theorem 2(ii)] is right. The shifted factors have indices n_i ≥ 2, so they are
P_{q_k}(φ, ε) with k ≥ 1, which is the range for which [Ha, §2.3] gives P_{q_k}(β, ε) ≥ min{P_β(a), P_β(b)}. The argument of
Remark 7.9 therefore holds, but "(28)–(32)", "(49)" and "proof of (54)" point to the wrong places in v1.

## Duty 3: citations and bibliographic data

Checked against the sources:
- [AN]: the quote is on printed page 5 of the arXiv v1 PDF, inside Section 2 "Main results" (pp. 4–5), as the paper says. Also
  checked: Theorem 2, Lemma 1, Lemma 2, the universal bound τ^{−1}(2/τ)^{q−1} (stated in §3 and proved in §5; see O3), the
  exponential example (§3), and the citation of [CT, pp. 562–563] in §2.
- [Po] (TeX of v2): title and author. Lemma 1.1 (q ≥ 2, constant 2τ^{−2}, exponent γ_τ = γ* + 2λ^{−1} ln(1/τ), γ* ≈ 0.6304).
  Remark 1.1 (log₂(3/2) ≈ 0.585). Theorem 1.1 (all τ ∈ (0, 1], all τ-Leja sequences, every non-polar K ⊂ C, Widom factor).
  Theorem 1.2 (O(n^{1+γ_τ}) on finite unions of intervals when γ_τ < 1). The phrase "requires significantly new ideas" (line 1133).
  The environment numbers (Theorem 1.1, Lemma 1.1, Remark 1.1, Theorem 1.2) are right.
- [Ha]: title, author, v1, Theorem 2(ii), §§2.2, 2.3 and 3 are right; the equation numbers are wrong (R1). Published in
  Acta Arith. 204 (2022), no. 1, 41–82 (DOI 10.4064/aa211129-23-3), not a preprint (R3).
- [Ou] (TeX): title. Λ_{E_k} is the Lebesgue constant of the k points e_0, …, e_{k−1}, so "Λ_n ≤ n" (line 135) and Λ_n ≤ 2n − 1
  (line 146) use the paper's indexing correctly. The bound 2^{−p_0/2} k; the summaries of [BCC] (structure of disc Leja sequences),
  [CP] (O(k log k), Λ_{2^m−1} = 2^m − 1, the conjecture Λ_k ≤ k), [Ch13] (2k) and [Ir] (π e^{3π}); all with e_0 ∈ T.
- [Ch15] (TeX): the title as printed (the arXiv listing title differs slightly; the paper uses the printed and published title).
  Λ_k ≤ 3√(k(2^{σ_1(k)} − 1)) is in the source (lines 609 and 1146). Published in Curves and Surfaces, Lecture Notes in
  Comput. Sci. 9213 (2015), 109–128 (DOI 10.1007/978-3-319-22804-4_9) (R3).
- [Ir]: the constant π exp(3π) (published Theorem 1.2, for Leja sequences of the disc with |η_1| = 1). The title in the paper is
  the title of the published version, Ann. Polon. Math. 119 (2017), no. 1, 23–47 (DOI 10.4064/ap4027-2-2017) (R3). Its Theorem 1.3
  and Corollary 1.4 are relevant to the novelty paragraph (R4).
- [CT]: Acta Sci. Math. (Szeged) 70 (2004), no. 3–4, 557–608 (repository record of the journal). The statements of Theorem 1.7
  and pp. 562–563 rest on `audit_hostile.md`; the full text is access-restricted.
- [TT]: the scope stated in the paper ([−1, 1], and sets with piecewise C² outer boundary) agrees with Andrievskii,
  arXiv:1612.00519, §1 ([TT, Theorem 6.3] on [−1, 1], "Leja points on the compact set with a piecewise C²-smooth outer boundary").
- [To]: the abstract says that the Lebesgue constants of Leja points are subexponential on every set of positive logarithmic
  capacity, and that the same holds for τ-Leja points. This matches the paper.
- [Ra]: London Math. Soc. Student Texts 28, Cambridge University Press, 1995. Chapters 2–5 are subharmonic functions, potential
  theory, the Dirichlet problem (with §4.2 "Criteria for Regularity" and §4.4 "Green's Functions") and capacity, so both
  citations fit.
- The bibliographic data of [AN], [BCC], [CP], [Ch13], [Le], [Ou], [TT] and [To] agree with the independently compiled bibliography
  of [Po], and those of [BP], [CP], [CT] and [TT] with the bibliography of [AN]. [Ze] is the standard reference.

## Duty 4: novelty

The novelty claims are all qualified ("As far as we can tell, …", "we have not found its use for the quotient I_τ in the
literature"), and those about Theorems A–C agree with `audit_hostile.md` §4: new as far as we can tell, with subexponential growth
known, and the Möbius identity classical. The case a = 0 is correctly presented as a reduction to known results (line 146).

One statement about prior work is too broad. Line 155 says that polynomial bounds "for Lebesgue constants of Leja-type sequences
were known only on subsets of the real line [AN, Po] and for Leja sequences (τ = 1) of the closed unit disc started on the unit
circle". However, [Ir] (both arXiv:1411.5527 and the published version, Theorem 1.3 and Corollary 1.4) proves Λ_N(K) = O(N^{1+2A/ln 2})
for the images Φ(η_j) of a disc Leja sequence under the exterior conformal map Φ onto C̄ ∖ K, where ∂K is an Alper-smooth Jordan
curve. These points are not Leja sequences of K, so Theorems A–C remain new as far as I can tell. But the sentence as written
(with "Leja-type") is contradicted by a paper the authors cite, and `audit_hostile.md` does not mention this result. R4 restricts
the sentence to Leja and τ-Leja sequences and records Irigoyen's result.

A search for recent work found nothing that overlaps Theorems A–C. The closest item is arXiv:2610.40177 (Oct. 2026,
multivariate lower grids built from disc Leja sequences started on T and their conformal images), which does not treat τ < 1,
arcs or interior starting points.

## Duty 5: numerics

I reran copies of `code/checks.py` (2.1 s) and `code/lebesgue_table.py` (7.1 s) in `/tmp/audit2/code`; both outputs are identical to
`code/checks.txt` and `code/lebesgue_table.txt`. All 14 rows of Table 1 match.
- Remark 7.10: log I_1 = 4.021, 6.247, 8.004 and 8.882 at q − 1 = 88, 986, 6764 and 17710. The ratios lie in 0.8958–0.9080, inside
  [0.89, 0.91]. The Zeckendorf compositions are optimal in all cases, and min_{N≤10⁵} P_N^{1/z(N)} = P_1.
- §8: |Q(a)| ∈ [0.700, 7.549] (the paper says between 0.7 and 7.6). The maximal log-error in identity (3.1) is 5.36·10^{−13}, and
  the antipodal transfer gap is 2.2·10^{−16}.
- The finite check of (H) for N ≤ 21 in 50 digits gives the minimum P_1(α) = 1.8640…, as stated.

The paper presents these computations as evidence only. One nit: the docstring of `code/checks.py` says "about 15 s", but the
script runs in about 2 s (O6).

## Duty 6: build, PDF, metadata, hygiene

- Three pdflatex passes on a scratch copy (`/tmp/audit2/build`) give no warnings, no undefined references or citations, and no
  overfull or underfull boxes; the document has 15 pages.
- The committed `main.pdf` matches the source: the extracted text of the scratch build is identical to that of the committed PDF,
  and only CreationDate/ModDate and the trailer /ID differ.
- Metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- The required acknowledgment sentence (the one specified in the task) is line 647, directly before `\begin{thebibliography}`.
  It is the only line of the source, and of the PDF text, that contains a company, lab, product or agent name (checked by
  searching both).
- Hygiene: all third-party downloads are in `/tmp/audit2/src`. I created nothing in the repository except this file.

## Duty 7: writing

The paper is precise and plain, and conditional results are stated as conditional, apart from R2. The wording of the novelty
paragraph needs R4. Smaller wording points are O1–O5.

## Required changes

R1 (Remark 7.9, `main.tex` line 580: Hauke's equation numbers). Make three replacements:
- Replace `\cite[(28)--(32)]{Ha}` with `\cite[\S2.2, (19)--(21)]{Ha}`.
- Replace `where $P$ is an explicitly computable minorant \cite[(49)]{Ha}` with
  `where $P$ is the explicitly computable minorant \cite[(29)]{Ha} with the parameters fixed in \cite[Corollary~5(i)]{Ha}, and the bound extends from the endpoints to the whole interval by pseudo-concavity \cite[(28)]{Ha}`.
- Replace `\cite[\S3, proof of (54)]{Ha}` with `\cite[\S3, proof of (32)]{Ha}`.

Update `STATUS.md` to match:
- Line 82: replace `decomposition (28)–(32), minorant (49), proof of (54)` with
  `decomposition §2.2 with shifts (19)–(21), minorant (29) with (28) and Corollary 5(i), evaluation in the proof of (32)`.
- Line 106: replace `(definition (27), shifts (31)–(32), minorant (49))` with
  `(decomposition §2.2, shifts (19)–(21), minorant (29) with (28) and Corollary 5(i), evaluation in the proof of (32))`.
- Line 123: replace `(28)–(32), (49), proof of (54)` with `(19)–(21), (28)–(29), Corollary 5(i), proof of (32)`.

R2 (`main.tex` line 120: Pouchol's exponent, conditional label). Replace
`If the improved exponent of the real Key Lemma announced by Pouchol \cite{Po} is used, the exponent becomes $1+2\gamma^\star\approx2.261$ (Remark~\ref{rem:pouchol}).`
with
`If the improved exponent of the real Key Lemma stated in the unrefereed preprint \cite{Po} is admissible, the exponent becomes $1+2\gamma^\star\approx2.261$; this is conditional on \cite{Po} (Remark~\ref{rem:pouchol}).`

R3 (bibliography: three published works listed as preprints).
- Replace `\bibitem[Ha21]{Ha}` with `\bibitem[Ha22]{Ha}`, and replace
  `preprint, arXiv:2111.12974v1, 2021. Section and equation numbers refer to this version.` with
  `Acta Arith. \textbf{204} (2022), no.~1, 41--82; arXiv:2111.12974v1. Section and equation numbers refer to arXiv version~1.`
- Replace `\bibitem[Ir14]{Ir}` with `\bibitem[Ir17]{Ir}`, and replace `for the unit disk}, preprint, arXiv:1411.5527, 2014.` with
  `for the unit disk}, Ann. Polon. Math. \textbf{119} (2017), no.~1, 23--47; arXiv:1411.5527.`
- Replace `and on $\Re$-Leja sequences}, preprint, arXiv:1503.01731, 2015.` with
  `and on $\Re$-Leja sequences}, in: Curves and Surfaces, Lecture Notes in Comput. Sci. \textbf{9213}, Springer, Cham, 2015, 109--128; arXiv:1503.01731.`
- In `STATUS.md` line 123–124, replace `It is cited as an arXiv preprint; the published version was not checked.` with
  `It is cited with its journal data (Acta Arith. 204 (2022), 41–82) and the numbering of arXiv v1.`

R4 (`main.tex` line 155: novelty paragraph). Replace
`As far as we can tell, polynomial bounds for Lebesgue constants of Leja-type sequences were known only on subsets of the real line \cite{AN,Po} and for Leja sequences ($\tau=1$) of the closed unit disc started on the unit circle \cite{CP,Ch13,Ch15,Ou}; for general compact sets in the plane only subexponential growth was known \cite{TT,To}.`
with
`As far as we can tell, polynomial bounds for Lebesgue constants of Leja and $\tau$-Leja sequences were known only on subsets of the real line \cite{AN,Po} and for Leja sequences ($\tau=1$) of the closed unit disc started on the unit circle \cite{CP,Ch13,Ch15,Ou}; for general compact sets in the plane only subexponential growth was known \cite{TT,To}. For other point sets in the plane, Irigoyen \cite[Theorem~1.3 and Corollary~1.4]{Ir} proved $\Lambda_N=O(N^{1+2A/\log2})$, with $A$ depending on $K$, for the images $\Phi(x_0),\Phi(x_1),\dots$ of a Leja sequence of $\Dbar$ started on $\T$, where $\partial K$ is an Alper-smooth Jordan curve and $\Phi$ maps $\Cbar\setminus\Dbar$ conformally onto $\Cbar\setminus K$; these points are in general not a Leja sequence of $K$.`

Each "old" string above occurs exactly once in `main.tex`. I applied R1–R4 and O1–O5 to a scratch copy (`/tmp/audit2/build_rev`,
script `/tmp/audit2/apply_rev.py`). Three pdflatex passes are clean (no warnings, no undefined references, no overfull or
underfull boxes), the document still has 15 pages, and the metadata is unchanged.

## Optional changes

O1 (Remark 4.2). Replace `differs from the bound \eqref{eq:AN} for subsets of $\R$ only by the factor $\cos(\Theta/2)^{-\kappa}$`
with `is at most the bound \eqref{eq:AN} for subsets of $\R$ times the factor $\cos(\Theta/2)^{-\kappa}$`. The ratio is
(2r/d*)^κ ≤ cos(Θ/2)^{−κ}, not equal to it.

O2 (§9, line 626). Replace
`Without mutual separation the constant $2/\tau^2$ of Theorem~\ref{thm:KL} fails in the plane (Corollary~\ref{cor:q3})` with
`Without mutual separation the bound of Theorem~\ref{thm:KL} fails in the plane already for $\tau=1$ and four points (Corollary~\ref{cor:q3})`.
For this configuration I_τ = τ^{−1} P_2(α), which exceeds 2/τ² only for τ > 2/P_2(α) ≈ 0.794.

O3 (Related work, line 159). Replace `grows exponentially in $q$ \cite[\S3]{AN}` with `grows exponentially in $q$ \cite[\S\S3, 5]{AN}`,
since the universal bound is stated in §3 and proved in §5 of [AN].

O4 (Remark 6.1(2)). After `and for $\tau\le\frac12$ the sequence can be continued as a $\tau$-Leja sequence by $x_k=0$.` add
`For every $\tau<1$, points of $\D$ close to a point of maximum on $\T$ are admissible, by continuity.` The remark's claim covers
every τ < 1, but its example covers only τ ≤ 1/2.

O5 (line 159). Replace `He also proves the lower bound` with `He also states the lower bound`, so that [Po] is described in the
same way throughout.

O6 (`code/checks.py` docstring). Replace "about 15 s" with "about 2 s".

VERDICT: PASS WITH MINOR REVISIONS (required R1–R4; optional O1–O6).

## Re-review (round 1)

Re-review by paper auditor 2, 2026-12-07. I checked only what was requested: the text inserted in `main.tex` (md5
c2799049607de4b4d50018b4d792a810), found by a word diff against /tmp/lc_before_rev.tex (md5 ec66bcd9bb0309b8a33145205486b6a7); the
build; the committed PDF; the metadata, author line and acknowledgment; and `STATUS.md`. Both sources have 701 lines, and every
change is inside an existing line (lines 99, 120, 152, 155, 159, 363, 399, 476, 580, 626, 652 and 670–676). The blobs committed at
HEAD have the stated md5 sums. I did not read `AUDIT_paper_1.md`.

1. Novelty (line 155), my R4 merged with auditor 1's R4: confirmed, no objection. The zbMATH review of [CP] (Zbl 1222.41003)
   states the result in the form the sentence uses. Let K be a compact set whose boundary is an Alper-smooth Jordan curve, let φ map
   the exterior of the disc conformally onto the exterior of K, and let (e_k) be a Leja sequence of the disc with e_0 = 1. Then the
   Lebesgue constants of φ(e_0), …, φ(e_{k−1}) grow at most polynomially in k. So "where ∂K is an Alper-smooth Jordan curve" is
   right for both [CP] and [Ir], and "started on T" matches e_0 = 1 up to a rotation. The exponent 1 + 2A/log 2 is attributed to
   [Ir] alone, as it should be ([Ir, Corollary 1.4]). Three further sources agree:
   - the introduction of Calvi–Phung, Proc. Amer. Math. Soc. 140 (2012), arXiv:1102.3629;
   - Białas-Cież, Kosek and Stawiska, arXiv:1709.06630 ("Different methods were used to prove (in [CP1] and [Ir]) …", about Leja
     sequences on a circle carried over by the Riemann map);
   - [Ir], whose estimate (5.3) is proved "using the same method as for [CP, Theorem 13]".
   I could not open the full text of [CP], so its hypothesis is taken from the review. The closing clause, "these points are in
   general not a Leja sequence of K", is correct.

2. Remark 7.9 (line 580) is my R1 verbatim. It agrees with [Ha] (arXiv v1), §3: "We verify (31)–(33) for all n ⩽ 7 and hence,
   N < F8 = 21, by explicit computations, so we will assume … n ⩾ 8, N ⩾ 22". N = 21 is a Fibonacci number, so P_21 ≥ P_1 by
   [Ha, Theorem 2(ii)], and N = 21 also lies in the paper's own finite range N ≤ 21. Section 4 of `code/checks.py` does that
   computation in 50-digit arithmetic, and `code/checks.txt` (line 19) records the minimum 1.86406484763 at N = 1, as the remark
   states.

3. Related work (line 159), auditor 1's R5 with my O3. In [AN, §3] the configuration is x_0 = 0, x_j = (−Λ)^{j−1} with
   Λ = 1 + 1/τ, giving I_τ = τ⁻¹(1/τ + 1/(τ+1))^{q−1}. The same section announces the universal bound τ⁻¹(2/τ)^{q−1}, which is
   proved in §5. So \cite[\S\S3, 5]{AN} is the right citation, and "no bound for I_τ in terms of q alone is subexponential" is
   correct. Here Δ = 1 and D = Λ^{q−2}(Λ + 1), so D/Δ grows exponentially, as stated. Dropping "without separation" is right,
   because every |x_j − x_0| ≥ 1 = Δ.

4. My R2 (line 120) and R3 ([Ch15], [Ha] and [Ir] in the bibliography) are verbatim. Auditor 1's R1 (Proposition 5.2(a),
   line 399): both bounds hold, and the second follows from the first because D ≤ 2r. Auditor 1's R2 (line 152): the hedged
   sentence matches Corollary 7.6 (for four points I_1 = P_2(α) > 2) and Proposition 7.8 (under (H), I_1 is unbounded while
   D = Δ = 1, so no bound C(D/Δ)^A can hold). Optional items: my O1 (line 363), O2 (line 626), O4 (line 476) and O5 (line 159) are
   verbatim. Auditor 1's O2 (line 652) and O6 (line 99) are correct; line 99 agrees with Theorem C, which allows any starting point
   a ∈ K with |a| < 1, including a = 0. My O6 was not applied; it was optional, and I do not object.

Build. Three pdflatex passes on a copy in /tmp all exit with code 0. The log has no LaTeX or package warnings (the only line
matching "warning" is the infwarerr package banner), no undefined references and no over/underfull boxes; the output has 15 pages.
The rebuilt PDF has the same size (466622 bytes) and the same pdftotext output as the committed `main.pdf`; the bytes differ only
in CreationDate, ModDate and the trailer /ID. Metadata of the committed PDF: Title unchanged, Author "Curated by Paata Ivanisvili",
Creator and Producer empty. The `\hypersetup` line (line 7) and the author line `\author{\NoCaseChange{Curated by Paata
Ivanisvili}}` (line 38) are unchanged. The acknowledgment heading and sentence (lines 646–647) are byte-identical to the pre-round
source and are followed by a blank line and `\begin{thebibliography}`.

`STATUS.md`. The Remark 7.9 row (line 82), item 11 of the 13-item list (lines 105–107) and the [Ha] entry under References
(line 123) use the numbering of arXiv v1: §2.2, (19)–(21), (28)–(29), Corollary 5(i), proof of (32), Theorem 2(ii), N ≥ 22.
Line 123 says that [Ha] is cited with its journal data (Acta Arith. 204 (2022), 41–82) and the numbering of arXiv v1, which
matches the bibliography entry (line 673). In item 11, "N < 21 checked there" quotes Hauke correctly; the remaining case N = 21 is
covered as in item 2.

VERDICT (re-review, round 1): PASS.
