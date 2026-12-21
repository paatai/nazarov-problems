# Hostile audit A — trig-lower-tail (N095(b), trigonometric ensembles on $\mathbb T^m$), Constructor A

Curated by Paata Ivanisvili.

Audited version: `constructor_A.md`, md5 `711c5bd459730bf82fd4cd5a067fad70`, 749 lines (re-checked unchanged at 06:52 AM PST and at the
close, see the last section), and `code_A/` (`numerics_m2.py`, `output_m2.txt`). Protocol: `targets/ROLES.md` (hostile auditor).

Scope and hygiene:
- I opened no `blind_*` file, none of the in-flight folders named in the assignment, and none of `STATE.md`, `PROGRESS.md` or
  `targets/*_PASS_CANDIDATES.md`. No git write command was run.
- Executable checks are in `code_audit_A/` (at most 2 threads, `nice -n 10`; every output file is below 5 kB). Third-party sources were kept in
  `/tmp/trig_audit/` only.

Timestamps (from `TZ=America/Los_Angeles date`, Mon Dec 21 2026): started 06:26 AM PST; numerics 06:37–06:52 AM PST; literature 06:42–06:50 AM PST;
this file written from 06:54 AM PST.

**Status of this file: COMPLETE.**

## TL;DR

- **No mathematical error found.** Theorem A (both $m=2$ and $m\ge3$, cube and ball cutoffs) is **VALID**, and so is Theorem B. Every lemma is
  **VALID**: S, P, V, PP, X, G, C, M, U, Proposition T, R, Mo, KR, CM, and also F1–F3, Lemma 1.1 and the transplanted tools T1–T7. Every
  quantifier was checked, including uniformity in $L$ for both cutoffs and the order of the parameter choices.
- **Every focus point of the assignment holds.**
  - Poisson summation and $c_L$ are exact (§2.2). $f_\chi$ and $r$ are independent by construction. Lemma V's finite range and stationarity are exact.
  - Lemma G is uniform in $L\ge1$ for both cutoffs. Lemma PP is correct (adversarial maximum ratio 0.16, against the proved bound 1).
  - The boundary-shell remainder is **never** passed to Borell–TIS. It enters only through Lemma PP plus one chi-square deviation, and through
    pointwise variances in Proposition T (§3.4).
  - The NS16 hypotheses (Theorems 1 and 3, Lemma 6, Appendix C) hold, checked against the source, including tameness of the ball, which NS16 does
    not treat.
  - Stage 2 ($m\ge3$): every hypothesis of K 8.4, 9.1–9.3 and 9.5 holds (§5.2).
  - Theorem B: the Cameron–Martin cost, the Kac–Rice bound and the Morse step are correct. The Morse step bounds components of the level set
    through the pair (sublevel set, level set) and Lefschetz duality; it does not count sublevel-set components.
- **Required fixes (text only, no mathematics):**
  - **F1 (credit).** A white-noise moving-average representation of band-limited ensembles, with a truncated kernel giving a finite-range
    approximation, already appears in Muirhead–Wigman \cite{MW26}, §3.3 (on $\mathbb S^2$). Poisson summation and the Plancherel–Pólya
    inequality are classical. The "new" claims in §10 and §12 must be narrowed; exact text is in §9.
  - **F2 (sheet completeness).** §12 updates only "Still open". The sheet's header "Our progress" paragraph (`problem.tex` lines 57–58) still says
    that both trigonometric tails are open, and the "Answer (partial)" box (lines 127–133) omits the new result. Exact text is in §9.
  - Optional clarifications: O1–O6 (§9).
- **Novelty: NEW AS FAR AS WE CAN TELL**, in agreement with the constructor. Two more pieces of evidence:
  - Beliaev–Muirhead–Wigman (arXiv:1901.09000) state that even the much weaker "nodal lower concentration property", a lower tail of order
    $o(L^{-d})$, is not known for band-limited ensembles, and they conjecture it. On the flat torus, the band-limited ensemble with $\alpha=0$ is
    exactly the ball ensemble.
  - McAuley (arXiv:2601.04002v2) lists only eigenfunction ensembles and the weaker RV19/BMR20 bounds.
- **Numerics (evidence only):** all consistent with the claims (§8). They include an independent estimate of $\mathbb EN(f_L)/V_L$ that reproduces the
  constructor's values.

## 0. Sources read

- `constructor_A.md` in full; `code_A/numerics_m2.py` and `code_A/output_m2.txt`.
- `targets/kostlan-lower-tail/constructor_A.md` §§8–9 and `targets/kostlan-lower-tail/AUDIT.md`, to match T1–T6 with K 8.4 and K 9.1–9.5.
- `paper/nodal-concentration-bf/main.tex`, lines 160–437: P Lemmas 2.1–2.6, 3.1, Cor. 3.2, Lemmas 4.1–4.2, Prop. 5.1 and the proof of Theorem 1.1.
  The constructor's statements of T1–T7 match these, and the K versions match K §§8–9.
- `problems/N095-*/problem.tex` in full.
- NS16 (arXiv:1507.02017) LaTeX source: §§1.4–1.6, §2.1, §5.1, Theorems 1 and 3, Lemma 6, Definitions 4–6 (controllable, tame) and Appendix C.
- The literature in §7.

## 1. Verdict per ledger claim

