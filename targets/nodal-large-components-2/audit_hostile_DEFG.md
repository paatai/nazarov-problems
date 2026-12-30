Curated by Paata Ivanisvili

# N091, second round: hostile audit of Parts D, E, F, G

Wednesday 30 December 2026 (Pacific time; started 09:02). STATE: complete.

Audited files (md5 checked at the start, all three agree with the task):
- n091_R2_DE_audit_version.md, c8efdc1035e64a44d325b76c0fed43bb
- n091_R2_F_audit_version.md, a57c6bafb1495d5501184acec81fbe54
- n091_R2_G_audit_version.md, b0260053d1731b5c68f850c7b321a8d2

Used for definitions and as input only: n091_R2_ABC_audit_version.md (9fbd7221be1b1054586a8c72ef82f5e0), its errata file, paper/nodal-domains-bounded ([NDB]), paper/nodal-four-arms-projective ("the paper"). No other report on this target was read.

## 0. Verdicts

| claim | verdict |
|---|---|
| Theorem D | VALID |
| Corollary D.1 (conditional) | VALID (one step of the sphere case written out in Section 1) |
| Theorem D′ | VALID |
| Theorem E | VALID |
| Theorem F | VALID, for all odd n ≥ 11 |
| Corollary F.1 | VALID |
| Corollary F.2 | VALID WITH FIXES (three cosmetic ones, Section 3.2), given Proposition B.8(a) of the first file |
| Theorem G, Corollary G.1 | VALID; (b) seems to hold unconditionally (Section 4.2, my addition, unchecked) |

No fatal error was found. The points that decide the validity, with my own derivations: nesting and transport (D-2, D-4); trichotomy, change of state, error budget (E (a)–(c)); homotopy types, small flips, four critical zeros (F (a)–(c)); jets on discs of radius ~n (3.2); four arms from the size of both components and injectivity (G-5, G-6).

**Issues**
1. *To be fixed (credit), D.* The idea is in L. Russo, A note on percolation, Z. Wahrsch. verw. Gebiete 43 (1978) 39–48, Proposition 1 and the remark after it: for a translation invariant measure on ℤ² without infinite clusters of either type the mean cluster size is infinite, because each site is surrounded by infinitely many finite clusters; no positive association is used. Text to add: "For lattices this is due to Russo. His statement, applied to the domain of 0, would give only ∫r³ν(r)dr = ∞, that is the exponent −4; counting all nodal lines around 0 instead gives −2."
2. *Cosmetic, D.1.* Marking on the sphere: text in Section 1. State that R is fixed while n → ∞.
3. *Cosmetic, F.* Give n₀: n ≥ 11 (n ≥ 10 in (G1)). The distance n/2 can be any ρn with cos ρ > 5/6, ρ < 0.585.
4. *Cosmetic, F.2.* Radius N instead of n; a/4 instead of a/2; Lemma B.1 for discs of radius n/2. Texts in Section 3.2.
5. *Cosmetic, G.* Boundedness of the components of {F > ℓ}, ℓ > 0, is literally the first statement of Theorem 1.3 of Muirhead–Rivera–Vanneuville; the detour over level lines can be dropped.
6. *To be fixed (credit), G.* Cite Häggström–Peres–Schonmann for the transport argument in (i) (Section 6).

## 1. Theorem D, Corollary D.1, Theorem D′

| step | what I checked | result |
|---|---|---|
| D-1 | {G = 0} is a closed C² curve system, locally finite, because 0 is a regular value; P(G(0) = 0) = E area({G = 0}∩Q) = 0 by Fubini and stationarity | ok |
| D-2 | nesting: ∂w₀ is a finite union of whole components of {G = 0}; the boundary of the unbounded component of the complement of the closure of w₀ is one Jordan curve Γ₀; w₁ lies on the other side, Γ₁ ≠ Γ₀, Γ₀ ⊂ int Γ₁. The induction needs only that w₀, w₁, … are bounded | ok |
| D-3 | D(R) ↑ E[∞] = ∞ (monotone convergence; no integrability is needed) | ok |
| D-4 | mass transport m(z,w) = m(0,w−z); left side ∫_Q E#{Γ: x ∈ int Γ, diam Γ ≤ R}dx = D(R); right side ≤ (π/4)E Σ_{p(Γ)∈Q}(diam Γ)²1{diam Γ ≤ R} ≤ (π/2)∫₀^R rν(r)dr | ok |
| D-5 | ν(0) < ∞ is used only for ∫₀¹rν(r)dr ≤ ν(0)/2 | ok |
| D-6 | consequence for arbitrarily large r (proof by contradiction) | ok |

