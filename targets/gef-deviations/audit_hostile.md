# Hostile audit (with literature check) — gef-deviations (N078 = P067-Q8), constructor_A.md

STATUS: DONE (started 2026-12-07 17:20 UTC, finished 17:53 UTC). **No fatal error found.** All 19 audited items are VALID or
VALID WITH FIXES; every fix is minor and fully specified in §2. Literature: the large ($t\asymp r$) and huge ($t\gg r$) deviation
results for smooth linear statistics of GEF zeros are **new as far as we can tell**. Exceptions: the standard tools, the cited
interpolation theorem, the part of Cor. 2.6(2) that falls in Tsirelson's moderate-deviation range (known in a sharper form), and
the order $r^4$ at $t=cr^3$, which is partly known (§6).

Version audited: `constructor_A.md` 2026-12-07 17:17:09 UTC (40658 bytes, unchanged at the end of the audit); `NOTE.md` 17:17:31
(10549 bytes). The auditor's code is `code_audit/audit_checks.py` (single-threaded, about 12 s; its output is summarized in §5).

## 1. Verdicts

| Item | Verdict | Comment / fix |
|---|---|---|
| Lemma 2.1 (Jensen over a lattice cell) | VALID | Cosmetic F2 (null set of $y$) recommended, not required. |
| Lemma 2.2 (almost-diagonal Gaussian vectors) | VALID | Density bound checked; constants exact. |
| Lemma 2.3 (lattice Gram matrices) | VALID WITH FIXES | F1: precise statement of the cited theorem, plus one sentence on the boundedness of the restriction map. With these, the "conditional" tag can be replaced by "cited theorem, hypotheses verified". |
| Theorem 2.4 (Theorem A) | VALID | All three terms of $\kappa$ checked; $N_r$ count checked. |
| Corollary 2.5 | VALID | The sharp slope $4/A_+$ uses Lemma 2.3(2). The slope $0.991\cdot4/A_+$ is elementary ($\pi/3.17=0.99104$). |
| Corollary 2.6 | VALID WITH FIXES | §2 statement correct. F4: the summary line in §0 ("for $1\le t\le r$") needs $h$-dependent constants via monotonicity. |
| Lemma 3.1 (Poisson tails) | VALID | |
| Lemma 3.2 (well event) | VALID | |
| Lemma 3.3 (one-point facts) | VALID | (a) exact formula rechecked; (b) bound $\le1.92$ rechecked; (c) Kolmogorov–Rozanov applied correctly (circular case: $\varrho_{\max}=|c|/\sqrt{\alpha\beta}$). |
| Proposition 3.4 (the well) | VALID | All constants and events (E1)–(E3) checked. |
| Corollary 3.5 | VALID | |
| Corollary 3.6 | VALID | Quantifiers checked: $\lambda_0,c_0,r_0$ depend only on $(h,\delta)$. |
| Lemma 3.7 (change of measure) | VALID | |
| Proposition 3.8 (Gaussian tilt) | VALID | |
| Corollary 3.9 | VALID | |
| Theorem 4.1 | VALID WITH FIXES | F3: the existence of both limits as $\kappa\to\infty$ (not only the lower one) uses Lemma 2.3(2). Elementary statement: $\frac{4\pi}{3.17A_\pm}\le\liminf c_\pm/\kappa\le\limsup C_\pm/\kappa\le\frac4{A_\pm}$. |
| Theorem 4.2 | VALID | Sharp constant uses Lemma 2.3(2); elementary version within the factor $0.991$. |
| Proposition 4.3 | VALID | (i) the threshold $4/A_+$ uses Lemma 2.3(2), the threshold $4\pi/(3.17A_+)$ is elementary; (ii) is elementary. |
| Corollary 4.4 | VALID | Normalization $\sigma^2=\zeta(3)/(16\pi)$ re-derived independently (§3.12). |
| (not in the list) Remark 4.5 | VALID as tagged | Uses Krishnapur's overcrowding theorem in the regime $r\to\infty$, $m=r^\alpha$, $\alpha>2$, which the HKPV book's notes to Ch. 7 confirm is covered by that paper. |

Fatal errors: **none**. Quantifier, limit-interchange and constant errors: none affecting any statement.

## 2. Fixes (all minor, fully specified)

**F1 (Lemma 2.3(2): citation and one missing sentence).** Replace the citation paragraph by the following.

