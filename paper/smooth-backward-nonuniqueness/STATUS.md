Curated by Paata Ivanisvili

# STATUS: "Smooth counterexamples to backward uniqueness for a degenerate evolution equation and for parabolic equations"

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Pages:** 21. **Target:** `targets/smooth-backward-nonuniqueness` (problem N181; F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), Section 5, second paragraph). By-product: Problem 3.4 of J.-L. Lions and B. Malgrange, Math. Scand. 8 (1960), p. 285.
- **md5:** `main.tex` 3e881451cae842d0185bbf903bfd1fdf, `main.pdf` 039761f6ce22728ed6add6d4caec7d3d (22 December 2026, 01:18 PT).
- **Paper audits:** `AUDIT_paper_1.md` (md5 2f6bc51bff44f34c3bdde34c8286497c): ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor. `AUDIT_paper_2.md` (md5 839ee60042adb9bbb344db444ac93801): ACCEPT WITH FIXES, 0 fatal, 1 major (credit), 6 minor. Both audited `main.tex` 4c720432e6a3a5f05c6cca2bc77a2d24 (20 pages) and found every statement and every proof correct as printed.
  Patches: `code_audit1/fixes.diff` eae4b8f321890a9624fac53968c307a1, `code_audit2/fixes.diff` 9af29dcf562e30c959e89a69888053b4, `code_audit2/optional.diff` 288a84a04a1fa0c708a28bc55feabeb5.
