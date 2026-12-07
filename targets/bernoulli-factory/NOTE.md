# Target bernoulli-factory — HNP Conjecture 34: Bernoulli-factory rate (Δ_n)^α for integer α (P047-Q1, problem N185)

Status (literature): PARTIALLY SOLVED / integer case open (catalog/openness/G_prob_comb.md, block P047-Q1). Launched 2026-12-06
(note-writer + constructor A). Claim tags: [proved] (with pointer), [conditional on X], [numerical] (evidence only), [failed], [to prove].

## 1. Source (verbatim)
O. Holtz, F. Nazarov, Y. Peres, *New coins from old, smoothly*, Constr. Approx. 33 (2011), no. 3, 331–363; arXiv:0808.1936 (v3,
Jan 20 2010; TeX read from the arXiv source, kept in /tmp only). Section 7 "Further questions and remarks", Definition 31, Result 33,
Conjecture 34 (pp. 27–28 of arXiv v3). Theorem numbers below are those of arXiv v3 (one shared counter).

> **Definition 31.** Let $\alpha\in\N$. A function $f$ is said to be in the smoothness class ${C^\alpha}^*[0,1]$ if $f$ is
> $r:=\alpha-1$ times differentiable and the following condition holds: The symmetric modulus of continuity of $f^{(r)}$
> $\omega^*(f^{(r)},h) := \sup_{t<h,\; x\in [t,1-t]} | f^{(r)}(x+t)-2 f^{(r)}(x) + f^{(r)}(x-t)|$ is of order $O(h)$.
>
> **Conjecture 34.** Let $\alpha \in \N$. Let $f\in {C^\alpha}^* [0,1]$ be a function bounded strictly between $0$ and $1$. Then
> $f$ can be simulated at the rate $(\Delta_n(x))^\alpha$ on $[0,1]$. Precisely, there exist polynomials $g_n$ and $f_n$
> [misprint for $h_n$] satisfying conditions (i)–(iv) of Result 3 and bound (7).
>
> In Theorem 13 of Section 3, we have already verified the converse: if $f$ is simulable at the rate $(\Delta_n(x))^\alpha$ on the
> interval $[0,1]$ where $\alpha \in \N$, then $f\in {C^\alpha}^* [0,1]$.

Result 3 (Nacu–Peres): (i) $0\le a(n,k)\le b(n,k)\le1$; (ii) $\binom nk a(n,k),\binom nk b(n,k)\in\mathbb Z$, replaced in HNP's
fair-coin setting by (ii′) "integer multiples of $2^{-n}$"; (iii) $g_n\le f\le h_n$; (iv) $g_m\preceq_n g_n$, $h_m\succeq_n h_n$ for
all $m<n$; (v) $h_n-g_n=\P_p(N>n)$. Bound (7): $h_n-g_n=O(\Delta_n(x)^\alpha)$ uniformly on $[0,1]$.

## 2. Precise statement attacked (notation fixed here)
$p_{n,k}(x)=\binom nk x^k(1-x)^{n-k}$; $\mathcal B_n^+$ = polynomials $\sum_k c_kp_{n,k}$ with all $c_k\ge0$; $q\preceq_n r$ iff
$r-q\in\mathcal B_n^+$ (both written in degree $n$); $\Delta_n(x)=\max\{\sqrt{x(1-x)/n},1/n\}$.

**(C34)** Let $r\ge0$ be an integer, $\alpha=r+1$, $\delta\in(0,\frac12)$, and let $f\in C^r[0,1]$, $\delta\le f\le1-\delta$, with
$|f^{(r)}(u+t)-2f^{(r)}(u)+f^{(r)}(u-t)|\le Mt$ whenever $0\le u-t<u+t\le1$. Then there are $g_n=\sum_ka(n,k)p_{n,k}$,
$h_n=\sum_kb(n,k)p_{n,k}$ ($n\ge1$) with (i), (iii), (iv) and $h_n-g_n\le C'\Delta_n^{r+1}$ on $[0,1]$ for all $n$; and then also (ii′)
at the extra cost $2^{1-n}$ (rounding), hence a factory with $\P_p(N>n)\le C''\Delta_n(p)^{r+1}$.

