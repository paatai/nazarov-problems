Curated by Paata Ivanisvili

# Hostile audit A3: shock profiles for hard cut-off potentials and Maxwell molecules at every Mach number (N183)

Audited: `constructor_A3.md` (md5 7f5aa000f9332ac1f1e448bb27e1e33e) completely; from `constructor_A2.md` (md5 c901abeb73a17991e7e731b71d69dcaa) Sections 3 and 6–8, line by line for the changed kernel; from `constructor_A.md` (md5 64828a200904bbf791d64a00c727ae0e) Section 3 and Lemma 4.1.
Started 22 December 2026, 05:38 PT. First version: 06:14 PT. Final: 06:19 PT. Of the `blind_*` files only `blind_statements_A3.md` was opened. `audit_hostile_A2.md` was read; no other report on this target was opened.

## 1. Verdict

**Theorem 7: VALID.** I re-derived every estimate of Sections 3–5 and checked every place where Sections 6–8 of A2 use the kernel. I found no gap and no false statement, and no step of the proof needs a fix. The wording for the sheet needs the corrections W1–W5 in Section 5; the important one is W1 (which kernels are covered).

| Claim | Verdict |
|---|---|
| (3.1), emission bound, Lemma 3.1 ($b$ vanishing on large sets) | VALID |
| Lemma 4.1 (frozen states, time scale $n^{-1-\gamma}$) | VALID |
| Lemma 4.2 (energy shell by shell, $x_l\le C_0P$) | VALID |
| Lemma 5.1 (fast shells are empty) | VALID |
| Proposition 5.2 (uniform bounds, all moments of order $>2$, $\int\lvert v\rvert^2\hat f\le C_0(P/j)^2$) | VALID |
| Lemma 6.0 ($H$-theorem when $b$ has zeros) | VALID |
| 6.1–6.4: Lemmas 6.1, 6.2, 6.4, 6.5, 6.6 and Proposition 6.3 for the new kernels | VALID |
| Section 7: Proposition 7.1 for the new kernels | VALID |
| Section 8: Theorem 7 | VALID |

**Novelty:** new as far as I can tell (Section 6). **Does it answer the sheet?** Together with A2 it settles the existence question for hard spheres and for hard cut-off potentials of the form $|v-v_*|^\gamma b(\cos\theta)$ with bounded $b$; it says little about the structure of the profiles.

## 2. The points of attack

### 2.1. Section 3
- *Reduction.* $Q$ sees only the even part of $b$, and the normalization $\int b\,d\bar\sigma=1$ is a change of the unit of $x$. Right.
- *(3.1).* For half of the angles $|\mathsf g|\ge\max(|v_\perp|,|v_{*\perp}|)$. This replaces the convexity argument of A2, which fails for $\gamma<1$. The upper bound is $|\mathsf g|^\gamma\le|v|^\gamma+|v_*|^\gamma$ and Jensen's inequality. Right for $0\le\gamma\le1$.
- *Lemma 3.1.* Given $t=\sigma\cdot\hat{\mathsf g}$, $\sigma\cdot\hat{\mathsf c}=tz_0+\sqrt{1-t^2}\sqrt{1-z_0^2}\cos\chi$ and $|tz_0|\le|t|\tau$; so $|\cos\chi|\le(1-|t|)\tau$ is sufficient. The point is $|z_0|\le\tau$, which holds because $v,v_*\in V_n$. One gets $c_b=\frac2\pi\int b\,(1-|t|)\,d\bar\sigma$. With exact integration in $\chi$ the inequality holds for $b$ supported in $|t|>0.999$, $|t|<0.001$, $0.5<|t|<0.55$ and $\tau$ down to $10^{-6}$; for $|t|<0.001$ the constant is nearly attained. Right.

