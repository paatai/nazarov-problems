Curated by Paata Ivanisvili

# N050, Theorem N (gain of a power for the local energy): blind reconstruction (level 1)

STATUS: FINAL, 5:58 AM PT; started 5:42 AM PT, this text from 5:55 AM PT, 30 December 2026. Read: `blind_inputs/n050_EN_blind_statements.md` (md5 61acf9752397f271e1d81539387f53bd) only.

## 0. Verdict
| Claim | Verdict |
|---|---|
| Theorem N for all d ≥ 2 and all non-integer s ∈ (1,d) | **PROVED** (true for all non-integer s ∈ (1,d), all d ≥ 2), level 1; constants not explicit |

**Idea.** Let σ = s−1, A_λ(x) = ∫_{|z|≤λ}ẑ⊗ẑ|z|^{−σ}dν(y), z = x−y, so tr A_λ = U_λ. On the scale λ the equation (n1) says div(φ²A_λν) ≈ 0, up to the energy of the pairs with |z| ≈ λ. Look at the energy measure 𝓔_λ = φ²U_λν around a point x on the scale λ. If the errors are small there, then φ²A_λν ≈ A_1𝓔_λ with a constant matrix A_1 (martingale argument), so 𝓔_λ is invariant under translations by W = Im A_1; the inequality that may be used gives dim W ≥ σ, hence dim W ≥ σ+4c_0 (σ is not an integer), and 𝓔_λ(B(x,ρ)) grows at least like ρ^{σ+2c_0}. The sum of all errors over all scales is finite and controlled by the energy itself. So for most x the growth holds on most scales, and then the quantity λ^{−σ}𝓔_λ(B(x,λ))/(φ²U_λ²) becomes exponentially small; but it cannot be small on the scales where the energy of x is really produced. So the energy that is produced on scales far below λ_0 is a small part of the energy at λ_0.

## 1. Notation
σ = s−1 ∈ (0,d−1), not an integer; k_0 = ⌈σ⌉ > σ, c_0 = (k_0−σ)/4. z = x−y, ẑ = z/|z|, Δφ = φ(x)−φ(y), 1_B the indicator of B, B(x,r) closed balls. Note |z|^{1−s} = |z|^{−σ}, |z|^{−s−1} = |z|^{−σ−2}, K(z)·Mz = ⟨ẑ,Mẑ⟩|z|^{−σ}. |M| is the Hilbert–Schmidt norm; 0 ≤ A implies |A| ≤ tr A. C depends on s, d only. ν has no atoms, since the local energies are finite.
λ_j = 2^{−j}. χ: [0,∞) → [0,1] smooth, nonincreasing, χ = 1 on [0,1], χ = 0 on [2,∞). For j ≥ 1
U_j(x) = ∫|z|^{−σ}χ(|z|/λ_j)dν(y), A_j(x) = ∫ẑ⊗ẑ|z|^{−σ}χ(|z|/λ_j)dν(y), 𝓔_j = φ²U_jν, 𝒜_j = φ²A_jν (matrix-valued, ≥ 0, tr 𝒜_j = 𝓔_j), e_j = 𝓔_j(R^d) = ∫φ²U_jdν,
and U_0(x) = ∫_{|z|≤1}|z|^{−σ}dν(y), e_0 = ∫φ²U_0dν ≤ N_0. U_j(x), A_j(x) decrease in j, e_j ≤ N_0, and e_j → 0 for j → ∞ (dominated convergence; no atoms).

**(1.1) Covering.** For every measure μ, finite on bounded sets, y ∈ R^d and r > 0: ∫_{B(y,3r)}dμ(x)/μ(B(x,r)) ≤ C. *Proof.* Cover B(y,3r) by C sets b of diameter ≤ r; for x ∈ b, b ⊂ B(x,r), so ∫_bdμ/μ(B(x,r)) ≤ 1 (sets b with μ(b) = 0 contribute nothing). ∎
*Consequence:* if κ is a finite measure, then ∫κ(B(x,r))/μ(B(x,r))dμ(x) = ∫dκ(y)∫_{B(y,r)}dμ(x)/μ(B(x,r)) ≤ Cκ(R^d).

