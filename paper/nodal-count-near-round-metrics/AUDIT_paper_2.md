Curated by Paata Ivanisvili

# Paper audit 2 — `paper/nodal-count-near-round-metrics/main.tex`

"Eigenfunctions with few nodal domains for generic metrics close to the round sphere", draft 1, 25 pages. Problem N092.

- md5 of `main.tex` at the start (06:10 PT) and at the end: `a77b6c234999fbcabdb24e6df5b2b2c0`. `main.pdf`: `1d52507bc8a99e9e3fa15b41c830f26f`.
- Version of this report: final, 06:39 PT (first version 06:38 PT), Tuesday 22 December 2026. The references to formulas in four places of this report were corrected at 06:59 PT; nothing else changed.
- The report of the first paper audit was not opened.
- Files in `code_audit2/`: `fixes.diff` (six repairs, tested), `checks.py`, `checks.txt` (own numerical and symbolic checks; evidence only).

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 6 (credit and wording; no statement and no argument changes).

I read every line and derived every step again. All proofs in the paper are complete and correct, also the parts that were written or combined for the paper and that the two checks of the result do not cover (Section 3 below).

## 2. Statement by statement

"Correct" means: all hypotheses are there, the proof is complete, and I obtained the same exponents and constants.

| Statement | Result | Main points recomputed |
|---|---|---|
| Theorem 1, Theorem 2 | correct | Section 9.2: $\eta\le\delta/8$, $\delta_2\le3\delta/4$, $\eta_{\mathcal G}-2\eta-\delta_1\ge1-\frac{3\delta}8-\frac\delta4$; covering argument with $e^{2tf}g_{\varepsilon'}=g_{\varepsilon'+t}$ |
| Corollary 3 | correct | $N\le D-1$ by Euler's formula; two residual sets in the open set $\operatorname{int}(\mathcal U\cap\mathcal W)$ |
| Corollary 4 | correct | independence of $X_0$ and $\mathsf Z_0$; Fubini; measurability by Lemma 8.1 |
| Theorem 5 | correct | uses [Iv, Lemmas 8.1(b), 8.5, 8.6]; I compared the statements and derived Lemma 8.6 again |
| Theorem 6 | correct | Proposition 6.3 with $\delta_1=\delta/4$ |
| Theorem 7 | correct | Sections 8.1, 8.3 |
| Theorems A, B, Lemma 2.1, (2.5)–(2.9) | correct | see Section 4 for A, B; (2.7), (2.9) also symbolically |
| Lemmas 3.1, 3.2 | correct | $\{\lvert\xi\rvert,w\}=R_0-B_j$; the sign of the bracket term in $\mathfrak q_g$, used for (3.3) |
| Lemmas 3.3, 3.4 | correct | total Liouville mass $8\pi^2$, $\lvert\Omega\rvert=\sigma$, period $2\pi/\lvert B'\rvert$, density $\lvert B'\rvert/(4\pi^2\lvert\partial_\tau b\rvert)$; both formulas also numerically |
| Proposition 4.1 | correct | $K-\ell-1=3\ell+1$; Hessian of $H+\frac12H^2$ with determinant $-B''$; period $2\pi/m$; dilation to $\{p_g=1\}$ |
| Proposition 4.2, Lemma 4.3 | correct | see Section 3 |
| Lemma 4.4 | correct | (4.9) and compactness |
| Propositions 5.1, 5.2, Lemma 5.3 | correct | see Section 3 |
| Lemmas 6.1, 6.2, Proposition 6.3 | correct | see Section 3 |
| Lemma 7.1 | correct | also with random data |
| Lemma 7.2 | correct | factor $8\lambda$ from $\frac12g_0\le g\le2g_0$; $\sigma(\Omega)\ge\frac\pi{4\lambda}\ge\frac1{2\lambda}$; the case $\sigma(\Omega)>2\pi$ is trivial for $\lambda\ge1$ |
| Lemma 7.3 | correct | exact forms on discs; $(\frac hi\partial-\partial S)w_j=O(h)$; Rellich; $\lvert A_j\rvert^2=d_j$; $W^{2,p}$ estimates with $p=2$, then $p=4$ |
| Proposition 7.4 | correct | $C_0=2$ |
| Lemma 8.1 | correct | known, see issue 2 |
| Lemma 9.1 | correct | (c) also numerically |
| Remarks 10.1–10.4 | correct | see Section 3 |

## 3. Statements that the checks of the result do not cover, or cover in another form

