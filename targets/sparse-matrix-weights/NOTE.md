# N031 / P114-Q2 — matrix-weighted bounds for the positive (Lerner) sparse operator

Locked note (note-writer, first wave). Constructor A: `constructor_A.md` (code in `code_A/`).

## 1. Source (verbatim, with location)

F. Nazarov, S. Petermichl, S. Treil, A. Volberg, *Convex body domination and weighted estimates with matrix weights*,
Adv. Math. 318 (2017) 279–306, arXiv:1701.01907 (TeX: `data/src/P114/main.tex`). §6 "Some remarks", item (i), p. 22 of the
arXiv PDF (TeX lines 2049–2052):

> There are several speculations here.
> \begin{enumerate}
> \item Estimates are very rough, they do not use any intricacies of the matrix case. We do not use any matrix Carleson
> embedding theorems here. But we still cannot get a better estimate even for a simple sparse operator (like
> $V^{1/2}L W^{1/2}$, where $L$ is the usual scalar sparse operator).

Problem sheet: `problems/N031-better-matrix-weighted-estimates-for-positive-sp/problem.tex`; catalogue `catalog/papers/P114.md`
(P114-Q2); openness block `catalog/openness/A2_weights.md`, "### P114-Q2" (status STILL OPEN, checked 2026-12-06).

## 2. Precise statement

Notation. $d\ge2$; a $d\times d$ matrix weight $W$ on $I^0=[0,1)$ (positive definite a.e., $W,W^{-1}\in L^1$); $V:=W^{-1}$.
$\|f\|_{L^2(W)}^2=\int\langle Wf,f\rangle$. $\mathcal D$ = dyadic subintervals of $I^0$; $\langle f\rangle_I=|I|^{-1}\int_If$.
Dyadic characteristic $[W]^{dy}_{\mathbf A_2}=\sup_{I\in\mathcal D}\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|^2$
(equivalently $\langle V\rangle_I\le Q\langle W\rangle_I^{-1}$ for all $I$; and always $\langle V\rangle_I\ge\langle W\rangle_I^{-1}$, DPTV Lemma 3.2).
$\mathcal S\subset\mathcal D$ is $\eta$-sparse if there are pairwise disjoint $E_I\subset I$ ($I\in\mathcal S$) with $|E_I|\ge\eta|I|$
(equivalently, up to constants, $\Lambda$-Carleson: $\sum_{I\in\mathcal S,I\subset J}|I|\le\Lambda|J|$; P114 §2.1.1).
$L_{\mathcal S}f=\sum_{I\in\mathcal S}\langle f\rangle_I\mathbf 1_I$ acting coordinatewise on $\mathbb C^d$-valued $f$
(i.e. $L_{\mathcal S}\otimes I_d$). Note $L_{\mathcal S}=\sum_{I\in\mathcal S}\mathbb E_I$, $\mathbb E_If=\langle f\rangle_I\mathbf 1_I$.

$$N_d(Q):=\sup\{\|L_{\mathcal S}\|_{L^2(W)\to L^2(W)}:\ \mathcal S\ \tfrac12\text{-sparse},\ \mathcal S\subset\mathcal D\text{ finite},\ [W]^{dy}_{\mathbf A_2}\le Q\}.$$

**Question (dyadic form, the one attacked).** Is $N_2(Q)\lesssim Q^{\alpha}$ for some $\alpha<3/2$ (ideally $\alpha=1$)? Equivalently,
determine $\alpha^*:=\limsup_{Q\to\infty}\log N_2(Q)/\log Q\in[1,3/2]$.