## 2. Two local relations on the scale λ_j
Let j ≥ 1, λ = λ_j ≤ ½, ϖ_j(z) = min(|z|/λ,λ/|z|). *The error measure κ_j* on R^d is defined by
κ_j(E) = ∫∫_{|z|≤1}(φ²(x)+φ²(y))1_E(x)|z|^{−σ}ϖ_jdνdν+√λ∫_Eφ²(U_0+|G|)dν+λ∫∫_{|z|≤1}1_E(x)|Δφ|²|z|^{−s−1}dνdν.

**Lemma 2.1.** Let B = B(x_0,λ).
(a) If Y ∈ C_c^∞(int B;R^d), |Y| ≤ λ, |∇Y| ≤ 1, |∇²Y| ≤ 1/λ, then |∫⟨∇Y,d𝒜_j⟩| ≤ Cκ_j(B).
(b) If η ∈ C_c^∞(int B), 0 ≤ η ≤ 1, |∇η| ≤ L/λ, L ≥ 1, and M is a d×d matrix, then ∫η²⟨M^TM,d𝒜_j⟩ ≤ σ^{−1}|M|²∫η²d𝓔_j+CL²|M|²κ_j(B).
*Proof.* (a) X = φ²Y is admissible in (n1). We have X(x)−X(y) = ½(φ²(x)+φ²(y))(Y(x)−Y(y))+½(φ²(x)−φ²(y))(Y(x)+Y(y)). By the symmetry x ↔ y the left side of (n1) is T_1+T_2,
T_1 = ½∫∫_{|z|≤1}φ²(x)K(z)·(Y(x)−Y(y)), T_2 = ¼∫∫_{|z|≤1}K(z)·(Y(x)+Y(y))(φ²(x)−φ²(y)).
*T_1.* K(z)·∇Y(x)z χ(|z|/λ) gives ½∫⟨∇Y,d𝒜_j⟩ (|z| ≤ 2λ ≤ 1). The difference to K(z)·(Y(x)−Y(y)) is ≤ ½|z|^{−σ}|z|/λ for |z| ≤ λ, and for |z| > λ it is ≤ |z|^{−s}(|Y(x)|+|Y(y)|)+|z|^{−σ}1_{|z|≤2λ}1_B(x) ≤ 3|z|^{−σ}(λ/|z|)(1_B(x)+1_B(y)); it vanishes if x, y ∉ B. So the error is at most C∫∫_{|z|≤1}φ²(x)(1_B(x)+1_B(y))|z|^{−σ}ϖ_j ≤ Cκ_j(B).
*T_2.* By symmetry |T_2| ≤ ½λ∫∫_{|z|≤1}1_B(x)|z|^{−s}|Δφ|(2φ(x)+|Δφ|), and 2λφ(x)|Δφ||z|^{−s} ≤ √λφ²(x)|z|^{−σ}+λ^{3/2}|Δφ|²|z|^{−s−1}, λ|Δφ|²|z|^{−s} ≤ λ|Δφ|²|z|^{−s−1}. So |T_2| ≤ Cκ_j(B). The right side of (n1) is at most λ∫_Bφ²|G|dν ≤ κ_j(B).
(b) Let k_M(z) = (|Mẑ|²−σ^{−1}|M|²)|z|^{−σ}. The inequality of the statement for the fields a = φηm_i, m_i the rows of M, summed over i, says ∫∫φη(x)φη(y)k_M(z)dνdν ≤ 0; only |z| ≤ 2λ matters. As φη(x)φη(y) = ½(φη)²(x)+½(φη)²(y)−½(φη(x)−φη(y))², symmetry gives
∫∫_{|z|≤2λ}(φη)²(x)k_M(z)dνdν ≤ ½∫∫_{|z|≤2λ}(φη(x)−φη(y))²|k_M|dνdν.
|k_M| ≤ C|M|²|z|^{−σ}. If the left side is multiplied by χ(|z|/λ) in the integrand, it becomes ∫η²[⟨M^TM,d𝒜_j⟩−σ^{−1}|M|²d𝓔_j]; the error is ≤ C|M|²∫∫_{λ<|z|≤2λ}φ²(x)1_B(x)|z|^{−σ} ≤ C|M|²κ_j(B). On the right (φη(x)−φη(y))² ≤ 2φ²(x)(η(x)−η(y))²+2η²(y)|Δφ|² ≤ 2φ²(x)L²(|z|/λ)²(1_B(x)+1_B(y))+2·1_B(y)|Δφ|², where (|z|/λ)² ≤ 8ϖ_j and |Δφ|²|z|^{−σ} ≤ 4λ²|Δφ|²|z|^{−s−1} for |z| ≤ 2λ. ∎

