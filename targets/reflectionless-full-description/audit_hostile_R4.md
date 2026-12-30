Curated by Paata Ivanisvili

# Hostile audit: reflectionless measures invariant under groups with (d-1)-dimensional orbits (N060), Theorems E and E' (constructor_R4.md)

Started 30 December 2026, 12:51 AM PST; finished 30 December 2026, 1:08 AM PST. Object: `targets/reflectionless-full-description/constructor_R4.md`, md5 a2c97d027b4c5a5d956940824666e199. No blind report and no other audit of this target was opened. Scope of my earlier audit: `constructor_R.md` and `constructor_R3.md` (Theorems A, D), not `constructor_R2.md` (Theorem B).

## Verdict

| Claim | Verdict |
|---|---|
| (K1)–(K5), Lemma 1 (pair inequality) | VALID |
| Proposition 2 (weak equation) | VALID WITH FIXES (issue 1: one argument replaced) |
| Lemma 3; Proposition 4 (limits) | VALID; VALID WITH FIXES (issue 2: definition of the partitions) |
| Lemmas 5–7, Proposition 8, Proposition 9 | VALID |
| **Theorem E (a), (b): existence and uniqueness for every mass structure**, Corollary 1 | **VALID** |
| **Theorem E′**, case of spheres and cylinders | **VALID** |
| Theorem E′, case of products | VALID, given Theorem B of `constructor_R2.md` (not audited by me) |
| Proposition 10 | VALID |
| Section 11: "not products", "the ball is a compact component" | VALID WITH FIXES (issues 3, 4: proofs added) |

No gap in the theorems and no fatal issue.

## 1. Hypotheses, compared with the sheet

"Diffuse", "restricted growth" and "reflectionless" are used exactly as in the Precise restatement on the sheet. For a rotation-invariant μ: no atom at 0 (the kernel |x−y|^{1−s} is infinite there), so μ = μ_ν; the mean of |x−y|^{1−s} over two spheres is W(r,t) ≍ max(r,t)^{1−s}, so "diffuse" is (D), and "restricted growth" is (R). The test functions are all f ∈ Lip_0(ℝ^d) with ∫f dμ = 0: averaging over O(d) turns f into a radial vector field g(|x|)x/|x|, g(0) = 0, g Lipschitz, and every such g occurs. No further assumption (energy condition, local finiteness of atoms, regularity) is made. *Existence* is claimed for every family of pairwise disjoint bounded intervals; no condition on accumulation is hidden: E, the complement of the interiors, always contains arbitrarily large labels, and arbitrarily small ones unless an element begins at 0.

## 2. Step table (read line by line, every formula derived again)

