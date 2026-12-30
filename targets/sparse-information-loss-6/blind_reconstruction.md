Curated by Paata Ivanisvili

# N028, further statements: blind reconstruction

Input: blind_inputs/n028_B2B3_blind_statements.md (md5 eceae46b06db55c29976f06804436bf2), blind_inputs/n028_A5A6_blind_statements.md (md5 a57a6034baa4c2b9ab095d2d721641b5); level 2 for the sixth part: blind_inputs/n028_A6_blind_level2.md (md5 b73a1a2acefa105be33f0a09da5f526a). Checked: the md5 sums agree.

Known and allowed: the four papers paper/sparse-information-loss-different-weights, paper/sparse-loss-one-weight, paper/multilinear-llogl, paper/sparse-information-loss-multilinear, and published literature. Nothing else of the project was read.

## Verdicts

| part | claim | verdict | level |
|---|---|---|---|
| B2 (exponents of the joint characteristic) | Claim 1 upper bound | PROVED (log¹ instead of log^m), Sections 1–3 | 1 |
| B2 | Claim 2 examples for every k | PROVED (log^{−3/2} instead of log^{−2}), Section 4 | 1 |
| B2 | Claim 3 exact values for m ≥ 5 (and m = 3, 4) | PROVED, Section 5 | 1 |
| B2 | Consequences (a), (b) | PROVED, Section 5 | 1 |
| B3 (powers of the norm) | Claim 1 upper bound | PROVED (log² instead of log^{m+1}), Section 6 | 1 |
| B3 | Claim 2 lower bounds | PROVED, Section 4 | 1 |
| B3 | Claim 3 | PROVED, Section 7 | 1 |
| B3 | Claim 4 | PROVED, Section 7 | 1 |
| B3 | Consequences (a), (b), (c) | PROVED, Section 7 | 1 |
| A5 (fifth part) | Claim 2 flat sigma | PROVED, Section 13 | 1 |
| A5 | Claim 1 L log L with bad set | PROVED, Sections 9–12 | 1 |
| A6, level 2 file | Lemmas 1, 2, 3 and the consequence (3.1)–(3.3) (all n, m) | PROVED, Section 18 | 2 |
| A6, level 2 file | (3.2) for (n,m) = (3,2) | PROVED with δ = 0.005, computer-assisted: own semidefinite certificates at 1025 nodes, own check in ball arithmetic at and between the nodes, Section 19 | 2 |
| A6 (sixth part, n = 3, m = 2) | Claim 1 | PROVED (Sections 18, 19, 20.1, 20.2; two ways from (3.3) to the claim: directly with Section 9, or with the fifth part) | 2 |
| A6 | Claim 2 | PROVED: Claim 1 ⟹ Claim 2 (level 1, Sections 15, 16), Claim 1 (level 2), Section 20.3 | 2 |
| A6 | Claim 3 | PROVED: Claim 2 ⟹ Claim 3 (level 1, Sections 13(b), 16), Section 20.3 | 2 |

## Log

- (first step) Read the paper DW = paper/sparse-information-loss-different-weights completely. Plan for the first file, found at level 1:
  - Upper bounds: in the case "(β)" of DW, Section 5.2, with I^c = the set of the functions with a common core, T = Σ_{l∈I^c}1/p_l: the cubes with σ_l(H_R) ≥ tσ_l(R) split into about 1/t subfamilies that are thin with respect to σ_l; on each of them two random signs lose nothing, and Hölder's inequality over the subfamilies (the functions in I are spread, so their norms are ℓ^{p_k}-additive) gives the loss t^{−T} besides the old t^{−1/2}. This gives ε_k and Claim 1 of the first part.
  - Powers of the norm: for T > 1/2 one needs in addition N ≥ c a J^{T−1/2}/log, J = packing constant of the geometric mean Ξ = Πσ_l^{1/(Tp_l)}; it follows by testing on the first 8J layers.
  - Examples: k functions with a common Cantor core, the m+1−k others with peaks at the centres; an odd number of martingale differences survives.
  Details are written below, claim by claim.

---

# Part I. The first file (different weights)

DW = paper/sparse-information-loss-different-weights (its numbering: Lemma 2.1 random signs, 2.2 two-sided stopping cubes, 2.4 K ≤ CN^{(m+1)/m}, 5.1 only split cubes matter, Section 3.1 spread families, 3.2 classes, Section 5.3 types of cubes, Section 5.4 the tree, 7.2 the second tree example).

## 1. Notation, and what is quoted

M = m+1, p_M = p′, σ_M = v, β_l = 1−1/p_l; Σ1/p_l = 1, Σβ_l = m, Πσ_l^{β_l} = 1, K = sup_QΠ⟨σ_l⟩_Q^{β_l} = [w⃗]^{1/p}. X_l = L^{p_l}(σ_l^{1−p_l}). λ_R = |R|Π⟨f_l⟩_R, and ‖A_{𝒮,m}‖ is the best constant in Σ_{R∈𝒮}λ_R ≤ ‖A‖Π‖f_l‖_{X_l}. x_R = Π⟨σ_l⟩_R^{β_l} ≥ 1. N = N_2(w⃗) ≥ c.

By DW Lemma 5.1 it is enough to bound Σ_{R∈𝒮}λ_R for finite η-thin families 𝒮 (η = η(n,p_l) small and fixed) of *split* cubes and for f_l = g_lσ_l ≥ 0 with ‖f_l‖_{X_l} = 1, ∫_Rf_l > 0. As in DW: F_l = stopping cubes of g_l (averages with respect to σ_l change by a factor > 2 or < ½), π_l(R) the smallest cube of F_l that contains R, γ_l(R) = ⟨g_l⟩_{π_l(R)}, so ½γ_l(R) ≤ ⟨g_l⟩_R ≤ 2γ_l(R); E_R disjoint, |E_R| ≥ ½|R|.
 λ_R = x_RΠ⟨g_l⟩_Rσ_l(R)^{1/p_l}. (1.1)
ℛ ⊂ 𝒮 is k-spread with constant B if every point lies in at most B of the cubes R ∈ ℛ with π_k(R) = F, for every F ∈ F_k. Then (DW (3.2))
 Σ_{R∈ℛ}γ_k(R)^{p_k}σ_k(R) ≤ CB, ‖(Σ_ℛγ_k(R)²1_R)^{1/2}‖_{L^{p_k}(σ_k)} ≤ CB^{1/2}. (1.2)
B := C_3log(e+K)+1. For i ∈ I ⊂ {1,…,M} an *(i,I)-family* of level a (1 ≤ a ≤ K) is a set ℛ ⊂ 𝒮 with a ≤ x_R < 2a, i-spread (constant 1), and k-spread with constant B for k ∈ I. I^c is the complement, s = |I^c|, T = T(I) = Σ_{l∈I^c}1/p_l.

*Quoted from DW Section 5.3.* An (i,I)-family splits into boundedly many parts, each in one of the cases
(α) some k ∈ I∖{i} and i see each other in every R; then Σλ_R ≤ CB^{1/2}N. If I^c = ∅ this is the only case.
(β) i and l see each other in every R ∈ ℛ, for every l ∈ I^c (I^c ≠ ∅).
(γ) then ℛ is the union of at most m (i,I∪{k})-families, k ∈ I^c, and a rest with Σλ_R ≤ CB.
In the cases (α), (β), if ℛ ≠ ∅, then a ≤ C_9N (DW (5.3)).
"k and l see each other in R" means: there are U,U′ ⊂ R, a coordinate j, a sign ς with ς(y−z)_j ≥ c_0ℓ(R) on U×U′, σ_k(U) ≥ c_0σ_k(R), σ_l(U′) ≥ c_0σ_l(R). For such cubes DW Lemma 2.1 reads
 Σ_R|R|⟨u_R⟩⟨v_R⟩Π_{l≠i,k}⟨h_l⟩_R ≤ CN‖(Σu_R²)^{1/2}‖_{X_i}‖(Σv_R²)^{1/2}‖_{X_k}Π_{l≠i,k}‖h_l‖_{X_l}. (1.3)

*In the case (β)* DW constructs disjoint H_R ⊂ E_R, |H_R| ≥ c|R|, and with t_l(R) = σ_l(H_R)/σ_l(R)
 Σ_ℛt_k(R)^{β_k}λ_R ≤ CBN for k ∈ I if |I| ≥ 2; Σ_ℛt_l(R)^{1/2}λ_R ≤ CN for l ∈ I^c; Π_lt_l(R)^{β_l} ≥ c/a. (1.4)

## 2. Two lemmas

**Lemma 1 (localized square function).** Let 1 ≤ i ≤ M, q = p_i, let ℛ ⊂ 𝒮 be i-spread with constant 1. Then for every 𝒳 ⊂ ℛ
 ‖(Σ_{R∈𝒳}γ_i(R)²1_R)^{1/2}‖_{L^q(σ_i)} ≤ C_q(Σ_{R∈𝒳}γ_i(R)^qσ_i(R))^{1/q}.

*Proof.* Write σ = σ_i, F = F_i, ⟨F⟩ = ⟨g_i⟩_F^σ. For q ≤ 2 use (Σa_j²)^{1/2} ≤ (Σa_j^q)^{1/q}. Let q > 2.
(a) For z ∈ ℤ let V_z = {F ∈ F: 2^{z/2} ≤ ⟨F⟩ < 2^{(z+1)/2}}. *For F_0 ∈ V_z the cubes F ∈ V_z, F ⊊ F_0, cover at most θ_0σ(F_0), θ_0 = (2+√2)/4 < 1.* Let v = ⟨F_0⟩. Every such F lies in a child of F_0. Let U be the union of the children G with ⟨G⟩ > 2v; then 2vσ(U) ≤ ∫_{F_0}g_iσ = vσ(F_0), so σ(U) ≤ ½σ(F_0). For a child G with ⟨G⟩ < ½v the maximal F ∈ V_z in G have averages ≥ 2^{z/2} > v/√2, so their measure is at most (√2/v)∫_Gg_iσ ≤ σ(G)/√2. Together at most σ(U)+(σ(F_0)−σ(U))/√2 ≤ θ_0σ(F_0). Hence, for every κ ≥ 1 and every dyadic Q, the counting function of {F ∈ V_z: F ⊂ Q} has ∫(·)^κσ ≤ C_κσ(∪{F ∈ V_z: F ⊂ Q}); in particular Σ_{F∈V_z,F⊂Q}σ(F) ≤ Cσ(∪).
(b) Let 𝒳_z = {R ∈ 𝒳: π_i(R) ∈ V_z}, W_z = ∪𝒳_z, n_z = Σ_{R∈𝒳_z}1_R. Let R_0 be a maximal cube of 𝒳_z and R ∈ 𝒳_z, R ⊊ R_0. Then π_i(R) ⊂ π_i(R_0), and "≠" holds because ℛ is i-spread; and R_0 ⊄ π_i(R), since otherwise π_i(R_0) ⊂ π_i(R). So π_i(R) ⊊ R_0, and n_z ≤ 1+#{F ∈ V_z: x ∈ F ⊂ R_0} on R_0. By (a) ∫n_z^κσ ≤ C_κσ(W_z).
(c) Let r = q/2 > 1, δ = ¼, and for a point x let Z be the largest z with x ∈ W_z. By Hölder (Σ_{z≤Z}2^zn_z)^r ≤ C2^{δrZ}Σ_{z≤Z}2^{(1−δ)rz}n_z^r. Therefore
 ∫(Σ_z2^zn_z)^rσ ≤ CΣ_{z≤Z}2^{r(δZ+(1−δ)z)}∫_{W_Z}n_z^rσ ≤ CΣ_{z≤Z}2^{r(δZ+(1−δ)z)}σ(W_Z)^{1/2}σ(W_z)^{1/2}
 = CΣ_{z≤Z}2^{−r(Z−z)/4}(2^{rZ}σ(W_Z))^{1/2}(2^{rz}σ(W_z))^{1/2} ≤ CΣ_z2^{rz}σ(W_z) ≤ CΣ_{R∈𝒳}γ_i(R)^qσ(R).
Since γ_i(R)² < 2·2^z for R ∈ 𝒳_z, this is the assertion. ∎

**Lemma 2 (thin splitting).** Let ℛ be an (i,I)-family in the case (β), l ∈ I^c, T = T(I) < ½, 0 < t ≤ 1 and ℛ^t = {R ∈ ℛ: t_l(R) ≥ t}. Then Σ_{R∈ℛ^t}λ_R ≤ CBN t^{−T}.

*Proof.* Note that p_l > 2, since 1/p_l ≤ T < ½. The sets H_R ⊂ R are disjoint and σ_l(R) ≤ t^{−1}σ_l(H_R) on ℛ^t. So Σ_{R∈ℛ^t,R⊂Q}σ_l(R) ≤ t^{−1}σ_l(Q) for every Q. Put 𝒥 = ⌈2/t⌉. For R ∈ ℛ^t let d(R) be the number of the R′ ∈ ℛ^t with R′ ⊋ R and π_l(R′) = π_l(R), and let ℛ_r, 0 ≤ r < 𝒥, be the set of the R ∈ ℛ^t with d(R) ≡ r mod 𝒥.
*(a) The place l.* Let R ∈ ℛ_r, F = π_l(R), and let U_j be the union of the R′ ∈ ℛ^t, R′ ⊂ R, π_l(R′) = F, d(R′) = d(R)+j. The U_j decrease in j, so 𝒥σ_l(U_𝒥) ≤ Σ_{j=1}^{𝒥}σ_l(U_j) ≤ t^{−1}σ_l(R), and σ_l(U_𝒥) ≤ ½σ_l(R). Thus for fixed F the sets E′_R = R∖U_𝒥, R ∈ ℛ_r, π_l(R) = F, are disjoint and σ_l(E′_R) ≥ ½σ_l(R). Let u ≥ 0 have the norm 1 in L^{(p_l/2)′}(σ_l). Then
 ∫Σ_{R∈ℛ_r}γ_l(R)²1_Ruσ_l ≤ Σ_{F∈F_l}⟨g_l⟩_F²Σ_{R∈ℛ_r,π_l(R)=F}2σ_l(E′_R)inf_RM_{σ_l}u ≤ 2∫Σ_F⟨g_l⟩_F²1_F·M_{σ_l}uσ_l ≤ C
by DW Lemma 2.2(iii) and the boundedness of M_{σ_l}. So ‖(Σ_{R∈ℛ_r}γ_l(R)²1_R)^{1/2}‖_{L^{p_l}(σ_l)} ≤ C.
*(b) The places in I.* For k ∈ I put b_k^{(r)} = (Σ_{R∈ℛ_r}γ_k(R)^{p_k}σ_k(R))^{1/p_k}. By Lemma 1 (𝒳 = ℛ_r) ‖(Σ_{ℛ_r}γ_i(R)²1_R)^{1/2}‖_{L^{p_i}(σ_i)} ≤ Cb_i^{(r)}. For k ∈ I∖{i} let h_k = σ_ksup_{R∈ℛ_r}γ_k(R)1_R; then ‖h_k‖_{X_k} ≤ b_k^{(r)} and ⟨h_k⟩_R ≥ ½⟨f_k⟩_R for R ∈ ℛ_r.
*(c)* We use (1.3) for ℛ_r and the places i, l, which see each other, with u_R = γ_i(R)σ_i1_U, v_R = γ_l(R)σ_l1_{U′}, with h_k for k ∈ I∖{i}, and with f_{l′} for l′ ∈ I^c∖{l}. This gives Σ_{R∈ℛ_r}λ_R ≤ CNΠ_{k∈I}b_k^{(r)}. Since Σ_{k∈I}1/p_k = 1−T, Hölder's inequality for the sum over r (exponents p_k, k ∈ I, and 1/T) and (1.2) give
 Σ_{R∈ℛ^t}λ_R ≤ CN𝒥^TΠ_{k∈I}(Σ_r(b_k^{(r)})^{p_k})^{1/p_k} ≤ CN𝒥^T·C(CB)^{Σ_{k∈I∖i}1/p_k} ≤ CBNt^{−T}. ∎

## 3. Claim 1 of the first part (upper bound): PROVED, level 1, with the first power of the logarithm

**Proposition 3.** For every (i,I)-family ℛ of level a: Σ_{R∈ℛ}λ_R ≤ CB(1+Na^{1/𝔢}).

*Proof.* Induction on |I^c|, as in DW Prop. 5.2; the constant may grow in each of the ≤ m steps, the factor B does not. I^c = ∅ and the case (α): Σλ_R ≤ CB^{1/2}N. Case (γ): the induction hypothesis. Case (β): let θ = min(T,½). For every l ∈ I^c and 0 < t ≤ 1
 Σ_{R∈ℛ: t_l(R)≥t}λ_R ≤ CBNt^{−θ}: (3.1)
for T ≥ ½ this is (1.4), for T < ½ it is Lemma 2. Let τ_R be the largest of the numbers t_l(R)^θ, l ∈ I^c, and, if |I| ≥ 2, t_k(R)^{β_k}, k ∈ I. By (1.4), since all t ≤ 1 and Σ_{l∈I^c}β_l = s−T,
 c/a ≤ Π_lt_l(R)^{β_l} ≤ τ_R^e, e = |I|+(s−T)/θ if |I| ≥ 2, e = (m−T)/θ if I = {i}. (3.2)
Let ℛ_j = {R: 2^{−j−1} < τ_R ≤ 2^{−j}}. For R ∈ ℛ_j one of the numbers t_l(R)^θ or t_k(R)^{β_k} exceeds 2^{−j−1}; so (3.1) with t = 2^{−(j+1)/θ} and (1.4) give Σ_{ℛ_j}λ_R ≤ CBN2^j. By (3.2) only j with 2^j ≤ (Ca)^{1/e} occur; the sum over j is ≤ CBNa^{1/e}.
It remains to see e ≥ 𝔢. If |I| ≥ 2, then 1 ≤ s ≤ m−1 and |I| = m+1−s. The function x ↦ (s−x)/min(x,½) decreases on (0,s), and T ≤ S_s, because S_s is the sum of the s largest of the numbers 1/p_1,…,1/p_M. So e ≥ ε_s. If I = {i}, then s = m, T = 1−1/p_i, e ≥ 2(m−T) = 2m−2+2/p_i ≥ 2m−2+2/q_M. ∎

