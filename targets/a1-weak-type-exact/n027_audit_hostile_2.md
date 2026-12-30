Curated by Paata Ivanisvili

# N027 (b): hostile audit 2 of constructor_A.md (md5 0c3d8e5800be88e3bac03ccf0780caea)

Auditor 2. Part: Section 1 (setting, reductions), Theorem 2, Theorem 7, Theorem 8, Theorem 9.
Started 29 December 2026, 7:47 PM PT; interim verdict 8:01 PM; final version 8:45 PM PT. No other reader's report was opened.

## Verdicts
**No fatal error. All theorems of my part are correct; the wording of Theorem 9(c) and of the summary must be corrected (it claims more than is proved).**

| claim | verdict |
|---|---|
| Section 1 (setting, reductions, Lemma 1) | VALID |
| Theorem 2 (a): C(Q) > 2Q for all Q > 1 | VALID |
| Theorem 2 (b), (c): both directions of the asymptotics, all d | VALID (recomputed line by line; own tests in high precision and own value iteration agree) |
| Theorem 7 | VALID WITH FIXES (one paragraph added in Section 3: link with the function 𝐁^loc on Ω) |
| Theorem 8 | VALID (given the audited file [As]) |
| Theorem 9 (a), (b), for every Q > 1 and every d | VALID (one harmless slip in the proof of (8.14)) |
| Theorem 9 (c), "not definable in any o-minimal expansion of the real field" | VALID |
| Theorem 9 (c), second sentence, and the Status lines 10, 15 | VALID WITH FIXES (complete text in Section 6) |

## Issues
| no. | place | issue | class |
|---|---|---|---|
| 1 | lines 10, 149, 803; blind statement 9(c) | "even if integrals and solutions of first-order equations are allowed": proved only for functions of ONE variable (and parametric integrals of globally subanalytic functions); integrals with parameters in general are an open problem | to be fixed |
| 2 | lines 10, 139, 800 | "infinitely many pieces": proved for the second-order coefficient, not for 𝐁_Q itself except in the sense of definable pieces | to be fixed |
| 3 | lines 10, 15, 773, 813 | "negative answer", "only an infinite, recursive description is possible": the explicit function U* of Theorem 3 is not given by such formulas either (proof in Section 6), so Theorem 9 does not close the problem | to be fixed |
| 4 | Theorem 7, line 806 ff. | link U^loc – 𝐁^loc missing; "least" should be "least nonnegative" | to be fixed (text in Section 3) |
| 5 | (8.14) | G₁ is concave only for a′ ≤ a₄ | cosmetic (text in Section 5) |
| 6 | Section 1; 8.3; 8.5; 8.8 | general weights; segments through crossing points; kink of h₃; k ≤ C₀ log Q for the class d | cosmetic |
| 7 | Section 10, item 4 | cite arXiv:2204.01336 and the known difference between dyadic and continuous classes | credit |

## 1. Setting and reductions (Section 1, Lemma 1)

| step | what I checked | result |
|---|---|---|
| definition of 𝐁_Q | compared with (3.1)-(3.2) of the source file of arXiv:1612.03958: finite sums for φ, ψ, arbitrary A₁ weights, \|ε_J\| ≤ 1 | the same function. Remark (cosmetic): the source allows general weights, the text only step weights. No difference: if φ, ψ are constant on the cubes of generation n, replace ω by its averages ω_n over them; ω{ψ≥0}, ⟨\|φ\|ω⟩, ⟨ω⟩ do not change, [ω_n] ≤ [ω], min ω_n ≥ inf ω; now use Lemma 1(d) (𝐁 does not increase in x₅). One sentence should be added |
| Lemma 1(a) | one multiplier per cube: all z_i−z on one line, \|da+db\| ≤ \|da−db\| iff da·db ≤ 0; A₁ condition at the root | ok |
| Lemma 1(b) | the value of ω off E is (s−η)/(1−η) > s, possibly > Q; but cubes off E have constant ω and cubes containing E have mean ≤ s | ok |
| Lemma 1(d) | raising the mean from the leaves upwards | ok |
| (1.2) | duality in x₃ (including slope 0), C = inf{c: U(0,−c,Q)=0}: U even and concave in x, U(z,s)/s nondecreasing, U(0,−c,s) ≥ 0, monotone in y | ok |

## 2. Theorem 2

**(a) VALID.** Recomputed: Step 1 (z=(z₊+z₋)/2, w₊/m₊=Q, U(2Q,Q,(Q+1)/2) ≥ 0), Step 2 (value at ζ=ξ is −(Qξ/2)(1+2ξ)/(1+ξ); v₀ = QE²/(8(1+2^{n−1}E)); slope −(Q/2)(1+λ), λ ≤ E), Step 3. n=1 gives C(Q) > 2Q for every Q > 1. The order (1/8)(Q−1)²log₂² follows.

**(b), (c), lower bounds: VALID.**

