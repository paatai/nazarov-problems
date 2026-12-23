Curated by Paata Ivanisvili

# The small-ball lemma for dense random subsets of the cube (N127; second choice N233): obstruction report

Constructor A, 22 December 2026, 04:20–05:01 PT. Ideas and their history: `SKETCH.md`.

**Status: OBSTRUCTION.** I can neither prove nor refute the small-ball lemma of the third pass on N127 (`targets/lambda-p-log-integrability-3/NOTE.md`, Section 3). What is proved here (Section 1, complete proofs) are tools and limits, not an answer:

- the weak form of the lemma (a positive lower bound for P(|f| > ½‖f‖₂)), from known theorems;
- its finite-group analogue is false, so the geometry of the torus must enter;
- the qualitative lemma is equivalent to a uniform Zygmund inequality for the random cube, the analogue of the open core of N233;
- the constant G(ε) in the Mahler form must grow at least like ½ log 2 · (log₂(1/ε) − 1);
- for sparse spectra the loss log(‖f‖₂/M(f)) is at most ½ log of the size and at most (d/2) log 2 for a d-dimensional spectrum (Proposition 5). That every sparse mechanism found reduces to bounded cubes is a heuristic, recorded in `SKETCH.md`;
- the one-coordinate recursion is exactly critical at the Gaussian law;
- **a reduction**: for separated sets with a bounded Λ(q₀) constant, the lemma (even with a power rate) follows from one statement on the low-degree Fourier content of the peaks of |f|² (Proposition 7).

That statement, (LD) in Section 3, is the smallest missing lemma I can name. Nothing here is proposed for the sheet.

## 0. The lemma

F = F_r ⊂ {0,1}^r contains each point independently with probability ρ = 2^{−εr}. Functions: f(z) = Σ_{m∈F} c_m z^m on T^r with Haar probability P; they are multilinear. ‖·‖_p are norms in L^p(P); M(f) = exp E log|f| is the Mahler measure; λ_p(F) is the Λ(p) constant. A set F ⊂ {0,1}^r is *κ-separated* if distinct points differ in at least κr coordinates. Forms of the lemma, for fixed ε ∈ (0, log₄(3/2)) and with probability ≥ ½ for all large r:

- (SB_ε): P(|f| ≤ e^{−u}‖f‖₂) ≤ C(ε)u^{−s} for all u > 0, f ∈ L²_F, with some s > (p(ε)−2)/2 (third pass);
- (M_ε): log(‖f‖₂/M(f)) ≤ G(ε) for all f ∈ L²_F (already enough to refute direction (ii) of N127 for p(ε) < q < 4, by item 2.1 of the third pass and gluing);
- (Q_ε): sup_f P(|f| ≤ δ‖f‖₂) ≤ φ_ε(δ) with φ_ε(δ) → 0 as δ → 0.

## 1. Facts with proofs

**Proposition 1 (weak form; known ingredients).** Let 0 < ε < ½ and 2 < p < 2/(1−ε); then p < 4. For every η ∈ (0,1) there is C = C(p,η) such that for all large r, with probability ≥ 1−η, every f ∈ L²_{F_r} satisfies P(|f| > ½‖f‖₂) ≥ (3/(4C²))^{p/(p−2)}.

*Proof.* Bourgain's theorem (Acta Math. 162 (1989), 227–245), in the form with independent selectors: let (φ_i)_{i≤N} be orthogonal and bounded by 1, let 2 < p < 4, and let S contain each i independently with probability N^{2/p−1}. Then E K(S)^p ≤ C(p) for a quantity K(S) that bounds the Λ(p) constant of the real system (φ_i)_{i∈S}, for all large N. (This is the form in the expository article arXiv:2504.18533, inequality (3.16) and Theorem 3.9, for real systems.) For characters, apply it separately to the cosine system (cos⟨m,x⟩)_{m∈{0,1}^r} and to the sine system (sin⟨m,x⟩)_{0≠m∈{0,1}^r}. Each is orthogonal and bounded by 1 (m ± m′ ≠ 0 for m ≠ m′ in {0,1}^r), and the same selectors give independent selections from each. Then split f into real and imaginary parts; this gives λ_p(S) ≤ 2(K_cos(S) + K_sin(S)). Here N = 2^r and ρ = N^{−ε} ≤ N^{2/p−1}, so F_r is a thinning of such an S, and λ_p(F_r) ≤ λ_p(S), since λ_p is monotone under inclusion. Markov's inequality gives λ_p(F_r) ≤ C with probability ≥ 1−η, where C depends only on p and η. Then for A = {|f|² > ¼‖f‖²}: ¾‖f‖₂² ≤ E[|f|²1_A] ≤ ‖f‖_p² P(A)^{1−2/p} ≤ C²‖f‖₂² P(A)^{1−2/p} (Hölder). ∎

