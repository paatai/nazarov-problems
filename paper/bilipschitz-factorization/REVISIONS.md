Curated by Paata Ivanisvili

# Revisions — paper/bilipschitz-factorization (problem N082)

## Revision 1 (2026-12-08)

- **From** revision 0 (commit c57f9973, 14 pp.): `main.tex` md5 57bb93b9808f4afaab1162b701f81289, `main.pdf` md5
  74c974fa5ed82e2c4b7bc7e498464573.
- **To** revision 1 (14 pp.): `main.tex` md5 bb57264343313c659bc6147d7f6b4f2d, `main.pdf` md5
  44f71c04b8b846f7b684dd492b1e0486.
- **Audits addressed.**
  - `AUDIT_paper_1.md` (md5 a8062bf1294a78206fa87f636ff7d018): required fixes R1–R4, optional suggestions O1–O5.
  - `AUDIT_paper_2.md` (md5 338403bb949b1858f88b794bb35af506): required fixes R1–R2, optional suggestions O1–O6.
  - Below, "A1-R3" means paper audit 1, required fix R3, and "A2-O4" means paper audit 2, optional suggestion O4.
- **Line numbers** refer to `main.tex`. Every changed paragraph is a single source line, so the old and new line
  numbers agree, except in the bibliography. There, 6 lines were inserted after old l. 553 and 3 lines before old
  l. 575, so the file grows from 595 to 604 lines.
- **Statements and numbering.** No theorem, proposition, lemma, definition or problem statement was changed. All
  numbers are unchanged: the 48 `\newlabel` entries of the `.aux` file carry the same numbers in the builds of
  revisions 0 and 1. The bibliography grows from 18 to 21 entries ([BN], [Bo], [Na], all for A1-O2).

## Overview

| # | Audit item(s) | Location (old line → new line) | How applied |
|---|---|---|---|
| 1 | A1-R1, with A2-O1 | abstract, l. 51 → l. 51 | A1 text verbatim |
| 2 | A1-R2, with A2-O2 | paragraph after Theorem D, l. 150 → l. 150 | A1 text verbatim |
| 3 | A1-R3, with A1-O2 | §1.5, l. 171 → l. 171; bibliography, new l. 554–559 and 581–583 | R3 text kept; its parenthesis expanded by O2 |
| 4 | A1-R4 | Remark 8.2, l. 509 → l. 509 | A1 text verbatim |
| 5 | A2-R1 | (S6), l. 199 → l. 199 | A2 text verbatim |
| 6 | A2-R2 | §1.2, l. 76 → l. 76 | A2 text verbatim |
| 7 | A1-O1 | abstract, l. 51 → l. 51 | "The first of our two proofs" instead of "The first proof" |
| 8 | A1-O2 | §1.5, l. 171 → l. 171; bibliography | merged into item 3 |
| 9 | A1-O3 | Remark 8.2, l. 509 → l. 509 | own wording (the audit gives no text) |
| 10 | A1-O4 and A2-O4 | proof of Lemma 2.2(a), l. 225 → l. 225 | both merged into one rewritten paragraph |
| 11 | A1-O5 and A2-O3 | Remark 3.3(b), l. 273 → l. 273 | A2-O3 text verbatim |
| 12 | A2-O5 | §9(d), l. 522 → l. 522; new script `code/beltrami_fft_grid.py` | own computation and wording |
| 13 | A2-O6 | `STATUS.md` (description of [NPS, (3.7)]) | applied |

A mechanical check confirmed that the "New" texts of A1-R1, A1-R2, A1-R4, A2-R1, A2-R2 and A2-O3 occur verbatim in
revision 1 and that every "Old" text of the two audits occurs in revision 0. The only "Old" text still present in
revision 1 is that of A2-R2, which is the first sentence of its own "New" text.

## Required fixes

### 1. A1-R1 (merged with A2-O1): abstract, l. 51 → l. 51

Old:
```latex
(the phase of the Beltrami coefficient is forced, and its amplitude is constrained only by a linear condition)
```
New:
```latex
(they are parametrized by a complex amplitude subject to a pointwise bound and a linear condition)
```
- This is the A1 text, verbatim.
- A2-O1 targets the same parenthesis. Its two points are covered by the A1 text:
  - the dilatation bound is the "pointwise bound";
  - the linear condition is linear in the amplitude c, which parametrizes the admissible factorizations (Theorem
    D(ii); §1.4 says "parametrized by an amplitude $c$ subject to a linear constraint").

  The forced-phase clause of A2-O1 is not adopted (see "Suggestions not adopted").

### 2. A1-R2 (merged with A2-O2): paragraph after Theorem D, l. 150 → l. 150

