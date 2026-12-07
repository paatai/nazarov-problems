# N004 — Constructor B (attack on the missing lemmas M1, M2)

Curated by Paata Ivanisvili

Status: second save. Notation as in `NOTE.md` §2 and `constructor_A.md` §0. Unless stated otherwise $p>2$,
$p'=p/(p-1)$, $r=p/2$, $r'=p/(p-2)$. By the self-duality noted in NOTE §2 ((E_p) for $(v,w)$ is (E_{p'}) for
$(w,v)$, and the list (b_p) is mapped to itself), the case $p<2$ is the case $p>2$ for the swapped pair, so
nothing is lost by assuming $p>2$.
For a dyadic interval $I$: $X_I=\langle v\rangle_I$, $Y_I=\langle w\rangle_I$, $p_I=\Delta_Iv/X_I$, $q_I=\Delta_Iw/Y_I$,
$\eta_I=X_IY_I^{p-1}$ (so (B1) is $\sup_I\eta_I\le C_{B1}$).

## Summary of claims

| # | Claim | Tag |
|---|---|---|
| B-1 | **Theorem 1.** For $p>2$ the quadratic $A_p$ condition is equivalent to a scalar Sawyer testing condition (MT) for the positive maximal operator $g\mapsto\sup_{Q\ni x}\langle w\rangle_Q\langle gv\rangle_Q$: $c_p\,C_{MT}\le[w,v]_{p,p}^{2r'}\le r^{r'}C_{MT}$ | [proved] §1 |
| B-2 | **Theorem 2.** For every $1<p<\infty$, (B1) and the family testing on $v$ imply Sawyer testing for the dyadic maximal operator $M(\cdot v):L^{p'}(v)\to L^{p'}(w)$: $C_{MS}\le 8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}\widetilde C_{A2}$, and $\widetilde C_{A2}\le(\frac{\beta_p}{2}C_{B3}^{1/p'}+\frac14C_{B5}^{1/p'})^{p'}$. The key is one multiplier with signs alternating along the principal intervals of $v$. | [proved] §2 |
| B-3 | **Theorem 3 = M1.** For $p>2$: $[w,v]_{p,p}^{2r'}\le r^{r'}C_{B1}^{r'/(p-1)}\big(8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}(\frac{\beta_p}{2}C_{B3}^{1/p'}+\frac14C_{B5}^{1/p'})^{p'}\big)$. So **(b_p) ⇒ quadratic $A_p$**, quantitatively, using only (B1), (B3), (B5) | [proved] §3 |
| B-4 | Corollary: by B-3 the missing lemma M1 of constructor A is settled. With constructor A's Theorem C, (b_p) ⇒ (E_p) at exponent $p>2$ **iff** M2 holds, i.e. iff (b_p) ⇒ (LT_p) quantitatively | [conditional on constructor A's Theorem C / Corollary C.1, unaudited] §3 |
| B-5 | Corollary: (b_p) implies the two-weight bounds $\|M(gv)\|_{L^{p'}(w)}\le p\,C_{MS}^{1/p'}\|g\|_{L^{p'}(v)}$ and $\|M(fw)\|_{L^{p}(v)}\le p'\,C_{MS*}^{1/p}\|f\|_{L^{p}(w)}$ for the dyadic maximal operator, for every $1<p<\infty$ | [proved] §2 |
| B-6 | Sufficient Carleson condition for (LT_p): if $\sum_{I\subseteq J}q_I^2\eta_I^{2/p}v(I)\le K v(J)$ for all $J$, then $C_{LT}\le(r'K)^{r'}$ | [proved] §4 |
| B-7 | Model computations (flat trees, spines, gap trees): in each, (LT_p) is bounded by powers of the (b_p) constants | [heuristic / proved in the model] §5 |
| B-8 | Constrained search: with $C_{B2},\dots,C_{B5}\le10$ (normalized, $C_{B1}=1$), depth 6–10, $p=3$: $C_{MT}\le2$ and $C_{LT}\le 46$, with no growth in the depth | [numerical] §6 |
| M2 | (b_p) ⇒ (LT_p) | **open** (smallest missing statement, §7) |

## 0. Conventions I checked against NOTE.md

- (B1) $X_JY_J^{p-1}\le C_{B1}$.
- (B2) $\int_J(\sum_{I\subseteq J}|\Delta_Iw|^2\chi_I)^{p/2}v\le C_{B2}\,w(J)$.
- (B3) $\int_J(\sum_{I\subseteq J}|\Delta_Iv|^2\chi_I)^{p'/2}w\le C_{B3}\,v(J)$.
- (B4) $\int_J(\sum_{I\subseteq J}|p_Iq_I|Y_I\chi_I)^{p}v\le C_{B4}\,w(J)$; (B5) $\int_J(\sum_{I\subseteq J}|p_Iq_I|X_I\chi_I)^{p'}w\le C_{B5}\,v(J)$.
- (LT_p) $\int_J(\sum_{I\subseteq J}|\Delta_Iw|^2\frac{X_I}{Y_I}\chi_I)^{r'}w\le C_{LT}\,v(J)$
  (constructor A writes $\frac14|\Delta_Iw|^2$; the factor only changes $C_{LT}$ by $4^{-r'}$).
- quadratic $A_p$: $[w,v]_{p,p}$ = best constant in $\|(\sum_Q(a_QY_Q)^2\chi_Q)^{1/2}\|_{L^p(v)}\le C\|(\sum_Qa_Q^2\chi_Q)^{1/2}\|_{L^p(w)}$
  over finitely supported real $(a_Q)_{Q\in\mathcal D}$.
- Haar functions: $h_I=|I|^{-1/2}(\chi_{I_-}-\chi_{I_+})$. Then $(u,h_I)h_I(x)=\langle u\rangle_{I_x}-\langle u\rangle_I$ for $x\in I$,
  where $I_x$ is the child of $I$ containing $x$. Consequently, for dyadic $K'\subseteq K$ and $x\in K'$,
  $$\sum_{I:\,K'\subsetneq I\subseteq K}(u,h_I)h_I(x)=\langle u\rangle_{K'}-\langle u\rangle_K.\tag{0.1}$$

**Testing constants used below.** For a dyadic $R$ and $x\in R$, put $M_Rv(x)=\sup_{x\in Q\subseteq R}X_Q$ and
$\mathcal M_R(x)=\sup_{x\in Q\subseteq R}X_QY_Q$ (dyadic $Q$). Then
$$C_{MS}:=\sup_R\frac{1}{v(R)}\int_R(M_Rv)^{p'}w,\qquad C_{MT}:=\sup_R\frac1{v(R)}\int_R\mathcal M_R^{\,r'}\,w,$$
$$\widetilde C_{A2}:=\sup\Big\{\frac1{v(J)}\int\Big|\sum_{I\subseteq J}\sigma_I(v,h_I)h_I\Big|^{p'}w\ :\ J\in\mathcal D,\ \sigma\ \text{finitely supported},\ |\sigma_I|\le1\Big\}.$$
(Here $0/0:=0$.) $C_{MS}$ is Sawyer's testing constant for the dyadic maximal operator $M(\cdot v):L^{p'}(v)\to L^{p'}(w)$.
$\widetilde C_{A2}$ is the localized form of (A2_p).
- $\widetilde C_{A2}\le\mathfrak N^{p'}$: a finitely supported $\sigma\in[-1,1]^{\mathcal D}$ is an average of sign sequences, and duality gives $\|T_\sigma(\chi_Jv)\|_{L^{p'}(w)}\le\mathfrak N v(J)^{1/p'}$.
- By constructor A's Lemma 1.3(ii), $\widetilde C_{A2}\le C_{A2}$ (not needed below).

## 1. Theorem 1: quadratic $A_p$ = maximal testing (p > 2)

**Theorem 1 [proved].** Let $p>2$ and let $v,w$ be weights. Then
$$\Big(\frac{1-2^{1-r'}}{2^{r'}}\Big)^{r'}C_{MT}\ \le\ [w,v]_{p,p}^{\,2r'}\ \le\ r^{r'}\,C_{MT}.$$

*Novelty not checked against the literature. The argument is the standard linearization of an $\ell^2$-valued
inequality by $L^{p/2}$-duality, followed by Sawyer's testing theorem for positive dyadic maximal operators.*

**Identity (1.1).** Let $b_Q\ge0$ be finitely supported, $B=\sum_Qb_Q\chi_Q$, and $g\ge0$. Since
$Y_Q^2\int_Qgv=Y_Q\langle gv\rangle_Q\,w(Q)$,
$$\int\Big(\sum_Qb_QY_Q^2\chi_Q\Big)g\,v\,dx=\int\Big(\sum_Qb_Q\chi_Q\,Y_Q\langle gv\rangle_Q\Big)w\,dx.\tag{1.1}$$
With $b_Q=a_Q^2$, the quadratic inequality reads $\|\sum_Qb_QY_Q^2\chi_Q\|_{L^r(v)}\le[w,v]_{p,p}^2\|B\|_{L^r(w)}$.

**Lemma 1.2 (Sawyer's testing theorem for positive dyadic maximal operators, with constant) [proved].**
- *Hypotheses.* $1<t<\infty$; $\sigma,u$ weights; $R_0$ a dyadic interval; $\mathcal Q$ a finite family of dyadic subintervals of $R_0$; $\lambda_Q\ge0$.
- *Definition.* $\mathcal M(g\sigma)(x)=\max\{\lambda_Q\langle g\sigma\rangle_Q:Q\in\mathcal Q,\ Q\ni x\}$ (0 if there is no such $Q$).
- *Testing assumption.* For every dyadic $R\subseteq R_0$,
$$\int_R\Big(\max_{Q\in\mathcal Q,\ x\in Q\subseteq R}\lambda_Q\langle\sigma\rangle_Q\Big)^tu\,dx\le A\,\sigma(R).$$
- *Conclusion.* $\|\mathcal M(g\sigma)\|_{L^t(u)}\le t'A^{1/t}\|g\|_{L^t(\sigma)}$ for all $g\ge0$.

*Proof.*
1. **Level sets.** Fix $a>1$. For $k\in\mathbb Z$ let $\mathcal Q_k$ be the maximal elements of $\{Q\in\mathcal Q:\lambda_Q\langle g\sigma\rangle_Q>a^k\}$. Then $\Omega_k:=\bigcup\mathcal Q_k=\{\mathcal M(g\sigma)>a^k\}$, a disjoint union.
2. **Disjoint pieces.** For $Q\in\mathcal Q_k$ put $E_k(Q)=Q\setminus\Omega_{k+1}$.
   - The sets $E_k(Q)$, over $k\in\mathbb Z$ and $Q\in\mathcal Q_k$, are pairwise disjoint. For equal $k$ the $Q$'s are disjoint. For $k<k'$, $E_{k'}(Q')\subseteq\Omega_{k'}\subseteq\Omega_{k+1}$, which misses $E_k(Q)$.
   - Also $\{a^k<\mathcal M\le a^{k+1}\}=\bigsqcup_{Q\in\mathcal Q_k}E_k(Q)$.
3. **Reduction to a Carleson sum.** Since $a^k<\lambda_Q\langle g\sigma\rangle_Q=\lambda_Q\langle\sigma\rangle_Q\langle g\rangle^\sigma_Q$ for $Q\in\mathcal Q_k$ (note $\sigma(Q)>0$ there),
$$\int\mathcal M(g\sigma)^tu\le\sum_ka^{(k+1)t}\sum_{Q\in\mathcal Q_k}u(E_k(Q))\le a^t\sum_{Q}c_Q(\langle g\rangle^\sigma_Q)^t,\qquad c_Q:=(\lambda_Q\langle\sigma\rangle_Q)^t\sum_{k:\,Q\in\mathcal Q_k}u(E_k(Q)).$$
4. **Carleson condition.** For dyadic $R\subseteq R_0$, $\sum_{Q\subseteq R}c_Q\le A\sigma(R)$. Indeed, the sets $E_k(Q)$ with $Q\subseteq R$ are disjoint subsets of $R$, and on $E_k(Q)$ the maximal function in the testing assumption is $\ge\lambda_Q\langle\sigma\rangle_Q$.
5. **Dyadic Carleson embedding.** If $\sum_{Q\subseteq R}c_Q\le A\sigma(R)$ for all $R$, then $\sum_Qc_Q(\langle g\rangle^\sigma_Q)^t\le A(t')^t\|g\|^t_{L^t(\sigma)}$.
   - Write the sum as $\int_0^\infty\sum_{Q:(\langle g\rangle^\sigma_Q)^t>s}c_Q\,ds$.
   - The intervals in the inner sum lie in the maximal ones, which are disjoint and contained in $\{M^\sigma g>s^{1/t}\}$, where $M^\sigma g=\sup_{Q\ni x}\langle g\rangle^\sigma_Q$.
   - So the sum is $\le A\int(M^\sigma g)^t\,d\sigma\le A(t')^t\|g\|^t_{L^t(\sigma)}$, by Doob's maximal inequality for the dyadic martingale of $g$ under $\sigma$.
6. Let $a\downarrow1$. ∎

**Proof of the upper bound in Theorem 1.**
1. Let $(a_Q)$ be finitely supported. The maximal intervals of the support are disjoint, and both sides of the quadratic inequality split as sums of $p$-th powers over them. So we may assume the support $\mathcal Q$ lies in one dyadic $R_0$.
2. By $L^r(v)$–$L^{r'}(v)$ duality it suffices to bound $\int(\sum b_QY_Q^2\chi_Q)gv$ for $g\ge0$ supported in $R_0$ with $\|g\|_{L^{r'}(v)}=1$.
3. By (1.1), this is $\le\int B\cdot\mathcal M(gv)\,w\le\|B\|_{L^r(w)}\|\mathcal M(gv)\|_{L^{r'}(w)}$, where $\mathcal M(gv)(x)=\max_{Q\in\mathcal Q,Q\ni x}Y_Q\langle gv\rangle_Q$.
4. Apply Lemma 1.2 with $t=r'$, $t'=r$, $\lambda_Q=Y_Q$, $\sigma=v$, $u=w$, $A=C_{MT}$; the testing assumption holds because $\lambda_Q\langle\sigma\rangle_Q=X_QY_Q$. This gives $\|\mathcal M(gv)\|_{L^{r'}(w)}\le rC_{MT}^{1/r'}$.
5. Hence $[w,v]_{p,p}^2\le rC_{MT}^{1/r'}$. ∎

**Proof of the lower bound in Theorem 1.**
1. **Trivial cases.** Fix a dyadic $R$ and $m\ge0$. If $X_RY_R=0$ the integrand in $C_{MT}$ vanishes $w$-a.e. on $R$. Indeed, $w(R)=0$, or else $v(R)=0$, and then $X_Q=0$ for all $Q\subseteq R$. Assume $X_RY_R>0$.
2. **Stopping families.** Let $\mathcal M^{(m)}(x)=\max\{X_QY_Q:x\in Q\subseteq R,\ |Q|\ge2^{-m}|R|\}$. Let $\mathcal Q_k$ be the maximal intervals among those $Q$ with $X_QY_Q>2^k$, and $\Omega_k=\bigcup\mathcal Q_k=\{\mathcal M^{(m)}>2^k\}$.
3. **Choice of coefficients.** Put $c_k=2^{k(r'-1)}$ and $b_Q=\sum_{k:Q\in\mathcal Q_k}c_k$. This is finitely supported, since for $k$ small $\mathcal Q_k=\{R\}$ and the geometric series converges. Then $B=\sum_kc_k\chi_{\Omega_k}$.
4. **Size of $B$.** If $\mathcal M^{(m)}(x)\in(2^{k_x},2^{k_x+1}]$, then $B(x)=\sum_{k\le k_x}c_k\le(1-2^{1-r'})^{-1}\mathcal M^{(m)}(x)^{r'-1}$. Since $(r'-1)r=r'$, with $I_m:=\int_R(\mathcal M^{(m)})^{r'}w<\infty$,
$$\|B\|_{L^r(w)}\le(1-2^{1-r'})^{-1}I_m^{1/r}.$$
5. **Upper bound for the pairing.** By (1.1) with $g=\chi_R$, Hölder, and the quadratic inequality,
$$\sum_Qb_Qw(Q)X_QY_Q=\int\Big(\sum_Qb_QY_Q^2\chi_Q\Big)\chi_Rv\le[w,v]_{p,p}^2\|B\|_{L^r(w)}v(R)^{1/r'}.$$
6. **Lower bound for the pairing.** The left side is $\ge\sum_kc_k2^kw(\Omega_k)=\sum_k2^{kr'}w(\Omega_k)\ge2^{-r'}I_m$.
7. **Conclusion.** Combining, $I_m^{1/r'}\le2^{r'}(1-2^{1-r'})^{-1}[w,v]_{p,p}^2v(R)^{1/r'}$. Let $m\to\infty$ by monotone convergence. ∎

**Remark 1.3.**
- The lower-bound proof shows more: the weak-type bound $\lambda^{r'}w(\{\mathcal M_R>\lambda\})\le[w,v]_{p,p}^{2r'}v(R)$.
- Check on constructor A's example C10 (saturated spine with $N$ levels, $\alpha=2$): there $C_{MT}\gtrsim N$, so $[w,v]_{p,p}\gtrsim N^{(p-2)/(2p)}$, matching constructor A's computation. Numerically, $C_{MT}/C_{B1}^{2/(p-2)}=4.9,6.2,7.5,8.8,10.1$ for $N=6,8,10,12,14$ at $p=3$ (`code_B/conds.py`).

## 2. Theorem 2: the family testing implies maximal-function testing

**Theorem 2 [proved].** Let $1<p<\infty$. Then
$$C_{MS}\le 8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}\,\widetilde C_{A2}.$$
By symmetry, $\sup_R\frac1{w(R)}\int_R(M_Rw)^pv\le8^pC_{B1}+(8/3)^p\widetilde C_{A1}$, with $\widetilde C_{A1}$ the localized form of (A1_p).

*Proof.*
1. **Setup.**
   - Fix a dyadic $R$ and $m\ge0$. Let $\mathcal D_m(R)$ be the set of dyadic $Q\subseteq R$ with $|Q|\ge2^{-m}|R|$, and $Q_m(x)$ the interval of $\mathcal D_m(R)$ of length $2^{-m}|R|$ containing $x$.
   - Let $M^{(m)}v(x)=\max\{X_Q:x\in Q\in\mathcal D_m(R)\}$.
   - We may assume $X_R>0$; otherwise $v=0$ a.e. on $R$ and there is nothing to prove.
2. **Principal intervals.**
   - $\mathcal F_0=\{R\}$. For $F\in\mathcal F_j$, its children $\mathrm{ch}(F)$ are the maximal $F'\in\mathcal D_m(R)$ with $F'\subsetneq F$ and $X_{F'}>2X_F$. Let $\mathcal F_{j+1}=\bigcup_{F\in\mathcal F_j}\mathrm{ch}(F)$ and $\mathcal F=\bigcup_j\mathcal F_j$, a finite family. Elements of $\mathcal F_j$ have generation $j$.
   - Put $E_F=F\setminus\bigcup\mathrm{ch}(F)$. The $E_F$ partition $R$, and each is a union of intervals $Q_m(x)$.
   - For $Q\in\mathcal D_m(R)$ let $\pi(Q)$ be the smallest $F\in\mathcal F$ containing $Q$.
3. **Fact (a): $M^{(m)}v\le2X_F$ on $E_F$.**
   - Let $x\in E_F$, with principal chain $R=F_0\supsetneq F_1\supsetneq\dots\supsetneq F_J=F$, and let $x\in Q\in\mathcal D_m(R)$.
   - If $Q\subseteq F$, then $X_Q\le2X_F$, for otherwise $Q$ would lie in a child of $F$ containing $x$.
   - If $F_{j+1}\subsetneq Q\subseteq F_j$ with $j<J$, then $\pi(Q)=F_j$. So $X_Q\le2X_{F_j}\le X_{F_{j+1}}\le X_F$, using that $X_{F_0}<X_{F_1}<\dots<X_{F_J}$ with ratios $>2$.
4. **The multiplier.** Let $\epsilon_Q=(-1)^{\mathrm{gen}(\pi(Q))}$ for $Q\in\mathcal D_m(R)$ with $|Q|>2^{-m}|R|$, and $\epsilon_Q=0$ otherwise. Let $L=\sum_Q\epsilon_Q(v,h_Q)h_Q$, a localized multiplier admissible in $\widetilde C_{A2}$.
5. **Fact (b): formula for $L$ on $E_F$.** Let $x\in E_F$ with the chain of step 3. The intervals $Q\ni x$ in the sum are those with $F_{j+1}\subsetneq Q\subseteq F_j$, sign $(-1)^j$, for $j<J$, and those with $Q_m(x)\subsetneq Q\subseteq F_J$, sign $(-1)^J$. By (0.1),
$$L(x)=\sum_{j=0}^{J-1}(-1)^j\big(X_{F_{j+1}}-X_{F_j}\big)+(-1)^J\big(X_{Q_m(x)}-X_{F}\big).$$
6. **Fact (c): $|L|>\frac34X_F$ on the drop set $D_F:=\{x\in E_F:X_{Q_m(x)}<X_F/4\}$.**
   - If $J=0$: $|L(x)|=X_R-X_{Q_m(x)}>\frac34X_R$.
   - If $J\ge1$: the last two terms combine to $(-1)^{J-1}\big(2X_F-X_{F_{J-1}}-X_{Q_m(x)}\big)$, of size $>2X_F-X_{F_{J-1}}-\frac14X_F$.
   - The first $J-1$ terms are bounded by $\sum_{j\le J-2}(X_{F_{j+1}}-X_{F_j})\le X_{F_{J-1}}$.
   - Since $X_{F_{J-1}}<X_F/2$, $|L(x)|>2X_F-2X_{F_{J-1}}-\frac14X_F>\frac34X_F$.
7. **Summation.** By (a), $\int_R(M^{(m)}v)^{p'}w\le2^{p'}\sum_{F}X_F^{p'}w(E_F)$. Split $E_F$ into $D_F$ and its complement.
   - **On $E_F\setminus D_F$:** this is a union of intervals $Q=Q_m(x)$ with $X_F\le4X_Q$, and for each such $Q$, by (B1),
$$X_Q^{p'}w(Q)=X_Q^{p'-1}Y_Q\,v(Q)=\eta_Q^{1/(p-1)}v(Q)\le C_{B1}^{1/(p-1)}v(Q).$$
   - **On $D_F$:** by (c), $X_F^{p'}w(D_F)\le(4/3)^{p'}\int_{D_F}|L|^{p'}w$.
   - **Total.** Summing over $F$ (the $E_F$ are disjoint),
$$\int_R(M^{(m)}v)^{p'}w\le2^{p'}\Big[4^{p'}C_{B1}^{1/(p-1)}v(R)+(4/3)^{p'}\int|L|^{p'}w\Big]\le\Big[8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}\widetilde C_{A2}\Big]v(R).$$
8. Let $m\to\infty$ by monotone convergence. ∎

**Lemma 2.1 [proved; this is constructor A's Theorem B(c), localized, re-derived here].**
$\widetilde C_{A2}^{1/p'}\le\frac{\beta_p}2C_{B3}^{1/p'}+\frac14C_{B5}^{1/p'}$, where $\beta_p=\max(p,p')-1$.

*Proof.*
1. **Tools.**
   - For a weight $u$ and $u(I)>0$, write $\Delta_I(fu)=H^u_ID^u_If+\Delta_Iu\,\langle f\rangle^u_I$, where $D^u_If=\langle f\rangle^u_{I_-}-\langle f\rangle^u_{I_+}$ and $H^u_I=2\langle u\rangle_{I_-}\langle u\rangle_{I_+}/(\langle u\rangle_{I_-}+\langle u\rangle_{I_+})$. This is a direct computation.
   - With $d^u_If$ the $u$-martingale difference, $|I|H^u_I|D^u_If|=2\int_I|d^u_If|u$.
   - Burkholder's inequality, for martingales under $u\,dx$ on $J$: $\|(\sum_{I\subseteq J}|d^u_If|^2)^{1/2}\|_{L^p(u)}\le\beta_p\|f\|_{L^p(u)}$.
2. **Duality.** Fix $J$ and $\sigma$ with $|\sigma_I|\le1$, and let $f\in L^p(w)$ be supported on $J$ with $\|f\|_{L^p(w)}\le1$. Then
$$\Big|\int L_\sigma fw\Big|\le\sum_{I\subseteq J}|(v,h_I)||(fw,h_I)|=\frac14\sum_{I\subseteq J}|I||\Delta_Iv||\Delta_I(fw)|.$$
3. **First part (the $H^w_ID^w_If$ term).** It is $\frac12\int\sum_I|\Delta_Iv|\chi_I|d^w_If|w$. By Cauchy–Schwarz in $\ell^2$, Hölder and Burkholder, it is $\le\frac12(C_{B3}v(J))^{1/p'}\beta_p$.
4. **Second part (the $\Delta_Iw\,\langle f\rangle^w_I$ term).** It is $\le\frac14\sum_I|p_Iq_I|X_I\int_I|f|w=\frac14\int_J(\sum_I|p_Iq_I|X_I\chi_I)|f|w$. By Hölder and (B5), it is $\le\frac14(C_{B5}v(J))^{1/p'}$. ∎

**Corollary 2.2 (B-5) [proved].** For every $1<p<\infty$, (b_p) implies
$\|M(gv)\|_{L^{p'}(w)}\le p\,C_{MS}^{1/p'}\|g\|_{L^{p'}(v)}$ for the dyadic maximal operator $M$, with $C_{MS}$ bounded as in Theorem 2 and Lemma 2.1. Symmetrically, $\|M(fw)\|_{L^p(v)}\lesssim\|f\|_{L^p(w)}$.

*Proof.* Lemma 1.2 with $\lambda\equiv1$, $t=p'$, applied to finite families and then by monotone convergence. ∎

*Remark.* The uniform family bound (E_p) therefore controls the two-weight dyadic maximal operator. A single
multiplier would not: the proof uses a multiplier adapted to the stopping structure of $v$.

## 3. Theorem 3: M1 holds

**Theorem 3 (M1) [proved].** Let $p>2$. Then
$$[w,v]_{p,p}^{2r'}\le r^{r'}C_{B1}^{\,r'/(p-1)}C_{MS}\le r^{r'}C_{B1}^{\,r'/(p-1)}\Big(8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}\big(\tfrac{\beta_p}{2}C_{B3}^{1/p'}+\tfrac14C_{B5}^{1/p'}\big)^{p'}\Big).$$

*Proof.*
1. By (B1), $Y_Q\le(C_{B1}/X_Q)^{1/(p-1)}$. Hence
$$(X_QY_Q)^{r'}\le C_{B1}^{r'/(p-1)}X_Q^{r'(p-2)/(p-1)}=C_{B1}^{r'/(p-1)}X_Q^{p'}.$$
2. So $\mathcal M_R^{r'}\le C_{B1}^{r'/(p-1)}(M_Rv)^{p'}$ pointwise, and $C_{MT}\le C_{B1}^{r'/(p-1)}C_{MS}$.
3. Conclude with Theorem 1, Theorem 2 and Lemma 2.1. ∎

*Checks.*
- **Scaling.** Under $v\to sv$, $w\to tw$, both sides scale like $(st^{p-1})^{2/(p-2)}$.
- **C10.** In constructor A's spine C10, (B3) fails at rate $N$, consistent with the failure of $[w,v]_{p,p}$ there.
- **Hypotheses used.** Only (B1), (B3), (B5) enter. (B2) and (B4) are not needed for M1, which confirms constructor A's guess that (B4), (B5) "are irrelevant here" only half-way. (B5) enters through $\widetilde C_{A2}$, but (B5) may be replaceable by (A2_p) itself.

**Corollary 3.1 (B-4) [conditional on constructor A's Theorem C and Corollary C.1, unaudited].**
- For $p>2$, (b_p) ⇒ (E_p) holds quantitatively **iff** M2 holds: $C_{LT}\le\Phi_2(C_{B1},\dots,C_{B5})$.
- Equivalently, a counterexample to (Q_p) must be a weight pair satisfying (b_p) for which (LT_p) fails. The quadratic $A_p$ can no longer fail.
- By Theorem C, $\mathfrak N\approx_p(\text{b}_p\text{ constants})+C_{LT}^{(p-2)/(2p)}$, after absorbing $[w,v]_{p,p}$ via Theorem 3.

## 4. Toward M2: a sufficient Carleson condition

**Proposition 4.1 (B-6) [proved].** Let $p>2$ and
$K:=\sup_J\frac1{v(J)}\sum_{I\subseteq J}q_I^2\,\eta_I^{2/p}\,v(I)$. Then $C_{LT}\le(r'K)^{r'}$.
Under (B1), $K\le C_{B1}^{2/p}\sup_J\frac{1}{v(J)}\sum_{I\subseteq J}q_I^2v(I)$. So (LT_p) holds whenever $(q_I^2)$ is a $v$-Carleson sequence.

*Proof.*
1. **Notation.** Work with finite families of $I$, then pass to the limit by monotone convergence. Let $a_I=|\Delta_Iw|^2X_I/Y_I=q_I^2X_IY_I$ and $F_I(x)=\sum_{x\in I'\subseteq I}a_{I'}$.
2. **Convexity.** Along the chain $I_0\supsetneq I_1\supsetneq\dots$ of intervals containing $x$, telescoping and the mean value theorem give, for $s=r'\ge1$,
$$F_{I_0}^s=\sum_k(F_{I_k}^s-F_{I_{k+1}}^s)\le s\sum_ka_{I_k}F_{I_k}^{s-1}.$$
3. **Hölder.** Let $\Theta=\sup_I\frac{1}{v(I)}\int_IF_I^{r'}w$, which is finite for finite families. Hölder with $(r'-1)/r'=1/r$ gives
$$\int_JF_J^{r'}w\le r'\sum_{I\subseteq J}a_I\int_IF_I^{r'-1}w\le r'\Theta^{1/r}\sum_{I\subseteq J}a_Iv(I)^{1/r}w(I)^{1/r'}.$$
4. **Key identity.** $a_Iv(I)^{1/r}w(I)^{1/r'}=q_I^2|I|X_I^{1+2/p}Y_I^{2(p-1)/p}=q_I^2\eta_I^{2/p}v(I)$.
5. **Bootstrap.** Hence $\Theta\le r'K\Theta^{1/r}$, i.e. $\Theta\le(r'K)^{r'}$. ∎

*Remark.* (B1) alone does not give $K<\infty$. The quantity $\sum_{I\subseteq J}q_I^2v(I)$ measures the $w$-oscillation as seen by $v$. The failure of the Carleson property is exactly where $w$ concentrates (non-$A_\infty$ behaviour seen by $v$). This is the regime of C10, where (B3) fails.

(Sections 5–7 are being written.)
