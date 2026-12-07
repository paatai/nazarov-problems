# Target bernoulli-factory — HNP Conjecture 34: Bernoulli-factory rate (Δ_n)^α for integer α (P047-Q1, problem N185)

Status (literature): PARTIALLY SOLVED / integer case open (catalog/openness/G_prob_comb.md, block P047-Q1). Launched 2026-12-06
(note-writer + constructor A). Claim tags: [proved] (with pointer), [conditional on X], [numerical] (evidence only), [failed], [to prove].
Status (this target): constructor A claims a complete proof of (C34) for all $r\ge0$ (constructor_A.md, Theorem A); awaiting hostile
audit, blind reconstruction and a novelty check. See §6.

## 1. Source (verbatim)
O. Holtz, F. Nazarov, Y. Peres, *New coins from old, smoothly*, Constr. Approx. 33 (2011), no. 3, 331–363; arXiv:0808.1936 (v3,
January 2010; TeX read from the arXiv source, kept in /tmp only). Section 7 "Further questions and remarks", Definition 31, Result 33,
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
(fair coin available), as in HNP Theorem 8 and Theorem 13. The literal (ii) cannot be meant: $\binom n0=1$ forces
$g_n(0)=a(n,0)\in\mathbb Z\cap[0,f(0)]=\{0\}$ and $h_n(0)=b(n,0)\in\mathbb Z\cap[f(0),1]=\{1\}$, so $h_n(0)-g_n(0)=1\ne O(\Delta_n(0)^\alpha)$
for every $f$ with $0<f(0)<1$ [proved, one line]; (c) the Zygmund condition is used for all $t$ (equivalent to $\omega^*(h)=O(h)$ as
$h\to0$, since $f^{(r)}$ is bounded).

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
- Quick web check by constructor A (2026-12-06, two queries; not a substitute for `literature.md`): no claimed resolution found.
  P. Occil's online notes on Bernoulli factory algorithms (open-questions document dated 2026-07-30, and supplemental notes) list only
  the necessity direction (HNP Theorem 13) and call Conjecture 34 "not yet proved".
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
- Mechanism (constructor A; carried out, see §6 BF2): direct (non-iterated) quasi-interpolant $f_n=\sum_k\lambda_{n,k}(f)p_{n,k}$ with local functionals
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
All [proved] items below are proofs written by constructor A in `constructor_A.md`; none has been audited or blind-reconstructed yet.
- BF1 (C34) for r = 0 — [proved, pending audit] constructor_A.md Theorem A with $r=0$ (there $f_n=B_nf$; one-paragraph version at
  the end of §5).
- BF2 (C34) for all r ≥ 0 (full Conjecture 34) — [proved, pending hostile audit + blind reconstruction] constructor_A.md Theorem A
  (§§1–5): $g_n,h_n=f_n\mp DB_n\varphi_n$ with $f_n=\sum_k\lambda_{n,k}(f)p_{n,k}$, $\lambda_{n,k}$ = Bernstein coefficient of the
  degree-$(r+1)$ interpolant of $f$ at $r+2$ nodes spread over an interval of length $\Delta_n(k/n)/2$ containing $k/n$; $\varphi_n$ = HNP's barrier.
- BF2′ Characterization for integer α: $f$ (continuous, values in $(0,1)$) is simulable at rate $\Delta_n^{r+1}$ iff $f\in C^r$ and
  $f^{(r)}$ is Zygmund — [proved, pending audit] constructor_A.md Corollary B (⇐ BF2; ⇒ HNP Theorem 13, plus HNP Theorem 8's converse
  with any non-integer $\alpha'\in(r,r+1)$ for $f\in C^r$).
- BF3 Bernstein "blossom moments" $|\mu_{n,j}(k/n)|\le e\,j!\,4^j\Delta_n(k/n)^j$ for $n\ge2j$ ($\mu_{n,j}(k/n)$ = $k$-th degree-$n$
  Bernstein coefficient of $(y-k/n)^j$) — [proved] constructor_A.md Lemma 3; [numerical] sharp constants ≈ 1, 2, 3, 7, 20, 51 ($j=2..7$).
- BF4 Log-free local approximation $|f(y)-P_x(y)|\le\frac{8M}{r!}\Delta^{r+1}(1+|y-x|/\Delta)^{r+2}$, $P_x$ = degree-$r$ Taylor
  polynomial + (chord slope of $f^{(r)}$ over a length-$\Delta$ interval at $x$)$\cdot(y-x)^{r+1}/(r+1)!$ — [proved] constructor_A.md Lemma 6.
- BF5 Rounding to (ii′) preserves (iv), gap cost $2^{1-n}$ — [proved] constructor_A.md Lemma 12.
- BF6 Estimates (A), (B) and the assembled family (barrier ratio, smallest admissible $D$), $\alpha=1..4$ — [numerical]
  constructor_A.md §7, `code_A/out_*.txt`; all bounded in $n$ up to $n=2^{11}$–$2^{12}$.
- BF7 (side) Short proof of HNP Theorem 8 sufficiency for $\alpha\notin\N$ by the same direct quasi-interpolant (no Lorentz operators,
  no iteration) — [proved, same argument] constructor_A.md §6 Remark 1. Not the target.
- Literal reading with (ii) instead of (ii′) is false at $p=0$ — [proved, one line] §2(b).
