# Constructor D (fourth pass) — heat-smoothing-real (N213), Problem prob:L1 at a new exponent

Curated by Paata Ivanisvili

STATUS (2026-12-20 PT, final version). Target: Problem prob:L1 of
`paper/heat-smoothing-real/main.tex` at $p=4$ (primary), or at some $p\in(2,3]$, or at any $p>2$ outside $\{2\}\cup(4\mathbb N+2)$:
find $\varepsilon,c>0$ with $\lVert\Delta g\rVert_p\le(1-c)n\lVert g\rVert_p$ for all real $g$ of degree $\le\varepsilon n$ on $\{-1,1\}^n$.
The attack was stopped by policy at the coordinator's request (N213 moved to UNCLEAR under the project's literature policy); nothing in this file is audited.

**Outcome.** prob:L1 at $p=4$ is NOT proved, and no counterexample was found. What is new:

* (D0) [numerical] Multi-start local optimisation on $\mathcal P^n_k$, $n\in\{10,12,14\}$, every $k\le n/2+1$: the $p=4$
  influence ratio $\sum_i\lVert D_ig\rVert_4^4/(n\lVert g\rVert_4^4)$ never exceeds $k/n$ (attained by characters), and
  $\lVert\Delta g\rVert_4/(n\lVert g\rVert_4)\le0.70$. Nothing suggests failure at $p=4$.
* (D1) [proved] **Barrier theorem.** Every argument of the shape used for $p\in4\mathbb N+2$ — a pointwise inequality in the pair
  $(g(x),g(\sigma_ix))$ plus Bernstein inequalities at the exponents where they are known ($q\in\{2\}\cup(4\mathbb N+2)$), applied to
  arbitrary polynomials $P(g)$ of arbitrary degree — is provably insufficient at $p=4$, and at every $p\in(2,6)$, for every $\varepsilon>0$.
  The "edge relaxation" built from exactly this information has value $1$ (Theorem 2.3).
* (D2) [proved] The relaxation is realised by actual (high-degree) functions on cubes, which satisfy every one of those Bernstein
  inequalities for every polynomial of themselves and have influence ratio $\ge1-O(1/C)$ (Theorem 3.1).
* (D3) [proved] The functions of D2 violate the second-order constraint $\sum_i\lVert D_i\Delta g\rVert_2^2\le k\lVert\Delta g\rVert_2^2$ (§4.1).
* (D4) [proved] A two-block modification repairs this up to any fixed order $L$: there are $f=g_0+f_{\rm top}$ with $\deg g_0\le\varepsilon n$ and
  $f_{\rm top}$ on top levels with negligible $L^2$ mass, satisfying everything in D2 and the $L^2$ Bernstein inequalities for $\Delta^\ell f$,
  $\ell\le L$, with influence ratio $\ge1-O(1/C)$ (Proposition 4.1). Such $f$ fail only when infinitely many orders are used (§4.3), so a
  proof must use the degree hypothesis "at all orders" or through multi-directional quantities.

Conventions. $\Omega_n=\{-1,1\}^n$ with uniform measure, $D_ih=(h-h\circ\sigma_i)/2$, $\Delta=\sum_iD_i$,
$I_q(h):=\frac1n\sum_{i=1}^n\mathbb E\lvert D_ih\rvert^q$. For $p=4$, prob:L1 is equivalent to $I_4(g)\le(1-c)\mathbb E g^4$ on
$\mathcal P^n_{\varepsilon n}$ (constructor C, Theorem 3.1; it uses
$\lVert g\rVert_4^4=\lVert E_ig\rVert_4^4+\lVert D_ig\rVert_4^4+6\mathbb E[(E_ig)^2(D_ig)^2]$ and
$\sum_i\mathbb E[(E_ig)^2(D_ig)^2]=\frac14\sum_i\mathbb E(D_i g^2)^2\le\frac k2\mathbb E g^4$).

---

## 1. Numerics at small $n$ (D0)

Code: `code_D/cube_bern.py` (Walsh basis on all $S$ with $|S|\le k$, fast Walsh–Hadamard transform, analytic gradients,
L-BFGS-B, 12–16 starts per cell including a perturbed character and random starts weighted to the top levels). Output:
`code_D/cube_delta_p4.txt`, `code_D/cube_infl_p4.txt`. Values are lower bounds for the maxima (local optimisation).

[numerical] Influence form, $\max I_4(g)/\mathbb E g^4$ found: exactly $k/n$ (to 6 digits) for every $n\in\{10,12,14\}$ and every
$1\le k\le n/2+1$; the maximisers found are characters (flatness $\sqrt{\mathbb E g^2\,\mathbb E g^6}/\mathbb E g^4=1.0000$). This is
consistent with constructor B's Conjecture 4.1 at $p=4$ ($\sum_i\lVert D_ig\rVert_4^4\le k\lVert g\rVert_4^4$).

[numerical] Bernstein form, $\max\lVert\Delta g\rVert_4/(n\lVert g\rVert_4)$ found:

| $n$ | $k=1$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0.1000 | 0.2240 | 0.3516 | 0.4876 | 0.6244 | 0.6972 | | |
| 12 | 0.0833 | 0.1867 | 0.2930 | 0.4064 | 0.5245 | 0.6343 | 0.6883 | |
| 14 | 0.0714 | 0.1600 | 0.2512 | 0.3483 | 0.4487 | 0.5541 | 0.6394 | 0.6835 |

[numerical] The $L^4$ Bernstein constant found exceeds $k$ for $k\ge2$ (e.g. $2.24$ at $n=14,k=2$) but stays far below $n$.
Small cubes cannot see the regime that matters (dynamic ranges $\sim\varepsilon^{-O(1)}$, see §2), so this is only a sanity check.

The unrefereed note cited in the sheet (Heilman–Ivanisvili, 18 November 2026) is not available in the repository; the sheet says its
examples are for $1<p<2$, at $d/n\to0$, and that $p>2$ is not affected. I could not test its examples. [failed: not available]

---

## 2. The edge relaxation and the barrier theorem (D1)

### 2.1 What every low-degree function satisfies

For $h:\Omega_n\to\mathbb R$: $I_2(h)=\frac1n\sum_S|S|\hat h(S)^2\le\min(1,\tfrac{\deg h}n)\mathbb E h^2$. For $q=2s$ with $s$ odd,
the paper's power trick gives $\sum_i\lVert D_ih\rVert_q^q\le s\deg(h)\lVert h\rVert_q^q$, and $\lvert D_ih\rvert^q\le\frac12(\lvert h\rvert^q+\lvert h\circ\sigma_i\rvert^q)$
gives $I_q(h)\le\mathbb E h^q$. If $\deg g\le\varepsilon n$ and $P$ is a real polynomial of degree $m$, then $\deg P(g)\le\min(mk,n)$, so

$$I_q(P(g))\le\min(1,sm\varepsilon)\,\mathbb E P(g)^q\qquad(q=2s,\ s\in\{1,3,5,\dots\}).\tag{2.1}$$

**Edge measure.** $\nu_g$ := law of $(g(x),g(\sigma_ix))$, $x$ uniform on $\Omega_n$, $i$ uniform on $[n]$, independent. It is a
symmetric probability measure on $\mathbb R^2$ (the map $(x,i)\mapsto(\sigma_ix,i)$ preserves the measure), both marginals equal
$\mu_g$ = law of $g$, and $I_q(P(g))=2^{-q}\int(P(a)-P(b))^q\,d\nu_g$, $I_p(g)=2^{-p}\int\lvert a-b\rvert^p\,d\nu_g$.

**Definition 2.1.** Let $\varepsilon\in(0,1]$. A symmetric probability measure $\nu$ on $\mathbb R^2$ with finite moments and marginal
$\mu$ is *$\varepsilon$-admissible* if for every real polynomial $P$ of degree $m$ and every $q=2s$, $s$ odd,
$$\int(P(a)-P(b))^q\,d\nu\le2^q\min(1,sm\varepsilon)\int P^q\,d\mu .$$
For $p>2$ let $\Lambda_p(\varepsilon):=\sup\{\int\lvert a-b\rvert^pd\nu\,/\,(2^p\int\lvert a\rvert^pd\mu)\}$ over $\varepsilon$-admissible $\nu$.

[proved] By (2.1), $\nu_g$ is $\varepsilon$-admissible whenever $\deg g\le\varepsilon n$; hence
$\sup\{I_p(g)/\mathbb E\lvert g\rvert^p:\deg g\le\varepsilon n\}\le\Lambda_p(\varepsilon)\le1$ (the last since
$\lvert a-b\rvert^p\le2^{p-1}(\lvert a\rvert^p+\lvert b\rvert^p)$).
[proved] For $p\in4\mathbb N+2$, $\Lambda_p(\varepsilon)\le\frac p2\varepsilon$ (take $P(a)=a$, $q=p$): this is the paper's result, and
the Clarkson transfer is also of this form.

**What the relaxation contains.** Any certificate
$$(a-b)^4-8\eta(a^4+b^4)\le\sum_l c_l\Big[(P_l(a)-P_l(b))^{q_l}-2^{q_l-1}\min(1,s_lm_l\varepsilon)\big(P_l(a)^{q_l}+P_l(b)^{q_l}\big)\Big]\quad\forall a,b\in\mathbb R,$$
with finitely many terms, $c_l\ge0$, $q_l=2s_l$, $s_l$ odd, would give $\Lambda_4(\varepsilon)\le\eta$ (integrate against an admissible $\nu$;
note $\int(P(a)^q+P(b)^q)d\nu=2\int P^qd\mu$). The $p/2$-odd proof is such a certificate:
$((a-b)/2)^{2s}\le((a^s-b^s)/2)^2$ plus (2.1) for $P(a)=a^s$, $q=2$.

### 2.2 The separation lemma

