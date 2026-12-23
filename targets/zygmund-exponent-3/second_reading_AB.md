Curated by Paata Ivanisvili

# Second reading of Propositions A and B of `audit_hostile_A.md` (N133)

**FINAL, 07:43 PT**, Tuesday 22 December 2026. Object: Sections 4 and 5 of `audit_hostile_A.md`, final version, md5 `2b68a7bd2c524ea073725dbe2b9ee03d`, and the corrections to them in its Section 11. (The text of the two sections, lines 53–112, is the same in the first version, md5 `1f8a520e5ab945861429c50e597fee99`.)

## Verdicts

| Claim | Verdict | Fixes |
|---|---|---|
| **Proposition A** (periodic sets with any number of levels) | **VALID WITH FIXES** (two, both minor; the proof is complete) | (A1) The statement needs "R ≥ 1". (A2) Misprint in the last display of step (2): 16c₀²/c₁ in place of 8c₀²/c₁; already corrected in Section 11. |
| **Proposition B** (filling of D_ηF) | **VALID** | None in the statement or in the proof. Two sentences in the text before it were wrong or vague; both are corrected in Section 11, and I checked the corrections. |

I proved both statements myself before I opened the proofs (Sections 1 and 2), and then read the proofs line by line (Section 3). For A my argument is a different one (a tail bound for Gram matrices and a maximal function in place of equally spaced shifts and counting); for B it uses the same facts (F1), (F2) and a median scale, but another gain argument. Neither statement is on the sheet N133 or in `paper/zygmund-exponent` (Section 5). Neither changes what is known about β*: 1 ≤ β* ≤ 2.

Section 2 proves more than Proposition A (**Theorem A⁺**: no condition on Σρ_j, on the arithmetic of Q, or on the shape of the holes). That theorem is mine and has not been read by anybody else; it must not be recorded before a further reader has checked it.

## Exact statements

Notation of the sheet: 𝕋 = ℝ/ℤ; L²_Λ = {f ∈ L²(𝕋) : spec f ⊂ Λ}; R(Λ) = sup_{r≠0}#{(λ,λ′) ∈ Λ² : λ−λ′ = r}; C(E,Λ) is the best constant in ‖f‖² ≤ C(E,Λ)∫_E|f|², f ∈ L²_Λ. An arc-set is a finite union of closed arcs. For an arc-set F and 0 < η < 1, D_ηF = {x ∈ 𝕋 : there is s ∈ (0,½] with |[x−s,x]∖F| ≤ ηs and |[x,x+s]∖F| ≤ ηs}.

**Proposition A** (with A1). There are absolute constants c₀, C > 0 with the following property. Let **R ≥ 1**, 1/d₁ ∈ ℕ, M ≥ 1, Md₁ ≤ 1, Q ≥ 2, L ≥ 1, d_j = d₁Q^{1−j}, I = [0,Md₁). For 1 ≤ j ≤ L let P_j be 𝕋 without a hole in every d_j-cell; the hole consists of r_j ≥ 1 consecutive d_{j+1}-cells and has the same place in every d_j-cell (the place may depend on j). Let ρ_j = r_j/Q, E = I ∩ P₁ ∩ … ∩ P_L, μ = |E|, R(Λ) ≤ R, n = ⌊8R/μ⌋. Assume Σ_jρ_j ≤ 1, max_jρ_j ≤ c₀/n, d₁ ≤ c₀μ, and n·#{g ≤ n : g divides Q} ≤ c₀Q. Then log C(E,Λ) ≤ C(R/μ)log(2R/μ), whatever the number L of levels. (The last condition holds if Q ≥ n²/c₀, in particular if ρ_j ≤ c₀/n² for one j; it also holds if Q ≥ C_εn^{1+ε}.)

