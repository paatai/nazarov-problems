Curated by Paata Ivanisvili

# Hostile audit A — target `nodal-upper-tail-high-dimension` (problem N095, the upper tail at the speed of the volume in every dimension)

22 December 2026, 05:07 PT (started 04:22 PT).

Object: `constructor_A.md`, md5 787f0bdc6da11fdc647491c8c8d28988 (545 lines); statements: `blind_statements_A.md`, md5 1d9688302affafd93623a846baf9f532; `MAIN_READY.txt`. I did not open `blind_hints_A.md`, `SKETCH.md` or any reconstruction.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 2.1, 2.2, 2.4–2.6, Corollary 2.3 (number of large singular values at two degrees) | **VALID** |
| Lemmas 3.1–3.3, Proposition 3.4 (from peaks to interpolation points) | **VALID** |
| Lemma 4.1, Proposition 4.2 (one height class, separated balls) | **VALID** |
| Propositions 5.1, 5.2, 6.1; **Theorem 6** (core estimate at the speed of the volume) | **VALID** |
| **Theorem 1** (Bargmann–Fock, spectral densities between two Gaussians; every level) | **VALID** |
| **Theorem 2** (Kostlan on $\mathbb S^m$, trigonometric ensembles on $\mathbb T^m$, band-limited ensembles on $\mathbb S^m$; every level) | **VALID** |
| **Theorem 3** (stationary band-limited fields, level 0, cubes) | **VALID** |
| **Theorem 7** (fields holomorphic in a strip; every level) | **VALID** |
| **Corollary 4** (two-sided concentration) | **VALID** |
| **Theorem 5** (cost of $\kappa$ components in a bounded set) | **VALID** |

I found no gap and no false step. All fixes concern wording and credit (Section 6: F1–F4). No proof has to be changed.