### 2.2. Lemma 4.1
- *(4.2)* Right: negative contributions of the hole occur only where $|\mathsf g|\ge|v_\perp|$ is used, and $|\mathsf g|^{\gamma-1}\le|v_\perp|^{\gamma-1}$. Slow particles near the hole: $|\xi|<r_0|v|$ and $|\xi|\ge\frac1n$ give $n|v|\ge\frac1{r_0}$, so the correction is $O(r_0)|v_\perp|^\gamma$. Right.
- *$\Sigma'$.* I recomputed: $|v_\perp|\ge0.661n$, $|\mathsf g|\ge0.572n$, $e_1\cdot p\ge0.286$. The three removed sets have $b$-mass at most $\frac{c_b}4\tau$ each; for this only $b\le b_1$ is used, so zeros of $b$ do no harm. The $b$-mass of $\Sigma'$ is a fixed part of $\tau$ in random tests with narrow $b$.
- *Time scale.* $3n^\gamma t\le3n$ needs $t\le n^{1-\gamma}$; longer intervals are cut into pieces of length at least $\frac12n^{1-\gamma}>t_0$. The powers are $n^{1+\gamma}\cdot n^{-2}(n^2-|v|^2)$, hence $t_0\sim n^{-1-\gamma}$. Right.

### 2.3. Lemma 4.2
- *Particles with $|\xi|\ge r|v|$.* $\frac P{r^2}$ is clear. For the second form of $\mathcal R_l$: over the distance $rL_l$ a particle of $Z_l$ with $|\xi|\ge r|v|$ keeps at least the part $e^{-6}$, because $\alpha\le6\cdot4^{l\gamma}$; this uses $4^{2l}\ge\Lambda'$. Right.
- *(4.4).* Checked in all three cases. In the third case ($\mathsf m$ and $|\mathsf g|$ small) all velocities are nearly parallel to the axis and $|\xi'|\ge0.6\cdot4^m>h$. In the first one the mean of $\min(A_1/|\mathsf g|,A_2)$ over the rotation gives one logarithm; $E_1(u)\ge e^{-u}/(u+2)$ is right. The logarithm is $\log\frac{4^{m-l}}r$: no $n$ occurs. In a numerical search over pairs (many with $|\mathsf g|$ very small) the quotient of the two sides stays below $12$ for $\gamma=0,\frac12,1$, $r=\frac18,10^{-2},10^{-4}$, $m-l=0,1,3,6$.
- *Weights.* Energy at most $16\cdot4^{2l}$ for each new particle, at most $4\cdot4^{-2m}(e_{m-1}+e_m)$ pairs, $dt=\frac hadu$ with $\frac ha\sim r4^{l(1-\gamma)}$, and $4^{-m(1-\gamma)}$ from the kernel. The product is $r\log\frac1r\,(1+m-l)\,4^{-(2+1-\gamma)(m-l)}$ or smaller. Right. So a shell is fed only by itself, its lower neighbour and faster shells, with summable weights.
- *Short times (ii.3).* $t_0n^{-(1-\gamma)}(\log n)^2=C\frac{P^2}{j^2}\frac{(\log n)^2}{n^2}\to0$. Right.
- *Closing.* $X<\infty$ for fixed $n$; $r$ is structural; $X\le2P/r^2$. No $\log n$ survives.

### 2.4. Lemma 5.1
- *(5.2), (5.3).* The gain and the loss are integrated over the same set $\Sigma$ with the same weight $b$, so the cut-off gives no wrong sign. For (5.2) apply $\Phi(\theta S)\le\theta^{5/4}\Phi(S)$ with $\theta_\pm=\frac12\pm\frac{R|z|}S$; as $\frac{2R}S\le1$ and the bracket increases, one gets the bracket at $|z|$. The convexity bound with $2^{-1/4}<0.85$ is right. No violation of (5.3) in random tests with narrow $b$ and with pairs near $|v|=n$ and near the hole.
- *The constant $c_5$.* For $|v_*|\le\epsilon_1|v|$ the directions $\hat{\mathsf c}$ and $\hat{\mathsf g}$ almost agree, so $\int b(1-|z|)$ is close to $\int b(t)(1-|t|)\frac{dt}2>0$, also if $b$ vanishes near $z=0$; and $\tau\ge1-2\epsilon_1^2$ even for $|v|=n$. Right.
- *Windows.* $|v|\le16L_l|v|^\gamma$ on $|v|<4^{l+2}$; $\frac2{\mathsf W}\cdot16L_l=\frac{32}N$. $[F]<\infty$ for fixed $n$. The exponents in (5.5) are right: $L_l^{-1}4^{-l(\gamma+\frac12)}=4^{-\frac32l}$ and $4^{(\gamma-\frac32)i-l(\gamma+\frac12)}=4^{-2l}4^{(\gamma-\frac32)(i-l)}$.
- *Summation.* I recomputed both double sums. The sum is finite because the shells above $|v|=n$ are empty, and the result does not depend on their number: the extremal sequence of (5.5) gives the same quotient $\mathcal Y/\delta_l$ for 2, 5, 20 and 60 shells. $C_4$ does not depend on $q$.
- *No circularity.* The numbers $n_0$ do not depend on $\Lambda'$: only $4^l\ge\sqrt{\Lambda'}\ge\frac Pj$ is used.

