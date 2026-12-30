## Note of 2026-12-29, 15:33 PT: a later preprint, a dead link

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 16 (N123).

1. Section 1.1, known results (line 80 of the text before)
   Old:
```tex
is an ellipse \cite[Theorem~5.2]{FRSY}. The two theorems of \cite{ANRSY} are:
```
   New:
```tex
is an ellipse \cite[Theorem~5.2]{FRSY}. (Note added on 29~December 2026: by a later preprint of Zh.~Wang \cite[Theorem~1]{Wan}, not refereed and not checked by us, it suffices that $K_\delta$ is homothetic to $K$ for infinitely many $\delta$.) The two theorems of \cite{ANRSY} are:
```

2. reference: the public repository is no longer accessible (line 1906 of the text before)
   Old:
```tex
PLANAR-ALL.md}{commit af7a17066}.
```
   New:
```tex
PLANAR-ALL.md}{commit af7a17066} (no longer public on 29~December 2026).
```

3. new reference (line 1908 of the text before)
   Inserted before
```tex
\bibitem[WY]{WY11}
```
   the text
```tex
\bibitem[Wa]{Wan}
Zh. Wang, \emph{Accumulation of homothetic floating-body levels}, unrefereed preprint, 29~December 2026, DOI \mbox{10.5281/zenodo.25742452}.
```

md5 before: `main.tex` a281cfd8face4747680d06d5810d7238; after: `main.tex` 3ca642c5b1f3061fc5bb48b496a38014, `main.pdf` f7f064b1365916dad1aded267b3fac59, 46 pages. Every old string occurred exactly once.

## Note of 22 December 2026, 16:50 PT: credit to A. Vázquez (abstract, introduction, one reference)

Reason: message of the coordinator of 22 December 2026; `catalog/recheck/sweep5_C.md`, Section 2. Every old text occurred exactly once.

1. Old: "These questions have been answered since: every origin-symmetric solution with $D\in(0,\frac12)$ is an ellipse; see \cite{Iv2}."
   New: "These questions have been answered since: every origin-symmetric solution with $D\in(0,\frac12)$ is an ellipse. This was first proved by V\'azquez (unrefereed text of 14~December 2026, \cite{Vaz}); a later independent proof is in \cite{Iv2}."
2. Old: "without these restrictions (Q) was open when this paper was written. It has been answered since: such a body is an ellipse; see \cite[Theorem~1.1]{Iv2}."
   New: "without these restrictions (Q) was open when this paper was written. It has been answered since: such a body is an ellipse. The first proof is due to V\'azquez \cite{Vaz} (unrefereed text of 14~December 2026); a later independent proof is in \cite[Theorem~1.1]{Iv2}."
3. Old: "they are excluded by \cite[Theorem~1.1]{Iv2}."
   New: "they are excluded by the theorem of \cite{Vaz} (see also \cite[Theorem~1.1]{Iv2})."
4. Old: "(Problem~\ref{prob:m2}); by \cite[Theorem~1.1]{Iv2} it does."
   New: "(Problem~\ref{prob:m2}); by \cite{Vaz} and \cite[Theorem~1.1]{Iv2} it does."
5. Old: "without closeness to an ellipse. It has been answered since: such a body is an ellipse; see \cite[Theorem~1.1]{Iv2}. Theorems~\ref{thm:local}"
   New: "without closeness to an ellipse. It has been answered since: such a body is an ellipse; see \cite{Vaz} and \cite[Theorem~1.1]{Iv2}. Theorems~\ref{thm:local}"
6. Old: "\bibitem[WY]{WY11} / "
   New: "\bibitem[Va]{Vaz} / A. V\'azquez Velasco, \emph{Every centrally symmetric planar body homothetic to one of its floating bodies is an ellipse}, unrefereed research draft, 14~December 2026, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/af7a17066e2aec48f0e4e1a80a6aaf4683909334/research/floating-homothety-higher/PLANAR-ALL.md}{commit af7a17066}. /  / \bibitem[WY]{WY11} / "
