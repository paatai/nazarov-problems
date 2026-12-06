# Revisions — `paper/gef-normality/main.tex`

"Asymptotic normality of linear statistics of random complex zeroes for rough test functions", Curated by Paata Ivanisvili.
Date: 2026-12-06. Status: revisions applied, awaiting confirmation by both auditors.

Reports addressed:
- `AUDIT_paper_1.md`: PASS WITH MINOR REVISIONS. Required items 1–3; optional items 4–9.
- `AUDIT_paper_2.md`: PASS WITH MINOR REVISIONS. Required items 1–2; optional remarks O1–O3.
- `targets/gef-normality/blind_reconstruction_3.md`, §P2.4: item 1 (required), item 2 (optional), item 3 (no change needed).

Conventions:
- Theorem numbers are those of the compiled paper. The mixed cumulant bound is Theorem 1.6, the $L^p$ theorem is Theorem 1.4,
  Lemma 3.4 is `lem:ursell`, and Lemma 3.6 is `lem:integrated`.
- "Old l." refers to the audited `main.tex` (909 lines). "New l." refers to the revised `main.tex` (910 lines).
- No statement of a theorem, proposition, corollary or lemma was changed. Numbering of theorems, lemmas, sections and
  equations is unchanged.

## Files

| file | audited version | revised version |
|---|---|---|
| `main.tex` | 909 lines, md5 `921e95abd7687171b12a868d31942b52` | 910 lines, md5 `025cc9aab9de4b61b1ba08b9df1b79fd` |
| `main.pdf` | 18 pages, md5 `41077884c1dfdcf4713855e53b3ad844` | 18 pages, md5 `754a2fbeb22d4bb97e49931d28f3e8b6` |

Build and checks:
- `latexmk -pdf main.tex` ran three pdflatex passes. The final log has no warnings, no undefined references or citations, and
  no overfull or underfull boxes.
- `latexmk -c` was run afterwards; the folder contains no auxiliary files.
- PDF metadata: author line "Curated by Paata Ivanisvili"; creator and producer fields empty.
- Every changed passage was checked in the `pdftotext` output. Pages 3, 10 and 17 were also inspected as rendered images.
- A word-level diff of the old and new PDF text shows only the changes listed below; all other differences are reflow.

## Required items

### R1. Attribution of the Hölder step (audit 1 item 1; audit 2 item 1; blind reconstruction 3, P2.4 item 1)

*Request.* Old l.154 credited "the Hölder argument of [NS12, Claim 4.4]". That claim only gives
$|s_k(h)|\le C_k\|h\|_\infty^kA(\operatorname{spt}h)$ and contains no Hölder step. Credit the $L^k$ bound to Lemma 3.6 and adjust l.156.
Coordinator's additions: cite [NS12, Claims 4.2 and 4.4] for what they do give, and say that the $L^k$ refinement is what makes
Theorem 1.4(a) work.

*Source check.* In `data/src/P063/main.tex`, l.1164–1316 (arXiv numbering; claims share the theorem counter within §4):
- Claim 4.1: decay of the truncated correlation functions.
- Claim 4.2: $\sup_{z_k}\int_{\mathbb C^{k-1}}|\rho^T_k|<\infty$.
- Claim 4.3: the cumulant expansion.
- Claim 4.4: the proof bounds $|h|^{p_j}$ by $\|h\|_\infty^{p_j}\mathbf 1_G$ and then applies Claim 4.2. There is no Hölder inequality.

*Change.*
- **New l.154** (old l.154), fourth bullet of the method: "Hölder's inequality in a base point (Lemma 3.6) gives the bound in terms of
  $L^k$ norms."
