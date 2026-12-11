# Paper audit 1, version 15 — `paper/reflectionless-products/`

Auditor: paper auditor 1 (v15). Audited: commit b5db91a2, `main.tex` md5 c90695567c25a9e0cbcb30cdda9c23fc, `main.pdf` md5
9e5a97eafdb97207717e6aaae3f87822 (148 pp.), against v14 FINAL (commit 29f16c3b; `git diff 29f16c3b b5db91a2 -- paper/reflectionless-products/main.tex`,
saved as `code_audit1_v15/diff.txt`). Record used: `targets/reflectionless-products/constructor_Q.md` (0c15cdbe…), `audit_hostile_Q.md` (c1aa4625…, fixes F1–F5),
`blind_reconstruction_Q.md` (10a37ead…), the coordinator's verdict "seventeenth pass" at the end of `AUDIT.md` (5b45d495…); all md5s agree with STATUS.
`AUDIT_paper_2_v15.md` was not opened. No git write command was run. Time box 20 min.

## Verdict: PASS WITH FIXES

One required fix, a one-clause wording fix in a †-marked remark (Remark 22.5(b)); one optional fix. No mathematical error was found in Section 22, the abstract keeps
every claim of v14, there is no overclaim, the formalities are unchanged and the build is clean and reproduces the committed PDF byte for byte.

## 1. Build (fresh directory, four passes)

