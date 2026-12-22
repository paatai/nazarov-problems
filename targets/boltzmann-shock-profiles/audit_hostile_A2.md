Curated by Paata Ivanisvili

# Hostile audit A2: shock profiles of the Boltzmann equation for hard spheres at every Mach number (N183)

Audited: `constructor_A2.md` (md5 c901abeb73a17991e7e731b71d69dcaa) completely, and from `constructor_A.md` (md5 64828a200904bbf791d64a00c727ae0e) Sections 3.1–3.3, 3.5 and Lemma 4.1.
Started 22 December 2026, 05:07 PT. First version: 05:27 PT. Final: 05:38 PT. No `blind_*` file and no report of another auditor of this target was opened.

## 1. Verdict

**Theorem 5: VALID.** I read the proof line by line, re-derived every estimate, and then went through the logical dependencies once more from the theorem backwards. I found no gap and no false statement. No step of the proof needs a fix. Five corrections of *wording* are required for the sheet (Section 5), and I add a stronger form of the convergence, with proof (Section 4, my own).

| Claim | Verdict |
|---|---|
| `constructor_A.md`, Lemma 4.1 ($\delta=2$): jump conditions, exactly two Maxwellians, $c_0>0$, invertible derivative, $h(M_-)>h(M_+)$ | VALID |
| `constructor_A.md`, 3.1–3.3, 3.5: exit set, retraction, $H_*(\mathcal K,\mathcal K\setminus Z)=0$, hyperbolic rest point | VALID |
| Section 3: (3.2)–(3.8) | VALID |
| Lemma 4.1 (energy bound), with the claim on frozen states | VALID |
| Lemma 5.1 (moment of order 7/2, uniform in $n$) | VALID |
| Lemma 6.1 (weak limits: Dirac or absolutely continuous), Lemma 6.2 | VALID |
| Proposition 6.3 (compactness), Lemma 6.4 | VALID |
| Lemmas 6.5, 6.6 ($L^1$ convergence, positivity) | VALID |
| Section 7, Proposition 7.1 (profiles of the truncated equations) | VALID |
| Section 8, Theorem 5 | VALID |

**Novelty:** new as far as I can tell (Section 6). **Does it answer the sheet?** Yes for the existence question for hard spheres, which is the kernel of the source; not for the "structure" part and not for other kernels (Section 5).

## 2. The points of attack

### 2.1. Lemma 4.1 (energy bound)
- *(3.4).* $\sigma_1$ is uniform on $[-1,1]$, so $\xi'$ has density at most $1/|\mathsf g|$, and the factor $|\mathsf g|$ of the kernel cancels it. This is exact for hard spheres in dimension 3 only. In the truncated case the set $\Sigma$ only removes mass. Right.
- *(4.1).* With $\eta=\sqrt S\,x$, $w=y|\eta|$ one gets $S\beta(t)$ with $\beta$ independent of $S$. This is the decisive point: the emission into $|\xi|<r|v|$ is $O(r)$ of the total energy, with no other parameter. The three ranges of $t$ give $\int\beta\,dt\le10r/c$. Numerically the largest value is $0.21\cdot10r/c$.
- *(4.2).* $|\mathsf g|p_n\ge\frac12|\mathsf g|d(v_*)-\frac4n$, and convexity with the weight $d$, which is axisymmetric. Right.
- *Frozen states.* If the mean of $A$ over an interval of length $t\le1$ is below $\epsilon_2$, then for at least half of the time at least 95 per cent of the particles have $|v|\ge n/\sqrt2$, $|\xi|<n/4$. I recomputed the constants: $|v_\perp|\ge0.661n$, $|\mathsf g|\ge0.572n$, $|\mathsf c_\perp|\ge0.286n$, the second term of $\sigma_1$ is $\ge0.194$ in absolute value. In random tests the set $\Sigma'\cap\Sigma$ has measure at least $0.45\,\tau$ for $n=30,100,1000$. So the collisions create momentum flux of order $n^2\tau\ge\frac12n^2d(v_*)$ (the factor $e^{-120}$ is absolute), and $\int(n^2-|v|^2)f\ge n^2j^2/4P$ by Cauchy–Schwarz. Hence $t\le CP^2/n^2j^2$. Right. The energy flux $E$ enters only through $n^2j\ge2E$.
- *Time split.* On $R_2$ the lower bound $\frac14\epsilon_2|v|t$ holds for every $t\in(t_0,1]$, because the claim is applied to the whole interval $[s-t,s]$, not to a subset. For $t\le t_0$ no absorption is used and the loss is $t_0\log n\to0$. Right.
- *Supremum finite.* For fixed $n$: $m_2\le n^2\rho\le n^4P$. So the absorption of $\frac12\mathsf M$ is legitimate. $C_0$ is absolute, only $n_0$ depends on $J$.