Interpretation choices / ambiguities. (a) The source's "simple sparse operator" means "the plain scalar Lerner operator" $L$,
not "simple family" in the sense of P114 §5.3 (for which the linear bound is already Lemma 5.7). (b) We use the *dyadic* $\mathbf A_2$
characteristic and dyadic sparse families: upper bounds in this form imply the classical form (three-lattice trick, P114 §2.1.1,
and $[W]^{dy}\le[W]_{\mathbf A_2}$); a dyadic lower bound transfers to the classical $[W]_{\mathbf A_2}$ only after a remodeling step
(as DPTV do for $H$). (c) $d=2$ suffices for a negative answer (embed $2\times2$ blocks); $d$-dependence of constants is ignored.
(d) Two-weight "sum form" variant (sheet): $\|V^{1/2}LW^{1/2}\|\lesssim[W,V]^{1/2}_{\mathbf A_2}(([W]^{sc}_{A_\infty})^{1/2}+([V]^{sc}_{A_\infty})^{1/2})$.

## 3. Known results (verified in the sources unless marked)

- **Upper bound $Q^{3/2}$.** Bickel–Wick, arXiv:1503.06493 (JMAA 435 (2016)), Theorem 1.4 (= `thm:sparse`, proof §4):
  $\|S\|_{L^2(W)}\lesssim[W]_{A_2}^{3/2}$ for $Sf=\sum_{I\in\mathfrak S}\langle f\rangle_I\mathbf 1_I$, $\mathfrak S$ $\frac12$-sparse; proof = one
  Cauchy–Schwarz with $\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|\le Q^{1/2}$ + two matrix Carleson embeddings, each costing $Q$.
  Isralowitz–Kwon–Pott, arXiv:1507.04032 (JLMS 96 (2017)), §4 "Maximal function and sparse operator bounds", last Proposition
  (Prop. 4.8 by the counter): same $Q^{3/2}$ via $[W]^{1/2}\|M_W'\|\|M'_{W^{-1}}\|$, and they note $\|M'_W\|^2_{L^2}\lesssim[W]_{A_2}$ is sharp.
  P114 Lemma 5.6 (`l:L-sc`, p. 20): scalar majorant $\widetilde L$, $\|\widetilde L\|\lesssim\frac{2^Nd}{1-\kappa}[W,V]^{1/2}_{\mathbf A_2}([W]^{sc}_{A_\infty})^{1/2}([V]^{sc}_{A_\infty})^{1/2}$
  (product form), and $[W]^{sc}_{A_\infty}\le4[W]_{\mathbf A_2}$ (P114 Remark 4.5), giving $Q^{3/2}$.
- **Lower bound $Q$.** Scalar weights: P114 §6(ii) (power weights; also for the simple family $[0,2^{-n})$). So $cQ\le N_d(Q)\le CQ^{3/2}$.
- **Simple families: linear.** P114 Lemma 5.7 (`l:L-sc-simple`, p. 21): if each $I\in\mathcal S$ has at most one $\mathcal S$-child,
  $\|\widetilde L\|\le C2^{N/2}d^{1/2}[W,V]^{1/2}_{\mathbf A_2}(([W]^{sc}_{A_\infty})^{1/2}+([V]^{sc}_{A_\infty})^{1/2})$ (sum form), hence $\lesssim Q$.
  Proof splits $Q\times Q=Q\times E_Q\cup E_Q\times\widehat Q\cup\widehat Q\times\widehat Q$ and absorbs the last block ("pulling out by hair").
- **DPTV** (Domelevo–Petermichl–Treil–Volberg, arXiv:2402.06961): §4 builds a $2\times2$ dyadic weight by alternating *rotation*
  (eigenbasis turned by $\pm\theta_n$, $\tan\theta_n=\delta_n=q(\beta_n/\alpha_n)^{1/2}$, $q=0.1$) and *stretching* ($r=2-1/Q$);
  stopping family $\mathcal S$: $\mathcal S_{n+1}=\{I_{++},I_{-+}:I\in\mathcal S_n\}$ (two $\mathcal S$-children of size $|I|/4$, "just fails to be simple");
  on every $I\in\mathcal S$: $\langle W\rangle_I\langle V\rangle_I=Q\,\mathrm{Id}$ (co-diagonal, saturated). Lemma 5.1: the *cancellative*
  paraproduct $\Pi f=\sum_{I\in\mathcal S_<}\langle f\rangle_I(\mathbf 1_{I_+}-\mathbf 1_{I_-})$ has $\|\Pi\|_{L^2(W)}\gtrsim Q^{3/2}$ (test function
  $W^{-1}\mathbf 1_{I^0}e$); the gain comes from $\langle W\hat h_J\rangle_J\langle V\rangle_J$ having an off-diagonal entry $\asymp qQ\sqrt{E_J}$
  ($E_J$ = eccentricity), summed over $\sim Q$ generations. Then Haar shifts, $H$ (Thm 1.1, $2\times2$ real weights).
