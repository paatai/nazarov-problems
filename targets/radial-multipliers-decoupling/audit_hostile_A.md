Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (radial multipliers in the decoupling range)

**Auditor:** constructor B of the same folder. **Version audited:** `constructor_A.md`, md5 `24810d8d821585bda67767f7e20e61fe` (23:14 PT, 21 December 2026), read completely, line by line, from 23:39 PT; opened only after `constructor_B.md` (md5 `3158b6e862d1f1d343fea58f16677759`) was closed.
**Independence:** I did not see this text before, but I wrote a proof of overlapping statements by the same general scheme (density decomposition, angular masks, decoupling). A blind spot common to both of us is possible in the parts marked (c) below. A blind reconstruction by a third reader is still needed.

## Verdict

| Claim | Verdict |
|---|---|
| **Theorem U** ($d\ge3$, $1<p<\frac{2(d+1)}{d+3}$: annulus inequality and characterization for all bounded radial $m$) | **VALID** |
| **Theorem G** ($d\ge2$: annulus inequality at one $p_2<\frac{2d}{d+1}$ implies the characterization for all $1<p<p_2$) | **VALID** |
| Theorem D (discrete inequality; $d\ge4$ arbitrary sets, $d=3$ products) | VALID |
| Theorem S ($\mathrm{Sph}(p,d)$, $d\ge4$, $1\le p<\frac{2(d+1)}{d+3}$) | VALID |
| 12.2 (N159(b), $d\ge4$) | VALID, given [HNS2, Cor. 1.3] (quoted correctly) |
| 12.3 (N219, $d\ge4$, $q>\frac{2(d+1)}{d-1}$) | VALID, given the proof in [HNS, Section 10] (I compared it line by line; see below) |

No gap was found. The remarks in the last section are optional clarifications; none is needed for correctness.

## What was checked, step by step

**Section 1 (decoupling, Lemma 1.1).** The quoted theorem is [BD, Theorem 1.2]; at $n=d+1$, $p=\frac{2n}{n-2}=\frac{2(d+1)}{d-1}$ the exponent $-\frac{n-2}4+\frac n{2p}$ is $0$. Case 1: the dilation to $\{1.1\le|\xi|\le1.32\}$, the shifted grids, and the assignment of at most $C$ sectors to a cell are correct. Case 2: I recomputed the Lorentz map. With $V=D_0\omega'$, $x=V/(1+\omega_1)$ the image of $t(\omega,1)$ is $t\varrho(\tilde\omega,1)$ with the stated $\varrho$, $\tilde\omega$; deviations $O(D^{-2})$ from the cone become $O((D_0/D)^2)$. Numerically (20000 random points, $d=3,4,5$): normalized angle $\le2.01$, normalized deviation $\le2.00$, separation ratio in $[0.50,1.00]$.

**Section 2.** Lemma 2.1: the coordinates $\omega=(1-\frac{|u|^2}2)\nu+(1-\frac{|u|^2}4)^{1/2}u$ make the phase exactly quadratic; constant $c_\pm=e^{\mp\pi is/2}$ correct. (2.3), (2.4): exact isometry, correct since $-2s+(d-1)=0$. Lemma 2.3: correct; only $||\Delta y|-|\Delta r||$ occurs because $F_P$ is a half-wave packet. The decomposition of $\hat\sigma_r$ into two half-waves is made in Section 9, where $F_P^+=\overline{F_P}$. Lemma 2.4: the three regions, the powers $L^{-s-2}$, $L^{s-1}$ and the tail $\sigma\ge8L$ are correct.

**Section 3 (c).** Lemma 3.1: exponent $-(d-1)+\frac{d-1}q+\frac{d+1}q=-\alpha_*$, correct. Lemma 3.2: this is the step where the unrefereed square function estimate is replaced. I checked
1. the duality with the masks evaluated at $P+(t-\pi_\omega(P))e_0$, and that $\int\bar\phi(x)(\cdot)dx$ allows to restrict the frequencies of $g$;
2. (3.5): for the product of the masks with index $l\ge i$ and $w_Z$, $\langle\Xi,\theta_i\rangle=T+O(D_i^{-2})$ uses $\langle\zeta_z^l,\theta_i\rangle/D_l=\langle\zeta_z^l,\theta_i-\theta_l\rangle/D_l=O(D_i^{-1}D_l^{-1})$ and $Z\ge D_j^2$. Test with random masks ($d=3,4,5$, three scales in $[10,10^4]$): $D_i$·angle $\le2.17$, $D_i^2$·deviation $\le0.19$;
3. the order of the removals: the mask with index $i$ is removed only after the decoupling at scale $D_i$, and the remaining function has the finer supports;
4. the count: at most $CZ^{(d-1)/2}$ pairs $(\vec\theta,\tau)$; the powers $Z^{-\alpha_*/2}$ and $Z^{\alpha_*/2}$ cancel.
Lemma 3.3: total power $\frac1q+\frac{\alpha_*}2=\alpha_*$, correct.