*Theorem (Seip, J. Reine Angew. Math. 429 (1992) 91–106; the sufficiency part with Wallstén, ibid. 107–113; announced in Bull.
AMS 26 (1992) 322–328, arXiv:math/9204238, Theorem 1.2).* Let $d\mu_\alpha=(\alpha/\pi)e^{-\alpha|z|^2}dm$ and $F^2_\alpha=
L^2(\mu_\alpha)\cap\{\text{entire}\}$. A discrete set $\Gamma$ is a set of interpolation (for every $(a_j)\in\ell^2$ there is
$f\in F^2_\alpha$ with $e^{-\alpha|z_j|^2/2}f(z_j)=a_j$ for all $j$) if and only if $\Gamma$ is uniformly discrete and
$D^+(\Gamma)<\alpha/\pi$ (Beurling–Landau upper uniform density).

I checked this statement in the announcement's text. The constructor's space $\mathcal F$ is exactly $F^2_1$, and
$e^{-|z|^2/2}f(z)=\langle f,\tilde k_z\rangle$. The set $y+L\mathbb Z^2$ has separation $L$ and $D^+=L^{-2}$, so the hypothesis
is $L^2>\pi$. (Seip's Remark 2: the von Neumann lattice $\sqrt{\pi/\alpha}\,\mathbb Z^2$ is critical. This agrees with the
numerics in §5.)

Add one sentence before the open-mapping argument: *the restriction map $R:f\mapsto(\langle f,\tilde k_z\rangle)_{z\in\Gamma}$
is bounded $\mathcal F\to\ell^2(\Gamma)$, since its adjoint satisfies $\|R^*a\|^2=a^*\Sigma a\le(1+\epsilon_L)\|a\|^2$ by part 1
(valid for every $L>0$); hence $R$ is a bounded surjection and the open mapping theorem applies.* The rest of the proof
($a^*\Sigma a\ge M^{-2}\|a\|^2$) is correct as written; I rechecked the conjugations.

With F1 the dependence is on a published theorem whose exact hypotheses are verified. I recommend changing the tag
"[conditional on the cited theorem]" to "[cited theorem; hypotheses verified]", and correspondingly in Cor. 2.5, Thm 4.1, Thm 4.2,
Prop. 4.3(i) and §0. Whether to keep the word "conditional" is a policy decision for the coordinator; mathematically nothing is
missing.

**F2 (Lemma 2.1, cosmetic).** Add: "For $y$ outside a countable set, no point of $y+L\mathbb Z^2$ is a zero of $F$. So a.s.
$S(y)$ is finite for a.e. $y$ and $S\in L^1(Q)$, and Jensen's inequality is applied to the $L^1$ function $\theta L^2S$."
(The integrand $e^{\theta L^2 S}$ may equal $+\infty$ on a null set of $y$; this does not affect the integral.)

**F3 (Theorem 4.1, last claim; same in §0 Theorem C(a)).** Replace "[the lower limit conditional on Lemma 2.3(2); …]" by "[both
limits use Lemma 2.3(2); using Gershgorin only: $\frac{4\pi}{3.17A_\pm}\le\liminf_{\kappa\to\infty}\frac{c_\pm(\kappa)}{\kappa}
\le\limsup_{\kappa\to\infty}\frac{C_\pm(\kappa)}{\kappa}\le\frac{4}{A_\pm}$]". As written, the existence of
$\lim C_\pm(\kappa)/\kappa$ also uses the lower bound $c_\pm\le C_\pm$ together with Cor. 2.5.

