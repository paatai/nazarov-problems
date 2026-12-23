# Revisions — paper/zygmund-union

Response to `AUDIT_paper_1.md` (R1, R2, optional suggestions O1–O6) and `AUDIT_paper_2.md` (R1, optional suggestions O1–O10).
Both audits returned PASS WITH MINOR REVISIONS and found no mathematical error. "Old l." refers to the audited `main.tex`; "new
l." refers to the revised one. Every change replaces text within an existing line, so old and new line numbers agree.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `d7cbbd2c0620040a1cebfb286aaf6c9e`, 630 | `e5bccf15bc70e7ee86bf7c10f446f8c7`, 15 pp. |
| revised | `5e65a45150ef6251c5442830b5aab737`, 630 | `db06364575676a77654b59f9cbed1f46`, 16 pp. |

- Three pdflatex passes give no warnings, no overfull or underfull boxes and no undefined references or citations (`main.log`).
- `pdftotext main.pdf - | grep -c '??'` gives 0.
- Auxiliary files were removed with `latexmk -c`.
- PDF metadata: the Title is unchanged, the Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and there is no
  XMP stream. The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is unchanged.
- The acknowledgment line is unchanged and is still the last line before the bibliography (old l. 597, new l. 597). A grep of
  `main.tex`, of `code/` and of the PDF text finds no other mention of companies, AI labs or agents.
- No statement of a theorem, proposition, lemma or corollary changed, except that the sign convention in the definition of ρ₁₂ in
  Corollary 5.3 now matches (1.5) (audit 2, O2); the hypothesis of Corollary 5.3 is invariant under r ↦ −r.
  - The changed proofs are those of Corollary 5.3 and Remark 5.5, where only the sign convention changed.
  - Remark 5.2(1) was corrected for J ≤ 2.
  - The other changes are in the abstract, in §1, in §9 (numerics, labelled as evidence only), in §10 and in the bibliography.
- The page count went from 15 to 16, because §9 is longer.

## Audit 1

**R1 (§9 numerics: old l. 566, 568–584, 586, 588, 590; `code/smallest_case.py`, `code/smallest_case.txt`).**
- (a) Code. `code/smallest_case.py` grew from 209 lines (md5 `b0bb17f3719a517a196b66b04b3e9c2d`) to 394 lines (md5
  `dbb99684e2915a30502d2a61fbcc194c`).
  - New starting sets in `adversarial` (new l. 145). For each set S, the exact periodized arcs {x : dx mod 1 ∈ [0, m)} are computed
    for all positive differences d of S (`periodized_arcs`, l. 97). For the ten best d, two runs are started:
    - the auditor's grid version, the mG cells j with the smallest (d(j+½)/G) mod 1, used with d = 1 (`periodized_mask`, l. 110);
    - the exact set, with the alternation kept within the sets {x : dx mod 1 ∈ F} (`descend`, l. 127).
  - Within the sets {x : dx mod 1 ∈ F}, `gram` (l. 73) uses the exact coefficients χ̂_E(r) = χ̂_F(r/d)·[d | r]. L²_S splits into
    residue classes mod d, as in Step 0 of the proof of Theorem 1.5. The eigenvector is taken in its heaviest class, and F is
    replaced by the sublevel set of |g|, where f(x) = e_ρ(x)g(dx).
  - The six existing starts are kept, and the calibration on {0, …, l−1} uses the same starts.
  - The local searches are unchanged, so they consume the same random numbers as before. Their 32 values (16 searches over
    displacements and 16 over single sets) agree with the audited run to all printed digits, and the configurations, hence the
    columns R(A_p∪B), #i(A_p), K_φ and R(S), are unchanged.
  - The final configuration of each local search is then evaluated again, from its final set and from the 20 periodized starts
    (`refine`, l. 236). `refine` uses no random numbers, so no entry can increase relative to the audited run.
  - An earlier variant, which used the periodized starts inside the local searches, was not kept. It gave larger searched values
    for several p, because each proposal was then evaluated from a set tied to a single d.
  - Each reported value is min(value found, v_l), where l is the length of the longest progression in the set. The script asserts
    that it is ≤ β(m). In 13 of the 80 cases v_l is smaller than the value found, by less than a factor 1 + 10⁻⁹ (the search had
    reached v_l), so no printed digit changes.
  - For every set the output also prints the longest progression (l; a, d), v_l, the best exact periodized arc, and d and the number
    of arcs of F for the set found. It also prints the Table 1 rows rounded from the doubles, the m = 1/2 ranges rounded outward,
    and the configurations (random and searched displacements, searched single sets).
  - The seeds are fixed (1 for the calibration, 2026 for the main loop). The script sets one BLAS thread and runs in about two
    minutes (111 s and 113 s here).
    `code/smallest_case.txt` (188 lines, 29 KB, md5 `d9a31e68e8fc7f915443b26b493dc154`) was regenerated and reproduced byte for byte
    by a second run.