## 3. The sum of all errors
For j_0 ≥ 1 let 𝔐_{j_0} = Σ_{i=0}^{j_0}2^{−(j_0−i)}e_i+λ_{j_0}^{1/2}N_0.

**Lemma 3.1.** Σ_{j≥j_0}κ_j(R^d) ≤ C𝔐_{j_0}.
*Proof.* κ_j(R^d) ≤ 2∫∫_{|z|≤1}φ²(x)|z|^{−σ}ϖ_jdνdν+√λ_jN_0+λ_jN_0, and the last two terms are summable with the sum ≤ C√λ_{j_0}N_0. Σ_{j≥j_0}ϖ_j(z) ≤ 4 for |z| ≤ λ_{j_0} and ≤ 2λ_{j_0}/|z| for |z| > λ_{j_0}. If λ_i < |z| ≤ λ_{i−1}, 1 ≤ i ≤ j_0, then λ_{j_0}/|z| ≤ 2^{−(j_0−i)}, and ∫_{|z|≤λ_{i−1}}|z|^{−σ}dν(y) ≤ U_{i−1}(x). So the sum of the first terms is ≤ C[e_{j_0}+Σ_{i=1}^{j_0}2^{−(j_0−i)}e_{i−1}] ≤ C𝔐_{j_0}. ∎

**Oscillation of the matrices.** For α ∈ {0,1/3}^d let 𝒟_i^α be the cubes 2^{−i}([0,1)^d+m+(−1)^iα), m ∈ Z^d. For fixed α these families are nested (2/3 = 1−1/3), and every ball of radius λ_j lies in a cube of 𝒟_{j−3}^α for some α (an interval of length 2λ_j < 8λ_j/3 cannot contain end points of both one-dimensional systems of generation j−3). Let H ≥ 1 be an integer with √d2^{−H} ≤ 1. For a cube q let a_j(q) = 𝒜_j(q)/𝓔_j(q) (0 if 𝓔_j(q) = 0), and for x let Q^α(x) ∈ 𝒟_{j−3}^α be the cube containing x. Define
O_j(x) = 𝓔_j(B(x,λ_j))^{−1}Σ_αΣ{𝓔_j(q)|a_j(q)−a_j(Q^α(x))|²: q ∈ 𝒟_{j+H}^α, q ⊂ Q^α(x), q∩B(x,λ_j) ≠ ∅}.

