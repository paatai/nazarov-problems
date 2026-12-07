# N031 / P114-Q2 — Constructor B (matrix size $d\ge3$, and a consequence for $d=2$)

Curated by Paata Ivanisvili

Status: complete (proofs §§1–4, numerics §5). Code: `code_B/dp3.py` ($d=3$), `code_B/dp2_check.py` ($d=2$).

Target and notation: as in `NOTE.md` §2. In particular:
- $Q=[W]^{dy}_{\mathbf A_2}=\sup_{J\in\mathcal D}\lambda_{\max}(\langle W\rangle_J^{1/2}\langle V\rangle_J\langle W\rangle_J^{1/2})$, $V=W^{-1}$, $\mathcal D$ = dyadic subintervals of $R_0=I^0=[0,1)$;
- $N_d(Q)=\sup\{\|L_{\mathcal S}\otimes I_d\|_{L^2(W)\to L^2(W)}:\mathcal S\ \tfrac12\text{-sparse finite},\ [W]^{dy}_{\mathbf A_2}\le Q,\ W\ d\times d\}$.

Sources: DP26 = Domelevo–Petermichl, *A surprising bound for the $2\times2$ matrix weighted martingale multiplier*, arXiv:2611.29784
(unrefereed preprint, Nov. 2026; TeX read in `/tmp`, not saved in the repository). Its environments share one counter:
Theorem 1 (`thm:main`, size two), Theorem 2 (`thm:alternating-size-three`, §4), Lemma 10 (`lem:binary`), Lemma 11 (`lem:exampleQ`), Lemma 12 (`lem:drift`).
Displays are cited by their TeX labels. "Constructor A" = `constructor_A.md` (Prop. 1.1 Gram formula, Theorem A, Lemma 2.3, Theorem B, (X), M1).
P114 = NPTV, `data/src/P114/main.tex`; its §6(i) says the authors "still cannot get a better estimate even for a simple sparse operator
(like $V^{1/2}LW^{1/2}$, where $L$ is the usual scalar sparse operator)".

## Summary of results

| # | Statement | Status |
|---|---|---|
| B1 | **Variance identity.** For every $3\times3$ weight $W=E(-b)^{\mathsf T}D(p)E(-b)$ (unipotent twist of $\mathrm{diag}(p^{-1},1,p)$), $f=Ve_1$, $g=We_3$: $f\cdot g\equiv0$ and $\langle f\rangle_I\cdot\langle g\rangle_I=p_I^2\,\mathrm{Var}_{p,I}(b)\ge0$ for every interval $I$. Hence $\|L_{\mathcal S}\otimes I_3\|_{L^2(W)}\ge p(R)^{-1}\sum_{I\in\mathcal S(R)}|I|p_I^2\mathrm{Var}_{p,I}(b)$ for every dyadic family | [proved] §1 |
| B2 | **Theorem D ($d\ge3$: the answer is negative).** On the DP26 $3\times3$ weight $W_N$ with its active family $\mathcal I$ ($\frac12$-sparse): $\|L_{\mathcal I}\otimes I_3\|\ge N^{3/2}/6$ and $[W_N]^{dy}_{\mathbf A_2}\le\frac{11}3N+\frac{10}3\sqrt N+24$. Hence $N_d(Q)\ge0.0215\,Q^{3/2}$ for all $d\ge3$, $Q\ge1564$; with the known upper bound, $N_d(Q)\asymp_dQ^{3/2}$: no $\alpha<3/2$ exists for $d\ge3$ | [proved] §§2–3 |
| B3 | Consequences for $d=3$: constructor A's missing lemma (X) is false (cross terms $\gtrsim Q^3$, already at $J=R_0$, $e=e_1$); $T_{loc}\ge N^{3/2}/6$; the best constant in $(H_C)$ is $\gtrsim Q$; the sum-form two-weight bound (NOTE §2(d)) fails; the product-form estimate (P114 Lemma 5.6) is sharp | [proved] §3 |
| B4 | **Theorem E ($d=2$: the linear bound fails).** On DP26's real $2\times2$ weight (two continuing grandchildren, biases of DP26 Lemma 10) with its active family: $\|L_{\mathcal I}\otimes I_2\|\gtrsim N\sqrt{\log N}$, $[W]^{dy}\le C_0N$. Hence $N_2(Q)\ge c\,Q\sqrt{\log Q}$, and constructor A's lemma M1 ((X) with $CQ^2$ for $2\times2$ weights) is false | [conditional on DP26 Lemmas 10, 11] §4 |
| B5 | Numerics, $d=3$: exact $Q_N/N\to2.128$; pairing $=\frac13N^{3/2}(1+O(1/N))$, pairing$/Q^{3/2}\to0.1074$; exact $\|L_{\mathcal I}\|\approx0.14\,Q^{3/2}$ ($N\le16$); $T_{loc}\approx0.117\,Q^{3/2}$; (X) $\approx0.0136\,Q^3$; all validated against brute force. $d=2$: the identities of Theorem E checked by brute force; the $\sqrt{\log}$ effect is invisible for $N\le20$; value iteration shows DP26's adaptive biases beating every constant bias by 21–25% at $N=4096$ | [numerical] §5 |
| B6 | Classical (non-dyadic) characteristic: the DP26 weight has classical $[W]_{A_2}\ge2^{N-2}$, so Theorem D is a dyadic statement; transfer to the classical characteristic is open | [proved] obstruction; transfer open §6 |

Main message. The DP26 size-three weight is built so that $\langle W\rangle_I\langle V\rangle_I$ has a large entry of **fixed sign** in a **fixed
pair of directions** $(e_1,e_3)$ on every interval of a branching ($2$ children) family over $\sim Q$ generations. For the positive
operator $L_{\mathcal S}$ this gives $Q^{3/2}$ with no sign bookkeeping at all: the relevant entry is a variance. In size two there is no
such pair of directions, but DP26's second-moment mechanism for the martingale multiplier transfers verbatim to $L_{\mathcal S}$ and gives
$Q\sqrt{\log Q}$.

---

## 0. Cited results (exact statements used)

