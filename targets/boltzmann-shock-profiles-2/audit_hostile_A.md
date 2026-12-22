Curated by Paata Ivanisvili

# Hostile audit A (second folder): hard-sphere shock profiles at every Mach number, moments, Gaussian tails, strong limits (N183)

Audited: `constructor_A.md` (md5 6b3b9005842b86e9eec846691e6308a6) completely, Sections 1–11. For the comparison: Theorems 1 and 2 of `paper/boltzmann-shock-profiles/main.tex` (draft 1, md5 eaa968fa52acedb366a12fa7c5580f9f) and `../boltzmann-shock-profiles/constructor_A5.md`.
Started 22 December 2026, 06:59 PT. First version: 07:08 PT. Final: 07:09 PT. No `blind_*` file of this folder and no report of another auditor of this folder was opened. (I audited parts A3 and A5 of the first folder before; the present proof is independent of A3, and I checked it from the beginning.)

## 1. Verdict

| Statement | Verdict |
|---|---|
| **Theorem 5** (existence at every Mach number, (a)–(c)) | **VALID** |
| **Theorem 6** ((d) all moments, (e) mass and $\rho\log\rho$, (f) lower bound of the third moment) | **VALID** |
| **Theorem 7** ((g) Gaussian tails, (h) bounded density, marginal and collision frequency, (i) continuity and strong limits, (j) local entropy) | **VALID** |
| **Lemma S** (weak limits of symmetric measures) | **VALID** |
| Proposition 4.1 (finite systems) | VALID |

I re-derived every estimate and found no gap and no false statement. One sentence should be added to a remark (F1, Section 5); no proof needs a fix.

**Is it exactly what A5 needs?** Yes. Theorem 7(g), (h), (i) are (b), (a), (c) of Theorem 2 of the draft, with the same dependence of the constants, and together with Theorem 5(a) they give (1.1) and (1.2) of A5 (Section 4). So Theorem 8 of `constructor_A5.md` (with the fix F1 of `audit_hostile_A5.md`) no longer depends on an unaudited statement; its remark on the space $L^2(M_-^{-1}dv)$ quotes Proposition 11.1 of the draft, which is not needed for the proof. The blind reconstruction of Theorems 6 and 7 is a separate check.

**Novelty:** as for the first proof, new as far as I can tell; Theorem 7(g) is not contained in the first proof (Section 6).

## 2. The points of attack

### 2.1. Collisions and lattice (Sections 2, 3)
- *(2.1)–(2.7).* Recomputed. The constant in (2.6) does not depend on $s$, because $z^s\le\mathcal E^{(s-2)/2}z^2$; this is used in 9.1. Numerically the quotient in (2.6) is at most $0.92$ for $\tau$ from $10^{-4}$ to $40$.
- *Lemma 3.1, (3.1).* $dv\,dv_*=\frac1{16}dZ\,dw\cdot$(angles), so the involution $(v,v_*,\sigma)\mapsto(v',v_*',(v-v_*)/g)$ gives the symmetry for almost every $Z$, and continuity in $Z$ for every $Z$. The cells $i-j+\square$, $i+j=Z$, have side $2\epsilon$ and tile the plane. Lines are not charged, so the half-open cells do no harm. All conservation laws are linear in $(\xi,|v|^2)$, hence exact on the lattice. Right.
- *(3.3).* The case $\mathcal E/2>N^2-1$ is trivial as stated. No violation in random tests (6000 draws for each of $n=10^2,10^3,10^4$, invalid pairs skipped), many of them near the cut-off or near the hole.
- *Lemma 3.2.* (ii): the separation argument uses the sign of $\xi_i$ through $b\cdot J$ correctly. (v): the projection $\Pi$ is the derivative of $M[\cdot]$ in the scalar product $\sum Y_iY_i'/M_i$, and the derivative of $\beta$ does not contribute at a Maxwellian. Right.

