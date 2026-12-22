Curated by Paata Ivanisvili

# Blind reconstruction A2: critical points of multiplicity at most 2 on the circle, zeros of multiplicity at most 4 on the line (target `jacobi-higher-order-general`, problem N149), level 1

- Statements: `blind_statements_A2.md`, md5 274fc3dc74bef23b8c6ded01dfe9203b. No other file of the folder was opened, and no hints were used. Read besides: the sheet N149; from `paper/jacobi-higher-order-szego` only the lines with the Geronimus relations.
- First version: 09:30 PT, 22 December 2026 (all proofs). FINAL VERSION: 09:35 PT; since the first version misprints were corrected, the numbering of the lemmas was changed, some steps in 8.1, 8.4 and 9 were written out in more detail, and Section 13 was added.
- The three facts of Section 3 of the statements file are used as given and are quoted as Facts 1, 2, 3.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem C | VALID, own complete proof (Sections 2–6) |
| Theorem D | VALID, own complete proof (Sections 7–9) |
| Theorem D′ | VALID, own complete proof (Section 10) |
| Corollary 1 | VALID (Section 11) |
| Corollary 2 | VALID (Section 11) |

No statement needs a correction. The proof gives more: two-sided bounds for the functional on small finitely supported sequences (Proposition 5), and on the line the lower bound of Proposition 7.

*Route.* The functional H(α) = ∫W log|a|² is a sum of local terms. The quartic part has an explicit symbol; it shows that waves at different critical points do not interact at the critical order. The only sextic information that is needed is a lower bound for pure waves; it comes from the exponential growth of the transfer matrices near each critical point. On the line the two-sided Geronimus map x = G(α) satisfies H_A(G(α)) = ½H_{W_A}(α), and its quadratic part is exactly B. A general x is written as G(α) + r, where α has only frequencies near Ω; no condition on the eigenvalues is needed. ℓ² errors are harmless, because H is nonnegative with a bounded Hessian (Lemma 2).

## 2. The functional on the circle

**2.1. Conventions.** ‖·‖_p is the norm of ℓ^p(ℤ), α̂(φ) = Σα_ne^{iφn}, so S has the multiplier e^{−iφ}, and α_n = e^{−iθn} is the wave with (S−e^{−iθ})α = 0. Multipliers with C^∞ symbols have ℓ¹ kernels and are bounded on all ℓ^p. *Weight* means: a trigonometric polynomial W ≥ 0 with the zeros θ_1,…,θ_K, of the orders 2m_k, m_k ∈ {1,2}. (The products in Theorem C are weights. In the finiteness of ∫W log w a weight may be replaced by a comparable one, as log⁺w is integrable. For D we need weights that are not such products.) W_j are the Fourier coefficients, W(θ) = Σ_{|j|≤M}W_je^{ijθ}. A critical point θ_k is of *type* m_k.

**2.2. Local form.** Let f_n be the Schur function with the parameters α_n, α_{n+1},…; f_n = (α_n+zf_{n+1})/(1+ᾱ_nzf_{n+1}). By Fact 1, 1−|f_n|² = (1−|α_n|²)(1−|f_{n+1}|²)/|1+ᾱ_nzf_{n+1}|² a.e. on the circle. As |ᾱ_nzf_{n+1}| ≤ |α_n| < 1, log(1+ᾱ_nzf_{n+1}) is a bounded analytic function; let c_{n,j} be its Taylor coefficients (c_{n,0} = 0). c_{n,j} is a polynomial in α_n,…,α_{n+j} and the conjugates. Put

F_n = ∫W log(1/(1−|f_n|²))dθ/2π ∈ [0,∞], h(α_n,…,α_{n+M}) = −W_0log(1−|α_n|²)+2ReΣ_{j=1}^MW_{−j}c_{n,j}.

Then

(2.1) F_n = F_{n+1}+h(α_n,…,α_{n+M}).

For a finitely supported sequence α on ℤ, |α_n| < 1, let H(α) = H_W(α) = Σ_{n∈ℤ}h(α_n,…,α_{n+M}). If α = 0 outside [n_1,n_2), then the terms with n < n_1 and n ≥ n_2 vanish, since α_n = 0 there, and F_{n_2} = 0. So by (2.1) H(α) = F_{n_1}, that is,

(2.2) H(α) = ∫W log|a|²dθ/2π ≥ 0, |a|^{−2} = 1−|f_{n_1}|².

|a| is the modulus of a diagonal entry of the product of the matrices ρ_n^{−1}(1, V̄_n; V_n, 1), V_n = α_ne^{iθn}, ρ_n² = 1−|α_n|² (rows separated by semicolons): iterate the recursion for z^nf_n. H is invariant under translations and under α ↦ e^{iγ}α. Near 0 it has an expansion

(2.3) H = H_2+H_4+H_6+R_8, H_2(α) = ∫W|α̂|²dφ/2π =: ⟨Wα,α⟩, |R_8(α)| ≤ C‖α‖_8^8 for ‖α‖_∞ ≤ ½,

H_{2j} being a sum of translates of a form of finite range with j factors α and j factors ᾱ. (For H_2: the quadratic part of h is W_0|α_n|²+2ReΣ_jW_{−j}ᾱ_nα_{n+j}.) By absolute convergence H and (2.3) extend continuously to α ∈ ℓ²(ℤ), ‖α‖_∞ ≤ ½.

**Lemma 1 (truncation).** Let α_n → 0, n_0 ≥ 0, α^{(N)} = α on [n_0,N) and 0 elsewhere. Then ∫W log w dθ/2π > −∞ if and only if sup_NH(α^{(N)}) < ∞.

*Proof.* −∫W log w = F_0+∫W log|1−zf_0|². The last integral converges absolutely, because log(1−zf_0) ∈ H² (its imaginary part is bounded by π/2). So the left condition is F_0 < ∞, by (2.1) F_{n_0} < ∞. By (2.1) again F_{n_0} = F_N+Σ_{n_0≤n<N}h(α_n,…,α_{n+M}), and H(α^{(N)}) is the same sum up to at most 2M bounded terms. As F_N ≥ 0, H(α^{(N)}) ≤ F_{n_0}+C. Conversely let H(α^{(N)}) ≤ C for all N. The Schur functions f^{(N)} of α_{n_0},…,α_{N−1},0,… have the Taylor coefficients of f_{n_0} up to the order N−n_0−1 and are bounded by 1, so f^{(N)} → f_{n_0} weakly in every L^p(dθ), p < ∞. For every j_0 the functional f ↦ ∫WΣ_{j≤j_0}|f|^{2j}/j is convex and continuous on L^{2j_0}, hence weakly lower semicontinuous. With j_0 → ∞, F_{n_0} ≤ lim inf H(α^{(N)}) ≤ C. ∎

**Lemma 2 (ℓ² errors).** Let 𝓗(x) = Σ_jk_j(x_j,…,x_{j+M}), where k_j depends only on the parity of j, is real-analytic near 0, k_j(0) = 0, and suppose 𝓗(x) ≥ 0 for all finitely supported x with ‖x‖_∞ ≤ δ_1. Then there are δ_2, C > 0 with 𝓗(x+ρ) ≤ 2𝓗(x)+C‖ρ‖_2² for finitely supported x, ρ with ‖x‖_∞, ‖ρ‖_∞ ≤ δ_2.