**F4 (§0 "Corollary A2", $t$-units; also the ledger entry C7 if it copies it).** Cor. 2.6(2) proves the $t$-bound for
$1\le t\le1.68R_0^2Gr$ and $r\ge r_2(h)$. Here $r_2(h)$ is chosen so that $r\ge2\sqrt2L/R_0$ for
$L^2=\max(9,2\log(144R_0^4G^2r^2))$; this suffices for all $t\ge1$. If $1.68R_0^2G<1$, the remaining range $1.68R_0^2Gr<t\le r$
follows from monotonicity in $\lambda$ and the bound at $\lambda=1.68R_0^2G$: there $-\log P_\pm\ge c_hr^2\ge c_ht^2$. So the
summary statement holds with $h$-dependent $c',C'$ (with $C'\ge e$) and $r\ge r_2(h)$. State this explicitly.

Optional remark (not a fix). §1.1 proves the representation for $\phi\in C^2_0$ with uniform convergence of
$\Delta\phi_\epsilon$. For Remark (i) after Thm 2.4 ($h\in C^{1,1}_0$), use instead bounded a.e. convergence
$\Delta\phi_\epsilon\to\Delta\phi$ and dominated convergence ($\log|F|\in L^1_{loc}$). The conclusion is unchanged.

## 3. Line-by-line notes (what was checked)

3.1 **§1.** Identity (1.1) rederived: $\frac1{2\pi}\int r^{-2}g_r\frac{|z|^2}2=\frac{r^2}\pi\int h=\mathbb En(r,h)$ (zero
density $1/\pi$), and $\int g_r=0$ allows adding $\gamma/2$. One-point law, $\mathbb E\hat F(z)\hat F(w)=0$, translation
identity $|\hat F_{z_0}(z)|=|\hat F(z+z_0)|$, and the convexity and Taylor bound of $\phi$ all checked. Numerically
$\max_{|x|\le1/2}\phi/x^2=1.1350$.

3.2 **Lemma 2.1.** Fubini over the disjoint cells $Q+Lk$ (finite sum, since $g_r$ has compact support), Jensen with respect to
the probability measure $L^{-2}dm|_Q$, and Tonelli (joint measurability from the continuity of $\hat F$) are all fine. See F2.

3.3 **Lemma 2.2.** Circular density $\pi^{-N}(\det\Sigma)^{-1}e^{-v^*\Sigma^{-1}v}$; $v^*\Sigma^{-1}v\ge|v|^2/\Lambda_+$;
$\det\Sigma\ge\Lambda_-^N$; the one-dimensional integral equals $a^{1+\theta/2}\Gamma(1+\theta/2)$. The product of the factors
gives exactly the stated bound. Negative exponents down to $>-2$ are allowed because the integrand stays nonnegative and
integrable.

3.4 **Lemma 2.3.** (1) The Gershgorin row sum is at most $\sum_{m\ne0}e^{-L^2|m|^2/2}$, because the differences $z_k-z_j$ are
distinct points of $L\mathbb Z^2\setminus\{0\}$. Recomputed values: $\epsilon_L=1.014967$ ($L^2=\pi$), $0.997772$ ($3.17$),
$0.979979$ ($3.2$), $0.616309$ ($4$), $0.044930$ ($9$); threshold $L^2=3.1662866$. The bound $\max_{a\ge4.5}\epsilon\,e^{a}=
4.04444\le4.05$ confirms $\epsilon_L\le4.1e^{-L^2/2}$ for $L\ge3$, and the analytic proof of $4.05$ is correct. Uniformity in $y$:
$K(z+y,w+y)=e^{i\Im(z\bar y)}K(z,w)e^{-i\Im(w\bar y)}$ checked, and verified numerically (identical smallest eigenvalue to 12
digits).
(2) See F1.

3.5 **Theorem 2.4.** $\theta<2/(L^2A_+)$ gives $\theta_k>-2$. The factorization of $e^{\theta L^2S}$, the identity
$\log\Gamma(1+x)+\gamma x=\phi(x)$, $\log\Lambda_+\ge0$ (since $\operatorname{tr}\Sigma=N$), $\kappa\ge0$ termwise (so $|K_y|$
may be replaced by $N_r$), the cell-counting bound $N_r\le\pi(R_0r+2\sqrt2L)^2/L^2$, and Chernoff with
$P_+=\mathbb P\{X_r>2\pi r^2\lambda\}$ are all correct. $\kappa<\infty$ because $\phi$ is finite on
$[-\theta L^2A_+/2,\theta L^2A_-/2]\subset(-1,\infty)$. The $P_-$ version via $-h$ swaps $A_\pm$ and keeps $G,R_0$.

3.6 **Cor. 2.5.** $2\pi\theta=\frac4{A_+}\frac{1-\delta'}{1+\delta'}$; for $r\ge1$, $N_r\le\pi(R_0+2\sqrt2L)^2r^2/L^2$; and
$\lambda_1=2\pi(R_0+2\sqrt2L)^2\kappa/(\delta L^2)$ gives the claim uniformly in $r\ge1$. At $L^2=3.17$:
$\Lambda_-=1-\epsilon_L=0.00223>0$.

3.7 **Cor. 2.6.** $\log\frac{1+\epsilon}{1-\epsilon}\le\frac{2\epsilon}{1-\epsilon}\le2.0942\epsilon$; the middle term is at most
$\epsilon/2$; $\phi(x)\le\frac{\pi^2}{24}\theta^2L^4G^2$ with $\pi^2/24=0.4112$. (1) $2.6\epsilon_3=0.1168$;
$\frac{4\pi}9\cdot0.537=0.7498$; $6.75/\pi=2.1486\le2.2$; also needs $r\ge6\sqrt2/R_0$ (stated in §0). (2) The optimizing
$\theta$ is admissible iff $\lambda\le1.68R_0^2G$; $10.4\cdot3.36=34.944<144/4.1=35.122$; and
$\log(144R_0^4G^2/\lambda^2)\ge\log(144/1.68^2)>0$. Correct.

3.8 **Lemma 3.1 / parameters.** The Bennett-type bounds are standard. (P1): $\frac{9\rho^2s}{2(\rho^2+\rho\sqrt s)}\ge\frac{27s}8$
when $\sqrt s\le\rho/3$. (P2): $x\ge\frac34\mu$ gives $e^{-9\mu/32}$. $n_0\le2\rho^2+1\le2.125\rho^2$ for $\rho^2\ge8$;
$2\sqrt{n_0}\le2.9155\rho$; $4n_0\le8.5\rho^2\le9\rho^2$, so (P2) holds on $|z|\ge3\rho$.

3.9 **Lemma 3.2, Prop. 3.4.** $\mathbb P\{|\xi|\le e^{-s}\}\ge\frac12e^{-2s}$. The conditional second moments vanish across
coefficients by rotation invariance. (E1): the conditional mean is $\le2e^{-2s}$; Markov at $8e^{-2s}$; Jensen gives
$\int\tilde u\,d\mu_1\le-s+\frac32\log2$; $\frac32\log2+\frac\gamma2=1.32833<1.34$. (E2): $\tilde g\le0$ on
$D(0,3\rho)\supset\mathrm{Ann}$; $|\mathrm{Ann}|\le\pi(7\rho^2+4)$; $(\log2+\frac\gamma2)=0.9818$; $0.99\cdot4\pi=12.44\le12.5$.
(E3): on Out, $p_\ge\ge1-e^{-9/8}>\frac12$. Mean: $\frac12|\log p_\ge|\le p_<$ and $|\hat P|^2/(2p_\ge)\le n_0p_<$, which
integrate to $G(1+n_0)\frac{32\pi}9e^{-9n_0/8}$. Variance: Kolmogorov–Rozanov with $\operatorname{Var}\le2$; $|\varrho_T|\le
2(e^{-|z-w|^2/2}+\sqrt{p_<p_<})$; $\int e^{-|w|^2/2}=2\pi$; $(\int_{\rm Out}\sqrt{p_<})^2=(\frac{64\pi}9)^2e^{-9n_0/8}$. The
bound on $V_{\rm out}$ is uniform in $P$, so $E_3$ may be defined with that bound. $4\sqrt2\pi=17.77\le6\pi$. The union bound
gives conditional probability $\ge\frac14$. $n_*(G)$ is finite (computed: $3,7,11,15,24$ for $G=0.1,1,10,10^2,10^4$).

3.10 **Cor. 3.5, 3.6.** In Cor. 3.5 the threshold exceeds $2\pi r^2\lambda$ as soon as the stated $0.01$-condition holds
(rechecked algebraically), and $\eta^2(2s+\log2)=\frac{4\lambda}{A_\eta}+\eta^2(2.68+\log2+\frac{14G}{A_\eta})$. Cor. 3.6:
$s\le\frac{\epsilon^2\rho^2}9$ (the two halves are each $\frac{\epsilon^2\rho^2}{18}$); $n_0\le(1+2\epsilon)\rho^2$;
$2s+\log2\le2s(1+\epsilon)\le\frac{4\lambda}{A_\eta\eta^2}(1+\epsilon)^2$. (The proof's condition
$2s_1\le\frac{2\epsilon\lambda}{A_\eta\eta^2}$ is stronger than needed.) All conditions on $r$ are independent of $\lambda$ and
vice versa. Correct.

3.11 **Lemma 3.7, Prop. 3.8, Cor. 3.9.** Lemma 3.7: $\mathbb P(E)\ge\mathbb E_Q[e^{-\ell};E]$, Jensen, and
$\mathbb E_Q\ell_-\le e^{-1}$. Prop. 3.8: (i) exact entropy formula, and $e^{-x}-1+x\le x^2/2$. (ii) On $D_\rho$, $p_\ge\le
e^{-27s/8}\le a^2$ and $-\log\sigma_Q^2\ge2a(1-a^2e^{2a})$; the annulus $\rho\le|z|<3\rho$ contributes $\ge0$;
$2\cdot\frac{32\pi}9=22.34\le23$. (iii) $\int|K_Q(z,\cdot)|^2=\pi e^{-|z|^2}\sum\sigma_n^4|z|^{2n}/n!\le\pi$;
$\operatorname{Var}\log|N_{\mathbb C}(0,\sigma^2)|=\pi^2/24$; $\pi^4e^{0.2}/24=4.957$. Cor. 3.9: $f(a)=a(1-a^2e^{2a})$ satisfies
$f(0.1)=0.09878$ and $\min_{[0,0.1]}f'=0.961>0$; $8/0.98779^2=8.199\le8.21$; Chebyshev's ratio is $O(r^{-1})$; $n_0=\eta^2r^2+O(r)$.

3.12 **§4.** Thm 4.1 is a correct combination of Cor. 2.5, 2.6, 3.5 and 3.9 (intermediate $\kappa$ by monotonicity); see F3.
Thm 4.2: given $t/r\to\infty$ and $t/r^3\to0$, eventually $\lambda\ge\max(\lambda_0,\lambda_1)$ and $\lambda\le c_0r^2$. The
two-sided version holds since $\max(P_+,P_-)\le P_++P_-\le2\max$ and $\max(A_+,A_-)=G$. The "$t=cr^3$, $c\le c_0(\delta)$"
statement is correct with these quantifiers. Prop. 4.3: (i) $L^2<4\pi/(\theta A_+)$ is equivalent to
$\frac\theta{2\pi}<\frac2{L^2A_+}$; (ii) $\Lambda_r\ge\theta r^2\lambda+\log P_+(r,\lambda)$ at $\lambda=c_0r^2$ gives
$\delta c_0r^4$. Cor. 4.4: I re-derived $\operatorname{Var}X_r\approx\frac{\pi\zeta(3)}4r^2\|\Delta h\|_2^2$ from
$\operatorname{Cov}(u(z),u(w))=\frac14\mathrm{Li}_2(e^{-|z-w|^2})$ and $\int\mathrm{Li}_2(e^{-|x|^2})dm=\pi\zeta(3)$. Hence
$\operatorname{sd}(r\bar n)=\sigma\|\Delta h\|_2$ with $\sigma^2=\zeta(3)/(16\pi)$, and the threshold
$K>8\sigma\|\Delta h\|_2/A_+$ is right. This does not contradict Tsirelson's theorem, whose hypothesis $t\log^2r/r\to0$ fails at
$t=Kr$; the corollary says only that the range cannot be extended to $t\le Kr$ for large $K$.

## 4. Attacks tried (special cases and consistency checks); all survived

- **Hole probability versus the upper bound.** Take $h=(1-|z|^2)_+^2$, which is $C^{1,1}$ and allowed by Remark (i):
  $\Delta h=-8+16|z|^2$ on the unit disc, $A_\pm=8$, $\mathbb En(r,h)=r^2/3$. On the hole event $\{n(r)=0\}$ one has
  $\bar n(r,h)=-r^2/3$, so $P_-(r,\lambda)\ge e^{-(e^2/4+o(1))r^4}$ for every $\lambda<r^2/3$. Thm 2.4 gives
  $-\log P_-(r,\lambda)\ge(\frac12-\delta)r^2\lambda$, which tends to $(\frac12-\delta)\frac{r^4}3$ as $\lambda\uparrow r^2/3$.
  These are consistent, since $\frac16<\frac{e^2}4$.
- **Deterministic cap for $h\ge0$.** $P_-(r,\lambda)=0$ for $\lambda\ge\frac{r^2}\pi\int h$, while Cor. 3.6 claims $P_->0$ up to
  $\lambda=c_0r^2$. The well's gain is at most $A_\eta\pi\eta^4r^4/9$, and subharmonicity of $h-A_\eta|z-w_0|^2/4$ on
  $D(w_0,\eta)$ gives $\int h\ge\pi A_\eta\eta^4/8$. So the gain stays below the cap $2r^4\int h$; no contradiction.
- **Fixed $r$, $\lambda\to\infty$.** Overcrowding makes $-\log P$ superlinear in $\lambda$. Thm 2.4 claims only linear growth,
  and the lower bounds on probabilities are claimed only for $\lambda\le c_0r^2$. Consistent.
- **Gaussian value between the bounds.** For small fixed $\lambda$, the Gaussian rate
  $\frac{8\pi\lambda^2}{\zeta(3)\|\Delta h\|_2^2}$ lies above the Cor. 2.6(2) lower bound (since $\|\Delta h\|_2^2\le\pi R_0^2G^2$
  and $0.104\le6.655$). It also lies below the Cor. 3.9 upper bound (since $\|\Delta h\|_2^2\ge\pi\eta^2A_\eta^2$ and
  $8/\zeta(3)=6.655\le8.21$). So neither bound contradicts a possible persistence of Gaussian asymptotics at small $\kappa$.
- **Slope matching.** Upper bound: integrability $\theta_k>-2$ at density $1/L^2\to1/\pi$ gives $2\pi\cdot\frac2{\pi A_+}=
  \frac4{A_+}$. Lower bound: a well of depth $s$ on $\approx\rho^2$ coefficients gains $A\pi\rho^2s$ in $X_r$ at cost
  $\approx2\rho^2s$, so the cost per unit of $X_r$ is $\frac{2}{\pi A}$, i.e. $\frac{4}{A}r^2\lambda$, independent of $\rho$.
  Both mechanisms give the same constant. A heuristic check with the Zeitouni–Zelditch/Ghosh–Nishry functional (deep-well limit,
  cost $\frac2\pi\int\psi$ for lowering $\log|\hat F|$ by $\psi$) also gives slope $4c/A_+$ at $t=cr^3$, $c\to0$.
- **Sign conventions.** $P_+$ is governed by $A_+=\max(-\Delta h)$ in both proofs: negative $\theta_k$ sit where $\Delta h<0$,
  and the well sits at a minimum of $\Delta h$. The swap $h\to-h$ is used consistently.
- **The critical density $1/\pi$** was checked against the published theorem (F1) and numerically (§5).

## 5. Numerics (`code_audit/audit_checks.py`; evidence only)

- All explicit constants in §§2–3 were recomputed (output lines match every number quoted in §3), including
  $\max_{|x|\le1/2}\phi(x)/x^2=1.1350$. Monte Carlo ($2\cdot10^6$ samples) gives $\operatorname{Var}\log|b+\zeta|=0.4110$,
  $0.4056$, $0.3433$, $0.1414$, $0.0204$ at $|b|=0,0.5,1,2,5$, all below $\pi^2/24=0.4112\le2$.
- Smallest eigenvalue of the Gram matrix of $\hat F$ at $n\times n$ sections of $y+L\mathbb Z^2$ (random $y$). Finite sections
  decrease to the infimum of the spectrum of the infinite Gram operator, so these values are upper bounds for the Riesz constant.

  | $L^2$ | $1-\epsilon_L$ | $n=6$ | $12$ | $18$ | $24$ | $30$ | $40$ |
  |---|---|---|---|---|---|---|---|
  | 2.9 | $-0.176$ | 2.8e-2 | 2.0e-5 | 4.5e-11 | ≈0 | ≈0 | ≈0 |
  | 3.0 | $-0.106$ | 5.5e-2 | 9.1e-4 | 7.1e-7 | 2.0e-11 | ≈0 | ≈0 |
  | $\pi$ | $-0.015$ | 1.1e-1 | 3.4e-2 | 1.6e-2 | 9.2e-3 | 6.0e-3 | 3.4e-3 |
  | 3.17 | $+0.0022$ | 1.3e-1 | 5.2e-2 | 3.7e-2 | 3.3e-2 | 3.25e-2 | 3.24e-2 |
  | 3.3 | $+0.077$ | 2.1e-1 | 1.67e-1 | 1.67e-1 | 1.67e-1 | 1.67e-1 | 1.67e-1 |
  | 4.0 | $+0.384$ | 6.2e-1 | 6.07e-1 | 6.06e-1 | 6.06e-1 | 6.06e-1 | 6.05e-1 |
  | 9.0 | $+0.955$ | 9.64e-1 | 9.64e-1 | 9.64e-1 | 9.64e-1 | 9.64e-1 | 9.64e-1 |

  Below $\pi$ the eigenvalue collapses to rounding level (oversampled, so linearly dependent in the limit). At $L^2=\pi$ it decays
  like $n^{-2}$ (exponent $\approx1.9$ between $n=30$ and $40$): the critical von Neumann lattice, not a Riesz sequence. For
  $L^2\ge3.17$ it stabilizes at a positive value that is always at least the Gershgorin bound $1-\epsilon_L$. This matches the
  normalization "$L^2>\pi$" of Lemma 2.3(2). The constructor's §6 numbers ($\epsilon_L$ values, $1.135$, variance $0.34397$ at
  $|b|=1$) were reproduced.