*Ergodicity* is not used in D, not even full stationarity: invariance under ℤ² is enough if D(R) is replaced by its mean over Q. *Measurability*: all numbers are countable sums over components through rational points; nothing to add.
*The condition on the points with G = ∂₁G = 0.* For Gaussian C² fields the statement in the text is correct. The only degenerate points are those with G = ∂₁G = ∂₁₁G = 0 (∂₂G ≠ 0 there, since 0 is a regular value). ∂₁₁G is only continuous, so Bulinskaya's lemma does not apply literally; but on a square of side h about such a point |G|,|∂₁G| ≤ Ch and |∂₁₁G| ≤ ω(h), which has probability ≤ Ch²ω(h) for a given square, and there are h^{−2} squares. So they do not occur, and Kac–Rice gives the finite mean.

*D.1, sphere.* "Fatou and the invariance under rotations" hides one step, because the lowest point is defined in a chart. Complete version: for a component Γ let Γ¹ be its 1-neighbourhood. Then N_R(f_n) ≥ Σ{1: R ≤ diam Γ ≤ 2K} = ∫_{S_n}Σ{1_{Γ¹}(x)/|Γ¹|: R ≤ diam Γ ≤ 2K}dx, so E N_R(f_n) ≥ 4πn²·E Σ{1/|Γ¹|: o ∈ Γ¹, R ≤ diam Γ ≤ 2K}. Under the local coupling the liminf of the last mean is, by Fatou, at least the same mean for F with R′ ≤ diam Γ ≤ K, which is E#{Γ: p(Γ) ∈ Q, R′ ≤ diam Γ ≤ K} by mass transport in the plane. (cosmetic)
*Scope of D.1.* It is a statement for fixed R and n → ∞. It says nothing for R = n^{1−α}; this should be said where it is quoted.

*D′.* Checked: by [NDB], Theorem 1(b), with a ray in the complement of H, all pieces are bounded; the reflected zero set {F(x₁,|x₂|) = 0} is a topological 1-manifold, the domain of 0 in the doubled picture is symmetric and bounded, its outer boundary is a symmetric Jordan curve about 0 ∈ ∂H and therefore the double of an arc with exactly two end points a < 0 < b. So the nesting argument is the one of D-2. Transport of length on ∂H: E#{arcs: a < 0 < b, b−a ≤ R} = E Σ_{a∈[0,1)}(b−a)1{b−a ≤ R} ≤ ∫₀^Rλ(r)dr, λ(0) < ∞ by Rice. Stationarity along ∂H is enough. ok. The remark λ(r) ≤ Cr^{−c} follows from [NDB], Theorem 3(a), with Cauchy–Schwarz. ok

**Verdict on D, D.1, D′: VALID** (one cosmetic completion for the sphere).

## 2. Theorem E

| step | what I checked | result |
|---|---|---|
| E-1 trichotomy | own proof, see (a). Agrees with Rivera, Lemma 4.2, read at the source (arXiv:1905.13317, p. 14–15) | ok |
| E-2 Lemma E.1 | first vector: a polynomial of degree ≤ 3 that vanishes on a 6×6 block of the lattice is 0. Second vector: a_i = −P = Q·const·z₁^i, i = 0,…,5, is killed by (S−1)² and (S−z₁)²; these are coprime, the Bezout identity has degree ≤ 3 and gives a₀ = a₁ = a₂ = 0, and a is affine; so P = Q = 0 | ok |
| E-3 generic path | (t,x) has 3 parameters, a degenerate zero or ∂_tf_t = 0 is a fourth equation, two critical zeros are 6 equations for 5 parameters; exhaustion by compact sets off the diagonal | ok |
| E-4 Lemma E.2 | see (b) | ok |
| E-5 probability ½ | every state has probability ≤ ½: P(+) = P(−); P(c) = P(ρc) with c ≠ ±ρc because ρc ⟂ c. So Σ_σP(σ)² ≤ max_σP(σ) ≤ ½ and P(s(f) ≠ s(f′)) ≥ ½ | ok |
| E-6 Kac–Rice | the Jacobian at a zero of (t,x) ↦ (f_t,∇f_t)(x) is ∂_tf_t(x)·det∇²f_t(x); ∂_tf_t is a copy of f independent of the whole function f_t, so the factor (2/π)^{1/2}σ_L splits off; the mark A_r(x) is a Borel function of f_t (monotone class) | ok |
| E-7 coupling | variance of the derivatives of F−f in the square of side L/2 about 0: part of the noise outside the period square ≤ ∫ of (∂q)² over distances ≥ L/4, that is ≤ CL^{2−2β}; periodic part ≤ L²·(CL^{−β})² | ok |
| E-8 isotopy | speed ≤ ε₀/(3ε₀) off B(0,d₀); in B(0,d₀) at most (5λε₀/2s)·abs(y), which is much smaller than abs(y), because h_u−h_0 vanishes to second order at 0. So 0 is fixed and sectors go to sectors | ok |
| E-9 error terms | see (c) | ok |
| E-10 small R | A_r is decreasing in r, so π₄^F(R) ≥ π₄^F(R₀) > 0 | ok |

