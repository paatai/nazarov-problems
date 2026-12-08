# Blind reconstruction A — target phi-symmetric-measures (level 1: statements only)

Curated by Paata Ivanisvili. Role: blind reconstructor A (protocol `targets/ROLES.md`). **Level 1**: I received only the
hypotheses and the claimed conclusions A1–A4 (task message), plus `NOTE.md` §§1–3 and the source TeX
(`data/src/P110/main.tex`, §4, l. 828–842, definitions checked verbatim). I did not read `constructor_A.md`,
`audit_hostile.md`, `AUDIT.md`, any other reconstruction, any `code_*` folder other than my own `code_blindA/`,
PROGRESS/STATE/REPORT, or problems entries. Consequently I could not "compare with the written proof"; the verdicts rest
on the independent proofs written below.

Status: work in progress (saved incrementally).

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
decomposition on $(0,R]$, $\alpha,\beta$ finite) has $\alpha=\beta$ on the $\pi$-system $\{(0,r):0<r<R\}$, which generates
the Borel sets of $(0,R)$, so $\alpha=\beta$ there by Dynkin's $\pi$–$\lambda$ theorem; hence $\rho_x=0$. The converse is
trivial. Thus $x\in\operatorname{Sym}(\mu)\iff\rho_x=0$, and $\mu$ is Mattila-symmetric iff $\rho_x=0$ for all $x\in S$.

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