**Lemma 3.2.** Σ_{j≥j_0}∫O_jd𝓔_j ≤ CHe_{j_0}.
*Proof.* If q∩B(x,λ_j) ≠ ∅, then x ∈ B(y_q,3λ_j), y_q the centre of q. By (1.1) ∫O_jd𝓔_j ≤ CΣ_αΣ_{Q∈𝒟_{j−3}^α}Σ_{q⊂Q}𝓔_j(q)|a_j(q)−a_j(Q)|² = CΣ_α(S'_{α,j}−S_{α,j}), where S_{α,j} = Σ_{Q∈𝒟_{j−3}^α}|𝒜_j(Q)|²/𝓔_j(Q), S'_{α,j} = Σ_{q∈𝒟_{j+H}^α}|𝒜_j(q)|²/𝓔_j(q), because a_j(Q) is the 𝓔_j-mean of the a_j(q). Compare S'_{α,j} with S_{α,j+H+3}, a sum over the same cubes with the index j+H+3 in the measures: for matrices 𝒜 ≥ 𝒜' ≥ 0 with the traces e ≥ e' we have |𝒜|²/e−|𝒜'|²/e' ≤ 2⟨𝒜,𝒜−𝒜'⟩/e ≤ 2(e−e') by the convexity of |𝒜|²/e. So S'_{α,j} ≤ S_{α,j+H+3}+2(e_j−e_{j+H+3}). As 0 ≤ S_{α,j} ≤ e_j ≤ e_{j_0}, both sums over j telescope: Σ_{j≥j_0}(S'_{α,j}−S_{α,j}) ≤ (H+3)e_{j_0}+2(H+3)e_{j_0}. ∎

## 4. Growth of the energy measure where the errors are small
**Lemma 4.1.** There are integers H_0 ≥ 2, H ≥ 1 and δ > 0, depending on s, d only, such that for all j ≥ 1 and all x with 0 < 𝓔_j(B(x,λ_j)): if κ_j(B(x,λ_j)) ≤ δ𝓔_j(B(x,λ_j)) and O_j(x) ≤ δ, then
(4.1) 𝓔_j(B(x,2^{−H_0}λ_j)) ≤ 2^{−(σ+2c_0)H_0}𝓔_j(B(x,λ_j)).
*Proof.* Let C_1 = C_1(d) be the constant in (4.2) below. As k_0−σ−2c_0 = 2c_0 > 0, we can fix H_0 ≥ 2 with C_12^{−k_0H_0} < 2^{−(σ+2c_0)H_0}. Suppose that no H, δ work. Then for every large n the pair H = n, δ = 1/n fails: there are data (ν,φ,G,Ω,j,x)_n which satisfy the assumptions but not (4.1). Rescale: for E ⊂ B_1 = B(0,1) let 𝒜^{(n)}(E) = 𝒜_j(x+λ_jE)/𝓔_j(B(x,λ_j)), 𝓔^{(n)} = tr 𝒜^{(n)}. Then 𝓔^{(n)}(B_1) = 1. A subsequence converges weakly on the open ball int B_1 (against C_c(int B_1)): 𝒜^{(n)} → 𝒜 ≥ 0, 𝓔^{(n)} → 𝓔 = tr 𝒜, 𝓔(int B_1) ≤ 1.
*(i) 𝓔 ≠ 0:* 𝓔(B(0,2^{−H_0})) ≥ limsup𝓔^{(n)}(B(0,2^{−H_0})) ≥ 2^{−(σ+2c_0)H_0}.
*(ii) 𝒜 = A_1𝓔 with a constant matrix A_1 ≥ 0, tr A_1 = 1.* For each n choose α such that B(x,λ_j) ⊂ Q^α(x), and let a^{(n)} = a_j(Q^α(x)), tr a^{(n)} = 1; let a^{(n)} → A_1 (subsequence). Let ψ ∈ C_c(int B_1). For large n all cubes q ∈ 𝒟^α_{j+n} that meet x+λ_jsupp ψ lie in B(x,λ_j). By the Cauchy–Schwarz inequality Σ_q𝓔_j(q)|a_j(q)−a^{(n)}| ≤ 𝓔_j(B(x,λ_j))O_j(x)^{1/2}, the sum over these q. So |∫ψd𝒜^{(n)}−a^{(n)}∫ψd𝓔^{(n)}| ≤ ‖ψ‖_∞n^{−1/2}+2·(oscillation of ψ on sets of diameter √d2^{−n}) → 0.
*(iii) Invariance.* Lemma 2.1(a) for the fields λ_jY((·−x)/λ_j), divided by 𝓔_j(B(x,λ_j)), gives ∫⟨∇Y,d𝒜⟩ = 0 for Y ∈ C_c^∞(int B_1;R^d). With Y = ψv, v ∈ R^d, and (ii): ∫∂_wψd𝓔 = 0 for w = A_1v and all ψ ∈ C_c^∞(int B_1). So 𝓔 is invariant in int B_1 under translations by the vectors of W = Im A_1: 𝓔(E+w) = 𝓔(E) if E is compact, w ∈ W and E+tw ⊂ int B_1 for 0 ≤ t ≤ 1.
*(iv) k = dim W ≥ k_0.* Lemma 2.1(b) with M = P_W, the projection onto W, gives in the limit ∫η²d𝓔·⟨P_W,A_1⟩ ≤ σ^{−1}k∫η²d𝓔 for η ∈ C_c^∞(int B_1), 0 ≤ η ≤ 1. As 𝓔 ≠ 0 and ⟨P_W,A_1⟩ = tr A_1 = 1, k ≥ σ. Since k is an integer and σ is not, k ≥ k_0.
*(v)* Let ρ ≤ ¼. There are at least c_dρ^{−k} vectors w ∈ W, |w| ≤ ½, with mutual distances > 2ρ. The balls B(w,ρ) are disjoint, lie in int B_1, and have the same measure by (iii). So
(4.2) 𝓔(B(0,ρ)) ≤ C_1ρ^k𝓔(int B_1) ≤ C_1ρ^{k_0}.
For ρ = 2^{−H_0} this contradicts (i) and the choice of H_0. ∎

## 5. The quantity 𝒬_j
Fix H_0, H, δ from Lemma 4.1. For j ≥ 1 let Bad_j be the set of the x with κ_j(B(x,λ_j)) > δ𝓔_j(B(x,λ_j)) or O_j(x) > δ. By Chebyshev's inequality, the consequence of (1.1), and Lemmas 3.1, 3.2
(5.1) Σ_{j≥j_0}𝓔_j(Bad_j) ≤ C𝔐_{j_0} (j_0 ≥ 1).
Let h_j = φ²U_j, the density of 𝓔_j. For ν-almost every x with φ(x) > 0 we have 0 < U_j(x) < ∞ and 𝓔_j(B(x,λ_j)) > 0 for all j; only such x are considered. Let
𝒬_j(x) = λ_j^{−σ}𝓔_j(B(x,λ_j))/(φ²(x)U_j(x)²).

**(5.2) Mean value:** ∫𝒬_jd𝓔_j ≤ Ce_j. *Proof.* The left side is λ_j^{−σ}∫𝓔_j(B(x,λ_j))U_j(x)^{−1}dν(x) = λ_j^{−σ}∫d𝓔_j(y)∫_{B(y,λ_j)}U_j(x)^{−1}dν(x), and U_j(x) ≥ λ_j^{−σ}ν(B(x,λ_j)). Use (1.1) for μ = ν. ∎

**(5.3) Change with j:** 𝒬_{j+H_0}(x) ≤ 2^{−2c_0H_0}𝒬_j(x)(U_j(x)/U_{j+H_0}(x))² if x ∉ Bad_j, and 𝒬_{j+H_0}(x) ≤ 2^{σH_0}𝒬_j(x)(U_j(x)/U_{j+H_0}(x))² for all x. *Proof.* 𝓔_{j+H_0} ≤ 𝓔_j, λ_{j+H_0}^{−σ} = 2^{σH_0}λ_j^{−σ}, and (4.1) for x ∉ Bad_j. ∎

**(5.4) Production of energy.** For j ≥ 2 let w_j(z) = |z|^{−σ}[χ(|z|/λ_j)−χ(|z|/λ_{j+1})]. Then w_j ≥ 0, w_j = 0 unless λ_{j+1} ≤ |z| ≤ 2λ_j, w_j ≤ 2^σλ_j^{−σ}, and U_j−U_{j+1} = ∫w_jdν(y). Let p_j(x) = ∫w_j(z)1{h_j(y) ≥ h_j(x)}dν(y) ≤ U_j(x)−U_{j+1}(x). Then
(a) e_j−e_{j+1} ≤ 3∫φ²p_jdν+8λ_j²N_0; (b) p_j(x) ≤ 4^σ𝒬_{j−1}(x)U_{j−1}(x)²/U_j(x).
*Proof.* (a) e_j−e_{j+1} = ∫φ²p_jdν+∫∫φ²(x)w_j1{h_j(y) < h_j(x)}dνdν. By the symmetry x ↔ y the second integral is ∫∫φ²(y)w_j1{h_j(x) < h_j(y)}dνdν ≤ 2∫φ²p_jdν+2∫∫|Δφ|²w_jdνdν, since φ²(y) ≤ 2φ²(x)+2|Δφ|². And |Δφ|²w_j ≤ 4λ_j²|Δφ|²|z|^{−σ−2}, |z| ≤ 2λ_j ≤ 1.
(b) 𝓔_j(B(x,2λ_j)) ≥ ∫_{|z|≤2λ_j}h_j(y)1{h_j(y) ≥ h_j(x), w_j(z) > 0}dν(y) ≥ h_j(x)2^{−σ}λ_j^σp_j(x). So 𝒬_{j−1}(x) ≥ (2λ_j)^{−σ}𝓔_j(B(x,2λ_j))/(φ²(x)U_{j−1}(x)²) ≥ 4^{−σ}p_j(x)U_j(x)/U_{j−1}(x)². ∎

## 6. Decay of e_j and end of the proof
**Lemma 6.1.** For every ε' > 0 there is an integer ℓ = ℓ(ε',s,d) such that e_{j_0+ℓ} ≤ ε'𝔐_{j_0}+Cλ_{j_0}^{1/2}N_0 for all j_0 ≥ 1.
*Proof.* Let ℓ ≥ 4H_0, J = j_0+ℓ. As e_j → 0, (5.4)(a) gives
(6.1) e_J = Σ_{j≥J}(e_j−e_{j+1}) ≤ 3Σ_{j≥J}∫φ²p_jdν+Cλ_J²N_0.
For j ≥ J write j−1 = i+qH_0 with j_0 ≤ i < j_0+H_0; then q ≥ (j−j_0)/(2H_0) =: q_j. Let n_b(x,j) be the number of the t ∈ {0,…,q−1} with x ∈ Bad_{i+tH_0}. By (5.3)
𝒬_{j−1}(x) ≤ 𝒬_i(x)·2^{−2c_0H_0q+(σ+2c_0)H_0n_b}·(U_i(x)/U_{j−1}(x))².
For given j ≥ J we distinguish four sets of points x.
*A:* 𝒬_i(x) > 2^{c_0H_0q/2}. By p_j ≤ U_j ≤ U_i, Chebyshev's inequality and (5.2), ∫_Aφ²p_jdν ≤ 𝓔_i(A) ≤ C2^{−c_0H_0q/2}e_i.
*B:* U_i(x) > 2^{c_0H_0q/8}U_j(x). Then ∫_Bφ²p_jdν ≤ ∫_Bφ²U_jdν ≤ 2^{−c_0H_0q/8}e_i.
*C:* (σ+2c_0)n_b(x,j) > c_0q/2. Then n_b ≥ c_2ℓ with c_2 = c_0/(4H_0(σ+2c_0)). (See below.)
*D:* the other x. There 𝒬_{j−1} ≤ 2^{c_0H_0q(1/2−2+1/2+1/4)} = 2^{−(3/4)c_0H_0q}, and by (5.4)(b) p_j ≤ 4^σ𝒬_{j−1}U_{j−1}²/U_j ≤ 4^σ2^{−(3/4)c_0H_0q}U_i·(U_i/U_j) ≤ 4^σ2^{−(5/8)c_0H_0q}U_i. So ∫_Dφ²p_jdν ≤ 4^σ2^{−(5/8)c_0H_0q}e_i.
As e_i ≤ e_{j_0} and H_0q ≥ (j−j_0)/2, the sums of A, B, D over j ≥ J are ≤ C2^{−c_0ℓ/16}e_{j_0}.
*Sum of C.* For fixed x, with b(x,j) = #{t: j_0 ≤ t < j, x ∈ Bad_t} ≥ n_b(x,j),
Σ_{j≥J}p_j1_C ≤ (c_2ℓ)^{−1}Σ_{j≥j_0}(U_j−U_{j+1})b(x,j) = (c_2ℓ)^{−1}Σ_{t≥j_0}1{x ∈ Bad_t}Σ_{j>t}(U_j−U_{j+1}) ≤ (c_2ℓ)^{−1}Σ_{t≥j_0}1{x ∈ Bad_t}U_t(x).
Integrate with φ²dν and use (5.1): the sum of C is ≤ (c_2ℓ)^{−1}Σ_{t≥j_0}𝓔_t(Bad_t) ≤ (C/ℓ)𝔐_{j_0}.
Altogether e_J ≤ C(2^{−c_0ℓ/16}+1/ℓ)𝔐_{j_0}+Cλ_J²N_0 (e_{j_0} ≤ 𝔐_{j_0}). Choose ℓ large. ∎

**Proof of Theorem N.** Take ε' = 1/16 in Lemma 6.1, let ℓ be the corresponding number and z_0 = min(1/4,1/ℓ), so 2^{z_0ℓ} ≤ 2. For n ∈ N let S_n = max_{0≤j≤n}2^{z_0j}e_j. For j ≤ ℓ, 2^{z_0j}e_j ≤ 2N_0. For ℓ < j ≤ n let j' = j−ℓ ≥ 1; then
2^{z_0j}e_j ≤ 2·2^{z_0j'}[(1/16)Σ_{i=0}^{j'}2^{−(j'−i)}e_i+C2^{−j'/2}N_0] ≤ (1/8)Σ_{i=0}^{j'}2^{−(1−z_0)(j'−i)}S_n+CN_0 ≤ ½S_n+CN_0,
because Σ_{i≥0}2^{−3i/4} < 2.5. So S_n ≤ ½S_n+CN_0, S_n ≤ CN_0 for all n, and e_j ≤ C2^{−z_0j}N_0 for all j ≥ 0. Let 0 < r ≤ 1 and 2^{−j−1} < r ≤ 2^{−j}. The function U_r of the statement satisfies U_r ≤ U_j (for j ≥ 1 because χ = 1 on [0,1]; for j = 0 trivially). So ∫φ²U_rdν ≤ e_j ≤ CN_02^{−z_0j} ≤ C_1N_0r^{z_0}. All constants depend on s, d only. ∎ **Theorem N: PROVED.**

## 7. Remarks
1. *Where "s is not an integer" is used:* only in Lemma 4.1(iv), dim W ≥ σ ⟹ dim W ≥ k_0 > σ. For integer s this step gives dim W ≥ s−1 only, and there is no growth beyond ρ^{s−1}.
2. *Where the last term of N_0 is used:* for T_2 in Lemma 2.1(a), for the difference φη(x)−φη(y) in (b), and in (5.4)(a). The term ∫φ²dν in N_0 is not needed.
3. The constants H_0, H, δ come from a compactness argument (Lemma 4.1), so z_0 and C_1 are not explicit. No bound for the density ν(B(x,r))/r^{s−1} is assumed or proved; (1.1) replaces doubling.
4. *Used without proof:* the inequality of the statement; weak compactness of bounded measures; the nested shifted dyadic cubes (one-third trick, checked in Section 3).
5. *Level:* 1. No numerics.