(a) *Trichotomy.* If some zero curve γ is not null-homotopic, it is simple, so its class c is primitive; parallel curves on its two sides give c ∈ H⁺∩H⁻. Loops in {g>0} and {g<0} are disjoint, so H⁺ and H⁻ are orthogonal for the intersection form, and both lie in c^⊥ = ℤc. If all zero curves bound discs, the maximal discs are disjoint, the complement is connected and carries all of H₁, and everything else lies in discs. In all cases H⁺ alone, and H⁻ alone, determines the state. This is what Lemma E.2 needs.
(b) *A change of state needs four arms.* Passing a saddle attaches one 1-handle (a bridge) to {f>0}. If the positive sectors are already joined by a path in the disc B(x,r), r < L/2, H⁺ gets at most the class of a loop in this embedded disc, that is 0; so H⁺, hence the state, is unchanged. If the negative sectors are joined, read the passage in the other direction for {f<0} and use H⁻. So a change excludes both. No positive association is used.
(c) *Budget.* With ε₀ = L^{−4−3θ}, s = L^{−1−θ/2}, d₀ ~ sλ^{−2}: failure of (E.1): L^{−5}; D < s: Cs² = CL^{−2−θ} (the law of ∇²f(0) given f(0) = 0 is non-degenerate in ℝ³, and the volume of {|ac−b²| < s} in the unit ball is O(s)); a second near-critical zero at distance ≥ 1: L²(λ/ε₀)²·ε₀³·λ² = λ⁴L²ε₀ = λ⁴L^{−2−3θ}; at distance d ∈ [d₀,1]: Σ_d(λd/ε₀)²·ε₀³d^{−5}·λ²d ≤ λ^Cε₀d₀^{−2} = λ^CL^{−2−2θ}. The density Cd^{−5} is right: f̂(y)−½⟨∇f̂(y),y⟩ = −T(y,y,y)/12+O(d⁴) (I recomputed 1/6−1/4), so the covariance has determinant ≍ d⁶·d⁴. All terms are o(L^{−2}). This is exactly where β > 5 enters: the coupling error L^{1−β} must be smaller than L^{−4−3θ}.
*Order of the constants:* q (β,C₀) → θ → L₀, R₀ → c. c depends on q.

*Attacks that failed.* Without the rotation one class c could have probability near 1; the proof uses the rotation exactly there. The torus is invariant under ρ, and q_L∘ρ = q_L. A field made of slowly modulated waves in the directions ±e₁, ±e₂ (domains of vertical or horizontal stripes) satisfies the hypotheses; for L below the modulation length the states ±e₁, ±e₂ carry almost all the mass, each at most ½, and the statement survives.

**Verdict on E: VALID**, no fix needed. Remarks 2 and 5 of E.4 are marked as sketches by the author; I agree with that status.

## 3. Theorem F, Corollaries F.1, F.2

### 3.1 Theorem F

