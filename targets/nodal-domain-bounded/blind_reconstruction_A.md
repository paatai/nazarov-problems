Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): bounded nodal domains under a comparability condition (N093)

Work started 22 December 2026, 01:00 PT. From this repository only `blind_statements_A.md` was read. Sections 2-6 (all proofs) were on file at 01:11 PT, before any source was opened. The two imported theorems were compared with their sources from 01:12 PT on; the literature search began at about 01:15 PT. Later changes in Sections 2-6: a simpler crossing step in Lemma 6.3, the exact form of the mixing bound (M) with the number of rings, and small clarifications. Sections 7-9 were written after that. No search result came from a copy of this repository.

## 1. Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| Lemma 4 | **VALID** | explicit: $\mathbb P(E_1\cap\dots\cap E_k)\ge\prod_i\mathbb P(E_i)^{C_*}$ with $C_*=c_2/c_1$, so $\eta=q^{kC_*}$ (Section 3) |
| Theorem 1 | **VALID** | Lemma 4, uniqueness of the unbounded component, four alternating arms (Section 4) |
| Corollary 2 (i), (ii), (iii) | **VALID** | explicit $\rho_0$; in (iii) $\rho_0$ is a convolution square (Section 5) |
| Theorem 3 | **VALID** | Russo-Seymour-Welsh argument with Lemma 4 instead of positive association (Section 6) |

One clarification is needed: the last sentence of Theorem 3 ("This applies to the covariances in Corollary 2(iii)") is true for the explicit functions $(b-|x|^2)e^{-|x|^2/2}$, but not for all of the "more general" densities of Corollary 2(iii), see 7.1. On the other side, comparability cannot be dropped from Lemma 4: its conclusion is false for the random plane wave, for $b=2$ in Corollary 2(iii), and for some fields that satisfy (S), see 7.3.

## 2. Notation and standard facts

$C_*:=c_2/c_1\ge1$. "Path" means continuous curve. An event is called *increasing* if it belongs to the smallest class $\mathcal M$ of events that contains all $\{F(x)>t\}$, $\{F(x)\ge t\}$ ($x\in\mathbb R^2$, $t\in\mathbb R$) and is closed under countable unions and countable intersections; *decreasing* events are defined with $<,\le$. If $K$ is compact and $D_K\subset K$ is countable and dense, then $\{F>0\text{ on }K\}=\bigcup_m\bigcap_{x\in D_K}\{F(x)\ge1/m\}\in\mathcal M$, because $F$ is continuous. So all events of the statements file are increasing in this sense.

**Standard facts.**
- (LSI) For the standard Gaussian measure $\gamma$ on $\mathbb R^n$ and smooth $h$: $\mathbb E h^2\log h^2-\mathbb E h^2\log\mathbb E h^2\le2\,\mathbb E|\nabla h|^2$ (Gross).
- (P) Pitt: if a Gaussian vector $X$ has covariances $\ge0$, then $\mathbb P(\bigcap X\in E_i)\ge\prod\mathbb P(X\in E_i)$ for increasing Borel sets $E_i$.
- (R) *Regularity.* Under (S), $F\in C^2$ almost surely, and $(F(x),\nabla F(x))$ has a nondegenerate Gaussian law (because $\rho\ge c\,\mathrm{Leb}$ near $0$). By Bulinskaya's lemma, almost surely $\nabla F\ne0$ on $Z(F)$; for a fixed line segment $\ell$, almost surely $F|_\ell$ has only simple zeros; for a fixed point $x$, almost surely $F(x)\ne0$. For a fixed rectangle $D$ this gives almost surely: $\{F=0\}\cap D$ is a finite union of disjoint $C^1$ arcs and closed curves, which meet the sides transversally and avoid the corners. In particular $\{F>0\}\cap D$ and $\{F<0\}\cap D$ have finitely many components.
- (E) *Ergodicity.* Since $\rho$ has no atoms, the action of translations on $F$ is ergodic (Maruyama).
- (U) *Uniqueness.* Under (S), almost surely $\{F\ge0\}$ has at most one unbounded component (Severo, Theorem 1.1). By (R) the components of $\{F\ge0\}$ are the closures of the components of $\{F>0\}$ and different components have disjoint closures, so $\{F>0\}$ has at most one unbounded component; the same for $\{F<0\}$, since $-F\sim F$.
- (M) *Mixing.* Used only in Section 6, stated there.
- (T) *Crossing paths.* Let $\mathbb D$ be a closed topological disc and let $a,b,c,d\in\partial\mathbb D$ be in this cyclic order. Every path in $\mathbb D$ from $a$ to $c$ meets every path in $\mathbb D$ from $b$ to $d$. (Neighbouring points may coincide; then the paths have a common end point.)
- (D) *Duality.* For a fixed rectangle $D$, almost surely exactly one of the following holds: a path in $\{F>0\}\cap D$ joins the left and the right side; a path in $\{F<0\}\cap D$ joins the top and the bottom side.

*Proof of (D).* Not both, by (T). Work on the event in (R), and suppose that there is no path of the first kind. Let $A$ be the closure of the union of the left side $\ell_L$ and of all components of $\{F>0\}\cap D$ that meet $\ell_L$. $A$ is connected. It does not meet the right side $\ell_R$: a zero of $F$ on $\ell_R$ in the closure of a component of $\{F>0\}\cap D$ is a transversal crossing, so the component itself would meet $\ell_R$. Let $W$ be the component of $D\setminus A$ containing $\ell_R$, and $\beta$ its boundary relative to $D$. A disc is unicoherent, so $\beta$ is connected ($A$ is connected and $W$ is a component of its complement). The top side joins a point of $A$ to a point of $W$, so it meets $\beta$; so does the bottom side. At $z\in\beta$ we have $F(z)\le0$, since otherwise a neighbourhood of $z$ in $D$ would lie in $A$. By (R) there is $\delta_z>0$ such that $O_z:=\{F<0\}\cap D\cap B(z,\delta_z)$ is connected, contains $z$ in its closure, and meets a side of $D$ whenever $z$ lies on this side. For $z'\in\beta$ close to $z$ we have $O_z\cap O_{z'}\ne\emptyset$. Since $\beta$ is connected, $\bigcup_{z\in\beta}O_z$ is a connected subset of $\{F<0\}\cap D$; it is relatively open and meets the top and the bottom side. $\square$

## 3. Lemma 4, in quantitative form

**Proposition 3.1.** Let $\rho$ be comparable to the spectral measure of a nonnegative covariance and $\int|\omega|^2d\rho<\infty$. For all increasing events $E_1,\dots,E_k$
$$\mathbb P(E_1\cap\dots\cap E_k)\ge\prod_{i=1}^k\mathbb P(E_i)^{C_*},\qquad C_*=c_2/c_1 .\tag{3.1}$$
The same holds for decreasing events. In particular Lemma 4 holds with $\eta=q^{kC_*}$.

For $C_*=1$ this is positive association. The moment condition gives $\mathbb E|F(x)-F(y)|^2\le C|x-y|^2$, hence a continuous version of $F$.

**Step 1: a one-function inequality (reverse hypercontractivity from $L^p$ to $L^0$).** Let $0<p\le1$, $\theta=1-p$, let $T$ be a symmetric $n\times n$ matrix with $0\le T\le\theta I$, let $V,W$ be independent standard Gaussian vectors in $\mathbb R^n$ and $X=T^{1/2}V+(I-T)^{1/2}W$. Then for every Borel set $A\subset\mathbb R^n$ with $\mathbb P(X\in A)>0$
$$\mathbb E\log\mathbb P(X\in A\mid V)\ \ge\ \frac1p\log\mathbb P(X\in A).\tag{3.2}$$

