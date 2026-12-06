# Referee report 2 (independent): `paper/energy-chain/main.tex`

"On Nazarov's $L^\infty$ problem for a forced energy-preserving chain", Paata Ivanisvili (23 pp.).

## Verdict: PASS WITH MINOR REVISIONS

Every proof in the paper is correct. I found no mathematical error in Theorems A–F, in Sections 2–6, or in the constants; the theorem statements are true as stated. All numerical values that I recomputed with my own code agree with the paper. The open problem is stated clearly and repeatedly, and numerics and heuristics are labelled. The build is clean, and the author line and acknowledgment follow the writing rules.

Two things must be corrected. One is a misstatement of the scope of a cited result. The other is a false claim inside a heuristic remark; that claim does not affect any theorem.

### Required revisions

**R1. Lines 178 and 180: the range of λ attributed to [CFP2].** Line 178 says the estimate of [CFP2] "is stated there as an inequality, for $\lambda>1$ and data in $\ell^2$". Line 180 says "For $\lambda>1$, exponential convergence to the fixed point is proved in [CFP2]". [CFP2] works only at $\lambda=2^{5/2}$, the three-dimensional scaling.

- The model, displayed in the introduction of [CFP2], is written with the coefficients $2^{5(j-1)/2}$ and $2^{5j/2}$.
- Section 2 ("Functional setting") states "We fix $\lambda=2^{5/2}$".
- The fixed-point section (Section 4) defines $b_j=a_j-\lambda^{-j/3}$ "where $\lambda=2^{5/2}$".
- The monotonicity theorem has the constant $\alpha=2-\lambda^{3/8}$, and its proof opens with "Since $\lambda=2^{5/2}$, we have that $\alpha\in(0,1)$". So the argument needs $\lambda<2^{8/3}$.
- The exponential-convergence theorem uses this $\alpha$, with rate $\beta=(2-\lambda^{3/8})/\sum_j\lambda^{1/3-2j/3}(j+1)$.
- The published abstract (DCDS 26(3), 2010) speaks of "the 3-dimensional scaling" and of $H^{5/6}$.

These quotations were checked against arXiv math/0610815 (the source of [CFP2]) and the journal abstract page.

Replace "for $\lambda>1$ and data in $\ell^2$" (line 178) by "for $\lambda=2^{5/2}$ (the three-dimensional scaling) and data in $\ell^2$". Replace "For $\lambda>1$, exponential convergence…" (line 180) by "For $\lambda=2^{5/2}$, exponential convergence…".

The rest of the attribution is accurate. [CFP2]'s Lemma ("stabilitylemma") is $\frac{d}{dt}\sum_{j\le k}b_j^2\le-\sum_{j\le k}d_j^2+d_{k+1}^2$, with $b_j=a_j-\lambda^{-j/3}$, $d_0=\lambda^{-1/6}b_0$ and $d_j=\lambda^{(j-1)/3}(\lambda^{1/6}b_j-\lambda^{-1/6}b_{j-1})$. At formal $\lambda=1$ this has exactly the shape of Theorem E(d), so "constant-coefficient form" (lines 36, 122, 178, 180) is apt.

**R2. Line 806 (Remark "heuristic: cones cannot overtake the front"): the claim that weights with ratio $\theta<\frac12$ "would give faster cones" is false.** Line 795 asserts that "the computations in them are correct", so this needs fixing even though the remark is heuristic.

The speed $c(1-\theta)/(\theta\ln(1/\theta))$ comes from the decay $W_\theta'\le-\kappa W_\theta$ with $\kappa=c(1-\theta)/\theta$. That decay is proved (line 566) only for $\theta\ge\frac12$, from $q_\theta\ge c(1-\theta)(y-c)^2$. For $\theta<\frac12$ the first term of $q_\theta$ is negative, so $q_\theta\ge0$ does not give the rate $\kappa$.

Concretely, take $f\equiv c^2$ and the admissible data $(c,0,0,\dots)$. Using $q_\theta(c,0)=\theta c^3$ and $q_\theta(0,0)=(1-\theta)c^3$, identity (7) (Theorem C) gives
$$\frac{dW_\theta}{dt}=-2\theta c^3=-2c(1-\theta)\,W_\theta,\qquad W_\theta=\frac{\theta c^2}{1-\theta}.$$
So no decay rate larger than $2c(1-\theta)$ can hold uniformly in the data. The cone speed obtainable from $W_\theta$ is then at most $2c(1-\theta)/\ln(1/\theta)$. This is strictly below $c/\ln2$ for every $\theta<\frac12$, because $\theta\mapsto(1-\theta)/\ln(1/\theta)$ is increasing on $(0,1)$. In other words, such weights give slower cones, not faster ones.

At the remark's own value $\theta=0.34289\ldots$, the front-tip state $(xc,0,c,c,\dots)$ with $x=1.4461429$ has $q_\theta(xc,0)=0$ and total dissipation exactly $cW_\theta$. That caps the speed at $c/\ln(1/\theta)=0.934c$, not $1.791c$. I checked both computations numerically (Section 3.8 below).

The remark's conclusion, that cones stay below the front speed $2c$, is therefore true a fortiori. Suggested replacement for the last two sentences of line 806:

> "Weights with ratio $\theta<\frac12$ do not help. By Remark 4.3 the production can be positive at front tips. Moreover, the decay rate $\kappa=c(1-\theta)/\theta$ is no longer available, since the first term of $q_\theta$ is negative: at the admissible state $(c,0,0,\dots)$, identity (7) with $f\equiv c^2$ gives $W_\theta'=-2c(1-\theta)W_\theta$. So the resulting cone speed is at most $2c(1-\theta)/\ln(1/\theta)<c/\ln2$, still below the front speed $2c$."

### Recommended revisions

**M1. Line 36 (abstract).** The phrase "We isolate the smallest missing statement, a time-averaged bound for a window functional" does not describe ML-Ψ. ML-Ψ (lines 787–789) is a uniform-in-time bound $\Psi(t)\le K_\Psi$, and line 186 describes it correctly as "a uniform bound $\Psi(t)\le K_\Psi$". The time averaging is the expected proof method (line 791), not the statement; the only time-averaged statement in the paper is Proposition 6.7. Replace with "a uniform-in-time bound for a window functional".