### 2.2. Finite systems (Section 4)
Same argument as Theorem 2 of the first report, here with two rest points. I checked again: the exit set, the retraction from the point $y_i=g_i/\xi_i$, closedness of $A_\pm$ if there is no orbit from $M_-$ to $M_+$ (a limit orbit would leave $M_b$ and end in the other rest point with smaller $h$, which forces $b=-$), and the nonzero local homology at the hyperbolic rest point. Right.

### 2.3. Hot states (Lemmas 5.1, 5.2)
- *Lemma 5.1.* In the scaling $\xi=Nx$, $e=N^2y$ the lemma says that the densities $e^{A_1x+A_2y}$ on $\{x^2\le y\le1\}$ with mean of $x$ near $0$ and mean of $y$ at least $c_h$ have a bounded marginal in $x$ and are not concentrated at $x=0$; this is plausible by compactness, and the proof is elementary. All four steps are shifts of the finite set $\mathsf V$ that change the weight $e^{\alpha_1\xi+\alpha_2e}$ in a controlled way. I checked that the shifted points lie in $\mathsf V$ ($(2N_1)^2=\frac14c_hN^2$), the multiplicity (at most $3\cdot2$ in (3)), and that $\alpha_2>0$ (negative temperature) is covered: (3) is then empty, and (1), (2), (4) do not use the sign of $\alpha_2$ except through (3). Right.
- *Lemma 5.2, (i).* $\mathsf p\ge2r[\frac78r-\frac{17}{16}(|\xi|+|\xi_*|)]$ for $r\ge256\eta$; for smaller $r$ one has $g\le512|\xi|$. In random tests $\sup(\frac{g^2}4-\mathsf p)/(\xi^2+\xi_*^2)=1.8$ for $n=10^2,10^3,10^4$, without growth in $n$.
- *Both particles near $N$.* Only pairs in $\mathsf F\times\mathsf F$ are not covered by (i); for $m_2\le2c_h\rho N^2$ they carry at most $\frac1{25}$ of $\rho m_2$. For hotter states the relaxation term with $(\rho m_2)^{1/2}$ takes over by Lemma 5.1. The two cases overlap correctly for $c_h\rho N^2\le m_2\le2c_h\rho N^2$. Right.

### 2.4. Energy and moments (Propositions 5.3–5.5)
- *Production of $|\xi|$.* The flux $\sum\xi_i|\xi_i|F_i$ is in $[-P,P]$ for every state; so (i) is immediate. This replaces the supremum argument of the first proof.
- *From the mean to the point.* (5.3): $\mathbf E g\ge|v_\perp|$ by Jensen for the angle; the hole costs $513\eta$ against $1100\eta$. (5.4) holds for *all* states in $\mathcal K$, also hot ones, by the column bound in Lemma 5.1. The kernel $K$ has a logarithmic singularity, so $L^1_{loc}\to L^2_{loc}\to L^\infty$ in two steps. No quantity has to be absorbed, and $C_0$ is absolute. Right.
- *Moments.* $\frac4{s+2}<1$ for $s>2$; the bad partners have mass at most $4A^2C_0P/|v|^2$, which is small against $\rho$ for $|v|\ge B(P/\rho)^{1/2}$; $P/\rho\le a^2$. The sign argument for $\Psi_s$ uses only that the orbit is bounded. $C_s$ depends on $s$ only. Right.
- *Proposition 5.5(ii).* Right; it is even simpler, because $\int_Y\frac P\rho dy=P|I|$ exactly.

### 2.5. Dense gas (Proposition 5.6)
First sum $\ge\frac3{16}\rho\ell$; second sum $\le8\lambda(m_2/\kappa_0^2)^2\le C\rho^{-1/2}$, because the outcome $|v_*'|\le2\lambda$ has $g\,\mathbf P\le8\lambda$. The exchange of the sums uses the exact symmetry of $\Gamma$. $L\sim\rho^{3/2}$. Right. This is the quantitative form of "fast particles in a cold dense gas produce entropy" and gives $\rho\in L\log L$ in $x$.

