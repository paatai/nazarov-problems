Curated by Paata Ivanisvili

# N054, any number of isolated ends (Lemma 1, Theorems F1, F2, F3): blind reconstruction 2

Started: 30 December 2026, 08:34 PM PT. Input: EX/blind_inputs/N054_isolated_ends_blind_L1_part3.md (md5 f1e2db71…), part 2 (definitions of combs, Theorem E6 (a)), my own report n054_ends_blind_2.md ("[E]") and my earlier reports on B1 and on file 2a ("[2a]"). None of the excluded files was opened.

**Verdict: Lemma 1, F3, F1 and F2 (a), (b), (c) are PROVED as stated, level 1 (no hints).** No gap is known to me. What is only quoted is listed in Section 8. Lemma 8 and F4 to F6 were not part of the task.

| Claim | Verdict | Level |
|---|---|---|
| Lemma 1 (balance in the coordinates) | PROVED (Section 1) | 1 |
| Theorem F3 ((G_N) is necessary on every surface) | PROVED (Section 2) | 1 |
| Theorem F1 (domains) | PROVED (Sections 2, 4, 5) | 1 |
| Theorem F2 (a) (a.e. open, O connected) | PROVED (Sections 3–5) | 1 |
| Theorem F2 (b) (several components, (G_N^+)) | PROVED (Section 6) | 1 |
| Theorem F2 (c) (combs) | PROVED (Section 7, uses E6 (a) and Theorem 1 of the sheet) | 1 |

## 0. Plan

1. *Lemma 1:* at an isolated end balance means that the second coefficient vanishes ([E, Lemma 1.1]); Y = α t+β, or Y = β+α/t.
2. *F3:* ⟨g,S_n⟩ = 0, ⟨g,K_n⟩ = πn[g]_{0,n} on AA. For t ∈ EMB_0 the area theorem for J∘t is ‖J∘t-s_0-S_J‖ <= ‖K_J‖. (G_N) is this inequality tested with the elements Σz_nK_n+Σy_{j,i}K_{j,i} of AA.
3. *F1, F2 (a), sufficiency:* the numbers are bounded; a limit of the jets satisfies all inequalities. J(z) = z gives a function f = S_1+g. The inequalities for all J give a conjugate linear contraction T with T K_J = J∘f-s_0-S_J. For z near x_0 expand 1/(ζ-f(z)) in polynomials: f'(z)/(f(x)-f(z))-f'(z)/(f(x')-f(z)) = [S^z+T K^z] between x' and x. The right side is holomorphic in z ≠ x, x' on the whole component of x_0; so f(z) ≠ f(x).
4. *F2 (b):* the same with a pole in every component. In the limit f could be constant on some components; this is excluded by the connectedness of the surface (level sets of f are invariant).
5. *F2 (c):* the double of the comb, E6 (a), Lemma 1.

## 1. Lemma 1

**Proof.** Quoted facts: ν_Y has exactly the end points in ℂ as atoms (with the residues ≠ 0 as masses), C(ν_Y) = 0 at |ν_Y|-a.e. point without mass, ν_Y is finite (for countably many ends see [2a, Claim (a)]). All ends are isolated and ε is constant near them; so by [E, Lemma 1.1] Y is *balanced at x_j*, Y(x_j) ∈ ℂ, iff the coefficient of q_j² in the expansion of Y at x_j is 0. (That lemma says C(ν_Y)(Y(x_j)) = -m c/α for Y = Y(x_j)+α(q_j+cq_j²+…), α ≠ 0.) So ν_Y is a solution iff this holds at all ends with Y(x_j) ≠ ∞. For t ∈ EMB_0, t_j ∈ ℂ for j >= 1, because different ends have different end points.
*First statement.* If Y(x_0) = ∞, then Y = α/q_0+β+O(q_0) with α ≠ 0, so t := (Y-β)/α ∈ EMB_0. Y is balanced at x_j iff D_j = 0. Conversely every t ∈ EMB_0 is an embedding with x_0 at ∞.
*Second statement.* Let Y be a balanced embedding such that ∞ is not an end point. There is a Möbius map L with Y = L∘t, t ∈ EMB_0 (move Y(x_0) to ∞ and normalize). As L(∞) = Y(x_0) ∈ ℂ, L(ζ) = β+α/(ζ-e) with e ∈ ℂ, α ≠ 0, and e ≠ t_j for all j >= 1. At x_0: 1/(t-e) = q_0/(1-eq_0+O(q_0²)) = q_0+eq_0²+O(q_0³), so balance at x_0 means e = 0. Hence t_j ≠ 0, and at x_j
 1/t = 1/(t_j+A_jq_j+D_jq_j²+…) = (1/t_j){1-(A_j/t_j)q_j+(A_j²/t_j²-D_j/t_j)q_j²+…},
so balance at x_j means t_jD_j = A_j². Conversely let t ∈ EMB_0 with t_jD_j = A_j² for all j >= 1. As A_j ≠ 0, t_j ≠ 0. So Y := 1/t is an embedding with the end points 0 and 1/t_j in ℂ, and it is balanced at all of them. ∎ *(If x_0 is the only end, both conditions are empty, and t and 1/t give solutions.)*

## 2. The spaces and the area theorem; Theorem F3

**2.1. Two cases.** (A) X is a connected surface; (B) X = Ω is a connected open subset of S², "absolutely continuous along a.e. orbit" means W^{1,2}_loc, φ, ψ stand for the derivatives in the directions 1, i of a local coordinate, and invariance arguments are replaced by the connectedness of Ω. y is the *base point*: y = x_0, or any isolated end, or in Section 4 any point of O; q is its coordinate, |q| < ρ; X_r = X∖{|q| < r}. ' = derivative along φ. As in [E, (2.1)] grad Re g·grad w = Re(g'(w_φ+iw_ψ)) for holomorphic g and real w; so grad Re g·grad Re h = Re(g'conj(h')).