Interpretation choices: (a) "$r$ times differentiable" is read as $f\in C^r$ (continuity of $f^{(r)}$; automatic for $r=0$ since a
bounded Zygmund function is continuous; standard in DeVore–Lorentz's definition of $\mathrm{Lip}^*$); (b) "(i)–(iv)" is read with (ii′)
(fair coin available), as in HNP Theorem 8; (c) the Zygmund condition is used for all $t$ (equivalent to $\omega^*(h)=O(h)$ as $h\to0$,
since $f^{(r)}$ is bounded).

## 3. Known results (checked in the HNP source unless stated)
- HNP Theorem 8 ($\alpha>0$, $\alpha\notin\N$): $f\in C^\alpha[0,1]$ iff $f$ simulable at rate $\Delta_n^\alpha$ (sufficiency: Sections 4–5,
  "In the following three sections, we restrict attention to $\alpha\notin\N$").
- HNP Theorem 13 (necessity, integer case): rate $\Delta_n^{r+1}$ (only the lower approximants $g_n$ are used) $\Rightarrow$ $f^{(r)}$
  Zygmund. So (C34) would give a full characterization for integer $\alpha$.
- HNP Lemma 9: it suffices to build $g_n,h_n$ for $n\in b^{\N}$; Lemma 4: lower consistent approximants $\Leftrightarrow$ series
  $f=\sum F_n$, $F_n\in\mathcal B_n^+$, $\sum_{k>n}F_k\le\psi_n$.
- J. Taylor, arXiv:2610.38964 (Oct 2026, unrefereed, per openness block): uniform-in-$p$ version for all exponents; gives
  $\sup_p\P_p(N>n)=O(n^{-\alpha/2})$ in the integer case, which is weaker than $\Delta_n^\alpha$ near $p\in\{0,1\}$.
- Koskela–Karvonen–Łatuszyński–Spanò, arXiv:2510.01941v2 (Sep 2026): restates that the integer case should involve generalised
  Lipschitz spaces (latest confirmation of openness, per openness block).
- Where HNP's proof uses $\alpha\notin\N$ (verified in the TeX):
  1. Lemma 19 (simultaneous approximation by Lorentz operators $Q_{n,r}$, $r=\lceil\alpha\rceil-1$): uses
     $|f^{(i)}(y)-\text{Taylor}|\le\|f\|_{C^\alpha}|y-x|^{\alpha-i}$; for Zygmund $f^{(r)}$ the degree-$r$ Taylor remainder loses
     $\log(1/|y-x|)$, and $Q_{n,r+1}$ would need $f^{(r+1)}$, which need not exist.
  2. Steps 1–2 of the iterative construction $f_n=f_{n/b}+Q_{n,r}(f-f_{n/b})$: contraction factor $b^{(\alpha-r-1)/2}<1$ for large $b$;
     equals 1 at $\alpha=r+1$.
  3. Step 5 (the barrier $\varphi_n=\theta n^{-\alpha}+(x(1-x)/n)^{\alpha/2}$ with $B_n\varphi_n\succeq_{2n}(1+\gamma)B_{2n}\varphi_{2n}$) and
     Lemmas 12, 17, 24, 25 do NOT use $\alpha\notin\N$.

## 4. Case split / sub-questions
- r = 0 ($\alpha=1$, $f$ Zygmund): positive operator $B_n$ suffices; key fact $|E f(Y)-f(EY)|\lesssim M\Delta$ for binomial and
  hypergeometric $Y$ (second-order, log-free). Expected tractable.
- r ≥ 1: positive operators saturate at $\Delta_n^2$ (counterexample: $f=\frac12+c(y-\frac12)^2\log|y-\frac12|$ has
  $|B_nf-f|(\frac12)\asymp(\log n)/n\gg\Delta_n^2$), so one needs non-positive quasi-interpolants reproducing $\Pi_{r+1}$ that use
  only $f$ (no $f^{(r+1)}$).
- Planned mechanism (constructor A): direct (non-iterated) quasi-interpolant $f_n=\sum_k\lambda_{n,k}(f)p_{n,k}$ with local functionals
  $\lambda_{n,k}$ supported on an interval of length $\asymp\Delta_n(k/n)$ at $k/n$, reproducing the degree-$n$ Bernstein coefficients of
  every $P\in\Pi_{r+1}$; consistency from exactness of degree elevation on $\Pi_{r+1}$ + local polynomial approximation of Zygmund
  functions at scale $\Delta$ with a log-free remainder.

## 5. Forbidden / false routes
- Lorentz operators $Q_{n,r}$ with $r=\alpha-1$ (or $B_n$ for $\alpha\ge2$): log loss at integer $\alpha$ (saturation), see §4.
- HNP's iteration with contraction in $b$: the factor $b^{(\alpha-r-1)/2}$ is 1 at integer $\alpha$; a bounded-but-not-contracting
  iteration risks a $\log n$ growth of the Zygmund norm of $f-f_n$.
- Lorentz's unconstrained-positivity converse (HNP Claim 10) is false (HNP §6); positivity alone gives no consistency.
- Uniform-in-$p$ results (Taylor 2026) do not give the endpoint rate $n^{-\alpha}$.

## 6. Claims ledger
- BF1 [to prove] (C34) for r = 0.
- BF2 [to prove] (C34) for all r ≥ 0 (full Conjecture 34), via the local quasi-interpolant.
- BF3 [to prove] Bernstein "blossom moments" bound $|\mu_{n,j}(x)|\le C_j\Delta_n(x)^j$ ($\mu_{n,j}(k/n)$ = degree-$n$ Bernstein
  coefficient of $(y-k/n)^j$ at index $k$).
- BF4 [to prove] Log-free local polynomial approximation of $f$ with $f^{(r)}$ Zygmund at scale $\Delta$:
  $|f(y)-P_x(y)|\le C_rM\Delta^{r+1}(1+|y-x|/\Delta)^{r+2}$, $P_x\in\Pi_{r+1}$.
- BF5 [to check] Rounding to (ii′) preserves consistency (iv).
- BF6 [numerical, to run] Checks of BF2's estimates (A) $|f-f_n|/\Delta_n^\alpha$ and (B) coefficient increments, $\alpha=1,2,3$.