**Lemma 2.2.** [proved] Let $\varepsilon\in(0,1]$ and $J:=\max\{j\in\mathbb Z_{\ge0}:(2j+1)\varepsilon<1\}$ (so $J\le\frac1{2\varepsilon}$).
Let $V\ge1$ with $L:=2V-1\ge4J^2$, an integer $N\ge8J^2$, nodes $t_l:=1+(l-\frac12)\frac LN$ ($l=1,\dots,N$), $u_0\in(0,1)$,
$B\ge4/\varepsilon$ and $d>0$ with $dV^3\ge8\varepsilon^{-6}$. Put
$$\tilde\beta:=B\,\delta_{u_0}+d\,\tfrac LN\textstyle\sum_{l=1}^N\delta_{t_l}.$$
Then for every $0\le j\le J$ and every real polynomial $Q$ of degree $\le j$: $\int Q^2\,d\tilde\beta\ge Q(1)^2/((2j+1)\varepsilon)$.

*Proof.* We may assume $Q(1)=1$. If $\lvert Q(u_0)\rvert\ge\frac12$, then $\int Q^2d\tilde\beta\ge B/4\ge1/\varepsilon$. Otherwise $Q$ is not
constant, so $1\le j\le J$, and $\lvert Q(1)-Q(u_0)\rvert>\frac12$. Write $\lVert Q\rVert_I=\sup_I\lvert Q\rvert$.

(a) Markov's inequality on $[0,2V]$: $\sup_{[0,2V]}\lvert Q'\rvert\le\frac{2j^2}{2V}\lVert Q\rVert_{[0,2V]}$. As $0<u_0<1\le2V$,
$\frac12<(1-u_0)\sup\lvert Q'\rvert\le\frac{j^2}V\lVert Q\rVert_{[0,2V]}$, so $\lVert Q\rVert_{[0,2V]}>V/(2j^2)$.

(b) Let $M:=\lVert Q\rVert_{[1,2V]}$. The affine map $\varphi(u)=(2u-1-2V)/L$ sends $[1,2V]$ onto $[-1,1]$ and $[0,1)$ into
$[-1-\frac2L,-1)$. By Chebyshev's extremal property, $\lvert Q(u)\rvert\le M\,T_j(1+\frac2L)$ on $[0,1)$. Since
$\cosh y\ge1+y^2/2$, $\operatorname{arccosh}(1+\delta)\le\sqrt{2\delta}$, so $T_j(1+\frac2L)\le\cosh(2j/\sqrt L)\le\cosh1<2$ because
$L\ge4j^2$. Hence $\lVert Q\rVert_{[0,2V]}\le2M$ and $M>V/(4j^2)$.

(c) Pick $t^*\in[1,2V]$ with $\lvert Q(t^*)\rvert=M$. Markov on $[1,2V]$ gives $\lvert Q'\rvert\le\frac{2j^2}LM$ there, so
$\lvert Q\rvert\ge M/2$ on $I:=[1,2V]\cap[t^*-\frac L{4j^2},t^*+\frac L{4j^2}]$, an interval of length $\ge\frac L{4j^2}$. The nodes form an
arithmetic progression of step $h=L/N$, and every progression point lying in $[1,2V]$ is a node; so $I$ contains at least
$\lfloor\frac N{4j^2}\rfloor\ge\frac N{8j^2}$ nodes. Therefore
$$d\tfrac LN\textstyle\sum_lQ(t_l)^2\ge d\frac LN\cdot\frac N{8j^2}\cdot\frac{M^2}4=\frac{dLM^2}{32j^2}>\frac{dLV^2}{512j^6}\ge\frac{dV^3}{512j^6}$$
(using $L\ge V$).

(d) With $2j+1\ge2j$ and $j^5\le(2\varepsilon)^{-5}$: $(2j+1)\varepsilon\cdot\frac{dV^3}{512j^6}\ge\frac{\varepsilon dV^3}{256j^5}\ge\frac{dV^3\varepsilon^6}8\ge1$. $\square$

The mechanism: a polynomial that is $\approx0$ at the small value $u_0$ and $=1$ at $u=1$ has slope $\gtrsim1$, so by Markov's inequality it
is $\gtrsim V/j^2$ somewhere on the far tail $[1,2V]$, and the tail then carries a large $L^2$ mass, even though the tail's total
first moment is tiny.

### 2.3 The theorem

**Theorem 2.3.** [proved] For every $p\in(2,6)$ and every $\varepsilon\in(0,1]$, $\Lambda_p(\varepsilon)=1$. In particular, no certificate
of the form displayed in §2.1 proves prob:L1 at $p=4$, for any $\varepsilon>0$.

