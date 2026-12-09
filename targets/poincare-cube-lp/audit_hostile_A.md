# Hostile audit A — poincare-cube-lp (N205)

Audited: `constructor_A.md`, Version 2 (2026-12-09, end of the session), and `code_A/` in the same state. Notation as in that
file: $R_p(f)=\mathbb E|\nabla f|^p/(\mathbb E|f|^p-|\mathbb Ef|^p)$, $\kappa_p^p=\inf R_p$, $\delta=2-p$. The auditor's scripts
and outputs are in `code_hostile_A/`. Literature copies are kept outside the repository. "INV" means the CRAS 2017 note
(`data/pdf/P117.txt`); "INV18" means the published version (Discrete Analysis 2018:1), whose equation numbers are used below.

## Overall verdict: VALID WITH FIXES

No fatal error was found. Every [proved] claim survives a line-by-line check and an independent recomputation: A1, A2, A7,
the ceiling of §3, A4 for $p\ge2\log_2\frac32$, and A5. A4 for $p<2\log_2\frac32$ is correctly marked conditional.

There is one serious issue, and it concerns novelty, not mathematics. The ceiling of the two-point method in §3 is
implicit in INV18 §3.2 together with INV18 §1, so it cannot be called "NEW". The other issues are minor, and each is
fixed below.

