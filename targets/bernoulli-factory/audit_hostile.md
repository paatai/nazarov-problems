# Hostile audit (with literature duty) — bernoulli-factory (HNP Conjecture 34, P047-Q1 / N185)

Auditor: hostile auditor (fresh agent, 2026-12-07). Version audited: `constructor_A.md` as of 2026-12-07 00:15 UTC (31445 bytes,
unchanged during the audit), `NOTE.md` §2 (00:16 UTC), `code_A/` (quasi.py, endtoend.py, lemma6_check.py). Independent scratch code:
`/tmp/hnp_audit/indep/` (not in the repository). Status of this file: FINAL (sections written incrementally).

## 0. Summary of verdicts

**Overall: Theorem A (= HNP Conjecture 34 for every integer α = r+1) — VALID WITH FIXES; Corollary B — VALID.** I found no error in
any lemma. The three fixes are minor and are written out in full below:

- **F1 (hypothesis, §1.1(a)):** HNP's class $C^{\alpha*}$ only says "$f$ is $r$ times differentiable" (for $r=0$: nothing) plus
  $\omega^*(f^{(r)},h)=O(h)$; Theorem A assumes $f\in C^r$. Add **Lemma 0** below (a Zygmund function bounded on some interval is
  bounded and continuous; for $r\ge1$, $f^{(r)}$ is of Baire class 1). With it, Theorem A covers HNP's literal hypothesis.
- **F2 (constant):** write out the "…" in Theorem A: $C$ depends on $r,\delta,M$ and $\|f^{(j)}\|_\infty$ ($2\le j\le r$), through
  $C_C(f)$ and $n_0$ (Prop. 10).
- **F3 (from polynomials to an algorithm, §2.18):** the fair-coin form of the converse of Result 3 is asserted in HNP (lines 289–300)
  without proof. The routine nested-assignment argument written out in §2.18 should be cited or added.
- Cosmetic, outside Theorem A: Remark 3's "positivity is impossible for $r\ge1$" is proved only for $B_n$ itself, so reword it
  (§2.20). Remark 1 (the non-integer case) needs $q\ge1$ in the node construction; for $0<\alpha<1$ take $f_n=B_nf$.

| Claim | Verdict |
|---|---|
| Interpretation (a) "$r$ times differentiable" read as $C^r$ | VALID WITH FIX (Lemma 0) |
| Interpretation (b) (ii) read as (ii′) | VALID |
| Interpretation (c) Zygmund bound for all $t$ | VALID |
| §1 facts (1.1), hypergeometric identity; Lemmas 1, 2, 3, 4, (L1)–(L3) | VALID |
| Lemma 5; Lemma 6 (the log-free crux) | VALID |
| Prop. 7 (A), (B), (C) | VALID |
| Lemma 8 (barrier, integer α), Lemma 9 | VALID |
| Prop. 10, Lemma 11, Lemma 12 | VALID |
| Theorem A | VALID WITH FIXES (F1–F3) |
| Corollary B | VALID (uses HNP Theorems 8 and 13 as published) |
| Remark 1 (new proof of HNP Thm 8 sufficiency) | VALID (side claim; for $q=0$ use $B_n$) |
| Remark 3 ("positivity impossible") | overstated; reword (not used anywhere) |
| §7 numerics, `code_A` | reproduced exactly; independently confirmed |

