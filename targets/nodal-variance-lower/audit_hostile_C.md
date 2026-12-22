Curated by Paata Ivanisvili

# Hostile audit of `constructor_A3.md` (Theorems C and C′: the number of small nodal components)

Audit 22 December 2026, 00:15 PT – (final time at the end). Audited version: `constructor_A3.md`, md5 `7c4bcf536e76d9cc27965a18b9317c82` (23:58 PT, 21 December 2026). No `blind_*` file was read. Code: `code_audit_C/` (no verdict depends on it).

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 3.1 (local functional $\psi_x$) | VALID |
| Lemma 4.1 (modes: size, convergence, decay, cross-correlations) | VALID |
| Lemma 5.1, Corollary 5.2 (stability in the mean) | VALID |
| Lemma 6.1 (decay of the correlations of the chaos components) | VALID |
| Lemmas 7.1–7.3 (a non-degenerate chaos component of order $q\ge6$) | VALID |
| **Theorem C:** $c\,n^2\le\operatorname{Var}N_\rho(f_n)\le Cn^2(\log n)^5$ for fixed $\rho>2j$ | **VALID** |
| **Theorem C′:** $\operatorname{Var}N_\rho(R;F)\ge cR^2$ | **VALID** |
| Sheet text (Section 15) | VALID WITH FIXES (G1, G2: wording) |
| Novelty | new as far as I can tell (Section 5) |

The exact power of $\log n$ was left open by the constructor. It can be settled up to one constant: **the upper bound holds with $\log n$ in place of $(\log n)^5$, and $\operatorname{Var}N_\rho(f_n)/(n^2\log n)\to b_4(\rho)^2$** (Section 3; statement and proof are mine and need a second reader before use on a sheet).

## 1. Fixes

**G1 (Section 15, proof in brief).** "the part of order $q\ge5$ has a variance $\sim v_qn^2$": with the $v_q$ of Lemma 7.2 it is $\sim8\pi v_qn^2$. Write "$\sim8\pi v_qn^2$", or "a variance asymptotic to $v_qn^2$ with a constant $v_q\ge0$ that is computed from …".

**G2 (Section 15, theorem).** "So the small components fluctuate as the Bogomolny–Schmit heuristics predicts" says too much: the heuristics is about all components and predicts $bn^2$ and a Gaussian limit. Replace by "So for the components of diameter $O(1/n)$ the variance has the order $n^{2+o(1)}$. Nothing follows for $\operatorname{Var}N(f_n)$: the constants depend on $\rho$, and the number of the other components (at most $Cn^2/\rho$) is not controlled."