The decay of φ_ε(δ) is the open point.

**Proposition 2 (the finite-group analogue is false).** On G = (Z/2)^r with characters χ_m(x) = (−1)^{⟨m,x⟩}, m ∈ {0,1}^r, let V_F be the span of the χ_m, m ∈ F_r. If ε < ½, then with probability → 1 there is a nonzero f ∈ V_F that vanishes on half of G. If F_r contains a k-face (Proposition 4), some nonzero f ∈ V_F vanishes outside a set of measure 2^{−k}.

*Proof.* The expected number of pairs {m, m+e₁} ⊂ F_r is 2^{r−1}ρ² → ∞. These events are independent for disjoint pairs, so such a pair exists with probability → 1. Then f = χ_m − χ_{m+e₁} = χ_m(1 − χ_{e₁}) vanishes on {x₁ = 0}. For a k-face a + span{e_c : c ∈ K} ⊂ F (with a_c = 0 on K), take f = χ_a Π_{c∈K}(1 + χ_{e_c}); it vanishes unless x_c = 0 for all c ∈ K. ∎

So the "code" view (a function with few points of support and spectrum in F is a code word) has small-weight code words. On T^r the same functions are z^m(1−z₁) and z^aΠ(1+z_c). They have Mahler measure 1, and P(|f| ≤ δ) is of order δ up to powers of log(1/δ). Any proof of the lemma must use the continuous geometry, not only counting.

**Proposition 3 (small ball ⟺ uniform Zygmund inequality).** Let 𝒱 be a closed subspace of L²(P) and put
- φ(δ) = sup{P(|f| ≤ δ‖f‖₂) : 0 ≠ f ∈ 𝒱};
- C(E) = sup{‖f‖₂²/∫_E|f|² : 0 ≠ f ∈ 𝒱} for measurable E.

(a) If φ(δ) ≤ ½P(E), then C(E) ≤ 2/(δ²P(E)).
(b) If P(|f| ≤ δ‖f‖₂) ≥ m > 0 for some f ∈ 𝒱, then the set E = {|f| ≤ δ‖f‖₂} has P(E) ≥ m and C(E) ≥ 1/(δ² P(E)) ≥ 1/δ².

So φ(δ) → 0 as δ → 0 iff sup{C(E) : P(E) ≥ m} < ∞ for every m > 0, with the explicit relations above.

*Proof.* (a) ∫_E|f|² ≥ δ²‖f‖² P(E ∩ {|f| > δ‖f‖}) ≥ δ²‖f‖²(P(E) − φ(δ)) ≥ ½δ²P(E)‖f‖². (b) ∫_E|f|² ≤ δ²‖f‖²P(E) ≤ δ²‖f‖². ∎

With 𝒱 = L²_{F_r}, (Q_ε) is the statement "C(E,F_r) ≤ Φ(μ(E)) for all E, uniformly in r". This is the cube analogue of the question of N233. Its open core there, adaptive sets E (ML-3 of `targets/random-sparse-zygmund-3/NOTE.md`), is the same difficulty.

**Proposition 4 (faces; necessary growth of G(ε)).** A *k-face* is a set {x ∈ {0,1}^r : x_c = a_c for c ∉ K} with |K| = k. A *combinatorial k-cube* is a set {a + Σ_{i∈T} d_i : T ⊆ [k]} ⊂ {0,1}^r with nonzero d_i ∈ {−1,0,1}^r of pairwise disjoint supports.

