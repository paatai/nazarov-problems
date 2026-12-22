Curated by Paata Ivanisvili

# Hostile audit A4: bounded density, continuity in $L^1((1+|v|^2)dv)$, convergence and entropy of the hard-sphere shock profile (N183)

Audited: `constructor_A4.md` (md5 7f2f00c56f6e506a2bceca98f9e74e59) completely, against `constructor_A2.md` (md5 c901abeb73a17991e7e731b71d69dcaa), which I audited before (`audit_hostile_A2.md`: Theorem 5 VALID). Also read: `blind_statements_A4.md`, `MAIN_READY_4.txt`.
Started 22 December 2026, 05:39 PT. First version: 05:55 PT. Final: 05:58 PT. No other `blind_*` file, no report of another auditor of this target and no file of `boltzmann-shock-profiles-2` was opened.

## 1. Verdict

**Theorem 6: VALID.** I read the proof line by line, checked every quotation from A2 in the text of A2, and re-derived every estimate. I found no gap and no false statement in Sections 1–3. No mathematical fix is needed. **Theorems 5 and 6 together give a positive answer to entry 378 of "AIM — Open Applied Problems" exactly as it is stated there** (hard spheres, every Mach number larger than $1$).
One *remark* (Section 4, item 2) is misleading and must be changed (W2 below). It is not used in any proof.

| Claim | Verdict |
|---|---|
| Lemma 1 (density in measure; fast particles everywhere) | VALID |
| Lemma 2 (absorption) | VALID |
| Lemma 3 (first moment) | VALID |
| Lemma 4 (bounded density) | VALID |
| Lemma 5 (slow particles, tails, Lipschitz bound) | VALID |
| Theorem 6(a), (b), (c) | VALID |
| Theorem 6(d): entropy, collision terms, equation in the sense of distributions | VALID |
| Comparison with entry 378 | right; the quotation is not literal (W1) |
| Section 4, Remark 2 (decay results) | must be corrected (W2) |

**Novelty:** as for Theorem 5, new as far as I can tell (Section 6). **Dependence:** Theorem 6 uses A2 ((3.4), (3.7), (3.8), Lemmas 4.1, 5.1, 6.6, Propositions 6.3, 7.1, Section 8), nothing else. It is proved for limits of the truncated profiles of A2; the finiteness of the suprema for fixed $n$ is needed, so the proof does not apply directly to an arbitrary mild solution.

## 2. The points of attack

### 2.1. Compactness input (Lemma 1)
- *(i)* The negation gives, for one fixed $\epsilon$, $K_k\to\infty$, $n_k$, $s_k$; $\rho_n\le n^2P$ forces $n_k\to\infty$; Step 2(i) of A2, Proposition 6.3, for the translated orbits is contradicted. $n_1$ does not depend on $\epsilon$. No circularity: Proposition 6.3 for type I uses only Lemmas 4.1, 5.1 and $\int D_n\le H$, no bound of $\rho$.
- *(ii)* This is a statement at a *single* position, and the limit is controlled there: the vague limit $f(s,dv)$ on $\{\xi\ne0\}$ exists for every $s$ (Helly), and $s\mapsto\int\psi f(s,dv)$ is continuous (this is Step 5 of A2, 6.3, not Step 1). $O$ is open and relatively compact in $\{\xi\ne0\}$, so $f(0,O)\le\liminf=0$. On the other side $\int\psi f(0,dv)\ge e^{-C}\int\psi f(s,v)dv>0$ for almost every $s\in(-1,0)$, by the mild form, $\alpha\le C$ on $O$ and Lemma 6.6. Right. For bounded $n_k$ the positive lower bound of a regular orbit is used. Right.

