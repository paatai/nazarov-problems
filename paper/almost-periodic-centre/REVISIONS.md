# Revisions — paper/almost-periodic-centre

## Revision 1 (2026-12-09)

- From revision 0 (commit 62ed83a7), 15 pages:
  - `main.tex` md5 a2ca6507eda1851670be5a33d8423638, `main.pdf` md5 27c3f094345ad5ffbb91c2a98c5102f4;
  - `code/checks.py` md5 c6c035e67d8198446db3f4aae59130fa, `code/checks_out.txt` md5 36d2ec40500d8e462f95bd37d8dceafb.
- To revision 1, 16 pages:
  - `main.tex` md5 12a446493582d2457513a7a0253985e3, `main.pdf` md5 7a1818b8d10be502af444d99ed64ae73;
  - `code/checks.py` md5 95031fb3903df9d9b9a7c96789b0f49b, `code/checks_out.txt` md5 c478c279d1d00b5604668179c4ee9c00.
- Audits addressed:
  - `AUDIT_paper_1.md` (md5 4577b31a…): PASS WITH FIXES, one required fix (R1), optional suggestions O1–O6.
  - `AUDIT_paper_2.md` (md5 5e652dbc…): PASS WITH FIXES, one required fix (F1), optional suggestions S1–S8.
- Both required fixes are applied with the auditors' exact texts (A1, A2).
- Line numbers: no line was inserted into or deleted from any file, so old line n is new line n in `main.tex`
  (632 lines), `code/checks.py` (253 lines) and `code/checks_out.txt` (112 lines).
  - Changed lines of `main.tex`: 128, 148, 227, 276, 318, 410, 438, 550, 572.
  - Changed lines of `code/checks.py`: 9, 10, 13, 81, 117, 142, 181, 183, 184, 195, 224.
  - Changed lines of `code/checks_out.txt`: 28, 39, 60–62, 66–68, 81.
- No statement of a theorem, proposition, lemma, corollary, definition or question was changed, and the mathematics
  is unchanged. The numbers of all labelled items and equations are the same as in revision 0; this was checked by
  comparing the `.aux` files of the two builds. Only the pages of the labels from Remark 3.5 to Remark 6.3 moved.
- Page count, 15 → 16: the added text is about eight lines, and it moves the last four bibliography entries
  ([Naz], [Pre], [Rud62], [Rud87]) to page 16. The layout was not compressed to compensate.
- Every quoted old text below occurs on the stated line of the revision 0 file, and every new text on the stated line
  of the revision 1 file. Both were checked mechanically against the files.

### A. Required fixes

#### A1. Audit 1 R1: the sentence after Question 3 (§8)
- Location: `main.tex` l. 572 → l. 572 (first two sentences of the paragraph after Question 3). This is the
  auditor's exact text. The rest of the paragraph is unchanged, as R1 says.
  - Old (main.tex, l. 572): `For $\mu\ll m$ the answer is positive by Theorem~\ref{thm:A}(b) (approximate the density in $L^1$ by functions in $L^2$), and for discrete $\mu$ it is positive trivially.`
  - New (main.tex, l. 572): `For $\mu\ll m$ the answer is positive by the proof of Theorem~\ref{thm:A}(a) with $P_z\dd m$ replaced by $\mu$: the function $x\mapsto\int_\T\tilde a^\zeta(x)\dd\mu(\zeta)$ is continuous on $X_\Gamma$ and equals $\int_\T f_k\dd\mu$ at $x=\iota(k)$, so Lemma~\ref{lem:compact}(ii) applies. For discrete $\mu$ it is positive trivially.`
- With this change the remark after Definition 2.6 ("we do not need the converse") is true again: no part of the
  paper uses the converse implication for scalar sequences.