### 2.6. Rest points and compactness (Sections 6, 7)
- *Proposition 6.1.* No spurious rest points: a sequence of Maxwellians with unbounded parameters concentrates at a point of the axis, and then $E=P^2/j$. I recomputed $H_\infty$, $u_+=\frac54a-u_-$ and $\partial_uE=8j(u_*-u)$. Right.
- *Lemma S.* The proof is short and right: the marginals show $\mu\ll Q^+(\mu,\mu)$; $\mu$ does not charge the axis; for $V_\perp\ne0$ the pair $(\xi',|v'|^2)$ is an affine image of the projection of $\sigma$ to a plane, which has a density. Symmetry of $\mu$ is used twice (directions of $v_\perp$, $v_{*\perp}$ independent and uniform; law in $(\xi,|v|^2)$ determines $\mu$).
- *Lemma 7.2.* The Fourier proof of the equality case needs only $G\in L^1$ with first moment. Differentiation at $\zeta'=\zeta$ gives $\lambda(\zeta)=\lambda(\zeta_*)$ for independent vectors. Right; it makes the proof independent of the literature on measurable collision invariants. (ii) by $G=\mathbf 1_Xe^{-|v|^2}$ is correct.
- *Proposition 7.3.* Step 2 works at a single $x$: bounded entropy production bounds $\rho$ (5.6), so no separate argument against concentration at $\xi=0$ is needed. Step 3: the sets where $\mathfrak D\le A$ and $d_n>\delta'$ have measure tending to $0$, otherwise one $x$ would contradict Step 2. Step 4: domination by $C_\chi\rho_n(x_n+x)$, which converges in $L^1_{loc}$. Right.

### 2.7. End states (Section 8)
Lemma 8.1 and the choice of two consecutive long intervals of types $-$ and $+$: right (same idea as in the first proof, here with a distance $d$ on the set $\{\xi\ne0\}$ that is continuous in $x$). In 8.4 the passage from $D(G_k)\to0$ to $L^1$ uses $(\sqrt A-\sqrt B)^2\le\frac14\mathsf j(A,B)$ and the $L^1$ continuity of $(z_1,z_2)\mapsto w(z_1,z_2;\cdot)$ away from pairs of points of the axis. Right.

### 2.8. Gaussian tails (9.1), the statement that A5 needs
- *Production.* $\frac2{p+1}\le\frac23$ for $p\ge2$ and the binomial formula give $-\frac13(\hat{\mathsf e}+\hat{\mathsf e}_*)+\frac23\mathsf e\,\mathsf e_*$. The power $p=1$ must be excluded, and it is: $\hat{\mathsf e}$ starts at $p=2$, and $|v|\hat{\mathsf e}=|v|\mathsf e-b|v|^3$ costs $bm_3\le CbPa$.
- *Balance.* $-\frac16\mathsf I$ from $\mathbf E g\ge\rho(\frac12|v|-a\mathbf 1)$, $+\frac1{24}\mathsf I$ from $\mathsf I\,\mathsf E\le\frac1{16}\rho\,\mathsf I$, and small errors: the sum is at most $-\frac1{12}\mathsf I+CbPa$. Right.
- *Cut-off.* $g\,\mathbf P(\mathcal A^c)\le16\eta+C(1+\min(z,z_*))/N$; the factor $\min$, not $\max$, is essential, and it is what (3.3) gives. So the lost collisions cost $o(1)\rho\,\mathsf E$.
- *Lattice errors* are multiplied by $e^{b_0N^2}\le e^{n^2/a^2}$ and are killed by $\epsilon,\kappa_n\le e^{-n^3}$. $n_0$ depends on $(j,P,E)$, not on $q$ and $b$. Right.
- *Pointwise bound.* (2.6) is applied to each power, with a constant independent of $p$; $\mathsf e(z+z_*)\le(1+\mathsf e(z))(1+\mathsf e(z_*))-1$ holds for truncated exponentials.
- *Bootstrap.* For fixed $n$ and $q$ the function $b\mapsto\sup_y\mathsf E/\rho$ is continuous and tends to $0$ as $b\to0$; the hypothesis $\frac1{16}$ implies $C_{10}bP\le C_{10}c_4\rho\le\frac1{32}\rho$. $C_{10}$ is fixed with $c_4\le1$ before $c_4$ is made smaller: no circularity. Then $q\to\infty$ for fixed $n$, and $n\to\infty$ by Fatou's lemma. Right.