### 2.2. Boundedness of $\rho$ (Lemmas 2–4)
- *Lemma 2.* For half of the azimuths of $v_*$ one has $|\mathsf g|\ge|v_{*\perp}|\ge1$, and there $p_n\ge\frac12d(v_*)-\frac4n\ge\frac14$. So $\rho\alpha\ge\frac12\cdot\frac14\int_Of$. It holds for *all* $v\in V_n$, also near $|v|=n$ and for $v$ near $0$. In (ii) $|\xi|\ge\frac1n$ turns the error $\frac4n$ into $0.04|v|$. Right.
- *Lemma 3, Step 1.* I recomputed $\beta_1$: the three ranges of $t$ give $\frac1c(1+\frac1e\log\frac r{|x|}+\frac1e)$, so $\int\beta_1\le\frac{6r}c$; with two signs and $\iint f\hat f_*\sqrt S\le2m_1$ the coefficient is $\frac{24r}{c}=60r=\frac12$. $\mathsf m<\infty$ for fixed $n$, so it may be absorbed. The term with $\kappa_n$ costs $n^{-8}P\log n$. Right.
- *Lemma 3, Step 2.* $\mathsf j'=\int\operatorname{sgn}(\xi)(g-\alpha f)$, and $\int(g+\alpha f)=2\int\alpha f\le4m_1+2\kappa_n\rho$. The Lipschitz constant is at most $CW$ with an *absolute* $C$ (from Step 1), so $\mathsf j\ge\frac14W$ on an interval of absolute length $h$. Cauchy–Schwarz with $\int\xi^2f=P$ gives $\rho\ge W^2/16P$ there, and Lemma 1(i) with $\epsilon=\frac h2$ bounds $W$. Right. This is the new idea of the report, and it is correct: a large one-sided flux cannot be a thin spike in $s$.
- *Lemma 4, (1).* $x$-length $2\delta$ and $s$-length $>\epsilon$ contradict $|\{\rho>K(\frac\epsilon2)\}|\le\frac\epsilon2$. Right.
- *Lemma 4, (2).* The marginal of $|\mathsf g|d\bar\sigma$ in $\xi'$ is the indicator of $\{|\xi'-\mathsf c_1|\le\frac12|\mathsf g|\}$, and this interval lies in $\{|\xi'|\le\sqrt S\}$. Right.
- *Lemma 4, (3).* $k_N(y)=N\big(E_1(z)+\frac{1-e^{-z}}z\big)$, $z=c_1Ny$. I recomputed the integral over $z\le\epsilon_1$ and the bound for $z\ge\epsilon_1$; the order of the choices $\epsilon_1(J)$, $\delta(J)$, $r(J)\le1$, $n\ge n_1(J)$ is right, and none of them depends on $N$ or $n$. This is the critical point: the inequality is scaling invariant for spikes (height $K$, width $\sim1/K$), so without (1) it would give nothing. A numerical test with rectangular spikes shows this: such a spike can maintain itself only if its mass is at least a constant ($0.117$ for $C_1=c_1=1$) that does not depend on its height. (1) excludes such masses at small $x$-scales. Right.

### 2.3. Behaviour near $\xi=0$ (Lemma 5(i), (iii))
$\int_{|\xi|<r}f\,dv\le Cr$ comes from the emission bound per unit of $\xi$ and $\int_0^\infty\frac1{|\xi|}e^{-c_1y/|\xi|}dy=\frac1{c_1}$. The term with $\kappa_n$ is harmless because the left side is $0$ for $r\le\frac1n$. So no mass collects on $\{\xi=0\}$ at *any* position. (iii) follows from $\int(g+\alpha f)\le C_J$. Right.

### 2.4. Tails (Lemma 5(ii))
If $|v'|>B$, then $S>B^2$, and $S\,\mathbf 1\{S>B^2\}\le2|v|^2\mathbf 1\{|v|>\frac B{\sqrt2}\}+2|v_*|^2\mathbf 1\{|v_*|>\frac B{\sqrt2}\}$. The constants $\frac{10r}{0.4}\cdot2\cdot4=200r=\frac12$ are right. For $|\xi|\ge r|v|$ the comparison $f(s,v)\le e^{3/r}f(s\pm t,v)$ and A2, Lemma 5.1, give $C_JB^{-3/2}$. The induction closes because $\frac12\cdot2^{3/4}<1$; for $B<\sqrt2B_J$ one starts with $e_B\le C_0P$. Right.

### 2.5. Continuity in $x$ and convergence (Section 3)
Tightness in $\{\xi\ne0\}$ at every $s$ plus vague convergence for every $s$ gives narrow convergence for every $s$; the four bounds (3.1) pass to the limit (open sets, lower semicontinuity, duality with $C_c(\{|\xi|>r\})$). The estimate of $\int(1+|v|^2)|f(s)-f(s')|$ is right. $L^1((1+|v|^2)dv)$ is closed in the space of measures with this norm, so $f(s,\cdot)$ has a density for every $s$. The argument is quantitative: with $r=B^{-7/2}$, $B=|s-s'|^{-1/7}$ it gives Hölder continuity with exponent $\frac3{14}$. (c): the exceptional null set of A2, 8.4, is removed by uniform continuity, and the tails are uniform. Right. No averaging lemma is needed.

### 2.6. Entropy and equation (Section 3(d))
- The set $\{f(x,\cdot)\}$ is relatively compact in $L^1$, because the map extends continuously to $[-\infty,\infty]$. So $\lambda,c_2,B_2$ exist. The Jacobians $\frac18(1\mp\sigma\cdot\frac{\mathsf g}{|\mathsf g|})$ and the injectivity ($|v_*-v|=|p|^2/(p\cdot\sigma)$ for $p=v'-v$) are right. The set $\mathcal G_{s,v}$ has measure at least $(1-\eta)c_2-\frac{4\pi}3\eta_0^3-\frac{16R_J}{\eta\Lambda_0}$, uniformly in $s,v$. On it $ff_*\ge2f'f'_*$, and the bound $4\rho D\ge\frac{\eta_0\lambda c_2}8\int_{\{f\ge\Lambda_1\}}f\log f$ is right (also where $f'f'_*=0$). The conversion to $x$ uses $\frac{j^2}P\le\rho\le R_J$. Right.
- *Distributions.* $\sup_x\int Q^\pm dv\le2R_J\int|v|f<\infty$. So one can also multiply the mild equation by $\Psi(\cdot,v)$, integrate by parts in $x$ for almost every $v$, and integrate in $v$ (Fubini); the cut-off $\chi_\epsilon$ is not even needed. Nothing is lost at $\xi=0$, because $f(x,\cdot)$ is a function and not only a measure. Right.

### 2.7. Entry 378
| Requirement of the entry | Where |
|---|---|
| hard spheres, $\int_{S^2}\lvert(v-v_*)\cdot\omega\rvert[\dots]d\omega$ | this is $2\pi$ times the kernel of A2 (checked); put $F(z,v)=f(2\pi z,v)$ |
| every $\mathcal M>1$, $\rho_-=T_-=1$, $u_-=\sqrt{5/3}\,\mathcal M$ | Theorem 5, all $u_-^2>\frac53T_-$ |
| $F\ge0$ | Theorem 5 ($f>0$ a.e.) |
| continuous in $z$ with values in $L^1((1+\lvert v\rvert^2)dv)$ | Theorem 6(b) |
| $F(z,\cdot)\to M_\pm$ in this space | Theorem 6(c) |
| locally finite entropy | Theorem 6(d); for the strongest reading see S1 |
| solution in the sense of distributions | Theorem 6(d) |

I looked at the entry again today: its status is still "open" (last check of its editors: 22 September 2026).

## 3. Comparison with Section 4 of my audit of A2

There I had proved (c1): for $0\le q<\frac72$ the set of $x\in[y,y+1]$ with $\int(1+|v|^q)|f-M_\pm|dv>\epsilon$ has measure tending to $0$; and (c2): $\int\xi^2|f(x,v)-M_\pm(v)|dv\to0$ for every $x\to\pm\infty$. Both are now contained in Theorem 6: by (c) and Lemma 5(ii) (dyadic sum) $f(x,\cdot)\to M_\pm$ in $L^1((1+|v|^q)dv)$ **for every** $q<\frac72$, without exceptional positions. (c1), (c2) need not be recorded. My own route to $\sup\rho<\infty$ (entropy production of dense layers) is not needed; the proof in A4 is shorter and better.

## 4. Corrections of wording

- **W1 (quotation).** The sentence in quotation marks in the status paragraph is the text of OP-00577 at clopen.solutions, which imports entry 378. The entry itself says: "Does there exist a nonnegative stationary planar profile $F(z,v)$ satisfying […] such that $F(z,\cdot)\to M_\pm$ in $L^1((1+|v|^2)\,dv)$ as $z\to\pm\infty$? Require continuity into this weighted space, locally finite entropy and a distributional solution of the profile equation." The conditions are the same. Quote one of the two with the right source.
- **W2 (Remark 2: decay results).** The remark says that convergence in $L^1((1+|v|^2)dv)$ is "the kind of a priori information that is assumed" by Pogan and Zumbrun, who need a Maxwellian-weighted $L^2$ space. The hypothesis there is $f-M_\pm\in H^1(\mathbb R_\pm;\mathbb H)$ (arXiv:1607.03028, Corollary 1.4); by Nazarov and Zumbrun (arXiv:2203.14862, Theorem 1.3) it is enough that $f-M_\pm$ is small in $L^\infty(\mathbb R_\pm;\mathbb H)$ for large $|x|$. Here $\mathbb H$ is a Hilbert space in which the linearized operator at the end state is self-adjoint, i.e. $L^2$ with the weight $M_\pm^{-1}$, up to a power of $\langle v\rangle$. This is not only stronger than (c): **at $-\infty$ it is false for strong shocks.** If $T_+>2T_-$, i.e. for Mach numbers larger than $\sqrt{(9+4\sqrt6)/5}=1.939$, then $\int f(x,v)^2M_-(v)^{-1}dv=\infty$ for *every* $x$ (supplement S2, also with any power of $\langle v\rangle$ as an additional factor; the mechanism is known in the theory of moment expansions: L. H. Holway, Phys. Fluids 7 (1964) 911; W. Weiss, Phys. Fluids 8 (1996), doi 10.1063/1.868947; Z. Cai, M. Torrilhon, arXiv:1909.06157). In particular the sentence in Section 4 of arXiv:2203.14862, that the tail of *any* small- or large-amplitude Boltzmann shock is $C^\infty$ and lies in the $H^1$ stable manifold, has to be read for tails with values in $\mathbb H$; the upstream tails of these strong shocks are not of this kind. So the sheet must not say that smoothness and exponential decay of the upstream tail follow from these theorems, and must not suggest that only a Gaussian bound is missing. The same correction applies to W3 of my audit of A2, where I called this question open for all Mach numbers. Proposed text: "The theorems on exponential decay and smoothing of Pogan–Zumbrun and Nazarov–Zumbrun are stated in $L^2$ with the weight $M_\pm^{-1}$. It is not known whether the profile converges to its end states in these spaces." After a second reader has checked S2, one may add: "Upstream it does not if $T_+>2T_-$ (Mach number larger than $1.939$): then the profile is not in $L^2(M_-^{-1}dv)$ at any position, and decay and smoothness of the upstream tail need another functional setting."
- **W3 (constants).** $R_J,C_J$ come from a compactness argument (Lemma 1). They are not explicit. To have constants that depend on $J$ and $H$ only, apply the argument of Lemma 1 to all regular orbits with $\int D_n\le H$ and not only to the chosen $f_n$ (for fixed $n$ the lower bound is uniform by A2, 7.3).
- **W4 (small points in the text).** Lemma 1(ii): the continuity in $s$ is Step 5 of A2, 6.3. Lemma 4: say that $r\le1$ is chosen (used in the last term).
- **W5 (status).** "Conditional on A2" can be removed when both audits of A2 are positive; mine is.

## 5. Accepted wording for the sheet

*Status line:* "solved for hard spheres (existence): for every Mach number $\mathcal M>1$ the Boltzmann equation of hard spheres has a shock profile. Open: other collision kernels, and the finer structure (smoothness, rate of convergence, uniqueness, monotonicity, stability)."

*Theorem (5 and 6 together):* "Let $M_-,M_+$ be Maxwellians that satisfy the jump conditions, $u_->0$, $u_-^2>\frac53T_-$ (any Mach number larger than $1$). Then $\xi\partial_xf=Q(f,f)$ for hard spheres has a solution $f$ on $\mathbb R\times\mathbb R^3$, $f>0$ almost everywhere, such that $x\mapsto f(x,\cdot)$ is uniformly continuous with values in $L^1((1+|v|^2)dv)$ and $f(x,\cdot)\to M_\pm$ in this space as $x\to\pm\infty$. The fluxes $\int\xi(1,\xi,|v|^2)f\,dv$ are constant, the density is bounded, $\int|v|^2f\,dv\le C_0P$ with an absolute constant $C_0$, the total entropy production is finite, and $\int_{x_1}^{x_2}\!\int f|\log f|\,dvdx<\infty$ for all $x_1<x_2$. The equation holds in the mild sense and in the sense of distributions on $\mathbb R\times\mathbb R^3$." — "This is the question in the form of entry 378 of the list *AIM — Open Applied Problems* (OP-00577)."

## 6. Novelty

Searches of today (arXiv listings by date for shock profiles, kinetic shocks and the stationary Boltzmann equation; web; the entry itself) show existence only for small amplitude, most recently arXiv:2608.23056 (binary mixtures, cut-off potentials, "small-amplitude") and arXiv:2411.00971, 2402.01581. arXiv:2605.24392 (hydrodynamic limit) is for "sufficiently small wave strength". I found no existence result for strong shocks and no regularity result of the type of Theorem 6 for $L^1$ solutions of this kind.

## 7. Supplements (mine; not part of Theorem 6, not used in the verdict, not audited by anybody else)

Notation: $\langle v\rangle=(1+|v|^2)^{1/2}$, $\mathsf g=v-v_*$, $\theta$ = angle between $\sigma$ and $\mathsf g$; $C,c>0$ do not depend on $x$ and $L$.

**S1.** *The profile $f$ of Theorem 6 is bounded: $f(x,v)\le C\langle v\rangle^{-6/5}$ for every $x$ and almost every $v$. For $1\le q<\infty$, $0\le m<\frac72$: $\sup_x\int\langle v\rangle^mf(x,v)^qdv<\infty$. So $\sup_x\int f|\log f|\,dv<\infty$; $x\mapsto f(x,\cdot)$ is continuous in $L^q(\mathbb R^3)$ with limits $M_\pm$, and $x\mapsto\int f\log f\,dv$ is bounded and continuous.* (So "locally finite entropy" holds also if it is required at every position.)

*Proof.* We know: (F1) $\sup_x\int\langle v\rangle^mf\,dv<\infty$ for $m<\frac72$; (F2) $\{f(x,\cdot)\}$ is relatively compact in $L^1(\langle v\rangle^2dv)$, hence $\omega(K)=\sup_x\int_{\{f>K\}}\langle v\rangle f\,dv\to0$ as $K\to\infty$; (F3) $c_3\langle v\rangle\le\nu(x,v)\le C\langle v\rangle$ (compactness and $\int f\ge\frac{j^2}P$).
*Bilinear bound.* Let $1<p<\infty$, $\theta_0\le\frac\pi2$, $h,k,\psi\ge0$ and $I=\iint h(v)k(v_*)|\mathsf g|\int\psi(v')d\bar\sigma\,dvdv_*$. Then
$$I_{\theta\le\theta_0}\le C\theta_0^2\,\|\langle v\rangle k\|_1\|\langle v\rangle^{1/p}h\|_p\|\langle v\rangle^{1/p'}\psi\|_{p'},\qquad I_{\theta\ge\theta_0}\le C(\theta_0)\,\|\langle v\rangle h\|_1\|\langle v\rangle^{1/p}k\|_p\|\langle v\rangle^{1/p'}\psi\|_{p'} .$$
Indeed $|v'-v_*|=|\mathsf g|\cos\frac\theta2$ and $|v'-v|=|\mathsf g|\sin\frac\theta2$. If $\theta\le\frac\pi2$, then $|\mathsf g|=|\mathsf g|^{1/p}|\mathsf g|^{1/p'}\le C\langle v_*\rangle\langle v\rangle^{1/p}\langle v'\rangle^{1/p'}$, and for fixed $v_*,\theta$ the mean of $\psi(v')$ over the azimuth is an operator on $L^{p'}(dv)$ of norm at most $(\cos\frac\theta2)^{-3/p'}\le C$ (as in A2, 7.1(b)). If $\theta\ge\theta_0$, exchange the roles of $v$ and $v_*$; the norm is $(\sin\frac\theta2)^{-3/p'}$.
*Step 1.* Let $f_L=\min(f,L)$, $\Phi_L(z)=\int_0^z\min(t,L)^{p-1}dt$, $Y_L(x)=\int\langle v\rangle ff_L^{p-1}dv\le CL^{p-1}$. *Claim: for $\epsilon>0$ there are $L_0,C_\epsilon$ with $\int f_L^{p-1}Q^+(f,f)dv\le\epsilon Y_L(x)+C_\epsilon$ for $L\ge L_0$ and all $x$.* (α) Let $e=(f-L)_+$. By symmetry $\int f_L^{p-1}(Q^+(f,f)-Q^+(f_L,f_L))\le2\iint e(v)f(v_*)|\mathsf g|\int f_L^{p-1}(v')d\bar\sigma$. For $\delta>0$, $f_L^{p-1}\le L^{p-1}(\delta^{p-1}+\mathbf 1_E)$ with $E=\{f>\delta L\}$, $|E|\le\frac{R_J}{\delta L}$, and $\iint f(v_*)|\mathsf g|\mathbf 1_E(v')d\bar\sigma dv_*\le o(1)\langle v\rangle$ uniformly in $x,v$ as $L\to\infty$ (F2 and the Jacobian argument of A4, 3(d)). As $L^{p-1}\int\langle v\rangle e\le Y_L$, this part is at most $\frac\epsilon2Y_L$. (β) Let $K\le L$, $b=f_L-f_K$. Then $\int f_L^{p-1}Q^+(f_L,f_L)\le\int f_L^{p-1}Q^+(f_K,f_K)+2\int f_L^{p-1}Q^+(b,f_L)$. By the bilinear bound with $h=b$, $k=f_L$, $\psi=f_L^{p-1}$ the last term is at most $(C\theta_0^2+C(\theta_0)\omega(K))\int\langle v\rangle f_L^p$; choose $\theta_0$, then $K$. The first term is at most $C(K)\big(\int\langle v\rangle f_L^p\big)^{1/p'}$. This proves the claim.
*Step 2.* $\Psi_L=\int\xi\Phi_L(f)dv$ is bounded, $|\Psi_L|\le Y_L$, and $\Psi_L'=\int f_L^{p-1}(Q^+-\nu f)dv\le-\frac{c_3}2Y_L+C$. As in A2, Lemma 5.1: $|\Psi_L|\le C$, $\int_y^{y+1}Y_Ldx\le C$. The functions $\int_{\{\pm\xi>0\}}|\xi|\Phi_L(f)dv$ have derivatives of modulus at most $CY_L+C$ and means at most $C$ over unit intervals, so they are bounded. $L\to\infty$: $\sup_x\int|\xi|f^pdv\le C_p$ for every $p<\infty$. On $A_k=\{2^k\le\langle v\rangle<2^{k+1}\}$ Hölder's inequality with $p>2q_1$ gives $\int_{A_k}f^{q_1}\le C2^{3k}$ (since $\int_{A_k}|\xi|^{-q_1/(p-q_1)}dv\le C2^{3k}$), and interpolation with (F1), $q_1$ large, gives $\sup_x\int\langle v\rangle^mf^qdv<\infty$.
*Step 3.* With $p=v'-v\perp q=v_*'-v$: $Q^+(f,f)(v)=\frac1\pi\int\frac{f(v+p)}{|p|}\int_{q\perp p}f(v+q)\,dq\,dp$, the measure is symmetric in $(p,q)$, and $|v+p|^2+|v+q|^2\ge|v|^2$. Let $w(z)=(1+|z|)^{2+\delta}$. By symmetry we may assume $|v+p|\ge\frac{|v|}{\sqrt2}$ (factor $2$), and by Cauchy–Schwarz with the weights $w(p)/w(q)$ and $w(q)/w(p)$
$$Q^+(f,f)(v)\le C_\delta\Big(\int_{|z|\ge|v|/\sqrt2}\frac{f(z)^2w(z-v)}{|z-v|}dz\Big)^{1/2}\Big(\int\frac{f(z)^2w(z-v)}{|z-v|}dz\Big)^{1/2}\le C\big(\langle v\rangle^{-3/2}\langle v\rangle^{1+\delta}\big)^{1/2}$$
by Step 2 with $m=3$, $q=2,4$. Since $f(x,v)\le\sup_{x'}Q^+(f,f)(x',v)/\inf_{x'}\nu(x',v)$ (mild form on a half-line), $f\le C\langle v\rangle^{-5/4+\delta/2}$; take $\delta=\frac1{10}$. The other statements follow from Theorem 6(b), (c), the bound of $f$, (F1) and $f\log^-f\le|v|^2f+Ce^{-|v|^2/2}$. $\square$

**S2.** *Let $T_+>2T_-$. Let $f\ge0$ be a mild solution of $\xi\partial_xf=Q(f,f)$ for hard spheres with $\sup_x\int\langle v\rangle f\,dv<\infty$ and $f(x,\cdot)\to M_+$ in $L^1(\langle v\rangle dv)$ as $x\to+\infty$. Then $\int f(x,v)^2M_-(v)^{-1}dv=\infty$ for every $x\in\mathbb R$.*

*Proof.* $\nu(x,v)\le C\langle v\rangle$. Let $w=v-u_+e_1$, $\nu_+=\nu(M_+)$.
*(A) For every $R$ there is $X$ with $f(x,v)\ge\frac12M_+(v)$ for $x\ge X$, $|w|\le R$.* Let $h_x=\min(f(x,\cdot),M_+)=M_+(1-e_x)$, $0\le e_x\le1$; then $\int M_+e_xdv\to0$. $Q^+(f,f)\ge Q^+(h_x,h_x)\ge Q^+(M_+,M_+)-2M_+(v)\iint|\mathsf g|M_+(v_*)e_x(v_*')d\bar\sigma dv_*$, and the last integral tends to $0$ uniformly for $|w|\le R$, because $e_x\to0$ in $L^1_{loc}$ and $v_*\mapsto v_*'$ has the Jacobian $\frac18(1+\sigma\cdot\frac{\mathsf g}{|\mathsf g|})$. Also $\nu(x,v)/\nu_+(v)\to1$ uniformly in $v$. Insert this in Duhamel's formula on an interval of length $t_0$; $\nu_+(v)/|\xi|\ge c$, so $t_0$ can be chosen independently of $v$.
*(B) For every $T'<T_+$ there are $X',c'>0$ with $f(x,v)\ge c'e^{-|v|^2/2T'}$ for $x\ge X'$ and almost every $v$.* If $f\ge aM_+$ for $x\ge X$, $|w|\le r$, and $|w|^2\le2(1-\delta)r^2-1$, then for $|w_*|\le1$ both $|w'|,|w_*'|\le r$ with $\sigma$-probability at least $\delta$. So $Q^+(f,f)\ge c\,\delta a^2\langle v\rangle M_+(v)$, and by Duhamel's formula on an interval of length $t\le1$: $f\ge c\,\delta ta^2M_+(v)$ for $x\ge X+t$ (note $\langle v\rangle\ge|\xi|$). Iterate with $\delta_n=2^{-n-2}$, $t_n=2^{-n-1}$, $r_0=R$, $a_0=\frac12$: $r_n^2\ge\frac14 2^nR^2$, $\log\frac1{a_n}\le2^nC_1$ with $C_1$ independent of $R$, and the positions stay below $X+1$. So $f\ge\frac12M_+(v)e^{-8C_1|w|^2/R^2}$ for $x\ge X+1$. Take $R$ large.
*(C)* Let $T'\in(2T_-,T_+)$. For $x\ge X'$ the claim follows from (B). Let $x<X'$. For $\xi\le-\frac12|v|$, $|v|\ge1$ the mild equation gives $f(x,v)\ge f(X',v)\exp\big(-\frac1{|\xi|}\int_x^{X'}\nu\big)\ge e^{-C|X'-x|}c'e^{-|v|^2/2T'}$. Since $\frac1{T'}<\frac1{2T_-}$, $\int f^2M_-^{-1}dv=\infty$ over this cone. $\square$

For $T_+=\frac{(5\mathcal M^2-1)(\mathcal M^2+3)}{16\mathcal M^2}T_-$ the condition $T_+>2T_-$ is $\mathcal M>\sqrt{(9+4\sqrt6)/5}\approx1.939$, the number in arXiv:1909.06157, (27). S2 does not contradict the theorems of Pogan–Zumbrun and Nazarov–Zumbrun; it says that their hypothesis is not satisfied upstream for these shocks.

## 8. Numerical evidence (`code_audit_A4/`)

- `check_A4.py`: $\int\beta_1\le0.46\cdot\frac{6r}c$; the three bounds for $k_N$ (largest quotients $1.000$, $0.906$, $0.606$); the interval of $\xi'$ in $\{|\xi'|\le\sqrt S\}$; Lemma 2(i) ($1.09\ge0.125$); the Jacobians and the inversion formula; the factor $2\pi$ between the two forms of the kernel; the critical mass of a spike.
- `check_supplement.py`: $Q^+(M,M)=\nu M$ through the formula of S1, Step 3, to 8 digits; the geometric facts of S1 and S2; the Mach number $1.938967$.
- `check_supplement.py` also tests step (B) of S2: the gain of the truncated Maxwellian is at least $0.4\,\delta\langle v\rangle M$, and the exponent $\log\frac1{a_n}\cdot R^2/r_n^2$ stays bounded independently of $n$ and $R$.
- `check_tail_upstream.py`: a solvable linear model (relaxation to $M_-$ for $x<0$ and to $M_+$ for $x>0$ with the rate $1+|v|$, Mach 3) that shows the effect of S2: $f\to M_-$ exponentially in $L^1$, but $f/M_-^{1/2}\to\infty$ as $\xi\to-\infty$ at every $x$.
- `dsmc_A4.py`: particle simulation of the shocks with Mach numbers 2 and 8. $\max\rho=1.02\rho_+$ and $1.03\rho_+$; $\sup_x\int_{|\xi|<ra}f\,dv/(r\rho_+)$ is between $1.2$ and $1.7$ for $r=0.05,\dots,0.4$ (Theorem 6(a): bounded as $r\to0$); the weighted $L^1$ distance of the $\xi$-marginals at distance $h$ is about proportional to $h$ for $h\le0.8$; at the ends of the interval it is at most $0.04\rho_+$ from $M_\pm$. Evidence only.
