# N031 / P114-Q2 — Constructor A

Curated by Paata Ivanisvili

Target: `NOTE.md` (precise statement in NOTE §2). Notation as there:
- $W$ is a $d\times d$ weight on $I^0=[0,1)$, $V=W^{-1}$, and $Q:=[W]^{dy}_{\mathbf A_2}$.
- $\mathcal D$ is the dyadic lattice of $I^0$. For $J\in\mathcal D$, $\mathcal S(J):=\{I\in\mathcal S:I\subseteq J\}$.
- $L_{\mathcal S}=\sum_{I\in\mathcal S}\mathbb E_I$, with $\mathbb E_If=\langle f\rangle_I\mathbf 1_I$, acts coordinatewise. All families are finite; uniform bounds pass to infinite families by monotone convergence of the bilinear form.
- $\mathrm{Re}X:=\frac12(X+X^*)$. $A\le B$ is the order of Hermitian matrices.
- For $x\in\mathbb C^d$: $w_x:=\langle Wx,x\rangle$ and $v_x:=\langle Vx,x\rangle$ (scalar weights).
- $N_d(Q)$ is the supremum in NOTE §2.

## Summary of results

| # | Statement | Status |
|---|---|---|
| C1 | $\|L_{\mathcal S}\|^2_{L^2(W)}=\rho(G_WG_V)$ (only $\mathcal S$-averages matter), and the analogue for every operator $\sum_k b_k\langle f,a_k\rangle$ | [proved] §1 |
| C2 | Testing reduction: $\max(\mathfrak T,\mathfrak T^*)\le\|L_{\mathcal S}\|\le K_d(\mathfrak T+\mathfrak T^*)$, testing on $\mathbf 1_Je$ only | [proved] §2, cites BCTW Thm 4.1 / Lemma 3.6 |
| C3 | The ancestor part of the testing function is always $\le 12.2\,Q$ | [proved] §2 |
| C4 | **Theorem A (equivalence).** $\sup T_{loc}\le N_d(Q)\le K_d(2\sup T_{loc}+24.4Q)$. The question is exactly the local matrix testing inequality (LT), and within (LT) only the cross terms (X) can exceed $Q^2$ | [proved] §2 |
| C5 | **Theorem B.** Under the relative-balance condition $(H_C)$, $\|L_{\mathcal S}\|\le c_{d,\eta}(1+C)^{1/2}Q$. This covers commuting $\mathcal S$-averages and $\langle W\rangle_I\langle V\rangle_I\in\mathbb R_+\mathrm{Id}$ | [proved] §3 |
| C6 | **Theorem C.** On the DPTV weight: $\|L_{\mathcal S}\|,\|L_{\mathcal S_\pm}\|\lesssim Q$, but the positive operator $R_{-+}f=\sum\langle f\rangle_{I_-}\mathbf 1_{I_+}$, with $0\le R_{-+}f\le2L_{\mathcal S}f$ for $f\ge0$, has norm $\gtrsim Q^{3/2}$ | [proved] §4, conditional on DPTV Lemma 5.1 |
| C7 | Numerics: every positive Lerner operator tested on the DPTV and TV weights grows linearly; on the DPTV weight, $\Pi$ and $R_{-+}$ show the coherent $Q^{3/2}$ mechanism | [numerical] §5 |
| C8 | Failed routes: Cauchy–Schwarz on the cross terms; the DPTV test function for $L_{\mathcal S}$; P114's splitting with two $\mathcal S$-children (the one-sided cousin remainder grows like $QN^2$ numerically) | [failed] §6 |
| M1 | (LT)/(X) with constant $CQ^2$ for general $2\times2$ weights | **open** §6 |

