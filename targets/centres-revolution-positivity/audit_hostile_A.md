Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N121 centres, N100 domains of revolution, N084(b) positivity set)

Audited file: `constructor_A.md`, md5 `882c62336eaed83d30e9d772f83049b4` (computed at 11:45 PT, Tue 29 Dec 2026, before reading).
Status: FINAL (12:43 PT, Tue 29 Dec 2026). No file named `blind_reconstruction_*` was opened. Programs: folder `code_audit_A/`.

## Verdicts (no fatal error found; every fix is written out below)
| Claim | Verdict | Fixes |
|---|---|---|
| A1: s–c, mean width, every d ≥ 2 | **VALID** | three explanatory lines; side remark "d ≥ 3" on the modified boundary centroid must read "d ≥ 6" (A-3) |
| A2: s–o, mean width, d = 2 | **VALID WITH FIXES** | the word "exactly" in the equality case is not proved in the text; proof supplied (A2-1) |
| A3: s–c, diameter and circumradius, d = 2 | **VALID WITH FIXES** | hand computations are only in another file: insert them (A3-1); optional direct proof for D ≥ 3 (A3-2). The last step was proved again by an independent interval program |
| B1: Lin's conjecture, domains of revolution | **VALID WITH FIXES** | explicit φ = ρ^a (B-1); limits of ∇f_j (B-2); end of the proof (B-3); d₁, d₂ ≥ 2 in the variant (B-4); unproved remark on cylinders (B-5) |
| C1: exponent (3n−4)/8 | **VALID WITH FIXES** | uniform constants (C1-1), frequency bound on [0,2] (C1-2) |
| C2: exponent (n−2)/4 with logarithms | **VALID WITH FIXES** | omitted lines C2-1 to C2-6; the remark on mean growth is wrong as written (C-R) |

Literature: all six claims new as far as I can tell. One missing credit on the N121 sheet (McMullen 1984 for its Theorem C(b)), two credits to add for the methods in B and C (section "Literature").

## Part A

### Theorem 1 (every d ≥ 2)
Checked line by line; nothing false.
* *Set-up.* s = E[h_K(G)G], w̄ = 2E h_K(G)/E|G|, γ_d = √(2/π)/E|G|, κ = 2λ/E|G| = √(2π)(½ − 1/(d+1)), s_u − λw̄ = E[(t−κ)h_K(G)], and E[(t−κ)t⁺] = ½ − κ/√(2π) = 1/(d+1). Correct. The expression s_u − λw̄ − c_u is translation invariant and homogeneous, so the normalisation is allowed. Minkowski–Radon: c_u ≥ 1/(d+1).
* *d ≥ 5.* κ ≥ √(2/π) ⇔ d ≥ (π+2)/(π−2) = 4.504. The symmetrisation ½(K+σK) keeps s_u and w̄ and contains 0 and u; c_u is not symmetrised (the bound c_u ≥ 1/(d+1) is used for the original K), so there is no circularity. ψ is monotone on both half-lines because ∂_t h_K = x_u(maximiser) ∈ [0,1]. Equality would give h(t,G′) = 0 for t < 0, so the symmetrised body would be a segment: impossible.
* *d = 2.* The formula for s_u (parts in ∫y dα) and the perimeter are right. (i): all four integrals recomputed by hand, and L·[second] − bσ·[first] = (aT+b(T−σ))² = (LT−bσ)². ℓ is continuous on [0,1] (concave and upper semicontinuous), so β is a finite positive measure. (ii): N′ → −1/12 at infinity, I = 0.0760315835…, 3I = 0.228 < ⅓. The case Y = 0 is covered.
* *d = 3, 4.* The formula for s_u − λw̄ − 1/(d+1) and both closed forms of e(β) agree with the definition (18 points, 25 digits). ½(e(p)+e(q)) ≤ e((p+q)/2) for p+q ≥ 0 also when q < 0 < p (then e′(p) ≤ e′(q), because φ(ρp) ≤ φ(ρq) and Φ(ρp) ≥ ½ ≥ Φ(ρq)); for p+q ≤ 0 the sum is ≤ 0. The constants k = π/8, 3/5 are right.
* *(iii).* Correct. Chord function on conv(PM₀ ∪ {Px₊}): ≥ D(1 − gauge), integral ≥ D|PM₀|/n. The factor q^{1−n}·qⁿ = q ≤ 1 is dropped, in the right direction.
* *(iv).* Correct, including T < τ and T = 0. The step ∫_0^h M(W′) − kW(0) ≤ hM(W(h)/h) uses M′ ≥ −k.