(a) If ε2^k < 1, then P(F_r contains a k-face) → 1 as r → ∞.
(b) If ε2^k > log₂(2k+2), then P(F_r contains a combinatorial k-cube) → 0.
(c) Consequently, with probability → 1 there is f ∈ L²_{F_r} with ‖f‖₂ = 1, log(1/M(f)) = (k₀/2) log 2 and P(|f| ≤ 2^{−k₀/2}e^{π√(k₀/6)}) ≥ ½, where k₀ = k₀(ε) is the largest k with ε2^k < 1. So in (M_ε) necessarily G(ε) ≥ ½ log 2 · k₀(ε) ≥ ½ log 2 · (log₂(1/ε) − 1).

*Proof.* (a) Let X be the number of k-faces contained in F. There are N_k = C(r,k)2^{r−k} k-faces, and EX = N_kρ^{2^k} ≥ (r/k)^k 2^{−k} 2^{r(1−ε2^k)} → ∞. Two k-faces meet in ∅ or in a j-face, 0 ≤ j ≤ k. A given j-face lies in C(r−j,k−j) ≤ r^{k−j} k-faces, and there are at most r^j 2^r j-faces. Hence
EX² ≤ (EX)² + Σ_{j=0}^k r^j 2^r r^{2(k−j)} ρ^{2^{k+1}−2^j},
and with (EX)² ≥ (r/k)^{2k} 4^{r−k} ρ^{2^{k+1}}:
Var X/(EX)² ≤ (4k²)^k Σ_{j=0}^k r^{−j} 2^{−r(1−ε2^j)} → 0,
because ε2^j ≤ ε2^k < 1. Chebyshev gives P(X = 0) → 0.
(b) A combinatorial k-cube with labelled directions is determined by the map σ: [r] → {0,1} ∪ ([k]×{+,−}): σ(c) = a_c off the supports, (i,+) where d_i(c) = 1 (then a_c = 0), (i,−) where d_i(c) = −1 (then a_c = 1). So there are at most (2k+2)^r of them, each with 2^k points. The expected number in F is at most 2^{r(log₂(2k+2) − ε2^k)} → 0.
(c) For a k₀-face with base point a (a_c = 0 on K), put f = z^aΠ_{c∈K}(1+z_c)/2^{k₀/2}. Then log|f| = Σ_{c∈K}(log|1+z_c| − ½ log 2) is a sum of k₀ independent terms with mean −½ log 2 (since E log|1+z| = 0) and variance π²/12. So M(f) = 2^{−k₀/2}. Chebyshev with deviation π√(k₀/6) gives the small-ball bound. Finally ε2^{k₀+1} ≥ 1 gives k₀ ≥ log₂(1/ε) − 1. ∎

The third pass expected cubes of dimension about log₂(1/ε) heuristically; (a)–(c) make the lower bound rigorous. Between k₀ and the threshold of (b) only the log-log term is open.

**Proposition 5 (sparse spectra).**
(a) For finite S ⊂ Z^r, the law of (z^m)_{m∈S} under P is Haar measure on a closed subgroup of T^S. This subgroup is determined by the lattice of integer relations {a ∈ Z^S : Σ a_m m = 0}. So the law of |f| for spec f ⊆ S depends only on the coefficients and on these relations.
(b) If f is multilinear, then |c_m| ≤ M(f) for every m. Hence log(‖f‖₂/M(f)) ≤ ½ log|spec f|.
(c) An affine subspace of dimension d contains at most 2^d points of {0,1}^r. So if spec f lies in a d-dimensional affine subspace, then log(‖f‖₂/M(f)) ≤ (d/2) log 2.

*Proof.* (a) x ↦ (⟨m,x⟩)_m mod 1 is a continuous homomorphism T^r → T^S. The image is closed, and the push-forward of Haar measure is invariant under the image, so it is Haar measure on the image. The image is the annihilator of the relation lattice. (b) For f = A + z_jB (A, B multilinear in the other variables), Jensen's formula in z_j gives E_{z_j} log|f| = log max(|A|,|B|). Hence M(f) ≥ max(M(A), M(B)), and induction over the variables ends at M(f) ≥ |c_m|. (c) Some d coordinates are injective on the direction space, so they separate the cube points of the subspace. ∎

With (a), copies of a configuration Q in {0,1}^r correspond to choices of a "column type" (an affine functional with values 0, 1 on Q) for each coordinate. This is the counting of `SKETCH.md`, Section 1. Every sparse mechanism found there is a bounded cube in disguise. In particular, adding free points to a cube raises the number of column types but not the availability of the cube inside.