**Proposition B.** Let 0 < η < 1 and β ≥ 1. The following are equivalent. (i) For every R there is B_R with log C(E,Λ) ≤ B_R|E|^{−β} for all Λ with R(Λ) ≤ R and all measurable E, |E| > 0. (iii) For every R there is A_R with ∫_{D_ηF}|f|² ≤ exp(A_R|F|^{−β})∫_F|f|² for all Λ with R(Λ) ≤ R, f ∈ L²_Λ and all arc-sets F. Moreover (iii) implies (i) with B_R = (C/η)(A_R + R), C absolute.

Facts used from the sheet, with v_s = f(·+s): **(F1)** for |E′| > 0 there is V ⊂ L²_Λ, dim V ≤ 4R/|E′|, with ∫_{E′}|g|² ≥ ½|E′|‖g‖² for g ∈ L²_Λ, g ⊥ V (Step 4); **(F2)** the local estimate of Step 1; **(F3)** the reduction from measurable sets to arc-sets; **(F4)** log C(J,Λ) ≤ CR/|J| for one arc J; **(F5)** ‖g‖₄² ≤ (1+R)^{1/2}‖g‖₂² for g ∈ L²_Λ (Zygmund).

## 1. Own proof of Proposition B (written before the auditor's proof was opened)

(i) ⇒ (iii): ∫_{D_ηF}|f|² ≤ ‖f‖² ≤ C(F,Λ)∫_F|f|².

(iii) ⇒ (i). By (F3) let F ≠ 𝕋 be an arc-set. For x ∈ F, not a right end point, let r(x) ∈ (0,½] be the largest number with |[x,x+t]∖F| ≤ (η/2)t for 0 < t ≤ r(x).

*(1) (x,x+r(x)/2] ⊂ D_ηF.* For y = x+t, 0 < t ≤ r(x)/2, use the scale s = t: |[y−t,y]∖F| ≤ (η/2)t, and |[y,y+t]∖F| ≤ |[x,x+2t]∖F| ≤ ηt.

Let r₀ be a median of r on F: r ≥ r₀ on a set of measure ≥ ½|F|, and r ≤ r₀ on a set of measure ≥ ½|F|. Put G = D_ηF ∪ F. It differs from D_ηF by a finite set, so ∫_G|f|² ≤ exp(A_R|F|^{−β})∫_F|f|² by (iii).

*(2) Relations.* G₁ = ∪{[x,x+r(x)/2] : r(x) ≥ r₀} is contained in G up to a null set, |G₁| ≥ ½|F|, and its components have length ≥ r₀/2. For s₀,…,s_n ∈ [0,r₀/4] the set E′ = ∩_k(G₁−s_k) contains the left half of every component, so |E′| ≥ ¼|F|, and with n = ⌊16R/|F|⌋ and (F1) some unit combination of the v_{s_k} has norm² ≤ κ² = 8(n+1)|F|^{−1}∫_G|f|². So (F2) can be used for G with δ = r₀/16.

*(3) Gain.* If r₀ = ½, then G₁ contains an arc of length ¼, and (F4) finishes the proof at the cost exp(CR). Let r₀ < ½, and let x satisfy r = r(x) ≤ r₀. By maximality |[x,x+r]∖F| = (η/2)r. Let U be the union of all arcs J with |J| ≤ δ and |J∩F| ≥ ½|J|. Either U ⊃ [x,x+r], or some arc of length r/16 in [x,x+r] has less than half of its measure in F; the arc [x,x+r/16] has at least half of it in F, so by continuity some arc of length r/16 in [x,x+r] has exactly half. In both cases |(U∩[x,x+r])∖F| ≥ min(η/2, 1/32)r. By Vitali's lemma |U∖F| ≥ cη|F|. A finite union U′ of such arcs has half of this gain and multiplicity at most 2 (after thinning), so (F2) gives ∫_{F∪U′}|f|² ≤ exp(A_R|F|^{−β}+CR/|F|)∫_F|f|², and the measure has grown by the factor 1+cη.

Iterate until the circle or the case r₀ = ½ is reached. As β ≥ 1, Σ_i(1+cη)^{−iβ} ≤ C/η, so B_R = (C/η)(A_R+R). ∎

