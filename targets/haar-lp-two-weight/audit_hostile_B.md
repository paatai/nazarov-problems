# N004 — Hostile audit of constructor B (with literature-novelty duty)

Curated by Paata Ivanisvili

Role: hostile auditor. Audited version: `constructor_B.md` as of 2026-12-07 11:51 UTC (final save of that session), with code in `code_B/`.
Scratch code of this audit: `code_auditB/`. Conventions: those of `constructor_B.md` §0 (they agree with NOTE §2; its (LT_p) has no factor $\frac14$, which changes $C_{LT}$ by $4^{-r'}$ only). Throughout $p>2$, $r=p/2$, $r'=p/(p-2)$, $X_I=\langle v\rangle_I$, $Y_I=\langle w\rangle_I$, $\Lambda_I=X_IY_I$, $\eta_I=X_IY_I^{p-1}$.

Status of this file: first save (Theorems 1–3 checked). Later sections are added below as the audit proceeds.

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
$\mathfrak N\approx_pC_{B1}^{1/p}+C_{B2}^{1/p}+C_{B3}^{1/p'}+C_{B4}^{1/p}+C_{B5}^{1/p'}+C_{LT}^{(p-2)/(2p)}$; the last bullet of Corollary 3.1 should be read in this normalization (minor wording fix). **Verdict: VALID** (conditional only on the already verified Theorem C).