Numbers in ball arithmetic (`check_A1_A2_constants.py`, all comparisons certain):

| | max M | (1−n/R₁)J(h₀) | S(h₀) | (1−n/R₁)J(h₀)/h₀ | (1−n/R₁)J(τ) | slope < k |
|---|---|---|---|---|---|---|
| d = 3, h₀ = 0.0398 | 0.00988856 | 0.00990970 | 0.218657 | 0.248988 | 0.0140959 | 0.2221 < 0.3927 |
| d = 4, h₀ = 0.0019 | 0.00071908 | 0.00075424 | 0.072379 | 0.396969 | 0.0125 | 0.1834 < 0.6 |

*Lines to add (not gaps):* (a) in (iii), for the part of dg over (T′,1) use J(y)/(1−y)^d = (d/(d+1))y ≥ (d/(d+1))T′ ≥ J(T′), and g(0)+∫_{(0,T′]}(1−y)^d dg ≤ g(T′), g(T′)−g(h) ≥ (1−n/R₁)g(T′); this gives c_u − 1/(d+1) ≥ (1−n/R₁)min_{[h,T′]}J. (b) J increases up to 1/(d+1) and then decreases, and τ/R₁ < 1/(d+1); hence min_{[h,T′]}J ≥ min{J(h),J(τ)}. (c) S(h) increases in h because τ < 1.

### Theorem 2 (d = 2, s and o, mean width)
The inequality and the constant are correct. q is |s|/w̄ for K_α (arc measure plus exterior angle α/2 at (±cos α, sin α); perimeter 2+π−2α+4sin(α/2)). α₀ = 0.2937714295…, C = 0.1945120954… (ball arithmetic); sin(α₀/2) = 0.1464 < C < sin α₀ = 0.2896, as used. (∗) is F′(α₀) = 0. Step 1: the integration by parts is right, h_K(α₀) ∈ [0,1], Q′(α₀) ≥ 0. Step 2: number of zeros of cos(θ−φ) in N, the two ODEs, a = 1.0355161 < π/2, c = 1.1838576 > 0: right. Step 3: J″ = −½Σ(C sin δ − δ sin φ₃) recomputed by hand; J′ is continuous when a bisector crosses the end of N, so J is concave on the whole arc; gaps are ≤ π because 0 ∈ conv P; the second move (p₁ to (−1,0) or −p₂) stays in the lower half circle.

**Fix A2-1 (needed for the statement).** The text proves "equality for K₀", not "exactly". Proof to add. *Q < 0 on (α₀/2,α₀):* let sin θ* = C. On (α₀/2,θ*] this is clear. At a first zero θ₂ ∈ (θ*,α₀) we would have Q′(θ₂) ≥ 0, but ∫_{θ₂}^{α₀} sin(α₀−t)w dt = −Q′(θ₂)sin(α₀−θ₂) (as Q(α₀) = 0), and the left side is > 0. *Equality* forces h_K = h_P on N, h_K = 1 on [α₀,π−α₀], S = 0 on (α₀/2,α₀) and its mirror image, and J(P) = J(P₀). Take P′ ⊂ P, an antipodal pair or a triple with 0 in the interior of its triangle; J(P′) = J(P₀). For a triple choose p₃ ∈ P′ with sin φ₃ < 0; it is an interior point of its admissible arc and J is strictly concave there, so J(P′) is larger than one of the end values, which are ≥ J(P₀): impossible. So P′ is a pair, and Step 2 gives P′ = P₀. Then h_P ≥ |cos θ| and J(P) = J(P₀) give h_K = h_P = |cos θ| on N. h_K = 1 on [α₀,π−α₀] and K ⊂ B(0,1) give the arc. On [α₀/2,α₀] h_K is A cos θ + B sin θ with the values cos(α₀/2) and 1 at the ends, so h_K = cos(θ−α₀). Hence K = K₀. (This also shows that α₀ is the only maximum point of q.) The first sentence also proves "Q ≤ 0 between", for which the text gives no reason.