- Independent check (evidence only; script run in /tmp and not saved). It uses closed-form arc coefficients, with no FFT and no
  grid, on all 80 sets reconstructed from the printed configurations.
  - It recomputes the best exact periodized arc over all positive differences. The values agree with the output to its five digits
    (relative deviation at most 3.3·10⁻⁵, which is rounding), with the same best d.
  - It also confirms the longest progression of every set and the progression facts quoted in the text.
- (b) Old l. 566, new l. 566 (description of the method):
  - the class E = {x : dx ∈ F} with its exact Fourier coefficients;
  - the alternation for d > 1 (residue classes, Step 0 of the proof of Theorem 1.5);
  - the periodized arcs for the ten best d, both as they stand and as unions of mG cells with d = 1;
  - how the local searches evaluate proposals and that their final configurations are evaluated from the periodized arcs;
  - "which lists the configurations found"; "a fixed random seed" becomes "fixed random seeds" (there are two).
- (c) Old l. 575–582, new l. 575–582: all value entries of Table 1 were replaced (m = 1/4; the configuration columns are unchanged).
  Old → new:

  | p | Sidon | A_p∪(A_p+1) | random | searched | single |
  |---|---|---|---|---|---|
  | 7 | 2.2e-2 → 2.0e-2 | 3.7e-3 → 6.8e-4 | 6.8e-3 → 2.3e-4 | 2.2e-6 → 2.2e-6 | 7.3e-5 → 7.3e-5 |
  | 11 | 2.2e-2 → 1.3e-2 | 3.0e-3 → 7.6e-4 | 7.3e-5 → 7.3e-5 | 2.6e-6 → 2.6e-6 | 5.2e-4 → 5.2e-4 |
  | 13 | 2.5e-2 → 1.3e-2 | 3.9e-3 → 4.4e-4 | 5.7e-3 → 2.3e-4 | 2.5e-3 → 1.0e-3 | 1.5e-3 → 1.5e-3 |
  | 17 | 2.6e-2 → 5.9e-3 | 4.4e-3 → 7.3e-5 | 7.3e-5 → 7.3e-5 | 3.0e-7 → 3.0e-7 | 4.6e-4 → 4.4e-4 |
  | 19 | 2.4e-2 → 5.9e-3 | 5.1e-3 → 7.3e-5 | 1.4e-2 → 1.5e-3 | 1.1e-3 → 2.3e-4 | 1.5e-3 → 1.5e-3 |
  | 23 | 2.7e-2 → 5.7e-3 | 5.3e-3 → 8.6e-4 | 5.6e-4 → 4.0e-4 | 5.4e-4 → 4.0e-4 | 5.5e-3 → 1.5e-3 |
  | 29 | 2.8e-2 → 5.9e-3 | 5.5e-3 → 4.4e-4 | 1.5e-3 → 4.8e-5 | 1.5e-3 → 7.3e-5 | 5.0e-3 → 1.5e-3 |
  | 31 | 2.8e-2 → 5.9e-3 | 5.7e-3 → 7.3e-5 | 1.4e-2 → 7.3e-5 | 4.0e-3 → 8.6e-4 | 4.7e-3 → 1.5e-3 |

  - Every entry decreased or stayed the same.
  - The new values agree with the auditor's evidence tables or are slightly smaller: 4.4e-4 against 4.5e-4 for A_p∪(A_p+1) at
    p = 13 and 29; 7.3e-5 against 7.4e-5, and 8.6e-4 against 8.8e-4, for searched at p = 29 and 31; 4.4e-4 against 4.6e-4 for
    single at p = 17.
  - Check against the bounds. Every entry is ≤ β(1/4) = 2.492·10⁻²; the largest is 2.0·10⁻².
    - All A_p∪(A_p+1) and all random sets contain a three-term progression, and all their entries are ≤ v₃ = 1.47·10⁻³.
    - The sets with a four-term progression (A_p∪(A_p+1) for p = 17, 19, 31; random for p = 11, 17, 29, 31; searched for
      p = 7, 11, 17, 29; single for p = 7) all have entries ≤ v₄ = 7.26·10⁻⁵.
    - At m = 1/2 all values are ≤ β(1/2) = 0.1817, those with a three-term progression ≤ v₃ = 0.0498, and those with a four-term
      progression ≤ v₄ = 0.0113.
