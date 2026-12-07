# N004 — Hostile audit of constructor C (with literature-novelty and killer duties)

Curated by Paata Ivanisvili

Role: hostile auditor. Audited version: `constructor_C.md` as of 2026-12-07 12:27 UTC, with code in `code_C/`.
Scratch code of this audit: `code_auditC/`. Third-party sources were read in `/tmp/litC/` (not saved in the repository).
Conventions: those of `constructor_C.md` §0. Throughout $p>2$ unless stated, $r=p/2$, $r'=p/(p-2)$, $X_I=\langle v\rangle_I$,
$Y_I=\langle w\rangle_I$, $\Lambda_I=X_IY_I$, $\eta_I=X_IY_I^{p-1}$, $C=C_{B1}$.

Status of this file: IN PROGRESS (saved incrementally).

---

## 1. The conflict with the literature (duty 1)

The question is whether Theorem 4 of constructor C (for every $1<p<\infty$, the copied list (b_p), equivalently (a_p), is equivalent to the
uniform estimate (E_p) $\sup_\sigma\|T_\sigma(\cdot\,w)\|_{L^p(w)\to L^p(v)}<\infty$) contradicts a *proved* statement. Sources read:

**1.1 [NTV] (JAMS 12 (1999) 909–928; arXiv math/9711209, local TeX `data/src/P011/main.tex`).**
- Theorem 0.1 (TeX lines 289–300) is the uniform-family statement: $M_v^{1/2}T_\sigma M_w^{1/2}$ uniformly bounded in $L^2$ iff
  $\sup_\sigma|J|^{-1}\int_J|T_\sigma(\chi_Jw)|^2v\le C\langle w\rangle_J$ and the dual, for all $J$. So "the main result of our paper — Sawyer type
  theorem for Haar multipliers" in the published sentence on p. 911 refers to the *family* with $\sup_\sigma$ testing.
- The published sentence (quoted verbatim in NOTE §1; the AMS server refused an automated download, so I rely on that quotation, which
  [AST] also cite as "[NTV, page 911]") gives **no proof** and no example. The arXiv version only says "there are strong indications"
  (TeX lines 2430–2440).
- **Conclusion.** Read literally, under the $L^p$ formulation fixed in NOTE §2, the published sentence asserts the negation of
  (a_p) ⇒ (E_p), and Theorem 4 (with Theorem B) asserts (a_p) ⇔ (E_p). They contradict each other. But the sentence is an unproved
  assertion, not a proved statement. It cannot be used to refute a proof; it can only raise the bar for checking it.

**1.2 [Vu16] (E. Vuorinen, J. Fourier Anal. Appl. 22 (2016); arXiv 1412.2127; TeX read).**
- Introduction (line 95): Nazarov's unpublished manuscript "provides an example of a certain operator related to Haar multipliers for which
  the Sawyer type testing conditions with the exponent $p$ do not imply the corresponding quantitative two weight estimate".
- §4, remark after Theorem "well loc" (lines 535–543), the precise statement: there is **no universal constant** $C$ such that, for an
  **arbitrary single Haar multiplier** $T^\mu_\lambda f=\sum_I\lambda_I\langle f,h_I\rangle_\mu h_I$ (arbitrary real $\lambda_I$, finitely many
  nonzero, measures $\mu,\nu$), the two scalar testing conditions *for that operator*,
  $\|T^\mu1_Q\|_{L^p(\nu)}\le\mathcal T\mu(Q)^{1/p}$ and $\|T^\nu1_Q\|_{L^{p'}(\mu)}\le\mathcal T^*\nu(Q)^{1/p'}$, imply
  $\|T^\mu\|_{L^p(\mu)\to L^p(\nu)}\le C(\mathcal T+\mathcal T^*)$.
- [Vu17] (arXiv 1504.05759, line 114) restates it: "F. Nazarov has constructed an example (unpublished) of **a Haar multiplier** (a special
  kind of dyadic shift) and a pair of weights such that the operator satisfies the Sawyer type testing conditions ... but still does not
  satisfy the (quantitative) two weight estimate."
