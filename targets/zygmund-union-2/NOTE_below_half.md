Curated by Paata Ivanisvili

# N132 below measure 1/2: what was tried and where it stops (target zygmund-union-2, 22 December 2026)

Companion to `constructor_A.md` (frozen at md5 16c6827c3ee398acfdde822c8d8754cb). Theorem 1 there settles Nazarov's question for μ(E) > 1/2;
this note records the attempts on μ(E) ≤ 1/2. Nothing here is a new theorem; the items marked [proved] are short observations with proofs.
Notation as in the report: Λ = Λ_1 ⊔ Λ_2, R(Λ_i) ≤ R, X = P_{Λ_2} χ_E P_{Λ_1} (cross compression), ρ_12(r) = #{(a,b) ∈ Λ_1 × Λ_2 : a − b = r}.

## 1. Soft arguments stop at 1/2 [proved]
Lemma 4.1 of the report averages ∫_E |U f|² over the two diagonal unitaries U ∈ {I, ε}, ε = +1 on Λ_1 and −1 on Λ_2. Any argument of this
kind (a family U_1 = I, U_2, …, U_k of unitaries that are diagonal in the basis (e_λ), with weights w_i, whose averaged form
Σ_i w_i ⟨T_E U_i f, U_i f⟩ is ≈ μ(E)‖f‖² off a bounded-dimensional subspace) gives a contradiction for a function that is small on E only if
μ(E) > 1 − w_1. To make the averaged form ≈ μ(E)‖f‖² for all E, the family must decorrelate cross pairs (a,b) whose difference is heavy:
Σ_i w_i θ_i(a) conj θ_i(b) = 0, where U_i e_λ = θ_i(λ) e_λ. For such a pair the vectors v_λ = (√w_i θ_i(λ))_i, λ ∈ {a, b}, are orthonormal in
ℂ^k and both have the component √w_1 along the first coordinate vector, so 2w_1 ≤ 1 by Bessel's inequality. Hence w_1 ≤ 1/2 and these
arguments cannot reach μ(E) ≤ 1/2. (With J pieces and a heavy edge structure containing a J-clique, the same computation gives w_1 ≤ 1/J,
matching Proposition 3 of the report.)

## 2. The borderline μ(E) = 1/2 [proved]
Let μ(E) = 1/2 and σ = 2χ_E − 1. Since P_{Λ_2}P_{Λ_1} = 0, X = ½ Z_σ with Z_σ = P_{Λ_2} M_σ P_{Λ_1}, ‖Z_σ‖ ≤ 1. If f = g + h satisfies
∫_E |f|² ≤ ε‖f‖² and ∫_E |g|² ≥ (½ − η)‖g‖², ∫_E |h|² ≥ (½ − η)‖h‖² (true off a bounded-dimensional subspace by Nazarov's count), the
parallelogram law gives ∫_{𝕋∖E} |g − h|² ≤ (2η + ε)‖f‖², hence ‖h + σg‖² ≤ (2ε + 2η)‖f‖². So the bad directions at measure 1/2 are, up to
small errors, the g ∈ L²_{Λ_1} that multiplication by the ±1 function σ maps almost into L²_{Λ_2}. In the exact case (σg_i = k_i ∈ L²_{Λ_2}
for i = 1, …, D) one gets g_i g_j = k_i k_j and g_i ḡ_j = k_i k̄_j for all i, j; if every n has at most one representation n = a + b with
a ∈ Λ_1, b ∈ Λ_2, the first identity with i ≠ j forces g_2 ∈ ℂ g_1, so D ≤ 1. For unimodular instead of real σ the statement fails
(σ = e_r and Λ_2 ⊃ Λ_1 + r), so realness of σ must be used. The approximate identities carry no information for spread g's (all Fourier
coefficients of g_2 k_1 − g_1 k_2 are only known to be ≤ 2ε), and this is where the attempt stops.

A uniform count at μ(E) = 1/2 with some fixed tolerance would move the threshold below 1/2: if Z_σ had at most N_0(R) singular values
≥ (1 − ε_0²)^{1/2} for all ±1 functions σ and all pairs, the argument above and Proposition 4.2 of the report would give the uniform bound for
μ(E) > 1/2 − c ε_0². Single frequencies show that ε_0 must be at most of order R^{−1/2} (a square wave is within c/√R of a trigonometric
polynomial with R terms), but they give at most R bad directions, because Λ_2 ⊃ a + S for R + 1 values of a and |S| ≥ 2 contradicts
R(Λ_2) ≤ R.