### 2.2. Lemma 5.1
- *Near $|v|=n$.* The absorption of a fast particle is not switched off: its partners are slow ($|v_*|\le\frac12|v|$ for at least $\frac34$ of the gas), and for these $\tau\ge\frac12d(v_*)\ge\frac38$, even if $d(v)=0$. The gain is at most $\frac89\tau\Phi(S)$ with *the same* $\tau$: the mean over $|z|\le\tau$ of an even convex-type function is at most the mean over $|z|\le1$, and $\Sigma\subset\{|z|\le\tau\}$ has the measure $\tau$. So the sign is right up to the cut-off. In a random test with all fast particles near $|v|=n$ the production divided by $\mathcal L$ is at most $-0.11$.
- *Boundedness of $\Psi$.* For fixed $n$ it is trivial. $\Psi'\le-c|\Psi|+C_J$ with bounded $\Psi$ gives $|\Psi|\le C_J/c$ from both sides (backwards for positive, forwards for negative values). $c$ is absolute; $C_J$ contains $\Lambda$, $P$ and $\kappa_nn^{1/2}m_2$, all independent of $n$.

### 2.3. Lemmas 6.1 and 6.2
- $\mathcal H$ is a supremum of functionals that are continuous in the pair $(m,m')$, hence jointly lower semicontinuous. The indicator of the cut-off is invariant under $T$, and the change of $m_k$ is at most $\sup4\chi/n_k|\mathsf g|$, because $S$ is bounded on the support of $\chi$. $T$ is continuous on the closed set $\operatorname{supp}\chi$, which does not meet $v=v_*$. Right.
- *Null sets.* $m\ll T_\#m$ and, applying the involution $T$, $T_\#m\ll m$. Marginals of equivalent measures are equivalent. For $\mu$ not a Dirac mass $\sum_i2^{-i}w_{\chi_i}/\sup\chi_i>0$ everywhere, so $\mu\sim Q^+_{\bar\chi}(\mu,\mu)$. Right.
- *Two collisions.* $\mu_1$ is a mixture of uniform measures on spheres of positive radius. The map $\Theta$ is analytic on a connected manifold of dimension 6 (the diagonal has codimension $\ge2$), and its rank is 3 at some point. So the critical set is a null set and the image has a density. I checked the formula $\frac12\tau\cdot(\sigma+\mathsf g/|\mathsf g|)$. Right.
- *Lemma 6.2.* $A(\mathcal U)\ge\frac r{16}c_U\rho_k$, $B(\mathcal U)\le C\epsilon^2r^{-3}C_0P\rho_k$; the factor $\rho_k$ cancels in $D=\frac1{4\rho}\iiint$, and the quotient $A/B\ge c\,\epsilon^{-2}$ gives $D\ge c\log\frac1\epsilon$. Right.

### 2.4. Proposition 6.3
- No measurable selection is needed: one point $s$ of the limsup set is used, and the limsup set has positive measure because the sets have measure $\ge\epsilon_1/2$ in a bounded interval. The vague limit $f(s,\cdot)$ exists for *every* $s$ along the subsequence fixed in Step 1 (Helly), so the later passage to a subsequence that depends on $s$ is harmless.
- *$\rho_k\to\infty$.* $\mathcal D_k(\hat f_k)\le D_k/\rho_k\to0$, so $\hat f_k\to\delta_0$. If fast particles remain, Lemma 6.2 contradicts the bound of $D_k$. If none remain, the energy flux $E>0$ cannot be carried: $|\xi|<r$ carries at most $rC_0P=\frac E4$ (Lemma 4.1), $|v|>B$ at most $\frac E4$ (Lemma 5.1), the rest tends to $0$. Right. This is where both a priori bounds are indispensable.
- *Concentration on $\xi=0$.* If a fraction $\epsilon$ of the mass concentrates there while $D_k$ and $\rho_k$ are bounded, the limit is not absolutely continuous, so it is $\delta_0$, and then $P=0$. Right.
- *Step 3.* I supplied the details of "in measure": $\int\chi f_k\le\rho_k\le\int\chi f_k+2\delta$ outside a set of measure $2\epsilon_1$, $\int\chi f_k(s)\to\int\chi f(s)$ for every $s$, and $\rho\le\liminf\rho_k$.
- *Fluxes.* $|q|\le|v|^3$ for $|v|\ge1$, and $\int\!\!\int_{|v|>B}|v|^3f_k\le CB^{-1/2}$. No flux is lost. A Dirac mass has $E=P^2/j$, excluded by $c_0>0$.
- *Equi-integrability of the gain* in $s$: the inequality $b\le La+\frac L{(L-1)\log L}(b-a)\log\frac ba$ is right, and $\int D_k\le H$ makes the second term $O(1/\log L)$ uniformly in $k$. *The equation* holds for every pair $s_1<s_2$, because $a_k(s)$ converges for every $s$. Since $g,\alpha f\in L^1_{loc}(\mathbb R\times\{\xi\ne0\})$, Fubini's theorem gives for almost every $v$ a locally absolutely continuous function $f(\cdot,v)$ with (3.2). So the limit is a mild solution exactly in the sense of Section 1.

### 2.5. Section 7 ($n$ fixed)
- *(7.1).* The averaging over the azimuth is a Markov operator that commutes with rotations; the exponent condition $1-3/p'>-1$ is $p<3$. It is used for $p=2$ and $p=\frac52$. Right.
- *(c)* The spherical mean gains one derivative in $(x,R)$ for $R\ge\epsilon$; trigonometric polynomials, smooth functions, then $\mathbf 1_V$, always uniformly in $\|\psi\|_\infty\le1$. Right.
- *$b^N$.* The defect of the conservation laws is $\int(\varphi^N-\varphi)X=O(\epsilon_N)$. It is corrected only through the smooth positive term $\kappa_nM_n[f]$, so $1+b^N\cdot\varphi^N\ge\frac12$ and $\mathcal G^N\ge c>0$ for large $N$ ($n$ is fixed, so $\kappa_n$ is a constant). This gives (3.2) of the first report. Right.
- *Bounds uniform in $N$.* $h_N'\le-\frac{\kappa_n}n|h_N|+C$ for a bounded function $h_N$; equi-integrability; then $Y\le C(L)+\frac C{\log L}Y$ with $Y<\infty$ for each $N$. Right.
- *(7.3).* The form is minus a sum of squares and $-\kappa_n\|q-\Pi q\|^2$; the constraint $\int\xi^N\varphi^Nq=0$ and the invertible matrix $\int\xi\varphi\otimes\varphi M$ control $\Pi q$. For step functions the exchange of $E_N$ and $1/M$ costs $O(\epsilon_N)$. Right. It gives at once hyperbolicity, uniqueness of the rest point and of bounded orbits in the ball.
- *Contraction.* The extension with $f^\pm$ is needed and correct: $\|f_1^--f_2^-\|_1\le Cr_0\|f_1-f_2\|_2$ by Chebyshev's inequality, and the gain estimate uses the $L^1$ norm of one factor. The fixed point is positive because $\alpha^NM^N\ge\frac12\kappa_nE_N[M_n]$. Right.
- *Topological argument.* 3.1–3.3 of the first report use only the sign condition on the faces, the positive representation of $J$ and boundedness. Without a Lyapunov function the $\omega$-limit sets are controlled by the claim "the only complete orbits are the two rest points". Closedness of $A$ and $Z'$ follows from the same claim. Then $0=H_*(\mathcal K,\mathcal K\setminus Z)=H_*(O,O\setminus A)\oplus H_*(O',O'\setminus Z')$, while the hyperbolic rest point makes the first summand nonzero. Right.
- *Direction.* $h(f(s))$ does not increase in $s$, $h(M_-^n)>h(M_+^n)$, and particles with $\xi>0$ move to larger $s$. So the orbit goes from $M_-^n$ (supersonic, $s=-\infty$) to $M_+^n$. Right.