**Lemma 2.1.** *𝒲/ℝ (with D) and 𝒜 are Hilbert spaces. If g_n → g in 𝒜, then g_n → g in measure on X and locally uniformly in the coordinate of every isolated end. The functionals g ↦ [g]_{j,k} are bounded on 𝒜.*
*Proof.* On the disc {|q| < ρ'} , ρ' < ρ, functions w with the mean 0 there satisfy ∫w²dA(q) <= C D(w). From here the proof of completeness is that of [E, Lemma 2.1]: the largest set on which a Cauchy sequence (normalized on the disc) converges in measure is invariant under the flows, so it is X. The limit of holomorphic functions is holomorphic, and holomorphic functions of q_j that converge in measure, with derivatives converging in L², converge locally uniformly. So g ↦ [g]_{j,k} has a closed graph and is bounded. ∎ This gives the elements K_{j,k}.

**2.2. Functions with a polar part.** Let A = Σ_{n=1}^Ns_nq^{-n}. *There is exactly one P_A, holomorphic on X∖{y}, P_A = A+O(q) at y, with finite Dirichlet integral on every X_r, and* (N) ∫grad Re P_A·grad w = 0 *for all w ∈ 𝒲 that vanish near y.*
This is [E, 2.4] with 𝒲/ℝ in place of the odd functions: x_A = χRe A, Δ_A = Δx_A, ∫Δ_AdA = 0 (A has no logarithm), w_A ∈ 𝒲 with ∫grad w_A·grad w = ∫wΔ_AdA(q) for all w ∈ 𝒲, Re P_A = x_A+w_A+const; the conjugate function exists by [E, Lemma 2.3], whose proof works on X with an embedding t_0 with t_0(y) = ∞ in place of h_0 (in case (B) take a Möbius map). P_A depends real linearly on A. As Re(iQ_n) = -Im Q_n, P_{iq^{-n}} = iQ_n; so with S_A := Σs_nS_n, K_A := Σconj(s_n)K_n
(2.1) P_A = S_A+K_A, P_{iA} = iS_A-iK_A. And K_n ∈ 𝒜.

**Lemma 2.2.** *For g ∈ 𝒜: ⟨g,K_A⟩ = πΣ_n n s_n[g]_{0,n}, and ∫_{X_r}g'conj(S_A') → 0 for r → 0.* ([g]_{0,n}: coefficient of q^n at y.) *In particular ⟨g,K_n⟩ = πn[g]_{0,n}.*
*Proof.* By (N) for a function equal to Re g on X_r, and Green's formula in {|q| < r},
(2.2) Re∫_{X_r}g'conj(P_A') = -∮_{|q|=r}Re g ∂_rRe P_A r dα = Σ_n n∮Re([g]_{0,n}e^{inα})Re(s_ne^{-inα})dα+O(r) = Re τ+O(r), τ := πΣ_n n s_n[g]_{0,n}.
Let σ_r = ∫_{X_r}g'conj(S_A'), κ = ⟨g,K_A⟩. (2.2) for the pairs (g,A), (g,iA), (ig,A), (ig,iA) gives, up to o(1): Re(σ_r+κ) = Re τ, Im(σ_r-κ) = -Im τ, Im(σ_r+κ) = Im τ, Re(σ_r-κ) = -Re τ. So σ_r → 0, κ = τ. ∎

**Proposition 2.3 (area theorem).** *Let t be an embedding (in case (B): an injective holomorphic map X → S²) with a simple pole at y. Let J be a polynomial and J∘t = Σ_{n=1}^Ns_nq^{-n}+s_0+Σ_{k>=1}a_kq^k at y, A = Σs_nq^{-n}. Then g := J∘t-s_0-S_A ∈ 𝒜 and* (2.3) ‖J∘t-s_0-S_A‖ <= ‖K_A‖.
*Proof.* t is bounded on X_r. With (2.3) of [E] (area formula for embeddings), ∫_{X_r}|(J∘t)'|² = ∫_{t(X_r)}|J'|²dA < ∞. g is holomorphic near y with g(y) = 0; so g ∈ 𝒜. The set t(X_r) lies in the domain bounded by the curve t(|q| = r) (up to a null set), and t is injective near y. By Green's formula, with J∘t = Σ_kc_kq^k (c_{-n} = s_n, c_k = a_k),
(2.4) ∫_{X_r}|(J∘t)'|² <= -(1/2i)∮_{|q|=r}conj(J∘t)d(J∘t) = -πΣ_k k|c_k|²r^{2k} = πΣ_n n|s_n|²r^{-2n}+o(1).
(N) for a function equal to Re P_A on X_r gives in the same way ∫_{X_r}|P_A'|² = -∮Re P_A ∂_rRe P_A r dα = πΣ_n n|s_n|²r^{-2n}+o(1). As J∘t-s_0 = P_A+(g-K_A), (2.2) for g-K_A ∈ 𝒜 and Lemma 2.2 give
 ∫_{X_r}|(J∘t)'|² = ∫_{X_r}|P_A'|²+2Re∫_{X_r}(g-K_A)'conj(P_A')+∫_{X_r}|(g-K_A)'|² = πΣ_n n|s_n|²r^{-2n}+2Re⟨g-K_A,K_A⟩+‖g-K_A‖²+o(1).
