Curated by Paata Ivanisvili

# N091, second round, Parts D, D', E, F, F.1, F.2, G: blind reconstruction

Role: blind reconstructor. Input: EX/blind_inputs/n091_R2_DEFG_blind_statements.md (md5 1fbd1e4c2b086182bf57994c142896b4). Started 2026-12-30 09:02 PST.
Allowed sources: that statement file, paper/nodal-domains-bounded/main.pdf of the repository, published literature. Nothing else on these claims was opened.

No level 2 request was needed. All claims are proved as stated; some are proved in a stronger form (see the table).

## Main ideas in one line each
- **D, D′**: if all domains and level curves are bounded, every point is surrounded by infinitely many ovals (resp. arcs); stationarity turns "mean number of ovals around 0 = ∞" into E Σ|int γ| = ∞, hence ∫rν(r)dr = ∞ (resp. ∫λ(r)dr = ∞).
- **G**: lower the level from ℓ₀ to 0. By mass transport every point of an unbounded domain lies infinitely often in the smaller one of two merging bounded components of {F > v}; a merging saddle has four arms to distance d/2, d = the smaller diameter. Count as in D.
- **E**: homology classes of loops of {F_L > 0}, {F_L < 0} on a torus of side ≈ 4R; they differ for independent copies with probability ≥ 1/2 and change along cos θF₁+sin θF₂ only at four-arm saddles; coupling error R²·R^{1−β+o(1)} = o(R^{−2}).
- **F**: the essential (antipodally symmetric) nodal curve bounds a disc D(θ), D(−θ) = −D(θ). Without four-arm saddles of macroscopic size the closed-graph limit K(θ) of the discs D(θ) is acyclic for every θ ∈ S³, which contradicts Borsuk–Ulam (S³ → S²).
- **F.1**: a net of S³. **F.2**: even n: "one of {g > 0},{g < 0} is non-contractible in ℝP²" changes on the path from f to −f, so ≥ cn^{−2}. Odd n: F.1 with ε = n^{−2−δ/4}, at most K(δ) near-critical discs, and a deterministic lemma for the path f+tf′ with f′ ≥ 1 on these discs.

## Table of verdicts (updated as the work goes on)

| claim | verdict | level |
|---|---|---|
| D  | PROVED | 1 |
| D' | PROVED | 1 |
| G  | PROVED (also ∫rχ(r,ℓ₀)dr = ∞) | 1 |
| E  | PROVED | 1 |
| F  | PROVED (n₀ = 13, every radius ρ_*n with ρ_* < π/6) | 1 |
| F.1 | PROVED | 1 |
| F.2 | PROVED (even n: even ≥ cn^{−2} for all r < πn; odd n: n^{−6−δ}, c_δ = 1/(64⌈64/δ⌉)) | 1 |


---

## Claim D. PROVED (level 1)

**Conventions.** Let Z = {G = 0}. On an event of probability 1: G ∈ C², ∇G ≠ 0 on Z, all components of Z and of ℝ²∖Z are bounded. Then Z is a closed one-dimensional C² submanifold of ℝ²; every point of Z has a neighbourhood in which Z is one arc with G > 0 on one side and G < 0 on the other side. Hence only finitely many components of Z meet a bounded set, and every component, being compact, is a Jordan curve ("oval"). For an oval γ let int γ and ext γ be the two components of ℝ²∖γ, and let low(γ) be its lowest point (the leftmost one if there are several). The tangent of γ at low(γ) is horizontal, so G = ∂₁G = 0 at low(γ). Therefore
(D.1) ν(0) := E #{γ : low(γ) ∈ [0,1)²} ≤ E #{x ∈ [0,1)² : G(x) = ∂₁G(x) = 0} < ∞, and ν(r) = E #{γ : low(γ) ∈ [0,1)², diam γ ≥ r}.

**Step 1 (deterministic): every x ∈ ℝ²∖Z lies in int γ for infinitely many ovals γ.**

(a) *Every component D of ℝ²∖Z has an oval γ ⊂ ∂D with D ⊂ int γ.* D is bounded, so ∂D is compact, and ∂D ⊂ Z. If a component γ of Z meets ∂D, then γ ⊂ ∂D (along the connected curve γ the set of points near which one of the two local sides belongs to D is open and closed in γ). So ∂D is a union of finitely many ovals γ₁,…,γ_k. D is connected and disjoint from γ_i, so D ⊂ int γ_i or D ⊂ ext γ_i. Suppose D ⊂ ext γ_i for all i. Put E = D ∪ ⋃_i (γ_i ∪ int γ_i). E is compact. E is also open: this is clear at points of D and of int γ_i; near a point of γ_i one local side belongs to D (hence it is the side in ext γ_i) and the other side is in int γ_i. So E = ℝ², a contradiction, because E is bounded.

(b) Let x ∈ ℝ²∖Z, let D₁ be its component and γ₁ ⊂ ∂D₁ as in (a), x ∈ D₁ ⊂ int γ₁. Suppose ovals γ₁,…,γ_j with x ∈ int γ₁ and cl(int γ_i) ⊂ int γ_{i+1} are constructed. Let D_{j+1} be the component of ℝ²∖Z that is next to γ_j on the side ext γ_j, and choose γ_{j+1} ⊂ ∂D_{j+1} with D_{j+1} ⊂ int γ_{j+1} by (a). As D_{j+1} ⊂ ext γ_j, we have γ_{j+1} ≠ γ_j, so the two ovals are disjoint, and γ_j ⊂ cl D_{j+1} ⊂ int γ_{j+1} ∪ γ_{j+1} gives γ_j ⊂ int γ_{j+1}, hence cl(int γ_j) ⊂ int γ_{j+1}. So we get infinitely many different ovals around x. ∎

**Step 2 (counting).** Let N(x) be the number of ovals γ with x ∈ int γ. Z has area 0, so by Fubini and stationarity P(G(0) = 0) = 0, and by Step 1 N(0) = ∞ almost surely. Let Q = [0,1)². By stationarity and Tonelli
∞ = E N(0) = E ∫_Q N(x)dx = E Σ_γ |Q ∩ int γ| = Σ_{k∈ℤ²} E Σ_{γ: low(γ)∈Q+k} |Q ∩ int γ|
 = Σ_k E Σ_{γ: low(γ)∈Q} |(Q−k) ∩ int γ| = E Σ_{γ: low(γ)∈Q} |int γ|.
By the isodiametric inequality |int γ| ≤ (π/4)(diam γ)² (diam int γ = diam γ). So
∞ = E Σ_{low(γ)∈Q} (diam γ)² = E Σ_{low(γ)∈Q} ∫_0^{diam γ} 2r dr = 2∫_0^∞ rν(r)dr ≤ ν(0) + 2∫_1^∞ rν(r)dr.
As ν(0) < ∞, ∫_1^∞ rν(r)dr = ∞. ∎

**Consequence.** If ν(r) < r^{−2}(log r)^{−1−ε} for all r ≥ r₀ > 1, then ∫_{r₀}^∞ rν dr ≤ ∫_{r₀}^∞ dr/(r(log r)^{1+ε}) < ∞, and ∫_1^{r₀} rν dr ≤ ν(0)r₀² < ∞: contradiction. So ν(r) ≥ r^{−2}(log r)^{−1−ε} for arbitrarily large r.

*Measurability.* γ ↦ (component D of ℝ²∖Z next to γ inside γ) is a bijection between ovals and components of ℝ²∖Z (inverse: the oval of (a); it is unique, since D ⊂ int γ ∩ int γ', γ,γ' ⊂ ∂D disjoint would give γ ⊂ int γ' and γ' ⊂ int γ). A component is determined by the first point p of a fixed enumeration of ℚ² that it contains, x ∈ D(p) is decided by countably many events "G ≠ 0 on a polygonal path with rational vertices", int γ is D together with the bounded components of its complement, and low(γ), diam γ, |int γ| are functions of int γ. So all counts are measurable (after completion).
No Gaussianity was used.

---

## Claim D′. PROVED (level 1)

Let H = {x₂ ≥ 0}, ∂H = ℝ×{0}, Z = {F = 0}. Almost surely: ∇F ≠ 0 on Z, F|∂H has only simple zeros (paper nodal-domains-bounded, (R1)), and all components of H∖Z are bounded. Then Z∩H is a one-dimensional manifold with boundary Z∩∂H, it is transversal to ∂H, and its compact components are ovals in the interior of H and arcs with two end points on ∂H (which have no other points on ∂H). λ(r) counts the arcs Γ with end points a(Γ) < b(Γ), b−a ≥ r, at their left end point. λ(0) ≤ E#(Z∩([0,1)×{0})) < ∞ by Rice's formula.

For an arc Γ let U_Γ = int(Γ∪[a,b]) ∪ (a,b) and V_Γ = H∖(U_Γ∪Γ). Both are relatively open in H (at a point of (a,b) the lower half-plane is in the exterior of the Jordan curve Γ∪[a,b], so small upper half-discs are in its interior).

**Step 1. (a)** *Let D be a component of H∖Z that contains a point of ∂H. Then there is an arc Γ ⊂ cl D∖D with D ⊂ U_Γ.* cl D∖D ⊂ Z is compact, and with one point it contains the whole component of Z∩H (as in D, Step 1). So it is a union of finitely many ovals and arcs Γ₁,…,Γ_k. D is outside every oval, because it contains a point of ∂H. Suppose D ⊂ V_{Γ_i} for all arcs. Then D ∪ ⋃_{ovals}(Γ_i∪int Γ_i) ∪ ⋃_{arcs}(Γ_i∪U_{Γ_i}) is compact and relatively open in H (one local side of Γ_i belongs to D, the other one to int Γ_i or U_{Γ_i}), hence equal to H; contradiction.

**(b)** *Every x ∈ ∂H∖Z satisfies a(Γ) < x < b(Γ) for infinitely many arcs Γ.* Let D₁ ∋ x and Γ₁ as in (a). Given Γ_j with a_j < x < b_j let D_{j+1} be the component of H∖Z next to Γ_j in V_{Γ_j}. It contains the points a_j−s and b_j+s of ∂H for small s > 0. By (a) there is Γ_{j+1} with D_{j+1} ⊂ U_{Γ_{j+1}}, hence a_{j+1} < a_j < x < b_j < b_{j+1}. So the Γ_j are different. ∎

