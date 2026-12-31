Curated by Paata Ivanisvili

# N017-A, blind reconstruction no. 2 (S3, S2, S1; level 2 from the start)

Inputs read: `blind_inputs/n017_A_blind_statements.md` (md5 d19991f0e201ede87efe97a4190e9f3c), `blind_inputs/n017_A_level2.md` (md5 250c341ea80b8d0a3befeb6baf6b597b), the two rule files. Nothing else on this subject was opened.

STATUS: complete (30 December 2026, Pacific time).

## 0. Verdict table

| statement | verdict | where | remark |
|---|---|---|---|
| S3 | PROVED AT LEVEL 2 | Sections 1–3 | C = C(n, C₀,…,C_{n+1}); all smooth kernels, all n, all σ, w, common atoms allowed |
| S2 | PROVED AT LEVEL 2 | Section 4 | 1 < p < ∞; C = C(n,p,C₀,…,C_{N+1}), N = N(n,p) |
| S1 | PROVED AT LEVEL 2 | Section 5 | from S2; 𝒜 ≤ C·(tests) is shown directly from the lower bound of the kernel |
| L6 | PROVED | 2.4, 2.5; 4.2, 4.9(iv) | with a smooth cut-off near the atoms |
| L7 | PROVED | 2.9; 4.11 | |
| L8 | PROVED | 3.3; 3.6, 3.9, 3.12; 4.12 | polynomials fixed, only functionals change |
| L9 | PROVED | 3.4; 4.13 | decay 2^{−(B−n)j} |
| L10 | PROVED | 2.1 | |
| L11 | PROVED | 4.5 | |
| L12 | PROVED | 4.6 | finitely many countable nested families |
| L13 | PROVED | 4.7 | ‖u₀‖ ≤ number of inequalities |
| L14 | PROVED | 4.9–4.13 | one more trivial inequality is needed at the atoms |
| L15 | PROVED | 4.4 | |

L1–L5 are proved for the larger class in 3.7–3.12 (in the form needed there). No lemma of the sheet was found false; the small changes of form are listed in Section 6. S4 is not used.

**Answers to the special questions.** *"Bounded and with bounded range"*: |k| ≤ M < ∞, k(x,y) = 0 for |x−y| ≥ b, k(x,x) = 0 (1.1). *"One-tailed A₂ conditions with holes"*: (A), (A*) in 1.2, i.e. the constant 𝒜² of S2 for p = 2. *Passage from good grids to all functions*: 2.6–2.8, 4.4 and the remark in Section 6.

**Structure of the proof.** Section 2: common atoms, one random grid, far and near parts; what remains is an operator Vf(ℓ) = Σ_{S⊇Q(ℓ)}δ_Sy^S_ℓ. Section 3: Theorem M bounds V by induction on the number of monomials which the functionals v_ℓ do not kill. Section 4: weights u, v reduce p > 2 to weighted L² inequalities with averages with respect to σ and w. Section 5: S1.

## 1. Exact meaning of the hypotheses

**1.1 Kernels.** N ≥ n is a fixed integer: N = n in the proof of S3, N = N(n,p) in the proof of S2. We use only |D_x^jk|+|D_y^jk| ≤ C_j|x−y|^{−n−j} for 0 ≤ j ≤ N+1 (so for S3 only derivatives up to the order n+1). |·| is the Euclidean norm, |·|_∞ the maximum norm (it is used for distances between cubes). *"Bounded and with bounded range"* means: there are M, b < ∞ with |k| ≤ M and k(x,y) = 0 for |x−y| ≥ b; k(x,x) = 0. (Bounded means bounded kernel; k need not vanish near the diagonal.) M and b are used only to know that all integrals converge absolutely and that the norm of T is finite (2.2); they do not enter the final constants. The kernels k_{a,b} of S1 have this property, and they belong to the class with constants C_j′ that depend on C_0,…,C_j, n, χ only.

**1.2 One-tailed A₂ with holes.** A₂ is the least constant with, for all cubes R,

(A) ∫(σ(R∖{x})/(ℓ(R)+|x−c_R|)ⁿ)²dw(x) ≤ A₂σ(R), (A*) ∫(w(R∖{y})/(ℓ(R)+|y−c_R|)ⁿ)²dσ(y) ≤ A₂w(R).

This is 𝒜² for p = 2: for p = 2 the quadratic inequality of S2 for a family is the sum of the inequalities for the single cubes. So S3 is the case p = 2 of S2. (For x ∉ R (A) is the usual one-tailed condition σ(R)ℓ(R)^{−n}∫_{R^c}ℓ(R)ⁿ(ℓ(R)+|x−c_R|)^{−2n}dw ≤ A₂ "with the hole R"; for x ∈ R the point x itself is removed.)

**1.3 Tests.** ‖T1_R‖²_{L²(w)} ≤ 𝒯²σ(R), ‖T*1_R‖²_{L²(σ)} ≤ 𝒯²w(R), norms over all of ℝⁿ. Cubes may be closed, open or half-open: half-open cubes are increasing limits of closed cubes and decreasing limits of open cubes, 1_{R_i} → 1_R boundedly, T1_{R_i} → T1_R pointwise, and Fatou's lemma gives the test for R. The same remark holds for (A), (A*) and for the quadratic inequalities. All cubes below are half-open.

If A₂ = 0 then (w×σ){x≠y} = 0 by 2.1(ii) below and T = 0. So let A₂ > 0. C denotes constants that depend only on n, N and the C_j (and χ).

## 2. Preliminaries for S3

**2.1 Lemma (atoms; L10).** (i) If w_t := w({t}) > 0, then w_t∫_{y≠t}|y−t|^{−2n}dσ(y) ≤ A₂; if σ_t := σ({t}) > 0, then σ_t∫_{x≠t}|x−t|^{−2n}dw(x) ≤ A₂.
(ii) (L10) (w×σ){(x,y): x≠y, x,y ∈ R} ≤ C_nA₂ℓ(R)^{2n} for every cube R.

*Proof.* (i) Let R_η be the cube with centre t and side η. For y ≠ t we have w(R_η∖{y}) ≥ w_t, so (A*) gives w_t²∫_{y≠t}(η+|y−t|)^{−2n}dσ(y) ≤ A₂w(R_η). Let η → 0 (monotone convergence on the left, w(R_η) → w_t on the right). The second claim is dual.
(ii) From (A), ∫_Rσ(R∖{x})²dw(x) ≤ CA₂ℓ(R)^{2n}σ(R). On U := {x ∈ R: σ(R∖{x}) ≥ σ(R)/2} we have σ(R∖{x}) ≤ 2σ(R∖{x})²/σ(R), so ∫_Uσ(R∖{x})dw(x) ≤ CA₂ℓ(R)^{2n}. R∖U has at most one point x₀ (σ_{x₀} > σ(R)/2), and by (i) w_{x₀}σ(R∖{x₀}) ≤ (√nℓ(R))^{2n}A₂. ∎

**2.2 The norm of T is finite.** Let Q_i be the cubes of side b of a partition of ℝⁿ. If f lives on Q_i then Tf lives on 3Q_i, and since k(x,x) = 0,
|⟨T(f1_{Q_i}),g⟩_w| ≤ M∫∫_{x≠y∈3Q_i}|f||g|dσdw ≤ M(C_nA₂)^{1/2}(3b)ⁿ‖f1_{Q_i}‖‖g1_{3Q_i}‖
by 2.1(ii) and Cauchy–Schwarz. Summing over i, ‖T‖ ≤ C_nMbⁿA₂^{1/2} < ∞.

**2.3 Common atoms.** At := {t: σ_t > 0, w_t > 0} (countable). Put K_a := 8(16n)ⁿ and κ := 1/8. For t ∈ At define ℓ_t by σ_tw_t = K_aA₂ℓ_t^{2n}, and let s_t be the largest power 2^i (i ∈ ℤ) with s_t ≤ ℓ_t; so s_t ≤ ℓ_t < 2s_t. Put B_t := {z: 0<|z−t|<4√n s_t}, B′_t := {z: 0<|z−t|<2√n s_t}. By 2.1(i), w_tσ{0<|z−t|<ρ} ≤ A₂ρ^{2n} for ρ > 0. With ρ = 4√n s_t ≤ 4√nℓ_t this gives

(2.1) σ(B_t) ≤ κσ_t, w(B_t) ≤ κw_t.

(2.2) If t ≠ t′ are in At, then t′ ∈ B_t and t ∈ B_{t′} cannot both hold (σ_{t′} ≤ κσ_t ≤ κ²σ_{t′}). So |t−t′| ≥ 4√n min(s_t,s_{t′}). In particular a cube S contains at most one t ∈ At with s_t ≥ ℓ(S)/2.

**2.4 The operator T̃ (L6, first part).** For t ∈ At let χ_t(z) := χ(|z−t|/(√n s_t)); for t ∉ At let χ_t := 1. Put
k^♭(x,y) := χ_y(x)k(x,y), k̃(x,y) := χ_x(y)χ_y(x)k(x,y) (x ≠ y), k̃(x,x) := 0,
and let T̃ be the operator with the kernel k̃. Properties:

(2.3) k̃(x,t) = 0 and k̃(t,x) = 0 if t ∈ At and |x−t| ≤ √n s_t.
(2.4) |D_x^jk^♭(x,y)| ≤ C|x−y|^{−n−j}, x ≠ y, 0 ≤ j ≤ N+1; k̃(x,y) = k^♭(x,y) if x ∉ At or |x−y| ≥ 2√n s_x. (The derivatives of χ_t live where |z−t| ~ √n s_t.) The same holds for T̃* with the roles of x, y and of σ, w exchanged.

**Lemma 2.4.** ‖T−T̃‖_{L²(σ)→L²(w)} ≤ CA₂^{1/2}.

*Proof.* |k−k̃| ≤ C₀|x−y|^{−n}(1_{x∈At, y∈B′_x}+1_{y∈At, x∈B′_y}). By symmetry it is enough to show

(2.5) Σ_{t∈At}w_t(∫_{B′_t}|y−t|^{−n}|f|dσ)² ≤ 4^{n+1}A₂‖f‖²_{L²(σ)}.

For y ∈ ℝⁿ let 𝒩(y) := {t ∈ At: y ∈ B′_t}. If t ≠ t′ are in 𝒩(y) and s_{t′} ≤ s_t, then |t−t′| < 2√n(s_t+s_{t′}) ≤ 4√n s_t, so t′ ∈ B_t and σ_{t′} ≤ κσ_t. By (2.2) s_t ≠ s_{t′}. So 𝒩(y) is ordered by s_t. For t ∈ 𝒩(y) let rk_t(y) ∈ {0,1,…,∞} be the number of t′ ∈ 𝒩(y) with s_{t′} < s_t, and E_j(t) := {y ∈ B′_t: rk_t(y) ≥ j}.

*Claim:* σ(E_j(t)) ≤ κ^{j+1}σ_t and ∫_{E_j(t)}|y−t|^{−2n}dσ(y) ≤ 4ⁿκ^jA₂/w_t for j ≥ 0. For j = 0 this is (2.1) and 2.1(i). Let j ≥ 1, y ∈ E_j(t), and let t′ be the element of 𝒩(y) with the largest s_{t′} < s_t (the s_{t′} are powers of 2, so it exists). Then t′ ∈ B_t and y ∈ E_{j−1}(t′). Hence E_j(t) ⊂ ⋃_{t′∈At∩B_t}E_{j−1}(t′) and by induction σ(E_j(t)) ≤ κ^jσ(B_t) ≤ κ^{j+1}σ_t. Moreover |y−t| ≥ |t′−t|/2: otherwise |t′−t| < 2|t′−y| < 4√n s_{t′}, so t ∈ B_{t′}, which is impossible by (2.2) since t′ ∈ B_t. So
∫_{E_j(t)}|y−t|^{−2n}dσ ≤ Σ_{t′∈At∩B_t}4ⁿ|t′−t|^{−2n}σ(E_{j−1}(t′)) ≤ 4ⁿκ^jΣ_{t′∈At∩B_t}|t′−t|^{−2n}σ_{t′} ≤ 4ⁿκ^jA₂/w_t.

By the claim {rk_t = ∞} is a σ-null set and w_t∫_{B′_t}2^{rk_t(y)}|y−t|^{−2n}dσ ≤ 4ⁿA₂Σ_j(2κ)^j ≤ 2·4ⁿA₂. By Cauchy–Schwarz the left side of (2.5) is at most
Σ_t2·4ⁿA₂∫_{B′_t}2^{−rk_t(y)}|f(y)|²dσ(y) = 2·4ⁿA₂∫|f(y)|²Σ_{t∈𝒩(y)}2^{−rk_t(y)}dσ(y) ≤ 4^{n+1}A₂‖f‖²,
because different t ∈ 𝒩(y) with finite rank have different ranks. ∎

**2.5 Lemma (tests for T̃; L6, second part).** Let E be a cube R, or R∖{t} with t ∈ At∩R and ℓ(R) ≤ s_t, or {t} with t ∈ At. Then ‖T̃1_E‖²_{L²(w)} ≤ 𝒯₁²σ(E), ‖T̃*1_E‖²_{L²(σ)} ≤ 𝒯₁²w(E), where 𝒯₁ := C(𝒯+A₂^{1/2}).

*Proof.* By Lemma 2.4 it is enough to prove this for T. For E = R it is the hypothesis. For E = {t}: ‖T1_{{t}}‖² ≤ C₀²σ_t²∫_{x≠t}|x−t|^{−2n}dw ≤ C₀²A₂σ_t by 2.1(i). Let E = R∖{t}, ℓ(R) ≤ s_t. Then E ⊂ B_t, so σ(E) ≤ κσ_t and w(E) ≤ κw_t.
Let 𝒲 be the set of maximal dyadic subcubes W of R with dist_∞(t,W) ≥ ℓ(W). They form a partition of E, and since the dyadic parent of W is not admissible, ℓ(W) ≤ |y−t|_∞ < 4ℓ(W) for y ∈ W. Let U_i (i ≥ 1) be the union of the W ∈ 𝒲 with ℓ(W) = ρ_i := 2^{−i}ℓ(R); these are at most 8ⁿ cubes, so ‖T1_{U_i}‖² ≤ 8ⁿ𝒯²σ(U_i), and ρ_i ≤ |y−t|_∞ < 4ρ_i on U_i.
*The point x = t.* w_t|T1_E(t)|² ≤ C₀²w_tσ(E)∫_{y≠t}|y−t|^{−2n}dσ ≤ C₀²A₂σ(E).
*Points x ≠ t.* Let m ∈ ℤ with ρ_m ≤ |x−t|_∞ < 2ρ_m (ρ_m = 2^{−m}ℓ(R)). If i ≥ m+3 and y ∈ U_i, then |y−t|_∞ < ρ_m/2, so |x−y| ≥ |x−t|_∞/2. If i ≤ m−2 and y ∈ U_i, then |y−t|_∞ ≥ 4ρ_m > 2|x−t|_∞, so |x−y| ≥ |y−t|_∞/2. Hence
|T1_E(x)| ≤ Σ_{m−1≤i≤m+2}|T1_{U_i}(x)| + C|x−t|^{−n}σ(E) + C1_{|x−t|_∞<ℓ(R)/2}∫_E|y−t|^{−n}dσ(y).
The squares of the L²(w)-norms (over x ≠ t) of the three terms are at most
C Σ_i‖T1_{U_i}‖² ≤ C𝒯²σ(E); Cσ(E)²∫_{x≠t}|x−t|^{−2n}dw ≤ Cσ(E)²A₂/σ_t ≤ CA₂σ(E); Cw{0<|x−t|_∞<ℓ(R)/2}·σ(E)∫_{y≠t}|y−t|^{−2n}dσ ≤ Cκw_tσ(E)A₂/w_t ≤ CA₂σ(E). ∎

(So T itself satisfies the tests on R∖{t}; T̃ is needed for the smoothness in 2.8–2.10 and 3.2.)

