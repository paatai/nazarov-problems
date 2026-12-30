Curated by Paata Ivanisvili

# Hostile audit: reflectionless measures on undulated layers (N060), Theorem A (constructor_R.md) and Theorem D (constructor_R3.md)

Started 29 December 2026, 11:47 PM PST; finished 30 December 2026, 12:01 AM PST. Objects: `targets/reflectionless-full-description/constructor_R.md`, md5 ba69e4fd59945be71c3995aca681f0a3, and `constructor_R3.md`, md5 2120a0fa019f8258e1f104ebbf78d2de (both agree with the task). Sheet: `problems/N060-*/problem.tex`, commit 9d196bcca. No blind reconstruction and no other report on this target was opened; `constructor_R2.md` was not read.

## Verdict

| Claim | Verdict |
|---|---|
| R, Theorem A, d = 2 (existence, form, analytic dependence, reflectionless) | VALID |
| R, Theorem A, d > 2 (product with m_{d−2}) | VALID |
| R, not a product, not rotation invariant; d = 2: no one-parameter group of rigid motions | VALID |
| R, Lemmas A.1, A.2, bifurcation (Section 6), Section 7 | VALID |
| R3, Lemmas D.1, D.2, formula (1), Theorem D (a), (b), (c) | VALID |
| R, "unlike all examples known so far", "Known before" (Status, Section 10) | VALID WITH FIXES (issue 1: item (34) of the sheet) |
| R3, "no finite list of finitely parametrized families contains them" (Status, sheet text) | VALID WITH FIXES (issue 3: exact statement and proof) |
| Tables of numerical values (not used in the proofs) | VALID WITH FIXES (issue 7: k is off by 2.2·10^{−5}) |

No gap and no fatal issue. Nine issues, three of them to be fixed before the results go to the sheet, with replacement text in Section 6.

## 1. The field equation and the definition on the sheet

Definition (sheet, Precise restatement): μ diffuse, restricted growth; ⟨R(fμ),1⟩_μ = 0 for all f ∈ Lip_0(ℝ^d) with ∫f dμ = 0, where the pairing is ½∬K(X−X′)[f(X′)ψ(X)−ψ(X′)f(X)]dμdμ+∫(1−ψ)R(fμ)dμ, ψ ∈ Lip_0, ψ = 1 near supp f. *My derivation.* Let S_J = {|y| < J+½} contain supp ψ. On S_J×S_J everything converges absolutely (near the diagonal O(|X−X′|^{1−s}); far away ∫_{S_J}|X−X′|^{−s}dμ < ∞, since μ(B(X,r)∩S_J) ≤ C_Jr^{d−1} and s > d−1). Antisymmetry gives ½∬_{S_J×S_J}K[f(X′)−f(X)] = (the first term)+∫_{S_J}(1−ψ)R(fμ)dμ, and the last integral converges to the tail, because |R(fμ)(X)| ≤ C|X|^{−s−1} (here ∫f dμ = 0 is used) and restricted growth. Cutting out |X_1−X_1′| ≤ δ and using antisymmetry again one gets −∫f F_{δ,J}dμ. F_{δ,J} → F uniformly on supp f: the cut-off by the distance and the one by |x−x′| differ by a set of measure O(δ^{1+η}), where |K| ≤ Cδ^{−s}, so by O(δ^α); layers at distance ~J contribute O(J^{−b}) each, so the centre of the symmetric summation is irrelevant. Hence F = 0 on all curves implies that μ is reflectionless. **This direction is the one that is needed, and it is proved in Section 7 of the target.** (Conversely, reflectionless implies F = const on supp μ; not needed.) Diffuse: μ(B(X,r)) ≤ C(r^{d−1}+r^d), s−1 < d−1. Restricted growth: s+1 > d.

## 2. Step table, Theorem A (`constructor_R.md`); every formula derived again