### Theorem 3 (d = 2, s and c, diameter and circumradius)
Correct. Reduction: r, l concave ≥ 0; c_u − ⅓ = (N(r)+N(l))/(6|K|); |K| ≤ area of the disc of diameter D cut by a strip of width 1 (central symmetrisation); 2π(s_u−c_u) ≤ π/3 + (F_R−γM_R) + (F_L−γM_L). Lemma: ∫κ = 1; μ+N(f) = f(0)+∫gκ; mean of κ on [0,τ] is 1+τ−τ²; ∫_t^1κ = (1−t)²(1+t); the extreme points of {x ≥ 0 nondecreasing, ∫x ≤ V−μ} are 0 and the multiples of 1_{[t,1]}; T·A(V/T) increases with T ≤ t. (1): V−∫xκ ≥ μ ≥ 0, so −A(V−∫xκ) is convex in x; G(μ) is concave; right. (2): right; the case x = 0 gives φ(0).

*Last step.* (α) `cert_N121_diam.py` read line by line: every criterion is a valid one-sided bound, the derivative bounds in `ok_b` are right, the boxes cover the stated ranges; rerun: 24669+7+10994+313 boxes, proved. (β) Own program `check_A3_laststep.cpp`: other language, outward rounding, original inequality in (D,m,t,x), x = V/(1+V) ∈ [0,1] (no cut at V = 60 or V = 10, D kept as a variable for D ≤ 1.2, no reduction to S), mean value form with interval gradients; self-test 2.4·10⁶ points without violation. It proves (a) with 2803+7 boxes, (b) outside the corner {m ≤ 1/64, V ≤ 3/32} with 5967 boxes, (c) with 53 boxes, γ(1.2) ≥ 1.006009, γ(3) = 0.355768…. (γ) The parts by hand (V ≥ 60; V ≥ 10; corner; (c) for t ≤ ½, t ≥ 0.9, V ≥ 0.9, V ≤ 0.05) are only sketched in `constructor_A.md`; the complete lines are in `notes_F.md`, Result 1c. I checked all of them: correct. Sampling in the corner: S/((π/3)(√(1+m²)−1)) ≤ 3·10⁻⁶.

**Fix A3-1.** Copy the hand computations of notes_F, Result 1c, items (a)–(c), into the proof, and put the certificate next to the text ("this folder" is wrong here). **Fix A3-2 (optional, makes D ≥ 3 self-contained).** Let T be the maximum point of ℓ. By the sum rule for the arctangents s_u ≤ ½+(1/π)∫_0^T arctan(ℓ′/2)dy, so s_u < ½+T/2 if T > 0 and s_u ≤ ½ if T = 0; and the formulas of Theorem 1, (i), give 3c_u−1 ≥ T²/(1+T), so c_u − T/2 ≥ (1−T)(2+T)/(6(1+T)) ≥ 0. Hence s_u − c_u < ½.

### Tests and side statements of Part A
* Random bodies and local maximisation: plane (`test_plane.cpp`, 4·10⁵ polygons and hill climbing) 0.261799 ≤ π/12, 0.166666667 ≤ 1/6, 0.193598 ≤ 0.194512, 0.333333333 ≤ ⅓; polytopes in ℝ³ with exact formulas 0.499978 < ½; bodies of revolution d = 2,…,6 at most 0.9996·C_d. Intermediate statements ((i), (ii), Γ_ω < c_u − ¼, (iii), J(P) ≥ J(P₀), (1), (2)): no violation (`test_lemmas_A.py`).
* *Side statement that is wrong as written.* "For d ≥ 3 the same method gives (d−2)/(2dγ_d) for a modified boundary centroid": the method is the one of the case d ≥ 5; with κ = √(2π)(½−1/d) it needs κ ≥ √(2/π), that is d ≥ 2π/(π−2) = 5.50. **Fix A-3:** write "d ≥ 6" (as in notes_F); for d = 3, 4, 5 nothing is proved. It concerns only the paragraph "Not settled".
* The remark on d → ∞ (constants 1 and 2) is right; I checked it with the bodies of notes_F: s → top because r·max|g_i| − ϱ|G′| → ∞; c → bottom because conv(±e_i) is covered by e^{o(d)} balls of radius η√(log d/d), so for fixed y < 1 the section at height y has volume at most e^{o(d)}(1+η)^{d}((1−y)ϱ)^{d−1}|B^{d−1}|, and the (d−1)-th root of this volume is concave in y.
* Side result (1): the maximum of 1+x−x²−x³+x⁴, x = sin(ψ₀/2), is (405+51√17)/512 = 1.2017156 at x = (√17−1)/8. Correct, also for d ≥ 4 (the only incentre is q). "See Section 2" refers to another file. Side result (2) (heart of a thin tetrahedron): proof in notes_F read, correct for m ≥ 3; also tested with 4·10⁵ directions for four tetrahedra.

