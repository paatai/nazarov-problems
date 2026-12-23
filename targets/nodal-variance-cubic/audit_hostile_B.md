Curated by Paata Ivanisvili

# Hostile audit B: Theorems 1-3 of `nodal-variance-cubic/blind_reconstruction_B.md` (N096, N225 Q2, N088)

Audited file: md5 e2ffa37b7e76f8848977a6c3e9383912 (final version, 02:43 PT, 22 December 2026). It uses Sections 1-5 of `blind_reconstruction_A.md` (md5 22cf6547ecb694fee401d64e7dc01a5c, called "report A"), which I read for this audit, too. Audit written 02:53-02:55 PT. Code: `code_audit_B/`.

*Interest.* I proved the same three statements at the same time (`nodal-large-components/audit_lead_variance.md`, Section 2, Theorem E (a), (b), (d); first complete version 02:45 PT). Neither of us had seen the other's text. So this is the check of one proof by the author of another one.

## 0. Verdicts

| Claim | Verdict |
    10||---|---|
| **Theorem 1**: $\operatorname{Var}N(f_n)\le Cn^{5/2}$, $n\ge1$ | **VALID** |
| **Theorem 2**: if $m_n(L)\le AL^a$ for $1\le L\le n/40$, then $\operatorname{Var}N(f_n)\le C_aA^2n^{3/2+a}$ ($a>\frac12$), $CA^2n^2(\log n)^3$ ($a=\frac12$), $C_aA^2n^2\log n$ ($a<\frac12$) | **VALID** |
| **Theorem 3**: $\operatorname{Var}N(R)\le CR^{5/2}$, $R\ge1$, random plane wave; and $R^{-5/2}\operatorname{Var}N(R)\to0$ (the "Addition") | **VALID** |
| Lemma 1, Proposition 2, displays (3.1), (3.2), (4.1), $(**)$, (5.1) | **VALID** |
| the extension (A5) of the stability estimate to $L\le c_3n$ | **VALID** |
| Section 6 (second derivation of $n^{8/3}$; not used for Theorems 1-3) | **VALID** |

No gap and no required fix. Three optional clarifications: Section 5.

    20|## 1. The inputs from report A

- **Lemma 1** (chaos and projections). $\mathbb E[I_k(t)|V]=I_k(\Pi_V^{\otimes k}t)$. Correct.
- **Lemma 2.** (a) $|P_n^{(m)}|\le P_n^{(m)}(1)$ and $\frac{(n+m)!}{(n-m)!}=\prod_{j\le m}((n+\frac12)^2-(j-\frac12)^2)$. Correct. (b), (c) $S'=-\frac{q'}{q^2}u'^2$, $W'=q'u^2$; on $[\frac{4M}\nu,\frac\pi2]$ we have $|m^2-\frac14|/\sin^2\theta\le\frac{\pi^2}{64}\nu^2<\frac{\nu^2}6$. If $q$ increases, $S$ decreases and $W$ increases (and conversely), hence (1.1) with $\frac75$. In (b) the boundary terms are at most $1.52\,\nu s\le0.38\,\nu^2s(\beta-\alpha)$, less than $\frac56\nu^2s(\beta-\alpha)$. Correct.
- **Lemma 3.** $\|\Pi_x\Pi_y\|^2\le\operatorname{tr}\Pi_x\Pi_y\le(cM)^{-2}\operatorname{tr}T_xT_y$, since $T_x\ge cM\Pi_x$ and the trace of a product of two positive operators is $\ge0$. Correct.
- **Lemmas 4-6, (2.1)-(2.6).** (2.1): the radial inequality gives the first eigenvalue $\ge4/\delta'^2$ (up to $1+O(1/n)$), so there is no component of diameter $<1$. Lemma 5: $CL^2\tau^{-2}((1+k)\tau)^3+CL^2k^{-6}$ with $k=\tau^{-1/6}$ is $CL^2\tau^{1/2}$. Lemma 6: the flow moves points by at most $2e^{-3M/4}$; on the bad event $L^4$ norms and $\mathbb P(G^c)^{1/4}$. Correct.
- **(A5).** In Lemmas 4-6 the scale $L$ enters only through the number $CL^2$ of unit discs in $B(x,6L)$, the bound $|e_m^x|\le\sqrt2(3.1L)^{|m|}/|m|!$ there (Lemma 2 (a), valid for all $r$), and the comparison of the metric with the Euclidean one on discs of radius 2. None of this needs $L\le\sqrt n$; it needs that $B(x,6L)$ is a small geodesic disc and that there is an integer $M$ with $C_0L\le M\le c_1n$. So $L\le c_3n$ is enough. Correct.
- **Second chaos in the plane, (5.4)-(5.6).** $\sum_mc_{|m|}=0$, because $U(g_M)$ depends only on the direction of the Gaussian vector of the modes $\le M$, and $\|U(g)-U(g_M)\|\,\|X_M\|\to0$. $\psi$ is even, so $|\psi(t)|\le CL^{-1/2}\min(1,L^2t^2)$, and $\int\min(1,L^4t^4)\,R\,t^{-3}dt\cdot L^{-1}\le CRL$. No use of $L\le\sqrt R$. Correct; it is the same estimate as my (E3).

    30|## 2. Lemma 1 and Proposition 2, line by line

