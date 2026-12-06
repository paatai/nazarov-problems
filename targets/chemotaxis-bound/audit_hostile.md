# Hostile audit (with literature duty) — target chemotaxis-bound

- Role: hostile auditor + literature check (ROLES.md). Date: 2026-12-06.
- Version audited: `constructor_A.md` (341 lines, timestamp 08:42) and `code_A/` (08:42). Claim wording: `NOTE.md` l. 84–86.
- Source checked against: `data/src/P126/main.tex` (Kiselev–Nazarov–Ryzhik–Yao, arXiv:2004.06441). Line numbers below refer to this TeX.
- Auditor's code: an independent finite-volume solver written from scratch (not derived from `code_A/`), kept outside the repository in `/tmp/audit_chemo/` (§5).

## 0. Verdicts

| claim | constructor items audited | verdict | novelty |
|---|---|---|---|
| **(1)** Remark 6.3's bound $\|\rho(t)\|_\infty\le C\|\rho_0\|_1$ ($t\ge1$, $C$ universal) is false. For $\gamma\ge10^8$ and $1\le T\le10^{-4}\gamma^{1/2}$ there is $t_*\in[T,T(1+12\gamma^{-1/2})]$ with $\|\rho(t_*)\|_\infty\ge2.4\cdot10^{-4}\gamma^{1/2}T^{-1}\|\rho_0\|_1$ (general data) and $\ge4.4\cdot10^{-3}\gamma^{1/4}T^{-1/2}\|\rho_0\|_1$ (radial data). | Lemmas 1–5, Thm A (A1, A2), "Disproof of Q2(a)" | **VALID** | **NEW AS FAR AS WE CAN TELL** |
| **(2)** A γ-free bound can hold only for $t\gtrsim\gamma^{1/2}$; the bound is γ-free inside $\lvert x\rvert<r_1$. | Cor A3, Prop C | **VALID WITH FIXES** (F1, F2 in §1) | A3: NEW AS FAR AS WE CAN TELL (a one-line corollary of (1)). Prop C: standard interior estimate for the heat equation, **not new** |
| **(3)** Q1, radial: $\tau_C>L^2/(100\gamma)$ whenever $\epsilon M_0L^2/\gamma<25\pi e^{2.11\gamma}$; hence $\tau_C\asymp L^2/\gamma$ on a nonempty regime of Thm 1.1. | Thm B (B1)–(B3), Cor B′ | **VALID**, under the hypotheses stated in Thm B (see the note below) | **NEW AS FAR AS WE CAN TELL**. The ingredients are classical: the survey's Prop 4.2 and squared-Bessel hitting-time tails |

Hypotheses of claim (3), as stated in Thm B:
- setting (S): $\rho_1(0)$ radial, with total mass $M_0$ and support in $\{\lvert x\rvert\ge L/2\}$; $\eta=1$ on $B_1$, with support in $\bar B_{R_\eta}$ and $R_\eta\le11/10$;
- $\gamma\ge20$ and $L^2\ge250R_\eta^2$.

The upper half of B′ is the survey's Thm 1.1, which is cited, not re-proved.

No fatal error was found.
- Every inequality in Lemmas 1–5, Theorem A, Proposition C and Theorem B was re-derived by hand (§3).
- The constants were re-checked by hand and by re-running `code_A/check_constants.py`.
- The mechanism and the exponents were re-checked with the independent PDE solver; it reproduces the constructor's peak values to 3–4 digits (§5).
- Literature: no citing work addresses Remark 6.3, an $L^\infty$ lower bound growing with γ, or any lower bound on $\tau_C$ (§6).

## 1. Required fixes (minor, fully specified)

**F1 (Cor A3, quantifier).**
- The second sentence of Cor A3 reads: "a bound $\|P_t\|_{1\to\infty}\le K$ for all $t\ge t_0$ forces $t_0\ge\min\{10^{-4},2.4\cdot10^{-4}/K\}\gamma^{1/2}$". The proof covers only $t_0\ge1$.
- For $t_0<1$, with $K$ allowed to depend on γ, the sentence is false. Take $t_0=\gamma^{-1}$ and $K=C_{3.1}\gamma$, which Thm 3.1 allows: $\|P_t\|_{1\to\infty}\le C_{3.1}\max\{t^{-1},\gamma\}$, l. 882–893. Then $\min\{\dots\}\gamma^{1/2}=2.4\cdot10^{-4}\gamma^{-1/2}/C_{3.1}>\gamma^{-1}=t_0$ as soon as $\gamma>(C_{3.1}/2.4\cdot10^{-4})^2$.
- *Fix:* add the hypothesis "$t_0\ge1$, or $\gamma>(K/2.4\cdot10^{-4})^2$" (strict inequality). Under the second alternative, $t_0<1$ is impossible: the bound would then hold on $[1,1+12\gamma^{-1/2}]$, and (A1) with $T=1$ would give $K\ge2.4\cdot10^{-4}\gamma^{1/2}>K$.
- For a γ-free $K$ (the case of interest) this is exactly the advertised conclusion: γ-free bounds can start only at $t\gtrsim\gamma^{1/2}$.