| Step | What I checked | Result |
|---|---|---|
| Sec. 3 | ∫K dz = c x\|x\|^{−(s−d+2)−1}, s−d+2 ∈ (1,2) | correct |
| Sec. 4 | curve j ↦ curve j+1 under (x−π/k,y+1); F^0, F^1; the two reflections, F_y ∈ Y_1, F_x ∈ Y_2; the cut-off \|j\| ≤ J is invariant under j ↦ −j | correct |
| Lemma A.1, F^0 | B is an algebra; q = ∫h′(θ−τv)dτ; \|I\| and the Hölder bound: δ^α from v < δ (η−s+1 = α) and δ^{η+1−s} = δ^α from v > δ; α < 2−s is needed for η < 1 | correct |
| Lemma A.1, F^1 | power series in w with radius (v²/k²+j²)^{1/2} ≥ 1 > ¼; terms O(r^{−s−1}); K_x integral 0, K_y cancels in ±j; one integration by parts for σ; sum over j converges since s > 1; complex k near (0,∞) | correct |
| Sec. 5 | self term k^s·2∫(1−cos mv)v^{−s−1}dv = ∫(1−cos ξu)\|u\|^{−s−1}du; layers G(0,j)−(−1)^jG(ξ,j); cross terms h → F_x and σ → F_y are odd in j and cancel (only in the symmetry classes) | correct |
| Lemma A.2 (i) | G(0,j) = −bc_1\|j\|^{−s}; \|G(ξ,j)\| ≤ C\|j\|^{−s} gives E(0+) = −4bc_1Σ_{j odd>0}j^{−s} < 0; M(ξ,·) continuous at 0 (O(\|v\|^{2−s})); its transform −(3−s)C_sξη²(ξ²+η²)^{−(5−s)/2} is integrable because s < 2; Poisson at the odd multiples of π; E′ > 0 | correct |
| Lemma A.2 (ii) | 2Γ(1−s)cos(πs/2) > 0; −(d/dξ)[ξ^{s/2}K_{s/2}(\|j\|ξ)] > 0 | correct |
| Sec. 6 | C^{1,η} = C^{s+α}; E(mk) = c_2(mk)^s+const+exp. small, T(mk) = c_3(mk)^{s−1}+exp. small; index 0; kernel (cos θ,0) only (E(mξ_0) > 0 for m ≥ 3, T > 0); range; transversality E′(ξ_0) ≠ 0 | correct |
| Sec. 7 | see Section 1 | correct |
| Sec. 8 | hyperplanes in the support; one-parameter groups of the plane are translations or rotations about a point; d > 2: conjugates of the translations of ℝ^{d−2} | correct |

## 3. Step table, Theorem D (`constructor_R3.md`); every formula derived again

| Step | What I checked | Result |
|---|---|---|
| Sec. 3, positions | Φ_L converges, is odd and L-periodic, Φ_L′ < 0; at w = 1 the quadratic form of the derivative is ½ΣΣΦ_L′(i−j)(π_i−π_j)² < 0 on Σπ_j = 0, π ≠ 0; Σw_iE_i = 0 identically, so the L−1 projected equations suffice | correct |
| Sec. 3, "Φ = 0 implies F = 0" | total force of a period cell: for each \|n\| ≤ N the images τ and −τ cancel by antisymmetry, the sum over the x-images converges absolutely, the self part by δ → 0; hence 2πc_0Σw_i = 0 | correct |
| centre of the summation | window \|y\| < J+½ against \|n\| ≤ N for every class j: they differ by a bounded number of layers at distance ~J, each O(J^{−b}) | correct |
| Lemma D.1 | D = p_i−p_j−nL, \|D\| ≥ ½ > 2·⅛; zeroth order w_jc_1Φ_L(p_i−p_j), sum over j zero by the choice of p(w); σ-part by parts; all terms analytic in (w,k,h,σ) | correct |
| Sec. 4, formula (1) | self terms; E: −bc_1\|v\|^{−s}+e^{−iζv}φ_ξ″(v); σ → F_y: iO; h → F_x: iξO; T = ξΣe^{iζv}φ_ξ(v); determinant ET+ξO² | correct, also numerically |
| Lemma D.2 (i)–(iii) | Poisson; order ν = (2−s)/2 ∈ (0,½), K_ν = K_{−ν}, (t²−1)^{−ν−1/2} integrable at t = 1, constant 1/Γ(½−ν) > 0; exchange of sum and integral since t ≥ ξ > 0; sinh t/(cosh t−cos ζ) minimal only at ζ = π | correct |
| Lemma D.2 (iv) | m ≥ 2: E(mξ_0,ζ) ≥ E(mξ_0) > 0; m = 1, ζ ≠ π: E > 0; m = 1, ζ = π: O = 0 for all ξ | correct |
| Fredholm property | m = 0: L−1 against L−1 dimensions; m ≥ 1: principal part c_2k^s\|D\|^s, c_3k^{s−1}\|D\|^{s−1}H, rest compact; kernel e, real because L is even; codimension 1; (d/dk)L_ke = E′(ξ_0)e has no g-component | correct |
| Sec. 5, (a) | Ψ = ε^{−1}Φ is analytic because Φ(w,k,0,0) = 0; derivative in (k,ψ) is an isomorphism ℝ×X_1 → Y; at w = 1 uniqueness gives the measures of Theorem A | correct |
| Sec. 5, (b) | first Fourier coefficients ≠ 0; the curves lie in disjoint slabs for V, ε_0 small | correct |
| Sec. 5, (c) | A(x,y) = (±x+x_0,±y+y_0); masses are means of the densities: at most 2L vectors w′; same smallest period; the first cosine coefficient forces kx_0 ∈ πℤ; ε′ = ±ε: at most 4L | correct |

