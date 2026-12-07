# N032 — Does scalar sparse domination imply convex body domination? (catalogue item P114-Q3)

Locked note, first wave. Constructor A: `constructor_A.md` (scratch code in `code_A/`).

## 1. Source

P114 = F. Nazarov, S. Petermichl, S. Treil, A. Volberg, *Convex body domination and weighted estimates with matrix weights*, Adv. Math. 318 (2017) 279–306, arXiv:1701.01907.

Section 1 ("Motivations, definitions and results"), p. 3 of the arXiv PDF (TeX lines 359–361), verbatim:

> "We were not able to prove that the sparse domination of a scalar operator $T$ implies the convex body domination of the corresponding vector-valued operator $T\otimes \mathbf{I}_d$, but we can show that the common scalar techniques in the sparse domination can be transferred to the vector-valued case."

Section 3.1 ("From scalar to vector domination"), p. 8 (TeX line 727), verbatim:

> "Informally speaking, if a scalar operator $T$ can be dominated by a sparse one, the same should hold for its vector-valued version $T\otimes \mathbf{I}_d$. Unfortunately, we are not able to prove a general theorem to that extend. However we are able to prove that a scalar induction step (that can be used to prove the sparse domination in all known scalar cases) implies the corresponding induction step for vector valued operators."

Catalogue: `catalog/papers/P114.md` (entry P114-Q3); openness block `catalog/openness/A2_weights.md`, "P114-Q3" (status PARTIALLY SOLVED, searches 2026-12-06).

## 2. Notation and precise statements

Notation (P114 writes $N$ for the ambient and $d$ for the vector dimension; we follow the later literature): ambient space $\mathbb R^d$, cubes with sides parallel to the axes; vectors in $\mathbb R^n$; $a\cdot b$ and $|a|$ are the Euclidean pairing and norm. The complex case $\mathbb C^n\cong\mathbb R^{2n}$ changes all constants below by absolute factors only, and is not discussed further.

* $\langle f\rangle_Q=|Q|^{-1}\int_Q f$. For $f\in L^1(Q;\mathbb R^n)$ the convex body average is $\langle\!\langle f\rangle\!\rangle_Q=\{\langle\varphi f\rangle_Q:\ \varphi:Q\to\mathbb R \text{ measurable},\ |\varphi|\le1\}$ (P114, (2.1)); it is compact, convex, symmetric, with support function $h_{\langle\!\langle f\rangle\!\rangle_Q}(\theta)=\langle|\theta\cdot f|\rangle_Q$. The $L^r$ body is $\langle\!\langle f\rangle\!\rangle_{L^r(Q)}=\{\langle\varphi f\rangle_Q:\ \langle|\varphi|^{r'}\rangle_Q^{1/r'}\le1\}$ (so $r=1$ gives $\langle\!\langle f\rangle\!\rangle_Q$).
* Minkowski dot product of symmetric sets: $A\cdot B=\sup\{|a\cdot b|: a\in A,\ b\in B\}$.
* A family $\mathcal S$ of cubes is $\eta$-sparse if there are pairwise disjoint $E_Q\subset Q$ with $|E_Q|\ge\eta|Q|$, $Q\in\mathcal S$.
* For a linear $T:L^\infty_c(\mathbb R^d)\to L^1_{\rm loc}(\mathbb R^d)$, the coordinatewise extension is $Tf=(Tf_1,\dots,Tf_n)$; for a bilinear form $\Lambda$ on $L^\infty_c\times L^\infty_c$, $\Lambda(f,g)=\sum_{j=1}^n\Lambda(f_j,g_j)$. For every invertible $A\in\mathbb R^{n\times n}$: $T(Af)=A\,Tf$ and $\Lambda(Af,A^{-T}g)=\Lambda(f,g)$.

Definitions.

* $(\mathrm{PW}_n)(C,\eta)$: for every $f\in L^\infty_c(\mathbb R^d;\mathbb R^n)$ there is an $\eta$-sparse $\mathcal S$ with $Tf(x)\in C\sum_{Q\in\mathcal S}\langle\!\langle f\rangle\!\rangle_Q\mathbf 1_Q(x)$ for a.e. $x$ (Minkowski sum). For $n=1$ this is scalar pointwise sparse domination $|Tf|\le C\sum_{Q\in\mathcal S}\langle|f|\rangle_Q\mathbf 1_Q$.
* $(\mathrm F_n^{r,s})(C,\eta)$: for all $f,g\in L^\infty_c(\mathbb R^d;\mathbb R^n)$ there is an $\eta$-sparse $\mathcal S$ with $|\Lambda(f,g)|\le C\sum_{Q\in\mathcal S}|Q|\,\langle\!\langle f\rangle\!\rangle_{L^r(Q)}\cdot\langle\!\langle g\rangle\!\rangle_{L^s(Q)}$. For $n=1$ this is the scalar sparse form bound $|\Lambda(f,g)|\le C\sum_Q|Q|\langle|f|^r\rangle_Q^{1/r}\langle|g|^s\rangle_Q^{1/s}$.
* Scale-free constants: $\gamma^{\rm pw}_n(T)=\inf\{C/\eta:(\mathrm{PW}_n)(C,\eta)\}$ and $\gamma^{r,s}_n(\Lambda)=\inf\{C/\eta:(\mathrm F^{r,s}_n)(C,\eta)\}$. (Every use of a sparse bound passes through $\sum_{Q\in\mathcal S}|Q|a_Q\le\eta^{-1}\int\sup_{Q\ni x}a_Q\,dx$, so $C/\eta$ is the quantity that enters weighted and norm estimates; $\eta$ may depend on $n$.)