| item | verdict |
|---|---|
| 1. §1, A1 (expansion of $s_{p'}$) | VALID |
| 2. §2, Theorem A2 (local minimality of the dictator) | VALID WITH FIXES (F2.1–F2.3) |
| 3. §2b, Lemma A7a and Proposition A7 | VALID (minor fix F3.1, in a remark) |
| 4. §3, ceiling $\kappa\le1/s_p$ (called "Proposition A4" in §3 and "A3" in §0, §7, §8) | VALID; novelty overclaimed (S1); minor fixes F4.1–F4.3 |
| 5. §4, Boolean functions | VALID (minor fix F5.1) |
| 6. §5, Proposition A5 (certified $\kappa_p<1$ on $[1,1.1122]$) | VALID WITH FIXES (F6.1–F6.3) |
| 7. §6, numerics | correctly labelled as evidence; independent search agrees |
| 8. Novelty | see the last section |

## Issues ranked

**Fatal.** None.

**Serious.**
- **S1 (novelty of the ceiling, §3 and §7).** The file says "NEW AS FAR AS WE CAN TELL (no statement of this obstruction found in
  INV, INV18, or citing works)". INV18 §3.2 ends with: "one may try to use $U(p,q):=M(p,q)$ with $O(p,q):=\tilde O(p,q)$ because
  (29) clearly implies (25). It will definitely give some estimate for the square function but not the sharp one." Here (29)
  is the two-point inequality with $N=1$ and (25) is the Burkholder–Bellman inequality for the dyadic square function. INV18 §1
  records that Davis' sharp estimates (4), (5) hold with the same constants for dyadic square functions. The constants remain
  optimal in the dyadic class, by approximating Brownian motion with dyadic martingales.
  
  Together these give the ceiling in a few lines. Take $M$ with (29) for $b=0$, (H1) and $M(0,0)\le0$. Then $U:=M$ yields
  $\|g\|_p\le\kappa^{-1}\|S(g)\|_p$ for mean-zero $g$, so $\kappa^{-1}\ge s_p$. The Skorokhod argument of §3 supplies exactly this
  approximation step, so it is a valid self-contained proof.
  
  What is not in print, as far as we found, is the explicit bound $\kappa\le1/s_p$ and the first-order comparison
  $1/s_p=1-\sigma\delta+O(\delta^2)$ with $s_{p'}$.
  - *Fix:* in §3 and in the §7 table, replace "NEW AS FAR AS WE CAN TELL" with: "Implicit in INV18 §3.2 (any $M$ with (29) is a
    Bellman function for the dyadic square function, 'not the sharp one') combined with Davis' sharp constants (INV18 §1). The
    explicit ceiling $1/s_p$ and its first-order coincidence with $s_{p'}$ are, as far as we can tell, not stated (minor
    novelty)."
  - Also delete the parenthesis "no statement of this obstruction found in INV, INV18".

**Minor.** All of these are specified in the item sections below.
- F2.1 to F2.3: A2 radius claims, the limit radius, and the derivative values.
- F3.1: §2b Remark (2).
- F4.1 to F4.3: labels, reference numbers, and one step in the §3 proof.
- F5.1: add the closest Boolean result.
- F6.1 to F6.3: one table entry that is too small, stale table entries, and the $p=1$ lower-bound entry.

## 1. §1 (A1): VALID
- **Algebra.** Checked line by line:
  - $c_m'(1)=(-1)^m(m-2)!$;
  - $\partial_\alpha N_\alpha|_{\alpha=2}=\frac12(-x^2+T(x))$, via $(2m)!=2^mm!(2m-1)!!$;
  - $(T'/x)'=4(F-x)/x^2$;
  - the Fubini identity for $T(1)$;
  - the antiderivative step. Since $F'=1+yF$, we have $\frac d{dy}[-(F-y)/y]=-F+(F-y)/y^2$, so $\int_0^1=1-F(1)+\frac12$.
- **Numerics** (`check_A1.txt`, 50 digits):
  - $F(1)$ by quadrature and by the erf form: 1.41068613464244799769...;
  - the series for $T(1)$ minus $(3-2F(1))$ is $3\cdot10^{-52}$;
  - $\partial_\alpha N_\alpha(1)$ by numerical differentiation equals $1-F(1)=-0.410686134642\ldots$;
  - $\partial_xN_2(1)=-2$.
- **Implicit-function step.** The sign is right: $s'(2)=(1-F(1))/2=-\sigma$. One-sided difference quotients at $h=10^{-8}$ agree
  with $-\sigma$ to $10^{-9}$.
- **Smallest zero.** The identification is correct: $N_2\ge\epsilon(2-\epsilon)$ on $[0,1-\epsilon]$, plus uniform convergence
  on compacts. A sign scan on $(0,3)$ confirms that $s_{p'}$ is the smallest zero at $p=1.1,1.5,1.9,1.99$.
- **Constant.** $\sigma=0.2053430673212239988454123557095575206617\ldots$ All quoted $s_{p'}$ and $1/s_p$ values reproduce.
- **Second order.** $(1/s_p-s_{p'})/\delta^2\to0.1188$, which is consistent with §3 Consequence (3).

## 2. §2 (Theorem A2): VALID WITH FIXES
- **Proof.** Correct line by line:
  - the Fourier split, $|h_1|,|k|\le\eta$, $\partial_1f=x_1(1+h_1)$ and $|\nabla f|^2=A+|\alpha+x_1\beta|^2$;
  - $\Psi_A''$, convexity, the inequality $|\alpha+\beta|+|\alpha-\beta|\ge2|\alpha|$, and monotonicity in $A$;
  - $|\alpha|\le\eta$ (average of two gradients of norm $\le\eta$), and the chord bound for the concave $\psi$;
  - Poincaré on $\{-1,1\}^{n-1}$ with $\mathbb E'h_0=0$;
  - binomial coefficients: all $\binom p{2m}>0$ because $2m-2$ factors are negative; the series converges on $|t|\le1$;
    $(\varphi(t)-1)/t^2$ increases; $a^{p-2}\le(1-\eta)^{p-2}$; $\mathbb E'k^2=c^2+\mathbb E'h_0^2$;
  - $|c|\le\|g\|_\infty\le\eta$, and the equality case.
- **Hypotheses.** (i) and (ii) are exactly what the proof uses; besides them it uses only $\eta\le\frac12$ (for $\tau\le1$).
- **Remark (2)** was re-derived independently. The second variation is diagonal in $S$ with coefficient
  $|S|-(2-p)\mathbf 1_{1\in S}-(p-1)$, so its minimum is $\delta$, as claimed.
- **Random test** (`check_A2.txt`). The displayed lower bound holds for 9000 admissible random $g$ on $n=2,3,4$, with minimum
  slack $7\cdot10^{-6}\ge0$.

**F2.1.** In §2 "Certified values" and in §0 ("$\eta=0.43$ for $p\le1.999$"), `local_radius.py` certifies (i) and (ii) only at
sample values of $p$, not on $p$-ranges, so "$\eta=0.5$ for $p\le1.5$" was not certified. The claims are true. To certify
them on whole ranges (`check_A2.py`):
- Using $(1+\tau)(1-\eta)=1$ and $(1-\tau)(1-\eta)=1-2\eta$, write both margins as exponential sums
  $m(\delta)=\sum_jc_j(e^{\lambda_j\delta}-1)$.
- Then $m(\delta)/\delta=\sum_jc_j\lambda_jE(\lambda_j\delta)$, where $E(z)=(e^z-1)/z$ is increasing.
- Bound this on $\delta$-subintervals in interval arithmetic with outward rounding (40 digits).

This certifies $m_1/\delta>0$ and $m_2/\delta>0$:
- for $\eta=0.43$ and $\eta=0.3$, for all $\delta\in[0,1]$;
- for $\eta=\frac12$, for all $p\in[1,1.51]$;
- for $\eta=0.431$, on $[1.999,2)$.

*Fix:* write "(i), (ii) hold with $\eta=0.43$ for every $p\in(1,2)$, and with $\eta=\frac12$ for every $p\in(1,1.51]$ (certified on
the whole range); the maximal radius at sample $p$ is 0.478 (1.7), 0.446 (1.9), 0.438 (1.95), 0.432 (1.99), 0.431 (1.999)".
In §0, replace "$\eta=0.43$ for $p\le1.999$" with "$\eta=0.43$ for all $p\in(1,2)$".

**F2.2.** "The derivative of margin (i) changes sign at $\eta\approx0.4315$, the limit radius": the zero of $m_1'(0)$ is at
$\eta^*=0.431280860644$, and $\eta=0.4315$ fails for small $\delta$. Replace 0.4315 with 0.43128.

**F2.3.** `margins_p2.py` gets $m'(0)$ by numerical differentiation (`mpmath.diff`). Use the closed forms instead. With
$a_1=(1+\eta)^2$, $A_2=a_1+\eta^2$, $\tau=\eta/(1-\eta)$ and
$\Gamma=-\frac{\ln(1-\eta)}{\tau^2}+\frac{(1-\tau)^2\ln(1-2\eta)}{2\tau^2}$:
$$m_1'(0)=-\frac{A_2\ln A_2-a_1\ln a_1}{2\eta^2}+\Gamma,\qquad m_2'(0)=-\ln\eta+\Gamma.$$
At $\eta=0.3$ these give $0.35196863$ and $2.33138907$, matching the file (`check_A2_closed_forms.txt`). Alternatively, cite the
F2.1 certificate, which makes $\delta_0$ explicit ($\delta_0=1$ with $\eta_0=0.43$). The constructor's argument (analytic
margins, zero at $\delta=0$, positive derivative) was already rigorous, given derivatives this far from 0. So positivity on
$[2-\delta_0,2)$ does follow.

## 3. §2b (Lemma A7a, Proposition A7): VALID
**Lemma A7a.**
- The derivative formula is correct: the $\log|b|$ terms cancel because $\mathbb EF^2=\alpha^2+1$. On 200 random affine $f$ with
  $n\le5$ (`check_A7a.txt`), numerical $\partial_p\Psi_p|_{p=2}$ matches the formula to $4\cdot10^{-30}$.
- On non-dictator affine $f$ the derivative is $<0$; the maximum found is $-0.00196\,|b|^2$.
- The Jensen equality cases are right. $\mathbb Eu(F^2)=u(\alpha^2+1)$ iff $F^2$ is constant, and $u(\alpha^2+1)>u(\alpha^2)$ for
  $\alpha\ne0$. With $\alpha=0$ and $L^2$ constant, the cross terms force a single nonzero $b_i$.

**Proposition A7.** Checked line by line:
- Joint continuity of $\partial_p\Psi$ on $[\frac32,2]\times V$ holds, since $|t|^p\log|t|$ is continuous including at $t=0$.
- The normalization $\mathbb Ef_k^2=1$ is legitimate by homogeneity, and compactness holds in finite dimension.
- *Case 1a.* The MVT gives $\Psi_{2-\delta_k}(f_k)=\Psi_2(f_k)-\delta_k\partial_p\Psi_{\tilde p_k}(f_k)$, and joint
  continuity gives $\to-\partial_p\Psi_2(f^*)=2c_0>0$. An affine $f^*=a\pm cx_j$ with $a\ne0$ correctly falls here.
- *Case 1b.* The use of A2 is legitimate. $\lambda_k\to\pm1$ and $g_k\to0$ in the finite-dimensional $V$, so both the sup norm
  and the Lipschitz norm of $g_k/\lambda_k$ tend to 0, and $R_p$ is scale invariant. A radius uniform as $p\to2$ is needed, and
  F2.1 supplies one ($\eta_0=0.43$ for all $p\in(1,2)$).
- *Case 2.* The Taylor bound with $\xi\in[\frac12,2]$ and $t_k^p\ge t_k^2$ give $R_p(f_k)\ge Q_p(h_k)$. Then $Q_2(h^*)\le1$
  forces $h^*$ linear with $|\nabla h^*|\equiv1$. The constant $\partial_p\log Q_p|_{p=2}=\log2-\frac32=-0.80685$ is right, so
  $Q_{2-\delta}(h_k)\ge1+0.4\delta_k$ eventually. This uses $Q_2(h_k)=\mathbb E|\nabla h_k|^2\ge1$ and
  $-\partial_pQ_{\tilde p}(h_k)\to0.807>0.4$.

**F3.1 (Remark (2) of §2b).** "Symmetric functions show $p_n\ge1.1$ for $n\ge500$" contradicts §6: at $n=500$ the symmetric minimum
at $p=1.1$ is 1.0031, and the crossover is 1.098. Replace it with "$p_n>1.1$ for $n\ge1000$ and $p_n>1.1122$ for $n\ge4000$
(certified, Proposition A5)".

## 4. §3 (ceiling $\kappa\le1/s_p$): VALID (mathematics), novelty: see S1
**Proof checked.**
- (8) with $b=0$, $N=1$ is the hypothesis.
- $\kappa_h$ is a stopping time for $G$, since $\{\kappa_h\ge k\}=\{\sigma_{k-1}<\tau\}\in G_{k-1}$.
- The increments are $a_k\varepsilon_k$ with $\varepsilon_k$ symmetric and independent of $G_{k-1}$ (strong Markov property).
- The finite-$K$ induction is fine.
- $K\to\infty$: domination by $\sup_{t\le\sigma_{\kappa_h}}|B_t|^p$ (BDG) and $(h^2\kappa_h)^{p/2}$ works.
- $h\to0$: $|X_{\kappa_h}-B_\tau|\le2h$. Wald's second identity with $\mathrm{Var}\,\xi=2/3$ is right. Finally
  $|a^{p/2}-b^{p/2}|\le|a-b|^{p/2}$.
- Truncation $\tau\wedge T$ is fine.

**Davis' statement.** It is exactly as quoted in INV18 (5): $\|B_T\|_p\le s_p\|T^{1/2}\|_p$ for $0<p\le2$, sharp, for any stopping
time $T$ of a standard Brownian motion started at 0. The numerics agree: the only positive zero of $N_p$ is $s_1=1.306929728$,
Davis' classical constant. The expansion $1/s_p=1-\sigma\delta+O(\delta^2)$ follows from §1 and is confirmed numerically
(`check_A1.txt`).

**INV's method has this form.** In CRAS, Thm 2.3 (duality) produces
$M(x,y)=\min_{q\le0}\sup_p(px+qy+U(p,|q|))$, which satisfies the two-point inequality (8) of Thm 1.3, and Thm 1.4 then gives
$\mathbb EM(f,|\nabla f|)\le M(\mathbb Ef,0)$. INV18 states the same as Lemma 2.2 (16), (17), Corollary 2.3 (20), and (21).
INV18 (16) is $M\ge\frac{\alpha-1}{\alpha\beta}(|x|^\beta-y^\beta s_\alpha^{-\beta})$, with equality at $y=0$. That is (H1) with
$C=\frac{\alpha-1}{\alpha\beta}$, $\kappa=s_{p'}$ and $M(0,0)=0$. A linear term $Dx$ in the majorant is harmless, because linear functions satisfy (8) with
equality.

**F4.1 (labels).** §3 says "Proposition A4", but §0, §7 and §8 call it A3 and use A4 for the Boolean result. Rename the §3 statement
to Proposition A3.

**F4.2 (references).**
- In "CRAS Thm 1.3/1.4 (= INV18 Thm 2.3 + Lemma)": INV18 has no Theorem 2.3. Use "INV18 Lemma 2.2 ($N=1$) and Corollary 2.3 (all
  $N$)"; CRAS Thm 2.3 is the duality theorem.
- "INV18 (1.6)" for Davis should be INV18 (5).
- "INV18 (2.1)" for $N_\alpha$ should be INV18 (6).

**F4.3 (one step of the proof).** "$0\le\sigma_{\kappa_h}-\tau\le h^2\xi_{\kappa_h}$" holds pathwise. But it does not by itself
give $\mathbb E(\sigma_{\kappa_h}-\tau)\to0$, because $\kappa_h$ selects a size-biased excursion. The bound
"$\mathbb E\sigma_{\kappa_h}\le\max\tau+h^2$" is also stated without proof. Both follow from the strong Markov property at $\tau$:
$$\mathbb E[\sigma_{\kappa_h}-\tau\mid\mathcal F_\tau]=h^2-(B_\tau-B_{\sigma_{\kappa_h-1}})^2\le h^2,$$
the expected exit time from the interval of radius $h$ around $B_{\sigma_{\kappa_h-1}}$, started at $B_\tau$.
- $\sigma_{\kappa_h-1}=\max\{\sigma_k:\sigma_k<\tau\}$ is $\mathcal F_\tau$-measurable.
- Apply Wald to $\kappa_h\wedge K$ and use monotone convergence; this gives $\mathbb E\kappa_h<\infty$.
- Then $\mathbb E|h^2\kappa_h-\tau|\le(\tfrac23h^2\,\mathbb Eh^2\kappa_h)^{1/2}+h^2\to0$.

Add these lines. The conclusion is unchanged.

## 5. §4 (Boolean functions): VALID
- **Kahn–Park.** Quoted exactly (Proc. Amer. Math. Soc. 148 (2020), Theorem 1.1): $\mathbb Eh_S^{\log_2(3/2)}\ge2\mu(S)(1-\mu(S))$.
- **The deduction is correct:**
  - $|\nabla f|^2=h_A$ on $A$ and $h_{A^c}$ on $A^c$, since $\partial_jf\in\{0,\pm1\}$;
  - $h^\beta\ge h^{\beta_0}$ on $\{0,1,2,\dots\}$;
  - $4\mu(1-\mu)=1-(1-2\mu)^2\ge1-|1-2\mu|^p$ for $p\le2$.
- **The conditional part is correctly labelled.** For $1\le p<2\log_2\frac32$, use $|\nabla f|^p\ge|\nabla f|$, because $|\nabla f|\in\{0\}\cup[1,\infty)$. Durcik–Ivanisvili–Roos–Xie, arXiv:2602.20462, Thm 1.3 gives
  $\mathbb E|\nabla f|\ge\mathbb E|f-\mathbb Ef|=4\mu(1-\mu)$. That paper is unrefereed as far as we know, hence "conditional".
- **The $c=1$ two-valued case** is checked: the reduction to $h(q)$, concavity of $h$, and the endpoint values.

**F5.1.** Cite the closest known result: Durcik–Ivanisvili–Roos (arXiv:2407.12674, Adv. Math. 2026), Theorem 1.10. It proves
$\|\nabla f\|_p\ge\|f-\mathbb Ef\|_p$ for Boolean $f$ and $p\ge1.00114$. This is the $T_p$-functional, not the $c_p$-functional.

On Boolean $f$ the two denominators, $1-|1-2\mu|^p$ and $2^p(\mu^p(1-\mu)+\mu(1-\mu)^p)$, are incomparable (`check_misc.txt`):
- at $\mu=\frac14$, $p=1.5$ they are 0.646 and 0.724;
- at $\mu=10^{-4}$ they are $3.00\cdot10^{-4}$ and $2.86\cdot10^{-4}$.

So that theorem neither implies nor is implied by A4. Mention it in §4 and in §7.

## 6. §5 (Proposition A5): VALID WITH FIXES
**Re-runs** (`rerun_cert_*.txt`). All three commands certify as stated: $[1,1.1]$ with 3 sub-intervals, $[1.1,1.1115]$ with 2,
and $[1.1115,1.1122]$ with 1. The bounds are 0.949560, 0.973549, 0.999020, 0.994180, 0.999856 and 0.999878. The independent
$n=2000$ claim also reproduces: $[1.1,1.109]$ with 2 sub-intervals, $R_p\le0.995586$ and $0.999893$.

**Independent re-certification** (`check_A5.py`). My own code, at 40-digit interval arithmetic, is a separate implementation of
the same monotone enclosures. It certifies all six sub-intervals with the same bounds.

**Soundness checks:**
- *Outward rounding.* `mpmath.iv` conversions and powers were tested: 0/300 and 0/200 containment failures.
- *Exact data.* Values with 9 decimals, binomial weights and $m$ are exact rationals.
- *Monotone enclosures.* $c\,a^t$ is monotone in $t$ for $c,a\ge0$, so the upper bound $N$ and lower bound $D$ are valid, and
  $N^{\rm up}<D^{\rm lo}$ forces $D>0$.
- *Coverage.* The command-line endpoints are the same floats in consecutive runs, and $\mathrm{float}(1.1122)>1.1122$, so
  $[1,1.1122]$ is covered with no gaps.
- *Level-$k$ gradient formula.* It is identical to brute force, pointwise in exact rationals, on $n=5,8,11$.

**F6.1.** The table entry $U(1.109)=0.99701$ is below the certified value $0.997012\ldots$, so it is not proved. Round up to 0.99702.

**F6.2.** The entries at $p=1.1,1.104,1.107$ (0.99151, 0.99508, 0.99769) are valid but stale. Re-running the shipped
`cert_table.py` gives $U=0.98877$, $0.99250$, $0.99523$ (rounded up; `rerun_cert_table.txt`). Update them, and §0's
"$U(1.1)=0.9915$".

**F6.3.** The lower-bound column at $p=1$ (0.31831) is not the known bound. $c_1=T_1$, because
$\mathbb E|g+s|-|s|\le\mathbb E|g|$ for mean-zero $g$. So $\kappa_1=T_1\ge2/\pi=0.63662$ (the Ben-Efraim–Lust-Piquard bound
quoted in `NOTE.md`). Use 0.63662 or better.

## 7. Numerics (§6): correctly labelled
Everything in §6, and A6 in §0 and §7, is tagged [numerical] and is not used in any proof. The spot-checks agree:
- the Gaussian linear values $1/\mathbb E|Z|^p$ at all six $p$;
- the slope $\frac12(2-\gamma-\log2)=0.36482$, against the quoted 0.365 (`check_misc.txt`).

My independent search (`search_small_n.py`) covered all $f$ on $\{-1,1\}^n$ with $n=3,4,5$ and
$p\in\{1.05,1.2,1.5,1.8,1.95,1.99\}$. It used BFGS with an analytic gradient (checked to $3\cdot10^{-10}$) and 40–60 starts per
case. The starts included structured adversarial ones: dictator plus spike, dictator plus majority, products, thresholds,
$|S|-1$, $\min(x_1,x_2)$ and subcube indicators. In every case the minimum is $1.0000000000$, attained at $c\,x_j$ (relative
distance $\le10^{-7}$; `search_small_n.txt`). This is evidence only.

The one inconsistency, §2b Remark (2) about $n\ge500$, is F3.1.

## 8. Novelty assessment
**Searches.**
- OpenAlex: works citing the CRAS paper (9 records) and citing INV18 (7 records); titles and abstracts read.
- arXiv abstract queries:
  - "Hamming cube" with Poincaré: 7 hits;
  - "Hamming cube" with Bellman: 3;
  - "two-point inequality": 9;
  - joint papers of Eskenazis and Ivanisvili: 5, on polynomial and Bernstein–Markov inequalities, Gaussian tail spaces, and
    learning low-degree functions.
- Full texts read:
  - arXiv:2602.20462 (Durcik–Ivanisvili–Roos–Xie);
  - arXiv:2407.12674 (Durcik–Ivanisvili–Roos);
  - arXiv:2611.09620, an unrefereed 2026 preprint on $L^1$ Poincaré inequalities with $\ell^q$ gradients, a different
    functional;
  - INV and INV18 in full;
  - the 2018 lecture slides of A. Volberg on these inequalities ("Seems like nobody knows sharp $C_q$ on Hamming cube"), with no
    ceiling and no extremizers.
- The Vasyunin–Volberg Bellman-function monograph (2020) cites INV. Its table of contents has no Hamming-cube section; the full
  text was not checked.

None of these gives an upper bound on $\kappa_p$ ($c_p$) below 1 for $1<p<2$, identifies extremizers for $1<p<2$, or states an
obstruction for two-point/Bellman methods beyond the INV18 §3.2 remark.

| claim | assessment |
|---|---|
| A1, expansion and closed form of $\sigma$ | elementary; not found in the Poincaré literature (agree with the constructor) |
| A2, dimension-free local minimality of $x_1$ | NEW AS FAR AS WE CAN TELL; the proof is elementary |
| A7, $\kappa_{p,n}=1$ on $[p_n,2)$ for each fixed $n$ | NEW AS FAR AS WE CAN TELL; soft (compactness), $p_n$ not explicit |
| ceiling $\kappa\le1/s_p$ (§3) | implicit in INV18 §3.2 + §1; explicit bound and first-order comparison not stated: minor novelty (S1) |
| A4, Boolean $R_p\ge1$ | immediate corollary of Kahn–Park (and of arXiv:2602.20462 for $p<1.17$); cite DIR Thm 1.10 (F5.1) |
| A5, certified $\kappa_p<1$ on $[1,1.1122]$ with explicit $U(p)$ | qualitative statement folklore ($\kappa_1\le\sqrt{2/\pi}$ plus continuity); explicit range and bounds NEW AS FAR AS WE CAN TELL |
| A6, numerics | evidence only |

## Scratch files (`code_hostile_A/`)
- `check_A1.py` and `.txt`: A1 to 50 digits, zeros of $N_\alpha$, the values of $s_{p'}$ and $1/s_p$.
- `check_A2.py` and `.txt`: whole-range interval certificate of A2's margins (F2.1), $\eta^*$ (F2.2), and a random test of the
  A2 inequality.
- `check_A2_closed_forms.txt`: closed-form $m_1'(0)$, $m_2'(0)$ against numerical differentiation (F2.3).
- `check_A7a.py` and `.txt`: Lemma A7a against numerical differentiation; the Case 2 constant.
- `check_A5.py` and `.txt`: outward-rounding tests, the level-$k$ formula against brute force, independent re-certification,
  and the float endpoints.
- `rerun_cert_*.txt`: re-runs of the constructor's certification commands and of `cert_table.py`.
- `check_misc.txt`: Gaussian values; comparison of the Boolean $c_p$- and $T_p$-functionals.
- `search_small_n.py` and `.txt`: an independent search on all $f$ for $n\le5$ (evidence).
