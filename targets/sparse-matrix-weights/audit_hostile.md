# Hostile audit (with literature-novelty duty) — sparse-matrix-weights (N031 / P114-Q2)

Curated by Paata Ivanisvili

Version audited: `constructor_A.md` as committed in `3d9856b` (sections 0–6, claims C1–C8, M1), with `code_A/`.
Sources checked against: BCTW = Bickel–Culiuc–Treil–Wick, arXiv:1611.06667 (TeX downloaded to `/tmp`, not saved in the repo);
DPTV = Domelevo–Petermichl–Treil–Volberg, arXiv:2402.06961 (TeX in `/tmp`); P114 = NPTV, `data/src/P114/main.tex`.

Status of this file: complete (verdicts in §8; scratch code and raw outputs in `code_audit/`).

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
- **Symmetry $\|R_{-+}\|=\|R_{+-}\|$: FALSE as stated (index set $\mathcal S_<$ of DPTV, weight truncated by Lemma 3.4).**
  - What is right: with $U$ = reflection fixing $a_{I^0}$, reversing $b_{I^0}$, one has $Ua_I=a_{\sigma I}$, $Ub_I=-b_{\sigma I}$, and
    $Ua_{I_\pm}=a_{(\sigma I)_\mp}$, $Ub_{I_\pm}=-b_{(\sigma I)_\mp}$ (DPTV (e:ab_pm 01), induction). On every generation whose halves are
    rotation children, $\sigma$ (swap of halves) intertwines the weight with $UWU$; terminal intervals go to terminal intervals with
    left/right preserved inside; Lemma 3.4 completions commute with conjugation by $U=U^*$.
  - What breaks: in the last generation $\mathcal S_N\subset\mathcal S_<$ the halves $I_\pm$ are themselves the two cells of the Lemma 3.4
    completion, $W|_{I_\pm}=\mathbf w^{1/2}(\mathrm{Id}\pm\Delta)\mathbf w^{1/2}$ with $\Delta=(\mathrm{Id}-(\mathbf w^{1/2}\mathbf v\mathbf w^{1/2})^{-1})^{1/2}\ge0$.
    This completion is **not** swap-symmetric (the heavy cell is always the right one). Swapping $I_\pm$ there gives
    $W\circ\sigma\neq UWU$; not swapping there means $C_\sigma$ maps the generation-$N$ part of $R_{-+}$ to itself, not to $R_{+-}$.
  - Size of the defect: on $I\in\mathcal S_N$, $\mathbf w^{1/2}\mathbf v\mathbf w^{1/2}=Q\,\mathrm{Id}$, so $\Delta=\sqrt{1-1/Q}\,\mathrm{Id}$ and the generation-$N$ pieces
    (disjoint supports) have norms exactly $\|W_+^{1/2}W_-^{-1/2}\|=\sqrt Q\,(1+\sqrt{1-1/Q})\approx2\sqrt Q$ (for $R_{-+}$) and its reciprocal
    $\approx1/(2\sqrt Q)$ (for $R_{+-}$).
  - Numerical confirmation (`code_audit/bruteforce_check.py`, explicit DPTV weight on $2^{2N+3}$ cells, $[W]^{dy}$ computed over **all**
    dyadic intervals; norms by dense SVD):

    | $Q,N,q$ | index set | $\|R_{-+}\|$ | $\|R_{+-}\|$ |
    |---|---|---|---|
    | $50,2,0.3$ | DPTV $\mathcal S_<$ (gens $1..N$) | 18.155314 | 8.688422 |
    | | gens $0..N-1$ (as in `code_A`) | 11.239721 | 11.239721 |
    | | gens $1..N-1$ | 8.688420 | 8.688420 |
    | | gen $N$ only | 14.071068 | 0.0711 |
    | $10^3,3,0.45$ | DPTV $\mathcal S_<$ | 103.43724 | 63.39667 |
    | | gens $1..N-1$ | 63.39667 | 63.39667 |
    | | gen $N$ only | 63.2297 | 0.0158 |
    | $10^4,3,0.1$ | DPTV $\mathcal S_<$ | 278.2125 | 149.1273 |
    | | gens $1..N-1$ | 149.1273 | 149.1273 |
    | | gen $N$ only | 199.995 | 0.0050 |

    ($\sqrt{50}(1+\sqrt{0.98})=14.0711$, $2\sqrt{10^4}\approx199.995$: the formula above.)
  - **Fix (minor, fully specified).** Define $\mathcal S'_<:=\bigcup_{0<n<N}\mathcal S_n$ (generations whose halves are rotation children) and take
    $\Pi,R_{\mp\pm},\mathcal S_\pm$ over $\mathcal S'_<$; let $\sigma$ swap halves only at generations $<N$. Then the symmetry proof is correct
    as written, and (b) follows: $\|\Pi_{\mathcal S'_<}\|\ge\|\Pi_{\mathcal S_<}\|-\sqrt Q$ (the generation-$N$ part of $\Pi$ has disjoint pieces, each of
    norm $\le\|\mathbb E_I\|_{L^2(W)}=\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|\le\sqrt Q$), so each of $\|R_{\mp\pm}\|_{\mathcal S'_<}\ge c_0Q^{3/2}-C_0Q-\sqrt Q\ge\frac{c_0}2Q^{3/2}$
    for large $Q$. Over DPTV's $\mathcal S_<$ itself both norms are then still $\ge c_0Q^{3/2}-C_0Q-3\sqrt Q$, but they are **not** equal.
    (Alternative fix: drop the equality and state $\max(\|R_{-+}\|,\|R_{+-}\|)\ge c_0Q^{3/2}-C_0Q$.)
  The main conclusion of Theorem C is unaffected.
- Part (c): kernels $0\le K_{R_{-+}}(x,y)=\sum_I\frac2{|I|}\mathbf 1_{I_+}(x)\mathbf 1_{I_-}(y)\le2\sum_{I\in\mathcal S}\frac1{|I|}\mathbf 1_I(x)\mathbf 1_I(y)=2K_{L_{\mathcal S}}(x,y)$.
  So "$R\le2L_{\mathcal S}$" is correct in the kernel (entrywise / positivity-preserving) sense, which is the sense relevant for
  "pointwise domination" $|Rf|\le2L_{\mathcal S}|f|$. Correct.
- Minor fix: in the statement of Theorem C, "truncated after finitely many generations" should read "truncated after the (finite, but
  $\gtrsim Q$) number of generations used in DPTV Lemma 5.1"; part (a) holds for every truncation, part (b) only for DPTV's.

