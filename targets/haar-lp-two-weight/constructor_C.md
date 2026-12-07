# N004 — Constructor C (the packing condition (P_a), M2, and the answer to N004)

Curated by Paata Ivanisvili

Status: final (full proofs; numerical checks of Lemma 1, of the threshold family and of the chain). Notation as in `NOTE.md` §2 and `constructor_B.md` §0.

## Summary

The missing packing condition (P_a) of `constructor_B.md` §7 holds under the copied list for **every** $a>\frac1{p-1}$, and
$\frac1{p-1}<\frac2{p-2}$. The proof takes a few lines (Lemma 1). Its input is the maximal testing constant $C_{MS}$ of the dyadic maximal
operator $M(\cdot v):L^{p'}(v)\to L^{p'}(w)$. Constructor B already bounded $C_{MS}$ by (B1), (B3), (B5) for M1 (B's Theorem 2,
rated VALID in `audit_hostile_B.md`; independently reproved in `blind_reconstruction_B.md`, Lemma 5).

The mechanism:
- Constructor B worked with the $\Lambda$-maximal condition (MT), $\Lambda=\langle v\rangle\langle w\rangle$.
- $C_{MS}$ controls the stronger quantity $\sup X^{p'}$, $X=\langle v\rangle$.
- At a fixed level of the (B1)-slack $\eta=\langle v\rangle\langle w\rangle^{p-1}$, growth of $\Lambda$ forces growth of $X$, because $X^{p-2}=\Lambda^{p-1}/\eta$.

Feeding Lemma 1 into B's reduction (Props. 4.7, 7.1, 7.2, all re-derived below) proves **M2**. With M1 (B's Theorem 3, VALID) and constructor A's
Theorem C (VERIFIED) this gives a **positive answer to N004** for every $1<p<\infty$:
$$\sup_\sigma\|T_\sigma(\cdot\,w)\|_{L^p(w)\to L^p(v)}\ \approx_p\ C_{B1}^{1/p}+C_{B2}^{1/p}+C_{B3}^{1/p'}+C_{B4}^{1/p}+C_{B5}^{1/p'} .$$
This is the exact $L^p$ analogue of NTV's $p=2$ theorem. It runs **against** the expectation in [NTV] (arXiv version, §10, item 1). Taken literally, it also contradicts the unproved sentence on p. 911 of the published version; §5.3 discusses this.