| Step | What I checked | Result |
|---|---|---|
| (K1) | Δ\|y\|^{−p} = p(p+2−d)\|y\|^{−p−2}, so Δⁿ\|y\|^{1−s} = 4ⁿ((s−1)/2)_n(β/2)_n\|y\|^{1−s−2n}; Pizzetti; a_n > 0, a_n ~ n^{s−d−1}, Σa_n < ∞, Σ2na_nx^{2n} ~ (1−x)^{−β} | correct |
| (K2) | K = −(s−1)^{−1}∂_rW in both ranges; κ ≥ 1 on (0,1), < 0 on (1,∞), increasing on both; the lower bound cx^{−1−s} ≤ \|κ(x)\| holds only for x > 1 | correct, wording (issue 6) |
| (K3)–(K5) | D(1/x) = x^{1+s}D(x) term by term; Euler's identity; B(x) = (s−1)^{−1}Σa_nx^{−2n}[2n(1−x^{1−s})+s−1], B(1) = W_1 = 2κ(1), B ≥ 1, B−1 ≤ Cx^{−2} | correct |
| Lemma 1 | (d/dz)κ(1/z) = −z^{s−1}D(z); both orders of x and y; multiplication by b′^{1−s}, a′^{1−s} | correct |
| Sec. 4, (D), (R) | no atom at 0; mean of \|x−y\|^{1−s} over two spheres is W(r,t) ≍ max^{1−s}; so (D), (R) are exactly "diffuse" and "restricted growth" of the sheet | correct |
| Prop. 2, (i) ⇔ L = 0 | bracket = rK(r,t)[g(r)/r−g(t)/t]+W g(t)/t = O(max^{1−s}); far pairs O(r²t^{−1−s}); equal radii give K(r,r)g(r); averaging over O(d): X(x) = g(\|x\|)x/\|x\| | correct |
| Prop. 2, formulas | L(r·th) = −∫th′(I_1−J_1), L(r^s·th) = −∫th′(I−J) for Lipschitz th; the extension to g/r, g/r^s with th′ = O(1/r), O(r^{−s}) is not absolutely convergent in general | result correct, argument to be replaced (issue 1) |
| Prop. 2, every cut | p_n ↓ p gives 1_{r≤p<t}, p_n ↑ p gives 1_{r<p≤t}; Fatou; I(p_n) → I(p), I(p−) | correct |
| Infinite mass | ∫_R^{2R}J dp/p ≤ Cν((0,∞))ν((R,∞)) since \|κ(x)\|min(log x,1) ≤ C; I ≥ N²/2 | correct |
| (1), labels | e = N(p) or e = N(p−) for every e ∈ E; signs of Ψ, Ψ_1; equality for a.e. p | correct |
| (2), (3) | multiplication by w_ir_i^s, w_ir_i; the diagonal enters through κ(1) = B(1)/2 | correct |
| Lemma 3 (a) | \|κ(t/r)\| ≤ \|κ(t/y_1)\|; mean over y_1 ∈ (y,2y); no condition on y; θ-term ≤ θ(2y)^{1+s}N(y_1) | correct |
| Lemma 3 (b) | identity (4) derived again: B(t/r)+\|κ(r/t)\| = κ(t/r) for t ≤ v < r; v must not be an atom (true for a.e. v); right-continuity of N and a | correct |
| Lemma 3 (c) | Λ(R) = θR^{1+s}+∫min(1,(R/t)^{1+s})dν; RΛ′ = (1+s)R^{1+s}a(R) ≥ κΛ | correct |
| Prop. 4, partitions | "the first n elements of S are cells and all other cells have length ≤ 1/n" is impossible if S has further elements longer than 1/n in (0,M_n] | to be fixed (issue 2), harmless |
| Prop. 4, positions, tails, limit | Λ_n(1) ≥ τ_*, Λ_n(Q_n(τ)) ≤ C_3C(τ); h_n(2y) ≤ 2^{−c}h_n(y); ∫φI_n, ∫φJ_n with the integrand \|κ(t/r)\|\|∫_r^tφ\| = O((t−r)^{1−β}); (D) from the second equation in (2) | correct |
| Prop. 4, mass structure | a merged pair of cells would give \|κ(Q_n(τ_+)/Q_n(τ_−))\| → ∞ against I_n ≤ Ce_n² | correct; this is the place where new atoms and merging are excluded |
| Lemma 5 | minimizer, splitting of blocks by −ch^{1−β}, dU/dr_i = w_i(−F_i+θr_i); uniqueness by λ = max r′_j/r_j; scaling b^{−1−s}θ | correct |
| Lemma 6 | V increasing, V ≥ 0; block at b; one-sided derivative at b gives Φ_n ≥ 0 and the convergence of the exterior integral; z_n = b is impossible if the next atom sits at b | correct |
| Lemma 7 | D(r,t) = D(t,r); D(r,t)/r increasing for r < t, decreasing for r > t; (5) derived again; [A], Lemma 7 read and derived again, its hypotheses hold; global curve; limit solves (3) with θ = 1 | correct |
| Sec. 7, partitions | (P1)–(P3) can be satisfied; if no element of S begins at 0, then E accumulates at 0 and e_2 → 0 (an element with a beginning near 0 and an end ≥ c would contain c/2; there is at most one such element) | correct |
| Prop. 8, Step 1 | EE(R^n) → EE(R) because R^n ≥ R and 1−s < 0; minimality against Q^n and against the discretization of Z; Scheffé; (6) | correct |
| Prop. 8, Step 2 | T_Z = Σ(∫_{A∩I_i}Q^{1−s})Φ_i ≥ 0; additivity of T over disjoint label sets, so T_Q = Σ[Ψ_1(q_i)−Ψ_1(e_{i−1})]; uncancelled terms are −Ψ_1(e) ≤ 0; five parts of T_Z−T_Q, each sign and each error | correct |
| Prop. 8, Step 3 | weights Z^{1−s} constant on cells; T_Q = Σm_i[Ψ(e_i)−Ψ(q_i)], m_{i−1} ≥ m_i gives the right sign at common ends; −m_2Ψ(e_1) → 0 by (6) and e_2 → 0; five parts | correct |
| Prop. 9 | Lemma 7 with ρ = last particle + exterior; the identity; all three sums ≥ 0, right side ≤ θe_l; θ → 0 by Fatou and Cauchy–Schwarz with (R); e_l → τ^# ∈ E, so Q(τ′)/Q(τ) > 1 across τ^#; G depends on S, n, M, τ_* only | correct |
| Sec. 9 | existence from Prop. 4, S = ∅, Corollary 1 | correct |
| Sec. 10, groups | closure H closed and connected; transitive case; otherwise cohomogeneity one; homogeneous hypersurfaces of ℝ^d are hyperplanes, spheres, cylinders; the axis is one orbit, because H is transitive on the factor ℝ^{d−m}; invariant measures on orbits are unique (compact isotropy) | correct |
| Sec. 10, reduction | s′ = s−d+m ∈ (m−1,m), β unchanged; diffuse and restricted growth are equivalent; no mass on the axis; cut-off \|X\| < J, s > d−1 ≥ d−m; pairing = c_0⟨R′(Fμ′),1⟩ | correct |
| Prop. 10 | r_1 = 0: N(p) ≥ c for p ↓ r_2; r_1 > 0: Φ(r_2−) ≥ 0 ≥ Φ(r_1+) against strict monotonicity | correct |
| Sec. 11 | "not products" and "the ball is a compact component" are stated without proof | true, proofs to be added (issues 3, 4) |

