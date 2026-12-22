Curated by Paata Ivanisvili

# Hostile audit A of `nodal-half-plane/constructor_A.md` (N093, part (a), $m=2$)

Audited file: the reduced version, md5 d61fce5eb3e6cece34faaae83a71a647 (156 lines, dated 01:28 PT, 22 December 2026), the same at the end (01:48 PT, 22 December 2026). Before it appeared I had read and checked in full the longer version with md5 e7a4c2b8a7ce1f02bb1d2c173ba230da (243 lines), which also treats fields with a rotation symmetry; see Section 4. The version named in the task (md5 5737b800...) was no longer on disk. No `blind_*` file was opened.

## 0. Verdicts

| Claim (numbers of the reduced version) | Verdict |
|---|---|
| **Theorem 1**: only finitely many unbounded nodal domains $\Rightarrow$ in all half-planes $\{x_2\ge t\}$, $\{x_2\le t\}$ all nodal domains and all level lines are bounded; no symmetry | **VALID** |
| the example (spectral density bounded below near $0$, eight moments) by Severo's theorem | **VALID** |
| **Corollary 2** | **VALID** |
| **Theorem 3** (rates): (i) $CR^{-c}$, (ii) $C(\log R)^{-c}$ for isotropic fields with spectrum in an annulus | **VALID**, given Theorem 2 of `nodal-large-components` (passed hostile audit and blind reconstruction) |
| Lemmas 3.1, 4.1-4.3, displays (5.1)-(5.5) | **VALID** |
| Section 7 (novelty), Section 9 (sheet text) | **VALID** with the small additions F1, F2 |
| *Superseded version:* half-planes for fields invariant under the rotation by $\frac\pi2$ or $\frac{2\pi}3$; corollary for spherical harmonics | **VALID** as well (Section 4) |

I found no gap. Nothing is claimed about the whole plane.

## 1. Theorem 1 and Corollary 2, line by line