## 6. Literature check

### 6.1 Sources read (text checked, PDFs kept in /tmp only)
- Nazarov–Sodin, ICM 2010 survey (arXiv:1003.4237): the source of the question; no large or huge deviation result for smooth
  statistics is stated there.
- Sodin, Math. Res. Lett. 7 (2000), Thm 3 (arXiv:math/0007030): verified $\mathbb P\{\int\phi(dn-\mathbb Edn)\ge\lambda\}\le
  3e^{-2\pi\lambda/\|\Delta\phi\|_1}$. This is scale invariant, with no gain in $r$. (The HKPV book, Thm 7.1.1, prints the weaker
  constant $\pi$.)
- Hough–Krishnapur–Peres–Virág, *Zeros of Gaussian Analytic Functions and Determinantal Point Processes* (AMS ULS 51, 2009),
  Ch. 7 in full: the Offord-type estimate, hole probabilities, and the Sodin–Tsirelson bound
  $\mathbb P(|n(r)/r^2-1|\ge\delta)\le e^{-c(\delta)r^4}$ (indicator only). The notes cover the JLM conjecture (settled for
  indicators by Nazarov–Sodin–Volberg) and Krishnapur's overcrowding, including the regime $m=r^\alpha$, $\alpha>2$. Nothing on
  smooth statistics at $t\gtrsim r$.