- **Lemma 1** (mass of a mode in $\{r\le\rho\}$ is $\le C(\rho+M)$). (i) $\int_\alpha^{\pi/2}W=2\int qu^2-(uu')(\alpha)$, because $(uu')'=u'^2-qu^2$ and $u'(\frac\pi2)u(\frac\pi2)=0$; with $\int_0^{\pi/2}u^2=\frac1{2\nu}$ and $W\ge c\nu^2\sup S$ this gives $\sup S\le C/\nu$. (ii) $W(0+)=0$ since $qu^2=O(\theta^{2|m|-1})$, $|m|\ge1$; $W(\alpha)=\int_0^\alpha q'u^2$ holds although $q<0$ near 0, because $W'=q'u^2$ is an identity; $q'\ge cm^2\alpha^{-3}$. So $\int_0^\alpha u^2\le C\nu\alpha^3m^{-2}=O(|m|\nu^{-2})$. Correct. Numerically the quotient mass$/(\rho+M)$ is at most $6.3$ (`code_audit_B/check_prop2.py`).
- **Step 1, (3.1).** $\tau_x=\Pi_x^{\otimes k}\tau_x$, $\tau_y=\Pi_y^{\otimes k}\tau_y$, so $\langle\tau_x,\tau_y\rangle=\langle\tau_x,\prod_iA^{(i)}\tau_y\rangle$. Moving $A^{(1)}$ to the left gives $\Pi_y^{(1)}\tau_x$, and $A^{(2)}\tau_y=\Pi_x^{(2)}\tau_y$; the operators act on different factors and commute. The remaining $k-2\ge2$ factors have norm $\le\|A\|^{k-2}\le w$. Correct. This is shorter than my argument with the polar decomposition, and it does not need that $u_x$ is invariant under rotations about $x$. 300 random tests in dimensions 3-7: the largest quotient is $1.0000$.
- **Step 2, (3.2).** Chaoses of different order are orthogonal, so the square of the norm is $\sum_kk!\iint\langle\tau_x,\tau_y\rangle$. Both terms on the right of (3.1) have the same integral. In the plane the domain of $y$ may be enlarged to $|y-x|\le2R$, because $w\Pi_y\ge0$. As $\tau_x$ has all factors in $V_x^M$, only $\Pi_x\mathcal T_x\Pi_x$ matters. Correct.
- **Step 3.** $\mathcal T_x$ is self-adjoint and commutes with the rotations about $x$, so it is a scalar $t_m$ on each $\operatorname{span}(e_m^x,e_{-m}^x)$. (A3) gives $t_m\le\frac CM\int w(x,y)\int_{B(y,C_1M)}(e_m^x)^2$. For $d(y,z)<C_1M$ the weight $w(x,y)$ may be replaced by $C\min(1,M^2/r(x,z))$; I checked both cases. Integration over $y$ gives the factor $CM^2$. With Lemma 1 every dyadic piece $\{r\approx2^jM^2\}$ contributes $\le CM^2$, so $t_m\le CM^3(1+\log\frac D{M^2})$ for $M^2\le D$, and $t_m\le CMD$ otherwise (total mass $O(D)$). Correct. Numerically, with $C_2=1$: $t_m/(M^3(1+\log^+\frac n{M^2}))\le13.3$ for $n=64,144,256$ and $M=2,4,\dots,32$, $M\le\frac n4$, with no growth.
- **Conclusion.** $|\Omega|s^2\sup t_m\le CD^2s^2M\min\{M^2(1+\log_+\frac D{M^2}),D\}$. Correct. In the critical order $k=4$ the best constant can be computed exactly. The two computations, his (`code_blind_A/check_order4.py`: $n=40,\dots,320$) and mine (`nodal-large-components/code_audit_lead/check_invariant_projection.py`: $n=25,\dots,256$), were made independently and agree: $4\pi n^2\lambda_{\max}/(M^3(1+\log\frac n{M^2}))$ is between $4.9$ and $7.2$ for $3\le M\le\sqrt n$.

    40|## 3. Theorems 1, 2, 3

