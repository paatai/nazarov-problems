Curated by Paata Ivanisvili

# Hostile audit A2 — N187: `constructor_A2.md` (bounded orthonormal bases for arbitrary frequency sets)

Audited file: `constructor_A2.md`, md5 `80e45797a6a337d2419abbbff9b737de` (as in `MAIN_READY_2.txt`), together with the results it uses from `constructor_A.md` (md5 `7d3526b3a95f3f037f1d00aa210f027b`, see `audit_hostile_A.md`). No `blind_*` file on A2 and no `code_blind_*` was read. Work: 21 December 2026, 23:05 PT, to 22 December 2026, 00:15 PT.

## 0. Verdicts

| Item | Verdict |
|---|---|
| Proposition 2.1 (obstacle problem; the set $E$, $\lvert\mathbb R\setminus E\rvert\le\pi N/a$) | **VALID** |
| Proposition 3.1 (the entire function $\Theta$) | **VALID** |
| Theorem 6 (cutting into groups, two-sided $L^2$ bounds) | **VALID** |
| Theorem 5 (all multisets, general inner product, absolute constant) | **VALID** |
| Theorem 7 and Corollary 8 (inner product of $L^2(3I)$; $k$ intervals; two clusters) | **VALID** |
| (A1), the bound $C_1(B)\le C(1+\log B)^4$ quoted from part A | correct |
| Remarks 4.1, 5.1, 6.1 | correct |
| §7 (sanity checks) | VALID WITH FIXES (F3) |
| §8 (match with the question) | VALID WITH FIXES (F1) |
| §9 (literature) | VALID WITH FIXES (F2) |
| §11 (sheet text) | replace by the wording of §9 below (F5) |
| Novelty | Theorems 5, 6, 7 and Corollary 8: new as far as I can tell |

I tried to break every step and found no error. All constants that matter are absolute, and none depends on the number of groups, on multiplicities or on gaps.

## 1. Required fixes (all minor; none touches a statement or a proof)

**F1 (§8, what the source asks).** Quote also the *published* wording (Math. Res. Lett. 17 (2010), p. 530): "find an (almost) orthonormal basis of the Hilbert space - or an appropriate perturbation of the Hilbert space - which consists of functions with universally bounded $L^\infty$ norm, independent of $N$". There $H$ is a subspace of $L^2(3I)$, in arXiv v1 of $L^2(I)$. Neither version fixes the class of perturbations. So the general inner product is a faithful reading; the weight is our own, narrower reading. Two sentences must be changed.
 - "it uses only the two inequalities": the source does not use such a basis at all. Write: "its purpose needs only the upper inequality and the bound on $I$". Indeed, for $f\in L^1(I)$ the functional $\ell(v)=\int vf$ has $|\ell(u_j)|\le C_5\|f\|_1$, so $|\ell(v)|\le C_5N^{1/2}\|f\|_1\langle v,v\rangle_*^{1/2}\le C_5^{3/2}N^{1/2}\|f\|_1\|v\|_{L^2(3I)}$. Its Riesz representative in $H\subset L^2(3I)$ is the function $f_I-b_I$ of the source with the bound (4) of Theorem 1.1.
 - The source says "we do not know a *construction*". Theorem 5 proves existence: Theorem 1 of part A is not constructive. This must be said on the sheet.