- (d) Old l. 586, new l. 586:
  - The paragraph now opens with the bounds (B1) and (B2) and their one-line proofs: Lemma 2.1(a),(c), and for l = 2 the 2×2
    computation m − |χ̂_F(1)| = β(m) of Remark 6.2. It concludes that every value in Table 1 is at most β(1/4) = 2.49·10⁻².
  - v_l is defined as the smallest value found for {0, …, l−1}. The list is now 2.5, 1.5, 7.3, 3.3, 1.5, 6.5, 2.8 (the fourth
    value was 3.4; see audit 2, R1), and it is followed by the sentence that the values for l ≥ 3 are search values, that is,
    upper bounds (O6).
  - "agrees to three digits … this is a check of the method" becomes "For l = 2 an arc is an exact minimizer, and the value found
    agrees to five digits with β(1/4) … this checks the computation of the eigenvalues". The output prints v₂ = 2.4921e-02 and
    β(1/4) = 2.492092e-02.
  - New sentence: each entry is the smaller of the value found and v_l for the longest progression in the set, and this changes no
    digit.
  - New sentence with the auditor's progressions. Every A_p∪(A_p+1) contains a three-term progression (p = 7: 0, 16, 32), and for
    p = 17, 19, 31 a four-term one (36, 206, 376, 546; 81, 196, 311, 426; 128, 378, 628, 878). All were checked; A_p∪(A_p+1) has
    no four-term progression for the other p.
  - "The value 7.3·10⁻⁵, which occurs three times in the table, coincides to three digits with the value for four-term
    progressions" becomes "The value 7.3·10⁻⁵ occurs eight times in the table; each of these sets contains a four-term progression,
    and the value agrees with v₄ to five digits". All eight values are 7.2627e-05 = v₄. In each case the best periodized arc uses
    the difference of a four-term progression of the set.
