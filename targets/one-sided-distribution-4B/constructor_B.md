Curated by Paata Ivanisvili

# N130: a one-sided uniqueness theorem for decay in distribution without hypotheses on the exceptional sets, II (the loss exp(C(ab)^{1/2}))

Problem: N130 (`problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.tex`). Constructor B, folder `targets/one-sided-distribution-4B/`. Started Tuesday 29 December 2026, 20:27 PT; route fixed 23:55 PT; this text begun Tuesday 29 December 2026, 23:59 PT.

**Status: PROVED (Theorem B, Theorem C, Corollary D), complete proofs in Sections 2-7; not yet audited.** External input: the corona theorem for countably many functions with a power bound (cited).
**Not claimed:** question (a) of the sheet with e^{Cab}; questions (b), (c). Section 9 describes the exact place where the present methods stop.

**Notes of 30 December 2026 (integrator).** The text below is the audited text (md5 60ef992d23763e35dacc0953a558aa27). Only five notes in square brackets, [Note 1] to [Note 5], and this paragraph were added. Since then the text was audited (`audit_hostile_B.md`: VALID) and the claims were proved by a blind reader (`blind_reconstruction_B.md`: PROVED as stated). See `AUDIT.md`.

## 1. Claims

Notation. f^(xi) = int f(x) e^{-2 pi i x xi} dx on L^2(R), R_- = (-infinity,0), R_+ = (0,infinity), |S| = Lebesgue measure, ||.|| = norm of L^2(R), log = natural logarithm. For f in L^2(R) and a, b > 0

  alpha_f(a) = inf{ int_{R_- \ E} |f|^2 dx : E in R_-, |E| <= a },  beta_f(b) = inf{ int_{R_- \ Sigma} |f^|^2 dxi : Sigma in R_-, |Sigma| <= b }.

For S in R let P_{<S} be the orthogonal projection of L^2(R) onto the functions with f^ = 0 a.e. on (S,infinity), and P_{>=S} = 1 - P_{<S}. A decreasing Phi: (0,infinity) -> [0,infinity] majorizes |f| in distribution on R_- if |{x<0: |f(x)|>y}| <= |{t>0: Phi(t)>y}| for all y > 0.

> **Theorem B.** There is an absolute constant C_* such that the following holds. If f in L^2(R) and
>
>   liminf_{a,b -> infinity} exp(exp(C_* (ab)^{1/2})) ( alpha_f(a) + beta_f(b) ) = 0,
>
> then f = 0. More precisely: let A(M) = inf{a > 0 : alpha_f(a) <= e^{-2M}} and B(M) = inf{b > 0 : beta_f(b) <= e^{-2M}}. If f is not 0, then
>
>   liminf_{M -> infinity} (1+A(M))(1+B(M)) / log^2 M >= c_*  with an absolute constant c_* > 0.

[Note 1, 30 December 2026, after the hostile audit (C3). The second form is the stronger one: it implies the first form. The converse does not follow directly, because A(M) may stay bounded, while a tends to infinity in the first form. "More precisely" is right; the word "equivalently", which was used in the announcement of the theorem, is not.]