*End of the proof of Claim 1.* As in DW, Section 5.2: 𝒮 is the union of the classes 𝒮_{ν,i} (2^ν ≤ x_R < 2^{ν+1} ≤ 2K), the sum over a class is at most C times the sum over the (i,{i})-family 𝒮*_{ν,i} (DW Lemma 3.4), and the sum over ν is geometric: Σ_{R∈𝒮}λ_R ≤ CB(B+NK^{1/𝔢}) ≤ C log(e+K)NK^{1/𝔢}, since N ≥ c and B ≤ CK^{1/𝔢}. As K = [w⃗]^{1/p} and [w⃗] ≥ 1, we get ‖A_{𝒮,m}‖ ≤ C log(e+[w⃗])·[w⃗]^{1/(p𝔢)}N_2, which is stronger than the first inequality of the claim.
*Second inequality.* If a = 2^ν > C_9N, the cases (α), (β) do not occur, and by the same induction Σ_ℛλ_R ≤ CB. There are at most CB levels with 2^ν ≤ K. So Σ_{𝒮}λ_R ≤ CB²+CBΣ_{2^ν≤C_9N}(1+N2^{ν/𝔢}) ≤ CB²+CBN^{1+1/𝔢}, and B ≤ C log(e+N) by DW Lemma 2.4. Since N ≥ c and m+1 ≥ 2, this is ≤ CN^{1+1/𝔢}(log(e+N))^{m+1}. ∎

## 4. The examples (Claim 2 of the first part, Claim 2 of the second part)

**Proposition 4.** Let 1 ≤ s ≤ m, 𝒞 ⊂ {1,…,M}, |𝒞| = s, 𝒫 = complement of 𝒞 (so |𝒫| = M−s ≥ 1), T = Σ_{l∈𝒞}1/p_l ∈ (0,1), θ = min(T,½). For all large J there are weights σ_1,…,σ_M with Πσ_l^{β_l} = 1 and a 2-Carleson family 𝒮 with, for L = ⌈C_0log_2J⌉ and χ = J^θ,
(i) c(JL)^{s−T}χ^{M−s} ≤ K ≤ C(JL)^{s−T}χ^{M−s}; (ii) N_2 ≤ C(JL)^sχ^{M−s−1}; (iii) ‖A_{𝒮,m}‖ ≥ cJ^sL^{s−T}χ^{M−s}.

(The functions with index in 𝒞 have a common core, those in 𝒫 have the peaks. For s = 1, s = m the construction is that of DW, Sections 5.4, 7.1, 7.2.) Then w_l = σ_l^{1−p_l}, l ≤ m, are the weights w⃗_J, and v = σ_M because of Πσ_l^{β_l} = 1.

**4.1 The tree** is that of DW, Section 5.4: λ = 2^{−L}, ℓ_k = λ^k, points c_ω for words ω ∈ {1,−1}^k, k = |ω| ≤ J, c_{ως} = c_ω+ς(ℓ_k/4)e, balls D_ω = B(c_ω,ℓ_k/2), Z_ω = D_ω∖(D_{ω+}∪D_{ω−}), nodes ν = ω and ν = (ω,ς,b), 3 ≤ b ≤ L, with balls D_ν of radius ϱ_ν, sets E_ν, E_ν^* and the properties (N1)–(N3). Let μ be the function called w_0 there; so μ(D_ν) ≈ 2^{−k(ν)}; on E_ν^* μ is comparable to a constant ≥ c(JL)^{−1}2^{−k(ν)}ϱ_ν^{−n}; μ(E_ν) ≤ C2^{−k(ν)}/(JL) if k(ν) ≤ J−2; μ(Z_ω) ≤ C2^{−|ω|}/J if |ω| ≤ J−2; μ = (JL)^{−1} off D_∅; the core (the balls D_ω, |ω| = J) has a μ-mass ≈ 1. Let 𝒬 = {ω: |ω| ≤ J−2}, B_ω = B(c_ω,ρℓ_{|ω|}), ρ = 1/100, B_ω^* = B(c_ω,ℓ_{|ω|}/16) ⊂ E_ω.

**4.2 The weights.** b = Σ_{l∈𝒞}β_l = s−T > 0, b′ = Σ_{l∈𝒫}β_l = m−s+T > 0, b+b′ = m. Let δ = χ^{−4}, for l ∈ 𝒫 g_l(z) = (max(|z|,δ)/ρ)^{−n−p_l′/4} for |z| ≤ ρ, g_l = 1 for |z| > ρ, and h = Π_{l∈𝒫}g_l^{−β_l/b} ≤ 1. Since β_lp_l′ = 1,
 ∫_{|z|≤ρ}g_l ≈ χ^{p_l′}, ∫_{|z|≤ρ}|z|^{p_l′}g_l ≤ C, h(z) = (max(|z|,δ)/ρ)^{(nb′+(M−s)/4)/b} for |z| ≤ ρ. (4.1)
On B_ω, ω ∈ 𝒬, let σ_l = μh((x−c_ω)/ℓ_{|ω|}) for l ∈ 𝒞 and σ_l = μ^{−b/b′}g_l((x−c_ω)/ℓ_{|ω|}) for l ∈ 𝒫; elsewhere σ_l = μ, respectively σ_l = μ^{−b/b′}. Then Πσ_l^{β_l} = μ^{b−b}h^bΠ_{𝒫}g_l^{β_l} = 1. All σ_l, l ∈ 𝒞, are equal to one weight σ ≤ μ; σ(D_ν) ≈ 2^{−k(ν)} (the core), and σ(D_{ω+}) = σ(D_{ω−}) by symmetry.

**4.3 Masses.** Put e_l = bβ_l/b′ (l ∈ 𝒫), so Σ_{𝒫}e_l = b, and 𝔪_l(ν) = ((JL)2^{k(ν)}ϱ_ν^n)^{e_l}ϱ_ν^{nβ_l}; so
 Π_{l∈𝒫}𝔪_l(ν) = (JL)^b2^{k(ν)b}ϱ_ν^{mn}. (4.2)
Let ‖f_l‖_{X_l} = 1. For l ∈ 𝒫 let f_l¹ = Σ_{ω∈𝒬}f_l1_{B_ω}, f_l⁰ = f_l−f_l¹, a_ν^{(l)} = ‖f_l⁰1_{E_ν}‖_{X_l}, b_ω^{(l)} = ‖f_l1_{B_ω}‖_{X_l}. By Hölder's inequality ∫_E|f_l| ≤ σ_l(E)^{β_l}‖f_l1_E‖_{X_l} and by (4.1) (μ ≈ (JL)^{−1}2^{−k}ℓ_k^{−n} on B(c_ω,2ρℓ_k))
 ∫_{E_ν}|f_l⁰| ≤ C𝔪_l(ν)a_ν^{(l)}, ∫_{B_ω}|f_l| ≤ C𝔪_l(ω)χb_ω^{(l)}, ∫_{B_ω}(|x−c_ω|/ℓ_{|ω|})|f_l| ≤ C𝔪_l(ω)b_ω^{(l)}. (4.3)
For numbers c_ν ≥ 0 let ĉ_ν^{(l)} = Σ_{ν′: D_{ν′}⊂D_ν}2^{(k(ν′)−k(ν))e_l}(ϱ_{ν′}/ϱ_ν)^{n(e_l+β_l)/2}c_{ν′}; for large L the Schur test of DW, Section 5.4, gives ‖ĉ^{(l)}‖_{ℓ^{p_l}} ≤ C‖c‖_{ℓ^{p_l}}. Since 𝔪_l(ν′)/𝔪_l(ν) = 2^{(k(ν′)−k(ν))e_l}(ϱ_{ν′}/ϱ_ν)^{n(e_l+β_l)}, (4.3) gives ∫_{D_ν}|f_l⁰| ≤ C𝔪_l(ν)â_ν^{(l)}, ∫_{D_ν}|f_l¹| ≤ C𝔪_l(ν)χb̂_ν^{(l)}.
For l ∈ 𝒞 let f_l = φ_lσ, ‖φ_l‖_{L^{p_l}(σ)} = 1, Φ_l(x) = sup{σ(D_ν)^{−1}∫_{D_ν}|f_l|: x ∈ D_ν}. Nodes are nested or disjoint, so ‖Φ_l‖_{L^{p_l}(σ)} ≤ C, and ∫_{D_ν}|f_l| ≤ C2^{−k(ν)}inf_{D_ν}Φ_l; for E ⊂ D_∅ ∫_E|f_l| ≤ σ(E)^{β_l}‖φ_l1_E‖_{L^{p_l}(σ)}.
A point lies in at most 2JL nodes and in at most J+1 balls D_ω. So for Υ ≥ 0: Σ_ν2^{−k(ν)}inf_{D_ν}Υ ≤ CJL∫_{D_∅}Υσ, Σ_ω2^{−|ω|}inf_{D_ω}Υ ≤ CJ∫_{D_∅}Υσ. (4.4)
*Basic sum.* If ‖c^{(l)}‖_{ℓ^{p_l}} ≤ C for l ∈ 𝒫, then
 Σ_ν2^{−k(ν)T}Π_{l∈𝒫}c_ν^{(l)}Π_{l∈𝒞}inf_{D_ν}Φ_l ≤ C(JL)^T, and ≤ CJ^T for the sum over the nodes ν = ω. (4.5)
(Hölder with the exponents p_l, l ∈ 𝒫, and 1/T; then (4.4) for Υ = Π_𝒞Φ_l^{1/T}, whose σ-integral is ≤ C by Hölder with the exponents Tp_l.)
Let F_l ∈ {f_l⁰,f_l¹} for l ∈ 𝒫, F_l = f_l for l ∈ 𝒞, and let j be the number of the l ∈ 𝒫 with F_l = f_l¹. By (4.2) and b−s = −T
 ϱ_ν^{−mn}Π_{l=1}^M∫_{D_ν}|F_l| ≤ C(JL)^bχ^j2^{−k(ν)T}Π_{l∈𝒫}ĉ_ν^{(l)}Π_{l∈𝒞}inf_{D_ν}Φ_l (ĉ = â or b̂). (4.6)

**4.4 The operators: everything except the peaks against the core.** The form of R_j^{(i)} is Λ(f) = ∫R_j^{(i)}(f_1,…,f_m)f_M; its kernel 𝒦(y_1,…,y_M) = (y_M−y_i)_j/B(y) is translation invariant, homogeneous of degree −mn, odd, |𝒦| ≤ Cϱ(y)^{−mn}, |∇𝒦| ≤ Cϱ(y)^{−mn−1}, ϱ(y) = max|y_k−y_l|. Fix i_0 ∈ 𝒫 and write Λ(f) = ∫f_{i_0}(x)𝒯(f_l: l ≠ i_0)(x)dx, x = y_{i_0}; 𝒯 is an m-linear Calderón–Zygmund operator, bounded without weights from ΠL^{p_l} (l ≠ i_0) to L^{p_{i_0}′}. We show |Λ(f)| ≤ C(JL)^sχ^{M−s−1} for bounded f_l with bounded support and ‖f_l‖_{X_l} = 1; this is (ii). First let all supports be in D_∅. Let x ∈ E_ν.

(a) *x ∉ B(c_ω,2ρℓ_{|ω|}) for all ω ∈ 𝒬.* Then f_{i_0} = f_{i_0}⁰ at x. The part with f_l⁰1_{E_ν^*} (l ∈ 𝒫) and f_l1_{E_ν^*} (l ∈ 𝒞): on E_ν^* μ is comparable to a constant μ_*, σ_l = μ^{−b/b′} off the peaks for l ∈ 𝒫, and σ_l ≤ μ, hence σ_l^{1−p_l} ≥ μ^{1−p_l}, for l ∈ 𝒞. So the unweighted bound gives at most CΣ_νμ_*^{Σ_𝒞β_l−(b/b′)Σ_𝒫β_l}Π_l‖f_l1_{E_ν^*}‖_{X_l} = CΣ_νΠ_l‖f_l1_{E_ν^*}‖_{X_l} ≤ C.
(b) *x ∈ B(c_ω,2ρℓ_{|ω|}), ω ∈ 𝒬 (ν = ω): the part with f_l1_{B_ω^*} for all l ≠ i_0.* After a dilation and a translation the weights are g_l (l ∈ 𝒫), h (l ∈ 𝒞) (the constants cancel as in (a)) and the functions h_l live in B(0,1/16). Let A_j = {2^{−j−1} < |z| ≤ 2^{−j}}, 4 ≤ j < j_0, A_{j_0} = B(0,2^{−j_0}), 2^{−j_0} ≈ δ; the weights are comparable to constants on each A_j. For x ∈ A_k the part with y_l ∈ A_{j_l}, |j_l−k| ≤ 2 for all l, is bounded without weights, and the sum over k is ≤ CΠ‖h_l‖. In the other parts |𝒦| ≤ C2^{mnj_*}, j_* = min(k,j_l) (if j_* ≥ k−2, some j_l > k+2 and |x−y_l| ≥ c2^{−k}; if j_* < k−2, some j_l = j_* and |x−y_l| ≥ c2^{−j_*}). By (4.1) ∫_{|z|≤2^{−j}}|h_l| ≤ Cχ‖h_l‖ for l ∈ 𝒫, and Π_{l∈𝒞}∫_{|z|≤2^{−j}}|h_l| ≤ C2^{−j(nb+nb′+(M−s)/4)}Π_𝒞‖h_l‖. So these parts are at most CΣ_j2^{mnj}χ^{M−s}2^{−j(mn+(M−s)/4)}Π‖h_l‖ ≤ Cχ^{M−s}Π‖h_l‖. Sum over ω (Hölder): ≤ Cχ^{M−s} ≤ C(JL)^sχ^{M−s−1}.
*All other parts of Λ(f) are integrals over separated points:* in (a) some y_l ∉ E_ν^*, or y_l lies in a peak; in (b) some y_l ∉ B_ω^*. Then |x−y_l| ≥ cϱ_ν by (N2), (N3), and as in DW (5.7) ϱ(y) ≥ cϱ_{ν′} for the smallest node ν′ that contains all points. So these parts are at most CΣ_{ν′}ϱ_{ν′}^{−mn}∫Π|F_l|, over the points of D_{ν′}^M with smallest node ν′. By (4.6), (4.5) *all terms with at least one f_l⁰, l ∈ 𝒫,* are at most C(JL)^bχ^{M−s−1}(JL)^T = C(JL)^sχ^{M−s−1}. There remain the terms with f_l¹ for all l ∈ 𝒫.
(c) *Different peaks.* Let y_l ∈ B_{ω_l}, l ∈ 𝒫, with ω_l not all equal, ν the smallest node. All D_{ω_l} lie in D_{ν^♯} (N2), for some l_1 strictly, so ϱ_{ω_{l_1}} ≤ λϱ_ν and in b̂_ν^{(l_1)} only such nodes occur; this gives an additional factor λ^{c′}. The sum is ≤ Cλ^{c′}(JL)^sχ^{M−s} ≤ C, if C_0 is large.
(d) *One peak: y_l ∈ B_ω for all l ∈ 𝒫, |ω| = k ≤ J−2.* Then (b) applies to x, and some y_l, l ∈ 𝒞, is not in B_ω^*.
(d1) *All y_l ∈ D_{ω+}∪D_{ω−}, l ∈ 𝒞: the cancellation.* For y_l = c_ω+z_l (l ∈ 𝒫), y_l ∈ D_{ως_l} (l ∈ 𝒞) homogeneity and the bound of ∇𝒦 give
 𝒦(y) = ℓ_k^{−mn}κ(ς)+O(ℓ_k^{−mn}(λ+Σ_{l∈𝒫}|z_l|/ℓ_k)), κ(ς) = 𝒦(y_l = 0 (l ∈ 𝒫), y_l = ς_le/4 (l ∈ 𝒞)), κ(−ς) = −κ(ς).
Let S_l = ∫_{D_{ω+}∪D_{ω−}}f_l, Δ_l = ∫_{D_{ω+}}f_l−∫_{D_{ω−}}f_l. The main term is ℓ_k^{−mn}Π_𝒫∫_{B_ω}f_l·Σ_ςκ(ς)Π_{l∈𝒞}½(S_l+ς_lΔ_l). If we expand the product, the terms with an even number of factors Δ_l cancel, because κ is odd. So at least one Δ occurs. Since σ(D_{ω±}) are equal and ≈ 2^{−k}, |Δ_l| ≤ C2^{−k}δ_{l,ω}, where δ_{l,ω} is the difference of the σ-means of φ_l over D_{ω+} and D_{ω−}. By (4.2), (4.3) and Hölder (exponents p_l, l ∈ 𝒫, and 1/T) the main terms are at most
 C(JL)^bχ^{M−s}Σ_{l_0∈𝒞}(Σ_ω2^{−|ω|}δ_{l_0,ω}^{1/T}Π_{l∈𝒞∖l_0}inf_{D_ω}Φ_l^{1/T})^T ≤ C(JL)^bχ^{M−s}Σ_{l_0}(∫Σ_{k≤J}|d_kφ_{l_0}|^{1/T}Π_{l≠l_0}Φ_l^{1/T}σ)^T,
