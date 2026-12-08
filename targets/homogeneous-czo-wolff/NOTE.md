STATUS: first pass done (2026-12-08 04:53 PT; constructor A, unaudited) — Q2 not solved. Proved: affine invariance, a compression semiflow whose fixed points are the two-half-products, product reduction (d, s) → (d−1, s−1), and two no-go facts (negative collinear curvature for s > 1; no homogeneous Lévy maximum principle for s < d−1). Conditional: RH_hom (no nonzero nice measure reflectionless for every odd homogeneous kernel) ⇒ a 𝕎_p bound for large p (not the sharp 𝒲_2). Missing: lemma ML (every nonzero member yields a nonzero two-half-product; homogeneous substitute for P108 Lemma 8.2) and base case BC. No verified result; target paused.

# NOTE — `homogeneous-czo-wolff` (catalogue P108-Q2; problem N056)

Status of this note: written from the TeX sources in `data/src/` (P108, P104, P110, P111) and the openness block
`catalog/openness/B_riesz.md` (entry "P108-Q2", status STILL OPEN, checked 2026-12-06). All quotes below were checked
against the TeX. Page numbers for P108 refer to the arXiv PDF (page 1 = title/abstract, page 2 = contents).

---------------------------------------------------------------------------------------------------------------------

## 1. Source

B. Jaye, F. Nazarov, *On the boundedness of non-integer dimension Calderón–Zygmund operators with antisymmetric kernels*,
arXiv:1604.02014 (2016), catalogue `catalog/papers/P108.md`, TeX `data/src/P108/main.tex`.

**The problem (verbatim, §1 Introduction, p. 3, the paragraph right after the statement of Theorem 1.1):**

> "It is an open problem whether the boundedness of the $s$-Riesz transform is equivalent to the Wolff energy condion
> (\ref{wolffenergy}) if $s\in (1,d-1)\backslash \mathbb{N}$.  An interesting intermediate problem would be to show that the
> $L^2(\mu)$ boundedness of all \emph{homogeneous} CZOs is enough to conclude that (\ref{wolffenergy}) holds."

Here (\ref{wolffenergy}) is display (1.2) of the paper (the Wolff energy condition, §2 below).

**Definitions in the source (verbatim, §1, p. 2):**

> "A smooth $s$-dimensional Calder\'{o}n-Zygmund (CZ) kernel is an odd function $K:\R^d\backslash\{0\}\rightarrow \R$
> satisfying $|K(x)|\leq \frac{1}{|x|^s}$ and $|\nabla K(x)|\leq \frac{1}{|x|^{s+1}}$ for every $x\neq 0$."

> "We say that all $s$-dimensional Calder\'{o}n-Zygmund operators (CZOs) are bounded in $L^2(\mu)$ if there is a constant
> $C>0$ such that for every CZ kernel $K$,
> $\sup_{\eps>0} \int_{\R^d}\Bigl|\int_{\R^d\backslash B(x,\eps)}K(x-y)f(y)d\mu(y)\Bigl|^2d\mu(x)\leq C\|f\|^2_{L^2(\mu)}$ (1.1),
> for every $f\in L^2(\mu)$."

**Theorem 1.1 of the source (verbatim, p. 2):**

> "Fix $s\not\in \mathbb{Z}$. Let $\mu$ be a non-atomic locally finite Borel measure. Then all $s$-dimensional CZOs are
> bounded in $L^2(\mu)$ if and only if there is a constant $C>0$ such that $\mathcal{W}_2(\mu, Q)\leq C\mu(Q)$ (1.2) for
> every cube $Q\subset \R^d$, where $\mathcal{W}_2(\mu, Q)$ denotes the Wolff energy
> $\mathcal{W}_2(\mu, Q)=\int_{Q}\int_0^{\infty}\Bigl(\frac{\mu(Q\cap B(x,r))}{r^s}\Bigl)^2\frac{dr}{r}d\mu(x)$."

Openness: `catalog/openness/B_riesz.md`, block "P108-Q2", status **STILL OPEN** (the only citing work found there,
Hoffman–Jaye 2025, does not address it; a web summary that called it solved confused it with Theorem 1.1).

---------------------------------------------------------------------------------------------------------------------

## 2. Precise statement(s) to attack