*Proof.* If $p=1$, then $T=0$ and there is equality. Let $p<1$. First let $T=\theta I$, let $f$ be smooth with bounded derivatives and $0<\epsilon\le f\le1$. Let $P_sf(v)=\mathbb Ef(e^{-s}v+\sqrt{1-e^{-2s}}W)$, $L=\Delta-x\cdot\nabla$ its generator, $u=P_sf$, and choose $q(s)$ by $1-q(s)=(1-p)e^{2s}$ for $0\le s\le t$, where $e^{-2t}=1-p=\theta$. So $q$ decreases from $p$ to $0$ and $q'=-2(1-q)$. Put $N(s)=\frac1q\log\mathbb E u^q$. Since $\mathbb E u^{q-1}Lu=(1-q)\mathbb E u^{q-2}|\nabla u|^2$,
$$N'(s)=\frac{1}{\mathbb E u^q}\Big[\frac{q'}{q^2}\,\mathrm{Ent}(u^q)+(1-q)\,\mathbb E u^{q-2}|\nabla u|^2\Big],\qquad\mathrm{Ent}(u^q)=\mathbb E u^q\log u^q-\mathbb E u^q\log\mathbb E u^q .$$
By (LSI) with $h=u^{q/2}$, $\mathrm{Ent}(u^q)\le\frac{q^2}2\mathbb E u^{q-2}|\nabla u|^2$. As $q'<0$, the bracket is at least $(q'/2+1-q)\,\mathbb E u^{q-2}|\nabla u|^2=0$. So $N$ is nondecreasing, and letting $s\uparrow t$ (where $q\downarrow0$ and $u$ stays in $[\epsilon,1]$) we get $\mathbb E\log P_tf\ge\frac1p\log\mathbb E f^p$. Here $P_tf(V)=\mathbb E[f(X)\mid V]$.

For general $0\le T\le\theta I$ put $S=(T/\theta)^{1/2}$ and $M_Sg(v)=\mathbb E g(Sv+(I-S^2)^{1/2}W)$. Comparing covariances, $\mathbb E[f(X)\mid V]=M_S(P_tf)(V)$. By Jensen's inequality for the probability kernel $M_S$, and since $M_S$ preserves $\gamma$, $\mathbb E\log M_S(P_tf)\ge\mathbb E M_S(\log P_tf)=\mathbb E\log P_tf\ge\frac1p\log\mathbb E f^p$.

Finally let $f=1_A$. Take $f_j=(1-\frac1j)P_{1/j}1_A+\frac1j$. Then $f_j\to1_A$ in $L^2(\gamma)$, so $\mathbb E f_j^p\to\mathbb P(X\in A)$, and $\mathbb E[f_j(X)\mid V]\to\mathbb P(X\in A\mid V)$ in $L^2$, almost surely along a subsequence. The functions $-\log\mathbb E[f_j(X)\mid V]$ are $\ge0$, so Fatou's lemma gives $\mathbb E(-\log\mathbb P(X\in A\mid V))\le\liminf\mathbb E(-\log\mathbb E[f_j(X)\mid V])\le-\frac1p\log\mathbb P(X\in A)$. $\square$

**Step 2: finitely many points.** Let $x_1,\dots,x_n\in\mathbb R^2$, $\mathbf F=(F(x_1),\dots,F(x_n))$, $K=(\kappa(x_a-x_b))$, $K_0=(\kappa_0(x_a-x_b))$. Integrating $|\sum\xi_ae^{i\langle x_a,\omega\rangle}|^2$ against $c_1\rho_0\le\rho\le c_2\rho_0$ gives $c_1K_0\le K\le c_2K_0$ as quadratic forms. Put $p=c_1/c_2$. Then $K_1:=K-c_1K_0$ satisfies
$$0\le K_1\le K-\tfrac{c_1}{c_2}K=(1-p)K .$$
Write $\mathbf F=\sqrt{c_1}\,\mathbf F_0+\mathbf F_1$ in law, with independent centred Gaussian vectors with covariances $K_0$, $K_1$. Let $E_1,\dots,E_k\subset\mathbb R^n$ be increasing Borel sets, and $g_i=\mathbb P(\mathbf F\in E_i\mid\mathbf F_1)$. Assume $\mathbb P(\mathbf F\in E_i)>0$ (otherwise nothing is to be proved).
- Given $\mathbf F_1=w$, the sets $\{y:\sqrt{c_1}y+w\in E_i\}$ are increasing and $\mathbf F_0$ has covariances $\kappa_0(x_a-x_b)\ge0$. By (P), $\mathbb P(\mathbf F\in\bigcap E_i\mid\mathbf F_1)\ge\prod_ig_i$.
- By Jensen's inequality, $\mathbb E\prod_ig_i=\mathbb E\exp\sum_i\log g_i\ge\exp\sum_i\mathbb E\log g_i$.
- By Step 1, $\mathbb E\log g_i\ge\frac1p\log\mathbb P(\mathbf F\in E_i)$. Indeed $K_1=K^{1/2}TK^{1/2}$ with $0\le T\le(1-p)I$, where $T$ vanishes on $\ker K$ (this is the meaning of $0\le K_1\le(1-p)K$). With $V,W,X$ as in Step 1, the pair $(K^{1/2}T^{1/2}V,\ K^{1/2}X)$ has the law of $(\mathbf F_1,\mathbf F)$. The conditional probability of $\{K^{1/2}X\in E_i\}$ given $V$ depends only on $K^{1/2}T^{1/2}V$, so it equals $g_i$.

Together: $\mathbb P(\mathbf F\in\bigcap E_i)\ge\prod_i\mathbb P(\mathbf F\in E_i)^{1/p}$, which is (3.1).

**Step 3: general increasing events.** Let $\mathcal L_0$ be the lattice of finite unions and intersections of the basic events $\{F(x)>t\}$, $\{F(x)\ge t\}$. Step 2 gives (3.1) for events in $\mathcal L_0$. Both sides of (3.1) are continuous along monotone sequences in each $E_i$. Fix $E_2,\dots,E_k\in\mathcal L_0$: the class of $E_1$ for which (3.1) holds contains $\mathcal L_0$ and is closed under monotone limits, so it contains the monotone class generated by $\mathcal L_0$, which is $\mathcal M$ (the monotone class generated by a lattice is closed under finite, hence countable, unions and intersections). Repeating this for $E_2,\dots,E_k$ one after the other proves (3.1) on $\mathcal M$. For decreasing events apply this to $-F\sim F$. $\square$