*Proof.* The gradient g = ∇𝓗(x) is a local function of x. It vanishes at x = 0 (else 𝓗 < 0 somewhere near 0), so |g_j| ≤ C max_{|i−j|≤M}|x_i|. The Hessian is bounded on ℓ²: |𝓗(x+ρ)−𝓗(x)−⟨g,ρ⟩| ≤ C‖ρ‖_2². With ρ = −sg, s > 0 small and fixed, 0 ≤ 𝓗(x)−s‖g‖_2²+Cs²‖g‖_2², so ‖g‖_2² ≤ C′𝓗(x). Hence 𝓗(x+ρ) ≤ 𝓗(x)+(C′𝓗(x))^{1/2}‖ρ‖_2+C‖ρ‖_2². ∎

## 3. The quartic form

H_4 has a unique symbol κ_4(φ_a,φ_b;φ_c,φ_d), a trigonometric polynomial on {φ_a+φ_b ≡ φ_c+φ_d mod 2π}, symmetric in (a,b) and in (c,d), with H_4(α) = ∫κ_4 \overline{α̂(φ_a)α̂(φ_b)}α̂(φ_c)α̂(φ_d) (normalized measure on the resonance set).

**Lemma 3.** κ_4 = ⅛Σ_{i}W(φ_i)[1+cot((φ_i−φ_j)/2)cot((φ_i−φ_l)/2)], where i runs over a,b,c,d, and j,l are the two indices of the other pair. With u = φ_c−φ_a ≡ φ_b−φ_d, v = φ_c−φ_b ≡ φ_a−φ_d,

(3.1) κ_4 = ⅛{[W(φ_c)+W(φ_d)−W(φ_a)−W(φ_b)]cot(u/2)cot(v/2)+Σ_iW(φ_i)}.

*Proof.* Let U(w) = w/(1−w). By the definition of h, H = 2Re∮_{|z|=r}W(z)log a(z)dz/(2πiz), 0 < r < 1, log a = Σ_n[−½log(1−|α_n|²)+log(1+ᾱ_nzf_{n+1})]. Let s_n = Σ_{m≥n}α_mz^{m−n}. The linear part of f_n is s_n, and its cubic part e_n satisfies e_n = ze_{n+1}−ᾱ_ns_n·zs_{n+1}, so e_n = −Σ_{l≥n}z^{l−n}ᾱ_ls_l·zs_{l+1}. The quartic part of log a is therefore

¼Σ_n|α_n|⁴−Σ_{n<l}ᾱ_nᾱ_lz^{l−n}s_l·zs_{l+1}−½Σ_nᾱ_n²(zs_{n+1})².

Let U_i = U(ze^{−iφ_i}). A wave α_n = e^{−iφn} gives zs_{n+1} = e^{−iφn}U, s_n = e^{−iφn}(1+U), and on the resonance set Σ_{l>n}z^{l−n}e^{i(φ_b−φ_c−φ_d)(l−n)} = U_a. So the quartic part of log a has the symbol ¼−U_a(1+U_c)U_d−½U_cU_d, symmetrized

𝔤(z) = ¼−½{(1+U_a+U_b)U_cU_d+½(U_a+U_b)(U_c+U_d)}.

Let w_i = ze^{−iφ_i}, Π = w_aw_b = w_cw_d. As 1+U_a+U_b = (1−Π)/((1−w_a)(1−w_b)), (1+U_a+U_b)U_cU_d = Π(1−Π)/∏_i(1−w_i), so 𝔤 is symmetric under (a,b) ↔ (c,d). Let 𝔤*(z) = \overline{𝔤(1/z̄)}. The operation * replaces every U_i by −1−U_i. With s = U_a+U_b, t = U_c+U_d, q = U_cU_d this gives 𝔤* = ¼−½{−(1+s)(1+t+q)+½(2+s)(2+t)} = ¼−½{1−(1+s)q−½st} = −𝔤. Hence, W being real on the circle,

κ_4 = ∮_{|z|=r}W𝔤 dz/(2πiz)+∮_{|z|=1/r}W𝔤* dz/(2πiz) = −Σ_{|p|=1}Res_{z=p}W𝔤/z.

Let the φ_i be distinct (this is enough by continuity). The function U_i/z has the residue −1 at z = e^{iφ_i}; there U_j = −½+(i/2)cot((φ_i−φ_j)/2). At φ_a the coefficient of U_a in 𝔤 is −½{U_cU_d+½(U_c+U_d)} = −½{(U_c+½)(U_d+½)−¼} = ⅛(1+cot((φ_a−φ_c)/2)cot((φ_a−φ_d)/2)). By symmetry the same holds for b, c, d. (3.1) follows, because the four products of cotangents are −X, −X, X, X with X = cot(u/2)cot(v/2). ∎

**Consequences.** Let x_i = φ_i−θ_{k_i} be the deviations of the frequencies from critical points, m_i the types. "Order j" means: vanishing of order at least j at x = 0 (on the resonance set).
- (K1) If the tuple (θ_{k_a},θ_{k_b};θ_{k_c},θ_{k_d}) is resonant and no index of the first pair equals one of the second pair, then κ_4 = Σ_ix_i^{2m_i}·(smooth function). This remains true if one of the four points is an arbitrary point different from the points of the other pair; for it x_i^{2m_i}·(smooth) is replaced by W(φ_i)·(smooth).
- (K2) If (a,b;c,d) = (k,l;k,l), k ≠ l, then κ_4 is the sum of a term as in (K1) and of (smooth)·(W(φ_c)−W(φ_a))cot(u/2)+(smooth)·(W(φ_d)−W(φ_b))cot(u/2). The first bracket is a smooth function of (x_a,x_c) of order 2m_k−1, the second one a smooth function of (x_b,x_d) of order 2m_l−1.
- (K3) All four indices equal to k. Type 1: κ_4 = ½W″(θ_k) at x = 0, since x_c²+x_d²−x_a²−x_b² = 2uv. Type 2, W = w_kx⁴+O(|x|⁵), w_k > 0: κ_4 = w_k(8c²−x_ax_b−x_cx_d)+(order 3), c = ½(x_a+x_b) = ½(x_c+x_d). Indeed, with x_{c,d} = c±s, x_{a,b} = c±t, x_c⁴+x_d⁴−x_a⁴−x_b⁴ = (s²−t²)(12c²+2s²+2t²), uv = s²−t², and 6c²+s²+t² = 8c²−x_cx_d−x_ax_b.

## 4. Pure waves

Let 𝒦_2 be the set of the k of type 2, and Θ′ the finite set of all τ = θ_c+θ_d−θ_b, b,c,d ∈ 𝒦_2, that are not critical points. For ζ ∈ ℂ^{𝒦_2} let K_6(ζ) be the mean over n of the density of H_6 for the sequence α_n = Σ_{k∈𝒦_2}ζ_ke^{−iθ_kn} (a polynomial in ζ, ζ̄), and

𝒩_τ(ζ) = 2Σ_{θ_c+θ_d−θ_b=τ}κ_4(τ,θ_b;θ_c,θ_d)ζ̄_bζ_cζ_d, τ ∈ Θ′.

**Lemma 4.** There is c_0 > 0 with

(4.1) K_6(ζ)−Σ_{τ∈Θ′}W(τ)^{−1}|𝒩_τ(ζ)|² ≥ c_0Σ_{k∈𝒦_2}|ζ_k|⁶ for all ζ.