*Cosmetic (no result is affected):*
**G3.** Lemma 4.1(a): for $k=0$ the bound $C^k/k!$ equals $1$; write $C^{k+1}/k!$.
**G4.** Section 9, condition (5): $\|\cdot\|_{C^2}$ is a supremum of components, so $|\partial_t(v-v')|\le\sqrt2\,\varepsilon$; write $\le2\varepsilon$ twice in (5). The probability estimate is unchanged.
**G5.** Section 11, table: the values for $\rho=6$ are $15$–$20$ per cent too high. My computation with interpolated zero crossings gives for $\operatorname{Var}N_\rho/n^2$, $\rho=6,8,12,20$: $n=20$ (2000 samples): $0.081,0.109,0.112,0.120$ (standard error $3$ per cent); $n=40$ (800 samples): $0.075,0.108,0.111,0.123$ ($5$ per cent); $n=80$ (300 samples): $0.074,0.107,0.109,0.119$ ($8$ per cent). Diameters measured on grid points are too small, which probably explains the difference. The conclusion "no visible growth" is the same. These numbers should not go on a sheet.
**G6.** Section 13: add F. Grotto, *The missing central limit theorems for local functionals of Berry's random wave model*, arXiv:2606.06489 (2026): orders of the variances and limit theorems for all chaos components of $\int f(F(x))dx$, functions $f$ of the value at one point. It does not touch the novelty.

## 2. What was checked

**2.1 The functional.** $\int\psi_x=N_\rho$ exactly, because $\int_{\mathbb X}\mathbf 1\{x\in\operatorname{int}\gamma\}dx/|\operatorname{int}\gamma|=1$. Only curves in $\overline{B(x,\rho_n)}$ enter. $\psi_x$ is bounded by Faber–Krahn (nested curves have different nodal domains just inside them). For $\rho<2j$ there are no small components (Faber–Krahn and isodiametric inequality), so $\rho>2j$ is the right condition.

**2.2 Modes (Lemma 4.1).** I redid (c): $\mathcal Q\in[0.95,1.05](n+\frac12)^2$ on $[\theta_1,\frac\pi2]$ for $k\le c_5\sqrt n$; $\Sigma=w^2+w'^2/\mathcal Q$ is constant up to the factor $e^{0.11}$; the constant $\frac14$ in (4.1) comes out as $0.34$; the normalization $\int_0^\pi w^2=\frac2{2n+1}$ gives $\Sigma\asymp1/n$; the mass on $[0,\theta_1]$ is at most $\frac1{4n}$ if $c_5$ is small. (d): $2r_0\le D/4$, $\bar d(z,y)\ge\frac34D$, orthogonality on circles; correct, uniformly in $n\in[n_0,\infty]$ and for $D$ up to $\pi\nu_n/2$. `modes.py`: $\|\mathcal R\|_{HS}\le2.3\,mD^{-1/2}$ in all cases tested ($n=60,200,\infty$).

**2.3 Stability (Lemma 5.1).** The probabilities of the four bad events are $\varepsilon$, $Q_1^2\varepsilon^{1/4}$, $\varepsilon^{1/4}$, $Q_1^4\varepsilon^{1/2}$ with $Q_1=2\varepsilon^{-1/40}$, together $\le C\varepsilon^{1/5}$: correct. The threshold $\operatorname{diam}\gamma=\rho_n$ is handled by (4): at a pair of points that realizes the diameter the curve is orthogonal to the geodesic, so four functionals of the field vanish on a set of pairs of codimension $1$ in dimension $4$; the joint density is bounded because the plane wave functionals $1,\xi_2,e^{i\ell\xi_1},\xi_2e^{i\ell\xi_1}$ are independent on the circle. The base point: $|u(x)|>\varepsilon^{1/4}$. The correspondence $\gamma\mapsto\gamma'$ is a bijection in both directions, since (2) and (4) are imposed on $u$ and give the needed gap for $u'$. Corollary 5.2 uses the independence of $f^x_{<M}$ and $f-f^x_{<M}$, which holds because the $\zeta_i^x$ are independent.

**2.4 Decay (Lemma 6.1).** Truncation at $m\approx\log D$ costs less than any power of $D$, since $(C^m/m!)^{1/10}$ beats $e^{-Am}$; the inequality $|\mathbb E\Phi(X)\Phi'(Y)|\le\tau^q\|\Phi\|\|\Phi'\|$ is applied with $\tau=CmD^{-1/2}$. Correct and uniform in $n$.

**2.5 Positivity (Section 7), the main point.**
- (7.1): with $M=\max|i_l|$ the variable $\psi^{(M)}$ depends only on $\zeta_i$, $|i|<M$, so it is orthogonal to ${:}\zeta_{i_1}\cdots\zeta_{i_q}{:}$. Hence $|A_I|\le C_q\epsilon_M$ and $\sum|A_I|<\infty$.
- Lemma 7.1: rederived, including the factor $1/q!$ and the reality condition $\zeta_i^x=\overline{\zeta_i^x}$.
- Lemma 7.2: $\kappa_q\in L^1$ for $q\ge5$, so $\mu_q$ has a continuous density. Near the resonant point $\theta^*$ the map $s$ has rank $2$ at suitable zeros of $s$ (this needs $q\ge4$), so the density at $0$ is at least $c\,b_q^2/q!$. Correct. *This is the strict positivity after localization:* the value of the kernel $\Psi_q$ at a single resonant configuration decides, and no cancellation is possible because $|\Psi_q|^2\ge0$ is integrated.
- Lemma 7.3, Step 1: $w=\cos(y_1+\phi)$ is not in the Cameron–Martin space ($\sum w_i^2=\infty$), so the truncation is needed. $|G_m(T)|\le C\exp(5m(\operatorname{Im}T)^2)$; the super-exponential smallness on the real diameter beats $e^{CT_0^2m}$ after the two-constants theorem with a fixed exponent $\omega>0$; the Taylor coefficients converge by (7.1); the mean over $\phi$ keeps the $\binom q{q/2}$ balanced terms. The coefficient $b_q/(2^q((q/2)!)^2)$ is right.
- Step 2: $\nu(0)>0$ by the support theorem applied to $J_0(|y|)$; for $|g|+|\nabla g|\le T/10$ no closed curve survives (tangent parallel to $e_1$ at the highest point). Correct.
- Step 3: a non-constant entire function that is bounded on $\mathbb R$ is not a polynomial. Correct. So $b_q\ne0$ for infinitely many even $q$, in particular for some $q\ge6$.
- *Independent exact test of the mechanism* (`check_b4.py`): for the nodal length and for the number of critical points $\nu(T)$ is explicit. I get $b_2=0$ in both cases, as it must be, and $b_4=-\frac{\sqrt2}8$, $b_4=-\frac{\sqrt3}{9\pi}$. With the asymptotics of Section 3 below the variances are $b_4^2n^2\log n=\frac1{32}n^2\log n$ and $\frac1{27\pi^2}n^2\log n$. These are the theorems of Wigman (2010, with erratum) and of Cammarota and Wigman (2017). For the plane, $b_4^2/(8\pi)=\frac1{256\pi}$ per unit area is Berry's constant. So the generating function $\nu(T)$ and the factors in Lemmas 7.1–7.3 are right.

**2.6 Theorem C.** Lower bound: $\operatorname{Var}J_qN_\rho=4\pi\nu_n^2\cdot2\int_{d\le\pi\nu_n/2}\kappa_q^{(n)}$, with the factor $2$ from $\psi_{-y}=\psi_y$; pointwise convergence of $\kappa_q^{(n)}$ by the coupling with common $\zeta_i$; the majorant of Lemma 6.1 is uniform up to distances of order $n$. The limit is $8\pi v_qn^2$. Upper bound: the orders $1,2,3$ vanish (parity, irreducibility of $\mathcal H_n$, independence of $|f|$ and $f/|f|$); $\int^{Cn}(\log D)^4D^{-1}dD=O((\log n)^5)$. Correct.

**2.7 Theorem C′.** $N_\rho(R;F)=\mathcal N_R-\Delta_R$; $\psi'_x$ is stable because tangencies of the nodal curves to $\partial B_R$ are excluded by (5); $\operatorname{Var}J_q\Delta_R=O(R)$ for $q\ge5$; $\operatorname{Var}J_q\mathcal N_R\sim\pi R^2v_q$. Correct.

**2.8 Consistency.** With part B: $N=N_\rho+(\text{rest})$, $\operatorname{Var}N\ge cn/\log n$; no conflict. In the simulations $N_\rho$ with $\rho\ge8$ already carries almost the whole variance: $\operatorname{Var}N/n^2=0.116,0.119,0.115$ for $n=20,40,80$, standard errors $3,5,9$ per cent, in agreement with $0.12$–$0.13$ on the sheet N096. With N088: a factor $\log n$ in the variance is possible there; Section 3 shows where it would come from.

## 3. The exact power of $\log n$ (additional results, mine)

Notation of `constructor_A3.md`; $b_4=b_4(\rho)=\Psi_4(0,0,\pi,\pi)=64\,[T^4]\nu=\frac83\nu^{(4)}(0)$.

> **Proposition M.** Let $\rho>2j$. (a) For every $q\ge1$ there is $C_q$ with $|\kappa^{(n)}_q(x,y)|\le C_q\,\bar d(x,y)^{-q/2}$ for all $n\in[n_0,\infty]$ and $\bar d(x,y)\ge1$. (b) $\operatorname{Var}N_\rho(f_n)\le Cn^2\log n$. (c) $\operatorname{Var}N_\rho(f_n)/(n^2\log n)\to b_4(\rho)^2$. (d) $\operatorname{Var}N_\rho(R;F)\le CR^2\log R$, and $\operatorname{Var}N_\rho(R;F)/(R^2\log R)\to b_4(\rho)^2/8$.

*Proof of (a).* First, with an absolute $C$, for all $i,i'$ and $D=\bar d(x,y)\ge1$,
$$|\langle e_i^x,e_{i'}^y\rangle|\le C(1+|i|)(1+|i'|)D^{-1/2}.\tag{M1}$$
Let $m=\max(|i|,|i'|,1)$. If $m\le c_5\sqrt n$ and $D\ge100(m+2)$, this is Lemma 4.1(d). If $D<100(m+2)$, use $|\langle\cdot,\cdot\rangle|\le1\le(100(m+2)/D)^{1/2}$. If $m>c_5\sqrt n$, then $D\le\pi\nu_n/2\le4n\le4m^2/c_5^2$, so $1\le2m/(c_5D^{1/2})$. By Section 8 of the constructor's file $\kappa_q=\frac1{q!}\sum_{I,I'}A_IA_{I'}\prod_l\langle e^x_{i_l},e^y_{i'_l}\rangle$, and $S_q=\sum_I|A_I|\prod_l(1+|i_l|)<\infty$ uniformly in $n$ by (7.1). So $|\kappa_q|\le\frac{C^q}{q!}S_q^2D^{-q/2}$.

*Proof of (b).* $\sum_{q\ge4}|\kappa_q|\le|\kappa_4|+\sum_{q\ge5}|\kappa_q|\le CD^{-2}+C(\log D)^5D^{-5/2}$ for $D\ge D_0$, by (a) and Lemma 6.1 with $q_1=5$. Insert this in the upper bound of Section 8: $\int_{D_0}^{Cn}D^{-2}D\,dD=O(\log n)$, and the second term is integrable.

*Proof of (c).* The orders $q\ge5$ contribute $O(n^2)$. Let $q=4$. *Step 1.* For fixed $k$, with $N=n+\frac12$, $\theta=r/\nu_n$ and $r\in[8k+10,\pi\nu_n/2]$, uniformly in $n$,
$$\lambda_k(r)=\Big(\frac2{\pi N\sin\theta}\Big)^{1/2}\Big(\cos\big(N\theta-\tfrac{k\pi}2-\tfrac\pi4\big)+O_k\big(\tfrac{\log r}r\big)\Big).$$
In fact $w''+N^2w=(k^2-\frac14)w/\sin^2\theta$. Compare $w$ with the solution $w_0$ of $w_0''+N^2w_0=0$ that has the same data at $\frac\pi2$: since $|w|\le Cn^{-1/2}$, $|w-w_0|\le\frac{C_k}Nn^{-1/2}\int_\theta^{\pi/2}\frac{ds}{\sin^2s}\le C_kn^{-1/2}/r$. $w$ is even or odd about $\frac\pi2$ according to the parity of $n+k$, which gives the phase up to a sign; the normalization $\int_0^{\pi/2}w^2=\frac1{2n+1}$ gives the amplitude $(2/\pi N)^{1/2}(1+O_k(\frac{\log n}n))$; the sign follows from $\lambda_k\to J_k$. *Step 2.* Let $D=d(x,y)\le\pi\nu_n/2$, $\theta=D/\nu_n$, and take parallel frames whose first axes lie along the geodesic from $x$ to $y$. On the circle $d(z,x)=1$ the distance to $y$ is $D-\cos\varphi+O(1/D)$ and the direction from $y$ is constant up to $O(1/D)$. So by Step 1 and the formula at the end of Section 8 of the constructor's file ($\lambda_k(1)\to J_k(1)>0$), for fixed $i,i'$ and large $D$,
$$\langle e_i^x,e_{i'}^y\rangle=(2\pi\nu_n\sin\theta)^{-1/2}\,2\operatorname{Re}\big[\hat e_i(0)\overline{\hat e_{i'}(0)}e^{-i(N\theta-\pi/4)}\big]+O_{i,i'}(D^{-3/2}\log D).$$
(For $n=\infty$ this is the stationary phase in $\int\hat e_i\overline{\hat e_{i'}}e^{-iD\cos\theta}\frac{d\theta}{2\pi}$; note $\hat e_i(\pi)=\overline{\hat e_i(0)}$.) *Step 3.* Insert this in $\kappa_4$ and restrict the sums to $|i_l|,|i'_l|\le M$; by (M1) and (7.1) the rest is at most $\epsilon'_MD^{-2}$ with $\epsilon'_M\to0$, uniformly in $n$. The main term is $\frac1{24}(2\pi\nu_n\sin\theta)^{-2}\sum_{\sigma\in\{0,\pi\}^4}|\Psi_4^{(n)}(\sigma)|^2e^{-i(\#0-\#\pi)(N\theta-\pi/4)}$. The six balanced $\sigma$ give $b_4^2/(4(2\pi\nu_n\sin\theta)^2)$ in the limit; the other terms oscillate and contribute $O(1)$ to $\int\kappa_4$. So
$$\operatorname{Var}J_4N_\rho(f_n)=8\pi\nu_n^2\cdot2\pi\nu_n^2\int_{C/n}^{\pi/2}\frac{(b_4^2+o(1))\sin\theta\,d\theta}{16\pi^2\nu_n^2\sin^2\theta}+O(n^2)=(b_4^2+o(1))\,n^2\log n .$$

*Proof of (d).* Odd orders vanish. *Order 2.* $\psi^{(M)}=\psi_0(f^0_{<M})$ is a function of the finite vector $Z=(\zeta_i)_{|i|<M}$ that is invariant under $Z\mapsto tZ$, so $\mathbb E[\psi^{(M)}(|Z|^2-\mathbb E|Z|^2)]=0$. With Corollary 5.2, $|\sum_{|i|<M}A_{(i,i)}|\le CM\epsilon_M\to0$; so $\sum_iA_{(i,i)}=0$. By $O(2)$ invariance $A_{(i,i')}=0$ for $i\ne i'$ and $A_{(k,c),(k,c)}=A_{(k,s),(k,s)}=:\alpha_k$; hence $\Psi_2(\theta_1,\theta_1+\pi+\beta)=\alpha_0+2\sum_k\alpha_k\cos k\beta=O(\beta^2)$. With $|\hat{\mathbf 1}_{B_R}(s)|=2\pi R|J_1(R|s|)|/|s|$ and $|s|=2|\sin\frac\beta2|$, Lemma 7.1 gives $\operatorname{Var}J_2\mathcal N_R\le CR^2\int\beta^2\min(1,\frac1{R|\beta|})d\beta\le CR$. *Orders $q\ge4$:* as in (b) and (c), now with $\iint_{B_R\times B_R}$: the bound is $CR^2\log R$ and the limit is $\pi R^2\cdot2\pi\cdot\frac{b_4^2}{16\pi^2}\log R$. Finally $|\Delta_R|\le CR$, so $\operatorname{Var}\Delta_R\le CR^2$ is of lower order than $R^2\log R$. $\square$

*Consequences.* (i) The power of the logarithm is at most $1$. If $\nu^{(4)}(0)\ne0$, the order of $\operatorname{Var}N_\rho(f_n)$ is exactly $n^2\log n$; if $\nu^{(4)}(0)=0$, the variance is $o(n^2\log n)$. (ii) $\nu^{(4)}(0)$ can be computed by simulation of a random plane wave plus $T\cos y_1$; see Section 4. (iii) The same formula with $\nu$ for *all* components is the natural candidate for the coefficient of $n^2\log n$ in $\operatorname{Var}N(f_n)$. This is only a heuristic: the stability estimate fails for large components.

*Lead (not proved): the logarithm is really present for $\rho$ slightly larger than $2j$.* Let $\epsilon=\rho-2j\downarrow0$. A component of diameter $\le2j+\epsilon$ is nearly a circle, and in the modes $\zeta_i$ centred at the critical point inside it this means: $\zeta_i\approx0$ for the $K=K(\epsilon)$ modes with $|i|=1$, with $|i|$ even and $J_{|i|}(j)\gtrsim\epsilon$, or with $|i|$ odd and $J_{|i|}(j)\gtrsim\sqrt\epsilon$ (odd modes change the diameter only to second order), while $\zeta_0^2\approx K$ because the condition is homogeneous; the other modes are free. Here $K\to\infty$, and about two thirds of the confined modes are even. For $X=\sum w_i\zeta_i\approx w_0\zeta_0$ and $\sigma^2=\sum w_i^2$ over the confined modes one gets, as $\epsilon\to0$,
$$\frac{[T^4]\nu_\rho}{\nu_\rho(0)}\approx\Big\langle\frac{w_0^4K^2}{24}-\frac{w_0^2K\sigma^2}4+\frac{\sigma^4}8\Big\rangle_\phi=\frac{2p^2-4p+1}{32}K^2,\qquad w_0=\cos\phi,\quad\sigma^2=K\big(p\cos^2\phi+(1-p)\sin^2\phi\big),$$
where $p$ is the proportion of the even modes ($p\approx\frac23$). This is negative for all $p\in[\frac12,1]$. So $b_4(\rho)/\nu_\rho(0)\to-\infty$ is to be expected as $\rho\downarrow2j$, and then $\operatorname{Var}N_\rho(f_n)$ has the exact order $n^2\log n$ for these $\rho$. A proof needs a quantitative form of the confinement and the relative insensitivity to the high modes.

## 4. Numerical tests (`code_audit_C/`)

| File | Test | Result |
|---|---|---|
| `check_b4.py` | exact $b_2,b_4$ for nodal length and critical points | $b_2=0$; $b_4^2=\frac1{32}$, $\frac1{27\pi^2}$: the known constants |
| `modes.py` | Lemma 4.1(c), (d) and (M1) | bounds confirmed for $n=60,200,\infty$; the constant in (M1) is at most $1$ in all cases |
| `local_count.py sphere` | $\operatorname{Var}N_\rho(f_n)/n^2$ | see G5 |
| `local_count.py plane` | $\nu_\rho(T)$ for the random plane wave plus $T\cos(y_1+\phi)$, $\rho=6,8,12$ (150 boxes of side $110$) | decreasing in $T$; for $\rho=8$: $\nu_\rho(0)=0.0031$, $\nu_\rho(1)=0.0024$, $\nu_\rho(2)=0.0004$, $\nu_\rho(3)=10^{-5}$, as in Step 2 of Lemma 7.3; no quadratic term visible |
| `local_count.py fit` | $b_4(\rho)=64\,[T^4]\nu_\rho$ by a fit with common random numbers (700 boxes of side $130$) | $b_4=-0.062(14),\,-0.099(17),\,-0.107(18),\,-0.128(19)$ for $\rho=6,8,12,20$. So $b_4(\rho)\ne0$ in the simulation, and the coefficient $b_4^2$ of $n^2\log n$ is between $0.004$ and $0.016$: too small to be seen in $\operatorname{Var}N_\rho/n^2\approx0.1$ for $n\le80$ |

All outputs are in `code_audit_C/outputs.txt`.

## 5. Novelty

*Searches (22 December 2026):* arXiv listings (eight more combinations: local functionals of random waves, chaos, positivity, small or bounded nodal domains, area distribution, monochromatic waves), three web searches, the works listed in `audit_hostile_B.md`, and full texts of Gass arXiv:2501.07356, Gass–Peccati–Stecconi arXiv:2606.07842, Gass et al. arXiv:2512.17076, Grotto arXiv:2606.06489, McAuley arXiv:2601.04002. Gass's criterion is stated for functions of a stationary field with values in a finite-dimensional space, so it covers functionals of finitely many derivatives at a point. McAuley's class of bounded functionals of the components needs an integrable covariance, which excludes the random plane wave. No variance bound for small, bounded or local nodal components of random waves was found.

*Verdict:* Theorems C and C′ are new as far as I can tell, and so is the argument for the positivity (the generating function $\nu(T)$ of the resonant coefficients is entire, bounded on $\mathbb R$ and not constant). The spectral formula and the principle that the density at $0$ decides are Gass's; this is credited correctly. The result is not trivial, but it concerns a local functional, for which the order $n^2$ up to logarithms was to be expected.

## 6. Wording that I accept

**N096:**

```latex
\textbf{Theorem (small components).} Let $j=2.404\ldots$ be the first positive zero of $J_0$, let $\rho>2j$, and let $N_\rho(f_n)$ be the number
of components of $\{f_n=0\}$ of diameter at most $\rho/n$. There are $c,C>0$ and $n_0$, depending on $\rho$, such that
$c\,n^2\le\operatorname{Var}N_\rho(f_n)\le Cn^2(\log n)^5$ for all $n\ge n_0$. (For $\rho<2j$ and large $n$ there are no such components.) So for
the components of diameter $O(1/n)$ the variance has the order $n^{2+o(1)}$. Nothing follows for $\operatorname{Var}N(f_n)$: the constants depend on
$\rho$, and the number of the other components, which is at most $Cn^2/\rho$, is not controlled.

\noindent\emph{Proof in brief.} $N_\rho$ is the integral of a bounded local functional. In its Wiener chaos expansion the orders $1$, $2$, $3$
vanish by symmetry, and the correlations of the parts of order $q$ decay like the $q$-th power of the correlations of $f_n$, up to logarithms. So
the part of order $q\ge5$ has a variance asymptotic to $v_qn^2$, where $v_q\ge0$ is computed from the random plane wave $g$. For even $q\ge6$,
if $v_q=0$, then the coefficient of $T^q$ in $\nu(T)$ vanishes, where $\nu(T)$ is the mean number of small components per unit area for
$g(y)+T\cos y_1$. The function $\nu$ extends to an entire function, it is bounded on $\mathbb R$, positive at $T=0$, and tends to $0$ as
$T\to\infty$, because the slightly perturbed straight nodal lines of $\cos y_1$ leave no small components. So $\nu$ is not a polynomial, and
$v_q>0$ for infinitely many $q$.

\noindent\emph{Credit.} The spectral formula for the variance of a chaos component of a local functional, and its use for positivity, are due to
Gass \cite{Gass25} (for functionals of finitely many derivatives at a point). The theorem and the argument with the entire function $\nu$ are new
as far as we can tell.
```

If Proposition M is confirmed by a second reader, replace "$Cn^2(\log n)^5$" by "$Cn^2\log n$" and add: "More precisely, $\operatorname{Var}N_\rho(f_n)/(n^2\log n)\to b(\rho)^2$ with $b(\rho)=\frac83\nu^{(4)}(0)$; that $b(\rho)\ne0$ is not proved; simulations give $b(8)\approx-0.10$. (For the nodal length and for the critical points the same formula gives the known constants $\frac1{32}$ and $\frac1{27\pi^2}$.)"

**N225, Q2:** "*Small components.* Let $\rho>2j$ and let $N_\rho(R;F)$ be the number of components of $\{F=0\}$ of diameter at most $\rho$ in the disc of radius $R$. There are $c>0$ and $R_0$, depending on $\rho$, with $\operatorname{Var}N_\rho(R;F)\ge cR^2$ for $R\ge R_0$. The order of $\operatorname{Var}N(R;F)$ is not decided by this." (With Proposition M: "$cR^2\le\operatorname{Var}N_\rho(R;F)\le CR^2\log R$".)

**N088:** one sentence with a reference to N096 is enough: "For the components of diameter at most $\rho/n$ the variance is between $cn^2$ and $Cn^2(\log n)^5$ (problem N096)." The label does not change.

*Not accepted:* "the Bogomolny–Schmit prediction is proved for small components", any statement that is uniform in $\rho$, and any conclusion for $N(f_n)$.
