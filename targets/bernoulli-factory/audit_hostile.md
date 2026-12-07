# Hostile audit (with literature duty) — bernoulli-factory (HNP Conjecture 34, P047-Q1 / N185)

Auditor: hostile auditor (fresh agent, 2026-12-07). Version audited: `constructor_A.md` as of 2026-12-07 00:15 UTC (31445 bytes),
`NOTE.md` §2 (00:16 UTC), `code_A/` (quasi.py, endtoend.py, lemma6_check.py). Independent scratch code: `/tmp/hnp_audit/indep/`
(not in the repository). Status of this file: IN PROGRESS (saved incrementally).

## 0. Summary of verdicts (filled in at the end)

(pending)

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

### 1.1 Interpretation choices (NOTE.md §2 (a)–(c), constructor §0 Remark)

**(b) Reading "(i)–(iv)" with (ii′). VALID.** The one-line argument is correct: with literal (ii), $\binom n0=1$ gives
$g_n(0)=a(n,0)\in\mathbb Z\cap[0,f(0)]=\{0\}$ (by (i), (iii)) and $h_n(0)=b(n,0)\in\mathbb Z\cap[f(0),1]=\{1\}$, so $h_n(0)-g_n(0)=1$ while
$\Delta_n(0)^\alpha=n^{-\alpha}\to0$; bound (7) fails for every admissible $f$ (probabilistically: at $p=0$ a $p$-coin alone carries no
randomness, so no $f(0)\in(0,1)$-coin can be produced). That (ii′) is what HNP intend is supported by four independent textual facts:
the abstract and the rate definition include the fair coin; Theorems 8 and 13 (the non-integer analogue and the converse that the
conjecture is "motivated by" and paired with) are stated with (ii′); and Lemma 9 explicitly reduces everything to (i), (iii), (iv) + (7).
Theorem A delivers (i), (ii′), (iii), (iv) and (7) simultaneously, so it covers both the "(ii′)" reading and the "(i), (iii), (iv) + (7)"
reading. (Minor: the converse half of Result 3 is stated in HNP only for the $p$-coin and (ii); its fair-coin version with (ii′) is
asserted in HNP without proof. It is routine — see §2.15 below where I write it out — and Conjecture 34's "Precisely, …" clause makes the
polynomial statement the actual target anyway.)

**(c) Zygmund condition for all $t$. VALID.** $\omega^*(f^{(r)},h)=O(h)$ as $h\to0$ plus boundedness of $f^{(r)}$ gives
$|\Delta_t^2f^{(r)}(u)|\le Mt$ for all admissible $u,t$ (for $t<h_0$ let $h\downarrow t$; for $t\ge h_0$ use $4\|f^{(r)}\|_\infty\le
(4\|f^{(r)}\|_\infty/h_0)t$). The admissible set $x\in[t,1-t]$ in Definition 31 is exactly $0\le u-t<u+t\le1$.

**(a) Reading "$r$ times differentiable" as $f\in C^r$. VALID WITH FIX (harmless).** The constructor asserts without proof that a
bounded Zygmund function is continuous ($r=0$) and simply *assumes* continuity of $f^{(r)}$ for $r\ge1$. Both are true, so Theorem A
covers the literal hypothesis, but the step must be written. Fix (Lemma 0, to be added):

> **Lemma 0.** Let $g:[0,1]\to\R$ satisfy $|g(u+t)-2g(u)+g(u-t)|\le Mt$ ($0\le u-t<u+t\le1$) and be bounded on some nondegenerate interval.
> Then $g$ is bounded on $[0,1]$ and $|g(x+t)-g(x)|\le\max(4Mt,\,4\sqrt{BMt},\,32Bt)$ for $0<t\le\frac16$, $B=\sup|g|$; in particular $g$ is
> continuous.
>
> *Proof.* Propagation: if $|g|\le B_0$ on $[a,b]$, $L=b-a$, then for $y\in(b,\min(1,b+L)]$ take $u=\frac{y+a}2\in[a,b]$, $t=\frac{y-a}2$:
> $g(y)=2g(u)-g(a)+O(Mt)$, so $|g(y)|\le3B_0+M$; symmetrically on $[\max(0,a-L),a)$. Each step triples the interval or reaches an
> endpoint. Continuity: fix $t\le\frac16$ and $x$; put $d_j=g(x+(j+1)t)-g(x+jt)$ (or the mirror-image chain to the left, one of the two
> has $\ge\frac1{4t}$ admissible steps). Then $d_j-d_{j-1}=\Delta_t^2g(x+jt)$, so $|d_j-d_0|\le jMt$. If $\varepsilon=|d_0|$, then for
> $J\le\min(\frac1{4t},\frac\varepsilon{2Mt})$ all $d_j$ ($j<J$) have the sign of $d_0$ and modulus $\ge\varepsilon/2$, so
> $2B\ge|\sum_{j<J}d_j|\ge J\varepsilon/2$. Choosing $J$ maximal gives the bound. $\square$
>
> *Use.* $r=0$: $f$ is bounded (values in $(0,1)$), hence continuous. $r\ge1$: $f^{(r)}$ is a derivative, hence of Baire class 1, hence
> continuous at the points of a dense $G_\delta$ set, hence bounded on some interval; Lemma 0 gives $f^{(r)}\in C[0,1]$, i.e. $f\in C^r$.
> Continuity of $f$ also makes "bounded strictly between 0 and 1" equivalent to $\delta\le f\le1-\delta$ for some $\delta>0$.

## 2. Line-by-line audit

(in progress)

## 3. Independent numerics

(pending)

## 4. Literature

(pending)