*Proof.* For v ∈ ℂ^{Θ′} put Q(ζ,v) = K_6(ζ)+ΣW(τ)|v_τ|²+2ReΣv̄_τ𝒩_τ(ζ). The minimum over v is the left side of (4.1). So it is enough to show Q(ζ,v) ≥ c w_k|ζ_k|⁶ for every k ∈ 𝒦_2 and all v. Let

α^t_n = tΣ_{k∈𝒦_2}ζ_ke^{−iθ_kn}+t³Σ_τv_τe^{−iτn}, 𝓔(t) = lim_{R→∞}R^{−1}H(α^t1_{[0,R)}).

The limit exists and is the mean of h along α^t. In the expansion (2.3) the terms of order t² vanish, since W(θ_k) = 0. Those of order t⁴ are the values of κ_4 at resonant tuples of type 2 points and vanish by (K1)–(K3). The terms of order t⁶ are K_6(ζ), ΣW(τ)|v_τ|² and the terms of H_4 with one v and three ζ, which are 2ReΣv̄_τ𝒩_τ. So 𝓔(t) = t⁶Q(ζ,v)+O(t⁸).

*Lower bound.* Let ζ_k ≠ 0, θ = θ_k+s, |s| ≤ t|ζ_k|/4. By (2.2) |a_R(θ)| = |u_R|, where u_0 = 1, y_0 = 0, u_{n+1} = ρ_n^{−1}(u_n+V̄_ny_n), y_{n+1} = ρ_n^{−1}(y_n+V_nu_n), V_n = α^t_ne^{iθn}. Take blocks of length L = ⌈t^{−1/2}⌉ and put σ = tL|ζ_k| ≍ t^{1/2}. In a block that starts at n_0, V_n = tζ_ke^{isn}+(waves with frequencies that are bounded away from 0, of size O(t))+O(t³). So ΣV_n = e^{isn_0}(ζ_k/|ζ_k|)σ(1+O(t^{1/2})), and the product of the block is 1+(0, S̄; S, 0)+O(t^{1/2}σ), S = ΣV_n; the constants depend on ζ, v. With ỹ = e^{−isn_0}(ζ̄_k/|ζ_k|)y at the beginning of a block, the block acts on (u,ỹ), up to a factor of modulus 1, as 1+σ(iη, 1; 1, −iη)+O(t^{1/2}σ), η = s/(2t|ζ_k|), |η| ≤ ⅛. Let q = |u|²+|ỹ|², p = 2Re(ūỹ). Then

q⁺ = q+2σp+O(t^{1/2}σq), p⁺ ≥ p+σ(2−2|η|)q−O(t^{1/2}σq) ≥ p+(3/2)σq.

As p ≤ q, p⁺−½q⁺ ≥ p−½q+σ((3/2)q−p)−O(t^{1/2}σq) ≥ p−½q+¼σq for small t. Start: p = 0, q = 1. So p ≥ 0 always, q ≥ ½ during the first 5/σ blocks (for small t), p−½q grows by at least ⅛σ per block, so p ≥ ½q after at most 4/σ blocks, and this persists. From then on q⁺ ≥ (1+σ−O(t^{1/2}σ))q. As |u| ≥ |y|, log|a_R|² ≥ ½t|ζ_k|R−C(t). Since W ≥ ½w_ks⁴ for small s, and W log|a_R|² ≥ 0 everywhere,

𝓔(t) ≥ (1/2π)∫_{|s|≤t|ζ_k|/4}½w_ks⁴·½t|ζ_k|ds = c w_k(t|ζ_k|)⁶.

Divide by t⁶ and let t → 0. ∎

(Numerically the left side of (4.1) is equal to Σ2w_k|ζ_k|⁶; see Section 12. This is not used.)

## 5. Expansion of H for localized waves

**5.1. Multilinear forms.** Let T_σ(y_1,…,y_s) be the translation invariant s-linear form with a smooth symbol σ on the resonance set. (a) |T_σ(y)| ≤ C_σ∏‖y_i‖_{p_i} if Σ1/p_i ≥ 1 (absolutely summable kernel, Hölder, ℓ^p ⊂ ℓ^q for p < q). (b) If ŷ_i is supported near θ_i, only σ near (θ_i) matters. If (θ_i) is not resonant and the supports are short, T_σ(y) = 0. If σ is of order j at (θ_i), then by Taylor's formula T_σ(y) is a finite sum of forms T_{σ′}(∂^{j_1}y_1,…,∂^{j_s}y_s), Σj_i = j, with smooth σ′. Here ∂ is the multiplier φ−θ_i (times a fixed cut-off that is 1 near θ_i). On such y_i, ‖∂^jy_i‖_p and ‖(S−e^{−iθ_i})^jy_i‖_p are comparable. The constants do not depend on the lengths of the supports, if these are smaller than a fixed number.

**5.2. The setting.** Let δ_0 > 0 be small. Let α = Σ_kβ_k+v ∈ ℓ², β̂_k supported in |φ−θ_k| ≤ 2δ_0, v̂ = 0 on |φ−θ_k| < δ_0 for all k, and all sup norms at most δ. Put

E_k = ‖∂^{m_k}β_k‖_2²+‖β_k‖_{2m_k+2}^{2m_k+2}, E = Σ_kE_k.

C denotes constants independent of δ_0 and δ; C(δ_0) may depend on δ_0. A quantity is called *negligible* if its modulus is at most Cδ_0E+C(δ_0)δ^{1/3}(E+‖v‖_2²).

Inequalities. *Type 2:* ‖∂β_k‖_3 ≤ C‖β_k‖_6^{1/2}‖∂²β_k‖_2^{1/2} ≤ CE^{1/3}. This follows from

(5.1) ‖Δζ‖_3² ≤ 2‖ζ‖_6‖Δ²ζ‖_2, (Δζ)_n = ζ_{n+1}−ζ_n, ζ ∈ ℓ²,

applied to ζ_n = e^{iθ_kn}β_k(n); proof of (5.1): with g_n = |Δζ_n|\overline{Δζ_n}, Σ|Δζ|³ = ReΣζ_n(g_{n−1}−g_n), and |g_{n−1}−g_n| ≤ (|Δζ_{n−1}|+|Δζ_n|)|Δζ_n−Δζ_{n−1}|; use Hölder with the exponents 6, 3, 2. *Type 1:* ‖β_k‖_6 ≤ δ^{1/3}‖β_k‖_4^{2/3} ≤ δ^{1/3}E^{1/6}. So ‖β_k‖_6 ≤ E^{1/6} for all k (δ ≤ 1), with the additional factor δ^{1/3} for type 1. By Plancherel ‖∂^{j+1}β_k‖_2 ≤ 2δ_0‖∂^jβ_k‖_2. Finally ‖α‖_6³ ≤ C(E+‖v‖_2²)^{1/2}.

For type 2 let ζ_k(n) = e^{iθ_kn}β_k(n), ζ(n) = (ζ_k(n))_{k∈𝒦_2}, and V_n = Σ_{τ∈Θ′}e^{−iτn}𝒩_τ(ζ(n)).

