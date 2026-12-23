Curated by Paata Ivanisvili

# Revisions — paper/quasisymmetry-scale

## Revision 1
2026-12-07 17:20 PT, after paper audits 1 and 2, both PASS WITH FIXES (dated 2026-12-08).
- Audit files: `AUDIT_paper_1.md` (md5 0603600fb7bf11befb0df6c78f16ec23) and `AUDIT_paper_2.md`
  (md5 ab9768ee2005e41f1f714e92e1c13396).
- Before (revision 0, saved as /tmp/qs_rev0/): `main.tex` md5 dca18737d18801b4c9b54360b8f1b478, `main.pdf` md5
  4cdf7bc9c38d9ebf7e6c10164b0eed8f, 14 pp.
- After (revision 1): `main.tex` md5 027c8ed299e0a01dd2da715c4b7311a7, `main.pdf` md5 07bde101451d1d5464130e435bb4b66d,
  14 pp.

Every required fix of both audits is applied: audit 1 P1–P5, S1, C1–C4; audit 2 M1–M5, S1–S2, C1–C3, P1–P3. When both
audits address the same passage, the paper has one text, and the "Request" column says how it was formed. Locations use
the numbering of the compiled paper. No statement of a theorem, proposition, lemma or corollary changed, and no constant
changed. Remarks 3.10 and 6.1 now contain the proofs supplied by the audits.