**M2. Line 145 (Theorem E(b)).** "while for $j\le ct/\ln2$ only the bound $|u_j(t)-c|\le\sqrt2\,m$ is proved" contradicts the preceding clause read literally, since the cones $j\le vt$ lie inside $\{j\le ct/\ln2\}$. Replace with "while on the whole region $j\le ct/\ln2$ only the bound … is proved".

### Optional

- **O1. Lines 36 and 130.** These say "every site $k\le6800$", while the proof (line 561) shows exactly $k\le6801$. Both are true; consider harmonizing.
- **O2. Line 129.** The proof of D(b) (line 559) gives $k/\sqrt{k-1}$ in place of $(k+1)/\sqrt{k-1}$. The statement could carry the sharper form; as written it is correct.
- **O3. Line 70.** "It is the case $A=1$, $\delta=0$ of the dissipative model … treated in Nazarov's unpublished note". The note fixes $A>1$, $a\ge1$ and $\delta>0$, starts at $u_1$, and forces the first site with $f(t)^2$. Consider "It is formally the case $A=1$, $\delta=0$ (outside the range $A>1$, $\delta>0$ of the note)".
- **O4. Line 734.** "on $60$ sites the values are $7.71$ and $4.8\cdot10^{9}$": the 7.71 is the last site, $u_{59}(60)$. On 60 sites, $u_{29}(60)=1.0000$. Consider naming the site.
- **O5. Line 916 ([Ob]).** Volume 7 (1971) and pages 695–704 agree with the survey [CDF]. The issue number "no. 7" was not independently confirmed.

---

## 0. What was audited, and how

- **File.** `paper/energy-chain/main.tex`: 939 lines, md5 `463501c49621f1c2ac7c7f7783b8c582`, last modified 2026-12-06 13:53 UTC. All line numbers refer to this version. The shipped `main.pdf` has 23 pages, and its text is identical to a fresh build of this file (Section 6).
- **Order of work.**
  1. Read `targets/ROLES.md`.
  2. Read the statements and introduction (lines 1–250).
  3. Wrote the outline in Section 1 below; the scratch copy is timestamped 13:57 UTC, before I read the proofs in Sections 3–5.
  4. Checked all proofs line by line.
  5. Ran numerics with my own integrator.
  6. Checked the sources.
- **Not read.** `AUDIT_paper_1.md`.
- **Not used.** The accompanying scripts in `code/`; all code used here is my own.
- **Constraints observed.** Numerics ran on at most two cores. Downloads and scratch files are in `/tmp`. No git write command was run, and this report is the only file written in the repository.

## 1. Independent outline (written before reading the proofs)

**The identity.** For two solutions $u,v$ (forcings $f,g$), put $e=u-v$ and $s=\frac12(u+v)$. Then
$$e_k'=2s_{k-1}e_{k-1}-s_ke_{k+1}-s_{k+1}e_k,\qquad e_0'=(f-g)-s_0e_1-s_1e_0.$$
Multiplying by $\chi_ke_k$ and summing:
$$\tfrac12\tfrac{d}{dt}\sum\chi_ke_k^2=\chi_0(f-g)e_0+\sum\chi_k\big[(2\theta_k-1)s_ke_ke_{k+1}-s_{k+1}e_k^2\big].$$

- With $\theta=\frac12$ this is the 2^{−k}-weighted (BFM-type) identity.
- With $v\equiv c$ and $g\equiv c^2$, telescope $-c\chi_0e_0^2=\sum c(\chi_{k+1}e_{k+1}^2-\chi_ke_k^2)$, which needs $\chi_Ne_N^2\to0$. Writing $X=x-c$ and $Y=y-c$, the per-site remainder is
$$q=cX^2-2c(2\theta-1)XY+c\theta Y^2+2(1-\theta)X^2Y=c(2\theta-1)(X-Y)^2+c(1-\theta)Y^2+2(1-\theta)\,yX^2.$$
  All three terms are nonnegative for $\theta\in[\frac12,1]$ and $y\ge0$.
- To justify passing to infinitely many sites: each term is absolutely continuous with derivative bounded by $C\chi_k$ on compact time intervals, so dominated convergence makes $W$ Lipschitz with the termwise derivative a.e.

**(i) Site-wise bound from a weighted energy anchored at the forced end.**

- Take $\chi_k=\theta^k$ with $\theta\in[\frac12,1)$, $F=\operatorname{ess\,sup}|f-c^2|$ and $\kappa=c(1-\theta)/\theta\le c$.
- Keep only the $c(1-\theta)Y^2$ part of $q$. This gives
$$W'\le2F|e_0|-(c-\kappa)e_0^2-\kappa W,\qquad |e_0|\le\sqrt W.$$
- Maximize over $|e_0|$. If the maximizer is at the boundary, $W'\le2F\sqrt W-cW$, which is negative iff $W>4F^2/c^2$. Otherwise $W'\le F^2/(c-\kappa)-\kappa W$, which is negative iff $W>F^2/(\kappa(c-\kappa))$.
- For $\theta\le\frac23$ (equivalently $\kappa\ge c/2$), $W>4F^2/c^2$ suffices; for $\theta>\frac23$, $W>F^2/(\kappa(c-\kappa))$ suffices.
- A barrier argument for absolutely continuous functions then gives $W(t)\le\max\{W(0),W^*\}$. Also $W(0)\le m^2/(1-\theta)$ and $|u_k-c|\le\theta^{-k/2}\max\{W(0),W^*\}^{1/2}$.
- Constants:
  - $c=2^{-1/2}$, $\theta=\frac12$ gives $u_k\le2^{-1/2}+2^{(k+1)/2}$.
  - $c=2^{-1/2}$, $1-\theta=1/(k+1)$ gives $u_k\le2^{-1/2}+\sqrt{e/2}\,(k+1)/\sqrt{k-1}$.
  - For constant forcing, flat-then-halving weights $\chi_k=\min\{1,2^{K-k}\}$ give $\max_{j\le K}|u_j-c|\le m\sqrt{K+2}$.

**(ii) Cone convergence for $f\equiv c^2$.**