7. Old: "This has been answered since: such a body is an ellipse; see \cite[Theorem~1.1]{Iv2}."
   New: "This has been answered since: such a body is an ellipse; see \cite{Vaz} and \cite[Theorem~1.1]{Iv2}."
8. Old: "because every origin-symmetric solution is an ellipse; see \cite[Theorem~1.1]{Iv2}."
   New: "because every origin-symmetric solution is an ellipse; see \cite{Vaz} and \cite[Theorem~1.1]{Iv2}."
9. Old: "so non-smooth limits do not occur; see \cite[Theorem~1.1]{Iv2}."
   New: "so non-smooth limits do not occur; see \cite{Vaz} and \cite[Theorem~1.1]{Iv2}."

No theorem, proof or number changed.

md5: `main.tex` a281cfd8face4747680d06d5810d7238, `main.pdf` 87f562786e97b564af4880baad47fe00.

# Revision 1

This revision responds to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`.
- Paper audit 1 returned PASS WITH FIXES, with required fixes A–E and optional suggestions O1–O2.
- Paper audit 2 returned PASS WITH FIXES, with required fixes 1–3 and one optional suggestion.
- Both audits covered `main.tex` md5 4e5ed65a249a6401f3552b3717a6ce6a and `main.pdf` md5 487fa72627ae46d7a65dc917c5d7dd69.
- Neither audit found a mathematical error.

Every required fix was applied with the auditor's exact replacement text. Two passages had a fix from each audit, and in both
cases the two texts were identical, so one text was used (changes 2 and 6). No other statement, proof or constant changed.

**Line numbers.** Each fix stays within one source line, so the line numbers are the same in the audited and revised `main.tex`
(607 lines in both). A word diff against the audited version shows changes on lines 90, 536, 545 and 547 only.

**Build.**
- Four pdflatex passes were run on a copy of `main.tex` in /tmp, with `SOURCE_DATE_EPOCH=1796751699` (2026-12-08 17:41:39 UTC)
  and `FORCE_SOURCE_DATE=1`, using pdfTeX 1.40.25 (TeX Live 2023).
- The final log has no warnings, no undefined references or citations, and no over- or underfull boxes.
- Two independent builds give the same PDF.
- The paper has 13 pages.
- New md5 values: `main.tex` fc13e059a9ea1c62dd4c1ab99892e919, `main.pdf` 0e79ef47eaa0e0cfceb559ba99c8df5d.
- No auxiliary files were written to this directory.

No git write command was run. Only `main.tex`, `main.pdf`, `STATUS.md` and this file were written.

## Required changes

### 1. §1.2, line 90: what [ANRSY, Theorem 1.1] leaves open (audit 2, Fix 2)
- Old text: "[ANRSY, Theorem 1.1] does not exclude this, because its neighbourhood of the disc is not uniform as D → ½
  (Remark 6.1)."
- New text (audit 2's exact text): "[ANRSY, Theorem 1.1] does not exclude this: it concerns densities in a fixed compact
  subinterval of (0, ½), and its proof does not give a neighbourhood of the disc that is uniform as D → ½ (Remark 6.1)."
- Audit 1's optional O1 targets the same sentence and has the same content: compact subintervals, and the proof does not give
  a uniform neighbourhood. Audit 2's text was used because that fix is required. O1 is therefore covered and was not applied
  separately.

### 2. §6.4, line 536: name of the output file (audit 1, Fix A, and audit 2, Fix 1)
- Old text: "output in `code/test_radon.out`". New text: "output in `code/test_radon_output.txt`".
- The two audits give the same replacement text; audit 2 cites line 535, the heading line just before it. The file was
  renamed by the coordinator and its content is unchanged (md5 261cb2823850c5972aba6899c0dee9c5).

### 3. §6.4, line 536: regularity of the numerical body (audit 1, Fix B)
- Old text: "builds the Radon body of Example 4.5 from the quarter arc with support function h_1(s) = …, s ∈ [0, π/2]. Here
  h_1 − 1 vanishes to fourth order at 0 and π/2 instead of near them, and min 𝗋_1 ≈ 0.0817."
- New text (audit 1's exact text):
  - The script "builds, by the construction of Example 4.5, a Radon body K with constant 1 from the quarter arc with support
    function h_1(s) = …".
  - The sentence on fourth-order vanishing and min 𝗋_1 is kept.
  - Then: "The proof in Example 4.5 applies except at the junctions 0 and π/2 (mod π). There the two expressions for h_K are
    1 + 1.36t⁴ + O(t⁶) and 1 − 0.24t⁴ + O(t⁶) near 0, and 1 + 0.24t⁴ + O(t⁶) and 1 − 1.36t⁴ + O(t⁶) near π/2, with t the
    distance to the junction; the two expressions for 1/ρ are the same functions shifted by π/2. So h_K is of class C³ but not
    C⁴, which suffices for Lemmas 3.3 and 4.2. That K is not an ellipse is seen from the values of k below."
- The writer checked the four expansions with sympy, including the inverse series of φ_1 needed for 1/ρ_1. All four
  agree, and each remainder is O(t⁶) because the expressions are even in t.
- Audit 2's optional text for the same sentence ("so the completed body has a support function of class C³ (not C⁴), which
  suffices for Lemma 4.2") is covered by this fix and was not applied separately.

### 4. §6.5, line 545: proof of the implication after Problem 6.3 (audit 1, Fix E)
- After "… every K ∈ 𝒞 with K^D = λK and D ∈ (½ − ε, ½) is an ellipse." the auditor's exact paragraph was inserted:
  - "Indeed, let m, γ and ε_0 be as in a positive answer. Apply Corollary 1.4 with η < min{r/2, γ/C}, where C = C(m, r, R) is
    the constant below, and let ε be the smaller of ε_0 and the value given by the corollary."
  - "Write the ellipse given by the corollary as E = TB with T symmetric positive definite. Since h_E(θ) = |Te(θ)| and
    r ≤ h_K ≤ R, the eigenvalues of T lie in [r/2, 2R]."
  - "Moreover, h_{T⁻¹K}(θ) − 1 = |T⁻¹e(θ)|(h_K − h_E)(θ_T), where θ_T is the polar angle of T⁻¹e(θ)."
  - "Hence ‖h_{T⁻¹K} − 1‖_{C^m} ≤ C‖h_K − h_E‖_{C^m} < γ, with C depending only on m, r and R, and K is an ellipse."
- The writer checked the argument:
  - ‖h_K − h_E‖ < η < r/2 bounds the eigenvalues;
  - h_{T⁻¹K}(u) = h_K(T⁻¹u) because T is symmetric, and h_{T⁻¹E} = 1, which give the identity by 1-homogeneity;
  - the chain and Leibniz rules give C(m, r, R);
  - Problem 6.3 is then applied with A = T⁻¹.
- The sentence "would show …" is unchanged. It is now followed by its proof.

### 5. §6.5, line 547: the existence of non-C² limits of solutions is not known (audit 1, Fix C)
- Old text: "but these need not have C² support functions. Examples are the affine images of the regular (4n+2)-gons, …"
- New text (audit 1's exact text): "but our arguments do not show that these limits have C² support functions, and many Radon
  bodies do not have them. Examples of the latter are the affine images of the regular (4n+2)-gons, …"
- The rest of the paragraph is unchanged, including the list of open cases and the summary sentence on the hexagon.

### 6. §6.5, line 547: "with m = 2" (audit 1, Fix D, and audit 2, Fix 3)
- Old text: "the last possibility would be excluded by a positive answer to Problem 6.3." New text: "the last possibility would
  be excluded by a positive answer to Problem 6.3 with m = 2."
- The two audits give the same replacement text, so it was applied once.

## Optional suggestions not adopted
- **Audit 1, O2.** This suggests citations for John's theorem, Blaschke's selection theorem, the Arzelà–Ascoli theorem and
  Danskin's theorem. It was not adopted, because this revision changes only what the required fixes specify. These results
  remain uncited, as recorded in STATUS.md (flagged item 16), and audit 2 found this acceptable.

## STATUS.md
- STATUS.md was updated with the new md5 values, the build, the record of both audits, and the revision-1 status line.
- The inconsistencies that audit 2 noted after the file rename were corrected. The code section now names
  `code/test_radon_output.txt` throughout, and the out-of-date `.gitignore` note was removed; the file is now tracked.

# Version 2, revision 1

This revision responds to the two paper audits of version 2.
- `AUDIT_paper_1_v2.md` (md5 81835d931494ed31d6e0c5b4441f7ca8): PASS WITH FIXES, with one required fix (Fix 1) and optional
  suggestions 1–6.
- `AUDIT_paper_2_v2.md` (md5 2c8da507e469970a7d43522da9294a96): PASS WITH FIXES, with one required fix (R1, exact texts in its
  Section H) and optional suggestions O1–O6.
- Both audits covered version 2 (commit c2d59a59): `main.tex` md5 75b718102ca59a6f1a7abc1e4306610e and `main.pdf` md5
  2fee416f9074125b1614ec20154bceac, 22 pp.
- Both audits found Theorem 1.5 and Corollaries 1.6–1.7 correct as stated. The required fix is the same in both: §6.5 said
  that the interpolation of Lemma 5.7 needs M > 8 and listed m = 8 as open, but the proof also closes for M = 8.

The required fix was applied with audit 2's exact texts. Audit 1's texts are the same for l. 920 and l. 930; for l. 914 audit
1's text has the same content in other words (see 1(a)). The theorems keep the C⁹ norm. That the proof gives C⁸ is stated by
the last sentence of audit 2's text for l. 914; no other remark was added. Four optional suggestions that are pure corrections
or clarifications were adopted (changes 2–5), and the M = 8 arithmetic was added to `code/constants_local.py` (change 6). The
other suggestions are listed at the end, each with the reason.

**Line numbers.** Each change stays within one source line, so the line numbers are the same in the audited and the revised
`main.tex` (990 lines in both); "l. n → l. n" means old line → new line. A diff against the audited version shows changes on
lines 50, 153, 747, 857, 914, 920 and 930 only.

**Build.**
- Before any edit, a rebuild of the audited `main.tex` with the recorded `SOURCE_DATE_EPOCH=1796772190` reproduced the
  committed `main.pdf` byte for byte (md5 2fee416f…).
- Four pdflatex passes were run on a copy of the revised `main.tex` in a fresh /tmp directory, at `nice -n 10` under
  `timeout 600`, with `SOURCE_DATE_EPOCH=1796774703` (2026-12-09 00:05:03 UTC) and `FORCE_SOURCE_DATE=1`, using pdfTeX
  1.40.25 (TeX Live 2023). All four passes exit 0.
- The final log has no warnings, no undefined references or citations, no over- or underfull boxes and no rerun request.
- A second build in another fresh directory gives the same md5. The `\newlabel` entries of the `.aux` file, with their numbers
  and pages, are identical to those of the audited version.
- The paper has 22 pages. `pdfinfo` gives the unchanged title, the author "Curated by Paata Ivanisvili", and empty Subject,
  Keywords, Creator and Producer.
- New md5 values: `main.tex` 1b12e5b8b302a2c87c28ec92af044cb5, `main.pdf` b735ff4080ed49bac4fbb146d51a9540.
- Only `main.pdf` was copied back; no auxiliary files were written to this directory.
- A case-insensitive search of `main.tex`, the PDF text and the two changed files in `code/` for names of companies, labs,
  products or software agents and for e-mail addresses finds only the mandated acknowledgment line (l. 933).

**Code.** `code/constants_local.py` and `code/test_radon.py` were rerun at `nice -n 10`. The new output of
`constants_local.py` differs from the old one only by the six lines added in change 6, and it ends "all checks passed".
`test_radon.py`, run from a copy in /tmp, reproduces `code/test_radon_output.txt` (md5 261cb2823850c5972aba6899c0dee9c5) byte
for byte.

No git write command was run; only the read-only `status`, `log` and `diff` were used. Only `main.tex`, `main.pdf`,
`code/constants_local.py`, `code/constants_local_output.txt`, the part "Version 2" of `STATUS.md` and this section were
written. The part "Revision 1" above is unchanged.

## Required fix

### 1. §6.5: the interpolation also closes for M = 8 (audit 1, Fix 1, and audit 2, R1)

(a) §6.5, l. 914 → l. 914 (audit 2, R1(a), exact text).
- Old text:
```
The value $m=9$ comes from the proof. The second derivative $\partial_s^2\cE_\lambda$ involves $\rc_f'=f'+f'''$ (Lemma~\ref{lem:chordseg}(d)), so Steps~A and~B of Section~\ref{ss:proofB} bound the Fourier coefficients by $\nrm f_{C^3}^2$, and the interpolation of Lemma~\ref{lem:interp} closes only if $2(1-\frac4M)>1$, that is, $M>8$.
```
- New text:
```
The value $m=9$ comes from the proof. The second derivative $\partial_s^2\cE_\lambda$ involves $\rc_f'=f'+f'''$ (Lemma~\ref{lem:chordseg}(d)), so Steps~A and~B of Section~\ref{ss:proofB} bound the Fourier coefficients by $\nrm f_{C^3}^2$, and the interpolation of Lemma~\ref{lem:interp} closes exactly when $2(1-\frac4M)\ge1$, that is, $M\ge8$. For $M=8$, Lemma~\ref{lem:interp} gives $\nrm f_{C^3}\le18\,a^{1/2}\Gamma^{1/2}$, so Step~C gives $a\le324\,C_F\,\Gamma\,a$, which forces $a=0$ because $324\cdot1416\cdot2\cdot10^{-6}<0.92$. Hence Theorem~\ref{thm:local} and Corollaries~\ref{cor:rigid} and~\ref{cor:uniform} remain true with $C^8$ in place of $C^9$ (with $C_8$ in place of $C_9$, and with $m=8$ in Corollary~\ref{cor:rigid}).
```
- Audit 1's Fix 1(a) has the same content in other words. It begins "The value of $m$ comes from the proof.", has "closes only
  if" instead of "closes exactly when", continues "For $M=8$ it does close:", writes "$a\le18^2C_F\Gamma a$, and
  $18^2\cdot1416\cdot2\cdot10^{-6}<0.92$ forces $a=0$", and ends "Hence the same proof gives Theorem~\ref{thm:local} and
  Corollaries~\ref{cor:rigid}--\ref{cor:uniform} with $C^8$ (and $C^{8,\alpha}$) in place of $C^9$; we have stated them with
  $C^9$." Audit 2's text was used, as the coordinator instructed. In both texts the theorems stay stated with C⁹.

(b) §6.5, l. 920 → l. 920 (audit 2, R1(b), and audit 1, Fix 1(b); the same text).
- Old text: `Any $m<9$ would be of interest.`
- New text: `Any $m<8$ would be of interest.`

(c) §6.5, l. 930 → l. 930 (audit 2, R1(c), and audit 1, Fix 1(c); the same text).
- Old text: `local rigidity near ellipses in $C^m$ with $m<9$ (in particular $m=2$)`
- New text: `local rigidity near ellipses in $C^m$ with $m<8$ (in particular $m=2$)`

(d) `STATUS.md`, l. 538 → l. 548 (audit 2, R1(d), exact text; also the first half of audit 1's optional item 5).
- Old text: `- why the proof needs m = 9 (M > 8 in Lemma 5.7).`
- New text: `- why the proof needs M ≥ 8 in Lemma 5.7 (so C⁸ also suffices; corrected after paper audit 2 v2).`
- The line moved because lines were added above it in the part "Version 2". As audit 2 asks, R1 is also recorded among the
  version-2 changes in `STATUS.md`.

The writer checked the fix. Lemma 5.7 is stated for M ≥ 5. For M = 8 its constant is 8(2 + 1/4) = 18 and both exponents are
1/2. Under the hypothesis Γ = ‖f‖_{C⁸} ≤ 2·10⁻⁶ we have ‖f‖_{C⁴} ≤ 1/10, so Steps A and B apply unchanged. Step C then gives
a ≤ C_F a₃² ≤ 18²C_FΓa = 324C_FΓa, and 324·1416·2·10⁻⁶ = 0.917568 < 0.92, so a = 0; the threshold is 1/(324C_F) =
2.1809·10⁻⁶. Lemma 5.6 holds for every M ≥ 4, so C₈ exists, and Corollary 1.4 holds for every m ≥ 2, so the proofs of
Corollaries 1.6 and 1.7 go through with C⁸. For M ≤ 7 the exponent 2(1 − 4/M) is below 1, and Step C gives only an upper
bound on a. So "closes exactly when M ≥ 8" is accurate.

## Optional suggestions adopted

### 2. Abstract, l. 50 → l. 50: which result gives which consequence (audit 1, item 2, and audit 2, O4; the same text)
- Old text: `Together with the theorem of Alfonseca et al.\ this gives, for every $D_0\in(0,\frac12)$, one $C^9$-neighbourhood of the ellipses that works for all $D\in[D_0,\frac12)$, and rigidity for $D$ near $\frac12$ in every $C^{9,\alpha}$-bounded class.`
- New text: `Together with the theorem of Alfonseca et al.\ this gives, for every $D_0\in(0,\frac12)$, one $C^9$-neighbourhood of the ellipses that works for all $D\in[D_0,\frac12)$; together with the first result it gives rigidity for $D$ near $\frac12$ in every $C^{9,\alpha}$-bounded class.`
- The second consequence is Corollary 1.6, whose proof uses Corollary 1.4 and not [ANRSY]; §1.3 already says so. The rest of
  the abstract is unchanged.

### 3. §1.4, l. 153 → l. 153: the bound on the modes k ≡ 2 (mod 4) needs |k| ≥ 6 (audit 1, item 4)
- Old text: `with $\lambda^{-2}m_k\ge16/\pi^2$`
- New text: `with $\lambda^{-2}m_k\ge16/\pi^2$ for $|k|\ge6$`
- The modes ±2 have m_{±2} = 0 and are removed by the normalisation in the next sentence; Lemma 5.4(b) gives the bound for
  |k| ≥ 6.

### 4. Remark after Lemma 5.5, l. 747 → l. 747: where the solution property enters (audit 2, O3)
- Old text: `Being a solution enters only through part (b), and part (b) enters only through part (c).`
- New text: `Being a solution enters Lemma~\ref{lem:sign} only through part (b), and part (b) is used only in the proof of part (c).`
- The old sentence did not say that it is about Lemma 5.5. In the proof of Theorem 1.5 the equation Φ_λ(K) ≡ c is also used
  directly, in Step A.

### 5. Proof of Corollary 1.7, l. 857 → l. 857: a non-degenerate interval (audit 1, item 3)
- Old text: `Otherwise let $I=[D_0,\frac{23}{50}]$,`
- New text: `Otherwise let $I=[\min\{D_0,\frac25\},\frac{23}{50}]$,`
- Audit 1 found the old text correct, because a one-point interval (D₀ = 23/50) is a compact interval. The new interval is
  never a single point, so the question does not arise. The rest of the proof is unchanged: I ⊂ (0, ½) is compact, and
  D ∈ [D₀, 23/50] ⊂ I.

### 6. `code/constants_local.py`: the arithmetic of the case M = 8 (coordinator's suggestion, supporting change 1)
Nothing was removed or changed in the script; only these lines were added.
- l. 5 → l. 5–6 (docstring). Old text: `Every inequality that the paper states as a numerical fact is checked at the end.` New
  text:
```
Every inequality that the paper states as a numerical fact is checked at the end, including the case M = 8
of Lemma 5.7 and Step C stated in Section 6.5 (version 2, revision 1).
```
- New l. 86–87, after old l. 84 (`threshold = …`):
```
Cint8 = 8 * (2 + Fr(1, 8 - 4))
threshold8 = 1 / (float(Cint8) ** 2 * CF)
```
- New l. 96–97, after old l. 92 (the row `thresh`):
```
show("C_int8", Cint8, "8(2 + 1/(M-4)), M = 8 (Section 6.5)")
show("thresh8", threshold8, "1/(C_int8^2 C_F): the C^8 version holds below this")
```
- New l. 114–116, after old l. 108 (the check "threshold > 2e-6"):
```
    ("Section 6.5, M = 8: 8(2 + 1/4) = 18 and 18^2 = 324", Cint8 == 18 and Cint8 ** 2 == 324),
    ("Section 6.5, M = 8: 324 * 1416 * 2e-6 < 0.92 < 1 (exact)", Fr(324 * 1416 * 2, 10 ** 6) < Fr(92, 100) < 1),
    ("Section 6.5, M = 8: threshold 1/(324 C_F) > 2e-6", threshold8 > 2e-6),
