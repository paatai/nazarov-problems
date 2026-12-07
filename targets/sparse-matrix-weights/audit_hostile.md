# Hostile audit (with literature-novelty duty) — sparse-matrix-weights (N031 / P114-Q2)

Curated by Paata Ivanisvili

Version audited: `constructor_A.md` as committed in `3d9856b` (sections 0–6, claims C1–C8, M1), with `code_A/`.
Sources checked against: BCTW = Bickel–Culiuc–Treil–Wick, arXiv:1611.06667 (TeX downloaded to `/tmp`, not saved in the repo);
DPTV = Domelevo–Petermichl–Treil–Volberg, arXiv:2402.06961 (TeX in `/tmp`); P114 = NPTV, `data/src/P114/main.tex`.

Status of this file: work in progress (saved incrementally).

---

## 0. Numbering of the cited theorems (checked)

- BCTW TeX sets `\setcounter{section}{-1}` (introduction is §0), theorems are numbered within sections with a shared counter.
  Hence: Lemma 3.6 = `lem:well` (big Haar shift structure ⇒ well localized), Theorem 4.1 = `well-loc-rel` (main testing theorem),
  Theorem 5.5 = `cet` (matrix Carleson embedding, $B\le A\le C(d)B$), Remark after 5.5: $C(d)=e\,d^3(d+1)^2$; the example
  $T_a=\sum a_Q\mathbb E_Q$ and the remark "we suspect that this is not true" are in §2.1.1. All citations in constructor A match.
- DPTV: Lemma 3.1 = `l:A2_LMI_prelim`, Lemma 3.2 = `l:A2_LMI`, Lemma 3.4 = `l:stop`, §4.5 = complete construction,
  Lemma 5.1 = `l:para lower bound`. Matches.
- P114: Lemma 4.1 = `a2` ($\int_QM_Qw\le4[w]_{A_2^{\mathcal D}}w(Q)$), (trivA) = (4.2), Theorem 4.2 = `RH`
  ($0<\delta\le 2^{-N-1}/[w]_{A_\infty^{\mathcal D}}$ ⇒ $\langle w^{1+\delta}\rangle_Q\le2\langle w\rangle_Q^{1+\delta}$; $N=1$ gives
  $\delta\le1/(4[w])$ as used in (T4)), Lemma 4.4 = `l:vec-sc-A_2`. Matches.

## 1. Item (1): Gram-matrix identity (Prop. 1.1, Cor. 1.2)

Checked line by line.
- $B:\mathbb C^{dn}\to L^2$, $B(x_I)=\sum|I|^{-1/2}\mathbf 1_Ix_I$, $B^*f=(|I|^{-1/2}\int_If)_I$, $BB^*=L_{\mathcal S}$: correct.
- $\|T\|_{L^2(W)}=\|W^{1/2}TW^{-1/2}\|_{L^2}$ (unitary $f\mapsto W^{1/2}f$); $X=W^{1/2}B$, $Y=W^{-1/2}B$ bounded because
  $\|W^{1/2}\mathbf 1_Ix\|^2=\int_I\langle Wx,x\rangle<\infty$ ($W\in L^1$), same for $V$. Correct.
- $\|XY^*\|^2=\|YX^*XY^*\|=\rho(YX^*XY^*)=\rho(X^*X\,Y^*Y)$ (nonzero spectra of $AB$, $BA$ agree; here everything is finite rank). Correct.
- $(B^*WB)_{IJ}=|I|^{-1/2}|J|^{-1/2}\int_{I\cap J}W=\frac{|I\cap J|}{\sqrt{|I||J|}}\langle W\rangle_{I\cap J}$. Correct.
- Meaning of $\rho$: spectral radius; $G_W,G_V\ge0$, so $\rho(G_WG_V)=\lambda_{\max}(G_V^{1/2}G_WG_V^{1/2})$. $V=W^{-1}$ is used only in
  the unitary $W^{\pm1/2}$ step. Correct.
