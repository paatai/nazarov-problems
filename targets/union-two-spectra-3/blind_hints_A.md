Curated by Paata Ivanisvili

# Hints (level 2) for the blind reconstruction, target union-two-spectra-3 (problem N132)
Use only if the statements alone (blind_statements_A.md) do not lead to a proof. No proofs here.

General: it is enough to bound, for finite Λ and all E′ with μ(E′) = m′ < m, the number of eigenvalues below a constant of the compression of χ_{E′} to L²_Λ (then use small shifts, as in the
proof of Theorem 1.1 of `paper/zygmund-union-large-sets`). If there are many small eigenvalues, average over the eigenfunctions γ_1,…,γ_N: the matrix ρ = N^{−1}Σγ̂_i⊗conj γ̂_i satisfies Σ|ρ(λ,λ′)|² = 1/N, so
every part of an averaged product whose frequencies have at most R representations has norm ≤ (R/N)^{1/2}.

S1: with S_j the projection onto Λ^(1)∪…∪Λ^(j) look at N^{−1}ΣP_jγ_i·conj(S_jγ_i), which is small on E if N^{−1}Σ|S_jγ_i|² is; its constant term is the mass of Λ^(j); start with j = J. One needs a lemma on
trigonometric polynomials H that are small on E and have negative frequencies in at most D dyadic intervals: Ĥ(0) is small. For D = 0 this is Jensen's formula. For D ≥ 1 extend H to the upper half-plane,
use the theorem on two constants at the height 1/W, −W the lowest scale, and then a smooth mean over a longer interval.
S2, S3: g = −1/2 up to a small error on E, |g| ≤ 1/2 up to a small error everywhere, ∫g = 0. Test with a Fejér kernel of order 2 in the variable −2g.
S4: compare averages of f_i(x+t)·conj f_j(x) and of h_i(x+t)·conj h_j(x), f_i = P_{Λ_1}γ_i, h_i = P_{Λ_2}γ_i, with the help of the function 1−2χ_E.
S6: in F_p³ take the curves (s,λs,λs²) and (−t,λt,λt²) for all λ ≠ 0; all differences lie on one surface. Lift to ℤ³ and then to ℤ, with far shifts for different λ.
S7: choose a random point of K; apply a homomorphism to ℝ; use Bessel's inequality.
S10: the same extension to the upper half-plane as for S1, at the height 1/L, but with one mean over an interval of length Y/L, Y large depending on δ; then Jensen's formula.