**F2 ("the bound is γ-free inside $|x|<r_1$").**
- What is proved is a bound at fixed depth (Prop C, correct as written): $\rho(x,t)\le40\,\delta^{-2}\|\rho_0\|_1$ for $|x|\le r_1-\delta$ and $t\ge\delta^2$.
- This is not a γ-free bound on the open plateau $\{|x|<r_1\}$, and no such bound holds. In the auditor's runs (ring data), the ratio $\sup_{|x|<r_1}\rho(t)/\sup_x\rho(t)$ at the peak time is 0.9993, 0.9996 and 1.0000 for $(\gamma,T)=(10^4,1)$, $(10^5,1)$ and $(10^5,4)$. These suprema grow like $\gamma^{1/4}$ (Table N3).
- *Fix:* state the second half of claim (2) as follows. For each fixed $\delta\in(0,r_1]$, the bound is γ-free on $\{|x|\le r_1-\delta\}$ for $t\ge\delta^2$, with constant $40\delta^{-2}$. This is the wording of NOTE C4, and Prop C proves it.

## 2. Does the statement match the survey's question? Yes

| item | survey | constructor | match |
|---|---|---|---|
| equation | (5.1) [eq:fp_const] l. 1394: $\partial_t\rho-\Delta\rho+\nabla\cdot(\rho\nabla H)=0$ in $\mathbb R^2$. Remark 6.3 is phrased for the dual equation (5.3) [eq:f] l. 1447, with $f=\rho e^{-H}$ | same equation. $dX=\nabla H\,dt+\sqrt2\,dB$ is the right forward process: its generator is $\Delta+\nabla H\cdot\nabla$, whose adjoint is (5.1) | ✓ |
| potential | (4.11) [H:explicit] l. 1281–1287, $=\gamma(-\Delta)^{-1}(\chi_{B_1}-\chi_{B_{1/\sqrt2}})$; weight (5.2) [eH] l. 1422–1429 | (4.11) | ✓ |
| dimension | $d=2$ | $d=2$ | ✓ |
| norm | $\|f(t)e^H\|_{L^\infty}\le C\|f_0e^H\|_1$, i.e. $\|\rho(t)\|_\infty\le C\|\rho_0\|_1$ (Lebesgue $L^\infty$ and $L^1$) | same | ✓ |
| "γ-free" | $C$ universal; the remark contrasts it with the $C\gamma$ of Thm 3.1 (l. 2447–2449) | $C$ independent of γ, of the data and of $t\ge1$ | ✓ |
| data class | general (non-radial) data: §6 does not assume radial symmetry. Thm 6.2's class is $f_0\in L^\infty\cap L^2(e^H)$ | bounded, compactly supported probability densities on a small cell $D$ (inside the class). A radial version is also given | ✓; failure for radial data is stronger |
| times | $t\ge1$ | $t_*\in[T,T(1+12\gamma^{-1/2})]\subset[1,\infty)$ | ✓ |

Further points on Q2:
- The intro formula (1.9) (l. 577) gives the far field as $-\frac{\gamma\pi}{2}\log|x|$. As the constructor says, this is inconsistent with (4.11) and (5.2): the correct far field is $-\frac\gamma4\log|x|$, from total mass $\pi/2$. Remark 6.3 refers to (5.2), so (4.11) is the right object.
- The commented-out line after Remark 6.3 (l. 2461) reads: "It would be nice to prove it -- or show that γ is indeed needed even in this case". So the authors considered both outcomes. Claim (1) settles the question in the negative, and shows that the loss is at least $\gamma^{1/2}$.
- What (1) does *not* show is that the $\log\gamma$ in $t_1$ of Thm 6.2 is necessary. Q2(b) remains open; A4 only shows that the route of Remark 6.3 cannot remove it.

Points on Q1:
- The survey defines τ_C (l. 458–460) as "the time by which the mass of $\rho_2$ decreases by the amount $\pi\theta/2$". This is the constructor's definition.
- The system is (1.4), l. 414–421.
- The survey requires $\eta$ to be radial, $C_0^\infty$, with $0\le\chi_{B_1}\le\eta\le1$ (l. 424–430). The constructor's $\eta$ ($=1$ on $B_1$, support in $\bar B_{R_\eta}$, $R_\eta\le1.1$) is a quantified instance.
- Thm 1.1 allows total mass larger than $M_0$; Thm B requires total mass $=M_0$ and support in $\{|x|\ge L/2\}$. This sub-class is the natural setting for a lower bound:
  - without a cap on the mass, the $e^{-c\gamma}$ fraction that arrives early can react;
  - the survey's own lower bound for τ_D uses the same support condition (l. 481–483).