## 4. Independent numerical test (own program; not used by the proofs)

Own field program: doubly periodic Ewald summation, Gauss–Jacobi quadrature with the weight v^{1−s} for the curve on itself.
- *Linearization.* Four layers, (s,k,ζ,m) = (1.5,1.7,π/2,1), (1.3,1.1,π/2,2), (1.8,0.9,π,1), (1.2,2.3,0,1): all four entries of the matrix (1) of R3 agree with difference quotients of the nonlinear field to 6 decimals, including the signs and the factors i, iξ.
- *Zeros of E.* ξ_0 = 2.311139, 2.109395, 1.858247, 1.517457, 0.943046 for s = 1.1, 1.3, 1.5, 1.7, 1.9: as in the target.
- *Nonlinear equations* (6 harmonics, Newton): solutions exist with max|F| on the whole curve 2·10^{−9} (s = 1.5, ε = 0.05), 3·10^{−7} (ε = 0.1), 3·10^{−9} (w = (1.15,0.85)), 10^{−8} (w = (1.3,0.7)), 2·10^{−9} (s = 1.2), 5·10^{−10} (s = 1.8, w = (1.1,0.9)); densities between 0.98 and 1.02 times w_j. The coefficients of h and σ agree with the tables. **The values of k in the tables are too large by about 2.2·10^{−5}**: I get k = 1.864615, 1.884189 for ε = 0.05, 0.1 (tables: 1.864637, 1.884211), and 1.930666, 2.137944 for w = (1.15,0.85), (1.3,0.7) (table: 1.930689, 2.137970). Not used in the proof; see issue 7.
- *Four layers with unequal masses* (not computed in the target): s = 1.5, w = (1.05,0.97,1.03,0.95), ε = 0.03: Newton's method converges to k = 1.865976, first coefficients 0.02550, −0.03087, 0.02819, −0.03545; the residual on the curves falls from 1.3·10^{−4} with 2 harmonics to 1.3·10^{−5} with 3. This supports Theorem D for L = 4.

## 5. Where I attacked, with my own derivation

