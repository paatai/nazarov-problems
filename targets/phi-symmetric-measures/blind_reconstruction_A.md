# Blind reconstruction A — target phi-symmetric-measures (level 1: statements only)

Curated by Paata Ivanisvili. Role: blind reconstructor A (protocol `targets/ROLES.md`). **Level 1**: I received only the
hypotheses and the claimed conclusions A1–A4 (task message), plus `NOTE.md` §§1–3 and the source TeX
(`data/src/P110/main.tex`, §4, l. 828–842, definitions checked verbatim). I did not read `constructor_A.md`,
`audit_hostile.md`, `AUDIT.md`, any other reconstruction, any `code_*` folder other than my own `code_blindA/`,
PROGRESS/STATE/REPORT, or problems entries. Consequently I could not "compare with the written proof"; the verdicts rest
on the independent proofs written below.

**Summary of verdicts:** A1 VALID (one wording fix in the sentence about $\mathcal J_1$), A2 VALID, A3 VALID,
A4 VALID. Complete independent proofs are in §§1–4; the issue list is in §6.

## 0. Conventions and elementary facts

Throughout, a *measure* is a non-negative, locally finite Borel measure on $\mathbb R^d$ (atoms allowed, no growth
assumption), $S=\operatorname{supp}\mu$ is the closed support, and $\varphi\in\mathfrak F$ with constant $b>0$: $\varphi$ is
bounded Borel, $\varphi>0$ on $[0,b)$, $\varphi=0$ on $(b,\infty)$ ($\varphi(b)$ arbitrary). Put
$K_t(u):=u\,\varphi(|u|/t)$ for $u\in\mathbb R^d$, so $H_\mu(x,t)=\int K_t(x-y)\,d\mu(y)$. $|K_t|\le bt\|\varphi\|_\infty$ and
$K_t=0$ off $\bar B(0,bt)$, so $H_\mu(x,t)$ is an absolutely convergent integral over $\bar B(x,bt)$.

**F0.1 (support).** $\mu(\mathbb R^d\setminus S)=0$ (second countability), and every open set meeting $S$ has positive measure.

**F0.2 (shell measure).** For bounded Borel $A\subset(0,\infty)$, $A\subset(0,R]$, put
$\rho_x(A)=\int_{\{y:|x-y|\in A\}}(x-y)\,d\mu(y)$; then $|\rho_x(A)|\le R\,\mu(\bar B(x,R))<\infty$, and each coordinate of
$\rho_x$ is a real signed measure on every $(0,R]$. For every bounded Borel $\psi$ on $[0,\infty)$ with bounded support,
$$\int(x-y)\psi(|x-y|)\,d\mu(y)=\int_{(0,\infty)}\psi(r)\,d\rho_x(r)$$
(the point $y=x$ contributes $0$; for $\psi=\mathbf 1_A$ this is the definition, then simple functions and bounded
pointwise limits). In particular $H_\mu(x,t)=\int\varphi(r/t)\,d\rho_x(r)$, and $\rho_x=0$ implies
$\int(x-y)\psi(|x-y|)d\mu(y)=0$ for every such $\psi$.

**F0.3 (Mattila symmetry = vanishing shell measure).** $\int_{B(x,r)}(x-y)d\mu(y)=\rho_x((0,r))$ (open ball; the closed
ball gives $\rho_x((0,r])$). If $\rho_x((0,r))=0$ for all $r>0$, then each coordinate $\rho^{(i)}_x=\alpha-\beta$ (Jordan
decomposition on $(0,R]$, $\alpha,\beta$ finite) has $\alpha=\beta$ on the $\pi$-system $\{(0,r):0<r\le R\}$ (for $r=R$
by continuity from below), which contains the whole space $(0,R)$ and generates its Borel sets, so $\alpha=\beta$ there by
Dynkin's $\pi$–$\lambda$ theorem; hence $\rho_x=0$. The converse is trivial. Thus $x\in\operatorname{Sym}(\mu)\iff\rho_x=0$, and $\mu$ is Mattila-symmetric iff $\rho_x=0$ for all $x\in S$.

**F0.4 (strict positivity on the first shell).** If $0<|x-y|<bt$ then $\varphi(|x-y|/t)>0$. This, and $\varphi=0$ beyond
$b$, are the only properties of $\varphi$ used in A1 and A4.

---

## 1. A4 — bounded support forces a single atom. Verdict: **VALID**

**Claim.** $\varphi\in\mathfrak F$, $\mu\ne0$ $\varphi$-symmetric on $\mathbb R^d$ with bounded support $\Rightarrow$ $\mu=c\delta_p$, $c>0$.

**Proof.** $S$ is closed and bounded, hence compact, and $\mu(S)<\infty$ (finitely many balls of finite measure cover
$S$). Fix $q\in S$. If $S=\{q\}$ then $\mu=\mu(\{q\})\delta_q$ by F0.1 and $\mu(\{q\})>0$ since $\mu\neq0$. Otherwise
$\varrho:=\max_{y\in S}|y-q|>0$ is attained at some $x\in S$ (compactness), $x\ne q$. For $y\in S$,
$$\langle x-y,\,x-q\rangle=\varrho^2-\langle y-q,x-q\rangle\ \ge\ \varrho^2-|y-q|\,\varrho\ \ge 0,$$
with equality only if $|y-q|=\varrho$ and $y-q$ is a non-negative multiple of $x-q$, i.e. $y=x$. Take $t>\operatorname{diam}S/b$.
For $y\in S$, $|x-y|/t<b$, so $\varphi(|x-y|/t)>0$ (F0.4; for $y=x$ the factor $x-y$ vanishes anyway). Hence
$$0=\langle H_\mu(x,t),x-q\rangle=\int_{S\setminus\{x\}}\langle x-y,x-q\rangle\,\varphi(|x-y|/t)\,d\mu(y)$$
with a strictly positive integrand on $S\setminus\{x\}$, so $\mu(S\setminus\{x\})=0$; with F0.1, $\mu=\mu(\{x\})\delta_x$, hence
$S=\{x\}\not\ni q$, a contradiction. So $S=\{q\}$ and $\mu=c\delta_q$. $\square$