### 2.6. Section 8
- Each bad position costs $\delta_0$ in a window of length $2S_0$, so there are at most $H/\delta_0$ of them; between the last long good interval of type $-$ before a long one of type $+$ the distance stays bounded. The limit is not constant, since $U_f$ is near $u_-$ for $s<0$ and near $u_+$ for $s>L$. Its end states are Maxwellians with the fluxes $J$ by Lemma 6.4. Right.
- *Back to $x$.* $x'=1/\rho\in(0,a/j]$ almost everywhere, so $x(s)$ is Lipschitz with $x'>0$ a.e., and its inverse is locally absolutely continuous. $x(s)\to\pm\infty$ because $\int_s^{s+1}ds'/\rho\to u_\pm/j>0$. An unbounded density is harmless: $\int Q^+dx=\int g\,ds$. Right.

### 2.7. Fluxes, Mach number, degenerate objects
- $u_-^2>\frac53T_-$ is Mach number $>1$ for $\gamma=\frac53$. I recomputed $E/j=5au-4u^2$, $u_*=\frac58a$, $u_+=\frac54a-u_-\in(\frac a4,\frac58a)$, $c_0/j=T_-(3-T_-/u_-^2)>0$.
- A jump between two Maxwellians, a constant Maxwellian or a Dirac mass does not satisfy the statement: $f(\cdot,v)$ is absolutely continuous for almost every $v$, the end states differ, and $f>0$ almost everywhere.
- The hypothesis is used only through $J$ ($c_0>0$, two Maxwellians, order of the entropy fluxes). For Mach number 1 there is only one Maxwellian with the fluxes $J$ and the derivative is not invertible; the argument gives nothing, as it must.

