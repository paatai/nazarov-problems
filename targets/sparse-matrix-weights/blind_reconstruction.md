# Blind reconstruction — positive sparse operators with 2×2 matrix weights

Curated by Paata Ivanisvili

- **Level: 1** (only the hypotheses and the claimed conclusions were given; no key lemmas).
- **Blindness.** Sources read: `targets/ROLES.md`, `problems/N031-*/problem.tex`, `catalog/papers/P114.md`,
  `data/src/P114/main.tex` (§§4–6), and the literature: Domelevo–Petermichl–Treil–Volberg, arXiv:2402.06961 (cited
  below as [DPTV]); Bickel–Culiuc–Treil–Wick, *Two weight estimates with matrix measures for well localized
  operators*, Trans. Amer. Math. Soc. 371 (2019), arXiv:1611.06667 (cited as [BCTW]). Nothing else in the target
  folder, and no state/progress file or version-control history about this target, was opened.
- Status of this file: complete proofs of both claims (Claim 2 under the only meaningful reading of the operator
  $R$, see §3.0), constants tracked; numerics in §4 are evidence only.

---------------------------------------------------------------------------------------------------------------------

## 1. Setting and notation

$\mathcal D$ = dyadic subintervals of $[0,1)$. $\mathcal S\subset\mathcal D$ is ½-sparse: each $I\in\mathcal S$ contains
$E_I$, $|E_I|\ge\frac12|I|$, the $E_I$ pairwise disjoint. $L_{\mathcal S}f=\sum_{I\in\mathcal S}\langle f\rangle_I\mathbf 1_I$,
acting coordinatewise on $\mathbb C^2$-valued $f$. $W$ is a $2\times2$ matrix weight, $V=W^{-1}$, both locally integrable,
$Q:=[W]_{\mathbf A_2}=\sup_{I\in\mathcal D}\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|^2\ (\ge1)$.
Abbreviations: $W_I:=\langle W\rangle_I$, $V_I:=\langle V\rangle_I$; for $J\in\mathcal D$, $\mathcal S(J):=\{I\in\mathcal S:I\subseteq J\}$.
For a matrix $X$, $\operatorname{Re}X=(X+X^*)/2$, and $\operatorname{Re}\langle Xe,e\rangle=\langle(\operatorname{Re}X)e,e\rangle$.

**Facts used throughout.**

* (A2) For $I\in\mathcal D$: $V_I^{1/2}W_IV_I^{1/2}\le Q\,\mathrm{Id}$, equivalently $W_I\le QV_I^{-1}$, equivalently
  $V_I\le QW_I^{-1}$ ([DPTV, Lemmas 3.1–3.2]); hence $V_IW_IV_I\le QV_I$ and $W_IV_IW_I\le QW_I$. Also
  $[V]_{\mathbf A_2}=[W]_{\mathbf A_2}$ (the norm of an operator equals that of its adjoint).
* Norm identity. For $h\in L^2(W)$ put $f=Wh$; then $\|f\|_{L^2(V)}=\|h\|_{L^2(W)}$, so
  $$\|L_{\mathcal S}\otimes I_2\|_{L^2(W)\to L^2(W)}=\sup_{f\ne0}\frac{\|L_{\mathcal S}(Vf)\|_{L^2(W)}}{\|f\|_{L^2(V)}} .\tag{1.1}$$

**Lemma 1.1 (scalar weights from a matrix weight).** For $e\in\mathbb C^2\setminus\{0\}$ let $v_e:=\langle Ve,e\rangle$,
$w_e:=\langle We,e\rangle$. Then $[v_e]_{A_2^{\mathcal D}}\le Q$ and $[w_e]_{A_2^{\mathcal D}}\le Q$.

*Proof.* For every $y\in\mathbb C^2$ and a.e. $x$: $|\langle e,y\rangle|^2=|\langle V^{1/2}e,V^{-1/2}y\rangle|^2\le v_e(x)\langle W(x)y,y\rangle$.
Hence $\langle v_e^{-1}\rangle_I\le\langle W_Iy,y\rangle/|\langle e,y\rangle|^2$; with $y=W_I^{-1}e$ this gives
$\langle v_e^{-1}\rangle_I\le 1/\langle W_I^{-1}e,e\rangle$. By (A2), $\langle V_Ie,e\rangle\le Q\langle W_I^{-1}e,e\rangle$, so
$\langle v_e\rangle_I\langle v_e^{-1}\rangle_I\le Q$. Same for $w_e$ with $W\leftrightarrow V$. $\square$
(This is also [NPTV, Lemma 4.3], `data/src/P114/main.tex`, Lemma `l:vec-sc-A_2`.)

**Lemma 1.2 (sparse Carleson sums, scalar).** Let $v$ be a scalar weight with $[v]_{A_2^{\mathcal D}}\le Q$ and $\mathcal S$ ½-sparse.
Then for every $J\in\mathcal D$: $\sum_{I\in\mathcal S(J)}v(I)\le 8Q\,v(J)$.