**Novelty: NEW AS FAR AS WE CAN TELL** (Theorem A / Conjecture 34 and Corollary B). There are 12 citing records of HNP in an open
citation index, and I also ran arXiv and web searches and read the relevant 2025–2026 papers (§4). None proves the integer case.
Two 2026 sources still describe it as open: a preprint (Sep 2026) and P. Occil's notes (2026-12-05). An unrefereed October 2026
preprint (J. Taylor) proves only the weaker uniform-tail statement $\sup_p\P_p(N>n)=O(n^{-\alpha/2})$ and explicitly leaves HNP's
endpoint-sensitive envelope aside. The ingredients themselves are known or standard: quasi-interpolants, chord slopes for Zygmund
functions, Hoeffding's convex order, and HNP's barrier (Lemma 8 is HNP's Step 5). What appears new is combining them into a
consistent sandwich.

## 1. Source check (HNP, arXiv:0808.1936v3)

A fresh download of the arXiv e-print (`https://arxiv.org/e-print/0808.1936`, tarball dated 2010-01-25) into `/tmp/hnp_audit/fresh/`
is byte-identical to `data/src/P047/smooth.tex` (`diff -q` empty). Checked against the TeX:

- **Result 3** (Nacu–Peres; `res_reduction`, lines 265–286): (i) $0\le a(n,k)\le b(n,k)\le1$; (ii) $\binom nka(n,k)$, $\binom nkb(n,k)$
  integers; (iii) $g_n(p)\le f(p)\le h_n(p)$; (iv) for all $m<n$: $g_m\preceq_ng_n$, $h_m\succeq_nh_n$; (v) $h_n-g_n=\P_p(N>n)$; converse
  "(i)–(iv) with $\lim_n h_n(p)-g_n(p)=0$". Here $g_n=\sum_k\binom nka(n,k)x^k(1-x)^{n-k}=\sum_ka(n,k)p_{n,k}$, so $a(n,k)$ *are* the
  degree-$n$ Bernstein coefficients — the constructor's usage agrees.
- **(ii′)** (lines 289–300): "In the setting of the present paper, when the $p$-coin is tossed $n$ times we also toss a fair coin $n$
  times; this means that condition (ii) above is replaced by (ii′) $\binom nka(n,k)$, $\binom nkb(n,k)$ are integer multiples of
  $2^{-n}$ … we can round … this will only add at most $2^{1-n}$ to the gap." Quoted correctly in NOTE.md.
- **Definition of rate** (lines 211–217): "Each input is a toss of a $p$ coin and a toss of a fair coin"; "$f$ can be simulated at the
  rate $\psi_n(p)$" iff some algorithm has $\P_p(N>n)=O(\psi_n(p))$.
- **Theorem 8** (`thm-main`) and **Theorem 13** (`thm-int`) both say "conditions (i), (ii′), (iii) and (iv)". **Lemma 9** (`lem_reduce`)
  works with (i), (iii), (iv) only and says (ii′) "can always be satisfied by introducing an exponentially small correction".
  **Bound (7)** (`app_order`) is $h_n(x)-g_n(x)=O((\Delta_n(x))^\alpha)$ uniformly in $[0,1]$.
- **Definition 31, Result 33, Conjecture 34** (lines 1787–1828): quoted verbatim and correctly in NOTE.md §1 (including the misprint
  "$g_n$ and $f_n$" for "$g_n$ and $h_n$", and "conditions (i) -- (iv) of Result 3 and bound (7)").
- **Theorem 13** proof (lines 700–736) also shows that $f^{(r)}$ is *continuous* (from the term-by-term differentiated series), and uses
  only the lower approximants.
- **Step 5 / inequality (want)** (lines 1440–1539): the barrier $\varphi_n=\theta_\alpha n^{-\alpha}+[x(1-x)/n]^{\alpha/2}$ and
  $B_n\varphi_n\succeq_{2n}(1+\gamma)B_{2n}\varphi_{2n}$; the proof uses only $\Upsilon''$ bounds, the symmetry of the hypergeometric law and
  its variance. **It never uses $\alpha\notin\N$** (confirmed line by line; the standing assumption "$\alpha\notin\N$" of §§4–5 is used in
  Steps 1–2 via $b^{(\alpha-r-1)/2}<1$ and in Lemmas 19–23 via the Taylor remainder, not in Step 5 or in Lemma `lem-X`).
- *Side observation (immaterial for the target).* Results 6 and 33 (lines 385, 1812) print the classical pointwise characterisation as
  $|p_n-f|=O(\Delta_n(x)^{2\alpha})$. The theorem they cite (DeVore–Lorentz, Ch. 8, Thm 6.3; Timan–Dzyadyk–Brudnyi) is stated with
  $(\sqrt{x(1-x)}/n+1/n^2)^\alpha$. The two rates differ when $1/n^2\ll x(1-x)\ll1$ (at $x=1/n$: $n^{-2\alpha}$ versus $n^{-3\alpha/2}$).
  Conjecture 34 does not depend on this, since its rate is defined directly by $\P_p(N>n)=O(\Delta_n^\alpha)$. Theorem A and
  Corollary B never use Results 6 or 33.

### 1.1 Interpretation choices (NOTE.md §2 (a)–(c), constructor §0 Remark)

**(b) Reading "(i)–(iv)" with (ii′). VALID.** The one-line argument is correct: with literal (ii), $\binom n0=1$ gives
$g_n(0)=a(n,0)\in\mathbb Z\cap[0,f(0)]=\{0\}$ (by (i), (iii)) and $h_n(0)=b(n,0)\in\mathbb Z\cap[f(0),1]=\{1\}$, so $h_n(0)-g_n(0)=1$ while
$\Delta_n(0)^\alpha=n^{-\alpha}\to0$; bound (7) fails for every admissible $f$ (probabilistically: at $p=0$ a $p$-coin alone carries no
randomness, so no $f(0)\in(0,1)$-coin can be produced). Four independent textual facts show that HNP intend (ii′). The abstract and
the rate definition include the fair coin. Theorems 8 and 13 are stated with (ii′); these are the non-integer analogue and the
converse that the conjecture is "motivated by" and paired with. Lemma 9 explicitly reduces everything to (i), (iii), (iv) + (7).
Theorem A delivers (i), (ii′), (iii), (iv) and (7) simultaneously, so it covers both the "(ii′)" reading and the "(i), (iii), (iv) + (7)"
reading. Minor point: HNP state the converse half of Result 3 only for the $p$-coin and (ii), and assert its fair-coin version with
(ii′) without proof. That version is routine (written out in §2.18). Conjecture 34's "Precisely, …" clause makes the polynomial
statement the actual target anyway.

**(c) Zygmund condition for all $t$. VALID.** $\omega^*(f^{(r)},h)=O(h)$ as $h\to0$ plus boundedness of $f^{(r)}$ (Lemma 0 below, which
only needs small $t$) gives $|\Delta_t^2f^{(r)}(u)|\le Mt$ for all admissible $u,t$ (for $t<h_0$ let $h\downarrow t$; for $t\ge h_0$ use
$4\|f^{(r)}\|_\infty\le(4\|f^{(r)}\|_\infty/h_0)t$). The admissible set $x\in[t,1-t]$ in Definition 31 is exactly $0\le u-t<u+t\le1$.

**(a) Reading "$r$ times differentiable" as $f\in C^r$. VALID WITH FIX (harmless) = F1.** The constructor asserts without proof that a
bounded Zygmund function is continuous ($r=0$) and simply *assumes* continuity of $f^{(r)}$ for $r\ge1$. Both are true, so Theorem A
covers the literal hypothesis, but the step must be written. Fix (Lemma 0, to be added):

> **Lemma 0.** Let $g:[0,1]\to\R$ satisfy $|g(u+t)-2g(u)+g(u-t)|\le Mt$ whenever $0\le u-t<u+t\le1$ and $0<t\le t_0$, and let $g$ be
> bounded on some nondegenerate interval. Then $g$ is bounded on $[0,1]$, and with $B=\sup|g|$,
> $|g(x+t)-g(x)|\le\max(4Mt,\,4\sqrt{BMt},\,32Bt)$ for $0<t\le\min(t_0,\frac16)$; in particular $g$ is continuous.
>
> *Proof.* Propagation: if $|g|\le B_0$ on $[a,b]$, let $L=\min(b-a,t_0)$ and $a'=b-L$. For $y\in(b,\min(1,b+L)]$ take
> $u=\frac{y+a'}2\in[a',b]$, $t=\frac{y-a'}2\le L$: $g(y)=2g(u)-g(a')+\Delta_t^2g(u)$, so $|g(y)|\le3B_0+Mt_0$. The left side is symmetric.
> Finitely many steps reach $[0,1]$. Continuity: fix $t\le\min(t_0,\frac16)$ and $x$; let $d_0=g(x+t)-g(x)$. If $x\le\frac12$ put
> $d_j=g(x+(j+1)t)-g(x+jt)$, so $d_j-d_{j-1}=\Delta_t^2g(x+jt)$. If $x>\frac12$ use the chain $e_j=g(x+t-jt)-g(x-jt)$, where
> $e_j-e_{j+1}=\Delta_t^2g(x-jt)$. Either chain has at least $\frac1{4t}$ admissible steps and $|d_j-d_0|\le jMt$. With $\varepsilon=|d_0|$,
> for $J\le\min(\frac1{4t},\frac\varepsilon{2Mt})$ every $d_j$ ($j<J$) has the sign of $d_0$ and modulus $\ge\varepsilon/2$, so
> $2B\ge|\sum_{j<J}d_j|\ge J\varepsilon/2$. Take $J$ maximal. If $\varepsilon<2Mt$ we are done. Otherwise either $J\ge\frac1{8t}$
> (giving $\varepsilon\le32Bt$) or $J\ge\frac\varepsilon{4Mt}$ (giving $\varepsilon\le4\sqrt{BMt}$). $\square$
>
> *Use.* For $r=0$: $f$ is bounded (values in $(0,1)$), hence continuous. For $r\ge1$: on $(0,\frac12)$, $f^{(r)}$ is the pointwise
> limit of the continuous functions $n[f^{(r-1)}(x+\frac1n)-f^{(r-1)}(x)]$, hence of Baire class 1. So it is continuous at some point,
> hence bounded on some interval, and Lemma 0 gives $f^{(r)}\in C[0,1]$, i.e. $f\in C^r$. Continuity of $f$ also makes "bounded
> strictly between 0 and 1" equivalent to $\delta\le f\le1-\delta$ for some $\delta>0$.

## 2. Line-by-line audit of `constructor_A.md`

Each item below was re-derived by hand. "Numerics" refers to my independent code (§3), not to `code_A`.

**2.1 Theorem A (statement).** VALID WITH FIXES F1–F3 (§0). The statement equals Conjecture 34 under readings (b) and (c). The
constant: $D=M\max(C_B/\gamma,C_A/c_\varphi)$ depends only on $r$ and $M$, but $n_0$ depends also on $\delta$, $C_C(f)$ (hence on
$\|f^{(j)}\|_\infty$, $2\le j\le r$) and $\theta_0(\alpha)$. So $C=C(r,\delta,M,\|f''\|_\infty,\dots,\|f^{(r)}\|_\infty)$; this is fix F2,
wording only.

**2.2 Corollary B.** VALID. ⇐: Theorem A with $\delta=\min(\min f,1-\max f)>0$. ⇒: $\Delta_n\le1$ gives
$\Delta_n^{r+1}\le\Delta_n^{\alpha'}$ for $\alpha'\in(r,r+1)$. The converse half of HNP Thm 8 then gives $f\in C^{\alpha'}\subset C^r$,
and HNP Thm 13 gives the Zygmund bound. HNP's Theorems 8 and 13 are stated for "simulated at the rate". That is equivalent to the
polynomial form: polynomial form ⇒ algorithm by §2.18, and algorithm ⇒ polynomial form by the necessity half of Result 3, which HNP
use in their proofs.

**2.3 Remarks in §0.** The "reading of (i)–(iv)" remark is VALID (§1.1(b)). The "why HNP's obstruction disappears" remark is
heuristic but describes HNP accurately: $Q_{n,r}$ reproduces $\Pi_r$ and uses derivatives up to order $r$, and the contraction is
$b^{(\alpha-r-1)/2}$ in Steps 1–2.

**2.4 §1 facts: degree elevation (1.1), hypergeometric identity.** VALID. Both verified exactly in rational arithmetic (random
rational $P\in\Pi_m$, $(m,n)\in\{(3,7),(5,16),(8,16),(6,13)\}$; all $k,j$).

**2.5 Lemma 1.** VALID. Checked $|a-b|^2\le|a^2-b^2|$ ($a,b\ge0$), $\sqrt{|x-\xi|/n}\le\frac12(|x-\xi|+\frac1n)$, $\frac1n\le\Delta_n(x)$;
the second claim is immediate.

**2.6 Lemma 2.** VALID. (a): for $j\ge2$ the Bernoulli cumulant $\kappa_j(x)$ is a polynomial vanishing at $0,1$, hence
$|\kappa_j|\le c_jx(1-x)$. In the moment–cumulant formula only partitions into blocks of size $\ge2$ survive, with $b\le s$ blocks.
Then $n\Delta_n=\max(1,\sqrt{nx(1-x)})$, and Lyapunov finishes. (b): Hoeffding (JASA 58 (1963) Thm 4) is cited correctly: sampling
without replacement is dominated in convex order by sampling with replacement, and the population mean is $k/n=x$. For $p<1$ use
Jensen.

**2.7 Lemma 3.** VALID. Re-derived the following:
- $c^{(n)}_k((y-\xi)^j)=\sum_i\binom ji\binom{n-j}{k-i}(1-\xi)^i(-\xi)^{j-i}/\binom nk=\binom nj^{-1}\sum_i\binom ki\binom{n-k}{j-i}(1-\xi)^i(-\xi)^{j-i}$;
- the $t^1$ coefficient of $\psi$ vanishes at $\xi=k/n$, and $|a_m|\le x(1-x)$;
- there are at most $2^j$ compositions;
- $\binom nj\ge(n/2)^j/j!$ for $n\ge2j-2$.

Exact rational test, with $n\in\{4,8,16,17,32,63,64,128,256,512\}$, all $k$ and $j\le8$:
- the generating-function formula equals the dual-basis formula;
- $\mu_0=1$ and $\mu_1=0$ exactly;
- $\mu^2\le(2.718\,j!\,4^j)^2\Delta^{2j}$ whenever $n\ge2j$.

The sharp constants at $n=512$ are 1.002, 2.000, 3.024, 7.078, 20.355, 51.850 ($j=2,\dots,7$). They match the constructor's
1, 2, 3, 7, 20, 51. The construction only uses $j\le q$ with $n\ge2q$, so the restriction $n\ge2j$ is always respected.

**2.8 Lemma 4 and (L1)–(L3).** VALID. The proof combines four points:
- Markov's inequality, rescaled to $I$ and iterated (each derivative has degree $\le q$), gives $(2q^2/|I|)^j\le(4q^2/\Delta)^j$.
- $x\in I$ is needed to evaluate $P^{(j)}(x)$, and it holds.
- (L3) uses the classical Lebesgue constant of $q+1$ equispaced nodes that include both ends of $I$.
- $I_{n,k}\subset[0,1]$ and $k/n\in I_{n,k}$ hold in all three clipping cases.

Numerics: $\max_k\sum_i|w_{n,k,i}|$ is 35.13 → 33.02 ($q=2$) and 576.00 ($q=3$) for $n=16,\dots,2048$. These are bounded in $n$,
as Lemma 4 predicts, and equal the constructor's figures, which came from an independent implementation.

**2.9 Lemma 5.** VALID.
- (a): the dyadic induction $D_{i+1}\le D_i+ML2^{-i-2}$ with $D_0=0$, then continuity of $g$. Under HNP's literal hypothesis,
  continuity comes from Lemma 0.
- (b): the identity $\sigma(I)-\sigma(J)=[e(d)-e(c)]/|I|$.
- (c): a chain whose ratio per step is $\le2$, with $p=\lceil\log_2\rho\rceil$.
- (d) follows.

Numerics (60 digits, three test families, $\Delta=1.5\cdot10^{-e}$, $e=2..12$): the ratio is $\le0.48$ for (a) and $\le0.18$ for (d).
These ratios use a sampled Zygmund constant, which is a lower bound for the true one, so they are conservative.

**2.10 Lemma 6 (the log-free crux).** VALID. Steps checked:
- $R_x^{(r)}(t)=\pm u(\sigma([x\wedge t,x\vee t])-\sigma(J))$.
- $K=\operatorname{conv}(J\cup\{t\})\subset[0,1]$ with $|K|\le\Delta+u$.
- Near $x$, the logarithm is absorbed by $u\log_2(1+\Delta/u)\le\Delta/\ln2$.
- Far from $x$, $\log_2(1+u/\Delta)$ is absorbed by one extra factor $(1+u/\Delta)$. This is affordable because all binomial and
  hypergeometric moments are $O(\Delta^p)$ (Lemma 2).
- $R_x^{(i)}(x)=0$ for $i\le r$; the integral Taylor formula applies; the bound is monotone in $u$.

The key point is genuine: the top coefficient is a chord slope of $f^{(r)}$ at scale $\Delta$, so $|s|$ may be as large as
$M\log(1/\Delta)$. That is harmless because $P_x$ is reproduced exactly.

Numerics: $\max|R_x|/\mathrm{RHS}(2.1)\le0.030$ ($r=0$), $0.008$ ($r=1$), $0.004$ ($r=2$), for $\Delta$ down to $1.5\cdot10^{-12}$. By
contrast, the naive degree-$r$ Taylor remainder over $M\Delta^{r+1}$ grows linearly in $\log(1/\Delta)$: sinpi $r=0$: 1.9 → 12.1;
spline $r=0$: 1.4 → 13.2; sinpi $r=2$: 0.39 → 2.02. So (2.1) really is log-free, and the test functions really lie outside
"$f^{(r)}$ Lipschitz".

**2.11 Proposition 7.** VALID.
- **(A).** (L1) gives reproduction; $R(x)=0$; Lemma 1 gives $1+|y-x|/\Delta\le2(1+|k/n-x|/\Delta)$; then
  $(1+v)^{q+1}\le2^q(1+v^{q+1})$ and Lemma 2(a). $C_A$ is as stated.
- **(B).** The exact cancellation $(E_{m\to n}\lambda_{m,\cdot}(P))_k=\lambda_{n,k}(P)$ needs (L1) at level $m\ge2q$, (L1) at level $n$, and
  (1.1) for $P\in\Pi_q\subset\Pi_m$. Hostile check: $P_x$ depends on $k$ but not on $j$, which is exactly what makes one polynomial
  cancel against the whole hypergeometric average. The two remainder terms follow from Lemma 1 at level $m$ and Lemma 2(b), plus
  $\Delta_m\le2\Delta_n$.
- **(C).** The remainder term is $\le K'_q\frac{8M}{r!}(\frac32)^{q+1}\Delta^q$; then $|s|\le2\|f^{(r)}\|_\infty/\Delta$ and
  $\Delta_n\le n^{-1/2}$. For $r=0$ the $j$-sum is empty.

Numerics (§3, $n\le2048$): all three quantities stay bounded; for $r=1$, plain $B_n$ grows by 0.47 per doubling.

**2.12 Lemma 8 (barrier at integer α).** VALID. Every step re-derived:
- point masses at $k\in\{0,2m\}$;
- symmetry under $j\mapsto k-j$, and $|T|\le\mu$;
- $\mathrm{Var}=x(1-x)/(2m-1)$;
- Claim U: the $\Upsilon''$ formula, $\xi(1-\xi)\in[x(1-x)/8,3x(1-x)]$ on $[x/2,3x/2]$, $x(1-x)\ge\mu/2$, and $c_\alpha\ge4$ for
  $t>\mu/2$;
- $\eta=\frac12(1-2^{-\alpha/2})$ and $1-(1+\gamma)2^{-\alpha}\ge\eta$;
- the case split at $\kappa=K_*$.

Nothing uses $\alpha\notin\N$. Exact check for $\alpha=2$: $E[\frac jm(1-\frac jm)]=x(1-x)\frac{2m-2}{2m-1}$, so
$E\varphi_m-\frac32\varphi_{2m}=\frac58\theta m^{-2}+\frac{x(1-x)}m[\frac{2m-2}{2m-1}-\frac34]\ge0$ for every $m\ge1$ already at
$\theta=1$. The bracket is $\ge0$ for $m\ge3$, and $m=1,2$ follow from $\frac58-\frac3{16}>0$ and $\frac5{32}-\frac1{96}>0$.

Numerics at $\theta=1$, minimum over $k$ of $(E\varphi_m)_k/\varphi_{2m}$ for $m=16..1024$:
- $\alpha=1$: 1.439–1.496 (needs 1.207);
- $\alpha=2$: 2.003–2.165 (needs 1.5);
- $\alpha=3$: 2.822–2.919 (needs 1.914).

**2.13 Lemma 9.** VALID. The upper bound follows from Lemma 1 and Lemma 2(a). For the lower bound, the case $nx(1-x)<8$ is
immediate; otherwise Chebyshev gives $\P(X<nx/2)\le4/(nx)\le\frac12$ and $\P(X>3n/4)\le16x(1-x)/n\le\frac14$ (using $n\ge16$).

**2.14 Proposition 10.** VALID. (i) uses Prop. 7(C) and $D\varphi_n\le D(\theta+1)n^{-\alpha/2}\le\delta/4$. (iii) uses
$D\ge MC_A/c_\varphi$ and Lemma 9. (iv) uses $D\ge MC_B/\gamma$, Lemma 8 and $\varphi_n\ge\Delta_n^\alpha$ (since $\theta\ge1$). (7)
follows from Lemma 9. The case $M=0$ is fine: $f^{(r)}$ is then midpoint-affine and continuous, hence affine, so $f\in\Pi_{r+1}$ is
reproduced and $g_n=h_n=f$.

**2.15 Lemma 11.** VALID. All cases of $m<n$ are covered. For $m<n_0\le n$ it uses $a(n,k)\ge\delta/2>0$ and $b(n,k)\le1-\delta/2$. For
$n_0\le m<n$ it uses telescoping along dyadic levels. The rate follows from $\Delta_{n'}\le2\Delta_n$ and, for $n<n_0$, from
$1\le n_0^\alpha\Delta_n^\alpha$.

**2.16 Lemma 12.** VALID. Consecutive consistency is equivalent to $A(n+1,k)\ge A(n,k)+A(n,k-1)$ in the basis $x^k(1-x)^{n-k}$. The
floor at level $n+1$ is exact on $2^{-n}\mathbb Z\subset2^{-n-1}\mathbb Z$. Ceilings work symmetrically, and $\binom nk\in\mathbb Z$
gives (i). This writes out what HNP and Nacu–Peres only assert ("we can round…"), with the same $2^{1-n}$ cost.

**2.17 Proof of Theorem A.** VALID WITH FIX F3. The algebra $2^{1-n}\le2\sup_n(n^\alpha2^{-n})\Delta_n^\alpha$ is correct. The final
appeal to "the converse part of Result 3 (fair-coin version)" should rest on §2.18.

**2.18 Fair-coin converse of Result 3 (to be cited/added; routine).** *Claim.* Let $a,b$ satisfy (i), (ii′), (iii), (iv) and
$h_n(p)-g_n(p)\to0$. Then there is an algorithm that, by time $n$, has read $X_1..X_n$ ($p$-coin) and $U_1..U_n$ (fair coin), and has
stopped with output 1 with probability $g_n(p)$ and with output 0 with probability $1-h_n(p)$. So $\P_p(N>n)=h_n(p)-g_n(p)$ and
$\P_p(\text{output }1)=f(p)$.

*Proof.* Write $A=\binom nka$ and $B=\binom nkb$. At time $n$ there are $2^n\binom nk$ equally likely pairs $(X,U)$ with $k$ heads,
each of probability $p^k(1-p)^{n-k}2^{-n}$. Build by induction nested sets $S^1_n$ ("decided 1") and $S^0_n$ ("decided 0") with
$|S^1_n\cap\{k\}|=2^nA(n,k)$ and $|S^0_n\cap\{k\}|=2^n(\binom nk-B(n,k))$; both are integers by (ii′).

The extensions of $S^1_{n-1}$ give $2^n[A(n-1,k)+A(n-1,k-1)]$ pairs with $k$ heads at time $n$. This is at most $2^nA(n,k)$ by
(iv) for $g$. Likewise, the extensions of $S^0_{n-1}$ give $2^n[\binom{n-1}k-B(n-1,k)+\binom{n-1}{k-1}-B(n-1,k-1)]$ pairs, which is at
most $2^n(\binom nk-B(n,k))$ by (iv) for $h$ and Pascal's rule. The remaining pairs come from undecided extensions, and there are
enough of them to complete both sets because $A(n,k)\le B(n,k)$, which is (i). Summing over $k$ gives
$\P(S^1_n)=g_n(p)$ and $\P(S^0_n)=1-h_n(p)$. $\square$

**2.19 The case $r=0$ in one paragraph.** VALID. In (A) and (B), $EX/n=x$ and $ES/m=x$ remove the linear term, Lemma 6 is applied at
scale $\Delta$ or $\Delta_m$, and Lemma 2 finishes.

**2.20 §6 Remarks.**
- Remark 1 (non-integer $\alpha$): VALID as a sketch; side claim BF7. The degree-$\lfloor\alpha\rfloor$ Taylor remainder is
  $\le\|f\|_{C^\alpha}|y-x|^\alpha/\lfloor\alpha\rfloor!$, and (A), (B), (C) and Lemmas 8–12 go through. Caveat: for $0<\alpha<1$,
  $q=\lfloor\alpha\rfloor=0$, but the node formula needs $q\ge1$; use $f_n=B_nf$ or $q=1$.
- Remark 2: VALID.
- Remark 3: the asymptotics $|B_nf-f|(\frac12)\asymp(\log n)/n$ are correct (classical). My $B_n$ runs show the same log growth on
  another test (§3). However, "positivity is impossible for $r\ge1$" (for *every* scheme with positive coefficient functionals) is
  not proved by the example. It is never used. Fix: reword as "plain $B_n$ loses a factor $\log n$ for $r\ge1$", or delete.
- Remark 4: complete for Theorem A, apart from the Baire-category fact used in Lemma 0 and the converse in §2.18.

**2.21 §7 numerics and `code_A`.** Reproduced: rerunning quasi.py, endtoend.py and lemma6_check.py (pinned to one core) gave output
identical to the stored `out_*.txt` files; only a header line differs in `out_e2e_r2.txt`. The §7 text matches the outputs.
`code_A` uses $\theta\in\{1,2,5,20\}$ rather than the proof's $\theta_0(\alpha)$. That is acceptable for evidence, since Lemma 8 holds
at $\theta=1$ numerically, and exactly for $\alpha=2$.

**2.22 §6′ checklist.** All six items examined, and no error found:
1. Lemma 3 — §2.7.
2. Lemma 4 and (L3) — §2.8.
3. Lemma 6 — §2.10.
4. Prop. 7(B) — §2.11.
5. Lemma 8 at integer α — §2.12.
6. Lemma 12 — §2.16.

**2.23 Ledger (constructor §8; NOTE §2).**

| Item | Verdict |
|---|---|
| BF1 | VALID WITH FIX (F1, for continuity when $r=0$) |
| BF2 | VALID WITH FIXES (F1–F3) |
| BF2′ | VALID |
| BF3 | VALID |
| BF4 | VALID |
| BF5 | VALID |
| BF6 | reproduced |
| BF7 | VALID (side claim; caveat $q=0$) |
| NOTE §2 (a) | VALID WITH FIX (F1) |
| NOTE §2 (b), (c) | VALID |

## 3. Independent numerics (`/tmp/hnp_audit/indep/`; at most 2 cores)

Independent re-implementation (`zyg.py`): nodes, Bernstein–Vandermonde weights and degree elevation through hypergeometric weights,
written from the text of constructor_A.md and not from `code_A`. Test functions are $f=\frac12+c\,F_r$, with $F_r$ the $r$-fold
periodic or plain antiderivative of $g$, where $g$ is one of:
- **cos2k**: $g=\sum_{k\ge1}2^{-k}\cos(2^kx)$;
- **sinpi**: $g=\sum_{k\ge0}2^{-k}\sin(2^k\pi x)$, non-Lipschitz at the endpoint 0 as well;
- **spline**: $g=\sum_k2^{-k}\psi(2^kx)$, $\psi(y)=\{y\}(1-\{y\})(\frac12-\{y\})$.

All three are Zygmund with non-Lipschitz $g$, and the series are truncated at 34 terms. Coefficients are computed in mpmath with 60
digits. The parameter is $\theta=1$.

**(a) Exact rational checks:**
- Lemma 3 and (1.1): see §2.4 and §2.7.
- **Assembled factory, all degrees** (`t_exact_alldeg.py`): dyadic levels $16..512$ with Lemma 11 filling and Lemma 12 rounding, in
  exact integer arithmetic, with a fixed $D$ (1.3 × the largest empirical requirement).
- Conditions (i), (ii′), and (iv) for every consecutive pair $n\to n+1$ (hence for all $m<n$) were verified **exactly** for every
  degree $1\le n\le512$. Also checked: 40 random pairs $m<n$ directly, and the unrounded dyadic consistency.
- (iii) and the gap were checked on a 1000-point grid that includes geometric clusters at $0$, $\frac12$ and $1$.
- All 9 cases pass.

| case ($c$, $D$) | min over $x,n$ of $\min(f-\tilde g_n,\tilde h_n-f)/\Delta_n^\alpha$ | max $(\tilde h_n-\tilde g_n)/\Delta_n^\alpha$ |
|---|---|---|
| sinpi r0 (0.1, 0.85) / spline r0 (1, 1.15) / cos2k r0 (0.1, 0.4) | 0.62 / 0.84 / 0.27 | 4.9 / 6.6 / 2.3 |
| sinpi r1 (0.3, 2.5) / spline r1 (2, 2.6) / cos2k r1 (0.3, 0.5) | 2.18 / 2.29 / 0.43 | 29.7 / 30.8 / 5.9 |
| sinpi r2 (1, 1.4) / spline r2 (20, 3.8) / cos2k r2 (1, 0.8) | 0.83 / 2.30 / 0.52 | 35.1 / 95.3 / 20.1 |

**(b) Chain diagnostics, $n=16\to2048$** (`t_chain.py`). The columns are:
- (A) $=\max_x|f-f_n|/\Delta_n^\alpha$;
- (B) $=\max_k|\lambda_{n,k}-(E\lambda_{n/2})_k|/\Delta_n(k/n)^\alpha$;
- (C)$\sqrt n$ $=\max_k|\lambda_{n,k}-f(k/n)|\sqrt n$;
- $D_{iv}=\max_k|\text{incr}_k|/((E\varphi_{n/2})_k-\varphi_n(k/n))$.

| case | (A) first→last (max) | (B) first→last (max) | max (C)$\sqrt n$ | max $D_{iv}$ | Lemma 8 ratio min |
|---|---|---|---|---|---|
| sinpi r0 | 0.309→0.317 | 0.314→0.314 | 0.053 | 0.63 | 1.439 |
| spline r0 | 0.383→0.475 | 0.451→0.499 | 0.081 | 0.86 | 1.439 |
| cos2k r0 | 0.123→0.172 | 0.092→0.135 | 0.028 | 0.29 | 1.439 |
| sinpi r1 | 0.406→0.341 | 1.317→1.891 | 0.068 | 1.88 | 2.003 |
| spline r1 | 0.315→0.345 | 1.149→1.942 | 0.065 | 1.93 | 2.003 |
| cos2k r1 | 0.089→0.114 (0.142) | 0.430→0.408 (0.896) | 0.030 | 0.37 | 2.003 |
| sinpi r2 | 1.160→1.120 | 2.850→2.640 | 0.037 | 1.06 | 2.822 |
| spline r2 | 2.761→2.753 (2.808) | 7.028→6.719 | 0.025 | 3.02 | 2.822 |
| cos2k r2 | 0.155→0.292 | 1.785→1.120 (2.059) | 0.013 | 0.59 | 2.822 |
| **plain $B_n$**, sinpi r1 | **0.840→4.162 (+0.47 per doubling)** | **1.484→4.311** | — | 2.21 (growing) | 2.003 |

How to read the table:
- For $r=1$, (B) rises early and then settles with a two-level period (at $k/n=\frac12$, a dyadic point of the test functions). The
  increments per two doublings are spline 0.60, 0.13, 0.07 and sinpi 0.52, 0.04, 0.01, so they shrink geometrically. A log loss would
  instead give constant increments, as plain $B_n$ shows (+0.94 per two doublings).
- The slow drift of $D_{iv}$ is explained exactly by $D_{iv}\le(B)/(\text{ratio}-1)$, with the ratio tending to $2^{\alpha/2}$
  (sinpi r0: $0.314/0.4387=0.72\ge0.63$).
- The weight norms are 1, 35.1→33.0 and 576 for $q=1,2,3$.
- None of this proves anything; it is consistent with Prop. 7 and with Lemmas 8, 11, 12.

## 4. Literature (searches run 2026-12-07)

1. **Citations of HNP** (DOI 10.1007/s00365-010-9108-5) in an open scholarly-citation index: 12 records.
   - Łatuszyński–Kosmidis–Papaspiliopoulos–Roberts (RSA 2011).
   - Lee–Doucet–Łatuszyński (2014).
   - Benkő–Coroian–Dragnev–Orive (ETNA 2019).
   - Morina–Łatuszyński–Nayar–Wendland (AAP 2022, dice enterprise).
   - Koskela–Łatuszyński–Spanò (TPB 2024).
   - Koskela–Karvonen–Łatuszyński–Spanò (arXiv:2510.01941).
   - Morina's PhD thesis (Warwick 2021; 2026 record).
   - J. Taylor (arXiv:2610.38964).
   - Four unrelated 2026 items (quantum Bernoulli factories, quantum data encodings, a matching LCA paper, and a paper on
     self-training logs).

   None proves the integer case. Morina's thesis cites HNP only in its bibliography; it has no "Zygmund" and no "Conjecture".
2. **arXiv API searches:**
   - "Bernoulli factory" (recent, all fields);
   - "New coins from old";
   - Holtz/Nazarov/Peres plus Bernoulli or coin;
   - "Zygmund" plus Bernstein or Bernoulli;
   - "simulation rate";
   - Mendo plus Bernoulli or coin (5 papers, on linear functions and power series, none on smoothness classes);
   - "dice enterprise";
   - Łatuszyński, Nayar, Wendland.

   **Web searches** for "Conjecture 34" and "New coins from old, smoothly" plus integer, Zygmund or generalized Lipschitz. No
   resolution found.
3. **2026 documents read:**
   - **Koskela–Karvonen–Łatuszyński–Spanò, arXiv:2510.01941v2** (source dated 2026-09-02), line 152: "As discussed in [HNP, Section 7],
     the natural extension of Theorem [8] to integer ρ should involve generalised Lipschitz spaces …". This treats the integer case
     as open.
   - **J. Taylor, arXiv:2610.38964** (an unrefereed October 2026 preprint): uniform query tails only. For $f^{(r)}$ Zygmund it gives
     $\sup_p\P_p(N>n)=O(n^{-\alpha/2})$. It explicitly separates this from HNP's endpoint-sensitive envelope $\Delta_n(p)^\alpha$ and
     does not prove the latter. Theorem A is strictly stronger, since $\Delta_n\le n^{-1/2}$.
   - **P. Occil, "Open Questions on the Bernoulli Factory Problem"** (online notes, version dated 2026-12-05): it lists other open
     questions and recent counterexamples by Taylor, Ma–Zhang and Perkinson (Nov 2026), and asks for HNP's hidden constants. It
     records no resolution of Conjecture 34. A code file accompanying the same notes says: "Conjecture 34 of Holtz et al. 2011 is not
     yet proved."
4. **Method-level novelty:** the individual tools are known or standard:
   - Bernstein-form quasi-interpolants reproducing $\Pi_q$;
   - local polynomial approximation of Zygmund-type functions with polynomial growth (Whitney-type estimates plus chaining; Lemma 6
     is a clean direct version);
   - Hoeffding's convex order;
   - blossom moments (Lemma 3 is a routine estimate of a classical formula);
   - HNP's barrier (Lemma 8 = HNP Step 5, KNOWN);
   - rounding (Lemma 12; KNOWN in substance from HNP and Nacu–Peres, now written out).

   I found no prior use of a non-positive quasi-interpolant to obtain **consistent** Bernstein sandwiches. The non-integer
   re-proof (Remark 1) is an alternative proof of a KNOWN theorem.

**Novelty verdict:** Theorem A (Conjecture 34 for all integer α) and Corollary B (the characterisation for integer α) are **NEW AS FAR
AS WE CAN TELL**.
