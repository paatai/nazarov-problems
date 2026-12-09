STATUS (2026-12-08 23:57 PT): VERIFIED (hostile + blind), second pass: Problem Q for progressions of clusters with s = o(n) at every spacing (including the paper's open configuration s ≍ m ≍ √n) and for groups at arbitrary positions with gaps ≥ C(s+w+1); vector Lemma W (Theorem VW) independent of m (AUDIT.md). N234 PARTIAL (stronger).
# Target turan-small-sets — Turán's lemma with exponent B(|E|)n, B(0+)=0, for small exceptional sets (W001-Q6, problem N234)

Author: Curated by Paata Ivanisvili.

Status (literature): STILL OPEN (`catalog/openness/W001_unsolved_page.md`, block W001-Q6). Launched 2026-12-06 (note-writer +
constructor A). Claim tags: [proved] (with pointer), [conditional on X], [numerical] (evidence only), [failed], [to prove].

## 1. Source (verbatim)
F. Nazarov, "Unsolved problems", web page, Univ. of Wisconsin–Madison (undated; Internet Archive captures 2006-09-02, 2008-08-28,
2010-06-16, byte-identical), problem 6, anchor `unsolvedbody.html#pr6`,
https://web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html
(catalogue: `catalog/papers/W001.md`, W001-Q6; problem sheet `problems/N234-*/problem.tex`):

> 6) Variant of Turan's lemma
>
> Let I=[0,1]. Let E be a measurable subset of I of very small measure. Does there exist a function B(x) tending to 0 as x tends
> to 0 such that for any exponential polynomial P(t)=∑_{1≤k≤n}exp(iρ_{k}t), which is a linear combination of n arbitrary purely
> imaginary exponents (ρ_{k} belong to R), the maximum of |P| over the complement of E in I is at least e^{-B(|E|) n+o(n)} times
> the maximum over the entire I?

Origin: sup-norm form of remark (i) closing Nazarov's 1995 preprint of "Complete version of Turán's lemma for trigonometric
polynomials on the unit circumference" (published OTAA 113, 2000, without the remark): "I have no idea how to get the good estimate
for arbitrary exponential polynomials and sets E close to the whole interval I" (quoted from `catalog/openness/E1_uncertainty.md`,
P017 note; the preprint text is not stored locally).

## 2. Precise statement (fixed interpretation)
Notation. $\mathcal E_n$ = functions $P(t)=\sum_{k=1}^n c_ke^{i\rho_kt}$, $c_k\in\mathbb C$, $\rho_k\in\mathbb R$. For $P\ne0$ the
active frequencies are those with $c_k\ne0$ (distinct frequencies merged); spread $\Lambda(P)=\max\rho_k-\min\rho_k$ over active ones.
$I=[0,1]$; $|\cdot|$ = Lebesgue measure. $\sup_{I\setminus E}$ is the pointwise sup; the essential-sup reading gives the same
problem, because $N=\{t\in I\setminus E:|P(t)|>\operatorname{ess\,sup}_{I\setminus E}|P|\}$ is null and $E\cup N$ has the same measure.

