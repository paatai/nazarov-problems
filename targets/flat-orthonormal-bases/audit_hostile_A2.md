Curated by Paata Ivanisvili

# Hostile audit A2 — N187: `constructor_A2.md` (bounded orthonormal bases for arbitrary frequency sets)

Audited file: `constructor_A2.md`, md5 `80e45797a6a337d2419abbbff9b737de` (as in `MAIN_READY_2.txt`), together with the results it uses from `constructor_A.md` (md5 `7d3526b3a95f3f037f1d00aa210f027b`, see `audit_hostile_A.md`). No `blind_*` file on A2 and no `code_blind_*` was read. Work: 21 December 2026, from 23:05 PT.

**DRAFT 3 (23:55 PT): complete except for the numerical tables of §7.**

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
 - An unrefereed preprint of December 2026 on weighted systems of clustered exponentials (Zenodo 24810800) has at most $R$ frequencies per cluster and constants that depend on $R$.
 - The credits of F1 in `audit_hostile_A.md` (Olevskii's problem, Liehr–Taylor–Yu, Ball–Prodromou, Kashin–Szarek, Pisier, Kashin) belong to Theorem 1 of part A and must accompany it here too.

**F3 (§7, angle).** The statement that the angle between the two clusters in $L^2(3I)$ tends to $0$ is called numerical, but no numbers and no script are given. Use the numbers of §7 below (`code_audit_A2/extra_checks.py`), or delete it. It is not used.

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

- A group that is not contained in one $A_l$ contains the last point of $\Xi$ in some $A_l$ and the first point in a later $A_{l'}$; different groups do this for different $l$, so there are at most $k-1$ of them and $r'\le2k-1$. ✓. Sum of the diameters at most $(K+8C_6)N$. ✓.
- (6.1): Remark 4.1 with $2\varepsilon=\frac14$. ✓. $\|b_{i,y}\|\le(n_i/N)^{1/2}\le1$; Bessel constant $C\max_in_i(K_i+1)/N\le C(K+1)$. ✓. Theorem 1 gives $n_i^{1/2}|\langle(u_j)_i,a_{i,y}\rangle|\le C_6C(K)$; the factors $N^{\pm1/2}$ cancel. ✓. The number of terms in $u_j=\sum_i(u_j)_i$ is $r'\le2k-1$. ✓.
- Corollary 8: $k=2$, $A_1=\{0\}$, $A_2=\{D\}$, total length $0$, so $K=1$. ✓. So the two-cluster problem of the sheet is solved for all sizes and distances, with the inner product of $L^2(3I)$ itself.
- Remark 6.1 ✓ (Cauchy–Schwarz over the $r$ groups).

## 7. The attack points of the task, and numerics

NUMERICS-PLACEHOLDER

## 8. Literature and novelty

LITERATURE-PLACEHOLDER

## 9. Match with the question, and accepted wording

WORDING-PLACEHOLDER

## 10. Files

FILES-PLACEHOLDER