## Part B (B1): **VALID WITH FIXES** (all small, specified here)
1. *Regularity.* A bounded harmonic h with nontangential limits 0 σ-a.e. on U is the Poisson integral of its boundary values in small Lipschitz cylinders, so it is continuous and 0 on U; Caccioppoli for h^± gives W^{1,2} up to U. Rotations preserve Ω, U, Δ. The difference quotients (h∘R_s − h)/s vanish on U and are bounded in W^{1,2} on smaller invariant sets, so Xh is harmonic with trace 0; k steps with gaps δ/k give ‖X^αh‖₂ ≤ (C|α|/δ)^{|α|}‖h‖₂. Correct. Rellich with an invariant field e, ⟨e,ν⟩ ≥ c > 0 (exists for every Lipschitz constant of G) gives the L² bounds of ∂_ν(X^αh) = X^α∂_νh. Correct.
2. *Analyticity on almost every orbit.* The sum over the m^k words of length k of ∫‖X^α∂_νh(p,·)‖²dp, divided by m^k(2Ck)^{2k}, converges, so for a.e. p all bounds hold with one C_p. Since ΣX_{ij}² = Δ_S, ‖Δ_S^k u‖₂ ≤ C_p(C′k)^{2k}, the degree-j part of u is ≤ C_pe^{−cj}: u is real-analytic. d = 3: the orbit is a circle, X = ∂_θ; the same.
3. *Fubini.* dσ = ρ^{d−2}ds dθ; ∂_νh = 0 a.e. on E. S^{d−2} is connected for d ≥ 3. Correct.
4. *Two-dimensional step.* The identities div(ρ^{d−2}φ²∇(f/φ)) = φρ^{d−2}Lf and ∂_ζ̄F = −(∂_ζλ/λ)F̄ were verified symbolically (`check_BC_identities.py`).

**Fix B-1 (choice of φ).** "Take a positive solution φ" says nothing about its behaviour at Γ. Take φ = ρ^a, a = ½(−(d−3)+√((d−3)²+4c_j)) ≥ 0. It is an explicit positive solution; λ = ρ^{(d−2)/2+a} and ∂_ζλ/λ = ((d−2)/2+a)/(2ρ) are smooth and bounded near Γ (also across Γ). So the similarity principle is needed only for a bounded smooth coefficient (S = Cauchy transform of a bounded function: bounded and Hölder continuous), and F = λ(∂_ζf/φ − f∂_ζφ/φ²) has nontangential limit 0 wherever f and ∇f have. No case "φ vanishes" occurs.
**Fix B-2 (limits of ∇f_j).** Add: N(∇h) ∈ L²(U′) (Dahlberg; Jerison–Kenig), so N(∇h)(p,·) ∈ L²(S^{d−2}) for a.e. p, and dominated convergence gives the nontangential limit 0 of ∇f_j at a.e. p ∈ E′.
**Fix B-3 (end).** Privalov is applied in a small Lipschitz Jordan domain (rectifiable, so length and harmonic measure have the same null sets). F ≡ 0 there gives f_j ≡ 0 there, and then in the connected set G by analyticity.
**Fix B-4 (variant).** {(|x′|,|x″|) ∈ G} needs d₁, d₂ ≥ 2: for d₁ = 1 the orbits are not connected (that case is the theorem itself on each side). There φ = ρ^a r^b.
**Fix B-5 (unproved remark).** "For a local cylinder the argument gives only |h| ≤ e^{−c/r}" is called a sketch in notes_C; mark it as unproved or delete it. It is not used.