**Notation.** $d\ge 1$, $0<s<d$. $B(x,r)$ open ball. A *measure* is a non-negative locally finite Borel measure;
$\mu$ is *non-atomic* if $\mu(\{x\})=0$ for all $x$. For a cube $Q$, $\ell(Q)$ is the side length.
Wolff energy (exactly as in (1.2)):
$$\mathcal W_2(\mu,Q)=\int_Q\int_0^\infty\Big(\frac{\mu(Q\cap B(x,r))}{r^s}\Big)^2\frac{dr}{r}\,d\mu(x).$$

**Homogeneous kernel class.** For $\Omega\in C^1(S^{d-1})$ odd ($\Omega(-\theta)=-\Omega(\theta)$) put
$$K_\Omega(x)=\Omega(x/|x|)\,|x|^{-s},\qquad T_{\Omega,\varepsilon}f(x)=\int_{|x-y|>\varepsilon}K_\Omega(x-y)f(y)\,d\mu(y).$$
Since $\nabla K_\Omega(x)=|x|^{-s-1}\big(\nabla_S\Omega(\theta)-s\,\Omega(\theta)\theta\big)$ with $\theta=x/|x|$,
$K_\Omega$ is a CZ kernel in the sense of the source iff $\|\Omega\|_\infty\le1$ and $|\nabla_S\Omega|^2+s^2\Omega^2\le1$ on
$S^{d-1}$. Every odd homogeneous CZ kernel of the source is of this form. We use the normalization
$$\mathcal K_s:=\{K_\Omega:\ \Omega\in C^1(S^{d-1})\text{ odd},\ \|\Omega\|_{C^1}:=\|\Omega\|_\infty+\|\nabla_S\Omega\|_\infty\le1\}.$$
The two normalizations differ by a factor depending only on $s$, so "uniformly bounded" means the same for both.

**Hypothesis (H$_{\hom}$).** $\mu$ is non-atomic and there is $C_0<\infty$ such that
$$\sup_{K_\Omega\in\mathcal K_s}\ \sup_{\varepsilon>0}\ \|T_{\Omega,\varepsilon}\|_{L^2(\mu)\to L^2(\mu)}\le C_0 .$$

**Main question (Q2).** Let $d\ge3$, $s\in(1,d-1)\setminus\mathbb Z$. Does (H$_{\hom}$) imply that there is $C$ with
$\mathcal W_2(\mu,Q)\le C\mu(Q)$ for every cube $Q$? (Quantitative form: $C=C(d,s,C_0)$.)

**Why only $d\ge3$, $s\in(1,d-1)$ is open.** The Riesz kernel $x/|x|^{s+1}$ has components $K_\Omega$ with
$\Omega(\theta)=\theta_j$, so (H$_{\hom}$) implies boundedness of the $s$-Riesz transform. For $s\in(0,1)$ this gives
(1.2) by Mateu–Prat–Verdera; for $s\in(d-1,d)$ by Jaye–Nazarov–Reguera–Tolsa (§3). For $d\le2$ the interval $(1,d-1)$ is
empty.

**Ambiguities and the interpretation fixed here.**
1. *Uniform vs kernel-dependent constants.* The source's definition (1.1) is uniform in $K$; footnote 1 of the source says
   the proof of Theorem 1.1 also works with $K$-dependent constants (David–Semmes sense). We fix the **uniform** version
   (H$_{\hom}$). For the homogeneous class the two versions are equivalent: uniform trivially implies kernel-dependent,
   and conversely Banach–Steinhaus on the Banach space of odd $C^1$ functions (the maps $\Omega\mapsto T_{\Omega,\varepsilon}f$
   are linear and bounded for fixed $\varepsilon$, $f$) turns pointwise bounds in $\Omega$ into
   $\sup_{\varepsilon}\|T_{\Omega,\varepsilon}\|\le C\|\Omega\|_{C^1}$ (remark, not audited).
2. *Smoothness of $\Omega$.* $C^1$ (as in the task), $C^\infty$, or Hölder: equivalent for the question as long as the
   blow-up arguments only need a countable $C^1$-dense family (they do).
3. *Constant $C$.* The source's Theorem 1.1 is quantitative (the proof gives $C=C(d,s,\text{norm})$). For Q2 we accept either
   form; the qualitative form already is open.