- **(4.1).** The pieces $D_x^j$, $j\ge1$, have norm $\le CL^{-2}e^{-c_2M_{j-1}}$; the remainder after $M_J\in(\frac{c_1n}2,c_1n]$ has norm $\le Ce^{-cn}$ and is absorbed. $\Psi(M)=M\min\{M^2(1+\log_+\frac n{M^2}),n\}$ satisfies $\Psi(M_j)\le C(M_j/L)^3\Psi(L)$. $Q_{\ge4}$ commutes with the conditional expectations and with the integral over $x$; the chaoses of order 1, 2, 3 vanish for $N_L$, not for the pieces, and only this is used. Correct.
- **$(**)$.** $L\le\sqrt n$: $\frac n{L^2}L^{3/2}(1+\log\frac n{L^2})^{1/2}m_n(L)$. $L>\sqrt n$: $\frac n{L^2}(Ln)^{1/2}m_n(L)=(n/L)^{3/2}m_n(L)$. $c_3n<L\le\frac n{40}$: triangle inequality, $(n/L)^2\le C(n/L)^{3/2}$. The components of diameter $\ge n/80$ are at most $Cn$. Correct.
- **Theorem 1.** Both sums are $O(n^{5/4})$ with $m_n(L)\le CL$. Correct.
- **Theorem 2.** Second sum: $n^{3/2}\sum_{L>\sqrt n}L^{a-3/2}\le Cn^{3/4+a/2}$ since $a-\frac32\le-\frac12$. First sum: three cases as stated; at $a=\frac12$ there are $O(\log n)$ terms, each at most $(\log n)^{1/2}$. Correct. The theorem contains Theorem C of the first statements file.
- **Theorem 3.** The boundary estimate holds for all $L\le R$; the second chaos is $O((RL)^{1/2})$ in norm; the orders $\ge4$ by Proposition 2 with $D=R$; for $R<L<4R$, $\|N_L(R)\|\le Cm(L)\le CR$. So (5.1), and the right side is $O(R^{5/4})$. *Addition:* $m(L)=o(L)$ by dominated convergence and $\|\Lambda_L\|_2\le\|\Lambda_L\|_1^{1/3}\|\Lambda_L\|_4^{2/3}$. Correct.
- **Section 6.** (a) $v=\int K_z\varphi(z)dz$ with $\|\varphi\|^2\le\frac CM\|v\|^2$, and the operator with kernel $K$ has norm $\frac{4\pi n^2}{2n+1}$. (b) Localization to discs of radius $M^3$; the norm of the kernel with cut-off by the multipliers $\lambda_l$, for $l<\frac n2$ by Green's formula. Correct. It confirms V3 of `lead_variance.md` in a different way.

## 4. Special cases, meaning, novelty

- *Extremal case.* The bound $M^3$ cannot be improved for general functionals of $M$ modes (both exact computations). So with the trivial bound $m_n(L)\le CL$ the exponent $\frac52$ is the limit of the method, as Section 8 of the file says.
    50|- *Consistency.* Simulations: $\operatorname{Var}N(f_n)/n^2\approx0.12$, effective exponent of $\operatorname{Var}N(R)$ about $2.2$ up to $R=400$. The lower bounds on the sheets ($cn$, $cR$) are compatible. At levels $\ell\ne0$ the second chaos does not vanish and the order is $R^3$; no conflict.
- *The two proofs.* His: two factors for the decay, one factor for a one-particle operator, mass of one mode. Mine: invariance under rotations, polar decomposition, pointwise bounds for the correlations of the modes by recurrences. Common: the decomposition by size, the truncation, the vanishing of the low orders.
- *Novelty.* As in `audit_hostile_A.md`, Section 4: in the literature nothing better than $n^{4-2/15}$ (Nazarov-Sodin 2009) and $R^{7/2}$ (Beliaev-McAuley-Muirhead 2025, Corollary 2). New as far as I can tell. Credits to keep: McAuley-Muirhead, arXiv:2501.14707; Gass-Marinucci-Peccati-Pistolato-Stecconi, arXiv:2512.17076.

## 5. Optional clarifications

1. Step 3, case $M^2>D$: say that the whole mass is $\frac{4\pi n^2}{2n+1}$ on the sphere and $O(R)$ in $\{r\le CR\}$ in the plane (Lemma 1).
2. (A5): say that $c_3\le c_1/(2C_0)$, so that $M_0\le c_1n$.
3. Section 9: "Corollary 1.12" is Corollary 2 in arXiv:2303.07823v2.

    60|## 6. Accepted wording for the sheets

*N096:* "There is an absolute constant $C$ such that $\operatorname{Var}N(f_n)\le Cn^{5/2}$ for all $n\ge1$; that is, goal (a) holds with $\sigma=\frac32$." The reduction as in Theorem 2, with the comment: the upper half of the conjecture would follow from $m_n(L)\le L^{1/2+o(1)}$; always $m_n(L)\le CL$.

*N225, Question 2, nodal level:* "$\operatorname{Var}N(R)\le CR^{5/2}$ for all $R\ge1$; moreover $\operatorname{Var}N(R)=o(R^{5/2})$. The order remains open."

*N088, N094:* the bound $Cn^{5/2}$ in place of $Cn^3$.