- Sharpness of an upper bound means that it is attained on admissible data. B′ exhibits a whole regime where it is.

## 3. Line-by-line audit

**3.1 Lemma 1 (the FP solution is the law of the diffusion). Correct.**
- $\nabla H$ is continuous, with $|\nabla H|\le\gamma/4$, and is Lipschitz with constant γ. Checked: on $(r_1,1)$, $H''=-\frac\gamma2(1+r_1^2/r^2)\in[-\gamma,-\frac34\gamma]$, and $|H'|/r\le\gamma/4$.
- Strong existence, uniqueness and the strong Markov property follow.
- Superposition holds, and uniqueness in $L^\infty(0,T;L^1)$ follows by duality with the backward Kolmogorov equation (Hölder drift, $C^{1,2}_b$ solutions). This is standard (Bogachev–Krylov–Röckner–Shaposhnikov, Ch. 9), and the survey's smooth solutions belong to this class.
- (1.1) is averaging.

**3.2 Lemma 2 (arrival moments). Correct; (b) is in fact an equality.**
- Itô computations redone:
  - $dZ=-a\,dt+dM$, with $a=(\gamma-8)/2$ and $d\langle M\rangle=8Z\,dt$;
  - $d(Z^2)=(16-\gamma)Z\,dt+dM'$;
  - $d\log Z=-\frac\gamma2Z^{-1}dt+2\sqrt2R^{-1}dW$.
- The localization, the monotone-convergence step and the $L^2$-boundedness of $M^{T_1}$ are correct.
- Independent cross-check via the squared Bessel process:
  - for $r\ge1$, $Y=R^2/2$ is BESQ$^{2-2\nu}$ with $\nu=\gamma/8$, and $T_0\overset d=y_0/(2\Gamma_\nu)$ (inverse-gamma law, Göing-Jaeschke–Yor 2003);
  - $T_0=T_1+S$, with $S$ independent of $T_1$ and $S\overset d=1/(4\Gamma_\nu)$;
  - this gives exactly $\mathbb ET_1=2(r_0^2-1)/(\gamma-8)$ and $\operatorname{Var}T_1=32(r_0^4-1)/((\gamma-16)(\gamma-8)^2)$.
- (c) is correct: the integrand is bounded and $\mathbb ET_1<\infty$.

**3.3 Lemmas 3 and 4 (drawdown and drawup). Correct.**
- Lemma 3 follows from Lévy's identity and reflection: $\mathbb P(\sup_{t\le u}|W_t|\ge x)\le4\mathbb P(W_u\ge x)\le2e^{-x^2/2u}$.
- Lemma 4:
  - the scale function of $V=\sqrt2W-\beta t$ is $e^{\beta v}$, since the generator is $\partial_v^2-\beta\partial_v$;
  - the probability per level is $(e^{\beta\delta}-1)/(e^{\beta h}-1)$;
  - the covering argument in step 3 is right. If $t\in[\zeta_j,\zeta_{j+1})$, then $-(j+1)\delta<I_t\le-j\delta$, so a drawup $\ge h$ at time $t$ means $V$ reached $-(j+1)\delta+h$ after $\zeta_j$ and before $\zeta_{j+1}$;
  - the limit $\delta\to0$ is fine, and the second bound follows by reflection.

**3.4 Lemma 5 (capture at the rim). Correct.**
- (F1) re-derived: on $[r_1,1]$, $b(r)-\sqrt2=-(r-r_1)[\frac1{rr_1}+\frac\gamma2(1+\frac{r_1}r)]\le-\kappa(r-r_1)$; on $[1,2]$, $b\le-(\gamma-4)/8$.
- (G3): on the last excursion below $r_1$ the drift $1/R$ is positive, so a radial fall by $w$ needs a drawdown of $W$ of at least $w/\sqrt2$.
- (G2): $r_1+2h=r_1+w\le2r_1-\frac12<1$, so (F1) applies on the excursion from $r_1+h$ to $r_1+2h$.
- (G1): both cases are correct. On $(r_1+h,2)$ we have $b\le-\beta'$, and the Gaussian tail exponent $\beta'^2u_0/16$ is right.
- (4.2): Doob's $L^2$ inequality is applied to the angular martingale stopped at τ, with $\langle\Theta\rangle\le2u_1/(r_1-w)^2$ and $(r_1-w)^2\ge1/4$.

