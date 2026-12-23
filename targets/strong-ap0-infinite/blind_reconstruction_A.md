Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `strong-ap0-infinite`, problem N002

Read: `blind_statements_A.md`, `targets/ROLES.md`, `problems/N002-*/problem.tex`, and printed literature (for C7). No other file of the repository was opened, and no forbidden content was seen (a listing of /tmp showed names of
older scratch folders; none was opened, except that the literature notes went into an existing folder with third-party papers).
STATUS: FINAL for this pass (Dec 21, 2026). Numerics in `code_blind_A/` are evidence only.

| Claim | Verdict | Remark |
|---|---|---|
| C5 | **VALID** | complete proof; exact order N^β without loss; sharp for all Q > 1 and all b > 1 by one example |
| C4 | **VALID** | complete proof of (a)–(d) |
| C3 | **VALID** (one part condensed) | (b), K_N ≤ N, sharpness: complete. Upper bound K_N ≤ C_εN^{β(C²)+ε} from strong (A_{2,0}) alone: 3.1–3.5 (tools, reduction, Lemmas F and L, a power saving 1−ε_0(C)) are complete proofs; the last part 3.6 (choice of a point at which many scales fail) is condensed: it has a reason for every step but does not track the proportions, so it needs an audit |
| C1 | **VALID** | complete proof |
| C6 | **VALID** | complete proof, with the claimed Q_β and n^β/π |
| C2 | **VALID** | complete proof |
| C7 | **VALID as far as searched**, with two precisions | the lower-bound half of C5 is close to print, see C7 |

Notation: ⟨·,·⟩ is the inner product, ⟨f⟩_I the average. β = β(Q) = (2/π)arccos(Q^{−1/2}), ρ = (1 − 1/Q)^{1/2} = sin(πβ/2), γ = (1+β)/2 ∈ (1/2, 1).

---
## C5. Bases of Hilbert spaces — VALID

### 5.1 Angle form of the hypothesis
Let u ∈ ran P_m, v ∈ ker P_m. For real s, ‖u‖² = ‖P_m(u − sv)‖² ≤ Q(‖u‖² − 2s Re⟨u,v⟩ + s²‖v‖²). With s = ρ this is
(1)  2 Re⟨u,v⟩ ≤ ρ(‖u‖² + ‖v‖²).
Conversely (1) for all multiples gives |⟨u,v⟩| ≤ ρ‖u‖‖v‖, so ‖u+v‖² ≥ (1−ρ²)‖u‖² = ‖u‖²/Q, i.e. ‖P_m‖² ≤ Q.

### 5.2 The kernel that vanishes exactly at the critical exponent
Let g be the even function g(x) = |x|^{−γ} for |x| ≥ 1/2 and g(x) = 2^γ/(1−γ) for 0 < |x| < 1/2. Then g ∈ L²(ℝ) (2γ > 1) and
∫_0^{1/2}(g(x) − x^{−γ})dx = 0. For integers j, k and real m ∉ ℤ let ε_m(j,k) = −1 if m lies strictly between j and k, and ε_m(j,k) = ρ otherwise. Put
Θ(j,k) = ∫_ℝ ε_m(j,k) g(j−m) g(k−m) dm.

**Lemma 5.1.** Θ(j,j) = ρ‖g‖²_2 and |Θ(j,k)| ≤ c_Q|j−k|^{−1−γ} for j ≠ k.

*Proof.* Let n = |j−k| ≥ 1 and let Θ⁰ be the same integral with |x|^{−γ} instead of g. By scaling,
Θ⁰(j,k) = n^{1−2γ}[2ρ∫_0^∞ r^{−γ}(1+r)^{−γ}dr − ∫_0^1 r^{−γ}(1−r)^{−γ}dr] = n^{1−2γ}[2ρB(1−γ,2γ−1) − B(1−γ,1−γ)], and
B(1−γ,1−γ)/B(1−γ,2γ−1) = Γ(1−γ)Γ(γ)/(Γ(2−2γ)Γ(2γ−1)) = sin(π(2γ−1))/sin(πγ) = −2cos(πγ) = 2 sin(π(γ−1/2)) = 2 sin(πβ/2) = 2ρ.
So Θ⁰(j,k) = 0. The difference Θ − Θ⁰ comes only from |m−j| < 1/2 and |m−k| < 1/2 (disjoint sets as n ≥ 1). On (j−1/2, j) and on (j, j+1/2) the
sign ε_m is constant and g(j−m) − |j−m|^{−γ} has integral 0, so there |k−m|^{−γ} may be replaced by |k−m|^{−γ} − n^{−γ} = O(n^{−1−γ}). The same near k. ∎

### 5.3 Upper bound
**Theorem 5.2.** ‖Σx_k‖² ≤ C_Q N^β Σ‖x_k‖² for x_k ∈ 𝓚_k.