- **New l.156** (old l.156): the sentence "For $g=0$, Theorem 1.6 is a minor variant of [NS12, Claims 4.1–4.4]" is replaced by:

  > For $g=0$, Lemmas 3.4 and 3.5 correspond to [NS12, Claims 4.1 and 4.3], but the last step is different. In [NS12], Claim 4.2
  > bounds the integral of a truncated correlation function over all variables but one, uniformly in the remaining variable, and
  > Claim 4.4 deduces $|\kappa_k(N_\phi)|\le C_k\|\phi\|_\infty^k\,|\operatorname{spt}\phi|$; no Hölder inequality is used. The $L^k$ refinement of
  > Lemma 3.6 is what makes Theorem 1.4(a) work. In its proof, $\phi$ is the truncation of $h(\cdot/R)$ at height $R^{2/p}$, and
  > $\sigma(R,h)$ may be of order $R^{2/p}$. The bound of [NS12, Claim 4.4] then gives only $|\kappa_k(N_\phi)|=O(R^2\sigma(R,h)^k)$, while
  > $o(\sigma(R,h)^k)$ is needed.

  The rest of l.156 now says "a second route" instead of "a second proof" (see R4).

*Justification of the last two sentences.*
- In the proof of Theorem 1.4(a), $\phi_R=h^{\le}(\cdot/R)$ with $T=R^{2/p}$. So $\|\phi_R\|_\infty\le R^{2/p}$ and
  $|\operatorname{spt}\phi_R|\le R^2|\operatorname{spt}h|$.
- The bound of Claim 4.4 is therefore at most $C_k|\operatorname{spt}h|\,R^{2+2k/p}$. This is $O(R^2\sigma^k)$ when $\sigma\asymp R^{2/p}$. It is of
  exactly that order when $h$ is unbounded and continuous off a null set, since then $\|\phi_R\|_\infty=R^{2/p}$.
- The case $\sigma\asymp R^{2/p}$ does occur. The line part $h_0$ of §6 lies in $L^p$ for $p=4/(1+2b)$, because $p<1/b$. Its variance
  satisfies $\sigma(R,h_0)\asymp R^{1/2+b}=R^{2/p}$: the lower bound is in the proof of Lemma 6.4, the upper bound in the proof of
  Lemma 6.5(ii).
- This agrees with blind reconstruction 3, Remark 6.6.

### R2. Lemma 3.4: constants (audit 1 item 2)

*Request.*
- (a) The statement uses one constant $K'_n$ for parts (a) and (b). In the proof, $K'_n$ is the constant of part (a), and (b) needs
  a larger one.
- (b) At old l.467 the bound is stated for $r^*_n(d)$ but derived for $r^*_n(D/(n-1))$. Take $a=d\ge D/(n-1)$, or note that $r^*_n$ is
  non-increasing.

*Own check of the argument.* I re-derived the proof; it is correct apart from the bookkeeping.
- The graph with threshold $D/(n-1)$ is disconnected, so $d=\operatorname{dist}(Y_I,Y_J)\ge D/(n-1)$.
- $\tilde\mu$ has Ursell function $w$, by uniqueness in (2.2); this uses $\Pi(\emptyset)=\{\emptyset\}$, now stated at new l.169. Hence
  $\tilde\mu^T(Y)=0$.
- After telescoping, each term has one factor $\mu-\tilde\mu$. It vanishes unless $B_0$ meets both $I$ and $J$, in which case the
  separation is $d'\ge d$.
