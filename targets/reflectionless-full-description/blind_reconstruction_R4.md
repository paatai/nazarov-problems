Curated by Paata Ivanisvili

# N060, statements V1-V4: blind reconstruction (level 1)

Statements: EX/blind_inputs/n060_R4_blind_statements.md, md5 6eff97e17a479b604c2c4655fe9dd0bc. Started: Wednesday 30 December 2026, 1:25 AM PT; finished: 1:56 AM PT. Read: this file and the statements T1-T5 (n060_R2_blind_statements.md). Not opened: targets/reflectionless-full-description, audits, papers on reflectionless products.

| Statement | Status |
|---|---|
| V1 | **ANSWERED, PROVED**: exactly the sequences with Σw_j = ∞; the radii are unique up to a common factor (Theorem 3) |
| V2 | **PROVED: true** (Theorem 2) |
| V3 | **PROVED: true** (Theorem 1) |
| V4 | **ANSWERED**: (P) m_{d−1}⊗ν with ν k-reflectionless, or (C_n), 2 ≤ n ≤ d: m_{d−n}⊗(rotation-invariant reflectionless measure of R^n), one for each mass structure up to dilation (Theorem 4, proved). The finer description of (P) by mass structures is quoted from T2-T4 (conditional) |

## 1. The radial kernel and the radial equation

β = s−d+1 ∈ (0,1). c, C denote positive constants that depend only on d and s. A ≈ B means cB ≤ A ≤ CB. For r,t > 0 and a unit vector e let
U(r,t) = ∫|re−y|^{1−s}dω_t(y), φ(r,t) = ∫(re−y)·e |re−y|^{−s−1}dω_t(y) (r ≠ t), φ(t,t) = U(t,t)/(2t), P(r,t) = rφ(r,t).
φ(r,t) is the radial component at |x| = r of the field of ω_t; positive means outward.

**Lemma 1.** (a) U and P are homogeneous of degree 1−s, and P(r,t)+P(t,r) = U(r,t) for all r,t > 0.
(b) For t < r: φ(r,t) = Σ_{n≥0} f_n(1+2n/(s−1))t^{2n}r^{−s−2n}. For t > r: φ(r,t) = −Σ_{n≥1} f_n(2n/(s−1))r^{2n−1}t^{1−s−2n}. Here f_n > 0, f_0 = 1, f_n ≈ n^{β−2} (n ≥ 1). So t ↦ φ(r,t) is strictly increasing on (0,r) from r^{−s} to +∞ and strictly increasing on (r,∞) from −∞ to 0.
(c) c(r,t) := t∂_tP(r,t) (r ≠ t) is positive, symmetric and homogeneous of degree 1−s.
(d) With M = max(r,t), z = min(r,t)/M: U(r,t) ≈ M^{1−s}; φ(r,t) ≈ r^{−s}(1−t/r)^{−β} for t < r; −φ(r,t) ≈ rt^{−s−1}(1−r/t)^{−β} for t > r; c(r,t) ≈ M^{1−s}z²(1−z)^{−1−β}. U(·,t) is increasing on (0,t], so U(r,t) ≤ U(t,t) for r ≤ t.

*Proof.* (a) |x−y|² = (x−y)·x+(y−x)·y; divide by |x−y|^{s+1} and average over |x| = r, |y| = t (also for r = t). (b) For t < r the mean value of |re−y|^{1−s} is U(r,t) = r^{1−s}F(t²/r²) with F = ₂F₁((s−1)/2, β/2; d/2; ·) = Σf_nz^n. All three parameters are positive, so f_n > 0, and f_n ≈ n^{(s−1)/2+β/2−d/2−1} = n^{β−2}. U is symmetric, and φ = −(s−1)^{−1}∂_rU for r ≠ t. (c) c = −(rt/(s−1))∂_r∂_tU is symmetric, and for t < r it is Σ_{n≥1}f_n 2n(2n+s−1)(s−1)^{−1}t^{2n}r^{1−s−2n} > 0. (d) follows from the series and Σ_{n≥1}n^{a}z^{2n} ≈ z²(1−z)^{−a−1} for a > −1. ∎

**The measures.** Let μ = ∫ω_t dν(t), ν ≠ 0. μ is diffuse if and only if ν has no mass at 0 and ∬_{r,t≤R}U dνdν < ∞ for all R; it has restricted growth if and only if ∫_1^∞t^{−s−1}dν < ∞. For a Lipschitz function H on [0,∞) with compact support and H(0) = 0 let
(1.1)  W(H) = ½∬[H(r)φ(r,t)+H(t)φ(t,r)]dν(r)dν(t).

**Lemma 2.** W(H) converges absolutely, and μ is reflectionless if and only if W(H) = 0 for all such H.

*Proof.* The bracket is the mean over |x| = r, |y| = t of K(x−y)·(g(x)−g(y)), g(x) = H(|x|)x/|x|. As g is Lipschitz, it is at most C_HU(r,t); and if t is outside the support of H, it is H(r)φ(r,t) = O(|H(r)|rt^{−s−1}). So (1.1) converges absolutely. Let ψ be a radial cut-off and
L(f) = ½∬K(x−y)[f(y)ψ(x)−ψ(y)f(x)]dμdμ + ∬(1−ψ(x))[K(x−y)−K(x)]f(y)dμ(y)dμ(x), f ∈ Lip_0(R^d).
If ∫f dμ = 0, this is the pairing ⟨R(fμ),1⟩_μ. So μ is reflectionless if and only if L(f) = C_0∫f dμ for a constant vector C_0. μ is invariant under O(d), hence L(f∘ρ) = ρ^{−1}L(f), and C_0 = ρC_0 for all ρ ∈ O(d); so C_0 = 0. Therefore μ is reflectionless if and only if L = 0. For g = (g_1,…,g_d) as above ΣL(g_i)_i = −W(H) (the terms with K(x) vanish by symmetry). So L = 0 gives W = 0. Conversely, L(f)·e = L(f∘ρ)·ρ^{−1}e; averaging over O(d) we get L(f)·e = ΣL(g_i)_i with g(x) = ∫f(ρx)ρ^{−1}e dρ. This field is Lipschitz with compact support and equivariant under O(d), so g(x) = H(|x|)x/|x| with a Lipschitz H, H(0) = 0. ∎

