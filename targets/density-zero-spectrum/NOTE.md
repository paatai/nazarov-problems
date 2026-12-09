STATUS (2026-12-09 00:36 PT): VERIFIED (hostile + blind), second pass: Problem prob:dioph answered positively (non-Pisot geometric skeletons, e.g. k_j = W(11/2)^j; criterion of Berend 1990, credited); class of Problem 1 non-empty; Zak fibres polynomial; product-type limits nonzero a.e. (AUDIT.md). N161 PARTIAL; main question open.
STATUS (2026-12-08 05:59 UTC, note-writer / constructor A): §1–§5 locked; §6 ledger final for constructor A (L1–L17); main question [open]; audit pending.

# density-zero-spectrum — Spectrum of uniform density zero for a function supported on a set of finite measure (N161 / P113-Q1)

## 1. Source

- F. Nazarov, A. Olevskii, *A function with support of finite measure and "small" spectrum*, in: *50 Years with Hardy Spaces*
  (A tribute to V. P. Havin), Oper. Theory Adv. Appl. **261**, Birkhäuser, Cham, 2018, pp. 389–393; arXiv:1701.09114 (v1,
  31 Jan 2017, 4 pp.); DOI 10.1007/978-3-319-59078-3_19. Local TeX source: `data/src/P113/main.tex` (git-ignored).
- Location: the **Remark** at the end of §2 "Proof" (after subsection 2.4), **p. 4 of arXiv v1** (checked with `pdftotext` page
  breaks of the v1 PDF downloaded to /tmp).
- Verbatim (TeX source, lightly reflowed):
  > **Remark.** Consider the function $$ h(R):= |Q \cap (-R,R)|. $$ In the conditions of the Theorem, it can not be bounded.
  > However the proof above shows that it may increase arbitrarily slowly. It remains an open question, however, if $Q$ can have
  > {\em uniform} density $0$, i.e., if it is possible that
  > $$ \lim_{R\to\infty}\sup_{x\in\R}\frac 1{2R}|Q \cap (x-R,x+R)|=0\,. $$
- "The conditions of the Theorem" (same paper, §1): $F\in L^2(\mathbb R)$ is *supported on* $S$ if $F=0$ a.e. on
  $\mathbb R\setminus S$; $|S|<\infty$; the spectrum $Q$ is "the closure of the set where $\widehat F$ takes non-zero values"
  ($\widehat F$ is continuous because $|S|<\infty$).
- Catalogue: `catalog/papers/P113.md` (P113-Q1). Openness block: `catalog/openness/E2_approx_fourier.md`, lines 282–301
  ("### P113-Q1"), status **STILL OPEN** (searches of 2026-12-06; only the original paper states the question; none of its 7
  citing works addresses it). Problem file: `problems/N161-spectrum-of-uniform-density-zero-for-a-function/problem.tex`.
  A web search on 2026-12-08 found no resolution.
- Openness-block assessment (quoted in substance): precision = precise; tractability (2-day effort) = medium–low; key difficulty
  = the iteration $F_n=F_{n-1}+F_{n-1}(1-F_{n-1})\cos k_nt$ doubles spectral intervals, and a negative answer would need an
  uncertainty principle for thick sets $\mathbb R\setminus Q$ with $S$ unbounded (no Logvinenko–Sereda-type inequality is
  available); suggested angle = for a positive answer replace $\cos k_nt$ by sparse multi-frequency (Riesz-product-like)
  modulations whose spectra are spread at all scales; for a negative answer use uniform density to manufacture "almost periodic"
  gaps of $S$ and adapt Amit–Olevskii.

## 2. Precise statements

Conventions. $\widehat F(\xi)=\int_{\mathbb R}F(x)e^{-2\pi i x\xi}\,dx$; $|A|$ = Lebesgue measure.
If $F\in L^2(\mathbb R)$ vanishes a.e. outside $S$ with $|S|<\infty$, then $F\in L^1$ ($\|F\|_1\le|S|^{1/2}\|F\|_2$), so
$\widehat F\in C_0(\mathbb R)\cap L^2$ and $\operatorname{spec}F:=\overline{\{\xi:\widehat F(\xi)\neq0\}}=\operatorname{supp}\widehat F$
(closed).