**Proposition 6 (one coordinate: the Gaussian law is critical).**
(a) For functions g₀, g₁ (on any probability space) and an independent uniform u ∈ T:
E log|g₀ + u g₁| = E log max(|g₀|,|g₁|) = ½(E log|g₀| + E log|g₁|) + ½E|log|g₀| − log|g₁||.
Put ℓ(g) = log‖g‖₂ − E log|g| and f = g₀ + u g₁. Then
ℓ(f) = ½(ℓ(g₀) + ℓ(g₁)) + [log‖f‖₂ − ½ log(‖g₀‖₂‖g₁‖₂)] − ½E|log|g₀| − log|g₁||,
and the bracket is ≥ ½ log 2, with equality iff ‖g₀‖₂ = ‖g₁‖₂.
(b) If ζ₀, ζ₁ are independent standard complex Gaussians, then E|log|ζ₀| − log|ζ₁|| = log 2 and ℓ(ζ₀) = γ/2.

*Proof.* (a) Jensen's formula ∫ log|a + e^{iθ}b| dθ/2π = log max(|a|,|b|), and log max(x,y) = ½(log x + log y) + ½|log x − log y|. (b) |ζ|² ~ Exp(1). If E₀, E₁ are i.i.d. Exp(1), then P(log E₀ − log E₁ ≤ t) = E[1 − e^{−e^tE₁}] = e^t/(1+e^t), the logistic law. Its mean absolute value is 2 log 2, so E|log|ζ₀| − log|ζ₁|| = log 2. Also E log|ζ|² = −γ. ∎

So in the recursion over coordinates (f = g₀ + z_j g₁, with g₀, g₁ having spectra in two *independent* random sets, the fibres of F), Gaussian-like behaviour gains exactly the ½ log 2 that halving the mass costs. A proof of (M_ε) by this recursion must show that the log-moduli of functions with independent random spectra are decorrelated by more than for independent Gaussians whenever the losses are large. Exact alignment |g₁| = |g₀| forces a translated or reflected spectrum, which is the cube mechanism with density ρ². The stable version of this is not available.

**Proposition 7 (reduction to the low-degree content of peaks).** Let 0 < κ ≤ 1, let F ⊂ {0,1}^r be κ-separated, q₀ > 2 and λ = λ_{q₀}(F) < ∞. For f ∈ L²_F with ‖f‖₂ = 1 put G = |f|² and
η_f(T) = ‖Π_{<κr}(G − T)_+‖₂,
where Π_{<κr} is the orthogonal projection onto the closed span of {z^h : h ∈ Z^r, 0 < |supp h| < κr}. If T ≥ (4λ^{q₀})^{2/(q₀−2)}, then for every integer 0 ≤ k ≤ r and 0 < δ ≤ 1,
P(|f| ≤ δ) ≤ √2·3^k δ^{1/2} + 4(1−κ)^k T + 4η_f(T)².
In particular, if sup_{f} η_f(T) ≤ AT^{−a} (a > 0), then P(|f| ≤ δ) ≤ C δ^c with c = c(κ,a) > 0 and C = C(κ,a,A,λ,q₀). Hence K_p(F) ≤ C(p,κ,a,A,λ,q₀) for every p > 2.

