Curated by Paata Ivanisvili

# Blind statements A2 — target mps-critical-length (N138), second part

Hand out only after blind_statements_A.md is finished. Self-contained; no hint of the proof.

Notation: e(x) = e^{2πix}; I_L = [-L/2, L/2]; ⌊x⌋ the integer part. For L, A, B > 0 let 𝒲_L(A, B) be the set of functions φ ∈ L^∞(R)
with φ = 0 a.e. outside I_L, ‖φ‖_∞ ≤ A, and |φ̂(y)| ≤ B|y|^{-3/2} for all real y ≠ 0, where φ̂(y) = ∫ φ(t) e(yt) dt.
A finite real set λ_1 < … < λ_N is 1-separated if λ_{j+1} - λ_j ≥ 1 for all j.

**R3.** Let L, A, B, η > 0. There is c > 0 depending only on L, A, B, η with the following property. Let λ_1 < … < λ_N be 1-separated, let
|u_j| = 1 for 1 ≤ j ≤ N, let φ_0, φ_1, φ_2, … ∈ 𝒲_L(A, B), put m(j) = ⌊log_2 j⌋, and suppose that

    Re( ū_k Σ_{j=1}^N (u_j/j) φ̂_{m(j)}(λ_k - λ_j) ) ≥ η/k   for all 1 ≤ k ≤ N.

Then for all b_1, …, b_N ≥ 0,  ∫_{-L/2}^{L/2} | Σ_{k=1}^N b_k ū_k e(λ_k t) | dt ≥ c Σ_{k=1}^N b_k/k.

**R4.** Let L = 1 and A, B, η > 0. There is N_0 = N_0(A, B, η) such that for every N ≥ N_0, with λ_j = j and u_j = (-1)^j (1 ≤ j ≤ N), the
displayed hypothesis of R3 fails for every choice of φ_0, φ_1, … ∈ 𝒲_1(A, B).

Task: prove or refute R3 and R4, then compare with constructor_A.md, §4.2 and §5.1.
