Curated by Paata Ivanisvili

# Second hostile audit (B2) of `constructor_A2.md`: shock profiles of the Boltzmann equation for hard spheres at every Mach number (N183)

**Status: FINAL, 22 December 2026, 05:35 PT (started 05:08 PT, first version 05:31 PT, then a second look at the critical steps: Lemmas 4.1, 5.1, 6.1, Proposition 6.3, 7.5, 7.6, 8.2–8.5).**

**Objects.** `constructor_A2.md`, md5 c901abeb73a17991e7e731b71d69dcaa (as assigned), read completely, from Section 8 backwards. From `constructor_A.md`, md5 64828a200904bbf791d64a00c727ae0e: Section 3 (3.1–3.3, 3.5) and Lemma 4.1. No `blind_*` file, no other audit report and no `AUDIT.md` of the target was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 5** (positive mild shock profile for hard spheres, every Mach number $>1$) | **VALID** |
| Section 8 (choice of the piece, end states, return to $x$) | **VALID** |
| Proposition 7.1 (profiles of the truncated equations) | **VALID** |
| Section 3 (3.1–3.3, 3.5) and Lemma 4.1 of `constructor_A.md`, as used here | **VALID** |
| Lemma 6.1, Lemma 6.2, Proposition 6.3 (compactness) | **VALID** |
| Lemma 6.4 (no entropy production) | **VALID WITH FIXES** (reference; a proof is given in Section 5.4) |
| Lemma 6.5 ($L^1$ convergence), Lemma 6.6 (positivity) | **VALID** |
| Lemma 5.1 (moments of order $7/2$) | **VALID** |
| Lemma 4.1 (energy bound $\int\lvert v\rvert^2f\le C_0P$) | **VALID** |
| Proposed sheet text | **VALID WITH FIXES** (F1, F2: the sense of convergence must be stated; list of what remains) |

I looked for a fatal error in every step and found none. All displayed formulas were re-derived. The fixes concern one reference and the wording for the sheet.

---

## 2. Section 8 (limit of the truncated profiles)

*8.1.* $U_f(s)=\int_s^{s+1}u$, $u=j/\rho\in(0,a]$, is continuous and passes to the limit by dominated convergence, since $\rho_k\to\rho\in[j^2/P,\infty)$ almost everywhere. $U_{f_n}(\mp\infty)\to u_\mp$. Correct.

*8.2.* Negation with $S_0=k$, $\delta_0=1/k$, $n_1=k$; the limit has $D=0$ by Lemma 6.1 and Fatou, so it is $M_-$ or $M_+$ by Lemma 6.4, and $U_f(0)=u_\mp$. Contradiction to $|U_f(0)-u_\pm|\ge\vartheta$. Correct. Note that the number $\delta_0$ comes from compactness and is uniform in $n$ and in the position; this is what excludes infinitely many pieces.

*8.3.* At most $H/\delta_0$ bad points with mutual distance $2S_0$; outside of $\hat B_n$ the function $U_{f_n}$ is $\vartheta$-close to exactly one of $u_\pm$ on each component. Among the long components the first has type $-$, the last type $+$; so there are two consecutive long ones of types $-,+$, and the distance between them is bounded, because it consists of at most $m_0$ bad intervals and of components of bounded length. The limit satisfies $|U_f-u_-|\le\vartheta$ on $(-\infty,0)$ and $|U_f-u_+|\le\vartheta$ on $(L,\infty)$, $\vartheta<\frac14(u_--u_+)$. *So the limit cannot be constant, and a loss of the transition to infinity is impossible.* Correct. The case that the profile breaks into several pieces $M_-\to M_+\to M_-\to\dots$ is covered (entropy forbids $M_+\to M_-$ in the limit, but this is not even needed).

*8.4.* Translates of the limit are in $\mathcal X_H$ (the class is translation invariant), the entropy production on bounded windows tends to 0, so every sequence has a subsequence that converges to $M_-$ (left) or $M_+$ (right); the type is fixed by $U_f$. The functions $a_\psi(s)=\int\xi\psi f\,dv$ converge for *every* $s\to\pm\infty$, because their oscillation on bounded windows tends to 0 (Step 5 of Proposition 6.3). Correct.