*Proof.* (i) *The level T.* m_T := E(G−T)_+ ≤ E[G^{q₀/2}]T^{1−q₀/2} ≤ λ^{q₀}T^{1−q₀/2} ≤ ¼.
(ii) *Averaged density.* For J ⊆ [r] let V_J = E_{z_J}G, a function of the other variables. Put H = min(G,T). The function x ↦ min(x,T) is concave, so E_{z_J}H ≤ min(V_J,T) ≤ V_J. Also EH = 1 − m_T ≥ ¾. Hence {V_J ≤ ¼} ⊆ {|E_{z_J}H − EH| ≥ ½}, and
P(V_J ≤ ¼) ≤ 4Var(E_{z_J}H) = 4Σ_{h≠0, supp h∩J=∅}|Ĥ(h)|².
- *High degree.* If |supp h| ≥ κr and J is uniform among the k-subsets of [r], then P(supp h ∩ J = ∅) ≤ (1−κ)^k. So these h contribute on average at most (1−κ)^k E[H²] ≤ (1−κ)^k T·EH ≤ (1−κ)^k T.
- *Low degree.* If 0 < |supp h| < κr, then Ĝ(h) = Σ_{m−m′=h} c_m c̄_{m′} = 0, since distinct points of F differ in at least κr coordinates (and h ∉ {−1,0,1}^r gives no pair at all). So Ĥ(h) = −((G−T)_+)^(h), and these h contribute at most η_f(T)².
Hence some J with |J| = k has P(V_J ≤ ¼) ≤ 4(1−κ)^kT + 4η_f(T)².
(iii) *Conditional small ball.* For scalars a, b, ∫|a+bz|^{−1/2} ≤ 3(|a|²+|b|²)^{−1/4}. This is the case n = 2 of the bound in item (6b) of the sheet; the exact constant is 2^{−1/4}Γ(½)Γ(¼)/(πΓ(¾)) = 1.4037 at |a| = |b|. For vectors U, W one has ‖U + zW‖² = |α + zβ|² for scalars with |α|² + |β|² = ‖U‖² + ‖W‖² and |αβ| = |⟨U,W⟩|, so the same bound holds for vector-valued linear polynomials. Integrating the variables of J one at a time (Fubini), with the partial coefficient vectors as in (6b), gives E_{z_J}|f|^{−1/2} ≤ 3^k V_J^{−1/4}. So on {V_J > ¼}, P_{z_J}(|f| ≤ δ) ≤ δ^{1/2}3^k·4^{1/4}.
(iv) *Combination.* Add (ii) and (iii). For the rate, let k be the largest integer with 3^k ≤ δ^{−1/4}. If k ≥ r, take J = [r]: then V_J = 1, only the term from (iii) remains, and P(|f| ≤ δ) ≤ √2·3^rδ^{1/2} ≤ √2δ^{1/4}. Otherwise put T = max(T₀, (1−κ)^{−k/2}), where T₀ is the lower bound for T above. Then every term is at most a constant times a positive power of δ. Finally, P(|f| ≤ e^{−u}) ≤ Ce^{−cu} gives K_p < ∞ for all p. ∎

This is item (6b) of the sheet with λ₄ replaced by the truncation level T. The price is the low-degree Fourier content of the peak (G − T)_+. The previous pass noted that truncation creates such content (`lambda-p-log-integrability-3/NOTE.md`, 3.2) and stopped there. Proposition 7 shows that, for this method, the low-degree content is the only missing input. (LD) below is sufficient for the lemma; I do not know whether it is necessary.

## 2. Where each route stops

| route | direction | stops at |
|---|---|---|
| sparse configurations (Prop. 5, counting of column types) | refute | only bounded cubes are available (Prop. 4); loss ≤ ½ log of the size |
| dense restrictions of structured functions | refute | noise of norm √ρ‖g‖ dominates the signal ρg |
| one-coordinate recursion (Prop. 6) | prove | critical at the Gaussian law; needs decorrelation of log-moduli for independent random spectra |
| chain identity with marginals (third pass, 2.3) | prove | Σ_j P(V_{≤j} < η): common holes of fibre functions |
| nets and chaining over L²_F | prove | deviation probabilities ~ e^{−cδ²ρ2^r} against a net of size e^{C·2^r}; sparse supports give back the counting of route 1 |
| random principal submatrices (fixed E) | prove | one fixed set only; the term log N·max|1̂_E| with N = 2^r; adaptive E is the core of N233 (Prop. 3) |
| codes on (Z/2)^r | prove | the finite analogue is false (Prop. 2) |
| (6b) with truncation (Prop. 7) | prove | low-degree content of peaks, (LD) below |

## 3. The smallest missing lemma

**(LD_ε).** Let F′_r be F_r with one point removed from each pair at Hamming distance < κr, where H(κ) < ε (H the binary entropy, in bits). Then F′_r is κ-separated and |F_r \ F′_r| = o(|F_r|) with probability → 1, since the expected number of close pairs is at most 2^{r(1+H(κ)−2ε)} = o(2^{(1−ε)r}). The lemma: there are a, A > 0 such that, with probability ≥ ¾ for large r, η_f(T) ≤ AT^{−a} for all f ∈ L²_{F′_r} with ‖f‖₂ = 1 and all T ≥ 1.

