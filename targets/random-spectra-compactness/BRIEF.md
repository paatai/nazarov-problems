Curated by Paata Ivanisvili

# N233: polynomials with random sparse spectrum. Plan for a positive answer by compactness

Written Tuesday 29 December 2026, about 4 PM PT, by the coordinator. [checked] = I verified it; [heuristic] = not verified.

## 0. Question and state
Nazarov's problem 5: 1/2 < p < 1, A = A_n a random subset of {1,…,n} with n^p elements. Is there F > 0, independent of n, such that with probability ≥ 0.99: ∫_E|P|² ≥ F(|E|)∫_T|P|² for all P with spectrum in A_n and all measurable E?
Sheet: `problems/N233-*/problem.tex`. New since the sheet: `targets/sidon-spectra-uniform/` (both checks passed): a uniform Zygmund theorem for spectra with bounded Sidon constant, for every finite union of independent sets with a constant that depends only on the number of
independent sets (so (D_β) holds for all β > 0); so polynomials with at most c·log n terms are settled. Open: more than C log n terms, sets E that depend on A_n. Read Sections 3–5 of `targets/sidon-spectra-uniform/blind_reconstruction_A.md` (dimension bound, limit objects, small shifts); the plan below reuses them.

## 1. Reduction to compactness of an operator [checked, but write it out again]
Suppose the answer is no. Take n_i → ∞, sets A_i = A_{n_i} with every property that holds with probability close to 1, P_i with spectrum in A_i, ‖P_i‖_2 = 1, E_i with μ(E_i) ≥ m and ∫_{E_i}|P_i|² → 0. Form the limit objects along an ultrafilter: 𝓗 = limit of the spaces L²_{A_i}, sets Z = (Z_i), V(Z) = {f ∈ 𝓗 : f = 0 on Z}.
Section 5 of the file above (small shifts, connectedness of T) shows V(E) = {0}, a contradiction, as soon as **dim V(Z) < ∞ for every Z of positive measure**.
Let φ = 1_Z. Split φ = φ_str + φ_unif, φ_str = the projection of φ to the closed span of the internal characters e_r, r = (r_i) (this is a conditional expectation, so 0 ≤ φ_str ≤ 1), φ_unif has only "zero" Fourier coefficients: for every ε all |φ̂_i(r)| < ε outside a bounded number of r.
 (a) *Structured part.* A_n is a Λ(q) set for some q > 2 with uniform constants (Bourgain), so φ_str may be replaced by a trigonometric polynomial with a bounded number of terms, spectrum Q. With high probability, for every Q of N elements all but C(N,p) elements of A lie in components of size ≤ v_0 = ⌊1/(1−p)⌋ of the graph {a−a′ ∈ Q} on A
 (union bound: K disjoint components of size v > 1/(1−p) have expected number ≤ n^{N+K−(1−p)vK}). On polynomials with at most v_0 terms Turán's lemma gives the lower bound. So P_Aφ_strP_A ≥ c(p,m) > 0 on a subspace of finite codimension.
 (b) *Uniform part.* If **(C)** the operator P_Aφ_unifP_A is compact on 𝓗, then dim V(Z) < ∞ and the answer to the question is YES.
Finite form of (C): for all δ there are ε, M such that with high probability for every φ with ‖φ‖_∞ ≤ 1 the matrix (φ̂(a−a′)·1[|φ̂(a−a′)| < ε])_{a,a′ ∈ A} has at most M singular values ≥ δ (one may even assume that φ = 1_Z with Z a level set of polynomials with spectrum in A).

## 2. What supports (C)
1. *Rows.* With high probability, for every sequence p_r ≥ 0, Σp_r ≤ 1, p_r ≤ ε(δ)²: #{a ∈ A : Σ_{r: a+r ∈ A}p_r ≥ δ} ≤ M_0(δ,p). [checked: otherwise there are b_1,…,b_M ∈ A and N ≫ M elements r with b_i−r ∈ A for ≥ δMN/2 pairs; every bounded subset Y ⊂ A has rank ≥ (1−p−o(1))·#Y; so the set E = {b_i−r} has ≤ CN elements, is Sidon with a bounded constant,
 and many differences b_i−b_j are popular differences of E; the set of the popular differences is contained in the span of boundedly many elements (Chang's argument, only L^{1+} or subgaussian bounds are used), so M is bounded.]
2. *Reformulation.* (C) says: if u_i, v_i (i ≤ M) are orthonormal in L²_A, then (1/M)Σu_iv̄_i is close in L¹ (against bounded φ) to the part with large Fourier coefficients, when M is large, uniformly in n: a law of large numbers for M-tuples. For spectra with bounded difference multiplicity R it is the Hilbert–Schmidt estimate Σ_{a≠a′}|φ̂(a−a′)|² ≤ R.
3. *Counting.* An additive configuration of 2Ms elements of A with ϱ independent relations has probability about n^{−ϱ}; it occurs in A only if ϱ ≤ p·2Ms. A failure of (C) at the level s (flat vectors with s coefficients) forces many additive quadruples a−d = a′−d′ with d, d′, a, a′ in different blocks and no popular differences. Claim to prove [heuristic]: **(Struct)** if every subset Y of S has rank ≥ β#Y
 and φ̂ ∈ ℓ², ‖φ̂‖_2 ≤ 1, ‖φ̂‖_∞ ≤ ε(δ,β), then (φ̂(a−a′))_{a,a′∈S} has at most M(δ,β) singular values ≥ δ. (For S = {x_i+y_j : (i,j) ∈ graph} it is true: a graph of bounded arboricity has o(s²) four-cycles unless two vertices have ≥ cs common neighbours.)
4. *Three ranges of s.* (i) s ≤ c log n: (Struct). (ii) log n ≤ s ≤ n^{σ_0}: a union bound over the relations, or sampling: keep s′ = c log n random elements of each block and multiply φ̂ by s/s′ on the surviving differences; the ℓ² norm stays bounded if no difference is popular. (iii) s ≥ n^{σ_0}: here the positive majorant is useless (spikes: for c ≡ const the polynomial has a peak at 0,
 fourth moments are unbounded for p > 1/2), but peaks sit on sets of small measure because of the Λ(q) property, q > 2; use the boundedness of φ, or decoupling (A split into independent parts) and the methods of Bourgain and Talagrand for suprema over the coefficient ball. For a fixed φ the matrix Bernstein inequality already gives (C) with probability 1 − n^{−K} (item (vii) of the sheet).
5. Instead of (C) for all Z it is enough to treat the largest zero sets Z[V] of finite-dimensional spaces V ⊂ 𝓗, or to show directly a *central limit theorem*: for every c with small max|c_a| the law of P_c is close to that of (Σ_j|Q_j(y)|²)^{1/2}·(complex Gaussian), y in a torus of bounded dimension, Q_j polynomials with at most v_0 terms [heuristic; it would give the answer YES at once].

## 3. Also possible: a counterexample
A negative answer needs polynomials with ≫ log n terms, small on a set of measure m, whose terms are not a union of few independent sets. Spectra X+B with |B| = b occur in A_n only for b ≤ 1/(1−p) (if X is large). I found no candidate.

## 4. Deliverable
A proof of (C) (or of a version that suffices for the question), or a counterexample; at least (Struct) and the range s ≤ n^{σ_0} with complete proofs, and a precise statement of what is missing. Rules: `targets/NINETEENTH_PASS_BRIEF.md`.