where d_kφ are the martingale differences for the σ-algebras generated by the sets D_ω, |ω| ≤ k, on (D_∅,σdx). If T ≤ ½, then Σ_k|d_k|^{1/T} ≤ (Σ|d_k|²)^{1/(2T)}; if T > ½, then Σ_{k≤J}|d_k|^{1/T} ≤ J^{1−1/(2T)}(Σ|d_k|²)^{1/(2T)}. By Hölder (exponents Tp_l) and Burkholder's inequality in L^{p_{l_0}}(σ) the last factor (…)^T is ≤ CJ^{(T−1/2)_+} = CJ^T/χ. So the main terms are at most C(JL)^bJ^Tχ^{M−s−1}.
The errors: with λ we get C(JL)^bχ^{M−s}λJ^T, with |z_l|/ℓ_k one factor χ is missing by (4.3); (4.5) for the nodes ω gives C(JL)^bχ^{M−s−1}J^T.
(d2) *All y_l ∈ D_ω, l ∈ 𝒞, and y_{l_0} ∈ Z_ω for some l_0 ∈ 𝒞.* Here |𝒦| ≤ Cℓ_k^{−mn} and ∫_{Z_ω}|f_{l_0}| ≤ C(2^{−k}/J)^{β_{l_0}}z_ω, z_ω = ‖φ_{l_0}1_{Z_ω}‖_{L^{p_{l_0}}(σ)}, Σz_ω^{p_{l_0}} ≤ 1. Let T_0 = T−1/p_{l_0}. The sum over ω is at most
 C(JL)^bχ^{M−s}J^{−β_{l_0}}Σ_ω2^{−kT_0}Π_𝒫b_ω^{(l)}z_ωΠ_{l∈𝒞∖l_0}inf_{D_ω}Φ_l ≤ C(JL)^bχ^{M−s}J^{−β_{l_0}+T_0} = C(JL)^bχ^{M−s}J^{T−1} ≤ C(JL)^bχ^{M−s−1}J^T
(exponents p_l (𝒫), p_{l_0}, 1/T_0, and (4.4); for s = 1 there is no last factor).
(d3) *Some y_l ∉ D_ω, l ∈ 𝒞.* Let ν ⊋ ω be the smallest node that contains all points; |𝒦| ≤ Cϱ_ν^{−mn}. If ν = (ω⁻,ς,b′′) with ω = ω⁻ς, then ϱ_ν = 2^{L−b′′}ℓ_k, some y_{l_0} is in E_ν and σ(E_ν) ≤ C2^{−k}/(JL); as in (d2) with the additional factor 2^{−(L−b′′)mn}, summable over b′′. For all larger ν (ν ⊇ ω⁻) use Π_𝒞∫_{D_ν}|f_l| ≤ C2^{−k(ν)s}inf_{D_ω}ΠΦ_l; the numbers ϱ_ν^{−mn}2^{−k(ν)s} = (ϱ_ν^{−n}2^{−k(ν)s/m})^m grow geometrically towards small ν up to boundedly many exceptions per level, so their sum is ≤ C(ℓ_{k−1})^{−mn}2^{−(k−1)s} ≤ Cλ^{mn}ℓ_k^{−mn}2^{−ks}, and the contribution is ≤ Cλ^{mn}(JL)^bχ^{M−s}J^T ≤ C.
(e) *Variables outside D_∅.* Off D_∅ and for 3/8 < |y| μ ≈ (JL)^{−1}, and there are no peaks. Split every f_l into its parts on {|y| ≤ 3/8} and {|y| > 3/8}. The term with all parts on {|y| > 3/8} is bounded without weights (constants cancel): ≤ C. In the remaining terms that are not covered by (a)–(d) some f_{l′} lives on {|y| ≤ 3/8} and some other function on {|y| > ½}. (A term whose functions all live in D_∅ is covered by (a)–(d).) With r = max|y_l| ≥ ½ we have ϱ(y) ≥ r/4, so |𝒦| ≤ Cr^{−mn} ≤ CΠ_{l≠l′}max(1,|y_l|)^{−n}, and by Hölder's inequality ∫|f_l|max(1,|y|)^{−n} ≤ C(JL)^{e_l}χ for l ∈ 𝒫 and ≤ C for l ∈ 𝒞. These terms are ≤ C(JL)^bχ^{M−s} ≤ C(JL)^bχ^{M−s−1}J^T. This proves (ii).

**4.5 The characteristic.** For a cube Q of side r let x_Q = ⟨σ⟩_Q^bΠ_𝒫⟨σ_l⟩_Q^{β_l}. *First kind:* Q meets some B_ω, r ≤ ρℓ_{|ω|}/√n. After a dilation the weights are h, g_l. If dist(0,Q) ≥ r or r ≤ δ, they are comparable to constants on Q and x_Q ≤ C. Otherwise Q ⊂ B(0,Cr), ⟨h⟩_Q^b ≤ Cr^{nb′+(M−s)/4}, ⟨g_l⟩_Q^{β_l} ≤ Cr^{−nβ_l}χ; so x_Q ≤ Cχ^{M−s}. *Other cubes:* If Q ⊂ D_∅, let ν be the smallest node with Q ⊂ D_ν. If r < c_0ϱ_ν, then Q ⊂ E_ν^*, Q meets no peak (else it is of the first kind), and the weights are comparable to constants on Q. If r ≥ c_0ϱ_ν, then ⟨σ⟩_Q ≤ Cϱ_ν^{−n}2^{−k(ν)}. On D_ν μ ≥ c(JL)^{−1}2^{−k(ν)}ϱ_ν^{−n} (2^{−k(ν′)}ϱ_{ν′}^{−n} does not decrease from a node to its child), and the peaks in D_ν belong to words ω ⊃ ν^♯; their σ_l-masses are ≤ Cχ^{p_l′}((JL)2^{|ω|}ℓ_{|ω|}^n)^{b/b′}ℓ_{|ω|}^n and form a geometric series. So ⟨σ_l⟩_Q ≤ Cχ^{p_l′}((JL)2^{k(ν)}ϱ_ν^n)^{b/b′} and x_Q ≤ Cχ^{M−s}(JL)^b. If Q meets the complement of D_∅, then either the weights are comparable to constants on Q, or r ≥ c and the same bound holds with ν = ∅. For Q = [−1,1]^n: ⟨σ⟩_Q ≥ c, σ_l(Q)^{β_l} ≥ σ_l(B_∅)^{β_l} ≥ c(JL)^{e_l}χ, so x_Q ≥ c(JL)^bχ^{M−s}. This is (i).

**4.6 The sparse operator.** Let Q_ω ⊃ D_ω, ω ∈ 𝒬, be cubes of 3^n dyadic lattices with ℓ_{|ω|} ≤ ℓ(Q_ω) ≤ 6ℓ_{|ω|}; those in one lattice are 2-Carleson (DW, end of Section 5.4). Let f_l = σ1_{D_∅} for l ∈ 𝒞, f_l = Σ_{ω∈𝒬}(2^{−|ω|}/(Jσ_l(B_ω)))^{1/p_l}σ_l1_{B_ω} for l ∈ 𝒫. Then ‖f_l‖_{X_l} ≤ C. By σ_l(B_ω)^{β_l} ≈ 𝔪_l(ω)χ and (4.2), with k = |ω|,
 |Q_ω|Π_{l=1}^M⟨f_l⟩_{Q_ω} ≥ cℓ_k^{−mn}2^{−ks}(2^{−k}/J)^{1−T}(JL)^b2^{kb}ℓ_k^{mn}χ^{M−s} = c(JL)^bχ^{M−s}J^{T−1}2^{−k},
because s+1−T−b = 1. The sum over ω ∈ 𝒬 is ≥ c(JL)^bχ^{M−s}J^T = cJ^sL^{s−T}χ^{M−s}. For one of the 3^n lattices this gives (iii). ∎

**4.7 Claim 2 of the first part: PROVED, level 1.** Let 1 ≤ k ≤ m. Take s = k and for 𝒞 the indices of k smallest of the numbers p_1,…,p_M; so T = S_k and (k−T)/θ+m+1−k = ε_k. Since J = χ^{1/θ}, (i) says K ≈ L^{k−T}χ^{ε_k}; in particular [w⃗_J] = K^p → ∞. By (ii), (iii)
 ‖A_{𝒮_J,m}‖/N_2 ≥ cL^{−T}χ ≥ cL^{−T−(k−T)/ε_k}K^{1/ε_k} ≥ cL^{−3/2}[w⃗_J]^{1/(pε_k)},
because T < 1 and (k−T)/ε_k < θ ≤ ½. Finally L ≤ C log J ≤ C log(e_0+[w⃗_J]). (So the claim holds even with the power −3/2.) ∎

**4.8 Claim 2 of the second part (powers of the norm): PROVED, level 1.** With the same choice N_2 ≤ C(JL)^kχ^{m−k} = CL^kχ^{κ_k}, since J^k = χ^{k/θ} and k/θ = k·max(2,1/S_k); and ‖A_{𝒮_J,m}‖ ≥ cJ^kχ^{m+1−k} = cχ^{κ_k+1}. If ‖A_{𝒮,m}‖ ≤ C_βN_2^β for all w⃗, 𝒮, then β > 0 (N_2 ≥ c, ‖A‖ → ∞) and χ^{κ_k+1} ≤ C(C_0,β)(log χ)^{Cβ}χ^{βκ_k} for all large J; so β ≥ 1+1/κ_k. ∎
(Both statements use 2-Carleson families. For 1 < Λ < 2 split them as in DW, Section 7.3. For Λ = 1 the families consist of disjoint cubes; the exponents γ_2, β_∗ in the claims have to be understood for Λ > 1, as in DW, Corollary 4.)

## 5. Claim 3 of the first part and its consequences: PROVED, level 1

By Section 4.7 γ_2 ≥ 1/(pε_k) for 1 ≤ k ≤ m, and by Section 3 (a power of the logarithm is smaller than every positive power of [w⃗] ≥ 1) γ_2 ≤ 1/(p𝔢), 𝔢 = min(ε_1,…,ε_{m−1},2m−2+2/q_M). Since S_m = 1−1/q_M ≥ ½, ε_m = 1+2(m−S_m) = 2m−1+2/q_M > 2m−2+2/q_M ≥ 𝔢. So the claim follows as soon as
 min(ε_1,…,ε_{m−1}) ≤ 2m−2+2/q_M, (5.1)
because then 𝔢 = min_{1≤k≤m−1}ε_k = min_{1≤k≤m}ε_k.
We use: S_k ≥ k/M (the k largest of M numbers with the sum 1); if S_k ≥ ½, then ε_k = m+1+k−2S_k; if S_k ≤ ½, then ε_k = m−k+k/S_k ≤ m−k+M = 2m+1−k.
*m ≥ 5.* Take k = 3 ≤ m−1. If S_3 ≤ ½, then ε_3 ≤ 2m−2. If S_3 ≥ ½, then ε_3 ≤ m+3 ≤ 2m−2. So (5.1) holds.
*m = 3.* If q_1 ≤ 2, then ε_1 = m+2−2/q_1 ≤ m+1 = 4. If 2 ≤ q_1 ≤ 2+2/q_4, then ε_1 = m−1+q_1 = 2+q_1 ≤ 4+2/q_4. So (5.1).
*m = 4.* If q_1 ≤ 2, then ε_1 ≤ 5 < 6. If 2 ≤ q_1 ≤ 3+2/q_5, then ε_1 = 3+q_1 ≤ 6+2/q_5. If S_2 = 1/q_1+1/q_2 ≥ ½, then ε_2 = 7−2S_2 ≤ 6. So (5.1). ∎

**(a)** p_i = p′ = m+1: S_k = k/(m+1); ε_k = 2m+1−k for k ≤ (m+1)/2 and ε_k = m+1+k(m−1)/(m+1) for k ≥ (m+1)/2; p = (m+1)/m.
m = 5: ε_2 = 9, ε_3 = 8, ε_4 = 26/3, ε_5 = 28/3: min 8, γ_2 = 5/(6·8) = 5/48. m = 6: ε_3 = 10, ε_4 = 69/7, ε_5 = 74/7: min 69/7, γ_2 = (6/7)(7/69) = 2/23. m = 7: ε_3 = 12, ε_4 = 11, ε_5 = 47/4: min 11, γ_2 = 7/(8·11) = 7/88. m = 3: ε_1 = 6, ε_2 = 5, ε_3 = 11/2, 2m−2+2/q_M = 9/2: so 1/(p·5) = 3/20 ≤ γ_2 ≤ 1/(p·9/2) = 1/6. All values of (a) are confirmed.
**(b)** If p ≥ 2, then q_1 = p′ ≤ 2 (p_i > p ≥ 2 ≥ p′), S_k ≥ S_1 = 1/p′ ≥ ½, ε_{k+1}−ε_k = 1−2/q_{k+1} ≥ 0 because 1/q_{k+1} ≤ 1−1/q_1 ≤ ½. So min_kε_k = ε_1 = m+2−2/p′ = m+2/p. For m ≥ 3 it is ≤ m+1 ≤ 2m−2, so (5.1) holds and γ_2 = 1/(p(m+2/p)) = 1/(mp+2). Confirmed.

## 6. Claim 1 of the second part (upper bound by a power of the norm): PROVED, level 1

**Lemma 5 (pruning).** Let ℛ be an (i,I)-family. There is a decomposition ℛ = ℛ^♭∪ℛ^♯ with Σ_{ℛ^♭}λ_R ≤ C and Σ_{R∈ℛ^♯,R⊂Q}σ_i(R) ≤ CBσ_i(Q) for all dyadic Q.
*Proof.* Let R ∈ ℛ^♭ if there is an R′ ∈ 𝒮, R′ ⊃ R, with ⟨g_i⟩_{R′} > K_1^{C_5}⟨g_i⟩_R, K_1 = e+K. For R ∈ ℛ^♭ γ_i(R) ≤ 2K_1^{−C_5}inf_RM_{σ_i}g_i, and σ_i(R) ≤ CK^{1/β_i}σ_i(E_R) (DW (2.5) with E = E_R). So Σ_{ℛ^♭}γ_i(R)^{p_i}σ_i(R) ≤ CK_1^{1/β_i−C_5p_i}∫(M_{σ_i}g_i)^{p_i}σ_i ≤ CK_1^{1/β_i−C_5p_i}. By (1.1), Hölder's inequality and Σ_{R∈𝒮}γ_k(R)^{p_k}σ_k(R) ≤ CK^{1/β_k} (DW (2.9)) Σ_{ℛ^♭}λ_R ≤ C for a large C_5 = C_5(m,p_l).
For the second statement it is enough to take Q = R_0 ∈ ℛ^♯ (add over the maximal cubes in Q). Let A = ⟨g_i⟩_{R_0}. For R ∈ ℛ^♯, R ⊊ R_0, we have π_i(R) ⊊ R_0 (as in the proof of Lemma 1(b)), and for a given F the cubes R with π_i(R) = F are disjoint. So the sum is at most σ_i(R_0)+Σ_zΣ_{F∈V_z,F⊂R_0}σ_i(F), with the classes V_z of Lemma 1, and only z with 2^{(z+1)/2} ≥ ½K_1^{−C_5}A occur. By Lemma 1(a) the inner sum is ≤ Cσ_i(∪{F ∈ V_z: F ⊂ R_0}) ≤ C min(1,2^{−z/2}A)σ_i(R_0). For 2^{z/2} ≥ A the sum over z is geometric; there are at most C log K_1 ≤ CB smaller z. ∎

**Notation.** Let I^c ≠ ∅, T = Σ_{l∈I^c}1/p_l and Ξ(E) = Π_{l∈I^c}σ_l(E)^{1/(Tp_l)}. The exponents have the sum 1, so by Hölder ΣΞ(E_j) ≤ Ξ(E) for disjoint E_j ⊂ E. For a finite family ℛ let Y = Y(ℛ) ≥ 1 be the largest of the numbers Ξ(R_0)^{−1}Σ_{R∈ℛ,R⊂R_0}Ξ(R), R_0 ∈ ℛ. By Hölder and σ_l(R) ≤ CK^{1/β_l}σ_l(E_R) we have Y ≤ CK^C.

*Decay.* Let 𝒳 ⊂ ℛ, R_0 ∈ 𝒳, and let X_g be the sum of Ξ(R) over the R ∈ 𝒳, R ⊂ R_0, for which exactly g cubes of 𝒳 satisfy R ⊊ R′ ⊂ R_0. X_g decreases in g (superadditivity), X_0 = Ξ(R_0), ΣX_g ≤ YΞ(R_0). So X_G ≤ ½Ξ(R_0) for G := ⌈2Y⌉, and by iteration X_g ≤ 2^{−⌊g/G⌋}Ξ(R_0). (6.1)

**Lemma 6.** Let ℛ be an (i,I)-family of level a in the case (β). Then
(A) Σ_{R∈ℛ}λ_R ≤ CB+CN(YB)^{1/2}.
(B) If ℛ = ℛ^♯ (Lemma 5), then aY^{T−1/2} ≤ CB^{1/2}N.

*Proof of (A).* For Q ∈ ∪_{l∈I^c}F_l let ℛ(Q) be the set of the R ∈ ℛ for which Q is the smallest cube of ∪_{l∈I^c}F_l that contains R, and ℛ_g(Q) the set of those R that are strictly contained in exactly g cubes of ℛ(Q). For R ∈ ℛ(Q) and l ∈ I^c γ_l(R) = ⟨g_l⟩_{π_l(Q)} =: γ_l(Q). By (6.1) Σ_{R∈ℛ_g(Q)}Ξ(R) ≤ 2^{−⌊g/G⌋}Ξ(Q). With (1.1) and Hölder (exponents p_k, k ∈ I, and 1/T)
 Σ_{R∈ℛ_g(Q)}λ_R ≤ CaΠ_{k∈I}(Σ_{R∈ℛ(Q)}γ_k(R)^{p_k}σ_k(R))^{1/p_k}·Π_{l∈I^c}γ_l(Q)σ_l(Q)^{1/p_l}·2^{−T⌊g/G⌋}.
Add over Q (Hölder, (1.2), DW (2.9)): the cubes of the generation g contribute at most CaBK^C2^{−T⌊g/G⌋}, and those with g > G_1 := C_6G log(e+K) together at most CB, if C_6 is large (a ≤ K, G ≤ CK^C). For g ≤ G_1 let ℛ_{(l)}, l ∈ I^c, be the set of the R ∈ ℛ_g(Q), Q ∈ F_l, where l is the smallest index in I^c with Q ∈ F_l. If R, R′ ∈ ℛ_{(l)} have the same π_l = F, then F = Q for both; the cubes of one generation are disjoint. So ℛ_{(l)} is l-spread with constant G_1+1. The functions i, l see each other in all these cubes. (1.3) with u_R = γ_i(R)σ_i1_U, v_R = γ_l(R)σ_l1_{U′} and (1.2) give Σ_{ℛ_{(l)}}λ_R ≤ CN(G_1+1)^{1/2} ≤ CN(YB)^{1/2}.