Old:
```latex
So for a fixed $\varphi$ the Beltrami coefficient of every admissible quasiconformal map has the phase $\overline{u_z}/u_z$; only the amplitude $\kappa$ is free, subject to the linear condition (b). The phase depends on $\varphi$ through $u=F/\varphi$.
```
New:
```latex
So for a fixed $\varphi$ the Beltrami coefficient of every admissible quasiconformal map has the form $\kappa\,\overline{u_z}/u_z$, where the amplitude $\kappa$ is complex in general (Remark~\ref{rem:freedom}(a)) and is constrained only by $|\kappa|\le k$ and by condition (b), which is linear in $c$. The factor $\overline{u_z}/u_z$ depends on $\varphi$ through $u=F/\varphi$.
```
- This is the A1 text, verbatim.
- A2-O2 asked for "subject to the dilatation bound (a) and to condition (b), which is linear in $c$". The A1 text
  contains both constraints, since $|\kappa|\le k$ is equivalent to (a) by Theorem D(i)(c), and it uses the same phrase
  "which is linear in $c$".

### 3. A1-R3 (merged with A1-O2): §1.5, l. 171 → l. 171, and the bibliography

Old:
```latex
That solutions of $\operatorname{div}(\varphi^2\nabla u)=0$ give solutions of a Beltrami equation with coefficient $m\,\overline{u_z}/u_z$ is the observation of \cite[proof of Lemma~3.4]{NPS} (see also \cite[subsection ``Quasiconformal change of variables'']{LMNN}), and the representation $u_z=e^sG$ of Lemma~\ref{lem:similarity} is the similarity principle of Bers and Vekua \cite{Ve}; for critical points of solutions of elliptic equations in divergence form in the plane see also \cite{AM}.
```
New:
```latex
That solutions of $\operatorname{div}(\varphi^2\nabla u)=0$ give solutions of a Beltrami equation with coefficient $m\,\overline{u_z}/u_z$ is classical (Bers and Nirenberg \cite{BN}, Bojarski \cite{Bo}; see, e.g., \cite{AM}, where it is used to study critical points of solutions of elliptic equations in divergence form in the plane); it is used in \cite[proof of Lemma~3.4]{NPS} (see also \cite[subsection ``Quasiconformal change of variables'']{LMNN}), and Nazarov, Polterovich and Sodin attribute the idea of reducing to harmonic functions by a quasiconformal homeomorphism to Nadirashvili \cite{Na} (see \cite[p.~4]{NPS}). The representation $u_z=e^sG$ of Lemma~\ref{lem:similarity} is the similarity principle of Bers and Vekua \cite{Ve}.
```
**Deviation from the A1-R3 text.** A1-R3 reads "is classical (see, e.g., \cite{AM}); it is used in \cite[proof of
Lemma~3.4]{NPS} (see also …)". All of its words are kept. The parenthesis after "classical" is expanded by A1-O2 in
three ways:
- Bers–Nirenberg and Bojarski are cited directly.
- The second citation of [AM] ("for critical points … see also \cite{AM}") is merged into the first.
- The clause on Nadirashvili is added.

The last clause of the old sentence became a separate sentence.

The attribution is checked in the NPS source (arXiv:math/0402412v2, p. 4, TeX l. 249–259), under "Reduction to
harmonic functions": "This idea is borrowed from Nadirashvili's paper [N]". The idea in question is that $\{f_\lambda>0\}$
can be transformed into $\{u>0\}$, with $u$ harmonic, by a $K$-quasiconformal homeomorphism.

Bibliography: the following lines were inserted. New l. 554–559 come after [Ast] (old l. 553), so [GM] moves from old
l. 554 to new l. 560. New l. 581–583 come before [NPS], which moves from old l. 575 to new l. 584.
```latex
\bibitem[BN]{BN}
L.~Bers and L.~Nirenberg, \emph{On a representation theorem for linear elliptic systems with discontinuous coefficients and its applications}, Convegno Internazionale sulle Equazioni Lineari alle Derivate Parziali (Trieste, 1954), Edizioni Cremonese, Roma, 1955, 111--140.

\bibitem[Bo]{Bo}
B.~V. Bojarski, \emph{Generalized solutions of a system of differential equations of first order and of elliptic type with discontinuous coefficients}, Mat. Sb. (N.S.) \textbf{43(85)} (1957), no.~4, 451--503 (Russian); English translation: Report~118, Department of Mathematics and Statistics, University of Jyv\"askyl\"a, 2009.
```
```latex
\bibitem[Na]{Na}
N.~S. Nadirashvili, \emph{Metric properties of eigenfunctions of the Laplace operator on manifolds}, Ann. Inst. Fourier (Grenoble) \textbf{41} (1991), no.~1, 259--265. \href{https://doi.org/10.5802/aif.1256}{doi:10.5802/aif.1256}.
```
The bibliographic data were checked as follows. The contents of [BN], [Bo] and [Na] were not accessed.
- [BN]: zbMATH Open, Zbl 0067.32503, and Zbl 0065.32801 for the proceedings volume (Roma, Edizioni Cremonese, 1955).
- [Bo]: the MathSciNet relay record MR0106324 and the Math-Net.ru author page, which give Mat. Sb. (N.S.) 43(85):4
  (1957), 451–503. The English translation is Zbl 1173.35403.
