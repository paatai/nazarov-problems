STATUS (2026-12-09 03:47 PT): VERIFIED (hostile + blind), second pass: Theorem B1 (fixed sets, uniformly, polynomial rate, no Bourgain; the qualitative statement was the paper's Thm 1.9(b)), Corollaries B2, B2′ (restricted m-range), Theorem B4/B4′ (bounded-rank Bohr-type sets; the paper's §11 test family settled) (AUDIT.md). N233 PARTIAL; adaptive sets open.
# NOTE — random-sparse-zygmund (W001-Q5, problem N233)

Locked note (first version 2026-12-07, written by the note-writer / constructor A). Sources: `catalog/papers/W001.md`
(block W001-Q5), `catalog/openness/W001_unsolved_page.md` (block W001-Q5), `problems/N233-*/problem.tex`; related project work
`targets/zygmund-union/` and `paper/zygmund-union/main.tex` (FINAL, verified), cited below as [ZU].

## 1. Source (verbatim)
F. Nazarov, *Unsolved problems*, web page, Univ. of Wisconsin–Madison, `unsolvedbody.html`, problem 5 (anchor `#pr5`);
Internet Archive captures 2006-09-02, 2008-08-28 (https://web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html),
2010-06-16, byte-identical (md5 c2c34084…). Verbatim (HTML superscripts written `^{}`, original spelling):

> 5) Polynomials with random sparce spectrum
>
> Let 1/2<p<1. Let I=[0,2π]. Let A be a random subset of the set 1,2,...,n with n^{p} elements. Is it true that there exists a
> positive function F independent of n such that, with probability 0.99, for any trigonometric polynomial P with spectrum A and
> for any measurable subset E of I of positive measure, the integral of |P|^{2} over E is at least F(|E|) times the integral of
> |P|^{2} over I?