Compare with (2.4) and let r → 0: 2Re⟨g-K_A,K_A⟩+‖g-K_A‖² <= 0. The left side is ‖g‖²-‖K_A‖². ∎

**2.3. Proof of Theorem F3.** Let t ∈ EMB_0, y = x_0, t = 1/q_0+Σ_{n>=1}b_nq_0^n; t_j ∈ ℂ as in Section 1. Let J have the degree <= N, J(0) = 0. The numbers s_n (n >= 1), s_0 and a_n (n <= N) of J∘t depend only on b_1, …, b_{2N}: the coefficient of q^k in (q^{-1}+Σb_lq^l)^i, i <= N, k <= N, contains b_l only for l <= k+i-1 <= 2N-1. The numbers J_{j,i}, i <= 2, are the coefficients of J∘t at x_j. So in the notation of (G_N) S_J = S_A, K_J = K_A. By Proposition 2.3 g = J∘t-s_0-S_J ∈ 𝒜, ‖g‖ <= ‖K_J‖, and
 [g]_{0,n} = a_n-[S_J]_{0,n}, [g]_{j,i} = J_{j,i}-δ_{i0}s_0-[S_J]_{j,i}.
Let Y = Σ_nz_nK_n+Σ_{j,i}y_{j,i}K_{j,i} ∈ 𝒜. By Lemma 2.2 and the definition of K_{j,i}
(2.5) ⟨g,Y⟩ = Σ_n πn conj(z_n)[g]_{0,n}+Σ_{j,i}conj(y_{j,i})[g]_{j,i}.
|⟨g,Y⟩| <= ‖g‖‖Y‖ <= ‖K_J‖‖Y‖ is the inequality in (G_N). **Theorem F3 is proved**; the surface need not be a.e. open. ∎
*(Check in the disc |q| < 1: P_n = q^{-n}+q^n, Q_n = q^{-n}-q^n, S_n = q^{-n}, K_n = q^n, ‖K_n‖² = πn, and (2.3) is the classical inequality Σk|a_k|² <= Σn|s_n|² of Grunsky and Goluzin.)*

## 3. A.e. open surfaces

Let X be a.e. open, with Z_0, ν_0, O as in the definition, F_0² the meromorphic function on O with (𝒞ν_0)² = F_0² a.e. on O. In case (B) put O := Ω, Z_0 := id; then the following lemma is trivial.