*Proof of (B).* Choose R_0 ∈ ℛ with Σ_{R∈ℛ,R⊂R_0}Ξ(R) = YΞ(R_0). Let 𝒳 be the set of the R ∈ ℛ, R ⊂ R_0, that are strictly contained in less than 4G cubes of ℛ inside R_0. By (6.1) for ℛ the other R contribute at most Σ_{g≥4G}2^{−⌊g/G⌋}Ξ(R_0) ≤ (G/8)Ξ(R_0) ≤ (3/8)YΞ(R_0) (G ≤ 3Y). So Σ_𝒳Ξ(R) ≥ ½YΞ(R_0), and every point lies in at most 4G ≤ 12Y cubes of 𝒳.
Let μ_R = Ξ(R)/Σ_{𝒳}Ξ(R′), and β_k(R) = (μ_R/σ_k(R))^{1/p_k} for k ∈ I. Fix l_0 ∈ I^c. We use (1.3) for 𝒳 and the places i, l_0 with
 u_R = β_i(R)σ_i1_U, v_R = σ_{l_0}1_{U′}, h_k = σ_ksup_{R∈𝒳}β_k(R)1_R (k ∈ I∖{i}), h_l = σ_l1_{R_0} (l ∈ I^c∖{l_0}).
The left side is ≥ cΣ_𝒳|R|Π_{k∈I}β_k(R)⟨σ_k⟩_RΠ_{l∈I^c}⟨σ_l⟩_R = cΣ_𝒳x_RΠ_{k∈I}β_k(R)σ_k(R)^{1/p_k}Π_{l∈I^c}σ_l(R)^{1/p_l} ≥ caΣ_𝒳μ_R^{1−T}Ξ(R)^T = ca(Σ_𝒳Ξ(R))^T ≥ ca(½YΞ(R_0))^T.
On the right side: ‖(Σv_R²)^{1/2}‖_{X_{l_0}} ≤ (12Y)^{1/2}σ_{l_0}(R_0)^{1/p_{l_0}}; ‖h_k‖_{X_k}^{p_k} ≤ Σ_𝒳β_k(R)^{p_k}σ_k(R) = 1; Π_{l∈I^c}σ_l(R_0)^{1/p_l} = Ξ(R_0)^T; and
 D_i := ‖(Σ_𝒳β_i(R)²1_R)^{1/2}‖_{L^{p_i}(σ_i)} ≤ CB^{1/2}, while Σ_𝒳β_i(R)^{p_i}σ_i(R) = 1. (6.2)
For p_i ≤ 2 D_i ≤ 1. For p_i > 2 let ‖u‖ = 1 in L^{q}(σ_i), 1/q = 1−2/p_i, u ≥ 0. Then Σβ_i(R)²∫_Ruσ_i = Σβ_i(R)²σ_i(R)^{2/p_i}·σ_i(R)^{1/q}⟨u⟩_R^{σ_i} ≤ (Σσ_i(R)(⟨u⟩_R^{σ_i})^q)^{1/q} ≤ (CB)^{1/q} by Carleson's embedding theorem, because 𝒳 ⊂ ℛ^♯ is σ_i-Carleson with the constant CB. So D_i ≤ (CB)^{1/2−1/p_i}. Thus ca(½Y)^TΞ(R_0)^T ≤ CN·B^{1/2}·Y^{1/2}Ξ(R_0)^T, which is (B). ∎

**Proposition 7.** Let I^c ≠ ∅ and let ℛ be an (i,I)-family of level a in the case (β). Let e be as in (3.2), T = T(I). Then
 Σ_ℛλ_R ≤ CB(1+Na^{1/e}); and if T > ½, also Σ_ℛλ_R ≤ CB(1+N(BN/a)^{1/(2T−1)}). (6.3)
*Proof.* The first bound is the proof of Proposition 3, case (β). For the second one use ℛ = ℛ^♭∪ℛ^♯; ℛ^♯ is again an (i,I)-family in the case (β). By Lemma 6(B) Y^{1/2} ≤ (CB^{1/2}N/a)^{1/(2T−1)}, and (A) gives Σ_{ℛ^♯}λ_R ≤ CB+CNB^{1/2}Y^{1/2}. (a ≤ C_9N, so BN/a ≥ c and the constants C^{1/(2T−1)} are harmless.) ∎

**Proof of Claim 1 of the second part.** Let κ(I) = e if T(I) ≤ ½ and κ(I) = e+2T(I)−1 if T(I) > ½. For |I| ≥ 2, s = |I^c| ∈ {1,…,m−1}, |I| = m+1−s, (3.2) gives
 T ≤ ½: κ(I) = m+1−s+(s−T)/T = m−s+s/T; T > ½: κ(I) = m+1−s+2(s−T)+2T−1 = m+s = m−s+2s.
So κ(I) = m−s+s·max(2,1/T) ≥ κ_s, because T ≤ S_s. For I = {i} (s = m, T = 1−1/p_i): T > ½ gives κ(I) = 2(m−T)+2T−1 = 2m−1, and T ≤ ½ gives κ(I) = (m−T)/T = m/T−1 ≥ 2m−1. Hence κ(I) ≥ 𝔫 for all I with I^c ≠ ∅.
Let Θ_I(a) = min(a^{1/e},(BN/a)^{1/(2T−1)}) if T > ½ and Θ_I(a) = a^{1/e} if T ≤ ½, for a ≤ C_9N; Θ_I(a) = 0 for a > C_9N, and Θ_I = 1 (a ≤ C_9N) if I^c = ∅. As in the proof of Proposition 3, by induction on |I^c|, every (i,I)-family of level a satisfies Σλ_R ≤ CB(1+NΣ_{I′⊃I}Θ_{I′}(a)); in the case (β) by Proposition 7, in the case (α) by the bound CB^{1/2}N.
Sum over a = 2^ν. If T ≤ ½, Σ_{2^ν≤C_9N}2^{ν/e} ≤ CN^{1/e}. If T > ½, one entry of the minimum increases and the other one decreases geometrically in ν; they are equal for a^{1/e+1/(2T−1)} = (BN)^{1/(2T−1)}, that is a^{1/e} = (BN)^{1/(e+2T−1)}; so Σ_νΘ_I(2^ν) ≤ C(BN)^{1/κ(I)}. Together, since N ≥ c, B ≤ C log(e+N) and the number of levels is ≤ CB,
 ‖A_{𝒮,m}‖ ≤ C(B²+B²N+BN·(BN)^{1/𝔫}) ≤ CN^{1+1/𝔫}(log(e+N))^2.
(The term B²N comes from the families with I^c = ∅, at most CB levels. In the last step (BN)^{1/κ(I)} ≤ C(BN)^{1/𝔫}, 1/𝔫 ≤ 1 and N ≥ c are used.) As 2 ≤ m+1, this is Claim 1 with a better power of the logarithm. ∎

## 7. Claims 3 and 4 of the second part, and the consequences: PROVED, level 1

**Claim 3.** (i) Let p_min = q_1 ≤ 2. Then S_k ≥ S_1 ≥ ½ for all k, so κ_k = m+k and min(κ_1,…,κ_{m−1},2m−1) = m+1 (m ≥ 2). Section 6: β_∗ ≤ 1+1/(m+1); Section 4.8 with k = 1: β_∗ ≥ 1+1/(m+1). (If p ≥ 2, then p_min = p′ ≤ 2.)
(ii) Let m ≥ 3. S_{m−1} ≥ (m−1)/(m+1) ≥ ½, so κ_{m−1} = 2m−1 and 𝔫 = min(κ_1,…,κ_{m−1}). Sections 6 and 4.8 (k ≤ m−1) give the claim. (κ_m = 2m is larger.) ∎

**Claim 4.** Let n = 1, m = 2, q_1 = p_min > 2. *Lower bound:* κ_1 = m−1+q_1 = 1+p_min, Section 4.8. *Upper bound.* We follow DW, Section 6.4: by DW Lemma 6.5 it is enough to consider finite η-thin families 𝒮 of good split intervals. Let ℛ be an (i,I)-family of level a.
– |I| = 3: Σλ_R ≤ CB^{1/2}N.
– |I| = 2, I^c = {l}: T = 1/p_l < ½; the case (γ) does not occur (it needs two indices in I^c), and in the case (β) Proposition 7 gives CB(1+Na^{1/e}), e = 2+(1−T)/T = 1+p_l ≥ 1+p_min, with a ≤ C_9N. (Section 2 and Proposition 3 use only (α)–(γ) and work for good split intervals as well.)
– I = {i}: DW, Section 6.4, (a)–(c), divides ℛ into three parts. The *unbalanced* intervals contribute at most C plus the sums over boundedly many (i,{i,k})-families. The *first kind* of balanced intervals contributes at most CN. For the *second kind* ℛ′: i sees every l ≠ i in every R ∈ ℛ′, so ℛ′ is in the case (β) with I^c = {l: l ≠ i}, T = 1−1/p_i > ½; and there are disjoint H_R ⊂ E_R, |H_R| ≥ c|R|, with Σ_{ℛ′}t_i(R)^{β_i}λ_R ≤ CN and Σ_{ℛ′}t_l(R)^{1/2}λ_R ≤ CN for l ≠ i, which gives Σ_{ℛ′}λ_R ≤ CNa^{1/e}, e = 1+2(2−T) = 5−2T. Lemmas 5 and 6 apply to ℛ′ (they need only the case (β)): Σ_{ℛ′}λ_R ≤ CB(1+N(BN/a)^{1/(2T−1)}).
If one of these families is not empty, a ≤ CN; otherwise only the terms CB remain. Sum over a = 2^ν as in Section 6: |I| = 2 gives CB²+CBN^{1+1/(1+p_min)}, and ℛ′ gives BN(BN)^{1/(e+2T−1)} = BN(BN)^{1/4}. Since p_min ≤ 3 (three numbers 1/q_l with the sum 1), 1+p_min ≤ 4, and
 ‖A_{𝒮,2}‖ ≤ CN_2^{1+1/(1+p_min)}(log(e+N_2))^2.
So β_∗ ≤ 1+1/(1+p_min). ∎ (The computer-verified fields of DW Lemma 6.3 are used here, through DW Section 6.4 (c).)

**Consequences.** (a) m = 2, p_1 = p_2 = 4, p = 2: p_min = p′ = 2, Claim 3(i): β_∗ = 1+1/3 = 4/3. (b) m = 3: S_2 ≥ 2/4, so κ_2 = 5, κ_1 = 2+max(2,p_min); for p_min ≤ 3 the minimum is κ_1, for p_min ≥ 3 it is 5: β_∗ = 6/5. (c) S_k = k/(m+1), κ_k = m−k+max(2k,m+1): m = 3: 6, 5; m = 4: 8, 7, 7; m = 5: 10, 9, 8, 9; m = 6: 12, 11, 10, 10, 11 (k = 1,…,m−1). Minima 5, 7, 8, 10, so β_∗ = 6/5, 8/7, 9/8, 11/10. All confirmed.

**Result for the first file: all claims and consequences are PROVED at level 1** (with Λ > 1 understood in the definitions of γ_2 and β_∗, and with smaller powers of the logarithms than claimed).

---

# Part II. The second file (one weight, L log L)

LL = paper/multilinear-llogl, MSR = paper/sparse-information-loss-multilinear.

## 8. Plan for the fifth part (found at level 1; the proofs follow)

q = 1/m, F = (P,V) = −∇U, A = DF = −D²U, D = ΔU ≥ 0 (LL Lemma 2.2), u = Poisson extension of f.
1. ∫ζ²f log(f/⟨f⟩) is, up to O(∫f), equal to ∫∫tζ²|∇u|²/u dxdt and to ∫∫ζ²|∇h_s|²/h_s dxds, h_s = e^{sΔ}f.
2. All "second order" quantities are bounded by it: ∫∫ζ²(tP^{q−2}|A|²+P^{q−1}D)dxdt ≤ C∫∫ζ²|∇h_s|²/h_s+C∫f. (Heat representation U = c∫h_s^ms^{−1/2}e^{−t²/4s}ds, and P(x,t) ≥ c h_s(x)^m(t/√s)e^{−t²/4s}.)
3. Green's formula with the weight tζ² for Φ = C_1|F|^q+u log(u/|F|^q), whose boundary values are ≤ C(f+|T(f)|^{1/m}).
4. Where |V| ≥ KP: ΔΦ is |∇u|²/u up to errors with a factor K^{−c}.
5. Where |V| ≤ KP and t|DF| ≤ ε_1P in a large hyperbolic ball: Δ|F|^q is positive in the mean. Pointwise |A|²−(2−q)|AF̂|² can be negative for n ≥ 2, but by local integrations by parts it can be replaced by t^{2k−4}(|D^kU|²−(2−q)|D^kU[F̂]|²), and for trace-free symmetric tensors of order k in n+1 variables |B[e]|² ≤ (½+O(1/k))|B|². As (2−q)/2 < 1, this is positive for large k.
6. The rest of the points is near 𝔅.
Claim 2(a) follows from Claim 1, because for flat σ the set 𝔅 is empty for t < cℓ(I); Claim 2(b) follows as in LL, Section 5.

## 9. Fifth part, preparations

**Normalization.** The inequality of Claim 1 is invariant under translations, dilations and f → cf (P^{1/m}, |T(f)|^{1/m} scale like f; 𝔅 does not change). So let ℓ(I) = 1, ∫f = 1, f bounded, f = 0 off I^*. Put d = mn, q = 1/m ≤ ½, N = n+1; ∇ and D^i are derivatives in all N variables (x,t); A = DF = −D²U; |A| is the Hilbert–Schmidt norm. C depends on n, m only.

**9.1 Heat representation.** k_s(z) = (4πs)^{−n/2}e^{−|z|²/4s}, h_s = k_s*f. From ∫_0^∞s^{−(d+1)/2}e^{−a/s}ds = Γ((d−1)/2)a^{−(d−1)/2}
 U = c_d∫_0^∞h_s^m g ds, g = s^{−1/2}e^{−t²/4s}; P = (c_dt/2)∫_0^∞h_s^ms^{−3/2}e^{−t²/4s}ds; D := ΔU = c_dm(m−1)∫_0^∞h_s^{m−2}|∇h_s|²g ds ≥ 0. (9.1)
(∂_t²g = ∂_sg, ∂_sh = Δh, and Δ_x(h^m) = ∂_s(h^m)+m(m−1)h^{m−2}|∇h|²; integrate by parts in s.) So div F = tr A = −D and ΔF = −∇D.
**9.2 Pointwise bounds.** The kernel (t²+|z|²)^{−(d−1)/2} of U is homogeneous, so its derivatives of order i+1 ≥ 2 are ≤ C_it^{−i}·t(t²+|z|²)^{−(d+1)/2}. Hence
 t^i|D^iF| ≤ C_iP (i ≥ 1), tD ≤ CP, t²|∇D| ≤ CP. (9.2)
In particular P changes at most by e^{Cr} over a hyperbolic distance r in the half space (metric (|dx|²+dt²)/t²).
Let u(x,t) = ∫h_sdν_t(s), dν_t = (t/(2√π))s^{−3/2}e^{−t²/4s}ds (a probability measure); this is the Poisson extension of f, Δu = 0, t|∇u| ≤ Cu, and by Jensen P = c_d√π∫h_s^mdν_t ≥ c_d√πu^m, so
 u ≤ C_7P^q ≤ C_7|F|^q. (9.3)
**9.3 Integrals of |F|^q.** For 0 < t ≤ 1: ∫_{2I}|F(x,t)|^qdx ≤ C(1+log(1/t)). (9.4)
Indeed |F|^q ≤ Ct^{−n}; P ≤ C(Mf)^m, and |V| ≤ C(T_*f+(Mf)^m) with the maximal truncations T_* of the operators R_j^{(i)}(f,…,f), which are of weak type (1,…,1;1/m) (Grafakos–Torres 2002, Cotlar type inequality). So |{x ∈ 2I: |F|^q > λ}| ≤ C/λ; integrate over 0 < λ < Ct^{−n}.
**9.4 Cut-offs.** ζ ∈ C_c^∞((5/4)I), 0 ≤ ζ ≤ 1, ζ = 1 on I; η(t) = 1 for t ≤ t_0, = 0 for t ≥ 2t_0, smooth at the scale t_0; ϖ = ζ²η; t_0 ≤ 1/8 will be chosen at the end. For i ≥ 1
 t^i|D^iϖ| ≤ C_i(t+1_{[t_0,2t_0]}(t))1_{I^∘}(x). (9.5)
*Remark (R).* If a function is bounded by C|F|^q/t, then by (9.4) its integral against (t+1_{[t_0,2t_0]}) over I^∘×(0,2t_0) is ≤ C(1+log(1/t_0)) =: C(t_0). So **all terms in which a derivative falls on ϖ will be ≤ C(t_0)**; we do not repeat this.
**9.5 Boundary values.** (LL Lemma 2.1.) For a.e. x F(x,t) → F(x,0) = (cf^m, (d−1)mT(f)) as t → 0, sup_t‖F(·,t)‖_{L²} < ∞, and t^i|D^iF| → 0 for i ≥ 1. If Ψ is a function with |Ψ|+t|∇Ψ| ≤ C|F|^q, Ψ → Ψ(x,0) and t∂_tΨ → 0 a.e., then Green's formula on {t > ε}, ε → 0, gives (the functions |F(·,ε)|^q are bounded in L^{2/q})
 ∫∫tϖΔΨ dxdt = ∫ζ²Ψ(x,0)dx+∫∫ΨΔ(tϖ)dxdt, |second term| ≤ C(t_0). (9.6)
In the same way no boundary terms at t = 0 arise in the integrations by parts below: they contain a factor ε^{i}|D^iF|·|F|^{q−1} ≤ C|F|^q that tends to 0.
**9.6 The master energy.** Let 𝓘 = ∫_0^1∫ζ²|∇h_s|²/h_s dxds, E_0 = ∫∫tϖ|∇u|²/u dxdt. Then
 |𝓘−∫ζ²f log f| ≤ C, |E_0−∫ζ²f log f| ≤ C(t_0), ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ 𝓘+C. (9.7)