- **What this asserts.** A *single* operator, testing for that one operator only, and a quantitative failure. It says nothing about
  $\sup_\sigma$ testing for the sign family. The family testing (a_p) is much stronger than single-operator testing:
  by Khintchine it contains the square-function testing (B2), (B3) (constructor A, Theorem B), and by constructor B's Theorem 2 it contains
  Sawyer testing for the dyadic maximal operator (one multiplier with signs alternating along the principal intervals of $v$).
  No contradiction. In any case the example is unpublished, so it is not a proved statement we can check.

**1.3 [AST] (M. Alexis, E. Sawyer, I. Uriarte-Tuero, J. Anal. Math. 156 (2025); arXiv 2301.10046v-latest, which also lists
J. L. Luna-Garcia; TeX read in full).**
- Theorem (abstract and §2): for each $p\ne2$ there are measures $(\sigma,\omega)$, $\omega$ the middle-third Cantor measure and $\sigma$ a
  sum of point masses $s^k_j\delta_{z^k_j}$ placed at the zeros $z^k_j$ of $H\omega$ in the removed gaps, with $s^k_j=2^{-k}(2/3)^{kp'}$, such
  that the two-tailed $\mathcal A_p$ condition and both $L^p$ testing conditions for **the Hilbert transform** hold, but
  $H_\sigma:L^p(\sigma)\not\to L^p(\omega)$. The unboundedness is derived from the failure of the Hytönen–Vuorinen quadratic
  $\mathcal A_p^{\ell^2}$ condition (§2.1), for $p>2$; $p<2$ by duality.
- Remark 2: "for *general Haar multipliers*, the two weight $T1$ theorem fails for all $p\neq2$, and a Bellman proof can be found in an
  unpublished note of F. Nazarov". This only relays [NTV, p. 911] and [Naz]; no proof is given. "General Haar multipliers" reads as
  individual multipliers with general coefficients, as in [Vu16].
- **What this asserts.** A single operator (the Hilbert transform). No statement about Haar multiplier families is proved.

**1.4 Can the AST mechanism be transplanted to the uniform family? (killer attempt) — No, and the obstruction is a proved step.**
- Dictionary: input measure $\sigma\leftrightarrow w$, output measure $\omega\leftrightarrow v$, so AST's failing condition is the
  analogue of $[w,v]_{p,p}=\infty$ (failure of M1), at $p>2$.
- In the AST pair the dyadic analogue of (B3) fails, and so does maximal testing. At a point mass $z^k_j$ in the gap of $I^k_j$, the
  martingale jump of $\omega$ at scale $3^{-k}$ is $\gtrsim\omega(I^k_j)/|I^k_j|=(3/2)^k$, and so is $M\omega(z^k_j)$. Hence
  $$\int_{I^0}(S\omega)^{p'}d\sigma\ \gtrsim\ \int_{I^0}(M\omega)^{p'}d\sigma\ \approx\ \sum_k2^k\,s^k\,(3/2)^{kp'}=\sum_k2^k2^{-k}(2/3)^{kp'}(3/2)^{kp'}=\sum_k1=\infty,$$
  while $\omega(I^0)=1$. Placing $\sigma$ at the zeros of $H\omega$ kills $H(1_I\omega)$ there, but no placement can make the square function
  of $\omega$ (or $M\omega$) vanish. For the family, the dual testing (A2_p) contains (B3_p) (Khintchine) and maximal testing (constructor B,
  Theorem 2), so the transplanted pair violates the copied list. This is exactly the mechanism that M1 (B's Theorem 3, VERIFIED-level:
  hostile VALID + blind VALID) rules out: $[w,v]_{p,p}^{2r'}\le r^{r'}C^{r'/(p-1)}C_{MS}$.
- The same remark applies to every "zeros of one operator" construction: it defeats one operator, not the sign family.

**1.5 [LT] (Lai–Treil, arXiv 1507.05570; TeX read, Theorems `t:SqPara-p<2`, `t:SqPara-p>2`, §3).**
- Their $p>2$ counterexample (§3: $\mu$ = Lebesgue on $[0,1)$, $\nu$ = Cantor measure, triadic) separates direct testing (SqTest-01) from
  the adjoint condition (TestAdjPi) for a paraproduct whose symbol $b_I$ is free. In our problem $\mu=w$, $\nu=v$ and
  $b_I=\frac12|\Delta_Iw|\chi_I$; with $\mu$ Lebesgue, $w\equiv1$ and the symbol vanishes. (TestAdjPi) with this symbol is exactly (LT_p):
  $\frac{\nu(I)}{\mu(I)}\mathbb E^\nu_I|b_I|^2=\frac14q_I^2\Lambda_I\chi_I$. Their example does not transfer (as NOTE §5 already says).
- Their Theorem `t:SqPara-p<2` (for $1<p\le2$ one testing condition suffices; also Cascante–Ortega–Verbitsky) is exactly constructor A's (T7),
  used for $\mathfrak P_*\approx C_{B3}^{1/p'}$. Checked: $b_I=\frac12|\Delta_Iv|\chi_I$, $\mu=v$, $\nu=w$, exponent $p'\le2$; the testing
  condition is $2^{-p'}$(B3_p).

**1.6 Other inputs of Theorem C re-read in the sources.** [Vu17] Lemma `square&Stein` ($\mathscr S\simeq[\sigma,w]_{p,q}$) is a two-line
consequence of one-weight Stein (TeX lines 380–394); the symmetry lemma (350–369) likewise. Both hold for all $1<p,q<\infty$.

**1.7 Verdict on the literature conflict (provisional; final in §8).** Theorem 4 contradicts **no proved statement** that I could find.
It contradicts, read literally, the unproved sentence of [NTV, p. 911] and its relay in [AST, Remark 2]. Every published negative result
concerns a single operator ([Vu16]/[Vu17] relaying Nazarov; [AST]) or a paraproduct with a free symbol ([LT]); the quadratic-$\mathcal A$
separating example of [Vu17] §6 fails (B3) (constructor A, C8). The most likely reconciliation is (i) of `constructor_C.md` §5.3: the
1999 sentence and Nazarov's note concern individual multipliers, for which the $L^p$ Sawyer theorem indeed fails.
A further published negative result, a 2019 note on the sharpness of a two-weight square-function bound, is examined in §8.2: its
weights satisfy the joint $A_p$, (B2) and (B4) but violate (B3), (B5) and (MS), exactly as Theorem 4 predicts.

---

## 2. Lemma 1 and Corollary 2 (C-1, C-2): line-by-line

Every step was re-derived independently.
- **Step 1 (chain property).** For $Q'\in\mathcal Q^*(R)$ the admissible indices $\{i: m(Q')\le2^i<\Lambda_{Q'}\}$ form a nonempty integer
  interval; its largest element $i'$ satisfies $2^{i'}<\Lambda_{Q'}\le2^{i'+1}$ (otherwise $i'+1$ would be admissible). If $Q\subsetneq Q'$,
  $Q\in\mathcal Q_i(R)$, then $Q'$ is one of the ancestors in $m(Q)$ (the definition of $m$ includes all $J$ with $Q\subsetneq J\subseteq R$,
  and $Q'\ne R$ is not needed), so $2^i\ge\Lambda_{Q'}>2^{i'}$, $i\ge i'+1$ and $\Lambda_Q>2^{i'+1}\ge\Lambda_{Q'}$. Applying this twice gives
  $\Lambda_{Q''}>2^{i_Q+1}\ge2^{i'+2}\ge2\Lambda_{Q'}$ for three nested elements. Correct.
- **Step 3.** $\eta_{Q_2}\le2^{-k}C<2\eta_{Q_0}$ inside a class, $\Lambda_{Q_2}>2\Lambda_{Q_0}$ by step 1 (the middle element $Q_1$ is in
  $\mathcal Q^*(R)$, which is all step 1 needs), and $X^{p-2}=\Lambda^{p-1}/\eta$ give $X_{Q_2}^{p-2}>2^{p-2}X_{Q_0}^{p-2}$. Taking the
  $(p-2)$-th root uses $p>2$. Correct.
- **Step 4.** Splitting the chain $\{j\le n\}$ by the parity of $n-j$ and using $X_{Q_n},X_{Q_{n-1}}\le M_Rv(x)$ gives the factor
  $2/(1-2^{-p'})$. Correct (the chain may be infinite; the bound is uniform in $n$).
- **Steps 5–6.** Tonelli and the identity $X_Q^{p'}w(Q)=\eta_Q^{1/(p-1)}v(Q)$ (checked: $p'-1=\frac1{p-1}$), then
  $\eta_Q^a\le(2^{-k}C)^{d}\eta_Q^{1/(p-1)}$ and $\sum_k2^{-kd}=(1-2^{-d})^{-1}$. Correct.
- **Corollary 2.** $\int_R(M_Rv)^{p'}w\le C_{MS}v(R)$ gives $K_a\le k_{p,a}C^{a-1/(p-1)}C_{MS}=k_{p,a}C^a\kappa$; with Prop. 2.1 this is a
  nondecreasing function of $C_{B1},C_{B3},C_{B5}$. The window $(\frac1{p-1},\frac2{p-2})$ is nonempty for every $p>2$
  ($2(p-1)>p-2$). Correct.
- Lemma 1 uses only (B1) and $C_{MS}<\infty$, and it also holds with the local constant $\sup_{Q\subseteq R}\eta_Q$ in place of $C$
  (the proof only uses $\eta_Q\le C$ for $Q\subseteq R$). Numerically it is tested per interval with the global $C$ (§7).

**Verdict: Lemma 1 VALID; Corollary 2 VALID.**

## 3. The chain of §2–§3 (Prop. 2.1, Lemma 3.1, Props. 3.2–3.4)

**Prop. 2.1 ($C_{MS}$ from (B1), (B3), (B5)).** Re-derived: the drift is $D_n=\frac14\Delta_Iv\,q_I$, the martingale part has increments
$\frac12\Delta_Iv(1-\frac{q_I}2)$ on $I_-$ and $-\frac12\Delta_Iv(1+\frac{q_I}2)$ on $I_+$, bounded by $|\Delta_Iv|$ since $|q_I|\le2$; Doob
in $L^{p'}$ has constant $p$; Burkholder with $s=p'$ has constant $\max(p,p')-1=p-1$ for $p\ge2$; (B3), (B5) and
$X_J\le C^{1/p}\rho$ give the bound. Correct.
- **Fix F1 (cosmetic).** Step 1 writes $P(I_\pm\mid I)=\frac12(1\pm\frac{q_I}2)$ and $X_{n+1}-X_n=\pm\frac12\Delta_Iv$ on $I_\pm$. With the
  convention $\Delta_Iu=\langle u\rangle_{I_-}-\langle u\rangle_{I_+}$ of §0 both signs are flipped:
  $P(I_-\mid I)=\frac12(1+\frac{q_I}2)$, $P(I_+\mid I)=\frac12(1-\frac{q_I}2)$, and the increment is $+\frac12\Delta_Iv$ on $I_-$,
  $-\frac12\Delta_Iv$ on $I_+$. Step 2 already uses the correct signs. The drift $\frac14\Delta_Iv\,q_I$ is the same either way, so nothing
  downstream changes. Replace "$I_\pm$" by "$I_\mp$" in both formulas of step 1.

**Lemma 3.1 (corona Carleson, constant 32).** The stopped weight $\tilde w\le4Y_G$ a.e. on $G$ (on children by fact (iv); off the children by
fact (iii) and Lebesgue differentiation), $\Delta_I\tilde w=\Delta_Iw$ for $I\in\mathrm{cor}(G)$ (fact (v)), Bessel gives
$\sum\frac{|I|}4|\Delta_Iw|^2\le4Y_Gw(I_0)$, and $Y_I\ge\frac12Y_G$ gives $32$. Correct.

**Prop. 3.2 ($C_{LT}\le(32r')^{r'}C_{MT\Sigma}$).** Duality in $L^{r'}(w)$; $\Lambda_I\langle h\rangle^w_I\le\inf_I\lambda_GM^wh$ for
$I\in\mathrm{cor}(G)$; layer cake over the maximal elements of $\{I\in\mathrm{cor}(G):\inf_IF_G>s\}$ (they exist, are disjoint, lie in
$\{F_G>s\}$, and everything below them stays in $\mathrm{cor}(G)$ by convexity); Lemma 3.1 at each; Hölder and Doob in $L^r(w)$
(constant $r'$). Correct.

**Prop. 3.3 (Dubins moments, with C's corrected count).** Checked:
- $M_k=1/Y_{I_k}$ is a positive $w\,dx$-martingale with constant start $1/Y_Q$.
- Each corona transition $G_k\to G_k'$ produces a completed crossing of some $[a,\sqrt2a]$, $a\in2^{\mathbb Z/2}$, $a\ge\frac1{2T}$, inside
  the half-open window $(t(G_k),t(G_k')]$: at time $t(G_k)$ the path is at $M_{G_k}\le a$ (upward case), so the counting rule is in its
  "waiting for $\ge\sqrt2a$" state, and $M_{G_k'}>2M_{G_k}>\sqrt2a$; the downward case is symmetric. Disjoint windows give distinct crossings.
- **The correction is right.** Crossings of one interval alternate, and a downcrossing can come first only if $M_0>a$; so
  $D_a\le U_a+\mathbf 1[a<M_0]$. B's indicator $\mathbf 1[M_0\ge\sqrt2a]$ misses $a<M_0<\sqrt2a$ (path rises to $\sqrt2a$ without a
  completed upcrossing, then falls below $a$). The corrected count costs one more $a$ per scale: $\#\{a\in2^{\mathbb Z/2}\cap[\frac1{2T},M_0)\}
  \le3+2\log_2\frac T{Y_Q}$.
- Dubins: $P(U_a\ge k)\le2^{-k/2}\min(1,M_0/a)$, $E\,U_a^t\le\gamma_t\min(1,M_0/a)$; Minkowski over $a$; the tail
  $\sum_{a>M_0}(M_0/a)^{1/t}\le(1-2^{-1/(2t)})^{-1}$; with $L\ge1$ this gives $A_t$. Correct.

**Prop. 3.4 ($C_{MT\Sigma}$ from (MT), (B1), $K_a$).** Checked line by line:
- Step 1: if $\lambda_G(x)\in(2^i,2^{i+1}]$ there is $I\in\mathrm{cor}(G)$, $I\ni x$, $\Lambda_I>2^i$; then $Y_G\le2Y_I<T_i$ and
  $I\subseteq Q_i(x)$; either $G\subseteq Q_i(x)$ (counted in $n_i$) or $G\supsetneq Q_i(x)$ and $Q_i(x)\in\mathrm{cor}(G)$ (convexity), which
  happens for at most one $G$. So $\Sigma_R\le\sum_{i\le j(x)}2^{i+1}(1+n_i)\le4\mathcal M+2S_{\rm low}+2S_{\rm high}$, and
  $T_i\ge2Y_{Q_i(x)}$, so Prop. 3.3 applies.
- Step 2: $1+\log_2\frac{T_i}{Y_R}=2+\frac{\log_2(C/\eta_R)+\log_2(\Lambda_R/2^i)}{p-2}$ (from $Y^{p-2}=\eta/\Lambda$) and
  $\sum_{m'}2^{-m'}(2+\frac{\ell_0+1+m'}{p-2})=2\ell(\eta_R/C)$. Correct; $c_p<\infty$.
- Step 3: Hölder in $i$ with weights $2^{i\varepsilon}$ gives $c_\varepsilon=(1-2^{-\varepsilon r})^{1-r'}$ ($r'/r=r'-1$); on
  $Q\in\mathcal Q_i(R)$, $\mathcal M_R=\mathcal M_Q$; Hölder $(\frac1\varepsilon,\frac1{1-\varepsilon})$ and Prop. 3.3 with $t=r'/(1-\varepsilon)$;
  $\Lambda_Q\le4\Lambda_{\hat Q}\le2^{i+2}$ gives $L\le\ell(\eta_Q/C)$; $\eta_Q^{2(1-\varepsilon)/(p-2)}=\eta_Q^a\eta_Q^{2\varepsilon/(p-2)}$; each $Q$
  lies in at most two families $\mathcal Q_i(R)$ because $m(Q)\ge\Lambda_{\hat Q}\ge\Lambda_Q/4$. Correct.
- Step 4: $(x+y+z)^{r'}\le3^{r'-1}(\cdot)$. The displayed constant matches. Correct.

**Verdict: the §2–§3 chain VALID WITH FIXES (F1 only, cosmetic).**

## 4. Theorem 3 (M2, C-8)

- $\varepsilon=\frac18$: $a=\frac3{2(p-2)}$, $d=a-\frac1{p-1}=\frac{p+1}{2(p-1)(p-2)}>0$, $t=\frac{8r'}7$. Checked.
- $C_{MT}\le C^{2/(p-2)}\kappa$: from $\Lambda=X^{\frac{p-2}{p-1}}\eta^{\frac1{p-1}}$ and $r'\frac{p-2}{p-1}=p'$ one gets
  $\mathcal M_R^{r'}\le C^{r'/(p-1)}(M_Rv)^{p'}$, so $C_{MT}\le C^{r'/(p-1)}C_{MS}=C^{(r'+1)/(p-1)}\kappa$ and
  $\frac{r'+1}{p-1}=\frac2{p-2}$. Checked.
- $C_{MT}^\varepsilon C^{2\varepsilon/(p-2)}K_a\le k_{p,a}C^{4\varepsilon/(p-2)+a}\kappa^{1+\varepsilon}$ and $\frac{4\varepsilon}{p-2}+a=\frac2{p-2}$.
  Each of $\kappa,1,\kappa^{9/8}$ is $\le(1+\kappa)^{9/8}$. The formula for $c_1(p)$ is the product of the constants of Props. 3.2 and 3.4.
- Homogeneity: $C_{LT}$ and $C^{2/(p-2)}$ both scale like $(st^{p-1})^{2/(p-2)}$; $\kappa$ is invariant. Checked.
- Only (B1), (B3), (B5) enter (through $C$, Prop. 2.1). Lemma 0.2 (finite-depth reduction) was also checked: every average and jump of
  $(v_m,w_m)$ is one of $(v,w)$ or $0$, and the testing integrands for $|J'|\ge2\ell$ are constant on intervals of length $\ell$.
  It is not even needed, since all steps are written with nonnegative sums, Tonelli and monotone convergence.

**Verdict: M2 (Theorem 3) VALID.**

## 5. Theorem 4 (the final theorem) and the duality

- **Lower bound** = constructor A's Theorem B (VERIFIED). Correct as cited.
- **Upper bound, $p>2$.** Theorem C (VERIFIED) reduces to $[w,v]_{p,p}$ and $C_{LT}^{(p-2)/(2p)}$.
  - M1 (B's Theorem 3): $[w,v]_{p,p}\le r^{1/2}C^{\frac1{2(p-1)}}C_{MS}^{\frac1{2r'}}=r^{1/2}C^{1/p}\kappa^{\frac{p-2}{2p}}$ (exponent check:
    $\frac1{2(p-1)}+\frac{p-2}{2p(p-1)}=\frac1p$), and $\kappa^{\frac{p-2}{2p}}=(\kappa^{1/p'})^{\frac{p-2}{2(p-1)}}$ with
    $\kappa^{1/p'}\le1+p(p-1)\kappa_3^{1/p'}+\frac14\kappa_5^{1/p'}$. So $[w,v]_{p,p}\lesssim_pK_3$.
  - M2: $C_{LT}^{(p-2)/(2p)}\lesssim_pC^{1/p}(K_3/C^{1/p})^\theta$, $\theta=\frac98\cdot\frac{p-2}{2(p-1)}<\frac9{16}$; since
    $K_3\ge C^{1/p}$, this is $\le K_3$. Checked; the normalization $C_{LT}^{(A)}=4^{-r'}C_{LT}$ only changes constants.
- **$p=2$.** [NTV] Theorems 0.1–0.3 (family testing ⇔ the five conditions ⇔ (E_2)); the five conditions are (B1)–(B5) at $p=2$
  (NTV concluding remarks list exactly: joint $A_2$, the two Carleson conditions, the two testing conditions of $T_0$). Correct.
- **$1<p<2$.** $T_\sigma$ is self-adjoint in $L^2(dx)$, so the adjoint of $f\mapsto T_\sigma(fw)$, $L^p(w)\to L^p(v)$, is
  $g\mapsto T_\sigma(gv)$, $L^{p'}(v)\to L^{p'}(w)$, with the same norm. The (b_{p'}) list of the swapped pair is (b_p) permuted:
  $\langle w\rangle\langle v\rangle^{p'-1}=\eta^{p'-1}$, $B2\leftrightarrow B3$, $B4\leftrightarrow B5$, and $\mathcal K$ is invariant
  ($(C^{p'-1})^{1/p'}=C^{1/p}$). Correct.
- The dependence on Theorem C and M1 is declared in the header of Theorem 4. Both carry verdicts in `AUDIT.md` (Theorem C VERIFIED,
  M1 VALID by a hostile and a blind audit). I re-read the external inputs of Theorem C in the sources (§1.5–1.6) and found nothing wrong.

**Verdict: Theorem 4 VALID (conditional only on results that are already VERIFIED/VALID).**

## 6. The threshold claim (C-3, Remark 3)

- The family is constructor A's spine C10 with $\langle v\rangle_{J_k}=\eta\alpha^k$, $\langle w\rangle_{J_k}=\theta^k$, $\theta=2^{-1/(p-1)}$,
  $\alpha=2(1-\delta)$, depth $N=\lceil\eta^{-1/(p-1)}\rceil$. Re-derived: on the ring $J_k\setminus J_{k+1}$ the $v$-square function is
  $\asymp\eta2^k$ and $w(\text{ring})\asymp\theta^k2^{-k}$, so each ring contributes $\asymp\eta^{p'}$ to (B3) (because
  $2^{k(p'-1)}\theta^k=1$), whence $C_{B3}\asymp\eta^{1/(p-1)}N\asymp1$; $C_{B1}=\eta$; $C_{B2},C_{B4}=O(\eta)$. Along the chain
  $\Lambda_{J_k}=\eta(\alpha\theta)^k$ crosses a power of 2 every $\lceil\frac{p-1}{p-2}\rceil$ levels, and $\eta_{J_k}^a v(J_k)\to\eta^{a+1}$,
  so $K_a\gtrsim_pN\eta^a\asymp\eta^{a-1/(p-1)}\to\infty$ for $a<\frac1{p-1}$. Ring intervals have $\Lambda=O(\delta)$ and do not enter
  $\mathcal Q^*$.
- Independent numerics (§7.3, generic evaluator on explicit leaf arrays, $\delta=10^{-3}$) reproduce C's numbers.
- The claim is correctly delimited: it excludes bounds $K_a\le\Phi(C_{B1},\dots,C_{B5})$ with $\Phi$ locally bounded, and explicitly does
  not exclude the inequality of Lemma 1 for $a<\frac1{p-1}$ or a scale-invariant bound. In the family $K_a/C^a\asymp N\asymp\kappa_3$,
  consistent with Corollary 2.
- Remark (no fix needed): the spine lives on $[0,1)$; the constants are suprema over all dyadic $J\subseteq\mathbb R$. The 1-periodic
  extension leaves every constant unchanged (intervals $J\supsetneq[0,1)$ have zero jumps and the same normalized integrals), and this
  is what the numerics use.

**Verdict: threshold claim VALID.**