**Lemma 3.1.** *(a) Z_0 maps X, up to null sets, bijectively onto O, and null sets correspond. (b) For w ∈ 𝒲, w∘Z_0^{-1} ∈ W^{1,2}_loc(O) and D(w) = ∫_O|∇(w∘Z_0^{-1})|²dA. If g is holomorphic on X, except for a pole at a point y ∈ O, with a finite Dirichlet integral off every neighbourhood of y, then g∘Z_0^{-1} agrees a.e. with a holomorphic function on O∖{y}, and ∫|g'|² = ∫|dg/dz|²dA. (c) If f is holomorphic on X∖{x_0} with a simple pole at x_0, and if ∫_Xh(f)|f'|² <= ∫h dA for all h >= 0 and f is not constant, then f is an embedding. (d) An embedding is injective on O as a holomorphic function.*
*Proof.* (a) 𝒞ν_0 = 0 a.e. off Z_0(X), and F_0² ≠ 0 a.e. on O; so a.e. point of O lies in Z_0(X). The rest is in [E, 2.1].
(b) Let B ⊂ O be a small open square in the coordinate ω = ∫F_0dz, F_0 a holomorphic branch without zeros on B. For a typical x and the time interval I in which Z_0(φ_sx) stays in B, d/ds ω(Z_0(φ_sx)) = F_0(Z_0)Z_0'(φ_sx) = ±1 for a.e. s ∈ I, since Z_0' = ε/𝒞ν_0(Z_0). If both signs occurred in I on sets of positive measure, ω(Z_0(φ_sx)) would run along a horizontal line and take a value at two times s_1 ≠ s_2; then φ_{s_1}x and φ_{s_2}x would be equal in X ([L1], see [2a]), which (P) excludes for a.e. orbit. So the sign η is constant on I: the orbit runs through a whole horizontal segment of B with speed 1. In the same way, as Z_{0,ψ} = iZ_0', the column of x runs through a whole vertical segment, in the direction iη. By (a) and Fubini's theorem a.e. horizontal and a.e. vertical segment of B is a piece of a typical orbit. So w∘Z_0^{-1} is absolutely continuous on these segments, with the derivatives ηw_φ, ηw_ψ, and dω-area corresponds to ∫_X. Hence w∘Z_0^{-1} ∈ W^{1,2}(B), and the energies agree. For holomorphic g, g_ψ = ig_φ is the Cauchy–Riemann equation in ω. The zeros and poles of F_0² in O are isolated points; they are removable for functions in W^{1,2}, and for holomorphic functions with a finite Dirichlet integral.
(c) f∘ι = f, f is absolutely continuous along a.e. orbit and f_ψ = if_φ. The inequality is (E2). It implies (E3): by the cut-off argument in [E, proof of 3.1] every level set {f = b} is invariant under the flows; so it is a null set or everything, and f is not constant. (d) An embedding t is injective off a null set, and t' ≠ 0 a.e.; as a non-constant holomorphic function on each component of O it is open, so t(z) = t(z') with z ≠ z' would give a set of positive area that is covered twice. ∎
By (b), 𝒜 is a closed subspace of the space of the holomorphic functions on O with finite Dirichlet integral (in general a proper subspace, because orbits may cross ∂O). By Lemma 2.1 the functionals g ↦ g(x)-g(x') and g ↦ dg/dz(x), x, x' ∈ O, are bounded on 𝒜; and Section 2 holds for every base point y ∈ O with a holomorphic coordinate q (𝒜_y: g(y) = 0). Modulo constants all spaces 𝒜_y are the same.

## 4. From the inequalities to injectivity

Let X, O be as in Section 3 (case (A) a.e. open, or case (B) O = Ω). y ∈ O is a base point with the coordinate q, O_y the component of O that contains y; S_A, K_A, 𝒜 = 𝒜_y, [·]_{0,n} are taken with the pole at y.

**Proposition 4.1.** *Let W be holomorphic on X∖{y}, W = 1/q+O(1) at y, and suppose that for every polynomial J, with J∘W = Σ_{n=1}^Ns_nq^{-n}+s_0(J)+O(q) at y and A_J := Σs_nq^{-n},*
(4.1) g_J := J∘W-s_0(J)-S_{A_J} ∈ 𝒜 *and* ‖g_J‖ <= ‖K_{A_J}‖.
*Then W(z) ≠ W(x) for all z ∈ O_y and all x ∈ O, x ≠ z. In particular W is injective on O_y.*

*Step 1. A contraction.* J ↦ (s_n) maps the polynomials with J(0) = 0 onto the finite sequences, bijectively. K_{A_J} = Σconj(s_n)K_n is conjugate linear in J, g_J is linear in J, and K_{A_J} = 0 implies g_J = 0. So TK_{A_J} := g_J defines a conjugate linear map with ‖T‖ <= 1 on span{K_n}; it extends to the closure 𝒦_y of the span. If g ⊥ 𝒦_y, then all [g]_{0,n} = 0 (Lemma 2.2), so g = 0 on O_y.

*Step 2. The kernels with the pole z.* For z ∈ O in a disc with the coordinate ζ (ζ(z) is also written z) and c ∈ ℂ let P_c^z be the function of 2.2 with the pole z and the polar part c/(ζ-z), S^z := ½(P_1^z-iP_i^z), K^z := ½(P_1^z+iP_i^z); so P_c^z = cS^z+conj(c)K^z. K^z is taken in 𝒜. By Lemma 2.2 with the base point z
(4.2) ⟨g,K^z⟩ = π(dg/dζ)(z) for g ∈ 𝒜.
So K^z ∈ 𝒦_y for z ∈ O_y (it is orthogonal to every g that vanishes on O_y). For x, x' ∈ O write [G] := G(x)-G(x').
*Claim: for fixed x, x' ∈ O, [S^z]dζ(z) is a holomorphic 1-form in z ∈ O∖{x,x'}, and [TK^z]dζ(z) is a holomorphic 1-form in z ∈ O_y.*
K ↦ [TK] is a bounded conjugate linear functional on 𝒦_y, so [TK] = ⟨k,K⟩ with some k ∈ 𝒦_y, and [TK^z] = πk'(z) by (4.2). In the same way conj([K^z]) is holomorphic in z. For [S^z] let B be a disc with x, x' ∉ B, χ a cut-off with support in B, χ = 1 near a smaller disc B', and z ∈ B'. By 2.2 Re P_c^z = χRe(c/(ζ-z))+w+const, w ∈ 𝒲 with ∫grad w·grad u = ∫uΔ(χRe(c/(ζ-z)))dA for u ∈ 𝒲. w is harmonic near x and x'. The difference of its mean values over small discs around x and x' is a bounded functional on 𝒲/ℝ, so it is ∫grad w·grad u_0 for some u_0 ∈ 𝒲. Hence
(4.3) Re[P_c^z] = ∫u_0Δ(χRe(c/(ζ-z)))dA = Re(cΞ(z)), Ξ(z) := ∫u_0(ζ){Δχ/(ζ-z)-4χ_{ζ̄}/(ζ-z)²}dA(ζ).
Ξ is holomorphic in B', since the braces vanish near B'. As Re[P_c^z] = Re(c([S^z]+conj([K^z]))) for all c, [S^z] = Ξ(z)-conj([K^z]) is holomorphic in B'. The transformation rule under a change of ζ is that of the polar part 1/(ζ-z), that is, of a 1-form in z. ∎