#### A2. Audit 2 F1 (= audit 1 O6): stale cross-references in `code/checks.py` and its output
- The seven lines of the audit's table, with the auditor's exact texts. Only the bracketed or parenthesised reference
  changes; whitespace is unchanged.
  - Old (checks.py, l. 9): `  3. Harmonic family: diagonal versus two-point limits     [Remark 4.1]`
  - New (checks.py, l. 9): `  3. Harmonic family: diagonal versus two-point limits     [Remark 4.3]`
  - Old (checks.py, l. 10): `  4. Theorem B: the choice (6.1) of mu_l for Phi(t)=t/log(e+t), and the`
  - New (checks.py, l. 10): `  4. Theorem B: the choice (6.2) of mu_l for Phi(t)=t/log(e+t), and the`
  - Old (checks.py, l. 13): `  6. The Nevanlinna example phi_l = exp(2lz/(1-z))         [Prop. 6.2]`
  - New (checks.py, l. 13): `  6. The Nevanlinna example phi_l = exp(2lz/(1-z))         [Prop. 6.1]`
  - Old (checks.py, l. 81): `# u_k = sum_l q^l 1[k = 2^{l-1} mod 2^l] for k != 0, u_0 = 0 (cf. Prop. 6.2).`
  - New (checks.py, l. 81): `# u_k = sum_l q^l 1[k = 2^{l-1} mod 2^l] for k != 0, u_0 = 0 (cf. Prop. 6.1).`
  - Old (checks.py, l. 117): `header("3. Harmonic family g_k = z^k (k >= 0), conj(z)^|k| (k < 0)  [Remark 4.1]")`
  - New (checks.py, l. 117): `header("3. Harmonic family g_k = z^k (k >= 0), conj(z)^|k| (k < 0)  [Remark 4.3]")`
  - Old (checks.py, l. 142): `header("4a. Theorem B: mu_l for Phi(t) = t/log(e+t)  (inequality (6.1))")`
  - New (checks.py, l. 142): `header("4a. Theorem B: mu_l for Phi(t) = t/log(e+t)  (inequality (6.2))")`
  - Old (checks.py, l. 224): `header("6. Nevanlinna example phi_l(z) = exp(2 l z/(1-z))  [Prop. 6.2]")`
  - New (checks.py, l. 224): `header("6. Nevanlinna example phi_l(z) = exp(2 l z/(1-z))  [Prop. 6.1]")`
- The script was rerun in `code/` with the recipe of `STATUS.md`:
  `OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 checks.py > checks_out.txt` (exit 0, about 3 s, one core).
  The output changes in the three header lines below. It also changes in six labels because of the renaming in B6.
  All numbers in the output are unchanged.
  - Old (checks_out.txt, l. 28): `3. Harmonic family g_k = z^k (k >= 0), conj(z)^|k| (k < 0)  [Remark 4.1]`
  - New (checks_out.txt, l. 28): `3. Harmonic family g_k = z^k (k >= 0), conj(z)^|k| (k < 0)  [Remark 4.3]`
  - Old (checks_out.txt, l. 39): `4a. Theorem B: mu_l for Phi(t) = t/log(e+t)  (inequality (6.1))`
  - New (checks_out.txt, l. 39): `4a. Theorem B: mu_l for Phi(t) = t/log(e+t)  (inequality (6.2))`
  - Old (checks_out.txt, l. 81): `6. Nevanlinna example phi_l(z) = exp(2 l z/(1-z))  [Prop. 6.2]`
  - New (checks_out.txt, l. 81): `6. Nevanlinna example phi_l(z) = exp(2 l z/(1-z))  [Prop. 6.1]`

### B. Optional suggestions adopted

#### B1. Audit 1 O1 (audit 2 S5 concerns the same sentence): the first sentence of §8
- Location: `main.tex` l. 550 → l. 550. This is audit 1's exact text. Audit 2's S5 rewrites the same sentence
  differently, and only one wording can be used. O1 makes the same clarification and also names Theorem B, whose
  examples violate the uniform bound (as §8 itself says after Question 1).
  - Old (main.tex, l. 550): `For the integrability condition, the gap between Theorem~\ref{thm:Aprime} and Proposition~\ref{prop:nevanlinna} concerns a uniform bound on $\int_\T\log^+|f_k^*|\dd m$, which is weaker than a bound on $\int_\T\log^+\sup_k|f_k^*|\dd m$.`
  - New (main.tex, l. 550): `For the integrability condition, the case left open by Theorems~\ref{thm:Aprime} and~\ref{thm:B} and Proposition~\ref{prop:nevanlinna} is that of functions in $H^\infty$ with only a uniform bound on $\int_\T\log^+|f_k^*|\dd m$, which is weaker than a bound on $\int_\T\log^+\sup_k|f_k^*|\dd m$.`