| step | my check | result |
|---|---|---|
| y(u,v) ≥ N^{−1}(1+(N−1)κ(1−u))y(u,Nv) | means of v and w; V(ζ₊,w₊,w₊/Q)=w₊y; second point on the segment (0,2Q,Q)–(2Q,2Q,1) | ok |
| (7.3), n steps | product of n factors ≥ 1+n(N−1)κ(1−u), y(u,1)=u | ok |
| (P2) | v(u−v)/(1−v)−uv = −v²(1−u)/(1−v) | ok |
| (P3), number of steps | N^{−n} ≈ κ𝓁², \|ν_n\| ≈ 𝓁/K_d → ∞, n log N/𝓁 → 1; the chord from ν_n to ν′ | ok |
| Lemma 4 | F* is C¹, −F*_uu = u²−2ν, chord error ≤ u*·2h·(u*−√(2ν′)) ≤ 4h², e(ν−h) ≤ e(ν)+4h² | ok |
| end | y(u₁,−ζ) > 0 for ζ < δ²f₁/(u₁+C₁δ), corner argument, 2f₁/u₁ → 1/6 | ok |

**(b), (c), upper bounds (8.1-8.6): VALID.** Order of the constants: ε → σ, C_σ, θ, λ, μ, c, u₀, A(d), C₂(A), C₁ → κ small (all "O" depend on ε, d only). r = θδ, T = 1+(c+3ε)δ² depend on κ.

| step | my check | result |
|---|---|---|
| Lemma 3, obstacle | ȳ_p ≥ κp−T\|u−v\|: true at u=v and u=1, concave minus affine between | ok |
| Lemma 3, one step | several children with w_i > Q: j = the one with the largest p_j > p; for the others Qp_i+p_i(w_i−Q) ≤ Qȳ_q−q(Q−w_i), q = p_j ≥ p_i; the mean uses only (C) with weight 1/N, then −p_j(Q−w) ≤ −p(Q−w). So jumps with probability k/N, k ≥ 2, need no extra condition | ok |
| G1, G2, G3, h₂, h₃ | λ/μ²=1−ε, λ/μ=(1+ε)³; G*_νν ≤ 2(1−u); G_uu ≤ 4/ε; h₂(1) ≤ ε; h₃″ ≥ ε; G3 for u ≥ u₀ needs log(u₀/(θK_d𝓁)) ≥ −ε𝓁 | ok |
| (8.2) | ω−1−log ω ≤ 0.7r^{−2} ⇒ ω ≤ r^{−2}; xφ′−φ = x−1+A log x ≥ 0 | ok |
| (8.3), (8.4) | κKC_σ𝓁r = (1+ε)δ²ε/2 ≤ εδ² = part of −δ²h₃″; 1−σ ≤ v\|σ′\|; (u+r)²Φ″ ≤ (1+A)(u+r)/(v+r) | ok |
| v<0, v=0, u<0 | −2T(1−u)(1−v)^{−3}+(2−ε)(1−u) ≤ (6δ−ε)(1−u); slopes at 0 by (G3), (G2) | ok |
| mixed derivative, four lines, diagonal | T+O(δ) resp. T(1−v)^{−2}−δG_uν; through a crossing point (e.g. (0,0)) a segment is a limit of segments that avoid it, so concavity follows by continuity | ok (this half sentence should be added) |
| (B) | −Φ_ω(π) = r²φ*(ω)−(π−r²)φ′(ω); minimum over t costs (κKrΛ)²/0.9 ≤ κ²K²r²C₂φ*/0.9 ≤ C₁κ·κKr²φ* | ok |
| Lemma 5 | LHS−RHS concave in ξ; ξ=ω: convexity; ξ=1: J(√x) ≥ 0; J₀ ~ ((log N)/N)(2s−1); coefficient of A ≥ c₀(s−1)²; N=2: J′ = log 2−s log(1+s^{−2}) | ok |
| (C), reductions | 𝒟(α,β): ∂_β𝒟 = ϖ[F′(mid)−F′(β)] ≥ 0, ∂_α𝒟 ≤ 0, so both replacements lower 𝒟; Γ does not decrease; p₊ ≤ (T+2κK𝓁)u₊v₊ also for u₊ ≥ 1 | ok |
| (C), decomposition | X = (u₊−u₋)(v₋−v₊)[ϖ avg−ϖ² avg] ≥ 0; K_dφ*(ω) ≤ u₊v/r² ≤ (√x−1)²; no error term is left: (C) is exact for ALL jumps | ok ("y♭ has bounded second derivatives": except the concave kink of −h₃ at u₀, harmless, it does not enter y♭_uv) |
| 8.6 | T ûv̂ = uv+(c+3ε)uδ²+o(δ²); 2𝓁ûv̂−Φ(π) ≤ ûv̂(𝓁+o(𝓁)) for ν<0 | ok |

## 3. Theorem 7: VALID (one paragraph to be added)