*8.5 (formulations in $s$ and in $x$).* $x(s)=\int_0^sds'/\rho$ is Lipschitz (constant $a/j$), strictly increasing, with $x'>0$ almost everywhere because $\rho<\infty$ almost everywhere, and onto $\mathbb R$ because $\int_s^{s+1}ds'/\rho=U_f(s)/j\to u_\pm/j>0$. A strictly increasing absolutely continuous function with $x'>0$ almost everywhere has an absolutely continuous inverse; so null sets correspond, $s'(x)=\rho$, and absolute continuity of $f(\cdot,v)$ passes to $x$. $Q^+(f,f)=\rho g$, $\nu(f)f=\rho\alpha f$. $\rho\in L^1_{loc}(dx)$. The entropy production is $D\,ds=\frac14\iiint\dots dx$. Correct. $\rho$ may be unbounded; nothing in the proof uses a bound.

---

## 3. Proposition 7.1 (existence for the truncated equations)

*7.1.* (a) The moments of nonnegative measures on $V_n$ with fluxes $J$ form a compact subset of the open moment cone: a separating functional $b$ would give $b\cdot J=\int\xi\,b\cdot\varphi\,df=0$, but $b\cdot J>0$ for $J$ in the open cone. Correct; this is where $c_0>0$ (i.e. $E/j>a^2$) enters. (b) (7.1) re-derived: $v'=v+|y|\sin\frac\theta2\,\omega$; the average over the azimuth is a contraction of $L^{p'}(S^2)$, the change of radius costs $(\sin\frac\theta2)^{-3/p'}$, integrable against $\sin\theta\,d\theta$ iff $p<3$. (c) The Fourier multiplier of the spherical mean is $\frac{\sin R|k|}{R|k|}$; bounded in $H^1(dx\,dR)$ for $R\ge\epsilon$; the second factor $\mathbf 1_V(v_*')$ is treated by trigonometric polynomials. Correct.

*7.2 (finite systems, correction $b^N$).* The averaged system loses the exact conservation laws by $O(\epsilon_N)$; the correction is attached to the smooth and strictly positive term $\kappa_nE_N[M_n[f]]$, so the gain stays positive for large $N$. $b^N$ is determined by a matrix that is bounded below by $c\,\kappa_n$; it is $C^1$ in $f$ with derivative $O(\epsilon_N)$. Hypotheses (3.1), (3.2) of the first report hold: (3.1) because $J$ is in the *open* cone and the cones generated by the values of $\varphi^N$ converge. Correct.

*7.3.* $f\ge c$ from (7.2). $h_N'\le-\frac{\kappa_n}n|h_N|+C$ on $\mathbb R$ forces $|h_N|\le C$; hence $\int f\log f\le C$ on average over unit intervals and, by the one-sided Harnack inequality $\xi^Nf'\ge-3nf$, at every $s$. Then $\|f\|_{5/2}\le C(L)+\frac C{\log L}\sup\|f\|_{5/2}$. Constants independent of $N$. The compactness statement is correct (strong $L^2$ convergence for every $s$ comes from the integral equation (7.2) and the compactness of the gain).

*7.4.* A constant regular orbit satisfies $f=M_n[f]$. Exactly two equilibria for large $n$: compactness (Proposition 6.3 with $H=0$) and the inverse function theorem at $M_\pm$, where $D\Psi$ is invertible ($u_\pm\ne u_*$). Every nonconstant regular orbit goes from $M_-^n$ to $M_+^n$. Correct.

*7.5.* (7.3) re-derived: the linearized operator is $-\frac1{4\rho_M}\iiint b_nMM_*(y'+y_*'-y-y_*)^2-\kappa_n\int(q-\Pi q)^2/M$; on the tangent space ($\int\xi^N\varphi^Nq=0$) the hydrodynamic part $\Pi q$ is controlled by $q-\Pi q$, because $\int\xi\varphi\otimes\varphi M$ is invertible. The extension to functions that are not nonnegative is needed only for the fixed point argument; $f^-$ is supported where $|f-M|\ge c$, so the change is Lipschitz with constant $O(r_0)$. Existence, positivity and uniqueness of $M^N$, uniqueness of orbits in the ball, and *hyperbolicity* (no eigenvalue $i\omega$, by taking the real part of the scalar product with $\bar q/M$) are correct and uniform in $N$.