| step | what I checked | result |
|---|---|---|
| F-1 odd line | the dual graph is a finite tree; the involution has no fixed vertex; two inverted edges would force a fixed vertex between them; so exactly one inverted edge. For every curve −γ = γ the sides are exchanged (otherwise Brouwer gives a fixed point of x ↦ −x on a closed disc). Side Δ: g > 0 near γ*; γ*(−g) = γ*(g), Δ(−g) = −Δ(g) | ok |
| F-2 Lemma F.1 | own proof by stabilizers, see (a) | ok |
| F-3 Lemma F.2 | see (b) | ok |
| F-4 (G1) | see (c); n ≥ 10 is enough | ok |
| F-5 (G2), (G3) | countably many vertices and edges; (s,y) has 3 parameters against 4 equations, (s,y,y′) 5 against 6; (G3) by compactness of S³ | ok |
| F-6 three balls | the set {(θ,y): y critical zero of g_θ} is compact, so near θ₀ all critical zeros are close to those of g_{θ₀}: at most 3 pairs; Lebesgue number gives m | ok |
| F-7 the point p_σ | 6(1−cos 0.52) = 0.793 < 0.8, area(Δ_v) = 2πn², and area{abs(g_v) ≤ c₁} ≤ n²/100: p_σ exists. It keeps the side Δ along all edges of σ, also those that do not contain v, because σ is connected through its edges and g_θ(p_σ) ≠ 0 on σ | ok |
| F-8 filling | ∂t lies in 𝒥_p∩𝒥_{p′}, p′ ≠ −p since Δ_v∩(−Δ_v) = ∅; π₀, π₁ of 𝒥_{p,p′} and π₂ of 𝒥_p vanish; values on −t, −σ by symmetry with p_{−σ} = −p_σ | ok |
| F-9 contradiction | S² → 𝒥 is an equivariant weak equivalence, both involutions are free, so ℝP² → 𝒥/± is a weak equivalence and w³ = 0, but it pulls back to the cube of the generator on ℝP³ | ok |

(a) *Homotopy types.* G = orientation preserving diffeomorphisms of S_n commuting with −1 ≅ Diff(ℝP²) ≃ SO(3); all actions below have local sections (isotopy extension). G_p := stabilizer of p. From G_p → G → S² we get G_p ≃ SO(2) (rotations about p); from G_{p,p′} → G_p → S_n∖{±p} ≃ S¹, where rotations about p move p′ once around, G_{p,p′} ≃ point. Let St be the stabilizer of a hemisphere Δ; St ≃ SO(2) by Smale's theorem for the disc. The evaluations St → Δ ≃ point and St_p → Δ∖{p} ≃ S¹ give St_p ≃ SO(2) and St_{p,p′} ≃ point. Hence 𝒥 = G/St ≃ S², 𝒥_p = G_p/St_p ≃ point, 𝒥_{p,p′} = G_{p,p′}/St_{p,p′} ≃ point (transitivity: classification of discs with one or two marked points in ℝP²). This agrees with Lemma F.1. A second check of (a): by Grayson's theorem the curve shortening flow moves every curve with −γ = γ to a great circle, equivariantly.
(b) *Lemma F.2.* Let ϑ be the Jordan curve through y in {g₀>0}∪{y} ⊂ B(y,n/2), E its inner disc. For g⁺ the curve ϑ (moved off y over the bridge) is in {g⁺>0}, so no zero curve crosses it. The odd line is not inside, because E∪U₀ contains no antipodal pair; so γ* ≠ ±c₁, and c₂ ≠ −c₁, because c₂ comes to U₀ and −c₁ does not. If γ* ≠ c₂, it survives the flip, is still symmetric, and is the odd line by uniqueness. If γ* = c₂ = −c₂, the new odd line is c₂#c₁#(−c₁), which differs from c₂ only in E∪U₀ and −(E∪U₀); these discs are disjoint (centres at distance πn > n). Inside the disc one embedded arc is replaced by another one with the same ends; the space of such arcs is connected. The side Δ is carried along, because a part of γ* outside both discs is not changed. If the negative sectors are joined, use −g. ok
(c) *(G1).* Parametrize the conic a·a = 0 by binary quadratic forms; q_i = a·y_i has two different roots (discriminant 4 abs(y_i)²), and q_i, q_j have a common root only for y_i = ±y_j, because an isotropic vector orthogonal to two independent real vectors would be a multiple of the real vector y_i×y_j. A minimal relation among u_i = q_i^{n−1}Q_i, i ≤ m ≤ 4, gives a Wronskian W ≠ 0 of m−1 of them, divisible by ∏_{i≤m}q_i^{n−m+1}: 2m(n−m+1) ≤ deg W ≤ (m−1)(2n−m+2), that is 2n ≤ (m−1)(m+2) ≤ 18. So there is no relation for n ≥ 10, and Theorem F and F.1 hold for all odd n ≥ 11.

**Verdict on F: VALID.**

### 3.2 Corollaries F.1 and F.2