4. *Weaker variants* (all open in the stated range, all implied by Q2):
   - (Q2-$p$) the same conclusion with $\mathcal W_2$ replaced by $\int_Q\mathbb W_p(\chi_Q\mu)\,d\mu\le C\mu(Q)$ for some
     (large) $p$, where $\mathbb W_p(\mu)(x)=\int_0^\infty(\mu(B(x,r))/r^s)^p\,dr/r$;
   - (Q2-qual) zero density: $\lim_{r\to0}\mu(B(x,r))/r^s=0$ for $\mu$-a.e. $x$ (equivalently no nonzero $\mu$ with
     $\mathcal H^s(\operatorname{supp}\mu)<\infty$ satisfies (H$_{\hom}$)), the analogue of Eiderman–Nazarov–Volberg.
5. *Reflectionless measures* (used below). Following JN II §2 (P104, verified): a measure $\nu$ is *diffuse* if
   $(x,y)\mapsto|x-y|^{1-s}\in L^1_{loc}(\nu\times\nu)$, has *restricted growth at infinity* if
   $\int_{|x|\ge1}|x|^{-s-\alpha}d\nu<\infty$, and is *reflectionless for $T$* if
   $\langle T(f\nu),1\rangle_\nu=0$ for every $f\in\operatorname{Lip}_0(\mathbb R^d)$ with $\int f\,d\nu=0$ (pairing defined by
   antisymmetrization near the diagonal and by the mean-zero cancellation at infinity). $\nu$ is *$\Lambda$-nice* if
   $\nu(B(x,r))\le\Lambda r^s$ for all balls. **Warning:** JN I and Prat–Tolsa additionally require $T_\nu$ bounded on
   $L^2(\nu)$ in the definition of "reflectionless"; JN II does not. We always say which one is meant.

**Intermediate rigidity statement (RH$_{\hom}$) (our name).** *For $s\notin\mathbb Z$: the only nice measure that is
reflectionless (JN II sense) for every $K_\Omega$, $\Omega$ odd $C^1$, is the zero measure.* ("The class $\mathcal K_s$ is
Wolff-rigid" in the terminology of JN II.) Variant (RH$^b_{\hom}$): same, among nice measures for which in addition
(H$_{\hom}$) holds.

---------------------------------------------------------------------------------------------------------------------

## 3. Known results (exact statements, verified where marked)

1. **Jaye–Nazarov, Theorem 1.1** (P108, verified, quoted in §1): for $s\notin\mathbb Z$ and non-atomic $\mu$, boundedness of
   **all** smooth odd CZOs (uniformly) $\iff$ (1.2). Sufficiency is due to Mateu–Prat–Verdera (proof: Appendix A of JN II).
2. **Mateu–Prat–Verdera** (J. Reine Angew. Math. 578 (2005)): for $s\in(0,1)$, the $s$-Riesz transform is bounded on
   $L^2(\mu)$ ($\mu$ non-atomic) iff (1.2). (As quoted in P108 §1 and P110 §1.1; not re-verified in the original.)
3. **JNRT** (Jaye–Nazarov–Reguera–Tolsa, Mem. AMS 266 (2020) no. 1293, arXiv:1602.02821 = P111, verified): Theorem 1.1:
   for $s\in(d-1,d)$, Riesz bounded on $L^2(\mu)$ iff (1.2). Quantitative Theorem 4.1:
   if $\mu$ is finite with $\sup D_\mu(B(x,r))<\infty$ and $|\langle\mathcal R(f\mu),1\rangle_\mu|\le\|f\|_{L^2(\mu)}\sqrt{\mu(\mathbb R^d)}$
   for mean-zero $f\in\operatorname{Lip}_0$, then $\sum_{Q\in\mathcal D}D_\mu(Q)^2\mu(Q)\le C(s,d)\mu(\mathbb R^d)$.
   **Key remark (verbatim, JNRT §5 "The general scheme"):** "The blow-up techniques presented in this paper (Sections
   \ref{energysec}--\ref{localize}) can be trivially adapted to any $s$-dimensional Calder\'{o}n-Zygmund operator with smooth
   (away from the diagonal) homogeneous kernel with $s\in (0,d)$.  It is the non-existence results that require the
   restriction to the $s$-Riesz transform with $s\in (d-1,d)$." (Sections 10–16 of JNRT in the arXiv numbering.)