Verdict (4): **VALID WITH FIXES**, conditional on DPTV Lemma 5.1 (I did not re-prove it). Fixes: (i) the equality
$\|R_{-+}\|=\|R_{+-}\|$ is false over DPTV's $\mathcal S_<$; use $\mathcal S'_<=\bigcup_{0<n<N}\mathcal S_n$ as above (or state the max); (ii) truncation depth
as in DPTV; (iii) say once which index set the numerics use (`code_A` uses generations $0..N-1$, for which the equality does hold).

## 5. Item (5): numerics

Re-runs of the constructor's code (single thread):
- `python3 tv_weight.py c,cm,cmq 8,16 5`: $\|L\|=24.883,\ 27.371,\ 27.791$ ($Q=8$) and $43.105,\ 45.707,\ 46.149$ ($Q=16$), identical to `RESULTS.md`.
- `python3 dptv_tree.py 1e6 2,4,8 0.45 L_S,L_S+,R_-+,Pi 80`: entries $2.8192,1.6209,2.8115,1.9747$ ($N=2$), $2.9849,1.3504,3.1719,2.1417$ ($N=4$),
  $3.3022,1.1910,4.0124,2.8494$ ($N=8$), identical. (The printed slopes at $N=8$ differ only because they are finite differences with respect to
  the previous $N$ of the run.)

Independent checks with my own code (`code_audit/bruteforce_check.py`: the DPTV weight built explicitly on $2^{2N+3}$ cells, with the
Lemma 3.4 completions; dense linear algebra):