## 3. Numerical tests of my own (floating point, not used)

- *Masses q^j, j ∈ ℤ (atoms accumulate at 0).* Equilibrium is one equation F(q,λ) = 0, not monotone in λ a priori. Theorem E requires that the solution q(λ) of sheet item (11) is a bijection of (1,∞). Test for 7 pairs (d,s), 1.05 ≤ λ ≤ e^{12}: log q is strictly increasing in log λ, with slopes ≥ d.
- *Masses (1,m)q^j.* For 5 pairs (q,m) with q = 1.5–30, m = 0.05–40, and (d,s) = (2,1.5), (3,2.6), all 14 random starting points lead to the same radii. This agrees with existence and uniqueness when atoms accumulate at 0.
- *Harmonic trap against the self-similar solution (Lemma 7, Prop. 9).* Masses q^i, −8 ≤ i ≤ J: all ratios r_{i+1}/r_i are ≥ λ, and the excess decreases to 4·10^{−7} (d = 2, s = 1.5, q = 3, J = 16) in the middle.

## 4. The decisive points (own derivation)

**(a) Uniqueness when atoms accumulate, also at 0.** The scheme is: compare ν with the solution G of a finite problem that depends only on S. This needs that ν itself is a limit of finite window problems (Prop. 8). Let Z be the minimizer for cells of labels. If Z > e^cQ on a set A of labels, test the equilibrium of Z and of ν with the weight Q^{1−s} on A; if Z < e^{−c}Q, with the weight Z^{1−s}. The pair inequality (Lemma 1) has opposite signs for the two weights, exactly as needed: ≤ 0 for the weight of the first configuration, ≥ 0 for that of the second. The labels where A is cut are points of E; there the cut terms are Ψ_1(e) ≥ 0 or Ψ(e) ≥ 0, and they enter with the right sign in both steps (Step 2: −Ψ_1(e_{i−1}); Step 3: (m_{i−1}−m_i)Ψ(e_{i−1}) with m_{i−1} ≥ m_i). At the moving cut N(e^{±c}z_i) equality holds for almost every c, which is why one averages over c. *At 0:* only the first cell is excluded; its influence is ≤ Ce_1∫_{e_1}^MQ^{1−s}+Ce_1²Q(e_1)^{1−s} and m_2e_1², and tends to 0 by the uniform integrability (6), which comes from the convergence of the energies. The exterior gives a fixed gain c_1 > 0. So no isolation of atoms and no regularity of ν is used. Then (8) shows that G and Z agree across the cut e_l, up to θ, and θ → 0 as M → ∞ by (R).
**(b) Existence for every S.** Finite problems with the masses of the cells have a solution (Lemma 5). The bounds of Lemma 3 are independent of the masses, so quantile functions converge; mass cannot escape to 0, to ∞, or collapse: Λ(ρR) ≥ ρ^κΛ(R). Cells of different elements cannot merge in the limit, because a common position would make the compression across the cut infinite against I ≤ Ce². New atoms are excluded by the same argument at a label of E.
**(c) Groups.** Only the closure of the group matters. If it is transitive, μ = c·m_d. Otherwise it has cohomogeneity one and its principal orbits are homogeneous hypersurfaces of ℝ^d: parallel hyperplanes, concentric spheres, coaxial cylinders S^{m−1}×ℝ^{d−m}. An axis can carry no mass, since μ is diffuse (s−1 > d−m).
**(d) Lemma 7.** With v_i = (log z_i)′ one gets Σ_jw_jz_jD_{ij}z_i^{−1}(ψ_i−ψ_j)+K_iψ_i = 1, ψ = −v. The right side is constant only for the trap F_i = θr_i. D is symmetric, D(r,t)/r = (s−1)^{−1}Σ2n(2n+s−1)a_nr^{2n−2}t^{−s−2n} for r < t increases in r. So the hypotheses of [A], Lemma 7 hold and ψ is nonincreasing.