| # | Claim | Tag |
|---|---|---|
| C-1 | **Lemma 1.** For $a>\frac1{p-1}$: $\sum_{Q\in\mathcal Q^*(R)}\eta_Q^av(Q)\le k_{p,a}\,C_{B1}^{a-\frac1{p-1}}\int_R(M_Rv)^{p'}w$, with $k_{p,a}=\frac{2}{(1-2^{-p'})(1-2^{-(a-1/(p-1))})}$ | [proved] §1 |
| C-2 | **Corollary 2.** (P_a) holds under (B1), (B3), (B5) for every $a>\frac1{p-1}$: $K_a\le k_{p,a}C_{B1}^{a-\frac1{p-1}}C_{MS}$ | [proved] §1–§2 |
| C-3 | Threshold: for $a<\frac1{p-1}$, $K_a$ has no bound by a locally bounded function of the (b_p) constants (saturated spines with $N\approx\eta^{-1/(p-1)}$). Scale-invariant bounds $K_a\le C_{B1}^a\Phi(\kappa_3,\kappa_5)$ are not excluded, and they are all that M2 needs | [proved computation in the model, up to the limit $\delta\to0$ at fixed $N$] + [numerical, exact spine evaluator] §1.1 |
| C-4 | $C_{MS}\le\big(C_{B1}^{1/p}+p(p-1)C_{B3}^{1/p'}+\frac14C_{B5}^{1/p'}\big)^{p'}$ for $p\ge2$ (Doob decomposition under $w$) | [proved] §2 (reproduces `blind_reconstruction_B.md` Lemma 5; B's Theorem 2 gives another bound) |
| C-5 | Corona Carleson lemma and $C_{LT}\le(32r')^{r'}C_{MT\Sigma}$ (= B's Lemma 4.3, Prop. 4.7) | [proved] §3.1 (re-derived) |
| C-6 | Moments of the corona count by Dubins' inequality (= B's Prop. 7.1; one count corrected, constant $A_t$ changed from $3+\dots$ to $4+\dots$) | [proved] §3.2 |
| C-7 | $C_{MT\Sigma}$ bounded by $C_{MT}$, $C_{B1}$ and $K_a$ (= B's Prop. 7.2) | [proved] §3.3 (re-derived) |
| C-8 | **Theorem 3 (M2).** For $p>2$: $C_{LT}\le c_1(p)\,C_{B1}^{2/(p-2)}(1+\kappa)^{9/8}$ with $\kappa=C_{MS}/C_{B1}^{1/(p-1)}$. So **(B1)+(B3)+(B5) ⇒ (LT_p)**, which is constructor A's Conjecture M2′ with (B5) added | [proved] §3.4 |
| C-9 | **Theorem 4.** For every $1<p<\infty$, (b_p) ⟺ (E_p), with $\mathfrak N\approx_p C_{B1}^{1/p}+C_{B2}^{1/p}+C_{B3}^{1/p'}+C_{B4}^{1/p}+C_{B5}^{1/p'}$. **Positive answer to N004 / P011-Q1** | [proved, conditional on constructor A's Theorem C (VERIFIED in `AUDIT.md`) and B's Theorem 3 (VALID in `audit_hostile_B.md` and in `blind_reconstruction_B.md`)]; C-1…C-8 await audit. §4 |
| C-10 | Numerical checks of Lemma 1 (per interval, random cascades and 81 saved extremizers), of the threshold family, and of the combinatorial steps of the chain (Lemma 3.1, Prop. 3.3 pathwise, Prop. 3.4 Step 1): no violation | [numerical] §6 |

## 0. Conventions

- $p>2$ unless stated otherwise; $p'=\frac p{p-1}$, $r=\frac p2$, $r'=\frac p{p-2}$; $\beta_s=\max(s,s')-1$.
- $\mathcal D$ is the set of dyadic intervals. For $I\in\mathcal D$:
  - $X_I=\langle v\rangle_I$, $Y_I=\langle w\rangle_I$, $\Lambda_I=X_IY_I$, $\eta_I=X_IY_I^{p-1}$;
  - $\Delta_Iu=\langle u\rangle_{I_-}-\langle u\rangle_{I_+}$, $p_I=\Delta_Iv/X_I$, $q_I=\Delta_Iw/Y_I$;
  - $0<X_I,Y_I<\infty$, since the weights are locally integrable and positive a.e.
- $C:=C_{B1}=\sup_I\eta_I$. The constants $C_{B1},\dots,C_{B5}$ are the best constants of NOTE §2.
- $C_{LT}:=\sup_J\frac1{v(J)}\int_J\big(\sum_{I\subseteq J}q_I^2\Lambda_I\chi_I\big)^{r'}w$. This is B's normalization; constructor A's $C_{LT}$ has a factor $\frac14$ inside, so $C_{LT}^{(A)}=4^{-r'}C_{LT}$.
- Maximal testing constants, for dyadic $R$ and $x\in R$:
  - $M_Rv(x)=\sup_{x\in Q\subseteq R}X_Q$ and $C_{MS}:=\sup_R\frac1{v(R)}\int_R(M_Rv)^{p'}w$;
  - $\mathcal M_R(x)=\sup_{x\in Q\subseteq R}\Lambda_Q$ and $C_{MT}:=\sup_R\frac1{v(R)}\int_R\mathcal M_R^{\,r'}w$.
- Scale-invariant ratios: $\kappa:=C_{MS}/C^{1/(p-1)}$, $\kappa_3:=C_{B3}/C^{1/(p-1)}$, $\kappa_5:=C_{B5}/C^{1/(p-1)}$. They are invariant under $v\to sv$, $w\to tw$.

**Identities (0.1) [proved].** For every dyadic $Q$:
- $X_Q^{p'}w(Q)=\eta_Q^{1/(p-1)}v(Q)$;
- $\Lambda_Q^{r'}w(Q)=\eta_Q^{2/(p-2)}v(Q)$;
- $X_Q^{p-2}=\Lambda_Q^{p-1}/\eta_Q$;
- by (B1), $\Lambda_Q^{r'}\le C^{r'/(p-1)}X_Q^{p'}$.

Indeed, $p'-1=\frac1{p-1}$, so $X^{p'}Y|Q|=(XY^{p-1})^{1/(p-1)}X|Q|$; $r'=1+\frac2{p-2}$ and $r'+1=\frac{2(p-1)}{p-2}$ give the second identity; the third is $\Lambda^{p-1}/\eta=X^{p-2}$. For the last, $\Lambda=X^{\frac{p-2}{p-1}}\eta^{\frac1{p-1}}$ and $r'\frac{p-2}{p-1}=p'$.
Consequently $C_{MT}\le C^{r'/(p-1)}C_{MS}=C^{2/(p-2)}\kappa$, since $\frac{r'+1}{p-1}=\frac2{p-2}$.

**Lemma 0.2 (reduction to finite depth) [proved].** Fix $J\in\mathcal D$ and $m\ge1$. Let $\ell=2^{-m}|J|$, and let $v_m,w_m$ be the conditional expectations of $v,w$ onto the dyadic intervals of length $\ell$ (on all of $\mathbb R$). Then:
- (a) each (b_p) constant of $(v_m,w_m)$ is at most the corresponding constant of $(v,w)$;
- (b) $v_m(J)=v(J)$, and $\int_J\big(\sum_{I\subseteq J}q_I(w_m)^2\Lambda_I(v_m,w_m)\chi_I\big)^{r'}w_m=\int_J\big(\sum_{I\subseteq J,\,|I|\ge2\ell}q_I^2\Lambda_I\chi_I\big)^{r'}w$.

Hence a bound $C_{LT}\le\Phi(C_{B1},\dots,C_{B5})$, with $\Phi$ nondecreasing in each variable, that is proved for all pairs constant on the dyadic intervals of some length holds for all pairs. Let $m\to\infty$ and use monotone convergence.

*Proof.*
- If $|I|\ge\ell$, then $\langle v_m\rangle_I=\langle v\rangle_I$. If $|I|<\ell$, $v_m$ is constant on $I$ and equal to $\langle v\rangle_{\hat I}$, where $\hat I\supseteq I$ is dyadic of length $\ell$. Hence $\Delta_Iv_m=\Delta_Iv$ for $|I|\ge2\ell$ and $\Delta_Iv_m=0$ for $|I|\le\ell$; the same holds for $w$. So every average and every jump of $(v_m,w_m)$ is one of $(v,w)$, or 0.
- (B1) follows at once.
- For (B2) at $J'$ with $|J'|\ge2\ell$, the integrand $\big(\sum_{I\subseteq J',|I|\ge2\ell}|\Delta_Iw|^2\chi_I\big)^{p/2}$ is constant on the intervals of length $\ell$. Its integral against $v_m$ therefore equals its integral against $v$, which is $\le C_{B2}w(J')=C_{B2}w_m(J')$. For $|J'|\le\ell$ the integrand vanishes.
- (B3), (B4), (B5) and (b) follow in the same way. For (B4), (B5) note $|p_I(v_m)q_I(w_m)|=|p_Iq_I|$ or $0$. ∎

All arguments below are written for general weights. They use only nonnegative sums, Tonelli and monotone convergence. A reader who prefers finite sums may assume finite depth by Lemma 0.2: then every $R$ has finitely many subintervals with nonzero jumps, finitely many coronas, and bounded maximal functions.

## 1. The packing lemma

**Λ-stopping intervals** (precisely as in `constructor_B.md` §7.2).
- Fix a dyadic $R$. For $i\in\mathbb Z$, $\mathcal Q_i(R)$ is the set of maximal dyadic $Q\subseteq R$ with $\Lambda_Q>2^i$ (pairwise disjoint; their union is $\{\mathcal M_R>2^i\}$).
- $\mathcal Q^*(R):=\bigcup_{i\in\mathbb Z}\mathcal Q_i(R)\setminus\{R\}$.
- For $Q\subsetneq R$ put $m(Q):=\max_{Q\subsetneq J\subseteq R}\Lambda_J$, a maximum over the finitely many ancestors of $Q$ inside $R$. Then $Q\in\mathcal Q_i(R)$ iff $m(Q)\le2^i<\Lambda_Q$. So $Q\in\mathcal Q^*(R)$ iff some integer lies in $[\log_2m(Q),\log_2\Lambda_Q)$.
- $K_a:=\sup_R\frac1{v(R)}\sum_{Q\in\mathcal Q^*(R)}\eta_Q^a\,v(Q)$. The **packing condition (P_a)** is $K_a<\infty$, quantitatively in terms of the (b_p) constants.

**Lemma 1 [proved].** Let $p>2$, $a>\frac1{p-1}$, $R$ dyadic. Then
$$\sum_{Q\in\mathcal Q^*(R)}\eta_Q^a\,v(Q)\ \le\ k_{p,a}\,C_{B1}^{\,a-\frac1{p-1}}\int_R(M_Rv)^{p'}w,\qquad k_{p,a}=\frac{2}{(1-2^{-p'})(1-2^{-(a-\frac1{p-1})})}.$$

*Proof.*
1. **Λ grows along chains of $\mathcal Q^*(R)$.**
   - Let $Q'\in\mathcal Q^*(R)$. The set $\{i:Q'\in\mathcal Q_i(R)\}=\{i:m(Q')\le2^i<\Lambda_{Q'}\}$ is a nonempty interval of integers, bounded above. Let $i'$ be its largest element; then $2^{i'}<\Lambda_{Q'}\le2^{i'+1}$.
   - Let $Q\subsetneq Q'$ with $Q\in\mathcal Q_i(R)$. Since $Q'$ is one of the intervals in the definition of $m(Q)$, we have $2^i\ge m(Q)\ge\Lambda_{Q'}>2^{i'}$. Hence $i\ge i'+1$ and $\Lambda_Q>2^i\ge2^{i'+1}\ge\Lambda_{Q'}$.
   - Now let $Q'\supsetneq Q\supsetneq Q''$ all lie in $\mathcal Q^*(R)$, and let $i_Q$ be the largest index of $Q$. The previous bullet gives $\Lambda_Q>2^{i'+1}$, so $2^{i_Q}\ge2^{i'+1}$ (because $2^{i_Q}<\Lambda_Q\le2^{i_Q+1}$). Applied to the pair $(Q,Q'')$, it gives $\Lambda_{Q''}>2^{i_Q+1}\ge2^{i'+2}\ge2\Lambda_{Q'}$.
   - So **three nested elements $Q'\supsetneq Q\supsetneq Q''$ of $\mathcal Q^*(R)$ satisfy $\Lambda_{Q''}>2\Lambda_{Q'}$.**
2. **η-classes.** By (B1), $0<\eta_Q\le C$. For $k\ge0$ let $\mathcal Q^*_k:=\{Q\in\mathcal Q^*(R):2^{-k-1}C<\eta_Q\le2^{-k}C\}$. These classes partition $\mathcal Q^*(R)$.
3. **$X$ doubles every two steps inside a class.** Let $Q_0\supsetneq Q_1\supsetneq Q_2$ lie in $\mathcal Q^*_k$. By (0.1), step 1 and $\eta_{Q_2}\le2^{-k}C<2\eta_{Q_0}$,
   $$X_{Q_2}^{p-2}=\frac{\Lambda_{Q_2}^{p-1}}{\eta_{Q_2}}>\frac{2^{p-1}\Lambda_{Q_0}^{p-1}}{2\,\eta_{Q_0}}=2^{p-2}X_{Q_0}^{p-2},\qquad\text{so}\quad X_{Q_2}>2X_{Q_0}.$$
4. **Pointwise geometric sum.** Fix $x\in R$. The elements of $\mathcal Q^*_k$ containing $x$ form a chain $Q_0\supsetneq Q_1\supsetneq\cdots$ (finite or infinite).
   - For every $n$ and $m\ge0$, step 3 gives $X_{Q_{n-2m}}\le2^{-m}X_{Q_n}$ and $X_{Q_{n-1-2m}}\le2^{-m}X_{Q_{n-1}}$, and $X_{Q_n},X_{Q_{n-1}}\le M_Rv(x)$.
   - Hence $\sum_{j\le n}X_{Q_j}^{p'}\le2\sum_{m\ge0}2^{-mp'}(M_Rv(x))^{p'}$. Let $n\to\infty$:
   $$\sum_{Q\in\mathcal Q^*_k,\ Q\ni x}X_Q^{p'}\ \le\ \frac2{1-2^{-p'}}\,(M_Rv(x))^{p'} .$$
5. **Integration.** By Tonelli and (0.1),
   $$\sum_{Q\in\mathcal Q^*_k}\eta_Q^{1/(p-1)}v(Q)=\sum_{Q\in\mathcal Q^*_k}X_Q^{p'}w(Q)=\int_R\sum_{Q\in\mathcal Q^*_k,\,Q\ni x}X_Q^{p'}\,w(x)\,dx\le\frac2{1-2^{-p'}}\int_R(M_Rv)^{p'}w .$$
6. **Summation over the classes.** Put $d:=a-\frac1{p-1}>0$. On $\mathcal Q^*_k$, $\eta_Q^a=\eta_Q^d\,\eta_Q^{1/(p-1)}\le(2^{-k}C)^d\eta_Q^{1/(p-1)}$. Summing step 5 over $k\ge0$ gives the factor $\sum_k2^{-kd}=(1-2^{-d})^{-1}$. ∎

**Corollary 2 [proved].** For every $a>\frac1{p-1}$, $K_a\le k_{p,a}\,C^{a-\frac1{p-1}}\,C_{MS}=k_{p,a}\,C^{a}\,\kappa$. With Proposition 2.1 below (or B's Theorem 2 with Lemma 2.1), this gives
$$K_a\le\Phi_a:=k_{p,a}\,C_{B1}^{a-\frac1{p-1}}\Big(C_{B1}^{1/p}+p(p-1)C_{B3}^{1/p'}+\tfrac14C_{B5}^{1/p'}\Big)^{p'},$$
a nondecreasing function of $C_{B1},C_{B3},C_{B5}$. This is constructor B's Missing Lemma (P$_a$) (`constructor_B.md` §7.2: $K_a\le\Phi(p,C_{B1},\dots,C_{B5})$ for some $a<\frac2{p-2}$), for every $a$ in the nonempty window $(\frac1{p-1},\frac2{p-2})$. Note $\frac1{p-1}<\frac2{p-2}$ for all $p>2$.

*Remarks.*
- Constructor B's endpoint bound at $a=\frac2{p-2}$ came from (MT). By (0.1), $\Lambda^{r'}=X^{p'}\eta^{r'/(p-1)}$, so (MT) is (MS) weighted by $\eta^{r'/(p-1)}$. This weight is exactly what makes $\frac2{p-2}$ appear: (MS) is (MT) without the (B1) slack.
- The proof uses only (B1) and $C_{MS}<\infty$.

### 1.1 The threshold $\frac1{p-1}$ (C-3)

**Remark 3 [proved computation in the model; numerically confirmed].** For $a<\frac1{p-1}$, $K_a$ is not bounded by any locally bounded (for instance nondecreasing) function of $C_{B1},\dots,C_{B5}$.

*The family.* Use constructor A's saturated spine C10 with $\alpha=2$, made positive by taking $\alpha=2(1-\delta)$ with $\delta\to0$ (the constants depend continuously on $\delta$ at fixed $N$). The data are:
- $\langle v\rangle_{J_k}=\eta2^k$, $\langle w\rangle_{J_k}=\theta^k$ with $\theta=2^{-1/(p-1)}$, on $J_k=[0,2^{-k})$, $0\le k\le N$;
- the depth is $N=\lceil\eta^{-1/(p-1)}\rceil$, and $\eta\to0$.

*Bounded constants* (limit $\delta\to0$; constructor A's C10 gives the lower bound $C_{B3}\gtrsim_p\eta^{p'-1}N$ and $C_{B2}=O(\eta)$).
- Every dyadic $J\subseteq J_0$ is a chain interval $J_m$, or lies inside a ring $J_k\setminus J_{k+1}$ or inside $J_N$, where both weights are constant. By self-similarity it suffices to test at $J_0$; testing at $J_m$ is the same computation with $N-m$ levels.
- On the chain:
  - $\Delta_{J_k}v\approx2\langle v\rangle_{J_k}$, so $p_{J_k}\approx2$;
  - $q_{J_k}=2\theta-2$;
  - $|p_{J_k}q_{J_k}|\langle w\rangle_{J_k}\approx4(1-\theta)\theta^k$ and $|p_{J_k}q_{J_k}|\langle v\rangle_{J_k}\approx4(1-\theta)\eta2^k$.
- The $v$-mass $\approx\eta$ sits in $J_N$, and $w(J_0)=1$.
- (B1), (B2), (B4).
  - $C_{B1}=\eta$.
  - The $w$-square function and the (B4) sum are $O(1)$ on $J_N$, so $C_{B2}=O(\eta)$ and $C_{B4}\approx4^p\eta$.
- (B3), (B5).
  - On the ring $J_k\setminus J_{k+1}$, the $v$-square function and the (B5) sum are $\asymp\eta2^k$, and the ring has $w$-mass $\asymp\theta^k2^{-k}$.
  - Each ring therefore contributes $\asymp\eta^{p'}2^{k(p'-1)}\theta^k=\eta^{p'}$.
  - Hence $C_{B3},C_{B5}\asymp_p\eta^{p'-1}N\asymp1$ when $N\approx\eta^{-1/(p-1)}$, because $p'-1=\frac1{p-1}$.
- So all (b_p) constants stay bounded. In the numerics below, $C_{B4}/\eta\to64=4^3$ at $p=3$.

*Blow-up of $K_a$.*
- Along the chain $\Lambda_{J_k}=\eta(2\theta)^k$ with $2\theta=2^{(p-2)/(p-1)}\in(1,2)$. So $\Lambda$ crosses a new power of 2 at least every $\lceil\frac{p-1}{p-2}\rceil$ levels, and each crossing produces a chain interval in $\mathcal Q^*(J_0)$.
- Also $\eta_{J_k}=\eta$ and $v(J_k)=\eta$ for every $k$.
- Hence $K_a\ge\frac{\#\mathcal Q^*(J_0)\,\eta^a\eta}{\eta}\gtrsim_pN\eta^a\asymp\eta^{a-\frac1{p-1}}\to\infty$.

*Numbers* [numerical, `code_C/spine_pack.py`, exact spine evaluator; $K:=\max(C_{B1},C_{B2},C_{B3}^{p-1},C_{B4},C_{B5}^{p-1})$].
- $p=3$, $\eta=2^{-2},\dots,2^{-12}$ ($N=2,\dots,64$): $K\in[5.2,6.7]$ stays bounded.
- $K_a/K^a$ at $a=\frac14$ (below the threshold) grows by $\approx\sqrt2$ per step: $0.44,0.64,0.92,1.32,1.87,2.64$.
- At $a=\frac12=\frac1{p-1}$ it is $0.19$–$0.22$; above the threshold it decreases.
- $p=4$ behaves the same way.

*What the family shows, and what it does not.*
- **Shown.** For $a<\frac1{p-1}$, no bound $K_a\le\Phi(C_{B1},\dots,C_{B5})$ with $\Phi$ locally bounded (for instance nondecreasing in each variable) exists. In the family the five constants stay in a compact set while $K_a\to\infty$. For $a>\frac1{p-1}$, Corollary 2 with Prop. 2.1 is such a bound, so $\frac1{p-1}$ is the exact threshold in this sense.
- **Not shown.** The family does not exclude the inequality of Lemma 1 itself for $a<\frac1{p-1}$, whose right side contains the negative power $C_{B1}^{a-\frac1{p-1}}$. It also does not exclude a scale-invariant bound $K_a\le C_{B1}^a\Phi(\kappa_3,\kappa_5)$.
  - In the family, $K_a\asymp N\eta^a\asymp C_{B1}^{a-\frac1{p-1}}C_{MS}$.
  - Also $K_a/C_{B1}^a\asymp N\asymp\kappa_3$, since $\kappa_3=C_{B3}/\eta^{1/(p-1)}\asymp N$; at $p=3$, $\eta=2^{-12}$ one has $\kappa_3\approx146\approx2.3N$.
- **Why the threshold costs nothing.** $K_a$ scales like $C_{B1}^a$, and Theorem 3 uses only a scale-invariant bound $K_a\le k_{p,a}C_{B1}^a\kappa$ at a single $a<\frac2{p-2}$.

## 2. The maximal input $C_{MS}$

**Proposition 2.1 [proved].** For every $1<p<\infty$, $C_{MS}\le\big(C_{B1}^{1/p}+p\beta_p\,C_{B3}^{1/p'}+\tfrac14C_{B5}^{1/p'}\big)^{p'}$. For $p\ge2$, $\beta_p=p-1$, so
$$C_{MS}\le\Big(C_{B1}^{1/p}+p(p-1)\,C_{B3}^{1/p'}+\tfrac14C_{B5}^{1/p'}\Big)^{p'},\qquad\text{hence}\qquad\kappa\le\big(1+p(p-1)\kappa_3^{1/p'}+\tfrac14\kappa_5^{1/p'}\big)^{p'} .$$
The argument is that of `blind_reconstruction_B.md`, Lemma 5. Constructor B's Theorem 2 with Lemma 2.1 gives a second, independent bound, $C_{MS}\le8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}\big(\frac{\beta_p}2C_{B3}^{1/p'}+\frac14C_{B5}^{1/p'}\big)^{p'}$, rated VALID in `audit_hostile_B.md` §2. The proof is recalled here so that this file is self-contained.

*Cited tools.*
- **Doob.** For a martingale $(f_n)$ and $1<s<\infty$, $\|\max_{n\le N}|f_n|\|_s\le s'\|f_N\|_s$.
- **Burkholder** (square-function inequality, D. L. Burkholder, Astérisque 157–158 (1988) 75–94). For any real martingale on any filtered probability space and $1<s<\infty$, $\|f_N\|_s\le(s^*-1)\|S_N(f)\|_s$, where $s^*=\max(s,s')$, so $s^*-1=\beta_s=\beta_{s'}$, and $S_N(f)=(\sum_{1\le k\le N}|f_k-f_{k-1}|^2+|f_0|^2)^{1/2}$.

*Proof.* Fix $J$. Use the probability $P=w\,dx/w(J)$ on $J$ and the filtration $\mathcal F_n$ generated by the dyadic subintervals of $J$ of length $2^{-n}|J|$. Let $X_n(x)=\langle v\rangle_{I_n(x)}$, where $I_n(x)$ is that interval containing $x$. Then $M_Jv=\sup_nX_n$.
1. **Drift.** On $I\in\mathcal F_n$, the conditional probabilities are $P(I_\pm\mid I)=\langle w\rangle_{I_\pm}/(2Y_I)=\frac12(1\pm\frac{q_I}2)$, and $X_{n+1}-X_n=\pm\frac12\Delta_Iv$ on $I_\pm$. Hence $D_n:=E[X_{n+1}-X_n\mid\mathcal F_n]=\frac14\Delta_Iv\,q_I=\frac14X_Ip_Iq_I$ on $I$.
2. **Decomposition.** Put $A_n=\sum_{k<n}D_k$ and $M_n=X_n-X_0-A_n$, a martingale with $M_0=0$. Its increments are $\frac12\Delta_Iv(1-\frac{q_I}2)$ on $I_-$ and $-\frac12\Delta_Iv(1+\frac{q_I}2)$ on $I_+$. Both factors $1\mp\frac{q_I}2$ lie in $[0,2]$, so the increments are bounded by $|\Delta_Iv|\chi_I$.
3. **Pointwise bound.** $S(M)\le S_Jv:=(\sum_{I\subseteq J}|\Delta_Iv|^2\chi_I)^{1/2}$, $\sup_n|A_n|\le\frac14V_5$ with $V_5:=\sum_{I\subseteq J}|p_Iq_I|X_I\chi_I$, and $M_Jv\le X_J+\frac14V_5+\sup_n|M_n|$.
4. **Norms in $L^{p'}(P)$.** Let $\rho=(v(J)/w(J))^{1/p'}$.
   - Doob and Burkholder with $s=p'$ (so $s'=p$ and $s^*-1=\beta_p$) give $\|\sup_n|M_n|\|_{p'}\le p\beta_p\|S_Jv\|_{p'}\le p\beta_pC_{B3}^{1/p'}\rho$. Doob's inequality for the full supremum is applied to $\max_{n\le N}$ and followed by monotone convergence; $\sup_N\|M_N\|_{p'}\le\beta_p\|S(M)\|_{p'}$ by Burkholder.
   - By (B5), $\|V_5\|_{p'}\le C_{B5}^{1/p'}\rho$.
   - $X_J^{p'}w(J)/v(J)=\eta_J^{1/(p-1)}\le C^{1/(p-1)}$, so $X_J\le C^{1/p}\rho$.
5. **Conclusion.** Minkowski gives $\int_J(M_Jv)^{p'}w=w(J)\|M_Jv\|_{p'}^{p'}\le\big(C^{1/p}+p\beta_pC_{B3}^{1/p'}+\frac14C_{B5}^{1/p'}\big)^{p'}v(J)$.
6. **Normalized form.** Divide by $C^{1/(p-1)}=(C^{1/p})^{p'}$. ∎

## 3. M2

### 3.1 Y-coronas and the reduction of (LT_p) to (MTΣ)

Fix a dyadic $R$.
- **Coronas.** $\mathcal G(R)$ is defined recursively: $R\in\mathcal G(R)$, and the children $\mathrm{ch}(G)$ of $G\in\mathcal G(R)$ are the maximal dyadic $G'\subsetneq G$ with $Y_{G'}>2Y_G$ or $Y_{G'}<\frac12Y_G$.
- **Corona of $G$.** $\mathrm{cor}(G)$ is the set of dyadic $I\subseteq G$ contained in no child of $G$.
- **Elementary facts [proved].**
  - (i) Each dyadic $I\subseteq R$ lies in $\mathrm{cor}(G)$ for exactly one $G$, namely the smallest $G\in\mathcal G(R)$ containing $I$.
  - (ii) $\mathrm{cor}(G)$ is convex: $I\subseteq K\subseteq G$ and $I\in\mathrm{cor}(G)$ imply $K\in\mathrm{cor}(G)$.
  - (iii) $Y_I\in[\frac12Y_G,2Y_G]$ for $I\in\mathrm{cor}(G)$, by maximality of the children.
  - (iv) The parent of a child $G'$ lies in $\mathrm{cor}(G)$, so $Y_{G'}\le4Y_G$.
  - (v) If $I\in\mathrm{cor}(G)$, each half $I_\pm$ is in $\mathrm{cor}(G)$ or is a child of $G$.
- **Corona-local maxima.** $\lambda_G(x):=\sup\{\Lambda_I:x\in I\in\mathrm{cor}(G)\}$ for $x\in G$, and $\lambda_G(x)=0$ off $G$.
- **The condition (MTΣ).** $\Sigma_R:=\sum_{G\in\mathcal G(R)}\lambda_G$ and $C_{MT\Sigma}:=\sup_R\frac1{v(R)}\int_R\Sigma_R^{r'}w$.

**Lemma 3.1 (corona Carleson; B's Lemma 4.3) [proved].** If $G\in\mathcal G(R)$ and $I_0\in\mathrm{cor}(G)$, then $\sum_{I\in\mathrm{cor}(G),\,I\subseteq I_0}q_I^2\,w(I)\le32\,w(I_0)$.

*Proof.*
1. **The stopped weight.** Let $\tilde w$ equal $Y_{G'}$ on each child $G'$ of $G$ and $w$ elsewhere on $G$.
   - By (iv), $\tilde w\le4Y_G$ on the children.
   - At a.e. $x\in G\setminus\bigcup\mathrm{ch}(G)$, every dyadic $I\ni x$ with $I\subseteq G$ lies in $\mathrm{cor}(G)$, so by (iii) and Lebesgue differentiation $w(x)\le2Y_G$.
   - So $\tilde w\le4Y_G$ a.e. on $G$.
2. **Same jumps.** By (v), $\int_{I_\pm}\tilde w=\int_{I_\pm}w$ for $I\in\mathrm{cor}(G)$. Hence $\Delta_I\tilde w=\Delta_Iw$, and $\int_{I_0}\tilde w=w(I_0)$.
3. **Bessel.** For the orthonormal $h_I$, $I\in\mathrm{cor}(G)$, $I\subseteq I_0$,
   $$\sum\tfrac{|I|}4|\Delta_Iw|^2=\sum|(\tilde w\chi_{I_0},h_I)|^2\le\int_{I_0}\tilde w^2\le4Y_Gw(I_0).$$
4. **Conclusion.** By (iii), $q_I^2w(I)=|\Delta_Iw|^2|I|/Y_I\le2|\Delta_Iw|^2|I|/Y_G$. ∎

**Proposition 3.2 (B's Prop. 4.7) [proved].** For every dyadic $R$,
$$\int_R\Big(\sum_{I\subseteq R}q_I^2\Lambda_I\chi_I\Big)^{r'}w\le(32r')^{r'}\int_R\Sigma_R^{r'}w .$$
Hence $C_{LT}\le(32r')^{r'}C_{MT\Sigma}$.

*Proof.*
1. **Duality.** Let $h\ge0$ with $\|h\|_{L^r(w)}=1$, and let $M^wh(y)=\sup_{y\in I\subseteq R}\langle h\rangle^w_I$.
2. **Pointwise bound.** For $I\in\mathrm{cor}(G)$ and $y\in I$: $\Lambda_I\langle h\rangle^w_I\le\lambda_G(y)M^wh(y)$. So, with $F_G:=\lambda_GM^wh$, and grouping the intervals by (i),
   $$\int\Big(\sum_Iq_I^2\Lambda_I\chi_I\Big)hw=\sum_I q_I^2w(I)\Lambda_I\langle h\rangle^w_I\le\sum_G\sum_{I\in\mathrm{cor}(G)}q_I^2w(I)\inf_IF_G .$$
3. **Corona Carleson embedding.** Fix $G$ and use the layer-cake formula in $s>0$.
   - The maximal elements of $\{I\in\mathrm{cor}(G):\inf_IF_G>s\}$ exist, since every dyadic subinterval of $G$ has finitely many dyadic ancestors inside $G$.
   - They are disjoint and contained in $\{F_G>s\}$.
   - Every element of the set lies below one of them, inside $\mathrm{cor}(G)$.
   - Lemma 3.1 at each maximal element gives $\sum_{I\in\mathrm{cor}(G)}q_I^2w(I)\inf_IF_G\le32\int_GF_Gw$.
4. **Conclusion.** Summing over $G$, the pairing is $\le32\int_R\Sigma_RM^wh\,w\le32\|\Sigma_R\|_{L^{r'}(w)}\,r'$, by Hölder and Doob in $L^r(w)$ (constant $r'$). Take the supremum over $h$. ∎

### 3.2 Moments of the corona count (Dubins)

For dyadic $Q\subseteq R$, $T>0$ and $x\in Q$ let $n^T_Q(x):=\#\{G\in\mathcal G(R):x\in G\subseteq Q,\ Y_G\le T\}$. The coronas are those of $R$; they are not restarted at $Q$.

*Cited tool.* **Dubins' inequality** (L. E. Dubins, Illinois J. Math. 6 (1962) 226–241; e.g. Durrett, *Probability: Theory and Examples*, exercise "Dubins' inequality" in the martingale chapter). Let $(M_k)_{k\ge0}$ be a nonnegative supermartingale with $M_0$ constant, let $0<a<b$, and let $U$ be the number of upcrossings of $[a,b]$ completed by the whole path. Then
$$P(U\ge k)\le(a/b)^k\min(1,M_0/a)\qquad(k\ge1).$$

**Proposition 3.3 (B's Prop. 7.1, one count corrected) [proved].** For every dyadic $Q\subseteq R$, $T\ge Y_Q$ and $t\ge1$,
$$\Big(\frac1{w(Q)}\int_Q(n^T_Q)^tw\Big)^{1/t}\le A_t\Big(1+\log_2\frac T{Y_Q}\Big),\qquad A_t:=4+2\gamma_t^{1/t}\Big(3+\frac1{1-2^{-1/(2t)}}\Big),$$
where $\gamma_t:=\sum_{k\ge1}(k^t-(k-1)^t)2^{-k/2}$.

*Proof.*
1. **The martingale.** Let $P_Q=w\,dx/w(Q)$ on $Q$, with the dyadic filtration of $Q$. Put $M_k(x)=1/Y_{I_k(x)}$, where $I_k(x)\ni x$ is dyadic, $k$ levels below $Q$.
   - $(M_k)$ is a nonnegative $P_Q$-martingale: on $I$, $\sum_{I'\in\mathrm{ch}(I)}\frac{w(I')}{w(I)}\frac{|I'|}{w(I')}=\frac{|I|}{w(I)}$.
   - Its start is $M_0=1/Y_Q$.
2. **Crossings.** Let $\mathbb A=\{2^{j/2}:j\in\mathbb Z\}$. For $a\in\mathbb A$ let $U_a$ and $D_a$ be the numbers of completed up- and downcrossings of $[a,\sqrt2a]$.
3. **Each corona transition is a crossing.** Let $G_1\supsetneq G_2\supsetneq\cdots$ be the counted coronas on the path of $x$, and let $G_k'$ be the corona that follows $G_k$ (the child of $G_k$ containing $x$), if there is one.
   - For $G_k'\subsetneq I\subseteq G_k$ we have $M_I\in[\frac12M_{G_k},2M_{G_k}]$, and $M_{G_k'}$ is outside this range.
   - *Upward exit*, $M_{G_k'}>2M_{G_k}$: the path completes an upcrossing of $[a,\sqrt2a]$ during the time window $[t(G_k),t(G_k')]$, for the smallest $a\in\mathbb A$ with $a\ge M_{G_k}$ (then $\sqrt2a<2M_{G_k}$).
   - *Downward exit*, $M_{G_k'}<\frac12M_{G_k}$: it completes a downcrossing of $[a,\sqrt2a]$ for the largest $a\in\mathbb A$ with $\sqrt2a\le M_{G_k}$ (then $a>\frac12M_{G_k}$).
   - In both cases $a\ge\frac12M_{G_k}\ge\frac1{2T}$, because $Y_{G_k}\le T$.
   - *Why a crossing completes in the window.* If $M_s\le a$ and $M_{s'}\ge\sqrt2a$ with $s<s'$, the upcrossing count increases on $(s,s']$. At time $s$ the counting rule is already waiting for a value $\ge\sqrt2a$, and it gets one by time $s'$. The same holds for downcrossings.
   - The half-open windows $(t(G_k),t(G_k')]$ of different $k$ are disjoint, so different transitions produce different crossings.
   - Only the last counted corona can lack a transition. Hence $n^T_Q\le1+\sum_{a\in\mathbb A,\,a\ge1/(2T)}(U_a+D_a)$.
4. **Downcrossings versus upcrossings.** Crossings of one interval alternate. A downcrossing can come first only if $M_0>a$. Hence $D_a\le U_a+\mathbf 1[a<M_0]$.
   - *Correction to B's Prop. 7.1.* B wrote $\mathbf 1[M_0\ge\sqrt2a]$. That misses the case $a<M_0<\sqrt2a$, where the path rises to $\sqrt2a$ (no completed upcrossing) and then falls below $a$. This happens [numerical, `code_C/check_indicator.py`]: B's indicator fails for 243 of $1.2\cdot10^6$ pairs (a, path) on random cascades, the corrected one for none. A sample path is $M_0\approx2.27$, then $4.16$, then values down to $\le2$, at $a=2$.
   - The number of $a\in\mathbb A\cap[\frac1{2T},M_0)$ is at most $3+2\log_2\frac T{Y_Q}$.
   - So $n^T_Q\le4+2\log_2\frac T{Y_Q}+2\sum_{a\ge1/(2T)}U_a$.
5. **Moments.**
   - By Dubins, $E\,U_a^t=\sum_k(k^t-(k-1)^t)P(U_a\ge k)\le\gamma_t\min(1,M_0/a)$.
   - Minkowski gives $\|\sum_aU_a\|_t\le\gamma_t^{1/t}\sum_{a\ge1/(2T)}\min(1,M_0/a)^{1/t}$.
   - In this sum, the terms with $a\le M_0$ number at most $3+2\log_2\frac T{Y_Q}$, and the terms with $a>M_0$ sum to at most $(1-2^{-1/(2t)})^{-1}$.
6. **Constant.** With $L=1+\log_2\frac T{Y_Q}\ge1$: $4+2\log_2\frac T{Y_Q}\le4L$ and $3+2\log_2\frac T{Y_Q}\le3L$. ∎

### 3.3 Reduction of (MTΣ) to (MT), (B1) and the packing condition

**Proposition 3.4 (B's Prop. 7.2) [proved].** Let $0<\varepsilon<\frac12$, $a=\frac{2(1-2\varepsilon)}{p-2}$, $t=\frac{r'}{1-\varepsilon}$, and $\ell(s)=2+\frac{\log_2(1/s)+2}{p-2}$ for $0<s\le1$. Let
- $c_p=\sup_{0<s\le1}s^{2/(p-2)}\ell(s)^{r'}$;
- $c_{p,\varepsilon}=\sup_{0<s\le1}s^{2\varepsilon/(p-2)}\ell(s)^{r'}$;
- $c_\varepsilon=(1-2^{-\varepsilon r})^{1-r'}$.

All are finite. Then for every dyadic $R$
$$\int_R\Sigma_R^{r'}w\le3^{r'-1}\Big[4^{r'}C_{MT}+2^{r'}(2A_{r'})^{r'}c_pC^{\frac2{p-2}}+2^{r'+1}c_\varepsilon c_{p,\varepsilon}A_t^{r'}\,C_{MT}^{\varepsilon}C^{\frac{2\varepsilon}{p-2}}K_a\Big]v(R).$$

*Proof.*
- If $C_{MT}=\infty$ there is nothing to prove. Otherwise $0<\mathcal M_R<\infty$ a.e. on $R$.
- Write $\mathcal M=\mathcal M_R$ and let $j(x)$ be the integer with $\mathcal M(x)\in(2^j,2^{j+1}]$. For $i\le j(x)$ let $Q_i(x)$ be the element of $\mathcal Q_i(R)$ containing $x$.
- Put $T_i:=2(C/2^i)^{1/(p-2)}$ and $n_i(x):=n^{T_i}_{Q_i(x)}(x)$. Let $i_R$ be the largest integer with $2^{i_R}<\Lambda_R$.

*Step 1 (counting by level).*
- Let $\lambda_G(x)\in(2^i,2^{i+1}]$. Some $I\in\mathrm{cor}(G)$ with $x\in I$ has $\Lambda_I>2^i$.
- **Cap.** Then $Y_I^{p-2}=\eta_I/\Lambda_I<C/2^i$, and $Y_G\le2Y_I<T_i$ by (iii).
- **Location.** $I\subseteq Q_i(x)$. Either $G\subseteq Q_i(x)$, and $G$ is counted in $n_i(x)$; or $G\supsetneq Q_i(x)$, and then $Q_i(x)\in\mathrm{cor}(G)$ by (ii). By (i), the second case occurs for at most one $G$.
- Since $\lambda_G(x)\le\mathcal M(x)$, only $i\le j(x)$ occur. Hence
$$\Sigma_R(x)\le\sum_{i\le j(x)}2^{i+1}(1+n_i(x))\le4\mathcal M(x)+2S_{\rm low}(x)+2S_{\rm high}(x),$$
  with $S_{\rm low}=\sum_{i\le i_R}2^in_i$ and $S_{\rm high}=\sum_{i_R<i\le j(x)}2^in_i$.
- Also $Y_{Q_i(x)}^{p-2}=\eta_{Q_i(x)}/\Lambda_{Q_i(x)}<C/2^i$, so $T_i\ge2Y_{Q_i(x)}$ and Prop. 3.3 applies.

*Step 2 (low levels).*
- For $i=i_R-m'$ ($m'\ge0$) we have $Q_i(x)=R$, $2^i<\Lambda_R2^{-m'}$, and
$$1+\log_2\frac{T_i}{Y_R}=2+\frac{\log_2(C/\eta_R)+\log_2(\Lambda_R/2^i)}{p-2}\le2+\frac{\log_2(C/\eta_R)+1+m'}{p-2}.$$
- Minkowski, Prop. 3.3 and $\sum_{m'}2^{-m'}(2+\frac{\ell_0+1+m'}{p-2})=2\ell(\eta_R/C)$, with $\ell_0=\log_2(C/\eta_R)$, give $\|S_{\rm low}\|_{L^{r'}(w)}\le2A_{r'}\Lambda_R\ell(\eta_R/C)w(R)^{1/r'}$.
- By (0.1), $\int_RS_{\rm low}^{r'}w\le(2A_{r'})^{r'}\eta_R^{2/(p-2)}\ell(\eta_R/C)^{r'}v(R)\le(2A_{r'})^{r'}c_pC^{2/(p-2)}v(R)$.

*Step 3 (high levels).*
- **Hölder in $i$.** Use weights $2^{i\varepsilon}$ and exponents $(r,r')$, together with $\sum_{i\le j}2^{i\varepsilon r}=2^{j\varepsilon r}/(1-2^{-\varepsilon r})$ and $2^j<\mathcal M$:
  $$S_{\rm high}^{r'}\le c_\varepsilon\mathcal M^{\varepsilon r'}\sum_{i_R<i\le j(x)}2^{i(1-\varepsilon)r'}n_i^{r'}.$$
- **Fix a level.** Let $i>i_R$. Then $\{j(x)\ge i\}=\{\mathcal M>2^i\}=\bigsqcup\mathcal Q_i(R)$, and $R\notin\mathcal Q_i(R)$.
- **Fix $Q\in\mathcal Q_i(R)$.**
  - For $x\in Q$, every $J\supsetneq Q$ has $\Lambda_J\le2^i<\Lambda_Q$. So $\mathcal M_R=\mathcal M_Q$ on $Q$, and (MT) on $Q$ gives $\int_Q\mathcal M^{r'}w\le C_{MT}v(Q)$.
  - Hölder with exponents $\frac1\varepsilon,\frac1{1-\varepsilon}$, Prop. 3.3 with exponent $t$, and $\Lambda_Q\le4\Lambda_{\hat Q}\le2^{i+2}$ (so $1+\log_2\frac{T_i}{Y_Q}\le\ell(\eta_Q/C)$) give
$$\int_Q\mathcal M^{\varepsilon r'}n_i^{r'}w\le(C_{MT}v(Q))^\varepsilon\big(A_t\ell(\eta_Q/C)\big)^{r'}w(Q)^{1-\varepsilon}.$$
  - Multiply by $2^{i(1-\varepsilon)r'}<\Lambda_Q^{(1-\varepsilon)r'}$ and use (0.1). The term becomes $\le C_{MT}^\varepsilon A_t^{r'}\ell(\eta_Q/C)^{r'}\eta_Q^{2(1-\varepsilon)/(p-2)}v(Q)\le C_{MT}^\varepsilon A_t^{r'}c_{p,\varepsilon}C^{2\varepsilon/(p-2)}\eta_Q^av(Q)$.
- **Sum over $Q$ and $i$.** $Q$ lies in $\mathcal Q_i(R)$ iff $2^i\in[m(Q),\Lambda_Q)$, and $m(Q)\ge\Lambda_{\hat Q}\ge\Lambda_Q/4$. So $Q$ lies in at most two of the families $\mathcal Q_i(R)$. Hence
  $$\int_RS_{\rm high}^{r'}w\le2c_\varepsilon c_{p,\varepsilon}A_t^{r'}C_{MT}^\varepsilon C^{2\varepsilon/(p-2)}K_av(R).$$

*Step 4.* $(x+y+z)^{r'}\le3^{r'-1}(x^{r'}+y^{r'}+z^{r'})$ and $\int_R\mathcal M^{r'}w\le C_{MT}v(R)$. ∎

### 3.4 Assembly: M2

**Theorem 3 (M2) [proved].** Let $p>2$ and fix $\varepsilon=\frac18$. Put
- $a=\frac3{2(p-2)}$, $d=a-\frac1{p-1}=\frac{p+1}{2(p-1)(p-2)}>0$, $t=\frac{8r'}7$;
- $k_{p,a}=\frac2{(1-2^{-p'})(1-2^{-d})}$.

Then for all weights $v,w$
$$C_{LT}\le c_1(p)\,C_{B1}^{\frac2{p-2}}(1+\kappa)^{9/8},\qquad c_1(p):=(32r')^{r'}3^{r'-1}\Big[4^{r'}+2^{r'}(2A_{r'})^{r'}c_p+2^{r'+1}c_{1/8}c_{p,1/8}A_t^{r'}k_{p,a}\Big],$$
with $\kappa=C_{MS}/C_{B1}^{1/(p-1)}\le\big(1+p(p-1)\kappa_3^{1/p'}+\frac14\kappa_5^{1/p'}\big)^{p'}$.
In particular **(b_p) ⇒ (LT_p)**, and only (B1), (B3), (B5) are used.

*Proof.*
- **Inputs.** Prop. 3.2 gives $C_{LT}\le(32r')^{r'}C_{MT\Sigma}$, and Prop. 3.4 bounds $C_{MT\Sigma}$.
- **Choice of $a$.** The value $\varepsilon=\frac18$ is admissible. Moreover $a>\frac1{p-1}$ holds for every $\varepsilon<\frac p{4(p-1)}$, and $\frac p{4(p-1)}>\frac14$.
- **Substitution.** By (0.1) and Corollary 2:
  - $C_{MT}\le C^{2/(p-2)}\kappa$ and $K_a\le k_{p,a}C^a\kappa$;
  - hence $C_{MT}^\varepsilon C^{2\varepsilon/(p-2)}K_a\le k_{p,a}C^{\frac{4\varepsilon}{p-2}+a}\kappa^{1+\varepsilon}=k_{p,a}C^{2/(p-2)}\kappa^{9/8}$, using $\frac{4\varepsilon}{p-2}+a=\frac2{p-2}$.
- **Bound on $\kappa$.** This is Prop. 2.1. ∎

*Homogeneity check.* Under $v\to sv$, $w\to tw$, $C_{LT}$ scales like $(st^{p-1})^{2/(p-2)}$, as does $C_{B1}^{2/(p-2)}$, while $\kappa$ is invariant.

## 4. The answer to N004

**Theorem 4 [proved, conditional on constructor A's Theorem C (VERIFIED, `AUDIT.md`) and B's Theorem 3 (VALID: `audit_hostile_B.md` §3, `blind_reconstruction_B.md`); C-1…C-8 await audit].**
For every $1<p<\infty$ and all weights $v,w$,
$$c(p)\,\mathcal K\ \le\ \mathfrak N:=\sup_\sigma\|T_\sigma(\cdot\,w)\|_{L^p(w)\to L^p(v)}\ \le\ C(p)\,\mathcal K,\qquad\mathcal K:=C_{B1}^{1/p}+C_{B2}^{1/p}+C_{B3}^{1/p'}+C_{B4}^{1/p}+C_{B5}^{1/p'} .$$
In particular the copied list (b_p), equivalently (a_p) by Theorem B, is **equivalent** to the uniform two-weight estimate (E_p) for every $p$. **The answer to N004 (P011-Q1) is positive.**

*Proof.*
1. **Lower bound.** This is Theorem B of constructor A (VERIFIED).
   - (E_p) ⇒ (a_p) with $C_{A1}\le\mathfrak N^p$: test $f=\chi_J$, so that $\|f\|_{L^p(w)}^p=w(J)$.
   - By self-duality, $C_{A2}\le\mathfrak N^{p'}$.
   - Parts (a)–(b) of Theorem B then bound each $C_{Bk}^{1/p}$ or $C_{Bk}^{1/p'}$ by $\lesssim_p\mathfrak N$.
2. **Upper bound, $p>2$.** By Theorem C,
   $$\mathfrak N\lesssim_p[w,v]_{p,p}+C_{B2}^{1/p}+C_{B3}^{1/p'}+C_{B4}^{1/p}+C_{B5}^{1/p'}+C_{LT}^{(p-2)/(2p)} .$$
   Here Theorem C is stated with constructor A's $C_{LT}^{(A)}=4^{-r'}C_{LT}$, which only changes constants. Two terms need bounds.
   - $[w,v]_{p,p}\lesssim_pK_3:=C^{1/p}+C_{B3}^{1/p'}+C_{B5}^{1/p'}$. This is B's Theorem 3 in the linear form of `audit_hostile_B.md` §3.
   - $C_{LT}^{(p-2)/(2p)}$, by Theorem 3. Use $C^{\frac2{p-2}\cdot\frac{p-2}{2p}}=C^{1/p}$ and $(1+\kappa)^{1/p'}\le2^{1/p'}(1+p(p-1)\kappa_3^{1/p'}+\frac14\kappa_5^{1/p'})\lesssim_pK_3/C^{1/p}$; the last step uses $\kappa_3^{1/p'}=C_{B3}^{1/p'}/C^{1/p}$, and similarly for $\kappa_5$. Hence
   $$C_{LT}^{\frac{p-2}{2p}}\lesssim_pC^{1/p}\Big(\frac{K_3}{C^{1/p}}\Big)^{\theta},\qquad\theta=\frac98\cdot\frac{p-2}{2(p-1)}\in(0,1).$$
   - Since $C^{1/p}\le K_3$, the right side is $C^{(1-\theta)/p}K_3^\theta\le K_3$.
   - So $\mathfrak N\lesssim_p\mathcal K$.
3. **$p=2$.** This is [NTV], Theorems 0.1–0.3: (E_2) ⟺ (a_2) ⟺ (b_2), as recorded in NOTE §3.
4. **$1<p<2$.** By self-duality (NOTE §2), $\mathfrak N(v,w,p)=\mathfrak N(w,v,p')$, and the (b_{p'}) constants of $(w,v)$ are those of $(v,w)$, permuted: $B1\mapsto B1^{p'-1}$, $B2\leftrightarrow B3$, $B4\leftrightarrow B5$. The expression $\mathcal K$ is invariant under this permutation; for instance $(C_{B1}^{p'-1})^{1/p'}=C_{B1}^{1/p}$. ∎

## 5. Remarks

### 5.1 Which hypotheses do what
- M1 (quadratic $A_p$) and M2 ((LT_p)) both follow from **(B1), (B3), (B5)** alone.
  - So constructor A's Conjecture M2′ ((B1)+(B3) ⇒ (LT_p)) is proved with (B5) added.
  - (B5) enters only through the drift term of Prop. 2.1. Whether it can be dropped is not decided here.
- (B2) and (B4) enter Theorem 4 only through Theorem C: (B2) is the direct testing of the positive operator $\widetilde\Pi$, and (B4) is one of the two testing conditions of $T_0$.
- This matches constructor A's C10: (B1)+(B2) do not control (LT_p), and in C10 (B4) also stays bounded while (B3) and (LT_p) blow up together.

### 5.2 Why constructor B's reduction stalled, and the fix
- B's §7.2 tried to derive (P_a) from (MT) and (B1). The (MT) endpoint is $a=\frac2{p-2}$, and the heuristic in B §7 already pointed at (B3) and at the exponent $\frac1{p-1}$.
- The fix needs no new estimate.
  - The maximal bound $C_{MS}$ that B proved for M1 (B's Theorem 2) is the (MT) condition without the (B1) slack factor $\eta^{r'/(p-1)}$.
  - In each η-class of stopping intervals, $\Lambda$-stopping is $X$-stopping, because $X^{p-2}=\Lambda^{p-1}/\eta$.
  - Summing over the dyadic η-classes costs the factor $\sum_k2^{-k(a-1/(p-1))}$.
- Remark 3 shows that $\frac1{p-1}$ is the exact threshold for bounds of $K_a$ by locally bounded functions of the (b_p) constants. Below it, only scale-invariant bounds could survive. Theorem 3 uses the scale-invariant form anyway.

### 5.3 Relation to the statements in [NTV]
- **The expectation.** The arXiv version (§10 "Concluding remarks", item 1) expected the copied list *not* to be equivalent to the two-weight estimate for $p\ne2$. Theorem 4 says it is.
- **The published sentence.** The published version (p. 911) says: "since the main result of our paper - Sawyer type theorem for Haar multipliers - fails in any $L^p$ with $p\neq2$, we decided not to include the corresponding pieces". No proof is given.
  - The main result of [NTV] is Theorem 0.1: Sawyer testing with $\sup_\sigma$ for the uniform family.
  - Under the $L^p$ formulation fixed in NOTE §2, Theorem 4 with Theorem B gives (a_p) ⟺ (E_p). That is, the $L^p$ Sawyer-type theorem for the family **holds**.
  - Taken literally, the published sentence and Theorem 4 contradict each other.
- **Possible reconciliations.**
  - (i) The counterexample behind the sentence concerns a single operator, or a different $L^p$ formulation. Nazarov's unpublished example is described in [Vu16] §4 as "a certain operator related to Haar multipliers". NOTE §5 records that a single-multiplier counterexample does not transfer to the family. The family testing contains the square-function testing (B2), (B3) by Khintchine, and (B3) is exactly what drives M1 and M2 here.
  - (ii) An error in the chain of this file.
- **Consequence for the audit.** C-1…C-8 should be audited with particular care. The load-bearing steps are listed in §7. Everything else in the chain is VERIFIED or VALID input.

## 6. Numerical evidence [numerical]

Code is in `code_C/`; outputs were kept in `/tmp` and are summarized here.

1. **Lemma 1, interval by interval** (`code_C/check_lemma1.py`).
   - For every dyadic $R$ of each test pair, the script computes $\mathcal Q^*(R)$, $\int_R(M_Rv)^{p'}w$ and $C_R=\max_{Q\subseteq R}\eta_Q$, and checks the class bound of step 5 and the final bound.
   - Random multiplicative cascades: 40 pairs per $p\in\{2.5,3,4,6\}$, depths 8–10, correlations $\pm0.9,\pm0.5,0$, several scales.
     - The maximal ratio LHS/RHS is $\le0.58$ for the class bound.
     - For the final bound it is $\le0.36$, at $a\in\{\frac1{p-1}+0.05,\ \frac12(\frac1{p-1}+\frac2{p-2}),\ \frac2{p-2}\}$.
   - The 81 extremizers saved by constructor B's searches (`/tmp/cb_n004`, $p\in\{2.5,3,4,6\}$, depths 6–12): ratios $\le0.56$ (class) and $\le0.46$ (final).
   - No violation.
2. **Threshold family** (`code_C/spine_pack.py`): see Remark 3.
3. **The combinatorial steps of the M2 chain** (`code_C/check_chain.py`). Inputs:
   - 12 random cascades per $p\in\{2.5,3,4,6\}$ (depths 8–9), each tested at three intervals $R$;
   - the saved extremizers of depth $\le10$, tested at the root.

   Results:
   - **Lemma 3.1.** The largest ratio $\sum_{I\in\mathrm{cor}(G),I\subseteq I_0}q_I^2w(I)/w(I_0)$ is $11.3$, against the claim $32$.
   - **Prop. 3.3, pathwise.** In about $5.8\cdot10^5$ checks (paths from $Q$ at three depths; $T\in\{Y_Q,4Y_Q,\max_{\rm path}Y\}$), there is no violation of $n\le1+\sum(U_a+D_a)$, of $D_a\le U_a+\mathbf 1[a<M_0]$, or of $n\le4+2\log_2\frac T{Y_Q}+2\sum U_a$.
   - **Prop. 3.3, moments.** The largest ratio to the bound is $0.033$.
   - **Prop. 3.4, Step 1.** The two pointwise inequalities $\#\{G:\lambda_G(x)\in(2^i,2^{i+1}]\}\le1+n_i(x)$ and $\Sigma_R(x)\le\sum_{i\le j(x)}2^{i+1}(1+n_i(x))$ never fail, at about $6.4\cdot10^4$ points. The largest ratio in the second is $0.46$.
   - **Prop. 3.2.** The ratio $\int(\sum q^2\Lambda\chi)^{r'}w/\int\Sigma_R^{r'}w$ is at most $2.9\cdot10^3$ at $p=2.5$ (where $(32r')^{r'}\approx10^{11}$) and at most $13$ at $p=6$.
4. The numerics of B and of the earlier audits found no pair with (b_p) bounded and $C_{LT}$ large. This is consistent with Theorem 3, which is a proof and not only evidence.

## 7. What must be audited, and remaining gaps

**Load-bearing new step.** Lemma 1 (C-1), especially:
- the chain property $\Lambda_{Q''}>2\Lambda_{Q'}$ (step 1);
- the use of $\eta_{Q_2}<2\eta_{Q_0}$ inside a class (step 3).

**Re-derived from constructor B.** The hostile audit of B covered §1–§3 when this file was written. B's §4 and §7 were not yet audited.
- Lemma 3.1 and Prop. 3.2 (B 4.3, 4.7).
- Prop. 3.3 (B 7.1): the count $D_a\le U_a+\mathbf 1[a<M_0]$ is corrected here, and $A_t$ changes from $3+\dots$ to $4+\dots$. Also check the exact form of Dubins' inequality.
- Prop. 3.4 (B 7.2): in particular the uniqueness argument in Step 1 and the use of (MT) on $Q\in\mathcal Q_i(R)$ in Step 3.

**Already verified inputs.**
- Theorem C and Theorem B (constructor A): VERIFIED.
- B's Theorems 1–3 and the bound on $C_{MS}$: VALID in the B audit, reconstructed in `blind_reconstruction_B.md`.

**Constants.** $c_1(p)$ is explicit but enormous. `code_C/constants.py` gives about $2.5\cdot10^{37}$, $9.3\cdot10^{19}$, $1.9\cdot10^{12}$ and $9.0\cdot10^{8}$ at $p=2.5,3,4,6$. Sharp constants and the exact $p$-dependence are not addressed.

**Open side questions (not needed for N004).**
- Is (B5) needed for M1 and M2?
- Is $K_a$ bounded by a locally bounded function of the (b_p) constants at the threshold $a=\frac1{p-1}$? In the spine family it stays bounded there.
- Does the scale-invariant bound $K_a\le C_{B1}^a\Phi(\kappa_3,\kappa_5)$ hold for some or all $a\le\frac1{p-1}$?

## References (as used)

- [NTV] F. Nazarov, S. Treil, A. Volberg, J. Amer. Math. Soc. 12 (1999) 909–928.
- Constructor A (this folder): Theorems B, C and Corollary C.1, VERIFIED in `AUDIT.md`.
- Constructor B (this folder): Theorems 1–3 (VALID in `audit_hostile_B.md`); Lemma 4.3 and Props. 4.7, 7.1, 7.2, re-derived here as Lemma 3.1 and Props. 3.2–3.4.
- `blind_reconstruction_B.md`, Lemma 5: the Doob-decomposition proof of the $C_{MS}$ bound (Prop. 2.1).
- [Du] L. E. Dubins, Rises and upcrossings of nonnegative martingales, Illinois J. Math. 6 (1962) 226–241. Hypotheses: nonnegative supermartingale, deterministic $M_0$.
- [Bu] D. L. Burkholder, Sharp inequalities for martingales and stochastic integrals, Astérisque 157–158 (1988) 75–94: the square-function inequality with constant $s^*-1$. Any filtration, real martingales.
- Doob's maximal inequality, for dyadic martingales under a locally finite measure.
- [Vu16], [Vu17]: E. Vuorinen, as in NOTE §3.

## Post-audit fix (applied by the coordinator, 2026-12-07 04:57 PT; from `audit_hostile_C.md`)
- **Prop. 2.1, step 1.** The ± labels on the two halves are flipped; swap them. The drift and everything downstream are unchanged.