## 3. Attempts to break the proof
1. *A cold dense layer inside the profile.* A layer of density $\rho$ and mass of order one costs entropy of order $\log\rho$ (heuristically Lemma 6.2 with $\epsilon^2\approx1/\rho$). So dense layers are excluded in measure. A thin spike of $\rho$ is not excluded by this argument, and Theorem 5 claims only $\rho<\infty$ almost everywhere.
2. *Energy hidden in grazing particles.* In mass coordinates they are absorbed after a distance $|\xi|/|v|$. In a particle simulation of the full equation at Mach 2, 5, 20 the energy with $|\xi|<r|v|$ is proportional to $r$: divided by $r\sup_x\int|v|^2f$ it is between $0.67$ and $0.82$ for $r=0.05,0.1,0.2,0.4$ and all three Mach numbers.
3. *Energy escaping to the cut-off $|v|=n$.* Excluded by the claim on frozen states and by 2.2.
4. *Splitting into several profiles, or a limit that leaves and returns to $M_-$.* Handled in 8.3: from left to right the types of the long intervals begin with $-$ and end with $+$, so there is a change from $-$ to $+$. Pieces from $M_+$ to $M_-$ need not be excluded.
5. *Functions with $\hat f'\hat f'_*=\hat f\hat f_*$ that vanish on a set.* Excluded by Lemma 6.6, so the theorem on measurable collision invariants applies.
6. *Existence of a third equilibrium for finite $n$.* Excluded in 7.4 by compactness; if there were one, the index argument would only give a connection to some equilibrium.

