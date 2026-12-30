Curated by Paata Ivanisvili

# N028, maximal function: blind reconstruction (from the statements only)

Start: Tue Dec 29 11:24:19 PM PST 2026

Read: the statements file, CHECK_BRIEF.md and, from Wed Dec 30 02:24 PT on, the level 2 file `n028_maximal_level2_hints.md`. No other file about the problem was opened.

## Status

| claim | verdict | level |
|---|---|---|
| Theorem 1 (all f, g >= 0 in L^2, absolute constant) | **PROVED** (Sections 3, 7-15); also with the larger non-tangential maximal function of uv | 2 |
| Consequence | PROVED (5.2) | 2 |
| Corollary 2, constant independent of p, sigma, w, S | PROVED (5.3) | 2 |
| Theorem B (exact inequality with area term), int fg <= (pi/2) norm of D[f,g] in L^1 | **PROVED** (Section 3) | 1 |
| Theorem 1 for A_infinity weights g in L^2 | PROVED (5.1) | 1 |

*Key lemmas of the level 2 file:* Theorem E (7.1); (2.b), (2.a) (7.4, 7.5); Proposition 3 (Section 8); (3.a)-(3.c), Lemma 4 (Section 9); Lemmas 5, 6 (Section 10); Lemma 7, (N1') (Section 11); (F0)-(F4) (Section 12); (N0)-(N2) (Section 13); Lemma 8 (Section 14); Proposition 9, (6.a)-(6.c) (Section 15): all PROVED, none found to be false.
*One change:* Proposition 3 and (2.a) are proved with the norm of N_*X (non-tangential maximal function of X = uv) in place of the norm of M; this is what the final step needs, and M <= C N_*X.
*Condensed places, to be read first by an auditor:* 8.1(i) and the compactness step (K) in 8.4; 8.5; the products of neighbouring stops of very different length in 10.3 and 11.3(b); the shift of end points, 11.5(3), and Steps 2(d), 3 in (N2). No numerical check was made for Sections 7-15.
*Sections 4 and 6 are the level 1 text (plan and gap) and are superseded by Sections 7-15.*

Last change: Wed Dec 30 02:50 PT

## 0. Formulas

$Hf(x)=\frac1\pi\,\mathrm{p.v.}\int\frac{f(u)}{x-u}du$. For $f,g,h$ let $\Lambda(f,g,h)=\int D[f,g]h=\int g\,\Gamma(f,h)$,
$$\Gamma(f,h)(x)=\frac1{2\pi}\iint f(u)h(z)\frac{z-u}{((x-u)^2+(x-z)^2)^{3/2}}dudz,\qquad\text{symbol }-i\frac{\xi-\zeta'}{\sqrt{\xi^2+\zeta'^2}}\ (\xi\text{ for }f,\ \zeta'\text{ for }h).$$
$\Gamma$ is antisymmetric. With the heat extensions $f_r,h_r$: $\Gamma(f,h)=\frac1{\sqrt\pi}\int_0^\infty(f_rh_r'-f_r'h_r)\frac{dr}{\sqrt r}$.

## 1. Tests

1. *One interval*, $f=g=\mathbf 1_{[0,1]}$: $D[f,g](z)\sim\frac{\operatorname{sgn}z}{2\pi z^2}$ at infinity, both sides finite. True.
2. *Powers* $f=A_\pm|u|^{-\alpha}$, $g=B_\pm|x|^{\alpha-1}$ ($0<\alpha<1$, $A,B\ge0$, cut off at the scales $\epsilon$ and 1): the left side is $\sim\log\frac1\epsilon$, $D[f,g]=c_\pm/|z|$, so the theorem would be false if $c_+=c_-=0$ for some $A,B$. But $c_+=\sum A_\sigma B_\tau k_{\sigma\tau}(\alpha)$ with four coefficients that are all positive (numerically, $\alpha=0.1,\dots,0.9$; the smallest is $0.107$), and $c_-=-\sum A_{-\sigma}B_{-\tau}k_{\sigma\tau}<0$. True.
3. *Search for a counterexample* by alternating linear programs on $[0,1]$ (16, 32, 64 cells): the smallest value found of $\|D\|_1/\int fg$ is $0.78$, of $\|D\|_1/\int\sup_Q\langle f\rangle_Q\langle g\rangle_Q$ it is about $0.2$, without a clear decay in the number of cells.

## 2. Plan

Test function $h=\arg(f+iHf)\in[-\frac\pi2,\frac\pi2]$. For the symbol $-i\frac{\xi-\zeta'}{|\xi|+|\zeta'|}$ in place of that of $\Gamma$ one has exactly $\Gamma_1(f,h)=f+Hf\cdot h$. Numerically $\Gamma(f,h)\ge\Gamma_1(f,h)$ at every point for all $f\ge0$ that were tried (200 random functions; optimizer for sums of point masses). This would give $\int fg\le\frac\pi2\|D[f,g]\|_1$. Then the maximal function.

## 3. The key inequality

**Setting.** $f\ge0$, $f\in L^2$ (first: $f$ smooth, positive, $f=O(x^{-2})$; see 3.4). $F=f+iHf$ is the boundary value of the analytic function $F(z)=\frac i\pi\int\frac{f(u)}{z-u}du$ in $\mathbb C_+$, $U=\operatorname{Re}F>0$, $L=\log F$, $h=\operatorname{Im}L=\arg F\in(-\frac\pi2,\frac\pi2)$.
For $x\in\mathbb R$ and $|\beta|<\frac\pi2$ let $z=x+ie^{p+i\beta}$, $F_\beta(p)=F(z)$, $L_\beta(p)=L(z)$, $U_\beta=\operatorname{Re}F_\beta$; $'$ is $\partial_p$, so $\partial_\beta=i\partial_p$. Let
$$E_x(\beta)=\int_{\mathbb R}U_\beta|L_\beta'|^2dp\ge0,\qquad\text{so}\quad\int_{-\beta_0}^{\beta_0}E_x\,d\beta=\iint_{\{z:\,|\arg(z-x)-\frac\pi2|<\beta_0\}}U\frac{|F'(z)|^2}{|F(z)|^2}dA(z).$$

> **Proposition A.** For every $x$
> $$\Gamma(f,\arg F)(x)\ \ge\ f(x)+Hf(x)\arg F(x)+\int_{-\pi/4}^{\pi/4}\kappa(\beta)E_x(\beta)d\beta,\qquad\kappa(\beta)=\frac{4}{\sqrt2\pi}\int_{|\beta|}^{\pi/4}\frac{\cos\alpha}{\sqrt{\cos2\alpha}}(\tan\alpha-\tan|\beta|)d\alpha>0 .$$