4. **JN II** (Jaye–Nazarov, *Reflectionless measures for CZOs II: Wolff potentials and rectifiability*, JEMS 21 (2019),
   arXiv:1507.08329 = P104, verified). Kernels there are homogeneous, possibly vector valued
   ($K:\mathbb R^d\setminus\{0\}\to\mathbb C^{d'}$, odd, $|K|\le|x|^{-s}$, $x\mapsto|x|^{s+\alpha}K(x)$ Hölder-$\alpha$,
   $K(\lambda x)=\lambda^{-s}K(x)$).
   - **Prop. 3.2** (verbatim): "Let $s\in (0,d)$.  Suppose that $T$ is an $s$-dimensional CZO, and that the only nice
     reflectionless measure for $T$ is the zero measure. There exists $p\in (0,\infty)$, depending on $d$, $s$, and
     $\alpha$, such that any $\Lambda$-nice measure $\mu$ with associated CZO transform $T$ bounded in $L^2(\mu)$
     satisfies $\int_{Q}\mathbb{W}_{p}(\chi_{Q}\mu)d\mu\leq C\mu(Q)$ for any cube $Q\subset \R^d$, for a constant $C>0$
     depending on $s$, $d$, $\alpha$, $\Lambda$, and the $\|T_{\mu}\|$."
     In its proof (Lemma "epsregalt", §6) the blow-up measures are arbitrary measures with an $\varepsilon$-regular cube, so
     the hypothesis is used in the JN II sense (no boundedness of $T_\nu$ assumed for the limit).
   - **Prop. 3.3**: for $s\in(d-1,d)$ the only nice reflectionless measure for the $s$-Riesz transform is $0$. Proof:
     extremal measure (Prop. 7.1: maximize $|\widetilde T1_\mu(1)(0)|$ over nice reflectionless $\mu$ with
     $\operatorname{dist}(0,\operatorname{supp}\mu)=1$) + Wiener lemma (needs the Fourier multiplier $m(\xi/|\xi|)\ne0$)
     + the integral mean-value formula of the $(d+1-s)$-fractional Laplacian (Lemma "sharmon", needs $s\in(d-1,d)$).
   - §1.3 Question (a): for $s\notin\mathbb Z$, is every nice reflectionless measure for $R^s$ zero? Open for
     $s\in(1,d-1)$ ("For $s\in (1,d-1)$, $s\not\in \mathbb{Z}$ even showing that this qualitative property holds remains
     an open problem", JN II §1.3, about the ENV property).
   - Weak porosity (JN II, subsection "Weak Porosity", Prop. "Rieszporous", verified): if $\mu$ is a $\Lambda$-nice
     reflectionless measure for $R^s$ with $s\in(0,d-1]$, then for each $\varepsilon>0$ there is $\lambda(\varepsilon)>0$
     such that $\mu(B(x,r))>\varepsilon r^s$ implies a ball $B'\subset B(x,3r)$ of radius $\lambda r$ with
     $B'\cap\operatorname{supp}\mu=\emptyset$. In particular the support is nowhere dense.
5. **Prat–Tolsa** (Ann. Acad. Sci. Fenn. Math. 40 (2015) 957–968, doi 10.5186/aasfm.2015.4055; verified from the journal
   PDF): Theorem 1.1 "There are no non-trivial reflectionless measures for the $s$-dimensional Riesz transform if
   $0<s<1$", **with the JN I definition**: "$\mu$ is reflectionless for the $s$-Riesz transform if $\mu$ has no point
   masses, $R^s_\mu$ is bounded in $L^2(\mu)$, and $\langle R^s\mu,\psi\rangle_\mu=0$ for all Lipschitz compactly
   supported $\psi$ with $\int\psi\,d\mu=0$." (Boundedness is part of the definition.)
6. **JNT 2018** (Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018) 60–112, arXiv:1612.04754 = P110, verified): Theorem 1.3:
   for non-atomic $\mu$ TFAE: (i) all SIOs with smooth odd kernels bounded; (ii) all SIOs with Mattila–Preiss kernels
   $K(x)=\frac{x}{|x|^{s+1}}\psi(|x|)$, $|\psi^{(k)}(t)|\le C_kt^{-k}$, bounded; (iii) the square function
   $\mathcal S_\mu$ bounded; (iv) Wolff (for $s\notin\mathbb Z$) / Jones energy (for $s\in\mathbb Z$). The only
   homogeneous kernel in class (ii) is the Riesz kernel. The step (ii)$\Rightarrow$(iii) uses random signs over scales
   (non-homogeneous kernels).
7. **Vihtilä** (PAMS 124 (1996)): if $R^s_\mu$ is bounded and $s\notin\mathbb Z$ then
   $\mu\{x:\liminf_{r\to0}\mu(B(x,r))/r^s>0\}=0$ (as quoted in JNRT §1, verified there). Hence AD-regular measures never
   satisfy (H$_{\hom}$) for $s\notin\mathbb Z$.
8. **ENV** (Eiderman–Nazarov–Volberg): for $s\in(d-1,d)$, $\mathcal H^s(\operatorname{supp}\mu)<\infty$ and bounded $R^s_\mu$
   force $\mu=0$. Open for $s\in(1,d-1)$ (JN II §1.3, Prat–Tolsa §1).
9. **Reguera–Tolsa** (*Riesz transforms of non-integer homogeneity on uniformly disconnected sets*, arXiv:1402.3104,
   Trans. AMS): JN II §1 (verified): "The sharp estimate (\ref{MPVcond}) was recently verified for $s\in (d-1,d)$ for
   measures supported on uniformly disconnected sets by Reguera and Tolsa". Not used below.
10. **Sufficiency direction** holds for all $s$ and all smooth odd kernels (MPV/ENV, JN II Appendix A).

Nothing beyond 1–10 is known about Q2 (openness block).

---------------------------------------------------------------------------------------------------------------------

## 4. Map of the Jaye–Nazarov proof (P108) and where non-homogeneous kernels enter

| § of P108 | content | kernel used | homogeneous substitute? |
|---|---|---|---|
| 2.3 | growth $\sup_Q D_\mu(Q)<\infty$ | any non-degenerate (Riesz suffices) | yes (Riesz components $\in\mathcal K_s$) |
| **3** | **CZO $\Rightarrow$ square function (3.1)** | $K=\sum_{|n|\le n_0}\varepsilon_n 3^{-s}2^{-ns}\varphi(x/2^n)$, $\varphi$ odd Lipschitz compactly supported, random signs $\varepsilon_n$ **across scales** | **no**: every linear combination of kernels in $\mathcal K_s$ is homogeneous of degree $-s$; random signs can only be put on angular pieces, which gives a scale-invariant angular square function |
| 4 | Riesz system $\Rightarrow$ (4.2) $\sum_Q\Theta_{\mu,\varphi}^A(Q)^2/\mu(3AQ)\le C\mu(\mathbb R^d)$ with $\Theta$ built on the **scale-localized** $T_{\varphi,\ell(Q)}$ | localized | replace by the JNRT/JN II coefficient $\Theta^A_\mu(Q)=\sup_\psi|\langle T_\Omega(\psi\mu),1\rangle_\mu|$ with the full singular operator (JNRT §5, JN II §4) |
| 5–6 | rule $\mathcal F=\widehat{\mathcal D}_{\rm sel}$ (upward domination, domination from below by bunches) | none | kernel independent |
| **7** | blow-up to a **smoothly reflectionless** measure: $\varphi*\mu$ constant on $\operatorname{supp}\mu$ for every odd compactly supported Lipschitz $\varphi$; no diffuseness needed because $T_\varphi$ is a bounded kernel | localized | for singular homogeneous kernels one needs **uniform diffuseness** of the blow-up sequence (energy estimates of JNRT §10) |
| 7 (Lemma 7.1) | weak density property $\mu\{x\in2Q_0:\overline D_{\mu,\varepsilon}(x)>T\}\le C/T^2$ | none | kernel independent |
| **8** | classification (Prop. 8.1): smoothly reflectionless $\Rightarrow$ $\mu=\sum_{x\in E}f(x)\mathcal H^k|_{V+x}$, $E$ uniformly discrete and symmetric about each of its points. **Lemma 8.2** uses the kernels $\chi_{-B}-\chi_B$ for balls $B=B(z,r_j)$, $r_j\to0$ (exact localization at a point and a scale) plus positivity of $\mu$ | localized, non-homogeneous | **this is the step with no known homogeneous analogue** |
| 9 | dimension count: $k>\lfloor s\rfloor$ (Lemma 7.2) and $k<\lfloor s\rfloor+1$ (growth) | none | kernel independent |

**What would suffice (two routes).**

*Route A (sharp, $p=2$), following JNRT.* (A-I) JNRT Part I (Sections 10–16) for the countable family
$\{K_{\Omega_j}\}$ dense in $\mathcal K_s$ — JNRT state this adaptation is trivial for a single homogeneous kernel; for a
countable family one adds the diagonal argument of P108 §7. Output: Alternative "strangealt" (JNRT §15, subsection "Summary") with
"reflectionless for $\mathcal R$" replaced by "reflectionless for every $K_\Omega$". (A-II) non-existence of that "strange
reflectionless measure" (doubling shell $\widehat Q_0$, small energy in $\widehat Q_0$, density drop at intermediate scales,
weak-$L^2$ maximal density, local reflectionlessness in $\frac B2Q_0$), together with the analogue of JNRT Prop. 9.1
($\varepsilon_0$-regular reflectionless measures are zero). JNRT prove (A-II) for Riesz, $s\in(d-1,d)$, by ENV/RT
potential theory + the fractional-Laplacian maximum principle; no analogue exists for $s<d-1$.

