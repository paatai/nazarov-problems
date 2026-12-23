Curated by Paata Ivanisvili

# Hostile audit A2: `constructor_A2.md` (N112/N113, the inequality |IK||(IK)°| ≥ |K||K°| near ellipsoids)

**Audited:** `constructor_A2.md`, md5 `58138fb0e6dc28a7a577471375d93e12` (256 lines, frozen). FINAL, 22 December 2026, 10:57 PT (first version 10:52 PT).
**Also read:** `RULES_AUDIT2.md`, the role text, the sheets N112 and N113, the parts of `paper/busemann-petty-5/main.tex` on Proposition D and Conjecture S, the header of `constructor_A.md`, the outputs in `code_A/`, and the third-party sources of Section 7. No `blind_*` file was opened.
**Independence:** I did not work on N112/N113 before this audit. The tests of Section 5 use only my own programs (`code_audit_A2/`).

## 1. Verdicts

| Claim | Mathematics | Needed change |
|---|---|---|
| Theorem 1, the inequality for every c > (3/(n+1))² | **VALID** | none |
| Theorem 1, equality only for ellipsoids | **VALID** | none |
| Theorem 1, (3/(n+1))² is best possible | **VALID** as stated, i.e. as an infimum | wording in short summaries (F1) |
| Corollary 2 (Problems 5 and 8, stability) | **VALID** | credit (F4) |
| Corollary 3 (iteration) | **VALID** | none |
| Corollary 4 (equivalence for all bodies) | **VALID** | on the sheet: "with its equality case" (F3) |
| Section 9, remarks | two numerical remarks are not correct as written | F2 |

No gap in a proof was found. All fixes concern wording, credits, two numerical remarks and the sheet text. Problem 5, Problem 8 for n ≥ 4 and Conjecture S for all bodies stay open; the file says so.

## 2. The attack points of the task

**Closeness.** Only d_BM(K,B) → 1 is used. Lemma 4 passes to a position in which log ρ_K is uniformly small, has mean 0 and no harmonic part of degree 2. The minimum of G_K on SL(n) exists (coercivity checked), the derivative gives exactly (φ)_2 = 0, and the comparison of G(I) with G(S_j) forces S_j → I. Both sides of (6.1) are GL(n)-invariant, since I(TK) = |det T| T^{−T}IK. No Hausdorff closeness, no C² closeness and no smoothness is assumed anywhere.

**Expansion of the deficit for non-smooth bodies.** The remainder in (4.2) is controlled by ε(Var φ + Var ψ), because (1.1) is an exact formula in φ = log ρ_K and ψ = log h_K; no derivative enters. The gradient enters only through e(K) = E(ψ−φ), and there two one-sided estimates are enough: e(K) ≥ 7^{−n}‖∇φ‖² (Lemma 2) together with the weak lower bound of Step 4 for K, and the upper bound of Lemma 3 for IK. So the file does not claim e(K) = ½‖∇φ‖²(1+o(1)), and this would be false: for polytopes in ℝ³ with inscribed unit ball and many small, nearly regular hexagonal facets e(K)/‖∇φ‖² tends to 2/5 (by hand in the flat model; `check_e_ratio.txt`: 0.4001 for 10242 facets). This is why Lemma 2 is needed besides Step 4.

**Regularity of IK.** Only two facts are used: IK is convex (Busemann), and the operator (n−1)R is compact on the even functions of H¹(S) for n ≥ 3, because its multipliers tend to 0. This gives *strong* convergence of log ρ_{IK_j}, and strong convergence is what Step 2 needs.

**Sharpness.** Correct; see Section 4, where the exact status of the number itself is settled for 3 ≤ n ≤ 40.

**All bodies.** Corollary 4 needs compactness of {B ⊂ K ⊂ √n B, d_BM(K,B) ≥ 1+δ}, continuity of 𝒟(K) and 𝒟(IK) there, 𝒟(K) > 0 there, and the strict inequality from the equality case in (a). All four hold. Near the ellipsoids, where the quotient has no limit, Theorem 1 is used. Without the equality case in (a) the argument would fail; so the sheet must mention it.

