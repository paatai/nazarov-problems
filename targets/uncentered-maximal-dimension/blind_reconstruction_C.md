# Blind reconstruction C — uncentered-maximal-dimension (N029), third pass

**Level 1** (statements R1–R5 of `blind_statements_C.md` only). Read: `targets/ROLES.md`, `blind_statements_C.md`, `NOTE.md`,
`AUDIT.md` (it currently ends with "Coordinator's verdict, second pass"), and `paper/uncentered-maximal-dimension/main.tex`
(introduction, §§2–5, §9). Not read: `constructor_C.md`, `code_C/`, `audit_hostile_C.md`, any third-pass audit, or any earlier
constructor, audit or blind file. Apart from the paper's definitions, the proofs below use only textbook facts: polar coordinates,
Tonelli's theorem, Lebesgue's differentiation theorem and the Vitali covering lemma. Each is stated with its hypotheses where it is used.
I could not compare with the written proof because the access rules forbid reading it. That comparison is left to the coordinator.

## Verdict

| | status | extra hypothesis |
|---|---|---|
| R1 (pointwise coverage $\rho_U\ge\kappa_n$) | **proved**, including equality, measurability and $\int\rho_U=\lvert U\rvert$ | none |
| R2 ($C^{\rm cov}_n\le1/\kappa_n<2$) | **proved** | none; in fact it holds for every open set of finite measure, with coverage everywhere on $U$ |
| R3 (level-set inequality, constant $1/\gamma_n(\lambda)$) | **proved** | only the normalization $K=-K$, which the definition $\lambda S=c+\lambda rK$ already presumes |
| R4 (consequences (a), (b)) | **proved** | none |
| R5 (equality configuration) | **proved** | none |

No statement is false, and no counterexample was found. There are minor discrepancies and sharpenings (§7). For instance, $\kappa_n\le\frac12+\frac1{2(n+1)}$
is stronger than the stated $\frac12+\frac1{n+1}$, and $\rho_U$ can equal $+\infty$ at points of $U$.

All five statements rest on one mechanism. Average the maximal admissible bodies centred at every point $c\in U$ against the
weight $dc/|S(c)|$, and bound the resulting density from below by a one-dimensional lemma on rays from the point $y$ (T2 below).

---

## 0. Tools

**Notation.** $K=-K$ is a convex body (compact, convex, with non-empty interior). Then $\|x\|_K=\inf\{s>0:x\in sK\}$ is a norm, and
$c+sK=\{x:\|x-c\|_K\le s\}$. For an open $U\subsetneq\mathbb R^n$ put $\delta_K(c)=\inf\{\|c-z\|_K:z\notin U\}$, defined on all of
$\mathbb R^n$. Then:
- $\delta_K$ is 1-Lipschitz for $\|\cdot\|_K$, because $\|c-z\|_K\le\|c-c'\|_K+\|c'-z\|_K$ and the roles of $c,c'$ can be swapped since the norm is symmetric;
- $\delta_K>0$ exactly on $U$;
- the infimum is attained, because $\mathbb R^n\setminus U$ is closed and non-empty and the norm is continuous and coercive. So there is $z_c\notin U$ with $\|c-z_c\|_K=\delta_K(c)$.

For $K=[-1,1]^n$ we have $\delta_K=\delta=\operatorname{dist}_\infty(\cdot,\mathbb R^n\setminus U)$ and $c+\delta(c)K=B(c)$.

**(T1) Polar coordinates for a norm.** For every Borel $F\ge0$ on $\mathbb R^n$,
$$\int_{\mathbb R^n}F=\int_{S^{n-1}}\|\omega\|_K^{-n}\Big(\int_0^\infty F(r\theta_\omega)\,r^{n-1}\,dr\Big)d\sigma(\omega),\qquad
\theta_\omega=\frac{\omega}{\|\omega\|_K},\qquad\int_{S^{n-1}}\|\omega\|_K^{-n}\,d\sigma(\omega)=n|K|.$$
*Proof.* Euclidean polar coordinates (Folland, *Real Analysis*, Thm. 2.49, for Borel $F\ge0$) give
$\int F=\int_{S^{n-1}}\int_0^\infty F(s\omega)s^{n-1}\,ds\,d\sigma(\omega)$. For fixed $\omega$, substitute $s=r/\|\omega\|_K$. Taking $F=1_K$,
for which $F(r\theta_\omega)=1[r\le1]$, gives the total mass. $\square$