#### B2. Audit 1 O2, audit 2 S1 and audit 1 O3 (Duren): the definitions in §6.1
- Location: `main.tex` l. 410 → l. 410 (the paragraph before the display of the outer function).
  - Old (main.tex, l. 410): `The Nevanlinna class $N$ consists of the analytic functions $f$ in $\D$ with $\sup_{r<1}\int_\T\log^+|f(r\zeta)|\dd m(\zeta)<\infty$, and the Smirnov class $N^+\subset N$ of those $f\in N$ for which in addition $\int_\T\log^+|f(r\zeta)|\dd m(\zeta)\to\int_\T\log^+|f^*|\dd m$ as $r\to1$. We use the following standard facts \cite[Chapter~2]{Dur}, \cite[Chapter~II]{Gar}: functions in $N$ have radial limits almost everywhere; $N^+$ is an algebra containing $H^\infty$; if $f\in N^+$ and $f^*\in L^\infty(\T)$, then $f\in H^\infty$ (Smirnov's theorem); and if`
  - New (main.tex, l. 410): `The Nevanlinna class $N$ consists of the analytic functions $f$ in $\D$ with $\sup_{r<1}\int_\T\log^+|f(r\zeta)|\dd m(\zeta)<\infty$. Functions in $N$ have radial limits almost everywhere \cite[Chapter~2]{Dur}, and for $f\in N$ we define the Borel function $f^*$ as in \S\ref{subsec:boundary}. The Smirnov class $N^+\subset N$ consists of those $f\in N$ for which in addition $\int_\T\log^+|f(r\zeta)|\dd m(\zeta)\to\int_\T\log^+|f^*|\dd m$ as $r\to1$ \cite[Section~2.5]{Dur}. We use the following standard facts \cite[Chapter~2]{Dur}, \cite[Chapter~II]{Gar}: $N^+$ is an algebra containing $H^\infty$; if $f\in N^+$ and $f^*\in L^\infty(\T)$, then $f\in H^\infty$ (Smirnov's theorem \cite[Theorem~2.11]{Dur}); and if`
- What each audit item contributes:
  - O2: the radial limits of functions in N are stated before the definition of N⁺, which uses f*.
  - S1: the clause "functions in $N$ have radial limits almost everywhere, and for $f\in N$ we define the Borel
    function $f^*$ as in \S\ref{subsec:boundary}" is used verbatim.
  - O3: N⁺ is cited to [Dur, Section 2.5], and Smirnov's theorem to [Dur, Theorem 2.11].
- Deviation from S1's exact text. S1 replaces the clause in place, inside the list of standard facts. To satisfy O2
  as well, the clause is moved into a sentence of its own before the definition of N⁺. Its first word is capitalised,
  and the citation `\cite[Chapter~2]{Dur}` is inserted after "almost everywhere", since the clause has left the cited
  list. The definition of N⁺ becomes its own sentence ("The Smirnov class … consists of those …"). The rest of the
  list is unchanged.

#### B3. Audit 1 O3 (Rudin): Pontryagin duality in the proof of Lemma 2.5(i)
- Location: `main.tex` l. 227 → l. 227.
  - Old (main.tex, l. 227): `(see \cite[Chapters~1 and 2]{Rud62})`
  - New (main.tex, l. 227): `(see \cite[Theorems~1.7.2 and 2.1.2]{Rud62})`
- The auditor gave these numbers "in my recollection" and asked for a check against the edition cited. See C for
  the check.