## 4. A stronger form of the convergence (addition of this audit; needs a second reader)
Let $f$ be the profile of Theorem 5, with the representative for which $f(\cdot,v)$ is continuous for almost every $v$.

**(c1)** *For $0\le q<\frac72$ and $\epsilon>0$ the measure of $\{x\in[y,y+1]:\int(1+|v|^q)|f(x,v)-M_\pm(v)|\,dv>\epsilon\}$ tends to $0$ as $y\to\pm\infty$.*
**(c2)** *$\int\xi^2|f(x,v)-M_\pm(v)|\,dv\to0$ as $x\to\pm\infty$, without exceptional sets.*

*Proof.* We work in the coordinate $s$. (c1): since $\int_s^{s+1}\int|v|^{7/2}f\le C_J$, the set of $s'\in[s,s+1]$ with $\int_{|v|>B}|v|^qf(s',v)dv>\epsilon$ has measure at most $C_JB^{q-7/2}/\epsilon$. Outside of it $\int(1+|v|^q)|f-M_\pm|\le(1+B^q)\|f-M_\pm\|_1+2\epsilon+\int_{|v|>B}2|v|^qM_\pm$. Choose $B$, then use 8.4.
(c2), $s\to+\infty$: By Fatou's lemma $\int\xi^2f(s,v)dv\le P$ for every $s$. Let $\delta\in(0,1)$. By (c1) with $q=2$ there are for large $s$ points $s_1\in[s-\delta,s]$, $s_2\in[s,s+\delta]$ with $\int(1+|v|^2)|f(s_i,v)-M_+(v)|dv\le\delta$. From $\xi\partial_sf\ge-\alpha f$ and $\alpha\le|v|+\Lambda^{1/2}$ we get $f(s,v)\ge e^{-\delta(|v|+\Lambda^{1/2})/|\xi|}f(s_i,v)$, with $i=1$ for $\xi>0$ and $i=2$ for $\xi<0$. Hence
$$\int\xi^2(M_+-f(s))^+dv\le\int\xi^2M_+\bigl(1-e^{-\delta(|v|+\Lambda^{1/2})/|\xi|}\bigr)dv+2\delta ,$$
which tends to $0$ with $\delta$. As $\int\xi^2f(s)\le P=\int\xi^2M_+$, $\int\xi^2|f(s)-M_+|\le2\int\xi^2(M_+-f(s))^+$. The map $s\mapsto x$ is a bijection of $\mathbb R$. $\square$

So $f(x,\cdot)\to M_\pm$ in $L^1(\xi^2dv)$, in particular in $L^1_{loc}(\{\xi\ne0\})$, for $x\to\pm\infty$. With this the phrase "$f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$" has a simple exact meaning.

## 5. What it answers, and the wording for the sheet
The source (F. Nazarov, K. Zumbrun, Section 4) treats $\xi_1f_z=Q(f,f)$ "with hard-sphere collision operator $Q$" and calls "existence and structure of large-amplitude Boltzmann shocks" a fundamental open problem (Section 4); in Section 5: "Existence of large Boltzmann shocks … is a major open problem". So the theorem settles the existence question of the source at every Mach number. **"Solved for hard spheres (existence)" is right. "Solved" without this restriction would be too much**, because the sheet also names hard cut-off potentials and the description of the structure.