**Problem Q6.** Are there $x_0>0$, $B:(0,x_0)\to(0,\infty)$ with $B(x)\to0$ ($x\to0+$), and $\epsilon_n=o(n)$ independent of
$P,E$, such that for all $n$, all $P\in\mathcal E_n$ and all measurable $E\subset I$ with $0<|E|<x_0$:
$$\sup_{I\setminus E}|P|\ \ge\ e^{-B(|E|)\,n-\epsilon_n}\sup_I|P| ?$$
Coefficients are arbitrary complex numbers (the page's formula omits them, the text says "linear combination").

Equivalent extremal function: $\mathcal M_n(x)=\sup\{\sup_I|P|/\sup_{I\setminus E}|P|:\ P\in\mathcal E_n\setminus0,\ |E|\le x\}$ and
$\beta(x)=\limsup_n\frac1n\log\mathcal M_n(x)$. Q6 $\iff$ $\beta(x)\to0$ as $x\to0+$ (take $B=\beta+$slack, $\epsilon_n$ from the
limsup; conversely $\beta\le B$). Equivalently (level-set form): for every $c>0$ there is $x_c>0$ with
$|\{t\in I:|P(t)|>e^{-cn-\epsilon_n}\sup_I|P|\}|\ge x_c$ for all $P\in\mathcal E_n$.
Regime-restricted versions: $\mathcal M_n(x;\kappa)$, $\beta(x;\kappa)$ = same with $\Lambda(P)\le\kappa(n-1)$ (note $|I|=1$).

## 3. Known results (with sources)
- **Nazarov's Turán lemma** (St. Petersburg Math. J. 5 (1994), Thm 1.5; TeX `data/pdf/arch_paper.tex`): real frequencies,
  $\sup_I|P|\le(A|I|/|F|)^{n-1}\sup_F|P|$ for measurable $F\subset I$, $A=316$. With $F=I\setminus E$: $\beta(x)\le\log A-\log(1-x)$,
  i.e. $B\to\log A\neq0$. Friedland, arXiv:2606.24823 (2026): modular proof, no sharp constant, no $B(0+)=0$.
- **Lower bound** [proved, elementary; turan-constant Lemma poly]: polynomial limits $P(u_\varepsilon)$ of
  $T_{n-1}(\frac{2t}{1-x}-1)$, $E=(1-x,1]$: $\mathcal M_n(x;\kappa)\ge T_{n-1}(\frac{1+x}{1-x})\ge\frac12\rho_x^{\,n-1}$ for every
  $\kappa>0$, where $\rho_x=\frac{1+\sqrt x}{1-\sqrt x}$. Hence any admissible $B$ satisfies $B(x)\ge\log\rho_x=2\,\mathrm{artanh}\sqrt x\ge2\sqrt x$.
- **Polynomial Remez inequality** (Remez 1936; sharp, measurable sets; complex coefficients via $\mathrm{Re}(\bar\xi Q)$): for an
  algebraic polynomial $Q$ of degree $\le N$, an interval $K$, $F\subset K$ with $|F|\ge(1-\varepsilon)|K|$:
  $\sup_K|Q|\le T_N(\frac{1+\varepsilon}{1-\varepsilon})\sup_F|Q|\le\rho_\varepsilon^{N}\sup_F|Q|$.
- **Periodic analogue** (P017, Nazarov 2000, Theorem): integer frequencies on $\mathbb T$, $\mu(E)\ge1/3$, $0\le q\le2$:
  $\|p\|_{L^q(\mathbb T)}\le e^{A(n-1)\mu(\mathbb T\setminus E)}\|p\|_{L^q(E)}$ ($A$ absolute, unspecified). With $q=2$ and
  Cauchy–Schwarz: $\sup_{\mathbb T}|p|\le\sqrt n\,e^{A(n-1)\mu(\mathbb T\setminus E)}\sup_E|p|$, i.e. $B(x)=Ax$ on $\mathbb T$.
- **Project results reused** (`paper/turan-constant/`, VERIFIED): Theorem A (factorization $P=Ce^{\beta z}QR$, Langer's lemma,
  far-zero and exponential-factor bounds; loss $(4r)^{n-1}e^{6.4\theta(n-1)+\Lambda|I|(2.3+\frac2\pi\log(1+\frac1{4\theta}))}$),
  Theorem A′ (sharp fixed-ratio rate $\rho(r)=2r-1+2\sqrt{r^2-r}$ in the regime $\Lambda|I|=o(n)$; note $\rho(\frac1{1-x})=\rho_x$),
  Makai–de Bruijn sharp power-sum factor $P_{m,n}=\sum_{j<n}2^j\binom{m+j}j$.
- **Best known before this target:** $\log\rho_x\le\beta(x)\le\log316-\log(1-x)$. For $E$ an end interval, the bound from Turán's
  power-sum theorem is $\limsup_nM_n(r)^{1/(n-1)}\le2r^r/(r-1)^{r-1}\to2$ as $r=\frac1{1-x}\to1$ (turan-constant Appendix A). **Correction
  (v2):** an unrefereed 2026 preprint (R. Zhang, arXiv:2607.10501v2, Thm 1.1: $|g(X)|\le Ck\,e^{4k\,\mathrm{arcosh}X}\|g\|_{L^2[-1,1]}$, $X\ge1$,
  arbitrary real frequencies; cited in turan-constant as \cite{Zh}) gives rate $\rho(r)^4\to1$, so the end-interval and interval cases of Q6
  hold **conditionally on that preprint** (constructor_A P4: $B=4L(x)$ for an end interval, $8\sqrt{2x/(1-x)}$ for any interval).

## 4. Case split / sub-questions
- (a) Moderate spread: $\Lambda(P)\,|E|=o(n)$ (contains $\Lambda\le Kn$). Polynomial-like at the scale of a window of length
  $h$ with $|E|\ll h\ll n/\Lambda$: factorization + measurable polynomial Remez. Tractable. Sub-question (a′): sharp rate
  $\log\rho_x$ when $\Lambda=o(n)$ (measurable analogue of Theorem A′).
- (b) Periodic: frequencies in $\omega\mathbb Z$, period $2\pi/\omega\le1$: reduce to $\mathbb T$ (P017). Tractable given P017.
- (c) $E$ an end interval / an interval, arbitrary frequencies: equivalent to $\lim_{r\to1+}\limsup_nM_n(r)^{1/(n-1)}=1$. Settled
  conditionally on Zhang's preprint (see §3 correction); unconditionally open.
- (d) Hard core: $\Lambda|E|\gtrsim n$ with no periodic structure; needs a "complete Turán lemma" for sparse exponential sums on
  intervals (Nazarov's remark (i)).
- (e) Counterexample search: fixed frequency sets (clusters, APs, geometric), convex optimisation of $\sup_{I\setminus E}|P|$
  subject to $P(t_*)=1$; compare $\frac1{n-1}\log$ ratio with $\log\rho_x$.

## 5. Forbidden / false routes
- Methods using only $n$ samples (Turán's power sums, Makai–de Bruijn, Lagrange at $n$ nodes): factor $\ge P_{0,n}=2^n-1$ even
  for $E=\emptyset$-limit; can never give $B(0+)=0$.
- Nazarov's measurable Turán lemma (any constant $A>1$): loses $A^{n-1}$ even when $|E|\to0$.
- Treating $P$ as a trigonometric polynomial of degree $\sim\Lambda/2\pi$: Remez loss $e^{c\Lambda|E|}$, useless when $\Lambda|E|\gg n$.
- Bounds via $\sum|c_k|$: coefficients are unbounded relative to $\sup_I|P|$ when frequencies coalesce.
- Crude oscillation bounds for the zero-free factor of the Hadamard factorization on a window of length $h$ cost
  $e^{c(\theta n+\Lambda h)}$: fine only for $\Lambda h\ll n$; this is why (a) needs $\Lambda|E|=o(n)$.
- "Generic" (independent) frequencies give only polynomial losses (equidistribution on $\mathbb T^n$, Gaussian tails), so a
  counterexample must be structured (polynomial-like, periodic, or multi-scale).

## 6. Claims ledger (initial; updates in §7)
- Q6-1 [to prove] Theorem 1 (moderate spread): explicit $\beta(x,\Lambda/n)\to0$ as $x(1+\Lambda/n)\to0$ with
  $\log\frac{\sup_I|P|}{\sup_{I\setminus E}|P|}\le n\,\beta$; in particular $B_K(x)=C(1+K)^{1/3}x^{1/3}$ on $\{\Lambda\le Kn\}$.
- Q6-2 [to prove] Theorem 2 (sharp polynomial-like rate): $\lim_{\kappa\to0}\beta(x;\kappa)=\log\rho_x$ for each $x\in(0,1)$.
- Q6-3 [to prove] Periodic case (b): $B(x)=2Ax$ (conditional on the P017 theorem, constant $A$ unspecified there).
- Q6-4 [to explore] cluster decomposition / two far clusters; isolate the smallest missing lemma for (d).
- Q6-5 [numerical] convex-optimisation search for frequency sets beating $\log\rho_x$ at small $x$.

## 7. Ledger update (constructor A, v3; details and proofs in `constructor_A.md`; nothing here has been audited)
(This ledger refines §4(d). Inside the hard core, Theorem M settles any bounded number of polynomial-like clusters. P8 settles dense
lattice-centred clusters with a bounded slow Lipschitz ratio. P9 and P10 settle any number of bounded-size clusters with comparable gaps.)
- Q6-1 → **T1/C1 [proved]**: local-window bound; on $\{\Lambda\le K(n-1)\}$, $B_K(x)=7.2\max\{\sqrt x,(Kx)^{1/3}\}$, $\epsilon_n=0$. Every
  counterexample needs $\Lambda(P)|E|\ge(c/7.2)^3(n-1)$, and $E$ of relative density $\ge\min\{\frac18,(c/7.2)^3\}$ in every window $K\ni t_*$ with $\Lambda|K|\le n-1$.
- Q6-2 → **T2 [proved]**: $\lim_{\kappa\to0}\limsup_n\frac1{n-1}\log\mathcal M_n(x;\kappa)=\log\rho_x$ (measurable $E$, polynomial-like regime).
- Q6-3 → **P3 [conditional on Nazarov's theorem on $\mathbb T$, OTAA 2000]**: frequencies in $\omega\mathbb Z$, $\omega\ge2\pi$: $B(x)=2Ax$, $\epsilon_n=\frac12\log n$.
- Q6-4 → **PV, CC, P6, P7 [proved]**: positive-variation bound for $\arg$ of an $n$-term sum; no near-cancellation between separated clusters on a
  set of positive measure; Q6 for (polynomial-like cluster + one outlier at any distance), $B=7.2\max\{\sqrt x,((25.8+4.44\kappa)x)^{1/3}\}$, and for
  two polynomial-like clusters at any distance, $B=O(x^{1/6})$, $\epsilon_n=o(n)$. Splitting lemma S [proved]: Q6 for two arbitrary groups of
  frequencies passes to their sum across any gap $>(16.3n+4.4\sigma_A+4.6\sigma_B)/\sqrt x$ (at the cost $\mathrm{poly}(n/x)$ and $x\mapsto x+\sqrt x$ on one side).
- **RF, Theorem M [proved]** (`constructor_A.md` §5ter): *relative freezing* — for $k$ groups across gaps $\gamma\ge C_k(n+\max\sigma_g)$, off a set of
  measure $2|E|+O_k((n+\sum\sigma_g)/\gamma)$ every group is $\le\Gamma_k\sup_{I\setminus E}|P|$ (weak type (1,1) for $Q'/Q$ + Nazarov's Turán lemma + Ingham).
  By induction on $m$: **Q6 holds for every fixed number $m$ of polynomial-like clusters at arbitrary positions**, measurable $E$, with some
  $B_m(0+)=0$ and $\epsilon_n=O_m(1)$ (constants $e^{O(m^2)}$; not uniform in $m$).
- **P8 [proved]** (`constructor_A.md` §5quater; *envelope argument*): lattice-centred clusters in **any number**, $P(t)=\Phi(Dt,t)$ with
  $\Phi(\theta,s)=\sum_{j<m}e^{ij\theta}h_j(s)$, $m-1\le\kappa(n-1)$. If $\sup|\partial_s\Phi|\le L_0\max|\Phi|$, then Q6 holds for all $D$ with $B=O_{\kappa,L_0}(x^{1/6})$ and $\epsilon_n=\log2$
  (one full period inside the region where the envelope is near its maximum, plus C1 on that period). This covers $A(e^{iDt})+tB(e^{iDt})$ ($L_0=2$),
  common inner gaps, polynomial slow parts, and $A(e^{iDt})+B(e^{iD't})$ with $|D'-D|\le\frac1{m-1}$ (the last modulo a standard multiplier bound).
- **P9 [proved]** (§5quater; $L^2$ form): **any number of bounded-size clusters on a lattice, all $D$**. Take $P=\sum_{j<m}e^{ijDt}h_j$ with
  $h_j\in\mathcal E_{s_0}$, frequencies in $[0,\Lambda_0]$, $m-1\le\kappa(n-1)$. Then Q6 holds with $B=O(x^{1/6})$ and $\epsilon_n=\frac12\log n+O_{s_0}(1)$, for
  $s_0\lesssim\log(1/x)$. Ingredients: exact orthogonality over one period, Hilbert's inequality for the slow cross terms, a Turán-based Nikolskii
  inequality and a Markov inequality for one cluster, and C1 on good periods.
- **P10 [proved; condensed]**: the same for bounded-size clusters at arbitrary real positions with comparable gaps (min gap $\gamma$, spread
  $\le\kappa'(k-1)\gamma$), for every $\gamma$. It replaces orthogonality and Hilbert's inequality by the Montgomery–Vaughan mean value theorem and their
  generalized Hilbert inequality.
- **P4/P5 [conditional on an unrefereed 2026 preprint, arXiv:2607.10501v2]**: $E$ an interval: $B=8\sqrt{2x/(1-x)}$ ($4L(x)$ at an end); $E$ a union of $\le m$ intervals: $B_m=8\sqrt3(4x)^{1/(2m)}$.
- **E [proved, given Erdélyi's Nikolskii inequality]**: Q6 $\Leftrightarrow$ the $L^2$ concentration bound on an interval (Nazarov's remark (i)).
- **L0 [proved, elementary]**: geometric-mean version with $B=6.76\,x/(1-x)$; does not imply Q6.
- Q6-5 → **[numerical]**: SOCP + superlevel-set alternation, $n\le8$, $x\in\{0.01,0.04\}$, five frequency families: all optima found are single
  (end) intervals; ratios exceed $T_{n-1}(\frac{1+x}{1-x})$ only through far outliers, by $\le15.1\%$ (at $n=6$, $x=0.01$). Three lattice clusters
  ($n=6,8$, $x=0.01$): ratios $\le0.962\,T$; at large gaps the optimiser uses fast-scale combs, still $25$–$35\%$ below $T$.
- **Open (remaining gap):** unboundedly many clusters at mutually comparable separations (no gap dominating the spreads it separates), measurable $E$
  with $\Lambda|E|\gtrsim n$, non-periodic $P$. At any scale with comparable gaps, clusters must have size $\gtrsim\log(1/x)$ (P9, P10); otherwise the
  arrangement must be multi-scale (unboundedly many super-clusters across large gaps). A concrete instance is
  $P=\sum_{j<m}e^{ijDt}h_j$ with polynomial-like $h_j\in\mathcal E_s$, $s\asymp m\asymp\sqrt n$, $s\gg\log(1/x)$, $s/x\ll D\ll e^{Cs}$.
  ($A(e^{iDt})+tB(e^{iDt})$ and two-term clusters with irregular gaps, proposed earlier as open, are settled by P8 and P9.) Equivalently (Prop. E),
  the gap is the $L^2$ concentration bound in that regime. Missing ingredient: a complete Turán lemma at the fast (Ingham) scale compatible with
  relative freezing, or, on lattices, an $L^2$ concentration bound for the slow vector $(h_j(s))_j$ that is uniform in the cluster size.
