Curated by Paata Ivanisvili

# Revisions — paper/large-spaces

Response to `AUDIT_paper_1.md` (R1–R3, O1–O5) and `AUDIT_paper_2.md` (required change 1, optional suggestions 1–4). Both audits
returned PASS WITH MINOR REVISIONS. "Old l." refers to the audited `main.tex`; "new l." refers to the revised one.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `60c02603593dda7b045a162d1db03c42`, 526 | `29b029246b95e15fe99c684ec365ab43`, 13 pp. |
| revised | `67e6abac90b8fd202e293fe22c77e603`, 528 | `25ac8d82ae54a2fde278283d85cef768`, 13 pp. |

- Three pdflatex passes give no warnings, no overfull or underfull boxes and no undefined references or citations (`main.log`).
- `pdftotext main.pdf - | grep -c '??'` gives 0.
- Auxiliary files were removed with `latexmk -c`.
- PDF metadata: the Title is unchanged, the Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and there is no
  XMP stream. The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is unchanged.
- The acknowledgment line is unchanged and is still the last line before the bibliography (old l. 498, new l. 500). A grep of
  `main.tex` and of the PDF text finds no other mention of companies or software agents.
- No statement of a theorem, proposition, lemma, corollary or question changed. The only changed proof is that of
  Proposition 5.1(b); the other changes are in the abstract, in remarks, in the notation section and in the bibliography.
- The page count is unchanged.

## Audit 1

**R1 (Proposition 5.1(b), proof of the second statement).**
- Old l. 394, new l. 396. The clause "let J ⊂ I be finite, a ∈ S₊(J), and take u ∈ C·cl K with |u_j| ≥ a_j for j ∈ J" is replaced
  by a construction of u:
  - if J = I, u is given by the hypothesis that cl K is C-large;
  - otherwise fix e ∈ S₊(I∖J). For 0 < δ < 1 the vector (1−δ²)^{1/2}a + δe lies in S₊(I), so there is u^δ ∈ C·cl K with
    |u^δ_j| ≥ (1−δ²)^{1/2}a_j for j ∈ J;
  - as in (a), for a sequence δ_n → 0 a subsequence of (u^{δ_n}) converges weakly to some u ∈ C·cl K, and |u_j| ≥ a_j for j ∈ J
    because coordinates converge.
- The rest of the proof (t = C′/C and the approximation of tu by C′v with v ∈ K) is unchanged.
- This is the auditor's replacement text in the paper's notation. The padding (1−δ²)^{1/2}a + δe is the one used in Lemma 3.4 and
  Proposition 3.6. The limit is taken along a subsequence, as in part (a), which establishes the weak compactness of C·cl K.

**R2 (locator of the conjecture quotation; the same point as audit 2, required change 1).**
- Source check. Nazarov's `coe.tex` was fetched again into /tmp from the archived URL cited in [Na]. It has 989 lines and is
  byte-identical to `data/pdf/arch_coe.tex` (md5 `c3402904982be7cf9e50b36405998875`).
  - Line 86 reads "this dual problem exists. An interesting exception is the space". The quotation keeps the first sentence, and
    the omission begins with "An interesting exception".
  - The omission ends with line 96, "then to solve the coefficient problem itself."; line 97 is blank, and the quotation resumes at
    line 98 and ends at the end of line 100.
  - A word-by-word comparison of the prose agrees in all 163 words: the quotation against lines 70–100 without this passage. The
    two formulas were compared by eye; they differ only in notation (`||f||_X` in the source).
  - The phrase quoted in the summary of the omitted passage, "is only a very little bit easier then to solve the coefficient
    problem itself" (lines 95–96), lies inside it.
- Old l. 63 (cited as l. 64 in audit 2), new l. 63: "(Part~1, lines 70--100, omitting lines 86--96)" becomes
  "(Part~1, lines 70--100; the omission marked [\dots] runs from the middle of line 86 to the end of line 96)".
  - This one wording replaces both suggestions.
  - "Middle" is audit 2's word. Audit 1's "the end of line 86" refers to the same words, but it could be read as leaving all of
    line 86 in the quotation.