- [Na]: Crossref (doi:10.5802/aif.1256; title, author, volume 41, issue 1, pages 259–265, year 1991). This is the
  paper cited as [N] in NPS.

### 4. A1-R4: Remark 8.2, l. 509 → l. 509

A1 gives l. 508, which is the `\begin{remark}` line; the text of the remark is on l. 509.

Old:
```latex
Suppose moreover that $\lambda_\delta\ge c_0>0$ for all small $\delta$ and all choices of $\gamma$.
```
New:
```latex
Suppose moreover that $\lambda_\delta\ge c_0>0$ for all $N\ge2$, all choices of $\gamma$ and all small $\delta$, with $c_0$ independent of $N$ and $\gamma$.
```
This is the A1 text, verbatim. The same line also carries A1-O3 (item 9).

### 5. A2-R1: (S6), l. 199 → l. 199

Old:
```latex
Mori: a $K$-quasiconformal $h\colon\D\to\D$ with $h(0)=0$ satisfies $\frac1{16}|z_1-z_2|^K\le|h(z_1)-h(z_2)|\le16|z_1-z_2|^{1/K}$ \cite[(3.7)]{NPS}, \cite[Ch.~III]{Ah}.
```
New:
```latex
Mori: a $K$-quasiconformal homeomorphism $h$ of $\D$ onto $\D$ with $h(0)=0$ satisfies $|h(z_1)-h(z_2)|\le16|z_1-z_2|^{1/K}$ \cite[Ch.~III]{Ah}, cf.\ \cite[(3.7)]{NPS}; applied to $h^{-1}$, this gives $|h(z_1)-h(z_2)|\ge16^{-K}|z_1-z_2|^K$.
```
This is the A2 text, verbatim. Mori's theorem is used only in the proof of Proposition 8.1, which applies the upper
bound to $h^{-1}$ and to $h$. That proof is unchanged.

### 6. A2-R2: §1.2, first sentence, l. 76 → l. 76

Old:
```latex
Solutions of \eqref{eq:schr} are real-valued and smooth in $\D$.
```
New:
```latex
Solutions of \eqref{eq:schr} are real-valued and smooth in $\D$. The condition $\|q\|<\eps_0$ is used only in the results quoted from \cite{NPS}, in (BL), (BL$_{\rm NPS}$), (Lip), (C$^1$), Proposition~\ref{prop:lip} and Problems~\ref{prob:bl} and~\ref{prob:lip}; in Definitions~\ref{def:admissible} and~\ref{def:nps} and in \S\S\ref{sec:admissible}--\ref{sec:proofA} it is dropped, and $q$ is any real function in $C^\infty(\D)$ with $\sup_\D|q|<\infty$ (in Theorem~\ref{thm:A}, $q\equiv\lambda$ with any $\lambda\ne0$).
```
This is the A2 text, verbatim. In the PDF it reads "Proposition 8.1 and Problems 1 and 2; in Definitions 1.2 and 1.3
and in §§3–7".

## Optional suggestions adopted

### 7. A1-O1: abstract, l. 51 → l. 51

Old:
```latex
The proof rests on a residue formula
```
New:
```latex
The first of our two proofs rests on a residue formula
```
A1-O1 proposed "The first proof rests on a residue formula". The words "of our two" were added because the abstract
does not otherwise say that there is a second proof.

### 8. A1-O2: §1.5 and bibliography

All three parts are applied:
- Bers–Nirenberg and Bojarski are cited directly;
- the attribution by NPS to Nadirashvili is mentioned (with [Na] cited);
- the two citations of [AM] are merged into one.

The texts are given in item 3.

### 9. A1-O3: Remark 8.2, l. 509 → l. 509