**Corollary 3.2 (two arcs).** If $E,E'$ are increasing and $\mathbb P(E\cup E')\ge1-\varepsilon$, then $\max(\mathbb P(E),\mathbb P(E'))\ge1-\varepsilon^{1/(2C_*)}$. *Proof.* $E^c,E'^c$ are decreasing and $\varepsilon\ge\mathbb P(E^c\cap E'^c)\ge(\mathbb P(E^c)\mathbb P(E'^c))^{C_*}\ge\min(\mathbb P(E^c),\mathbb P(E'^c))^{2C_*}$. $\square$

## 4. Theorem 1

**4.1 Reduction.** It is enough to prove that almost surely $\{F>0\}$ has no unbounded component. Then the same holds for $\{F<0\}$, as $-F\sim F$, so all components of $\mathbb R^2\setminus Z(F)$ are bounded. *Level sets.* Let $\Gamma$ be an unbounded component of $\{F=a\}$. If $a>0$, then $\Gamma$ is a connected subset of $\{F>0\}$, so it lies in an unbounded component of $\{F>0\}$; if $a<0$, in one of $\{F<0\}$. This excludes all $a\ne0$ on one event of probability one. If $a=0$, then on the event that $\nabla F\ne0$ on $Z(F)$ every $z\in\Gamma$ has a disc $B(z,\delta_z)$ in which $\{F>0\}$ is connected and has $z$ in its closure. As in the proof of (D), the union of the sets $\{F>0\}\cap B(z,\delta_z)$, $z\in\Gamma$, is connected, because $\Gamma$ is connected; it is unbounded. So again $\{F>0\}$ would have an unbounded component.

**4.2 Set-up for a contradiction.** Suppose $\mathbb P(\{F>0\}\text{ has an unbounded component})>0$. The event is translation invariant, so its probability is 1 by (E). Let $\Lambda=[-n,n]^2$, $B_N=[-N,N]^2$. For a closed arc $\gamma\subset\partial\Lambda$ let
$$E^{+}(\gamma)=\{\text{for every }N>n\text{ a path in }\{F>0\}\cap(B_N\setminus\mathrm{int}\Lambda)\text{ joins }\gamma\text{ to }\partial B_N\},$$
and let $E^-(\gamma)$ be the same event for $\{F<0\}$. $E^+(\gamma)$ is increasing: a path in the relatively open set $\{F>0\}\cap(B_N\setminus\mathrm{int}\Lambda)$ can be replaced by a polygonal path with vertices in a fixed countable dense set (dense also in $\gamma$ and in $\partial B_N$), so the event is a countable intersection of countable unions of events $\{F>0\text{ on }K\}$. Also $\mathbb P(E^+(\gamma))=\mathbb P(E^-(\gamma))$.

If an unbounded component $U$ of $\{F>0\}$ meets $\Lambda$, then $E^+(\partial\Lambda)$ occurs: join a point of $U\cap\Lambda$ to $\partial B_N$ in $U$ and start at the last exit from $\Lambda$. So $\varepsilon_n:=1-\mathbb P(E^+(\partial\Lambda))\to0$ as $n\to\infty$.

**4.3 Splitting an arc.** *Claim: let $\gamma\subset\partial\Lambda$ be a closed arc (or $\partial\Lambda$ itself) with $\mathbb P(E^+(\gamma))\ge1-\varepsilon$. Then $\gamma$ is the union of two closed arcs $\gamma',\gamma''$ with a common end point and $\mathbb P(E^+(\gamma')),\mathbb P(E^+(\gamma''))\ge1-\varepsilon^{1/(2C_*)}$.*

Parametrize $\gamma$ by $[0,1]$ and let $\gamma'_t,\gamma''_t$ be the images of $[0,t]$, $[t,1]$. Put $p'(t)=\mathbb P(E^+(\gamma'_t))$ (nondecreasing), $p''(t)=\mathbb P(E^+(\gamma_t''))$ (nonincreasing), $\varepsilon_1=\varepsilon^{1/(2C_*)}\ge\varepsilon$. Let $E^+(\gamma;N)$ be the event in the definition of $E^+(\gamma)$ for a single $N$. These events decrease in $N$, so $E^+(\gamma)=E^+(\gamma'_t)\cup E^+(\gamma''_t)$, and Corollary 3.2 gives $\max(p'(t),p''(t))\ge1-\varepsilon_1$ for all $t$. Let $t^*=\sup\{t:p''(t)\ge1-\varepsilon_1\}$ (the set contains $t=0$). *$p''$ is left continuous:* let $e$ be the point with parameter $t^*$; almost surely $F(e)\ne0$. If $E^+(\gamma''_t)$ occurs for all $t<t^*$ and $F(e)>0$, then $F>0$ on the part of $\gamma$ with parameters in $[t,t^*]$ for some $t<t^*$, so a path that starts there can be started at $e\in\gamma''_{t^*}$; if $F(e)<0$, then no path starts on that part. In both cases $E^+(\gamma''_{t^*})$ occurs. In the same way $p'$ is right continuous. So $p''(t^*)\ge1-\varepsilon_1$, and $p'(t^*)\ge1-\varepsilon_1$, because $p''(t)<1-\varepsilon_1$ for $t>t^*$ (and if $t^*=1$, then $p'(1)\ge1-\varepsilon$).

**4.4 Four arcs.** Apply 4.3 to $\partial\Lambda$ and then to each of the two arcs. This gives closed arcs $\gamma_1,\gamma_2,\gamma_3,\gamma_4$ in cyclic order that cover $\partial\Lambda$, with $\mathbb P(E^+(\gamma_i))\ge1-\varepsilon'$, $\varepsilon'=\varepsilon_n^{1/(4C_*^2)}$, and by symmetry $\mathbb P(E^-(\gamma_i))\ge1-\varepsilon'$. For $n$ large, $4\varepsilon'<1$. So with positive probability
$$E^+(\gamma_1)\cap E^-(\gamma_2)\cap E^+(\gamma_3)\cap E^-(\gamma_4)\tag{4.1}$$
occurs together with (U) for $\{F>0\}$ and $\{F<0\}$ and with (R) for all $B_N$, $N\in\mathbb N$, and for the sides of $\Lambda$.

**4.5 Contradiction.** Fix a realization as in (4.1). Only finitely many components of $\{F>0\}\setminus\mathrm{int}\Lambda$ meet $\partial\Lambda$, so one of them, $U_1$, meets $\gamma_1$ and is unbounded. In the same way we get unbounded components $U_3$ of $\{F>0\}\setminus\mathrm{int}\Lambda$ meeting $\gamma_3$, and $V_2,V_4$ of $\{F<0\}\setminus\mathrm{int}\Lambda$ meeting $\gamma_2$ and $\gamma_4$. Choose $a_1\in U_1\cap\gamma_1$, $b_2\in V_2\cap\gamma_2$, $a_3\in U_3\cap\gamma_3$, $b_4\in V_4\cap\gamma_4$. Because of the signs the $a$'s differ from the $b$'s, and $a_1,b_2,a_3,b_4$ are in cyclic order on $\partial\Lambda$.

*(a) $U_1\ne U_3$ and $V_2\ne V_4$.* Suppose $U_1=U_3$. (If $a_1=a_3$, this point would be the whole arc $\gamma_2$ or $\gamma_4$ and also contain $b_2$ or $b_4$, impossible.) Let $\sigma\subset\{F>0\}\setminus\mathrm{int}\Lambda$ be a simple path from $a_1$ to $a_3$ and $\chi$ an open simple curve in $\mathrm{int}\Lambda$ from $a_1$ to $a_3$. $J=\sigma\cup\chi$ is a Jordan curve. The two components of $\mathrm{int}\Lambda\setminus\chi$ lie on different sides of $J$ (every point of $\chi$ is a boundary point of both sides), and $b_2$, $b_4$ are in the closures of different ones; as $b_2,b_4\notin J$, they lie on different sides of $J$. $V_2$ and $V_4$ are connected, disjoint from $J$ and unbounded, so both lie in the unbounded component of $\mathbb R^2\setminus J$. This is a contradiction. The second statement is proved in the same way.

*(b)* By (U), $U_1$ and $U_3$ lie in the same component of $\{F>0\}$, so there is a path $P^+\subset\{F>0\}$ from $a_1$ to $a_3$. In the same way there is a path $P^-\subset\{F<0\}$ from $b_2$ to $b_4$. Take $N$ with $P^\pm\subset\mathrm{int}B_N$. Let $r_1\subset U_1$ be a simple path from $a_1$ to $\partial B_N$ that meets $\partial B_N$ only in its end point $c_1$, and define $r_3\subset U_3$ (end point $c_3$), $q_2\subset V_2$ (end point $d_2$), $q_4\subset V_4$ (end point $d_4$) in the same way. By (a) these four paths are pairwise disjoint.

*(c) $c_1,c_3$ separate $d_2,d_4$ on $\partial B_N$.* Otherwise let $\delta$ be the arc of $\partial B_N$ between $c_1$ and $c_3$ that contains neither $d_2$ nor $d_4$, and let $\delta'$ be a curve from $c_1$ to $c_3$ outside $B_N$. Then $J'=\chi\cup r_1\cup\delta'\cup r_3$ is a Jordan curve that meets $\partial B_N$ only in $c_1,c_3$, and $b_2,b_4$ lie on different sides of it, as in (a). But $q_2$, the open arc $\partial B_N\setminus\delta$ and $q_4$ join $b_2$ to $b_4$ without meeting $J'$. Contradiction.

*(d)* $r_1\cup P^+\cup r_3\subset B_N\cap\{F>0\}$ contains a path from $c_1$ to $c_3$, and $q_2\cup P^-\cup q_4\subset B_N\cap\{F<0\}$ a path from $d_2$ to $d_4$. By (c) and (T) they intersect, which is impossible. So almost surely $\{F>0\}$ has no unbounded component. $\square$

## 5. Corollary 2

*A general remark.* If $\rho$ has a density $f$ with $c\,f_0\le f\le C\,f_0$, where $f_0\ge0$ is even, integrable and has a nonnegative Fourier transform, then $\rho$ is comparable, with $\rho_0=f_0\,d\omega$.

**(i)** $f_0(\omega)=(1+|\omega|^2)^{-N}=\frac1{\Gamma(N)}\int_0^\infty t^{N-1}e^{-t}e^{-t|\omega|^2}dt$ is a mixture of Gaussians, so its Fourier transform is positive. $\int|\omega|^8f_0<\infty$ iff $2N-8>2$, i.e. $N>5$. $\rho$ has no atoms, and $f$ is bounded below near $0$. So (S) holds and Theorem 1 applies.

**(ii)** Let $g$ be the spectral density of $h$, $0\le g\le G$, $g=0$ for $|\omega|>R$. The density of $F$ is $f=g+\varepsilon^2(1+|\omega|^2)^{-6}$, and $\varepsilon^2(1+|\omega|^2)^{-6}\le f\le(G(1+R^2)^6+\varepsilon^2)(1+|\omega|^2)^{-6}$. This is case (i) with $N=6$.

**(iii)** *The covariance.* With $\varphi(\omega)=\frac1{2\pi}e^{-|\omega|^2/2}$ we have $e^{-|x|^2/2}=\int e^{i\langle x,\omega\rangle}\varphi$ and $|x|^2e^{-|x|^2/2}=\int e^{i\langle x,\omega\rangle}(-\Delta\varphi)$, $\Delta\varphi=(|\omega|^2-2)\varphi$. So $(b-|x|^2)e^{-|x|^2/2}$ has the spectral density $(b-2+|\omega|^2)\varphi(\omega)$, which is nonnegative iff $b\ge2$. For $b>2$ it is comparable to $(1+|\omega|^2)e^{-|\omega|^2/2}$, i.e. $k=1$.

*The comparison density for real $k\ge0$.* Let $g(\omega)=(1+|\omega|^2)^{k/2}e^{-|\omega|^2}$ and $f_0=g*g$. The Fourier transform of $f_0$ is the square of the Fourier transform of $g$, which is real because $g$ is even. So it is $\ge0$. With the variables $\omega/2\pm v$ and $|\omega/2+v|^2+|\omega/2-v|^2=\frac12|\omega|^2+2|v|^2$,
$$f_0(\omega)=e^{-|\omega|^2/2}\int\big[(1+|\tfrac\omega2+v|^2)(1+|\tfrac\omega2-v|^2)\big]^{k/2}e^{-2|v|^2}dv .$$
From $1+|\frac\omega2\pm v|^2\le2(1+|\omega|^2)(1+|v|^2)$ we get $f_0\le C_k(1+|\omega|^2)^ke^{-|\omega|^2/2}$. For $|v|\le1$ we have $1+|\frac\omega2\pm v|^2\ge c(1+|\omega|^2)$ (for $|\omega|\ge4$ because $|\frac\omega2\pm v|\ge\frac{|\omega|}4$, for $|\omega|\le4$ trivially), so $f_0\ge c_k(1+|\omega|^2)^ke^{-|\omega|^2/2}$. Hence $\rho$ is comparable to $f_0\,d\omega$. (S) is clear. $\square$

(A mixture of centred Gaussians cannot be used here when $k>0$; the covariance with density exactly $(1+|\omega|^2)e^{-|\omega|^2/2}$ is itself negative for large $|x|$.)

## 6. Theorem 3

The scheme below (the function $\alpha_s$ and the alternation between scales) is Tassion's approach to the Russo-Seymour-Welsh theorem, reconstructed here from memory; the point is that positive association enters only through (3.1) for boundedly many events at a time.

**6.1 Set-up.** The law of $F$ is invariant under translations, the reflections in both coordinate axes and in the diagonal (these generate all symmetries of a square), and $F\mapsto-F$. All constants $c_X,c_3,c_4,\dots$ in 6.2-6.5 depend only on $C_*$. (3.1) is applied to boundedly many increasing events.

For $s>0$ let $B_s=[-\frac s2,\frac s2]^2$ (only in this section), and let $f_s(\varrho)$ be the probability that $\{F>0\}$ joins the left and the right side of $[0,\varrho s]\times[0,s]$ inside this rectangle. By (D), $F\sim-F$ and the symmetry in the diagonal, $f_s(1)=1-f_s(1)$, so
$$f_s(1)=\tfrac12\qquad(s>0).\tag{6.1}$$
By the same argument $f_s(\varrho)=1-f_{\varrho s}(1/\varrho)$.

For $0\le\alpha\le\beta\le\frac s2$ let $H_s(\alpha,\beta)$ be the event that a path in $\{F>0\}\cap B_s$ joins the left side of $B_s$ to $\{\frac s2\}\times[\alpha,\beta]$, and $h_s(\alpha,\beta)$ its probability. As in 4.3, $h_s(0,\alpha)$ and $h_s(\alpha,\frac s2)$ are continuous in $\alpha$, since $F(\frac s2,\alpha)\ne0$ almost surely. By (6.1) and reflection, $h_s(0,\frac s2)\ge\frac14$. Put
$$\varphi_s(\alpha)=h_s(0,\alpha)-h_s(\alpha,\tfrac s2)\ \text{(continuous, nondecreasing, }\varphi_s(0)\le0),\qquad\alpha_s=\max\{\alpha\in[0,\tfrac s4]:\varphi_s(\alpha)\le\tfrac18\}.$$
Then $\alpha_s>0$ and
- (P1) $h_s(\alpha_s,\frac s2)\ge\frac1{16}$, because $h_s(0,\alpha_s)+h_s(\alpha_s,\frac s2)\ge\frac14$ and $h_s(0,\alpha_s)\le h_s(\alpha_s,\frac s2)+\frac18$;
- (P2) if $\alpha_s<\alpha\le\frac s4$, then $h_s(0,\alpha)>\frac18+h_s(\alpha,\frac s2)$; if $\alpha_s<\frac s4$, then $h_s(0,\alpha_s)\ge\frac18$.

**6.2 The X-event.** Let $X_s$ be the event that a connected subset of $\{F>0\}\cap B_s$ meets the four segments $\{\pm\frac s2\}\times[\alpha_s,\frac s2]$, $\{\pm\frac s2\}\times[-\frac s2,-\alpha_s]$. Then $\mathbb P(X_s)\ge c_X>0$. Indeed, consider $H_s(\alpha_s,\frac s2)$, its images under the reflections in the two axes and under both, and the event that $\{F>0\}$ joins top and bottom of $B_s$. The probabilities are at least $\frac1{16}$ (four times) and $\frac12$. If all five occur, each of the four paths joins the left and the right side, so by (T) it meets the path from top to bottom.

**6.3 Good scales.** *Lemma 6.1. If $\alpha_s\le2\alpha_{2s/3}$, then $f_s(\frac43)\ge c_3$.*

*Case $\alpha_s=\frac s4$* (no condition on $\alpha_{2s/3}$ is needed). On $X_s$ shifted by $(0,\frac{js}2)$, $j=0,1,2$, there is a path $\xi_j$ in $B_s+(0,\frac{js}2)$ from $(-\frac s2,y_j^-)$ to $(-\frac s2,y_j^+)$, $y_j^-\in[-\frac s2,-\frac s4]+\frac{js}2$, $y_j^+\in[\frac s4,\frac s2]+\frac{js}2$. Then $y_j^-<y_{j+1}^-\le y_j^+<y_{j+1}^+$. By (T) in a large rectangle with left side on $\{x_1=-\frac s2\}$, $\xi_j$ meets $\xi_{j+1}$. So $\{F>0\}$ joins bottom and top of $[-\frac s2,\frac s2]\times[-\frac s4,\frac{5s}4]$. By (3.1) and the symmetry in the diagonal, $f_s(\frac43)\ge f_s(\frac32)\ge c_X^{3C_*}$.

*Case $\alpha_s<\frac s4$.* Let $a=\alpha_s$, $s'=\frac{2s}3$, $a'=\alpha_{s'}$, $a\le2a'$, $Q=[\frac s2,\frac s2+s']\times[\frac a2-\frac{s'}2,\frac a2+\frac{s'}2]$. Consider
- $E_1$: a path $\pi_1$ in $\{F>0\}\cap([\frac s2,\frac{3s}2]\times[-\frac s2,\frac s2])$ joins the side $x_1=\frac{3s}2$ to $\{\frac s2\}\times[0,a]$ (reflected $H_s(0,a)$, probability $\ge\frac18$);
- $E_2$: $X_{s'}$ shifted to $Q$: a component $\Xi$ of $\{F>0\}\cap Q$ (which is path connected) meets both vertical sides of $Q$ at heights $\ge\frac a2+a'\ge a$ and at heights $\le\frac a2-a'\le0$ (probability $\ge c_X$);
- $E_3$: a path $\pi_3$ in $\{F>0\}\cap([\frac s6,\frac{7s}6]\times[-\frac s2,\frac s2])$ joins the side $x_1=\frac s6$ to $\{\frac{7s}6\}\times[0,a]$ (shifted $H_s(0,a)$, probability $\ge\frac18$).

Note that $\frac s2+s'=\frac{7s}6$. $\Xi$ contains a path in $Q$ between two points of $\{x_1=\frac s2\}$ at heights $\ge a$ and $\le0$. $\pi_1$ starts between them on this line, stays in $x_1\ge\frac s2$ and ends at $x_1=\frac{3s}2$, to the right of $Q$. By (T), applied in $[\frac s2,\frac{3s}2]\times[-s,s]$, $\pi_1$ meets $\Xi$. By reflection, $\pi_3$ meets $\Xi$. Since $a\le\frac s4$, $Q$ lies in $\{|x_2|\le\frac s8+\frac s3<\frac s2\}$. So $\pi_1\cup\Xi\cup\pi_3$ joins the left and right side of $[\frac s6,\frac{3s}2]\times[-\frac s2,\frac s2]$, a rectangle of size $\frac{4s}3\times s$. By (3.1), $f_s(\frac43)\ge(c_X/64)^{C_*}$. $\square$

*Longer rectangles.* If $f_s(\frac43)\ge c$, then $f_s(\frac{4+j}3)\ge(c^{j+1}2^{-j})^{C_*}$, $j\ge1$: take horizontal crossings of $[\frac{is}3,\frac{is}3+\frac{4s}3]\times[0,s]$, $0\le i\le j$, and vertical crossings of the $j$ squares $[\frac{(i+1)s}3,\frac{(i+1)s}3+s]\times[0,s]$, $0\le i<j$; the horizontal crossings number $i$ and $i+1$ both cross the $i$-th square and meet its vertical crossing. So there is a function $c(\varrho)>0$, depending only on $C_*$, with
$$f_s(\tfrac43)\ge c_3\ \Longrightarrow\ f_s(\varrho)\ge c(\varrho)\quad\text{for all }\varrho>0.\tag{6.2}$$

**6.4 Rings.** For $z\in\mathbb R^2$, $t>0$ let $A(z,t)=z+[-\frac{3t}2,\frac{3t}2]^2\setminus(-\frac t2,\frac t2)^2$ and let $O(z,t)$ be the event that each of the four rectangles of size $3t\times t$ or $t\times3t$ in $A(z,t)$ along its outer sides is crossed by $\{F>0\}$ in the long direction. $\mathbb P(O(z,t))\ge f_t(3)^{4C_*}$. The crossings of two neighbouring rectangles meet in the common corner square, by (T). Consequences:
- (O1) $\{F>0\}\cap A(z,t)$ contains a closed curve with winding number $\pm1$ around the points of $z+(-\frac t2,\frac t2)^2$: join points of the four intersections along the crossings; inside each (convex) rectangle the piece is homotopic to a segment, which gives a quadrilateral around the inner square. So every path from a point of $z+[-\frac t2,\frac t2]^2$ to a point outside $z+[-\frac{3t}2,\frac{3t}2]^2$ meets $\{F>0\}\cap A(z,t)$ in a point of this curve.
- (O2) $\{F>0\}$ contains a path $\varkappa$ in the half $\mathbb D=z+[-\frac{3t}2,0]\times[-\frac{3t}2,\frac{3t}2]$ of the big square, from $z+\{0\}\times[\frac t2,\frac{3t}2]$ to $z+\{0\}\times[-\frac{3t}2,-\frac t2]$: follow the upper crossing from the left side to its first point on $\{x_1=z_1\}$, the same for the lower one; both meet the left crossing.

**6.5 Propagation.** *Lemma 6.2. There is $c_4>0$ such that: if $f_r(\frac43)\ge c_3$, $t\ge4r$ and $\alpha_t<r$, then $\mathbb P(O(z,t))\ge c_4$.*

*Proof.* $\alpha_t<r\le\frac t4$, so by (P2) $h_t(0,r)\ge\frac18$. Let $z=(\frac t2,\frac r2)$. Consider a path in $B_t$ from its left side to $S=\{\frac t2\}\times[0,r]$, the reflected event in $[\frac t2,\frac{3t}2]\times[-\frac t2,\frac t2]$, and $O(z,r)$, which has probability at least $c(3)^{4C_*}$ by (6.2). $S$ lies in the closed inner square of $A(z,r)$, and the paths start outside the big square since $t>\frac{3r}2$. By (O1) both paths meet the closed curve. The ring lies in $\{|x_2|\le2r\}\subset\{|x_2|\le\frac t2\}$. So $\{F>0\}$ joins the left and right side of $[-\frac t2,\frac{3t}2]\times[-\frac t2,\frac t2]$, and $f_t(2)$ is bounded below by (3.1). By (6.2) (with this lower bound for $f_t(\frac43)\ge f_t(2)$ in place of $c_3$) $f_t(3)$ is bounded below. $\square$

**Mixing (M).** There are $d_0,C_M$, depending only on the law of $F$, with the following property. Let $D_1$ be the union of $m\ge1$ disjoint rings $A(z,t)$ with the same centre, $D_2$ another such ring, $\operatorname{dist}(D_1,D_2)\ge d\ge d_0$, and let $D_1\cup D_2$ lie in a square of side $R\ge1$. Let $A_i$ be an event determined by the crossings in the long direction, by $\{F>0\}$ (or in all cases by $\{F<0\}$), of the $3t\times t$ and $t\times3t$ rectangles of the rings in $D_i$. Then
$$|\mathbb P(A_1\cap A_2)-\mathbb P(A_1)\mathbb P(A_2)|\le C_M\,m\,R^4\sup_{|x|\ge d}|\kappa(x)| .$$
This is Corollary 1.2 of Beliaev-Muirhead-Rivera; the comparison with the source is in Section 9.

Let $t_i=4^ir$, and let $O_i$ be the event $O(z,t_i)$, or for all $i$ the same event for $\{F<0\}$. The ring $A(z,t_j)$ has distance $\frac{t_j}2-\frac{3t_{j-1}}2=\frac{t_j}8$ from $z+[-\frac{3t_{j-1}}2,\frac{3t_{j-1}}2]^2$, which contains the rings $A(z,t_i)$, $i<j$. So with $|\kappa(x)|\le C|x|^{-\beta}$, for $r\ge r_0$ ($r_0$ depends on $d_0$) and $j\ge1$,
$$\mathbb P\Big(\bigcap_{i\le j}O_i^c\Big)\le\mathbb P\Big(\bigcap_{i<j}O_i^c\Big)\,\mathbb P(O_j^c)+C\,(j+1)\,t_j^{4-\beta}.\tag{6.3}$$

*Lemma 6.3. There is $C_1$, and $r_0$ can be chosen so large, that for every $r\ge r_0$ with $f_r(\frac43)\ge c_3$ there is $t\in[4r,C_1r]$ with $\alpha_t\ge r$.*

*Proof.* Let $J$ be such that $(1-c_4)^J<\frac1{16}$, $t_j=4^jr$ ($1\le j\le J$), $T=4t_J$, $C_1=4^{J+1}$. Suppose that $\alpha_t<r$ for $t=t_1,\dots,t_J,T$. Since $\alpha_T<r\le\frac T4$, (P2) gives
$$\tfrac18<h_T(0,r)-h_T(r,\tfrac T2)\le\mathbb P\big(H_T(0,r)\setminus H_T(r,\tfrac T2)\big).$$
Let $z=(\frac T2,\frac r2)$. *If $H_T(0,r)$ and some $O(z,t_j)$, $1\le j\le J$, occur, then $H_T(r,\frac T2)$ occurs.* Let $\pi$ be a path in $B_T$ from the left side to a point of $S=\{\frac T2\}\times[0,r]$, and let $\varkappa$ be the path of (O2) for the ring $A(z,t_j)$. The half square $\mathbb D$ of (O2) lies in $B_T$, because $\frac r2+\frac{3t_j}2\le\frac T2=2t_J$. The end points of $\varkappa$ are on the right side of $B_T$, at heights in $[\frac r2+\frac{t_j}2,\frac r2+\frac{3t_j}2]\subset[r,\frac T2]$ and at heights $\le\frac r2-\frac{t_j}2<0$. So on $\partial B_T$ the end point of $\pi$ in $S$ lies between the end points of $\varkappa$, and the starting point of $\pi$ is on the left side. By (T) in $B_T$, $\pi$ meets $\varkappa$. Following $\varkappa\subset B_T$ to its upper end point we see that $H_T(r,\frac T2)$ occurs.

Therefore $\frac18<\mathbb P(\bigcap_{j\le J}O(z,t_j)^c)$. By Lemma 6.2 $\mathbb P(O(z,t_j))\ge c_4$ for $j\le J$, and by (6.3), used for $j=2,\dots,J$, the right side is at most $(1-c_4)^J+C\sum_{j\le J}(j+1)t_j^{4-\beta}<\frac1{16}+C'r^{4-\beta}$. This is less than $\frac18$ for $r\ge r_0$, as $\beta>4$. Contradiction. $\square$

*Lemma 6.4. There are $C_2$ and a sequence $r_1<r_2<\dots$, $r_1\ge r_0$, $r_{i+1}\le C_2r_i$, $r_i\to\infty$, with $f_{r_i}(\frac43)\ge c_3$.*

*Proof.* Let $t>0$ and $s_i=(\frac32)^it$. If $f_{s_i}(\frac43)<c_3$ for $1\le i\le m$, then by Lemma 6.1 $\alpha_{s_i}>2\alpha_{s_{i-1}}$, so $2^m\alpha_t<\alpha_{s_m}\le\frac14(\frac32)^mt$, i.e. $(\frac43)^m<\frac t{4\alpha_t}$. So for every $t$ there is $i\le1+\log(\frac t{4\alpha_t})/\log\frac43$, $i\ge1$, with $f_{s_i}(\frac43)\ge c_3$. Starting with any $t\ge r_0$ we get $r_1$. Given $r_i$, Lemma 6.3 gives $t\in[4r_i,C_1r_i]$ with $\alpha_t\ge r_i\ge t/C_1$, so there is $r_{i+1}=(\frac32)^{i'}t$ with $i'$ bounded in terms of $C_1$. $\square$

**6.6 Crossing probabilities.** Let $s\ge r_1$ and $r_i\le s<r_{i+1}\le C_2r_i$. A horizontal crossing of $[0,\varrho s]\times[0,r_i]$ is one of $[0,\varrho s]\times[0,s]$, so $f_s(\varrho)\ge f_{r_i}(\varrho s/r_i)\ge f_{r_i}(C_2\varrho)\ge c(C_2\varrho)$ by (6.2), because $f_{r_i}(\cdot)$ is nonincreasing. This is the lower bound, for every $\varrho>0$ and $s\ge r_1$. The upper bound follows from $f_s(\varrho)=1-f_{\varrho s}(1/\varrho)$, for $s\ge r_1\max(1,1/\varrho)$. $\square$

**6.7 The domain of the origin.** By 6.6, $\mathbb P(O(0,t))\ge c_5$ for all $t\ge r_1$. Let $O^-(0,t)$ be the same event for $\{F<0\}$, $t_j=4^jr_1$, $u_j=\mathbb P(\bigcap_{i\le j}O^-(0,t_i)^c)$. By (6.3) (for $-F\sim F$) $u_j\le(1-c_5)u_{j-1}+C(j+1)4^{-(\beta-4)j}$, hence $u_j\le C(j+1)^2\vartheta^j$ with $\vartheta=\max(1-c_5,4^{-(\beta-4)})<1$.

Let $R$ be large and let $j$ be maximal with $\frac3{\sqrt2}t_j\le\frac R2$, so $4^j\ge cR$. If $F(0)>0$ and $O^-(0,t_i)$ occurs for some $i\le j$, then by (O1) (for $-F$) $G_0$ is contained in $[-\frac{3t_i}2,\frac{3t_i}2]^2$, so all points of $G_0$ have distance at most $\frac R2$ from $0$ and $\operatorname{diam}G_0\le R$. So $\mathbb P(\operatorname{diam}G_0>R,\ F(0)>0)\le u_j\le C'R^{-c'}$. The case $F(0)<0$ is the same by symmetry. Since $\operatorname{vol}(G_0)\le\pi(\operatorname{diam}G_0)^2$, $\mathbb P(\operatorname{vol}(G_0)>t)\le\mathbb P(\operatorname{diam}G_0>\sqrt{t/\pi})\le C't^{-c'/2}$. Enlarging $C'$ covers all $R,t\ge1$. $\square$

## 7. Corrections, degenerate cases, limits of the hypotheses

**7.1 A clarification for Theorem 3.** "This applies to the covariances in Corollary 2(iii)" is correct for $\kappa(x)=(b-|x|^2)e^{-|x|^2/2}$, $b>2$: it is isotropic, and it and its derivatives decay faster than any power. It is not correct for all fields of the second sentence of Corollary 2(iii), where only $c\,g_k\le f\le C\,g_k$ is assumed, $g_k(\omega)=(1+|\omega|^2)^ke^{-|\omega|^2/2}$:
- $f=g_k(1+\frac12\mathbf 1_{\{|\omega|<1\}})$ is isotropic, but the jump on $|\omega|=1$ gives $\kappa$ a term of order $|x|^{-3/2}\cos(|x|-\frac{3\pi}4)$, so $|\kappa(x)|\le C|x|^{-\beta}$ fails for $\beta>\frac32$;
- $f=g_k(1+\frac12\mathbf 1_{\{\omega_1\omega_2>0\}})$ is even, but the law of $F$ is not invariant under $(x_1,x_2)\mapsto(-x_1,x_2)$.

Theorem 1 applies to both. Suggested wording: "This applies to $\kappa(x)=(b-|x|^2)e^{-|x|^2/2}$, $b>2$, and to the other fields of Corollary 2(iii) that satisfy the symmetry and decay conditions."

**7.2 What comparability excludes.** Let $\rho\ne0$ be comparable to $\rho_0$ with $\kappa_0\ge0$. Then there are $c,C>0$ such that for $0<\epsilon\le1$ and all $\omega_0\in\mathbb R^2$
$$\rho(B(0,\epsilon))\ge c\,\epsilon^2,\qquad\rho(B(\omega_0,\epsilon))\le C\,\rho(B(0,2\epsilon)).\tag{7.1}$$
*Proof.* It is enough to treat $\rho_0$. Let $\Psi_\epsilon=\mathbf 1_{B(0,\epsilon)}*\mathbf 1_{B(0,\epsilon)}$. Then $\Psi_\epsilon(\omega)=\int e^{i\langle x,\omega\rangle}\psi_\epsilon(x)dx$ with $\psi_\epsilon\ge0$ integrable, $\psi_\epsilon(x)=\epsilon^4\psi_1(\epsilon x)$, $\psi_1(0)>0$, $\Psi_\epsilon=0$ outside $B(0,2\epsilon)$, $\Psi_\epsilon\le\pi\epsilon^2$, and $\Psi_\epsilon\ge c\epsilon^2$ on $B(0,\epsilon)$. As $\kappa_0\ge0$,
$$\int\Psi_\epsilon(\omega-\omega_0)d\rho_0(\omega)=\int\psi_\epsilon(x)e^{-i\langle x,\omega_0\rangle}\kappa_0(x)dx\le\int\psi_\epsilon\kappa_0\,dx=\int\Psi_\epsilon d\rho_0,$$
which gives the second inequality. The right side is at most $\pi\epsilon^2\rho_0(B(0,2\epsilon))$, and at least $\epsilon^4\int_{|x|\le\delta}\psi_1(\epsilon x)\kappa_0(x)dx\ge c\,\epsilon^4$, since $\kappa_0$ is continuous and $\kappa_0(0)>0$. This gives the first one (with $2\epsilon$ in place of $\epsilon$). $\square$

So fields with $\rho=0$ near the origin (for instance the random plane wave, where $\rho$ lives on a circle) are not covered, nor is $b=2$ in Corollary 2(iii): there the density is $|\omega|^2\varphi(\omega)$, $\rho(B(0,\epsilon))\asymp\epsilon^4$, and both (S) and comparability fail.

**7.3 Lemma 4 is false in these cases, and under (S) alone.** *Claim. Suppose that there is $\eta>0$ with $\mathbb P(E_1\cap E_2)\ge\eta$ for all increasing events with $\mathbb P(E_1)=\mathbb P(E_2)=\frac12$. Then for every $\omega_0\ne0$ there is $C$ with $\rho(B(\omega_0,\frac\epsilon2))\le C\rho(B(0,\epsilon))$ for $0<\epsilon\le\frac{|\omega_0|}2$.*

*Proof.* Let $\psi=\psi_{\epsilon/2}\ge0$ be as in 7.2; its Fourier transform $\Psi=\Psi_{\epsilon/2}$ vanishes outside $B(0,\epsilon)$, $0\le\Psi\le C\epsilon^2$, and $\Psi\ge c\epsilon^2$ on $B(0,\frac\epsilon2)$. Put
$$X_\pm=\int F(x)\,\psi(x)\,(1\pm\cos\langle x,\omega_0\rangle)\,dx=Y_0\pm Y_1 .$$
The weights are $\ge0$, so $\{X_+>0\}$ and $\{X_->0\}$ are increasing. (Up to null sets they belong to $\mathcal M$: approximate by finite sums, and write $\{\sum a_iF(x_i)>t\}$, $a_i>0$, as the union of $\bigcap_i\{F(x_i)>t_i\}$ over the rational $t_i$ with $\sum a_it_i>t$.) The variables $Y_0$, $Y_1$ have the spectral representatives $\Psi(\omega)$ and $\frac12(\Psi(\omega-\omega_0)+\Psi(\omega+\omega_0))$ in $L^2(\rho)$. The three supports are disjoint up to boundary points, where $\Psi=0$. So $Y_0,Y_1$ are independent,
$$\operatorname{Var}Y_0=\int\Psi^2d\rho\le C\epsilon^4\rho(B(0,\epsilon)),\qquad\operatorname{Var}Y_1=\tfrac12\int\Psi(\omega-\omega_0)^2d\rho\ge c\,\epsilon^4\rho(B(\omega_0,\tfrac\epsilon2)) .$$
If the claim fails for $\omega_0$, then along a sequence $\operatorname{Var}Y_1>0$ and $\operatorname{Var}Y_0/\operatorname{Var}Y_1\to0$. The correlation of $X_+$ and $X_-$ is $\frac{\operatorname{Var}Y_0-\operatorname{Var}Y_1}{\operatorname{Var}Y_0+\operatorname{Var}Y_1}\to-1$, so $\mathbb P(X_+>0,X_->0)\to0$, while both events have probability $\frac12$. This is a contradiction. $\square$

Consequences.
- Lemma 4 is false (already for $k=2$, $q=\frac12$) if $\rho\ne0$ vanishes near the origin, in particular for the random plane wave; then $X_+=-X_-$ for small $\epsilon$.
- For $\kappa(x)=(b-|x|^2)e^{-|x|^2/2}$ Lemma 4 holds if and only if $b>2$: for $b=2$ and $\omega_0\ne0$ the two sides of the claim are of order $\epsilon^2$ and $\epsilon^4$.
- (S) alone is not enough for Lemma 4: take the density $\mathbf 1_{\{|\omega|<1\}}+\sum_\pm|\omega\mp\omega_0|^{-1}\mathbf 1_{\{|\omega\mp\omega_0|<1\}}$ with $|\omega_0|>3$.

None of this decides Theorem 1 for these fields, but the present method cannot be used for them.

**7.4 Other checks.** For $c_1=c_2$, (3.1) is the inequality of Pitt. For two values with correlation $-r$ and $K_0=I$ one has $C_*=\frac{1+r}{1-r}$, and (3.1) reads $\frac14-\frac{\arcsin r}{2\pi}\ge4^{-(1+r)/(1-r)}$, which is true; both sides tend to 0 as $r\to1$, so $\eta$ has to depend on $c_1/c_2$. The proof of Theorem 1 uses Lemma 4 only for two events, and no symmetry except $F\sim-F$, which holds for every centred Gaussian field. In Theorem 3 the hypothesis $\beta>4$ is used only through (6.3).

## 8. Numerical sanity checks (not used in the proofs)

Programs in `code_blind_A/`.
- `check_lemma4.py`: the inequality (3.2) for 90 choices of $p$ and of half lines or intervals: always satisfied. The inequality (3.1), by simulation, for 400 random Gaussian vectors of dimension 2 to 6 with $c_1K_0\le K\le c_2K_0$, $K_0$ with nonnegative entries (291 of the matrices $K$ have a negative entry), and 2 to 4 random increasing events; 371 cases were usable (all $\mathbb P(E_i)\ge0.01$). No violation; the smallest ratio of the two sides was 1.11.
- `check_corollary2.py`: the ratio of $g*g$ to $(1+|\omega|^2)^ke^{-|\omega|^2/2}$ for $k=0,\frac12,1,2,\frac72$ and $|\omega|\le100$ stays between positive constants and tends to $\frac\pi2\,16^{-k/2}$; the pair of $(b-|x|^2)e^{-|x|^2/2}$ and its spectral density is confirmed to $2\cdot10^{-15}$.
- `check_section7.py`: the correlation of $X_+,X_-$ in 7.3. It tends to $-1$ for the density with singularities and for $b=2$; for $b=2.5$ it tends to $0.028$.
- `simulate_crossings.py`: simulation of the field with $b=2.5$ (300 samples on a torus of side 205). Squares are crossed with frequency $0.50$ at all scales; rectangles $2:1$ with $0.22,0.19,0.18,0.19$ and $3:1$ with $0.095,0.076,0.068,0.062$ at $s=4.8,9.6,19.2,38.4$; the frequency of $\operatorname{diam}G_0>R$ (larger side of the bounding box) is $0.87,0.83,0.76,0.70$ for $R=12,24,48,96$. This agrees with a box-crossing property and a slow power law.

## 9. Sources and literature

**Imported theorems, compared with the sources.**
- *Uniqueness (U).* F. Severo, *Uniqueness of unbounded component for level sets of smooth Gaussian fields*, IMRN 2024, no. 11, 9002-9009, arXiv:2208.04340v2, Theorem 1.1: for a centred, stationary, ergodic, continuous Gaussian field with (I) $\kappa\in C^8$, (II) $(f(0),\nabla f(0))$ nondegenerate, (III) a spectral measure with "uniformly positive density in a neighbourhood of 0", for every $\ell$ there is almost surely at most one unbounded component of $\{f\ge\ell\}$. Under (S): (I) follows from $\int|\omega|^8d\rho<\infty$, ergodicity from the absence of atoms, (II) from the lower bound near 0. (III) is used in the source only in the construction of a Schwartz function $h\ge0$, $h(0)>0$, in the Cameron-Martin space with Fourier transform $\Phi$ supported in $\{|\omega|<\delta\}$. If only $\rho\ge c\,\mathrm{Leb}$ there (possibly with a singular part), Lebesgue measure on $\{|\omega|<\delta\}$ equals $m\rho$ with $0\le m\le1/c$, so $\Phi\,d\omega=(\Phi m)\,d\rho$ with $\Phi m\in L^2(\rho)$, and $h$ is in the Cameron-Martin space. So (S) is sufficient.
- *Mixing (M).* D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*, Ann. Probab. 48 (2020), 2845-2893, arXiv:1811.08169, Corollary 1.2: if $f$ is a stationary $C^2$ field and $(f(x),\nabla f(x),f(y),\nabla f(y))$ is nondegenerate for $x\ne y$, there are $c_1,c_2>0$ such that for affine stratified sets $(B_i,\mathcal F_i)$ with $|\partial^\alpha\kappa(x_1-x_2)|<c_1$ on $B_1\times B_2$, $|\alpha|\le2$, topological events $A_i$ of $B_i$ satisfy $|\mathbb P(A_1\cap A_2)-\mathbb P(A_1)\mathbb P(A_2)|\le c_2|\mathcal F_1||\mathcal F_2|\max_{F_1,F_2}\int_{F_1\times F_2}|\kappa(x_1-x_2)|$. *Nondegeneracy:* a linear relation would give $\int|(a+i\langle v,\omega\rangle)e^{i\langle x,\omega\rangle}+(a'+i\langle v',\omega\rangle)e^{i\langle y,\omega\rangle}|^2d\rho=0$; the integrand vanishes on $\{|\omega|<\delta\}$, hence everywhere, which for $x\ne y$ forces all coefficients to be 0. *Stratification:* cut each ring of $D_i$ along the lines that contain its sides. The open cells, open edges and vertices form an affine stratification with 48 strata for each ring (8 squares, 24 edges, 16 vertices), so $|\mathcal F_1|=48m$, $|\mathcal F_2|=48$. In the source, topological events are those determined by the class of $\{f>0\}\cap B_i$ under isotopies that map each stratum to itself. Such maps preserve each of the four rectangles of a ring and its sides, so the crossing of a rectangle by $\{F>0\}$ is a topological event. For $\{F<0\}$ apply this to $-F$. *Smallness:* $\partial^\alpha\kappa\to0$, $|\alpha|\le2$, for $d\ge d_0$. The strata have area at most $R^2$, or length at most $R\le R^2$, or are points with unit mass. This gives (M).
- Pitt (Ann. Probab. 10 (1982), 496-499), Gross's inequality, Bulinskaya's lemma and Maruyama's theorem are used in their standard form.

**The ingredients of Lemma 4.** The inequality (3.2) is a limit case of Borell's reverse hypercontractivity. The product form also follows from W.-K. Chen, N. Dafnis, G. Paouris, *Improved Hoelder and reverse Hoelder inequalities for Gaussian random vectors*, arXiv:1306.2410, Theorem 1(ii), applied to the $k$ fields $\sqrt{c_1}F_0^{(i)}+F_1$ with independent $F_0^{(i)}$; it gives the same exponent $c_2/c_1$. I found no source that combines this with Pitt's theorem to replace positive association, i.e. no source for Lemma 4.

**Theorem 1, Corollary 2, Theorem 3.** I found no source that contains them. The closest results are:
- K. S. Alexander, *Boundedness of level lines for two-dimensional random fields*, Ann. Probab. 24 (1996), 1653-1674. According to the abstract, for stationary $C^2$ Gaussian fields with $\kappa\to0$: if $\kappa\ge0$, all level lines are bounded; without sign condition, if the density of the absolutely continuous part of $\rho$ decays "slower than exponentially", the only alternative to bounded level lines is a "treelike" field (a unique unbounded level line for each level in some interval). Theorem 1 excludes this alternative under (S) and comparability. For $\kappa\ge0$ one can take $\rho_0=\rho$, so for fields with (S) Theorem 1 contains the first statement.
- S. Muirhead, *Boundedness of the nodal domains of additive Gaussian fields*, Theory Probab. Math. Statist. 106 (2022), 143-155, arXiv:2111.09059: fields $g_1(x_1)+g_2(x_2)$; according to its abstract "the first examples of continuous non-positively-correlated stationary planar Gaussian fields for which the boundedness of the nodal domains has been confirmed". The spectral measure of such a field lives on the two axes. So (S) fails, and this result and Theorem 1 concern disjoint classes of fields.
- S. Muirhead, A. Rivera, H. Vanneuville (appendix by L. Koehler-Schindler), *The phase transition for planar Gaussian percolation models without FKG*, Ann. Probab. 51 (2023), 1785-1829, arXiv:2010.11770: under symmetry and mild decay of $\kappa$, without sign condition (the random plane wave is included), all level lines at levels $a\ne0$ are bounded; "our result does not settle the boundedness of zero level lines". Theorem 1 settles level 0 under the comparability condition.
- V. Beffara, D. Gayet, *Percolation without FKG*, arXiv:1710.10644: box-crossing for discrete models in a neighbourhood of a product measure.
- Box-crossing for $\kappa\ge0$: V. Beffara, D. Gayet (arXiv:1605.08605); A. Rivera, H. Vanneuville, *Quasi-independence for nodal lines*, arXiv:1711.05009, with the same condition $\beta>4$. The scheme of Section 6: V. Tassion, *Crossing probabilities for Voronoi percolation*, Ann. Probab. 44 (2016), 3385-3398.
- F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261 (2026): only in a half-plane. R. Baldasso, arXiv:2607.13308 (2026): assumes positive association.