| Claim | Verdict | Checked in |
|---|---|---|
| Thm A, $m=2$ | VALID | §§2–5 |
| Thm A, $m\ge3$ | VALID | §5 |
| Thm B | VALID | §6 |
| F1 ($\nu_\Lambda>0$) | VALID | §4.1 |
| F2 (no singular zeros of $F_\Lambda$) | VALID | §4.1 |
| F3 ($\mathbb EN(f_L)=(\nu_\Lambda+o(1))V_L$) | VALID | §4.1 |
| 1.1 (tameness, both cutoffs) | VALID (optional wording O2) | §4.1 |
| T1–T7 | VALID (statements match P and K) | §0, §5.2 |
| S | VALID | §2.1 |
| P | VALID (credit wording, F1) | §2.2, §7 |
| V | VALID | §2.3 |
| PP | VALID | §3.1 |
| X | VALID | §3.2 |
| G | VALID | §3.3 |
| C | VALID | §4.2 |
| M, U | VALID | §4.2 |
| T | VALID | §4.3 |
| R | VALID | §6 |
| Mo | VALID | §6 |
| KR | VALID | §6 |
| CM | VALID | §6 |
| Num | VALID as evidence (reproduced independently) | §8 |
| Lit | VALID WITH FIXES (F1) | §7 |
| §12 sheet text | VALID WITH FIXES (F1, F2) | §9 |

## 2. Priority 1: Lemmas S, P and V

### 2.1 Lemma S (smooth split, exact coupling)

- **The multiplier.** $\chi_\eta=\mathbf 1_{(1-\eta/2)B}*\varphi_{\eta/8}$ equals 1 on $(1-\eta)B$ and vanishes off $(1-\frac38\eta)B$. Both follow
  from $(1-\eta)B+\bar B(0,\frac\eta8)\subset(1-\frac\eta2)B$ and $(1-\frac\eta2)B+\bar B(0,\frac\eta8)\subset(1-\frac38\eta)B$. These hold for the
  cube and for the ball, since a Euclidean ball of radius $\rho$ lies in $\rho B$ in both cases. Also $0\le\chi\le1$.
  - Numerically confirmed to $10^{-16}$: $m=1$, and $m=2$ for both cubes and balls (`output_split_periodization.txt`).
- **The split.**
  - $a_0=\chi(0)=1$, so $b_0=0$, and the constant mode belongs to $f_\chi$ alone.
  - The two coefficient families are independent, so $f_\chi$ and $r$ are independent by construction.
  - $a_k^2+b_k^2=1$ for every $k$, so $f_\chi+r\overset d=f_L$. Only this equality in law is used: $N(f_L)$ is a function of the law, and the
    probability space of §4 is built for $(f_\chi,r)$.
- **The covariance of $f_\chi$** is $D^{-1}\sum_{\Lambda_L}\chi(k/L)^2e^{ik\cdot(x-y)}=D^{-1}\sum_{\mathbb Z^m}\chi(k/L)^2e^{ik\cdot(x-y)}$, because
  $\chi(k/L)=0$ for $k\notin LB$.
- **(c)** $e_r=D^{-1}\sum b_k^2\le D^{-1}\#\{k\in\Lambda_L:k/L\notin(1-\eta)B\}\to1-(1-\eta)^m\le m\eta$ by (E2). Hence $e_r\le2m\eta$ for
  $L\ge L_S(\eta)$.
  - Numerically $L_S(0.1)=4$ (cube) and $2$ (ball) for $m=2$, and $L_S=1$ for $\eta\in\{0.25,0.5\}$.
- **(d)** $\operatorname{Var}\partial^\beta r=D^{-1}\sum b_k^2k^{2\beta}\le L^{2|\beta|}e_r$, because $|k_i|\le L$ on $\Lambda_L$ for both cutoffs.

### 2.2 Lemma P (Poisson summation and $c_L$)

- **The kernel.** $q=(2\pi)^{-m}\int\chi(\lambda)e^{i\lambda\cdot y}d\lambda$ is real, even and Schwartz (as $\chi\in C_c^\infty$ is even), with
  $\hat q=\chi$. It depends on $\eta$ only, not on $L$, which is the point of the construction.
- **Poisson summation on $\mathbb T_L=\mathbb R^m/2\pi L\mathbb Z^m$** gives
  $$q^{\rm per}(y)=\sum_nq(y+2\pi Ln)=(2\pi L)^{-m}\sum_{\kappa\in\mathbb Z^m}\chi(\kappa/L)e^{i\kappa\cdot y/L},$$
  with both sides absolutely convergent.
  - Checked numerically: Gaussian test with error at most $4\cdot10^{-16}$, and the constructor's own $q_\eta$ ($m=1$, $\eta=0.5$, $L=1.3$,
    $|n|\le400$) with agreement to $2\cdot10^{-11}$.