**F.1.** The law of g_θ is that of f_n for every fixed θ; a net of S³ of mesh ε/(2C(log n)^{1/2}) has ≤ C(log n)^{3/2}ε^{−3} points; ‖g_θ−g_{θ*}‖_{C²} ≤ 2|θ−θ*|max‖f_i‖_{C²}. So ½ ≤ |𝒩|·P(dist ≤ ε). The power (log n)^{−3/2} is right (3 = dim S³, sup of f_n and its derivatives on S_n of order (log n)^{1/2}); for even n the same with dim S¹ = 1. **VALID** (all odd n ≥ 11).

**F.2.** *Bookkeeping.* a = n^{−2−5δ}; P(dist(f_n,𝒮) ≤ a/4) ≥ ca³(log n)^{−3/2} = n^{−6−15δ−o(1)}; union over ≤ Cn² points q; P(q harmful) ≤ C a π₄^{(n)}(ηρ′)+O(n^{−25}). Division by Cn²a gives π₄^{(n)}(ηρ′) ≥ c a²n^{−2}(log n)^{−3/2} ≥ n^{−6−11δ}. ok. Even n: 2/((n−1)(n+2)) by the paper.
*Input B.8(a).* I read B.0–B.2, B.4 and the proof of B.8(a) with R = n, R₁ = n/20, ρ′ = n/400 = R₁/20. The size of R₁ enters only in R₁²b₊ ≤ n^{−4δ} (Lemma B.2) and in B(x,ρ′+1) ⊂ D; B.3 and B.5 are not used; n ≥ R² occurs only in Lemma B.1. Lemma B.6 (annulus without discs B_j, glueing of χ and θ_s, monotone passage from E⁻ to E⁺) and the step to B.8(a) (Kac–Rice in (y,s), counting of structures) are correct as I read them. The lemma on arms of the paper (Section 7), used in B.6, is correct. The full audit of Section B is not mine; F.2 stands or falls with B.8(a).
*Uniform Bernstein inequality in Lemma B.1 (plane).* The detour over exterior products is not needed: f(z;c,y) = Σc_{jα}(iω)^αe^{iω·y_j}, ω = (cos z,sin z), is analytic in (z;c,y) with c in the unit sphere and y in a compact set, and for such families the ratio of the sup norms over two nested sets is bounded uniformly in the parameters, also near parameters where f vanishes identically (ideal of the Taylor coefficients; Roytwarf–Yomdin). Test with 120 digits, three points at mutual distances from 1 down to 10^{−15}: the largest coefficient |α_k| of a unit vector is about 0.2, 5·10^{−5} to 3·10^{−4}, ≤ 1.2·10^{−8}, ≤ 7·10^{−14}, ≤ 10^{−19} for k = 10, 15, 20, 25, 30, uniformly in the distance.
*Lemma B.1 on large discs (new part), own proof.* Mutual distances in a disc of radius n/2 are ≤ n < πn/2. Let φ be a unit vector of the span of a group of diameter ≤ qD_i about a, φ = Σα_kY_k. Its coefficients in the generators are ≤ n^{1/4} (Gram matrix of the group ≥ n^{−1/2}), Y_k and J_kt_k differ near a by O((1+k)³/n)(CD_i)^k/k!, so |α_k| ≤ C(D_i,q)e^{−c|k|} as in the plane. Bound of the modes: u = (sin θ)^{1/2}R_k solves u″+Qu = 0 with Q increasing on (0,π/2], so u²+u′²/Q decreases (Sonin); with |R_k| ≤ 1 at sin θ = 2k/n this gives |R_k(r)| ≤ C(1+k)^{1/2}r^{−1/2} for 1 ≤ r ≤ πn/2 (k = 0: Bernstein's inequality; 2k > n: trivial, because |R_k| ≤ 1 and r ≤ πk). Hence |∂^αφ(x)| ≤ C(D_i,q)d(x,a)^{−1/2}. For a unit vector ψ = Σβ_kY_k^{(b)} of another group, ⟨φ,Y_k^{(b)}⟩ is a mean of φ over ∂B(b,r_k), r_k ~ k+1, divided by R_k(r_k) ≥ c(1+k)^{−1/2}; for k ≤ D_{i+1}/4 it is ≤ C(1+k)C(D_i,q)D_{i+1}^{−1/2}, for larger k use |β_k| ≤ Ce^{−ck}. Sum: C(D_i,q)D_{i+1}^{−1/2} ≤ 1/(2q). ok. *Numerical check* (two groups of two points, n = 61, 121, 241, distances d ≤ n/2): maximal scalar product ≈ 4.7·d^{−1/2}, independent of n.

*Fixes (all cosmetic):*
1. S_n must have the radius N = (n(n+1))^{1/2} as in B.5; for the radius n the covariances in a group differ from those of F by O(1/n), not O(n^{−2}). (Or keep n and require r^{C_q} ≥ n^{−1/2}.)
2. dist_{C²}(f_n,𝒮) ≤ a/2 gives only |χ−f|+|∇(χ−f)| ≤ (1+2^{1/2})a/2 > b₋ = a. Replace a/2 by a/4.
3. Lemma B.2(b) speaks of B(o,10R₁), now a disc of radius n/2. State Lemma B.1 for discs of radius n/2 (the proof above gives this), or B.2(b) for B(o,5R₁), which is all that B.8(a) needs.

**Verdict on F.2: VALID WITH FIXES (cosmetic), given Proposition B.8(a).** *Consequence worth stating:* together with Theorem B(i) (π₄^{(n)}(R) ≥ c_δR^{−5−δ} for R ≤ n^{2/5−δ}) one gets π₄^{(n)}(r) ≥ c r^{−C} for all n and all 1 ≤ r ≤ cn, also for odd n, with C = 15+δ.

*Attempt to falsify Theorem F.* In a 4-dimensional V every y carries, up to the sign, exactly one g_y ∈ V with a critical zero at y. I computed the radius J(y) at which two sectors of g_y are joined (program in the code folder). Random V: the share of y with J(y) ≥ ½ (radian) is 0.99, 0.65, 0.39, 0.25 for n = 11, 21, 41, 61. A local search over V that tries to make this share 0 (n = 21, 12000 steps, coarse grid of 400 points y) brought the coarse estimate from 0.67 to 0.40, but this was over-fitting: on a fine grid (200000 points) the final V has the share 0.61. So there is no contradiction, but the experiment tests only typical V; the proof does not depend on it.

## 4. Theorem G, Corollary G.1

### 4.1 The audited text

| step | what I checked | result |
|---|---|---|
| G-1 | bounded components of {F > ℓ}, ℓ > 0: this is directly the first statement of Theorem 1.3 of Muirhead–Rivera–Vanneuville (read at the source, version 3; assumptions D₄-symmetry, C³, non-degeneracy, κ → 0; the plane wave is their Example 1.4). The detour over level lines is correct but not needed | ok |
| G-2 | different critical values, Morse: 5 equations for 4 parameters | ok |
| G-3 winners for ever | if w, w′ ⊂ U are different at level ℓ, they are joined in {F > v₀/2}; at the level where they become joined, the two merging components are exactly the one with w and the one with w′ (one saddle per level); one of them loses. So at most one winner per U. Transport: each x ∈ U sends 1 to the cell of the lowest point of that w: sent ≤ 1, received ∞ with positive probability | ok |
| G-4 first defeat | for v₀ > 0 the component of w in {F > v₀} is bounded, so it has finitely many mergers above v₀; so there is a largest level v of defeat | ok |
| G-5 four arms | the loser contains w, so its area is ≥ A, the winner has a larger area; both have diameter ≥ d, a set in the closed disc B(y,d/3) has diameter ≤ 2d/3; so both leave the disc. Positive sectors: different components. Negative sectors joined in the disc would enclose one component | ok |
| G-6 injectivity | y(w) = y(w′) means that both lie in the loser at y; they merged before at a level in (v,ℓ), and one lost there, against the choice of v | ok |
| G-7 | (G.1) by transport w → y(w); (iii): for ℓ ↓ 0 the components increase to the component of {F > 0}, area ∞; ∫_{A₁}^∞n_ℓ ≥ p/4; the choice of A is right; r² = 4A/(9π) changes only constants, absorbed by ε/2 → ε | ok |

*Input "an unbounded nodal domain has infinite area"* ([NDB] 1.1, quoted from Alexander). Short proof, so that nothing depends on the quotation: if a domain U is unbounded with finite area, mark the unit cell in which U has the largest area (finitely many maxima; take the first one in a translation invariant order) and let every cell that meets U send the mass 1 to it. The mean mass sent is at most the mean number of nodal domains that meet a unit cell, which is finite; the mass received is infinite. So there is no such U.

*Ergodicity* is used only for "positive probability implies almost surely" and in the quoted theorem. **Verdict on G and G.1: VALID**, no fix needed.

### 4.2 Addition: alternative (b) of Corollary G.1 seems to hold unconditionally
*Found during this audit. It is NOT part of the audited text, nobody has checked it, and it needs an independent check before it is used.*

**Proposition G\*.** Let F be the random plane wave, ℓ₀ > 0. (i) For every A there is C = C(A,ℓ₀) with χ(r/3,ℓ₀) ≥ ½ν(r)−Cr^{−A} for all r ≥ 1. (ii) ∫₁^∞rχ(r,ℓ₀)dr = ∞; so for every ε > 0 χ(r,ℓ₀) ≥ r^{−2}(log r)^{−1−ε} for arbitrarily large r, whether or not the nodal domains are bounded.

*Step 1. For u > 0 the probability q_u(r) that {F > u} crosses {r ≤ |x| ≤ 2r} is O(r^{−A}) for every A.* (Known: C r^{−1/2}(log r)^{2+δ} for the one-arm event, Muirhead 2023, Example 3.9.) Let |x₁−x₂| ≥ Kr/3 and let F₁ be the part of F carried by the angular modes |k| ≤ 6r about x₁, F₂ = F−F₁; F₁, F₂ are independent. In B(x₁,2r) Var F₂ ≤ e^{−cr}. In B(x₂,2r) Var F₁ = Σ_{|k|≤6r}J_k(ϱ)² ≤ C/K, because |J_k(ϱ)| ≤ Cϱ^{−1/2} for |k| ≤ ϱ/2 (computed: 3.8/K to 4.5/K for r = 5, 20, 80). Both solve the Helmholtz equation, so sup norms have Gaussian tails. For increasing events A_i that depend on F in B(x_i,2r), therefore,
 P(F ∈ A₁∩A₂) ≤ P(F+2ε ∈ A₁)P(F+2ε ∈ A₂)+Cr²exp(−cε²K).
A crossing at scale Kr contains crossings at scale r about two points at distance ≥ Kr/3, with CK² choices: q_u(Kr) ≤ CK²(q_{u−2ε}(r)²+r²exp(−cε²K)). Start at a large r₀ with q_{u/2}(r₀) ≤ C exp(−c(log r₀)^{1/2}) (Muirhead–Rivera–Vanneuville, Theorem 1.7). Put x_j = log r_j, K_j = x_j⁴, r_{j+1} = K_jr_j, ε_j = x_j^{−5/4}; Σ2ε_j ≤ u/2 for large r₀, and ε_j²K_j = x_j^{3/2}. So q^{(j+1)} ≤ Cx_j⁸((q^{(j)})²+e^{2x_j}exp(−cx_j^{3/2})). As x₀⁸q^{(0)} is small, q^{(j)} decreases at least like exp(−c(3/2)^jx₀^{1/2}) until it is ≤ exp(−c′x_j^{3/2}), and this bound persists; j ≥ c(x_j−x₀)/log x_j. For r_j ≤ r ≤ r_{j+1}: q_u(r) ≤ C(r/r_j)q_u(r_j). So q_u(r) ≤ C_u exp(−c_u(log r)^{3/2}).
*Step 2.* Let β(r) be the density of bounded components of {F < ℓ₀} of diameter ≥ r. The outer boundary is a component of {F = ℓ₀} ⊂ {F > ℓ₀/2} of the same diameter. By Step 1 and the second moment of the length (Cauchy–Schwarz) β(r) ≤ C_Ar^{−A}.
*Step 3.* (Idea: while ℓ increases, a merger of two components of diameter ≥ r lowers the number of such components by one, and nothing else lowers it.) Let w be a bounded component of {F < 0} of diameter ≥ r and C_ℓ(w) ⊃ w the component of {F < ℓ}, 0 < ℓ ≤ ℓ₀. When two components merge at a saddle, the loser is the one of smaller diameter (unbounded = ∞). For all ℓ > 0 {F < ℓ} has exactly one unbounded component (existence: Muirhead–Rivera–Vanneuville, Theorem 1.3, second statement, for rational ℓ and by monotonicity for all; two would be separated by an unbounded component of {F ≥ ℓ} ⊂ {F > ℓ/2}). For small ℓ C_ℓ(w) is a collar of w. If C_ℓ(w) becomes unbounded, then at that level v* it is itself still bounded and merges at a saddle with an unbounded component, so it loses. Hence either w has a first defeat at a level in (0,ℓ₀), at a saddle y(w), or C_{ℓ₀}(w) is bounded. As in G-5, G-6: both components at y(w) have diameter ≥ r, so y(w) has four arms to distance r/3 at its own level; w ↦ y(w) is injective; two undefeated w lie in different C_{ℓ₀}(w). So the density of the w is ≤ χ(r/3,ℓ₀)+β(r). Every bounded nodal line of diameter ≥ r is the outer boundary of exactly one bounded nodal domain of the same diameter, and by symmetry half of them are negative in the mean. This is (i).
*Step 4.* If all nodal domains are bounded, ∫rν(r)dr = ∞ (Theorem D), and (i) with A = 3 gives (ii). If not, the proof of Theorem G gives ∫_{A₁}^∞χ((2/3)(A/π)^{1/2},ℓ₀)dA ≥ p/4 for every A₁; so ∫rχ(r,ℓ₀)dr diverges. ∎

If this is confirmed, Corollary G.1 becomes: (b) always holds, and (a) holds if the nodal domains are bounded.

## 5. Sheet N091: what changes

*Does this answer Question 6.2?* No. The question asks for the mean number of components of diameter ~ n^{−α}, that is R = n^{1−α}. No new unconditional lower or upper bound for E N_R is proved here. The status stays "partial", and the exponent stays open.
What can be added:
- *Conditional lower bound with the predicted exponent.* If the nodal domains of the plane wave are bounded, then for every ε > 0 there are arbitrarily large fixed R with liminf n^{−2}E N_R(f_n) ≥ R^{−2}(log R)^{−1−ε}. It gives no information for R = n^{1−α}, nor for every R. This connects N091 with the boundedness problem.
- *Item (7), odd degree.* π₄^{(n)}(r) ≥ n^{−6−δ} for all r ≤ c_δn, so a power of r at all scales 1 ≤ r ≤ cn for both parities; before, for odd n, only r ≤ n^{c₂}. Enter it only after Section B has passed its audit.
- *Alternative.* At least one of: many large nodal lines (exponent −2 along a sequence), or many saddles at levels in (0,ℓ₀) with four long arms at their own level. If Section 4.2 is confirmed, the second statement is unconditional.
- *Half-plane:* ∫λ(r)dr = ∞, unconditional; it complements the upper bound of [NDB], Theorem 3(a).
- *Model case.* For fields q∗W with fast decay and invariance under the rotation by 90° four arms have probability ≥ cR^{−2} at all scales. This says nothing about f_n or the plane wave.
- If Step 1 of Section 4.2 is confirmed, the entry "fixed levels u ≠ 0" improves from R^{−3/2+ε} to any power of R.

## 6. Novelty and credit (short search, 30 December 2026)
- *D, D′.* Idea: Russo 1978 (issue 1); also quoted in Holroyd–Li, Constrained percolation in two dimensions. Mass transport: Häggström; Benjamini–Lyons–Peres–Schramm. The statement for nodal lines with the exponent −2, and D′, were not found. Elementary, but useful.
- *E.* Counting pivotal points on a path to an independent copy is standard, also for Gaussian fields (Beliaev–Muirhead–Rivera); trichotomy: Rivera, Lemma 4.2; for Bernoulli percolation the bound n²π₄(n) ≥ c is classical. No lower bound for four arms without positive association or crossing estimates was found.
- *F.* Odd nodal line: Eremenko–Jakobson–Nadirashvili and references there. That the space of one-sided curves on ℝP² is equivalent to ℝP² is classical (Smale, Gramain). Families of nodal sets over projective spaces and cup products are used in min–max theory (Guth; Marques–Neves; p-widths of ℝP², arXiv:2501.13311); this should be mentioned. The use for saddles with long arms was not found.
- *G.* The transport "every point of an infinite cluster sends mass to its king" and relentless merging: Häggström–Peres–Schonmann, Percolation on transitive graphs as a coalescent process (1999); to be cited. The upper bound χ(r,∞) ≤ C/r is quoted correctly (Proposition 4.2 and Corollary 4.3 of Muirhead–Rivera–Vanneuville). For narrow level windows see also Beliaev–McAuley–Muirhead, arXiv:1905.09759, Corollary 2.12 (upper bound). No lower bound of this kind was found.

## 7. Not checked
Sections A, C, B.5–B.8 of the first file; Lemmas B.3 and B.7 (not needed for F.2); the proofs of [NDB], Theorem 1, and of the quoted theorems; the sketches E.4 (2) and (5). Programs: folder code_n091_R2_DEFG_hostile (flip.cpp: Theorem F; canon.py and bern.py: Lemma B.1).