- Sodin–Tsirelson III (Israel J. Math. 147 (2005)): macroscopic deviations and the hole probability for $n(r)$ only.
- Tsirelson, arXiv:0801.1050 and arXiv:1909.03238: moderate deviations for smooth statistics with $t\log^2r/r\to0$.
- Ghosh–Nishry, CPAM 72 (2019) (arXiv:1609.00084), as summarized in `NOTE.md` §3: only conditional deviation inequalities
  (hole or $n(r)\lessgtr pr^2$, $p\ne1$), with no lower bound. Ghosh–Nishry, Constr. Approx. 48 (2018) (survey): the
  Zeitouni–Zelditch LDP at speed $N^2$ is for Weyl polynomials, not for the GEF statistic in question.
- Ghosh–Lebowitz survey (arXiv:1608.07496): nothing on large deviations of smooth statistics for GEF zeros.
- Nishry's thesis (arXiv:1310.7542): hole probabilities only.
- Feldheim–Haimi–Koliander–Romero (arXiv:2406.20003): its "moderate deviations" are concentration statements for zero counts
  of Weyl–Heisenberg functions, not exponential-scale results for smooth statistics.
- Seip's 1992 announcement (arXiv:math/9204238): see F1.

### 6.2 Searches
arXiv API, titles and abstracts, all dates:
- `abs:"Gaussian entire function(s)"` (22)
- `abs:"Gaussian analytic function(s)" AND abs:deviation(s)` (7+7)
- `abs:"large deviations" AND abs:"linear statistics" AND abs:zeros`
- `abs:"linear statistics" AND abs:zeros AND abs:deviations` (1)
- `abs:"random complex zeros/zeroes"` (4+4)
- `abs:"Gaussian Taylor series"` (2)
- `abs:"hole probability"` (44); `abs:"hole event"` (430, almost all from physics, screened)
- `abs:overcrowding AND abs:zeros` (7)
- `abs:"moderate deviations" AND abs:zeros` (46)
- `abs:"smooth linear statistics"` (30)
- `abs:"Weyl-Heisenberg" AND abs:zeros` (12)
- `abs:"planar Gaussian analytic function"` (6)
- `abs:"linear statistics" AND abs:"Gaussian entire"` (3)
- `abs:"Gaussian entire" AND abs:"deviation"` (2)
- `abs:"Gaussian zeros" AND abs:"large deviations"` (0)
- `abs:zeros AND abs:Fock AND abs:"large deviation"` (3)
- `abs:Offord AND abs:zeros` (18)
- `abs:"linear statistics" AND abs:zeros AND abs:tail` (2)
- `abs:"Gaussian analytic" AND abs:"exponential moment"` (0)
- `abs:"random zeros" AND abs:"large deviations"` (3)
- `abs:"Gaussian entire" AND abs:concentration` (0)
- `abs:"Zeitouni-Zelditch"` (2)