`/tmp/refl_v15_audit1_2473423/`, source = `git show b5db91a2:paper/reflectionless-products/main.tex`; four passes of
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`, all exit 0.
Log: 0 lines starting with `!`, 0 warnings (other than the package name `infwarerr`), 0 Overfull/Underfull, 0 undefined or multiply defined references; `pdftotext`: 0 `??`.
`pdfinfo`: 148 pages, Author "Curated by Paata Ivanisvili". **md5 of the rebuilt PDF = 9e5a97eafdb97207717e6aaae3f87822 = committed `main.pdf`.**
Numbering in the PDF: Section 22 "A variational characterization and rigidity" (p. 132), Lemmas 22.1–22.3, Theorem 22.4, Remark 22.5 (†), Lemma 22.6, Corollary 22.7,
Remark 22.8 (†), Corollary 22.9; Section 23 "Open problems and mixed configurations" (p. 136). This matches the STATUS map and the task.

## 2. Formalities

Title (`\title`, `pdftitle`), `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}` and the acknowledgment sentence are
byte-identical to v14 (grep against `git show 29f16c3b`); the prescribed acknowledgment sentence occurs exactly once, as the only content of `\subsection*{Acknowledgments}`.
No URL other than doi.org, no e-mail address, no company or model name except that sentence. The internal identifier N060 is not in the paper.

## 3. Abstract (v14 → v15)

Word diff: exactly three deletions and one added sentence.
- Deleted "that comes from the convexity of an interaction energy along monotone transport," and "for $\sigma$-harmonic measures" in the sentence on the methods of
  earlier versions. These describe methods, not results; the sentence stays true ("a maximum principle and a Martin representation on a half-line"). No claim lost.
- Deleted ", and they show that the local integrability condition holds away from the hyperplanes at which weighted hyperplanes accumulate". This is implied by the
  stronger claim kept later in the abstract ("every reflectionless product measure satisfies the local integrability condition"; Corollary 21.7). No claim lost or distorted.
- Added: "For $\nu$ with restricted growth, $m_{d-1}\otimes\nu$ is reflectionless if and only if $\nu$ has a minimality property on windows, and two reflectionless
  product measures with the same hyperplanes that agree outside a parallel slab coincide unless one is a weighted hyperplane." It is correct: Theorems A and 22.4 give
  the first part (for $\nu=0$ all conditions hold trivially, so dropping "$\nu\ne0$" is harmless), and Corollary 22.9 gives the second, with audit fix F5 ("same hyperplanes",
  "parallel slab") respected. The exceptional case "one is a weighted hyperplane" is the exact exception of Corollary 22.9.
- "We do not give such a description, and the problem remains open" is kept. Page 1 has no overfull box.

## 4. Section 22, checked line by line against the record

- **Introduction to Section 22.** $U^{(c)}_\Omega$ and $\cJ^{(c)}_\Omega$ agree with $U_\Omega$ and $\cJ_\Omega$ of Section 19 (l. 3702–3706) when $c$ is the constant of
  Proposition WI; $V_\beta(z)=-|z|^{1-\beta}/(1-\beta)$ (l. 3676), so $V_\beta'=-k$ and $V_\beta(0)=0$, as used. The list of results used is accurate except that it omits
  the proof of Lemma 19.1 (`lem:goodwindow`)(a), which the proof of Lemma 22.1(a) cites (unmarked, so the claim "none of these carries a marker" stays true; optional fix O1).
  Theorem IP* is used only through its unmarked first sentence ("in the form used" is correct).
- **Lemma 22.1** (constructor's Lemma Q.0; blind P1, P2). The proof includes the domination near $a$ and $b$ required by audit fix F2. I checked: $|\kappa|\le2$ on the bounded
  part away from $(a-1,b+1)$; $(a-\tau)^{-\beta}+1$ near $a$ (integrable by finite upper density); $\beta|t|(|\tau|/2)^{-1-\beta}$ for $|\tau|\ge R$ (mean value theorem, since
  $|t|\le|\tau|/2$); monotonicity from $k$ decreasing on each half-line, with strictness iff $\nu(\R\setminus[a,b])>0$.
- **Lemma 22.2** (Lemma Q.1; blind P3). The signs agree with `eq:WOmega`, `eq:Gamma` (l. 494–498) and with the definition of $k$-reflectionless (l. 121). The
  constants subtracted in $W^\Omega$ cancel because $\int g\dd\nu=0$, and $k$ odd gives $\int_\Omega gW^\Omega\dd\nu=-E$. The far-field domination is `eq:farbound`
  (l. 834, Section 3, an inequality) with the variables exchanged, as audit fix F1 requires.
- **Lemma 22.3** (Lemma Q.2). For $|\eps|<\eps_0$ the map $T_\eps$ is admissible for both signs; the bound $|k(z+\eps h)h|\le2^\beta L|z|^{1-\beta}$ holds; the derivative
  is $c\int g\dd\nu-\Gamma_\Omega(g)$.
- **Theorem 22.4** (Theorem Q; blind R1). (b)⇒(a) and (c)⇒(a) are correct. For (a)⇒(b),(c): Proposition WI for good windows and Theorem windowmin within its standing
  hypotheses, plus the trivial case $\nu(\Omega)=0$. Single atom: I recomputed $W^\Omega\equiv c_0=wk(p)\one_{\{|p|>1\}}$ and $\cJ^{(c)}_\Omega(T)=w[(c-c_0)T(p)+c_0a]$.
  Uniqueness and equality of the constants follow through one test function with $\int g\dd\nu>0$. $\nu\ne0$ is assumed. Everything agrees with the verdict
  (single atoms included; only the uniqueness of the minimizer needs "not a single atom").
- **Sentence after Theorem 22.4** (†, audit only) and **Remark 22.5** (†). (a) has the quantifier "there are good windows" of F3. (c): I recomputed the energy change of the
  split atom, $\frac{w^2}{4}V_\beta(2h)+\frac w2[\Phi(p+h)+\Phi(p-h)-2\Phi(p)]$; it is correct. In (b), see required fix R1.
- **Lemma 22.6** (†; Lemma Q.7). I checked: $a_n=(\beta)_n/n!\in(0,1]$; the tail bound $2|\sigma|([a,b])\rho^{N+1}/t$ for $t\ge2\rho$; the limit $-(-1)^Na_NM_N$ at $-\infty$.
- **Corollary 22.7** (Corollary Q; blind R2). F4 is applied: "$\nu\ne0$ not a single atom" in the statement; the exceptional case is "both are $0$ or single atoms"; $\nu\ne0$ is
  needed ($0$ versus $\delta_0$). The proof is correct step by step, including that $\Omega_1\subset D$ is good for $\nu'$, the formula
  $W^{\Omega_1}_\nu-W^{\Omega_1}_{\nu'}=F_\sigma-C(\sigma)$, the Lindelöf cover, $c-c'=-C(\sigma)$ from $t_n\to\infty$, and the contradiction from Lemma 22.6. It uses neither
  Theorem windowmin nor an equality of masses or constants, and the example $\delta_{\pm0.1}$ is correct.
- **Remark 22.8** (†; the blind's route). It agrees with `blind_reconstruction_Q.md` (analyticity of $G$, $\gamma=0$, vanishing moments).
- **Corollary 22.9** (blind R3, with F5). It is correct: the reduction by $O$ with $\langle O^{-1}(y,b),n\rangle=b$; $R'=|t_0|+R+1$ handles $R=0$ ("enlarged if necessary");
  the case $\nu=0$ via Theorem F; the case $\nu=w\delta_p$ gives "the other one is $0$ or a weighted hyperplane parallel to $L$" (also when $|p|>R'$). $\{L+pn\}_{p\in\R}$ is
  the set of all hyperplanes parallel to $L$. The necessity paragraph and the "determined by its restriction" sentence are correct.

**Markers.** † appears exactly on the product-measure sentence after Theorem 22.4, Remark 22.5, Lemma 22.6 and Remark 22.8. Lemmas 22.1–22.3, Theorem 22.4 and
Corollaries 22.7 and 22.9 are unmarked, and each of them was confirmed by both checks (audit VALID or VALID WITH FIXES; blind P1–P3, R1–R3). Corollary 22.7 has no
marker although its written proof uses the †-marked Lemma 22.6. This is explained in §1.13 and is consistent with the record: the audit checked that proof including
Lemma Q.7, and the blind proved the corollary without it. No ‡.

## 5. §1, §1.13 and the open problems

- **§1.10 (new paragraph).** It is accurate; "if one of them is nonzero and not a single atom" matches F4, and "they do not describe them explicitly; a full description
  remains open" is kept.
- **§1.12 Scope** ("this is not an explicit description") and the **Organization** sentence are accurate.
- **§1.13.** "seventeen passes" and "tenth to seventeenth" are updated. The "Results added in version 15" paragraph agrees with the record:
  - The audit found no fatal, serious or moderate error; its fixes are "references, quantifiers and wording" (`audit_hostile_Q.md` l. 9–10); F1–F5 are listed correctly.
  - The audit's numerics are for Lemmas Q.1, Q.2 and Q.7, marked [numerical].
  - The blind's packet was paper v14 plus `constructor_N`/`blind_reconstruction_N`, the fourteenth pass (`AUDIT.md` l. 506); the blind reports that it did not open them.
  - The blind's black boxes listed in the paper equal its list.
  - The blind's two observations (single atoms; $\nu\ne0$) are reported correctly.
  - Corollary 22.9 follows the blind; the other items are two-pass or † as stated.
- **Markers paragraph.** It now covers Sections 11–22 and versions 4–15.
- **Section 23, first paragraph.** It says that a characterization and a rigidity statement hold, that an explicit description, even on $\R$, remains open, and that "our
  answer to the problem of [JNRT] is partial". This is no overclaim and is consistent with N060 PARTIAL. The phrasing "with $\nu\ne0$ of restricted growth" matches Theorem 22.4.

## Required fix

**R1 (Remark 22.5(b)).** The case $g(a)=g(b)=0$ satisfies $g(a)\ge0\ge g(b)$, but the previous sentence of the remark correctly says that both signs of $\eps$ are
admissible there. So "only $\eps\ge0$ is admissible" is literally false in that case. Replace (the old string occurs exactly once):

old: `If $g(a)\ge0\ge g(b)$, only`

new: `If $g(a)\ge0\ge g(b)$ and $g(a)\ne g(b)$, only`

## Optional fix

**O1 (introduction of Section 22, list of results used).** The proof of Lemma 22.1(a) uses the proof of Lemma 19.1 (`lem:goodwindow`)(a), which the list omits. Replace
(the old string occurs exactly once):

old: `From the earlier sections we use the definitions of \S\ref{subsec:defs}, Lemma~\ref{lem:local}(b), the bound`

new: `From the earlier sections we use the definitions of \S\ref{subsec:defs}, the proof of Lemma~\ref{lem:goodwindow}(a), Lemma~\ref{lem:local}(b), the bound`

Test: with R1 and O1 applied (each old string replaced once), four passes in a fresh `/tmp` directory with the same command give 0 errors, 0 warnings, 0 bad boxes,
0 undefined references, 0 `??`, 148 pages. The coordinator should rebuild after applying the fixes.

## Confirmation of revision 1

Checked: commit c450f155; `main.tex` md5 ce0d3c53e5850bbda567d054a64f8dc4 and `main.pdf` md5 07da709cf5c6f7fc459b4a1d89f50ae3 (as committed and as in the working tree).
The other auditor's report was not opened. No git write command was run.

**Verdict: PASS.**

- **Diff b5db91a2 → c450f155 of `main.tex`.** It has 3 hunks and 3 lines changed (numstat 3/3), exactly the three announced replacements:
  1. **Remark 22.5(b).** "If $g(a)\ge0\ge g(b)$ and $g(a)>g(b)$, only $\eps\ge0$ is admissible". Given $g(a)\ge0\ge g(b)$, the condition $g(a)>g(b)$ is equivalent to
     $g(a)\ne g(b)$, so this is my fix R1 in equivalent wording. The case $g(a)=g(b)=0$, in which both signs are admissible, is now excluded. Correct.
  2. **Proof of Corollary 22.7.** "$\Gamma^\nu_{\Omega_1}(g)=c\int_{\Omega_1}g\dd\nu$ and $\Gamma^{\nu'}_{\Omega_1}(g)=c'\int_{\Omega_1}g\dd\nu$". This is the window
     identity \eqref{eq:WIdentity} on $\Omega_1$, for $g$ Lipschitz on $[a_1,b_1]$, which need not vanish outside $\Omega_1$. The second integral may be taken against
     $\nu$ since $\nu|_{\Omega_1}=\nu'|_{\Omega_1}$. The rest of the proof (subtracting the two identities, so $\int_{\Omega_1}gh\dd\nu=0$) is unchanged and consistent. Correct.
  3. **Section 23, first paragraph.** "now hold: \onepass\ by Theorems~\ref{thm:A} and~\ref{thm:varchar}, $m_{d-1}\otimes\nu$ …". The characterization of the
     reflectionless product measures is the statement marked † after Theorem 22.4 (audit only), so this marker agrees with the convention for passages of other
     sections added in version 15. The rigidity clause that follows is attributed to Corollary 22.7, which carries no marker. Correct.
- My optional fix O1 was not adopted. That is acceptable: Lemma 19.1 is unmarked and the proof of Lemma 22.1(a) names it explicitly.
- **Build.** Fresh `/tmp/refl_v15r1_audit1_2475553/`, source `git show c450f155:paper/reflectionless-products/main.tex`, four passes of
  `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`, all exit 0.
  - Log: 0 errors, 0 warnings (other than the package name `infwarerr`), 0 Overfull/Underfull, 0 undefined or multiply defined references.
  - `pdftotext`: 0 `??`; both changed passages render as expected ("(†) by Theorems A and 22.4", "and g(a) > g(b), only ε ≥ 0 is admissible").
  - `pdfinfo`: 148 pages, Author "Curated by Paata Ivanisvili".
  - **md5 of the rebuilt PDF = 07da709cf5c6f7fc459b4a1d89f50ae3 = committed `main.pdf`.**
- **Formalities.** No other line of `main.tex` changed, so the title, author line, `pdfauthor` and acknowledgment remain as confirmed above.
