# N004 — Constructor B (attack on the missing lemmas M1, M2)

Curated by Paata Ivanisvili

Status: final save of this session. Notation as in `NOTE.md` §2 and `constructor_A.md` §0. Unless stated otherwise $p>2$,
$p'=p/(p-1)$, $r=p/2$, $r'=p/(p-2)$. By the self-duality noted in NOTE §2 ((E_p) for $(v,w)$ is (E_{p'}) for
$(w,v)$, and the list (b_p) is mapped to itself), the case $p<2$ is the case $p>2$ for the swapped pair, so
nothing is lost by assuming $p>2$.
For a dyadic interval $I$: $X_I=\langle v\rangle_I$, $Y_I=\langle w\rangle_I$, $p_I=\Delta_Iv/X_I$, $q_I=\Delta_Iw/Y_I$,
$\eta_I=X_IY_I^{p-1}$ (so (B1) is $\sup_I\eta_I\le C_{B1}$).

## Summary of claims

| # | Claim | Tag |
|---|---|---|
| B-1 | **Theorem 1.** For $p>2$ the quadratic $A_p$ condition is equivalent to a scalar Sawyer testing condition (MT) for the positive maximal operator $g\mapsto\sup_{Q\ni x}\langle w\rangle_Q\langle gv\rangle_Q$: $c_p\,C_{MT}\le[w,v]_{p,p}^{2r'}\le r^{r'}C_{MT}$ | [proved] §1 (found independently in `audit_hostile.md` §4.1) |
| B-2 | **Theorem 2.** For every $1<p<\infty$, (B1) and the family testing on $v$ imply Sawyer testing for the dyadic maximal operator $M(\cdot v):L^{p'}(v)\to L^{p'}(w)$: $C_{MS}\le 8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}\widetilde C_{A2}$, and $\widetilde C_{A2}\le(\frac{\beta_p}{2}C_{B3}^{1/p'}+\frac14C_{B5}^{1/p'})^{p'}$. The key is one multiplier with signs alternating along the principal intervals of $v$. | [proved] §2 |
| B-3 | **Theorem 3 = M1.** For $p>2$: $[w,v]_{p,p}^{2r'}\le r^{r'}C_{B1}^{r'/(p-1)}\big(8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}(\frac{\beta_p}{2}C_{B3}^{1/p'}+\frac14C_{B5}^{1/p'})^{p'}\big)$. So **(b_p) ⇒ quadratic $A_p$**, quantitatively, using only (B1), (B3), (B5) | [proved] §3 |
| B-4 | Corollary: by B-3 the missing lemma M1 of constructor A is settled. With constructor A's Theorem C, (b_p) ⇒ (E_p) at exponent $p>2$ **iff** M2 holds, i.e. iff (b_p) ⇒ (LT_p) quantitatively | [conditional on constructor A's Theorem C / Corollary C.1, rated VALID in `AUDIT.md`, not re-checked here] §3 |
| B-5 | Corollary: (b_p) implies the two-weight bounds $\|M(gv)\|_{L^{p'}(w)}\le p\,C_{MS}^{1/p'}\|g\|_{L^{p'}(v)}$ and $\|M(fw)\|_{L^{p}(v)}\le p'\,C_{MS*}^{1/p}\|f\|_{L^{p}(w)}$ for the dyadic maximal operator, for every $1<p<\infty$ | [proved] §2 |
| B-6 | Sufficient Carleson condition for (LT_p): if $\sum_{I\subseteq J}q_I^2\eta_I^{2/p}v(I)\le K v(J)$ for all $J$, then $C_{LT}\le(r'K)^{r'}$ | [proved] §4.1 |
| B-7 | Inside every Y-corona (two-sided ratio-2 stopping for $\langle w\rangle$), $(q_I^2)$ is $w$-Carleson with constant 32 (Lemma 4.3). Hence $C_{LT}\le(\frac{96r'}{1-\theta})^{r'}C^\uparrow_{MT,\theta}$ (Prop. 4.4). **But** $C^\uparrow_{MT,\theta}=\infty$ for some pairs with (b_p), $C_{LT}$, $C_{MT}$ bounded (Remark 4.6), so this route cannot prove M2 | [proved] §4.2–4.3 |
| B-11 | Corrected reduction: $C_{LT}\le(32r')^{r'}C_{MT\Sigma}$, where $C_{MT\Sigma}$ is (MT) with the supremum replaced by the sum over Y-coronas of corona-local suprema (Prop. 4.7). Under $w$, $\log_2\langle w\rangle$ drifts up by $\ge0.279$ per corona transition (Lemma 4.8), and transitions below a level $T$ number $\lesssim\log(T/\langle w\rangle_K)$ on average (Lemma 4.9). For weights of depth $n$: $C_{LT}\le(32r'(n+1))^{r'}C_{MT}$, so (b_p) ⇒ (LT_p) with polynomial loss in $n$ (Cor. 4.10) | [proved] §4.3 |
| B-8 | **$A_\infty$ case of M2.** If $w$ is entropy-$A_\infty$, then $C_{LT}\le(8r'[w]_{\rm Ent})^{r'}C_{MT}$. So (b_p) ⇒ (LT_p) for such $w$, and with Theorem C, (b_p) ⇒ (E_p) | [proved]; the last step is [conditional on constructor A's Theorem C] §4.2 |
| B-9 | Heuristic: long plateaus of $\langle v\rangle\langle w\rangle$ across Y-coronas are paid for by (B1)-slack or by $w$-improbable steps; constructor A's "flat" regime cannot occur inside one corona | [heuristic] §5 |
| B-10 | Constrained search, depth 6–10. With $C_{B2},\dots,C_{B5}\le10$ (normalized, $C_{B1}=1$) at $p=3$: $C_{MT}\le2$ and $C_{LT}\le 46$. A search maximizing $C_{MT\Sigma}$ itself gives $(C_{MT\Sigma}/C_{MT})^{1/r'}\le1.93$ at $p\in\{2.5,3,4\}$, depths 6–12. No growth in the depth in any experiment | [numerical] §6 |
| B-12 | All moments of the number of Y-coronas below a cap, restartable at every interval, via Dubins' upcrossing inequality for the $w$-martingale $1/\langle w\rangle$ (Prop. 7.1). Hence (MT$\Sigma$) follows from (B1), (MT) and the packing condition (P$_a$), $\sup_R\frac1{v(R)}\sum_{Q\in\mathcal Q^*(R)}\langle v\rangle_Q^a\langle w\rangle_Q^{a(p-1)}v(Q)<\infty$ over the stopping intervals of $\Lambda=\langle v\rangle\langle w\rangle$, for some $a<\frac2{p-2}$ (Prop. 7.2). (P$_a$) holds at the endpoint $a=\frac2{p-2}$ by (MT) | [proved] §7.1–7.2 |
| M2 | (b_p) ⇒ (LT_p) | **open**; reduced to the Missing Lemma (P$_a$) for some $a<\frac2{p-2}$ (via (MT$\Sigma$)), §7 |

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
By symmetry, $C_{MS*}:=\sup_R\frac1{w(R)}\int_R(M_Rw)^pv\le8^pC_{B1}+(8/3)^p\widetilde C_{A1}$, with $\widetilde C_{A1}$ the localized form of (A1_p).
Moreover $\widetilde C_{A1}^{1/p}\le\frac{\beta_{p'}}2C_{B2}^{1/p}+\frac14C_{B4}^{1/p}$, by the argument of Lemma 2.1 with the roles of $(v,p')$ and $(w,p)$ exchanged.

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
- **Hypotheses used.** Only (B1), (B3), (B5) enter. (B2) and (B4) are not needed for M1. (B5) enters only through Lemma 2.1, and any other bound for the single multiplier $L$ of Theorem 2 would do.
  - Numerically, with only $C_{B3}\le2$ imposed, the search of §6 never found $C_{MT}>1.6$ [numerical]. So (B5) may be removable, but I have no proof.
- **Numerical sanity check** [numerical], `code_B/verify_thm.py`, 160 random cascade pairs at depth 10, $p\in\{2.5,3,4,6\}$:
  - Facts (a) and (c) hold at every leaf.
  - The final inequality of Theorem 2 holds with ratio $\le0.09$.
  - The upper bound of Theorem 1 holds, tested against random and adversarial $b_Q$, with ratio $\le0.82$.
  - On the C10 spine the alternating-sign multiplier has $\int|L|^{p'}w/v(R)$ growing linearly in $N$, as it must.

**Corollary 3.1 (B-4) [conditional on constructor A's Theorem C and Corollary C.1; the hostile audit `AUDIT.md` rates both VALID; I did not re-check them].**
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

### 4.2 Reduction of (LT_p) to a penalized maximal condition

**Lemma 4.2 (Carleson domination) [proved].**
- *Hypotheses.* $u$ a weight; $R$ dyadic; $\alpha_I,c_I\ge0$ for $I\subseteq R$; $1<t<\infty$. Assume $\sum_{I\subseteq J}\alpha_Iu(I)\le A\,u(J)$ for every dyadic $J\subseteq R$.
- *Conclusion.*
$$\Big\|\sum_{I\subseteq R}\alpha_Ic_I\chi_I\Big\|_{L^t(u)}\le A\,t\,\Big\|\sup_{x\in I\subseteq R}c_I\Big\|_{L^t(u)}.$$

*Proof.*
1. Let $h\ge0$ with $\|h\|_{L^{t'}(u)}=1$, and $\mathcal C(x)=\sup_{x\in I\subseteq R}c_I$. Then
$$\int\sum_I\alpha_Ic_I\chi_Ih\,u=\sum_I\alpha_Iu(I)\,c_I\langle h\rangle^u_I\le\sum_I\alpha_Iu(I)\inf_I(\mathcal C\cdot M^uh),$$
where $M^u$ is the dyadic $u$-maximal operator on $R$.
2. **Carleson lemma.** For $F\ge0$, $\sum_I\alpha_Iu(I)\inf_IF\le A\int Fu$. By the layer-cake formula, the $I$ with $\inf_IF>s$ lie in maximal ones, which are disjoint and contained in $\{F>s\}$.
3. Hence the sum is $\le A\int\mathcal C\,M^uh\,u\le A\|\mathcal C\|_{L^t(u)}\,t\,\|h\|_{L^{t'}(u)}$, by Doob's maximal inequality. ∎

**Y-coronas.** For a dyadic $R$:
- $\mathcal G(R)$: $R\in\mathcal G(R)$, and the children of $G\in\mathcal G(R)$ are the maximal dyadic $G'\subsetneq G$ with $Y_{G'}>2Y_G$ or $Y_{G'}<\frac12Y_G$.
- $\mathrm{cor}(G)$: the dyadic $I\subseteq G$ not contained in a child.
- $\kappa_R(I)$: for $I\subseteq R$, the number of $G\in\mathcal G(R)$ with $I\subseteq G$, minus one.

**Lemma 4.3 [proved].** If $G\in\mathcal G(R)$ and $I_0\in\mathrm{cor}(G)$, then $\sum_{I\in\mathrm{cor}(G),\,I\subseteq I_0}q_I^2\,w(I)\le32\,w(I_0)$.

*Proof.*
1. **The stopped weight.** Let $\tilde w$ equal $Y_{G'}$ on each child $G'$ of $G$ and $w$ elsewhere on $G$.
   - Children have $Y_{G'}\le2\cdot2Y_G$, and a.e. point of $G$ outside the children has $w\le2Y_G$. So $\tilde w\le4Y_G$.
   - For $I\in\mathrm{cor}(G)$, $\Delta_I\tilde w=\Delta_Iw$.
2. **Bessel.** By Bessel's inequality,
$$\sum_{I\in\mathrm{cor}(G),I\subseteq I_0}\tfrac{|I|}4|\Delta_Iw|^2\le\int_{I_0}\tilde w^2\le4Y_G\,w(I_0).$$
3. **Conclusion.** Finally $q_I^2w(I)=|\Delta_Iw|^2|I|/Y_I\le2|\Delta_Iw|^2|I|/Y_G$ for $I\in\mathrm{cor}(G)$. ∎

**Proposition 4.4 [proved].** Let $p>2$ and $0<\theta<1$.
- *Up-coronas.* Call $G\in\mathcal G(R)\setminus\{R\}$ an *up-corona* if $Y_G>2Y_{\hat G}$, where $\hat G$ is its parent corona; otherwise $Y_G<\frac12Y_{\hat G}$ and it is a down-corona. Let $\kappa^\uparrow_R(I)$ be the number of up-coronas $G$ with $I\subseteq G$.
- *Penalized maximal constants.*
$$C^\uparrow_{MT,\theta}:=\sup_R\frac1{v(R)}\int_R\sup_{x\in I\subseteq R}\big(X_IY_I\,\theta^{-\kappa^\uparrow_R(I)}\big)^{r'}w,$$
  and $C_{MT,\theta}$ is defined in the same way with $\kappa_R$ (all coronas) in place of $\kappa^\uparrow_R$. Then $C_{MT}\le C^\uparrow_{MT,\theta}\le C_{MT,\theta}$.
- *Conclusion.*
$$C_{LT}\le\Big(\frac{96\,r'}{1-\theta}\Big)^{r'}C^\uparrow_{MT,\theta}.$$
  Only the up-transitions of $\langle w\rangle$ are penalized.

*Proof.*
1. **Setup.** Let $\alpha_I=q_I^2\theta^{\kappa^\uparrow_R(I)}$ for $I\subseteq R$. Fix $J\subseteq R$, let $G_J$ be the corona with $J\in\mathrm{cor}(G_J)$, and put $\kappa_0=\kappa^\uparrow(G_J)$. The weight $\kappa^\uparrow$ is constant on each corona.
2. **The corona of $J$.** By Lemma 4.3, the intervals of $\mathrm{cor}(G_J)$ inside $J$ contribute $\le32\,\theta^{\kappa_0}w(J)$.
3. **Deeper coronas.** Let $m_k=\sum\theta^{\kappa^\uparrow(G)-\kappa_0}w(G)$, summed over the coronas $G\subseteq J$ lying $k\ge1$ corona-generations below $G_J$.
   - $m_1\le w(J)$, since these are disjoint subsets of $J$.
   - For a corona $G$, let $U$ and $D$ be the total $w$-masses of its up- and down-children. Then $U+D\le w(G)$, and $D<\frac12Y_G\sum|G'|\le\frac12w(G)$.
   - Hence $\theta U+D\le\theta w(G)+(1-\theta)D\le\frac{1+\theta}2w(G)$, so $m_{k+1}\le\frac{1+\theta}2m_k$.
   - Lemma 4.3 at $I_0=G$ gives $\sum_{I\in\mathrm{cor}(G)}q_I^2w(I)\le32w(G)$ for each such $G$.
4. **Carleson constant.** Altogether
$$\sum_{I\subseteq J}\alpha_Iw(I)\le32\,\theta^{\kappa_0}\Big(1+\frac2{1-\theta}\Big)w(J)\le\frac{96}{1-\theta}w(J).$$
5. **Domination.** Apply Lemma 4.2 with $u=w$, $t=r'$, $c_I=X_IY_I\theta^{-\kappa^\uparrow_R(I)}$, noting $\alpha_Ic_I=q_I^2X_IY_I=|\Delta_Iw|^2X_I/Y_I$. ∎

*Numerical check* [numerical], `code_B/verify_sec4.py`, 45 random pairs at depth 10:
- Lemma 4.3 ratios are $\le10.9$ (bound 32).
- The Carleson constant of $q_I^2\theta^{\kappa^\uparrow}$ is $\le19.5$ (proved bound $96/(1-\theta)=320$ at $\theta=0.7$).
- Proposition 4.4 holds with a large margin, and the entropy identity below holds to rounding error.

**Corollary 4.5 ($A_\infty$ case of M2) [proved; the last sentence is conditional on constructor A's Theorem C].**
- *Hypothesis.* $[w]_{\mathrm{Ent}}:=\sup_J\frac1{w(J)}\int_Jw\log\frac{w}{\langle w\rangle_J}<\infty$.
- *Conclusion.* For $p>2$, $C_{LT}\le(8r'[w]_{\mathrm{Ent}})^{r'}C_{MT}$. Hence, by Theorem 3, (b_p) ⇒ (LT_p) with constants depending on $p$, the (b_p) constants and $[w]_{\mathrm{Ent}}$. With Theorem C, (b_p) ⇒ (E_p) for every such $w$.
- The entropy condition holds if $w$ is a dyadic $A_\infty$ weight in the Fujii–Wilson sense, by Stein's $L\log L$ lemma for the dyadic maximal function.

*Proof.*
1. **Entropy identity (finite depth, then a limit).** Write $\phi(a)=\frac12[(1+a)\log(1+a)+(1-a)\log(1-a)]=\sum_{k\ge1}\frac{a^{2k}}{2k(2k-1)}\ge\frac{a^2}2$. Since $Y_{I_\pm}=Y_I(1\pm q_I/2)$, telescoping gives
$$\int_Jw\log\frac w{Y_J}=\sum_{I\subseteq J}w(I)\,\phi(q_I/2)\ \ge\ \tfrac18\sum_{I\subseteq J}q_I^2w(I).$$
2. So $(q_I^2)$ is $w$-Carleson with constant $8[w]_{\mathrm{Ent}}$. Apply Lemma 4.2 with $c_I=X_IY_I$. ∎

*Reading.*
- Inside one Y-corona, (LT_p) costs no more than the maximal condition (MT), which is now known to follow from (b_p).
- The missing step for M2 is the summation over chains of Y-coronas. §4.3 shows that the penalized form of Prop. 4.4 is the wrong way to do it, and gives the corrected form.

### 4.3 The penalized route fails; a corrected reduction and two drift lemmas

**Remark 4.6 (Proposition 4.4 cannot prove M2) [proved].**
- *The pair.* Fix $a,b>0$ and $m\ge2$, let $S=[0,2^{-m})$, $R=[0,1)$, and set $v=a\chi_S$, $w=b\chi_S$. Put $\eta_S=ab^{p-1}$.
- *Bounded constants.* For every dyadic $J$, each of (B1)–(B5), (LT_p) and (MT) is $\lesssim_p$ a power of $\eta_S$, independently of $m$.
  - If $J\cap S=\emptyset$, both weights vanish on $J$. If $J\subseteq S$, both are constant on $J$.
  - If $J=[0,2^{-k})\supsetneq S$, the only intervals $I\subseteq J$ with $\Delta_Iv\ne0$ or $\Delta_Iw\ne0$ are $I_i=[0,2^{-i})$, $k\le i<m$. There $X_{I_i}=a2^{i-m}$, $Y_{I_i}=b2^{i-m}$ and $p_{I_i}=q_{I_i}=2$.
  - Every sum in (B2)–(B5) and (LT_p) is then geometric and dominated by its term at $I_{m-1}$. For example, the (LT_p) ratio at $J$ is $\le(16/3)^{r'}\eta_S^{2/(p-2)}$.
  - Hence $\mathfrak N$ is bounded independently of $m$ [conditional on constructor A's Theorem C, rated VALID in `AUDIT.md`].
- *The penalized constant blows up.* Along the spine, the corona tops are $I_0,I_2,I_4,\dots$, all of them up-coronas. So $\kappa^\uparrow_R(S)=\lfloor m/2\rfloor$ and
$$C^\uparrow_{MT,\theta}\ \ge\ \frac{(\Lambda_S\theta^{-\lfloor m/2\rfloor})^{r'}w(S)}{v(R)}=\eta_S^{2/(p-2)}\,\theta^{-r'\lfloor m/2\rfloor}\ \xrightarrow[m\to\infty]{}\ \infty\qquad\text{for every }\theta<1.$$
- *Conclusion.* The condition $C^\uparrow_{MT,\theta}<\infty$, called (MT$^\uparrow_\theta$) below, does not follow from (b_p), (LT_p) and (MT) together. Given Theorem C, it is not even necessary for (E_p). The single-supremum domination (Lemma 4.2) is too lossy across coronas when $\Lambda$ *grows* along the chain, as it does here by a factor 4 per level.
- *Numerical confirmation* [numerical], `code_B/verify_sec4b.py`, $p=3$, $a=b=1$, $m=4,\dots,14$: (B1)–(B5), $C_{LT}$, $C_{MT}$ are constant in $m$, while $C^\uparrow_{MT,0.7}$ grows by the factor $0.7^{-3}\approx2.9$ per up-corona.

**Proposition 4.7 [proved].** Let $p>2$. For $G\in\mathcal G(R)$ and $x\in G$ put $\lambda_G(x):=\sup\{X_IY_I:\ x\in I\in\mathrm{cor}(G)\}$, and $\lambda_G(x)=0$ for $x\notin G$. Define
$$C_{MT\Sigma}:=\sup_R\frac1{v(R)}\int_R\Big(\sum_{G\in\mathcal G(R)}\lambda_G\Big)^{r'}w.$$
Then $C_{MT}\le C_{MT\Sigma}$ and $C_{LT}\le(32r')^{r'}C_{MT\Sigma}$.

*Proof.*
1. **Duality.** Fix $R$, let $\Sigma=\sum_G\lambda_G$, and let $h\ge0$ with $\|h\|_{L^r(w)}=1$. For $I\in\mathrm{cor}(G)$ and $y\in I$ we have $\lambda_G(y)\ge\Lambda_I$ and $M^wh(y)\ge\langle h\rangle^w_I$. Hence
$$\int\sum_{I\subseteq R}q_I^2\Lambda_I\chi_I\,h\,w=\sum_G\sum_{I\in\mathrm{cor}(G)}q_I^2w(I)\Lambda_I\langle h\rangle^w_I\le\sum_G\sum_{I\in\mathrm{cor}(G)}q_I^2w(I)\inf_I(\lambda_G\,M^wh).$$
2. **Corona Carleson lemma.** For $F\ge0$ on $G$: $\sum_{I\in\mathrm{cor}(G)}q_I^2w(I)\inf_IF\le32\int_GFw$.
   - Use the layer-cake formula. The maximal elements of $\{I\in\mathrm{cor}(G):\inf_IF>s\}$ lie in $\mathrm{cor}(G)$, are disjoint, and are contained in $\{F>s\}$.
   - Apply Lemma 4.3 at each of them.
3. **Conclusion.** So the pairing is $\le32\int\Sigma\,M^wh\,w\le32\,r'\|\Sigma\|_{L^{r'}(w)}$ by Doob's inequality. Duality gives the claim. ∎

*Remarks.*
- The pointwise form of $\lambda_G$ is essential. Suppose the supremum is taken over all of $\mathrm{cor}(G)$, and let $w\equiv b$ on $G$ while $v=H\chi_E$ with $|E|=\epsilon|G|$ and $Hb^{p-1}=1$. Then the resulting constant is $\ge\epsilon^{-1}\to\infty$, while (b_p) is bounded and $C_{LT}=0$.
- On the pair of Remark 4.6, $C_{MT\Sigma}$ stays bounded: it is $2.03$ at $p=3$ for all $m$ [numerical].
- Random cascades satisfy Prop. 4.7 with ratio $\le8\cdot10^{-3}$ [numerical].

**Lemma 4.8 (drift of $\langle w\rangle$ along Y-coronas) [proved].**
- *Setup.* Let $G\in\mathcal G(R)$ with $w(G)>0$. On $G$ let $\xi=\log_2(Y_{G'}/Y_G)$ on each child $G'\in\mathrm{ch}(G)$, and $\xi=\log_2(w/Y_G)$ on the remainder $G\setminus\bigcup\mathrm{ch}(G)$. Let $P_G:=w(\bigcup\mathrm{ch}(G))/w(G)$.
- *Conclusion.*
$$\frac1{w(G)}\int_G\xi\,w\ \ge\ \Big(1-\frac1{2\ln2}\Big)P_G\ \approx\ 0.279\,P_G.$$
- *Interpretation.* Under $w\,dx$, $\log_2\langle w\rangle$ has drift at least $0.279$ per corona transition, uniformly over all weights. This is the uniform drift bound that the heuristic of §5 needs.

*Proof.*
1. **The constraint.** $\frac1{w(G)}\int_G2^{-\xi}w=\frac{Y_G}{w(G)}\big(\sum_{G':w(G')>0}|G'|+|G\setminus\textstyle\bigcup\mathrm{ch}(G)|\big)\le1$. On the remainder $Y_G/2\le w\le2Y_G$ a.e., by Lebesgue differentiation, so $2^{-\xi}w=Y_G$ there.
2. **The convex gap.** Let $g(\xi)=\xi-(1-2^{-\xi})/\ln2$. It is convex with $g(0)=g'(0)=0$, so $g\ge0$, and $g\ge\min(g(1),g(-1))=1-\frac1{2\ln2}$ for $|\xi|>1$, which holds on the children.
3. **Conclusion.** Integrate $\xi=g(\xi)+(1-2^{-\xi})/\ln2$ against $w$ and use step 1. ∎

**Lemma 4.9 (counting transitions below a level) [proved].** Let $0<s<1$ and $k_s:=\min(1-\frac s2-2^{-s},\,1+s-2^s)>0$. For every $K\in\mathcal G(R)$ with $Y_K>0$,
$$\sum_{G\in\mathcal G(R),\ G\subseteq K}\Big(\frac{Y_K}{Y_G}\Big)^s\,w\Big(\bigcup\mathrm{ch}(G)\Big)\ \le\ k_s^{-1}\,w(K).$$
- In particular, for $T\ge Y_K$, the $w$-integral over $K$ of the number of corona transitions out of coronas $G\subseteq K$ with $Y_G\le T$ is $\le k_s^{-1}(T/Y_K)^sw(K)$.
- With $s=(2+\log_2(T/Y_K))^{-1}$ and $k_s\ge0.0858\,s$ for $s\le\frac12$, this is $\le24\,(2+\log_2\frac{T}{Y_K})\,w(K)$.

*Proof.*
1. **One corona.** With $u=2^{-\xi}$ as in Lemma 4.8, $\frac1{w(G)}\int_Guw\le1$. The gap $d(u)=1+s(u-1)-u^s$ is convex with $d(1)=d'(1)=0$, so $d\ge0$, and $d\ge k_s$ off $[\frac12,2]$, in particular on the children. Hence
$$\sum_{G'\in\mathrm{ch}(G)}(Y_G/Y_{G'})^sw(G')\le\int_Gu^sw\le w(G)-k_s\,w(\textstyle\bigcup\mathrm{ch}(G)).$$
2. **Iteration.** Let $\Phi_j=\sum(Y_K/Y_G)^sw(G)$ over the coronas $j$ corona-generations below $K$. Step 1 gives $\Phi_{j+1}\le\Phi_j-k_s\sum(Y_K/Y_G)^sw(\bigcup\mathrm{ch}(G))$. Sum over $j\ge0$, using $\Phi_0=w(K)$ and $\Phi_j\ge0$. ∎

*Numerical check* [numerical], `code_B/verify_sec4b.py`, random cascades at depth 10: the ratio in Lemma 4.8 is $\ge1.32$ (bound 1), and the left side of Lemma 4.9 at $s=\frac12$ is $\le0.14\,k_s^{-1}w(K)$.

**Corollary 4.10 (M2 with a loss polynomial in the depth) [proved].**
- *Hypothesis.* $p>2$, and $v,w$ are constant on the dyadic intervals of length $2^{-n}|R_0|$ inside $R_0$. All intervals are taken inside $R_0$.
- *Conclusion.* $C_{LT}\le\big(32r'(n+1)\big)^{r'}C_{MT}$. Combined with Theorem 3, (b_p) ⇒ (LT_p) with constant $\big(32r'(n+1)\big)^{r'}\Phi_{M1}(C_{B1},C_{B3},C_{B5})$, where $\Phi_{M1}$ is the right side of Theorem 3.
- *Consequence.* A counterexample to M2 needs depth $n\gtrsim_p(C_{LT}/\Phi_{M1})^{1/r'}$.

*Proof.* A point of $R$ lies in at most $n+1$ Y-coronas of $\mathcal G(R)$, since corona tops are nested and strictly decreasing and there are no transitions below the scale $2^{-n}|R_0|$. So $\sum_G\lambda_G\le(n+1)\mathcal M_R$ and $C_{MT\Sigma}\le(n+1)^{r'}C_{MT}$. Apply Prop. 4.7. ∎

## 5. Why M2 should hold, and where a proof breaks (heuristics, not claimed)

1. **What a counterexample to M2 must do.** By Prop. 4.7 it needs, on a large $w$-set, many Y-coronas along which the corona-local maxima of $\Lambda_I=X_IY_I$ stay comparable to their supremum. A single growing chain is excluded: there the sum is dominated by its last term and (MT) applies (compare Remark 4.6).
2. **Plateaus of $\Lambda$ across Y-coronas.** Between consecutive coronas $Y$ changes by a factor $\ge2$ up or $\le\frac12$ down. For $\Lambda$ to stay comparable, $X$ must move the opposite way.
   - *(Y up, X down) steps* cost nothing in $w$-measure. But each multiplies $\eta=\Lambda Y^{p-2}$ by about $2^{p-2}$, so by (B1) at most $\frac{\log_2(C_{B1}/\eta_{\rm start})}{p-2}$ of them can occur net.
   - *(Y down, X up) steps* gain slack but cost $w$-measure: the down-children of a corona carry at most half of its $w$-mass.
   - $1/Y$ is a martingale under $w\,dx$, so along corona steps $\log Y$ has positive drift. Long balanced plateaus should therefore have exponentially small $w$-probability.
   - The resulting bound $(\log\frac{C_{B1}}{\eta_{\rm start}})^{r'}\Lambda^{r'}w(G)\approx(\log\frac{C_{B1}}{\eta})^{r'}\eta^{2/(p-2)}v(G)$ is harmless for each corona top $G$.
   - These are exactly the estimates (MT$\Sigma$) of §7 needs. The drift is proved uniformly (Lemma 4.8), and all moments of the corona count are controlled (Prop. 7.1). What remains is the summation over $\Lambda$-levels, which Prop. 7.2 reduces to the packing condition (P$_a$).
3. **Constructor A's "flat tree" regime is not a separate danger.** By Lemma 4.3, inside a Y-corona the total $\sum q_I^2w(I)$ is $\le32\,w$. Many $w$-jumps with $\langle w\rangle$ flat are impossible, and long jump sequences force corona changes, which is item 2.
4. **Constructor A's C10.** There (LT) and (MT) blow up together (both $\asymp N$). By Theorem 3 this mechanism is now excluded under (b_p).

## 6. Numerical evidence [numerical]

Setup:
- Code: `code_B/search.py` (evolution strategy over multiplicative cascades of depth $n$; child averages are $\langle u\rangle_I(1\pm c)$ with $|c|<0.98$) and `code_B/conds.py`.
- Constraints are imposed as penalties. Violations are reported as $\le$ the bound up to 0.1%.
- Constants are scale-normalized: $C_{B1}=1$, $C_{B2},C_{B4}$ divided by $C_{B1}$, $C_{B3},C_{B5}$ by $C_{B1}^{1/(p-1)}$, $C_{LT},C_{MT}$ by $C_{B1}^{2/(p-2)}$.
- Best values found, 15000 iterations per run; two seeds for the first four rows, one seed for the last four:

| $p$ | constraints | target | $n=6$ | $n=8$ | $n=10$ |
|---|---|---|---|---|---|
| 3 | $C_{B2..B5}\le10$ | LT | 39.5 | 45.3 | 44.7 |
| 3 | $C_{B2..B5}\le10$ | MT | 1.79 | 1.96 | 1.61 |
| 2.5 | $C_{B2..B5}\le10$ | LT | 2709 | 2399 | 3937 |
| 6 | $C_{B2..B5}\le10$ | LT | 1.91 | 2.00 | 1.92 |
| 3 | $C_{MT}\le2$ only | LT | 273 | 749 | 340 |
| 4 | $C_{MT}\le2$ only | LT | 60.3 | 43.6 | 51.6 |
| 3 | $C_{B3}\le2$ only | LT | 82.4 | 431 | 181 |
| 3 | $C_{B3}\le2$ only | MT | 1.53 | 1.51 | 1.26 |

Reading:
- No growth with the depth $n$ was found in any row. This is weak evidence: an evolution strategy at depth $\le10$ cannot exclude logarithmic growth.
- The large values at $p=2.5$ are consistent with the expected scale $C_{B2}^{2/(p-2)}=C_{B2}^4$.
- The extremizers found have saturated jumps ($q_I^2\approx3.8$). Along them $\Lambda$ grows by a factor $\approx4$ per level, then decays, and the (LT) integrand is $\approx$ (jump size × the number of comparable terms) × $\sup\Lambda$. This is a bounded factor, raised to the power $r'$ (`code_B/inspect_best.py`).
- With only (MT) or only (B3) imposed, $C_{LT}$ reaches the hundreds while $C_{B2},C_{B4}$ are large ($\sim$30 and $\sim$600). So (B2)/(B4) appear to matter for the size of $C_{LT}$ at fixed depth. Whether (B1)+(MT) alone imply (LT) with a huge constant is not decided by these data.

**Adversarial test of the Missing Lemma (MT$\Sigma$) of §7.**
- Code: `code_B/search_mts.py` maximizes the root value of the normalized $C_{MT\Sigma}$ (Prop. 4.7) under normalized $C_{B2..B5}\le10$, with the same cascades and strategy. At the end it reports the supremum over all $R$. `code_B/extend.py` pads a depth-$n_0$ optimum with zero jumps, as a warm start at a larger depth.
- Random starts, two seeds, 20000 iterations, $n\in\{6,8,10\}$:

| $p$ | $r'$ | best normalized $C_{MT\Sigma}$ | $C_{MT}$ on the same runs | max of $(C_{MT\Sigma}/C_{MT})^{1/r'}$ |
|---|---|---|---|---|
| 3 | 3 | 6.0 | $\le1.38$ | 1.63 |
| 4 | 2 | 3.3 | $\le1.57$ | 1.44 |
| 2.5 | 5 | 41.8 | $\le1.56$ | 1.93 |

- Warm starts from the best depth-8 run, refined at depth 10 and then 12 (40000 iterations each). The root value goes $38.3\to40.0\to40.0$ at $p=2.5$ and $4.47\to4.94\to4.96$ at $p=3$.
- Reading: at most about two corona maxima of $\Lambda$ contribute per point, and the value does not grow with the depth. Random starts at depth $\ge10$ stall (root values $\approx1$ after $10^5$ iterations), so these data cannot exclude slow growth.

## 7. The main remaining gap

After Theorem 3, and conditional on constructor A's Theorem C (rated VALID in `AUDIT.md`), N004 at exponent $p>2$ is equivalent to M2, i.e. (b_p) ⇒ (LT_p). By Proposition 4.7 a sufficient statement is the following lemma. §7.2 reduces it further to the packing condition (P$_a$), the smallest statement I could isolate.

**Missing Lemma (MT$\Sigma$).** $C_{MT\Sigma}\le\Phi(p,C_{B1},\dots,C_{B5})$, i.e. for every dyadic $R$
$$\int_R\Big(\sum_{G\in\mathcal G(R)}\ \sup_{x\in I\in\mathrm{cor}(G)}\langle v\rangle_I\langle w\rangle_I\Big)^{\frac p{p-2}}w(x)\,dx\ \le\ \Phi\;v(R).$$
In words: the corona-local maximal functions of $\Lambda=\langle v\rangle\langle w\rangle$, summed over the chain of Y-coronas through $x$, obey the same testing inequality as their supremum (MT). (MT) holds by Theorem 3.

*Withdrawn.* An earlier save of this section proposed the penalized form (MT$^\uparrow_\theta$) of Prop. 4.4, i.e. $C^\uparrow_{MT,\theta}\le\Phi$. Remark 4.6 shows it fails for pairs with (b_p), (LT_p) and (MT) bounded, so it is not a valid route.

### 7.1 Two ingredients

Fix $R$. Write $\mathcal M(x)=\sup_{x\in I\subseteq R}\Lambda_I$ (the maximal function of (MT)), and for a dyadic $Q\subseteq R$, $T>0$, $x\in Q$:
$$n^T_Q(x)=\#\{G\in\mathcal G(R):\ x\in G\subseteq Q,\ Y_G\le T\}.$$

1. [proved] *Cap.* If $\lambda_G(x)>\lambda$, then $Y_G<2(C_{B1}/\lambda)^{1/(p-2)}$. Indeed some $I\in\mathrm{cor}(G)$ with $x\in I$ has $\Lambda_I>\lambda$. Then $Y_I^{p-2}=\eta_I/\Lambda_I<C_{B1}/\lambda$, and $Y_G\le2Y_I$ because $Y\in[Y_G/2,2Y_G]$ on $\mathrm{cor}(G)$.

**Proposition 7.1 (moments of the corona count) [proved; uses Dubins' inequality].** For every dyadic $Q$, every $T\ge Y_Q$ and every $t\ge1$,
$$\Big(\frac1{w(Q)}\int_Q(n^T_Q)^t\,w\Big)^{1/t}\le A_t\Big(1+\log_2\frac T{Y_Q}\Big),\qquad A_t=3+2\gamma_t^{1/t}\Big(3+\frac1{1-2^{-1/(2t)}}\Big),$$
where $\gamma_t=\sum_{k\ge1}(k^t-(k-1)^t)2^{-k/2}$. For $t=1$, $A_1\le34$. This is the restartable all-moments form of Lemma 4.9.

*Proof.*
- Let $P_Q=w\,dx/w(Q)$ on $Q$, and let $M_k(x)=1/\langle w\rangle_{I_k(x)}$, where $I_k(x)\ni x$ is dyadic, $k$ levels below $Q$.
  - $(M_k)$ is a nonnegative $P_Q$-martingale for the dyadic filtration: $\sum_{I'\in\mathrm{ch}(I)}\frac{w(I')}{w(I)}\frac{|I'|}{w(I')}=\frac{|I|}{w(I)}$.
  - Its start is $M_0=1/Y_Q$.
- Let $\mathbb A=\{2^{j/2}:j\in\mathbb Z\}$. For $a\in\mathbb A$ let $U_a$ and $D_a$ be the numbers of completed up- and downcrossings of $[a,\sqrt2a]$ by $(M_k)$.
  - Dubins' inequality for nonnegative supermartingales gives $P_Q(U_a\ge k)\le2^{-k/2}\min(1,M_0/a)$.
  - $D_a\le U_a+\mathbf 1[M_0\ge\sqrt2a]$, since crossings of one interval alternate.
- Let $G_1\supsetneq G_2\supsetneq\dots$ be the counted starts on the path of $x$: those $\subseteq Q$ with $Y_G\le T$. Let $G_k'$ be the start that follows $G_k$, if there is one.
  - Strictly between $G_k$ and $G_k'$, $M\in[M_{G_k}/2,2M_{G_k}]$, and at $G_k'$ it leaves this range.
  - A ratio-2 interval contains some $[a,\sqrt2a]$ with $a\in\mathbb A$. Hence a crossing of such an interval with $a\ge M_{G_k}/2\ge1/(2T)$ is completed during $(G_k,G_k']$.
  - These time intervals are disjoint.
- Therefore
$$n^T_Q\le1+\sum_{a\in\mathbb A,\,a\ge1/(2T)}(U_a+D_a)\le3+2\log_2\tfrac T{Y_Q}+2\sum_{a\in\mathbb A,\,a\ge1/(2T)}U_a.$$
- Moments.
  - $E\,U_a^t\le\gamma_t\min(1,M_0/a)$.
  - By Minkowski, $\|\sum_aU_a\|_{L^t(P_Q)}\le\gamma_t^{1/t}\sum_a\min(1,M_0/a)^{1/t}$.
  - The sum over $a\in\mathbb A$ is at most $\big(3+2\log_2\frac T{Y_Q}\big)+(1-2^{-1/(2t)})^{-1}$: the first term counts $1/(2T)\le a\le M_0$, the second is a geometric sum over $a>M_0$. $\square$

*Numerical check* [numerical], `code_B/verify_sec7.py`: on 200 random cascades of depth 10 and on 65 saved extremizers, with $Q$ the root, $t\in\{1,3,5\}$ and $T/Y_Q\in\{1,2,8,64,10^3\}$, the left side is at most $0.053$ times the bound.

### 7.2 Reduction of (MT$\Sigma$) to a packing condition

For an integer $i$ let $\mathcal Q_i(R)$ be the maximal dyadic $Q\subseteq R$ with $\Lambda_Q>2^i$. Let $\mathcal Q^*(R)=\bigcup_i\mathcal Q_i(R)\setminus\{R\}$; equivalently, $Q\subsetneq R$ is in $\mathcal Q^*(R)$ iff some integer $i$ has $\max_{Q\subsetneq J\subseteq R}\Lambda_J\le2^i<\Lambda_Q$. For $a>0$ put
$$K_a=\sup_R\frac1{v(R)}\sum_{Q\in\mathcal Q^*(R)}\eta_Q^a\,v(Q).$$
- [proved] At the endpoint $a=\frac2{p-2}$, $K_{2/(p-2)}\le\frac{4^{r'}}{1-2^{-r'}}C_{MT}$.
  - $\eta_Q^{2/(p-2)}v(Q)=\Lambda_Q^{r'}w(Q)$, and every $Q\in\mathcal Q^*(R)$ containing $x$ is $Q_i(x)$ for a distinct $i\le\log_2\mathcal M(x)$, with $\Lambda_Q\le4\cdot2^i$.
  - So $\sum_{Q\ni x}\Lambda_Q^{r'}\le\frac{4^{r'}}{1-2^{-r'}}\mathcal M(x)^{r'}$, and (MT) applies.

**Proposition 7.2 [proved, using Prop. 7.1 and (B1)].** Let $0<\varepsilon<\frac12$, $a=\frac{2(1-2\varepsilon)}{p-2}$ and $t=\frac{r'}{1-\varepsilon}$. Then
$$C_{MT\Sigma}\le3^{r'-1}\Big[4^{r'}C_{MT}+2^{r'}(2A_{r'})^{r'}c_p\,C_{B1}^{\frac2{p-2}}+2^{r'+1}c_\varepsilon c_{p,\varepsilon}A_t^{r'}\,C_{MT}^{\varepsilon}\,C_{B1}^{\frac{2\varepsilon}{p-2}}\,K_a\Big].$$
Here $c_\varepsilon=(1-2^{-\varepsilon r})^{1-r'}$, and with $\ell(s)=2+\frac{\log_2(1/s)+2}{p-2}$:
- $c_p=\sup_{0<s\le1}s^{2/(p-2)}\ell(s)^{r'}$;
- $c_{p,\varepsilon}=\sup_{0<s\le1}s^{2\varepsilon/(p-2)}\ell(s)^{r'}$.

*Proof.* Write $C=C_{B1}$, $\Sigma(x)=\sum_{G\ni x}\lambda_G(x)$, $j(x)$ for the integer with $\mathcal M(x)\in(2^j,2^{j+1}]$, and $i_R$ for the largest $i$ with $2^i<\Lambda_R$. For $i\le j(x)$ let $Q_i(x)\in\mathcal Q_i(R)$ contain $x$, and let $T_i=2(C/2^i)^{1/(p-2)}$.

*Step 1 (counting by level).*
- Suppose $\lambda_G(x)\in(2^i,2^{i+1}]$.
  - Then $Y_G<T_i$ by the cap (item 1).
  - Some $I\in\mathrm{cor}(G)$, $x\in I$, has $\Lambda_I>2^i$, so $I\subseteq Q_i(x)$. Hence either $G\subseteq Q_i(x)$, or $Q_i(x)\in\mathrm{cor}(G)$ because coronas are convex. The second case allows only one $G$.
- Hence, with $n_i(x)=n^{T_i}_{Q_i(x)}(x)$,
$$\Sigma(x)\le\sum_{i\le j(x)}2^{i+1}\big(1+n_i(x)\big)\le4\mathcal M(x)+2S_{\rm low}(x)+2S_{\rm high}(x),$$
where $S_{\rm low}$ sums $2^in_i$ over $i\le i_R$, and $S_{\rm high}$ over $i_R<i\le j(x)$.
- Also $T_i\ge2Y_{Q_i(x)}$, since $Y_Q^{p-2}=\eta_Q/\Lambda_Q<C/2^i$.

*Step 2 (low levels).*
- For $i\le i_R$, $Q_i(x)=R$ and $\log_2\frac{T_i}{Y_R}=1+\frac{\log_2(C/\eta_R)+\log_2(\Lambda_R/2^i)}{p-2}$.
- Minkowski and Prop. 7.1 give $\|S_{\rm low}\|_{L^{r'}(w)}\le2A_{r'}\Lambda_R\,\ell(\eta_R/C)\,w(R)^{1/r'}$.
- Since $\Lambda_R^{r'}w(R)=\eta_R^{2/(p-2)}v(R)$, $\int_RS_{\rm low}^{r'}w\le(2A_{r'})^{r'}c_pC^{2/(p-2)}v(R)$.

*Step 3 (high levels).*
- Hölder with geometric weights $2^{i\varepsilon}$ gives $S_{\rm high}^{r'}\le c_\varepsilon\mathcal M^{\varepsilon r'}\sum_{i_R<i\le j(x)}2^{i(1-\varepsilon)r'}n_i^{r'}$.
- Fix $i>i_R$ and $Q\in\mathcal Q_i(R)$.
  - On $Q$, $\mathcal M$ equals the maximal function over subintervals of $Q$. So $\int_Q\mathcal M^{r'}w\le C_{MT}v(Q)$, by (MT) tested on $Q$.
  - Hölder with exponents $\frac1\varepsilon,\frac1{1-\varepsilon}$, and then Prop. 7.1 with $t=\frac{r'}{1-\varepsilon}$ together with $\Lambda_Q\le2^{i+2}$ (so $\log_2\frac{T_i}{Y_Q}\le\ell(\eta_Q/C)-1$), give
$$\int_Q\mathcal M^{\varepsilon r'}n_i^{r'}w\le(C_{MT}v(Q))^{\varepsilon}\big(A_t\,\ell(\eta_Q/C)\big)^{r'}w(Q)^{1-\varepsilon}.$$
  - Multiply by $2^{i(1-\varepsilon)r'}<\Lambda_Q^{(1-\varepsilon)r'}$ and use $\Lambda_Q^{r'}w(Q)=\eta_Q^{2/(p-2)}v(Q)$. The term becomes $C_{MT}^\varepsilon A_t^{r'}\ell(\eta_Q/C)^{r'}\eta_Q^{2(1-\varepsilon)/(p-2)}v(Q)\le C_{MT}^\varepsilon A_t^{r'}c_{p,\varepsilon}C^{2\varepsilon/(p-2)}\eta_Q^a\,v(Q)$.
- Each $Q\in\mathcal Q^*(R)$ lies in at most two $\mathcal Q_i(R)$, because $\Lambda_Q\le4\Lambda_{\hat Q}$ for its parent $\hat Q$. Summing gives $\int_RS_{\rm high}^{r'}w\le2c_\varepsilon c_{p,\varepsilon}A_t^{r'}C_{MT}^\varepsilon C^{2\varepsilon/(p-2)}K_a\,v(R)$.

Finally use $(x+y+z)^{r'}\le3^{r'-1}(x^{r'}+y^{r'}+z^{r'})$. $\square$

So the loss from counting coronas level by level along a point, which need not be geometric in the level, is traded for the small loss from $\eta^{2/(p-2)}$ to $\eta^a$. With Prop. 4.7 and Theorem 3, this gives the smallest missing statement I could isolate:

**Missing Lemma (P$_a$).** For some $a<\frac2{p-2}$: $K_a\le\Phi(p,C_{B1},\dots,C_{B5})$.

- [proved] (b_p) + (P$_a$) ⇒ (MT$\Sigma$) ⇒ (LT_p), with explicit constants (Prop. 7.2, Prop. 4.7, Theorem 3). [conditional on Theorem C] (b_p) + (P$_a$) ⇒ (E_p).
- [proved] (P$_a$) holds at the endpoint $a=\frac2{p-2}$ (above). The normalized $K_a/C_{B1}^a$ decreases in $a$, so (P$_a$) is a statement just below the (MT) endpoint.
- [heuristic] Why (P$_a$) should hold for $a>\frac1{p-1}$ (note $\frac1{p-1}<\frac2{p-2}$):
  - Along a chain of $\mathcal Q^*$-intervals, $\Lambda$ at least doubles every two steps. Since $X=\Lambda^{(p-1)/(p-2)}\eta^{-1/(p-2)}$, this gives $X_{Q_k}/X_{Q_m}\ge2^{\lfloor(k-m)/2\rfloor\frac{p-1}{p-2}}(\eta_{Q_m}/C_{B1})^{1/(p-2)}$ [proved]. So $\langle v\rangle$ grows geometrically once the (B1)-slack at $Q_m$ is used up.
  - A large $K_a$ needs many such $Q$ with comparable $v(Q)$ and $\eta_Q$ not small, so $v$ concentrates on the chain. If instead $v(Q_k)$ decays geometrically, the chain sum is geometric. Concentration ($v(Q_{k+1})\approx v(Q_k)$, $|Q_{k+1}|\le|Q_k|/2$) forces $\langle v\rangle$ to double at almost every dyadic level, so the Haar coefficients of $v$ along the chain are $\approx\langle v\rangle$.
  - If $w$ concentrates too, $\eta$ grows geometrically, and (B1) stops this.
  - If $w$ leaves, then at points leaving the chain at $Q_k$ the square function of $v$ is $\gtrsim X_{Q_k}$. So (B3) is $\gtrsim\sum_kX_{Q_k}^{p'}(w(Q_k)-w(Q_{k+1}))$. After summation by parts ($X$ geometric), this is $\gtrsim\sum_kX_{Q_k}^{p'}w(Q_k)-O(C_{B1}^{1/(p-1)}v(R))=\sum_k\eta_{Q_k}^{1/(p-1)}v(Q_k)-O(C_{B1}^{1/(p-1)}v(R))$.
  - So on such a chain (B3) controls the sum even at $a=\frac1{p-1}$. That allows about $C_{B3}\eta^{-1/(p-1)}$ steps with $\eta_Q\approx\eta$. Making this rigorous for the whole tree, including chains with slowly decaying $v(Q_k)$ and partial concentration of $w$, is the open step.
- [numerical] Normalized $K_a/C_{B1}^a$ at $a=\frac1{p-1}$, the smallest exponent tested (`code_B/packing.py`, `code_B/search_pack.py`):
  - spine pair: $\le1.66$ for $m\le12$;
  - the saved extremizers of §6 and of the (MT$\Sigma$) search, $p\in\{2.5,3,4,6\}$, depths 6–12: $\le3.96$;
  - a search maximizing it under normalized $C_{B2..B5}\le10$ ($p\in\{2.5,3,4\}$, depths 6, 8): $\le4.26$.

Evidence:
- **For.**
  - (MT$\Sigma$) holds with constant $N^{r'}C_{MT}$ when every point lies in at most $N$ Y-coronas (Theorem 3).
  - (LT) holds directly when $w$ is entropy-$A_\infty$ (Corollary 4.5).
  - On every test pair (MT$\Sigma$) stays bounded: the spine pair of Remark 4.6 ($2.03$ for all $m$); the spike pair (it equals (MT)); random cascades. On all 39 extremizers saved by the constrained searches of §6 ($p\in\{2.5,3,4,6\}$, $n\in\{6,8,10\}$), the normalized $C_{MT\Sigma}$ is $\le8.2$ with no growth in $n$, and $C_{MT\Sigma}/C_{MT}\le13$ [numerical, `code_B/mts_extremizers.py`]. A search that maximizes $C_{MT\Sigma}$ directly finds $(C_{MT\Sigma}/C_{MT})^{1/r'}\le1.93$ and no growth from depth 8 to 12 [numerical, §6].
  - The uniform drift of Lemma 4.8 is the large-deviation input that the heuristic of §5 needs.
  - No counterexample to (LT) under (b_p) was found numerically, here (§6) or in the hostile audit's independent searches.
  - The Cantor-tree analogue of the Lai–Treil counterexample, with the symbol $|\Delta_Iw|^2$ forced by the weight, sits at the same (B1)-critical rate as C10. There (B3) and (MT) grow linearly in the depth, so it is excluded by Theorem 3.
- **Against / caution.**
  - (MT$\Sigma$) counts every corona with its full local maximum, whatever the size of the jumps inside it. For smooth $w$, $C_{LT}$ can be smaller than $C_{MT\Sigma}$ by the number of dyadic levels per corona. So (MT$\Sigma$) may be strictly stronger than M2.
  - The constant $(32r')^{r'}$ of Prop. 4.7 is far from sharp: on the extremizers $C_{LT}\le10^{-2}(32r')^{r'}C_{MT\Sigma}$.
  - [heuristic] The scenario behind the heuristic for (P$_a$) suggests that (P$_a$) can fail for $a<\frac1{p-1}$, since (B3) allows about $\eta^{-1/(p-1)}$ chain steps at $\eta_Q\approx\eta$. Prop. 7.2 needs only some $a<\frac2{p-2}$, and $(\frac1{p-1},\frac2{p-2})$ is a nonempty window.
  - With only (B1) and (MT), the same scenario allows about $C_{MT}\eta^{-2/(p-2)}$ steps. So a proof of (P$_a$) presumably has to use (B3) or (B5), not just (B1) and (MT).
  - Lai–Treil's example (Lebesgue vs. a Cantor measure with a free symbol) shows that dual testing can fail with all direct conditions intact. Here the symbol $|\Delta_Iw|^2$ is tied to the weight, and I could not reproduce such a failure.

Dual remark for $p<2$: everything above applies to the swapped pair $(v,w)$ at exponent $p'$ (NOTE §2 self-duality).

## References (as used; hypotheses stated where used)

- [Bu] D. L. Burkholder, square function inequality for martingales with constant $\max(s,s')-1$ (used in Lemma 2.1 for the dyadic martingale of $f$ under $u\,dx$ on an interval).
- Doob's maximal inequality for dyadic martingales under a locally finite measure: $\|M^\sigma g\|_{L^t(\sigma)}\le t'\|g\|_{L^t(\sigma)}$, $1<t<\infty$ (Lemmas 1.2, 4.2).
- E. Sawyer's testing theorem for maximal operators: Lemma 1.2 is a self-contained dyadic version with constant $t'$.
- Constructor A's Theorem C / Corollary C.1 (this folder; rated VALID by the hostile audit, `AUDIT.md`), used only in Corollary 3.1, the last sentence of Corollary 4.5, and the remark on $\mathfrak N$ in Remark 4.6.
- The hostile audit (`audit_hostile.md` §4.1) independently states and proves Theorem 1, as a routine duality-plus-Sawyer argument. I claim no novelty for Theorem 1.
- Stein's $L\log L$ lemma for the dyadic maximal function: $\int_J w\log^+(w/\langle w\rangle_J)\lesssim\int_JM_J w$; used only in the remark after Corollary 4.5.
- [Du] L. E. Dubins, Rises and upcrossings of nonnegative martingales, Illinois J. Math. 6 (1962). For a nonnegative supermartingale $(M_k)$ and $0<a<b$, the number $U$ of upcrossings of $[a,b]$ satisfies $P(U\ge k)\le(a/b)^k\min(1,M_0/a)$. Used in Prop. 7.1, with $M_0$ constant.

## Post-audit fixes (applied by the coordinator, 2026-12-07 04:29 PT; from `audit_hostile_B.md`)
- **Prop. 7.1.** The downcrossing bound must read D_a ≤ U_a + 1[M₀ > a] (the stated version fails on random weights); the only effect is
  A_t → A_t + 1 in the final constant.
- **Cor. 3.1.** State the normalization used in its last bullet.
- **Remark 4.6 (refutation).** Perturb the spine weights to be positive a.e. (e.g. add a small constant) so that they are admissible weights.
- **Cor. 4.10.** Valid but weaker than the one-line bound C_LT ≤ (4n)^{r′} C_MT.
- **Numerics.** `code_B` leaves the finest intervals out of C_MT, so its C_MT values are too low; no proof depends on them.
- **Literature.** Theorem 1's method is routine; Hänninen (2017) characterizes the quadratic A_p by a different testing condition; the Carleson
  step of Cor. 4.5 is Buckley's inequality.

