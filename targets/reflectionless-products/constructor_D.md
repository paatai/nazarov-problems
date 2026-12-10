# Constructor D (fourth pass) — reflectionless-products (N060): half-line classification

Author line: Curated by Paata Ivanisvili. Fourth pass, 2026-12-10. Version 1 (complete). Tags: **[proved]** (complete proof written here; audit pending), **[conditional on X]**,
**[numerical]** (evidence only), **[failed]**. "Proved" allows citing (i) results of the final paper
`paper/reflectionless-products/main.tex` (version 3), verified in earlier passes (`AUDIT.md`), and (ii) two published
theorems, [Bu, Theorem 2.10] and [De, Théorème 3′], whose hypotheses are checked at each use (§0.3).
Code (mpmath and scipy, at most two cores, nice 10; §7): the scripts in `code_D/` (`check_kernel.py`, `check_kernel_tail.py`,
`atoms_halfline.py`, `two_atoms.py`, `field_check_dps30.py`, `r_star_scan.py`, `interval_atom.py`), with their `.out` files.

## Summary

Notation: $\sigma=\beta/2\in(0,\tfrac12)$, $c_\sigma=\sin(\pi\sigma)/\pi$ (the paper's $c_\beta$), $L$ the operator of Lemma
`lem:derivative`. A locally finite measure $\nu$ with restricted growth is **$\sigma$-harmonic on an open set $O$** if
$\int L\varphi\,d\nu=0$ for every $\varphi\in C_c^\infty(O)$. By Lemma `lem:derivative`(b) this holds if and only if $W_\nu$ is
Lebesgue-a.e. constant on each component of $O$.

* **Task 1, Theorem HL** [proved]. Let $\nu$ be $k$-reflectionless and satisfy (H1). Suppose $\nu((-\infty,0))=0$ and
  $m_1|_{(0,\infty)}\ll\nu$, which holds in particular when $\operatorname{supp}\nu=[0,\infty)$ and $m_1|_{[0,\infty)}\ll\nu$. Then
  $\nu=b\,t_+^{\beta/2}dt$ for some $b>0$, and $m_{d-1}\otimes\nu=b\,(x_d)_+^{(s-d+1)/2}dm_d$. This is the half-line analogue
  of Proposition M.
* **Theorem HL′, Martin representation at the level of measures** [proved]. Let $\nu\ge0$ have restricted growth, satisfy
  $\nu((-\infty,0))=0$ and be $\sigma$-harmonic on $(0,\infty)$. Then $\nu=(a\,t_+^{\sigma-1}+b\,t_+^{\sigma})\,dt$ with $a,b\ge0$; in particular
  there is no atom at $0$. Neither (H1) nor reflectionlessness is assumed.
  * Lemma P (from measures to functions): mollify (the operator $L$ commutes with translations), use the Poisson formula of an
    interval for smooth solutions [Bu], and average over radii. This gives a continuous density that satisfies the Poisson
    formula of every interval.
  * By scale invariance, the Poisson formula on the intervals $(x(1-\theta),x(1+\theta))$ becomes a convolution equation $F=F\star q$
    in $s=\log x$. Its positive solutions are mixtures of the harmonic exponentials (Choquet–Deny [De]).
  * The harmonic exponents are the roots of a strictly convex Mellin transform, which equals $1$ exactly at the exponents of
    $x^{\sigma-1}$ and $x^\sigma$.
  * Neither the boundary Harnack principle nor the Kelvin transform is needed. In Theorem HL, (H1) removes $t_+^{\sigma-1}$
    (Remark G(a)).
* **Theorem GAP: Problem `prob:gaps` has a positive answer for every $k$-reflectionless measure satisfying (H1)** [proved]. Every
  bounded gap $(a,b)$ of $\operatorname{supp}\nu$ has an atom of $\nu$ at $a$ or at $b$.
  * More precisely, a non-atom right endpoint $b$ of a gap is admissible, with $W_\nu(b-)=W_\nu(b)\ge c$, where $c$ is the $\nu$-a.e. value of
    $W_\nu$. A non-atom left endpoint $a$ satisfies $W_\nu(a+)=W_\nu(a)\le c$. The strict decrease of $W_\nu$ across the gap
    (Lemma `lem:gap`) forbids two non-atom endpoints.
  * Proof: average the field over a one-sided window $[b,b+\varepsilon)$. The window's self-interaction cancels by antisymmetry; this needs
    (H1). The rest of the window's own side pulls the window at least as hard as it pulls the edge point $b$.
  * No absolute continuity, finiteness of gaps or structure is assumed. Only the inequality, not the equality $W_\nu(b-)=c$ that the
    paper asked for after Lemma `lem:gap`, is needed.
* **Corollary GAP2, diffuse measures** [proved]. A non-atomic $k$-reflectionless $\nu\ne0$ with (H1) has support $\mathbb R$ or a closed
  half-line. If moreover $m_1|_{\operatorname{supp}\nu}\ll\nu$, then $\nu$ is $c\,m_1$, $c\,(t-p)_+^{\beta/2}dt$ or $c\,(p-t)_+^{\beta/2}dt$. Equivalently, the
  corresponding reflectionless product measures are, up to rigid motions, Lebesgue measure and the half-space measure
  $(x_d)_+^{(s-d+1)/2}dm_d$.
* **Lemma D, Dirichlet problem on a bounded interval under (H1)** [proved]. If $\nu$ is $\sigma$-harmonic on an interval containing $O=(c,d)$,
  and each endpoint of $O$ is either a point of $\sigma$-harmonicity or a gap endpoint, then $\nu|_{\bar O}$ is the Poisson integral of
  $\nu|_{\mathbb R\setminus\bar O}$. Gap endpoints carry no atom, the density vanishes like $\operatorname{dist}^\sigma$ there, and $W_\nu$ is continuous there with
  the interior value. The Martin kernels with a pole at a finite endpoint are excluded by (H1) through **Theorem F**, which
  replaces the boundary Harnack principle.
* **Task 2, Theorem G** [proved]. Let $\nu$ be $k$-reflectionless with (H1), let $\operatorname{supp}\nu$ be $[0,\infty)$ minus finitely many
  bounded open gaps, and let $m_1|_{\operatorname{supp}\nu}\ll\nu$. Then:
  * two consecutive components of $\operatorname{supp}\nu$ are never both nondegenerate;
  * every bounded gap has an isolated atom at one of its endpoints, and the last gap has one at its left endpoint;
  * the restriction of $\nu$ to a bounded nondegenerate component is the Poisson integral of the rest of $\nu$;
  * on the unbounded component $[c_n,\infty)$, $\nu$ is the Poisson integral of the rest plus $b(x-c_n)^{\beta/2}dx$ with $b>0$;
  * $\nu([0,R])=\frac{b}{1+\beta/2}R^{1+\beta/2}+O(R^{\beta/2})$, so Conjecture `conj:growth` and its stronger form hold in this class.

  **Corollary G1** (one gap): there is no such $\nu$ with support $[0,a]\cup[b,\infty)$, $0<a<b$. Those with support $\{0\}\cup[b,\infty)$
  are exactly the positive multiples of the image of $\nu^{(2-\beta)/(2\beta)}$ of Theorem J under $t\mapsto b(1+t)$.
* **Theorem AH, atoms followed by a half-line** [proved] (§5.3).
  * For supports $\{p_0,\dots,p_{n-1}\}\cup[q,\infty)$, the class of Theorem G reduces to a homogeneous linear system with positive unknowns. Its
    coefficients are values of one explicit function $\psi$, the field of an atom screened by a half-line.
  * *Two gaps:* $\{p_0\}\cup\{p_1\}\cup[q,\infty)$ is a support iff $(q-p_0)/(q-p_1)>r_*(\beta)$, where $r_*$ is the zero of an explicit increasing function
    ($r_*\approx2.227,\,2.404,\,2.727$ for $\beta=0.3,0.5,0.8$ [numerical]). The measure is then unique up to a positive factor.
  * *Every $n$:* adding an atom close to the edge preserves solvability, so **the class of Theorem G contains measures with exactly $n$
    bounded gaps for every $n\ge1$**.
* **Theorem IA, an interval, an atom and a half-line** [proved] (§5.3). For every small $d>0$ there is $p$ near the two-atom threshold
  $p_*=1-1/r_*$ such that $[0,d]\cup\{p\}\cup[1,\infty)$ is a support in the class of Theorem G.
  * Proof idea: the interval's self-coupling through the half-line has norm $O(d^{1+\beta})$, so the coupled Poisson system is solved by a Neumann series.
    The two reflectionless conditions then differ by $O(d)$ from those of the limit (an atom at $p$, the half-line, and field $c$ at $0$), whose
    determinant changes sign at $p_*$. The intermediate value theorem finishes.
  * So both two-gap shapes allowed by Theorem G occur. Numerically the solutions form one curve $p(d)$ for $d$ up to $0.9$ [numerical].
* **Main remaining gap** (§6). The smallest missing lemma is that a $k$-reflectionless measure with (H1) is $\sigma$-harmonic on the
  interior of its support (Lemma AC). Equivalently, by Lemma P, it has a continuous density there. Lemma AC would remove the
  absolute-continuity hypothesis from Theorem HL, Theorem G and Corollary GAP2, and would answer Problem `prob:full` under (H1)
  (via Proposition M). It holds for every known example with an interval in its support. It would fail exactly for (unknown)
  examples with a singular part inside the interior of the support, e.g. dense atoms.

  Also open:
  * the equality $W_\nu(b-)=c$ at non-atom gap endpoints. We prove $\ge$. Equality holds in Lemma D's setting, for Theorem J, and for every
    self-similar example, including Theorems I and L (Proposition 6.1);
  * Problem `prob:gaps` without (H1);
  * finite-gap configurations with a nondegenerate bounded component beyond Theorem IA (larger $d$ is supported numerically; more atoms
    not attempted), and the exact shape region for $n\ge3$ atoms;
  * Conjecture `conj:growth` in general.

---

## 0. Conventions and cited results

### 0.1 Notation

* $L^1_\sigma=\{u\in L^1_{\rm loc}(\mathbb R):\int|u(t)|(1+|t|)^{-1-\beta}dt<\infty\}$. This is Bucur's $L^1_s(\mathbb R^n)$ with $n=1$, $s=\sigma$.
* For $u\in L^1_\sigma$ of class $C^2$ near $x$, put $Lu(x)=\beta\int_0^\infty h^{-1-\beta}[2u(x)-u(x+h)-u(x-h)]\,dh$. For $\varphi\in C_c^\infty$ this is the
  paper's $L\varphi$. In Bucur's normalization $(-\Delta)^\sigma u(x)=C(1,\sigma)\,\mathrm{P.V.}\!\int(u(x)-u(y))|x-y|^{-1-\beta}dy$, and $L=\frac{\beta}{C(1,\sigma)}(-\Delta)^\sigma$
  (paper, after Lemma `lem:derivative`). For such $u$ the principal value is the second-difference
  integral: $(-\Delta)^\sigma u(x)=\frac{C(1,\sigma)}2\int_{\mathbb R}[2u(x)-u(x+y)-u(x-y)]|y|^{-1-\beta}dy=\frac{C(1,\sigma)}{\beta}Lu(x)$ ([Bu, Lemma 1.3]; directly: symmetrize the truncated integral $\int_{|y-x|>\varepsilon}$). So "$(-\Delta)^\sigma u(x)=0$
  pointwise" means $Lu(x)=0$.
* **Poisson kernel of a bounded interval** $I=(x_0-r,x_0+r)=(c,d)$, for $x\in I$ and $y\in\mathbb R\setminus\bar I$:
  $$P_I(x,y)=c_\sigma\Big(\frac{r^2-(x-x_0)^2}{(y-x_0)^2-r^2}\Big)^{\sigma}\frac1{|x-y|}=c_\sigma\Big(\frac{(x-c)(d-x)}{(y-c)(y-d)}\Big)^{\sigma}\frac1{|x-y|}.$$
  This is [Bu, (1.14)] for $n=1$, translated; there $c(n,s)=\Gamma(n/2)\sin(\pi s)/\pi^{n/2+1}$, so $c(1,\sigma)=c_\sigma$. The formula is
  classical (M. Riesz; [BGR], as cited in Remark `rem:J`(c)).
* **Poisson kernel of the half-line** $(0,\infty)$: $P(x,y)=c_\sigma\,(x/|y|)^{\sigma}(x+|y|)^{-1}$ for $x>0>y$.
  * Endpoint form: for $I=(\varepsilon,R)$ and fixed $x>0>y$, $P_I(x,y)\to P(x,y)$ as $\varepsilon\downarrow0$, $R\uparrow\infty$.
  * $P(x,-1)=c_\sigma x^\sigma/(1+x)$ is the density of Lemma `lem:screening` and Theorem J (Remark `rem:J`(c)).
  * $P(x,-\lambda)=\lambda^{-1}P(x/\lambda,-1)$.
* For a measure $g\ge0$ on $\mathbb R\setminus\bar I$, put $P_I[g](x)=\int P_I(x,y)\,dg(y)\in[0,\infty]$; similarly $P[g](x)=\int P(x,y)\,dg(y)$ for $g$ on
  $(-\infty,0)$.
* Gaps are components of $\mathbb R\setminus\operatorname{supp}\nu$. A component of $\operatorname{supp}\nu$ is degenerate if it is a single point.

### 0.2 Results of the paper used (version 3, line numbers)

* **Lemma `lem:pointwise`** (l. 493). Under (H1), $\nu$-a.e. point is admissible, and $\nu$ is $k$-reflectionless iff $W_\nu$ is
  constant $\nu$-a.e.
* **Lemma `lem:derivative`** (l. 823).
  * (a) $|L\varphi(\tau)|\le C_\varphi(1+|\tau|)^{-1-\beta}$.
  * (b) For $\nu$ locally finite with restricted growth: $W_\nu\in L^1_{\rm loc}(m_1)$ and $\int W_\nu\varphi'\,dt=-\int L\varphi\,d\nu$ for
    $\varphi\in C_c^\infty(\mathbb R)$.
* **Lemma `lem:powerfield`(c)** (l. 856). $W$ is constant on $(0,\infty)$ for $t_+^{\sigma-1}dt$ and for $t_+^{\sigma}dt$. With
  Lemma `lem:derivative`(b), both measures are $\sigma$-harmonic on $(0,\infty)$ (Remark `rem:classical`).
* **Lemma `lem:screening`** (l. 919) and the computation in the proof of Theorem J (l. 950–962) with $C=0$. For
  $\nu^0=\delta_{-1}+c_\sigma t_+^\sigma(1+t)^{-1}dt$ one has $W_{\nu^0}(-1)-W_{\nu^0}(t)=-m_0$ for every $t>0$. So $W_{\nu^0}$ is constant on
  $(0,\infty)$, and $\nu^0$ is $\sigma$-harmonic on $(0,\infty)$.
* **Theorem F** (l. 192; proof l. 704). A finite $k$-reflectionless $\nu\ne0$ is $c\,\delta_p$.
* **Theorem K** (l. 248). Half-line support and $\int_{[1,\infty)}\tau^{-\beta}d\nu<\infty$ imply a single atom.
* **Remark G(a)** (l. 760). (H1) fails near $0$ for $t_+^{\sigma-1}dt$. Since (H1) is monotone in $\nu$, it fails for every $\nu\ge a\,t_+^{\sigma-1}dt$
  on $(0,1)$ with $a>0$.
* **Lemma `lem:gap`** (l. 1527) and the discussion after it (l. 1537). On a gap, $W_\nu$ is $C^1$ with $W_\nu'<0$. At an atom endpoint
  the one-sided limit is $\pm\infty$.
* **Theorems I, J** (l. 218, 234) as examples.

Audit status (`AUDIT.md`):
* Theorem F: VALID (first pass).
* Theorems I, J, K and Proposition M: VERIFIED (B1, B2, B3, B7, second pass). Lemmas `lem:powerfield`, `lem:screening` and
  `lem:derivative` are parts of those proofs.
* Lemma `lem:gap`: differentiation under the integral sign (l. 1533–1535).

### 0.3 External results (exact statements and hypotheses)

* **[Bu]** C. Bucur, *Some observations on the Green function for the ball in the fractional Laplace framework*, Commun.
  Pure Appl. Anal. 15 (2016), no. 2, 657–699, doi:10.3934/cpaa.2016.15.657; arXiv:1502.06468.
  * **Theorem 2.10.** Let $r>0$ and $g\in L^1_s(\mathbb R^n)\cap C(\mathbb R^n)$. Put $u_g(x)=\int_{\mathbb R^n\setminus B_r}P_r(y,x)g(y)\,dy$ for $x\in B_r$, and $u_g=g$ on
    $\mathbb R^n\setminus B_r$. Then $u_g$ is the unique pointwise continuous solution of $(-\Delta)^su=0$ in $B_r$, $u=g$ in $\mathbb R^n\setminus B_r$.
  * Standing assumptions: $n\ge1$, $s\in(0,1)$. We use $n=1$, $s=\sigma$, and translate $B_r$ to $(x_0-r,x_0+r)$; $(-\Delta)^\sigma$ commutes with
    translations.
  * We use: $u_g\in C(\mathbb R)$, and $(-\Delta)^\sigma u_g(x)=0$ for every $x\in B_r$. Uniqueness is reproved below (Lemma 1(c)) in the
    form needed.
* **[De]** J. Deny, *Sur l'équation de convolution $\mu=\mu\star\sigma$*, Séminaire Brelot–Choquet–Deny (Théorie du potentiel) 4
  (1959/60), exposé no. 5, 11 pp. (numdam SBCD_1959-1960__4__A5_0). Results announced in G. Choquet, J. Deny, C. R. Acad.
  Sci. Paris 250 (1960), 799–801.
  * Setting (§1–§5): $G$ is a locally compact abelian group with countable base, and $\sigma\ge0$ is a Radon measure on $G$. The
    *$\sigma$-harmonic measures* are the Radon measures $\mu\ge0$ such that $\mu\star\sigma$ is defined and $\mu=\mu\star\sigma$. An *exponential* is a
    continuous homomorphism $f:G\to(0,\infty)$. It is *harmonic* iff $\int f(-t)\,d\sigma(t)=1$.
  * **Théorème 3′.** If the support of $\sigma$ generates $G$ (as a closed subgroup), the $\sigma$-harmonic measures are exactly the
    measures whose density with respect to Haar measure is $h(x)=\int f(x)\,d\nu(f)$, with $\nu\ge0$ a measure on the locally compact
    space of exponentials, carried by the harmonic exponentials. The representation is unique.
  * For $G=\mathbb R$ (§6) the exponentials are $x\mapsto e^{\lambda x}$, $\lambda\in\mathbb R$, and "lorsque $n=1$, il y a au plus deux exponentielles
    harmoniques".
* **Not used, and a warning for later passes.** Chen–D'Ambrosio–Li, DCDS 36 (2016) 1721–1736 (arXiv:1409.4106), Theorem 1.
  It is a Liouville theorem: a nonnegative distributional solution in $\mathcal L_\alpha$ of $(-\Delta)^{\alpha/2}u=0$ in $\mathbb R^n_+$, vanishing
  outside, is $C x_n^{\alpha/2}$.
  * As literally stated it is contradicted by $u=(x_n)_+^{\alpha/2-1}$. This function is in $\mathcal L_\alpha$, positive in $\mathbb R^n_+$,
    vanishes outside, and is distributionally $\alpha/2$-harmonic there (Remark `rem:classical`; one-dimensional reduction).
  * Its proof applies a maximum principle needing lower semicontinuity on closed balls, so a regularity hypothesis at the
    boundary is implicit. Theorem HL′ shows exactly which extra solution appears without it.

---

## 1. From measures to functions

**Lemma 1** [proved]. Let $O$ be an open interval.
* (a) If $u\in L^1_\sigma\cap C^2(O)$, then $Lu(x)$ converges absolutely for every $x\in O$, and $Lu$ is continuous on $O$.
* (b) If moreover $\varphi\in C_c^\infty(O)$, then $\int u\,L\varphi\,dt=\int\varphi\,Lu\,dt$.
* (c) (maximum principle) Let $I$ be a bounded open interval and $w\in C(\mathbb R)\cap C^2(I)\cap L^1_\sigma$, with $w=0$ on $\mathbb R\setminus I$ and $Lw=0$
  on $I$. Then $w\equiv0$.

*Proof.* (a) Let $K\subset O$ be compact and $h_0>0$ with $K_{h_0}:=K+[-h_0,h_0]\subset O$. Let $x\in K$.
* For $h\le h_0$: $|2u(x)-u(x+h)-u(x-h)|\le h^2\sup_{K_{h_0}}|u''|$.
* For $h>h_0$: the term $2u(x)h^{-1-\beta}$ is integrable. Also $\int_{h_0}^\infty h^{-1-\beta}|u(x\pm h)|\,dh\le\int_{|w-x|\ge h_0}|w-x|^{-1-\beta}|u(w)|\,dw$. Since
  $|w-x|\ge h_0$ and $x$ ranges over a bounded set, $|w-x|\ge c_{K,h_0}(1+|w|)$, so this is at most $C_{K,h_0}\|u\|_{L^1_\sigma}$.

So the integral converges absolutely, uniformly on $K$. Continuity:
* on $h\le h_0$, the integrand is continuous in $x$ and dominated by $h^{1-\beta}\sup|u''|$;
* on $h>h_0$, write the integral as $2u(x)h_0^{-\beta}/\beta-\int_{|w-x|>h_0}|w-x|^{-1-\beta}u(w)\,dw$. The last integrand converges for a.e. $w$
  as $x_n\to x$ and is dominated by $C(1+|w|)^{-1-\beta}|u(w)|$.

(b) Let $K=\operatorname{supp}\varphi$ and $h_0$ as above. For fixed $h>0$ the three integrals $\int u(\tau)\varphi(\tau)\,d\tau$ and $\int u(\tau)\varphi(\tau\pm h)\,d\tau$
are finite, and translating gives
$$\int u(\tau)[2\varphi(\tau)-\varphi(\tau+h)-\varphi(\tau-h)]\,d\tau=\int\varphi(x)[2u(x)-u(x-h)-u(x+h)]\,dx .\qquad(1.1)$$
Integrate (1.1) against $\beta h^{-1-\beta}dh$. The two sides are absolutely integrable on $\mathbb R\times(0,\infty)$:
* For $h\le h_0$: on the left the bracket vanishes unless $\tau\in K_{h_0}$ and is at most $h^2\|\varphi''\|_\infty$. On the right $x\in K$ and the
  bracket is at most $h^2\sup_{K_{h_0}}|u''|$.
* For $h>h_0$: on the left, $\iint_{h>h_0}h^{-1-\beta}|u(\tau)||\varphi(\tau\pm h)|\,d\tau\,dh\le\|\varphi\|_1\sup_{y\in K}\int_{|w-y|>h_0}|w-y|^{-1-\beta}|u(w)|\,dw<\infty$, by the bound
  in (a). The right side is bounded in the same way.

Fubini on each side gives $\int uL\varphi=\int\varphi Lu$.

(c) $w$ is continuous with compact support $\bar I$. If $\max w>0$, the maximum is attained at some $x^*\in I$. Then
$2w(x^*)-w(x^*+h)-w(x^*-h)\ge0$ for all $h$, and it equals $2w(x^*)>0$ for $h>|I|$, so $Lw(x^*)>0$, a contradiction. Hence $w\le0$; apply
this to $-w$. $\square$

**Lemma 2 (mollification)** [proved]. Let $\nu$ be locally finite with restricted growth, $0<\varepsilon\le1$, $\rho_\varepsilon\in C_c^\infty((-\varepsilon,\varepsilon))$
nonnegative with $\int\rho_\varepsilon=1$, and $\nu_\varepsilon(t)=\int\rho_\varepsilon(t-\tau)\,d\nu(\tau)$.
* (a) $\nu_\varepsilon\in C^\infty(\mathbb R)\cap L^1_\sigma$ and $\int\nu_\varepsilon(t)(1+|t|)^{-1-\beta}dt\le2^{1+\beta}\int(1+|\tau|)^{-1-\beta}d\nu(\tau)$.
* (b) If $f\in C(\mathbb R)$ and $|f(t)|\le C(1+|t|)^{-1-\beta}$, then $\int f\nu_\varepsilon\,dt\to\int f\,d\nu$ as $\varepsilon\to0$.
* (c) If $\nu$ is $\sigma$-harmonic on an open interval $O$, then $\int\nu_\varepsilon L\varphi\,dt=0$ for $\varphi\in C_c^\infty(O_\varepsilon)$, where
  $O_\varepsilon=\{x:(x-\varepsilon,x+\varepsilon)\subset O\}$. Hence $L\nu_\varepsilon\equiv0$ pointwise on $O_\varepsilon$.

*Proof.* (a) Smoothness: differentiate under the integral; $\nu$ is locally finite. For $|t-\tau|<\varepsilon\le1$ we have
$1+|t|\ge(1+|\tau|)/2$; integrate.

(b) By Fubini, $\int f\nu_\varepsilon\,dt=\int f_\varepsilon\,d\nu$ with $f_\varepsilon(\tau)=\int f(\tau+w)\rho_\varepsilon(w)\,dw$. Then $f_\varepsilon\to f$ pointwise and
$|f_\varepsilon(\tau)|\le2^{1+\beta}C(1+|\tau|)^{-1-\beta}$; apply dominated convergence.

(c) $|L\varphi(t)|\le C_\varphi(1+|t|)^{-1-\beta}$ (Lemma `lem:derivative`(a)), so Fubini gives $\int\nu_\varepsilon L\varphi\,dt=\int(\int L\varphi(\tau+w)\rho_\varepsilon(w)\,dw)\,d\nu(\tau)$.
Then $\int L\varphi(\tau+w)\rho_\varepsilon(w)\,dw=L\varphi_\varepsilon(\tau)$ with $\varphi_\varepsilon(x)=\int\varphi(x+w)\rho_\varepsilon(w)\,dw$. This is Fubini in the definition of $L$: the
integrand is at most $\min(h^2\|\varphi''\|_\infty,4\|\varphi\|_\infty)h^{-1-\beta}\rho_\varepsilon(w)$.

Now $\varphi_\varepsilon\in C_c^\infty(O)$, because $\operatorname{supp}\varphi_\varepsilon\subset\operatorname{supp}\varphi+(-\varepsilon,\varepsilon)$. So $\int\nu_\varepsilon L\varphi=\int L\varphi_\varepsilon\,d\nu=0$. By Lemma 1(b) with $u=\nu_\varepsilon$,
$\int\varphi\,L\nu_\varepsilon=0$ for all $\varphi\in C_c^\infty(O_\varepsilon)$. Since $L\nu_\varepsilon$ is continuous on $O_\varepsilon$ (Lemma 1(a)), it vanishes identically. $\square$

**Lemma P (Poisson representation; the passage from measures to functions)** [proved]. Let $\nu$ be locally finite with
restricted growth and $\sigma$-harmonic on an open interval $O$. Then there is a continuous $\rho:O\to[0,\infty)$ with $\nu|_O=\rho\,dt$, and
$\nu_\varepsilon\to\rho$ locally uniformly on $O$. For every bounded open interval $I$ with $\bar I\subset O$ and every $x\in I$,
$$\rho(x)=\int_{\mathbb R\setminus\bar I}P_I(x,y)\,d\nu(y).\qquad(\mathrm P)$$

*Proof.* **Step 1 (smooth case).** Let $I=(x_0-r,x_0+r)$ with $\bar I\subset O_\varepsilon$, and set $g=\nu_\varepsilon\in C(\mathbb R)\cap L^1_\sigma$ (Lemma 2(a)).
* By [Bu, Thm 2.10], $u_g$ ($=P_I[g]$ on $I$, $=g$ off $I$) is continuous on $\mathbb R$, and $Lu_g=0$ pointwise on $I$.
* $u_g\in C^\infty(I)$. For $x$ in a compact $K\subset I$ and $j\le2$, $|\partial_x^jP_I(x,y)|\le C_K((y-x_0)^2-r^2)^{-\sigma}(1+|y|)^{-1}$. This bound is
  integrable against $|g|$: near $\partial I$ the singularity is integrable and $g$ is bounded; at infinity, $g\in L^1_\sigma$. So we may
  differentiate under the integral.
* $u_g\in L^1_\sigma$: it is continuous, and equals $g$ off $I$.

Put $w=\nu_\varepsilon-u_g$. Then $w\in C(\mathbb R)\cap C^2(I)\cap L^1_\sigma$, $w=0$ off $I$, and $Lw=L\nu_\varepsilon-Lu_g=0$ on $I$ by Lemma 2(c). Lemma 1(c) gives
$w\equiv0$, i.e.
$$\nu_\varepsilon(x)=\int_{\mathbb R\setminus\bar I}P_I(x,y)\,\nu_\varepsilon(y)\,dy\qquad(x\in I).\qquad(\mathrm P_\varepsilon)$$

**Step 2 (continuity of the density).** Let $[A,B]\subset O$, and choose $\delta>0$ with $[A-3\delta,B+3\delta]\subset O$. Let $0<\varepsilon<\min(\delta,1)$. For $x\in[A,B]$
and $r\in[\delta,2\delta]$ we have $[x-r,x+r]\subset O_\varepsilon$, and $(\mathrm P_\varepsilon)$ at the centre of $(x-r,x+r)$ reads
$$\nu_\varepsilon(x)=\int_{|y-x|>r}a_r(y-x)\,\nu_\varepsilon(y)\,dy,\qquad a_r(z)=c_\sigma\Big(\frac{r^2}{z^2-r^2}\Big)^\sigma\frac1{|z|}.$$
Average over $r\in[\delta,2\delta]$ (Tonelli): $\nu_\varepsilon(x)=\int m(y-x)\nu_\varepsilon(y)\,dy$, where
$$m(z)=\frac1\delta\int_\delta^{2\delta}a_r(z)\mathbf 1_{\{|z|>r\}}\,dr=\frac{c_\sigma}{\delta}\int_{\delta/|z|}^{\min(1,2\delta/|z|)}w^{2\sigma}(1-w^2)^{-\sigma}\,dw\quad(|z|>\delta),\qquad m(z)=0\ (|z|\le\delta)$$
(substitute $r=|z|w$). The integrand is integrable on $[0,1)$ and the limits depend continuously on $|z|$, so $m$ is continuous on $\mathbb R$
(it tends to $0$ as $|z|\downarrow\delta$). For $|z|\ge4\delta$ we have $w\le\frac12$, so $0\le m(z)\le C_\delta|z|^{-1-2\sigma}$. Hence $0\le m(z)\le C_\delta(1+|z|)^{-1-\beta}$.

By Fubini, $\int m(y-x)\nu_\varepsilon(y)\,dy=\int m_\varepsilon(\tau-x)\,d\nu(\tau)$ with $m_\varepsilon(z)=\int m(z+w)\rho_\varepsilon(w)\,dw$. Here $m_\varepsilon\to m$ uniformly ($m$ is uniformly
continuous), and $m_\varepsilon(z)\le C'_\delta(1+|z|)^{-1-\beta}$ for all $\varepsilon\le1$. Put $\rho(x)=\int m(\tau-x)\,d\nu(\tau)$ for $x\in[A,B]$.
* $\rho$ is finite and continuous: $m(\tau-x)\le C''(1+|\tau|)^{-1-\beta}$ uniformly for $x\in[A,B]$; use dominated convergence.
* For every $T$:
  $$\sup_{[A,B]}|\nu_\varepsilon-\rho|\le\|m_\varepsilon-m\|_\infty\,\nu([-T,T])+2C''\int_{|\tau|>T}(1+|\tau|)^{-1-\beta}d\nu,$$
  so $\nu_\varepsilon\to\rho$ uniformly on $[A,B]$.

Since $\nu_\varepsilon\,dt\to\nu$ vaguely, $\int f\,d\nu=\int f\rho\,dt$ for $f\in C_c((A,B))$, i.e. $\nu|_{(A,B)}=\rho\,dt$. Continuous densities that agree a.e. on overlaps
agree everywhere, so exhausting $O$ gives $\nu|_O=\rho\,dt$ with $\rho$ continuous and $\nu_\varepsilon\to\rho$ locally uniformly.

**Step 3 (limit in $(\mathrm P_\varepsilon)$).** Fix $I$ with $\bar I\subset O$ and $x\in I$. Choose $\eta>0$ with $S:=\bar I+[-2\eta,2\eta]\subset O$, and
$\chi\in C(\mathbb R)$ with $0\le\chi\le1$, $\chi=1$ on $\bar I+[-\eta,\eta]$, $\chi=0$ off $\bar I+(-2\eta,2\eta)$. For $\varepsilon$ small, $\bar I\subset O_\varepsilon$. Split the right side of
$(\mathrm P_\varepsilon)$ with $\chi$ and $1-\chi$.
* *Near part.* $\nu_\varepsilon\to\rho$ uniformly on the compact set $S\setminus I\subset O$, and $P_I(x,\cdot)\in L^1(S\setminus I)$ (the singularities at $\partial I$ are of order
  $\operatorname{dist}^{-\sigma}$). So $\int_{\mathbb R\setminus\bar I}P_I(x,y)\chi(y)\nu_\varepsilon(y)\,dy\to\int_{\mathbb R\setminus\bar I}P_I(x,y)\chi(y)\rho(y)\,dy$.
* *Far part.* $Q(y)=P_I(x,y)(1-\chi(y))$, extended by $0$ on $\bar I+[-\eta,\eta]$, is continuous on $\mathbb R$ with $|Q(y)|\le C(1+|y|)^{-1-2\sigma}$. So
  $\int Q\nu_\varepsilon\,dy\to\int Q\,d\nu$ by Lemma 2(b).

The left side tends to $\rho(x)$. Since $\nu=\rho\,dt$ on $S\subset O$, the sum of the limits is $\int_{\mathbb R\setminus\bar I}P_I(x,y)\,d\nu(y)$. $\square$

*Remarks.* (i) Applied to $\nu=t_+^\gamma dt$, $\gamma\in\{\sigma-1,\sigma\}$, on $O=(0,\infty)$, $(\mathrm P)$ gives the identities checked in (N3) of §7 [numerical
agreement to $10^{-5}$–$10^{-13}$]. (ii) Lemma P is the only place where [Bu] is used for general data; in §4 it is also used for
compactly supported continuous data and for mollified separated data.

---

## 2. The half-line with empty exterior: Theorem HL′

**Theorem HL′** [proved]. Let $\nu$ be a locally finite measure with restricted growth, $\nu((-\infty,0))=0$, and $\sigma$-harmonic on
$(0,\infty)$. Then $\nu(\{0\})=0$, and there are $a,b\ge0$ with
$$\nu=(a\,t_+^{\sigma-1}+b\,t_+^{\sigma})\,dt .$$
Conversely, every such measure is locally finite, has restricted growth, vanishes on $(-\infty,0)$ and is $\sigma$-harmonic on
$(0,\infty)$ (§0.2).

*Proof.* **Step 0.** By Lemma P with $O=(0,\infty)$, $\nu|_{(0,\infty)}=\rho\,dt$ with $\rho\ge0$ continuous. Fix $\theta\in(0,1)$, e.g. $\theta=\frac12$.

**Step 1 (no atom at 0).** Let $x>0$ and $I=(x-\theta x,x+\theta x)$, so $\bar I\subset(0,\infty)$. On $\mathbb R\setminus\bar I$, $\nu$ is carried by
$\{0\}\cup(0,(1-\theta)x)\cup((1+\theta)x,\infty)$, and $(\mathrm P)$ gives
$$\rho(x)=\nu(\{0\})\,a_{\theta x}(-x)+\int_{(0,\infty)\setminus\bar I}a_{\theta x}(y-x)\rho(y)\,dy,\qquad a_{\theta x}(-x)=c_\sigma\Big(\frac{\theta^2}{1-\theta^2}\Big)^\sigma\frac1x .$$
If $\nu(\{0\})>0$, then $\rho(x)\ge C/x$ for all $x>0$ and $\nu((0,1])=\infty$, contradicting local finiteness. So $\nu(\{0\})=0$.

**Step 2 (scale-invariant mean-value identity).** Now $a_{\theta x}(y-x)=x^{-1}p(y/x)$ with
$$p(u)=c_\sigma\Big(\frac{\theta^2}{(u-1)^2-\theta^2}\Big)^\sigma\frac1{|u-1|}\mathbf 1_{\{|u-1|>\theta\}}\qquad(u>0),$$
so
$$\rho(x)=\int_0^\infty x^{-1}p(y/x)\rho(y)\,dy\qquad(x>0).\qquad(2.1)$$

**Step 3 (a convolution equation).** Put $F(s)=e^s\rho(e^s)$ ($s\in\mathbb R$), continuous and $\ge0$, and $q(v)=p(e^v)$. Substituting $y=e^{s+v}$ in (2.1) gives
$$F(s)=\int_{\mathbb R}q(v)\,F(s+v)\,dv\qquad(s\in\mathbb R).\qquad(2.2)$$
Properties of $q\ge0$:
* $q$ vanishes on $[v_-,v_+]$, $v_\pm=\log(1\pm\theta)$, and is continuous elsewhere;
* $q(v)\le C|v-v_\pm|^{-\sigma}$ near $v_\pm$, so $q\in L^1_{\rm loc}$;
* $q(v)\to p(0)=c_\sigma(\theta^2/(1-\theta^2))^\sigma>0$ as $v\to-\infty$, and $q(v)e^{(1+2\sigma)v}\to c_\sigma\theta^{2\sigma}$ as $v\to+\infty$.

Let $\varrho=F(s)\,ds$ (a positive Radon measure on $G=\mathbb R$) and $\tau=q(-t)\,dt$. For $f\in C_c^+(\mathbb R)$, Tonelli and (2.2) give
$\iint f(s+t)\,d\varrho(s)\,d\tau(t)=\int f(w)\big[\int q(v)F(w+v)\,dv\big]dw=\int fF\,dw<\infty$. So $\varrho\star\tau$ is defined and $\varrho\star\tau=\varrho$: $\varrho$ is
$\tau$-harmonic in the sense of [De]. The support of $\tau$ is $\mathbb R\setminus(-v_+,-v_-)$, which contains an interval and so generates $\mathbb R$.
$\mathbb R$ has a countable base. By [De, Théorème 3′],
$$F(s)=\int e^{\lambda s}\,d\tilde\nu(\lambda)\quad\text{for a.e. }s,$$
with $\tilde\nu\ge0$ carried by $E=\{\lambda\in\mathbb R:\int e^{-\lambda t}\,d\tau(t)=1\}=\{\lambda:\Phi(\lambda)=1\}$, where
$$\Phi(\lambda)=\int_{\mathbb R}e^{\lambda v}q(v)\,dv=\int_0^\infty u^{\lambda-1}p(u)\,du\in(0,\infty].$$

**Step 4 ($E=\{\sigma,1+\sigma\}$).** By the asymptotics of $q$, $\Phi(\lambda)<\infty$ iff $0<\lambda<1+2\sigma$. On this interval $\Phi$ is $C^2$ with
$\Phi''(\lambda)=\int v^2e^{\lambda v}q(v)\,dv>0$. So $\Phi$ is strictly convex, and $\Phi=1$ has at most two roots.

Apply Steps 0–2 to $\mu_\gamma=t_+^\gamma dt$ with $\gamma\in\{\sigma-1,\sigma\}$:
* $\mu_\gamma$ is locally finite ($\gamma>-1$), has restricted growth ($\gamma<\beta$), vanishes on $(-\infty,0)$, and is $\sigma$-harmonic on $(0,\infty)$ (§0.2,
  Lemma `lem:powerfield`(c) with Lemma `lem:derivative`(b)). Its density is $x^\gamma$.
* (2.1) gives $x^\gamma=\int_0^\infty x^{-1}p(y/x)y^\gamma\,dy=x^\gamma\Phi(\gamma+1)$.

So $\Phi(\sigma)=\Phi(1+\sigma)=1$, and $E=\{\sigma,1+\sigma\}$ ($\Phi<1$ strictly in between; numerically confirmed in (N1)). Hence
$F(s)=a\,e^{\sigma s}+b\,e^{(1+\sigma)s}$ a.e., with $a=\tilde\nu(\{\sigma\})$, $b=\tilde\nu(\{1+\sigma\})\ge0$. This holds everywhere by continuity, i.e.
$\rho(x)=a\,x^{\sigma-1}+b\,x^\sigma$. With Step 1, $\nu=(a\,t_+^{\sigma-1}+b\,t_+^\sigma)\,dt$. $\square$

*Remarks.*
* (a) This is the Martin representation of nonnegative $\sigma$-harmonic functions on a half-line, with Martin kernels $x^{\sigma-1}$ (pole at
  $0$) and $x^{\sigma}$ (pole at $\infty$). It is proved at the level of measures: atoms and singular parts are excluded, not assumed
  away.
* (b) The only inputs are Lemma P (hence [Bu]), Deny's theorem, and the two classical $\sigma$-harmonic powers. The boundary Harnack
  principle and the Kelvin transform are not needed: scale invariance of the half-line converts the mean-value property into a
  translation-invariant convolution equation.
* (c) The same argument applies to every $\theta\in(0,1)$; (N1) confirms $\Phi(\sigma)=\Phi(1+\sigma)=1$ for $\theta\in\{0.25,0.5,0.9\}$.

---

## 3. Task 1: Theorem HL

**Theorem HL** [proved]. Let $\nu$ be $k$-reflectionless and satisfy (H1). Suppose $\nu((-\infty,0))=0$ and $m_1|_{(0,\infty)}\ll\nu$. Then
$\nu=b\,t_+^{\beta/2}dt$ for some $b>0$. In particular this holds if $\operatorname{supp}\nu=[0,\infty)$ and $m_1|_{[0,\infty)}\ll\nu$, and then
$m_{d-1}\otimes\nu=b\,(x_d)_+^{(s-d+1)/2}dm_d$.

*Proof.*
1. $\nu\ne0$, since $m_1|_{(0,\infty)}\ll\nu$. By Lemma `lem:pointwise` (which uses (H1)), $W_\nu=c$ outside a $\nu$-null set $N$. Since $m_1|_{(0,\infty)}\ll\nu$, $N\cap(0,\infty)$
   is Lebesgue-null, so $W_\nu=c$ Lebesgue-a.e. on $(0,\infty)$.
2. By Lemma `lem:derivative`(b), for $\varphi\in C_c^\infty((0,\infty))$: $\int L\varphi\,d\nu=-\int W_\nu\varphi'\,dt=-c\int\varphi'\,dt=0$. So $\nu$ is $\sigma$-harmonic on $(0,\infty)$.
3. $\nu$ is locally finite with restricted growth (part of the definition of $k$-reflectionless) and vanishes on $(-\infty,0)$.
   Theorem HL′ gives $\nu=(a\,t_+^{\sigma-1}+b\,t_+^\sigma)\,dt$ with $a,b\ge0$.
4. If $a>0$, then (H1) fails on $I=(-1,1)$: $\iint_{I\times I}|k|\,d\nu\,d\nu\ge a^2\iint_{(0,1)^2}|t-\tau|^{-\beta}t^{\sigma-1}\tau^{\sigma-1}dt\,d\tau=\infty$ (Remark G(a)).
   So $a=0$, and $b>0$ since $\nu\ne0$.
5. Conversely $b\,t_+^{\beta/2}dt$ is $k$-reflectionless with (H1) (Theorem I(ii)). The $\mathbb R^d$ statement follows from
   $m_{d-1}\otimes t_+^{\beta/2}dt=(x_d)_+^{(s-d+1)/2}dm_d$ and Theorem A. $\square$

*Remarks.*
* (a) The two hypotheses are used once each. (H1) is used in step 1, through Lemma `lem:pointwise`, and in step 4. $m_1\ll\nu$ is used
  in step 1. Without (H1), step 1 is unavailable, since reflectionlessness then gives no pointwise information. Without
  $m_1\ll\nu$, $W_\nu=c$ holds only $\nu$-a.e., and the measures $\nu_{\lambda,\kappa}$ of Theorem L show that singular half-line examples exist.
* (b) The same proof gives: if $\nu$ has restricted growth and (H1), $\nu((-\infty,0))=0$, and $W_\nu$ is Lebesgue-a.e. constant on $(0,\infty)$,
  then $\nu=b\,t_+^{\beta/2}dt$. This is the exact half-line analogue of Proposition M ("$W_\nu$ constant Lebesgue-a.e. iff $\nu=c\,m_1$").
* (c) Credits:
  * The $\sigma$-harmonicity of $x_+^\sigma$ and $x_+^{\sigma-1}$ is classical (Remark `rem:classical`).
  * The interval Poisson kernel is due to M. Riesz, with the probabilistic form in [BGR].
  * The half-line Martin kernels are classical in potential theory for stable processes.
  * The convolution-equation route is Choquet–Deny's.

  New here, as far as we can tell: the reading as a classification of reflectionless measures, the passage from measures to
  functions (Lemma P), and the use of Theorem F as the boundary uniqueness tool (§4).

---

## 4. Exterior data

**Lemma 3 (Poisson extensions are $\sigma$-harmonic)** [proved].

* (a) *Half-line.* For $y<0$, $\omega_y:=\delta_y+P(\cdot,y)\mathbf 1_{(0,\infty)}dt$ is locally finite, has restricted growth and is $\sigma$-harmonic on $(0,\infty)$.
  Let $g\ge0$ be carried by $(-\infty,-\eta]$ for some $\eta>0$, with $M_g:=\int|y|^{-1-\sigma}dg(y)<\infty$. Then:
  * $P[g]$ is finite and continuous on $(0,\infty)$, and $P[g](x)\le2c_\sigma M_g\,x^\sigma$ for all $x>0$;
  * if $g$ is finite, also $P[g](x)\le c_\sigma\eta^{-\sigma}g(\mathbb R)\,x^{\sigma-1}$;
  * $g+P[g]\mathbf 1_{(0,\infty)}dt$ is locally finite, has restricted growth and is $\sigma$-harmonic on $(0,\infty)$.
* (b) *Bounded interval, separated data.* Let $O=(c,d)$ be bounded, $\eta>0$, and $g\ge0$ carried by $\mathbb R\setminus(c-\eta,d+\eta)$ with
  $\int(1+|y|)^{-1-\beta}dg<\infty$. Then $P_O[g]$ is finite and continuous on $O$, $P_O[g](x)\le C\,((x-c)(d-x))^\sigma$, and $g+P_O[g]\mathbf 1_O\,dt$ is
  $\sigma$-harmonic on $O$.
* (c) *Bounded interval, continuous data.* Let $O=(c,d)$ be bounded and $G\in C_c(\mathbb R)$, $G\ge0$. Put $u_G=P_O[G]$ on $O$ and $u_G=G$ off $O$. Then
  $u_G$ is continuous on $\mathbb R$ and $C^\infty$ on $O$, and $u_G\,dt$ is $\sigma$-harmonic on $O$.

*Proof.* (a) $\omega_{-1}=\nu^0$ is $\sigma$-harmonic on $(0,\infty)$ (§0.2). It is locally finite with restricted growth, since its density is
$O(t^{\sigma-1})$ at $\infty$. Let $\lambda>0$ and $D_\lambda(t)=\lambda t$.
* Since $P(t,-\lambda)=\lambda^{-1}P(t/\lambda,-1)$, $(D_\lambda)_*\nu^0=\delta_{-\lambda}+P(\cdot,-\lambda)\mathbf 1_{(0,\infty)}dt=\omega_{-\lambda}$.
* Substituting $h=w/\lambda$ in the definition of $L$ gives $L(\varphi\circ D_\lambda)=\lambda^\beta(L\varphi)\circ D_\lambda$. So for $\varphi\in C_c^\infty((0,\infty))$,
  $\int L\varphi\,d\omega_{-\lambda}=\int(L\varphi)(\lambda\tau)\,d\nu^0(\tau)=\lambda^{-\beta}\int L(\varphi\circ D_\lambda)\,d\nu^0=0$, because $\varphi\circ D_\lambda\in C_c^\infty((0,\infty))$.

Bounds:
* From $P(x,y)\le c_\sigma x^\sigma|y|^{-1-\sigma}$ (if $|y|\ge x$) and $P(x,y)\le c_\sigma x^{\sigma-1}|y|^{-\sigma}\le c_\sigma x^\sigma|y|^{-1-\sigma}$ (if $|y|<x$), we get
  $P[g](x)\le2c_\sigma M_gx^\sigma$.
* From $P(x,y)\le c_\sigma x^{\sigma-1}\eta^{-\sigma}$ for $|y|\ge\eta$ we get the second bound.
* Continuity follows by dominated convergence.

Hence $g+P[g]dt$ is locally finite with restricted growth ($\sigma<\beta$). For $\varphi\in C_c^\infty((0,\infty))$,
$$\int L\varphi\,dg+\int_0^\infty L\varphi\,P[g]\,dx=\int\Big[L\varphi(y)+\int_0^\infty L\varphi(x)P(x,y)\,dx\Big]dg(y)=\int\Big(\int L\varphi\,d\omega_y\Big)dg(y)=0 .$$
Fubini is justified by $\int\!\int_0^\infty|L\varphi(x)|P(x,y)\,dx\,dg(y)\le C_\varphi c_\sigma\int_0^\infty(1+x)^{-1-\beta}x^\sigma dx\cdot M_g<\infty$, where $-1-\beta+\sigma=-1-\sigma$.

(c) By [Bu, Thm 2.10] ($G\in C(\mathbb R)\cap L^1_\sigma$), $u_G\in C(\mathbb R)$ and $Lu_G=0$ pointwise on $O$.
* For $x$ in a compact $K\subset O$ and $j\le2$, $|\partial_x^jP_O(x,y)|\le C_K((y-c)(y-d))^{-\sigma}(1+|y|)^{-1}$. This is integrable against the bounded,
  compactly supported $G$, so $u_G\in C^\infty(O)$.
* $u_G$ is continuous with compact support, so $u_G\in L^1_\sigma$.

Lemma 1(b) gives $\int u_GL\varphi=\int\varphi Lu_G=0$ for $\varphi\in C_c^\infty(O)$.

(b) *Bounds.* There is $C_1=C_1(c,d,\eta)$ such that, for $y\notin(c-\eta,d+\eta)$ and $x\in O$, $(y-c)(y-d)\ge C_1^{-1}(1+|y|)^2$ and $|x-y|\ge C_1^{-1}(1+|y|)$.
So $P_O(x,y)\le c_\sigma C_1^{1+2\sigma}((x-c)(d-x))^\sigma(1+|y|)^{-1-2\sigma}$. This gives the bound, finiteness and (by dominated convergence)
continuity.

*Harmonicity.* Let $k>4/\eta$ and $g_k=\rho_{1/k}*g$ (a density). By Lemma 2(a), $g_k\in C^\infty\cap L^1_\sigma$, and $g_k=0$ on $[c-\frac34\eta,d+\frac34\eta]$.
* As in (c): $u_k:=u_{g_k}$ is continuous on $\mathbb R$ and $C^\infty$ on $O$, with $Lu_k=0$ on $O$ [Bu]. Also $u_k\in L^1_\sigma$: $u_k=g_k$ off $O$, and $u_k$ is
  bounded on $O$ by the bound above with $\eta/2$. Lemma 1(b) gives $\int u_kL\varphi=0$ for $\varphi\in C_c^\infty(O)$.
* By Fubini (same bound), $\int u_kL\varphi=\int g_k\Lambda\,dy$, where $\Lambda(y)=L\varphi(y)+\int_OL\varphi(x)P_O(x,y)\,dx$ for $y\notin[c-\frac\eta2,d+\frac\eta2]$. $\Lambda$ is
  continuous there, with $|\Lambda(y)|\le C(1+|y|)^{-1-\beta}$ (Lemma `lem:derivative`(a) and the bound).
* Let $\chi\in C(\mathbb R)$ with $0\le\chi\le1$, $\chi=0$ on $[c-\frac\eta2,d+\frac\eta2]$ and $\chi=1$ off $(c-\frac34\eta,d+\frac34\eta)$. Then $\chi\Lambda\in C(\mathbb R)$ has the same
  decay, and $\int g_k\Lambda=\int g_k\chi\Lambda\to\int\chi\Lambda\,dg=\int\Lambda\,dg$ by Lemma 2(b) applied to $g$.

So $\int\Lambda\,dg=0$, which by Fubini is $\int L\varphi\,dg+\int_OL\varphi\,P_O[g]\,dx=0$. $\square$

**Lemma HS (half-line with separated exterior data)** [proved]. Let $\nu$ be locally finite with restricted growth and $\sigma$-harmonic
on $(0,\infty)$, with $\nu((-\eta,0))=0$ for some $\eta>0$. Put $g=\nu|_{(-\infty,-\eta]}$. Then $\int|y|^{-1-\sigma}dg(y)<\infty$, $\nu(\{0\})=0$, and there are
$a,b\ge0$ with
$$\nu|_{(0,\infty)}=\big(P[g]+a\,t^{\sigma-1}+b\,t^{\sigma}\big)\,dt .$$
If $\nu$ satisfies (H1), then $a=0$.

*Proof.*
1. *Minimality (Fatou).* By Lemma P, $\nu|_{(0,\infty)}=\rho\,dt$ with $\rho$ continuous. For $0<\varepsilon<x<R$ and $I=(\varepsilon,R)$, $(\mathrm P)$ gives
   $\rho(x)\ge\nu(\{0\})P_I(x,0)+\int P_I(x,y)\,dg(y)$, where:
   * $P_I(x,0)=c_\sigma\big(\frac{(x-\varepsilon)(R-x)}{\varepsilon R}\big)^\sigma x^{-1}\to\infty$ as $\varepsilon\downarrow0$, so $\nu(\{0\})=0$;
   * for $y\le-\eta$, $P_I(x,y)=c_\sigma\big(\frac{(x-\varepsilon)(R-x)}{(\varepsilon-y)(R-y)}\big)^\sigma(x-y)^{-1}\to P(x,y)$ as $\varepsilon\downarrow0$, $R\uparrow\infty$.

   Fatou's lemma gives $\rho(x)\ge P[g](x)$ for every $x>0$. At $x=1$: $\int|y|^{-\sigma}(1+|y|)^{-1}dg\le\rho(1)/c_\sigma$. Since $|y|\ge\eta$ on $\operatorname{supp}g$,
   $\int|y|^{-1-\sigma}dg<\infty$.
2. *Subtraction.* By Lemma 3(a), $g+P[g]\mathbf 1_{(0,\infty)}dt$ is $\sigma$-harmonic on $(0,\infty)$. On $(-\infty,0]$, $\nu=g$ (gap, no atom at $0$). So
   $\nu':=\nu-g-P[g]\mathbf 1_{(0,\infty)}dt=(\rho-P[g])\mathbf 1_{(0,\infty)}dt\ge0$.
   * $\nu'$ is locally finite with restricted growth (it is at most $\nu$), vanishes on $(-\infty,0)$, and is $\sigma$-harmonic on $(0,\infty)$ by linearity.
   * Theorem HL′ gives $\rho-P[g]=a\,t^{\sigma-1}+b\,t^\sigma$ a.e., and everywhere since both sides are continuous.
3. If (H1) holds, $a=0$, because $\nu\ge a\,t^{\sigma-1}dt$ on $(0,1)$ (Remark G(a)). $\square$

**Lemma 4 (continuity of the field)** [proved]. Let $\nu$ be locally finite with restricted growth, and suppose $\nu|_J=\rho_J\,dt$ with $\rho_J$
bounded on an open interval $J$. Then every point of $J$ is admissible and $W_\nu$ is continuous on $J$.

*Proof.* Let $t_0\in J$ and $J'=(t_0-2r,t_0+2r)\subset J$ with $r\le\frac12$. For $|t-t_0|<r$,
$$W_\nu(t)=\int_{J'}k(t-\tau)\rho_J(\tau)\,d\tau+\int_{\mathbb R\setminus J'}\big[k(t-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}\big]d\nu(\tau)-\int_{J'}k(-\tau)\mathbf 1_{\{|\tau|>1\}}\rho_J(\tau)\,d\tau .$$
* Admissibility: $\int_{|\tau-t|<1}|k(t-\tau)|\,d\nu\le\|\rho_J\|_\infty\int_{J'}|t-\tau|^{-\beta}d\tau+r^{-\beta}\nu([t-1,t+1])$.
* The first term is continuous, because $k\in L^1_{\rm loc}$ and translation is continuous in $L^1$.
* In the second term $|t-\tau|\ge r$. The integrand is continuous in $t$ and dominated by $r^{-\beta}+1$ on bounded sets, and by $C|\tau|^{-1-\beta}$ for large $|\tau|$
  (as in §`subsec:field` of the paper); apply dominated convergence.
* The third term is constant. $\square$

**Lemma D (Dirichlet problem on a bounded interval under (H1))** [proved]. Let $\nu$ be locally finite with restricted growth and
satisfy (H1). Let $O=(c,d)$ be a bounded interval and $U\supseteq O$ an open interval on which $\nu$ is $\sigma$-harmonic. Suppose each endpoint
$e\in\{c,d\}$ is either (i) a point of $U$, or (ii) a *gap endpoint*: for some $\eta>0$, $\nu((c-\eta,c))=0$ if $e=c$, resp. $\nu((d,d+\eta))=0$ if $e=d$.
Then:
* (a) $\nu$ has no atom at $c$ or $d$, and $\nu|_{\bar O}=h\,\mathbf 1_O\,dt$ with $h=P_O[\nu|_{\mathbb R\setminus\bar O}]$, finite and continuous on $O$;
* (b) at a gap endpoint $e$, $h(x)=O(|x-e|^\sigma)$ as $x\to e$ in $O$;
* (c) at a gap endpoint $e$, $W_\nu$ is continuous on a two-sided neighbourhood of $e$. Its value $W_\nu(e)$, and its limit from the gap side,
  equal the a.e. value of $W_\nu$ on $U$.

*Proof.* **Step 1.** By Lemma P on $U$, $\nu|_U=\rho\,dt$ with $\rho$ continuous, and $(\mathrm P)$ holds for intervals compactly inside $U$.

**Step 2 (minimality).** Let $x\in O$ and $I_\varepsilon=(c+\varepsilon,d-\varepsilon)$ with $\varepsilon$ small, so $\bar I_\varepsilon\subset O\subseteq U$. In $(\mathrm P)$ for $I_\varepsilon$, keep the atoms
at gap endpoints and the data off $\bar O$, and drop the rest (it is $\ge0$):
$$\rho(x)\ge\sum_{e\ \text{gap endpoint}}\nu(\{e\})P_{I_\varepsilon}(x,e)+\int_{\mathbb R\setminus\bar O}P_{I_\varepsilon}(x,y)\,d\nu(y).$$
* $P_{I_\varepsilon}(x,e)=c_\sigma\big(\frac{(x-c-\varepsilon)(d-\varepsilon-x)}{\varepsilon(d-c-\varepsilon)}\big)^\sigma|x-e|^{-1}\to\infty$, so gap endpoints carry no atom. Endpoints in $U$ carry none
  either, since $\nu$ is absolutely continuous there.
* $P_{I_\varepsilon}(x,y)\to P_O(x,y)$ for $y\notin\bar O$.

Fatou's lemma gives $\rho\ge h$ on $O$; in particular $h$ is finite.

**Step 3 (the Poisson extension is $\sigma$-harmonic on $O$).** Choose $\kappa>0$ with $4\kappa<d-c$ and $[e-2\kappa,e+2\kappa]\subset U$ for each endpoint $e\in U$. For such
$e$ take $\chi_e\in C_c((e-2\kappa,e+2\kappa))$ with $0\le\chi_e\le1$ and $\chi_e=1$ on $[e-\kappa,e+\kappa]$; for gap endpoints put $\chi_e=0$. Set
$G_e=\chi_e\rho\in C_c(\mathbb R)$ and $g_{\rm far}=(1-\chi_c-\chi_d)\,\nu|_{\mathbb R\setminus\bar O}\ge0$.
* Since $\nu=\rho\,dt$ on $U$, $\nu|_{\mathbb R\setminus\bar O}=g_{\rm far}+\sum_eG_e\mathbf 1_{\mathbb R\setminus\bar O}dt$.
* $g_{\rm far}$ is carried by $\mathbb R\setminus(c-\eta',d+\eta')$ with $\eta'=\min(\kappa,\eta)$, and $\int(1+|y|)^{-1-\beta}dg_{\rm far}<\infty$.
* Lemma 3(b) applies to $g_{\rm far}$ and Lemma 3(c) to each $G_e$. Adding (as measures, $G_e\mathbf 1_{\mathbb R\setminus O}dt=G_e\mathbf 1_{\mathbb R\setminus\bar O}dt$) shows that
  $\nu|_{\mathbb R\setminus\bar O}+h\mathbf 1_O\,dt$ is $\sigma$-harmonic on $O$.

**Step 4 (no Martin part: Theorem F).** By Step 2, $\nu|_{\bar O}=\rho\mathbf 1_O\,dt$. So $\nu_0:=\nu-(\nu|_{\mathbb R\setminus\bar O}+h\mathbf 1_Odt)=(\rho-h)\mathbf 1_O\,dt\ge0$.
* $\nu_0$ is $\sigma$-harmonic on $O$ (Steps 1 and 3), finite ($\nu_0(\mathbb R)\le\nu(\bar O)$), absolutely continuous, carried by $O$, and $\nu_0\le\nu$, so it satisfies
  (H1).
* By Lemma `lem:derivative`(b), $W_{\nu_0}$ is Lebesgue-a.e. constant on $O$, hence $\nu_0$-a.e. constant.
* By Lemma `lem:pointwise`, $\nu_0$ is $k$-reflectionless. By Theorem F, $\nu_0$ is $0$ or a single atom; it is absolutely continuous, so $\nu_0=0$.

This proves (a).

(b) Let $e=c$ be a gap endpoint ($e=d$ is symmetric) and $x\in(c,\frac{c+d}2)$. The data of $h$ live on $(-\infty,c-\eta]\cup(d,\infty)$.
* For $y\le c-\eta$: $P_O(x,y)\le C(x-c)^\sigma(1+|y|)^{-1-2\sigma}$.
* For $y>d$: $|x-y|\ge\frac{d-c}2$ and $y-c\ge d-c$, so $P_O(x,y)\le C(x-c)^\sigma\big[(y-d)^{-\sigma}\mathbf 1_{(d,d+\kappa')}(y)+(1+|y|)^{-1-2\sigma}\big]$ for any fixed
  $\kappa'>0$, with $C$ depending on $\kappa'$.
* $\int_{(d,d+\kappa')}(y-d)^{-\sigma}d\nu<\infty$. If $d$ is a gap endpoint, take $\kappa'<\eta$; the integral is $0$. If $d\in U$, take $\kappa'=\kappa$; $\nu=\rho\,dt$ with $\rho$
  bounded near $d$.

Hence $h(x)\le C'(x-c)^\sigma$.

(c) Let $e=c$ be a gap endpoint. On $(c-\eta,c+\kappa)$, $\nu$ has a bounded density: $0$ on $(c-\eta,c]$ by (a), and $h$ on $(c,c+\kappa)$, bounded by (b) and
continuity. By Lemma 4, $W_\nu$ is continuous on $(c-\eta,c+\kappa)$. Since $W_\nu$ is a.e. constant on $U\supseteq(c,c+\kappa)$ (Lemma `lem:derivative`(b)), the
claim follows. $\square$

*Remarks on Lemma D.*
* (i) **(H1) excludes the Martin kernels at finite endpoints.** Without (H1), Step 4 fails, and indeed
  $M_c(x)=(x-c)^{\sigma-1}(d-x)^\sigma\mathbf 1_O$ is $\sigma$-harmonic on $O$ with zero exterior data (Martin kernel with pole at $c$; the blow-up of the
  ball identity of Remark `rem:classical`). It violates (H1) at $c$, as in Remark G(a).
* (ii) Theorem F therefore plays the role of the boundary Harnack principle and of the uniqueness of the Martin representation on a
  bounded interval. The Kelvin transform suggested in the planning note is not needed.

---

## 5. Task 2: gaps

### 5.1 Problem `prob:gaps` under (H1): a general answer

**Theorem GAP** [proved]. Let $\nu\ne0$ be $k$-reflectionless with (H1), and let $c$ be the $\nu$-a.e. value of $W_\nu$ (Lemma `lem:pointwise`).
Let $(a,b)$ be a component of $\mathbb R\setminus\operatorname{supp}\nu$ ($-\infty\le a<b\le\infty$).
* (i) If $b<\infty$ and $\nu(\{b\})=0$, then $b$ is admissible and $W_\nu(b-)=W_\nu(b)\ge c$.
* (ii) If $a>-\infty$ and $\nu(\{a\})=0$, then $a$ is admissible and $W_\nu(a+)=W_\nu(a)\le c$.
* (iii) If $(a,b)$ is bounded, then $\nu(\{a\})>0$ or $\nu(\{b\})>0$. **So Problem `prob:gaps` has a positive answer for every $k$-reflectionless
  measure satisfying (H1).**

*Proof.* (i) **Setup.** Fix $s\in(a,b)$; it is admissible by Lemma `lem:gap`. Since $(a,b)$ is a component of the open set $\mathbb R\setminus\operatorname{supp}\nu$, the
endpoint $b$ lies in $\operatorname{supp}\nu$. The left side of $b$ is in the gap and $\nu(\{b\})=0$, so for every $\varepsilon>0$, $m_\varepsilon:=\nu([b,b+\varepsilon))=\nu((b,b+\varepsilon))>0$.

**Decomposition.** Let $t\in[b,b+\varepsilon)$ be admissible. Lemma `lem:field`(b) gives $W_\nu(t)=W_\nu(s)+\int[k(t-\tau)-k(s-\tau)]\,d\nu(\tau)$. Split the
integral over $(-\infty,a]$, $[b,b+\varepsilon)$ and $[b+\varepsilon,\infty)$. On $[b,b+\varepsilon)$, $-k(s-\tau)=(\tau-s)^{-\beta}$. On $[b+\varepsilon,\infty)$, $\tau>t>s$, so
$k(t-\tau)-k(s-\tau)=(\tau-s)^{-\beta}-(\tau-t)^{-\beta}$. Hence
$$W_\nu(t)=W_\nu(s)+A(t)+\int_{[b,b+\varepsilon)}k(t-\tau)\,d\nu(\tau)+\int_{[b,b+\varepsilon)}(\tau-s)^{-\beta}d\nu(\tau)+D_\varepsilon(t),\qquad(5.1)$$
$$A(t)=\int_{(-\infty,a]}[k(t-\tau)-k(s-\tau)]\,d\nu(\tau),\qquad D_\varepsilon(t)=\int_{[b+\varepsilon,\infty)}\big[(\tau-s)^{-\beta}-(\tau-t)^{-\beta}\big]\,d\nu(\tau).$$
All terms converge absolutely for admissible $t$. For $\tau\le a$, $|t-\tau|\ge t-a$ and $|s-\tau|\ge s-a$, and $|k(t-\tau)-k(s-\tau)|\le C(1+|\tau|)^{-1-\beta}$. So $A$ is
finite and continuous on $(a,\infty)$ (dominated convergence).

**Estimates.**
* $\int_{[b,b+\varepsilon)}(\tau-s)^{-\beta}d\nu\le(b-s)^{-\beta}m_\varepsilon$.
* For $t\ge b$ and $\tau>t$, $(\tau-t)^{-\beta}\ge(\tau-b)^{-\beta}$. Hence $D_\varepsilon(t)\le D_\varepsilon(b):=\int_{[b+\varepsilon,\infty)}[(\tau-s)^{-\beta}-(\tau-b)^{-\beta}]\,d\nu(\tau)$. This is finite (the
  integrand is bounded near $b+\varepsilon$ and is $O(\tau^{-1-\beta})$ at $\infty$) and $\le0$.

**Averaging.** Average (5.1) with respect to $\nu|_{[b,b+\varepsilon)}/m_\varepsilon$.
* $\nu$-a.e. $t$ is admissible with $W_\nu(t)=c$ (Lemma `lem:pointwise`).
* Every term is $\nu|_{[b,b+\varepsilon)}$-integrable: $A$ is bounded there; the third term by (H1); hence $D_\varepsilon=W_\nu-W_\nu(s)-A-(\dots)$, since
  $W_\nu\in L^1_{\rm loc}(\nu)$.
* The average of the third term is $m_\varepsilon^{-1}\iint_{[b,b+\varepsilon)^2}k(t-\tau)\,d\nu(\tau)\,d\nu(t)=0$. The double integral converges absolutely by (H1), and it changes
  sign under $(t,\tau)\mapsto(\tau,t)$ because $k$ is odd.

Therefore
$$c\le W_\nu(s)+\frac1{m_\varepsilon}\int_{[b,b+\varepsilon)}A\,d\nu+(b-s)^{-\beta}m_\varepsilon+D_\varepsilon(b).$$

**Limit $\varepsilon\downarrow0$.**
* The average of $A$ tends to $A(b)$ (continuity).
* $m_\varepsilon\to\nu(\{b\})=0$.
* $D_\varepsilon(b)$ decreases to $D_0:=\int_{(b,\infty)}[(\tau-s)^{-\beta}-(\tau-b)^{-\beta}]\,d\nu(\tau)\in[-\infty,0]$ (monotone convergence; nonpositive integrand, increasing
  domains).

Hence $c\le W_\nu(s)+A(b)+D_0$. In particular $D_0>-\infty$. Since $(\tau-s)^{-\beta}\le(b-s)^{-\beta}$ on $(b,b+1)$, this gives $\int_{(b,b+1)}(\tau-b)^{-\beta}d\nu<\infty$. Within distance
$1$ to the left of $b$, $\nu$ lives at distance $\ge b-a$. So $b$ is admissible, and Lemma `lem:field`(b) (with $\nu(\{b\})=0$) gives $W_\nu(b)=W_\nu(s)+A(b)+D_0$.

**The one-sided limit.** For $t\in(s,b)$, the same computation gives $W_\nu(t)=W_\nu(s)+A(t)+\int_{(b,\infty)}[(\tau-s)^{-\beta}-(\tau-t)^{-\beta}]\,d\nu(\tau)$. As $t\uparrow b$,
$A(t)\to A(b)$, and $(\tau-t)^{-\beta}$ increases to $(\tau-b)^{-\beta}$, so the last integral decreases to $D_0$ (monotone convergence). So $W_\nu(b-)=W_\nu(b)\ge c$.

(ii) Let $\check\nu(E)=\nu(-E)$. It has restricted growth and satisfies (H1), and $W_{\check\nu}(t)=-W_\nu(-t)$ because $k$ is odd. So $W_{\check\nu}=-c$ $\check\nu$-a.e., and
$\check\nu$ is $k$-reflectionless (Lemma `lem:pointwise`). The component $(-b,-a)$ of $\mathbb R\setminus\operatorname{supp}\check\nu$ has right endpoint $-a$, with $\check\nu(\{-a\})=0$. By (i),
$-W_\nu(a+)=W_{\check\nu}((-a)-)=W_{\check\nu}(-a)\ge-c$.

(iii) If $\nu(\{a\})=\nu(\{b\})=0$, then (i), (ii) and Lemma `lem:gap` (strict decrease on $(a,b)$) give $c\le W_\nu(b-)<W_\nu(a+)\le c$, which is
absurd. $\square$

*Remarks on Theorem GAP.*
* (a) **The mechanism.** On a one-sided window $[b,b+\varepsilon)$ next to the gap, the self-interaction averages to zero by antisymmetry
  (this needs (H1)). The rest of the window's own half-line pulls the window towards $+\infty$. That pull is at least the pull it
  exerts on the edge point $b$, by monotonicity of $(\tau-t)^{-\beta}$ in $t$. So the field at the edge is at least its average over the window,
  which is $c$. The mirror argument bounds the field at the other edge from above, and strict monotonicity of the field across the
  gap does the rest.
* (b) **Relation to the paper.** The paper (after Lemma `lem:gap`) reduced Problem `prob:gaps` to the equality $W_\nu\to c$ at a non-atom
  endpoint. Only the one-sided inequality is needed, and it holds in general.
  * Equality holds when $\nu$ is $\sigma$-harmonic on a one-sided neighbourhood of the endpoint (Lemma D(c)), and in all examples: Theorems
    I, J, and the endpoint $0$ for Theorem L (§6, Proposition 6.1).
  * Equality in general is open; it is not needed here.
* (c) **Consistency.**
  * Theorem J: the gap $(-1,0)$ has an atom at $-1$; $W\to+\infty$ there; and $W(0)=c$.
  * Theorems C, D, L and the lattice: both endpoints of every bounded gap are atoms.
  * The numerical configurations of §`subsec:mixed` have an atom at one endpoint of every gap.
* (d) Without (H1) the argument fails at its first step: Lemma `lem:pointwise` is unavailable, and the window self-interaction need not
  converge.

**Corollary GAP2 (diffuse reflectionless measures)** [proved]. Let $\nu\ne0$ be $k$-reflectionless, non-atomic, with (H1). Then $\operatorname{supp}\nu$ is $\mathbb R$
or a closed half-line. If moreover $m_1|_{\operatorname{supp}\nu}\ll\nu$, then $\nu$ is one of
$$c\,m_1,\qquad c\,(t-p)_+^{\beta/2}dt,\qquad c\,(p-t)_+^{\beta/2}dt\qquad(c>0,\ p\in\mathbb R).$$
Equivalently, by Theorem A: a reflectionless product measure $m_{d-1}\otimes\nu$ with $\nu$ non-atomic, satisfying (H1) and $m_1|_{\operatorname{supp}\nu}\ll\nu$, is
$c\,m_d$ or the image under a rigid motion of $c\,(x_d)_+^{(s-d+1)/2}dm_d$.

*Proof.* By Theorem GAP(iii), $\mathbb R\setminus\operatorname{supp}\nu$ has no bounded component, so $\operatorname{supp}\nu=[\alpha,\alpha']$ with $-\infty\le\alpha\le\alpha'\le\infty$. If both ends are
finite, $\nu$ is finite, and Theorem F gives an atom, a contradiction. So $\operatorname{supp}\nu$ is $\mathbb R$, $[\alpha,\infty)$ or $(-\infty,\alpha']$.
* $\mathbb R$: Proposition M.
* $[\alpha,\infty)$: Theorem HL after translation.
* $(-\infty,\alpha']$: Theorem HL applied to $\check\nu$, which is $k$-reflectionless with (H1) (proof of Theorem GAP(ii)). $\square$

### 5.2 Edges, and the finite-gap class

**Corollary E (the two edges of a bounded gap are not both regular)** [proved]. Let $\nu\ne0$ be $k$-reflectionless with (H1), and let $(a,b)$
be a bounded component of $\mathbb R\setminus\operatorname{supp}\nu$. Then there is no $\delta>0$ such that $W_\nu$ is Lebesgue-a.e. constant on $(a-\delta,a)$ and
Lebesgue-a.e. constant on $(b,b+\delta)$. In particular there is no $\delta>0$ with $m_1|_{(a-\delta,a)\cup(b,b+\delta)}\ll\nu$.

*Proof.* Suppose $W_\nu=c_1$ a.e. on $(a-\delta,a)$ and $W_\nu=c_2$ a.e. on $(b,b+\delta)$. By Lemma `lem:derivative`(b), $\nu$ is $\sigma$-harmonic on both intervals.
* Lemma D with $U=(b,b+\delta)$ and $O=(b,b+\delta/2)$ applies: $b$ is a gap endpoint and $b+\delta/2\in U$. So $\nu(\{b\})=0$, $W_\nu$ is continuous at $b$,
  and $W_\nu(b-)=W_\nu(b)=c_2$.
* By the mirror image of Lemma D, $\nu(\{a\})=0$ and $W_\nu(a+)=W_\nu(a)=c_1$. The mirror is Lemma D applied to $\check\nu(A)=\nu(-A)$, which has
  restricted growth and (H1), with $\int L\varphi\,d\check\nu=\int L\check\varphi\,d\nu$ and $W_{\check\nu}(t)=-W_\nu(-t)$ because $k$ is odd.
* $c_1=c_2=c$, where $c$ is the $\nu$-a.e. value of $W_\nu$ (Lemma `lem:pointwise`). Indeed, $b\in\operatorname{supp}\nu$ and $\nu(\{b\})=0$ give $\nu((b,b+\varepsilon))>0$ for all $\varepsilon>0$.
  By Lemma D(c), $W_\nu\equiv c_2$ on $[b,b+\delta/2)$, a set of positive $\nu$-measure, so $c_2=c$. Similarly $c_1=c$.
* By Lemma `lem:gap`, $W_\nu(a+)>W_\nu(b-)$, i.e. $c>c$, a contradiction.

The last statement: if $m_1\ll\nu$ on these intervals, $W_\nu=c$ Lebesgue-a.e. there (Lemma `lem:pointwise`). $\square$

Corollary E also follows from Theorem GAP(iii) and Lemma D(a). If $W_\nu$ is a.e. constant on $(b,b+\delta)$, Lemma D (with $U=(b,b+\delta)$,
$O=(b,b+\delta/2)$) gives $\nu(\{b\})=0$; similarly $\nu(\{a\})=0$, contradicting Theorem GAP(iii). The direct proof above was found first, and it
uses only the continuity statement Lemma D(c).

**General principle** [proved, Theorem GAP and Lemma D(a)]. Let $\nu$ be $k$-reflectionless with (H1). If $\nu$ is $\sigma$-harmonic on a one-sided
neighbourhood (outside the gap) of an endpoint $e$ of a gap, then $e$ is not an atom. So every bounded gap has an endpoint that is an atom,
and next to it, on the support side, $\nu$ is not $\sigma$-harmonic on any one-sided neighbourhood.

**Theorem G (finitely many bounded gaps)** [proved]. Let $\nu$ be $k$-reflectionless with (H1). Assume
$\operatorname{supp}\nu=[0,\infty)\setminus(G_1\cup\dots\cup G_n)$, $n\ge0$, with $G_i$ pairwise disjoint bounded open intervals in $(0,\infty)$, and $m_1|_{\operatorname{supp}\nu}\ll\nu$.
* The components of $\operatorname{supp}\nu$ are $K_0<K_1<\dots<K_n$: $K_j=[c_j,d_j]$ for $j<n$ ($c_0=0$, $c_j\le d_j$) and $K_n=[c_n,\infty)$.
* Let $c$ be the $\nu$-a.e. value of $W_\nu$, and $P^{(e)}(x,y)=P(x-e,y-e)$ the Poisson kernel of $(e,\infty)$.

Then:
* (i) Each degenerate component $K_j=\{p\}$ is an atom of $\nu$; $p$ is admissible and $W_\nu(p)=c$.
* (ii) $\nu$ has no atom on a nondegenerate component.
  * If $K_j$ ($j<n$) is nondegenerate, $\nu|_{K_j}=P_{O_j}[\nu|_{\mathbb R\setminus K_j}]\mathbf 1_{O_j}dt$ with $O_j=(c_j,d_j)$, and the density is at most
    $C_j((x-c_j)(d_j-x))^\sigma$.
  * $\nu|_{K_n}=\big(P^{(c_n)}[\nu|_{(-\infty,c_n)}]+b\,(x-c_n)^\sigma\big)\mathbf 1_{(c_n,\infty)}dx$ with $b>0$ (for $n=0$: $\nu=b\,t_+^{\beta/2}dt$).
* (iii) On a neighbourhood of every nondegenerate component, $W_\nu$ is continuous; it equals $c$ on the component.
* (iv) For every $j\in\{0,\dots,n-1\}$, at least one of $K_j,K_{j+1}$ is degenerate. Consequently:
  * every bounded gap of $\operatorname{supp}\nu$ has an isolated atom of $\nu$ at one of its endpoints;
  * $K_{n-1}$ is a single atom (if $n\ge1$);
  * Problem `prob:gaps` has a positive answer in this class.
* (v) $\nu([0,R])=\frac{b}{1+\sigma}R^{1+\sigma}+O(R^\sigma)$ as $R\to\infty$. In particular, no member of the class satisfies $\nu([0,R])=o(R^{1+\beta/2})$:
  Conjecture `conj:growth` and the stronger lower bound $\nu([0,R])\ge cR^{1+\beta/2}$ hold in this class.

*Proof.*

(i) An isolated point of the support has positive mass. Take $I\supseteq(p-1,p+1)$ bounded. By (H1),
$\nu(\{p\})\int_I|k(p-\tau)|\,d\nu(\tau)\le\iint_{I\times I}|k|\,d\nu\,d\nu<\infty$, so $p$ is admissible. Since $\nu(\{p\})>0$ and $W_\nu=c$ $\nu$-a.e., $W_\nu(p)=c$.

(ii) *Bounded components.* Let $K_j$ ($j<n$) be nondegenerate. Since $m_1\ll\nu$ on $O_j$, $W_\nu=c$ a.e. on $O_j$ (Lemma `lem:pointwise`), so $\nu$ is $\sigma$-harmonic on
$O_j$. Both endpoints are gap endpoints; the gap left of $c_0=0$ is $(-\infty,0)$. Lemma D with $U=O=O_j$ gives the representation and the
absence of atoms at the endpoints; inside, $\nu$ is absolutely continuous. The data $\nu|_{\mathbb R\setminus K_j}$ are carried by $\mathbb R\setminus(c_j-\eta,d_j+\eta)$ for some
$\eta>0$, so Lemma 3(b) gives the bound.

*The unbounded component.* $\nu$ is $\sigma$-harmonic on $(c_n,\infty)$.
* If $n=0$, Theorem HL applies.
* If $n\ge1$, $\nu((d_{n-1},c_n))=0$. Lemma HS, translated by $c_n$ with $\eta=c_n-d_{n-1}$, gives $\nu(\{c_n\})=0$ and
  $\nu|_{(c_n,\infty)}=(P^{(c_n)}[g]+a(x-c_n)^{\sigma-1}+b(x-c_n)^\sigma)dx$, with $g=\nu|_{(-\infty,d_{n-1}]}$ and $a=0$ by (H1).
* $g$ is finite, so Lemma 3(a) gives $P^{(c_n)}[g](x)\le C\min\{(x-c_n)^\sigma,(x-c_n)^{\sigma-1}\}$.
* $b>0$: if $b=0$, then
  $\int_{[1,\infty)}\tau^{-\beta}d\nu\le\nu([1,c_n+1])+C\int_{c_n+1}^\infty\tau^{-\beta}(\tau-c_n)^{\sigma-1}d\tau<\infty$, since $-\beta+\sigma-1=-1-\sigma$. Theorem K would make $\nu$ a
  single atom, but $K_n$ is nondegenerate.

(iii) Let $K$ be a nondegenerate component and $\eta$ smaller than the lengths of the adjacent gaps. By (ii) and Lemma D(b) (or the explicit
bound near $c_n$), $\nu$ has a bounded density on $K+(-\eta,\eta)$. Lemma 4 gives continuity there, and $W_\nu=c$ a.e. on the interior of $K$ gives
$W_\nu=c$ on $K$.

(iv) If $K_j$ and $K_{j+1}$ were both nondegenerate, (iii) would give $W_\nu(d_j+)=c=W_\nu(c_{j+1}-)$, contradicting Lemma `lem:gap` on the gap
$(d_j,c_{j+1})$. (Equivalently: by (ii), neither $d_j$ nor $c_{j+1}$ is an atom, contradicting Theorem GAP(iii).) The degenerate neighbour of a
bounded gap is an isolated atom at the corresponding endpoint. $K_n$ is nondegenerate, so $K_{n-1}$ is degenerate.

(v) $\nu([0,R])=\nu([0,c_n))+\int_{c_n}^R P^{(c_n)}[g]\,dx+b\int_{c_n}^R(x-c_n)^\sigma dx$. By the bound in (ii) the middle term is $O(R^\sigma)$, and the last
equals $\frac b{1+\sigma}(R-c_n)^{1+\sigma}=\frac b{1+\sigma}R^{1+\sigma}+O(R^\sigma)$. $\square$

**Corollary G1 (one gap)** [proved]. Let $\nu$ be as in Theorem G with $n=1$ and gap $(p,q)$, $0\le p<q$.
* (a) If $p>0$, i.e. $\operatorname{supp}\nu=[0,p]\cup[q,\infty)$, no such $\nu$ exists.
* (b) If $p=0$, i.e. $\operatorname{supp}\nu=\{0\}\cup[q,\infty)$, then $\nu=w\,(T_q)_*\nu^{C_*}$ with $w>0$, $T_q(t)=q(1+t)$, $C_*=\frac{2-\beta}{2\beta}$, and $\nu^C$ as in Theorem J.
  Conversely, all these measures belong to the class.

So within the class of Theorem G, the measures with at most one gap are exactly:
* the measures $b\,t_+^{\beta/2}dt$ (no gap), and
* the members of the three-parameter family of Remark `rem:J`(a) whose atom is at $0$.

*Proof.* (a) $K_0=[0,p]$ and $K_1=[q,\infty)$ would both be nondegenerate, contradicting Theorem G(iv).

(b) Let $w=\nu(\{0\})>0$. By Theorem G(ii), $\nu|_{(q,\infty)}=(wP(x-q,-q)+b(x-q)^\sigma)dx$ with $b>0$. Pull back by $T_q$, using $q\,P(qt,-q)=c_\sigma t^\sigma/(1+t)$:
$(T_q^{-1})_*\nu=w\big[\delta_{-1}+c_\sigma t_+^\sigma\big(\tfrac1{1+t}+C\big)dt\big]=w\,\nu^C$ with $C=bq^{1+\sigma}/(wc_\sigma)>0$.
* Affine maps and positive multiples preserve $k$-reflectionlessness (Remark `rem:dilation`, Remark `rem:J`(a)), so $\nu^C$ is $k$-reflectionless, and
  Theorem J gives $C=C_*$.
* Conversely, $w(T_q)_*\nu^{C_*}$ is $k$-reflectionless. It satisfies (H1) (as $\nu^{C_*}$ does, proof of Theorem J; (H1) is invariant under affine maps).
  Its support is $\{0\}\cup[q,\infty)$, and its density is positive on $(q,\infty)$. $\square$

*Remark (two gaps; support $\mathbb R$ minus gaps).*
* By Theorem G(iv), the supports with $n=2$ in the class are $\{0\}\cup\{p\}\cup[q,\infty)$ or $[0,d]\cup\{p\}\cup[q,\infty)$, $0<d<p<q$.
  * By Theorem G(ii), the densities solve a coupled linear system of Poisson equations whose data are the atoms, the other densities
    and $b$. Reflectionlessness adds the scalar conditions $W_\nu(p)=c$ at the atoms.
  * For $\{0\}\cup\{p\}\cup[q,\infty)$ the answer is in §5.3 (Theorem AH(b)): such measures exist iff $q/(q-p)>r_*(\beta)$. The type
    $[0,d]\cup\{p\}\cup[q,\infty)$ occurs for small $d/q$ (Theorem IA, §5.3); its exact shape region is open.
* The same arguments apply to $\operatorname{supp}\nu=\mathbb R$ minus finitely many bounded gaps, with (H1) and $m_1|_{\operatorname{supp}\nu}\ll\nu$. By Theorem GAP(iii) and
  Lemma D(a) (applied at the gap endpoints of the two unbounded components), two consecutive components are never both
  nondegenerate. So one gap is impossible ($\mathbb R$ minus a bounded open interval is never the support of such a measure), and
  for $n\ge2$ the components next to the unbounded ones are atoms [proved].
* A full description there would need a Martin representation on a union of two half-lines, which we have not written.

### 5.3 Atoms followed by a half-line: every number of gaps occurs

In this subsection the half-line component is translated to $[0,\infty)$, and the atoms lie at points $y<0$.

**Notation.**
* For $y<0$ let $\omega_y=\delta_y+P(\cdot,y)\mathbf 1_{(0,\infty)}dt$ (the *screened atom*; Lemma 3(a)). Let $\mu_\infty=t_+^\sigma dt$.
* $Q(r)=c_\sigma\int_0^\infty(u+r)^{-\beta}u^\sigma(1+u)^{-1}du$ for $r\ge0$, and $A_\sigma=Q(1)=c_\sigma B(1+\sigma,\sigma)$ (a Beta integral).
* $K_\sigma=\int_0^\infty[u^{-\beta}-(1+u)^{-\beta}]u^\sigma du>0$.
  * Analytic continuation of the Mellin transform of $(1+u)^{-\beta}$ gives $K_\sigma=\Gamma(1+\sigma)\Gamma(\sigma)/((1-\sigma)\Gamma(2\sigma))$, and then $A_\sigma/(c_\sigma K_\sigma)=\frac{1-\sigma}{2\sigma}=C_*$ of
    Theorem J.
  * These closed forms are not used below; (N5) confirms them to 12 digits.
* For admissible $t\le0$, put $\Psi_y(t)=W_{\omega_y}(t)-W_{\omega_y}(0)$, $\Psi_\infty(t)=W_{\mu_\infty}(t)-W_{\mu_\infty}(0)$ and $\psi(r)=\Psi_{-1}(-r)$ ($r>0$). At $t=y$ the
  convention $k(0)=0$ removes the self-interaction.

**Lemma SA (screened atoms)** [proved]. Let $y<0$.
* (a) $W_{\omega_y}$ is continuous on $\mathbb R\setminus\{y\}$ and constant on $[0,\infty)$. $W_{\mu_\infty}$ is continuous on $\mathbb R$ and constant on $[0,\infty)$.
* (b) $\psi(r)=k(1-r)-Q(r)$ for $r>0$, $r\ne1$, and $\psi(1)=-A_\sigma$.
* (c) $\Psi_y(t)=|y|^{-\beta}\psi(t/y)$ for $t<0$, and $\Psi_\infty(t)=K_\sigma|t|^{1-\sigma}$ for $t<0$.
* (d) $\psi$ is continuous and strictly increasing on $(0,1)$ and on $(1,\infty)$, with
  $$\psi(0+)=0,\quad\psi>0\text{ on }(0,1),\quad\psi(1-)=+\infty,\quad\psi(1+)=-\infty,\quad\psi<0\text{ on }(1,\infty),\quad\psi(+\infty)=0 .$$
  Also $|\psi(r)|\le C_\beta r^{-\sigma}$ for $r\ge2$.

*Proof.*
* (a) The density $P(u,y)=c_\sigma(u/|y|)^\sigma(u+|y|)^{-1}$ is bounded on $(0,\infty)$, so near every $t\ne y$ the measure $\omega_y$ has a bounded density.
  Lemma 4 gives continuity on $\mathbb R\setminus\{y\}$.
  * $\omega_y$ is $\sigma$-harmonic on $(0,\infty)$ (Lemma 3(a)), so $W_{\omega_y}$ is a.e. constant there (Lemma `lem:derivative`(b)), hence constant on $[0,\infty)$ by
    continuity.
  * For $\mu_\infty$ use Lemma `lem:powerfield`(c) and Lemma 4 in the same way.
* (b) Let $t=-r$. By Lemma `lem:field`(b), $\Psi_{-1}(t)=\int[k(t-\tau)-k(-\tau)]\,d\omega_{-1}(\tau)$, absolutely convergent.
  * The atom contributes $k(1-r)-k(1)=k(1-r)-1$; this is $-1$ for $r=1$.
  * The density contributes $\int_0^\infty[u^{-\beta}-(u+r)^{-\beta}]P(u,-1)\,du=1-Q(r)$. Both integrals are finite, and
    $\int_0^\infty u^{-\beta}P(u,-1)\,du=c_\sigma\int_0^\infty u^{-\sigma}(1+u)^{-1}du=c_\sigma\pi/\sin(\pi\sigma)=1$.
* (c) $\omega_y=(D_{|y|})_*\omega_{-1}$ (proof of Lemma 3(a)), and $W_{(D_\lambda)_*\mu}(\lambda t)=\lambda^{-\beta}W_\mu(t)+{\rm const}$ (substitute in (eq:field); Remark
  `rem:dilation`). The constant cancels in $\Psi$. For $\mu_\infty$: $\Psi_\infty(t)=\int_0^\infty[u^{-\beta}-(u+|t|)^{-\beta}]u^\sigma du=|t|^{1-\sigma}K_\sigma$ ($u=|t|v$).
* (d) $Q$ is continuous and strictly decreasing on $[0,\infty)$, with $Q(0)=c_\sigma\int u^{-\sigma}(1+u)^{-1}du=1$ and
  $Q(r)\le c_\sigma\int_0^\infty(u+r)^{-\beta}u^{\sigma-1}du=c_\sigma B(\sigma,\sigma)r^{-\sigma}$.
  * On $(0,1)$, $\psi(r)=(1-r)^{-\beta}-Q(r)$ is strictly increasing, with $\psi(0+)=1-Q(0)=0$ and $\psi(1-)=+\infty$.
  * On $(1,\infty)$, $\psi(r)=-(r-1)^{-\beta}-Q(r)$ is strictly increasing, with $\psi(1+)=-\infty$ and $\psi(+\infty)=0$.
  * For $r\ge2$, $|\psi(r)|\le2^\beta r^{-\beta}+c_\sigma B(\sigma,\sigma)r^{-\sigma}$. $\square$

$\psi(+\infty)=0$ says that an atom screened by a half-line is invisible from far away on the other side. The signs in (d) are also
those forced by Lemma `lem:gap` on the two gaps of $\omega_{-1}$.

**Theorem AH (atoms followed by a half-line)** [proved]. Let $n\ge1$ and $y_0<y_1<\dots<y_{n-1}<0$.
* (a) *Reduction to linear algebra.* Let $\nu$ have support $\{y_0,\dots,y_{n-1}\}\cup[0,\infty)$, be $k$-reflectionless with (H1), and satisfy $m_1|_{\operatorname{supp}\nu}\ll\nu$.
  Then
  $$\nu=\sum_jw_j\,\omega_{y_j}+b\,\mu_\infty\qquad(w_j>0,\ b>0),\qquad \sum_{j}M_{ij}w_j+K_\sigma|y_i|^{1-\sigma}\,b=0\quad(0\le i<n),\qquad(5.2)$$
  where $M_{ij}=\Psi_{y_j}(y_i)$, so $M_{ii}=-A_\sigma|y_i|^{-\beta}$ and $M_{ij}=k(y_i-y_j)-|y_j|^{-\beta}Q(y_i/y_j)$ for $i\ne j$. Conversely, every solution of (5.2) with all
  $w_j>0$ and $b>0$ defines such a measure.
* (b) *Two atoms.* Let $n=2$, $y_0=-1$, $y_1=-s$ with $0<s<1$, and let $F(r)=A_\sigma r^{1-\sigma}+\psi(r)=A_\sigma r^{1-\sigma}-(r-1)^{-\beta}-Q(r)$ for $r>1$.
  * $F$ is continuous and strictly increasing, $F(1+)=-\infty$ and $F(+\infty)=+\infty$. Let $r_*=r_*(\beta)$ be its unique zero.
  * Solutions of (5.2) with positive entries exist iff $1/s>r_*$, and then they form a single ray.
  * After an affine change of variables: for $p_0<p_1<q$, the set $\{p_0\}\cup\{p_1\}\cup[q,\infty)$ is the support of a $k$-reflectionless measure with
    (H1) and $m_1|_{\operatorname{supp}}\ll\nu$ iff $(q-p_0)/(q-p_1)>r_*$, and the measure is unique up to a positive factor.
  * $r_*>2$ for every $\beta\in(0,1)$. So the second atom always lies in the right half of $[p_0,q]$.
* (c) *Adding an atom near the edge.* Suppose (5.2) for $(y_0,\dots,y_{n-1})$ has a solution with positive entries, and its $n\times(n+1)$ matrix
  $N$ has rank $n$. Then there is $s_0>0$ such that for every $s\in(0,s_0)$ the system (5.2) for $(y_0,\dots,y_{n-1},-s)$ has a solution with
  positive entries, and its matrix has rank $n+1$.
* (d) *Consequently, for every $n\ge1$ the class of Theorem G contains measures with exactly $n$ bounded gaps.* Their supports are
  $\{p_0,\dots,p_{n-1}\}\cup[q,\infty)$, and all bounded components are atoms.

*Proof.* (a) Necessity. Translating by $-y_0$ puts $\nu$ in the class of Theorem G, with $n$ bounded gaps and unbounded component starting at
$c_n=-y_0$. Translating back:
* by Theorem G(i), each $y_j$ is an atom, $w_j:=\nu(\{y_j\})>0$;
* by Theorem G(ii), $\nu|_{(0,\infty)}=(P[\sum_jw_j\delta_{y_j}]+b\,t^\sigma)\,dt$ with $b>0$ (the coefficient of $t^{\sigma-1}$ vanishes by (H1), Lemma HS). This is
  the stated form.
* $W_\nu=\sum_jw_jW_{\omega_{y_j}}+bW_{\mu_\infty}$ at every point. Each piece is admissible everywhere ($y_i$ lies in a gap of $\omega_{y_j}$ for $j\ne i$),
  and the field is linear in the measure.
* By Lemma SA(a), $W_\nu$ equals a constant $c_0$ on $[0,\infty)$. Since $\nu((0,\infty))>0$, $c_0$ is the $\nu$-a.e. value $c$. At the atoms, $W_\nu(y_i)=c$
  (Lemma `lem:pointwise`), which is (5.2).

Sufficiency. For positive $w_j,b$, the measure $\nu$:
* has support $\{y_j\}\cup[0,\infty)$ and positive density on $(0,\infty)$;
* has restricted growth (the density is $O(t^\sigma)$ at $\infty$);
* satisfies (H1): the atoms are isolated, and the density is locally bounded;
* satisfies $m_1|_{\operatorname{supp}\nu}\ll\nu$.

$W_\nu=c_0$ on $[0,\infty)$ and, by (5.2), at every atom, so $W_\nu$ is constant $\nu$-a.e. Lemma `lem:pointwise` gives reflectionlessness.

(b) By Lemma SA(c), the two rows of (5.2) are
$$r_0=\big(-A_\sigma,\ s^{-\beta}\psi(1/s),\ K_\sigma\big),\qquad r_1=\big(\psi(s),\ -A_\sigma s^{-\beta},\ K_\sigma s^{1-\sigma}\big).$$
Their cross product $n=r_0\times r_1$ is
$$n_0=K_\sigma s^{1-\sigma-\beta}\,F(1/s),\qquad n_1=K_\sigma\big(\psi(s)+A_\sigma s^{1-\sigma}\big),\qquad n_2=s^{-\beta}\big(A_\sigma^2-\psi(s)\psi(1/s)\big).$$
* By Lemma SA(d), $\psi(s)>0>\psi(1/s)$, so $n_1>0$ and $n_2>0$. Hence the rank is $2$ and the solution space is $\mathbb R\,n$.
* A positive solution exists iff $n_0>0$, i.e. $F(1/s)>0$. If $n_0=0$, then $w_0=0$ and $y_0$ is not in the support.
* $F$ is strictly increasing because $A_\sigma r^{1-\sigma}$ and $\psi|_{(1,\infty)}$ are (Lemma SA(d)). $F(1+)=-\infty$ since $\psi(1+)=-\infty$, and $F(r)\ge A_\sigma r^{1-\sigma}-C_\beta r^{-\sigma}\to\infty$.
* The affine statement: the map $x\mapsto(x-q)/(q-p_0)$ sends $p_0\mapsto-1$, $p_1\mapsto-s$ with $1/s=(q-p_0)/(q-p_1)$, and $q\mapsto0$. Positive affine maps and positive multiples
  preserve the class: reflectionlessness by Remark `rem:dilation` and translation invariance; (H1) and absolute continuity
  trivially.
* $r_*>2$:
  * Since $u+2\le2(u+1)$ for $u\ge0$, $Q(2)\ge2^{-\beta}Q(1)=x^2A_\sigma$, with $x=2^{-\sigma}\in(2^{-1/2},1)$.
  * Hence $F(2)=A_\sigma\,2^{1-\sigma}-1-Q(2)\le A_\sigma(2x-x^2)-1=A_\sigma\big(1-(1-x)^2\big)-1<A_\sigma-1<0$, because $A_\sigma=Q(1)<Q(0)=1$.
  * $F$ is increasing, so $r_*>2$.

(c) Write the new system with unknowns $(w,w_n,b)$, $w=(w_0,\dots,w_{n-1})$, for $0<s<|y_{n-1}|$:
* rows $i<n$: $\sum_jM_{ij}w_j+\Psi_{-s}(y_i)\,w_n+K_\sigma|y_i|^{1-\sigma}b=0$;
* row $n$: $\sum_j\Psi_{y_j}(-s)\,w_j-A_\sigma s^{-\beta}w_n+K_\sigma s^{1-\sigma}b=0$.

Row $n$ is equivalent to
$$w_n=\frac{s^\beta}{A_\sigma}\Big[\sum_j\Psi_{y_j}(-s)\,w_j+K_\sigma s^{1-\sigma}b\Big].\qquad(5.3)$$
Substituting into the other rows gives $N(s)(w,b)^T=0$ with $N(s)=N+E(s)$, where
$$E(s)_{ij}=\frac{s^\beta}{A_\sigma}\Psi_{-s}(y_i)\Psi_{y_j}(-s)\quad(j<n),\qquad E(s)_{in}=\frac{s^\beta}{A_\sigma}\Psi_{-s}(y_i)K_\sigma s^{1-\sigma}.$$
So the new solution space is the image of $\ker N(s)$ under $(w,b)\mapsto(w,w_n,b)$ with $w_n$ from (5.3).

*Estimates.* Let $s\le\min_i|y_i|/2$.
* By Lemma SA(c),(d), $|\Psi_{-s}(y_i)|=s^{-\beta}|\psi(|y_i|/s)|\le C_\beta s^{-\beta}(s/|y_i|)^\sigma\le Cs^{-\sigma}$.
* $0<\Psi_{y_j}(-s)=|y_j|^{-\beta}\psi(s/|y_j|)\to0$ as $s\to0$ (Lemma SA(d)).
* Hence $\|E(s)\|\le C(s^{\beta-\sigma}+s^{1+\beta-2\sigma})=C(s^\sigma+s)\to0$.

*Kernel.* For an $n\times(n+1)$ matrix $X$, let $\kappa(X)$ be the vector of signed maximal minors, $\kappa_l(X)=(-1)^l\det(X\text{ without column }l)$.
* Then $X\kappa(X)=0$ (Laplace expansion of a square matrix with a repeated row), and $\kappa(X)\ne0$ iff $\operatorname{rank}X=n$. Also $\kappa$ is continuous.
* Since $\operatorname{rank}N=n$, $\ker N=\mathbb R\,\kappa(N)$, and $\kappa(N)=\lambda v$ with $\lambda\ne0$, where $v>0$ is the given solution.
* For small $s$, $\kappa(N(s))\to\kappa(N)$, so $\operatorname{rank}N(s)=n$ and $v(s):=\operatorname{sign}(\lambda)\kappa(N(s))$ has all entries positive.

*Positivity of the new atom.* By (5.3) with $(w,b)=v(s)$, $w_n>0$, because $\Psi_{y_j}(-s)>0$ and $K_\sigma>0$. So $(v(s),w_n)$ is a positive solution. The new kernel
is one-dimensional, so the new matrix has rank $n+1$.

(d) Base case $n=1$: $N=(-A_\sigma|y_0|^{-\beta},\ K_\sigma|y_0|^{1-\sigma})$ has rank $1$ and positive kernel vector $(K_\sigma|y_0|^{1-\sigma},A_\sigma|y_0|^{-\beta})$ (this is Theorem J).
* Induction with (c) gives, for every $n$, points $y_0<\dots<y_{n-1}<0$ and a positive solution.
* By (a) this defines a measure with support $\{y_0,\dots,y_{n-1}\}\cup[0,\infty)$.
* The affine map $x\mapsto(x-y_0)/|y_0|$ puts it in the class of Theorem G, with $n$ bounded gaps. $\square$

*Remarks on Theorem AH.*
* (a) **Two-gap picture.** For $n=2$ the configurations form, up to affine maps and multiples, the one-parameter family $r=(q-p_0)/(q-p_1)\in(r_*,\infty)$. This is
  a four-parameter family in all, beyond the three-parameter family of Remark `rem:J`(a).
  * As $r\to\infty$, $w_1/w_0\to0$, $b/w_0\to A_\sigma/K_\sigma$, and the second atom merges into the edge: the limit is Theorem J.
  * As $r\downarrow r_*$, $w_0\to0$, and the limit is the Theorem J measure with its atom at $p_1$. Its field equals $c$ at the point $p_0$ of the
    unbounded gap.
* (b) **Numerics** [numerical] (N5).
  * $r_*=2.22677,\ 2.40397,\ 2.72722$ and $p_*:=1-1/r_*=0.55092,\ 0.58402,\ 0.63333$ for $\beta=0.3,0.5,0.8$ (normalization $p_0=0$, $q=1$).
  * Over $\beta\in\{0.02,\dots,0.99\}$ (11 values), $r_*$ increases from $2.0139$ to $2.9849$. This suggests $2<r_*<3$, with $r_*\to2$ as $\beta\to0$ and $r_*\to3$ as $\beta\to1$.
    Consistently, at $\sigma=\frac12$ the formulas give $A=\frac12$ and $Q(3)=\frac{\sqrt3-1}2$, hence $F(3)=0$. We proved only $r_*>2$.
  * Positive solutions for the three-atom sets $\{0,0.7,0.95\}$ and $\{0,0.5,0.9\}$ and the four-atom set $\{0,0.8,0.97,0.995\}$, for all three $\beta$. Note that
    $0.5<p_*$: with three atoms, the middle atom may lie below the two-atom threshold.
  * For each two- and three-atom example, $W_\nu(t)-W_\nu(1)$ was evaluated by direct quadrature from the definition, at the atoms and at
    $t\in\{1.3,1.5,2,3,5\}$. This checks Lemma SA and Theorem G(ii) independently of the formulas. The values are at most $5\cdot10^{-19}$ ($\beta=0.3$),
    $4\cdot10^{-14}$ ($\beta=0.5$), and, for $\beta=0.8$, $3\cdot10^{-15}$ at the atoms and $4\cdot10^{-8}$ at interior points at 30 digits. The latter error is quadrature
    error: it decreases a hundredfold from 20 to 30 digits.
  * Below the threshold ($p_1=p_*/2$) the two-atom solution has $w_0<0$.
* (c) **Configurations with a nondegenerate bounded component: proof for small $d$ (Theorem IA), numerical evidence for larger $d$.** By Theorem G(iv), the first case is
  $[0,d]\cup\{p\}\cup[q,\infty)$; normalize $q=1$, $0<d<p<1$.
  * *Exact reduction* [proved, Theorem G(ii) and Lemma D]. With $\rho_1=(x(d-x))^\sigma G_1$ on $(0,d)$ and $\rho_2=(x-1)^\sigma G_2$ on $(1,\infty)$:
    $$G_1(x)=c_\sigma\Big[\frac{w_p}{(p(p-d))^\sigma(p-x)}+\int_1^\infty\frac{\rho_2(y)\,dy}{(y(y-d))^\sigma(y-x)}\Big],\qquad G_2(x)=b+c_\sigma\Big[\frac{w_p}{(1-p)^\sigma(x-p)}+\int_0^d\frac{\rho_1(z)\,dz}{(1-z)^\sigma(x-z)}\Big].$$
    $W_\nu$ is continuous at $0$, $d$, $1$ (Lemma D(c), Theorem G(iii)) and constant on $[0,d]$ and on $[1,\infty)$. So $\nu$ is reflectionless iff
    $W_\nu(0)=W_\nu(1)$ and $W_\nu(p)=W_\nu(1)$.
  * *Count.* When the coupled system has exactly one solution for given $(w_p,b)$, these are two homogeneous linear conditions on
    $(w_p,b)$, and existence is a codimension-one condition on $(d,p)$. Uniqueness is proved for small $d$ (Theorem IA, Step 2). For larger $d$
    it is only observed: the discretized system is a small perturbation of the identity.
  * *Numerics* [numerical] (N6).
    * For $\beta\in\{0.3,0.5,0.8\}$ and $d\in\{0.001,\dots,0.9\}$ (14 values), the $2\times2$ determinant has a zero $p(d)\in(d,1)$.
    * Both rows have the sign pattern $(-,+)$, so the kernel vector $(w_p,b)$ is positive and the densities are positive.
    * The zeros form a smooth increasing curve with $p(d)\to p_*(\beta)$ as $d\to0$, and $p(d)\approx\frac{1+d}2$ as $d\to1$. For $\beta=0.5$: $p(0.001)=0.584235$
      ($p_*=0.584021$), $p(0.1)=0.611298$, $p(0.3)=0.681428$, $p(0.6)=0.808344$.
    * The two conditions are solved to $2\cdot10^{-12}$.
    * Independent check of the discretization: $W_\nu$ at $d/3$ and $2d/3$ agrees with $W_\nu(0)$ to $10^{-12}$ for $d\le0.6$. For $d\in[0.7,0.9]$ the agreement is
      only $2\cdot10^{-5}$, because the atom approaches the interval.
    * For $d=0.2$, $p(d)$ is stable to 12 digits for $N=12,\dots,32$ Gauss–Jacobi nodes.
  * *Why the curve starts at $p_*$* [heuristic]. As $d\to0$ the interval carries mass $O(d^{1+\beta})$, and its constant field must equal the common
    value $c$. To leading order this says that the field of the limiting Theorem J measure (atom at $p$, half-line $[1,\infty)$) equals $c$ at $0$,
    i.e. $F(1/(1-p))=0$, i.e. $p=p_*$. This is the same degeneration as $r\downarrow r_*$ in Remark (a).
  * *Proof for small $d$:* Theorem IA below makes this heuristic rigorous by a perturbation and intermediate-value argument; no
    implicit-function theorem is needed. For larger $d$ the evidence is numerical only.

**Theorem IA (an interval, an atom and a half-line)** [proved]. Let $\beta\in(0,1)$ and let $p_*=1-1/r_*\in(\frac12,1)$ (Theorem AH(b)). For every $\delta>0$ there
is $d_1>0$ such that for every $d\in(0,d_1)$ there is $p\in(p_*-\delta,p_*+\delta)$ for which $[0,d]\cup\{p\}\cup[1,\infty)$ is the support of a $k$-reflectionless
measure $\nu$ with (H1) and $m_1|_{\operatorname{supp}\nu}\ll\nu$. For this $(d,p)$, $\nu$ is unique up to a positive factor. In particular, two-gap configurations with a
nondegenerate bounded component exist for every $\beta$.

*Proof.* **Notation.**
* Fix $\delta>0$ so small that $J:=[p_*-\delta,p_*+\delta]\subset(\frac12,1)$, and let $d\le\frac14$. Constants $C$ depend only on $\beta$ and $\delta$. Let $p\in J$ and $s=1-p$.
* For $y<1$, let $P^{(1)}(x,y)=P(x-1,y-1)=c_\sigma(x-1)^\sigma(1-y)^{-\sigma}(x-y)^{-1}$ ($x>1$), the Poisson kernel of $(1,\infty)$. Let
  $\Omega_y=\delta_y+P^{(1)}(\cdot,y)\mathbf 1_{(1,\infty)}dx$ (the translate of $\omega_{y-1}$ by $1$) and $M=(x-1)_+^\sigma dx$.
* For signed measures $\rho$ on $(0,d)$ write $\|\rho\|$ for the total variation. For functions $g$ on $(1,\infty)$ write $[g]=\int_1^\infty y^{-1-2\sigma}|g(y)|\,dy$.

**Step 1 (kernel bounds).** For $x\in(0,d)$, $y\ge1$ and $p\in J$:
* $P_{(0,d)}(x,y)=c_\sigma(x(d-x))^\sigma(y(y-d))^{-\sigma}(y-x)^{-1}\le C(x(d-x))^\sigma y^{-1-2\sigma}$, since $y-d,\ y-x\ge\frac34y$;
* $P_{(0,d)}(x,p)\le C(x(d-x))^\sigma$, since $p\ge\frac12$ and $p-d,\ p-x\ge\frac14$.
* For $z\in[0,d]\cup J$: $[P^{(1)}(\cdot,z)]\le C$, since $1-z\ge\min(\frac34,1-p_*-\delta)$ and $P^{(1)}(y,z)\le C(y-1)^\sigma y^{-1}$. Also $[(\cdot-1)^\sigma]\le C$.

Consequently $P_{(0,d)}[g](x)\le C(x(d-x))^\sigma[g]$ and $\|P_{(0,d)}[g]\|\le Cd^{1+2\sigma}[g]$. For $\rho$ on $(0,d)$, $[P^{(1)}[\rho]]\le C\|\rho\|$.

**Step 2 (the coupled system).** For $(w,b)\in\mathbb R^2$ let
$$f_0=P_{(0,d)}\big[w\delta_p+(w\,P^{(1)}(\cdot,p)+b(\cdot-1)^\sigma)\mathbf 1_{(1,\infty)}dx\big],\qquad T_d\rho=P_{(0,d)}\big[P^{(1)}[\rho]\mathbf 1_{(1,\infty)}dx\big].$$
* For densities on $(0,d)$ put $|||f|||=\sup_{x\in(0,d)}|f(x)|/(x(d-x))^\sigma$; then $\|f\|\le B(1+\sigma,1+\sigma)\,d^{1+\beta}|||f|||$.
* By Step 1, $\|T_d\rho\|\le C_0d^{1+\beta}\|\rho\|$ and $|||T_d\rho|||\le C\|\rho\|\le C_0d^{1+\beta}|||\rho|||$. Also $|||f_0|||\le C(|w|+|b|)$, hence $\|f_0\|\le Cd^{1+\beta}(|w|+|b|)$.
  Let $d_0=\min\{\frac14,(2C_0)^{-1/(1+\beta)}\}$ and $d<d_0$.
* The equation $\rho_1=f_0+T_d\rho_1$ has exactly one solution among finite signed measures on $(0,d)$, namely $\rho_1=\sum_{k\ge0}T_d^kf_0$. It satisfies
  $\|\rho_1\|\le2\|f_0\|$ and $|||\rho_1|||\le2|||f_0|||$, so $|\rho_1(x)|\le C(x(d-x))^\sigma(|w|+|b|)$.
* $\rho_1$ is linear in $(w,b)$. It is $\ge0$ if $w,b\ge0$ (all operators are positive), and $>0$ on $(0,d)$ if moreover $w>0$.

Put $\rho_2=w\,P^{(1)}(\cdot,p)+P^{(1)}[\rho_1]+b(\cdot-1)^\sigma$ on $(1,\infty)$ and
$$\nu=w\delta_p+\rho_1\,dx+\rho_2\mathbf 1_{(1,\infty)}dx=w\,\Omega_p+b\,M+\int_{(0,d)}\Omega_y\,d\rho_1(y).$$
Then $\rho_1=P_{(0,d)}[\nu|_{\mathbb R\setminus[0,d]}]$ and $\rho_2=P^{(1)}[\nu|_{(-\infty,1)}]+b(\cdot-1)^\sigma$.

**Step 3 (characterization).**
* *Sufficiency.* Let $w,b>0$. Then $\nu\ge0$ has support $[0,d]\cup\{p\}\cup[1,\infty)$ and restricted growth. It satisfies (H1) (one isolated atom, locally
  bounded densities) and $m_1|_{\operatorname{supp}\nu}\ll\nu$.
  * $\nu$ is $\sigma$-harmonic on $(0,d)$ (Lemma 3(b): the exterior data lie at distance $\ge\frac14$) and on $(1,\infty)$ (Lemma 3(a) translated by $1$,
    the data $w\delta_p+\rho_1$ being carried by $(-\infty,p]$, and Lemma `lem:powerfield`(c) for $M$).
  * $\nu$ has a bounded density on $(-\frac18,d+\frac18)$ and on $(\frac{1+p}2,R)$ for every $R$. By Lemma `lem:derivative`(b) and Lemma 4, $W_\nu$ equals a constant
    $c_1$ on $[0,d]$ and a constant $c_2$ on $[1,\infty)$.
  * By Lemma `lem:pointwise`, $\nu$ is $k$-reflectionless iff $E_0:=W_\nu(0)-c_2=0$ and $E_1:=W_\nu(p)-c_2=0$.
* *Necessity.* Conversely, let $\nu$ be $k$-reflectionless with (H1), $m_1|_{\operatorname{supp}\nu}\ll\nu$ and this support.
  * Theorem G(ii) gives $\nu|_{[0,d]}=P_{(0,d)}[\nu|_{\mathbb R\setminus[0,d]}]$ and $\nu|_{(1,\infty)}=P^{(1)}[\nu|_{(-\infty,1)}]+b(\cdot-1)^\sigma$ with $b>0$. Put $w=\nu(\{p\})>0$.
  * So $\nu|_{(0,d)}$ is a finite measure solving $\rho_1=f_0+T_d\rho_1$, and by uniqueness $\nu$ is the measure of Step 2.

**Step 4 (the two conditions).** Let $t\in\{0,p\}$.
* By Lemma `lem:field`(b) and $c_2=W_\nu(1)$ (continuity),
  $$W_\nu(t)-c_2=w\,\Phi_p(t)+b\,\Phi_M(t)+\int_{(0,d)}\Phi_y(t)\,d\rho_1(y),\qquad \Phi_y(t)=W_{\Omega_y}(t)-W_{\Omega_y}(1),\quad \Phi_M(t)=W_M(t)-W_M(1).$$
  Here Fubini is justified by $\iint|k(t-\tau)-k(1-\tau)|\,d\Omega_y(\tau)\,d|\rho_1|(y)<\infty$. The atom part is at most $\int(|t-y|^{-\beta}+(1-y)^{-\beta})\,d|\rho_1|(y)$, finite by
  the density bound. The density part is bounded uniformly for $y\in(0,d)$.
* By translation and Lemma SA(c), for $t\ne y$: $\Phi_y(t)=(1-y)^{-\beta}\psi\big(\frac{1-t}{1-y}\big)$, $\Phi_p(p)=-A_\sigma s^{-\beta}$, and $\Phi_M(t)=K_\sigma(1-t)^{1-\sigma}$.
* Hence $(E_1,E_0)^T=\mathcal M(d,p)\,(w,b)^T$ with $\mathcal M=\mathcal M_0(p)+R(d,p)$, where
  $$\mathcal M_0(p)=\begin{pmatrix}-A_\sigma s^{-\beta}&K_\sigma s^{1-\sigma}\\ s^{-\beta}\psi(1/s)&K_\sigma\end{pmatrix},\qquad R(d,p)(w,b)^T=\Big(\int\Phi_y(p)\,d\rho_1(y),\ \int\Phi_y(0)\,d\rho_1(y)\Big)^T.$$

*Bounds on $R$.*
* For $y\in(0,d)$, $\frac{1-p}{1-y}\in[1-p_*-\delta,\frac23]$, a compact subset of $(0,1)$. So $|\Phi_y(p)|\le C$, and the first component is at most
  $C\|\rho_1\|\le Cd^{1+\beta}(|w|+|b|)$.
* $\frac1{1-y}\in(1,\frac43]$ and $\psi(r)=-(r-1)^{-\beta}-Q(r)$ with $r-1\ge y$, so $|\Phi_y(0)|\le C(y^{-\beta}+1)$. The second component is at most
  $C(|w|+|b|)\int_0^d(y^{-\beta}+1)(y(d-y))^\sigma dy\le Cd(|w|+|b|)$, using $\int_0^dy^{-\beta}(y(d-y))^\sigma dy\le d^\sigma\int_0^dy^{-\sigma}dy=d/(1-\sigma)$.
* So $|R(d,p)|\le Cd$ uniformly in $p\in J$.

**Step 5 (a zero of the determinant).**
* $\det\mathcal M_0(p)=-K_\sigma s^{-\beta}(A_\sigma+s^{1-\sigma}\psi(1/s))=-K_\sigma s^{1-\sigma-\beta}F(1/s)$. Since $F$ is strictly increasing with zero $r_*$ and $1/s$ increases with $p$,
  $\det\mathcal M_0$ is $>0$ at $p_*-\delta$ and $<0$ at $p_*+\delta$.
* $\det\mathcal M(d,\cdot)$ is continuous on $J$:
  * $T_d$ does not depend on $p$, and $p\mapsto f_0$ is continuous in $|||\cdot|||$ (Step 1 and dominated convergence). Hence
    $|||\rho_1(p)-\rho_1(p')|||\le2|||f_0(p)-f_0(p')|||\to0$ as $p'\to p$.
  * $\Phi_y(p)$ is jointly continuous and bounded on $[0,d]\times J$, and $|\Phi_y(0)|\le C(y^{-\beta}+1)$ is integrable against $(y(d-y))^\sigma$.
* $|\det\mathcal M(d,p)-\det\mathcal M_0(p)|\le Cd$ on $J$. So there is $d_1\le d_0$ such that for $d<d_1$ the signs at $p_*\pm\delta$ persist, and the intermediate value
  theorem gives $p\in(p_*-\delta,p_*+\delta)$ with $\det\mathcal M(d,p)=0$.

**Step 6 (positivity).** The first row of $\mathcal M(d,p)$ is $(-A_\sigma s^{-\beta}+O(d),\ K_\sigma s^{1-\sigma}+O(d))$. Shrinking $d_1$, it has a negative first and a positive second
entry. So $\ker\mathcal M(d,p)$ is one-dimensional and spanned by a vector $(w,b)$ with $w,b>0$. Step 3 gives the measure, and its uniqueness up to a
factor. $\square$

*Remarks on Theorem IA.*
* The proof gives slightly more: for $d<d_1$ the supports $[0,d]\cup\{p\}\cup[1,\infty)$ with $p\in J$ are exactly the zeros of $\det\mathcal M(d,\cdot)$ in $J$. We
  do not prove that the zero is unique; the numerics show a single smooth curve.
* [not attempted] For $[0,d]\cup\{p_1,\dots,p_{n-1}\}\cup[1,\infty)$ the same scheme reduces $d\to0$ to an $(n-1)$-atom configuration whose field at $0$ also equals $c$
  (a boundary point $w_0=0$ of the $n$-atom solutions of Theorem AH). It would need a transversality condition there, which we have not checked.
* Theorem G(iv) allows two shapes for two gaps: $\{0\}\cup\{p\}\cup[q,\infty)$ (Theorem AH(b)) and $[0,d]\cup\{p\}\cup[q,\infty)$ (Theorem IA). So both shapes allowed for $n=2$ occur.

---

## 6. What remains open; the smallest missing lemma

### 6.1 Equality at non-atom endpoints: evidence

Theorem GAP gives $W_\nu(b-)\ge c$ at a non-atom right endpoint $b$ of a gap. Equality holds in the following cases.
* (e1) [proved, Lemma D(c)] $\nu$ is $\sigma$-harmonic on a one-sided neighbourhood $(b,b+\delta)$, e.g. $m_1|_{(b,b+\delta)}\ll\nu$.
* (e2) [paper] Theorem J: $W$ is continuous at the endpoint $0$ of the gap $(-1,0)$ with value $c$ (Remark `rem:J`(b)).
* (e3) [paper] $t_+^{\beta/2}dt$: $W$ is continuous on $\mathbb R$ and $W(0)=c$ (Theorem I(ii)).
* (e4) [proved, Proposition 6.1] every $\lambda$-self-similar $k$-reflectionless measure with (H1), at the non-atom endpoint $0$ of the
  unbounded gap $(-\infty,0)$. This includes the purely atomic measures of Theorem L. These are singular near the endpoint, so
  the case is outside Lemma D.

**Proposition 6.1** [proved]. Let $\lambda>1$, $\beta<\kappa<1+\beta$, and let $\nu\ne0$ be $\lambda$-self-similar of exponent $\kappa$ (paper, l. 1355: $\operatorname{supp}\nu\subset[0,\infty)$
and $\nu(\lambda A)=\lambda^\kappa\nu(A)$), $k$-reflectionless, with (H1). Let $c$ be the $\nu$-a.e. value of $W_\nu$ and $S_\nu=\int_{(0,1]}\tau^{-\beta}d\nu(\tau)$. Then $(-\infty,0)$ is
a component of $\mathbb R\setminus\operatorname{supp}\nu$, $\nu(\{0\})=0$, $0$ is admissible, and
$$W_\nu(0-)=W_\nu(0)=c=-S_\nu .$$
Examples:
* $\nu_{\lambda,\kappa}$ for the $\kappa\in(\beta,1+\beta)$ of Theorem L(ii) ((H1) by Theorem L(i), since $\kappa>\beta/2$). Here $S_\nu=\sum_{j\ge0}\lambda^{-j(\kappa-\beta)}$.
* $t_+^{\beta/2}dt$ ($\kappa=1+\sigma$), with $c=-\int_0^1\tau^{-\sigma}d\tau=-\frac2{2-\beta}$.

*Proof.*
* *The endpoint.* By Lemma `lem:selfsim`(a), $\nu(\{0\})=0$ and $\nu((1,\lambda])>0$. By self-similarity $\nu((\lambda^{-j},\lambda^{1-j}])>0$ for all $j$, so $0\in\operatorname{supp}\nu$ and
  $(-\infty,0)$ is a gap. By Lemma `lem:selfsim`(d), $S_\nu<\infty$. So $0$ is admissible, and $W_\nu(0)=\int_{|\tau|\le1}k(-\tau)\,d\nu=-S_\nu$.
* *The limit from the left.* For $t\in[-1,0)$,
  $$W_\nu(t)=-\int_{(0,1]}(\tau-t)^{-\beta}d\nu(\tau)-\int_{(1,\infty)}[(\tau-t)^{-\beta}-\tau^{-\beta}]\,d\nu(\tau).$$
  As $t\uparrow0$, the first integral increases to $S_\nu$ (monotone convergence). The second tends to $0$ (dominated convergence:
  $|(\tau-t)^{-\beta}-\tau^{-\beta}|\le\beta|t|\tau^{-1-\beta}$ for $\tau>1$, and restricted growth). So $W_\nu(0-)=-S_\nu$.
* *The value $c$.*
  * Let $N$ be the set of points that are not admissible or where $W_\nu\ne c$. Then $\nu(N)=0$ (Lemma `lem:pointwise`), and
    $\nu(\lambda^{-1}N)=\lambda^{-\kappa}\nu(N)=0$.
  * Since $\nu\ne0$ and $\nu(\{0\})=0$, there is $t\ne0$ with $t\notin N\cup\lambda^{-1}N$. Then $t$ and $\lambda t$ are admissible and $W_\nu(t)=W_\nu(\lambda t)=c$.
  * Lemma `lem:selfsim`(d) gives $W_\nu(\lambda t)+S_\nu=\lambda^{\kappa-\beta}(W_\nu(t)+S_\nu)$. So $c+S_\nu=\lambda^{\kappa-\beta}(c+S_\nu)$, and $c=-S_\nu$ since $\kappa\ne\beta$. $\square$

*Direct check of the scaling identity for $\nu_{\lambda,\kappa}$.* Here $\int f\,d\nu=\lambda^\kappa\int f(\lambda u)\,d\nu(u)$. For admissible $t>0$, substituting gives
$W_\nu(\lambda t)=\lambda^{\kappa-\beta}\big[W_\nu(t)+\int_{(1/\lambda,1]}u^{-\beta}d\nu(u)\big]$, and $\int_{(0,1/\lambda]}u^{-\beta}d\nu=\lambda^{\beta-\kappa}S_\nu$, which gives the identity.

Heuristically, in the proof of Theorem GAP the windows $[0,\varepsilon)$ are then exact dilates of each other, and no inequality is lost. Also, without (H1) the conclusion "$W_\nu(b-)$ finite" can fail for $\sigma$-harmonic measures. For
$t_+^{\sigma-1}dt$ (Proposition G), $W\equiv0$ on $(0,\infty)$ but $W(0-)=-\infty$, since $\int_0^1\tau^{-\beta}\tau^{\sigma-1}d\tau=\infty$. This measure is not reflectionless,
consistently with Theorem GAP(i).

### 6.2 The smallest missing lemma

Status of the task, modulo audit:
* Task (1) closes: Theorem HL.
* Task (2):
  * Theorem G gives the structure for any finite number of gaps, and Theorem GAP answers Problem `prob:gaps` under (H1).
  * Corollary G1 gives the complete answer for one gap.
  * Theorem AH gives the complete answer for two gaps with two atoms, and existence for every number of gaps.
  * Theorem IA shows that the other two-gap shape, $[0,d]\cup\{p\}\cup[q,\infty)$, occurs (for small $d/q$, with $p$ near the two-atom threshold).
  * Open: the exact shape regions (for $[0,d]\cup\{p\}\cup[q,\infty)$ beyond small $d$, numerically a curve, and for $n\ge3$).

What prevents the *full* classification of $k$-reflectionless measures with (H1) on a half-line, or with finitely many gaps, is the
absolute-continuity hypothesis. The smallest missing statement is:

**Lemma AC (missing).** Let $\nu$ be $k$-reflectionless with (H1), and let $J$ be an open interval with $J\subset\operatorname{supp}\nu$. Then $W_\nu$ is
Lebesgue-a.e. constant on $J$. Equivalently, by Lemma `lem:derivative`(b) and Lemma P, $\nu$ is $\sigma$-harmonic on $J$, and then $\nu|_J$ has a
continuous density.

*Consequences if true* [conditional on Lemma AC; each follows from the proofs above]:
* Theorem HL holds with "$\operatorname{supp}\nu=[0,\infty)$" in place of $m_1\ll\nu$;
* Theorem G and Corollary G1 hold without $m_1|_{\operatorname{supp}\nu}\ll\nu$;
* Corollary GAP2 becomes: every non-atomic $k$-reflectionless measure with (H1) is $c\,m_1$ or $c\,(\pm(t-p))_+^{\beta/2}dt$;
* Problem `prob:full` has a positive answer under (H1), by Proposition M.

*Evidence and limits.*
* Every known $k$-reflectionless measure whose support contains an interval (Theorems I, J, the multiples of $m_1$, the configurations
  of Remark J(a)) has a continuous positive density there.
* Lemma `lem:pointwise` gives the constancy of $W_\nu$ $\nu$-a.e.; Lemma AC asks for Lebesgue-a.e. constancy on the interior of the support.
  The lattice (Remark `rem:H`(a)) shows the two differ in general, but its support has empty interior, so it is consistent with Lemma
  AC.
* A counterexample would have a singular part inside the interior of its support (for instance dense atoms, which by Theorem GAP
  need not create gaps). No such reflectionless measure is known, and we found no argument excluding it.
* Theorem GAP's averaging only controls the edges of gaps. Inside $J$ there are no gaps, and the averaged identity $\int_{\rm window}W_\nu\,d\nu=c\,\nu({\rm window})$
  does not by itself control $W_\nu$ off the support of $\nu$.

*Other open points.*
* Equality $W_\nu(b-)=c$ in Theorem GAP(i) in general (§6.1).
* Problem `prob:gaps` without (H1).
* Finite-gap configurations with a nondegenerate bounded component beyond Theorem IA. For $[0,d]\cup\{p\}\cup[q,\infty)$ with $d/q$ not small,
  existence is supported numerically (Remark (c) after Theorem AH). A proof would need either a continuation argument along the curve (uniqueness
  of the coupled system and a nonvanishing derivative of the determinant) or explicit bounds replacing the $O(d)$ constants of Theorem IA.
* The exact set of admissible shapes for $n\ge3$ atoms followed by a half-line. Theorem AH(c) gives only an open set reached by adding
  atoms near the edge.
* Supports with infinitely many gaps. The measures of Theorem L show they occur. There $m_1|_{\operatorname{supp}\nu}\ll\nu$ holds vacuously, and our growth
  argument (which uses an unbounded component) does not apply.
* Conjecture `conj:growth` in general.

---

## 7. Numerical checks [numerical; evidence only]

`code_D/check_kernel.py` (mpmath, 30 digits; output `code_D/check_kernel.out`, about 3 s on one core at nice 10):
* **(N1)** $\Phi(\lambda)=\int_0^\infty u^{\lambda-1}p(u)\,du$ for $\beta\in\{0.3,0.5,0.8\}$ and $\theta\in\{0.25,0.5,0.9\}$:
  * $\Phi(\sigma)-1$ and $\Phi(1+\sigma)-1$ are of size $10^{-6}$ ($\beta=0.3$), $10^{-9}$ ($\beta=0.5$) and $10^{-14}$ ($\beta=0.8$). The residual is quadrature error
    from the endpoint singularities and the slowly decaying tail; see (N1′).
  * **(N1′)** `code_D/check_kernel_tail.py` (output `check_kernel_tail.out`, under 2 s) removes every singularity by a substitution
    ($u=v^{1/\lambda}$ at $0$, $d=w^{1/(1-\sigma)}$ at $1\pm\theta$, $u=1/w$ then $w=v^{1/(1+2\sigma-\lambda)}$ on the tail). Then $|\Phi(\sigma)-1|,|\Phi(1+\sigma)-1|\le3\cdot10^{-41}$ at
    40 digits, for all nine pairs $(\beta,\theta)$.
  * $\Phi((\sigma+1+\sigma)/2)$ lies in $[0.29,0.87]<1$; $\Phi(\sigma/2)$ and $\Phi(1+1.5\sigma)$ lie in $[1.27,2.28]>1$.
  * This is consistent with strict convexity and $E=\{\sigma,1+\sigma\}$ (Theorem HL′, Step 4).
* **(N2)** The total mass of the centre Poisson kernel is $1$ to $10^{-10}$ or better.
* **(N3)** Off-centre Poisson formula $(\mathrm P)$ for $y_+^\gamma$, $\gamma\in\{\sigma,\sigma-1\}$, on $I=(0.5,2)$ at $x=0.7$ and on $I=(1,5)$ at $x=4.2$. The relative
  error is at most $6.4\cdot10^{-6}$ ($\beta=0.3$) and $6.8\cdot10^{-13}$ ($\beta=0.7$). This confirms the normalization $c_\sigma=\sin(\pi\sigma)/\pi$ and Remark (i)
  after Lemma P.
* **(N4)** $P_{(\varepsilon,1/\varepsilon)}(1.3,-0.7)/P(1.3,-0.7)$ equals $0.98956$, $0.999895$ and $1-1.05\cdot10^{-8}$ for $\varepsilon=10^{-2},10^{-4},10^{-8}$. This confirms the limit used
  in Lemma HS.

* **(N5)** `code_D/atoms_halfline.py` (outputs `atoms_halfline_b03.out`, `_b05.out`, `_b08.out`; 20 digits, a few seconds each), for §5.3:
  * $A_\sigma$ and $K_\sigma$ agree with their closed forms to 12 digits. $A_\sigma/(c_\sigma K_\sigma)$ equals $C_*=\frac{2-\beta}{2\beta}$ to 12 digits; this is an independent check of
    Theorem J.
  * Sample values of $\psi$ have the signs and monotonicity of Lemma SA(d).
  * $r_*$, $p_*$ as in Remark (b) after Theorem AH. $F$ changes sign between $r_*/1.01$ and $1.01r_*$.
  * Positive solutions for three- and four-atom sets.
  * Direct quadrature of $W_\nu(t)-W_\nu(1)$ for the constructed measures, at the atoms and at $t\in\{1.3,1.5,2,3,5\}$: at most $5\cdot10^{-19}$ ($\beta=0.3$) and
    $4\cdot10^{-14}$ ($\beta=0.5$). For $\beta=0.8$: $3\cdot10^{-15}$ at the atoms, and $4\cdot10^{-6}$ at interior points, which drops to $4\cdot10^{-8}$ at 30 digits
    (quadrature error near the singularity of order $0.8$).
  * `code_D/field_check_dps30.py` (output `field_check_dps30.out`): the $\beta=0.8$ interior check for the atoms $\{0,0.5,0.9\}$ at 20 and 30 digits.
  * `code_D/r_star_scan.py` (output `r_star_scan.out`): $r_*(\beta)$ for 11 values of $\beta$, with $F(2)<0$ in each case.
  * `code_D/two_atoms.py` (output `two_atoms_b05.out`) is an earlier, formula-free version of the two-atom scan for $\beta=0.5$, using direct
    quadrature of the six coefficients. It reproduces Theorem J's ratio to 15 digits and the sign change of $n_0$ between $p=0.5$ and $p=0.6$.

* **(N6)** `code_D/interval_atom.py` (double precision, scipy; outputs `interval_atom_scan_b05.out`, `interval_atom_curve_b03.out`,
  `_b05.out`, `_b08.out`, `interval_atom_conv_b05.out`; under 30 s each), for Remark (c) after Theorem AH.
  * Method: Gauss–Jacobi Nyström method with weight $(x(d-x))^\sigma$ for $G_1$, then $G_2$ explicitly. The fields are computed by adaptive quadrature
    with algebraic endpoint weights, and a tail substitution with a cancellation-free kernel difference.
  * Results as stated there. All three curve files cover the same 14 values of $d$. For small $d$ they agree with Theorem IA ($p(0.001)-p_*=2\cdot10^{-4}$
    for $\beta=0.5$).

No proof step depends on these numbers.

---

## 8. Ledger

| Claim | Statement (short) | Tag |
|---|---|---|
| Lemma 1 | $L$ on $C^2\cap L^1_\sigma$: continuity, symmetry, maximum principle | [proved] |
| Lemma 2 | mollification preserves $\sigma$-harmonicity | [proved] |
| Lemma P | $\sigma$-harmonic measure ⇒ continuous density + Poisson formula | [proved] (uses [Bu, Thm 2.10]) |
| Theorem HL′ | half-line, zero exterior data ⇒ $a\,t_+^{\sigma-1}+b\,t_+^\sigma$, no atom at 0 | [proved] (uses [De, Thm 3′]) |
| **Theorem HL** | task (1): (H1), half-line, $m_1\ll\nu$ ⇒ $b\,t_+^{\beta/2}$ | [proved] |
| Lemma 3 | Poisson extensions are $\sigma$-harmonic (half-line, interval) | [proved] (uses [Bu]) |
| Lemma HS | half-line with separated exterior data | [proved] |
| Lemma 4 | bounded density ⇒ continuous field | [proved] |
| Lemma D | Dirichlet problem on an interval under (H1); Theorem F excludes Martin parts | [proved] |
| **Theorem GAP** | (H1) ⇒ every bounded gap has an atom endpoint; $W(b-)\ge c\ge W(a+)$ at non-atom endpoints | [proved] |
| Corollary GAP2 | diffuse + (H1) ⇒ support $\mathbb R$ or half-line; + $m_1\ll\nu$ ⇒ $c\,m_1$ or $c\,(\pm(t-p))_+^{\beta/2}$ | [proved] |
| Corollary E | two edges of a bounded gap are not both regular | [proved] |
| **Theorem G** | task (2): finite gaps + $m_1\ll\nu$: structure, atoms at gaps, $b>0$, growth $R^{1+\beta/2}$ | [proved] |
| Corollary G1 | one gap: $[0,a]\cup[b,\infty)$ impossible; $\{0\}\cup[b,\infty)$ = Theorem J family | [proved] |
| Remark after G1 | $\mathbb R$ minus finitely many gaps: no two consecutive intervals; one gap impossible | [proved] |
| Lemma SA | field of a screened atom: formula, scaling, signs, monotonicity, decay | [proved] |
| Theorem AH(a) | atoms + half-line ⟺ positive solution of the linear system (5.2) | [proved] |
| Theorem AH(b) | two atoms: exists iff $(q-p_0)/(q-p_1)>r_*$; unique up to a factor; $r_*>2$ | [proved] ($r_*$ values, $r_*<3$ [numerical]) |
| Theorem AH(c,d) | adding an atom near the edge; every number $n\ge1$ of gaps occurs | [proved] |
| $[0,d]\cup\{p\}\cup[q,\infty)$: reduction to two linear conditions | coupled Poisson system | [proved] (Theorem G(ii), Lemma D) |
| **Theorem IA** | $[0,d]\cup\{p\}\cup[1,\infty)$ occurs for every small $d$, with $p\to p_*$; unique up to a factor for given $(d,p)$ | [proved] |
| $[0,d]\cup\{p\}\cup[q,\infty)$ for $d/q$ up to $0.9$ | a single curve $p(d)$ (N6) | [numerical]; proof beyond small $d$ [open] |
| Proposition 6.1 | self-similar reflectionless + (H1) (incl. Theorem L): $W(0-)=W(0)=c=-S_\nu$ | [proved] |
| Lemma AC | $\sigma$-harmonic on the interior of the support | [open; missing lemma] |
| Consequences of Lemma AC | HL, G, GAP2 without a.c.; `prob:full` under (H1) | [conditional on Lemma AC] |
| (N1)–(N4) | kernel identities | [numerical] |
| (N5) | $r_*$, three- and four-atom solutions, direct field checks | [numerical] |
| (N6) | interval + atom + half-line: the curve $p(d)$ | [numerical] |
| Warning on [CDL, Thm 1] | literal statement contradicted by $(x_n)_+^{\alpha/2-1}$ | [proved] (one-line check) |

---

## 9. References and credits

* [Bu] C. Bucur, Commun. Pure Appl. Anal. 15 (2016) 657–699, doi:10.3934/cpaa.2016.15.657; arXiv:1502.06468. Theorem 2.10 and
  (1.14); Lemma 1.3.
* [De] J. Deny, Sur l'équation de convolution μ = μ ⋆ σ, Séminaire Brelot–Choquet–Deny (Théorie du potentiel) 4 (1959/60), exp.
  no. 5; G. Choquet, J. Deny, C. R. Acad. Sci. Paris 250 (1960) 799–801. Théorème 3′ and §6.
* [BGR] R. M. Blumenthal, R. K. Getoor, D. B. Ray, Trans. Amer. Math. Soc. 99 (1961) 540–554 (interval Poisson kernel; in the paper's
  bibliography).
* [CDL] W. Chen, L. D'Ambrosio, Y. Li, Discrete Contin. Dyn. Syst. 36 (2016) 1721–1736; arXiv:1409.4106. Cited only for the warning
  in §0.3.

Credits:
* The paper's lemmas: §0.2.
* The $\sigma$-harmonicity of $x_+^\sigma$, $x_+^{\sigma-1}$: classical (Remark `rem:classical`).
* The Poisson kernel of an interval: M. Riesz, [BGR].
* The convolution-equation method for positive solutions: Choquet–Deny.
* The function-level Martin representation on a half-line (kernels $x^{\sigma-1}$, $x^\sigma$) is classical potential theory for stable
  processes. We did not locate a reference with exactly our hypotheses (positive measures, distributional equation, restricted
  growth), hence the self-contained proof of Theorem HL′.

New as far as we can tell (audit and literature check pending):
* Theorem GAP (Problem `prob:gaps` under (H1)) and Corollary GAP2;
* Theorem HL (the classification statement);
* Lemma D's use of Theorem F as the boundary uniqueness tool;
* Theorem G and Corollary G1;
* Lemma SA and Theorem AH (the two-gap criterion, and existence for every number of gaps);
* Theorem IA (existence of the interval + atom + half-line shape).

Third-party sources were read online or in a tool cache outside the repository; none is saved in the repository.