- **The covariance of $q^{\rm per}*W_L$** is
  $$\int_{\mathbb T_L}q^{\rm per}(y-z)q^{\rm per}(y'-z)\,dz=(2\pi L)^m\sum_\kappa\bigl|(2\pi L)^{-m}\chi(\kappa/L)\bigr|^2e^{i\kappa\cdot(y-y')/L}
  =(2\pi L)^{-m}\sum_\kappa\chi(\kappa/L)^2e^{i\kappa\cdot(y-y')/L}.$$
  The covariance of $f_\chi(\cdot/L)$ is $D^{-1}$ times the same sum.
  - Hence $f_\chi(\cdot/L)\overset d=c_Lq^{\rm per}*W_L$ with $c_L^2=(2\pi L)^m/D$, exactly, for every real $L\ge1$.
  - By (E1), $c_L\in[(2\pi/3)^{m/2},(2\pi\sqrt m)^{m/2}]\subset[1,c_+]$.
  - Sampled ranges: $[2.09,3.98]$ for the $m=2$ cube and $[2.81,3.98]$ for the $m=2$ ball.

### 2.3 Lemma V and the probability space of §4

- **Finite range.**
  - $q_r=q\theta_r$ with $\operatorname{supp}\theta_r\subset\bar B(0,2r)$. For $2r<\pi L$ the translates $\operatorname{supp}q_r+2\pi Ln$ are
    disjoint, so $F_r(y)$ depends only on $W_L$ restricted to the $\mathbb T_L$-ball of radius $2r$ about $y$.
  - Sets at $\mathbb T_L$-distance $>4r$ therefore see $W_L$ on disjoint sets and are independent.
  - The colour classes have distance at least $(p-1)s\ge4r+s$, by (g3).
- **Stationarity.**
  - Translation preserves the law of $W_L$, and $F_r$ and $G_r$ are translation-equivariant linear functionals of $W_L$.
  - $\tilde r$ is stationary, because translation rotates each pair $(\xi''_k,\eta''_k)$ by an orthogonal $2\times2$ matrix.
  - $\tilde r$ is independent of $W_L$, so the triple $(F_r,G_r,\tilde r)$ is jointly stationary.
- **(4.1).** $u_L=c_L(F^{(L)}+\tilde r)$ has the law of $f_L(\cdot/L)$ as a random element of $C^3(\mathbb T_L)$, and $c_L>0$ does not change zero
  sets. So $N(f_L)\overset d=N_{\mathbb T_L}(u_L)$.

## 3. Priority 2: Lemmas PP, X, G and the boundary shell

### 3.1 Lemma PP

- **(i) One cube.**
  - Iterating $g(s)=g(t)+\int_t^sg'$ in each coordinate and averaging over $t$ gives $\sup_U|\psi|\le\sum_{\alpha\in\{0,1\}^m}\int_U|\partial^\alpha\psi|$.
  - Cauchy–Schwarz over the $2^m$ terms, with $|U|=1$, gives $\sup_U|\psi|^2\le2^m\sum_\alpha\int_U|\partial^\alpha\psi|^2$.
- **(ii) Summing over cubes.** Take $\psi=\phi(\cdot/L)$ with $\phi\in H_L$. The unit cubes have disjoint interiors inside one period cell
  $a+[0,2\pi L]^m$, so
  $$\sum_U\int_U|\partial^\alpha\psi|^2\le L^{-2|\alpha|}V_L\lVert\partial^\alpha\phi\rVert_2^2\le V_L\lVert\phi\rVert_2^2$$
  by Parseval and $|k^\alpha|\le L^{|\alpha|}$. The total constant is $2^m\cdot2^m=4^m$.
  - Here $\lVert\cdot\rVert_2$ is the normalized $L^2$ norm (constructor line 74), consistent with $\mathbb E\lVert r\rVert_2^2=e_r$.
- **Adversarial numerics.** I maximized the ratio $\sum_U\sup_U|\phi_L|^2/(4^mV_L\lVert\phi\rVert^2)$ by alternating maximization: points in each unit
  cube, then $\phi$ as the top eigenvector of the Gram matrix.
  - Setting: $m=2$, $L\in\{1,1.5,2,3,4\}$, both cutoffs, two grid offsets, random starts plus a reproducing-kernel start.
  - Maximum ratio: $0.162$ (cube) and $0.128$ (ball), against the proved bound $1$ (`output_pp_adversarial.txt`).

### 3.2 Lemma X

- $\lVert r\rVert_2^2=D^{-1}\sum_{k\in\Lambda_L^+}b_k^2(\xi_k''^2+\eta_k''^2)$.
- With $\theta=D/4$: $\mathbb Ee^{\theta\lVert r\rVert^2}=\prod_{\Lambda_L^+}(1-b_k^2/2)^{-1}$.
- The bound $-\log(1-x)\le2x$ on $[0,\frac12]$ gives $\log\mathbb Ee^{\theta\lVert r\rVert^2}\le\sum_{\Lambda_L^+}b_k^2=De_r/2$.
- Chernoff: $\mathbb P\{\lVert r\rVert^2\ge\tau\}\le\exp(-D\tau/4+De_r/2)\le e^{-D\tau/8}$ when $e_r\le\tau/4$.

### 3.3 Lemma G (uniform in $L\ge1$, $r\ge1$)

- **Unfolding.** Covariances of $G_r=(k_r)^{\rm per}*W_L$ and of its derivatives unfold to $\sum_n\kappa^*(y-y'+2\pi Ln)$, with
  $\kappa^*(w)\le C(1+|w|)^{-m-2}$.
  - $C$ depends only on the Schwartz seminorms of $q_\eta$, not on $L$, and is uniform in $r\ge1$.
  - For representatives with $|y-y'|_\infty\le\pi L$ one has $|y-y'+2\pi Ln|\ge\pi L|n|_\infty$ for $n\ne0$. So the periodic images add a uniformly
    bounded amount.
- **(a)** $v(r)\to0$ as $r\to\infty$, uniformly in $L$.
- **(b)** $m_r(s)\to0$ via T4 on the $s^m$ unit cubes of a tile.
- **(c) Row sums.** Group the tiles by their $\ell^\infty$-distance band. Those with $d_P<(t+1)s$ lie in a cube of side $(2t+5)s$, so there are at
  most $(2t+5)^m$ of them. Periodic images are included, because the translates $Q_k+2\pi Ln$ of interior-disjoint tiles inside one period cell are
  interior-disjoint in $\mathbb R^m$. Hence $\sigma_*^2=\sum_t(2t+5)^m\Psi(t)<\infty$, independent of $L$.
- **Both cutoffs.** Only the Schwartz property of $q_\eta$ is used, never the shape of $B$.

### 3.4 The boundary shell avoids Borell–TIS (the key point of priority 2)

**Why Borell–TIS would fail for $\tilde r$.** The covariance of $\tilde r$ is $D^{-1}\sum b_k^2\cos(k\cdot w/L)$ with $b^2=1-\chi^2$. It jumps from
about 1 to 0 at $\partial B$, where $\Lambda_L$ stops. This is a Dirichlet-type kernel of a thin shell; its correlations decay slowly and its row sums
are not bounded in $L$. The constructor states this correctly (§10).

**How the proof handles $\tilde r$ instead.** The proof never applies T6 to $\tilde r$:
- In §8, $D_G$ (bad tiles for $G_r$) uses T6 with $\sigma_*^2$ from Lemma G(c).
- $D_R$ (bad tiles for $\tilde r$) uses only step (iii). For integer $s$, $\sup_{Q_j}|\tilde r|^2\le\sum_{U\subset Q_j}\sup_U|\tilde r|^2$ over the
  $s^m$ unit cubes of $Q_j$. Lemma PP over all $s^m|J|$ unit cubes of (g1), which lie in one period cell, together with $c_L\ge1$, gives
  $D_R\le4^{m+1}V_L\lVert r\rVert_2^2/\mu^2$.
- On $\{\lVert r\rVert_2^2<\tau\}$, with $\tau=\mu^2\delta/(16\cdot4^ms^m)$, this gives $D_R<\delta V_L/(4s^m)\le\frac\delta2|J|$ by (g2).
- Lemma X gives $\mathbb P\{\lVert r\rVert_2^2\ge\tau\}\le e^{-D\tau/8}$, which applies because $e_r\le2m\eta\le\tau/4$ by (P3).
- In Proposition T, $\tilde r$ enters only through its pointwise variances ($\le2m\eta$, Lemma S(d)), T4 and Markov's inequality, which is legitimate.

## 4. Priority 3: NS16, tameness, Lemmas C, M, U and Proposition T

### 4.1 F1–F3 and Lemma 1.1 against the NS16 source

- **(F1).**
  - NS16 Theorem 1 needs $(\rho1)$–$(\rho3)$ for the limit, and $(\rho4)$ for $\nu>0$. The spectral measure of $F_\Lambda$ (uniform on
    $(2\pi)^{-1}B$ in NS16's $e^{2\pi i\lambda\cdot x}$ convention) has no atoms and compact support, and its support lies in no hyperplane.
  - Appendix C.2 (Majer's interior-point criterion, "in particular, condition $(\rho4)$ is satisfied when $0\in\spt(\rho)$") applies: $0$ is in
    the support and in the interior of its convex hull. Appendix C assumes $(\rho3)$, which holds. C.1 also applies, since a support with interior
    points lies in no quadric.
  - Theorem 1 holds for every bounded open convex $S\ni0$, so the cube $S=\Lambda^\circ(0,1)$ used in Proposition T is allowed.
- **(F2).** NS16 Lemma 6 (the Bulinskaya-type lemma) requires the assumptions of §5.1: a normalized field, $K\in C^{2,2}$ with bounded derivatives on
  the diagonal, and $\det C_x\ge\kappa>0$. Here $k_\Lambda(0)=1$, $k_\Lambda\in C^\infty$ with bounded derivatives, and $C_x=\sigma_B^2I$ with
  $\sigma_B^2=|B|^{-1}\int_B\lambda_1^2\,d\lambda>0$.
- **(F3) and Lemma 1.1 (tameness).** NS16 defines tame as controllable, plus translation-invariant local limits, plus no atoms. Controllable means
  $\liminf\det C_{x,L}>0$ with $C_{x,L}=L^{-2}\partial_x\partial_yK_L$, and $\limsup\lVert K_L\rVert_{L,Q,2}<\infty$. All three parts hold for both
  cutoffs:
  - Controllability: $C_{x,L}=\sigma_L^2I\ge\sigma_-^2I$ by (E3), and $\lVert K_L\rVert_{L,Q,2}\le1$ because $|k_i|\le L$.
    - Sampled $\inf\sigma_L^2=0.185$ for the $m=2$ cube. The infimum is $1/6$, approached as $L\uparrow2$, consistent with (E3).
  - Local limits: $K_L(x+u/L,x+v/L)\to k_\Lambda(u-v)$ in $C^\infty_{\rm loc}$ for every $x$, by Riemann sums and (E2).
  - The limit spectral measure has no atoms.
- **The mean asymptotics.**
  - NS16 Theorem 3(i) with $\varphi\equiv1\in C_0(X)$ on the compact $X=\mathbb T^m$, together with (iii), gives
    $\mathbb EN(f_L)/L^m\to(2\pi)^m\nu_\Lambda$, that is $\mathbb EN(f_L)=(\nu_\Lambda+o(1))V_L$.
  - The cube matches NS16 §2.1 (an ensemble on $\mathbb R^m/\mathbb Z^m$ whose limit has spectral measure uniform on $[-1,1]^m$) through
    $\nu(G)=(2\pi)^m\nu_\square$, by the linear change of variables.
- **Real $L$.** NS16's parametric ensembles are indexed by countable sets. The constructor's argument along arbitrary sequences $L_j\to\infty$ is
  correct.
- **The ball** is not in NS16. The verification above is exactly its tameness, and it is complete.

### 4.2 Lemmas C, M and U

- **C(b).** The cells $C_k^L$ have volume $L^{-m}$, so the $\zeta^{(i)}_k$ are i.i.d. $N(0,1)$. The covariance of $u^\sharp_L$ is
  $D^{-1}\sum_{\Lambda_L}\cos(k\cdot(y-y')/L)=K_L((y-y')/L)$.
- **C(c).** The three error terms all tend to 0, uniformly on compacts:
  - $(|B_L|^{-1/2}-|B|^{-1/2})^2|B_L|\to0$, since $|B_L|=D/L^m\to|B|$;
  - $|B_L\triangle B|\to0$, since $B_L\triangle B$ lies in the $\frac{\sqrt m}{2L}$-neighbourhood of $\partial B$;
  - the phase term is at most $C(1+|y|)^2L^{-2}$.

  Morrey's inequality on unit cubes, with variances of orders $\le3$, then gives $\mathbb E\lVert u^\sharp_L-F_\Lambda\rVert_{C^2(Q)}^p\to0$.
- **M.** The proof (a subsequence converging a.s., lower semicontinuity T2(c), and Fatou's lemma for the $[0,M]$-valued truncations) is correct.
- **U.** On the coupling event, $\mathrm{Crit}_\mu(u^\sharp_L;Q)\subset\mathrm{Crit}_{2\mu_0}(F_\Lambda;Q)$ for $\mu\le\mu_0$. The lemma is correct.

### 4.3 Proposition T (means $\ge(\nu_\Lambda-3\eta')s^m$ uniformly in $L$)

**Order of choices.**
- $s$ from NS16 Theorem 1 ($L^1$ convergence on $\Lambda^\circ(0,s-4)$);
- $M$ by monotone convergence;
- $L_1$ from Lemma M;
- $\mu$ and $L_2$ from Lemma U, with $\varepsilon_0=\eta's^m/(10M)$ and $\mu=\min(1,\mu_0/(2c_+))$;
- $\eta_T$ for $\tilde r$, via Lemma S(d), T4 and Markov;
- $r_T(\eta)$ from Lemma G(b), uniform in $L$;
- $L_3(\eta)=\max(L_2,L_S(\eta))$.

There is no circularity: $\mu$ does not depend on $\eta$, and $\eta_T$ depends on neither $r$ nor $L$.

**The bound.**
- On $\mathcal B$, T1 applies with thresholds $(2\mu,2\mu)$, $\ell=1$ and $g=-(\tilde G_r+\tilde r)$, with $W_\Gamma\subset Q^-$ for components in
  $Q^{--}$. So $X_0\ge\min(N(\tilde u_L;Q^{--}),M)$ on $\mathcal B$.
- $\mathbb P(\mathcal B^c)\le3\eta's^m/(10M)$ then gives $\mathbb EX_0\ge(\nu_\Lambda-\frac52\eta')s^m-\frac12\eta's^m=(\nu_\Lambda-3\eta')s^m$.
- $\nu_\Lambda$ is used only for the fixed field $F_\Lambda$, never for an $\eta$-dependent field, so no continuity of the Nazarov–Sodin constant in
  the spectral measure is needed. This point is easy to get wrong, and the constructor gets it right.

## 5. Priority 4: the §8 assembly and stage 2 ($m\ge3$)

### 5.1 §8 (every $m$)

- **(g1)** The tiles lie in $a+[0,2\pi L]^m$, $Ks\le2\pi L$, and the images of the $\operatorname{int}Q_j$ are disjoint.
- **(g2)** $|J|s^m\ge V_L(1-mps/(2\pi L))$, by Bernoulli's inequality.
- **(g3)** Colour classes are taken mod $p=\lceil4r/s\rceil+2$, at $\mathbb T_L$-distance $\ge(p-1)s\ge4r+s$.
- **Deterministic step (8.1).** T1 applies with thresholds $(\mu,\mu)$ and $\sup|g|<\mu$.
- **Probabilistic step.**
  - Hoeffding within classes (T5, $t=\eta's^m$).
  - T6 for $G_r$ with threshold $\mu/2$ and fraction $\delta/2$. The hypothesis $m_H\le\frac12\cdot\frac\mu2\sqrt{\delta/2}$ is exactly (P4), and
    the bound is $\exp(-\mu^2\delta|J|/(64\sigma_*^2))$.
  - Step (iii) for $\tilde r$, as in §3.4.
- **Conclusion.** Outside three events, $N(f_L)\ge(\nu_\Lambda-6\eta')V_L>(\nu_\Lambda-\varepsilon)V_L$.
  - Each event has probability $\le e^{-cL^m}$ with the stated $c$, using $|J|\ge(2\pi)^mL^m/(2s^m)$ and $D\ge m^{-m/2}L^m$.
  - The range $1\le L<L_0$ is absorbed into $C$.
  - I re-derived the three exponents.

### 5.2 Stage 2: the hypotheses listed at the end of the constructor's §8

All are verified against K §§8–9.
- **K 9.1 (T1).** Here $u\in C^2$ and $g$ is continuous. $\Gamma$ is a component of $Z(u)$ in a bounded open cube, hence compact. Conditions (a) and
  (b) are verified in place in both uses: Proposition T with $u=\tilde u_L/c_L$, and §8 with $u=\tilde F_r$.
- **K 9.2 (T2).**
  - (a) and (b) are purely topological; (b) holds verbatim on $\mathbb T_L$.
  - (c) is used for $F_\Lambda$, which is $C^3$ with $|F_\Lambda|+|\nabla F_\Lambda|>0$ by (F2).
  - (d) is used for $\tilde u_L$ and $u^\sharp_L$ (Lemma R(a)), for $F_\Lambda$, and for $X_j$, where the event
    $\{\mathrm{Crit}_\mu(\tilde F_r;Q_j)=\varnothing\}$ plays the role of $\Omega'$.
- **K 8.4 (T3).** $V$ is the open cube concentric with $Q_j$ of side $\frac12(s+2\pi L)\in(s,2\pi L)$. $\pi_L$ is injective, continuous and open on
  $V$, and $U=\operatorname{int}Q_j$ has compact closure in $V$.
- **K 9.3 (T4, $p=2m$).** It is applied on closed unit cubes (the tile side $s$ is an integer) to $C^1$ functions: $\partial^\alpha\tilde G_r$ and
  $\partial^\alpha\tilde r$ with $|\alpha|\le1$, and $\partial^\alpha(u^\sharp_L-F_\Lambda)$ with $|\alpha|\le2$, which are $C^3$ versions. The moments
  of orders $\le3$ come from Lemmas G(a), S(d) and C(c).
- **K 9.5 (T6).**
  - The sets are compact: $E_j=\pi_L(Q_j)$ in $\mathbb T_L$.
  - $G_r$ is centred Gaussian with continuous paths.
  - $\mu\sqrt\delta\ge2m_H$ in the scaled form, which is (P4).
  - The proxy $\sigma_H^2\le\sigma_*^2$ is uniform in $L$ (Lemma G(c)).
- **P Lemma 2.5 / K 9.4 (T5).** It needs only $[0,M]$-valued variables, independent within each class.
- **NS16.** All inputs are stated in every dimension.

## 6. Priority 5: Theorem B

- **Lemma R.**
  - Transversality (Guillemin–Pollack): for fixed $x$, the map $v\mapsto(v(x),\nabla v(x))$ is onto $\mathbb R^{m+1}$. Indeed $v=1$ gives $(1,0)$,
    and $v=\sin(y_i-x_i)\in H_L$ gives $(0,e_i)$; this needs $e_i\in\Lambda_L$, true for $L\ge1$ and both cutoffs.
  - Since $m<m+1$, a.e. $v$ has no singular zero. The same argument with $\nabla v$ alone shows a.e. $v$ is Morse.
  - The set of $v$ for which $-t$ is a critical value is the translate by $-t\mathbf 1\in H_L$ of a null set.
  - $N(v+t)$ is locally constant by Ehresmann's theorem, applied to the proper submersion $\mathcal M\to I$.
- **Lemma Mo (the level-set step).** The lemma counts components of the level set $\partial M_a=g^{-1}(a)$, not of the sublevel set $M_a$:
  - $b_0(\partial M_a)\le b_1(M_a,\partial M_a)+b_0(M_a)$, from the exact sequence of the pair;
  - $b_1(M_a,\partial M_a)=b_{m-1}(M_a)$, by Lefschetz duality with $\mathbb Z/2$ coefficients;
  - $b_\lambda(M_a)\le c_\lambda$, by Milnor's CW structure, since $a$ is regular.

  Hence the number of components is at most $c_0+c_{m-1}$, which is at most the number of critical points below $a$, since $0\ne m-1$ for $m\ge2$.
  - Numerically ($m=2$; per cutoff, 60, 40 and 20 samples at $L=3,5,7$, so 240 samples in all, each tested at $t\in\{0,0.5,\dots,2.5\}$):
    $N_t\le c_0+c_1$ held in all 1440 (sample, level) tests.
  - Equality is typical for $t\ge2$, where the level set consists only of small ovals around minima (`output_morse_kacrice.txt`).
- **Lemma KR.**
  - The area formula plus local diffeomorphisms at nondegenerate critical points, followed by Fatou's lemma, is correct.
  - $\nabla f(0)$ depends only on the $\eta_k$, and $(f(0),\nabla^2f(0))$ only on $(\xi_0,\xi_k)$, so they are independent.
  - $p_{\nabla f(0)}(0)=(2\pi)^{-m/2}(L\sigma_L)^{-m}$, by (E3).
  - The determinant bound: Cauchy–Schwarz with $\mathbb P\{f(0)<-t\}^{1/2}\le e^{-t^2/4}$; Minkowski over the $m!$ terms; generalized Hölder with
    $\mathbb EY^{2m}=(2m-1)!!(\operatorname{Var}Y)^m$; and $\operatorname{Var}\partial_i\partial_jf\le L^4$. $C_{KR}$ is correct.
  - Numerically the empirical $\mathbb E\#\{\nabla f=0,f<-t\}/L^2$ is 20 to 100 times below $C_{KR}e^{-t^2/4}$ ($m=2$).
- **Lemma CM.** $\gamma(A)=\int_Ee^{-\langle h,y\rangle-|h|^2/2}d\gamma$, and Cauchy–Schwarz gives $\gamma(E)^2\le\gamma(A)e^{|h|^2}$.
- **Assembly.**
  - $t_0=2(\log_+\frac{2C_{KR}}{\varepsilon'(2\pi)^m})^{1/2}$ makes the Markov bound at most $\frac12$ for every $L\ge1$, including the case
    $\log_+=0$.
  - $h=t_0\sqrt De_0$ shifts $f_L$ by the constant $t_0$, with $|h|^2=t_0^2D\le3^mt_0^2L^m$. $A$ is Borel by Lemma R(c).
  - The result is $\mathbb P\ge\frac14e^{-t_0^2D}\ge e^{-C'L^m}$ with $C'=3^mt_0^2+\log4$.
  - The Remark is correct: the naive shift costs $e^{-cL^m\log L}$, which is why the Kac–Rice count is needed.

## 7. Priority 6: literature

**Searches.** All were run on Mon Dec 21 2026, 06:42–06:50 AM PST.
- arXiv API queries, sorted by submission date, every returned entry inspected:
  - `abs:"trigonometric" AND abs:"nodal" AND abs:"concentration"` (0 hits); `abs:"trigonometric" AND abs:"connected components"`;
  - `abs:"band-limited" AND abs:"concentration" AND abs:"nodal"`; `abs:"lower tail" AND abs:"nodal"` (0);
    `abs:"lower concentration" AND abs:"components"`;
  - `abs:"exponential concentration" AND abs:"nodal"`; `abs:"nodal components" AND abs:"deviation"` (0);
    `abs:"nodal domains" AND abs:"exponential" AND abs:"torus"` (0);
  - `abs:"Nazarov" AND abs:"Sodin" AND abs:"concentration"`; `abs:"Betti numbers" AND abs:"Gaussian" AND abs:"concentration"`;
    `abs:"nodal" AND abs:"large deviation"`; `abs:"excursion sets" AND abs:"concentration" AND abs:"components"`;
  - `abs:"random trigonometric polynomials" AND abs:"components"`; `abs:"trigonometric polynomials" AND abs:"nodal"`;
    `abs:"band-limited" AND abs:"components"`; `abs:"nodal count" AND abs:"concentration"`; `abs:"component count" AND abs:"Gaussian"`;
  - `abs:"number of nodal domains" AND abs:"concentration"`; `abs:"lower concentration"`; `abs:"nodal" AND abs:"torus" AND abs:"concentration"`;
  - `abs:"connected components" AND abs:"Gaussian" AND abs:"exponential concentration"` (0); `abs:"band-limited" AND abs:"nodal"`;
    `abs:"Nazarov-Sodin" AND abs:"tail"` (0); `abs:"number of connected components" AND abs:"trigonometric"`.
- Web searches: "exponential concentration number of nodal components random trigonometric polynomials torus several variables"; and
  "nodal components OR nodal domains lower tail exponential band-limited OR trigonometric ensemble Gaussian 2025 2026 arXiv".
- Sources consulted beyond abstracts (searched for the relevant passages, which were then read):
  - LaTeX sources: BMR20 v3 (arXiv:1811.08169; the lower-concentration corollaries and the Kostlan section), McAuley v2 (arXiv:2601.04002;
    the introduction), Muirhead–Wigman v2 (arXiv:2406.09659; §3).
  - Full-text pages: Beliaev–Muirhead–Wigman (arXiv:1901.09000; the definitions of nodal lower concentration and the examples section) and
    Wigman's survey (arXiv:2206.10020).
  - Introductions and main statements: Rozenshein (arXiv:1604.00638; Theorem 1.3) and Lakshmi Priya (arXiv:2012.10302).
  - Abstracts only: Beliaev–McAuley–Muirhead (arXiv:2303.07823), and all six of the constructor's 2024–2026 hits (arXiv:2611.33436, 2612.30202,
    2610.37113, 2607.19192, 2609.01007, 2501.10226). The constructor describes them accurately; none concerns component counts.

**Findings.**
- **Eigenfunction ensembles only.** For $m\ge2$, exponential concentration is in print only for eigenfunction ensembles:
  - NS09 (spherical harmonics);
  - Rozenshein (arithmetic random waves on $\mathbb T^d$, $d\ge2$, whose frequencies lie on a sphere $|k|=L$; this is not the cube or ball
    ensemble);
  - Lakshmi Priya (monochromatic waves, arithmetic random waves and spherical harmonics on balls).

  McAuley v2 (introduction, "Concentration bounds") says these "rely heavily on specific properties of Laplace eigenfunctions". For general fields it
  cites only the weaker RV19 and BMR20 bounds.
- **BMR20 v3.** Lower concentration only for stationary fields on $\mathbb R^d$ with decaying covariance, and for Kostlan's ensemble:
  - on $\mathbb R^d$: polynomial bounds $s^{2d-\alpha+\delta}$, or $\exp(-\gamma s^{d\alpha/(d+\alpha)})$ for stretched-exponential covariance decay;
  - for Kostlan: $\exp(-cn^{d/(d+2)})$.

  There is no torus or trigonometric ensemble. Even in principle, the $\mathbb R^d$ corollary would not apply here: the trigonometric kernels decay
  like $1/(L|x_i|)$ along the axes (cube) or like $(L|x|)^{-(m+1)/2}$ (ball), too slowly for its hypothesis.
- **Beliaev–Muirhead–Wigman (arXiv:1901.09000)**, in their discussion of band-limited ensembles: "it is not known … whether the nodal lower
  concentration property (1.11) holds. We believe that the nodal lower concentration property should hold for both $F$ and $\{\Phi_T\}_T$ for all
  $\alpha\in[0,1]$, in all dimensions $d\ge2$".
  - Their property is a lower tail of order $o(L^{-d})$; Theorem A gives $e^{-cL^m}$.
  - On the flat torus, the band-limited ensemble with $\alpha=0$ is exactly the ball ensemble.
- **Muirhead–Wigman (\cite{MW26} on the sheet), §3.3.** Two propositions, "General finite-range approximation" and "Finite-range approximation for
  band-limited ensembles" (3.9 and 3.11 by my count of the arXiv v2 source):
  - They write isotropic fields on $\mathbb S^2$ as moving averages $q\star W$ of spherical white noise.
  - They couple $f$ with $q^{(r)}\star W$, where $q^{(r)}$ is $q$ times a smooth cut-off, and apply this to band-limited ensembles for decoupling.

  This is a precedent for the *technique* of Lemmas P and V, not for the result. They use the exact band-limited kernel, whose slow decay gives only
  weaker bounds. As far as I can tell, two things here are new: the smoothing of the spectral cut-off, which yields an $L$-independent Schwartz
  kernel, and the separate treatment of the boundary shell (Lemmas S, PP, X). This is fix F1.

**Verdict: Theorem A is NEW AS FAR AS WE CAN TELL**, for both cutoffs and every $m\ge2$. Theorem B is elementary; I found no reference, and the
constructor's claim of no novelty beyond the observation is appropriate.

## 8. Numerics (evidence only)

- **`code_A/numerics_m2.py`** (read). The count (nodal domains minus 1, with 4/8 dual connectivity on a periodic grid) is sound up to the stated $+1$,
  and the outputs are plausible.
- **`code_audit_A/check_split_periodization.py` → `output_split_periodization.txt`** checks:
  - Poisson summation (a Gaussian, and $q_\eta$ itself);
  - the plateau and support of $\chi_\eta$;
  - the ranges of $c_L$, $\inf\sigma_L^2$, and $L_S(\eta)$.
- **`code_audit_A/check_morse_kacrice.py` → `output_morse_kacrice.txt`.**
  - No violation of $N_t\le c_0+c_1$ in 1440 (sample, level) tests (240 samples, 6 levels).
  - The Euler-characteristic check of the critical-point finder failed in 4 of 240 samples. These are missed points, which can only make the test
    stricter.
  - Kac–Rice margins are 20 to 100 times.
- **`code_audit_A/check_pp_adversarial.py` → `output_pp_adversarial.txt`.** Adversarial Lemma PP ratio at most $0.162$.
- **`code_audit_A/check_mean_count.py` → `output_mean_count.txt`.** An independent count by marching squares, not by nodal domains:

  | Cutoff | $L$ | mean $N(f_L)/V_L$ |
  |---|---|---|
  | cube | 8 | 0.00453 |
  | cube | 12 | 0.00450 |
  | ball | 8 | 0.00346 |
  | ball | 12 | 0.00305 |

  $\mathrm{sd}\cdot\sqrt{V_L}$ stays at 0.05–0.08. This is consistent with the constructor's 0.0042 (cube) and 0.0030 (ball).

## 9. Priority 7: the proposed sheet text (§12) and the fixes

**What is correct as written.**
- The statement: constants depend on $m$, $B$ and $\varepsilon$; it holds for all $L\ge1$; $\mathbb EN(f_L)=(\nu_B+o(1))(2\pi L)^m$, with the
  right citations. For the cube with non-integer $L$, $\Lambda_L=\Lambda_{\lfloor L\rfloor}$ and $(2\pi\lfloor L\rfloor)^m=(1+o(1))(2\pi L)^m$, so
  this is consistent.
- The optimality sentence (Theorem B).
- "Proof in brief": an accurate summary.
- The "Still open" replacement and the audit-record line.

**F1 (required; credit).**
- In "Credit (11)", replace "new are the periodization identity, the Plancherel--P\'olya control of the boundary shell, and the coupling for the
  means." by:
  > new as far as we can tell are the smoothing of the spectral cut-off, which by Poisson summation turns the smooth part into white noise convolved
  > with a Schwartz kernel independent of $L$ on $\R^m/2\pi L\Z^m$ (moving-average representations with a truncated kernel were used for band-limited
  > ensembles on $\mathbb S^2$ in \cite[\S3.3]{MW26}, with the exact, slowly decaying kernel), the Plancherel--P\'olya control of the boundary
  > shell, and the coupling for the means.
- In the constructor's §10 "New" list and in its ledger, retag Lemma P as "[proved; classical identity (Poisson summation), new use]". Retag PP as
  "[proved; classical Plancherel–Pólya type inequality, new use]".

**F2 (required; sheet completeness).** Add these two edits to §12.
- (a) In the header paragraph "Our progress" (`problem.tex` lines 57–58), replace "while the upper tail at the natural speed $n^{m/2}$ and both
  tails for the trigonometric ensemble remain open;" by:
  > while the upper tail at the natural speed $n^{m/2}$ remains open; for the trigonometric ensembles on $\mathbb T^m$, $m\ge2$ (cube and ball
  > cutoffs), the lower tail holds at the optimal speed $L^m$ (new as far as we can tell), while the upper tail remains open;
- (b) In the "Answer (partial)" box (lines 127–133), insert the following after "and the upper tail at speed $\sqrt n$ for every $m\ge2$." and
  before the closing brace of the bold `\textbf{...}`:
  > For the trigonometric ensembles on $\mathbb T^m$, $m\ge2$ (cube and ball cutoffs), the lower tail holds at the optimal speed $L^m$.

The "Previous results" bullet "What remains" describes the literature and should stay unchanged. If an upper-tail result for the trigonometric
ensembles lands at the same time, edits (a) and (b) and the "Still open" replacement must be merged with it.

**Optional (O1–O6).**
- **O1.** Notation clash: $r$ is both the truncation radius ($r\ge r_T(\eta)$, $p=\lceil4r/s\rceil+2$) and the remainder field ($\lVert r\rVert_2$,
  $\tilde r$). Rename one, for example the radius to $\rho$.
- **O2.** In Lemma 1.1, "checking at one point of one chart" relies on the second observation of NS16 §1.4.1 (a transitive group of isometries);
  cite it explicitly. Alternatively, note that the computation is uniform in the base point, so tameness holds directly in every chart $\pi_a$.
- **O3.** Before any public use, drop the internal references (the status paragraph's "the planner's" and the planning file it names, and "This
  confirms the planner's …" in Theorem B step 3).
- **O4.** In "Proof in brief (11)", write "the normalized $L^2$ norm $\|r\|_2^2=(2\pi)^{-m}\int_{\mathbb T^m}r^2$". With the unnormalized norm, the
  quoted inequality would be off by a factor $(2\pi)^m$.
- **O5.** "Proof in brief" may also point to the sheet's existing $\mathbb R^m$ item "All dimensions and all levels" (currently numbered (11)) as the
  $m$-dimensional template. The present wording, "(1) in dimension $m$ with the tools of (8)", is accurate too.
- **O6.** "Credit (11)" could add the remark of Beliaev–Muirhead–Wigman (arXiv:1901.09000) that lower concentration for band-limited ensembles is
  unknown and conjectured. This needs a new bibliography entry.

## 10. Conclusion

- Theorem A (both cutoffs, every $m\ge2$) and Theorem B are proved correctly.
- The only required changes are F1 (narrow the credit for the periodization and truncation technique, citing \cite{MW26} §3.3) and F2 (two further
  sheet edits where the sheet still says both trigonometric tails are open).
- The literature verdict is NEW AS FAR AS WE CAN TELL.

## Closing check

At 06:58 AM PST, `constructor_A.md` still had md5 `711c5bd459730bf82fd4cd5a067fad70` and 749 lines, so this audit applies to that version.
This file was finalized at 06:58 AM PST.
