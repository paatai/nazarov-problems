# N004 — Hostile audit of constructor B (with literature-novelty duty)

Curated by Paata Ivanisvili

Role: hostile auditor. Audited version: `constructor_B.md` as of 2026-12-07 11:51 UTC (final save of that session), with code in `code_B/`.
Scratch code of this audit: `code_auditB/`. Conventions: those of `constructor_B.md` §0 (they agree with NOTE §2; its (LT_p) has no factor $\frac14$, which changes $C_{LT}$ by $4^{-r'}$ only). Throughout $p>2$, $r=p/2$, $r'=p/(p-2)$, $X_I=\langle v\rangle_I$, $Y_I=\langle w\rangle_I$, $\Lambda_I=X_IY_I$, $\eta_I=X_IY_I^{p-1}$.

Status of this file: COMPLETE (all duties done; verdict table in §9).

---

## 1. Theorem 1 (quadratic $A_p$ = maximal testing), Lemma 1.2

**Identity (1.1).** Both sides equal $\sum_Qb_QY_Q^2|Q|\langle gv\rangle_Q$, because $w(Q)=Y_Q|Q|$. With $b_Q=a_Q^2$ the quadratic inequality is $\|\sum_Qb_QY_Q^2\chi_Q\|_{L^r(v)}\le[w,v]_{p,p}^2\|B\|_{L^r(w)}$. The definition of $[w,v]_{p,p}$ is Vuorinen's $[\sigma,w]_{p,q}$ with input weight $\sigma=w$, output weight $v$, $q=p$ (checked against NOTE §3). Correct.

**Lemma 1.2 (dyadic Sawyer testing for $\mathcal M(g\sigma)=\max_{Q\in\mathcal Q,Q\ni x}\lambda_Q\langle g\sigma\rangle_Q$).** Checked step by step.
- Step 1: maximal elements of a finite family of dyadic intervals are disjoint, so $\Omega_k=\{\mathcal M>a^k\}$ is the disjoint union of $\mathcal Q_k$.
- Step 2: disjointness of the sets $E_k(Q)=Q\setminus\Omega_{k+1}$ is correct. For very negative $k$ the families stabilize, $\Omega_{k+1}=\Omega_k$, and $E_k(Q)=\emptyset$, so the sum over $k\in\mathbb Z$ causes no trouble.
- Step 3: $a^{(k+1)t}<a^t(\lambda_Q\langle\sigma\rangle_Q)^t(\langle g\rangle^\sigma_Q)^t$ for $Q\in\mathcal Q_k$, and $\sigma(Q)>0$ there. A given $Q$ may lie in several $\mathcal Q_k$; $c_Q$ sums over them. Correct.
- Step 4: for $Q\subseteq R$ and $x\in E_k(Q)$, $Q$ itself is admissible in the testing maximal function on $R$. So $\sum_{Q\subseteq R}c_Q\le\int_R(\cdots)^tu\le A\sigma(R)$. Correct.
- Step 5: the Carleson embedding with constant $A(t')^t$ (layer cake, maximal intervals, Doob for the $\sigma$-martingale on $R_0$). Correct.
- Step 6: every bound holds for each $a>1$, so $a\downarrow1$ is legitimate. Constant $t'$. Correct.

This is the standard Sawyer argument (Sawyer 1982, dyadic form). The only hypothesis used is the local testing inequality on dyadic subintervals of $R_0$, for a finite family. Positivity of $\lambda_Q$ enters only through $\lambda_Q\ge0$.

**Upper bound** $[w,v]_{p,p}^{2r'}\le r^{r'}C_{MT}$.
- Reduction to one $R_0$: for finitely supported $(a_Q)$ the functions on both sides restricted to a maximal support interval $R_0$ involve only $Q\subseteq R_0$, and the $p$-th powers add. Correct.
- Duality in $L^r(v)$ with $g\ge0$ supported in $R_0$; (1.1); the pointwise bound $\sum_Qb_Q\chi_QY_Q\langle gv\rangle_Q\le B\cdot\mathcal M(gv)$; Hölder. Correct.
- Lemma 1.2 with $t=r'$, $t'=r$, $\lambda_Q=Y_Q$, $\sigma=v$, $u=w$: the testing maximal function of the subfamily is $\le\mathcal M_R$, so $A=C_{MT}$ is admissible. This gives $[w,v]_{p,p}^2\le rC_{MT}^{1/r'}$. Correct.

**Lower bound** $\big(\frac{1-2^{1-r'}}{2^{r'}}\big)^{r'}C_{MT}\le[w,v]_{p,p}^{2r'}$.
- $b_R$ is a convergent geometric series because $r'-1=\frac2{p-2}>0$. $B=\sum_kc_k\chi_{\Omega_k}$. Correct.
- $B(x)=\sum_{k\le k_x}2^{k(r'-1)}=2^{k_x(r'-1)}/(1-2^{1-r'})\le(1-2^{1-r'})^{-1}\mathcal M^{(m)}(x)^{r'-1}$, and $(r'-1)r=r'$. Correct.
- Pairing: (1.1) with $g=\chi_R$ gives $\sum_Qb_Qw(Q)\Lambda_Q$; upper bound by Hölder and the quadratic inequality; lower bound $\sum_k2^{kr'}w(\Omega_k)\ge2^{-r'}I_m$ (since $\mathcal M^{(m)}\le2^{k_x+1}$). Correct.
- Algebra: $2^{-r'}I_m\le[w,v]^2(1-2^{1-r'})^{-1}I_m^{1/r}v(R)^{1/r'}$ gives $I_m\le\big(2^{r'}/(1-2^{1-r'})\big)^{r'}[w,v]^{2r'}v(R)$. This is the stated constant. Monotone convergence in $m$. Correct.
- Remark 1.3 (weak type): with $B=\chi_\Omega$ the same pairing gives $\lambda w(\Omega)\le[w,v]^2w(\Omega)^{1/r}v(R)^{1/r'}$. Correct.

**Verdict on Theorem 1: VALID.** It coincides with the earlier audit's §4.1 claim (`audit_hostile.md`), with the sharper constant $r^{r'}$ instead of $(2r)^{r'}$ (the earlier audit used ratio-2 level sets; letting $a\downarrow1$ removes the 2). Constructor B claims no novelty for it.

## 2. Theorem 2 (family testing ⇒ maximal-function testing), Lemma 2.1, Corollary 2.2

**Theorem 2**, $C_{MS}\le8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}\widetilde C_{A2}$, for every $1<p<\infty$. Checked step by step.
- Principal intervals: standard stopping construction inside $\mathcal D_m(R)$; the sets $E_F$ partition $R$ and are unions of finest intervals.
- Fact (a), $M^{(m)}v\le2X_F$ on $E_F$. For $x\in E_F$ every $Q\ni x$ in $\mathcal D_m(R)$ is comparable with every $F_j$. Let $j$ be the largest index with $Q\subseteq F_j$. If $j=J$, then $X_Q\le2X_F$, since otherwise $Q$ lies in a child of $F$ that contains $x$. If $j<J$, then $Q\supsetneq F_{j+1}$, $\pi(Q)=F_j$ (a child of $F_j$ containing $Q$ would contain $x$, hence equal $F_{j+1}\subsetneq Q$), so $X_Q\le2X_{F_j}<X_{F_{j+1}}\le X_F$. Correct.
- The multiplier $L$ has coefficients $\epsilon_Q\in\{0,\pm1\}$, finitely many nonzero, all $Q\subseteq R$: admissible in $\widetilde C_{A2}$ with $J=R$.
- Fact (b): the chain of principal intervals containing $x$ has generations $0,\dots,J$. The intervals $Q\ni x$ of the sum split into the ranges $F_{j+1}\subsetneq Q\subseteq F_j$ (sign $(-1)^j$) and $Q_m(x)\subsetneq Q\subseteq F_J$ (sign $(-1)^J$, since $x\in E_F$ forces $\pi(Q)=F$). Formula (0.1) holds: $(u,h_I)h_I(x)=\langle u\rangle_{I_x}-\langle u\rangle_I$ with this normalization of $h_I$. Correct.
- Fact (c): for $J\ge1$ the last two terms combine to $(-1)^{J-1}(2X_F-X_{F_{J-1}}-X_{Q_m(x)})$. The first $J-1$ terms are bounded by $X_{F_{J-1}}-X_R\le X_{F_{J-1}}$. With $X_{F_{J-1}}<X_F/2$ and $X_{Q_m(x)}<X_F/4$ this gives $|L(x)|>\frac34X_F$. For $J=0$ it is immediate. Correct. (The alternating signs are essential: with constant signs the telescoping sum is $X_{Q_m(x)}-X_R$, which carries no information about $X_F$.)
- Summation: on $E_F\setminus D_F$ (finest intervals $Q$ with $X_Q\ge X_F/4$), $X_F^{p'}w(Q)\le4^{p'}X_Q^{p'-1}Y_Qv(Q)=4^{p'}\eta_Q^{1/(p-1)}v(Q)\le4^{p'}C_{B1}^{1/(p-1)}v(Q)$, using $p'-1=\frac1{p-1}$. On $D_F$, $X_F^{p'}w(D_F)\le(4/3)^{p'}\int_{D_F}|L|^{p'}w$. Summing over the disjoint $E_F$ and using $\int|L|^{p'}w\le\widetilde C_{A2}v(R)$ gives the claim. Correct.
- The symmetric statement for $C_{MS*}$ (roles $(v,p')\leftrightarrow(w,p)$): the (B1) term becomes $Y_Q^pv(Q)=\eta_Qw(Q)\le C_{B1}w(Q)$, giving $8^pC_{B1}+(8/3)^p\widetilde C_{A1}$. Correct.

**Lemma 2.1**, $\widetilde C_{A2}^{1/p'}\le\frac{\beta_p}2C_{B3}^{1/p'}+\frac14C_{B5}^{1/p'}$. Checked.
- Duality: $\int L_\sigma fw=\sum_I\sigma_I(v,h_I)(fw,h_I)$ and $(v,h_I)(fw,h_I)=\frac14|I|\Delta_Iv\,\Delta_I(fw)$.
- Splitting (2.1) of constructor A with $u=w$; $|I|H^w_I|D^w_If|=2\int_I|d^w_If|w$.
- First part: Cauchy–Schwarz in $\ell^2$, Hölder, (B3), Burkholder ($\beta_p$, initial term dropped). Second part: $|I||\Delta_Iv||\Delta_Iw|\langle|f|\rangle^w_I=|p_Iq_I|X_I\int_I|f|w$, then Hölder and (B5). Correct. This is constructor A's Theorem B(c) without the ancestor term, as stated.

**Corollary 2.2** (two-weight bound for the dyadic maximal operator, every $1<p<\infty$). Lemma 1.2 with $\lambda\equiv1$, $t=p'$, $A=C_{MS}$; finite families in one dyadic interval; the passage to all of $\mathbb R$ splits $(-\infty,0)$ and $[0,\infty)$ (disjoint supports), then monotone convergence. Correct. Wording fix (optional): say explicitly that finite families are first split between the two half-lines, since Lemma 1.2 is stated inside one $R_0$.

**Verdict: Theorem 2 VALID; Lemma 2.1 VALID; Corollary 2.2 VALID** (optional wording fix above).

## 3. Theorem 3 (= M1) and Corollary 3.1

**Theorem 3.** Pointwise step: $Y_Q\le(C_{B1}/X_Q)^{1/(p-1)}$ gives $(X_QY_Q)^{r'}\le C_{B1}^{r'/(p-1)}X_Q^{r'(p-2)/(p-1)}$, and $r'\frac{p-2}{p-1}=\frac p{p-1}=p'$. So $\mathcal M_R^{r'}\le C_{B1}^{r'/(p-1)}(M_Rv)^{p'}$ pointwise and $C_{MT}\le C_{B1}^{r'/(p-1)}C_{MS}$. Then Theorem 1 (upper bound), Theorem 2 and Lemma 2.1. Every step is correct. Hypotheses used: (B1), (B3), (B5) only, as claimed.

Scaling check (redone): under $v\to sv$, $w\to tw$ both sides scale like $(st^{p-1})^{2/(p-2)}$ (the exponent of $C_{B1}$ on the right is $\frac{r'+1}{p-1}=\frac2{p-2}$; $C_{B3},C_{B5}$ scale like $(st^{p-1})^{1/(p-1)}$).

Linear form (addition of this audit, follows from the stated bound by Young's inequality): with $K:=C_{B1}^{1/p}+C_{B3}^{1/p'}+C_{B5}^{1/p'}$,
$$[w,v]_{p,p}\le r^{1/2}C_{B1}^{\frac1{2(p-1)}}C_{MS}^{\frac{p-2}{2p}}\lesssim_pK .$$
Indeed $C_{MS}^{1/p'}\le8C_{B1}^{1/p}+\frac83\widetilde C_{A2}^{1/p'}\lesssim_pK$, and $C_{B1}^{1/(2(p-1))}C_{MS}^{(p-2)/(2p)}\le K^{\frac p{2(p-1)}}K^{\frac{p-2}{2(p-1)}}=K$. So in the normalization of constructor A's Theorem C, $[w,v]_{p,p}$ is dominated linearly by the (b_p) constants.

**Verdict on Theorem 3 (M1): VALID.**

**Corollary 3.1** (with constructor A's Theorem C / Corollary C.1, both VERIFIED in `AUDIT.md`): for $p>2$, (b_p) ⇒ (E_p) quantitatively iff (b_p) ⇒ (LT_p) quantitatively. The logic is correct: Corollary C.1 says (b_p) suffices iff M1 and M2, and M1 now holds. By the linear form above, Theorem C becomes, for pairs with (b_p),
$\mathfrak N\approx_pC_{B1}^{1/p}+C_{B2}^{1/p}+C_{B3}^{1/p'}+C_{B4}^{1/p}+C_{B5}^{1/p'}+C_{LT}^{(p-2)/(2p)}$; the last bullet of Corollary 3.1 ("(b_p) constants") is correct only in this normalization, and absorbing $[w,v]_{p,p}$ needs the linear form above. **Verdict: VALID WITH FIX** (wording: state the normalization; conditional only on the already verified Theorem C).

## 4. Constructor B §4 (partial results toward M2)

**Proposition 4.1.** Checked step by step. The convexity step is the mean value theorem along the chain ($s=r'\ge1$, $F$ nondecreasing up the chain). Hölder uses $(r'-1)/r'=1/r$, and $\Theta<\infty$ for finite families. Key identity: $a_Iv(I)^{1/r}w(I)^{1/r'}=q_I^2|I|X_I^{1+2/p}Y_I^{2(p-1)/p}=q_I^2\eta_I^{2/p}v(I)$. Bootstrap: $\Theta\le r'K\Theta^{1/r}$ gives $\Theta\le(r'K)^{r'}$. **VALID.**

**Lemma 4.2.** Step 1: $c_I\langle h\rangle^u_I\le\inf_I(\mathcal C\,M^uh)$. Step 2: the Carleson lemma by layer cake; the maximal intervals with $\inf F>s$ are disjoint and lie in $\{F>s\}$. Step 3: Doob, $\|M^uh\|_{L^{t'}(u)}\le t\|h\|_{L^{t'}(u)}$. **VALID.**

**Lemma 4.3.** Checked:
- A child $G'$ of $G$ has its dyadic parent in $\mathrm{cor}(G)$, so $Y_{G'}\le2\cdot2Y_G$.
- At a.e. point of $G$ outside the children, every dyadic interval through the point lies in $\mathrm{cor}(G)$, so $w\le2Y_G$ by Lebesgue differentiation.
- For $I\in\mathrm{cor}(G)$, each child of $I$ is either in $\mathrm{cor}(G)$ or a child of $G$ (it cannot lie strictly inside a child, since that child would contain $I$). Hence $\langle\tilde w\rangle_{I_\pm}=\langle w\rangle_{I_\pm}$.
- Bessel with $|(u,h_I)|^2=\frac{|I|}4|\Delta_Iu|^2$. Also $\int_{I_0}\tilde w=w(I_0)$, because $I_0\in\mathrm{cor}(G)$ is a union of children and remainder.
- Constant $2\cdot4\cdot4=32$.

**VALID.** Numerics (`code_auditB/check_sec47.py`): the maximum ratio is 11.41 over 300 random cascades of depth 10 and over a hill-climb at depth 8 (bound 32).

**Proposition 4.4.** Checked: $m_1\le w(J)$; $D<\frac12Y_G\sum|G'|\le\frac12w(G)$; $\theta U+D\le\frac{1+\theta}2w(G)$; $\sum_{k\ge1}m_k\le\frac2{1-\theta}w(J)$; $32(1+\frac2{1-\theta})\theta^{\kappa_0}\le\frac{96}{1-\theta}$. Lemma 4.2 is applied with $\alpha_I=q_I^2\theta^{\kappa^\uparrow_R(I)}$ (absolute exponent, so $\theta^{\kappa_0}\le1$ is what is needed) and $c_I=\Lambda_I\theta^{-\kappa^\uparrow_R(I)}$. **VALID.**

**Corollary 4.5.** Checked:
- With $Y_{I_\pm}=Y_I(1\pm q_I/2)$, the contribution of $I$ to the entropy is $w(I)\phi(q_I/2)$.
- $\phi(a)=\frac12[(1+a)\log(1+a)+(1-a)\log(1-a)]=\sum_{k\ge1}\frac{a^{2k}}{2k(2k-1)}\ge\frac{a^2}2$, since the second derivative of the bracket is $2/(1-a^2)$.
- At infinite depth, the depth-$n$ sum equals $\int_Jw_n\log(w_n/Y_J)\le\int_Jw\log(w/Y_J)$ by conditional Jensen, which is the needed direction.
- So $(q_I^2)$ is $w$-Carleson with constant $8[w]_{\rm Ent}$. Lemma 4.2 with $c_I=\Lambda_I$ gives the claim.
- Fujii–Wilson remark: for $\lambda\ge Y_J$, $\{M_Jw>\lambda\}$ is a disjoint union of maximal intervals with averages in $(\lambda,2\lambda]$. So $|\{M_Jw>\lambda\}|\ge w(\{w>\lambda\}\cap J)/(2\lambda)$, and integrating in $\lambda$ gives $\int_Jw\log^+\frac w{Y_J}\le2\big(\int_JM_J(w\chi_J)-w(J)\big)$. Hence $[w]_{\rm Ent}\le2[w]^{FW}_{A_\infty}$.

**VALID** (the last sentence is conditional on Theorem C, which is VERIFIED).

**Remark 4.6 (the penalized route (MT$^\uparrow_\theta$) cannot prove M2).** Checked:
- The corona tops along the spine are $I_0,I_2,I_4,\dots$. The right halves, where $Y=0$, are down-children. So $\kappa^\uparrow_R(S)=\lfloor m/2\rfloor$.
- $\Lambda_S^{r'}w(S)/v(R)=a^{r'-1}b^{r'+1}=\eta_S^{2/(p-2)}$.
- The (LT_p) ratio at $J=I_k$ is in fact $\le(4/3)^{r'}\eta_S^{2/(p-2)}$, since $\sum_{i=k}^{m-1}4ab\,4^{i-m}\le\frac43ab$. The stated $(16/3)^{r'}$ is a valid, weaker bound.
- **Fix (minor, needed):** the pair vanishes off $S$, but NOTE §2 requires weights positive a.e.
  - Use $(v+\varepsilon,w+\varepsilon)$ with $0<\varepsilon\le10^{-3}\min(a,b)2^{-m}$. The spine corona tops are unchanged, every listed constant changes by a bounded factor, and $C^\uparrow_{MT,\theta}\ge c\,\eta_S^{2/(p-2)}\theta^{-r'\lfloor m/2\rfloor}$ still.
  - Numerics, $a=b=1$, $\varepsilon=10^{-3}2^{-m}$, $m=4,\dots,12$, at $p=3$: $C_{B1}=1$, $C_{B2}\le1.54$, $C_{B3}\le1.25$, $C_{B4}\le64$ ($=4^p\eta_S$ in the limit), $C_{B5}\le8$, $C_{LT}\le2.37$, $C_{MT}=1$, all constant in $m$. The tops are $\{0,2,\dots,m\}$, and the lower bound for $C^\uparrow_{MT,0.7}$ grows by the factor $0.7^{-3}$ per up-corona ($8.5\to613$). The picture at $p=4$ is the same.
  - The same perturbation is needed in the first remark after Proposition 4.7 ($v=H\chi_E$).

**VALID WITH FIX.**

**Proposition 4.7.** Checked:
- Every $I\subseteq R$ lies in exactly one $\mathrm{cor}(G)$.
- For $y\in I\in\mathrm{cor}(G)$: $\lambda_G(y)\ge\Lambda_I$ and $M^wh(y)\ge\langle h\rangle^w_I$.
- The corona Carleson lemma follows from Lemma 4.3 applied to the maximal elements of $\{I\in\mathrm{cor}(G):\inf_IF>s\}$ (disjoint, in $\mathrm{cor}(G)$, inside $\{F>s\}$).
- Doob in $L^r(w)$ has constant $r'$. Duality in $L^{r'}(w)$ for the nonnegative function $\sum q_I^2\Lambda_I\chi_I$.
- Remarks: the $\epsilon^{-1}$ example is correct (after the perturbation above): $(Hb)^{r'}b/(H\epsilon)=(Hb^{p-1})^{2/(p-2)}/\epsilon$, (B3) is bounded by the unweighted square-function bound, and $C_{LT}=0$.

**VALID.**

**Lemma 4.8.** $g(\xi)=\xi-(1-2^{-\xi})/\ln2$ is convex with $g(0)=g'(0)=0$. Also $g(1)=1-\frac1{2\ln2}\approx0.2787<g(-1)=\frac1{\ln2}-1\approx0.4427$. The constraint $\int_G2^{-\xi}w=Y_G(\sum_{w(G')>0}|G'|+|{\rm rem}|)\le w(G)$ holds; children with $w(G')=0$ carry no $w$-mass. **VALID.**

**Lemma 4.9.** $d(u)=1+s(u-1)-u^s$ is convex with $d(1)=d'(1)=0$, so $d\ge k_s$ off $[\frac12,2]$. The bound $\int_Gu^sw\le w(G)+s(\int uw-w(G))-k_sw(\bigcup{\rm ch})$ and the telescoping in $j$ are correct. For $s\le\frac12$, $k_s\ge0.0858\,s$: both $(1-\frac s2-2^{-s})/s$ and $(1+s-2^s)/s$ are decreasing (concave numerators vanishing at 0), with values $0.0858$ and $0.1716$ at $s=\frac12$. Then $(T/Y_K)^s\le2$ and $2/0.0858\le24$. **VALID.**

**Corollary 4.10.** The proof is correct. But the statement is weaker than a one-line bound that needs no coronas. In the setting of the corollary, $q_I^2\le4$, and a point lies in at most $n$ intervals $I\subseteq J$ with $q_I\ne0$. So the (LT) integrand is $\le4n\,\mathcal M_J$ and
$$C_{LT}\le(4n)^{r'}C_{MT},$$
which is better than $(32r'(n+1))^{r'}C_{MT}$ for every $r'\ge1$. The "Consequence" holds with this simpler bound. **VALID** (correct but not informative beyond the trivial bound; suggest replacing it, or noting the trivial bound).

## 5. Constructor B §7 (Dubins' inequality, Propositions 7.1–7.2, the packing condition)

**Dubins' inequality, exact form used.** L. E. Dubins, *Rises and upcrossings of nonnegative martingales*, Illinois J. Math. 6 (1962), 226–241. Let $(M_k)_{k\ge0}$ be a nonnegative supermartingale and $0<a<b$. Then the number $U$ of completed upcrossings of $[a,b]$ satisfies
$$P(U\ge k)\le\Big(\frac ab\Big)^k\,E\min\Big(1,\frac{M_0}a\Big),\qquad k\ge1.$$
Here $M_0$ is the constant $1/Y_Q$, and $(M_k)=(1/\langle w\rangle_{I_k(x)})$ is a nonnegative supermartingale under $P_Q=w\,dx/w(Q)$. It is a martingale when no child has zero $w$-mass; in general a supermartingale, which suffices. With $b=\sqrt2a$ this is the stated $2^{-k/2}\min(1,M_0/a)$. Correct.

**Cap (item 1 of §7.1).** $Y_I^{p-2}=\eta_I/\Lambda_I<C_{B1}/\lambda$ and $Y_G\le2Y_I$ on $\mathrm{cor}(G)$. Correct.

**Proposition 7.1.** Checked step by step.
- For each counted start $G_k$ that has a following start $G_k'$, the process goes from $m=M_{G_k}$ to a value outside $[m/2,2m]$. Upward exit: some $a\in\mathbb A\cap[m,\sqrt2m)$ has $[a,\sqrt2a]\subseteq[m,2m]$. Downward exit: some $a\in\mathbb A\cap[m/2,m/\sqrt2]$ works. At time $G_k$ the process is $\le a$ (resp. $\ge\sqrt2a$), so by the alternating stopping-time count a crossing of $[a,\sqrt2a]$ completes in $(G_k,G_k']$. These time intervals are disjoint, and $a\ge m/2\ge1/(2T)$. So $n^T_Q\le1+\sum_{a\ge1/(2T)}(U_a+D_a)$. Correct.
- **Error (minor):** the claim $D_a\le U_a+\mathbf 1[M_0\ge\sqrt2a]$ is false when $a<M_0<\sqrt2a$. Example: $M_0=1.2a$, $M_1=1.5a$, $M_2=0.9a$ completes a downcrossing with no upcrossing. The correct bound is $D_a\le U_a+\mathbf 1[M_0>a]$, since the first completed crossing is a downcrossing only if $[\sqrt2a,\infty)$ is hit before $(0,a]$, which needs $M_0>a$. The count of $a\in\mathbb A$ with $\frac1{2T}\le a<M_0$ is $\le3+2\log_2\frac T{Y_Q}$, so
$$n^T_Q\le4+2\log_2\tfrac T{Y_Q}+2\sum_{a\in\mathbb A,\,a\ge1/(2T)}U_a .$$
  - **Fix:** replace $A_t$ by $A_t+1=4+2\gamma_t^{1/t}\big(3+\frac1{1-2^{-1/(2t)}}\big)$, so $A_1\le35$. The rest of the proof (moments via $EU^t=\sum(k^t-(k-1)^t)P(U\ge k)$, Minkowski, the count of $a\le M_0$ and the geometric tail $a>M_0$) is correct, and the final bound $\le A_t(1+\log_2\frac T{Y_Q})$ follows with the new $A_t$, since $4+2L\le4(1+L)$ and $3+2L+c\le(3+c)(1+L)$.
  - Numerics (`check_sec47.py`, 24 random cascades of depth 8, $T/Y_Q\in\{1,8,10^3\}$, every path and every $a$): the stated downcrossing bound fails in 735 cases. The corrected bound and the pathwise count inequality never fail. The moment ratio with the corrected $A_t$ is $\le0.045$.

**VALID WITH FIX.**

**Endpoint claim $K_{2/(p-2)}\le\frac{4^{r'}}{1-2^{-r'}}C_{MT}$.** Checked:
- The $\mathcal Q^*$-intervals through $x$ are nested, and their levels $i$ are strictly increasing inward.
- With $i(Q)$ the largest admissible $i$, $\Lambda_Q\le2^{i+1}$, so even $\frac{2^{r'}}{1-2^{-r'}}$ suffices.
- Identity $\eta_Q^{2/(p-2)}v(Q)=\Lambda_Q^{r'}w(Q)$.

**VALID.** The monotonicity of $K_a/C_{B1}^a$ in $a$ holds because $\eta_Q/C_{B1}\le1$. The "[proved]" growth bound $X_{Q_k}/X_{Q_m}\ge2^{\lfloor(k-m)/2\rfloor\frac{p-1}{p-2}}(\eta_{Q_m}/C_{B1})^{1/(p-2)}$ is correct: $\Lambda$ at least doubles every two $\mathcal Q^*$-steps, and $X^{p-2}=\Lambda^{p-1}/\eta$.

**Proposition 7.2.** Checked step by step.
- Step 1: if $\lambda_G(x)\in(2^i,2^{i+1}]$, then $Y_G<T_i$ and the witnessing $I\subseteq Q_i(x)$. Either $G\subseteq Q_i(x)$, or $Q_i(x)\in\mathrm{cor}(G)$ by convexity of coronas, and the latter $G$ is unique. Also $i\le j(x)$, $\sum_{i\le j}2^{i+1}<4\mathcal M$, and $T_i>2Y_{Q_i(x)}$, which is the hypothesis $T\ge Y_Q$ of Prop. 7.1.
- Step 2: $\log_2\frac{T_i}{Y_R}=1+\frac{\log_2(C/\eta_R)+\log_2(\Lambda_R/2^i)}{p-2}$. Summing $2^{i_R-k}\big(2+\frac{L_C+k+1}{p-2}\big)$ over $k\ge0$ gives $\le2\Lambda_R\,\ell(\eta_R/C)$. Then $\Lambda_R^{r'}w(R)=\eta_R^{2/(p-2)}v(R)$ and $\eta_R\le C$.
- Step 3:
  - Hölder with weights $2^{i\varepsilon}$ gives $c_\varepsilon=(1-2^{-\varepsilon r})^{-(r'-1)}$, since $r'/r=r'-1$.
  - On $Q\in\mathcal Q_i(R)$, $\mathcal M=\mathcal M_Q$, because every $J\supsetneq Q$ has $\Lambda_J\le2^i<\Lambda_Q$. So (MT) applies on $Q$.
  - $\Lambda_Q\le4\Lambda_{\hat Q}\le2^{i+2}$, which gives $1+\log_2\frac{T_i}{Y_Q}\le\ell(\eta_Q/C)$.
  - $2^{i(1-\varepsilon)r'}<\Lambda_Q^{(1-\varepsilon)r'}$, and $\frac{2(1-\varepsilon)}{p-2}-a=\frac{2\varepsilon}{p-2}$.
  - Each $Q\in\mathcal Q^*(R)$ lies in at most two $\mathcal Q_i(R)$.
- The final constant $3^{r'-1}[\dots]$ matches. $c_p,c_{p,\varepsilon}<\infty$ because a positive power of $s$ beats a power of $\log(1/s)$.

**VALID** (with the corrected $A_t$, $A_{r'}$ of Prop. 7.1).

**Summary of §7.** (b_p) + (P$_a$) for some $a<\frac2{p-2}$ ⇒ (MT$\Sigma$) ⇒ (LT_p) is proved, with explicit constants after the $A_t$ fix. With Theorem C (VERIFIED), this gives (b_p) + (P$_a$) ⇒ (E_p). (P$_a$) itself is open.

## 6. Numerics rerun (evidence only)

All code is in `code_auditB/` and written independently of `code_B/` (evaluator `ev.py`).

| Check | Setting | Result (bound) |
|---|---|---|
| Theorem 2 per $R$ | random, antisymmetric and spiky pairs, $p\in\{2.5,3,4,6\}$, depth 8, 36 pairs per $p$ | ratio $\le0.134$ (1) |
| Lemma 2.1 | same | $\le0.448$ (1) |
| Facts (a), (c) of Theorem 2 | every leaf | hold |
| Theorem 1 lower bound, explicit $b$ of the proof | same | ratio $\ge5.27$ ($\ge1$) |
| Theorem 1 upper bound, L-BFGS lower estimate of $[w,v]^2$ | same | $\le0.803$ (1) |
| Theorem 3 | same | $\le0.012$ (1) |
| $C_{MT}\le C_{B1}^{r'/(p-1)}C_{MS}$ | same | holds |
| Theorem 2 adversarial: max of $C_{MS}$/(its bound) | evolution strategy, depths 7 and 9, all four $p$ | $\le0.083$ (1) |
| Theorem 3 adversarial: max of $C_{MT}$/(its bound) | same | $\le0.081$ (1) |
| Lemma 4.3 | 300 cascades (depth 10) and hill-climb (depth 8) | $\le11.41$ (32) |
| Remark 4.6, perturbed pair | $m=4..12$, $p=3,4$ | (b_p), $C_{LT}$, $C_{MT}$ constant in $m$; penalized constant $\times\theta^{-r'}$ per up-corona |
| Prop. 7.1 | 24 cascades, depth 8, every path | stated downcrossing bound fails (735 cases); corrected bound and the count inequality hold; moments $\le0.045\times$ the bound |

Remark on constructor B's code: `code_B/conds.py::testing_max` (documented "max over R (level < n)") and the $C_{MT}$ loop in `code_B/verify_thm.py` skip the leaf-level intervals $R$. For step weights these intervals are legitimate, and they contribute $\max_{\rm leaves}\eta^{2/(p-2)}$.
- So the reported $C_{MT}$ values are underestimates. Example: on a random pair at $p=2.5$, my evaluator found the Theorem-1 upper ratio $1.006$ with the same omission and $\le0.803$ after including the leaves.
- Consequences: the Theorem-1 checks in `verify_thm.py` are conservative (a smaller $C_{MT}$ in the denominator). The tabulated normalized $C_{MT}$ values and the "$C_{MT}\le2$ only" searches use the underestimate. No proof is affected, and the qualitative "no growth" readings stand.

## 7. Killer duty: (P$_a$), M2, M2′

Target: weights with (b_p) for which (P$_a$) fails for every $a<\frac2{p-2}$, or for which (LT_p) fails. No counterexample was found. Findings:

**7.1 What a counterexample to (P$_a$) for all $a<\frac2{p-2}$ must look like [proved reductions].**
- $K_a/C_{B1}^a$ is nonincreasing in $a$, and $K_{2/(p-2)}\le cC_{MT}<\infty$ under (b_p) (Theorem 3 and the endpoint claim). So the $\mathcal Q^*$-intervals must carry small $\eta$.
- Let $V_j$ be the normalized $v$-mass of the $\mathcal Q^*(R)$-intervals with $\eta_Q/C_{B1}\in(2^{-j-1},2^{-j}]$. We need $\sum_j2^{-2j/(p-2)}V_j<\infty$ and $\sum_j2^{-ja}V_j=\infty$ for every $a<\frac2{p-2}$, e.g. $V_j\approx2^{2j/(p-2)}j^{-2}$. So a $v$-typical point must lie in about $2^{2j/(p-2)}j^{-2}$ intervals of $\mathcal Q^*(R)$ at $\eta$-level $2^{-j}$.
- Along the path of a point, $\Lambda$ at least doubles every two $\mathcal Q^*$-steps. With $\eta$ frozen at $\eta_0$, $X^{p-2}=\Lambda^{p-1}/\eta_0$ and $Y^{p-2}=\eta_0/\Lambda$. So $\langle v\rangle$ grows and $\langle w\rangle$ decays geometrically in the number of steps: $v$ concentrates on the chain while $w$ leaves it.

**7.2 Concentrated plateaus are killed by (B3) [computation].**
- If $v$ concentrates along a chain $Q_1\supsetneq Q_2\supsetneq\cdots$, the $w$-mass leaving at step $k$ sees a Haar coefficient of $v$ of size $\gtrsim X_{Q_k}$. So $C_{B3}v(R)\gtrsim\sum_kX_{Q_k}^{p'}(w(Q_k)-w(Q_{k+1}))\approx\sum_k\eta_{Q_k}^{1/(p-1)}v(Q_k)$, using $X^{p'}w(Q)=\eta^{1/(p-1)}v(Q)$. This re-derives constructor B's heuristic.
- With $N\approx2^{2j/(p-2)}j^{-2}$ steps at $\eta\approx2^{-j}$: since $\frac1{p-1}<\frac2{p-2}$, the (B3) cost is $\approx2^{j(\frac2{p-2}-\frac1{p-1})}j^{-2}\to\infty$.
- The same computation disposes of the natural route to "(LT_p) fails while (MT) holds", namely nested plateaus with $\sum_k\eta_k^{2/(p-2)}<\infty=\sum_k\eta_k^{2/(p-2)}\log^{r'}(1/\eta_k)$. That route forces $\sum_k\eta_k^{1/(p-1)}=\infty$, i.e. $C_{B3}=\infty$.

**7.3 Small jumps do not help [computation + numerics].**
- Many dyadic levels with relative jumps $d\ll1$ per $\mathcal Q^*$-step lower the (B3) charge to $\approx d^{p'/2}\eta^{1/(p-1)}v(Q)$. But $v$ then cannot concentrate: the chain child keeps the fraction $(1+d/2)/2$ of the $v$-mass. If the mass is spread over branching chains, one is in a diffusion regime where both the number of $\Lambda$-record doublings and the (B3) charge are scale invariant.
- For (LT) itself small jumps are worse: per corona the (LT) integrand is $\approx d\Lambda$, so $C_{LT}\propto d^{r'}$ against $C_{B3}\propto d^{p'/2}$, with $r'>1>p'/2$. A counterexample to M2 or M2′ needs saturated jumps.
- Numerics (`packing_audit.py`, my own $K_a$ evaluator). Self-similar family: left child $X(1+\alpha),Y(1-\beta)$, right child $X(1-\alpha),Y(1+\beta)$, with $\beta$ chosen so that $\eta$ is constant along left paths (the plateau mechanism in every subtree).
  - For $\alpha=0.6$, depths $8\to13$: normalized $K_a$ grows $1.73\to2.23$ ($p=3$) together with $C_{B3}$ ($6.2\to8.6$). The ratio $K_a/C_{B3}\approx0.26$–$0.28$ is stable.
  - For $\alpha=0.15$: $K_a\approx0.8$–$0.9$, $C_{B3}\approx1$, $C_{MT}\approx1.5$, while (B2), (B4), (B5), (LT) $\to0$.
  - $K_a$ hardly depends on $a\in[\frac1{p-1},0.95\cdot\frac2{p-2}]$ here, because the relevant $\mathcal Q^*$-intervals have $\eta\approx C_{B1}$.

**7.4 Constrained search.** Evolution strategy on cascades of depth 8, $p\in\{2.5,3,4,6\}$, maximizing normalized $K_a$ at the midpoint $a$ of $(\frac1{p-1},\frac2{p-2})$ under normalized $C_{B2..B5}\le10$:
- maximum $K_a/C_{B1}^a=2.80$, and $2.80$ at $a=\frac1{p-1}$;
- (B4) is the binding constraint;
- this is consistent with constructor B's $\le4.26$.

**7.5 Verdict of the killer duty.** No counterexample to (P$_a$), M2 or M2′. Every mechanism tried that inflates $K_a$ or $C_{LT}$ inflates (B3) at a comparable or faster rate. The evidence favors (P$_a$) for $a\in[\frac1{p-1},\frac2{p-2})$ and M2. All three remain OPEN.
- Caution on the route: (P$_a$) counts $\mathcal Q^*$-intervals with no weight for the jump sizes, while (LT) carries $q_I^2$. So (P$_a$), like (MT$\Sigma$), may be strictly stronger than M2. I found no instance where this matters.

## 8. Literature novelty

Searches (in addition to `audit_hostile.md` §5):
- arXiv API, title/abstract queries:
  - "quadratic" ∧ "two weight" ∧ maximal;
  - au:Kangas ∧ weight; au:Hänninen ∧ weight;
  - "martingale transforms" ∧ "two weight";
  - "quadratic A_p" ∨ "quadratic Muckenhoupt";
  - "Haar multipliers" ∧ weight;
  - "R-bounded" ∧ "two weight";
  - "two weight" ∧ "maximal function" ∧ martingale.
- Web searches: Reguera–Scurry joint estimates; quadratic $A_{p,q}$ vs maximal function and R-bounded averaging operators; Kangas two-weight; Lai–Treil; "uniformly bounded martingale transforms ⇒ maximal bound"; Beznosova–Reznikov Carleson sequences.
- Texts read or grepped:
  - Vuorinen (arXiv 1504.05759); Hytönen–Vuorinen (arXiv 1608.07199); Hänninen (arXiv 1404.6933);
  - Reguera–Scurry (arXiv 1109.2027); NTV 2008 (math/0702758); NTV 1999 (`data/src/P011`);
  - Beznosova–Chung–Moraes–Pereyra (arXiv 1602.02084); Lai–Treil (arXiv 1507.05570); Beznosova–Reznikov (arXiv 1201.0520);
  - Alexis–Luna-Garcia–Sawyer–Uriarte-Tuero (arXiv 2308.15739); Sawyer–Wick (arXiv 2308.10733, abstract).
- Two automatic search summaries claimed implications that the papers do not contain: "uniform martingale-transform bounds do not imply maximal bounds", attributed to 1602.02084, and "uniform Haar-multiplier bounds imply the maximal bound", attributed to math/0702758. Grep shows that 1602.02084 proves only the converse direction, and that math/0702758 mentions the maximal operator only when describing Sawyer's theorem. Both claims are discarded.

Findings:
1. **The quadratic $A_p$ already has a testing characterization.** Hänninen (arXiv 1404.6933, Theorem 1.3) characterizes $L^p_C(\sigma)\to L^q_D(\omega)$ bounds, $p\le q$, of positive dyadic operators $\sum_Q\lambda_Q\int_Qf\,d\sigma\,1_Q$ by direct and dual $L^\infty$ testing. Here the coefficients $\lambda_Q$ are positive operators between Banach lattices $C,D$, with $C,D^*$ having the dyadic Hardy–Littlewood property.
   - With $C=D=\ell^2(\mathcal D)$ and $\lambda_Q=|Q|^{-1}e_Q\otimes e_Q$, the operator norm is $\approx_p[w,v]_{p,p}$. The reverse direction uses the dyadic Stein inequality for the $w$-martingale.
   - Hytönen–Vuorinen treat a different mixed-norm operator $L^p(\sigma;\ell^2)\to L^p(\omega)$, $p\ge2$.
   - The 2023 Hilbert/Riesz papers use quadratic Muckenhoupt conditions but do not relate them to maximal operators.
2. **Theorem 1.** The upper bound is the two-weight form of the Fefferman–Stein duality argument ($L^{p/2}$-duality turns a square sum into a pairing with a maximal operator), plus Sawyer's testing theorem (Sawyer 1982, dyadic form for $\sup_Q\lambda_Q\langle\cdot\,\sigma\rangle_Q1_Q$). The scalar maximal-testing form $[w,v]^{2r'}_{p,p}\approx C_{MT}$ was not found stated. **PARTLY KNOWN** (routine method; a testing characterization of a different, vector-valued $L^\infty$ type is known via Hänninen).
3. **Theorem 2 / Corollary 2.2.** Not found.
   - NTV (1999, 2008) characterize the $p=2$ uniform estimate but state no maximal consequence.
   - Beznosova–Chung–Moraes–Pereyra prove the opposite direction (maximal bounds plus extra conditions ⇒ martingale transforms).
   - Reguera–Scurry show that a single operator (the Hilbert transform, measures vanishing on sets of positive measure) does not control the maximal operator. This is consistent with Theorem 2, which uses the sign family through a multiplier adapted to $v$.
   - **NEW AS FAR AS WE CAN TELL**, including $p=2$.
4. **Theorem 3 (M1).** Not found; independently reconstructed (blind reconstruction B in `AUDIT.md`). **NEW AS FAR AS WE CAN TELL.**
5. **Corollary 4.5.** The Carleson step is known. $[w]_{\rm Ent}$ is exactly the dyadic $RH_1$ constant, and "$(q_I^2)$ is $w$-Carleson ⟺ $w\in RH_1^d$" is Buckley's inequality: Buckley 1993 for doubling weights; Beznosova–Reznikov 2014, Theorem II.7, with constants comparable and no doubling. The entropy identity gives the explicit constant 8. The consequence (b_p) + $RH_1^d$ ⇒ (LT_p), and ⇒ (E_p) with Theorem C, was not found. **PARTLY KNOWN.**
6. **The rest.**
   - Corollary 4.10: trivial.
   - Prop. 7.1: a standard upcrossing argument (Dubins 1962) for the martingale $1/\langle w\rangle$.
   - Prop. 7.2, (P$_a$) and Remark 4.6: project-internal, new as far as we can tell.
   - Kangas: again no relevant work found.
   - P011-Q1: no resolution found.

## 9. Verdicts

| Item | Verdict | Novelty |
|---|---|---|
| Theorem 1 (with Lemma 1.2) | VALID (constant $r^{r'}$, sharper than the first audit's) | PARTLY KNOWN |
| Theorem 2 | VALID | NEW AS FAR AS WE CAN TELL |
| Lemma 2.1 | VALID | routine (constructor A's Theorem B(c), localized) |
| Corollary 2.2 | VALID (optional wording) | NEW AS FAR AS WE CAN TELL |
| Theorem 3 = M1 | VALID; linear form $[w,v]_{p,p}\lesssim_pC_{B1}^{1/p}+C_{B3}^{1/p'}+C_{B5}^{1/p'}$ added | NEW AS FAR AS WE CAN TELL |
| Corollary 3.1 | VALID WITH FIX (state the normalization of the last bullet) | new reduction |
| Prop. 4.1, Lemmas 4.2–4.3, Prop. 4.4, 4.7, Lemmas 4.8–4.9 | VALID | new partial results (routine tools) |
| Corollary 4.5 | VALID | PARTLY KNOWN (Buckley's inequality; consequence new) |
| Corollary 4.10 | VALID, but weaker than the trivial $C_{LT}\le(4n)^{r'}C_{MT}$ | trivial |
| Prop. 7.1 | VALID WITH FIX ($D_a\le U_a+\mathbf 1[M_0>a]$; $A_t\to A_t+1$) | routine use of Dubins |
| Prop. 7.2 and the endpoint claim | VALID | new reduction |
| Refutation (Remark 4.6) | VALID WITH FIX (perturb to positive weights) | new model computation |
| (P$_a$), M2, M2′ | OPEN; no counterexample; evidence favors them | — |

All fixes are minor and fully specified above. No item is INVALID.
