# Paper audit 2: `paper/riesz-max-principle/main.tex` (problem N047)

**Status: PASS WITH FIXES.**
- No mathematical error was found in any theorem, lemma or proposition. Theorem D with the constant 19.2, which the hostile
  audit did not see, holds step by step.
- Eight local text fixes are required:
  - two mathematical precisions, outside the main theorems;
  - two scope fixes in the abstract;
  - two quotation fixes;
  - two presentation fixes.
- The PARTIAL classification is correct and consistent, the novelty claims are hedged, every reference is real and correctly
  cited, and the build is clean.

Auditor: paper auditor 2.
- Independence: `AUDIT_paper_1.md` and `code_audit1/` were not opened. The target-folder files (`AUDIT.md`,
  `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`) were read only after the paper-alone audit (§§2–7 below)
  was complete.
- Audited version: `main.tex` md5 2e8b4739a99a7aaa50421ce0750112ed, `main.pdf` md5 dd28b36a0971e0d237389baede185a2f (16 pp.).
- Numbering is that of the compiled paper, checked in the `.aux` of a /tmp build.

## 1. Required fixes

In the table cells, `\vert` stands for `|`, because of Markdown table syntax. The original strings in `main.tex` use `|`,
and either form gives the same output.

### Mathematical

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| M1 | §8.2, paragraph after the proof of Prop. 8.2, its first two sentences ("Conversely, a positive answer … We have verified neither input.") | The conditional converse uses more than its stated hypotheses. As formulated in §8.1, $(\mathrm C_1)$ only says that *some* nonzero 1-reflectionless measure exists. The sketch needs *every* weak limit of the rescaled counterexample measures at dense balls to be reflectionless; this is what the outline of [EN18, Thm 2.3] would give. It also needs the normalisation of Problem 3 (a line through 0, $\lambda\in[\frac18,\frac12]$). No theorem depends on this paragraph. | Conversely, suppose that the argument of \cite{EN18} outlined in the previous subsection works at $s=1$ in the following form: if $(\mu_n)$ is a counterexample sequence \eqref{eq:cexseq} and $\mu_n(B(x_n,r_n))\ge r_n/2$, then every weak limit of $\nu_n=r_n^{-1}\mu_n(x_n+r_n\,\cdot)$ is $1$-reflectionless; this is stronger than $(\mathrm C_1)$ as stated. Suppose also that every $1$-reflectionless measure in $\R^3$ with linear growth is a multiple of $H^1$ on a line. Then each such limit is $\lambda H^1\vert_L$ with $\frac14\le\lambda\le\frac12$ and $L\cap\overline{B(0,1)}\ne\emptyset$, and after a translation the measures $\nu_n$ violate Problem~\ref{prob:ML1} for large $n$. So a positive answer to Problem~\ref{prob:ML1} would imply $\MP(3,1)$. This is a sketch, not a proof, and we have verified neither input. |
| M2 | Proof of Theorem 3.8, second paragraph | "$\vert a+bv/t\vert>0$ for almost every $v$" needs $(a,b)\ne0$, which is not stated: Cor. 3.6 only gives $\vert a\vert^2+b^2\le1$. | Replace "and $\vert a+bv/t\vert>0$ for almost every $v$." by "and $(a,b)\ne0$ because $e\cdot R^s\mu(x)=\vert R^s\mu(x)\vert>0$, so $\vert a+bv/t\vert>0$ for almost every $v$." |