- **Treil–Volberg**, Adv. Nonlinear Stud. 25 (2025) 285–297 (no arXiv version found): Thm 2.3 upper bound $\eta^{-1/2}4ed\,Q^{3/2}$ and
  Thm 2.4 lower bound $cQ^{3/2}$ for $\widetilde L_{\mathcal E,W}f=\sum_I\langle W^{-1}\rangle_I\langle Wf\rangle_I\mathbf 1_{E_I}$ — *not* $L_{\mathcal S}$.
  Their example (§4) is a *simple chain* $I^k=[1-2^{-k},1)$, $E_{I^k}=I^k_-$, self-similar weight $W(x)=T_QW(2x-1)T_Q$ on $I^0_+$,
  $T_Q=\mathrm{diag}(\sqrt{2Q/(Q+1)},1)$, $\langle W\rangle_{I^0_-}=\mathrm{Id}$, $\langle W^{-1}\rangle_{I^0_-}=\mathrm{Id}+\begin{psmallmatrix}1&\sqrt Q\\\sqrt Q&Q\end{psmallmatrix}$,
  $[W]^{dy}\le3Q$. Quotes: "The upper bound is an open question, but we suspect that it is $\lesssim[W]^{3/2}$" (on $\widetilde{\mathbb M}_W$)
  and "To get the upper bound for $\widetilde{\mathbb M}_W$ it is sufficient to estimate the linear operators $\widetilde L_{\mathcal E,W}$, which,
  unfortunately, we are not able to do at the moment." For the chain family, $L_{\mathcal S}$ itself is $\lesssim Q$ by P114 Lemma 5.7.
- **Testing characterization with matrix measures.** Bickel–Culiuc–Treil–Wick, Trans. AMS 371 (2019) 6213–6240, arXiv:1611.06667:
  Thm 4.1 + Remark after it + Lemma 3.6; their Example $T_a=\sum a_Q\mathbb E_Q$ is a band operator of radius 0. Consequence used here
  (see constructor A, Prop. 2): $\|L_{\mathcal S}\|_{L^2(W)}\asymp_d$ the Sawyer testing constants on $\mathbf 1_Je$. BCTW also remark that for
  matrix measures it is unclear whether bounds for $T_{|a|}$ imply bounds for $T_a$ ("we suspect that this is not true").

## 4. Case split / sub-questions

1. **Structural reductions** (tractable): (a) $\|L_{\mathcal S}\|^2$ as a finite-dimensional generalized eigenvalue depending only on
   $\{\langle W\rangle_I,\langle V\rangle_I\}_{I\in\mathcal S}$; (b) reduction to testing constants (BCTW); (c) commuting $\mathcal S$-averages ⇒ scalar.
2. **Lower-bound side.** (a) DPTV weight with its family $\mathcal S$ and with the derived families $\mathcal S_\pm=\{I_\pm\}$; (b) TV weight with
   families inside $\{I^k,I^k_-,I^k_{-\pm}\}$; (c) the "missing" positive operators: is the DPTV $Q^{3/2}$ carried by positive Lerner pieces or by
   positive non-Lerner ("sibling") pieces?
3. **Upper-bound side.** (a) the matrix testing lemma $\langle\Phi W\Phi\rangle_J\le CQ^2\langle V\rangle_J$, $\Phi=\sum_{I\in\mathcal S(J)}\langle V\rangle_I\mathbf 1_I$
   (+ ancestor part + dual) — equivalent to the full question; (b) subclasses: bounded number of $\mathcal S$-children; slowly rotating averages.