| $Q,N,q$ | $[W]^{dy}$ over **all** dyadic intervals | max non-balance of $\langle W\rangle_J\langle V\rangle_J$, all $J$ | $\|L_{\mathcal S}\|$ dense / Gram formula | Lemma 4.1 identity error | $\max(K_R-2K_{L_{\mathcal S}})$ |
|---|---|---|---|---|---|
| $50,2,0.3$ | 50.000000 | $8\cdot10^{-15}$ | 16.67063841 / 16.67063841 | 0 | $-1.6\cdot10^{-2}$ |
| $10^3,3,0.45$ | 1000.000000 | $2\cdot10^{-12}$ | 93.04153529 / 93.04153529 (rel. diff. $3\cdot10^{-15}$) | 0 | $-3.9\cdot10^{-3}$ |

So: the truncated DPTV weight has $[W]^{dy}=Q$ exactly; it is balanced on every dyadic interval (§3); Proposition 1.1 is confirmed;
Lemma 4.1 and the kernel domination of Theorem C(c) are confirmed. The one discrepancy found is the $R_{\mp\pm}$ symmetry (§4), which
depends on the index set: `code_A` uses generations $0..N-1$, where the symmetry holds; DPTV's $\mathcal S_<$ is generations $1..N$.

Verdict (5): the numerics are reproducible and correctly labelled as evidence. Fix: state the index set used in §5.2.

## 6. Killer duty: tests of (X) on my own $2\times2$ weights

### 6.1 Tool: exact infinite-depth testing for self-similar two-child weights
`code_audit/ifs_testing.py` covers the DPTV geometry. The $\mathcal S$-children of $I$ are $I_{-+}=[\frac14,\frac12)$ and $I_{++}=[\frac34,1)$ (relative), with
$W(\varphi_i x)=A_i^{\mathsf T}W(x)A_i$. "Gadgets" sit on $I_{--}$ and $I_{+-}$: arbitrary admissible pairs $(w_j,v_j)$, realized by DPTV Lemma 3.4.
$\mathcal S$ is the set of all images of $I^0$ and is $\frac12$-sparse. The averages are exact fixed points
$\mathbf w=\frac14(w_1+w_2)+\frac14\sum A_i^{\mathsf T}\mathbf wA_i$ (similarly for $\mathbf v$). With
$X=\frac1{|I^0|}\int W\Phi$ and $Y=\frac1{|I^0|}\int\Phi W\Phi$, one has
$$X=\mathbf w\mathbf v+\tfrac14\textstyle\sum A_i^{\mathsf T}XA_i^{-\mathsf T},\qquad Y=\mathbf v\mathbf w\mathbf v+2\,\mathrm{Herm}\big(\mathbf v(X-\mathbf w\mathbf v)\big)+\tfrac14\sum A_i^{-1}YA_i^{-\mathsf T},$$
so $T_W^2=\lambda_{\max}(\mathbf v^{-1/2}Y\mathbf v^{-1/2})$. The dual uses $W\leftrightarrow V$ and $A_i\to A_i^{-\mathsf T}$. Splitting $Y$ into a diagonal part $D$
(the same equation without the Herm term) and a cross part $Z=Y-D$ gives (X) exactly.
- By congruence and scale invariance, the test at any $J\in\mathcal S$ equals the test at $I^0$. Intervals not in $\mathcal S$ give smaller ratios
  ($|J|\langle V\rangle_J\ge|K|\langle V\rangle_K$ for the $\mathcal S$-interval $K\subset J$).
- Hence $\max(T_W,T_V)=T_{loc}$ exactly, and by Theorem A, $T_{loc}\le\|L_{\mathcal S}\|\le K_2(2T_{loc}+24.4Q)$.
- Validation, with exact matches:
  - against explicit recursion over words: $T_W=6.1371$ by fixed point vs $6.1359$ at depth 16;
  - against brute force on realized truncated weights (`ifs_bruteforce.py`, depths 2–4): $[W]^{dy}$ over all dyadic intervals and the
    testing value at $I^0$ agree to all printed digits (e.g. $11.919911$ and $5.810439$).