### 2.5. Proposition 5.2 and the moments
- The order of the choices is $q$; $c_q$, $l_0(q)$; $C_q$; $r(q)$; $n_0(J,q)$. $l_0(q)$ depends on the orbit through $\Lambda'$, but only the ratio $4^{l_0}/\sqrt{\Lambda'}$ enters, and it lies between two constants that depend on $q$.
- *Energy per particle.* At a point with $\int|v|^2\hat f\ge\frac12\Lambda'$ at least $\frac14\Lambda'\rho$ lies above the speed $\frac12\sqrt{\Lambda'}$; there are $O(1)$ shells up to $l_0$, each with at most $C_0P$, and a convergent sum above. With $\rho\ge j^2/P$ this gives $\Lambda'\le CP^2/j^2$. Right.
- *(5.7).* Right. All moments of order $p>2$ are bounded at almost every $x$. For $p=2$ there is only the logarithmic bound $CP(1+\log^+\frac{\rho P}{j^2})$, and the text says so.

### 2.6. Section 6
- *Lemma 6.0.* The operator $F\mapsto\int b(\omega\cdot\sigma)F(\sigma)d\bar\sigma$ has the eigenvalue $\lambda_k$, $|\lambda_k|<1$ for $k\ge1$, because $|P_k|<1$ on $(-1,1)$ and $b$ is not zero almost everywhere. So $F$ is constant. The use on the spheres with diameter $[v,v_*]$ is right (Fubini). For the set $\{\hat f>0\}$ one applies it to an indicator function. Right.
- *Lemma 6.1.* $T$ preserves $\sigma\cdot\hat{\mathsf g}$ (new relative velocity $|\mathsf g|\sigma$, new $\sigma=\hat{\mathsf g}$). For singular $\mu$ the measure $b(\sigma\cdot\hat{\mathsf g})d\bar\sigma$ is defined for every pair $v\ne v_*$, and (6.1) gives weak convergence also for discontinuous $b$. The measure after two collisions is at most $b_1^3$ times the one of A2, hence absolutely continuous. Right.
- *Lemma 6.2.* The bound $\int|v|^2f\le C_0P$ of A2 is replaced by $\int_{|v|\ge r/2}f_k\le C$. This is enough, because $|\mathsf g|$ is bounded above and below on the set in question. Right.
- *Proposition 6.3.* The logarithm in the energy is harmless: $\int_{|\xi|<r}|\xi||v|^2f\le C_J\sqrt r$ by splitting at $|v|=\sqrt r$. The tail sets of A2 are not needed, since (5.6) holds at every $s$. In Step 5 the pairs near $v=v_*$ need care for $\gamma=0$: there $p_n$ is not close to $1$, and the factor $|\mathsf g|^\gamma$ no longer suppresses them. (6.3) removes them, because the limit has a density; this is proved before (Step 4). Right.
- *Lemma 6.5.* The replacement of $b$ by a continuous $\tilde b$ costs $C\|b-\tilde b\|_{L^1}$ in $L^1$, uniformly in $z$, in each of the three collisions. Right.

### 2.7. Every place where Sections 6–8 of A2 use the kernel
| A2 | What is used | Now |
|---|---|---|
| 6.1, Lemma 6.1 | $\chi/|\mathsf g|$ bounded, continuity of $m_k$ | $\chi/|\mathsf g|^\gamma$, (6.1) |
| Lemma 6.2 | $p_n\ge\frac14$, $\iint ff_*|\mathsf g|^2$ | (3.2), $\int_{|v|\ge r/2}f$ |
| 6.3, Step 1 | $\alpha_k\le C$ on compact sets | (3.1) |
| 6.3, Steps 2–4 | Lemmas 4.1 and 5.1 of A2 | Proposition 5.2, (6.2) |
| 6.3, Step 5 | $|\mathsf g|\int\psi(v')d\bar\sigma$ continuous | (6.1) and (6.3) |
| Lemma 6.4, 6.6 | $D=0$, resp. $D<\infty$, for almost all $\sigma$ | Lemma 6.0 |
| 7.1(b),(d) | bounded kernel on $V_n$ | $b_n\le b_1(2n)^\gamma$ |
| 7.1(c) | spherical means gain a derivative | polynomials $b$, density in $L^1(-1,1)$ |
| 7.2, 7.3, 7.5, 7.6 | symmetries, $\kappa_n>0$ fixed, bounded kernel | unchanged |
| 7.4, 8.1–8.4 | Proposition 6.3, Lemmas 6.1, 6.4, 6.5 | new forms |
| 8.5 | $\rho\ge j^2/P$, $U_f(\pm\infty)=u_\pm$ | unchanged |

I found no use of the kernel that is not in the list. In 7.5 the linearized collision form is $-\frac1{4\rho}\iiint b_nMM_*(\dots)^2\le0$, and the coercivity comes from $\kappa_n$ alone, so zeros of $b$ do not matter there.

### 2.8. End points
$\gamma=1$: $L_l=1$, all windows are equal, $4^{-m(1-\gamma)}=1$, and the sum over $m$ still converges because of $4^{-2(m-l)}$. $\gamma=0$: $|\mathsf g|^0=1$ also at $\mathsf g=0$; $\alpha=1$ for the full equation; $L_l=4^l$; the only new point is the neighbourhood of the diagonal in Step 5. No constant is claimed to be uniform in $\gamma$, and none is needed.

### 2.9. Uniformity in $n$
The constants are chosen in this order. From $b$ alone: $b_1,c_b$; $\epsilon_2,C_2,r_0,c_1$ (4.1); $C_3$, $r$, $C_0$ (4.2); $\epsilon_1,c_5,c_*$, $N$, $C_6$, $q_0$, $C_4$ (5.1). Then for each $q$: $c_q$, $C_q$, $r(q)$. The number $n$ enters only through the conditions $n\ge n_0(J)$ and $n\ge n_0(J,q)$, and through terms that tend to $0$ ($\kappa_n$, $t_0$, the hole). The factor $\log n$ in $m_2\le C(\log n)X$ occurs only together with $\kappa_n=e^{-n}$. That $n_0(J,q)$ depends on $q$ is harmless: for a sequence $n_k\to\infty$ each bound (5.6) holds from some $k$ on, so the limit satisfies all of them.

## 3. Attempts to break the proof
1. *Kernels that hardly mix* ($b$ supported near $|t|=1$, or on a thin band). All constants stay positive; they enter only through $b_1$ and $\int b(1-|t|)$.
2. *Fast particles that cross the shock without collision* ($\gamma<1$: free path $|v|^{1-\gamma}$ in $s$). They are the reason for the windows. The estimate says that $Z_{l+1}$ is fed by $Z_l$ with the factor $\Lambda'4^{-2l}$, so the shells decay faster than every power of the speed. This agrees with Maxwellian tails and with the decay $e^{-|x|^{2/(3-\gamma)}}$ known for weak shocks.
3. *Energy hidden in many slow shells.* Not excluded by (4.3) (each shell can carry $C_0P$), and this is why only the logarithmic bound is claimed. It is used nowhere in a stronger form.
4. *An orbit of $(E_n)$ whose energy sits near the cut-off.* Lemma 4.1 excludes that absorption is switched off for longer than $t_0$; the energy per particle is bounded a posteriori.
5. *A limit that is a Maxwellian on a part of the velocity space, or a function with $\hat f'\hat f_*'=\hat f\hat f_*$ only where $b>0$.* Excluded by Lemmas 6.0 and 6.6.

## 4. Additions of this audit (my own; they need a second reader)

**(A) Convergence without exceptional sets.** *Let $f$ be the profile of Theorem 7, with the representative that is continuous in $x$ for almost every $v$. For every $q\ge0$*
$$\int\xi^2(1+|v|^q)\,|f(x,v)-M_\pm(v)|\,dv\to0,\qquad\int|\xi||v|^2\,|f(x,v)-M_\pm(v)|\,dv\to0\qquad(x\to\pm\infty).$$
*Proof.* Work in $s$, $s\to+\infty$. By Fatou's lemma $\int\xi^2f(s,v)dv\le P$ and $\int|v|^pf(s,v)dv\le C_p$, $p>2$, for *every* $s$. (i) $q=0$. By (c) and the moment bounds there are, for $\delta\in(0,1)$ and large $s$, points $s_1\in[s-\delta,s]$, $s_2\in[s,s+\delta]$ with $\int\xi^2|f(s_i,v)-M_+(v)|dv\le\delta$. From $\xi\partial_sf\ge-\alpha f$ and $\alpha\le|v|^\gamma+\Lambda^{\gamma/2}$ we get $f(s,v)\ge e^{-\delta(|v|^\gamma+\Lambda^{\gamma/2})/|\xi|}f(s_i,v)$ with $i=1$ for $\xi>0$, $i=2$ for $\xi<0$. So $\int\xi^2(M_+-f(s))^+\le\int\xi^2M_+\big(1-e^{-\delta(|v|^\gamma+\Lambda^{\gamma/2})/|\xi|}\big)dv+2\delta\to0$ as $\delta\to0$. As $\int\xi^2f(s)\le P=\int\xi^2M_+$, $\int\xi^2|f(s)-M_+|\le2\int\xi^2(M_+-f(s))^+$. (ii) $q>0$: use $q=0$ for $|v|\le B$ and the moment of order $q+3$ for $|v|>B$. (iii) For the second statement use (ii) for $|\xi|\ge r$ and (6.2) for $|\xi|<r$. $\square$

**(B) Kernels that are not products.** Let $\mathsf B(|\mathsf g|,\cos\theta)$ be even in $\cos\theta$ with $|\mathsf g|^\gamma\beta(\cos\theta)\le\mathsf B\le b_1|\mathsf g|^\gamma$, $\beta\ge0$ not zero almost everywhere, and let $|\mathsf g|\mapsto\mathsf B(|\mathsf g|,\cdot)\in L^1(-1,1)$ be continuous on $(0,\infty)$. I went through the proof with such a kernel: the lower bounds use only $\beta$, the upper bounds only $b_1$, $T$ preserves $|\mathsf g|$ and $\cos\theta$, Lemma 6.0 is applied for each $|\mathsf g|$ separately, and in (6.1), 6.4 and 7.1(c) one approximates $\mathsf B$ by functions that are continuous in both variables, uniformly for $|\mathsf g|$ in compact subsets of $(0,\infty)$. I found no obstacle. This is a remark, not a written proof.

## 5. What it answers, and the wording for the sheet

The sheet asks for profiles "for hard spheres, or more generally hard cutoff potentials". In the standard reference (R. Caflisch, B. Nicolaenko, Appendix, (A.4)) hard cut-off potentials in the sense of Grad satisfy $B(\theta,V)\le cV^\gamma|\sin\theta\cos\theta|$, $0\le\gamma\le1$, two-sided bounds of the collision frequency by $(1+|v|)^\gamma$, and continuity in $V$. In the variable $\sigma$ used here, $\sin\theta\cos\theta\,d\theta$ is $\frac14d(\sigma\cdot\hat{\mathsf g})$; so for product kernels this is exactly "$b$ bounded". Theorem 7 therefore covers hard spheres, all inverse power laws $r^{-s}$, $s\ge5$, with Grad's cut-off, and Maxwell molecules with cut-off. It does not cover kernels that are not products (see Section 4(B)), nor angular factors that are only integrable.

*Required corrections of the proposed sheet text.*
- **W1 (scope).** "Hard potentials with angular cut-off" without comment is too much, since many authors require only $b\in L^1$. Say: "$|v-v_*|^\gamma b(\cos\theta)$, $0\le\gamma\le1$, with bounded $b$ (Grad's cut-off)".
- **W2.** "$f>0$ almost everywhere", and "for almost every $x$" for the bounds (essential suprema).
- **W3.** "$f(x,\cdot)\to M_\pm$" needs its meaning: Theorem 5(c) of A2, or 4(A) above.
- **W4.** Under "What remains" add (unless another report of this target settles it): a bound of the density $\rho$ that is uniform in $x$, continuity in $x$ with values in $L^1((1+|v|^2)dv)$ and convergence in this space; Gaussian bounds in $v$; kernels with unbounded $b$; the structure (monotonicity, width, uniqueness, stability). For weak shocks it is not shown that the profile of Theorem 7 is the one of Caflisch and Nicolaenko.
- **W5.** Literature: see Section 6.

*Accepted status line:* "verified … — solved (existence) for hard spheres and for all kernels $|v-v_*|^\gamma b(\cos\theta)$ with $0\le\gamma\le1$ and bounded $b\ge0$, $b\not\equiv0$ (hard potentials and Maxwell molecules with Grad's cut-off): for every Mach number $M>1$ the Boltzmann equation has a shock profile, a mild solution $f>0$ almost everywhere with constant fluxes that tends to $\mathcal M_\pm$ as $x\to\pm\infty$. There is no smallness condition. Open: soft potentials and kernels without cut-off at large amplitude, and the finer structure (uniform bound of the density, pointwise bounds, smoothness, uniqueness, monotonicity, stability)."

*Accepted text of the theorem* (Section 12 of the report with W1–W3):
```latex
\begin{theorem}
Let $0\le\gamma\le1$ and let $b\ge0$ be bounded, measurable and not zero almost everywhere on $[-1,1]$ (Grad's cut-off). Let $M_\pm$ be
Maxwellians on $\mathbb R^3$ with parameters $(\rho_\pm,u_\pm,T_\pm)$ and zero transverse velocity that satisfy the jump conditions,
$u_->0$, $u_-^2>\frac53T_-$. Then the Boltzmann equation $v_1\partial_xf=Q(f,f)$ with the kernel $|v-v_*|^\gamma b(\cos\theta)$ has a
mild solution $f$ on $\mathbb R\times\mathbb R^3$, $f>0$ almost everywhere, with constant fluxes $\int v_1(1,v_1,|v|^2)f\,dv=(j,P,E)$ and
finite total entropy production, such that $f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$ in the following sense:
$\int\psi f(x,v)\,dv\to\int\psi M_\pm\,dv$ for every continuous $\psi$ with compact support in $\{v_1\ne0\}$, and for every $\epsilon>0$
the measure of $\{x\in[y,y+1]:\|f(x,\cdot)-M_\pm\|_{L^1}>\epsilon\}$ tends to $0$ as $y\to\pm\infty$. For almost every $x$ we have
$\int|v|^2f\,dv\le C_0(P/j)^2\int f\,dv$ with $C_0=C_0(\gamma,b)$, which does not depend on the Mach number, and $\int|v|^pf\,dv\le C_p$
for every $p>2$.
\end{theorem}
```

## 6. Novelty and literature
Searches of 22 December 2026: arXiv (7 queries on shock profiles, shock structure and existence for the Boltzmann equation, sorted by date), Crossref, four web searches, and the literature sections of arXiv:2411.00971 and arXiv:2608.23056. No existence theorem for strong shocks was found for any kernel of this class. OpenAlex was not available (daily limit), so I did not repeat the citation search of the audit of A2.
- Weak shocks: R. Caflisch, B. Nicolaenko 1982 (hard cut-off potentials in Grad's sense, $0\le\gamma\le1$; I read the Appendix); T.-P. Liu, S.-H. Yu 2004 (positivity, hard spheres). To be added: T.-P. Liu, S.-H. Yu, *Invariant manifolds for steady Boltzmann flows and applications*, Arch. Ration. Mech. Anal. 209 (2013) 869–997.
- R. Duan, Z. Li, Z. Zhang, arXiv:2608.23056: small amplitude, angular cut-off, $-3<\gamma\le1$, for a binary mixture; by their Remark 1.3 the method also covers a single gas. The citation in A3 is right. Their survey (Section 1.5) names no result at large amplitude for the Boltzmann equation.
- L. Arkeryd, A. Nouri 2000: slab with diffuse reflection, $0\le\beta<2$, $b\in L^1$ with $b\ge c>0$ almost everywhere (they mention $b>0$ almost everywhere and kernels that are not products as straightforward generalizations). The citation is right. Theorem 7 allows zeros of $b$ on sets of positive measure, but needs $b$ bounded.
- Openness: besides the entry quoted in the audit of A2, the problem list *Integro-differential equations in many-particle interacting systems* of the American Institute of Mathematics (Problem 4.3, D. Wynter) asks to construct travelling waves of large amplitude for the Boltzmann equation. It does not restrict the kernel.
- *Positivity.* According to arXiv:2411.00971 (2024) positivity of kinetic shock profiles was known only for hard spheres. So for $\gamma<1$ Theorem 7 gives, as far as I can tell, the first profiles that are known to be positive, even for weak shocks. The sheet may mention this with the words "as far as we know".

## 7. Numerical checks (evidence only, `code_audit_A3/`)
- `check_band.py`: Lemma 3.1, exact in the azimuth, six kernels, $\tau$ from $10^{-6}$ to $1$. (A first version with a grid in the azimuth gave spurious zeros for $\tau<0.01$; the cause was the grid.) `check_pairs.py`: the set $\Sigma'$ and (5.3) for five kernels; no violation. `check_shell_kernel.py`: (4.4) and Step 3 of Lemma 5.1.
- `dsmc_gamma.cpp`: particle simulation of the shock between reservoirs, 10 000 to 106 000 particles, fluxes constant within 2.5 per cent. The first column is the supremum over $x$ and $\lambda$ of $\int_{\lambda\le|v|<4\lambda}|v|^2f\,dv$.

| $\gamma$, support of $b$ | Mach | shell$/P$ | $\sup_x\int\lvert v\rvert^2f/P$ | $\sup_x\int\lvert v\rvert^2\hat f/(P/j)^2$ | energy with $\lvert\xi\rvert<r\lvert v\rvert$ over $rP$, $r=0.4,\dots,0.05$ |
|---|---|---|---|---|---|
| 0, all | 2 / 5 / 20 | 2.14 / 2.35 / 2.39 | 2.24 / 2.45 / 2.49 | 1.10 / 1.02 / 1.00 | 1.4–1.5 / 1.8–1.9 / 1.9–2.0 |
| 1/2, all | 5 / 20 | 2.36 / 2.39 | 2.46 / 2.50 | 1.03 / 1.00 | 1.8–1.9 / 1.9–2.0 |
| 1, all | 2 / 20 | 2.17 / 2.40 | 2.29 / 2.51 | 1.10 / 1.00 | 1.4–1.6 / 1.9–2.0 |
| 0, $\lvert t\rvert\ge0.8$ | 5 | 2.35 | 2.45 | 1.02 | 1.8–1.9 |
| 0, $\lvert t\rvert\le0.1$ | 5 | 2.35 | 2.46 | 1.02 | 1.8–1.9 |

These suprema are close to the values at the end states (for example $\int|v|^2M_+/P\to2.5$ for large Mach numbers), and they hardly depend on $\gamma$ and $b$. The density stays below $1.02\rho_+$. So the simulation agrees with Lemma 4.2 and Proposition 5.2 and shows no loss for $\gamma<1$ or for kernels with zeros.

## 8. Not checked
The books cited for the equality case of the $H$-theorem were not opened. The BGK part of the first report and the parts of A2 that do not enter here (its Lemmas 4.1 and 5.1) were read but not audited again.