*Proof.* Fix $C\ge1$. Take $J$ as in Lemma 2.2, $N:=8J^2+8$,
$V:=\big(2^{p/2}\cdot8C\varepsilon^{-6}\big)^{1/(3-p/2)}$, $d:=(2V)^{-p/2}/C$, $B:=4/\varepsilon$,
$u_0:=\min\{\frac12,(\varepsilon/(4C))^{2/(p-2)}\}$. Then $dV^3=V^{3-p/2}2^{-p/2}/C=8\varepsilon^{-6}$, and $V\ge\sqrt8\,\varepsilon^{-3}$, so
$L=2V-1\ge\varepsilon^{-2}\ge4J^2$: the hypotheses of Lemma 2.2 hold. Define, on the $a$-line,
$$\alpha:=\tfrac12(\delta_1+\delta_{-1}),\qquad \beta:=\frac B{u_0}\cdot\tfrac12(\delta_{\sqrt{u_0}}+\delta_{-\sqrt{u_0}})+\sum_{l=1}^N\frac{dL}{Nt_l}\cdot\tfrac12(\delta_{\sqrt{t_l}}+\delta_{-\sqrt{t_l}}),$$
$M:=\alpha(\mathbb R)+\beta(\mathbb R)<\infty$, $\mu:=(\alpha+\beta)/M$, and
$$\nu:=\frac1M\Big[\int\delta_{(a,-a)}\,d\alpha(a)+\int\delta_{(a,a)}\,d\beta(a)\Big].$$
$\nu$ is a symmetric probability measure (the swap maps $(a,-a)$ to $(-a,a)$ and $\alpha$ is even) with both marginals equal to $\mu$
(for the antipodal part, $-a\sim\alpha$ when $a\sim\alpha$). So: an "antipodal" part at $\lvert a\rvert=1$ and a "diagonal" part made
of a heavy atom at the small value $\sqrt{u_0}$ and a sparse tail up to $\sqrt{2V}$.