**2.6 The grid.** By 2.2 and Lemma 2.4, 𝒩 := ‖T̃‖_{L²(σ)→L²(w)} < ∞. We show 𝒩 ≤ C(𝒯₁+A₂^{1/2}); with Lemma 2.4 this proves S3. Fix continuous f, g with compact support, ‖f‖_{L²(σ)} = ‖g‖_{L²(w)} = 1, |⟨T̃f,g⟩_w| ≥ 𝒩/2. 
Let −M₀ < J₀ be integers and ω = (ω_i)_{−M₀<i≤J₀} independent and uniform in {0,1}ⁿ. For −M₀ ≤ j ≤ J₀ let 𝒟_j be the set of the cubes 2^{−j}([0,1)ⁿ+k)+x_j, k ∈ ℤⁿ, x_j := Σ_{i>j}2^{−i}ω_i ("level j"). Every cube of 𝒟_j is a union of 2ⁿ cubes of 𝒟_{j+1}; 𝒟_{J₀} does not depend on ω. For P ⊇ S in 𝒟 = ⋃𝒟_j, d(S,P) is the difference of the levels.

*Exponents.* γ′ := 1/(4(n+N+1)), γ := γ′/(N+4). A cube J of level j is **good** if for all its ancestors R of level i, −M₀ ≤ i ≤ j−r: dist_∞(J,R^c) ≥ 2^{−γ(j−i)}ℓ(R). The integer r is chosen below, large enough that 2^{(1−γ)r} ≥ 2√n.

The set J (with index k) and its descendants depend only on ω_i, i > j; the position of J in its ancestors depends only on ω_i, i ≤ j, and it is uniformly distributed among the 2^{(j−i)n} possible positions. So P(J bad | ω_i, i>j) ≤ Σ_{m≥r}2n(2^{−γm}+2^{−m}) ≤ C2^{−γr}/γ =: ε_r.

**2.7 Nodes.** Fix ω with supp f ∪ supp g in one cube S⁰ of 𝒟_{−M₀}. For Q ∈ 𝒟, Q ⊆ S⁰, put Q′ := Q∖{t ∈ At: s_t > ℓ(Q)}. By (2.2) at most one point is removed. If t ∈ Q ∈ 𝒟_j (j < J₀), t ∈ At and s_t = ℓ(Q), then {t} is called a point node of level j+1 (there is at most one such t in Q, and then Q′ = Q). *Nodes* are the sets Q′ and the point nodes. The children of a node Q′, Q ∈ 𝒟_j, j < J₀, are the nodes R′ (R ∈ 𝒟_{j+1}, R ⊂ Q) and, if it exists, the point node {t}, t ∈ Q, s_t = ℓ(Q). They form a partition of Q′: if t ∈ Q was removed from Q′, it is removed from R′ ∋ t too, and by (2.2) nothing else is removed. We write σ(Q), w(Q), f_Q for σ(Q′), w(Q′) and the average over Q′, when Q is regarded as a node. The nodes satisfy the full A₂ condition:

(2.6) σ(Q′)w(Q′) ≤ A₃ℓ(Q)^{2n}, A₃ := C_nA₂.

*Proof.* The part of Q′×Q′ off the diagonal is estimated by 2.1(ii). The rest is Σ_{t∈At∩Q′}σ_tw_t. Let t₁ be a point of At∩Q′ with the largest σ_t. Then Σ_{t≠t₁}σ_tw_t ≤ σ_{t₁}w(Q′∖{t₁}) ≤ C_nA₂ℓ(Q)^{2n} by 2.1(ii), and σ_{t₁}w_{t₁} = K_aA₂ℓ_{t₁}^{2n} ≤ K_aA₂(2s_{t₁})^{2n} ≤ 4ⁿK_aA₂ℓ(Q)^{2n}. ∎

By Lemma 2.5 the tests for T̃ and T̃* hold on all nodes, with 𝒯₁ (Q′ = Q∖{t} with s_t > ℓ(Q), or Q′ = Q, or a point).

**2.8 Reduction.** For a node P with children let Δ_Pf := Σ_{S child of P}(f_S−f_P)1_S with averages with respect to σ (terms with σ(S) = 0 are omitted); Δ^w_P is the same with w. These functions are orthogonal for different P. Let E_j be the conditional expectation (σ) on S⁰′ with respect to the partition by the nodes Q′ of level j and the point nodes of level ≤ j; E := E_{J₀}. So d_j := E_j−E_{j−1} = Σ_{level(P)=j−1}Δ_P, Ef = f_{S⁰}1+Σ_PΔ_Pf.
*Choice of J₀, M₀, ω.* f is uniformly continuous with compact support, the sets of the partition for E have diameter ≤ √n2^{−J₀}; so J₀ can be chosen with ‖f1_{S⁰′}−Ef‖ ≤ 1/64, ‖g1_{S⁰′}−Eg‖ ≤ 1/64 for all M₀ and all ω. The probability that the supports are not in one cube of 𝒟_{−M₀} is < 1/4 for large M₀. For P of level j with a given index k, Δ_Pf depends only on P and its children, hence on ω_i, i > j (the numbers s_t do not depend on ω), and P(P bad | ω_i, i > j) ≤ ε_r by 2.6; so 𝔼Σ_{P bad}‖Δ_Pf‖² ≤ ε_r‖f‖² (sum over the nodes in all cubes of 𝒟_{−M₀}). So there is ω with S⁰ as above and ‖f_bad‖² ≤ 4ε_r, ‖g_bad‖² ≤ 4ε_r, where f_bad := Σ_{P bad}Δ_Pf. Let a := Ef−f_bad, b := Eg−g_bad; ‖a‖, ‖b‖ ≤ 1. If S⁰∖S⁰′ = {t}, then the parts f(t)1_{{t}}, g(t)1_{{t}} contribute at most 3𝒯₁ to |⟨T̃f,g⟩| (test on {t}). Choosing r = r(n,N) with ε_r ≤ 2^{−14} we get
𝒩/2 ≤ |⟨T̃f,g⟩| ≤ 3𝒯₁+|⟨T̃a,b⟩|+𝒩(2/64+4ε_r^{1/2}) ≤ 3𝒯₁+|⟨T̃a,b⟩|+𝒩/4, so 𝒩 ≤ 12𝒯₁+4|⟨T̃a,b⟩|.
Put a₀ := a−a_{S⁰}1_{S⁰′}, b₀ := b−b_{S⁰}1_{S⁰′}. By the tests on S⁰′: |⟨T̃a,b⟩−⟨T̃a₀,b₀⟩| ≤ |b_{S⁰}|‖a‖‖T̃*1_{S⁰′}‖+|a_{S⁰}|‖b₀‖‖T̃1_{S⁰′}‖ ≤ 2𝒯₁. Finally
⟨T̃a₀,b₀⟩ = Σ_{J good}⟨T̃E_{j(J)+1}a₀,Δ^w_Jb₀⟩+Σ_{P good}⟨Δ_Pa₀,T̃*E^w_{j(P)}b₀⟩
(pairs with ℓ(P) ≥ ℓ(J), and with ℓ(P) < ℓ(J); j(·) = level). By symmetry (T̃*, w, σ) it is enough to prove

**Proposition 2.8.** Let ‖a‖_{L²(σ)} ≤ 1, a = E_{J₀}a on S⁰′, a_{S⁰} = 0. Then Σ_{J good}‖Δ^w_JT̃(E_{j(J)+1}a)‖²_{L²(w)} ≤ C(𝒯₁²+A₃), and the same with E_{j(J)} instead of E_{j(J)+1}.

**2.9 Far part (L7).** Let J be good of level j. For k ≤ j let P_k(J) ∈ 𝒟_k be the cube of level k that contains J. We have E_{j+1}a = Σ_{k≤j+1}d_ka, and d_ka is constant on the nodes of level k and 0 on the point nodes of level < k.

**Lemma 2.9.** Let k be a level, D = 2^{−k}, and let I run through the cubes of 𝒟_k in S⁰. Then for φ ∈ L²(σ), φ ≥ 0,
Σ_Iw(I)(∫_{S⁰′∖I}D(D+|y−c_I|)^{−n−1}φ(y)dσ(y))² ≤ CA₂‖φ‖².

*Proof.* Let b_I ≥ 0, Σb_I² ≤ 1. For s = 0,1,2,… let Y_s(I) := {y ∉ I: 2^{s−1}D ≤ |y−c_I| < 2^sD}; they cover I^c. Let G run through the cubes with side 2^sD of a partition of ℝⁿ, G* := 5√n G (same centre; so I ∪ Y_s(I) ⊂ G* if c_I ∈ G). By Cauchy–Schwarz and 2.1(ii)
Σ_{I: c_I∈G}b_Iw(I)^{1/2}∫_{Y_s(I)}φdσ = ∫∫Σ_I1_{I′}(x)1_{Y_s(I)}(y)b_Iw(I)^{−1/2}φ(y)dw(x)dσ(y)
≤ ((w×σ){x≠y ∈ G*})^{1/2}(Σ_{I: c_I∈G}b_I²∫_{G*}φ²dσ)^{1/2} ≤ CA₂^{1/2}(2^sD)ⁿ(Σ_{I: c_I∈G}b_I²)^{1/2}(∫_{G*}φ²dσ)^{1/2}.
Sum over G (bounded overlap of the G*), multiply by sup_{Y_s(I)}D(D+|y−c_I|)^{−n−1} ≤ C2^{−s}(2^sD)^{−n} and sum over s. ∎

*Basic estimate.* Let h ∈ Δ_J^wL²(w), ‖h‖ = 1. So h lives on J′ and ∫hdw = 0. Let y ∈ S⁰′∖J have |x−y| ≥ 2√nℓ(J) for all x ∈ J. If x ∈ J′∩At then s_x ≤ ℓ(J), so |x−y| ≥ 2√n s_x and k̃(x,y) = k^♭(x,y) by (2.4). Hence, with (2.4) for j = 1,

(2.7) |∫k̃(x,y)h̄(x)dw(x)| = |∫(k^♭(x,y)−k^♭(c_J,y))h̄(x)dw(x)| ≤ Cw(J)^{1/2}ℓ(J)·max_{x∈J}|x−y|^{−n−1}.

*Far part for k ≤ j−r.* Put m := j−k ≥ r, I := P_k(J), φ := 1_{S⁰′∖I′}|d_ka|. A point y ∈ I∖I′ is an atom t with s_t > 2^{−k}. If s_t > 2·2^{−k}, then {t} is a point node of level < k (or t ∉ S⁰′) and d_ka(t) = 0; if s_t = 2·2^{−k}, then S_t := P_{k−1}(J) has side s_t and contains t and J, so k̃(x,t) = 0 for x ∈ J by (2.3). So only y ∉ I contribute to Δ_J^wT̃(1_{I′^c}d_ka). For these y goodness gives |x−y| ≥ 2^{−γm}D = 2^{(1−γ)m}ℓ(J) ≥ 2√nℓ(J) for x ∈ J, D := 2^{−k}, hence D+|y−c_I| ≤ C2^{γm}|x−y|, and by (2.7)
‖Δ_J^wT̃(1_{I′^c}d_ka)‖ ≤ Cw(J)^{1/2}2^{−m+γ(n+1)m}∫_{S⁰′∖I}D(D+|y−c_I|)^{−n−1}|d_ka|dσ.
Since γ(n+1) ≤ 1/2, Σ_{J⊂I}w(J) ≤ w(I) (sum over J of level j), Lemma 2.9 gives

(2.8) Σ_{J good, level j}‖Δ_J^wT̃(1_{P_k(J)′^c}d_ka)‖² ≤ CA₂2^{−(j−k)}‖d_ka‖², k ≤ j−r.

By Minkowski's inequality in m = j−k and Σ_k‖d_ka‖² ≤ 1: (Σ_{J good}‖Σ_{k≤j(J)−r}Δ_J^wT̃(1_{P_k(J)′^c}d_ka)‖²)^{1/2} ≤ CA₂^{1/2}Σ_{m≥r}2^{−m/2}. This is L7.

**2.10 The scales j−r < k ≤ j+1.** Let J have level j (goodness is not needed), k as indicated, k₀ := min(k,j), I := P_{k₀}(J), D := 2^{−k₀}, so ℓ(J) ≤ D ≤ 2^rℓ(J). Let E run through the nodes of level k (point nodes included), d_ka = Σ_Eδ_E1_E. Call E near J if dist_∞(E,J) < 2√nℓ(J). The number of these E is ≤ C_n (the cubes of level k have side ≥ ℓ(J)/2; two point nodes {t}, {t′} of level k have s_t = s_{t′} = 2·2^{−k} ≥ ℓ(J), so |t−t′| ≥ 4√nℓ(J) by (2.2)). By Lemma 2.5
Σ_{J, level j}‖Δ_J^wT̃(Σ_{E near J}δ_E1_E)‖² ≤ C_nΣ_EΣ_J|δ_E|²‖1_{J′}T̃1_E‖² ≤ C_n𝒯₁²Σ_E|δ_E|²σ(E) = C_n𝒯₁²‖d_ka‖².
If y lies in an E that is not near J and d_ka(y) ≠ 0, then |x−y| ≥ 2√nℓ(J) for x ∈ J, and either y ∉ I, or k ≤ j, y = t ∈ I∖I′ and {t} is a point node of level k; in the second case k̃(·,t) = 0 on J as in 2.9. For y ∉ I we have D+|y−c_I| ≤ C2^r|x−y|, so (2.7) and Lemma 2.9 (level k₀) give for this part the bound C_rA₂‖d_ka‖² for the sum over J of level j. Now put k = j+1−s, 0 ≤ s ≤ r; summing over j for fixed s and then over the r+1 values of s we see that all these scales together contribute at most C_r(𝒯₁²+A₂) to Proposition 2.8. (The version with E_{j(J)} only omits s = 0.)

**2.11 What remains (main part).** On the node P_k(J)′ the function d_ka is the constant δ_{P_k(J)}, δ_S := a_S−a_Ŝ, Ŝ = parent of S. (Convention: if σ(S) = 0 put a_S := a_Ŝ, δ_S = 0; note that then T̃1_{S′} = 0. Put δ_{S⁰} := a_{S⁰} = 0.) So Proposition 2.8 follows from 2.9, 2.10 and

(MP) Σ_{J good, j(J)≥r−M₀}‖Σ_{k=−M₀}^{j(J)−r}δ_{P_k(J)}Δ_J^wT̃1_{P_k(J)′}‖²_{L²(w)} ≤ C(𝒯₁²+A₃)‖a‖²_{L²(σ)}.

Let 𝒮 be the finite tree of all cube nodes Q′ (Q ∈ 𝒟, Q ⊆ S⁰). As *leaves* ℓ take the pairs (J,h), J good, j(J) ≥ r−M₀, h ∈ H_J, an orthonormal basis of Δ_J^wL²(w) (at most 2ⁿ elements); Q(ℓ) := P_{j(J)−r}(J), y^S_ℓ := ⟨T̃1_{S′},h⟩_w for S ⊇ Q(ℓ). Then (MP) says Σ_ℓ|Σ_{S⊇Q(ℓ)}δ_Sy^S_ℓ|² ≤ C(𝒯₁²+A₃)‖a‖². This is proved in Section 3 as Theorem M.

## 3. Theorem M (the core; L1–L5, L8, L9)

**3.1 Fixed data.** 𝒮 is the finite tree of 2.11; nodes are denoted by their cubes S, and σ(S), w(S), f_S refer to the node sets S′ (nested or disjoint like the cubes). K̂ is the parent of K, P[K] (K ⊊ P) the child of P that contains K, d(K,P) ≥ 1 the difference of the levels, m(P) := σ(P)ℓ(P)^{−n}. By (2.6)
(A₃) σ(S)w(S) ≤ A₃ℓ(S)^{2n}.
Pol := complex polynomials of degree ≤ N on ℝⁿ; D+1 := dim Pol. Put N₁ := N+3/4, B := N+1/2, N₂ := N+2, ε := 1/4. Fixed polynomials q_P^K ∈ Pol (K ⊊ P in 𝒮) and numbers θ(K) ∈ (0,1] are given with
(Q1) sup_K|D^βq_P^K| ≤ C_q2^{εd(K,P)}m(P)ℓ(P)^{−|β|}, |β| ≤ N;
(Q2) θ(K)sup_K|q_P^K−q_P^{K̂}| ≤ C_q2^{−N₁d(K,P)}m(P) if K̂ ⊊ P.