#### B4. Audit 1 O3 (Katznelson): uniqueness of Fourier–Stieltjes coefficients in the proof of Lemma 3.2
- Location: `main.tex` l. 276 → l. 276.
  - Old (main.tex, l. 276): `hence $g_p\dd\tau=0$ \cite[Chapter~I]{Kat}`
  - New (main.tex, l. 276): `hence $g_p\dd\tau=0$ \cite[Section~I.7]{Kat}`
- Checked as described in C.

#### B5. Audit 2 S2: Theorem B row of the table in §1.3
- Location: `main.tex` l. 128 → l. 128.
  - Old (main.tex, l. 128): `$k\in\Z$ & $\int\Phi(\log^+\sup_k|f_k|)\dd m<\infty$, $\Phi(t)=o(t)$ & B, W, Bes & no, Theorem~\ref{thm:B}\\`
  - New (main.tex, l. 128): `$k\in\Z$ & \begin{tabular}[t]{@{}l@{}}$\int\Phi(\log^+\sup_k|f_k|)\dd m<\infty$,\\ $\Phi(t)=o(t)$ nondecreasing\end{tabular} & B, W, Bes & no, Theorem~\ref{thm:B}\\`
- Deviation from the auditor's exact text, in layout only. The auditor asked to check that the table still fits the
  text width. With the one-line cell it does not: a build gave "Overfull \hbox (50.93138pt too wide)" for the table.
  The words are exactly the auditor's ("…$<\infty$, $\Phi(t)=o(t)$ nondecreasing"), but the cell is set on two lines
  with a nested `tabular` aligned at the top. The final build has no overfull box, and the table was inspected on
  page 3.

#### B6. Audit 2 S3: the bump functions in the proof of Theorem B are renamed χ_l
- Location: `main.tex` l. 438 → l. 438. All seven occurrences of `\psi_l` on this line become `\chi_l`. The symbol
  `\chi` was not used anywhere else in the paper. After the change, ψ_l denotes only the functions of Remark 5.1
  (l. 404).
  - Old (main.tex, l. 438): `Let $\psi_l\in C^\infty(\T)$ with $0\le\psi_l\le1$, $\operatorname{supp}\psi_l\subset J_l$ and $\psi_l=1$ on the middle half of $J_l$, so that $\int\psi_l\dd m\ge\mu_l/2$. Put $h_l=-l+c_l\psi_l$ with $c_l=\beta l/\int\psi_l\dd m\le2\beta l/\mu_l$.`
  - New (main.tex, l. 438): `Let $\chi_l\in C^\infty(\T)$ with $0\le\chi_l\le1$, $\operatorname{supp}\chi_l\subset J_l$ and $\chi_l=1$ on the middle half of $J_l$, so that $\int\chi_l\dd m\ge\mu_l/2$. Put $h_l=-l+c_l\chi_l$ with $c_l=\beta l/\int\chi_l\dd m\le2\beta l/\mu_l$.`
- To keep the script consistent with the paper's notation, the bump array of its section 4b and its printed label are
  renamed as well. This does not change any number.
  - Old (checks.py, l. 181): `        psi = np.where((x >= 0) & (x <= 1),`
  - New (checks.py, l. 181): `        chi = np.where((x >= 0) & (x <= 1),`
  - Old (checks.py, l. 183): `        cl = beta * l / psi.mean()`
  - New (checks.py, l. 183): `        cl = beta * l / chi.mean()`
  - Old (checks.py, l. 184): `        hl = -l + cl * psi`
  - New (checks.py, l. 184): `        hl = -l + cl * chi`
  - Old (checks.py, l. 195): `int psi_l dm / mu_l = {psi.mean() / mu:.4f},`
  - New (checks.py, l. 195): `int chi_l dm / mu_l = {chi.mean() / mu:.4f},`
  - Old (checks_out.txt, ll. 60–62 and 66–68): `int psi_l dm / mu_l = 0.7500,`
  - New (checks_out.txt, ll. 60–62 and 66–68): `int chi_l dm / mu_l = 0.7500,`