> **Theorem C (the quantitative form).** There is an absolute constant C_1 >= 1 with the following property. Let f in L^2(R), ||f|| <= 1, let E, Sigma in R_- be measurable, |E| <= a, |Sigma| <= b (a, b > 0), let M >= exp(C_1(1+(ab)^{1/2})), and
>
>   int_{R_- \ E} |f|^2 dx <= e^{-2M},   int_{R_- \ Sigma} |f^|^2 dxi <= e^{-2M}.   (1.1)
>
> Let A_0 >= 2000a and B_0 >= 2000b. Then there are T in [-A_0-200a, -A_0] and S in [-B_0-200b, -B_0] such that, with M' = M exp(-C_1(1+(ab)^{1/2})),
>
>   || P_{<S}( f 1_{(-inf,T)} ) || <= e^{-M'}  and  || 1_{(-inf,T)} P_{<S} f || <= e^{-M'}.   (1.2)
>
> Consequently f = g + h, where g^ = 0 a.e. on (-inf,S), ||g|| <= 2, ||g 1_{(-inf,T)}|| <= 2e^{-M'}, and ||h|| <= ||f 1_{(-inf,T)}|| + ||f^ 1_{(-inf,S)}||.

[Note 2, 30 December 2026. The blind reader proves Theorem C for all A_0, B_0 >= 0, with T in [-A_0-17a, -A_0] and S in [-B_0-17b, -B_0], and with ||g|| <= 1. The sheet and the paper take this form.]

> **Corollary D.** Let Phi, Psi majorize |f| and |f^| in distribution on R_-, let eps > 0, p, q > 0, 1/p + 1/q < 2, and let Phi(t) = O(exp(-exp(eps t^p))), Psi(t) = O(exp(-exp(eps t^q))) as t -> infinity. Then f = 0. (For example p = q > 1.)

Nothing is assumed about E and Sigma except their measures; they may have infinitely many components, accumulate at -infinity and occupy all dyadic scales.

*Relation to `targets/one-sided-distribution-4/constructor_A.md` (Theorem U there).* That theorem has exp(exp(C ab)) in place of exp(exp(C(ab)^{1/2})), and its corollary needs 1/p+1/q < 1. The single steps of the present proof (Propositions 5 and 8) are taken from there, with small changes.
New are the induction over two parameters (Section 6), the transfer lemma (Lemma 6), the chunk step for a part of E *and* a part of Sigma (Proposition 7), and the end of the proof (Section 7).

## 2. Conventions and tools

$C$ denotes absolute constants $\ge1$ that may change from line to line. For $y>0$ let $P_y(t)=\frac y{\pi(y^2+t^2)}$ and $P_yu(x)=\int P_y(x-t)u(t)\,dt$. For $z=x\pm iy$, $y>0$, and measurable $S\subset\mathbb R$ let $\omega_z(S)=P_y\mathbf 1_S(x)$ (harmonic measure in the
half-plane that contains $z$). $P_-$ and $P_+=1-P_-$ are the orthogonal projections of $L^2(\mathbb R)$ onto $\{u:\hat u=0\text{ a.e. on }\mathbb R_+\}=H^2(\mathbb C_-)$ and onto $\{u:\hat u=0\text{ a.e. on }\mathbb R_-\}=H^2(\mathbb C_+)$; so $P_-=P_{<0}$. Functions of $H^2(\mathbb C_\pm)$ are identified with their
analytic extensions, $h(x\pm iy)=P_yh(x)$. If $v\in L^2$ vanishes on $\mathbb R_-$, then $\hat v\in H^2(\mathbb C_-)$. All sets $E,\Sigma$ are Borel sets (change them on null sets). Intervals are open.

*Translations.* If $g(x)=e^{-2\pi iS_0x}f(x+T_0)$, then $|\hat g(\xi)|=|\hat f(\xi+S_0)|$. So we may move a point $T_0$ of the $x$-axis and a point $S_0$ of the $\xi$-axis to $0$; norms, the projections $P_{<S}$ and the sets are moved in the obvious way.

*Symmetry.* Let $f^\sharp=\overline{\hat f}$ (a function of $\xi$). Then $(f^\sharp)^\wedge=\overline f$. So (1.1) for $(f,E,\Sigma,a,b)$ is (1.1) for $(f^\sharp,\Sigma,E,b,a)$, and
$$\|P_{<T}(f^\sharp\mathbf 1_{(-\infty,S)})\|=\|\mathbf 1_{(-\infty,T)}P_{<S}f\|,\qquad\|\mathbf 1_{(-\infty,S)}P_{<T}f^\sharp\|=\|P_{<S}(f\mathbf 1_{(-\infty,T)})\| .\tag{2.1}$$

**(2.2) Duality.** For $u\in L^2$, $\|P_-u\|=\sup|\int_{\mathbb R}u\Psi\,dx|$ over $\Psi\in H^2(\mathbb C_+)$, $\|\Psi\|\le1$, because $\int u\Psi=\langle u,\overline\Psi\rangle$ and $\overline\Psi$ runs through the unit ball of $H^2(\mathbb C_-)$. If $u,\Psi\in H^2(\mathbb C_+)$, then $\int_{\mathbb R}u\Psi\,dx=0$.

**(2.3) Maximal function.** $\mathbf Mu(x)=\sup_{r>0}\frac1{2r}\int_{x-r}^{x+r}|u|$. We have $P_y|u|\le\mathbf Mu$ for all $y>0$, and $\|\mathbf Mu\|\le C\|u\|$.

**(2.4) Jensen's inequality.** *Let $h\in H^2(\mathbb C_+)$ or $h\in H^2(\mathbb C_-)$, let $B\subset\mathbb R$ be measurable, $\lambda\ge0$, $\varphi=|h|\mathbf 1_{\mathbb R\setminus B}+e^{-\lambda}|h|\mathbf 1_B$. Then for $z=x\pm iy$ in this half-plane*
$|h(z)|\le e^{\lambda\omega_z(B)}P_y\varphi(x)\le e^{\lambda\omega_z(B)}\mathbf M\varphi(x)$. Indeed $\log|h(z)|\le P_y(\log|h|)(x)=P_y(\log\varphi)(x)+\lambda\omega_z(B)$, and $\exp P_y(\log\varphi)\le P_y\varphi$ by convexity.

**(2.5) Outer functions.** For measurable $S\subset\mathbb R$ and $m\ge0$ there is an analytic $O$ in $\mathbb C_+$ with $|O(z)|=e^{-m\omega_z(S)}$, for example $O(z)=\exp\bigl(-\frac m{\pi i}\int_S(\frac1{t-z}-\frac t{1+t^2})dt\bigr)$; its boundary values have modulus $e^{-m}$ on $S$ and $1$ on $\mathbb R\setminus S$. For $S=\mathbb R_+$ we take
$$\phi(z)=\exp\Bigl(-m-\frac{im}\pi\operatorname{Log}z\Bigr),\qquad|\phi(z)|=\exp\Bigl(-m+\frac m\pi\arg z\Bigr),\quad0\le\arg z\le\pi ,$$
which is continuous on the closed half-plane without the point $0$.

**(2.6) Corona theorem in $H^2$ for countably many functions.** *Let $\mathcal H=L^2(\Omega,d\nu)$ be separable, $F:\mathbb C_+\to\mathcal H$ analytic, $F(z)=(F_w(z))_{w\in\Omega}$, $\delta^2\le\|F(z)\|^2\le1$ for all $z\in\mathbb C_+$, $0<\delta^2<1/e$. Then for every $\Psi\in H^2(\mathbb C_+)$ there is
$v\in H^2(\mathbb C_+;\mathcal H)$ with $\Psi(z)=\int_\Omega F_w(z)v_w(z)\,d\nu(w)$ and $\|v\|\le K_\delta\|\Psi\|$, $K_\delta\le17\,\delta^{-3}$.* This is quoted: T. T. Trent, J. Funct. Anal. 189 (2002), 267-282, Theorem A with $n=1$ (constant $22\,\delta^{-2}\log\delta^{-2}$), due to
A. Uchiyama (1980), qualitatively to M. Rosenblum (1980) and V. A. Tolokonnikov (1981). The passage from the disc and finitely many functions to the half-plane and to $\mathcal H$ is standard (conformal map; an orthonormal basis of $\mathcal H$; weak limits); it is written out in (1.5) of constructor A's text.
For us any bound of the form $C\delta^{-C}$ would do, with another constant $c_0$ below.

[Note 3, 30 December 2026, after the hostile audit (C1). M. Rosenblum (1980) and V. A. Tolokonnikov (1981) proved the theorem for countably many functions with the bound $C\delta^{-4}$, not only qualitatively; the bound $C\delta^{-2}\log\frac1\delta$ is due to A. Uchiyama (1980, unpublished). See Section 3.5 of R. G. Douglas, S. G. Krantz, E. T. Sawyer, S. Treil and B. D. Wick, "A history of the corona problem", Fields Inst. Commun. 72 (2014), 1-29.]

[Note 4, 30 December 2026, after the hostile audit (C2). A form without a reference to another file: if $\sum F_jg_j=1$ with bounded analytic $g_j$, $\sum|g_j|^2\le K^2$ (corona theorem for sequences, S. Treil and B. D. Wick, arXiv:1208.3410, (1.1)), then $v_j=g_j\Psi$ satisfies $\sum F_jv_j=\Psi$ and $\|v\|\le K\|\Psi\|$. A conformal map carries the statement from the disc to the half-plane.]

**Numbers.** $c_0=2^{-16}$ (so $c_0^{1/2}=\frac1{256}$), $c_d=\frac1{100}$, $c_e=\frac1{10}$, $K_0=20$.

## 3. Four lemmas (after constructor A)

For $E\subset\mathbb R$ with $|E|<\infty$ let $\mathcal U(E)$ be the set of all $x$ that lie in an open interval $I$ with $|E\cap I|>c_d|I|$. Clearly $\mathcal U(E')\subset\mathcal U(E)$ if $E'\subset E$.

**Lemma 1 (sparse points).** *$\mathcal U(E)$ is open. (a) If $J$ is a component of $\mathcal U(E)$, then $J$ is bounded, its end points are not in $\mathcal U(E)$, and $|J|\le\frac2{c_d}|E\cap J|\le200|E|$. (b) If $x_0\notin\mathcal U(E)$, $s>0$ and $\operatorname{Re}z=x_0-s$ or $\operatorname{Re}z=x_0+s$,
$|\operatorname{Im}z|=s$, then $\omega_z(E)\le7c_d=0.07$.*

*Proof.* Every interval $I$ of the definition is contained in $\mathcal U(E)$; so $\mathcal U(E)$ is open. (a) Let $Q\subset J$ be compact. Finitely many intervals $I_1,\dots,I_n$ with $|E\cap I_i|>c_d|I_i|$ cover $Q$; those that meet $J$ are contained in $J$, and after omitting superfluous ones every point lies in at most two of them. So
$c_d|Q|\le\sum c_d|I_i|\le\sum|E\cap I_i|\le2|E\cap J|$. Let $Q\uparrow J$. End points of a component of an open set do not belong to the set. (b) Every open interval $I\ni x_0$ has $|E\cap I|\le c_d|I|$. The part of $E$ in $|t-x_0|<2s$ has measure at most $4c_ds$, and $P_s\le\frac1{\pi s}$. For $i\ge1$ the part of $E$ in
$2^is\le|t-x_0|<2^{i+1}s$ has measure at most $2^{i+2}c_ds$, and there $|\operatorname{Re}z-t|\ge(2^i-1)s\ge2^{i-1}s$, so $P_s(\operatorname{Re}z-t)\le\frac4{\pi2^{2i}s}$. Hence $\omega_z(E)\le\frac{4c_d}\pi+\sum_{i\ge1}\frac{16c_d}{\pi2^i}=\frac{20c_d}\pi<7c_d$. ∎

**Lemma 2 (contours).** *Let $h_1,h_2\in H^2(\mathbb C_+)$, and let $w$ be analytic in $\mathbb C_+$. Let $\Gamma=\{-s+is:s>0\}$, and for an interval $J=(\alpha,\beta)$ let $\Gamma_J=\{\alpha+s+is:0<s\le\frac{|J|}2\}\cup\{\beta-s+is:0<s\le\frac{|J|}2\}$.*
(a) *Let $\Gamma'\in\{\Gamma,\Gamma_J\}$, $B\subset\mathbb R$ measurable, $\lambda\ge0$, $\omega_z(B)\le\omega$ for all $z\in\Gamma'$, $\varphi=|h_1|\mathbf 1_{\mathbb R\setminus B}+e^{-\lambda}|h_1|\mathbf 1_B$. Then $\int_{\Gamma'}|h_1h_2|\,|dz|\le Ce^{\lambda\omega}\|\varphi\|\,\|h_2\|$.*
(b) *If $w$ is continuous on the closed half-plane without $0$ and bounded on the sector $\frac{3\pi}4\le\arg z\le\pi$, then $|\int_{-\infty}^0h_1h_2w\,dx|\le\int_\Gamma|h_1h_2w|\,|dz|$.*
(c) *If $w$ is continuous on the closed triangle bounded by $J$ and $\Gamma_J$, then $|\int_Jh_1h_2w\,dx|\le\int_{\Gamma_J}|h_1h_2w|\,|dz|$.*
*The same holds in $\mathbb C_-$ for $\overline\Gamma$, $\overline{\Gamma_J}$.*

*Proof.* (a) For each $x$ there is at most one point $x+iy$ on $\Gamma'$ (two at the vertex), and $|dz|=\sqrt2\,dx$. By (2.3), (2.4), $|h_2(z)|\le\mathbf Mh_2(x)$ and $|h_1(z)|\le e^{\lambda\omega}\mathbf M\varphi(x)$. Use the Cauchy-Schwarz inequality and (2.3).
(b) Let $u=h_1h_2$. As in (a), with $B=\emptyset$, $\int_0^\infty|u(re^{i\theta})|dr\le C\|h_1\|\|h_2\|$ for every $\theta\in[\frac{3\pi}4,\pi)$, because $dr\le\sqrt2|dx|$ on this ray. So $A(r)=\int_{3\pi/4}^\pi|u(re^{i\theta})|\,r\,d\theta$ satisfies $\int_0^\infty A(r)\frac{dr}r<\infty$, and there are $r_n\to0$, $R_n\to\infty$ with
$A(r_n)+A(R_n)\to0$. Apply Cauchy's theorem to $uw$ in $\{r_n<|z|<R_n,\ \frac{3\pi}4<\arg z,\ \operatorname{Im}z>\tau\}$ and let $\tau\to0$: $u(\cdot+i\tau)\to u$ in $L^1(\mathbb R)$, and $w$ is uniformly continuous on the closed set $\{r_n\le|z|\le R_n,\frac{3\pi}4\le\arg z\le\pi\}$. The two arcs contribute at most $\sup|w|(A(r_n)+A(R_n))\to0$. So
$\int_{-\infty}^0uw\,dx=\int_\Gamma uw\,dz$ with the right orientation. (c) In the same way; small arcs around the two end points of $J$ are cut off. For $\mathbb C_-$ use $h\mapsto\overline{h(\bar z)}$. ∎

**Lemma 3 (one-sided periodic multiplier; Nazarov's device).** *Let $m,L>0$, $\Sigma'\subset\mathbb R$ Borel, $\sigma:=L|\Sigma'|\le\frac12$. There is a bounded analytic function $Q(w)=\sum_{k\ge0}q_kw^k$ in the unit disc, $q_0=1$, such that the operator $U$ with $\widehat{Uu}(\xi)=Q(e^{-2\pi iL\xi})\hat u(\xi)$ has the properties:*
(a) *$|\widehat{Uu}|\le e^{-m}|\hat u|$ a.e. on $\Sigma'$, and $|\widehat{Uu}|\le e^{2\sigma m}|\hat u|$ a.e. on $\mathbb R$;* (b) *if $u\in L^2$ vanishes outside of $B$, then $Uu-u$ vanishes a.e. outside of $\bigcup_{k\ge1}(B+kL)$.*

*Proof.* Let $S=\{e^{-2\pi iL\xi}:\xi\in\Sigma'\}$; its normalized measure $\sigma'$ on the unit circle is at most $\sigma$. If $\sigma'=0$, let $Q=1$. Otherwise let $Q$ be the outer function with $|Q|=e^{-m}$ on $S$, $|Q|=e^{m\sigma'/(1-\sigma')}$ on the rest of the circle and $Q(0)>0$. Then
$\log Q(0)=-m\sigma'+(1-\sigma')\frac{m\sigma'}{1-\sigma'}=0$, so $q_0=1$; and $\frac{\sigma'}{1-\sigma'}\le2\sigma$. This is (a). The function with the transform $e^{-2\pi ikL\xi}\hat u(\xi)$ is $u(\cdot-kL)$. The Fejér means $Q_n$ of $Q$ are bounded by $\sup|Q|$ and converge to $Q$ a.e. on the circle. So $Uu$ is the
$L^2$-limit of $u+\sum_{1\le k\le n}(1-\frac k{n+1})q_ku(\cdot-kL)$, and each of these functions minus $u$ vanishes outside of $\bigcup_{k\ge1}(B+kL)$. ∎

**Lemma 4 (translates of a small set).** *Let $E'\subset\mathbb R$ be Borel, $|E'|<\infty$, $L_0>0$, $e_L=\bigcup_{k\ge1}(E'+kL)$. For every $z\in\mathbb C_+$: $\frac1{L_0}\int_{L_0}^{2L_0}\omega_z(e_L)\,dL\le\frac{2|E'|}{L_0}$.*

*Proof.* Let $z=x+iy$. As $\omega_z(e_L)\le\sum_{k\ge1}\int_{E'}P_y(x-t-kL)dt$, it is enough that $\sum_{k\ge1}\int_{L_0}^{2L_0}P_y(x-t-kL)dL\le2$ for every $t$. With $s=kL$ this is $\int_0^\infty P_y(x-t-s)W(s)ds$, where $W(s)$ is the sum of $\frac1k$ over the integers $k\ge1$ with $\frac r2\le k\le r$, $r=\frac s{L_0}$. For $r<2$ only $k=1$
is possible, so $W\le1$. For $r\ge2$ let $k_0$ be the smallest of these $k$; then $W\le\frac1{k_0}+\int_{k_0}^r\frac{dk}k\le\frac2r+\log2\le2$. ∎

## 4. The one-shot proposition

**Proposition 5.** *There is an absolute constant $C$ such that the following holds. Let $m\ge10$, let $E',\Sigma'\subset\mathbb R_-$ be Borel sets of finite measure with $|E'||\Sigma'|\le c_0$, and let $g\in L^2(\mathbb R)$ satisfy*
$$\|g\|\le2,\qquad\|g\mathbf 1_{\mathbb R_-\setminus E'}\|\le e^{-m},\qquad\|\hat g\mathbf 1_{\mathbb R_-\setminus\Sigma'}\|\le e^{-m},\qquad0\notin\mathcal U(E').$$
*Then $\|P_-(g\mathbf 1_{\mathbb R_-})\|\le C\,e^{-0.6m}$.*

*Proof* (that of Proposition 5 of constructor A, where $\Sigma'$ is all of $\Sigma$). We may assume $|\Sigma'|>0$ (otherwise add to $\Sigma'$ a small interval). Let $L_0=c_0^{1/2}/|\Sigma'|$, $L_0<L<2L_0$, $e_L=\bigcup_{k\ge1}(E'+kL)$, $g_s=g\mathbf 1_{\mathbb R_-\setminus E'}$ and $g_b=g-g_s$, which vanishes outside of $E'\cup\mathbb R_+$.

*Step 1.* We have $L|\Sigma'|\le2c_0^{1/2}=\frac1{128}$. Let $U_L$ be the operator of Lemma 3 for $m,L,\Sigma'$, and $G_L=U_Lg$. By Lemma 3(a), $\|P_-G_L\|\le2e^{-m}+e^{m/64}e^{-m}\le3e^{-63m/64}$. By Lemma 3(b), $\rho_L:=U_Lg_b-g_b$ vanishes outside of $e_L\cup\mathbb R_+$, because $\mathbb R_++kL\subset\mathbb R_+$; and
$\|\rho_L\|\le4e^{m/64}$. Moreover $\|g_s-U_Lg_s\|\le2e^{-63m/64}$. So
$$g-P_+G_L=-\rho_L+(g_s-U_Lg_s)+P_-G_L .\tag{4.1}$$

*Step 2 (corona theorem).* Let $O_L$ be the outer function (2.5) for $S=e_L$ and $F(z)=(O_L(z))_{L_0<L<2L_0}\in\mathcal H=L^2((L_0,2L_0),\frac{dL}{L_0})$. $\{(L,t):t\in e_L\}$ is a Borel set, so $F$ is well defined; it is analytic, and $\|F(z)\|\le1$. By Lemma 4 the mean value of $\omega_z(e_L)$ over $L$ is at most
$2|E'||\Sigma'|c_0^{-1/2}\le2c_0^{1/2}=\frac1{128}$, for every $z\in\mathbb C_+$. So $\omega_z(e_L)\le\frac1{64}$ for at least half of the $L$, and $\|F(z)\|^2\ge\delta^2:=\frac12e^{-m/32}$, where $\delta^2<\frac1e$ since $m\ge10$. By (2.6) every $\Psi\in H^2(\mathbb C_+)$ with $\|\Psi\|\le1$ is of the form
$$\Psi=\frac1{L_0}\int_{L_0}^{2L_0}O_Lv_L\,dL,\qquad v_L\in H^2(\mathbb C_+)\text{ for a.e. }L,\qquad\Bigl(\frac1{L_0}\int_{L_0}^{2L_0}\|v_L\|^2dL\Bigr)^{1/2}\le17\delta^{-3}\le49\,e^{3m/64} ;$$
the representation holds also a.e. on $\mathbb R$ (Fubini's theorem and dominated convergence as $\operatorname{Im}z\to0$).

*Step 3 ($P_-(g\phi)$ is tiny).* Let $\phi$ be the function in (2.5). For a.e. $L$ the functions $P_+G_L$ and $\phi O_Lv_L$ belong to $H^2(\mathbb C_+)$, so $\int(P_+G_L)\phi O_Lv_L\,dx=0$ by (2.2). Hence, for $\Psi$ as above,
$$\Bigl|\int_{\mathbb R}g\phi\Psi\,dx\Bigr|=\Bigl|\frac1{L_0}\int_{L_0}^{2L_0}\int_{\mathbb R}(g-P_+G_L)\,\phi O_L\,v_L\,dx\,dL\Bigr|\le49\,e^{3m/64}\sup_L\|\phi O_L(g-P_+G_L)\| .$$
On $e_L\cup\mathbb R_+$ we have $|\phi O_L|\le e^{-m}$, and $|\phi O_L|\le1$ everywhere. By (4.1) the supremum is at most $4e^{-63m/64}+2e^{-63m/64}+3e^{-63m/64}=9e^{-63m/64}$. By (2.2), $\|P_-(g\phi)\|\le441\,e^{-15m/16}$.

*Step 4 (sharp cut at $0$).* Let $\lambda=\frac{15}{16}m$, $h=P_+(g\phi)$, $r=P_-(g\phi)$; so $\|r\|\le441e^{-\lambda}$ and $\|h\|\le2$. We have $|g\phi|=|g|$ on $\mathbb R_-$ and $|g\phi|=e^{-m}|g|$ on $\mathbb R_+$. As $h=g\phi-r$, the function $\varphi=|h|\mathbf 1_{\mathbb R\setminus E'}+e^{-\lambda}|h|\mathbf 1_{E'}$ satisfies
$\|\varphi\|\le e^{-m}+2e^{-m}+441e^{-\lambda}+2e^{-\lambda}\le Ce^{-\lambda}$. Since $0\notin\mathcal U(E')$, Lemma 1(b) gives $\omega_z(E')\le0.07$ on $\Gamma$. The function $w=1/\phi$ is analytic in $\mathbb C_+$, continuous on the closed half-plane without $0$, $|w|\le e^{m/4}$ for $\frac{3\pi}4\le\arg z\le\pi$ and $|w|=1$ on $\mathbb R_-$. For
$\Psi\in H^2(\mathbb C_+)$, $\|\Psi\|\le1$, Lemma 2(b), (a) with $h_1=h$, $h_2=\Psi$, $B=E'$ gives
$$\Bigl|\int_{\mathbb R_-}g\Psi\,dx\Bigr|=\Bigl|\int_{\mathbb R_-}(h+r)w\Psi\,dx\Bigr|\le e^{m/4}\int_\Gamma|h\Psi|\,|dz|+\|r\|\le C\,e^{m/4+0.07\lambda-\lambda}+441\,e^{-\lambda}\le C\,e^{-0.6m},$$
since $0.93\cdot\frac{15}{16}-\frac14>0.62$. Now use (2.2). ∎

## 5. Three steps for corners

From now on $f,E,\Sigma,a,b,M$ are as in (1.1), $\|f\|\le1$. For $T,S\in[-\infty,0)$ and $m>0$ we write
$$\mathcal S(T,S;m):\qquad\|P_{<S}(f\mathbf 1_{(-\infty,T)})\|\le e^{-m}\quad\text{and}\quad\|\mathbf 1_{(-\infty,T)}P_{<S}f\|\le e^{-m} .$$
If $T=-\infty$ or $S=-\infty$, both functions are $0$ and $\mathcal S(T,S;m)$ holds for every $m$. By (2.1) the statement $\mathcal S(T,S;m)$ for $f$ is the statement $\mathcal S(S,T;m)$ for $f^\sharp$. The first inequality says that the part of $f$ on the left of $T$ has almost no frequencies below $S$; the second one says that the part of $f$ with
frequencies below $S$ almost does not live on the left of $T$. The two statements are not equivalent in general, but they are at sparse points:

**Lemma 6 (transfer).** *Let $-\infty<T,S<0$, $0<m\le M$.* (a) *If $S\notin\mathcal U(\Sigma)$ and $\|P_{<S}(f\mathbf 1_{(-\infty,T)})\|\le e^{-m}$, then $\|\mathbf 1_{(-\infty,T)}P_{<S}f\|\le Ce^{-0.68m}$.*
(b) *If $T\notin\mathcal U(E)$ and $\|\mathbf 1_{(-\infty,T)}P_{<S}f\|\le e^{-m}$, then $\|P_{<S}(f\mathbf 1_{(-\infty,T)})\|\le Ce^{-0.68m}$.*

*Proof.* (b) is (a) for $f^\sharp$, by (2.1). (a) After a translation in $x$ and in $\xi$ we have $T=S=0$; then $\|f\mathbf 1_{\mathbb R_-\setminus E}\|\le e^{-M}$ and $\|\hat f\mathbf 1_{\mathbb R_-\setminus\Sigma}\|\le e^{-M}$ remain true for the translated sets (which now may contain positive numbers), and $0\notin\mathcal U(\Sigma)$.
Let $u=f\mathbf 1_{\mathbb R_-}$ and $v=f\mathbf 1_{\mathbb R_+}$. Since $P_-f=P_-u+P_-v$ and $\|P_-u\|\le e^{-m}$, it is enough to estimate $\|\mathbf 1_{\mathbb R_-}P_-v\|$. We have $\hat v\in H^2(\mathbb C_-)$, and $\hat v=\hat f-\hat u$; so $\|\hat v\mathbf 1_{\mathbb R_-\setminus\Sigma}\|\le e^{-M}+e^{-m}\le2e^{-m}$.
Let $\psi\in L^2(\mathbb R)$ vanish on $\mathbb R_+$, $\|\psi\|\le1$, and $\check\psi(\xi)=\int\psi(x)e^{2\pi ix\xi}dx$. As $\psi$ lives on $\mathbb R_-$, $\check\psi\in H^2(\mathbb C_-)$ and $\|\check\psi\|\le1$. So
$$\int_{\mathbb R_-}(P_-v)\,\psi\,dx=\int_{\mathbb R_-}\hat v\,\check\psi\,d\xi,\qquad\Bigl|\int_{\mathbb R_-}\hat v\,\check\psi\,d\xi\Bigr|\le\int_{\overline\Gamma}|\hat v\,\check\psi|\,|d\zeta|$$
by Lemma 2(b) in $\mathbb C_-$ with $w=1$. Let $B=\Sigma\cup\mathbb R_+$. For $\zeta=-s-is\in\overline\Gamma$ we have $\omega_\zeta(\mathbb R_+)=\frac14$, and $\omega_\zeta(\Sigma)\le0.07$ by Lemma 1(b). The function $\varphi=|\hat v|\mathbf 1_{\mathbb R\setminus B}+e^{-m}|\hat v|\mathbf 1_B$ has the norm at most
$3e^{-m}$. So Lemma 2(a) bounds the last integral by $Ce^{0.32m}e^{-m}$. Take the supremum over $\psi$. ∎

**Proposition 7 (chunk step).** *There is an absolute constant $m_0$ such that the following holds. Let $-\infty\le T'<T<0$, $-\infty\le S'<S<0$, $T\notin\mathcal U(E)$, $S\notin\mathcal U(\Sigma)$, $m_0\le m\le M$ and*
$$|E\cap(T',T)|\;|\Sigma\cap(S',S)|\le c_0 .$$
*If $\mathcal S(T',S;m)$ and $\mathcal S(T,S';m)$ hold, then $\mathcal S(T,S;\frac m3)$ holds.*

*Proof.* *Step 1 (removal of $x<T'$).* Let $u'=f\mathbf 1_{(-\infty,T')}$, $h=P_{\ge S}u'$ and $f_1=f-h$. By $\mathcal S(T',S;m)$, $\|P_{<S}u'\|\le e^{-m}$, and
$$f_1=f\mathbf 1_{(T',\infty)}+P_{<S}u',\qquad\hat f_1=\hat f\ \text{ a.e. on }(-\infty,S).$$
*Step 2 (removal of $\xi<S'$).* Let $f_2=P_{\ge S'}f_1=f_1-P_{<S'}f_1$. Since $S'<S$, $P_{<S'}f_1=P_{<S'}f$, and by $\mathcal S(T,S';m)$ this function has the norm at most $e^{-m}$ on $(-\infty,T)$. Let $E'=E\cap(T',T)$ and $\Sigma'=\Sigma\cap(S',S)$. Then

* $\|f_2\|\le\|f_1\|\le1+e^{-m}\le2$;
* $\hat f_2=\hat f\,\mathbf 1_{(S',S)}$ a.e. on $(-\infty,S)$, so $\|\hat f_2\mathbf 1_{(-\infty,S)\setminus\Sigma'}\|\le e^{-M}$;
* $\|f_2\mathbf 1_{(-\infty,T)\setminus E'}\|\le\|f\mathbf 1_{(T',T)\setminus E}\|+\|P_{<S}u'\|+\|\mathbf 1_{(-\infty,T)}P_{<S'}f\|\le3e^{-m}$.

*Step 3.* We have $T\notin\mathcal U(E')$. After moving $(T,S)$ to $(0,0)$ we can apply Proposition 5 to $f_2$, with $m-\log3$ in place of $m$: $\|P_{<S}(f_2\mathbf 1_{(-\infty,T)})\|\le Ce^{-0.6m}$.

*Step 4 (back to $f$).* $f\mathbf 1_{(-\infty,T)}=f_2\mathbf 1_{(-\infty,T)}+\mathbf 1_{(-\infty,T)}P_{<S'}f+h\mathbf 1_{(-\infty,T)}$. The second term has the norm at most $e^{-m}$. For the third one, $P_{<S}h=0$, so $P_{<S}(h\mathbf 1_{(-\infty,T)})=-P_{<S}(h\mathbf 1_{(T,\infty)})$; and on $(T,\infty)$ we have $u'=0$ and
$h=-P_{<S}u'$. So $\|P_{<S}(h\mathbf 1_{(-\infty,T)})\|\le e^{-m}$. Altogether $\|P_{<S}(f\mathbf 1_{(-\infty,T)})\|\le Ce^{-0.6m}+2e^{-m}\le C e^{-0.6m}$.

*Step 5.* As $S\notin\mathcal U(\Sigma)$, Lemma 6(a) gives $\|\mathbf 1_{(-\infty,T)}P_{<S}f\|\le C(Ce^{-0.6m})^{0.68}\le Ce^{-0.4m}$. If $m\ge m_0$, both numbers are at most $e^{-m/3}$. ∎

**Proposition 8 (dense step).** *Let $m_0$ be large enough, $m_0\le m\le M$.*
(a) *Let $J=(\alpha,\beta)$ be a component of $\mathcal U(E)$ with $\beta<0$, $|J|\le c_e|\beta|$; let $-\infty<S<0$, $S\notin\mathcal U(\Sigma)$ and $m\ge3\cdot10^4\,b|J|$. If $\mathcal S(\alpha,S;m)$ holds, then $\mathcal S(\beta,S;\frac m3)$ holds.*
(b) *Let $J=(\alpha,\beta)$ be a component of $\mathcal U(\Sigma)$ with $\beta<0$, $|J|\le c_e|\beta|$; let $-\infty<T<0$, $T\notin\mathcal U(E)$ and $m\ge3\cdot10^4\,a|J|$. If $\mathcal S(T,\alpha;m)$ holds, then $\mathcal S(T,\beta;\frac m3)$ holds.*

*Proof.* (b) is (a) for $f^\sharp$. (a) (After Proposition 6 of constructor A.) We move $\alpha$ and $S$ to $0$. Then $J=(0,l)$, $l=|J|$; the old origin of the $x$-axis is now $d=|\alpha|=l+|\beta|$; $f$ has the norm at most $e^{-M}$ on $(-\infty,d)\setminus E$, $\hat f$ has the norm at most $e^{-M}$ on $\mathbb R_-\setminus\Sigma$, and
$\|P_-(f\mathbf 1_{\mathbb R_-})\|\le e^{-m}$. We show that $\|P_-(f\mathbf 1_J)\|\le Ce^{-0.76m}$.

*Step 1 (smoothing of $\Sigma$).* Let $g=f\mathbf 1_{\mathbb R_+}$ and $N=\hat g\in H^2(\mathbb C_-)$, $\|N\|\le1$. On $\mathbb R_-$ we have $N=\hat f-(f\mathbf 1_{\mathbb R_-})^\wedge$, so $\|N\mathbf 1_{\mathbb R_-\setminus\Sigma}\|\le e^{-M}+e^{-m}\le2e^{-m}$. Let $\eta=K_0b$ and $B_1=\Sigma\cup\mathbb R_+$. For $\xi<-K_0\eta$ the harmonic measure of $B_1$ at
$\xi-i\eta$ is at most $\frac b{\pi\eta}+\frac1\pi\arctan\frac1{K_0}\le\frac2{\pi K_0}<\frac1{20}$. By (2.4) with $\lambda=m$, $|N(\xi-i\eta)|\le e^{m/20}P_\eta\varphi_1(\xi)$, $\|\varphi_1\|\le2e^{-m}+e^{-m}$. Hence
$$\|N(\cdot-i\eta)\mathbf 1_{(-\infty,-K_0\eta)}\|\le3e^{-0.95m}.\tag{5.1}$$
$N(\cdot-i\eta)$ is the Fourier transform of $g_\eta(x)=e^{-2\pi\eta x}g(x)$. So $g_\eta=g^++g^-$, where $g^-$ has its spectrum in $(-\infty,-K_0\eta)$, $\|g^-\|\le3e^{-0.95m}$, and $H(z):=e^{2\pi iK_0\eta z}g^+(z)$ belongs to $H^2(\mathbb C_+)$, $\|H\|\le1$.

*Step 2 (on $J$ the function $f$ is the boundary value of a small analytic function).* On $J$ we have $f=g=e^{2\pi\eta x}(g^++g^-)=wH+e^{2\pi\eta x}g^-$ with the entire function $w(z)=e^{2\pi\eta(1-iK_0)z}$, $|w(x+iy)|=e^{2\pi\eta(x+K_0y)}$. On the closed triangle over $J$ we have $x+K_0y\le(1+\frac{K_0}2)l\le K_0l$, and
$2\pi\eta K_0l=800\pi bl\le\frac m{10}$; so $|w|\le e^{m/10}$ there, and $e^{2\pi\eta x}\le e^{m/10}$ on $J$.

$H$ is small: on $\mathbb R$ we have $|H|=|g^+|\le|g_\eta|+|g^-|$, where $g_\eta=0$ on $\mathbb R_-$ and $|g_\eta|\le|f|$ on $\mathbb R_+$. Let $B_2=(E\cap(0,d))\cup(d,\infty)$ and $\lambda=0.95m$. Then $\varphi_2=|H|\mathbf 1_{\mathbb R\setminus B_2}+e^{-\lambda}|H|\mathbf 1_{B_2}$ satisfies $\|\varphi_2\|\le e^{-M}+3e^{-\lambda}+e^{-\lambda}\le5e^{-\lambda}$.
The end points of $J$ are not in $\mathcal U(E)$; so $\omega_z(E)\le0.07$ for $z\in\Gamma_J$ by Lemma 1(b). For $z=x+iy\in\Gamma_J$ we have $y\le\frac l2$ and $d-x\ge|\beta|$, so $\omega_z((d,\infty))\le\frac y{\pi(d-x)}\le\frac{c_e}{2\pi}<0.02$. By Lemma 2(c), (a), for $\Psi\in H^2(\mathbb C_+)$, $\|\Psi\|\le1$,
$$\Bigl|\int_Jf\Psi\,dx\Bigr|\le e^{m/10}\int_{\Gamma_J}|H\Psi|\,|dz|+e^{m/10}\|g^-\|\le Ce^{m/10}\bigl(e^{0.09\lambda-\lambda}+e^{-\lambda}\bigr)\le Ce^{-0.76m},$$
because $0.91\cdot0.95-0.1>0.76$. By (2.2), $\|P_-(f\mathbf 1_J)\|\le Ce^{-0.76m}$.

*Step 3.* In the old coordinates $\|P_{<S}(f\mathbf 1_{(-\infty,\beta)})\|\le e^{-m}+Ce^{-0.76m}$. By Lemma 6(a), $\|\mathbf 1_{(-\infty,\beta)}P_{<S}f\|\le Ce^{-0.5m}$. If $m_0$ is large, both are at most $e^{-m/3}$. ∎

## 6. Induction over corners: proof of Theorem C

**Lemma 9 (cut points).** *Let $E\subset\mathbb R_-$, $|E|\le a$, $\alpha_0>0$, $A_0\ge2000a$. There are $N\le\frac{2a}{\alpha_0}+1$ and points $T_0>T_1>\dots>T_{N-1}>T_N=-\infty$ with $T_0\in[-A_0-200a,-A_0]$, $T_i\notin\mathcal U(E)$ for $i<N$, such that for every $i<N$ one of the following holds:*
(A) *$|E\cap(T_{i+1},T_i)|\le\alpha_0$;* (B) *$i+1<N$, $(T_{i+1},T_i)$ is a component of $\mathcal U(E)$, and $|T_{i+1}-T_i|\le\min(200a,c_e|T_i|)$.*

*Proof.* By Lemma 1(a) every component of $\mathcal U(E)$ has length at most $200a$. If $-A_0\notin\mathcal U(E)$, let $T_0=-A_0$; otherwise let $T_0$ be the left end point of the component that contains $-A_0$. Let $T_i>-\infty$ be constructed, and let $\tau=\inf\{s<T_i:|E\cap(s,T_i)|\le\alpha_0\}$.
If $\tau=-\infty$, put $T_{i+1}=-\infty$ and stop. Otherwise $|E\cap(\tau,T_i)|=\alpha_0$ by continuity. If $\tau\notin\mathcal U(E)$, let $T_{i+1}=\tau$. If $\tau$ lies in a component $J=(\alpha,\beta)$ of $\mathcal U(E)$, then $\beta\le T_i$, because $T_i\notin\mathcal U(E)$. If $\beta<T_i$, let $T_{i+1}=\beta$ (type (A)) and $T_{i+2}=\alpha$
(type (B)); if $\beta=T_i$, let $T_{i+1}=\alpha$ (type (B)). In all these cases the last new point is at most $\tau$; so a part of $E$ of measure at least $\alpha_0$ has been passed, with at most two new points. This can happen at most $\frac a{\alpha_0}$ times. In (B), $|J|\le200a\le c_e\cdot2000a\le c_e|T_i|$. ∎

*Proof of Theorem C.* Let $\alpha_0=(c_0a/b)^{1/2}$ and $\beta_0=(c_0b/a)^{1/2}$; so $\alpha_0\beta_0=c_0$ and $\frac a{\alpha_0}=\frac b{\beta_0}=256(ab)^{1/2}$. Let $T_0,\dots,T_N$ be the points of Lemma 9 for $(E,a,\alpha_0,A_0)$, and $S_0,\dots,S_{N'}$ those for $(\Sigma,b,\beta_0,B_0)$. Then $N,N'\le512(ab)^{1/2}+1$.
Let $M_*=3^{-N-N'}M$. If $C_1$ is large, then $M\ge\exp(C_1(1+(ab)^{1/2}))$ implies
$$M_*\ge M\exp(-C_1(1+(ab)^{1/2}))\qquad\text{and}\qquad M_*\ge m_0+6\cdot10^6\,ab .$$

**Claim.** $\mathcal S(T_i,S_j;\,3^{-(N-i)-(N'-j)}M)$ *holds for all $0\le i\le N$, $0\le j\le N'$.*

Induction on $n=(N-i)+(N'-j)$. If $i=N$ or $j=N'$, there is nothing to prove. Let $i<N$, $j<N'$, and $m=3^{1-n}M$; so $m_0+6\cdot10^6ab\le M_*\le m\le M$. By the induction hypothesis $\mathcal S(T_{i+1},S_j;m)$ and $\mathcal S(T_i,S_{j+1};m)$ hold. Moreover $T_i\notin\mathcal U(E)$ and $S_j\notin\mathcal U(\Sigma)$.
If $(T_{i+1},T_i)$ is of type (B), Proposition 8(a) applies with $J=(T_{i+1},T_i)$, since $3\cdot10^4b|J|\le6\cdot10^6ab\le m$. If $(S_{j+1},S_j)$ is of type (B), Proposition 8(b) applies in the same way. If both are of type (A), then $|E\cap(T_{i+1},T_i)||\Sigma\cap(S_{j+1},S_j)|\le\alpha_0\beta_0=c_0$, and Proposition 7 applies with
$T'=T_{i+1}$, $S'=S_{j+1}$. In each case we obtain $\mathcal S(T_i,S_j;\frac m3)$, which is the claim for $(i,j)$.

For $i=j=0$ the claim is $\mathcal S(T_0,S_0;M_*)$, and $M_*\ge M'$. This is (1.2) with $T=T_0$, $S=S_0$.

*The decomposition.* Let $u=f\mathbf 1_{(-\infty,T)}$, $f_1=f-P_{\ge S}u=f\mathbf 1_{(T,\infty)}+P_{<S}u$ and $g=P_{\ge S}f_1$. As $\hat f_1=\hat f$ on $(-\infty,S)$, $g=f_1-P_{<S}f$. So $\hat g=0$ on $(-\infty,S)$, $\|g\|\le\|f_1\|\le1+e^{-M'}\le2$, and on $(-\infty,T)$ we have $g=P_{<S}u-P_{<S}f$, whence $\|g\mathbf 1_{(-\infty,T)}\|\le2e^{-M'}$ by (1.2).
Finally $h=f-g=P_{\ge S}u+P_{<S}f$, so $\|h\|\le\|f\mathbf 1_{(-\infty,T)}\|+\|\hat f\mathbf 1_{(-\infty,S)}\|$. ∎

## 7. Proof of Theorem B and of Corollary D

*Two remarks on $\alpha_f$.* Let $f^*$ be the decreasing rearrangement of $|f|$ restricted to $\mathbb R_-$. For every $a>0$ there is $E\subset\mathbb R_-$ with $|E|\le a$ and $\int_{\mathbb R_-\setminus E}|f|^2=\int_a^\infty(f^*)^2=\alpha_f(a)$: take for $E$ a set of measure $a$ between $\{|f|>f^*(a)\}$ and
$\{|f|\ge f^*(a)\}$, or $E=\{f\ne0\}$ if $f^*(a)=0$. So the infimum is attained, and $\alpha_f$ is nonincreasing. The same holds for $\beta_f$.

*Proof of Theorem B.* We prove the second statement with $c_*=(4C_1)^{-2}$; at the end we deduce the first one. Suppose that $f\ne0$ and that $(1+A(M_k))(1+B(M_k))\le c_*\log^2M_k$ for a sequence $M_k\to\infty$. If we multiply $f$ by a number in $(0,1)$, then $A$ and $B$ do not increase; so we may assume $\|f\|\le1$. Let $a_k=1+A(M_k)$,
$b_k=1+B(M_k)$ and $s_k=(a_kb_k)^{1/2}$. By the remarks there are $E_k,\Sigma_k\subset\mathbb R_-$ with $|E_k|\le a_k$, $|\Sigma_k|\le b_k$ and (1.1) for $M=M_k$. Since $C_1s_k\le C_1c_*^{1/2}\log M_k=\frac14\log M_k$, for large $k$ we have $C_1(1+s_k)\le\frac12\log M_k$, so
$$M_k\ge\exp(C_1(1+s_k))\qquad\text{and}\qquad M_k'=M_k\exp(-C_1(1+s_k))\ge M_k^{1/2}.$$
We apply Theorem C with $A_0=2000a_k+\log M_k$ and $B_0=2000b_k+\log M_k$. It gives $T_k,S_k$ and $f=g_k+h_k$. As $1\le a_k,b_k\le s_k^2\le\log^2M_k$, we have $\log M_k\le|T_k|,|S_k|\le3000\log^2M_k$ for large $k$. In particular $T_k,S_k\to-\infty$, and
$$\|f-g_k\|=\|h_k\|\le\|f\mathbf 1_{(-\infty,T_k)}\|+\|\hat f\mathbf 1_{(-\infty,S_k)}\|\longrightarrow0 .\tag{7.1}$$

*$g_k$ is small slightly above the real axis.* The function $G_k(z)=e^{-2\pi iS_kz}g_k(z)$ belongs to $H^2(\mathbb C_+)$, because $\hat g_k=0$ on $(-\infty,S_k)$; and $|G_k|=|g_k|$ on $\mathbb R$. Let $y_k=\frac1{|S_k|}$ and $X_k=(M_k')^{1/2}$; for large $k$, $X_k\ge|T_k|$ and $X_k\ge y_k$. For $|x|\le X_k$ the harmonic measure of $(-\infty,T_k)$ at $x+iy_k$ is
at least $\frac1\pi\arctan\frac{y_k}{2X_k}\ge\frac{y_k}{8X_k}$. By (2.4) with $B=(T_k,\infty)$, $\lambda=M_k'$, and since $P_y\varphi\le\|P_y\|\,\|\varphi\|\le y^{-1/2}\|\varphi\|$,
$$|g_k(x+iy_k)|=e^{2\pi|S_k|y_k}|G_k(x+iy_k)|\le e^{2\pi}\cdot4e^{-M_k'}\,y_k^{-1/2}\exp\Bigl(M_k'\Bigl(1-\frac{y_k}{8X_k}\Bigr)\Bigr)=4e^{2\pi}|S_k|^{1/2}\exp\Bigl(-\frac{(M_k')^{1/2}}{8|S_k|}\Bigr)=:\epsilon_k ,$$
and $\epsilon_k\to0$, because $(M_k')^{1/2}\ge M_k^{1/4}$ and $|S_k|\le3000\log^2M_k$. Moreover $\|g_k(\cdot+iy_k)\|\le e^{2\pi|S_k|y_k}\|g_k\|\le2e^{2\pi}$.

*Conclusion.* Let $\kappa\in L^2(\mathbb R)$ with $\hat\kappa\in C_c^\infty(\mathbb R)$. Then $\kappa$ is an entire function, and $|\kappa(x+iy)|\le C_\kappa(1+x^2)^{-1}$ for $0\le y\le1$. The Fourier transforms of $g_k(\cdot+iy)$ and $\kappa(\cdot+iy)$ are $e^{-2\pi y\xi}\hat g_k(\xi)$ and $e^{-2\pi y\xi}\hat\kappa(\xi)$. So by Parseval's formula $\int uv=\int\hat u(\xi)\hat v(-\xi)d\xi$
$$\int_{\mathbb R}g_k(x)\kappa(x)\,dx=\int_{\mathbb R}\hat g_k(\xi)\hat\kappa(-\xi)\,d\xi=\int_{\mathbb R}g_k(x+iy_k)\kappa(x+iy_k)\,dx ,$$
and the modulus of the last integral is at most $\pi C_\kappa\epsilon_k+2e^{2\pi}C_\kappa\bigl(\int_{|x|>X_k}(1+x^2)^{-2}dx\bigr)^{1/2}\to0$. With (7.1), $\int f\kappa=0$. These $\kappa$ are dense in $L^2(\mathbb R)$; so $f=0$, a contradiction. This proves the second statement.

*The first statement.* Let $C_*=3c_*^{-1/2}$, and suppose that $f\ne0$ and that the lower limit in the first statement is $0$. Then there are $a_k,b_k\to\infty$ with $\alpha_f(a_k)+\beta_f(b_k)\le\exp(-\exp(C_*(a_kb_k)^{1/2}))=e^{-2M_k}$, $M_k:=\frac12\exp(C_*(a_kb_k)^{1/2})$. So $A(M_k)\le a_k$, $B(M_k)\le b_k$ and, for
large $k$, $(1+A(M_k))(1+B(M_k))\le2a_kb_k=2C_*^{-2}\log^2(2M_k)<\frac12c_*\log^2M_k$. This contradicts the second statement. ∎

*Proof of Corollary D.* We have $f^*\le\Phi$ a.e. on $(0,\infty)$. So $\alpha_f(a)=\int_a^\infty(f^*)^2\le\int_a^\infty\Phi^2$, and for large $a$
$$\alpha_f(a)\le C\int_a^\infty e^{-2\exp(\varepsilon t^p)}dt\le e^{-\exp(\varepsilon a^p)}\,C\int_a^\infty e^{-\exp(\varepsilon t^p)}dt\le e^{-\exp(\varepsilon a^p)},$$
and $\beta_f(b)\le e^{-\exp(\varepsilon b^q)}$ for large $b$. Let $a_k=k^{1/p}$, $b_k=k^{1/q}$, $\theta=\frac12(\frac1p+\frac1q)<1$. Then $(a_kb_k)^{1/2}=k^\theta$ and
$\exp(\exp(C_*k^\theta))(\alpha_f(a_k)+\beta_f(b_k))\le2\exp(\exp(C_*k^\theta)-\exp(\varepsilon k))\to0$. Theorem B gives $f=0$. ∎

*Remark (what is really counted).* The proof gives $M'=3^{-N-N'}M$ for any two finite chains of cut points $T_i\notin\mathcal U(E)$, $S_j\notin\mathcal U(\Sigma)$ such that each gap is a component of $\mathcal U(E)$ (resp. $\mathcal U(\Sigma)$) or contains at most $\alpha_0$ (resp. $\beta_0$) of $E$ (resp. $\Sigma$), $\alpha_0\beta_0\le c_0$,
provided that $M'\ge C(1+ab)$. For example, if $E$ is the union of $K$ components of $\mathcal U(E)$ and of a set of measure $\le c_0/b$, one can take $\beta_0=b$, $N'=1$, $N\le2K+3$; then the loss is $C^K$, whatever $\Sigma$ is.

## 8. Claim ledger

| claim | tag |
|---|---|
| Theorem C | [proved], Sections 3-6 |
| Theorem B | [proved], Section 7 |
| Corollary D | [proved], Section 7 |
| corona theorem in H^2 for countably many functions, (2.6) | cited (Trent 2002, Uchiyama 1980; Rosenblum 1980, Tolokonnikov 1981); any bound C delta^{-C} is enough |
| maximal theorem, Jensen's inequality in H^2, outer functions | standard |
| Section 9, second and third item | [heuristic] or remarks, not used |

The proof does not use the answer to N134 and none of the earlier results of this project, except that Lemmas 1-4 and the proofs of Propositions 5 and 8 follow constructor A's text (they are written out here completely).

## 9. What this means for the question of the sheet, and where the method stops

* **The printed question** (Nazarov 1993, end of 2.3: what happens if the condition of fast distribution decrease is one-sided for both f and f^?). Theorem B is a uniqueness theorem for this situation without any further hypothesis. For f not 0 it says: at the level e^{-M} the product of the measures of the two one-sided exceptional sets
is at least c log^2 M for all large M. Constructor A has c log M. Question (a) of the sheet asks for cM. Questions (a), (b), (c) stay open.
* **Why (ab)^{1/2}** [remark]. A step for a rectangle E_i x Sigma_j needs |E_i||Sigma_j| <= c_0 and loses a constant fraction of the level. Constructor A uses rectangles E_i x Sigma, i.e. ab/c_0 steps. In the induction over corners a path from (N,N') to (0,0) needs only N+N' steps, and N+N' is about (ab)^{1/2} if both sets are cut.
If |E_i||Sigma_j| = kappa is small, then the proof of Proposition 5 (with sparser cut points) loses only C kappa^{1/2} m + C log m. But the sum over the N+N' = 2(ab/kappa)^{1/2} steps is again of the order (ab)^{1/2}m, for every kappa. So a finer subdivision gives nothing, and the bound log^2 M is the natural limit of Proposition 5.
To get a power of M one needs a one-shot proposition with a loss o(kappa^{1/2})m for two *scattered* sets, uniformly in the number of scales. For an interval E_i it is known (N134, Theorem 1 of `one-sided-distribution-3`).
* **The remaining case of question (c)** [heuristic]. By Theorem 2 of `one-sided-distribution-3` a counterexample to (c) has left tails of f and of f^ that are heavier than exp(-(log R)^A) for every A > 1/(1-1/p-1/q); at the level e^{-M} it lives on about M^{1+-small} dyadic scales on both sides. In a window of length r without points of E the part
of f with negative frequencies has no frequencies below -M^{1+small}/r, with no loss and no memory of the other columns. So in every dyadic box (column of length X, row of length Y) the pieces of E and of Sigma must be so dense that (spacing of E)(spacing of Sigma) <= C; since |E| and |Sigma| are small, the pieces are very short. In other words,
f restricted to the far left must look like a pure point measure whose spectrum on the far left is also a pure point measure (a one-sided "crystalline measure"), at about M different dyadic scales. For a lattice this is impossible (fold x modulo the period: then Proposition 5 with L = period loses almost nothing).
I cannot exclude non-periodic structures of this kind, and I cannot construct one.

## 10. Literature and credit

* The one-sided periodic multiplier (Lemma 3) is the device of Nazarov's proof of the one-sided Amrein-Berthier theorem (Algebra i Analiz 5 (1993), no. 4, §2.5).
* The use of the corona theorem for the average over the period, the choice of sparse cut points, the treatment of dense intervals (Propositions 5 and 8) are due to constructor A (`../one-sided-distribution-4/constructor_A.md`, 29 December 2026).
* New here as far as I can tell: the two statements S(T,S;m) for corners, the transfer lemma, the induction over corners with chunks of both sets, the resulting bound exp(C(ab)^{1/2}), and the end of the proof by a contour shift by 1/|S|.

## 11. The steps an auditor should attack hardest

1. Proposition 7, Steps 1, 2, 4: the two removals with *sharp* cuts in x and in xi. Is f^_2 really equal to f^ on (S',S)? Is the error on x < T really small in the L^2-norm, although P_{<S'}f is O(1) for x > T? Is P_{<S}(h 1_{(-inf,T)}) small?
2. The induction (Section 6): both predecessors (i+1,j) and (i,j+1) are used at the same level; the level is divided by 3 once per step of n = (N-i)+(N'-j), not once per corner.
3. Lemma 6: the ray in the lower half-plane ends at the point S, where Sigma has density <= 1/100 at all scales; the free half-line (S,inf) has harmonic measure exactly 1/4 on the ray.
4. Lemma 9: the number of points; chains with infinitely many components of U(E); components adjacent to a cut point; components near the end point -A_0.
5. Proposition 5, Steps 1-3 (corona theorem, countably many functions, power bound), and the measurability in L.
6. Proposition 8: only the smallness of f on (beta,0)\E is used to the right of J, and |J| <= |beta|/10.
7. Section 7: T_k, S_k -> -infinity but only like log^2 M_k; the shift by y_k = 1/|S_k| costs the factor e^{2 pi}.

## 12. Proposed sheet text (LaTeX)

[Note 5, 30 December 2026, after the hostile audit (C4). In the last paragraph of the text below read: "A step costs a constant fraction of $M$, and a path of corners from $(-\infty,\cdot)$ or $(\cdot,-\infty)$ to the last corner has only $O(1+\sqrt{ab})$ steps." There are $O(1+ab)$ corners. The sheet has its own text.]

```latex
\textbf{Theorem} (one-sided decrease in distribution of $f$ and of $\hat f$, no hypothesis on the exceptional sets).
For $f\in L^2(\mathbb R)$ let $\alpha_f(a)=\inf\{\int_{\mathbb R_-\setminus E}|f|^2:\ E\subset\mathbb R_-,\ |E|\le a\}$ and
$\beta_f(b)=\alpha_{\hat f}(b)$. There is an absolute constant $C$ such that
\[
\liminf_{a,b\to\infty}\exp\bigl(\exp(C\sqrt{ab})\bigr)\,\bigl(\alpha_f(a)+\beta_f(b)\bigr)=0\quad\Longrightarrow\quad f=0 .
\]
More precisely, if $f\ne0$ and $A(M)$, $B(M)$ are the smallest measures of sets $E,\Sigma\subset\mathbb R_-$ with
$\int_{\mathbb R_-\setminus E}|f|^2\le e^{-2M}$, $\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2\le e^{-2M}$, then
$(1+A(M))(1+B(M))\ge c\log^2M$ for all large $M$.

\textbf{Corollary.} If $|f|$ and $|\hat f|$ are majorized in distribution on $\mathbb R_-$ by $O(\exp(-\exp(\varepsilon t^p)))$ and
$O(\exp(-\exp(\varepsilon t^q)))$, $\varepsilon>0$, $\frac1p+\frac1q<2$, then $f=0$.

\emph{Idea.} Cut $E$ and $\Sigma$ at points $T_i$, $S_j$ of small density into pieces with $|E_i||\Sigma_j|\le c$. By induction over
the corners $(T_i,S_j)$, beginning at $(-\infty,\cdot)$ and $(\cdot,-\infty)$, one shows that $f\mathbf 1_{(-\infty,T_i)}$ has practically no
frequencies below $S_j$, and that the part of $f$ with frequencies below $S_j$ practically vanishes on $(-\infty,T_i)$. For the step one
removes from $f$ what is known at $(T_{i+1},S_j)$ and at $(T_i,S_{j+1})$; the rest sees only $E_i$ and $\Sigma_j$, and Nazarov's one-sided
periodic multiplier, averaged over the period by means of the corona theorem, applies. A step costs a constant fraction of $M$, and there are
only $O(1+\sqrt{ab})$ steps. (Question (a) asks for $\exp(Cab)$; the gap between $\log^2M$ and $M$ stays open.)
```