**Uniform density.** For a measurable $Q\subset\mathbb R$ put $h^*_Q(R):=\sup_{x}|Q\cap(x-R,x+R)|$ and
$D_Q(R):=h^*_Q(R)/(2R)$. $h^*_Q$ is nondecreasing and subadditive, so by Fekete's lemma
$D^*(Q):=\lim_{R\to\infty}D_Q(R)$ **exists and equals $\inf_{R>0}D_Q(R)$** (upper Banach density). Hence:
$Q$ has uniform density $0$ $\iff D^*(Q)=0 \iff$ for every $\varepsilon>0$ some (equivalently, every large) $R$ has
$|Q\cap I|\le\varepsilon|I|$ for all intervals $|I|=2R$. In particular "uniform density zero along a sequence of scales" is the
same notion (no weaker variant there). $D^*$ is translation- and dilation-invariant.
Consequence: if $D^*(Q)<1$ then $Q$ contains no interval of length $>2R_1$ for some $R_1$ (bounded components).

**Q (main, chosen).** Is there $F\in L^2(\mathbb R)$, $F\not\equiv0$, $F=0$ a.e. outside a set $S$ with $|S|<\infty$, such that
$D^*(\operatorname{spec}F)=0$?

**Q$_{\rm ind}$ (indicator version).** The same with $F=1_S$ (Nazarov–Olevskii's theorem has this extra property).

Ambiguities fixed: "spectrum" is the closed support above (the only meaning used in the source); "support" is a.e.-support; the
question is the existence of one example. Nothing else is ambiguous.

**Auxiliary variants (for the case split).**
- **Q$_\delta$** (small density): for given $\delta\in(0,1)$, is there an example with $D^*(\operatorname{spec}F)\le\delta$?
  Weakest: **Q$_{<1}$**: $D^*(\operatorname{spec}F)<1$ (equivalently $\mathbb R\setminus Q$ has positive lower Banach density).
- **Q$_{\mathbb T}$** (circle analogue): is there $g\in L^2(\mathbb T)$, $g\ne0$, vanishing on a set of positive measure, whose
  spectrum $K\subset\mathbb Z$ has Banach density $0$ ($\sup_m\#(K\cap[m,m+N))/N\to0$)? (NO's construction works on
  $\mathbb T$ with centred density; on $\mathbb T$ dilation $g(x)\mapsto g(dx)$ divides densities by $d$, so only density
  *zero* is meaningful there.)
- **Q$^{(d)}$**: the same in $\mathbb R^d$ with balls/cubes.
- **Q$_{\rm meas}$**: finite measures concentrated on a Lebesgue-null set (the measure analogue of "finite-measure support").

## 3. Known results (exact statements, verified in the sources where available)

- **K1 (Benedicks 1974/85; Amrein–Berthier 1977).** If $|S|<\infty$ and $|\operatorname{spec}F|<\infty$ then $F=0$.
  M. Benedicks, J. Math. Anal. Appl. 106 (1985) 180–183; W. O. Amrein, A. M. Berthier, J. Funct. Anal. 24 (1977) 258–267.
  Quantitative form (Nazarov 1993, $d=1$): $\|f\|_2^2\le Ce^{C|S||\Sigma|}(\|f\|^2_{L^2(S^c)}+\|\widehat f\|^2_{L^2(\Sigma^c)})$.
  Benedicks' proof: periodize; for a.e. $t$ the fibre $\{m:t+m\in S\}$ is finite, for a positive-measure set of $\xi$ the fibre
  $\{k:\xi+k\in Q\}$ is empty (after scaling $|Q|<1$).
  Hence $h(R)=|Q\cap(-R,R)|$ is unbounded and $h^*_Q(R)\to\infty$ for any example.
- **K2 (Kargaev 1982).** There is $S$, $|S|<\infty$, with $\widehat{1_S}=0$ on an interval (Mat. Sb. 117; Math. USSR-Sb. 45 (1983)
  397–411). **(Kargaev–Volberg 1992)** an example with $|\mathbb R\setminus Q|=\infty$ (Indiana Univ. Math. J. 41, 1143–1164).
- **K3 (Nazarov–Olevskii, the source).** There is $S$, $|S|<\infty$, with $F=1_S$ and $|Q\cap(-R,R)|=o(R)$; $h(R)$ may grow
  arbitrarily slowly. Construction (§2 of the source): $F_0$ Schwartz, $0\le F_0\le1$, $\widehat F_0>0$ on $(-1,1)$, $=0$
  outside; $F_n=F_{n-1}+G_n$, $G_n=F_{n-1}(1-F_{n-1})\cos k_nt$. Facts: $0\le F_n\le1$; $\int G_n=\int F_{n-1}G_n=0$,
  $\int G_n^2=\frac12\int F_{n-1}^2(1-F_{n-1})^2$ for $k_n$ large; $I_n=\int F_n(1-F_n)=I_{n-1}-\int G_n^2$, so
  $\sum\|G_n\|_2^2\le I_0$; spectra $\operatorname{spec}G_n\subset\pm k_n+2Q_{n-1}$ ($Q_0=[-1,1]$,
  $Q_n=\operatorname{conv}(Q_{n-1}\cup(\pm k_n+2Q_{n-1}))$) pairwise disjoint; $F=\lim F_n=1_S$, $|S|=\int F_0$.
  The intervals $\pm k_n+2Q_{n-1}$ have length $\to\infty$, so $D_Q(R)=1$ for every $R$ ($D^*(Q)=1$).
  Probabilistic reading: for a.e. $t$, $x_n=F_n(t)$ is a bounded martingale driven by the "independent" signs $\cos k_nt$,
  converging to $\{0,1\}$ with $\mathbb P(1)=F_0(t)$.
- **K4 (Amit–Olevskii, arXiv:1711.04131, 2017).** Definitions: $(S,Q)$ *weakly annihilating* if $\operatorname{supp}f\subset S$,
  $\operatorname{spec}f\subset Q\Rightarrow f=0$; *strongly annihilating* if $\|f\|_2^2\le C(\|f\|^2_{L^2(S^c)}+\|\widehat f\|^2_{L^2(Q^c)})$.
  $Q$ has *density zero* if $|Q\cap(-r,r)|=o(r)$; $S$ has *periodic gaps* if $I+kT\subset S^c$ for all $k\in\mathbb Z$, for some
  interval $I$ and $T>0$.
  **Thm 1:** $|S|<\infty$ with periodic gaps and $Q$ of density zero $\Rightarrow$ $(S,Q)$ weakly annihilating (proof:
  Olevskii–Ulanovskii uniqueness sets for $PW_S$ + Beurling–Malliavin). So **any example for Q must have $S$ without periodic
  gaps** (NO's $S$ has none, their Remark 1).
  **Thm 2:** there are $S$ ($|S|\le1$, periodic gaps) and $Q$ of density zero with $(S,Q)$ not strongly annihilating.
  *Note (verified here from their Lemma 5):* their $Q=\bigcup_n(Q_n+2N_n)$ with $|Q_n\cap I|\le 6|I|/n$ for $|I|>1/N_n$ has
  **uniform density zero** (see constructor_A, Prop D). In our orientation: for every $\varepsilon$ there is $F$ supported
  *exactly* in $S$ with $\|\widehat F\|_{L^2(Q^c)}\le\varepsilon\|F\|_2$. So the *approximate* version of Q is positive, and
  no quantitative (strong-annihilation) inequality can prove a negative answer for all pairs.
- **K5 (Kislyakov 2019; Kislyakov–Perstneva, JFAA 2021, arXiv:2006.02561).** Any set of finite positive measure can be perturbed
  (small measure change) to $E$ with $\operatorname{spec}1_E\subset K\cup\bigcup_k(I_k\cup-I_k)$, $K$ compact, $I_k$ disjoint,
  $|I_k|\to\infty$ (also with uniformly bounded partial Fourier integrals, any LCA group of finite dimension). Long intervals
  again: $D^*=1$.
- **K6 (Logvinenko–Sereda; Kovrijkine, Proc. AMS 129 (2001)).** If $E$ is $(\gamma,a)$-thick ($|E\cap J|\ge\gamma a$ for all
  intervals $|J|=a$) and $\operatorname{supp}\widehat f\subset$ interval of length $b$, then
  $\|f\|_{L^p(\mathbb R)}\le(C/\gamma)^{C(ab+1)}\|f\|_{L^p(E)}$, $1\le p\le\infty$. Needs bounded spectrum (or bounded support in
  the dual roles); constant exponential in $ab$.
- **K7 (Turán–Nazarov lemma; F. Nazarov, Algebra i Analiz 5:4 (1993); St. Petersburg Math. J. 5 (1994) 663–717).** For
  $p(t)=\sum_{j=1}^nc_je^{2\pi i\lambda_jt}$ ($\lambda_j\in\mathbb R$), an interval $I$ and measurable $E\subset I$, $|E|>0$:
  $\sup_I|p|\le(A|I|/|E|)^{n-1}\sup_E|p|$, $A$ absolute.
- **K8 (Olevskii–Ulanovskii, C. R. Acad. Sci. Paris 349 (2011); book *Functions with Disconnected Spectrum*, AMS ULS 65,
  2016).** For $|S|<\infty$ there is a uniformly discrete uniqueness set for $PW_S$; it can be chosen outside any given set of
  finite measure.
- **K9 (Shubin–Vakilian–Wolff, GAFA 8 (1998)).** Pairs of $\varepsilon$-thin sets ($|E\cap[x-\rho(x),x+\rho(x)]|\le2\varepsilon\rho(x)$,
  $\rho(x)=\min(1,1/|x|)$; thin at *small* scales) are strongly annihilating for small $\varepsilon$. Not applicable: uniform
  density zero is a large-scale condition, and $S$ of finite measure need not be thin at scale $1/|x|$.
- **K10 (classical, circle).** Privalov / F.&M. Riesz: an $L^1(\mathbb T)$ function with spectrum in $[-L,\infty)$ vanishing on a
  set of positive measure is $0$. A bounded function with Sidon spectrum has absolutely convergent Fourier series.

## 4. Case split

1. **Positive answer (construction).** Must have: $S$ without periodic gaps (K4); $Q$ with no long intervals; $h^*_Q\to\infty$.
   The NO martingale gets exact $\{0,1\}$ values from the *quadratic* map $x\mapsto x+x(1-x)c$; the quadratic term creates
   $2^{n-j}$-fold sumsets of $\operatorname{spec}F_j$, i.e. long intervals or long progressions of fixed step (§5).
   Sub-cases: (1a) indicators; (1b) general $F$; (1c) spectra organised on a "skeleton" $\Lambda+[-W,W]$ (bounded smear is
   *necessary* when $D^*(Q)<1$) with additively separated $\Lambda$ (Riesz-product type) vs. additively unstructured $\Lambda$.
2. **Negative answer (uniqueness).** Must be non-quantitative (K4 Thm 2). Natural routes: Zak transform / periodization (reduces
   to circle problems on sets $\mathbb T\setminus\operatorname{proj}(S)$ of positive measure but possibly no interior); Turán–Nazarov
   (works when the zero set has interior, i.e. periodic gaps); lifting to a compact group (works for indicators with separated
   skeletons, constructor A).
3. **Weaker density notions.** Centred density zero: known (K3). Uniform density along subsequences: same as uniform (Fekete).
   Q$_\delta$, Q$_{<1}$: open as far as we know (all known examples have $D^*=1$).
4. **Function class.** Q$_{\rm meas}$ is easy (Riesz products; constructor A Prop C), so the difficulty is absolute continuity /
   $L^2$. Q$_{\rm ind}$ vs Q: the indicator case has extra algebra ($\widehat F*\widehat F=\widehat F$).
5. **Dimension.** Q$^{(d)}$ not attacked.
6. **Circle analogue Q$_{\mathbb T}$.** Line examples give circle functions $g_\alpha$ (Zak transform) vanishing on
   $\mathbb T\setminus\operatorname{proj}_1S$ with spectra $\{k:\alpha+k\in Q\}$, which need not have Banach density $0$ for any
   single $\alpha$; so no clean equivalence is known.

## 5. Forbidden / false routes

- **NO-type quadratic iterations** $F_n=F_{n-1}+F_{n-1}(1-F_{n-1})c_n$ (any multipliers $c_n$, single- or multi-frequency, any
  base $F_0$): $F_n$ is a polynomial of degree $2^{n-j}$ in $F_j$, so the natural spectral bound contains $2^{n-j}$-fold
  sumsets; for a set of positive measure these contain intervals of length $\gtrsim 2^{n-j}$, and for a finite set $X$ with
  $|X|\ge2$ they contain long progressions of step $\gcd(X-X)$. Either way $D^*=1$ or $D^*\ge$ const. Do not try to tune $k_n$.
- **Strong annihilation / Logvinenko–Sereda-type inequalities** for all pairs ($|S|<\infty$, $D^*(Q)=0$): false (K4 Thm 2 with
  uniform-density-zero $Q$). K6 constants $e^{Cab}$ would require exponential decay of $F$, which is not available.
- **Smoothing in frequency**: $Q+[-\delta,\delta]$ need not have small density ($Q$ of uniform density zero can be $\delta$-dense
  for every $\delta$), so "localize in time at scale $1/\delta$" arguments lose the hypothesis.
- **Single-fibre periodization**: $\{k:\alpha+k\in Q\}$ need not have Banach density zero for any $\alpha$; arguments must use a
  positive-measure set of $\alpha$ and the trigonometric-polynomial structure in $\alpha$.
- **Pure multiplicative (Riesz) products** $F_0\prod(1+a_j\cos k_jt)$: $\sum a_j^2<\infty$ gives an $L^2$ function that is $\ne0$
  a.e.; $\sum a_j^2=\infty$ gives a singular measure. Independent-factor constructions obey a 0–1 law (Kakutani) and cannot
  vanish on a set of measure strictly between $0$ and full.
- **Sets $S$ with periodic gaps**: impossible (K4 Thm 1).
- **Spectra $Q$ whose projection mod some $c$ misses a set of positive measure** (e.g. $Q\subset c\mathbb Z+[-b,b]$, $b<c/2$):
  impossible by Benedicks' argument (constructor A, Prop A).

## 6. Claim ledger

"[proved]" = complete written proof by constructor A; hostile audit and blind reconstruction pending (ROLES.md).

| id | claim | status | pointer |
|----|-------|--------|---------|
| L1 | $D^*(Q)=\lim D_Q(R)=\inf_RD_Q(R)$ (Fekete) | [proved] | constructor_A §1 |
| L2 | Prop A (Benedicks-type necessary conditions on $Q$: full projections mod every $c$; infinite two-sided fibres for $c|S|<1$; no lattice skeleton with smear $<c/2$) | [proved] (method known) | constructor_A §2 |
| L3 | Prop D: Amit–Olevskii's $Q$ (Thm 2) has uniform density zero; approximate version of Q is positive | [proved, given their Lemma 5] | constructor_A §3 |
| L4 | Prop C: measure version Q$_{\rm meas}$ positive (Riesz products); Lemma S (Riesz skeletons: $\Lambda^{(2)}$ $4W$-separated, $D^*(\Lambda+[-W,W])=0$) | [proved, citing Riesz-product singularity] | constructor_A §4 |
| L5 | Theorem B: no indicator of a set of finite positive measure has spectrum in $\Lambda+[-W,W]$ when $\Lambda\cup(\Lambda+\Lambda)$ is $4W$-separated; such $Q$ can have $D^*=0$ and carry singular measures (Cor B.1) | [proved] (new as far as known) | constructor_A §5 |
| L6 | Prop E: periodic gap of relative length $\sigma$ and $d_*(Q)<\pi^2\sigma^2/(18\log(3A/\sigma))$ $\Rightarrow F=0$ (implies Amit–Olevskii Thm 1) | [proved] | constructor_A §6 |
| L7 | Main question Q / Q$_{\rm ind}$ | [open] | constructor_A §9 |
| L8 | Prop F: indicator on $\mathbb T$ whose spectrum meets a zero-density set of blocks at every scale (per-fibre Zak route cannot work) | [proved] | constructor_A §7.1 |
| L9 | Doubling lemma for sumsets; norm identity for Riesz-type products over separated skeletons | [proved]; their use as obstructions [open] (heuristic) | constructor_A §7.2–§7.3 |
| L10 | Uniform Logvinenko–Sereda inequality for separated-skeleton classes | [failed] (false: torus-model concentration [proved], line transfer [open] (heuristic)) | constructor_A §8.2 |
| L11 | Level-by-level quantitative uncertainty; Bohr lift for general $F$ | [failed] | constructor_A §8.1, §8.3 |
| L12 | M1 = Q$_{\rm sep}$: general $F$ with spectrum in a separated ($\mathbb Q$-independent) Riesz skeleton of unbounded total degree; the bounded-degree, fast-growth case is settled by L15 | [open] | constructor_A §9 |
| L13 | M2 (negative-direction lemma for coherent Zak families); M3 = Q$_{<1}$ for indicators | [open] | constructor_A §9 |
| L14 | Tail lemma (an $L^2(\mathbb T^{\mathbb N})$ function of bounded per-coordinate degree vanishing on positive measure is $0$); Theorem H (no zero divisors in $H_{\Lambda,W}$, $\mathbb Q$-independent Riesz skeleton, $\Lambda+\Lambda$ $4W$-separated); Cor H.1 ($|S\cap(S-s)|>0$, $|S\cap(s-S)|>0$ for all $s$); Cor H.2 (lift nonvanishing a.e.) | [proved] (new as far as known) | constructor_A §7.4–§7.5 |
| L15 | Theorem L: no $F\in L^2\setminus\{0\}$ vanishing off a set of finite measure has spectrum in $\{0,\pm k_j\}+[-W,W]$ when $k_{j+1}\ge32(\sum_{i\le j}k_i+W)$ and $\sup_J\frac{k_J}{k_{J-1}+W}e^{-TJ^2}=\infty$ for all $T$, e.g. $k_J\ge e^{J^3}k_{J-1}$ (a set with $D^*=0$); Cor L$_d$: the same for bounded total degree $d$ (with $e^{-TJ^{2d}}$) | Theorem L [proved] (new as far as known); Cor L$_d$ [proved, citing hypercontractivity on the circle] | constructor_A §5A |
| L16 | Failure of the fourth-moment step for Riesz skeletons (ratio $(35/18)^J$); reading it as the frontier between L15 and L12 | computation [proved]; frontier reading [open] (heuristic) | constructor_A §5A Remark L.1, §9 |
| L17 | Cor L.2: every example on a Riesz skeleton with $(k_J/W_J)e^{-TC_J^2}\to\infty$ for all $T$ ($W_J=\sum_{j<J}A_jk_j+W$, $C_J=\prod_{j<J}(2A_j+1)$) has unbounded local kurtosis $\operatorname{ess\,sup}_t\mathbb E|X^{(J)}_t|^4/(\mathbb E|X^{(J)}_t|^2)^2\to\infty$ of its level-$J$ random model | [proved] | constructor_A §5A |
