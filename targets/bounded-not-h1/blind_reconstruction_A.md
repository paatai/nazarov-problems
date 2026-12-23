Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): bounded decaying solutions of (Ax)' = −x + G(x) outside H^1

Monday 21 December 2026, 19:16–19:46 PT. Read in the repository: `blind_statements_A.md` and the role "Blind reconstructor" in `targets/ROLES.md`. Read outside the repository: the papers in Section 8.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 for G(x) = B(x,x) | VALID | Section 3 (there every α ∈ (0,1/2) is allowed) |
| Theorem 1 for G ∈ C² near 0, ‖DG(0)‖ < 1 | VALID | Section 3 |
| Theorem 2, and the "if and only if" after it | VALID | Section 4 |
| Theorem 3 | VALID | Section 5 |
| Theorem 1 answers the quoted open problem | YES, as the problem is worded; limits in Section 7 | Section 7 |

No correction of the statements is needed. Sharpenings are listed in Section 9.

**Route.**

1. The solution operator of the linear problem (Av)' = −v + g is in general unbounded on L^∞. It is bounded on L²(t^{2α}dt), 0 ≤ α < 1/2, with a constant that does not depend on A and tends to 1 as α → 0 (scaling and a Schur test).
2. So (1.1) can be solved by contraction in X_α = {x ∈ L² : t^α x' ∈ L²}. This space lies in C ∩ L^∞. The free datum is κ = (x − G(x))_+(0) ∈ Ran(A_+^{1/2−α}).
3. A solution in H^1(0,1) has κ ∈ Ran(A_+^{1/2}). If Ran(A_+) is not closed, choose κ in the first range and not in the second. This gives Theorem 1.
4. Theorem 2 follows from ⟨Ay,y⟩' = 2⟨(Ay)',y⟩ for the difference quotients y of x.
5. Theorem 3 is the same contraction in H^s, s = 1 − α, plus the inverse function theorem.

## 1. Conventions

|·| is the norm of H.

**Imported facts** (textbook statements, used with exactly these hypotheses).
- Spectral theorem: a bounded self-adjoint operator on a separable Hilbert space is unitarily equivalent to multiplication by a bounded real measurable function on L² of a finite measure space. (On a real space, use real polynomials in A for the decomposition into cyclic subspaces.)
- Schur test: if k ≥ 0 and p > 0 are measurable, ∫k(t,τ)p(τ)dτ ≤ c_1p(t) and ∫k(t,τ)p(t)dt ≤ c_2p(τ), then the integral operator with kernel k has norm ≤ (c_1c_2)^{1/2} on L².
- Chain rule: if x ∈ W^{1,1}_loc(J;H) and G is C^1 near the values of x, then G(x) ∈ W^{1,1}_loc and (G(x))' = DG(x)x' a.e.
- Contraction mapping principle; inverse function theorem for a C^1 map between Banach spaces whose derivative at one point is invertible; open mapping and closed graph theorems.

**Constants of G.** Put M = DG(0), m = ‖M‖ < 1, and fix q ∈ (m,1). Since G ∈ C² near 0, there are r_0 > 0 and K < ∞ such that on the ball B_0 = {|x| ≤ r_0} the map G is C², ‖DG‖ ≤ q and ‖D²G‖ ≤ K. Hence |G(x) − G(y)| ≤ q|x − y| and |G(x)| ≤ q|x| on B_0. If M = 0, then q can be taken as small as we like (with a smaller r_0). All solutions below have values in B_0.

**Spectral representation.** H is separable, so A is unitarily equivalent to multiplication by a bounded measurable function a on a real space L²(Ω,ν), ν finite. I identify the two; a function u: (0,∞) → H becomes u(t,ω). Then H_+ = {κ : κ = 0 a.e. on {a ≤ 0}} and u_+ = 1_{a>0}u. For 1/2 ≤ s ≤ 1 let

K_s = Ran(A_+^{s−1/2}) = {κ ∈ H_+ : ‖κ‖²_{K_s} := ∫_{a>0} a^{1−2s}|κ|² dν < ∞}.

Since a ≤ ‖A‖, this norm is equivalent to the graph norm. K_{1/2} = H_+, K_1 = Ran(A_+^{1/2}), and K_1 ⊂ K_s with ‖·‖_{K_s} ≤ C‖·‖_{K_1}. For κ ∈ H_+ put (Tκ)(t,ω) = e^{−t/a(ω)}κ(ω) on {a > 0} and 0 elsewhere, i.e. Tκ = e^{−tA_+^{-1}}κ. Clearly A(Tκ)' = −Tκ.

**Fact (E).** Let w ∈ L¹_loc((0,∞);H) and (Aw)' = −w as distributions. Then for a.e. ω: w(t,ω) = k(ω)e^{−t/a(ω)} if a(ω) ≠ 0, and w(t,ω) = 0 if a(ω) = 0. If also w ∈ L²((t_0,∞);H) for some t_0, then k = 0 a.e. on {a < 0}.
Proof: for each test function φ, ∫(a w φ' − w φ)dt = 0 for a.e. ω. Use a countable set of φ that is dense for C^1 convergence with supports in a common compact set. So for a.e. ω the scalar equation a w' = −w holds. ∎

**Lemma 1 (energy).**
(i) If y ∈ L²_loc(J;H) and Ay ∈ H^1_loc(J;H) on an open interval J, then ⟨Ay,y⟩ ∈ W^{1,1}_loc(J) and ⟨Ay,y⟩' = 2⟨(Ay)',y⟩.
(ii) Let y ∈ L²((t_0,∞);H), Ay ∈ H^1_loc((t_0,∞);H), (Ay)' = −y + g with |g| ≤ q|y| a.e., and let φ be the continuous representative of ⟨Ay,y⟩. Then φ is nonincreasing, φ ≥ 0, and 2(1−q)∫_t^∞|y|² ≤ φ(t) for t > t_0. If A ≠ 0 and c := (1−q)/‖A‖, then φ(t) ≤ e^{−2c(t−t_1)}φ(t_1) for t_0 < t_1 ≤ t.

Proof. (i) Mollify in t. A commutes with mollification and is self-adjoint, so ⟨Ay_η,y_η⟩' = 2⟨(Ay_η)',y_η⟩. As η → 0, y_η → y and (Ay_η)' → (Ay)' in L²_loc, so both sides converge in L¹_loc.
(ii) φ' = 2⟨−y+g,y⟩ ≤ −2(1−q)|y|² ≤ 0. Also |φ| ≤ ‖A‖|y|² ∈ L¹. A nonincreasing integrable function on (t_0,∞) is ≥ 0 and tends to 0; integrate φ' over (t,∞). Finally φ ≤ ‖A‖|y|² a.e. gives φ' ≤ −2cφ. ∎

## 2. The linear operator S on weighted L² spaces

For 0 ≤ α < 1/2 let Y_α = L²((0,∞), t^{2α}dt; H) with norm ‖·‖_α. Since 2α < 1, Y_α ⊂ L¹((0,t_1);H) for every t_1 < ∞, and Y_α ⊂ L²((t_0,∞);H) for every t_0 > 0. For g ∈ Y_α put

- (Sg)(t,ω) = ∫_0^t a^{-1}e^{−(t−τ)/a} g(τ,ω)dτ where a > 0,
- (Sg)(t,ω) = ∫_t^∞ |a|^{-1}e^{−(τ−t)/|a|} g(τ,ω)dτ where a < 0,
- (Sg)(t,ω) = g(t,ω) where a = 0.

**Lemma 2.**
(i) ‖Sg‖_α ≤ C_α‖g‖_α, where C_α depends only on α, C_0 = 1, and C_α → 1 as α → 0.
(ii) v = Sg satisfies (Av)' = −v + g on (0,∞), and |A_+v_+(t)| ≤ ∫_0^t|g|dτ → 0 as t → 0.
(iii) ‖ASg‖_{L²((0,∞);H)} ≤ C'‖g‖_α with C' = C'(α,‖A‖).

Proof. By Fubini everything reduces to scalar bounds for S_a that are uniform in a ∈ [−‖A‖,‖A‖]; the case a = 0 is trivial.

(i) The dilation g ↦ g(|a|·) conjugates S_a to S_{±1} and multiplies the norm of L²(t^{2α}dt) by a constant. So only S_1 and S_{−1} matter. For S_{−1}: t^α ≤ τ^α when t < τ, so t^α|S_{−1}g(t)| ≤ ∫_t^∞ e^{−(τ−t)}τ^α|g(τ)|dτ, and the norm is ≤ 1. For S_1: t^α|S_1g(t)| ≤ ∫_0^t k(t,τ)τ^α|g(τ)|dτ with k(t,τ) = e^{−(t−τ)}(t/τ)^α. Schur test with p(t) = t^{−α}:

∫_τ^∞ k(t,τ)p(t)dt = p(τ), and ∫_0^t k(t,τ)p(τ)dτ = p(t)∫_0^t e^{−(t−τ)}(t/τ)^{2α}dτ.

Put β = 2α < 1 and τ = t(1−u). Since t e^{−tu} ≤ 1/(eu),

∫_0^t e^{−(t−τ)}(t/τ)^β dτ ≤ 1 + t∫_0^1 e^{−tu}[(1−u)^{−β} − 1]du ≤ 1 + ε(β), where ε(β) = e^{-1}∫_0^1 u^{-1}[(1−u)^{−β} − 1]du.

ε(β) is finite for β < 1, and ε(β) → 0 as β → 0 (monotone convergence). So C_α = (1 + ε(2α))^{1/2}.

(ii) For a.e. ω, v(·,ω) solves a v' = −v + g(·,ω); integrate against test functions and use Fubini. Moreover (A_+v_+)(t,ω) = ∫_0^t e^{−(t−τ)/a}g(τ,ω)dτ on {a > 0}; apply Minkowski's inequality.

(iii) Write |g(τ)| = τ^{−α}k(τ), so ‖k‖_{L²} = ‖g‖_α. Let a > 0. The part of |∫_0^t e^{−(t−τ)/a}g dτ| with τ < 1 is ≤ e^{−(t−1)_+/a}∫_0^1 τ^{−α}k dτ ≤ e^{−(t−1)_+/a}(1−2α)^{−1/2}‖k‖, and its L²(dt) norm is ≤ (1+a/2)^{1/2}(1−2α)^{−1/2}‖k‖. The part with τ > 1 is ≤ (e^{−·/a}1_{>0}) * k, with L² norm ≤ a‖k‖. Let a < 0. The part of ∫_t^∞ e^{−(τ−t)/|a|}|g|dτ with τ < 1 vanishes for t ≥ 1 and is ≤ (1−2α)^{−1/2}‖k‖ for t < 1. The part with τ > 1 has L² norm ≤ |a|‖k‖. ∎

## 3. Proof of Theorem 1

### 3.1 The space X_α

For 0 < α < 1/2 let X_α be the space of x ∈ L²((0,∞);H) with weak derivative x' ∈ Y_α. For 0 < s < t, by the Cauchy–Schwarz inequality,

(3.1) |x(t) − x(s)| ≤ ∫_s^t τ^{−α}·τ^α|x'|dτ ≤ (1−2α)^{−1/2}|t−s|^{1/2−α}‖x'‖_α.

So x ∈ C([0,∞);H). Averaging |x(t)| ≤ |x(s)| + (1−2α)^{−1/2}‖x'‖_α over s ∈ (t,t+1),

(3.2) sup_{t≥0}|x(t)| ≤ ‖x‖_{L²} + (1−2α)^{−1/2}‖x'‖_α.

From ∫_0^∞ t^{2α}e^{−2t/a}dt = c_α a^{1+2α}, c_α = Γ(1+2α)2^{−1−2α}, for 0 ≤ α < 1/2 and κ ∈ H_+,

(3.3) ‖(Tκ)'‖²_α = c_α∫_{a>0} a^{2α−1}|κ|²dν = c_α‖κ‖²_{K_{1−α}}, and ‖Tκ‖²_{L²} = ½∫ a|κ|²dν ≤ C‖κ‖²_{K_{1−α}}.

For f ∈ X_α put 𝒮f = f − AS(f'). Since (AS f')' = −Sf' + f' by Lemma 2(ii),

(3.4) (𝒮f)' = S(f'), A(𝒮f)' = −𝒮f + f, (𝒮f − f)_+(0) = 0,

(3.5) ‖(𝒮f)'‖_α ≤ C_α‖f'‖_α, ‖𝒮f‖_{L²} ≤ ‖f‖_{L²} + C'‖f'‖_α.

### 3.2 Solutions with prescribed κ

**Proposition 3.** Let 0 < α < 1/2 and C_α m < 1. (If DG(0) = 0, in particular if G(x) = B(x,x), every α ∈ (0,1/2) is allowed.) There are ρ, C > 0 such that for every κ ∈ K_{1−α} with ‖κ‖_{K_{1−α}} ≤ ρ there is x ∈ X_α with values in B_0 and
(a) x = Tκ + 𝒮(G(x)); hence Ax ∈ C^1([0,∞);H), (Ax)' = −x + G(x) for all t ≥ 0, and (x − G(x))_+(0) = κ;
(b) ‖x'‖_α + ‖x‖_{L²} ≤ C‖κ‖_{K_{1−α}}.

Proof. Write G(x) = Mx + Q(x). Then Q(0) = 0, DQ(0) = 0 and ‖D²Q‖ ≤ K on B_0. On X_α use the norm ‖x‖_λ = (‖x'‖²_α + λ‖x‖²_{L²})^{1/2} with 0 < λ ≤ 1.

*Linear part.* By (3.5) and (Mx)' = Mx', for every η > 0,

‖𝒮Mx‖²_λ ≤ C_α²m²‖x'‖²_α + λ(1+η)m²‖x‖²_{L²} + λ(1+1/η)C'²m²‖x'‖²_α.

Choose η with (1+η)m² < 1 and then λ with C_α²m² + λ(1+1/η)C'²m² < 1. Then ‖𝒮M‖ ≤ θ < 1 in the norm ‖·‖_λ. (If M = 0, take λ = 1 and θ = 0.)

*Nonlinear part.* Let ‖x‖_λ, ‖y‖_λ ≤ R and w = x − y. By (3.2), |x|, |y| ≤ c_λR with c_λ = λ^{−1/2} + (1−2α)^{−1/2}; let c_λR ≤ r_0. By the chain rule (Q(x))' = DQ(x)x', and

|(Q(x)−Q(y))'| ≤ ‖DQ(x)‖|w'| + ‖DQ(x)−DQ(y)‖|y'| ≤ Kc_λR|w'| + K|w||y'|, |Q(x)−Q(y)| ≤ Kc_λR|w|.

With sup|w| ≤ c_λ‖w‖_λ this gives ‖Q(x)−Q(y)‖_λ ≤ 3Kc_λR‖w‖_λ.

*Fixed point.* Let Φ(x) = Tκ + 𝒮(G(x)). By the two estimates and (3.5), ‖Φ(x)−Φ(y)‖_λ ≤ (θ + C_1R)‖x−y‖_λ ≤ θ'‖x−y‖_λ, θ' = (1+θ)/2, if R is small. By (3.3), ‖Φ(0)‖_λ = ‖Tκ‖_λ ≤ C_2‖κ‖_{K_{1−α}} ≤ (1−θ')R if ‖κ‖_{K_{1−α}} ≤ ρ. So Φ has a fixed point x in the ball of radius R, and ‖x‖_λ ≤ (1−θ')^{-1}C_2‖κ‖_{K_{1−α}}. By (3.4), Ax' = −Tκ − 𝒮(G(x)) + G(x) = −x + G(x). The right side is continuous on [0,∞). Also (x−G(x))_+(0) = κ + (𝒮G(x) − G(x))_+(0) = κ. ∎

### 3.3 The trace of an H^1 solution

**Lemma 4.** Let x ∈ H^1((0,1);H) have values in B_0 and solve (1.1) on (0,1), and let κ = (x − G(x))_+(0). Then κ ∈ Ran(A_+^{1/2}) and ∫_{a>0} a^{-1}|κ|²dν ≤ C∫_0^1|x'|²dt with C = 2(1+‖A‖) + (1+q)².

Proof. Let z = x − G(x) = −Ax'. Then z ∈ H^1((0,1);H) and |z'| ≤ (1+q)|x'|. For a.e. ω with a = a(ω) > 0 we have z(·,ω) ∈ H^1(0,1), z(0,ω) = κ(ω) (both are limits of z(t_j,ω) for a suitable sequence t_j → 0), and z(t,ω) = −a x'(t,ω). Let ℓ = min(1,a). Averaging |z(0,ω)|² ≤ 2|z(t,ω)|² + 2t∫_0^t|z'(·,ω)|² over t ∈ (0,ℓ),

|z(0,ω)|² ≤ (2/ℓ)∫_0^1|z(t,ω)|²dt + ℓ∫_0^1|z'(t,ω)|²dt.

Divide by a. Since |z|² = a²|x'|², a/ℓ = max(a,1) ≤ 1+‖A‖ and ℓ/a ≤ 1,

a^{-1}|κ(ω)|² ≤ 2(1+‖A‖)∫_0^1|x'(t,ω)|²dt + ∫_0^1|z'(t,ω)|²dt.

Integrate over {a > 0}. ∎

### 3.4 End of the proof

*Step 1: the datum.* Fix α ∈ (0,1/2) with C_α m < 1. By hypothesis there are λ_n ∈ σ(A) ∩ (0,1) with λ_{n+1} < λ_n/4. The intervals I_n = (λ_n/2, 2λ_n) are disjoint neighbourhoods of points of σ(A), so 1_{I_n}(A) ≠ 0. Choose unit vectors e_n ∈ 1_{I_n}(A)H ⊂ H_+; they are orthogonal and have disjoint supports in Ω. Let κ_0 = Σ_n λ_n^{1/2}e_n. Then

∫ a^{2α−1}|κ_0|²dν ≤ Σ_n λ_n(λ_n/2)^{2α−1} ≤ 2Σ_n λ_n^{2α} < ∞, and ∫ a^{-1}|κ_0|²dν ≥ Σ_n λ_n(2λ_n)^{-1} = ∞.

So κ_0 ∈ K_{1−α} and κ_0 ∉ Ran(A_+^{1/2}). Let κ = ςκ_0 with ς > 0 small, and let x be the solution of Proposition 3.

*Step 2: regularity.* x ∈ C([0,∞);H). If ∫_0^1|x'|²dt were finite, Lemma 4 would give κ ∈ Ran(A_+^{1/2}). So ∫_0^1|x'|²dt = ∞. On the other hand ∫_{t_0}^∞|x'|²dt ≤ t_0^{−2α}‖x'‖²_α < ∞ and x ∈ L². So x(t_0+·) ∈ H^1((0,∞);H) for every t_0 > 0.

*Step 3: decay.* Let v = x' and c = (1−q)/‖A‖. For every t_0 > 0: v ∈ L²((t_0,∞);H), Av = (Ax)' = −x + G(x) ∈ H^1_loc, and (Av)' = −v + DG(x)v with |DG(x)v| ≤ q|v|. By Lemma 1(ii), φ = ⟨Av,v⟩ satisfies 2(1−q)∫_t^∞|v|² ≤ φ(t) ≤ e^{−2c(t−1)}φ(1) for t ≥ 1, and φ(1) ≤ 2∫_{1/2}^1 φ dt ≤ 2‖A‖∫_{1/2}^1|v|²dt ≤ 4‖A‖‖v‖²_α. Since x(t) → 0 as t → ∞,

|x(t)| ≤ ∫_t^∞|v|dτ ≤ Σ_{k≥0}(∫_{t+k}^∞|v|²)^{1/2} ≤ Σ_{k≥0}(φ(t+k)/(2(1−q)))^{1/2} ≤ C‖v‖_α e^{−ct}, t ≥ 1.

For 0 ≤ t ≤ 1 use (3.2). With (b) of Proposition 3, |x(t)| ≤ C''‖κ‖_{K_{1−α}}e^{−ct} for all t ≥ 0, where C'' and c do not depend on κ. Take ς so small that C''ς‖κ_0‖_{K_{1−α}} ≤ δ. ∎

## 4. Proof of Theorem 2

Let σ(A) ∩ (0,ε) = ∅. Then a ≥ ε a.e. on {a > 0}, so A_+ has a bounded inverse on H_+ with norm ≤ 1/ε. Let δ = r_0 and let x be a weak solution with N := ‖x‖_{L^∞(0,∞)} ≤ δ.

*x ∈ L².* By Lemma 1(i), φ = ⟨Ax,x⟩ satisfies φ' = −2|x|² + 2⟨G(x),x⟩ ≤ −2(1−q)|x|² and |φ| ≤ ‖A‖N². So ∫_s^t|x|² ≤ (φ(s)−φ(t))/(2(1−q)) ≤ ‖A‖N²/(1−q) for all 0 < s < t. Hence ‖x‖²_{L²(0,∞)} ≤ ‖A‖N²/(1−q).

*Difference quotients.* Let h > 0 and y(t) = (x(t+h) − x(t))/h. Then y ∈ L²((0,∞);H), Ay ∈ H^1_loc, and (Ay)' = −y + g with g = (G(x(·+h)) − G(x))/h, |g| ≤ q|y|. By Lemma 1(ii), for a.e. t > 0,

2(1−q)∫_t^∞|y|² ≤ ⟨Ay,y⟩(t) ≤ ⟨A_+y_+,y_+⟩(t) ≤ ‖A‖|y_+(t)|².

*The gap.* x_+ = A_+^{-1}(Ax)_+ ∈ H^1_loc((0,∞);H) and x_+' = A_+^{-1}(−x + G(x))_+, so |x_+'| ≤ (1+q)N/ε a.e. Hence |y_+(t)| ≤ (1+q)N/ε for all t > 0. Let t → 0:

∫_0^∞|y|²dt ≤ ‖A‖(1+q)²N²/(2(1−q)ε²), uniformly in h.

The y are bounded in L²((0,∞);H) and tend to x' as distributions when h → 0. So x' ∈ L²((0,∞);H) with the same bound, and ‖x‖_{H^1(0,∞)} ≤ C‖x‖_{L^∞(0,∞)}. ∎

**The equivalence.** A_+ is injective and self-adjoint on H_+. Its range is closed if and only if A_+ ≥ ε on H_+ for some ε > 0, i.e. 1_{(0,ε)}(A) = 0, i.e. σ(A) ∩ (0,ε) = ∅ ((0,ε) is open). So if Ran(A_+) is not closed, Theorem 1 gives, for every δ, a decaying solution bounded by δ and outside H^1. If Ran(A_+) is closed, Theorem 2 excludes such solutions for small δ.

## 5. Proof of Theorem 3

### 5.1 Facts about H^s, 1/2 < s < 1

Let [f]²_s = ∫_0^∞∫_0^∞ |f(t)−f(τ)|²|t−τ|^{−1−2s}dtdτ and ‖f‖²_{H^s} = ‖f‖²_{L²} + [f]²_s for f: (0,∞) → H. By Fubini, [f]²_s = ∫[f(·,ω)]²_s dν. Constant operators satisfy [Mf]_s ≤ ‖M‖[f]_s.

(5.1) H^s ⊂ C([0,∞);H) and sup|f| ≤ Λ_s‖f‖_{H^s}. (The even reflection has seminorm ≤ 2[f]_s on R, because t+τ ≥ |t−τ|. On R use Plancherel and 2s > 1.)

(5.2) *Hardy's inequality* (Lemma 5): ∫_0^∞ |f(t)−f(0)|²t^{−2s}dt ≤ 𝖧_s[f]²_s.

(5.3) |f(0)|² ≤ (2/ℓ)‖f‖²_{L²} + 2ℓ^{2s−1}𝖧_s[f]²_s for every ℓ > 0. (Average |f(0)|² ≤ 2|f(t)|² + 2|f(t)−f(0)|² over (0,ℓ) and use t^{−2s} ≥ ℓ^{−2s}.)

(5.4) For κ ∈ H_+: ‖Tκ‖²_{L²} = ½∫a|κ|²dν and [Tκ]²_s = γ_s∫_{a>0}a^{1−2s}|κ|²dν, where γ_s = [e^{−t}]²_s ∈ (0,∞). (Scaling t → at.) So Tκ ∈ H^s if and only if κ ∈ K_s, and T is an isomorphism of K_s onto a closed subspace ℰ_s of H^s.

(5.5) X_α ⊂ H^{1−α} with [x]_{1−α} ≤ C‖x'‖_α, 0 < α < 1/2. Proof: [x]²_{1−α} = 2∫_0^∞ h^{−3+2α}(I_1+I_2)dh with I_1 = ∫_h^∞|x(t+h)−x(t)|²dt and I_2 = ∫_0^h|x(t+h)−x(t)|²dt. First, I_1 ≤ h²∫_h^∞|x'|²dτ, and ∫_0^∞h^{−1+2α}∫_h^∞|x'|²dτdh = (2α)^{-1}‖x'‖²_α. Second, I_2 ≤ h(∫_0^{2h}|x'|dτ)², and ∫_0^∞h^{−2+2α}(∫_0^{2h}|x'|dτ)²dh ≤ C‖x'‖²_α by the classical Hardy inequality ∫_0^∞u^{β−2}(∫_0^u g)²du ≤ (2/(1−β))²∫_0^∞u^β g²du, g ≥ 0, β = 2α < 1. (It follows from u^{-1}∫_0^u g = ∫_0^1 g(su)ds and Minkowski's inequality in L²(u^β du), since ∫_0^1 s^{−(1+β)/2}ds = 2/(1−β).) ∎

**Lemma 5.** (5.2) holds with 𝖧_s < ∞ depending only on s, and 𝖧_s ≤ C(1−s) for 3/4 ≤ s < 1.

Proof. For k ∈ Z let W_k = (2^k, 2^{k+3}), g_k(h) = ∫_{2^k}^{2^{k+3}−h}|f(t+h)−f(t)|²dt for 0 < h < 7·2^k, and g_k(h) = 0 for h ≥ 7·2^k. The integral that defines [f]²_s, taken over W_k×W_k, equals 2∫_0^∞g_k(h)h^{−1−2s}dh. Almost every point lies in at most three of these squares, so

(i) Σ_k∫_0^∞ g_k h^{−1−2s}dh ≤ (3/2)[f]²_s.

From |f(t+2h)−f(t)|² ≤ 2|f(t+2h)−f(t+h)|² + 2|f(t+h)−f(t)|² we get g_k(2h) ≤ 4g_k(h). So σ_i = ∫_{2^i}^{2^{i+1}}g_kh^{−1−2s}dh satisfies σ_{i−1} = 2^{2s}∫_{2^i}^{2^{i+1}}g_k(h/2)h^{−1−2s}dh ≥ 2^{−2(1−s)}σ_i. Summing the geometric series, σ_i ≤ (1−2^{−2(1−s)})∫_0^∞g_kh^{−1−2s}dh ≤ 2(1−s)∫_0^∞g_kh^{−1−2s}dh. For E_k := σ_k + σ_{k+1} + σ_{k+2} and by (i),

(ii) Σ_kE_k ≤ min(3/2, 9(1−s))[f]²_s.

Let J_k = (2^k,2^{k+1}), R_k = (3·2^k,4·2^k), and let r_k be the mean of f over R_k. The sets J_k, R_k, R_{k+1} lie in W_k. We have 2^k < |t−τ| < 3·2^k on J_k×R_k, and 2·2^k < |t−τ| < 5·2^k on R_k×R_{k+1}. So

∫_{J_k}|f−r_k|²dt ≤ 2^{−k}∫_{J_k}∫_{R_k}|f(t)−f(τ)|²dτdt ≤ 2^{−k}(3·2^k)^{1+2s}E_k ≤ 27·2^{2sk}E_k,

|r_k−r_{k+1}|² ≤ 2^{−2k−1}∫_{R_k}∫_{R_{k+1}}|f(t)−f(τ)|²dτdt ≤ 2^{−2k−1}(5·2^k)^{1+2s}E_k ≤ 64·2^{(2s−1)k}E_k.

f is continuous at 0, so r_j → f(0) as j → −∞ and |r_k−f(0)| ≤ 8Σ_{j<k}2^{(s−1/2)j}E_j^{1/2}. By Young's inequality for sequences, Σ_k2^{−(2s−1)k}|r_k−f(0)|² ≤ 64D_s²Σ_kE_k with D_s = Σ_{i≥1}2^{−(s−1/2)i} < ∞. Finally

∫_{J_k}|f−f(0)|²t^{−2s}dt ≤ 2^{−2sk}(2∫_{J_k}|f−r_k|²dt + 2·2^k|r_k−f(0)|²).

Sum over k: the left side of (5.2) is ≤ (54 + 128D_s²)Σ_kE_k. Use (ii); D_s is bounded for s ≥ 3/4. ∎

### 5.2 The solution operator on H^s

For f ∈ H^s define 𝒮f in the spectral representation by
- (𝒮f)(t,ω) = f(0,ω) + ∫_0^t a^{-1}e^{−(t−τ)/a}(f(τ,ω)−f(0,ω))dτ = e^{−t/a}f(0,ω) + (Sf)(t,ω) where a > 0,
- (𝒮f)(t,ω) = (Sf)(t,ω) where a ≤ 0.

**Lemma 6.** (A𝒮f)' = −𝒮f + f and (𝒮f)_+(0) = f_+(0). Moreover [𝒮f]_s ≤ C*_s[f]_s with C*_s = (1+𝖧_s/s)^{1/2}, and C*_s → 1 as s → 1. Also ‖𝒮f‖_{L²} ≤ ‖f‖_{L²} + (‖A‖/2)^{1/2}|f(0)|.

Proof. The equation and the trace are clear. Let a > 0 and let F(t) = f(t,ω) − f(0,ω) for t > 0 and F = 0 for t < 0. Since ∫_{−∞}^0(t−τ)^{−1−2s}dτ = t^{−2s}/(2s),

[F]²_{s,R} = [f(·,ω)]²_s + (1/s)∫_0^∞|f(t,ω)−f(0,ω)|²t^{−2s}dt ≤ (1+𝖧_s/s)[f(·,ω)]²_s.

On (0,∞), 𝒮f = f(0,ω) + k_a*F with the probability density k_a(t) = a^{-1}e^{−t/a}1_{t>0}. By translation invariance and Minkowski's inequality [k_a*F]_{s,R} ≤ [F]_{s,R}. For a < 0, 𝒮f(t) = ∫_0^∞|a|^{-1}e^{−r/|a|}f(t+r,ω)dr, and the same argument gives [𝒮f]_s ≤ [f]_s. Integrate over Ω. The L² bound follows from Lemma 2(i) with α = 0 and ‖e^{−t/a}‖²_{L²(0,∞)} = a/2. ∎

**Lemma 7.** Let U = {x ∈ H^s : ‖x‖_{H^s} < r_0/Λ_s}. The map x ↦ G(x) is C^1 from U to H^s, with derivative y ↦ DG(x)y.

Proof. For bounded continuous P: [0,∞) → L(H), let N(P) = sup‖P‖ + [P]_s, where [P]_s is defined with the operator norm. From |P(t)y(t)−P(τ)y(τ)| ≤ ‖P(t)‖|y(t)−y(τ)| + ‖P(t)−P(τ)‖|y(τ)|,

(5.6) ‖Py‖_{H^s} ≤ C N(P)‖y‖_{H^s}.

For x ∈ U let P_x = DG(x(·)); then N(P_x) ≤ q + K[x]_s. *x ↦ P_x is continuous for N.* Let x_n → x in U. Then sup‖P_{x_n}−P_x‖ ≤ K sup|x_n−x| → 0. Write P_{x_n}(t)−P_{x_n}(τ) = J_n(t,τ)[x_n(t)−x_n(τ)] with J_n(t,τ) = ∫_0^1D²G(x_n(τ)+θ(x_n(t)−x_n(τ)))dθ, and J(t,τ) in the same way for x. Then ‖J_n‖, ‖J‖ ≤ K and J_n → J pointwise, since D²G is continuous. The increment of P_{x_n}−P_x is J_n[(x_n−x)(t)−(x_n−x)(τ)] + (J_n−J)[x(t)−x(τ)]. So [P_{x_n}−P_x]_s ≤ K[x_n−x]_s + (∫∫‖J_n−J‖²|x(t)−x(τ)|²|t−τ|^{−1−2s}dtdτ)^{1/2} → 0 by dominated convergence.
Now G(x+y)−G(x)−DG(x)y = ∫_0^1(P_{x+θy}−P_x)y dθ, and by (5.6) its H^s norm is ≤ C sup_{0≤θ≤1}N(P_{x+θy}−P_x)‖y‖_{H^s} = o(‖y‖_{H^s}). By (5.6) again the derivative depends continuously on x. Finally G(0) = 0. ∎

### 5.3 End of the proof

**Choice of s_0.** If DG(0) = 0, let s_0 = 1/2. Otherwise choose s_0 ∈ (1/2,1) with C*_s m < 1 and C_{1−s} m < 1 for all s ∈ (s_0,1), where C_{1−s} is the constant C_α of Lemma 2 for α = 1−s; this is possible by Lemmas 2 and 6. (s_0 depends only on ‖DG(0)‖, not on A.) Fix s ∈ (s_0,1) and α = 1−s. Choose q ∈ (m,1) (and r_0) so that C_α q < 1.

**(a) Equation and fixed point.** *x ∈ U solves (1.1) if and only if x = 𝒮(G(x)) + Tκ for some κ ∈ K_s. Then κ = (x−G(x))_+(0).*
"If" follows from Lemma 6. Conversely let x ∈ U be a solution and w = x − 𝒮(G(x)) ∈ H^s. Then (Aw)' = −w, and w ∈ L². By Fact (E), w = Tκ with κ = w_+(0) = x_+(0) − G(x)_+(0) ∈ H_+. By (5.4), κ ∈ K_s.

**(b) The manifold.** Let F(x) = x − 𝒮(G(x)), a C^1 map U → H^s with F(0) = 0 and DF(0) = 1 − 𝒮M. This operator is invertible. Indeed, use the equivalent norm ‖f‖²_{s,λ} = [f]²_s + λ‖f‖²_{L²}. By Lemma 6 and (5.3), for η, ℓ > 0,

‖𝒮Mf‖²_{s,λ} ≤ C*_s²m²[f]²_s + λ(1+η)m²‖f‖²_{L²} + λ(1+1/η)(‖A‖/2)m²((2/ℓ)‖f‖²_{L²} + 2ℓ^{2s−1}𝖧_s[f]²_s).

Choose η with (1+η)m² < 1, then ℓ so large that the coefficient of λ‖f‖²_{L²} stays below 1, then λ so small that the coefficient of [f]²_s is below 1. So ‖𝒮M‖_{s,λ} < 1. By the inverse function theorem there is r_1 > 0 such that for every r ≤ r_1 F is a C^1 diffeomorphism of U_r = {‖x‖_{H^s} < r} onto an open set V_r ∋ 0. By (a),

𝓜_r := {x ∈ U_r : x solves (1.1)} = (F|_{U_r})^{-1}(V_r ∩ ℰ_s).

ℰ_s is a closed subspace of H^s. So 𝓜_r is a C^1 submanifold of H^s, and x ↦ κ = T^{-1}F(x) is a global C^1 chart of 𝓜_r onto the open neighbourhood T^{-1}(V_r) of 0 in K_s. By (a) this chart is κ = (x−G(x))_+(0).

**(c) Which solutions are in H^1.** Let x ∈ 𝓜_r have the trace κ. If x ∈ H^1((0,∞);H), then κ ∈ Ran(A_+^{1/2}) by Lemma 4. Conversely let κ ∈ Ran(A_+^{1/2}) = K_1 (its K_1 norm may be large).
If r is small, then ‖κ‖_{K_s} is small, and Proposition 3 with α = 1−s gives a solution x̂ ∈ X_α with the same trace κ. By (5.5) x̂ ∈ H^s and ‖x̂‖_{H^s} ≤ C‖κ‖_{K_s} < r_1. By (a), F(x̂) = Tκ = F(x), so x̂ = x. Thus x ∈ X_α and, by Proposition 3(a) and (3.4), v = x' is a fixed point of

W(w) = S(DG(x)w) + (Tκ)'.

On Y_α and on Y_0 = L² the map W is a contraction, with constants C_αq < 1 and q < 1 (Lemma 2(i) and ‖DG(x(t))‖ ≤ q). By (3.3) (Tκ)' ∈ Y_α ∩ Y_0, because κ ∈ K_1 ⊂ K_s. So W has a fixed point in Y_α ∩ Y_0. By uniqueness in Y_α it is v. Hence x' = v ∈ L² and x ∈ H^1((0,∞);H). ∎

**Cross-check.** Theorem 3 gives the main point of Theorem 1 a second time: if Ran(A_+) is not closed, then K_1 ≠ K_s, and small κ ∈ K_s∖K_1 give bounded solutions outside H^1.

## 6. Special and degenerate cases, sharpness, and one limit

1. **G = 0.** x = Tκ. All three theorems are visible: ∫_0^∞|x'|² = ½∫a^{-1}|κ|²dν. The content of Theorem 1 is that this persists for every G.
2. **An explicit nonlinear case.** H = ℓ², A = diag(a_n), a_n ↓ 0, B(x,x)_n = x_n². Then x_n(t) = c_ne^{−t/a_n}/(1+c_ne^{−t/a_n}), |c_n| ≤ 1/2, c ∈ ℓ². Here κ_n = x_n(0) − x_n(0)² = c_n/(1+c_n)², and ∫_0^∞|x_n'|² is comparable to c_n²/a_n. So x ∈ H^1 if and only if κ ∈ Ran(A_+^{1/2}), as claimed.
3. **A_+ = 0** (e.g. A = 0 or A ≤ 0). Then K_s = {0}, and 0 is the only small bounded solution: ⟨Ax,x⟩ ≤ 0 and, by Lemma 1, ≥ 0 and ≥ 2(1−q)∫_t^∞|x|². The negative spectrum may accumulate at 0; it does not produce solutions outside H^1. A kernel of A only gives the equation x_0 = G(x)_0; it is covered (S = identity there).
4. **‖DG(0)‖ < 1 is sharp.** For G(x) = x we have (Ax)' = 0. If A is injective, the only decaying solution is 0, so Theorem 1 fails; for H = R, A = 1 the small constants contradict Theorem 2.
5. **The constant in Theorem 2** must blow up as ε → 0: x = δe^{−t/ε}e with Ae = εe, G = 0 has ‖x'‖_{L²} = δ(2ε)^{−1/2}.
6. **Numerics** (`code_blind_A/`, only a sanity check). Truncations with a_i = ±2^{−i}, i < N ≤ 40, a dense random B with |B(x,y)| ≤ |x||y|, and κ_i = 2^{−i/2}/4: sup|x| and ∫t^{2α}|x'|² stay bounded in N, while ∫_0^1|x'|² grows like N/32, the value for G = 0. With κ_i divided by 1+i all three stay bounded. `check_constants.py` and `check_hs.py` test the bounds of Lemmas 2, 5, 6 and the growth in item 7; no violation was found.
7. **There is no full L^∞ manifold in general.** *There are a bounded bilinear B and an A such that arbitrarily small h ∈ H_+ exist for which no bounded solution of (1.1) on (0,∞) has x_+(0) = h.*
   Let H_+ = ℓ²({0,1,…}) and H_− = ℓ²({1,2,…}), with A = diag(2^{−i}) on H_+ and A = diag(−2^{−j}) on H_−. Let (Θξ)_j = Σ_{i≥1, i≠j}ξ_i/(j−i) (norm ≤ π), and B(x,x) = (0, x_0^+Θx^+) with values in H_−. For a bounded solution x_i^+(t) = h_ie^{−2^it}, and x_j^−(t) = ∫_t^∞2^je^{−2^j(τ−t)}(x_0^+Θx^+)_j(τ)dτ. So x_j^−(0+) = h_0(Γh)_j with Γ_{ji} = (j−i)^{-1}(1+2^{i−j}+2^{−j})^{-1} for i ≥ 1, i ≠ j. By Fatou's lemma Σ_j|x_j^−(0+)|² ≤ sup|x|² < ∞.
   But Γ is unbounded on ℓ²: for h_i = N^{−1/2}, 1 ≤ i ≤ N, and N/2 ≤ j ≤ N, the terms with i < j are ≥ N^{−1/2}/(2(j−i)), and those with i > j are ≤ N^{−1/2}2^{−(i−j)} in absolute value. So (Γh)_j ≥ N^{−1/2}(½ln(N/2) − 1), and |Γh| ≥ 2^{−1/2}(½ln(N/2) − 1) → ∞. By the closed graph theorem there is h' ∈ ℓ² with Γh' ∉ ℓ². Take h = (h_0, ςh') with small h_0, ς ≠ 0. ∎
   So the bounded solutions of this equation are not parametrized by a neighbourhood of 0 in H_+. This is not one of the claims; it is used only in Section 7.
8. **The hypothesis of Theorem 1 is invariant under congruence, and it holds for the reduced Boltzmann equation.** *Let Z: H' → H be bounded with bounded inverse and A' = Z*AZ. If σ(A) ∩ (0,ε) ≠ ∅ for every ε > 0, then the same holds for A'.*
   Proof. Take λ_n ∈ σ(A), λ_n ↓ 0, unit vectors u_n ∈ 1_{(λ_n/2,2λ_n)}(A)H, and w_n = Z^{-1}u_n. Then |A'w_n| = |Z*Au_n| ≤ 2‖Z‖λ_n and ⟨A'w_n,w_n⟩ = ⟨Au_n,u_n⟩ ≥ λ_n/2. If σ(A') ∩ (0,ε') = ∅ and p_n = 1_{(0,∞)}(A')w_n, then ε'|p_n| ≤ |A'p_n| ≤ |A'w_n|. So λ_n/2 ≤ ⟨A'p_n,p_n⟩ ≤ |A'p_n||p_n| ≤ 4‖Z‖²λ_n²/ε', which is false for large n. ∎
   Application. By [PZ1, (4.2)–(4.4)], a perturbation w of an equilibrium that tends to 0 at infinity solves (Aw)' = 2B(u_±,w) + B(w,w), where B has values in a space V with dim V^⊥ < ∞ and the block A_11 of A on V^⊥ is invertible. Then w = v − A_11^{-1}A_12v with v ∈ V, and (Ãv)' = Ev + D(v,v) with Ã = A_22 − A_21A_11^{-1}A_12, E self-adjoint and negative definite, D bounded and bilinear. So x = (−E)^{1/2}v solves (1.1) with G bilinear and A_red = (−E)^{−1/2}Ã(−E)^{−1/2}. By block elimination A is congruent to A_11 ⊕ Ã, and A_11 acts on a finite-dimensional space. So A_red inherits the hypothesis from A. For the Boltzmann equation A is the multiplication by ξ_1/⟨ξ⟩ and σ(A) = [−1,1]. Hence, under the hypotheses (H1)–(H5) of [PZ1], which according to that paper hold for hard spheres, there are small bounded solutions that converge exponentially to the equilibrium and are not in H^1.

## 7. Does Theorem 1 answer the quoted open problem?

**Yes, as the problem is worded.** In the source (Section 5, journal and arXiv versions) the quoted sentence is followed by: "(Here, we showed that solutions that are eventually small in L^∞ in fact decay to this manifold, but did not produce any such.)" So the request is an existence statement: produce L^∞ decaying solutions that are not small in H^1 and whose tails lie on the H^1 manifold of [PZ1]. The solutions of Theorem 1 have all the required properties.

- *Class.* Every G in the class (1.2) of the source is covered, every bounded bilinear B, and every A for which such solutions with small sup norm can exist at all (Theorem 2).
- *L^∞ and decaying.* |x(t)| ≤ δe^{−ct}.
- *Not small in H^1.* The H^1 norm is infinite, already on (0,1). (Solutions with small sup norm and a finite but arbitrarily large H^1 norm exist too: in Theorem 3 take κ ∈ K_1 small in K_s and large in K_1, and use Lemma 4.)
- *Backward extension.* ‖x(t_0+·)‖_{H^1(0,∞)} ≤ (1+t_0^{−α})(‖x'‖_α+‖x‖_{L²}), which is small when κ is small compared with min(1,t_0^α) in K_{1−α}. So x(t_0+·) is an orbit of the manifold of [PZ1], which consists of all solutions that are small in H^1(0,∞). x extends this orbit backward by the time t_0 as a small bounded solution and leaves H^1 exactly at t = 0.
- *Notion of solution.* x is a weak solution in the sense of [NZ], and also a mild solution in the sense of [PZ1]: x = T(x_+(0)) + S(G(x)) with x_+(0) ∈ H_+ (Lemma 2 with α = 0 and Fact (E)).
- *The motivating example.* The theorem applies to the reduced steady Boltzmann equation (Section 6, item 8).

The statement is not trivial: the solution operator is unbounded on L^∞, and one needs a space between H^1 and L^∞ on which it is bounded. It is also not hard once such a space is chosen.

What Theorem 1 does **not** give, and what a paper should say:

- solutions that are large in L^∞ (global stable manifold, heteroclinic orbits, large shocks). The source names this as a separate problem;
- a description of *all* small bounded solutions. [PZ3] asks for a "full" stable manifold over the whole space H_+. Theorem 3 gives the part over K_s, s < 1. By item 7 of Section 6 a full one over a neighbourhood of 0 in H_+ does not exist for general bounded B.

## 8. Literature

- [NZ] F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), no. 4, 729–, arXiv:2203.14862 (read completely). Theorem 1.3: every weak solution in L^∞ is C^∞ for t > 0 and decays exponentially. Lemma 1 above is the energy method of that paper; I re-proved everything that I use. The case G = 0 of Theorem 1 is implicit there (diagonal flow, semigroup T_s).
- [PZ1] A. Pogan, K. Zumbrun, Kinet. Relat. Models 12 (2019), 1–36, arXiv:1607.03028 (introduction and open problems read). H^1 manifold with parameter in dom(|·|^{1/2}). They remark that smaller manifolds in H^s, s ≥ 1, can be constructed, and say that one wants manifolds "in the weakest possible space". The range 1/2 < s < 1 is not treated.
- [PZ3] A. Pogan, K. Zumbrun, *Reverse norms and L^∞ exponential decay…*, J. Math. Anal. Appl. 475 (2019), 190–202, arXiv:1701.04443 (read completely). If the "reversed norm" space {∫sup_t|x(t,ω)|²dν < ∞} is stable under B, they get a stable manifold over all small h ∈ H_+. **So for these special B the existence of bounded decaying solutions outside H^1 already follows from [PZ3, Theorem 1.5]**, although it is not stated there: h ↦ κ is a local diffeomorphism of H_+, and Ran(A_+^{1/2}) contains no ball of H_+; use Lemma 4. They also show that the condition fails for some bounded B, and they could not verify it for the Boltzmann equation. [NZ] does not cite this paper. A write-up of Theorem 1 should cite it.
- Search on 21 December 2026 (preprint server by authors and keywords, a citation index, a general web search). The index lists no paper that cites [NZ] and ten papers that cite [PZ1]. Five of these ten are by the authors of [PZ1] and [NZ] and not later than [NZ]. The other five (shock profiles, Riemann solutions, a BGK model) mention [PZ1] only as background, according to a text search in each of them. I found no solution of the quoted problem for general B or G, no version of Theorem 2, and no H^s manifold with s < 1. Such a search cannot exclude an overlooked source.

**Literature verdict:** Theorem 1 for general G, Theorem 2, and Theorem 3 (s < 1) appear to be new. The tools are standard (weighted L² bounds, Gagliardo norms, the trace theorem, contraction mapping). The special case above must be credited to [PZ3].

## 9. Corrections and sharpenings

No correction is necessary. The proofs give a little more:

1. In Theorem 1, c = (1−q)/‖A‖ works for every q ∈ (‖DG(0)‖,1) and small δ; it does not depend on δ. In addition ∫_0^∞t^{2α}‖x'‖²dt < ∞ for a prescribed α ∈ (0,α_0), with α_0 = 1/2 if DG(0) = 0.
2. In Theorem 2 the proof gives C of order ε^{-1} for small ε. No decay of x is assumed; it follows.
3. If Ran(A_+) is not closed, then K_1 is a dense meagre subset of K_s (open mapping theorem). So in the chart κ the H^1 solutions are a dense meagre subset of the manifold of Theorem 3: the generic small H^s solution is bounded, decaying and outside H^1.
4. *The restriction s > s_0 is needed only for the chart κ, not for the manifold.* For every s ∈ (1/2,1) and every G with ‖DG(0)‖ < 1 the small H^s solutions form a C^1 manifold modelled on K_s. Proof: give H^s((0,∞);H) the quotient norm of restrictions from H^s(R;H), the latter with the norm (∫(1+ω²)^s|f̂|²dω)^{1/2}. Let Ef be the extension of f of minimal norm. Let Nf be the restriction to (0,∞) of the function on R whose Fourier transform is (1+iωA)^{-1} times that of Ef; then (ANf)' = −Nf + f on (0,∞). E commutes with constant operators, because M and M^T preserve the subspace of functions vanishing on (0,∞), hence also its orthogonal complement. So ‖Mf‖ ≤ m‖f‖ and ‖Nf‖ ≤ ‖f‖, and 1 − NM is invertible. The small solutions are the x with x − N(G(x)) = Th, h ∈ K_s (Fact (E) and (5.4)). Apply the inverse function theorem as in Section 5.3(b). ∎
5. If G ∈ C^{k+1} near 0, the same proof gives a C^k manifold.