*Proof.* d/ds∫ζ²h log h = ∫ζ²(Δ(h log h)−|∇h|²/h) = ∫h log h Δζ²−∫ζ²|∇h|²/h. As h_s ≤ Cs^{−n/2}, |h log h| ≤ C+Ch(1+log(1/s)), ∫h_s = 1. Integrate over (0,1). For E_0 use (9.6) with Ψ = u log u, ΔΨ = |∇u|²/u; here |u log u| ≤ C+Cu(1+log(1/t)), so the second term in (9.6) is ≤ C(t_0) (again by ∫u(·,t) ≤ 1). The last inequality: f log(e+f/⟨f⟩_{I^*}) ≤ f log f+Cf+C, f log f ≥ −1/e. (𝓘 < ∞, since f is bounded.) ∎

**Lemma 8.** E_1 := ∫_0^1∫tζ²P^{q−2}|A|²dxdt and E_2 := ∫_0^1∫ζ²P^{q−1}D dxdt satisfy E_1+E_2 ≤ C_2(𝓘+1).
*Proof.* (i) For σ ∈ [s,2s] h_σ(x) ≥ 2^{−n/2}h_s(x), because e^{−|z|²/4σ} ≥ e^{−|z|²/4s}. So (9.1) gives P(x,t) ≥ c(t/√s)e^{−t²/4s}h_s(x)^m, and P^{q−1} ≤ C h_s^{1−m}(t/√s)^{q−1}e^{(1−q)t²/4s} for all s,t. Hence for α ∈ {0,1}
 ∫_0^1P(x,t)^{q−1}(t²/s)^αs^{−1/2}e^{−t²/4s}dt ≤ Ch_s(x)^{1−m}∫_0^{1/√s}τ^{q−1+2α}e^{−qτ²/4}dτ ≤ C min(1,s^{−q/2})h_s(x)^{1−m}. (9.8)
(ii) With (9.1): E_2 ≤ C∫∫ζ²min(1,s^{−q/2})h_s^{1−m}h_s^{m−2}|∇h_s|²dxds. For s ≥ 1 and x ∈ I^∘ |∇h_s| ≤ (C/s)h_s (|x−y| ≤ C), h_s ≤ Cs^{−n/2}; so the part s ≥ 1 is ≤ C, and E_2 ≤ C𝓘+C.
(iii) |A|² ≤ C(|∇_xP|²+|D_x²U|²+D²). The term with D²: tP^{q−2}D² ≤ CP^{q−1}D. By Cauchy–Schwarz in (9.1) |∇_xP|² ≤ CPt∫h^{m−2}|∇h|²s^{−3/2}e^{−t²/4s}ds, so tP^{q−2}|∇_xP|² ≤ CP^{q−1}∫h^{m−2}|∇h|²(t²/s)g ds, and (9.8) with α = 1 applies as in (ii). Finally D_x²U = c_d∫(mh^{m−1}D_x²h+m(m−1)h^{m−2}∇h⊗∇h)g ds; the second part is ≤ D in norm, and
 (∫h^{m−1}|D_x²h|g ds)² ≤ ∫h^mts^{−3/2}e^{−t²/4s}ds·∫h^{m−2}|D_x²h|²(s/t)g ds ≤ C(P/t)∫h^{m−2}s|D_x²h|²g ds.
By (9.8), α = 0, E_1 ≤ C(𝓘+1)+C∫∫ζ²min(1,s^{−q/2})s|D_x²h_s|²/h_s dxds; the part s ≥ 1 is ≤ C, since |D_x²h_s| ≤ (C/s)h_s on I^∘ for s ≥ 1.
(iv) Let L = log h, so D_x²h = h(D²L+∇L⊗∇L). We need s|∇h_s|²/h_s ≤ Ch_{2s}: (9.9)
|∇h_s|² ≤ (∫(|z|/2s)k_sf)² ≤ h_s∫(|z|²/4s²)k_s(z)f(x−z)dz and (|z|²/4s)k_s ≤ Ck_{2s}. A computation gives (∂_s−Δ)(h|∇L|²) = −2h|D²L|². [For g_i = ∂_iL, hg_i = ∂_ih solves the heat equation; so h∂_sg_i = 2∇h·∇g_i+hΔg_i and (∂_s−Δ)(hg_i²) = −2h|∇g_i|².] So
 2∫_0^1∫ζ²sh|D²L|² = −[∫ζ²sh|∇L|²dx]_{s=0}^1+∫_0^1∫(ζ²+sΔζ²)h|∇L|² ≤ 𝓘+C
by (9.9), since h|∇L|² = |∇h|²/h. For fixed s integrate by parts: ∫ζ²h|∇L|⁴ = ∫ζ²|∇L|²∇L·∇h = −∫ζ²h(|∇L|²ΔL+2D²L[∇L,∇L])−∫h|∇L|²∇L·∇ζ² ≤ ½∫ζ²h|∇L|⁴+C∫ζ²h|D²L|²+C∫|∇ζ|²h|∇L|².
Multiply by s and integrate; with (9.9) ∫_0^1∫ζ²sh|∇L|⁴ ≤ C(𝓘+1). Together ∫_0^1∫ζ²s|D_x²h|²/h ≤ C(𝓘+1). ∎

## 10. Fifth part, Claim 1: the functional and the three regions

**10.1** Let e = F/|F| and Φ = C_1|F|^q+S, S = u log(u/|F|^q), with C_1 = C_1(n,m) ≥ 1 to be chosen. Since u ≤ C_7|F|^q and z^{−1}log z ≤ 1, |S| ≤ C|F|^q; also t|∇Φ| ≤ CC_1|F|^q and t∂_tΦ → 0 a.e. (9.6) gives
 ∫∫tϖΔΦ dxdt ≤ CC_1∫_{I^∘}(f+|T(f)|^q)dx+C_1C(t_0). (10.1)
Since A is symmetric, ∇|F| = Ae, and (recall ΔF = −∇D)
 Δ|F|^q = q|F|^{q−2}(|A|²−(2−q)|Ae|²−F·∇D), Δlog|F| = |F|^{−2}(|A|²−2|Ae|²−F·∇D),
 ΔS = |∇u|²/u−2q∇u·∇log|F|−quΔlog|F|. (10.2)
Put β = q(C_1|F|^{q−2}−u|F|^{−2}). For C_1 ≥ 2C_7: ½qC_1|F|^{q−2} ≤ β ≤ qC_1|F|^{q−2}. With 2q|∇u||∇log|F|| ≤ ¼|∇u|²/u+4u|A|²|F|^{−2} and (9.3)
 ΔΦ ≥ ¾|∇u|²/u+qC_1|F|^{q−2}(|A|²−(2−q)|Ae|²)−C_{10}|F|^{q−2}|A|²−βF·∇D, C_{10} = C_{10}(n,m). (10.3)
*The last term.* For a Lipschitz weight 0 ≤ w ≤ ϖ (w = ϖχ) we integrate by parts, div F = −D:
 −∫∫twβF·∇D = ∫∫D(wβP−twβD+tF·∇(wβ)).
D ≤ √N|A|, |∇β| ≤ CC_1|F|^{q−3}|A|+C|∇u||F|^{−2}, and Dt|∇u||F|^{−1} ≤ t|∇u|²/(8u)+2tuD²|F|^{−2}, uD²|F|^{−2} ≤ C|F|^{q−2}|A|D. Hence
 −∫∫twβF·∇D ≥ ∫∫wβPD−∫∫tw|∇u|²/(8u)−CC_1∫∫w|F|^{q−2}t|A|D−CC_1∫∫|F|^{q−1}t|∇w|D. (10.4)

**10.2 The cut-offs.** Let ρ = ½log(1+|V|²/P²), so |F| = e^ρP; by (9.2) t^i|D^iρ| ≤ C_i, i ≥ 1. Let R ≥ 1 and ε_1 ∈ (0,1) be parameters, θ ∈ C^∞(ℝ), θ = 0 on (−∞,1], θ = 1 on [2,∞), and let G be a smooth function with |G−dist(·,𝔅_0)| ≤ 1, t^i|D^iG| ≤ C_i (i ≥ 1), where 𝔅_0 = {t|A| ≥ ε_1P, ρ ≤ 4R} and dist is the hyperbolic distance (G = +∞ if 𝔅_0 = ∅). Put
 χ_II = θ(ρ/R), χ_b = (1−χ_II)(1−θ(G/R)), χ_I = (1−χ_II)θ(G/R); χ_I+χ_II+χ_b = 1, t^i|D^iχ| ≤ C_i/R (i ≥ 1), w_• = ϖχ_•.
On supp χ_II |F| ≥ e^RP. On supp χ_b dist(·,𝔅_0) ≤ 2R+1. If z ∈ supp χ_I, then ρ(z) ≤ 2R and dist(z,𝔅_0) ≥ R−1; so in the hyperbolic ball B(z,c_9R) we have ρ ≤ 4R and no point of 𝔅_0, that is, *t|A| < ε_1P on B(z,c_9R)*, c_9 = c_9(n,m) (R large).

**10.3 Region II.** There |F|^{q−2} ≤ e^{−(2−q)R}P^{q−2} and |F|^{q−1} ≤ e^{−(1−q)R}P^{q−1}. By (10.3), (10.4), t|A| ≤ CP, t|∇w_II| ≤ Cϖ/R+(terms with ∇ϖ), and Remark (R) (|F|^{q−1}D ≤ C|F|^q/t):
 ∫∫tw_IIΔΦ ≥ (5/8)∫∫tw_II|∇u|²/u−CC_1e^{−(1−q)R}(E_1+E_2)−C_1C(t_0). (10.5)
**10.4 Near 𝔅_0.** All terms of tΔΦ are ≤ CC_1P^q/t in absolute value: t|F|^{q−2}|A|² ≤ CP^{q−2}P²/t, t|F|^{q−1}|∇D| ≤ CP^{q−1}P/t by (9.2), and t|∇u|²/u ≤ Cu/t. So
 ∫∫tw_bΔΦ ≥ −CC_1∫∫_{supp w_b}P^qdxdt/t. (10.6)

## 11. Region I: positivity in the mean

**Lemma 9 (algebra).** Let B be a symmetric trace-free tensor of order k ≥ 2 on ℝ^N, N ≥ 2, and |e| = 1. Then |B[e]|² ≤ ((N+k−3)/(N+2k−4))|B|², where B[e] is the contraction with e.
*Proof.* Let H(y) = B[y,…,y], a harmonic polynomial of degree k, and ⟨H,H′⟩ = H(∂)H′ (Fischer product). Then ‖H‖² = k!|B|², ∂_eH = kH_{B[e]}, ‖∂_eH‖² = k·k!|B[e]|². Let M_k be the maximum of ‖∂_eH‖²/‖H‖² over harmonic H of degree k; M_1 = 1. Let J = ∂_eH, harmonic of degree k−1, y_e = y·e. Multiplication by y_e is adjoint to ∂_e, so ‖J‖² = ⟨H,y_eJ⟩ = ⟨H,Πy_eJ⟩ ≤ ‖H‖‖Πy_eJ‖, Π = projection to harmonic polynomials. As Δ(y_eJ) = 2∂_eJ and Δ(|y|²∂_eJ) = (2N+4k−8)∂_eJ, Πy_eJ = y_eJ−c|y|²∂_eJ, c = 1/(N+2k−4), and |y|²· is adjoint to Δ, so ‖Πy_eJ‖² = ‖y_eJ‖²−c⟨∂_eJ,Δ(y_eJ)⟩ = ‖J‖²+(1−2c)‖∂_eJ‖². Hence M_k ≤ 1+(1−2c)M_{k−1}, and by induction M_k ≤ k(N+k−3)/(N+2k−4). ∎
The factor tends to ½ for k → ∞. *We fix k = k(n,m) ≥ 2 with* (2−q)(N+k−3)/(N+2k−4) ≤ 1−q/4; this is possible because (2−q)/2 = 1−q/2.

**Lemma 10.** There are C_k and, for every ε_1, a number ε_2 = ε_2(ε_1) with ε_2 → 0 as ε_1 → 0, such that for R ≥ R_0(n,m)
 ∫∫tw_I|F|^{q−2}(|A|²−(2−q)|Ae|²) ≥ (q/8)∫∫tw_I|F|^{q−2}|A|²−δ(E_1+E_2+1)−C(t_0), δ = C_k(1/R+ε_1+ε_2). (11.1)
*Proof.* Put b = |F|^{q−2}, B_i = D^iU (order i ≥ 2; B_2 = −A), D^iU symmetric tensors. By 10.2 there are cut-offs χ^{(0)} = χ_I, χ^{(1)},…,χ^{(k)} with values in [0,1], χ^{(j+1)} = 1 on supp χ^{(j)}, t^i|D^iχ^{(j)}| ≤ C_i, |t∇χ^{(j)}|² ≤ Cχ^{(j)} (j ≥ 1), such that t|A| ≤ ε_1P holds in the hyperbolic balls of radius 1 around the points of 𝒢 := supp χ^{(k)}. By (9.2) (all higher derivatives of F are bounded by C_iPt^{−i}) and interpolation of derivatives in these balls
 t^{i−1}|D^iU| ≤ ε_2P on 𝒢, 2 ≤ i ≤ 3k. (11.2)
Moreover t^i|D^ib| ≤ C_ib, t^i|D^ie| ≤ C_i, and t|∇b| ≤ Cε_1b, t|∇e| ≤ 2ε_1 on 𝒢; bP² ≤ P^q, bP ≤ P^{q−1}, b ≤ P^{q−2}.
*Step 1 (recursion).* Let W = (W_{cc′}) be a symmetric matrix weight and 𝒬_i(W) = ∫∫t^{2i−3}Σ_{c,c′}W_{cc′}⟨(B_i)_c,(B_i)_{c′}⟩, where (B_i)_c = D^{i−1}∂_cU. Since (B_{i+1})_c = ∇(B_i)_c, two integrations by parts give
 𝒬_{i+1}(W) = (2i−1)(i−1)𝒬_i(W)+((2i−1)/2)∫∫t^{2i−2}∂_tW_{cc′}⟨(B_i)_c,(B_i)_{c′}⟩−∫∫t^{2i−1}⟨(B_i)_c,(∇W_{cc′}·∇)(B_i)_{c′}⟩−∫∫t^{2i−1}W_{cc′}⟨(B_i)_c,Δ(B_i)_{c′}⟩. (11.3)
[−∫∫⟨B_c,∇(t^{2i−1}W_{cc′})·∇B_{c′}⟩ contains −(2i−1)∫∫t^{2i−2}W_{cc′}½∂_t⟨B_c,B_{c′}⟩.]
*Step 2 (the last term).* Δ(B_i)_{c′} = D^{i−1}∂_{c′}D. For W = w^{(j)}b(I−τe⊗e), w^{(j)} = ϖχ^{(j)}, τ ∈ {0,2−q}, we move these i derivatives to the other factors: by (11.2) the last term is at most
 C_i∫∫_𝒢D·ϖbt^{i−1}Σ_{l≤i}t^l|D^{i+l}U|+C(t_0) ≤ C_iε_2∫∫ϖbPD+C(t_0) ≤ C_iε_2E_2+C(t_0).
*Step 3 (higher energies).* Let 𝒬′_i(j) = ∫∫t^{2i−3}ϖχ^{(j)}b|B_i|². For j ≥ 1 use (11.3) with W = ϖχ^{(j)}bI: since t|∇χ^{(j)}| ≤ C(χ^{(j)})^{1/2}, the third term is ≤ ¼𝒬′_{i+1}(j)+C_k𝒬′_i(j+1)+C(t_0), the second one ≤ C_k𝒬′_i(j+1)+C(t_0). So 𝒬′_{i+1}(j) ≤ C_k(𝒬′_i(j+1)+ε_2E_2)+C(t_0), and by induction, with 𝒬′_2(j) ≤ ∫∫tϖP^{q−2}|A|² ≤ E_1,
 ∫∫_{supp χ_I}t^{2i−3}ϖb|B_i|² ≤ 𝒬′_i(1) ≤ C_k(E_1+ε_2E_2)+C(t_0), 2 ≤ i ≤ k. (11.4)
*Step 4 (recursion with small errors).* Let W_τ = w_Ib(I−τe⊗e), τ ∈ {0,2−q}. Here t|∇W_τ| ≤ C(1/R+ε_1)ϖb1_{supp χ_I}+(terms with ∇ϖ), so by (11.3), Step 2 and (11.4) |𝒬_{i+1}(W_τ)−(2i−1)(i−1)𝒬_i(W_τ)| ≤ δ(E_1+E_2)+C(t_0) for 2 ≤ i ≤ k−1. With g = Π_{i=2}^{k−1}(2i−1)(i−1) (a number)
 |𝒬_k(W_τ)−g𝒬_2(W_τ)| ≤ δ(E_1+E_2)+C(t_0), τ = 0, 2−q (C_k in δ increased). (11.5)
*Step 5 (order k).* Split B_k = B⁰+B¹ into the trace-free part and an orthogonal part with |B¹| ≤ C|D^{k−2}D| (the trace of B_k is D^{k−2}ΔU). By Lemma 9, the choice of k and |B_k[e]|² ≤ (1+q/8)|B⁰[e]|²+C|B¹|²,
 |B_k|²−(2−q)|B_k[e]|² ≥ (1−(1+q/8)(1−q/4))|B⁰|²−C|B¹|² ≥ (q/8)|B_k|²−C|D^{k−2}D|².
Moving k−2 derivatives and using |D^jD| ≤ C|D^{j+2}U| ≤ Cε_2Pt^{−j−1} on 𝒢, we get ∫∫t^{2k−3}w_Ib|D^{k−2}D|² ≤ C_k∫∫_𝒢D·ϖbt^{k−1}Σ_{l≤k−2}t^l|D^{k−2+l}D|+C(t_0) ≤ C_kε_2E_2+C(t_0). So 𝒬_k(W_{2−q}) ≥ (q/8)𝒬_k(W_0)−C_kε_2E_2−C(t_0).
*Step 6.* With (11.5) for both τ: g𝒬_2(W_{2−q}) ≥ (q/8)g𝒬_2(W_0)−δ(E_1+E_2)−C(t_0) (new C_k). Divide by g; 𝒬_2(W_{2−q}) is the left side of (11.1), 𝒬_2(W_0) = ∫∫tw_I|F|^{q−2}|A|². ∎