## 5. Issues, with replacement text (no fatal issue, no gap in Theorems E, E′)

**1. (to be fixed) Proposition 2, extension of the formulas to all g ∈ G.** The reason given ("the double integrals converge by the bound for L") is not sufficient: with th′ = O(1/r) one needs ∫_0^1I_1(p)dp/p < ∞, that is (D) with an additional logarithm. Replace "Both formulas extend to all g in G, … by the bound for L. As th' is arbitrary, (ii) and (iii) are each equivalent to L = 0." by: "As th' is arbitrary, L = 0 on G implies (ii) and (iii). Conversely let (ii) hold; then L(r th) = 0 for all Lipschitz th with compact support. For g in G and eps > 0 let g_eps = g on [eps,infinity) and g_eps(r) = r g(eps)/eps for r < eps. Then g_eps = r th with such a th, the g_eps have a common Lipschitz constant and g_eps -> g, and the bracket in L is bounded by C max(r,t)^{1-s} (C r^2t^{-1-s} for far pairs) uniformly in eps; so L(g) = lim L(g_eps) = 0. If (iii) holds, use g_eps(r) = r^s g(eps)/eps^s for r < eps in the same way."

**2. (to be fixed) Proposition 4, definition of P_n.** If S has more than n elements longer than 1/n in (0,M_n], no such partition exists. Replace "such that the first n elements of S … have length <= 1/n" by: "such that the first n elements of S contained in (0,M_n] (in a fixed enumeration) are cells and every cell that is not an element of S has length <= 1/n". The proof does not change (the cell that contains e_0 ∈ E either has length ≤ 1/n or is an element of S that ends at e_0); Section 9 already constructs such partitions.

**3. (to be fixed) "Not products" (Status, Section 11, sheet text) has no proof.** Add in Section 11: "If a measure m_{d-m} x mu_nu of Theorem E' (2 <= m <= d) is the image of m_{d-1} x nu' under a rigid motion, it is invariant under the translations parallel to a hyperplane L. L contains a vector whose component in R^m is not 0, and mu is invariant under R^{d-m}; so mu_nu is invariant under a translation z != 0 of R^m, by the rotations under all translations of length |z|, hence under all translations, and mu = c m_d."

**4. (to be fixed) Section 11, "the ball is a compact component of the support"** needs that atoms are isolated; the text says that the structure theory is not used. Proposition 10 does not give it. Add:
"**Lemma 11.** Let mu_nu be reflectionless. Every atom x of nu is an isolated point of supp nu. *Proof.* Let w = nu({x}). Left side: Proposition 2 (cut left of x) gives w int_{r<x}|kap(x/r)|dnu <= I(x-) < infinity, so nu([x-2h,x)) = o(h^beta). For f(v) = int_{t<v}kap(t/v)dnu(t) the mean over v in (x-h,x) is <= C_0+o(1), C_0 independent of h: for t < x-2h use kap(t/v) <= C(1+|kap(x/t)|), for t >= x-2h the mean is <= Ch^{-beta}nu([x-2h,x)). So there are v < x arbitrarily near x, not atoms, with I(v) = J(v) and f(v) <= 2C_0+1. For almost every p in (v,x), (4) with V = (v,p] gives w|kap(x/v)|nu(V) <= nu(V)[Cnu(V)+f(v)]. As |kap(x/v)| -> infinity for v -> x, nu(V) = 0 if v is near x, so nu((v,x)) = 0. Right side: Proposition 2 at p = x gives w int_{t>x}|kap(t/x)|dnu <= I(x) < infinity; as before g(y) = int_{t>y}|kap(t/y)|dnu(t) <= 2C_0'+1 for some y > x arbitrarily near x with I(y) = J(y), and (4) with V = (v,y], x < v < y, gives w kap(x/y)nu(V) <= g(y)nu(V); so nu(V) = 0. QED"