| Request | Location | Change |
|---|---|---|
| Audit 1 O3 (optional, wording) | abstract | "of every disc (of radius below the injectivity radius) whose concentric half-disc meets it" |
| Audit 1 C4 (required; audit 1's text; covers audit 2 O1) | §1.1, first sentence | "proved that if $\lambda\ge3$ and the positivity set … meets the concentric half-disc $\frac12D$ of a metric disc $D$ whose radius is less than the injectivity radius of the metric, then" |
| Audit 2 P1 (required; audit 2's text) | §1.1, location of the quotation | "; p.~31 of arXiv:math/0402412v2)"; the source-file line numbers are removed |
| Consistency with audit 1 C4 | §1.2, paragraph after Question (a) | "and for $\lambda\ge3$ and every radius less than $\pi$, the injectivity radius of $\Sph$, the ratio in question lies between …" |
| Audit 1 O4 (optional, wording) | §1.3, after Theorem A | "only $n_0(c)$ does, and our choice of $n_0(c)$ tends to $\infty$ as $c\to\jo$" |
| Consistency with audit 1 P5 and O5 and audit 2 S1 | §1.3, paragraph after Lemma C; Remark 4.12, last sentence | "the construction indeed fails for every $c>\jo$" is followed by ", in the parameter range of Proposition 7.1" (§1.3) and ", in the parameter range considered there" (Remark 4.12) |
| Audit 1 O2 = audit 2 O2 (optional; audit 1's text) | Remark 3.9 | adds "(the left side of the equation, applied to $\mathcal R$, is holomorphic in $(z,w,z_0,w_0)$ and vanishes on the totally real set $w=\bar z$, $w_0=\bar z_0$, hence identically)" |
| Audit 1 C2 = audit 2 C2 (required) | Remark 3.10, first sentence | "the basis functions of [NPS, Lemma 6.6] (with $N=n$)" (was Lemma 6.1, a source label) |
| Audit 2 P3 (required) | Remark 3.10 | the polynomial of [NPS, Theorem 6.1] is now $\mathcal P_N(w)=\sum_j\alpha_jw^j$, so $P_N$ denotes only the Legendre polynomial; "$\Re f_N=\frac12T_N[\mathcal P_N(2\,\cdot/\delta)]$" |
| Audit 2 M4 (required; block M4 verbatim; covers audit 1 O1) | Remark 3.10, sentences 4–5 | the definition of $M_N$, with $P_N^{(j)}(\sqrt{1-s^2})=A_j+sB_j(s)$; $j=1$, $s=1$ give $M_N\ge(1-\frac2{N+1})\sum_j\lvert\alpha_j\rvert\ge\frac12\max_{\lvert w\rvert=1}\lvert\mathcal P_N(w)\rvert$ for $N\ge3$; $\mathcal P_N(w)=Q_N(r_Nw)$, where $Q_N$ is the Taylor polynomial of $G(w)=E(w+R)-E(R)$, $R>2c_4+1$, $\lvert G-Q_N\rvert\le\frac12$ on $\overline D(0,r_N)$ and $e^{r_N}=N^{1/(2c_6)}$; by Lemma 4.1, $\lvert\mathcal P_N(1)\rvert\ge\exp(e^RN^{1/(2c_6)})-e^{e^R}-2c_4-\frac12\ge\exp(N^{c'})$ with $c'=1/(2c_6)$ |
| Consistency with audit 2 M4 | Remark 3.10, last sentence | "with their parameters $R$ and $r_N$ replaced by our $R$ and $\rho$" (was "with their scaling parameter $r_N$ replaced by our $\rho$") |
| Audit 1 C1 = audit 2 C1 (required) | Lemma 4.1, header | "[NPS, (6.3), (6.4)]" (was (6.2), (6.3), source labels) |
| Audit 1 O7 (optional, wording) | §4.1, paragraph after Lemma 4.1 | "decays very rapidly as $w\to\infty$ within the support of $\bar\partial\chi$" |
| Audit 2 O3 (optional; completes the sketch) | Remark 5.1 | adds "with $j_0(R,\theta)$ in place of $j_0(R)$ in (N1) and with $(3/\eta)(1-\eta/2)^n$ in place of $\tau_n$ in (N4)" |
| Audit 1 P3(b) = audit 2 M5, second part (required; audit 1's text, which contains audit 2's bound $r\le\pi/2$) | §6, sentence after the proof of Proposition B | "Proposition B implies that the positivity set of a nonzero harmonic cannot be confined to a strip of width at most $r$ around one diameter of a cap of radius $r$, if $4\jo/(n+\frac12)\le r\le\pi/2$." |
| Audit 1 P1 = audit 2 M3 (required; audit 1's block P1, with "even with a larger constant" and "because circles have measure zero" from audit 2's block M3) | Remark 6.1, last sentence | replaced by a proof: "cannot be interchanged, even with a larger constant"; for $f=-P_n(\langle\npole,\cdot\rangle)$, $n\ge2$ and $\vartheta_{n,1}<s<\vartheta_{n,2}$, $\mathrm{ratio}(f,B(\npole,s))=(\cos\vartheta_{n,1}-\cos s)/(1-\cos s)\to0$ as $s\downarrow\vartheta_{n,1}$; $(y,t)\mapsto\mathrm{ratio}(f,B(y,t))$ is continuous and positive on the compact set $\{f=0\}\times[2\vartheta_{n,1},2\pi]$, hence at least some $m_n>0$ there; so $\mathrm{ratio}(f,B(y,2s))\ge m_n>4\,\mathrm{ratio}(f,B(\npole,s))$ for $s$ close to $\vartheta_{n,1}$ and every zero $y$, and the same with any larger constant; the numbers for $s=1.01\,\vartheta_{n,1}$, $n\in\{20,50,200\}$ remain as an example |
| Audit 1 O5 (optional, precision) | §7.1, after the proof of Proposition 7.1 | "Thus the threshold $\jo$ is sharp for the construction of Section 4, in the parameter range of Proposition 7.1." |
| Audit 1 P3(a) = audit 2 M5, first part (required; identical texts) | §7.2, first paragraph | "of a cap of radius $r$ with $4\jo/(n+\frac12)\le r\le\pi/2$" |
| Audit 1 P2 = audit 2 M1 (required; audit 2's opening, audit 1's "singular" clause and example) | §7.2, sentence after Proposition 7.2 | "It does not say that the limit off $V$ is nonzero, so it does not force that limit to be singular across $V$: the alternative $b\equiv0$ is allowed by the statement, and it holds, for instance, if $M_n$ is the maximum of $\lvert f_n\rvert$ on the cap, this maximum is attained near $V$, and $F_n\to0$ locally uniformly on $B_K\setminus V$." The sentence "Nor does …" is kept |
| Audit 1 P4 = audit 2 M2 (required; identical texts) | §7.3 | "forces the positivity set to meet every cap of radius larger than $\vartheta_{n,1}$" |
| Audit 1 P5 = audit 2 S1 (required; merged) | §8, after Problem 1 | "By Proposition 7.1, for $K>\jo$ the construction of Section 4 with $c=K$ and the parameters of that proposition ($a\ge a_1$, $R\ge R_1(a)$ and $\rho_n\to\infty$) does not give this." Problem 1 itself is unchanged |
| Audit 1 S1 = audit 2 S2 (required; audit 2's text, which contains audit 1's) | §8, after Problem 3 | "For $c<\jo$, Theorem A′ shows that such a bound would be sharp up to the constant; for $c\ge\jo$ a matching upper bound is the subject of Problem 1." |
| Audit 2 P2 = audit 1 O6 (required) | §8, after Problem 3 | "The footnote of [NPS] mentioned in the introduction" (was "quoted") |
| Audit 1 C3 = audit 2 C3 (required; merged) | bibliography, [NPS] | "arXiv:math/0402412v2 (the theorem, section, lemma, equation and page numbers cited in this paper refer to this version)." |
| Audit 2 C3, part outside the paper | `STATUS.md` | the locations in [NPS] are the printed numbers of arXiv v2: p. 31, footnotes 1 (p. 2) and 2 (p. 3), Theorem 1.4, Lemma 6.6, Theorem 6.1, (6.3)–(6.4), §6.2; no source-file line numbers |
| Consistency with audit 1 C2 = audit 2 C2 | `code/independent_checks.py`, module docstring | "the basis of NPS Lemma 6.6 in arXiv v2" (was "the NPS Lemma 6.1 basis"); a comment only, so no output changes |

Not applied (optional):
- audit 1 O8, a pointer to the chapter on zeros in [Sz]: that location in the book was not checked;
- audit 1 O9, the unchecked sketch for $c=\jo$: excluded by the revision request, and Problem 1 still includes $K=\jo$.

Audit 2 O1 is covered by audit 1 C4, audit 1 O1 by audit 2 M4, and audit 1 O6 by audit 2 P2.

Build: three pdflatex passes; no warnings, no undefined references, no over- or underfull boxes; 14 pp.; the PDF Author
metadata and the author line are unchanged, and the acknowledgment line is unchanged; auxiliary files removed.

## Version 2

- **Base:** version 1 after revision 1 (FINAL): `main.tex` md5 027c8ed299e0a01dd2da715c4b7311a7, 642 lines; `main.pdf` md5
  07bde101451d1d5464130e435bb4b66d, 14 pp.
- **Version 2:** `main.tex` md5 8980155f1b81fc4c17b6fa508e216ef5, 1190 lines; `main.pdf` md5 62a9038816bc6bf38d777a3aa66d0d2a,
  28 pp. Written 2026-12-08, finished 13:34 UTC; no git operations.
- **Build:** four pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes. Auxiliary files
  removed. The title, the author line, the PDF Author field and the acknowledgment line are unchanged.
- **Content:** Theorems B and B_k and Corollaries C and D (kinked backgrounds; Question (b_c) for every c > 0), the
  obstructions Proposition E, Corollary 10.6 and Proposition 10.9, and the consistency updates they require. The statements and
  proofs of version 1 are kept. Sources, credits, the items beyond the double-verified list and the fixes F1–F8 of hostile
  audit B are recorded in `STATUS.md`, part "Version 2".

### Numbering
The table is in `STATUS.md`, "Version 2: numbering". In short: §§1.4–1.6 of version 1 are now §§1.6–1.8; §§6, 7, 8 are now
§§9, 10, 11; Proposition B, Corollary B′, Lemma C and Remark 6.1 are now Proposition 9.1, Corollary 9.2, Lemma 9.3 and
Remark 9.4; Propositions 7.1 and 7.2 are now Propositions 10.1 and 10.8; Problem 1 is removed and Problems 2, 3 are now
Problems 1, 2. The other 43 labels of version 1 keep their numbers (checked on the .aux files of both builds).

### Changes to version-1 passages (version 2 numbering)
| Location | Change |
|---|---|
| Preamble | macros \erf, \erfc, \erfi, \sgn added |
| MSC, keywords | 35P15 and "Barta's inequality" added |
| Abstract | "We show that it can." → "We show that it can, on caps of radius c/n for every c > 0, where n is the degree and λ_n = n(n+1)."; the result for c < j_{0,1} is described as the transplanted examples of [NPS]; the sentence "for each fixed radius r ≤ c/n the constant 17 can be replaced by 3" is dropped; new sentences on the kinked constructions (every k ≥ 1 and c < j_{k,1}, 8.1k/log λ_n, every c > 0 with a constant linear in c, caps c_n/n with c_n → ∞, sharpness of j_{k,1} by Barta's inequality); the last sentence now says that a fixed C on caps of radius much larger than λ^{−1/2}, and the slowest rate of decay, are unknown |
| §1.2 | new sentence: "We refer to this refined form, for a given c, as Question (b_c)." |
| §1.3 | title "Results" → "Results below j_{0,1}"; "Our main result answers Question (b) affirmatively." → "Our first result answers Question (b) affirmatively, and Question (b_c) for every c ∈ (0, j_{0,1}), with a constant that does not depend on c."; "the refined version" → "Question (b_c)"; the paragraph on why the method stops at j_{0,1} now explains it by the zonal harmonic and by Proposition 9.1, and refers to Proposition 10.1; the statements of Proposition B and Lemma C are moved to §9, and the sentence on Corollary B′ is dropped (§1.6 mentions Corollary 9.2) |
| §1.4, §1.5 (new) | Theorems B, B_k, Corollaries C, D with the paragraphs between them; the map Ψ_{x,n}, the numbers a_n, Proposition E and the paragraph after it |
| §1.6 | "enters." → "enters the proof of Theorem A."; new paragraph on the method of Theorems B and B_k; the novelty sentence now covers Theorems A, A′, B, B_k and Corollaries C, D, with the sharpness statement; new sentences on the ∂̄-gluing and the transplantation of [NPS], the jump function, Barta's inequality [Bar, Al, Pi, MP], Proposition E and Corollary 10.6 (routine), and Proposition 10.9 (standard ingredients) |
| §1.7 (Scope) | Question (b_c) for every c > 0 with C = 8.1k(c); Question (a) with a fixed C open; Corollary D; "the range c ≥ j_{0,1}" → "obstructions" |
| §1.8 | updated for §§2.3, 6–11 |
| §2.3 (new) | Bessel functions of higher order and the error function: display (2.7), Lemmas 2.8, 2.9 |
| §4.2, Step 3 of Proposition 4.8, Proposition 10.1 | the constant I₀(2c) is renamed A → I (A is now the parameter of the jump function); no value changes |
| Remark 4.12 | new last sentence: the constructions of Sections 7 and 8 avoid the zonal term |
| §§6–8 (new) | the jump function; proof of Theorem B; proofs of Theorem B_k and Corollaries C and D |
| §9 (was §6) | first sentence recalls ϑ_{n,1}; Proposition B, Corollary B′ and Lemma C are stated here, unlettered and with unchanged statements; the proofs are unchanged |
| §10 (was §7) | title "What happens beyond j_{0,1}" → "Obstructions and heuristics"; new introduction; §10.1 title "The construction fails for c > j_{0,1}" → "The constructions fail beyond their thresholds"; new Remark 10.2; the introductory paragraph of the old §7.2 (recalling Proposition B and Corollary B′) is replaced by the new §10.2 (Barta's inequality: Lemmas 10.3–10.5, proof of Proposition E, Corollary 10.6, Remark 10.7); §10.3 "Limits of rescaled harmonics" starts with the old sentence on a "smooth background plus thin exceptional set" structure, keeps Proposition 10.8 and the paragraph after it (new last sentence: "Limits that are singular across V do occur (Remark 10.10 below).") and adds Proposition 10.9, the paragraph after it and Remark 10.10 |
| §10.4 (was §7.3) | rewritten in four labelled paragraphs (Veins, Why our constants grow with c, Networks of veins, Superpositions); still begins "Nothing in this subsection is proved."; the old sentence on stars of m veins is replaced by references to Theorem B_k and Corollary 10.6(ii), (iv); "each copy is very large" → "each copy is expected to be very large" (Remarks 4.13 and 7.5); "We have no candidate construction in that regime." dropped |
| §11 (was §8) | introduction: "with caps of radius c/n for every c ∈ (0, j_{0,1})" → "and Question (b_c) for every c > 0"; old Problem 1 and the paragraph after it removed; new paragraph after Problem 1; after Problem 2, "For c < j_{0,1}, Theorem A′ shows … subject of Problem 1." → "By Corollary C, such a bound would be sharp up to the value of the constant, for every c > 0."; new Problem 3 with a paragraph |
| Appendix A | subsection title "The sign pattern" → "The sign pattern of Theorem A"; new subsection "The kinked constructions" ((g), (h), Table 2 and the paragraph after it) |
| Bibliography | new items [Al], [Bar], [MP], [Pi] |

### Code
New: `code/jump_S.py`, `code/sign_check.py`, `code/kinked_sign.py` and their ten output files (Appendix A(g), (h), Table 2).
They are the scripts of `targets/quasisymmetry-scale/code_auditB/` and `code_B/` with changed docstrings only (for
`kinked_sign.py` this is fix F5). Details and the comparison of outputs are in `STATUS.md`, "Version 2: code". The scripts of
version 1 and their outputs are unchanged.

### Hostile audit B, fixes F1–F8
F1 Lemma 10.4, Proposition E (a_n = (n/c) sin(c/n)); F2 Corollary D; F3 Lemma 6.7 (S odd) and the cut-off remark in §6; F4
Proposition E (α_* = min{α, π}), Corollary 10.6(ii)–(iv), Remark 10.7 (heuristic); F5 docstring of `code/kinked_sign.py`;
F6 Remark 7.5; F7 Proposition 10.9 and the paragraph after it, Remark 10.10; F8 Remark 8.8, Appendix A(h). Cosmetic: n log n ≥
202 in (B1) and (B1_k). Details in `STATUS.md`.

## Version 2, revision 1

- **Audited version:** `main.tex` md5 8980155f1b81fc4c17b6fa508e216ef5, 1190 lines; `main.pdf` md5
  62a9038816bc6bf38d777a3aa66d0d2a, 28 pp. Paper audit 1 of version 2 (`AUDIT_paper_1_v2.md`, md5
  95d8071c93d3c09a6c3194f2ddab9a52): PASS, no required fixes, two optional notes O1 and O2. Paper audit 2 of version 2
  (`AUDIT_paper_2_v2.md`, md5 16ace9ae6b05c907cb93f0da339debb1): PASS WITH FIXES, two required fixes, both wording only.
- **Revision 1:** `main.tex` md5 ba78288bd008a1f1d3719bb80039b0c3, 1190 lines; `main.pdf` md5
  8592ac02a074bf792f73fe5448fa506b, 28 pp. Finished 2026-12-08 14:10 UTC by the system clock; the writer performed no git
  operations.
- **Build:** four pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes. Auxiliary files
  removed. The author line, the PDF metadata and the acknowledgment line are unchanged.

Both required fixes of audit 2 are applied with the auditor's exact replacement texts (its §12), and audit 1's optional notes
O1 and O2 are applied as worded there. No statement, proof or constant changes. A line diff against the audited version shows
changes on lines 1006, 1133 and 1177 only.

### Required fixes (audit 2)

| Audit, item | Location (line in the audited version) | Change |
|---|---|---|
| 2, fix 1 | Appendix A(h), first three sentences of the paragraph after Table 2 (1133) | The maximum of u off the strips is "negative at the tabulated values c ≤ j_{k,1} − 0.03 and positive at those with c ≥ j_{k,1} + 0.03" (was "negative below the Bessel zero and positive above it", which the entries +0.0072 at c = 3.82, A = 1.5, and +0.0018 at c = 3.83, A = 2.5, contradict). The k = 1 sign change between c = 3.82 and 3.83 is "just below j_{1,1} ≈ 3.8317", and (5.12, 5.16) is "an interval that contains j_{2,1}" (was "these intervals contain j_{1,1} and j_{2,1}", false for k = 1). The rim background is "less than 10⁻³ in absolute value at c = 3.83 for k = 1 and n = 2000" (was "about −0.002"). Both entries named above are now declared unresolved, "both below j_{1,1}". The rest of the paragraph is unchanged. |
| 2, fix 2 | Remark 10.10 (1006) | "If c > j_{0,1}, this example also shows, with K = c and V = D(0,c) ∩ ℝ, that in Proposition 10.8 the hypothesis that b ∈ C²(B_K) satisfies Δb + b = 0 on B_K cannot be weakened to b ∈ C(B_K) ∩ C²(B_K∖V) with Δb + b = 0 on B_K∖V." (was "… the hypothesis b ∈ C²(B_K) cannot be dropped from Proposition 10.8, with K = c and V = D(0,c) ∩ ℝ"). |

Checks of fix 1. The new first sentence agrees with Table 2. For k = 1 the entries with c ≤ 3.8017 (2.00, 3.00, 3.50, 3.75 at
A = 1.5; 3.50, 3.80 at A = 2.5) are negative and those with c ≥ 3.8617 (4.00, 4.30; 3.90) are positive. For k = 2 the entries
with c ≤ 5.1056 (4.00, 5.00, 5.10; 4.80) are negative and those with c ≥ 5.1656 (5.20, 5.40, 5.80; 5.25) are positive.
F_{2000,1}(sin²(3.83/4000)) = 1.574·10⁻⁴ (mpmath), and |Im ζ₁| ≤ ρ = 3 on the rim, so there |b| ≤ 9.45·10⁻⁴.

### Optional notes applied (audit 1)

| Audit, item | Location (line in the audited version) | Change |
|---|---|---|
| 1-O1 | `code/jump_S.py`, line 114 | The printed reference bound for ‖g‖₁ is now `1.72*e3/A`, that is 1.72e^{−3A²}/A², the constant of (6.8) (was `1.71*e3/A`; the exact coefficient of the chain in (6.8) is 1.710066). |
| 1-O2 | Bibliography, [Pi] (1177) | "J. Differential Equations 15 (1974), no. 3, 541–550". The issue number is taken from the registration metadata of doi:10.1016/0022-0396(74)90072-2 (volume 15, issue 3, pages 541–550, May 1974); audit 1 found the same. |

### Other files

| File | Change |
|---|---|
| `code/jump_S.py`, `code/jump_S_A1.5_output.txt` | Note 1-O1 above. The script was rerun as `python3 jump_S.py 1.5` (single-threaded, 2 min 36 s) and its output replaces the saved file. The only change in the output is "(bound 8.899e-04)" → "(bound 8.951e-04)" on the first line; every computed value is the same. md5: `jump_S.py` d4c37c4bd875a6725a78aeb411267e84 (was 1e946ef0…), `jump_S_A1.5_output.txt` f642818719470588acefab14303d9c36 (was 15c20cae…). The other scripts and outputs are unchanged. |
| `STATUS.md` | Version 2 part: md5 values of revision 1; the wording of Remark 10.10 in the table and in item 7; the sentences quoted in item 9; the `jump_S.py` bullet and the code md5 values; the issue number of [Pi]; the version-2 audit record; the status line "Version 2: awaiting confirmation of revision 1 by both paper auditors". |

### Optional suggestions declined

| Audit, item | Reason |
|---|---|
| 2, §13, first item (abstract: "we transplant instead iζ^k times an entire function …") | Not among the changes requested for revision 1; the abstract is unchanged. |
| 2, §13, second item (the ratio 0.1018/0.0334 = 3.05, called "roughly" (2.5/1.5)²) | The auditor says no change is needed. |

## Version 2.1 (04:17 PT, 22 December 2026): the preprint of Wang has been read; the paper stays FINAL

Reason: sheet N227 (22 December 2026): two readers of this project have read the preprint of Z. Wang, arXiv:2609.11444v2, completely; the proofs of its theorem on positivity sets (Theorem 1.6 there) were read line by line by both.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 2.1, 22 December 2026}`
2. Section 1.6 (method and relation to earlier work), sentence on the preprint of Wang.
   - Old: `also appears in a recent preprint of Wang \cite{Wa}, which concerns harmonic functions in $\R^n$, $n\ge3$, and which we have not refereed; we found no combination`
   - New: `also appears in a recent preprint of Wang \cite{Wa}, which concerns harmonic functions in $\R^n$, $n\ge3$, and is not refereed (two readers of this project have read the proofs of its theorem on positivity sets completely \cite{N227}); we found no combination`
3. Bibliography, new entry.
   - Old: `\bibitem[NPS]{NPS}`
   - New: `\bibitem[N227]{N227}
Curated by Paata Ivanisvili, \emph{The positivity set of a harmonic polynomial in $\R^3$ is not polynomially small}, problem sheet N227 of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[NPS]{NPS}`
4. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 03c5fc439e4421b90dccf1164032de45, `main.pdf` 74f4ef0976e3d3ede9b3ad4e2373dc47. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
