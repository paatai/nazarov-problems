STATUS (2026-12-08 08:24 PT): VERIFIED (hostile + blind): (B_α) ⇒ (U_α) (routine); separated bumps in (U_α) with E_k ≍ k^{−2α}; cusp not in (U_α) for 0 < α < 1; no characterisation by (E_k) alone. N186 PARTIAL; Conjecture D (local characterisation) and α ≥ 1 cusp open.

# Target factory-moments — Bernoulli factories with a finite α-th moment of the number of tosses (P047-Q2, problem N186)

Author: Curated by Paata Ivanisvili. Locked note (note-writer, first version 2026-12-08).
Status (literature): PARTIALLY SOLVED (catalog/openness/G_prob_comb.md, block P047-Q2). Launched 2026-12-08 (note-writer +
constructor A). Claim tags: [proved] (with pointer), [conditional on X], [numerical] (evidence only), [failed], [to prove].
Status (this target): constructor A proves the "if" half of the suggested conjecture (Theorem A) and **refutes the "only if"
half** (Theorem B); for 0 < α < 1 it shows that no condition on the best-approximation numbers E_k(f) alone can characterize
the uniform-moment class (Proposition C). All pending hostile audit, blind reconstruction and a novelty check. See §6.

## 1. Source (verbatim, exact locations)
O. Holtz, F. Nazarov, Y. Peres, *New coins from old, smoothly*, Constr. Approx. 33 (2011), no. 3, 331–363; arXiv:0808.1936v3
("HNP"). TeX: `data/src/P047/smooth.tex`; page numbers of the arXiv v3 PDF (`data/pdf/P047.pdf`); one shared counter for
definitions/results/lemmas/theorems.

**The question** (Section 7 "Further questions and remarks", last paragraph, p. 28; TeX l. 1831–1837):
> Finally, we note that that for any $\alpha>0$, it is natural to ask which functions $f$ can be simulated with a finite
> $\alpha$ moment, i.e., when is there a simulation algorithm for an $f(p)$-coin such that the number $N$ of tosses of
> $p$-coins and fair coins it uses satisfies $${\mathbf E}_p(N^\alpha) \; ( = \sum_{n=1}^\infty n^\alpha \P_p (N>n) )\; <\;
> \infty.$$ We suspect that the precise criterion should involve the Besov smoothness of $f$, with proper attention to
> boundary effects; see, e.g.,~\cite[pp.\ 54--57]{DeVoreL} for the definition and basic properties of Besov spaces.

(`\cite{DeVoreL}` = DeVore–Lorentz, *Constructive Approximation*, 1993.) The parenthetical identity is off by one power:
$\mathbf E_pN^\alpha=\sum_{n\ge0}((n+1)^\alpha-n^\alpha)\,\P_p(N>n)$, which is $\asymp_\alpha\sum_{n\ge1}n^{\alpha-1}\P_p(N>n)$
(plus $\P_p(N>0)\le1$). Finiteness is the same for both forms only after this correction.

**Model and rate** (Section 1, Definition 1, p. 2; TeX l. 168–174, 211–217):
> Given a coin with unknown probability of heads $p\in [0,1]$, as well as a fair coin, we would like to simulate a coin with
> probability of heads $f(p)$ where $f:[0,1] \to (0,1)$ is a known function. This means that we are allowed to toss the
> original $p$-coin and the fair coin $N$ times each, where $N$ is an almost surely finite stopping time [...]

> **Definition 1.** Given a simulation algorithm, its *simulation rate* is the probability $\P_p(N>n)$ that the number of
> required inputs exceeds $n$. (Each input is a toss of a $p$ coin and a toss of a fair coin). If a simulation algorithm with
> $\P_p(N>n)= O(\psi_n(p))$ exists, we say that the function $f$ *can be simulated at the rate* $\psi_n(p)$.

**$\Delta_n$** (abstract and Result 6, p. 5): $\Delta_n(x):=\max\{\sqrt{x(1-x)/n},\,1/n\}$.