- **Hypotheses.** (G) is weaker than in the first version: $\rho$ not carried by a line through $0$ (non-degeneracy of $\nabla F$), and $\rho\{\omega_1=c\}=0$ for every $c$. The second condition says that the unitary group of the horizontal shifts has no eigenvalues on the first chaos, so these shifts are ergodic. Only horizontal ergodicity is used; vertically only stationarity is used (3.3). Correct.
- **Regularity on the boundary line.** Bulinskaya for $(F,\partial_{e}F)$ on the lines with rational height; irrational heights by $H_t\subset H_{t'}$, $t'<t$. Critical points of $F$ on $\ell_t$ play no role; tangencies of $Z$ to $\ell_t$ are excluded for rational $t$.
- **$\mathcal L$ is finite.** The components of $\mathbb R^2\setminus\bigcup\mathcal L$ form a tree with the edges $\mathcal L$, and each contains an unbounded nodal domain. Correct.
- **Lemma 4.1 (no half-lines).** Half-lines of $Z\cap H_t$ are disjoint, also on the same $L$, and each contains one end of its $L$; so there are at most $2\#\mathcal L$ of them. A stationary point process on $\mathbb R$ with finitely many points is empty. Correct.
- **Lemma 4.2 (uniqueness and zero-one step).** Two unbounded domains $U_1,U_2$ that meet $\ell_t$ would be separated in $H_t$ by a component $\Gamma$ that meets $[u_1,u_2]\subset\ell_t$. By Lemma 4.1 $\Gamma$ is a compact arc with both ends on $\ell_t$, and both $U_i$ lie outside it, a contradiction. So the sign of *the* unbounded domain at $\ell_t$ is well defined, "it exists and is positive" is a shift invariant event of probability 0 or 1, and $F\sim-F$ gives probability 0. Correct.
- **Lemma 4.3.** The lowest finite height $\min\inf_Lx_2$ is $>-\infty$ because $\mathcal L$ is finite, and it is equivariant under vertical shifts, so it is $+\infty$. Correct.
- **Conclusion.** An unbounded component $U$ of $\{F\ne0\}\cap H_t$ that does not meet $\ell_t$ is a nodal domain of the plane; the part of its boundary that faces $\{x_2<t\}$ is one component of $Z$, not a loop, hence an $L\subset H_t$. Correct. *All levels at once:* for $a\ne0$ a component of $\{F=a\}\cap H_t$ lies in $\{F\ne0\}\cap H_t$, hence in a bounded nodal domain. No regularity of $a$ is needed.
- **Lemma 3.1 (separation).** The proof (two sides of $\Gamma$ in $V$ and $B$; a closed curve cannot cross $\Gamma$ exactly once) is correct for the plane, half-planes and rectangles, including components that are arcs with ends on $\partial D$.
- **Severo's theorem as quoted.** IMRN 2024, Theorem 1.1: $f$ centred, stationary, ergodic, $\kappa\in C^8$, $(f(0),\nabla f(0))$ non-degenerate, "$\hat\kappa$ has uniformly positive density in a neighbourhood of $0$"; then for every $\ell$ at most one unbounded component of $\{f\ge\ell\}$ (and, Corollary 1.2, of $\{f=\ell\}$). Ergodicity follows from (G). Applied at $\ell=0$ to $F$ and $-F$; as $0$ is a regular value, there are at most two unbounded nodal domains. The condition $\rho\ge c\,d\omega$ near $0$ in the file also allows a singular part of $\rho$ near $0$; see F2.

## 2. Theorem 3, line by line

- **(5.1).** The boundary zeros $x\in[-R,R]\times\{0\}$ with $\Gamma_x\not\subset\mathcal B(x,R)$ give arcs of span $R$ that start in $\mathcal B(0,R)$; one arc for each component of $Z\cap H$, at most two zeros on each component. So $2R\lambda_R\le2\mathbb EM_R$. Correct. The input $\mathbb EM_R^2\le CR^{2-2c}$ I have proved independently in the blind reconstruction of N091.
- **Claim in 5.2.** $Q=Q_{R/2}(\frac m2)$ lies in both larger rectangles and does not meet their outer sides, its lower side contains $[-1,m+1]\times\{0\}$, and the distance from there to $\partial^*Q$ is at least $\frac R2-\frac m2-1\ge\frac R4$ for $R\ge4m+8$. The separating component must reach $\partial^*Q$. Correct.
- **(5.4).** Beliaev-Muirhead-Rivera (Ann. Probab. 48 (2020)), Corollary 1.2, read: $f$ a.s. $C^2$, stationary, $(f(x),\nabla f(x),f(y),\nabla f(y))$ non-degenerate for $x\ne y$, and $|\partial^\alpha\kappa|<c_1$ between the two sets for $|\alpha|\le2$; affine stratified sets, all topological events. The rectangle with two marked points on the lower side is such a set. The non-degeneracy proof (entire functions of the angle, doubly exponential growth) is correct. The maximal integral of $|\kappa|$ over pairs of faces is at most $CR^4v^{-1/2}$. So the slow decay $|x|^{-1/2}$ is no obstacle, because $v=R_j^{10}$. That $c_1,c_2$ depend only on $\kappa(0)$ and on the second and fourth derivatives of $\kappa$ at $0$ is Remark 1.3 there; this is needed for "constants depending only on $a,b$" (F2).
- **(5.5).** $m\le2R_j^{11}$, $R_{j+1}^{-c}=R_j^{-12}$, $\operatorname{Var}N\le ka_j+Ck^2R_j^{-1}$ (pairwise mixing is enough), $\mathbb P(S_+)=\mathbb P(S_-)$, $\mathbb P(S_+\cap S_-)\le CR_j^{-1}$. So $\mathbb P(S_+)\le\frac12+CR_j^{-1}$ and $a_{j+1}\le\frac12a_j+CR_j^{-1/2}$. Correct. With $\log R_j=A^j\log R_0$ this is the exponent $\log2/\log(12/c)$.

*Numerics* (`code_audit_A/simulate_half_plane.py`, `.txt`; random plane wave with exact covariance, grid step $0.25$):

```
samples 1000 seed 5   boundary zeros per unit length 0.2258 (exact 1/(pi sqrt 2)=0.2251)
R=   5  lambda_R=0.16032 +- 0.00087   R*lambda_R=0.802     arm_R=0.8413   R^(1/3)*arm_R=1.439
R=  10  lambda_R=0.10886 +- 0.00075   R*lambda_R=1.089     arm_R=0.7387   R^(1/3)*arm_R=1.591
R=  20  lambda_R=0.06213 +- 0.00059   R*lambda_R=1.243     arm_R=0.6056   R^(1/3)*arm_R=1.644
R=  40  lambda_R=0.03192 +- 0.00042   R*lambda_R=1.277     arm_R=0.4733   R^(1/3)*arm_R=1.619
R=  80  lambda_R=0.01547 +- 0.00027   R*lambda_R=1.238     arm_R=0.3701   R^(1/3)*arm_R=1.595
R= 160  lambda_R=0.00733 +- 0.00019   R*lambda_R=1.173     arm_R=0.2894   R^(1/3)*arm_R=1.571
```

Here $\lambda_R$ is the quantity of (5.1), and $\mathrm{arm}_R$ is the probability that the component of $\{x\in H:F(x)\ne0\}$ that contains a given boundary point leaves the disc of radius $R$ about it. The local exponents between $R=40$ and $R=160$ are $1.06$ and $0.355$. So the data are compatible with the exponents $1$ and $\frac13$ of critical percolation, which the file mentions. The proved rates are much weaker, as expected.

## 3. Literature and novelty

- **Muirhead-Rivera-Vanneuville**, arXiv:2010.11770, Section 4.2 (read): Proposition 4.8, Corollary 4.11 (half-plane, components that meet the boundary, symmetries of the square, $\kappa\to0$), Lemma 4.5 (slabs), Lemma 4.6 and Remark 4.7 (quarter-planes). No rates. Quoted correctly.
- **Klausen-Kravitz**, arXiv:2602.12261, Theorems 1.1, 1.2, Corollary 1.3 (read), and **Timár**, arXiv:2603.13642, Theorem 1 (read): lattice, resp. unimodular maps; quoted correctly.
- **Alexander 1996** (read): at most two-sided components of stationary random open sets, treelike fields; no half-plane statement.
- Web and arXiv searches of 22 December 2026: no other half-plane result for the plane wave, no rate.

**Novelty verdict.** Theorem 1: new as a statement, an adaptation as an idea (the file says so). Theorem 3: new as far as I can tell.

## 4. The superseded part: fields with a rotation symmetry

I checked this proof completely before the file was reduced; it is **correct**, and it is independent of `nodal-slit-plane`. The steps: (a) an unbounded nodal domain has at most two unbounded boundary lines ($K_{3,3}$, minimal spanning forest, counting of leaves); so the unbounded nodal lines are linearly ordered. (b) $d(x,y)$ = number of unbounded lines that separate $x$ and $y$; $d(0,ne)/n\to\delta(e)$, constant by ergodicity; for three points one distance is the sum of the other two; the triangles $0,ne,ne'$ (angle $\frac\pi3$), resp. $0,re,\frac r2(e+e^\perp)$ and $0,re,re^\perp$, give $\delta=0$. (c) So half-lines have density 0 on $\ell_t$, hence do not exist. (d) The heights $\inf_Lx_2$ form, by the order, a locally finite set; it is a trivial event whether it meets $[0,\varepsilon]$, so the set is empty. (e) Corollary for spherical harmonics by local $C^2$ convergence and stability of the topology of $Z$ in a half-disc.

Two remarks for whoever records `nodal-slit-plane`:

- **Credit.** Step (a) is contained in K. S. Alexander, *Boundedness of level lines for two-dimensional random fields*, Ann. Probab. 24 (1996), Lemma 2.6 and Remark 2.10: an unbounded component of a stationary random open set in $\mathbb R^2$, with finite mean number of pieces on unit segments, is at most two-sided. If this fact is used there, it should be credited to him.
- **Symmetry.** $\delta(x)=|\langle m,x\rangle|$ for a fixed vector $m$ (Remark 5.2 of that version; I checked the proof). So invariance under *one* rotation by an angle that is not a multiple of $\pi$ is enough. The final version of `nodal-slit-plane` states its result in this generality (I have not audited that file).

## 5. Fixes (minor; all optional except F2)

- **F1.** Section 7 and the sheet text: give the numbers Proposition 4.8 and Corollary 4.11 for the result of Muirhead, Rivera and Vanneuville.
- **F2.** Section 5.3: add "by Remark 1.3 there the constants depend only on $\kappa(0)$ and the derivatives of $\kappa$ at $0$, hence only on $a,b$". Section 4, *The example*: add "(Severo assumes a density bounded below near $0$; his proof only needs that functions with a smooth Fourier transform supported near $0$ belong to the Cameron-Martin space, and this holds if $\rho\ge c\,d\omega$ near $0$)", or assume a density as in the sheet text.

## 6. Accepted wording for the sheet N093

The text in Section 9 of the file is accurate. I would accept it with one more sentence at the end:

> **Partial results on half-planes.** Let $F$ be a centred stationary Gaussian field on $\mathbb R^2$ with spectral measure $\rho$, and $H$ a half-plane.
> (5) Let $\int|\lambda|^8d\rho<\infty$, let $\rho$ vanish on all lines that are orthogonal to $\partial H$, and let $\rho$ have a density bounded below by a positive constant near $0$. Then almost surely all components of $\{x\in H:F(x)\ne0\}$ and all level lines of $F$ in $H$ are bounded. No symmetry is assumed.
> (6) Let $F$ be isotropic with $\rho$ supported in an annulus $0<a\le|\lambda|\le b$, for instance the random plane wave. A given unit segment of $\partial H$ is joined to distance $R$ by a nodal line in $H$ with probability at most $CR^{-c}$. The component of $\{x\in H:F(x)\ne0\}$ that contains a given point of $\partial H$ has diameter larger than $R$ with probability at most $C(\log R)^{-c}$.
> Whether the nodal domains of the random plane wave are bounded in the whole plane remains open.

"Proof in brief" and "Novelty and credit" of Section 9 are accurate.