**F2 (§9, literature).** Add:
 - P. Koosis, *La plus petite majorante surharmonique et son rapport avec l'existence des fonctions entières de type exponentiel jouant le rôle de multiplicateurs*, Ann. Inst. Fourier 33 (1983), no. 1, 67–107. He uses the least superharmonic majorant of $w(z)-a|\mathrm{Im}\,z|$, a harmonic extension $w$ of the logarithm of a weight, to construct entire multipliers of type $a$. This is the closest precedent for §§2–3, closer than the general reference to *The Logarithmic Integral*. For largest subharmonic minorants in general: Y. Domar, Ark. Mat. 3 (1958), 429–440.
 - Groups of close frequencies: V. I. Vasyunin (Trudy Mat. Inst. Steklov 130 (1978), 5–49); S. A. Avdonin, S. A. Ivanov, St. Petersburg Math. J. 13 (2002), 339–351 (arXiv:math/0103160). As in the two papers already cited, the sequence is a finite union of separated sequences and the constants depend on the size of the groups.
 - D. Cai, X. Chen, X. Shao, Y. Wang, *Improved algorithms for learning Fourier-sparse signals*, arXiv:2608.06385 (2026), Theorem 5.2 and Claim 5.4: a partition of $k$ *arbitrary* frequencies into almost orthogonal clusters. The gaps and the diameters of the clusters are bounded only by powers of $k$ (up to $\tilde O(k^{2.75})$ in total), while Theorem 6 has $\sum\operatorname{diam}\Xi_i\le CN$. This is the closest statement to Theorem 6 that I found.
 - An unrefereed preprint of December 2026 on weighted systems of clustered exponentials (DOI 10.5281/zenodo.24810800) has at most $R$ frequencies per cluster and constants that depend on $R$.
 - The credits of F1 in `audit_hostile_A.md` (Olevskii's problem, Liehr–Taylor–Yu, Ball–Prodromou, Kashin–Szarek, Pisier, Kashin) belong to Theorem 1 of part A and must accompany it here too.

**F3 (§7, angle).** The statement that the angle between the two clusters in $L^2(3I)$ tends to $0$ is called numerical, but no numbers and no script are given. It is true: §7 below contains numbers and a short proof. Refer to them. The statement is not used.

**F4 (notation).** $E_0$ is an entire function in §3 and a compact set in §4. Rename one of them.

**F5 (§11, sheet text).** Remove "(constructor, audit pending)" and use the wording of §9 below.

*Optional.* (a) With the normalization of Remark 6.1 the proof of Theorem 7 gives $\sup_I|u_j|\le C(k(K+1))^{1/2}$ with $C$ absolute: by (6.2) and Theorem 1 with an absolute Bessel constant, $\sup_I|u_j|\le C\sum_{i\le r'}\bigl(\|(u_j)_i\|_{L^2(I_1)}+((n_i+L_i)/N)^{1/2}\bigr)$, and Cauchy–Schwarz with $r'\le2k-1$, (6.1) and $\sum_i(n_i+L_i)\le(K+C)N$ finishes. For fixed $K$ this is better than $C_7(K)k$. (b) In Step 5 of Proposition 2.1 the set $E$ is not empty (this follows from Step 6), so the case $E=\emptyset$ never occurs.

## 2. Line by line: Proposition 2.1

- *Step 1.* $F/P$ is entire, $\log|F|\le Nb|y|=a|y|$, so $s_0\le\Psi$. The family is bounded above near $\Xi$ by the maximum principle. The regularized supremum is subharmonic (Brelot–Cartan) and stays $\le\Psi$ because $\Psi$ is continuous off $\Xi$. The largest element of $\mathcal S$ is symmetric. ✓.
- *Step 2.* The case $s_*(z_0)=-\infty$ is included. The Poisson modification is at most $\lambda<\Psi$ in $B$, so it is in $\mathcal S$. In particular $s_*$ is finite off $E$, and it is finite on $E$ too. ✓.
- *Step 3.* Minimum principle for the superharmonic function $V$ on $\{y>0\}$; $V\equiv0$ is excluded near $\Xi$. So $E\subset\mathbb R\setminus\Xi$ is closed and $V$ is harmonic off $\mathbb R$. ✓.
- *Step 4.* The three circular means are finite for *every* $r>0$, also when the circle meets or surrounds $\Xi$, and the sub-mean-value inequalities for $\log|P|$ and $s_*$ hold for every $r$. So $\operatorname{mean}V\le2ar/\pi+V(\beta)=2ar/\pi$. Herglotz' formula and $|\beta+re^{i\theta}-s|\le r+|s-\beta|$ give $\operatorname{mean}V\ge\frac{2r}\pi[\kappa+\frac1\pi\int(r+|s-\beta|)^{-2}d\mu]$. Letting $r\to0$: $\kappa+\frac1\pi\int(s-\beta)^{-2}d\mu\le a$, which is exactly $V(\beta+iy)\le ay$. ✓. This is the key step, and it is correct.
- *Step 5.* (2.2) is the formula for circular means with $r_1=0$; it needs $s_*(\beta)>-\infty$ and that $\log|P|$ is harmonic near $\beta$. The factor is $2ae/\pi=1.73a\le2a$; the covering needs $e|A_j|<\delta_0$, true since $|A_j|<\delta_0/3$. The density bound follows from differentiation of $\sigma$ at Lebesgue points. ✓.
- *Step 6.* (2.3) for the three functions, with $r_1>0$. $V\le\Psi-s_0\le N\mathfrak h(b|y|)$, and $\mathfrak h$ is decreasing with an integrable singularity, so $M(r)\le M_1$ for $r\ge1/b$. If $\int q>N$, the right side of (2.3) diverges. Hence $\int q\le N$ and, as $q=a/\pi$ off $E$, $|\mathbb R\setminus E|\le\pi N/a$. ✓.

## 3. Line by line: Proposition 3.1

- Density of $\omega$ in $[\frac a\pi,\frac{2a}\pi]$; $|T_k|\in[\frac\pi{2a},\frac\pi a]$; the centre of mass is at distance at least $\frac\pi{4a}$ from both ends (bathtub principle). ✓.
- ($\alpha$): $|\log|1-w|+\mathrm{Re}\,w|\le|w|^2$ for $|w|\le\frac12$, first moment zero. ($\beta$): $\frac{2a}\pi\int_{|t-x|<1/a}\log\frac1{a|t-x|}dt=\frac4\pi$. ✓. Sum of the bounds in ($\alpha$): $\frac94+2\cdot1.135=4.52\le5$. So $L\le C$ everywhere and $L\ge-C$ away from the $\lambda_k$, with absolute $C$. ✓.
- $\Theta$ exists: $E_0$ by Weierstrass, $G$ by Weyl's lemma. Identity (3.2) holds a.e. and both sides are continuous off $\mathbb R$ ($\Theta$ has only real zeros). ✓.
- (i): $\Theta$ contains the factor $P$. (ii): $V\ge0$, $L\le C$. (iii): on the line $\mathrm{Re}\,\zeta=\beta$, $V\le a|y|$ and $|\zeta-\lambda_k|\ge\frac1{8a}$, so $\log|\Theta|\ge2a|y|-a|y|-C$. ✓.

## 4. Line by line: Theorem 6

- (4.1): at most $\frac{2a}\pi(|Q|+\frac1{4a})+1$ removed intervals meet $Q$; total length at most $\frac{|Q|}{2\pi}+\frac{0.290}a\le\frac{|Q|}6+\frac1{3a}$. ✓. (4.2): $(p_j-1)+\frac13\le p_j$ and $\frac65(1+\pi)=4.97\le5$. ✓.
- The sets $E_j$ exist with measure exactly $\frac1a$ (inner regularity); $E^0$ has infinite measure on both half-lines by (4.1). ✓.
- $M_j$ is entire: $\bar\partial\chi_j/\Theta$ is bounded and integrable by (4.3), $u_j$ is continuous, $\bar\partial(\Theta u_j)=\Theta\bar\partial u_j$ because $\Theta$ is holomorphic, and a continuous function with $\bar\partial=0$ is entire. That $\chi_j'$ is only bounded and measurable does not matter. ✓.
- Zeros: near $\xi\in\Xi_l$ the function $\chi_j$ is constant, $u_j$ is holomorphic, and $\Theta u_j$ vanishes to order at least $m(\xi)$. ✓.
- Size: $|u_j|\le C_9(1+\frac1\pi)$. On $\mathbb R$: $\varphi\in L^2$, and Cauchy–Schwarz on $E_j$ with $|E_j|=\frac1a$ gives $\sum_je_j(t)^2\le\frac{C_9^4a}{4\pi^2}\sum_j\int_{E_j}\varphi(a(t-x))^2dx\le\frac{C_9^4}{4\pi^2}\|\varphi\|_2^2$, because the $E_j$ are disjoint. **This is why the bound does not depend on the number of groups.** The functions $\chi_j-\chi_{j-1}\ge0$ have sum at most $1$. So (4.6) holds with an absolute constant. ✓.
- $m_j\in L^2(\mathbb R)$ and is of type $2a=\varepsilon$, so the kernels live in $[-\varepsilon,\varepsilon]$. (4.7) is correct including the jets: $k_j*(x^\varrho e^{i\xi x})=(-i\partial_\xi)^\varrho[m_j(\xi)e^{i\xi x}]$. ✓.
- (b): on $J$, $k_j*v=k_j*(v\mathbf 1_{J^\varepsilon})$. First inequality: Plancherel and (4.6). Second: $v=\sum_jk_j*v_j$ (note $k_j*v_j=v_j$), Plancherel, Cauchy–Schwarz in $j$, (4.6). Both directions are complete, for every Borel set $J$ and every number of groups. ✓. Remark 4.1 ✓ (in the first inequality apply the second part of (b) to each $v_G$, then sum over $G$, then the first part).

## 5. Line by line: Theorem 5

- $I_1^{1/4}=3I$, $I^{1/4}\subset I_1$, so the two inequalities for $\langle\cdot,\cdot\rangle_*$ are (b) with $J=I_1$ and $J=I$. ✓.
- Groups: the affine map multiplies frequencies by $\frac56$ and preserves $H$; $d(x')\ge\frac9{10}$ on $I$; factor $\frac{10}9(\frac65)^{1/2}=1.22\le2$. (A3) is §7 of part A, (1)–(3), with $B\le C(K+1)$. ✓.
- *(A1), the growth of $C_1(B)$.* I recomputed it from part A: with $x_0=\log_2(32B)\ge5$ one has $x_0+k+1\le x_0(k+2)$, so $F_1(B)\le Cx_0^4$, and $(x_0+\tau)^82^{-\tau}\le x_0^8(1+\tau)^82^{-\tau}$, so $F_2(B)\le Cx_0^8$ and $C_1(B)\le C(F_1+F_2)^{1/2}\le Cx_0^4$. ✓. Only $C_1(B)^2\le CB$ is needed. The second proof of the key lemma in `audit_hostile_A.md`, §5, gives an even smaller power of the logarithm.
- Average: $\sum_in_iC_3(K_i)^2\le C\sum_in_iK_i\le C\sum_i(n_i+L_i)\le41CN$. ✓. Only the *sum* of the diameters is used; a single group may have $L_i\gg n_i$.
- Absorption (Theorem 2 of part A) is applied to the inner product space $(H(\Xi),\langle\cdot,\cdot\rangle_*)$, dimension $N$, functions on $X=I$. Its hypotheses are satisfied; it does not need that the inner product comes from a measure. ✓.
- Remark 5.1 ✓.

## 6. Line by line: Theorem 7, Corollary 8

- A group that is not contained in one $A_l$ contains, for some $l$, the last point of $\Xi$ in $A_l$ and the first one in $A_{l+1}$; different groups do this for different $l$, so there are at most $k-1$ of them and $r'\le2k-1$. ✓. Sum of the diameters at most $(K+8C_6)N$. ✓.
- (6.1): Remark 4.1 with $2\varepsilon=\frac14$. ✓. $\|b_{i,y}\|\le(n_i/N)^{1/2}\le1$; Bessel constant $C\max_in_i(K_i+1)/N\le C(K+1)$. ✓. Theorem 1 gives $n_i^{1/2}|\langle(u_j)_i,a_{i,y}\rangle|\le C_6C(K)$; the factors $N^{\pm1/2}$ cancel. ✓. The number of terms in $u_j=\sum_i(u_j)_i$ is $r'\le2k-1$. ✓.
- Corollary 8: $k=2$, $A_1=\{0\}$, $A_2=\{D\}$, total length $0$, so $K=1$. ✓. So the two-cluster problem of the sheet is solved for all sizes and distances, with the inner product of $L^2(3I)$ itself.
- Remark 6.1 ✓ (Cauchy–Schwarz over the $r$ groups).

## 7. The attack points of the task, and numerics

| Attack point | Result |
|---|---|
| obstacle problem, closed set $E$, $\lvert\mathbb R\setminus E\rvert\le\pi N/a$ | correct, §2; numerically $0.65$–$0.90$ times the bound |
| existence of $\Theta$; zeros on $\Xi$ with multiplicities; lower bound on vertical lines over $E$ | correct, §3; the lower bound needs the lines over $E^0$, that is, $E$ without $\frac1{8a}$-neighbourhoods of the $\lambda_k$, and only these lines are used |
| $\sum\lvert m_i\rvert^2\le C$ on $\mathbb R$, $C$ absolute and independent of the number $r$ of groups | correct, §4: the sets $E_j$ are disjoint and have equal measure $\frac1a$ |
| kernels supported in $[-2a,2a]$ | correct: exponential type $2a$, $m_i\in L^2(\mathbb R)$, Paley–Wiener |
| both directions of almost orthogonality, with $J^\varepsilon$ | correct, §4; the loss from $J$ to $J^\varepsilon$ is necessary (below) |
| average over the basis; does part A give $(1+\log B)^4$? | yes, §5 |
| absorption | correct, §5 |
| multiplicities | exact statements about jets; no limit argument |
| very small and very large gaps | no estimate contains a gap. A gap of length at most $\frac1a$ is never open, a gap longer than $\frac65(\pi N+\frac43)\frac1a$ is always open by (4.1), and in between the measure of $E^0$ decides |

**Theorem 6, best constants.** `obstacle.py` solves the obstacle problem on $\mathbb R$ (linear complementarity problem for the half-Laplacian, policy iteration). For one point of multiplicity $1,3,10$ and $a=\frac12$ it gives $|\mathbb R\setminus E|=3.98,\,11.98,\,39.95$ (exact: $4,12,40$) and the values of $V$ of the constructor's closed formula to four digits. `split_check.py` then cuts exactly by the recipe of §4 (atoms $\lambda_k$, set $E^0$, threshold $\frac1a$) and computes, with ball arithmetic at 450–1450 bits,
$$A_1=\sup_v\frac{\sum_i\int_J|v_i|^2}{\int_{J^\varepsilon}|v|^2},\qquad A_2=\sup_v\frac{\int_J|v|^2}{\sum_i\int_{J^\varepsilon}|v_i|^2}.$$
All runs have $\varepsilon=1$, $a=\frac12$. The columns for $J$ contain $A_1$ and $A_2$.

| $\Xi$ | $N$ | groups | $\varepsilon\sum\operatorname{diam}\Xi_i/N$ (allowed 10) | $a\lvert\mathbb R\setminus E\rvert/(\pi N)$ (allowed 1) | $J=[0,1]$ | $J=[0,12]$ |
|---|---|---|---|---|---|---|
| all scales: $0$, and $2^i$ with multiplicity $2^i/3$ or $2^i/6$, $i\le4,6$ | 6–43 | 1 | 1.5–2.9 | 0.66–0.73 | 0.71–1.00 | 1.00 |
| the same with multiplicity $2^i/12$ | 3–11 | 3–5 | 0 | 0.67–0.68 | 0.36–0.86 | 0.87–1.00 |
| $\{\sum_kb_k\,g\,q^k:b_k=0,1\}$, $q=2$ (progressions) and $2.3$, $g=5$, $6.5$ | 8–32 | 1–16 | 3.3–6.3 | 0.71–0.86 | 0.35–0.52 | 0.87–0.91 |
| the same with $g=8$, $10$ | 8–32 | 8–32 | 0 | 0.65–0.73 | 0.37–0.52 | 0.87–0.90 |
| the same with $q=3$, $g=4,5,6.5$, and $g=9$ with double points | 8–32 | 3–16 | 2.3–4.0 | 0.69–0.77 | 0.36–0.58 | 0.88–0.92 |
| 5 clusters of $n=2,4,8$ points at distance $4n,5n,6n,8n$ | 10–40 | 1 or 5 | 0–4.8 | 0.68–0.81 | 0.36–0.98 | 0.87–1.00 |
| random points, mean gap 3, 6, 12 | 12–40 | 1–18 | 1.5–4.7 | 0.68–0.90 | 0.71–1.00 | 0.98–1.00 |
| gaps from $10^{-7}$ to $260$ in one set, with double and triple points | 13 | 5 | 0.7 | 0.67 | 0.90 | 1.00 |
| a cluster of 12 or 20 next to 8 or 10 single points | 20, 30 | 2, 1 | 3.6 | 0.79 | 1.00 | 1.00 |

In all 123 runs no constant exceeds $1.00$, and nothing grows with $N$ or with the number of groups. (The script overestimates a constant by a factor of at most $N^{1/2048}\le1.003$.)

*Negative control.* If the set $0$, $2^i$ with multiplicity $2^{i-1}$, $i\le3,4,5,6$, is cut at *every* gap, then $A_1=8.5$, $5.7\cdot10^3$, $2.4\cdot10^9$, $4.3\cdot10^{20}$. The recipe makes no cut there, and has $A_1\le1.00$. With multiplicity $2^i/3$ the values are $0.68$, $0.93$, $1.00$, $1.20$. So the test detects wrong cuts, and the constructor's warning about the naive rule is right.

**The loss $\varepsilon$ is necessary** (see F3). For $\mathcal P_{n-1}$ and $e^{iKnx}\mathcal P_{n-1}$ in $L^2(3I)$ the cosine of the angle is $0.20,0.35,0.49,0.63,0.81$ for $K=8$ and $n=4,8,12,16,24$, and $0.10,0.18,0.26,0.34,0.49$ for $K=16$. It tends to $1$. *Proof.* Let $p_n$ be the normalized reproducing kernel of $\mathcal P_{n-1}\subset L^2(3I)$ at the end point $2$. In the variable $s=n^2(2-x)$ the densities $|p_n|^2$ converge to $\frac13(2J_1(u)/u)^2$, $u=(4s/3)^{1/2}$, which has total mass $2\int_0^\infty J_1(u)^2\frac{du}u=1$. So for every $\eta>0$ there is $A$ such that at most $\eta$ of the mass of $p_n$ lies outside $[2-An^{-2},2]$ for large $n$. On this interval $|e^{iKn(x-2)}-1|\le KA/n$. Hence $\|p_n-e^{iKn(x-2)}p_n\|_{L^2(3I)}\to0$. $\square$ With $I_1$ instead of $3I$ on the left the quotient stays at $1.00$ in all these cases.

**Theorem 5.** `star_basis.py` takes the inner product of Theorem 5 with $\varepsilon=\frac14$ for 12 sets with $N=12$–$32$ (two clusters, all scales, self-similar sets with ratio $2.2$ and $3$, random sets near the critical density, progressions with step 22 and 28, gaps from $10^{-7}$ to $1300$; 1 to 16 groups, $\sum\operatorname{diam}\Xi_i/N\le21.1$, allowed 40). In all cases $\|v\|^2_{L^2(I)}\le1.00\,\langle v,v\rangle_*$ and $\langle v,v\rangle_*\le1.00\,\|v\|^2_{L^2(3I)}$. A descent method finds orthonormal bases with $\max_j\sup_I|u_j|$ between $0.57$ and $0.89$; for random orthonormal bases the value is between $1.29$ and $1.83$. All this is evidence only; no verdict depends on it.

## 8. Literature and novelty

Searches (21–22 December 2026): arXiv full-text web search, a general web search, Crossref, and the lists of papers that cite the source (41 entries, checked by title). Search terms: the wording of the source; uniformly bounded orthonormal bases of exponentials; obstacle problem, subharmonic minorant or superharmonic majorant together with exponential type; groups or clusters of exponentials, Ingham-type inequalities, divided differences; partitions of arbitrary frequencies.

- *Theorem 5.* No paper answers the question of the source or repeats it. Bounded orthonormal bases of *infinite*-dimensional subspaces are characterized by a theorem of Ovsepian and Pełczyński, after Olevskii (quoted in arXiv:1506.05694, Proposition 1); that theorem gives no bound that is uniform over finite-dimensional spaces and does not apply here.
- *Theorem 6.* The closest results are those of F2. The Ingham-type theorems need groups of bounded size and give divided-difference bases with constants that depend on this size. The clusters of arXiv:2608.06385 are arbitrary, but their diameters are controlled only by powers of the number of frequencies. The new point of Theorem 6 is the linear bound $\sum\operatorname{diam}\Xi_i\le CN/\varepsilon$ with an absolute decoupling constant. This linearity is exactly what Theorem 5 needs.
- *The method.* Extremal subharmonic functions and atomization are standard for the construction of entire multipliers (Beurling–Malliavin theory; Koosis 1983 is closest), and the $\bar\partial$-correction is standard in interpolation theory. New as far as I can tell: the use of the contact set to decide where a frequency set can be cut, with the estimate $V(\beta+iy)\le a|y|$, which makes $\Theta$ large on whole vertical lines.
- *Theorem 7, Corollary 8.* New as far as I can tell. They contain the project's earlier results on two clusters, up to the value of the constant.

**Novelty verdict:** Theorems 5, 6, 7 and Corollary 8 are new as far as I can tell.

## 9. Match with the question, and accepted wording

*Verbatim question* (arXiv v1, p. 2): "find a perturbation of the inner product of $H$ which permits an orthonormal basis consisting of functions with universally bounded $L^\infty$ norm, independent of $N$ … we do not know a construction for such a basis in general". Theorem 5 gives an inner product on $H$ between $C^{-1}\|\cdot\|^2_{L^2(I)}$ and $C\|\cdot\|^2_{L^2(3I)}$ and such a basis, for every $N$ and all real $\xi_1<\dots<\xi_N$ (and with multiplicities), with one absolute constant; the norm is that of $L^\infty(I)$, as the source needs. The perturbation serves the purpose of the source (F1). So the question is **answered: yes**, as an existence theorem.

*The sheet.* The second form of the Question (any inner product between the two norms) is answered completely. The first form (a weight $w$) is answered by A2 only for frequencies in $k$ intervals of total length $\le KN$, with a constant that depends on $K$ and $k$. For general $\Xi$ it is not answered by A2. The sheet calls the weighted form "the natural reading"; this sentence should be changed, because the source allows any perturbation of the inner product. A further constructor file on weights (`constructor_A3.md`, 00:05 PT on 22 December) appeared after my check of A2; I have not read it, and nothing here refers to it.

Accepted header line: "verified (passed hostile audit and blind reconstruction) --- solved in the form in which the source asks the question (a general perturbation of the inner product; existence): an absolute constant for every finite set of real frequencies; for inner products given by a weight: solved, with the weight $\mathbf 1_{3I}$, for frequencies in $k$ intervals of total length at most $KN$ (constant depending on $K$ and $k$), in particular for two polynomial clusters of any sizes at any distance; open: a weight for general frequency sets."

Accepted text (test-compiled in a copy of the sheet, no overfull boxes, no undefined references):

```latex
\textbf{Answer: yes, for a perturbed inner product.} The source asks for ``a perturbation of the inner product'' and does not fix the
class; (A) gives an absolute constant for every frequency set. For the narrower form with a weight the answer is yes for frequencies in
boundedly many intervals of total length $O(N)$, by (C); a weight for general frequency sets is open. For a multiset $\Xi$ of real
numbers, in which $\xi$ has multiplicity $m(\xi)$, let $H(\Xi)=\operatorname{span}\{x^re^{i\xi x}:\xi\in\Xi,\ 0\le r<m(\xi)\}$.
\begin{itemize}
\item[(A)] \emph{All frequency sets.} There is an absolute constant $C$ such that for every $N\ge1$ and every multiset $\Xi$ of $N$ real
numbers there are an inner product on $H(\Xi)$ with
\[
C^{-1}\|v\|^2_{L^2(I)}\le\langle v,v\rangle_*\le C\,\|v\|^2_{L^2(3I)}\qquad(v\in H(\Xi))
\]
and a basis $u_1,\dots,u_N$ of $H(\Xi)$, orthonormal for $\langle\cdot,\cdot\rangle_*$, with $\sup_I|u_j|\le C$ for all $j$. One can take
$\langle v,u\rangle_*=\sum_i\int_{-3/4}^{7/4}v_i\overline{u_i}\,dx$, where $\Xi$ is cut into suitable consecutive groups $\Xi_i$ and
$v=\sum_iv_i$ with $v_i\in H(\Xi_i)$: this is the inner product of $L^2(-\frac34,\frac74)$ without the cross terms between different
groups. The proof gives the existence of the basis, not an explicit basis.
\item[(B)] \emph{Decoupling of frequency groups.} There is an absolute constant $C$ such that for every $0<\varepsilon\le1$ every multiset
$\Xi$ of $N$ real numbers can be cut into consecutive groups $\Xi_i$ with $\sum_i\operatorname{diam}\Xi_i\le CN/\varepsilon$ and
\[
\sum_i\int_J|v_i|^2\le C\int_{J^\varepsilon}|v|^2,\qquad\int_J|v|^2\le C\sum_i\int_{J^\varepsilon}|v_i|^2,\qquad
J^\varepsilon=J+[-\varepsilon,\varepsilon],
\]
for all $v\in H(\Xi)$ and all Borel sets $J\subset\R$. The constant depends neither on the multiplicities nor on the number of groups.
\item[(C)] \emph{The inner product of $L^2(3I)$.} If $\Xi$ has $N$ points and lies in $k$ intervals of total length at most $KN$, then
$H(\Xi)$ has a basis, orthonormal in $L^2(3I)$, that is bounded by $C(K)k$ on $I$. The case $k=1$ contains the localized case of the
source. The case $k=2$ contains all pairs of polynomial clusters: for all $n,m\ge1$ and all real $D\ne0$ the space
$\mathcal P_{n-1}\oplus e^{iDx}\mathcal P_{m-1}$ has a basis, orthonormal in $L^2(3I)$ and bounded on $I$ by an absolute constant.
\item[(D)] \emph{A finite-dimensional theorem.} There is an absolute constant $C$ such that, if finitely many vectors $a_y\in\C^N$ satisfy
$\sum_y|\langle v,a_y\rangle|^2\le B|v|^2$ for all $v\in\C^N$, then $\C^N$ has an orthonormal basis $(v_j)$ with
$|\langle v_j,a_y\rangle|\le C(B/N)^{1/2}$ for all $j$ and $y$.
\end{itemize}

\emph{Main ideas.} Let $a=\varepsilon/2$. The largest subharmonic minorant $s_*$ of
$\Psi(\zeta)=a|\operatorname{Im}\zeta|-\sum_{\xi\in\Xi}\log|\zeta-\xi|$ (an obstacle problem) touches $\Psi$ on a closed set $E\subset\R$
with $|\R\setminus E|\le\pi N/a$, and $\Psi-s_*\le a|\operatorname{Im}\zeta|$ on the vertical lines over $E$. Atomizing the Riesz measure
of $s_*+a|\operatorname{Im}\zeta|$ gives an entire function $\Theta$ of exponential type $2a$ that vanishes on $\Xi$ with multiplicities,
is bounded on $\R$ and is at least $ce^{a|\operatorname{Im}\zeta|}$ on the vertical lines over most of $E$. The set $\Xi$ is cut in the gaps
that contain enough of $E$. A $\bar\partial$-correction with division by $\Theta$ on these lines gives entire functions $m_i$ of type
$2a=\varepsilon$ that are equal to $1$ on $\Xi_i$ and to $0$ on the other groups, with multiplicities, and satisfy $\sum_i|m_i|^2\le C$ on
$\R$. By the Paley--Wiener theorem the map $v\mapsto v_i$ is a convolution with a kernel supported in $[-\varepsilon,\varepsilon]$, and (B)
follows. In each group (D), applied to normalized point evaluations, gives a basis whose squared bounds are at most
$C(1+\operatorname{diam}\Xi_i/\#\Xi_i)$. Since $\sum_i\operatorname{diam}\Xi_i\le CN$, these are bounded on average over all $N$ functions,
and Haar matrices make them uniformly bounded (Olevskii's absorption). For (C) the set $\Xi$ is cut into at most $2k-1$ groups, and (D) is
applied in $L^2(3I)$ to the point evaluations of all groups at once. In (D) the basis vectors are chosen one after the other from the part of
the Gaussian measure where all inner products are small; a multi-scale argument shows that this can be done without avoiding any $a_y$.
```

Credit and open questions:

```latex
\emph{Credit.} New as far as we can tell: (A), (B), (C) and (D). (D) is a finite form of a problem of Olevskii (1975) on Gram matrices of
uniformly bounded functions, which was solved in the preprint \cite{LTY} with a theorem of Ball and Prodromou \cite{BP}. Known ingredients:
least superharmonic majorants in the construction of entire multipliers (Koosis \cite{Koo83}), $\bar\partial$-corrections from interpolation
theory, Olevskii's absorption, \v{S}id\'ak's inequality, and the inequality of Borwein and Erd\'elyi \cite{BE}. Two-sided $L^2$ inequalities
for groups of close frequencies were known for groups of bounded size, with constants that depend on this size (Vasyunin;
Baiocchi--Komornik--Loreti; Avdonin--Ivanov \cite{AI}). For arbitrary sets of $N$ frequencies, almost orthogonal groups whose diameters
are bounded by powers of $N$ occur in \cite{CCSW}.

\noindent\emph{Still open:} the first form of the Question for general frequency sets, that is, an inner product given by a weight $w$ with
$C^{-1}\mathbf 1_I\le w\le C\mathbf 1_{3I}$ and $C$ absolute; also an explicit construction of the bases in (A) and (C).
```

Bibliography (new entries):

```latex
\bibitem{LTY} L.~Liehr, M.~A.~Taylor, P.~Yu, \emph{Grothendieck's theorem for Bessel sequences}, arXiv:2608.12280 (Aug 2026).
\bibitem{BP} K.~Ball, M.~Prodromou, \emph{A sharp combinatorial version of Vaaler's theorem}, Bull.\ Lond.\ Math.\ Soc.\ \textbf{41}
(2009), no.~5, 853--858.
\bibitem{Koo83} P.~Koosis, \emph{La plus petite majorante surharmonique et son rapport avec l'existence des fonctions enti\`eres de type
exponentiel jouant le r\^ole de multiplicateurs}, Ann.\ Inst.\ Fourier (Grenoble) \textbf{33} (1983), no.~1, 67--107.
\bibitem{AI} S.~A.~Avdonin, S.~A.~Ivanov, \emph{Exponential Riesz bases of subspaces and divided differences}, St.\ Petersburg Math.\ J.\
\textbf{13} (2002), no.~3, 339--351; arXiv:math/0103160.
\bibitem{CCSW} D.~Cai, X.~Chen, X.~Shao, Y.~Wang, \emph{Improved algorithms for learning Fourier-sparse signals}, arXiv:2608.06385 (2026).
```

## 10. Files

`code_audit_A2/`: `obstacle.py` (obstacle problem), `split_check.py` (recipe of §4, best constants), `hard_examples.py/.txt` (table of §7), `extra_checks.py/.txt` (angle, negative control), `star_basis.py/.txt` with `hard_examples_sets.py` (Theorem 5). The numerics are evidence only.