**3.5 Theorem A. Correct; constants confirmed.**
- Step 0, re-derived by hand:
  - (i) $\sigma_*^2\in[8T^2/\gamma,\ (8T^2/\gamma)(1+40/\gamma)]$ and $\delta_m\le2.9\sqrt T\gamma^{-3/2}$, so $\Delta\in[11.31,11.32]\,T\gamma^{-1/2}$.
  - (ii) $w\le17.72\sqrt T\gamma^{-1/4}\le0.178<r_1-\frac12=0.2071$.
  - (iii) $h\ge8.85\sqrt T\gamma^{-1/4}$ and $\kappa h\ge7.55\sqrt T\gamma^{3/4}$. Next, $\beta_2\ge7.5\gamma^{3/4}$, which needs $\gamma\gtrsim1.3\cdot10^7$. Finally $u_0\le0.0837\gamma^{-3/4}\le10^{-3}\Delta$ and $t_*\le T+\Delta$.
  - (iv) The two $e^{-L}$ terms, one from $D(\beta_1,\cdot)$ and one from $D(\beta_2,\cdot)$, give $2e^{-10}=9.1\cdot10^{-5}$. The remaining terms are at most $\mathrm{poly}(\gamma)\,e^{-6\cdot10^5}$.
  - (v) $\alpha_1/\alpha_2\le0.149\sqrt{\log(T\gamma)}\,\gamma^{-1/4}\le0.0065$. The worst case is $\gamma=10^8$, $T=1$, where the ratio is 0.0064.
- Step 1: $\mathbb E_yT_1\in[T,T+\delta_m]$. Chebyshev with $2\sigma_*$ gives 1/4, and the angular Chebyshev bound gives 1/8.
- Step 2: $2e^{-w^2/(8\Delta)}=2/32$ and $8u_1/\alpha_2^2\le1/8$. The conditional probability is $\ge0.812$, by the strong Markov property at $T_1$ (and $E_1\in\mathcal F_{T_1}$).
- Step 3:
  - on $E_1\cap E_2$, $t_*-T_1\in[u_0,u_1]$; this is why $u_1=\Delta+u_0$;
  - the continuous angle satisfies $|\theta|<\alpha<\pi$, so the principal angle lies in $(-\alpha,\alpha)$;
  - $t_*$ depends only on $(\gamma,T)$, not on the starting point, which is what an $L^1\to L^\infty$ bound for mixtures needs.
- Step 4: $|A|=4r_1w\alpha\le170.2\Delta\le1927\,T\gamma^{-1/2}$. Then $0.506/1927=2.63\cdot10^{-4}$, and in the radial case $0.703/158.2=4.44\cdot10^{-3}$.
- `check_constants.py`, re-run by the auditor, gives minima 2.844e-4 and 4.756e-3, and $\max w=0.1771$.
- Disproof: the thresholds $\gamma>1.74\cdot10^7C^2$ (general) and $\gamma>2.67\cdot10^9C^4$ (radial) are correct.

**3.6 Corollaries A3 and A4.**
- Cor A3: see F1.
- Cor A4 is correct as a statement about the route:
  - the only $L^\infty$ input in the proof of Thm 6.2 enters through $Q_1$ and $Q_2$;
  - $t_{13}=c^{-1}\log(Q_1/Z^\sigma)$ contains $\log K_*^2$, and (A1) forces $K_*\ge2.4\cdot10^{-4}\gamma^{1/2}$;
  - so the route keeps $c^{-1}\log\gamma$ (radially, $\frac1{2c}\log\gamma$).
- The tag "[proved]" is appropriate only in this route-specific sense, which is how it is written. The sharp-$I_1$ statement is correctly tagged [numerical].

**3.7 Prop C. Correct; constant re-derived.**
- The cutoffs exist with the stated bounds. A piecewise-quadratic radial profile has $|\psi'|\le4/\delta$, $|\psi''|\le16/\delta^2$ and $|\psi'/r|\le8/\delta^2$, so $|\Delta\psi|\le24/\delta^2$.
- The signs in the Duhamel formula and the integration by parts were checked.
- Kernel bounds, with $d=|z|\ge\delta/2$:
  - $\sup_\tau(4\pi\tau)^{-1}e^{-d^2/4\tau}=1/(\pi e d^2)$;
  - $\sup_\tau|z|(8\pi\tau^2)^{-1}e^{-|z|^2/4\tau}=8/(\pi e^2|z|^3)$.
