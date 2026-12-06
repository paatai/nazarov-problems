# smooth-backward-uniqueness (P134-Q2) — Blind reconstruction (level 1)

- Role: blind reconstructor, **level 1**. I was given only the setting of Nazarov–Zumbrun §1 (equation (1.1), hypotheses (1.2),
  the notion of weak $L^2_{loc}$ solution) and the four claimed conclusions (TA), (CB), (CC), (TL).
- Source: F. Nazarov, K. Zumbrun, arXiv:2203.14862, Kinet. Relat. Models 15 (2022); TeX at `data/src/P134/main.tex` (cited as NZ).
- Date: 2026-12-06.
- Blindness record: before Phase 1 was saved, the only repository files I read were `targets/ROLES.md`, `data/src/P134/main.tex`,
  and (for formatting only) the first lines of `targets/nazarov-q9/blind_reconstruction.md`. I opened no file of
  `targets/smooth-backward-uniqueness/` other than this output file, and I deliberately did not open the sibling folder
  `targets/backward-uniqueness/`. Scratch code is in `/tmp/sbu_check/` (not in the repository).

## Phase 1 summary

| claim | tag | what is proved below |
|---|---|---|
| (TA) analyticity, $\lVert x^{(k)}(t)\rVert\le Ck!Q^kt^{-k}$, $Q$ independent of $A$ | **[proved]** | Theorem 2.1: for all $t>0$, $k\ge1$, with $C,Q$ depending only on $\gamma$, $K/\rho$, $C_{\mathcal G}K/\rho^2$ ($K=\operatorname{ess\,sup}\lvert x\rvert$); neither depends on $A$, not even on $\lVert A\rVert$. For $\gamma\le 1/4$ this uses NZ Thm 1.3 exactly as stated; for $1/4<\gamma<1$ the estimates are proved, and the only extra input is the qualitative $C^\infty$ statement of NZ Remark 1.2 |
| (CB) backward uniqueness for such $\mathcal G$, any bounded self-adjoint $A$ | **[proved]** | Corollary 3.1 (same caveat on $\gamma$ as (TA)) |
| (CC) bilinear $\mathcal G(x)=B(x,x)$, $\operatorname{ess\,sup}\lVert x_i\rVert<1/(48\lVert B\rVert)$ | **[proved]** | Theorem 4.1, under the weaker smallness $\operatorname{ess\,sup}\lVert x_i\rVert<1/(8\lVert B\rVert)$, with absolute constants; uses NZ Thm 1.3 exactly as stated (constant $1/4$) |
| (TL) linear $\mathcal G=L$, $\lVert L\rVert<1$, all bounded weak solutions | **[proved]** | Theorem 5.1: self-contained (does not use NZ Thm 1.3), valid for every $\lVert L\rVert<1$, with $Q_L=e(1+\gamma)/(1-\gamma)$ |

How derivatives of $x$ are controlled, in one paragraph. Differentiating the equation $k$ times gives
$Ax^{(k+1)}=-x^{(k)}+(\mathcal G\circ x)^{(k)}$. This controls only $h=Ax^{(k+1)}$, never $x^{(k+1)}$ itself, because $A$ may be
non-injective or have $0$ in its essential spectrum. The quadratic form $\langle Ax^{(k+1)},x^{(k+1)}\rangle$ satisfies
$\frac{d}{dt}\langle Ax^{(k+1)},x^{(k+1)}\rangle\le-(1-\gamma)\lvert x^{(k+1)}\rvert^2+(\text{lower order})$. The NZ energy
corollary (NZ Cor. 2.2) turns the bound on $h$ over $(t',t)$ into an $L^2(t,\infty)$ bound on $x^{(k+1)}$ at the price
$(t-t')^{-1}$. Choosing $t-t'=t/(k+1)$ costs a factor of about $e(k+1)/t$ per derivative, which yields $k!$ growth. The nonlinear
Faà di Bruno terms are summed with Cauchy–Kovalevskaya-type weights: $k!Q^k/k^2$ for $L^2$ norms and $k!Q^{k+1/2}/k^{3/2}$ for sup
norms. No inverse of $A$ appears anywhere. All quantities are invariant under $t\mapsto\lambda t$, $A\mapsto A/\lambda$, which is
why nothing depends on $A$. The one circular step is $k=1$: bounding $x''$ needs $\sup\lvert x'\rvert$, which in turn needs $x''$.
It is closed by absorption, using the a priori finiteness supplied by NZ Thm 1.3. For (CB) the identity theorem then applies on
the connected set $(0,\infty)$.

---

## 0. Setting, conventions, and exactly what is used from NZ

- $\mathbb H$ is a real separable Hilbert space with norm $\lvert\cdot\rvert$. Norms of multilinear maps are operator norms. $A$ is
  bounded and self-adjoint, with no sign or injectivity assumption.
- A *weak $L^2_{loc}$ solution* is $x\in L^2_{loc}((0,\infty);\mathbb H)$ (Bochner) with $Ax\in H^1_{loc}((0,\infty);\mathbb H)$
  and $(Ax)'=-x+\mathcal G(x)$ a.e. It is *bounded* if $x\in L^\infty$. Put $K:=\operatorname{ess\,sup}_{t>0}\lvert x(t)\rvert$.
- Numbering in the TeX: the theorem counter is shared and numbered within sections. The main theorem is **Theorem 1.3**
  (label `mainthm`). The $\gamma$-remark is **Remark 1.2**. The scalar comparison lemma is **Lemma 2.1**, the energy corollary
  **Corollary 2.2**, and the "key observation" $\frac{d}{dt}\langle Ax,x\rangle=2\langle(Ax)',x\rangle$ is **Lemma 2.3** (label
  `2.1lem`). The difference-quotient lemma is **Lemma A.1**.

**NZ Theorem 1.3 (exact hypotheses).** Let $A$ be constant, bounded and self-adjoint, and let $\mathcal G\in C^\infty$ satisfy (1.2):
$\mathcal G(0)=0$, $\sup_{x\in\mathbb H}\lVert D_x\mathcal G\rVert\le 1/4$, and $\sup_{x\in\mathbb H}\lVert D^k_x\mathcal G\rVert<\infty$
for all $k$. These are **global** bounds, over all of $\mathbb H$. Conclusion: every weak $L^2_{loc}$ solution in $L^\infty(0,\infty)$
is $C^\infty$ on $(0,\infty)$, and $\lvert x^{(k)}(t)\rvert\le Ct^{-k}$ for $0<t<1$ and $\le Ce^{-ct}$ for $t\ge1$. Here $c$ depends
on $\lVert A\rVert$, and $C$ on $\lVert x\rVert_\infty,\lVert A\rVert,k,\sup\lVert D^j\mathcal G\rVert$ for $j\le k+1$.
**NZ Remark 1.2** asserts that $1/4$ may be replaced by any $\gamma<1$ "with essentially no change in the arguments", with a
one-line footnote. This is an assertion, not a written proof, and I flag every use of it.

I re-checked the proofs of NZ Lemma 2.1, Corollary 2.2, Lemma 2.3 and Lemma A.1(i), which are elementary and correct; the forms used
are restated below. All other NZ results are unused.

**(Q0) Consequences of NZ Thm 1.3 used below.** Suppose NZ Thm 1.3 applies to the bounded weak solution $x$. After modification on
a null set, $x\in C^\infty((0,\infty);\mathbb H)$ (strong derivatives), and:

- (a) $Ax^{(j+1)}(t)=-x^{(j)}(t)+(\mathcal G\circ x)^{(j)}(t)$ for **all** $t>0$ and $j\ge0$.
- (b) For each $j\ge1$, $A_j:=\sup_{s>0}s^{j-1/2}\lVert x^{(j)}\rVert_{L^2(s,\infty)}<\infty$ and
  $B_j:=\sup_{s>0}s^j\lvert x^{(j)}(s)\rvert<\infty$.
- (c) $\lvert x(t)\rvert\le K$ for all $t>0$. The set $\{\lvert x\rvert>K\}$ is open and null, hence empty.

Proof. (a) $Ax$ is $C^\infty$, and its classical derivative $Ax'$ equals the weak derivative a.e. So $Ax'=-x+\mathcal G(x)$ a.e.;
both sides are continuous, so equality holds everywhere. Now differentiate $j$ times; $\mathcal G\circ x$ is $C^\infty$ by the chain
rule. (b) For $s<1$,
$\int_s^\infty\lvert x^{(j)}\rvert^2\le C^2\int_s^1u^{-2j}du+C^2\int_1^\infty e^{-2cu}du\le C^2s^{1-2j}/(2j-1)+C^2/(2c)$, and for
$s\ge1$ it is $\le C^2e^{-2cs}/(2c)$. The bound on $B_j$ is immediate. These finite numbers depend on $A$, but they are used only
**qualitatively** (as finiteness), never inside a constant.

## 1. Tools

**Lemma 1.1 (energy lemma = NZ Cor. 2.2 on a half-line).** Let $t_0\ge0$, $h,y\in L^2((t_0,\infty);\mathbb H)$, and
$0\le f\in L^1(t_0,\infty)$. Suppose $F:=\langle h,y\rangle$ is locally absolutely continuous on $(t_0,\infty)$ with
$F'\le-\lvert y\rvert^2+f$ a.e. Then for $t_0<t'<t$,
$$\int_t^\infty\lvert y\rvert^2\le\int_{t'}^\infty f+\frac{1}{(t-t')^2}\int_{t'}^t\lvert h\rvert^2 .$$
No sign condition on $A$ or on $F$ is needed.

*Proof.* Fix $\varepsilon>0$. Since $F^2\le\lvert h\rvert^2\lvert y\rvert^2$, we have $F'\le-gF^2+f$ with $g=(\lvert h\rvert^2+\varepsilon)^{-1}$.
NZ Lemma 2.1 then gives $F(t)\le\int_{t'}^tf+(\int_{t'}^tg)^{-1}$.

