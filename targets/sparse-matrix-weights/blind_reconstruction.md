# Blind reconstruction — positive sparse operators with 2×2 matrix weights

Curated by Paata Ivanisvili

- **Level: 1** (only the hypotheses and the claimed conclusions were given; no key lemmas).
- **Blindness.** Sources read: `targets/ROLES.md`, `problems/N031-*/problem.tex`, `catalog/papers/P114.md`,
  `data/src/P114/main.tex` (§§4–6), and the literature: Domelevo–Petermichl–Treil–Volberg, arXiv:2402.06961 (cited
  as [DPTV]); Bickel–Culiuc–Treil–Wick, *Two weight estimates with matrix measures for well localized operators*,
  Trans. Amer. Math. Soc. 371 (2019) 6213–6240, arXiv:1611.06667 (cited as [BCTW]); [NPTV] = the source of
  `data/src/P114/main.tex` (Adv. Math. 318 (2017)). Nothing else in the target folder (apart from my own scratch
  folder `code_blind/`, created for this run), and no state/progress file or version-control history about this
  target, was opened.
- **Verdicts (details in §5).** Claim 1: **VALID** (reconstructed, with the stronger bound $155\sqrt{1+C}\,Q$).
  Claim 2: **VALID** once the family $D$ is specified as the stopping family of [DPTV] (and $\mathcal S=D$);
  with $D$ read literally as *all* dyadic intervals the domination statement is false (§3.0).
- Numerics (§4, script `code_blind/dptv_numerics.py`) are evidence only.

---------------------------------------------------------------------------------------------------------------------

## 1. Setting and notation

$\mathcal D$ = dyadic subintervals of $[0,1)$. $\mathcal S\subset\mathcal D$ is ½-sparse: each $I\in\mathcal S$ contains
$E_I$, $|E_I|\ge\frac12|I|$, the $E_I$ pairwise disjoint. $L_{\mathcal S}f=\sum_{I\in\mathcal S}\langle f\rangle_I\mathbf 1_I$,
acting coordinatewise on $\mathbb C^2$-valued $f$. $W$ is a $2\times2$ matrix weight, $V=W^{-1}$, both integrable on $[0,1)$,
$Q:=[W]_{\mathbf A_2}=\sup_{I\in\mathcal D}\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|^2\ (\ge1)$.
Abbreviations: $W_I:=\langle W\rangle_I$, $V_I:=\langle V\rangle_I$; for $J\in\mathcal D$, $\mathcal S(J):=\{I\in\mathcal S:I\subseteq J\}$.
For a matrix $X$, $\operatorname{Re}X=(X+X^*)/2$, and $\operatorname{Re}\langle Xe,e\rangle=\langle(\operatorname{Re}X)e,e\rangle$.

**Facts used throughout.**

* (A2) For $I\in\mathcal D$: $V_I^{1/2}W_IV_I^{1/2}\le Q\,\mathrm{Id}$, equivalently $W_I\le QV_I^{-1}$, equivalently
  $V_I\le QW_I^{-1}$ ([DPTV, Lemmas 3.1–3.2]); hence $V_IW_IV_I\le QV_I$ and $W_IV_IW_I\le QW_I$. Also
  $[V]_{\mathbf A_2}=[W]_{\mathbf A_2}$ ($\|AB\|=\|BA\|$ for $A=W_I^{1/2}$, $B=V_I^{1/2}$ self-adjoint).
* Norm identity. For $h\in L^2(W)$ put $f=Wh$; then $\|f\|_{L^2(V)}=\|h\|_{L^2(W)}$, so
  $$\|L_{\mathcal S}\otimes I_2\|_{L^2(W)\to L^2(W)}=\sup_{f\ne0}\frac{\|L_{\mathcal S}(Vf)\|_{L^2(W)}}{\|f\|_{L^2(V)}} .\tag{1.1}$$

**Lemma 1.1 (scalar weights from a matrix weight).** For $e\in\mathbb C^2\setminus\{0\}$ let $v_e:=\langle Ve,e\rangle$,
$w_e:=\langle We,e\rangle$. Then $[v_e]_{A_2^{\mathcal D}}\le Q$ and $[w_e]_{A_2^{\mathcal D}}\le Q$.

*Proof.* For every $y\in\mathbb C^2$ and a.e. $x$: $|\langle e,y\rangle|^2=|\langle V^{1/2}e,V^{-1/2}y\rangle|^2\le v_e(x)\langle W(x)y,y\rangle$.
Hence $\langle v_e^{-1}\rangle_I\le\langle W_Iy,y\rangle/|\langle e,y\rangle|^2$; with $y=W_I^{-1}e$ this gives
$\langle v_e^{-1}\rangle_I\le 1/\langle W_I^{-1}e,e\rangle$. By (A2), $\langle V_Ie,e\rangle\le Q\langle W_I^{-1}e,e\rangle$, so
$\langle v_e\rangle_I\langle v_e^{-1}\rangle_I\le Q$. Same for $w_e$ with $W\leftrightarrow V$. $\square$
(This is also [NPTV, Lemma 4.3], label `l:vec-sc-A_2` in `main.tex`.)

**Lemma 1.2 (sparse Carleson sums, scalar).** Let $v$ be a scalar weight with $[v]_{A_2^{\mathcal D}}\le Q$ and $\mathcal S$ ½-sparse.
Then for every $J\in\mathcal D$: $\sum_{I\in\mathcal S(J)}v(I)\le 8Q\,v(J)$.