| step | my check | result |
|---|---|---|
| existence of U^loc | the class (i)-(iii) contains U^{(1)}; every member is ≥ s(1_{y≥0}−\|x\|); infimum keeps (i)-(iii) | ok |
| monotone in y, symmetric | translation y → y+h, h > 0, and reflection keep the class | ok |
| boundary values, also at s=Q | s₀ = (s−x/X)/(1−x/X) ≤ Q for s < Q and X large; s=Q by (ii) | ok |
| (8.7b) | 4.3 at (a,2b), s = Q−(Q−1)a·2b/4, needs 2b ≤ 2; sum = Q−(a+b)/2+ab/4−aD/(4Q) | ok |
| (8.7a): (8.7c) | t ≥ 1: (b−2)²/(4b)+κ/b−ϵb² > 0; discriminant −¾κ+(33/64)κ² < 0; t < 1: (1+κb₀/2)(1−κb₀/4) ≥ 1 | ok |
| (8.7a): (i), (ii), (iii) for T | diagonal jump −(ω_p+½−aω_p′)(da−db) ≤ 0; for (ii) ω_{p₀}(b) = S̃(b)−½ because t(z) ≥ 1 or b ≤ 2t(z) | ok |
| conclusion for every Q > 1 | U^{(d)}−U^loc ≥ (κab/32)(b−4a) > 0 for 0 < 4a < b ≤ 1 | ok |
| (8.7) | η = kh/(1+h); second point has s ≥ Q(1−k) since the difference is k²h/(1+h) ≥ 0; n → ∞ | ok |
| C^loc > 2Q; Q → 1 | y(½,v)/v → ∞; 7.2 with K_d → 1; upper bound: ω(p) ≤ x, so ȳ_p = ȳ₀ at p = ȳ₀ | ok |
| Q → ∞, lower | [As] §3 without the jump lemmas; convexity of α by minimality; θ ≥ ½ from 2−σ/θ > 0 for all σ < 1 | ok |
| Q → ∞, upper | sup over F ≥ \|x\|m of a jointly concave function; B₁ of [As] without (P2) | ok |

**Paragraph to be added (link with the function 𝐁).** Theorem 7 speaks about U^loc, the sheet about the least function 𝐁^loc on Ω. Let 𝓕 be the set of f ≥ 0 on Ω that are concave for fixed x₅ on segments with |dx₂| ≤ |dx₁|, do not increase in x₅, and are ≥ x₅β for x₄ = x₅; 𝐁^loc = inf 𝓕 ∈ 𝓕 (it is homogeneous by minimality). For homogeneous f ∈ 𝓕 the function U_f(x₁,x₂,s) = sup_{x₃≥|x₁|}[f(x₁,x₂,x₃,s,1)−x₃] has (i)-(iii) (partial supremum of a jointly concave function; V_f = sup_{x₃≥|x₁|m}[f(x₁,x₂,x₃,w,m)−x₃] does not increase in m), so U^loc ≤ U_{𝐁^loc}. Conversely f₀(x) = inf_{K>0}[x₅U^loc(Kx₁,Kx₂,x₄/x₅)+Kx₃] is in 𝓕 (f₀ ≥ 0 because U^loc ≥ −|x|; f₀ ≥ x₅β at x₄ = x₅ because U^loc(·,1) ≥ U₁), so 𝐁^loc ≤ f₀ and U_{𝐁^loc} ≤ U^loc. Hence U_{𝐁^loc} = U^loc ≠ U^{(d)}, so 𝐁^loc ≠ 𝐁_Q, and C^loc is the constant of 𝐁^loc. Also 𝐁^loc has the exact values of Theorem 1(c) on x₃ = |x₁|x₅, x₄ < Qx₅ (4.3 uses only boundary values and concavity, and these are available for every f ∈ 𝓕: for x₁ > 0, x₁+x₂ ≥ 0 use the segment from (0,x₁+x₂,0,s₀,1), where f ≥ s₀ by (ii′), to (X,x₁+x₂−X,X,1,1), X → ∞); so prescribing this boundary value does not help.
*Wording:* "the solution of the boundary value problem" must be read as "the least function with (i)-(iii)". 𝐁_Q itself has (i)-(iii). By the proof of Proposition 6 it is, for x₅ < x₄ < Qx₅, the least concave function (in the sense of (i)) with its own boundary values on x₄ = x₅ and x₄ = Qx₅; what the differential form misses is the condition that determines the values on x₄ = Qx₅, which for 𝐁_Q is the non-local inequality (2.4).

## 4. Theorem 8: VALID (uses the audited file [As] = targets/weak-type-supersolution/constructor_A_asymptotics.md; I re-read §3 and §4 of it and checked every change)

| step | my check | result |
|---|---|---|
| new Lemma 1(d) | means of x, y, σ with weights ϖ, 1−ϖ; for σ₊ ≤ 1 use u(0,·,·) ≥ −1/Q; convexity of α leaves (1−ϖ)D[α(y+Y)−α(y₋)] | ok |
| averaging | the arguments of α differ by Y/(1−ϖ), so the gain is D\|x\|; e^L(1−ϖ)ϕ(x/(1−ϖ),·) = h(L−log q,·) | ok: N_−(σ′) ≤ qN_−(σ) |
| θ ≥ 1 | θ < 1 gives q ≥ N_−(θ/2)/N_−(1−) > e/2 > 4/3 ≥ q | ok (here d ≥ 2 is needed) |
| θ ≥ θ_d | N₊(θ/2) ≥ (θ/2)N₊(1−), N_−(1−) ≥ N_−(θ/2)/q > 0; (θ/2)e^{2/θ−1} decreases on [1,2] (log-derivative (θ−2)/θ²) from e/2 to 1 | ok; θ₂ = 1.0197, θ₃ = 1.2427 |
| profile G, μ > 0 | −θ′G″ = (1+G′)², D+G(1−D)−G(1) = θ′log(n(1−D+τ)/n(1+τ)), max n = n(θ′/2), θ′ < 2 | ok |
| (C0)-(C4) for 1 ≤ θ < 2 | (12) of [As] needs C₂ ≥ 2θ (there θ < 1, C₂ ≥ 2); here C₂ ≥ 16M₁ > 128, ok; (C4) with 32/r | ok |
| reduction (C)_d | v̂/σ nondecreasing, v̂ nondecreasing and concave in σ; one-step argument of Lemma 3 with p ∈ [0,∞) | ok |
| Δ_α, Cases 1-3 | A ≤ min(½M₁Y²,(1+ϵ₁)\|Y\|), (1−ϖ)A′ ≤ (1+ϵ₁)\|Y\|, cϖω₀−b = b; Case 2: cancellation of log(Qx), (1−ϖt)log((1−ϖt)q) ≥ log q−ϖη(1+log q); Case 3: Ψ₀″ = C₂Q on (z,x), Ψ₀ convex beyond | ok |
| order of parameters | ω₀, τ, ϵ₁ → r, x₀, η → κ₁, C₂ → Q | consistent |
| k ≤ C₀ log Q for the class d (needed in the averaging of [As]) | not mentioned in 8.8; it follows from the upper bound in 8.8 (or from Theorem 4 and C^{(d)} ≤ C*) | ok, half a sentence should be added |