Old:
```latex
and a subsequence converges to a quasiconformal map $\tilde H$ of $\C$ with $|D\tilde H|\le L/c_0$, which equals $g\circ\Phi_b$ in $D(0,4)$, $b=\beta e^{i\gamma}$, with $g$ conformal. Koebe's theorem and the normalization bound $|g'(\Phi_b(0))|$ from below, and Lemma~\ref{lem:distortion} then bounds $|g'(\Phi_b(1))|$ from below.
```
New:
```latex
and a subsequence converges to a quasiconformal map $\tilde H$ of $\C$ with $|D\tilde H|\le L/c_0$, which equals $g\circ\Phi_b$ in $D(0,4)$, $b=\beta e^{i\gamma}$, with $g$ conformal. As in Lemma~\ref{lem:blowup}(b), $\tilde H_{\bar z}=b\nu_N\tilde H_z$ a.e.\ in $\C$, so $\tilde H$ is $K$-quasiconformal on $\C$; together with $\tilde H(0)=0$ and $\max_{|\zeta|=1}|\tilde H(\zeta)|=1$ this gives $\dist(0,\partial\tilde H(D(0,4)))\ge c(K)>0$. Koebe's theorem and the normalization of $\Phi_b$ then bound $|g'(\Phi_b(0))|$ from below, and Lemma~\ref{lem:distortion} bounds $|g'(\Phi_b(1))|$ from below.
```
A1-O3 gives no text ("A few words would make this explicit"), so the wording is our own.
- $K=\frac{1+\beta}{1-\beta}$ is the $K$ of §7.2, and $m(z^*)\overline{P'}/P'=b\nu_N$ there.
- $c(K)$ comes from the quasisymmetry of $K$-quasiconformal maps of $\C$.
- "The normalization of $\Phi_b$" means that $\Phi_b$ is the principal solution, so $|\Phi_b(z)-z|\le C$ by (S3). This
  bounds $\dist(\Phi_b(0),\partial\Phi_b(D(0,4)))$ from above, which is what the Koebe step needs.

### 10. A1-O4 and A2-O4: proof of Lemma 2.2(a), l. 225 → l. 225

Old:
```latex
(a) Fix $p>2$. The series $\sigma_b=\sum_{j\ge0}b^{j+1}(\nu B)^j\nu$ converges in $L^p$ for $|b|<1/\|B\|_p$, and since all terms vanish outside $D(0,R_0)$ it converges in $L^2$ as well. So $b\mapsto\sigma_b$ is a power series with coefficients in $L^2$; letting $p\to2$, it is holomorphic in $|b|<1$, and so is $\partial_z\Phi_b-1=B\sigma_b$ by (S3). The coefficient of $b$ is $B\nu$.
```
New:
```latex
(a) Since $B$ is an isometry of $L^2$ and $|\nu|\le1$, $\|(\nu B)^j\nu\|_2\le\|\nu\|_2$, so the series $\sigma_b=\sum_{j\ge0}b^{j+1}(\nu B)^j\nu$ converges in $L^2$ and $b\mapsto\sigma_b$ is holomorphic from $\{|b|<1\}$ to $L^2$. For each such $b$ and each $p>2$ with $|b|\|B\|_p<1$ the series also converges in $L^p$; since all terms vanish outside $D(0,R_0)$, the two sums agree, so $\sigma_b$ is the function of (S3). By (S3), $\partial_z\Phi_b-1=B\sigma_b$, which is therefore holomorphic in $|b|<1$ as well. The coefficient of $b$ is $B\nu$.
```
**Deviation from the A2-O4 text.** A2-O4 replaces only the third sentence. Inserted verbatim, it would leave the
preceding "Fix $p>2$ … converges in $L^p$ … in $L^2$ as well" in place. The paragraph would then prove convergence in
$L^2$ twice and quantify $p$ twice. Both suggestions are therefore merged into one rewritten paragraph that keeps
A2-O4's content:
- the series converges in $L^2$ for all $|b|<1$ because $\|B\|_{L^2\to L^2}=1$ (A1-O4, A2-O4);
- the $L^p$ sum, for $p>2$ with $|b|\|B\|_p<1$, is used only to identify $\sigma_b$ with the function of (S3) (A1-O4,
  and A2-O4's "agrees with the $L^p$ sum").

### 11. A1-O5 and A2-O3: Remark 3.3(b), l. 273 → l. 273

Old:
```latex
then (a) holds with $k=(k_\varphi+\eps)/(1-\eps)$.
```
New:
```latex
then (a) holds with $k=(k_\varphi+\eps)/(1-\eps)$, which is less than $1$ if $\eps<(1-k_\varphi)/2$.
```
This is the A2-O3 text, verbatim. A1-O5 asks for the same condition.

### 12. A2-O5: §9(d), l. 522 → l. 522, and a new script in `code/`

Old:
```latex
$D(b)$ grows roughly like $|b|\log N$, as the first-order value does.
```
New:
```latex
$D(b)$ grows roughly like $|b|\log N$, as the first-order value does. On $4096^2$ points the values of $D(b)$ in the table change by less than $6\cdot10^{-4}$ for $N\le16$ and by up to $3\cdot10^{-3}$ for $N=32$; on $1024^2$ points they change by up to $6\cdot10^{-2}$ (for $N=32$, $b=0.6$).
```
A2-O5 gives no text, so the wording is our own.

The numbers come from the new script `code/beltrami_fft_grid.py`, whose output is
`code/beltrami_fft_grid_output.txt`. It uses the solver of `beltrami_fft.py` unchanged and computes all 16 entries of
the table on $1024^2$, $2048^2$ and $4096^2$ points. It was run twice (N = 4, 8 and N = 16, 32; 193 s and 194 s).
- Its $2048^2$ values agree with the table and with `beltrami_fft_output.txt` to all printed decimals.
- On $4096^2$ points the entries change by at most 5.1e-4 for N ≤ 16 (the largest change is for N = 4, b = −0.6). For
  N = 32 they change by up to 3.0e-3 (b = 0.3).
- On $1024^2$ points the entries change by up to 6.1e-2 (N = 32, b = 0.6).
- For N = 16 and |b| = 0.6 our values agree with A2's independent solver in every digit A2 printed: −1.28606 and
  1.57920 on $2048^2$ points, −1.28612 and 1.57949 on $4096^2$ points, and −1.29929 on $1024^2$ points for b = 0.6.
- A2 did not check N = 32 on $4096^2$ points. There the third printed decimal is uncertain by up to 3 units (for
  b = 0.3, −0.880 on $2048^2$ points and −0.877 on $4096^2$ points). The new sentence states this.

No table entry was changed; the table is still the $2048^2$ computation that the text describes.

### 13. A2-O6: `STATUS.md`

The description of [NPS, (3.7)] in `STATUS.md` now records that the paper's (S6) states only Mori's upper bound. The
lower bound $16^{-K}|z_1-z_2|^K$ is obtained by applying it to $h^{-1}$, because the $\frac1{16}$ form in NPS holds
only for $K$ near 1 (it fails for $K>5$).

## Suggestions not adopted

- **A2-O1, as worded** ("the phase of the Beltrami coefficient is forced, and, apart from the dilatation bound, …").
  Its forced-phase clause contradicts A1-R1 and Remark 3.3(a), where $\kappa$ is complex and the phase is not forced.
  The A1-R1 text was applied instead, and it covers A2-O1's other two points (item 1).
- **A2-O2, as worded** ("only the amplitude $\kappa$ is free, subject to the dilatation bound (a) and to condition
  (b), which is linear in $c$"). It is superseded by the A1-R2 text, which contains the same constraints and the same
  phrase "which is linear in $c$" (item 2).

All other optional suggestions (A1-O1 to A1-O5, A2-O3 to A2-O6) were adopted. None was skipped for cost.

## Build and code

- **Build.** Four `pdflatex` passes in a fresh directory in /tmp, at `nice -n 10` with `timeout 600`, all exit with 0.
  - The final log has no warnings. The only matches for "warning" or "rerun" are package names.
  - There are no undefined references or citations, no overfull or underfull boxes and no rerun request.
  - The log reports "Output written on main.pdf (14 pages, 447820 bytes)".
  - A second build gives a PDF identical after normalizing /CreationDate, /ModDate and /ID.
- **PDF metadata.** Title "The quasiconformal factorization of Nazarov-Polterovich-Sodin is not uniformly
  bi-Lipschitz"; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; 14 pages.
- **Code.**
  - The four existing scripts were rerun from a copy in /tmp (2 threads, `nice -n 10`, `timeout 600`): residue_formula
    5.5 s, pv_quadrature 42.9 s, exact_models 1.7 s, beltrami_fft 107.2 s.
  - Their outputs are identical to the committed `*_output.txt` except for the runtime lines, so the committed outputs
    were left unchanged.
  - The only change in `code/` is the new `beltrami_fft_grid.py` with its output (item 12).

## Revision 2 (2026-12-09)

- **From** revision 1 (commit cf5e1ae3, 14 pp.): `main.tex` md5 bb57264343313c659bc6147d7f6b4f2d, `main.pdf` md5
  44f71c04b8b846f7b684dd492b1e0486.
- **To** revision 2 (14 pp.): `main.tex` md5 836602fc78c3e1695147a091c2b596ce, `main.pdf` md5
  1090230ae9642ebdea81ae84c86503bf.
- **Confirmation round on revision 1** (section "Confirmation round (revision 1)" of each report):
  - `AUDIT_paper_1.md` (md5 4057b8f98a25edcc9fe8c7f61c1a4533): PASS, no required fix.
  - `AUDIT_paper_2.md` (md5 d5d5e2d89c722679b565aba2c9517e14): FAIL for one problem, with the required fix R3, called
    "A2-R3" below. The $N=32$ entries of $D(b)$ in the §9(d) table were printed to three decimals, but on grids up to
    $8192^2$ points their third decimal changes by up to 3 units, and the convergence is not monotone.
- **Scope.** Revision 2 applies A2-R3 verbatim and changes nothing else in the paper. Two source lines change, l. 522
  and l. 530. `main.tex` still has 604 lines, so the old and new line numbers agree. A mechanical check confirmed that
  each "New" text of A2-R3 occurs exactly once in revision 2 (on l. 530 and l. 522) and that neither "Old" text remains.

### 1. A2-R3: the $N=32$ row of the table in §9(d), l. 530 → l. 530

Old:
```latex
32 & -0.880 & -0.917 & 0.959 & 0.917 & -1.688 & -1.834 & 1.998 & 1.834
```
New:
```latex
32 & -0.88 & -0.917 & 0.96 & 0.917 & -1.69 & -1.834 & 2.00 & 1.834
```
This is the A2 text, verbatim. Only the four $D(b)$ entries change. The first-order columns are exact values of
$\operatorname{Re}(bf'(0))$ and keep three decimals, and so do the rows $N\le16$ (A2: "For $N\le16$ no change is
needed").

| $b$ | old entry | new entry | $2048^2$ | $4096^2$ | $6144^2$ (A1) | $8192^2$ (A2) |
|---|---|---|---|---|---|---|
| $0.3$ | $-0.880$ | $-0.88$ | $-0.87961$ | $-0.87661$ | $-0.87695$ | $-0.87694$ |
| $-0.3$ | $0.959$ | $0.96$ | $0.95929$ | $0.96048$ | $0.96068$ | $0.96073$ |
| $0.6$ | $-1.688$ | $-1.69$ | $-1.68793$ | $-1.68809$ | $-1.68887$ | $-1.68769$ |
| $-0.6$ | $1.998$ | $2.00$ | $1.99801$ | $2.00043$ | $1.99989$ | $2.00006$ |

The $2048^2$ and $4096^2$ values are from `code/beltrami_fft_grid_output.txt`. The $6144^2$ values are from
`AUDIT_paper_1.md` (confirmation round, §(3)), and the $8192^2$ values from `AUDIT_paper_2.md` (confirmation round, §3;
`code_audit2/fft_n32_grid_output.txt`). Rounded to two decimals, each row gives the new entry on all four grids.

### 2. A2-R3: the grid-dependence sentence of §9(d), l. 522 → l. 522

Old:
```latex
and by up to $3\cdot10^{-3}$ for $N=32$;
```
New:
```latex
and by up to $3\cdot10^{-3}$ for $N=32$, so for $N=32$ the table gives $D(b)$ to two decimals;
```
This is the A2 text, verbatim. The rest of the sentence added in revision 1 is kept; it does not mention a number of
decimals. The sentence now reads: "On $4096^2$ points the values of $D(b)$ in the table change by less than
$6\cdot10^{-4}$ for $N\le16$ and by up to $3\cdot10^{-3}$ for $N=32$, so for $N=32$ the table gives $D(b)$ to two
decimals; on $1024^2$ points they change by up to $6\cdot10^{-2}$ (for $N=32$, $b=0.6$)."

No other passage quotes these entries. In `main.tex` and in the text of the PDF, $D(b)$, the word "decimal" and the old
and new values occur only in §9(d): l. 522, the table header (l. 526) and l. 530.

### 3. `code/beltrami_fft_grid.py`: printed rounding

Each output line ended with the $2048^2$ and $4096^2$ values rounded to three decimals, for every $N$ (for example
"3 decimals -0.880 / -0.877" for $N=32$, $b=0.3$). The script now rounds them as the table does: to three decimals for
$N\le16$ and to two for $N=32$. Its docstring says so. Nothing else in the script changed.

Old:
```python
            print(f"N={N:2d} b={b:+.1f}: n=1024 {d1:+.5f}  n=2048 {d2:+.5f}  n=4096 {d4:+.5f}"
                  f"   |D_1024-D_2048| = {abs(d1 - d2):.1e}   |D_4096-D_2048| = {abs(d4 - d2):.1e}"
                  f"   3 decimals {d2:+.3f} / {d4:+.3f}   ({D[N, 4096, b][1]} iterations at n=4096)")
```
New:
```python
            dec = 3 if N <= 16 else 2
            print(f"N={N:2d} b={b:+.1f}: n=1024 {d1:+.5f}  n=2048 {d2:+.5f}  n=4096 {d4:+.5f}"
                  f"   |D_1024-D_2048| = {abs(d1 - d2):.1e}   |D_4096-D_2048| = {abs(d4 - d2):.1e}"
                  f"   {dec} decimals {d2:+.{dec}f} / {d4:+.{dec}f}   ({D[N, 4096, b][1]} iterations at n=4096)")
```
The script was rerun with its two documented commands, and `code/beltrami_fft_grid_output.txt` was replaced. Compared
with the revision 1 output, only the rounding column of the four $N=32$ lines and the two runtime lines differ:

| $b$ ($N=32$) | revision 1 output | revision 2 output |
|---|---|---|
| $0.3$ | `3 decimals -0.880 / -0.877` | `2 decimals -0.88 / -0.88` |
| $-0.3$ | `3 decimals +0.959 / +0.960` | `2 decimals +0.96 / +0.96` |
| $0.6$ | `3 decimals -1.688 / -1.688` | `2 decimals -1.69 / -1.69` |
| $-0.6$ | `3 decimals +1.998 / +2.000` | `2 decimals +2.00 / +2.00` |

Every five-decimal value, iteration count and maximum is unchanged. `beltrami_fft.py`, the script that generates the
table, prints the unrounded $2048^2$ values to four decimals and no rounded table, so it was not changed.

### Build and code (revision 2)

- **Build.** Four `pdflatex` passes in a fresh directory in /tmp, at `nice -n 10` with `timeout 600`, all exit with 0.
  - The final log has no warnings. The only matches for "warning" or "rerun" are package names and the
    `rerunfilecheck` message that `main.out` has not changed.
  - There are no undefined references or citations, no overfull or underfull boxes and no rerun request.
  - The log reports "Output written on main.pdf (14 pages, 447900 bytes)".
  - A second build gives a PDF identical after normalizing /CreationDate, /ModDate and /ID.
  - A rebuild of revision 1 in the same environment is identical to the committed revision 1 `main.pdf` after the same
    normalization.
- **Numbering and layout.** All 48 labels carry the same numbers and pages as in revision 1; the two `.aux` files differ
  only in the position of the line `\bibcite{AIM}{AIM}`. Paragraph (d) grows from 8 to 9 lines, so the references
  break one entry earlier: [AB] now begins p. 14. The paper still has 14 pages.
- **PDF metadata.** Title "The quasiconformal factorization of Nazarov-Polterovich-Sodin is not uniformly
  bi-Lipschitz"; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; 14 pages. The author line (l. 44) and
  the acknowledgment (l. 535) are unchanged.
- **Code.** All five scripts were rerun from a copy of `code/` in /tmp, one at a time, at `nice -n 10`, restricted to two
  CPU cores, each under `timeout 600`. All exit with 0.
  - `residue_formula.py` 5.5 s, `pv_quadrature.py` 40.8 s, `exact_models.py` 1.5 s, `beltrami_fft.py` 69.9 s. Their
    outputs are identical to the committed ones except for the runtime lines, so the committed outputs were left
    unchanged.
  - `beltrami_fft_grid.py 4 8` 174.7 s and `beltrami_fft_grid.py 16 32` 190.0 s. Their combined output replaced the
    committed one (item 3).

## Version 2.1 (23:08 PT, 21 December 2026): the name of the theorem of [LMNN]

Reason: the paper spoke of "the proof of the Landis conjecture in the plane". Logunov, Malinnikova, Nadirashvili and Nazarov proved the weak form for real potentials; the exponential form is false (sheet N097). Places of `main.tex` that differ from version 2:

1. §1, after the quotation from [LM].
   - Old: "for instance in the proof of the Landis conjecture in the plane \cite{LMNN}."
   - New: "for instance in the proof of the weak form of Landis' conjecture for real potentials in the plane \cite{LMNN}."
2. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull boxes, no undefined references. 20 pages, metadata unchanged.
md5: `main.tex` 87a61de3e0df339dd66791d991835510, `main.pdf` 3562a43efac7ce67dd0cebe8ba08a6dc.

## Version 2.2 (20:49 PT, 22 December 2026): what has been proved since about a function φ given before F

1. Preamble, page layout (the text block is a little longer, so that the number of pages stays 20).
   - Old: `\usepackage[margin=1in]{geometry}`
   - New: `\usepackage[margin=1in,bottom=0.9in]{geometry}`
2. Abstract, shortened (it was longer than 1920 characters).
   - Old: `$G$ a polynomial; for $G=1+w+\dots+w^{N-1}$ its value at $w=1$ is $1-H_N$, where $H_N$ is the $N$-th harmonic number. The one-sided statement uses this formula together with a lower bound, uniform in $N$, for the local scale factor of the map at the centre of a blow-up; the lower bound comes from a comparison with an exactly solvable model and a modulus estimate.`
   - New: `$G$ a polynomial. The one-sided statement uses this formula together with a uniform lower bound for the local scale factor of the map at the centre of a blow-up.`
3. Section 1, "What this says about the question", end.
   - Old: `do not show that the double logarithm in \cite[Theorems~1.4 and~3.2]{NPS} is necessary.`
   - New: `do not show that the double logarithm in \cite[Theorems~1.4 and~3.2]{NPS} is necessary. (Added on 22 December 2026: it is not necessary, as has been shown since without a map $h$ \cite{IvA}. If $\varphi$ is given before $F$, then the answer to the question is no; see the note after Problem~\ref{prob:bl}.)`
4. Paragraph after the problem on (BL), (Lip), (C^1).
   - Old: `We do not know whether some amplitude in Theorem~\ref{thm:D} gives maps that are uniformly bi-Lipschitz, or uniformly Lipschitz, on $\half\D$.`
   - New: `We do not know whether some amplitude in Theorem~\ref{thm:D} gives maps that are uniformly Lipschitz on $\half\D$. \emph{Added on 22 December 2026:} no amplitude gives uniformly bi-Lipschitz maps. If $q\not\equiv0$ in $\half\D$, then for every positive solution $\varphi$ and every $L<\infty$ there is a solution $F$ such that $F=\varphi\cdot(U\circ h)$, $U$ harmonic, holds for no homeomorphism $h$ of $\D$ onto a plane domain that is $L$-bi-Lipschitz on $\half\D$ \cite[Part~A]{N082}. So in (BL) the function $\varphi$ itself must be adapted to $F$; then the question is open.`
5. Bibliography, two new entries.
   - Old: `\bibitem[LM]{LM}`
   - New: `\bibitem[Iv]{IvA}
Curated by Paata Ivanisvili, \emph{The sharp local asymmetry bound for Laplace eigenfunctions on smooth surfaces}, companion paper, December 2026.

\bibitem[LM]{LM}`
6. Bibliography, two new entries.
   - Old: `\bibitem[NPS]{NPS}`
   - New: `\bibitem[N082]{N082}
Curated by Paata Ivanisvili, problem sheet N082 (with proofs) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[NPS]{NPS}`

No theorem, proof or number of a statement changed.

md5: `main.tex` e5a8cbc7de9bd6b0c4390576bceb5e7f, `main.pdf` 15bbf5d244c7049abc343c46d8b0b1a0. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. 20 pages.

## Version 2.3 (20:50 PT, 29 December 2026): the question as printed has the answer yes; the paper stays FINAL

1. `main.tex`, line 55 (abstract, last sentence; changed)
   - Old:
```
The question itself remains open, because it allows $h$ and $\varphi$ to depend on $F$; so does the question whether some admissible factorization satisfies the one-sided bound.
```
   - New:
```
The question itself allows $h$ and $\varphi$ to depend on $F$ and was open when this paper was written. It has since been answered: yes, if $\varphi$ is a positive function that need not solve the equation (note in Section~9). For solutions $\varphi$ it is open.
```
2. `main.tex`, line 194 (Section 1, end of the discussion of the question; inserted)
```
Added on 29 December 2026: (Lip) holds, and the question as printed in \cite{NPS} has the answer yes; see the second note there. (BL) and (C$^1$), in which $\varphi$ is a solution, are still open.
```
3. `main.tex`, line 712 (Section 9, before Problem 1; changed)
   - Old:
```
We stress that neither (BL) nor (Lip) is known, and that
```
   - New:
```
We stress that neither (BL) nor (Lip) was known when this paper was written (for (Lip) see the note of 29 December 2026 after Problem~\ref{prob:bl}), and that
```
4. `main.tex`, line 720 (Section 9, after Problem 1; inserted)
```
\emph{Added on 29 December 2026:} the question of \cite{NPS}, in which $\varphi$ is a positive function that may depend on $F$, has the answer yes \cite[Theorem~P]{N082}. There are absolute constants $\eps_2>0$ and $C$ such that for $\|q\|\le\eps_2$ every solution $F\not\equiv0$ of \eqref{eq:schr} is $F=\varphi\cdot(U\circ h)$ with $U$ harmonic in $\D$, a $C^1$ diffeomorphism $h$ of $\D$ onto $\D$, $h(0)=0$, and a continuous positive function $\varphi$, where $\|dh-I\|\le C\|q\|$ and $|\varphi-1|\le C\|q\|$ in $\D$. In particular (Lip) holds. In general this $\varphi$ is not a solution of \eqref{eq:schr}, so (BL) and (C$^1$) are not decided.
```

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `42f13bb5b062ae9a2c8a46e03a410a69`, `main.pdf` md5 `981ddaedf7d633ed4160224d1f5ac591`, 20 pages.
