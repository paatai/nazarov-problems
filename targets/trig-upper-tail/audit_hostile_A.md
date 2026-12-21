Curated by Paata Ivanisvili

# trig-upper-tail (N095(b), proposed item (11)) — Hostile audit A

**Audited version.** `targets/trig-upper-tail/constructor_A.md`, md5 `9e7f096c1b7b7ed44d0a7a322c587e97`, 409 lines (re-checked unchanged at 06:51 PT), and its numerics `code_A/checks.py`, `code_A/checks_output.txt`. Line numbers below refer to this version.

**Auditor's numerics (evidence only).** `code_audit_A/audit_checks.py`, output `code_audit_A/audit_output.txt`; run with `nice -n 10` on two threads.

**Timeline (PT, 2026-12-21).** Audit started 06:26. Literature searches 06:38:59–06:40:02. Numerics 06:43–06:47. Second line-by-line pass 06:47–06:59. This file written 06:59–07:02.

**Read.** The N095 sheet; `AUDIT.md`; [KL] `targets/kostlan-lower-tail/constructor_A.md` (8.4, 9.1–9.5, 10.2); [AU] `targets/analytic-upper-tail/constructor_A.md` (Proposition E$^\tau$, Theorems AU and AL, §§7–8); [KU] `targets/kostlan-upper-tail/constructor_A.md` (§7, 12.1–12.10, Lemma H$_a$); [CB] `targets/nodal-concentration-bf/constructor_B.md` ((B6), (B11), Lemma T, Lemma H); the TeX source of NS16 (arXiv:1507.02017) and the texts of McA26 (arXiv:2601.04002) and NZ24 (arXiv:1912.12051), kept in `/tmp`. **Not read:** the `blind_*` files of this folder and the in-flight folders excluded by the task.

## Verdict

**Overall: VALID WITH FIXES.** Theorems A and B hold as stated, for every $m\ge2$ and both cutoffs, at the speeds claimed. Three fixes are required, all minor and fully specified in §10:
- F1: Theorem B passes from the coupling space to $f_L$ for an outer probability without justification. A short measurability argument replaces it.
- W1 and W2: a wording change in the proposed sheet text, and a companion edit to the sheet's summary paragraph.

The rest is cosmetic (C1–C4). Lemmas S, Q and D carry the new content, and I found no gap in them or in the assembly.

| Ledger | Verdict |
|---|---|
| NS | VALID (cosmetic C1) |
| S | VALID |
| Q, Q4, Q5 | VALID |
| P$_T$, D | VALID |
| B, R, M | VALID |
| G | VALID (not used) |
| F (Remark 6.2) | VALID: the counterexample is correct |
| E$_T$ | VALID (cosmetic C2) |
| T$_k$, J$_T$ | VALID (cosmetic C3) |
| 11.1 and (11.1)–(11.3) | VALID |
| A ($m=2$ and $m\ge3$) | VALID |
| B ($m=2$ and $m\ge3$) | VALID WITH FIXES (F1) |
| B$^+$ | VALID as a conditional statement |
| U$_T^{(k)}$ | correctly stated as open |
| Novelty | agree: NEW AS FAR AS WE CAN TELL |
| §14 sheet text | VALID WITH FIXES (W1, W2) |

## 1. Lemma S (lines 71–91)

Checked line by line. No gap.

- **Exact in law, for every $L\ge1$ and not only asymptotically.**
  - $\operatorname{supp}\psi_\omega\subset(1-\omega)\Lambda$, so $\psi(k/L)\ne0$ forces $k\in(1-\omega)L\Lambda\subset\Lambda_L$. Hence the Poisson series for $\mathrm{Per}_Lq(y-z)$ is the finite sum over $\Lambda_L$, for the cube and for the ball.
  - On $\mathbb T_L$ the functions $1$, $\cos(k\cdot/L)$, $\sin(k\cdot/L)$ ($k\in\Lambda_L^+$) are orthogonal, with squared norms $V_L$, $V_L/2$, $V_L/2$. So $W_0$ and the $W_k=W(\cos)-iW(\sin)$ are independent. Each $W_k$ is circular, since $\mathbb EW_k^2=\|\cos\|^2-\|\sin\|^2-2i\langle\cos,\sin\rangle=0$, and $\mathbb E|W_k|^2=V_L$.
  - Hence $h^b_k=a_LV_L^{-1}\psi(k/L)W_k$ has variance $D^{-1}\psi(k/L)^2$. Adding the independent shell, of variance $D^{-1}(1-\psi^2)$, gives independent, circular, conjugate-symmetric coefficients of variance $D^{-1}$. This is the law of $F$ in (1.2), and it is real because ψ is even.
- **Normalisations.** $a_L^2=V_L/D\le A_m$ by (1.1): the cube $[-L/\sqrt m,L/\sqrt m]^m\subset L\Lambda$ contains at least $(L/\sqrt m)^m$ lattice points, since $2\lfloor x\rfloor+1\ge x$.
- **(a) Poisson summation and (b) the pointwise bound.**
  - (a) Unfolding the integral gives the coefficient $V_L^{-1}\hat g(k/L)$.
  - (b) For $y\in[-\pi L,\pi L]^m$ and $n\ne0$, $|y+2\pi Ln|_\infty\ge\pi L|n|_\infty$, and the tail is $\le C\,A(1+\pi L)^{-2N}\le C\,A(1+|y|_T)^{-N}$.