*Proof.* $M_Jv(x):=\sup\{\langle v\rangle_R:R\in\mathcal D(J),x\in R\}$. Then
$\sum_{I\in\mathcal S(J)}\langle v\rangle_I|I|\le2\sum_I\langle v\rangle_I|E_I|\le2\sum_I\int_{E_I}M_Jv\le2\int_JM_Jv$.
By [NPTV, Lemma 4.1] (label `a2`; proof: Jensen gives $\langle v\rangle_R\le[v]_{A_2}\langle v^{1/2}\rangle_R^2$, so
$M_Jv\le[v]_{A_2}(M_Jv^{1/2})^2$, and Doob's $L^2$ inequality gives the factor 4) $\int_JM_Jv\le4Q\,v(J)$. $\square$

**Lemma 1.3.** For ½-sparse $\mathcal S$ and $I\in\mathcal S$: $\sum_{I'\in\mathcal S(I),\,I'\ne I}|I'|\le|I|$.

*Proof.* $\sum_{I'\in\mathcal S(I)}|I'|\le2\sum|E_{I'}|\le2|I|$, and the term $I'=I$ contributes $|I|$. $\square$

---------------------------------------------------------------------------------------------------------------------

## 2. Claim 1 (linear bound under the nested condition)

**Hypotheses.** $\mathcal S$ ½-sparse; $C\ge0$; for all $I,I'\in\mathcal S$ with $I'\subsetneq I$
$$\operatorname{Re}\big(V_I\,W_{I'}\,V_{I'}\big)\le CQ\,V_I,\tag{C}$$
$$\operatorname{Re}\big(W_I\,V_{I'}\,W_{I'}\big)\le CQ\,W_I.\tag{C*}$$
(For $I'=I$ these hold with $C=1$ by (A2), so whether $I'=I$ is included changes nothing.)

**Theorem 2.1.** Under (C), (C*): $\|L_{\mathcal S}\otimes I_2\|_{L^2(W)\to L^2(W)}\le 5\,(2\sqrt{72e}+3)\,\sqrt{1+C}\;Q\le155\sqrt{1+C}\,Q$.
In particular the claimed bound $C'(1+C)Q$ holds with $C'=155$.

### 2.1 Cited theorem ([BCTW]) with its hypotheses

Setting [BCTW, §1]: a σ-finite measure space with a filtration by atomic σ-algebras $\mathcal F_n$, $n\in\mathbb Z$; atoms
("cubes") of rank $n$ form $\mathcal D_n$. Here $\mathcal X=[0,1)$, Lebesgue measure, $\mathcal D_n$ = dyadic intervals of length
$2^{-n}$ for $n\ge0$ and $\mathcal D_n=\{[0,1)\}$ for $n<0$ (this is [BCTW, Example 1.2]). Matrix measures $\mathbf W,\mathbf V$ finite
on atoms. For $T$ with a scalar kernel, $T_{\mathbf W}f:=T(\mathbf Wf)$ acts formally $L^2(\mathbf W)\to L^2(\mathbf V)$ (defined by its
bilinear form on $\mathcal L$ = finite combinations of $\mathbf 1_Qe$); $T^*_{\mathbf V}g:=T^*(\mathbf Vg)$ is the formal adjoint.
Weighted expectations $\mathbb E^{\mathbf W}_Qf=\mathbf W(Q)^{-1}(\int_Qd\mathbf Wf)\mathbf 1_Q$, differences
$\Delta^{\mathbf W}_Q=\sum_{R\in\operatorname{Ch}Q}\mathbb E^{\mathbf W}_R-\mathbb E^{\mathbf W}_Q$, and
$D^{\mathbf W,r}_Q=\{\sum_{R\in\operatorname{Ch}^rQ}\Delta^{\mathbf W}_Rf:f\in\mathcal L\}$.

* [BCTW, Example 2.2, Definition 2.6, Remark 2.7]: $T_a=\sum_Qa_Q\mathbb E_Q$ is a generalized band operator of radius $0$
  and has the structure of a generalized big Haar shift of complexity $0$ (block kernels $|Q|^{-1}\mathbf 1_{Q\times Q}$).
* [BCTW, Definitions 3.2–3.4]: $T_{\mathbf W}$ is *well localized with radius $r$* if it is localized and both $T_{\mathbf W}$ and
  $T^*_{\mathbf V}$ are $r$-lower triangular.
* [BCTW, Lemma 3.6]: if $T$ has the structure of a generalized big Haar shift of complexity $r$ **with finitely many
  terms** and bounded block kernels, then for any matrix measures $\mathbf W,\mathbf V$, $T_{\mathbf W}$ is well localized of radius $r$.
* [BCTW, Theorem 4.1]: let $T_{\mathbf W}$ be well localized of radius $r$. If for all $Q\in\mathcal D$, $e\in\mathbb F^d$:
  (i) $\|\mathbf 1_QT_{\mathbf W}\mathbf 1_Qe\|_{L^2(\mathbf V)}\le\mathfrak T_1\|\mathbf 1_Qe\|_{L^2(\mathbf W)}$;
  (ii) $\|\mathbf 1_QT_{\mathbf W}f_Q\|_{L^2(\mathbf V)}\le\mathfrak T_2\|f_Q\|_{L^2(\mathbf W)}$ for all $f_Q\in D^{\mathbf W,r}_Q$;
  and the dual conditions hold (same for $T^*_{\mathbf V}$ with $\mathbf W\leftrightarrow\mathbf V$, constants $\mathfrak T_1^*,\mathfrak T_2^*$), then $T_{\mathbf W}$
  extends to a bounded operator and
  $$\|T_{\mathbf W}\|_{L^2(\mathbf W)\to L^2(\mathbf V)}\le\big(C(d)^{1/2}+\tfrac12\big)(\mathfrak T_1+\mathfrak T_1^*)+(r+1)^{1/2}(\mathfrak T_2+\mathfrak T_2^*),$$
  $C(d)$ = constant of the matrix weighted Carleson embedding theorem [BCTW, Theorem 5.5]; by [BCTW, remark after
  Theorem 5.5] (Culiuc–Treil) $C(d)=e\,d^3(d+1)^2$, so $C(2)=72e$. No $\mathbf A_2$ hypothesis is needed.

**Application.** Take $\mathcal S$ finite first, $T=L_{\mathcal S}$ (real symmetric kernel, $T^*=T$), $\mathbf W:=V\,dx$ (domain
measure), $\mathbf V:=W\,dx$ (target measure). Then $T_{\mathbf W}f=L_{\mathcal S}(Vf)$, $T^*_{\mathbf V}g=L_{\mathcal S}(Wg)$, and by (1.1)
$\|T_{\mathbf W}\|_{L^2(\mathbf W)\to L^2(\mathbf V)}=\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}$ (for finite $\mathcal S$, $f\mapsto L_{\mathcal S}(Vf)$ is continuous on
$L^2(V)$, so it coincides with the extension). With $r=0$: $\mathbb E^{\mathbf W}_Qf=V_Q^{-1}\langle Vf\rangle_Q\mathbf 1_Q$, and
$f_Q=\Delta^{\mathbf W}_Qf$ is **supported on $Q$, constant on $Q_\pm$, and $\int_QVf_Q=0$**
($\int_QV\Delta^{\mathbf W}_Qf=\int_{Q_+}Vf+\int_{Q_-}Vf-\int_QVf=0$). Atoms $([0,1),n)$, $n<0$, give the same conditions as $[0,1)$.

### 2.2 The testing constants

Define the *local testing constant*
$$\mathfrak T_{\rm loc}:=\sup_{J\in\mathcal D,\ e\ne0}\frac{\|F_Je\|_{L^2(W)}}{\|\mathbf 1_Je\|_{L^2(V)}},\qquad F_Je:=\sum_{I\in\mathcal S(J)}\mathbf 1_I\,V_Ie ,$$
and $\mathfrak T^*_{\rm loc}$ likewise with $W\leftrightarrow V$ ($F^*_Je=\sum_{I\in\mathcal S(J)}\mathbf 1_IW_Ie$, norms in $L^2(V)$ and $L^2(W)$).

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
(for $I\supsetneq J$, $\langle V\mathbf 1_J\rangle_I=(|J|/|I|)V_J$; for $I\cap J=\emptyset$ the term vanishes on $J$), and
$\|V_Je\mathbf 1_J\|^2_{L^2(W)}=|J|\langle V_JW_JV_Je,e\rangle\le Q\|\mathbf 1_Je\|^2_{L^2(V)}$.
(ii) Let $f_J=d_+\mathbf 1_{J_+}+d_-\mathbf 1_{J_-}$ with $\int_JVf_J=0$. For $I\supseteq J$, $\langle Vf_J\rangle_I=|I|^{-1}\int_JVf_J=0$;
for $I\subseteq J_\pm$, $\langle Vf_J\rangle_I=V_Id_\pm$; other $I$ do not meet $J$. Hence
$\mathbf 1_JL_{\mathcal S}(Vf_J)=F_{J_+}d_++F_{J_-}d_-$, two functions with disjoint supports, and
$\|\mathbf 1_JL_{\mathcal S}(Vf_J)\|^2\le\mathfrak T_{\rm loc}^2(\|\mathbf 1_{J_+}d_+\|^2_{L^2(V)}+\|\mathbf 1_{J_-}d_-\|^2_{L^2(V)})=\mathfrak T_{\rm loc}^2\|f_J\|^2_{L^2(V)}$.
Duals: same computation with $W\leftrightarrow V$. $\square$

### 2.3 Proof of Theorem 2.1

*Finite $\mathcal S$.* Put $\kappa:=\sqrt{8(1+2C)}\le4\sqrt{1+C}$. By Lemmas 2.2–2.3 and $Q^{1/2}\le Q$:
$\mathfrak T_1,\mathfrak T_1^*\le(\kappa+1)Q$, $\mathfrak T_2,\mathfrak T_2^*\le\kappa Q$. [BCTW, Theorem 4.1] with $d=2$, $r=0$ gives
$$\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\le2\big(\sqrt{72e}+\tfrac12\big)(\kappa+1)Q+2\kappa Q\le(2\sqrt{72e}+3)(\kappa+1)Q\le5(2\sqrt{72e}+3)\sqrt{1+C}\,Q$$
($\kappa+1\le5\sqrt{1+C}$; $\sqrt{72e}\approx13.99$, so the constant is $\le155$). Subfamilies of $\mathcal S$ inherit ½-sparseness, (C)
and (C*), so the bound is uniform over finite subfamilies.

*Infinite $\mathcal S$.* For $f\in L^2(V)$, $|Vf|\le\|V^{1/2}\||V^{1/2}f|$ and $\|V^{1/2}\|^2\le\operatorname{tr}V\in L^1$, so $Vf\in L^1$.
Sparse operators are of weak type $(1,1)$ (standard, via the Calderón–Zygmund decomposition), so
$\sum_{I\in\mathcal S,I\ni x}\langle|Vf|\rangle_I<\infty$ a.e. and $L_{\mathcal S_N}(Vf)\to L_{\mathcal S}(Vf)$ a.e., $\mathcal S_N:=\{I\in\mathcal S:|I|\ge2^{-N}\}$. Fatou's
lemma applied to $|W^{1/2}L_{\mathcal S_N}(Vf)|^2$ gives the same bound for $\mathcal S$. $\square$

**Remark 2.4.** (1) The proof gives $\lesssim\sqrt{1+C}\,Q$, better than the claimed $(1+C)Q$.
(2) Hypothesis (C) enters only in the off-diagonal part of $\|F_Je\|^2$; the only deep input is [BCTW, Theorem 4.1]
(through the matrix Carleson embedding theorem). For a general weight the same proof gives
$\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\le155\sqrt{1+C_{\mathcal S}(W)}\,Q$ with $C_{\mathcal S}(W)$ the best constant in (C), (C*); the trivial bound
$|\langle W_{I'}V_Ie,V_{I'}e\rangle|\le\langle W_{I'}V_Ie,V_Ie\rangle^{1/2}\langle W_{I'}V_{I'}e,V_{I'}e\rangle^{1/2}$ does not give $C_{\mathcal S}(W)\lesssim1$, because $V_I$ and $V_{I'}$
are not uniformly comparable for $I'\subsetneq I$. I did not try to bound $C_{\mathcal S}(W)$ for general weights (that would bear on
the open problem). (3) For scalar weights (C) holds with $C=1$ (case (a) below), recovering the linear scalar bound.
(4) The naive route (Cauchy–Schwarz on the cross terms plus a Carleson embedding, without the testing theorem) only gives
$Q^{3/2}$; the testing theorem is what makes the linear bound possible.

### 2.4 The two special cases (both give $C=1$)

(a) *All averages $W_I,V_J$ ($I,J\in\mathcal S$) commute.* Then $X:=W_{I'}V_{I'}=W_{I'}^{1/2}V_{I'}W_{I'}^{1/2}$ is self-adjoint
with $X\le Q\,\mathrm{Id}$ (A2), and $X$ commutes with $V_I$, so $V_IW_{I'}V_{I'}=V_I^{1/2}XV_I^{1/2}$ is self-adjoint and
$\le QV_I$. Hence (C) holds with $C=1$; (C*) identically.

(b) *$W_IV_I=\lambda_I\mathrm{Id}$ for every $I\in\mathcal S$.* Then $V_I=\lambda_IW_I^{-1}$, $W_I^{1/2}V_IW_I^{1/2}=\lambda_I\mathrm{Id}$, so
$\lambda_I=\|W_I^{1/2}V_I^{1/2}\|^2\le Q$. Thus $V_IW_{I'}V_{I'}=\lambda_{I'}V_I\le QV_I$ and, since $V_{I'}W_{I'}=(W_{I'}V_{I'})^*=\lambda_{I'}\mathrm{Id}$,
$W_IV_{I'}W_{I'}=\lambda_{I'}W_I\le QW_I$. So $C=1$.

In both cases $\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\le155\sqrt2\,Q<220\,Q$.

**Corollary 2.5 (DPTV weights).** For the weight $W=W_{Q,\delta_0,N}$ of §3.2 and its stopping family $\mathcal S^{\rm DPTV}=\bigcup_{n\ge0}\mathcal S_n$:
$W_IV_I=Q\,\mathrm{Id}$ for $I\in\mathcal S_n$, $n\le N$ (common eigenbasis and $\alpha_n\beta_n^\#=\alpha_n^\#\beta_n=Q$, [DPTV, §4.5.1]), and
$W_IV_I=\mathrm{Id}$ for $I\in\mathcal S_n$, $n>N$ ($W$ is constant on the children of every $K\in\mathcal S_N$, see (F6)). By case (b),
$\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\le220\,Q$ for every $\mathcal S\subseteq\mathcal S^{\rm DPTV}$.

---------------------------------------------------------------------------------------------------------------------

## 3. Claim 2 (positive operators: no transference)

### 3.0 Which family $D$

If $D$ were **all** of $\mathcal D$, then $R\mathbf 1(x)=\#\{k\ge0:\text{the }(k+1)\text{-st binary digit of }x\text{ is }1\}=\infty$ for a.e. $x$,
so $R$ is unbounded already on unweighted $L^2$, and no pointwise bound $Rf\le2L_{\mathcal S}f$ with $\mathcal S$ sparse is possible
($L_{\mathcal S}\mathbf 1<\infty$ a.e. since $\int L_{\mathcal S}\mathbf 1=\sum_{\mathcal S}|I|\le2$). So $D$ must be a sparse family, and the claim is meant
for $D$ = the stopping family of [DPTV]. I reconstruct it in that form:
$$Rf=R_Df:=\sum_{I\in D}\langle f\rangle_{I_-}\mathbf 1_{I_+},\qquad D:=\mathcal S_{<N}:=\bigcup_{n=0}^{N-1}\mathcal S_n\quad(\text{or }D=\mathcal S^{\rm DPTV},\ \text{Remark 3.2}),$$
where $\mathcal S_0=\{[0,1)\}$, $\mathcal S_{n+1}=\{I_{++},I_{-+}:I\in\mathcal S_n\}$ [DPTV, §4.5.1]. As a family of intervals this does not depend on
$Q,\delta_0$. Convention (as in [DPTV, §3.1]: "$I_+$ and $I_-$ the right and left child of $I$"): $I_-$ left half, $I_+$ right half.

### 3.1 Domination and sparseness ($\mathcal S=D$)

For $f\ge0$: $0\le\langle f\rangle_{I_-}=2|I|^{-1}\int_{I_-}f\le2\langle f\rangle_I$ and $\mathbf 1_{I_+}\le\mathbf 1_I$, so $0\le R_Df\le2L_Df$ pointwise.
$D$ is ½-sparse with $E_I:=I_{+-}\cup I_{--}$ (the two terminal grandchildren, [DPTV, §4.5.2]): $|E_I|=|I|/2$; if
$I'\in D$, $I'\subsetneq I$, then $I'\subseteq I_{++}\cup I_{-+}$ (all later stopping intervals descend from $I_{++}$ or $I_{-+}$), so
$E_{I'}\cap E_I=\emptyset$; disjoint $I,I'$ are trivial. **So $\mathcal S=D$ works.** ($E_I=I_-$ would not work: $I_{-+}\in D$ and
$(I_{-+})_-\subseteq I_-$.) For $I\in\mathcal S_n$: $|I|=4^{-n}$, $\#\mathcal S_n=2^n$.

### 3.2 The weights and the facts used from [DPTV] (cited exactly)

Parameters: $Q\ge10$, $q=0.1$, $r=2-1/Q$, $\delta_0\le10^{-2}$, $N\ge1$.

* (F1) [DPTV, §4.5.1]: for $I\in\mathcal S_n$, $V_I=\alpha_na_Ia_I^*+\beta_nb_Ib_I^*$, $W_I=\beta_n^\#a_Ia_I^*+\alpha_n^\#b_Ib_I^*$, $(a_I,b_I)$
  orthonormal, $\alpha_n\beta_n^\#=\alpha_n^\#\beta_n=Q$; $\delta_n=q(\beta_n/\alpha_n)^{1/2}=q(\beta^\#_n/\alpha^\#_n)^{1/2}$, $\theta_n=\arctan\delta_n$.
* (F2) [DPTV, (4.7)–(4.9)] (rotation): $V_{I_\pm}=\tilde\alpha_na_{I_\pm}a_{I_\pm}^*+\tilde\beta_nb_{I_\pm}b_{I_\pm}^*$,
  $W_{I_\pm}=\tilde\beta^\#_na_{I_\pm}a_{I_\pm}^*+\tilde\alpha^\#_nb_{I_\pm}b_{I_\pm}^*$, with (4.8)
  $\tilde\alpha_n=\frac{\alpha_n-\delta_n^2\beta_n}{1-\delta_n^2}$, $\tilde\beta_n=\frac{\beta_n-\delta_n^2\alpha_n}{1-\delta_n^2}$ (same with $\#$), and (4.9)
  $a_{I_\pm}=(1+\delta_n^2)^{-1/2}(a_I\pm\delta_nb_I)$, $b_{I_\pm}=(1+\delta_n^2)^{-1/2}(b_I\mp\delta_na_I)$: the frame is rotated by $\pm\theta_n$.
* (F3) [DPTV, (4.10) and the display before it] (stretching, results placed on the right child): for $J=I_\pm$, the stopping
  interval $J_+\in\mathcal S_{n+1}$ has the **same frame** as $J$; the left child $J_-$ is terminal.
* (F4) [DPTV, (4.11), (4.14)]: $\alpha_{n+1}>r\alpha_n$, $\alpha^\#_{n+1}>r\alpha^\#_n$, $\delta_{n+1}<\delta_n/r$; in particular $\delta_n\le\delta_0$.
* (F5) [DPTV, proof of Lemma 5.4]: $\sum_{j\ge n}\theta_j\le\sum_{j\ge n}\delta_j\le\delta_n\frac{r}{r-1}$, and $\theta_n\ge0.99\,\delta_n$ (as $\delta_n\le0.1$).
* (F6) [DPTV, Lemma 3.4, §3.3 (inequalities (3.6) at every step), §4.5.2 and the end of §4]: run rotation + stretching on
  $\mathcal S_0,\dots,\mathcal S_{N-1}$, apply Lemma 3.4 (weight constant on the two children, prescribed averages, valid when
  $v^{-1}\le w\le Qv^{-1}$) on every terminal interval and on every $K\in\mathcal S_N$. The result is a weight $W=W_{Q,\delta_0,N}$
  on $[0,1)$ with $V=W^{-1}$ and $[W]^{\rm dy}_{\mathbf A_2}\le Q$, whose averages are those of (F1)–(F3). (The construction needs
  $Q>2$ and $s_n\ge0.9$, [DPTV, §4.4]; here $s_n>1-q^2$, [DPTV, (4.5)].)
* (F7) [DPTV, Lemma 5.1/Remark 5.2]: for $e=a_0:=a_{[0,1)}$, $f:=W^{-1}\mathbf 1_{[0,1)}e$ has $\|f\|^2_{L^2(W)}=\langle V_{[0,1)}e,e\rangle=\alpha_0$.

From (F1)–(F2) (and $\alpha=\frac{\tilde\alpha+\delta^2\tilde\beta}{1+\delta^2}$, [DPTV, (4.3)]): in the frame $(a_J,b_J)$ of $J\in\mathcal S_k$,
$$V_{J_\pm}=\begin{pmatrix}\alpha_k&\pm\varepsilon_k\\ \pm\varepsilon_k&\beta_k\end{pmatrix},\qquad W_{J_\pm}=\begin{pmatrix}\beta^\#_k&\mp\varepsilon^\#_k\\ \mp\varepsilon^\#_k&\alpha^\#_k\end{pmatrix},\qquad
\varepsilon_k=\frac{\delta_k(\tilde\alpha_k-\tilde\beta_k)}{1+\delta_k^2},\ \varepsilon^\#_k=\frac{\delta_k(\tilde\alpha^\#_k-\tilde\beta^\#_k)}{1+\delta_k^2}$$
(consistent with [DPTV, (5.5)]: $\frac12(W_{J_+}-W_{J_-})=-\varepsilon^\#_k(a_Jb_J^*+b_Ja_J^*)$). Hence, using $\alpha_k\beta^\#_k=\alpha^\#_k\beta_k=Q$,
$$X_J:=W_{J_+}V_{J_-}=(Q+\varepsilon_k\varepsilon_k^\#)\,\mathrm{Id}-(\beta^\#_k\varepsilon_k+\beta_k\varepsilon^\#_k)\,a_Jb_J^*-(\alpha_k\varepsilon^\#_k+\alpha^\#_k\varepsilon_k)\,b_Ja_J^* .\tag{3.1}$$

Bounds (for $\delta_0\le10^{-2}$, so $\delta_k^2/q^2=\beta_k/\alpha_k=\beta_k^\#/\alpha_k^\#\le10^{-2}$): $\alpha_k\le\tilde\alpha_k\le\alpha_k/(1-\delta_k^2)$, $\tilde\beta_k\le\beta_k$ (same
with $\#$); $\varepsilon_k\le1.0001\,\delta_k\alpha_k$, $\varepsilon_k^\#\le1.0001\,\delta_k\alpha^\#_k$;
$t_k:=\alpha_k\varepsilon^\#_k$ (this is the $t_k$ of [DPTV, (5.7)]) $\ge\delta_k\alpha_k\alpha^\#_k\frac{1-\delta_k^2/q^2}{1+\delta_k^2}\ge0.9899\,\delta_k\alpha_k\alpha_k^\#$; $\alpha_k\varepsilon^\#_k+\alpha^\#_k\varepsilon_k\le2.03\,t_k$;
$\beta^\#_k\varepsilon_k+\beta_k\varepsilon_k^\#\le2.0002\,\delta_kQ$; and the identity
$$\delta_k\,\alpha_k\alpha^\#_k=q^2Q/\delta_k\qquad(\text{since }\alpha_k\alpha_k^\#=Q\,\alpha_k/\beta_k=Q\,q^2/\delta_k^2).\tag{3.2}$$

### 3.3 Lower bound

**Theorem 3.1.** Let $Q\ge10$, $\delta_0\le10^{-2}$, $N\ge4Q+2$, $W=W_{Q,\delta_0,N}$, $D=\mathcal S_{<N}$ and $f=W^{-1}\mathbf 1_{[0,1)}a_0$. Then
$$\|R_Df\|^2_{L^2(W)}\ge0.09\,q^2\,Q^3\,\alpha_0=0.09\,q^2Q^3\|f\|^2_{L^2(W)},\qquad\text{so}\qquad\|R_D\otimes I_2\|_{L^2(W)}\ge0.03\,Q^{3/2}.$$

*Proof.* $R_Df=\sum_{I\in D}V_{I_-}e\,\mathbf 1_{I_+}$, $e=a_0$. For $I\ne J$ in $D$, $I_+\cap J_+\ne\emptyset$ iff (say) $J\subsetneq I$ and
$J\subseteq I_{++}$ (then $J_+\subseteq I_+$); if $J\subseteq I_{-+}$ then $J_+\subseteq I_-$. Everything is real, so
$$\|R_Df\|^2_{L^2(W)}=\sum_{I\in D}|I_+|\,(W_{I_+}V_{I_-}e,V_{I_-}e)+2\sum_{I\in D}\ \sum_{J\in D,\ J\subseteq I_{++}}|J_+|\,\tau(I,J),\qquad\tau(I,J):=(V_{I_-}e,\,X_Je).$$
The first sum is $\ge0$. Fix $I\in\mathcal S_n$, $J\in\mathcal S_k$, $J\subseteq I_{++}$, $n<k\le N-1$.

*Angles.* All frames are rotations of $(a_0,b_0)$: $a(\varphi)=\cos\varphi\,a_0+\sin\varphi\,b_0$, $b(\varphi)=-\sin\varphi\,a_0+\cos\varphi\,b_0$, so
$(a(\varphi),b(\psi))=\sin(\varphi-\psi)$, $(a(\varphi),a(\psi))=(b(\varphi),b(\psi))=\cos(\varphi-\psi)$. By (F2)–(F3), $\varphi_{I_-}=\varphi_I-\theta_n$ and
$\varphi_J=\varphi_I+\theta_n+\eta$, $\eta=\sum_{j=n+1}^{k-1}\pm\theta_j$. By (F4)–(F5), $|\eta|\le\delta_{n+1}\frac r{r-1}<\frac{\delta_n}{r-1}=\delta_n\frac{Q}{Q-1}\le\frac{10}9\delta_n$, so
$$0.868\,\delta_n\le\varphi_J-\varphi_{I_-}=2\theta_n+\eta\le3.12\,\delta_n,\qquad |\varphi_K|\le\delta_0\tfrac r{r-1}\le2.12\,\delta_0\ \ \text{for all }K.$$

*Expansion.* By (3.1), with $(e,a_J)=\cos\varphi_J$, $(e,b_J)=-\sin\varphi_J$:
$$\tau=\underbrace{(Q+\varepsilon_k\varepsilon_k^\#)(V_{I_-}e,e)}_{A\ \ge0}\ \underbrace{-(\alpha_k\varepsilon^\#_k+\alpha^\#_k\varepsilon_k)\cos\varphi_J\,(V_{I_-}e,b_J)}_{\mathcal C}\ \underbrace{+(\beta^\#_k\varepsilon_k+\beta_k\varepsilon^\#_k)\sin\varphi_J\,(V_{I_-}e,a_J)}_{B}.$$
Write $(V_{I_-}e,b_J)=\tilde\alpha_n\cos\varphi_{I_-}\sin(\varphi_{I_-}-\varphi_J)-\tilde\beta_n\sin\varphi_{I_-}\cos(\varphi_{I_-}-\varphi_J)$, giving $\mathcal C=\mathcal C_1+\mathcal C_2$ with
$$\mathcal C_1=(\alpha_k\varepsilon^\#_k+\alpha^\#_k\varepsilon_k)\cos\varphi_J\cos\varphi_{I_-}\,\tilde\alpha_n\sin(\varphi_J-\varphi_{I_-})\ \ge\ t_k\,(0.9995)\,\alpha_n\,(0.8679\,\delta_n)\ \ge0.867\,\alpha_n\delta_nt_k ,$$
$$|\mathcal C_2|\le2.03\,t_k\,\beta_n\,\sin(2.12\delta_0)\le2.03\,t_k\,\frac{\delta_n^2\alpha_n}{q^2}\,2.12\,\delta_0\le4.31\,\frac{\delta_0^2}{q^2}\,\alpha_n\delta_nt_k\le0.0431\,\alpha_n\delta_nt_k ,$$
$$|B|\le2.0002\,\delta_kQ\cdot2.12\,\delta_0\cdot1.0001\,\alpha_n\le4.25\,\delta_k\delta_0Q\alpha_n\le\frac{4.3\,\delta_0\delta_n}{q^2}\,\alpha_n\delta_nt_k\le0.043\,\alpha_n\delta_nt_k ,$$
where for $B$ I used $t_k\ge0.9899\,\delta_k\alpha_k\alpha^\#_k\ge0.9899\,\delta_k\alpha_n\alpha_n^\#$ (F4) and (3.2) at level $n$: $\alpha_n\alpha_n^\#\delta_n=q^2Q/\delta_n$.
Hence $\tau(I,J)\ge(0.867-0.0431-0.043)\,\alpha_n\delta_nt_k\ge0.78\,\alpha_n\delta_nt_k$. By (3.2) at level $k$ and (F4),
$\alpha_n\delta_nt_k\ge0.9899\,q^2Q\,\alpha_n\,\delta_n/\delta_k\ge0.9899\,q^2Q\,\alpha_n\,r^{k-n}$. So **every** cross term is positive:
$$\tau(I,J)\ge0.77\,q^2Q\,\alpha_n\,r^{k-n}.$$
(Unlike [DPTV, Remark 5.6] for $\Pi$, no averaging over $J$ is needed: for $R$ the relevant angle $2\theta_n+\eta$ has a fixed sign.)

*Summation.* $\#\{J\in\mathcal S_k:J\subseteq I_{++}\}=2^{k-n-1}$, $|J_+|=4^{-k}/2$, $\#\mathcal S_n=2^n$, $\alpha_n\ge r^n\alpha_0$; with $\rho=r/2=1-\frac1{2Q}$:
$$\sum_{I\in D}\sum_{J\subseteq I_{++}}|J_+|\tau(I,J)\ge\frac{0.77}{4}q^2Q\sum_{n=0}^{N-2}2^{-n}\alpha_n\sum_{m=1}^{N-1-n}\rho^m\ge0.1925\,q^2Q\alpha_0\sum_{n=0}^{N-2}\rho^n\sum_{m=1}^{N-1-n}\rho^m .$$
Let $M=\lfloor2Q\rfloor$. Since $N\ge4Q+2$, $N-1-n\ge M$ for $n\le M$; and $\rho^m\ge\rho^{M}\ge(1-\frac1{2Q})^{2Q}\ge\frac14$ for $m\le M$. So the double
sum is $\ge\frac{M+1}4\cdot\frac M4\ge\frac Q2\cdot0.475\,Q$. Therefore
$\|R_Df\|^2\ge2\cdot0.1925\cdot0.2375\,q^2Q^3\alpha_0\ge0.09\,q^2Q^3\alpha_0$, and (F7) gives the claim ($0.09q^2=9\cdot10^{-4}$, $\sqrt{9\cdot10^{-4}}=0.03$). $\square$

**Remark 3.2 (the full family).** One may take instead $D=\mathcal S^{\rm DPTV}=\bigcup_{n\ge0}\mathcal S_n$, a single operator independent of
$Q,\delta_0,N$ (still ½-sparse with the same $E_I$, still $R_D\le2L_D$). All additional terms in $\|R_Df\|^2$ are $\ge0$: if $J\in\mathcal S_k$
with $k>N$, $W$ is constant on $J$ (F6), so $X_J=\mathrm{Id}$; if $J=K\in\mathcal S_N$, Lemma 3.4 with $w=QV_K^{-1}$ gives $\Delta=(1-\frac1Q)^{1/2}\mathrm{Id}$ and
$X_K=\frac{1\pm(1-1/Q)^{1/2}}{1\mp(1-1/Q)^{1/2}}\mathrm{Id}$; in both cases $\tau(I,J)=c\,(V_{I_-}e,e)>0$. So Theorem 3.1 holds verbatim for $D=\mathcal S^{\rm DPTV}$.

**Remark 3.3 (orientation).** The proof uses that the right half $I_+$ carries the frame rotated by $+\theta_n$ and that the
stopping intervals are right children; both hold in [DPTV] (§3.1 convention, (4.9), (4.10)). With the opposite labelling,
replace $W$ by $\sigma W\sigma$, $\sigma=a_0a_0^*-b_0b_0^*$: this reverses all angles and changes neither $[W]_{\mathbf A_2}$ nor $\|T\otimes I_2\|_{L^2(W)}$.

**Remark 3.4 (sharpness; not used, not re-verified).** $\langle R_Df,g\rangle_{L^2(W)}=\sum_{I\in D}|I_+|\langle\langle 2\mathbf 1_{I_-}f\rangle_I,\langle Wg\rangle_{I_+}\rangle$ is a sparse form
whose averages lie in twice the convex-body averages over $I$, so the convex-body argument behind the $Q^{3/2}$ upper bound
recalled in the problem sheet ([NPTV, §5]) should give $\|R_D\otimes I_2\|_{L^2(W)}\lesssim Q^{3/2}$, i.e. Theorem 3.1 would be sharp in the exponent.
I did not check that argument for the form with $\mathbf 1_{I_\pm}$ in place of $\mathbf 1_I$.

**Conclusion of Claim 2.** For each $Q\ge10$ there are a dyadic $\mathbf A_2$ weight with $[W]^{\rm dy}_{\mathbf A_2}\le Q$ and a ½-sparse family
$\mathcal S=D$ with $0\le R_Df\le2L_{\mathcal S}f$ for $f\ge0$, but $\|R_D\otimes I_2\|_{L^2(W)}\ge0.03\,Q^{3/2}$. By Corollary 2.5 (Claim 1, case (b)) on the
**same** weight and family $\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\le220\,Q$. So pointwise domination of positive scalar operators does
not transfer to matrix weighted norms: $\|R_D\otimes I_2\|/\|L_{\mathcal S}\otimes I_2\|\ge1.3\cdot10^{-4}\,Q^{1/2}\to\infty$. (For $1\le Q<10$ the bound
$\gtrsim Q^{3/2}$ holds trivially after shrinking the constant.)

---------------------------------------------------------------------------------------------------------------------

## 4. Numerics (evidence only)

Script: `targets/sparse-matrix-weights/code_blind/dptv_numerics.py` (single-threaded, writes no files). It rebuilds
$W_{Q,\delta_0,N}$ exactly as in (F1)–(F6) (pieces on which $W$ is constant; Lemma 3.4 on terminal intervals and on $\mathcal S_N$),
$\delta_0=0.01$, $q=0.1$. Implementation note: $\alpha^\#/\beta^\#=\alpha/\beta$ is an *unstable* fixed point of the eigenvalue recursion
in floating point (errors grow by $1+q^2/(1-q^2)$ per generation), so the exact relations $\alpha^\#_n=c\alpha_n$, $\beta^\#_n=c\beta_n$,
$c=\alpha_0^\#/\alpha_0$, are imposed. (Incidentally, [DPTV, (4.15)] reads "$\beta_n=c\beta_n^\#$"; it should be $\beta^\#_n=c\beta_n$, as the $n=0$
case shows. Not used anywhere.)

(a) *Weight check* ($Q\in\{4,10,30\}$, $N\in\{4,7\}$, all dyadic intervals): $\sup_I\lambda_{\max}(W_IV_I)=Q$ up to relative rounding
$\le3\cdot10^{-10}$ (attained on stopping intervals); $\max_{I\in\mathcal S}|W_IV_I/Q-\mathrm{Id}|\le1.1\cdot10^{-10}$.

(b) *Test function $f=W^{-1}\mathbf 1a_0$, exact $O(N)$ recursion* (rotation covariance), $N=\lceil4Q\rceil+2$, extended precision:

| $Q$ | $\|R_Df\|^2/(q^2Q^3\alpha_0)$ | $\|L_Df\|^2/(Q^2\alpha_0)$ | $\|R_Df\|/\|L_Df\|$ | same ratio, rotations switched off |
|---|---|---|---|---|
| 10 | 22.67 | 5.25 | 0.657 | 0.578 |
| 40 | 9.19 | 5.20 | 0.840 | 0.5775 |
| 160 | 5.86 | 5.19 | 1.344 | 0.5774 |
| 640 | 5.03 | 5.19 | 2.490 | 0.5774 |
| 1280 | 4.89 | 5.19 | 3.473 | 0.5774 |

Fit: $\|R_Df\|^2\approx(4.75\,q^2Q^3+1.77\,Q^2)\alpha_0$, i.e. $\|R_D\|\gtrsim0.22\,Q^{3/2}$ (the proof gives $0.03$); $\|R_Df\|/\|L_Df\|\approx0.097\sqrt Q$.
With the rotations switched off (same eigenvalue dynamics, diagonal weight) the ratio is $1/\sqrt3$ for all $Q$: the extra
$\sqrt Q$ comes entirely from the rotations, as in the proof.

(c) *Cross terms.* $\min\tau(I,J)/(q^2Q\alpha_nr^{k-n})$ over all $I\in\mathcal S_n$ (up to 64 per generation) and descendants $J\subseteq I_{++}$
(including the extreme rotation paths): $1.78$ ($Q=10$, $N=14$), $1.95$ ($Q=50$, $N=14$); all positive. Predicted asymptotic
minimum $2\,(2-\frac1{r-1})$ = $1.78$ resp. $1.96$ (the proof drops the factor 2 by using $\alpha^\#_k\varepsilon_k\ge0$; proven bound $0.77$).

(d) *Full operator norms* on $L^2(W)$ (Lanczos on the space of functions constant on the pieces, which carries the norm):

| $Q$ | $N$ | $\|L_D\|/Q$ | $\|L_D\|/Q$, rotations off | $\|R_D\|/Q$ |
|---|---|---|---|---|
| 2.5 | 6, 9, 12, 15, 18 | 2.28, 2.81, 3.20, 3.48, 3.71 | 2.27, 2.80, 3.18, 3.47, 3.69 | – |
| 4 | 9, 12, 15, 18 | 2.29, 2.63, 2.91, 3.13 | – | 1.64, 1.88, 2.07 ($N\le15$) |
| 16 | 9, 12, 15 | 1.19, 1.40, 1.57 | – | 0.86, 1.01, 1.14 |
| 32 | 6, 9 | 0.66, 0.85 | – | 0.49, 0.62 |

$\|L_D\|\le3.7\,Q$ throughout (Corollary 2.5: $\le220\,Q$). The slow growth in $N$ is the same with rotations switched off
(diagonal weight, where scalar theory gives $\|L_D\|\lesssim Q$ uniformly in $N$), so it is a scalar truncation effect. The
$Q^{3/2}$ regime of $R_D$ needs $N\approx2Q$–$4Q$ generations ($6\cdot2^N$ pieces), out of reach for full norms; (b) covers it.

---------------------------------------------------------------------------------------------------------------------

## 5. Verdicts (level 1)

* **Claim 1 — VALID (reconstructed).** Mechanism: two-weight reformulation $f\mapsto L_{\mathcal S}(Vf)$, $L^2(V)\to L^2(W)$; Sawyer-type
  testing theorem of [BCTW] for well localized operators of radius 0; both testing conditions reduce to the local sums
  $F_Je=\sum_{I\in\mathcal S(J)}\mathbf 1_IV_Ie$; in $\|F_Je\|^2_{L^2(W)}$ the diagonal terms are $\le Q\,v_e(I)$ by $\mathbf A_2$, the cross terms are
  $\le CQ\,v_e(I)$ by (C); the sparse Carleson sum $\sum_{\mathcal S(J)}v_e(I)\le8Q\,v_e(J)$ holds because $[v_e]_{A_2}\le Q$. Result
  $\|L_{\mathcal S}\otimes I_2\|\le155\sqrt{1+C}\,Q$, stronger than claimed; both special cases have $C=1$.
* **Claim 2 — VALID, with the statement made precise:** $D$ = the stopping family of [DPTV] ($\mathcal S_{<N}$ or all of
  $\mathcal S^{\rm DPTV}$), $\mathcal S=D$ (½-sparse via the terminal grandchildren). Then $0\le R_Df\le2L_Df$, $[W]^{\rm dy}_{\mathbf A_2}\le Q$, and
  $\|R_D\otimes I_2\|_{L^2(W)}\ge0.03\,Q^{3/2}$ for $Q\ge10$, $\delta_0\le10^{-2}$, $N\ge4Q+2$, while $\|L_D\otimes I_2\|_{L^2(W)}\le220\,Q$ on the same
  weight. Mechanism: test function $W^{-1}a_0$; every cross term $|J_+|(V_{I_-}e,W_{J_+}V_{J_-}e)$ is positive, because the large
  entry $\approx q^2Q/\delta_k$ of $W_{J_+}V_{J_-}$ (from (3.1)) meets the angle $2\theta_n+\eta\ge0.87\,\delta_n$ between the frames of $I_-$ and
  $J$, which has the same sign for every $J$; summing over about $2Q\times2Q$ generations gives $q^2Q^3$. With $D$ read as all
  dyadic intervals the claim is **false** ($R\mathbf 1=\infty$ a.e.), so this precision is necessary.

## 6. Issues for the record

1. Claim 2 as stated leaves $D$ unspecified; with $D=\mathcal D$ it is false (§3.0). The correct choice is $D=\mathcal S=$ the
   [DPTV] stopping family; $E_I=I_{+-}\cup I_{--}$ (not $I_-$) witnesses sparseness.
2. Claim 1 holds with $\sqrt{1+C}$ in place of $(1+C)$; the constant $C'=155$ comes from $C(2)=72e$ in the matrix
   Carleson embedding theorem.
3. Claim 1 does not touch the open problem by itself: for general weights the best constant in (C) is not bounded by
   this argument (Remark 2.4).
4. The positivity of all cross terms for $R$ (no sign cancellation) is what makes $R$ simpler than the paraproduct $\Pi$ of
   [DPTV, Remark 5.6].
5. The weights of [DPTV] satisfy case (b) of Claim 1 on their stopping family, so the separation
   $\|R\otimes I_2\|\gtrsim Q^{1/2}\|L_{\mathcal S}\otimes I_2\|$ is witnessed on one weight and one sparse family.