*Step 3. The identity for z near y.* Fix x, x' ∈ O∖{y}. Let the disc {|q| < ρ} be so small that it does not contain x, x', and W is injective there. For z in this disc let q_z = q(z), W_q' = dW/dq, and S^z, K^z be formed with the coordinate ζ = q. *For z near y (how near may depend on x, x')*
(4.4) W_q'(z){1/(W(x)-W(z))-1/(W(x')-W(z))} = [S^z]+[TK^z].
*(i) Series.* Let ρ' = ρ/2. As |[g]_{0,n}| <= Cρ'^{-n}‖g‖ for g ∈ 𝒜, ‖K_n‖² = πn[K_n]_{0,n} gives ‖K_n‖ <= Cnρ'^{-n}. For |q_z| < ρ', K^z = Σ_{n>=1}conj(q_z)^{n-1}K_n: both sides have the scalar product π(dg/dq)(z) = πΣn[g]_{0,n}q_z^{n-1} with g. Use (4.3) for the pole y, the polar part cq^{-n} and a cut-off χ with ∇χ supported in {ρ' < |q| < ρ}: [S_n] = Ξ_n-conj([K_n]), Ξ_n = ∫u_0Δ(χq^{-n})dA = O(n²ρ'^{-n}). The series Σq_z^{n-1}q^{-n} = 1/(q-q_z) converges with its derivatives on supp∇χ; so Σ_nq_z^{n-1}Ξ_n = Ξ(z) and
 [S^z] = Σ_{n>=1}q_z^{n-1}[S_n], [S_n] = O(n²ρ'^{-n}).
*(ii) Polynomials.* Choose ρ_3 < ρ'/2 with |W| <= 2/ρ_3 on |q| = ρ_3, and let z be so near to y that |W(z)| > 2max(2/ρ_3,|W(x)|,|W(x')|) and |q_z| < ρ_3. Put J_M(ω) := Σ_{n=1}^Mc_nω^n, c_n := -W_q'(z)W(z)^{-n-1}. Where |W| <= ½|W(z)|, J_M∘W converges uniformly to
 Φ_z := W_q'(z)/(W-W(z))+W_q'(z)/W(z).
On {|q| < ρ} Φ_z is holomorphic except for a simple pole at z with the residue 1 with respect to q (W is injective there; at y Φ_z is finite). So its Laurent coefficient of q^{-n} on |q| = ρ_3 is q_z^{n-1}, n >= 1, and the coefficients s_n(J_M) satisfy |s_n(J_M)-q_z^{n-1}| <= ε_Mρ_3^n, ε_M → 0. With (i) and ρ_3 < ρ'/2 we get K_{A_{J_M}} → K^z in 𝒜 and [S_{A_{J_M}}] → [S^z]. By (4.1) and Step 1
 [J_M∘W] = [S_{A_{J_M}}]+[TK_{A_{J_M}}] → [S^z]+[TK^z],