- (e) Old l. 588, new l. 588:
  - "The values for A_p∪(A_p+1) increase slowly with p." is deleted.
  - "The searched displacements give the smallest values, down to 3.0·10⁻⁷" becomes: "The searched displacements give the smallest
    value in the row for p = 7, 11, 17, namely 2.2·10⁻⁶, 2.6·10⁻⁶ and 3.0·10⁻⁷, the three smallest values in the table; for the
    other primes the smallest value in the row is that of A_p∪(A_p+1) or of the random displacements (for p = 23 the searched
    displacements give the same value)."
  - The sentence on the three smallest cases now names the sets: E = {x : dx ∈ I} with an arc I and d = 10, 30, 40. The profile
    numbers are unchanged: 4, 5, 4 frequencies carry 99% of the mass, with values 7.26·10⁻⁵, 1.59·10⁻⁵, 7.26·10⁻⁵ on them.
  - "except for p = 7 their values are larger than those of the progressions with the same value of R" was rechecked and still
    holds. At p = 7, 2.22·10⁻⁶ < v₅ = 3.35·10⁻⁶; for the other p, R = 5, 6 or 7 and v_{R+1} ≤ 1.5·10⁻⁷ is below the searched value.
  - The m = 1/2 ranges, old → new (new endpoints rounded outward, marked "endpoints rounded outward"):

    | column | old | new | extremes |
    |---|---|---|---|
    | Sidon | [0.125, 0.141] | [0.124, 0.141] | 0.12483, 0.14066 |
    | A_p∪(A_p+1) | [0.028, 0.054] | [0.011, 0.049] | 0.011336, 0.048200 |
    | random | [0.041, 0.067] | [0.011, 0.048] | 0.011336, 0.047519 |
    | searched | [0.014, 0.044] | [0.011, 0.044] | 0.011336, 0.043998 |
    | single | [0.016, 0.068] | [0.015, 0.050] | 0.015707, 0.049842 |

    The progression values at m = 1/2 (1.8·10⁻¹, …, 1.6·10⁻⁵) are unchanged.
- (f) Old l. 590, new l. 590: added after "They do not point to a counterexample."
  - The sentence: "At m = 1/4, 32 of the 40 values in Table 1 are attained, to the five digits printed in the output, by sets
    {x : dx ∈ I} with d ∈ N and an arc I, and six more by sets {x : dx ∈ F} with F a union of two or three arcs; for such sets E and
    all Λ ∈ 𝒰_R, Theorem 1.5 gives a positive lower bound for min σ(T_E) on L²_Λ that depends only on m, R and the number of arcs
    of F."
  - The two exceptions are A_7∪(A_7+1), a union of 21 arcs, and the single set for p = 11, a union of 488 arcs.
  - The counts were taken from the output and confirmed by the independent check.
  - The sentence is restricted to m = 1/4, because at m = 1/2 many of the smallest values come from sets with d = 1 and many arcs.
- No conclusion depends on the old values.
  - The interpretive sentences now rest on the new data: l. 588 (comparison), l. 590 ("do not point to a counterexample") and
    l. 152 ("do not point to a counterexample … evidence only", unchanged).
  - §9 is still labelled as evidence only.
- (g) `STATUS.md`: the numerics bullet now mentions the periodized starts, the bounds and the refinement.

**R2 (old l. 594, new l. 594).** "The constants obtained in our proofs are explicit but far from those in (1.3); we have not tried
to optimize them." is replaced by the auditor's sentence: "The bounds in Theorems 1.2 and 1.5 and Corollary 1.4 are explicit up
to the absolute constants of [Na1], and the bound in Theorem 1.3 also involves the constants of [Na1, Theorem 3.6]; all of them
are far from those in (1.3), and we have not tried to optimize them."

**Optional suggestions.**
- O1 (l. 448, Remark 6.2): applied. "by Lemma~\ref{lem:bathtub}(a)" is added after |χ̂_E(r)| = |sin(πrm)|/(π|r|) ≤ sin(πm)/π.
- O2 (σ_ess equal to the two-point set; sharpness for every E): not applied. Both are new mathematical claims, and neither is
  needed.
- O3 (l. 128): applied. "In general the interval cannot be shortened" becomes "In general neither endpoint of the interval can be
  removed".