### 6.2 Results (`killer_scan.py`, `killer_compare.py`, `killer_continue.py`, `killer_broad.py`; outputs `*.out` in `code_audit/`)
I maximized $T=\max(T_W,T_V)$ subject to $[W]^{dy}\le Q$ over 20 real parameters: general $A_1,A_2$, and gadgets of arbitrary orientation and
eccentricity. These families have non-normal $\langle W\rangle\langle V\rangle$ along chains with two $\mathcal S$-children.

| family | $Q=10$ | $30$ | $100$ | $300$ | $10^3$ | $3\cdot10^3$ | $10^4$ | $3\cdot10^4$ | $10^5$ |
|---|---|---|---|---|---|---|---|---|---|
| commuting optimum, $T/[W]^{dy}$ | 2.89 | 2.97 | 2.97 | 2.73 | 2.79 | | | | |
| general optimum, $T/[W]^{dy}$ | 2.95 | 2.99 | 3.23 | 3.49 | 3.61 | 3.68 | 3.71 | 3.72 | 3.71 |
| general optimum: (X)$/([W]^2\langle\mathbf ve,e\rangle)$ | 5.8 | 6.0 | 8.6 | 10.1 | 11.0 | 11.5 | 11.8 | 11.9 | 11.7 |

- The best branch has two nearly critical directions ($\rho_W\approx0.996$, $\rho_V\approx0.9999$), coupled by fixed small rotations
  ($\approx0.02$–$0.03$ rad, unchanged along the continuation). Its gain over commuting weights is a bounded factor ($\approx1.25$).
  The diagonal part stays $\approx2[W]^2$.
- Random restarts with equal budget (30 starts) give lower maxima (2.71 at $Q=100$, 1.92 at $Q=10^4$).
- Non-normality of $\langle W\rangle\langle V\rangle$ at $I^0$, measured by $\|PP^{\mathsf T}-P^{\mathsf T}P\|/\|P\|^2$, is $0.64$ and $0.23$ at the two broad-search
  optima.