Questions (interpretation fixed here).

* **Q-pw.** Does $(\mathrm{PW}_1)(C,\eta)$ imply $(\mathrm{PW}_n)(C_n,\eta_n)$ with $C_n,\eta_n$ depending only on $C,\eta,n,d$? "Sparse domination" means the plain pointwise statement, with an $f$-dependent family and no localization hypothesis.
* **Q-form.** Same with $(\mathrm F^{r,s}_1)\Rightarrow(\mathrm F^{r,s}_n)$. This is answered (see §3, Laukkarinen–Lorist) for $1/r+1/s>1$.
* **Q-rate.** The order of growth in $n$ of $\gamma^{r,s}_n$ and $\gamma^{\rm pw}_n$: (a) for the worst operator in a class with fixed scalar constant; (b) for concrete operators (Hilbert transform $H$, dyadic Haar shifts, Dini Calderón–Zygmund operators).

Ambiguity noted: the source does not say whether the convex-body constant may depend on $n$, nor whether "sparse domination" is pointwise or bilinear. Both readings are treated; only the pointwise one (Q-pw) remains open after §3.

## 3. Known results (checked in the sources)

* **P114, Lemma 3.2** (§3.1, p. 8): if for each $\varepsilon>0$ a scalar localization step holds (hypotheses (i)–(iii): exceptional subcubes $\mathcal G$ with $\sum_{\mathcal G}|Q|\le\varepsilon|Q_0|$, covering stability, and $|Tf-\sum_{\mathcal G}\mathbf 1_QT(f\mathbf 1_{Q'})|\le C\varepsilon^{-1}\langle|f|\rangle_{Q_0'}$ off the exceptional set), then the vector step holds. The proof applies the scalar step with $\varepsilon=\delta/n$ to the $n$ coordinates in John position and uses (box) $\subset\sqrt n\,E$, $E\subset\langle\!\langle f\rangle\!\rangle$ up to $\sqrt n$; this gives the vector constant $\asymp n^2/\delta$. **Theorem 3.4**: Dini CZOs satisfy $(\mathrm{PW}_n)$ with $\eta=3^{-d}/2$ (constant $\asymp n^2$ by the proof). **Theorem 3.7**: Haar shifts and paraproducts. Lerner's lemma is P114 Lemma 3.5.
* **Hytönen**, *Some remarks on convex body domination*, J. Math. Anal. Appl. 529 (2024) 127565, arXiv:2301.00617: Lemma 4.1 (lifting via John's ellipsoid: $\sum_i\|f_i\|\|g_i\|\le n^{3/2}\langle\!\langle f\rangle\!\rangle\cdot\langle\!\langle g\rangle\!\rangle$ in suitable coordinates); Proposition 4.6 (single-scale localized scalar estimate with parameter $\varepsilon$ implies the vector one with $\varepsilon_n=n\varepsilon$, $C_n=Cn^{3/2}$); Corollary 5.4 (global convex-body sparse form bound, family $(1-n\varepsilon)$-sparse, constant $c\,n^{3/2}$); Example 5.7 (Dini CZOs, via Lerner's $L^\infty$ local estimate); Example 5.11 (grand maximal function control, rough singular integrals); Lemma 8.2 (convex-body stopping time).
* **Laukkarinen–Lorist**, *Sparse domination implies convex body domination*, arXiv:2608.24802 (Aug 2026, unrefereed): Lemma 2.1 (Auerbach lifting, factor $n$ instead of $n^{3/2}$); Lemma 2.4 (randomization: $\mathbb E\,\Lambda(m_\varepsilon f,n_\varepsilon g)=\Lambda(f,g)-\sum_{R\in\mathcal F}\Lambda(\mathbf 1_Rf,\mathbf 1_Rg)$); Theorem 2.6 (dyadic, *uniform local* $(r,s)$-sparse form bound $\Rightarrow$ convex body form bound with constant $(4n)^{1+1/r+1/s}\eta^{-1}C_{\rm Sp}$, $\tfrac12$-sparse; no restriction on $r,s$); Proposition 2.7 (global $\Rightarrow$ uniform local if $1/r+1/s>1$); **Theorem A** = Theorem 3.4: for $1\le r,s<\infty$, $1/r+1/s>1$, $(\mathrm F^{r,s}_1)(C_{\rm Sp},\eta)\Rightarrow(\mathrm F^{r,s}_n)$ with constant $\lesssim_{d,r,s}n^{1+1/r+1/s}\eta^{-1}C_{\rm Sp}$ and a $\frac1{2\cdot3^d}$-sparse family (dilated cubes). For $(1,1)$: $n^3$. This answers Q-form for $1/r+1/s>1$; it does not treat pointwise domination.
* **Lerner–Ombrosi**, J. Geom. Anal. 30 (2020), arXiv:1901.00195, Theorem 1.1: $W_q$ plus weak type of $M^\#_{T,\alpha}$ implies pointwise sparse domination. No converse statement found.
* **Nieraeth**, *Sparse domination implies vector-valued sparse domination*, Math. Z. (2022), arXiv:2003.02233, Theorem 1.1: an absolute sparse form bound $\int|Tf||g|\le C_T\sum_{\mathcal S}|Q|\langle|f|\rangle_Q\langle|g|\rangle_Q$ (and $(r,s)$ versions) implies $\int\|\widetilde Tf\|_X|g|\lesssim_X C_T\sum|Q|\langle\|f\|_X\rangle_Q\langle|g|\rangle_Q$ for UMD Banach function spaces $X$ (e.g. $X=\ell^2_n$).
* Lower bounds: none found in these sources for the $n$-dependence of $\gamma_n^{\rm pw}$ or $\gamma_n^{r,s}$ for any operator.

## 4. Case split and tractability

* **A (Q-pw, general $T$).** Hard. Obstruction: a scalar pointwise bound has unbounded multiplicity of contributing cubes at a point, while the randomization of Laukkarinen–Lorist controls the localized operator only on average (Carleson packing). Smallest missing step: "pointwise sparse $\Rightarrow$ a localization step as in P114 Lemma 3.2".
* **B (lower bounds in $n$).** Tractable: test functions with $n$ orthogonal directions living at well-separated scales.
* **C (upper bounds for CZOs).** Tractable: $\ell^2_n$-valued CZ theory has $n$-free constants; combine with John position (pointwise) or with the $MM^*$-estimate of the $\ell$-position (forms).
* **D (general $T$ with absolute $(1,1)$ sparse forms).** Tractable modulo checking that Nieraeth's constant for $X=\ell^2_n$ is uniform in $n$.
* **E (counterexample to Q-pw).** No candidate: every operator known to have pointwise sparse bounds is proved so through a localization step.

## 5. Forbidden or false routes

* Coordinatewise domination in one fixed basis: the box $\sum_j[-\langle|f_j|\rangle_Q,\langle|f_j|\rangle_Q]u_j$ is not contained in $C\langle\!\langle f\rangle\!\rangle_Q$ when the shape of $\langle\!\langle f\rangle\!\rangle_Q$ varies with $Q$; a per-cube renormalization is needed.
* Finite nets of directions: bounds for $|\theta_i\cdot Tf|$ do not interpolate, since $h_K(\sum c_i\theta_i)$ can be much smaller than $\sum|c_i|h_K(\theta_i)$ for thin bodies $K$.
* Lower bounds from local operators (e.g. the identity): cubes on which $f$ is almost constant give constant $\approx1$.
* "Pointwise $\Rightarrow$ form with the same constant": the pointwise bound gives $\sum_Q\int_Q\langle|g(x)\cdot f|\rangle_Q\,dx$, which may exceed $|Q|\langle\!\langle f\rangle\!\rangle_Q\cdot\langle\!\langle g\rangle\!\rangle_Q$ by a factor of order $n$.
* Stopping on $n$ scalar functions separately (P114, Hytönen, LL) costs a factor $n$ in sparseness or constant; stopping on $\langle\!\langle f\rangle\!\rangle_P\not\subset\lambda\langle\!\langle f\rangle\!\rangle_Q$ needs $\lambda\gtrsim n$.
* Half-period shifted pairs for the Hilbert transform give zero pairing; quarter-period pairs are needed.

## 6. Claims ledger

| id | claim | status |
|---|---|---|
| C1 | $(\mathrm{PW}_n)(C,\eta)$ is equivalent to one $\eta$-sparse family dominating $T(\theta\cdot f)$ for all $\theta$ simultaneously; pointwise $\Rightarrow$ $(1,1)$ form with loss $\le\sqrt2\,n$ | [to prove] |
| C2 | Lower bound: for the sibling Haar shift and for $H$, $\gamma^{r,s}_n\ge c\,n$ for $1\le r,s\le2$ (hence for all $r,s\ge1$ with $1/r+1/s>1$ where the bound is used) | [to prove] |
| C3 | Lower bound: for the same operators $\gamma^{\rm pw}_n\ge c\sqrt n$ | [to prove] |
| C4 | Dini CZOs: $\gamma^{\rm pw}_n\lesssim_T n$ | [to prove] |
| C5 | Dini CZOs: $\gamma^{1,1}_n\lesssim_T n\log(n+1)$ | [to prove] |
| C6 | Any $T$ with an absolute $(1,1)$ sparse form bound (e.g. any pointwise sparse dominated $T$): $\gamma^{1,1}_n\lesssim C_T\eta^{-1}n\log(n+1)$ | [to prove; conditional on $n$-uniformity of Nieraeth's constant for $\ell^2_n$] |
| C7 | Q-pw in general | [open] |
| C8 | Numerical sanity checks of the examples in C2, C3 | [to run] |