### 2.9. Density, marginal, strong limits (9.2–9.6)
- *9.2.* The four cases cover all $i$: slow particles are damped by the fast ones that carry the energy flux ($\ell\ge c$), the others by $\rho|v_i-ue_1|$ or by (9.2). In (ii) the remaining case $|v_i|\le2u$ gives $\rho|v_i|\le2j$. Right.
- *9.3.* Recomputed ($r_t^2\ge r\,\mathrm{dist}$; the set $|t|\le\tau r$ gives $\tau^{-1/2}$). Numerically the quotient is at most $1.3$.
- *9.4.* The inequality (9.3) alone has no information for spikes; the bound comes from $|\{\rho>X\}|\le H/(c_5\log(X/R_1))$ in the variable $y$. The order $X(J)$, then $n_0$, is right.
- *9.5, 9.6.* Right. All bounds hold for every $x$ after a change on a null set, by continuity in $L^1$ and Fatou's lemma.
- *9.7.* I recomputed the density $w=(2\pi r|V_\perp|)^{-1}(1-|p|^2)^{-1/2}$ and the mean of $\log_+\frac1{|V_\perp|}$ over the angle. Right.

## 3. Attempts to break the proof
1. *Negative temperatures and very hot Maxwellians of the truncated system:* Lemma 5.1 covers them; without the second part of $\beta$ the estimate of $|\xi|$ would fail for pairs with both speeds near $N$.
2. *A cold dense layer:* excluded in measure by 5.6 and pointwise by 9.4.
3. *Loss of the transition in the limit:* 8.2.
4. *Gaussian constant depending on the Mach number:* all constants in 9.1 are absolute. In the simulation $\sup_x\int(e^{b|v|^2}-1)f\,dv\cdot\frac P{j^2}$ with $b=\frac c{a^2}$ is, for Mach 1.5, 3, 10, 50: $0.23$–$0.27$ ($c=0.1$), $0.65$–$0.72$ ($c=\frac14$), $1.7$ ($c=\frac12$). It is close to the value for $M_+$.
5. *$b_0$ compatible with the end states:* $T_\pm\le\frac{a^2}4$, so $\int e^{b|v|^2}M_\pm<\infty$ for $b<\frac2{a^2}$; $b_0=\frac{c_4}{a^2}$ with $c_4\le1$ is consistent.

## 4. Comparison with Theorem 2 of the draft and with A5

| Draft, Theorem 2 | Here | Remark |
|---|---|---|
| (a) $\rho\le R$, $\int f\,dv_\perp\le R$, $\nu\ge c(1+\lvert v\rvert)$ for all $x$; constants from $(j,P,E)$ | (h) | same |
| (b) $\int(e^{b_0\lvert v\rvert^2}-1)f\,dv\le Cj^2/P$ for all $x$, $b_0=c_0/a^2$, $c_0,C$ absolute | (g) | same ($c_0=c_4$) |
| (c) Hölder continuity $\frac12$ in $L^1$, limits with the weight $e^{b\lvert v\rvert^2}$, $b<b_0$ | (i) | same |
| (d) $\int_I\int f\lvert\log f\rvert\le C_f(1+\lvert I\rvert)$ | (j) | here stronger: the constant depends only on $(j,P,E)$ |
| (d) gain and loss term in $L^\infty(\mathbb R;L^1)$ | 9.6, proof of (i) | proved, not stated |
| (d) equation in the sense of distributions on $\mathbb R\times\mathbb R^3$ | Remark 10.2 | needs F1 |