**(5.2)** H(α) = ⟨Wα,α⟩+Σ_{type 1}½W″(θ_k)‖β_k‖_4^4+Σ_{type 2}w_kΣ_n[8|ζ_k|²|∂ζ_k|²−2Re(ζ̄_k²(∂ζ_k)²)]+Σ_nK_6(ζ(n))+2ReΣ_nv̄_nV_n+(negligible).

(In the third term ∂ζ_k(n) = e^{iθ_kn}(∂β_k)(n).)

*Proof.* R_8 ≤ C‖α‖_8^8 ≤ Cδ²‖α‖_6^6 is negligible. *H_6:* by 5.1(a) a term with a factor v is at most C‖v‖_2‖|α|⁵‖_2 ≤ Cδ²‖v‖_2‖α‖_6³, and a term with a factor β_k of type 1 is at most Cδ^{1/3}(E+‖v‖²). In the terms with six factors of type 2 only resonant tuples count; we replace the symbol by its value at the tuple; the error is a sum of terms with one ∂, at most C‖∂β‖_3‖β‖_6⁴‖β‖_∞ ≤ CδE. The main parts add up to ΣK_6(ζ(n)).

*H_4, at least two factors v:* at most Cδ²‖v‖_2².

*H_4, one factor v, three factors β_b,β_c,β_d.* If one of them is of type 1, the term is at most C‖v‖_2δ^{1/3}E^{1/2}. Let all be of type 2 and let τ be the frequency (sum of the critical frequencies with signs) of their product. (i) τ ∈ Θ′: replace the symbol by its value at the tuple. The error is at most C‖v‖_2‖∂β‖_3‖β‖_6‖β‖_∞ ≤ Cδ‖v‖_2E^{1/2}. The main parts, together with those in which v is one of the factors that are not conjugated, are 2ReΣv̄_nV_n. (ii) τ = θ_k is critical. Split every β_i = β_i^{lo}+β_i^{hi} by a smooth cut-off, β_i^{lo} with frequencies in |x| < δ_0/3. The product of three factors β^{lo} has its frequencies in |φ−θ_k| < δ_0, where v̂ = 0. In the other terms there is a factor with ‖β_i^{hi}‖_2 ≤ C(δ_0)‖∂²β_i‖_2, so they are at most C(δ_0)δ²‖v‖_2E^{1/2}.

*H_4, four factors β.* Only resonant tuples count. In the case (K1) the term is a sum of terms with ∂^{2m_i} at one factor, at most C‖∂^{2m_i}β_i‖_2‖β‖_6³ ≤ Cδ_0E. In the case (K2) with the indices k ≠ l we have in addition terms with 2m_k−1 derivatives at the two factors with index k (or 2m_l−1 at those with index l). Type 1: C‖∂β_k‖_2‖β_k‖_6‖β_l‖_6² ≤ Cδ^{1/3}E. Type 2, three derivatives: C‖∂³β_k‖_2‖β_k‖_6‖β_l‖_6² ≤ Cδ_0E or C‖∂²β_k‖_2‖∂β_k‖_3‖β_l‖_6‖β_l‖_∞ ≤ CδE. In the case (K3), type 1: the value at the tuple gives ½W″(θ_k)‖β_k‖_4^4, the error is at most C‖∂β_k‖_2‖β_k‖_6³ ≤ CδE. Type 2: the leading part of κ_4 gives exactly the third term of (5.2), because x_a+x_b = x_c+x_d gives 8c² = 2(x_a+x_b)(x_c+x_d), and (x_c+x_d) acting on ζ_kζ_k gives 2ζ_k∂ζ_k; the error of order 3 is at most Cδ_0E+C‖∂²β_k‖_2‖∂β_k‖_3‖β_k‖_6‖β_k‖_∞+C‖∂β_k‖_3³‖β_k‖_∞ ≤ C(δ_0+δ)E. ∎

Note that 8|ζ|²|∂ζ|²−2Re(ζ̄²(∂ζ)²) ≥ 6|ζ|²|∂ζ|² ≥ 0.

**(5.3)** *There are κ ∈ (0,1) and δ_0^* > 0 such that for δ_0 ≤ δ_0^*: Σ_nK_6(ζ(n))−(1−κ)^{−1}⟨W^{−1}V,V⟩ ≥ ½c_0Σ_{type 2}‖β_k‖_6^6.*

*Proof.* The function e^{−iτn}𝒩_τ(ζ(n)) has its frequencies in |φ−τ| ≤ 6δ_0. For small δ_0 these arcs are disjoint and W is bounded below on them. So ⟨W^{−1}V,V⟩ = Σ_τW(τ)^{−1}Σ_n|𝒩_τ(ζ(n))|²+O(δ_0)Σ_n|ζ(n)|⁶. Use (4.1) for every n and |𝒩_τ(ζ)|² ≤ C|ζ|⁶. ∎

**Proposition 5.** *There are δ > 0 and 0 < c < C, depending on W, such that for all α ∈ ℓ²(ℤ) with ‖α‖_∞ ≤ δ*

c(Σ_kE_k+‖v‖_2²) ≤ H(α) ≤ C(Σ_kE_k+‖v‖_2²), β_k = P_kα, v = α−Σβ_k,

*where P_k is a multiplier with a smooth symbol 0 ≤ P_k(φ) ≤ 1 that is 1 for |φ−θ_k| ≤ δ_0 and 0 for |φ−θ_k| ≥ 2δ_0, and δ_0 is a fixed small number.*

*Proof.* β̂_k and v̂ are nonnegative multiples of α̂ (at every φ), and the supports of the β̂_k are disjoint; so |α̂|² ≥ Σ|β̂_k|²+|v̂|², and ⟨Wα,α⟩ ≥ Σ⟨Wβ_k,β_k⟩+⟨Wv,v⟩ ≥ cΣ‖∂^{m_k}β_k‖_2²+⟨Wv,v⟩ with c independent of δ_0. Moreover 2|Σv̄_nV_n| ≤ (1−κ)⟨Wv,v⟩+(1−κ)^{−1}⟨W^{−1}V,V⟩. By (5.2), (5.3)

H(α) ≥ cΣ‖∂^{m_k}β_k‖_2²+cΣ_{type 1}‖β_k‖_4^4+½c_0Σ_{type 2}‖β_k‖_6^6+κ⟨Wv,v⟩−(negligible).

First fix δ_0 so small that Cδ_0E is absorbed. Then ⟨Wv,v⟩ ≥ c(δ_0)‖v‖_2², and for small δ the rest is absorbed. The upper bound is clear from (5.2). (The sup norms of β_k and v are at most C‖α‖_∞, C independent of δ_0.) ∎

## 6. Proof of Theorem C

W is a weight in the sense of 2.1.

*(⟹)* Let ∫W log w > −∞. Then w > 0 a.e., so α_n → 0 (Fact 1). Let |α_n| ≤ δ for n ≥ n_0. By Lemma 1 and Proposition 5 the numbers E_k(P_kα^{(N)}) and ‖v^{(N)}‖_2 are bounded for N → ∞. P_kα^{(N)} → P_k(α1_{[n_0,∞)}) pointwise, since the kernels are in ℓ¹. By Fatou's lemma β_k = P_k(α1_{[n_0,∞)}) satisfies (S−e^{−iθ_k})^{m_k}β_k ∈ ℓ², β_k ∈ ℓ^{2m_k+2}, and α1_{[n_0,∞)}−Σβ_k ∈ ℓ². Restrict to n ≥ 0 and add the ℓ² sequence and α1_{[0,n_0)} to β_1.

