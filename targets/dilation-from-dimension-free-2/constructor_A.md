Curated by Paata Ivanisvili

# N104: from the dimension-free dilation inequality to the sharp one in a fixed dimension: which property of the core decides

Problem: N104 (Bobkov--Nazarov 2007, §1, pp. 54--55: "Although it is not clear whether one can go in the opposit direction, the difference between (1.1) and (1.3) seems to be very similar to that between the Brunn--Minkowski inequality and its log-concave variant"). Role: constructor A, second target on N104. Started 02:14 PT, 22 December 2026; finishing time at the end.

**Status: PROVED (constructor's claim; not yet audited).** Let (LC) be the dimension-free inequality $\nu(A)\ge\nu(A_\delta)^\delta$ for all log-concave measures $\nu$ in all dimensions. Since (1.3) is itself a theorem, the question whether it can be derived from (LC) has a content only if one says what may be used about the operation $A\mapsto A_\delta$. We prove that one property decides, the *extension property* (E): points of the core of a set in an interval stay in the core if the interval and the set are prolonged beyond a core point from which on everything belongs to the set (precise form in `blind_statements_A.md`).

**A. Without (E): no.**
1. If about a set $D\subset A$ (in the role of $A_\delta$) one knows only that $\nu(A)\ge\nu(D)^\delta$ for *every* log-concave probability measure $\nu$ on $K$, then the best lower bound for the volume of $A$ is $|A|\ge|D|^\delta|K|^{1-\delta}$, that is (1.1) itself, in *every* dimension $n$. For every convex body $K$ there are such sets with $|D|>0$ and $|A|/|K|$ as small as we wish, while (1.3) would give $|A|\ge(1-\delta)^n|K|$.
2. There is an operation $A\mapsto A^\sharp$, with $A_\delta\subset A^\sharp\subset A$, that has the other formal properties of $A\mapsto A_\delta$ (affine invariance, monotonicity, restriction to convex subsets, liftings to arbitrary dimension) and satisfies (LC) for all log-concave measures in all dimensions, but for which again nothing better than (1.1) holds in any dimension.

So no argument can give (1.3) if it uses about $A\mapsto A_\delta$ only (LC) and the properties in 2. It may apply (LC) to other sets, in any dimension and for any log-concave measures, and combine the inequalities in any way, linear or not; but it may use only the properties in 2 to show that a point belongs to the core of such a set.

**B. With (E): yes.**

3. The inequality (1.1) for intervals, the formal properties and (E) give back the definition of $A_\delta$ (Proposition 3), hence (1.3) in all dimensions (Corollary 5).
4. For $n=1$ there is a direct derivation of (1.3) from (1.1) and (E) in a few lines, by a change of scale (Proposition 6). For $n\ge2$ we know no direct derivation; Corollary 5 goes through the definition of $A_\delta$ and the known proof of (1.3).

A plain "no" to the question would therefore be wrong, and a plain "yes" as well.

## 1. Claims (self-contained)

The definitions and the statements are those of `blind_statements_A.md`: **Theorem 1** (a), (b); **Theorem 2**, 1--7; **Proposition 3**; **Corollary 5**; **Proposition 6**. In short:

> **Theorem 1.** Let $\delta\in(0,1)$, $n\ge1$. (a) For all $u\in(0,1)$, $\varepsilon>0$ there are Borel sets $D\subset A\subset(0,1)^n$, $|D|=u$, $|A|\le u^\delta+\varepsilon$, with $\nu(A)\ge\nu(D)^\delta$ for every log-concave probability measure $\nu$ on $(0,1)^n$. (b) For every bounded open convex $K\subset\mathbb R^n$ and $\eta>0$ there are Borel sets $D\subset A\subset K$, $|D|>0$, $|A|\le\eta|K|$, with the same property on $K$.

> **Theorem 2.** The operation $A\mapsto A^\sharp$ defined in §6 has the properties 1--7 listed there.

> **Proposition 3.** An operation on intervals that is monotone, compatible with restrictions, has the extension property (E) and satisfies (1.1) is contained in $A\mapsto A_\delta$.

> **Corollary 5.** If an operation in all dimensions has the properties 3, 4, 5 of Theorem 2, and if on intervals it has the property (E) and satisfies (1.1), then it satisfies (LC) and (1.3) in all dimensions.

> **Proposition 6.** If an operation on intervals has the properties 3 and 4 and (E) and satisfies (1.1), then $|K\setminus A|\le\delta|K\setminus A^\flat|$ whenever $A^\flat\ne\emptyset$, that is (1.3) for $n=1$. The proof uses neither (1.3) nor (LC) for other measures.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Lemma 1 (an identity for the geometric mean), Lemma 2 ($x/\int_0^xf$ is convex), Proposition 4 (the extremal density) | [proved], §4 |
| C2 | Theorem 1 | [proved], §5; uses (FG) |
| C3 | Theorem 2 | [proved], §6; item 1 uses (LC), item 6 uses (FG) |
| C4 | Proposition 3; Corollary 5; Proposition 6 (the case $n=1$, by a change of scale) | [proved], §7; Corollary 5 uses the known theorem (1.3), the two propositions do not |
| C5 | Linear program and tests of the explicit sets | [numerical], §8, evidence only |

**The idea.** On $(0,1)$ with $D=(0,u)$ we look for a density $\alpha$ (instead of a set $A$), $\alpha=1$ on $D$, with $\int\alpha f\ge(\int_0^uf)^\delta(\int_0^1f)^{1-\delta}$ for all log-concave $f$ and equality for $f=1$. Such a density exists because of two facts. The weighted geometric mean of two numbers is the harmonic mean averaged over the law Beta$(\delta,1-\delta)$ of the weight: $a^{-\delta}b^{-(1-\delta)}=E[1/(Ta+(1-T)b)]$. And for a log-concave $f$ the function $x/\int_0^xf$ is convex. The density is the law of the random interval $(0,X)$, $X=Tu+1-T$, with a suitable weight. A set is obtained by cutting $(u,1)$ into cells that accumulate at $u$.

## 3. What "derive" means here

Fix $K$, $A$. The information that (LC) gives about the pair $(A,A_\delta)$ is the family of inequalities $\nu(A)\ge\nu(A_\delta)^\delta$, $\nu$ log-concave on $K$. Liftings give nothing more: if $\tilde K\subset\mathbb R^N$ is convex, $P$ affine, $P(\tilde K)\subset K$, then (LC) for $\tilde K\cap P^{-1}(A)$ and a log-concave $\tilde\nu$ on $\tilde K$ is the inequality for the log-concave measure $P_\#\tilde\nu$ on $K$; restrictions of $A$ to convex subsets of $K$ correspond to $\nu$ living on these subsets. Let $\mathcal C_\delta$ be the class of all triples $(K,A,D)$, $D\subset A\subset K$, $A$ Borel, $D$ universally measurable (as $A_\delta$ is), with
$$\nu(A)\ge\nu(D)^\delta\quad\text{for every log-concave probability measure }\nu\text{ on }K.\tag{3.1}$$
It contains all $(K,A,A_\delta)$, and it is stable under affine maps, restriction to convex subsets, liftings, enlarging $A$ and shrinking $D$. A lower bound for $|A|$ that follows from the inequalities (3.1), by whatever argument, holds for all triples of $\mathcal C_\delta$. Theorem 1 says that in every dimension the best such bound is (1.1). The earlier passes excluded only averages of the inequalities (3.1) (Jensen's inequality); here every combination is excluded.

One may object that $D$ need not be determined by $A$, and that (LC) can also be applied to other sets constructed from $A$. Theorem 2 answers this as far as the formal properties go: $A^\sharp$ is determined by $A$, even by the sections of $A$ with lines, and for it (LC) holds for all sets in all dimensions. What Theorem 2 does *not* cover is an argument that applies (LC) to another set $A'$ and shows *by the definition of the core* that certain points belong to $A'_\delta$. Such arguments can succeed: for $n=1$ the arguments of §7 are of this kind. What they use is (E), or a two-sided form of (E).

## 4. The extremal density

Throughout $0<\delta<1$, $0<u<1$, and $T$ has the law Beta$(\delta,1-\delta)$, i.e. the density $\frac{\sin\pi\delta}\pi t^{\delta-1}(1-t)^{-\delta}$ on $(0,1)$.

**Lemma 1.** For $a,b>0$: $\;E\bigl[(Ta+(1-T)b)^{-1}\bigr]=a^{-\delta}b^{-(1-\delta)}$.

*Proof.* Substitute $t=v/(1+v)$: $\int_0^1\frac{t^{\delta-1}(1-t)^{-\delta}}{ta+(1-t)b}dt=\int_0^\infty\frac{v^{\delta-1}}{va+b}dv=a^{-\delta}b^{\delta-1}\int_0^\infty\frac{w^{\delta-1}}{1+w}dw=\frac{\pi}{\sin\pi\delta}a^{-\delta}b^{\delta-1}$. ∎

**Lemma 2.** Let $f:(0,1)\to[0,\infty)$ be log-concave with $0<\int_0^1f<\infty$, and $F(x)=\int_0^xf$. Then $h(x)=x/F(x)$ is convex on $\{x\in(0,1]:F(x)>0\}$.

*Proof.* The set $\{f>0\}$ is an interval with end points $c<e$; $F>0$ exactly on $(c,1]$. On $(c,e)$ the function $f$ is locally Lipschitz. At a point $x\in(c,e)$ of differentiability put $k=f'(x)/f(x)$. A computation gives
$$h'=\frac1F-\frac{xf}{F^2},\qquad h''=\frac{2xf^2-2fF-xf'F}{F^3}=\frac f{F^3}\bigl(2xf-(2+xk)F\bigr).$$
We show $(2+xk)F(x)\le2xf(x)$. This is clear if $y:=xk\le-2$. Let $y>-2$. By log-concavity $f(r)\le f(x)e^{k(r-x)}$ for $r\in(0,x)$, so $F(x)\le f(x)\int_0^xe^{-k(x-r)}dr=xf(x)\frac{1-e^{-y}}y$ (read as $xf(x)$ for $y=0$). It suffices that $\frac{1-e^{-y}}y\le\frac2{2+y}$ for $y>-2$. The function $\ell(y)=(2+y)e^{-y}-2+y$ has $\ell(0)=0$ and $\ell'(y)=1-(1+y)e^{-y}\ge0$; so $\ell(y)$ has the sign of $y$. For $y>0$ the claim is $(1-e^{-y})(2+y)\le2y$, i.e. $\ell(y)\ge0$; for $-2<y<0$ it is $(1-e^{-y})(2+y)\ge2y$, i.e. $\ell(y)\le0$. Hence $h''\ge0$ almost everywhere on $(c,e)$, and $h'$ is locally Lipschitz there, so $h$ is convex on $(c,e)$. If $e<1$, then $F$ is constant on $[e,1]$, $h$ is affine there, and at $e$ the slope jumps from $\frac1{F(e)}-\frac{ef(e-)}{F(e)^2}$ up to $\frac1{F(e)}$. Since $h$ is continuous on $(c,1]$, it is convex there. ∎

**Proposition 4.** Let $X=Tu+(1-T)\in(u,1)$ and
$$\alpha_\delta(r)=u^\delta\,E\bigl[X^{-1};\,X>r\bigr],\qquad0<r<1.$$
Then $\alpha_\delta=1$ on $(0,u]$, $\alpha_\delta$ is continuous, nonincreasing and positive on $(0,1)$, $\int_0^1\alpha_\delta(r)dr=u^\delta$, and for every log-concave $f:(0,1)\to[0,\infty)$ with $\int_0^1f<\infty$
$$\int_0^1\alpha_\delta f\ \ge\ \Bigl(\int_0^uf\Bigr)^\delta\Bigl(\int_0^1f\Bigr)^{1-\delta}.\tag{4.1}$$

*Proof.* For $r\le u$, $\alpha_\delta(r)=u^\delta E[1/X]=1$ by Lemma 1 with $a=u$, $b=1$. Since $T$ has a positive density on $(0,1)$, $\alpha_\delta$ is continuous, nonincreasing and positive. By Fubini's theorem $\int_0^1\alpha_\delta f=u^\delta E[X^{-1}F(X)]$ with $F$ as in Lemma 2; for $f=1$ this is $u^\delta$. For (4.1) we may assume $F(u)>0$. Then $h=x/F$ is finite and convex on $[u,1]$, so $h(X)\le Th(u)+(1-T)h(1)$, and by Lemma 1
$$\int_0^1\alpha_\delta f=u^\delta E\Bigl[\frac1{h(X)}\Bigr]\ge u^\delta E\Bigl[\frac1{Th(u)+(1-T)h(1)}\Bigr]=u^\delta h(u)^{-\delta}h(1)^{-(1-\delta)}=F(u)^\delta F(1)^{1-\delta}.\ ∎$$

## 5. Proof of Theorem 1

**5.1. The set, $n=1$.** Let $u\in(0,1)$, $D=(0,u)$, $0<\delta'<\delta$, $\alpha=\alpha_{\delta'}$ (the function of Proposition 4 for $\delta'$ and $u$) and $\beta=1-\alpha$. So $\beta=0$ on $(0,u]$, $\beta$ is nondecreasing, continuous, and $\beta<1$ on $(0,1)$. Let $M\ge4$ be an integer, $q=1-\frac1M$, and for $j\ge0$
$$r_j=u+(1-u)q^j,\qquad I_j=(r_{j+1},r_j],\qquad\ell_j=r_j-r_{j+1}=\frac{r_j-u}M,\qquad\beta_j=\beta(r_{j+1})=\min_{I_j}\beta.$$
The intervals $I_j$ fill $(u,1]$. Let
$$B=(0,1)\cap\bigcup_{j\ge0}(r_j-\beta_j\ell_j,\,r_j],\qquad A=(0,1)\setminus B .$$
Then $D\subset A$ and $|A|=1-\sum_j\beta_j\ell_j\to1-\int\beta=u^{\delta'}$ as $M\to\infty$, because $\beta_j\le\beta$ on $I_j$ and the step functions converge pointwise to $\beta$. As $u^{\delta'}\to u^\delta$ for $\delta'\to\delta$, we get $|A|\le u^\delta+\varepsilon$ if $\delta'$ is close to $\delta$ and $M$ is large.

**5.2. Claim.** *For given $u$, $\delta$, $\delta'$ and all large $M$: $\nu(A)\ge\nu(D)^\delta$ for every log-affine probability measure $\nu$ on a segment in $[0,1]$.*

Let $\nu$ have the density $\propto e^{sx}$ on $(y,z)\subset(0,1)$. If $z\le u$, then $\nu(A)=1$; if $y\ge u$, then $\nu(D)=0$. Let $y<u<z$.

*Reduction to $y=0$.* Put $\Theta(g,p)=g+p-p^\delta(g+p)^{1-\delta}$ for $g\ge0$, $p>0$. With $p=\int_y^ue^{sx}dx$, $g=\int_u^ze^{sx}dx$ the claim is $\int_{B\cap(u,z)}e^{sx}dx\le\Theta(g,p)$. Now $\partial_p\Theta=1-\delta R^{\delta-1}-(1-\delta)R^\delta$ with $R=\frac p{g+p}$, and $\delta R^{\delta-1}+(1-\delta)R^\delta\ge R^{\delta(\delta-1)+(1-\delta)\delta}=1$ by the arithmetic--geometric mean inequality. So $\Theta$ is nonincreasing in $p$. Replacing $y$ by $0$ increases $p$ and does not change $g$ and the left side; so the claim for $y=0$ implies the claim for $y$.

Let $y=0$, $L=s(z-u)$ and $v=\nu(D)=\int_0^ue^{sx}dx\big/\int_0^ze^{sx}dx\in(0,1)$. By (4.1) for $\delta'$ and $f=e^{sx}\mathbf 1_{(0,z)}$,
$$\int\alpha\,d\nu\ge v^{\delta'},\qquad\int\beta\,d\nu\le1-v^{\delta'}.\tag{5.1}$$
Let $\beta_*=\beta_j$ on $I_j$ and $\beta_*=0$ on $(0,u]$; $\beta_*\le\beta$. In every cell $B$ is the right part of $I_j$ with the proportion $\beta_j$, so
$$|B\cap(r_{j+1},x)|\le\beta_j(x-r_{j+1})\qquad(x\in I_j).\tag{5.2}$$

*Case 1: $s\le0$.* The weight $e^{sx}$ is nonincreasing, so (5.2) gives $\int_{B\cap I_j\cap(0,z)}e^{sx}dx\le\beta_j\int_{I_j\cap(0,z)}e^{sx}dx$ for every $j$ (write the weight as a constant plus an integral of indicator functions of intervals $(r_{j+1},x)$). Hence $\nu(B)\le\int\beta_*d\nu\le\int\beta\,d\nu\le1-v^{\delta'}\le1-v^\delta$.

*Case 2: $0<L\le\sqrt M$.* If $I_j$ meets $(0,z)$, then $r_{j+1}<z$ and $r_j-u=(r_{j+1}-u)/q\le2(z-u)$, so $s\ell_j\le2L/M\le\epsilon_M:=2/\sqrt M$, and on $I_j$ the weight varies at most by the factor $e^{\epsilon_M}$. With (5.2) at $x=\min(z,r_j)$ we get $\int_{B\cap I_j\cap(0,z)}e^{sx}\le e^{\epsilon_M}\beta_j\int_{I_j\cap(0,z)}e^{sx}$ and $\int_{A\cap I_j\cap(0,z)}e^{sx}\ge e^{-\epsilon_M}(1-\beta_j)\int_{I_j\cap(0,z)}e^{sx}$. By (5.1)
$$\nu(B)\le e^{\epsilon_M}(1-v^{\delta'}),\qquad\nu(A)\ge e^{-\epsilon_M}v^{\delta'}.$$
If $v\le v_M:=e^{-\epsilon_M/(\delta-\delta')}$, the second bound is at least $v^\delta$. As $v\uparrow1$, $\frac{1-v^\delta}{1-v^{\delta'}}\to\frac\delta{\delta'}>1$; since $v_M\to1$ and $\epsilon_M\to0$, for large $M$ this quotient is at least $e^{\epsilon_M}$ for all $v\in[v_M,1)$, and the first bound gives $\nu(B)\le1-v^\delta$.

*Case 3: $L>\sqrt M$.* Since $\frac{e^a-1}{e^b-1}\le e^{a-b}$ for $0<a<b$, $v\le e^{-L}$. Let $z\in I_k$. The cell $I_{k+1}$ lies in $(0,z)$. Its part in $A$ has the length $(1-\beta_{k+1})\ell_{k+1}$ with $1-\beta_{k+1}=\alpha(r_{k+2})\ge\alpha(r_1)=:c_M$, and
$$\ell_{k+1}=\frac{q(r_k-u)}M\ge\frac{z-u}{2M},\qquad z-r_{k+2}\le\ell_k+\ell_{k+1}\le\frac{2(r_k-u)}M\le\frac{4(z-u)}M .$$
As $\int_0^ze^{sx}dx\le e^{sz}/s$,
$$\nu(A)\ge s\,e^{-sz}\,c_M\,\frac{z-u}{2M}\,e^{sr_{k+2}}\ge\frac{c_ML}{2M}e^{-4L/M}\ge\frac{c_M}{2\sqrt M}e^{-4L/M}.$$
Moreover $X>r_1$ if and only if $T<\frac1M$, so $c_M\ge u^{\delta'}P(T<\tfrac1M)\ge u^{\delta'}\frac{\sin\pi\delta'}{\pi\delta'}M^{-\delta'}$. For $M\ge8/\delta$ we have $e^{-4L/M}\ge e^{-\delta L/2}$, and for large $M$ also $\frac{c_M}{2\sqrt M}\ge e^{-\delta\sqrt M/2}\ge e^{-\delta L/2}$. So $\nu(A)\ge e^{-\delta L}\ge v^\delta$. ∎ (Claim)

**5.3. All log-concave measures, $n=1$.** Let $\nu$ be a log-concave probability measure on $(0,1)$. If it is a point mass, the inequality is clear. Otherwise it has a density. Let $0<u'<u$, $D'=[0,u']$, $w=\nu(D')$, and assume $w>0$. Let $A^\circ=[0,u)\cup\bigcup_j(r_{j+1},r_j-\beta_j\ell_j)$; this set is open in $[0,1]$, and it differs from $A$ by a countable set. Apply (FG) on $[0,1]$ with $f=\mathbf 1_{D'}-w$ (upper semicontinuous) and $\Phi(\lambda)=-\lambda(A^\circ)$ (affine and upper semicontinuous). As $\nu\in P_f$, there is a measure $\lambda$ with $\lambda(A^\circ)\le\nu(A^\circ)$ that is either $\delta_x$ with $x\in D'$, and then $\nu(A^\circ)\ge1$, or log-affine on a segment with $\lambda(D')=w$, and then $\nu(A)=\nu(A^\circ)\ge\lambda(A^\circ)=\lambda(A)\ge\lambda(D)^\delta\ge w^\delta$ by 5.2. So $\nu(A)\ge\nu([0,u'])^\delta$; let $u'\uparrow u$. This proves (a) for $n=1$.

**5.4. (a) for $n\ge2$ and (b).** Let $A_1$, $D_1=(0,u)$ be the sets for $n=1$. For (a) take $A=A_1\times(0,1)^{n-1}$ and $D=D_1\times(0,1)^{n-1}$; the image of a log-concave measure on $(0,1)^n$ under $x\mapsto x_1$ is log-concave on $(0,1)$, so (3.1) holds. For (b) let $P:\mathbb R^n\to\mathbb R$ be affine with $P(K)=(0,1)$. The image of the normalized volume on $K$ under $P$ has a density bounded by some $c_K$ (its power $\frac1{n-1}$ is concave on $(0,1)$ if $n\ge2$; for $n=1$ it is $1$). Take $A=K\cap P^{-1}(A_1)$, $D=K\cap P^{-1}(D_1)$ with $\varepsilon=u^\delta$. Then $|D|>0$, $|A|\le2c_Ku^\delta|K|$, and (3.1) holds, again because $P$ maps log-concave measures to log-concave measures. Let $u\to0$. ∎

## 6. The operation $A\mapsto A^\sharp$: proof of Theorem 2

**Definition.** $K\subset\mathbb R^n$ open and convex, $A\subset K$ Borel, $B=K\setminus A$. $A^\sharp$ is the set of all $x\in A$ such that
$$\nu(B\cap[y,x))+\nu([x,z])^\delta\le1\tag{6.1}$$
for all $y,z\in K$ with $x\in[y,z]$ and all log-concave probability measures $\nu$ on $[y,z]$. (Since $y$ and $z$ may be exchanged, both directions are covered. (6.1) says that $\nu(A')\ge\nu([x,z])^\delta$ for $A'=(A\cap[y,x))\cup[x,z]$. For point masses (6.1) is trivially true.)

**Items 2, 3, 4** are clear from the definition. **Item 5:** let $x\in\tilde K$, $Px\in A^\sharp$, $x\in[y,z]\subset\tilde K$, $\nu$ on $[y,z]$. If $P$ is constant on $[y,z]$, then $[y,z]\subset P^{-1}(A)$ and (6.1) is trivial. Otherwise $P$ maps $[y,z]$ affinely and injectively onto $[Py,Pz]\subset K$, and (6.1) at $x$ is (6.1) at $Px$ for the image of $\nu$.

**Item 1.** Let $x\in A_\delta$, $x\in[y,z]$, $\nu$ on $[y,z]$ with a density. Let $I$ be the open interval $(y,z)$ and $A'=I\cap\bigl((A\cap[y,x))\cup[x,z]\bigr)$. Every $x'\in[x,z]\cap I$ belongs to $A'_\delta$, computed in $I$: if $x'\in[c,d]\subset I$ and $c<x$, then $\operatorname{mes}([c,d]\setminus A')=\operatorname{mes}(B\cap[c,x))\le\delta|x-c|\le\delta|d-c|$, because $x\in A_\delta$; if $c\ge x$, then $[c,d]\subset A'$. So (LC) on $I$ gives $\nu(A')\ge\nu([x,z])^\delta$, which is (6.1). (If $\nu$ is carried by a smaller open interval $I_0\subset I$, one applies (LC) on $I_0$, because $A'_\delta\cap I_0$ is contained in $(A'\cap I_0)_\delta$, computed in $I_0$.)

**Item 6, $n=1$.** Let $K=(\alpha,\beta)$ and let $\mu$ be a log-concave probability measure on $K$ with a density (for a point mass the claim is clear). Let $D_*$ be the set of all $x\in K$, not necessarily in $A$, for which (6.1) holds for all $y,z,\nu$; so $A^\sharp=A\cap D_*$.

(i) *$D_*$ is closed in $K$.* Let $x_k\in D_*$, $x_k\to x\in K$, and let $x\in[y,z]\subset K$ and $\nu$ be given; let $\nu$ have a density. If $y<x<z$, then $x_k\in[y,z]$ for large $k$, and both terms of (6.1) are continuous in $x$. If $x=y$, then $\nu(B\cap[y,x))=0$; if $x=z$, then $\nu([x,z])=0$; in both cases (6.1) is trivial.

(ii) *$|D_*\setminus A|=0$.* Otherwise there is $x\in D_*\cap B$ that is a density point of $B$. Take $\nu$ uniform on $[x-h,x+h]$. As $h\to0$, the left side of (6.1) tends to $\frac12+2^{-\delta}>1$, a contradiction.

(iii) *One component.* Assume $\mu(D_*)>0$, and let $J$ be a component of the open set $K\setminus D_*$. Put $\chi(v)=1-(1-v)^\delta$. We show $\mu(B\cap J)\le\chi(\mu(J))$. Write $J=(a,b)$, $p=\mu((\alpha,a])$, $p'=\mu([b,\beta))$ ($p=0$ if $a=\alpha$, $p'=0$ if $b=\beta$), $s=p+p'=1-\mu(J)>0$. If $\mu(J)=0$, there is nothing to prove. If $p=0$, then $p'>0$, so $b\in K$, hence $b\in D_*$. Apply (6.1) at $x=b$ to the normalized restriction of $\mu$ to $[y,z]$, $a<y<b<z<\beta$, and let $y\to a$, $z\to\beta$: $\mu(B\cap J)\le1-p'^\delta=\chi(\mu(J))$. The case $p'=0$ is symmetric. Let $p,p'>0$; then $a,b\in D_*$. Let $\mathcal F(x)=\mu((\alpha,x))$. We have $\mathcal F(a)=p<\frac ps$ and $\mathcal F(b)=1-p'>\frac ps$, because $s(1-p')-p=p'(1-s)>0$. Choose $t\in(a,b)$ with $\mathcal F(t)=\frac ps$; then $\mu([t,\beta))=\frac{p'}s$. Apply (6.1) at $x=b$ to the normalized restriction of $\mu$ to $[t,z]$ and let $z\to\beta$:
$$\mu(B\cap[t,b))\le\frac{p'}s\Bigl(1-\Bigl(\frac{p'}{p'/s}\Bigr)^\delta\Bigr)=\frac{p'}s(1-s^\delta).$$
In the same way $\mu(B\cap(a,t])\le\frac ps(1-s^\delta)$. The sum is $1-s^\delta=\chi(\mu(J))$.

(iv) *Sum.* $\chi$ is convex on $[0,1]$ with $\chi(0)=0$, hence superadditive. By (ii) and (iii), $\mu(B)=\sum_J\mu(B\cap J)\le\sum_J\chi(\mu(J))\le\chi(1-\mu(D_*))=1-\mu(D_*)^\delta$. So $\mu(A)\ge\mu(D_*)^\delta\ge\mu(A^\sharp)^\delta$. If $\mu(D_*)=0$, the claim is trivial.

**Item 6, measurability.** The set of all $(x,y,z,\nu)$ with $y,z\in K$, $x\in[y,z]$, $\nu$ a log-concave probability measure on $[y,z]$, for which (6.1) fails is a Borel subset of the Polish space $K^3\times\mathcal P(\mathbb R^n)$ (log-concavity is a closed condition, and $(x,y,z,\nu)\mapsto\nu(B\cap[y,x))$ is Borel). Its projection to the first coordinate is an analytic set, and $A^\sharp$ is the complement of this projection in $A$. So $A^\sharp$ is universally measurable.

**Item 6, $n\ge2$.** Let $\mu$ be log-concave on $K$ and suppose $\mu(A)<\mu(A^\sharp)^\delta$. Choose a compact convex $K_1\subset K$ such that the normalized restriction $\mu_1$ of $\mu$ to $K_1$ still satisfies $\mu_1(A)<\mu_1(A^\sharp)^\delta$, then a compact set $D'\subset A^\sharp\cap K_1$ and a relatively open set $A'$, $A\cap K_1\subset A'\subset K_1$, with $\mu_1(A')<w^\delta$, $w=\mu_1(D')>0$. By (FG) on $K_1$ with $f=\mathbf 1_{D'}-w$ and $\Phi(\lambda)=-\lambda(A')$ there is $\lambda$ with $\lambda(A')\le\mu_1(A')<w^\delta$ which is a point mass at a point of $D'\subset A'$, which is impossible, or log-affine on a segment $[a,b]\subset K_1$ with $\lambda(D')=w$. In the second case, by item 5 (for the affine embedding of the open interval $(a,b)$ into $K$) the points of $D'$ on $(a,b)$ belong to $(A\cap(a,b))^\sharp$, computed in $(a,b)$, and the case $n=1$ gives $\lambda(A')\ge\lambda(A)\ge\lambda(D')^\delta=w^\delta$, a contradiction.

**Item 7.** Let $A_1\subset(0,1)$ be the set of §5 and $D_1=(0,u)$. We show $D_1\subset A_1^\sharp$. Let $x\in(0,u)$, $x\in[y,z]\subset(0,1)$ and $\nu$ on $[y,z]$ (with the natural order of $y,z$). $B_1\cap[y,x)=\emptyset$, so (6.1) holds in this direction. In the other direction we need $\nu(B_1\cap(x,z])+\nu([y,x])^\delta\le1$. This holds, since $\nu([y,x])\le\nu(D_1)$ and $\nu(B_1)\le1-\nu(D_1)^\delta$ by Theorem 1. So $|A_1^\sharp|\ge u$. For $(0,1)^n$ and for general $K$ take the sets of 5.4 and use item 5 with the maps $x\mapsto x_1$ and $P$. ∎

## 7. The property (E): Proposition 3, Corollary 5, Proposition 6

**Proof of Proposition 3.** Let $K=(y_0,z_0)$, $x\in A^\flat$, $y\in(y_0,x)$. By 4, $x\in(A\cap(y,z_0))^\flat$, computed in $(y,z_0)$. By 3, $x\in A_1^\flat$ for $A_1=(A\cap(y,x))\cup[x,z_0)$. By (E), for $z'>z_0$ the set $[x,z')$ is contained in $(A_1\cup[z_0,z'))^\flat$, computed in $(y,z')$. With $\ell=z'-y$, the assumed inequality gives
$$|(y,x)\setminus A|\le\ell-(\ell-(x-y))^\delta\ell^{1-\delta}=\ell\Bigl(1-\Bigl(1-\frac{x-y}\ell\Bigr)^\delta\Bigr)\longrightarrow\delta(x-y)\qquad(z'\to\infty).$$
The same holds on the other side of $x$. Since it suffices to consider segments with the end point $x$, $x\in A_\delta$. That $A\mapsto A_\delta$ satisfies (E) is seen as in the proof of item 1. ∎

**Proof of Corollary 5.** Let $x\in A^\flat$, computed in $K\subset\mathbb R^n$, and let $\Delta\subset K$ be a segment containing $x$. As $K$ is open, there are a bounded open interval $I$ and an injective affine map $P:\mathbb R\to\mathbb R^n$ with $\Delta\subset P(I)\subset K$. By 5 and Proposition 3, $P^{-1}(x)\in(I\cap P^{-1}(A))^\flat\subset(I\cap P^{-1}(A))_\delta$, so $A$ has density at least $1-\delta$ on $\Delta$. Hence $A^\flat\subset A_\delta$, and (LC) and (1.3) for $A_\delta$ (theorems of Nazarov--Sodin--Volberg and Bobkov--Nazarov) imply the same inequalities for $A^\flat$. ∎

So with (E) the inequality (1.1) for intervals already contains the full definition of $A_\delta$. In this sense every proof of (1.3) is a derivation from (1.1), the formal properties and (E).

**Proof of Proposition 6.** Let $K$ be a bounded open interval, $B=K\setminus A$, $A^\flat\ne\emptyset$, and let $F$ be the closure of $A^\flat$ in $K$. The first half of the proof of Proposition 3 (prolong $K$ beyond $x$ and let the length tend to infinity in (1.1)) gives
$$|B\cap(y,x)|\le\delta|x-y|\qquad(x\in A^\flat,\ y\in K),\tag{7.1}$$
where $(y,x)$ is the interval between $x$ and $y$ on either side. By continuity (7.1) holds for all $x\in F$. Hence no point of $F$ is a density point of $B$, and $|F\cap B|=0$. Every component $J$ of $K\setminus F$ has an end point in $F$, so $|B\cap J|\le\delta|J|$ by (7.1). The sum over $J$ is $|B|\le\delta|K\setminus F|\le\delta|K\setminus A^\flat|$. ∎

This is a change of scale like the one that leads from the multiplicative to the additive Brunn--Minkowski inequality: (1.1) is used only in the limit of long intervals.

*Variant for the core itself (insertion).* Let $K$ be a bounded interval and $x_0\in A_\delta$. Cut $K$ at $x_0$ and insert an interval of length $R$ that belongs to the new set $A^R$. The points of $A_\delta$ (shifted, if they lie to the right of $x_0$) and the points of the inserted interval belong to $(A^R)_\delta$. Indeed, if a segment $\Delta$ of the new interval contains such a point, then its part outside $A^R$ is, in the old coordinates, the part outside $A$ of a segment of $K$ that contains a point of $A_\delta$ (the given point or $x_0$) and is not longer than $\Delta$. So one application of (1.1), to $A^R$, gives
$$|K\setminus A|\le(|K|+R)\Bigl(1-\Bigl(1-\frac{|K\setminus A_\delta|}{|K|+R}\Bigr)^\delta\Bigr)\longrightarrow\delta\,|K\setminus A_\delta|\qquad(R\to\infty).$$
This uses more than (E): the core points on *both* sides of the inserted interval must stay in the core. We took this from the definition of $A_\delta$; for an operation $\flat$ as in Proposition 3 it need not hold. Example: for $K=(y,z)$ let $A^\flat$ be the set of all $x\in A_\delta$ with $[x,z)\subset A$ or $(y,x]\subset A$ or $\int_{K\setminus A}|x-t|\,dt\le1$. It has the properties 3, 4 and (E) and satisfies (1.1), but if $K\setminus A$ has positive measure on both sides of $x_0<x$, and $x$ belongs to $A^\flat$ by the third condition only, then $x$ is lost when $R$ is large.

*Comments.* (1) If $x\in A^\sharp$ and $[x,z)\subset A$, then $[x,z)\subset A^\sharp$; so $\sharp$ has (E) with $z'=z$. For $z'>z$ it fails for some sets: otherwise Proposition 3 would give $A^\sharp\subset A_\delta$ on intervals, and item 7 would contradict (1.3). (2) For $n\ge2$ the insertion has no direct analogue known to us. In polar coordinates at a point $x_0\in A_\delta$ one gets on every ray the inequality with $\kappa=\frac1n$ for the weight $r^{n-1}$, but the integration over the rays loses (Minkowski's inequality has the wrong direction), unless the core takes the same proportion of all rays. Localization repairs this, but that is the known proof.

## 8. Numerical evidence (not used in the proofs)

Scripts and outputs: `code_A/`. (1) A linear program for $K=(0,1)$, $D=(0,u)$ (120 cells, 53 slopes, 30 right end points): the largest $|(0,1)\setminus A|$ allowed by the log-affine instances of (3.1) equals $1-u^\delta$ to 5 digits, for $\delta\in\{0.3,0.5,0.7\}$ and $u\in\{0.05,0.2,0.5,0.8\}$; the cell averages of the density of Proposition 4 attain this value and satisfy all constraints up to rounding errors (about $10^{-14}$). (A first version of the script lost all digits in the right-hand sides for large $u$ and gave no or wrong values there; this is corrected.) (2) (4.1) for $10^4$ random exponentials: the quotient of the two sides is at least $1-3\cdot10^{-11}$. (3) The sets of 5.1, tested on about $2\cdot10^4$ log-affine measures each:

| $u$ | $\delta$ | $\delta'$ | $M$ | $\lvert A\rvert$ | $u^\delta$ | $\delta u+1-\delta$ ((1.3), $n=1$) |
|---|---|---|---|---|---|---|
| 0.2 | 0.5 | 0.42 | 60 | 0.5111 | 0.4472 | 0.6000 |
| 0.05 | 0.5 | 0.42 | 60 | 0.2860 | 0.2236 | 0.5250 |
| 0.5 | 0.3 | 0.24 | 80 | 0.8484 | 0.8123 | 0.8500 |
| 0.02 | 0.7 | 0.60 | 60 | 0.0963 | 0.0647 | 0.3140 |

No violation of $\nu(A)\ge\nu(D)^\delta$ was found.

## 9. Match with the question, and what stays open

*The question* is methodological: can (1.3) be deduced from (1.1), as the Brunn--Minkowski inequality is deduced from its log-concave variant? There one applies the multiplicative inequality to other sets (dilates) and combines the results; the argument uses only the inequality for all sets and the behaviour of the volume under dilations. An analogue would apply (1.1), or (LC), to other bodies, sets and measures, in any dimension. Our answer has two parts.

- If the analogue uses only the formal behaviour of $A\mapsto A_\delta$ (properties 2--5 of Theorem 2), then it does not exist: it would apply to $A\mapsto A^\sharp$, for which (1.3) is false in every dimension. The same example shows more: for every $\kappa\in(0,1]$ the inequality $\mu(A)\ge(\delta\mu(A_\delta)^\kappa+1-\delta)^{1/\kappa}$ for $\kappa$-concave measures cannot be obtained in this way, because the uniform measure on $(0,1)$ is $\kappa$-concave for all $\kappa\le1$ and $u^\delta<(\delta u^\kappa+1-\delta)^{1/\kappa}$.
- If it may also use (E), then (1.3) follows from (1.1) (Corollary 5), and for $n=1$ by a direct change of scale. But (1.1) and (E) contain the definition of $A_\delta$, and for $n\ge2$ we get (1.3) only through its known proof.

*What stays open.* (a) For $n\ge2$: a direct derivation of (1.3) from (1.1) with the help of (E), that is, one that does not repeat the known proof (localization and the one-dimensional argument). This is again a question about a method, without a precise yes or no. (b) Arguments that use relations between the cores for different values of $\delta$, for example $A_{\delta_1}\cap A'_{\delta_2}\subset(A\cap A')_{\delta_1+\delta_2}$. We do not claim such relations for $\sharp$, and Theorem 2 says nothing about them. (c) The case $\kappa<0$ (whether (LC) gives the inequality for $\kappa$-concave measures with $\kappa<0$, conjecture in item (v) of the sheet) is a different question and is not treated here.

*Relation to the earlier passes.* They proved that averages of instances of (LC) (linear certificates) do not give (1.3). Theorem 1 contains this for the pair formulation and removes the restriction to averages. The earlier results on gap certificates concern a different class (certificates that work for all sets with the δ-property at a gap); they are not needed here.

## 10. Literature and novelty

*Read:* the sheet N104 with its audit record and note; the statements of (LC), (1.3) and (FG) as quoted there (the form of (FG) was compared with the published text in an earlier paper audit of the project). *Searched on 22 December 2026:* arXiv ("dilation inequality", "dilation-type inequalities", "geometric Kannan--Lovász--Simonovits", "generalized arcsine" with "concave"); the citation searches for Bobkov--Nazarov, Fradelizi and Tsuji of the literature sweep of 21 December. No paper discusses the derivation of (1.3) from (1.1).

*Verdict:* Theorems 1 and 2 and Proposition 4: NEW AS FAR AS WE CAN TELL. Propositions 3 and 6, Corollary 5 and the insertion argument are elementary; we did not find them in the literature that we read. Known: Lemma 1 (a classical beta integral; the law Beta$(\delta,1-\delta)$ is the generalized arcsine law); the reduction to gaps, the superadditivity of $\chi$ and the splitting of a gap in 6(iii) (Nazarov--Sodin--Volberg, Bobkov--Nazarov; the splitting at the transport centre is from this project's work on N105); (FG). We did not find Lemma 2 in the literature, but it is elementary and may be known.

## 11. The steps an auditor should attack hardest

1. Lemma 2, including supports that do not reach the end points, and its use on $[u,1]$ in Proposition 4.
2. Case 3 of 5.2: very steep increasing exponentials, right end point $z$ close to $u$ or inside a gap of $A$; the polynomial lower bound for $c_M$.
3. 5.3 and item 6 for $n\ge2$: the use of (FG) (semicontinuity, open and compact sets).
4. 6(iii): the normalized restrictions, and the case that a component has mass $0$ on one side.
5. The status paragraph, §3, §7 and §9: is the division into "without (E)" and "with (E)" fair and complete? Which natural argument, besides those in "What stays open", escapes it?
6. Proposition 6 (closure of $A^\flat$, gaps at the ends of $K$) and the insertion variant (do the shifted points of $A_\delta$ on both sides of $x_0$ stay in the core?).

## 12. Proposed sheet text (LaTeX), to be placed first in "Our progress"

The preamble of the sheet needs the line `\newtheorem{theorem}{Theorem}` (it is not there now). With it and the bibliography entry below, the text was compiled inside a copy of the sheet without errors.

```latex
\textbf{From (1.1) to (1.3): one property of $A_\delta$ decides.} Fix $\delta\in(0,1)$. Write (LC) for the inequality $\nu(A)\ge\nu(A_\delta)^\delta$ for all log-concave
probability measures $\nu$ on open convex sets, in all dimensions.
\begin{theorem}\label{t:pairs}
Let $n\ge1$. \textup{(a)} For all $u\in(0,1)$ and $\varepsilon>0$ there are Borel sets $D\subset A\subset(0,1)^n$ with $|D|=u$ and $|A|\le u^\delta+\varepsilon$ such that $\nu(A)\ge\nu(D)^\delta$ for
\emph{every} log-concave probability measure $\nu$ on $(0,1)^n$. \textup{(b)} For every bounded open convex set $K\subset\R^n$ and $\eta>0$ there are Borel sets $D\subset A\subset K$ with $|D|>0$ and
$|A|\le\eta|K|$ such that $\nu(A)\ge\nu(D)^\delta$ for every log-concave probability measure $\nu$ on $K$.
\end{theorem}
So all instances of (LC) for the pair $(A,A_\delta)$ together (including all liftings to higher dimensions and all restrictions to convex subsets) imply no better lower bound for $|A|$ in terms of $|A_\delta|$ and $|K|$ than (1.1),
in any dimension; (1.3) would give $|A|\ge(\delta u^{1/n}+1-\delta)^n$ in (a) and $|A|\ge(1-\delta)^n|K|$ in (b).
\begin{theorem}\label{t:sharp}
For an open convex set $K\subset\R^n$ and a Borel set $A\subset K$ let $A^\sharp$ be the set of the points $x\in A$ such that $\nu([y,x)\setminus A)+\nu([x,z])^\delta\le1$ for all segments $[y,z]\subset K$ that contain $x$
and all log-concave probability measures $\nu$ on $[y,z]$. Then $A_\delta\subset A^\sharp\subset A$; the operation $A\mapsto A^\sharp$ commutes with affine bijections, is monotone in $A$, and is compatible with restriction to
convex subsets and with liftings $\tilde K\cap P^{-1}(A)$, as $A\mapsto A_\delta$ is; and $\nu(A)\ge\nu(A^\sharp)^\delta$ for every log-concave probability measure $\nu$ on $K$, in all dimensions. But the sets of
Theorem~\ref{t:pairs} satisfy $D\subset A^\sharp$.
\end{theorem}
Hence (1.3) cannot be derived from (1.1) or (LC) by an argument that uses about $A\mapsto A_\delta$ only these properties, whatever bodies, sets and measures it uses and however it combines the inequalities: the same argument would
apply to $A^\sharp$. The same holds for the inequality (1.5) with any $\kappa\in(0,1]$.

The operation $A\mapsto A_\delta$ has a further property, the \emph{extension property} (E): if $K=(y,z)$ is an interval, $x\in A_\delta$ and $[x,z)\subset A$, then for every $z'>z$ all points of $[x,z')$ belong to $(A\cup[z,z'))_\delta$,
computed in $(y,z')$; and the mirror image. The operation $A\mapsto A^\sharp$ does not have it. With (E) the answer changes.
\begin{theorem}\label{t:ext}
Let $A\mapsto A^\flat\subset A$ be an operation in all dimensions that is monotone and compatible with restrictions and liftings, and suppose that on bounded intervals it has the property \textup{(E)} and satisfies \textup{(1.1)}.
Then $A^\flat\subset A_\delta$, and hence \textup{(1.3)} holds for $A^\flat$ in all dimensions.
\end{theorem}
So (1.1) for intervals, together with (E), contains the definition of $A_\delta$. For $n=1$ there is a direct derivation of (1.3): prolong the interval beyond a point $x\in A^\flat$ and let its length tend to infinity in (1.1); this change of scale gives
$|(y,x)\setminus A|\le\delta|x-y|$, and the sum over the gaps of the closure of $A^\flat$ is $|K\setminus A|\le\delta|K\setminus A^\flat|$. For $n\ge2$ the theorem uses the known proof of (1.3), and we know no direct derivation.

\emph{Idea of the proof of Theorems~\ref{t:pairs} and~\ref{t:sharp}.} Let $n=1$, $D=(0,u)$. If $T$ has the law Beta$(\delta,1-\delta)$, then $\E[(Ta+(1-T)b)^{-1}]=a^{-\delta}b^{-(1-\delta)}$ for $a,b>0$. For a log-concave function $f$ on $(0,1)$ the function
$h(x)=x/\int_0^xf$ is convex. Therefore the function $\alpha(r)=u^\delta\,\E[X^{-1}\mathbf 1_{\{X>r\}}]$, $X=Tu+1-T$, which equals $1$ on $(0,u)$ and has the integral $u^\delta$, satisfies
$\int\alpha f=u^\delta\,\E[1/h(X)]\ge u^\delta h(u)^{-\delta}h(1)^{-(1-\delta)}=(\int_0^uf)^\delta(\int_0^1f)^{1-\delta}$. A set $A$ is obtained from $\alpha$ (for a slightly smaller $\delta$) by cutting $(u,1)$ into intervals that
accumulate at $u$. The case of $\R^n$ follows by projection to a line. For $A^\sharp$ one treats the components of the complement one by one and uses the localization theorem of Fradelizi and Gu\'edon \cite{FG04}.
```
Bibliography entry: M. Fradelizi, O. Guédon, *The extreme points of subsets of s-concave probabilities and a geometric localization theorem*, Discrete Comput. Geom. **31** (2004), no. 2, 327--335.
Open paragraph: replace "derivations outside these classes ... which is what the Brunn--Minkowski argument uses" by "for $n\ge2$, a direct derivation of (1.3) from (1.1) with the help of (E), one that does not repeat the known proof"; keep the conjecture for $\kappa<0$. Whether the status of the sheet changes is for the auditors to say: the question asks for a method, and the answer depends on what one admits as a derivation.

First version: 22 December 2026, 04:53 PT (md5 ce5930ca87949d252201eaaf8b75d1e6). Corrected after a complete re-reading, 05:09 PT. Changes: the status paragraph and §§3, 7, 9, 12 now say that the answer depends on (E) (the first version said "no" without this restriction, although its §7 contained a derivation for $n=1$); Corollary 5 and Proposition 6 are new; §8 (1) has a corrected script. The proofs of Theorems 1 and 2 and of Proposition 3 are unchanged.

## Errata after the audit (22 December 2026, 06:15 PT; the text above is unchanged)

The hostile audit (`audit_hostile_A.md`, final 06:13 PT) and the blind reconstruction found no error in a proof. The following corrections apply to the text above.

1. **Corollary 5 and its sheet version.** $A^\flat$ is assumed measurable, and (1.3) for $A^\flat$ needs $|A^\flat|>0$: for $A^\flat=\emptyset$ and small $|A|$ it is false.
2. **§3, and the sentence after `t:pairs` in §12.** "Restrictions of $A$ to convex subsets of $K$ correspond to $\nu$ living on these subsets" is right only if the core is taken to be $A_\delta\cap K'$. The core of $A\cap K'$ computed in $K'$ can be larger: $K=(0,3)$, $A=K\setminus(1,2)$, $K'=(0,0.9)$, $\delta=\frac12$. This use of (LC) is not covered by Theorem 1; it is covered by Theorem 2, because $A^\sharp$ satisfies (LC) on every $K'$ with its own core. For liftings with $P(\tilde K)=K$ the two cores agree.
3. **Headings.** "B. With (E): yes", "one property decides" and "give back the definition of $A_\delta$" say too much. Correct is: *adding (E) is sufficient*: every operation with the properties 3, 4, 5, (E) that satisfies (1.1) on intervals is contained in $A\mapsto A_\delta$, which is therefore the largest such operation. For $n\ge2$ this gives (1.3) only through the known theorem; it is not a derivation of (1.3) from (1.1). The question of the sheet stays open for $n\ge2$.
4. **$n=1$.** (1.3) for $n=1$ follows directly from the definition of $A_\delta$ (second half of the proof of Proposition 6), without (1.1).
5. **Lemma 2** is the case $n=2$, $k=1$ of a theorem of K. Ball (Studia Math. 88 (1988), 69–84), for functions that are not even due to B. Klartag (Geom. Funct. Anal. 16 (2006)): for a log-concave $g$ on $\mathbb R^2$ the function $v\mapsto(\int_0^\infty g(rv)\,dr)^{-1}$ is convex; take $g(X,Y)=f(X)\mathbf 1_{(0,1)}(Y)$, $v=(x,1)$.
6. **Items 1–7 of Theorem 2.** They are: 1. $A_\delta\subset A^\sharp\subset A$. 2. $\varphi(A)^\sharp=\varphi(A^\sharp)$ for affine bijections. 3. $A\subset A'$ implies $A^\sharp\subset(A')^\sharp$. 4. $A^\sharp\cap K'\subset(A\cap K')^\sharp$, computed in $K'$, for open convex $K'\subset K$. 5. $\tilde K\cap P^{-1}(A^\sharp)\subset(\tilde K\cap P^{-1}(A))^\sharp$ for open convex $\tilde K\subset\mathbb R^N$ and affine $P$ with $P(\tilde K)\subset K$. 6. $A^\sharp$ is universally measurable and $\nu(A)\ge\nu(A^\sharp)^\delta$ for all log-concave $\nu$ on $K$. 7. The sets of Theorem 1 satisfy $D\subset A^\sharp$. (E): if $K=(y,z)$, $x\in A^\flat$ and $[x,z)\subset A$, then $[x,z')\subset(A\cup[z,z'))^\flat$, computed in $(y,z')$, for all $z'>z$; and the mirror image.
7. **The example $A^\flat$ at the end of §7** is not affinely invariant.

Addition by the auditor (Section 2.5 of the audit): for operations with property 4, (E) is equivalent to (E0) and (E1) together, where (E0) says $x\in(A\cup[z,z'))^\flat$ and (E1) says $[x,z)\subset A^\flat$, in both cases for $x\in A^\flat$ with $[x,z)\subset A$. $A^\sharp$ has (E1) and does not have (E0).