- O4 (l. 248): no change, as the auditor says.
- O5 (bibliography):
  - [BD] volume 57: not applied. zbMATH (https://api.zbmath.org, record fetched into /tmp) gives the source as "Collect. Math.
    2006, Spec. Iss., 1-36 (2006)", with "2006" in the volume field and no volume number. The entry ("Collect. Math. 2006,
    Vol. Extra, 1--36") already matches this.
  - [Ko] DOI: applied; see audit 2, O9.
- O6 (l. 586): applied; see R1(d).

## Audit 2

- **R1 (l. 586).** The regenerated value for {0, 1, 2, 3, 4} at m = 1/4 is 3.3478·10⁻⁶ (the output prints `3.3478e-06`), and the
  list now reads 3.3·10⁻⁶. Table 1 and the list are now rounded once, from the doubles (`sci` in the script, and the "rounded"
  lines of the output), so the double rounding cannot recur.
- **Optional suggestions.**
  - O1 (l. 588, m = 1/2 intervals): applied. The script rounds the endpoints outward (floor and ceiling at three decimals) and prints
    the extremes with five digits; the text says "endpoints rounded outward". The new intervals are in audit 1, R1(e).
  - O2 (old l. 381, 385, 405; new l. 381, 385, 405): applied. λ − λ′ is now used throughout.
    - Corollary 5.3: ρ₁₂(r) = #{(λ, λ′) ∈ Λ₁×Λ₂ : λ − λ′ = r}.
    - Proof of Corollary 5.3: H(λ′) = {r ∈ H : λ′ + r ∈ Λ₁} and φ(λ′) = λ′ + min H(λ′); the pairs counted are (λ′ + r, λ′),
      which are exactly those of (1.5) with difference r; the pair (λ′ + r₀, λ′ + r) ∈ Λ₁² has difference r₀ − r ≠ 0. The bound
      K_φ ≤ K + RT is unchanged.
    - Remark 5.5: r = λ − λ′, and the two cases swap. If r < 0, then λ′ ∈ (|r|, Y + |r|] determines the pair; if r > 0, then
      λ ∈ (r, Y] does. The bound on K_φ is unchanged.
  - O3 (l. 367, Remark 5.2(1)): applied, as follows.
    - For J ≤ 2, Λ ∈ 𝒰_R (split Λ along the two translates), but R(Λ) may be infinite, as for Γ ∪ (Γ+1) with Γ = {4^j}.
    - For J ≥ 3, Λ need not lie in any 𝒰_{R′}. The auditor's example Γ ∪ (Γ+1) ∪ (Γ+2) shows this with the pigeonhole argument:
      some N_{Λ_i}(1) or N_{Λ_i}(2) is infinite.
    - The old sentence was inaccurate for J = 2.
  - O4 (l. 65 and abstract l. 49): applied.
    - l. 65 now reads "Zygmund [Zy] proved that C(E,Λ) < ∞ for every such E when Λ is lacunary in the sense of Hadamard (see [Na1,
      lines 4280–4281]); the formulation for all Λ with R(Λ) < ∞, which we use, is the one in [Na1, §3.4]".
    - Source check: draft l. 4280–4281 read "It is worth recalling, however, that Zygmund himself proved his theorem for Fourier
      series with the Hadamard gaps".
    - The abstract now reads "By Zygmund's theorem, in the form given by Nazarov, if R(Λ) < ∞, then …".
  - O5 (l. 371): applied. After "with ε = 1" the text adds "(the theorem is stated for arbitrarily small ε > 0; since μ(E′) ≤ 1, the
    bound for any ε ∈ (0,1] implies the one with exponent 3)". Draft l. 3754–3756 read "for an arbitrarily small ε > 0".
  - O6 (l. 147): applied.
    - "estimating each fibre by a Turán-type lemma" becomes "estimating each fibre separately (here by a Turán-type lemma)".
    - A new sentence says that in [Na1, §3.5] the fibres are estimated by Nazarov's bound for spectra of finite measure from
      Chapter 2 of [Na1] (lines 4333–4338), whose proof uses the Turán lemma [Na1, Theorem 1.4].
    - Source check: draft l. 4333–4338 ("In Chapter 2 it was shown that …"); §2.2, l. 2037 ("Now a special case of the Turan lemma
      (Theorem 1.4) implies").
  - O7 (l. 142; cited as l. 141): applied, with "shrinking the arcs of E" instead of "shrinking one arc", because a single arc may be
    too short. The text adds "(if E ∈ 𝒜_k and μ(E) ≥ m, shrinking the arcs of E gives E′ ⊂ E in 𝒜_k with μ(E′) = m, so
    𝒞_{R,k}(m) ≤ F^arc_{R,k}(m) by Lemma 2.1(a))".
  - O8 (sharper constants in Corollary 1.4): not applied. They are not needed, and they would add new claims.
  - O9 (bibliography): applied.
    - [Ko], l. 611: now "O. E. Kovrijkine" and https://doi.org/10.7907/0p2k-ah86. The DataCite record lists "Kovrijkine, Oleg E.",
      "Some Estimates of Fourier Transforms", 2000, California Institute of Technology.
    - [Mi], l. 614: now "Math. USSR-Sb. 27 (1975), no. 4, 481–502". The Crossref record of 10.1070/SM1975v027n04ABEH002525 gives
      "On lacunary series", volume 27, issue 4, pages 481–502.
  - O10 (abstract l. 49): applied. "the largest modulus of a nonzero Fourier coefficient of χ_E" becomes "the largest modulus of a
    Fourier coefficient of χ_E with nonzero index".