*7.6 (topology).* If $(E_n)$ had only constant orbits, then for large $N$ the finite system would have only the two rest points as orbits in $\mathcal K$. *Orbits that touch the boundary:* an orbit in $\mathcal K$ (for all times) lies in the interior: at a face $f_k=0$ with $\xi_k<0$ it would leave $\mathcal K$ immediately, at a face with $\xi_k>0$ it would come from outside. *More than two rest points* are excluded for large $N$ by the same compactness argument. *Exit set:* seen from the point $y=(g_k/\xi_k)$, which has the signs of $\xi_k$, the exit faces are exactly the visible ones; the retraction $r(z)=y+t(z)(z-y)$ is continuous, maps into the exit set and fixes it. So $H_*(\mathcal K,\mathcal K^-)=0$, and by Ważewski $H_*(\mathcal K,\mathcal K\setminus Z)=0$. The set $A$ of points attracted by $M_-^N$ is compact, and near it $\Phi=\pi\circ\phi^{t_0}$ vanishes exactly on $A$ and has degree $\pm1$ on a disc in the unstable space; so $H_k(O,O\setminus A)\ne0$. Contradiction. I checked in particular that $A$ and $Z'$ are closed (a limit of points of $A$ in $Z'$ would produce a third orbit in $\mathcal K$), and the degenerate cases $k=0$. Correct. In other words: the index of the pair is trivial, and it cannot be the sum of two spheres.

*Test on a finite model* (`dvm_index.py`, hard discs on a velocity lattice, 120 random flux vectors): in the 112 cases in which hypothesis (3.1) holds there are exactly two Maxwellians, and $\dim W^u(M_-)-\dim W^u(M_+)=1$ in every case, for the collision operator and for the BGK term; in the 8 cases with one Maxwellian (3.1) fails. So hypothesis (3.1) cannot be dropped, and the index count is what the argument requires.

---

## 4. Lemma 4.1 and Lemma 5.1

*Lemma 4.1, mechanism.* Re-derived. (A) $\alpha(v)\ge|v_\perp|$ by convexity and axisymmetry. (B) $\sigma_1$ is uniform, so the new $\xi'$ has the density $1/|\mathsf g|$ on an interval; the collision rate $|\mathsf g|$ cancels it. So the energy emitted into $|\xi'|<r|v'|$ and still present at a given place is at most
$$\iint f\hat f_*\int_0^\infty\!\!\int\sup_{w\le\sqrt S}\frac{w^2}{|\eta|}e^{-cwt/|\eta|}\mathbf 1_{|\eta|<rw}\,d\eta\,dt\le\frac{20r}c\sup\int|v|^2f .$$
The constant in $\int_0^\infty\beta\,dt\le\frac{10r}c$ was checked numerically: the exact value is $2.14\,r/c$. The estimate is linear in $r$ and *absolute*. The rest has $|v|^2\le\xi^2/r^2$ and is bounded by $P/r^2$. The a priori finiteness of $\sup_s\int|v|^2f$ is given for regular orbits.

*States near $|v|=n$.* (3.7): $|v'|^2=\frac S2+Rz$, $R=|\mathsf c||\mathsf g|\le\frac S2$, $z$ uniform; $\tau\ge\frac12(d+d_*)$. If the average of $A=\int d\,\hat f$ is small on an interval $I$, then most particles have $|v|\approx n$ and $|\xi|<\frac n4$; the pairs with transverse angle in $[\frac\pi3,\frac{2\pi}3]$ (probability $\frac13$) have $|\mathsf g|\ge0.57n$, $|\mathsf c_\perp|\ge0.28n$, and at least a fixed part of the allowed $\sigma$ produces $|\xi'|+|\xi_*'|\ge0.05n$. This momentum flux must be at most $2P$, whereas the energy flux forces $\int(n^2-|v|^2)f\ge n^2j^2/4P$ (Cauchy–Schwarz). So $|I|\le CP^2/(n^2j^2)$. All numbers checked; the constant in (4.3) contains $e^{-120}$, which is absolute. Test over random pairs, $n=20,100,1000$: the left side of (4.3) divided by $\tau n^2$ stays above $2\cdot10^{-6}$, uniformly in $n$. Correct.
*Conclusion.* The three contributions (a), (b), (c) re-computed; (b) uses that the time $t_0=O(n^{-2})$ beats the factor $\log n$ from $\int_{1/n}^nd\eta/\eta$. The bracket is at most $\frac12$ for an absolute $r$. Correct.