*Admissibility.* Let $P$ have degree $m$ and $q=2s$, $s$ odd. If $sm\varepsilon\ge1$ the constraint is the trivial bound
$(P(a)-P(b))^q\le2^{q-1}(P(a)^q+P(b)^q)$. Let $sm\varepsilon<1$. Write $P=P_e+P_o$ (even and odd parts) and $P_o(a)=aQ(a^2)$ with
$\deg Q=j$, $2j+1\le m$. The diagonal part contributes $0$, and $P(a)-P(-a)=2P_o(a)$, so
$M\int(P(a)-P(b))^qd\nu=2^q\int P_o^qd\alpha=2^qQ(1)^q$. For an even measure $\sigma$ and even $q$,
$\int P^qd\sigma\ge\int P_o^qd\sigma$, because $(x+y)^q+(x-y)^q=2\sum_{r\text{ even}}\binom qrx^{q-r}y^r\ge2y^q$. Hence
$$M\cdot2^q sm\varepsilon\int P^qd\mu\ge2^qsm\varepsilon\Big[Q(1)^q+\int P_o^qd\beta\Big],\qquad
\int P_o^qd\beta=\int R^2\,d\tilde\beta,\quad R(u):=u^{(s-1)/2}Q(u)^s,$$
with $\tilde\beta$ as in Lemma 2.2 (check atom by atom: $\frac B{u_0}u_0^sQ(u_0)^{2s}=B\,R(u_0)^2$ and
$\frac{dL}{Nt_l}t_l^sQ(t_l)^{2s}=d\frac LNR(t_l)^2$). $R$ is a polynomial because $s$ is odd; its degree $j'=\frac{s-1}2+sj$ satisfies
$2j'+1=s(2j+1)\le sm$, so $(2j'+1)\varepsilon<1$, i.e. $j'\le J$, and Lemma 2.2 gives
$\int R^2d\tilde\beta\ge R(1)^2/((2j'+1)\varepsilon)\ge Q(1)^{2s}/(sm\varepsilon)$. Thus the right side is $\ge2^qQ(1)^q$, which is the left side.

*Ratio.* $\int\lvert a-b\rvert^pd\nu=2^p\alpha(\{\pm1\})/M=2^p/M$ and
$M\int\lvert a\rvert^pd\mu=1+Bu_0^{p/2-1}+\sum_l d\frac LNt_l^{p/2-1}$. Here $Bu_0^{p/2-1}\le\frac4\varepsilon\cdot\frac\varepsilon{4C}=\frac1C$
(as $\frac2{p-2}(\frac p2-1)=1$, and $u_0$ is at most the second entry of the min), and
$\sum_ld\frac LNt_l^{p/2-1}\le dL(2V)^{p/2-1}\le d(2V)^{p/2}=\frac1C$ (as $p/2-1\in(0,2)$ and $t_l\le2V$). So the ratio is
$\ge1/(1+2/C)$; let $C\to\infty$. $\square$

**Remarks.** (i) [proved] At $p=6$ (or any $p\in4\mathbb N+2$) the construction must fail, and it does: the tail carries
$\int a^6d\beta\ge\int u^2d\tilde\beta\approx dV^3$, huge. The barrier is specific to $p<6$; for $p\in(6,10)$ etc. an analogous
three-level construction is plausible [to prove]. (ii) [proved] The counterexample needs three scales: the $L^2$ mass sits on small
values, the $L^4$ mass on antipodal edges at unit size, and the $L^6$ (and higher) mass on a sparse diagonal tail; the dynamic range is
$\varepsilon^{-O(1)}$ ($\sqrt{2V}\asymp_C\varepsilon^{-3}$ at $p=4$). This is constructor C's non-flatness obstruction pushed to all
polynomial test functions at once. (iii) [numerical] The relaxation was first explored with `code_D/moment_relax.py` (power-law tails,
120-digit arithmetic): e.g. $\varepsilon=0.02$, antipodal $L^4$ share $1010/1011$ with every constraint met at $\le25\%$ of its allowance;
the proof above does not depend on this. (iv) [numerical] `code_D/verify_barrier.py` rebuilds the explicit measure of the proof and checks
Lemma 2.2 through the reproducing kernel (80-digit arithmetic), admissibility for random polynomials at $q\in\{2,6,10\}$, and the ratio. For
$(p,\varepsilon,C)=(4,0.25,10),(4,0.1,10),(3,0.1,10),(5,0.1,10)$ the worst Lemma 2.2 quantity $K_j(1,1)(2j+1)\varepsilon$ is $\le0.047$ (bound $1$)
and the ratio is $\ge0.857$ (output: `code_D/verify_barrier_out.txt`); runs at $(4,0.05,10)$ and $(4,0.02,100)$ gave worst $0.012$ and $0.0049$
(ratio $0.985$ for the latter), not saved.

---

## 3. Realisation by functions on cubes (D2)

**Theorem 3.1.** [proved] For every $p\in(2,6)$, $\varepsilon\in(0,1]$ and $C\ge4$ there are $r$ and, for every $n\ge n_0(r,\varepsilon,C)$, a
function $f:\Omega_n\to\mathbb R$ such that $I_q(P(f))\le\min(1,sm\varepsilon)\mathbb EP(f)^q$ for every real polynomial $P$ of degree $m$ and
every $q=2s$, $s$ odd (exactly the inequalities (2.1) that every $g$ of degree $\le\varepsilon n$ satisfies), and
$I_p(f)\ge\frac{1-1/C}{1+3/C}\mathbb E\lvert f\rvert^p$.

*Proof.* Apply the construction of Lemma 2.2 at level $\varepsilon':=\varepsilon/2$ (parameters $J,N,V,d,L,t_l$ as in the proof of
Theorem 2.3 with $\varepsilon'$, and $B:=4/\varepsilon'$). Choose probabilities: $\pi_A:=2^{-a}$; for each $l$,
$\pi_l:=2^{-r_0}\lceil2^{r_0}\pi_A\,dL/(Nt_l)\rceil$; $\pi_0:=1-\pi_A-\sum_l\pi_l$; and $u_0:=4\pi_A/(\varepsilon'\pi_0)$, so that
$\pi_0u_0/\pi_A=B$. Take $a$ large, so that $\pi_0\ge\frac12$, $u_0<1$ and $Bu_0^{p/2-1}\le\frac1C$; then $r_0\ge a$ large, so that
$N2^{-r_0}(2V)^{p/2}\le\pi_A/C$. Let $r:=r_0+1$. All of $\pi_A,\pi_0/2,\pi_l/2$ are multiples of $2^{-r}$, so $\{-1,1\}^r$ splits into
disjoint sets $B_A$ (measure $\pi_A$), $S_0^\pm$ ($\pi_0/2$ each), $S_l^\pm$ ($\pi_l/2$ each). Let $n\ge r\max(2/\varepsilon,C)$,
$R:=\{1,\dots,r\}$, $F:=[n]\setminus R$, $w_F(x):=\prod_{i\in F}x_i$, and
$$f(x):=w_F(x)\ \text{ if }x_R\in B_A;\qquad f(x):=\pm\sqrt{u_0}\ \text{ if }x_R\in S_0^\pm;\qquad f(x):=\pm\sqrt{t_l}\ \text{ if }x_R\in S_l^\pm .$$
For $i\in F$: $f\circ\sigma_i=-f$ where $x_R\in B_A$ and $f\circ\sigma_i=f$ elsewhere. For $h=P(f)$ this gives
$D_ih=P_o(f)\mathbf 1_{\{x_R\in B_A\}}$ ($i\in F$), while $\mathbb E\lvert D_ih\rvert^q\le\mathbb E h^q$ for $i\in R$. Hence
$$I_q(h)\le\mathbb E\big[P_o(f)^q\mathbf 1_{\{x_R\in B_A\}}\big]+\tfrac rn\mathbb Eh^q=\pi_AQ(1)^q+\tfrac rn\mathbb Eh^q .$$
If $sm\varepsilon\ge1$, (2.1)'s bound is the trivial one. Otherwise, as in Theorem 2.3,
$\mathbb Eh^q\ge\mathbb EP_o(f)^q\ge\pi_A[Q(1)^q+\int R^2d\tilde\beta_\pi]$ with
$\tilde\beta_\pi:=\pi_A^{-1}\sum(\text{prob.}\times u)\delta_u$ over the diagonal atoms; $\tilde\beta_\pi\ge B\delta_{u_0}+d\frac LN\sum_l\delta_{t_l}$, and
$\int Q^2d\tilde\beta$ is monotone in the measure, so Lemma 2.2 (at $\varepsilon'$; note $sm\varepsilon'<\frac12$) gives
$\pi_AQ(1)^q\le sm\varepsilon'\,\mathbb Eh^q=\frac{sm\varepsilon}2\mathbb Eh^q$. With $\frac rn\le\frac\varepsilon2\le\frac{sm\varepsilon}2$ the constraint follows.
Finally $\sum_i\mathbb E\lvert D_if\rvert^p\ge(n-r)\pi_A$ and
$\mathbb E\lvert f\rvert^p=\pi_A\big[1+Bu_0^{p/2-1}+\pi_A^{-1}\sum_l\pi_lt_l^{p/2}\big]\le\pi_A(1+\frac1C+\frac1C+\frac1C)$ (the rounding adds at most
$N2^{-r_0}(2V)^{p/2}/\pi_A\le\frac1C$), and $r/n\le1/C$. $\square$

[proved] For fixed $r$ and $n\to\infty$ the law of $f$ does not change, so $f$ also satisfies, for large $n$, every level/hypercontractive
inequality $\lVert P(g)\rVert_q\le(q-1)^{mk/2}\lVert P(g)\rVert_2$ with $k=\varepsilon n$ (on a finite probability space
$\lVert h\rVert_q\le\pi_{\min}^{-1/2}\lVert h\rVert_2$, independent of $n$).

**Consequence.** A proof of prob:L1 at $p=4$ must use the low-degree hypothesis through something that is not a Bernstein inequality
(at known exponents) or a hypercontractive inequality for one-variable polynomials of $g$ — for instance information about $\Delta g$,
about several directions at once (2-faces, the carré du champ $\Gamma g=\sum_i(D_ig)^2$), or the Walsh support itself.

---

## 4. Higher order: finitely many orders of $\Delta$ do not help either (D3, D4)

### 4.1 The functions of Theorem 3.1 fail at second order (D3)

[proved] For the functions of Theorem 3.1 with $r$ fixed and $n\to\infty$, the second-order constraint $I_2(\Delta f)\le\varepsilon\,\mathbb E(\Delta f)^2$
(true for $\deg g\le\varepsilon n$ since $\Delta g\in\mathcal P^n_k$) fails. Indeed $K:=\max\lvert f\rvert\le\sqrt{2V}$ and
$\rho:=\sum_{i\in R}D_if$ satisfies $\lvert\rho\rvert\le rK$. Where $x_R\in B_A$: $\Delta f=(n-r)f+\rho$ and, for $i\in F$,
$\Delta f(\sigma_ix)=-(n-r)f(x)+\rho(\sigma_ix)$, so $\lvert D_i\Delta f(x)\rvert\ge(n-r)-rK$. Elsewhere $\lvert\Delta f\rvert=\lvert\rho\rvert\le rK$.
Hence $I_2(\Delta f)\ge\frac{n-r}n\pi_A((n-r)-rK)^2\sim\pi_An^2$, while
$\varepsilon\mathbb E(\Delta f)^2\le\varepsilon[\pi_A(n+rK)^2+(rK)^2]\sim\varepsilon\pi_An^2$.

### 4.2 A two-block construction that passes every order up to $L$ (D4)

**Proposition 4.1.** [proved] Let $p\in(2,6)$, $\varepsilon\in(0,1]$, $C\ge4$, $L\ge1$. There is $r_2$ such that for every large $n$ there is
$f:\Omega_n\to\mathbb R$ with
(a) $I_q(P(f))\le\min(1,sm\varepsilon)\,\mathbb EP(f)^q$ for every real polynomial $P$ of degree $m$ and every $q=2s$, $s$ odd;
(b) for $1\le\ell\le L$: $\lVert\Delta^\ell f\rVert_2\le(\varepsilon n)^\ell\lVert f\rVert_2$ and $I_2(\Delta^\ell f)\le\varepsilon\,\mathbb E(\Delta^\ell f)^2$
(both hold for every $g$ of degree $\le\varepsilon n$, since $\Delta^\ell g\in\mathcal P^n_k$);
(c) $I_p(f)\ge\frac{1-3/C}{1+3/C}\mathbb E\lvert f\rvert^p$;
(d) $f=g_0+f_{\rm top}$ with $\deg g_0\le\varepsilon n$, $f_{\rm top}$ supported on Walsh levels $\ge n-\varepsilon n$, and
$\lVert f_{\rm top}\rVert_2^2\le\frac\varepsilon2c_1^{2L}\lVert g_0\rVert_2^2$, where $c_1:=\min(\varepsilon/8,1/C)$.

*Proof.* Run the dyadic construction in the proof of Theorem 3.1 at level $\varepsilon'=\varepsilon/2$, with one change: the atom weight is
$B:=\max\{4/\varepsilon',\,2/(\varepsilon c_1^{2L})\}$ and $u_0:=B\pi_A/\pi_0$ (so $\pi_0u_0/\pi_A=B$; Lemma 2.2 only needs
$B\ge4/\varepsilon'$, and $Bu_0^{p/2-1}\le1/C$ still holds once $\pi_A=2^{-a}$ is small). Let $r_2:=r_0$ and split $\{-1,1\}^{r_2}$ into sets
$B_A,S_0,S_l$ of measures $\pi_A,\pi_0,\pi_l$. Put $a:=\mathbf 1_{B_A}$ and $b:=\sqrt{u_0}$ on $S_0$, $\sqrt{t_l}$ on $S_l$, $0$ on $B_A$ (functions
of $x_{R_2}$). For $n$ large let $r_1:=\lceil c_1n\rceil$, let $R_2,R_1,F$ be disjoint blocks of sizes $r_2,r_1,n-r_1-r_2$, and
$$f:=w_F\,a(x_{R_2})+w_{R_1}\,b(x_{R_2}).$$
The law of $f$ is the law in Theorem 3.1: $\pm1$ with probability $\pi_A/2$ each, $\pm\sqrt{u_0}$ with $\pi_0/2$, $\pm\sqrt{t_l}$ with $\pi_l/2$
($w_{R_1}$ is a uniform sign independent of $x_{R_2}$). Write $m_b:=\mathbb Eb^2$; then $m_b/\pi_A\ge B\ge2/(\varepsilon c_1^{2L})$.

(a) For $i\in F$: $f\circ\sigma_i=-w_Fa+w_{R_1}b$, so $f$ is antipodal where $x_{R_2}\in B_A$ and diagonal elsewhere, as in Theorem 3.1. For
$i\in R_1$: diagonal on $B_A$, antipodal off $B_A$, so $\mathbb E\lvert D_iP(f)\rvert^q\le\mathbb EP_o(f)^q\le\mathbb EP(f)^q$. For $i\in R_2$ use the trivial
bound. Hence $I_q(P(f))\le\pi_AQ(1)^q+\frac{r_1+r_2}n\mathbb EP(f)^q$, and the proof of Theorem 3.1 applies verbatim (the law of $f$ and the
domination $\tilde\beta_\pi\ge B\delta_{u_0}+d\frac LN\sum_l\delta_{t_l}$ are unchanged), using $\frac{r_1+r_2}n\le2c_1+\frac{r_2}n\le\frac\varepsilon2$
for $n$ large.

(b) With $\Delta_X:=\sum_{i\in X}D_i$ we have $\Delta=\Delta_F+\Delta_{R_1}+\Delta_{R_2}$, $\Delta_Fw_F=\lvert F\rvert w_F$, and $\Delta_{R_1}$ kills
functions of $(x_F,x_{R_2})$. Hence, exactly,
$$\Delta^\ell f=w_F\,(\lvert F\rvert+\Delta_{R_2})^\ell a+w_{R_1}\,(r_1+\Delta_{R_2})^\ell b
=\sum_{T\subset R_2}(\lvert F\rvert+\lvert T\rvert)^\ell\hat a(T)\,w_{F\cup T}+\sum_{T\subset R_2}(r_1+\lvert T\rvert)^\ell\hat b(T)\,w_{R_1\cup T},$$
with all the sets $F\cup T$, $R_1\cup T$ distinct. So
$\lVert\Delta^\ell f\rVert_2^2\le n^{2\ell}\pi_A+(r_1+r_2)^{2\ell}m_b\le n^{2\ell}\big[\pi_A+(\varepsilon/2)^{2\ell}m_b\big]$, and this is
$\le(\varepsilon n)^{2\ell}(\pi_A+m_b)$ because $\pi_A\le\frac\varepsilon2c_1^{2L}m_b\le\frac34\varepsilon^{2\ell}m_b$. Next,
$$I_2(\Delta^\ell f)=\frac1n\Big[\sum_T(\lvert F\rvert+\lvert T\rvert)^{2\ell+1}\hat a(T)^2+\sum_T(r_1+\lvert T\rvert)^{2\ell+1}\hat b(T)^2\Big]
\le n^{2\ell}\pi_A+\tfrac\varepsilon2\,\mathbb E(\Delta^\ell f)^2,$$
and $\mathbb E(\Delta^\ell f)^2\ge r_1^{2\ell}m_b\ge(c_1n)^{2\ell}m_b\ge\frac2\varepsilon n^{2\ell}\pi_A$. So $I_2(\Delta^\ell f)\le\varepsilon\mathbb E(\Delta^\ell f)^2$.

(c) $I_p(f)\ge\frac{\lvert F\rvert}n\pi_A\ge(1-2c_1-\frac{r_2}n)\pi_A\ge(1-\frac3C)\pi_A$, and $\mathbb E\lvert f\rvert^p\le\pi_A(1+\frac3C)$ as in Theorem 3.1.

(d) $g_0:=w_{R_1}b$ has degree $\le r_1+r_2\le\varepsilon n$; $f_{\rm top}:=w_Fa$ lives on levels $\ge\lvert F\rvert$;
$\lVert f_{\rm top}\rVert_2^2=\pi_A$, $\lVert g_0\rVert_2^2=m_b$. $\square$

So: a function of degree $\le\varepsilon n$ (whose values have the three-scale law of §2), plus a top-level perturbation of negligible
$L^2$ mass that carries almost all of the $L^4$ mass, passes every Bernstein inequality known on the cube for every polynomial of itself, and
the $L^2$ Bernstein inequalities for $\Delta^\ell f$ up to any fixed order $L$.

### 4.3 What is left

[proved] For $\varepsilon<1/2$, no member of this family passes (b) for all $\ell$: $\lVert\Delta^\ell f\rVert_2\ge\lvert F\rvert^\ell\lVert f_{\rm top}\rVert_2$
with $\lvert F\rvert\ge(1-\frac\varepsilon2)n>\varepsilon n$, while the bound is $(\varepsilon n)^\ell\lVert f\rVert_2$, so (b) for all $\ell$ forces $f_{\rm top}=0$. Equivalently, the backward heat
flow detects $f_{\rm top}$: $\lVert e^{t\Delta}f\rVert_2\ge e^{t\lvert F\rvert}\lVert f_{\rm top}\rVert_2$ exceeds $e^{t\varepsilon n}\lVert f\rVert_2$
once $t\gtrsim\log(\lVert g_0\rVert_2/\lVert f_{\rm top}\rVert_2)/n$.

Moral (heuristic, not a theorem). A proof of prob:L1 at $p=4$ has to use the degree hypothesis at an unbounded number of orders at once
(for example through $e^{t\Delta}$ on $\mathcal P^n_k$ at times $t\asymp\log(1/\varepsilon)/n$ or larger, through analyticity in $t$, or through the
exact Walsh support), or through genuinely multi-directional quantities such as $\Gamma g=\sum_i(D_ig)^2$ in $L^2$
(i.e. $\lVert\nabla g\rVert_{L^4(\ell^2)}$). Finite combinations of local Bernstein-type facts cannot do it. [to prove: a version of Proposition 4.1
for polynomials in the jet $(f,\Delta f,\dots,\Delta^Lf)$, not only for $\Delta^\ell f$ itself.]

---

## 5. Final ledger and files

| Item | Statement | Tag | Where |
|---|---|---|---|
| D0 | $p=4$, $n\in\{10,12,14\}$, $k\le n/2+1$: max influence ratio found $=k/n$ (characters); max $\lVert\Delta g\rVert_4/(n\lVert g\rVert_4)$ found $\le0.70$ | [numerical] | §1 |
| D1 | $\Lambda_p(\varepsilon)=1$ for every $p\in(2,6)$, $\varepsilon\in(0,1]$: the edge relaxation with all known Bernstein inequalities for all $P(g)$ cannot prove prob:L1 (influence form) | [proved] | Lemma 2.2, Theorem 2.3 |
| — | $\Lambda_p(\varepsilon)\le\frac p2\varepsilon$ for $p\in4\mathbb N+2$ (the paper's result, restated) | [proved] | §2.1 |
| D2 | the relaxation is realised by functions on cubes, also compatible with hypercontractivity for large $n$ | [proved] | Theorem 3.1 |
| D3 | the functions of D2 fail the second-order constraint $I_2(\Delta f)\le\varepsilon\mathbb E(\Delta f)^2$ | [proved] | §4.1 |
| D4 | $f=g_0+f_{\rm top}$ ($\deg g_0\le\varepsilon n$) passes (2.1) for all $P(f)$ and the $L^2$ bounds for $\Delta^\ell f$, $\ell\le L$, with influence ratio $\ge\frac{1-3/C}{1+3/C}$ | [proved] | Proposition 4.1 |
| — | in that family, the bounds for all $\ell$ force $f_{\rm top}=0$ ($\varepsilon<1/2$) | [proved] | §4.3 |
| — | Proposition 4.1 for polynomials in the jet $(f,\Delta f,\dots,\Delta^Lf)$ | [to prove] | §4.3 |
| — | barrier for $p\in(6,10)$ and other $p\notin4\mathbb N+2$ via more scales | [to prove] | Remark (i) after Theorem 2.3 |
| — | a $p=4$ certificate of power-trick type (pointwise two-point inequality plus Bernstein for polynomials of $g$) | [failed]: impossible by D1 | §2 |
| — | testing the examples of the Heilman–Ivanisvili note at $p=4$ | [failed]: note not available | §1 |
| — | interpolation through a bounded low-degree projection | not pursued (projection unbounded on $L^p$, `NOTE.md` §5); no claim | — |
| — | prob:L1 at $p=4$ itself | not proved; no counterexample | — |

Files in `code_D/` (all under 5 kB):
* `cube_bern.py`: small-cube optimiser for §1; outputs `cube_delta_p4.txt` (Bernstein form) and `cube_infl_p4.txt` (influence form).
* `moment_relax.py`: exploratory check of the moment relaxation with power-law tails (Remark (iii) after Theorem 2.3).
* `verify_barrier.py`: numerical check of the explicit measure of Theorem 2.3 (Remark (iv)); output `verify_barrier_out.txt`.