**(T2) Ray lemma.** Let $n\ge1$ and $\lambda\in(0,1]$. Let $g:[0,\infty)\to[0,\infty)$ satisfy $|g(s)-g(s')|\le|s-s'|$ and $g(0)=d>0$.
Put $A_\lambda=\{s>0:\lambda s\le g(s)\}$; note that $g>0$ on $A_\lambda$. Then
$$I_\lambda(g):=\int_{A_\lambda}g(s)^{-n}s^{n-1}\,ds\ \ge\ c_n(\lambda):=\int_0^1t^{n-1}(1+\lambda-t)^{-n}\,dt .$$
For $\lambda=1$, equality holds if and only if $g(s)=d-s$ on $[0,d/2]$ and $g(s)<s$ for all $s>d/2$.

*Proof.* Let $R=\inf\{s\ge0:g(s)<\lambda s\}\in(0,\infty]$. Here $R>0$ because $g(0)>0$ and $g$ is continuous.
- If $R=\infty$, then $\lambda s\le g(s)\le d+s$ for all $s$, so $I_\lambda\ge\int_0^\infty(d+s)^{-n}s^{n-1}ds=\infty$, since the integrand is at least $2^{-n}/s$ for $s\ge d$.
- If $R<\infty$, then $g(R)=\lambda R$. Indeed, $g\ge\lambda s$ on $[0,R)$ gives $g(R)\ge\lambda R$, and points $s_k\downarrow R$ with $g(s_k)<\lambda s_k$ give $g(R)\le\lambda R$. Hence $(0,R]\subset A_\lambda$, and the Lipschitz bound taken from the right endpoint gives $g(s)\le g(R)+(R-s)=(1+\lambda)R-s$ on $[0,R]$. Therefore
$$I_\lambda(g)\ge\int_0^R\big((1+\lambda)R-s\big)^{-n}s^{n-1}\,ds=\int_0^1(1+\lambda-t)^{-n}t^{n-1}\,dt\qquad(s=Rt).$$

The only discarded parts are $A_\lambda\setminus(0,R]$, which contributes a non-negative amount, and the slack in $g\le(1+\lambda)R-s$.

For $\lambda=1$, the function $g(s)-s$ is non-increasing, since $g(s')-s'\le g(s)+(s'-s)-s'$ for $s<s'$. So $A_1=(0,R]$ exactly. Equality then
forces $g(s)=2R-s$ on $[0,R]$: a strict inequality at one point holds on an interval, by continuity, and makes the integral strictly larger. At $s=0$
this reads $R=d/2$; since $R$ is the first crossing, $g(s)<s$ for $s>d/2$. Conversely, under these two conditions $A_1=(0,d/2]$ and $I_1(g)=\int_0^{d/2}(d-s)^{-n}s^{n-1}ds=c_n(1)$. $\square$

**(T3) Constants.** Substitute $v=\lambda t/(1+\lambda-t)$, which is increasing from $0$ to $1$. Then $t=\frac{(1+\lambda)v}{\lambda+v}$,
$1+\lambda-t=\frac{\lambda(1+\lambda)}{\lambda+v}$ and $dt=\frac{\lambda(1+\lambda)}{(\lambda+v)^2}dv$. So $\lambda^nt^{n-1}(1+\lambda-t)^{-n}dt=\frac{\lambda v^{n-1}}{\lambda+v}dv$, and
$$\gamma_n(\lambda)=n\lambda^nc_n(\lambda)=\int_0^1\frac{\lambda\,n v^{n-1}}{\lambda+v}\,dv .$$
Consequences:
- $\gamma_n(1)=\kappa_n$, so $c_n(1)=\kappa_n/n$.
- Since $\frac{\lambda}{1+\lambda}<\frac{\lambda}{\lambda+v}<1$ for $0<v<1$, we get $\frac{\lambda}{1+\lambda}<\gamma_n(\lambda)<1$ for every $n\ge1$ and $\lambda\in(0,1]$.
- For $\lambda=1$, convexity of $\frac1{1+u}$ gives $\frac1{1+u}\le1-\frac u2$ on $[0,1]$. Hence $\frac12<\kappa_n\le1-\frac n{2(n+1)}=\frac12+\frac1{2(n+1)}$, which is stronger than the stated $\frac12+\frac1{n+1}$.
- Polynomial division gives $\kappa_1=\log2$, $\kappa_2=2-2\log2$ and $\kappa_3=3\log2-\frac32$. So $1/\kappa_2=1.62944\ldots$ and $1/\kappa_3=1.72580\ldots$.

---

## 1. R1 — proved

Let $U\subsetneq\mathbb R^n$ be open; boundedness and finiteness of $|U|$ are not used. Here $\delta=\delta_K$ for $K=[-1,1]^n$, so $|K|=2^n$ and $|B(c)|=(2\delta(c))^n$.

**Measurability.** Put $\Phi(c,y)=1_U(c)\,1[|y-c|_\infty\le\delta(c)]\,(2\delta(c))^{-n}$, with $\Phi=0$ for $c\notin U$. This is a Borel function on
$\mathbb R^n\times\mathbb R^n$: the set $\{(c,y):|y-c|_\infty\le\delta(c)\}$ is closed because $\delta$ is continuous, $U$ is open, and
$1_U(2\delta)^{-n}$ is continuous on $U$. Hence $(c,y)\mapsto1_{B(c)}(y)$, restricted to $c\in U$, is Borel, and
$\rho_U(y)=\int\Phi(c,y)\,dc\in[0,\infty]$ is a Borel function of $y$ by Tonelli's theorem (Lebesgue measure is $\sigma$-finite and $\Phi\ge0$).

**Mass identity.** By Tonelli, $\int_{\mathbb R^n}\rho_U=\int_U|B(c)|^{-1}\big(\int1_{B(c)}\big)dc=|U|$, including the case $|U|=\infty$. Moreover
$\operatorname{int}B(c)=c+(-\delta(c),\delta(c))^n\subset U$, so $B(c)\subset\overline U$ and $\rho_U=0$ off $\overline U$. Thus
$\int_U\rho_U=|U|-\int_{\partial U}\rho_U$, which equals $|U|$ when $|\partial U|=0$, for example when $U=\operatorname{int}V$ for a voxel set $V$.

**Lower bound.** Fix $y\in U$ and put $d=\delta(y)>0$. Apply (T1) with $K=[-1,1]^n$ to $F(x)=\Phi(y+x,y)$. For $|\theta|_\infty=1$ put
$g_\theta(r)=\delta(y+r\theta)$. This function is 1-Lipschitz in $r$ because $|\theta|_\infty=1$, and $g_\theta(0)=d$. For $r>0$ we have
$|(y+r\theta)-y|_\infty=r$. Also, $r\le g_\theta(r)$ forces $g_\theta(r)>0$, that is $y+r\theta\in U$. Hence
$F(r\theta)=1[r\le g_\theta(r)]\,(2g_\theta(r))^{-n}$, and (T1), (T2) and (T3) give
$$\rho_U(y)=\int_{S^{n-1}}|\omega|_\infty^{-n}\,2^{-n}I_1(g_{\theta_\omega})\,d\sigma(\omega)\ \ge\ n2^n\cdot2^{-n}\cdot\frac{\kappa_n}n=\kappa_n .\qquad\square$$

**Equality.** For $U=y+(-a,a)^n$ we have $\delta(c)=a-|c-y|_\infty$ on $U$ and $0$ outside, so $d=a$ and $g_\theta(r)=(a-r)_+$ for every $\theta$.
This satisfies the equality condition of (T2): $g(s)=d-s$ on $[0,d/2]$, and $g(s)=(a-s)_+<s$ for $s>d/2$. Hence $\rho_U(y)=\kappa_n$.

**Equality criterion (used in R5).** Since $\rho_U(y)-\kappa_n=\int|\omega|^{-n}_\infty2^{-n}\big(I_1(g_{\theta_\omega})-\kappa_n/n\big)d\sigma$ with a
non-negative integrand, $\rho_U(y)=\kappa_n$ if and only if $\sigma$-almost every ray profile satisfies the equality condition of (T2). In particular,
it suffices that

- (E1) $\delta(c)=d-|c-y|_\infty$ whenever $|c-y|_\infty\le d/2$, and
- (E2) $\delta(c)<|c-y|_\infty$ whenever $|c-y|_\infty>d/2$.

**Remarks.** (i) $\rho_U(y)=+\infty$ is possible. For a half-space $\{x_1>0\}$, the directions on the face $\theta_1=1$ have $g_\theta(r)=y_1+r\ge r$,
so $R=\infty$ on a set of directions of positive measure, and $\rho_U\equiv\infty$ (consistent with $|U|=\infty$). If $|U|<\infty$, then $\rho_U<\infty$ a.e.
(ii) If $|U|<\infty$, then $\rho_U$ is upper semicontinuous on $U$. Take $y'$ with $|y'-y|_\infty\le d/4$. The integrand $\Phi(\cdot,y')$ vanishes unless
$\delta(c)\ge\delta(y')/2\ge3d/8$, because $|y'-c|_\infty\le\delta(c)$ and $\delta(c)\ge\delta(y')-|c-y'|_\infty$. So $\Phi(\cdot,y')\le(3d/4)^{-n}1_U$, which
is integrable. Since $y'\mapsto1[|y'-c|_\infty\le\delta(c)]$ is upper semicontinuous, reverse Fatou gives $\limsup_{y'\to y}\rho_U(y')\le\rho_U(y)$.

---

## 2. R2 — proved

**Claim (stronger).** Let $U\subsetneq\mathbb R^n$ be open with $|U|<\infty$, and let $\eta>0$. There are countably many closed cubes $Q_P\not\subset U$ and weights
$\lambda_P>0$ with $\sum_P\lambda_P1_{Q_P}\ge1$ at every point of $U$ and $\sum_P\lambda_P|Q_P|\le(\kappa_n^{-1}+\eta)|U|$.

**Application to voxel sets.** For a voxel set $V$, take $U=\operatorname{int}V$. Then $|V\setminus U|=|\partial V|=0$, since $\partial V$ lies in finitely many faces, and
$|U|=|V|$. So the family is a $(\kappa_n^{-1}+\eta)$-cover of $V$ in the sense of the statement: closed cubes, not contained in $\operatorname{int}V$, finitely or countably
many. Hence every voxel set satisfies (FPL$_{1/\kappa_n}$), so $C^{\rm cov}_n\le1/\kappa_n$. By (T3) this is less than $2$ for every $n$, and it gives
$C^{\rm cov}_2\le1.6294\ldots$ and $C^{\rm cov}_3\le1.7258\ldots$. The empty voxel set is trivial.

**Proof.** Choose $\epsilon\in(0,1)$ with $(1+\tfrac32\epsilon)^n\le1+\eta\kappa_n$.

*Partition.* Let $\mathcal G$ be the set of half-open dyadic cubes $P=2^{-k}(z+[0,1)^n)$, with $k\in\mathbb Z$ and $z\in\mathbb Z^n$, of side $h_P$ satisfying
$h_P\le\epsilon\inf_P\delta$.
- If $P\in\mathcal G$, then $\delta\ge h_P/\epsilon>0$ on $P$, so $P\subset U$.
- If $y\in U$, the dyadic cubes containing $y$ form a chain. The small ones lie in $\mathcal G$, because $\inf_P\delta\ge\delta(y)-h_P$. Those in $\mathcal G$ have $h_P\le\epsilon\delta(y)$, so the chain has a largest element in $\mathcal G$, and that element is maximal in $\mathcal G$.

Distinct maximal cubes are disjoint, since dyadic cubes are nested or disjoint. So the maximal cubes form a countable partition $\mathcal P$ of $U$.

*Cubes and weights.* For $P\in\mathcal P$ with centre $c_P\in P$, put
$$Q_P=c_P+[-(\delta(c_P)+h_P),\ \delta(c_P)+h_P]^n,\qquad\lambda_P=\frac1{\kappa_n}\int_P\frac{dc}{(2\delta(c))^n}\in(0,\infty).$$
The weight is finite because $\delta\ge h_P/\epsilon$ on $P$. For $c\in P$ we have $|c-c_P|_\infty\le h_P/2$ and $\delta(c_P)\le\delta(c)+h_P/2$. Hence:
1. $B(c)\subset Q_P$, because $|x-c_P|_\infty\le\delta(c)+h_P/2\le\delta(c_P)+h_P$ for $x\in B(c)$.
2. $|Q_P|\le(2(\delta(c)+\tfrac32h_P))^n\le(1+\tfrac32\epsilon)^n|B(c)|$, using $h_P\le\epsilon\delta(c)$.
3. $Q_P\supset B(c_P)\ni z_{c_P}\notin U$, so $Q_P\not\subset U$.

*Coverage.* For every $y\in U$, (1) and R1 give
$$\sum_P\lambda_P1_{Q_P}(y)\ge\frac1{\kappa_n}\sum_P\int_P\frac{1_{B(c)}(y)}{|B(c)|}dc=\frac{\rho_U(y)}{\kappa_n}\ge1 .$$

*Mass.* By (2), $\sum_P\lambda_P|Q_P|\le\frac{(1+\frac32\epsilon)^n}{\kappa_n}\sum_P|P|=\frac{(1+\frac32\epsilon)^n}{\kappa_n}|U|\le(\kappa_n^{-1}+\eta)|U|$. $\square$

*Remark.* Without discretization, the measure $\mu=(\kappa_n|B(c)|)^{-1}dc$, pushed forward to the space of cubes, is an exact measure-valued cover with mass
$|U|/\kappa_n$, that is with $\eta=0$, in the sense of the paper's weak-duality lemma.

---

## 3. R3 — proved

Let $K=-K$ be a convex body, $\lambda\in(0,1]$, $t>0$ and $0\le f\in L^1_{\rm loc}$, with $U=\{M_\lambda f>t\}$ of finite measure. If $U=\emptyset$
there is nothing to prove. Otherwise $U\ne\mathbb R^n$ because $|U|<\infty$. Write $\delta_K$ as in §0.

1. **$U$ is open; this uses $\lambda>0$.** Let $M_\lambda f(x)>t$, witnessed by $S=c+rK$ with $x\in c+\lambda rK$ and $\langle f\rangle_S>t$. For
$r'>r$ close to $r$, the body $S'=c+r'K$ has $\langle f\rangle_{S'}\ge(r/r')^n\langle f\rangle_S>t$. By the triangle inequality for $\|\cdot\|_K$,
$\lambda S'=c+\lambda r'K$ contains the $\|\cdot\|_K$-ball of radius $\lambda(r'-r)>0$ around $x$. So a neighbourhood of $x$ lies in $U$. In particular $M_\lambda f$ is lower semicontinuous, hence Borel.
2. **Admissible bodies.** For $c\in U$ put $S(c)=c+\lambda^{-1}\delta_K(c)K\in\mathcal K$. Then $\lambda S(c)=c+\delta_K(c)K\ni z_c$ with $z_c\notin U$.
So $\langle f\rangle_{S(c)}\le M_\lambda f(z_c)\le t$ by the definition of $M_\lambda$.
3. **Pointwise density.** Let $\rho(y)=\int_U1_{S(c)}(y)\,|S(c)|^{-1}dc$; measurability is as in R1. Fix $y\in U$ and write $c=y+r\theta$ with $\|\theta\|_K=1$
and $g(r)=\delta_K(y+r\theta)$, which is 1-Lipschitz with $g(0)=\delta_K(y)>0$. By central symmetry, $y\in S(c)$ if and only if
$\|c-y\|_K\le\delta_K(c)/\lambda$, that is $\lambda r\le g(r)$; for $r>0$ this forces $g(r)>0$, that is $c\in U$. Also $|S(c)|=\lambda^{-n}g(r)^n|K|$.
By (T1), (T2) and (T3),
$$\rho(y)=\int_{S^{n-1}}\|\omega\|_K^{-n}\frac{\lambda^n}{|K|}I_\lambda(g_{\theta_\omega})\,d\sigma(\omega)\ge n|K|\cdot\frac{\lambda^n}{|K|}\,c_n(\lambda)=\gamma_n(\lambda).$$
4. **Integration.** By Tonelli and step 2,
$$\gamma_n(\lambda)\int_Uf\le\int_Uf\rho\le\int_{\mathbb R^n}f\rho=\int_U\langle f\rangle_{S(c)}\,dc\le t|U|<\infty .$$
Hence $\int_Uf\le t|U|/\gamma_n(\lambda)$. The inequality $\gamma_n(\lambda)>\lambda/(1+\lambda)$ is (T3). $\square$

On the hypotheses: central symmetry is used in steps 1 and 3, through the triangle inequality and $\|y-c\|_K=\|c-y\|_K$; $\lambda>0$ is used in step 1 and in $\gamma_n(\lambda)>0$.
The proof uses no covering lemma.

---

## 4. R4 — proved

Let $K=-K$, $\lambda\in(0,1]$, $1<p<\infty$ and $\gamma=\gamma_n(\lambda)\in(0,1)$.

**Preliminaries.**
- *Lebesgue points.* For $0\le f\in L^1_{\rm loc}$ we have $M_\lambda f\ge f$ a.e. The body $x+rK$ has centre $x$, so it is admissible at $x$. With $B(0,a)\subset K\subset B(0,b)$, the sets $x+(r/b)K$ "shrink nicely" to $x$: they lie in $B(x,r)$ and have measure at least $(a/b)^n|B(x,r)|$. So by Lebesgue's differentiation theorem (Folland, Thm. 3.21) $\langle f\rangle_{x+rK}\to f(x)$ at every Lebesgue point.
- *Finite level sets.* For $f\in L^p$ and $t>0$, $|\{M_\lambda f>t\}|<\infty$. If $x\in c+rK$, then $c+rK\subset x+2rK$, so $M_\lambda f\le M_1f\le2^nM^cf$, where $M^cf(x)=\sup_r\langle f\rangle_{x+rK}$. The operator $M^c$ is of weak type $(1,1)$ with constant $3^n$, by the Vitali covering lemma for balls of the norm $\|\cdot\|_K$ (the proof of Folland Thm. 3.17 applies verbatim). Then $M_1f\le M_1(f1_{\{f>t/2\}})+t/2$ and $\|f1_{\{f>t/2\}}\|_1\le(t/2)^{1-p}\|f\|_p^p$ give $|\{M_\lambda f>t\}|\le6^n\cdot\frac{2}{t}(t/2)^{1-p}\|f\|_p^p$.

**(a)** Let $0\le f\in L^p$. For every $t>0$, R3 applies and gives $\int_{\{M_\lambda f>t\}}f\le\gamma^{-1}t|\{M_\lambda f>t\}|$. By the layer-cake formula and
Tonelli (the set $\{(x,t):M_\lambda f(x)>t\}$ is Borel),
$$\|M_\lambda f\|_p^p=p\int_0^\infty t^{p-1}|\{M_\lambda f>t\}|\,dt\ge p\gamma\int_0^\infty t^{p-2}\!\!\int_{\{M_\lambda f>t\}}\!f\,dx\,dt=\frac{p\gamma}{p-1}\int f(M_\lambda f)^{p-1}\ge\frac{p\gamma}{p-1}\|f\|_p^p ,$$
where the last step uses $M_\lambda f\ge f$ a.e. For $\lambda=1$ we have $\gamma=\kappa_n>\frac12$, so $\|M_1f\|_p\ge(\frac{p}{2(p-1)})^{1/p}\|f\|_p$.
The constant exceeds $1$ exactly when $p<2$ and depends on neither $n$ nor $K$; cubes and Euclidean balls are particular cases. More generally,
$c_K(n,p,\lambda)\ge\gamma\frac p{p-1}>1$ whenever $p<\frac1{1-\gamma}$, in particular for $1<p<1+\lambda$, uniformly in $n$ and $K$.

**(b)** Let $0<|E|<\infty$, $0<t<1$ and $U_t=\{M_\lambda1_E>t\}$. If $|U_t|=\infty$ there is nothing to prove; in fact $|U_t|<\infty$ by the weak type.
Almost every $x\in E$ is a density point, so $M_\lambda1_E(x)=1>t$; hence $|E\setminus U_t|=0$. R3 with $f=1_E$ gives $|E|=|E\cap U_t|\le t|U_t|/\gamma$,
that is $|U_t|\ge\gamma|E|/t$. Also $|U_t|\ge|E|$, and $U_t=\emptyset$ for $t\ge1$ because $M_\lambda1_E\le1$. With $\gamma<1$,
$$\|M_\lambda1_E\|_p^p=\int_0^1pt^{p-1}|U_t|\,dt\ge|E|\Big(\int_0^\gamma p\gamma t^{p-2}dt+\int_\gamma^1pt^{p-1}dt\Big)=|E|\Big(\frac{p\gamma^p}{p-1}+1-\gamma^p\Big)=\Big(1+\frac{\gamma^p}{p-1}\Big)|E| .\qquad\square$$

---

## 5. R5 — proved

Let $V$ be the union of the closed unit cells of $[0,L]^n$ other than the $2n$ cells $H_{i,\pm}$, and put $U=\operatorname{int}V$, $d=r-\frac12$.

**Complement.** I claim $U=(0,L)^n\setminus\bigcup_{i,\pm}H_{i,\pm}$.
- ($\supseteq$) A point of the right-hand side has a neighbourhood inside $(0,L)^n$ that misses the finitely many closed $H$. Each point of that neighbourhood lies in a closed cell of $[0,L]^n$ which is not an $H$, hence in $V$.
- ($\subseteq$) Points of $H_{i,\pm}$ are limits of points of the open cell $\operatorname{int}H_{i,\pm}$, which meets no other closed lattice cell and so misses $V$.

Hence $\mathbb R^n\setminus U=(\mathbb R^n\setminus(0,L)^n)\cup\bigcup H_{i,\pm}$, and for a box $H=\prod_jI_j$ we have $\operatorname{dist}_\infty(c,H)=\max_j\operatorname{dist}(c_j,I_j)$.

**$\delta(y)=d$.** In coordinate $i$, $\operatorname{dist}(m+\frac12,[m+r,m+r+1])=\operatorname{dist}(m+\frac12,[m-r,m-r+1])=r-\frac12$, and the other coordinates
contribute $0$. So $\operatorname{dist}_\infty(y,H_{i,\pm})=d$. The outer boundary is at distance $m+\frac12\ge r+\frac12>d$. Hence $d>0$ (as $r\ge1$) and
$\delta(y)=d$. The conditions $m\ge r\ge1$ also place every $H_{i,\pm}$ inside $[0,L]^n$.

Now let $s=|c-y|_\infty$. Choose $i$ with $|c_i-y_i|=s$; by symmetry assume $c_i=y_i+s$ and use $H_{i,+}$ (otherwise use $H_{i,-}$). For $j\ne i$,
$|c_j-y_j|\le s$, so $\operatorname{dist}(c_j,[m,m+1])\le\max(0,s-\frac12)$.

- **(E1), $s\le d/2$.** Here $c_i=m+\frac12+s<m+r$, so $\operatorname{dist}(c_i,[m+r,m+r+1])=d-s$. Also $\max(0,s-\frac12)\le d-s$, because $d-s\ge d/2>0$ and $2s\le d<r=d+\frac12$. Hence $\delta(c)\le\operatorname{dist}_\infty(c,H_{i,+})=d-s$. The Lipschitz bound gives $\delta(c)\ge\delta(y)-s=d-s$. So $\delta(c)=d-s$.
- **(E2), $s>d/2$.** The $i$-th coordinate distance is $d-s<s$ if $c_i\le m+r$; it is $0$ if $c_i\in[m+r,m+r+1]$; and it is $s-r-\frac12<s$ if $c_i>m+r+1$. The other coordinates contribute at most $\max(0,s-\frac12)<s$. So $\delta(c)\le\operatorname{dist}_\infty(c,H_{i,+})<s$.

Since (E1) and (E2) hold for every $c$, every ray profile from $y$ satisfies the equality condition of (T2), and $\rho_U(y)=\kappa_n$ exactly by the
criterion in §1. $\square$

**What R5 shows.** By §1 remark (ii), $\rho_U<\kappa$ on a neighbourhood of $y$ for every $\kappa>\kappa_n$. So for these voxel sets, of every size, the
uniform family $\{(B(c),dc/(\kappa|B(c)|))\}$ covers $V$ only if $\kappa\le\kappa_n$. The constant $1/\kappa_n$ is therefore the best that this kernel gives. It is
**not** a lower bound for $C^{\rm cov}_n$ (other weights or cubes may do better). The only known lower bound remains $1+1.454\cdot10^{-5}$.

---

## 6. Numerics (evidence only; single-threaded, at most two concurrent runs, each under 1 minute)

Scripts and outputs are in `code_blind_C/`.
- `constants_and_ray_lemma.py` (`.txt`):
  - The closed forms of $\kappa_1,\kappa_2,\kappa_3$ agree to $10^{-30}$.
  - $\frac12<\kappa_n\le\frac12+\frac1{2(n+1)}$ holds for $n\le30$ and $n\in\{50,100,200,1000\}$; $1/\kappa_n$ is $1.6294$, $1.7258$, $1.9052$ and $1.9990$ for $n=2,3,10,1000$.
  - The definition of $\gamma_n(\lambda)$ and the substituted form agree to $2.4\cdot10^{-31}$ on a grid with $n\le30$; on that grid $\gamma_n(\lambda)>\lambda/(1+\lambda)$ and $\gamma_n(1)=\kappa_n$.
  - Ray lemma: 400 random 1-Lipschitz piecewise-linear profiles for each of 15 pairs $(n,\lambda)$, with $n\le10$ and $\lambda\ge0.05$, integrated exactly on each linear piece. The minimum of $I_\lambda/c_n(\lambda)$ is $1.000000000$ (equality is attained by profiles with initial slope $-1$), and the extremal profile gives $1$ to $10^{-12}$.
  - A first trapezoid-grid version showed ratios down to $0.9989$. That was a discretization artifact at the jump of the indicator, where the integrand is sharply peaked, and it disappeared with exact piecewise integration.
- `rho_rays.py` (`.txt`): $\rho_U(y)$ computed by $\ell^\infty$ polar coordinates, using Gauss–Legendre quadrature over face points and radii, and bisection for the root of $g(r)=r$.
  - The centre of an open cube, and the R5 configurations with $n=2$, $(r,m)\in\{(1,1),(1,3),(2,2),(3,5)\}$ and $n=3$, $(r,m)\in\{(1,1),(2,3)\}$, give $\rho=\kappa_n$ to $10^{-16}$.
  - Random points in three planar voxel sets with holes give $\min\rho/\kappa_2=1.036$; random points in two spatial ones give $\min\rho/\kappa_3=1.156$.
  - On the unit square, $\int\rho\approx0.973$ on a $24\times24$ midpoint grid; the exact value is $1$, and the grid under-samples the logarithmic singularity at the boundary.
- `cover_2d.py` (`.txt`): the discretized cover of §2 for $[0,8]^2$ minus three cells, with $\epsilon=0.1$ and smallest side $2^{-9}$ (454,336 squares).
  - The mass is $1.851|V|$, below the bound $(1+0.15)^2/\kappa_2=2.155$ (and $1/\kappa_2=1.629$ is the limit as $\epsilon\to0$).
  - The coverage at 1500 random points with $\delta\ge0.15$ is at least $1.172$.

---

## 7. Discrepancies, extra hypotheses, remarks

1. **No statement is false, and no extra hypothesis is needed.** R3 and R4 presuppose $K=-K$. This is a normalization: if $K$ is symmetric about $a\ne0$, then "$\lambda S=c+\lambda rK$" is not the concentric homothety, and one should replace $K$ by $K-a$, which leaves $\mathcal K$ unchanged.
2. **Setting line, upper bound on $\kappa_n$.** $\kappa_n\le\frac12+\frac1{n+1}$ is true but weak; in fact $\kappa_n\le\frac12+\frac1{2(n+1)}$, and $\kappa_n=\frac12+\frac1{4n}+O(n^{-2})$.
3. **R1: $\rho_U(y)=+\infty$ is possible.** This happens at every point of a half-space. $\rho_U$ vanishes off $\overline U$; $\int_{\mathbb R^n}\rho_U=|U|$ always, while $\int_U\rho_U=|U|$ requires $|\partial U|=0$ (true for voxel interiors). When $|U|<\infty$, $\rho_U$ is upper semicontinuous on $U$.
4. **R2 is more general than stated.** It needs no voxel or lattice structure: every open $U$ of finite measure has, for every $\eta>0$, a countable weighted cover by closed cubes not contained in $U$, covering every point of $U$, with mass at most $(\kappa_n^{-1}+\eta)|U|$. With measure-valued covers it holds with $\eta=0$. This improves Theorem D of the paper ($2^{n/2}$) and answers its Problem 1 / Open problem 1 positively: $C^{\rm cov}_n$ is bounded independently of $n$, and $C^{\rm cov}_n<2$.
5. **R3 with $\lambda=1$ and $K$ a cube** recovers, without (FPL), the conclusion of Theorem B(i) with $C=1/\kappa_n$, for every locally integrable $f$ with $|\{Mf>t\}|<\infty$. This is consistent with the counterexamples of Theorem C: the constant $1/\kappa_2=1.63$ lies above $1+1.45\cdot10^{-5}$, and $\kappa_2/t$ lies below $1/t$.
6. **R4 is consistent with known bounds.** For balls with $n\ge3$ and $p>n/(n-2)$, the lower bound of R4(a) is $\gamma_n(\lambda)\frac p{p-1}\le\frac{\lambda n}{n-1}\cdot\frac n2\le n\lambda$. By Bernoulli's inequality and $p(n-2)>n$, this is below $(1+(n-2)\lambda)^p\le\kappa^{\rm G}_n(\lambda)^p$, the paper's upper bound for $c_{\rm ball}(n,p,\lambda)$ from Theorem G(b); here $\kappa^{\rm G}_n$ is the paper's $\kappa_n(\lambda)$, a different function from the $\kappa_n$ here. For cubes, $\kappa_n\frac p{p-1}\le c_{\rm cube}(n,p)\le\frac p{p-1}$.
7. **What I could not do.** I could not compare with the constructor's written proof, by the access rules. Nothing in R1–R5 was left unreconstructed.