## 5. Theorem 9 (a), (b): VALID for every Q > 1 and every d

Order of the constants in the proof of the upper bound: d, Q → ε → b_*, K → η ≤ ϖε → x₁, φ₂, y₃ → (constants C, c) → δ, ε₂ → a₄ → a₃. Consistent; C, c depend on Q, so nothing is uniform in Q (nothing is claimed).

| step | my check | result |
|---|---|---|
| facts from Section 5 that are used | (W2), (W3), (W4), (I1)-(I3), S_b ≥ 0: I recomputed them (not the lower bound 5.5). Only the supersolution side of Theorem 3 is needed | ok |
| (8.13) | ϖw₊ = ϖQ+(1−ϖ)D; second point = (1−θ)(α,b′,Q)+θ(b′,b′,s′); the sum gives exactly (8.13) | ok |
| induction for λ_n | α = na/(n+1) is the optimal choice; λ_{n+1} ≤ (1−ϖ)[λ_n n²/(n+1)²+κb_n/(8(n+1))] = κ(b_{n+1}/16)(n+2)/(n+1) | ok |
| Lemma 6 | H̃_Q = h̃ because h̃(b,b) ≥ b−Q; (8.12) is (C) of Lemma 3 with Qȳ_p = Q−(a+b)/2+H̃_t; for e(ζ) = 0 it follows from (i), (ii); obstacle by concavity between a = 0 and a = b | ok |
| φ, y°, 𝒴, (Y1)-(Y3) | recomputed and tested (check_theorem9_auxiliary.py, d = 1..5): y°, φ convex, slopes strictly monotone, 𝒴[φ](b_n) = y°(b_n), (1−ϖ)y₃(ϱb) = φ₂+ϖε | ok |
| (F1), (F2) | −S_a = bκ/8 (b ≤ 2), κ/(2b) (b ≥ 2) up to 1+O(a); N = (a′−b)k_b or ≤ −2a′/b³+Ca² | ok |
| h̃ concave | h̃_aa ≤ −κ(c−Cδ²), h̃_ab > 0, for b ≥ 2+x₁ h_bb ≤ −ca against \|e_bb\| ≤ Ca² | ok |
| (8.14), G ≥ h̃ | min over a′ of c_b(a−a′)²+φ₂wa′²; for a′ ≥ a: w(a′)^{1/2} ≥ w^{1/2}−δ log(a′/a) (also when w(a′) = 0) | ok |
| (8.14), G concave | contact with H_τ only for a′ ≥ ηa/8; **small fix**: G₁ is concave only for ηa/16 ≤ a′ ≤ a₄, not for a′ > a₄ (there −(1−a′/a₄)y₃″ ≥ 0 at the kinks of y₃). Harmless: G = H_τ for a′ ≥ a₄, G ≤ H_τ, equality at a′ = a₄, so G is concave across a′ = a₄ | ok with this change |
| (8.12), t₊ ≥ a₃ | a(t₊) ≥ 2a₃, so H̃_{t₊} ≤ H_{t₊}−e, H_{t₊}(ζ₋) = h(ζ₋) | ok |
| (8.12), t₊ < a₃ | (W4): a₊ ≤ 2t₊, b₊ < 2a₃ < b, so b₋ > b, a₋ ≤ a ≤ a₊, t₊ ≥ a/2; b₊ > −2a₃; bracket ≥ 0; then (8.15) in the three ranges of b | ok: all admissible jumps are covered, also with a₋ < 0 or b₊ < 0 |
| (b) | Ψ_a(K) = Q−Kfa+h^d(Ka,K(2+a)); convex functions of b, so locally uniform convergence; minimum at K = f+O(a^{1/2}) | ok |

## 6. Theorem 9 (c): the logic, and what is not proved