*Order of the monomials:* β⁰ = 0 ≺ β¹ ≺ … ≺ β^D are the multi-indices |β| ≤ N, ordered so that |β| < |β′| implies β ≺ β′.

**3.2 Systems.** A *subtree* 𝒮₀ with top T is a set of nodes contained in T that contains T and with S all nodes between S and T. A system of class 𝒞_i (0 ≤ i ≤ D) with constants (τ, C_v, C_r) on 𝒮₀ consists of a finite set L of leaves; each ℓ ∈ L has a node Q(ℓ) ∈ 𝒮₀ (we write ℓ ⊂ S for Q(ℓ) ⊆ S), a mass r_ℓ > 0, numbers y^S_ℓ (S ∈ 𝒮₀, S ⊇ Q(ℓ)), X^r_ℓ(P) (P ∈ 𝒮₀, P ⊋ Q(ℓ)) and a linear functional v_ℓ on Pol, such that
(T) Σ_{ℓ⊂S}r_ℓ|y^S_ℓ|² ≤ τ²σ(S), S ∈ 𝒮₀;
(I) X_ℓ(P) := y^P_ℓ−y^{P[Q(ℓ)]}_ℓ = v_ℓ(q_P^{Q(ℓ)})+X^r_ℓ(P), P ⊋ Q(ℓ);
(V) Σ_{ℓ⊂K}r_ℓ|v_ℓ(q)|² ≤ C_v²θ(K)²w(K)sup_K|q|², K ∈ 𝒮₀, q ∈ Pol;
(K) v_ℓ(x^β) = 0 for the D−i+1 smallest β (so for i = D: v_ℓ(1) = 0; for i = 0: v_ℓ = 0);
(R) Σ_{ℓ: Q(ℓ)=K}r_ℓ|X^r_ℓ(P)|² ≤ C_r²2^{−2N₁d(K,P)}m(P)²w(K), K ⊊ P in 𝒮₀.
Its operator is Vf(ℓ) := Σ_{S∈𝒮₀, S⊇Q(ℓ)}δ_Sy^S_ℓ, f ∈ L²(T,σ), δ_S := f_S−f_Ŝ (S ≠ T), δ_T := f_T.

*Convention.* If σ(S) = 0 put f_S := f_Ŝ, 1_S/σ(S) := 0; by (T) then y^S_ℓ = 0 for ℓ ⊂ S, so δ_Sy^S_ℓ = 0 in any case. If σ(T) = 0 all is 0. By (I), y^S_ℓ = y^{Q(ℓ)}_ℓ+Σ_{S⊇P⊋Q(ℓ)}X_ℓ(P), and (summation by parts)

(3.1) Vf(ℓ) = f_{Q(ℓ)}y^{Q(ℓ)}_ℓ+Σ_{P⊋Q(ℓ)}f_PX_ℓ(P).

**Theorem M.** For a system of class 𝒞_D: Σ_ℓr_ℓ|Vf(ℓ)|² ≤ C(τ²+A₃)‖f‖²_{L²(T,σ)}, where C depends only on n, N, C_q, C_v, C_r.