**(a) Function spaces.** The curve on itself gives ∫_0^∞v^{−s}[A(θ,v)−A(θ,−v)]dv. The gain is |A(θ,v)−A(θ,−v)| ≤ Cv^η with η = s−1+α, so the integrand is O(v^{α−1}) at 0. No derivative of the kernel is needed, and the moving curve enters only through q = ∫_0^1h′(θ−τv)dτ, which is linear in h with values in the algebra B. So analyticity is that of the power series of (1+k²q²)^{−(s+1)/2} in a Banach algebra. Both limits agree: δ^α from v < δ and δ^{η+1−s} = δ^α from v > δ; hence no logarithm and no loss: C^{1,η}×C^η → C^α with 1+η−α = s and η−α = s−1, the orders of the two linearized operators.
**(b) Fourier modes.** L_k is given on all of X_1×X_2 by its Fourier multipliers, although trigonometric polynomials are not dense in C^{1,η}: L_k is continuous from C^{1,η′}×C^{η′} to C^{α′}, η′ < η, and Fejér means converge there. In the symmetry classes the two components decouple; without them the block is [[E, iO],[iξO, T]].
**(c) Kernel and transversality.** In the space of all periodic perturbations the kernel at k = ξ_0 also contains sin θ (translation in x), constants (translation in y) and the changes of the masses with the corresponding positions; the parity and the side conditions on the means remove these, and in R3 the masses become parameters. E′ > 0 for all ξ > 0 comes from E′(ξ) = (3−s)C_sξΣ_kη_k²(ξ²+η_k²)^{−(5−s)/2}. So the crossing is transversal at a simple eigenvalue and no variational substitute is needed.
**(d) Sign of the masses.** 1+σ_ε > 0 follows from σ_ε = O(ε²) in C^η; the text should say it (issue 4).
**(e) d > 2.** The cut-off |X_1−X_1′| > δ is a cylinder, not a ball. This is allowed, because the double integral of the pairing converges absolutely; after it the integration over z′ is absolutely convergent and gives cK_{s−d+2}(X_1−X_1′).
**(f) Not a product, not rotation invariant.** A hyperplane in the support is connected, so it lies in one slab |y−j| ≤ ⅛ and is horizontal; then h_ε would be constant. For d > 2 invariance under all rotations about a point and under one translation gives invariance under all translations of ℝ^d.
**(g) Consistency with the sheet.** μ(B(x,r)) ~ r^{d−1} for small r, so the Wolff energy is infinite, as (35) requires, and the bound Cr^s fails; the field jumps across the curves, as (33) requires for a non-product.

## 6. Issues, with replacement text

None of them touches the proofs. 1–3 have to be corrected before the results go to the sheet.

**1. (to be fixed) Item (34) of the current sheet is ignored.** Since 29 December the sheet contains a homogeneous reflectionless measure on two orthogonal hyperplanes for one value of s, which is neither a product nor rotation invariant. So the question of R was already answered NO for that s, and "unlike all examples known so far" and "Known before" are not correct.
- R, Status, replace the second sentence by: "**Status: PARTIAL for N060; the question "is every reflectionless measure, up to a rigid motion, a product m_{d-1} x nu (or rotation invariant)?" is answered NO for every s in (d-1,d).** (For the single value s = d-1+0.42505... this was known: sheet, item (34).)" Replace "so, unlike all examples known so far, they do not reduce to a problem in one variable" by "so, unlike the products and the concentric spheres, they have no continuous symmetry, and unlike the measure on two orthogonal hyperplanes (sheet, item (34)) they are not homogeneous and exist for every s".
- R, Section 10, second bullet: "Known before: products; the self-similar families of concentric spheres (sheet, item (11)); for one value of s a homogeneous measure on two orthogonal hyperplanes (item (34)). Rotation or translation invariance or homogeneity reduces each of them to a problem in one variable. The new measures have, for d = 2, only a discrete symmetry group, and no dilation maps them to a multiple of themselves."

**2. (to be fixed) Numbers on the sheet.** (33)–(35) are occupied. Use \item[(36)] for the text in R, Section 13, and \item[(37)] for the text in R3, Section 10; there replace "the family of (33)" by "the family of (36)". In the list "Still open" replace "beyond the concentric spheres of (11) and the hyperplanes of (34)" by "beyond (11), (34), (36) and (37)".

**3. (to be fixed) "No finite list of finitely parametrized families contains them" has no exact meaning** (there are continuous maps of ℝ onto ℝ^L). R3, Status, last two sentences, and the corresponding sentence of the sheet text, replace by: "So these measures are not contained, modulo rigid motions, in a countable union of families with a bounded number of parameters, if the integral of every Lipschitz function with compact support depends locally Lipschitz continuously on the parameters." *Proof to add (d = 2; for d > 2 multiply by a cut-off in z):* "Let n bound the numbers of parameters and let L > n+3 be even. Let f_j(x,y) = φ(x)χ_j(y), 1 ≤ j ≤ L, with φ ≥ 0 in C_c^∞, ∫φ = 1, χ_j Lipschitz, χ_j = 1 for |y−j| ≤ 1/8, χ_j = 0 for |y−j| ≥ 1/4. The map w ↦ (∫f_jdμ_{w,ε})_j = (w_j∫φ(x)(1+σ_j(kx))dx)_j is C^1 in (w,ε) and equal to w ↦ w for ε = 0; so for small ε it is a local diffeomorphism near w = 1, and its image contains an open subset of ℝ^L. For an image g_#ν_t of a member of one of the families under a rigid motion g this vector is (∫f_j∘g dν_t)_j, a locally Lipschitz function of (t,g) (by the uniform boundedness principle the Lipschitz condition in t is locally uniform for f in bounded sets of Lipschitz functions). So it depends on at most n+3 real variables, and the vectors of countably many families form a set of Hausdorff dimension ≤ n+3 < L." (For d > 2 replace 3 by d(d+1)/2.)