**First sentence: VALID.** If 𝐁_Q (as a subset of ℝ⁶, Q a fixed real constant) is definable in an o-minimal expansion of (ℝ,+,·,<), then F(a,f) = a^{−2}[Q−f²a/(2+a)−𝐁_Q(1,−1−a,1+(1−f)a,Q,1)] is definable on {0<a<1, 0<f<1−ϖ}; the pointwise limit for a → 0+ exists by (b), and its graph is given by a first-order formula (∀ε∃δ∀a…), so f ↦ κf²q_d(2f) is definable; by piecewise C¹-smoothness of definable one-variable functions it has finitely many corners in (0,1−ϖ). But it has a corner at every f = (1−ϖ)^n, n ≥ 2 (the slopes of q_d on neighbouring intervals differ strictly; f² ≠ 0). Contradiction. Multiplication is needed, so "in any o-minimal structure" (Status, line 10) must read "in any o-minimal expansion of the real field". The formulas with algebraic functions, powers, exp, log, restricted analytic functions are covered (ℝ_{an,exp}). The list U^loc, U^{(1)}, U^{(2)}, …, U* of pairwise different functions: ok.

**Issue 1 (to be fixed, not fatal): "even if integrals and solutions of first-order equations are allowed" says more than is proved.** Speissegger's theorem gives an o-minimal structure that contains the antiderivatives ∫_a^x g(t)dt and the solutions y(t) of y′ = F(t,y) as functions of ONE variable (or of C¹ functions f with ∂_if = F_i(x,f), all i). It does not cover integrals ∫g(t,x)dt or solutions in which the variables x of 𝐁 enter as PARAMETERS. Whether parametric integrals of functions definable in ℝ_{an,exp} lie in one o-minimal structure is open: R. Cluckers, G. Comte, J.-P. Rolin, T. Servi, arXiv:2304.04538, Introduction: "there is no known general o-minimal universe in which all such parametric integrals are definable (and indeed incompatibility results … suggest that such a universe might not exist)"; T. Kaiser, J. Ruppert, arXiv:1710.07085, Introduction: "So far there is no general result as formulated as a question in Van den Dries" (Current Developments in Mathematics 1998, p. 147). Known: parametric integrals of globally subanalytic functions are finite sums of products of globally subanalytic functions and their logarithms, so they are definable in ℝ_{an,exp} (G. Comte, J.-M. Lion, J.-P. Rolin, Illinois J. Math. 44 (2000), 884-888; R. Cluckers, D. J. Miller, Duke Math. J. 156 (2011)). The point matters: S(a,b) in (2.2), i.e. the formulas of Theorem 3, ARE integrals with a parameter b. So the text excludes less than it says. The same sentence stands in the Status (line 10), in Theorem 9(c) (line 149), in blind_statements_A.md and in the LaTeX text of Section 11.

**Issue 2 (to be fixed, wording): "𝐁_Q has infinitely many pieces".** Proved: the second-order coefficient at the boundary part a = 0 has infinitely many corners, and they accumulate only at f → 0 (every compact subinterval of (0,1−ϖ) contains finitely many). Corners of a limit do not give corners of 𝐁_Q for a > 0 (example: a²((f−f₀)²+a)^{1/2}). So "infinitely many pieces" is proved only in the sense "no finite partition into definable pieces with definable formulas", e.g. no finite semianalytic partition with functions analytic up to the boundary.

**Issue 3 (to be fixed): the function U* of Theorem 3, which the text calls "solved completely", has the same defect.** *Claim: for no Q > 1 is U* definable in ℝ_{an,exp} or in its Pfaffian closure.* Proof. For fixed b₀ ≥ c* and 0 < a < c* (I1) gives A(a) = b₀−h(a,b₀)−(b₀−a)∂_ah(a,b₀); so if U* is definable, then A and its inverse r are definable. In these structures a definable function of one variable is real-analytic off a finite set (analytic cell decomposition: van den Dries-Miller; for the Pfaffian closure Lion-Speissegger, Duke Math. J. 103 (2000)), so r would be C^∞ on (m_J,Q) for some J, m_j = Q(1−κ^j). Put R(m) = r(1+κm), P_k(m) = ∫₀^m(R(m)−r(m′))^{−k}dm′. Differentiating P₁ = ½ gives r = R−1/(R′P₂), R′ > 0, and P_k′ = (R−r)^{−k}−kR′P_{k+1}. Let m₀ ∈ (m_{J−1},Q); then R is C^∞ near m₀. If r is C^i near m₀, then all P_k are C^{i+1} there (induction), so r is C^{i+1}; hence r is C^∞ near m₀. Going down from J to 0 we get r ∈ C^∞(0,Q); but r has a corner at 1. ∎
So "not given by finitely many formulas of this kind" does not separate the dyadic function from the explicitly solved one. (For the dyadic function non-definability is proved in EVERY o-minimal expansion of the field, which is more.) Consequently the words "by Theorem 9 only an infinite, recursive description is possible" (lines 15, 813; similarly 773) must not be read as "the problem is closed": an explicit recursive description like the one of Theorem 3 is not excluded, and it is not given. Also formulas with the integer part of a logarithm, natural in dyadic problems, are not excluded: q_d itself is such a formula (n = ⌊log(2/b)/log ϱ⌋). And nothing is said about 𝐁_Q on compact parts of the domain away from f = 0, a = 0, or about C(Q).