- With $F=0$ and $\theta=\frac12$, $q_{1/2}\ge\frac c2Y^2$, so $W'\le-cW$.
- Hence $|e_j|\le2^{j/2}\sqrt{W}\le\sqrt2\,m\,e^{(j\ln2-ct)/2}$, which decays uniformly on $j\le vt$ for every $v<c/\ln2$.
- For $\theta\in[\frac12,1)$ the speed is $\kappa/\ln(1/\theta)=c(e^s-1)/s$ with $\theta=e^{-s}$. This is increasing in $s$, so $\theta=\frac12$ is optimal within $[\frac12,1)$.
- The two-solution identity with $\theta=\frac12$ and the same forcing gives the contraction.

**Comparison.** The paper's proofs (lines 488–520, 542–561, 566–571) follow this outline step for step:

- the same three-term decomposition of $q_\theta$ (equation (6), and (17) at line 498);
- the same quadratic $H(\alpha)$ in $|a_0|$;
- the same two thresholds and the same crossover at $\theta=\frac23$ (line 549);
- the same barrier (line 551);
- the same parameter choices for (a) and (b);
- the same flat-then-halving weight for E(c) (line 571);
- the same optimality of $\theta=\frac12$ for the cone speed (line 568).

The paper's proof of D(b) is slightly sharper than my outline, with $k$ in place of $k+1$. The paper's route to $1+1.2\sqrt{k+5}$, via $(k+1)/\sqrt{k-1}\le\sqrt{k+5}$ for $k\ge3$ and part (a) for $k\le2$, is correct. My outline did not cover Theorem E(d) (the limit $K\to\infty$ plus a Barbalat-type argument), so I checked it separately.

## 2. Line-by-line check of the proofs

**Section 2 (lines 190–288).** All correct.