## Part C
### C1 (exponent (3n−4)/8): **VALID WITH FIXES** (two lines)
* *Reduction.* w = f_λ/φ, div(φ²∇w) = 0, w harmonic for φ^{4/(n−2)}g: correct; only closeness of the rescaled metric to the Euclidean one in C^k is used, no analyticity. Balls: if f_λ has no zero in ¾D, then f_λ > 0 there; small D: a zero in ¾D and a ball of radius r/4 about it; large D: the nodal set is Cλ^{−1/2}-dense. Growth: Donnelly–Fefferman, Theorem 4.2 (smooth metrics).
* *Frequency.* With 𝒩 = ∫_{B_r}|∇w|²/I (not multiplied by r): I′/I = 2𝒩+(n−1)/r+O(r) and 𝒩′ = 2𝒱−𝒩/r+O(r𝒩), from Hess(r²/2) = g+O(r²). Correct; checked numerically on Euclidean expansions. So ∫_1^2𝒱 ≤ CN.
* *DN operator.* Λ and A = (−Δ_{S_r})^{1/2} are first order pseudodifferential operators with the same principal symbol (Lee–Uhlmann 1989), so Λ−A is bounded on L². ‖(Λ−𝒩)v‖² = 𝒱I. Correct. *Curved test* (hyperbolic metric, n = 3, separated solutions, degrees k ≤ 1280): (Λ_k−A_k)r stays between −0.42 and −0.66 for r = 1 and r = 0.25; (𝒩′−2𝒱+𝒩/r)/(r𝒩) = −0.315 and −0.332, that is, the error term is O(r𝒩) as claimed.
* *Sogge.* Hypotheses: closed smooth manifold of dimension d = n−1 ≥ 2, unit windows. p = 2(d+1)/(d−1) = 2n/(n−2), σ = d(½−1/p)−½ = (d−1)/(2(d+1)) = (n−2)/(2n). Exact. Σ_μ(1+μ)^{2σ}(1+|μ−𝒩|²/N)^{−1} ≤ CN^{2σ+1/2}, because 2σ < 1 and 𝒩 ≤ CN. Hölder with θ = 2/(n+2) gives the power n/2, and (σ+¼)n/2 = (3n−4)/8 (exact arithmetic for n = 3, 4, 5, 10).
* *End.* The harmonic measure of B_r at 0 has a density between two constants; ∫v dω = 0; Cauchy–Schwarz; integration over r. Correct.

**Fix C1-1.** Say that all constants are uniform: the metrics on B₄ form a bounded set in every C^k close to the Euclidean metric, and the constants of Sogge's theorem on S_r, 1 ≤ r ≤ 2, and ‖Λ−A‖ depend only on finitely many derivatives. **Fix C1-2.** Say that 𝒩(r) ≤ CN for r ≤ 2 follows from the doubling estimate and the almost monotonicity of r𝒩(r).

### C2 (exponent (n−2)/4 up to logarithms): **VALID WITH FIXES** (the five steps are correct; omitted lines supplied)
* *Step 1.* The two integrations by parts give 2∫V dμ + 2∫(𝒩−Lψ′)²dμ = L∫ψ″dμ + O(ML) + boundary terms. So (1) is right (also tested numerically). max J/∫J ≤ ∫|(log J)′|dμ ≤ C(ML)^{1/2}; the good ρ have length ≥ c(ML)^{−1/2}. Right.
* *Step 2.* Right with fixes C2-1, C2-2.
* *Step 3.* With s = (ρ−R)/R: ½log J − log|w(x₀)| ≤ LR(0.61|s|−2s²+0.0021)+C log L, and the maximum of ½log J − log|w(x₀)| is ≥ −0.0017LR−C log L. So good ρ have |s| ≤ 0.311+o(1), the end values are smaller by e^{−0.38LR}, and ψ_α′ = α+4s ∈ [0.12,2.88]. The stated 0.32, 0.3, 0.1 ≤ |p| ≤ 3 are right. (3) holds for |x′−x| ≤ R/8, because then |s′| ≤ 0.445.
* *Step 4.* (y,α) ↦ (ρ,p): dy dα = (ρ/|p|)^{n−1}dρ dp (Euclidean case). |P| ≤ C|T|: every p ∈ P has barycentric coordinates at most 2 in absolute value. min_j⟨p_j,ζ⟩ = ⟨p̄,ζ⟩−h(ζ). The formula for ⟨p̄,ζ⟩ is exact in ℝⁿ. |{h ≤ τ}| = τⁿ|(T−p̄)°| = c_nτⁿ/|T|. The exponent −n+(3n−2)/4 = −(n+2)/4. Right.
* *Step 5.* Right: −(3n−2)/4+(n+2)/4 = −(n−2)/2. All sets are Borel in (x,y,α).
* *Consistency test.* w = e^{Lx₁}cos(Lx₂): |E| ≈ L^{−n/2} ≥ L^{−(3n−2)/4} and |P| ≈ (log L/L)^{n/2} ≤ L^{−(n+2)/4}, quotient ≈ 1, as it should be.