- **(UB) Upper bound** [cited, NOTE §3]: $N_d(Q)\le C_dQ^{3/2}$ (dyadic form). Bickel–Wick, arXiv:1503.06493, Thm 1.4; Isralowitz–Kwon–Pott,
  arXiv:1507.04032, §4; P114 Lemma 5.6 with P114 Remark 4.5 (all characteristics dyadic, P114 §5 first paragraph: "In this section we deal
  only with dyadic operators, and all our $A_2$ and $A_\infty$ conditions are the dyadic ones").
- **(DP26-§4) The size-three weight** [definition only; every property used is re-proved below]. DP26 §4, "The weight": $N\ge2$; active
  intervals; $p=2^j/\sqrt N$ on the part exiting at step $j$, $p=2^N/\sqrt N$ on the intervals reaching step $N$;
  $b=\sum_{j=0}^{N-1}2^{-j/2}\sum_{I\in\mathcal I_j}\eta_I$; $\langle Wz,z\rangle=z_1^2/p+(z_2-bz_1)^2+p(z_3-bz_2+\frac12b^2z_1)^2$.
  DP26 use it for the alternating martingale multiplier (Theorem 2), with the test pair $f=Ve_1$, $g=We_3$; they do not consider sparse operators.
- **(DP26-§3) The size-two weight** [definition; DP26 §3.1, displays `eq:path`, `eq:example`]: real symmetric weights (DP26 §1); $N\ge4$, $s=1-1/N$;
  in each half of an active interval the right child continues and the left child exits; predictable biases $0\le a_j\le\frac14$; the half
  of sign $\omega$ of an active $I$ at step $j$ gets the $p$-fractions $\frac{1-s}2$ (exit), $\frac s2$ (continuing) and the $q$-fractions
  $\frac{(1-s)(1+\omega a_j)}2$, $\frac{s(1+\omega a_j)}2$ of $p(I)$, $q(I)$; $p(R_0)=q(R_0)=1$; $p_j=(2s)^j$, $q_j=p_j\Lambda_j$, $\Lambda_0=1$,
  $\Lambda_{j+1}=\Lambda_j(1+\omega_{j+1}a_j)$, $d_j=\sqrt{p_jq_j}$, $X_j=p_j/d_j=\Lambda_j^{-1/2}$;
  $b=\sum_{I\in\mathcal I}\frac{\sqrt N}{d_I}\eta_I$, $W=\begin{pmatrix}p^{-1}+qb^2&-qb\\-qb&q\end{pmatrix}$.
- **DP26 Lemma 10** (`lem:binary`) [cited, not re-proved]: let $\omega_j$ be independent fair signs under $\mathbb P$. For every sufficiently large $N$ there
  are predictable $0\le a_j\le\frac14$ ($a_j$ depends only on $\omega_1,\dots,\omega_j$) with $Z_0=0$, $Z_{j+1}=(Z_j+a_j)\sqrt{1+\omega_{j+1}a_j}$ and
  $\mathbb E_{\mathbb P}Z_N^2\ge c\,N\log N$, $c>0$ absolute.
- **DP26 Lemma 11** (`lem:exampleQ`) [cited, not re-proved]: the size-two weight satisfies $N/8\le[W]^{dy}_{\mathbf A_2}\le C_0N$, uniformly over all
  allowable biases. DP26's characteristic is $\sup_{I\in\mathcal D}\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|^2$, i.e. ours.
- **DP26 Lemma 12** (`lem:drift`) [cited; proof reproduced in §4]: with the biases of Lemma 10 and deterministic $1\le w_j\le C_1$, $C_1$ fixed, for all
  sufficiently large $N$: $\|\sum_{j<N}w_jX_j\omega_{j+1}\|_{L^2(\mathbb P_a)}\ge(\mathbb E_{\mathbb P}Z_N^2)^{1/2}-C_1\sqrt N$.
- **Constructor A** [verified in `AUDIT.md`]: Theorem A, $\mathcal T_d(Q)\le N_d(Q)\le K_d(2\mathcal T_d(Q)+24.4Q)$, with
  $T_{loc}(\mathcal S,W)=\sup_{J,e}\|\Phi_Je\|_{L^2(W)}/\|\mathbf 1_Je\|_{L^2(V)}$, $\Phi_Je=L_{\mathcal S(J)}(V\mathbf 1_Je)$, $\mathcal S(J)=\{I\in\mathcal S:I\subseteq J\}$;
  the expansion (2.1) of $\|\Phi_Je\|^2_W$ into a diagonal part and the cross terms (X); Lemma 2.3 (diagonal part $\le4\eta^{-1}Q^2|J|\langle\langle V\rangle_Je,e\rangle$
  for $\eta$-sparse $\mathcal S$); Theorem B ($T_{loc}(\mathcal S,W)^2\le4\eta^{-1}(1+2C(\eta^{-1}-1))Q^2$ under $(H_C)$). Its proofs only use the $\mathbf A_2$
  inequalities and scalar weights $v_e$, so they hold in every dimension $d$ (with $d$-dependent $K_d$).
- **Scalar facts** [cited, `blind_reconstruction.md` Lemmas 1.1–1.2; stated there for $d=2$, the proofs are dimension-free]: for a $d\times d$ weight with
  $[W]^{dy}_{\mathbf A_2}\le Q$ and $e\ne0$, $v_e=\langle Ve,e\rangle$ satisfies $[v_e]_{A_2^{\mathcal D}}\le Q$; and for a scalar weight $v$ with
  $[v]_{A_2^{\mathcal D}}\le Q$ and $\frac12$-sparse $\mathcal S$, $\sum_{I\in\mathcal S(J)}v(I)\le8Q\,v(J)$. Lemma 1.1's proof only uses the $\mathbf A_2$
  inequality on the intervals considered, so $[v_e]_{A_2}\le[W]_{A_2}$ also holds for the classical (all-intervals) characteristics.
- **Scalar sparse bound** [cited: constructor A, Corollary 3.1 with $d=1$, where all averages commute]: for a scalar weight $w$ and $\frac12$-sparse
  $\mathcal S\subset\mathcal D$, $\|L_{\mathcal S}\|_{L^2(w)}\le c_1[w]_{A_2^{\mathcal D}}$, $c_1$ absolute.

---

## 1. A variance identity for unipotent $3\times3$ weights

Let $\mathsf N$ be the lower shift on $\mathbb R^3$ ($\mathsf Ne_1=e_2$, $\mathsf Ne_2=e_3$, $\mathsf Ne_3=0$) and
$$E(t):=e^{t\mathsf N}=\begin{pmatrix}1&0&0\\t&1&0\\t^2/2&t&1\end{pmatrix},\qquad E(s)E(t)=E(s+t),\qquad D(p):=\mathrm{diag}(p^{-1},1,p).$$
For measurable $p>0$ and real $b$ on $R_0$ put $W:=E(-b)^{\mathsf T}D(p)E(-b)$. Then $\langle Wz,z\rangle=|D(p)^{1/2}E(-b)z|^2=z_1^2/p+(z_2-bz_1)^2+p(z_3-bz_2+\frac12b^2z_1)^2$,
which is DP26's quadratic form, and $V=W^{-1}=E(b)D(p)^{-1}E(b)^{\mathsf T}$, $\det W=1$. We assume $W,V\in L^1(R_0)$ (true for step functions).

**Lemma 1.1** [proved]. Let $f:=Ve_1$ and $g:=We_3$. Then
1. $f=p\,(1,\,b,\,\tfrac12b^2)^{\mathsf T}$ and $g=p\,(\tfrac12b^2,\,-b,\,1)^{\mathsf T}$, so $f\cdot g=0$ pointwise;
2. $\langle Wf,f\rangle=p$ and $\langle Vg,g\rangle=p$ pointwise;
3. for every interval $I$: $\langle f\rangle_I\cdot\langle g\rangle_I=p_I\,(pb^2)_I-(pb)_I^2=p_I^2\,\mathrm{Var}_{p,I}(b)\ge0$, where $r_I=\langle r\rangle_I$,
   $b^p_I=(pb)_I/p_I$ and $\mathrm{Var}_{p,I}(b)=p(I)^{-1}\int_I(b-b^p_I)^2p\,dx$.

*Proof.*
1. $E(b)^{\mathsf T}e_1=e_1$ because $\mathsf N^{\mathsf T}e_1=0$; hence $Ve_1=E(b)D(p)^{-1}e_1=p\,E(b)e_1=p(1,b,\frac12b^2)^{\mathsf T}$. The third column of the symmetric matrix $W$
   is the gradient in $z$ of $\frac12\langle Wz,z\rangle$ at $z=e_3$; only the last square depends on $z_3$, and it gives $p(z_3-bz_2+\frac12b^2z_1)$
   with coefficients $(\frac12pb^2,-pb,p)$. Then $f\cdot g=p^2(\frac12b^2-b^2+\frac12b^2)=0$.
2. $\langle Wf,f\rangle=\langle WVe_1,Ve_1\rangle=\langle e_1,Ve_1\rangle=V_{11}=p$, and $\langle Vg,g\rangle=\langle e_3,We_3\rangle=W_{33}=p$.
3. $\langle f\rangle_I=(p_I,(pb)_I,\frac12(pb^2)_I)$ and $\langle g\rangle_I=(\frac12(pb^2)_I,-(pb)_I,p_I)$, whose dot product is $p_I(pb^2)_I-(pb)_I^2$.
   Finally $p_I^2\mathrm{Var}_{p,I}(b)=p_I^2\big[(pb^2)_I/p_I-(b^p_I)^2\big]=p_I(pb^2)_I-(pb)_I^2$. ∎

Remark. In terms of constructor A's products $P_I=\langle W\rangle_I\langle V\rangle_I$: $(P_I)_{31}=\langle\langle V\rangle_Ie_1,\langle W\rangle_Ie_3\rangle=p_I^2\mathrm{Var}_{p,I}(b)$, while
$\sqrt{\langle\langle V\rangle_Ie_1,e_1\rangle\langle\langle W\rangle_Ie_3,e_3\rangle}=p_I$. So the relative size of this entry is $p_I\mathrm{Var}_{p,I}(b)$, and its sign is fixed.

**Proposition 1.2** [proved]. Let $W$ be as above, $R\in\mathcal D$ with $p(R)>0$, and $\mathcal S\subset\mathcal D$ finite. Then
$$\|L_{\mathcal S}\otimes I_3\|_{L^2(W)\to L^2(W)}\ \ge\ \frac1{p(R)}\sum_{I\in\mathcal S,\ I\subseteq R}|I|\,p_I^2\,\mathrm{Var}_{p,I}(b).$$

*Proof.*
1. Duality. For $h\in L^2(W)$ and $k\in L^2(V)$, pointwise $|h\cdot k|=|\langle W^{1/2}h,W^{-1/2}k\rangle|\le|W^{1/2}h|\,|W^{-1/2}k|$, so by Cauchy–Schwarz
   $|\int h\cdot k|\le\|h\|_{L^2(W)}\|k\|_{L^2(V)}$. Hence $\|T\|_{L^2(W)}\ge|\int Tf\cdot g|/(\|f\|_{L^2(W)}\|g\|_{L^2(V)})$ for all nonzero $f\in L^2(W)$, $g\in L^2(V)$.
2. Take $f=\mathbf 1_RVe_1$, $g=\mathbf 1_RWe_3$. By Lemma 1.1(2), $\|f\|^2_{L^2(W)}=\|g\|^2_{L^2(V)}=p(R)$.
3. $\int L_{\mathcal S}f\cdot g=\sum_{I\in\mathcal S}|I|\langle f\rangle_I\cdot\langle g\rangle_I$. Dyadic intervals are nested or disjoint.
   - If $I\cap R=\emptyset$ the term is $0$.
   - If $I\supsetneq R$: $\langle f\rangle_I=\frac{|R|}{|I|}\langle Ve_1\rangle_R$, $\langle g\rangle_I=\frac{|R|}{|I|}\langle We_3\rangle_R$, so the term is $\frac{|R|^2}{|I|}\langle Ve_1\rangle_R\cdot\langle We_3\rangle_R\ge0$ by Lemma 1.1(3).
   - If $I\subseteq R$ the term is $|I|p_I^2\mathrm{Var}_{p,I}(b)\ge0$ by Lemma 1.1(3).
4. Drop the nonnegative terms with $I\supsetneq R$ and apply step 1. ∎

Remark (upper bound for this pairing). By (2.1) in Lemma 2.2 below, $2p_I\mathrm{Var}_{p,I}(b)\le\mathrm{tr}(\langle W\rangle_I\langle V\rangle_I)\le3Q$. Moreover $p=V_{11}=v_{e_1}$, so
$\sum_{I\in\mathcal S(R)}p(I)\le8Q\,p(R)$ for $\frac12$-sparse $\mathcal S$ (scalar facts, §0). So this test can give at most $12Q^2$. It gives $Q^{3/2}$ on the
DP26 weight because there $p_I\mathrm{Var}_{p,I}(b)\asymp\sqrt Q$ at the top generations while the Carleson sum is extremal: $\sum_{I\in\mathcal I}p(I)\approx\frac N2\,p(R_0)$.

---

## 2. The DP26 size-three weight

**Definition 2.1** (DP26 §4). Fix an integer $N\ge2$ and put $c:=N^{-1/2}$, $h_j:=2^{-j/2}$.
- $\mathcal I_0=\{R_0\}$. For $I\in\mathcal I_j$, $j<N$: its halves are $I_-$ (left), $I_+$ (right), with halves $I_{\pm-}$ (left) and $I_{\pm+}$ (right).
  The *continuing* grandchildren $I_{-+},I_{++}$ form $\mathcal I_{j+1}$; the *exits* $I_{--},I_{+-}$ are terminal. So $|I|=4^{-j}$ and $\#\mathcal I_j=2^j$.
- The *active family* is $\mathcal I:=\bigcup_{j=0}^{N-1}\mathcal I_j$; the intervals of $\mathcal I_N$ are *final* (terminal). Exits and final intervals partition $R_0$.
- $p:=c2^j$ on the exits of step $j$ and $p:=c2^N$ on final intervals; $b:=\sum_{j=0}^{N-1}h_j\sum_{I\in\mathcal I_j}\eta_I$, $\eta_I=\mathbf 1_{I_+}-\mathbf 1_{I_-}$.
- $W=W_N:=E(-b)^{\mathsf T}D(p)E(-b)$.

A terminal interval $T$ lies in one half of every active interval containing it and is disjoint from all other active intervals, so $p$ and $b$
(hence $W$) are constant on terminal intervals: $W$ is a positive definite step function with finitely many values.

For $I\in\mathcal I_j$ let $M:=N-j\in\{1,\dots,N\}$, let $B_I$ be the sum of the increments $h_i\eta_{I'}$ of the strict active ancestors $I'\supsetneq I$ (constant on $I$),
and $u:=b-B_I$ on $I$.

**Lemma 2.1** [proved]. For $I\in\mathcal I_j$, $M=N-j$:
1. $p_I=c2^j(1+\frac M2)$, $p(I)=c2^{-j}(1+\frac M2)$, $(1/p)_I=\dfrac{2+4^{-M}}{3c2^j}$.
2. $u=\sum_{K\in\mathcal I,\,K\subseteq I}h_{k(K)}\eta_K$ on $I$ ($k(K)$ = step of $K$), and $\int_K\eta_Kp=0$ for all $K\in\mathcal I$. Hence $\int_Iu\,p=0$, i.e. $b^p_I=B_I$.
3. $\int_Iu^2p=\sum_{K\in\mathcal I,K\subseteq I}h_{k(K)}^2p(K)=c4^{-j}(1+M-2^{-M})$; hence $\langle pu^2\rangle_I=p_I\mathrm{Var}_{p,I}(b)=c(1+M-2^{-M})$.
4. $\langle u^2\rangle_I=\frac43\,2^{-j}(1-4^{-M})$.
5. $\langle pu^4\rangle_I\le12\cdot4^{-j}p_I$.

*Proof.*
1. Inside $I$ there are $2^r$ active intervals of step $j+r$, each with two exits of length $4^{-(j+r+1)}$. So the exits of step $j+r$ ($0\le r\le M-1$) fill
   a fraction $2^{-r-1}$ of $I$, and the final intervals fill $2^{-M}$ (the fractions add up to $1$). Hence
   $p_I=\sum_{r<M}2^{-r-1}c2^{j+r}+2^{-M}c2^N=c2^j(\frac M2+1)$ and
   $(1/p)_I=\frac1{c2^j}\big[\sum_{r<M}\frac{4^{-r}}2+4^{-M}\big]=\frac1{c2^j}\big[\frac23(1-4^{-M})+4^{-M}\big]$. Also $p(I)=4^{-j}p_I$.
2. Increments of active intervals disjoint from $I$ vanish on $I$; those of strict ancestors are constant on $I$ and add up to $B_I$. The two halves
   $K_\pm$ of $K\in\mathcal I$ consist of an exit and a continuing interval of the same steps, so they have the same $p$-mass and $\int_K\eta_Kp=0$.
3. Orthogonality. Let $K'\subsetneq K$ be in $\mathcal I$. Then $K'\subseteq K_{-+}$ or $K'\subseteq K_{++}$, so $\eta_K$ is constant on $K'$ and $\int\eta_K\eta_{K'}p=\pm\int_{K'}\eta_{K'}p=0$.
   Disjoint pairs give $0$, and $\int\eta_K^2p=p(K)$. Hence $\int_Iu^2p=\sum_{K\subseteq I}h_k^2p(K)$. There are $2^i$ intervals $K\in\mathcal I_{j+i}$ inside $I$,
   with $h^2_{j+i}p(K)=2^{-j-i}c2^{-j-i}(1+\frac{M-i}2)$ by part 1. So
   $\int_Iu^2p=c4^{-j}\sum_{i=0}^{M-1}2^{-i}(1+\frac{M-i}2)=c4^{-j}(1+M-2^{-M})$, using
   $\sum_{i<M}2^{-i}=2-2^{1-M}$ and $\sum_{i<M}(M-i)2^{-i}=2M-2+2^{1-M}$. Divide by $|I|$; and $p_I\mathrm{Var}_{p,I}(b)=p_I\frac{\int_Iu^2p}{p(I)}=\frac{\int_Iu^2p}{|I|}$.
4. The same orthogonality holds in $L^2(dx)$ ($\int_{K'}\eta_{K'}=0$): $\int_Iu^2=\sum_{i<M}2^i\,2^{-j-i}4^{-j-i}=2^{-j}4^{-j}\sum_{i<M}4^{-i}$.
5. Path representation. For $x\in I$ let $K_0(x)=I$; while $K_i(x)$ is active of step $j+i<N$, put $\epsilon_i(x):=\eta_{K_i(x)}(x)$ and let $K_{i+1}(x)$ be the continuing
   child of the half $(K_i(x))_{\epsilon_i}$ if $x$ lies in it. Let $\tau(x)$ be the last $i$ for which $K_i(x)$ is defined (so $\tau\le M-1$). Then
   $u(x)=\sum_{i=0}^{\tau(x)}h_{j+i}\epsilon_i(x)$. Under $P=p\,dx/p(I)$ the set $\{\tau=t,\ \epsilon_0=e_0,\dots,\epsilon_t=e_t\}$ is the exit (if $t<M-1$), or the exit together with the
   final interval (if $t=M-1$), in the half $e_t$ of the active interval selected by $e_0,\dots,e_{t-1}$. Its $p$-mass depends on $t$ only, not on the signs.
   Hence, conditionally on $\tau=t$, the signs $\epsilon_0,\dots,\epsilon_t$ are i.i.d. fair, and
   $E_P[u^4\mid\tau=t]=3\big(\sum_{i\le t}h_{j+i}^2\big)^2-2\sum_{i\le t}h^4_{j+i}\le3\big(\sum_{i\ge0}2^{-j-i}\big)^2=12\cdot4^{-j}$.
   So $\langle pu^4\rangle_I=p_I\,E_P[u^4]\le12\cdot4^{-j}p_I$. ∎

**Lemma 2.2 (characteristic)** [proved]. For every $J\in\mathcal D$:
$$\lambda_{\max}\big(\langle W\rangle_J^{1/2}\langle V\rangle_J\langle W\rangle_J^{1/2}\big)\le\tau_N:=1+\frac{(N+2)(2+4^{-N})}3+\frac{14+10N}{3\sqrt N}+\frac{3(N+2)^2}N\le\frac{11}3N+\frac{10}3\sqrt N+24 .$$
So $Q_N:=[W_N]^{dy}_{\mathbf A_2}\le\tau_N$; for $N\ge400$, $Q_N\le3.9\,N$.

*Proof.*
1. *Which intervals.* Let $J\in\mathcal D$ and let $I$ be the smallest active interval containing $J$ ($R_0$ is active). Either $J=I$, or $J$ is a half of $I$, or $J$ lies in a
   grandchild of $I$. A continuing grandchild is active (contradicting minimality) unless $I\in\mathcal I_{N-1}$, in which case it is final. So in the third case
   $J$ lies in a terminal interval, $W$ is constant on $J$, $\langle W\rangle_J\langle V\rangle_J=\mathrm{Id}$, and the value is $1\le\tau_N$.
2. *Trace formula.* $\lambda_{\max}$ of the positive matrix $\langle W\rangle_J^{1/2}\langle V\rangle_J\langle W\rangle_J^{1/2}$ is at most its trace $\mathrm{tr}(\langle W\rangle_J\langle V\rangle_J)=|J|^{-2}\iint_{J\times J}\mathrm{tr}(W(x)V(y))$.
   With $\delta=b(x)-b(y)$ and $E(-b(x))E(b(y))=E(-\delta)$:
   $$\mathrm{tr}(W(x)V(y))=\mathrm{tr}\big(D(p_x)E(-\delta)D(p_y)^{-1}E(-\delta)^{\mathsf T}\big)=1+\frac{p_x}{p_y}+\frac{p_y}{p_x}+(p_x+p_y)\delta^2+\tfrac14p_xp_y\delta^4$$
   (sum over $i,k$ of $D(p_x)_{ii}E(-\delta)_{ik}^2D(p_y)^{-1}_{kk}$ with $E(-\delta)_{21}=E(-\delta)_{32}=-\delta$, $E(-\delta)_{31}=\delta^2/2$). This is DP26's formula in §4.
3. *Centering.* If $\beta$ is a constant with $\int_J(b-\beta)p=0$ and $u=b-\beta$, expanding $(u_x-u_y)^2$ and $(u_x-u_y)^4$ and dropping the terms containing $\int_Jup=0$ gives
   $$\mathrm{tr}(\langle W\rangle_J\langle V\rangle_J)=1+2p_J(1/p)_J+2\big[\langle pu^2\rangle_J+p_J\langle u^2\rangle_J\big]+\tfrac12p_J\langle pu^4\rangle_J+\tfrac32\langle pu^2\rangle_J^2 .\tag{2.1}$$
4. *$J=I\in\mathcal I_j$* ($\beta=B_I$, $M=N-j$). By Lemma 2.1, the terms after $1$ in (2.1) are, in order: $2p_I(1/p)_I=\frac{(2+M)(2+4^{-M})}3$;
   $2[\langle pu^2\rangle_I+p_I\langle u^2\rangle_I]\le2c[(1+M)+\frac43(1+\frac M2)]=\frac{14+10M}{3\sqrt N}$; $\frac12p_I\langle pu^4\rangle_I\le6\cdot4^{-j}p_I^2=\frac{3(2+M)^2}{2N}$; and
   $\frac32\langle pu^2\rangle_I^2\le\frac32c^2(1+M)^2\le\frac{3(2+M)^2}{2N}$.
   Every bound is increasing in $M\le N$ (for the first: $\frac{d}{dM}[(2+M)(2+4^{-M})]=2+4^{-M}(1-(2+M)\ln4)\ge2-3\ln4/4>0$ for $M\ge1$). So the trace is $\le\tau_N$.
5. *$J=I_\sigma$, a half of $I\in\mathcal I_j$.* $J$ is the exit $I_{\sigma-}$ ($p=c2^j$, $b=B_I+\sigma h_j$) together with the continuing grandchild $K=I_{\sigma+}$,
   on which $b-(B_I+\sigma h_j)$ is the sum of the increments of the active intervals inside $K$. Take $\beta=B_I+\sigma h_j$; then $u=0$ on the exit and $\int_Kup=0$.
   If $M\ge2$, then $K\in\mathcal I_{j+1}$ and Lemma 2.1 applies to $K$ with $M-1$ in place of $M$. If $M=1$, $K$ is final ($p=c2^N$, $u=0$ on $K$), and the
   formulas of Lemma 2.1 with $M-1=0$ are still correct ($p_K=c2^{j+1}$, $(1/p)_K=1/(c2^{j+1})$, all moments of $u$ zero). In both cases:
   - $p_J=\frac12(c2^j+p_K)=c2^j(1+\frac M2)$ and $(1/p)_J\le\frac12\big(\frac1{c2^j}+\frac1{c2^{j+1}}\big)=\frac3{4c2^j}$, so $2p_J(1/p)_J\le\frac34(2+M)$;
   - $\langle pu^2\rangle_J=\frac12\langle pu^2\rangle_K\le\frac{cM}2$ and $\langle u^2\rangle_J\le\frac12\cdot\frac43 2^{-j-1}=\frac{2^{-j}}3$, so $2[\cdot]\le c(\frac23+\frac43M)$;
   - $\langle pu^4\rangle_J=\frac12\langle pu^4\rangle_K\le6\cdot4^{-j-1}p_K=\frac32c2^{-j}(1+M)$, so $\frac12p_J\langle pu^4\rangle_J\le\frac{3(2+M)(1+M)}{8N}$; and $\frac32\langle pu^2\rangle_J^2\le\frac{3M^2}{8N}$.
   The sum is $\le1+\frac34(2+M)+\frac{2+4M}{3\sqrt N}+\frac{3(2+M)^2}{4N}$. This is $\le\tau_N$: indeed $\frac34(N+2)-\frac23(N+2)=\frac{N+2}{12}\le\frac{9(N+2)^2}{4N}$.
6. *Numerical form.* For $N\ge2$: $\frac{(N+2)4^{-N}}3\le0.084$, $\frac{14}{3\sqrt N}\le3.30$ and $\frac{3(N+2)^2}N=3N+12+\frac{12}N\le3N+18$, so $\tau_N\le\frac{11}3N+\frac{10}3\sqrt N+23.72$.
   For $N\ge400$: $\frac{10}3\sqrt N\le\frac N6$ and $24\le\frac N{16}$, so $\tau_N\le3.9N$. ∎

(Exact values, computed by an $O(N)$ recursion validated against brute force: $Q_N/N=2.44,\,2.20,\,2.16,\,2.128$ for $N=32,256,1024,65536$; the maximum
is attained at $J=R_0$. See §5.)

---

## 3. Theorem D: $N_d(Q)\asymp Q^{3/2}$ for every $d\ge3$

**Theorem D** [proved]. Let $N\ge2$, $W_N$ and $\mathcal I$ as in Definition 2.1, and $\Sigma_N:=\sum_{m=1}^N(1+\frac m2)(1+m-2^{-m})$.
1. $\mathcal I$ is $\frac12$-sparse.
2. $[W_N]^{dy}_{\mathbf A_2}\le\tau_N\le\frac{11}3N+\frac{10}3\sqrt N+24$.
3. $\|L_{\mathcal I}\otimes I_3\|_{L^2(W_N)\to L^2(W_N)}\ \ge\ \Lambda_N:=\dfrac{2\Sigma_N}{\sqrt N(N+2)}\ \ge\ \dfrac{N^{3/2}}6$, and $\Lambda_N=\frac13N^{3/2}(1+O(N^{-1}))$.
4. For every $d\ge3$ and every $Q\ge1564$: $N_d(Q)\ge0.0215\,Q^{3/2}$. Together with (UB): $0.0215\,Q^{3/2}\le N_d(Q)\le C_dQ^{3/2}$, so
   $\alpha^*_d:=\limsup_{Q\to\infty}\log N_d(Q)/\log Q=\frac32$ for every $d\ge3$.

*Proof.*
1. Put $E_I:=I_{--}\cup I_{+-}$ (the two exits), $|E_I|=\frac12|I|$. If $I'\subsetneq I$ are in $\mathcal I$, then $I'\subseteq I_{-+}\cup I_{++}$, which is disjoint from $E_I$;
   disjoint intervals have disjoint $E$'s. So the $E_I$ are pairwise disjoint.
2. Lemma 2.2.
3. Apply Proposition 1.2 with $R=R_0$; all of $\mathcal I$ lies in $R_0$. For $I\in\mathcal I_j$, $M=N-j$, Lemma 2.1(1),(3) give
   $|I|p_I^2\mathrm{Var}_{p,I}(b)=p_I\int_Iu^2p=c2^j(1+\frac M2)\cdot c4^{-j}(1+M-2^{-M})=\frac{2^{-j}}N(1+\frac M2)(1+M-2^{-M})$.
   Summing over the $2^j$ intervals of $\mathcal I_j$ and over $j=0,\dots,N-1$ (i.e. $M=1,\dots,N$) gives $\Sigma_N/N$. Divide by $p(R_0)=c(1+\frac N2)=\frac{N+2}{2\sqrt N}$.
   For the lower bound use $1+m-2^{-m}\ge m$, $1+\frac m2\ge\frac m2$ and $\sum_{m\le N}m^2\ge\frac{N^3}3$: $\Sigma_N\ge\frac{N^3}6$ and $\Lambda_N\ge\frac{N^{5/2}}{3(N+2)}\ge\frac{N^{3/2}}6$ for $N\ge2$.
   For the asymptotics: $\Sigma_N=\frac{N(N+1)(2N+1)}{12}+\frac34N(N+1)+N-\theta_N$ with $0<\theta_N=\sum_m(1+\frac m2)2^{-m}<2$, so $\Sigma_N=\frac{N^3}6+N^2+O(N)$.
4. *Dimension 3.* Let $Q\ge1564$ and $N:=\lfloor Q/3.9\rfloor\ge401$. By part 2 and Lemma 2.2, $[W_N]^{dy}\le3.9N\le Q$, and $\mathcal I$ is finite and $\frac12$-sparse.
   Since $N>Q/3.9-1\ge0.9975\,Q/3.9$, part 3 gives $\|L_{\mathcal I}\otimes I_3\|\ge\frac16(0.2557\,Q)^{3/2}\ge0.0215\,Q^{3/2}$.
   *Dimension $d>3$.* Let $W'=W_N\oplus I_{d-3}$. Then $\langle W'\rangle_J\langle W'^{-1}\rangle_J=\langle W\rangle_J\langle V\rangle_J\oplus I_{d-3}$, so $[W']^{dy}=[W_N]^{dy}$. The decomposition
   $L^2(W')=L^2(W_N)\oplus L^2(R_0;\mathbb C^{d-3})$ is orthogonal and invariant under $L_{\mathcal I}\otimes I_d$, so $\|L_{\mathcal I}\otimes I_d\|_{L^2(W')}\ge\|L_{\mathcal I}\otimes I_3\|_{L^2(W_N)}$.
   *Complex scalars.* The test functions are real, and step 1 of Proposition 1.2 holds verbatim for complex $f,g$. The upper bound is (UB). ∎

So, in the dyadic form posed in P114 §5–§6 (and NOTE §2), **the answer to the question is negative for every matrix size $d\ge3$**: the $3/2$
power of Bickel–Wick / Isralowitz–Kwon–Pott / NPTV is sharp for the plain Lerner operator $L_{\mathcal S}\otimes I_d$, already for a family with two
$\mathcal S$-children per interval and a step weight on a finite tree.

**Corollary 3.1 (what fails in $d=3$)** [proved]. Let $N\ge2$, $W=W_N$, $Q_N=[W_N]^{dy}_{\mathbf A_2}$, $f=\mathbf 1_{R_0}Ve_1$, $g=\mathbf 1_{R_0}We_3$.
1. *Local testing.* $R_0$ has no strict ancestors, so $\Phi_{R_0}e_1=L_{\mathcal I}(V\mathbf 1_{R_0}e_1)=L_{\mathcal I}f$. The proof of Theorem D(3) gives $\int L_{\mathcal I}f\cdot g\ge\Lambda_Np(R_0)$, so by
   step 1 of Proposition 1.2, $\|\Phi_{R_0}e_1\|_{L^2(W)}\ge\Lambda_Np(R_0)/\|g\|_{L^2(V)}=\Lambda_N\sqrt{p(R_0)}=\Lambda_N\|\mathbf 1_{R_0}e_1\|_{L^2(V)}$. Hence
   $T_{loc}(\mathcal I,W_N)\ge\Lambda_N\ge N^{3/2}/6$.
2. *The cross-term inequality (X) is false for $3\times3$ weights.* In constructor A's expansion (2.1) at $J=R_0$, $e=e_1$, the diagonal part is $\le8Q_N^2\,p(R_0)$
   (Lemma 2.3 with $\eta=\frac12$), and $|R_0|\langle\langle V\rangle_{R_0}e_1,e_1\rangle=p(R_0)$. Hence the cross terms satisfy
   $$(\mathrm X)\ \ge\ (\Lambda_N^2-8Q_N^2)\,p(R_0)\ \ge\ \Big(\frac{N^3}{36}-8\tau_N^2\Big)p(R_0),$$
   and for $N\ge400$ (where $Q_N\le3.9N$) this is $\ge\big(\frac{Q_N^3}{36\cdot3.9^3}-8Q_N^2\big)p(R_0)$. So (X) with $CQ^{2\alpha}$, $\alpha<\frac32$, fails for $d=3$. Numerically
   (X) $\approx0.0136\,Q_N^3\,p(R_0)$ (§5.3).
3. *Relative balance.* If $(H_C)$ held on $(W_N,\mathcal I)$, Theorem B with $\eta=\frac12$ would give $\Lambda_N^2\le T_{loc}^2\le8(1+2C)Q_N^2$. For $N\ge400$ this forces
   $1+2C\ge\frac{N^3/36}{8\cdot(3.9N)^2}=\frac N{4380.5\ldots}$, so $C\ge\frac N{8800}-\frac12$. So the best constant in $(H_C)$ grows linearly in $Q$.
4. *Two-weight sum form.* The sum-form bound of NOTE §2(d) fails for $d=3$. In the one-weight case (weights $W$ and $W^{-1}$) its right side is
   $\le Q^{1/2}\cdot2(4Q)^{1/2}=4Q$ (P114 Remark 4.5: $[W]^{sc}_{A_\infty}\le4[W]_{\mathbf A_2}$, also for $W^{-1}$), while the left side is $\ge0.0215\,Q^{3/2}$.
   The product form of P114 Lemma 5.6 is sharp in $d=3$. ∎

Why this is consistent with the $2\times2$ evidence. Constructor A (§6, "what a counterexample needs") asked for products $\langle W\rangle_I\langle V\rangle_I$ that are
strongly non-normal, coherently over $\sim Q$ generations, with $\ge2$ $\mathcal S$-children. All three hold here, but the coherence is carried
by a *fixed* pair of directions $(e_1,e_3)$ with a sign that is automatically positive (a variance), and this needs the third coordinate:
the unipotent twist $E(-b)$ must have a nonzero $(3,1)$ entry $b^2/2$. (Cf. DP26 §1: "In space, a second tilt can carry part of that displacement into a
third direction.")

---

## 4. Theorem E: in size two the linear bound fails, $N_2(Q)\gtrsim Q\sqrt{\log Q}$

Setting: DP26 §3.1 (recalled in §0), with the predictable biases of DP26 Lemma 10; $\mathcal I$ = active intervals at steps $0,\dots,N-1$;
$F_N$ = union of the final continuing intervals; $\mathbb P_a$ = law of the signs $(\omega_1,\dots,\omega_N)$ on $F_N$ under $q\,dx/q(F_N)$; $q(F_N)=s^N$.

**Theorem E** [proved, conditional on DP26 Lemma 10 (`lem:binary`) and DP26 Lemma 11 (`lem:exampleQ`)]. There are absolute $c>0$, $Q_0$ such
that for every $Q\ge Q_0$ there is a real $2\times2$ weight $W$ on $R_0$, constant on the terminal intervals of a finite dyadic tree, with
$[W]^{dy}_{\mathbf A_2}\le Q$, and a finite $\frac12$-sparse family $\mathcal I$ with
$$\|L_{\mathcal I}\otimes I_2\|_{L^2(W)\to L^2(W)}\ \ge\ c\,Q\sqrt{\log Q}.$$
So $N_2(Q)\ge cQ\sqrt{\log Q}$: the linear bound ("ideally $\alpha=1$" in NOTE §2) is false in every matrix size $d\ge2$.

*Proof.*
1. *Sparseness.* As in Theorem D(1): each active $I$ has two exiting grandchildren of total length $|I|/2$ (DP26 §3.1: "In each dyadic half of an
   active $I$, its right child continues and its left child exits"), and later active intervals lie in the continuing grandchildren.
2. *Test function.* $f:=Ve_1=(p,pb)^{\mathsf T}$, so $\|f\|^2_{L^2(W)}=\int\langle WVe_1,Ve_1\rangle=\int V_{11}=\int p=1$ (DP26, after `eq:example`). The pointwise form is
   $\langle W(z_1,z_2),(z_1,z_2)\rangle=z_1^2/p+q(z_2-bz_1)^2$. With $L=L_{\mathcal I}$ acting on each coordinate (this is DP26's `eq:testsplit` with $L$ in place of $T^R$),
   $$\|L_{\mathcal I}f\|^2_{L^2(W)}=\int\frac{(Lp)^2}p+\int q\,\big(L(pb)-b\,Lp\big)^2\ \ge\ \int_{F_N}q\,\big(L(pb)-b\,Lp\big)^2 .$$
3. *The commutator.* $L(pb)-bLp=\sum_{I\in\mathcal I}\mathbf 1_I\big[(pb)_I-b\,p_I\big]=-\sum_{I\in\mathcal I,\,I\ni x}p_I\big(b(x)-b^p_I\big)$.
   By DP26 (proof of Lemma 11), $b^p_I=B_I$, the sum of the increments of the strict active ancestors: each later increment has zero $p$-integral on its interval,
   since the two halves carry equal $p$-mass. Hence $b(x)-B_I=\sum_{K\in\mathcal I:\,x\in K\subseteq I}\frac{\sqrt N}{d_K}\eta_K(x)$ and, exchanging the sums over the chain of active
   intervals containing $x$,
   $$\sum_{I\ni x}p_I(b(x)-B_I)=\sum_{K\ni x}\frac{\sqrt N}{d_K}\eta_K(x)\sum_{I\in\mathcal I,\,I\supseteq K}p_I .$$
   For $K$ at step $k$: $p_I=(2s)^i$ for the ancestor of step $i$ (`eq:path`), so $\sum_{I\supseteq K}p_I=\sum_{i\le k}(2s)^i$ and
   $\frac{\sqrt N}{d_K}\sum_{i\le k}(2s)^i=\sqrt N\,X_k\,\gamma_k$ with $\gamma_k:=\sum_{m=0}^k(2s)^{-m}=\frac{2s-(2s)^{-k}}{2s-1}$. For $N\ge4$, $2s\ge\frac32$ and $1\le\gamma_k\le3$.
   On $F_N$, $\eta_{K_k(x)}(x)=\omega_{k+1}$ (DP26's sign of the half at step $k$). Therefore, on $F_N$,
   $$L(pb)-bLp=-\sqrt N\sum_{k<N}\gamma_kX_k\,\omega_{k+1},$$
   which is DP26's `eq:lowercomponent` with the deterministic weights $\gamma_k\in[1,3]$ in place of $2-(2s)^{-k}\in[1,2]$.
4. *Drift.* This is DP26 Lemma 12 with $w_k=\gamma_k$, $C_1=3$. For completeness, its proof: write $\omega_{k+1}=a_k+(\omega_{k+1}-a_k)$.
   - Under $\mathbb P_a$, $\mathbb P_a(\omega_{k+1}=\omega\mid\mathcal F_k)=\frac{1+\omega a_k}2$ (DP26 §3.2, from the mass table), so $\mathbb E_a[\omega_{k+1}-a_k\mid\mathcal F_k]=0$. The centered terms
     are orthogonal in $L^2(\mathbb P_a)$, and $\mathbb E_a[\gamma_k^2X_k^2(\omega_{k+1}-a_k)^2]\le9\,\mathbb E_aX_k^2=9\,\mathbb E_{\mathbb P}[\Lambda_k\Lambda_k^{-1}]=9$ ($d\mathbb P_a/d\mathbb P=\Lambda_k$ on $\mathcal F_k$).
     So their sum has $L^2(\mathbb P_a)$-norm $\le3\sqrt N$.
   - Drift: $\sum_k\gamma_kX_ka_k\ge\sum_kX_ka_k=Z_N\Lambda_N^{-1/2}\ge0$ pointwise, by the telescoping identity $Z_{k+1}\Lambda_{k+1}^{-1/2}=(Z_k+a_k)\Lambda_k^{-1/2}$.
     So $\|\sum_k\gamma_kX_ka_k\|_{L^2(\mathbb P_a)}\ge(\mathbb E_{\mathbb P}[\Lambda_N\cdot Z_N^2\Lambda_N^{-1}])^{1/2}=(\mathbb E_{\mathbb P}Z_N^2)^{1/2}$.
   - Hence $\|\sum_k\gamma_kX_k\omega_{k+1}\|_{L^2(\mathbb P_a)}\ge(\mathbb E_{\mathbb P}Z_N^2)^{1/2}-3\sqrt N$.
5. *Assembly.* On $F_N$ the integrand depends only on the sign path, so with $q(F_N)=s^N\ge(3/4)^4$ ($N\ge4$) and DP26 Lemma 10,
   $$\|L_{\mathcal I}f\|^2_{L^2(W)}\ge N\,s^N\big[(\mathbb E_{\mathbb P}Z_N^2)^{1/2}-3\sqrt N\big]_+^2\ge0.31\,N^2\big[\sqrt{c_{10}\log N}-3\big]_+^2\ \ge\ \tfrac{c_{10}}{14}N^2\log N$$
   once $\sqrt{c_{10}\log N}\ge6$ ($c_{10}$ = the constant of DP26 Lemma 10). Since $\|f\|_{L^2(W)}=1$, $\|L_{\mathcal I}\|\ge\sqrt{c_{10}/14}\,N\sqrt{\log N}$.
   By DP26 Lemma 11, $[W]^{dy}\le C_0N$ (take $C_0\ge1$). Given $Q\ge2C_0$ large, take $N=\lfloor Q/C_0\rfloor\ge Q/(2C_0)$. ∎

**Corollary 4.1 (what fails in $d=2$)** [conditional on DP26 Lemmas 10, 11]. On the weights of Theorem E:
1. $T_{loc}(\mathcal I,W)\ge\|\Phi_{R_0}e_1\|_{L^2(W)}/\|\mathbf 1_{R_0}e_1\|_{L^2(V)}=\|L_{\mathcal I}f\|_{L^2(W)}\ge c\,Q\sqrt{\log Q}$ (no ancestors at $R_0$, and $\|\mathbf 1_{R_0}e_1\|^2_{L^2(V)}=p(R_0)=1$).
2. Constructor A's missing lemma M1, (X) $\le CQ^2|J|\langle\langle V\rangle_Je,e\rangle$ for general $2\times2$ weights, is **false**: at $J=R_0$, $e=e_1$, the cross
   terms are $\ge c^2Q^2\log Q-8Q^2$ (Lemma 2.3 for the diagonal part). The best possible replacement is (X) $\lesssim Q^2(1+\log Q)$, which is open (§7).
3. The sum-form two-weight bound of NOTE §2(d) fails also for $d=2$ (its one-weight case would give $N_2(Q)\le CQ$).

Remarks.
- The proof is DP26's proof of their lower bound (Theorem 1, `eq:profile`) with $T_\sigma$ replaced by $L_{\mathcal I}$. The positive operator sees exactly the same
  commutator component $bLp-L(pb)$ as the alternating multiplier. The coefficients $\sum_{I\supseteq K}p_I$ come from the growth $p_j=(2s)^j$, and they replace
  DP26's bracket $2-(2s)^{-j}$.
- With a constant bias $a\in(0,\frac14]$: $\mathbb E Z_{j+1}^2=\mathbb E(Z_j+a)^2$ and $\mathbb EZ_{j+1}=\kappa_a(\mathbb EZ_j+a)$ with $\kappa_a=\frac12(\sqrt{1+a}+\sqrt{1-a})\le1-\frac{a^2}8$,
  so $\mathbb EZ_j\le8/a$ and $\mathbb E Z_N^2\le17N$. Then the $F_N$ part of $\|L_{\mathcal I}f\|^2$ is $O(N^2)$ (drift $\le3Z_N\Lambda_N^{-1/2}$, martingale part $\le9N$):
  linear in $Q$. This is consistent with the constant-bias self-similar search of `audit_hostile.md` §6, which saturates.
  The biases of DP26 Lemma 10 equal $\frac14$ at the sizes the audit truncated ($N\le18$), and the $\sqrt{\log}$ effect needs much larger $N$ (§5.5).

---

## 5. Numerics [numerical]

Size three: `code_B/dp3.py` (single-threaded numpy, double precision; each mode runs in < 10 s). Methods:
- *Brute force* (`validate`, `lemmas`): explicit weight on the $4^N$ cells; $[W]^{dy}$ over **all** dyadic intervals; $\|L_{\mathcal I}\|$ by dense SVD of
  $\mathrm{blockdiag}(W^{1/2})(K\otimes I_3)\mathrm{blockdiag}(W^{-1/2})$.
- *Recursion* (`char`, `testing`): on an active interval with $M$ remaining steps, after the congruence by $E(-B_I)$ and $S_1^j$ ($S_1=\mathrm{diag}(2^{-1/2},1,2^{1/2})$),
  the weight is the root weight of the $M$-step tree; on the active child of sign $\sigma$ it is $A_\sigma^{\mathsf T}\widehat WA_\sigma$ with $A_\sigma=S_1E(-\sigma)$. This gives
  $O(N)$ exact recursions for all averages, $[W]^{dy}$ and the local testing constants (as in `code_audit/ifs_testing.py`).
- *Exact norm* (`norm`): Gram formula of constructor A, Prop. 1.1, preconditioned by $D_I=C_I^{\mathsf T}\widehat V_I^{-1/2}$; matrix-free tree mat-vecs; Lanczos in the
  $G_V$ inner product with full reorthogonalization.

**5.1 Validation** (`python3 dp3.py validate`): for $N=2,3,4,5$ the three norm computations (dense SVD on cells, dense Gram, tree Lanczos), the two
characteristic computations, and the pairing (brute force vs. the closed form $\Lambda_N$) agree to 10 digits, e.g. $N=5$:
$[W]^{dy}=17.9181789559$, $\|L_{\mathcal I}\|=10.9690991991$, $\Lambda_5=6.7900599924$; $\max|f\cdot g|\le2.3\cdot10^{-13}$.
`python3 dp3.py lemmas` checks every closed form of Lemma 2.1 on every active interval ($N\le6$, relative deviation $\le5\cdot10^{-14}$), the
fourth-moment bound (ratio $\le0.58$), and the trace bounds of Lemma 2.2 (ratio $\le0.79$ for active intervals, $\le0.76$ for halves).

**5.2 Characteristic and pairing** (`char`), exact in double precision:

| $N$ | $Q_N=[W_N]^{dy}$ | $Q_N/N$ | $\tau_N$ (Lemma 2.2) | $\Lambda_N$ | $\Lambda_N/N^{3/2}$ | $\Lambda_N/Q_N^{3/2}$ |
|---|---|---|---|---|---|---|
| 4 | 15.527 | 3.882 | 41.0 | 5.375 | 0.672 | 0.0879 |
| 16 | 42.737 | 2.671 | 88.3 | 26.833 | 0.419 | 0.0960 |
| 64 | 148.469 | 2.320 | 276.4 | 181.447 | 0.354 | 0.1003 |
| 256 | 564.278 | 2.204 | 1006.7 | 1386.73 | 0.339 | 0.1035 |
| 1024 | 2211.754 | 2.160 | 3875.8 | 10965.4 | 0.335 | 0.1054 |
| 16384 | 34935.21 | 2.132 | 60515.7 | 699221 | 0.3334 | 0.1071 |
| 65536 | 139468.55 | 2.128 | 241166 | 5592747 | 0.3334 | 0.1074 |

The maximum in $[W]^{dy}$ is attained at $R_0$. The exact trace at $R_0$ is $\approx3.35N$ (bound $\frac{11}3N$).

**5.3 Local testing constants and (X)** (`testing`, exact recursion, both directions; $T_W=T_V$ by the symmetry $b\mapsto-b$, $e_1\leftrightarrow e_3$):

| $N$ | $Q_N$ | $T_{loc}/Q$ | $T_{loc}/Q^{3/2}$ | diagonal$/Q^2$ | (X)$/Q^2$ | (X)$/Q^3$ |
|---|---|---|---|---|---|---|
| 16 | 42.74 | 0.791 | 0.121 | 0.101 | 0.525 | 0.0123 |
| 256 | 564.28 | 2.718 | 0.114 | 0.096 | 7.29 | 0.0129 |
| 1024 | 2211.75 | 5.443 | 0.116 | 0.097 | 29.5 | 0.0134 |
| 4096 | 8769.41 | 10.932 | 0.117 | 0.098 | 119.4 | 0.0136 |

**5.4 Exact operator norm** (`norm`, Lanczos converged in $\le16$ iterations, relative tolerance $10^{-12}$):

| $N$ | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|
| $Q_N$ | 10.09 | 15.53 | 20.24 | 24.79 | 29.30 | 33.79 | 38.27 | 42.74 |
| $\|L_{\mathcal I}\|$ | 4.555 | 8.776 | 13.223 | 17.928 | 22.907 | 28.165 | 33.694 | 39.487 |
| $\|L_{\mathcal I}\|/Q$ | 0.451 | 0.565 | 0.653 | 0.723 | 0.782 | 0.834 | 0.881 | 0.924 |
| $\|L_{\mathcal I}\|/Q^{3/2}$ | 0.142 | 0.143 | 0.145 | 0.145 | 0.145 | 0.143 | 0.142 | 0.141 |
| $\Lambda_N/\|L_{\mathcal I}\|$ | 0.60 | 0.61 | 0.63 | 0.64 | 0.65 | 0.66 | 0.67 | 0.68 |

The pairing lower bound captures 60–68% of the norm; $\|L_{\mathcal I}\|/Q^{3/2}$ is flat, $\|L_{\mathcal I}\|/Q$ grows.

**5.5 Size two (Theorem E)** (`code_B/dp2_check.py`, which builds DP26's $2\times2$ weight with `code_audit/dp26_weight_test.py`).
- `identity`: brute force on the $4^N$ cells, $N=3,\dots,6$, for the biases of DP26 Lemma 10 (computed by the audit's value iteration), random biases
  and zero biases. $p(R_0)=1$; the split of step 2 holds to relative error $\le1.1\cdot10^{-15}$; the commutator formula of step 3 holds on every final
  continuing cell to relative error $\le1.5\cdot10^{-13}$; and $\int_{F_N}q(L(pb)-bLp)^2=s^N\,\mathbb E_a[(\text{formula})^2]$ to $\le7\cdot10^{-14}$.
- `moments`: exact enumeration of all $2^N$ sign paths. Lemma 10's biases equal $\frac14$ on every path for $N\le20$:

  | $N$ | 4 | 8 | 12 | 16 | 20 |
  |---|---|---|---|---|---|
  | $\mathbb E_{\mathbb P}Z_N^2/N$ | 0.248 | 0.490 | 0.727 | 0.959 | 1.186 |
  | $\mathbb E_a(\sum_k\gamma_kX_k\omega_{k+1})^2/N$ | 3.80 | 4.80 | 5.37 | 5.85 | 6.32 |
  | $F_N$ part of $\|L_{\mathcal I}f\|^2_W$, $/N^2$ | 1.20 | 1.65 | 1.89 | 2.08 | 2.27 |
  | same, zero biases | 1.11 | 1.37 | 1.42 | 1.44 | 1.45 |

  For $a\equiv\frac14$, $\mathbb E_{\mathbb P}Z_N^2/N$ is still in its transient: it tends to $2a\cdot\frac{\kappa_a a}{1-\kappa_a}+a^2\approx15.6$ only after $\gtrsim(1-\kappa_a)^{-1}\approx125$ steps.
  Lemma 12's lower bound $(\mathbb EZ_N^2)^{1/2}-3\sqrt N$ is still negative here. The $\sqrt{\log}$ effect is therefore invisible at these sizes, consistent with the audit.
- `bellman`: value iteration for $m_N=\sup_a\mathbb E_{\mathbb P}Z_N^2$ (the quantity of DP26 Lemma 10). It uses a uniform $z$-grid on $[0,z_{\max}]$, linear interpolation,
  linear extension beyond $z_{\max}$, and 101 bias values in $[0,\frac14]$; one run takes about 4 min. The best *constant* bias is computed exactly
  ($\mathbb EZ_{j+1}=\kappa_a(\mathbb EZ_j+a)$, $\mathbb EZ^2_{j+1}=\mathbb EZ_j^2+2a\mathbb EZ_j+a^2$, optimized over 250 values of $a$; the optimum is $a=\frac14$ in every case):

  | $N$ | 16 | 64 | 256 | 1024 | 4096 |
  |---|---|---|---|---|---|
  | $m_N/N$, $z_{\max}=1500$, $\Delta z=0.1$ | 0.961 | 3.398 | 8.974 | 14.547 | 18.274 |
  | $m_N/N$, $z_{\max}=3000$, $\Delta z=0.2$ | 0.966 | 3.403 | 8.986 | 14.699 | 18.909 |
  | best constant bias, exact, $/N$ | 0.959 | 3.397 | 8.979 | 13.715 | 15.144 |
  | $m_N/(N\log N)$ (second grid) | 0.348 | 0.818 | 1.621 | 2.121 | 2.273 |

  Up to $N\approx256$ the optimal biases are $\frac14$ on the relevant range. At $N=4096$ the adaptive value is 21–25% above every constant bias,
  and above the constant-bias limit $15.6$. The optimal bias at large $z$ is small ($0.025$–$0.028$ at $z=750$–$1500$), as in DP26's mechanism. The
  last column depends on the grid at the 4% level (truncation at $z_{\max}$). This range is far too short to separate $N\log N$ from other slow growth, and
  Lemma 12's bound $\sqrt{m_N/N}-3\approx1.3$ at $N=4096$ still only gives $\|L_{\mathcal I}f\|^2\gtrsim0.6N^2$.

---

## 6. The classical characteristic (obstruction) [proved] and what is open

Theorem D is a statement about the dyadic characteristic, which is the setting of P114 §5–§6 and of NOTE §2. It does **not** transfer directly to
the classical characteristic $\sup_{J\ \text{interval}}$: let $I\in\mathcal I_1$ be the right child $(R_0)_{-+}$ of the left half; its right endpoint $x_0=\frac12$ is approached from the
left by the final interval $I_{++\cdots+}$ ($p=c2^N$) and from the right by the exit $(R_0)_{+-}$ ($p=c$). For $J=(x_0-4^{-N},x_0+4^{-N})$,
$\langle p\rangle_J\langle p^{-1}\rangle_J=\frac14(2^N+1)(2^{-N}+1)\ge2^{N-2}$, and $[p]_{A_2}\le[W]_{A_2}$ for the classical characteristics ($p=v_{e_1}$; scalar facts, §0).
So the classical characteristic of $W_N$ is $\ge2^{N-2}$. The same happens for the $2\times2$ weight of Theorem E. A classical counterexample needs a
remodeled weight (as DPTV do for the Hilbert transform; NOTE §2(b)) or a construction in which high values of $p$ never touch low ones. Remodeling
is delicate here because the averaging sets of $L_{\mathcal S}$ must stay intervals. [open; not attempted beyond this remark]

---

## 7. Remaining gap and the smallest missing lemma

- $d\ge3$ (dyadic): settled, $N_d(Q)\asymp_dQ^{3/2}$ (Theorem D).
- $d=2$: $cQ\sqrt{\log Q}\le N_2(Q)\le CQ^{3/2}$ (Theorem E, conditional on DP26 Lemmas 10–11; (UB)). The question "is $\alpha^*_2<3/2$?" is open.
  The natural conjecture, by analogy with DP26 Theorem 1, is $N_2(Q)\asymp Q\sqrt{1+\log Q}$.
- Constructor A's M1 is false in $d=2$ as well (Corollary 4.1, conditional); for $d\ge3$ it is false unconditionally (Corollary 3.1).
- **Smallest missing lemma (M2; real $2\times2$ weights, $[W]^{dy}_{\mathbf A_2}\le Q$).** Write $W$ in DP26's Schur coordinates for the direction $e_1$
  (`eq:coords`: $p=V_{11}$, $q=W_{22}$, $b=-W_{12}/q$, $W=\begin{pmatrix}p^{-1}+qb^2&-qb\\-qb&q\end{pmatrix}$). For every $\frac12$-sparse $\mathcal S$ and $R\in\mathcal D$:
  $$\big\|[M_b,L_{\mathcal S(R)}](\mathbf 1_Rp)\big\|_{L^2(q)}^2=\Big\|\sum_{I\in\mathcal S(R)}\mathbf 1_I\,p_I\,(b-b^p_I)\Big\|_{L^2(q)}^2\ \le\ C\,Q^{2}(1+\log Q)\,p(R).$$
  M2 implies $N_2(Q)\lesssim Q\sqrt{1+\log Q}$ for real weights, which together with Theorem E would give $N_2(Q)\asymp Q\sqrt{1+\log Q}$. Proof of the implication:
  1. Rotate a test direction $e$ to $e_1$ by a real orthogonal $O$, as in DP26 §2.1; this preserves the characteristic and all norms.
  2. With $\mathcal S(R)$ in place of $T^R$, DP26's `eq:testsplit` reads $\|\Phi_Re_1\|^2_W=\int(L_{\mathcal S(R)}(\mathbf 1_Rp))^2/p+(\text{the left side of M2})$, and $\|\mathbf 1_Re_1\|^2_V=p(R)$.
  3. The first term is $\le c_1^2[1/p]^2_{A_2^{\mathcal D}}p(R)\le c_1^2Q^2p(R)$, by the scalar sparse bound and $[1/p]=[p]=[v_{e_1}]\le Q$ (§0).
  4. So M2 gives $T_{loc}(\mathcal S,W)\lesssim Q\sqrt{1+\log Q}$. The same holds for $V$, which is again a real $2\times2$ weight with characteristic $Q$. Conclude with Theorem A.

  M2 is the sparse analogue of the estimate DP26 prove for the second term of `eq:testsplit` (their §§2.2–2.5: stopping partition, centered blocks,
  selection of descendants), where it gives their Theorem 1 upper bound $CQ\sqrt{1+\log Q}$. Theorem E shows that the factor $\log Q$ in M2 cannot be removed
  [conditional on DP26 Lemmas 10, 11]. I did not attempt to adapt DP26 §2 to $L_{\mathcal S}$. The main difference is that $L_{\mathcal S}$ has no
  cancellation; the commutator, however, does, since $\int_I(b-b^p_I)p=0$.
- Also open: the classical characteristic (§6), and the upper bound for complex Hermitian $2\times2$ weights (M2 and DP26 §2 are for real weights).
  The lower bounds of Theorems D and E hold for $N_d(Q)$ as defined, since real weights are admissible.

## Post-audit fixes (applied by the coordinator, 2026-12-07 04:25 PT; verbatim from `audit_hostile_B.md`; wording only)
- **F1 (scope).** Read the sentence after Theorem D as: "So, in the dyadic form posed in P114 §5–§6, **the answer is negative for every matrix
  size d ≥ 3**. NOTE §2 locks d = 2; that case is not settled by Theorem D (see Theorem E and §7)."
- **F2 (credit and novelty).** (a) The weight, test pair and trace formula are DP26 §4's. The unipotent mechanism also drives BYY's classical CZO
  lower bound (arXiv:2609.33560, Prop. `prop:matrix-weight`); there, the even-kernel pieces likewise need 3×3 unipotent weights, while the odd ones
  work with 2×2. (b) Cruz-Uribe's survey (arXiv:2508.13352) states that the 3/2 exponent "is also the best possible for sparse operators", citing
  Treil–Volberg; but Treil–Volberg's Theorem 2.4 concerns the weight-dependent L̃_{E,W}. As far as we can tell, Theorem D is the first proof for
  L_S ⊗ I_d, and only for d ≥ 3. (c) For the class of convex-body sparse operators (kernels |φ_Q| ≤ 1), sharpness already follows from DPTV plus
  P114's domination; the novelty is specific to the positive operator.
- **F3 (optional).** Theorem E (d = 2): DP26 Lemma 11 was re-checked by the hostile audit, so the essential external input is DP26 Lemma 10.