and [J_M∘W] → [Φ_z], because |W(x)|, |W(x')| < ½|W(z)|. This is (4.4).

*Step 4. Continuation in z.* Multiply (4.4) by dq(z). The left side is the meromorphic 1-form Λ = dW(z){1/(W(x)-W(z))-1/(W(x')-W(z))} on O_y, the right side a holomorphic 1-form on O_y∖{x,x'} (Step 2). This set is connected, so the two are equal on it, and Λ has no poles in O_y∖{x,x'}. Suppose W(z_0) = W(x) with z_0 ∈ O_y, x ∈ O, z_0 ≠ x. As W has its only pole at y, z_0 ≠ y and x ≠ y. W is not constant on O_y; choose x' ∈ O_y∖{y,z_0} with W(x') ≠ W(x). Then z_0 ≠ x, x', dW/(W(x)-W(z)) has a pole at z_0, and the second term of Λ is holomorphic at z_0. So Λ has a pole at z_0 ∈ O_y∖{x,x'}, a contradiction. **Proposition 4.1 is proved.** ∎

## 5. Theorem F1 and Theorem F2 (a)

**5.1. Necessity.** *F1:* f is an injective holomorphic map with a simple pole at x_0. Proposition 2.3 (case (B)) and the computation of 2.3 give (G_N) for b_n = [f]_{0,n}, t_j = [f]_{j,0}, A_j = [f]_{j,1}, D_j = [f]_{j,2} (t_j ∈ ℂ as f is injective), for every N; the equations in (a), (b) are assumed. *F2 (a):* by Lemma 1 there is t ∈ EMB_0 with D_j = 0, or t_jD_j = A_j², for all j >= 1; its coefficients satisfy (G_N) for all N by F3.

**5.2. Sufficiency: the limit of the solutions.** O is connected (in F1 O = Ω). For every N let (b_n^{(N)}, t_j^{(N)}, A_j^{(N)}, D_j^{(N)}) be a solution of (G_N) with the equations. For J(ω) = ω: s_1 = 1, s_0 = 0, a_n = b_n, J_{j,0} = t_j, J_{j,1} = A_j, J_{j,2} = D_j, S_J = S_1, K_J = K_1. If only one of the numbers z_n, y_{j,i} is not 0, (G_N) says
(5.1) πn|b_n^{(N)}-[S_1]_{0,n}| <= ‖K_1‖‖K_n‖ (n <= N), |t_j^{(N)}-[S_1]_{j,0}| <= ‖K_1‖‖K_{j,0}‖, and the same for A_j, D_j (j <= m_N).
So for each n and j these numbers are bounded in N. For a subsequence b_n^{(N)} → b_n, t_j^{(N)} → t_j, A_j^{(N)} → A_j, D_j^{(N)} → D_j for all n, j >= 1. The equations hold for the limits. For a polynomial J, J(0) = 0, let s_n, s_0, a_k, J_{j,i} be formed with the limits. They are limits of the corresponding numbers for N, each of which depends on finitely many of the unknowns. (G_N) contains the inequalities for all N' <= N, J of degree <= N' and finite vectors. So in the limit
(5.2) |ℓ_J(Y)| <= ‖K_J‖‖Y‖, ℓ_J(Y) := Σπn conj(z_n)(a_n-[S_J]_{0,n})+Σconj(y_{j,i})(J_{j,i}-δ_{i0}s_0-[S_J]_{j,i}),
for all J and all finite sums Y = Σz_nK_n+Σy_{j,i}K_{j,i}. In particular ℓ_J(Y) depends only on Y ∈ 𝒜. By Riesz' theorem there is g_J ∈ 𝒜 with ⟨g_J,Y⟩ = ℓ_J(Y) for all these Y and ‖g_J‖ <= ‖K_J‖. By (2.5)
(5.3) [g_J]_{0,n} = a_n-[S_J]_{0,n} (n >= 1), [g_J]_{j,i} = J_{j,i}-δ_{i0}s_0-[S_J]_{j,i} (j >= 1, i = 0, 1, 2).

**5.3. The function f.** Let f := S_1+g_{J_1}, J_1(ω) = ω; it is holomorphic on X∖{x_0}. By (5.3) f = 1/q_0+Σ_{n>=1}b_nq_0^n near x_0, and [f]_{j,0} = t_j, [f]_{j,1} = A_j, [f]_{j,2} = D_j. For every J the function S_J+s_0+g_J has at x_0 the expansion Σs_nq_0^{-n}+s_0+Σa_nq_0^n of J∘f. Both functions are holomorphic on O∖{x_0}, and O is connected, so
 J∘f = s_0+S_J+g_J on O, hence a.e. on X, and ‖g_J‖ <= ‖K_J‖.
This is (4.1) for W = f, y = x_0. By Proposition 4.1 *f is injective on O.*

**5.4. End of the proofs.** *F1:* f is an injective holomorphic map Ω → S² with f = 1/q_0+O(q_0), and [f]_{j,2} = D_j = 0, or [f]_{j,0}[f]_{j,2} = [f]_{j,1}², for all j >= 1. **Theorem F1 is proved.** ∎
*F2 (a):* f is holomorphic on X (also along the orbits that cross ∂O, because S_1 and g_{J_1} are). With Lemma 3.1(b) ∫_Xh(f)|f'|² = ∫_Oh(f)|df/dz|²dA <= ∫h dA, so f is an embedding by Lemma 3.1(c), f ∈ EMB_0. It satisfies D_j = 0, or t_jD_j = A_j², for all j >= 1. By Lemma 1 the surface with its sign carries a solution of the required kind. **Theorem F2 (a) is proved.** ∎
*Remark.* A_j ≠ 0 is not needed as a condition in (G_N): it follows for the limit from the injectivity of f.

## 6. Theorem F2 (b)

Notation as in (G_N^+). 𝒜_i, S_A^i, K_A^i: base point y_i, coordinate q_i. By Section 3 all of Section 2 holds for the base points y_i ∈ O. Every component of O contains some y_i.

**6.1. Necessity.** Let t ∈ EMB_0 satisfy the equations of Lemma 1. By Lemma 3.1(d) t is injective on O; so b_{i,0} := t(y_i), i >= 1, are different numbers in ℂ, and b_{i,1} := dt/dq_i(y_i) ≠ 0. Let T_i be the expansions of t at the y_i, cut off after the order 3N. w_0 = t and w_i = b_{i,1}/(t-b_{i,0}) are embeddings with a simple pole at y_i, w_i = 1/q_i+O(1). Proposition 2.3 with y = y_i, tested with Σ_kz_kK_k^i+Σ_{j,k}y_{j,k}K_{j,k}^i as in 2.3, gives the inequalities of (G_N^+) for the exact expansions. The cut-off does not change the numbers that occur: at y_i, i >= 1, the coefficient of q_i^k, k <= N, in w_i^n, n <= N, depends on b_{i,l} with l <= n+k+1 <= 2N+1 <= 3N only; at x_0 for i = 0 on b_{0,l}, l <= 2N-1; the coefficients of w_i^n of order k <= N at y_j, j ≠ i, on the b_{j,l} with l <= N, and on b_{i,0}, b_{i,1}. At the ends y_i the equations are b_{i,2} = 0, or b_{i,0}b_{i,2} = b_{i,1}².

**6.2. Sufficiency: limits.** For every N let T_i^{(N)}, 0 <= i <= N', be a solution with the equations; w_i^{(N)} is formed with it. We use (G_N^+) for J(ω) = ω and vectors with one component. *i = 0* (s_0 = 0): b_{0,l}^{(N)} (1 <= l <= N) and b_{j,l}^{(N)} (1 <= j <= N', 0 <= l <= N) are bounded in N for fixed j, l. *i >= 1:* w_i^{(N)} = 1/q_i+s_0^{(N)}+Σ_{k>=1}a_k^{(N)}q_i^k at y_i. At y_0 = x_0 T has a pole, so w_i^{(N)} = 0 there, and the inequality for y_{0,0} is |0-s_0^{(N)}-[S_1^i]_{0,0}| <= ‖K_1^i‖‖K_{0,0}^i‖. So s_0^{(N)} is bounded, and then so are a_k^{(N)} and the coefficients of w_i^{(N)} of every fixed order at every y_j. Pass to a subsequence for which all these countably many numbers converge. So T_j^{(N)} → T_j and w_i^{(N)} → 𝗐_i coefficientwise at every y_j. The equations hold for the limits b_{i,l}; but *b_{i,1} = 0 is not excluded yet.*

**6.3. The functions W_i.** As in 5.2, for each i >= 0 the inequalities for w_i^{(N)} pass to the limit for every J and all finite vectors. As in 5.2, 5.3 (Riesz, with all functionals [·]_{i,k}, k >= 1, and [·]_{j,k}, j ≠ i, k >= 0, on 𝒜_i) there are functions W_i = S_1^i+const+(element of 𝒜_i) on X with the expansion 𝗐_i at every y_j, and g_J^i ∈ 𝒜_i with ‖g_J^i‖ <= ‖K_J^i‖ such that J∘W_i and S_J^i+s_0+g_J^i have the same expansion at every y_j. As every component of O contains some y_j, the two functions agree on O. So Proposition 4.1 holds for W_i and the base point y_i. With O_i := the component of O that contains y_i:
(6.1) W_i(z) ≠ W_i(x) for z ∈ O_i, x ∈ O, x ≠ z.
Let f := W_0 = 1/q_0+Σ_lb_{0,l}q_0^l; at y_j, j >= 1, f = Σ_lb_{j,l}q_j^l. The relations w_i^{(N)}(T_j^{(N)}-b_{i,0}^{(N)}) = b_{i,1}^{(N)} hold as formal Laurent series at every y_j; the coefficients of fixed order converge. So at every y_j, and therefore on O,
(6.2) W_i·(f-b_{i,0}) = b_{i,1} (i >= 1).

**6.4. f is injective on O.** Let O' be a component of O. If x_0 ∈ O', (6.1) for i = 0 gives
(6.3) f(z) ≠ f(x) for z ∈ O', x ∈ O, x ≠ z.
Otherwise take some y_i ∈ O', i >= 1. If b_{i,1} ≠ 0, then f = b_{i,0}+b_{i,1}/W_i by (6.2), and (6.1) gives (6.3). If b_{i,1} = 0, then W_i·(f-b_{i,0}) = 0 on O'; W_i has a pole at y_i, so f = b_{i,0} on O'. Thus on every component f is constant, or (6.3) holds. In both cases the values of f on the components on which f is not constant are taken only once, and f' = 0 on the others. With Lemma 3.1(b)
(6.4) ∫_Xh(f)|f'|² <= ∫h dA for all h >= 0.
Suppose f = b on some component O'. The set {x ∈ X : f(x) = b} is not a null set. By (6.4) and the cut-off argument ([E, proof of 3.1]) it is invariant under φ and ψ. **The surface is connected**, so f = b a.e. on X. But f = 1/q_0+O(q_0) near x_0, a contradiction. So f is not constant on any component, and (6.3) holds on all of them: f is injective on O. In particular b_{i,1} ≠ 0 for all i >= 1.

**6.5. End of the proof.** f is holomorphic on X, and by Lemma 3.1(c) f ∈ EMB_0. At every end y_i, i >= 1, the coefficients of f satisfy b_{i,2} = 0, or b_{i,0}b_{i,2} = b_{i,1}². These are the equations of Lemma 1 (all ends x_j, j >= 1, occur among the y_i). **Theorem F2 (b) is proved.** ∎

## 7. Theorem F2 (c)

c = (H,τ,J) is a folded comb of mass m with (T*), |𝕊| = 2πm, J <= β < ∞ a.e. *Facts used:* E6 (a) (part 2) and Theorem 1 of the sheet, (a)–(c): for every embedding Z of a comb with (T*) the measure ν = e_*(dv/2π) satisfies C(ν) = 0 at ν-a.e. point without mass and has this comb with this embedding (so 𝒞ν(Z) = 1/∂_uZ, and |𝒞ν|²dA is the image of du dv); ν is a solution iff Z is balanced; every finite positive solution arises in this way.

**7.1. The double satisfies the hypotheses of F2.** The sign is ε = 1 on the first copy of {u > H(v)} and -1 on the second one; it jumps along φ only at the folds (flux |𝕊∖A|) and never along ψ.
*x_0 is isolated.* By (C2) H(v) <= J(v,w) <= β a.e. For u > β the class {w : J(v,w) < u} is all of 𝕊. So over u > β the first copy is (β,∞)×𝕊, φ moves u and ψ moves v with speed 1. q_0 := e^{-(u+iv)/m} maps it bijectively onto {0 < |q_0| < e^{-β/m}}, q_0(φ_sx) = q_0(x)e^{-s/m}, q_0(ψ_tx) = q_0(x)e^{-it/m}, du dv = m²|q_0|^{-2}dA(q_0). This is an isolated end with the residue -m; here "J bounded from above" is used.
*The atoms are isolated.* J = -∞ on A_j×A_j and J(v,w) >= b_j for v ∈ A_j, w ∉ A_j. So for u < b_j the class of v ∈ A_j is A_j, and ψ moves along A_j, which closes up to a circle of the length |A_j|. With θ(v) = the length of A_j between a fixed point and v, and m_j = |A_j|/2π, q_j := e^{(u+iθ(v))/m_j} is a natural coordinate with the residue m_j.
*No other loss at infinity:* the sets {max(H(v),-k) < u < k} in both copies have a finite measure. Their boundary is crossed by φ only, at u = k (in the end x_0) and at u = -k on the lines with H(v) < -k: those in the A_j lie in the ends x_j for large k (their flux is <= 2|A_j|, Σ|A_j| < ∞), the others have a flux that tends to 0. This is (N). By E6 (a) the double is a connected surface, and its ends are x_0 and the atoms; it is a.e. open by assumption.

**7.2. Positive solutions and the double.** *c is, up to an additive constant for H and J, the comb of a finite positive solution if and only if the double carries, with the sign ε, a solution with x_0 at ∞.*
Let Z be an embedding of c. By E6 (a) this is the same as an embedding of the double with x_0 at ∞. Its measure is ν_Z = e_*(dv/2π) = ν: both have the Cauchy transform ε/Z_φ = 1/∂_uZ a.e. on Z(Ω) and 0 a.e. outside. So ν_Z is a solution iff Z is balanced. If the double carries a solution with x_0 at ∞, then it is ν_Z for such a Z; it is positive, and c is its comb. Conversely, let c, after the addition of a constant to H and J, be the comb of a finite positive solution ν. ν has this comb with a balanced embedding; a shift of u by the constant gives a balanced embedding of c, and so a solution on the double with x_0 at ∞.

**7.3.** By F2 (a), if O is connected, and by F2 (b) otherwise, the double carries a solution with x_0 at ∞ iff for every N the system (G_N) with D_j = 0, or (G_N^+) with b_{i,2} = 0 at the ends y_i, i >= 1, has a solution. **Theorem F2 (c) is proved.** ∎ *(Without atoms the equations are empty; then every embedding gives a solution, in agreement with the sheet.)*

## 8. Self-check

**No statement had to be changed.** Quoted: the facts of the sheet named in the first input file (existence of embeddings, different end points, ν_Z); [L1] on embeddings as in [E, 2.1]; [E] 1.1, 2.1, 2.3, 2.4 and the cut-off argument in 3.1 (their proofs do not use the double cover except for the parity, which is not needed here); for (c) E6 (a) and Theorem 1 of the sheet. Standard: closed graph theorem, Riesz' theorem, Weyl's lemma.

**Where the hypotheses enter.** A.e. open: only from Section 3 on (F3 does not need it). O connected: 5.3 (identity theorem) and Proposition 4.1. Connectedness of the surface: Lemma 2.1 and 6.4; in 6.4 it excludes that the limit collapses a component of O. (P): Lemma 3.1(b).

**Why (G_N) has to be replaced by (G_N^+) if O is not connected.** With the pole x_0 only, the inequalities control polynomials in t, and Proposition 4.1 gives f(z) ≠ f(x) only for z in the component of x_0. Injectivity on another component needs a pole there.

**Order of the limits.** 5.2, 6.2: J and the vectors fixed, N → ∞ along one diagonal sequence. Step 3 of 4.1: x, x' fixed, then the disc at y, ρ_3, z, then M → ∞.

**Numerical check of the constants in (G_N)** (X = {|q| < 1} without a disc, x_0 = 0, t = 1/q+bq, J of degree 2, P_n, Q_n as slit maps): ⟨g,K_n⟩ = πn[g]_{0,n} for n = 1, 2, and ‖K_J‖²-‖J∘t-s_0-S_J‖² = ∫|J'|²dA over the complement of t(X), both to 8 digits. (Proposition 2.3 only uses that the last integral is >= 0.) The sufficiency part was not tested numerically.

**Points to attack.** Lemma 3.1(b); Proposition 4.1, Step 2 (holomorphic dependence on the pole) and Step 3 (ii); 6.2 (the bound for s_0 through the end x_0) and 6.4. So far only I have checked the text.

**Finished:** 30 December 2026, 08:46 PM PT (started 08:34 PM PT).