- **Compilation:** `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, warnings, undefined references or overfull boxes.
- **Sources used (md5):** `constructor_A.md` 769964ca6d30b30b8730394df3e73fcc (audited; the present file has only an errata section added), `constructor_A2.md` cbceb124242ed976702f5b1aacc2eca1 (audited), `constructor_A3.md` 867da4c60b582789e082f9541bbd2de9 (corrections, and Parts VII, VIII), `explicit_example.md` c6a25791830564c16ebf4a8b781e8f84, `audit_explicit_example.md` 824f6c6ae1d3d4c57aa9d0570757800d,
  `audit_hostile_A.md` 0fb6c017eef2c59bd6ba7133d90ad3d1, `blind_reconstruction_A.md` 3ae285758ca29ffdb7787aa60200c34f.
- The paper relies on no computation; there is no folder `code/`.

## Results
1. **Theorem 1.1.** For every strongly log-convex $M$ (that is, $M_0=1$, $(M_l/l!)$ log-convex) that is not quasi-analytic, and every $\gamma\le\frac14$: compact injective $A\ge0$, $\mathcal G$ of class $C\{M\}$ with (1.2) and $\sup\|D\mathcal G\|\le\gamma$, two $C^\infty$ solutions that agree exactly for $t\ge t_*$. Answer to the question: no.
2. **Corollary 1.2.** Backward uniqueness for all $A$ and all $\mathcal G$ of class $C\{M\}$ if and only if $M$ is quasi-analytic (positive part: companion paper).
3. **Theorem 1.3.** One scalar parabolic equation $u_t=(b\partial_x)^2u+qu$ on the circle, $b=(1+\mathrm i\kappa\sin x)^{-1}$, $q$ small and of class $C\{M\}$ in $t$, with $u\ne0$ everywhere for $t<t_*$ and $u=0$ for $t\ge t_*$. For $q\in C^\infty$ it is elementary (Proposition 2.1).
4. **Theorem 1.4.** Coercive, not necessarily symmetric forms of class $C\{M\}$ in $t$: backward uniqueness in general if and only if $M$ is quasi-analytic (Problem 3.4 of Lions and Malgrange: no for $C^\infty$ and Gevrey forms). New is (ii)⇒(i). The other half is known for most $M$ (Tanabe 1967, if $M_{j+l}\le C^{j+l}M_jM_l$; Kato–Tanabe 1967 for analytic forms).
5. **Theorem 1.5.** Dependence on $A$: (a) uniqueness if $\sum_ke^{-C_1N_k}=\infty$; (b) uniqueness for Lipschitz $\mathcal G$ if there are spectral gaps larger than the Lipschitz constant; (c) failure if there are $\gg\log k$ dimensions in every window $(\varrho^{-k-1},\varrho^{-k}]$.
6. **Remark 7.2** (new in this version, from `code_audit2/optional.diff`). Part (c) applies also to the operator in (1.1) to which the steady Boltzmann equation for hard spheres is reduced near a noncharacteristic equilibrium. (The nonlinearity in (c) is still a constructed one, not the collision operator.)

A complete proof of the negative answer is Section 2 (pp. 5–7); the general classes come later (Sections 3, 4).

## Applied fixes
Audit 1: m1 (credit to Tanabe and to Kato–Tanabe, novelty sentence), m2 (Mandache), m3 (kinetic operator), m4 (Kannai–Raimondo), m5 (pointer to Remark 4.5). Audit 2: M1 (credit to Tanabe, novelty sentence, paragraph before Proposition 5.1), m1 (abstract), m2 (Watanabe), m3 (Eden–Zelik–Kalantarov, status of Theorem 1.5(b)), m4 (Hörmander 2000), m5 (Kannai–Raimondo), m6 (kinetic operator), and the optional remark. No theorem and no proof of the audited version was changed.

**Deviations from the audits**
1. *Kinetic operator* (audit 1, m3; audit 2, m6): both concern the same sentence. The version of `optional.diff` is used, because the remark on the reduced operator is included.
2. *Credit for the positive half of Theorem 1.4* (audit 1, m1a; audit 2, M1a, M1c): the two texts are merged. Tanabe's hypotheses concern resolvents, not forms, so the paper says that the operators of such forms satisfy them. The reference is to his Theorem 3.3 (solutions) instead of Theorem 3.1 (evolution operator); both are right. The last sentence of m1a is covered by the paragraph before Proposition 5.1.
3. *Kannai–Raimondo* (audit 1, m4; audit 2, m5): merged; "if the data do not grow too fast", as in their abstract, instead of "solutions of moderate growth".
4. *Hörmander* (audit 2, m4): "with complex time" instead of "at complex points"; in his article the time variable is complex.
5. *Remark 7.2*: three short explanations were added to the text of `optional.diff`: $\nu_0$ comes from the loss term, the definition of "noncharacteristic", and $\eta>0$.

## State of the checks

**Every statement has at least two independent checks.** Both paper audits derived every statement of the audited version again, line by line. In addition, from the target folder:
- The negative answer (Theorem 1.1 with (1.2) only, and for all Gevrey orders $s>1$), and the negative part of Theorem 1.4 for Gevrey forms: `constructor_A.md` (hostile audit) and `blind_reconstruction_A.md` (blind, own proofs).
- The proof in Section 2 (with $f_0=0$): `explicit_example.md`, checked by its finder and by `audit_explicit_example.md`.
- Theorem 1.1 and Corollary 1.2 for general $M$, Theorem 1.4 with Proposition 5.1, Theorem 1.5(a), (b), (c): one hostile audit, and `blind_reconstruction_A2.md` (md5 fbb738bf4147f8b34c88cfa426a25af6: all VALID, own proofs).
- Theorem 1.3 for every class that is not quasi-analytic, with "$u(t,x)\ne0$ for all $x$"; the last sentence of Theorem 1.4 and the inequality after its proof; Remark 2.3(a), (b); the examples after Theorem 1.5: `blind_reconstruction_A3.md` (md5 f66feacb748f2631c41c7f585b8ab611: all VALID, own proof of Theorem 1.3).

The blind reconstructions check the statements, not the proofs printed here. The proofs of Theorem 1.3 for general $M$ (Section 4), of Theorem 1.5(c) (Section 7) and of Remark 4.5, and Proposition 2.2 with $f_0\ne0$, were checked in the form of the paper by the two paper audits.

**Remark 7.2 has two checks:** the second paper auditor, who found it, and the person who merged the fixes. The first auditor has not seen it. The merger read the proof completely and compared the facts that it quotes with the sources: kernel, variables, decomposition into a multiplication and a compact operator, $\dim\mathbb V^\perp=5$ (Zumbrun 2018, Section 2.1), the reduction (Pogan–Zumbrun 2019, (4.3)–(4.5)), "noncharacteristic" (Zumbrun 2018, Corollary 1.6).
The formula for $\nu_0$ is not printed there; it follows from the loss term of the kernel (2.2) in Zumbrun 2018. The auditor had it from memory, so this derivation was done only by the merger. The same holds for the three explanations in item 5 above.

**New sentences on the literature (Subsection 1.3).** Compared with the sources by the merger: Tanabe 1967 (Theorems 3.1, 3.3 and their hypotheses, for coercive forms of class $C\{M\}$), Kato–Tanabe 1967 (Theorems 1, 2), Watanabe 1990, Hörmander 2000, Eden–Zelik–Kalantarov 2013 (arXiv version), Nazarov–Zumbrun, Section 4. Kannai–Raimondo 2013: abstract only. Mandache 1998: read by the first auditor; the merger saw only a description of it in a later article.

**Readings.** Before the audits three readers who saw only the paper read it line by line and found no error or gap in a proof; these readings were arranged by the author of the paper and are not counted above. The repairs after the third reading were read by both paper auditors. The merged version was read once completely by the merger, and by nobody else.

## Deviations from the reports
- Order: elementary example first (Section 2, case $\theta=\frac12$ of Part VI of `constructor_A2.md`), then the general classes. One scalar equation replaces the $2\times2$ system; the reflection $x\mapsto\pi-x$ replaces the translation.
- All classes $C\{M\}$ are obtained from Theorem 1.3 with a function $W$ defined by a positive measure (Lemma 4.4), not from the block construction with analytic cut-offs in Part I of `constructor_A2.md`. $W$ is defined only for $|\arg\tau|<\frac\pi8$, by a bent contour, and the solution is extended by $0$; vertical lines and negative $\tau$ are not needed.
- The two-sided estimate (4.9) has no additive constant; this is what gives "no zeros".
- Section 7 (Theorem 1.5(c)): the Hermite quotients are estimated by Cauchy's formula instead of a Gaussian expectation; the errors of the switching and of the approximate eigenvectors are corrected by one operator $f\otimes\psi$ of rank one; the case of eigenvectors is not treated separately.
- Theorem 1.5(a) is stated only for $\gamma\le\frac14$ (condition (1.2)), so that Theorem 1.3 of Nazarov and Zumbrun applies.
- Not in the paper: the block construction for special $A$ (`constructor_A.md`), Part I and Part III of `constructor_A2.md` (symmetric $D\mathcal G$ for non-injective $A$), Proposition P (mentioned in words in Subsection 1.3), Proposition 6.2 (continuous couplings).

## Corrections demanded by the audits of the target folder (all included)
- Small solutions: $\mathcal G$ changes with $\varepsilon$ (after Theorem 1.1; and Remark 2.3(b)). Credit to Pliś 1961, novelty claim restricted (Subsection 1.3). Conditions (1.1)–(1.4) of Lions and Malgrange verified (after the proof of Theorem 1.4). No claim $D\mathcal G(0)=0$ except in Remark 2.3.
- F1: "every narrow window", with the example $\bigoplus2^{-n}I_{\mathbb R^n}$. F2: $\gamma\le\frac14$ in (a). F3: Tychonoff's function and quasimodes are credited. F4: class $C\{M\}$ defined with bounds for all $z\in\mathbb H$. F5: that remark is not in the paper.
- Optional remarks of `audit_explicit_example.md`: "no zeros" is used; the bounds on the second part of the support and for the product with the cut-off are stated.

## What a referee should check first
1. Lemma 4.4: the descent inequality (4.11) for an arbitrary measure, the uniformity in (4.13), and the step from (4.13) to (4.9) (harmonic function $\log|\mathcal J|$).
2. Lemmas 4.2(b) and 4.3: this is where $\sum M_{l-1}/M_l<\infty$ and the log-convexity of $M_l/l!$ enter.
3. Proposition 4.1: constants in (4.4) that do not depend on $m$ and $t_*$.
4. Section 7: the second part of $f\otimes\psi$ (growth $e^{\mu_k}$ against $\varepsilon_i=\varepsilon_0e^{-3\mu_i}$), and the order of the choices $k_0$, $\varepsilon_0$.
5. Proposition 6.3 and Lemma 6.2 (Theorem 1.5(a)).
6. Remark 7.2: the formula for $\nu_0$ and the form of the reduction.
7. References that could not be consulted: Pliś 1961 (described after Alinhac and Matsumoto). Seen only in part or through other papers: Lyubič 1960, Agmon–Nirenberg 1967, Bardos–Tartar 1973, Kannai–Raimondo 2013 (abstract), Davies 1999, Dencker–Sjöstrand–Zworski 2004. Bibliographic data were checked with Crossref, arXiv, Numdam and zbMATH.

## Open points (stated in Subsection 1.5)
Analytic $\mathcal G$ is not touched; bilinear $\mathcal G=B(x,x)$: uniqueness known only for $\sup|x_i|<1/(48\|B\|)$ (companion paper), open for large solutions. Log-convex $M$ that are not strongly log-convex. The gap between (a) and (c) of Theorem 1.5. Indefinite $A$ with self-adjoint $D\mathcal G$.