- **Definition 2.1.** The class is locally bounded and absolutely continuous.
- **Local existence (Prop. 2.2).** The fixed-point map is a contraction with $2R^2\tau\le\frac14$ and $4R\tau\le\frac12$.
- **Uniqueness (Prop. 2.3).** The argument uses $t_1$ and $\delta=\min\{T'-t_1,1/(8R)\}$.
- **Positivity (Lemma 2.4).** The integrating factor works without any sign assumption on $u_{j+1}$.
- **Maximal solution (Prop. 2.5).**
- **Short-time bound (Lemma 2.6).** It uses $G'\le G^2$.
- **Scaling (Lemma 2.7).**
- **Window identities (9) and (10) (Lemma 2.8).** I re-derived both.
- **Dini lemma (Lemma 2.9).**

**Section 3 (lines 291–466).** All correct.

- **Theorem 3.1 (B1).**
  - Step 1: the upper Lipschitz bound (11).
  - Step 2: choosing the window η-maximal at the later time $t+h$ gives $u_{i-1}\le\sqrt{1+\eta}+M^2h$ and $u_i\le\sqrt{1+\cS(t+h)}+M^2h$; the bound on the limsup of $Q_h$ uses (11).
  - Step 3: the regularization $g_\varepsilon$ satisfies the Dini hypotheses with $C_1=M^3/\sqrt\varepsilon$.
- **Theorem A.** It follows by scaling with $\lambda=1/\rho$.
- **Production identity (Lemma 3.2).** Verified: (9) − (10) − ½u'_{j+1}, with the ±½B² terms cancelling.
- **Approximate maximality (Lemma 3.3).**
  - (i) and (iii) are immediate.
  - (ii) The $Q_m$ induction holds: $2Q^2-Q-1\ge3(Q-1)$ for $Q\ge1$. $Q_1$ and $Q_2$ give the two inequalities.
- **End bounds (Lemma 3.4).**
  - (a) holds.
  - (b): $w\le\frac12(1+\sqrt{s})$ and $B-2B^2\le-z$ give $R\le g(z)$.
  - (c): $\frac12w_{\max}=0.700694\le0.7007$. I checked the three cases (A ≥ 0.893, ½ ≤ A < 0.893, A < ½) by hand and by brute force: the maximum of $\hat L+R$ is 1.0, and $R\le0.12152$ under (b).
- **Lemma 3.5 (the constant).** All values were reproduced independently (sympy and mpmath at 60 digits):
  - the quartic $P$ and its four roots ($-0.6343$, $-0.0774$, $0.3406$, $1.1211$);
  - $z_*=0.340603174236212396897\ldots$;
  - $C_R=0.12187061083741510358217043390750816252\ldots$, inside the stated enclosure;
  - $g(\frac13)=0.12181$;
  - the polynomial $p(z)$ for $61/500$, which has no root in $[0,1]$ and minimum $3.95\cdot10^{-5}$;
  - $w(z_*)=1.39682$ and $B=0.73250$.
- **Theorem 3.6 (B2).**
  - Step 1 holds.
  - Step 2: the four window types, the compact sets $\cK_{\tau,\eta}$ and $\cK^\sharp_{\tau,h}$, and the upper semicontinuity of $\sigma_\tau$ are correct. The forcing enters only through $f(2A-1)\le(2A-1)_+$, as stated.
  - Step 3 holds.
  - Step 4 holds, including $\cS\le2\Psi+M$.
- **Corollary 3.7.** Verified: crossover time 1.083386; $M(5)\le3.2345$, $M(10)\le4.1826$, $M(100)\le11.3690$ (all with $c_*<1.122$); (b) by scaling; (c) holds.

**Section 4 (lines 468–537).** All correct.

- One-site identity (15).
- The three algebraic identities (16)–(18), verified by expansion.
- Summation by parts, where the $c^3$ shift is harmless.
- The remainder bound $(M+c)^2(5c+2M)$ in (14).
- The limit $N\to\infty$: dominated convergence; $|q_\theta|\le C_2$ via (17).
- Signs.
- Corollary 4.2.
- Remark 4.3: the threshold $x^2>c^2(1-\theta)/(1-2\theta)$, confirmed numerically.

**Section 5 (lines 539–593).** All correct.

- **D(d).** As in my outline.
- **D(a).** Uses $m\le2^{-1/2}$, $F\le\frac12$ and $W^*\le2$.
- **D(b).** $W^*=k^2/(2(k-1))$, $W(0)\le(k+1)/2\le W^*$, and $\theta^{-k}<e$.
- **D(c).** The three numerical comparisons for $k\le2$ hold, as does $(k+5)(k-1)-(k+1)^2=2k-6$. Note that $1+1.2\sqrt{k+5}\le100$ iff $k\le6801$ (O1).
- **E(a)–(c).**
- **E(d).** The flat-then-halving limit is fine. The Lipschitz bound comes from (8) with $\bar M=c+\sqrt{V(0)}$, and a nonnegative, integrable, Lipschitz function tends to 0. The general-forcing bound uses $2a_0(f-c^2)-ca_0^2\le(f-c^2)^2/c$.
- **Theorem F.** The truncation remainder $-\chi_N(\sigma_{N+1}e_N^2+\sigma_Ne_Ne_{N+1})$ is correct. Under the copy closure it equals $-\chi_N(u_N+v_N)e_N^2$, as stated at line 732. The $\sqrt{E+\varepsilon}$ argument is correct.

**Section 6 (lines 595–722).** All correct.

- **Prop. 6.1 (wake lemma).** Scaling by $1/Q$, extension of the forcing by 0, uniqueness. The consequence uses $p=i+1$ and $Q=1$.
- **Prop. 6.2 (no-drop contraction).** I recomputed the coefficients $\gamma_0,\gamma_k,\gamma_K$. The boundary coefficient $\gamma_K=\frac12\sigma_{K-1}-\sigma_{K+1}$ is absorbed by the hypothesis, and the monotone limit $K\to\infty$ holds.
- **Prop. 6.3.** The $z$-equation and the cancellation of the shifted cross term are correct, as is the termwise differentiation with bounds $2^{-k}M^4$ and $2^{-k}8M^5$.
- **Lemma 6.4 (dam regress).** Steps (1)–(4) hold, including $X>V^2\tau/8\ge V^3/(16W^2)$.
- **Prop. 6.5 (records).** It gives $\mathcal A\ge U^2/16$.
- **Prop. 6.6 (no orthant order).** Both sign cases hold, and the reduction for monotone $\varphi_j$ is correct. The Kamke discussion is correct.
- **Prop. 6.7.** All three cases are bounded by $\max\{2,C+\sqrt C\}$.

**Section 8 (lines 781–812).**

- ML-Ψ and its consequences (lines 787–791) follow from Step 4 of the proof of B2.
- The "$x=1$, $A=2$" transience remark is correct.
- In the heuristic remark at line 802, the computation $4\theta/\sqrt{1-\theta}\ge2\sqrt2$ on $[\frac12,1)$ is correct.
- The remark at line 806 contains the false claim discussed in R2.
- The statements recalled in Section 8.3 match Theorems B and E.

## 3. Numerical evidence (my own code; evidence only)

The integrator is classical RK4 with a fixed step on the truncated chain $u_0,\dots,u_N$ with the copy closure $u_{N+1}:=u_N$. The forcing is held constant on each step, so bang-bang switching on the step grid is integrated to fourth order. $\cS$ and $\Psi$ are computed exactly by maximum-subarray recursions. All runs used one thread per process and at most two processes at a time.

**3.1 Theorem C, by finite differences along trajectories.**

- Method: fourth-order central differences ($h=10^{-2}$) of $W_\chi(t)$ along RK4 trajectories ($dt=10^{-3}$, $N=80$, $T=6$).
- Four data/forcing cases:
  - record data with $f\equiv1$ ($c=1$);
  - random data in $[0,1]$ with $f=\frac12(1+\sin2t)$ ($c=2^{-1/2}$);
  - data in $[0,2.5]$ with $f=\frac12(1+\cos5t)$ ($c=0.4$);
  - zero data with $f=0.3+0.7\sin^2t$ ($c=1$).
- Four weight families: $2^{-k}$, $0.8^k$, flat-then-halving with $K=10$, and random ratios in $[0.3,1]$.
- Results:
  - The derivative matches the right side of the partial-sum identity (14) (including the copy-closure remainder $-\chi_N(c+2u_N)(u_N-c)^2$) to $10^{-8}$–$3\cdot10^{-7}$. The worst case is $4.4\cdot10^{-6}$, for data up to 2.5 with flat weights, where $|dW/dt|$ reaches 9.5.
  - The infinite form (7) agrees to the same accuracy.
  - $\chi_kq_{\theta_k}\ge0$ whenever $\theta_k\ge\frac12$.
  - For Remark 4.3, the first $x$ with $q_\theta(x,0)<0$ is 1.15471, 1.47197 and 2.34521 for $\theta=0.2$, 0.35 and 0.45, against predicted thresholds 1.15470, 1.47196 and 2.34521.
- Integrated form along the nine adversarial trajectories of 3.2 (piecewise-constant forcing, $T=20$, Simpson's rule on each step, $c=2^{-1/2}$, weights $2^{-k}$ and flat-then-halving with $K=12$): $|W(T)-W(0)-\int\text{RHS}|\le1.3\cdot10^{-7}$.

**3.2 Theorem D under adversarial bang-bang forcing.**

- Method: batched hill climbing, with 256 candidates and 500 iterations, flipping 1–3 bits per candidate per iteration.
- Search space: forcing $f\in\{0,1\}$ on 80 intervals of length ¼ ($T=20$), and binary data on sites 0–15 (zero beyond); $N=2.2T+k+30$.
- Objective: $\max_{t\le20}u_k(t)$.

| target site $k$ | best $\max_tu_k$ | bound $1+1.2\sqrt{k+5}$ | ratio |
|---|---|---|---|
| 0 | 1.339648 | 3.6833 | 0.364 |
| 1 | 1.381315 | 3.9394 | 0.351 |
| 2 | 1.401033 | 4.1749 | 0.336 |
| 3 | 1.411262 | 4.3941 | 0.321 |
| 5 | 1.418388 | 4.7947 | 0.296 |
| 10 | 1.443722 | 5.6476 | 0.256 |
| 20 | 1.430991 | 7.0000 | 0.204 |
| 40 | 1.417274 | 9.0498 | 0.157 |

- The largest ratio is 0.364. This is consistent with the paper's "at most 0.37" (line 778), which was stated for record and zero data with $f\equiv1$; here the forcing is adversarial.
- Theorem B was checked at every step of every candidate (about $2\cdot10^6$ trajectories). It was never violated; the smallest margin, $3.2\cdot10^{-4}$, occurs at $t=dt$, where $1+t$ is sharp.
- The general form D(d) was checked along the nine best trajectories for seven pairs $(c,\theta)$. The worst values of $\sup_tW_\theta(t)/\max\{W_\theta(0),W^*\}$, with $F$ taken from the forcing values actually used, are:

| $(c,\theta)$ | worst ratio |
|---|---|
| $(2^{-1/2},\frac12)$ | 0.29 |
| $(2^{-1/2},\frac34)$ | 0.65 |
| $(2^{-1/2},0.9)$ | 0.80 |
| $(1,\frac12)$ | 0.98 |
| $(1,0.8)$ | 0.99 |
| $(0.5,0.6)$ | 0.10 |
| $(0.8,\frac23)$ | 0.99 |

  The values near 1 come from trajectories with $f\equiv1$, where the bound is $W_\theta(0)$ itself.

**3.3 Theorem E (constant forcing).**

- Setup: $c\in\{1,0.6\}$; data zero, random, record, or alternating $1,0,1,0,\dots$; $N=420$, $dt=0.01$.
- Results:
  - $\max_te^{ct}W_{1/2}(t)/W_{1/2}(0)$ is 1.000000 for zero data and 0.990–0.996 for the other data. This holds over the whole range where $e^{-ct}W(0)\ge10^{-20}$, that is $t\le45$–76.
  - Beyond that range, $W$ reaches the double-precision floor (about $10^{-29}$), so ratios there measure round-off. A naive run up to $T=120$ produces spurious "violations" for exactly this reason.
  - The one-step decay rate $-\frac{d}{dt}\log W_{1/2}$ is at least $1.000c$ throughout. Zero data attains $1.000c$ at $t\to0$, so the rate $c$ in E(a) is sharp at the zero state.
- Cones: $\sup_{j\le vt}|u_j-c|\big/\big(\sqrt2\,m\,e^{-(c-v\ln2)t/2}\big)\le0.705$ for $v/c\in\{0.25,0.5,1,1.3,1.44\}$, over the range where the bound exceeds $10^{-9}$.
- E(c): $\max_{j\le K}|u_j-c|/(m\sqrt{K+2})\le0.665$ for all $K<200$.
- For zero data with $c=1$: $|u_{192}(120)-1|=1.51\cdot10^{-11}$, i.e. at $j=1.6t$. The paper gives $1.5\cdot10^{-11}$.

**3.4 Theorem F (contraction).**

- Setup: four pairs of random data (one pair with data in $[0,2]$), random bang-bang forcing, $N=200$, $T=60$.
- Same forcing: $\|u-v\|_*$ is nonincreasing; the largest one-step increase is $10^{-16}$ (round-off). It decays from 0.34–0.84 to below $5\cdot10^{-17}$.
- Different forcings (20% of the half-unit intervals flipped): $\|e(t)\|_*-\|e(0)\|_*-\int_0^t|f-g|\le-1.6\cdot10^{-3}<0$.
- Proposition 6.3: $Z$ is nonincreasing for $c=1$ and $c=0.5$.

**3.5 Theorem B along trajectories.**

- Setup: record data with $f\equiv1$; random data with bang-bang forcing; data in $[0,2]$ with bang-bang forcing; zero data with $f\equiv1$. $dt=0.005$; windows $j\le N-60$.
- Neither $\sqrt{1+\cS}-t$ nor $\Psi-c_*t$ ever increased; their largest one-step changes are $-1.9\cdot10^{-13}$ and $-2.5\cdot10^{-3}$.
- $\sup_t\cS=1.4854$ for the record data, as in the paper (line 776).
- $\sup_t\Psi=0.6145$ for the record data and 0.5002 for zero data with $f\equiv1$. Both are consistent with the paper's "≈ 0.616".

**3.6 Largest values.**

- **Record data, $f\equiv1$.** $\sup u=1.44614271$, 1.44614287 and 1.44614292 at $dt=0.01$, 0.005 and 0.0025, under both the copy and zero closures, always at $j=10$, $t=5.1185$. This is the paper's $1.4461429$ (line 759).
- **Pattern `10100000000010101010`.** 1.4447647 at $j=10$, $t=5.1171$; the paper gives 1.444765.
- **Exhaustive search.** Over all $2^{16}$ binary data on sites 0–15 with $f\equiv1$ ($T=16$), the maximum is 1.443873, for `1010000000000101`. The hill climbing over forcing and data with objective $\sup_{j,t}u$ converged independently to the same pattern, with $f\equiv1$ (1.443874).
- **Overall.** The largest value observed is 1.4461429, inside the expected 1.44–1.45. Nothing above the paper's record was found.
- **Front ($f\equiv1$, zero data).** The speed is 2.00000000, from a fit of the 0.5-crossing times at sites 100–300. The peak is 1.40069100 at every site from 100 to 250, at $dt=0.005$ and 0.0025 (degree-4 fit around the discrete maximum). The paper gives 1.4006910.

**3.7 Zero-closure artefact (line 734).**

| sites | closure | last-site value at $t=60$ | $\max_te^tW/W(0)$ |
|---|---|---|---|
| 30 | zero | $u_{29}=9.4406$ | $8.03\cdot10^{18}$ |
| 60 | zero | $u_{59}=7.7071$ | $4.80\cdot10^{9}$ |
| 30 or 60 | copy | 1.0000 | 1.000 |

All of these agree with the paper (see O4 about naming the site).

**3.8 The cone remark (R2).**

- At $(c,0,0,\dots)$ with $N=400$, the ratio of dissipation to $W_\theta$ equals $2(1-\theta)c$ for $c\in\{1,0.6\}$ and $\theta\in\{0.2,0.343,0.4,0.45,0.49,0.499\}$.
- The induced speeds $2c(1-\theta)/\ln(1/\theta)$ are $0.994c$, $1.228c$, $1.310c$, $1.378c$, $1.430c$ and $1.441c$, all below $c/\ln2=1.4427c$.
- At $(xc,0,c,c,\dots)$ with $\theta=0.342899$, $q_\theta(xc,0)=1\cdot10^{-16}$ and the ratio of dissipation to $W_\theta$ is $1.000000c$.

## 4. Literature and bibliography

**4.1 Nazarov's Problem 7 (lines 43–48; reference [Naz], line 906).**

- The quotation is verbatim against the archived copy of 28 Aug 2008 cited in the paper: the title "7) L^∞-bound for an energy-preserving chain", both equations, "Suppose that at the initial moment $0\le u_j\le1$…", "Can one conclude that $u_j(t)\le100$, say, for all $j$ and for all $t$.", including the final period.
- The page title is "Unsolved problems" and it is undated. Captures of 2 Sep 2006, 28 Aug 2008 and 16 Jun 2010 have identical content digests.
- The URL in the bibliography is valid.

**4.2 Context (line 70).**

- **[NazK].** The archived `nets.tex` (3 Sep 2006, also 21 Jun 2010) opens "Hi, Nets!", i.e. it was written for N. Katz, as the paper says. It treats $du_j/dt=A^ju_{j-1}^2-A^{j+1}u_ju_{j+1}-\delta a^ju_j$ with $A>1$, $a\ge1$, $\delta>0$. The quoted sentence "For $A$ close to $1$, the $L^\infty$-norm is not quite the right thing … 'Gibbs effect'" is verbatim, preceded by "Unfortunately, I can prove that only for sufficiently large $A$". The title "Global well-posedness of Katz–Pavlovich dyadic model" is taken from his papers page. See O3 for the endpoint wording.
- **[KP].** "However, from Fedor Nazarov [9] we learned from his proof that the solution to the dyadic Navier–Stokes equations with enough dissipation stays bounded in a certain $C^k$ space…", where [9] is "F. Nazarov: Personal communication, (2001)". This matches line 70.
- **[Tao].** A footnote says the Katz–Pavlović equation with each wavelet interacting with all of its children "enjoys global regularity (by an unpublished argument of Nazarov)". This matches.
- **[BM], [BMR].** Both papers contain forward-invariant regions for $(X_n,X_{n+1})$ and use the 2^{−n}-weighted functional. This matches the description, including "for λ>1".
- **[KZ].** The linear-chain form $u_j'=\lambda^ju_{j-1}^2-\lambda^{j+1}u_ju_{j+1}$ matches (2), and [KZ, Proposition 2.2] is the positivity statement cited at line 176.
- **[SCOHKH].** The abstract confirms $2\dot u_n+u_{n+1}^2-u_{n-1}^2=0$, with rarefaction waves and dispersive shocks.
- **[DG], [Mai].** The description at line 738 is consistent with these works (checked at abstract level).
- **[Smi].** The Kamke condition is the standard one.

**4.3 [BFM10]: Theorem F(b) and the ratio-½ identity (lines 122, 170, 176, 180).**

- I checked the published version (C. R. Acad. Sci. Paris, Ser. I 348 (2010) 525–528).
- The model has $0\le k_n\le C2^n$, $k_0=0$, $X_0=0$ (unforced), and the space $H=\ell^2$.
- The proof of Theorem 2.1 (uniqueness) introduces $\psi_n=\sum_{i\le n}2^{-i}Z_i^2$ with $\frac{d\psi_n}{dt}=-\sum k_iY_{i+1}Z_i^2/2^i-(k_n/2^n)Y_nZ_nZ_{n+1}$. This is the unforced identity of Theorem F(b), and it is used for uniqueness, as stated at line 170.
- Lemma 2.2 is positivity by variation of constants, and Corollary 2.4 is global existence and uniqueness in $H_+$. Both citations at line 176 are correct.
- The claim at line 68 (the only exception allowing constant coefficients, but unforced and of finite energy) is consistent with the paper.

**4.4 Cheskidov–Friedlander–Pavlović (ratio 1).** The identification of $\theta\equiv1$ with the constant-coefficient form of [CFP2]'s relative-energy estimate is apt (see R1). The stated range "λ>1" is wrong and must be corrected (R1). [CFP1] also works at $\lambda=2^{5/2}$; its Sections 3–4 compute with a general λ "to illustrate that the results are qualitatively independent of the exact choice of lambda".

**4.5 Bibliographic data.** All 24 entries were checked against DOI metadata, zbMATH or the publisher pages. All are correct as printed, apart from O5:

- [BFM10]: 348, no. 9–10, 525–528 (2010).
- [BFM]: TAMS 363(4), 1925–1946 (2011).
- [BM]: NoDEA 20(3), 1105–1123 (2013).
- [BMR]: Nonlinearity 24(11), 3083–3097 (2011).
- [Bif]: Annu. Rev. Fluid Mech. 35, 441–468 (2003).
- [Ch]: TAMS 360(10), 5101–5120 (2008).
- [CDF]: J. Math. Fluid Mech. 25(3), Paper 62 (2023).
- [CFP1]: J. Math. Phys. 48(6), 065503 (2007).
- [CFP2]: DCDS 26(3), 781–794 (2010).
- [CZ]: PAMS 144(1), 73–85 (2016).
- [DN]: J. Appl. Math. Mech. 38(3), 468–475 (1974), translated from PMM 38, 507–513.
- [DG]: Physica D 111(1–4), 265–287 (1998).
- [FP]: CPAM 57(6), 705–725 (2004).
- [JL]: CMP 337(2), 1027–1034 (2015).
- [KP]: TAMS 357(2), 695–708 (2005).
- [KZ]: IMRN 2005, no. 38, 2315–2339.
- [Mai]: PRE 85(6), 066317 (2012).
- [Smi]: Math. Surveys Monogr. 41 (1995).
- [SCOHKH]: Stud. Appl. Math. 153(4), e12767 (2024).
- [Tao]: JAMS 29(3), 601–674 (2016).
- [W]: PAMS 134(10), 2913–2922 (2006).
- [Ob]: vol. 7 (1971), 695–704, as cited in [CDF]; the issue number is unconfirmed (O5).
- [Naz] and [NazK]: the archive URLs resolve.

## 5. The open problem, and labelling

- **Openness.** The paper states clearly and repeatedly that the uniform bound is open:
  - abstract, line 36, in bold: "This question remains open";
  - line 60, in bold: "We do not answer it: whether such a uniform bound holds remains open";
  - lines 186, 783–791 and 809–812, the last of which describes the simplest open case.
- **Numerics.**
  - Section 7 opens with the bold sentence "They are evidence only and are not used in any proof" (line 726). It distinguishes values reproduced by the accompanying script (marked with a dagger) from those found by more extensive searches, and it states the limits of the searches (line 770).
  - Numerical facts used in the discussion are tagged "[numerical]" (lines 798 and 806) or phrased as "appears" (line 186).
- **Heuristics.**
  - Section 8.2 is announced in bold as "heuristic route analyses, not theorems" (line 795), and each remark there is titled "heuristic".
  - Section 8.3 says "As a heuristic only" (line 811).
- **Theorems versus evidence.** No theorem depends on numerics. The certified constant $c_*$ rests on exact root isolation and interval arithmetic, with an independent short exact certificate for $c_*<1.122$.

## 6. Writing rules and build

- **Author.** The sole author is Paata Ivanisvili: line 29, and the PDF metadata (Author field and `pdfauthor`, line 8).
- **Acknowledgment.** The prescribed acknowledgment sentence at line 815 is the only place where the agents are mentioned. It is the final line of the body text, immediately before the bibliography; in the PDF it is the last line before the references.
- **Names.** A search of `main.tex` and of the PDF text found no other company, product or AI-lab name. Script names mention only open-source libraries.
- **Build.** I copied `main.tex` to `/tmp` and ran `pdflatex` three times; every pass exited with status 0. The log has no LaTeX or package warnings, no undefined references or citations, and no overfull or underfull boxes. The result has 23 pages, with title and author metadata as above. Its text is identical to that of the shipped `main.pdf`.

## 7. Summary of requested changes

| # | Line(s) | Change | Status |
|---|---|---|---|
| R1 | 178, 180 | "for $\lambda>1$" → "for $\lambda=2^{5/2}$ (the three-dimensional scaling)" | required |
| R2 | 806 | replace "would give faster cones" and the speed $c(1-\theta)/(\theta\ln(1/\theta))<1.791c$ by the corrected statement above | required |
| M1 | 36 | "a time-averaged bound" → "a uniform-in-time bound" (ML-Ψ) | recommended |
| M2 | 145 | "for $j\le ct/\ln2$ only" → "on the whole region $j\le ct/\ln2$ only" | recommended |
| O1–O5 | 36/130, 129, 70, 734, 916 | harmonize 6800/6801; sharper D(b); "formally"; name $u_{59}$; issue number | optional |

## Re-review of the revision

### Final verdict: PASS

Both required revisions (R1, R2) and both recommended revisions (M1, M2) are applied correctly. I found no new error in any changed passage, and the revised paper compiles cleanly. No further change is needed.

### What was re-reviewed

- The revised `main.tex` has md5 `b7029bb41170705fb21bcfc3c0e6a904` and 939 lines. The shipped `main.pdf` has md5 `230c75d14a48fc22acbbae279a6a9f9b` and 23 pages. Both agree with `REVISIONS.md`.
- I diffed the revised file against my own copy of the audited version (md5 `463501c49621f1c2ac7c7f7783b8c582`, the version in commit `993f8a1`). No line was added or removed, so the line numbers in the report above still apply. Exactly 15 lines changed: 36, 70, 130, 147, 176, 178, 180, 186, 188, 409, 418, 533, 593, 734 and 806. This is the list in `REVISIONS.md`. The author line (29) and the prescribed acknowledgment sentence (line 815) are unchanged.
- I read each changed line in full, both in the source and in the text of the compiled PDF. I checked the new literature claims against the sources.

### Required revisions

**R1 (lines 178 and 180): done.** Both lines now read "for $\lambda=2^{5/2}$ (the three-dimensional scaling)", which matches [CFP2] ("We fix $\lambda=2^{5/2}$"). No other attribution of $\lambda>1$ to [CFP2] remains. The two remaining occurrences of "$\lambda>1$" are the definition of model (2) (line 66) and the travelling-wave sentence (line 738), and neither concerns [CFP2].

**R2 (line 806, Remark 8.3): done, and correct.** The false claim is gone from the paper, and also from `code/constants_check.py` and its output. That claim consisted of "would give faster cones", the speed $c(1-\theta)/(\theta\ln(1/\theta))<1.791c$ and the threshold $0.34289$. The new text agrees with my computation:
- At the data $(c,0,0,\dots)$ with $f\equiv c^2$ we have $a_0=0$, so the boundary term of identity (7) vanishes. Moreover $q_\theta(c,0)=\theta c^3$, $\sum_{k\ge1}\theta^kq_\theta(0,0)=\theta c^3$ and $W_\theta=\theta c^2/(1-\theta)$. Hence $W_\theta'=-2\theta c^3=-2c(1-\theta)W_\theta$.
- The chain gives the same value directly, since $u_0'=u_1'=c^2$ and $u_k'=0$ for $k\ge2$. So evaluating at $t=0$ is harmless, even though (7) is stated only for almost every $t$.
- "No decay rate larger than $2c(1-\theta)$ holds for all data" is correct: for this datum, a bound $W_\theta(t)\le e^{-rt}W_\theta(0)$ forces $r\le2c(1-\theta)$. Also, $\kappa=c(1-\theta)/\theta$ exceeds $2c(1-\theta)$ exactly when $\theta<\frac12$, which is consistent with "$\kappa$ is no longer available".
- "The resulting cone speed is at most $2c(1-\theta)/\ln(1/\theta)<c/\ln2$" is correct. The function $(1-\theta)/\ln(1/\theta)$ is increasing on $(0,1)$, since its derivative has the sign of $\ln\theta+1/\theta-1>0$, and it equals $1/(2\ln2)$ at $\theta=\frac12$.
- I confirmed both facts numerically with mpmath at 50 digits. $W_\theta'/W_\theta=-2c(1-\theta)$ exactly for $c\in\{1,0.7\}$ and $\theta\in\{0.1,0.3,0.45,0.49\}$. The bound $2(1-\theta)/\ln(1/\theta)$ equals $0.782$, $1.163$, $1.310$, $1.378$ and $1.430$ at $\theta=0.1$, $0.3$, $0.4$, $0.45$ and $0.49$, and $1.44206$ at $\theta=0.4995$, against $1/\ln2=1.44270$.
- The three additions to the text I suggested are accurate. $\kappa$ is indeed used in the proof of Theorem E(b) (line 569), "at $t=0$" is precise, and the monotonicity clause gives the reason for the inequality.
- **Labelling.** The remark is titled "heuristic: cones cannot overtake the front" (line 805). It sits in Section 8.2, "Why the present methods stop (heuristic)" (line 793), whose bold sentence "They are heuristic route analyses, not theorems" (line 795) is unchanged. Line 795 also says that the computations in these remarks are correct, and that is now true.

### Recommended revisions

**M1 (line 36): done.** The abstract now says "a uniform-in-time bound for a window functional". The only remaining "time-averaged" (line 798, Remark 8.1) refers to the proof method, which is accurate.

**M2: done.** Line 147 now reads "while on the whole region $j\le ct/\ln2$ only the bound $|u_j(t)-c|\le\sqrt2\,m$ is proved". My report cited line 145, where Theorem E(b) begins.

### Optional items of my report

- **O1 (lines 36 and 130): applied.** Both now say $k\le6801$, matching the proof at line 561 ("$k+5\le82.5^2=6806.25$, that is, $k\le6801$"). As a check, $1+1.2\sqrt{6806}=99.998$ and $1+1.2\sqrt{6807}=100.005$.
- **O2 (line 129): not applied.** This is fine: the statement is correct, and the sharper form is recorded in the proof (line 559).
- **O3 (line 70): applied.** "It is formally the case $A=1$, $\delta=0$ … the note itself assumes $A>1$ and $\delta>0$" matches the note ("Fix $A>1$ …, $\delta>0$").
- **O4 (line 734): applied.** "$u_{59}(60)=7.71$" matches my zero-closure run on 60 sites (7.7071).
- **O5 ([Ob]): unchanged.** `REVISIONS.md` cites the reference list of [W] for "no. 7". I could not open that page from this environment, so the issue number is still not independently confirmed. Volume, year and pages agree with [CDF]. This is a bibliographic detail with no bearing on the verdict.

### Other changed passages: no new errors

- **Line 70, [BM] and [BMR].** The new parenthesis "$\lambda=2^\beta$ with $\beta\ge1$ in [BM] and $\beta\in(2,\frac52]$ in [BMR]" is accurate.
  - [BM] (arXiv 1201.2693) has $k_n=2^{\beta n}$. It proves that "for all $\beta\geq1$ the region $A$ is an invariant region", and derives a weighted sup bound from this in a corollary.
  - [BMR] (arXiv 1007.3401) has coefficients $\lambda_n^\beta$ with $\lambda_n=2^n$. Its invariant-region lemma holds "for every $\beta\in(2,\frac52]$ and $\nu\geq0$".
  - In both papers the coefficients are those of (2) with $\lambda=2^\beta$, up to an index shift.
- **Line 176, [BFM10].** "At most finitely many negative entries" is exactly the class $H_+$ of [BFM10] ("$x_n<0$ for at most a finite number of $n$'s"). Corollary 2.4 there gives a unique global solution for every $x\in H_+$.
- **Lines 178, 533 and 593, the qualifier "$c\le1$".** This is correct and necessary. Theorem F works with forcings with values in $[0,1]$, so $g\equiv c^2$ is admissible only for $c\le1$. Theorem C is proved directly in Section 4 and is unaffected.
- **Line 186.** "Appears to be very generous" is a suitable hedge. As a matter of style only, the sentence now uses "appears" twice.
- **Line 188.** The new sentence about the scripts is consistent with lines 415, 726 and 754, which call them accompanying scripts.
- **Line 409.** The new description of the root isolation matches `code/cstar_certify.py`. The script isolates the roots with `real_roots` and `intervals(eps=10^-40)`, which give rational isolating intervals. It counts the roots in $[0,1]$ with `count_roots`, which uses Sturm sequences.
- **Line 418.** $B=0.732495\ldots$ is correct. At 50 digits, $z_*=0.34060317423621239689714\ldots$ and $B=(1+\sqrt{1+8z_*})/4=0.73249516797384219861\ldots$. So "0.732495…" is a correct truncation; the old "0.73250…" was a rounding. Also $w(z_*)=1.3968227611\ldots$, consistent with "1.39682…".
- **Code.**
  - I read the changed blocks of `code/constants_check.py` (the new heuristic block for Remark 8.3) and `code/identities_sympy.py` (block C6). The C6 data and sign patterns are exactly those of the proof of Proposition 6.6 (lines 697 and 703).
  - I ran both scripts from copies in `/tmp`. Their outputs are byte-identical to the shipped output files, and all 73 residuals are 0.

### Writing rules and build

- **Author and acknowledgment.** The author is Paata Ivanisvili, both at line 29 and in the PDF metadata. The prescribed acknowledgment sentence (line 815) is unchanged and is still the only place where the agents are mentioned. No changed line contains a company, product or AI-lab name.
- **Build.** I copied the revised `main.tex` to `/tmp` and ran `pdflatex` three times; every pass exited with status 0.
  - The log has no warnings, no undefined references or citations, and no overfull or underfull boxes.
  - The result has 23 pages, and its text is identical to that of the shipped `main.pdf`.
  - The cross-references in the changed passages resolve correctly: identity (7), Remark 4.3, Theorem E(b), identity (19) and Theorem F(b).

| # | Line(s) | Status |
|---|---|---|
| R1 | 178, 180 | done, correct |
| R2 | 806 | done, correct; still labelled heuristic |
| M1 | 36 | done |
| M2 | 147 | done |
| O1, O3, O4 | 36/130, 70, 734 | applied, correct |
| O2, O5 | 129, [Ob] | not applied; acceptable |
| changes from the other audit | 70, 176, 178, 186, 188, 409, 418, 533, 593 | checked, correct |

**Final verdict: PASS.**