- **(d) Finite range.**
  - $\operatorname{supp}(q\chi_\rho)\subset\bar B(0,2\rho)$ with $2\rho<\pi L$, so $F_\rho$ and its derivatives at $y$ depend only on $W$ in the torus ball of radius $2\rho$ about $y$.
  - Sets more than $4\rho$ apart have disjoint such neighbourhoods. White noise on disjoint sets is independent, and $S$ is independent of $W$ by construction.
  - $F_\rho$ and $G_\rho$ have infinitely many frequencies, but Lemma Q is never applied to them. I checked every use of Lemma Q: Q4 is applied to $F$ in E$_T$ and J$_T$, and Q5 to $S$ and $\partial_lS$. These are trigonometric polynomials with frequencies in $\Lambda_L$.
- **(e) Remainder.**
  - $\operatorname{Var}\partial^\alpha G_\rho(0)=a_L^2\|\mathrm{Per}_L\partial^\alpha g_\rho\|^2_{L^2(\mathbb T_L)}$. By (b) this is $\le A_mC^2A_\rho^2\int(1+|y|_\infty)^{-2N}dy$, uniformly in $L$, and $A_\rho\to0$.
  - The covariance decay follows from $\int\mathrm{Per}_Lu(w-z)\mathrm{Per}_Lv(-z)dz=\mathrm{Per}_L(u*\tilde v)(w)$ and Peetre's inequality, uniformly in $\rho\ge1$ and $L\ge1$.
- **(f) Shell and (g) bulk covariance.**
  - (f) $\sigma_S^2\le D^{-1}\#(\Lambda_L\setminus(1-2\omega)L\Lambda)\to1-(1-2\omega)^m\le2m\omega$. Also $\operatorname{Var}\partial^\alpha S(0)\le\sigma_S^2$, because $|(k/L)^\alpha|\le1$.
  - (g) $k_b=(V_L/D)\mathrm{Per}_L((\psi^2)^\vee)$, with decay uniform in $L$.
- **Numerics (A).**
  - The direct sum and the Poisson formula for $k_b$ agree to $3.1\cdot10^{-12}$ ($m=1$, $L=60$) and $2.7\cdot10^{-7}$ ($m=2$, ball, $L=30$).
  - With ω = 0.2: $\sigma_S^2=0.325\le2m\omega=0.4$ for $m=1$, and $0.534\le0.8$ for $m=2$ (ball). Also $V_L/D\approx12.6\le A_2\approx79$.
  - For $m=1$, $L=60$, on $|w|\ge80$: $\max|k_b|=1.1\cdot10^{-3}$, against $\max|k_L|=1.3\cdot10^{-2}$.

## 2. Lemma Q, Corollaries Q4 and Q5 (lines 93–115)

No gap. **No independence or decorrelation is used anywhere.** Every joint event is reduced to one Gaussian quadratic form $\Phi_U$, where $U$ is a union of polydiscs that are disjoint (Q4) or overlap boundedly (Q5, and Step 2 of E$_T$).

- **(Q1)** uses only $\mathbb Eg_k\bar g_{k'}=s_k\delta_{kk'}$. Circularity kills the terms with $k'=-k$.
- **(Q2)** $|H|^2$ is plurisubharmonic; apply the area mean value inequality in each variable in turn.
- **(Q3)**
  - Parseval in $x$ for each fixed imaginary part $y$ gives $\int_{\mathbb T_L}|H(x+iy)|^2dx=V_L\sum_k|g_k|^2e^{-2k\cdot y/L}$. Integrating over $y\in[-\tau,\tau]^m$ gives $\Phi_{U_\tau}=V_L\sum_k|g_k|^2w_k$.
  - After grouping $\pm k$, this is diagonal in the real coordinates ζ. The entries are $V_Ls_0w_0$ and $V_L\frac{s_k}2(w_k+w_{-k})$, all $\le\beta=V_Ls_{\max}(2\tau)^me^{2m\tau}$.
  - For $U\subset U_\tau$, $0\preceq B_U\preceq B_{U_\tau}$, because $\Phi$ is pointwise monotone in $U$. So $\operatorname{spec}B_U\subset[0,\beta]$; $U$ need not be a product set.
  - The Laplace transform of a Gaussian quadratic form then gives $\mathbb Ee^{\theta\Phi_U}\le e^{2\theta\operatorname{tr}B_U}=e^{2\theta\mathbb E\Phi_U}$ for $\theta\le1/(4\beta)$.
  - $s_{\max}\le1/D$ and $V_L/D\le A_m$, so $\theta_\tau$ depends only on $m$ and τ.
- **Q4.**
  - The polydiscs $P(c_a,\rho+1)$ are disjoint when $|c_a-c_b|_T>2(\rho+1)$, and embedded when $4(\rho+1)<2\pi L$.
  - On the intersection of the events, $\Phi_U\ge\pi^m\sum t_a^2$. Chebyshev with (Q3) bounds the probability, and $t_a\ge t_*$ absorbs the mean.
