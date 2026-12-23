Curated by Paata Ivanisvili

# N132 below measure 1/2: what was tried and where it stops (target zygmund-union-2, 22 December 2026)

Companion to `constructor_A.md` (frozen at md5 16c6827c3ee398acfdde822c8d8754cb). Theorem 1 there settles Nazarov's question for μ(E) > 1/2;
this note records the attempts on μ(E) ≤ 1/2. Nothing here is a new theorem; the items marked [proved] are short observations with proofs.
Notation as in the report: Λ = Λ_1 ⊔ Λ_2, R(Λ_i) ≤ R, X = P_{Λ_2} χ_E P_{Λ_1} (cross compression), ρ_12(r) = #{(a,b) ∈ Λ_1 × Λ_2 : a − b = r}.

## 1. Soft arguments stop at 1/2 [proved]
Lemma 4.1 of the report averages ∫_E |U f|² over the two diagonal unitaries U ∈ {I, ε}, ε = +1 on Λ_1 and −1 on Λ_2. More generally, let
U_1 = I, U_2, …, U_k be unitaries that are diagonal in the basis (e_λ), U_i e_λ = θ_i(λ) e_λ, with weights w_i > 0, Σ w_i = 1, chosen for a
given E. If Σ_i w_i ∫_E |U_i f|² ≥ (μ(E) − η)‖f‖² off a bounded-dimensional subspace, then a function f in the complement with
∫_E |f|² ≤ ε‖f‖² gives μ(E) ≤ 1 − w_1 + η + ε, because the terms with i ≥ 2 are at most ‖f‖². So the method works only for μ(E) > 1 − w_1.
The cross terms of ∫_E |f|² that are not Hilbert–Schmidt small come from pairs (a,b) ∈ Λ_1 × Λ_2 whose difference r has many
representations and |χ̂_E(r)| is not small; if there are none, Nazarov's count applies to Λ itself. Otherwise the averaging has to make
c(a,b) = Σ_i w_i θ_i(a) conj θ_i(b) small on most of these pairs (on a plane span{e_a, e_b} the averaged form has the eigenvalue
μ(E) − |c(a,b) χ̂_E(r)|). For one pair with |c(a,b)| ≤ δ the vectors v_λ = (√w_i θ_i(λ))_i, λ ∈ {a,b}, are unit vectors in ℂ^k with first
coordinate √w_1 (θ_1 = 1), and |⟨v_a, v_b⟩| ≤ δ, so w_1 − (1 − w_1) ≤ δ and w_1 ≤ (1 + δ)/2. Hence no argument of this kind reaches
μ(E) ≤ 1/2, for two spectra. (For J spectra, J mutually heavy points give w_1 ≤ 1/J up to δ, matching Proposition 3 of the report.)