## 5. Forbidden / false routes

- Pointwise domination: lower bounds for $\Pi$ (DPTV) or for $\widetilde L_{\mathcal E,W}$ (TV) do **not** transfer to $L_{\mathcal S}$ — $L^2(W)$ with matrix $W$ is
  not a lattice; $|T f|\le L|f|$ pointwise gives nothing. Likewise bounds for the scalar majorant $\widetilde L$ (P114 (5.x)) only bound $L_{\mathcal S}$ from above.
- Any argument that uses $\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|\le Q^{1/2}$ termwise and then two independent Carleson embeddings (BW, IKP, P114 5.6)
  gives the product form $Q^{1/2}[W]_{A_\infty}^{1/2}[V]_{A_\infty}^{1/2}$, i.e. $Q^{3/2}$; the two sides must be coupled.
- TV's route (their (1.7)–(1.9)): bounding $L_{\mathcal S}$ through $\|\mathbb M_{W^{-1}}\|\cdot\|\widetilde{\mathbb M}_W\|$ cannot beat $Q^{3/2}$, since
  $\|\widetilde{\mathbb M}_W\|\ge\|\widetilde L_{\mathcal E,W}\|\gtrsim Q^{3/2}$ (TV Thm 2.4 + Lemma 2.1).
- The scalar "slick" proof ($\langle\sigma\rangle_I\langle w\rangle_I\le Q$ + universal weighted maximal functions) has no matrix analogue: $\langle V\rangle_I\langle W\rangle_I$
  is not $\le Q$ (its norm can be $\asymp Q\sqrt{E_I}$), and the Christ–Goldberg-type maximal function has norm $\asymp Q$ (IKP), giving $Q^{2}$ or $Q^{3/2}$.
- Numerics: DPTV-type gains need $\sim Q$ generations (geometric series in $r/2=1-1/(2Q)$) and $q^2=0.01$ constants: brute-force
  eigenvalue computations at large $Q$ are out of reach; use growth in the number of generations $N\ll Q$ ($QN^2$ = coherent/3/2-type vs $QN$
  or $N^2$ = linear-type) or self-similar weights. Numerics are evidence only.

## 6. Claims ledger

| id | claim | status |
|----|-------|--------|
| C1 | $\|L_{\mathcal S}\|^2_{L^2(W)}=\rho(G_WG_V)$, $(G_W)_{IJ}=\frac{|I\cap J|}{\sqrt{|I||J|}}\langle W\rangle_{I\cap J}$; depends only on $\mathcal S$-averages; $W\leftrightarrow W^{-1}$ symmetric; invariant under $W\mapsto A^*WA$ | [to prove] |
| C2 | $\|L_{\mathcal S}\|_{L^2(W)}\asymp_d$ testing constants on $\mathbf 1_Je$ (via BCTW Thm 4.1) | [to prove] |
| C3 | If all $\langle W\rangle_I,\langle V\rangle_I$ ($I\in\mathcal S$) commute, $\|L_{\mathcal S}\|\lesssim Q$ | [to prove] |
| C4 | DPTV: $\Pi=\frac12(L_{\mathcal S_+}-L_{\mathcal S_-}+R_{-+}-R_{+-})$ with positive sibling operators $R_{\mp\pm}f=\sum\langle f\rangle_{I_\mp}\mathbf 1_{I_\pm}$; the DPTV test function gives only $O(Q)$ for the Lerner pieces | [to prove] |
| C5 | Numerics: growth of $\|L_{\mathcal S}\|$ / testing constants on DPTV and TV weights | [numerical, to run] |
| C6 | Smallest missing lemma: matrix testing inequality with constant $Q^{2}$ | [open] |

(Constructor A updates statuses in `constructor_A.md`; coordinator syncs this table.)