*(⟸)* Let α = Σβ^{(k)} as in the theorem. Then α_n → 0. Choose n_0 with |α_n| ≤ δ for n ≥ n_0, and let γ_k = β^{(k)}1_{[n_0,N)}. Then ‖(S−e^{−iθ_k})^{m_k}γ_k‖_2 ≤ C and ‖γ_k‖_{2m_k+2} ≤ C uniformly in N, because at most 2m_k terms at each end are changed and these are bounded. If j ≠ k, the symbol of P_j vanishes near θ_k; so P_jγ_k = m(S)(S−e^{−iθ_k})^{m_k}γ_k with a smooth multiplier m, and ‖P_jγ_k‖_2 ≤ C. In the same way ‖(1−ΣP_j)γ_k‖_2 ≤ C. Hence for α^{(N)} = Σγ_k all E_j(P_jα^{(N)}) and ‖v^{(N)}‖_2 are bounded. By Proposition 5 sup_NH(α^{(N)}) < ∞, and Lemma 1 gives the claim. ∎

*Remark.* As in Section 10 one sees that the condition of Theorem C is equivalent to: α ∈ ℓ⁶, ∏_k(S−e^{−iθ_k})^{m_k}α ∈ ℓ², ∏_{m_k=2}(S−e^{−iθ_k})²α ∈ ℓ⁴.

## 7. The Geronimus map

For a small real sequence α on ℤ let x = G(α) be defined by x_{2n} = 2(p_n−1), x_{2n+1} = q_n and

(7.1) p_n² = (1−α_{2n−3})(1−α_{2n−2}²)(1+α_{2n−1}), q_n = (1−α_{2n−1})α_{2n}−(1+α_{2n−1})α_{2n−2}.

G is a local analytic map, G(α) = Lα+G_2(α)+G_{≥3}(α), where L = S^{−1}−S^{−3}, G_2 is the quadratic part. From (7.1), with j = 2n, respectively j = 2n+1,

(7.2) G_2(α)_j = −α_{j−2}²−¼(α_{j−1}+α_{j−3})² (j even), G_2(α)_j = −α_{j−2}(α_{j−1}+α_{j−3}) (j odd).

**(7.3)** *If α_j = Σ_{ω∈Ω}c_ωe^{iωj} is real and ξ^{(ω)}_j = 2i sin ω·e^{−2iω}c_ωe^{iωj}, then Lα = Σξ^{(ω)} and G_2(α) = B(ξ).*

*Proof.* The first claim is clear. Let 𝖠 = α_{j−2}, 𝖡 = ½(α_{j−1}+α_{j−3}). Then G_2(α)_j = −½(𝖠+𝖡)²−½(−1)^j(𝖠−𝖡)². Here 𝖠 = Σξ^{(ω)}_j/(2i sin ω), 𝖡 = Σcos ω·ξ^{(ω)}_j/(2i sin ω). As (1+cos ω)/sin ω = cot(ω/2), (1−cos ω)/sin ω = tan(ω/2), 𝖠±𝖡 = (1/2i)Σcot(ω/2)ξ^{(ω)}_j, respectively (1/2i)Σtan(ω/2)ξ^{(ω)}_j. ∎

**Lemma 6.** *Let W_A(φ) = 4sin²φ·A(2cos φ). For small finitely supported real α, H_A(G(α)) = ½H_{W_A}(α).*

*Proof.* Let X_{n+1} = zX_n−α_nY_n, Y_{n+1} = Y_n−α_nzX_n, U_n = z^{−n}(X_{2n}+Y_{2n})/(1−α_{2n−1}). *Claim:* (z+z^{−1})U_n = U_{n+1}+q_nU_n+p_n²U_{n−1}. Write X, Y for X_{2n}, Y_{2n}, and e = α_{2n−1}, a = α_{2n}, d = α_{2n−2}. Two steps forward: X_{2n+2}+Y_{2n+2} = (1−α_{2n+1})[z²X+Y−az(X+Y)], so U_{n+1} = z^{−n}[zX+z^{−1}Y−a(X+Y)]. Two steps backward: (1−d²)(1−e²)(X_{2n−2}+Y_{2n−2}) = z^{−2}X+Y+e(z^{−2}Y+X)+dz^{−1}(1+e)(X+Y), so p_n²U_{n−1} = z^{−n}(1−e)^{−1}[z^{−1}X+zY+e(z^{−1}Y+zX)+d(1+e)(X+Y)]. Add q_nU_n = z^{−n}[a−d(1+e)/(1−e)](X+Y). The sum is z^{−n}(1−e)^{−1}(z+z^{−1})(X+Y).

So u_n = U_n∏_{i≤n}p_i^{−1} is a solution of (J_0+x)u = (z+z^{−1})u, x = G(α), for every solution (X,Y). Take X_n = 0, Y_n = 1 near −∞. Then u_n = z^{−n} near −∞, and near +∞, where X_n = z^nX_*, Y_n = Y_*, we have u_n = (Y_*z^{−n}+X_*z^n)/∏p_i. Hence 𝔞 = Y_*/∏p_i, and ∏p_i² = ∏(1−α_n²) by (7.1). On the circle |Y_{n+1}|²−|X_{n+1}|² = (1−α_n²)(|Y_n|²−|X_n|²), and (z^{−n}X_n,Y_n) is transformed by the matrices (1, −\overline{V′_n}; −V′_n, 1), V′_n = α_nz^{n+1}. So |𝔞| = |a| with the a of (2.2). For |z| < 1, |Y_{n+1}|²−|X_{n+1}|² = (1−α_n²)(|Y_n|²−|z|²|X_n|²), so Y_* ≠ 0: 𝔞 has no zeros in the disc. By Fact 2, H_A(G(α)) = (1/2π)∫W_A log|𝔞|dφ = ½H_{W_A}(α). ∎

W_A is a weight with the critical points ω ∈ Ω, of type m_ω, and 0, π, of type 1, because A(±2) ≠ 0. By Fact 2 H_A is a sum of local analytic terms that depend on the parity of the place, H_A ≥ 0 for small finitely supported x, so it has no linear part, and its quadratic part is ½⟨A(J_0)x,x⟩. H_A and Lemma 6 extend by continuity to small sequences in ℓ². Lemma 2 applies to H_A.

## 8. Lower bound on the line

For ω ∈ Ω let E_ω(β) = ‖(S−e^{iω})^{m_ω}β‖_2²+‖β‖_{2m_ω+2}^{2m_ω+2}.

**Proposition 7.** *There are δ, c > 0 such that every real x ∈ ℓ²(ℤ) with ‖x‖_∞ ≤ δ can be written as x = G(α)+r with real α, r ∈ ℓ², α = Σ_{ω∈Ω}α_ω, α_{−ω} = \overline{α_ω}, ‖α‖_∞ ≤ C‖x‖_∞, α_ω a fixed smooth multiplier of α, and*

H_A(x) ≥ c(Σ_ωE_ω(α_ω)+‖r‖_2²).