**Result 3** (Nacu–Peres reduction, p. 3; TeX l. 265–285): polynomials
$g_n=\sum_k\binom nk a(n,k)x^k(1-x)^{n-k}$, $h_n=\sum_k\binom nk b(n,k)x^k(1-x)^{n-k}$ with
> (i) $0\le a(n,k)\le b(n,k)\le 1$; (ii) $\binom nk a(n,k)$ and $\binom nk b(n,k)$ are integers; (iii) $g_n(p)\le f(p)\le
> h_n(p)$; (iv) for all $m<n$ we have $g_m\preceq_n g_n$ and $h_m\succeq_n h_n$; (v) $h_n(p)-g_n(p)=\P_p(N>n)$.
> Conversely, if there exist polynomials $g_n$, $h_n$ [...] satisfying (i)–(iv) with $\lim_n h_n(p)-g_n(p)=0$ for all
> $p\in D$, then there exists an algorithm [...] where the random time $N$ satisfies $\P_p(N>n)=h_n(p)-g_n(p)$.

and (p. 4; TeX l. 292–300): with a fair coin "(ii) above is replaced by **(ii′)** $\binom nk a(n,k)$ and $\binom nk b(n,k)$ are
integer multiples of $2^{-n}$ [...] given polynomials $g_n,h_n$ that satisfy requirements (i), (iii) and (iv), we can round
[...] this will only add at most $2^{1-n}$ to the gap $h_n-g_n$." ($q\preceq_n r$: $r-q$ has nonnegative degree-$n$ Bernstein
coefficients, Definition 2, p. 3.) A complete proof of the fair-coin form (both directions) is Proposition 2.4 of the project
paper `paper/bernoulli-factory/main.tex` (audited, FINAL).