OpenAlex citing-works sweeps (`filter=cites:<id>`, all titles screened):
- Nazarov–Sodin ICM 2010 (37); Tsirelson 2008 (8); Tsirelson V 2019 (1)
- Nazarov–Sodin, "Asymptotic normality revisited" (63)
- Sodin MRL 2000 (89); Sodin–Tsirelson I (153); Sodin–Tsirelson III (84)
- Nazarov–Sodin–Volberg JLM (36)
- Ghosh–Nishry CPAM (24); Ghosh–Nishry Constr. Approx. (30)
- Krishnapur, overcrowding (43); Nishry's 2025 lecture-notes chapter (0)

Closest hits found, none of which proves the claims:
- Kiro–Nishry (rigidity, arXiv:1811.10053)
- Buckley–Nishry–Peled–Sodin (hole probability for Gaussian Taylor series, arXiv:1602.03076)
- Nishry–Wennman (forbidden region and the Zeitouni–Zelditch functional for hole events, arXiv:2009.08774)
- Feldheim–Feldheim–Priya (over/undercrowding for stationary processes on $\mathbb R$, arXiv:2303.14808)
- Drewitz–Liu–Marinescu (large deviations for zeros on punctured Riemann surfaces, arXiv:2109.09156)
- Fenzl–Lambert (disk counting statistics for determinantal processes, arXiv:2003.07776)
- An unrefereed 2026 preprint on large deviations for Hardy–Szegő window counts (arXiv:2608.17509); a different process
- An unrefereed 2026 preprint on hole events for GAFs with power-exponential weights (arXiv:2602.24193)
- Unrefereed 2026 preprints on sum rules and annulus CLTs for Gaussian zeros (arXiv:2610.23697, arXiv:2610.34229)
- Buckley–Marceca–Singer (sampling properties of GEF zeros, arXiv:2508.20746)

