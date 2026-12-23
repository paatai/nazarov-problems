Curated by Paata Ivanisvili

# Hostile audit of `nodal-large-components/lead_variance.md` (N096, N225 Q2, N088)

Audited file: md5 3552d88138d15edde0dda1b37d649452 (48 lines). First complete version of this report: 02:45 PT, 22 December 2026. I am the author of the hostile audit of `nodal-variance-cubic` and of [B] = `blind_reconstruction_A.md` of this target, on which the lead relies. Code: `code_audit_lead/`.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| **V3**: $\operatorname{Var}N(f_n)\le Cn^{8/3}$ | **VALID** (Section 1) |
| **The remark after V3**: counting directions gives $n^{5/2}$ | **TRUE; proved here** (Section 2, Theorem E). My proof, so it needs a second check |
| **V1**: $\operatorname{Var}N_\ell(R)\le CR^3$, uniformly in $\ell$ | **VALID** (Section 4) |
| **V2**: $\operatorname{Var}\#\{\text{components of }\{f_n=\ell\}\}\le Cn^3$, uniformly in $\ell$ | **VALID** (Section 4) |
| **V4**: $R^{-3}\operatorname{Var}N_\ell(R)\to\frac83(\ell\mu'(\ell))^2$ | **VALID WITH FIX** F1 (one missing step, two lines); same statement as Theorem 1 (c) of `level-count-clt` |
| Lower bound on the sphere (Cauchy-Schwarz with $\lvert\xi\rvert^2$) | **VALID** |
| Tools (T1), (T2), (T3) | **VALID** |

**Main point for the sheets.** V3 is better than Theorem D of my audit of `nodal-variance-cubic` ($n^{3-c}$), and Theorem E below is better than V3:
$$\operatorname{Var}N(f_n)\le Cn^{5/2},\qquad\operatorname{Var}N(R)\le CR^{5/2}\ \text{ (random plane wave, nodal level)}.$$
Both use neither concentration of measure nor the theorem on large components. With that theorem the exponent is $\frac52-c$, $c>0$ absolute.

## 1. V3, line by line

*Notation.* $H_n$ is the space of spherical harmonics of degree $n$ ($\dim=2n+1$), $\pi$ the representation of $SO(3)$, $P_M$ the projection to the orders $|m|\le M$ about the base point $o$, $\Pi_q=\int\pi(g)^{\otimes q}dg$ the projection of $H_n^{\otimes q}$ to the invariant tensors.

- **(T1) on the sphere.** For an $\mathcal A_M$-measurable $\Delta$ the variance of its average over all rotations is at most $\|T\|\operatorname{Var}\Delta$, $T=\int\pi(g)P_M\pi(g)^{-1}dg$ ([B], Lemma 2.1; only one variable of each kernel is used). $T$ commutes with an irreducible representation, so $T=\frac{\operatorname{tr}P_M}{2n+1}I=\frac{2M+1}{2n+1}I$. Correct. *This is the new idea*: it is much better than the bound by fourth powers when $M$ is large, and it needs no bound for the correlations.
- **$\kappa(g)$.** For $v=\sum_{|m|\le M}c_me_m$, on the disc $\mathcal B(go,9M)$ we have $|v|^2\le(2M+1)\sum|c_m|^2|e_m|^2$, and $\sin\theta\,|e_m|^2$ is bounded by its mean for $\theta\in[\theta_1,\pi-\theta_1]$, $\theta_1=\pi M/\nu$. (In the energy argument of [B], (a): $y^2\le\frac43E_*/\nu^2$ there, and $\int_0^\pi y^2\ge cE_*/\nu^2$, taking an interval of length $\approx1$.) With (a) this gives $\kappa(g)^2\le CM^2/(n\sin\beta)$. Correct; it agrees with Lemma 3.2 of `nodal-variance-cubic/constructor_A.md` where both apply. Near the antipode $\kappa$ is again close to 1; $\sin\beta$ takes care of this.
- **Integral of $\kappa^4$.** $\frac12\int_0^\pi\min(1,\frac{CM^4}{n^2\sin^2\beta})\sin\beta\,d\beta\le C\frac{M^4}{n^2}(1+\log^+\frac n{M^2})$. Correct. For $q\ge4$, $\kappa^q\le\kappa^4$.
- **Chaos 2 after summation.** $J_2A_j=0$ holds for the average $A_j$ of the whole $X_j$, not for the pieces $\Delta_i$. The proof needs only $A_j-\mathbb EA_j=J_{\ge4}A_j=\sum_iJ_{\ge4}(\text{average of }\Delta_i)$, and $J_{\ge4}$ is linear and commutes with averaging. Correct. The factor of $|\xi|^2-d$ vanishes since $|\xi|$ and $\xi/|\xi|$ are independent.
- **Two bounds at $r=n^{1/3}$.** $n^4\cdot\frac rn\cdot r^{-2}=n^3/r$ and $n^4\cdot\frac{r^4\log n}{n^2}\cdot r^{-2}=n^2r^2\log n$ cross at $r\approx n^{1/3}$, where both are $n^{8/3}$ up to logarithms. The norms are summed over $j$ (Minkowski), the sum is geometric on both sides, and the pieces $\Delta_i$, $i\ge1$, add only $n(\log n)^{1/2}e^{-c2^j}$ to the norm. Components of diameter $\ge\kappa n$: at most $Cn$. The factor $r^{-2c}$ of Theorem 1 removes the logarithm. Correct. (The power of $\log n$ in the display should be $\frac{1+2c}3$, not $\frac13$; irrelevant.)

So V3 is proved. It can also be read off from verified files: in Lemma 5.1 of `nodal-variance-cubic/constructor_A.md` use $\frac{2K_i+1}{2n+1}$ for $L>n^{1/3}$.

## 2. The exponent $\frac52$ (Theorem E)

**Theorem E (auditor; needs a second check).** *(a) $\operatorname{Var}N(f_n)\le Cn^{5/2}$ for all $n\ge1$. (b) For the random plane wave $\operatorname{Var}N(R)\le CR^{5/2}$ for all $R\ge1$. (c) There is an absolute $c>0$ such that $\frac52$ can be replaced by $\frac52-c$ in (a) and (b). (d) Reduction: let $a\in[0,1]$, $A\ge1$, and $m_n(L)\le AL^a$ for $1\le L\le\frac n{40}$ (notation of Theorem C of `nodal-variance-cubic`). Then for $n\ge2$*
$$\operatorname{Var}N(f_n)\le C_aA^2n^{3/2+a}\ (a>\tfrac12),\qquad CA^2n^2(\log n)^3\ (a=\tfrac12),\qquad C_aA^2n^2\log n\ (a<\tfrac12).$$

So the upper half $n^{2+o(1)}$ of the conjecture follows already from $m_n(L)\le L^{1/2+o(1)}$. The trivial bound is $CL$; in critical percolation the corresponding quantity is bounded.

*Setting.* Sections 3, 4, 5, 7 of `nodal-variance-cubic/constructor_A.md` (md5 462c9e57a3b615ca1e9f723850774ad1; hostile audit and blind reconstruction passed). There $X=X_n$ is the sphere of radius $\nu=\sqrt{n(n+1)}$, or $X=\mathbb R^2$ for $n=\infty$; $a_k(x,e)$ are the modes at $x$; $t_{kl}=\mathbb Ea_k(x,e)\overline{a_l(y,e')}$; $D=\nu\sin\frac{d(x,y)}\nu$, resp. $|x-y|$; $\psi_x^L$ is the local functional for the components of size $L$, $\|\psi_x^L\|_2\le CL^{-2}m^\circ(L)$, $m^\circ(L)\le CL$. Only the estimate of correlations (Corollary 3.3, Lemma 3.4) is replaced.

**Lemma E1.** *If $D\ge16K$, $K\ge1$, then $|t_{kl}|\le CD^{-1/2}$ for all $|k|,|l|\le K$.* (Lemma 3.2 there has $D\ge K^2/c_0$.)

*Proof.* Let $n<\infty$; then $K\le\nu/16$. For fixed $l$, $|l|\le K$, the first recurrence (3.3) is $\alpha_{k+1}t_{k+1}+\alpha_kt_{k-1}=2\gamma_kt_k$ with $\gamma_k=\frac{k\cos\theta-l}{\sin\theta}$, $\alpha_k^2=\nu^2-k(k-1)$. So $|\gamma_k|\le\frac{2K\nu}D\le\frac\nu8$, $0.9\nu\le\alpha_k\le\nu$ (for $\nu$ large), $|\alpha_{k+1}-\alpha_k|\le\frac{2K}\nu$, $|\gamma_k-\gamma_{k-1}|=|\cot\theta|\le\frac\nu D$. Let $\mathcal E_k=\alpha_{k+1}(t_{k+1}^2+t_k^2)-2\gamma_kt_kt_{k+1}$; so $\frac\nu2(t_k^2+t_{k+1}^2)\le\mathcal E_k\le2\nu(t_k^2+t_{k+1}^2)$. Using the recurrence twice,
$$\mathcal E_k-\mathcal E_{k-1}=(\alpha_{k+1}-\alpha_k)(t_k^2+t_{k+1}t_{k-1})-2(\gamma_k-\gamma_{k-1})t_kt_{k-1},$$
hence $|\mathcal E_k-\mathcal E_{k-1}|\le\delta(\mathcal E_k+\mathcal E_{k-1})$ with $\delta=\frac{4K}{\nu^2}+\frac2D\le\frac14$. In at most $K$ steps $\mathcal E$ changes at most by the factor $e^{3K\delta}\le e$. So $t_{kl}^2\le C(t_{0l}^2+t_{1l}^2)$ for $|k|\le K$. In the same way the second recurrence gives $t_{kl}^2\le C(t_{k0}^2+t_{k1}^2)$ for $|l|\le K$. The four initial values $t_{00},t_{10},t_{01},t_{11}$ are $O(D^{-1/2})$ (loc. cit.). For $n=\infty$, $t_{kl}=J_{k-l}(D)$ with $|k-l|\le D/8$, and the same argument applies to $J_{m+1}+J_{m-1}=\frac{2m}DJ_m$. $\square$

Let $T=(t_{kl})_{|k|,|l|\le K}$, $\kappa=\|T\|$, and let $\tau$ be the maximum of $\sum_l|t_{kl}|^2$ over $k$ and of $\sum_k|t_{kl}|^2$ over $l$. $T$ is a contraction. By Lemma E1 and $\|T\|^2\le\|T\|_{HS}^2\le(2K+1)\tau$
$$\tau\le\min\Bigl(1,\frac{CK}D\Bigr),\qquad\kappa^2\le\min\Bigl(1,\frac{CK^2}D\Bigr).\tag{E1}$$

**Lemma E2.** *Let $\Delta\in L^2$ be real, measurable with respect to the modes $|k|\le K$ at $o$, and invariant under rotations about $o$; let $\Delta(x)$ be its translate to $x$. Then for $q\ge2$*
$$|\mathbb E\,J_q\Delta(x)\,J_q\Delta(y)|\le\kappa^{q-2}\,\tau\,\|J_q\Delta\|_2^2 .$$

*Proof.* Let $V=\mathbb C^{2K+1}$ with basis $(e_k)$. In the modes at $x$ with respect to $e$, $J_q\Delta(x)$ is given by a symmetric tensor $\Phi\in V^{\otimes q}$, and by invariance $J_q\Delta(y)$ is given by the *same* tensor in the modes at $y$ with respect to $e'$. So $\|J_q\Delta\|_2^2=q!\|\Phi\|^2$, and the left side is $q!\,|\langle T^{\otimes q}\Phi,\Phi\rangle|$ (or the same with $T^*$). By the polar decomposition $T=U|T|$ and Cauchy-Schwarz,
$$|\langle T^{\otimes q}\Phi,\Phi\rangle|^2\le\langle|T|^{\otimes q}\Phi,\Phi\rangle\,\langle|T^*|^{\otimes q}\Phi,\Phi\rangle .$$
As $0\le|T|\le\kappa I$ and $A\otimes A\le\frac12(A^2\otimes I+I\otimes A^2)$ for $A\ge0$,
$$|T|^{\otimes q}\le\kappa^{q-2}\,|T|\otimes|T|\otimes I^{\otimes(q-2)}\le\tfrac12\kappa^{q-2}(T^*T\otimes I+I\otimes T^*T)\otimes I^{\otimes(q-2)},$$
so by the symmetry of $\Phi$, $\langle|T|^{\otimes q}\Phi,\Phi\rangle\le\kappa^{q-2}\langle(T^*T\otimes I^{\otimes(q-1)})\Phi,\Phi\rangle$. Write $\Phi=\sum_ke_k\otimes\Phi_k$. Because $\Phi$ is invariant under rotations about $o$, only products $e_{k_1}\otimes\dots\otimes e_{k_q}$ with $\sum k_i=0$ occur; so the $\Phi_k$ are pairwise orthogonal, and the last inner product is $\sum_k(T^*T)_{kk}\|\Phi_k\|^2\le\tau\|\Phi\|^2$. The same holds for $T^*$. $\square$

*(The gain.* One factor $\tau$ comes from the average over the directions at $o$: two discs at distance $D\in[K,K^2]$ share wave packets, but only in a fraction $K/D$ of all directions. The bound $\kappa^4$ ignores this.*)*

**Lemma E3.** *Let $\Delta$ be as in Lemma E2.*
(i) *$n<\infty$:* $\ \bigl\|\int_XJ_{\ge4}\Delta(x)dx\bigr\|_2^2\le Cn^2K^3(1+\log^+\frac n{K^2})\|\Delta\|_2^2$ *and* $\ \bigl\|\int_XJ_{\ge2}\Delta(x)dx\bigr\|_2^2\le Cn^3K\|\Delta\|_2^2$.
(ii) *$n=\infty$, $R\ge1$: the same for $\int_{B_R}$, with $n$ replaced by $R$ on the right.*

*Proof.* By Lemma E2 and $\kappa\le1$, $|\mathbb EJ_{\ge4}\Delta(x)J_{\ge4}\Delta(y)|\le\kappa^2\tau\|\Delta\|_2^2$. By (E1), in polar coordinates about $x$ (and about $-x$ on the sphere),
$$\int\kappa^2\tau\,dy\le C\Bigl(\int_0^{16K}r\,dr+\int_{16K}^{K^2}\frac Kr\,r\,dr+\int_{K^2}^{Cn}\frac{K^3}{r^2}\,r\,dr\Bigr)\le CK^3\Bigl(1+\log^+\frac n{K^2}\Bigr),$$
where an integral is dropped if its limits are in the wrong order. Multiply by $|X|=4\pi\nu^2$, resp. $|B_R|$. For $J_{\ge2}$ use $\int\tau\,dy\le C\int_0^{Cn}\min(1,\frac Kr)r\,dr\le CKn$. $\square$

*Proof of (a) and (d).* As in Lemma 5.1 loc. cit. let $K_i=2^i\lceil C_2L\rceil$ and $\psi_x^L=\sum_{i\ge0}\Delta_i(x)$ with the martingale differences for the modes $|k|\le K_i$ at $x$; $\|\Delta_0\|_2\le CL^{-2}m^\circ(L)$, $\|\Delta_i\|_2\le C2^{-K_{i-1}/12}$. They are invariant under rotations about $x$, because $\psi_x^L$ and the $\sigma$-fields are. $N_L-\mathbb EN_L=J_{\ge4}N_L=\sum_i\int J_{\ge4}\Delta_i(x)dx$. Lemma E3 (i) gives for $L\le\nu/40$
$$\|N_L-\mathbb EN_L\|_2\le Cn\bigl(L^{-1/2}m^\circ(L)(1+\log^+\tfrac n{L^2})^{1/2}+2^{-cL}\sqrt{\log n}\bigr),\qquad\|N_L-\mathbb EN_L\|_2\le Cn^{3/2}\bigl(L^{-3/2}m^\circ(L)+2^{-cL}\bigr).\tag{E2}$$
Use the first bound for $L\le\sqrt n$ and the second one for $L>\sqrt n$. The components of diameter $>\nu/80$ are at most $Cn$ in number. With $m^\circ(L)\le CL$ the sum over $L=1,2,4,\dots$ is at most
$$Cn\sum_{L\le\sqrt n}L^{1/2}\Bigl(1+\log\frac n{L^2}\Bigr)^{1/2}+Cn^{3/2}\sum_{L>\sqrt n}L^{-1/2}+Cn\sqrt{\log n}\le Cn^{5/4}.$$
This is (a). With $m^\circ(L)\le AL^a$ the first sum is $CAn\sum_{L\le\sqrt n}L^{a-1/2}(1+\log\frac n{L^2})^{1/2}$, that is $\le C_aAn^{3/4+a/2}$, $CAn(\log n)^{3/2}$, $C_aAn(\log n)^{1/2}$ in the three cases, and the second one is $\le CAn^{3/4+a/2}$. This is (d). $\square$

*Proof of (b).* Let $\tilde N_L=\int_{B_R}\psi_x^L(g)dx$, $L\le R/8$. As in the proof of Theorem B loc. cit., $\|N_L-\tilde N_L\|_2\le CR$ for the components near $\partial B_R$ (nodal length in a strip of area $CRL$, divided by $L$), and the number of components in $B_R$ of diameter $>R/16$ has norm $\le CR$. Together $CR(1+\log R)$. The odd chaoses of $\tilde N_L$ vanish. For $J_{\ge4}$ use Lemma E3 (ii) for $L\le\sqrt R$; for $L>\sqrt R$ use the second bound there, for $J_{\ge2}$. As above the sum over $L$ is $\le CR^{5/4}$. It remains to bound $J_2\tilde N_L$ for $L\le\sqrt R$:
$$\|J_2\tilde N_L\|_2^2\le CR\,\bigl(L^3\|\psi^L\|_2^2+2^{-cL}\bigr)\le CRL .\tag{E3}$$
With $\sigma_k$ from Lemma 7.2 loc. cit. and $s(\eta)=\sum_k\sigma_k\cos k\eta$,
$$J_2\tilde N_L=\tfrac12\iint\widehat{\mathbf 1_{B_R}}(\xi(\vartheta)-\xi(\vartheta'))\,s(\vartheta-\vartheta')\,{:}dW(\vartheta)\overline{dW(\vartheta')}{:}\,,\qquad\text{so}\quad\|J_2\tilde N_L\|_2^2\le\int_{-\pi}^\pi\bigl|\widehat{\mathbf 1_{B_R}}(2\sin\tfrac\eta2)\bigr|^2s(\eta)^2\,d\eta .$$
Here $|\widehat{\mathbf 1_{B_R}}(\zeta)|^2=(2\pi R\,J_1(R|\zeta|)/|\zeta|)^2\le CR|\zeta|^{-3}$. By Lemma 7.2 (c) $s(0)=\sum\sigma_k=0$, and $s$ is even; so $|s(\eta)|\le\frac12\eta^2\sum k^2|\sigma_k|$. By Lemma 7.2 (a), (b) and Cauchy-Schwarz $\sum k^2|\sigma_k|\le C(L^{5/2}\|\psi^L\|_2+2^{-cL})$ and $\int s^2\le C\|\psi^L\|_2^2$. Use the first bound for $|\eta|\le\frac1L$ and $|\eta|^{-3}\le L^3$ for the rest. This gives (E3). The sum of $(RL)^{1/2}$ over $L\le\sqrt R$ is $\le CR^{3/4}$. $\square$

*Proof of (c).* In the plane $m^\circ(L)\le CL^{1-c}$ by Theorem 2 of this target (a closed curve of diameter $>\frac L2$ contains an arc of span $\frac L2$). On the sphere the same bound holds by [B], Section 7 (arcs of span $R/n$, $1\le R\le\kappa_0n$; for $\kappa_0n<L\le\frac n{40}$ divide the arcs into arcs of span $\kappa_0n$). Now (d) with $a=1-c$, and the same computation in the plane. $\square$

*Remarks.* (1) *Convex domains.* (b) holds for $R\Omega$, $\Omega$ bounded, convex and open, with a constant depending on $\Omega$; so it covers the rectangles in Question 2.26 of Beliaev-McAuley-Muirhead (2022). Only (E3) uses the disc. In general, for $|\zeta|=r\ge\frac1R$, the mean of $|\widehat{\mathbf 1_{R\Omega}}(\zeta)|^2$ over the directions of $\zeta$ is $\iint J_0(r|x-y|)dxdy\le CR^{3/2}r^{-5/2}$ (integrate along chords, $|\int_0^XvJ_1(v)dv|\le CX^{1/2}$), and one gets $\|J_2\tilde N_L\|_2^2\le CR^{3/2}L^{1/2}$, which is enough. (2) *The method stops at $\frac52$.* Let $S_4(n,M)=\max\|\Pi_4\Phi\|^2/\|\Phi\|^2$ over the tensors with all variables of order $\le M$. I computed it exactly for $n=25,64,144,256$ and $M$ from 1 to $n/2$ (`check_invariant_projection.py`): $S_4\frac{n^2}{M^3}(1+\log^+\frac n{M^2})^{-1}$ is between $0.40$ and $1.28$ for $M\le\sqrt n$, and $S_4\frac nM$ is between $0.49$ and $0.95$ for $M\ge\sqrt n$. So Lemma E3 is sharp in both ranges, and with no other information on $\psi^L$ than its norm the exponent $\frac52$ cannot be improved in this way. The extremal functionals are sums, over the directions, of functions of a single wave packet.

*Independent checks.* (i) *A second route to Lemma E3 (ii) in the plane, up to a logarithm.* Let $q\ge4$ and let $\Phi(\theta_1,\dots,\theta_q)$ be the kernel of $J_q\Delta$, a trigonometric polynomial of degree $\le K$ in each angle. By invariance $|\Phi|$ depends only on $\psi_i=\theta_i-\theta_1$, $i\ge2$. For fixed $\psi_5,\dots,\psi_q$ Nikolskii's inequality in $(\psi_2,\psi_3,\psi_4)$ bounds $\sup|\Phi|^2$ by $(2K+1)^3$ times the mean of $|\Phi|^2$ over these three angles. The set where $|1+e^{i\psi_2}+\dots+e^{i\psi_q}|\le\delta$ has, in these three angles, measure at most $C\delta^2\log\frac1\delta$, uniformly in the others (density of the sum of three unit vectors; `check_three_vectors.py`). So the spectral measure of $J_{\ge4}\Delta(\cdot)$ gives the disc $|\zeta|\le\delta$ at most the mass $CK^3\delta^2\log\frac1\delta\,\|\Delta\|_2^2$, and with $|\widehat{\mathbf 1_{B_R}}(\zeta)|^2\le C\min(R^4,R|\zeta|^{-3})$ the variance of $\int_{B_R}J_{\ge4}\Delta$ is at most $CR^2K^3\log(2R)\,\|\Delta\|_2^2$. (ii) (E3) is also (5.6) in `nodal-variance-cubic/blind_reconstruction_A.md`, which I opened only after my proof was complete. In the notation of that file Theorem E is obtained by replacing its (1.3) by Lemma E3.

*Tests.* In all these cases $S_4\le\frac12\int\kappa^2\tau\sin\beta\,d\beta$, as Lemma E2 says (quotient between $0.5$ and $0.8$). $\sup\tau D/K\le1.43$, $\sup\kappa^2D/K^2\le2.7$, $\sup_{D\ge16K}|t_{kl}|^2D=0.64$ on the sphere and in the plane; the best constant in (E3) stays between $0.6$ and $1.3$ for $K\le20$, $R\le3000$ (`check_plane.py`). The simulations in my audit of `nodal-variance-cubic` (effective exponent $2.19\pm0.05$ for $80\le R\le400$) are compatible with (b).

## 3. What V3 and Theorem E mean for the two sheets

N096: goal (a) holds with $\sigma=\frac43$ by V3 and with $\sigma=\frac32$ by Theorem E (before: every $\sigma<\frac23$, then $\sigma=1$). N225: at the nodal level $R^{5/2}$ instead of $o(R^3)$; at the levels $\ell\ne0$ with $\nu'(\ell)\neq0$ the order $R^3$ is exact.

## 4. V1, V2 and the tools

- **(T1), plane.** Lemma 4.1 of `constructor_A.md` is quoted correctly. $\int|\widehat{\mathbf 1_{B(0,R)}}|^2d\mu_\Delta\le C\sum_kR^42^{-3k}\cdot\frac{2^k}{Ra}(M+\frac12)\operatorname{Var}\Delta$, plus $CRa^{-3}\operatorname{Var}\Delta$ for $|\zeta|\ge a$. Correct.
- **(T2).** The length moments are [B], (1.3). *Critical points:* if $|\nabla F|\ge m>0$ on the complex sphere $|z-x|=5$, all zeros of $\nabla F$ inside are isolated, and their number is the Monge-Ampère mass of $\log|\nabla F|$, which depends only on the values near the sphere; the Chern-Levine-Nirenberg inequality for $\max(\log|\nabla F|,\log m-1)$ gives $K\le C(1+\log\frac{M_1}m)^2$. Correct. *Small $m$:* for $z=x+iy$ the real and imaginary parts of $\nabla F(z)$ have the kernels $\omega\cosh\langle y,\omega\rangle$ and $\omega\sinh\langle y,\omega\rangle$ (times $e^{i\langle x,\omega\rangle}$ and constants); they are independent, since the integrand of the covariance is odd, with covariances $\ge c$ and $\ge c|y|^2$. So $\mathbb P(|\nabla F(z)|\le\delta)\le C\delta^2\min(1,\delta^2/|y|^2)$; its integral over the 3-sphere is $O(\delta^4\log\frac1\delta)$, and a net of spacing $\delta^{1+\varepsilon}$ gives $\mathbb P(m\le\delta)\le C\delta^c$. Correct. On the sphere use the gnomonic chart, in which $f_n$ is holomorphic for $|z|<n$; the covariances converge, with derivatives, on complex balls, so the constants are uniform for $n\ge n_0$. (For V1 one can also quote Lemma 4.2 of `level-count-clt`. For V3 and Theorem E nothing of this is needed: at $\ell=0$ the Faber-Krahn bound is enough.)
- **(T3) and few modes.** Correct. $D(\gamma)$ is Lipschitz and $p(\gamma)$ is Hölder continuous of order $\frac12$ in the Hausdorff distance, hence $O(\beta^{1/2})$ times the number of components. The cut-off at $e^{cM}$ makes moments of $X_j[F^{[M]}]$ unnecessary; for $X_j$ itself moments of order $>2$ are used, by (T2). All bounds are uniform in $\ell$.
- **V1.** $\|\int_{B(0,R)}(X_j-\mathbb EX_j)\|_2\le CR^{3/2}2^{-j/2}$: here $\|X_j\|_2^2\cdot2^j=2^{-j}$. Components of diameter $\ge R/16$ and the boundary strips add $CR(1+\log R)$. Correct.
- **V2.** The same with (T1) on the sphere, no boundary; at most $Cn$ components of diameter $\ge\kappa n$. Correct. **Lower bound:** $\operatorname{Cov}(N_\ell,|\xi|^2)=\frac d{dt}\mathbb EN_\ell(tf_n)|_{t=1}=-\ell\,\partial_\ell\mathbb EN_\ell$ and $\operatorname{Var}|\xi|^2=2(2n+1)$. Correct. That this is of order $n^3$ when $\ell\mu'(\ell)\ne0$ needs $\partial_\ell\mathbb EN_\ell/(4\pi n^2)\to\mu'(\ell)$; it follows from the local convergence of $f_n$ at each scale and the summable bound $C2^{-j/2}$, but the lead should say so.

## 5. V4 and `level-count-clt`

The statement is Theorem 1 (c) of `level-count-clt` for the disc, with the same constant. The proof is correct after F1, and it is *shorter*: the second-chaos coefficient of the part of size $2^j$ is $O(2^{-j/2})$, so the sum over $j$ converges absolutely and uniformly, and $\mu\in C^1(\mathbb R\setminus\{0\})$ follows at once. In the notation of `level-count-clt`: its proof of Proposition 6.2 contains $|s_L|\le C(\sqrt L\,\|\psi^L\|+2^{-cL})\le CL^{-1/2}$. So its Lemmas 7.2, 7.3 and the theorem of Muirhead, Rivera and Vanneuville are not needed.

*First and higher orders:* first chaos $O(R^{1/2})$ for the disc; for fixed $\Delta$ and $q\ge3$ the kernels are bounded and $|\omega_1+\dots+\omega_q|\le\delta$ has measure $O(\delta^2\log\frac1\delta)$; the tail in $q$ by (T1). Correct. *Constant:* $2c^2\iint J_0^2=2c^2\cdot\frac{16}3R^3$ with $c=-\frac12\ell\mu'(\ell)$ gives $\frac83(\ell\mu')^2R^3$. Correct.

## 6. Fixes

- **F1 (V4).** "$c_\Delta=\frac12\frac d{dt}\mathbb E\Delta[tF]$" is used for each $\Delta_i$ and then summed over $i$ to get $\frac12\frac d{dt}\mathbb EX_j[tF]$. But $X_j=\sum_i\Delta_i$ holds for the law of $F$, and the laws of $F$ and $tF$ are mutually singular. Add: by (T3), applied to $tF$, $\|X_j[tF]-Y_M[tF]\|_2\le Ce^{-cM}$ uniformly for $\frac12\le t\le2$, where $Y_M$ is the cut-off functional of $F^{[M]}$; and $\frac d{dt}\mathbb E(Y_{2M}-Y_M)[tF]=O(M^{1/2}e^{-cM})$ by Cauchy-Schwarz. (Or quote Lemma 7.1 of `level-count-clt`.)
- **F2 (V2, lower bound).** Add the reason for the convergence of the derivatives (Section 4).
- **F3 (credit).** McAuley-Muirhead, arXiv:2501.14707 (chaos expansion of a cluster count; the leading term cancels at the level 0); arXiv:2512.17076 (vanishing of the second chaos for invariant functionals of spherical harmonics).

## 7. Novelty

V1 for each fixed $\ell$ and V4 are contained in `level-count-clt`; the uniformity in $\ell$, V2, V3 and Theorem E are new as far as I can tell. The best bounds in the literature are $n^{4-2/15}$ (Nazarov-Sodin 2009) and $R^{7/2}$ (Beliaev-McAuley-Muirhead 2025, Corollary 2); searches as in `nodal-variance-cubic/audit_hostile_A.md`, Section 4.

## 8. Accepted wording for the sheets

*N096 (N088 with the obvious changes):*

> **Theorem (upper bound).** There is an absolute constant $C$ such that $\operatorname{Var}N(f_n)\le Cn^{5/2}$ for all $n\ge1$; that is, goal (a) holds with $\sigma=\frac32$. The exponent can be lowered to $\frac52-c$ with an absolute, not explicit $c>0$, by the theorem on large nodal components of problem N091.
> **Reduction.** For $1\le L\le n/40$ let $m_n(L)$ be the $L^2$ norm of the number of nodal components of $f_n$ contained in a fixed disc of radius $4L/n$ with diameter between $\frac L{4n}$ and $\frac{4L}n$; always $m_n(L)\le CL$. If $m_n(L)\le AL^a$ for all these $L$, with some $a\in(\frac12,1]$, then $\operatorname{Var}N(f_n)\le C_aA^2n^{3/2+a}$; if $a=\frac12$, then $\operatorname{Var}N(f_n)\le CA^2n^2(\log n)^3$ for $n\ge2$. So the upper half of the conjecture would follow from $m_n(L)\le L^{1/2+o(1)}$. In critical percolation the corresponding quantity is bounded.

*N225, Question 2:*

> For the random plane wave at the nodal level $\operatorname{Var}N(R)\le CR^{5/2}$ for all $R\ge1$. The order at the nodal level (conjecturally $R^{2+o(1)}$) remains open.

Until Theorem E has had its second check: "$Cn^{8/3}$" (V3) on N096 and N088, "$o(R^3)$" on N225, and the reduction as in Theorem C of `nodal-variance-cubic`.