*Remarks.* Only one value of $t$ (any $t>\operatorname{diam}S/b$) and one point $x\in S$ are used. No growth, smoothness or
monotonicity is used. The converse ($c\delta_p$ is $\varphi$-symmetric) is trivial since $x-y=0$ on $S=\{p\}$.

---

## 2. A1 — classification on $\mathbb R$. Verdict: **VALID** (one wording fix in the $\mathcal J_1$ sentence, §2.6)

Setting: $d=1$, $\varphi\in\mathfrak F$ with constant $b$, $\mu\ne0$ $\varphi$-symmetric, $S=\operatorname{supp}\mu\neq\emptyset$.
For $x\in S$ put $r_+(x):=\inf\{y-x:\ y\in S,\ y>x\}$ and $r_-(x):=\inf\{x-y:\ y\in S,\ y<x\}$ (with $\inf\emptyset=\infty$).
Then $S\cap(x,x+r_+(x))=\emptyset$, and if $r_+(x)<\infty$ then $x+r_+(x)\in S$ (limit of points of $S$; $S$ closed);
similarly on the left. The proof below is elementary: it uses neither Titchmarsh's theorem nor Fourier analysis nor any
growth bound.

### 2.1 Lemma (first contact)
Let $x\in S$ and $t>0$ with $\mu((x,x+bt])=0$. Then $\mu((x-bt,x))=0$. The mirror statement (left and right exchanged)
holds as well.

*Proof.* $K_t(x-y)=0$ for $y=x$ and for $|x-y|>bt$, so
$$0=H_\mu(x,t)=\int_{[x-bt,x)}(x-y)\varphi\Bigl(\tfrac{x-y}{t}\Bigr)d\mu(y)+\int_{(x,x+bt]}(x-y)\varphi\Bigl(\tfrac{y-x}{t}\Bigr)d\mu(y).$$
The second integral vanishes by hypothesis. In the first the integrand is $\ge0$, and it is $>0$ on $(x-bt,x)$ (there
$x-y>0$ and $0<(x-y)/t<b$, F0.4). An integral of a non-negative function that is strictly positive on $(x-bt,x)$ can
vanish only if $\mu((x-bt,x))=0$. $\square$

### 2.2 Corollary
(i) If $S$ is bounded above, then $\mu=c\,\delta_{\max S}$ with $c>0$; likewise if $S$ is bounded below.

(ii) If $x\in S$ and $\max(r_+(x),r_-(x))>0$, then $r_+(x)=r_-(x)$.

*Proof.* (i) $x:=\max S$ exists ($S$ closed, nonempty, bounded above) and $\mu((x,\infty))=0$. Lemma 2.1 for every $t>0$
gives $\mu((x-bt,x))=0$ for all $t$, so $\mu((-\infty,x))=0$, $\mu=\mu(\{x\})\delta_x$, and $\mu(\{x\})>0$ as $\mu\ne0$.

(ii) Suppose $r_+(x)>0$. For any $t$ with $0<bt<r_+(x)$ we have $(x,x+bt]\subset(x,x+r_+(x))$, which misses $S$, so
$\mu((x,x+bt])=0$ (F0.1); Lemma 2.1 gives $\mu((x-bt,x))=0$, so the open interval $(x-bt,x)$ misses $S$ (F0.1), i.e.
$r_-(x)\ge bt$. Letting $bt\uparrow r_+(x)$: $r_-(x)\ge r_+(x)>0$. The mirror argument, now available because $r_-(x)>0$,
gives $r_+(x)\ge r_-(x)$. The case $r_-(x)>0$ is symmetric. $\square$

### 2.3 Proposition (a gap forces an arithmetic progression)
If $S$ is unbounded above and below and $S\ne\mathbb R$, then $S=a+\ell\mathbb Z$ for some $a\in\mathbb R$, $\ell>0$, and
$\mu=\sum_{n\in\mathbb Z}w_n\delta_{a+n\ell}$ with $w_n>0$ and $w_{n+2}=w_n$ for all $n$.