By Proposition 1 (with η = 1/8, applied to F_r ⊃ F′_r) and Proposition 7, (LD_ε) implies, with probability > ½ for large r, a power small-ball bound and K_p(F′_r) ≤ C for all p > 2. Then, as in the third pass (flat function, gluing), direction (ii) of N127 fails for p(ε) < q ≤ 4. Removing o(|F|) points does not affect the lower bound for λ_q. The test function φ = Π_j|1+z_j|^{q−2}(1+z_j) of item (6d) of the sheet has φ̂(m) = (½E|1+z|^q)^r for every m ∈ {0,1}^r, and duality gives λ_q(F′) ≥ |F′|^{1/2}2^{−r}‖1+z‖_q^r. This depends only on |F′| and equals √ρ(‖1+z‖_q/√2)^r when |F′| = ρ2^r.

*Evidence for (heuristic, not proved).*
- Cube functions Π(1 + z^{d_i}) with long directions: every function of |f|² lives on the lattice generated by the d_i, so η_f ≡ 0.
- The flat function |F|^{−1/2}Σ_{m∈F} z^m: its peak is ρ|Π(1+z_j)|²/2^r up to noise, with Fourier coefficients ≈ ρ2^{−|h|}. So η² ≲ ρ²Σ_{w<κr} C(r,w)2^{−w} ≤ 2^{−r(2ε − H(κ))}, which is exponentially small.
- A reproducing-kernel count suggests that any peak at a point (or on a product neighbourhood) of a function in L²_F carries mass O(ρ). This is the factor that kills the low-degree content above.

*Evidence against, or why it is hard.* A peak of mass m concentrated like a point mass in many coordinates would have η² of order m²·2^{c(κ)r}. So (LD) says that peaks above a fixed level T carry exponentially small mass or are spread at low degrees. This is a statement about the peak structure of all functions in L²_F at once: a Bourgain–Talagrand type control of the large values, but for their low-degree structure rather than their size. Item (6d) of the sheet controls the size (λ₄) only at the endpoint ε = log₄(3/2).

## 4. Bearing on the problems

- **N127.** Direction (ii) for q ≤ 4 can only be refuted by a set with λ₄ = ∞, since Λ(4) implies Λ(q) for q ≤ 4. For such a set one must prove a uniform log-integrability bound. The uniform estimates C(E,Λ) ≤ Φ(μ(E)) that we know all concern systems with bounded λ₄: Nazarov 1993 (R(Λ) < ∞), Sartori 2023, Nazarov–Nishry–Sodin 2013 (Rademacher Fourier series) and item (6b) of the sheet. So the missing tool is a log-integrability estimate beyond Λ(4). The random cube is the natural candidate, and (LD) is where it stops. Direction (i) is untouched.
- **N233.** By Proposition 3, (Q_ε) is the cube analogue of N233. Both stop at sets E chosen after the spectrum. No separate progress on N233.

## 5. Literature and searches (22 December, 04:30–05:00 PT)

arXiv interface, 11 queries (small ball and random subsets of characters; Mahler measure and random subsets; log-integrability with random; uncertainty principle on the Boolean cube; Hilbert cubes in random subsets; Λ(p) and random; anti-concentration of multilinear polynomials; small ball for trigonometric polynomials; uniform uncertainty principle). Two web searches. Nothing on small-ball or Mahler bounds uniform over the span of a random set of characters was found.

Closest:
- F. Nazarov, A. Nishry, M. Sodin, *Log-integrability of Rademacher Fourier series, with applications to random analytic functions*, Algebra i Analiz 25 (2013), no. 3, 147–184; arXiv:1301.0529. This is uniform over a random-sign system, which is Λ(q) for all q.
- The restricted isometry results for random Fourier subsets (Candès–Tao; Rudelson–Vershynin). These control sparse vectors only, with logarithmic losses in the size of the group.
- J. Bourgain, *Bounded orthogonal systems and the Λ(p)-set problem*, Acta Math. 162 (1989), 227–245 (used in Proposition 1; the selector form is in the expository article arXiv:2504.18533).

Propositions 1–3, 4(a),(b) and 5(a),(b) use standard arguments (first and second moments; push-forward of Haar measure; the coefficient bound |c_m| ≤ M(f)). The consequence 4(c), Proposition 6 and Proposition 7 are new as far as I can tell, and small. Proposition 7 is an adaptation of item (6b) of the sheet.