### Complete texts of the fixes
*Line 10:* "**Theorem 9.** For the source and every Q > 1 (and for every d): the exact second-order behaviour of 𝐁_Q at a part of the boundary {x₂ = −|x₁|, x₄ = Qx₅}. The second-order coefficient has infinitely many corners. So 𝐁_Q is not definable in any o-minimal expansion of the real field; in particular it is not given by finitely many formulas with algebraic functions, powers, exp, log and restricted analytic functions, also if functions of one variable that are antiderivatives or solutions of first-order equations built from them are added (precise statement: Theorem 9(c)). In this sense there is no closed formula like (2.8) of the source for 𝐁_Q. (The function of Theorem 3 is not given by such formulas either; an explicit recursive description of 𝐁_Q is not excluded, and it is not known.)"
*Title of Theorem 9 (line 139):* "(for every Q > 1 and every d the dyadic function is not definable in an o-minimal expansion of the real field)".
*Theorem 9(c), second sentence (line 149):* "In particular, for no Q > 1 is 𝐁_Q given by finitely many formulas, valid in finitely many regions that are described by equations and inequalities between such formulas, if the formulas are composed of algebraic functions, powers, exp, log and real-analytic functions on compact boxes. This remains true if one adds, repeatedly, functions of one variable that are antiderivatives of functions already obtained or solutions of y′ = F(t,y) with a C¹ function F already obtained, and integrals ∫g(t,x)dt with parameters x if g is globally subanalytic. Integrals or solutions that depend on parameters in other ways are not covered (it is not known whether they are definable in an o-minimal structure). The same classes of formulas do not contain the function U* of Theorem 3 either."
*Lines 15, 773, 813:* "by Theorem 9 a description by finitely many formulas of the type named there is impossible; an explicit recursive description is not known".
*LaTeX, lines 800-804:*
```latex
\textup{(b)} For every $Q>1$ the second-order term of $\mathbf B_Q$ at the boundary part $\{x_2=-|x_1|,\ x_4=Qx_5\}$ has infinitely many
corners: for $0<f<\frac12$ and $a\to0+$ [formula and definition of $\lambda$ unchanged]. Hence $\mathbf B_Q$ is not definable in any o-minimal
expansion of the real field. In particular it is not given by finitely many formulas (in finitely many regions described by such formulas) with
algebraic functions, powers, $\exp$, $\log$ and real-analytic functions on compact boxes, and this remains true if one adds, repeatedly,
functions of one variable that are antiderivatives or solutions of scalar equations $y'=F(t,y)$ built from them. (Integrals in which the
variables $x_i$ occur as parameters are covered only for globally subanalytic integrands. The function $\mathbf B^*_Q$ above is not given by such
formulas either.)
```
*LaTeX (d):* "the least nonnegative function that is concave …".
*(8.14), after "for a′ ≥ ηa/16 G₁ is concave":* "for ηa/16 ≤ a′ ≤ a₄. For a′ ≥ a₄ we have G₁ ≥ L = H_τ, so G = H_τ; since G ≤ H_τ everywhere, with equality for a′ = a₄, G is concave across the line a′ = a₄ as well."
*8.3, end:* "A segment through a point where two of these lines meet is a limit of segments that avoid such points; y_p is continuous, so concavity passes to the limit." *8.8, lower bound:* "k = K/Q ≤ C₀ log Q holds by the upper bound below." *Section 1:* the sentence on general weights in the first row of the table of Section 1 above.

## 7. Own numerical tests (programs in n027_audit2_code/; they are attacks, no proof depends on them)

1. `check_supersolution_near_one.py`: the function (8.1) in 8,000-24,000 bit arithmetic, κ = 2^{−4000} … 2^{−12000}; (A), (B) and (C) in the ORIGINAL form of Lemma 3 (no reductions), random points, segments and jumps on all scales, also u₊ > 1, u₋ < 0. No violation: d = 1 (28,000 rounds, 8,200 jumps with Γ > 0), d = 2 (11,000; 3,200), d = 3 (6,000; 1,800). With K replaced by 0.7K (C) fails in 17 % (d = 1) and 18 % (d = 3) of the jumps with Γ > 0, as it should. A run with d = 3, A = 8, κ = 2^{−9000}, where m < 0 in 8.3, has violations of (A): "κ small" does depend on A(d), as the text says. (`check_lemma5.py`: A(1) = A(2) = 0 and A(3) ≥ 0.19 are enough in Lemma 5; with 0.9K_d it fails for large x.)
2. `near_one_scaled.cpp`: own value iteration from below for d = 1, κ = 2^{−L}, unknown (y−uv)/κ, so that double precision is enough for tiny κ. sup_u 12F_κ(u,0)/u (theorem: → 1): 0.751 (L = 20), 0.811 (40), 0.866 (80), 0.891 (160), 0.930 (320); the whole table F_κ(u,ν) stays below F* and approaches it; e.g. L = 320: F(½,−0.4) = 0.1307 (F* = 0.1365), F(½,0.32) = −0.0493 (−0.0485). d = 2: 0.709 (L = 20), 0.784 (40), 0.854 (80); d = 3: 0.793 (60), normalized with K_d. The slow rate O(log L/L) is the one expected from the number L−O(log L) of doublings; L times the square root of the first line is 17.3, 36.0, 74.5 for L = 20, 40, 80, against 17.6, 36.6, 75.6 from the fit in Section 10, item 2. No contradiction with the constant 1/6.
3. `value_iteration_3d.cpp`: value iteration from below in the original variables (a,b,s), with m, all jumps over w = Qm, without the reduction (2.4); then also steps with da·db < 0. Values [ab/4−h]/(κa²) at a = 0.02-0.04 (upper bounds of the true ones up to rounding):