**Step 2.** Let M(t) be the number of arcs with a(Γ) < t < b(Γ). As P(F(0) = 0) = 0, M(0) = ∞ a.s. Translations along ∂H preserve H and the law of F, so
∞ = E M(0) = E∫_0^1 M(t)dt = Σ_{k∈ℤ} E Σ_{a(Γ)∈[k,k+1)} |[0,1]∩(a,b)| = E Σ_{a(Γ)∈[0,1)} (b(Γ)−a(Γ)) = ∫_0^∞ λ(r)dr ≤ λ(0) + ∫_1^∞ λ(r)dr.
Hence ∫_1^∞ λ(r)dr = ∞. ∎ (So λ(r) ≥ r^{−1}(log r)^{−1−ε} for arbitrarily large r. Only stationarity along ∂H, (R1), Rice's formula and the quoted boundedness were used.)

---

## Claim G. PROVED (level 1)

**Loop Lemma.** Let g be C³ near a closed disc B (or on a surface that contains a closed topological disc B), y ∈ int B a non-degenerate saddle, g(y) = v. If the two sectors of {g < v} at y are joined by a path in {g < v}∩B, then there is a Jordan curve J ⊂ ({g < v}∩B)∪{y} through y such that near y the two sectors of {g > v} lie on different sides of J. The same with < and > exchanged.
*Proof.* Take Morse coordinates (u,w) near y with g − v = u²−w²; the lower sectors contain the two halves of the w-axis. Join the ends of the given path inside the lower sectors to points p₁,p₂ of the two halves of the w-axis. This gives a path β from p₁ to p₂ in {g < v}∩B, and dist(β,y) > 0. Let N be so small a coordinate disc about y that N∩β = ∅, and let q₁,q₂ be the points of the w-axis on ∂N. The set β∪[p₁,q₁]∪[p₂,q₂] is a union of paths in {g < v}∩B, so it contains a simple arc from q₁ to q₂; it does not meet int N. Together with [q₁,y]∪[y,q₂] it is the curve J. Inside N it is the w-axis, and the two halves of N∖J are in different components of the complement of J, because y is a boundary point of both components. ∎

**Almost sure properties of F (random plane wave).** (G1) all critical points are non-degenerate, different critical points have different critical values, no rational number is a critical value; (G2) for ℓ ∈ ℚ∖{0} all components of {F = ℓ} are bounded; (G3) unbounded nodal domains have infinite area; (G4) the mean number C_s of critical points per unit area is finite (Kac–Rice).
(G1) is Bulinskaya's lemma in the form: a C¹ field X on a compact piece of ℝ^m with values in ℝ^k, k > m, whose one-point densities are bounded, has a.s. no zero (cover by η^{−m} cells; on {‖X‖_{C¹} ≤ M} a zero in a cell forces |X| ≤ C Mη at its centre, which has probability ≤ C(Mη)^k; sum and let η → 0). Use it for (∇F, det∇²F ) in the form X = (∇F(x), ∇²F(x)e), e ∈ S¹ (m = 3, k = 4; the law of (∇F,∇²F) is non-degenerate, since 1, cos 2θ, sin 2θ are linearly independent), for (F−ℓ,∇F) (m = 2, k = 3), and for (∇F(x),∇F(y),F(x)−F(y)) on compact parts of {x ≠ y} (m = 4, k = 5; (F(x),∇F(x),F(y),∇F(y)) is non-degenerate, paper Section 5.3).

**Step 0.** By assumption, by ergodicity and by F ~ −F, almost surely both {F > 0} and {F < 0} have unbounded components (paper, Section 3.4, Step 1).

**Step 1. For every ℓ > 0 all components of {F > ℓ} are bounded.** Let ℓ ∈ ℚ first. {F < ℓ} contains an unbounded component of {F < 0}. If {F > ℓ} had an unbounded component, then F−ℓ would have two different unbounded nodal domains, and by Lemma 3.3 of the paper (a deterministic lemma, applied to F−ℓ) {F = ℓ} would have an unbounded component, against (G2). For real ℓ use a rational ℓ′ ∈ (0,ℓ) and {F > ℓ} ⊂ {F > ℓ′}.

For 0 < ℓ < F(x) let C_ℓ(x) be the component of {F > ℓ} that contains x: a bounded open set that does not decrease if ℓ decreases.

**Step 2. Merging saddles.** A saddle y with v = F(y) > 0 is called merging if its two upper sectors belong to different components C¹(y) ≠ C²(y) of {F > v}. Put d(y) = min(diam C¹(y), diam C²(y)), a(y) = min(|C¹(y)|,|C²(y)|), and let L(y) be the union of those C^i(y) with |C^i(y)| = a(y). Then |L(y)| ≤ 2a(y) ≤ (π/2)d(y)².

*Lemma G1. A merging saddle y has four arms to distance r at its own level for all r < d(y)/2.* The upper sectors are not joined in {F > v} at all. Suppose the lower sectors are joined in {F < v}∩B(y,r). Take J from the Loop Lemma. C¹(y) and C²(y) do not meet J, are connected, and lie on different sides of J. So one of them lies in int J ⊂ B(y,r), and d(y) ≤ 2r. ∎

*Lemma G2. Let x,x′ be in the same component of {F > 0}, 0 < ℓ₁ ≤ min(F(x),F(x′)), and C_ℓ(x) ≠ C_ℓ(x′) for some ℓ ∈ (0,ℓ₁). Then there is a merging saddle y with v = F(y) ∈ (0,ℓ₁) and {C_v(x),C_v(x′)} = {C¹(y),C²(y)}.*
*Proof.* A = {ℓ ∈ (0,ℓ₁): C_ℓ(x) = C_ℓ(x′)} is non-empty (a path from x to x′ in {F > 0} has a positive minimum), contains with ℓ all smaller positive numbers, and is open (a path in {F > ℓ} has a minimum > ℓ). So A = (0,v) with 0 < v < ℓ₁ and C_v(x) ≠ C_v(x′). The sets cl C_ℓ(x), v/2 < ℓ < v, are compact, connected, decreasing, and contain x and x′. Their intersection is connected and contained in {F ≥ v}. So x and x′ are in one component K of {F ≥ v}, and K is compact by Step 1. K has no isolated points. Look at a point z ∈ K with F(z) = v. If z is not critical, or if z is a local minimum, then {F > v} is connected near z (a half-disc, a punctured disc). A local maximum would be an isolated point of {F ≥ v}, so z is not one. If z is a saddle, {F > v} has two sectors at z. By (G1) there is at most one critical point at the level v. If there were no merging saddle in K, then every z ∈ K would have a neighbourhood that meets only one component of {F > v}; the closures of the components of {F > v} in K would be disjoint and relatively open in K, so there would be only one, against C_v(x) ≠ C_v(x′). So there is exactly one merging saddle y in K, and by the same argument K = cl C¹(y) ∪ cl C²(y). ∎

**Step 3. Losses.** We say that x loses at y if y is a merging saddle with F(y) > 0 and x ∈ L(y) (then F(x) > F(y)).
*Lemma G3. Almost surely every point x of every unbounded component D of {F > 0} loses at infinitely many saddles y with 0 < F(y) < ℓ₀.*
*Proof.* Fix a rational ℓ₁ > 0, and for an unbounded component D of {F > 0} let S(D) be the set of all x ∈ D with F(x) > ℓ₁ that lose at no y with F(y) < ℓ₁. (i) If x,x′ ∈ S(D), then C_ℓ(x) = C_ℓ(x′) for all ℓ ∈ (0,ℓ₁): otherwise Lemma G2 gives y with F(y) < ℓ₁ at which x or x′ loses. So S(D) ⊂ C_{ℓ₁/2}(x) is bounded. (ii) With x also the open set C_{ℓ₁}(x) is contained in S(D), because C_v(x′) = C_v(x) for x′ ∈ C_{ℓ₁}(x), v < ℓ₁. So S(D) is open and |S(D)| < ∞. (iii) Mass transport: let m(x,z) = |S(D)|^{−1} if x lies in an unbounded component D of {F > 0} and z ∈ S(D), and m(x,z) = 0 otherwise. By stationarity E m(x,z) depends only on x−z, so
 E∫m(x,0)dx = E∫m(0,z)dz ≤ 1.
If 0 ∈ S(D), then ∫m(x,0)dx = |D|/|S(D)| = ∞ by (G3). So P(0 ∈ ⋃_D S(D)) = 0, by stationarity and Fubini ⋃_D S(D) has area 0 a.s., and as it is open, it is empty. This holds a.s. for all rational ℓ₁ > 0 simultaneously. So x ∈ D loses at saddles y with arbitrarily small F(y) > 0. ∎

**Step 4. Counting.** By Step 0 and stationarity 0 lies with positive probability in an unbounded component of {F > 0}. So N(x) := #{y merging: 0 < F(y) < ℓ₀, x ∈ L(y)} satisfies E N(0) = ∞. With Q = [0,1)² and stationarity (as in D, Step 2)
 ∞ = E∫_Q N(x)dx = E Σ_{y∈Q merging, 0<F(y)<ℓ₀} |L(y)| ≤ (π/2) E Σ_{…} d(y)² = (π/2)∫_0^∞ 2s E#{y ∈ Q merging, 0 < F(y) < ℓ₀, d(y) > s} ds ≤ π∫_0^∞ s χ(s/2,ℓ₀)ds = 4π∫_0^∞ rχ(r,ℓ₀)dr,
where Lemma G1 was used with r = s/2. As χ ≤ C_s < ∞, we get **∫_1^∞ rχ(r,ℓ₀)dr = ∞**. If χ(r,ℓ₀) < r^{−2}(log r)^{−1−ε} for all large r, this integral would be finite. So χ(r,ℓ₀) ≥ r^{−2}(log r)^{−1−ε} for arbitrarily large r. ∎

---

## Claim E. PROVED (level 1)

**Idea.** On a torus T_L of side L ≈ 4R the homology classes of loops in {F_L > 0} and {F_L < 0} form an invariant that differs with probability ≥ 1/2 for two independent copies. On the path cos θ F₁ + sin θ F₂ it can change only at a critical zero with four arms to every distance r < L/2. Kac–Rice gives the bound cL^{−2} for the torus. The coupling error between F and F_L is R^{1−β+o(1)} ≪ R^{−4} in C², and it changes the four-arm event only with probability ≤ R²·R^{1−β+o(1)} = o(R^{−2}); this is where β > 5 is used.

### E.1. Notation
κ = covariance of F. F has the spectral density |q̂|² (up to a constant), which is continuous (q ∈ L¹) and positive on an open set. ∂^αF = ∂^αq∗W for |α| ≤ 5 in L², and F ∈ C⁴ a.s. (Kolmogorov). The laws of −F, F(·+h), F∘ϱ (ϱ = rotation by 90°) are the law of F.
For L ≥ L₀ let T_L = ℝ²/Lℤ², q_L(x) = Σ_{k∈ℤ²} q(x+Lk), F_L = q_L∗W_L, W_L white noise on T_L. F_L is stationary, F_L ~ −F_L, and F_L ~ F_L∘ϱ because q_L∘ϱ = q_L. Its spectral measure has the atoms ω ∈ (2π/L)ℤ² with weights |q̂(ω)|²/L² (up to a constant).

**(E1) Non-degeneracy on T_L.** Let L₀ be so large that for L ≥ L₀ a ball on which q̂ ≠ 0 contains a grid {ω₁+(2π/L)(i,j): 0 ≤ i,j ≤ 3}. Then for x ≠ y in T_L and every unit vector e the vectors (F_L(x),∇F_L(x),F_L(y),∇F_L(y)) and (F_L(x),∇F_L(x),∇²F_L(x)e) are non-degenerate. Indeed, a linear relation for the first one gives P(i,j)+P′(i,j)u₁^iu₂^j = 0 on the grid, where deg P, deg P′ ≤ 1 and u_a = exp(2πi(y−x)_a/L), not both equal to 1. If u₁ ≠ 1, then 1, i, u₁^i, iu₁^i are linearly independent on four consecutive integers (they span the solutions of the recurrence with characteristic polynomial (X−1)²(X−u₁)²), so P = P′ = 0. For the second vector we get a polynomial of degree ≤ 2 that vanishes on a 3×3 grid, so it is 0; and ∇²F e is a non-degenerate function of ∇²F.
For F itself the same non-degeneracy (all x ≠ y in ℝ²) holds, because exponentials e^{i⟨x,ω⟩}, e^{i⟨y,ω⟩} are linearly independent over the polynomials on every open set.

### E.2. An invariant on the torus
Let g ∈ C²(T_L) have a regular zero set (∇g ≠ 0 on {g = 0}). Let 𝓛_±(g) ⊂ H₁(T_L;ℤ) = ℤ² be the set of the classes of all closed paths in {±g > 0}, together with 0, and t(g) = (𝓛₊(g),𝓛₋(g)). {g ≠ 0} has finitely many components, and for each of them the classes form a subgroup; so t has countably many values. Isotopies do not change t; so t is locally constant (C¹ topology) on the functions with regular zero set.

**Lemma E2.** (a) 𝓛₊(g) ≠ {0} or 𝓛₋(g) ≠ {0}. (b) Let φ(g) = −g∘ϱ^{−1}. Then t(φ(g)) = (ϱ𝓛₋(g),ϱ𝓛₊(g)) ≠ t(g).
*Proof.* (a) Suppose both are {0}. Every component U of {g ≠ 0} has a finite intrinsic diameter (regular boundary, compactness); let ℓ be the maximum. Let Ũ ⊂ ℝ² be a component of the preimage of U, x₀ ∈ U. If diam Ũ > 2ℓ+1, then Ũ contains two different lifts of x₀, and a path between them in Ũ gives a loop in U with class ≠ 0. So all components of {g̃ ≠ 0}, and hence all components of {g̃ = 0}, have diameter ≤ 2ℓ+1, where g̃ is the lift of g. By D, Step 1 (deterministic; if {g = 0} = ∅, (a) is trivial) a point x with g̃(x) ≠ 0 is surrounded by infinitely many ovals of {g̃ = 0}. All of them meet B(x,2ℓ+2), but only finitely many components meet a bounded set. Contradiction.
(b) {φ(g) > 0} = ϱ{g < 0}, which gives the formula. Suppose 𝓛₊(g) = ϱ𝓛₋(g). By (a) there is 0 ≠ v ∈ 𝓛₋(g) (if 𝓛₋ = {0}, then 𝓛₊ = {0}). So v ∈ 𝓛₋ and ϱv ∈ 𝓛₊ are classes of disjoint loops, but their intersection number is ±det(v,ϱv) = ±|v|² ≠ 0. Contradiction. ∎

**Lemma E3 (transition).** Let s ↦ g_s ∈ C³(T_L), |s| ≤ s₀, be C¹, and let g₀ have exactly one critical zero y; let y be non-degenerate and ∂_sg_s(y) ≠ 0 at s = 0. Suppose that y is an extremum, or that two of the four sectors of {g₀ ≠ 0} at y are joined by a path in {g₀ > 0}∩B or in {g₀ < 0}∩B, where B ∋ y is a closed disc in T_L (an embedded one). Then t(g_s) = t(g_{−s}) for small s > 0.
*Proof.* Outside a small disc N about y the zero set is regular and transversal to ∂N; so for small |s| the sets {g_s > 0}∖N, {g_s < 0}∖N are carried by a small isotopy that preserves N to those of g₀. In N (Morse lemma with parameters) g_s = c(s)±u²±w², c(0) = 0, c′(0) ≠ 0.
*Extremum:* one of {g_s > 0},{g_s < 0} gains or loses a small disc as a component and the other one loses or gains it as a hole. Loops can be moved off a small disc. So t does not change.
*Saddle:* for one sign of s the set {g_s < 0} is isotopic to {g₀ < 0}, and {g_s > 0} to {g₀ > 0} with a band through y that joins the two positive sectors; for the other sign the roles are exchanged. Assume that the negative sectors are joined by a path β in {g₀ < 0}∩B (the other case is symmetric). Adding the band to {g₀ < 0} adds to the fundamental group of one component U one generator, which is represented by a loop through the band and back along β in B; its class is 0. So 𝓛₋ does not change. By the Loop Lemma (Part G) there is a Jordan curve J ⊂ ({g₀ < 0}∩B)∪{y} that separates the two positive sectors. So one of the sectors belongs to a component V₁ of {g₀ > 0} that is contained in the disc of B bounded by J, and the other one to a component V₂ ≠ V₁. Loops in V₁ have class 0. Joining V₁ and V₂ by one band gives a set whose classes are those of V₂. So 𝓛₊ does not change. ∎

### E.3. Lower bound on the torus
Let h be F_L conditioned on F_L(0) = 0, ∇F_L(0) = 0, i.e. h = F_L minus its linear regression on (F_L(0),∇F_L(0)). Let 𝒜^T_r be the event that 0 is a non-degenerate saddle of h, the only critical zero of h on T_L, and that no two of the four sectors at 0 are joined in {h > 0}∩B(0,r) or in {h < 0}∩B(0,r).

**Proposition E4.** There is c₁ > 0 with E[|det∇²h(0)|1_{𝒜^T_r}] ≥ c₁L^{−2} for all L ≥ L₀ and 0 < r < L/2.
*Proof.* By Lemma E2(b), as φ(F_L) ~ F_L, for every value τ there is τ′ ≠ τ with P(t(F_L) = τ) = P(t(F_L) = τ′) (or P(t(F_L) = τ) = 0). So P(t(F_L) = τ) ≤ 1/2 for all τ, and for independent copies F₁,F₂ of F_L P(t(F₁) = t(F₂)) = Σ_τ P(t = τ)² ≤ 1/2.
Let F_θ = cos θ F₁ + sin θ F₂, G_θ = ∂_θF_θ, 0 ≤ θ ≤ π/2. For every θ, F_θ and G_θ are independent copies of F_L. Let Ψ(x,θ) = (F_θ(x),∇F_θ(x)) ∈ ℝ³. By (E1) and Bulinskaya's lemma (proof in Part G) almost surely: Ψ ≠ 0 for θ = 0, π/2 (2 parameters, 3 equations); there is no zero of Ψ with G_θ(x) = 0 (3 parameters, 4 equations) or with ∇²F_θ(x)e = 0, e ∈ S¹ (4 parameters, 5 equations); there are no θ and x ≠ y with Ψ(x,θ) = Ψ(y,θ) = 0 (5 parameters, 6 equations). At a zero of Ψ we have ∇F_θ = 0, so |det DΨ| = |G_θ(x)||det∇²F_θ(x)| ≠ 0. So Ψ has finitely many zeros, for every θ at most one, and Lemma E3 applies at each of them. If t(F₁) ≠ t(F₂), then t(F_θ) changes at some zero (y,θ), and by Lemma E3 the event 𝒜^T_r (centred at y) occurs for F_θ. So by the Kac–Rice formula with marks [Azaïs–Wschebor, Level Sets and Extrema of Random Processes and Fields, Theorems 6.2 and 6.4; extension to Borel marks by a monotone class argument]
 1/2 ≤ E#{(y,θ): Ψ(y,θ) = 0, 𝒜^T_r at y} = (π/2)L² p_L E|F_L(0)| E[|det∇²h(0)|1_{𝒜^T_r}],
where p_L is the density of (F_L(0),∇F_L(0)) at 0 and G_θ is independent of F_θ. As κ_L → κ near 0 with derivatives, p_L E|F_L(0)| is bounded for L ≥ L₀. ∎

### E.4. Stability of the four-arm event (deterministic)
Let w(x) = min(1,|x|), 0 < δ ≤ 1/100, R ≥ 1. Let f,h be C² on the disc B(0,R+2), f(0) = h(0) = 0, ∇f(0) = ∇h(0) = 0, and let |f−h|, |∇(f−h)| and the operator norm of ∇²(f−h) be ≤ δ. Then |f−h| ≤ δw², |∇(f−h)| ≤ δw. Suppose

(S) for all x ∈ B(0,R+2)∖{0}: |f(x)| ≤ 3δw(x)² implies |∇f(x)| ≥ 10√δ w(x).

**Lemma E5.** If 0 is a non-degenerate saddle of h and no two of its four sectors are joined in {±h > 0}∩B(0,R+1), then 0 is a non-degenerate saddle of f, it is the only critical zero of f in B(0,R), and no two of its four sectors are joined in {±f > 0}∩B(0,R).
*Proof.* The uniqueness follows from (S). If |h(x)| ≤ 2δw², then |f| ≤ 3δw², so |∇h(x)| ≥ 10√δw−δw ≥ 8√δw (x ≠ 0). (S′)
*At 0.* Let A_f,A_h be the Hessians at 0. If A_h had an eigenvalue λ with |λ| < 4δ and unit eigenvector e, then for small s > 0 |h(se)| < 2δs² and |∇h(se)| < 8√δs, against (S′). So the eigenvalues of A_h are λ₁ ≥ 4δ and −λ₂ ≤ −4δ. As |A_f−A_h| ≤ δ, A_f is indefinite and non-degenerate. The function h+δ|x|² has at 0 the Hessian A_h+2δ, which is non-degenerate and indefinite. So for small s the set Σ_s = {0 < |x| < s, h > −δ|x|²} has two components, and each of them contains exactly one of the two positive sectors of h. As {f > 0} ⊂ {h > −δw²}, the two positive sectors of f are in Σ_s near 0; they are opposite (their axes are ±e with A_f e·e > 0), so they are in different components of Σ_s.
*Flow.* Let ξ : ℝ → [0,1] be Lipschitz, ξ = 1 on [−1,1], ξ = 0 outside (−2,2), and let
 X = 2δw² ξ(h/(δw²)) ∇h/|∇h|² on B(0,R+2)∖{0}, X(0) = 0.
By (S′) |X| ≤ √δw/4, and X is locally Lipschitz off 0. Let φ_t be its flow. For x ∈ B(0,R)∖{0}, 0 ≤ t ≤ 1: |φ_t(x)−x| ≤ 1/4, and e^{−√δt/4} ≤ w(φ_t(x))/w(x) ≤ e^{√δt/4}. Let h(x) > −δw(x)² and u(t) = h(φ_t(x)); then u′ = 2δw(φ_t)²ξ(u/(δw(φ_t)²)) ≥ 0. As long as −δw(φ_t)² ≤ u ≤ 0 we have u′ ≥ 2δw(x)²e^{−√δ/2}, hence u(t) > δw(x)²(−1+2e^{−√δ/2}t), while −δw(φ_t)² ≤ −δw(x)²e^{−√δt/2} ≤ δw(x)²(−1+√δt/2). Since 2e^{−√δ/2} > √δ/2, u stays above −δw(φ_t)² until it becomes positive, and this happens before t = 1, because 2e^{−√δ/2} > 1. After that u > 0. So φ₁ maps {h > −δw²}∩B(0,R)∖{0} into {h > 0}∩B(0,R+1), and points near 0 stay in their component of Σ_s.
*Conclusion.* Let π be a path in {f > 0}∩B(0,R) that joins the two positive sectors of f; we may let it start and end very close to 0. Then h > −δw² on π, and φ₁∘π is a path in {h > 0}∩B(0,R+1) that joins the two positive sectors of h. This was excluded. For the negative sectors use −f,−h. ∎

### E.5. Probability that (S) fails
Let f be F conditioned on F(0) = 0, ∇F(0) = 0 (F minus its regression), A = ∇²f(0). π₄(R) = E[|det A|1_{A_R(f)}]/E|det A|, where A_R(f) is the four-arm event of the statement at 0.

**Lemma E6.** For z ≠ 0 the density of (f(z),∇f(z)) is ≤ C min(1,|z|)^{−5}.
*Proof.* Let V(z) = (F(0),∇F(0),F(z),∇F(z)). det Cov V(z) = det Cov(F(0),∇F(0))·det Cov(f(z),∇f(z)), so we need det Cov V(z) ≥ c min(1,|z|)^{10}. It is continuous and positive for z ≠ 0 and has a positive limit for |z| → ∞, because ∂^ακ(z) → 0 for |α| ≤ 2. For z = se, s → 0, use the coordinates (F(0),∇F(0),(∇F(z)−∇F(0))/s, 12s^{−3}(F(z)−F(0)−(s/2)e·(∇F(z)+∇F(0)))). By Taylor's formula in L² they converge, uniformly in e, to (F(0),∇F(0),∇²F(0)e,−∂_e³F(0)). This vector is non-degenerate: a+ib·ω−(c·ω)(e·ω)+id(e·ω)³ = 0 on an open set implies a = b = c = d = 0. The change of coordinates multiplies the determinant of the covariance by 144 s^{−10}. ∎

**Lemma E7.** Let η > 0 and δ = R^{−4−2η}. Then E[|det A|1{(S) fails for f}] = O(R^{−2−η/2}).
*Proof.* Let M = log R, τ = R^{−1−η}; R is large, C is a constant.
(0) Let 𝓔₁ = {all derivatives of f of order ≤ 3 are ≤ M on B(0,R+3)}. As f = F−a(x)F(0)−b(x)·∇F(0) with bounded smooth a,b, P(𝓔₁^c) ≤ R^{−100} for large R (Borell–TIS on unit discs), so E[|det A|1_{𝓔₁^c}] ≤ CR^{−50}. (Constants such as √2 in norms are absorbed by replacing M by CM.)
(1) A = (a,b;b,c) has a non-degenerate Gaussian law in ℝ³. Given a,b, {|ac−b²| < τ} confines c to an interval of length 2τ/|a|, so P(|det A| < τ) ≤ E min(1,Cτ/|a|) ≤ Cτ log(1/τ), and E[|det A|1{|det A| < τ}] ≤ Cτ²log(1/τ) = O(R^{−2−η}).
(2) *0 < |x| ≤ √δ.* On 𝓔₁∩{|det A| ≥ τ} (S) holds there: let x = |x|e, |f(x)| ≤ 3δ|x|². Then |e·Ae| ≤ 6δ+2M|x| ≤ 3M√δ. With e′ ⊥ e: |det A| ≤ |e·Ae||e′·Ae′|+|Ae|² ≤ 3M²√δ+|Ae|², so |Ae|² ≥ τ−3M²√δ ≥ τ/2, since √δ = R^{−2−η}. So |∇f(x)| ≥ |x|(|Ae|−M√δ) ≥ |x|√τ/2 ≥ 10√δ|x|.
(3) *√δ ≤ |x| ≤ 1.* Let s = 2^{−j}, s ≤ |x| ≤ 2s, √δ/2 ≤ s ≤ 1, and let x violate (S). Take a net of at most C/δ points z in the annulus with mesh √δs, |x−z| ≤ √δs. On 𝓔₁: |∇f(z)| ≤ 20√δs+M√δs ≤ 2M√δs and |f(z)| ≤ 12δs²+20δs²+Mδs² ≤ 2Mδs². Moreover |Az| ≤ |∇f(z)|+M|z|², so |A(z/|z|)| ≤ 2M√δ+2Ms ≤ 6Ms and |det A| ≤ 6M²s (Hadamard). By Lemma E6
 E[|det A|; 𝓔₁, violation in this annulus] ≤ (C/δ)·6M²s·Cs^{−5}·(2Mδs²)(2M√δs)² ≤ CM⁵δ.
There are O(M) values of s. Total: O(M⁶δ).
(4) *1 ≤ |x| ≤ R+2.* A net with mesh √δ has CR²/δ points z, and a violation at x with |x−z| ≤ √δ gives |f(z)| ≤ 2Mδ, |∇f(z)| ≤ 2M√δ on 𝓔₁. With Lemma E6 and |det A| ≤ 2M² we get the bound (CR²/δ)·M²·M³δ² = CM⁵R²δ = CM⁵R^{−2−2η}. ∎

### E.6. Coupling and conclusion
Let R be large, L = 4(R+3), Q_L = [−L/2,L/2)². Realize F_L by the restriction to Q_L of the white noise W that defines F: F_L(x) = ∫_{Q_L} q_L(x−u)dW(u), |x| ≤ R+3. For |α| ≤ 5 the difference D = F−F_L satisfies
 E|∂^αD(x)|² = ∫_{Q_L^c}|∂^αq(x−u)|²du + ∫_{Q_L}|Σ_{k≠0}∂^αq(x−u+Lk)|²du ≤ CL^{2−2β},
because |x−u| ≥ L/4 in the first integral and |x−u+Lk| ≥ L|k|_∞/4 in the second one. By the Sobolev embedding W^{2,2} ⊂ C⁰ on unit discs, applied to ∂^αD, |α| ≤ 3, and Gaussian moments, for every η > 0: sup_{B(0,R+2)}|∂^αD| ≤ L^{1−β+η} for |α| ≤ 3 with probability ≥ 1−O(R^{−100}). Also |∂^α(κ−κ_L)| ≤ CL^{1−β} on B(0,R+3), |α| ≤ 5 (Cauchy–Schwarz). So for the conditioned fields f = F−regression, h = F_L−regression: with η := (β−5)/4 > 0,
 |f−h|, |∇(f−h)|, |∇²(f−h)| ≤ L^{1−β+2η} ≤ R^{−4−2η} =: δ on B(0,R+2) with probability ≥ 1−O(R^{−100}); E|det∇²f(0)−det∇²h(0)| = O(R^{1−β}) = o(R^{−4}).
On the event that this holds and that (S) holds for f, Lemma E5 says: 𝒜^T_{R+1}(h) ⊂ A_R(f). As R+1 < L/2, Proposition E4 and Lemma E7 give
 E[|det A|1_{A_R(f)}] ≥ E[|det∇²h(0)|1_{𝒜^T_{R+1}(h)}] − E|det∇²f(0)−det∇²h(0)| − E[|det A|1{(S) fails}] − O(R^{−50}) ≥ c₁L^{−2} − O(R^{−2−η/2}) ≥ c₂R^{−2}
for R ≥ R₀. For 1 ≤ R ≤ R₀ use π₄(R) ≥ π₄(R₀) > 0. So π₄(R) ≥ cR^{−2} for all R ≥ 1. ∎

---

## Claim F. PROVED (level 1)

I prove a little more: **for every odd n ≥ 13 and every ρ_* < π/6 almost surely some g = Σθ_if_i, θ ∈ S³, has exactly one pair ±y of critical zeros and A_{ρ_*n}(y) holds.** (1/2 < π/6 = 0.5235…; if B(y,n/2) is meant with the chordal distance, its angular radius is 2 arcsin(1/4) = 0.505… < π/6, so this case is covered too.) Everything is scaled to the unit sphere S²; B(y,ρ) is the closed geodesic disc of radius ρ. Fix ρ_* < ρ₀ < π/6.

**Idea.** If no such g exists, then each regular g in the S³-family has a disc Ω_−(g) with Ω_−(−g) = −Ω_−(g), and it changes only by lumps in discs of radius ρ_* when g crosses the discriminant. In S³ at most 3 pairs of critical zeros occur simultaneously, and 6 discs of radius < π/6 cannot join a point to its antipode. This gives an odd set-valued map S³ → S² with closed graph and acyclic values, which contradicts the Borsuk–Ulam theorem.

### F-1. Jets of spherical harmonics at several points
For y ∈ S² let 𝒥_m(y) be the space of linear functionals on H_n that depend only on the m-jet at y.

**Lemma F1.** Let y₁,…,y_K ∈ S², y_i ≠ ±y_j for i ≠ j, m_i ≤ m, n ≥ m and n > K(m+K−2). Then dim 𝒥_{m_i}(y_i) = 2m_i+1, and the sum 𝒥_{m₁}(y₁)+…+𝒥_{m_K}(y_K) is direct. So the m_i-jets at the points y_i of a function in H_n can be prescribed independently in spaces of dimension 2m_i+1 (for m = 1: value and gradient; for m = 2: value, gradient and trace-free Hessian).
*Proof.* H_n⊗ℂ is spanned by the functions x ↦ (x·ζ)^n, ζ ∈ ℂ³, ζ·ζ = 0, and these ζ are ζ(s,t) = (s²−t², i(s²+t²), 2st). Put Q_y(s,t) = y·ζ(s,t) = (y₁+iy₂)s²+2y₃st−(y₁−iy₂)t². Its discriminant is 4|y|² = 4, and its two zeros s/t = (−y₃±1)/(y₁+iy₂) are the images of y and −y under a stereographic projection. So Q_y has two different zeros, and Q_y, Q_{y′} have no common zero if y′ ≠ ±y. A functional Λ ∈ 𝒥_m(y) gives Λ((·ζ(s,t))^n) = Q_y^{n−m}R with a form R of degree 2m in (s,t), and Λ = 0 iff R = 0. As the functions in H_n with a zero of order k at y, k ≤ m, have 2m+1 independent m-jets (cos kλ, sin kλ times P_n^k), dim 𝒥_m(y) = 2m+1.
Suppose Σ_i Q_i^{n−m_i}R_i = 0 with not all R_i = 0. Choose a minimal linearly dependent subset u₁,…,u_k, k ≥ 2, of the non-zero polynomials u_i = Q_i^{n−m_i}R_i; put t = 1 (after a rotation no zero is at t = 0). Any k−1 of them are linearly independent, so the Wronskian w of u₁,…,u_{k−1} is not 0, and up to a constant factor ≠ 0 it is also the Wronskian of any other k−1 of them. So w is divisible by Q_i^{n−m_i−(k−2)} for all i ≤ k, and 2k(n−m−k+2) ≤ deg w ≤ (k−1)2n. Hence n ≤ k(m+k−2) ≤ K(m+K−2), a contradiction. ∎

### F-2. Generic properties of the family
Let n ≥ 13 be odd, g_θ = Σθ_if_i for θ ∈ ℝ⁴, F(y) = (f₁(y),…,f₄(y)), so g_θ(y) = θ·F(y). g_θ(−x) = −g_θ(x), g_{−θ} = −g_θ, and g_{cθ} = cg_θ. Crit(θ) = {y : g_θ(y) = 0, ∇g_θ(y) = 0} = −Crit(θ).
If g ∈ H_n∖{0} has a zero of order m at y, then its leading Taylor polynomial in conformal coordinates w at y is harmonic, i.e. Re(cw^m), c ≠ 0. So near y the set {g = 0} consists of 2m arcs that leave y at equal angles, g has alternating signs in the 2m sectors between them, and ∇g ≠ 0 near y except at y. A critical zero is non-degenerate iff its order is 2, and then it is a saddle.

**Lemma F2.** Almost surely: (i) F(y) ≠ 0 for all y. (ii) For every θ ∈ S³ Crit(θ) is finite and consists of at most three pairs ±y; if one of its points has order ≥ 3, then Crit(θ) = {±y} and the order is 3. (iii) If Crit(θ) = {±y₁,…,±y_k} and all orders are 2, then F(y₁),…,F(y_k) are linearly independent; they are orthogonal to θ. (iv) Let 𝒟 = {θ ∈ S³: Crit(θ) ≠ ∅} and let 𝒟₂ be the set of all θ ∈ 𝒟 with more than one pair of critical zeros or with a critical zero of order 3. Then H³(𝒟) = 0 and H²(𝒟₂) = 0 (Hausdorff measures).
*Proof.* Consider maps from S³×(configurations of points that are different mod ±) which send (θ,y₁,…,y_K) to jets of g_θ at the y_i, as maps that depend on the parameter (f₁,…,f₄) ∈ H_n⁴. By Lemma F1 they are submersions already in the parameter: the variation f_i → f_i+θ_ih changes g_θ by h, and h ∈ H_n has arbitrary jets. So by the parametric transversality theorem (Sard) for almost all (f_i) — Lebesgue, hence Gaussian — 0 is a regular value of each of these countably many (local) maps. Dimensions: 1-jets at K points: 3+2K → 3K. So for K = 4 (11 → 12; n > 4·3) there are no zeros, for K = 3 they are isolated, for K = 2 they form a 1-dimensional and for K = 1 a 2-dimensional manifold. 2-jet at one point: 5 → 5, isolated, so finitely many; 3-jet: 5 → 7, none; 2-jet and 1-jet at two points: 7 → 8, none. (i) is S² → ℝ⁴. This proves (i), (ii) (critical zeros are isolated, so finite in number) and (iv), because smooth images of 1-manifolds have H² = 0. (iii) At a zero (θ,y₁,…,y_k) of the 1-jet map the derivative (θ′,v₁,…,v_k) ↦ (g_{θ′}(y_j), ∇g_{θ′}(y_j)+∇²g_θ(y_j)v_j)_j is onto; so θ′ ↦ (θ′·F(y_j))_j maps θ^⊥ onto ℝ^k. ∎

### F-3. The essential curve
**Lemma F3.** Let g ∈ H_n, n odd, have no critical zero. Exactly one component γ of Z(g) = {g = 0} satisfies γ = −γ. It is a Jordan curve; its two sides are Ω₊(g), Ω₋(g), where ±g > 0 on Ω_±(g) near γ, and Ω₋(g) = −Ω₊(g). So both have area 2π, and Ω₊(−g) = Ω₋(g) = −Ω₊(g).
*Proof.* Z(g) is a finite union of disjoint Jordan curves. Let 𝒯 be the graph whose vertices are the components of S²∖Z(g) and whose edges are the components of Z(g); it is a finite tree, and x ↦ −x acts on it. The centre of the tree (a vertex or an edge) is invariant. It is not a vertex V, because g has different signs on V and −V. So it is an edge γ = −γ. As g(−x) = −g(x), the antipodal map exchanges the sides of γ. Another invariant component γ′ would lie in one side of γ, and −γ′ in the other one. ∎

For regular θ ∈ S³∖𝒟 put D(θ) = cl Ω₊(g_θ) = Ω₊∪γ, a closed disc of area 2π. We have D(−θ) = −D(θ) = cl(S²∖D(θ)). Any two such discs meet: two disjoint closed sets of area 2π would cover S² (their complement is open of area 0), but S² is connected.

### F-4. Crossing the discriminant
**(H)** Assume from now on, for a contradiction, that for every θ ∈ 𝒟∖𝒟₂ with Crit(θ) = {±y} two of the four sectors of {g_θ ≠ 0} at y are joined by a path in {g_θ > 0}∩B(y,ρ_*) or in {g_θ < 0}∩B(y,ρ_*). (y is non-degenerate and −y ∉ B(y,ρ_*), so this is the negation of A_{ρ_*n}(y).)

**Lemma F4.** Let θ* ∈ 𝒟∖𝒟₂, Crit(θ*) = {±y}, g⁰ = g_{θ*}, and let g^s, |s| small, be a C¹ path in the family with ∂_sg^s(y) > 0 at s = 0. Then for small s > 0, up to small isotopies, D(g^{−s}) =: D⁻ and D(g^s) =: D⁺ are equal outside B(y,ρ_*)∪B(−y,ρ_*), and in B(y,ρ_*) one of the following holds, where b (band) is a small closed quadrilateral at y, and L (lump) is a closed disc in B(y,ρ_*), b∩L is a side of b:
 (0) D⁺ = D⁻; (I) D⁺ = D⁻∪b∪L, and (b∪L)∩D⁻ is the side of b opposite to L; (II) D⁺ = D⁻∪b∪L, and ∂(b∪L)∖D⁻ is the side of b opposite to L (without end points).
In B(−y,ρ_*) the same holds with −b, −L and with D^± replaced by D^∓. In particular D increases at y and decreases at −y.
*Proof.* Near y the zero set of g⁰ is a cross. For g^s, s > 0, the positive sectors at y are joined through the quadrilateral b, whose sides are the two arcs of {g^s = 0} and the two arcs of {g^{−s} = 0} near y; for g^{−s} the negative sectors are joined through b. Outside small discs about ±y the zero sets for −s, 0, s differ by small isotopies.
Let the sectors of the sign ε be joined in {εg⁰ > 0}∩B(y,ρ_*). By the Loop Lemma (Part G) there is a Jordan curve J ⊂ ({εg⁰ > 0}∩B(y,ρ_*))∪{y} that separates near y the two sectors S,S′ of the sign −ε. Let int J be the component of S²∖J in B(y,ρ_*), and let S be the sector on this side. The two half-branches of Z(g⁰) at y that bound S run into int J. Z(g⁰)∖{±y} is a one-dimensional manifold, and it does not meet J; −y ∉ int J. So each of these half-branches is part of an open arc in int J that returns to y, and it can only return along the other one. Hence they form a loop ℓ ⊂ int J∪{y}, a Jordan curve through y; let L⁰ ⊂ int J∪{y} be the closed disc bounded by ℓ. Near y L⁰ is the closed sector S.
Let e₁,e₂ be the half-branches that bound S′. *Case B:* the arc of Z(g⁰)∖{±y} that starts with e₁ returns to y. Then it returns along e₂, −y does not belong to the component of Z(g⁰) that contains y, and the symmetric component of Z(g⁰) (it exists and is unique as in Lemma F3, applied to g^s and passing to s → 0) does not meet ±y. So γ, and D, do not change: (0).
*Case A:* this arc ends at −y. The same holds for e₂. Call these arcs 𝔢₁,𝔢₂ (closed, from y to −y). −𝔢₁ ∈ {𝔢₁,𝔢₂}, and −𝔢₁ = 𝔢₁ is impossible, because a homeomorphism of an arc that exchanges its end points has a fixed point. So 𝔢 = 𝔢₁∪𝔢₂ is a symmetric Jordan curve, and Z(g⁰) has the component 𝔢∪ℓ∪(−ℓ). Let Ω be the side of 𝔢 that contains S′ near y. Near 𝔢 the sign of g⁰ in Ω is −ε. L⁰∩𝔢 = {y}, since −y ∉ L⁰, and L⁰∖{y} ⊂ S²∖cl Ω = −Ω; so −L⁰∖{−y} ⊂ Ω.
If εg^s(y) > 0, then the ε-sectors are joined at y, and (by oddness) −S,−S′ are separated at −y; ℓ and −ℓ become separate small curves, and the essential curve is 𝔢, smoothed at ±y; its side with the sign −ε is Ω (up to small changes at ±y). If εg^s(y) < 0, then S,S′ are joined at y and −S,−S′ at −y; the essential curve is 𝔢 with ℓ and −ℓ attached, and its side with the sign −ε is (Ω∪b∪L)∖(−b∪−L).
For ε = −1: Ω = Ω₊(g^{−s}) up to small changes, and D⁺ = D⁻∪b∪L in B(y,ρ_*), where L ∩ D⁻ = ∅: this is (I). For ε = +1: Ω = Ω₋(g^s), and Ω₋(g^{−s}) = Ω∪b∪L in B(y,ρ_*); so D⁺ = D⁻∪b∪L, where b∪L ⊂ cl Ω₋(g^{−s}), and the boundary of b∪L belongs to the essential curve of g^{−s} except for the side of b at S′: this is (II). The statement at −y follows from D(g) = −cl(S²∖D(g)). ∎

### F-5. A set-valued map with acyclic values
For θ ∈ S³ let K(θ) = ⋂_{η>0} cl ⋃{D(θ′): θ′ ∈ S³∖𝒟, |θ′−θ| < η}. As S³∖𝒟 is dense, K(θ) ≠ ∅. The set 𝒦 = {(θ,x): x ∈ K(θ)} is the closure of {(θ′,x): θ′ ∉ 𝒟, x ∈ D(θ′)}, so it is compact, and K(−θ) = −K(θ). K(θ) is connected: any two of the discs D(θ′) meet, so the sets cl⋃… are connected and compact, and they decrease.

**Lemma F5.** Under (H), S²∖K(θ₀) is non-empty and connected for every θ₀ ∈ S³.

*Proof.* Let g₀ = g_{θ₀}, Y = Crit(θ₀). If Y = ∅, then K(θ₀) = D(θ₀). Let Y ≠ ∅. Functions near g₀ are, up to positive factors, g_v = g₀+(v·F), v ∈ θ₀^⊥, |v| < η.

**(a) Local states.** Choose small disjoint closed discs N_z ∋ z, z ∈ Y, N_{−z} = −N_z, such that Z(g₀)∩N_z consists of 2m_z arcs (m_z ∈ {2,3} the order of z) from z to ∂N_z, transversal to ∂N_z, and such that the first Dirichlet eigenvalue of N_z is > n(n+1); so no nodal domain of a function of H_n lies in N_z. Let R = S²∖⋃int N_z. On R g₀ has no critical zeros. So for small v there are homeomorphisms ψ_v of R that commute with x ↦ −x, preserve every ∂N_z, map Z(g_v)∩R onto Z(g₀)∩R with the same signs on the faces (components of R∖Z(g₀)), and ψ_v → id for v → 0. For regular v (g_v without critical zeros) Z(g_v)∩N_z consists of m_z disjoint arcs with end points on ∂N_z. They define a non-crossing matching σ_z(v) of the 2m_z points of ∂N_z, the *state* at z; the state at −z is its antipodal image. Up to ψ_v and isotopies in the N_z, the sphere with the curves Z(g_v) and the signs is determined by the states. We use this identification; so D(v) := D(θ) consists of a union of closed faces in R and of parts of the N_z, and it depends only on the states. Let U = {v ∈ θ₀^⊥: |v| < η} be so small that the states of regular v ∈ U occur in every smaller ball, and that for every critical zero y of g_v, v ∈ U, we have y ∈ N_z and B(y,ρ_*) ⊂ B(z,ρ₀) for some z ∈ Y (also after the identification).
By Lemma F2(iv) and Sard's theorem two regular points of U can be joined in U by polygonal paths that cross 𝒟 only in 𝒟∖𝒟₂, finitely often and transversally, i.e. with ∂g(y) ≠ 0 at the critical zero y; this holds for almost all positions of the vertices. At each crossing Lemma F4 applies.

**(b) Clusters.** Let 𝔅 = ⋃_{z∈Y}B(z,ρ₀); its components are called clusters. *No cluster contains z and −z, z ∈ Y.* Otherwise there are different points z = a₀,a₁,…,a_l = −z of Y with d(a_i,a_{i+1}) ≤ 2ρ₀. If l ≤ 3, then π ≤ 6ρ₀ < π. If l ≥ 4, then a₁,a₂,a₃ belong to the at most two other pairs of Y, so a_i = −a_j with |i−j| ≤ 2 and π ≤ 4ρ₀. Contradiction. So −𝒬 is a cluster different from 𝒬.

**(c) Locality.** By (a) and Lemma F4, crossing at y ∈ N_z changes D only in B(z,ρ₀)∪B(−z,ρ₀). Hence: (c1) D(v)∖𝔅 is the same for all regular v ∈ U. (c2) *For a cluster 𝒬 the set D(v)∩𝒬 depends only on the states σ_z(v), z ∈ Y∩𝒬.* If g₀ has a zero of order 3, then Y = {±y} and the state at y determines all states. Otherwise Y = {±y₁,…,±y_k}, k ≤ 3; let c_i(v) be the critical value of g_v near y_i. dc_i(0) = F(y_i), so by Lemma F2(iii) (c₁,…,c_k) is a submersion near 0; we choose U (a suitable neighbourhood of 0 instead of a ball) such that the c_i are part of a coordinate system that maps U onto a cube. The states of v are the signs of the c_i(v), all combinations occur, and v can be changed so that exactly one c_i changes its sign while the others keep theirs. If v,v′ have the same states on 𝒬, then also on −𝒬, and we get from v to v′ by changing signs c_i with ±y_i ∉ 𝒬. This does not change D∩𝒬.

**(d) Independent states.** Let Σ_𝒬 be the set of the state vectors on Y∩𝒬 of regular v ∈ U. For s = (s_𝒬)_𝒬 ∈ ∏_𝒬 Σ_𝒬 let D_s be the closed set that equals D(v) outside 𝔅 (c1) and D(v^𝒬) in every cluster 𝒬, where v^𝒬 ∈ U has the states s_𝒬 on 𝒬 (c2). The s that come from one v are called admissible; for them D_s = D(v).
(d1) *D_s is a closed disc for every s.* (d2) *If s,s′ differ only in one cluster 𝒬 and s_𝒬,s′_𝒬 are the states before and after a crossing with ∂g(y) > 0 at a point y ∈ N_z, z ∈ 𝒬, then D_s ⊂ D_{s′}.*
In the situation of (d2) one of the cases (0),(I),(II) of Lemma F4 holds with D_s,D_{s′} in the place of D⁻,D⁺, because b∪L ⊂ B(z,ρ₀) ⊂ 𝒬. This gives (d2). Moreover D_s is a closed disc iff D_{s′} is one. (I): D_{s′} is D_s and a disjoint disc L joined by a band; conversely the side b∩D_s is a crosscut of D_{s′} and D_s is one of the two parts. (II): the side of b opposite to L is a crosscut of the open disc S²∖D_s; it divides it into two open discs, of which int(b∪L) is one; D_{s′} is the complement of the other one, so a closed disc. Conversely, b∪L is a closed disc in D_{s′} that meets ∂D_{s′} exactly in one side of b, so D_s = cl(D_{s′}∖(b∪L)) is a closed disc. (Schoenflies theorem.) Any two elements of Σ_𝒬 are connected by a chain of crossings (a). So we can start from an admissible s and change one cluster after the other, and (d1) follows.

**(e) The maximal state.** Let s⁺ be the state in which at every z ∈ Y each of the m_z arcs in N_z cuts off exactly one of the negative arcs of ∂N_z (all positive sectors at z are joined in N_z). *For every cluster 𝒬, s⁺_𝒬 ∈ Σ_𝒬, and s⁺_𝒬 can be reached from every element of Σ_𝒬 by crossings with positive speed at points y ∈ N_z, z ∈ 𝒬.*
If all orders are 2, the state at y_i is s⁺ iff c_i > 0, and at −y_i iff c_i < 0. By (b) all z ∈ Y∩𝒬 can be put into the state s⁺ simultaneously, by changing the wrong signs one after the other; each of these changes has positive speed at the point in 𝒬.
Let the order be 3, Y = {±y}, and let y denote the point of Y in 𝒬. Let τ = F(y)/|F(y)| ∈ θ₀^⊥, so g_τ := τ·F satisfies g_τ(y) > 0, and we may assume g_τ > 0 on N_y. Given an element of Σ_𝒬 take a regular v ∈ U with this state, very close to 0, and consider h_t = g_{v+tτ}, 0 ≤ t ≤ t₁ = C|v|. For almost all v near the given one the segment crosses 𝒟 only in 𝒟∖𝒟₂ and transversally; the crossings at y* ∈ N_y have the speed g_τ(y*) > 0. At a critical point x ∈ N_y of h_t we have |∇g₀(x)| = O(|v|+t) and |∇g₀(x)| ≥ c|x−y|², so |g₀(x)| ≤ C′|x−y|³ ≤ C″(|v|+t)^{3/2}. So for t = t₁, C large, |v| small, all critical values of h_{t₁} in N_y are positive. Take a small κ > 0 such that {g₀ ≤ −κ}∩N_y has three components, each at one negative arc of ∂N_y, and g₀|∂N_y has no critical values in [−κ,0]. For small v this holds for h_{t₁} too, and h_{t₁} has no critical values in [−κ,0] in N_y. So {h_{t₁} ≤ 0}∩N_y also has three components, i.e. the state at y is s⁺.

**(f) Conclusion.** Let D_max = D_{s⁺} and Ω_max = S²∖D_max. By (d1) Ω_max is an open disc, bounded by a Jordan curve that is a union of arcs of nodal curves and not contained in any N_z; so Ω_max∩R ≠ ∅. By (d2) and (e) D_s ⊂ D_max for all s, in particular D(v) ⊂ D_max for all regular v ∈ U; and D_max∩𝒬 = D(v^𝒬)∩𝒬 for a suitable regular v^𝒬 ∈ U. So D_max∩R = ⋃_{v∈U regular} D(v)∩R (finitely many different sets), and, since ψ_v → id and all states occur arbitrarily close to 0,
 (5.1) K(θ₀)∩R = D_max∩R, R∖K(θ₀) = Ω_max∩R.
*Ω_max∩R is path-connected.* Let P_z ⊂ N_z be the region of the state s⁺ that contains all positive arcs of ∂N_z. If P_z ⊄ D_max, then no arc of the state s⁺ in N_z belongs to ∂D_max (the positive side of ∂D_max is in D_max), so ∂D_max∩N_z = ∅ and N_z ⊂ Ω_max. If P_z ⊂ D_max, then the components of Ω_max∩N_z are regions that are cut off from N_z by one arc and touch ∂N_z in one negative arc. So a path in Ω_max between two points of R can be replaced by a path in Ω_max∩R: excursions into N_z are replaced by arcs of ∂N_z.
*S²∖K(θ₀) =: O is connected.* O∩R = Ω_max∩R is non-empty and path-connected. Let x ∈ O∩int N_z; we join x in O to a point of O∩R. As O is open, we may assume g₀(x) ≠ 0. If N_z ⊂ Ω_max, then ∂N_z∩D(v) = ∅ for all regular v ∈ U; D(v) is connected and not contained in N_z (area), so D(v)∩N_z = ∅ and N_z ⊂ O; we are done. Let P_z ⊂ D_max. Let p ⊂ ∂N_z be the arc of the sector of g₀ at z that contains x, and β the path in this sector from x to p. If p ⊂ D(v₁) for some regular v₁ ∈ U, then for the regular v → 0 with the states of v₁ the path β does not meet Z(g_v) ⊃ ∂D(v), so x ∈ D(v), and x ∈ K(θ₀), a contradiction. This happens always if g₀(x) > 0, since then p ⊂ ∂P_z ⊂ D_max and (5.1) holds. If p ⊄ D(v) for all regular v ∈ U (then p∩D(v) = ∅), β and a neighbourhood of β are disjoint from D(v) for v near 0, so β ⊂ O. ∎

### F-6. End of the proof
By F-5, for every θ the compact set K(θ) ⊂ S² is non-empty and connected, and S²∖K(θ) is non-empty and connected. By Alexander duality K(θ) has the Čech (= Alexander–Spanier) cohomology of a point with coefficients ℤ₂. The projection p: 𝒦 → S³ is closed and onto, and equivariant for the free involutions (θ,x) ↦ (−θ,−x) and θ ↦ −θ. So p̄: 𝒦/± → ℝP³ is a closed map whose fibres are homeomorphic to the sets K(θ). By the Vietoris–Begle mapping theorem [Spanier, Algebraic Topology, Theorem 6.9.15] p̄* is an isomorphism in ℤ₂-cohomology. Let w ∈ Ȟ¹(𝒦/±;ℤ₂) be the class of the double covering 𝒦 → 𝒦/±. Then w is the pull-back of the generator u ∈ H¹(ℝP³;ℤ₂), so w³ = p̄*(u³) ≠ 0. But (θ,x) ↦ x is an equivariant map 𝒦 → S², so w is also the pull-back of the generator of H¹(ℝP²;ℤ₂), and w³ = 0 because H³(ℝP²;ℤ₂) = 0. This contradiction shows that (H) is false for almost all (f₁,…,f₄): there is θ ∈ S³ with exactly one pair ±y of critical zeros, y non-degenerate, such that no two of the four sectors at y are joined in B(y,ρ_*) by a path in {g_θ > 0} or in {g_θ < 0}. As −y ∉ B(y,ρ_*), this is A_{ρ_*n}(y). With ρ_* ≥ 1/2 Claim F follows (n₀ = 13). ∎

---

## Claim F.1. PROVED (level 1)

Let S_n have radius n, ‖·‖_{C^k} the norm of C^k(S_n) with respect to the metric of S_n, and let 𝒢 ⊂ H_n be the set of all g ∈ H_n that have exactly one pair ±y of critical zeros and satisfy A_{n/2}(y). 𝒢 is invariant under g ↦ cg, c > 0.

**(N) Norms.** For every k there is C_k with P(‖f_n‖_{C^k} > C_k√log n·λ) ≤ n^{−10λ²} for λ ≥ 1, n ≥ 2. Indeed, by isotropy and ∫|∇^jf|² ≤ C_j∫f² for eigenfunctions with eigenvalue n(n+1)/n² ≤ 2 the variances of all derivatives of order j are ≤ C_j. By the Sobolev embedding on unit discs and Gaussian concentration the supremum over a unit disc has a Gaussian tail with constants that do not depend on n; S_n is covered by Cn² unit discs.

**Proof of F.1.** Let f₁,…,f₄ be independent copies of f_n, g_θ = Σθ_if_i, n ≥ 13 odd. By (N) there is C₁ with P(max_i‖f_i‖_{C²} ≤ C₁√log n) ≥ 1/2. Let 0 < ε ≤ 1, ϱ = ε/(4C₁√log n) ≤ 1, and let {θ¹,…,θ^J} ⊂ S³ be a ϱ-net with J ≤ C₂ϱ^{−3}. By Claim F almost surely g_θ ∈ 𝒢 for some θ ∈ S³. Choose j with |θ−θ^j| ≤ ϱ. If max_i‖f_i‖_{C²} ≤ C₁√log n, then
 ‖g_θ−g_{θ^j}‖_{C²} ≤ Σ_i|θ_i−θ^j_i|‖f_i‖_{C²} ≤ 2ϱC₁√log n < ε.
So 1/2 ≤ Σ_{j≤J} P(dist_{C²}(g_{θ^j},𝒢) < ε) = J·P(dist_{C²}(f_n,𝒢) < ε), because g_{θ^j} has the law of f_n. ({f: dist(f,𝒢) < ε} is open, hence measurable.) Therefore
 P(there is g ∈ 𝒢 with ‖g−f_n‖_{C²} < ε) ≥ 1/(2J) ≥ cϱ³ = c′ε³(log n)^{−3/2}. ∎

---

## Claim F.2. PROVED (level 1)

I prove: (even n) P^Palm(A_r(o)) ≥ cn^{−2} for all r < πn; (odd n) for δ ∈ (0,1] and n ≥ n(δ), P^Palm(A_r(o)) ≥ n^{−6−δ} for r ≤ c_δn, c_δ = 1/(64K), K = ⌈64/δ⌉. Both together give F.2. P^Palm(A) = E[|det∇²f_n(o)|1_A | f_n(o) = 0, ∇f_n(o) = 0]/E[|det∇²f_n(o)| | …].

**(KR)** Let f,f′ be independent copies of f_n, f_φ = cos φ f+sin φ f′. For every φ, ∂_φf_φ is an independent copy of f_φ. As in Proposition E4 (Kac–Rice with marks; the non-degeneracy that is needed is Lemma F1), for an interval Φ and an event A_r(y) attached to critical zeros y
 E#{(φ,y): φ ∈ Φ, y ∈ S_n critical zero of f_φ, A_r(y)} = |Φ|·4πn²·m_n·P^Palm(A_r(o)), c ≤ m_n ≤ C,
m_n = p_n(0) E|f_n(o)| E[|det∇²f_n(o)| | f_n(o) = 0,∇f_n(o) = 0], which converges to the value for the random plane wave.
By Lemma F1 and parametric transversality (as in Lemma F2), for almost all (f,f′) and n ≥ 13: every f_φ has at most one pair ±y of critical zeros, it is non-degenerate, ∂_φf_φ(y) ≠ 0 there, and this happens only for finitely many φ, not for prescribed ones.

### F.2-1. Even n
Let n be even, g ∈ H_n without critical zeros; g(−x) = g(x). *Exactly one of the sets {g > 0}, {g < 0} contains a path from some point x to −x.* Not both: such paths give two non-contractible closed curves in ℝP², which must intersect (mod 2 intersection number 1), but g, a function on ℝP², has different signs on them. At least one: the antipodal map acts on the finite tree 𝒯 of Lemma F3 and preserves signs. If it fixed an edge γ = −γ and exchanged its sides, the signs on the two sides would be equal. So it fixes a vertex V = −V, and V contains a path from x to −x. Put t(g) = ± accordingly. Then t(−g) = −t(g).
*If t(f_φ) changes at φ₀, and ±y are the critical zeros of f_{φ₀} =: g⁰, then no two of the four sectors at y are joined by a path in {g⁰ > 0} or in {g⁰ < 0}, so A_r(y) holds for all r < πn.* Let g^s, s near 0, be the family with increasing values at ±y. Up to isotopy {g^s > 0}, s > 0, is {g^{−s} > 0} with two bands at y and −y added. So t(g^{−s}) = −, t(g^s) = +. Suppose the positive sectors at y are joined by a path β in {g⁰ > 0}. In a path from x to −x in {g^s > 0} replace every passage through the band at ±y by ±β. This gives a path from x to −x in {g^{−s} > 0}, a contradiction. If the negative sectors are joined, use −g and a path from x to −x in {g^{−s} < 0} in the same way.
As f_π = −f_0, t(f_φ) changes in [0,π]. So the number in (KR) with Φ = [0,π] is a.s. ≥ 1, and P^Palm(A_r(o)) ≥ c n^{−2} for all r < πn. ∎

### F.2-2. Two lemmas on the law of f_n
**Lemma F6.** For K ∈ ℕ, κ > 0 there are c > 0, n₁ such that det Cov((f_n(z_i),∇f_n(z_i))_{i≤m}) ≥ c for n ≥ n₁, m ≤ K and all z_i ∈ S_n with d(z_i,±z_j) ≥ κ (i ≠ j).
*Proof.* Otherwise there are n → ∞ and configurations with determinants → 0. The covariance is P_n(cos(d/n)); |P_n(cos φ)| ≤ (2/(πn sin φ))^{1/2} (Bernstein), so by elliptic regularity it tends to 0, with derivatives, if d(x,y) and d(x,−y) tend to ∞. Replace some z_i by −z_i (this changes only signs) and pass to a subsequence such that the points form classes: distances within a class converge, distances mod ± between classes tend to ∞. Within a class the jets converge in law to the jets of the random plane wave F at different points x_i ∈ ℝ² (local limit with derivatives). So the limit of the covariance matrix is block diagonal with the blocks Cov((F(x_i),∇F(x_i))_i). These are non-degenerate: let Σ_i(a_i+ib_i·ω)e^{ix_i·ω} = 0 for ω = (cos ζ,sin ζ), ζ ∈ ℝ, hence for ζ ∈ ℂ. For ζ = ϑ+iT, T → ∞, |e^{ix_i·ω}| = exp((e^T/2)(e_ϑ·x_i)+o(1)) with a unit vector e_ϑ that rotates with ϑ. For almost all ϑ the numbers e_ϑ·x_i are different, so the coefficient of the largest one vanishes, a_i+ib_i·ω = 0 for large T, and a_i = 0, b_i = 0. Induction. ∎

**Lemma F7.** For K ∈ ℕ there are η ∈ (0,1/8), c_K > 0, n₁ such that for odd n ≥ n₁, m ≤ K and x_1,…,x_m ∈ S_n with d(x_i,−x_j) ≥ n for all i,j: P(f_n ≥ 1 on ⋃B(x_i,4η), ‖f_n‖_{C³} ≤ log n) ≥ c_K.
*Proof.* Let ‖·‖_ℋ be the Cameron–Martin norm on H_n; |u|,|∇u| ≤ C‖u‖_ℋ. By Lemma F6 for points z_a, at most K, with distances mod ± ≥ κ there is u ∈ H_n with u(z_a) = 3, ‖u‖_ℋ ≤ C(K,κ). Choose κ₀ = 1 > κ₁ > … > κ_K > 0 with Kκ_l·C·C(K,κ_{l−1}) ≤ 1/2, and then η with 4η·C·C(K,κ_{l−1}) ≤ 1/2 for all l ≤ K. The number of components of the graph on {x_i} with edges of length ≤ κ_l takes values in {1,…,K} for l = 0,…,K, so it is the same for κ_l and κ_{l−1} for some l ≥ 1. Take one point z_a in every component; then d(z_a,±z_b) ≥ κ_{l−1}, and every x_i has distance ≤ Kκ_l from some z_a. So the function u for the points z_a is ≥ 2 on all B(x_i,4η). Let 𝒜 = {|f_n| ≤ 1 on ⋃B(x_i,4η)}, a symmetric convex event. P(f_n ≥ 1 on ⋃B(x_i,4η)) ≥ P(f_n−u ∈ 𝒜) ≥ e^{−‖u‖²_ℋ/2}P(f_n ∈ 𝒜) (Cameron–Martin and symmetry). By the Gaussian correlation inequality [Royen 2014] P(f_n ∈ 𝒜) ≥ ∏_i P(|f_n(x_i)| ≤ 1/2)·P(sup_{B(x_i,1)}|∇f_n| ≤ 1/(8η)) ≥ c^K, if η is also so small that the last factor is ≥ 1/2. Finally P(‖f_n‖_{C³} > log n) ≤ n^{−10} by (N). ∎

### F.2-3. Odd n: parameters and near-critical discs
From now on n is odd and large, 0 < δ ≤ 1, ℓ = log n,
 K = ⌈64/δ⌉, η = η(K) from Lemma F7, W = n^{−2−δ/8}, ε = n^{−2−δ/4}, ε₁ = 2ε, ρ = n/(64K), ϖ = 16εℓ/√W.
For large n: 64εℓ ≤ W, ϖ ≤ n^{−1} ≤ η/8, √W ≤ η/8, ρ ≥ 8, 16Kη < n/16. (F.2.1)
For f ∈ H_n let X_W(f) = {x ∈ S_n: |f(x)| ≤ W, |∇f(x)| ≤ √W}.

**Lemma F8.** With probability ≥ 1−n^{−7} (n large): ‖f_n‖_{C³} ≤ ℓ, and X_W(f_n) ⊂ ⋃_{i≤m}(B(x_i,η)∪B(−x_i,η)) for some m ≤ K and points x_i ∈ X_W(f_n).
*Proof.* Let x_1,…,x_m be a maximal subset of X_W(f_n) with d(x_i,±x_j) ≥ η for i ≠ j. Then the inclusion holds. Suppose ‖f_n‖_{C³} ≤ ℓ and m ≥ K+1. Take a net 𝒩 ⊂ S_n with mesh √W, |𝒩| ≤ Cn²/W, and z_i ∈ 𝒩 with d(z_i,x_i) ≤ √W, i ≤ K+1. Then |∇f_n(z_i)| ≤ 2ℓ√W, |f_n(z_i)| ≤ 3ℓW, d(z_i,±z_j) ≥ η/2. By Lemma F6 the density of (f_n(z_i),∇f_n(z_i))_{i≤K+1} is ≤ C(K). So the probability is at most (Cn²/W)^{K+1}·C(K)(Cℓ³W²)^{K+1} = C′(n²Wℓ³)^{K+1} = C′(n^{−δ/8}ℓ³)^{K+1} ≤ n^{−7}/2, because (K+1)δ/8 > 8. ∎

### F.2-4. A deterministic lemma
**Lemma F9 (arms).** Let A_r(y) hold for g ∈ H_n. Then each of the four half-branches of Z(g) at y continues in Z(g) to an arc from y to ∂B(y,r). So each of the four sectors at y is joined to ∂B(y,r) by a path in B(y,r) on which g has the sign of the sector.
*Proof.* y is the only critical zero in B(y,r). If the arc that continues a half-branch e does not reach ∂B(y,r), it returns to y along another half-branch e′. Let S₁ and S₂ be the sectors of the signs + and − next to e. Close to this loop, on one side g > 0 and on the other side g < 0. So S₁ is joined in B(y,r) to the positive sector next to e′, and S₂ to the negative sector next to e′. The four half-branches are next to the four different pairs (positive sector, negative sector); as e′ ≠ e, at least one of the two sectors is a different one. This contradicts A_r(y). The second statement follows by running along the arc. ∎

**Lemma F10.** Let (F.2.1) hold, f,f′ ∈ H_n, ‖f‖_{C³},‖f′‖_{C³} ≤ ℓ, let g ∈ H_n, ‖g−f‖_{C²} ≤ ε, and let y be a critical zero of g with A_{n/2}(y). Let X_W(f) ⊂ ⋃_{i≤m}(B(x_i,η)∪B(−x_i,η)), m ≤ K, where the signs are chosen such that x_i ∈ B(y,n/2−1) if one of ±x_i is in this disc; let I = {i: x_i ∈ B(y,n/2−1)}. Let f′ ≥ 1 on B(x_i,4η) for all i ∈ I. Let h_t = f+tf′, and suppose that for every t ∈ [−ε₁,ε₁] h_t has at most one pair ±z of critical zeros, that they are non-degenerate with f′(z) ≠ 0, that this happens for finitely many t and not for t = ±ε₁. Then there are t ∈ (−ε₁,ε₁) and a critical zero z of h_t with A_ρ(z).

*Proof.* Suppose not. Then **(*)** for every critical zero z of an h_t two of the four sectors at z are joined by a path in {h_t > 0}∩B(z,ρ) or in {h_t < 0}∩B(z,ρ).

*Step 0.* Let 𝒳 be the set of all convex combinations of g and the h_t, |t| ≤ ε₁. For k ∈ 𝒳 ‖k−f‖_{C²} ≤ 2εℓ ≤ W/32. So
 (F.2.2) if x is in none of the discs B(±x_i,η), i ≤ m, and |k(x)| ≤ W/2, then |f(x)| ≤ W, so |∇f(x)| > √W and |∇k(x)| ≥ √W/2.
*Step 1.* The numbers d(x,y), x ∈ ⋃_iB(±x_i,ρ+4η), fill a set of measure ≤ 2K(2ρ+8η) < n/8. So there is s ∈ (n/8,n/4) such that the circle C_s = ∂B(y,s) meets none of these discs. Let I_s = {i: x_i ∈ B(y,s)} ⊂ I. Then B(x_i,ρ+4η) ⊂ B(y,s) for i ∈ I_s, and all other centres ±x_i have distance ≥ s+ρ+4η from y. So in B(y,s+4) only the discs B(x_i,4η), i ∈ I_s, play a role. Let 𝔘 = ⋃_{i∈I_s}B(x_i,ρ+2η). As |f(y)|,|∇f(y)| ≤ ε, y ∈ X_W(f), so y ∈ B(x_i,η) for some i ∈ I_s.
*Step 2 (two arms of g).* Let S₁,S₃ be the positive sectors of g at y. By Lemma F9 there are paths in {g > 0}∩B(y,s) from S₁ and from S₃ to points of C_s. If g < W/4 at such an end point, continue along ∇g/|∇g|² until g = W/4; by (F.2.2) the length is ≤ √W/2. So we get paths α₁,α₃ in {g > 0}∩B(y,s+√W) from S₁,S₃ to points p₁,p₃ at distance ≤ √W from C_s with g(p₁),g(p₃) ≥ W/4. Then
 (F.2.3) k(p₁),k(p₃) ≥ W/8 for all k ∈ 𝒳.
Let π be the path from p₁ along α₁ to y and along α₃ to p₃. g > 0 on π∖{y}.
*Step 3 (raising).* **(T)** *Let k₀,k₁ ∈ 𝒳 be such that k_τ = (1−τ)k₀+τk₁ ∈ 𝒳 and k₁−k₀ > 0 on B(x_i,4η), i ∈ I_s. Let P₀ ⊂ B(y,s+1) be a path from p₁ to p₃ with k₀ > 0 on P₀, except perhaps for zeros of k₀ in ⋃_{i∈I_s}B(x_i,2η). Then there is a path P₁ from p₁ to p₃ with k₁ > 0 on P₁ and P₁ ⊂ {x: d(x,P₀) ≤ ϖ}.*
Let q = k₁−k₀, |q| ≤ 4εℓ. Let χ be a Lipschitz function with values in [0,1], χ = 0 on ⋃_{I_s}B(x_i,2η) and outside B(y,s+3), χ = 1 on B(y,s+2)∖⋃_{I_s}B(x_i,3η); let λ: ℝ → [0,1] be Lipschitz, λ = 1 on [−1/16,1/16], λ = 0 outside [−1/8,1/8]. Let X_τ = χλ(k_τ/W)|q|∇k_τ/|∇k_τ|². On the support of X_τ (F.2.2) holds, so X_τ is Lipschitz and |X_τ| ≤ 8εℓ/√W ≤ ϖ. Let φ_τ be the flow, x ∈ P₀, u(τ) = k_τ(φ_τ(x)). Then u′ = (q+χλ(u/W)|q|)(φ_τ(x)). So u′ > 0 if φ_τ(x) ∈ B(x_i,4η), i ∈ I_s, and u′ ≥ 0 if φ_τ(x) is outside these discs and |u| ≤ W/16. Hence u cannot decrease to 0 from positive values. If k₀(x) = 0, then x ∈ B(x_i,2η), φ_τ(x) = x and u(τ) = τq(x) > 0. So k₁ > 0 on P₁ = φ₁(P₀). By (F.2.3) X_τ(p_j) = 0, so p₁,p₃ are fixed. This proves (T).
*Step 4.* Apply (T) to k₀ = g, k₁ = h_{ε₁}, P₀ = π: on B(x_i,4η), i ∈ I, h_{ε₁}−g = (f−g)+ε₁f′ ≥ −ε+2ε > 0, and y ∈ B(x_i,η). We get a path P⁺ from p₁ to p₃ in {h_{ε₁} > 0} with P⁺ ⊂ {d(·,π) ≤ ϖ}.
*Step 5 (lowering from h_{ε₁} to h_{−ε₁}).* Let r(t) = ϖ+(ε₁−t)·2ℓ/√W; so r(t) ≤ ϖ+8εℓ/√W ≤ 2ϖ. *Claim: for all t ∈ [−ε₁,ε₁] without critical zeros of h_t there is a path P_t from p₁ to p₃ in {h_t > 0} with P_t ⊂ {x: d(x,π∪𝔘) ≤ r(t)}.* (These sets lie in B(y,s+1).) For t = ε₁ take P⁺. Let t decrease.
(5a) *No critical t in [a,b], P_b given.* By compactness there is e ∈ (0,W/16) such that ∇h_t ≠ 0 on {|h_t| ≤ e} for t ∈ [a,b]. Let λ_e be Lipschitz, λ_e(u) = 1 for |u| ≤ e/2, 0 for |u| ≥ e, 0 ≤ λ_e ≤ 1, and move the points of P_b with the field λ_e(h_t)|f′|∇h_t/|∇h_t|² while t decreases from b to a. Along the motion d h_t/d(−t) = −f′+λ_e(h_t)|f′| ≥ 0 if |h_t| ≤ e/2; so h_t stays positive. p₁,p₃ are fixed by (F.2.3). Outside the discs B(±x_i,η) the speed is ≤ 2ℓ/√W by (F.2.2). The discs B(x_i,η), i ∈ I_s, lie in 𝔘. So d(·,π∪𝔘) grows along the motion at most with the speed 2ℓ/√W, and we get P_a.
(5b) *Passing a critical t*.* Let ±z be the critical zeros of h_{t*}. If z,−z ∉ {d(·,π∪𝔘) ≤ 2ϖ}, use the motion of (5a) outside small discs about ±z. Otherwise let z be in this set (then −z is not). z ∈ X_W(f), so z ∈ B(x_i,η) with i ∈ I_s, f′(z) ≥ 1, and B(z,ρ) ⊂ B(x_i,ρ+2η) ⊂ 𝔘. Moreover p₁,p₃ ∉ B(z,ρ), because C_s∩B(x_i,ρ+4η) = ∅ and √W < η. Let N be a small disc about z on which Z(h_{t*}) is a cross; for t near t* {h_t > 0}∩∂N consists of two arcs a₁,a₃, and for t > t* the two positive sectors are joined in N by a band. We show: for small σ > 0 the path P = P_{t*+σ} can be replaced by a path P′ ⊂ P∪B(z,ρ) from p₁ to p₃ in {h_{t*+σ} > 0} that avoids int N. Then the motion of (5a), applied outside a smaller disc N′ ⊂ int N on a time interval of length 2σ (σ small, depending on N and N′ only), leads to P_{t*−σ}. Passages of P through N that begin and end on the same arc a_i are replaced by parts of a_i. The others are treated by (*):
– If the positive sectors at z are joined by β in {h_{t*} > 0}∩B(z,ρ), we may assume that β joins a₁ to a₃ outside int N, and h_t > 0 on β for t near t*. Replace each passage from a₁ to a₃ (or back) by β and parts of a₁,a₃.
– If the negative sectors are joined in {h_{t*} < 0}∩B(z,ρ), the Loop Lemma gives a Jordan curve J ⊂ ({h_{t*} < 0}∩B(z,ρ))∪{z} that separates the two positive sectors at z. For t near t* h_t < 0 on J∖N. Let int J be the side of J in B(z,ρ), and let a₃ be the arc on this side. Outside N the path P does not meet J, and p₁,p₃ are not in int J. So after a passage from a₁ to a₃ the path must return through N from a₃ to a₁. Replace the part of P between the entrance on a₁ and the exit on a₁ by a part of a₁. After finitely many replacements we have P′.
As B(z,ρ) ⊂ 𝔘, the bound for d(·,π∪𝔘) is not affected. There are finitely many critical t, so the claim follows.
*Step 6.* Apply (T) to k₀ = h_{−ε₁}, k₁ = g and P₀ = P_{−ε₁} ⊂ B(y,s+1): on B(x_i,4η), i ∈ I, g−h_{−ε₁} = (g−f)+ε₁f′ ≥ −ε+2ε > 0. We get a path P* from p₁ to p₃ in {g > 0}∩B(y,s+2). Together with α₁ and α₃ it joins S₁ to S₃ in {g > 0}∩B(y,n/2). This contradicts A_{n/2}(y). ∎

### F.2-5. End of the proof for odd n
Let f,f′ be independent copies of f_n. Let 𝓔₁ be the event dist_{C²}(f,𝒢) < ε, and 𝓔₂ the event of Lemma F8 for f. By F.1 and Lemma F8
 P(𝓔₁∩𝓔₂) ≥ cε³ℓ^{−3/2}−n^{−7} ≥ (c/2)ε³ℓ^{−3/2}, since ε³ = n^{−6−3δ/4} and δ ≤ 1.
Fix f ∈ 𝓔₁∩𝓔₂. There are g ∈ 𝒢 with ‖g−f‖_{C²} ≤ ε, a critical zero y of g with A_{n/2}(y), and points x_i as in Lemma F8; choose the signs as in Lemma F10. For i,j ∈ I: d(x_i,−x_j) = πn−d(x_i,x_j) ≥ πn−(n−2) ≥ n. By Lemma F7 with probability ≥ c_K (given f) f′ ≥ 1 on ⋃_{i∈I}B(x_i,4η) and ‖f′‖_{C³} ≤ ℓ. For almost all (f,f′) the genericity assumptions of Lemma F10 hold (see (KR), with t = tan φ, h_t = (1+t²)^{1/2}f_φ). So by Lemma F10 and Fubini
 P(there are |t| < ε₁ and a critical zero z of h_t with A_ρ(z)) ≥ c_K·(c/2)ε³ℓ^{−3/2}.
By (KR) with Φ = (−arctan ε₁, arctan ε₁) this probability is ≤ Cn²ε₁·P^Palm(A_ρ(o)) = 2Cn²ε·P^Palm(A_ρ(o)). Hence
 P^Palm(A_ρ(o)) ≥ c(δ)ε²n^{−2}ℓ^{−3/2} = c(δ)n^{−6−δ/2}(log n)^{−3/2} ≥ n^{−6−δ} for n ≥ n(δ), ρ = n/(64K).
As A_ρ(o) ⊂ A_r(o) for r ≤ ρ, the claim follows with c_δ = 1/(64⌈64/δ⌉) (for δ > 1 use δ = 1). ∎

**Remark (exponent).** Only P(𝓔₁) ≥ cε³(log n)^{−3/2} at ε = n^{−2−o(1)} enters. For even n the exponent is 2 (F.2-1).

---

## Order of the constants
E: q, β → L₀, c₁ (torus) → η = (β−5)/4 → δ = R^{−4−2η}, L = 4(R+3), τ = R^{−1−η} → R₀ → c. 
F: ρ_* < ρ₀ < π/6, n ≥ 13 → generic (f₁,…,f₄) → θ₀ → discs N_z → neighbourhood U → κ, |v|, t₁. 
F.1: C₁ (norms) → ϱ = ε/(4C₁√log n) → net. 
F.2: δ → K = ⌈64/δ⌉ → κ₁ > … > κ_K → η → c_K, n₁ → W = n^{−2−δ/8}, ε = n^{−2−δ/4}, ε₁ = 2ε, ρ = n/(64K) → n(δ).

## Results from the literature that are used
Paper nodal-domains-bounded: (R1), (R3), (R4), Lemma 3.3, Section 3.4 Step 1, Section 5.3 (non-degeneracy of (F(x),∇F(x),F(y),∇F(y)) for the random plane wave). Bulinskaya's lemma (proof included); Rice and Kac–Rice formulas with marks (Azaïs–Wschebor 2009, Theorems 6.2, 6.4); Jordan–Schoenflies theorem; parametric transversality theorem (Sard); Alexander duality; Vietoris–Begle mapping theorem (Spanier, Theorem 6.9.15); Bernstein's inequality for Legendre polynomials and the local limit of spherical harmonics; Cameron–Martin; Borell–TIS; Gaussian correlation inequality (Royen 2014), only in Lemma F7.

## Points that decide the validity (for an auditor)
1. F, (d1): the sets D_s for combinations of states that no odd function realizes are still closed discs; this needs that lumps stay in B(z,ρ₀) and that no cluster of discs contains z and −z (ρ₀ < π/6, at most 3 pairs).
2. F.2, Lemma F10: f′ must be positive on all near-critical discs in B(y,n/2); for mixed signs of f′ the lemma would be false (a positive loop through two saddles can be opened at one saddle after it was closed at the other one).
3. E, Lemma E7(3): the density |z|^{−5} at short distance is compensated by the weight |det A| ≲ |z| and by the thresholds δ|z|², √δ|z|.

## A discrete sanity check of Lemma F5 (not used in any proof)
Code: EX/n091_R2_DEFG_blind_code/ftest.py. Random odd ±1 colourings of an antipodally symmetric triangulated sphere (642 vertices) are the discrete analogue of the signs of odd functions; flipping the colours of a pair of antipodal vertices is the analogue of a crossing. For three pairs of vertices I computed the discs D for all 8 states and kept the triples for which each of the 12 flips changes D only within angular distance 0.52 of the flipped pair (analogue of (H)). Lemma F5 predicts that the union K of the 8 discs is connected with connected non-empty complement. Four runs: 53,069 triples with this property, 45,767 of them with 8 different discs, no violation. Control run without the locality condition: 5 violations in 4,800 triples (there K is the whole sphere). So the locality condition is really needed, and the lemma passes the test.

Finished: 2026-12-30 09:52 PST