## 12. Fifth part, Claim 1: PROVED, level 1

*Region I.* On supp χ_I t|A| ≤ ε_1P. By (10.3), (10.4), Lemma 10, Remark (R), t|∇w_I| ≤ Cϖ/R+… and |F|^{q−1} ≤ P^{q−1}
 ∫∫tw_IΔΦ ≥ (5/8)∫∫tw_I|∇u|²/u+(qC_1q/8−C_{10})∫∫tw_I|F|^{q−2}|A|²+(½qC_1−CC_1ε_1)∫∫w_I|F|^{q−2}PD−CC_1(δ+1/R)(E_1+E_2+1)−C_1C(t_0).
We fix C_1 = C_1(n,m) with C_1 ≥ 2C_7, C_1q²/8 ≥ C_{10}, and require Cε_1 ≤ q/2. Then
 ∫∫tw_IΔΦ ≥ (5/8)∫∫tw_I|∇u|²/u−C(δ+1/R)(E_1+E_2+1)−C(t_0). (12.1)
*Sum.* We add (10.5), (10.6), (12.1) and use ∫∫tw_b|∇u|²/u ≤ C∫∫_{supp w_b}P^qdxdt/t, (9.7) and Lemma 8:
 ∫∫tϖΔΦ ≥ (5/8)E_0−C(δ+1/R+e^{−(1−q)R})(E_1+E_2+1)−C∫∫_{supp w_b}P^qdxdt/t−C(t_0)
 ≥ (5/8−C_{11}(δ+1/R+e^{−(1−q)R}))𝓘−C∫∫_{supp w_b}P^qdxdt/t−C′(t_0).
*Order of the constants:* k, C_7, C_{10}, C_1, C_2, C_{11} depend on n, m only; then R = R(n,m) large and ε_1 = ε_1(n,m) small (hence ε_2 small) so that the bracket is ≥ ½; then t_0 = t_0(R) (see below). With (10.1)
 ½𝓘 ≤ C∫_{I^∘}|T(f)|^{1/m}dx+C+C∫∫_{supp w_b}P^qdxdt/t. (12.2)
*The set supp w_b.* If z = (x,t) ∈ supp w_b, then x ∈ (5/4)I, t ≤ 2t_0, and some z′ ∈ 𝔅_0 has hyperbolic distance ≤ 2R+2 from z. For small t_0 = t_0(R) the hyperbolic ball B(z′,1) lies in I^∘×(0,1). Take a maximal set of such points z_i ∈ 𝔅_0 with mutual distances ≥ 1. The balls B(z_i,2R+4) cover supp w_b, and the integral of P^qdxdt/t over such a ball is ≤ C(R)P(z_i)^qt_i^n. By (9.2) the functions t|A|/P and ρ are Lipschitz in the hyperbolic metric with a constant C; so on B(z_i,r_1), r_1 = cε_1 < ½, we have t|A| > ½ε_1P and ρ ≤ 4R+1, i.e. |V| ≤ KP with K = e^{4R+1}. These balls are disjoint, and the integral over B(z_i,r_1) is ≥ c(ε_1)P(z_i)^qt_i^n. Hence
 ∫∫_{supp w_b}P^qdxdt/t ≤ C(n,m)∫∫_{𝔅′}P^qdxdt/t, 𝔅′ = {x ∈ I^∘, 0 < t < 1, t|DF| > ½ε_1P, |V| ≤ KP}.
With (12.2) and the last inequality in (9.7) (and 1 = ∫f) this is Claim 1, with the constants ½ε_1, K. ∎

## 13. Fifth part, Claim 2 (flat σ): PROVED, level 1

**Lemma 11.** For every ε > 0 there are η_0 = η_0(n,m,ε), c_0 = c_0(n,m,ε) > 0 such that for every cube I, every continuous η_0-flat σ, and f = σ1_{I^*}: t|DF(x,t)| ≤ εP(x,t) for x ∈ I^∘, 0 < t < c_0ℓ(I).
*Proof.* Let x = 0. Let η ≤ 1/2 be the flatness constant. (i) A cube of side 2s is a union of 2^n cubes of side s whose closures meet pairwise; so σ(2-fold cube) ≤ 2^n(1+η)σ(S) for each of them. Iterating, for a cube S_0 of side s with centre 0 and every ball: σ(B(0,2^js)) ≤ C(2^n(1+η))^jσ(S_0) ≤ C2^{j(n+2η)}σ(S_0), j ≥ 0. (ii) In the grid sℤ^n+S_0 neighbours give σ(S_κ)/σ(S_0) ∈ [(1−η)^{|κ|_∞},(1+η)^{|κ|_∞}].
Let ϑ ∈ (0,1), Λ ≥ 1, s = ϑt, a = s^{−n}σ(S_0). A component of tDF(0,t) is ∫𝒢(y)Πf(y_i)dy with |𝒢| ≤ Ct(t²+|y|²)^{−(d+1)/2}, t|∇𝒢| ≤ Ct(t²+|y|²)^{−(d+1)/2} and ∫_{ℝ^d}𝒢 dy = 0 (for a constant f the function P is constant and V = 0). Let c_0 = 1/(16Λ), so B(0,2Λt) ⊂ I^*. On the products of cubes S_κ that meet {max|y_i| ≤ Λt} (|κ| ≤ CΛ/ϑ) Πσ(S_{κ_i}) = (as^n)^m(1+O(ηΛ/ϑ)) if ηΛ/ϑ ≤ 1; replacing 𝒢 by its value at a point of the product costs O(ϑ) relative to t(t²+|y|²)^{−(d+1)/2}. So this part is a^m∫_{max|y_i|≤Λt}𝒢 dy+O(a^m(ϑ+ηΛ/ϑ+1/Λ)), and the integral is −∫_{max|y_i|>Λt}𝒢 = O(1/Λ). The part max|y_i| > Λt is ≤ CΣ_jt(2^jΛt)^{−d−1}σ(B(0,2^{j+1}Λt))^m; by (i) σ(B(0,2^{j+1}Λt)) ≤ C(2^jΛ)^{n+2η}σ(B(0,t)), and σ(B(0,t)) ≤ Cat^n by (ii); so this part is ≤ Ca^mΛ^{−1+2mη} ≤ Ca^mΛ^{−1/2} for η ≤ 1/(4m). On the other hand P(0,t) ≥ ct^{−d}σ(B(0,t))^m ≥ ca^m. Choose Λ, then ϑ, then η_0. ∎

**(a).** Let ε_1, K, C be the constants of Claim 1, η_0, c_0 those of Lemma 11 for ε = ε_1. Let w ∈ A_{mp}, σ η_0-flat, r = mp, Q a dyadic cube, I = Q. Since σ ∈ A_{r′}, σ ∈ L^{1+δ}_{loc} for some δ > 0 (reverse Hölder). Let φ_j ≥ 0 be mollifiers and σ_j = σ*φ_j, f_j = σ_j1_{I^*}. σ_j is continuous, and it is η_0-flat, because |σ_j(S)−σ_j(S′)| ≤ ∫|σ(S−y)−σ(S′−y)|φ_j(y)dy ≤ η_0σ_j(S). f_j is bounded, f_j → f := σ1_{I^*} in L^{1+δ}. By Lemma 11 𝔅 contains only points with t ≥ c_0ℓ(I), and there P^{1/m} ≤ Ct^{−n}∫f_j; so the integral over 𝔅 in Claim 1 is ≤ C∫f_j, and
 ∫_If_jlog(e+f_j/⟨f_j⟩_{I^*}) ≤ C(∫_{I^*}|T(f_j)|^{1/m}dx+∫f_j).
T is bounded from L^{1+δ}×…×L^{1+δ} to L^{(1+δ)/m} (Grafakos–Torres), so T(f_j) → T(f) in L^{(1+δ)/m}, and ∫_{I^*}|T(f_j)|^{1/m} → ∫_{I^*}|T(f)|^{1/m}. Fatou's lemma (a subsequence) gives the inequality for f = σ1_{I^*}. In L^r(w) and in L^{1+δ} f is the limit of min(f,L), so with N_* = max_j‖R_j^{(1)}‖ we have ‖T(f)‖_{L^p(w)} ≤ CN_*‖f‖_{L^r(w)}^m = CN_*σ(I^*)^{1/p} (σ^rw = σ). By Hölder (exponents r, r′; w^{−r′/r} = σ) ∫_{I^*}|T(f)|^{1/m} ≤ (∫|T(f)|^pw)^{1/r}σ(I^*)^{1/r′} ≤ CN_*^{1/m}σ(I^*). As N_* ≥ c (MSR Lemma 2.3) and σ(I^*) ≤ Cσ(Q),
 ∫_Qσ log(e+σ/⟨σ⟩_Q)dx ≤ CN_*^{1/m}σ(Q). (13.1)
Let 𝒮 be finite and ½-thin and 𝔑 = Σ_{R∈𝒮,R⊂Q}1_R. Then |{𝔑 > j}| ≤ 2^{−j}|Q|, so ∫_Qe^{𝔑/2} ≤ C|Q|. With ab ≤ a log⁺a+e^b, a = σ/⟨σ⟩_Q, b = 𝔑/2: ½Σ_{R⊂Q}σ(R) = ∫_Qσ𝔑/2 ≤ ∫_Qσlog⁺(σ/⟨σ⟩_Q)+C⟨σ⟩_Q|Q| ≤ CN_*^{1/m}σ(Q). ∎

**(b).** Let 1 < p < 2. The proof of LL Theorem 4(a) (LL, Section 5) uses the hypothesis n = 1 only through the packing estimate LL (5.4), κ_a ≤ CN_2(w)^{1/m}, where κ_a is the smallest number with Σ_{R∈𝒮_a,R⊂Q}σ(R) ≤ κ_aσ(Q) for Q ∈ 𝒮_a, 𝒮_a = {R ∈ 𝒮: 2^a ≤ ⟨w⟩_R⟨σ⟩_R^{mp−1} < 2^{a+1}} and 𝒮 is a finite family that is thin in the sense of MSR, Section 2.1 (Σ_{R′⊊R}|R′| ≤ η|R|, η = 8^{−n}/4); such a family is ½-thin, and so are its subfamilies. By (a) κ_a ≤ CN_*^{1/m} ≤ CN_2(w)^{1/m} for η_0-flat σ. The other ingredients, LL (5.2), (5.3) (from MSR Lemma 3.1, (5.2), Proposition 5.3, proof of Theorem 2(b)), hold for all n ≥ 1 and all w ∈ A_{mp}, p < 2:
 ‖A_{𝒮,m}‖ ≤ CΣ_a(2^aκ_a)^{1/p}+C min(N_2[w]^{1/(mp+p′)},N_2^{1+1/(m−1+p′)}), (2^aκ_a)^{1/p} ≤ CN_2κ_a^{1/2}, κ_a ≤ C(N_2^p2^{−a})^{2/(2−p)}.
Put ω = 2/(2mp+p−2). If κ_a ≤ 2^{aω}, then (2^aκ_a)^{1/p} ≤ CN_22^{aω/2}; if κ_a > 2^{aω}, then 1 ≤ CN_2κ_a^{−m} gives (2^aκ_a)^{1/p} ≤ CN_22^{a/p}κ_a^{1/p−m} ≤ CN_22^{a/p−aω(m−1/p)} = CN_22^{aω/2}. Sum over 2^a ≤ [w]: CN_2[w]^{1/(2mp+p−2)}. For the power of the norm (2^aκ_a)^{1/p} ≤ C min(2^{a/p}N_2^{1/(mp)},N_2(N_2^p2^{−a})^{1/(2−p)}); both entries are N_2^{1+1/(2m)} for 2^a = N_2^{p−(2−p)/(2m)}, one increases and one decreases geometrically; the sum is ≤ CN_2^{1+1/(2m)}. This gives (b) for finite thin 𝒮; a finite Λ-Carleson family is a union of C(n,Λ) thin ones, and monotone convergence gives the general case. ∎

**Remarks.** 1. The proof of Claim 1 shows more: the constants K and ε_1 can be taken with K large and ε_1 small, and only the points of 𝔅 with x in a cube slightly larger than (5/4)I and 0 < t < cℓ(I) matter. 2. The only place where "t|DF| ≤ ε_1P" is used is Lemma 10. If for some n, m the inequality
 ∫∫w|F|^{q−2}(t|A|²−(2−q)t|Ae|²+D(P−tD−(2−q)te·Ae)) dxdt ≥ c∫∫w|F|^{q−2}(t|A|²+PD) dxdt − (small multiples of E_1+E_2) − C (★)
holds for all f ≥ 0 and slowly varying cut-offs w supported in {|V| ≤ KP}, then Claim 1 holds without the term with 𝔅. For the sixth part (n = 3, m = 2, q = ½) one has to prove such an inequality.

## 14. Sixth part (n = 3, m = 2): working notes, state of the matter at the end of level 1

(These are the notes of level 1; they are superseded by Part III, Sections 18–20, where Claim 1 is proved.)

(Notes; what is proved is marked.) In Section 12 only the points of 𝔅 (t|DF| > ε_1P, |V| ≤ KP) are not controlled. Two reductions, valid for all n, m:
(1) *Gap lemma* (proof in Section 15): the part of 𝔅 near cubes E with ⟨f⟩_E^m ≤ τP(x_E,ℓ(E)) is controlled by ∫|T(f)|^{1/m}. So only points where f is doubling at the scales near t, but not flat, remain.
(2) Claim 2 and Claim 3 follow from Claim 1 (Section 16); the step from Claim 1 to Claim 2 needs the gap lemma, because σ(Q^*) ≤ Cσ(Q) is not available with a constant C(p).
What remains is an inequality for all f ≥ 0. With u (Poisson extension), Φ = Φ(u,P,V) homogeneous, the integrand of ∫∫tΔΦ is, after integration by parts, t·tr(M(A²−A tr A))+DΦ_P+… (M = D²_FΦ). *Necessary condition at first order (states close to constants, P = u², z = |V|/u², Φ = uψ(z)): the form is pointwise ≥ 0 if and only if ψ′ ≥ 0 and ψ″ ≥ 0.* For |F|^{1/2} this is |V| ≤ √2P. A function with ψ = O(z^{1/2}) cannot be convex on (0,∞); so a purely pointwise argument with functions of (u,P,V) alone is impossible, and some averaging has to be used for |V| > √2P. The special feature of n = 3, m = 2: for frozen P the form is that of |∇h|^{1/2} in ℝ³, where ½ is the critical exponent; the negative part for z → ∞ is only O(z^{−3}).

**Where the sixth part stands (exact point).** The whole proof of Section 12 works for n = 3, m = 2 without the term with 𝔅, if there is one function Φ(u,P,V), homogeneous (Φ(λu,λ²P,λ²V) = λΦ), |Φ| ≤ C(u+|F|^{1/2}), such that for all f ≥ 0 at every point (outside the gap region P ≥ Y_0u²)
 𝒥_Φ := t D²Φ[∇(u,P,V),∇(u,P,V)]+D(Φ_P+t div(Φ_F)) ≥ t|∇u|²/u − ν(tP^{−3/2}|A|²+P^{−1/2}D) (†)
with a small number ν (νC_2 < 1, C_2 from Lemma 8). Terms G(u,P) are neutral (their boundary values are multiples of f), so they may be added with any sign. Numerical experiments (random and adversarial choice of f = sums of Gaussians, plus a free constant far field V_0; linear programming for Φ in families with up to 38 functions): (†) with ν = 0 stayed feasible in all rounds for functions built from (k²u⁴+|V|²)^{±1/4}, (k²P²+|V|²)^{1/4}, u log(k²u⁴+|V|²), k = 1, 4, 16, 64, and G(u,P); the simple function |V|²/u³+G(u,P) is not sufficient (it fails for f = 1+odd perturbation with rotating directions). This is evidence, not a proof. A rigorous certificate of (†) for all f ≥ 0 is what is missing.

## 15. The gap lemma (all n ≥ 1, m ≥ 2; proved)

For a cube E let x_E be its centre, P_E = P(x_E,ℓ(E)), f ≥ 0 bounded with bounded support, q = 1/m.
**Lemma 12.** There are τ, C > 0, depending only on n and m, such that for every dyadic cube Q
 Σ P_E^q|E| ≤ C∫_Q|T(f)|^qdx, the sum over the dyadic cubes E ⊂ Q with ⟨f⟩_E^m ≤ τP_E ("gap cubes").
*Proof.* LL Lemma 4.1 (and its proof) gives τ_0, c, c_0 > 0 such that every gap cube with τ ≤ τ_0 has a set G_E ⊂ ½E with |G_E| ≥ c_0|E| and |T(f)| ≥ cP_E on G_E. Let 𝒢_k be the set of the gap cubes E ⊂ Q with 2^k ≤ P_E^q < 2^{k+1}. Let E, E′ ∈ 𝒢_k, E′ ⊊ E, E′∩½E ≠ ∅, ℓ(E′) ≤ 2^{−j_0}ℓ(E). We split the integral P_{E′} = P(x_{E′},ℓ(E′)). The part where some y_i ∉ E: there |x_{E′}−y| is comparable to ℓ(E)+|x_E−y|, so this part is ≤ C(ℓ(E′)/ℓ(E))P_E ≤ C2^{−j_0}2^{(k+1)m} ≤ ½P_{E′} for a suitable j_0 = j_0(n,m). The part with all y_i ∈ E is ≤ C(inf_{E′}M(f1_E))^m. So M(f1_E) ≥ c2^k on E′. All these E′ together cover at most C2^{−k}∫_Ef ≤ C2^{−k}τ^qP_E^q|E| ≤ C_1τ^q|E|. Fix τ with C_1τ^q ≤ ½c_0, and let G′_E be G_E without these E′; |G′_E| ≥ ½c_0|E|. If x ∈ G′_E∩G′_{E_1} with E_1 ⊊ E in 𝒢_k, then ℓ(E_1) > 2^{−j_0}ℓ(E); so a point lies in at most j_0 of the sets G′_E, E ∈ 𝒢_k. Hence Σ_{E∈𝒢_k}P_E^q|E| ≤ C2^k|{x ∈ Q: |T(f)|^q ≥ c^q2^k}|. Sum over k. ∎