*Lemma 5.1.* $\frac2S\int_0^S\Phi=\frac89\frac{(S-b)_+}S\Phi(S)$ for $\Phi=(y-b)_+^{5/4}$; the mean over $|z|\le\tau$ is not larger than over $|z|\le1$ by convexity. The loss dominates with $-\frac1{18}|\mathsf g|\tau\varphi(v)$ and $\tau\ge\frac38$ on at least half of the partners. $\Psi'\le-c\mathcal L+C_J$ with $|\Psi|\le\mathcal L$; a bounded solution on $\mathbb R$ has $|\Psi|\le C_J/c$ (growth backwards, respectively forwards). Correct, uniform in $n$ up to $|v|=n$. The pointwise inequality was also tested on random pairs. *Consequence:* no mass, momentum or energy flux is lost at $|v|\to\infty$: $\int_s^{s+1}\int_{|v|>B}|v|^3f\le C_JB^{-1/2}$.

---

## 5. Section 6 (compactness)

*5.1 Lemma 6.1.* $T$ is a measure-preserving involution of $\{v\ne v_*\}$; $\chi(|\mathsf g|,S)$ is invariant and keeps the measures away from the diagonal, so $T_\#m_k\to T_\#m$. The dual formula for the relative entropy of finite measures is lower semicontinuous. $\mathcal H(m|T_\#m)<\infty$ gives $m\sim T_\#m$, hence $w_\chi\mu\sim Q_\chi^+(\mu,\mu)$. If $\mu$ is not a Dirac mass, $\mu\sim\mu_1=Q^+_{\bar\chi}(\mu,\mu)$, a mixture of uniform measures on spheres of positive radius, and $\mu\sim Q^+_{\bar\chi}(\mu_1,\mu_1)$. For two spheres the map $\Theta$ is analytic on a connected manifold and has rank 3 somewhere: re-derived ($\sigma$-derivatives span $\sigma^\perp$; the derivative along $\tau\in T_v\Sigma_1$ has the $\sigma$-component $\frac12\tau\cdot(\sigma+\mathsf g/|\mathsf g|)$). So the image measure has a density. Correct, also for identical or touching spheres (the diagonal has codimension $\ge2$). *Tried counterexamples:* measures on a plane, on a line, a Dirac mass plus a density, two Dirac masses: all of them have $\mu\not\sim Q^+(\mu,\mu)$. Mass on $\xi=0$ therefore costs infinite entropy production in the limit; the divergence is only logarithmic (Section 7.2), but this is enough for a qualitative argument.

*5.2 Lemma 6.2.* $A(\mathcal U)\ge\frac r{16}c_U\rho_k$; $B(\mathcal U)\le\frac{C\epsilon^2}{r^3}C_0P\rho_k$, because $v_*'$ is uniform on a sphere of radius $\frac{|\mathsf g|}2\ge\frac r4$; Jensen's inequality for $A\log\frac AB-A+B$. So $D\ge c\,\log\frac c{\epsilon^2}$ for every $\epsilon$. Correct. The energy bound of Lemma 4.1 is used.

*5.3 Proposition 6.3.* Step 1: the variation in $s$ of $\int\xi\psi f_k$ is bounded, because the gain is controlled by the equation itself; Helly gives vague convergence on $\{\xi\ne0\}$ for *every* $s$. Step 2(i), *densities that blow up:* on a set of $s$ of positive measure with $\rho_k\to\infty$ the gas is cold ($\int|v|^2\hat f_k\to0$; here Lemma 6.1 is not even needed). If fast particles are present, Lemma 6.2 gives $D_k\to\infty$; if not, the energy flux $E$ is not carried. Both are impossible. Step 2(ii), *concentration at $\xi=0$:* by Lemma 6.1 the limit would be $\delta_0$, and then the momentum flux $P$ is not carried. The choice of a point $s$ in the upper limit of sets of measure $\ge\frac{\epsilon_1}2$ is legitimate, because the vague limit exists for every $s$ along the fixed subsequence. Step 3: $(\rho_k)$ is Cauchy in measure (this is what "hence" stands for), and the limit is $f(s,\{\xi\ne0\})$. Step 4: fluxes by the $7/2$ moments; a Dirac mass has $E=P^2/j$, which is excluded by $c_0>0$. Step 5: the gain is equi-integrable in $s$ by $f'f_*'\le L\,ff_*+\frac L{(L-1)\log L}(f'f_*'-ff_*)\log\frac{f'f_*'}{ff_*}$. For type (II) the integrability of the gain on $\{\xi\ne0\}$ follows from the equation and positivity (Tonelli). Correct.