### 6.3 Conclusions per claim
- **Standard / known tools:** Lemma 2.2, Lemma 2.3(1) (Gershgorin), Lemma 3.1 (Bennett), Lemma 3.2, Lemma 3.3 (a) and (b)
  (elementary; (a) is classical), Lemma 3.3(c) (Kolmogorov–Rozanov, cited), Lemma 3.7 (entropy change of measure). Lemma 2.3(2)
  is **known** (Seip; Seip–Wallstén 1992); its use to reach the sharp constant appears new.
- **Lemma 2.1** (Jensen over a lattice cell, used for GEF exponential moments): an elementary device. As far as we can tell it
  has not been used in this form before, though discretization on a net plus almost independence is a familiar theme
  (Sodin–Tsirelson III, Nazarov–Sodin–Volberg).
- **Theorem 2.4, Cor. 2.5** (upper bound $e^{-cr^2\lambda}$ with sharp slope $4/A_\pm$ as $\lambda\to\infty$): **new as far as
  we can tell**. The only previous unconditional bound for smooth statistics at $t\gtrsim r$ is Sodin's $e^{-2\pi\lambda/\|\Delta
  h\|_1}$, with no factor $r^2$.
- **Cor. 2.6:** (1) **new as far as we can tell**. (2) **new** for $r/\log^2r\lesssim t\le r$. In Tsirelson's range
  $t\log^2r/r\to0$ it is **weaker than the known sharp asymptotics** (Tsirelson 2008/2019), so only its extension to that range
  is new.