| b | 1 | 3/4 | 1/2 | 3/8 | 1/4 | 3/16 |
|---|---|---|---|---|---|---|
| d = 1, Q = 2 | 0.1250 | 0.0860 | 0.0471 | 0.0340 | 0.0210 | 0.0154 |
| d = 1, Q = 1.05 | 0.1250 | 0.0860 | 0.0471 | 0.0340 | 0.0210 | 0.0154 |
| q₁(b) | 0.1250 | 0.0859 | 0.0469 | 0.0339 | 0.0208 | 0.0153 |

 d = 2, Q = 1.3 and Q = 3: 0.1875, 0.1466, 0.1057, 0.0884, 0.0708 at b = 1.5, 1.3125, 1.125, 0.984, 0.844 against q₂ = 0.1875, 0.1465, 0.1055, 0.0879, 0.0703. Coarser runs (d = 1, Q = 1.1, 8; d = 2, Q = 2) also stay above q_d. No strategy beats q_d; steps with |ε| < 1 do not help. Without jumps the numbers grow like 1/a (0.255/a at b = 1), as (8.7a) says.
4. `check_facts_section5.py`, `check_theorem9_auxiliary.py`: S_b > 0, h_bb ≤ 0, (W4), h = ab/4−κa²b/16+O(a³) for Q = 1.2, 2, 5; the one-variable functions of the proof for d = 1..5. All as claimed.
5. Rough own value of C(2) ≥ 4.50 (the text: ≈ 4.56).
6. `check_theorem8_lp.py`: the limit problem of Theorem 8 (M and e^{2σ/θ}M concave and positive, M(σ′) ≤ qM(σ) for σ′ ≤ σ) as a linear program on grids; the smallest feasible θ for 16, 32, 64, 128 grid points is 1.0059, 1.0159, 1.0188, 1.0195 for d = 2 (θ₂ = 1.0197) and 1.2290, 1.2391, 1.2417, 1.2424 for d = 3 (θ₃ = 1.2427); also d = 1, 4, 6 agree.
7. For b₁ < b ≤ 2 the computed quotient [ab/4−h]/(κa²) grows like c(b)/a (d = 1, Q = 2: c(1.25) ≈ 0.026, c(1.5) ≈ 0.073, c(2) ≈ 0.168), in agreement with "∞" in Theorem 9(a).
8. `check_theorem7_majorant.py`: the explicit majorant T of U^loc (proof of (8.7a)) at 60,000 random segments and points for each of Q = 1.01, 1.2, 2, 7, 100: (i), (ii), (iii) hold, T(·,Q) is (8.7a). `check_theorem8_supersolution.py`: the function v̂ of 8.8 for d = 2, 3, Q = 10^{80}, parameters chosen by (P1), (8.8)-(8.11), 100,000 random segments and jumps on all scales: no violation; with jumps of probability 2^{−6} the function for d = 2 fails, as it should.

## 8. Does Theorem 9, together with Theorems 3 and 7, answer the task that the source names? (my judgment)

The source names three steps: solve the boundary value problem for the Monge-Ampère equation; find 𝐁; find C(Q).

1. *The boundary value problem.* Theorem 7 shows, for every Q > 1, that the step taken literally (the least function with the differential form of the properties and the known boundary values) gives a function 𝐁^loc ≠ 𝐁_Q. This is a definite negative answer to the proposed ROUTE: for dyadic martingales the condition on x₄ = Qx₅ is the non-local inequality (2.4) and not a differential one. (The source itself warns that its main inequality is a differential inequality "in discrete form".) The boundary value problem is not solved either: there is no formula for 𝐁^loc (Section 10, item 3).
2. *The function.* If "to find 𝐁, as it was done in the unweighted case" means a formula like (2.8), then Theorem 9(c) is a complete negative answer for every Q > 1, and a strong one: no formula with exp, log, analytic functions, in finitely many regions. If it means an explicit description, the question is open: the function of Theorem 3 is described explicitly (by a recursion for r), although no such formula exists for it either (Issue 3); and three of the authors of the source call the dyadic function of arXiv:2204.01336 "calculated exactly" on [0,1] although its derivative jumps on a dense set. So non-definability is not the same as "cannot be found". For 𝐁_Q we have the set of Theorem 1, the reduction (2.4) and the second-order term at one part of the boundary.
3. *The constant.* C(Q) is not found for any fixed Q > 1, and nothing shows that it cannot be found: Theorem 9 is about 𝐁_Q only (the text says so in Section 10). Known are 2Q < C(Q) < C*(Q) and the leading terms for Q → 1 and Q → ∞.
4. Theorem 3 solves completely a neighbouring problem (arbitrary filtrations = the sharp dimension-free bound). It shows what a solution of the source's problem could look like; it is not the problem of the source.

*Conclusion.* Question (b) of the sheet is answered only in part: negative for a closed formula of 𝐁_Q (in the sense of the corrected Theorem 9(c)) and for the proposed differential boundary value problem; open: an explicit (necessarily non-finite) description of 𝐁_Q for d = 1 and the exact C(Q). I would write "partial" on the sheet, not "solved" and not "solved in the negative".