*5.4 Lemma 6.4.* Correct, but the case of functions that are only in $L^1$ should not rest on a general reference (F3). *Short proof (mine).* Let $\hat f$ be a probability density with finite second moment and $\hat f'\hat f_*'=\hat f\hat f_*$ almost everywhere. Then $\hat f\hat f_*$ depends only on $v+v_*$ and $|\mathsf g|$, so $\iint\hat f\hat f_*\,\mathsf g\wedge(\nabla_v-\nabla_{v_*})\Phi\,dvdv_*=0$ for test functions $\Phi$, and by a cut-off also for $\Phi=\phi(v)$ and $\Phi=\phi(v)v_{*k}$, $\phi\in C_c^\infty$. The first choice gives $\int\hat f\,(v-U)\wedge\nabla\phi=0$, $U$ the mean velocity: $\hat f$ is radial about $U$. Take $U=0$ and $\int v_iv_k\hat f=T\delta_{ik}$. The second choice gives $e_k\wedge\int\hat f\,(v\phi-T\nabla\phi)\,dv=0$ for $k=1,2,3$. A vector that is parallel to $e_1$, $e_2$ and $e_3$ is $0$; so $T\nabla\hat f+v\hat f=0$ in the sense of distributions, and $\hat f$ is a Maxwellian. $\square$

*5.5 Lemma 6.5.* $\|w\hat f_k-Q_\chi^+(\hat f_k,\hat f_k)\|_1\to0$ from the relative entropy; two gain operators in a row are a continuous function of $(z_1,\dots,z_4)$ with values in $L^1$, integrated against $\hat f_k^{\otimes4}$, which converges narrowly; so they converge in $L^1$. The passage from the truncated to the full statement (choice of $\chi^0,\delta_0$, then $\chi,\delta$) is correct.
*5.6 Lemma 6.6.* $\{\hat f>0\}$ is closed under collisions up to null sets. The density of $v'$ for fixed $v$ is at most $Cr/|v-y|$ (checked numerically as well); a density point gives a full ball, and a ball of radius $r_1$ gives one of radius $\sqrt2r_1$. Correct.

*5.7 What is left if one of the last two lemmas fails?* They enter only at the end of 8.4 and 8.5. Without Lemma 6.5: existence of the profile, constant fluxes, finite entropy production, and convergence to $M_\pm$ in the sense that every sequence $s_k\to\pm\infty$ has a subsequence with $f(s_k+s,\cdot)\,dv\to M_\pm dv$ narrowly for almost every $s$, and $\int\psi f\,dv\to\int\psi M_\pm dv$ for $\psi\in C_c(\{\xi\ne0\})$; only "in $L^1(\mathbb R^3)$" is lost. Without Lemma 6.6: only "$f>0$ almost everywhere" is lost; $f\ge0$, $f\not\equiv0$ remains.

---

## 6. Answers to the points that I was asked to attack

| Point | Result |
|---|---|
| loss of mass, momentum, energy at $\lvert v\rvert\to\infty$ | excluded by Lemma 5.1, uniformly in $n$ |
| concentration at $\xi=0$ | excluded by Lemma 6.1 and the momentum flux |
| densities that blow up | possible only on sets of small $s$-measure; the limit has $\rho<\infty$ almost everywhere. A bound for $\rho$ is not proved and not claimed |
| splitting into pieces; constant limit | 8.2, 8.3: finitely many pieces; the chosen piece has $U_f$ near $u_-$ on the left and near $u_+$ on the right |
| correction $b^N$ | small, smooth, attached to a positive term; correct |
| orbits that touch the boundary; more rest points; hyperbolicity | 3.1 of the first report; 7.6; 7.5; correct |
| uniform energy bound with cut-off | the claim on "frozen" states is correct; the momentum flux and the energy flux exclude them on intervals longer than $O(n^{-2})$ |
| Lemmas 6.1, 6.2 | correct |
| Lemmas 6.5, 6.6 | correct; if one fails, see 5.7 |
| $s$ and $x$ | correct, although $\rho$ may be unbounded |