*Route B (weaker conclusion Q2-$p$), following JN II.* (RH$_{\hom}$) $\Rightarrow$ (Q2-$p$): see constructor A, where it is
shown that (RH$_{\hom}$) for the whole class implies (RH) for a finite vector-valued subfamily, to which JN II Prop. 3.2
applies verbatim.

*The core intermediate statement* is therefore a **rigidity statement for measures reflectionless for every odd homogeneous
kernel** (RH$_{\hom}$ or its weak-growth/localized versions). The formal content of "reflectionless for every
$K_\Omega$" is: for $p,q\in\operatorname{supp}\nu$, the odd parts of the weighted radial projections
$\sigma_p=$ push-forward of $|y-p|^{-s}d\nu(y)$ under $y\mapsto(y-p)/|y-p|$ coincide (renormalized at $0$ and $\infty$). This
loses all radial (scale) information, which is exactly what Lemma 8.2 of P108 needs.

---------------------------------------------------------------------------------------------------------------------

## 5. Forbidden / false routes (do not use)

1. **Random signs over scales** (P108 §3, P110 (ii)$\Rightarrow$(iii)): impossible inside $\mathcal K_s$ (every finite
   combination is homogeneous of degree $-s$). Random signs on disjointly supported angular pieces only give
   $\sum_j\|T_{\Omega_j}f\|^2\le C\|f\|^2$, which is dilation invariant and carries no scale localization.