- If $r^*_n(d)\le\frac14$, Lemma 3.3 applies to $Y_{B_0}$. Indeed $r^*_{|B_0|}(d')\le r^*_n(d)$, because $C^*$ and $\Delta^*$ are
  non-decreasing in $n$ and $r^*$ is non-increasing in $d$; also $D_{2|B_0|}\le D_{2n}$.
- The majorants are taken over the blocks of a partition of $Y$, so their product is at most $\mathcal N(Y)$ by (3.2). This gives
  $K''_n=D_{2n}\sum_\pi(|\pi|-1)!\,|\pi|\,K^{2|\pi|}$.
- If $r^*_n(d)>\frac14$, then $K^\circ_n<4K^\circ_nr^*_n(d)$.
- $(a-b)_+^2\ge\frac12a^2-b^2$ holds for $a,b\ge0$ (check the cases $a\ge b$ and $a<b$). Hence
  $r^*_n(d)\le2C^*_ne^{(\Delta^*_n)^2/2}e^{-d^2/4}\le2C^*_ne^{(\Delta^*_n)^2/2}e^{-D^2/(4(n-1)^2)}$, which gives $c_n=1/(4(n-1)^2)$.

*Change.* The statement (new l.450–454) is unchanged: one constant $K'_n$ serves both parts. In the proof:
- **New l.458** (old l.457): the constant of part (a) is named $K^\circ_n=\sum_{\pi\in\Pi([n])}(|\pi|-1)!K^{|\pi|}$, and
  $|\mu^T(Y)|\le K^\circ_n\mathcal N(Y)$. For $n=1$ we take $K'_1=K^\circ_1$; then (b) is (a), since $\operatorname{diam}Y=0$.
- **New l.466** (old l.465): the case $r^*_n(d)>\frac14$ now reads $|\mu^T(Y)|\le K^\circ_n\mathcal N(Y)\le4K^\circ_nr^*_n(d)\mathcal N(Y)$.
- **New l.468** (old l.467) now reads:

  > With $a=d$ and $b=\Delta^*_n$ this gives $r^*_n(d)\le2C^*_ne^{(\Delta^*_n)^2/2}e^{-d^2/4}$, and $d\ge D/(n-1)$. Hence (b) holds with
  > $K'_n=2C^*_ne^{(\Delta^*_n)^2/2}\max(K''_n,4K^\circ_n)$. Since $C^*_n\ge1$, we have $K'_n\ge K^\circ_n$, so (a) holds with the same constant.

- Lemma 3.6 (new l.503) uses $K'_n$ from Lemma 3.4(b). It is consistent with the corrected constant and needed no change.

### R3. Notation clashes (audit 1 item 3)

*(a) The symbol $\eta$.*
- *Request:* $\eta$ was an exponent at old l.698 and a cut-off function from old l.700 on.
- **New l.699** (old l.698): "$\sum_kR_k^{-\eta}<\infty$ for every $\eta>0$" is replaced by "every negative power of $R_k$ is summable in $k$".
  The fact is used with the exponents $1$ (Lemma 6.4) and $1-\beta a$ (Lemma 6.5(ii)).
- $\eta$ now denotes only the cut-off of §6 (new l.701 and l.715).
- **New l.843** (old l.842), §7.1: the sketch used a two-dimensional cut-off $\eta_T=\eta(\cdot/T)$ that was not defined there and would
  now read as the one-variable cut-off of §6. It is replaced by $\psi_T=\psi(\cdot/T)$, "with $\psi$ as in Theorem 1.4(c)". That $\psi$ equals
  $1$ on $D(0,\frac12)$, so $\Delta(q\psi_T)$ is $O(1/T)$ and supported where $|x_1|\asymp T$, as the sketch states.

*(b) The constant $c_1$.*
- *Request:* $c_1=1+\int|y|\chi$ (old l.526) was reused for an unrelated constant in Lemma 6.5(i) and in the proof of Theorem 1.5.
- The second constant is renamed $c_5$ at **new l.761, l.813 and l.817** (old l.760, 812, 816).
- $c_1$ now appears only at new l.527, 532 and 560 (Lemma 4.1 and the proof of Theorem 1.1). $c_5$ is not used anywhere else.

### R4. Section 7.1 is a sketch (audit 2 item 2)

*Request.* Retitle §7.1 as a sketch and soften "proves".

*Change.*
- **New l.830** (old l.829), subsection title: "A second route to Theorem 1.1 through sum rules (sketch)".
- **New l.831** (old l.830): "An independent argument proves Theorem 1.1 without mixed configurations. We sketch it." is replaced by
  audit 2's wording: "We sketch an independent argument for Theorem 1.1 that avoids mixed configurations. It is not used elsewhere
  in the paper, and we do not give full details."
- **New l.156**: "Section 7.1 sketches a second route to Theorem 1.1" (was "a second proof").

## Optional items

- **Janson's theorem along sequences** (blind reconstruction 3, P2.4 item 2; audit 1 item 7). *Applied.* **New l.190** adds a
  sentence after the list (MM)/(J): "Janson states (J) for sequences. Since convergence in distribution as $R\to\infty$ means
  convergence along every sequence $R_j\to\infty$, we apply it along an arbitrary such sequence."
- **Audit 1 item 4** (old l.159: [ZG26] proves no central limit theorem). *Applied, with weaker wording than suggested.* **New
  l.159** reads: "...answering the marginal-identity part of a question in [KY26]; their paper contains no central limit theorem.
  The central limit theorem of [KY26, Theorem 4.5] keeps the margin $\varepsilon>0$, and neither paper addresses Q1–Q3." The suggested
  sentence also asserted that the identities combined with [KY26, Theorem 4.5] give a central limit theorem for the zeros of $F$.
  That was not checked here, so it is not asserted.
- **Audit 1 item 5** (Theorem 1.3 repeated itself). *Applied.* **New l.104**: "In particular every compactly supported continuously
  differentiable function $h\not\equiv0$ is normal."
- **Audit 1 item 6** ($\Pi(\emptyset)=\{\emptyset\}$). *Applied.* **New l.169**.
- **Audit 1 item 8** ([NS11, footnote 1] concerns the result, not the argument). *Applied.* **New l.71**: "Nazarov and Sodin noted
  that, by the variance estimate, this result extends to the Sobolev space $W^2_2$ [NS11, footnote 1]". This was checked against
  `data/src/P064/main.tex`, l.318–324.
- **Audit 1 item 9** (publisher names in the bibliography). *Not applied.* Publishers are companies, and the project's writing rule
  forbids company names. Audit 2 (§6) also notes that the omission is consistent with that rule.
- **Audit 2 O1** (explicit constant $c_s$ in Theorem 1.4(c)). *Not applied.* It would add a new computation, the asymptotics of
  $\hat h_s$, which the paper does not contain and the auditors would have to re-check. The statement of Theorem 1.4(c) does not need it.
- **Audit 2 O2** ([NS11, Lemma 4.1] is stated with the full Hölder norm). *Applied.* **New l.147**: "Nazarov and Sodin showed that
  $\|h_H\|_\infty\lesssim R^{-\alpha}$ and $\|\Delta h_L\|_\infty\lesssim R^{2-\alpha}$, with constants proportional to the Hölder norm of $h$; Lemma 4.1
  re-proves these bounds with $[h]_\alpha$ in place of that norm." This was checked against `data/src/P064/main.tex`, l.1053–1089.
- **Audit 2 O3, and both audits' notes on theorem numbering.** These concern `targets/gef-normality/AUDIT.md`, which is outside
  this folder, and were not changed here. Note for the coordinator: AUDIT.md calls the mixed bound "Theorem 1.5" and the $L^p$
  theorem "Theorem 1.3"; in the compiled paper they are Theorem 1.6 and Theorem 1.4.
- **Blind reconstruction 3, P2.4 item 3** (Lemma 3.1 uses [NS12, Theorem 1.3] and hypercontractivity; not a gap). No change.

## Not changed

- Abstract, all statements, the bibliography and the author line.
- All proofs, apart from the constant bookkeeping in Lemma 3.4 and the notation changes in R3.
- The acknowledgment line, which remains the last line of text before the bibliography. A search of `main.tex` finds no other
  company or product name.

## Correction to this log (coordinator, 2026-12-06 06:08 PT)
Audit 1's re-review notes that two statements were reworded without change of content: Theorem 1.3 and Lemma 6.5(i). The earlier sentence
"no statement changed" should be read as "no statement changed in content".

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.