Re-check of NZ Lemma 2.1: let $G:=F-\int_{t'}^{\cdot}f$. If $G\le0$ somewhere in $(t',t)$, use $F'\le f$. Otherwise $G>0$ there,
$G'\le-gG^2$, and $(1/G)'\ge g$; let the lower endpoint tend to $t'$.

By Cauchy–Schwarz, $(\int_{t'}^tg)^{-1}\le(t-t')^{-2}\int_{t'}^t(\lvert h\rvert^2+\varepsilon)$; let $\varepsilon\to0$. Since
$F\in L^1(t,\infty)$, there are $T_n\to\infty$ with $F(T_n)\to0$. Integrating $F'\le-\lvert y\rvert^2+f$ over $(t,T_n)$ and letting
$n\to\infty$ gives $\int_t^\infty\lvert y\rvert^2\le F(t)+\int_t^\infty f$. $\square$

**Lemma 1.2 (Sobolev on a half-line).** If $f\in C^1([s,\infty);\mathbb H)$ and $f,f'\in L^2(s,\infty)$, then
$\lvert f(s)\rvert^2\le2\lVert f\rVert_{L^2(s,\infty)}\lVert f'\rVert_{L^2(s,\infty)}$.

*Proof.* $\lvert f(u)\rvert^2-\lvert f(s)\rvert^2=2\int_s^u\langle f,f'\rangle$, and the integral converges absolutely as
$u\to\infty$. So $\lim\lvert f(u)\rvert^2$ exists, and it is $0$ because $\lvert f\rvert^2\in L^1$. $\square$

Under (Q0)(b) this gives
$$B_j^2\le2A_jA_{j+1},\qquad\text{since}\qquad\lvert x^{(j)}(s)\rvert^2\le2A_js^{-j+1/2}A_{j+1}s^{-j-1/2}.$$

**Lemma 1.3 (Faà di Bruno and counting).** Let $\mathcal G\in C^\infty(\mathbb H;\mathbb H)$ (Fréchet) and $x\in C^\infty(I;\mathbb H)$.
Then $(\mathcal G\circ x)^{(m)}=\sum_{\pi\in\Pi_m}D^{\lvert\pi\rvert}\mathcal G(x)[x^{(\lvert P\rvert)}]_{P\in\pi}$, where $\Pi_m$ is
the set of set partitions of $\{1,\dots,m\}$. The one-block term is $D\mathcal G(x)x^{(m)}$. Put
$R_m:=(\mathcal G\circ x)^{(m)}-D\mathcal G(x)x^{(m)}$, the sum over $\lvert\pi\rvert\ge2$, with $R_0:=0$ (also $R_1=0$).

- If $\lvert\pi\rvert=l\ge2$ with block sizes $j_1\ge\dots\ge j_l$, then $j_1\le m-1$ and $j_i\le\lfloor m/2\rfloor$ for $i\ge2$.
- For symmetric $\Phi\ge0$:
  $\sum_{\lvert\pi\rvert=l}\Phi(\text{sizes})=\frac{m!}{l!}\sum_{(j_1,\dots,j_l)\in\mathbb N^l,\ \sum j_i=m}\Phi(j)/\prod j_i!$.

*Proof.* The formula follows from the chain rule for Fréchet derivatives by induction. For the counting: there are $m!/\prod j_i!$
ordered partitions with block sizes $(j_i)$, and each unordered partition arises from exactly $l!$ ordered ones. $\square$

**Lemma 1.4 (summation).** Let $\zeta:=\zeta(3/2)=2.612\ldots$, $a,b,Q>0$, and $2\le l\le m$. Write $i_{\max}$ for the first index of
a maximal entry. Then
$$\sum_{(j_1,\dots,j_l)\in\mathbb N^l,\ \sum j_i=m}aQ^{j_{i_{\max}}}j_{i_{\max}}^{-2}\prod_{i\ne i_{\max}}bQ^{j_i}j_i^{-3/2}\ \le\ l^3a(\zeta b)^{l-1}Q^mm^{-2}.$$

*Proof.* We have $j_{i_{\max}}\ge m/l$. Choose the position $i_0$ of the maximum ($l$ choices). The other $l-1$ entries run freely
over $\mathbb N$; dropping the constraint only enlarges the sum. Use $\sum_{j\ge1} j^{-3/2}=\zeta$. $\square$

**Lemma 1.5 (analyticity and identity theorem).**

- (a) Let $u\in C^\infty(I;\mathbb H)$ and suppose $\lvert u^{(n)}(s)\rvert\le Mn!r^{-n}$ for all $n$ and all
  $s\in[t_0-\delta,t_0+\delta]\subset I$. Then $u(t)=\sum_n u^{(n)}(t_0)(t-t_0)^n/n!$, converging in norm, for
  $\lvert t-t_0\rvert<\min(\delta,r)$.
- (b) If $u_1,u_2\in C^\infty((0,\infty);\mathbb H)$ satisfy (a) at every $t_0>0$ (with $M,r,\delta$ allowed to depend on $t_0$),
  and $u_1=u_2$ on $(t',\infty)$, then $u_1=u_2$ on $(0,\infty)$.

*Proof.* (a) Taylor's formula with integral remainder holds for $C^n$ Banach-valued functions (apply it to $\langle u,e\rangle$ and
take the sup over $\lvert e\rvert\le1$). The remainder is at most $M(\lvert t-t_0\rvert/r)^n\to0$.
(b) Let $S:=\{t>0:\ u_1^{(n)}(t)=u_2^{(n)}(t)\ \forall n\}$. It is closed in $(0,\infty)$, contains $(t',\infty)$, and is open by (a)
applied to $u_1-u_2$. Since $(0,\infty)$ is connected, $S=(0,\infty)$. $\square$

## 2. Claim (TA)

**Theorem 2.1.** Assumptions:

- $A$ is bounded and self-adjoint.
- $\mathcal G\in C^\infty$ satisfies (1.2) **globally**, with a constant $\gamma\in(0,1)$ in place of $1/4$ (see the caveat below).
- $x$ is a bounded weak solution with $K>0$.
- There is a ball $\mathfrak B$ (any centre) with $x(t)\in\mathfrak B$ for a.e. $t$, and there are $C_{\mathcal G}\ge0$, $\rho>0$ with
  $\lVert D^l\mathcal G(z)\rVert\le C_{\mathcal G}\,l!\,\rho^{-l}$ for all $l\ge2$ and $z\in\mathfrak B$.

Conclusion: the continuous representative of $x$ is real-analytic on $(0,\infty)$, and
$$\lvert x^{(k)}(t)\rvert\le C\,k!\,Q^k\,t^{-k}\qquad(t>0,\ k\ge1).$$
Here $C:=\sqrt2\,\bar A_1/\sqrt Q$ with $\bar A_1:=(1+\gamma)K/(1-\gamma)$, and $Q$ is any number $\ge Q_0(\gamma,K/\rho,C_{\mathcal G}K/\rho^2)$
from (2.9). Neither $C$ nor $Q$ depends on $A$.

*Caveat on $\gamma$.* For $\gamma\le1/4$, NZ Thm 1.3 applies as stated, and Theorem 2.1 is fully proved. For $1/4<\gamma<1$ the only
additional input is the qualitative conclusion (Q0), which NZ assert in Remark 1.2. Every quantitative step below is proved for
every $\gamma<1$.

*Which values of $\mathcal G$ are used.* The bound on $D^l\mathcal G$ extends to $\overline{\mathfrak B}$ by continuity, and
$x(t)\in\overline{\mathfrak B}$ for all $t$. Only $D^l\mathcal G(x(t))$ for $l\ge2$ is used, together with the global bound
$\lVert D\mathcal G\rVert\le\gamma$ (for $D\mathcal G(x(t))$, and for $\lvert\mathcal G(x)\rvert\le\gamma\lvert x\rvert$ along the
segment $[0,x]$).

*Proof.* Write $a_j(s):=\lVert x^{(j)}\rVert_{L^2(s,\infty)}$.

**Step 0.** By (Q0), $x\in C^\infty$ and all $A_j,B_j$ are finite. Moreover $Ax'=-x+\mathcal G(x)$, and
$Ax^{(k+1)}=-x^{(k)}+D\mathcal G(x)x^{(k)}+R_k$ for $k\ge1$.

**Step 1 (one-step estimate).** For $k\ge0$ and $0<t'<t$:
$$a_{k+1}(t)\le\frac1{1-\gamma}\Big[\lVert R_{k+1}\rVert_{L^2(t',\infty)}+\frac{\lVert Ax^{(k+1)}\rVert_{L^2(t',t)}}{t-t'}\Big],\tag{2.1}$$
$$\lvert Ax^{(k+1)}\rvert\le(1+\gamma)\lvert x^{(k)}\rvert+\lvert R_k\rvert\quad\text{pointwise.}\tag{2.2}$$

Let $y:=x^{(k+1)}$, $h:=Ax^{(k+1)}/(1-\gamma)$, and $F:=\langle h,y\rangle\in C^1$. Because $A$ is self-adjoint,
$F'=2\langle Ax^{(k+2)},x^{(k+1)}\rangle/(1-\gamma)$. By (Q0)(a) at order $k+1$, $Ax^{(k+2)}=-y+D\mathcal G(x)y+R_{k+1}$. Using
$\lVert D\mathcal G(x)\rVert\le\gamma$ and $2\lvert R\rvert\lvert y\rvert\le(1-\gamma)\lvert y\rvert^2+\lvert R\rvert^2/(1-\gamma)$:
$$F'\le\frac{-2(1-\gamma)\lvert y\rvert^2+2\lvert R_{k+1}\rvert\lvert y\rvert}{1-\gamma}\le-\lvert y\rvert^2+\frac{\lvert R_{k+1}\rvert^2}{(1-\gamma)^2}.$$

Integrability, by (Q0)(b): for every $t''>0$, $h,y\in L^2(t'',\infty)$. Also $f:=\lvert R_{k+1}\rvert^2/(1-\gamma)^2\in L^1(t'',\infty)$,
since each term of $R_{k+1}$ is a bounded multilinear form applied to one $L^2$ factor and bounded factors. Lemma 1.1 on
$(t'',\infty)$ with $t''<t'$, together with $\sqrt{u+v}\le\sqrt u+\sqrt v$, gives (2.1).

(2.2) follows from Step 0 for $k\ge1$. For $k=0$, $\lvert\mathcal G(x)\rvert=\lvert\mathcal G(x)-\mathcal G(0)\rvert\le\gamma\lvert x\rvert$
by the mean value inequality and global (1.2).

**Step 2 ($k=0$).** Here $R_1=0$ and $\lvert Ax'\rvert\le(1+\gamma)K$, so
$a_1(t)\le(1-\gamma)^{-1}(t-t')^{-1}(1+\gamma)K(t-t')^{1/2}$. Letting $t'\downarrow0$:
$$A_1\le\bar A_1=(1+\gamma)K/(1-\gamma).\tag{2.3}$$

**Step 3 ($k=1$, the only circular step).** Take $t'=t/2$. Then $R_2=D^2\mathcal G(x)[x',x']$ and
$\lvert R_2\rvert\le2C_{\mathcal G}\rho^{-2}\lvert x'\rvert^2$. Hence
$$\lVert R_2\rVert_{L^2(t/2,\infty)}\le2C_{\mathcal G}\rho^{-2}\sup_{s\ge t/2}\lvert x'(s)\rvert\,a_1(t/2)\le4\sqrt2\,C_{\mathcal G}\rho^{-2}A_1B_1t^{-3/2},$$
$$(t/2)^{-1}\lVert Ax''\rVert_{L^2(t/2,t)}\le2\sqrt2(1+\gamma)A_1t^{-3/2}.$$
So $A_2\le(1-\gamma)^{-1}\big[4\sqrt2C_{\mathcal G}\rho^{-2}A_1B_1+2\sqrt2(1+\gamma)A_1\big]$. Insert $B_1\le\sqrt{2A_1A_2}$ from
Lemma 1.2:
$$A_2\le pA_2^{1/2}+q,\qquad p:=\frac{8C_{\mathcal G}A_1^{3/2}}{(1-\gamma)\rho^2},\quad q:=\frac{2\sqrt2(1+\gamma)A_1}{1-\gamma}.$$
Since $A_2<\infty$ by (Q0)(b), $u:=A_2^{1/2}$ satisfies $u^2\le pu+q\le u^2/2+p^2/2+q$. Therefore
$$A_2\le p^2+2q\le\bar A_2:=\frac{64C_{\mathcal G}^2\bar A_1^3}{(1-\gamma)^2\rho^4}+\frac{4\sqrt2(1+\gamma)\bar A_1}{1-\gamma}.\tag{2.4}$$
This is the only place where the a priori finiteness from NZ is used for absorption. NZ's constants do not enter.

**Step 4 (nonlinear terms).** Write $\alpha_j:=A_j/j!$ and $\beta_j:=B_j/j!$.

*Lemma 2.2.* Let $m\ge2$, $a,b,Q>0$, and $\eta:=\zeta b/\rho\le1/2$. Assume $\alpha_j\le aQ^jj^{-2}$ for $1\le j\le m-1$ and
$\beta_j\le bQ^jj^{-3/2}$ for $1\le j\le\lfloor m/2\rfloor$. Then for every $s>0$
$$\lVert R_m\rVert_{L^2(s,\infty)}\le102\,(C_{\mathcal G}/\rho)\,\eta\,a\,m!\,Q^mm^{-2}s^{-m+1/2}.\tag{2.5}$$

*Proof.* Take a partition with $l\ge2$ blocks of sizes $j_1\ge\dots\ge j_l$. Put the largest-block factor in $L^2$ and the others in
sup norm:
$$\lVert D^l\mathcal G(x)[\dots]\rVert_{L^2(s,\infty)}\le C_{\mathcal G}l!\rho^{-l}\,a_{j_1}(s)\prod_{i\ge2}\sup_{u\ge s}\lvert x^{(j_i)}(u)\rvert\le C_{\mathcal G}l!\rho^{-l}s^{-m+1/2}\,j_1!\alpha_{j_1}\prod_{i\ge2}j_i!\beta_{j_i}.$$
By Lemma 1.3 the indices lie in the ranges of the hypotheses. Apply the counting of Lemma 1.3 to the symmetric
$\Phi=l!\rho^{-l}\prod j_i!\cdot\alpha_{j_{\max}}\prod_{\text{others}}\beta$. The $l!$ cancels, and
$\sum_{\lvert\pi\rvert=l}\le C_{\mathcal G}m!\rho^{-l}s^{-m+1/2}\sum_{\text{ordered}}\alpha_{j_{\max}}\prod\beta$.

Each actual term is at most the explicit number $aQ^{j_{\max}}j_{\max}^{-2}\prod bQ^{j_i}j_i^{-3/2}$, and by Lemma 1.4 the sum of
these numbers is at most $l^3a(\zeta b)^{l-1}Q^mm^{-2}$. Summing over $l\ge2$:
$\lVert R_m\rVert\le C_{\mathcal G}\rho^{-1}a\,m!Q^mm^{-2}s^{-m+1/2}\sum_{l\ge2}l^3\eta^{l-1}$. Finally, for $\eta\le1/2$,
$\sum_{l\ge2}l^3\eta^{l-1}\le\eta\sum_{l\ge2}l^32^{2-l}=102\,\eta$. $\square$

*Why weights are needed.* With the plain geometric ansatz $\alpha_j\le aQ^j$, the number of compositions $\binom{m-1}{l-1}$ makes the
sum over $l$ of order $(1+b/\rho)^{m}Q^m$, and the induction cannot close. The weights $j^{-2}$ and $j^{-3/2}$ make the convolution
sums bounded.

**Step 5 (induction).** Fix $Q$ with (2.9) below. Set $a:=\bar A_1/Q$, $b:=\sqrt2\,\bar A_1/\sqrt Q$, and $\eta:=\zeta b/\rho$. The claim
is that $\alpha_j\le aQ^jj^{-2}$ for every $j\ge1$.

*Base cases.* $\alpha_1=A_1\le\bar A_1=aQ$. Also $\alpha_2=A_2/2\le\bar A_2/2\le aQ^2/4$, which holds because $Q\ge2\bar A_2/\bar A_1$.

*From $L^2$ bounds to sup bounds.* If $\alpha_j\le aQ^jj^{-2}$ and $\alpha_{j+1}\le aQ^{j+1}(j+1)^{-2}$, then Lemma 1.2 gives
$\beta_j^2\le2(j+1)\alpha_j\alpha_{j+1}\le2a^2Q^{2j+1}/(j^2(j+1))$, so
$$\beta_j\le\sqrt2\,a\sqrt Q\,Q^jj^{-3/2}=bQ^jj^{-3/2}.\tag{2.6}$$

*Step $k\to k+1$ ($k\ge2$).* Assume $\alpha_j\le aQ^jj^{-2}$ for $j\le k$. By (2.6), $\beta_j\le bQ^jj^{-3/2}$ for $j\le k-1$. Since
$\lfloor(k+1)/2\rfloor\le k-1$ and $\lfloor k/2\rfloor\le k-1$, Lemma 2.2 applies with $m=k+1$ and with $m=k$.

In (2.1)–(2.2) take $t'=kt/(k+1)$, so that $t-t'=t/(k+1)$. Use $\lVert x^{(k)}\rVert_{L^2(t',\infty)}\le k!\alpha_kt'^{-k+1/2}$,
(2.5) with $s=t'$, $(t/t')^{k+1/2}=(1+1/k)^{k+1/2}\le2\sqrt2$, and $(t/t')^{k-1/2}\le e$. This gives
$$t^{k+1/2}a_{k+1}(t)\le\frac{1}{1-\gamma}\Big[2\sqrt2\cdot102\,\tfrac{C_{\mathcal G}}{\rho}\eta a(k+1)!Q^{k+1}(k+1)^{-2}+(k+1)e\big((1+\gamma)k!\alpha_k+102\,\tfrac{C_{\mathcal G}}{\rho}\eta a\,k!Q^kk^{-2}\big)\Big].$$
Divide by $(k+1)!$ and use $\alpha_k\le aQ^kk^{-2}$ and $(k+1)^2/k^2\le9/4$:
$$\alpha_{k+1}\le aQ^{k+1}(k+1)^{-2}\cdot\frac1{1-\gamma}\Big[289\,\tfrac{C_{\mathcal G}}{\rho}\eta+\tfrac{9e}{4Q}\big((1+\gamma)+102\,\tfrac{C_{\mathcal G}}{\rho}\eta\big)\Big].\tag{2.7}$$

For $Q\ge1$, the factor multiplying $aQ^{k+1}(k+1)^{-2}$ is $\le1$ provided
$$\eta\le\tfrac12,\qquad913\,\tfrac{C_{\mathcal G}}{\rho}\,\eta\le\tfrac{1-\gamma}2,\qquad\tfrac{12.3}{Q}\le\tfrac{1-\gamma}2.\tag{2.8}$$
Since $\eta=\zeta\sqrt2\,\bar A_1/(\rho\sqrt Q)\le3.70\,\bar A_1/(\rho\sqrt Q)$, all conditions (including the base case) hold when
$$Q\ \ge\ Q_0:=\max\Big\{\frac{25}{1-\gamma},\ \frac{2\bar A_2}{\bar A_1},\ \Big(\frac{7.4\,\bar A_1}{\rho}\Big)^2,\ \Big(\frac{6760\,C_{\mathcal G}\bar A_1}{(1-\gamma)\rho^2}\Big)^2\Big\}.\tag{2.9}$$
Here $2\bar A_2/\bar A_1=128C_{\mathcal G}^2\bar A_1^2/((1-\gamma)^2\rho^4)+8\sqrt2(1+\gamma)/(1-\gamma)$ and $\bar A_1=(1+\gamma)K/(1-\gamma)$.
So $Q_0$ depends only on $\gamma$, $K/\rho$ and $C_{\mathcal G}K/\rho^2$. The induction closes: $\alpha_j\le aQ^jj^{-2}$ and
$\beta_j\le bQ^jj^{-3/2}$ for all $j\ge1$.

**Step 6 (conclusion).** We get $\lvert x^{(k)}(t)\rvert\le k!\beta_kt^{-k}\le b\,k!Q^kk^{-3/2}t^{-k}\le C\,k!Q^kt^{-k}$ with $C=b$.
Real-analyticity follows from Lemma 1.5(a) at each $t_0$, with $\delta=t_0/2$ and $r=t_0/(2Q)$. $\square$

*Remarks.*

1. Independence of $A$. The only $A$-dependent inputs are the finiteness statements (Q0)(b). They are used in Step 1 (the
   integrability required by Lemma 1.1) and in Step 3 (absorption). As a consistency check: if $y(s)=x(\lambda s)$, then
   $\frac{d}{ds}((A/\lambda)y)=-y+\mathcal G(y)$, and the bound $s^k\lvert y^{(k)}(s)\rvert\le Ck!Q^k$ is invariant.
2. The linear diagonal example of NZ Remark 2.4 ($\lvert x^{(k)}(t)\rvert\le(k/(et))^k\lvert x(0)\rvert$) shows that the form
   $k!Q^kt^{-k}$, uniform in $A$, is the natural one.
3. A route of the form "$x^{(k+1)}=A^{-1}(\dots)$" is unavailable: $A$ may be non-injective, or injective with $0$ in its essential
   spectrum. Above, $A$ is only ever applied, never inverted, and no lower bound on $A$ is used.

## 3. Claim (CB)

**Corollary 3.1.** Assumptions:

- $A$ is bounded and self-adjoint (indefinite and non-injective allowed), and $\mathcal G$ satisfies (1.2).
- $x_1,x_2$ are bounded weak solutions, each satisfying the hypothesis of Theorem 2.1 (with its own ball and its own constants;
  for instance, a common ball containing the values of both).
- $x_1=x_2$ a.e. on $(t',\infty)$.

Then $x_1=x_2$ a.e. on $(0,\infty)$.

*Proof.* Take continuous representatives. They agree on $(t',\infty)$, because continuous functions equal a.e. on an open set are
equal there. By Theorem 2.1, both satisfy the hypothesis of Lemma 1.5(a) at every $t_0>0$; now apply Lemma 1.5(b). $\square$

The caveat on $\gamma$ is the same as in (TA). For nonlinear $\mathcal G$ no difference equation is needed: each solution is
analytic separately.

## 4. Claim (CC)

**Theorem 4.1 (precise version).** Let $B:\mathbb H\times\mathbb H\to\mathbb H$ be bilinear and bounded, with
$0<\lVert B\rVert:=\sup_{\lvert u\rvert,\lvert v\rvert\le1}\lvert B(u,v)\rvert$. Symmetry is not assumed. Let $\mathcal G(x):=B(x,x)$.
A *bounded weak solution* of
$$(Ax)'=-x+B(x,x)\tag{4.1}$$
is a strongly measurable $x\in L^\infty((0,\infty);\mathbb H)$ with $Ax\in H^1_{loc}$ and (4.1) a.e. Then $B(x,x)\in L^\infty$ is
strongly measurable, so (4.1) holds in $L^2_{loc}$.

- (a) If $\operatorname{ess\,sup}\lvert x\rvert<1/(8\lVert B\rVert)$, then $x$ is real-analytic on $(0,\infty)$, and
  $\lvert x^{(k)}(t)\rvert\le C_*\lVert x\rVert_\infty k!Q_*^kt^{-k}$ for all $t>0$, $k\ge1$, with absolute constants $C_*,Q_*$.
- (b) Let $x_1,x_2$ be bounded weak solutions of (4.1) with $\operatorname{ess\,sup}\lvert x_i\rvert<1/(8\lVert B\rVert)$. If
  $x_1=x_2$ a.e. on $(t',\infty)$ for some $t'>0$, then $x_1=x_2$ a.e. on $(0,\infty)$.

In particular, (b) holds under the stated smallness $1/(48\lVert B\rVert)$. If $B=0$, this is the case $L=0$ of (TL), and no
smallness is needed.

*Where (1.2) holds.* $\lVert D\mathcal G(x)\rVert=\sup_{\lvert h\rvert\le1}\lvert B(x,h)+B(h,x)\rvert\le2\lVert B\rVert\lvert x\rvert$.
So (1.2) with constant $1/4$ holds only on the ball $\lvert x\rvert\le1/(8\lVert B\rVert)$. NZ Thm 1.3 needs it globally, hence the
following modification.

**Lemma 4.2 (smooth 1-Lipschitz radial retraction).** For $0<R_1<R'$ there is $\psi\in C^\infty(\mathbb H;\mathbb H)$ such that
$\psi(z)=z$ for $\lvert z\rvert\le R_1$, $\lvert\psi(z)\rvert\le R'$ and $\lVert D\psi(z)\rVert\le1$ for all $z$, and
$\sup_z\lVert D^k\psi(z)\rVert<\infty$ for every $k$.

*Proof.* Let $R_2:=(R_1+R')/2$. Take $\kappa\in C^\infty(\mathbb R)$ with $0\le\kappa\le1$, $\kappa=1$ on $(-\infty,R_1]$ and
$\kappa=0$ on $[R_2,\infty)$. Put $\sigma(r):=\int_0^r\kappa$. Then $\sigma(r)=r$ on $[0,R_1]$, $0\le\sigma'\le1$, $\sigma\le R_2<R'$,
and $\sigma\equiv\sigma_\infty$ on $[R_2,\infty)$. Define $\psi(z):=\sigma(\lvert z\rvert)z/\lvert z\rvert$, so $\psi=\mathrm{id}$ on
$\{\lvert z\rvert\le R_1\}$.

- Smoothness: $z\mapsto\lvert z\rvert=\langle z,z\rangle^{1/2}$ is $C^\infty$ on $\{\lvert z\rvert>R_1/2\}$, and $\psi=\mathrm{id}$
  near $0$.
- Lipschitz bound: with $r=\lvert z\rvert$ and $\hat z=z/r$,
  $D\psi(z)h=\sigma'(r)\langle\hat z,h\rangle\hat z+(\sigma(r)/r)(h-\langle\hat z,h\rangle\hat z)$. This acts diagonally on
  $\operatorname{span}\{\hat z\}\oplus\hat z^\perp$, so $\lVert D\psi(z)\rVert=\max(\sigma'(r),\sigma(r)/r)\le1$.
- Bounded higher derivatives: on $\{\lvert z\rvert\ge R_2\}$, $\psi=\sigma_\infty z/\lvert z\rvert$ has $D^k\psi=O(\lvert z\rvert^{1-k})$.
  On $\{R_1/2\le\lvert z\rvert\le R_2\}$, $\psi(z)=\mu(\langle z,z\rangle)z$ with $\mu(u)=\sigma(\sqrt u)/\sqrt u$ smooth, so $D^k\psi$
  is a finite sum of products of $\mu^{(i)}(\langle z,z\rangle)$ with bounded multilinear expressions in $z$. $\square$

*Proof of Theorem 4.1.* Let $K_0:=\max_i\operatorname{ess\,sup}\lvert x_i\rvert<R':=1/(8\lVert B\rVert)$ (in (a) there is one
solution). Pick $K_0<R_1<R'$, take $\psi$ from Lemma 4.2, and set $\tilde{\mathcal G}(z):=B(\psi(z),\psi(z))$.

- $\tilde{\mathcal G}$ satisfies (1.2) globally with constant exactly $1/4$: $\tilde{\mathcal G}\in C^\infty$, $\tilde{\mathcal G}(0)=0$,
  and $D\tilde{\mathcal G}(z)h=B(D\psi(z)h,\psi(z))+B(\psi(z),D\psi(z)h)$, so $\lVert D\tilde{\mathcal G}\rVert\le2\lVert B\rVert R'=1/4$.
  All $D^k\tilde{\mathcal G}$ are bounded by the Leibniz and chain rules.
- Since $\lvert x_i\rvert\le K_0<R_1$ a.e. and $\tilde{\mathcal G}=\mathcal G$ on $\{\lvert z\rvert\le R_1\}$, the $x_i$ are bounded
  weak solutions for $\tilde{\mathcal G}$. So NZ Thm 1.3 applies **as stated**, without Remark 1.2.
- On the open ball $\mathfrak B=\{\lvert z\rvert<R_1\}$: $D^2\tilde{\mathcal G}[h,k]=B(h,k)+B(k,h)$, so
  $\lVert D^2\tilde{\mathcal G}\rVert\le2\lVert B\rVert$, and $D^l\tilde{\mathcal G}=0$ for $l\ge3$.
- Theorem 2.1 therefore applies with $\gamma=1/4$, $\rho:=K$ and $C_{\mathcal G}:=\lVert B\rVert K^2$ (so that
  $2\lVert B\rVert=2C_{\mathcal G}/\rho^2$). Then $K/\rho=1$ and $C_{\mathcal G}K/\rho^2=\lVert B\rVert K<1/8$.

So $Q_0$ in (2.9) is at most $Q_*:=Q_0(1/4,1,1/8)$, and $C\le\sqrt2(5/3)K/\sqrt{Q_*}$. Numerically $Q_*\approx3.6\cdot10^6$; this is
wasteful (only $l=2$ occurs here) but absolute. This proves (a). For (b), apply Corollary 3.1 with $\tilde{\mathcal G}$. $\square$

*Remark on the threshold.* The cut-off only has to keep $\lVert D\tilde{\mathcal G}\rVert\le1/4$, and the radial retraction is
1-Lipschitz, so nothing is lost: $1/(8\lVert B\rVert)$ suffices. With NZ Remark 1.2 ($\gamma<1$) one would get any
$\operatorname{ess\,sup}<1/(2\lVert B\rVert)$. The stated $1/(48\lVert B\rVert)$ is more than enough. A cruder cut-off such as
$\chi(\lvert z\rvert)B(z,z)$ loses a constant factor, which may be where 48 comes from (to be compared in Phase 2).

## 5. Claim (TL)

**Theorem 5.1.** Let $A$ be bounded and self-adjoint (any sign, possibly non-injective), $L\in\mathcal B(\mathbb H)$ with
$\gamma:=\lVert L\rVert<1$, and $M:=I-L$. Put $c_\gamma:=(1+\gamma)/(2(1-\gamma))$ and $Q_L:=2ec_\gamma=e(1+\gamma)/(1-\gamma)$.

- (a) Every bounded weak solution of $(Ax)'=-Mx$ ($x\in L^\infty$, $Ax\in H^1_{loc}$, equation a.e.) lies in
  $C^\infty((0,\infty);\mathbb H)$, is real-analytic, and with $K:=\operatorname{ess\,sup}\lvert x\rvert$ satisfies
  $$\lvert x^{(n)}(t)\rvert\le\frac{2c_\gamma}{\sqrt{Q_Ln}}\,K\,n!\,Q_L^n\,t^{-n}\qquad(t>0,\ n\ge1).$$
- (b) If $x_1,x_2$ are bounded weak solutions with $x_1=x_2$ a.e. on $(t',\infty)$, then $x_1=x_2$ a.e. on $(0,\infty)$.

The proof uses only NZ Lemmas 2.1, 2.3, Corollary 2.2 and Lemma A.1(i), not NZ Thm 1.3. So it holds for every $\gamma<1$ without
Remark 1.2.

*Proof.* Throughout, $\langle Mv,v\rangle\ge(1-\gamma)\lvert v\rvert^2$ and $\lvert Mv\rvert\le(1+\gamma)\lvert v\rvert$.

(i) **The solution class.** Let
$\mathcal S:=\{u\in L^2_{loc}((0,\infty);\mathbb H):\ Au\in H^1_{loc},\ (Au)'=-Mu\ \text{a.e.}\}$. This is a linear space, invariant
under the translations $u\mapsto u(\cdot+\tau)$ ($\tau>0$, restricted to $(0,\infty)$), and hence under the difference quotients
$D_\tau u:=(u(\cdot+\tau)-u)/\tau$. For $u\in\mathcal S$, NZ Lemma 2.3 shows that $\langle Au,u\rangle$ is locally absolutely
continuous with $\langle Au,u\rangle'=-2\langle Mu,u\rangle\le-2(1-\gamma)\lvert u\rvert^2$.

(ii) **$x\in L^2(0,\infty)$.** Take $u=x$. Then $\langle Ax,x\rangle$ is nonincreasing and bounded by $\lVert A\rVert K^2$, so
$2(1-\gamma)\int_s^T\lvert x\rvert^2\le2\lVert A\rVert K^2$. This is used only qualitatively.

(iii) **Regularity, by induction on $n$.** Claim: $x^{(n)}\in\mathcal S$ and $x^{(n)}\in L^2(s,\infty)$ for all $s>0$. The case $n=0$
is (ii).

For the inductive step, let $u:=x^{(n)}$ and $\tau>0$, and put $y:=D_\tau u\in\mathcal S$ and $h:=Ay/(2(1-\gamma))$. Then
$F=\langle h,y\rangle$ is locally absolutely continuous with $F'=-\langle My,y\rangle/(1-\gamma)\le-\lvert y\rvert^2$. Also
$Ay=-\tau^{-1}\int_0^\tau Mu(\cdot+\sigma)\,d\sigma$, so $\lvert Ay\rvert\le(1+\gamma)S_\tau\lvert u\rvert$, and Jensen gives
$\int_{t'}^t\lvert Ay\rvert^2\le(1+\gamma)^2\lVert u\rVert^2_{L^2(t',\infty)}$. Lemma 1.1 with $f=0$ yields
$$\int_t^\infty\lvert D_\tau u\rvert^2\le\frac{c_\gamma^2\lVert u\rVert^2_{L^2(t',\infty)}}{(t-t')^2},$$
uniformly in $\tau$. By NZ Lemma A.1(i) (or weak compactness in $L^2((t,\infty);\mathbb H)$), $u\in H^1(t,\infty)$.

Since $A$ is bounded, $(Au)'=Au'$, so $Au'=-Mu\in H^1_{loc}$ and $(Au')'=-Mu'$. Thus $u'=x^{(n+1)}\in\mathcal S$. Consequently
$x\in\bigcap_nH^n_{loc}\subset C^\infty$, and $Ax^{(n+1)}=-Mx^{(n)}$ holds everywhere.

(iv) **Quantitative bounds.** Apply Lemma 1.1 to $y=x^{(n+1)}$ and $h=Ax^{(n+1)}/(2(1-\gamma))=-Mx^{(n)}/(2(1-\gamma))$. Then
$F'=-\langle Mx^{(n+1)},x^{(n+1)}\rangle/(1-\gamma)\le-\lvert y\rvert^2$, so
$$a_{n+1}(t)\le c_\gamma(t-t')^{-1}\lVert x^{(n)}\rVert_{L^2(t',t)}.\tag{5.1}$$

- For $n=0$: $\lVert x\rVert_{L^2(t',t)}\le K(t-t')^{1/2}$, and $t'\downarrow0$ gives $a_1(t)\le c_\gamma Kt^{-1/2}$.
- For $n\ge2$, iterate (5.1) along $s_i=t/2+(i-1)t/(2(n-1))$, $i=1,\dots,n$, and use $m^m\le e^mm!$:
  $a_n(t)\le(2c_\gamma(n-1)/t)^{n-1}a_1(t/2)\le\sqrt2c_\gamma K(2ec_\gamma)^{n-1}(n-1)!\,t^{-n+1/2}$. This also holds for $n=1$.
- By Lemma 1.2, $\lvert x^{(n)}(t)\rvert^2\le2a_na_{n+1}\le4c_\gamma^2K^2(2ec_\gamma)^{2n-1}(n-1)!\,n!\,t^{-2n}$, which is the bound
  in (a).

Lemma 1.5(a) then gives real-analyticity.

(b) $x:=x_1-x_2$ is a bounded weak solution, by linearity, and vanishes a.e. on $(t',\infty)$. By (a) it is real-analytic, and
Lemma 1.5(b) with $u_2=0$ gives $x\equiv0$. $\square$

*Remarks on (TL).*

1. No transform is used: no Fourier transform of a merely bounded function, no Laplace transform, no Phragmén–Lindelöf.
2. Comparison point for Phase 2. A transform proof would have to handle the following. The Laplace transform
   $\hat x(\lambda)=\int_0^\infty e^{-\lambda t}x$ exists for $\operatorname{Re}\lambda>0$ when $x$ is bounded. $(Ax)(0+)$ exists
   because $Ax$ is Lipschitz, and $(\lambda A+M)\hat x(\lambda)=(Ax)(0+)$. If $x=0$ on $(t',\infty)$, then $\hat x$ is entire of
   exponential type $\le t'$. However, in $\operatorname{Re}\lambda<0$ the operator $\lambda A+M$ need not be invertible. On
   $i\mathbb R$ one has $\lVert(i\omega A+M)^{-1}\rVert\le(1-\gamma)^{-1}$. Any Phragmén–Lindelöf step must verify its growth
   hypothesis in the sector where it is applied.
3. Numerical sanity check (evidence only, `/tmp/sbu_check/linear_check.py`, 60-digit arithmetic). Setup: $\dim=8$, $A$ diagonal and
   indefinite (5 positive, 3 negative entries) with $\lvert a_j\rvert$ spread over $10^0$ to $10^{6}$, $L$ random non-normal with
   $\lVert L\rVert=0.6$, and $x$ a bounded (stable-subspace) solution. The empirical rate $\sup_t(t^k\lvert x^{(k)}(t)\rvert/(Kk!))^{1/k}$
   is $0.33$–$0.93$ for $k\le30$, essentially independent of the spread, and far below $Q_L\approx10.9$. The bound of (a) holds with a
   margin of about 40. This is consistent with the eigenvalue sector bound
   $\lvert\operatorname{Im}\lambda\rvert\le\frac{\gamma}{\sqrt{1-\gamma^2}}\lvert\operatorname{Re}\lambda\rvert$ for stable modes,
   which follows from $\lambda\langle Av,v\rangle=-\langle Mv,v\rangle$.

## 6. Phase 1 conclusions

- (TA) **[proved]**. Fully proved for $\gamma\le1/4$; for $1/4<\gamma<1$, modulo the qualitative $C^\infty$ claim of NZ Remark 1.2.
  $Q$ and $C$ are independent of $A$.
- (CB) **[proved]**, with the same $\gamma$ caveat.
- (CC) **[proved]**, with threshold $1/(8\lVert B\rVert)$ and no caveat; $1/(48\lVert B\rVert)$ a fortiori.
- (TL) **[proved]**. Self-contained, every $\lVert L\rVert<1$, no caveat.

Checklist for Phase 2: points any written proof must get right.

1. Derivatives of $x$ must be controlled through the dissipative inequality and Lemma 1.1, not through $A^{-1}$.
2. The circular low-order step (sup of $x'$ versus $L^2$ of $x''$) must be closed, by absorption with a priori finiteness, or by
   NZ's $L^4$ lemma.
3. "$Q$ independent of $A$": no NZ constant (all of which depend on $\lVert A\rVert$) may enter $Q$. If NZ constants enter only the
   prefactor $C$, the claim as stated is still met.
4. The Faà di Bruno sum needs weights; a plain geometric ansatz does not close.
5. Identity theorem: analyticity is needed at every point of $(0,\infty)$, plus connectedness.
6. (CC): NZ needs (1.2) globally, so a cut-off is required, and its Lipschitz constant must be checked.
7. (TL): if transforms are used, check what is done with merely bounded functions and verify the growth hypotheses of any
   Phragmén–Lindelöf argument.

---

<!-- Phase 2 below was written after Phase 1 above was saved. -->

## Phase 2 — comparison with `constructor_A.md`

Read only after Phase 1 was saved.

What I read and ran:

- I read all 390 lines of `constructor_A.md`.
- I ran `code_A/check_constants.py` from a copy in `/tmp/sbu_check/`, writing nothing to the repository. Every check passed:
  - $\zeta(3/2)=2.61238$.
  - $\Phi(1/16)/(1/16)=9.9717\le10$.
  - $\max_k(k/(k-1))^{2k-1}=8$ and $\sup_k(k/(k-1))^{2k-3}=e^2$.
  - Induction-step constant $0.46413<0.5625$.
  - Composition-sum ratio $\le0.2623$ for $j\le22$.
  - (Q1)–(Q4) hold on the grid.
- I did not read `NOTE.md`, `AUDIT.md`, or the other projects' files that the constructor cites. None of them is used in the proofs of
  Theorem A, Corollaries B, B′, C or Theorem L; they are cited only in §5–§6.

### P2.1 Claim (TA) versus constructor Theorem A (§1–§2)

| constructor item | my counterpart | check |
|---|---|---|
| Theorem NZ citation (qualitative content only: $C^\infty$, exponential decay of every derivative) | §0, (Q0) | matches the TeX; hypotheses checked correctly (global (1.2) with $1/4$, no sign of $A$) |
| (1.3) differentiated equation, valid at every $t$ | (Q0)(a) | ✓ |
| Lemma F (Faà di Bruno in Taylor-coefficient form) | Lemma 1.3 + counting | ✓ The formula $\frac1{l!}\sum_{\mathrm{Comp}(k,l)}D^l\mathcal G[c_{a_1},\dots]$ is my $\frac{m!}{l!}\sum/\prod j_i!$; the proof via uniqueness of the Taylor polynomial of $h\mapsto\mathcal G(x(t+h))$ is correct |
| Lemma E (NZ `techlem`+`techcor` on a half-line) | Lemma 1.1 | ✓ It assumes $z(T)\to0$ instead of $h,y\in L^2$; NZ supplies both. Sign-free |
| Lemma E′, (1.6) | (2.1) (index shifted by one) | ✓ |
| Lemma P | Lemma 1.2 | ✓ |
| base point $t_0>0$, $s=t-t_0$ (§2.1) | *not used*: I take NZ's $t^{-k}$ bounds near $0$ for finiteness | different but both valid. The constructor's device makes every a priori quantity (including $N$) finite from smoothness on $[t_0,\infty)$ and decay alone. The constants do not depend on $t_0$, and $t_0\downarrow0$ at the end. Slightly more economical than mine |
| Step 1: $\iota_1\le K\varepsilon s^{-1/2}$ | Step 2: $A_1\le\bar A_1$ | ✓ identical ($\varepsilon K=\bar A_1$) |
| Lemma S | Lemma 1.4 | ✓ identical bound $l^3\zeta^{l-1}j^{-2}$ |
| Lemma R | Lemma 2.2 | ✓ Same mechanism: $L^2$ on the largest part, sup norm on the others (indices $\le j/2$), weights $k^{-2}$ ($L^2$) and $k^{-3/2}$ (sup). Their $\theta=\sqrt2\zeta\varepsilon K/(\rho\sqrt Q)$ is my $\eta$, with the same normalization $b=\sqrt2\bar A_1/\sqrt Q$ |
| (Q1)–(Q4) | (2.8)–(2.9) | ✓ Checked by hand: (Q2) $\iff Q\ge512\zeta^2K^2\varepsilon^2/\rho^2$; (Q3) $\iff Q\ge12800\zeta^2K^2\varepsilon^2C_{\mathcal G}^2/\rho^4$; (Q4) follows from (Q3) since $12800\zeta^2\ge256\cdot16/9$ |
| Step $k=2$ (absorption with $N$) | Step 3 | ✓ Re-derived $r_2\le2C_{\mathcal G}\rho^{-2}b_1^{3/2}N^{1/2}u^{-3/2}$, then $(1-\gamma)^2N^2\le\alpha N+\beta$, then $N\le\varepsilon KQ/4=b_2$ via (Q4) and (Q1) (the last step needs $Q\ge8\sqrt2K\approx18.9$) |
| Step $k\ge3$ with $t''=t-s/k$ | Step 5 with $t'=kt/(k+1)$ | ✓ Same choice. Index ranges: $(H_a)$ is needed only for $a\le\max(k-1,\lfloor k/2\rfloor+1)=k-1$. Re-derived $e^2[2\eta^2+32((1+\gamma)^2+\eta^2)/Q^2]\le0.4642<9/16$, using $(k/(k-1))^{2k-1}\le8$ and $(k/(k-1))^{2k-3}\le e^2$ (the latter increases to $e^2$) |
| §2.4: pointwise bound, radius $t/(4Q)$ | Step 6, Lemma 1.5(a) | ✓ ($Q\lvert h\rvert/\sigma\le0.252$) |
| Remark (i): $Q$ independent of $A$ | Remark 1 after Thm 2.1 | ✓ Agreement: in both write-ups NZ enters only through finiteness and decay. So $Q$ and the prefactor are independent of $A$ (and of $\lVert A\rVert$), depending only on $\gamma$, $\varepsilon/\rho$ and $C_{\mathcal G}\varepsilon/\rho^2$ |

Discrepancies. None affects validity.

- **(a) Range of $\gamma$.** Constructor Theorem A assumes $\gamma\le1/4$, which is NZ Thm 1.3 literally; (TA) as posed also mentions
  "$\le\gamma<1$". For $1/4<\gamma<1$ both write-ups would need the qualitative $C^\infty$ claim of NZ Remark 1.2, which NZ assert but
  do not prove in detail. The constructor's numerics ($(1-\gamma)^2\ge9/16$, $K\le5/3$, $Q\ge40$) would also have to be redone. The
  constructor does not claim this range, so there is no error. Suggested one-line remark: "for $1/4<\gamma<1$ the same proof works,
  conditional on NZ Remark 1.2, with $Q$ adjusted."
- **(b) Hypothesis ball.** The constructor assumes (2.1) on the centred ball $\{\lVert z\rVert\le\lVert x\rVert_\infty\}$, whereas the
  claim allows any ball containing the values. The proof uses (2.1) only at the points $x(\sigma)$ (stated explicitly in the proof of
  Lemma R), so the general form follows verbatim. Cosmetic.
- **(c) Constants.** The constructor's $Q=40+12800\zeta^2K^2(\varepsilon/\rho)^2(1+C_{\mathcal G}/\rho)^2$ is far sharper than my
  $Q_0$ in (2.9). The dependence is on the same dimensionless groups.

### P2.2 Claim (CB) versus Lemma I and Corollary B (and B′)

Identical argument: the set where all derivatives agree is closed and open in the connected set $(0,\infty)$. Lemma I is applied to
the difference, which is again real-analytic because the difference of two norm-convergent power series is one. Both write-ups
require analyticity at **every** point of $(0,\infty)$, which Theorem A provides.

Corollary B′ (local version) is not among the claims, but I checked it. Every step of Theorem A at a base point $t_0$ uses $x$ only on
$[t_0,\infty)$, and for $t_0>T_*$ the trajectories stay in $\{\lVert z\rVert\le r\}$, so Theorem A holds on $(t_0,\infty)$ with
$\varepsilon$ replaced by $\sup_{t\ge t_0}\lvert x\rvert$. It is valid.

### P2.3 Claim (CC) versus Corollary C

The constructor's precise statement is more general than mine: $\mathcal G_0$ analytic near $0$ with $\ell_0=\lVert D\mathcal G_0(0)\rVert<1/4$,
covering bilinear and polynomial $\mathcal G_0$. The threshold is $r_1=\min(r_0/2,(\tfrac14-\ell_0)\rho^2/(12C_{\mathcal G}))$, which equals
$1/(48\lVert B\rVert)$ for $B(x,x)$.

The factor $48=4\cdot12$ comes from the cut-off $\tilde{\mathcal G}=Lz+\chi(\lVert z\rVert^2/r_1^2)\mathcal N(z)$ with
$\lvert\chi'\rvert\le\tfrac12$. With $c:=C_{\mathcal G}\rho^{-2}$:
$$\lVert D\tilde{\mathcal G}\rVert\le\ell_0+\tfrac{2}{r_1}\,c(2r_1)^2+2c(2r_1)=\ell_0+12c\,r_1 .$$
I re-derived the rest:

- Taylor bounds for $\mathcal N$ on the convex ball. ✓
- Smoothness across $\lVert z\rVert=r_0$, where $r_1$ is shrunk if $2r_1=r_0$. ✓
- Bounded derivatives of all orders. ✓
- $\tilde{\mathcal G}=\mathcal G_0$ on the open ball of radius $r_1$, so the $x_i$ are weak solutions for $\tilde{\mathcal G}$, and (2.1) holds on
  $\{\lVert z\rVert\le\varepsilon\}$. Corollary B then applies. ✓

Discrepancy: my Theorem 4.1 obtains $1/(8\lVert B\rVert)$, six times better, using the 1-Lipschitz radial retraction $\psi$ with
$\tilde{\mathcal G}=B(\psi,\psi)$, still within NZ Thm 1.3 as stated. The constructor's $1/(48\lVert B\rVert)$ is correct but not
optimal. Optional improvement for Corollary C: put $\tilde{\mathcal G}(z):=Lz+\mathcal N(\psi(z))$, with $\psi$ the smooth 1-Lipschitz
retraction onto a ball of radius $R'<r_0$. Then $\lVert D\tilde{\mathcal G}\rVert\le\ell_0+2C_{\mathcal G}\rho^{-2}R'$, so any
$r_1<\min(r_0,(\tfrac14-\ell_0)\rho^2/(2C_{\mathcal G}))$ works; this is $1/(8\lVert B\rVert)$ in the bilinear case. It is not needed
for validity.

### P2.4 Claim (TL) versus Theorem L

The routes differ. The constructor's proof runs as follows:

1. Localize to $w=\psi e$, supported in $[a,t']$.
2. Take the Fourier–Laplace transform $\hat w$, which is entire, and obtain $(I+i\zeta A-L)\hat w=\hat f$ with
   $\operatorname{supp}f\subset[a,2a]$.
3. Use the resolvent bound $(\lvert\cos\arg\zeta\rvert-\ell)^{-1}$ on the double sector $S_\delta$, which follows from normality of
   $I+i\zeta A$.
4. Apply Phragmén–Lindelöf to $V=e^{2ia\zeta}\hat w$ in the complementary closed sector $\Sigma$, of opening $\pi-2\phi_1<\pi$.
5. Conclude with Liouville for $\hat W_+$ and Plancherel.

I re-derived each step. In particular the two points flagged in the task are handled correctly:

- **Transforms.** Only compactly supported $L^2$ functions ($w$ and $f$) are transformed. No transform of a merely bounded or merely
  $L^2_{loc}$ function occurs.
- **Phragmén–Lindelöf growth hypothesis.** $V$ has exponential type, i.e. order $\alpha=1<\beta=\pi/(\pi-2\phi_1)$. It is bounded by
  $\lVert f\rVert_{L^1}/\delta$ on $\partial\Sigma\subset S_\delta$ and continuous up to the boundary. The scalarization through
  $\langle V,h\rangle$ is legitimate. The self-contained sketch with $e^{-\epsilon z^{\alpha'}}$, $1<\alpha'<\beta$, is correct, since
  $\operatorname{Re}z^{\alpha'}\ge\lvert z\rvert^{\alpha'}\cos(\alpha'\pi/(2\beta))>0$ on the rotated sector.
- **Other steps.** On $\operatorname{Im}\zeta\ge0$, $\lvert\hat W_-\rvert\le\lVert W_-\rVert_{L^1}$, and on $\operatorname{Im}\zeta\le0$,
  $\lvert\hat W_+\rvert\le\lVert W_+\rVert_{L^1}$. ✓ Complexification preserves $\lVert L\rVert$. ✓ The equation $(Aw)'+(I-L)w=\psi'Ae$
  holds, using that the continuous representative of $Ae$ vanishes on $[t',\infty)$. ✓

The constructor's Theorem L is **stronger** than (TL): it covers all weak $L^2_{loc}$ solutions, with no boundedness. Mine additionally
gives real-analyticity of bounded solutions, with $Q_L=e(1+\gamma)/(1-\gamma)$, for every $\gamma<1$. Note that the constructor's
Theorem A with $C_{\mathcal G}=0$ gives this only for $\gamma\le1/4$, through NZ. The conclusions agree.

### P2.5 Content outside the four claims

§5–§6 (novelty, constraints on $C^\infty$ counterexamples, ML$_\infty$, Conjecture D, quasi-analytic heuristics) rely on project files I
did not read, and I did not assess them. Two exceptions:

- §6.1(a)–(c) follow directly from NZ Thm 1.3 and Corollary B′ as stated, and I saw no error in them.
- In Remark (ii) of Theorem A, the sharpness of $k!t^{-k}$ via $A=M_s$ is correct. Remark (iii) uses the crude polarization constant
  $l^l/l!$; this is true but unused (in real Hilbert space a symmetric multilinear form attains its norm on the diagonal).

### Verdicts (level 1)

| claim | verdict | notes |
|---|---|---|
| (TA) | **VALID** | Independent reconstruction succeeded and agrees (same mechanism, same weights, same absorption step). Stated and proved for $\gamma\le1/4$; the version for $1/4<\gamma<1$ is conditional on NZ Remark 1.2 in both write-ups, and the constructor does not claim it |
| (CB) | **VALID** | identical identity-theorem argument; local version B′ also checked |
| (CC) | **VALID** | threshold $1/(48\lVert B\rVert)$ correct; optionally improvable to $1/(8\lVert B\rVert)$ by a 1-Lipschitz radial retraction |
| (TL) | **VALID** | Different, independent proofs agree. The constructor's Fourier–Laplace/Phragmén–Lindelöf proof is correct, with growth hypotheses met, and stronger (no boundedness needed) |

Fixes needed for validity: none. Optional improvements:

1. Add a remark that the case $1/4<\gamma<1$ is conditional on NZ Remark 1.2, with $Q$ adjusted.
2. Allow any ball containing the values in (2.1).
3. Sharpen $r_1$ in Corollary C as described in P2.3.