## 3. What a counterexample must look like (all [proved], see report Section 8)
(a) Sets of measure ≤ 1/2 (Theorem 1). (b) In the cube model, relative Hamming distances between distinct points tending to 0
(Proposition 4). (c) Heavy cross differences carrying Fourier mass of χ_E: a D-dimensional space of functions with ∫_E |f|² ≤ ε‖f‖² forces
Σ_r ρ_12(r)|χ̂_E(r)|² ≥ (D − 2Rm(1−m)/η²)(m − η − ε)². (d) No proper Hilbert cube of dimension > C log(1+R) (λ_4 ≤ 2^{1/2}(1+R)^{1/4}, while a
proper k-dimensional cube has λ_4 ≥ (3/2)^{k/4}), and no arithmetic progression of more than C·R terms in either piece-pair (a progression of
length l contains ⌈l/2⌉ terms of one piece, and some difference then has more than R representations if l > CR).
(e) No cluster decomposition of the following kind: a partition Λ = ⊔ C_α with R(C_α) ≤ R' and at most K pairs in different clusters with
any given difference. Indeed, Lemma 5.1 of the paper (clusters) with Nazarov's bound for each cluster (C(E', C_α) ≤ exp(B(R')/μ(E')³)) gives
the counting hypothesis for all measures, and Proposition 3.4 of the paper then gives a uniform bound in terms of R', K and μ(E). The
paper's anchored and translate theorems are instances (clusters {λ} ∪ φ^{−1}(λ), and {γ + s_j}). For the heavy graph (cross pairs with
difference of multiplicity > K; each difference class is a matching, and two difference classes r ≠ r' meet at most R vertices on each side,
since such vertices give representations of r − r' inside Λ_2 or Λ_1), the question becomes combinatorial: does every such graph admit a
clustering in which each difference occurs boundedly often inside every cluster and boundedly often between clusters? Paths with
alternating labels r, r' are short (they produce progressions); paths whose labels never repeat a pattern are not excluded by the Zygmund
conditions, and parallel copies of one labelled path are excluded (they produce translates of a fixed configuration in Λ_1). I did not
settle this combinatorial question, and a negative answer would not by itself give a counterexample.

## 4. Two dissociate spectra
Each piece has R ≤ 1 (dissociate with coefficients in {−2,…,2}) or R ≤ 2 (quasi-independent), so Theorem 1 applies for μ(E) > 1/2. Below
1/2: in the cube model with Λ_1 = {e_1, …, e_r} and Λ_2 = {e_j + e_{r+t(j)}} the question is a small-ball problem for Steinhaus sums with
coefficients c_j + d_j w_{t(j)}, and it holds (the variance Σ_t s_t|1 − ω_t w_t|² of the inner sum is small only with small probability unless
the weights s_t concentrate on few t, in which case Turán's lemma applies). In general the union is a Sidon set (Drury), and a uniform
Zygmund theorem for Sidon sets with constants depending on the Sidon constant would suffice; I found no such theorem in the literature and
could not prove one (Pisier's proportional quasi-independence only splits a finite Sidon set into O(log n) quasi-independent pieces).

## 5. Smallest missing statement
For every R there are ε_0 > 0, N_0 < ∞ such that, for all disjoint Λ_1, Λ_2 with R(Λ_i) ≤ R and every measurable σ: 𝕋 → {−1, 1} with
|∫σ| ≤ ε_0, the operator P_{Λ_2} M_σ P_{Λ_1} has at most N_0 singular values ≥ 1 − ε_0. This would give Nazarov's bound for μ(E) > 1/2 − cε_0
(Section 2); the full question needs the analogous count for X_E at every level m ≤ 1/2 (condition (c) of Theorem 1.7 of the paper).
Evidence for: the exact case with unique sums (Section 2), the single-frequency case, Gaussian heuristics for displaced copies
(`SKETCH.md`, Idea 3). Evidence against: none found; the method of Section 1 cannot prove it.
