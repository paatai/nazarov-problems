Curated by Paata Ivanisvili

# Second reading of Propositions A and B of `audit_hostile_A.md` (N133)

**STATUS: DRAFT, NOT FINAL. No verdict yet.** Sections 1 and 2 were written before the auditor's proofs were opened; only the statements (lines 59–62 and 81–84), the definition of D_ηF (line 56) and the sheet N133 had been read.

Notation of the sheet: L²_Λ, R(Λ), C(E,Λ), v_s = f(·+s), H_j = 𝕋∖P_j. Facts used from the sheet: (F1) for |E′| > 0 there is V ⊂ L²_Λ, dim V ≤ 4R/|E′|, with ∫_{E′}|g|² ≥ ½|E′|‖g‖² for g ⊥ V (Step 4); (F2) the local estimate of Step 1; (F3) the bathtub reduction to arc-sets; (F4) log C(J,Λ) ≤ CR/|J| for an arc J ((a) with K = 1); (F5) ‖g‖_4² ≤ (1+R)^{1/2}‖g‖_2² for g ∈ L²_Λ (Zygmund).

## 1. Own proof of Proposition B

(i) ⇒ (iii): ∫_{D_ηF}|f|² ≤ ‖f‖² ≤ C(F,Λ)∫_F|f|².

(iii) ⇒ (i). By (F3) let E = F be an arc-set, F ≠ 𝕋. For x ∈ F, not a right end point, let r(x) ∈ (0,½] be the largest number with |[x,x+t]∖F| ≤ (η/2)t for 0 < t ≤ r(x).
*(1) [x,x+r(x)/2] ⊂ D_ηF up to the point x.* For y = x+t, 0 < t ≤ r(x)/2, use the scale s = t: |[y−t,y]∖F| ≤ (η/2)t, and |[y,y+t]∖F| ≤ |[x,x+2t]∖F| ≤ ηt.
Let r_0 be a median of r on F: r ≥ r_0 on a set of measure ≥ ½|F|, and r ≤ r_0 on a set of measure ≥ ½|F|. Put G = D_ηF∪F; by (iii) ∫_G|f|² ≤ exp(A_R|F|^{−β})∫_F|f|².
*(2) Relations.* G_1 = ∪{[x,x+r(x)/2] : r(x) ≥ r_0} is contained in G up to a null set, |G_1| ≥ ½|F|, and its components have length ≥ r_0/2. For s_0,…,s_n ∈ [0,r_0/4] the set E′ = ∩(G_1−s_k) contains the left half of every component, so |E′| ≥ ¼|F|, and with n = ⌊16R/|F|⌋ and (F1) some unit combination of the v_{s_k} has norm² ≤ κ² = C(n+1)²∫_G|f|². So (F2) can be used for G with δ = r_0/16.
*(3) Gain.* If r_0 = ½, then G_1 contains an arc of length ¼, and (F4) finishes the proof at the cost exp(CR). Let r_0 < ½ and x with r = r(x) ≤ r_0. By maximality |[x,x+r]∖F| = (η/2)r. Let U be the union of the arcs J, |J| ≤ δ, |J∩F| ≥ ½|J|. Either U ⊃ [x,x+r]∖F, or some arc in [x,x+r] of length r/16 has less than half of its measure in F; the arc [x,x+r/16] has at least half of it in F, so by continuity some arc of length r/16 in [x,x+r] has exactly half. In both cases |(U∩[x,x+r])∖F| ≥ min(η/2, 1/32)r. By Vitali's lemma |U∖F| ≥ cη|F|.
So ∫_{F∪U}|f|² ≤ exp(A_R|F|^{−β}+CR/|F|)∫_F|f|² (first for a finite union of arcs with half of the gain), and the measure grows by the factor 1+cη. Iterate: Σ_j(1+cη)^{−jβ} ≤ C/η because β ≥ 1. This gives B_R = (C/η)(A_R+R). ∎

## 2. Own proof of Proposition A, without the last hypothesis