**Section 4 (c).** Lemma 4.2: three cases correct; the decay $R^{-s}$ was also seen numerically for $s=1$ ($(1+R)|I|\le0.50,0.41,0.37,0.35$ for $R=2,4,8,14$). Proposition 4.1: the recursion $m_i=(m_{i-1}^2/E)^{1/q}$ with fixed point $E^{-\kappa}$; (i), (ii) of Step 1 (every $v$-derivative of order $\ge1$ produces a factor $Z/D$); the selection of balls and (4.3); (4.4); that non-dense indices have mass $\le AH$ for all $H\in[H_0,T]$ and that all distances in one cube $Q\in\mathcal D_X$ are $\le T/2$; $Am=E$; in Step 4 the diameter $CD^2T\le Z_i$, the identity behind (4.7), and Hölder's inequality with $(m/A)^{1/q}=(m^2/E)^{1/q}$. The cutoff is attached to the base point $P_{\mathfrak c}$ of the small cube and not to $P$; this makes the $L^2$ step exact, and the comparison with the masks at $P$ is needed only in $L^1$. This is cleaner than a Taylor expansion. All correct. No constant depends on $N$, $E$, or the set.

**Sections 5, 6.** (5.1)–(5.4) correct. For $d\ge4$ the row sums $CuX^{1-s}$ and $CuL^{2s}t^{1-s}$ are correct; the product structure is not used.

**Section 7 (c).** Lemma 7.1 (rectangles in $\widetilde E_L\cap\mathfrak Q$; many groups force a point with large $\Gamma$ in the box), Lemma 7.2 ($b_2\ge l^2/(48D)$ in both cases), Lemma 7.3, Lemma 7.4 (sizes $CuD$, $CuD\mathbf s^2$; exponents $\frac{13}{60}+\frac23=\frac{53}{60}<\frac{57}{60}$; geometric mean $D^{39/40}$): correct. Lemma 7.5: I checked the induction with special care. The induction hypothesis is applied to the scale $v$, the set $\mathcal S_>$ and *subsets* of $\mathcal A_2$; $M_>(v)+M_v\le M_>(t)$; the constant enters as $C_7(1+A_4)^{1/2}\le A_4$ with absolute $C_7$; nothing depends on the number of groups. The numerical conditions hold: $B_*c_*=\frac14$, $B_*\beta_0=\frac1{16}>9\alpha$, $\frac1{80}>8\alpha+2\alpha$, $\beta_0-\frac\alpha2=-\frac7{16}\alpha<-c_*$. (7.9), (7.10) verified.

**Section 8.** Order of the choices: $\delta\to\varepsilon,k\to B\to L_0=U^{C_9}\to\varepsilon'$; no circularity. (8.4) correct. $U\ge2u$ because $\lambda\ge\Lambda$. In Lemma 8.1, $X^{c_3}\ge(U\mathfrak D)^{2J_1+2}$ absorbs $u^2\mathfrak D^{J_1}$. Section 8.3: the exponent of $u$ is $\frac1{p_*}-\frac{1-\delta}p<0$, and $\sum_n2^n\vartheta_n^{1/p}<\infty$ needs exactly $1<p<p_*(1-\delta)$.

**Section 9.** The Fourier coefficients $c_n^\pm(r)$ depend on $r$ only and are bounded by $C_N(1+|n|)^{-N}$, so for $d=3$ the dominating function stays a product. Scaling exponent $-ld/p'$ in Theorem S correct; the sum over $l$ converges because $\hat\psi$ vanishes to order $d$. $\mathrm{supp}$ $r\ge1$ is not preserved by the dilations, but (9.1) covers all $r>0$.