1. **Proposition 5.1 (gluing, smooth case): proof complete and correct.** Step 1: the path from $\Theta|_W$ to the identity exists (rescaling to the linear part on a ball, then the connected group of linear symplectic maps); $\frac d{d\nu}(F^{-1}\mathrm{Op}(b)F)=F^{-1}\frac ih[\mathrm{Op}(a_\nu),\mathrm{Op}(b)]F$ agrees with (2.7), so symbols are transported without a term of order $h$. Step 2: for an operator $A$ on the sphere the two pull-backs differ by $O(h^2)$, so the transition operator has a principal symbol that is constant up to $O(h)$. Step 3: the balls are convex and have their centres in the convex set $\mathbb R^2\times\mathcal O'$, so the projection onto this set maps each ball into itself, the union is contractible, and the cocycle is trivial up to $O(h)$ (nerve of a cover by convex sets). $\kappa(h)$ may depend on $h$ in any way; each energy window uses one value $h_n$. The correction $(I+hB)^{-1/2}$ adds only $O(h^2)$ to conjugated symbols, so (c) survives. One word is missing about the support of $c_0$ (issue 4).
2. **Proposition 5.2 (one operator for all tori, change of $t$ of size $h$ in the first order term): correct.** Order $h^0$: $P^2(\theta,sY)=s^2$. Order $h$: (5.6) with $\mu_1=2s\,\omega\cdot q-2s^2\nu\langle f\rangle_T$ and $\mathsf c_0=e^{is\nu\beta}$ (also checked symbolically). Seven corrections give the error $O(h^9)$ for $\widehat P-\mu e^{2h\nu f}$ and $O(h^7)$ in (5.1). The number of derivatives used is absolute, so $k$ can be fixed first; $k$ is needed in Section 7 as well (issue 3).
3. **Lemma 6.1 (separation of all quasi-eigenvalues, one $h$ for each window): correct.** Case 1: derivative at least $h$, bad set at most $Ch^6$ in each $Q$. Case 2: $z-z'=O(1)$, $\lvert\omega\cdot(z-z')\rvert\ge c$, and the other terms are $O(h)$ because $\lvert\omega_{\mathbf z}\cdot\alpha_{\mathbf z'}-1\rvert\le C\lvert r-r'\rvert^2\le Ch^2$. The number of bad events: $h^{-4}\cdot h^{-1}\cdot h^6=h$, summable since $h_n=(1+\varsigma)^{-n}$.
4. **Lemma 6.2 and (6.5), (6.6): correct.** $\lVert v-\Pi v\rVert\le3h^{-5}\cdot Ch^7$. The count of unit squares: $2h^{-2}\lvert\mathcal A_{i,Q}\rvert$ summed over $i$ is $W_n\sum\int\alpha_1^2d\rho$, which agrees with Weyl's law. The defect $\eta+\varsigma$ is used once for the number of $\mathbf z$ and twice for those that are not clean: $1-3\eta-3\varsigma$ and $\eta_{\mathcal G}-2\eta-3\varsigma$.
5. **Proposition 4.2 with the exponents of the paper: correct.** $\lVert F\rVert_{C^6}\le C\lVert F\rVert_{C^0}^{3/4}$ since $k-1\ge24$; $z\le C(\lvert\Delta\rvert+z)^{3/2}$ and $z\le C\varepsilon^3$ give $z\le\lvert\Delta\rvert$; slopes $\beta_\varepsilon(r')-\beta_\varepsilon(r)=-B''\Delta_2(1+o(1)+O(\lvert\Delta_2\rvert^{1/2}))$. In Step 4 the function $F_1$ has mean zero for the invariant measure of $\widetilde T$ and is $o(1)$ in $C^{k-1}$, which gives $\int F_1d\mu'=o(1)\lvert\Delta\rvert$.
6. **Lemma 3.2: correct** (derivative of the normal form in $\varepsilon$; the remainder $\{Z_\varepsilon,p_g-p_{g_\varepsilon}\}$ costs one derivative, hence $C^{j+1}$ in the hypothesis). A computation with long geodesics of $e^{2\varepsilon f}g_0$ shows the predicted first order agreement.
7. **Theorem 2(b), Corollaries 3, 4: correct.**
8. **Remark 10.1: correct** (the potential enters $\widehat P$ as a real term of order $h^2$). **Remark 10.2: correct**; the number of points of $C_x\cap\{\bar f=E\}$ is generically a multiple of four, so "eight or more" is the right alternative. **Remark 10.3: correct**, including the first order agreement with ellipsoids (radial function $1+\varepsilon f+O(\varepsilon^2)$) and the Liouville form. **Remark 10.4:** I ran the program again for both examples (one processor, six minutes); the output agrees with the first two blocks of `code/output.txt` in all digits, and the numbers in the text are those of the output.

## 4. Quoted theorems

| Citation | Found in the source |
|---|---|
| Salamon, Theorem 2 | yes. Hypothesis $\ell>2\tau+2+m$; with $\tau=2$, $m=k+1$ this is $\ell>k+7$. (2.3) of the paper implies his (3.6). His (3.7) with $s=k+\frac12$ gives $e^{3/2}$ for $u-\mathrm{id}$ and $e^{7/2}$ for $v\circ u^{-1}$, so the bound $Ce$ in Theorem A is safe |
| Salamon, Theorem 4 | yes; $u\in C^{\ell+1}$, $v\in C^\ell$ with $\ell=7>6$ |
| Hitrik–Sjöstrand, Theorem 2.4, Propositions 2.1, 2.2 | yes |
| Asch–Knauf, Section 2 and Theorem 4.1 | yes; described fairly |
| Kurlberg–Wigman, first proof of Lemma 6.1 | yes, for orthogonal directions |
| Cheng, Theorem 2.5; Gilbarg–Trudinger, Theorem 9.11; Dyatlov–Zworski, E.3; Hörmander 1968 | as used |
| Nazarov–Sodin 2010, Section 6.5 and Theorem 5.7; Sodin's lecture notes, Section 4.3, Question 8; slides of 2020, Question 4 | quotations exact |
| Eswarathasan–Kolokolnikov, Conjecture 42; the manuscript [He] | as described; the text of [He] is at the given address |
| [Iv]: Lemmas 2.1, 7.1, 8.1(b), 8.2, 8.3, 8.5, 8.6, Remark 9.3 | numbers and statements agree |

Bibliographic data: compared with Crossref where a record was found (all items except Salamon, Shnirelman, the lecture notes, the slides, the two preprints and [Iv]); no error found.

## 5. Issues

All are MINOR. Exact old and new texts are in `code_audit2/fixes.diff`; every old text occurs once.

1. **Section 1.5, credit.** The companion paper [Iv] mentions Jung and Zelditch (Ann. Inst. Fourier 70 (2020), 971–1027), who proved that for generic metrics in a class of $S^1$-invariant metrics in dimension three every eigenfunction that is not invariant has exactly two nodal domains. In a paper on generic metrics this must not be missing. Cianci, Judge, Lin and Sutton (IMRN 2024, 2192–2218, Theorem 1.2) have the general version. One sentence and two references are added. The claims of novelty are not affected (dimension at least three, metrics with symmetry, another mechanism).
2. **Section 8.2, credit.** Lemma 8.1 is known for smooth one-parameter families of metrics: Maji–Mukherjee–Saha, Theorem 4.1. The text says only "for a more precise analysis see". New text: "this is contained in [MMS, Theorem 4.1] …; we give a short proof".
3. **Section 4.1.** $k$ must be large enough for Section 7 too (symbols of class $C^{k-2}$ in Step 1 of Lemma 7.3), not only for Section 5.
4. **Proof of Proposition 5.1, Step 3.** $c_0$ must be supported near $\mathbb R^2\times\mathcal O'$, where the sum of the cut-off functions is $1$.
5. **Section 6.1.** The range $s_{\mathbf z}\in[1+C_2h,1+\varsigma-C_2h]$ should be stated where $s_{\mathbf z}$ is chosen; it is used in the next sentences.
6. **Section 1.1.** "an open cone of small potentials": a cone contains large potentials too. New: "an open cone of potentials, which contains arbitrarily small ones".

`fixes.diff` was applied with `patch -p1` to a copy; three runs of `pdflatex` give 25 pages without errors, warnings, undefined references, overfull or underfull boxes. (The two new references change the numbers of the bibliography.)

## 6. Claims, literature, style

- Abstract and introduction claim nothing beyond the theorems. "Generic" always refers to metrics in $\mathcal W$; what remains open (a full neighbourhood of $g_0$; all metrics in an open set; a positive portion with the expected number; Question 8) is stated correctly in Section 1.3.
- Search on 22 December 2026, 06:28–06:32 PT: ten arXiv queries (nodal domains with generic metrics, KAM, invariant tori, perturbations of the sphere; quasimodes and KAM) and one web search. Nothing on the number of nodal domains for generic metrics on the sphere. Issue 1 is the only omission that I found.
- House style: author line and `pdfauthor` as required; one unnumbered acknowledgment subsection with the prescribed sentence; no other mention of tools; no e-mail addresses; no internal vocabulary. All 25 pages looked at; no layout problems. Five displayed equations have numbers that are not used; this is cosmetic.

## 7. What was not checked

The proofs in the companion paper [Iv] other than Lemma 8.6 (they have their own audits), the proofs of the quoted classical theorems, and the statement that the record of [He] was removed from its repository.