*Proof.* $\mathbb R\setminus S$ is open and nonempty; let $(a,a')$ be one of its connected components. Since $S$ is
unbounded on both sides, $-\infty<a<a'<\infty$ and $a,a'\in S$. Put $\ell:=a'-a$ and $x_n:=a+n\ell$. We show by induction
that for every $n\in\mathbb Z$: $x_n\in S$ and $(x_n,x_{n+1})\cap S=\emptyset$. For $n=0$ this is the choice of $(a,a')$.

*Upward step.* If $x_n,x_{n+1}\in S$ and $(x_n,x_{n+1})\cap S=\emptyset$, then $r_-(x_{n+1})=\ell>0$, so by Corollary
2.2(ii) $r_+(x_{n+1})=\ell<\infty$; hence $x_{n+2}=x_{n+1}+\ell\in S$ and $(x_{n+1},x_{n+2})\cap S=\emptyset$.

*Downward step.* If $x_n,x_{n+1}\in S$ and $(x_n,x_{n+1})\cap S=\emptyset$, then $r_+(x_n)=\ell>0$, so $r_-(x_n)=\ell$; hence
$x_{n-1}\in S$ and $(x_{n-1},x_n)\cap S=\emptyset$.

Thus $S\cap[x_{-N},x_N]=\{x_{-N},\dots,x_N\}$ for all $N$, i.e. $S=a+\ell\mathbb Z$. Each $x_n$ is isolated in $S$, so
$w_n:=\mu(\{x_n\})=\mu((x_n-\ell/2,x_n+\ell/2))>0$ (F0.1), and $\mu=\sum_nw_n\delta_{x_n}$ (F0.1). Finally fix $m$ and $t$ with
$\ell<bt<2\ell$. The only points of $S\setminus\{x_m\}$ within distance $bt$ of $x_m$ are $x_{m\pm1}$, so
$$0=H_\mu(x_m,t)=w_{m-1}\,\ell\,\varphi(\ell/t)-w_{m+1}\,\ell\,\varphi(\ell/t),$$
and $\varphi(\ell/t)>0$ because $\ell/t<b$. Hence $w_{m-1}=w_{m+1}$ for every $m$. $\square$

### 2.4 Proposition (full support forces Lebesgue measure)
If $S=\mathbb R$, then $\mu=c\,m_1$ with $c=\mu([0,1))\in(0,\infty)$.

*Proof.* Now $H_\mu(z,t)=0$ for **every** $z\in\mathbb R$ and $t>0$; this is what makes a mollification possible.

*Step 1 (mollify).* Fix $\chi\in C^1_c(\mathbb R)$ and put $g(x):=\int\chi(x-y)\,d\mu(y)$. Since $\mu$ is finite on
bounded sets and $\chi,\chi'$ are bounded, uniformly continuous and compactly supported, dominated convergence gives
$g\in C^1(\mathbb R)$ with $g'(x)=\int\chi'(x-y)\,d\mu(y)$.

*Step 2 ($g$ solves the same equations).* For fixed $x,t$, the function $(w,y)\mapsto\chi(w)K_t(x-w-y)$ is bounded and
vanishes unless $w\in\operatorname{supp}\chi\subset[-M,M]$ and $|y-x|\le M+bt$, so it is $m_1\otimes\mu$-integrable and
Fubini gives
$$(K_t*g)(x)=\int K_t(x-z)\!\int\chi(z-y)\,d\mu(y)\,dz=\iint\chi(w)K_t(x-w-y)\,dw\,d\mu(y)=\int\chi(w)\,H_\mu(x-w,t)\,dw=0 .$$

*Step 3 (small-$t$ asymptotics).* Splitting $u>0$ and $u<0$,
$$(K_t*g)(x)=\int K_t(u)g(x-u)\,du=\int_0^{bt}u\,\varphi(u/t)\,\bigl[g(x-u)-g(x+u)\bigr]\,du .$$
By the mean value theorem $g(x-u)-g(x+u)=-2u\,g'(\xi_u)$ with $|\xi_u-x|<u$, so
$g(x-u)-g(x+u)=-2u\,g'(x)+u\,\varepsilon(u)$ with $|\varepsilon(u)|\le2\,\omega(u)$, where
$\omega(u):=\sup_{|\xi-x|\le u}|g'(\xi)-g'(x)|\to0$ as $u\to0$. With $I:=\int_0^bv^2\varphi(v)\,dv$ (which is $>0$: the
integrand is a positive Borel function on $(0,b)$) we have $\int_0^{bt}u^2\varphi(u/t)\,du=t^3I$, so Step 2 gives
$$0=-2g'(x)\,t^3I+E_t,\qquad |E_t|\le 2\,\omega(bt)\,t^3 I .$$
Dividing by $t^3I$ and letting $t\to0$: $g'(x)=0$. As $x$ was arbitrary, $g$ is constant.

*Step 4 (translation invariance).* So $\int\chi(x-y)\,d\mu(y)$ does not depend on $x$ for any $\chi\in C^1_c$; with
$\psi(u):=\chi(-u)$ this says $\int\psi(y-x)\,d\mu(y)=\int\psi\,d\mu$ for all $\psi\in C^1_c$ and $x\in\mathbb R$. Both
sides are integrals of $\psi$ against locally finite Borel (hence Radon) measures, namely $\mu$ and its translate, and
$C^1_c$ is uniformly dense in $C_c$ with control of supports, so by uniqueness in the Riesz representation theorem
$\mu(B+x)=\mu(B)$ for all Borel $B$ and $x$. Put $c:=\mu([0,1))<\infty$. Additivity and invariance give
$\mu([0,1/q))=c/q$ and so $\mu([p/q,p'/q))=(p'-p)c/q$: $\mu$ and $c\,m_1$ agree on the $\pi$-system of intervals with
rational endpoints and are finite on bounded sets, hence are equal. $c>0$ since $\mu\ne0$. $\square$

### 2.5 Theorem A1 and its converse
*Only if.* Exactly one of the following holds: $S$ is bounded on at least one side (then $\mu=c\delta_p$ by 2.2(i));
$S$ is unbounded on both sides and $S\ne\mathbb R$ (then 2.3 gives the progression measure); $S=\mathbb R$ (then 2.4 gives
$c\,m_1$).

*If* (for every $\varphi\in\mathfrak F$; in fact for every bounded Borel $\varphi$ with bounded support).
$c\delta_p$: trivial. $c\,m_1$: $H(x,t)=c\int u\varphi(|u|/t)\,du=0$ (odd, integrable integrand). Progression
$\sum w_n\delta_{p+nh}$ with $w_{n+2}=w_n$: at $x=p+mh$,
$H(x,t)=\sum_{k\ge1}kh\,\varphi(kh/t)\,(w_{m-k}-w_{m+k})$, a finite sum whose terms vanish because $(m+k)-(m-k)=2k$ is even.

*No growth hypothesis* is used anywhere in 2.1–2.5. Only the values of $t$ actually used are: all $t$ in 2.2(i); $t$ with
$bt<r_+$ in 2.2(ii) and $\ell<bt<2\ell$ in 2.3; $t\to0$ in 2.4.

### 2.6 The class $\mathcal J_1$
Let $\mu=\sum_{e\in E}f(e)\mathcal H^k|_{V+e}\in\mathcal J_1$. ($E\cap V=\{0\}$ forces $0\in E$.)
- $k=1$: $V=\mathbb R$, $E=E\cap V=\{0\}$, $\mu=f(0)\,m_1$ ($\mathcal H^1=m_1$ on $\mathbb R$).
- $k=0$: $V=\{0\}$, $\mu=\sum_{e\in E}f(e)\delta_e$. Either $E=\{0\}$, or $E=h\mathbb Z$ for some $h>0$: indeed if $e\in E\setminus\{0\}$
  then $-e=2\cdot0-e\in E$, so $E\cap(0,\infty)\ne\emptyset$; $E$ is uniformly discrete, so $h:=\min E\cap(0,\infty)$ exists.
  The maps $\sigma_y(x)=2y-x$ ($y\in E$) preserve $E$, hence so does $\sigma_h\sigma_0:x\mapsto x+2h$ and its inverse; so
  $E\supset2h\mathbb Z\cup(h+2h\mathbb Z)=h\mathbb Z$. If $e\in E\setminus h\mathbb Z$, translating by a multiple of $2h$ gives a point
  of $E$ in $(0,h)\cup(h,2h)$, and applying $\sigma_h$ if necessary a point of $E$ in $(0,h)$, contradicting minimality.
  Symmetry of $f$ with $x=nh$, $y=(n+1)h$ gives $f(nh)=f((n+2)h)$.

Hence, if $f(0)>0$: $\mu$ is $f(0)\delta_0$, or $f(0)m_1$, or $\sum_nf(nh)\delta_{nh}$ — which is the progression measure
with step $h$ if $f(h)>0$ and $f(0)\sum_m\delta_{2mh}$ (step $2h$, constant weights) if $f(h)=0$. Conversely every measure of
the list with $0\in S$ is in $\mathcal J_1$ with $f(0)>0$ ($c\delta_0$: $V=\{0\}$, $E=\{0\}$; $c\,m_1$: $V=\mathbb R$,
$E=\{0\}$; progression through $0$: $V=\{0\}$, $E=h\mathbb Z$, $f(nh)=w_n$, which is symmetric because $2m-n\equiv n$ mod 2).

So $\{\mu\in\mathcal J_1:\ 0\in\operatorname{supp}\mu\}=\{\text{list measures with }0\in S\}$. **Wording fix:** read literally
("the members of $\mathcal J_1$ are exactly these measures with $0\in S$") the sentence is false under the fixed
interpretation that $f$ may vanish: $0\in\mathcal J_1$ ($f\equiv0$), and $\sum_{n\ \mathrm{odd}}\delta_n\in\mathcal J_1$
($E=\mathbb Z$, $f=\mathbf 1_{\mathrm{odd}}$) has $0\notin S$. The qualifier "with $0\in\operatorname{supp}\mu$" must be put
on the $\mathcal J_1$ side too. This does not affect the classification.

---

## 3. A2 — vanishing near $0$ propagates; discrete equivalences. Verdict: **VALID**

### 3.1 The cited theorem (hypotheses checked)
**Theorem T (theorem of supports; Titchmarsh).** L. Hörmander, *The Analysis of Linear Partial Differential Operators I*,
Thm. 4.3.3: if $u,v\in\mathcal E'(\mathbb R^n)$ (distributions with compact support), then
$\operatorname{ch}\operatorname{supp}(u*v)=\operatorname{ch}\operatorname{supp}u+\operatorname{ch}\operatorname{supp}v$. For $n=1$ and $u,v\ne0$:
$u*v\ne0$ and $\inf\operatorname{supp}(u*v)=\inf\operatorname{supp}u+\inf\operatorname{supp}v$.
Classical form (E. C. Titchmarsh, Proc. London Math. Soc. (2) 25 (1926)): if $f,G\in L^1(0,T)$ and
$\int_0^\tau f(\tau-s)G(s)\,ds=0$ for a.e. $\tau\in(0,T)$, then there are $\alpha,\beta\ge0$ with $\alpha+\beta\ge T$, $f=0$ a.e. on
$(0,\alpha)$ and $G=0$ a.e. on $(0,\beta)$.
The objects to which T is applied below are a bounded Borel function with compact support and a finite signed Borel
measure with compact support; both are in $\mathcal E'(\mathbb R)$, so the hypotheses hold.

### 3.2 Lemma (one-sided Titchmarsh for a measure)
Let $f:\mathbb R\to\mathbb R$ be bounded Borel with $f=0$ on $(-\infty,0)$ and $f\ne0$ on a set of positive Lebesgue measure in
$(0,\delta)$ for every $\delta>0$. Let $g$ be a real Borel measure concentrated on $[0,\infty)$ with $|g|([0,T])<\infty$ for
every $T$. If $(f*g)(\tau):=\int f(\tau-s)\,dg(s)=0$ for every $\tau\in\mathbb R$, then $g=0$.

(The integral is over $s\in[0,\tau]$ only, a set of finite $|g|$-measure, so $f*g$ is well defined.)

*Proof via T.* Fix $T>0$; put $u:=f\mathbf 1_{[0,T]}$ and $v:=g|_{[0,T]}$, both in $\mathcal E'(\mathbb R)$. By Fubini against
test functions, the distribution $u*v$ is the bounded Borel function $\tau\mapsto\int u(\tau-s)\,dv(s)$. For $\tau<T$ the
integrand vanishes unless $0\le s\le\tau$, and then $0\le\tau-s\le\tau<T$; hence $(u*v)(\tau)=(f*g)(\tau)=0$. So
$\operatorname{supp}(u*v)\subset[T,\infty)$. By hypothesis $u\ne0$ and $\inf\operatorname{supp}u=0$. If $v\ne0$, T gives
$\inf\operatorname{supp}v=\inf\operatorname{supp}(u*v)\ge T$, so $v$ is concentrated on $\{T\}$; in every case $g=0$ on
$[0,T)$. As $T$ is arbitrary, $g=0$.

*Second proof via the classical form.* Let $G(s):=g([0,s])$ ($s\ge0$): bounded on $[0,T]$, right-continuous. With
$F(u):=\int_0^uf$, Fubini gives, for $0\le\tau<T$,
$\int_0^\tau f(\tau-s)G(s)\,ds=\int_{[0,\tau]}F(\tau-\sigma)\,dg(\sigma)=\int_0^\tau(f*g)(\sigma')\,d\sigma'=0$. Titchmarsh gives
$\alpha+\beta\ge T$ with $f=0$ a.e. on $(0,\alpha)$ and $G=0$ a.e. on $(0,\beta)$; the hypothesis on $f$ forces $\alpha=0$, so
$G=0$ a.e. on $(0,T)$, hence everywhere on $[0,T)$ by right-continuity, i.e. $g=0$ on $[0,T)$. $\square$

### 3.3 First statement of A2
**Claim.** $\varphi\in\mathfrak F$ (constant $b$), $x\in\mathbb R^d$ (not necessarily in $S$), $H_\mu(x,t)=0$ for all
$t>0$, and $\rho_x(A)=0$ for all Borel $A\subset(0,\varepsilon)$. Then $\rho_x=0$.

*Proof.* Fix a coordinate $i$ and let $\rho:=\rho^{(i)}_x$, a real signed measure on every $(0,R]$ (F0.2) concentrated on
$[\varepsilon,\infty)$. Let $g$ be the push-forward of $\rho|_{[\varepsilon,\infty)}$ under $r\mapsto\log(r/\varepsilon)$; $g$ is
concentrated on $[0,\infty)$ and $|g|([0,T])=|\rho|([\varepsilon,\varepsilon e^T])<\infty$. Let $f(u):=\varphi(b\,e^{-u})$
($u\in\mathbb R$): bounded Borel, $f=0$ on $(-\infty,0)$ (there $be^{-u}>b$), $f>0$ on $(0,\infty)$ (there
$be^{-u}\in(0,b)$). For $\tau\in\mathbb R$ put $t:=\varepsilon e^\tau/b$. By F0.2 and the change of variables $r=\varepsilon e^s$,
$$H^{(i)}_\mu(x,t)=\int_{[\varepsilon,\infty)}\varphi(r/t)\,d\rho(r)=\int\varphi\bigl(\varepsilon e^{s}/t\bigr)\,dg(s)
=\int\varphi\bigl(b\,e^{s-\tau}\bigr)\,dg(s)=(f*g)(\tau).$$
Thus $f*g\equiv0$ and Lemma 3.2 gives $g=0$, i.e. $\rho=0$. $\square$

(Only "$\varphi=0$ on $(b,\infty)$ and $\varphi\ne0$ on a set of positive measure in every $(b-\delta,b)$" is used.)

### 3.4 The equivalences
Let $\mu=\sum_{s\in S}w_s\delta_s$, $w_s>0$, with $S$ **locally finite in the sense that every bounded set contains only
finitely many points of $S$** (then $S$ is closed, $\mu$ is locally finite and $\operatorname{supp}\mu=S$). For $x\in S$,
$\rho_x=\sum_{s\in S\setminus\{x\}}w_s(x-s)\,\delta_{|x-s|}$ (finitely many terms in each $(0,R]$), so $\rho_x$ is purely
atomic with $\rho_x(\{r\})=\sum_{s\in S,\,|s-x|=r}w_s(x-s)$.
- (d) $\iff$ $\rho_x=0$ for all $x\in S$ $\iff$ (c), by the formula above and F0.3.
- (c) $\Rightarrow$ (b): F0.2 with $\psi=\varphi(\cdot/t)$.
- (b) $\Rightarrow$ (a): $\varphi=\mathbf 1_{[0,1]}\in\mathfrak F$ (with $b=1$) is bounded Borel with bounded support.
- (a) $\Rightarrow$ (c): for $x\in S$ there is $\varepsilon>0$ with $B(x,\varepsilon)\cap S=\{x\}$, so $\rho_x$ vanishes on $(0,\varepsilon)$
  and §3.3 gives $\rho_x=0$. $\square$

*Elementary alternative for (a) $\Rightarrow$ (d)* (no Titchmarsh, since $S$ is locally finite): at $x\in S$ let
$0<r_1<r_2<\dots$ be the distances from $x$ to $S\setminus\{x\}$ and $c_j:=\rho_x(\{r_j\})$, so
$H_\mu(x,t)=\sum_jc_j\varphi(r_j/t)$. For $r_n<bt<r_{n+1}$ (or $bt>r_n$ if $r_n$ is the last distance) only $j\le n$
contribute and $\varphi(r_j/t)>0$ for $j\le n$; by induction on $n$, $c_1=\dots=c_{n-1}=0$, so $0=c_n\varphi(r_n/t)$ and $c_n=0$.

### 3.5 Remark: the $\varepsilon$-hypothesis cannot be dropped for general $\varphi\in\mathfrak F$
Let $\varphi=\mathbf 1_{[0,1)}+\tfrac14\mathbf 1_{[0,2)}\in\mathfrak F$ ($b=2$). Its Mellin transform
$M(s)=\int_0^2\varphi(u)u^{s-1}du=(1+2^{s-2})/s$ ($\operatorname{Re}s>0$) vanishes at $s_*=2+i\gamma$, $\gamma=\pi/\ln2$. On
$\mathbb R$ let $\mu:=m_1|_{(0,\infty)}+(1+\cos(\gamma\ln|y|))\,m_1|_{(-\infty,0)}$ (density $\le2$, $0\in S$). Then
$\rho_0(dr)=r\cos(\gamma\ln r)\,dr\ne0$, while $H_\mu(0,t)=\operatorname{Re}\int_0^\infty\varphi(r/t)r^{s_*-1}dr
=\operatorname{Re}(t^{s_*}M(s_*))=0$ for every $t>0$. So $H_\mu(x,\cdot)\equiv0$ at a single point does not make $x$ a
symmetric point (for Mattila's $\varphi=\mathbf 1_{[0,1)}$ it does, since then $H_\mu(x,t)=\rho_x((0,t))$). Numerical
confirmation: `code_blindA/mellin_single_point.py` ($|H_\mu(0,t)|\le10^{-29}$ at 30 digits, versus
$\rho_0((0,t))\in\{0.022,0.081,-1.47,-23.6\}$ for $t\in\{0.37,1,2.9,11.3\}$). This is why the case $S=\mathbb R$ of A1
(Prop. 2.4) uses the equations at all points rather than a single-point argument.

---

## 4. A3 — the honeycomb family. Verdict: **VALID**

Setup. $A=\mathbb Z\omega_1+\mathbb Z\omega_2$, $v=(\omega_1+\omega_2)/3=(\tfrac12,\tfrac{\sqrt3}6)$, $|v|=1/\sqrt3$. Since
$3v\in A$, the cosets $C_j:=A+jv$ depend on $j\in\mathbb Z/3$; they are pairwise distinct ($jv\in A$ iff $3\mid j$, since the
$\omega_2$-coordinate of $jv$ is $j/3$). $A^\sharp:=A+\mathbb Zv=C_0\cup C_1\cup C_2$ is a lattice (a subgroup of
$\tfrac13A$). For $x\in C_j$, $y\in C_i$: $2y-x\in C_{2i-j}$ and $x-y\in A+(j-i)v$ ($A$ is a group). Put
$S_w:=\operatorname{supp}\mu_w=\bigcup_{w_j>0}C_j$ (locally finite) and note $\mu_w(\{z\})=w_j$ for $z\in C_j$. Let $R$ be
the rotation by $2\pi/3$ about $0$.

### 4.1 Lemma (rotation invariance about every point of $A^\sharp$)
$R(A)=A$ and $R(C_j)=C_j$ for every $j$. Hence for $z\in A^\sharp$ the rotation $\Theta_z(y):=z+R(y-z)$ maps every coset
$C_i$ onto itself, and $(\Theta_z)_\#\mu_w=\mu_w$ for every $w$.

*Proof.* $R\omega_1=(-\tfrac12,\tfrac{\sqrt3}2)=\omega_2-\omega_1$ and $R\omega_2=(-1,0)=-\omega_1$, so $R(A)\subset A$, and
$R^{-1}=R^2$ gives $R(A)=A$. $Rv=(R\omega_1+R\omega_2)/3=(\omega_2-2\omega_1)/3=v-\omega_1$, so
$R(C_j)=A+jRv=A+jv-j\omega_1=C_j$. For $z\in C_j$: $\Theta_z(C_i)=z+R(C_i-z)=z+R(C_{i-j})=z+C_{i-j}=C_i$. A bijection
preserving each coset preserves $\mu_w$, which gives the same mass $w_i$ to every point of $C_i$. $\square$

### 4.2 Part (1)
Let $\psi$ be bounded Borel with bounded support (real or complex valued), $x\in A^\sharp\supset S_w$, and
$J:=\int(x-y)\psi(|x-y|)\,d\mu_w(y)$ (a finite sum). Since $\Theta_x$ fixes $x$, $x-\Theta_x(y)=R(x-y)$ and
$|x-\Theta_x(y)|=|x-y|$; using $(\Theta_x)_\#\mu_w=\mu_w$,
$$J=\int(x-\Theta_xy)\psi(|x-\Theta_xy|)\,d\mu_w(y)=R\,J .$$
$R-I$ is invertible (eigenvalues $e^{\pm2\pi i/3}\ne1$), so $J=0$. With $\psi=\varphi(\cdot/t)$: $\mu_w$ is $\varphi$-symmetric
for every bounded Borel $\varphi$ with bounded support; with $\psi=\mathbf 1_{[0,r)}$: Mattila-symmetric. $\square$
(A2 is not needed here; numerically, all $330$ coset shell sums with $9r^2\le630$ vanish exactly, see §5.)

### 4.3 Three lemmas
**Lemma 4.3a (core lemma; no discreteness).** Let $\nu=\sum_{e\in E}f(e)\delta_e$ on $\mathbb R^n$ (a sum of non-negative
measures over an arbitrary index set, i.e. $\nu(B)=\sup$ of finite partial sums, a measure by Tonelli for counting
measure), where $2y-x\in E$ and $f(2y-x)=f(x)$ for all $x,y\in E$. Let $P:=\{z:\nu(\{z\})>0\}$. Then for all $x,y\in P$:
$2y-x\in P$ and $\nu(\{2y-x\})=\nu(\{x\})$.

*Proof.* $\nu(\{z\})=f(z)$ if $z\in E$ and $0$ otherwise, so $P=\{e\in E:f(e)>0\}$. For $x,y\in P$: $2y-x\in E$ and
$f(2y-x)=f(x)>0$. $\square$

**Lemma 4.3b.** The atom set $S_w$ of $\mu_w$ (equivalently, of any translate of $\mu_w$) is symmetric about each of its
points with weights preserved [for all $x,y\in S_w$: $2y-x\in S_w$ and $\mu_w(\{2y-x\})=\mu_w(\{x\})$] iff
$w_0=w_1=w_2$ or exactly two $w_j$ vanish.

*Proof.* ($\Leftarrow$) All equal: $S_w=A^\sharp$ is a group and all weights coincide. Only $w_j>0$: $S_w=C_j$ and
$2j-j=j$. ($\Rightarrow$) Let $J_+=\{j:w_j>0\}\neq\emptyset$. If $J_+=\{j,i\}$ with $j\ne i$ and $k$ the third index, then
$j+i+k\equiv0$, so $2j-i\equiv-j-i\equiv k$ (mod 3): for $y\in C_j$, $x\in C_i$, $2y-x\in C_k\not\subset S_w$. If
$|J_+|=3$: $y\in C_0,x\in C_1$ gives $2y-x\in C_2$, so $w_1=w_2$; $y\in C_1,x\in C_0$ gives $2y-x\in C_2$, so $w_0=w_2$.
The property is invariant under translation. $\square$

**Lemma 4.3c.** Let $\nu\ne0$ be a purely atomic measure whose atom set $P$ is locally finite. If
$\nu=\sum_{e\in E}f(e)\mathcal H^k|_{V+e}$ with $V$ a $k$-dimensional linear subspace and $f\ge0$, then $k=0$.

*Proof.* If $k\ge1$ and $f(e)>0$, pick $z\in(V+e)\setminus P$ ($V+e$ is uncountable) and $r>0$ with $B(z,r)\cap P=\emptyset$
($P$ closed). Then $0=\nu(B(z,r))\ge f(e)\mathcal H^k(B(z,r)\cap(V+e))=f(e)\omega_kr^k>0$, a contradiction. So $k\ge1$
forces $f\equiv0$, i.e. $\nu=0$. $\square$

### 4.4 Part (2)
*Exceptional $w$.* If $w_0=w_1=w_2=c>0$: $\mu_w=\sum_{e\in A^\sharp}c\,\delta_e\in\mathcal J_2$ ($k=0$, $V=\{0\}$, $E=A^\sharp$
uniformly discrete with minimal distance $1/\sqrt3$, $E\cap V=\{0\}$, $E$ a group hence point-symmetric, $f\equiv c$,
$f(0)>0$). If only $w_j>0$: $\mu_w$ is the translate by $jv$ of $w_j\sum_{a\in A}\delta_a\in\mathcal J_2$ ($E=A$).

*Otherwise.* Let $\nu$ be any translate of $\mu_w$ (with or without $0\in\operatorname{supp}\nu$) and suppose
$\nu=\sum_{e\in E}f(e)\mathcal H^k|_{V+e}$ with $E$ point-symmetric and $f$ symmetric (uniform discreteness and $E\cap V=\{0\}$
not assumed). Lemma 4.3c gives $k=0$, Lemma 4.3a then says that the atom set of $\nu$ is symmetric about each of its points
with weights preserved, and Lemma 4.3b says $w$ is exceptional — a contradiction. $\square$

*Consequence.* For every admissible $\varphi$ (indeed every bounded Borel $\varphi$ with bounded support) the honeycomb
$\mu_{(1,1,0)}$ is $\varphi$-symmetric by (1), has $0\in A\subset\operatorname{supp}$, and is not in $\mathcal J_2$. So
$Q(2,\varphi)$ fails for every admissible $\varphi$; since $\mu_{(1,1,0)}(B(0,R))\asymp R^2$, it fails even under JNT's power
growth. (Geometrically: each honeycomb vertex has its three nearest neighbours at mutual angles $2\pi/3$, so their sum
is $0$, but the honeycomb is not centrally symmetric about its vertices.)

### 4.5 Part (3)
Let $d\ge3$, $n:=d-2\ge1$, $\mathbb R^d=\mathbb R^2\times\mathbb R^n$, $\pi$ the projection to $\mathbb R^2$, $W:=\ker\pi$,
$\lambda_1:=\sum_{z\in\mathbb Z^n}\delta_z$, $\lambda_2:=\mathcal H^n|_{\mathbb R^n}=m_n$, $\nu_i:=\mu_w\otimes\lambda_i$ (locally finite),
$\operatorname{supp}\nu_i=S_w\times\operatorname{supp}\lambda_i$.

*$\varphi$-symmetry (every $w$, every bounded Borel $\varphi$ with bounded support).* For $x=(x',x'')\in\operatorname{supp}\nu_i$
let $\Theta(y',y''):=(\Theta_{x'}(y'),\,2x''-y'')$. It fixes $x$, has linear part $L=R\oplus(-I_n)$, and
$\Theta_\#\nu_i=(\Theta_{x'})_\#\mu_w\otimes(\sigma_{x''})_\#\lambda_i=\nu_i$ (checked on rectangles; Lemma 4.1, and
$\sigma_{x''}(y'')=2x''-y''$ preserves $\lambda_1$ because $x''\in\mathbb Z^n$, and preserves $m_n$). As in 4.2, $J=LJ$, and
$L-I=(R-I)\oplus(-2I_n)$ is invertible, so $J=0$.

*Discrete case, $w$ non-exceptional.* $\nu_1$ is purely atomic with locally finite atom set $S_w\times\mathbb Z^n$ and
$\nu_1(\{(s,z)\})=\mu_w(\{s\})$. If $\nu_1=\sum f(e)\mathcal H^k|_{V+e}$ with $E$ point-symmetric and $f$ symmetric, Lemma 4.3c
gives $k=0$ and Lemma 4.3a gives the point-symmetry with weights of the atom set; for $x=(x',0)$, $y=(y',0)$ with
$x',y'\in S_w$ this says $2y'-x'\in S_w$ and $\mu_w(\{2y'-x'\})=\mu_w(\{x'\})$, contradicting Lemma 4.3b. (Again neither
uniform discreteness nor $E\cap V=\{0\}$ is used.)

*Non-discrete case, $w$ non-exceptional.* Suppose $\nu_2=\sum_{e\in E}f(e)\mathcal H^k|_{V+e}\in\mathcal J_d$; write
$P_s:=\{s\}\times\mathbb R^n$, so $\operatorname{supp}\nu_2=\bigsqcup_{s\in S_w}P_s$.
1. *$k=n$ and $V=W$.* Some $f(e)>0$ (else $\nu_2=0$). For $z\in V+e$, $\nu_2(B(z,r))\ge f(e)\mathcal H^k(B(z,r)\cap(V+e))>0$,
   so $V+e\subset\operatorname{supp}\nu_2$. $\pi(V+e)$ is a connected subset of the locally finite set $S_w$, hence one
   point $s$; as $0\in V$, $\pi(V)=\{0\}$, so $V\subset W$ and $k\le n$. If $k<n$, then $\nu_2(V+e)=\mu_w(\{s\})\,m_n(V+e)=0$
   ($V+e$ is a proper affine subspace of $P_s\cong\mathbb R^n$), whereas $\nu_2(V+e)\ge f(e)\mathcal H^k(V+e)>0$. So $k=n$, $V=W$,
   and $V+e=P_{\pi(e)}$.
2. *$\pi|_E$ is injective.* $0\in E$ since $E\cap V=\{0\}$. For $y\in E$, $\sigma_y\sigma_0(x)=x+2y$ and
   $\sigma_0\sigma_y(x)=x-2y$ map $E$ into $E$, so $E+2\Lambda\subset E$, where $\Lambda$ is the group generated by $E$. If
   $e,e'\in E$ and $\pi(e)=\pi(e')$, then $2(e-e')\in(0+2\Lambda)\cap W\subset E\cap V=\{0\}$, so $e=e'$.
3. *Reduction to the plane.* For Borel $B\subset\mathbb R^2$: $\nu_2(B\times[0,1]^n)=\mu_w(B)$, and by 1–2 also
   $=\sum_{e\in E:\,\pi(e)\in B}f(e)$. With $E':=\pi(E)$ and $f'(\pi(e)):=f(e)$ (well defined by 2) this says
   $\mu_w=\sum_{e'\in E'}f'(e')\delta_{e'}$; $E'$ is point-symmetric ($\pi$ is linear) and
   $f'(2\pi(y)-\pi(x))=f(2y-x)=f(x)=f'(\pi(x))$. Lemmas 4.3a–b give a contradiction.

Hence for non-exceptional $w$ both $\nu_1,\nu_2\notin\mathcal J_d$; taking $w_0>0$ (e.g. the honeycomb) gives
$0\in\operatorname{supp}\nu_i$, so $Q(d,\varphi)$ fails for every $d\ge2$ and every admissible $\varphi$. $\square$

---

## 5. Numerics (evidence only; scripts in `code_blindA/`)

- `honeycomb_exact.py` (integer arithmetic, coordinates $3\times$ the $(\omega_1,\omega_2)$-coordinates, $9|\cdot|^2=X^2+XY+Y^2$).
  For centres in $C_0,C_1,C_2$ and each coset $C_i$ separately, all $330$ shell sums $\sum_{s\in C_i,|s-x|=r}(s-x)$ with
  $9r^2\le630$ vanish exactly (the box is large enough that these shells are complete: $X^2+XY+Y^2\ge\frac34\max(|X|,|Y|)^2$).
  For $d=3$ and $\mu_w\otimes\sum_{z\in\mathbb Z}\delta_z$ with $w\in\{(1,1,0),(2,5,0),(1,2,3),(1,1,1)\}$, all $136$–$204$
  weighted shell sums with $9r^2\le324$ vanish exactly. The test "atom set symmetric about each of its points with weights
  preserved" (Lemma 4.3b) returns True exactly for $w\in\{(1,1,1),(1,0,0),(0,0,4)\}$ among the eight $w$ tried. A
  floating-point evaluation of $H$ for a smooth admissible $\varphi$ ($\varphi\equiv1$ on $[0,1)$, smooth step to $0$ on
  $[1,1.6)$) on the honeycomb gives $\max|H|=3.9\cdot10^{-13}$ over $x\in\{0,v\}$ and six values of $t$; the negative control
  (coset $C_1$ shifted by $0.03$) gives $0.14$.
- `mellin_single_point.py` (30-digit quadrature): Remark 3.5.

These numerics test only the statements whose proofs are already complete; they are not used in any proof.

---

## 6. Verdicts

| Claim | Verdict | What the proof uses |
|---|---|---|
| A1 | **VALID**, with a wording fix to the $\mathcal J_1$ sentence | first-contact Lemma 2.1, propagation along gaps, mollification plus small-$t$ asymptotics when $S=\mathbb R$; no Titchmarsh, no Fourier, no growth |
| A2 | **VALID** | Titchmarsh / theorem of supports (Hörmander Thm 4.3.3, or the classical $L^1$ form via $G(s)=g([0,s])$) for the first statement; elementary for the equivalences |
| A3 | **VALID** | rotation by $2\pi/3$ about every point of $A^\sharp$; core point-symmetry Lemma 4.3a; for $d\ge3$ the reduction in §4.5 |
| A4 | **VALID** | one farthest point and one large $t$ |

Issues found (none affects the mathematics of A1–A4):
1. **A1, last sentence (wording fix needed).** Since $f$ may vanish, $\mathcal J_1$ contains $0$ and measures such as
   $\sum_{n\ \mathrm{odd}}\delta_n$ ($E=\mathbb Z$, $f=\mathbf 1_{\mathrm{odd}}$) whose support misses $0$. The correct statement
   is $\{\mu\in\mathcal J_1:0\in\operatorname{supp}\mu\}=\{\text{list measures with }0\in S\}$ (proved in §2.6). (Every
   nonzero member of $\mathcal J_1$ is a list measure, but not every list measure is in $\mathcal J_1$: e.g. $\delta_1\notin\mathcal J_1$.)
2. **A2, reading of "locally finite".** The proof uses "every bounded set meets $S$ in finitely many points". Then $S$ is
   closed and equals $\operatorname{supp}\mu$. If "locally finite" were weakened to "discrete" (each point of $S$ isolated
   in $S$), $\operatorname{supp}\mu$ could contain accumulation points outside $S$, and the equivalences would need
   re-examination; I did not pursue this.
3. **Not an error, but a recorded constraint.** In the first statement of A2 the hypothesis "$\rho_x$ vanishes on
   $(0,\varepsilon)$" cannot be dropped for general $\varphi\in\mathfrak F$ (Remark 3.5: $\varphi=\mathbf 1_{[0,1)}+\frac14\mathbf 1_{[0,2)}$
   and an explicit $\mu$ with $H_\mu(0,\cdot)\equiv0$ but $\rho_0\ne0$). It can be dropped for $\varphi=\mathbf 1_{[0,1)}$.
4. **A3, slightly stronger than claimed.** In (2) no translate of a non-exceptional $\mu_w$ is of the stated form, whether
   or not $0$ is in its support, and neither uniform discreteness nor $E\cap V=\{0\}$ is needed. In (3) the
   $\varphi$-symmetry holds for every $w$ and every bounded Borel $\varphi$ with bounded support. For the non-discrete product
   the proof that it is not in $\mathcal J_d$ uses $E\cap V=\{0\}$ (to make $\pi|_E$ injective); for the discrete product it
   does not.

Comparison with the written proof: not performed, because the task forbade reading `constructor_A.md`. The coordinator
should compare §§1–4 with it; in particular, A1 here needs no Titchmarsh-type theorem. If the written A1 proof relies on
§3.3 or on a single-point Mellin argument at non-isolated points, Remark 3.5 shows that the latter would be insufficient
for general $\varphi\in\mathfrak F$.