**The printed question.** For the two ensembles that Nazarov and Sodin treat as examples in the source (trigonometric polynomials with the cube cut-off, Kostlan's ensemble) and for their scaling limits, exponential concentration now holds in every dimension $m\ge2$, in both directions, at the natural speed. I recommend the status **SOLVED** for N095, with the remaining questions listed separately. Reasons and limits: Section 5.

**Novelty:** new as far as I can tell (Section 7).

## 2. The new part, checked line by line

### 2.1 Lemma 2.1 (point 1 of the task)

I recomputed every constant.

- The sum of squares of the matrix elements of a bilinear form does not depend on the two orthonormal bases ($B'=UBV^{T}$ with unitary $U,V$). In exponentials it is $\sum_\alpha w(\alpha)|\hat\phi_c(\alpha)|^2$, and the number of representations $a=b+b'$, $|b|\le t/2$, $|b'|\le t$, is $\min(t+1,\frac32t+1-|a|)\ge1$ for $|a|\le\frac32t$. Correct.
- $S_1$: for fixed $g\in I'$ the functional $g'\mapsto\phi_c(gg')$ on $I$ has norm at most $\eta^2|c|$, so the sum over a basis of $I$ is at most $\eta^4|c|^2$ and the double sum is at most $\dim I'\cdot\eta^4|c|^2$, $\dim I'\le(t+1)^M$. Correct.
- (2.2) is the square of the norm of $c\mapsto\phi_c(g)$ on $(\Phi,\|\cdot\|_w)$, with the weight in the right place. For $g=g_0e_{\beta'}$ the shift gives $\sum_\beta|\hat g_0(\beta)|^2\sum_{\beta'}w(\beta+\beta')^{-1}$; in one coordinate $\sum_{|a|\le3t/2}\min(\cdot)^{-1}=1+2\sum_{i\le t}\frac1i\le3+2\log t$. Correct.
- With $\eta'^2=2(t+1)^M\eta^4$ the term $S_1$ absorbs exactly half of $\kappa'$. So the constant is $4(3+2\log t)^M$. Correct.

No separation of the nodes, no lower bound for the non-zero singular values and no upper bound for $|Y|$ is used. The threshold is squared at each step; this is why the degrees may go down only by a constant factor and the loss can be halved.

Lemma 2.2: the parity decomposition, the norm $\sqrt{t(t+1)}\le\sqrt2t$ of $g\mapsto g/\sin\theta$, and $2^{-M/2}\sqrt2(t+1)^{M/2}(2t)^{2M}\le2^{2M+1}t^{5M/2}$ are correct. Corollary 2.3: $A_l=2^l(A_0-K)+K=A+K\ge A$. Correct. Lemma 2.5 (points of maximal determinant) and Lemma 2.4 (Neumann series for the adjoint) are correct.

*Numerics* (own programs, `code_audit_A/`): see Section 4. Both inequalities hold for all thresholds and all node sets tried, among them clusters of size $10^{-1}$ to $10^{-5}$ (multiprecision: $10^{-9}$), nodes on a line, a hyperplane, a parabola and a Chebyshev curve, exactly or up to $10^{-3}$, $10^{-6}$. The largest quotients have the size of the exact algebraic ones ($(\frac32)^M$ to $2^M$) and are far below the bounds.

### 2.2 From Lemma 2.1 to the probability (point 2)

There is no net and no union bound over positions. The positions of the points are integrated out (Kac–Rice as an inequality), and this costs only the factor $|B(6r)|^K=h^{CK}$ against $e^{-hK}$. I checked in particular:

- *The set of integration is deterministic.* $\mathcal U$ is defined by the inequality $\mathcal D(x)<2\prod e^{k_ih/32}$ for the maximal density at $x$, not by the random polynomials $\ell_{i,b}$. The selected points lie in $\mathcal U$ because Step 3 bounds $\mathcal D$ at every point set that has Lagrange functions as in Proposition 3.4(ii). This is the point where a careless argument would condition on the field; here it is correct.
- *The Jacobian.* The factor $J$ needs only the upper bound $|\det D^2\varphi_i|\le h^Ce^{m\kappa_0h}$, $m\kappa_0=\frac18$. The lower bound $J_0$ of Lemma 3.2 is used only for the size of the Lagrange functions. The random common gradient $\xi_i$ gives this lower bound at no cost: $|\Xi_i|\ge\frac12|\bar B(\delta)|$, hence the factor $2^{|I|}$.
- *Exponent per point.* $h-\frac h8-\frac h{32}-C\log h\ge\frac h2$. Correct. The number of points is $k_i\ge c\mathcal K_i(\log h)^{-ml}$ with an absolute $l$.
- *Measurability.* $\mathcal R_\epsilon(f,\xi)$ is jointly measurable, the event is contained in $\{\mathbb E_\xi\liminf\mathcal R_\epsilon\ge2^{-|I|}\}$; Fatou and Markov give the bound for the outer probability. Correct.
- *Joint density.* The Hermite functions $w\lambda^2(1-v\cdot(s-x))/w(x)$ and $w\lambda^2(s-x)_\nu/w(x)$ have the required values and gradients. $|\det(I+E)|\ge2^{-\mathsf n}$ from row sums $\le\frac12$; the inequality for Gram determinants is applied in the right direction. $(m+1)\varepsilon_1=\frac1{64}$ and $2^{\mathsf n}\le e^{Kh/64}$ give $e^{Kh/32}$. Correct.
- *Order of the constants.* $C_g$ does not depend on $a$ (because $r^q=ah\le h$), $C_*$ does not depend on $l$ (because $T\le2C_4h$ for $h\ge3^l$), $C_7$ depends neither on $a$ nor on $l$. So $a$, then $l$, then $\vartheta=C_2+3/a$ and $L_1$ can be chosen. This is the only place where a circular choice could hide; there is none.

*Plausibility test.* A lower bound for the cost of clusters: in a cluster of size $\delta=e^{-ah}$ the Taylor coefficients of order $j$ need only be $O(e^{-h}\delta^{-j})$, so one peak costs less than $h$. The cheapest clusters (`two_peaks.py`, heuristic) cost $\frac56\cdot2h$ for two peaks and at least $\mathcal Kh/(m+1)!$ for $\mathcal K=d^m$ peaks. So the claim "cost $\ge c\mathcal Kh$ up to logarithms" is consistent, and the constant must depend on $m$. For Kostlan's ensemble the total cost of $\alpha n^m$ components comes out as $n^{m+1}$ up to logarithms, which is the correct order: the space has dimension $\asymp n^m$ and polynomials with so many components have margins $e^{-O(n)}$ (Section 8, S1).

### 2.3 Sorting by heights (point 3)

- Radii: $r_h=(ah)^{1/q}$, that is, $\sqrt{ah}$ for the Gaussian type and $ah$ for the exponential type; in Section 10 $A_4\sqrt h$. The peaks of class $[h,2h]$ in $\bigcup_{\mathcal C}\mathbb B(a,1)$ are assigned to one centre of a maximal $r_h$-separated subset $\mathcal C_h$, so nothing is counted twice. $\mathcal C_h$ splits into $P_1$ families with separation $L_1r_h$, $P_1$ absolute.
- The number of centres is at most $|\mathcal C|$ for every class, and $\theta\eta_h=\frac{c_2\eta}2h^{1/2}(1+\log h)^{-p}\ge P_1(h^{1/4}+2e^{-\theta})$ for $h\ge h_0(\eta)$. So class $h_j$ contributes $P_1e^{-h_j^{1/4}|\mathcal C|}+e^{-h_j|\mathcal C|}$, and the sum over $j$ is $\le Ce^{-|\mathcal C|}$, also if $r_{h_j}$ exceeds the diameter of $\mathcal C$. Correct.
- The outer exponential moment: the expansion over subsets $\mathcal B$ and integers $\mathcal K_c$ is countable, and $\mathbb E^*$ is countably subadditive. Correct.
- Large energies: $\mathsf X_c\le C(h+\log^+\mathfrak e_c)^m\le e^{-\kappa_0h}\mathfrak e_c$ if $\mathfrak e_c>e^{2\kappa_0h}$, and Lemma 4.1(i). Correct.
- All constants are independent of $R$, resp. $L$. ($h_0,C_0$ depend on $\eta$, $L_0$ on $\eta$.)

### 2.4 Very low peaks on compact manifolds (Section 6)

(6.1), (6.2), the degree $n+2$ of $\mathsf g_a$ and formula (6.4) are correct (recomputed; tested numerically on $\mathbb S^2,\mathbb S^3,\mathbb T^2$ with 41 zeros, relative error $\le4\cdot10^{-5}$ from finite differences). The parity argument for Kostlan's ensemble is correct: $\mathsf{Ev}\,\mathsf{Ev}^*=\mathsf{Ev}^+(\mathsf{Ev}^+)^*+\mathsf{Ev}^-(\mathsf{Ev}^-)^*$ and Weyl's inequality; $X_2(c)$ lies in an open hemisphere, so there are no antipodal pairs among the points. The test functions $\mathsf Q_\nu$ have degree $n$, the required values and gradients (tested), and norm $\le L^Ce^{3\Lambda+CL^q(2/3)^{l'}}$. In the sum over $j$, $h_j\eta_j\ge c2^j(1+j)^{-2}L^q$ beats $(\log h_j)^{p'}(j+1)$ for $L\ge L_0(\eta)$.

### 2.5 Levels $\ell\ne0$, peaks and components (point 4)

$\ell$ enters the core estimate only through $u=f\circ\chi_c-\ell$: an additive constant in the bounds (4.1) and a shift of the mean, which does not change the maximum of a density. Every component $\Gamma$ of $\{F=\ell\}$ in a convex set has its own peak in that set, and different $\Gamma$ have different nodal domains $\Omega_\Gamma$ ([BF] Lemma 2.1, purely topological). On compact manifolds one peak is chosen per nodal domain, and $N\le\Omega+m-1$. Correct at every level.

## 3. The passage to Theorems 1–3, 7 and Corollary 4 (point 5)

I compared the hypotheses with the text of the cited files.

- **[E]** (`paper/nodal-upper-tail-ensembles/main.tex`, md5 674249bff5cf9c809d5fb765f5cbcbfc). (P1)–(P5) are stated there with the constants used here: windows for degree $\le3r^q$, $|w|\ge e^{-C_2r^q}$ on $B_{\mathbb C}(12r)$, decay $e^{C_2r'^q-\vartheta r^q}D^{-2m}$ for $D\ge\gamma(\vartheta)(r+r')$; with $r'=r$ this is the form of Section 4.1. In its Section 7.4 the core estimate (Proposition 6.2 there) is used once, for $\sum_j(\mathsf n_j-M)_+$; the other exceptional event has probability $e^{-\epsilon_1^2V/8}$, $V\asymp L^m$. So the speed is $L^m$ for every $m\ge2$. Theorem 2 follows.
- **[BF]** (md5 6ee07822840c33c0065d0b92de78137b). §11.5: the event $\{F\notin\mathcal A+\varrho B_H\}$ has probability $e^{-\varrho^2/2}$ with $\varrho^2=c|J|$, $|J|\asymp R^m$; the face counts enter only through their means (11.4(b)), truncated at $M$; Theorem 2(i) is used once, for $\asymp R^m$ unit cells. (8.1) follows from Theorem 6 with the finite covering $\mathsf F$; I checked the multiplicities ($|\mathsf F|$ and $\eta/|\mathsf F|^2$). §12 (M1), (M2), (M6), (M7) cover all $\varrho$ and $\ell$. The verification of (P2), (P3) in Section 8.1 is correct ($A_1=2/\beta>A_0=1/\beta$; norm of $e^{-z\cdot z/4\alpha}Q$; $-\frac{D^2}{16\alpha}+\frac{36r^2}\alpha+3r^2\log\frac{2D}r$). Theorem 1 follows.
- **[BL]** (md5 44227920d6ccebdb442fa9b33c5e6baa). §8.7, case (R): Theorem 4(i) is used once; everything else has probability $e^{-\epsilon_1^2V/8}$, $V=R^m$. The windows of §10 satisfy (P3) with $2N-3r\ge r+2m$. Theorem 3 follows.
- **[TU]** (md5 c71ebba5300e75de06215c4a565ad891). The tools named in (C6) exist and are used within their hypotheses: Lemma 2.1 (regularity on coordinate planes), Lemma 8.1 ($\mathbb EN\le\nu(\ell)t^m$), Theorem 1 for one cell of dimension $\le m-1$ (finite means of the face counts), Lemma 8.2, (9.5), Lemma 8.4. Only the slow term of [TU] §9 (Remark 9.1 there) is replaced. In (C3) the periodised functions $\mathsf g_x$ satisfy $\mathsf g_x(x'/4\rho)=\delta_{xx'}+O(e^{-h})$ because $|x'+8\pi\rho k-x|\ge20\rho|k|$ and $\rho^2=A_4^2h$; in (C4) $\lambda$ has frequencies up to $C(\frac23)^lh$, which costs $e^{C(2/3)^lh}$ in the norm and is harmless. Theorem 7 follows.
- **Corollary 4.** (a) Item (16) of the sheet: the moment condition, the Cameron–Martin condition ([BF] Lemma 11.2, (M6)) and $\nu(\ell)=\sup_t$ hold for every $m$. Exactness: items (26) (upper tail) and (11) (lower tail of the Bargmann–Fock field). (b) [E] Theorem 1.2 has the speed $L^m$ and the class (K), (T), (S); Corollary 1.3 gives the means. The trigonometric ensemble of the source (cube cut-off) is in class (T). (c) Item (16). All correct.

**Theorem 5 (point 6).** *Upper bound:* at most $\kappa/2$ of the $\kappa$ peaks have height $\le2c_8\kappa^{1/m}$; then Proposition 4.2 with one ball; $h_j2^{-j/2}\kappa=2c_82^{j/2}\kappa^{1+1/m}$. Correct. *Lower bound:* I recomputed the Taylor remainder $(4d)^{-2d}e^{d/\alpha}(|\ell|+C^dd^{d/2})\le\epsilon/8$, the norm identity $\sum(\mu+2k)!/(4^{|k|}k!^2)$, Anderson's inequality in the right direction, the independent split of the series, and for the strip fields $\int|\psi(x+iy)|dx\le Cd^{m/2}$ and Šidák's inequality for a symmetric convex set and slabs. Correct. A computation with 120 digits ($m=2$, $d\le48$, `theorem5.py`) confirms (a) and (b); $C_5$ must be large ($C_5=12$ is enough, $C_5=6$ is not), as the text says. *Case $m=2$:* the sheet has the upper bound $e^{-c\kappa\log\kappa}$; the new one is $e^{-c\kappa^{3/2}(\log\kappa)^{-p}}$. There is no conflict with any recorded lower bound, and the order $\kappa^{3/2}$ agrees with the count of degrees of freedom ($\asymp\kappa$ coefficients, each with the cost $\asymp\kappa^{1/2}\log\kappa$). For $m=1$ the same heuristics gives the known order $\kappa^2\log\kappa$.

## 4. Numerical tests (own programs in `code_audit_A/`; evidence only)

| Program | Result |
|---|---|
| `lemma21.py` | Lemma 2.1 and Lemma 2.2 for $M=1,2,3$, $t\le32,8,4$, 5 to 120 nodes, all thresholds at which a count jumps. Node sets: uniform, grids, staircases, one or six clusters ($10^{-1}$ to $10^{-5}$), nodes on a line, hyperplane, parabola, Chebyshev curve, exactly or up to $10^{-3}$, $10^{-6}$. No violation. Largest quotients $N(\frac32t,\cdot)/N(t,\eta)$: $4.3$ for Lemma 2.1 and $4.0$ for Lemma 2.2. With 160 digits and clusters of size $0.05$ to $10^{-9}$ (singular values down to $10^{-38}$): largest quotient $3.33$, at most $0.084$ of the bound. |
| `iteration.py` | Corollary 2.3 for $M=2$, clusters of size $10^{-30}$ with 12 to 36 nodes, also on or near a line and on a parabola, up to 900 digits. The proportion of large singular values at the low degree is $0.28$–$0.50$ for $l=1$ and $0.17$–$0.33$ for $l=2$, of the order $(\frac23)^{Ml}$ as one expects. |
| `section6.py` | Formula (6.4) on $\mathbb S^2$, $\mathbb S^3$, $\mathbb T^2$ (41 zeros); $|L_x(x')-\delta_{xx'}|\le2\cdot10^{-12}$; values, gradients and homogeneity of the Kostlan test functions; Lemma 3.3 for entire functions that are not polynomials on $\mathbb R^2$ (44 solutions) and $\mathbb R^3$ (87 solutions): error $\le5\cdot10^{-10}$. |
| `theorem5.py` | The shift in the lower bound of Theorem 5, $m=2$, $d=8,\dots,48$: $|h-\ell-\epsilon P|\le10^{-9}\epsilon$ and $\|h\|^2\le0.14d^2$ with $C_5=12$. |
| `two_peaks.py` | Heuristic cost of clusters: between $\mathcal Kh$ and $\mathcal Kh/(m+1)!$. |

## 5. Does this answer the printed question? (point 7)

*Source.* Nazarov–Sodin 2016, §1.6.3 (read in arXiv:1507.02017v1): "We were unable to prove the exponential concentration for other ensembles considered here. The difficulty is caused by the small components …. Even in the univariate case, the question about the exponential concentration in Theorem 1 remains open". The ensembles considered there are the trigonometric ensemble on $\mathbb T^m$ (degree $\le n$ in each variable, §2.1), Kostlan's ensemble on $\mathbb S^m$ (§2.2), and the stationary fields of Theorem 1. Sodin's lecture notes, Question 7: "Is it possible to extend the exponential concentration result to random functions that do not solve the Helmholtz equation?"

*Sheet, "Precise restatement".*
- (b) asks for exponential concentration for tame ensembles that do not consist of eigenfunctions, "e.g. Kostlan's ensemble on $\mathbb S^m$ (… $\le Ce^{-cn^{m/2}}$) or random trigonometric polynomials on $\mathbb T^m$". Both examples are now proved for every $m\ge2$, in the form asked for and at the speed asked for. For $m=1$ both were known or recorded before ([NZ24]; items (15), (22)).
- (a) asks for the bound $C(\varepsilon)e^{-c(\varepsilon)R^m}$ "under suitable conditions on $\rho$". It is now proved in every dimension $m\ge2$ for spectral densities between two Gaussians (the limit of Kostlan's ensemble), for the analytic kernels of (25), for the densities comparable to $|\xi|^{-2s}$ of (29), and at level 0 for cubes for bounded, compactly supported densities that are bounded below on a ball (the limit of the trigonometric ensembles; for balls and all levels see S3 below). For $m=1$ it is due to Basu, Dembo, Feldheim and Zeitouni.
- Under $(\rho1)$–$(\rho3)$ alone the bound is false: items (18) and (23) of the sheet. So a condition on $\rho$ is necessary, and "suitable conditions" is the right form of the question.

*Decision.* The question as printed is answered, for all examples that it names, in every dimension and at the natural speed. I recommend `progress: full`, `result: solved`. The literature status stays as it is (partially solved: eigenfunction ensembles and $m=1$).

*What remains open* (to be stated on the sheet, not part of the printed question): a characterisation of the spectral measures for which (a) holds; kernels that are holomorphic in a tube without a lower bound for $\hat q$ (upper tail at speed $R$), $C^\infty$ kernels of finite range, fields of finite smoothness outside (29); other ensembles (real sections of $L^d$, band-limited ensembles on other manifolds, windows, $V\ne0$); lower bounds for the upper tail in (28); constants.

## 6. Required fixes (wording only)

- **F1 (credit).** `constructor_A.md` §13 and the paragraph "Novelty and credit" of §15 say that for these fields the literature has super-polynomial two-sided bounds [McA26, Corollary 2.5]. That corollary is for covariances that decay faster than every power, and for $m\ge3$ (case (3) of Theorem 2.4 there) it has the hypothesis (ArmDecay-NonCrit), which can hold only at levels at which one of the sets $\{F\ge\ell\}$, $\{F\le\ell\}$ does not percolate; it fails at $\ell=0$ for the Bargmann–Fock field when $m\ge3$ (the sheet says this in the credits of (11) and (12)). Write: "for fields that are not eigenfunction fields the only bounds near the mean that we found are the super-polynomial ones of \cite[Corollary~2.5]{McA26}, for covariances that decay faster than every power; for $m\ge3$ they do not cover the level $0$ of the Bargmann--Fock field".
- **F2 (credit).** For Theorem 5 and (30)(c), mention the rarefaction results \cite{GW11,DL22,Anc20}: they bound the probability of a number of components of the maximal order $n^m$ by $e^{-cn}$ and use low-degree approximation. The present result has another mechanism and another scale. Mention also \cite[Theorem~1.1]{LP23}: for $m=1$ and spectral measures that are compactly supported or Gaussian the probability of at least $k$ zeros in an interval is $e^{-k^2\log k}$ up to constants in the exponent; (30)(c) is the analogue for $m\ge2$ up to a power of the logarithm.
- **F3 (statement).** In Theorem 6 for the fields of Theorem 3 say which peaks are counted: one in every bounded nodal domain (or in every nodal domain contained in $[0,R]^m$).
- **F4 (sheet).** The new text must say "every dimension $m\ge2$" for the limit fields of the trigonometric ensembles only at level $0$ and for cubes, unless S3 below is checked and used.

Editorial, not required: (E1) in the derivation of (7.1) use $\eta/(2C)$ in the place of $\eta/2$, since $|\mathcal C|\le CV$. (E2) In Lemmas 3.1, 3.2 and 4.1(ii) the condition $\rho\ge1$ is not needed; Sections 6 and 10 use them for small radii.

## 7. Novelty

Searches on 22 December 2026, 04:33–04:50 PT: twelve arXiv queries (nodal components with concentration, large deviations or overcrowding; Kostlan and components; Bargmann–Fock and concentration; multivariate Vandermonde matrices, clustered nodes; robust Hilbert functions), web searches for the upper tail, for rarefaction of hypersurfaces with many components, and for the number of large singular values at two degrees. Results:

- No upper tail near the mean at the speed of the volume for any field that is not an eigenfunction field, in any dimension $m\ge2$, outside this project. Known: Nazarov–Sodin 2009, Rozenshein 2017, Lakshmi Priya 2026 (eigenfunctions); McAuley 2026, see F1; Gayet–Welschinger 2011, Diatta–Lerario 2022 (Theorem 8: $\mathbb P\{b(Z(f_n))\ge\alpha n^m\}\le\gamma_1e^{-\gamma_2n}$), Ancona 2024 (maximal order).
- No statement like Lemma 2.1. The exact version ($\operatorname{rank}_T\le(T/t)^M\operatorname{rank}_t$ up to rounding) is Macaulay's description of Hilbert functions. The literature on Vandermonde matrices (Kunis and Nagel; Batenkov and co-authors; arXiv:2601.13915; arXiv:2610.24670) treats the smallest singular value, or all of them for special cluster geometries, at one degree.
- Lemma 3.3 is the classical Jacobi–Kronecker construction, here for functions that are not polynomials.

## 8. Supplements (own; each needs a second check before it is used)

**S1 (hypersurfaces with many components).** *Let $m\ge2$, $\ell\in\mathbb R$, $\alpha>0$, and let $f_n$ be Kostlan's ensemble on $\mathbb S^m$. There are $c,p>0$ and $n_0$, depending on $m,\ell,\alpha$, with*
$$\mathbb P\{N(f_n-\ell)\ge\alpha n^m\}\le\exp\big(-c\,n^{m+1}(\log n)^{-p}\big)\qquad(n\ge n_0).$$
*There are $\alpha_0,C>0$, depending on $m$, with $\mathbb P\{N(f_n)\ge\alpha_0n^m\}\ge e^{-Cn^{m+1}}$ for large $n$.* For the number of components this improves the bound $e^{-\gamma n}$ of Diatta and Lerario to the exact order up to a power of $\log n$.

*Proof, upper bound.* On $\mathbb S^m$ almost surely $N(f_n-\ell)\le\Omega=|\mathcal P|$. Let $\kappa\in(0,\kappa_1]$, $h=\kappa n$, $r=r_h=(a\kappa n)^{1/2}$, and let $\mathcal C_h$ be a maximal set of points with mutual distances $\ge r$; so $|\mathcal C_h|\le CV r^{-m}\le C(a\kappa)^{-m/2}$, and the balls $\mathbb B(c,r)$, $c\in\mathcal C_h$, cover $X$. If $\mathfrak e_c(f)\le e^h$ for all $c\in\mathcal C_h$, then by Lemma 4.1(ii) (with $\rho=2r$, in the charts at $\pm c$) at most $C(a\kappa)^{-m/2}(\kappa n)^m=C'\kappa^{m/2}n^m$ peaks have a height $\le2h$. Choose $\kappa=\kappa(\alpha)$ such that this is at most $\frac\alpha2n^m$. The exceptional probability is at most $|\mathcal C_h|\exp(C-\theta_0e^{\kappa n})$ by Lemma 4.1(i). So we may assume that more than $\sum_j\eta_jn^m$ peaks have heights above $2\kappa n$, $\eta_j=\frac\alpha4(1+j)^{-2}$, $j\ge0$ (note $\frac{\pi^2}{24}<\frac12$). For some $j$ more than $\eta_jn^m$ peaks have heights in $[h_j,2h_j]$, $h_j=2^{j+1}\kappa n$, and one of the $P_2$ regions $X_1(c)$ contains at least $\mathcal K_j=\lceil\eta_jn^m/P_2\rceil$ of them. The claim in Section 6.2 and its proof hold for $h\ge\kappa n$ in place of $h\ge\kappa_1n$; the constants then depend on $\kappa$. So the probability is at most $\sum_j\big[P_2\exp(-c_3\mathcal K_jh_j(1+\log h_j)^{-p'})+CV\exp(C-\theta_0e^{2\kappa_0h_j})\big]$, and $\mathcal K_jh_j\ge c(\alpha)2^j(1+j)^{-2}n^{m+1}$. $\square$

*Lower bound.* Let $d\in\{n,n-1\}$ be even, $P(w)=\sum_iT_d(\sqrt mw_i)-(m-\frac12)$ and $h_0(z)=(c\cdot z)^nP(w)$, $w=O_c^{\mathsf T}z/(c\cdot z)$, a real homogeneous polynomial of degree $n$. As in Section 9, $P$ has $\ge(\frac d2-1)^m$ disjoint boxes in $|w|<1$ with $P=\frac12$ at the centre and $P\le-\frac12$ on the boundary. For $|w|\le1$, $(c\cdot z)^n=(1+|w|^2)^{-n/2}\ge2^{-n/2}$. The norm of $h_0$ in $H$ is at most $e^{Cn}$: in the orthonormal basis of [E], before (3.15), its square is $\sum|P_\alpha|^2\frac{(n-|\alpha|)!\,\alpha!}{n!}\le\sum|P_\alpha|^2$; let $\mathsf a=e^{-Cn}$, so $\|\mathsf ah_0\|\le1$. The covariance is $1$ on the diagonal, so $\sup_{\mathbb S^m}|g|\le\|g\|$. If $\|f_n-\mathsf ah_0\|\le\varrho:=\frac14\mathsf a2^{-n/2}$ and $0$ is a regular value, then $N(f_n)\ge(\frac d2-1)^m$. The dimension of $H$ is $\mathsf D\le(n+1)^m$, and the Gaussian measure of this ball is at least $e^{-(1+\varrho)^2/2}(2\pi)^{-\mathsf D/2}\varrho^{\mathsf D}\pi^{\mathsf D/2}/\Gamma(\frac{\mathsf D}2+1)\ge\exp(-C\mathsf D(n+\log\mathsf D))$. $\square$

**S2 (far above the mean).** *Let $F,\ell,S$ be as in Theorem 1. There are $c,C,p,\Lambda_0>0$ such that for $\Lambda\ge\Lambda_0$, $R\ge1$*
$$\mathbb P\{N(F-\ell;RS)\ge\Lambda R^m\}\le\exp\big(-c\,(\log\Lambda)^{-p}\min(R,\Lambda^{1/m})\,\Lambda^{1+1/m}R^m\big),$$
*and for $R\ge\Lambda^{1/m}$ this probability is at least $\exp(-C\Lambda^{1+2/m}R^m)$. For the fields of Theorem 7 it is at most $\exp(-c(\log\Lambda)^{-p}\Lambda^{1+1/m}R^m)$.* For $R=1$ these are the upper bounds of Theorem 5; $R=\sqrt n$, $\Lambda\asymp n^{m/2}$ corresponds to S1.

*Proof, upper bound.* Let $c_8\in(0,1]$ be small, $R'=\min(R,c_8\Lambda^{1/m})$ and $h=c_8\Lambda^{1/m}R'$ (Theorem 7: $R'=1$). Cover $RS$ by at most $C(R/R')^m$ balls of radius $R'$ with a bounded number of centres $b$ in every ball of radius $1$. As $R'^2\le h$, Lemma 4.1(ii) shows that the number of peaks in $RS$ of height $\le2h$ is at most $\sum_bC(h+\log^+\mathfrak e_b)^m\le C(R/R')^mh^m+e^{-h/2}\sum_b\mathfrak e_b(F)$. The first term is $Cc_8^m\Lambda R^m\le\frac\Lambda4R^m$, and by Lemma 4.1(i) the second one exceeds $\frac\Lambda4R^m$ with probability at most $\exp(-ce^{h/2}\Lambda R^m+CR^m)$. So for some $j\ge0$ at least $\mathsf N_j=\frac182^{-j/2}\Lambda R^m$ peaks in $RS$ have heights in $[h_j,2h_j]$, $h_j=2^{j+1}h$. Let $\mathcal C$ be a maximal set of points of $RS$ with mutual distances $\ge1$, $|\mathcal C|\le CR^m$. In the proof of Proposition 5.1 replace $\eta_h|\mathcal C|$ by $\frac12\mathsf N_j$: with $\theta_j=\frac{c_2h_j}{2(1+\log h_j)^p}$ the outer probability is at most $P_1\exp(-\frac{\theta_j\mathsf N_j}{2P_1}+2e^{-\theta_j}|\mathcal C|)+\exp(-\frac{\theta_0}2e^{\kappa_0h_j}\mathsf N_j+C|\mathcal C|)$, and $\theta_j\mathsf N_j\ge c2^{j/2}R'\Lambda^{1+1/m}R^m(\log\Lambda+j)^{-p}$. Sum over $j$. $\square$

*Lower bound.* Let $d=C_{15}\Lambda^{1/m}$, $P(x)=\sum_i\cos(dx_i)-(m-\frac12)$, $\epsilon=e^{-C_5d^2}$, $D=RS+B(0,C_6d)$, $\psi=\mathbf 1_D*(4\pi\alpha)^{-m/2}e^{-|\cdot|^2/4\alpha}$ and $h_0=\psi\cdot(\ell+\epsilon P)$. On $RS$ $0\le1-\psi\le Ce^{-C_6^2d^2/8\alpha}\le\epsilon/(8|\ell|+16m)$ for large $C_6$, so $|h_0-\ell-\epsilon P|\le\epsilon/8$. The Fourier transform of $\psi e^{i\zeta\cdot x}$ is a multiple of $\widehat{\mathbf 1_D}(\xi-\zeta)e^{-\alpha|\xi-\zeta|^2}$, and $\alpha|\xi|^2\le2\alpha|\xi-\zeta|^2+2\alpha|\zeta|^2$; so $\|\psi e^{i\zeta\cdot x}\|_H^2\le Ce^{2\alpha|\zeta|^2}|D|$ and $\|h_0\|^2\le C|D|\le C'R^m$ if $C_5\ge\alpha$. As in Section 9 (Cameron–Martin formula, topology of the $\ge\Lambda R^m$ cubes of side $\pi/d$ in $RS$) it remains to bound $\mathbb P\{\sup_{RS}|F|\le\epsilon/8\}$ from below. By Anderson's inequality replace $F$ by the field $G_0$ of Section 9. Cover $RS$ by $C(R/d)^m$ balls of radius $d$; by the Gaussian correlation inequality (Royen) the probability is at least the product of the probabilities for these balls. In a ball $B(0,d)$, $G_0=\sigma\sum\xi_\gamma\phi_\gamma$ with $\sum\phi_\gamma^2=1$; the terms with $|\gamma|>C_{16}d^2$ contribute at most $\epsilon/16$ with probability $\ge\frac12$, and the condition $|\xi_\gamma|\le c\epsilon d^{-2m}$ for $|\gamma|\le C_{16}d^2$ has probability $\ge\exp(-Cd^{2m}\cdot d^2)$. The product is at least $\exp(-CR^md^{m+2})$. $\square$

**S3 (Theorem 3 at every level and for all convex sets).** *Let $F$ be as in Theorem 3, $\ell\in\mathbb R$, $S\ni0$ bounded, open and convex, $\varepsilon>0$. Then $\nu(\ell)=\lim t^{-m}\mathbb EN(F-\ell;(0,t)^m)$ exists and $\mathbb P\{N(F-\ell;RS)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^m}$ for $R\ge R_0$. With item (16) the count concentrates at the speed $R^m$ in both directions.* So part (a) of the problem holds, in the form printed on the sheet (balls), also for the limit fields of the trigonometric and band-limited ensembles.

*Proof.* The framework of Section 4.1 and hence Theorem 6 hold for every $\ell$; define the peaks for the bounded components of $\{F=\ell\}$ as in [BF] §2. We check what [BF] §§11.3–11.5 uses of the field. (i) $\varrho$ is a bounded density, so $(F(x),\nabla F(x))$ and its restrictions to coordinate planes are non-degenerate; by Bulinskaya's lemma $\ell$ is almost surely a regular value of $F$ and of its restrictions to the countably many planes through the faces of the tiles, and $F\ne\ell$ on $\mathbb Z^m$. (ii) The mean number of critical points of the restriction of $F$ to a coordinate plane in a unit cube is finite (Kac–Rice), as is the mean number of $\ell$-crossings on a segment (Rice). A bounded component of a level set contained in a convex set has a critical point of the function in this set. So $\mathbb EN(F-\ell;(0,t)^m)\le C(1+t)^m$, $\nu(\ell)$ exists and is the supremum by superadditivity and stationarity, and the means of the face counts of a tile of side $s$ are at most $Cs^{m-1}$. (iii) $\operatorname{Cov}(F(x),F(0))\to0$ (Riemann–Lebesgue), which gives the weak law 11.4(c) for truncated counts. (iv) For $h=\int\hat h(\xi)e^{i\xi\cdot x}d\xi$ in the Cameron–Martin space, $\sum_{u\in\mathbb Z^m}\sup_{u+[0,1]^m}(|h|+|\nabla h|)^2\le C\int_{|\operatorname{Im}z|<1}|h|^2\le C\int|\hat h|^2\le Cg_+\|h\|^2$. With (i)–(iv), Gaussian isoperimetry on $C^2(\mathbb R^m)$ and Theorem 6 in the place of [BF] Theorem 2(i), the proof in [BF] §11.5 applies without change. For the lower tail the condition of item (16) holds for bounded densities with compact support, at every level. $\square$

**S4 (joint tails without separation).** *Let $F$ be as in Theorem 1 or 7, $\ell\in\mathbb R$. There are $c,C,p_1>0$ such that for every finite $\mathcal C\subset\mathbb Z^m$ and all integers $\kappa_a\ge1$ the numbers $N_a=N(F-\ell;a+(0,1)^m)$ satisfy*
$$\mathbb P\{N_a\ge\kappa_a\ \forall a\in\mathcal C\}\le\prod_{a\in\mathcal C}C\exp\big(-c\,\kappa_a^{1+1/m}(1+\log\kappa_a)^{-p_1}\big).$$
So the counts in unit cells have joint exponential tails (and more) in every dimension; for the fields of (26) and of the first part of (25) this settles the question about such tails under "Still open" on the sheet. The constructor's text proves only the sum over the cells with $\kappa_a\ge C_0$ (Theorem 6).

*Proof.* With the covering of Section 8 (a factor $|\mathsf F|^{|\mathcal C|}$) we may consider the numbers $\kappa_a(F)$ of peaks in $\mathbb B(a,1)$, $a\in\mathcal C$, at most $k_0$ of these points in a ball of radius $1$. Let $h(x)$ be the height of the peak $x$ and $w(h)=h(1+\log h)^{-p_1}$, $p_1=p+2$. *Claim:* $\mathbb E^*\exp(c\sum_xw(h(x)))\le C^{|\mathcal C|}$, the sum over the peaks in $\bigcup\mathbb B(a,1)$ with $h(x)\ge h_0$. In the proof of Proposition 5.1 let $\mathsf Y_j$, $\mathsf Y'_j$ be the numbers of the peaks of class $h_j=2^jh_0$ assigned to centres of large, resp. moderate energy. Then $\mathsf Y_j\le e^{-\kappa_0h_j}\sum_{\mathcal C}\mathfrak e_a(F)$, and $\mathbb E^*\exp(\theta_j\mathsf Y'_j/P_1)\le\exp(2e^{-\theta_j}|\mathcal C|)$ by Hölder's inequality over the $P_1$ families, $\theta_j\asymp h_j(1+\log h_j)^{-p}$. Since $w(2h_j)(1+j)^2\le C\theta_j$ and $\sum_jw(2h_j)e^{-\kappa_0h_j}<\infty$, Hölder's inequality with exponents $\asymp(1+j)^2$ and Lemma 4.1(i) give the claim. Now let $\kappa_a(F)\ge\kappa_a$ for all $a$; factors with $\kappa_a\le C_1$ are trivial, so let $\kappa_a>C_1$. By Lemma 4.1(ii) either $\mathfrak e_a(F)\ge\exp(c_8\kappa_a^{1/m})$, or at least $\kappa_a/2$ peaks in $\mathbb B(a,1)$ have heights $\ge c_8\kappa_a^{1/m}\ge h_0$. So with $\mathsf S=\sum_{\mathcal C}\kappa_a^{1+1/m}(1+\log\kappa_a)^{-p_1}$ one of the sums $\sum_{\mathcal C}\mathfrak e_a(F)$, $\sum_xw(h(x))$ is at least $c\mathsf S$. Use Lemma 4.1(i), the claim and Chebyshev's inequality. $\square$

## 9. Wording that I accept for the sheet

The proposed item (30), "Proof in brief" and the list of changes in §15 of `constructor_A.md` are correct with F1, F2 and F4. For the head:

> verified (passed hostile audit and blind reconstruction); **solved** for the ensembles named in the question. In every dimension $m\ge2$ the number of components concentrates exponentially at the natural speed, in both directions: for Kostlan's ensemble on $\mathbb S^m$, $\mathbb P\{|N(f_n)/n^{m/2}-\nu_{BF}\operatorname{vol}(\mathbb S^m)|>\varepsilon\}\le Ce^{-cn^{m/2}}$, and this speed is exact; for random trigonometric polynomials of degree $T$ on $\mathbb T^m$ (cube, ball or annulus) and band-limited ensembles on $\mathbb S^m$, with $e^{-cT^m}$; and for stationary fields on $\mathbb R^m$, $\mathbb P\{|N_S(R;F-\ell)-\nu(\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^m}$, at every level, for the Bargmann–Fock field and all spectral densities between two Gaussians, for the kernels of (25) that are holomorphic in a strip, and for the fields of finite smoothness of (29); at the level $0$, and for cubes in place of $RS$, also for bounded, compactly supported spectral densities that are bounded below on a ball.

"Not claimed" must stay visible: no condition on $\rho$ that is both necessary and sufficient; the classes listed at the end of Section 5.

## 10. Files

I wrote only this report and `code_audit_A/`. No git command that writes. Third-party papers only in /tmp.

| File | md5 |
|---|---|
| `code_audit_A/iteration.py` | a82b6b368d3be3d91c5de62080c74fe2 |
| `code_audit_A/iteration.txt` | 4a569e0540b614fff27249ba9db0e3d6 |
| `code_audit_A/lemma21.py` | 1d18bb12fe7d66b24962891a28ee7a4f |
| `code_audit_A/lemma21.txt` | c2ce04023ee2d784cedfbaf639c768af |
| `code_audit_A/section6.py` | 11311e3fa084696d7b1612a1aac16516 |
| `code_audit_A/section6.txt` | 260ade8438164813f0145ee5b5b53343 |
| `code_audit_A/theorem5.py` | 7505a769ab91a13e826368d8c3677739 |
| `code_audit_A/theorem5.txt` | 94b8b1e24b7932f7a340f0e0b4166668 |
| `code_audit_A/two_peaks.py` | 18e5e394e772ef3841c2de2649daef36 |
| `code_audit_A/two_peaks.txt` | c296e08929824cdafca4c14ca65a4efd |