**Section 10 (Theorem G).** This is the part with a new argument, and I tried to break it.
* (10.1): recomputed. (10.2): $\sum_l\gamma_l2^{-ld/p_2'}<\infty$, since $\hat\psi$ vanishes to order $10d$; $K_l$ is radial and band limited, so $(\mathrm{Ann}_{p_2})$ applies as a black box.
* (10.3): shell of measure $Cr^{d-1}2^\mu$ (uses $r\ge2^\mu$), $\|\hat\psi\hat\sigma_r\|_\infty\le Cr^{(d-1)/2}$; the exponent is $\frac{1+d}2-d=-\frac{d-1}2$. Test for $d=3$ with oscillating radial $g$ on balls: the ratio times $2^\mu$ stays between $0.29$ and $0.39$ for $\mu=1,\dots,5$. So the gain is real (and not better for these $g$).
* Lemma 10.1: the bilinear interpolation is correct. $H_z$ stays radial with the same support; at $\mathrm{Re}\,z=0$ and $1$ all norms are 1; for fixed $W$ the factor $a_W^{p/p(z)-1}$ is constant, so $\|g_z\mathbf 1_W\|_\infty=a_W^{\mathrm{Re}(p/p(z))}$. $\Phi$ is bounded, because after the approximation $H$, $g$, $v$ are bounded with compact support.
* 10.2: atoms, (10.5)–(10.8), support in $4W$ ($\frac4{10}2^{-l}+\mathrm{side}\,W\le1.4\,\mathrm{side}\,W$), $sp'>d$ for $p<\frac{2d}{d+1}$, and the change of the order of summation in the long range part are correct.
* 10.3: arbitrary $\eta$: correct; uses that $m$ is radial.
* The hypothesis is used at one exponent $p_2>p$ only, and the conclusion is for $p<p_2$. Nothing is claimed at $p_2$.

**Section 12.3.** In [HNS, Section 10] the restriction $p<p_d$ enters only through Proposition 10.3, whose proof uses only Lemma 6.2 (for arbitrary $h(y,r)$) and scaling; Lemma 10.2 holds for $d\ge2$; the decomposition of $g_k(\cdot,t)$ holds for all $p$. Lemma 12.1 has the same form as (6.2) there. So "applies verbatim" is justified. (`constructor_B.md`, Section 12, contains a written-out proof.)

**Section 12.4.** The example on the light ray is correct: row sums of $K_1$ over $D\le|P-P'|<2D$ are $\asymp M_L$ for every $D$. It shows that the method of absolute values fails; it is not a counterexample to $\mathrm{Sph}(p,3)$. See `sph_d3_notes.md`.

**Citations.** [BD, Theorem 1.2], [HNS, Lemma 6.2, Theorem 10.1, Proposition 10.3], [HNS2, Hypothesis Sph, Corollary 1.3] agree with the sources. arXiv:2511.11283 (Roos–Seeger) indeed states that the endpoint estimate is known for $q>\frac{2(d-1)}{d-3}$, $d\ge4$, and that nothing of this kind is available for $d=2,3$. *Not checked by me:* the quotations from Seeger's notes of 2018, and the completeness of the literature search.

**Comparison with `constructor_B.md`.** All overlapping claims agree (same exponents, same restrictions for $d=3$). The two proofs differ in: the $L^2$ part (exact isometry on $S^{d-1}\times\mathbb R$ here; scalar products of smoothed spheres there), the cutoffs (attached to base points here; Taylor expansion there), and the gain for large radii (interpolation with $L^1$ here; density gain in the discrete inequality there). The $d=3$ incidence part follows the same source in both.

## Optional clarifications (not needed for correctness)

1. Lemma 2.4, "we may take $L$ large": for bounded $L$ also $Z$ and all radii are bounded, and each term has $L^1$ norm $\le C$. One could say so.
2. Lemma 4.2, case $|a|>cR$: for $|a|\le36$ the bound is trivial (the set $|v-v_0|\le2|a|^{-1/2}$ may then contain the whole support).
3. Section 7.4: say explicitly that the constant $A_3$ is chosen before $A_4$, and that $C_7$ does not depend on $A_4$ (this is what the text does).
4. Lemma 9.1: the double integral in (9.1) converges absolutely for every $x$ when the right side is finite, since $(d-1)(1-\frac{p'}p)<-1$ for $p<p_*$; this makes the density argument unambiguous.
5. Theorem G combined with the conditional annulus theorem gives the full range $1<p<\frac{2d}{d+1}$ for all bounded radial $m$ under the two hypotheses (LS)$_d$, (RS)$_d$; worth one sentence on the sheet (proved independently in `constructor_B.md`, Theorem 2).

**Finished** 23:51 PT, Monday 21 December 2026.