```
- New l. 135, after old l. 126 (the printed value of 309.76·C_F·2·10⁻⁶):
```
print(f"  324 * C_F * 2e-6    = {324 * CF * 2e-6:.10f}")
```
- In the output, six lines were added (new l. 33–34, 47–49 and 60): C_int8 = 18, thresh8 = 0.0000021809, the three checks
  (all "OK") and 324·C_F·2·10⁻⁶ = 0.9170331053. The other lines are unchanged.
- New md5 values: `constants_local.py` 4cc6249f91f81a5122016db47ca1a937 (138 lines), `constants_local_output.txt`
  af1135098e98a8ee0fb8fd0ec9756f2e (63 lines).

## Optional suggestions not adopted
- **Audit 1, item 1, and audit 2, O2** (state the results with C⁸): this changes the stated results, which the coordinator asked
  to keep; §6.5 now says that the proof gives C⁸.
- **Audit 2, O1** ("in C² but not in C⁹" → "… C⁸" in §1.6 and §6.5): this changes the scope statements, which both audits find
  true as written.
- **Audit 2, O5** (rename one of the two uses of M): cosmetic, and it would touch the version-1 Corollary 1.4 or many lines.
- **Audit 1, item 5, second half** (`targets/flotation-homothety/AUDIT.md` l. 47, "m < 9" → "m < 8"): outside the files of this
  revision; left to the coordinator.
- **Audit 1, item 6** (re-check the survey when it appears; its series volume is 33): not possible before its release (due
  April 2027); recorded in `STATUS.md`.
- **Audit 2, O6** (Remark 6.5): the audit asks for no change.

## STATUS.md
- The part "Version 2" now has the status line "Version 2, revision 1 — awaiting confirmation by both paper auditors", the
  new md5 values and page count, the revision-1 build, the M = 8 checks in the code section, a revision-1 entry under "what
  changed and where", and a new section "Version 2: paper audits and revision 1". Line 538 (now 548) was changed as in 1(d).
- The version-1 record above the heading "# Version 2" is unchanged (its 415 lines still have md5
  b2fec6052578df270d31a0a00737043b).

## Version 3, revision 1 (2026-12-08 20:47 PT, coordinator)
Applied with the auditors' exact texts (`AUDIT_paper_1_v3.md`, `AUDIT_paper_2_v3.md`):
- Audit 1 Fix 1: §1.7 (l. 164) replaced by auditor 1's shorter paragraph.
- Audit 1 Fix 2 = audit 2 R2: (SA) typeset with `equation*` (it reused the hyperlink anchor of (5.2); the log's only warning).
- Audit 1 Fix 3 = audit 2 R3: abstract, "valid for every origin-symmetric convex body with a $C^3$ support function and positive radius of curvature" (auditor 2's wording).
- Audit 2 R1: $C_4\le357.5728$ (the computed bound is 357.5727253).
- Audit 2 R4: `code/chain_interval.py`, the 10⁻³⁵ widening now inside `mp.workdps(60)`; rerun output identical to `chain_interval_output.txt`.
No other change. Clean build, 27 pp.

