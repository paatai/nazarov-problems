Curated by Paata Ivanisvili

# Note for constructor B: what transfers from `constructor_A.md` to different weights

Your notation: β_j = 1/p_j′, Σ_{j=1}^{m+1}1/p_j = 1, Σβ_j = m, Πσ_j^{β_j} = 1, K_R = Π_j⟨σ_j⟩_R^{β_j}, K = sup K_R; f_j = φ_jσ_j, ‖f_j‖ := ‖φ_j‖_{L^{p_j}(σ_j)}; the form Σ_R|R|Π_{j=1}^{m+1}⟨f_j⟩_R. N = norm of the family (F1). Below H_R, E_R ⊂ R, the H_R are disjoint, |H_R| ≥ c|R|.

**1. Decay inside one class (Lemma 3 there).** Let u_R = |R|Π_j⟨σ_j⟩_R. Then u_R = K_RΠ_jσ_j(R)^{1/p_j}. Let 𝒞 be an η-thin family of cubes with 2^l ≤ K_R < 2^{l+1}. If R_i ∈ 𝒞 are the maximal cubes strictly inside R_0 ∈ 𝒞, then Σ_iu_{R_i} ≤ C(Cη)^κu_{R_0}, κ = min(1,min_jm/(p_j−1)) > 0. So for small η, Σ_{R∈𝒞}u_R ≤ 2Σ_{R maximal in 𝒞}u_R.
*Proof.* Let x_{j,i} = σ_j(R_i)/σ_j(R_0). As K_R = |R|^{−m}Π_jσ_j(R)^{β_j}, Π_jx_{j,i}^{β_j/m} ≤ 2^{1/m}|R_i|/|R_0|, so Σ_iΠ_jx_{j,i}^{β_j/m} ≤ 2η. And u_{R_i}/u_{R_0} ≤ 2Π_jx_{j,i}^{1/p_j} = 2(Π_jx_{j,i}^{β_j/m})^κΠ_jx_{j,i}^{1/p_j−κβ_j/m}; the last exponents are ≥ 0 (β_jp_j = p_j−1) and have the sum 1−κ. Hölder's inequality with Σ_ix_{j,i} ≤ 1. ∎
*Use:* if the principal cubes of all m+1 functions are fixed on a group of cubes, only the maximal cubes of each class matter; these are disjoint. So the function with the smallest principal cube F_{j_1}(R) gets *free random signs*: |Σ_Rε_Rc_{F_{j_1}(R)}1_R| ≤ Cφ_{j_1}^*.

**2. Two signs (Lemma 4 (C1) there).** For every pair i ≠ k in {1,…,m+1} (the point x is the point number m+1) one operator of (F1), or a difference of two of them, has the kernel (y_i−y_k)_1|…|^{−mn−1}; its sign does not depend on the other m−1 points. Let A_R, B_R ⊂ R be separated in the direction e_1 by ≥ cℓ(R), a_R, b_R ≥ 0. With the *same* signs in f_i^ε = Σε_R(±a_R)σ_i1_{A_R} and f_k^ε = Σε_Rb_Rσ_k1_{B_R} all terms of the expectation are ≥ 0, and
 Σ_R|R|·a_R⟨σ_i1_{A_R}⟩_R·b_R⟨σ_k1_{B_R}⟩_R·Π_{j≠i,k}⟨f_j⟩_R ≤ CN𝔼(‖f_i^ε‖‖f_k^ε‖)Π_{j≠i,k}‖f_j‖, f_j ≥ 0 arbitrary.
In particular, put function i on the hidden set H_R (disjoint, so free) and let function k have free signs on its heavy part, separated from H_R. By duality
 (C_i) Σ_R(Π_{j≠i}⟨f_j⟩_R)^{p_i′}σ_i(H_R) ≤ C(NΠ_{j≠i}‖f_j‖)^{p_i′}.

**3. Hölder on the hidden sets.** |H_R| ≤ Π_iσ_i(H_R)^{β_i/m}. If (C_i) holds for all i = 1,…,m+1 (with the same H_R), then
 Σ_R|R|Π_j⟨f_j⟩_R ≤ CΣ_RΠ_i[Π_{j≠i}⟨f_j⟩_R·σ_i(H_R)^{1/p_i′}]^{1/m} ≤ CN^{1+1/m}Π_j‖f_j‖,
because Σ_i1/(mp_i′) = 1. With a_R = σ_{i}(H_R)/σ_{i}(R) as parameters one gets the bounds with K as in Propositions 2, 3 there.
*What is missing for different weights:* 1. gives free signs only for one function k = j_1. So (C_i) is free for i ≠ j_1. For i = j_1 one needs a second function with free signs (in the case of equal weights there is one, because φ_1 = … = φ_m: this is why (T2) is short), or a lower bound for |T^{*j_1}(f_j, j ≠ j_1)| on H_R without signs.

**4. The case without a second free function.** (a) If two of the functions have heavy parts in R that are separated in the direction e_1: signs with the packing constant, loss (chain length)^{1/2}. (b) Otherwise all masses lie in a slab {|x_1−t| < εℓ}. Lemma 6 there: if R is not bad (the averages of the f_j over 2^kR̂ are ≤ K_02^{ck}⟨f_j⟩_R), then for one of two distances d_1 ≫ d_2 from the slab the function T^{*i}(f_j, j ≠ i) is ≥ cΠ_{j≠i}⟨f_j⟩_R on *both* sides at this distance. For m+1 functions at once take m+2 distances: each function excludes at most one of them. So a common H_R ⊂ R exists, and there is no conflict of signs between the far parts. Bad cubes: Lemma 2 there (dilated sums cost the factor k+1); the proof works for different functions.

**5. Family (F2).** Already for equal weights and p ≥ 2 the power 1+1/(m+1) of the norm is lost (Theorem 2 there), more than 1+1/(2m). In the example w has a Cantor core and σ has the peaks at the centres of symmetry. The upper bound uses in addition the square function (3.9) and Hölder's inequality with three or four factors.