**What was known.** Section 7.

## 3. The proof, line by line

All steps were derived again. The places where an error was most likely:

* *Lemma 1.* e^{4ε}−1 ≤ 4.92ε on [0,1/10] by convexity. (c): for y = e^{−η} one has y''+y ≥ 0 as measures and y' of bounded variation, so the chain rule η'' = −y''/y + (y'/y)² holds for measures. (d): constant 2.34 instead of 3.
* *Lemma 2.* With X = ρ_K(w)w, q = ⟨X,u⟩ and Y = (X+u)/2 one gets (|X|²+q)(q+1) − q(|X|²+2q+1) = |X|²−q² = q²tan²α, as claimed; q/(4|Y|²) ≥ 0.200. Y lies on the boundary of (K+B)/2, and monotonicity gives |Y₁−Y₂| ≥ ½|X₁−X₂|. (1.2) is the estimate of Hausdorff measure under a Lipschitz map; it needs no measurability of the image.
* *Lemma 3(a).* The point (1−s)u+sX(u) has the normal u for the body (1−s)B+sL; the constant is 3/(1−s). For fixed s < 1 preimages of null sets are null sets; so ∇a(x_s(u)) is defined for almost all (s,u).
* *Lemma 3(b).* log ρ_L(w) = log|X|, so b(u)−a(u) = a(w)−a(u)+log cos α. Semiconcavity is used only for pairs τ' < 1−θ < τ and in the right direction (η' may drop, but it grows at most linearly). ϑ' = |X| sin α/|y_s|² and e^{−ε} ≤ |y_s| ≤ e^ε give e^{−4ε}α ≤ ϑ' ≤ e^{4ε}α. The cut at 1−θ/2 is needed, because (1−s)^{−(n−1)} is not integrable at s = 1.
* *Section 6, Step 2.* The maps x_s^j depend on j, but they satisfy one bound ‖F∘x_s^j‖ ≤ (6/θ)^{(n−1)/2}‖F‖ and tend to the identity uniformly in u and s; with a continuous approximation of ∇Mf this gives ‖∇a_j∘x_s^j‖/N_j^{1/2} → ‖∇Mf‖ uniformly for s ≤ 1−θ/2.
* *Step 4.* ψ_j(w) ≥ φ_j(w')+log⟨w,w'⟩ with w' = exp_w(r_j∇g(w)), and the density 1−r_jΔg+O(r_j²) of the image measure; the O(r_j²)-term is multiplied by E|φ_j| → 0. The supremum over smooth g gives ½‖∇f‖².
* *Step 5.* f ≠ 0: Q(f) ≥ (2n+8)‖f‖² > 0. f = 0 (all energy in high degrees): Lemma 2 gives liminf 𝒟(K_j)/N_j ≥ n7^{−n}, while 𝒟(IK_j)/N_j → 0. The case distinction is complete.
* *Corollary 2.* (i) C₁K° ⊂ IK ⊂ C₂K°. (ii) Hölder's inequality with exponents (n+1)/n and n+1, then Minkowski's first inequality for K and (IK)°; the powers of n and of the constants cancel as stated.
* *Corollary 3.* The number η exists by compactness and the equality case of the Blaschke–Santaló inequality; 𝒟(K) ≤ n log d_BM(K,B). All I^mK are convex.

## 4. In what sense (3/(n+1))² is sharp

Theorem 1 is true for every c > (3/(n+1))² and false for every c < (3/(n+1))². **For c = (3/(n+1))² itself it is false as well, at least for 3 ≤ n ≤ 40** (exact rational arithmetic, `exact_order4.py`, `exact_general_n.py`; computation of the auditor, not in the audited file). For bodies of revolution with

log ρ = tP₄ + t²(w₆P₆ + w₈P₈), P_k the Legendre polynomials of dimension n in the variable cos(angle to the axis),

one finds 𝒟(IK_t)/𝒟(K_t) = (3/(n+1))² + βt² + O(t³). The term of order t vanishes, for every spherical harmonic Y of degree 4 in place of P₄ and every n; by hand, with E_k = k(k+n−2), m = 3/(n+1) and EY³ the mean of Y³: the cubic part of 𝒟 at Y is (nE₄/8)(E₄−2n)EY³, and the coefficient of t is m²(EY³/EY²)(n−1−m+(m−1)E₄/4) = m²(EY³/EY²)(m(n+1)−3) = 0. For w = 0 the number β is negative (n = 3: −0.4386), but for the best w it is positive: for n = 3, w₆ = −25/9, w₈ = 56350/106821 give β = 217488369/103307776 = 2.105…; for n = 4, 5, 6, 8 β = 1.289, 0.802, 0.527, 0.260. A floating-point computation with a different method agrees (`check_order4.txt`). Hence a formulation such as "𝒟(IK) ≤ (3/(n+1))²𝒟(K) near ellipsoids" would be wrong, and the best constant c_n in Corollary 4 is strictly larger than (3/(n+1))² for these n.

## 5. Numerical tests (evidence only)

* `check_lemmas.py`: 60 random polytopes in ℝ³, ε-round with ε between 0.011 and 0.055. The pointwise inequality of Lemma 2, the expansion of Θ (smallest quotient 0.486, claimed 1/7) and (3.1) for θ = 0.02, 0.1, 0.2, 0.24 hold at all test points.
* `check_nonsmooth.py`: 168 bodies of revolution with polygonal meridian in ℝ³, ℝ⁴, ℝ⁶, in the position of Lemma 4, at the distance t = 0.03 … 0.001 from the ball. The quotient 𝒟(IK)/𝒟(K) never exceeds (3/(n+1))² (largest values 0.558, 0.357, 0.181), and 𝒟(K)/‖∇φ‖² lies between 1.04 and n/2.
* `check_cor2.py`: 240 smooth bodies of revolution in ℝ³ … ℝ⁶: (8.1) in both cases, (8.2) and the Minkowski step hold.
* `check_cutball.py`: closed formulas for balls of ℝ³ cut by planes. The numbers of Section 9.3 are confirmed: Cov(φ,ψ+a) = −0.151 Var φ (12 planes, 24°), standard deviation 0.199 (28°), gradient quotient 1.41 (6 planes, 45°); deficit quotients 0.50–0.56 as in Section 9.2.
* Two errors in my own first programs (extrapolation of a spline near the pole; a Newton step that converged to a wrong point for bodies far from the ball) first gave wrong values (quotients above 1 near the ball, and 0.599 instead of 0.587 for one body far from it). The second was found by comparing two independent programs, the first by tracing the impossible values; both are corrected, and the outputs in the folder are from the corrected versions (`cross_check.txt`).

## 6. Required fixes

**F1 (summaries, wording).** The heading and the STATUS paragraph speak of "the sharp contraction factor (3/(n+1))²". Wherever this is repeated without quantifiers, write: "for every factor c > (3/(n+1))², and for no c < (3/(n+1))²".

**F2 (Section 9, numerical remarks; not used in proofs).**
(a) 9.1, item 3: delete the sentence "In ℝ³ the branches with icosahedral symmetry lose convexity at p ≈ −1.42 and those with cubic symmetry go to p < −3/2 (`code_A/branch.py`); so they do not reach p = −1". The number −1.42 is not reproducible. I ran the program (a copy in /tmp) with several truncation degrees L. For L = 18 and 20, where Newton's method converged, both icosahedral branches go to p < −3/2 and lose convexity near p = −1.57. For L = 12, 16, 22, 24 it did not converge (residuals 10^(−6) to 10^(−3)); for the icosahedral branches values of p above −1.5 occur only in these runs. For L = 30 it converged only at the first step. The cubic branches (L = 14, 16) do go to p < −3/2. Moreover, all degrees k ≡ 2 mod 4 enter the kernel at p = −n/2, as the file says, so a truncated problem need not be close to the full one. There is no output file for this program.
(b) 9.2: "for bodies of revolution … it was ≤ 0.55" is true only for the listed sample. There are smooth, uniformly convex bodies of revolution in ℝ³ with the quotients 0.591, 0.592 and 0.599 (`max_revolution.txt`; confirmed by a second program, `cross_check.txt`), and the paper on Problem 5 reports 0.601 (with 1−e^{−𝒟} in place of 𝒟). Add "in this sample". The conclusion of 9.2 (more than 30 % to spare) is not affected.

**F3 (sheet text).** (a) The sheets use 𝓡 "up to normalization": add "𝓡 normalized by 𝓡1 = 1". (b) "The logarithm of the radial function of IK_j, divided by ‖∇φ_j‖" diverges because of the constant log κ_{n−1}: write "of κ_{n−1}^{−1}IK_j". (c) Consequence (b): "the inequality of item (iii), with its equality case, …". (d) A_K and f_K must be defined on the sheet N112. (e) Credits as in F4. (f) Item (iii) of N112 calls the expansion a formal computation and the inequality a conjecture, and item (ii) of N113 calls it a conjecture supported by tests: add "it is true near ellipsoids, item (xi) of N112".

**F4 (credits, Section 10 and sheet).** (a) A stability estimate for Problem 5 is implicit in the source: Lemma 3 of Alfonseca–Nazarov–Ryabogin–Yaskin is stated with an error term δ‖ρ_K−r₀‖₂; with their Section 9 it gives ‖ρ_K−r₀‖₂ ≤ C(C₂/C₁−1) for bodies near the ball in isotropic position, without smoothness. What is new in Corollary 2 is the form (one inequality, both problems, the affine invariant 𝒟). (b) Spektor's preprint (unrefereed) proves the rate 3/(n+1)+o(1) per step for the non-ellipsoidal part in H^s neighbourhoods, s > (n−1)/2 (Corollary 1.5), not "in L²"; so for smooth bodies the factor is what one expects. (c) The Zenodo deposit (Theorem 10.3) has an L² estimate that is linear in the oscillation of h_KA_K, for bodies near the ball in C². (d) In Corollary 2(ii) with C₁ = C₂ the inequality (8.1) is known in substance (Lutwak 1986; Ivaki 2020), as the sheet N113 says.

## 7. Literature and novelty

*Opened at the statements used, not read completely:* Alfonseca–Nazarov–Ryabogin–Yaskin (arXiv:2101.08384: Sections 1, 2, 5, 7–9, Lemma 2, parts of Sections 3 and 10); Fish–Nazarov–Ryabogin–Zvavitch (arXiv:1003.4056; Adv. Math. 226 (2011), 2629–2642: convergence of I^mL to the ball in the Banach–Mazur distance for star bodies near the ball); Spektor (arXiv:2607.09412); Reuter (arXiv:2312.10574); the Zenodo deposit 10.5281/zenodo.24842078; Milman–Shabelman–Yehudayoff (arXiv:2408.08171; a text search finds nothing on the volume product of IK); Meyer–Reisner (arXiv:1812.11607: ellipsoids are the only local maximizers of the volume product); Barthe–Böröczky–Fradelizi (arXiv:1206.0369).
*Stability of the Blaschke–Santaló inequality:* Böröczky, Adv. Math. 225 (2010), 1914–1928, and Ball–Böröczky, Monatsh. Math. 163 (2011), 1–14; in the form quoted in arXiv:1206.0369, Theorem 2.3, |K||K^z| > (1−ε)κ_n² implies that the logarithm of the Banach–Mazur distance of K and the ball is at most γε^{1/(5n)}. So 𝒟(K) small means that K is close to an ellipsoid. These papers do not consider IK.
*Searches (22 December 2026):* seventeen arXiv queries (volume product, Santaló deficit, intersection body operator, fifth and eighth problem, stability, curvature image), the ten works that OpenAlex lists as citing the source, four OpenAlex searches. The preprint arXiv:2610.05403 (October 2026, stability of the L_p Busemann–Petty centroid inequality) was opened, and of arXiv:2605.25666 (May 2026, fixed points of the operator Γ_pΠ_p*; it cites the source) the abstract; no overlap.

**Novelty verdict.** Theorem 1: new as far as I can tell. Corollary 2 for C₁ = C₂: known (local theorem of 2021). Corollary 2 with C₁ < C₂: new in this form; an L² estimate for Problem 5 is implicit in the source (F4). Corollary 3: convergence known, the rate for 𝒟 without smoothness new as far as I can tell. Corollary 4: new as far as I can tell, a short consequence.

## 8. Wording that I accept for the sheet N112

```latex
\item[(xi)] \emph{The volume product inequality near ellipsoids.} For an origin-symmetric convex body $K\subset\R^n$ let
$\mathcal D(K)=\log\big(\kappa_n^2/(|K||K^\circ|)\big)\ge0$ be its Santal\'o deficit, where $\kappa_n$ is the volume of the unit ball. \emph{Let $n\ge3$ and
$c>\big(\frac3{n+1}\big)^2$. There is $\delta>0$, depending only on $n$ and $c$, such that $\mathcal D(IK)\le c\,\mathcal D(K)$ whenever the Banach--Mazur distance of $K$
and the ball is at most $1+\delta$. For $c<\big(\frac3{n+1}\big)^2$ there is no such $\delta$.} So the inequality of item (iii), $|IK||(IK)^\circ|\ge|K||K^\circ|$
with equality only for ellipsoids, is true near ellipsoids; no smoothness is assumed, and $\delta$ is not computed. Consequences:
(a) One inequality gives the local theorem of \cite{ANRY21} for Problems~5 and~8, with stability. Let $K$ be in this neighbourhood for some $c<1$, let
$A_K(u)=\mathrm{vol}_{n-1}(K\cap u^\perp)$, and let $C_1\le h_KA_K\le C_2$, or let the surface area measure of $K$ have a density $f_K$ with
$C_1A_K^{n+1}\le f_K\le C_2A_K^{n+1}$. Then $\mathcal D(K)\le\frac n{1-c}\log\frac{C_2}{C_1}$.
(b) The conjecture in item (iii), with its equality case, is equivalent to the existence of a number $c_n<1$ with $\mathcal D(IK)\le c_n\mathcal D(K)$ for all
origin-symmetric convex bodies $K\subset\R^n$.

\emph{Idea of the proof.} Put $\varphi=\log\varrho_K$, $\psi=\log h_K$, $e(K)=\int(\psi-\varphi)\,d\sigma$, where $\sigma$ is the normalized measure on the sphere; near the ball
$\mathcal D(K)=n\,e(K)-\frac{n^2}2(\mathrm{Var}\,\varphi+\mathrm{Var}\,\psi)(1+o(1))$. If the claim fails, there are $K_j$ converging to the ball, in the position in which
$\varphi_j$ has mean $0$ and no harmonic part of degree $2$. Let $f$ be the weak limit in $H^1$ of $\varphi_j/\|\nabla\varphi_j\|$. Convexity gives
$e(K_j)\ge7^{-n}\|\nabla\varphi_j\|^2$, and $e(K_j)/\|\nabla\varphi_j\|^2\ge\frac12\|\nabla f\|^2-o(1)$. Let $\mathcal R$ be normalized by $\mathcal R1=1$. The logarithm of the
radial function of $\kappa_{n-1}^{-1}IK_j$, divided by $\|\nabla\varphi_j\|$, converges \emph{strongly} in $H^1$ to $(n-1)\mathcal Rf$, because $\mathcal R$ is compact on $H^1$ for
$n\ge3$; a one-sided estimate for the transport from normals to boundary points then gives
$e(IK_j)/\|\nabla\varphi_j\|^2\le\frac12\|\nabla(n-1)\mathcal Rf\|^2+o(1)$. On the spherical harmonics of even degree $k\ge4$ the operator $(n-1)\mathcal R$ is the
multiplication by $\pm\frac{3\cdots(k-1)}{(n+1)\cdots(n+k-3)}$, at most $\frac3{n+1}$ in absolute value, and the claim follows by comparing the two sides degree by degree.

\emph{Credits.} The local theorem for solutions is in \cite{ANRY21}, and so are the multipliers of $\mathcal R$ and, implicitly (Lemma~3 there), an $L^2$ stability estimate for
Problem~5. For smooth bodies the rate $\frac3{n+1}$ of the linearized operator is also in the unrefereed preprint \cite{Spe26}. The inequality for $\mathcal D$, its consequence (a) for
$C_1<C_2$ and its consequence (b) are new as far as we can tell.
```

(The same text is in `code_audit_A2/sheet_item.tex`; inserted after item (x) of the sheet it compiles without warnings, 8 pages.) `\cite{Spe26}`: S. Spektor, *Quantitative stability of the intersection body operator near the ball, and the dynamical origin of the two-dimensional degeneracy*, arXiv:2607.09412 (2026). For the sheet N113: one sentence in item (ii), "It is true near ellipsoids, with a stability estimate; see problem N112, item (xi)."

## 9. Optional remarks (mine, one check only; not needed for the record)

1. *Distance in H¹.* The compactness argument of Section 6 also gives c₀, δ₀ > 0, depending only on n, with 𝒟(K) ≥ c₀‖∇φ_K‖² for all K with d_BM(K,B) ≤ 1+δ₀ in the position of Lemma 4: otherwise 𝒟(K_j)/N_j → 0 for some K_j → B, but the limit inferior is at least (n/2)Q(f) > 0 if f ≠ 0 and at least n7^{−n} if f = 0. Conversely 𝒟(K) ≤ n e(K) ≤ C_n‖∇φ_K‖² by (4.2) and Lemma 3 with θ = 1/8. So near the ellipsoids 𝒟 is equivalent to the square of a distance in H¹, and Corollary 2 gives ‖∇φ_K‖² ≤ C log(C₂/C₁) in this position.
2. *Order of Corollary 2(i).* The bound is linear in log(C₂/C₁), and without smoothness this order cannot be improved: for the polytope with inscribed ball B whose facet normals form a maximal s-separated symmetric set, h_K and A_K vary by O(s²), so log(C₂/C₁) ≤ C_ns², while ‖∇φ_K‖² ≥ c_ns² and Lemma 2 give 𝒟(K) ≥ c_n's². (In ℝ³ with polygonal meridians: 𝒟 = 0.50 s², log(C₂/C₁) = 1.2 s²; `check_extra.txt`.) For smooth perturbations of size t both sides differ in order: 𝒟 ~ t², log(C₂/C₁) ~ t.
3. *The paper on Problem 5* says after Proposition D that "no local monotonicity follows" from the formal expansion. This stays true, but a footnote or remark should point to Theorem 1 when it is recorded.

## 10. Files (`code_audit_A2/`)

`zonal.py`, `check_sharp.py`, `check_order4.py`, `exact_order4.py`, `exact_general_n.py`, `check_lemmas.py`, `check_nonsmooth.py`, `check_cor2.py`, `check_cutball.py`, `check_e_ratio.py`, `check_extra.py`, `max_revolution.py`, `cross_check.py`, each except `zonal.py` with its output `.txt`; `sheet_item.tex`.
