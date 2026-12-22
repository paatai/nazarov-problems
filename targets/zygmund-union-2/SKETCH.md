Curated by Paata Ivanisvili

# SKETCH, target zygmund-union-2 (N132; backup N127 (i)); 22 December 2026, started 04:06 PT, this version 04:50 PT

Main problem: N132 (union of two Zygmund spectra). Notation of `paper/zygmund-union`: R(Λ), C(E,Λ), U_R, Φ_R(m), T_E = P_Λ χ_E P_Λ,
A_i = P_{Λ_i} χ_E P_{Λ_i} = mI + Q_i (‖Q_i‖²_HS ≤ R m(1−m)), cross compression X = P_{Λ_2} χ_E P_{Λ_1}.

## Idea 1 (new, elementary): χ_E is a projection, so T_E ≥ T_E²  ->  the question lives on sets of measure ≤ 1/2
The (1,1) block of T_E − T_E² = P_Λ χ_E P_{Λ^c} χ_E P_Λ ≥ 0 gives X*X ≤ A_1 − A_1². Off the span of the eigenvectors of Q_1 with
|eigenvalue| > η (dimension ≤ R/(4η²)) this is ≤ m(1−m) + 3η. A bad function needs ‖Xg‖ ≈ m‖g‖ (Cauchy–Schwarz on E), and m² > m(1−m)
iff m > 1/2. So for μ(E) > 1/2 the counting hypothesis (N2) of Nazarov's scheme holds with N, K depending only on R and μ(E).
Nazarov's expansion, with the shift chosen so that the intersected sets keep measure > 1/2, then gives
   CLAIM A: Φ_R(m) < ∞ for every m > 1/2 (bound depending only on R and m).
Equivalently: μ{|f| < δ‖f‖} ≤ 1/2 + ε with δ = δ(R, ε), for all f with spectrum in a union of two Zygmund spectra.
For three or more spectra positivity gives nothing (the cross block need not have symmetric spectrum); two spectra are special.
Status: proof to be written in constructor_A.md.

## Idea 2 (the borderline m = 1/2): rigidity
At m = 1/2 a bad configuration needs χ_E g ∈ L²_Λ, i.e. σg ∈ L²_{Λ_2} for σ = 2χ_E − 1 = ±1 and g in a large subspace of L²_{Λ_1}. Then
g_i ḡ_j = k_i k̄_j with k_i = σ g_i: in the exact case with R = 1 and generic coefficients this forces Λ_2 ⊃ (translate of a large part of
Λ_1), which is the bounded translate case. Approximate version not done.

## Idea 3 (counterexample direction): what a counterexample needs
(a) heavy cross differences carrying Fourier mass of χ_E (HS count Σ_r ρ_12(r)|χ̂_E(r)|² ≥ N m²/2); (b) by Claim A, sets of measure ≤ 1/2;
(c) in the cube model {0,…,n−1}^r, linearly separated unions satisfy a power small-ball bound by N127 (6b) (λ_4 ≤ C(R)), so a
counterexample must have many pairs at small Hamming distance; (d) Hilbert cubes of dimension k cannot be split into two sets with
R < c 2^k (expander mixing in the half-cube), so the product mechanism is excluded; progressions have bounded length.
Gaussian heuristic for displaced copies B = {a + i(a)}: smallness on a set of measure m forces Re ν̂ ≥ 1 − δ on that set for the
distribution ν of displacements, impossible for δ < c m². No mechanism found.

## Idea 4 (two dissociate spectra)
Each dissociate set has R ≤ 2 (a 3rd representation forces a 4-term progression); the union is Sidon (Drury). In the cube model with
D_1 independent the question is a Steinhaus small-ball problem and holds. General case not done; it is contained in the open question
"uniform C(E) for Sidon sets" (N127 NOTE 2.8).