*Would the method prove something false?* I applied it to cases in which there is no profile. If $E/j>\frac{25}{16}a^2$, there is no Maxwellian with fluxes $J$, and the index argument gives no orbit (trivial index, empty invariant set). If $E/j=\frac{25}{16}a^2$ (Mach number 1), there is one degenerate rest point, and hyperbolicity fails, as it must. For velocity lattices with fluxes that violate (3.1) there is one Maxwellian and no profile. For soft potentials (A) and Lemma 5.1 fail. So the hypotheses are used where they have to be.

---

## 7. Numerical tests (evidence only; code in `code_audit_B2/`)

*7.1 Inequalities* (`inequalities.py`): (3.7), (4.1), (4.3), the inequality behind Lemma 5.1, $3(A-B)^2\le(2A+4B)(A\log\frac AB-A+B)$ and the density bound in Lemma 6.6, on random and on extreme configurations ($|v|\approx n$, $|\xi|\approx\frac1n$). No violation beyond the Monte Carlo error (in one of 4500 trials for (3.7) the sampled $p_n$ exceeds the band of $3.5$ standard deviations by $8\cdot10^{-5}$).

*7.2 Entropy production* (`entropy_production.py`, Monte Carlo for $\mathcal D$): half of the mass in $|\xi|\lesssim\epsilon$: $1.47,\,2.71,\,3.84,\,5.05,\,6.11$ for $\epsilon=0.1,\,0.03,\,0.01,\,0.003,\,0.001$, i.e. like $\log\frac1\epsilon$; $5\%$ of the mass: $0.025$ to $0.358$; all mass: like $\epsilon^{-2}$. Cold gas of density $\epsilon^{-2}$ and temperature $\epsilon^2$ crossed by a fast beam of density 1: $D=11,\,28,\,46,\,58$ for $\epsilon=0.3,\,0.1,\,0.03,\,0.01$. This is what Lemmas 6.1 and 6.2 say.

*7.3 Shock profiles of a finite system* (`dvm_shock.py`): hard discs on a square velocity lattice (64 to 144 velocities, up to 7524 collisions with exact conservation laws) with the additional term $\kappa(M[f]-f)$ as in $(E_n)$, in the mass coordinate.

| Mach number | rest points with flux $J$ | $\dim W^u(M_\mp)$ | profile | entropy flux | $\sup\int\lvert v\rvert^2f/P$ |
|---|---|---|---|---|---|
| 2.8 | 2 | 16, 15 | found, positive | $-4.690\to-6.021$ | 1.63 |
| 4.5 | 2 | 25, 24 | found, positive | $-5.68\to-9.86$ | 1.67 |
| 6.4 | 2 | 36, 35 | found, positive | $-6.52\to-14.37$ | 1.70 |

The profiles are approximate: first order upwind differences on a finite interval, the iteration was stopped after 80 steps with residuals $2\cdot10^{-6}$, $1\cdot10^{-7}$, $3\cdot10^{-8}$, the fluxes are constant up to a relative error of $10^{-4}$, and the entropy flux is decreasing up to an error of $2\cdot10^{-5}$. These Mach numbers are far outside of the range of weak-shock theory. The energy bound of Lemma 4.1 (here in dimension 2) holds with a constant that does not grow with the Mach number.

---

## 8. Literature and novelty

*Searches (05:17–05:30 PT):* arXiv (8 queries: Boltzmann, shock profile, large amplitude, strong shock, arbitrary Mach number, stationary Boltzmann equation in a slab, heteroclinic), OpenAlex by title and full text, works since 2022 that cite Caflisch–Nicolaenko 1982, Liu–Yu 2004 and Métivier–Zumbrun 2009. In addition the newest entries (June 2025 to 20 December 2026) of arXiv in math.AP on shocks, kinetic equations, stationary Boltzmann equation and travelling waves. Existence papers of 2024–2026 (arXiv:2411.00971 non-cutoff kernels, arXiv:2402.01581 Landau equation, arXiv:2608.23056 mixtures) are for small amplitude. The papers of November and December 2026 on strong shocks of hard spheres (arXiv:2611.20302, 2611.31996, 2612.01790, 2612.19447, and a preprint with DOI 10.21203/rs.3.rs-11882906/v1) are numerical; they contain no existence statement. **Verdict: Theorem 5 is new as far as I can tell.**