- The second half of S3 (φ_l in both Proposition 6.1 and Theorem B) has no proposed change and is not adopted; see D.

#### B7. Audit 2 S4: credit for Proposition 3.3 in §1.4
- Location: `main.tex` l. 148 → l. 148 (novelty sentence). The auditor gave no exact text; this is the reviser's
  wording of S4.
  - Old (main.tex, l. 148): `Lemma~\ref{lem:onesided} and Corollary~\ref{cor:C} are new; Theorem~\ref{thm:C} and Lemma~\ref{lem:onesided} are elementary`
  - New (main.tex, l. 148): `Lemma~\ref{lem:onesided} and Corollary~\ref{cor:C} are new; Proposition~\ref{prop:atoms} is a short consequence of Lemma~\ref{lem:fibre}, that is, of \cite[Theorem~3.1]{dLG}; Theorem~\ref{thm:C} and Lemma~\ref{lem:onesided} are elementary`

#### B8. Audit 2 S6: almost periodic functions on locally compact abelian groups, in §1.4
- Location: `main.tex` l. 148 → l. 148 (same line as B7, earlier in it). The auditor gave no exact text; this is the
  reviser's wording, with section numbers checked as in C.
  - Old (main.tex, l. 148): `we include proofs because the classical sources treat functions on $\R$, while we need sequences. Lemma~\ref{lem:limits}`
  - New (main.tex, l. 148): `we include proofs because the classical sources treat functions on $\R$, while we need sequences. Almost periodic functions on locally compact abelian groups, hence on $\Z$, and the Bohr compactification are also discussed in \cite[Section~VII.5]{Kat} and \cite[Section~1.8]{Rud62}. Lemma~\ref{lem:limits}`

#### B9. Audit 2 S8: Remark 3.5 names the Clark measures
- Location: `main.tex` l. 318 → l. 318. This is the auditor's exact text.
  - Old (main.tex, l. 318): `the measures $\mu_\zeta=N^{-1}\sum_{\xi^N=\zeta}\delta_{\arg\xi}$ have moving atoms,`
  - New (main.tex, l. 318): `the measures $\mu_\zeta=N^{-1}\sum_{\xi^N=\zeta}\delta_{\arg\xi}$ (the Clark measures of $z^N$, in the coordinate $\arg$) have moving atoms,`
- Check: for an inner function θ with θ(0) = 0, the Clark measure σ_α (α ∈ 𝕋) is the probability measure with
  Re((α + θ)/(α − θ)) = P[σ_α]. For θ = z^N it is N^{−1}Σ_{ξ^N=α} δ_ξ, which is μ_α transported by arg.