## 16. Sixth part: Claim 1 ⟹ Claim 2 ⟹ Claim 3 (proved)

**Proposition 13.** Suppose that for given n, m the inequality of Claim 1 of the sixth part holds (∫_If log(e+f/⟨f⟩_{I^*}) ≤ C(∫_{I^*}|T(f)|^{1/m}+∫f) for all cubes I and bounded f ≥ 0, f = 0 off I^*). Then for every finite ½-thin family 𝒮, every dyadic cube Q and every bounded f ≥ 0 with f = 0 off Q
 Σ_{R∈𝒮,R⊂Q}∫_Rf dx ≤ C(∫_Q|T(f)|^{1/m}dx+∫_Qf dx). (16.1)
(The point is that on the right side only Q appears; σ(Q^*) ≤ Cσ(Q) is not true with an absolute constant.)
*Proof.* *Step 1 (Whitney cubes).* Let 𝒲 be the set of the maximal dyadic J with 5J ⊂ Q. They cover Q up to measure 0, the cubes 3J ⊂ Q have bounded overlap. Let J ∈ 𝒲, ℓ = ℓ(J), a_J = P_J^q, θ ∈ [1,6/5], I = θJ, I^* = 2θJ ⊂ (12/5)J, f_θ = f1_{I^*}. For x ∈ I^* let K(x,y) be the (vector valued) kernel of T and c_J = ∫_{some y_i∉3J}K(x_J,y)Πf(y_i)dy. We claim that for some θ = θ_J
 ∫_{I^*}|T(f)−T(f_θ)−c_J|^qdx ≤ C(a_J|J|+∫_{3J}f). (16.2)
T(f)−T(f_θ) is the integral over {some y_i ∉ I^*}. The part with some y_i ∉ 3J has the kernel gradient ≤ C|x−y|^{−d−1} with |x−y| ≥ cℓ, so it differs from c_J by ≤ Cℓ∫(ℓ²+|x_J−y|²)^{−(d+1)/2}Πf ≤ CP_J. In the other part all y_i ∈ 3J and |x−y| ≥ δ_θ(x) = dist(x,∂I^*); it is ≤ CΣ_j⟨f1_{3J}⟩_{B(x,2^jδ_θ(x))}^m, 1 ≤ 2^j ≤ Cℓ/δ_θ(x), and its q-th power is ≤ CΣ_j⟨f1_{3J}⟩_{B(x,2^jδ_θ(x))}. For fixed x and i the set of the θ with δ_θ(x) ≤ 2^{−i}ℓ has measure ≤ C2^{−i}. So the mean over θ of the integral over I^* is ≤ CΣ_i2^{−i}∫⟨f1_{3J}⟩_{B(x,C2^{−i}ℓ)}dx ≤ C∫_{3J}f. This proves (16.2).
On J we have T(f) = T(f1_{3J})+c_J+O(P_J), and by the weak type (1,…,1;1/m) |T(f1_{3J})|^q ≤ C⟨f⟩_{3J} on at least half of J; so |c_J|^q|J| ≤ C(∫_J|T(f)|^q+∫_{3J}f+a_J|J|).
Now Claim 1 for I = θ_JJ and f_θ, and ⟨f_θ⟩_{I^*} ≤ C⟨f⟩_{3J}, give
 ∫_Jf log(e+f/⟨f⟩_{3J})dx ≤ C(∫_{3J}|T(f)|^q+∫_{3J}f+a_J|J|). (16.3)
If J is a gap cube (Lemma 12), the numbers a_J|J| = P_J^q|J| add up to ≤ C∫_Q|T(f)|^q; if not, a_J|J| ≤ τ^{−q}∫_Jf. So the sum of the right sides of (16.3) over J ∈ 𝒲 is ≤ C(∫_Q|T(f)|^q+∫_Qf).
*Step 2 (cubes R ∈ 𝒮 inside some J ∈ 𝒲).* Let 𝔑_J = Σ_{R∈𝒮,R⊂J}1_R; ∫_Je^{𝔑_J/2} ≤ C|J|. With a = f/A, A = ⟨f⟩_{3J} and ab ≤ a log⁺a+e^b: ½Σ_{R⊂J}∫_Rf ≤ ∫_Jf log⁺(f/A)+CA|J|. Sum over J with (16.3).
*Step 3 (the other cubes).* Let R ∈ 𝒮, R ⊂ Q, be contained in no J ∈ 𝒲; then 5R ⊄ Q. Let J_R ⊂ R be a dyadic cube of side ℓ(R)/8 whose closure contains the centre of R; J_R determines R. P_{J_R}^q ≥ c⟨f⟩_R. If J_R is a gap cube, ∫_Rf ≤ CP_{J_R}^q|J_R|, and Lemma 12 bounds the sum over these R by C∫_Q|T(f)|^q. If J_R is not a gap cube, then ⟨f⟩_{J_R} ≥ τ^qP_{J_R}^q ≥ c⟨f⟩_R, so ∫_Rf ≤ C∫_{J_R}f. The points y ∈ J_R have dist(y,∂Q) ≥ ℓ(R)/4, and 5R ⊄ Q gives dist(y,∂Q) ≤ 3ℓ(R) for all y ∈ R; so a point lies in at most C of these cubes J_R, and the sum is ≤ C∫_Qf. ∎

**Claim 2 from Claim 1.** Let w ∈ A_{2p}, r = 2p, L > 0, f = min(σ,L)1_Q. By (16.1), Hölder's inequality (∫_Q|T(f)|^{1/2} ≤ (∫|T(f)|^pw)^{1/r}σ(Q)^{1/r′}), ‖f‖_{L^r(w)}^r ≤ ∫_Qσ^rw = σ(Q) and N_* = max_j‖R_j^{(1)}‖ ≥ c: Σ_{R∈𝒮,R⊂Q}∫_R min(σ,L) ≤ CN_*^{1/2}σ(Q). Let L → ∞. ∎
**Claim 3 from Claim 2.** This is Section 13(b) with m = 2: κ_a ≤ CN_*^{1/2}; 2mp+p−2 = 5p−2, mp+p′ = 2p+p′, m−1+p′ = 1+p′, 2m = 4. The exponents cannot be lowered by MSR Theorem 2(c), which holds for all n ≥ 1, m ≥ 2, p < 2 (and Λ > 1, LL proof of Theorem 4(c)). ∎

So the sixth part is reduced to its Claim 1.

**Correction to the numerical evidence in Section 14 (added later).** With a better adversary (f = clusters on shells R_i = ρ^i whose directions rotate with i, so that h_s(x) is almost constant in s while ∇h_s(x) rotates; plus a free far field V_0) the linear program is NOT feasible with small ν: for 56 functions Φ(u,P,V) of the types above the minimum of 24ν_1+6ν_2 is ≥ 3.7 (ν_1 ≥ 0.15), while νC_2 < 1 with C_2 ≥ 8 (the value near constants) would be needed. So a purely pointwise certificate with functions of (u,P,V) most likely does not exist, and (†) has to be replaced by an inequality in the mean (with higher derivatives, or with another potential). This is the exact point where the reconstruction of Claim 1 of the sixth part stops at level 1.

## 17. Summary

- **First file: every claim and every consequence is PROVED at level 1** (Sections 1–7). Changes: the powers of the logarithms are smaller than claimed (upper bounds with log¹ and log², lower bound with log^{−3/2}); in the definitions of γ_2 and β_∗ one has to assume Λ > 1. Used from DW without new proof: Lemmas 2.1–2.4, 3.4, 5.1, 6.5, the case distinction of Section 5.3 with its estimates (1.4), the tree of Section 5.4 with (N1)–(N3), and Section 6.4 (with the computer-verified fields of DW Lemma 6.3) for Claim 4 of the second part.
- **Fifth part: Claims 1 and 2 are PROVED at level 1** for all n ≥ 1, m ≥ 2 (Sections 9–13). Main new points: the comparison of all second order quantities with ∫∫|∇h_s|²/h_s (Lemma 8), and positivity in the mean by passing to derivatives of high order (Lemmas 9, 10).
- **Sixth part: Claims 1, 2, 3 are PROVED at level 2** (Part III, Sections 18–20). At level 1: the contribution of all points except those of 𝔅 (Section 12), the gap lemma (Lemma 12), and Claim 1 ⟹ Claim 2 ⟹ Claim 3 with constants that depend only on p (Section 16). From the level 2 file: the functional with the null forms, the list of the constraints (a)–(e), and the functions for n = 3, m = 2. Own: the proofs of Lemmas 1–3, the certificate for (3.2) and its rigorous check (computer-assisted, Section 19), and the passage from (3.3) to Claim 1 (Section 20; it is short and works for every pair (n,m) for which (3.2) holds with some functions).
- Not checked: the proofs in the quoted papers. Read: DW and LL completely, MSR Sections 1–5, of sparse-loss-one-weight only the list of its statements (it is not used). Programs (folder n028_more_blind_code): Section 19 is a computer-assisted proof (`poly.py`, `sym.py`, `solve.py`, `search.py`, `check.py`, `constants.py`); the other programs are tests or experiments and are not part of any proof.

---

# Part III. Sixth part, Claim 1, with level 2 information

Input: blind_inputs/n028_A6_blind_level2.md (md5 b73a1a2acefa105be33f0a09da5f526a, checked). Notation of that file: D = DV (in Part II: D_x V), Q = (∂_t²+Δ)U = −∂_tP−div V (in Part II this function was called D), S = −∂_tQ, π = ∇P = ∂_tV, N = mn. Section 18: Lemmas 1–3 and the consequence. Section 19: verification of (3.2). Section 20: Claims 1–3.
- (level 2, first hour) The form 𝓘_1 was programmed twice (agreement to 1e−13). Non-rigorous minimization over 𝒦: min 𝓘_1/(κ+c|data|²) ≈ 0.0138, at c ≈ 0.964; so (3.2) looks true. An own semidefinite certificate (degree ≤ 4, invariant under the rotations around V, blocks of size ≤ 18, multipliers κ, z, 7−z−κ, their products, κz−½|𝐩|², and 𝓑) gives δ = 0.0218, 0.0136, 0.036, 0.096, 0.17, 0.22, 0.17, 0.10, 0.075, 0.10 for ω = 0.02, 0.1348, 0.3, 0.5, …, 0.9, 0.97, 0.995 (c = (1−ω²)/(1+ω²)), i.e. almost the true minimum. Next step: rigorous version for all c (nodes in ω, interpolation, ball arithmetic).
* 11:50 (Pacific). The rigorous verification of (3.2) for (n,m) = (3,2) is finished (own symmetric certificate of degree 4 at 1025 nodes, checked with ball arithmetic at and between the nodes; result δ = 0.005). Programs: folder `n028_more_blind_code/`. The text (Section 19) follows.

## 18. Lemmas 1, 2, 3 of the level 2 file and the consequence (level 2, PROVED)

Rules used everywhere (U smooth for t > 0): ∂_tV = π, ∂_tD = ∇π =: H (symmetric), ∂_t div V = div π = tr H, ∂_tπ = ∇τ with τ := ∂_tP, ∂_kD_{ij} symmetric in (i,j,k) (third derivatives of −U), ∂_iD_{ij} = ∂_j div V, Q = −τ−div V.

**Lemma 1.** With
 X_0 = Φ_V·π−Φ_P div V, X = τΦ_V−Φ_Pπ, Y = −Ψ(F)(V div V−DV),
 Y_{3,k} = Σα_{ij}(π_kD_{ij}−D_{ik}π_j)+Σ_jα_{kj}(div V π_j−(Dπ)_j)+Σβ_i(−π_kπ_i+D_{ik}τ)+β_k(|π|²−div V τ)
the identity of Lemma 1 holds, and |sX_0|, |sX|, |sY|, |s²Y_3|, |s²𝒩|, |sQh|, |s²Q²h_2| ≤ C|F|^q for 0 ≤ s ≤ t.

*Proof.* (i) −∂_tΦ = −Φ_Pτ−Φ_V·π = Φ_P(Q+div V)−Φ_V·π = Φ_PQ−X_0.
(ii) ∂_t(sX_0) = X_0+s∂_tX_0, and
 ∂_tX_0 = (∂_tΦ_V)·π+Φ_V·∇τ−(∂_tΦ_P)div V−Φ_P div π, div X = ∇τ·Φ_V+τ div(Φ_V)−∇(Φ_P)·π−Φ_P div π. The second derivatives ∇τ, div π cancel. With ∂_tΦ_V = Φ_{PV}τ+Φ_{VV}π, ∂_tΦ_P = Φ_{PP}τ+Φ_{PV}·π, div(Φ_V) = Φ_{PV}·π+Φ_{VV}:D, ∇(Φ_P)·π = Φ_{PP}|π|²+Φ_{PV}·Dπ we get
 ∂_tX_0−div X = Φ_{PP}(|π|²−τ div V)+Φ_{VV}:(π⊗π−τD)+Φ_{PV}·(Dπ−div V π)
(the two terms ±τΦ_{PV}·π cancel). (iii) div(V div V−DV) = (div V)²+V·∇div V−|D|²−V_j∂_iD_{ij} = (div V)²−|D|², so div Y = −Ψ((div V)²−|D|²)−∇(Ψ(F))·(V div V−DV).
(iv) ∂_t(−sQh) = −Qh+sSh−sQ∂_th = −h(Q−sS)−sQ∂_th, ∂_t(s²Q²h_2) = 2sQ²h_2−2s²QSh_2+s²Q²∂_th_2.
(v) ∂_t(s²𝒩) = 2s𝒩+s²∂_t𝒩, and it remains to see ∂_t𝒩−div Y_3 = 𝒯. The terms of both sides in which α or β is differentiated give exactly (2.1). In the others the coefficients of α_{ij} (symmetrized in i,j) and of β_i must cancel. For α: ∂_tN_{ij} = tr H D_{ij}+div V H_{ij}−(DH+HD)_{ij}, and
 ∂_k(π_kD_{ij}−D_{ik}π_j)+∂_i(div V π_j−(Dπ)_j) = [tr H D_{ij}+π_k∂_kD_{ij}−∂_i(div V)π_j−D_{ik}H_{kj}]+[∂_i(div V)π_j+div V H_{ij}−π_k∂_iD_{jk}−D_{jk}H_{ik}] = ∂_tN_{ij} (after symmetrization), since ∂_kD_{ij} = ∂_iD_{jk}.
For β: ∂_tL_i = (Hπ)_i+(D∇τ)_i−tr H π_i−div V∂_iτ, and
 ∂_k(−π_kπ_i+D_{ik}τ)+∂_i(|π|²−div V τ) = −tr H π_i−(Hπ)_i+∂_i(div V)τ+(D∇τ)_i+2(Hπ)_i−∂_i(div V)τ−div V∂_iτ = ∂_tL_i.
Adding (i)–(v), with ∂_ts = 1: −∂_tΦ+∂_t(sX_0)−div(sX) = Φ_PQ+s{Φ_{PP}…}, and the other terms are as in (2.2).
*Sizes.* By Lemma 2 below (𝒦 bounded) t|DF| ≤ CP ≤ C|F|, tQ ≤ CP; each of the fields is a sum of terms s^j·(homogeneous function of degree q−j)·(product of j first derivatives of F), j = 1 or 2, and functions of the form |F|^dχ(P/|F|), χ a polynomial, are ≤ C|F|^d. The same count gives |Y_3| ≤ C|F|^{q−2}|DF|². ∎
*Test.* `test_lemma1.py` compares both sides for a random polynomial U(x,t), n = 3, with 100 digits and difference quotients, for the functions of the table and for random polynomials χ: difference < 10^{−42}.

**Lemma 2.** *Proof.* f ≥ 0 bounded, compact support, f ≠ 0; all differentiations under the integral are allowed for t > 0. *Kernel form.* Let w = Σ_i(x−y_i), A = |w|²−Σ|x−y_i|², and let ⟨g⟩ be the average of g(y) with the density Πf(y_i)ρ^{−N−1}. As P = (N−1)t∫Πfρ^{−N−1}, V = (N−1)∫Πfρ^{−N−1}w, ∇ρ² = 2w:
 T = 1−(N+1)⟨t²/ρ²⟩, 𝐩 = −(N+1)t⟨w/ρ²⟩, 𝐃 = m Id−(N+1)⟨w⊗w/ρ²⟩, κ = −T−tr 𝐃 = (N+1)⟨A/ρ²⟩, 𝐒 = (N+1)(N+3)⟨t²A/ρ⁴⟩
(the last one from Q = (N+1)(N−1)∫Πfρ^{−N−3}A, A independent of t). So z = (N+1)⟨t²/ρ²⟩ > 0 and 𝓑 = (N+1)⟨ρ^{−2}(t,−w)⊗(t,−w)⟩ ⪰ 0: (c). By Cauchy–Schwarz A ≤ (m−1)Σ|x−y_i|² = (m−1)(ρ²−t²), so κ ≤ (m−1)(N+1−z) = (m−1)(N+T): (b), since q/(1−q) = 1/(m−1). Also, by Jensen for r ↦ r−r²,
 𝐒 ≤ (m−1)(N+1)(N+3)⟨(t²/ρ²)(1−t²/ρ²)⟩ ≤ (m−1)(N+3)(z−z²/(N+1)) ≤ (m−1)z(N+3−z): (e), upper part.
*Heat form.* Let G_r be the heat kernel, h = G_r∗f. From ρ^{1−N} = c∫_0^∞r^{−(N+1)/2}e^{−ρ²/4r}dr: U = C∫_0^∞E h^mdr, E = r^{−1/2}e^{−t²/4r}. As ∂_t²E = ∂_rE, ∂_rh = Δh, and E h^m → 0 for r → 0 and r → ∞, integration by parts gives Q = (∂_t²+Δ)U = Cm(m−1)∫E h^{m−2}|∇h|²dr ≥ 0. With the average ⟨·⟩_h with the density r^{−3/2}e^{−t²/4r}h^m (so P = ½Ct∫…):
 z = ⟨t²/2r⟩_h, 𝐩 = mt⟨∇h/h⟩_h, κ = m(m−1)⟨2r|∇h|²/h²⟩_h ≥ 0, 𝐒 = m(m−1)t²⟨|∇h|²/h²⟩_h.