## 2. Mass coordinates and the block identity

Let ν ≠ 0 be as in Section 1 (no mass at 0, finite local energy, restricted growth), M_0 = ν((0,∞)) ∈ (0,∞], N(ρ) = ν((0,ρ]), and let Q: (0,M_0) → (0,∞) be the nondecreasing left-continuous function with Q_#m_1 = ν. S is the family of the maximal intervals (σ,σ'] of positive length on which Q is constant (the atoms). A *cut* is a number κ ∈ (0,M_0) that is not an interior point of an interval of S. For later use we admit an external pressure p ≥ 0: (ν,p) is called an *equilibrium* if
(2.1)  W(H) = p∫H(r)r dν(r) for all H as in (1.1).
For p = 0 this means that μ is reflectionless. For a function F on (0,M_0) that is constant on the intervals of S let
W[F] = ∬_{m'<m}[F(m)P(Q(m),Q(m'))+F(m')P(Q(m'),Q(m))]dmdm'.
Then W(H) = W[H(Q)/Q]. For m' < m not in the same atom, P(Q(m'),Q(m)) < 0, and by Lemma 1(a) the bracket is
(2.2)  F(m)U(Q(m),Q(m')) − (F(m')−F(m))|P(Q(m'),Q(m))|.
Let E(κ) = ½∬_{m,m'≤κ}U(Q(m),Q(m'))dmdm' < ∞ and Π(κ) = ∬_{m'≤κ<m}|P(Q(m'),Q(m))|dmdm'.

**Lemma 3.** Let (ν,p) be an equilibrium. (a) For every cut κ
(2.3)  Π(κ) + p∫_0^κQ²dm = E(κ).
(b) Let F have bounded variation on (0,M_0), be constant on the intervals of S and 0 for m > m_1, where m_1 < M_0. Then ∬_{m'<m}|F(m)−F(m')||P(Q(m'),Q(m))|dmdm' ≤ |dF|((0,m_1])·sup_{κ≤m_1}E(κ) < ∞ (more exactly ∫E d|dF|), and W[F] = p∫FQ²dm.

*Proof.* (a) Let x = Q(κ), x' = Q(κ+). If x < x', take H(r) = r on [0,x], H = 0 on [x',∞), linear in between; (2.1) is (2.3). Let x = x'. Let a_n = |{m > κ: Q(m) < x+2^{−n}}| and b_n = |{m ≤ κ: Q(m) > x−2^{−n}}|. At most one of the two decreasing sequences has a positive limit (if x is an atom, κ is one end point of its interval). *Right ramp:* H = rρ_n(r), ρ_n = 1 for r ≤ x, 0 for r ≥ x+2^{−n}, linear in between; F_n = ρ_n(Q). *Left ramp:* ρ_n = 1 for r ≤ x−2^{−n}, 0 for r ≥ x. Consider n → ∞ with the right ramps and suppose a_n → 0. In (2.2) the part with U tends to E(κ), and the right side of (2.1) to p∫_0^κQ². The pairs m' ≤ κ < m give ∬(1−F_n(m))|P| ↑ Π(κ). All terms with |P| are ≥ 0, so Π(κ) ≤ E(κ) < ∞. The remaining pairs κ < m' < m give an error e_n ≥ 0. There F_n(m')−F_n(m) ≤ min(1, 2^n|Q(m)−Q(m')|) and F_n(m') = 0 unless m' is in the ramp, so with constants depending on x
e_n ≤ C_x a_n(1+Σ_{j≤n}2^{jβ}a_{j−1}) (sum over those j ≥ 1 with 2^{−j} ≤ x; far m are included in the 1 by restricted growth).
The left ramps give the same with b instead of a. By Lemma 1(d) and Π(κ) < ∞ (which follows in both cases) Σ_j2^{jβ}a_jb_j < ∞. Choose a sequence of n with a_n ≤ b_n and a_n → 0, or with b_n ≤ a_n and b_n → 0; one of the two is possible. In the first case a_na_{j−1} ≤ min(a_n,b_{j−1})a_{j−1} for j ≤ n, which is dominated by b_{j−1}a_{j−1} and tends to 0 for fixed j. So e_n → 0 along the sequence, and (2.3) follows. The second case is the same with the left ramps.
(b) F(m) = −∫_{κ≥m}dF(κ), and dF lives on cuts. For F = 1_{m≤κ} the claim is (2.3). Integrate with respect to −dF; Fubini's theorem applies, because ∫(E+Π)d|dF| ≤ 2∫E d|dF| < ∞ (E is nondecreasing). ∎

*Remark.* (2.3) says that the energy of an inner block is equal to the virial that the outer masses and the pressure exert on it.

## 3. Scale-invariant estimates

(ν,p) is an equilibrium, ν ≠ 0. For a cut m let A(m) = p + ∫_m^{M_0}Q^{−s−1}dm'. For ρ > 0 let a(ρ) = p + ∫_{t>ρ}t^{−s−1}dν(t) = A(N(ρ)).

**Lemma 4.** (a) N(ρ) ≤ Cρ^{s+1}a(ρ) for all ρ > 0. (b) ρ^{s+1}a(ρ) ≤ CN(ρ) for ρ = Q(m), m ∈ (0,M_0). (c) For every cut m ∈ (0,M_0): A(m) ≈ mQ(m)^{−s−1}. If p = 0, then M_0 = ∞.

*Proof.* (a) Let N(ρ) > 0, H(r) = rχ(r/ρ), χ = 1 on [0,1], χ = 0 on [2,∞), linear in between, F = χ(Q/ρ). By (2.1), (2.2) ∬_{m'<m}F(m)U = ∬_{m'<m}(F(m')−F(m))|P(Q(m'),Q(m))| + p∫FQ². The left side is at least cN(ρ)²ρ^{1−s}. On the right only Q(m') < 2ρ, Q(m) > ρ count. If Q(m) ≤ 4ρ, the integrand is at most C(|Q(m)−Q(m')|/ρ)^{1−β}ρ^{1−s} ≤ C'ρ^{1−s}; if Q(m) > 4ρ, it is at most Cρ²Q(m)^{−s−1}. As N(4ρ)−N(ρ) ≤ (4ρ)^{s+1}a(ρ), the right side is at most CN(2ρ)ρ²a(ρ). With b = ρ^{s+1}a(ρ) this is N(ρ)² ≤ CN(2ρ)b ≤ C'(N(ρ)+b)b, so N(ρ) ≤ C''b.
(b) Let β' = (1+β)/2 and N = N(ρ). *There is y ∈ [ρ/2,ρ) with ν((y−δ,y]) ≤ 20N(δ/ρ)^{β'} for all δ ∈ (0,ρ].* Otherwise every y ∈ [ρ/2,ρ) is the right end point of an interval J_y = (y−δ_y,y] with ν(J_y) > 20N(δ_y/ρ)^{β'}; by Vitali's lemma there are disjoint J_i among them with Σδ_i ≥ ρ/12, and N ≥ Σν(J_i) ≥ 20N Σ(δ_i/ρ)^{β'} ≥ 20N·(1/12)^{β'} > N, because β' < 1. This is a contradiction. Let κ = N(y), κ_0 = N(ρ), n = κ_0−κ = ν((y,ρ]) > 0 (as ρ = Q(m)). Apply Lemma 3 to F = 1_{κ<m≤κ_0} (if κ_0 = M_0, use (2.1) directly in the upper cut). The pairs inside the block give at most Cρ^{1−s}n². The pairs m' ≤ κ < m ≤ κ_0 give at most n∫_{m'≤κ}P(y,Q(m'))dm' ≤ Cnρ^{1−s}Σ_{k≥0}2^{kβ}ν((y−2^{−k}ρ,y]) ≤ C'nρ^{1−s}N, because P(·,t) is decreasing on (t,∞). The outer masses and p contribute at most −cnρ²a(ρ), by Lemma 1(d). The sum is 0, so ρ²a(ρ) ≤ Cρ^{1−s}N.
(c) If m = N(Q(m)), this is (a) and (b). Every other cut m is a limit from the left of such numbers, and A and Q are left-continuous. Let p = 0 and M_0 < ∞. If an interval of S ends at M_0, then (a) with ρ = its radius gives M_0 ≤ 0. Otherwise there are cuts m ↑ M_0, and cmQ(m)^{−s−1} ≤ A(m) ≤ (M_0−m)Q(m)^{−s−1}, a contradiction. ∎

**Lemma 5 (scales).** Let m < m' be cuts in (0,M_0).
(a) Q(m')/Q(m) ≥ c(m'/m)^{1/(s+1)}. (b) If m' ≥ 2m, then A(m') ≤ θ_0A(m) with θ_0 = θ_0(d,s) < 1.
(c) If m' ≤ 2m, then Q(m') ≤ CQ(m). If m' is the smallest cut ≥ 2m, then Q(m')/Q(m) ≈ (m'/m)^{1/(s+1)}.
(d) E(m) ≈ m²Q(m)^{1−s} =: B(m). If m_1 < m_2 < … < m_k are cuts with m_{i+1} ≥ 2m_i, then ΣB(m_i) ≤ CB(m_k); so B(m_i) ≤ Cθ_1^{k−i}B(m_k), θ_1 = θ_1(d,s) < 1.

*Proof.* (a) A(m') ≤ A(m) and Lemma 4(c). (b) A(m) ≥ (m'−m)Q(m')^{−s−1}+A(m') ≥ (1+c)A(m'). (c) *First step:* if Q(m') ≥ ΛQ(m), then m' ≥ (1+c_1)m, for suitable Λ, c_1 > 0. Indeed m'−m ≥ Q(m)^{s+1}(A(m)−A(m')) ≥ cm − Cm'Λ^{−s−1}. *Second step:* let κ* < m' ≤ 2m, κ* ≥ m a cut and x = Q(κ*+). Then cκ*Q(κ*)^{−s−1} ≤ A(κ*) ≤ (m'−κ*)x^{−s−1}+Cm'Q(m')^{−s−1} ≤ Cmx^{−s−1}, so x ≤ CQ(κ*). Now start with m and pass repeatedly to the supremum κ* of the cuts at which Q is less than Λ times the last value; each step multiplies Q by at most CΛ and the mass by at least 1+c_1. So after at most C steps m' is reached. For the second statement let κ be the largest cut ≤ 2m. If κ < m', then (κ,m'] ∈ S, A(κ) ≤ Cm'Q(m')^{−s−1}, hence Q(m') ≤ C(m'/κ)^{1/(s+1)}Q(κ); use (a). (d) With ρ = Q(m) and F as in the proof of Lemma 4(a), E(m) ≤ CN(2ρ)ρ²a(ρ) ≤ C(m+ρ^{s+1}A(m))ρ²A(m) ≤ C'm²ρ^{1−s} (if m < N(ρ), pass to cuts from the left). For the lower bound, U ≥ (2Q(m))^{1−s} on {m',m'' ≤ m}. The blocks (m_{i−1},m_i] have masses ≥ m_i/2, so ΣB(m_i) ≤ CE(m_k) ≤ C'B(m_k). The last claim follows from this inequality for all k. ∎

## 4. Two solutions with the same mass structure: comparison

Let Q_1, Q_2 belong to two reflectionless measures (p = 0, M_0 = ∞) with the same S, and η = log(Q_2/Q_1). *Scales:* fix a cut m_0; for k ≥ 0 let m_{k+1} be the smallest cut ≥ 2m_k; for k ≤ 0 let m_{k−1} be the largest cut ≤ m_k/2, as long as there is one. So k runs through Z or through {k ≥ k_−}. By Lemma 5(a), (c), Q_i(m_{k+1})/Q_i(m_k) ≈ (m_{k+1}/m_k)^{1/(s+1)} for i = 1,2 (for k < 0 use (c) twice), and between m_k and m_{k+1} the function log Q_i grows by O(1), apart from one jump of the size (s+1)^{−1}log(m_{k+1}/m_k)+O(1). Hence
(4.1)  the variation of η on [m_k,m_{k+1}] is at most C; so |η(m)−η(m')| ≤ C(1+|k−k'|) for m ∈ [m_k,m_{k+1}], m' ∈ [m_{k'},m_{k'+1}].
Let B_i(m) = m²Q_i(m)^{1−s}. By Lemma 5(d), Σ_{k≤0}B_i(m_k) < ∞.

Let m_* be a cut, and let g be a function on (0,∞), constant on the intervals of S, of bounded variation on bounded sets, constant near 0, such that Q~ = Q_1e^g is nondecreasing and g ≥ −C_g or Q~ ≥ c_g min(Q_1,Q_2). Let W~ be W with Q~ in place of Q. (Where it is used, W~[h] converges absolutely; see Section 5.)

**Lemma 6 (comparison).** Let w > 0 be a function on (0,m_*]. In the following, h runs through the functions h ≥ 0 of bounded variation, constant on the intervals of S, with support in [ε,m_*] for some ε > 0 (if there is a smallest cut, all supports in (0,m_*] are allowed).
(i) If η ≤ g on (m_*,∞) and W~[h] ≤ −∫hw dm for all h, then η ≤ g on (0,m_*].
(ii) If η ≥ g on (m_*,∞) and W~[h] ≥ ∫hw dm for all h, then η ≥ g on (0,m_*].

*Proof.* (i) Let ξ = η−g, so Q_2 = Q~e^ξ, and h = min(1,ξ^+); h = 0 on (m_*,∞). If k runs through Z, let u = u_K be the function with u = 1 for m > m_{−K}, u = 0 for m ≤ m_{−2K}, and u = 1−j/K on (m_{−K−j},m_{−K−j+1}], 1 ≤ j ≤ K; otherwise u = 1. By Lemma 3(b), W_2[e^{(s−1)ξ}hu] = 0. Consider a pair of labels a, b with ξ_a ≤ ξ_b, δ = ξ_b−ξ_a. By homogeneity e^{(s−1)ξ_a}P(Q_2(a),Q_2(b)) = P(Q~(a),Q~(b)e^{δ}) and e^{(s−1)ξ_b}P(Q_2(b),Q_2(a)) = P(Q~(b),Q~(a)e^{−δ}). By Lemma 1(c), c(b,ae^{−θ}) = e^{(s−1)θ}c(a,be^{θ}). So the contribution of the pair to W_2[e^{(s−1)ξ}hu]−W~[hu] is
(4.2)  ∫_0^δ c(Q~(a),Q~(b)e^θ)[(hu)_a − (hu)_be^{(s−1)θ}]dθ ≤ h_a|u_a−u_b| ℓ_{ab},  ℓ_{ab} = ∫_0^δ c(Q~(a),Q~(b)e^θ)dθ,
because h_a ≤ h_b. Therefore ∫huw dm ≤ −W~[hu] ≤ Err_K := ∬_{pairs}|u_a−u_b|ℓ_{ab}. We show Err_K → 0; then h = 0 and (i) is proved.
Let i < j be the two labels of the pair. *Claim:* ℓ_{ab} ≤ C(e^{(s−1)ξ_i}|P(Q_2(i),Q_2(j))| + |P(Q~(i),Q~(j))|). If a = i, then ℓ = P(Q~(i),Q~(j)e^δ)−P(Q~(i),Q~(j)) ≤ |P(Q~(i),Q~(j))|. Let a = j; then Q_2(i)/Q_2(j) = e^δQ~(i)/Q~(j) ≤ 1. If this quotient is ≥ 1/2, then ℓ ≤ e^{(s−1)ξ_j}P(Q_2(j),Q_2(i)) ≤ Ce^{(s−1)ξ_i}|P(Q_2(i),Q_2(j))| by Lemma 1(d) and ξ_j ≤ ξ_i. If it is < 1/2, then ℓ ≤ C(Q~(i)e^δ)²Q~(j)^{−s−1} = Ce^{(s−1)ξ_j}Q_2(i)²Q_2(j)^{−s−1}, and this is at most the same bound.
Near 0 the function g is a constant g_−. The function u jumps by 1/K at the cuts κ = m_k, −2K ≤ k ≤ −K. For such a κ let i ≤ κ < j. For i ∈ (m_{k'−1},m_{k'}], k' ≤ k, Lemma 3(a), Lemma 5 and (4.1) give (constants C_* depend on Q_1, Q_2, g, but not on K)
∬_{i,j}e^{(s−1)ξ_i}|P(Q_2(i),Q_2(j))| ≤ C_*e^{(s−1)η(m_{k'})}·θ_0^{k−k'}·m_{k'}²Q_2(m_{k'})^{1−s} = C_*θ_0^{k−k'}B_1(m_{k'})
(for k'−k = O(1) use Π_2(κ) = E_2(κ) ≈ B_2(κ); for smaller k' use |P(r,t)| ≤ Cr²t^{−s−1} and A_2(m_k) ≤ Cθ_0^{k−k'}A_2(m_{k'})). The second term of the claim is treated in the same way with Q~, which is a multiple of Q_1 near 0 and at least c·min(Q_1,Q_2) elsewhere. Since B_1(m_{k'}) ≤ CB_1(m_k), the sum over k' ≤ k is at most C_*B_1(m_k). So Err_K ≤ C_*K^{−1}Σ_{k=−2K}^{−K}(B_1+B_2)(m_k) → 0.
(ii) Let ζ = g−η, so Q~ = Q_2e^ζ, h = min(1,ζ^+). The same computation with Q_2 as base gives W~[e^{(s−1)ζ}hu] − W_2[hu] ≤ Err_K → 0, and W_2[hu] = 0. By hypothesis the left side is at least ∫huw dm. So h = 0. ∎

## 5. Barriers and uniqueness (V3)

Q_1, Q_2, η as in Section 4; a_1, A_1 belong to Q_1. Let m_* be a cut, R = Q_1(m_*). Fix a nonincreasing χ_0 ∈ C²(R) with χ_0 = 1 on (−∞,1/2], χ_0 = 0 on [1,∞), and let v = χ_0(Q_1/R), ϑ = 0 for Q_1 ≤ 2R, ϑ = 1 for Q_1 ≥ 3R, ϑ = log(Q_1/2R)/log(3/2) in between. Let 0 < ω' ≤ 1/4, 0 < ε ≤ min(ε_0,ω'), and let m_b ∈ (m_*,∞] with Q_1(m_b) ≥ 3R.
*Upper barrier:* let η ≤ M on (m_*,m_b]; g = M−εv on (0,m_*], g = max(η,M−ω'ϑ) on (m_*,∞).
*Lower barrier:* let η ≥ μ on [m_*,m_b]; g = μ+εv on (0,m_*], g = min(η,μ+ω'ϑ) on (m_*,∞).
In both cases Q~ = Q_1e^g is nondecreasing (r e^{∓ω'ϑ} is increasing in r because ω' ≤ 1/4 < log(3/2)), g is constant near 0, and Q~ satisfies the hypotheses of Section 4.

**Lemma 7.** Let h be as in Lemma 6 and h^ = he^{(1−s)g}. With constants c_8, C_8 depending only on d, s:
(i) for the upper barrier W~[h] ≤ ∫h^Q_1²dm·{C_8εa_1(R) − c_8ω'G^+ + C_8T^+}, G^+ = ∫_{Q_1>3R, η≤M−ω'}Q_1^{−s−1}dm, T^+ = ∫_{m>m_b, η>M}Q_1^{−s−1}min(1,η−M)dm;
(ii) for the lower barrier W~[h] ≥ ∫h^Q_1²dm·{−C_8εa_1(R) + c_8ω'G^− − C_8T^−}, G^− = ∫_{Q_1>3R, η≥μ+ω'}Q_1^{−s−1}dm, T^− = ∫_{m>m_b}(e^{(s+1)μ}Q_2^{−s−1}−Q_1^{−s−1})^+dm.

*Proof.* (i) Write r_i = Q_1(i). By homogeneity h_iP(Q~(i),Q~(j)) = h^_iP(r_i,r_je^{g_j−g_i}). Let ε_i = −εr_iχ_0'(r_i/R)/R ∈ [0,Cε], λ_i = (1+ε_i)^{−β} and G_{ij} = P(r_i,r_je^{g_j−g_i})−λ_iP(r_i,r_j). By Lemma 3(b), W_1[h^λ] = 0; so W~[h] = ∫h^_i∫G_{ij}dj di, if ∫∫h^_i|G_{ij}| < ∞. We estimate G_{ij} for i ≤ m_*.
*r_j ≤ 2R, r_i ≤ R/4:* G = 0 for r_j ≤ R/2; otherwise 0 ≤ g_j−g_i ≤ ε, and |G| ≤ Cεr_i²r_j^{−s−1}. *r_j ≤ 2R, r_i > R/4:* |G| ≤ CεR^{1−s}. Indeed, F in Lemma 1 has c−a−b = 1−β ∉ Z, so F(z) = A(z)+(1−z)^{1−β}B(z) with A, B analytic near z = 1, and P(1,e^τ) = −A_0sign(τ)|τ|^{−β}+p_1(τ), A_0 > 0, p_1 bounded, |p_1'| ≤ C|τ|^{−β} for 0 < |τ| ≤ 3. If r_j = r_ie^τ, then r_je^{g_j−g_i} = r_ie^{τ'}, τ' = (1+ε_i)τ+O(ετ²), and so |τ'|^{−β}−(1+ε_i)^{−β}|τ|^{−β} = O(ε|τ|^{1−β}), p_1(τ')−λ_ip_1(τ) = O(ε). For τ < −3 use |∂_θP(r,te^θ)| ≤ Cr^{1−s}. As N_1(2R) ≤ N_1(R)+(2R)^{s+1}a_1(R) ≤ CR^{s+1}a_1(R) (Lemma 4(a)), the part r_j ≤ 2R of ∫|G_{ij}|dj is at most Cεr_i²a_1(R).
*r_j > 2R:* here r_je^{g_j−g_i} ≥ (3/2)R, c(r_i,r_je^θ) ≈ r_i²r_j^{−s−1}e^{−(s+1)θ} on the way, and (1−λ_i)P(r_i,r_j) ≤ 0. With x = g_j−M, g_j−g_i = x+εv(i). So G ≤ r_i²r_j^{−s−1}(−c|x|+Cε) for x ≤ 0 and G ≤ Cr_i²r_j^{−s−1}(min(1,x)+ε) for x > 0. If r_j > 3R and η_j ≤ M−ω', then x = −ω'; x > 0 occurs only for j > m_b. Integrate over j.
(ii) The same with ε_i ∈ [−Cε,0], λ_i ≥ 1. The only new point are the j > m_b with η_j < μ. There Q~(j) = Q_2(j) ≥ Q_2(m_b) ≥ Q_1(m_b)e^μ, so r_je^{g_j−g_i} ≥ 3Re^{−ε}, and G ≥ −Cr_i²r_j^{−s−1}(e^{(s+1)(μ−η_j+ε)}−1) ≥ −C'r_i²[e^{(s+1)μ}Q_2(j)^{−s−1}−r_j^{−s−1}+ε(e^{(s+1)μ}Q_2(j)^{−s−1})]; the last term is absorbed in T^− and in εa_1(R). ∎

**Theorem 1 (V3 is true).** Let two rotation-invariant reflectionless measures ≠ 0 have the same mass structure. Then Q_2 = λQ_1 for some λ > 0, that is, they are images of each other under a dilation.

*Proof.* We have a_1(3R) ≥ ca_1(R), since a_1(R)−a_1(3R) ≤ R^{−s−1}N_1(3R) ≤ Ca_1(3R), and A_1(m_*) ≤ Cm_*R^{−s−1} ≤ Ca_1(R).
*Step 1: η is bounded.* Let l_0 ∈ N, m_* = m_k, m_b = m_{k+l_0}, M = η(m_k)+C(1+l_0)+1 with C from (4.1), ω' = 1/4. Then η ≤ M−1 on (m_k,m_b], T^+ ≤ A_1(m_b) ≤ θ_0^{l_0}A_1(m_k) ≤ Cθ_0^{l_0}a_1(R), and G^+ ≥ a_1(3R)−A_1(m_b) ≥ (c−Cθ_0^{l_0})a_1(R). For a fixed large l_0 and a fixed small ε, both depending only on d and s, the bracket in Lemma 7(i) is ≤ −c'a_1(R). By Lemma 6(i), η ≤ g ≤ M on (0,m_k]. So η(m) ≤ η(m_k)+C' for all m ≤ m_k and all k. In the same way Lemma 7(ii), 6(ii) with μ = η(m_k)−C(1+l_0)−1 give η(m) ≥ η(m_k)−C'; here T^− ≤ e^{(s+1)μ}A_2(m_b) ≤ Cθ_0^{l_0}e^{(s+1)(μ−η(m_k))}m_kR^{−s−1} ≤ C'θ_0^{l_0}a_1(R). Hence sup η−inf η ≤ 2C'.
*Step 2: η is constant.* Let M = sup η, μ = inf η, and suppose ω = M−μ > 0. Let ω' = min(ω/2,1/4), m_* = m_k, m_b = ∞; so T^± = 0. Every label satisfies η ≤ M−ω' or η ≥ μ+ω'. So for every k one of the numbers G^+, G^− is at least a_1(3R)/2 ≥ ca_1(R). If this is G^+, then with ε = c''ω' the bracket in Lemma 7(i) is negative, and Lemma 6(i) gives η ≤ M−ε on {Q_1 ≤ R/2}. In the other case η ≥ μ+ε on {Q_1 ≤ R/2}. One of the two cases occurs for infinitely many k → ∞, and R = Q_1(m_k) → ∞. So sup η ≤ M−ε or inf η ≥ μ+ε, a contradiction. ∎

## 6. Existence (V2) and V1

**Theorem 2 (V2 is true).** For every family S of pairwise disjoint bounded intervals (σ,σ'] of (0,∞) (also S = ∅) there is a rotation-invariant reflectionless measure with the mass structure S.

*Proof.* *Step 1: truncated problems.* There are cuts M_n → ∞ of S. Let S_n be the family of the intervals of S in (0,M_n], and let K_n be the set of all nondecreasing left-continuous Q: (0,M_n] → [0,∞] that are constant on the intervals of S_n. Let
J(Q) = ½∬U(Q(m),Q(m'))dmdm' + ((s−1)/2)∫Q²dm (over (0,M_n]), U(0,0) = ∞.
For Q_0(m) = (m^+)^{1/d}, where m^+ is the right end of the interval of S that contains m, or m^+ = m, we have J(Q_0) ≤ C∫_0^{M_n}m·m^{(1−s)/d}dm + C_n < ∞, by U(r,t) ≤ C max(r,t)^{1−s}. A minimizing sequence has bounded ∫Q²; by Helly's theorem a subsequence converges almost everywhere, and by Fatou's lemma (U is lower semicontinuous) the limit Q_n is a minimizer. As J(Q_n) < ∞, Q_n > 0 on (0,M_n].
*Q_n is an equilibrium with p = 1.* Let H be as in (1.1). For small |ε| the function Q_n+εH(Q_n) is in K_n. The derivative of U(r+εH(r),t+εH(t)) at ε = 0 is −(s−1)[H(r)φ(r,t)+H(t)φ(t,r)], also for r = t, and it is at most C_HU(r,t) for all small ε. So 0 = dJ/dε = −(s−1)(W(H)−∫H(Q_n)Q_ndm).
*The mass structure of Q_n is S_n.* Otherwise Q_n is constant, = x, on an interval (σ,σ'] with a cut κ of S in its interior. Let Q^ε = Q_n on (0,κ] and Q^ε = Q_n+ε on (κ,M_n]; Q^ε ∈ K_n. For m' ≤ κ < m, U(Q_n(m'),·) is decreasing on [Q_n(m'),∞), and U(x,x+ε) ≤ U(x,x)−c_xε^{1−β}. If both labels are > κ, U does not increase, because the derivative of U(r+ε,t+ε) is −(s−1) times the mean of K(x−y)·(x/|x|−y/|y|) ≥ 0. The quadratic term grows by at most C_nε. So J(Q^ε) ≤ J(Q_n)−c(κ−σ)(σ'−κ)ε^{1−β}+C_nε < J(Q_n) for small ε, a contradiction.
*Step 2: the limit.* Fix a cut m_0 of S and the scales m_k of S as in Section 4. Let q_n = Q_n/Q_n(m_0); by homogeneity q_n is an equilibrium with p_n = Q_n(m_0)^{s+1} and the same mass structure S_n, and q_n(m_0) = 1. Lemmas 3-5 hold for all q_n with constants that depend only on d, s. So for every k the numbers q_n(m_k), m_k < M_n, lie between two positive constants that do not depend on n, and q_n(m_k) ≥ c(m_k/m_0)^{1/(s+1)} for k ≥ 0. With A_n(m) = p_n+∫_m^{M_n}q_n^{−s−1}, Lemma 5(b) gives A_n(m_k) ≤ θ_0^kA_n(m_0) ≤ C_0θ_0^k for k ≥ 0, m_k < M_n. In particular p_n → 0. By Lemma 5(d), E_n(m_k) ≤ C_0C(k), and E_n(m_{−k}) ≤ C_0θ_1^k. By Helly's theorem q_n → Q almost everywhere for a subsequence, 0 < Q < ∞, Q nondecreasing (take it left-continuous), constant on the intervals of S, Q(m) → ∞ for m → ∞. By Fatou's lemma ν = Q_#m_1 has finite local energy and restricted growth, and it has no mass at 0.
*The equation.* Let H be as in (1.1), Ψ(r,t) = H(r)φ(r,t)+H(t)φ(t,r). Ψ is continuous on (0,∞)², also on the diagonal, |Ψ| ≤ C_HU, and |Ψ(r,t)| ≤ C_Hrt^{−s−1} for large t. So W_n(H) → W(H): on [m_{−k},m_k]² the integrands are uniformly bounded; the labels m' > m_k contribute at most Cθ_0^k; the pairs with m ≤ m_{−k}, m' ≤ m_l contribute at most C_H(E_n(m_{−k})+Σ_{j=−k}^{l}m_{−k}m_jq_n(m_j)^{1−s}) ≤ C(l)(θ_1^k+Σ_{j=−k}^{l}2^{−(j+k)}B_n(m_j)), and this is small for large k, uniformly in n, since B_n(m_j) ≤ C(l)θ_1^{−j}. The right sides p_n∫H(q_n)q_ndm tend to 0. So W(H) = 0, and ∫ω_tdν(t) is reflectionless by Lemma 2.
*No atoms merge.* Suppose that Q is constant on an interval (σ,σ'] with a cut κ of S in its interior. For m' ≤ κ < m we have q_n(m') < q_n(m), since q_n has the mass structure S_n; and q_n(m)−q_n(m') → 0 for almost all such m, m' in (σ,σ']. So |P(q_n(m'),q_n(m))| → ∞, and by Fatou's lemma Π_n(κ) → ∞. But Π_n(κ) ≤ E_n(κ) ≤ C by (2.3), a contradiction. Hence the mass structure of Q is S. ∎

**Theorem 3 (answer to V1).** Let w_0, w_1, … > 0. There are radii 0 < r_0 < r_1 < … such that Σw_jω_{r_j} is reflectionless if and only if Σw_j = ∞. Then the radii are unique up to a common factor, and r_j → ∞.

*Proof.* If Σw_j = ∞, the intervals (W_{j−1},W_j], W_j = w_0+…+w_j, W_{−1} = 0, form a family S that covers (0,∞). Theorem 2 gives a measure with this mass structure, and it is Σw_jω_{r_j} with strictly increasing r_j. Uniqueness is Theorem 1. A reflectionless rotation-invariant measure ≠ 0 has infinite mass by Lemma 4(c), so Σw_j = ∞ is necessary, and r_j → ∞ as ν is locally finite. ∎

## 7. V4

For 2 ≤ n ≤ d write R^d = R^{d−n}×R^n ∋ (z,y) and s_n = s−(d−n) ∈ (n−1,n); ω_t^{(n)} is the rotation-invariant probability measure on {|y| = t} ⊂ R^n.

**Lemma 8 (lifting).** Let 1 ≤ n ≤ d, μ = m_{d−n}⊗μ' with a locally finite measure μ' on R^n. If n ≥ 2, then μ is diffuse, has restricted growth, is reflectionless for s in R^d if and only if μ' has the same property for s_n in R^n. For n = 1 every μ is diffuse, and μ has restricted growth and is reflectionless if and only if μ' is k-reflectionless.

*Proof.* Let x = (z,y). If n ≥ 2, then s−1 > d−2 ≥ d−n, and integration of |x|^{1−s} over z in a bounded set gives ≈ |y|^{1−s_n} for bounded y; ∫|x|^{−s−1}dz = C|y|^{−s_n−1}. This gives the first two properties. (For n = 1 the first integral is bounded.) Let f ∈ Lip_0(R^d), ∫f dμ = 0, F(y) = ∫f(z,y)dz ∈ Lip_0(R^n), ∫F dμ' = 0; every such F occurs. Let K_s^ε(x) = x(|x|²+ε²)^{−(s+1)/2}. By dominated convergence ⟨R(fμ),1⟩_μ is the limit for ε → 0 of the same expression with K^ε, and since K^ε is bounded and ∫f dμ = 0, that expression is ∫(∫[K_s^ε(x−x')−K_s^ε(x)]f(x')dμ(x'))dμ(x), with an inner integral O((1+|x|)^{−s−1}). Integrate first over the variable z of x: ∫K_s^ε(z,y)dz = (0,c_*K_{s_n}^ε(y)), c_* > 0. The result is c_*(0,·) times the same expression for F and μ'. Let ε → 0. (For n = 1, K_{s_1} = k with β = s−d+1.) ∎

**Lemma 9.** Let G be a connected group of isometries of R^d with an orbit of dimension d−1, and let μ be a locally finite G-invariant measure. Up to a rigid motion μ is one of the following: (P) m_{d−1}⊗ν, ν a measure on R; (C_n), 2 ≤ n ≤ d: m_{d−n}⊗(∫ω_t^{(n)}dν(t)+cδ_0), ν a measure on (0,∞).

*Proof.* μ is invariant under the closure G^ of G, a connected closed subgroup of the isometry group; its orbits are closed submanifolds, and one of them has a dimension ≥ d−1. If an orbit has dimension d, it is open and closed, so G^ is transitive and μ is a multiple of m_d (uniqueness of the invariant measure of a homogeneous space with compact isotropy groups); this is (P). Otherwise let O be an orbit of dimension d−1. It is a complete connected hypersurface with constant principal curvatures, because G^ acts transitively on it by isometries of R^d. By the theorem of Levi-Civita (d = 3) and Segre, O is, up to a rigid motion, a hyperplane or R^{d−n}×{|y| = r}, 2 ≤ n ≤ d (for d = 2: a line or a circle). *Hyperplane {x_d = 0}:* the elements of G^ preserve it and, by connectedness, its two sides; so they have the form (x',x_d) ↦ (g'x',x_d) with the g' transitive on R^{d−1}, and μ = m_{d−1}⊗ν. *R^{d−n}×{|y| = r}:* the elements of G^ preserve O, hence the axis {y = 0} and the distance from it; so they have the form (z,y) ↦ (g''z,Ay), A ∈ O(n). These maps commute with (z,y) ↦ (z,λy), so all sets R^{d−n}×{|y| = t}, t > 0, are orbits, and R^{d−n}×{0} is an orbit. By uniqueness of invariant measures on the orbits μ has the form (C_n). ∎

**Theorem 4 (answer to V4).** Let μ ≠ 0 be diffuse with restricted growth, and invariant under a connected group of isometries of R^d with an orbit of dimension d−1. Then μ is reflectionless if and only if, up to a rigid motion, it is one of the following measures.
(P) μ = m_{d−1}⊗ν with a k-reflectionless measure ν on R (β = s−d+1).
(C_n), 2 ≤ n ≤ d: μ = m_{d−n}⊗∫ω_t^{(n)}dν(t), where ∫ω_t^{(n)}dν is a rotation-invariant reflectionless measure in R^n for the exponent s_n. These measures correspond to the families S of pairwise disjoint bounded intervals of (0,∞): for every S there is exactly one ν up to dilations of R^n. For S = ∅ it is a multiple of m_d; for a partition S of (0,∞) it is a family of coaxial cylinders (spheres if n = d) with the prescribed masses w_j, Σw_j = ∞.
The classes (P), (C_2), …, (C_d) have only the multiples of m_d in common.

*Proof.* Lemma 9 and Lemma 8. In (C_n) diffuse implies c = 0, since |z|^{1−s} is not locally integrable on R^{d−n} (s−1 > d−2 ≥ d−n). Theorems 1 and 2 are applied in R^n with s_n. m_n is reflectionless with S = ∅, and its dilates are its multiples; this gives the case S = ∅. *Intersections:* the support of a measure (C_n) contains, with a point off the axis, the whole set R^{d−n}×{|y| = t}. If μ is also of the form (P) or (C_{n'}), n' ≠ n, with respect to other coordinates, it is invariant under two different groups of this kind; the closure of the group that they generate is connected and has an open orbit (otherwise, by Lemma 9, its orbits would be hyperplanes or cylinders of one kind and would contain the orbits of both groups), so it is transitive and μ is a multiple of m_d. ∎

**Lemma 10 (finite mass on the line).** A k-reflectionless measure ν ≠ 0 on R with finite mass is a single atom.

*Proof.* There is a constant c_0 with ½∬(F(x)−F(y))k(x−y)dνdν = c_0∫F dν for all F ∈ Lip_0(R). For F = χ(x/R), χ a cut-off, |F(x)−F(y)||k(x−y)| ≤ C|x−y|^{1−β}/R ≤ CR^{−β} if |x−y| ≤ R, and ≤ C|x−y|^{−β} ≤ CR^{−β} otherwise. So c_0ν(R) = 0 and c_0 = 0. Now take F = max(−R,min(x,R))χ(x/R') and let R' → ∞: ½∬(F_R(x)−F_R(y))k(x−y)dνdν = 0 with F_R = max(−R,min(x,R)). The integrand is ≥ 0. So F_R(x) = F_R(y) for ν×ν-almost all (x,y) and all R, and ν is a single atom. ∎

**Description of the class (P).** By Lemma 10, either μ is a multiple of the surface measure of a hyperplane, or ν has infinite mass and one of the types R, L, Z of n060_R2_blind_statements.md. *The following uses T2, T3, T4 in their positive form; I have not proved them here.* If they are true, then: type R (and, by reflection, type L): for every mass structure at most one ν up to increasing affine maps (T2); type Z: for every family of pairwise disjoint bounded intervals of R there is a ν with this mass structure (T3), unique up to increasing affine maps (T4). The existence for every mass structure of type R is not among T1-T5, and I do not claim it here. So in this part V4 is conditional; the reduction (Theorem 4) and the description of the classes (C_n) are unconditional.