2. **Approximating scale-localized kernels by $\mathcal K_s$**: radial modulations $\psi(|x|)$ need homogeneities
   $-s+i\tau$ (Mellin), not available at the fixed real degree $-s$.
3. **Curvature / permutation symmetrization (MPV, Melnikov)**: for $s>1$ every $K_\Omega$ has negative symmetrization on
   collinear triples, $p_K(a,b,c)=\Omega(e)^2(uv(u+v))^{-s}[u^s+v^s-(u+v)^s]<0$ ($u=b-a$, $v=c-b$) (constructor A,
   Lemma N2). No positive curvature exists in the class for $s>1$.
4. **Maximum principle for a single odd homogeneous kernel**: for $s<d-1$ there is no homogeneous Lévy operator $L$
   (symbol continuous, negative definite, homogeneous) with $LK_\Omega$ supported at $\{0\}$ (degree count, constructor A,
   Lemma N3). So the JN II extremal-measure argument (Prop. 3.3) and the JNRT Part II maximum principle cannot be
   transplanted kernel by kernel. (Also: an odd function never has a sign, so "$LK_\Omega\ge0$ off $0$" is impossible.)
5. **Plane-wave / projection reduction to one dimension** ($K_\Omega=\int w(\theta)k_s(\langle x,\theta\rangle)d\theta$,
   "projections $\pi_{\theta\#}\nu$ reflectionless for $\operatorname{sign}(u)|u|^{-s}$"): only formal; for nice infinite
   $\nu$ with $s>1$ the projections are not locally finite.