## 2. Precise statement (interpretation fixed)
Notation. $\mathbb T=\mathbb R/\mathbb Z$ with Lebesgue measure $\mu$ ($\mu(\mathbb T)=1$), $e_r(x)=e^{2\pi i r x}$,
$\hat\chi_E(r)=\int_E e_{-r}\,d\mu$. For $\Lambda\subset\mathbb Z$: $L^2_\Lambda$ = functions with spectrum in $\Lambda$;
$T_E=P_\Lambda\chi_E|_{L^2_\Lambda}$ (matrix $(\hat\chi_E(\lambda'-\lambda))$), $C(E,\Lambda)=1/\min\sigma(T_E)\in[1,\infty]$ = best constant in
$\|f\|^2\le C\int_E|f|^2d\mu$ ($f\in L^2_\Lambda$). $N_\Lambda(r)=\#\{(\lambda,\lambda')\in\Lambda^2:\lambda-\lambda'=r\}$, $R(\Lambda)=\sup_{r\ne0}N_\Lambda(r)$.
$\mathcal A_k$ = unions of at most $k$ closed arcs. Change of variables $t=2\pi x$: the page's condition with $F$ is the condition below with
$\tilde F(m)=F(2\pi m)$; we always work with $\tilde F$ on $(0,1]$ and drop the tilde.

Probability space. $\frac12<p<1$ fixed; $N=N_n=\lfloor n^p\rfloor$; $A=A_n$ uniform among the $\binom nN$ subsets of $\{1,\dots,n\}$ with $N$ elements
("with $n^p$ elements" read as $\lfloor n^p\rfloor$; any $N\asymp n^p$ gives the same question, see A0 in `constructor_A.md`).
"Spectrum $A$" read as spec$\,P\subset A$ (all $P\in L^2_A$; spec $=A$ exactly gives the same infimum by continuity).

**Question Q.** Is there $F:(0,1]\to(0,\infty)$ and $n_0$ such that for every $n\ge n_0$,
$$\mathbb P\bigl[\ \forall E\subset\mathbb T\text{ measurable},\ \mu(E)>0:\ C(E,A_n)\le 1/F(\mu(E))\ \bigr]\ \ge 0.99\ ?$$
Quantifiers: $F$ first (independent of $n$), then $n$, then the event (one event for all $E$ and all $P$ simultaneously, $E$ chosen
after $A_n$). Since $C(E,A)$ is nonincreasing in $E$, WLOG $F$ nondecreasing, and Q ⟺ for every $m\in(0,1)$:
$\sup_{n\ge n_0}\ q_{0.99}\bigl(\sup_{\mu(E)=m}C(E,A_n)\bigr)<\infty$ *with a common $n_0$*, where $q_{0.99}$ = 0.99-quantile; equivalently
(the event is monotone in $m$) one needs, for each $n\ge n_0$, a single event of probability $\ge0.99$ on which all $m$ are controlled.
Small $m$ relative to $n$ is harmless: for every $A$ with $\#A=N$, $C(E,A)\le\frac2m(\frac{28}m)^{2N-2}$ (Nazarov–Turán, [ZU, Lemma 2.4]),
so for each fixed $m$ only $n\to\infty$ matters (A0).

Variants. (Q$_{\rm w}$) "for each fixed $m$, w.h.p." (weaker, $n_0=n_0(m)$); (Q$_k$) $E$ restricted to $\mathcal A_k$ or to preimages
$\{x:Dx\in F\}$, $F\in\mathcal A_k$ ("periodized $k$-arc sets"); (Q$_{\rm fix}$) $E$ fixed (independent of $A_n$).

## 3. Known results (citations; exact forms)
- $p<\frac12$ (openness check remark; elementary + Nazarov): w.h.p. $R(A_n)\le R(p)$, hence by Nazarov [N93, Thm 3.6]
  $C(E,A_n)\le\exp\{B(\varepsilon,R)\mu(E)^{-2-\varepsilon}\}$: positive answer. $p=1$: false (Fejér kernels). For $\frac12<p<1$:
  $\mathbb E N_{A_n}(r)\approx n^{2p-1}(1-|r|/n)\to\infty$, so [N93, Thm 3.6] does not apply.
- Nazarov [N93] = *Local estimates for exponential polynomials…*, Algebra i Analiz 5 (1993) no. 4, 3–66; Thm 3.6 (for $R(\Lambda)<\infty$);
  Cor. 3.5′ (local estimate used in the expansion scheme); Thm 1.4 (Turán lemma: $\sum|c_k|\le(14/\mu(e))^{n-1}\sup_e|p|$ for $n$-term $p$).
  The expansion scheme with an abstract bad-subspace hypothesis is [ZU, Prop. 3.4] ((N1) large sets + (N2) bounded bad subspace ⟹ bound).
- Bourgain [B89, Thm 1] (Acta Math. 162 (1989) 227–245): for $q>2$ and a uniformly bounded orthonormal system of size $n$, a generic subset of
  size $\lfloor n^{2/q}\rfloor$ is $\Lambda(q)$ with constant $C(q)$. Selector/expectation form (Talagrand, Acta Math. 175 (1995) 273–300,
  Thm 1.1 and §2, (2.4)–(2.6)): $\xi_i$ i.i.d. selectors of mean $n^{2/q-1}$ ⟹ $\mathbb E\sup_{\|a\|_2\le1}\|\sum\xi_ia_i\varphi_i\|_{q,1}\le K(q)$.
  Consequence: $A_n$ is $\Lambda(q)$ for every $q<2/p$ with constant $\le C(q)$ with probability $\ge 0.999$ (Markov + coupling; A1), which gives
  $C(E,A_n)\le2$ for $\mu(E)\ge1-c(p)$ (openness check; [N233 problem.tex]).
- Mikheev (Mat. Sb. 98 (1975)), as quoted in [N93 §3.4]: uniform integrability of $|f|^2$ on $L^2_\Lambda$ ⟹ $C(E,\Lambda)<\infty$ for each $E$
  (qualitative). Mandelbrojt-type theorem quoted in Nazarov (Zap. POMI 201 (1992) p. 122; P004-Q3 block): $\#(\Lambda\cap[k-N,k+N])\le CN^\alpha$
  ⟺ (for arcs $J$) $\|f\|^2\le\exp\{C|J|^{-\alpha/(1-\alpha)}\}\int_J|f|^2$ — gives single arcs for $A_n$ with $\alpha=p$ (non-polynomial).
- [ZU] (verified): for unions of two Zygmund spectra: $k$-arc and periodized-$k$-arc bounds; essential spectrum $\subset[\mu-s(E),\mu+s(E)]$
  for fixed $E$; equivalence of the uniform bound with a uniform count of small eigenvalues and with $\sup_k$ of optimal $k$-arc constants
  (extremal sets for $\Lambda\subset[a,a+n]$ lie in $\mathcal A_n$). The random problem is "a union of $\asymp n^{p-1/2+o(1)}$ random Zygmund sets".
- Kovrijkine (thesis 2000; arXiv:math/0212129): Zygmund-type theorems for relatively dense sets/lacunary spectra; nothing random.
- Neighbouring open problems: P005-Q3 (union of two Zygmund spectra), P004-Q3 (Kislyakov-type: $\Lambda(p)$ ⟹ uniform log-integrability?).
  If P004-Q3 held in the form "$\Lambda(q)$ ⟹ $C(E,\Lambda)\le F(\mu(E))$", Q would follow (A1). No literature on the random model
  (openness check 2026-12-06: arXiv, OpenAlex).

## 4. Case split
1. Reductions: models (uniform $N$-subset vs. i.i.d. selectors), small $m$ (Turán fallback), Q ⟺ (N1)+(N2) w.h.p.
2. Large sets $\mu(E)\ge1-c$: via $\Lambda(q)$ (Bourgain) — known in substance.
3. Lower bounds on any admissible $F$ (arithmetic progressions / runs inside $A_n$).
4. Arcs, $k$ arcs, periodized $k$-arc sets: local sparsity of $A_n$ at frequency scales $\le n^{1-p-\varepsilon}$ (bounded clusters).
5. Fixed $E$ and compact families of $E$ (in $L^1$): approximation by $k$-arc sets + $\Lambda(q)$.
6. General $E$ (fine structure at scales $\le n^{-(1-p)}$): uniform bad-subspace count (N2) — the core; or a counterexample.

## 5. Forbidden / false routes
- Hilbert–Schmidt count (Nazarov's step (i)): $\|Q_E\|_{HS}^2=\sum_{r\ne0}N_A(r)|\hat\chi_E(r)|^2\approx n^{2p-1}\mu(E)(1-\mu(E))$ → unbounded bad dimension.
- Bounded clusters with bounded cross multiplicity ([ZU, Lemma 5.1]) are impossible: pairs inside clusters of size $\le J$ number $\le NJ\ll N^2$, so
  almost all representations of almost all $r$ are cross pairs.
- $\Lambda(q)$ + Hölder alone gives only large sets; Mikheev is non-quantitative.
- Union bounds over $E$: the entropy of $E$ at resolution $1/n$ ($\asymp n$ bits) exceeds the randomness of $A_n$ ($\asymp n^p\log n$ bits);
  concentration for fixed $E$ cannot be union-bounded over all $E$.
- Exact sumsets/cubes/GAPs inside $A_n$: a pattern of size $s$ with $d$ free integer parameters occurs only if $s(1-p)<d+1$; products
  $\prod_k(1-e_{d_k})$ of unbounded length (Riesz-type concentration) are not available.
- Operator-norm smallness of $Q_E$: impossible ($\|Q_E\|\ge s(E)$ from two-point sets); one must count eigenvalues.

## 6. Claims ledger (launch plan; statuses updated after constructor A, see `constructor_A.md`)
| # | Claim | Status | Where |
|---|---|---|---|
| R1 | Reductions: model change, monotonicity, Turán fallback for small $m$; Q ⟸ (BS) (uniform small-eigenvalue count, prob. ≥0.991) and Q ⟹ (BS); Q ⟺ Q for unions of $\le n-1$ arcs (bathtub) | [proved] (Q ⟸ (BS) modulo [ZU, Prop. 3.4] and B89/T95) | A0.1–A0.5 |
| R2 | Large sets: w.p. ≥0.999, $C(E,A_n)\le2$ if $\mu(\mathbb T\setminus E)\le(2C_q^2)^{-q/(q-2)}$, $2<q<2/p$ | [proved modulo B89/T95] | A1 |
| R3 | Necessary decay: w.h.p. $\sup_{\mu(E)=m}C(E,A_n)\ge\gamma_\ell m^{-(2\ell-1)}$, $\ell=\ell_2=\lceil2/(1-p)\rceil-1\ge4$ (periodized arcs on APs); $\ell_1=\lceil1/(1-p)\rceil-1$ for single arcs; so $F(m)\le\gamma_{\ell_2}^{-1}m^{2\ell_2-1}$ | [proved] | A2 |
| R4 | Local sparsity of $A_n$ (bounded clusters at scales $\le n^{1-p-\varepsilon}$ in all residue classes; interval counts) | [proved] | A3 |
| R5 | Periodized $k$-arcs: on one event of prob. →1, $C(E,A_n)\le 2/c_s(\mu(E))$ for $E=\{Dx\in F\}$, $F\in\mathcal A_k$, $k\le\kappa(m,n)$, $\kappa\ge c(m)n^{1-p-\varepsilon}/\log n$; hence Q restricted to periodized $k$-arc sets for every $k$ | [proved] | A4.1–A4.2 |
| R5′ | Same for $k\le c(m)n^{(3(1-p)-\varepsilon)/2}$ via Zygmund windows, bound $4/c_*(m)$ | [proved modulo N93 Thm 3.6, B89/T95] | A4.4 |
| R6 | Sharp exponents for fixed $m$: arcs $m^{-(2\ell_1-1)}$, periodized arcs $m^{-(2\ell_2-1)}$, up to $p$-constants, when $j/(1-p)\notin\mathbb Z$ (note: $\ell_1=\lfloor1/(1-p)\rfloor$ in that case) | [proved] | A4.3 |
| R7 | Fixed $E$, $L^1$-compact families, and any $E$ with Fourier tail $\le\theta_s(m)$ beyond $n^{1-p-\varepsilon}/s$: bound $2/c_s(\mu(E))$ | [proved modulo B89/T95] | A5 |
| R8 | General $E$: Q open. Missing lemma (ML) = uniform small-eigenvalue count for "fine" sets, equivalent to Q; first open family: unions of $n^{3(1-p)/2}\ll k\le n-1$ arcs that are not dilates; Conjecture B (bounded patterns) | [open] | A6 |
| R9 | Numerics for $\inf_E\lambda_{\min}(T_E)$ vs. $n$ ($n\le16000$) | [numerical, evidence only] | A7 |