*Proof.* **8.1. Decomposition.** Let ℓ(φ) = e^{iφ}−e^{3iφ} be the symbol of L; it vanishes only at 0 and π, to first order. Let P(φ) be a smooth even function, 0 ≤ P ≤ 1, P = 1 at distance ≤ δ_0 from Ω, P = 0 at distance ≥ 2δ_0. Let 𝖬 be the multiplier P/ℓ. The map α ↦ 𝖬(x−G_2(α)−G_{≥3}(α)) maps the ball {‖α‖_∞ ≤ C‖x‖_∞} into itself and is a contraction there, for the sup norm and for the ℓ² norm, because G_2+G_{≥3} has there the Lipschitz constant Cδ in both norms. (C is independent of δ_0: the ℓ¹ norm of the kernel of 𝖬 is bounded, since ℓ is smooth and not zero near Ω.) So there is a fixed point α ∈ ℓ², which is real. Let y = x−G_2(α)−G_{≥3}(α). Then Lα = Py and r := x−G(α) = y−Lα = (1−P)y. α̂ = (P/ℓ)ŷ is supported in the 2δ_0-neighbourhood of Ω; α_ω is its part near φ = −ω (the frequency of e^{iωj}). r̂ = 0 in the δ_0-neighbourhood of Ω. We use E = ΣE_ω(α_ω) and "negligible" as in Section 5, with r in place of v.

**8.2. Expansion in r.** ‖r‖_∞ ≤ Cδ. By Taylor's formula

H_A(x) = H_A(G(α))+Σ_{j≥1}⟨g_j(α),r⟩+½⟨A(J_0)r,r⟩+O(δ)‖r‖_2²,

where g_j is the part of degree j of ∇H_A(G(α)). By Lemma 6 the first term is ½H_{W_A}(α). We have g_1(α) = A(J_0)Lα, and ⟨g_1(α),r⟩ = ∫A(2cos φ)P(1−P)|ŷ|² ≥ 0. Σ_{j≥4}: at most C‖|α|⁴‖_2‖r‖_2 ≤ CδE^{1/2}‖r‖_2, negligible. Differentiating Lemma 6 we get for all β ∈ ℓ²

(8.1) ⟨∇H_A(G(α)),DG(α)β⟩ = ½DH_{W_A}(α)[β].

**8.3. g_2.** *Claim:* |⟨g_2(α),s⟩| ≤ Cδ^{1/3}E^{1/2}‖s‖_2 for all s ∈ ℓ². The part of degree 2 of (8.1) is ⟨g_2(α),Lβ⟩+2⟨g_1(α),G_2(α,β)⟩ = 0 (G_2(·,·) the symmetric bilinear map), as H_{W_A} is even. The form ⟨g_2(α),s⟩ has two smooth symbols t^±(φ_1,φ_2,φ_3), for φ_1+φ_2+φ_3 ≡ 0 and ≡ π, since the forms are invariant under translations by 2. With γ^± the symbols of G_2,

(8.2) t^±ℓ(φ_3) = −A(2cos φ_1)ℓ(φ_1)γ^±(φ_2,φ_3)−A(2cos φ_2)ℓ(φ_2)γ^±(φ_1,φ_3).

Let φ_1, φ_2 be near ω_1, ω_2 ∈ Ω, with deviations x_1, x_2 and types m_1, m_2. The right side is x_1^{2m_1}(smooth)+x_2^{2m_2}(smooth). If φ_3 is not near 0 or π, then ℓ(φ_3) is invertible, and we get terms ∂^{2m_i}α_{ω_i}·α_{ω_j}, at most C‖∂^{m_i}α_{ω_i}‖_2δ in ℓ². If φ_3 is near 0 or π, then ℓ(φ_3) is x_1+x_2 (up to the sign) times an invertible function. As t^± is smooth, it has the order 2min(m_1,m_2)−1 at the tuple. Both of type 2: order 3, terms ∂^iα_{ω_1}∂^{3−i}α_{ω_2}, at most Cδ‖∂²α‖_2 in ℓ². At least one of type 1: order 1. If ∂ falls on a factor of type 1, the ℓ² norm is at most Cδ‖∂α_ω‖_2. If it falls on a factor of type 2, the other factor is of type 1, and the norm is at most C‖∂α_{ω_1}‖_3‖α_{ω_2}‖_6 ≤ CE^{1/3}δ^{1/3}E^{1/6}. This proves the claim. In particular ⟨g_2(α),r⟩ is negligible.

**8.4. g_3.** Terms with a factor α_ω of type 1 are at most Cδ^{1/3}E^{1/2}‖r‖_2. So consider three factors of type 2. The part of degree 3 of (8.1) is

(8.3) ⟨g_3(α),Lβ⟩ = ½DH_4(α)[β]−2⟨g_2(α),G_2(α,β)⟩−⟨g_1(α),DG_3(α)β⟩ (H_4 for the weight W_A).

Split r = r′+r″ by a smooth even cut-off that depends only on Ω: r̂″ is supported in a small neighbourhood 𝒰 of {0,π}, and r̂′ vanishes in a smaller one. 𝒰 is chosen such that its closure contains no point of Ω and none of the finitely many points ±ω_1±ω_2±ω_3, ±ω_1±ω_2±ω_3+π (ω_i ∈ Ω) except possibly 0 and π.

*r′.* Let β = L^{−1}r′; ‖β‖_2 ≤ C‖r‖_2, ‖β‖_∞ ≤ Cδ. By 8.3 the second term on the right of (8.3) is at most Cδ^{1/3}E^{1/2}·δ‖β‖_2. The third one is at most C‖A(J_0)Lα‖_2δ²‖β‖_2 ≤ CE^{1/2}δ²‖β‖_2. The first one is half of the part of H_4(α+β) that is linear in β. β̂ vanishes near all critical points of W_A (near Ω as r̂ does). So by the proof of (5.2) for the weight W_A

⟨g_3(α),r′⟩ = Σ_jβ_jV_j+(negligible), β = L^{−1}r′,

with the V of Section 5 for W_A and α; V is real, because α is real. Here Θ′ consists of the points ±ω_1±ω_2±ω_3 (types 2) outside Ω ∪ {0,π}.

*r″.* For small δ_0 only those tuples of ω_1, ω_2, ω_3 ∈ Ω of type 2 contribute for which the fourth frequency φ_4 determined by them is 0 or π. *Claim:* the symbol of ⟨g_3(α),s⟩ vanishes at this tuple. By (8.3) this symbol times ℓ(φ_4) is a sum of three symbols. That of DH_4 is of order 2 by (K1): W_A(φ_4) is of order 2, the other W_A(φ_i) of order 4, and no index of one pair is equal to one of the other pair, because otherwise the resonance condition would give an element of Ω that is 0 or π. (If the symbol belongs to the resonance φ_1+φ_2+φ_3+φ_4 ≡ π, there is no contribution of DH_4.) The second one is of order 3 by 8.3, the third one of order 4, since A(2cos φ_i) is. As ℓ(φ_4) is a linear form in the deviations times an invertible function, the symbol of g_3 is of order at least 1. So ⟨g_3(α),r″⟩ is at most C‖∂α‖_3‖α‖_6‖α‖_∞‖r‖_2 ≤ CδE^{1/2}‖r‖_2 (one ∂ at one of the three factors).

**8.5. Conclusion.** By 8.2–8.4

H_A(x) ≥ ½H_{W_A}(α)+½⟨A(J_0)r,r⟩+Σ_j(L^{−1}r′)_jV_j−(negligible).