6. **Dimension changes by products/slices/projections/liftings** preserve the codimension $d-s>1$; they never move the
   problem into $(d'-1,d')$. (Products with $\mathbb R^k$ do lower $(d,s)\to(d-k,s-k)$, which is useful, see constructor
   A, but only for measures that already have a product structure.)
7. **AD-regular case**: excluded by Vihtilä for bounded Riesz transforms; contains no information on Q2.
8. **Treating Q2 as solved**: the openness block records a web summary that wrongly called it solved; Theorem 1.1 of
   P108 uses non-homogeneous kernels.
9. **Citing Prat–Tolsa for JN II-type (unbounded) reflectionless measures**: their definition includes boundedness of
   $R_\mu$ on $L^2(\mu)$.

---------------------------------------------------------------------------------------------------------------------

## 6. Claims ledger

| id | claim | tag | pointer |
|---|---|---|---|
| K1 | JN Theorem 1.1 (all smooth odd CZOs $\iff$ (1.2), $s\notin\mathbb Z$) | known (cited, verified in TeX) | P108 |
| K2 | Q2 holds for $s\in(0,1)\cup(d-1,d)$ (Riesz alone) | known (MPV, JNRT) | §3 items 2–3 |
| K3 | JNRT Part I adapts to smooth homogeneous kernels | claimed by JNRT ("trivially adapted"), **not re-verified** | §3 item 3 |
| K4 | JN II Prop. 3.2 (Wolff-rigid homogeneous CZO $\Rightarrow$ $\mathbb W_p$ bound) | known (cited, verified in TeX) | §3 item 4 |
| A1 | (RH$_{\hom}$) for the full class $\Rightarrow$ (RH) for a finite vector-valued subfamily $\Rightarrow$ (Q2-$p$) | [conditional on JN II Prop. 3.2] | constructor_A.md §2 |
| A2 | Affine invariance: the class of measures reflectionless for all $K_\Omega$ is invariant under $GL(d)\ltimes\mathbb R^d$; $t\,(C_t)_\#\nu$ ($C_t=\operatorname{diag}(t,1,\dots,1)$, $t\le1$) is uniformly nice; fixed points of the resulting compression semiflow are exactly the two-half-products | [proved] (constructor A) | constructor_A.md §3 |
| A3 | Realization lemma: for $p\notin H$ (affine hyperplane), $\{K_\Omega(p-\cdot)|_H\}\supseteq C^\infty_c(H)$ | [proved] (constructor A) | constructor_A.md §3 |
| A4 | Product reduction $\mathcal L^1\otimes\nu'$: reflectionless for all $K_\Omega$ (degree $-s$, $\mathbb R^d$) $\iff$ $\nu'$ reflectionless for all odd homogeneous kernels of degree $-(s-1)$ on $\mathbb R^{d-1}$ | [proved] (constructor A) | constructor_A.md §4 |
| A5 | Half-product rigidity: $\mathcal L^1|_{(0,\infty)}\otimes\nu'_++\mathcal L^1|_{(-\infty,0)}\otimes\nu'_-$ nice and reflectionless for all $K_\Omega$ $\Rightarrow$ $\nu'_+=\nu'_-$ | [proved] (constructor A) | constructor_A.md §5 |
| A6 | No-go lemmas N1–N3 (forbidden routes 1, 3, 4) | [proved] (constructor A) | constructor_A.md §6 |
| A6' | Bounded nice $\lfloor s\rfloor$-plane-invariant measures reflectionless for all $K_\Omega$ vanish; for $s\in(1,2)$ also bounded two-half-products | [conditional on Prat–Tolsa Thm 1.1 + two standard identifications] | constructor_A.md Thm 4.3, Cor 5.3 |
| A7 | ML (nonzero element of $\mathcal R_{\hom}(d,s)$ $\Rightarrow$ nonzero two-half-product in it) and BC ($\mathcal R_{\hom}(d',s')=\{0\}$ for $s'\in(0,1)$ without boundedness) imply RH$_{\hom}$, hence Q2-$p$ | [conditional on ML, BC]; ML and BC open | constructor_A.md §7 |

All A-claims are first-pass constructor claims; none has been audited (see `ROLES.md`: nothing is "proved" until a
hostile audit and a blind reconstruction both rate it VALID).