- Remarks (a)–(c): nested-or-disjoint ⇒ only $\mathcal S$-averages enter; symmetry $W\leftrightarrow V$ ($\rho(G_WG_V)=\rho(G_VG_W)$);
  congruence $W\mapsto A^*WA$ gives $G_W\mapsto(I\otimes A^*)G_W(I\otimes A)$, $G_V\mapsto(I\otimes A^{-1})G_V(I\otimes A^{-*})$, a similarity of
  $G_WG_V$; block bound in (c) from $|J|\langle V\rangle_J\le|I|\langle V\rangle_I$. All correct.
- Cor. 1.2: $T=B_bB_a^*$, same proof. The example $a=\mathbf 1_A|B|^{1/2}|A|^{-1}$, $b=\mathbf 1_B|B|^{-1/2}$ gives $\langle f\rangle_A\mathbf 1_B$. Correct
  (for real $a_k,b_k$; for complex ones the pairing must be sesquilinear, irrelevant here).

Verdict (1): **VALID**. Numerical cross-check: see §5 below.

## 2. Item (2): testing reduction (Prop. 2.1), ancestors (Lemma 2.2), Theorem A, reduction to (X)

### 2.1 The exact BCTW statement used
BCTW Theorem 4.1: if $T_{\mathbf W}$ is well localized of radius $r$ from $L^2(\mathbf W)$ to $L^2(\mathbf V)$, then
$\|T_{\mathbf W}\|\le(C(d)^{1/2}+\tfrac12)(\mathfrak T_1+\mathfrak T_1^*)+(r+1)^{1/2}(\mathfrak T_2+\mathfrak T_2^*)$ with
(i) $\|\mathbf 1_QT_{\mathbf W}\mathbf 1_Qe\|_{L^2(\mathbf V)}\le\mathfrak T_1\|\mathbf 1_Qe\|_{L^2(\mathbf W)}$, (ii) the same on
$D_Q^{\mathbf W,r}=\{\sum_{R\in\mathrm{Ch}^rQ}\Delta^{\mathbf W}_Rf:f\in\mathcal L\}$, and the duals. Lemma 3.6: an operator with the structure of a
generalized big Haar shift of complexity $r$ (finitely many blocks $T_Q$, each an integral operator with bounded kernel supported in
$Q\times Q$ and constant on $R\times S$, $R,S\in\mathrm{Ch}^{r+1}Q$) gives a well localized $T_{\mathbf W}$ of radius $r$ for arbitrary
matrix measures (finite on atoms). BCTW's own text (§4.3, "Remarks about norm dependence on the $A_2$ characteristic") says
that for finitely many terms the theorem "reduces the problem to finding the optimal estimate in the testing condition (i) and its dual".

Application in Prop. 2.1 (checked):
- Input measure $V\,dx$, output $W\,dx$; $T_{\mathbf V}f=L_{\mathcal S}(Vf)$; $f\mapsto Vf$ is unitary $L^2(V)\to L^2(W)$
  ($\langle WVf,Vf\rangle=\langle Vf,f\rangle$), so $\|T_{\mathbf V}\|=\|L_{\mathcal S}\|_{L^2(W)}$. Correct.
- Kernel of $\mathbb E_I$ is $|I|^{-1}\mathbf 1_{I\times I}$: bounded, supported in $I\times I$, constant on $I\times I$ ⇒ $r=0$. Correct.
- Adjoint $g\mapsto L_{\mathcal S}(Wg)$ ($L^2(W)\to L^2(V)$), i.e. the same problem with $W\leftrightarrow V$. Correct.
- $\mathfrak T_1\le\mathfrak T$ (drop $\mathbf 1_Q$); $D_Q^{\mathbf V,0}=\{\Delta^{\mathbf V}_Qf\}$ consists of functions supported on $Q$ and constant on
  its two children, so $\mathfrak T_2\le\sqrt2\,\mathfrak T$ by the triangle inequality and orthogonality of disjointly supported
  pieces in $L^2(V)$. Correct. Constant $K_d=C(d)^{1/2}+\frac12+\sqrt2$; $C(2)\le 72e<196$, $K_2\le15.92$. Correct.