### C. How the new textbook citations were checked
No third-party file was stored in the repository.
- [Rud62] Theorems 1.7.2 and 2.1.2, and Section 1.8.
  - Checked against a digitized copy of the book's text, whose contents page lists 1.7 "The Pontryagin Duality
    Theorem" (p. 27) and 1.8 "The Bohr Compactification" (p. 30).
  - Theorem 1.7.2 (p. 28) is the Pontryagin duality theorem: every LCA group is the dual group of its dual group.
  - Theorem 2.1.2 (p. 35): the annihilator A of a closed subgroup H, and Γ/A, are the dual groups of G/H and H. This is
    what Lemma 2.5(i) uses to pass from a nontrivial character of X_Γ/H to some γ ∈ Γ \ {0}.
  - 1.8.4 says that almost periodic functions on an LCA group G are the uniform limits of trigonometric polynomials,
    and the restrictions to G of the continuous functions on the Bohr compactification. Rudin states this without
    proof.
  - Independent works cite the same numbers, for example lecture notes on the infinite-dimensional torus ("p. 28,
    Theorem 1.7.2"; "p. 35, Theorem 2.1.2") and arXiv:1105.2657 (Theorem 2.1.2).
  - The Wiley Classics Library edition (1990) cited in the bibliography is a reprint with the same numbering;
    arXiv:1810.10461 cites "[Rud90, Theorem 1.7.2]".
- [Kat] Sections I.7 and VII.5, third edition (2004).
  - The publisher's table of contents for the third edition lists I.7 "Fourier coefficients of linear functionals"
    (p. 37) and VII.5 "Almost-periodic functions and the Bohr compactification" (p. 229).
  - The text of I.7 contains, in 7.1, "Corollary (Uniqueness theorem). If μ̂(n) = 0 for all n, then μ = 0." In 7.4,
    the dual of C(𝕋) is identified with the measures M(𝕋), and their coefficients are called Fourier–Stieltjes
    coefficients.
  - VII.5 defines almost periodic functions on an LCA group and the Bohr compactification, and identifies AP(G) with
    the restrictions of C(G̃).
- [Dur] Section 2.5 and Theorem 2.11.
  - The publisher's table of contents lists 2.5 "The Class N⁺" (p. 25).
  - Theorem 2.11 is Smirnov's theorem: f ∈ N⁺ and f* ∈ L^p imply f ∈ H^p. Independent works cite it as "[Duren,
    Theorem 2.11]", for example Proc. Amer. Math. Soc. (1978), doi:10.1090/s0002-9939-1978-0458178-8, and
    arXiv:2605.30114 ("the Smirnov maximum principle").
  - The paper uses the case f* ∈ L^∞. If the theorem is read for finite p only, this case follows at once: with p = 1,
    f ∈ H¹, so f = P[f*] and |f| ≤ ‖f*‖_∞.
  - Duren's definition of N⁺ is the one used in the paper (convergence of the integrals of log⁺).

### D. Suggestions not adopted
- Audit 1 O4 ([Pre] locator): no stable identifier exists yet. The auditor asks for one "once one exists", and the
  project's papers cite its preprints as "preprint, 2026".
- Audit 1 O5 (section number for Bohr's convolution theorem in [Boh1] or [Bes]): no location was given and none was
  verified. The discrete version is proved in full (Corollary 2.2), and the auditor calls "compare" adequate.
- Audit 2 S3, second half (φ_l in both Proposition 6.1 and Theorem B): no change was proposed. Each φ_l is defined
  locally and plays the same role, f_k = φ_{ν(k)+1}.
- Audit 2 S5: same sentence as audit 1 O1, whose text was used (B1).
- Audit 2 S7 (the coordinator's N231 verdict in `targets/mini-observations/AUDIT.md`): outside the files this
  revision may edit. It is recorded in `STATUS.md` for the coordinator.
- Other chapter-level citations flagged in audit 1 §4 are unchanged, because no location was given: [Gar, Chapters
  I–II], [Gar, Chapter I], [Gar, Chapter II], [Bog, Chapter 10], and [Dur, Chapter 2] for radial limits and outer
  functions.

### E. Build and checks
- Build: fresh copy of `main.tex` in a scratch directory, four passes of
  `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`; all four exit 0.
- Final log: a case-insensitive grep for warning/error/overfull/underfull/undefined/multipl/rerun matches only the
  package-information lines of `infwarerr`, `rerunfilecheck` and `uniquecounter`, and "File `main.out' has not
  changed". So there are no warnings, no overfull or underfull boxes, and no undefined or multiply defined
  references or citations.
- PDF: 16 pages, 512387 bytes, letter paper, PDF 1.5.
  - Title = paper title; Author = "Curated by Paata Ivanisvili"; Creator and Producer empty; no pdfTeX banner in
    the file.
  - The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and the acknowledgment line are unchanged.
    The acknowledgment line is still the only mention of software tools.
- Labels: every `\newlabel` in `main.aux` has the same number as in the revision 0 build; only page fields differ.
- Rendered check of the changed passages: the table (p. 3), §6.1 (p. 10), the proof of Theorem B (p. 11), and §8
  with the new sentence after Question 3 (p. 15).
- `code/checks.py`: rerun as in A2. The output differs from revision 0 only in lines 28, 39, 81 (A2) and 60–62, 66–68
  (B6), and only in labels.