## 2. Own proof of more than Proposition A

**Theorem A⁺ (second reader's; needs a further reader).** *There are absolute constants c₀, C > 0 with the following property. Let d₁ > d₂ > … > d_{L+1} > 0 with 1/d₁ ∈ ℕ and d_j/d_{j+1} ∈ ℕ, and let I = [0,Md₁), Md₁ ≤ 1. For 1 ≤ j ≤ L let H_j ⊂ 𝕋 be a d_j-periodic union of d_{j+1}-cells, |H_j| = ρ_j. Let E = I∖(H₁∪…∪H_L), μ = |E| > 0, R ≥ 1, R(Λ) ≤ R, n = ⌊8R/μ⌋. If d₁ ≤ c₀μ and max_jρ_j ≤ c₀/n, then log C(E,Λ) ≤ C(R/μ)log(2R/μ).*

Proposition A is the case d_j/d_{j+1} = Q with one hole in every cell. The conditions Σρ_j ≤ 1 and n·#{g ≤ n : g | Q} ≤ c₀Q are not needed. Levels with ρ_j = 0 can be deleted, so let ρ_j > 0; then d_j/d_{j+1} ≥ 1/ρ_j ≥ n/c₀. Constants: c₁ = 2^{−10}, c₂ = c₁/12, and c₀ ≤ c₂/2 small.

**2.1 Linear algebra.** *Let v₀,…,v_{s−1} be vectors in a Hilbert space such that any ν+1 of them have a unit combination of norm ≤ κ. Then v_t = Σ_{i<s}b_i^{(t)}v_i + w_t with Σ_tΣ_i|b_i^{(t)}|² ≤ ν and Σ_t‖w_t‖² ≤ (ν+1)²κ²s.*
Proof. Let λ₁ ≥ … ≥ λ_s be the eigenvalues of the Gram matrix 𝒢 and e_k their elementary symmetric functions. For |J| = ν+1 some coefficient of the unit combination has modulus ≥ (ν+1)^{−1/2}, so det 𝒢_J ≤ (ν+1)κ²·det 𝒢_{J∖i} for some i ∈ J. Summing over J gives e_{ν+1} ≤ (ν+1)κ²s·e_ν. Also (ν+1)e_{ν+1} = Σ_{|A|=ν}λ_AΣ_{k∉A}λ_k ≥ e_νΣ_{k>ν}λ_k. So Σ_{k>ν}λ_k ≤ (ν+1)²κ²s (if e_ν = 0, the left side is 0). Let Tb = Σb_iv_i, let Π be the projection of ℂ^s onto the span of the first ν eigenvectors of T*T, b^{(t)} = Πe_t and w_t = T(1−Π)e_t. Then Σ_t‖Πe_t‖² = ν and Σ_t‖w_t‖² = tr((1−Π)T*T(1−Π)) = Σ_{k>ν}λ_k. ∎
By Chebyshev's inequality more than ¾ of all t are *good*: Σ_i|b_i^{(t)}|² ≤ 8ν/s and ‖w_t‖² ≤ 8(ν+1)²κ². So there is a good t < s/2 and a good t ≥ s/2.

**2.2 One block.** Let the levels before a be treated already. We have an interval I⁻ ⊂ I that is a union of d_a-cells, |I⁻| ≥ |I|−4d₁, and F = I⁻∖(H_a∪…∪H_L), m = |F|, ν = ⌊8R/m⌋. As H_j is a union of d_{j+1}-cells and the later levels are d_{j+1}-periodic, densities multiply:
 m = |I⁻|∏_{j≥a}(1−ρ_j) ≥ (1−4c₀)μe^{σ_a}, σ_a = Σ_{j<a}ρ_j;
so ν ≤ 2n. The block is a ≤ j ≤ b, with b as large as possible such that Σ_{a≤j≤b}ρ_j ≤ 2c₂/ν. As ρ_j ≤ c₀/n ≤ c₂/ν, the block is not empty, and if b < L its sum is ≥ c₂/ν. Put Δ = d_{b+1}, D = d_a = NΔ, H = H_a∪…∪H_b, P = 𝕋∖(H_{b+1}∪…∪H_L). H is a D-periodic union of Δ-cells with density ρ ≤ 2c₂/ν, P is Δ-periodic, and N ≥ n/c₀.

*Claim. There is an interval I⁺ ⊂ I⁻, a union of Δ-cells, |I⁻∖I⁺| ≤ 2D, with ∫_{I⁺∩P}|f|² ≤ Cn^C∫_F|f|².*

*Relations.* Let 0 ≤ i ≤ N, x ∈ F, x+iΔ ∉ F. Then x is within D ≤ c₀μ ≤ 2c₀m of the right end of I⁻, or x+iΔ ∈ I⁻∩H∩P, a set of measure ρm/(1−ρ) ≤ 2ρm. So for 0 ≤ i₀ < … < i_ν ≤ N the set E′ = ∩_k(F−i_kΔ) has measure ≥ m(1−2c₀−2(ν+1)ρ) ≥ ½m; by (F1) dim V ≤ 8R/m, hence ≤ ν, and some unit combination of the v_{i_kΔ} has norm² ≤ κ² = 4(ν+1)m^{−1}∫_F|f|². So 2.1 applies to v_{iΔ}, 0 ≤ i < s, for every s with ν < s ≤ N.

*Cuts.* Count positions in multiples of Δ, and let λ = c₁/ν. There is a position c in the first D-cell of I⁻ such that for all 1 ≤ q ≤ 2N at most λq of the positions in [c,c+q) are in H. (Take the leftmost bad c with its interval, then the leftmost bad c to the right of this interval, and so on; the disjoint intervals show that there are at most 3ρN/λ ≤ N/2 bad c among N.) So there is no hole at the first ν/c₁−1 positions after c. Choose a cut in the last D-cell in the same way (mirror image); I⁺ lies between the cuts. I⁻ has at least 1/c₀−4 cells of length D, so points within 2N positions of one cut do not reach the other one.

*Filling.* Let Z = I⁺∩H∩P. For x ∈ Z with the position p < N after the left cut (so p ≥ ν/c₁−1) let s_x = 2^k ≤ p < 2^{k+1}; then ν < s_x ≤ N. Take a good t = t_k < s_x/2. Translating the identity for v_{tΔ} by −tΔ gives
 f(x) = Σ_{i<s_x}b_if(x+(i−t)Δ) + w_k(x), Σ|b_i|² ≤ 8ν/s_x, w_k ∈ L²_Λ, ‖w_k‖² ≤ 8(ν+1)²κ².
The points x+(i−t)Δ lie in P and have positions in [p/2,2p), so they lie between the cuts, that is, in F∪Z. Near the right cut use the mirror image with good t ≥ s_x/2. For the other x let s_x be the largest power of 2 with s_x ≤ N, one good t < s_x/2 for all of them. Hence
 ∫_Z|f|² ≤ 2∫_{F∪Z}|f(z)|²S(z)dz + 2·Err, S(z) = Σ 8ν/s_x over the x ∈ Z whose window contains z.
For x near the left cut the positions of x and z satisfy p(x) ≤ 2p(z), p(z) ≤ 2p(x), so s_x ≥ p(z)/4, and there are at most λ(2p(z)+1) ≤ 3λp(z) such x: they contribute at most 96νλ = 96c₁. The same on the right. In the middle s_x ≥ N/2 and there are at most 4ρN such x: at most 64νρ ≤ 128c₂. So S ≤ 192c₁+128c₂ < ¼, and the part with z ∈ Z is absorbed: ∫_Z|f|² ≤ ∫_F|f|² + 4·Err.

*Errors.* In the middle there is one function w, and ∫|w|² ≤ 8(ν+1)²κ². Near a cut, Z_k = {x : s_x = 2^k} has measure ≤ 2^kΔ, so by (F5) ∫_{Z_k}|w_k|² ≤ |Z_k|^{1/2}‖w_k‖₄² ≤ (2^kΔ(1+R))^{1/2}‖w_k‖². The sum over 2^k ≤ N is geometric and is at most C(D(1+R))^{1/2}(ν+1)²κ². Since D ≤ 1, R ≤ n and 1/m ≤ ν ≤ 2n, Err ≤ Cn^C∫_F|f|². This proves the claim.

**2.3 All blocks.** I⁺ is a union of d_{b+1}-cells, and I⁺∩P = I⁺∖(H_{b+1}∪…∪H_L) is the set F of the next block. The lengths D of the blocks are different d_j, so the total loss of length is ≤ 2(d₁+d₂+…) ≤ 4d₁, as was assumed. *Number of blocks:* for every block but the last, with τ = Σ_{a≤j≤b}ρ_j ≥ c₂/ν and ν ≤ 8R/m ≤ (16R/μ)e^{−σ_a}, we have 1 ≤ (16R/(c₂μ))·τe^{−σ_a}; and Στe^{−σ_a} over the blocks is ≤ 2∫₀^∞e^{−σ}dσ = 2, because σ_a grows by τ ≤ 1/2 from one block to the next. So there are at most 1+32R/(c₂μ) blocks. After the last one ∫_J|f|² ≤ (Cn^C)^{CR/μ}∫_E|f|² for an interval J with |J| ≥ |I|−4d₁ ≥ ½μ, and (F4) gives log C(E,Λ) ≤ C(R/μ)log(2R/μ). ∎

## 3. The auditor's proofs, line by line

**Proposition B (lines 64–73): correct.**
- The set H: the condition on (x,s) in D_ηF is piecewise linear, so F ∪ D_ηF is a finite union of intervals and points, and H differs from it by a finite set. As int F ⊂ D_ηF, not even the factor 2 is needed.
- |F| ≥ 1−η/2: the scale s = ½ gives D_ηF = 𝕋. Third case: |H| < (1+γ)(1−η/2) < 1, so there are gaps.
- Relations: |E′| ≥ |H|/4 at the median scale δ*, dim V ≤ 16R/|H|, hence ≤ n; the norm² is ≤ 8(n+1)|H|^{−1}∫_H|f|² (one factor n+1 less than stated). The arcs J_c^± have length ℓ_c/8 ≤ δ*, half of each lies in H, and a subfamily with the same union has multiplicity ≤ 2 (true on the circle as well). (F2) applies.
- Claim |U∖H| ≥ γ|H|: |ĉ| = 9ℓ_c/8. If |ĉ| ≥ 1, then |U∖H| = 1−|H| ≥ η/2−γ. Otherwise Σ_𝒮|ĉ| ≥ |H|/2 and Σ_𝒮|ĉ∖F| < 4γ|H|, so |ĉ∖F| ≤ 8γ|ĉ| = 9γℓ_c = 288γs = ηs for one c, with s = ℓ_c/32; and [x−s,x+s] ⊂ [b_c−h_c/2, b_c+h_c] ⊂ ĉ. The interval obtained in the gap g is open, so it lies in H: contradiction.
- Iteration: Σ(1+γ)^{−i} = 1+288/η ≤ 289/η; it uses β ≥ 1 and |F_i| ≤ 1. The passage from arc-sets to measurable sets is that of Section 3 of the audit; correct.
- R < 1 (|Λ| ≤ 1) is elementary: log C(E,Λ) = log(1/|E|), and (iii) for one arc F with |F| = max(1−η/2, e^{−1/β}), where D_ηF = 𝕋, gives A_R ≥ min(η/(2e), 1/(eβ)), which is enough.

**Proposition A (lines 86–107, c₁ = 1/64, c₀ = 2^{−13}): correct, with A1 and A2.**
- Beginning: |I| ≤ e²μ; n ≥ 8 needs R ≥ 1 (this is A1: for R < 1 the set Λ has at most one element, log C = log(1/μ) > 0, and for μ/8 ≤ R ≤ μ/2 the right side is ≤ 0); Q ≥ 1/ρ_j ≥ n/c₀.
- Batches: at most 1+2n/c₁; c₁Q^b/n ≥ c₁/c₀ = 128, so N ≥ c₁Q^b/(2n); nt ≤ c₁D.
- Step (1): the points near the right ends of the components of W have measure ≤ c₁(D+2|I|/Q) ≤ c₁μ, the points that jump into a hole of the batch ≤ c₁|W||P_{>s}| ≤ 2c₁μ. So the relation holds with n+1 shifts of E itself; the vector a may depend on t. (5.1) is Cauchy–Schwarz with n+1 terms.
- Step (2): own hole and first further hole: at most 2.4w_j+n pairs, since w_j ≤ N/16 and Σ1/m ≤ 1+log 4 over [y/N,4y/N). Further holes for j < s: nρ_jN+n²N/D_j. For j = s, b ≥ 2: N ≥ 64Q, at most r_s+gcd(m,Q) bad l in a period, and Σ_{m≤n}gcd(m,Q) ≤ n·#{g ≤ n : g | Q}. Sum of the bad proportions: 4c₁+4c₀+8c₀²+40c₀/c₁+16c₀²/c₁ = 0.3755 < 0.38 (A2 is the last term). For b = 1 there are no bad l.
- Step (3): at least half of all l are good, which gives the factor 2; the good set changes with x only at finitely many points, so everything is measurable. ∫_G|f|² ≤ 2(n+1)²κ²+4n(n+1)∫_A|f|² is right.
- Step (4): X^q(1+8(n+1)³/μ) is right with room to spare; q ≤ 1+2n/c₁ gives exp(Cn log 2n); |I′| ≥ μ−4c₀μ.
- The sufficient conditions in brackets after the statement are right. Remark (2) after the proof (all ρ_j ≤ 1/(n+1)) is an expectation, as the auditor says; it is not proved and not part of this verdict.

**The corrections in Section 11 of the audit.** |D_η(F∪D)∖D_{2η}F| ≤ (4/η)|D| is correct (for 2η ≥ 1 read D_{2η}F = 𝕋). "For an arc F with |F| < 1−η, D_ηF is the interior of F" is correct; for |F| = 0.4 and η = 0.9 the middle of the gap does belong to D_ηF, so the restriction is needed. I had found A2 and the error about the arc before I saw Section 11.

## 4. Numerics (`code_second_reading_AB/checks.py`, `output.txt`; evidence only)

- Counting step (2) of A, exact integers, 60 points x for each set of parameters (all l if there are at most 40000, otherwise 40000 random l). With all hypotheses for c₀ = 2^{−13} (n = 8, Q = 2^{18}, b = 1, 2, 3; n = 12, Q = 98317; n = 32, Q = 2^{21}) the smallest proportion of good l is 1.000. If only the condition on the divisors of Q fails (n = 8, Q = 2^{16}; n = 32, Q = 2^{18}) it is 0.999; such small n cannot show whether this condition matters for the counting step. If ρ_j ≤ c₀/n fails, a step can stay in the hole that contains x, and the proportion can be 0 (n = 64, Q = 4096).
- log C(E,Λ) for periodic sets with up to 60 levels (smallest eigenvalue, 60 digits). For Sidon sets of low frequencies log C − log(1/μ) does not depend on L; this is a weak test, since such functions do not see the fine levels. For 13 or 21 frequencies on three or five scales, comparable with 1/d_j, R = 1, it grows from 0.25 (L = 0) to at most 0.29 and, to two digits, does not change from L = 5 to L = 60. This agrees with A but is far from an extremal case, and d₁ ≤ c₀μ, ρ_j ≤ c₀/n do not hold there.
- Growth step of B: 777 random sets on a circle of 4096 cells, η = 0.9, 0.5, 0.25, 0.1: max(|H∖F|/|F|, |U∖H|/|H|) ≥ 36γ (the proof needs γ). D_ηF was computed on the grid.
- Section 1: (1) and the gain in (3) hold in all random cases; equality occurs in the gain. Lemma 2.1: the quotient of the two sides is at most 0.17.
- Theorem A⁺ itself was not tested with its constants; no computer test can reach them.

## 5. Novelty

- **Sheet N133** (`problem.tex`, md5 `898be531d21ebf0b0f46501b9bad623e`): neither statement is there. Item (4) has periodic sets with L ≤ n levels only. The new subsection on thin gaps contains the growth lemma, not B; its remark on the θ-closure is a different equivalence, and a trivial one, while D_η does not change much when a small set is added (Section 11 of the audit).
- **Paper `paper/zygmund-exponent`** (`main.tex`, md5 `b53171a0d4dba47f1c1f6ae4bc58dc6d`): neither statement is there. *For A:* Theorem 5.8 has any L, but costs log(3n²) for each level; Corollary 5.9 has L ≤ n; Remark 5.10(1) says for general L: O((R/μ)log(2R/μ)) + L log(3n²). I confirm the auditor's quotation. So for sets covered by both and L ≤ C·R/μ, A gives the same order as the paper; it is new when L is larger than any multiple of R/μ. A does not contain Corollary 5.9, because it needs ρ_j ≤ c₀/n in place of ρ ≤ 1/(n+1). *For B:* the nearest statements are Proposition 7.1 and Remark 7.2 (the local form of the doubling inequality), where the larger set is not specified; B names it.
- **Earlier targets** (`targets/zygmund*`, `targets/hadamard-log-power`; text search without the `blind_*` files): neither statement is there. `targets/zygmund-exponent/constructor_B.md` has two things that should be credited: its Theorem B9 is the theorem of the paper and already uses that lattice shifts make the finer levels invisible; and the "progression form" in its §3.7 (average the relation over all steps that lead into the known set) is step (3) of the proof of A with an exponential loss in place of a polynomial one. New in A: whole batches of levels are filled at once, at a cost n^C.
- I did not search the literature; for that see Section 8 of the audit.

## 6. Recommendation for the record

- A and B may be recorded with the exact statements above, marked: "proof by the first auditor; a second reader proved both from the statements alone and then checked the first proof line by line". On the sheet the last condition of A can be replaced by the simpler Q ≥ n²/c₀.
- **A:** say that the holes have the same place in all cells of one level, and that ρ_j ≤ c₀/n with a small absolute c₀. Irregular positions (Problem 8.4 of the paper) stay open. Do not say that the periodic case is settled in general.
- **B:** "an equivalent form of the question, not a bound". Accepted: "β* is also the optimal exponent for filling the points at which the set has density at least 1−η on both sides at a common scale". The sentence "everything else costs only the exponent 1" should be replaced by "the other steps of the proof cost only a factor exp(CR/|F|)".
- **Theorem A⁺:** not before a further reader has checked Section 2. If it is confirmed, it replaces A.
- The status of N133 stays *partial*.

## 7. Record (Pacific time, 22 December 2026)

07:05–07:06 headings, the two statements, the definition of D_ηF and the paragraph after it read. 07:13 own proof of B saved, 07:14 own proof of A saved (md5 of that draft `6144ec9b8dc489097dce15505372bc89`); only then lines 53–112 of the audit opened. In that draft Section 2 had the extra hypotheses Σρ_j ≤ 1, one ratio Q and one hole in every cell; the present form of Theorem A⁺ was written after the reading, with the same argument and a better count of the blocks. 07:22 the whole final audit, with Section 11, seen for the first time; `AUDIT.md` after that; of `constructor_A.md` only single lines found by a text search. No `blind_*` file of this folder was opened. The order for this reading named no code folder; I added `code_second_reading_AB/`. No git command that writes was used.