- Lower bound $\mathfrak T\le\|L_{\mathcal S}\|_{L^2(W)}$, $\mathfrak T^*\le\|L_{\mathcal S}\|_{L^2(V)}=\|L_{\mathcal S}^*\|_{L^2(W)}=\|L_{\mathcal S}\|_{L^2(W)}$. Correct.
- Minor point (not an error): BCTW's filtration is indexed by $n\in\mathbb Z$; on $I^0$ one takes $\mathcal D_n=\{I^0\}$ for $n\le0$
  (BCTW §1.2, second example, explicitly allows repeated atoms). Repeated copies of $I^0$ have a single child, so
  $\Delta^{\mathbf W}=0$ there and the testing constants are those of $I^0$. Worth one sentence.

### 2.2 Lemma 2.2 (ancestors)
Every step re-derived:
- $\mathbb E_I(V\mathbf 1_Je)=\frac{|J|}{|I|}\langle V\rangle_Je\,\mathbf 1_I$ for $I\supsetneq J$; chain sum with $c_{I'}=c_I|I|/|I'|$ (equality) and
  $\sum_{I'\supsetneq I}|I|/|I'|\le1$ gives the factor 3. Correct.
- (T1) A₂ step; (T2) $[v_x]_{A_2^{\mathcal D}}\le Q$ — I re-proved it directly for complex $x$: $v_x^{-1}\le\langle Wy,y\rangle/|\langle x,y\rangle|^2$,
  take $y=\langle W\rangle_I^{-1}x$. Correct.
- (T3)+(T4) with $\delta=1/(16Q)$, Hölder: $v_x(J)\le2^{1/(1+\delta)}t^{\delta/(1+\delta)}v_x(I)\le2t^{\delta'}v_x(I)$, $\delta'\ge1/(17Q)$.
  Operator monotonicity of inversion turns $V(J)\le2t^{\delta'}V(I)$ into $V(I)^{-1}\le2t^{\delta'}V(J)^{-1}$. Correct.
- Assembly: $6Q|J|\langle\langle V\rangle_Je,e\rangle\sum_{k\ge1}2^{-k/(17Q)}\le\frac{102}{\ln2}Q^2|J|\langle\langle V\rangle_Je,e\rangle$; $\sqrt{147.2}<12.2$. Correct.

### 2.3 Theorem A, Lemma 2.3, expansion (2.1), reduction to (X)
- $\Phi_Je=L_{\mathcal S(J)}(V\mathbf 1_Je)$ and $\mathcal S(J)$ is sparse ⇒ $T_{loc}\le N_d(Q)$. Upper bound: triangle inequality
  $\mathfrak T\le T_{loc}+12.2Q$, same for $V$ ($[V]^{dy}=[W]^{dy}$). Correct.
- (2.1): diagonal $|I|\langle M_I\langle V\rangle_I^{1/2}e,\langle V\rangle_I^{1/2}e\rangle$, cross terms
  $2\mathrm{Re}\,|I'|\langle\langle W\rangle_{I'}\langle V\rangle_{I'}e,\langle V\rangle_Ie\rangle$ for $I'\subsetneq I$. Correct.
- Lemma 2.3: $M_I\le Q$; $v_e(I)\le\eta^{-1}\int_{E_I}M_Jv_e$; (T3). Correct.
- Equivalence "(X) for $W$ and $V$ with $CQ^{2\alpha}$ ⇔ $N_2(Q)\lesssim Q^\alpha$" ($\alpha\ge1$): ⇒ by Lemma 2.3 + Theorem A;
  ⇐ because the diagonal part is $\ge0$, so (X) $\le\|\Phi_Je\|^2_W\le N^2v_e(J)$. Correct.

Verdict (2): **VALID** (one optional sentence on BCTW's $\mathbb Z$-indexed filtration).

## 3. Item (3): Theorem B, Corollaries 3.1–3.3

- Theorem B: cross term $=|I'|\langle\mathrm{Re}(\langle V\rangle_I\langle W\rangle_{I'}\langle V\rangle_{I'})e,e\rangle$ (uses $\langle V\rangle_I=\langle V\rangle_I^*$);
  $\sum_{I'\in\mathcal S(I)\setminus\{I\}}|I'|\le(\eta^{-1}-1)|I|$; then Lemma 2.3. Constants: $T^2_{loc}\le4\eta^{-1}(1+2C(\eta^{-1}-1))Q^2$;
  $\eta=\frac12$, $C=1$, $d=2$: $15.92\,(4\sqrt6+24.4)=544.4\le545$. All correct. Only the scalar Lemma 2.3 is used for the testing
  interval $J$, which need not belong to $\mathcal S$. Correct.
- Cor. 3.1 (commuting): simultaneous diagonalization; $w_j(I')v_j(I')$ are eigenvalues of $M_{I'}$, in $[1,Q]$. Correct.
- Cor. 3.2 (balanced): $\langle W\rangle_{I'}\langle V\rangle_{I'}=\lambda_{I'}\mathrm{Id}$ ⇒ also $\langle V\rangle_{I'}\langle W\rangle_{I'}=\lambda_{I'}\mathrm{Id}$, both
  conditions of $(H_1)$ hold with equality-type identities, $\lambda_{I'}\le Q$. Correct.
- Cor. 3.3 (DPTV families), checked against DPTV §4:
  - on $I\in\mathcal S_n$: $\langle V\rangle_I=\alpha_naa^*+\beta_nbb^*$, $\langle W\rangle_I=\beta_n^\#aa^*+\alpha_n^\#bb^*$, $\alpha_n\beta_n^\#=\alpha_n^\#\beta_n=Q$
    ⇒ product $Q\,\mathrm{Id}$. Correct.
  - on $I_\pm$ (DPTV (e:Ave W), (e:wt alpha beta 02), (e:s)): product $=\tilde\alpha_n\tilde\beta_n^\#a_\pm a_\pm^*+\tilde\beta_n\tilde\alpha_n^\#b_\pm b_\pm^*=s_nQ\,\mathrm{Id}$.
    I re-derived $s_n=\frac{(1-q^2)(1-q^2x^2)}{(1-q^2x)^2}$, $x=\beta_n/\alpha_n$, and $1-q^2\le s_n\le1$
    (since $(1-q^2)(1-q^2x^2)-(1-q^2x)^2=-q^2(1-x)^2$). Correct. I also re-checked the martingale identities of the rotation step.
  - sparseness bookkeeping ($\mathcal S$: $E_I=I_{+-}\cup I_{--}$; $\mathcal S_\pm$: $E=I_{\pm-}$; union: $\frac14$-sparse). Correct.
  - **Strengthening (recommended addition).** On the DPTV weight *every* dyadic interval is balanced: stopping intervals
    ($Q\,\mathrm{Id}$), rotation children ($s_nQ\,\mathrm{Id}$), terminal intervals $J_-$ (eigenvalue pairs $((2-r)\tilde\alpha_n,(2-\frac1{s_nr})\tilde\beta^\#_n)$
    and $((2-\frac1{s_nr})\tilde\alpha^\#_n,(2-r)\tilde\beta_n)$ in the common basis, product $(2s_n-\frac1r)\mathrm{Id}$), and all subintervals of the
    Lemma 3.4 completions ($W$ constant, product $\mathrm{Id}$). Hence Corollary 3.2 gives $\|L_{\mathcal F}\|_{L^2(W)}\le c_\eta Q$ for **every**
    $\eta$-sparse $\mathcal F\subset\mathcal D$ on the DPTV weight, not only for the four listed families.
  - Notation (minor fix): DPTV define $\mathcal S_<:=\mathcal S\setminus\{I^0\}=\bigcup_{n>0}\mathcal S_n$ (TeX line 1570), while `code_A/dptv.py`
    uses "generations $<N$" (`Sl`, comment "includes $I^0$; harmless"). The identity of Lemma 4.1 holds for any index set, so nothing breaks,
    but the text should say once that $\mathcal S_<$, $\mathcal S_\pm$, $R_{\mp\pm}$ are taken over DPTV's $\mathcal S_<$ (the same set as in $\Pi$),
    and that the numerics use a slightly different index set.

Verdict (3): **VALID** (with the optional strengthening and the notational fix).

## 4. Item (4): Theorem C

What is used from DPTV: (a) the explicit averages of §4.5 on $\mathcal S$ and on $I_\pm$ (balance, for part (a));
(b) $[W]^{dy}_{\mathbf A_2}\le Q$ for the truncated weight (LMI at each step + Lemma 3.4); (c) Lemma 5.1 exactly as stated:
for the weight of §4 (truncated after *sufficiently many* generations — DPTV: "will keep finitely many terms that give us the desired
lower bound"), all large $Q$, all sufficiently small $\delta_0$, and $f=\mathbf 1_{I^0}W^{-1}e$, $e=a_{I^0}$ or $a_{I^0}+b_{I^0}$:
$\|\Pi f\|_{L^2(W)}\gtrsim Q^{3/2}\|f\|_{L^2(W)}$, $\Pi f=\sum_{I\in\mathcal S_<}\langle f\rangle_I(\mathbf 1_{I_+}-\mathbf 1_{I_-})$. Only the resulting
norm bound $\|\Pi\|\ge c_0Q^{3/2}$ is used; the test function plays no role.

Checks:
- Lemma 4.1: $\langle f\rangle_I=\frac12(\langle f\rangle_{I_+}+\langle f\rangle_{I_-})$ ⇒ $\Pi=\frac12(L_{\mathcal S_+}-L_{\mathcal S_-}+R_{-+}-R_{+-})$. Correct.
- Part (b): $\|R_{-+}\|+\|R_{+-}\|\ge2c_0Q^{3/2}-2C_0Q$. Correct.
- Symmetry $\|R_{-+}\|=\|R_{+-}\|$: I checked the sign bookkeeping by induction: with $U$ = reflection fixing $a_{I^0}$, reversing $b_{I^0}$,
  $Ua_I=a_{\sigma I}$, $Ub_I=-b_{\sigma I}$ for all $I$, and $Ua_{I_\pm}=a_{(\sigma I)_\mp}$, $Ub_{I_\pm}=-b_{(\sigma I)_\mp}$ from DPTV (e:ab_pm 01).
  $\sigma$ is the binary-tree automorphism that swaps the children exactly at $\mathcal S$-nodes; it maps $\mathcal S\to\mathcal S$,
  $I_{\pm+}\to(\sigma I)_{\mp+}$, terminal to terminal (left/right preserved inside), and the Lemma 3.4 completion is equivariant under
  conjugation by $U=U^*$ (functional calculus). $C_\sigma$ is an isometry $L^2(W\circ\sigma)\to L^2(W)$ and $C_\sigma R_{-+}C_\sigma^{-1}=R_{+-}$.
  Correct. (Not needed for the main conclusion: without it, one of $R_{\mp\pm}$ is $\ge c_0Q^{3/2}-C_0Q$ and both are dominated by $2L_{\mathcal S}$.)
- Part (c): kernels $0\le K_{R_{-+}}(x,y)=\sum_I\frac2{|I|}\mathbf 1_{I_+}(x)\mathbf 1_{I_-}(y)\le2\sum_{I\in\mathcal S}\frac1{|I|}\mathbf 1_I(x)\mathbf 1_I(y)=2K_{L_{\mathcal S}}(x,y)$.
  So "$R\le2L_{\mathcal S}$" is correct in the kernel (entrywise / positivity-preserving) sense, which is the sense relevant for
  "pointwise domination" $|Rf|\le2L_{\mathcal S}|f|$. Correct.
- Minor fix: in the statement of Theorem C, "truncated after finitely many generations" should read "truncated after the (finite, but
  $\gtrsim Q$) number of generations used in DPTV Lemma 5.1"; part (a) holds for every truncation, part (b) only for DPTV's.

Verdict (4): **VALID WITH FIXES** (two wording fixes: truncation depth; definition of $\mathcal S_<$), conditional on DPTV Lemma 5.1
(an unrefereed-as-far-as-we-know 2024 preprint whose main result is widely cited; I did not re-prove Lemma 5.1).

(Sections 5–8 — numerics re-run, killer tests of (X), literature — follow.)