- **Q5.**
  - The proviso and the conclusion are correct.
  - In (ω3) it is applied with $\mu'=\mu/(2\sqrt m)$, $\delta'=\bar\delta$, $N_1=2^m$ and $V_L\le(2s)^m|J|$. This gives exactly the threshold $\sigma_S^2\le\pi^m\mu^2\bar\delta/(16m\,8^me^{2m}s^m)$ of (ω3), and the probability $\exp(-\theta_1\pi^m\mu^2\bar\delta|J|/(m2^{m+3}))$ of (E5).
- **Numerics (B).**
  - The tube integral $\int_{U_\tau}|H|^2$ computed by quadrature equals $V_L\sum|g_k|^2w_k$ to relative error $10^{-15}$ ($m=1$, $L=6$; $m=2$, $L=4$; $\tau=0.7$).
  - $\max_k\prod_jw\le(2\tau)^me^{2m\tau}$ holds.

## 3. Lemmas P$_T$ and D (lines 116–125)

No gap. The bound is uniform in $L\ge L_*$ and in the number of points.

- **The bound $\Gamma\succeq\Gamma_b$.** The split with the fixed $\omega_*=\frac14$ is exact in law (Lemma S(c)), and $\Gamma_s\succeq0$. The constants depend only on the law of $F$, so they are fixed before ω (Remark (1)), and the parameter order of §9 is not circular.
- **Diagonal blocks.** By stationarity they are the same at every point, and $F(y)$, $\nabla F(y)$ are uncorrelated (odd sums). Riemann sums converge to $\Sigma_\infty=|\Lambda|^{-1}\operatorname{diag}(\int\psi_*^2,\int\psi_*^2\xi\xi^{\mathsf T})$. This is positive definite because $\psi_*=1$ on $\frac12\Lambda$.
- **Off-diagonal blocks.**
  - The entries are $\pm\partial^\gamma k_b^*(y_i-y_{i'})$ with $|\gamma|\le2$. By Lemma S(g) they are bounded by $C_*(1+|\cdot|_T)^{-m-1}$, uniformly in $L$.
  - Schur test: a row has $m+1$ entries for each other point, so $\|Y\|_{\rm op}\le(m+1)C_*S_{m+1}(D_*)$, independent of $|I|$ and of $L$.
  - Lemma P$_T$ (disjoint embedded sup-balls of radius $D'/2$, dyadic shells) is correct for $D'<\pi L$.
- **Conclusion.** Weyl's inequality and Cauchy interlacing apply as stated, and the density bound $(2\pi\lambda_*)^{-d/2}$ follows. Faces use only sub-vectors (12.1(iii)), so the ball's projected face spectrum never enters.
- **A necessary feature, not a gap: $D_*$ cannot be small.**
  - On a full grid of spacing $s$ the vector $(F,\nabla F)$ has dimension $(m+1)n$. This exceeds $D$ once $s\lesssim\pi\cdot3^{1/m}$ (cube) or $2\pi(3/|B_m|)^{1/m}$ (ball).
  - Aliasing classes with fewer than $m+1$ frequencies also force singularity.
  - The lemma only asserts that some $D_*$ exists.
- **Numerics (C), $m=2$.**
  - *Full grids.* $\lambda_{\min}=0$ for $s\le5$, and for $s=6$ except the cube at $L=12$ (0.162), as the dimension count and aliasing predict.
  - For $s\in\{7,8,10,12\}$ and $L\in\{12,24\}$, $\lambda_{\min}\in[0.059,0.268]$. The $L=12$ and $L=24$ values for $s=7,8,10,12$ are:

    | Cutoff | $s=7$ | $s=8$ | $s=10$ | $s=12$ |
    |---|---|---|---|---|
    | cube | 0.104 / 0.120 | 0.073 / 0.075 | 0.157 / 0.197 | 0.267 / 0.268 |
    | ball | 0.118 / 0.059 | 0.100 / 0.098 | 0.139 / 0.166 | 0.122 / 0.120 |

  - The only drop is for the ball at $s=7$, just above the dimension threshold ($3n/D=0.68$ and $0.74$). For $s\ge8$ the values are stable in $L$.
  - *Adversarial local search.* Over $s$-separated 24-point configurations ($L=24$, 6 restarts × 250 steps), the minimum of $\lambda_{\min}$ is:

    | Cutoff | $s=6$ | $s=8$ |
    |---|---|---|
    | cube | 0.126 | 0.176 |
    | ball | 0.092 | 0.142 |

  - This is consistent with a uniform $\lambda_*$ at large separation.

## 4. Transplanted mechanisms: E$_T$, T$_k$, J$_T$, Lemma 11.1, Lemmas B, R, M (lines 126–186, 265–278)

I checked every transfer against its source. No step uses covariance row sums of $F$, decay of $k_L$, or independence of $F$ at separated points.

- **E$_T$ (lines 156–168).**
  - Step 1 is Jensen ([CB] (B6)) on the disc of radius 1 about the midpoint; a.s. $F(c_e)\ne0$ (Lemma B).
  - Step 2 uses (Q2) on $P(c_e,2)$, overlap $N_1=K_mN_0$, AM–GM, $x^k\le(k/(e\theta'))^ke^{\theta'x}$ and (Q3) with $\theta_2$. This correctly replaces Borell–TIS.
  - Step 3 colours greedily into $P$ classes with $D_*$-separated midpoints, applies Hölder, and uses Lemma D within a class; $\int_{-1}^1|t|^{-b}dt\le4$ for $b\le\frac12$.
  - Step 4: the constants are consistent ($2aP\le\frac12$, $a\le1$). Cosmetic C2.
- **T$_k$ and J$_T$ (lines 174–185).**
  - The Taylor tail on $[-R,R]^k$ follows from Cauchy's estimates on $D(0,2R)\subset D(0,\rho_J)$, with $\#\{|\alpha|=l\}\le(l+1)^{k-1}$.
  - Lemma T$_k$ with degree $d_a-1$ forces a near-extremum.
  - $K_a=2kt_a$ bounds the Hessian, by Cauchy on unit polydiscs about $\bar B(0,R+2)\subset D(0,\rho_J)$. The grid point $y$ then has $|\nabla P_a(y)|\le\eta_a/2$ and $|P_a(y)|\le2\eta_a$.
  - (α) holds jointly by Q4, since $D_J>2\rho_J+2$.
  - (γ) holds jointly by Lemma D, since $|z_a-z_b|_T\ge D_J-2(R+1)\ge D_*$. The box volume $4\eta_a(2\eta_a)^k$ times at most $(2(R+2)/h_a)^k$ choices gives $g_a=C\,d_a^{k-1}2^{-d_a/2}$.
  - The min trick over splittings is correct, and $c_J=(\log2)/32$ is admissible since $4^{-1/k}\ge\frac12$. Cosmetic C3.
- **Lemma 11.1 and the boundary family (lines 269–277).**
  - I re-proved the topological step independently. Suppose a component $C$ of the compact set $Z(F)\cap\Phi$ lies in $\operatorname{relint}\Phi$. Components equal quasi-components in compact Hausdorff spaces, so there is a clopen $A$ in $Z(F)\cap\Phi$ with $C\subset A\subset\operatorname{relint}\Phi$.
  - Then $A$ is clopen in $Z(F|_{\mathbb T(\Phi)})$, so the component of $Z(F|_{\mathbb T(\Phi)})$ containing $C$ is $C$. This step needs no regularity.
  - In dimension 1, a.s. $F\ne0$ at the vertices, which form a fixed countable lattice (Lemma B).
  - The $(k-l)!$ chains are counted correctly. In (11.2), $3^{m-1}$ bounds the number of faces of an $(m-1)$-cube; (11.3) is also correct.
  - $N^\circ(\Phi')\le N(P_{c,O};E)$ follows from §8.
- **Lemma B (lines 128–129).**
  - This is [KL] 10.2 with variances $\le1$ from (1.3) and the one-point density from Lemma D.
  - The a.s. statements hold at each fixed $L\ge1$, because $\pm e_l\in\Lambda_L$ makes $(F,\nabla_PF)$ nondegenerate.
- **Lemma R (lines 131–134).**
  - (i) follows from [KL] 9.3 and Lemma S(e).
  - (ii) The tile-lattice sum is bounded uniformly in $s_L\ge8$, by Lemma S(e) with $N=m+1$.
- **Lemma M (lines 136–139).**
  - The $K^m$ translates, $K=\lfloor2\pi L/(t+1)\rfloor$, have spacing $\ge t+1$, so they are disjoint closed cubes.
  - By stationarity and Lemma NS, $K^m\mathbb EN(F;Q)\le\mathbb EN(F)=(\nu_\Lambda+o(1))V_L$. Also $V_L/K^m\to(t+1)^m$ uniformly in $t\le s'$.
  - So the means come from packing, with **no frame term**, for both cutoffs, as claimed.

## 5. Theorems A and B (lines 189–262, 279–293)

**Theorem A, $m=2$ (§9).** VALID.
- **Parameter order.** $s\to M\to\mu\to\omega\to\rho\to L$ is acyclic. $\lambda_*$, $D_*$, $\theta_{\rm E}$, $C_{\rm E}$ are fixed by the law of $F$. $D_J$ and $C_J$ depend on $R_s$, hence on $s$, which is chosen first.
- **Checks made.**
  - (E1)–(E5) and the conclusion $\eta+(\nu+3\eta)+\eta+\frac32\eta\le\nu+7\eta$.
  - The threshold in (ω3) (see §2).
  - $\bar\delta=\eta s^m/(4(m+1)M)$, which gives $MD^+<\eta s^m|J|/2$.
  - Hoeffding for $\tilde X_j$ and $b_j$: these are functions of $F_\rho$ on $Q_j^{+2}$, over classes more than $4\rho$ apart.
  - The inclusion $\{b_j=1\}\subset\{\mathrm{Crit}_{6\mu}(F)\ne\varnothing\}\cup\{\sup|G|\ge3\mu\}\cup\{\sup|\nabla G|\ge3\mu\}$.
- **Speeds.** (E1), (E2), (E4) and (E5) run at speed $|J|$. (E3) runs at $|J|^{1/m}$, via [KU] Lemma H$_{1/m}$(i). Since $|J|=n_L^m\asymp L^m$, the speed is $L$.

**Theorem A, $m\ge3$ (§11).** VALID.
- (E1) is replaced by (E1$_k$), $k=1,\dots,m-1$, through (11.1).
- (s1$_m$) and (s1$'_m$) compare $s^{m-1}$ with $s^m$, so they hold for large $s$.
- The speeds are $|J|$ for $k=1$ and $|J|^{1/k}$ for $k\ge2$. All are faster than the $|J|^{1/m}$ that remains from (E3).

**Theorem B, $m=2$ (§10).** VALID WITH FIX F1.
- Every component of diameter $\ge\delta$ meets the grid of mesh $h_L\le\delta/2$, since open cells have diameter $h_L\sqrt2<\delta$.
- Each edge meets $Q_j^{+2}$ for at most 4 tiles.
- The expansion $e^{\theta'\sum(S^{(\delta)}_j-M)_+}\le\sum_Be^{-\theta'M|B|}e^{\theta_h\sum_{E_B}\#}$ and Proposition E$_T$ give $(1+e^{-\theta'M}C_h^{n_h})^{|J|}$. Then (M′) gives speed $|J|\asymp L^2$ for the truncation term, which replaces (E3). All other events run at speed $|J|$.
- On $\mathrm{Good}_j$, $N^{\ge\delta}(F;Q_j)\le\min(\tilde Y_j,S^{(\delta)}_j)\le\tilde X_j+(S^{(\delta)}_j-M)_+$.
- The exponent $L^2=L^m$ is confirmed.

**Theorem B, $m\ge3$ (§11).** VALID WITH FIX F1.
- The hyperplane grid has mesh $h_L\le\delta/(2\sqrt m)$.
- Pieces of distinct tiles in one colour class are at least $D_J(\sqrt m)$ apart.
- Segments are handled by E$_T$ with $N_0=1$, higher faces by J$_T$, and the two bounds are combined by their geometric mean. A union over at most $n_h^{|B|}$ choices follows.
- $\kappa'^{1/k}\ge(\kappa/(n_h(m-1)!))^{1/(m-1)}$ for $k\le m-1$, and [KU] Lemma H$_{1/(m-1)}$(i) applies.
- The slowest events are this one and (E1$_{m-1}$), both at speed $|J|^{1/(m-1)}\asymp L^{m/(m-1)}$. The exponent is confirmed.

**F1 (outer probability; lines 252 and 286).**

*The gap.* Let $\mathcal V$ be the $D$-dimensional space of real trigonometric polynomials with frequencies in $\Lambda_L$, and γ the law of $f_L$ on $\mathcal V$. The proof works on the coupling space $(\Omega',\mathbb P')$ carrying $W$ and $S$. There it bounds the outer probability of $\{N^{\ge\delta}(F_b+S)>(\nu_\Lambda+\varepsilon)V_L\}$, but the theorem is about $f_L$. Outer probability is not determined by the law alone. On a non-standard space a measurable map with law γ can have $\mathbb P'^*(F^{-1}A)<\gamma^*(A)$. For example, take $\Omega'=\mathcal V$, $F$ the identity, and extend γ to the σ-algebra generated by the Borel sets and a non-measurable $A$, giving $A$ its inner measure. So one step is missing, and either of the following fixes it.

**(a) Preferred: $N^{\ge\delta}$ is measurable, so no outer probability is needed.**
- Let $\mathcal R=\{u\in\mathcal V:|u|+|\nabla u|>0\text{ on }\mathbb T^m\}$. $\mathcal R$ is open, and its complement is null for the Gaussian law of $f_L$ (Lemma B, a.s. statement).
- Let $u\in\mathcal R$ and $u'\to u$ in $\mathcal V$. For $u'$ close to $u$, $Z(u')$ is a normal graph over $Z(u)$. Its components are in bijection with those of $Z(u)$ and converge to them in the Hausdorff metric, so their flat diameters converge.
- A component of diameter $<\delta$ keeps diameter $<\delta$, so $\limsup N^{\ge\delta}(u')\le N^{\ge\delta}(u)$. Thus $N^{\ge\delta}$ is upper semicontinuous on $\mathcal R$, hence Borel on $\mathcal R$, hence measurable for the completed Gaussian law on $\mathcal V$.
- Then $N^{\ge\delta}(f_L)$ and $N^{\ge\delta}(F_b+S)$ are random variables with the same law, and Theorem B holds for the ordinary probability. Drop "outer probability" at lines 252 and 286.

**(b) Alternatively, keep the outer probability.**
- Realize $W$ (through an orthonormal basis of $L^2(\mathbb T_L)$) and $S$ on a standard Borel space. Then $F$ is a Borel map.
- Take $A\subset\mathcal V$ and a measurable $E'\supset F^{-1}A$, and set $B=\mathcal V\setminus F(\Omega'\setminus E')$.
- $B$ contains $A$; it is universally measurable, as the complement of an analytic set; and $F^{-1}B\subset E'$.
- So $\gamma^*(A)\le\bar\gamma(B)=\bar{\mathbb P}'(F^{-1}B)\le\mathbb P'(E')$, with bars denoting completions. Taking the infimum over $E'$ gives $\gamma^*(A)\le\mathbb P'^*(F^{-1}A)$.

Theorem A needs no fix: $N(f_L)$ is measurable (line 64).

## 6. Lemma NS (lines 60–67)

VALID. Checked against the TeX source of NS16 (arXiv numbering).

- **Theorem 1** (`thm:Euclid-version`). Its hypotheses hold for ρ, the normalized Lebesgue measure on Λ (cube or ball):
  - (ρ1), $\int|\lambda|^4d\rho<\infty$: ρ is compactly supported.
  - (ρ2): ρ has no atoms.
  - (ρ3): ρ is not supported on a hyperplane.
- **$\nu_\Lambda>0$ by (ρ4).** NS16 §1.1.2 and Appendix C show that a measure failing (ρ4) is supported in a quadric. Here $\operatorname{supp}\rho=\Lambda$ has interior.
- **Tameness (§1.2.6, `def:tame`).** All three conditions hold at every $x$ ($U'=\mathbb T^m$), for both cutoffs.
  - (i) Locally uniformly controllable (§1.2.5): $\|K_L\|_{L,Q,2}\le1$ since $|k/L|_\infty\le1$, and the gradient covariance $D^{-1}\sum(k/L)(k/L)^{\mathsf T}$ tends to $\frac13I$ (cube) or $\frac1{m+2}I$ (ball).
  - (ii) Translation-invariant limits: $K_{x,L}(u,v)=k_L(u-v)$. The Riemann sums converge uniformly on compact subsets of $\mathbb C^m$, because $\partial\Lambda$ is null and the integrands are equicontinuous. Hence they converge with all derivatives on real compacts.
  - (iii) $\rho_x$ has no atoms.
- **Theorem 3** (`thm:manifold`), with $\phi\equiv1$ on the compact $\mathbb T^m$ (§1.5.2).
  - It gives $\mathbb E|N(f_L)/L^m-n_\infty(\mathbb T^m)|\to0$. The density is $\bar\nu(x)=\nu(F_x)=\nu_\Lambda$ in the flat chart of $\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$.
  - So $n_\infty(\mathbb T^m)=(2\pi)^m\nu_\Lambda$, i.e. $\mathbb EN(f_L)=(\nu_\Lambda+o(1))V_L$.
  - NS16 §2.1 uses period 1 and $e^{2\pi i\nu\cdot x}$. Only the convention differs: $V_L=(2\pi L)^m$ matches the constructor's 2π-periodic normalisation.
- **The ball.** It is not in NS16, whose §2.1 treats the cube only. The constructor checks tameness for it directly, which is all Theorem 3 needs.
- **Measurability.** $N(f_L)$ is measurable by [KL] 9.2(d) with Lemma B.
- **Cosmetic C1.** Tameness is NS16 §1.2.6, not "§1.2.7" (line 63). The seminorm $\|\cdot\|_{L,Q,k}$ is defined in §1.2.3; controllability (§1.2.5) uses it.

## 7. Remark 6.2, Lemma G, Claim B$^+$, Lemma U$_T^{(k)}$

**Remark 6.2 (lines 147–152): the counterexample is correct.**
- **$u$ is in the support.** The frequencies $(0,0)$, $(\pm1,0)$ and $(0,j)$ with $|j|\le n\le L$ lie in $\Lambda_L$ for both cutoffs, so $u$ is in the support of the law of $F$.
- **Many components.** Each maximal interval of $\{T_n>0\}$ inside $(-0.95,0.95)$, in the variable $w=2L\sin(x_2/L)$, gives one oval $\{2L^2\sin^2\frac{x_1-0.1}{2L}=5^{-n}T_n(w)\}$.
  - The oval lies within $3\cdot5^{-n/2}\le0.12$ of the line $x_1=0.1$.
  - It is isolated in $Z(u)$, because $u>0$ nearby where $T_n<0$.
  - There are at least $0.39n-1$ such intervals.
- **Bounded right side.**
  - On the polydisc, $|w|\le2.36$ and $|T_n(w)|\le(|w|+(|w|^2+1)^{1/2})^n\le4.93^n\le5^n$, so $M_Q\le2$.
  - $|u(0)|\ge0.0049-0.0016$.
  - Hence $N(u;Q)\to\infty$ while the right side stays bounded, for any $C$ independent of $L$.
- **Numerics (D).** I used the text's $\varepsilon=5^{-n}$, with $L\in\{n,3n\}$ and $n\in\{4,8,12,16,24,32,40,60\}$.
  - The oval count is exactly $n/2-1$, which is $\ge0.39n-1$.
  - $M_Q\le0.823$ and $(1+\log(M_Q/|u(0)|))^2\le42.1$.
  - The constructor's own check (`code_A`, item 3) uses $\varepsilon=(2+\sqrt5)^{-n}$ and $L=60$, a different but equally valid instance (C4).

**Lemma G (lines 143–145).** VALID; it is not used anywhere.
- (a) is (b) with $M=2L+1$, where $n_\kappa=1$ for every κ.
- (b) is the circulant diagonalization of the grid Gram matrix.
- For the ball, the cube $[-\lfloor L/\sqrt m\rfloor,\lfloor L/\sqrt m\rfloor]^m\subset L\Lambda$ is a full residue system mod $M$, so $1\le n_\kappa\le C_m$.

**Claim B$^+$ (lines 307–309).** Correctly conditional.
- In (iii′) and (E1$_k$), only faces of dimension $2\le k\le m-1$ need stretched-exponential tails.
- Segments already have exponential moments by E$_T$, and in Theorem B (iii′) replaces (E3).
- So U$_T^{(k)}$ for $2\le k\le m-1$, with [KU] Lemma H$_1$, gives speed $|J|\asymp L^m$.
- The case $k=m$ (box counts of $F$ itself) is not needed. The constructor correctly says it would be needed for Theorem A at speed $L^m$.

**Lemma U$_T^{(k)}$ (line 305).** Stated as open, and the statement is exactly the input that B$^+$ uses (charts with $R=\sqrt m$ and pairwise separation $D$).

## 8. Literature

**I agree with the constructor: NEW AS FAR AS WE CAN TELL,** for both theorems, every $m\ge2$ and both cutoffs.

**Searches.** Nine queries with the web search tool, 06:38:59–06:40:02 PT, on these topics:
- exponential concentration and large deviations of nodal component counts for random trigonometric polynomials on the torus;
- concentration for band-limited and Laplace-eigenfunction ensembles;
- Nazarov–Sodin's open question and the obstruction from small components;
- McA26;
- many components of multivariate trigonometric polynomials, and upper tails;
- upper tails of Betti numbers, and rarefaction;
- arXiv results from 2025–2026.

**Distinct hits.**

| Hit | What it covers |
|---|---|
| Rozenshein, arXiv:1604.00638 | arithmetic random waves on $\mathbb T^d$ (eigenfunctions) |
| Priya, arXiv:2012.10302 | Gaussian Laplace eigenfunctions |
| Nazarov–Sodin, arXiv:0706.2409 | spherical harmonics |
| NS20, J. Math. Phys. 61 (2020) 123302 | fluctuations (variance lower bound) |
| NS16, arXiv:1507.02017 | the mean; the open question |
| Nguyen–Zeitouni, arXiv:1912.12051 | real roots, $m=1$ |
| McAuley, arXiv:2601.04002 | stationary fields on $\mathbb R^d$ |
| arXiv:2406.09659 | giant component of excursion sets of spherical ensembles (non-zero levels, volume of the giant) |
| Gayet–Welschinger, arXiv:1406.0934 | expected Betti numbers |
| Gayet–Welschinger, arXiv:1005.3228 | rarefaction of near-maximal counts |
| arXiv:2501.10226 | cumulants of zeros and critical points (local functionals) |
| arXiv:1902.08424 | random lemniscates, expected count |
| arXiv:1610.05360 | nodal length of bivariate trigonometric polynomials |
| ALEA 21, article 21-60 | moderate deviations for the nodal length of arithmetic random waves |
| Sodin's lecture notes on random nodal portraits | survey |

None gives an exponential or stretched-exponential upper tail for the nodal component count of the cube or ball trigonometric ensemble on $\mathbb T^m$, $m\ge2$.

**Spot checks of the constructor's §13.**
- The NS16 §1.6.3 quotation is verbatim (TeX lines 873–880).
- McA26's "concentration bounds" are of Chebyshev type (it applies Chebyshev along $R_n=e^{n^2}$), not exponential, and McA26 treats stationary fields on $\mathbb R^d$ only.
- NZ24 is the case $m=1$.
- The search tool's prose summaries contained wrong author attributions, so only the linked papers were used.
- I did not re-check the constructor's query 7 hit arXiv:2611.33436 (nodal length); nothing rests on it.

## 9. Proposed sheet text (§14, lines 339–387)

The text is accurate, with two fixes.
- **W1.** In the last sentence of the item, write "there is no bound … with $C$ independent of $L$".
  - For each fixed $L$, a bound with $C=C(L)$ holds trivially. After algebraization, $Z(u)$ for $u\not\equiv0$ is a real algebraic set of degree $O_m(L)$, so Milnor's bound limits its number of components, and the right side is $\ge C$.
  - Remark 6.2 uses $n\le L\to\infty$, i.e. $C$ independent of $L$.
- **W2.** The summary paragraph of the sheet (problem.tex lines 57–58, "… while the upper tail at the natural speed $n^{m/2}$ and both tails for the trigonometric ensemble remain open") must be edited together with "Still open"; §14 proposes no text for it.
  - Suggested: "… and for the trigonometric ensembles on $\mathbb T^m$, $m\ge2$, the upper tail holds at speed $L$, with components of diameter at least $\delta/L$ at speed $L^{m/(m-1)}$ (new as far as we can tell), while their lower tail and the upper tail of $N(f_L)$ at the natural speed $L^m$ remain open".
  - The coordinator should reconcile this text and the "Still open" replacement with the parallel lower-tail target.
- **The displayed bound.** With F1(a) the plain $\P$ in the display is correct. With F1(b), add "(outer probability for $N^{\ge\delta}$)".
- **Optional.** After `\cite[Theorem~3]{NS16}` add "(its hypotheses hold for both cutoffs)", since NS16 §2.1 treats the cube only.
- **Cross-references, checked.**
  - "fails as in (7)" points to the Bargmann–Fock shortcut item.
  - Items (5), (6), (9), (10) in "Credit" are the right mechanisms.
  - The keys NS16, NS09, Roz, Pri26, NZ24 and ANW25 exist in the sheet's bibliography.

## 10. Fixes

**Required (minor).**
- **F1.** Theorem B (lines 252, 286): add the measurability argument of §5(a) and drop "outer probability", or add the transfer of §5(b).
- **W1.** Sheet text: add "with $C$ independent of $L$".
- **W2.** Sheet summary, problem.tex lines 57–58: update it together with "Still open".

**Cosmetic.**
- **C1.** Line 63: tameness is NS16 §1.2.6, not §1.2.7, and the seminorm is defined in §1.2.3.
- **C2.** Line 163: $|U_e|=(4\pi)^m$, so "$=16^me^{4m}n$" should read "$\le16^me^{4m}n$".
- **C3.** Line 172: [KL] 8.4 is stated for open $U$ with compact closure and target $\mathbb S^m$. The same topological proof covers a compact convex $E$ in a coordinate subtorus. Say "by the proof of [KL] 8.4", or cite [KL] 9.2(a).
- **C4.** Line 394: `code_A` check 3 uses $\varepsilon=(2+\sqrt5)^{-n}$ and $L=60$, whereas Remark 6.2 uses $\varepsilon=5^{-n}$. Check (D) of `code_audit_A` covers the text's version.

## Confirmation of version 2 (2026-12-21, 07:19 PT)

**Verdict: CONFIRMED.** Version 2 applies F1, C1, C2, C3 and W1 as specified above, and nothing else mathematical changed. The verdict on version 2 is VALID; the fixes required of the constructor file are done.

**What was compared.** `constructor_A.md` version 2 (md5 `c4e5490c9cda1ac1d7b7d01d7187016c`, 424 lines) against version 1 at commit `9dea9766` (md5 `9e7f096c1b7b7ed44d0a7a322c587e97`, 409 lines). The comparison used `git diff 9dea9766` and a word-level diff, read-only. The diff has 21 insertions and 6 deletions: the 6 modified lines below, plus 15 new lines (the measurability paragraph and the changelog).

**The fixes, as applied.**
- **C1 (line 63).** It now reads "§1.2.6" for tameness, "*Controllability* (NS16 §1.2.5)" and "With the seminorm of NS16 §1.2.3". The rest of the line is unchanged.
- **C2 (line 163).** It now reads "$\le16^me^{4m}n$ by (Q1), since $|U_e|=(4\pi)^m$". Nothing else changed.
- **C3 (line 172).** It now reads "by the proof of [KL] 8.4". Nothing else changed.
- **F1.** This is fix (a) of §5, the preferred option.
  - Theorem B ($m=2$, line 252) now says $\mathbb P$ is the ordinary probability, since $N^{\ge\delta}(f_L)$ is measurable.
  - Theorem B ($m\ge3$, line 292) drops "(outer probability)" and refers to §10.
  - The new paragraph "Measurability of $N^{\ge\delta}$ (every $m\ge2$)" (lines 254–258) is the argument of §5(a). It defines $\mathcal V$, γ and $\mathcal R$. $\mathcal R$ is open, since $\min_{\mathbb T^m}(|u|+|\nabla u|)$ is continuous on $\mathcal V$, and γ-null outside by Lemma B. Near $u\in\mathcal R$ the zero set is a normal graph, so components are in bijection, Hausdorff-close, with converging diameters. This gives upper semicontinuity, then Borel measurability on $\mathcal R$, then measurability for the completion of γ.
  - The paragraph works on $\mathbb T^m$, so the threshold is diameter $\delta/L$, which is the scaled form of diameter $\delta$ on $\mathbb T_L$ by (1.4). Its last bullet adds the coupling step: $F(L\,\cdot)$ is a random element of $\mathcal V$ with law γ (Lemma S(c)), so the bound proved for $F$ is the bound for $f_L$. Both points are correct.
  - The only remaining mentions of [CB] (B11) are in the source list (line 32) and the measurability remark for Theorem A (line 193). Neither concerns Theorem B.
- **W1 (§14).** The per-cell sentence now reads "with $C$ independent of $L$". The rest of the sheet text is unchanged.

**Not applied, as stated in the changelog.**
- **W2** concerns the sheet, not this file. The sheet's summary paragraph (problem.tex line 57) now covers the trigonometric ensembles, and item (14) carries W1 (line 275).
- **C4** concerns `code_A` only and is cosmetic.

**Changelog.** The "Changelog" section added at the end of version 2 describes the changes accurately.