*Known ingredients, to be credited:* mass coordinate and compactness from the entropy production for the stationary equation in a slab with hard forces and large data, without truncation of small $\xi$ (Arkeryd, Nouri, Ann. Fac. Sci. Toulouse Math. (6) 9 (2000), no. 3, 375–413; read: abstract, introduction, statement; the class of tools is the same, which supports the compactness part); moment gain for hard spheres (Povzner, Desvillettes, Wennberg, Bobylev); smoothing of the gain term (Lions); the topological argument (Ważewski, Conley). New: the energy bound of Lemma 4.1, the dichotomy of Lemma 6.1, the existence scheme with fixed fluxes on the whole line.

---

*Quotations checked:* arXiv:1607.03028, Section 1.3: "the 'structure problem' [...] of proving existence of large-amplitude Boltzmann shocks, is one of the fundamental open problems in the theory" (the text quotes this correctly). L. Arkeryd, *On the Boltzmann equation. I*, Arch. Rational Mech. Anal. 45 (1972), no. 1, 1–16 exists as cited; I could not check there the statement on the equality case, hence F3.

---

## 9. Is N183 answered? Required fixes, accepted wording

The source asks for "existence and structure of large-amplitude Boltzmann shocks". The sheet: "Prove that shock profiles exist for shocks of arbitrary (large) amplitude, i.e. at every Mach number $M>1$, and describe their structure", for hard spheres "or more generally hard cutoff potentials". Theorem 5 answers the existence question completely for hard spheres. The finer structure and other kernels stay open. I accept "**solved (existence, hard spheres)**", not "solved" without this scope.

**Required fixes**
- **F1 (sheet text).** "$f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$" needs its meaning: *in $L^1(\mathbb R^3)$, in measure with respect to $x$ (for every $\epsilon>0$ the measure of $\{x\in[y,y+1]:\|f(x,\cdot)-M_\pm\|_{L^1}>\epsilon\}$ tends to $0$ as $y\to\pm\infty$), and $\int\psi f\,dv\to\int\psi M_\pm dv$ for all $\psi\in C_c(\{v_1\ne0\})$*. "$\sup_x$" must be "for almost every $x$". The fluxes are constant for almost every $x$.
- **F2 (sheet text, "What remains").** Add: a bound for the density $\rho(x)$ and pointwise bounds for $f$; convergence for every $x$; hard cut-off potentials other than hard spheres; the width and shape of the profile.
- **F3 (Lemma 6.4).** Give a precise reference (theorem and page) for the equality case for functions that are only in $L^1$, or add the short proof in 5.4. (No gap: the proof in 5.4 is complete, and it uses only the finite second moment.)

**Optional**
- O1. Step 3 of Proposition 6.3: add "so $(\rho_k)$ is a Cauchy sequence in measure".
- O2. Step 2(i): $\int|v|^2\hat f_k\le C_0P/\rho_k\to0$ gives $\mu=\delta_0$ at once.

**Accepted wording for the head of the sheet**

> verified (passed hostile audit and blind reconstruction) --- **solved for hard spheres (existence)**: for every pair of Maxwellians that satisfies the jump conditions with Mach number larger than 1, without any smallness, the Boltzmann equation $\xi_1\partial_xf=Q(f,f)$ for hard spheres has a positive mild solution on $\mathbb R\times\mathbb R^3$ with constant fluxes of mass, momentum and energy and finite entropy production that tends to $\mathcal M_-$ as $x\to-\infty$ and to $\mathcal M_+$ as $x\to+\infty$ (in $L^1(\mathbb R^3)$, in measure with respect to $x$). The energy density is at most an absolute constant times the momentum flux. Open: other hard cut-off potentials, uniqueness, regularity, monotonicity, stability, and bounds for the density of strong profiles.