Main message:
- The question is equivalent to one inequality (LT) for the matrix function $\Phi_J=\sum_{I\in\mathcal S(J)}\langle V\rangle_I\mathbf 1_I$.
- Everything in (LT) is linear except the cross terms $2\,\mathrm{Re}\sum_{I'\subsetneq I}|I'|\langle\langle W\rangle_{I'}\langle V\rangle_{I'}e,\langle V\rangle_Ie\rangle$.
- The cross terms are harmless when the non-normal products $\langle W\rangle_{I'}\langle V\rangle_{I'}$ are "balanced" against $\langle V\rangle_I$. This holds on both known $Q^{3/2}$ constructions in their own sparse families. There, $L_{\mathcal S}$ is linear, proved for DPTV and numerical for TV.
- The DPTV $Q^{3/2}$ mechanism survives only in positive operators whose averaging set differs from their support, such as the sibling transfer $R_{-+}$.
- No lower bound $\gg Q$ for $L_{\mathcal S}$ was found. The main remaining gap is (X).

---

## 0. Tools (cited, with hypotheses)

- **(T1)** [elementary; DPTV Lemmas 3.1–3.2].
  - For every interval $I$: $\langle V\rangle_I^{-1}\le\langle W\rangle_I$.
  - $[W]^{dy}_{\mathbf A_2}\le Q$ iff $\langle W\rangle_I\le Q\langle V\rangle_I^{-1}$ for all $I\in\mathcal D$, iff $M_I:=\langle V\rangle_I^{1/2}\langle W\rangle_I\langle V\rangle_I^{1/2}\le Q$ for all $I\in\mathcal D$.
  - $[V]^{dy}_{\mathbf A_2}=[W]^{dy}_{\mathbf A_2}$, because $\|\langle W\rangle^{1/2}\langle V\rangle^{1/2}\|=\|\langle V\rangle^{1/2}\langle W\rangle^{1/2}\|$.
- **(T2)** [P114 Lemma 4.4, dyadic version; the proof by restricting $\mathbb E_I$ to $\varphi x$ also works for complex $x$]. $[v_x]_{A_2^{\mathcal D}}\le[V]^{dy}_{\mathbf A_2}=Q$ and $[w_x]_{A_2^{\mathcal D}}\le Q$.
- **(T3)** [P114 Lemma 4.1 and (trivA)]. For a scalar weight $v$ and $J\in\mathcal D$: $\int_JM_Jv\le4[v]_{A_2^{\mathcal D}}v(J)$, where $M_Jv(x)=\sup\{\langle v\rangle_R:x\in R\in\mathcal D(J)\}$. Hence $[v]_{A^{\mathcal D}_\infty}\le4[v]_{A_2^{\mathcal D}}$.
- **(T4)** [P114 Thm 4.2 with dimension $N=1$; Hytönen–Pérez–Rela]. If $0<\delta\le\frac1{4[v]_{A_\infty^{\mathcal D}}}$, then $\langle v^{1+\delta}\rangle_I\le2\langle v\rangle_I^{1+\delta}$ for all $I\in\mathcal D$.
- **(T5)** [Bickel–Culiuc–Treil–Wick, arXiv:1611.06667].
  - Lemma 3.6: if $T=\sum_QT_Q$ has finitely many terms, and each $T_Q$ is an integral operator with a bounded kernel supported in $Q\times Q$ and constant on $R\times R'$ for $R,R'\in\mathrm{Ch}^{r+1}Q$, then $T_{\mathbf W}f=T(\mathbf Wf)$ is well localized of radius $r$ from $L^2(\mathbf W)$ to $L^2(\mathbf V)$. This holds for any matrix measures finite on atoms.
  - Theorem 4.1: for such $T_{\mathbf W}$,
    $\|T_{\mathbf W}\|\le(C(d)^{1/2}+\frac12)(\mathfrak T_1+\mathfrak T_1^*)+(r+1)^{1/2}(\mathfrak T_2+\mathfrak T_2^*)$.
    Here (i) $\mathfrak T_1$ is the local testing constant on $\mathbf 1_Qe$, and (ii) $\mathfrak T_2$ is the testing constant on $D^{\mathbf W,r}_Q$ (functions supported on $Q$ and constant on $\mathrm{Ch}^{r+1}Q$). Starred constants refer to the adjoint with $\mathbf W\leftrightarrow\mathbf V$.
  - $C(d)\le e\,d^3(d+1)^2$ is the matrix Carleson embedding constant (their Thm 5.5 and the Remark after it).
  - Their example $T_a=\sum a_Q\mathbb E_Q$ is a band operator of radius $0$.
- **(T6)** [DPTV, arXiv:2402.06961].
  - §4 (complete construction §4.5, terminal intervals via Lemma 3.4 `l:stop`): construction of a dyadic $2\times2$ weight with $[W]^{dy}_{\mathbf A_2}\le Q$. The bound follows from the LMI (e:LMI 001) at every step, as stated at the end of their §3.3.
  - Lemma 5.1: for $\Pi f=\sum_{I\in\mathcal S_<}\langle f\rangle_I(\mathbf 1_{I_+}-\mathbf 1_{I_-})$ and $f=W^{-1}\mathbf 1_{I^0}a_{I^0}$, for all large $Q$ and small $\delta_0$: $\|\Pi f\|_{L^2(W)}\ge c_0Q^{3/2}\|f\|_{L^2(W)}$ with $c_0>0$ absolute.

---

## 1. Exact finite-dimensional formula

**Proposition 1.1** [proved]. Let $\mathcal S$ be a finite set of distinct dyadic intervals and $n=|\mathcal S|$. Define $dn\times dn$ block matrices
$$(G_W)_{IJ}=\frac{|I\cap J|}{\sqrt{|I||J|}}\langle W\rangle_{I\cap J}\quad(0\ \text{if}\ I\cap J=\emptyset),\qquad G_V\ \text{likewise with }V.$$
Then $\|L_{\mathcal S}\otimes I_d\|^2_{L^2(W)\to L^2(W)}=\rho(G_WG_V)=\lambda_{\max}(G_V^{1/2}G_WG_V^{1/2})$.

*Proof.*
1. Define $B:\mathbb C^{dn}\to L^2(I^0;\mathbb C^d)$ by $B(x_I)_I=\sum_I|I|^{-1/2}\mathbf 1_Ix_I$. Then $B^*f=(|I|^{-1/2}\int_If)_I$ and $BB^*=L_{\mathcal S}$.
2. The map $f\mapsto W^{1/2}f$ is unitary from $L^2(W)$ onto $L^2$. Hence $\|L_{\mathcal S}\|_{L^2(W)}=\|W^{1/2}BB^*W^{-1/2}\|=\|XY^*\|$, where $X=W^{1/2}B$ and $Y=W^{-1/2}B$. These are bounded because $W,V\in L^1$.
3. $\|XY^*\|^2=\|YX^*XY^*\|=\rho(YX^*XY^*)=\rho(X^*X\,Y^*Y)$. The last step uses that $AB$ and $BA$ have the same nonzero spectrum.
4. Finally $X^*X=B^*WB=G_W$, since $(B^*WB)_{IJ}=|I|^{-1/2}|J|^{-1/2}\int_{I\cap J}W$, and $Y^*Y=G_V$. ∎

**Corollary 1.2** [proved]. Let $T=\sum_{k=1}^nb_k\langle\cdot,a_k\rangle$ with scalar $a_k,b_k\in L^\infty$, acting coordinatewise. Then $\|T\|^2_{L^2(W)}=\rho(G^{(b)}_WG^{(a)}_V)$, where $G^{(b)}_W=(\int Wb_kb_l)_{k,l}$ and $G^{(a)}_V=(\int Va_ka_l)_{k,l}$. Same proof, with $B_b,B_a$ in place of $B$.

Examples:
- $\langle f\rangle_A\mathbf 1_B$: here $b=\mathbf 1_B|B|^{-1/2}$ and $a=\mathbf 1_A|B|^{1/2}|A|^{-1}$.
- The DPTV paraproduct: $b_I=\mathbf 1_{I_+}-\mathbf 1_{I_-}$ and $a_I=\mathbf 1_I/|I|$.

Remarks:
- (a) Dyadic intervals are nested or disjoint, so $\|L_{\mathcal S}\|$ depends only on $\{\langle W\rangle_I,\langle V\rangle_I\}_{I\in\mathcal S}$.
- (b) The formula is symmetric in $W\leftrightarrow V$, and it is invariant under $W\mapsto A^*WA$: $G_W$ and $G_V$ change by congruences with $I\otimes A$ and $I\otimes A^{-*}$.
- (c) For numerics we conjugate by $D=\mathrm{diag}(\langle V\rangle_I^{-1/2})$. Then every block of $DG_VD$ has norm $\le1$, using $\langle V\rangle_J\le\frac{|I|}{|J|}\langle V\rangle_I$ for $J\subset I$.

## 2. Testing reduction and the ancestor part

For $J\in\mathcal D$ and $e\in\mathbb C^d\setminus\{0\}$, using $\|V\mathbf 1_Je\|_{L^2(W)}^2=\|\mathbf 1_Je\|^2_{L^2(V)}=|J|\langle\langle V\rangle_Je,e\rangle$:
$$\mathfrak T(\mathcal S,W):=\sup_{J,e}\frac{\|L_{\mathcal S}(V\mathbf 1_Je)\|_{L^2(W)}}{\|\mathbf 1_Je\|_{L^2(V)}},\qquad\mathfrak T^*(\mathcal S,W):=\mathfrak T(\mathcal S,V).$$

**Proposition 2.1** [proved, citing T5]. For finite $\mathcal S\subset\mathcal D$:
$$\max(\mathfrak T,\mathfrak T^*)\le\|L_{\mathcal S}\|_{L^2(W)}\le K_d(\mathfrak T+\mathfrak T^*),\qquad K_d:=C(d)^{1/2}+\tfrac12+\sqrt2.$$
For $d=2$: $C(2)\le196$ and $K_2\le15.92$.

*Proof.*
1. Setup. Apply (T5) with input measure $\mathbf V=V\,dx$ and output measure $\mathbf W=W\,dx$, both finite on atoms. $T_{\mathbf V}f:=L_{\mathcal S}(Vf)$ maps $L^2(V)\to L^2(W)$. Since $f\mapsto Vf$ is unitary $L^2(V)\to L^2(W)$, we have $\|T_{\mathbf V}\|=\|L_{\mathcal S}\|_{L^2(W)}$.
2. Well localized. $L_{\mathcal S}=\sum_{I\in\mathcal S}\mathbb E_I$ has finitely many terms. Each kernel $|I|^{-1}\mathbf 1_I(x)\mathbf 1_I(y)$ is bounded, supported in $I\times I$ and constant on $I\times I$, so Lemma 3.6 applies with $r=0$. Hence $T_{\mathbf V}$ is well localized of radius $0$.
3. Adjoint. $L_{\mathcal S}$ has a real symmetric kernel, so the adjoint operator is $g\mapsto L_{\mathcal S}(Wg)$ from $L^2(W)$ to $L^2(V)$.
4. Constant $\mathfrak T_1$. Trivially $\mathfrak T_1\le\mathfrak T$.
5. Constant $\mathfrak T_2$. A function $f_Q\in D^{\mathbf V,0}_Q$ is supported in $Q$ and constant on the two children: $f_Q=\sum_{R\in\mathrm{ch}Q}\mathbf 1_Rc_R$. Then
   $\|\mathbf 1_QT_{\mathbf V}f_Q\|\le\sum_R\mathfrak T\|\mathbf 1_Rc_R\|_{L^2(V)}\le\sqrt2\,\mathfrak T\|f_Q\|_{L^2(V)}$,
   since the two pieces are orthogonal in $L^2(V)$. So $\mathfrak T_2\le\sqrt2\,\mathfrak T$, and likewise for the starred constants.
6. Theorem 4.1 with $r=0$ gives the upper bound. The lower bound is testing on $V\mathbf 1_Je$, and on $W\mathbf 1_Je$ for the adjoint. ∎

Splitting the testing function: $L_{\mathcal S}(V\mathbf 1_Je)=\Phi_Je+\Psi_J$, where
$$\Phi_J:=\sum_{I\in\mathcal S(J)}\langle V\rangle_I\mathbf 1_I\ \ (\text{local part}),\qquad\Psi_J:=\sum_{I\in\mathcal S,\,I\supsetneq J}\frac{|J|}{|I|}\mathbf 1_I\,u,\quad u:=\langle V\rangle_Je\ \ (\text{ancestor part}).$$

**Lemma 2.2 (ancestors are linear)** [proved]. If $[W]^{dy}_{\mathbf A_2}\le Q$, then for every $\mathcal S\subset\mathcal D$ (no sparseness needed), $J$ and $e$:
$$\|\Psi_J\|^2_{L^2(W)}\le\tfrac{102}{\ln2}\,Q^2\,|J|\langle\langle V\rangle_Je,e\rangle\ \ (\le147.2\,Q^2|J|\langle\langle V\rangle_Je,e\rangle).$$

*Proof.*
1. Reduction to a scalar weight. The ancestors $I\supsetneq J$ form a chain, and each length $2^k|J|$ ($k\ge1$) occurs at most once. Set $c_I=|J|/|I|$. Since $u$ is a fixed vector, $\|\Psi_J\|^2_W=\sum_{I,I'}c_Ic_{I'}w_u(I\cap I')$.
2. Chain sum. Using $c_{I'}\le c_I|I|/|I'|$ and $\sum_{I'\supsetneq I}|I|/|I'|\le1$:
   $\|\Psi_J\|^2_W=\sum_Ic_Iw_u(I)\big[c_I+2\sum_{I'\supsetneq I}c_{I'}\big]\le3\sum_Ic_I^2w_u(I)=3|J|^2\sum_I\langle w_u\rangle_I/|I|$.
3. A₂ step. By (T1), $\langle w_u\rangle_I=\langle\langle W\rangle_Iu,u\rangle\le Q\langle\langle V\rangle_I^{-1}u,u\rangle$.
4. Reverse doubling of $V$. Fix $x$. By (T2) and (T3), $[v_x]_{A_\infty^{\mathcal D}}\le4Q$, so (T4) applies with $\delta=1/(16Q)$. Hölder then gives
   $v_x(J)\le|J|^{\delta/(1+\delta)}(\int_Iv_x^{1+\delta})^{1/(1+\delta)}\le2t^{\delta'}v_x(I)$,
   with $t=|J|/|I|$ and $\delta'=\delta/(1+\delta)\ge1/(17Q)$.
5. As forms this says $V(J)\le2t^{\delta'}V(I)$. Operator monotonicity of inversion gives $V(I)^{-1}\le2t^{\delta'}V(J)^{-1}$, i.e. $\langle V\rangle_I^{-1}/|I|\le2t^{\delta'}\langle V\rangle_J^{-1}/|J|$.
6. Assembly. Since $\langle\langle V\rangle_J^{-1}u,u\rangle=\langle\langle V\rangle_Je,e\rangle$,
   $\|\Psi_J\|^2_W\le6Q|J|\langle\langle V\rangle_Je,e\rangle\sum_{k\ge1}2^{-k/(17Q)}$.
   The sum is at most $1/(2^{1/(17Q)}-1)\le17Q/\ln2$. ∎

Define the local testing constant
$$T_{loc}(\mathcal S,W):=\sup_{J,e}\frac{\|\Phi_Je\|_{L^2(W)}}{\|\mathbf 1_Je\|_{L^2(V)}},\quad\text{i.e. the best }T\text{ in}\quad\textstyle\frac1{|J|}\int_J\Phi_JW\Phi_J\le T^2\langle V\rangle_J\quad\text{(LT)}.$$

**Theorem A (equivalence)** [proved]. Let $\mathcal T_d(Q):=\sup\{T_{loc}(\mathcal S,W):\mathcal S\ \tfrac12\text{-sparse},\ [W]^{dy}_{\mathbf A_2}\le Q\}$. Then
$$\mathcal T_d(Q)\le N_d(Q)\le K_d\big(2\mathcal T_d(Q)+24.4\,Q\big).$$
So $\alpha^*=\limsup\log\mathcal T_2(Q)/\log Q$ whenever $\alpha^*>1$, and the question is exactly whether (LT) holds with $T\lesssim Q^{\alpha}$, $\alpha<3/2$.

*Proof.*
- Lower bound. $\Phi_Je=L_{\mathcal S(J)}(V\mathbf 1_Je)$ and $\mathcal S(J)$ is sparse, so $T_{loc}(\mathcal S,W)\le\sup_J\|L_{\mathcal S(J)}\|\le N_d(Q)$.
- Upper bound. Proposition 2.1 and Lemma 2.2 give $\mathfrak T\le T_{loc}(\mathcal S,W)+12.2Q$, and the same for $V$, which has the same characteristic by (T1). ∎

**Expansion of (LT).** For $e\in\mathbb C^d$:
$$\|\Phi_Je\|^2_W=\underbrace{\sum_{I\in\mathcal S(J)}|I|\langle M_I\langle V\rangle_I^{1/2}e,\langle V\rangle_I^{1/2}e\rangle}_{\text{diagonal}}+\underbrace{2\,\mathrm{Re}\sum_{I'\subsetneq I\in\mathcal S(J)}|I'|\langle\langle W\rangle_{I'}\langle V\rangle_{I'}e,\langle V\rangle_Ie\rangle}_{\text{cross terms (X)}}.\tag{2.1}$$

**Lemma 2.3** [proved]. If $\mathcal S$ is $\eta$-sparse, the diagonal part is at most $4\eta^{-1}Q^2|J|\langle\langle V\rangle_Je,e\rangle$.

*Proof.*
1. $M_I\le Q$ (T1), so the diagonal is at most $Q\sum_{I\in\mathcal S(J)}v_e(I)$.
2. Let $E_I$ be the sparse sets. Then $v_e(I)\le\eta^{-1}\langle v_e\rangle_I|E_I|\le\eta^{-1}\int_{E_I}M_Jv_e$.
3. Therefore $\sum_{I\in\mathcal S(J)}v_e(I)\le\eta^{-1}\int_JM_Jv_e\le4\eta^{-1}Q\,v_e(J)$, by (T3) and (T2). ∎

So the whole question is whether the cross terms (X) are $\lesssim Q^{2\alpha}|J|\langle\langle V\rangle_Je,e\rangle$ with $\alpha<3/2$. By Cauchy–Schwarz they are $\lesssim Q^3$ (§6), which is the known $3/2$ bound.

## 3. Linear bound under relative balance

**Condition $(H_C)$.** For all $I'\subsetneq I$ in $\mathcal S$:
$$\mathrm{Re}\big(\langle V\rangle_I\langle W\rangle_{I'}\langle V\rangle_{I'}\big)\le CQ\langle V\rangle_I\quad\text{and}\quad\mathrm{Re}\big(\langle W\rangle_I\langle V\rangle_{I'}\langle W\rangle_{I'}\big)\le CQ\langle W\rangle_I.$$

**Theorem B** [proved]. Let $\mathcal S$ be $\eta$-sparse, $[W]^{dy}_{\mathbf A_2}\le Q$, and assume $(H_C)$. Then
$$T_{loc}(\mathcal S,W)^2,\ T_{loc}(\mathcal S,V)^2\le4\eta^{-1}\big(1+2C(\eta^{-1}-1)\big)Q^2,$$
$$\|L_{\mathcal S}\|_{L^2(W)}\le K_d\Big(4\big(\eta^{-1}(1+2C(\eta^{-1}-1))\big)^{1/2}+24.4\Big)Q.$$
For $\eta=\frac12$, $C=1$, $d=2$ this gives $\|L_{\mathcal S}\|\le545\,Q$.

*Proof.*
1. A cross term in (2.1) equals $|I'|\langle\mathrm{Re}(\langle V\rangle_I\langle W\rangle_{I'}\langle V\rangle_{I'})e,e\rangle\le CQ|I'|\langle\langle V\rangle_Ie,e\rangle$.
2. Summing over $I'\in\mathcal S(I)\setminus\{I\}$, using $\sum_{I'\in\mathcal S(I)}|I'|\le\eta^{-1}|I|$, bounds the cross terms by $2CQ(\eta^{-1}-1)\sum_{I\in\mathcal S(J)}v_e(I)$.
3. Proceed as in Lemma 2.3. The dual statement is identical with $W\leftrightarrow V$.
4. Conclude with Theorem A, i.e. Proposition 2.1 and Lemma 2.2. ∎

**Corollary 3.1 (commuting averages)** [proved]. If the matrices $\{\langle W\rangle_I,\langle V\rangle_I:I\in\mathcal S\}$ pairwise commute, then $(H_1)$ holds and $\|L_{\mathcal S}\|\le c_{d,\eta}Q$.

*Proof.* Diagonalize all of them in one orthonormal basis. Then $\langle V\rangle_I\langle W\rangle_{I'}\langle V\rangle_{I'}=\mathrm{diag}(v_j(I)\,w_j(I')v_j(I'))$, and $w_j(I')v_j(I')\le\|M_{I'}\|\le Q$. ∎

The testing interval $J$ need not be in $\mathcal S$, and $\langle V\rangle_J$ need not commute with the rest: only the scalar inequality of Lemma 2.3 is used for $J$.

**Corollary 3.2 (balanced averages)** [proved]. If $\langle W\rangle_I\langle V\rangle_I=\lambda_I\mathrm{Id}$ for every $I\in\mathcal S$, then $(H_1)$ holds and $\|L_{\mathcal S}\|\le c_{d,\eta}Q$.

*Proof.* Here $\lambda_I\le Q$ by (T1). The product $\langle V\rangle_I\langle W\rangle_{I'}\langle V\rangle_{I'}=\lambda_{I'}\langle V\rangle_I$, and also $\langle V\rangle_{I'}\langle W\rangle_{I'}=\lambda_{I'}\mathrm{Id}$. ∎

**Corollary 3.3 (DPTV families)** [proved]. Let $W$ be the DPTV weight (T6), truncated after any number of generations. Let $\mathcal S$ be its stopping family and $\mathcal S_\pm=\{I_\pm:I\in\mathcal S_<\}$ the rotation children. Then $\|L_{\mathcal F}\|_{L^2(W)}\le C_0Q$ for $\mathcal F\in\{\mathcal S,\mathcal S_+,\mathcal S_-,\mathcal S\cup\mathcal S_+\cup\mathcal S_-\}$, with $C_0$ absolute.

*Proof.*
1. Balance. By DPTV §4.5 (s:stopping int): $\langle W\rangle_I\langle V\rangle_I=Q\,\mathrm{Id}$ on $\mathcal S$, since $\alpha_n\beta_n^\#=\alpha_n^\#\beta_n=Q$ in a common eigenbasis. On $I_\pm$ the product is $s_nQ\,\mathrm{Id}$, since $\widetilde\alpha_n\widetilde\beta^\#_n=\widetilde\alpha^\#_n\widetilde\beta_n=s_nQ$ in the common eigenbasis $a_{I_\pm},b_{I_\pm}$ (DPTV (e:Ave W), (e:wt alpha beta 02), and the definition of $s_n$ after (e:wt alpha to alpha)).
   - In the last generation $\mathcal S_N$ the weight is completed by Lemma 3.4, so $W$ is constant on $I_\pm$ and $\langle W\rangle_{I_\pm}\langle V\rangle_{I_\pm}=\mathrm{Id}$.
2. Sparseness.
   - $\mathcal S$ is $\frac12$-sparse with $E_I=I_{+-}\cup I_{--}$, the two terminal intervals.
   - $\mathcal S_\pm$ is $\frac12$-sparse with $E_{I_\pm}=I_{\pm-}$.
   - The union is $\frac14$-sparse: give $I_\pm$ the left half of $I_{\pm-}$, and give $I$ the two right halves.
   - For $I\in\mathcal S_N$, use the corresponding halves of $I_\pm$ themselves.
3. Apply Corollary 3.2. ∎

This proves rigorously what the numerics of §5 show: on the DPTV weight, the Lerner operators of the natural families are linear.

## 4. Positive non-Lerner operators can reach $Q^{3/2}$ (DPTV weight)

**Lemma 4.1** [proved]. Let $R_{-+}f:=\sum_{I\in\mathcal S_<}\langle f\rangle_{I_-}\mathbf 1_{I_+}$ and $R_{+-}f:=\sum_{I\in\mathcal S_<}\langle f\rangle_{I_+}\mathbf 1_{I_-}$. Then
$$\Pi=\tfrac12\big(L_{\mathcal S_+}-L_{\mathcal S_-}+R_{-+}-R_{+-}\big).$$

*Proof.* Insert $\langle f\rangle_I=\frac12(\langle f\rangle_{I_+}+\langle f\rangle_{I_-})$ into $\langle f\rangle_I(\mathbf 1_{I_+}-\mathbf 1_{I_-})$. ∎

Remarks:
- Any linear combination of Lerner operators $L_{\mathcal F}$ is self-adjoint in $L^2$, while $\Pi$ is not. So sibling transfer terms are unavoidable in such a decomposition.

**Theorem C** [proved, conditional on (T6) DPTV Lemma 5.1]. For all large $Q$, the DPTV weight ($[W]^{dy}_{\mathbf A_2}\le Q$, $2\times2$, truncated after finitely many generations) has the following properties:
- (a) $\|L_{\mathcal S}\|,\|L_{\mathcal S_\pm}\|\le C_0Q$ (Corollary 3.3).
- (b) $\|R_{-+}\|_{L^2(W)}=\|R_{+-}\|_{L^2(W)}\ge\frac{c_0}2Q^{3/2}$ for large $Q$.
- (c) For scalar $f\ge0$: $0\le R_{-+}f\le2L_{\mathcal S}f$, so for every scalar weight $w$, $\|R_{-+}\|_{L^2(w)}\le2\|L_{\mathcal S}\|_{L^2(w)}\lesssim[w]_{A_2}$.

*Proof.*
1. Part (b), lower bound. By Lemma 4.1, $2\|\Pi\|\le\|L_{\mathcal S_+}\|+\|L_{\mathcal S_-}\|+\|R_{-+}\|+\|R_{+-}\|$. With (T6) and Corollary 3.3, $\|R_{-+}\|+\|R_{+-}\|\ge2c_0Q^{3/2}-2C_0Q$.
2. Part (b), equality of the two norms.
   - Let $U$ be the reflection fixing $a_{I^0}$ and reversing $b_{I^0}$. It maps the angle tree $\varphi\mapsto-\varphi$ and exchanges the $\pm$ rotations at every node.
   - Let $\sigma$ be the measure-preserving involution of $I^0$ that, at every $I\in\mathcal S$, swaps the halves $I_+$ and $I_-$ by translation, applied recursively.
   - $\sigma$ maps $\mathcal S\to\mathcal S$ and $I_\pm\to(\sigma I)_\mp$, and $W\circ\sigma=UWU$. The terminal completions of Lemma 3.4 are canonical, so they commute with unitary conjugation, and $\sigma$ preserves left/right inside terminal intervals.
   - Hence $C_\sigma R_{-+}C_\sigma^{-1}=R_{+-}$ with $C_\sigma f=f\circ\sigma$, and $\|T\|_{L^2(UWU)}=\|T\|_{L^2(W)}$.
3. Part (c): $\langle f\rangle_{I_-}\le2\langle f\rangle_I$ and $\mathbf 1_{I_+}\le\mathbf 1_I$. ∎

Consequences:
- **Forbidden route.** Pointwise domination by a Lerner operator does not transfer matrix-weighted bounds: the loss can be $\gtrsim Q^{1/2}$. This is in line with the suspicion of BCTW (§2.1.1, after the example $T_a$: "it is not clear that the weighted estimates of $T_{|a|}$ imply the corresponding estimates for $T_a$ (we suspect that this is not true)"). Our example is of the same type, but with a sibling-transfer operator in place of $T_a$. Any proof of $\|L_{\mathcal S}\|\lesssim Q^{\alpha}$, $\alpha<3/2$, must use that each averaging set equals its support set ($A_k=B_k$).
- A lower-bound construction for $L_{\mathcal S}$ cannot use families on which the weight is balanced (Corollary 3.2).
- Numerically (§5), the DPTV mechanism appears in $R_{\mp\pm}$ and $\Pi$ with the same $N^2$ growth rate.

## 5. Numerics [numerical]

All computations use the exact formula of Proposition 1.1 / Corollary 1.2. They are single-threaded, run in under 1 minute each, and the code is in `code_A/`.
- `tv_weight.py`: Treil–Volberg weight. The averages are exact for the infinite weight via self-similarity, and blocks are conditioned by $D_I=T_Q^{k(I)}$.
- `dptv.py`: dense, DPTV weight, all operators.
- `dptv_fast.py`, `dptv_tree.py`: Lanczos in the $G_V$ inner product, with $O(|\mathcal S|)$ tree matrix–vector products. Checked against the dense code to relative error $10^{-14}$.

**5.1 Treil–Volberg weight.** Families inside $\{I^k,\ I^k_-,\ I^k_{-\pm}\}$, $0\le k<K$:
- `c`: chain;
- `cm`: chain $\cup\{I^k_-\}$;
- `cmq`: chain $\cup\{I^k_-\}\cup\{I^k_{-\pm}\}$;
- `mq`: $\{I^k_-,I^k_{-\pm}\}$.

$[W]^{dy}$ is the computed exact characteristic (between $1.41Q$ and $1.76Q$). Values of $\|L\|/[W]^{dy}$:

| $Q$ | $[W]^{dy}$ | $K$ | c | cm | cmq | mq |
|---|---|---|---|---|---|---|
| 4 | 7.02 | 25 | 2.201 | 2.516 | 2.581 | 0.441 |
| 8 | 12.62 | 45 | 1.971 | 2.169 | 2.202 | 0.293 |
| 16 | 23.85 | 85 | 1.807 | 1.916 | 1.935 | 0.196 |
| 32 | 46.33 | 165 | 1.713 | 1.769 | 1.780 | 0.133 |
| 64 | 91.29 | 325 | 1.664 | 1.693 | 1.698 | – |
| 128 | 181.22 | 645 | 1.640 | 1.654 | 1.657 | – |

At fixed $K/Q$ the ratio decreases in $Q$. Convergence in $K$ is slow, because Hardy-type extremals need $\gg Q$ generations, but the values do converge. Chain `c` at $Q=8$: 1.971, 2.262, 2.306, 2.321 for $K=45,165,325,645$, limit ≈ 2.33. Extrapolated $K\to\infty$ limits are ≈ 2.33, ≈ 2.19, ≈ 2.1 for $Q=8,16,32$ (`cmq`: 2.50, 2.24, 2.10 at $K=20Q$). Full output is in `code_A/RESULTS.md`. For the chain, the limit is finite by P114 Lemma 5.7. Conclusion: linear growth on the TV weight for all these families, whereas TV's $\widetilde L_{\mathcal E,W}$ on the same weight is $\ge cQ^{3/2}$. Sanity check, a direct computation from the self-similar averages [proved]: for $f=\mathbf 1_{I^0}e_1$, $\|\widetilde L_{\mathcal E,W}f\|^2_W/\|f\|_W^2=|\langle V\rangle_{I^0}\langle W\rangle_{I^0}e_1|^2=\frac{(Q+1)^2}4|\langle V\rangle_{I^0}e_1|^2\ge\frac{Q^3}{16}$ for large $Q$, using $(\langle V\rangle_{I^0})_{21}=\frac{\sqrt Q}{2(1-1/(2c_Q))}$.

**5.2 DPTV weight, depth sweep.**
- Parameters: $Q=10^6$, so $(r/2)^N\approx1$ for $N\le16$; $E_0=1$; $q=0.45$, the largest $q$ keeping terminal intervals admissible ($2s_n-1/r\ge1$). DPTV's $q=0.1$ gives the same picture with a 20× smaller $q^2$-effect.
- Entries are $\|T\|^2/(QN)$, with the slope $\Delta(\|T\|^2/Q)/\Delta N$ in parentheses.

| $N$ | $L_{\mathcal S}$ | $L_{\mathcal S_+}$ | $R_{-+}$ | $\Pi$ |
|---|---|---|---|---|
| 4 | 2.985 (3.15) | 1.350 (1.08) | 3.172 (3.53) | 2.142 (2.31) |
| 8 | 3.302 (3.72) | 1.191 (1.02) | 4.012 (5.27) | 2.849 (3.97) |
| 12 | 3.490 (3.90) | 1.125 (0.99) | 4.840 (6.90) | 3.632 (5.61) |
| 16 | 3.610 (3.99) | 1.088 (0.97) | 5.662 (8.54) | 4.431 (7.24) |

With commuting averages ($q=0$), $L_{\mathcal S}$ has slope exactly $\to3.000$.

Interpretation. $\|T\|^2\approx aQN$ (slope converging) is the linear mechanism: it saturates at $N\sim Q$ to $\|T\|\sim Q$. A slope growing by $\approx2q^2=0.405$ per generation means $\|T\|^2\approx q^2QN^2$, the coherent mechanism, giving $\|T\|\sim qQ^{3/2}$ at $N\sim Q$.
- $\Pi$ and $R_{-+}$ follow the coherent mechanism, with slope increments 0.817 per 2 generations.
- $L_{\mathcal S}$ follows the linear one: the increments of its slope decay geometrically (0.37, 0.19, 0.11, 0.07, 0.05, 0.04), with limit $\approx4.1$.
- $L_{\mathcal S_+}$ also follows the linear one.
- The DPTV test function $W^{-1}\mathbf 1_{I^0}e$ gives the flat value $\|L_{\mathcal S}f\|^2/(QN\|f\|^2)\approx2.49$.

This is consistent with Theorem C. Numerics are evidence only.

## 6. Failed routes and the missing lemma

**[failed] Cauchy–Schwarz on (X).**
- In the $\langle W\rangle_{I'}$-inner product, $|\langle\langle W\rangle_{I'}\langle V\rangle_{I'}e,\langle V\rangle_Ie\rangle|\le(Q\langle\langle V\rangle_{I'}e,e\rangle)^{1/2}\langle\langle W\rangle_{I'}\langle V\rangle_Ie,\langle V\rangle_Ie\rangle^{1/2}$.
- Summing over $I'\in\mathcal S(I)$ with Lemma 2.3 for $V$ and for $W$ gives $\lesssim Q^2|I|\langle\langle V\rangle_Ie,e\rangle$ per $I$, hence $Q^3$ overall: the $3/2$ bound.
- The loss is one $A_\infty$ factor, the same as in BW/IKP/P114 Lemma 5.6.
- Bounding instead through $\|\langle V\rangle_{I'}^{-1/2}\langle V\rangle_I^{1/2}\|\le(Q|I|/|I'|)^{1/2}$ is worse.

**[failed] DPTV test function for $L_{\mathcal S}$.** On $\mathcal S$-intervals, $\langle W\rangle_J\langle V\rangle_J=Q\,\mathrm{Id}$, so (2.1) with $f=W^{-1}\mathbf 1_{I^0}e$ only sees $Q\,\mathrm{Id}$ and gives $\|L_{\mathcal S}f\|^2\approx2.5QN\|f\|^2$. The off-diagonal DPTV gain $\asymp qQ\sqrt{E_J}$ lives in $\langle W\hat h_J\rangle_J\langle V\rangle_J$, and in $\langle W\rangle_{J_+}\langle V\rangle_{J_-}$, which belong to the sibling operators $R_{\mp\pm}$ (Lemma 4.1).

**[failed] P114's splitting for two $\mathcal S$-children.** Let $\widehat Q_1,\widehat Q_2$ be the $\mathcal S$-children of $I$ (on the DPTV family, $I_{-+},I_{++}$, each of size $|I|/4$), $\widehat Q_I=\widehat Q_1\cup\widehat Q_2$ and $E_I=I\setminus\widehat Q_I$. Then
$$L_{\mathcal S}f=\sum_I\big[\langle f\rangle_I\mathbf 1_{E_I}+\tfrac{|E_I|}{|I|}\langle f\rangle_{E_I}\mathbf 1_{\widehat Q_I}\big]+\tfrac14L_{\mathcal S_<}f+\tfrac14(R_c+R_c^{\rm rev})f,$$
with $R_cf=\sum_I\langle f\rangle_{I_{++}}\mathbf 1_{I_{-+}}$ and $R^{\rm rev}_c$ the reverse transfer.
- The bracket is P114's pair of "square-function" terms.
  - The first term $\sum_I\langle f\rangle_I\mathbf 1_{E_I}$ has norm $\le(8C(d))^{1/2}Q$. Its square is $\le Q\sum_I|I||\langle V\rangle_I^{-1/2}\langle Vh\rangle_I|^2$ with $f=Vh$, and BCTW Thm 5.5 applies with Carleson constant $\sum_{I\in\mathcal S(J)}|I|\langle V\rangle_I\le8Q\,V(J)$ (Lemma 2.3).
  - For the second term P114 use positivity of the scalar majorant. I did not check it for the matrix operator.
- $\frac14L_{\mathcal S_<}$ is absorbed as in P114 Lemma 5.7. For the absorption, note that $\sum_Ic_I\mathbb E_I$ with $c_I\in[0,\frac12]$ is a convex combination of the operators $\frac12L_{\mathcal S'}$, $\mathcal S'\subset\mathcal S$, so its norm is at most $\frac12N_d(Q)$.
- The remainder is a cousin transfer.
  - [numerical] $R_c$ alone has the coherent growth on the DPTV weight: $\|R_c\|^2/(QN)$ = 4.12, 6.32, 8.23, 10.00, 11.71, 13.39, 15.06 for $N=2,4,\dots,14$, with slope increments $\approx1.62$ per generation, i.e. $\|R_c\|^2\approx0.8\,QN^2$.
  - Only the symmetric sum enters: $R_c+R^{\rm rev}_c=2\sum_I\mathbb E_{\widehat Q_I}-L_{\mathcal S_<}$, a Lerner-type operator over the non-dyadic sets $\widehat Q_I$. If the second bracket term is $\lesssim Q$, this sum is $\lesssim Q$ on the DPTV weight, by Corollary 3.3 and the identity.
- So the splitting reduces the question to the same kind of question for averages over unions of children. Estimating the remainder by the triangle inequality (one-sided transfers) cannot give $\alpha<3/2$. This is why P114 Lemma 5.7 stops at simple families.

**Missing lemma (M1)** [open]. For every $\frac12$-sparse $\mathcal S$, every $2\times2$ weight with $[W]^{dy}_{\mathbf A_2}\le Q$, every $J\in\mathcal D$ and $e\in\mathbb C^2$:
$$\mathrm{Re}\sum_{I'\subsetneq I\in\mathcal S(J)}|I'|\,\big\langle\langle W\rangle_{I'}\langle V\rangle_{I'}e,\ \langle V\rangle_Ie\big\rangle\ \le\ CQ^{2}\,|J|\,\langle\langle V\rangle_Je,e\rangle.\tag{X}$$
By Theorem A, (X) for $W$ and for $V$ is equivalent to $N_2(Q)\lesssim Q$. With $Q^{2\alpha}$ in place of $Q^2$ it is equivalent to $N_2(Q)\lesssim Q^{\alpha}$.

Evidence for (X):
- It holds under $(H_C)$ (Theorem B), and in particular for commuting and for balanced averages.
- It holds for simple families (P114 Lemma 5.7 together with Theorem A).
- Numerically it holds for every family tested on both known extremal weights (§5).

Evidence against / what a counterexample needs:
- The products $P_{I'}=\langle W\rangle_{I'}\langle V\rangle_{I'}$ must be strongly non-normal on a large part of $\mathcal S$: $M_{I'}$ has eigenvalues spread over $[1,Q]$, and the eigenvectors are misaligned with $\langle V\rangle_I$. Then $\|P_{I'}\|$ can be $\asymp Q\sqrt{E_{I'}}$.
- The misalignment must be coherent over $\sim Q$ generations, as in DPTV, but with more than one $\mathcal S$-child per interval, since Lemma 5.7 excludes chains.
- The TV weight has non-normal products, but only along a chain. DPTV has branching, but balanced products.
- No known construction has both. Theorem C shows that both features together do produce $Q^{3/2}$ for positive operators of sibling type.

Suggested next steps:
1. Optimize $\mathcal S$-averages directly. Proposition 1.1 makes $\|L_{\mathcal S}\|$ a function of finitely many PSD matrices subject to the LMIs $\langle V\rangle^{-1}\le\langle W\rangle\le Q\langle V\rangle^{-1}$ and to martingale consistency on the full tree (DPTV Lemma 3.4 gives realizability). Search a self-similar two-child ansatz with unbalanced products.
2. Try to prove (X) by a stopping time on the angle between $\langle V\rangle_{I'}$ and $\langle V\rangle_I$ (relative condition number $\|\langle V\rangle_{I'}^{-1/2}\langle V\rangle_I\langle V\rangle_{I'}^{-1/2}\|$). On stopping intervals where $(H_C)$ fails, use the $\mathbf A_2$ LMI to show that $\langle V\rangle$ must lose mass in the misaligned direction, as in TV's eccentricity bookkeeping.

## Post-audit fixes (applied by the coordinator, 2026-12-07 03:04 PT; from `audit_hostile.md`; the main conclusions are unaffected)
- **Theorem C(b), symmetry.** ‖R_{−+}‖ = ‖R_{+−}‖ is false over DPTV's 𝒮_< (generations 1..N; e.g. 18.16 vs 8.69 at Q = 50). Define
  𝒮′_< := ⋃_{0<n<N} 𝒮_n (generations whose halves are rotation children) and take Π, R_{∓±}, 𝒮_± over 𝒮′_<, with σ swapping halves only at
  generations < N; then the symmetry proof is correct and ‖Π_{𝒮′_<}‖ ≥ ‖Π_{𝒮_<}‖ − √Q, so each ‖R_{∓±}‖_{𝒮′_<} ≥ c₀Q^{3/2} − C₀Q − √Q ≥ (c₀/2)Q^{3/2}
  for large Q. Over 𝒮_< itself both norms are ≥ c₀Q^{3/2} − C₀Q − 3√Q but not equal. (Alternative: state max(‖R_{−+}‖, ‖R_{+−}‖) ≥ c₀Q^{3/2} − C₀Q.)
- **Theorem C, truncation.** Read "truncated after finitely many generations" as "truncated after the (finite, but ≳ Q) number of generations
  used in DPTV Lemma 5.1"; part (a) holds for every truncation, part (b) only for DPTV's.
- **Notation / numerics.** DPTV define 𝒮_< = 𝒮 ∖ {I⁰} = ⋃_{n>0} 𝒮_n; `code_A` uses generations 0..N−1 (where the symmetry does hold). Lemma 4.1 holds
  for any index set.
- **Theorem C(c).** R ≤ 2L_S holds in the kernel (entrywise, positivity-preserving) sense, the sense relevant for |Rf| ≤ 2L_S|f|.
- **Recommended strengthening of Theorem B (hostile only).** On the DPTV weight every dyadic interval is balanced, so every sparse family on it is
  ≲ Q (implicit in DPTV).

