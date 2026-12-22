Curated by Paata Ivanisvili

# STATUS: "Smooth counterexamples to backward uniqueness for a degenerate evolution equation and for parabolic equations"

Status: draft 1, before the paper audits

- **Pages:** 20. **Target:** `targets/smooth-backward-nonuniqueness` (problem N181; F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), Section 5, second paragraph). By-product: Problem 3.4 of J.-L. Lions and B. Malgrange, Math. Scand. 8 (1960), p. 285.
- **md5:** `main.tex` 4c720432e6a3a5f05c6cca2bc77a2d24, `main.pdf` 39d39eebc0261c3ec21c8654d6d5738a (21 December 2026, 23:25 PT).
- **Compilation:** `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, warnings, undefined references or overfull boxes.
- **Sources used (md5):** `constructor_A.md` 769964ca6d30b30b8730394df3e73fcc (audited; the present file has only an errata section added), `constructor_A2.md` cbceb124242ed976702f5b1aacc2eca1 (audited), `constructor_A3.md` 867da4c60b582789e082f9541bbd2de9 (corrections, and Parts VII, VIII), `explicit_example.md` c6a25791830564c16ebf4a8b781e8f84, `audit_explicit_example.md` 824f6c6ae1d3d4c57aa9d0570757800d,
  `audit_hostile_A.md` 0fb6c017eef2c59bd6ba7133d90ad3d1, `blind_reconstruction_A.md` 3ae285758ca29ffdb7787aa60200c34f.
- The paper relies on no computation; there is no folder `code/`.

## Results
1. **Theorem 1.1.** For every strongly log-convex $M$ (that is, $M_0=1$, $(M_l/l!)$ log-convex) that is not quasi-analytic, and every $\gamma\le\frac14$: compact injective $A\ge0$, $\mathcal G$ of class $C\{M\}$ with (1.2) and $\sup\|D\mathcal G\|\le\gamma$, two $C^\infty$ solutions that agree exactly for $t\ge t_*$. Answer to the question: no.
2. **Corollary 1.2.** Backward uniqueness for all $A$ and all $\mathcal G$ of class $C\{M\}$ if and only if $M$ is quasi-analytic (positive part: companion paper).
3. **Theorem 1.3.** One scalar parabolic equation $u_t=(b\partial_x)^2u+qu$ on the circle, $b=(1+\mathrm i\kappa\sin x)^{-1}$, $q$ small and of class $C\{M\}$ in $t$, with $u\ne0$ everywhere for $t<t_*$ and $u=0$ for $t\ge t_*$. For $q\in C^\infty$ it is elementary (Proposition 2.1).
4. **Theorem 1.4.** Coercive, not necessarily symmetric forms of class $C\{M\}$ in $t$: backward uniqueness in general if and only if $M$ is quasi-analytic (Problem 3.4 of Lions and Malgrange: no for $C^\infty$ and Gevrey forms).
5. **Theorem 1.5.** Dependence on $A$: (a) uniqueness if $\sum_ke^{-C_1N_k}=\infty$; (b) uniqueness for Lipschitz $\mathcal G$ if there are spectral gaps larger than the Lipschitz constant; (c) failure if there are $\gg\log k$ dimensions in every window $(\varrho^{-k-1},\varrho^{-k}]$.

A complete proof of the negative answer is Section 2 (pp. 5–7); the general classes come later (Sections 3, 4).

## State of the checks

**Two or more independent checks**
- The negative answer (Theorem 1.1 with (1.2) only, and for all Gevrey orders $s>1$): `constructor_A.md` (hostile audit) and `blind_reconstruction_A.md` (blind, own proofs). Statements in `blind_statements_A.md`.
- The proof given in Section 2 (Proposition 2.1, Subsections 2.2 and 2.3 with $f_0=0$): `explicit_example.md`, checked by its finder and by `audit_explicit_example.md`, including "$u$ has no zeros". The function $u$ of the paper is the same as there: $U^\sharp(x)=U(\pi-x)$, because $Y(-x)=-\overline{Y(x)}$ and $\zeta$ is even. Its Gevrey order 2 (Remark 4.5) was checked there too, with another proof.
- The negative part of Theorem 1.4 for Gevrey forms (abstract $V$, $H$): audit and blind reconstruction.

**Statements with one hostile audit, given out in `blind_statements_A2.md` (blind reconstruction not finished)**
- Theorem 1.1 and Corollary 1.2 for general $M$ (`constructor_A2.md`, Theorem 5). *The proof in the paper is a different one (through Theorem 1.3).*
- Theorem 1.4 for general $M$, with Proposition 5.1 (Theorem 9 there).
- Theorem 1.5(a), (b), (c) (Theorems 6 and 7 there). *The proof of (c) in Section 7 is a shortened version of the audited one, see below.*

**Parts with one check only** (not covered by `blind_statements_A.md` or `blind_statements_A2.md`; the statements are in `blind_statements_A3.md`)
- Theorem 1.3 for every class that is not quasi-analytic, with "$u(t,x)\ne0$ for all $x$": Proposition 4.1, Lemmas 4.2, 4.3, 4.4 and Subsection 4.5. Checked by the finder only (Parts VII, VIII of `constructor_A3.md`; the $2\times2$ version for Gevrey classes, Theorem 10 of `constructor_A2.md`, passed the hostile audit).
- The last sentence of Theorem 1.4 (the forms (5.5) on the circle) for general $M$, and the inequality after its proof.
- Remark 2.3(a) ($\mathcal G=0$ near the origin) and (b) (one $\mathcal G$, arbitrarily small solutions): found in the hostile audit (its Remarks M1, M2), checked by the author of the paper.
- The examples after Theorem 1.5 other than $\operatorname{diag}(2^{-n})$, $\operatorname{diag}(n^{-a})$ and the kinetic multiplier (these three were audited).
- Remark 4.5: the new short proof through (W1)–(W4).
- Proposition 2.2 with $f_0\ne0$ (needed for Theorem 1.5(c)) was audited as Step 4 of II.3 of `constructor_A2.md`, once.

**Readings of the paper itself.** Three readers who saw only the paper read it line by line. The first version: one reader for Sections 1–5, one for Theorems 1.4, 1.5 and their proofs. The rewritten Introduction and Sections 2–4: a third reader. None of them found an error or a gap in a proof. One sentence of the first Introduction was false as written (it allowed cut-off functions $\zeta$ that are too general) and was corrected; all other remarks concern wording and notation and are included. The readings were arranged by the author of the paper, so they are not counted as checks above;
in particular Theorem 1.3 for general classes stays in the list "one check only". The repairs after the third reading (wording, notation, the explicit choice of $\tau_1$ in Subsection 4.5, the lower bound for $|1+\zeta E|$ before (2.9)) were not read by anybody else.

## Deviations from the reports
- Order: elementary example first (Section 2, case $\theta=\frac12$ of Part VI of `constructor_A2.md`), then the general classes. One scalar equation replaces the $2\times2$ system; the reflection $x\mapsto\pi-x$ replaces the translation.
- All classes $C\{M\}$ are obtained from Theorem 1.3 with a function $W$ defined by a positive measure (Lemma 4.4), not from the block construction with analytic cut-offs in Part I of `constructor_A2.md`. $W$ is defined only for $|\arg\tau|<\frac\pi8$, by a bent contour, and the solution is extended by $0$; vertical lines and negative $\tau$ are not needed.
- The two-sided estimate (4.9) has no additive constant; this is what gives "no zeros".
- Section 7 (Theorem 1.5(c)): the Hermite quotients are estimated by Cauchy's formula instead of a Gaussian expectation; the errors of the switching and of the approximate eigenvectors are corrected by one operator $f\otimes\psi$ of rank one; the case of eigenvectors is not treated separately.
- Theorem 1.5(a) is stated only for $\gamma\le\frac14$ (condition (1.2)), so that Theorem 1.3 of Nazarov and Zumbrun applies.
- Not in the paper: the block construction for special $A$ (`constructor_A.md`), Part I and Part III of `constructor_A2.md` (symmetric $D\mathcal G$ for non-injective $A$), Proposition P (mentioned in words in Subsection 1.3), Proposition 6.2 (continuous couplings).

## Corrections demanded by the audits (all included)
- Small solutions: $\mathcal G$ changes with $\varepsilon$ (after Theorem 1.1; and Remark 2.3(b)). Credit to Pliś 1961, novelty claim restricted (Subsection 1.3). Conditions (1.1)–(1.4) of Lions and Malgrange verified (after the proof of Theorem 1.4). No claim $D\mathcal G(0)=0$ except in Remark 2.3.
- F1: "every narrow window", with the example $\bigoplus2^{-n}I_{\mathbb R^n}$. F2: $\gamma\le\frac14$ in (a). F3: Tychonoff's function and quasimodes are credited. F4: class $C\{M\}$ defined with bounds for all $z\in\mathbb H$. F5: that remark is not in the paper.
- Optional remarks of `audit_explicit_example.md`: "no zeros" is used; the bounds on the second part of the support and for the product with the cut-off are stated.

## What a referee should check first
1. Lemma 4.4: the descent inequality (4.11) for an arbitrary measure, the uniformity in (4.13), and the step from (4.13) to (4.9) (harmonic function $\log|\mathcal J|$).
2. Lemmas 4.2(b) and 4.3: this is where $\sum M_{l-1}/M_l<\infty$ and the log-convexity of $M_l/l!$ enter.
3. Proposition 4.1: constants in (4.4) that do not depend on $m$ and $t_*$.
4. Section 7: the second part of $f\otimes\psi$ (growth $e^{\mu_k}$ against $\varepsilon_i=\varepsilon_0e^{-3\mu_i}$), and the order of the choices $k_0$, $\varepsilon_0$.
5. Proposition 6.3 and Lemma 6.2 (Theorem 1.5(a)).
6. References that could not be consulted: Pliś 1961 (described after Alinhac and Matsumoto). Seen only in part or through other papers: Lyubič 1960, Agmon–Nirenberg 1967, Bardos–Tartar 1973, Kannai–Raimondo 2013 (abstract), Davies 1999, Dencker–Sjöstrand–Zworski 2004. Bibliographic data were checked with Crossref, arXiv, Numdam and zbMATH.

## Open points (stated in Subsection 1.5)
Analytic $\mathcal G$ is not touched; bilinear $\mathcal G=B(x,x)$: uniqueness known only for $\sup|x_i|<1/(48\|B\|)$ (companion paper), open for large solutions. Log-convex $M$ that are not strongly log-convex. The gap between (a) and (c) of Theorem 1.5. Indefinite $A$ with self-adjoint $D\mathcal G$.