Theorem 1(b) of the draft is Theorem 6(d) here.

*What A5 uses:* (1.1) $\int e^{b_0|v|^2}f\,dv\le C$ [(g) and $\rho\le R_2$]; $c\langle v\rangle\le\nu\le C\langle v\rangle$ [(h); the upper bound from (g), (h)]; (1.2) convergence and continuity in $L^1$ [(i)]; symmetry and the fluxes $J$ for *all* $x$ [Theorem 5(a) for almost every $x$, then (i) with the weight]. The invertible matrix $\int\xi\varphi\otimes\varphi M_\pm dv$ is in the proof of Proposition 6.1. The entropy bound (j) is not used in A5. Nothing is missing.

*Caution.* This audit concerns `constructor_A.md` in the version with the md5 above. The draft was written from an older version and changes some details (relaxation rate, lattice spacing); its own proofs have to be audited separately. For A5 this does not matter, since A5 uses only the statements.

## 5. Fixes and wording
- **F1.** Remark 10.2 claims that $f$ solves (1) in the sense of distributions (on $\mathbb R\times\mathbb R^3$). Step 4 of Proposition 7.3 gives this on $\mathbb R\times\{\xi\ne0\}$. Add: "Let $\Psi\in C_c^\infty(\mathbb R\times\mathbb R^3)$ and test with $\Psi\chi_0(\xi/\varepsilon)$, $\chi_0=0$ near $0$, $\chi_0=1$ for $|\xi|\ge1$. No derivative in $\xi$ occurs, and $\xi f$, $Q^+(f,f)$, $\nu(f)f$ are in $L^\infty(\mathbb R;L^1(\mathbb R^3))$ by (g), (h); let $\varepsilon\to0$."
- **W1.** In the proposed sheet text write "$f>0$ almost everywhere".
- **W2.** The constants of (h), (j) and the bound of the marginal depend on the Mach number (in the simulation $\sup_\xi\int f\,dv_\perp\cdot\frac{aP}{j^2}$ grows from $1.9$ at Mach $1.5$ to $18$ at Mach $50$, because $M_-$ becomes cold). The text says so; the sheet should not say "uniform bounds" without this restriction.
- The remaining proposed text is acceptable.

## 6. Novelty
I repeated no search; the searches for parts A3 and A5 (22 December 2026: arXiv, Crossref, five web searches) found no existence theorem for strong shocks and no bound of this kind. The credit for the summation of moments (A. V. Bobylev; A. V. Bobylev, I. M. Gamba, V. A. Panferov) and for the variable $y$ and the use of the entropy production (L. Arkeryd, A. Nouri) is given. Relative to the first proof the following is new: the lattice with exact conservation laws, the production of $|\xi|$, the entropy production of dense gas with a rate, Lemma S with its elementary proof, the self-contained treatment of the equality case, the Gaussian tails, and the bound of the marginal.

## 7. Numerical checks (evidence only, `code_audit_A/`)
- `check_estimates.cpp`: (3.3), Lemma 5.2(i),(ii), (2.6), 9.3 on random pairs, including pairs near the cut-off, near the hole and with almost equal or opposite transverse velocities.
- `gauss_dsmc.cpp`: particle simulation of the shock at Mach 1.5, 3, 10, 50: Gaussian moments, density, marginal in $\xi$; $\sup_x\rho\le1.02\rho_+$.

## 8. Not checked
The proofs in the draft; the cited books and papers (only textbook facts are used). The numerical observations reported in Section 12 of the constructor's file were not repeated.