**5. (cosmetic) Theorem E′, hypothesis.** Write "a connected Lie group of isometries" (for an arbitrary connected subgroup the dimension of an orbit is not defined). Theorem E′ depends on Theorem B of `constructor_R2.md` for the products m_{d−1}×ν. **I did not audit that text**; Theorem E and the case 2 ≤ m ≤ d of Theorem E′ do not use it.

**6. (cosmetic) Two hypotheses.** (K2): "and c x^{-1-s} <= |kap(x)| for x > 1" (for x → 0 the inequality is false, κ(x) → 1). Lemma 3(b): "Let v in (y/4,y/2) satisfy (2) and nu({v}) = 0" (otherwise κ(t/r) ≤ κ(t/v) fails for t = v).

**7. (to be fixed) Item numbers.** (30)–(35) are occupied on the current sheet. The reports use (36) with two meanings: in R4 for the products (Theorem B), in R and R5 for the undulated layers (Theorem A). Proposal: (36) products (Theorem B), (37) undulated layers and their families (Theorems A, D), (38) Theorem E′, (39) minimizers.

## 6. Proposed text for the sheet (corrected)

\item[(38)] \emph{All measures with a $(d-1)$-dimensional symmetry group}. Let $\mu\ne0$ be reflectionless for $R^s$, $s\in(d-1,d)$, and invariant under a connected Lie group of isometries that has a $(d-1)$-dimensional orbit. Then, up to a rigid motion, $\mu$ is a product $m_{d-1}\otimes\nu$ as in (36), or $\mu=m_{d-m}\otimes\mu'$, where $2\le m\le d$ and $\mu'$ is a rotation-invariant reflectionless measure on $\R^m$ for the index $s-d+m$. The rotation-invariant reflectionless measures on $\R^d$, $d\ge2$, are described by their ordered masses. For every family $S$ of pairwise disjoint bounded intervals $(\tau,\tau']$ of the mass axis $(0,\infty)$ there is exactly one, up to dilations, for which the atoms of the radial mass distribution are given by $S$ (one atom of mass $\tau'-\tau$ for each interval, with the mass $\tau$ inside the sphere); for $S=\emptyset$ it is $c\,m_d$. There are no others; in particular their total mass is infinite. The atoms may accumulate, also at the centre. So positive masses $w_0,w_1,\dots$ on concentric spheres $r_0<r_1<\dots$ can be put in equilibrium if and only if $\sum_jw_j=\infty$, and the radii are unique up to a common factor. Except for $c\,m_d$ none of the measures $m_{d-m}\otimes\mu'$ is a product $m_{d-1}\otimes\nu$. \emph{Idea:} the reflectionless condition is one identity for almost every radius (the self-repulsion of the ball equals the compression from outside); a pair inequality for the forces between spheres replaces convexity; finite problems in a harmonic trap give existence and uniqueness. New as far as we can tell.

## 7. How much of the full description is still open

With (36) and (38) the description is complete for all reflectionless measures whose symmetry group has an orbit of dimension d−1: hyperplanes, spheres, cylinders; the data are the ordered masses. (Positions are determined by the masses, but not given by a formula.) **Open:** all measures without such a symmetry. There one has only examples: the undulated layers and their families near the lattice (Theorems A, D), and for one value of s the measure on two orthogonal hyperplanes (item (34)). Not known: any classification of them, even for d = 2, or for measures invariant under the translations of ℝ^{d−2} (this is the plane problem); whether full support forces c·m_d without symmetry; whether a non-product can have a continuous field that violates (G). So the answer to "describe all" is complete in the class where the problem is one-dimensional and open outside of it; the examples show that there arbitrarily many parameters are needed.