*Claim.* The conclusion holds if Σρ_j ≤ 1, max ρ_j ≤ c₀/n and d₁ ≤ c₀μ. (The condition n·#{g ≤ n : g | Q} ≤ c₀Q is not used. Note Q ≥ 1/ρ_j ≥ n/c₀.)

**2.1 Linear algebra.** *Let v_0,…,v_{s−1} be vectors in a Hilbert space such that any n+1 of them have a unit combination of norm ≤ κ. Then there are numbers π_t ≥ 0 and vectors w_t with v_t = Σ_{i<s}b_i^{(t)}v_i+w_t, Σ_i|b_i^{(t)}|² = π_t, Σ_tπ_t ≤ n, Σ_t‖w_t‖² ≤ (n+1)²κ²s.*
Proof. Let λ_1 ≥ … ≥ λ_s be the eigenvalues of the Gram matrix 𝒢, e_k their elementary symmetric functions. For |J| = n+1 some coefficient of the unit combination has modulus ≥ (n+1)^{−1/2}, so det 𝒢_J ≤ (n+1)κ²det 𝒢_{J∖i} for some i ∈ J. Summing over J: e_{n+1} ≤ (n+1)κ²s·e_n. Also (n+1)e_{n+1} = Σ_{|A|=n}λ_AΣ_{k∉A}λ_k ≥ e_nΣ_{k>n}λ_k. So Σ_{k>n}λ_k ≤ (n+1)²κ²s (if e_n = 0, the left side is 0). Let Π be the projection of ℂ^s onto the span of the first n eigenvectors, Tb = Σb_iv_i, b^{(t)} = Πe_t, w_t = T(1−Π)e_t. Then Σ_t‖Πe_t‖² = n and Σ_t‖w_t‖² = tr((1−Π)𝒢(1−Π)) = Σ_{k>n}λ_k. ∎
By Chebyshev's inequality at least ¾ of all t satisfy π_t ≤ 8n/s and ‖w_t‖² ≤ 8(n+1)²κ². So such a t exists in the first half and in the second half of [0,s).

**2.2 Blocks.** Divide {1,…,L} into consecutive blocks with Σρ_j ≤ 2c₀/n in each block and at most 1+n/c₀ blocks (possible because ρ_j ≤ c₀/n). Consider the block a ≤ j ≤ b; Δ = d_{b+1}, D = d_a = NΔ, H = H_a∪…∪H_b, P_> = P_{b+1}∩…∩P_L. H is D-periodic and a union of Δ-cells with density ρ ≤ 2c₀/n; P_> is Δ-periodic. Suppose that an interval I⁻, a union of D-cells with |I⁻| ≥ |I|−4d₁, is given, and F = I⁻∩H^c∩P_>. By periodicity |F| ≥ (1−4c₀)μ. *There is an interval I⁺ ⊂ I⁻, a union of Δ-cells, |I⁻∖I⁺| ≤ 2D, with ∫_{I⁺∩P_>}|f|² ≤ Cn^C∫_F|f|².*
*Relations.* Let 0 ≤ i_0,…,i_n ≤ N. If x ∈ F and x+i_kΔ ∉ F for some k, then x is within D ≤ c₀μ of the right end of I⁻, or x+i_kΔ ∈ H∩P_>; for each k the measure of the second set is ≤ ρ|I⁻||P_>| ≤ 2ρ|F|. So E′ = ∩(F−i_kΔ) has |E′| ≥ ½μ, dim V ≤ 8R/μ, hence ≤ n, and some unit combination of the v_{i_kΔ} has norm² ≤ κ² = (4(n+1)/μ)∫_F|f|². So 2.1 applies to v_{iΔ}, 0 ≤ i < s, for every s with n < s ≤ N.
*Cuts.* By the one-sided maximal inequality there is a position c in the first D-cell of I⁻ such that H has density ≤ λ := c₁/n in [c,c+q) for all 1 ≤ q ≤ 2N (positions = multiples of Δ): the bad c are at most 3ρN/λ ≤ (6c₀/c₁)N < N. In particular there is no hole in the first n/c₁ positions after c. Choose a cut in the last cell in the same way (mirror image); I⁺ lies between the cuts.
*Filling.* Let Z = I⁺∩H∩P_>, and let x ∈ Z be at a distance of p positions from the left cut, p ≤ N; so p ≥ n/c₁. Let s = 2^k ≤ p < 2^{k+1} and take a good t = t_k < s/2 in 2.1. Translation of the identity for v_t gives
 f(x) = Σ_{i<s}b_if(x+(i−t)Δ)+w_k(x), Σ|b_i|² ≤ 8n/s, ‖w_k‖² ≤ 8(n+1)²κ²  (w_k is a translate of w_t, w_k ∈ L²_Λ).
All points x+(i−t)Δ lie in P_>, to the right of the cut, and within I⁻; so they lie in F∪Z or in the holes outside the right cut, which are not reached. For p > N and on the right side use s = 2^k ≈ N/2 or the mirror image. Hence
 ∫_Z|f|² ≤ 2∫|f(z)|²·Σ_{x∈Z: z∈W(x)}(8n/s_x)·1_{F∪Z}(z)dz + 2Σ_k∫_{Z_k}|w_k|²,  Z_k = {x ∈ Z : s_x = 2^k}.
If z ∈ W(x), then the distances of x and z from the cut are comparable (factor ≤ 2 to 3), so the x in the sum lie in an interval of ≤ Cp(z) positions that begins at the cut, which contains ≤ Cλp(z) holes; the sum is ≤ Cnλ = Cc₁. In the middle it is ≤ (Cn/N)·3ρN ≤ Cc₀. So for small c₁ and then small c₀ the part with z ∈ Z is absorbed.
*Errors.* |Z_k| ≤ 2^{k+2}Δ, so by (F5) ∫_{Z_k}|w_k|² ≤ (2^{k+2}Δ(1+R))^{1/2}‖w_k‖². The sum over 2^k ≤ N is ≤ C(DR)^{1/2}n²κ² ≤ Cn^Cκ², because D ≤ d₁ ≤ 1 and R ≤ n. Since 1/μ ≤ n, this proves the claim for the block.

**2.3 End.** I⁺ is a union of Δ-cells, and Δ is the D of the next block; the total loss of length is ≤ 2(d₁+d₂+…) ≤ 4d₁. After ≤ 1+n/c₀ blocks we have ∫_J|f|² ≤ exp(Cn log n)∫_E|f|² for an interval J, |J| ≥ |I|−4d₁ ≥ ½μ, and (F4) gives log C(E,Λ) ≤ Cn log n+CR/μ ≤ C(R/μ)log(2R/μ). ∎