**4. (cosmetic) Positivity.** R, Theorem A, and R3, Theorem D, add: "ε_0 (and V) are so small that |σ_ε| ≤ 1/2 (|σ_j| ≤ 1/2, w_j > 0) and |h| ≤ 1/8; so these are positive measures on disjoint curves."

**5. (cosmetic) "On smooth surfaces"** (R, Section 10, first bullet) is not proved; Section 6 gives h_ε ∈ C^{1,η}. Replace by "on C^{1,η} surfaces". (If wanted, add: "Lemma A.1 holds with C^{n+1,η}, C^{n,η}, C^{n,α} in place of C^{1,η}, C^η, C^α, by the same proof for the derivatives in θ; by uniqueness in the implicit function theorem h_ε ∈ C^{n+1,η} and σ_ε ∈ C^{n,η} for |ε| < ε_n.")

**6. (cosmetic) "Depending real-analytically on eps".** Integrals of test functions that are not analytic need not be analytic in ε. Add in both theorems: "that is, (k,h,σ) is a real-analytic function of the parameters with values in ℝ×C^{1,η}×C^η."

**7. (cosmetic, tables) Values of k.** They are too large by about 2.2·10^{−5} (Section 4). R, Section 9: k = 1.864615, 1.884189, 1.970506 and (k−ξ_0)/ε² = 2.547, 2.594, 2.806 for ε = 0.05, 0.1, 0.2. R3, Section 6: k = 1.8646154, 1.9306662, 2.1379438. Or write "k is accurate to about 3·10^{−5}". The other columns agree with my values.

**8. (credit) Closest known constructions.** The statement that the known papers "bend a single band or cylinder" is incomplete. Add in R, Section 11 (and refer to it in R3, Section 8): "Families of infinitely many layers were bent before for a scalar equation: Minlend, Niang and Thiam, Multiply-periodic hypersurfaces with constant nonlocal mean curvature (ESAIM Control Optim. Calc. Var. 26 (2020), DOI 10.1051/cocv/2019047, arXiv:1804.01782), bifurcate from equally spaced parallel slabs; Ren and Wei, Wriggled lamellar solutions and their stability in the diblock copolymer problem (SIAM J. Math. Anal., DOI 10.1137/S0036141003433589), from lamellar solutions. A curve and a density on it are the unknowns in Gómez-Serrano, Park, Shi and Yao, Remarks on stationary and uniformly rotating vortex sheets: flexibility results (Phil. Trans. R. Soc. A 380 (2022), 20210045, arXiv:2012.08709), where the kernel has the exponent s = 1." In the sheet text replace "(the method is that of Cabré, Fall, Solà-Morales and Weth for nonlocal mean curvature)" by "(the method is that of Cabré, Fall, Solà-Morales and Weth for nonlocal mean curvature; for infinitely many parallel slabs see Minlend, Niang and Thiam)".

**9. (cosmetic) R, Section 5, first sentence.** Add: "(Trigonometric polynomials are not dense in C^{1,η}, but L_k is continuous from C^{1,η'} x C^{η'} to C^{α'}, η' < η, where Fejér means converge; so L_k is given by these multipliers on all of X_1 x X_2.)"

## 7. Novelty and the question of the sheet

The sheet asks for a full description; it stays open. New as far as I can tell: for every s ∈ (d−1,d) reflectionless measures without continuous symmetry near the lattice of the source, and in every number of parameters. A short search (30 December 2026) found no reflectionless measure of this kind; the method is known (issue 8). R3 contains Theorem A as the case w = 1, so on the sheet one item may be enough.