Required corrections of the proposed text (Section 12 of the constructor's report):
- **W1.** "$f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$" needs its meaning: (c) of Theorem 5, or (c1), (c2) above.
- **W2.** Say "$f>0$ almost everywhere"; say that the parameters are those of Maxwellians with zero transverse velocity, which is no restriction: for $j\ne0$ the jump conditions force equal transverse velocities, and a Galilean transformation removes them.
- **W3.** Under "What remains": it is not known whether the profile has Gaussian bounds in $v$, i.e. whether it lies in the weighted $L^2$ space of A. Pogan and K. Zumbrun. So their results on exponential decay and the smoothness results of the source for the tails do not yet apply to it. Further: uniqueness, monotonicity, stability, other kernels.
- **W5 (scope).** The problem collection that the sheet cites as evidence of openness (AIM, *Open Applied Problems*, entry 378, October 2026; also listed as OP-00577) states the hard-sphere question in a stronger form: a nonnegative profile, continuous in $x$ with values in $L^1((1+|v|^2)dv)$, with locally finite entropy, solving the equation in the sense of distributions, and converging to $M_\pm$ in $L^1((1+|v|^2)dv)$ as $x\to\pm\infty$. Theorem 5 does not give this: the density is only known to be finite almost everywhere, and the convergence in $L^1(dv)$ has exceptional sets of small measure. ((c2) in Section 4 removes them for the weight $\xi^2$, which does not control particles with small $\xi$.) So Theorem 5 answers the question of the source, not entry 378 literally. Missing is a bound of $\rho$, uniform in $x$.
- **W4.** The sentences of the sheet that call the problem open for the Boltzmann equation (status line, "Our progress", "Open") must be changed; the section on the BGK model stays as it is.

Accepted wording of the status line: *"verified … — solved for hard spheres (existence): for every Mach number $M>1$ the Boltzmann equation of hard spheres has a shock profile $f>0$, a mild solution with constant fluxes that tends to $\mathcal M_\pm$ as $x\to\pm\infty$. There is no smallness condition. Open: other collision kernels, and the finer structure (pointwise bounds and smoothness, uniqueness, monotonicity, stability)."*

## 6. Novelty and literature
Searched on 22 December 2026: 13 arXiv queries; the works since 2015 that cite the source, its two companion papers, Caflisch–Nicolaenko and Métivier–Zumbrun (OpenAlex); one web search. No existence proof for strong shocks of the Boltzmann equation was found. Recent papers treat weak shocks (arXiv:2411.00971, 2402.01581, 2608.23056, 2605.24392) or numerics (arXiv:2612.19447 and a preprint of V. Theofilis, DOI 10.21203/rs.3.rs-11882906, both December 2026: strong hard-sphere shocks, computed). The problem is listed as open in the collection named in W5. The quotation "one of the fundamental open problems in the theory" stands in arXiv:1607.03028, Section 1.3, as cited.
*Credit.* I read the relevant parts of L. Arkeryd, A. Nouri, Ann. Fac. Sci. Toulouse 9 (2000). They prove existence in a bounded slab with diffuse reflection (or given indata), with the same change of variable and the entropy production as source of weak compactness and of the removal of the small velocity cut-off. The credit in Section 10 of the constructor's report is fair. They cite M. Krook for the coordinate; the sheet could do so too. New here: the energy bound on the whole line in terms of the fluxes, the alternative of Lemma 6.1, the existence argument, and the identification of the end states.

## 7. Numerical checks (evidence only, `code_audit_A2/`)
- `check_inequalities.py`: (3.7) and the law of $\xi'$ on 3000 random pairs, many of them near the cut-off; (4.1); the set in (4.3); the inequality of Lemma 5.1 including $|v|$ near $n$; the two elementary inequalities of 6.2 and 6.3. No violation.
- `dsmc_shock.py`: particle simulation of (1.1) between reservoirs, Mach 2, 5, 20. Fluxes constant within 0.8 per cent; $\sup_x\int|v|^2f\,dv=2.25P,\ 2.51P,\ 2.53P$; $\int_s^{s+1}\int|v|^{7/2}f$ stays below $3.1\,a^{7/2}$; $\rho\le1.03\rho_+$ (so numerically there is no density spike). The energy of the particles with $|\xi|<r|v|$ is linear in $r$ (Section 3, item 2).

## 8. Not checked
The books cited for the equality case of the $H$-theorem were not opened (the statement is classical; with Lemma 6.6 one may also quote the theorem on measurable collision invariants of L. Arkeryd and C. Cercignani, 1990). The BGK part of the first report was not part of this audit.