### Scope

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| S1 | Abstract, item (1) | Drops the hypothesis $2\le m<d$ of Theorem A. For $m=1$ the paper proves only the lower bound $\rho_1(s)$ (Theorem B). The upper-bound route (Cor. 3.6) needs $\int P_1\vert u\vert^{-1}<\infty$, which fails for $m=1$. Numerically $\Theta_1(s)=\rho_1(s)$ (§3 below), but this is not proved. | Replace "(1) For measures with continuous density on an $m$-plane and $m-1\le s<m$," by "(1) For measures with continuous density on an $m$-plane in $\R^d$, where $2\le m<d$, and $m-1\le s<m$," |
| S2 | Abstract, last sentence | The sentence is unconditional, while §8 makes both routes conditional on inputs that are not verified, as the Introduction ("Scope and credit") already says. | Replace "We state the missing lemmas that would settle the case $d=3$." by "We formulate two missing lemmas; together with a compactness step and, for $s=1$, a flatness statement for reflectionless measures, neither of which we have verified, positive answers would settle the case $d=3$." |

### Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | §1.1, quotation of [EN18, Conjecture 1.1] | Inside the verbatim quotation the display is tagged "(f2)"; EN18 prints "(1.1)". | Replace `\qquad\textup{(f2)}` by `\qquad\textup{(1.1)}`, and insert directly after `\end{quote}`: "We refer to this inequality as (f2)." |
| C2 | §1.1, quotation of [Tol26, §4] | "[NToV]" is neither what Tol26 prints ("[90]") nor a key of this paper's bibliography. | Replace "as in [NToV] is the absence" by "as in \cite{NToV14} is the absence". |

### Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | Theorem D, last sentence | "ratio at most $19.2+o(1)$" hides the quantifier. The proof shows that, for a fixed angular profile $f$, the shell ratios converge to the ratio of $\mu$ (at most 19.153); nothing is uniform in $f$. | Replace "Thin spherical shells with a continuous angular profile and a continuous radial profile have ratio at most $19.2+o(1)$ as the thickness tends to $0$." by "For a fixed continuous angular profile $f$, the ratio of a thin spherical shell with angular profile $f$ and a continuous radial profile tends to the ratio of $\mu$ as the thickness tends to $0$; in particular it is less than $19.2$ once the thickness is small enough, depending on $f$." |
| P2 | Paragraph after the proof of Theorem D | "positivity enters only through Step 3" is inaccurate. Step 2 ends with "From now on $f\ge0$", and Step 4 uses $f\ge0$ directly: $\vert R^1\mu(x)\vert\le M/\delta$, and its near and far parts integrate positive majorants against $\mu$. | Replace "positivity enters only through Step~3." by "positivity is used in Steps~3 and~4." |

Optional (not required):
- O1. Proof of Prop. 3.7, first sentence: change "(Lemma 2.2 with $\beta=m$)" to "(Lemma 2.2 with $\beta=m$, applied to $f^\pm\,dz$)".
  Lemma 2.2 is stated for positive measures, and $f$ is signed.
- O2. NToV14 quotation: "[ENV] scheme" is verbatim, since it is NToV14's key for ENV14. "\cite{ENV14} scheme" would match this
  paper's bibliography.
- O3. §8.2, "multiples of $H^s$ on an $s$-plane are reflectionless (see [Tol26, §4])". Tol26 §4 presupposes this (it asks
  whether reflectionless measures are flat) but does not state it. "(by symmetry; see the discussion in [Tol26, §4])" would be
  more exact.

## 2. Mathematics (paper read alone; every proof re-derived by hand)

**§2, preliminaries.**
- Lemma 2.1 holds: $C_K=\max(1,s)2^{s+1}$, the tail bound and the local bound.
- Lemma 2.2 holds. It is a uniform limit of the bounded Lipschitz fields of the truncated kernels $K^{(r)}$, with error
  $2\Lambda\beta(\beta-s)^{-1}r^{\beta-s}$.
- Lemma 2.3 holds, including its last statement: if $\varphi>0$ on $B(0,\varepsilon_0)$, the density of $\nu_\delta$ is
  positive at every point of $\operatorname{supp}\nu$.
- Remark 2.4 holds. Cor. 2.5 and Lemma 2.6 hold (monotonicity, $\rho_m(0+)=1$, $\rho_1\sim2/(\pi(1-s))$,
  $\rho_2\sim1/(2-s)$).