Cauchy–Schwarz: κz ≥ m(m−1)t²⟨|∇h|/h⟩_h² ≥ ((m−1)/m)|𝐩|²: (d); 𝐒 ≥ m(m−1)t²|⟨∇h/h⟩_h|² = ((m−1)/m)|𝐩|²: (e), lower part. ∎ (𝒦 is bounded: tr 𝓑 = N+1+κ, κ ≤ (m−1)(N+T), T < 1, so 0 ⪯ 𝓑 and |𝓑| ≤ tr 𝓑 ≤ m(N+1); in particular t|DF| ≤ CP, tQ ≤ CP, t²S ≤ CP.)

**Lemma 3.** *Proof.* For the new data z_λ = 1−λ+λz > 0, κ_λ = λκ ≥ 0, 𝓑_λ = (1−λ)diag(1,m Id)+λ𝓑 ⪰ 0, and N+λT−λκ/(m−1) = (1−λ)N+λ(N+T−κ/(m−1)) ≥ 0. (d): κ_λz_λ ≥ λκ·λz ≥ (1−q)|λ𝐩|². (e): the lower part is homogeneous. Upper part: G(z) = z(N+3−z) is concave, G(1) = N+2 > 0, and G(z) ≥ 0 because 0 < z ≤ N+1 by (a), (b); so G(z_λ) ≥ (1−λ)G(1)+λG(z) ≥ λG(z) ≥ λ²G(z), and λ²𝐒 ≤ (m−1)λ²G(z) ≤ (m−1)G(z_λ). ∎

**Consequence.** In (2.2)·t/(P|F|^{q−1}) with s = λt, a term with a function of degree q−j and j factors out of τ = TP/t, π = 𝐩P/t, D = 𝐃P/t, Q = κP/t gets the factor (P/|F|)^{j−1}(s/t)^{j−1}, the term shS gets λ, and s²QSh_2 gets λ²c. So 𝓘_λ = (y−η)κ+λη𝐒+λc q_2−2λ²cη_2κ𝐒+λ²c²q_3 with a quadratic form q_2 and a cubic form q_3 in (T,𝐃,𝐩), and the second formula of (3.1) follows by counting the powers of λ. By Lemma 3 and (3.2), λ𝓘_λ = 𝓘_1(λT,λ𝐃,λ𝐩,λ²𝐒) ≥ δ(λκ+cλ²(T²+|𝐃|²+|𝐩|²)); division by λ, then multiplication by P|F|^{q−1}/t gives I_s ≥ δ(|F|^{q−1}Q+s|F|^{q−2}(τ²+|D|²+|π|²)), that is (3.3) (with δ/2 if ∇P = ∂_tV is counted twice in |DF|²). The points V = 0 and s = 0 follow by continuity, as stated in the file. ∎

## 19. The inequality (3.2) for (n,m) = (3,2): PROVED (level 2, own certificate, ball arithmetic), with δ = 0.005

**19.1. Notation.** N = 6, q = ½, V/|V| = e_1, x = (T,𝐩,D_11,D_12,D_13,D_22,D_23,D_33) ∈ ℝ^{10} (D_{ij} = entries of 𝐃), nrm = T²+|𝐩|²+|𝐃|² ≥ |x|², κ = −T−tr 𝐃, z = 1−T, w := 6+T−κ = 7−z−κ. On 𝒦: κ ≥ 0, z > 0, w ≥ 0, 𝓑 ⪰ 0, q_4 := κz−½|𝐩|² ≥ 0. Parameter ω ∈ [0,1]: c = (1−ω²)/(1+ω²), |V|/|F| = 2ω/(1+ω²). By (2.2) and η = cη_1,
 𝓘_1/c = ((y−η)/c)κ+E_ω(x)+(𝐒−½|𝐩|²)(η_1−2η_2κ), (19.1)
where E_ω is the rest with 𝐒 replaced by ½|𝐩|²; it is a polynomial with monomials of degree 2 and 3 only, and its coefficients are rational functions of ω without poles.

**19.2. The variable 𝐒.** Interval arithmetic (`constants.py`, 20000 subintervals): η_1 > 7.86, η_2 > 0.562, 14η_2−η_1 < 0.0113 on [0,1]. *On 𝒦: (𝐒−½|𝐩|²)(η_1−2η_2κ) ≥ −2·10^{−4}κ.* Proof: 𝐒 ≥ ½|𝐩|². If the second factor is negative, then 2η_2κ > η_1 > 14η_2−0.0113, so κ > 7−0.0101, z ≤ 7−κ < 0.0101 and 0 ≤ 𝐒−½|𝐩|² ≤ z(9−z) < 0.091; as κ < 7, the second factor is ≥ η_1−14η_2 > −0.0113; the product is > −0.00103 > −2·10^{−4}κ.

**19.3. Certificates at nodes.** Let δ_0 = 0.005, δ_1 = 0.0085, ω_j = j/1024, 0 ≤ j ≤ 1024. For each j a semidefinite program (`search.py`; about one minute for all) gives a number ℓ_j and positive definite matrices with
 ℓ_jκ+E_{ω_j}−δ_1nrm = C_j(x)+ρ_j(x), C_j = Σ_g g·σ_g+Σ_{g'}g'·⟨𝓑,Σ_{g'}⟩+(constants ≥ 0)·{q_4z, q_4κ, q_4w, κzw}, (19.2)
g ∈ {1, κ, z, w, κz, κw, zw, q_4}, g' ∈ {1, κ, z, w}; σ_g are sums of squares of polynomials of degree ≤ 1 (for g = 1: of degree 1 and 2), Σ_{g'} = Σv⊗v with vectors v ∈ ℝ⁴ of polynomials of degree ≤ 1 in x. All are invariant under the rotations and reflections that fix e_1; in the corresponding bases (T, p_1, D_11, ½(D_22+D_33); p_2+ip_3, D_12+iD_13; ½(D_22−D_33)+iD_23 and products) the Gram matrices split into 46 blocks of size ≤ 15 (`sym.py`, exact rational coefficients). For g = 1 only those products of degree 2 are used that contain a factor T, κ or 𝐩 (this is necessary for positive definite solutions). Every such C_j is ≥ 0 on 𝒦.

**19.4. The rigorous check** (`check.py`, python-flint, balls of 128 bits; the entries of the certificates are floating point numbers, i.e. exact dyadic numbers; the coefficients of E_ω, κ, nrm and of the products are exact rational functions of ω):
(a) all blocks for all 1025 nodes are positive definite (LDLᵀ in balls), the constants are ≥ 0;
(b) the coefficients of ρ_j are enclosed. The constant term of ρ_j is 0 and its linear part is exactly r_jκ (`constants.py`: the matrix rows for T, D_11, D_22, D_33 agree, and the rows for 1, p_i, D_12, D_13, D_23 are 0);
(c) for ω ∈ [ω_j,ω_{j+1}] let ℓ, C, r be the linear interpolations (C is again ≥ 0 on 𝒦, because convex combinations of positive matrices are positive). Then ℓκ+E_ω−δ_1nrm = C+rκ+ρ, and a coefficient of ρ (degree ≥ 2) is at most max(|ρ_j|,|ρ_{j+1}|)+(h²/8)sup|∂_ω²E_ω|, h = 1/1024, where the supremum over the interval is enclosed with power series in ω over the ball [ω_j,ω_{j+1}];
(d) on 𝒦 |x| ≤ X := 14+√13, because T²+2|𝐩|²+|𝐃|² = |diag(1,2,2,2)−𝓑|² and |𝓑| ≤ tr 𝓑 = 7+κ < 14. So |ρ(x)| ≤ (‖ρ^{(2)}‖+X‖ρ^{(3)}‖+X²‖ρ^{(4)}‖)|x|² (ℓ²-norms of the coefficients of degree 2, 3, 4). *Output: the bracket is ≤ 0.00053 for all 1024 intervals; allowed is δ_1−δ_0 = 0.0035;*
(e) G(ω) := y−η−δ_0−(ℓ(ω)+|r_j|+|r_{j+1}|+2·10^{−4})c satisfies G > 0 on every interval (values at the end points minus (h²/8)sup|G″|). *Output: G > 0.00056 for all intervals.*

**19.5. Conclusion.** For ω ∈ [0,1), (T,𝐃,𝐩,𝐒) ∈ 𝒦, by (19.1), 19.2, (c), (d), (e)
 𝓘_1/c−(δ_0/c)κ−δ_0nrm ≥ [(y−η−δ_0)/c−ℓ−|r|−2·10^{−4}]κ+C+((δ_1−δ_0)|x|²−|ρ(x)|) ≥ 0,
that is 𝓘_1 ≥ 0.005(κ+c(T²+|𝐃|²+|𝐩|²)) for all c ∈ (0,1) and (by rotation) all directions of V. So **(3.2) holds for (n,m) = (3,2)**. ∎
*Remarks.* The non-rigorous minimum of the quotient is about 0.0138 (at c ≈ 0.964), so δ cannot be much larger for these functions. *Tests of the programs:* `form.py` (direct definition of 𝓘_1) and `poly.py` agree; `test_scaling.py`: 𝓘_1 equals t·I_t/(P|F|^{q−1}) for an explicit U, where I_t is computed in `test_lemma1.py` from (2.2) and agrees with the divergence form of Lemma 1; `test_certificate.py`: at random points of 𝒦 (19.2) holds with the blocks evaluated directly (relative error 10^{−10}); `test_series.py`: ∂_ω²E_ω against difference quotients. `test_exact.py`: at the nodes j = 0, 136, 512, 1000, 1024 the residual and the LDLᵀ pivots are recomputed in exact rational arithmetic (all blocks positive definite, residual norms < 10^{−10}, linear part a multiple of κ). The whole computation was repeated from a clean copy of the folder with the same result.

## 20. Sixth part: Claims 1, 2, 3 (PROVED, level 2, computer-assisted through Section 19)

**20.1. The energy inequality.** *Let n, m be such that functions as in Section 1 of the level 2 file with (3.2) exist (for (n,m) = (3,2) this is Section 19). Then for every cube I and every bounded f ≥ 0, f ≢ 0, f = 0 off I^**
 ∫_{I^∘}∫_0^{ℓ(I)}(|F|^{q−1}Q+t|F|^{q−2}|DF|²)dtdx ≤ C(∫_{I^*}|T(f)|^qdx+∫_{I^*}f dx). (20.1)
*Proof.* Both sides scale in the same way under dilations and f → λf (F(λf) = λ^mF(f), T(λf) = λ^mT(f), mq = 1); so let ℓ(I) = 1, ∫f = 1. Take ζ ∈ C_c^∞((7/4)I), 0 ≤ ζ ≤ 1, ζ = 1 on I^∘ = (3/2)I, η ∈ C^∞, η = 1 for t ≤ 1, η = 0 for t ≥ 2, ϖ = ζ²η. P > 0 for t > 0, so F ≠ 0, and all functions of F are smooth. Let 0 < ε < 1, s = t−ε, and write Lemma 1 as I_s = −∂_t(Φ(F))+∂_t𝒜+div ℬ, 𝒜 = s(X_0−Qh)+s²Q²h_2+s²𝒩, ℬ = s(Y−X)−s²Y_3. We multiply by ϖ and integrate over ℝⁿ×(ε,∞). At t = ε: s = 0, so 𝒜 = 0, and ϖ = ζ². Hence
 ∫_ε^∞∫ϖI_{t−ε}dxdt = ∫ζ²Φ(F(x,ε))dx+∫_ε^∞∫(Φ(F)∂_tη ζ²−𝒜∂_tϖ−ℬ·∇ϖ)dxdt. (20.2)
|Φ(F)|, |𝒜|, |ℬ| ≤ C|F|^q (sizes in Lemma 1, 0 ≤ s ≤ t), and the derivatives of ϖ are bounded and live in (7/4)I×(0,2). By (9.4) (∫_{2I}|F(x,t)|^qdx ≤ C(1+log(1/t)), 0 < t ≤ 1) and |F|^q ≤ C(∫f)t^{−n} ≤ C for 1 ≤ t ≤ 2, the last integral in (20.2) is ≤ C = C∫f, uniformly in ε. For the first one: F(x,ε) → F(x,0) = (cf^m,(d−1)mT(f)) for a.e. x, and F(·,ε) is bounded in L² (Section 9.5), so |F(·,ε)|^q is uniformly integrable on 2I and
 lim_{ε→0}∫ζ²|F(x,ε)|^qdx = ∫ζ²|F(x,0)|^qdx ≤ C∫_{I^*}(f+|T(f)|^q)dx.
By (3.3) the left side of (20.2) is ≥ δ∫_ε^∞∫ϖ(|F|^{q−1}Q+(t−ε)|F|^{q−2}|DF|²)dxdt, and this increases for ε ↓ 0 to δ∫∫ϖ(|F|^{q−1}Q+t|F|^{q−2}|DF|²) (monotone convergence). ∎

**20.2. From (20.1) to L log L (direct; only Section 9 is used, not Sections 10–12).** *For every (n,m) for which (3.2) holds with some functions of this form: ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*}|T(f)|^{1/m}dx+∫_{I^*}f dx), C = C(n,m); for (n,m) = (3,2) this is Claim 1.*
*Proof.* ℓ(I) = 1, ∫f = 1, f ≢ 0. Now ∇, Δ, div are taken in the n+1 variables (x,t), F = −∇U, A = DF is the full symmetric matrix −D²U (|A|² ≤ 2|DF|²), so div F = −Q, ΔF = −∇Q, 0 ≤ Q ≤ √(n+1)|A|. Let u be the Poisson extension of f, ϖ = ζ²η the cut-off of 9.4 with t_0 = 1/8 (support in (5/4)I×(0,¼)), E_0 = ∫∫tϖ|∇u|²/u and 𝖤 = ∫∫ϖ(|F|^{q−1}Q+t|F|^{q−2}|A|²); by (20.1) 𝖤 ≤ C(∫_{I^*}|T(f)|^q+1). Put 𝖲 = u log(u/|F|^q). By (9.3) u ≤ C|F|^q, so |𝖲| ≤ C|F|^q; by t|∇u| ≤ Cu, t|A| ≤ CP ≤ C|F| also t|∇𝖲| ≤ C|F|^q, and 𝖲(·,t) → 𝖲(·,0), |𝖲(x,0)| ≤ C|F(x,0)|^q, t∂_t𝖲 → 0 a.e. (at points with F(x,0) = 0 because of these bounds). So (9.6) gives
 ∫∫tϖΔ𝖲 dxdt ≤ C∫_{I^*}(f+|T(f)|^q)dx+C. (20.3)
Since Δu = 0, ∇|F| = Ae with e = F/|F|, and Δlog|F| = |F|^{−2}(|A|²−2|Ae|²−F·∇Q) (as in (10.2)),
 |∇u|²/u = Δ𝖲+2q∇u·∇log|F|+qu|F|^{−2}(|A|²−2|Ae|²)−qu|F|^{−2}F·∇Q.
With u ≤ C|F|^q: 2q|∇u||A||F|^{−1} ≤ ¼|∇u|²/u+C|F|^{q−2}|A|², and the third term is ≤ C|F|^{q−2}|A|². In the last term we integrate by parts (the boundary term at t = ε is ≤ ∫ζ²u|F|^{−2}P·εQ(x,ε)dx → 0, because εQ ≤ CP and εQ → 0 a.e., Section 9.5):
 −q∫∫tϖu|F|^{−2}F·∇Q = q∫∫Q{ϖu|F|^{−2}P+tu|F|^{−2}F·∇ϖ+tϖ|F|^{−2}F·∇u−2tϖu|F|^{−2}e·Ae−tϖu|F|^{−2}Q}.
The five terms: the first is ≤ Cϖ|F|^{q−1}Q; the second is ≤ C|F|^q|∇ϖ| (tQ ≤ CP), its integral is ≤ C by (9.4); the third is ≤ ¼tϖ|∇u|²/u+Ctϖu|F|^{−2}Q² ≤ ¼tϖ|∇u|²/u+Ctϖ|F|^{q−2}|A|²; the fourth is ≤ Ctϖ|F|^{q−2}|A|²; the fifth is ≤ 0. Altogether E_0 ≤ ∫∫tϖΔ𝖲+½E_0+C𝖤+C. E_0 is finite by (9.7) (f is bounded). So by (20.3), (20.1) E_0 ≤ C(∫_{I^*}|T(f)|^qdx+1), and by (9.7) ∫_If log(e+f/⟨f⟩_{I^*}) ≤ 𝓘+C ≤ ∫ζ²f log f+C ≤ E_0+C. As 1 = ∫f, this is the assertion. ∎

*Second proof (through the fifth part).* Let ε_1, K be the constants of Claim 1 of the fifth part (Section 12). On its set 𝔅 P ≤ |F| ≤ (1+K²)^{1/2}P and t|DF| > ε_1P, so P^q/t ≤ ε_1^{−2}(1+K²)^{(2−q)/2}t|F|^{q−2}|DF|², and by (20.1) ∫∫_𝔅P^qdxdt/t ≤ C(∫_{I^*}|T(f)|^q+∫f). Insert this in Claim 1 of the fifth part. ∎

**20.3. Claims 2 and 3.** Claim 1 is the hypothesis of Proposition 13 for n = 3, m = 2. So (16.1) holds: Σ_{R∈𝒮,R⊂Q}∫_Rf ≤ C(∫_Q|T(f)|^{1/2}+∫_Qf) for f ≥ 0 bounded, f = 0 off Q, 𝒮 ½-thin. Claim 2 follows from it with f = min(σ,L)1_Q, and Claim 3 from Claim 2, exactly as written at the end of Section 16. **So Claims 1, 2, 3 of the sixth part are proved** (Claim 1 with the computer-assisted Section 19). ∎