## 9. Novelty and credit (short search, 4 web queries, 29 December 2026)

No exact weighted weak-type function, no statement on C(Q) near Q = 1 and no result on definability of Bellman functions was found. Two things should be cited: (i) F. Nazarov, V. Vasyunin, A. Volberg, arXiv:2204.01336 (dyadic square function: the exact dyadic Bellman function has jumps of the derivative on a dense subset of [0,1]), a precedent for Theorem 9 by three of the authors of the source; (ii) that a dyadic Bellman function can differ from the least locally concave function because of finite jumps over the boundary is a known phenomenon for dyadic BMO and A_p classes (L. Slavin, V. Vasyunin, arXiv:0709.4332; the remarks on dyadic classes in the work of Stolyarov-Zatitskiy); Theorem 7 is the quantitative form for this problem. For Issue 1: P. Speissegger 1999; Comte-Lion-Rolin, Illinois J. Math. 44 (2000); R. Cluckers, D. J. Miller, Duke Math. J. 156 (2011).

## 10. The points that decide the validity (own derivations)

**D1 (Theorem 2(b): why (C) needs no error term, and why the constant is K_d).** Let ζ₊ = (u₊,v₊), ζ₋ = (u₋,v₋), 0 ≤ u₋ ≤ u₊ ≤ 1, 0 < v₊ ≤ v₋ < 1, ϖ = 1/N. In y₀ the mixed derivative is T+O(δ) > 0, so moving both coordinates only helps (term X ≥ 0), and the step in v alone has a gain ≥ 0. Along v = v₋ the only term that is not small in second derivative at small scales is −κKσ(v)Φ(π), π = (u+r)(v+r), Φ(π) = r²φ(π/r²). With x = π₊/r², ξ = π₋/r² the claim is, after division by κKσ(v)r²,
ϖφ(x)+(1−ϖ)φ(ξ)−φ(ϖx+(1−ϖ)ξ) ≥ (1−ϖ)[φ(ξ)−φ(ω)−φ′(ω)(ξ−ω)], φ*(ω) = p₊/((1−C₁κ)Kr²) ≤ u₊v₋/(K_dr²).
Everything else has a sign. For ξ = 1, x → ∞ the left side is ϖx log N+O(log x), the right side (1−ϖ)φ*(ω) ≤ (1−ϖ)x/K_d(1−2x^{−1/2}+…); so it holds iff K_d ≥ (N−1)/log N, with equality of the leading terms. The same jump, (u,v) → (u,Nv) or (u,0), gives (7.3) from below. So upper and lower bound use the same extremal jump. The second-order problem is then forced: F concave in u and ν, F ≥ −(1−u)ν², slope −u(1−u) for ν → −∞; F* solves it with F*_uu = 2ν−u² for 2ν < u², and sup_u 2F*(u,0)/u = 1/6 as u → 0.

**D2 (Theorem 9: the coefficient from the scaling a → 0).** Write h^d(a,b) = ab/4−κΛ(b)a²+…, and H̃_t(αa,b) = αab/4−κa²Γ_τ(α,b)+… for t = τa/2. The value at (b,b) is b²/4−κtb²/4, so Γ_τ(·,b) is the largest convex function ≤ Λ(b)α² with slope ≤ τb/8 at infinity: Γ_τ = τbα/8−(τb)²/(256Λ(b)) for α ≥ τb/(16Λ(b)). A jump to ζ₊ = (α₊a,β₊a), ζ₋ = (α₋a,ϱb+O(a)) loses (1−α₋)ab/4 in first order, so α₊ = α₋ = 1 up to O(a); and τ ≥ 1+|β₊| (t* ≥ |x| for β₊ < 0; t* ≥ (a₊+b₊)/2−O(a²) for β₊ > 0), so β₊ = 0, τ = 1 is optimal. Hence Λ(b) = (1−ϖ)Γ₁(1,ϱb) = (1−ϖ)[ϱb/8−(ϱb/16)²/Λ(ϱb)] is the best jump, for ϱb ≤ 2; for ϱb > 2 the first-order terms do not match (S₀ is not linear on [0,ϱb]) and Λ(b) = ∞. From Λ(2) = ∞ we get Λ(b₁) = b₁/8 and by induction Λ(b_n) = (b_n/16)(1+1/n). Between the b_n the right side is concave in b (quadratic over affine), so the chord (splitting in b) is better: Λ = q_d. The proof in 8.9 is a complete rigorous version of this; (8.14) is the statement about Γ₁. The coefficient does not depend on Q except for the factor κ; this is why "for every Q > 1" holds.

**D3 (Theorem 9(c)).** See Section 6: first-order formula for the limit, piecewise C¹, infinitely many corners, contradiction. The only gap is in the interpretation (Issues 1-3).

## 11. What I did not check
The lower bound 5.5-5.6 of Theorem 3, Theorem 1(c), (d) (4.1 and 4.3 were checked as far as they are used), Theorems 4, 5 (only monotonicity in d) and 6 (I checked only the derivation of (2.4), which my second program uses): part of auditor 1. In [As] I re-read Sections 3 and 4 completely, but it is not my target. Section 9.5 (numbers for C^loc) and the formal calculation in Section 10, item 3, were not recomputed.