- The bound $\iint_{\operatorname{supp}\zeta'}\rho\le\frac{\delta^2}2M$ gives the $1/\pi$ term. The total is $0.318+22.06+14.99=37.4\le40$.
- This is a standard interior estimate (§6).
- The remark after Prop C says that points where $\rho(t_*)\ge c\gamma^{1/2}/T$ lie in $\{|x|>r_1-\sqrt{40T/c}\,\gamma^{-1/4}\}$. It is vacuous unless $\sqrt{40T/c}\,\gamma^{-1/4}<r_1$, i.e. $\gamma>1.1\cdot10^{11}T^2$ for $c=2.4\cdot10^{-4}$, but it is not false.

**3.8 Theorem B. Correct.**
- Step 1: $\rho_2(t)\le\theta\eta$, and (4.2) [eq:div_thm] gives $\partial_r\Phi\ge H_+'$. This requires $\rho_2(t)$ to be radial, which holds in the radial setting.
- Step 2:
  - Prop 4.2 [lemma:FP_comparison] (l. 1154–1170) was checked verbatim. It allows time-dependent $H_i(\cdot,t)$, and requires $H_2$ radial, $\partial_rH_2\ge\max_\phi\partial_rH_1$, and ordered data.
  - Here $u_1=\rho^+$, $H_1=H_+$, $u_2=\hat\rho$ and $H_2=\Phi(\cdot,t)$. The direction is correct: the stronger inward drift gives the more concentrated solution.
  - $\rho_1\le\hat\rho$ follows from positivity, since the source $\epsilon\rho_1\rho_2$ is nonnegative.
  - The independent SDE comparison is also correct (same BM, same radial initial law, ordered drifts, localized away from 0).
- Step 3:
  - $m_2(0)-m_2(t)=\epsilon\iint\rho_1\rho_2\le\epsilon\theta\int_0^t\int_{B_{R_\eta}}\rho^+$;
  - superposition holds for $\rho^+$, since $\nabla H_+$ is smooth and bounded by $\gamma R_\eta/2$;
  - $s\mapsto\mathbb P(T_{R_\eta}\le s)$ is monotone.
- Step 4:
  - the generator of BESQ$^{2-2\nu}$ is $2y\partial_{yy}+(2-2\nu)\partial_y$. For $\phi=A^{\nu-1}e^{-\lambda y/A}$ with $A=1+2\lambda(s-t)$, re-computation gives $\partial_t\phi+\mathcal L\phi=0$;
  - $\phi$ is bounded on $[0,s\wedge T_0]$, and $M_{T_0}=A^{\nu-1}\ge1$;
  - optimizing at $A=y_0/(2s(\nu-1))$ gives exactly $e^{-(\nu-1)\mathsf h(u)}$;
  - $\mathbb E_{y_\eta}T_0=y_\eta/(2(\nu-1))$. Markov's inequality with $s'=y_\eta/(\nu-1)$ gives probability $\ge1/2$;
  - the auxiliary BESQ below $y_\eta$ is used only through the law of the hitting time of $y_\eta$. That law equals the law of $T_{R_\eta}$, by pathwise uniqueness up to that time.
- Step 5 (B3):
  - $\nu\in[\gamma/4,0.3025\gamma]$, because $\pi\le\|\eta\|_1\le\pi R_\eta^2$;
  - $\nu-1\ge\gamma/5$ if and only if $\gamma\ge20$;
  - $s'\le2.5R_\eta^2/\gamma\le t$ if and only if $L^2\ge250R_\eta^2$;
  - $u\ge L^2/(32t(\nu-1))=3.125\gamma/(\nu-1)\ge10.33$;
  - $n\mapsto n\,\mathsf h(a/n)$ is decreasing, because its derivative is $-\log(a/n)<0$;
  - $\mathsf h(10.3306)=6.9955$, and $0.3025\times6.9955=2.1161$;
  - the final inequality is equivalent to $\epsilon M_0L^2/\gamma<25\pi e^{2.116\gamma}$, which the stated condition $25\pi e^{2.11\gamma}$ implies.
- Step 6 (B4): $\mathsf h(u)\ge u/2$ for $u\ge6$, and the arithmetic is right.

**3.9 Cor B′. Correct, conditional only on the survey's Thm 1.1.**
The example checks out ($\theta=\chi=\gamma^{1/2}$, $\epsilon=1$, $M_0=B\gamma$):
- $\chi\gamma/\epsilon=\gamma^{3/2}\ge c$;
- (1.6): $M_0\epsilon/\gamma=B$, $\gamma\ge B$, and $M_0/\theta=B\gamma^{1/2}\ge B$;
- (1.5) holds when the support is in $\{L/2\le|x|\le L\}$;
- the regime $\max(303,\gamma\log\gamma)\le L^2<25\pi e^{2.11\gamma}/B$ is nonempty for large γ, and $303\ge250R_\eta^2$.

**3.10 (E1). Not among the audited claims; checked anyway, and correct.**
The deconvolution $T_0=T_1+S$ is right. The Chebyshev window satisfies $J\subset[0,\infty)$ if and only if $\nu\ge4$. The density bound follows from Stirling's lower bound.

## 4. Attacks tried (none succeeded)

1. **Angular smearing in transit.** The angle acquired before arrival is $\alpha_1=O((\log\gamma/\gamma)^{1/2})$, much smaller than the window-induced $\alpha_2\asymp T^{1/2}\gamma^{-1/4}$. Transit does not spread the cluster.
2. **Heavier-than-Chebyshev dispersion of arrival times.** Only the exact variance is used, and it is exact (§3.2).
3. **Escape inward before $t_*$.** Controlled by (G3) with $w^2=8\log32\cdot\Delta$: the escape probability is $2/32$.
4. **Re-exit to the far field.** Controlled by (G1) and (G2); the drift outside the rim is at most $-\kappa(r-r_1)$ with $\kappa\approx0.85\gamma$.
5. **$t_*$ depending on the starting point.** It does not, so (1.1) applies to every mixture on $D$.
6. **Data outside the survey's class, or times $t<1$.** Neither: the data are bounded and compactly supported, and $t_*\ge T\ge1$.
7. **The remark meaning radial or spread-out data only.** §6 is explicitly non-radial, and the radial version (A2) fails as well.
8. **Theorem B: comparison direction, time-dependent Φ, BESQ continuation, vacuity.** All four checked (§3.8). B′ shows that the regime of B3 is nonempty inside Thm 1.1's hypotheses.
9. **Numerics.** If the true sup were bounded in γ, the peaks would saturate. Instead they grow like $\gamma^{1/4}$ (ring) and like $\gamma^{1/2}$ times a slowly growing factor (point), the predicted rates (§5).

## 5. Independent numerics

**Method.**
- The radial–angular Fokker–Planck equation (5.1) with potential (4.11) is solved on $[0,R_{\max}]$, with $R_{\max}=\ell+10+4\sqrt T$.
- Unknowns: the masses $Q_{k,i}$ of angular Fourier mode $k$ in radial cell $i$. The operator is $\partial_tq=\partial_r(\partial_rq-\psi'q)-k^2r^{-2}q$, with $\psi=\log r+H$.
- Fluxes:
  - Scharfetter–Gummel near the rim, which reproduces the discrete equilibrium $re^H$ exactly;
  - central fluxes in the far field ($r>1.5$, $|\Delta\psi|\le1.8$), with mesh $h_{\rm far}=\gamma^{-1/2}$.
  - Pure upwind/SG fluxes in the far field add numerical diffusion $(\mathrm{Pe}/2)\coth(\mathrm{Pe}/2)$. This inflates the variance of the arrival time by a relative amount of about $\gamma h^2/48$, and made the ring peak 1.3% low at $\gamma=10^4$ before the change.
- Time stepping: L-stable two-stage SDIRK, $dt=0.01$–$0.04\,\sigma$ with $\sigma=\operatorname{sd}T_1$, and pre-factorized tridiagonal solves.
- Initial data: unit mass in the cell containing $\ell$, with $\ell^2=1+T(\gamma-8)/2$ (so that $\mathbb ET_1=T$). This is a ring for $k=0$; for the point mass at $(\ell,0)$, all modes $k\le K=\lceil6$–$7/\sqrt V\rceil$ are used, with $V=\frac4\gamma\log\ell^2$.
- Mass is conserved to $10^{-12}$. The quantity reported is the peak of $\sup_x\rho$ over $t\ge T/2$.
- What the numerics can and cannot show: they cannot reach $\gamma\ge10^8$, the range of Theorem A. They test the mechanism, the exponents and the constructor's numbers, not the theorem's constants. Those constants sit far below the observed peaks, as they should: at $\gamma=10^8$ the model predicts point peak ≈ 2·10³ against the (A1) bound 2.4, and ring peak ≈ 7.7 against the (A2) bound 0.44.

**Table N1: agreement with `code_A/RESULTS.txt`** ($T=1$).

| γ | ring (auditor) | ring (constructor) | point (auditor) | point (constructor) | equilibrium max (auditor) |
|---|---|---|---|---|---|
| 1e3 | 0.58900 | 0.5892 | 2.768 | 2.7661 (full solve) / 2.7703 (hybrid) | 0.5697 |
| 3e3 | — | — | 5.150 | 5.152 | 0.5969 |
| 1e4 | 0.8842 / 0.8844 | 0.88421 | 10.225 | 10.23 | 0.6145 |
| 3e4 | — | — | 19.1415 | 19.14 | — |
| 1e5 | 1.4738 / 1.4746 | 1.4736 | — | 38.02 | — |
| 1e6 | 2.5357 ($dt=0.02\sigma$, $h_{\rm far}=2\gamma^{-1/2}$) | 2.5364 | — | 140.3 | — |

In the ring entries for $10^4$ and $10^5$, the two values come from two independent runs: the auditor's earlier refinement study ($dt=0.01\sigma$), and a later run with $dt=0.02\sigma$ and $h_{\rm far}=\gamma^{-1/2}$. They differ by at most 0.05%.

At $10^6$, the coarser runs with $dt=0.04\sigma$ gave 2.5517 ($h_{\rm far}=2\gamma^{-1/2}$) and 2.5579 ($h_{\rm far}=\gamma^{-1/2}$), 0.6–0.9% above the constructor's value. That value is converged to $10^{-4}$ (2.53641/2.53668/2.53665 under refinement). Halving $dt$ gives 2.5357, within 0.03% of it. So the excess was time-step error, not a disagreement; at $10^5$, halving $dt$ likewise moved the auditor's value from 1.4746 to 1.4738, against the constructor's 1.4736. The equilibrium maxima agree with the constructor's (0.570 and 0.615 at $10^3$ and $10^4$). At γ = 400 the auditor's equilibrium max is 0.5346, and the constructor's ring peak is 0.5347: no burst is visible yet at that γ.

**Table N2: scaling.**

| γ | ring/γ^{1/4} | point/γ^{1/2} |
|---|---|---|
| 1e3 | 0.1047 | 0.0875 |
| 3e3 | — | 0.0940 |
| 1e4 | 0.0884 | 0.1023 |
| 3e4 | — | 0.1105 |
| 1e5 | 0.0829 | — |
| 1e6 | 0.0802 | — |

- Ring: the local exponents are 0.176 (from $10^3$ to $10^4$), 0.222 (from $10^4$ to $10^5$) and 0.236 (from $10^5$ to $10^6$). They increase towards 1/4, and the ratio decreases towards the model constant 0.0771. This is consistent with (A2)'s $\gamma^{1/4}$ being the true radial rate.
- Point: the local exponent from $10^3$ to $3\cdot10^4$ is 0.569. This is consistent with $\gamma^{1/2}$ times a slowly growing factor (the constructor's $\log$ model fits). The numerics alone cannot separate $\gamma^{1/2}\log\gamma$ from $\gamma^{0.57}$; the constructor says this too, and tags Conjecture D [numerical].
- In all runs the peak is at the rim, $r\in[0.707,0.711]$ (0.7070–0.7075 for $\gamma\ge10^4$), at time $t\approx T+(0.3$–$1)\sigma$.

**Table N3: sup inside the plateau** (ring data). Each entry is $\sup_{t\ge T/2}\sup_{|x|<r_1-\delta}\rho$, with the ratio to the global peak in brackets.

| (γ, T) | global | δ = 0 | δ = 0.01 | δ = 0.03 | δ = 0.1 | δ = 0.3 |
|---|---|---|---|---|---|---|
| (1e4, 1) | 0.8844 | 0.8838 (0.9993) | 0.8650 (0.978) | 0.8295 (0.938) | 0.7270 (0.822) | 0.6144 (0.695) |
| (1e5, 1) | 1.4746 | 1.4740 (0.9996) | 1.4046 (0.953) | 1.2822 (0.870) | 0.9547 (0.648) | 0.6145 (0.417) |
| (1e5, 4) | 0.8449 | 0.8449 (1.0000) | 0.8293 (0.982) | 0.8010 (0.948) | 0.7179 (0.850) | 0.6295 (0.745) |

- At fixed depth δ = 0.3 the sup is flat in γ, at the equilibrium level. At δ = 0 it tracks the global peak (fix F2).
- The burst occupies a layer on the plateau side, of width ≈ $(\sigma)^{1/2}\asymp\gamma^{-1/4}$. This is consistent with Prop C and with the constructor's "rim boundary-layer" picture.

**Table N4: T-dependence** (ring, γ = 1e5).

| T | auditor | constructor |
|---|---|---|
| 1 | 1.4746 | 1.4736 |
| 4 | 0.8449 (0.84485 in a second run) | 0.8442 |

## 6. Literature (novelty)

**Queries run** (OpenAlex is the open bibliographic index named in ROLES.md; arXiv searches are metadata-only).
1. OpenAlex, works citing the survey (arXiv:2004.06441, published as doi:10.4171/jems/1247): 17 citing works, 2020–2026. A second scholarly citation index gave 16 citing works for the arXiv record.
2. OpenAlex, second generation:
   - `filter=cites:W4400651447` (Gong–Kiselev, *Chemotactic reaction enhancement in one dimension*, CMS 2024): 1 hit, *Reaction enhancement by flux-limited chemotaxis* (J. Math. Biol. 2026);
   - `cites:W7142151766` (that flux-limited paper): 2 hits, unrelated;
   - `cites:W7117990451` (De Andrade–Kiselev, *Chemotaxis and reactions in anomalous diffusion dynamics*, SIAM 2026): 2 hits, unrelated;
   - `cites:W3185728124` (*Stirring speeds up chemical reaction*, Nonlinearity 2022): 11 hits, all enhanced-dissipation papers.
3. OpenAlex search "chemotaxis reaction half-time lower bound": only the survey, Kiselev–Ryzhik 2012 (biomixing) and the flux-limited paper.
4. arXiv API queries:
   - `abs:"Fokker-Planck" AND abs:logarithmic AND abs:"convergence to equilibrium"`: 3 hits, unrelated;
   - `abs:"weak Poincare" AND abs:"Cauchy"`: 0;
   - `abs:"Bobkov" AND abs:"Ledoux" AND abs:weighted AND abs:Poincare`: 0;
   - `abs:chemotaxis AND abs:"lower bound" AND abs:reaction`: 2 hits, unrelated (coral-fertilization well-posedness; an inflammation model);
   - `abs:"Keller-Segel" AND abs:"Fokker-Planck" AND abs:"L^infty" AND abs:"heat kernel"`: 0.
5. Full TeX of the chemotaxis–reaction follow-ups, downloaded to `/tmp` and grepped for "lower bound", "sharp", "optimal", "Remark 6.3", "flat top" and $L^\infty$–γ:
   - arXiv:2103.14623 (Gong–Kiselev, 1D);
   - arXiv:2508.13704 (flux-limited chemotaxis);
   - arXiv:2412.19940 (De Andrade–Kiselev, fractional diffusion);
   - arXiv:2107.02913 (Gong–He–Kiselev, random search in fluid flow);
   - arXiv:2211.06933 (Gong–Kiselev, origin of chemotaxis).
6. Web searches:
   - (a) "Fokker–Planck logarithmic potential $L^1$–$L^\infty$ estimate uniform in coupling constant, Carlen–Loss, $\Delta H\ge-\gamma$, optimal γ dependence": nothing relevant;
   - (b) "hitting time squared Bessel process negative dimension inverse gamma (Göing-Jaeschke–Yor)": confirms the law used in §3.2, Theorem B and (E1);
   - (c) "log γ correction, convergence to equilibrium, Fokker–Planck with logarithmic potential, follow-ups of Kiselev–Nazarov–Ryzhik–Yao 2023–2026": nothing beyond the survey.
7. Ryzhik's 2020 lecture notes (mini-course): they cite the survey only for the maximum-principle transport method of its §7. No $L^\infty$ or γ discussion.
8. Kiselev–Xu (suppression of chemotactic blow-up by fluid flows) and Bedrossian–He (suppression of blow-up by shear flows): blow-up suppression for Keller–Segel. They contain no Fokker–Planck $L^1\to L^\infty$ bound in a large coupling constant and no reaction half-time.
9. Published version of the survey (JEMS 2022): Remark 6.3 is still stated as open.

**Findings.**
- No work found addresses Remark 6.3, or proves (or disproves) a γ-free, or any γ-dependent, lower bound on $\sup_{t\ge1}\|P_t\|_{1\to\infty}$ for the flat-top potential.
- No work identifies the $\gamma^{1/2}$ (radial: $\gamma^{1/4}$) arrival-burst transient.
- Every follow-up proves upper bounds on reaction times (1D, flux-limited, fractional, shear) or lower bounds only for the no-chemotaxis time τ_D or for $L^1$ norms in other models.
- The 1D paper (arXiv:2103.14623, l. 176, commented out) repeats the belief that its upper bound is sharp up to $\log\gamma$, without proof. No lower bound on τ_C with chemotaxis was found anywhere.

**Novelty verdicts.**
- (1) Thm A (A1, A2) and the disproof of the Remark 6.3 conjecture: **NEW AS FAR AS WE CAN TELL.** The mechanism, a synchronized arrival burst at the rim, is elementary. Its use here is not in the literature we found.
- (2) Cor A3: **NEW AS FAR AS WE CAN TELL**, as an immediate corollary of (1). Prop C: **standard, not new.** It is the interior $L^1\to L^\infty$ estimate for nonnegative caloric functions (local boundedness à la Moser, or the explicit kernel argument given); only the explicit constant 40 is the constructor's.
- (3) Thm B (B3, B4) and Cor B′: **NEW AS FAR AS WE CAN TELL.** The ingredients are classical: the survey's Prop 4.2, and BESQ hitting-time tails (Göing-Jaeschke–Yor 2003; Revuz–Yor Ch. XI). The result is the chemotactic counterpart of the survey's τ_D lower bound.
- Supporting lemmas (Lemmas 2–4, (E1)) are standard Brownian and Bessel facts, re-proved.

## 7. Cosmetic remarks (no effect on validity)

- In the §0 table, row B says "in general $\tau_C>L^2/(64\max\{0.91\gamma,\log(2+\epsilon M_0L^2)\})$". This omits (B4)'s hypothesis $L^2\ge32R_\eta^2\Lambda/(\nu-1)$, which the theorem itself states.
- The symbol ν means $\gamma/8$ in (E1) but $\gamma\|\eta\|_1/(4\pi)$ in Thm B. A different letter in one place would help.
- The radial bound (A2) exceeds the equilibrium maximum (≈ 0.636) only for $\gamma>4.5\cdot10^8$. It is an asymptotic statement, which is fine, but a sentence saying so would help readers.
- The remark after Prop C is vacuous unless $\gamma>1.1\cdot10^{11}T^2$ (§3.7).
- Conjecture D's $\log\gamma$ is not settled by the numerics (local exponent 0.57); it rests on the heuristic model of §8.1. It is correctly tagged [numerical].