*Two standard facts, for any measure ν on a finite tree of (nested or disjoint) sets.*
(F1) Σ_{S≠T}|f_S−f_Ŝ|²ν(S)+|f_T|²ν(T) ≤ ‖f‖²_{L²(ν)}. More precisely, with D_Pf := E(f|children of P and the rest of P)−f_P on P, the D_Pf are orthogonal and Σ_{Ŝ=P}|f_S−f_P|²ν(S) ≤ ‖D_Pf‖².
(F2) (Carleson) If c_S ≥ 0 and Σ_{S₁⊆S}c_{S₁} ≤ C₀ν(S) for all S with c_S ≠ 0, then Σ_Sc_S|f_S|² ≤ 4C₀‖f‖²_{L²(ν)}. (Σ_Sc_S|f_S|² = ∫₀^∞2λΣ_{|f_S|>λ}c_Sdλ; take the maximal S among those with c_S ≠ 0, |f_S| > λ, and use Doob's inequality for the maximal function.)

**3.3 The operator of (MP) is a system of class 𝒞_D with τ = 𝒯₁ (L8).** We use for q ∈ Pol and cubes K (Markov's inequality, by scaling)

(3.2) sup_K|D^βq| ≤ Cℓ(K)^{−|β|}sup_K|q|.

*The polynomials.* Let R be a child cube of P. For x in the interior of R put F_{P,R}(x) := ∫_{P′∖R}k^♭(x,y)dσ(y). By (2.4)

(3.3) |D^βF_{P,R}(x)| ≤ Cσ(P)dist_∞(x,R^c)^{−n−|β|}, |β| ≤ N+1.

K ⊊ P is called *interior for P* if dist_∞(K,P[K]^c) ≥ ¼2^{−γ′d(K,P)}ℓ(P) (γ′ from 2.6, γ′(n+N+1) = ¼). With K every smaller node is interior for P. Let q_P^K be the Taylor polynomial of degree N of F_{P,P[K]} at c_K if K is interior for P, and q_P^K := 0 if not. Let θ(K) be the minimum of 1 and of all 2^{−N₂d(K,P)}, P ⊋ K̂, such that K is interior for P and K̂ is not.

*(Q1).* Let K be interior for P, d = d(K,P), Δ := dist_∞(K,P[K]^c) ≥ ¼2^{−γ′d}ℓ(P) ≥ ¼ℓ(K). By (3.3), for x ∈ K, |D^βq_P^K(x)| ≤ CΣ_{β′}σ(P)Δ^{−n−|β|−|β′|}ℓ(K)^{|β′|} ≤ Cσ(P)Δ^{−n−|β|} ≤ C2^{(n+N)γ′d}m(P)ℓ(P)^{−|β|}, and (n+N)γ′ < ε.
*(Q2).* (a) If K̂ is interior for P, then so is K, and both polynomials belong to F = F_{P,P[K]}. By (3.3) both differ from F on K by at most Cℓ(K̂)^{N+1}sup_{K̂}|D^{N+1}F| ≤ C2^{−(N+1)(d−1)}2^{γ′(n+N+1)(d−1)}m(P) ≤ C2^{−N₁d}m(P). (b) If K is interior and K̂ is not, then θ(K) ≤ 2^{−N₂d} and by (Q1) the left side is ≤ C2^{−(N₂−ε)d}m(P), N₂−ε > N₁. (c) If both are not interior, the left side is 0.

*The system.* 𝒮₀ = 𝒮, L, Q(ℓ), y^S_ℓ as in 2.11, r_ℓ := 1, v_ℓ(q) := ∫qh̄dw for ℓ = (J,h). (K) holds since ∫hdw = 0. (T): the h are orthonormal in L²(w) and live in J′ ⊂ S′ for ℓ ⊂ S, so Σ_{ℓ⊂S}|y^S_ℓ|² ≤ ‖T̃1_{S′}‖²_{L²(w)} ≤ 𝒯₁²σ(S).

*An inequality for good J.* Let ℓ = (J,h), Q(ℓ) ⊆ Q ⊊ P, R := P[Q], d := d(Q,P), and let Q be not interior for P. J is good and d(J,R) ≥ r, so
2^{−γ(d(J,P)−1)}ℓ(P)/2 ≤ dist_∞(J,R^c) ≤ dist_∞(Q,R^c)+ℓ(Q) ≤ (¼2^{−γ′d}+2^{−d})ℓ(P) ≤ (5/4)2^{−γ′d}ℓ(P); therefore

(3.4) γ(d(J,P)−1) ≥ γ′d(Q,P)−2.

*(V).* As the h are orthonormal, Σ_{ℓ⊂K}|v_ℓ(q)|² ≤ ∫_{K′}|q|²dw ≤ w(K)sup_K|q|². Let θ(K) = 2^{−N₂d} < 1, d = d(K,P), K̂ not interior for P. For (J,h) ⊂ K, (3.4) with Q = K̂ and γ′/γ = N+4 gives d(J,P) ≥ 1+(N+4)(d−1)−2/γ, so d(J,K) = d(J,P)−d ≥ N₂d−C. On J, |q−q(c_J)| ≤ Cℓ(J)ℓ(K)^{−1}sup_K|q| by (3.2), so Σ_{h∈H_J}|v_{(J,h)}(q)|² = Σ_h|∫(q−q(c_J))h̄dw|² ≤ Cw(J)2^{−2d(J,K)}sup_K|q|². Summation over the J of a fixed level and then over the levels d(J,K) ≥ N₂d−C gives (V).

*(I), (R).* Let ℓ = (J,h), P ⊋ Q := Q(ℓ), R := P[Q]. Then X_ℓ(P) = ∫T̃1_{P′∖R′}h̄dw. Let x ∈ J′, y ∈ P′∖R′. If y ∈ R, then y = t ∈ At, s_t = ℓ(P), t and x are in P, so k̃(x,t) = 0 by (2.3). If y ∉ R, then |x−y| ≥ dist_∞(J,R^c) ≥ 2^{(1−γ)d(J,R)}ℓ(J) ≥ 2√nℓ(J) and k̃(x,y) = k^♭(x,y) as in 2.9. So X_ℓ(P) = ∫F_{P,R}h̄dw. Define X^r_ℓ(P) by (I), i.e. X^r_ℓ(P) = ∫(F_{P,R}−q_P^Q)h̄dw. If Q is interior for P then |X^r_ℓ(P)| ≤ w(J)^{1/2}sup_Q|F_{P,R}−q_P^Q| ≤ Cw(J)^{1/2}2^{−N₁d(Q,P)}m(P) as in (Q2)(a). If not, then q_P^Q = 0 and (3.4) with d(J,P) = d(Q,P)+r gives d(Q,P) ≤ (γr+2)/(γ′−γ) ≤ C_r, so |X^r_ℓ(P)| ≤ w(J)^{1/2}sup_J|F_{P,R}| ≤ C_rw(J)^{1/2}m(P) ≤ C_r′2^{−N₁d(Q,P)}w(J)^{1/2}m(P). Sum over the pairs (J,h) with Q(ℓ) = K: Σw(J) ≤ 2ⁿw(K). ∎

**3.4 Base case: class 𝒞_0 (L9).** Now v_ℓ = 0, X_ℓ(P) = X^r_ℓ(P). *Claim:* Σ_ℓr_ℓ|Vf(ℓ)|² ≤ C(τ²+C_r²A₃)‖f‖².

*Heavy nodes.* S ∈ 𝒮₀ is heavy if m(S) ≥ 2^{−Bd(S,P)}m(P) for all P ∈ 𝒮₀, P ⊋ S; otherwise light. T is heavy. Let H(S) be the smallest heavy node containing S, j(S) := d(S,H(S)) (so j(S) = 0 iff S is heavy). *Then*

(3.5) m(S) ≤ 2^{−Bj(S)}m(H(S)), and σ(S)w(S) ≤ 2^{−(B−n)j(S)}A₃ℓ(S)^{2n} for all S ∈ 𝒮₀.

Let S be light, and let P₁ ⊋ S maximize 2^{−Bd(S,P)}m(P) over P ⊋ S. Then m(S) < 2^{−Bd(S,P₁)}m(P₁), and P₁ is heavy (for P ⊋ P₁ maximality gives m(P₁) ≥ 2^{−Bd(P₁,P)}m(P)), so P₁ ⊇ H := H(S). H is heavy, so m(P₁) ≤ 2^{Bd(H,P₁)}m(H), and m(S) < 2^{−B(d(S,P₁)−d(H,P₁))}m(H) = 2^{−Bj(S)}m(H). Then σ(S)w(S) = m(S)ℓ(S)ⁿw(S) ≤ 2^{−Bj(S)}ℓ(S)ⁿm(H)w(H) ≤ 2^{−Bj(S)}ℓ(S)ⁿA₃ℓ(H)ⁿ = 2^{−(B−n)j(S)}A₃ℓ(S)^{2n}. 

From (R) and (3.5), for i ≥ 1, P ∈ 𝒮₀ (sum over the K at distance i below P):

(3.6) Σ_{ℓ: d(Q(ℓ),P)=i}r_ℓ|X_ℓ(P)|² ≤ C_r²2^{−2N₁i}m(P)²w(P) ≤ C_r²A₃2^{−2N₁i}2^{−j(P)/2}σ(P) (B−n ≥ 1/2).

*Step 1 (light nodes).* Put V^ℋf(ℓ) := f_{H(Q(ℓ))}y^{Q(ℓ)}_ℓ+Σ_{P⊋Q(ℓ)}f_{H(P)}X_ℓ(P). By (3.1), (V−V^ℋ)f(ℓ) = (a)+(b),
(a) := Σ_{P⊋Q(ℓ)}(f_P−f_{H(P)})X_ℓ(P), (b) := (f_{Q(ℓ)}−f_{H(Q(ℓ))})y^{Q(ℓ)}_ℓ.
(a): Minkowski in i = d(Q(ℓ),P) and (3.6) give the bound CC_rA₃^{1/2}(Σ_P|f_P−f_{H(P)}|²2^{−j(P)/2}σ(P))^{1/2} for the ℓ²(r)-norm. Here |f_P−f_{H(P)}|² ≤ j(P)Σ_{P⊆S⊊H(P)}|δ_S|², all these S are light with H(S) = H(P), and for fixed S and j the nodes P ⊆ S with H(P) = H(S), j(P) = j are disjoint. So the sum over P is ≤ Σ_S|δ_S|²σ(S)Σ_jj2^{−j/2} ≤ C‖f‖² by (F1).
(b): Only light Q(ℓ) matter. For light Q let c_Q := Σ_{Q(ℓ)=Q}r_ℓ|y^Q_ℓ|². Fix a heavy H and a light S with H(S) = H. For ℓ ⊂ S with H(Q(ℓ)) = H all P with Q(ℓ) ⊊ P ⊆ S have H(P) = H and y^{Q(ℓ)}_ℓ = y^S_ℓ−Σ_{Q(ℓ)⊊P⊆S}X_ℓ(P). By (T), Minkowski in i and (3.6)
Σ_{Q⊆S, H(Q)=H}c_Q ≤ 2τ²σ(S)+2(Σ_i(Σ_{P⊆S,H(P)=H}C_r²A₃2^{−2N₁i}2^{−j(P)/2}σ(P))^{1/2})² ≤ C(τ²+C_r²A₃)σ(S).
Let f^H := Σ_{P: H(P)=H}D_Pf with D_P from (F1); these functions are orthogonal for different H. If Q is light, σ(Q) > 0 and H(Q) = H, then the average of D_Pf over Q is δ_{P[Q]} for P ⊋ Q and 0 for the other P; the P ⊋ Q with H(P) = H are those with Q ⊊ P ⊆ H, so ⟨f^H⟩_Q = Σ_{Q⊆S⊊H}δ_S = f_Q−f_H. By (F2), Σ_{Q light}c_Q|f_Q−f_{H(Q)}|² ≤ C(τ²+C_r²A₃)Σ_H‖f^H‖² ≤ C(τ²+C_r²A₃)‖f‖². This bounds (b).

*Step 2 (heavy nodes).* Let H₀ = H(Q(ℓ)) ⊊ H₁ ⊊ … ⊊ H_m = T be the heavy nodes containing Q(ℓ). We have H(P) = H_k (k ≥ 1) iff H_{k−1} ⊊ P ⊆ H_k, and H(P) = H₀ for Q(ℓ) ⊊ P ⊆ H₀. So Σ_{P⊋Q(ℓ),H(P)=H_k}X_ℓ(P) is y^{H_k}_ℓ−y^{H_{k−1}}_ℓ for k ≥ 1 and y^{H₀}_ℓ−y^{Q(ℓ)}_ℓ for k = 0, hence V^ℋf(ℓ) = f_{H₀}y^{H₀}_ℓ+Σ_{k≥1}f_{H_k}(y^{H_k}_ℓ−y^{H_{k−1}}_ℓ) = f_Ty^T_ℓ+Σ_{k<m}(f_{H_k}−f_{H_{k+1}})y^{H_k}_ℓ. Insert y^{H_k}_ℓ = y^T_ℓ−Σ_{P⊋H_k}X_ℓ(P):

(3.7) V^ℋf(ℓ) = f_{H(Q(ℓ))}y^T_ℓ−Σ_{k<m}(f_{H_k}−f_{H_{k+1}})Σ_{P⊋H_k}X_ℓ(P).

For a heavy H and i ≥ 0 we have

(3.8) Σ_{ℓ⊂H, d(Q(ℓ),H)=i}r_ℓ|Σ_{P⊋H}X_ℓ(P)|² ≤ CC_r²A₃2^{−2N₁i}σ(H).

Indeed, by Minkowski's inequality, (R) with d(Q(ℓ),P) = i+d(H,P), and m(P) ≤ 2^{Bd(H,P)}m(H), the square root of the left side is at most Σ_{P⊋H}C_r2^{−N₁(i+d(H,P))}2^{Bd(H,P)}m(H)w(H)^{1/2} ≤ CC_r2^{−N₁i}(A₃σ(H))^{1/2}, because N₁−B = 1/4 > 0 and m(H)²w(H) ≤ A₃σ(H).
*Second term of (3.7):* Minkowski in i = d(Q(ℓ),H_k) and (3.8) give the bound CC_rA₃^{1/2}(Σ_{H≠T heavy}|f_H−f_{H⁺}|²σ(H))^{1/2} ≤ CC_rA₃^{1/2}‖f‖, H⁺ := the next heavy node above H, by (F1) for the tree of the heavy nodes.
*First term of (3.7):* let c_H := Σ_{H(Q(ℓ))=H}r_ℓ|y^T_ℓ|², H heavy. For heavy H₁, (T) and (3.8) give Σ_{H⊆H₁}c_H = Σ_{ℓ⊂H₁}r_ℓ|y^{H₁}_ℓ+Σ_{P⊋H₁}X_ℓ(P)|² ≤ C(τ²+C_r²A₃)σ(H₁). Now (F2) for the tree of the heavy nodes finishes the proof of the claim. ∎

**3.5 The induction step: notation.** Let 1 ≤ i ≤ D and suppose Theorem M is proved for the class 𝒞_{i−1} on all subtrees (for i = 1 this is 3.4). Let a system of class 𝒞_i on 𝒮₀ (top T) be given. Put β* := β^{D−i+1} (the smallest exponent that is not killed), g_ℓ := v_ℓ(x^{β*}). |β*| ≥ 1. The leaves with g_ℓ = 0 form a system of class 𝒞_{i−1}; so we may assume g_ℓ ≠ 0 for all ℓ. Put a_ℓ := r_ℓ|g_ℓ|², a(S) := Σ_{ℓ⊂S}a_ℓ. For every c ∈ ℝⁿ, (x−c)^{β*}−x^{β*} has degree < |β*|, so g_ℓ = v_ℓ((x−c)^{β*}), and (V) with q = (x−c_K)^{β*} gives

(3.9) a(K) ≤ C_v²θ(K)²w(K)ℓ(K)^{2|β*|}.

For P ⊋ Q(ℓ) put m_ℓ(P) := D^{β*}q_P^{Q(ℓ)}(c_{Q(ℓ)})/β*!, μ_P := m(P)ℓ(P)^{−|β*|}, ṽ_ℓ(q) := v_ℓ(q)−g_ℓD^{β*}q(c_{Q(ℓ)})/β*!. So v_ℓ(q_P^{Q(ℓ)}) = g_ℓm_ℓ(P)+ṽ_ℓ(q_P^{Q(ℓ)}), and by (Q1)

(3.10) |m_ℓ(P)| ≤ C_q2^{d(Q(ℓ),P)/4}μ_P.

*ṽ_ℓ satisfies (V) (with CC_v) and kills one more monomial:* for β ≺ β*, D^{β*}x^β = 0, and ṽ_ℓ(x^{β*}) = g_ℓ−g_ℓ = 0. By (3.2) and (3.9), Σ_{ℓ⊂K}r_ℓ|g_ℓ|²|D^{β*}q(c_{Q(ℓ)})|² ≤ Cℓ(K)^{−2|β*|}sup_K|q|²a(K) ≤ CC_v²θ(K)²w(K)sup_K|q|².

**3.6 Lemma (moving up).** For K ⊊ P in 𝒮₀, with C_r⁺ := C(C_vC_q+C_r):
Σ_{ℓ⊂K}r_ℓ|v_ℓ(q_P^{Q(ℓ)}−q_P^K)+X^r_ℓ(P)|² ≤ (C_r⁺)²2^{−2N₁d(K,P)}m(P)²w(K).

*Proof.* By (R) Σ_{ℓ⊂K}r_ℓ|X^r_ℓ(P)|² ≤ Σ_{e≥d(K,P)}C_r²2^{−2N₁e}m(P)²w(K). Next, q_P^{Q(ℓ)}−q_P^K is the sum of q_P^{K₁}−q_P^{K̂₁} over Q(ℓ) ⊆ K₁ ⊊ K. For the K₁ ⊂ K with d(K₁,P) = e > d(K,P), (V) and (Q2) give Σ_{K₁}Σ_{ℓ⊂K₁}r_ℓ|v_ℓ(q_P^{K₁}−q_P^{K̂₁})|² ≤ Σ_{K₁}C_v²w(K₁)(θ(K₁)sup_{K₁}|q_P^{K₁}−q_P^{K̂₁}|)² ≤ C_v²C_q²2^{−2N₁e}m(P)²w(K). Minkowski's inequality in e. ∎

**3.7 Lemma (L1).** Let ã(P) := Σ_{ℓ⊂P}2^{d(Q(ℓ),P)/2}a_ℓ and ρ_P := μ_P(ã(P)/σ(P))^{1/2} (:= 0 if σ(P) = 0). Then Σ_{P⊆S}ρ_Pa(P) ≤ c₁a(S) for all S ∈ 𝒮₀, c₁ := CC_vA₃^{1/2}. In particular ρ_S ≤ c₁ if a(S) > 0.

*Proof.* Let M(P) := Σ_{ℓ⊂P}2^{d(Q(ℓ),P)}a_ℓ. By (3.9) the leaves with d(Q(ℓ),P) = e have together a-mass ≤ C_v²w(P)(2^{−e}ℓ(P))^{2|β*|}, and |β*| ≥ 1, so M(P) ≤ 2C_v²w(P)ℓ(P)^{2|β*|} and μ_P²M(P) ≤ 2C_v²m(P)²w(P) ≤ 2C_v²A₃σ(P). By Cauchy–Schwarz ã(P) ≤ (a(P)M(P))^{1/2}. Hence ρ_P² ≤ 2C_v²A₃ã(P)/M(P) ≤ 2C_v²A₃(M(P)/a(P))^{−1/2}. The function t^{−1/4} is convex, so by Jensen's inequality with the weights a_ℓ/a(P): (M(P)/a(P))^{−1/4} ≤ Σ_{ℓ⊂P}(a_ℓ/a(P))2^{−d(Q(ℓ),P)/4}. So ρ_Pa(P) ≤ (2C_v²A₃)^{1/2}Σ_{ℓ⊂P}2^{−d(Q(ℓ),P)/4}a_ℓ; sum over the P with Q(ℓ) ⊆ P ⊆ S. ∎

**3.8 Stopping (L2) and the coronas.** For T₁ ∈ 𝒮₀ with a(T₁) > 0 let ch(T₁) be the set of the maximal nodes T′ ⊊ T₁ with a(T′) > 0 and Σ_{T′⊆P⊆T₁}ρ_P > 2c₁. Then 2c₁Σ_{T′∈ch(T₁)}a(T′) ≤ Σ_{ℓ⊂T₁}a_ℓΣ_{Q(ℓ)⊆P⊆T₁}ρ_P = Σ_{P⊆T₁}ρ_Pa(P) ≤ c₁a(T₁), so Σ_{T′∈ch(T₁)}a(T′) ≤ a(T₁)/2. For S₀ ∈ 𝒮₀ (a(S₀) > 0) let 𝒯(S₀) consist of S₀, the elements of ch(S₀), of their ch, etc. Then

(3.11) Σ_{T₁∈𝒯(S₀)}a(T₁) ≤ 2a(S₀).

*The corona system of T₁.* 𝒮(T₁) := {S ∈ 𝒮₀: S ⊆ T₁, S not strictly contained in an element of ch(T₁)}, a subtree with top T₁. L(T₁) consists of the ℓ ∈ L with Q(ℓ) ∈ 𝒮(T₁)∖ch(T₁) and of one new leaf λ for each T′ ∈ ch(T₁): Q(λ) := T′, r_λ := 1, and with the averaging operation ⟪z⟫ := a(T′)^{−1/2}Σ_{ℓ⊂T′}r_ℓḡ_ℓz_ℓ,
y^S_λ := ⟪y^S⟫ (S ⊇ T′), v_λ(q) := ⟪v(q)⟫, X^r_λ(P) := ⟪v(q_P^{Q(·)}−q_P^{T′})+X^r(P)⟫.
So g_λ = v_λ(x^{β*}) = a(T′)^{1/2}, a_λ = a(T′). By Cauchy–Schwarz |⟪z⟫|² ≤ Σ_{ℓ⊂T′}r_ℓ|z_ℓ|². Hence (T), (V) hold with the same constants, (K) is clear, (I) holds because X_λ(P) = ⟪X(P)⟫ = v_λ(q_P^{T′})+X^r_λ(P), and (R) holds with C_r⁺ by 3.6. So this is a system of class 𝒞_i on 𝒮(T₁) with constants (τ,C_v,C_r⁺). For S ∈ 𝒮(T₁)

(3.12) β_S := Σ_{ℓ∈L,ℓ⊂S}r_ℓḡ_ℓy^S_ℓ = Σ_{ℓ∈L(T₁),ℓ⊂S}r_ℓḡ_ℓy^S_ℓ, a(S) = Σ_{ℓ∈L(T₁),ℓ⊂S}r_ℓ|g_ℓ|².

**Lemma 3.8.** For f ∈ L²(T₁,σ) and ℓ ∈ L(T₁) let Uf(ℓ) := |g_ℓ|Σ_{P∈𝒮(T₁),P⊋Q(ℓ)}|f|_P|m_ℓ(P)|. Then (Σ_{ℓ∈L(T₁)}r_ℓ|Uf(ℓ)|²)^{1/2} ≤ 2c₁C_q‖f‖.

*Proof.* Only P ∈ 𝒮(T₁)∖ch(T₁) with a(P) > 0 and σ(P) > 0 occur (m_ℓ(P) = 0 if σ(P) = 0). For such P ≠ T₁ the definition of ch(T₁) gives Σ_{P⊆P′⊆T₁}ρ_{P′} ≤ 2c₁, and ρ_{T₁} ≤ c₁. So for every point x ∈ T₁ and every ℓ ∈ L(T₁) the sum of ρ_P over the occurring P ∋ x, respectively P ⊋ Q(ℓ), is ≤ 2c₁. (*) Let φ_ℓ ≥ 0, Σr_ℓφ_ℓ² ≤ 1. Since distances only decrease when leaves are moved up, Σ_{ℓ∈L(T₁),ℓ⊂P}2^{d(Q(ℓ),P)/2}a_ℓ ≤ ã(P). By (3.10) and Cauchy–Schwarz (twice)
Σ_ℓr_ℓφ_ℓUf(ℓ) ≤ C_qΣ_P|f|_Pμ_PΣ_{ℓ:Q(ℓ)⊊P}r_ℓφ_ℓ|g_ℓ|2^{d(Q(ℓ),P)/4} ≤ C_qΣ_P|f|_Pμ_Pã(P)^{1/2}(Σ_{Q(ℓ)⊊P}r_ℓφ_ℓ²)^{1/2}
= C_qΣ_Pρ_P(|f|_P²σ(P))^{1/2}(Σ_{Q(ℓ)⊊P}r_ℓφ_ℓ²)^{1/2} ≤ C_q(Σ_Pρ_P∫_P|f|²dσ)^{1/2}(Σ_ℓr_ℓφ_ℓ²Σ_{P⊋Q(ℓ)}ρ_P)^{1/2} ≤ C_q·2c₁‖f‖
by (*). ∎

**3.9 The operators of the coronas.** For S ∈ 𝒮(T₁), S ⊇ Q(ℓ), ℓ ∈ L(T₁) put ỹ^S_ℓ := y^S_ℓ−g_ℓΣ_{S⊇P⊋Q(ℓ)}m_ℓ(P). *With ṽ_ℓ and X^r_ℓ this is a system of class 𝒞_{i−1} on 𝒮(T₁)* with constants (C(τ+c₁C_q), CC_v, C_r⁺): (I) holds by the definition of ṽ_ℓ; (V), (K) were shown in 3.5; (R) is unchanged; for (T) note that |g_ℓΣ_{S⊇P⊋Q(ℓ)}m_ℓ(P)| ≤ U1_S(ℓ) for ℓ ⊂ S, so Lemma 3.8 with f = 1_S gives Σ_{ℓ⊂S}r_ℓ|ỹ^S_ℓ|² ≤ 2τ²σ(S)+2(2c₁C_q)²σ(S). By the induction hypothesis the operator Ṽf(ℓ) = Σ_{S⊇Q(ℓ)}δ_Sỹ^S_ℓ of this system has norm ≤ C(τ²+A₃)^{1/2}. (From now on C depends also on C_q, C_v, C_r.) The difference to V_{T₁}f(ℓ) := Σ_{S∈𝒮(T₁),S⊇Q(ℓ)}δ_Sy^S_ℓ (δ_{T₁} := f_{T₁}) is g_ℓΣ_{P⊋Q(ℓ)}f_Pm_ℓ(P), bounded by Lemma 3.8. So

(3.13) Σ_{ℓ∈L(T₁)}r_ℓ|V_{T₁}f(ℓ)|² ≤ c₂²‖f‖²_{L²(T₁,σ)}, c₂ := C(τ²+A₃)^{1/2}.

**3.10 Lemma (L3).** For S₀ ∈ 𝒮₀ and f ∈ L²(T,σ): |Λ_{S₀}(f)| ≤ 2c₂‖f1_{S₀}‖_{L²(σ)}a(S₀)^{1/2}, where Λ_{S₀}(f) := Σ_{S∈𝒮₀,S⊊S₀}δ_Sβ_S.

*Proof.* If a(S₀) = 0 then all β_S = 0. Let a(S₀) > 0. For S ⊊ S₀ let T₁ be the smallest element of 𝒯(S₀) that strictly contains S; T₁ is the only element of 𝒯(S₀) with S ∈ 𝒮(T₁)∖{T₁}. For T₁ ∈ 𝒯(S₀) let f^{T₁} := Σ_{P∈𝒮(T₁)∖ch(T₁)}D_Pf (D_P from (F1), tree 𝒮₀). The index sets are disjoint for different T₁, so Σ_{T₁}‖f^{T₁}‖² ≤ ‖f1_{S₀}‖². The mean of f^{T₁} over T₁ is 0, over S ∈ 𝒮(T₁)∖{T₁} it is Σ_{S⊆S₁⊊T₁}δ_{S₁} = f_S−f_{T₁}. So f^{T₁} has the same δ_S as f for S ∈ 𝒮(T₁)∖{T₁} and δ_{T₁}(f^{T₁}) = 0. By (3.12), (3.13)
|Λ_{S₀}(f)| = |Σ_{T₁}Σ_{ℓ∈L(T₁)}r_ℓḡ_ℓV_{T₁}(f^{T₁})(ℓ)| ≤ Σ_{T₁}c₂‖f^{T₁}‖a(T₁)^{1/2} ≤ c₂‖f1_{S₀}‖(2a(S₀))^{1/2}. ∎

**3.11 Lemma (L4).** For φ ∈ ℓ²(L,a) let φ_S := a(S)^{−1}Σ_{ℓ⊂S}a_ℓφ_ℓ (a(S) > 0). Then |Σ_{S∈𝒮₀,a(S)>0}δ_Sβ_Sφ̄_S| ≤ (τ+4c₂)‖f‖_{L²(σ)}‖φ‖_{ℓ²(a)}.

*Proof.* Only nodes with a(S) > 0 occur. Put η_T := φ_T, η_S := φ_S−φ_Ŝ; then φ_S = Σ_{S₀⊇S}η_{S₀} and Σ_Sδ_Sβ_Sφ̄_S = Σ_{S₀}η̄_{S₀}(δ_{S₀}β_{S₀}+Λ_{S₀}(f)). By (T), |β_{S₀}|² ≤ τ²σ(S₀)a(S₀); so by Cauchy–Schwarz and (F1) (for σ and for a) Σ_{S₀}|η_{S₀}δ_{S₀}β_{S₀}| ≤ τ‖f‖‖φ‖_{ℓ²(a)}. For P ∈ 𝒮₀ let b_P := Σ_{Ŝ=P}β̄_S(1_S/σ(S)−1_P/σ(P)). Then Σ_{Ŝ=P}δ_Sβ_S = ∫f b̄_Pdσ; b_P lives on P, is constant on the children of P and on the rest of P, and has mean 0. So the b_P are orthogonal, ∫f b̄_Pdσ = ∫D_Pf b̄_Pdσ, and Λ_{S₀}(f) = ∫fψ̄_{S₀}dσ with ψ_{S₀} := Σ_{P⊆S₀}b_P. Lemma 3.10 with f = ψ_{S₀} gives Σ_{P⊆S₀}‖b_P‖² = ‖ψ_{S₀}‖² ≤ 4c₂²a(S₀) for all S₀. This is Carleson's condition with respect to the measure a, so
|Σ_{S₀}η̄_{S₀}Λ_{S₀}(f)| = |Σ_Pφ̄_P∫D_Pf b̄_Pdσ| ≤ (Σ_P‖D_Pf‖²)^{1/2}(Σ_P|φ_P|²‖b_P‖²)^{1/2} ≤ ‖f‖·4c₂‖φ‖_{ℓ²(a)} by (F2). ∎

**3.12 Change of base (L5) and end of the proof of Theorem M.** For a(S) > 0 let n_S := β_S/a(S); this is the mean over S with respect to a of z^S_ℓ := y^S_ℓ/g_ℓ. Write
Vf(ℓ) = g_ℓΣ_{S⊇Q(ℓ)}δ_Sn_S+g_ℓΣ_{S⊇Q(ℓ)}δ_S(z^S_ℓ−n_S) =: V′f(ℓ)+V″f(ℓ).
The ℓ²(r)-norm of V′f is the ℓ²(a)-norm of Σ_{S⊇Q(ℓ)}δ_Sn_S, that is the supremum over ‖φ‖_{ℓ²(a)} ≤ 1 of |Σ_Sδ_Sn_Sa(S)φ̄_S| = |Σ_Sδ_Sβ_Sφ̄_S| ≤ (τ+4c₂)‖f‖.
*V″.* Its norm is the ℓ²(a)-norm of Σ_Sδ_SZ^S, Z^S := (z^S−n_S)1_{{ℓ⊂S}}. For S₁ ∈ 𝒮₀ let the *parts* of S₁ be the sets {ℓ ⊂ S₂}, S₂ child of S₁ in 𝒮₀, a(S₂) > 0, and the single leaves ℓ with Q(ℓ) = S₁. For ψ ∈ ℓ²(a) let ψ_c be the a-mean over a part c. Every leaf is a part of Q(ℓ), so
‖ψ‖²_{ℓ²(a)} = a(T)|ψ_T|²+Σ_{S₁}Σ_{c part of S₁}a(c)|ψ_c−ψ_{S₁}|².
For ψ = Z^S: the mean over T is 0; the coefficients (S₁,c) vanish if S₁ ⊉ S and S₁ ⊄ S, and also if S₁ ⊋ S, because then S is contained in one part of S₁ and Z^S has mean 0; for S₁ ⊆ S the coefficient is z^S_c−z^S_{S₁}. Therefore, with the new leaves ℓ′ = (S₁,c), Q(ℓ′) := S₁, r_{ℓ′} := a(c), y^S_{ℓ′} := z^S_c−z^S_{S₁} (S ⊇ S₁),

(3.14) Σ_ℓr_ℓ|V″f(ℓ)|² = Σ_{ℓ′}r_{ℓ′}|Σ_{S⊇Q(ℓ′)}δ_Sy^S_{ℓ′}|².

*The new leaves form a system of class 𝒞_{i−1} on 𝒮₀ with constants (τ,C_v,C_r⁺), if we put*
v_{ℓ′}(q) := (v(q)/g)_c−(v(q)/g)_{S₁}, X^r_{ℓ′}(P) := (u^P)_c−(u^P)_{S₁}, u^P_ℓ := [v_ℓ(q_P^{Q(ℓ)}−q_P^{S₁})+X^r_ℓ(P)]/g_ℓ (ℓ ⊂ S₁ ⊊ P).
(T): Σ_{ℓ′⊂S}r_{ℓ′}|y^S_{ℓ′}|² = Σ_{ℓ⊂S}a_ℓ|z^S_ℓ−n_S|² ≤ Σ_{ℓ⊂S}r_ℓ|y^S_ℓ|² ≤ τ²σ(S). (V): in the same way Σ_{ℓ′⊂K}r_{ℓ′}|v_{ℓ′}(q)|² ≤ Σ_{ℓ⊂K}a_ℓ|v_ℓ(q)/g_ℓ|² = Σ_{ℓ⊂K}r_ℓ|v_ℓ(q)|². (K): v_{ℓ′} kills what v kills, and v_ℓ(x^{β*})/g_ℓ = 1 for all ℓ, so v_{ℓ′}(x^{β*}) = 0. (I): for ℓ ⊂ S₁ ⊊ P we have P[Q(ℓ)] = P[S₁] and X_ℓ(P)/g_ℓ = v_ℓ(q_P^{S₁})/g_ℓ+u^P_ℓ; take the means over c and S₁. (R): Σ_{ℓ′:Q(ℓ′)=S₁}r_{ℓ′}|X^r_{ℓ′}(P)|² ≤ Σ_{ℓ⊂S₁}a_ℓ|u^P_ℓ|² ≤ (C_r⁺)²2^{−2N₁d(S₁,P)}m(P)²w(S₁) by Lemma 3.6.
By the induction hypothesis (3.14) is ≤ C(τ²+A₃)‖f‖². So Theorem M holds for the class 𝒞_i. After D steps it holds for 𝒞_D. ∎

**3.13 Proof of S3.** By 3.3 and Theorem M (τ = 𝒯₁) (MP) holds, with C = C(n, C_j) (N = n, r = r(n)). So Proposition 2.8 holds, hence |⟨T̃a,b⟩| ≤ C(𝒯₁+A₃^{1/2}), 𝒩 = ‖T̃‖ ≤ C(𝒯₁+A₂^{1/2}) by 2.8, and by Lemma 2.4 ‖T‖ ≤ C(𝒯+A₂^{1/2}). **S3 is proved.** ∎

## 4. S2 (all exponents)

**4.1 Conventions.** For p = 2, S2 is S3. The statement for (T,σ,w,p) is the statement for (T*,w,σ,p′); so let p > 2. Put e := (p/2)′ = p/(p−2) ∈ (1,∞), s := (1+e)/2, δ₀ := 1−1/s, and let N be the smallest integer N ≥ n with (N+n+½)δ₀ ≥ 2n+½. N, γ, γ′, N₁, B, N₂ are as in 2.6, 3.1. Θ := 𝒜+𝒯_p(T)+𝒯*_{p′}(T) < ∞; as in 1.3 we may assume 𝒜 > 0. In this section C depends on n, p, C_j. "Quadratic inequality with constant Γ for the pairs (φ_i,ψ_i)" means ‖(Σλ_i|φ_i|²)^{1/2}‖ ≤ Γ‖(Σλ_i|ψ_i|²)^{1/2}‖ for all finitely supported λ_i ≥ 0. If L is a bounded linear operator between L^p-spaces, then the pairs (Lf_i,f_i) satisfy it with Γ = ‖L‖ (Marcinkiewicz–Zygmund: take independent complex Gaussian variables g_i and use 𝔼|Σg_iz_i|^p = c_p(Σ|z_i|²)^{p/2} for z_i := λ_i^{1/2}Lf_i(x) and for z_i := λ_i^{1/2}f_i(y)).

**4.2 Atoms.** The inequalities of 𝒜 for one cube R_η with centre t and side η → 0 give as in 2.1(i)

(4.1) w_t^{p′−1}∫_{y≠t}|y−t|^{−np′}dσ(y) ≤ 𝒜^{p′} (w_t > 0), σ_t^{p−1}∫_{x≠t}|x−t|^{−np}dw(x) ≤ 𝒜^p (σ_t > 0).

For t ∈ At define ℓ_t now by σ_t^{1/p′}w_t^{1/p} = K_a𝒜ℓ_tⁿ, K_a := (12√n)ⁿ2^{p+3}, and s_t as in 2.3. Let B_t := {0<|z−t|<12√n s_t}, B′_t := {0<|z−t|<2√n s_t}, κ := 2^{−p−3}. Then again σ(B_t) ≤ κσ_t, w(B_t) ≤ κw_t: by (4.1) σ(B_t) ≤ (12√n s_t)^{np′}𝒜^{p′}w_t^{1−p′} and σ_t = (K_a𝒜ℓ_tⁿ)^{p′}w_t^{1−p′}, so σ(B_t)/σ_t ≤ ((12√n)ⁿ/K_a)^{p′} ≤ κ; the same for w with p. So (2.2) holds. Define T̃, k^♭, k̃ as in 2.4 and the grids and nodes as in 2.6, 2.7 with these s_t.

**Lemma 4.2.** ‖T−T̃‖_{L^p(σ)→L^p(w)} ≤ C𝒜.
*Proof.* The sets E_j(t) are defined as in 2.4, and the proof there gives σ(E_j(t)) ≤ κ^{j+1}σ_t, w(E_j(t)) ≤ κ^{j+1}w_t, and with (4.1)
∫_{E_j(t)}|y−t|^{−np′}dσ ≤ Cκ^j𝒜^{p′}w_t^{1−p′}, ∫_{E_j(t)}|x−t|^{−np}dw ≤ Cκ^j𝒜^pσ_t^{1−p}.
By Hölder, (∫_{B′_t}|y−t|^{−n}|f|dσ)^p ≤ (∫_{B′_t}2^{rk_t(y)p′/p}|y−t|^{−np′}dσ)^{p/p′}∫_{B′_t}2^{−rk_t}|f|^pdσ ≤ C𝒜^pw_t^{−1}∫_{B′_t}2^{−rk_t}|f|^pdσ, since 2^{p′/p}κ < ½ and (p′−1)p/p′ = 1. Sum over t: Σ_tw_t(∫_{B′_t}|y−t|^{−n}|f|dσ)^p ≤ 2C𝒜^p‖f‖_p^p. In the same way (2^{p/p′}κ = 2^{p−1}κ < ½) Σ_tσ_t(∫_{B′_t}|x−t|^{−n}|g|dw)^{p′} ≤ C𝒜^{p′}‖g‖_{L^{p′}(w)}^{p′}. These are the two parts of T−T̃ (the second one in the dual form). ∎

**4.3 The norm of T is finite.** Let f live on a cube Q with side b (the range of k). |Tf(x)| ≤ Mσ(3Q∖{x})^{1/p′}‖f‖_p for x ∈ 3Q, Tf = 0 elsewhere. So it is enough to bound ∫_{3Q}σ(3Q∖{x})^{p−1}dw. On {σ(3Q∖{x}) ≥ σ(3Q)/2} the integrand is ≤ 2σ(3Q∖{x})^p/σ(3Q), and ∫_{3Q}σ(3Q∖{x})^pdw ≤ C𝒜^pb^{np}σ(3Q). There is at most one other point x₀, and (4.1) gives w_{x₀}σ(3Q∖{x₀})^{p−1} ≤ w_{x₀}(𝒜^{p′}(Cb)^{np′}w_{x₀}^{1−p′})^{p−1} = C𝒜^pb^{np}. Hence ‖T(f1_Q)‖_p ≤ CMbⁿ𝒜‖f1_Q‖_p; partition ℝⁿ into such Q and use the bounded overlap of the 3Q.

**4.4 Good functions (L15).** *Lemma.* Let 1 < q < ∞. For f ∈ L^q(σ) let f_bad := Σ_{P bad}Δ_Pf (nodes P in all cubes of 𝒟_{−M₀}). Then 𝔼‖f_bad‖^q_{L^q(σ)} ≤ η_q(r)^q‖f‖^q_{L^q(σ)}, where η_q(r) depends only on n, N, q and η_q(r) → 0 for r → ∞. The same for w.
*Proof.* Let q₁ := 2q if q ≥ 2 and q₁ := (2q′)′ if q < 2; then q is between 2 and q₁. For fixed ω, f_bad = Σ_jθ_jd_{j+1}f, where θ_j is 1 on the bad nodes of level j and 0 on the others. So it is a martingale transform with predictable multipliers in {0,1}, and by Burkholder's theorem ‖f_bad‖_{q₁} ≤ C_{q₁}‖f‖_{q₁} for every ω. By 2.8, 𝔼‖f_bad‖²₂ ≤ ε_r‖f‖²₂. Now apply the Riesz–Thorin theorem to the linear operator f ↦ f_bad from L^·(σ) to L^·(Ω×ℝⁿ, ℙ×σ). ∎

*Reduction.* Let 𝒩 := ‖T̃‖_{L^p(σ)→L^p(w)} < ∞ and take f, g ∈ C_c, ‖f‖_p = ‖g‖_{L^{p′}(w)} = 1, |⟨T̃f,g⟩_w| ≥ 𝒩/2. As in 2.8 choose r = r(n,p), J₀, M₀ and ω such that the supports lie in one S⁰, ‖f1_{S⁰′}−Ef‖_p, ‖g1_{S⁰′}−Eg‖_{p′} ≤ 1/64 and ‖f_bad‖_p, ‖g_bad‖_{p′} ≤ 1/32. With a := Ef−f_bad, b := Eg−g_bad (norms ≤ 2), |⟨T̃f1_{S⁰′},g1_{S⁰′}⟩−⟨T̃a,b⟩| ≤ 3𝒩(1/64+1/32) ≤ 𝒩/4. A point t of S⁰∖S⁰′ contributes at most CΘ, because ‖T̃1_{{t}}‖_{L^p(w)} ≤ C₀σ_t(∫_{x≠t}|x−t|^{−np}dw)^{1/p} ≤ C𝒜σ_t^{1/p} by (4.1), and dually. So 𝒩 ≤ CΘ+4|⟨T̃a,b⟩|, and with Lemma 4.2 S2 follows from

(4.2) |⟨T̃a,b⟩_w| ≤ CΘ‖a‖_{L^p(σ)}‖b‖_{L^{p′}(w)} for all a = Ea, b = E^wb on S⁰′ with Δ_Pa = 0, Δ^w_Pb = 0 for the bad P.

From now on ω, S⁰ and the tree of the nodes are fixed.

**4.5 Lemma (L11).** Let ν₀ be a measure, ℋ a finite family of sets of finite positive ν₀-measure, nested or disjoint, with a largest set T; S⁺ is the next larger set of ℋ. Let α > 0, α, α^{−1} ∈ L¹(T,ν₀) and ⟨α⟩_S⟨α^{−1}⟩_S ≤ A₀ for S ∈ ℋ (⟨·⟩, f_S = ν₀-means). Put α̂(S) := ∫_Sαdν₀, ‖f‖ := ‖f‖_{L²(T,αν₀)}. With constants that depend only on A₀:
(F0) M^ℋf(x) := sup_{x∈S∈ℋ}⟨|f|⟩_S satisfies ‖M^ℋf‖ ≤ 4A₀‖f‖.
(F1) Σ_{S≠T}|f_S−f_{S⁺}|²α̂(S)+|f_T|²α̂(T) ≤ C‖f‖².
(F2) If c_S ≥ 0 and Σ_{S₁⊆S}c_{S₁} ≤ C₀α̂(S) whenever c_S ≠ 0, then Σc_S|f_S|² ≤ 16A₀²C₀‖f‖².
(F3) Let ℋ be complete (the children of every non-minimal P ∈ ℋ form a partition of P), and for non-minimal P let g_P live on P, be constant on the children of P, ∫g_Pdν₀ = 0. Then ‖Σ_Pg_P‖² ≤ CΣ_P‖g_P‖².

*Proof.* Let μ := α^{−1}ν₀, ν := αν₀, g := αf, β_S := ⟨α^{−1}⟩_S, α_S := ⟨α⟩_S, g^μ_S := the μ-mean of g. Then ‖g‖_{L²(μ)} = ‖f‖_{L²(ν)}, f_S = β_Sg^μ_S, μ(S) = β_Sν₀(S), ν(S) = α_Sν₀(S).
(F0) ⟨|f|⟩_S = β_S|g|^μ_S ≤ A₀(ν₀(S)/ν(S))|g|^μ_S ≤ A₀ν(S)^{−1}∫_S(M^μg)α^{−1}dν. So M^ℋf ≤ A₀M^ν((M^μg)α^{−1}), and Doob's inequality for ν and for μ gives ‖M^ℋf‖_{L²(ν)} ≤ 2A₀‖(M^μg)α^{−1}‖_{L²(ν)} = 2A₀‖M^μg‖_{L²(μ)} ≤ 4A₀‖g‖_{L²(μ)}.
(F2) As in 3.2: Σc_S|f_S|² = ∫₀^∞2λΣ_{|f_S|>λ}c_Sdλ ≤ C₀∫₀^∞2λν(M^ℋf>λ)dλ = C₀‖M^ℋf‖²_{L²(ν)}.
(F1) With P = S⁺: f_S−f_P = β_S(g^μ_S−g^μ_P)+g^μ_P(β_S−β_P). Since β_S²ν(S) ≤ A₀μ(S), the first terms contribute ≤ A₀Σ|g^μ_S−g^μ_{S⁺}|²μ(S) ≤ A₀‖g‖²_{L²(μ)} (3.2 (F1) for μ, where completeness is not needed). The same estimate gives |f_T|²ν(T) ≤ A₀‖g‖²_{L²(μ)}. For the second terms put c_P := Σ_{S⁺=P}(β_S−β_P)²ν(S). By 3.2 (F2) for μ it is enough to show

(4.3) Σ_{P⊆S₀}c_P ≤ C(A₀)μ(S₀) for S₀ ∈ ℋ.

*Principal sets.* Λ := 16A₀. S₀ is principal; for a principal P₀ let ch(P₀) be the set of the maximal S ∈ ℋ, S ⊊ P₀, with β_S > Λβ_{P₀} or β_S < β_{P₀}/Λ; they are principal too. Let E₊ and E₋ be the unions of the two kinds. ν₀(E₊) ≤ μ(E₊)/(Λβ_{P₀}) ≤ ν₀(P₀)/Λ, so with F := P₀∖E₊, (1−1/Λ)²ν₀(P₀)² ≤ ν₀(F)² ≤ ν(F)μ(F) ≤ A₀ν₀(P₀)²μ(F)/μ(P₀), i.e. μ(F) ≥ μ(P₀)/(2A₀). And μ(E₋) ≤ β_{P₀}ν₀(E₋)/Λ ≤ μ(P₀)/(16A₀). So Σ_{S∈ch(P₀)}μ(S) ≤ (1−1/(4A₀))μ(P₀), and the sum of μ(P₀) over all principal sets is ≤ 4A₀μ(S₀).
Fix a principal P₀ and let 𝒞 be the set of all S ∈ ℋ, S ⊆ P₀, not contained in an element of ch(P₀). For P ∈ 𝒞, β_P ∈ [β_{P₀}/Λ,Λβ_{P₀}]. We bound Σ_{P∈𝒞}c_P. (i) The S ∈ ch(P₀) with β_S < β_{P₀}/Λ contribute ≤ (Λβ_{P₀})²Σν(S) ≤ Λ²β²_{P₀}ν(P₀) ≤ Λ²A₀μ(P₀). (ii) The S ∈ ch(P₀) with β_S > Λβ_{P₀} (≥ β_{S⁺}) contribute ≤ Σβ_S²ν(S) ≤ A₀Σμ(S) ≤ A₀μ(P₀). (iii) For S ∈ 𝒞, ν(S) ≤ (A₀/β_S)ν₀(S) ≤ (A₀Λ/β_{P₀})ν₀(S); so it remains to see that Σ_{S∈𝒞∖{P₀}}(β_S−β_{S⁺})²ν₀(S) ≤ 2Λβ_{P₀}μ(P₀). Let λ := Λβ_{P₀}, φ(x) := x² for 0 ≤ x ≤ λ, φ(x) := 2λx−λ² for x > λ. φ is convex, φ(x) ≤ 2λx, and for 0 ≤ x ≤ λ, y ≥ 0: φ(y)−φ(x)−φ′(x)(y−x) ≥ (y−x)²1_{y≤λ}. For P ∈ 𝒞 let R_P be P without its children. Then Σ_{S⁺=P}β_Sν₀(S)+μ(R_P) = β_Pν₀(P), and so
Σ_{S⁺=P}φ(β_S)ν₀(S)+φ(⟨α^{−1}⟩_{R_P})ν₀(R_P)−φ(β_P)ν₀(P) ≥ Σ_{S⁺=P,β_S≤λ}(β_S−β_P)²ν₀(S).
Sum over P ∈ 𝒞; the left sides telescope to at most Σφ(⟨α^{−1}⟩_E)ν₀(E) ≤ 2λΣμ(E) ≤ 2λμ(P₀), E running through ch(P₀) and the sets R_P (disjoint sets). This proves (iii), hence Σ_{P∈𝒞}c_P ≤ C(A₀)μ(P₀), and summing over the principal sets we get (4.3).
(F3) Let ‖h‖_{L²(α^{−1}ν₀)} ≤ 1, D_Ph := Σ_{S⁺=P}(h_S−h_P)1_S. Then |∫Σ_Pg_Ph̄dν₀| = |Σ_P∫g_PD_Ph̄dν₀| ≤ (Σ_P‖g_P‖²)^{1/2}(Σ_P‖D_Ph‖²_{L²(α^{−1}ν₀)})^{1/2} ≤ C(Σ‖g_P‖²)^{1/2} by (F1) for α^{−1}. ∎

(So L11 holds as stated: (F1) and (F3) with g_P = D_Pf give the two inequalities, (F2) is Carleson's theorem.)

**4.6 Lemma (L12).** Let ν₀ be a σ-finite measure, ℱ₀,…,ℱ_m countable families of sets of finite measure, each of them nested (two sets of ℱ_i are disjoint or one contains the other), and 1 < s < e < ∞. There is K = K(m,s,e) such that for every 0 ≤ v₀ ∈ L^e(ν₀) there is v ≥ v₀ with ‖v‖_e ≤ 2‖v₀‖_e and ⟨v^s⟩_F^{1/s} ≤ Kv a.e. on F, for every F in one of the families, ν₀(F) > 0.
*Proof.* Let M_sh(x) := sup⟨|h|^s⟩_F^{1/s} over the F ∋ x of all families. By Doob's inequality in L^{e/s} (for a finite nested family the weak type inequality follows from the maximal sets; pass to the limit) ‖M_sh‖_e ≤ K₁‖h‖_e, K₁ = K₁(m,s,e). By Minkowski's inequality M_s(Σ_kh_k) ≤ Σ_kM_sh_k for h_k ≥ 0. So v := Σ_{k≥0}(2K₁)^{−k}M_s^kv₀ satisfies ‖v‖_e ≤ 2‖v₀‖_e, v ≥ v₀, M_sv ≤ 2K₁v. ∎

**4.7 Lemma (L13).** Let v > 0, ‖v‖_{L^e(w)} ≤ 1. Let finitely many (m₁) quadratic inequalities of the two types be given:
(I) pairs φ_i ∈ L^p(w), ψ_i ∈ L^p(σ) (i ∈ I_j): ‖(Σλ_i|φ_i|²)^{1/2}‖_{L^p(w)} ≤ ‖(Σλ_i|ψ_i|²)^{1/2}‖_{L^p(σ)};
(II) pairs φ*_i ∈ L^{p′}(σ), ψ*_i ∈ L^{p′}(w): ‖(Σλ_i|φ*_i|²)^{1/2}‖_{L^{p′}(σ)} ≤ ‖(Σλ_i|ψ*_i|²)^{1/2}‖_{L^{p′}(w)}.
Then there is 0 ≤ u₀ ∈ L^e(σ), ‖u₀‖_e ≤ m₁, such that for every u ≥ u₀ and all i
∫|φ_i|²vdw ≤ ∫|ψ_i|²udσ (I), ∫|φ*_i|²u^{−1}dσ ≤ ∫|ψ*_i|²v^{−1}dw (II) (0/0 := 0).

*Proof.* By monotonicity u = u₀ is enough. The pairs of type II with ∫|ψ*_i|²v^{−1}dw = ∞ may be omitted. Let U := {u ∈ L^e(σ): u ≥ 0, ‖u‖_e ≤ m₁}; it is convex and weakly compact. For finitely supported λ ≥ 0 (on the union of all index sets) let
F_λ(u) := Σ_Iλ_i(∫|φ_i|²vdw−∫|ψ_i|²udσ)+Σ_{II}λ_i(∫|φ*_i|²u^{−1}dσ−∫|ψ*_i|²v^{−1}dw) ∈ (−∞,∞].
|ψ_i|² ∈ L^{p/2}(σ) = L^{e′}(σ), and u ↦ ∫|φ*_i|²u^{−1}dσ is convex and (Fatou) lower semicontinuous; so F_λ is convex and weakly lower semicontinuous on U. 
*For every λ there is u ∈ U with F_λ(u) ≤ 0.* Treat each of the m₁ inequalities separately, with u_j ≥ 0, ‖u_j‖_e ≤ 1; then u := Σu_j works by monotonicity. (I): by Hölder and the hypothesis Σλ_i∫|φ_i|²vdw ≤ ‖Σλ_i|φ_i|²‖_{L^{p/2}(w)} ≤ ‖Σλ_i|ψ_i|²‖_{L^{p/2}(σ)} = ∫Σλ_i|ψ_i|²u_jdσ for a suitable u_j ≥ 0 with ‖u_j‖_e = 1. (II): put G := (Σλ_i|φ*_i|²)^{1/2}, H := (Σλ_i|ψ*_i|²)^{1/2}. Since (2−p′)e = p′, Hölder's inequality gives ‖H‖²_{L^{p′}(w)} ≤ ∫H²v^{−1}dw·‖v‖_{L^e(w)}. If G ≠ 0 take u_j := (G/‖G‖_{p′})^{2−p′}; then ‖u_j‖_e = 1 and ∫G²u_j^{−1}dσ = ‖G‖²_{p′} ≤ ‖H‖²_{p′} ≤ ∫H²v^{−1}dw.
*One u₀ for all λ.* The sets {u ∈ U: F_λ(u) ≤ 0} are weakly compact, so it is enough that finitely many, F_{λ¹},…,F_{λ^k}, have a common point with all F_{λ^j} ≤ η, for each η > 0. If not, the convex set {z ∈ ℝ^k: z_j ≥ F_{λ^j}(u) for all j, for some u ∈ U} does not meet (−∞,η]^k, and a separating functional gives c_j ≥ 0, Σc_j = 1, with Σc_jF_{λ^j}(u) ≥ η for all u ∈ U where all F_{λ^j}(u) < ∞. By the first part there is u₁ ∈ U with F_{Σλ^j}(u₁) ≤ 0, so all F_{λ^j}(u₁) are finite, and u ∈ U with F_{Σc_jλ^j}(u) ≤ 0. For 0 < τ < 1 all F_{λ^j}((1−τ)u+τu₁) are finite, because ((1−τ)u+τu₁)^{−1} ≤ τ^{−1}u₁^{−1}; so η ≤ (1−τ)·Σc_jF_{λ^j}(u)+τΣc_jF_{λ^j}(u₁) by convexity, and τ → 0 gives η ≤ 0, a contradiction. ∎

**4.8 The weights.** *Families.* Let 𝒢₁,…,𝒢_{2ⁿ} be the dyadic systems 𝒢^θ, θ ∈ {0,1}ⁿ, that are products of the one-dimensional systems 𝒢⁰ = {2^i[m,m+1)} and 𝒢¹ = {2^i[m+(−1)^i/3,m+1+(−1)^i/3)} (i, m ∈ ℤ; 𝒢¹ is nested because 2(m+(−1)^{i+1}/3) = 2m−(−1)^i·2/3 ∈ ℤ+(−1)^i/3). *Every cube G lies in a cube G₁ of one of these systems with ℓ(G₁) ≤ 6ℓ(G):* take 3ℓ(G) ≤ 2^i < 6ℓ(G); the end points of 𝒢⁰ and 𝒢¹ of the scale 2^i have distance ≥ 2^i/3 ≥ ℓ(G) from each other, so in each coordinate one of the two systems has no end point in the interior of the projection of G. ℱ₀ := the finite family of all nodes of the fixed tree.

*Choice of v and u for given b.* Let b ∈ L^{p′}(w), b ≠ 0. Take 0 < ψ₀ ∈ L^e(w), ‖ψ₀‖_e ≤ ¼, v₀ := ¼(|b|/‖b‖_{p′})^{2−p′}+ψ₀; ‖v₀‖_e ≤ ½. Let v ≥ v₀ be the function of Lemma 4.6 for w and the families ℱ₀, 𝒢₁,…,𝒢_{2ⁿ}; ‖v‖_e ≤ 1. Let u₀ be the function of Lemma 4.7 for v and the following quadratic inequalities, each divided by its constant (R runs through all half-open cubes, E through the bounded Borel sets):
(I) (|T1_R|,1_R), constant 𝒯_p; (σ(R∖{·})(ℓ(R)+|·−c_R|)^{−n},1_R), constant 𝒜; (|(T−T̃)1_E|,1_E), constant C𝒜 (Lemma 4.2 and 4.1); (σ_tℓ_t^{−n}1_{{t}},1_{{t}}), t ∈ At, constant K_a𝒜 — here ‖(Σλ_tφ_t²)^{1/2}‖_p^p = Σλ_t^{p/2}σ_t^pℓ_t^{−np}w_t = (K_a𝒜)^pΣλ_t^{p/2}σ_t by the definition of ℓ_t;
(II) (|T*1_R|,1_R), (w(R∖{·})(ℓ(R)+|·−c_R|)^{−n},1_R), (|(T−T̃)*1_E|,1_E), constants 𝒯*_{p′}, 𝒜, C𝒜.
Let 0 < ψ₁ ∈ L^e(σ), ‖ψ₁‖_e ≤ 1, and let u ≥ u₀+ψ₁ be the function of Lemma 4.6 for σ and the same families; ‖u‖_{L^e(σ)} ≤ C. Then, for all half-open cubes R, bounded E and t ∈ At,

(4.4) ∫|T1_R|²vdw ≤ Θ²∫_Rudσ, ∫|T*1_R|²u^{−1}dσ ≤ Θ²∫_Rv^{−1}dw;
(4.5) ∫(σ(R∖{x})/(ℓ(R)+|x−c_R|)ⁿ)²v(x)dw(x) ≤ Θ²∫_Rudσ, ∫(w(R∖{y})/(ℓ(R)+|y−c_R|)ⁿ)²u(y)^{−1}dσ(y) ≤ Θ²∫_Rv^{−1}dw;
(4.6) ∫|(T−T̃)1_E|²vdw ≤ CΘ²∫_Eudσ, ∫|(T−T̃)*1_E|²u^{−1}dσ ≤ CΘ²∫_Ev^{−1}dw;
(4.7) u(t)^{−1}σ_tv(t)w_t ≤ CΘ²ℓ_t^{2n};
(4.8) ⟨u^s⟩_F^{1/s} ≤ Ku on F (σ-means), ⟨v^s⟩_F^{1/s} ≤ Kv on F (w-means), F in one of the families, K = C.

Write û(F) := ∫_Fudσ, σ°(F) := ∫_Fu^{−1}dσ, v̂(F) := ∫_Fvdw, w°(F) := ∫_Fv^{−1}dw. *Consequences of (4.8)* for F in one of the families and E ⊂ F: u^{−1} ≤ Kσ(F)/û(F) on F, so with Cauchy–Schwarz

(4.9) σ(F)² ≤ û(F)σ°(F) ≤ Kσ(F)², w(F)² ≤ v̂(F)w°(F) ≤ Kw(F)²;
(4.10) σ°(E) ≤ K(σ(E)/σ(F))σ°(F), v̂(E) ≤ w(E)^{1−1/s}(∫_Fv^sdw)^{1/s} ≤ K(w(E)/w(F))^{δ₀}v̂(F).

Since every cube lies in one of the F, u^{−1} and v^{−1} are locally bounded (a.e.); u and v are locally integrable.

**4.9 The pair (u^{−1}σ, vw) (L14, first part).**
(i) *Atoms.* (4.5) for the cubes R_η with centre t and side η → 0 gives as in 2.1(i)

(4.11) v(t)w_t∫_{y≠t}|y−t|^{−2n}u^{−1}dσ ≤ Θ² (w_t > 0), u(t)^{−1}σ_t∫_{x≠t}|x−t|^{−2n}vdw ≤ Θ² (σ_t > 0).

(In the second inequality of (4.5) w(R_η∖{y}) ≥ w_t for y ≠ t and the right side tends to Θ²v(t)^{−1}w_t.)
(ii) *Off the diagonal.* For every cube G

(4.12) ∫∫_{x≠y∈G}v(x)u(y)^{−1}dw(x)dσ(y) ≤ CΘ²ℓ(G)^{2n}.

*Proof.* By 4.8 we may assume that G belongs to one of the 𝒢_i. For x ∈ G with σ(G∖{x}) ≥ σ(G)/2, (4.9) (its proof) gives σ°(G∖{x}) ≤ Kσ(G∖{x})σ(G)/û(G) ≤ 2Kσ(G∖{x})²/û(G); by (4.5) the integral over these x is ≤ 2Kû(G)^{−1}∫_Gσ(G∖{x})²vdw ≤ CΘ²ℓ(G)^{2n}. For the at most one other point x₀, v(x₀)w_{x₀}σ°(G∖{x₀}) ≤ (√nℓ(G))^{2n}Θ² by (4.11). ∎
(iii) *Nodes.* For the cube nodes S (S′ the node set)

(4.13) σ°(S)v̂(S) ≤ A₃ℓ(S)^{2n}, A₃ := CΘ².

*Proof* as for (2.6): off the diagonal use (4.12); let t₁ ∈ At∩S′ have the largest u(t)^{−1}σ_t (exists, since σ°(S) < ∞); Σ_{t≠t₁}u(t)^{−1}σ_tv(t)w_t ≤ u(t₁)^{−1}σ_{t₁}v̂(S′∖{t₁}) is covered by (4.12), and for t₁ use (4.7) and ℓ_{t₁} < 2s_{t₁} ≤ 2ℓ(S). ∎
(iv) *Tests on nodes.* For every node E (cube node or point node, and for {t} = S⁰∖S⁰′)

(4.14) ∫|T̃1_E|²vdw ≤ CΘ²û(E), ∫|T̃*1_E|²u^{−1}dσ ≤ CΘ²w°(E).

*Proof.* By (4.6) it is enough to prove this for T, T*. For cubes it is (4.4). For E = {t}: ∫|T1_{{t}}|²vdw ≤ C₀²σ_t²∫_{x≠t}|x−t|^{−2n}vdw ≤ CΘ²u(t)σ_t by (4.11); dually for T*. Let E = R∖{t}, R a cube, t ∈ At∩R, ℓ(R) ≤ s_t. Let G be a cube of a system 𝒢_i that contains R and {x: |x−t|_∞ < ℓ(R)/2} (both lie in a cube of side 2ℓ(R)); to have G∖{t} ⊂ B_t we need √nℓ(G) ≤ 12√n s_t, and indeed ℓ(G) < 12ℓ(R) ≤ 12s_t. So σ(G) ≤ 2σ_t, w(G) ≤ 2w_t, and (4.8), (4.9) give

(4.15) u ≥ cu(t), u^{−1} ≤ Cu(t)^{−1}, v ≥ cv(t) on G; v̂(G∖{t}) ≤ v̂(G) ≤ Cv(t)w_t; σ°(G∖{t}) ≤ Cu(t)^{−1}σ_t.

(û(G) ≥ u(t)σ_t ≥ u(t)σ(G)/2 and u ≥ K^{−1}⟨u⟩_G on G; v̂(G) = w(G)⟨v⟩_G ≤ 2w_tKv(t).) Now repeat the proof of Lemma 2.5 with the sets U_i, A_m = {ρ_m ≤ |x−t|_∞ < 2ρ_m}:
– x = t: v(t)w_t|T1_E(t)|² ≤ C₀²v(t)w_t∫_E|y−t|^{−2n}u^{−1}dσ·û(E) ≤ CΘ²û(E).
– near terms: CΣ_i∫|T1_{U_i}|²vdw ≤ CΘ²Σ_iû(U_i) = CΘ²û(E) (each U_i consists of ≤ 8ⁿ cubes).
– far terms, i ≥ m+3: Cσ(E)²∫_{x≠t}|x−t|^{−2n}vdw ≤ Cσ(E)²Θ²u(t)/σ_t ≤ CΘ²u(t)σ(E) ≤ CΘ²û(E) by (4.11), σ(E) ≤ σ_t, (4.15).
– far terms, i ≤ m−2: C∫_{0<|x−t|_∞<ℓ(R)/2}vdw·∫_E|y−t|^{−2n}u^{−1}dσ·û(E) ≤ Cv̂(G∖{t})Θ²(v(t)w_t)^{−1}û(E) ≤ CΘ²û(E).
For T* exchange (σ,u) and (w,v^{−1}): the point y = t and the near terms are the same; the far terms are ≤ Cw(E)²∫_{y≠t}|y−t|^{−2n}u^{−1}dσ ≤ Cw(E)²Θ²/(v(t)w_t) ≤ CΘ²w°(E), because w(E)² ≤ v̂(E)w°(E) ≤ Cv(t)w_tw°(E); and ≤ Cσ°(G∖{t})·∫_{x≠t}|x−t|^{−2n}vdw·w°(E) ≤ CΘ²w°(E) by (4.15), (4.11). ∎

**4.10 Common notation for T̃ and T̃*.** We want

(A) Σ_{J good}‖Δ^w_JT̃(E_{j(J)+1}a)‖²_{L²(vw)} ≤ CΘ²‖a‖²_{L²(uσ)}, also with E_{j(J)}, if a = Ea, a_{S⁰} = 0;
(B) Σ_{P good}‖Δ^σ_PT̃*(E^w_{j(P)+1}b)‖²_{L²(u^{−1}σ)} ≤ CΘ²‖b‖²_{L²(v^{−1}w)}, also with E^w_{j(P)}, if b = E^wb, b_{S⁰} = 0.

In case (A) put α := u, ϖ := v. In case (B) exchange the names of σ and w and of T̃ and T̃*, and put (after this exchange) α := v^{−1}, ϖ := u^{−1}. Then both are

(4.16) Σ_{J good}‖Δ^w_JT̃(E_{j(J)+1}a)‖²_{L²(ŵ)} ≤ CΘ²‖a‖²_{L²(ασ)}, ŵ := ϖw,

and with α̂(E) := ∫_Eαdσ, σ°(E) := ∫_Eα^{−1}dσ we have in both cases:
(P1) ⟨α⟩_E⟨α^{−1}⟩_E ≤ K (σ-means), ⟨ϖ⟩_E⟨ϖ^{−1}⟩_E ≤ K (w-means) for all nodes E — by (4.9);
(P2) (ŵ×σ°){x≠y ∈ G} ≤ CΘ²ℓ(G)^{2n} for all cubes G, σ°(S)ŵ(S) ≤ A₃ℓ(S)^{2n} for the cube nodes S — by (4.12), (4.13);
(P3) σ°(E) ≤ K(σ(E)/σ(H))^{δ₀}σ°(H) for nodes E ⊂ H — by (4.10); in case (A) even with the exponent 1;
(P4) ∫|T̃1_E|²dŵ ≤ CΘ²α̂(E) for all nodes E — by (4.14).
For the unweighted case α = ϖ = 1, p = 2, (P1)–(P4) are the facts of Section 2 (with K = 1, δ₀ = 1, N = n). By (P1), Lemma 4.5 applies in L²(ασ), L²(α^{−1}σ), L²(ϖw), L²(ϖ^{−1}w) to every family of nodes, and

(4.17) m(S)²ŵ(S) ≤ A₃α̂(S) for the cube nodes S,

because σ(S)² ≤ α̂(S)σ°(S). Two simple facts: (4.18) ‖Δ^w_JF‖_{L²(ŵ)} ≤ C‖1_{J′}F‖_{L²(ŵ)} (since |⟨F⟩_S|²ŵ(S) ≤ ⟨ϖ⟩_S⟨ϖ^{−1}⟩_S∫_S|F|²dŵ), and ‖Δ^w_JF‖_{L²(ŵ)} ≤ ŵ(J)^{1/2}osc_{J′}F.

**4.11 The scales as in 2.9 and 2.10, with weights.** *Lemma 2.9 with weights:* Σ_Iŵ(I)(∫_{S⁰′∖I}D(D+|y−c_I|)^{−n−1}φdσ)² ≤ CΘ²‖φ‖²_{L²(ασ)}. This is Lemma 2.9 for the pair (σ°,ŵ) and the function αφ: φdσ = (αφ)dσ°, ‖αφ‖_{L²(σ°)} = ‖φ‖_{L²(ασ)}, and its proof used only 2.1(ii), i.e. (P2).
*Far part.* If φ lives on points y ∉ J with |x−y| ≥ 2√nℓ(J) for all x ∈ J, then k̃(x,y) = k^♭(x,y) for x ∈ J′ as in 2.9, so osc_{J′}T̃φ ≤ C∫ℓ(J)max_{x∈J}|x−y|^{−n−1}|φ|dσ; this replaces (2.7). The rest of 2.9 is unchanged, with w(J), w(I) replaced by ŵ(J), ŵ(I), and gives (2.8) in the form
Σ_{J good, level j}‖Δ^w_JT̃(1_{P_k(J)′^c}d_ka)‖²_{L²(ŵ)} ≤ CΘ²2^{−(j−k)}‖d_ka‖²_{L²(ασ)}, k ≤ j−r.
By (F1), Σ_k‖d_ka‖²_{L²(ασ)} ≤ C‖a‖²_{L²(ασ)}, and one sums as in 2.9.
*The scales j−r < k ≤ j+1.* As in 2.10: by (4.18) and (P4) the near elements contribute ≤ CΣ_EΣ_J|δ_E|²∫_{J′}|T̃1_E|²dŵ ≤ CΘ²Σ_E|δ_E|²α̂(E) = CΘ²‖d_ka‖²_{L²(ασ)}, and the others are treated with Lemma 2.9 with weights.
*Main part.* It remains to prove, with δ_S = a_S−a_Ŝ (σ-means),

(4.19) Σ_{J good,j(J)≥r−M₀}‖Σ_{k=−M₀}^{j(J)−r}δ_{P_k(J)}Δ^w_JT̃1_{P_k(J)′}‖²_{L²(ŵ)} ≤ CΘ²‖a‖²_{L²(ασ)}.

Since ‖Δ^w_JF‖²_{L²(ŵ)} = Σ_{J₁ child of J}ŵ(J₁)|⟨F⟩_{J₁}−⟨F⟩_J|², we take as leaves the pairs ℓ = (J,J₁), J good, j(J) ≥ r−M₀, J₁ a child of J (cube node or point node) with w(J₁) > 0, and Q(ℓ) := P_{j(J)−r}(J), r_ℓ := ŵ(J₁), y^S_ℓ := ⟨T̃1_{S′}⟩_{J₁}−⟨T̃1_{S′}⟩_J (w-means). Then (4.19) is the inequality of Theorem M with weights:

**Theorem M_w.** Let (P1)–(P3) and (4.17) hold and let a system of class 𝒞_D be given (3.2), where now in (T) σ(S) is replaced by α̂(S), and in (V), (R) w(K) is replaced by ŵ(K), and where the subtrees are complete (if P ∈ 𝒮₀ has a child in 𝒮₀, then all cube nodes that are children of P belong to 𝒮₀). Then Σ_ℓr_ℓ|Vf(ℓ)|² ≤ C(τ²+A₃)‖f‖²_{L²(T,ασ)} (f_S, δ_S are still σ-means), C = C(n,N,K,C_q,C_v,C_r).

**4.12 The system of (4.19) has class 𝒞_D with τ = CΘ (3.3 with weights).** The functions F_{P,R}, the polynomials q_P^K, the numbers θ(K) and the proofs of (Q1), (Q2), (3.4) in 3.3 do not involve w; they are used unchanged. Put v_ℓ(q) := ⟨q⟩_{J₁}−⟨q⟩_J (w-means over the nodes) for ℓ = (J,J₁). (K): v_ℓ(1) = 0.
(T): Σ_{ℓ⊂S}r_ℓ|y^S_ℓ|² = Σ_J‖Δ^w_J(1_{S′}T̃1_{S′})‖²_{L²(ŵ)} over the J that occur, J ⊂ S; by (F1) for the measure w and the weight ϖ and by (P4) this is ≤ C∫_{S′}|T̃1_{S′}|²dŵ ≤ CΘ²α̂(S).
(V): in the same way Σ_{ℓ⊂K}r_ℓ|v_ℓ(q)|² ≤ C∫_{K′}|q|²dŵ ≤ Cŵ(K)sup_K|q|². If θ(K) < 1, use |v_ℓ(q)| ≤ 2sup_J|q−q(c_J)| ≤ Cℓ(J)ℓ(K)^{−1}sup_K|q| and Σ_{J₁}r_{(J,J₁)} = ŵ(J), and sum over J as in 3.3.
(I), (R): as in 3.3 T̃1_{P′∖R′} = F_{P,R} on J′, so X_ℓ(P) = ⟨F_{P,R}⟩_{J₁}−⟨F_{P,R}⟩_J, and X^r_ℓ(P) is the same expression for F_{P,R}−q_P^{Q(ℓ)}, so |X^r_ℓ(P)| ≤ 2sup_J|F_{P,R}−q_P^{Q(ℓ)}|. The bounds of 3.3 for this supremum and Σ_{J₁}r_ℓ = ŵ(J), Σ_Jŵ(J) ≤ ŵ(K) give (R).

**4.13 Proof of Theorem M_w.** The proof of Theorem M is repeated with the following replacements.
*0. General.* ‖f‖ is the norm of L²(ασ) (or L²(ασ) on T). Instead of (F1), (F2) of 3.2 for ν = σ we use Lemma 4.5 (F1), (F2) for ν₀ = σ and the weight α; the measure a on the leaves is treated with 3.2 as before. For P ∈ 𝒮₀ that is not terminal in 𝒮₀, D_Pf := Σ(f_S−f_P)1_S, the sum over all children of P in the tree of all nodes (with the point node); (F1) says Σ_P‖D_Pf‖² ≤ C‖f‖², (F3) says ‖Σ_Pg_P‖² ≤ CΣ_P‖g_P‖² for g_P = D_Pg_P, and both hold for the weight α^{−1} as well. Nodes with σ(S) = 0 are treated by the convention of 3.2.
*1. 3.4.* The proof of m(S) ≤ 2^{−Bj(S)}m(H(S)) is unchanged; it says σ(S) ≤ 2^{−(B+n)j(S)}σ(H(S)). With (P3), (P2) and j := j(S), H := H(S):
σ°(S)ŵ(S) ≤ K2^{−(B+n)δ₀j}σ°(H)ŵ(H) ≤ KA₃2^{(2n−(B+n)δ₀)j}ℓ(S)^{2n} ≤ KA₃2^{−j/2}ℓ(S)^{2n}, because (B+n)δ₀ = (N+n+½)δ₀ ≥ 2n+½. Hence m(S)²ŵ(S) ≤ α̂(S)σ°(S)ŵ(S)ℓ(S)^{−2n} ≤ KA₃2^{−j(S)/2}α̂(S), and (3.6) holds with α̂(P) in place of σ(P). In (a), (b) and Step 2 replace σ(·) by α̂(·) and w(·) by ŵ(·) everywhere. In (b), Σ_H‖f^H‖² ≤ CΣ_HΣ_{P:H(P)=H}‖D_Pf‖² ≤ C‖f‖² by (F3) and (F1). In (3.8) use m(H)²ŵ(H) ≤ A₃α̂(H), i.e. (4.17). The heavy nodes are a family that need not be complete; (F1), (F2) of Lemma 4.5 do not need completeness.
*2. 3.5, 3.6.* Replace w(K) by ŵ(K).
*3. 3.7.* ρ_P := μ_P(ã(P)/α̂(P))^{1/2}. By (3.9) and (4.17) μ_P²M(P) ≤ 2C_v²m(P)²ŵ(P) ≤ 2C_v²A₃α̂(P); the rest is unchanged.
*4. 3.8, 3.9.* 𝒮(T₁) is complete: if P ∈ 𝒮(T₁)∖ch(T₁) and a child S of P were strictly contained in an element T′ of ch(T₁), then P ⊆ T′, a contradiction. In the proof of Lemma 3.8 the last step is now |f|_P²α̂(P) ≤ ⟨α⟩_P⟨α^{−1}⟩_P∫_P|f|²αdσ ≤ K∫_P|f|²αdσ, so the bound is 2c₁C_qK^{1/2}‖f‖. In 3.9, ‖1_S‖² = α̂(S).
*5. 3.10.* f^{T₁} := ΣD_Pf over the non-terminal P of 𝒮(T₁). By (F3) and (F1) Σ_{T₁}‖f^{T₁}‖² ≤ CΣ_{P⊆S₀}‖D_Pf‖² ≤ C‖f1_{S₀}‖². The constant 2c₂ becomes Cc₂.
*6. 3.11.* |β_{S₀}|² ≤ τ²α̂(S₀)a(S₀), and Σ|δ_{S₀}|²α̂(S₀) ≤ C‖f‖² by (F1). b_P (sum over the cube nodes S ∈ 𝒮₀ with Ŝ = P) is constant on all children of P and has σ-mean 0, so D_Pψ_{S₀} = b_P for P ⊆ S₀. Lemma 3.10 with f := α^{−1}ψ_{S₀}, ‖f‖_{L²(ασ)} = ‖ψ_{S₀}‖_{L²(α^{−1}σ)} < ∞, gives ‖ψ_{S₀}‖_{L²(α^{−1}σ)} ≤ Cc₂a(S₀)^{1/2}, and by (F1) for α^{−1}, Σ_{P⊆S₀}‖b_P‖²_{L²(α^{−1}σ)} ≤ Cc₂²a(S₀). Then |Σ_Pφ̄_P∫D_Pf b̄_Pdσ| ≤ (Σ_P‖D_Pf‖²_{L²(ασ)})^{1/2}(Σ_P|φ_P|²‖b_P‖²_{L²(α^{−1}σ)})^{1/2} ≤ Cc₂‖f‖‖φ‖_{ℓ²(a)}.
*7. 3.12* takes place in ℓ²(a); in (T) σ(S) is replaced by α̂(S), in (V), (R) w by ŵ; nothing else changes. ∎

**4.14 End of the proof of S2.** By 4.12 and Theorem M_w (4.19) holds, so (4.16), i.e. (A) and (B), hold. Let a, b be as in (4.2), and v, u as in 4.8 (v depends on b, u on v). Put a₀ := a−a_{S⁰}1, b₀ := b−b_{S⁰}1. As in 2.8, by (4.14) on S⁰′, (A), (B), the inequality |⟨F,G⟩_w| ≤ ‖F‖_{L²(vw)}‖G‖_{L²(v^{−1}w)} (and the same for σ, u) and (F1) for the four weights
|⟨T̃a,b⟩| ≤ |b_{S⁰}|‖a‖_{L²(uσ)}‖T̃*1_{S⁰′}‖_{L²(u^{−1}σ)}+|a_{S⁰}|‖T̃1_{S⁰′}‖_{L²(vw)}‖b₀‖_{L²(v^{−1}w)}+Σ_{J good}|⟨Δ^w_JT̃E_{j(J)+1}a₀,Δ^w_Jb₀⟩|+Σ_{P good}|⟨Δ_Pa₀,Δ_PT̃*E^w_{j(P)}b₀⟩| ≤ CΘ‖a‖_{L²(uσ)}‖b‖_{L²(v^{−1}w)}.
Finally ‖a‖²_{L²(uσ)} ≤ ‖a‖²_p‖u‖_e ≤ C‖a‖²_p and ‖b‖²_{L²(v^{−1}w)} ≤ ∫|b|²v₀^{−1}dw ≤ 4‖b‖_{p′}^{2−p′}∫|b|^{p′}dw = 4‖b‖²_{p′}. This is (4.2). **S2 is proved.** ∎

## 5. S1

Let |k(x,y)| ≥ c₀|x−y|^{−n} for x ≠ y, k_{a,b}, T_{a,b} as in the statement (0 < a < b), 𝒯* := sup_{a,b}(𝒯_p(T_{a,b})+𝒯*_{p′}(T_{a,b})), 1 < p < ∞.

**5.1 "≥".** 𝒯_p(T_{a,b}) ≤ ‖T_{a,b}‖_{L^p(σ)→L^p(w)} and 𝒯*_{p′}(T_{a,b}) ≤ ‖T*_{a,b}‖_{L^{p′}(w)→L^{p′}(σ)} = ‖T_{a,b}‖ by the Marcinkiewicz–Zygmund inequality (4.1), applied to f_i = 1_{R_i}, λ_i = |a_i|².

**5.2 "≤".** The kernels k_{a,b} are bounded (|k_{a,b}| ≤ C₀a^{−n}), have bounded range (k_{a,b} = 0 for |x−y| ≥ b) and belong to the class with constants that depend only on n, χ and the C_j. By S2 it is therefore enough to show

(5.1) 𝒜 ≤ C𝒯*, C = C(n,p,c₀,C₀,C₁).

(Note that 𝒜 depends only on σ, w, p and not on a, b.) We prove the inequality with σ on the left; the dual one follows in the same way from the tests for T*_{a,b}, because the kernel \overline{k(x,y)} of T* satisfies the same lower bound.

*Lower bound for T1_{Q}.* There is Λ = Λ(n,c₀,C₁) ≥ 2√n such that for every cube Q and every x with |x−c_Q| ≥ Λℓ(Q)

(5.2) |∫_Qk(x,y)dσ(y)| ≥ ½c₀σ(Q)|x−c_Q|^{−n}.

Indeed, for y ∈ Q, |k(x,y)−k(x,c_Q)| ≤ C₁|y−c_Q|·max_{ξ∈[c_Q,y]}|x−ξ|^{−n−1} ≤ C(n)C₁ℓ(Q)|x−c_Q|^{−n−1} ≤ (C(n)C₁/Λ)|x−c_Q|^{−n} ≤ ½c₀|x−c_Q|^{−n} ≤ ½|k(x,c_Q)|. If moreover 2a ≤ |x−y| ≤ b/2 for all y ∈ Q, then k_{a,b}(x,y) = k(x,y) on Q and the left side of (5.2) is |T_{a,b}1_Q(x)|.

*Decomposition of R∖{x}.* Let R be a (half-open) cube, 𝒟_m(R) the set of its 2^{mn} dyadic subcubes of side 2^{−m}ℓ(R), and for x ∈ ℝⁿ let 𝒲(R,x) be the set of the maximal Q ∈ ⋃_m𝒟_m(R) with |x−c_Q| ≥ Λℓ(Q). Every y ∈ R∖{x} lies in such a cube (small cubes containing y satisfy the condition), and x ∉ Q for Q ∈ 𝒲(R,x) because Λ > √n. So 𝒲(R,x) is a partition of R∖{x}. Let 𝒲_m := 𝒲(R,x)∩𝒟_m(R).
– If 𝒲₀ ≠ ∅, then 𝒲(R,x) = {R}, |x−c_R| ≥ Λℓ(R), and σ(R∖{x})(ℓ(R)+|x−c_R|)^{−n} ≤ σ(R)|x−c_R|^{−n}.
– If Q ∈ 𝒲_m, m ≥ 1, the dyadic parent Q̂ of Q is not admissible: |x−c_Q̂| < 2Λℓ(Q). So |x−c_Q| ≤ 3Λℓ(Q), and #𝒲_m ≤ C(n,Λ). Therefore, by Cauchy–Schwarz,
Σ_{Q∈𝒲_m}σ(Q)ℓ(R)^{−n} = 2^{−mn}Σ_{Q∈𝒲_m}σ(Q)ℓ(Q)^{−n} ≤ C2^{−mn}(Σ_{Q∈𝒲_m}σ(Q)²|x−c_Q|^{−2n})^{1/2}.

*Summation.* Let finitely many cubes R_i and numbers a_i be given, G := ‖(Σ|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)}. Fix m₁ ∈ ℕ and ϱ > 0. If a is small and b is large enough (depending on m₁, ϱ and the R_i), then 2a ≤ |x−y| ≤ b/2 for all |x| ≤ ϱ, all i, all Q ∈ 𝒲_m(R_i,x) with m ≤ m₁ and all y ∈ Q, because |x−y| ≥ |x−c_Q|−√nℓ(Q) ≥ √nℓ(Q). For such x put
g_m(x) := (Σ_iΣ_{Q∈𝒟_m(R_i)}|a_i|²|T_{a,b}1_Q(x)|²)^{1/2}. By (5.2) and the two cases above, with σ_{m₁}(R_i,x) := Σ_{m≤m₁}Σ_{Q∈𝒲_m(R_i,x)}σ(Q),
(Σ_i|a_i|²(σ_{m₁}(R_i,x)/(ℓ(R_i)+|x−c_{R_i}|)ⁿ)²)^{1/2} ≤ CΣ_{0≤m≤m₁}2^{−mn}g_m(x).
The test for the family of all pairs (Q,a_i), Q ∈ 𝒟_m(R_i), gives ‖g_m‖_{L^p(w)} ≤ 𝒯*‖(Σ_i|a_i|²Σ_{Q∈𝒟_m(R_i)}1_Q)^{1/2}‖_{L^p(σ)} = 𝒯*G. So the L^p(w)-norm over {|x| ≤ ϱ} of the left side is ≤ CΣ_m2^{−mn}𝒯*G ≤ C𝒯*G, with C independent of m₁, ϱ, a, b. Let m₁ → ∞, ϱ → ∞; σ_{m₁}(R_i,x) increases to σ(R_i∖{x}), and monotone convergence gives (5.1). **S1 is proved.** ∎

## 6. Remarks on the lemmas of the level-2 sheet

- **L1–L5** (for the larger class): 3.7 (L1), 3.8 and Lemma 3.8 (L2), 3.9–3.10 (L3), 3.11 (L4), 3.12 (L5). S4 was not used as a black box. In L1 the measure a is used with the weights 2^{d/2} (ã instead of a), because the coefficients m_ℓ(P) may grow like 2^{d(ℓ,P)/4} near the boundary of P[Q].
- **L6.** Correct. I use a *smooth* cut-off near the common atoms. With a sharp cut-off of k(·,t) at |x−t| = ℓ_t/2 the functions T̃1_{P∖P[Q]} would not be smooth, and L8 would need an extra argument. T itself satisfies the tests on R∖{t} (2.5); T̃ is needed for the smoothness.
- **L7.** Correct, 2.9 (only the local A₂ condition off the diagonal, L10, is used).
- **L8.** Correct. In my version the polynomials q_P^Q and the numbers θ(K) are fixed once for all, and only the functionals v_ℓ change; (V) is an ℓ²-condition on every cube and is inherited. Therefore the goodness exponents need not be changed from step to step.
- **L9.** Correct with the decay 2^{−(B−n)j} (this is 2^{−j} if B ≥ n+1); n < B < N₁ is what is needed for p = 2. For p > 2 the dual half needs (B+n)(1−1/s) > 2n (4.13, item 1), so more derivatives of the kernel are used.
- **L10.** Correct, 2.1(ii).
- **L11.** Correct as stated, for arbitrary measures and A₂ weights on the nodes (4.5; the upper estimate even for families that are not complete).
- **L12.** Correct, 4.6 (finitely many nested families, each countable; countably many families would need weights in the iteration, but this is not used).
- **L13.** Correct, with ‖u₀‖_r ≤ number of the inequalities (or ≤ 1 after enlarging the constants by this number).
- **L14.** Correct, 4.9–4.13. One more trivial quadratic inequality (σ_tℓ_t^{−n}1_{{t}} against 1_{{t}}) must be put into L13 in order to have A₂ on the nodes that contain a common atom t with s_t ≤ ℓ(S).
- **L15.** Correct, 4.4 (Burkholder and interpolation).

**Where the hypotheses are used.** Tests: Lemma 2.5, (4.14), and then (T), 2.10 and the terms with a_{S⁰}, b_{S⁰}. One-tailed part of A₂ (tails): only at the common atoms, 2.1(i), (4.1), (4.11), for T−T̃ and the tests on R∖{t}; away from the atoms only the local condition 2.1(ii). Boundedness and bounded range: only 2.2, 4.3 (finiteness of the norm) and absolute convergence. Smoothness: derivatives up to the order n+1 for S3, N(n,p)+1 for S2 and S1.

**Order of the constants.** n, p → e, s, δ₀, N → γ′, γ, N₁, B, N₂, ε → K_a, κ → r (goodness) → C_q, C_v, C_r of 3.3/4.12 → the constants of the D steps of the induction (D = dim Pol − 1) → final C. Then f, g → J₀ → M₀ → ω → (b → v → u in Section 4). C does not depend on J₀, M₀, ω, M, b.

**The passage from good grids to all functions.** It is made once, for one fixed pair f, g that nearly attains the finite norm of T̃: there is one ω for which both bad parts are small (Chebyshev). The point masses enter through the nodes: the scale s_t depends only on σ, w, 𝒜, not on ω, so for a cube J of level j the function Δ_Jf depends only on ω_i, i > j, and is independent of the event "J is bad", which depends only on ω_i, i ≤ j. All nodes are cubes with at most one hole; on them the full A₂ condition (2.6), (4.13) and the tests hold.

**Quoted results** (used in the standard form): Doob's maximal inequality and Burkholder's inequality for martingale transforms with predictable multipliers bounded by 1 (σ-finite measures), the Riesz–Thorin theorem, the Marcinkiewicz–Zygmund inequality (short proof in 4.1), Markov's inequality for polynomials, weak compactness of balls in L^e, separation of convex sets in ℝ^k. No result about two-weight inequalities is quoted.

**The points that decide the validity** (for an auditor). (1) 3.7 and Lemma 3.8: a node P at which the coefficient of the removed monomial is large (ρ_P ~ c₁) must have a fixed part of its a-mass near its top; every leaf is counted once, so such nodes are sparse with respect to the measure a, and between two stops the removed part is bounded by Cauchy–Schwarz alone. (2) 3.12: with respect to the measure a the increment of z^S = y^S/g is constant in the removed monomial, and the remaining operator is again a system of the same class; for this one needs only the ℓ²-inequalities (V), (R) on each node (Lemma 3.6). (3) 3.4: the class 𝒞₀ is bounded because on a light node (3.5) A₂ holds with a gain, and on a heavy node the whole sum of the later increments is controlled by the node itself (3.8).

**What was not done.** No search for priority or novelty. No numerical experiments except one test of the algebraic identities (3.14) and of the rearrangement in 3.11 on a random tree (agreement to 14 digits). For kernels that are not bounded with bounded range the statements S2, S3 are to be read for the truncations, as in S1.