**§3, the off-plane field as a positive-kernel average, and $\rho_m(s)$.**
- Lemma 3.1 holds: $c_{m,\alpha}\int|u|^k(1+|u|^2)^{-(m+\alpha)/2}du=\Gamma(\frac{m+k}2)\Gamma(\frac{\alpha-k}2)/(\Gamma(\frac m2)\Gamma(\frac\alpha2))$
  for $-m<k<\alpha$. The case $k=1$ gives $\rho_m(s)$, and the ratio of the cases $k=-1$ and $k=1$ is $(m-s)/(m-1)$.
- Prop. 3.2, identities (I0)–(I2): Gaussian subordination, then analytic continuation in $\alpha$.
- Thm 3.4: the representation $R^s\mu(x'+tn)=(\int P_tF,\ (n/t)\int P_t(v)\,v\cdot F)$.
- Cor. 3.6 holds: $|e\cdot R^s\mu|\le\Theta_m(s)\sup|F|$. The Cauchy–Schwarz proof that $\Theta=\rho$ for $m\ge2$, $s\ge1$ is
  correct:
  $\int P_1|a+bu|^2/|u|=|a|^2\rho(m-s)/(m-1)+b^2\rho\le\rho$, by oddness of the cross term.
- Prop. 3.7 holds. In the extension case, $c_1t^\alpha\le C_0t^2$ is impossible because $\alpha<2$; the case $s=m-1$ follows
  from harmonicity.
- Thm 3.8 holds: the upper bound, and strictness, since equality would force $|F|=A$ a.e. although $F\to0$. Fix M2 applies
  here.

**§4, sharpness and Theorems A and B.**
- Lemma 4.1: $H$ is 0-homogeneous and $O(m)$-equivariant, with $H(y,0)=-c_F\hat y$ and $H(e_N)=-N_0e_N$.
- Lemma 4.2: log-scale truncation, with Dini's theorem.
- Prop. 4.3: $c_F=N_0/\rho$ comes from the representation formula at height 1 and dominated convergence.
- Theorem A: the supremum is approached and is not attained.
- Theorem B: thickening (Lemma 2.3) of the planar extremals.
- Remark 4.4 follows from the two-dimensional Gauss law.
- Remark 4.5(c) holds: the normal component at height $t$ is about $B(\frac12,\frac s2)f(y_0)t^{1-s}$.

**§5, Theorem C (curvature boost).**
- On $\Sigma$ the sphere field is $-Ax$, by the stabiliser argument and $(y-x)\cdot x=-|y-x|^2/2$.
- The profile is placed at scale $r_0=\varepsilon e^{-1/\varepsilon}$ in the tangent plane at $p$.
- On the support the two fields are orthogonal, so $\sup_{\rm supp}\le(A^2+\lambda^2c_F^2)^{1/2}+o(1)$.
- On the axis near $p$ the normal fields add, so the field there is at least $A+\lambda N_0-o(1)$.
- The choice $\lambda=\rho A/c_F$ gives $(1+\rho^2)^{1/2}$.
- The decimals are right: $(1+\pi^2/4)^{1/2}=1.8620958891\ldots$, so "$1.86209\ldots$" and "$>1.8620$" are correct.

**§6, Theorem D (19.2; checked line by line).**
- Step 1: $n\cdot R^1\mu=-M/(2a)$ for every real $f$.
- Step 2: $\Delta_S(-\log|x-y|)=\frac12$; I recomputed the zonal Laplacian of $-\log(2\sin\frac\vartheta2)$.
  - Bochner's formula on the unit sphere makes $|T|^2$ subharmonic on $\Omega=S\setminus\operatorname{supp}f$.
  - The strong maximum principle and $\emptyset\ne\partial\Omega_0\subset\operatorname{supp}f$ then give
    $\tau=\sup_S|T|=\sup_{\rm supp}|T|$ and $A=(\tau^2+M^2/4)^{1/2}\ge M/2$.
- Step 3: Green's formula, with the logarithmic singularity contributing $-2\pi$, gives
  $\oint T\cdot n=\frac M2|D_\vartheta|-2\pi\mu(D_\vartheta)$.
  - With $r=2\sin\frac\vartheta2$, $1-\cos\vartheta=r^2/2$ and $\sin\vartheta\le r$, this yields (6.1).
  - Every ball meeting $S$ lies in some $B(x_0,2r)$, so $\theta_\mu\le4A$.
- Step 4, case $\delta\ge\frac12$: the bound is $M/\delta\le4A$.
- Step 4, case $\delta<\frac12$: average over the cap $D$, of area $\pi\delta^2$. The identity $|y-x|^2=\delta^2+|x||y-x^*|^2$
  is correct, and $|x|>\frac12$.
  - Near part: $|K(y-x)|\le1/\delta$, and $\langle|y-\cdot|^{-1}\rangle\le2/\delta$ by the bathtub principle with
    $\sigma\{|z-y|<\rho\}=\pi\rho^2$. With (6.1) at $r=2\delta$ the near part is at most $6\tau+3\delta M\le9A$.
  - Far part: the inversion identity, $|x-z|<2\delta$, $|y-x|\ge|y-x^*|/\sqrt2$ and $|y-z|\ge|y-x^*|/2$ give the bound
    $4\sqrt2\,\delta|y-x^*|^{-2}$. The layer-cake integral with (6.1) is at most $\tau/\delta+\frac M2\log\frac1\delta+\frac M4$
    (circles are $\mu$-null). With $\delta\log\frac1\delta\le1/e$ the far part is at most $\sqrt2(5+4/e)A=9.1521A$.
- Total: $(1+9+9.1521)A=19.1521A<19.2A$.
- Thin shells:
  - the density $g_\delta(|x|)f(x/|x|)|x|^{-2}$ is continuous;
  - $R^1\mu_\delta(x)=\int g_\delta(t)t^{-1}R^1\mu(x/t)\,dt\to R^1\mu$ uniformly;
  - each support lies within $\delta$ of the other, so the ratio converges (P1).
- The remark after the proof is right: $\theta_{\mu_\delta}\le\theta_\mu\le4A$ and Thm E(a) give $1+4C_1(3,1)=8246.3<8300$.
  Fix P2 applies to this remark.
- Remark 6.2 holds:
  - $g(R)=\frac1R+\frac{R^2-1}{2R^2}\log\frac{R+1}{R-1}$;
  - $g(6/5)=\frac56+\frac{11}{72}\log11=1.1996784\ldots$;
  - $\max g=1.1996786\ldots$, at the root of $R\tanh R=1$, where $g=R$.

**§7, Theorem E (density form).**
- (a) The Cotlar-type inequality holds with coefficient 1 and $C_1=\frac73 4^s+8\max(1,s)4^{d+1}+(s+1)\max(1,s)2^s$, so
  $C_1(3,1)=2061.33$.
- (b) Lemma 7.1 holds: $\operatorname{div}R^s\mu=-(d-s-1)\int|x-y|^{-s-1}d\mu$, so $c_2=d2^{s+1}/(d-s-1)$ and $c_2(3,1)=12$.
- (c) $C'\le c_2C^*$ and $C^*\le1+C_1C'$.
- (7.2), Lemmas 7.3–7.4 and Prop. 7.5 (with the strict threshold) hold.

**§8.**
- $(\mathrm C_s)$ is correctly labelled conditional.
- (8.1) holds: the six-permutation sum equals $c^2$ for every triple (rechecked numerically in $\mathbb R^3$), and the
  integrals converge absolutely for $\mu\in\mathcal A_d$, $d\ge2$.
- Prop. 8.2 holds: the tent function gives $\mu(B(0,1))\ge\frac18-\frac1{40}=\frac1{10}$, and Lemma 7.1 gives
  $\frac1{10}\le12C^*A$.
- The converse paragraph needs M1.
- §8.3: $\liminf_{s\uparrow2}(2-s)C^*(3,s)\ge1$ follows from Theorem B and $\rho_2\sim1/(2-s)$. Questions 4–6 are posed as
  questions, and the formula in Question 6 is right.

## 3. Independent numerics (`code_audit2/`, single-threaded, evidence only)

- **`audit2_constants.py`** (40-digit mpmath):
  - Every decimal of Table 1, of §1 and of the appendix is a correct round-down, with no exception.
  - $\rho_m(s)$, recomputed by moment quadrature of $P_1$, agrees to 15 digits.
  - $N_0$, computed by quadrature, agrees.
  - For $m=1$, $c_F$ from an independent tail-subtracted quadrature equals $N_0/\rho$ to $4\cdot10^{-12}$ at $s=0.3,0.5$ and
    $10^{-8}$ at $s=0.9$.
  - It also checks the asymptotics of Lemma 2.6 and $C_1(3,1)$, $c_2(3,1)$, $19.152108$, $g(6/5)$ and $\max g$.
- **`audit2_theta.py`**: $\Theta_m(s)=\rho_m(s)$, with the maximum at $(a,b)=(0,1)$, to $10^{-11}$ or better.
  - Proved range: $m=2$, $s\in\{1,1.5,1.9\}$.
  - Outside the proved range: $m=2$, $s\in\{0.5,0.8\}$, and $m=1$, $s\in\{0.3,0.5,0.9\}$.
- **`audit2_curvature_sphere.py`** (closed-form ring fields at $s=1$, via `audit2_ring.py`):
  - Theorem C construction with $A=2\pi$, $\lambda=\pi/2$: the ratio is 1.7233, 1.7952, 1.8297, 1.8429, 1.8494 for
    $\varepsilon=0.2,0.1,0.05,0.03,0.02$, increasing towards 1.86209. The support supremum tends to
    $(A^2+\lambda^2c_F^2)^{1/2}=11.6999$, and the axis value tends to $A+\lambda N_0=21.7863$, as in the proof. Some quadrature
    calls warn about roundoff near the ring singularity; the values are monotone and stable.
  - Theorem D on four axisymmetric densities:
    - the normal component equals $-M/2$ to 8 digits on $S$;
    - $\sup_S=\sup_{\rm supp}$;
    - (6.1) and $\theta_\mu\le4A$ hold;
    - the ratios are 1.00–1.14.
- **`audit2_capA6.py`**: the A.6 cap ratio is 1.05086 (the paper gives 1.051). The A.2 table was reproduced.

## 4. Items beyond the verified list (STATUS.md, items 1–12)

| # | Item | Verdict |
|---|---|---|
| 1 | Theorem D with 19.2 | Proved (§2 above); statement fix P1, remark fix P2 |
| 2 | Cor. 3.6, Cauchy–Schwarz proof of Θ = ρ | Proved; also confirmed numerically |
| 3 | Lemma 2.3 last statement; Remark 2.4 | Proved. EN18 §1 attributes the $C^\infty$ componentwise result for $d-1<s<d$ to ENV14 in every $d$, which (K2) and Remark 2.4 use |
| 4 | Remark 3.9 | Proved (Cor. 3.6 needs $m\ge2$, $s\ge1$, not $s\ge m-1$) |
| 5 | Remark 4.5(c) | Proved |
| 6 | Remark 4.4 | Proved (Gauss's law) |
| 7 | $1+4C_1(3,1)<8300$ | Proved ($\theta_{\mu_\delta}\le\theta_\mu\le4A$, then Thm E(a) and $\delta\to0$); value 8246.33 |
| 8 | Remark 6.2 | Proved; closed form checked |
| 9 | Theorem C, last sentence | Immediate from Thm 3.8 (strict) and $\rho<(1+\rho^2)^{1/2}$ |
| 10 | $\liminf(2-s)C^*\ge1$; Questions 4, 6 | Proved; the questions are labelled as questions |
| 11 | §8.2, converse description | Labelled conditional, but its hypotheses are misstated: fix M1. The flatness remark is faithful: Tol26 §4 gives the Jaye–Nazarov theorem for the Cauchy transform only |
| 12 | A.1 quadrature | Evidence only, and labelled so; consistent with my independent quadrature |

## 5. Scope

- PARTIAL is stated consistently:
  - in the abstract ("We do not settle the open range. Our results are partial");
  - in the Introduction ("Problem 1 remains open; this paper gives partial results only. We do not know whether
    $C^*(3,s)<\infty$ for any $s\in[1,2)$");
  - in the final Summary ("this paper does not settle it");
  - in STATUS.md.
- The only scope defects are S1 and S2, both in the abstract.
- Novelty is hedged throughout:
  - "As far as we can tell, Theorems A, B and C are new";
  - "we did not find the maximum principle on spheres in the literature";
  - Thm E is "known in essence";
  - the Menger identity is "known".
- Every numerical statement in the appendix carries [numerical] or "evidence only", and no proof uses one.

## 6. Citations (sources downloaded to /tmp only)

- **Quotes.** I compared every quote with the compiled source: EN18 (arXiv:1701.04500; Conjecture 1.1, the constants
  sentence, the abstract, both "Melnikov curvature" passages, "this method does not work for $s<d-1$"), Jay17 (Oberwolfach
  Report 34/2017, p. 2124), JNV13 (arXiv:1204.2135, §1, "Proposition 6.8"), NToV14 (arXiv:1212.5229, §1) and Tol26
  (arXiv:2607.16457, §4).
  - All are verbatim, with two exceptions: the "(f2)" tag (C1) and "[NToV]" (C2).
- **Content claims.** Each was checked in its source:
  - (K1)–(K7) against EN18 §§1–4, including Prop. 2.1, Lemma 2.2, Prop. 3.1, §4 and [VE13, Conjecture 7.3];
  - the ingredient list of the proof of EN18 Thm 2.3: [NTV98, Thm 7.1], [JN18, Lemma 8.4], [Vih96, Lemma 2], [NTV03],
    [PT15, Thm 1.1];
  - PT15 Thm 1.1: no nonzero reflectionless measures for $0<s<1$, with no growth hypothesis, so the paper's weaker paraphrase
    is correct;
  - the ENV14 maximum-principle section: componentwise, $C^\infty$ densities;
  - the CS07 Poisson formula: $a=1-2\sigma$, so $1-a=\alpha$ gives exactly $P_t$;
  - Tol26 §4: the definition of reflectionless measures, the Jaye–Nazarov theorem for the Cauchy transform, and the question
    for $2\le n\le d-1$;
  - Farag's abstract: identities of Melnikov type for the kernel $x/|x|^2$ in $\mathbb R^n$.
- **Bibliographic data.** All 16 DOIs resolve on Crossref with matching authors, title, journal, volume, issue and pages.
  - Tol26 also matches its arXiv journal-ref: ICM 2026, Vol. 2: Plenary Lectures, pp. 313–340, doi:10.1137/25M1804054.
  - EN18's series volume 261 (Oper. Theory Adv. Appl.) is confirmed on zbMATH.
  - Jay17 is pp. 2123–2124 of Report 34/2017 (Oberwolfach Rep. 14, no. 3).
  - There is no invented reference.
- **Credit.** The Menger identity is credited to Mel95, MV95 and Far00; ENV14 is credited for the in-plane principle; CS07 is
  credited for $P_t$.

## 7. Hygiene and build

- The author line and the PDF Author field are exactly "Curated by Paata Ivanisvili", with no affiliation, address or email.
- The final acknowledgment is exactly the mandated one-sentence acknowledgment.
- Apart from that sentence, no company or lab name appears in `main.tex`, `STATUS.md`, `code/` or the PDF metadata. The
  Creator and Producer fields are empty.
- `pdflatex`, three passes in /tmp on the audited `main.tex`, gave:
  - no warnings;
  - no undefined or multiply defined references;
  - no overfull or underfull boxes;
  - 16 pages.

## 8. Comparison with the target-folder audits (read after §§2–7)

- **The coordinator's verdict (`AUDIT.md`).**
  - The paper's theorems are the VERIFIED list (sharp planar constant, lower bounds, curvature boost, spheres at $s=1$, the
    density form), with the open problems and known results classified the same way. PARTIAL agrees.
  - Theorem D uses the blind reconstruction's 19.2 argument rather than the constructor's 2121. The hostile audit did not see
    it; I verified it in full.
  - Theorem E uses the blind's constant $C_1(3,1)=2061.33$, not the constructor's 530. I verified the paper's own proof of
    its constant.
- **Hostile audit fixes F1–F10.** All are reflected in the paper:
  - F1: every decimal is rounded down, confirmed at 40 digits.
  - F2: "approached, not attained".
  - F3: continuous $g_\delta$.
  - F4/F5: [numerical] tags; "nothing is proved at a fixed positive thickness".
  - F6: Remark (b) became Question 5.
  - F7: the Menger identity is credited.
  - F8: strict threshold in Prop. 7.5.
  - F9 no longer applies: (I0)–(I2) are proved by subordination and analytic continuation.
  - F10: "This is an inference … So $(\mathrm C_s)$ for $s\ge1$ is conditional".
- **The blind reconstruction.** R1–R6 correspond to Theorems A–E and (8.1). Its strengthenings (Theorems B and C for all
  $0<s<m$, and signed $f$ in Theorem A's upper bound) are what the paper states.
- **New in this audit.** M1, M2, S1, S2, C1, C2, P1 and P2 are not in the earlier audits. Most concern text written after
  them: the abstract, the quotations and the statement of Theorem D. None changes a mathematical conclusion.

## Re-review of revision 1

**Verdict: PASS.** All eight required fixes are correctly applied, the other changes introduce no error, and no further fix is
required.

- **Version.** Revised `main.tex` md5 807c0c3001c0b8861150e3a6298f39e8, `main.pdf` md5 50c9254de1c53559aa8ea8d6282094e8
  (16 pp.).
- **Method.**
  - I compared the revised source word by word with the audited source (my /tmp copy, md5 2e8b4739…).
  - I read `REVISIONS.md`. `AUDIT_paper_1.md` was still not opened.

### Required fixes of this audit

| Fix | Applied | Check |
|---|---|---|
| M1, §8.2 converse | Yes | The paragraph now states the converse "under two further inputs". The first input is the compactness step in the form that the proof of [EN18, Thm 2.3] gives for $0<s<1$: every weak limit of $\nu_n=r_n^{-1}\mu_n(x_n+r_n\,\cdot)$ at balls with $\mu_n(B(x_n,r_n))\ge\frac12r_n$ is 1-reflectionless, and the text says explicitly that this is stronger than $(\mathrm C_1)$ as stated. The second input is flatness. The text then gives $\frac14\le\lambda\le\frac12$, $L\cap\overline{B(0,1)}\ne\emptyset$ and the translation, and ends with "This is a sketch, not a proof, and we have verified neither input." The sketch is correct. The attribution is faithful: EN18's properties (a)–(c) hold for any weak limit. |
| M2, proof of Thm 3.8 | Yes | "$(a,b)\ne0$ because $e\cdot R^s\mu(x)=\vert R^s\mu(x)\vert>0$" is added. The new restriction to points with $R^s\mu(x)\ne0$ loses nothing: at the other points the value is $0<\rho_m(s)A$. The strictness argument is complete. |
| S1, abstract (1) | Yes, verbatim | "on an $m$-plane in $\R^d$, where $2\le m<d$, and $m-1\le s<m$" |
| S2, abstract, last sentence | Yes | It is now conditional on the compactness step for $s\ge1$ and, for $s=1$, on flatness in $\R^3$. |
| C1, EN18 quotation | Yes | The display tag is "(1.1)", as printed, followed directly by "We refer to this inequality as (f2)." |
| C2, Tol26 quotation | Yes | The quotation now uses `\cite{NToV14}`, with a note that it replaces "[90]". Checked: item [90] of the compiled bibliography of Tol26 is the Acta Math. 213 (2014) paper. |
| P1, Theorem D, last sentence | Yes, verbatim | It is consistent with the last sentence of the proof. |
| P2, remark after Theorem D | Yes | "Steps 1 and 2 do not use the sign of $f$; Steps 3 and 4 use $f\ge0$." |

### Other changes

- **§1.4.** The new sentence ("Either would give $\MP(3,s)$ only together with a compactness step that we have not verified for
  $s\ge1$, and for $s=1$ also with the flatness …") agrees with §8.1, where $(\mathrm C_s)$ is conditional for $s\ge1$, and
  with §8.2. It introduces no error.
- **[Jay17].** "Real Analysis, Harmonic Analysis, and Applications" now matches the Crossref container title.
- **Appendix decimals.** I checked every changed value against an independent computation or the raw output:
  - A.2: all 18 entries were recomputed independently at 30 digits (`code_audit2/audit2_rev1_A2.py`, output `.txt`), and
    each is the four-decimal truncation of its value. The paper's `code/check_constants.py`, re-run in /tmp, reproduces the
    regenerated `code/check_constants.txt` byte for byte.
  - A.3: the six values are the hostile audit's printed six-decimal ratios, so the new label "(rounded to six decimals)" is
    accurate.
  - A.4: all eight values are truncations of the raw LP maxima in `targets/riesz-max-principle/code_A/scan_*.txt`. The discs
    give 1.546913…, 1.845363…, 2.303541… and 2.984472…; the 60° cap gives 1.813709…, 1.835779…, 1.841715… and 1.843810….
  - A.5: the blind reconstruction's table gives 1.035940…, 1.113294… and 1.383248…, which truncate to 1.035, 1.113 and 1.383.
  - A.6: my earlier value 1.05086 truncates to 1.050.
- **Nothing else changed.** The word diff shows no other edit. Every theorem statement is unchanged except the required last
  sentence of Theorem D. Every constant is unchanged: $\rho_m(s)$, Table 1, 1.8620, 19.2, $C_1$, $c_2$ and 8300.

### Build, md5 values and hygiene

- **Build.** Three `pdflatex` passes on a /tmp copy of the revised `main.tex` gave:
  - no warnings;
  - no undefined or multiply defined references;
  - no overfull or underfull boxes;
  - 16 pages.
- **Shipped PDF.** The text of the shipped `main.pdf` is identical to that of the rebuilt PDF.
- **md5 values.** Those in `STATUS.md` (807c0c3001c0b8861150e3a6298f39e8 and 50c9254de1c53559aa8ea8d6282094e8) match the files.
- **Hygiene.** The author line and the PDF metadata are unchanged (Author "Curated by Paata Ivanisvili", empty Creator and
  Producer). The acknowledgment is unchanged, and no other company or lab name appears.

### Optional note (not required)

The header of section 4 of the script's output says "rounded down, 7 decimals in brackets". The bracketed values are rounded
to nearest, e.g. 1.4909540 for 1.49095396…. Writing "7 decimals (rounded) in brackets" would remove the ambiguity. This
affects only the code output, not the paper.