**Lines to add.** **C2-1:** if 𝒩_y ≤ CL near ρ, then max_{S_ρ(y)}|w|² ≤ CLⁿ∫_{|ρ_y−ρ|≤1/L}w² ≤ L^C I_y(ρ); so the points with 0 < w < L^{−C}max|w| carry less than half of ‖v⁺‖₁, which gives the condition w ≥ L^{−C}max|w| in (2). **C2-2:** dilate S_ρ(y) to unit size; the window has centre ρ𝒩_y ≤ CL and width ρ(ML)^{1/2} ≥ 1. **C2-3 (𝒩_y ≤ CL on [R/2,3R/2]):** I_y(2R) ≥ L^{−C}|w(x₀)|², I_y(4R) ≤ L^C|w(x₀)|²e^{CLR}, LR ≫ log L, and ρ𝒩_y is almost increasing. **C2-4 (w(y) negligible):** log|w(y)/w(x₀)| ≤ −0.998LR+C log L, but ‖v‖₂ ≥ L^{−C}|w(x₀)|e^{L(ψ_α(ρ)−0.002R)} with ψ_α ≥ −α²R/8 ≥ −0.32R. **C2-5 (centre z):** choose c after the constant in CM|ζ|², c ≤ 0.2, and use |t| ≤ s/2; then S_{s+t}(z) ⊂ {|ζ| ≤ R/8}. J̄(t) ≤ L^Cw(x)²e^{−2LMt²}, max J̄ ≥ L^{−C}w(x)² (mean value over B(x,1/L)), L/M ≥ c(log N)⁴, so the ends are negligible and good t satisfy LMt² ≤ C log L. 𝒩_z ≤ CL as in C2-3 (I_z(2s), I_z(3s)). |w(z)| ≤ L^Cw(x)e^{−L|p̄|s/2}, but ‖v‖₂ ≥ L^{−C}w(x)e^{−C(L log L/M)^{1/2}}, and Ls = cL/M is much larger than (L log L/M)^{1/2}. **C2-6:** if 𝒩_0(1.5) ≤ (log N)⁵, use the proof of C1 on [1,1.5] with (log N)⁵ in place of N (Mangoubi's theorem is stated for eigenfunctions).

**Fix C-R (remark for the sheet, wrong as written).** "The route 'most balls of radius λ^{−1/2} have bounded growth' is closed for smooth metrics … the mean growth on such balls can be a power of λ." (a) A power is claimed in those manuscripts only for n ≥ 5 (S⁴×S¹ and products); for n = 3, 4 only that the nodal measure divided by √λ is unbounded. (b) An unbounded *mean* growth does not contradict bounded growth on a fixed proportion of the balls. Write, for example: "the route through a bounded *mean* growth is closed for smooth metrics of dimension n ≥ 5 by those manuscripts (unrefereed)". (I read only their introductions and the introduction of arXiv:2612.37358; the statement on the growth, as opposed to the nodal measure, should be checked there before it goes on the sheet.)
*Observation.* (3n−4)/8 > (n−2)/4 for all n, so C2 implies C1 for large λ; C1 is only a step.

## The blind statements
All six statements are true and correctly formulated. Suggested additions: in C1, C2 "f_λ real, not identically zero"; in B1 nothing is lost if Ω lacks the axis (a line has capacity 0 for d ≥ 3, and the proof is local). A2: α₀ is the only maximum point (see Fix A2-1).

## What is settled on the sheets, and what stays open
* **N121, table.** Row s(K), c(K): mean width (d−1)/(2(d+1)γ_d) for every d ≥ 2 (strict; optimal: thin cones); diameter 1/6 and circumradius ⅓ for d = 2 (strict; optimal: thin isosceles triangles). Row s(K), o: mean width 0.194512… for d = 2 (equality: K₀). Open: s, c for d ≥ 3 (diameter, circumradius); s, c(∂K) for all d (diameter, mean width, circumradius); s, i for d ≥ 3 (diameter, circumradius); s, o for d ≥ 3 (diameter, mean width, circumradius); and the open entries without s(K).
* **N100.** Lin's conjecture for Lipschitz domains of revolution with zero set U invariant under the rotations, any Lipschitz constant, any h. The conjecture for general Lipschitz domains, d ≥ 3, stays open.
* **N084(b).** For smooth metrics λ^{−(n−1)/2} is replaced by (log λ)^{−C}λ^{−(n−2)/4}. The optimal order for smooth metrics (is it (log λ)^{1−n}?) stays open.

## Literature
Searches (29 December 2026): web, arXiv (listing by date), zbMATH, Crossref; words: Steiner point / curvature centroid / Krümmungsschwerpunkt with centroid, mean width, circumradius, diameter; boundary unique continuation, Lin's conjecture, revolution, axisymmetric; local asymmetry, positivity set, quasi-symmetry, spectral clusters.
* **A1–A3: new as far as I can tell.** **Missing credit on the sheet and in the paper on the five centres:** P. McMullen, *The Hausdorff distance between compact convex sets*, Mathematika 31 (1984), 76–82 (abstract and Zbl 0556.52006 read): a convex body with the mean width of a segment of length 2 and Steiner point 0 lies in the unit ball. This is Theorem C(b) of the sheet, |s(K)−x| ≤ w̄(K)/(2γ_d) for all x ∈ K and every d (without the strict sign), and hence the upper bound in the entry (s(K), i; mean width). The sentence "we found no other bound for |s(K)−o|" and the list "Known before" must be changed. Not seen: R. C. Bose, S. N. Roy, *On the four centroids of a closed convex surface*, Bull. Calcutta Math. Soc. 27 (1935), 119–146 (Zbl 0014.41103, no review text).
* **B1: new as far as I can tell.** Newest confirmation that the general case is open: C. Jeznach, X. Tolsa, arXiv:2612.42592 (quotation checked: "The corresponding result for large-constant Lipschitz graphs remains open"). Credit to add for step (3): L. Baratchart, J. Leblond, S. Rigat, E. Russ, *Hardy spaces of the conjugate Beltrami equation*, J. Funct. Anal. 259 (2010), 384–427, Remark 4.3.2: solutions attached to div(σ∇u) = 0, σ Lipschitz, in smooth plane domains vanish if their trace vanishes on a set of positive measure (same tool; motivated there by axisymmetric potentials).
* **C1, C2: new as far as I can tell.** Credit to add: C. D. Sogge, S. Zelditch, *Lower bounds on the Hausdorff measure of nodal sets*, Math. Res. Lett. 18 (2011), 25–37, Proposition 2: ‖f_λ‖₁ ≥ cλ^{−(n−1)/8}‖f_λ‖₂ by the same L^p bound and Hölder's inequality. As ∫f_λ = 0, this gives Vol{f_λ > 0} ≥ cλ^{−(n−1)/4} for D = M, which is better than Mangoubi's bound and than C1 there, but weaker than C2. No counterexample to quasi-symmetry for smooth metrics was found that would conflict with C2.

## Programs (`code_audit_A/`)
`check_A1_A2_constants.py` (ball arithmetic), `check_A3_laststep.cpp` (interval proof), `test_plane.cpp`, `test_bodies.py`, `test_lemmas_A.py`, `check_side_results.py`, `check_BC_identities.py`. The files in the first two entries are proofs of the numerical statements; the others are tests.