## 2. The borderline μ(E) = 1/2 [proved]
Let μ(E) = 1/2 and σ = 2χ_E − 1. Since P_{Λ_2}P_{Λ_1} = 0, X = ½ Z_σ with Z_σ = P_{Λ_2} M_σ P_{Λ_1}, ‖Z_σ‖ ≤ 1. If f = g + h satisfies
∫_E |f|² ≤ ε‖f‖² and ∫_E |g|² ≥ (½ − η)‖g‖², ∫_E |h|² ≥ (½ − η)‖h‖² (true off a bounded-dimensional subspace by Nazarov's count), the
parallelogram law gives ∫_{𝕋∖E} |g − h|² ≤ (2η + ε)‖f‖², hence ‖h + σg‖² ≤ (2ε + 2η)‖f‖². So the bad directions at measure 1/2 are, up to
small errors, the g ∈ L²_{Λ_1} that multiplication by the ±1 function σ maps almost into L²_{Λ_2}. In the exact case (σg_i = k_i ∈ L²_{Λ_2}
for i = 1, …, D, linearly independent) σ² = 1 gives g_1 k_2 = σ g_1 g_2 = k_1 g_2; if every n has at most one representation n = a + b with
a ∈ Λ_1, b ∈ Λ_2, comparison of Fourier coefficients gives ĝ_1(a) k̂_2(b) = ĝ_2(a) k̂_1(b) for all a, b, hence g_2 ∈ ℂ g_1, so D ≤ 1. For unimodular instead of real σ the statement fails
(σ = e_r and Λ_2 ⊃ Λ_1 + r), so realness of σ must be used. For unit g's with errors ε the relation only gives
|(g_1 k_2 − k_1 g_2)^(n)| ≤ 2ε, which carries no information when the coefficients are spread out, and this is where the attempt stops.

A uniform count near μ(E) = 1/2 with some fixed tolerance would move the threshold below 1/2: if, for all pairs and all σ: 𝕋 → {−1,1} with
|∫σ| ≤ ε_0, Z_σ had at most N_0(R) singular values ≥ 1 − ε_0, the argument above (with 1/2 − μ(E) added to the errors) and Proposition 4.2 of
the report would give the uniform bound for μ(E) > 1/2 − c ε_0². Single frequencies do not contradict this: if σ is a square wave whose
Fourier mass is close to 1 on a finite set S (|S| ≥ 2), then g = e_a is a bad direction as soon as a + S ⊂ Λ_2, but this happens for at most R
values of a, because every difference of two elements of S has at most R representations in Λ_2.

## 3. What a counterexample must look like (all [proved], see report Section 8)
(a) Sets of measure ≤ 1/2 (Theorem 1). (b) In the cube model with n, R and the measure level fixed, the smallest relative
Hamming distance between distinct points tends to 0 along a family of counterexamples (Proposition 4). (c) Heavy cross differences carrying Fourier mass of χ_E: a D-dimensional space of functions with ∫_E |f|² ≤ ε‖f‖² forces
Σ_r ρ_12(r)|χ̂_E(r)|² ≥ (D − 2Rm(1−m)/η²)(m − η − ε)². (d) No proper Hilbert cube of dimension > C log(1+R) in Λ_1 ∪ Λ_2 (by
Lemma 2.2 of the paper λ_4 ≤ 2^{1/2}(1+R)^{1/4}, while a k-dimensional cube with 2^k distinct elements has additive energy ≥ 6^k, hence
λ_4 ≥ (3/2)^{k/4}), and no arithmetic progression of more than CR terms (one of the two pieces contains at least half of its terms; these
have at most l − 1 distinct positive differences, so by the pigeonhole principle l ≤ CR).
(e) For fixed R', K only finitely many members of a family of counterexamples can admit a partition Λ = ⊔ C_α with R(C_α) ≤ R' and at
most K pairs in different clusters with any given difference. Indeed, Lemma 5.1 of the paper (clusters) with Nazarov's bound for each cluster (C(E', C_α) ≤ exp(B(R')/μ(E')³)) gives
the counting hypothesis for all measures, and Proposition 3.4 of the paper then gives a uniform bound in terms of R, R', K and μ(E). The
paper's anchored and translate theorems are instances (clusters {λ} ∪ φ^{−1}(λ), and {γ + s_j}). For the heavy graph (cross pairs with
difference of multiplicity > K; each difference class is a matching, and two difference classes r ≠ r' meet at most R vertices on each side,
since such vertices give representations of r − r' inside Λ_2 or Λ_1), the question becomes combinatorial: does every such graph admit a
clustering in which each difference occurs boundedly often inside every cluster and boundedly often between clusters? Paths with
alternating labels r, r' have at most R + 1 vertices in Λ_1 (they produce a progression in Λ_1); more than R copies of one labelled path of
length ≥ 2 are impossible (they give more than R representations of a difference of two labels); I found no argument that excludes long
paths without repeated label patterns. I did not settle this combinatorial question; a negative answer would not by itself give a
counterexample.

## 4. Two dissociate spectra
Each piece has R ≤ 1 (dissociate with coefficients in {−2,…,2}) or R ≤ 2 (quasi-independent), so Theorem 1 applies for μ(E) > 1/2. Below
1/2: in the cube model with Λ_1 = {e_1, …, e_r} and Λ_2 = {e_j + e_{r+t(j)}} the question is a small-ball problem for Steinhaus sums with
coefficients c_j + d_j w_{t(j)}; a sketch (not written out) indicates that it holds with a power bound: given w, the sum is a Steinhaus sum
with variance V(w) = Σ_t φ_t(w_t), φ_t(w) = Σ_{t(j)=t} |c_j + d_j w|², and V(w) is small only with small probability, by independence of
the w_t. In general the union is a Sidon set (Drury), and a uniform
Zygmund theorem for Sidon sets with constants depending on the Sidon constant would suffice; I found no such theorem in the literature and
could not prove one (Pisier's proportional quasi-independence only splits a finite Sidon set into O(log n) quasi-independent pieces).

## 5. Smallest missing statement
For every R there are ε_0 > 0, N_0 < ∞ such that, for all disjoint Λ_1, Λ_2 with R(Λ_i) ≤ R and every measurable σ: 𝕋 → {−1, 1} with
|∫σ| ≤ ε_0, the operator P_{Λ_2} M_σ P_{Λ_1} has at most N_0 singular values ≥ 1 − ε_0. This would give a uniform bound for μ(E) > 1/2 − cε_0²
(Section 2); the full question needs the analogous count for X_E at every level m ≤ 1/2 (condition (c) of Theorem 1.7 of the paper).
Evidence for: the exact case with unique sums (Section 2), the single-frequency case, Gaussian heuristics for displaced copies
(`SKETCH.md`, Idea 3). Evidence against: none found; the method of Section 1 cannot prove it.