## Files
- Changed: `main.tex`; `main.pdf` (recompiled); `code/smallest_case.py`; `code/smallest_case.txt` (regenerated).
- `STATUS.md`: the page count, the md5s, the Cor. 5.3 row (sign convention) and the §9 row of the results table, the numerics
  bullet, the [Ko] and [Mi] reference data, and the Status section; one line appended to the Audits log.
- New: `REVISIONS.md`.
- Unchanged: `code/checks.py` and `code/checks.txt`; a rerun reproduces `checks.txt` byte for byte.
- Kept in /tmp only: Nazarov's source file, the DataCite, Crossref and zbMATH records, and the independent check script.

## Version 2, revision 1 (2026-12-09 03:56 PT, coordinator)
Both paper audits (`AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`) required the same single fix:
- §11: "By Lemma~\ref{lem:padding} it is not a special case:" → "By Lemma~\ref{lem:padding} it is not a simplification:" (Question 9.1 is a special case of (S) for R = 2).
No other change. Clean build, 22 pp.

## 22 December 2026, 22:48 PT: outdated status sentences corrected; the paper stays FINAL

1. Section "What remains open", new last paragraph. New: "\emph{Note added in December 2026.} For sets $E$ with $\mu(E)>\frac12$ the answer is positive in both forms: if $R(\Lambda_1),R(\Lambda_2)\le R$, then $C(E,\Lambda_1\cup\Lambda_2)$ is bounded by a number that depends only on $R$ and $\mu(E)$ \cite[Theorem~1]{Iv}. For sets $E$ with $\mu(E)\le\frac12$ the question is still open."
2. Bibliography, new entry. New: "\bibitem[Iv]{Iv} Curated by Paata Ivanisvili, \emph{Zygmund's inequality for unions of spectra: large sets, and sums with few digits}, companion preprint, 2026."

No theorem, proof or number of a statement changed. The sentences of the paper that call the question open stay true. The new sentences were not read by the paper auditors.

md5: `main.tex` 9140fedf0397af773070545e33c0d11a (before: ca1a1b4552fe7c54c3c288b9cafb2659), `main.pdf` bb537fafcec97d90f1b5c5b81b3d4b02 (before: ae5313cf37d7d98d84b0513189e03e48), 22 pages. Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. The texts of the old and the new PDF were compared word by word.