*Proof.* For real m ∉ ℤ put u_m = Σ_{k<m} g(k−m)x_k, v_m = Σ_{k>m} g(k−m)x_k (sums over 0 ≤ k ≤ N−1) and F(m) = ρ‖u_m‖² + ρ‖v_m‖² − 2Re⟨u_m,v_m⟩. If 0 < m < N−1, then
u_m ∈ ran P_l and v_m ∈ ker P_l for l = ⌈m⌉, so F(m) ≥ 0 by (1). If m < 0 or m > N−1, one of the two vectors is 0 and F(m) = ρ‖Σ_k g(k−m)x_k‖² ≥ 0. Expanding and integrating (finite sums, g ∈ L²),
∫_ℝ F(m)dm = Σ_{j,k}Θ(j,k)⟨x_j,x_k⟩ ≤ A_Q Σ‖x_k‖²,  A_Q = ρ‖g‖²_2 + 2c_QΣ_{n≥1}n^{−1−γ} < ∞ (Schur's test).
Dropping all m outside (−2N,−N): ρ∫_{−2N}^{−N}‖Σ_k g(k−m)x_k‖²dm ≤ A_QΣ‖x_k‖². Hence there is μ ∈ (N,2N) such that y = Σ_k (k+μ)^{−γ}x_k satisfies ‖y‖² ≤ (A_Q/(ρN))Σ‖x_k‖².
Put w_k = (k+μ)^γ, an increasing sequence with values in (0,(3N)^γ]. Summation by parts: Σx_k = Σ_k w_k y_k = w_{N−1}y − Σ_{k=0}^{N−2}(w_{k+1}−w_k)P_{k+1}y, so ‖Σx_k‖ ≤ 2Q^{1/2}(3N)^γ‖y‖ and
‖Σx_k‖² ≤ 4Q(3N)^{2γ}A_Q(ρN)^{−1}Σ‖x_k‖² = C_Q N^{2γ−1}Σ‖x_k‖², and 2γ−1 = β. ∎
(ρ > 0 is used; for Q = 1 the sum is orthogonal. Only the exact zero of the bracket at the exponent 2γ−1 = β and the free term from m ∉ [0,N−1] are used: this gives the critical exponent without loss.)

**Corollary 5.3 (dual form).** With E_k = P_{k+1} − P_k: Σ_k‖E_kx‖² ≤ 4Q C_Q N^β‖x‖².
*Proof.* The adjoints P_m^* are the partial sum projections of the direct sum of the closed subspaces ran E_k^*, with the same norms. Put x_k = E_kx. Then
Σ‖x_k‖² = Σ⟨E_kx,x_k⟩ = ⟨x,ΣE_k^*x_k⟩ ≤ ‖x‖(C_QN^βΣ‖E_k^*x_k‖²)^{1/2} ≤ ‖x‖(4QC_QN^β)^{1/2}(Σ‖x_k‖²)^{1/2}, since ‖E_k‖ ≤ 2Q^{1/2}. ∎

**Corollary 5.4 (unconditional constant).** If |σ_k| ≤ 1 then ‖Σσ_kx_k‖ ≤ 2Q^{1/2}C_Q N^β‖Σx_k‖. For a basis of an N-dimensional space with sup‖P_m‖ ≤ b take Q = b²:
β(b²) = (2/π)arccos(1/b) = 1 − (2/π)arcsin(1/b) = 1 − ε. ∎

### 5.4 Sharpness (for every Q > 1 and every b > 1, one and the same example)
Let 𝕋 carry normalized Lebesgue measure dm, c = cos(πβ/2) = Q^{−1/2}, and w(e^{it}) = |cot(t/2)|^β. h(z) = ((1+z)/(1−z))^β is analytic in the disc, h(0) = 1, h ∈ H¹ (β < 1), and
h(e^{it}) = w(t)e^{±iπβ/2}, sign = sgn cot(t/2). Hence Re h = cw and
(2)  ∫w dm = ∫w^{−1}dm = 1/c = Q^{1/2} (w^{−1}(t) = |tan(t/2)|^β = w(t+π)).

**Lemma 5.5.** If u ∈ span{z^k: k < m}, v ∈ span{z^k: k ≥ m} (trigonometric polynomials) then |∫u v̄ w dm| ≤ ρ‖u‖_w‖v‖_w, ‖u‖²_w = ∫|u|²w dm. The same holds for w^{−1}.
*Proof.* u v̄ has only frequencies ≤ −1 and h̄ only frequencies ≤ 0, so ∫u v̄ h̄ dm = 0 and ∫u v̄ w = ∫u v̄(w − c h̄), where |w − c h̄| = w|1 − ce^{∓iπβ/2}| = w((1−c²)² + c²ρ²)^{1/2} = wρ. Use Cauchy–Schwarz.
For w^{−1} translate by π. ∎
So in H_N = span{z^k: 0 ≤ k < N} ⊂ L²(w) the basis x_k = z^k has ‖P_m‖² ≤ 1/(1−ρ²) = Q for all m, and ‖x_k‖² = Q^{1/2}.

**Lemma 5.6.** With D_N = Σ_{k<N}z^k and an absolute constant C_1: ∫|D_N|²w dm ≥ (4/π³)N^{1+β}/(1−β); ∫|D_N|²w^{−1}dm ≤ C_1N^{1−β}/(1−β); c ≥ 1−β.
*Proof.* c = sin(π(1−β)/2) ≥ 1−β. For |t| ≤ 1/N: |D_N| ≥ 2N/π, cot(|t|/2) ≥ 1/|t|, and ∫_{|t|<1/N}|t|^{−β}dt/2π = N^{β−1}/(π(1−β)). For the second: |D_N(t)| ≤ min(N, π/|t|) and |tan(t/2)| ≤ |t| for
|t| ≤ π/2, which gives ≤ C(N^{1−β} + N^{1−β}/(1−β)); for π/2 ≤ |t| ≤ π, |D_N|² ≤ 2 and ∫w^{−1} = 1/c ≤ 1/(1−β). ∎
Hence ‖Σx_k‖²/Σ‖x_k‖² ≥ (4/π³)N^{1+β}(1−β)^{−1}/(N/c) ≥ (4/π³)N^β: **β(Q) is best possible**. For x = Σ(−1)^kz^k, σ_k = (−1)^k: ‖x‖²_w = ∫|D_N(t+π)|²w = ∫|D_N|²w^{−1}, so
‖Σσ_kx_k‖²/‖x‖² ≥ c_0N^{2β}: the unconditional constant is ≥ c_0^{1/2}N^{β} = c_0^{1/2}N^{1−ε}, ε = (2/π)arcsin(1/b), with b = Q^{1/2} arbitrary > 1. ∎

---
## C4. The exact order under (A_{2,2}) — VALID

Preliminaries (any dimension). x ↦ (∫_I|W^{1/2}x|²)^{1/2} is bounded on E (uniform boundedness), and ⟨W⟩_I is bounded below, since |x|² ≤ |W^{1/2}x||W^{−1/2}x| gives |W^{1/2}(t)x|² ≥ |x|²/‖W(t)^{−1}‖ and the last factor is
positive a.e. If ∫|W^{−1/2}φ|² < ∞, ⟨φ⟩_I is defined weakly, and for every scalar h with |h| ≤ 1
(3)  |⟨W⟩_I^{−1/2}⟨hφ⟩_I|² ≤ ⟨|W^{−1/2}φ|²⟩_I
(test against x: |⟨⟨hφ⟩_I,x⟩| ≤ ⟨|W^{−1/2}φ||W^{1/2}x|⟩_I). In particular ⟨W⟩_I^{−1} ≤ ⟨W^{−1}⟩_I.

**(a)** In L²(W^{−1}) on [0,1) let 𝔼_m be the conditional expectation on generation m. By the A_2 condition and (3), ‖𝔼_mφ‖² = Σ_{gen I=m}|I|⟨⟨W^{−1}⟩_I⟨φ⟩_I,⟨φ⟩_I⟩ ≤ QΣ|I||⟨W⟩_I^{−1/2}⟨φ⟩_I|² ≤ Q‖φ‖². Apply Corollary 5.3 to
ran 𝔼_N = {constants} ∔ ran Δ_0 ∔ … ∔ ran Δ_{N−1}, Δ_n = 𝔼_{n+1} − 𝔼_n (N+1 closed subspaces, partial sum projections 𝔼_m): Σ_{n<N}‖Δ_nφ‖² ≤ C'_QN^β‖φ‖². Since Δ_nφ = ±c_I(φ) on I_±,
‖Δ_nφ‖² = Σ_{gen I=n}|I|⟨⟨W^{−1}⟩_Ic_I,c_I⟩ ≥ Σ_{gen I=n}|I||⟨W⟩_I^{−1/2}c_I|². So K_N(W) ≤ C'_QN^β. W^{−1} has the same A_2 constant, and ⟨W⟩_I ≤ Q⟨W^{−1}⟩_I^{−1}, so for f ∈ L²(W), g ∈ L²(W^{−1})
|∫⟨T_σf,g⟩| ≤ Σ_{gen I<N}|I||⟨W⟩_I^{1/2}c_I(f)||⟨W⟩_I^{−1/2}c_I(g)| ≤ Q^{1/2}K_N(W^{−1})^{1/2}K_N(W)^{1/2}‖f‖‖g‖. ∎
*(The same proof works for any family 𝓑 ⊂ 𝓓 with Σ_{I∈𝓑}1_I ≤ N instead of {gen < N}: use the stopping times "k-th interval of 𝓑 containing t" and their children, 2N+1 blocks.)*

**(b)** r_n = ±1 on I_± for gen I = n (Rademacher functions), D(t) = diag(r_0(t),…,r_{N−1}(t)), G = (ŵ(j−k))_{0≤j,k<N} the (real) Gram matrix of {z^k} in L²(w), w as in 5.4, W(t) = D(t)GD(t), W^{−1} = DG^{−1}D.
For gen I = n < N averaging kills all entries (j,k), j ≠ k, with max(j,k) ≥ n; with D_I = diag(r_j|_I (j<n), 1 (j ≥ n)):
⟨W⟩_I = D_I(G_{<n,<n} ⊕ diag(G_{kk})_{k≥n})D_I, ⟨W^{−1}⟩_I = D_I((G^{−1})_{<n,<n} ⊕ diag((G^{−1})_{kk})_{k≥n})D_I.
(i) ((G^{−1})_{<n,<n})^{−1} is the Schur complement; its form at a is min_b‖Σ_{k<n}a_kz^k + Σ_{k≥n}b_kz^k‖²_w ≥ Q^{−1}‖Σ_{k<n}a_kz^k‖²_w. So (G^{−1})_{<n,<n} ≤ Q(G_{<n,<n})^{−1}.
(ii) G_{kk} = Q^{1/2} and 1/(G^{−1})_{kk} = dist²_w(z^k, span{z^j}_{j≠k}) ≥ 1/∫w^{−1} = Q^{−1/2} (if f = z^k + Σ_{j≠k}b_jz^j, then 1 = |∫f z̄^k|² ≤ ∫|f|²w∫w^{−1}). So G_{kk}(G^{−1})_{kk} ≤ Q.
Hence ⟨W^{−1}⟩_I ≤ Q⟨W⟩_I^{−1} for all I ∈ 𝓓 (for gen I ≥ N, W is constant on I). Let φ = D(t)a. Then c_I(φ) = a_nu_n for gen I = n (u_n the unit vectors), |⟨W⟩_I^{−1/2}u_n|² = 1/G_{nn} = c, ∫|W^{−1/2}φ|² = ⟨G^{−1}a,a⟩, so
K_N(W) ≥ sup_a c|a|²/⟨G^{−1}a,a⟩ = c‖G‖ ≥ (c/N)∫|D_N|²w ≥ (4/π³)N^β (Lemma 5.6). For f = D(t)a, a_k = (−1)^k: ‖f‖²_{L²(W)} = ⟨Ga,a⟩ = ∫|D_N|²w^{−1}, ‖T_σf‖² = ⟨G𝟏,𝟏⟩ = ∫|D_N|²w, so ‖T_σ‖ ≥ c_0^{1/2}N^β, c_0 absolute. ∎

**(c)** J_i = [2^{−i},2^{−i+1}), i ≥ 1 (generation i), n_i = 2^i, E = ⊕ℝ^{n_i} = ℓ², W = ⊕W_i, W_i = the weight of (b) with N = n_i transplanted to J_i, W_i = 1 off J_i. For every t only one block is not the identity: W(t) is bounded and boundedly
invertible. Block i on I ∈ 𝓓: if I ⊂ J_i: constant ≤ Q by (b); if I ∩ J_i = ∅: constant 1; if I ⊋ J_i, θ = |J_i|/|I|: ⟨W_i⟩_I = θQ^{1/2}+1−θ ≤ Q^{1/2} (times identity) and ⟨W_i^{−1}⟩_I = θdiag((G^{−1})_{kk})+1−θ ≤ Q^{1/2}: constant ≤ Q.
So the A_2 constant is ≤ Q. The test functions of (b) in J_i (block i) have mean 0 on J_i, so only I ⊂ J_i count: K_N(W) ≥ (4/π³)2^{iβ} if i+2^i ≤ N. For N ≥ 3 take the largest such i; then N < i+1+2^{i+1} ≤ 4·2^i; so
K_N(W) ≥ (4/π³)(N/4)^β. T_σ with σ_I = (−1)^{gen I} acts on these functions as ±(the operator of (b)), so its norm is ≥ c_0^{1/2}2^{iβ} for all i. ∎ W and W^{−1} satisfy strong (A_{2,0}) with constant Q^{1/2}
because ⟨ρ*⟩_{I,0} ≤ ⟨ρ*⟩_{I,2}.

**(d)** Kahane–Khintchine in a Hilbert space: (𝔼‖x_0+Σr_kx_k‖^s)^{1/s} ≍_s (‖x_0‖²+Σ‖x_k‖²)^{1/2}, 0 < s < ∞ (the constant term is harmless: multiply by one more independent sign). In block i on I ⊂ J_i, ρ_t(x) = ⟨GDx,Dx⟩^{1/2} and
ρ*_t(y) = ⟨G^{−1}Dy,Dy⟩^{1/2} are norms of Rademacher sums with a constant term; the other blocks add a constant to the square, which is again of this form. So ⟨ρ⟩_{I,p} ≍_p ⟨ρ⟩_{I,2}, ⟨ρ*⟩_{I,q} ≍_q ⟨ρ*⟩_{I,2} for I inside some J_i, and
⟨ρ*⟩_{I,q} ≤ C⟨ρ*⟩_{I,2} ≤ CQ^{1/2}⟨ρ⟩*_{I,2} ≤ C'⟨ρ⟩*_{I,p}. The remaining I ∈ 𝓓 are [0,2^{−m}); there, on each J_j ⊂ I, ⟨ρ⟩_{J_j,2}(x)² = Σ_{i≠j}|x^{(i)}|²+Q^{1/2}|x^{(j)}|² ≍_Q |x|² and
⟨ρ*⟩_{J_j,2}(y) ≍_Q |y| (Q^{−1/2} ≤ (G^{−1})_{kk} ≤ Q^{1/2}), so ⟨ρ⟩_{I,p} ≍ |x|, ⟨ρ*⟩_{I,q} ≍ |y|. So (A_{p,q}) holds. The test functions f = D(t)a satisfy ρ_t(f(t)) = ⟨Ga,a⟩^{1/2} for all t in J_i, so the L^p(ρ) ratio is the L² ratio and
T_σ is unbounded on L^p(ρ). ∎

---
## C1. What the condition says — VALID
For a.e. t, ρ_t is an equivalent norm; N = ⟨ρ⟩_{I,p} is an equivalent norm (upper bound: uniform boundedness; lower bound as in C4). log⁻ρ*_t(y) is integrable since ρ*_t(y) ≥ |y|²/ρ_t(y); log⁺dist(x,G;ρ_t) ≤ log⁺ρ_t(x) is integrable; distances are
measurable (countable dense subsets of G). So all geometric means make sense.

**(i)** *Hyperplanes.* If G = y^⊥, dist(x,G;ρ) = |⟨x,y⟩|/ρ*(y) for every equivalent norm. So the distance inequality for G = y^⊥ is |⟨x,y⟩|/N*(y) ≤ C|⟨x,y⟩|/⟨ρ*⟩_{I,0}(y), which is the strong inequality for y. This proves "⇐" and
"⇒" for hyperplanes. *General G, x ∉ G.* Hahn–Banach for N: there is y ⊥ G, N*(y) = 1, ⟨x,y⟩ = dist(x,G;N). For all t and g ∈ G, ⟨x,y⟩ = ⟨x−g,y⟩ ≤ ρ_t(x−g)ρ*_t(y), so dist(x,G;ρ_t) ≥ ⟨x,y⟩/ρ*_t(y) and
exp⟨log dist(x,G;ρ_t)⟩_I ≥ ⟨x,y⟩/⟨ρ*⟩_{I,0}(y) ≥ ⟨x,y⟩/C = dist(x,G;N)/C. ∎
**(ii)** G = {0}: N(x) ≤ C exp⟨log ρ_t(x)⟩_I. For ρ*_t(y)^{−p}: let ⟨x,y⟩ = 1, G = y^⊥. For g ∈ G, 1/ρ*_t(y) = dist(x,G;ρ_t) ≤ ρ_t(x−g); take L^p averages and the infimum over g:
⟨ρ*_t(y)^{−p}⟩_I^{1/p} ≤ dist(x,G;N) ≤ C exp⟨log dist(x,G;ρ_t)⟩_I = C exp⟨−log ρ*_t(y)⟩_I. ∎
**(iii)** Let ⟨u⟩_I ≤ A exp⟨log u⟩_I for all dyadic subintervals (enough in both cases of 𝓘; for a general interval use its own dyadic grid).
*Fact 1:* ⟨u⟩_{I'} ≥ (2A²)^{−1}⟨u⟩_I for a child I' (since ⟨u⟩_I² ≤ A²⟨u⟩_{I_+}⟨u⟩_{I_−} and ⟨u⟩_{I_±} ≤ 2⟨u⟩_I).
*Fact 2:* if ⟨u⟩_I = 1, then ⟨log⁺(1/u)⟩_I ≤ log A + ⟨log⁺u⟩_I ≤ 1+log A; so |{t∈I: u ≥ ϵ⟨u⟩_I}| ≥ |I|/2 for ϵ = e^{−2(1+log A)}.
*Reverse Hölder.* For λ > ⟨u⟩_I let J_i be the maximal dyadic intervals with ⟨u⟩_{J_i} > λ. Then ∫_{I∩{u>λ}}u ≤ Σ∫_{J_i}u ≤ 2λΣ|J_i| ≤ 4λ|{t∈I: u ≥ ϵλ}|. Multiply by sλ^{s−1}, integrate over ⟨u⟩_I < λ < k:
∫_Iu(min(u,k)^s−⟨u⟩_I^s)_+ ≤ (4s/(1+s))ϵ^{−1−s}∫_Iu min(u,k)^s; for s = s(A) small the right side is absorbed; k → ∞: ⟨u^{1+s}⟩_I ≤ 2⟨u⟩_I^{1+s}. With u = ρ_t(x)^p this is the first statement.
*Negative powers.* Let ⟨u⟩_I = 1, and let J_i be the maximal dyadic intervals with ⟨u⟩_{J_i} < ϵ_1. By Jensen log(1/ϵ_1)Σ|J_i| ≤ Σ∫_{J_i}log(1/u) ≤ ∫_Ilog⁺(1/u) ≤ (1+log A)|I|, so Σ|J_i| ≤ |I|/2 for suitable ϵ_1(A), and ⟨u⟩_{J_i} ≥ ϵ_1/(2A²) by Fact 1.
Iterating, |{t∈I: u < (ϵ_1/2A²)^k⟨u⟩_I}| ≤ 2^{−k}|I|. So ⟨u^{−κ}⟩_I ≤ C⟨u⟩_I^{−κ} for some κ(A) > 0. For u = ρ*_t(y)^{−p}: ⟨ρ*_t(y)^{pκ}⟩_I^{1/(pκ)} ≤ C⟨ρ*_t(y)^{−p}⟩_I^{−1/p} ≤ C exp⟨log ρ*_t(y)⟩_I ≤ C C_0⟨ρ⟩*_{I,p}(y) (Jensen; C_0 the strong constant). ∎
**(iv)** (A_{p,q}) ⇒ ⟨ρ*⟩_{I,0} ≤ ⟨ρ*⟩_{I,q} ≤ C⟨ρ⟩*_{I,p}; dualizing, ⟨ρ⟩_{I,p} ≤ C⟨ρ*⟩*_{I,q}, hence ⟨ρ⟩_{I,0} ≤ C⟨ρ*⟩*_{I,q}. Conversely, (ii) with G = {0} for ρ* gives ⟨ρ*⟩_{I,q}(y) ≤ C'exp⟨log ρ*_t(y)⟩_I ≤ C'C⟨ρ⟩*_{I,p}(y). ∎
**(v)** E = ℝ² or ℂ², e(t) = (cos πt, sin πt), W_ϵ(t) = e(t)⊗e(t)+ϵ. ⟨W_ϵ(t)x,x⟩ = c_0+c_1f(t), c_0,c_1 ≥ 0, f(t) = sin²(π(t−t_0)) (a function A+B cos(2πt−τ) with A ≥ |B|). The geometric mean is superadditive, so it is enough that ⟨f⟩_I ≤ Q_0 exp⟨log f⟩_I
for all intervals I and t_0. If |I| ≥ 1, ⟨log f⟩_I ≥ 2∫_0^1log f = −4 log 2 and f ≤ 1. If |I| < 1, f ≍ d², d(t) = dist(t,t_0+ℤ); let M = max_Id; I has ≤ 2 break points of d inside, so M ≥ |I|/3; if |I| < M/2 then d ≥ M/2 on I; otherwise
|{t∈I: d < Me^{−s}}| ≤ 4Me^{−s} ≤ 8|I|e^{−s} (at most two zeros are relevant), so ⟨log(M/d)⟩_I ≤ 8. So the uniform scalar A_∞ constant of W_ϵ over all intervals is bounded by an absolute constant. But ⟨W_ϵ⟩_{[0,1]} = 1/2+ϵ,
⟨W_ϵ^{−1}(t)y,y⟩ ≥ ϵ^{−1}sin²(πt−θ_y) for real unit y, so the strong (A_{2,0}) constant is ≥ (1/2)^{1/2}·ϵ^{−1/2}exp∫_0^1log|sin πt|dt = 2^{−3/2}ϵ^{−1/2} → ∞. ∎

---
## C2. Estimates without the dimension — VALID
**RH ⇒ both estimates.** Let ⟨ρ⟩_{I,p(1+s)} ≤ C_1⟨ρ⟩_{I,p} and let r < q be the exponent conjugate to p(1+s). |⟨⟨g⟩_I,x⟩| ≤ ⟨ρ*_t(g)ρ_t(x)⟩_I ≤ ⟨ρ*_t(g)^r⟩_I^{1/r}C_1⟨ρ⟩_{I,p}(x), i.e.
(4)  ⟨ρ⟩*_{I,p}(⟨g⟩_I) ≤ C_1⟨ρ*_t(g)^r⟩_I^{1/r}.
The dyadic maximal theorem in L^{q/r} and the scalar Carleson embedding theorem in L^{q/r} (q/r > 1) applied to ρ*_t(g)^r give the two estimates. Under strong (A_{p,0}) RH holds by C1(iii). ∎
**Conversely.** The maximal estimate implies the Carleson estimate: Σβ_Ia_I^q = ∫_0^∞qλ^{q−1}Σ_{a_I>λ}β_Idλ ≤ ∫(sup_{I∋t}a_I)^qdt (on finite subfamilies the maximal intervals with a_I > λ are disjoint). Assume the Carleson estimate. Fix x, u = ρ_t(x)^p; let y_t satisfy
⟨x,y_t⟩ = ρ_t(x), ρ*_t(y_t) = 1 (y_t = W^{2/p}x/ρ_t(x)), J dyadic, g = 1_Ju^{1/q}y_t. Then ∫ρ*_t(g)^q = u(J) and for I ⊂ J, ⟨ρ⟩*_{I,p}(⟨g⟩_I) ≥ ⟨u^{1/q}u^{1/p}⟩_I/⟨u⟩_I^{1/p} = ⟨u⟩_I^{1/q}. So Σ_{I⊂J}β_I⟨u⟩_I ≤ C_3u(J) for every
Carleson sequence. Stopping intervals: 𝓢_0 = {J}, 𝓢_{k+1} = maximal dyadic I ⊂ S ∈ 𝓢_k with ⟨u⟩_I > 2⟨u⟩_S; Ω_k = ∪𝓢_k. |Ω_{k+1}∩S| ≤ |S|/2, so β_S = |S|/2 is a Carleson sequence and Σ_{k≥j}u(Ω_k∩S) ≤ 2C_3u(S) for S ∈ 𝓢_j. The sets
decrease, so u(Ω_{j+K}∩S) ≤ u(S)/2 for K ≥ 4C_3, and u(Ω_{jK}) ≤ 2^{−j}u(J). On Ω_k∖Ω_{k+1}, u ≤ 2·4^k⟨u⟩_J a.e. So ∫_Ju^{1+s} ≤ Σ_k(2·4^k⟨u⟩_J)^su(Ω_k) ≤ C⟨u⟩_J^su(J) if 4^{sK} < 2. This is RH with constants independent of x. ∎

---
## C6. All intervals; Hilbert transform — VALID
Let G be the n×n Gram matrix of 5.4 (N = n), λ_k = (−1)^kM^{k+1} (0 ≤ k < n), D(t) = diag(e^{iλ_kt}), W(t) = D(t)GD(t)* (complex matrices; for real scalars take the 2n×2n realification). W, W^{−1} are bounded.
**A_2 over all intervals.** Fix I, |I| = ℓ, centre t_I, D_I = D(t_I). D_I*⟨W⟩_ID_I = (ς_{jk}G_{jk}), ς_{jk} = sinc((λ_j−λ_k)ℓ/2), sinc x = sin x/x. There is an index n_0 with |λ_k|ℓ ≤ M^{−1/2} for k < n_0 and |λ_k|ℓ ≥ M^{1/2} for k > n_0 (n_0 may be −1 or n; the
number M^{k+1}ℓ lies in (M^{−1/2},M^{1/2}) for at most one k). Then ς_{jk} = 1+O(M^{−1}) for j,k < n_0; ς_{jk} = O(M^{−1/2}) for j ≠ k, max(j,k) > n_0; ς_{jn_0} = ς_0+O(M^{−1/2}) for j < n_0, ς_0 = sinc(λ_{n_0}ℓ/2) ∈ [−1,1]. Let
𝒢 = G_{<n_0,<n_0} ⊕ diag(G_{kk})_{k≥n_0}. Up to an error O_{n,β}(M^{−1/2}), D_I*⟨W⟩_ID_I is 𝒢 with the additional entries ς_0G_{jn_0}, ς_0G_{n_0j} (j < n_0), and by (1) these add at most ρ𝒢. So for M ≥ M(n,β,ϵ): ⟨W⟩_I ≤ (1+ϵ)(1+ρ)D_I𝒢D_I*. The dual basis has Gram
matrix G^{−1} and partial sum projections P_m^*, so (1) holds for it with the same ρ and ⟨W^{−1}⟩_I ≤ (1+ϵ)(1+ρ)D_I𝒢'D_I*, 𝒢' = (G^{−1})_{<n_0,<n_0} ⊕ diag((G^{−1})_{kk})_{k≥n_0} ≤ Q𝒢^{−1} by (i), (ii) of C4(b), Q = 1/(1−ρ²). Hence
⟨W^{−1}⟩_I ≤ (1+ϵ)²(1+ρ)²(1−ρ²)^{−1}⟨W⟩_I^{−1} = (1+ϵ)²((1+ρ)/(1−ρ))⟨W⟩_I^{−1}. This is the claimed Q_β; Q_β → 1 as β, ϵ → 0, so every bound > 1 on the A_2 constant allows some β > 0. ∎
**Lower bound for H.** Let χ ∈ 𝒮(ℝ) have Fourier transform supported in [−1,1], R > 1/M, f = χ(t/R)D(t)a. Then Hf = χ(t/R)D(t)(−i sgn(λ_k)a_k)_k exactly, and |W^{1/2}f|² = |χ(t/R)|²⟨Ga,a⟩. So ‖H‖² ≥ sup_a⟨Gσa,σa⟩/⟨Ga,a⟩, σ_k = (−1)^k. With A(z) = Σ(−1)^ka_kz^k this is
sup_A∫|A|²w dm/∫|A|²w^{−1}dm over polynomials of degree < n. Take A = (1+z)B, B a polynomial of degree ≤ n−2, ∫|A|²dm = 1. By Jensen ∫|A|²w^{−1} = ∫|A|²(tan²(t/2))^{β/2} ≤ (∫|A|²tan²(t/2))^{β/2} = (∫|1−z|²|B|²)^{β/2}. The Toeplitz matrices of
|1∓z|² = 2∓2cos t of size n−1 have common eigenvectors with eigenvalues 2∓2cos(πj/n), so B can be chosen with ∫|1−z|²|B|² = tan²(π/2n)∫|1+z|²|B|² = tan²(π/2n). So ∫|A|²w^{−1} ≤ tan^β(π/2n), and ∫|A|²w ≥ (∫|A|²w^{−1})^{−1}. Therefore
‖H‖ ≥ cot^β(π/2n) ≥ (n/π)^β ≥ n^β/π (tan x ≤ 2x on [0,π/4], n ≥ 2). ∎ (The same A gives ‖T_σ‖ ≥ (N/π)^β in C4(b).)

---
## C3. Strong (A_{2,0}) alone
**K_N(W) ≤ N — VALID.** c_I(φ) = ⟨hφ⟩_I with h = 1_{I_+}−1_{I_−}; by (3) each generation contributes at most ∫|W^{−1/2}φ|². ∎
**The exponent β(C²) cannot be improved, even for W and W^{−1} together — VALID.** Take Q = C² in C4(b) (or the single weight C4(c)): an A_2 constant ≤ C² gives ⟨ρ*⟩_{I,0} ≤ ⟨ρ*⟩_{I,2} ≤ C⟨ρ⟩*_{I,2} and the same for W^{−1}. ∎
**(b) — VALID.** G = 1+𝟏⊗𝟏 on ℝ^N, W = D(t)GD(t), D as in C4(b). ⟨W(t)x,x⟩ = |x|²+|Σr_k(t)x_k|² =: u. On I, gen I = n, let s = Σ_{k<n}r_kx_k (constant on I), ξ = Σ_{k≥n}r_kx_k, 𝔼_I|ξ|² ≤ |x|². ⟨u⟩_I ≤ |s|²+2|x|². If |s| ≤ 2|x|, u ≥ |x|² gives ratio ≤ 6. If
|s| > 2|x|, then p = P(|ξ| > |s|/2) ≤ 4|x|²/|s|², and u ≥ |s|²/4 off this event, u ≥ |x|² on it: 𝔼_Ilog u ≥ log(|s|²/4) − p log(|s|²/4|x|²) ≥ log(|s|²/4) − 1/e, as p ≤ 4|x|²/|s|² ≤ 1 and τ log(1/τ) ≤ 1/e; ratio ≤ 6e^{1/e}. So the uniform scalar A_∞ constant is ≤ 9.
With φ = D(t)𝟏: c_I(φ) = u_n, |⟨W⟩_I^{−1/2}u_n|² = 1/G_{nn} = 1/2, ∫|W^{−1/2}φ|² = ⟨G^{−1}𝟏,𝟏⟩ = N/(N+1). So K_N(W) ≥ (N/2)(N+1)/N = (N+1)/2. ∎
**Upper bound K_N(W) ≤ C_εN^{β(C²)+ε} under strong (A_{2,0}) alone — VALID (3.6 condensed).** Plan: reduction to counting steps (3.2); too many steps force arithmetic growth of a past vector, by C5 (3.3); many separated scales turn the geometric mean of the strong condition into the arithmetic mean (3.4); a first power saving (3.5); choice of a point at which many scales fail (3.6).

### 3.1 Tools (strong (A_{2,0}) with constant C; ‖u‖_I = |⟨W⟩_I^{−1/2}u|; I ranges over 𝓓; all partitions are by stopping times; E_I, P_I = average, probability on I)
(f1) ‖⟨ψ⟩_I‖_I² ≤ E_I‖ψ‖_π² for ψ constant on the intervals of a partition π of I (apply (3) to the weight stopped at π).
(f2) 0 ≤ E_I log‖u‖_π² − log‖u‖_I² ≤ log C² and E_I‖u‖_π^{−2} ≤ ‖u‖_I^{−2} for u ∈ E. *Proof.* ‖u‖_I^{−2} = min{⟨⟨W⟩_Ix,x⟩: ⟨x,u⟩ = 1} is concave in W: this is the second statement, and with Jensen the lower bound of the first.
Upper bound: log‖u‖²_{I'} ≤ ⟨log|W^{−1/2}u|²⟩_{I'} by the same argument; average and use the strong condition. In particular stopped weights satisfy the strong condition with the same C.
(f3) P_I(sup_{I'⊂I, I'∋t}‖u‖²_{I'} > λ‖u‖²_I) ≤ C_2λ^{−δ} (C1(iii), ‖u‖_{I'}^{2κ} ≤ ⟨|W^{−1/2}u|^{2κ}⟩_{I'} and the maximal theorem). (f4) ½‖u‖_I² ≤ ‖u‖²_{I_±} ≤ 2C⁴‖u‖_I² (⟨W⟩_{I_±} ≤ 2⟨W⟩_I and (f2)).
(f5) *Small drift.* If p ⊃ t-intervals of a partition π and E_p log‖v‖_π² − log‖v‖_p² ≤ δ, then with probability ≥ 1−δ/h(η_1), h(x) = e^{−x}−1+x, one has |log‖v‖_n² − log‖v‖_p²| ≤ η_1 for all n between p and π.
*Proof.* Stop at the first violation σ; by (f2) E_ph(L_σ) ≤ δ for L = log‖v‖² − log‖v‖_p². ∎

### 3.2 Reduction to counting
Let n(A) be the supremum of E_J#{I ∋ t: ‖c_I(φ)‖_I ≥ 1} over all finite dyadic models (W with strong constant C, φ) on intervals J with ‖φ_I−φ_J‖_I ≤ A for all I (φ_I = ⟨φ⟩_I).
**Proposition.** If n(A) ≤ C_DA^D for some D > 2 and all A ≥ 1, then K_N(W) ≤ C'N^{1−2/D} for all W with strong constant C. (1−2/D > β(C²) if and only if D > 2/(1−β(C²)).)
*Proof.* (α) Let ‖φ_I‖_I ≤ 1 for all I ⊂ J. Stop when ‖φ_J‖_I > Λ_0; by (f3) this has probability ≤ 1/4 for a constant Λ_0, and up to and at the stopping time ‖φ_I−φ_J‖_I ≤ A_1 (f4). Restart at the stopping intervals. By scaling, the expected number of I with
2^{−j−1} ≤ ‖c_I‖_I < 2^{−j} is ≤ (4/3)n(2^{j+1}A_1) ≤ C2^{jD}, and it is ≤ N if only N generations are used. As ‖c_I‖_I ≤ 2^{1/2}, E_JΣ_{gen<N}‖c_I‖_I²1_I ≤ CΣ_{j≥−1}4^{−j}min(N,2^{jD}) ≤ C'N^{1−2/D}.
(β) General φ, constant on generation N (replace W, φ by their conditional expectations; by (f1) the right side of the inequality defining K_N does not increase). Let F = |W^{−1/2}φ|^r, r < 2 from (4) (p = q = 2). From S pass to the maximal S' ⊂ S with ⟨F⟩_{S'} > 4⟨F⟩_S; they
cover ≤ |S|/4. By (4), ‖φ_I‖_I ≤ C_1(8⟨F⟩_S)^{1/r} on the tree between S and the S', so by (α) this tree contributes ≤ C''N^{1−2/D}|S|⟨F⟩_S^{2/r}. The stopping intervals are sparse, so Σ_S|S|⟨F⟩_S^{2/r} ≤ C∫(MF)^{2/r} ≤ C∫|W^{−1/2}φ|². ∎
So only typical behaviour counts: events of small probability are absorbed by restarting.

### 3.3 Lemma F (too many steps force arithmetic growth of a past vector)
Let S = T_0 ≤ T_1 ≤ … ≤ T_M be stopping times on S, ‖φ_I−φ_S‖_I ≤ B for all I ⊂ S up to T_M, x_k = φ_{T_{k+1}}−φ_{T_k}, e = Σ_{k<M}P_S(‖φ_I−φ_{T_k}‖_I ≥ 1 for some I between T_k and T_{k+1}), and Q_2 > 1. If (3/4)e > 4Q_2C_{Q_2}M^{β(Q_2)}(B²+1) (C_Q from Theorem 5.2), then there are k_0 < M, a ∈ ℝ^{k_0}, |a| = 1, and
a stopping time τ ≤ T_M such that v = Σ_{k<k_0}a_kx_k (known at T = T_{k_0}) satisfies, with P_S-probability ≥ p_0: T < τ, E_T‖v‖_τ² ≥ Q_2‖v‖_T², ‖v‖_T² ≥ c_2 and ‖v‖_τ² ≤ Λ_1‖v‖_T². Here p_0, c_2, Λ_1 depend only on C, Q_2, B, M, e.
*Proof.* Let F_k = span{φ_{T_i}−φ_S: i ≤ k} and let τ be the first interval I on which ‖·‖_I² ≤ Λ_2‖·‖²_{T_k} fails on F_k for some k with T_k before I (τ = T_M if there is none). Using an orthonormal basis of F_k and (f3), P_S(τ < T_M) ≤ M²C_2(Λ_2/M)^{−δ} ≤ e/(4M) for suitable Λ_2; by (f4) ‖·‖_τ² ≤ Λ_1‖·‖²_{T_k}
on F_k, Λ_1 = 2C⁴Λ_2. Put x_k^τ = φ_{T_{k+1}∧τ}−φ_{T_k∧τ} and |||a|||² = E_S‖Σa_kx_k^τ‖_τ²+|a|²/M on ℝ^M. Assume (∗): |||a|||² ≤ Q_2(E_S‖Σa_kx_k^τ‖²_{T_{k_0}∧τ}+|a|²/M) for all k_0 and all a supported in [0,k_0). For b supported in [k_0,M), Σb_kx_k^τ has
conditional mean 0 at T_{k_0}∧τ, so (f1) gives |||a|||² ≤ Q_2|||a+b|||²: the partial sum projections of (ℝ^M,|||·|||) have norm² ≤ Q_2, and Corollary 5.3 gives Σ|||e_k|||² ≤ 4Q_2C_{Q_2}M^{β(Q_2)}|||𝟏|||² ≤ 4Q_2C_{Q_2}M^{β(Q_2)}(B²+1). Let I_k be the first I between T_k and T_{k+1} with ‖φ_I−φ_{T_k}‖_I ≥ 1. On {I_k exists, I_k ≤ τ} the conditional mean of x_k^τ at I_k is φ_{I_k}−φ_{T_k}, so by (f1) |||e_k|||² ≥ P_S(I_k exists, I_k ≤ τ), and the
left side is ≥ e−MP_S(τ<T_M) ≥ 3e/4: contradiction. (So excursions between the times T_k count, although x_k itself may be small.) So (∗) fails for some k_0, a, |a| = 1; both sides agree on {τ ≤ T_{k_0}} up to the factor Q_2 ≥ 1, so E_S[1_{T<τ}Z] ≥ (Q_2−1)/M, Z = E_T‖v‖_τ²−Q_2‖v‖_T². Since Z ≤ Λ_4(C,B,M,Λ_2), P_S(T<τ, Z ≥ (Q_2−1)/2M) ≥ (Q_2−1)/(2MΛ_4) = p_0, and there
‖v‖_T² ≥ E_T‖v‖_τ²/Λ_1 ≥ c_2. ∎ (Truncation at τ means that no arithmetic mean of an unbounded quantity is used.)

### 3.4 Lemma L (many separated scales turn the geometric mean into the arithmetic mean)
**Lemma L.** Let Q_1 > C², Λ ≥ 1. There are ℓ_0 and η > 0, depending only on C, Q_1, Λ, such that for ℓ ≥ ℓ_0 there are no interval p, v_1,…,v_ℓ ∈ E and stopping times p = t_0 ≤ t_1 ≤ … ≤ t_ℓ with (Y_s = min(‖v_s‖²_{t_s},Λ), X_s(n) = E_nY_s)
(a) ‖v_s‖_p = 1, Σ_{s≠s'}|⟨⟨W⟩_p^{−1}v_s,v_{s'}⟩|² ≤ ηℓ²;  (b) E_pY_s ≥ Q_1 for all s;
(c) Σ_s{E_plog‖v_s‖²_{t_{s−1}} + E_p[log‖v_s‖²_{t_ℓ}−log‖v_s‖²_{t_s}] + E_p|X_s(t_{s−1})−X_s(p)|²} ≤ ηℓ (v_s changes only in its own window (t_{s−1},t_s]).
*Proof.* Let g_s be independent real standard Gaussians, U = Σg_sv_s. By (f2) and Jensen, E_gE_plog‖U‖²_{t_ℓ} ≤ log C²+E_glog‖U‖_p² ≤ log C²+log ℓ. We show that the left side is ≥ log Q_1+log ℓ−o(1).
*Stable indices.* Let 𝓢(t) be the set of s such that |log‖v_s‖_n²| ≤ η_1 for p ≥ n ≥ t_{s−1} (n runs from p to t_{s−1}), |log‖v_s‖_n²−log‖v_s‖²_{t_s}| ≤ η_1 for n from t_s to t_ℓ, and |X_s(t_{s−1})−X_s(p)| ≤ η_1. By (f5), Chebyshev and (c), E_p#𝓢^c ≤ η(2/h(η_1)+η_1^{−2})ℓ.
*Trace.* For s ∈ 𝓢 let v'_s = κ_sv_s, κ_s ≤ 1, ‖v'_s‖²_{t_ℓ} = min(‖v_s‖²_{t_ℓ},Λ) ≥ e^{−η_1}Y_s. The variables Y_s−X_s(t_{s−1}) are orthogonal and bounded by Λ, so 𝒯 = Σ_{s∈𝓢}‖v'_s‖²_{t_ℓ} ≥ e^{−η_1}(Q_1ℓ−𝓔), E_p|𝓔| ≤ Λℓ^{1/2}+η^{1/2}ℓ+ΛE_p#𝓢^c.
*Inner products.* If v is known at n_1 and z = ⟨W⟩_{n_1}^{−1}v, then for v' known at n_2: ⟨v',v⟩_{n_2}−⟨v',z⟩ = ⟨v',⟨W⟩_{n_2}^{−1}v−z⟩ is at most ‖v'‖_{n_2}Δ, Δ² = ‖v‖²_{n_2}−2‖v‖²_{n_1}+⟨⟨W⟩_{n_2}z,z⟩, and the last term is a martingale with mean ‖v‖²_{n_1}; hence on the event G = {‖v‖² changes by at most
the factor e^{±η_1}}: E[1_GΔ²] ≤ (2η_1+P(G^c))‖v‖²_{n_1}. For s < s' use this from p to t_s with v = v_{s'} (stable there), then from t_s to t_ℓ with v = v_s (stable there). Since κ_s‖v_s‖_{t_s} ≤ 2Λ^{1/2} on 𝓢, E_pΣ_{s≠s'∈𝓢}|⟨v'_s,v'_{s'}⟩_{t_ℓ}|² ≤ C'Λ²ℓ²(η+η_1+η/h(η_1)).
*End.* For fixed t, Σ_{𝓢}v'_s⊗v'_s ≤ Σv_s⊗v_s, so by Anderson's inequality E_glog‖U‖²_{t_ℓ} ≥ E_glog‖Σ_{𝓢}g_sv'_s‖²_{t_ℓ} ≥ log 𝒯−ω(tr Σ²/𝒯²), Σ the covariance, ω(0+) = 0. Choose η_1, then η small, then ℓ large: outside an event of P_p-probability ≤ η_2 this is ≥ log ℓ+log Q_1−η_2. On the exceptional event use
E_glog‖U‖²_{t_ℓ} ≥ log Σ_s‖v_s‖²_{t_ℓ}−c_0 ≥ log ℓ+ℓ^{−1}Σ_slog‖v_s‖²_{t_ℓ}−c_0 and E_p(log⁻‖v_s‖²_{t_ℓ})² ≤ C (from E_p‖v_s‖_{t_ℓ}^{−2} ≤ 1). Together the left side is ≥ log ℓ+log Q_1−η_3 with η_3 < log(Q_1/C²): contradiction. ∎
*Remark.* Of (c) only E_p#𝓢^c ≤ ηℓ is used; call this (c').

### 3.5 A power saving from strong (A_{2,0}) alone (weaker exponent, complete proof)
**Theorem 3.5.** For every C there are ε_0(C) > 0 and C' = C'(C) with K_N(W) ≤ C'N^{1−ε_0} for every W with strong (A_{2,0}) constant C on 𝓓, in every dimension.

**Lemma B.** For C, ε, c > 0 there is M_0 such that: if ϱ_0 ≤ ϱ_1 ≤ … ≤ ϱ_M are stopping times on J in a model with constant C, ‖φ_{ϱ_k}‖_{ϱ_k} ≤ 1 for all k, and P_J(‖φ_{ϱ_{k+1}}−φ_{ϱ_k}‖_{ϱ_{k+1}} ≥ ε) ≥ c for all k < M, then M ≤ M_0(C,ε,c).
*Proof.* Write W_k = ⟨W⟩_{ϱ_k}, ‖·‖_k = ‖·‖_{ϱ_k}, E = E_J. "Likely" means: outside an event whose probability tends to 0 with the small parameters.
*1. φ is almost W_kz.* α_k = E‖φ_{ϱ_k}‖_k² ∈ [0,1] is nondecreasing. For z = W_k^{−1}φ_{ϱ_k} and l ≥ k, expanding the square and using that φ and W are martingales, E‖φ_{ϱ_l}−W_lz‖_l² = α_l−α_k. So (M large) there is a stretch of M' indices starting at some k with α_l−α_k ≤ δ_1 on it. Fix this z and put
y_l = W_lz, w_l = ⟨W_lz,z⟩ = ‖y_l‖_l² (a positive martingale, Ew_l ≤ 1). For i ≤ l: ⟨y_i,z⟩ = w_i, hence **⟨y_i,y_l⟩_l = ⟨W_l^{−1}y_i,W_lz⟩ = w_i exactly**.
*2. w is almost constant.* On {z = 0} all y_l vanish, so by step 1 and (f3) steps ≥ ε are unlikely there; we argue on {z ≠ 0}. By C1(ii) (p = 2, x = z) E_{ϱ_k}log w_l is nonincreasing in l and drops by at most log C². So there is a stretch of M'' indices (M' ≥ M''(1+log C²)/δ_2) on which it drops by ≤ δ_2 in the mean; as w is a martingale, optional stopping with e^x−1−x gives: likely, w_l = e^{±η}ŵ on the whole stretch, ŵ = its first value, and likely ŵ ≤ Λ_0.
*3. Ages.* Let b(h) be the average over i in the stretch of E[log‖y_i‖²_{i+h}−log‖y_i‖_i²]. By (f2) b is nondecreasing with values in [0,log C²]. Fix an integer r. For δ_3 > 0 there is h_1 = r^j, j ≤ J(δ_3,C), with b(rh_1)−b(h_1) ≤ δ_3. So for a suitable κ the indices k_i = κ+ih_1, i = 0,…,r−1, satisfy
Σ_{i≤r−2}E[log‖y_{k_i}‖²_{k_{r−1}}−log‖y_{k_i}‖²_{k_{i+1}}] ≤ 2rδ_3 (average over κ). By (f5), for δ_3 ≤ δ_3(r,η), likely each ‖y_{k_i}‖², i ≤ r−2, changes at most by the factor e^{±η} from ϱ_{k_{i+1}} to ϱ_{k_{r−1}}. We also keep, for s = r−2, the hypothesis P(‖φ_{ϱ_{k_s+1}}−φ_{ϱ_{k_s}}‖ ≥ ε) ≥ c.
*4. Gram matrix.* Let i < j ≤ s. At time ϱ_{k_j}, ⟨y_{k_i},y_{k_j}⟩ = w_{k_i}. From then on y_{k_i} is stable, so by the inner product estimate in the proof of Lemma L, likely ⟨y_{k_i},y_{k_j}⟩_n = w_{k_i}+O(η_1Λ_1ŵ) for n = ϱ_{k_s} and n = ϱ_{k_s+1}, for all pairs with ‖y_{k_i}‖²,‖y_{k_j}‖² ≤ Λ_1ŵ at these times, where η_1 → 0 with η, δ_3.
By (f3) the expected proportion of i < s with ‖y_{k_i}‖²_{k_s} > Λ_1ŵ e^{−1} is ≤ C_3Λ_1^{−δ}. Let 𝒜 be the set of the remaining i < s for which the inner products with all other remaining indices are as stated at ϱ_{k_s}; 𝒜 is known at ϱ_{k_s} and likely |𝒜| ≥ r/2 (Λ_1 = Λ_1(C) fixed large, exceptional probability ≤ c/10).
*5. Contradiction.* Let ψ = |𝒜|^{−1}Σ_{i∈𝒜}y_{k_i}, u = y_{k_s}−ψ, both known at ϱ_{k_s}. There
‖u‖²_{k_s} = w_{k_s}−2|𝒜|^{−1}Σ_{𝒜}w_{k_i}+‖ψ‖²_{k_s} ≤ ŵ(1−2+1+Λ_1/|𝒜|+O(η+η_1Λ_1)) ≤ ŵ(2Λ_1/r+O(η+η_1Λ_1)).
At n = ϱ_{k_s+1}: ‖y_{k_s+1}−y_{k_s}‖_n² = w_{k_s+1}−2w_{k_s}+‖y_{k_s}‖_n², and by step 1 and (f3) the left side is ≥ ε²/4 with probability ≥ c−(likely errors). So then ‖y_{k_s}‖_n² ≥ ŵ(1−O(η))+ε²/4. Also ⟨ψ,y_{k_s+1}⟩_n = ⟨ψ,z⟩ = |𝒜|^{−1}Σw_{k_i}, so by Cauchy–Schwarz ‖ψ‖_n² ≥ ŵ(1−O(η)); and
⟨y_{k_s},ψ⟩_n = ŵ(1+O(η+η_1Λ_1)). Hence ‖u‖_n² ≥ ε²/4−ŵO(η+η_1Λ_1) with probability ≥ c/2. But by (f3) ‖u‖_n² ≤ Λ_2‖u‖²_{k_s} with probability ≥ 1−c/10 for some Λ_2(C,c). With ŵ ≤ Λ_0 this gives ε²/4 ≤ Λ_0(1+Λ_2)(2Λ_1/r+O(η+η_1Λ_1)) on an event of positive probability. Choose
Λ_0,Λ_1,Λ_2, then r, then η, δ_3, δ_2, δ_1 small: contradiction if M ≥ M_0. (No arithmetic mean of a later norm of a fixed vector was used.) ∎

*Proof of Theorem 3.5.* A chain is a sequence of stopping times with ‖φ_{ϱ_{k+1}}−φ_{ϱ_k}‖_{ϱ_{k+1}} ≥ 1 as long as the terms exist (terms that do not exist are set equal to the terminal interval). Let N(A) be the supremum of the expected length of chains over all models with ‖φ_I−x_0‖_I ≤ A for all I and some x_0 ∈ E.
Lemma B for (φ−x_0)/A on any starting interval, ε = 1/A, c = 1/2, shows that the length exceeds M_0(C,1/A,1/2)+1 with probability ≤ 1/2 from every start; so N(A) ≤ 2(M_0+2) < ∞.
*Submultiplicativity:* N(AB) ≤ 2(N(A)+1)(N(B)+2). Given a chain in a model with ‖φ_I−x_0‖_I ≤ AB, let σ_0 be the start and σ_{k+1} the first interval I after σ_k with ‖φ_I−φ_{σ_k}‖_I ≥ B. (σ_k), divided by B, is a chain in an A-bounded model: expected length ≤ N(A). Between σ_k and σ_{k+1} stop at the first interval that has
an exit among its two children; up to this time ‖φ_I−φ_{σ_k}‖_I < B, so the expected number of chain terms is ≤ N(B)+1; then with probability ≥ 1/2 the next interval is σ_{k+1}, otherwise repeat with the same centre φ_{σ_k}. This also shows
(N1) from every start S, a chain with steps ≥ r has on average at most 2(N(B/r)+2) terms before ‖φ_I−φ_S‖_I ≥ B.
Iterating with B = 2: N(A) ≤ C_6A^{D_*}, D_* = D_*(C) < ∞, w.l.o.g. D_* > 2.
*Conclusion.* If ‖c_I‖_I ≥ 1 for the points I = σ_1,σ_2,… on a path, then with θ = 1/(4C²): from a given term x of a chain, at the next point I either ‖φ_I−φ_x‖_I ≥ θ, or by (f4) ‖φ_{I_±}−φ_x‖_{I_±} ≥ 2^{−1/2}−2^{1/2}C²θ ≥ θ. So n(A) ≤ 2N(A/θ)+2 ≤ C_7A^{D_*}, and 3.2 gives K_N(W) ≤ C'N^{1−2/D_*}. ∎

### 3.6 The sharp exponent (condensed proof)
**Theorem 3.6.** Under strong (A_{2,0}) with constant C on 𝓓: K_N(W) ≤ C_εN^{β(C²)+ε} for all ε > 0, N, dim E.
Let D* < ∞ be the infimum of the D with N(A) = O(A^D). By 3.2 and the last step of 3.5 it is enough that D* ≤ 2/(1−β(C²)). Assume D* > 2/(1−β(C²)) ≥ 2. Fix Q_2 > Q_1 > C² with β(Q_2)+2/D* < 1. "Likely", "for most": up to a proportion that is small with the parameters; norm changes of fixed vectors by large constants are unlikely by (f3).

Order of ideas: extremal processes are regular in the counting clock (REG); Lemma F gives a positive proportion of points p that fail at scale i; shift invariance of the clock and a pigeonhole over scale differences give stability outside the own window; Lemma L gives the contradiction.

**Clock.** Take a model with ‖φ_I−x_0‖_I ≤ A, A large, and a chain (ϱ_k) ("points") of expected length 𝖳 ≥ A^{D*−ε}. For a point p = ϱ_k let p±h = ϱ_{k±h}. Let ⟨F⟩ = 𝖳^{−1}EΣ_kF(ϱ_k). For bounded F, |⟨F(·+h)⟩−⟨F⟩| ≤ 2h‖F‖_∞/𝖳, and points with fewer than h successors have mass ≤ h/𝖳: *shifts by h ≤ 𝖳^{1−ε} are
almost measure preserving*. Scales: h_i = 2^i, i ≤ i_max = (1−2ε)log_2𝖳 ≥ (1−3ε)D*log_2A. "Most (i,p)": counting measure in i, ⟨·⟩ in p. Let d_h(p) = max_{p≤I≤p+h}‖φ_I−φ_p‖_I, l_h = log⁺d_h, Γ(h) = ⟨E_pl_h(p)⟩: nondecreasing, ≤ log A+C.

**(REG)** *For θ > 0 and K ≥ K_θ, if A is large and ε small, then for all but a proportion θ of the (i,p,k), 0 ≤ k < 2^K, h = h_i, h' = 2^{−K}h, on paths:* l_h(p)−l_{h'}(p+kh') ∈ K log 2·[1/D*−θ, 1/D*+θ].
*Proof.* (1) ‖φ_I−φ_{p+kh'}‖_I ≤ ‖φ_I−φ_p‖_I+‖φ_{p+kh'}−φ_p‖_I and (f3) give l_{h'}(p+kh') ≤ l_h(p)+ξ, ξ ≥ 0 with a uniform exponential tail. (2) *Adjacent blocks:* l_h(p) ≤ l_{2h}(p), l_h(p+h) ≤ l_{2h}(p)+ξ, so ⟨E_p|l_h(p+h)−l_h(p)|⟩ ≤ 2(Γ(2h)−Γ(h))+C, which is ≤ C_9 for most i since the increments of Γ sum up to ≤ log A+C. As l_h(p−h) is
known at p, for most (i,p): P_p(|l_h(p)−x(p)| ≤ C'') ≥ 1−θ_2 with x(p) = l_h(p−h) known at p, C'' = C''(θ_2). (3) *Lower bound.* Let θ_2 ≪ θ_4. If for such p a proportion ≥ θ_4 of the (k,path) had l_{h'}(p+kh') ≥ x(p)−κK, then the times p+kh' and the first times of displacement ≥ r = e^{x(p)−κK} in these blocks would contain (choosing successively, as at the end of 3.5, with (f3) for the norm change of the vectors φ_{p+kh'}−φ_x inside a block, c = c(θ_4)) a chain with steps ≥ c r and
≥ (θ_4/2)2^K terms on average before the displacement e^{x(p)+C''} is reached; by (N1) and N(A') ≤ C_{ε'}A'^{D*+ε'} (ε' = ε'(θ) fixed) θ_42^K ≤ C e^{(κK+2C'')(D*+ε')}, which is false for κ < log 2/(D*+2ε') and K large. (4) *Upper bound.* The average over i of Γ(h_i)−Γ(h_{i−K}) is ≤ K(log A+C)/(i_max−K) ≤ K log 2(1+4ε)/D*. So the variable l_h(p)−l_{h'}(p+kh')+ξ ≥ 0 has mean ≤ K log 2(1+4ε)/D*+C and
is ≥ K log 2/(D*+2ε')−C outside a small proportion: by Chebyshev's inequality it is concentrated. ∎

**Failing points.** Let K_0 be large, h = h_i, h'' = 2^{−K_0}h, M = 2^{K_0}. For most (i,S) apply Lemma F to the block from S with the times T_k = S+kh'', stopped (as in 3.5) before the displacement exceeds B = e^{x(S)+C''}. By (REG) d_{h''}(S+kh'') ≥ r_0 = B2^{−K_0(1/D*+θ)}e^{−2C''} for most (k,path). In units r_0: e ≥ 2^{K_0−1},
B/r_0 ≤ C2^{K_0(1/D*+θ)}, and the hypothesis e ≥ C M^{β(Q_2)}((B/r_0)²+1) of Lemma F holds for K_0 large because β(Q_2)+2/D* < 1. So with probability ≥ p_0 the point p = S+k_0h'' *fails*:
V_p = V_p^{(a)} = Σ_{k<k_0}a_k(φ_{p−(k_0−k−1)h''}−φ_{p−(k_0−k)h''}) has E_p‖V_p‖_τ² ≥ Q_2‖V_p‖_p², ‖V_p‖_τ² ≤ Λ_1‖V_p‖_p², τ ≤ p+h, ‖V_p‖_p ≍ r_0. Lowering Q_2 a little, (k_0,a) may be taken from a finite net 𝒩. Since a point p arises from at most M points S, *the failing (i,p) have proportion ≥ p_1 = p_0/2M > 0*; p_0, p_1, Λ_1, M depend only on C, Q_2, D*. The parameters
below are chosen after them.

**Stability.** Let ŝ(p) = exp(h^{−1}Σ_{u<h}x(p−u)); by (2), |log ŝ(p)−x(p)| = O(1) for most p, and |log ŝ(p+q)−log ŝ(p)| ≤ (q/h)·(an average of |l_h(·+h)−l_h|) is small for most p if q ≪ h. The function f(y) = −1/(y+θ_3) is, in terms of t = 1/y, convex and decreasing; as E_n‖V‖_{n'}^{−2} ≤ ‖V‖_n^{−2} by (f2), n ↦ f(‖V‖_n²/ŝ²) is a bounded submartingale for fixed V, and if its mean increases by ≤ δ from a time
where ‖V‖² ≥ c ŝ², then (Bregman distance of the strictly convex function, optional stopping) ‖V‖² likely changes by factors e^{±η_1} only up to the later time.
(S1) *No growth right after p.* Let q = 2^{−2K_1}h. By (REG) and (f3) ‖V_{p+q}−V_p‖_{p+q} ≤ θŝ(p) for most (i,p) and all a ∈ 𝒩. So ⟨E_pf(‖V_p‖²_{p+q}/ŝ(p)²)⟩ is within o(1) of ⟨f(‖V_{p+q}‖²_{p+q}/ŝ(p+q)²)⟩, hence of ⟨f(‖V_p‖_p²/ŝ(p)²)⟩ (shift). So for most (i,p) with ‖V_p‖_p ≥ cŝ(p), V_p is stable from p to p+q.
(S2) *No late growth.* ⟨E_pf(‖V_p‖²_{p+H}/ŝ(p)²)⟩ is nondecreasing in H with values in [−1/θ_3,0]. By pigeonhole over a list K^{(1)} < K^{(2)} < …, K^{(j+1)} = F(K^{(j)}), there are K_1 = K^{(j)}, K_2 = K^{(j+1)} from a bounded list such that for most (i,p), a ∈ 𝒩, V_p is stable from p+2^{K_1}h to p+2^{K_2+K_1}h.
(S3) *Truncated means.* Let H = 2^{K_1}h, Y_p = min(λ‖V_p‖²_{p+H}/ŝ(p)²,Λ), λ in a finite net. By (S1), (S2) E|Y_p−Y_{p+q}|² is small on average, so E_{p+q}Y_p is close to E_{p+q}Y_{p+q} in mean square, and by shift invariance ⟨E_p|E_{p+q}Y_p−E_pY_p|²⟩ = ⟨E_p|E_{p+q}Y_p|²⟩−⟨|E_pY_p|²⟩ is small.
(S4) *Orthogonality.* Let i' ≥ i+3K_1, V' = V'_p the vector of scale i' (any a' ∈ 𝒩), V = V_p of scale i, G = 2^{−2K_1}h_{i'} ≥ 2^{K_1}h_i. Divide the points into blocks [o,o+G) (random offset). By (S1) for scale i', V'_p is close to V'_o and V'_o is stable from o to p, so by the inner product estimate of Lemma L ⟨V_p,V'_p⟩_p = ⟨V_p,z⟩+o(‖V_p‖_pŝ_{i'}), z = ⟨W⟩_o^{−1}V'_o. Now b_n = ⟨φ_n−φ_o,z⟩ is a scalar
martingale; stopped when ‖φ_n−φ_o‖_n exceeds B_o it satisfies E_o|b|² ≤ B_o²‖V'_o‖_o², so by orthogonality of increments the average over p in the block of E|⟨V_p,z⟩|² ≤ |a|²Σ_kE|b_{p−(k_0−k−1)h''}−b_{p−(k_0−k)h''}|² is ≤ C(h_i/G)B_o²‖V'_o‖_o² (stop one generation before an exit, so |b_n| ≤ B_o⟨⟨W⟩_nz,z⟩^{1/2} and the last factor squared has mean ‖V'_o‖_o²). With B_o = e^{x_G(o)+C''} and (REG) B_o ≤ C(G/h_i)^{1/D*+θ}ŝ_i for most p, so
the normalized scalar product squared is ≤ C(h_i/G)^{1−2/D*−2θ} ≤ C2^{−cK_1} on average: small, because D* > 2. This holds for each fixed difference i'−i, for most (i,p).

**End of the proof.** Let the exceptional proportions in (S1)–(S4) be ≤ θ_8 ≪ ηp_1³. Choose at random p, a window of K_2 consecutive scales and a residue class mod 3K_1; let n_max = K_2/3K_1. The expected number of failing scales in the class is ≥ p_1n_max, so it is ≥ p_1n_max/2 with probability ≥ p_1/2; the expected numbers of exceptional scales and of exceptional pairs are ≤ θ_8n_max and ≤ θ_8n_max². So there is
a choice with ℓ ≥ p_1n_max/3 failing scales i_1 < … < i_ℓ in the class, all non-exceptional for (S1)–(S3), and at most ηℓ²/2 exceptional pairs. Let v_s = V_p/‖V_p‖_p for the scale i_s and t_s = p+2^{K_1}h_{i_s}; t_{s−1} ≤ p+2^{−2K_1}h_{i_s}. Then (a) is (S4); (b) holds with Λ = Λ(Λ_1,Q_1,Q_2): E_τmin(‖v_s‖²_{t_s},Λ) ≥ (1−o(1))‖v_s‖_τ² by (f2) (E_τlog)
and (f3); (c') is (S1)–(S3). As F(K_1)/K_1 is as large as we like, ℓ ≥ ℓ_0: this contradicts Lemma L. So D* ≤ 2/(1−β(C²)). ∎
*Order of the parameters:* C, D*, Q_1, Q_2 → θ_2 → K_0, M, p_0, p_1, Λ_1, Λ → η, ℓ_0 (Lemma L) → η_1, θ_3, θ_8, θ → list K^{(j)} → A large, ε small. *Status:* every step above has its reason, but 3.6 is condensed (the proportions "for most" are not tracked with explicit letters); it should be expanded and audited before it is used in a paper.

---
## C7. Literature — VALID as far as searched, with two precisions
Checked by a separate literature pass; "full" = full text read, "abs." = abstract only, "sec." = through another source.
- **Order of ε.** N. Nikolski, *Sublinear dimension growth in the Kreiss matrix theorem*, Algebra i Analiz 25 (2013), no. 3, 3–51; St. Petersburg Math. J. 25 (2014), 361–396 (full). Theorem 3.1: ub ≤ 2mN^{1−ε}, ε = 0.32/b², m = sup of the norms of the single coordinate projections, b = sup of the norms of the interval projections (McCarthy–Schwartz 1965, sec.); Corollary 3.6.8 gives again order 1/b² through
  Gurarii–Gurarii 1971 (sec.); Theorem 4.1: exponentials in L²(|(1−t)/(1+t)|^α) with ub ≥ N^{1−ε}/10, 0 < ε ≤ 2/b. Section 1.2: "it is still unclear whether a sharp value of ε is of the order 1/b(X_N)² … or 1/b(X_N)"; the text leans towards 1/b². C5 gives order 1/b, the opposite of that guess. (An interval projection is a difference of two partial sum projections, so sup‖P_m‖ ≤ b ≤ 2 sup‖P_m‖ and the
  order in b is the same as in C5)
- **After 2014.** Citing works of the 2014 paper: none on ε(b) (titles/abstracts; not all opened). Chalmoukis–Tsikalas–Yakubovich, *Operators with small Kreiss constants*, arXiv:2512.10025 (full): the dependence of ε on the constant is still called not clear. Garrigós–Wojtaszczyk, Indiana Univ. Math. J. 63 (2014) (full) and later papers on conditionality
  constants: no sharp exponent as a function of the basis constant.
- **Precision 1.** The number (2/π)arccos(1/b) and its extremality for *exponential* bases are in print: Kalton–Le Merdy, *Solution of a problem of Peller concerning similarity*, J. Operator Theory 47 (2002), 379–387, (2.3), Theorem 2.4, Lemma 3.3 (full): basis constant = norm of the Riesz projection = sec(πα/2) for |tan(θ/2)|^α. The growth N^{1±α} for power
  weights is in Ansorena, Proc. Roy. Soc. Edinburgh A 153 (2023), Theorem 1.3 (full). So the *lower* half of C5 is a combination of printed facts; examples of order 1/b are in Nikolski's Theorem 4.1 and in Lorist–Meyries–Veraar, arXiv:2608.06272, Proposition 2.1. New as far as found: the upper bound with the sharp exponent for all bases and direct sums.
- **Growth in the dimension.** Gillespie–Pott–Treil–Volberg, J. London Math. Soc. 64 (2001), Theorem 1.1 (preprint version read): sup_σ‖T_σ‖ ≥ a(log n)^{1/2}; J. Operator Theory 52 (2004), Theorem 1.1 (full): ‖H‖ ≥ a log n, A_2 constants bounded in n. arXiv:2604.18303, Theorem 10.1 with Theorem 9.5 (full): unbounded H in infinite dimensions, quantitative input
  log d. Petermichl–Pott–Reguera, arXiv:1811.05838, Section 5.2 (full), and again Petermichl's 2026 survey: the growth for the matrix weighted Carleson theorem (between log²d and d²) is posed as open. No power lower bound was found (searches through 2026). All these examples use triangular block weights, which reduce to commutators with logarithmic growth.
- **Precision 2.** The same condition is called A_{p,∞} in Volberg, J. Amer. Math. Soc. 10 (1997), (2.2), with the remark A_p ⇒ A_{p,∞} by Jensen, whose proof does not see the dimension. So already the 2001 and 2004 examples show that strong (A_{2,0}) for W and W^{−1} does not give bounded Haar multipliers or Hilbert transform when dim E = ∞ (not found stated);
  new in C3, C4, C6 are the orders. No study of the strong condition in infinite dimensions was found. Limits of the search: McCarthy–Schwartz 1965, Gurarii–Gurarii 1971, Nazarov–Pisier–Treil–Volberg 2002 and Lauzon–Treil 2007 were not read in full; MathSciNet was not available.

---
## Numerics (`code_blind_A/check_examples.py`, output in `output_check_examples.txt`; evidence only)
Θ(0,n)n^{1+γ} → −1.29 for 2γ−1 = β = 0.5, while Θ(0,n)n^{β'} tends to a positive (negative) constant for β' = 0.4 (0.6): Lemma 5.1. C4(b), β = 0.25, 0.5, 0.75, N ≤ 512: computed A_2 constants increase to Q from below, local exponents of the lower bounds of K_N and ‖T_σ‖ are 0.250, 0.500, 0.750. C6, n = 6: sampled A_2 constants below (1+ρ)/(1−ρ).
C3(b): (N+1)/2 exactly for the test functions D(t)a.

## Corrections and remarks on the claims
1. Nothing in C1, C2, C4, C5, C6 had to be corrected. C5 holds with the exact order N^β (as stated), and one weight |cot(t/2)|^β serves C5, C4(b)–(d) and C6. In C6 the weights are complex n×n; over ℝ use 2n×2n.
2. C3(a), upper bound: the claim is confirmed, but not by applying C5 to L²(W^{−1}): under strong (A_{2,0}) alone the arithmetic means may be infinite, so C5 is used only for stopped processes and the constant C² enters through a law of large numbers over many scales. The loss N^ε and the non-explicit C_ε come from there. Weakest link of this file: 3.6 (condensed).
3. C7: see the two precisions.