**DP26 weights.** DP26 is Domelevo–Petermichl, arXiv:2611.29784, Nov. 2026, §3. Its real $2\times2$ weight
$W=\begin{pmatrix}p^{-1}+qb^2&-qb\\-qb&q\end{pmatrix}$ has two continuing grandchildren, and on it the alternating martingale multiplier grows like
$Q\sqrt{\log Q}$. I tested the Lerner operator of its active family $\mathcal I$, which is $\frac12$-sparse (`dp26_weight_test.py`,
`dp26_ifs.py`, `dp26_ifs_scan.py`).
- Truncated after $N\le18$ steps, with path-dependent biases (DP26's Bellman maximizers, which equal $a\equiv\frac14$ at these $N$), random
  or zero biases: $T_{loc}/[W]^{dy}\in[0.69,1.04]$ and $\|L_{\mathcal I}\|/[W]^{dy}\le1.27$ (Gram formula, $N\le8$), for $[W]^{dy}\le44$.
  Validated against brute force at $N=4$: $[W]^{dy}=10.329402$, $\|L_{\mathcal I}\|=8.449264$, both ways.
- With constant bias $a$ the untruncated weight is exactly self-similar. The congruences $S_B=\begin{pmatrix}1&0\\-B&1\end{pmatrix}$ and
  $\mathrm{diag}(p^{-1/2},q^{1/2})$ give $A_\omega=\begin{pmatrix}(2s)^{-1/2}&0\\-\omega\sqrt N\sqrt{2s(1+\omega a)}&\sqrt{2s(1+\omega a)}\end{pmatrix}$, and its
  $[W]^{dy}$ agrees exactly with the truncated computation (30.600 and 43.814 at $N=18$). Supremum over DP26's range $0\le a\le\frac14$
  (their §3, TeX line 558; 60-point log grid from $10^{-4}$, then refined):

  | $N$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^7$ |
  |---|---|---|---|---|---|---|
  | $[W]^{dy}$ at the best $a$ | $2.4\cdot10^2$ | $2.1\cdot10^3$ | $1.9\cdot10^4$ | $1.8\cdot10^5$ | $1.7\cdot10^6$ | $1.7\cdot10^7$ |
  | $\sup_aT/[W]^{dy}$ | 1.82 | 2.57 | 3.08 | 3.37 | 3.51 | 3.59 |

  - On the finer grid ($N=10^2,3\cdot10^2,\dots,10^7$) the increments shrink roughly geometrically, from $0.38$ to $0.031$ (a factor
    $\approx12$). The extrapolated plateau is $\approx3.7$. Growth like $\sqrt{\log Q}$ would shrink the increments only by a factor
    $\approx1.7$ over this range.
  - The optimal bias behaves like $a\approx1.6\,N^{-1/3}$; at $N=10^2$ it is the endpoint $a=\frac14$.
  - Each fixed $a$ saturates: $1.342$ for $a=0$, $\approx3.1$ for $a=0.1$, $2.53$ for $a=\frac14$.

**Conclusion on (X).** In every family tested, (X) is at most $12\,Q^2\langle\langle V\rangle_Je,e\rangle$ and $T_{loc}\le3.8\,Q$, saturating in $Q$ up to
$Q\sim10^7$. I found **no evidence of growth beyond $Q$**. Limits of this evidence:
- self-similar families have scale-independent geometry, so mechanisms with scale-dependent parameters (DPTV's $\theta_n$; DP26's
  path-dependent biases at $N\gg20$) are covered only partially;
- a $\sqrt{\log Q}$ effect could not be seen at the truncated sizes.
In DP26 the same geometry does produce $Q\sqrt{\log Q}$ for the alternating multiplier, so this is a meaningful but not decisive data point.

## 7. Literature and novelty

Searches were run on 2026-12-07.
- arXiv API, newest first:
  - `all:"matrix weights" AND all:sparse`; `all:"matrix weight" AND all:sparse AND all:lower`; `all:"convex body" AND all:sparse AND all:matrix`;
  - `abs:"positive sparse" AND abs:matrix`; `abs:"matrix weight(s)" AND abs:"lower bound"`; `abs:"matrix weighted" AND abs:sparse`;
  - `abs:"matrix A_2" AND abs:sparse`; `abs:"A_2 conjecture" AND abs:matrix`; `abs:Lerner AND abs:matrix AND abs:weight`;
  - `au:Treil|Volberg|Petermichl AND abs:matrix`; `au:Domelevo`; `au:Skreb`; IKP; Culiuc–Treil; Bickel–Wick.
- Citation graphs (Semantic Scholar API), with all 2023–2026 titles screened and about 15 abstracts read: 88 works cite P114 = NPTV
  (arXiv:1701.01907), 28 cite DPTV (arXiv:2402.06961), and 9 cite BCTW (arXiv:1611.06667).
- OpenAlex `filter=cites:<Wid>`, with all 2025–2026 titles screened: 93 works cite NPTV (W2577805260), 46 cite DPTV (W4391831401),
  and 2 cite Treil–Volberg 2025 (W4407986412): the Cruz-Uribe survey, and Li–Liang–Shen–Wick, "Commutators with two matrix weights",
  arXiv:2609.17054. I also read the abstracts of three titles not in the Semantic Scholar list: that one, the Bu–Yang–Yuan–Zhao survey
  (2026), and Bownik–Cruz-Uribe, "Extrapolation and factorization of matrix weights" (2026). None concerns lower bounds for sparse
  operators.
- Web searches: Treil–Volberg 2025; the 9ECM survey on the matrix $\mathbf A_2$ conjecture; the Cruz-Uribe survey (arXiv:2508.13352);
  "positive operator dominated by sparse, matrix weight, 3/2"; "Sharp matrix-weighted Doob inequalities".

Findings.
- **No work found gives a lower bound $\gg Q$ for the plain sparse operator $L_{\mathcal S}\otimes I_d$, or an upper bound better than $Q^{3/2}$
  ($d=2$).**
  - The upper bound is Bickel–Wick (arXiv:1503.06493, Thm 1.4) and Isralowitz–Kwon–Pott (arXiv:1507.04032).
  - Treil–Volberg, Adv. Nonlinear Stud. 25 (2025), no. 2, 285–297, gives $Q^{3/2}$ for the *weight-dependent* operator
    $\widetilde L_{\mathcal E,W}f=\sum\langle W^{-1}\rangle_I\langle Wf\rangle_I\mathbf 1_{E_I}$.
  - The Cruz-Uribe survey sentence "This bound is also the best possible for sparse operators: see Treil and Volberg" refers to that operator.
    It does not settle N031, and NOTE.md is right on this point.
- **Most relevant new item: DP26 = Domelevo–Petermichl, arXiv:2611.29784 (22 Nov 2026).** For real $2\times2$ weights:
  - every scalar martingale multiplier is $\lesssim Q\sqrt{1+\log Q}$;
  - the alternating one is $\gtrsim Q\sqrt{\log Q}$, on a weight with two continuing grandchildren;
  - for $3\times3$ the alternating one is $\gtrsim Q^{3/2}$;
  - a corollary: the sibling Haar swap is $\lesssim Q\sqrt{\log Q}$.

  It does not treat $L_{\mathcal S}$ (no mention of sparse or Lerner operators outside the bibliography), and it anticipates none of items
  (1)–(4). It matters for the target:
  - it exhibits a third regime $Q\ll Q\sqrt{\log Q}\ll Q^{3/2}$ for $2\times2$ dyadic operators, so linearity is not the default guess for M1;
  - its Schur-complement parametrization and its summation estimate over arbitrary subfamilies of a stopping tree are the closest
    existing technology for (X);
  - the dimension matters ($d=2$ vs $d\ge3$). NOTE.md (c) says "$d=2$ suffices for a negative answer", which is true by embedding.
    For martingale multipliers, however, DP26 shows that $d=2$ is strictly better than $d\ge3$. A counterexample for $L_{\mathcal S}$ may
    therefore need $d\ge3$, and the lower-bound search (and M1, stated for $2\times2$) should not be confined to $2\times2$. DP26 is for
    real weights.

  Recommendation: add DP26 to NOTE.md (known results) and to constructor §6.
- Other 2025–2026 items screened, none bearing on items (1)–(4):
  - Domelevo–Kakaroumpas–Petermichl–Treil–Volberg, Poisson $\mathbf A_2$ (arXiv:2605.19637);
  - Jiao–Quan–Wu–Xie, matrix $A_p$ conjecture (arXiv:2609.14584);
  - Bu–Yang–Yuan, convolution CZO lower bounds for $m\ge3$ (arXiv:2609.33560), and weak type (arXiv:2611.22671);
  - Laukkarinen–Lorist, sparse implies convex body (arXiv:2608.24802);
  - Cen (arXiv:2610.40820); Cruz-Uribe–Laukkarinen–Moen (arXiv:2607.18175); Hong–Yin (arXiv:2610.29118);
  - Chen–Jiao–Quan–Wu, Doob (Trans. AMS 2026) and square functions (arXiv:2605.09372);
  - Benito-de la Cigoña et al. (arXiv:2506.15570); Claro et al. (arXiv:2511.07839); Yang–Yuan–Zhang (arXiv:2609.34403);
  - Hytönen (arXiv:2402.10630); Fladung–Petermichl (arXiv:2509.09491).
  
  Older: Culiuc–Treil (arXiv:1508.01716); Nazarov–Petermichl–Škreb–Treil (arXiv:2201.10337); Domelevo–Petermichl–Škreb
  (arXiv:1906.08715, failure of the matrix bilinear embedding).
- DPTV status: still arXiv:2402.06961; two of its authors cite it as a preprint in November 2026 (DP26). I found no journal version.
  This replaces my earlier wording.

Novelty per item:
- **(1) Gram identity: PARTLY KNOWN.** It is an elementary consequence of $\|XY^*\|^2=\rho(X^*XY^*Y)$. The one-term case
  $\|\mathbb E_I\|_{L^2(W)}=\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|$ is standard (Treil–Volberg 2025, §1.1; NPTV). I found no explicit statement for
  families, but it is routine.
- **(2) Testing reduction: PARTLY KNOWN.** It is a direct corollary of BCTW Thm 4.1 and Lemma 3.6, and BCTW §4.3 itself says that for finitely
  many terms the theorem reduces the problem to the testing conditions. DPTV §5 splits $\|\Pi(W^{-1}\mathbf 1e)\|^2$ into the same diagonal sum,
  which they call "known" to be bounded, plus cross terms that carry the lower bound. Explicit constants, the ancestor Lemma 2.2, and the clean
  statement "the question is exactly (X)" are new as formulated, but of modest novelty.
- **(3) Theorem B, $(H_C)$, balanced and commuting criteria, Cor. 3.3: NEW AS FAR AS WE CAN TELL.** No statement of $(H_C)$ or of the
  balanced-average criterion was found. The observation that the DPTV weight is balanced on every dyadic interval is implicit in DPTV's
  formulas but not stated there.
- **(4) Theorem C: NEW AS FAR AS WE CAN TELL.** It is a short corollary of DPTV Lemma 5.1, Corollary 3.3 and Lemma 4.1. Closest prior
  statements:
  - BCTW §2.1.1, the suspicion that bounds for $T_{|a|}$ need not give bounds for $T_a$;
  - Treil–Volberg 2025, a weight-dependent positive operator with $Q^{3/2}$;
  - DPTV §6, positive pieces with disjoint supports bounded by $Q$.

  I found no fixed positive kernel operator $R\le2L_{\mathcal S}$ with $\|L_{\mathcal S}\|\lesssim Q\ll Q^{3/2}\lesssim\|R\|$ on one weight in the
  literature.

## 8. Verdicts

| item | verdict | novelty |
|---|---|---|
| (1) $\|L_{\mathcal S}\|^2=\rho(G_WG_V)$ | **VALID** | PARTLY KNOWN (elementary) |
| (2) BCTW reduction to (LT); only (X) can exceed $Q^2$ | **VALID** | PARTLY KNOWN |
| (3) Theorem B under $(H_C)$; commuting, balanced, DPTV families | **VALID** | NEW AS FAR AS WE CAN TELL |
| (4) Theorem C ($R\le2L_{\mathcal S}$, $\|R\|\gtrsim Q^{3/2}$; conditional on DPTV Lemma 5.1) | **VALID WITH FIXES** | NEW AS FAR AS WE CAN TELL |
| (5) numerics | reproducible; evidence only | — |

Required fixes, all minor and fully specified.
- **F1 (Theorem C(b)).** $\|R_{-+}\|=\|R_{+-}\|$ is false over DPTV's $\mathcal S_<$ for the Lemma-3.4-truncated weight. Either define $\Pi,R_{\mp\pm},\mathcal S_\pm$ over
  $\mathcal S'_<=\bigcup_{0<n<N}\mathcal S_n$ (then the reflection proof is correct, and the generation-$N$ part costs $\le\sqrt Q$ in $\|\Pi\|$),
  or replace the equality by $\max(\|R_{-+}\|,\|R_{+-}\|)\ge c_0Q^{3/2}-C_0Q$. See §4 for the numbers.
- **F2 (Theorem C statement).** Use the truncation depth of DPTV Lemma 5.1 ($\gtrsim Q$ generations); part (a) holds for every truncation.
- **F3 (§5.2 and Cor. 3.3).** State the index sets ($\mathcal S_<$ vs generations $0..N-1$ in `code_A`).
- Optional:
  - one sentence on BCTW's $\mathbb Z$-indexed filtration (§2.1);
  - the strengthening that every dyadic interval of the DPTV weight is balanced (§3);
  - add DP26 to the known results and to the M1 discussion (§7).

(X) / M1: still open. No counterexample was found, and the evidence is as in §6.

Note, read after this audit was complete: `AUDIT.md` records a blind reconstruction that reports a direct lower bound
$\|R\otimes I_2\|\ge0.03\,Q^{3/2}$ for a positive operator $R\le2L_{\mathcal S}$ on the DPTV weight, obtained by testing on $W^{-1}a_{I^0}$. If
adopted, Theorem C(b) would no longer depend on DPTV Lemma 5.1 or on the symmetry step that F1 corrects. I have not checked that argument.

Status: complete (last saved 2026-12-07 11:03 UTC).