*Proof.* **3.1. A formula.** For $a,b>0$ ($\frac1{\sqrt{A^2+B^2}}=\frac1\pi\int_0^\pi\frac{d\varphi}{A+iB\cos\varphi}$, $A=a+b$, $B=a-b$)
$$\frac1{\sqrt{a^2+b^2}}=\frac{\sqrt2}\pi\int_0^\pi\int_0^\infty e^{-ya(1+i\cos\varphi)}e^{-yb(1-i\cos\varphi)}dy\,d\varphi .$$
$F,L$ have frequencies $>0$, $\bar L$ frequencies $<0$. By the symbol of $\Gamma$, with $z=x+X+iy$, $X=-y\cos\varphi$, $z^*=x-X+iy$, $d\varphi\,dy=\frac{dX\,dy}{\sqrt{y^2-X^2}}$:
$$\Gamma(F,\bar L)(x)=\frac{\sqrt2}\pi\iint_{|X|<y}\big[F\bar L'-F'\bar L\big](z)\frac{dXdy}{\sqrt{y^2-X^2}},\quad\Gamma(F,L)(x)=\frac{\sqrt2}\pi\iint_{|X|<y}\big[F(z)L'(z^*)-F'(z)L(z^*)\big]\frac{dXdy}{\sqrt{y^2-X^2}} .$$
Here $'$ is $d/dz$. $F\bar L'-F'\bar L=i\partial_y(F\bar L)$ and $F(z)L'(z^*)-F'(z)L(z^*)=-\partial_X(F(z)L(z^*))$. Since $\Gamma$ has a real kernel, $\Gamma(f,h)=\frac12\operatorname{Im}[\Gamma(F,L)-\Gamma(F,\bar L)]$.
**3.2. Polar coordinates** $X=-\varrho\sin\alpha$, $y=\varrho\cos\alpha$, $|\alpha|<\frac\pi4$, $\varrho=e^p$: $\partial_y=\cos\alpha\,\partial_\varrho-\frac{\sin\alpha}\varrho\partial_\alpha$, $\partial_X=-\sin\alpha\,\partial_\varrho-\frac{\cos\alpha}\varrho\partial_\alpha$, $\frac{dXdy}{\sqrt{y^2-X^2}}=\frac{d\varrho\,d\alpha}{\sqrt{\cos2\alpha}}$, and $\int_{-\pi/4}^{\pi/4}\frac{\cos\alpha}{\sqrt{\cos2\alpha}}d\alpha=\frac\pi{\sqrt2}$. The $\varrho$-derivatives give values at $x$. With $J(\alpha)=\int\operatorname{Re}(F_\alpha\bar L_\alpha)dp$, $I(\alpha)=\int\operatorname{Im}(F_\alpha L_{-\alpha})dp$ (only $J',I'$ occur, and they converge)
$$\Gamma(f,h)(x)=\tfrac12\operatorname{Re}(F\bar L)(x)+\frac1{\sqrt2\pi}\int_{-\pi/4}^{\pi/4}\frac{\sin\alpha\,J'(\alpha)+\cos\alpha\,I'(\alpha)}{\sqrt{\cos2\alpha}}d\alpha .$$
**3.3. The two terms.** (i) $J''(\alpha)=\int(\partial_p^2+\partial_\alpha^2)\operatorname{Re}(F\bar L)dp=4\int\operatorname{Re}(F_\alpha'\overline{L_\alpha'})dp=4E_x(\alpha)$, because $F'=FL'$. So $\int_{-\pi/4}^{\pi/4}\frac{\sin\alpha J'(\alpha)}{\sqrt{\cos2\alpha}}d\alpha=\int_0^{\pi/4}\frac{4\sin\alpha}{\sqrt{\cos2\alpha}}\int_0^\alpha[E_x(\beta)+E_x(-\beta)]d\beta\,d\alpha$.
(ii) Let $Y(\alpha)=\int F_\alpha'L_{-\alpha}dp$. Integration by parts: $I'(\alpha)=2\operatorname{Re}Y(\alpha)+\operatorname{Re}(FL)(x)$. From $F'=FL'$: $Y(0)=-(FL)(x)-\int F_0'dp=(F-FL)(x)$. So $I'(0)=\operatorname{Re}(2F-FL)(x)$, and the term with $I'(0)$ gives $\frac12I'(0)$. Together with $\frac12\operatorname{Re}(F\bar L)$ this is $f+\operatorname{Im}F\operatorname{Im}L=f+Hf\cdot h$. It remains to bound $2\operatorname{Re}[Y(\alpha)+Y(-\alpha)-2Y(0)]$, $0<\alpha<\frac\pi4$, from below.
For $|\alpha|<\frac\pi4$ the line of integration can be shifted: $Y(\alpha)=\int F_0'L_{-2\alpha}dp$. So $Y'(\alpha)=-2i\mathcal G(\alpha)$, $\mathcal G(\alpha)=\int F_0'L_{-2\alpha}'dp=\int F_\alpha'L_{-\alpha}'dp$ (shift back), and
$$\mathcal G(\beta)-\mathcal G(-\beta)=\int(F_\beta'L_{-\beta}'-F_{-\beta}'L_\beta')dp=\int(F_\beta-F_{-\beta})L_\beta'L_{-\beta}'\,dp .$$
$\omega\mapsto F(x+ie^\omega)$ maps the strip $|\operatorname{Im}\omega|<\frac\pi2$ into the right half-plane. The hyperbolic metrics are $\frac{|d\omega|}{\cos(\operatorname{Im}\omega)}$ and $\frac{|dw|}{\operatorname{Re}w}$; in the half-plane $|w_1-w_2|=2\sqrt{\operatorname{Re}w_1\operatorname{Re}w_2}\sinh\frac{d(w_1,w_2)}2$, and $\sinh\int_0^\beta\frac{db}{\cos b}=\tan\beta$. By the lemma of Schwarz and Pick
$$|F_\beta-F_{-\beta}|\le2\tan\beta\,\sqrt{U_\beta U_{-\beta}}\qquad(0\le\beta<\tfrac\pi2).$$
So $|\mathcal G(\beta)-\mathcal G(-\beta)|\le\tan\beta\,[E_x(\beta)+E_x(-\beta)]$ and $2\operatorname{Re}[Y(\alpha)+Y(-\alpha)-2Y(0)]\ge-4\int_0^\alpha\tan\beta[E_x(\beta)+E_x(-\beta)]d\beta$. Hence
$$\Gamma(f,h)-f-Hf\,h\ \ge\ \frac4{\sqrt2\pi}\int_0^{\pi/4}\frac{\cos\alpha}{\sqrt{\cos2\alpha}}\int_0^\alpha(\tan\alpha-\tan\beta)[E_x(\beta)+E_x(-\beta)]d\beta\,d\alpha .\qquad\square$$

**3.4. General $f$.** Let $f\in L^2$, $f\ge0$, $f\not\equiv0$, $s,\epsilon>0$. Replace $F$ by $F^s=F(\cdot+is)$ (bounded, smooth, in $H^2$, tends to 0) and $L$ by $\tilde L=\log(1+F^s/\epsilon)$. As $\operatorname{Re}F^s>0$, $|\tilde L|\le|F^s|/\epsilon$, so $\tilde L\in H^2$ and all integrals in 3.1–3.3 converge. Now $(F^s)'=(F^s+\epsilon)\tilde L'$, and $F^s+\epsilon$ has values in the right half-plane; the same computation gives, with $h=\arg(F^s+\epsilon)$ and $E_x$ formed with $U+\epsilon$, $\tilde L$,
$$\Gamma(\operatorname{Re}F^s,h)\ge\operatorname{Re}F^s+\operatorname{Im}F^s\,h-\epsilon\log\big|1+\tfrac{F^s}\epsilon\big|+\int\kappa E_x\,d\beta .$$
($Y(0)=F^s-(F^s+\epsilon)\tilde L$ now.) Multiply by $g\ge0$, $g\in L^2$, and integrate: the left side is $\int D[\operatorname{Re}F^s,g]h\le\frac\pi2\|D[\operatorname{Re}F^s,g]\|_1$. Let $\epsilon\to0$ ($0\le\epsilon\log|1+w/\epsilon|\le|w|$), then $s\to0$ ($\|D[\operatorname{Re}F^s-f,g]\|_1\to0$), and use Fatou's lemma:

> **Theorem B.** For $f,g\ge0$ in $L^2(\mathbb R)$, with $E_x$ from $F=f+iHf$,
> $$\int g\,f\,dx+\int g\,Hf\arg(f+iHf)\,dx+\int g(x)\int_{-\pi/4}^{\pi/4}\kappa(\beta)E_x(\beta)d\beta\,dx\ \le\ \frac\pi2\,\|D[f,g]\|_{L^1}.$$
> In particular $\int fg\le\frac\pi2\|D[f,g]\|_1$ and $\int g|F|\le C\|D[f,g]\|_1$.

**Proved so far (saved 00:42 PT).** Theorem B. In particular the partial result $\int fg\le\frac\pi2\|D[f,g]\|_1$ for all $f,g\ge0$ in $L^2$.

## 4. From Theorem B to the maximal function: plan

Notation: $u,v$ = Poisson extensions of $f,g$; $X=uv$; $\sup_{Q\ni x}\langle f\rangle_Q\langle g\rangle_Q\le C\sup_yX(x,y)$. Let $Q=|D[f,g]|+g|F|$; $\|Q\|_1\le C\|D[f,g]\|_1$ by Theorem B. For $p<1$ the function $(M(Q^p))^{1/p}$ has $L^1$ norm $\le C_p\|Q\|_1$, so places with $X(x,y)\le K(M(Q^p)(x))^{1/p}$ are harmless. At the other places $D$ and $g|F|$ are small compared with $X(x,y)$ on most of the interval of length $\sim y$. There $X$ should decrease on average when one passes to smaller scales: Theorem B with a stopping time has the additional positive term $\iint X|F'|^2/|F|^2$. If from such a place the level $2^KX$ is reached only on a set of relative measure $2^{-K(1+c)}$, then summation over the levels gives the theorem. (Only a plan at this point.)

## 5. What follows from Theorem B

**5.1. A class for which Theorem 1 is proved.** Let $g\in L^2$, $g\ge0$, be an $A_\infty$ weight on $\mathbb R$: for some $0<p<1$ and $K$ the maximal operator $M$ is bounded on $L^{1/p}(g)$ with norm $\le K$ (that is $g\in A_{1/p}$; example: $(1+|x|)^{-a}$, $\frac12<a<1$). Weights that are cut off to an interval are not covered. Then for all $f\ge0$ in $L^2$
$$\int\sup_{Q\ni x}\langle f\rangle_Q\langle g\rangle_Q\,dx\le C(K,p)\,\|D[f,g]\|_1 .$$
*Proof.* By the maximal dyadic intervals of the sets where the dyadic maximal function exceeds $a^k$, $k\in\mathbb Z$, $a$ large (three grids; $\sum|Q'|\le a^{-(k+1)/2}(\int_Qf\int_Qg)^{1/2}$ for the next generation in $Q$), one gets a sparse family, $|E_Q|\ge\frac12|Q|$, $E_Q\subset Q$ disjoint; the left side is $\le C\sum_Q\langle f\rangle_Q\,g(Q)\le C'\sum_Q\langle f\rangle_Q\,g(E_Q)\le C'\int Mf\cdot g$, because $g(Q)\le C(K,p)g(E_Q)$ for $A_{1/p}$ weights. $f\ge0$ gives $\langle f\rangle_Q\le CU(z)$ for a point $z$ above $Q$. $|F|^p$ is subharmonic, $F\in H^2$, so $Mf(x)\le C\sup_{|z-x|<2\operatorname{Im}z}|F(z)|\le C(M(|F|^p)(x))^{1/p}$, and $\int(M|F|^p)^{1/p}g\le C(K,p)\int|F|g\le C(K,p)\|D[f,g]\|_1$ by Theorem B. $\square$

**5.2. The Consequence from Theorem 1.** $2\pi D[f,g]=(R^{(1)})^{*2}[f,g]-(R^{(2)})^{*2}[f,g]$, so $\|D[f,g]\|_1\le\frac1{2\pi}\sum_i\|(R^{(i)})^{*2}[f,g]\|_1$ (nothing to prove if the right side is infinite). $\square$ With Theorem B alone one has the Consequence with $\int fg$, or $\int g|f+iHf|$, on the left side.

**5.3. Corollary 2 from Theorem 1.** Let $\mathcal N$ be the norm of $(\varphi,h)\mapsto R^{(1)}[\varphi\sigma,h]-R^{(2)}[\varphi\sigma,h]$, $\mathcal N<\infty$. As $|\langle h\rangle_Q|\le\|h\|_\infty$, the norm of the sparse map is at most the supremum of
$$\sum_{Q\in\mathcal S'}\langle\varphi\sigma\rangle_Q\langle\psi w\rangle_Q|Q|$$
over finite $\mathcal S'\subset\mathcal S$ and $\varphi,\psi\ge0$ bounded with bounded support, $\|\varphi\|_{L^p(\sigma)}\le1$, $\|\psi\|_{L^{p'}(w)}\le1$. By monotone convergence we may assume that $\sigma$ is bounded on $\{\varphi\ne0\}$ and $w$ on $\{\psi\neq0\}$; so $f=\varphi\sigma$ and $g=\psi w$ are in $L^2$. $\mathcal S'$ is $\Lambda$-Carleson, hence $\Lambda^{-1}$-sparse (Lerner–Nazarov): there are disjoint $E_Q\subset Q$ with $|E_Q|\ge\Lambda^{-1}|Q|$. So the sum is
$$\le\Lambda\sum_Q\int_{E_Q}\langle f\rangle_Q\langle g\rangle_Qdx\le\Lambda\int\sup_{Q\ni x}\langle f\rangle_Q\langle g\rangle_Qdx\le C\Lambda\|D[f,g]\|_1 .$$
Finally $\|D[f,g]\|_1=\sup\int D[f,g]h$ over bounded $h$ with bounded support, $|h|\le1$, and
$$2\pi\int D[f,g]h=\int(R^{(1)}[f,h]-R^{(2)}[f,h])\,g=\int(R^{(1)}[\varphi\sigma,h]-R^{(2)}[\varphi\sigma,h])\,\psi\,w\,dx\le\mathcal N\|\varphi\|_{L^p(\sigma)}\|\psi\|_{L^{p'}(w)}\le\mathcal N$$
by Hölder's inequality with respect to $w\,dx$. The constant does not depend on $p$, $\sigma$, $w$, $\mathcal S$; $p$ near 1 and large $p$ play no role. (The test functions $h$ depend on $f$ and $g$, that is, on $\varphi$, $\psi$; this is allowed, since $\mathcal N$ is a norm on $L^p(\sigma)\times L^\infty$. One pair of weights is used throughout.) $\square$

## 6. Where I am stuck (Theorem 1 for general $g$)

*Notation.* $z=x+iy$, $I_z=(x-y,x+y)$, $F=f+iHf$ and $G=g+iHg$ extended to $\mathbb C_+$, $u=\operatorname{Re}F$, $v=\operatorname{Re}G$, $X=uv$. We need $\int\sup_yX(x,y)dx\le C\|D[f,g]\|_1$. Let $Q=|D[f,g]|+g|F|$; by Theorem B $\|Q\|_1\le C\|D[f,g]\|_1$, and $\|(M(Q^p))^{1/p}\|_1\le C_p\|Q\|_1$ for $p<1$.

**6.1. Places where $v$ is stable are harmless (proved).** Let $z$ be such that there is a set $E\subset I_z$, $|E|\ge\frac12|I_z|$, with $g\ge c_1v(z)$ a.e. on $E$. Then $X(z)\le C(c_1,p)\big(\frac1{|I_z|}\int_{I_z}Q^p\big)^{1/p}$. *Proof.* $1/F$ is analytic with positive real part, so $\int|F|^{-p}P_z\,dx\le C_p|F(z)|^{-p}$ ($0<p<1$, $P_z$ the Poisson kernel of $z$). By Chebyshev's inequality $|F|\ge c|F(z)|\ge cu(z)$ on a subset of $E$ of measure $\ge\frac14|I_z|$. There $Q\ge g|F|\ge c\,c_1X(z)$. $\square$
So only those $z$ matter below which $v$ changes by a factor on a substantial part of $I_z$, within boundedly many scales or at the stopping intervals of a corona decomposition for $v$. (5.1 is the case without such places.)

**6.2. Expected, proof only sketched.** If $F$ is nearly constant below $z$ on most of $I_z$, then there $D[f,g]\approx u(z)(Hg-B)$ with a constant $B$, and $\operatorname{Re}(G-iB)>0$ gives in the same way $X(z)\le C(\frac1{|I_z|}\int Q^p)^{1/p}$, up to errors that can be absorbed. So the critical places $R$ are those where *both* $F$ and $G$ move by a fixed amount (relative to $u$, $v$).

**6.3. What Theorem B gives there.** The proof of Proposition A works for $F-iA$, $A$ a real constant; the value at infinity gives the extra term $-\frac\pi2|A|$, and $f+(Hf-A)\arg(F-iA)-\frac\pi2|A|\ge\frac\pi2(|Hf-A|-|A|)\ge-\frac\pi2|F|$, which is controlled by Theorem B. It gives $\int g(x)\iint_{\text{cone}_x}u\frac{|F'|^2}{|F-iA|^2}dA(z)dx\le C\|D[f,g]\|_1$ for every fixed $A$. So the critical places with $|\operatorname{Im}F(R)-A|\le Ku(R)$ satisfy $\sum_RX(R)|R|\le C_K\|D[f,g]\|_1$.

**6.4. The gap.** I cannot sum over critical places with $|\operatorname{Im}F(R)|\gg u(R)$, where $A$ would have to depend on $R$. Test functions $\arg(F-iA_R)$, glued over nested places $R$, are not bounded, and $\|D\|_1$ on nested intervals cannot be added.
*Evidence that the statement is true:* (i) the numerical search in 1.3; (ii) in the continuous model (small relative steps, $dF=u\alpha\,dZ$, $dG=v\beta\,dZ$, $Z$ complex Brownian motion, $dD=X[\operatorname{Im}((\sqrt2\alpha+\beta)dZ)+\operatorname{Im}(\alpha\bar\beta)dt]$) a function $\Psi=X\psi(D/X)$ with $|\Psi|\le C(|D|+X)$ and $L\Psi\ge cX(|\alpha|^2+|\beta|^2)$ seems to exist: on the critical direction $(\sqrt2-is)\alpha+(1-is)\beta=0$, $s=D/X$, one has $\operatorname{Re}(\alpha\bar\beta)<0$, that is, $X$ decreases where $D$ does not move. I did not write this out, and I do not know how to treat steps that are not small for the exact operator.
*Question for level 2:* the statement of the lemma that replaces 6.4 (how is the supremum over scales reached: a truncated operator $D_\delta[f,g]$ in the test function, a second test function that depends on $g$, or a lower bound for $D$ in $L^p$, $p<1$?).

---

# Level 2 (started Wed Dec 30 02:24 PT; read: `n028_maximal_level2_hints.md`, nothing else)

From here on the notation of the hints is used ($u,v,X,D,N,f^*,\mathcal G,\dots$). Everything below counts at level 2. References (H..), (F..), (N..) are to the hints.

*A change that simplifies.* Let $N_*X(x)=\sup\{X(z):|x-\operatorname{Re}z|<\operatorname{Im}z\}$. I prove and use the statements with $\|N_*X\|_{L^1}$ in place of $\|\mathcal M\|_{L^1}$. Since $\langle f\rangle_Q\le Cu(z)$ for $z$ = (centre of $Q$)$+i|Q|$, $\mathcal M\le CN_*X$ pointwise, so a bound for $\|N_*X\|_1$ is stronger than Theorem 1. No comparison in the other direction is needed.

## 7. Theorem E and the superharmonic functions $X^s$

**7.1. Theorem E from Theorem B.** With $F=|F|e^{i\theta}$, $f+Hf\arg F=|F|(\cos\theta+\theta\sin\theta)\ge|F|$ for $|\theta|\le\frac\pi2$ (the derivative of $\cos\theta+\theta\sin\theta$ is $\theta\cos\theta$). In Theorem B $\int\kappa E_xd\beta\ge\kappa_0\iint_{|x-\operatorname{Re}z|<\frac34\operatorname{Im}z}u|F'/F|^2dA(z)$, $\kappa_0=\min\{\kappa(\beta):|\beta|\le\arctan\frac34\}>0$. Integrate against $g(x)dx$; $\int_{|x-\operatorname{Re}z|<\frac34y}g\,dx=\frac32y\,\mathbf mg(z)$. So Theorem E holds with $c_0=\frac32\kappa_0$. $\square$

**7.2. Harnack.** For $z,w\in\mathbb C_+$ with hyperbolic distance $d$: $u(z)\le e^du(w)$, and $|a|=y|\nabla u|/u\le1$ (Schwarz–Pick for $F$). Hence $u(z)\le C2^ku(x+i2^ky)$ and $u(x+i2^ky)\le2^ku(z)$. Also $c\,u(z)\le f^*(z)$, $f^*_Q\sim f^*(z_Q)$, and $f^*(z)\le e^{d/2}Cf^*(w)$ (the weights $2^{-k/2}$ change by at most $e^{d/2}$ under a shift by $d$ scales, and $u(\cdot+i2^ky)$ changes by a bounded factor when $x$ moves by at most $2^ky$).

**7.3. Lemma (superharmonicity).** For $0<s<\frac12$: $-\Delta(X^s)\ge s(1-2s)X^s\frac{|a|^2+|b|^2}{y^2}$.
*Proof.* $\Delta(u^sv^s)=X^s\big[s(s-1)\big(\frac{|\nabla u|^2}{u^2}+\frac{|\nabla v|^2}{v^2}\big)+2s^2\frac{\nabla u\cdot\nabla v}{uv}\big]$ and $2|\nabla u\cdot\nabla v|\le uv\big(\frac{|\nabla u|^2}{u^2}+\frac{|\nabla v|^2}{v^2}\big)$. $\square$

**7.4. Proof of (2.b), in a slightly more general form.** *Let $R$ be a Lipschitz domain of the form $\{(x,y):x\in Q,\ \lambda(x)<y<|Q|\}$, $0\le\lambda\le|Q|$. Then $\iint_RX^s(|a|^2+|b|^2)\frac{dxdy}y\le C|Q|(f^*_Qg^*_Q)^s$.*
It suffices to take $R=T_Q=Q\times(0,|Q|)$. Let $\zeta$ be smooth, $\zeta=1$ on $T_Q$, $\zeta=0$ outside $2Q\times(-|Q|,2|Q|)$, $|\nabla^j\zeta|\le C|Q|^{-j}$. For $\epsilon>0$ Green's formula in $\{y>\epsilon\}$ with $y_\epsilon=y-\epsilon$:
$$\iint_{y>\epsilon}y_\epsilon\zeta(-\Delta X^s)dxdy=\int\zeta X^s(x,\epsilon)dx\cdot(-1)+\text{(terms with derivatives of }\zeta)\le\iint X^s|\Delta(y_\epsilon\zeta)|dxdy\le\frac C{|Q|}\iint_{2Q\times(0,2|Q|)}X^sdxdy .$$
(The boundary term has the good sign.) By Hölder's inequality and $\int_{2Q}u(x,y)dx\le C|Q|f^*_Q$ for $y\le2|Q|$ (the Poisson kernel has tails $2^{-k}$), $\int_{2Q}X^sdx\le|2Q|^{1-2s}(\int_{2Q}u)^s(\int_{2Q}v)^s\le C|Q|(f_Q^*g_Q^*)^s$. Now use 7.3 and let $\epsilon\to0$. $\square$

**7.5. Proof of (2.a) in the form $\mathcal G\le C_0\|N_*X\|_1$.** For $\lambda>0$ the set $\Omega_\lambda=\{N_*X>\lambda\}$ is open and $\{z:X(z)>\lambda\}\subset\{z:(x-y,x+y)\subset\Omega_\lambda\}=:\hat\Omega_\lambda$. We may assume $|\Omega_\lambda|<\infty$. On the graph $y=\operatorname{dist}(x,\Omega_\lambda^c)$ over $\Omega_\lambda$ we have $X\le C\lambda$, by Harnack from a point of the cone of a point outside $\Omega_\lambda$. Green's formula in $\hat\Omega_\lambda=\{0<y<\operatorname{dist}(x,\Omega_\lambda^c)\}$ for $X^s$ and the weight $y$ gives as in 7.4 (the boundary of $\hat\Omega_\lambda$ is a Lipschitz graph with constant 1; on it $X^s\le C\lambda^s$ and $y|\nabla X^s|\le C\lambda^s$)
$$\iint_{\hat\Omega_\lambda}X^s(|a|^2+|b|^2)\frac{dxdy}y\le C\int_{\partial\hat\Omega_\lambda\cap\{y>0\}}\big(X^s+y|\nabla X^s|\big)d\sigma\le C\lambda^s|\Omega_\lambda| .$$
Multiply by $(1-s)\lambda^{-s}$ and integrate over $\lambda\in(0,\infty)$: since $\int_0^{X}(1-s)\lambda^{-s}d\lambda=X^{1-s}$ and $\{X>\lambda\}\subset\hat\Omega_\lambda$, the left side is at least $\mathcal G$, the right side is $C\int_0^\infty|\Omega_\lambda|d\lambda=C\|N_*X\|_1$. $\square$

## 8. Proposition 3

Statement proved: $\mathcal N:=\|N_*X\|_1\le B_0(\|D\|_1+\mathcal G_f^{loc})$. ($\mathcal N\le C\|Mf\|_2\|Mg\|_2<\infty$.) First with $\mathcal G_f$ in place of $\mathcal G_f^{loc}$ (8.1–8.5).

**8.1. Local averages.** A *fast* kernel is $\varphi$ with $|\varphi^{(j)}(x)|\le C(1+|x|)^{-M}$, $j\le M$, $M$ a large absolute constant; $\varphi_y=y^{-1}\varphi(\cdot/y)$. For $z=x+iy$, $w=x'+it$ let $\omega(z,w)=\min(\frac ty,\frac yt)^{20}(1+\frac{|x-x'|}{y+t})^{-20}$, $a^\flat(z)^2=\iint\omega(z,w)|a(w)|^2\frac{dx'dt}{t^2}$; $b^\flat$ likewise.
(i) *$|\varphi_y*f(x)-u(z)\int\varphi|\le Cu(z)a^\flat(z)$ and $|u(x'+iy)-u(z)|\le C(1+\frac{|x-x'|}y)^{50}u(z)a^\flat(z)$ ($M$ is much larger than 50; if necessary the exponents 20 in $\omega$ are lowered a fixed number of times).* For $\varphi\in C_c^\infty(B(0,1))$: let $\tilde\varphi(x',t)=\chi(\frac ty)\sum_{j\le20}\frac{(-1)^jt^{2j+1}}{(2j+1)!}\partial^{2j}[\varphi_y(x-x')]$, $\chi$ a cut-off. Then $\tilde\varphi=0$, $\partial_t\tilde\varphi=\varphi_y(x-\cdot)$ at $t=0$, $|\Delta\tilde\varphi|\le Cy^{-2}(\frac ty)^{40}$, and Green's formula gives $\varphi_y*f(x)=-\iint u\Delta\tilde\varphi$, also for $u\equiv1$. So the difference is $\le Cy^{-2}\iint(\frac ty)^{40}|u(w)-u(z)|$. Join $w$ to $z$ by a hyperbolic path, use $|\nabla u|\le u|a|/t$, Harnack ($u(w)\le C(\frac yt)u(z)$ up to a factor), mean values of $|\nabla u|$ over small balls, and Cauchy–Schwarz. A fast $\varphi$ is a sum of bumps at the scales $2^ky$ with coefficients $2^{-kM/2}$. $\square$
(ii) *If $\Phi(z)\le Ce^{6d(z,w)}\Phi(w)$, then $\iint\Phi(a^\flat)^2\frac{dxdy}y\le C\iint\Phi|a|^2\frac{dxdy}y$* (Fubini). In particular $\iint X(a^\flat)^2\frac{dxdy}y\le C\mathcal G_f$. With $A(\Phi)(x)=(\iint_{|x'-x|<y}|\Phi|^2\frac{dx'dy}{y^2})^{1/2}$: $\|A(Xa^\flat)\|_1\le\int(N_*X)^{1/2}(\iint_{cone}X(a^\flat)^2\frac{dx'dy}{y^2})^{1/2}dx\le C(\mathcal N\mathcal G_f)^{1/2}$. Let $e(x)=\int_0^\infty(Xa^\flat b^\flat)(x+iy)\frac{dy}y$; $\|e\|_1\le C(\mathcal G_f\mathcal G_g)^{1/2}$.

**8.2. A paraproduct.** Split $\frac1{2\pi}k=\int_0^\infty y^{-2}K(\frac\cdot y)\frac{dy}y$, $K\in C_c^\infty(\mathbb R^2\setminus0)$ odd, and expand $K$ in products of bumps. By (i), with the odd bumps $\psi(q)=\int K(p,q)dp$, $\varphi(p)=\int K(p,q)dq$,
$$D[f,g](x)=\int_0^\infty\big[u\,\psi_y*g+v\,\varphi_y*f\big]\frac{dy}y+O(e),\qquad fg=\int_0^\infty\big[u\,\zeta_y*g+v\,\zeta_y*f\big]\frac{dy}y+O(e),\tag{8.1}$$
$u,v$ at $x+iy$, $\zeta_y=-y\partial_y\eta_y$, $\eta$ an even bump, $\int\eta=1$ (integrate $-\partial_y[(\eta_y*f)(\eta_y*g)]$). As operators $\int\psi_y\frac{dy}y=H$, $\int\varphi_y\frac{dy}y=\sqrt2H$, $\int\zeta_y\frac{dy}y=1$.
*Exchange of kernels.* If $\delta$ is fast, $\int\delta=0$ and $\int\delta_y\frac{dy}y=0$, then $\delta_y=y\partial_y\omega_y$ with $\omega$ fast, $\int\omega=0$ ($s\,\omega(s)=\int_s^\infty\delta$). Integrating by parts in $y$, $\int_0^\infty u\,\delta_y*g\frac{dy}y=-\int_0^\infty\partial_yu\,(\omega_y*g)\,dy=O(e)$. So in (8.1) $\psi$, $\varphi$, $\zeta$ may be replaced by other kernels with the same integrals.
Let $\Psi$ be an even bump with vanishing moments up to order $2M$, $\psi''=\Psi'$, $c$ such that $\int c\Psi_y*\psi''_y\frac{dy}y=H$ ($c\ne0$ exists because $\int_0^\infty\Psi*\Psi'=-\|\Psi\|_2^2$), $\chi=-H\Psi$ (fast, by the moments), and
$$\Phi_y=c\,u(\cdot,y)\,(\psi''_y*g),\qquad\mathcal P=\int_0^\infty\Psi_y*\Phi_y\frac{dy}y,\qquad -H\mathcal P=\int_0^\infty\chi_y*\Phi_y\frac{dy}y .$$
Moving $u(\cdot,y)$ out of the convolution costs $O(e)$ (with a slightly weaker $\omega$) by (i). $\int c\chi_y*\psi_y''\frac{dy}y=-H^2=1$. Therefore
$$D=\mathcal P+\mathcal Q_2+O(e),\qquad fg=-H\mathcal P+\mathcal Q_1+O(e),\tag{8.2}$$
where $\mathcal Q_2=\sqrt2\int\Psi_y*(c\,v\,\psi''_y*f)\frac{dy}y$, $\mathcal Q_1=-\frac1{\sqrt2}H\mathcal Q_2$. By the theorem of Coifman, Meyer and Stein (J. Funct. Anal. 62 (1985): $\|\int\Psi_y*\Phi_y\frac{dy}y\|_{H^1}\le C\|A(\Phi)\|_1$) and 8.1(ii), $\|\mathcal Q_i\|_{H^1}\le C(\mathcal N\mathcal G_f)^{1/2}$ and $\mathcal P\in H^1$ (norm $\le C(\mathcal N\mathcal G_g)^{1/2}<\infty$).

**8.3. The bound for $\mathcal P$.** $\|\mathcal P\|_1\le\|D\|_1+\|\mathcal Q_2\|_1+C\|e\|_1$. Since $fg\ge0$, $(-H\mathcal P)^-\le|\mathcal Q_1|+Ce$; since $H\mathcal P\in H^1$, $\int H\mathcal P=0$ and $\|H\mathcal P\|_1=2\int(-H\mathcal P)^-$. So
$$\|\mathcal P\|_{H^1}\le C\big(\|D\|_1+(\mathcal N\mathcal G_f)^{1/2}+(\mathcal G_f\mathcal G_g)^{1/2}\big).\tag{8.3}$$

**8.4. From $\mathcal P$ to $N_*X$.** Let $\kappa$ be an even bump, $\kappa\not\equiv0$, with vanishing moments up to order $2M$, $w=x'+it$. As in 8.2,
$$|\kappa_t*\mathcal P(x')-u(w)\,\kappa_t*Hg(x')|\le CX(w)a^\flat(w).\tag{8.4}$$
*(K) For all $\varepsilon_0,R$ there are $R',C'$: if $z\in cone(x)=\{|x-\operatorname{Re}z|<\operatorname{Im}z\}$, $X(z)\ge\frac12N_*X(x)$ and $\sup_{B(z,R)}(a^\flat+b^\flat)\ge\varepsilon_0$ (hyperbolic balls), then $X(z)\le C'\sup_{w\in B(z,R')}(|\kappa_t*\mathcal P(x')|+X(w)a^\flat(w))$.*
*Proof.* Otherwise there are $(f_j,g_j)$, w.l.o.g. $z=i$, $u_j(i)=v_j(i)=1$, with $\sup_{B(i,j)}(\dots)\le\frac1j$. Subtract the imaginary parts of $F_j(i),G_j(i)$; by normality $F_j\to F$, $G_j\to G$ locally uniformly, real parts $\ge0$. $a^\flat_j\to0$ locally uniformly, so $F\equiv1$. By (8.4) $\kappa_t*Hg_j(x')\to0$ for all $x',t$. The representation in 8.1(i) (weight $(\tau/t)^{40}$ near the boundary) passes to the limit: $\kappa_t$ annihilates the boundary distribution of $\operatorname{Im}G$ for all $t$, which is therefore a polynomial; by reflection $G$ is a polynomial, and $\operatorname{Re}G\ge0$ in $\mathbb C_+$ gives $\operatorname{Re}G=\alpha+\beta y$, $\alpha,\beta\ge0$. As $N_*X_j(x_j)\le2$ with $|x_j|<1$, $\alpha+\beta T\le2$ for all $T$, so $\beta=0$ and $G\equiv1$. Then $a^\flat_j+b^\flat_j\to0$ uniformly on $B(i,R)$ ($|a|,|b|\le1$ and the weights $\omega$), a contradiction. $\square$
Let $z\in cone(x)$, $X(z)\ge\frac12N_*X(x)$, and suppose $\sup_{B(z,R)}(a^\flat+b^\flat)<\varepsilon_0$. At $\operatorname{Re}z$ integrate $-\partial_t[(\eta_t*f)(\eta_t*g)]$ over $t>y$ only. By 8.1(i) the left side is $X(z)(1+O(\varepsilon_0))$. The right side is treated as in 8.2 (the exchange of kernels gives an additional boundary term $O(X(z)(a^\flat+b^\flat)(z))$) and compared with $\eta_y*(-H\mathcal P+\mathcal Q_1)$: for $t>y$ $\eta_y*\chi_t=\chi_t+O(\frac yt)$, for $t<y$ $\eta_y*\chi_t=O((\frac ty)^{20})$, as fast kernels. Since $X(x'+it)\le C(1+\frac{|x-x'|}t)^2N_*X(x)$ for $t\ge y$ and Harnack holds for $t<y$, the difference is at most $C(C_R\varepsilon_0+R^{-1/2})N_*X(x)$. So
$$X(z)\le|\eta_y*H\mathcal P|(\operatorname{Re}z)+|\eta_y*\mathcal Q_1|(\operatorname{Re}z)+Ce(x)+C(C_R\varepsilon_0+R^{-1/2})N_*X(x).$$
Choose $R$ large, then $\varepsilon_0$ small. With (K) in the other case we get, with non-tangential maximal functions of a fixed aperture,
$$N_*X\le C\big[(H\mathcal P)^*+\mathcal Q_1^*+e+\sup_{w\in\Gamma(x)}(|\kappa_t*\mathcal P(x')|+X(w)a^\flat(w))\big].$$
$L^1$ norms: $C\|\mathcal P\|_{H^1}+C\|\mathcal Q_1\|_{H^1}+C\|e\|_1+C\|A(Xa^\flat)\|_1$ (mean value over hyperbolic balls, where $Xa^\flat$ is comparable). By (8.3), 8.1(ii) and $\mathcal G_g\le C\mathcal N$ (7.5): $\mathcal N\le C(\|D\|_1+(\mathcal N\mathcal G_f)^{1/2})$, hence
$$\mathcal N\le C(\|D[f,g]\|_1+\mathcal G_f).\tag{8.5}$$

**8.5. From $\mathcal G_f$ to $\mathcal G_f^{loc}$.** *For every $\varepsilon>0$: $\mathcal G_f\le C_\varepsilon\mathcal G_f^{loc}+\varepsilon\mathcal G$.* With 7.5 and (8.5) this proves Proposition 3.
*Proof.* Let $R$ be large, $T=e^{R/4}$, $c_2=e^{-10R}$, and $\mathfrak T=\{z:g_{(w)}<c_2v(w)\ \forall w\in B(z,R)\}$.
(1) *On $\mathfrak T$.* The windows of the points $w\in B(z,R)$ of height $\sim y$ cover $B(x,e^{R/2}y)$; so $g$ has mass $\le C c_2e^{2R}yv(z)$ there, and $v$ is near $x$ up to a relative error $\le e^{-R/8}$ the Poisson integral of a measure outside $B(x,e^{R/2}y)$. Hence $v(x+it)\ge\frac12\frac tyv(z)$ for $y\le t\le Ty$ and $|b|\ge\frac12$ on $B(x+iTy,1)$. For fixed $y$ let $S=\{x:x+iy\in\mathfrak T\}$, $S'=\{\operatorname{dist}(\cdot,S)<\frac14Ty\}$. Then
$$\int_SX(x+iy)dx\le\frac2T\int_Su(x+iy)v(x+iTy)dx\le\frac CT\int_{S'}v(x'+iTy)\,\frac{1}{Ty}\!\int_{B(x',Ty)}\!u(x+iy)dx\,dx'\le\frac CT\int_{S'}X|b|^2(x'+iTy)dx' .$$
So $\iint_{\mathfrak T}X|a|^2\frac{dxdy}y\le\iint_{\mathfrak T}X\frac{dxdy}y\le\frac CT\mathcal G_g$.
(2) *$g_{(z)}\ge c_2v(z)$:* $X|a|^2\le c_2^{-1}g_{(z)}u|a|^2$.
(3) *$z\notin\mathfrak T$, $g_{(z)}<c_2v(z)$.* There is $w\in B(z,R)$ with $g_{(w)}\ge c_2v(w)$, and then $g_{(w')}\ge cc_2v(w')$ for $w'$ in a small ball $B'$ above $w$. If $a$ is small on $B'$, then $F$ is nearly constant on $B(z,1)$: by normality, for every $\varepsilon_1$ there is $C(\varepsilon_1,R)$ with $|a(z)|^2\le\varepsilon_1+C(\varepsilon_1,R)\operatorname{mean}_{B'}|a|^2$. Also by normality $\operatorname{mean}_{B(z,R_0)}|b|^2\ge c_3$, $R_0,c_3$ absolute (if $b\approx0$ near $z$, then $g_{(z)}\approx v(z)$). So $X(z)|a(z)|^2\le C\varepsilon_1\operatorname{mean}_{B(z,R_0)}X|b|^2+C'\operatorname{mean}_{B(z,R+2)}g_{(\cdot)}u|a|^2$. Integrate.
Choose $R$, then $\varepsilon_1$. $\square$

## 9. The grid and the edge terms (H3)

$C$ may now depend on $c_1$, $\Lambda$. $z_Q$ = (centre of $Q$)$+i|Q|$.

**9.1. Facts, (3.a), (3.b).** *Lengths, by induction.* If $P$ (generation $n-1$, length $\ge\frac32 2^{-n}$) is not cut, its length is $\le(2+c_1)2^{-n}$. If it is cut, $l/k\in[2^{-n},2\cdot2^{-n}]$; each old end point differs from the centre of its cell by at most $\frac1{32}2^{-n}$ and each new point from the division point by at most $\frac182^{-n}$; so the new lengths are in $[\frac34,\frac94]2^{-n}$. $l\le(\frac92+c_1)2^{-n}$ gives $k\le3$. An interval that was not cut in generation $n$ has length $\ge3\cdot2^{-n-1}$ and is cut in generation $n+1$; so it belongs to at most two generations. All decisions and slots of generation $n$ depend only on the cells of level $n$ of the points of generation $\le n-1$.
(3.a): a new point is uniform in its slot, a union of cells of level $n$, and independent of the rest; given its cell of level $n$ it is uniform in this cell. The decisions do not use more. Induction.
(3.b): given the cells of level $m$ of the older points, the points of generation $m$ have at most $C_0$ possible slots (length $2^{-m-3}$) near $x$; so the probability that one of them is within $100c_12^{-n}$ of $x$ is $\le C_0c_12^{m-n}$. Sum over $m\le n$. $\square$

**9.2. The function $N$; (3.c).** *$|N(z)|<\infty$ and $y|\nabla N(z)|\le Cf^*(z)g^*(z)$.* Differentiation of the homogeneous kernel, or of $\theta$, gives at most $y\iint_{\rho>y}\rho^{-3}f(p)g(q)dpdq$, $\rho=|q-p|+|q-x|$; by dyadic pieces $\rho\sim2^ky$ this is at most $C\sum_k2^{-k}u(x+i2^ky)v(x+i2^ky)\le Cf^*g^*$, since $2^{-k}=2^{-k/2}2^{-k/2}$. $\square$ For two intervals of successive generations, one inside the other, the points $z_{Q^\sharp}$ have a bounded hyperbolic distance; so (3.c) follows from this and from 7.2.

**9.3. Proof of Lemma 4.** Put $A(y)=\int_{4Q^\sharp}X(x+iy)dx$, $A_j=A(2^{-j}|Q^\sharp|)$.
(a) *$2^{-j}A_j\le CX_Q^*|Q|$:* $u(x+iy)\le C\frac{|Q|}yu(x+i|Q|)\le C2^jf^*_Q$ and $\int_{4Q^\sharp}v(x+iy)dx\le C|Q|g^*_Q$.
(b) *$A_j\le2A_{n_0}+C(j-n_0+1)\sum_{n_0\le m\le j}\mathcal G(5Q;m)$ for $j>n_0$:* $|y\partial_yX|\le X(|a|+|b|)$, so with $S=\max_{n_0\le i\le j}\sup A$ on $[2^{-j}|Q^\sharp|,2^{-n_0}|Q^\sharp|]$, by Cauchy–Schwarz $S\le A_{n_0}+(C(j-n_0+1)S)^{1/2}(\sum\mathcal G(5Q;m))^{1/2}$.
So
$$\sum_{j\ge0}2^{-j}A_j\le C(n_0+1)X^*_Q|Q|+C\sum_{m\ge n_0}(m+1)2^{-m}\mathcal G(5Q;m).\tag{9.1}$$
(c) *Mean values.* Given $\mathcal F_n$, an end point $e$ of $Q$ is uniform in a cell of length $\ge c|Q|$. For $i\ge j$
$$\mathbb E[u(e+i2^{-j}|Q|)\,v(e+i2^{-i}|Q|)\mid\mathcal F_n]\le\frac C{|Q|}A_j$$
and the same with $u,v$ exchanged: $u(\cdot+i2^{-j}|Q|)$ is comparable to a constant on intervals of length $2^{-j}|Q|$, and the mean of $v(\cdot+i2^{-i}|Q|)$ over such an interval is $\le Cv(\cdot+i2^{-j}|Q|)$. Also $\mathbb E[v(e+i2^{-i}|Q|)|\mathcal F_n]\le Cg_Q^*$. ($|Q|$ and $|Q^\sharp|$ are comparable; Harnack.)
(d) *First sum of $\mathcal E_Q$:* $\mathbb E[\varphi_k\gamma_k|\mathcal F_n]\le C(k+1)X_Q^*+\frac C{|Q|}\sum_{i,j\le k}A_{\min(i,j)}$, and $\sum_k2^{-k}\sum_{i\le k}(k-i+1)A_i\le C\sum_i2^{-i}A_i$. *Second sum:* $d^{-1}m_g(B(e,2d))\le Cv(e+id)$, $m_f(B(e,t))\le Ctu(e+it)$; so its mean is at most $\frac C{|Q|}\sum_d\sum_{t\le d}tA(d)\le C\sum_j2^{-j}A_j$. *Third sum:* $\le C\sum_k(k+1)^32^{-k}X^*_Q|Q|$. With (9.1) this is the first claim.
*The sum over $\mathcal T$:* $\{Q\in\mathcal T\}\in\mathcal F_n$, so take conditional expectations. For fixed $m$ a point $(x,y)$ lies in the region of $\mathcal G(5Q;m)$ only if $|Q|\sim2^my$ and $x\in5Q^\sharp$, that is for at most $C$ intervals; so $\sum_{Q\in\mathcal T}\mathcal G(5Q;m)\le C\mathcal G$, and $\sum_{m\ge n_0}(m+1)^22^{-m}\le C(n_0+1)^22^{-n_0}$. $\square$

## 10. Localization: Lemmas 5 and 6

$\rho=\rho(z;p,q)=|p-q|+|q-z|\sim\max(|z-p|,|z-q|)$; $|k|\le C\rho^{-2}$, $|\nabla k|\le C\rho^{-3}$. $E_Q:=X_Q^*|Q|+\mathcal E_Q$. $\int_{\mathbb R}\frac{dz}{(\lambda+|q-z|)^2}\le\frac C\lambda$, $\int\frac{dz}{(\lambda+|q-z|)^3}\le\frac C{\lambda^2}$.

**10.1. Edge inequality.** *With $d_q=\operatorname{dist}(q,\partial Q)$ and $f\odot g=f(p)g(q)+g(p)f(q)$:*
$$\iint_{p\in Q,\,q\notin Q,\,|p-q|\le8|Q|}\frac{f\odot g}{|p-q|}\,dpdq+\iint_{Q\times Q}\frac{f\odot g}{|p-q|+d_q}\,dpdq+\int_{d_q\le8|Q|}\big(f_Q^*g+g_Q^*f\big)(q)\Big(1+\log^+\frac{|Q|}{d_q}\Big)^2dq\ \le\ CE_Q .$$
*Proof.* Let $e$ be the end point between $p$ and $q$ (resp. the end point next to $q$) and sort by dyadic distances from $e$. $|p-q|=|p-e|+|q-e|$ in the first integral. One of the functions, say $f$, is taken at distance $\sim\tau$, the other at distance $\sim d$, with the factor $\max(\tau,d)^{-1}$; in the second integral the mass of $B(e,2\tau)$, $\tau\ge d$, meets an annulus of radius $d$. If the larger distance belongs to $f$: $\tau^{-1}m_f(B(e,2\tau))\,m_g(B(e,2d))\le Cu(e+i\tau)\,d\,v(e+id)$, a term of the first sum in $\mathcal E_Q$. If it belongs to $g$: $d^{-1}m_g(B(e,2d))m_f(B(e,2\tau))$, $\tau\le d$, a term of the second sum. Distances $\gtrsim|Q|$ give $CX^*_Q|Q|$. The third integral is bounded by the third sum. $\square$

**10.2. Proof of Lemma 5.** For a.e. $z\in Q$, $W(z):=D[f,g]-D[f1_Q,g1_Q]=\frac1{2\pi}\iint_{(p,q)\notin Q\times Q}f(p)g(q)k(z-p,z-q)dpdq$. Let $W=W_1+W_2$, $W_2$ the part with the factor $\theta(\rho/|Q^\sharp|)$.
$|W_2(z)-W_2(z')|\le C|Q|\iint_{\rho\ge|Q^\sharp|}\rho^{-3}fg\le C\sum_k2^{-k}\langle f\rangle_{2^kQ}\langle g\rangle_{2^kQ}\le CX_Q^*$ for $z,z'\in Q$. In $W_1$, $\rho\le2|Q^\sharp|$ and $(p,q)\notin Q\times Q$: if $q\notin Q$ or $p\notin Q$, integration over $z\in Q$ gives at most $\frac C{|p-q|+d_q}$ for $q\notin Q$ and $\frac C{|p-q|}$ for $q\in Q$, $p\notin Q$. For $p,q\notin Q$ on the same side of $Q$ sort by distances from the end point; this is again covered by the proof of 10.1. So $\int_Q|W_1|\le CE_Q$, and the first integral in (a) is $\le2\int_Q|W-W_2(z_0)|\le CE_Q$. For $z\notin Q$, $\int_{\mathbb R\setminus Q}|D[f1_Q,g1_Q]|\le C\iint_{Q\times Q}\frac{f(p)g(q)}{|p-q|+d_q}\le CE_Q$.
(b) $W_2(z)$, $z$ = centre of $Q^\sharp$, differs from $D_Q^\sharp=N(z_{Q^\sharp})$ only by the pairs in $Q\times Q$ with $\rho\sim|Q|$, that is by $\le CX_Q$; and $||Q|D_Q-|Q|W_2(z)|\le CE_Q$. $\square$

**10.3. The comparison of $fg$ with $\hat f\hat g$.** *For $z\in S$ let $\Pi_z=\emptyset$, for $z\in Q'$ let $\Pi_z=Q'\times Q'$. Then*
$$\int_{\mathbb R}\Big|\iint_{Q\times Q\setminus\Pi_z}\big(f(p)g(q)-\hat f(p)\hat g(q)\big)k(z-p,z-q)\,dpdq\Big|dz\le C\sum_{Q'}E_{Q'} .$$
*Proof.* Decompose $Q\times Q$ into products of stops and of points of $S$. Consider $p\in Q'$, $q\in P$, $P$ a stop with $|P|\le|Q'|$ or a point of $S$ (the case with $p,q$ exchanged is symmetric, since $\rho$ is).
*Far part, $\rho\ge4|Q'|$.* $\hat f,\hat g$ have the same integrals as $f,g$ over the stops, so the kernel may be replaced by its oscillation $\le C|Q'|\rho^{-3}$; integration in $z$ and summation over $P$ give $C|Q'|m_f(Q')\int\frac{g(q)dq}{(|q-Q'|+|Q'|)^2}\le Cm_f(Q')g_{Q'}^*\le CX^*_{Q'}|Q'|$.
*Near part, $\rho<4|Q'|$.* Absolute values. If $q\in Q'$, then $z\notin Q'$ and the integral over $z$ is $\le\frac C{|p-q|+d_q}$; if $q\notin Q'$, it is $\le\frac C{|p-q|}$. For $fg$ use 10.1 for $Q'$. For $\hat f\hat g$: $\hat f=\langle f\rangle_{Q'}$ on $Q'$, and $\int_{Q'}\frac{dp}{|p-q|+d_q}\le C(1+\log^+\frac{|Q'|}{d_q})$, $d_q=\operatorname{dist}(q,\partial Q')$. It remains to replace $\hat g$ by $g$ in $\langle f\rangle_{Q'}\int\hat g(q)(1+\log^+\frac{|Q'|}{d_q})dq$: on a stop $P$ with $\operatorname{dist}(P,Q')\ge|P|$ the logarithm is comparable to a constant; for the at most two stops $P$ next to $Q'$ with $\operatorname{dist}(P,Q')<|P|$ the integral is $\le Cm_g(P)(1+\log\frac{|Q'|}{|P|})$, and $P\subset B(e,3|P|)$, so this is at most a term of the third sum of $\mathcal E_{Q'}$; $P=Q'$ gives $CX_{Q'}|Q'|$. $\square$

**10.4. Proof of Lemma 6.** By Lemma 5(a) for $Q$, in $L^1(Q)$ up to $CE_Q$: $D[f,g]-D_Q=D[f1_Q,g1_Q]$. On $S$ the difference $D[f1_Q,g1_Q]-\Delta$ is the integral in 10.3. On $Q'$, by Lemma 5(a) for $Q'$, up to $CE_{Q'}$ in $L^1(Q')$: $D_{Q'}=D[f,g]-D[f1_{Q'},g1_{Q'}]$, so $D_{Q'}-D_Q-\Delta=\{D[f1_Q,g1_Q]-D[f1_{Q'},g1_{Q'}]\}-\Delta$ is the integral in 10.3 minus $\langle f\rangle_{Q'}\langle g\rangle_{Q'}D[1_{Q'},1_{Q'}]$, whose $L^1$ norm is $\le CX_{Q'}|Q'|$ ($D:L^2\times L^2\to L^1$). For $z\notin Q$: $\int_{\mathbb R\setminus Q}|\Delta|\le C\iint_{Q\times Q}\frac{\hat f(p)\hat g(q)}{|p-q|+\operatorname{dist}(q,\partial Q)}$; replace $\hat f\hat g$ by $fg$ as in 10.3 (the kernel is comparable to a constant on products of stops that are far from each other or from $\partial Q$; the other products are estimated as the near part). $\square$

## 11. Lemma 7 and (N1′)

$\tilde u=\operatorname{Im}F$, so $\tilde u(\cdot+i0)=Hf$, $|\nabla\tilde u|=|\nabla u|\le u/y$.

**11.1. Two facts for one interval.** Let $e$ be an end point of $J$ and $0<y\le|J|$. (i) $|\tilde u(e+iy)-\tilde u(z_J)|\le C\big(f_J^*+\sum_{2^{-j}|J|\ge y}u(e+i2^{-j}|J|)\big)$ (integrate $|\nabla\tilde u|$). (ii) *For every constant $c$*
$$\mathcal B_J(c):=\int_{\partial T_J\cap\{y>0\}}\big(y\,\partial_n[v(\tilde u-c)]-v(\tilde u-c)\partial_ny\big)d\sigma=-\int_Jg\,dx\,(\tilde u(z_J)-c)+O(E_J)\qquad(n\text{ exterior to }T_J).$$
Proof of (ii): for the constant function $\tilde u(z_J)-c$ in place of $\tilde u-c$ this is Green's formula in $T_J$ for $v$ and $y$: $\oint(y\partial_nv-v\partial_ny)=0$, and the bottom contributes $+\int_Jg$. The rest contains $\tilde u-\tilde u(z_J)$: on the top it is $O(f_J^*)$ and $v,y|\nabla v|\le Cg_J^*$, which gives $O(X_J^*|J|)$; on the vertical sides it is at most
$$C\sum_e\int_0^{|J|}\Big(f_J^*+\sum_{2^{-j}|J|\ge y}u(e+i2^{-j}|J|)\Big)v(e+iy)\,dy\le C\sum_e\sum_k2^{-k}|J|\varphi_k(e)\gamma_k(e)\le CE_J.\qquad\square$$

**11.2.** *With $c=\tilde u(z_Q)$:*
$$\iint_{R_Q}2y\nabla v\cdot\nabla\tilde u\,dxdy=\int_Sg\,(Hf-\tilde u(z_Q))dx+\sum_{Q'}m_g(Q')(\tilde u(z_{Q'})-\tilde u(z_Q))+O(\mathrm{Err}(Q)).$$
*Proof.* $2\nabla v\cdot\nabla\tilde u=\Delta[v(\tilde u-c)]$. Green's formula in $R_Q$ with the weight $y$: the bottom gives $\int_Sg(Hf-c)$; $\partial T_Q$ gives $\mathcal B_Q(c)=O(E_Q)$ by (ii) with $J=Q$; $\partial T_{Q'}$ has the opposite normal and gives $-\mathcal B_{Q'}(c)$. (Common pieces of boundaries of neighbouring boxes are counted twice with opposite signs. For infinitely many stops take finite unions and pass to the limit.) $\square$

**11.3.** (a) $\int_Sg\,|H\hat f-Hf+\tilde u(z_Q)|dx\le C\,\mathrm{Err}(Q)$; (b) $\sum_{Q'}\langle g\rangle_{Q'}\big|\int_{Q'}H\hat f\,dx-|Q'|(\tilde u(z_{Q'})-\tilde u(z_Q))\big|\le C\,\mathrm{Err}(Q)$.
*Proof.* (a) On $Q$, $Hf-H(f1_Q)=H(f1_{Q^c})$; for $x\in Q$ at distance $d_x$ from $\partial Q$, $|H(f1_{Q^c})(x)-\tilde u(z_Q)|\le Cf^*_Q+C\int_{q\notin Q,\,|q-x|\le4|Q|}\frac{f(q)}{|x-q|}dq$ (kernels of $H$ and of $\tilde u(z_Q)$ differ by $O(|Q|(|Q|+|q-x|)^{-2})$ for far $q$; $\int_Qf\cdot O(|Q|^{-1})$ is $O(f^*_Q)$). Integrate against $g$ over $Q$: $\le CE_Q$ by 10.1. Next, on $S$, $H(f1_Q)-H\hat f=\sum_{Q'}H[(f-\langle f\rangle_{Q'})1_{Q'}]$; for $\operatorname{dist}(x,Q')\ge|Q'|$ use the mean value 0: $\int g(x)\frac{|Q'|m_f(Q')}{\operatorname{dist}^2}dx\le CX_{Q'}^*|Q'|$; for $x\notin Q'$ near $Q'$ use 10.1 for $Q'$ (first integral, and the third one for the constant $\langle f\rangle_{Q'}$).
(b) By antisymmetry of $H$ on $Q'$: $\int_{Q'}H(1_{Q'}\hat f)=\langle f\rangle_{Q'}\int_{Q'}H1_{Q'}=0$. So $\int_{Q'}H\hat f=\int_{Q'}H(\hat f1_{Q\setminus Q'})$. For $x\in Q'$, $|H(\hat f1_{Q\setminus Q'})(x)-[\tilde u(z_{Q'})-\tilde u(z_Q)]|\le C(f_{Q'}^*+f^*_{Q})$ + near parts, where the part from $f1_{Q^c}$, $H(f1_{Q^c})-\tilde u(z_Q)$, is as in (a), and in $Q$ the stops $P\ne Q'$ are treated by the mean value 0 of $f-\hat f$ (far: $\sum_P\frac{|P|m_f(P)}{(\operatorname{dist}(P,Q')+|P|+|Q'|)^2}$; near: logarithms). After multiplication with $\langle g\rangle_{Q'}$ and integration over $Q'$: near parts at the end points of $Q'$ are bounded by 10.1 for $Q'$ (with $g$ replaced by its mean: third integral), the terms with $|P|\le|Q'|$ give $\langle g\rangle_{Q'}|Q'|f_{Q'}^*$. The terms with $|P|>|Q'|$ are summed over $Q'$ for fixed $P$: $|P|m_f(P)\sum_{Q'}\frac{m_g(Q')}{(\operatorname{dist}(P,Q')+|P|)^2}\le Cm_f(P)g_P^*$, and for the $Q'$ next to $P$ the factor $1+\log\frac{|P|}{\operatorname{dist}(Q',\partial P)+|Q'|}$ is absorbed by the third integral in 10.1 for $P$. The term with $f_Q^*$ belongs to the near part at $\partial Q$ or is $\langle g\rangle_{Q'}|Q'|f_Q^*$, whose sum over $Q'$ is $\le f_Q^*m_g(Q)\le CX_Q^*|Q|$. $\square$

**11.4. Lemma 7** follows: $\int\hat gH\hat f=\int_SgH\hat f+\sum_{Q'}\langle g\rangle_{Q'}\int_{Q'}H\hat f$; compare with 11.2 by 11.3. $\square$

**11.5. Proof of (N1′).** $\hat c_{Q'}$ is the Poisson extension of $Hf^{[n]}$ at $z_{Q'^\sharp}$. Compare $\frac1{|Q'|}\int_{Q'}H\hat f$ with it.
(1) *Same function, two kernels.* Away from $Q'$ the kernels of $\frac1{|Q'|}\int_{Q'}H\,dx$ and of $H$ followed by the Poisson kernel of $z_{Q'^\sharp}$ differ by $O(|Q'|(|Q'|+\operatorname{dist})^{-2})$; near $Q'$ and for large neighbouring stops one argues as in 11.3(b).
(2) *Later stops* $P$ (not yet averaged in $f^{[n]}$, of length $\le C|Q'|$): mean value 0, effect $\le\sum_P\frac{|P|m_f(P)}{(\operatorname{dist}(P,Q')+|Q'|)^2}\le Cf_{Q'}^*$, and near parts at $\partial Q'$ as before.
(3) *End points.* For an earlier stop $J$ (or $J=Q$) and an end point $e$ of $J$, $J^{(n)}$ and $J$ differ by an interval of length $\le c_12^{-n}\le C|Q'|$ at $e$. $\hat f$ and $f^{[n]}$ have the same integral over $J\cup J^{(n)}$; so the difference is a mass $\mu_e\le C(m_f(B(e,C|Q'|))+|Q'|\langle f\rangle_J)$ that is moved from a neighbourhood of $e$ into $J$. At $Q'$ its effect on $\hat c$ is $\le C\mu_e\min\big(\frac1d,\frac{|J|}{d^2}\big)$, $d=\operatorname{dist}(Q',e)+|Q'|$. Multiply by $m_g(Q')$ and sum over the stops $Q'$ with $|Q'|\sim t$ and distance $\sim d$ from $e$, then over $t\le d$:
$$C\sum_{d\le|J|}\frac{m_g(B(e,2d))}d\sum_{t\le d}\big(m_f(B(e,Ct))+t\langle f\rangle_J\big)+C\,g_J^*\sum_{t\le|J|}\big(m_f(B(e,Ct))+t\langle f\rangle_J\big)\le CE_J .\tag{11.1}$$
This is the second sum in $\mathcal E_J$, and the third one. $\square$

## 12. FAR periods

**12.1.** *For $0<\sigma<\frac12$ and disjoint intervals $Q'\subset Q$: $\sum|Q'|(X_{Q'}^*)^\sigma\le C_\sigma|Q|(X_Q^*)^\sigma$.* *Proof.* $f_{Q'}^*\le C\inf_{Q'}M(f1_{4Q})+Cf_Q^*$ (the terms with $2^kQ'\subset4Q$, resp. the others, where $2^{-k/2}\langle f\rangle_{2^kQ'}\le C2^{-j/2}\langle f\rangle_{2^jQ}$). So the sum is $\le C\int_Q(M(f1_{4Q})+f_Q^*)^\sigma(M(g1_{4Q})+g_Q^*)^\sigma dx$. By Hölder and Kolmogorov's inequality ($2\sigma<1$, $M:L^1\to L^{1,\infty}$) this is $\le C|Q|(f_Q^*g_Q^*)^\sigma$. $\square$

**12.2. (F0).** $Q$ itself is no stop, because $\rho_Q>r_1\ge r_0$. An interval $I\subset Q$ of the grid that is not contained in a stop satisfies $|D_I^\sharp|<\frac32\mathfrak D$ and $r_0X_I^*<|D_I^\sharp|$. A stop has a predecessor of this kind in the previous generation; by (3.c) $X^*_{Q'}\le CX_I^*\le C\mathfrak D/r_0$ and $|D^\sharp_{Q'}|\le\frac32\mathfrak D+C\mathfrak D/r_0\le2\mathfrak D$. For $z\in R_Q$ the smallest interval $I\ni x$ of the grid with $|I|\ge y$ is not contained in a stop $Q'$ (else $y\le|Q'|$ and $z\in T_{Q'}$) and $|I|\le Cy$; so $X(z)\le CX_I^*\le C\mathfrak D/r_0$. $\square$

**12.3. (F1).** $X=X^{1-s}X^s\le(C\mathfrak D/r_0)^{1-s}X^s$ on $R_Q$, $\mathfrak D=\rho_QX_Q^*$, and (2.b). $\square$ **(F2).** $X^*_{Q'}\le(C\mathfrak D/r_0)^{1-s'}(X_{Q'}^*)^{s'}$ and 12.1 with $\sigma=s'$. $\square$

**12.4. (F3).** The second inequality is Hölder's inequality with the exponents $\frac{s'}{s'-s}$, $\frac{s'}s$ and 12.1 for $s'$. For the first let $f_1=f1_{4Q}$, $g_1=g1_{4Q}$. For $z\in T_Q$, $x\in Q$: $N[f,g](z)-N[f_1,g_1](z)$ varies by at most $CX_Q^*$ (pairs with $\rho\ge c|Q|$), and $|N[f_1,g_1](z_{Q^\sharp})|\le CX_Q^*$. So
$$|N(z)-D_Q^\sharp|\le\sup_{y'}|N[f_1,g_1](x+iy')|+CX_Q^* .$$
The maximal truncations of a bilinear Calderón–Zygmund operator map $L^1\times L^1$ to $L^{1/2,\infty}$ (L. Grafakos, R. Torres, *Maximal operator and weighted norm inequalities for multilinear singular integrals*, Indiana Univ. Math. J. 51 (2002)); the smooth cut-off $\theta$ changes them by at most $C\,Mf_1Mg_1$, which is also in $L^{1/2,\infty}$. Let $Q'$ be a jump, $x\in Q'$: $|N(x+i|Q'^\sharp|)-D^\sharp_{Q'}|\le CX^*_{Q'}\le C\mathfrak D/r_0$, so $|N(x+i|Q'^\sharp|)-D_Q^\sharp|\ge\frac38\mathfrak D$ and, as $CX_Q^*\le C\mathfrak D/r_1$, the supremum is $\ge\frac14\mathfrak D$ on $W$. Hence $|W|\le C\big(\frac{m_f(4Q)m_g(4Q)}{\mathfrak D}\big)^{1/2}\le C|Q|\rho_Q^{-1/2}\le C|Q|r_1^{-1/2}$. $\square$

**12.5. (F4).** By Lemma 6, $\sum_{Q'}|Q'|D_{Q'}+\int_SD[f,g]=|Q|D_Q+\int_Q\Delta\,dz+O(\mathrm{Err}(Q))$, and $\int_Q\Delta=\int_{\mathbb R}\Delta+O(\mathrm{Err}(Q))$. Since $\int_{\mathbb R}D[\hat f,\hat g]=\int\hat gH\hat f$ (the symbol of $D$ at $\zeta=0$ is $-i\operatorname{sgn}\xi$), Lemma 7 gives
$$\Big|\int_{\mathbb R}\Delta\Big|\le\iint_{R_Q}2y|\nabla v||\nabla u|dxdy+C\,\mathrm{Err}(Q)\le\iint_{R_Q}X(|a|^2+|b|^2)\frac{dxdy}y+C\,\mathrm{Err}(Q)=\mathcal G(Q)+C\,\mathrm{Err}(Q).$$
Take absolute values. $\square$ (The inequality $|\int\Delta|\le\mathcal G(Q)$ is the point where cancellation is used: the mean value of $D$ moves only by an energy.)

## 13. NEAR periods

**(N0).** Theorem E for $\hat f,\hat g\in L^2$. By Lemma 6 $\int_{\mathbb R}|\Delta|\le\int_S|D-D_Q|+\sum|Q'||D_{Q'}-D_Q|+C\mathrm{Err}(Q)\le\mathfrak B(Q)+C\mathrm{Err}(Q)$, because $|S|+\sum|Q'|=|Q|$. $\square$ **(N1′)**: 11.5.
**(N1).** For a window $\langle g\rangle_{Q'}\ge c\langle g\rangle_{Q'^\flat}\ge c\Lambda_w^{-1}g^*_{Q'^\sharp}$ and $f^*_{Q'^\sharp}\le K^{-1}|\hat c_{Q'}|$; so $\sum X_{Q'}^*|Q'|\le\frac{C\Lambda_w}K\sum\langle g\rangle_{Q'}|Q'||\hat c_{Q'}|\le\frac{C\Lambda_w}K\big(\int\hat g|H\hat f|+C\mathrm{Err}(Q)\big)$ by (N1′); use (N0). $\square$

**(N2).** *Step 1: a majorant.* For $z\in R_Q$ both $|F'(z)-\hat F'(z)|$ and $\frac1y|u(z)-\hat u(z)|$ are at most $C\Theta(z)$,
$$\Theta(z)=\sum_{Q'\text{ far}}\frac{|Q'|m_f(Q')}{|z-Q'|^3}+\sum_{Q'\text{ near}}\int_{Q'}\frac{f(p)+\langle f\rangle_{Q'}}{|z-p|^2}dp+\int_{Q^c}\frac{f(p)}{|z-p|^2}dp,$$
"near" meaning $|z-Q'|<|Q'|$ ($F'(z)=-\frac i\pi\int\frac{f(p)dp}{(z-p)^2}$, $P_z(p)=\frac y{\pi|z-p|^2}$, and $f-\hat f$ has mean value 0 on the stops). *Let $R'$ be the set of the good $z\in R_Q$ with $|x-e|\ge10y$ for all end points $e$ of all stops $Q'$ with $|Q'|\ge y$. Then*
$$\iint_{R'}g_{(z)}\Theta(z)\,dxdy\le C\,\mathrm{Err}(Q).\tag{13.1}$$
Far stops: with $\tau=|z-Q'|\ge|Q'|$, dyadic, $\iint_{|z-Q'|\sim\tau}g_{(z)}dxdy\le C\tau\,m_g(B(Q',C\tau))$; the sum is $\le Cm_f(Q')g^*_{Q'}$. Near stops: $x\notin Q'$ (else $y<|Q'|$ and $z\in T_{Q'}$), $y\le\frac1{10}|x-e|$; so $\int dy$ gives a factor $\le|x-p|$ and the window of $g_{(z)}$ is small compared with $|x-p|$: the contribution is $\le C\iint_{p\in Q',q\notin Q'}\frac{(f(p)+\langle f\rangle_{Q'})g(q)}{|p-q|}\le CE_{Q'}$ by 10.1. The part of $Q^c$ is the same with 10.1 for $Q$ (good points have distance $\ge10y$ from $\partial Q$).
*Step 2: discarded points.* (a) $c_1c|Q|\le y\le|Q|$: $\iint X\frac{dxdy}y\le C\int_{Q}X\le CX_Q^*|Q|$. (b) $|x-e|<10y$, $e$ an end point of a stop with $|Q'|\ge y$: $\iint X\frac{dxdy}y\le C\int_0^{|Q'|}X(e+iy)dy\le C\mathcal E_{Q'}$. (d) Points of $R'$ at which $\sum_{J,e}\mu_e(y)\min(\frac1d,\frac{|J|}{d^2})\ge u(z)$, $d=|x-e|$, $\mu_e(y)=m_f(B(e,Cy))+y\langle f\rangle_J$, sum over the end points of the stops $J$ with $|J|\ge y$ and of $Q$: as $g_{(z)}u|a|^2\frac1y\le\frac1yg_{(z)}u$, their contribution is at most $\sum_{J,e}\iint g_{(z)}\mu_e(y)\min(\frac1d,\frac{|J|}{d^2})\frac{dxdy}y$, which is estimated by (11.1), $\le C\mathrm{Err}(Q)$. (c) Points of $R'$ with $|u-\hat u|\ge\frac12u$: $g_{(z)}u|a|^2\frac1y\le2g_{(z)}\frac{|u-\hat u|}y$, by (13.1) $\le C\mathrm{Err}(Q)$.
*Step 3: $|\hat F(z)|\le CK\Lambda_wu(z)$ for the remaining good $z$.* Let $n=n(y)$ and $I\ni x$ the interval of generation $n$. $I$ is not contained in a stop ($y\le|I|$), so $I$ was tested and is not a window. $B(x,\frac y2)\subset I^\flat$, as $x$ is $\ge10y$ away from the end points and the end cells have length $c_12^{-n}<2y$. Hence $\langle g\rangle_{I^\flat}\ge\frac y{|I|}g_{(z)}\ge cc_1\Lambda^{-1}g^*(z)\ge cc_1^{3/2}\Lambda^{-1}g^*_{I^\sharp}\ge\Lambda_w^{-1}g_{I^\sharp}^*$ (the shift by $\log\frac1{c_1}$ scales costs $c_1^{1/2}$). So the other condition fails: $|\hat c_I|<Kf^*_{I^\sharp}\le CKf^*(z)\le CK\Lambda u(z)$. Now $\operatorname{Im}\hat F(z)-\hat c_I$ has two parts: $\operatorname{Im}F^{[n]}(z)-\operatorname{Im}F^{[n]}(z_{I^\sharp})$, at most $C\operatorname{Re}F^{[n]}(z)$ (bounded hyperbolic distance), and $\operatorname{Im}(\hat F-F^{[n]})(z)$. $\hat f-f^{[n]}$ comes from later stops (length $\le Cy/c_1$, distance from $z$ at least $c$ times their length plus $cy$, after Step 2(b)) and from the shift of end points by $\le c_12^{-n}\le2y$, whose effect at $z$ is at most $Cu(z)$ by Step 2(d) (as in 11.5(3)); so this part and $|\operatorname{Re}(\hat F-F^{[n]})(z)|$ are $\le C\int\frac{y(f+\hat f)(p)}{|z-p|^2}dp\le C(u+\hat u)(z)$. As $\hat u\le\frac32u$, $|\hat F(z)|\le C(K\Lambda+1)u(z)$.
*Step 4: $\mathbf m\hat g(z)\ge cg_{(z)}$ for these $z$.* Let the stop $P$ meet $B(x,\frac y2)$. If $x\in P$, then $|P|\le y$ since $z\notin T_P$; if $x\notin P$ and $|P|>y$, its end point next to $x$ is within $\frac y2$ of $x$, excluded by Step 2(b). So $|P|\le y$ and $|P\cap B(x,\frac34y)|\ge\frac14|P|$: at least a quarter of the mass $m_g(P)$ stays in $B(x,\frac34y)$.
*Step 5.* For the remaining $z$: $g_{(z)}\frac{u|a|^2}y=g_{(z)}\frac{y|F'|^2}u\le2g_{(z)}\frac{y|\hat F'|^2}u+2g_{(z)}\frac{y|F'-\hat F'|^2}u$; in the second term $y|F'-\hat F'|\le u+\hat u\cdot C\le Cu$, so it is $\le Cg_{(z)}\Theta(z)$, and (13.1) applies. In the first term $\frac1u\le C(K\Lambda_w)^2\frac{\hat u}{|\hat F|^2}$ by Step 3 and $\hat u\ge\frac12u$. So $\mathcal G_f^{good}(Q)\le C(K\Lambda_w)^2\iint\mathbf m\hat g\,\hat u\big|\frac{\hat F'}{\hat F}\big|^2y\,dxdy+C\mathrm{Err}(Q)$; use (N0). $\square$

## 14. Lemma 8

Here $C_0$ is absolute. $g_{(z)}\le C_0v(z)$. Let $a_i(z)$ be the supremum of $|a|$ over the points $x+it$, $2^iy\le t\le2^{i+1}y$; $a_i\le C_0\operatorname{mean}|a|$ over a hyperbolic ball of radius 1. $c_4>0$ is a small absolute constant ($2^{C_0c_4}\le2^{1/8}$).
(0) *For $i\ge0$ and $w=x+i2^iy$: $\iint v(z)\,u(w)a_i(z)^2\frac{dxdy}y\le C_0\mathcal G_f$* and the same with $f,g$ exchanged: at the height $2^iy$ the factor $u\,a_i^2$ is comparable to a mean over $B(x,2^iy)$, and the mean of $v(\cdot+iy)$ over this interval is $\le C_0v(w)$.
(i) *$u(z)<\Lambda^{-1}f^*(z)$.* There is $j\ge1$ with $u(z)\le C_0\Lambda^{-1}2^{-j/2}(1+j)^2u(x+i2^jy)$. So $\log_2\frac{u(x+i2^jy)}{u(z)}\ge\frac j2+\log_2\Lambda-C_0-2\log_2(1+j)>0$, and since $|\partial_{\log t}\log u|\le|a|$, not all $a_i$, $i\le j$, are $<c_4$. Let $i\le j$ be the largest index with $a_i\ge c_4$. Then $u(x+i2^jy)\le C_02^{C_0c_4(j-i)}u(x+i2^iy)$ and
$$X(z)\le C_0\Lambda^{-1}2^{-j/4}v(z)u(x+i2^iy)\le C_0c_4^{-2}\Lambda^{-1}2^{-j/4}v(z)\,u(x+i2^iy)a_i(z)^2 .$$
Sum over $i\le j$ and use (0): $\iint_{(i)}X\frac{dxdy}y\le C_0\Lambda^{-1}\mathcal G_f$.
(ii) *$g_{(z)}<\Lambda^{-1}g^*(z)$.* The integrand is $\le\Lambda^{-1}\sum_k2^{-k/2}v(x+i2^ky)\,u(z)|a(z)|^2$. Let $b_i$ be defined like $a_i$. If all $b_i<c_4$ for $i\le k$, then $2^{-k/2}v(x+i2^ky)\le C_02^{-k/4}v(z)$, which gives $C_0\Lambda^{-1}\mathcal G_f$. Otherwise let $i\le k$ be the largest index with $b_i\ge c_4$: $2^{-k/2}v(x+i2^ky)\le C_0c_4^{-2}2^{-k/4}v(x+i2^iy)b_i(z)^2$; with $|a|\le1$ and (0) (roles exchanged) this gives $C_0\Lambda^{-1}\mathcal G_g$.
(iii) *$x$ within $10y$ of an end point of the interval of generation $n(y)$ that contains $x$, $y\le c_12^{-n}$.* By (3.b) the probability is $\le C_0c_1$ for every fixed $z$, and $f,g$ are not random: expectation $\le C_0c_1\mathcal G_f$. $\square$

## 15. Proposition 9, the sum over the periods, Theorem 1

**15.1. Proof of Proposition 9.** Let $\Sigma=V(Q)|Q|-\sum_{Q'}V(Q')|Q'|+A\int_S|D|$, $x_Q=X_Q^*|Q|$. Note $|D^\sharp_{Q}||Q|\le|D_Q||Q|+CE_Q$ and conversely (Lemma 5(b)).
*FAR.* By (F4) $\Sigma\ge C_1(1+\rho_Q)^{1-s}x_Q-C_1\sum_{Q'}(1+\rho_{Q'})^{1-s}x_{Q'}-A\mathcal G(Q)-CA\,\mathrm{Err}(Q)$.
Returns: $(1+\rho_{Q'})^{1-s}\le2r_0^{1-s}$, so by (F2) their sum is $\le Cr_0^{1-s}(\frac{\rho_Q}{r_0})^{1-s'}x_Q=C(\frac{r_0}{\rho_Q})^{s'-s}\rho_Q^{1-s}x_Q\le\frac18\rho_Q^{1-s}x_Q$ (line 6 of H7).
Jumps: $(1+\rho_{Q'})^{1-s}X_{Q'}^*=(X_{Q'}^*)^s(X^*_{Q'}+|D^\sharp_{Q'}|)^{1-s}\le(3\mathfrak D)^{1-s}(X_{Q'}^*)^s$ by (F0); with (F3) the sum is $\le C\delta^{1-s/s'}\mathfrak D^{1-s}(X_Q^*)^s|Q|\le Cr_1^{-(1-s/s')/2}\rho_Q^{1-s}x_Q\le\frac18\rho_Q^{1-s}x_Q$.
(F1): $(A+1)\mathcal G(Q)\le2AC\rho_Q^{1-s}x_Q\le\frac14C_1\rho_Q^{1-s}x_Q$, as $C_9\ge8C$. So $\Sigma\ge\mathcal G(Q)+(1-\frac14-\frac14)C_1\rho_Q^{1-s}x_Q-CA\mathrm{Err}(Q)$, and $\frac12C_1\rho_Q^{1-s}=AC_9\kappa_Q\ge\frac12AC_9\kappa_Q$.
*NEAR.* $-A|D_Q||Q|+A\sum|D_{Q'}||Q'|+A\int_S|D|=A\mathfrak B(Q)-2A|D_Q||Q|\ge A\mathfrak B(Q)-2Ar_1x_Q-CA\,\mathrm{Err}(Q)$.
Exits: $C_1(1+\rho_{Q'})^{1-s}X_{Q'}^*\le2C_9A\rho_{Q'}^{-s}|D^\sharp_{Q'}|\le\frac14A|D^\sharp_{Q'}|$, since $r_2^s=8C_9$. Windows that are no exits: $C_9(1+\rho)^{1-s}\le\nu+\frac\rho4$, so $C_1(1+\rho_{Q'})^{1-s}X^*_{Q'}\le A\nu X_{Q'}^*+\frac14A|D_{Q'}^\sharp|$. By (N1) and $K=8C\nu\Lambda_wr_1$, $A\nu\sum_{windows}x_{Q'}\le\frac18A(\mathfrak B(Q)+\mathrm{Err}(Q))$. Together $C_1\sum(1+\rho_{Q'})^{1-s}x_{Q'}\le\frac38A\mathfrak B(Q)+CA\mathrm{Err}(Q)$.
(N2) and $A=8C(K\Lambda_w)^2r_1$: $\mathcal G_f^{good}(Q)\le\frac18A(\mathfrak B(Q)+\mathrm{Err}(Q))$. So $\Sigma\ge\mathcal G_f^{good}(Q)+(C_1-2Ar_1)x_Q-CA\mathrm{Err}(Q)$, and $2r_1\le\frac12C_9$. $\square$

**15.2. (6.a) and the end of the procedure.** All numbers in the tests of generation $n$ are $\mathcal F_n$-measurable. A proper subinterval in the next generation has at most $\frac34$ of the length ($k\ge2$ equal parts, errors $\frac142^{-n}$ against $|P|>2\cdot2^{-n}-c_12^{-n}$). *$Q$ is not a stop of its own period:* in its second generation $X^*$, $D^\sharp$ change by a bounded factor and by $CX^*$. FAR: $\rho>r_1\ge Cr_0$ stays $>r_0$, and the change of $D^\sharp$ is $\le C\mathfrak D/r_1<\frac12\mathfrak D$. NEAR: $\rho\le C(r_1+1)<r_2$, and $|\hat c_Q|\le Cf^*_{Q^\sharp}<Kf^*_{Q^\sharp}$. So (6.a) holds.
*The union $U_k$ of the starts of level $k$ has measure tending to 0.* On $\overline{Q_0}$ $f,g$ are smooth and $\ge c>0$; as $y\to0$, $N(x+iy)\to D(x)$, $f^*(z)\to c_*f(x)$, $g^*(z)\to c_*g(x)$ uniformly. So for starts $Q$ with $|Q|\le\eta_0$ there are neither returns nor jumps nor exits, and $f1_Q$ is nearly a constant on $Q$: windows lie within $Ce^{-cK}|Q|\le\frac14|Q|$ of $\partial Q$. Hence $|U_{k+1}|\le\frac12|U_k|$ for large $k$.

**15.3. (6.b), (6.c).** Add Proposition 9 over all starts of the levels $\le k$. The $V$-terms telescope, the sets $S$ are disjoint, and $\sum\mathrm{Err}(Q)\le2\sum E_Q$ over the starts of the levels $\le k+1$. By Lemma 4 (for $\mathcal T$ = these starts) $\mathbb E\sum E_Q\le C(n_0+1)^3\mathbb E\sum X_Q^*|Q|+C(n_0+1)^22^{-n_0}\mathcal G$. Because of $C_9=8C\{(n_0+1)^3+r_1\}$ and $\kappa_Q\ge1$ the first term is absorbed by $\frac12AC_9\sum\kappa_QX_Q^*|Q|$, except for the level $k+1$, where $\sum X^*_{Q'}|Q'|\le C\|f\|_\infty\|g\|_\infty|U_{k+1}|\to0$. Also $-V(Q')|Q'|\le A|D_{Q'}||Q'|\le A\int_{Q'}|D|+CA\|f\|_\infty\|g\|_\infty|Q'|$ on the level $k+1$ (from $\|D[f1_{Q'},g1_{Q'}]\|_1\le C\|f1_{Q'}\|_2\|g1_{Q'}\|_2$), which tends to 0. This gives (6.b).
(6.c): a.e. point of $T_{Q_0}$ is in $R_Q$ for exactly one start $Q$. For FAR starts the part of $\mathcal G_f^{loc}$ over $R_Q$ is $\le C_0\mathcal G(Q)$. So the good points contribute at most $C_0\mathbb E\sum\mathcal G_Q$, the others $C_0(\Lambda^{-1}+c_1)\mathcal G$ by Lemma 8. Let $|Q_0|\to\infty$, $Q_0$ centred near 0: $X_{Q_0}^*|Q_0|\le C\|f\|_1\|g\|_1|Q_0|^{-1}$ and $|D^\sharp_{Q_0}||Q_0|\le C\|f\|_1\|g\|_1|Q_0|^{-1}$, so $V(Q_0)|Q_0|\le C_1(X^*_{Q_0}+|D^\sharp_{Q_0}|)|Q_0|\to0$, and $T_{Q_0}$ exhausts $\mathbb C_+$. $\square$

**15.4. Theorem 1.** Let first $f,g>0$ be smooth, bounded, in $L^1\cap L^2$. By Proposition 3, (6.c) and $\mathcal G\le C_0\mathcal N$ (7.5), with the constants of H7 (lines 3 and 12)
$$\mathcal N\le B_0(1+CA)\|D[f,g]\|_1+\big(C_0^2B_0(\Lambda^{-1}+c_1)+C_0B_0CA(n_0+1)^22^{-n_0}\big)\mathcal N\le B_0(1+CA)\|D[f,g]\|_1+\tfrac12\mathcal N,$$
and $\mathcal N<\infty$. So $\|N_*X\|_1\le C\|D[f,g]\|_1$ with an absolute constant, and $\mathcal M\le CN_*X$.
For $f,g\ge0$ in $L^2$ let $f_j=P_{1/j}*(\min(f,j)1_{(-j,j)})+\frac1{j(1+x^2)}$, $g_j$ likewise. $f_j\to f$, $g_j\to g$ in $L^2$, so $D[f_j,g_j]\to D[f,g]$ in $L^1$, and $\sup_{Q\ni x}\langle f\rangle_Q\langle g\rangle_Q\le\liminf_j\mathcal M_j(x)$. Fatou's lemma. **Theorem 1 is proved (level 2).** By 5.2 and 5.3 the Consequence and Corollary 2 are proved too. $\blacksquare$

**15.5. The order of the constants** is that of H7 and I found no circle: $K$, $A$ grow only like a power of $n_0+1$ ($\nu\le C(C_9)^{1/s}$, because $\sup_\rho[C_9(1+\rho)^{1-s}-\frac\rho4]\le CC_9^{1/s}$), so line 12 can be satisfied; $C$ in H3–H6 depends on $c_1,\Lambda$ but not on $n_0,r_0,r_1,r_2,K,A$: in Sections 9–13 these parameters enter only where they are written out.