As W_A = A(2cos φ)|ℓ|² on the circle (|ℓ|² = 4sin²φ) and |r̂′| ≤ |r̂|,

|Σ(L^{−1}r′)_jV_j| ≤ ½(1−κ)⟨A(J_0)r,r⟩+½(1−κ)^{−1}⟨W_A^{−1}V,V⟩.

Insert (5.2) for ½H_{W_A}(α), with β_k ↔ α_ω, no waves at 0 and π, and v = 0, and use (5.3):

H_A(x) ≥ cΣ_ω‖∂^{m_ω}α_ω‖_2²+cΣ_{type 1}‖α_ω‖_4^4+¼c_0Σ_{type 2}‖α_ω‖_6^6+½κ⟨A(J_0)r,r⟩−(negligible).

Choose first δ_0, then δ, as in Proposition 5; ⟨A(J_0)r,r⟩ ≥ c(δ_0)‖r‖_2², because A(2cos φ) > 0 outside Ω, also at 0 and π. ∎

## 9. Proof of Theorem D

*Preliminaries.* (a) If β ∈ ℓ⁶(ℤ) and (S−e^{iω})²β ∈ ℓ², then (S−e^{iω})β ∈ ℓ³: apply (5.1) to ζ1_{[−N,N)}, ζ_j = e^{−iωj}β_j; the right side is bounded, N → ∞. (b) If the sequences ξ^{(ω)} are as in Theorem D, then all ξ^{(ω)} ∈ ℓ⁶ and all (S−e^{iω})ξ^{(ω)} ∈ ℓ³. We write a ≈ b if a−b ∈ ℓ². Products of a sequence in ℓ³ and one in ℓ⁶, and products of three sequences in ℓ⁶, are in ℓ². (c) *Let α = Σα^{(ω)} be real, α^{(−ω)} = \overline{α^{(ω)}}, α^{(ω)} ∈ ℓ^{2m_ω+2}, (S−e^{iω})^{m_ω}α^{(ω)} ∈ ℓ², sup|α| small, and let ξ^{(ω)} be sequences with ξ^{(ω)}−2i sin ω·e^{−2iω}α^{(ω)} ∈ ℓ³. Then G(α) ≈ Lα+B(ξ).* Indeed |G_{≥3}(α)| is bounded by local sums of |α|³, so it is in ℓ². In the formula −½(𝖠+𝖡)²∓½(𝖠−𝖡)² for G_2(α) we have 𝖠±𝖡 = (1/2i)Σ_ωcot(ω/2)ξ^{(ω)}+(ℓ³), respectively with tan, because a shift of α^{(ω)} acts as the factor e^{±iω} up to a sequence in ℓ³; and 𝖠±𝖡 ∈ ℓ⁶.

*(⟹)* Let Λ_A(J) < ∞. Then σ′_ac > 0 a.e. on [−2,2], and σ_ess(J) = [−2,2], so p_n → 1, q_n → 0 (Fact 1). Choose n_0 with |dj_j| ≤ δ for j ≥ 2n_0. By Fact 3 sup_nH_A(x^{(n)}) < ∞. Let x^{(n)} = G(α^{(n)})+r^{(n)} as in Proposition 7; the numbers E_ω(α^{(n)}_ω), ‖r^{(n)}‖_2 are bounded. As ‖α^{(n)}‖_∞ ≤ Cδ, a subsequence of α^{(n)} converges pointwise to some α; then α^{(n)}_ω → α_ω pointwise (kernels in ℓ¹), and r^{(n)} → r := dj1_{[2n_0,∞)}−G(α). By Fatou's lemma E_ω(α_ω) < ∞, r ∈ ℓ². Let ξ^{(ω)} = Lα_ω. These sequences have the properties in Theorem D, ξ^{(−ω)} = \overline{ξ^{(ω)}}, and ξ^{(ω)}−2i sin ω·e^{−2iω}α_ω ∈ ℓ³. By (c) dj ≈ G(α) ≈ Σξ^{(ω)}+B(ξ).

*(⟸)* Let dj = Σξ^{(ω)}+B(ξ)+ρ. Then dj_j → 0. Choose polynomials q_ω with (z^{−1}−z^{−3})q_ω(z) = 1+O((z−e^{iω})^{m_ω}) at e^{iω}, the coefficients of q_{−ω} conjugate to those of q_ω (possible, as sin ω ≠ 0), and put α^{(ω)} = q_ω(S)ξ^{(ω)}, α = Σα^{(ω)}. Then Lα^{(ω)}−ξ^{(ω)} is a Laurent polynomial in S applied to (S−e^{iω})^{m_ω}ξ^{(ω)}, so it is in ℓ²; and q_ω(S)ξ^{(ω)} = q_ω(e^{iω})ξ^{(ω)}+(ℓ³), q_ω(e^{iω}) = (2i sin ω·e^{−2iω})^{−1}. Let n_0 be large, α′ = α1_{[2n_0,∞)}, α^{[n]} = α1_{[2n_0,2n)}. α′ = Σα^{(ω)}1_{[2n_0,∞)} satisfies the assumptions of (c) with the sequences ξ^{(ω)}1_{[2n_0,∞)}, because the cut changes only finitely many terms. So G(α′) ≈ Σξ^{(ω)}+B(ξ) ≈ dj on [2n_0,∞). Hence ‖G(α^{[n]})−x^{(n)}‖_2 ≤ C uniformly in n: for 2n_0+3 ≤ j < 2n, G(α^{[n]})_j = G(α′)_j and x^{(n)}_j = dj_j; at most six other places are not zero, and there the terms are bounded. All sup norms are as small as we like if n_0 is large. By Lemma 2 and Lemma 6

H_A(x^{(n)}) ≤ 2H_A(G(α^{[n]}))+C = H_{W_A}(α^{[n]})+C.

H_{W_A}(α^{[n]}) is bounded, by the proof of (⟸) in Section 6 for the weight W_A (β^{(k)} = α^{(ω)} at the critical points in Ω, and 0 at 0, π). By Fact 3, Λ_A(J) < ∞. ∎

## 10. Proof of Theorem D′

All sequences are extended by 0 to j ≤ 0; this changes nothing in the conditions. *D ⟹ D′.* Let dj = Σξ^{(ω)}+B(ξ)+ρ. Then dj ∈ ℓ⁶, B(ξ) ∈ ℓ³. For ω, ω′ ∈ Ω, ℓ_ω(S)ξ^{(ω′)} = ℓ_ω(e^{iω′})ξ^{(ω′)}+(ℓ³), so ℓ_ω(S)dj = ξ^{(ω)}+(ℓ³). As ξ^{(ω)} ∈ ℓ⁶, B(dj) ≈ B(ξ). So y := dj−B(dj) ≈ Σξ^{(ω)}. Now b_A(S)ξ^{(ω)} ∈ ℓ². And b_2(S)ξ^{(ω)} is in ℓ² if m_ω = 2, and in ℓ⁴ if m_ω = 1. So b_A(S)y ∈ ℓ², b_2(S)y ∈ ℓ⁴.