*Proof.* $M_Jv(x):=\sup\{\langle v\rangle_R:R\in\mathcal D(J),x\in R\}$. Then
$\sum_{I\in\mathcal S(J)}\langle v\rangle_I|I|\le2\sum_I\langle v\rangle_I|E_I|\le2\sum_I\int_{E_I}M_Jv\le2\int_JM_Jv$.
By [NPTV, Lemma 4.1] (`main.tex`, Lemma `a2`; proof: Jensen gives $\langle v\rangle_R\le[v]_{A_2}\langle v^{1/2}\rangle_R^2$,
so $M_Jv\le[v]_{A_2}(M_Jv^{1/2})^2$, and Doob's $L^2$ inequality gives the factor 4) $\int_JM_Jv\le4Q\,v(J)$. $\square$

**Lemma 1.3.** For ½-sparse $\mathcal S$ and $I\in\mathcal S$: $\sum_{I'\in\mathcal S(I),\,I'\ne I}|I'|\le|I|$.

*Proof.* $\sum_{I'\in\mathcal S(I)}|I'|\le2\sum|E_{I'}|\le2|I|$, and the term $I'=I$ contributes $|I|$. $\square$

---------------------------------------------------------------------------------------------------------------------

## 2. Claim 1 (linear bound under the nested condition)

**Hypotheses.** $\mathcal S$ ½-sparse; $C\ge0$; for all $I,I'\in\mathcal S$ with $I'\subsetneq I$
$$\operatorname{Re}\big(V_I\,W_{I'}\,V_{I'}\big)\le CQ\,V_I,\tag{C}$$
$$\operatorname{Re}\big(W_I\,V_{I'}\,W_{I'}\big)\le CQ\,W_I.\tag{C*}$$
(For $I'=I$ these hold with $C=1$ by (A2), so including $I'=I$ changes nothing.)

**Theorem 2.1.** Under (C), (C*): $\|L_{\mathcal S}\otimes I_2\|_{L^2(W)\to L^2(W)}\le 5\,(2\sqrt{72e}+3)\,\sqrt{1+C}\;Q\le155\sqrt{1+C}\,Q$.
In particular the claimed bound $C'(1+C)Q$ holds with $C'=155$.

### 2.1 Cited theorem ([BCTW]) with its hypotheses

Setting of [BCTW, §1]: an atomic filtered measure space; here $\mathcal X=[0,1)$ with Lebesgue measure and the dyadic
filtration (for ranks $n\le0$ the only atom is $[0,1)$; [BCTW, Example 1.2] allows atoms of several ranks). Matrix
measures $\mathbf W,\mathbf V$ finite on atoms. For an operator $T$ with scalar kernel, $T_{\mathbf W}f:=T(\mathbf Wf)$
acting formally $L^2(\mathbf W)\to L^2(\mathbf V)$; $T^*_{\mathbf V}g:=T^*(\mathbf Vg)$ is the formal adjoint.
Weighted expectations $\mathbb E^{\mathbf W}_Qf=\mathbf W(Q)^{-1}(\int_Qd\mathbf Wf)\mathbf 1_Q$, weighted differences
$\Delta^{\mathbf W}_Q=\sum_{R\in\operatorname{Ch}Q}\mathbb E^{\mathbf W}_R-\mathbb E^{\mathbf W}_Q$ [BCTW, (3.1)–(3.2)];
$D^{\mathbf W,r}_Q=\{\sum_{R\in\operatorname{Ch}^rQ}\Delta^{\mathbf W}_Rf:f\in\mathcal L\}$, $\mathcal L$ = finite combinations of $\mathbf 1_Qe$.

* [BCTW, Example 2.2 and Remark 2.7]: $T_a=\sum_Qa_Q\mathbb E_Q$ (bounded) is a generalized band operator of radius $0$
  and has the structure of a generalized big Haar shift of complexity $0$ (blocks $\mathbb E_Q$, kernel
  $|Q|^{-1}\mathbf 1_{Q\times Q}$, constant on products of children).
* [BCTW, Lemma 3.6]: if $T$ has the structure of a generalized big Haar shift of complexity $r$ **with finitely many
  terms** and bounded block kernels, then for any matrix measures $\mathbf W,\mathbf V$ the operator $T_{\mathbf W}$ is
  **well localized of radius $r$** (Definition 3.4).
* [BCTW, Theorem 4.1]: let $T_{\mathbf W}$ be well localized of radius $r$. If for all $Q\in\mathcal D$, $e\in\mathbb F^d$:
  (i) $\|\mathbf 1_QT_{\mathbf W}\mathbf 1_Qe\|_{L^2(\mathbf V)}\le\mathfrak T_1\|\mathbf 1_Qe\|_{L^2(\mathbf W)}$;
  (ii) $\|\mathbf 1_QT_{\mathbf W}f_Q\|_{L^2(\mathbf V)}\le\mathfrak T_2\|f_Q\|_{L^2(\mathbf W)}$ for all $f_Q\in D^{\mathbf W,r}_Q$;
  and the dual conditions (same for $T^*_{\mathbf V}$ with $\mathbf W\leftrightarrow\mathbf V$, constants $\mathfrak T_1^*,\mathfrak T_2^*$),
  then
  $$\|T_{\mathbf W}\|_{L^2(\mathbf W)\to L^2(\mathbf V)}\le\big(C(d)^{1/2}+\tfrac12\big)(\mathfrak T_1+\mathfrak T_1^*)+(r+1)^{1/2}(\mathfrak T_2+\mathfrak T_2^*),$$
  where $C(d)$ is the constant of the matrix weighted Carleson embedding theorem [BCTW, Theorem 5.5] (Culiuc–Treil),
  and [BCTW, Remark after Theorem 5.5] $C(d)=e\,d^3(d+1)^2$; for $d=2$, $C(2)=72e$.
  No $\mathbf A_2$ hypothesis is needed in Theorem 4.1.

**Application.** Take $\mathcal S$ finite first, $T=L_{\mathcal S}$ (real symmetric kernel, so $T^*=T$),
$\mathbf W:=V\,dx$ (domain measure), $\mathbf V:=W\,dx$ (target measure). Then $T_{\mathbf W}f=L_{\mathcal S}(Vf)$,
$T^*_{\mathbf V}g=L_{\mathcal S}(Wg)$, and by (1.1) $\|T_{\mathbf W}\|_{L^2(\mathbf W)\to L^2(\mathbf V)}=\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}$.
With $r=0$: $\mathbb E^{\mathbf W}_Qf=V_Q^{-1}\langle Vf\rangle_Q\mathbf 1_Q$, and $f_Q=\Delta^{\mathbf W}_Qf$ is
**supported on $Q$, constant on $Q_\pm$, and $\int_QVf_Q=0$** (direct check: $\int_QV\Delta^{\mathbf W}_Qf=\int_{Q_+}Vf+\int_{Q_-}Vf-\int_QVf=0$).

### 2.2 The testing constants

Define the *local testing constant*
$$\mathfrak T_{\rm loc}:=\sup_{J\in\mathcal D,\ e\ne0}\frac{\|F_Je\|_{L^2(W)}}{\|\mathbf 1_Je\|_{L^2(V)}},\qquad F_Je:=\sum_{I\in\mathcal S(J)}\mathbf 1_I\,V_Ie ,$$
and $\mathfrak T^*_{\rm loc}$ likewise with $W\leftrightarrow V$ (i.e. $F^*_Je=\sum_{I\in\mathcal S(J)}\mathbf 1_IW_Ie$, norms in $L^2(V)$, $L^2(W)$).

**Lemma 2.2.** Under (C): $\mathfrak T_{\rm loc}^2\le 8(1+2C)Q^2$. Under (C*): $(\mathfrak T^*_{\rm loc})^2\le8(1+2C)Q^2$.

*Proof.* Two intervals of $\mathcal S(J)$ are disjoint or nested, so
$$\|F_Je\|^2_{L^2(W)}=\sum_{I\in\mathcal S(J)}|I|\langle W_IV_Ie,V_Ie\rangle+2\operatorname{Re}\sum_{I\in\mathcal S(J)}\ \sum_{I'\in\mathcal S(I),I'\ne I}|I'|\langle W_{I'}V_Ie,V_{I'}e\rangle .$$
Diagonal: $\langle W_IV_Ie,V_Ie\rangle=\langle V_IW_IV_Ie,e\rangle\le Q\langle V_Ie,e\rangle$ by (A2).
Off-diagonal: $\langle W_{I'}V_Ie,V_{I'}e\rangle=\langle V_{I'}W_{I'}V_Ie,e\rangle=\overline{\langle V_IW_{I'}V_{I'}e,e\rangle}$, so its real part is
$\langle\operatorname{Re}(V_IW_{I'}V_{I'})e,e\rangle\le CQ\langle V_Ie,e\rangle$ by (C). With Lemma 1.3,
$$\|F_Je\|^2_{L^2(W)}\le(1+2C)\,Q\sum_{I\in\mathcal S(J)}|I|\langle V_Ie,e\rangle=(1+2C)\,Q\sum_{I\in\mathcal S(J)}v_e(I)\le 8(1+2C)Q^2\,v_e(J)$$
by Lemmas 1.1–1.2, and $v_e(J)=|J|\langle V_Je,e\rangle=\|\mathbf 1_Je\|^2_{L^2(V)}$. The dual statement is identical with
$W\leftrightarrow V$, using (C*) and $w_e$. $\square$

**Lemma 2.3.** $\mathfrak T_1\le\mathfrak T_{\rm loc}+Q^{1/2}$, $\mathfrak T_2\le\mathfrak T_{\rm loc}$, and the same for the starred constants.

*Proof.* (i) For $J\in\mathcal D$: $\mathbf 1_JL_{\mathcal S}(V\mathbf 1_Je)=F_Je+\lambda_JV_Je\,\mathbf 1_J$, $\lambda_J=\sum_{I\in\mathcal S,I\supsetneq J}|J|/|I|\le\sum_{m\ge1}2^{-m}=1$
(for $I\supsetneq J$, $\langle V\mathbf 1_J\rangle_I=(|J|/|I|)V_J$; for $I\cap J=\emptyset$ the term vanishes on $J$). And
$\|V_Je\mathbf 1_J\|^2_{L^2(W)}=|J|\langle V_JW_JV_Je,e\rangle\le Q\|\mathbf 1_Je\|^2_{L^2(V)}$.
(ii) Let $f_J=d_+\mathbf 1_{J_+}+d_-\mathbf 1_{J_-}$ with $\int_JVf_J=0$. For $I\supseteq J$, $\langle Vf_J\rangle_I=|I|^{-1}\int_JVf_J=0$;
for $I\subseteq J_\pm$, $\langle Vf_J\rangle_I=V_Id_\pm$; other $I$ do not meet $J$. Hence
$\mathbf 1_JL_{\mathcal S}(Vf_J)=F_{J_+}d_++F_{J_-}d_-$, two functions with disjoint supports, and
$\|\mathbf 1_JL_{\mathcal S}(Vf_J)\|^2\le\mathfrak T_{\rm loc}^2(\|\mathbf 1_{J_+}d_+\|^2_{L^2(V)}+\|\mathbf 1_{J_-}d_-\|^2_{L^2(V)})=\mathfrak T_{\rm loc}^2\|f_J\|^2_{L^2(V)}$.
Duals: same computation with $W\leftrightarrow V$. $\square$

### 2.3 Proof of Theorem 2.1

*Finite $\mathcal S$.* Put $\kappa:=\sqrt{8(1+2C)}\le4\sqrt{1+C}$. By Lemmas 2.2–2.3 and $Q^{1/2}\le Q$:
$\mathfrak T_1,\mathfrak T_1^*\le(\kappa+1)Q$, $\mathfrak T_2,\mathfrak T_2^*\le\kappa Q$. [BCTW, Theorem 4.1] with $d=2$, $r=0$ gives
$$\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\le2\big(\sqrt{72e}+\tfrac12\big)(\kappa+1)Q+2\kappa Q\le(2\sqrt{72e}+3)(\kappa+1)Q\le5(2\sqrt{72e}+3)\sqrt{1+C}\,Q .$$
($\sqrt{72e}\approx13.99$, so the constant is $\le155$.) Subfamilies of $\mathcal S$ inherit ½-sparseness and (C), (C*),
so the bound is uniform over finite subfamilies.

*Infinite $\mathcal S$.* For $f\in L^2(V)$, $|Vf|\le\|V^{1/2}\||V^{1/2}f|$ and $\|V^{1/2}\|^2\le\operatorname{tr}V\in L^1$, so $Vf\in L^1$.
Sparse operators are of weak type $(1,1)$, so $\sum_{I\in\mathcal S,I\ni x}\langle|Vf|\rangle_I<\infty$ a.e. and
$L_{\mathcal S_N}(Vf)\to L_{\mathcal S}(Vf)$ a.e., $\mathcal S_N:=\{I\in\mathcal S:|I|\ge2^{-N}\}$. Fatou's lemma applied to
$|W^{1/2}L_{\mathcal S_N}(Vf)|^2$ gives the same bound for $\mathcal S$. $\square$

**Remark 2.4 (what the proof actually gives).** The bound is $\lesssim\sqrt{1+C}\,Q$, better than the claimed $(1+C)Q$.
The only place where (C) enters is the off-diagonal part of the testing quantity $\|F_Je\|^2$; the only deep input is
[BCTW, Theorem 4.1] (through the matrix Carleson embedding theorem). Without (C) the same expansion gives the cross
terms $|\langle W_{I'}V_Ie,V_{I'}e\rangle|$, which $\mathbf A_2$ alone does not control by $Q\langle V_Ie,e\rangle$ (already for scalar
weights the ratio $\langle w\rangle_{I'}\langle\sigma\rangle_I/(Q)$ is unbounded); so this route does not settle the general question.

### 2.4 The two special cases (both give $C=1$)

(a) *All averages $W_I,V_J$ ($I,J\in\mathcal S$) commute.* Then $X:=W_{I'}V_{I'}=W_{I'}^{1/2}V_{I'}W_{I'}^{1/2}$ is self-adjoint
with $X\le Q\,\mathrm{Id}$ (A2), and $X$ commutes with $V_I$, so $V_IW_{I'}V_{I'}=V_I^{1/2}XV_I^{1/2}$ is self-adjoint and
$\le QV_I$. Hence (C) holds with $C=1$; (C*) identically.

(b) *$W_IV_I=\lambda_I\mathrm{Id}$ for every $I\in\mathcal S$.* Then $V_I=\lambda_IW_I^{-1}$, $W_I^{1/2}V_IW_I^{1/2}=\lambda_I\mathrm{Id}$, so
$\lambda_I=\|W_I^{1/2}V_I^{1/2}\|^2\le Q$. Thus $V_IW_{I'}V_{I'}=\lambda_{I'}V_I\le QV_I$ and, since $V_{I'}W_{I'}=(W_{I'}V_{I'})^*=\lambda_{I'}\mathrm{Id}$,
$W_IV_{I'}W_{I'}=\lambda_{I'}W_I\le QW_I$. So $C=1$.

In both cases $\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\le155\sqrt2\,Q<220\,Q$.

**Corollary 2.5 (DPTV weights).** For the weights of [DPTV, §4] and their stopping family $\mathcal S^{\rm DPTV}$ (see §3.1),
$\langle W\rangle_I\langle W^{-1}\rangle_I=Q\,\mathrm{Id}$ for every stopping interval $I$ (because $\alpha_n\beta_n^\#=\alpha_n^\#\beta_n=Q$ in a common
eigenbasis, [DPTV, §4.5.1]). By case (b), $\|L_{\mathcal S^{\rm DPTV}}\otimes I_2\|_{L^2(W)}\le220\,Q$.

---------------------------------------------------------------------------------------------------------------------

## 3. Claim 2 (positive operators: no transference)

### 3.0 Which family $D$

If $D$ were **all** of $\mathcal D$, then $R\mathbf 1(x)=\#\{k\ge0:\text{the }(k+1)\text{-st binary digit of }x\text{ is }1\}=\infty$ a.e.,
so $R$ is unbounded already on unweighted $L^2$ and no pointwise domination $R f\le 2L_{\mathcal S}f$ with sparse $\mathcal S$
(for which $L_{\mathcal S}\mathbf 1<\infty$ a.e., as $\int L_{\mathcal S}\mathbf 1=\sum_{\mathcal S}|I|\le2$) is possible. So the claim can only
mean $D$ = the stopping family of [DPTV]. I reconstruct it in that form:

$$Rf=R_Df:=\sum_{I\in D}\langle f\rangle_{I_-}\mathbf 1_{I_+},\qquad D:=\mathcal S_{<N}:=\bigcup_{n=0}^{N-1}\mathcal S_n ,$$
where $\mathcal S_0=\{[0,1)\}$, $\mathcal S_{n+1}=\{I_{++},I_{-+}:I\in\mathcal S_n\}$ ([DPTV, §4.5.1]) and $N$ is the number of
generations of the (terminated) construction.

### 3.1 Domination and sparseness ($\mathcal S=D$)

For $f\ge0$: $0\le\langle f\rangle_{I_-}=2|I|^{-1}\int_{I_-}f\le2\langle f\rangle_I$ and $\mathbf 1_{I_+}\le\mathbf 1_I$, so $0\le R_Df\le2L_Df$ pointwise.
$D$ is ½-sparse with $E_I:=I_{+-}\cup I_{--}$ (the two terminal grandchildren, [DPTV, §4.5.2]): $|E_I|=|I|/2$; if
$I'\in D$, $I'\subsetneq I$, then $I'\subseteq I_{++}\cup I_{-+}$ (all later stopping intervals descend from $I_{++}$ or $I_{-+}$), so
$E_{I'}\cap E_I=\emptyset$; disjoint $I,I'$ are trivial. **So $\mathcal S=D$ works.** (The family is the same
combinatorial tree for every $Q$; $|I|=4^{-n}$ for $I\in\mathcal S_n$, $\#\mathcal S_n=2^n$.)

### 3.2 The weights and the facts used from [DPTV] (cited exactly)

Parameters: $Q\ge10$, $q=0.1$, $r=2-1/Q$, $\delta_0$ small, $N$ large.

* (F1) [DPTV, §4.5.1]: for $I\in\mathcal S_n$, $V_I=\alpha_na_Ia_I^*+\beta_nb_Ib_I^*$, $W_I=\beta_n^\#a_Ia_I^*+\alpha_n^\#b_Ib_I^*$, $(a_I,b_I)$
  orthonormal, $\alpha_n\beta_n^\#=\alpha_n^\#\beta_n=Q$; $\delta_n=q(\beta_n/\alpha_n)^{1/2}=q(\beta^\#_n/\alpha^\#_n)^{1/2}$, $\theta_n=\arctan\delta_n$.
* (F2) [DPTV, (4.7)–(4.9)] (rotation): $V_{I_\pm}=\tilde\alpha_na_{I_\pm}a_{I_\pm}^*+\tilde\beta_nb_{I_\pm}b_{I_\pm}^*$,
  $W_{I_\pm}=\tilde\beta^\#_na_{I_\pm}a_{I_\pm}^*+\tilde\alpha^\#_nb_{I_\pm}b_{I_\pm}^*$, with (4.8)
  $\tilde\alpha_n=\frac{\alpha_n-\delta_n^2\beta_n}{1-\delta_n^2}$, $\tilde\beta_n=\frac{\beta_n-\delta_n^2\alpha_n}{1-\delta_n^2}$ (same with $\#$), and
  $a_{I_\pm}=(1+\delta_n^2)^{-1/2}(a_I\pm\delta_nb_I)$, $b_{I_\pm}=(1+\delta_n^2)^{-1/2}(b_I\mp\delta_na_I)$, i.e. the frame is rotated by $\pm\theta_n$.
* (F3) [DPTV, (4.10) and the display before it] (stretching): for $J=I_\pm$, the stopping interval $J_+\in\mathcal S_{n+1}$ has
  the **same frame** as $J$: $a_{J_+}=a_J$, $b_{J_+}=b_J$.
* (F4) [DPTV, (4.11), (4.14)]: $\alpha_{n+1}>r\alpha_n$, $\alpha^\#_{n+1}>r\alpha^\#_n$, $\delta_{n+1}<\delta_n/r$; in particular $\delta_n\le\delta_0$.
* (F5) [DPTV, proof of Lemma 5.4]: $\sum_{j\ge n}\theta_j\le\sum_{j\ge n}\delta_j\le\delta_n\frac{r}{r-1}$, and $\theta_n\ge0.99\,\delta_n$ (as $\delta_n\le0.1$).
* (F6) [DPTV, §3.3, Lemma 3.4, Remark 3.5, §4.5.2 and end of §4]: after finitely many generations the martingales are
  terminated with Lemma 3.4; the result is a weight $W=W_{Q,\delta_0,N}$ on $[0,1)$ with $V=W^{-1}$, $[W]^{\rm dy}_{\mathbf A_2}\le Q$,
  whose averages over $I\in\mathcal S_n$, $n\le N$, and over $I_\pm$, $I\in\mathcal S_n$, $n<N$, are those of (F1)–(F2).
* (F7) [DPTV, Lemma 5.1/Remark 5.2]: for $e=a_0:=a_{[0,1)}$, $f:=W^{-1}\mathbf 1_{[0,1)}e$ has $\|f\|^2_{L^2(W)}=\langle V_{[0,1)}e,e\rangle=\alpha_0$.

From (F1)–(F2) I derive (direct computation with [DPTV, (5.4)] and (4.3)): in the frame $(a_J,b_J)$ of $J\in\mathcal S_k$,
$$V_{J_\pm}=\begin{pmatrix}\alpha_k&\pm\varepsilon_k\\ \pm\varepsilon_k&\beta_k\end{pmatrix},\qquad W_{J_\pm}=\begin{pmatrix}\beta^\#_k&\mp\varepsilon^\#_k\\ \mp\varepsilon^\#_k&\alpha^\#_k\end{pmatrix},\qquad
\varepsilon_k=\frac{\delta_k(\tilde\alpha_k-\tilde\beta_k)}{1+\delta_k^2},\ \varepsilon^\#_k=\frac{\delta_k(\tilde\alpha^\#_k-\tilde\beta^\#_k)}{1+\delta_k^2}$$
(diagonal entries by (4.3): $\alpha=\frac{\tilde\alpha+\delta^2\tilde\beta}{1+\delta^2}$ etc.; this agrees with [DPTV, (5.5)]:
$\frac12(W_{J_+}-W_{J_-})=-\varepsilon^\#_k(a_Jb_J^*+b_Ja_J^*)$). Hence, with $\alpha_k\beta^\#_k=\alpha^\#_k\beta_k=Q$,
$$X_J:=W_{J_+}V_{J_-}=(Q+\varepsilon_k\varepsilon_k^\#)\,\mathrm{Id}-(\beta^\#_k\varepsilon_k+\beta_k\varepsilon^\#_k)\,a_Jb_J^*-(\alpha_k\varepsilon^\#_k+\alpha^\#_k\varepsilon_k)\,b_Ja_J^* .\tag{3.1}$$

Numerical bounds (for $\delta_0\le10^{-2}$, so $\delta_k^2/q^2=\beta_k/\alpha_k\le10^{-2}$): $\alpha_k\le\tilde\alpha_k\le\alpha_k/(1-\delta_k^2)$, $\tilde\beta_k\le\beta_k$ (same with $\#$);
$\varepsilon_k\le1.0001\,\delta_k\alpha_k$, $\varepsilon_k^\#\le1.0001\,\delta_k\alpha^\#_k$; $t_k:=\alpha_k\varepsilon^\#_k\ge\delta_k\alpha_k\alpha^\#_k\frac{1-\delta_k^2/q^2}{1+\delta_k^2}\ge0.9899\,\delta_k\alpha_k\alpha_k^\#$;
$\alpha_k\varepsilon^\#_k+\alpha^\#_k\varepsilon_k\le2.03\,t_k$; $\beta^\#_k\varepsilon_k+\beta_k\varepsilon_k^\#\le2.0002\,\delta_kQ$; and the identity
$$\delta_k\,\alpha_k\alpha^\#_k=q^2Q/\delta_k\qquad(\text{since }\alpha_k\alpha_k^\#=Q\,\alpha_k/\beta_k=Q\,q^2/\delta_k^2).\tag{3.2}$$

### 3.3 Lower bound

**Theorem 3.1.** Let $Q\ge10$, $\delta_0\le10^{-2}$, $N\ge4Q+2$, $W=W_{Q,\delta_0,N}$ and $f=W^{-1}\mathbf 1_{[0,1)}a_0$. Then
$$\|R_Df\|^2_{L^2(W)}\ge0.09\,q^2\,Q^3\,\alpha_0=0.09\,q^2Q^3\|f\|^2_{L^2(W)},\qquad\text{so}\qquad\|R_D\otimes I_2\|_{L^2(W)}\ge0.03\,Q^{3/2}.$$

*Proof.* $R_Df=\sum_{I\in D}V_{I_-}e\,\mathbf 1_{I_+}$, $e=a_0$. For $I\ne J$ in $D$, $I_+\cap J_+\ne\emptyset$ iff (say) $J\subsetneq I$ and
$J\subseteq I_{++}$ (then $J_+\subseteq I_+$); if $J\subseteq I_{-+}$ then $J_+\subseteq I_-$. Everything is real, so
$$\|R_Df\|^2_{L^2(W)}=\sum_{I\in D}|I_+|\,(W_{I_+}V_{I_-}e,V_{I_-}e)+2\sum_{I\in D}\ \sum_{J\in D,\ J\subseteq I_{++}}|J_+|\,\tau(I,J),\qquad\tau(I,J):=(V_{I_-}e,\,X_Je).$$
The first sum is $\ge0$. Fix $I\in\mathcal S_n$, $J\in\mathcal S_k$, $J\subseteq I_{++}$, $n<k\le N-1$.

*Angles.* All frames are rotations of $(a_0,b_0)$; write $\varphi_K$ for the angle of $a_K$. Then $(a(\varphi),b(\psi))=\sin(\varphi-\psi)$,
$(a(\varphi),a(\psi))=(b(\varphi),b(\psi))=\cos(\varphi-\psi)$. By (F2)–(F3), $\varphi_{I_-}=\varphi_I-\theta_n$ and
$\varphi_J=\varphi_I+\theta_n+\eta$, $\eta=\sum_{j=n+1}^{k-1}\pm\theta_j$. By (F4)–(F5), $|\eta|\le\delta_{n+1}\frac r{r-1}<\frac{\delta_n}{r-1}=\delta_n\frac{Q}{Q-1}\le\frac{10}9\delta_n$, so
$$0.868\,\delta_n\le\varphi_J-\varphi_{I_-}=2\theta_n+\eta\le3.12\,\delta_n,\qquad |\varphi_K|\le\delta_0\tfrac r{r-1}\le2.12\,\delta_0\ \ \text{for all }K.$$

*Expansion.* By (3.1), with $(e,a_J)=\cos\varphi_J$, $(e,b_J)=-\sin\varphi_J$:
$$\tau=\underbrace{(Q+\varepsilon_k\varepsilon_k^\#)(V_{I_-}e,e)}_{A\ \ge0}\ \underbrace{-(\alpha_k\varepsilon^\#_k+\alpha^\#_k\varepsilon_k)\cos\varphi_J\,(V_{I_-}e,b_J)}_{\mathcal C}\ \underbrace{+(\beta^\#_k\varepsilon_k+\beta_k\varepsilon^\#_k)\sin\varphi_J\,(V_{I_-}e,a_J)}_{B}.$$
Write $(V_{I_-}e,b_J)=\tilde\alpha_n\cos\varphi_{I_-}\sin(\varphi_{I_-}-\varphi_J)-\tilde\beta_n\sin\varphi_{I_-}\cos(\varphi_{I_-}-\varphi_J)$, giving $\mathcal C=\mathcal C_1+\mathcal C_2$ with
$$\mathcal C_1=(\alpha_k\varepsilon^\#_k+\alpha^\#_k\varepsilon_k)\cos\varphi_J\cos\varphi_{I_-}\,\tilde\alpha_n\sin(\varphi_J-\varphi_{I_-})\ \ge\ t_k\,(0.9995)\,\alpha_n\,(0.8679\,\delta_n)\ \ge0.8675\,\alpha_n\delta_nt_k ,$$
$$|\mathcal C_2|\le2.03\,t_k\,\beta_n\,\sin(2.12\delta_0)\le2.03\,t_k\,\frac{\delta_n^2\alpha_n}{q^2}\,2.12\,\delta_0\le4.31\,\frac{\delta_0^2}{q^2}\,\alpha_n\delta_nt_k\le0.0431\,\alpha_n\delta_nt_k ,$$
$$|B|\le2.0002\,\delta_kQ\cdot2.12\,\delta_0\cdot1.0001\,\alpha_n\le4.26\,\delta_k\delta_0Q\alpha_n\le\frac{4.3\,\delta_0\delta_n}{q^2}\,\alpha_n\delta_nt_k\le0.043\,\alpha_n\delta_nt_k ,$$
where for $B$ I used $t_k\ge0.9899\,\delta_k\alpha_k\alpha^\#_k\ge0.9899\,\delta_k\alpha_n\alpha_n^\#$ and (3.2) at level $n$: $\alpha_n\alpha_n^\#\delta_n=q^2Q/\delta_n$.
Hence $\tau(I,J)\ge(0.8675-0.0431-0.043)\,\alpha_n\delta_nt_k\ge0.78\,\alpha_n\delta_nt_k$. By (3.2) at level $k$ and (F4),
$\alpha_n\delta_nt_k\ge0.9899\,q^2Q\,\alpha_n\,\delta_n/\delta_k\ge0.9899\,q^2Q\,\alpha_n\,r^{k-n}$. So **every** cross term is positive:
$$\tau(I,J)\ge0.77\,q^2Q\,\alpha_n\,r^{k-n}.$$
(Unlike [DPTV, Remark 5.6] for $\Pi$, no averaging over $J$ is needed: for $R$ the relevant angle is $2\theta_n+\eta>0$.)

*Summation.* $\#\{J\in\mathcal S_k:J\subseteq I_{++}\}=2^{k-n-1}$, $|J_+|=4^{-k}/2$, $\#\mathcal S_n=2^n$, $\alpha_n\ge r^n\alpha_0$; with $\rho=r/2=1-\frac1{2Q}$:
$$\sum_{I\in D}\sum_{J\subseteq I_{++}}|J_+|\tau(I,J)\ge\frac{0.77}{4}q^2Q\sum_{n=0}^{N-2}2^{-n}\alpha_n\sum_{m=1}^{N-1-n}\rho^m\ge0.1925\,q^2Q\alpha_0\sum_{n=0}^{N-2}\rho^n\sum_{m=1}^{N-1-n}\rho^m .$$
Let $M=\lfloor2Q\rfloor$. Since $N\ge4Q+2$, $N-1-n\ge M$ for $n\le M$; and $\rho^m\ge\rho^{M}\ge(1-\frac1{2Q})^{2Q}\ge\frac14$ for $m\le M$. So the double
sum is $\ge\frac{M+1}4\cdot\frac M4\ge\frac Q2\cdot0.475\,Q$. Therefore
$\|R_Df\|^2\ge2\cdot0.1925\cdot0.2375\,q^2Q^3\alpha_0\ge0.09\,q^2Q^3\alpha_0$, and (F7) gives the claim ($0.09q^2=9\cdot10^{-4}$, $\sqrt{9\cdot10^{-4}}=0.03$). $\square$

**Conclusion of Claim 2.** For each $Q\ge10$ there are a dyadic $\mathbf A_2$ weight with $[W]^{\rm dy}_{\mathbf A_2}\le Q$ and a ½-sparse family
$\mathcal S=D$ with $0\le R_Df\le2L_{\mathcal S}f$ for $f\ge0$, but $\|R_D\otimes I_2\|_{L^2(W)}\ge0.03\,Q^{3/2}$. Moreover, by Corollary 2.5
(Claim 1, case (b)), on the **same** weight and family $\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\le220\,Q$. So pointwise domination of positive
scalar operators does not transfer to matrix weighted norms: $\|R\otimes I_2\|/\|L_{\mathcal S}\otimes I_2\|\ge1.3\cdot10^{-4}\,Q^{1/2}\to\infty$.
(For all $Q\ge1$ one gets $\gtrsim Q^{3/2}$ by shrinking the constant.)

---------------------------------------------------------------------------------------------------------------------

## 4. Numerics (evidence only)

(in progress)

## 5. Verdicts

(in progress; provisional: Claim 1 VALID, Claim 2 VALID with the reading of §3.0)