- **Prop. 3.4, Cor. 3.5, 3.6** (well construction, upper bounds on $-\log P$ with slope $4/A_\pm$): **new as far as we can
  tell**. Suppressing the first $n_0$ Taylor coefficients is the classical hole-probability mechanism (Sodin–Tsirelson III,
  Nishry); its use with recentring for smooth statistics, and the constants, are new.
- **Prop. 3.8, Cor. 3.9** (Gaussian tilt at fixed $\lambda$, i.e. $t\asymp r$): **new as far as we can tell**. The technique is
  standard.
- **Thm 4.1** (order $r^2$ for $t\asymp r$), **Thm 4.2** (sharp rate $4rt/A_\pm$ for $r\ll t\ll r^3$), **Prop. 4.3**
  (threshold $4/A_+$ of the speed-$r^2$ CGF) and **Cor. 4.4** (Gaussian asymptotics fail at $t=Kr$, large $K$): **new as far as
  we can tell**.
- **$t=cr^3$, order $r^4$ (small $c$): partly known in spirit.** Macroscopic deviations at speed $r^4$ are known for $n(r)$
  (Sodin–Tsirelson III upper bound; Ghosh–Nishry exact asymptotics for $\mathbb P\{n(r)=pr^2\}$). For smooth $h$ the order $r^4$
  is what that machinery would give, but I found no explicit statement. The slope $4c/A_\pm$ as $c\to0$ is new.
- **Remark 4.5:** a direct consequence of Krishnapur's published theorem, correctly tagged as conditional on it.

## 7. Side remarks on `NOTE.md` (outside the audited items)
- Sodin 2000's constant $2\pi$ is confirmed in the arXiv text; the HKPV book's Thm 7.1.1 has $\pi$ (weaker). No effect.
- The HKPV draft appears to print $\frac{3e^2}4$ as well (the text extraction is ambiguous), the same misprint that `NOTE.md` reports for the
  ICM survey. The value used in §4 above is Nishry's $\frac{e^2}{4}$; the consistency check holds with either value.