**Lemma 4** (series form, p. 4): consistent lower approximants with $0\le f-g_n\le\psi_n$ exist iff $f=\sum_nF_n$,
$F_n\in\mathcal B^+_n$, $\sum_{n>N}F_n\le\psi_N$.
**Theorem 8** (p. 6): for $\alpha\notin\mathbb N$, $f\in C^\alpha[0,1]$ iff $f$ can be simulated at the rate $\Delta_n^\alpha$
("Precisely, there exist polynomials $g_n$ and $h_n$ satisfying conditions (i), (ii'), (iii) and (iv) [...] and
$h_n(x)-g_n(x)=O((\Delta_n(x))^\alpha)$ uniformly in $[0,1]$").
**Lemma 9** (p. 6): it suffices to construct $g_n,h_n$ along $n\in b^{\mathbb N}$; bound (7) = $h_n-g_n=O(\Delta_n^\alpha)$.
**Result 11** (Lorentz 1963, Thm 3; p. 7; TeX l. 566–579): for $r\ge1$, $H>0$ there is $K_r=K_r(H)$ such that if $\Omega$ is
increasing, positive, $\Omega(2h)\le H\Omega(h)$, then every Bernstein-positive $P_n$ of degree $n$ with
$P_n(x)\le\Omega(\Delta_n(x))$ on $[0,1]$ satisfies $|P_n^{(r)}(x)|\le K_r\Delta_n(x)^{-r}\Omega(\Delta_n(x))$ on $[0,1]$.
**Theorem 13** (p. 9): rate $\Delta_n^{r+1}$ (lower approximants suffice) ⇒ $f^{(r)}$ Zygmund.
**Results 6 and 33** (pp. 5, 28; DeVore–Lorentz Ch. 8 Thm 6.3): unconstrained degree-$n$ approximation at the rate
$\Delta_n^{2\alpha}$ characterizes $C^\alpha$ ($\alpha\notin\mathbb N$), resp. $C^{\alpha*}$ ($\alpha\in\mathbb N$).

## 2. Precise statements (notation fixed here)
Model: HNP's (each round = one $p$-toss and one fair toss; $N$ = number of rounds). $E_k(f)=\inf_{P\in\Pi_k}\|f-P\|_{C[0,1]}$.
For $\alpha>0$ and continuous $f:[0,1]\to(0,1)$:
- **(U$_\alpha$) uniform version:** some factory for $f$ has $\sup_{p\in[0,1]}\mathbf E_pN^\alpha<\infty$.
- **(P$_\alpha$) pointwise version:** some factory for $f$ has $\mathbf E_pN^\alpha<\infty$ for every $p\in[0,1]$.
- **(B$_\alpha$) Besov condition:** $\sum_{k\ge1}k^{2\alpha-1}E_k(f)<\infty$ (equivalently $\sum_j4^{j\alpha}E_{2^j}(f)<\infty$,
  since $E_k$ is nonincreasing). By the Ditzian–Totik direct and inverse theorems (DT, *Moduli of Smoothness*, 1987, Ch. 7;
  theorem numbers to be checked) and Hardy's inequality this is $\sum_j2^{2\alpha j}\omega^r_\varphi(f,2^{-j})<\infty$,
  $r>2\alpha$, $\varphi(x)=\sqrt{x(1-x)}$: the DT–Besov space $B^{2\alpha}_{\infty,1}(\varphi)$ ("boundary effects" are
  built into $\varphi$; the DT scale $\varphi(x)/k+1/k^2$ at degree $k$ is $\asymp\Delta_{k^2}(x)$).
- **Suggested conjecture (S$_\alpha$)** (openness block / task): (U$_\alpha$) ⟺ (B$_\alpha$).
- Reformulation (Result 3 with (ii′) + rounding): (U$_\alpha$) ⟺ there are $g_n,h_n$ with (i), (iii), (iv) and
  $\sup_p\sum_nn^{\alpha-1}(h_n-g_n)(p)<\infty$; (P$_\alpha$) the same with "for every $p$" in place of $\sup_p$.
- Interpretation choices: fair-coin model (ii′) (the literal (ii) forces $h_n(0)-g_n(0)=1$, see N185 note §2(b), hence
  $\mathbf E_0N^\alpha=\infty$ for every $f$ with $0<f(0)<1$ — so (ii) cannot be meant); $f$ continuous (necessary already for a
  factory, Keane–O'Brien).

## 3. Known results (checked in the sources unless stated)
- Keane–O'Brien (ACM TOMACS 4 (1994) 213–219): a factory exists iff $f$ is continuous (as quoted in HNP, abstract and p. 2).
- Nacu–Peres (Ann. Appl. Probab. 15 (2005) 93–115; arXiv math/0309222, read in /tmp): Proposition 22 (finite $k$-th moment on an
  open $S\subset(0,1)$ with $\lim_n\mathbf E_pN^k1(N>n)=0$ uniformly ⇒ $f\in C^k(S)$); Proposition 23 ($\sup_{p\in I}\mathbf E_pN<\infty$
  on a closed $I\subset(0,1)$ ⇒ $f$ Lipschitz on $I$); Question 3 ("uniformly bounded $k$th moment iff $k$ continuous
  derivatives?"). Their model uses $p$-coins only and $S\subset(0,1)$.
- HNP Theorem 8 (and, for integer exponents, the project's verified theorem `paper/bernoulli-factory` Thm 1.1): $f\in C^\beta$
  (resp. $C^{\beta*}$) gives $\P_p(N>n)\le C\Delta_n(p)^\beta\le Cn^{-\beta/2}$, hence **(U$_\alpha$) for every $\beta>2\alpha$**
  (this is the only pointwise result listed in the openness block; it is in fact uniform).
- J. Taylor, arXiv:2610.38964 (28 Oct 2026, unrefereed; read in /tmp). Convention: $N$ counts input tosses only, fair coins free
  (HNP's rounds count both). Theorem 1.1: for continuous $f$ with values in $(0,1)$ and $q>0$,
  $\sup_p\P_p(N>n)=O(n^{-q})$ for some enterprise ⟺ $E_k(f)=O(k^{-2q})$; the sufficiency is by an *oblivious* mixture
  (Lemmas 3.1 "Bernstein inversion", 3.2 "mixing signed corrections", Prop. 3.3); the necessity (Prop. 4.3) holds for adaptive
  enterprises. Consequences for (U$_\alpha$) (openness block): $E_k(f)=O(k^{-2q})$ for some $q>\alpha$ ⇒ (U$_\alpha$) (in his
  convention), and (U$_\alpha$) ⇒ $E_k(f)=O(k^{-2\alpha})$ (Markov; transfers to HNP's model because an HNP factory is an
  enterprise in his sense with the same number of $p$-tosses).
- Other factory-efficiency literature (Mendo 2019 power series; Huber 2016 linear functions; Łatuszyński–Kosmidis–
  Papaspiliopoulos–Roberts 2011; Morina–Łatuszyński–Nayar–Wendland 2022): specific classes/algorithms, no Besov-type moment
  criterion (per openness block; not re-checked here).
- No paper restates the moment question after HNP (openness block, searches of 2026-12-06).

## 4. Case split / sub-questions
- S1 (uniform sufficiency): (B$_\alpha$) ⇒ (U$_\alpha$). Expected routine (Taylor's mixture with summable budgets; or a
  Nacu–Peres/HNP sandwich with a constant barrier).
- S2 (uniform necessity): is (B$_\alpha$) necessary for (U$_\alpha$)? Key issue: $\sup_p$ and $\sum_n$ do not commute; a
  function with infinitely many separated features at different scales can keep every single $p$ cheap.
- S3: is (U$_\alpha$) determined by the sequence $(E_k(f))_k$ at all?
- S4: the right criterion — conjecturally a "sup-outside" (uniformly local, Triebel–Lizorkin-type) condition, e.g.
  $\sup_p\sum_nn^{\alpha-1}e_n(f;p)<\infty$ for a suitable local approximation error $e_n(f;p)$ at $p$ at scale $\Delta_n(p)$.
- S5 (pointwise): (P$_\alpha$); only second-order pointwise information is visible to cheap arguments (see constructor_A §6).
- S6 (endpoints): uniform moments do not see the endpoint gain of $\Delta_n$; pointwise at $p\in\{0,1\}$ much less smoothness
  should suffice.

## 5. Forbidden / false routes
- Interchanging $\sup_p$ and $\sum_n$ (i.e. replacing (U$_\alpha$) by $\sum_nn^{\alpha-1}\sup_p\P_p(N>n)<\infty$): the latter is
  essentially (B$_\alpha$), and Theorem B shows it is strictly stronger than (U$_\alpha$).
- Controlling a Bernstein-positive polynomial near $p$ by its value at $p$: false in general ($p_{n,0}$ is $2^{-n}$ at $1/2$ and $1$ at $0$);
  only Gaussian-tail-type localization at scale $\Delta_n$ is available, with losses.
- A constant (global) barrier $\pm c_n$ suffices for S1 but cannot produce localized tails (needed for S2/S4).
- Lorentz operators / the Bernstein operator at integer smoothness (logarithmic saturation; N185 note §5).
- The literal condition (ii) (integers instead of multiples of $2^{-n}$): trivially false at $p=0$.
- HNP's parenthetical $\sum n^\alpha\P_p(N>n)$ (one power too many).

## 6. Claims ledger
All [proved] items are written by constructor A in `constructor_A.md`; none is audited or blind-reconstructed yet.
- FM1 (S1) **Theorem A**: (B$_\alpha$) ⇒ (U$_\alpha$) in HNP's model, with $\sup_p\P_p(N>n)\le C\sum_{m\in\mathcal L,\,m>n/2}\varepsilon_m(f)+2^{1-n}$
  ($\varepsilon_m$ = a weighted local approximation number, bounded by best-approximation errors in Lemma A1) — [proved, pending
  audit] constructor_A.md §2. Novelty: weak (in Taylor's convention it follows from his Prop. 3.3 mechanism with summable budgets);
  the HNP-model statement and the sandwich proof appear new.
- FM2 (S2) **Theorem B**: for every $\alpha>0$ there is $f:[0,1]\to(0,1)$ (a series of separated smooth bumps of width
  $w_j=2^{-j}$ and height $\varepsilon w_j^{2\alpha}$) with (U$_\alpha$), but $E_k(f)\ge ck^{-2\alpha}$ for all $k$; hence
  $\sum k^{2\alpha-1}E_k(f)=\infty$. **The "only if" half of (S$_\alpha$) is false.** — [proved, pending audit]
  constructor_A.md §4 (localized one-bump sandwich, Lemma B1; Stechkin-type lower bound, Theorem B(b)).
- FM3 (S3) **Proposition C** ($0<\alpha<1$): $f_0=\frac12+c|x-\frac12|^{2\alpha}$ has $E_k(f_0)\asymp k^{-2\alpha}$ and fails
  (U$_\alpha$) (indeed every factory with $\sup_p\P_p(N>n)=O(n^{-\alpha})$ has $\mathbf E_{1/2}N^\alpha=\infty$); with FM2 (whose $f$ also has
  $E_k\asymp k^{-2\alpha}$), **(U$_\alpha$) is not determined by $(E_k(f))_k$** — [proved, pending audit] constructor_A.md §5
  (uses HNP Result 11 = Lorentz 1963 Thm 3).
- FM4 Weighted Bernstein bound $|Q^{(s)}(u)|\le C'_s\|Q\|\Delta_{d^2}(u)^{-s}$ for $Q\in\Pi_d$ — [proved] constructor_A.md Lemma 0.1
  (from Bernstein's inequality on intervals and Markov's inequality).
- FM5 Conjecture D (S4): (U$_\alpha$) ⟺ (L$_\alpha$): $\sup_p\sum_\ell2^{\ell\alpha}e_{2^\ell}(f;p)<\infty$, where $e_n(f;p)$ is the local
  polynomial approximation error at $p$ at scale $\Delta_n(p)$ with polynomial weight — [conjectural]. Proved facts: (B$_\alpha$) ⇒
  (L$_\alpha$); Theorem B's $f$ satisfies (L$_\alpha$); cusps fail it (constructor_A.md §7). Caution: our barrier pays
  $(w/\delta)^\alpha$ where (L$_\alpha$) charges $(w/\delta)^{2\alpha}$, so a log-type correction is possible. Missing lemmas D1
  (localized consistent barrier) and D2 (localized inverse inequality), constructor_A.md §7.
- FM6 Prop. C for $\alpha\ge1$ (cusp $|x-\frac12|^{2\alpha}$, $2\alpha\notin2\mathbb N$, fails (U$_\alpha$)) — [open]. The FM3 argument
  needs the sign pattern of the second difference and the growth $\sum_i2^{i(1-\alpha)}$. The route via $\sqrt{\log n}$-localization
  of Bernstein-positive polynomials is [failed]: it loses $e^{C\sqrt{\log n}}$, fatal at the borderline (constructor_A.md §5 Rem. 1).
- FM7 Barrier inequalities of Lemma B1 for explicit parameters — [numerical] constructor_A.md §8, `code_A/check_B1.py`.
- FM8 Summable form of Taylor's necessity: $\sum_mm^{\alpha-1}\sup_p\P_p(N>m)<\infty$ for some factory ⇒ (B$_\alpha$) — [open]; the
  converse is Theorem A. If true, Theorem B says exactly that $\sup_p$ and $\sum_n$ cannot be interchanged.
- FM9 (P$_\alpha$): Hölder $C^\beta$ gives finite moments at $p\in\{0,1\}$ for $\beta>\alpha$ and at all $p$ for $\beta>2\alpha$ (HNP Thm 8 /
  [BF] Thm 1.1) — [proved, by citation]; whether the cusp $f_0$ is in (P$_\alpha$) — [open].