- Old l. 75, new l. 75: "The omitted lines say that" becomes "The omitted passage says that".
- `STATUS.md`: "lines 86–96 omitted and summarized" becomes "the passage from the middle of line 86 to the end of line 96 omitted
  and summarized".

**R3 (L(K) d(K) ≥ 1).**
- §1.2, old l. 116, new l. 116: "Always $L(K)\,d(K)\ge1$, by (3.1) below." becomes "Always $L(K)\,d(K)\ge1$ when $d(K)>0$, by (3.1)
  below."
- (3.1), old l. 232, new l. 232: "L(K)\,d(K)\ge1" becomes "L(K)\,d(K)\ge1\ \text{ when }d(K)>0".
  - The spacing between the four relations is reduced from `\qquad` to `\quad\ `, so that the equation number stays on the
    equation's line.
  - The proof below (3.1), which shows d(K) ≥ 1/L(K), is unchanged.
  - The inequality is used later only in the proof of Theorem 1.6(a) ("equality holds by (3.1)"), where d(K) > 0 is a standing
    assumption.

**Optional suggestions.**
- O1 (DOI of [Ve]): applied.
  - The Crossref record (https://api.crossref.org/works/10.1112/blms.70230) is W. Verreault, "Plank theorems and their
    applications: A survey", Bulletin of the London Mathematical Society, volume 58, issue 1, article number e70230. It was
    published online on 9 November 2025, with print date January 2026.
  - Volume and issue already agreed with the entry ("58 (2026), no. 1"), so only the DOI is added.
  - Old l. 521, new l. 523, now reads "Paper No.~e70230, doi:10.1112/blms.70230; arXiv:2203.05540". The DOI is linked to
    https://doi.org/10.1112/blms.70230.
- O2 (P_N versus P_J; p, q in Theorem 5.3): not applied.
  - P_N is defined where it is used (Theorem 1.7(c), Corollary 5.4) as the coordinate projection onto ℓ²({1,…,N}). That is P_J for
    J = {1,…,N} in the notation of §1.4, so the two notations agree where they overlap.
  - The integers 1 ≤ p ≤ q occur only in Theorem 5.3 and Corollary 5.4, where they are introduced as integers. The Lebesgue
    exponents occur in §1.1, Theorem 1.6(c) and §4.
  - The natural replacement letters are already in use. In the proof of Theorem 5.3, k is the step, r^k are the error vectors and
    s_K is the support-type function; elsewhere, m and n denote dimensions and blocks. A renaming would trade one clash for another.
- O3 (⟨·,·⟩): applied. §1.4, old l. 169, new l. 169, adds "We write ⟨u,v⟩ = Σ_j u_j v_j for the inner product of ℓ²(I) and of ℝ^k,
  and keep (f,g) for the inner product of L²." The bracket is first used in the proof of Lemma 3.1.
- O4 (Lemma 2.1, series from k = 0): applied, in the form of audit 2's optional suggestion 4, which states the facts without calling
  them an error.
  - Old l. 197, new l. 197 now reads "This is the argument of [Na, Part 1, lines 58–68], where the sequences a^{(k)} are chosen for
    k ≥ 1 and the series is written from k = 0; we start it at k = 1, so that ‖ã‖₂ ≤ 1."
  - The source has "for every k=1,2,…" at line 61 and Σ_{k=0}^∞ 2^{−k} a_j^{(k)} at line 65.
- O5 (§7: why φ*(c) < ∞ for c close to 1 is not obvious): applied. Old l. 495, new l. 497, adds one sentence after the proof that
  φ*(1) = 1:
  - "For c < 1 the same argument only gives closeness in ℓ²: if d(K) ≥ 1−δ, some v ∈ K has Σ_j a_j|v_j| ≥ 1−δ, hence
    ‖|v| − a‖₂² ≤ 2δ, but this gives no lower bound for |v_j| when a_j ≤ (2δ)^{1/2}, and adding to v elements of K that are large on
    such coordinates may decrease |v_j| on coordinates where the signs disagree."
  - The inequality is ‖|v| − a‖₂² = ‖v‖₂² + 1 − 2Σ_j a_j|v_j| ≤ 2δ, by ‖v‖₂ ≤ 1. The sentence describes a difficulty and makes no
    further claim.

## Audit 2

- **Required change 1 (quotation location, l. 64 and l. 75).** This is the same point as audit 1's R2; see there. The new wording
  is the suggested one, with "to the end of line 96" in place of "to line 96".
- **Optional suggestions.**
  - 1 (abstract): applied. Old l. 40, new l. 40: "the following question about symmetric convex bodies K in the Euclidean unit ball
    of ℝ^m" becomes "the following question about compact convex symmetric sets K in the Euclidean unit ball of ℝ^m". This is the
    class of Question 1.4. The informal "unconditional bodies" later in the abstract is unchanged.
  - 2 (DOI of [Ve]): applied; see audit 1, O1. Crossref gives issue 1, so "no. 1" is kept.
  - 3 (exact flat-vector value): applied, with a complete proof. New l. 373 is a new paragraph after the discussion of (4.3).
    - For a = m^{−1/2}(1,…,1), the last display of the proof of Theorem 1.6(b) gives r ≥ (√2 sin(π/2m))^{−1} before its final step
      (sin x ≤ x).
    - The bound is attained. For α = π/(2m) − π/2 we have θ_j − α = (2j−1)π/(2m) + π/2, so
      |cos(θ_j − α)| = sin((2j−1)π/(2m)) ≥ sin(π/(2m)) for j = 1,…,m. Hence x = r(cos α, sin α) with r = (√2 sin(π/2m))^{−1}
      satisfies |Ax| ≥ a.
    - So λ_a(K) = (√2 sin(π/2m))^{−1} and λ_a(K) d(K)² = √2/(m sin(π/2m)).
    - This decreases to 2√2/π, because m sin(π/2m) = (π/2)·(sin t)/t with t = π/(2m), and sin t/t decreases on (0, π/2].
    - The paragraph concludes that 2√2/π is the largest κ with λ_a(K) ≥ κ d(K)^{−2} for all m ≥ 2, and it says that L(K) was not
      determined. Theorem 1.6(b) and (4.3) are unchanged.
    - Numerical check (evidence only; script run in /tmp and not saved). Minimizing over a grid of 2·10⁶ values of α gives
      λ_a(K) = 1, 1.414214, 1.847759, 2.288246, 3.624510, 7.214114 for m = 2, 3, 4, 5, 8, 16. These equal the formula to six digits,
      and the resulting values of λ_a d² agree with audit 2's table.
  - 4 (Lemma 2.1 remark): applied; see audit 1, O4.

## Files
- Changed: `main.tex`; `main.pdf` (recompiled); `STATUS.md` (the locator, the [Ve] entry, the Theorem 1.6 row, the Status section,
  and one line appended to the Audits log). New: `REVISIONS.md`.
- Kept in /tmp only: the fetched `coe.tex` and the Crossref record.

## Credit correction (2026-12-20 20:27 PT, continuation run; no mathematical change, not re-audited)
Source: the literature re-check of 2026-12-20 (`catalog/recheck/F.md`, N141). Added to the novelty paragraph, after "Theorem 1.7(b) is folklore.":
Lust-Piquard [LP, last section, Example (c)] restates condition (D) as ℓ² ⊂ E₀(X); for a given X with (D) her question (ii) (is
N(g) = inf{‖f‖_X : |g| ≤ |f|} equivalent to a norm on finitely supported g) asks whether X is finitely large with a uniform bound, which a
positive answer to Question 1.4 would give for all such X; her Observation contains the unconditional case of Theorem 1.6 up to constants;
Theorem 1.5, its construction and Proposition 1.8 are not in [LP]. New reference [LP]. Acknowledgment "This work was done with ..." replaced by
"The proofs in this paper were generated using Grok Bot using Grok Build." Three pdflatex passes: no warnings, no over/underfull boxes, no '??';
13 pp.; metadata unchanged. main.tex md5 d51fde1a2981cac50511f04126dbdc5f (531 lines), main.pdf md5 ca04f0f18074ad8188f29d0ecc47c6a4.

## Version 1.1 (04:18 PT, 22 December 2026): U(𝕋) is large; further positive cases; the paper stays FINAL

Reason: sheets N139, N141, N142 and the final paper `paper/coefficient-problem-u` (22 December 2026).

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`
2. Layout only: room for the version line on the first page.
   - Old: `\maketitle`
   - New: `\enlargethispage{6pt}
\maketitle`
3. Section 1.1, last sentence.
   - Old: `is large under the same assumptions was left open in \cite[Part~5]{Na}.`
   - New: `is large under the same assumptions was left open in \cite[Part~5]{Na}. (Added in version~1.1: it is large \cite[Theorem~1]{CP}.)`
4. Section 7 (concluding remarks), dated note at the end.
   - Old: `we do not know whether uniform largeness of the initial sections $\cK\cap\ell^2(\{1,\dots,q\})$ suffices.`
   - New: `we do not know whether uniform largeness of the initial sections $\cK\cap\ell^2(\{1,\dots,q\})$ suffices.

\emph{Note added in version~1.1 (December 2026).} The companion paper \cite{CP} contains further positive cases. Questions~\ref{q:duality} and~\ref{q:finite} have positive answers for $X=U(\T)$ and all Bessel systems \cite[Corollary~4]{CP}. For any $X$ they have positive answers for those Bessel systems for which the closed linear span of the functionals $f\mapsto(f,\psi_j)$ in $X^*$ is isomorphic to a subspace of some $L^1(\nu)$, or to a space that is convex of order~$2$ in the sense of \cite[Section~1.4]{CP}, where complex scalars are treated as well \cite[Corollary~6]{CP}. In general all three questions are still open.`
5. Bibliography, new entry.
   - Old: `\bibitem[dLKK]{dLKK}`
   - New: `\bibitem[CP]{CP}
Curated by Paata Ivanisvili, \emph{Large spaces and the coefficient problem for uniformly convergent Fourier series}, preprint, 2026.

\bibitem[dLKK]{dLKK}`
6. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 5341fdf615ea214489b2efb49e10a5d2, `main.pdf` c5cfd98a481fad661d50a210f4224116. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Dated note, 30 December 2026, 01:20 PT

Added after the last paragraph of Section 7, together with the entries [DC] and [MM] of the bibliography:

```latex
\emph{Note added on 30 December 2026.} The equivalence in Theorem~\ref{thm:reduction}(a) holds without Question~\ref{q:finite}: by \cite[Theorem~2]{RED}, Question~\ref{q:duality} has a positive answer if and only if Question~\ref{q:fd} has one, and a positive answer to Question~\ref{q:fd} also gives a positive answer to Question~\ref{q:finite}. In general $L(K)\le C\,d(K)^{-6}\ln(em)$ with an absolute constant $C$ for all $m$ and all compact convex symmetric sets $K\subset B_2^m$ with $d(K)>0$ \cite[Corollary~4]{MART}; the same paper answers Question~\ref{q:duality} positively for further classes of spaces. The three questions are still open.
```

**The new sentences were not read by the paper auditors.** No theorem, proof or number of a statement changed.

## Dated note (06:16 PT, 30 December 2026): a note after the proof of Theorem 5.3

1. `main.tex`, line 451 of the old text (after the proof of Theorem 5.3; inserted)
   - Old:
```
We do not know whether it suffices to assume that the sections of $\cK$ by the initial intervals $\{1,\dots,q\}$ are uniformly large.
```
   - New:
```
We do not know whether it suffices to assume that the sections of $\cK$ by the initial intervals $\{1,\dots,q\}$ are uniformly large. (Note added on 30~December 2026: it suffices, even for infinitely many $q$ only \cite[Theorem~4(a)]{FS}.)
```
2. `main.tex`, line 528 of the old text (bibliography; inserted)
   - Old:
```
\bibitem[Ki]{Ki}
```
   - New:
```
\bibitem[FS]{FS}
Curated by Paata Ivanisvili, \emph{Finite subsystems and large Banach spaces in the coefficient problem}, manuscript, 2026.

\bibitem[Ki]{Ki}
```

No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 47defef19d37bfaf86998216fc32fc56 (before: 0a53a1ed89705ba7784e039bd3d14de2), `main.pdf` 13 pages.