*D′ ⟹ D.* We have ℓ_ω(S)dj ∈ ℓ⁶, B(dj) ∈ ℓ³, y = dj−B(dj) ∈ ℓ⁶. Let b_ω = ∏_{ω′≠ω}(z−e^{iω′})^{m_{ω′}}. The b_ω have no common zero, so there are polynomials c_ω with Σ_ωc_ωb_ω = 1, and we may take c_{−ω} with the conjugate coefficients of c_ω (replace c_ω by the mean of c_ω and the conjugate of c_{−ω}). Put ξ^{(ω)} = c_ω(S)b_ω(S)y. Then Σξ^{(ω)} = y, ξ^{(ω)} ∈ ℓ⁶, (S−e^{iω})^{m_ω}ξ^{(ω)} = c_ω(S)b_A(S)y ∈ ℓ². If m_ω = 1, then b_ω is divisible by b_2, so ξ^{(ω)} ∈ ℓ⁴. So the ξ^{(ω)} have the properties required in D. As above ℓ_ω(S)dj = ℓ_ω(S)Σξ^{(ω′)}+ℓ_ω(S)B(dj) = ξ^{(ω)}+(ℓ³), hence B(dj) ≈ B(ξ), and dj = y+B(dj) ≈ Σξ^{(ω)}+B(ξ). ∎

## 11. The corollaries

**Corollary 1.** Under z = e^{iθ} ↦ x = 2cos θ the measure μ (symmetric, as α is real) goes to σ, and σ′_ac(2cos θ) = w(θ)/(2π sin θ), 0 < θ < π. There are no eigenvalues outside [−2,2]. So Λ_A(J) = (1/2π)∫_0^π[log(2sin²θ)−log w(θ)]W_A(θ)dθ, and Λ_A(J) < ∞ if and only if ∫W_A log w dθ > −∞. W_A(θ) is comparable to ∏(1−cos(θ−θ_k′))^{m_k′} over the critical points ±θ_k (multiplicity m_k) and 0, π (multiplicity 1). Theorem C gives the claim. ∎

**Corollary 2.** Here Ω = {±θ}, c = cos θ, m = 2, and b_A = b_2 = (z²−2cz+1)² = z⁴−4cz³+(4c²+2)z²−4cz+1. In Theorem D′ the third condition follows from the second one, since ℓ² ⊂ ℓ⁴. It remains to compute x−B(x) for x = dj. We have ℓ_{±θ}(z) = ±(z−e^{∓iθ})/(2i sin θ), so ξ^{(θ)}_j = x_j/2+(x_{j+1}−cx_j)/(2i sin θ), and Im ξ^{(θ)}_j = −(x_{j+1}−cx_j)/(2 sin θ). As cot and tan are odd, Σ_ωcot(ω/2)ξ^{(ω)} = 2i cot(θ/2)Im ξ^{(θ)}, and the same with tan. Hence

−B(x)_j = ½[cot²(θ/2)+(−1)^jtan²(θ/2)](x_{j+1}−cx_j)²/(4(1−c²)).

cot²(θ/2)+tan²(θ/2) = 2(1+c²)/(1−c²), cot²(θ/2)−tan²(θ/2) = 4c/(1−c²). For j = 2n and j = 2n+1 this gives exactly the sequence y of the corollary. ∎

*Comparison with the sheet.* For c = 0 the condition reads p_n−1, q_n ∈ ℓ⁶, q_n+2q_{n+1}+q_{n+2} ∈ ℓ², and 2(p_n+2p_{n+1}+p_{n+2}−4)+¼(q_n²+2q_{n+1}²+q_{n+2}²) ∈ ℓ². As q_n+q_{n+1} ∈ ℓ³ by (5.1), q_{n+1}² ≈ q_n², and this is Theorem 8 of the sheet. Theorem C with the critical points 0 (multiplicity 2) and π (multiplicity 1) is Theorem 9 of the sheet.

## 12. Tests

Programs and outputs in `code_blind_A2/`; no proof uses them.
- `check_circle.py`: H from the local terms and from the integral agree. The means of H_2 and H_4 for random periodic sequences agree with W and with κ_4 of Lemma 3. For waves at points of type 2 (five configurations, with resonances) the sextic mean is equal to Σ2w_k|ζ_k|⁶+Σ_τW(τ)^{−1}|𝒩_τ(ζ)|² to about four digits; this is stronger than (4.1). For a weight with four critical points and 60 random sums of modulated waves H/(ΣE_k+‖v‖²) lies between 0.47 and 6.8.
- `check_line.py`: Lemma 6 for three polynomials A (12 digits); (7.3); ⟨g_2(α),r⟩ for a wave of type 2 and a slowly varying r decreases by the factor 15–20 when the scale is doubled. Examples dj = Σξ^{(ω)}+B(ξ), ξ^{(ω)} = O(j^{−0.18}), with one or two zeros of multiplicity 4 or multiplicities 4 and 2, also with ω = 2π/3: H_A of the truncations is bounded up to 6·10⁴ places. Without B, or without the mixed terms of B, it grows.

*Degenerate cases.* (i) Only type 1: 𝒦_2 = ∅, B(ξ) ∈ ℓ² for ξ^{(ω)} ∈ ℓ⁴, and D is "(r2) and dj ∈ ℓ⁴" (Theorem 2 of the sheet for A(±2) ≠ 0). (ii) Resonances such as 3ω ≡ 0 or 2ω_1 ≡ ω_2: then B(ξ) has frequencies in Ω. The fixed point in 8.1 puts this part into α, and in D it may be put into ξ. (iii) For multiplicity 3 on the circle the products of three waves are no longer in ℓ², and the method stops exactly where Theorem C fails.

## 13. Literature (searched after the first version was saved)

Eight arXiv queries and two web searches, 09:33–09:34 PT; the sheet N149 was read before the proofs. No result showed text from this repository.
- *The conjecture.* M. Lukic, Constr. Approx. 38 (2013), 161–169 (arXiv:1210.6953), Conjecture 1.2; Section 2 there gives the form α ∈ ℓ⁶, (S−1)²(S+1)α ∈ ℓ², (S−1)²α ∈ ℓ⁴ in the case of the multiplicities 2, 1 (compare the remark in Section 6). Known cases of Theorem C: one or two points with Σm_k ≤ 2 (Simon; B. Simon, A. Zlatoš, J. Approx. Theory 134 (2005)); α ∈ ℓ⁴ (L. Golinskii, A. Zlatoš, Constr. Approx. 26 (2007)); multiplicities 2, 1 at opposite points, the implication "⟸" for real α (J. Breuer, B. Simon, O. Zeitouni, Duke Math. J. 167 (2018), Theorem 9.1); by the sheet N149, Theorems 4 and 9, all m_k = 1, and multiplicities 2, 1 at opposite points.
- *Claims in the literature.* arXiv:2601.12332 (January 2026) claims the conjecture for all multiplicities; this is false for multiplicity 3 (J. Yan, arXiv:2607.26419, July 2026), and according to the sheet the preprint was withdrawn. I did not use it. Yan's counterexample needs the multiplicities 3, 3; it does not concern Theorem C.
- *The line.* F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, IMRN 2005, no. 3 (arXiv:math/0311469) and the works quoted on the sheet. No condition with a quadratic correction was found for a zero of multiplicity 4 at a point other than 0 (Theorem 8 of the sheet).
- *Verdict.* Theorems C (for K ≥ 3, and for K = 2 except for the cases above), D, D′ and Corollary 2 (c ≠ 0) are new as far as I can tell. The ingredients (local sum rules, truncation, test by slowly varying waves, the Geronimus relations) are known.
