# exp-sum-zeros — Constructor A

Mechanism: Jensen / argument principle / Turán-type lemmas / extremal examples, plus (new) a random-matrix
representation of the zero condition (HCIZ integral). Statement attacked: (P′) of NOTE.md §2,
N_p(D(z_0,r)) ≤ (n−1) + r/δ for p ∈ 𝓔_n (|λ_k| ≤ 1). Status: IN PROGRESS (save 3).

Notation: Λ = {λ_1,…,λ_n} distinct, c_k ≠ 0 (WLOG), Λ also denotes diag(λ_1,…,λ_n), λ̄ = (1/n)Σλ_k.
N_f(D) = zeros of f in the open disc D with multiplicity. Δ(x) = ∏_{i<j}(x_j − x_i). U is a Haar-distributed
n×n unitary, d = d(U) = diag(UΛU*) ∈ ℂ^n, d_j = Σ_k |U_{jk}|² λ_k (a convex combination of the λ_k, so |d_j| ≤ 1).
For a multiset x = (x_1,…,x_n): x̄ = mean, s(x) = ((1/n)Σ|x_j − x̄|²)^{1/2} (RMS spread).

## Summary of claims (details below)

| id | statement | tag |
|----|-----------|-----|
| A1 | n = 2: N ≤ ⌈2r/π⌉; (P) holds for n = 2 iff δ ≤ π/2 | [proved] (elementary) |
| A2 | collinear Λ: N ≤ (n−1) + 2r/π | [proved] (Langer's lemma = P005 Lemma 1.3, plus a rotation) |
| A3 | N ≤ (n−1) + (2r/π) ℓ(Λ), ℓ(Λ) = length of a shortest polygonal path through Λ ≤ 6√n + 8; so (P′) holds with δ = π/(2L) for all spectra lying on a curve of length L (δ = 1/4 for Λ ⊂ unit circle) | [proved modulo the cited Khovanskii–Yakovenko Rolle lemma for the Voorhoeve index; known result] |
| A4 | N ≤ [(n−1) log(2e(K+1)) + (K+1) r]/log((K²+1)/(2K)) for every K > 1; hence (1+ε)(n−1) + C(ε) r; hence (P) holds for all l ≥ εn with δ = δ(ε) | [proved] (re-optimisation of P005 Lemma 4.2's proof) |
| A5 | HCIZ criterion: a multiset x_1..x_n lies in the zero multiset of some p ∈ 𝓔_n(Λ), p ≢ 0, iff Φ_Λ(x) := E exp(i Σ_j x_j d_j) = 0 | [proved] (HCIZ formula + analytic continuation; formula checked by Monte Carlo) |
| A6 | RMS-Hayman: if s(x) ≤ ε_* then Φ_Λ(x) ≠ 0, i.e. no p ≢ 0 vanishes on x | [conditional on the cited concentration inequality on U(n)] |
| A6′ | (n−1)-fold zero: if p ≢ 0 has a zero of order ≥ n−1 at a, then N_p(D(a,R)) ≤ (n−1) + eR for every R > 0; in particular no other zero in D(a, 1/e); and (elementary, Dirichlet/Gamma representation) no other zero in D(a, c_0√n) for n ≥ n_0 | [proved] (first part); second part: proof written below, constants to be audited |
| A7 | Repulsion near a tight cluster: if n−1 of the zeros have RMS spread s_a ≤ ε_1 about their centroid ā, then N_p(D(ā,R)) ≤ (n−1) + eR + C_1 for all R, and no other zero in D(ā, √n·(ε_*² − s_a²)^{1/2}) | [conditional on the same citation] |
| A8 | Numerics: (i) convex winding certificates (no counterexample found, weak test); (ii) after an (n−1)-fold zero the next zero is at distance ≈ 0.6n–1.4n (all tested spectra), exactly j_{(n−1)/2,1} ≈ n/2 for the two-point spectrum {±1}; (iii) HCIZ formula checked | [numerical] |
| A9 | Smallest missing lemma: uniform excess at unit scale, sup_{n,p} [N_p(D(0,1)) − (n−1)] < ∞ (necessary for (P)); HCIZ form: a lower bound for |Φ_Λ| at a pivot set when the zeros are spread | open |

---

## A1. n = 2 [proved]

p = c_1e^{iλ_1z} + c_2e^{iλ_2z}, c_1c_2 ≠ 0. Zeros: e^{i(λ_1−λ_2)z} = −c_2/c_1, i.e. z ∈ z_* + hℤ·u with
h = 2π/|λ_1−λ_2| ≥ π (since |λ_1 − λ_2| ≤ 2) and u a unit vector; all zeros simple. A line meets the open disc
D(z_0,r) in an open segment of length ≤ 2r, which contains at most ⌈2r/h⌉ ≤ ⌈2r/π⌉ points of a progression with
step h. For (P): radius δl gives N ≤ ⌈2δl/π⌉ ≤ l iff δ ≤ π/2. Sharpness: p = sin z (λ = ±1) has zeros 0 and π in
D(π/2, δ) whenever δ > π/2, violating l = 1. ∎

## A2. Collinear spectra [proved; classical]

Langer's lemma (P005 = Nazarov 1993, Lemma 1.3, proof read in the draft): if 0 = μ_1 < … < μ_n = μ are real and
q(w) = Σ c_k e^{iμ_k w} ≢ 0, then q has at most (n−1) + μh/(2π) zeros in any open vertical strip of width h.
(Proof: argument principle on a tall rectangle; the horizontal edges contribute → 0 and → μh; on a vertical
segment Im(ξ̄ q) is a real exponential sum in t with n terms, hence has ≤ n−1 real zeros, so the argument
increment is ≤ π(n−1) on each lateral edge.)
If Λ ⊂ {μ_0 + e^{iα}t : t ∈ [0, μ]} (μ ≤ 2), then e^{−iμ_0 z}p(z) = q(e^{iα}z) with q as above; the disc D(z_0, r)
is mapped to a disc of radius r, which lies in an open vertical strip of width 2r. Hence
N_p(D(z_0,r)) ≤ (n−1) + 2rμ/(2π) ≤ (n−1) + 2r/π. So (P′), hence (P), holds with δ = π/2 for collinear
spectra; sharp by A1. ∎

## A3. Path-length bound (Khovanskii–Yakovenko) [proved modulo one cited lemma; known]

Voorhoeve index: for a circle Γ and f holomorphic near Γ without zeros on Γ, V_Γ(f) = (1/2π)∫_Γ |d arg f|.
- (V1) N_f(interior) ≤ V_Γ(f) (argument principle).
- (V2) V_Γ(fg) ≤ V_Γ(f) + V_Γ(g).
- (V3) V_Γ(e^{iμz}) = 2r|μ|/π for a circle of radius r (arg e^{iμz} = Re(μz) + const, and
  ∫_0^{2π} r|μ||sin(θ+β)| dθ = 4r|μ|).
- (V4) [cited: Khovanskii–Yakovenko, "Generalized Rolle theorem in ℝ^n and ℂ", J. Dynam. Control Systems 1996,
  Rolle lemma for the Voorhoeve index; hypothesis: Γ the boundary of a convex domain, f, f′ zero-free on Γ]
  V_Γ(f) ≤ V_Γ(f′) + 1. **Audit item: hypotheses and the exact constant 1 to be checked against the source.**

Proof of A3. Order Λ as λ_1,…,λ_n. Put g_1 = e^{−iλ_1z}p = Σ_k c_k e^{i(λ_k−λ_1)z} and inductively
g_{j+1} = e^{−i(λ_{j+1}−λ_j)z} g_j′, so g_j = Σ_{k≥j} c_k^{(j)} e^{i(λ_k−λ_j)z} with c_k^{(j)} = c_k ∏_{m<j} i(λ_k−λ_m) ≠ 0,
and g_n is a non-zero constant. Choosing a radius r′ ↑ r avoiding the (countably many) zeros of all g_j and g_j′ on
the circle, (V1)–(V4) give
N_p(D(z_0,r′)) = N_{g_1} ≤ V(g_1) ≤ V(g_1′) + 1 ≤ V(g_2) + 2r′|λ_2−λ_1|/π + 1 ≤ … ≤ (n−1) + (2r′/π) Σ_{j<n} |λ_{j+1} − λ_j|,
and letting r′ ↑ r gives the bound for the open disc.
Path length: put Λ ⊂ [−1,1]², cut into m = ⌈√(n/2)⌉ horizontal strips of height h = 2/m and visit strip by strip,
alternating the x-direction; within strip j the cost is ≤ 2 + h(n_j − 1), each transition ≤ 2 + 2h, so
ℓ(Λ) ≤ 4m + hn + 2 ≤ 2√2·√n + 4 + 2√2·√n + 2 ≤ 6√n + 8. Spectra on a curve of length L: ℓ(Λ) ≤ L. ∎
Remark (why this route stops at √n): every elimination scheme of this type removes one exponential per
differentiation and pays the frequency shift; the total shift is a path through Λ, which is ≳ √n for spectra
spread over the disc. See NOTE.md §5.

## A4. (1+ε)(n−1) [proved]

Nazarov's proof of P005 Lemma 4.2 (draft lines 4642–4677) gives, for any disc D_r ⊂ D_R with the same centre and
λ = max|λ_k| ≤ 1, from the interval Turán lemma on the segments z_0 + t ζ, t ∈ [−r, R], and the Blaschke factors
of the zeros in D_r:
N ≤ [(n−1) log(4e(R+r)/(2r)) + (R+r)] / log((R²+r²)/(2rR)).
With R = Kr this is the displayed bound. Since log(2e(K+1))/log((K²+1)/(2K)) → 1 as K → ∞, for every ε > 0
there is K(ε) with N ≤ (1+ε)(n−1) + C(ε) r, C(ε) = (K+1)/log((K²+1)/(2K)) (e.g. ε = 1: K = 25,
N ≤ 2(n−1) + 10.3 r). Consequence for (P′): N ≤ (n−1) + r/δ as soon as ε(n−1) ≤ r(1/δ − C(ε)); taking
δ ≤ 1/(2C(ε)) this holds whenever r ≥ 2εδ(n−1), i.e. l = r/δ ≥ 2ε(n−1). Together with Hayman (l = 1) the open range
is 2 ≤ l ≤ εn for every fixed ε (with δ depending on ε). Choosing K ≍ n/r instead gives
N − (n−1) = O((n + r)/log(2 + n/r)). ∎

## A5. HCIZ criterion [proved]

HCIZ: for Hermitian A, B with eigenvalues a, b, ∫_{U(n)} e^{tr(AUBU*)} dU = (∏_{p=1}^{n−1} p!) det[e^{a_ib_j}]/(Δ(a)Δ(b)).
For diagonal A, B both sides are entire in (a,b) ∈ ℂ^{2n} after removing the removable singularities on the right
(the left side is E exp(Σ_{ij} a_i b_j |U_{ij}|²)), so the identity holds for complex a, b. With a = ix, b = λ:
  det[e^{iλ_k x_j}]_{j,k} = Δ(ix) Δ(λ) Φ_Λ(x) / ∏_{p<n} p!,   Φ_Λ(x) = E exp(i Σ_j x_j d_j).
(Monte Carlo check, code_A/hciz_check.py, n = 4, 5, complex x and λ: agreement to 1e−3 with 2·10^5 samples.)
For distinct x_j and distinct λ_k, Δ(ix)Δ(λ) ≠ 0, so p ∈ 𝓔_n∖{0} vanishing at x_1..x_n exists iff the matrix is
singular iff Φ_Λ(x) = 0. For a multiset x with multiplicities, det[e^{iλ_k x_j}]/Δ(x) extends continuously to a
non-zero multiple of the confluent determinant (rows (d/dz)^q e^{iλ_k z}/q! at each point, q < multiplicity), while
Φ_Λ is entire and symmetric; hence the same criterion holds with multiplicities. ∎
Remarks. (a) Φ_Λ(x) = e^{i n x̄ λ̄} E e^{iY}, Y = tr(W U Λ U*) with W = diag(x − x̄) (tr W = 0), and Y = tr(W U (Λ−μ) U*)
for every μ ∈ ℂ. (b) EY = 0 and E|Y|² = ‖x − x̄‖² ‖λ − λ̄‖²/(n²−1) (Weingarten: E|U_11|⁴ = 2/(n(n+1)),
E|U_11U_12|² = 1/(n(n+1)), E|U_11U_22|² = 1/(n²−1); all terms but the last cancel because Σ(x_j−x̄) = Σ(λ_k−λ̄) = 0).
So E|Y|² ≤ n² s(x)²/(n²−1). (c) |Y(U) − Y(V)| ≤ 2‖W‖_HS ‖Λ‖_op ‖U − V‖_HS ≤ 2√n s(x) ‖U − V‖_HS.

(A6–A9 details: next save.)
