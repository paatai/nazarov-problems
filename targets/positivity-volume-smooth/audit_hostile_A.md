Curated by Paata Ivanisvili

# Hostile audit of Part I (stratified profiles), problem N084(b), smooth metrics, n >= 3

Audited file: `constructor_A.md`, md5 afb6911f71c2709fd44ecef46bcd4a01 (checked). Claims: `blind_statements_A.md`, md5 b5ea82ceca05950aa0274d567426fd74.
Started 15:17 PT, Tuesday 29 December 2026. No `blind_reconstruction_*` file was opened.

## 0. Verdict (final)

| claim | verdict | main reason |
|---|---|---|
| Lemma R (corrugation, (5.2)) | VALID | exact formula for the sum on span(ν,ξ), Section 3.1; holds at every point of the cube |
| Lemma I (island, (6.3)) | VALID | exact list of the error terms, Section 3.2; reserve factor about 40 |
| P1 (= Theorem 1) | VALID | every step recomputed (Section 1), decisive points derived independently (Section 3), order of the constants (Section 4); no fix needed, cosmetic remarks C1-C7 |
| P2 (= Corollary 2) | VALID | special case of P1 |
| P3 | confirmed by a short search | Section 9 |
| Interface with Part II, Definition 1.1 (S1)-(S4) | exactly supplied | Section 5 |

Answers to the seven points of the task: (1) (J) holds at every point outside the islands: 3.1-3.3. (2) Smoothness, boundary values, islands, saddles: 3.2, 3.3, table. (3) Potential, bad and small cubes, number of generations, c_V = c_V(n): 3.4. (4) C_j do not grow: 3.5. (5) ρ: 3.6. (6) n = 3: 6.4; the heuristic remark on uniform margins is used nowhere (C6). (7) For n = 2 the claims are false (6.1) and the proof stops exactly at the choice of e₂ in Lemma R (6.2).
Not checked: Part II itself; the heuristic remark in Section 1 of the constructor; the numerical statements in the constructor's claim ledger (not used in the proof).

## 1. Table: step - what was checked - result

| Step | What I checked | Result |
|---|---|---|
| 4.2 Fact 1 | trace on span(ν,z), case ν = ±z, all n ≥ 2 | correct |
| 4.3 Fact 2, (4.2) | constants 1.1, 2.2, 6, 3 for z ≤ 1/4; second derivation (3.1, Lemma A1) | correct |
| 4.4 types, (4.3), (4.4) | s ≤ 1/(144n) gives 6√n s^{1/2} ≤ ½; one pair (e_Q,ξ) for the whole cube | correct |
| (5.1) | mean values, \|g′\| ≤ 1 from half of the total variation, orders of σ | correct |
| (R1), (R2) | exponents 33/20, 9/10; q_c ≤ s^{17/20} | correct |
| (5.2) | exact four-term formula in the basis (u,ξ), all positions in U | correct (3.1) |
| (R3), (R4) | exponents 23/20 against 16/20 and 24/20; 61/20 > 3; 44/10 < 45/10; diameter of the subcubes against σw; volume of slabs | correct |
| (6.1) and k on [1,2] | derivatives of k; independence of ε₂ | correct |
| Lemma I, Step 1 | convexity, contraction, image ⊃ B(0,0.4), support of F∘y−φ_Q in the interior | correct |
| (6.3) | exact list of error terms E₁-E₄; edge of supp μ; ring; saddle (F₁ = 0) | correct (3.2), reserve factor about 40 |
| Step 3 (one vector v) | no modulus of continuity of D²φ_Q is available; the bound 4δ₀β_w is enough | correct |
| Steps 4, 5 | exactly two critical points, index, compactness and connectedness of I_F, regular level | correct |
| (I2)-(I5) | tube estimate, \|∇F\| ≥ c min(1,\|y−y⁺\|) on a compact set, signature, chain rule | correct |
| Lemma W | (W1) parent argument, trivial case; (W2) both inequalities, identity for s_W^{3/2}A_W/ℓ_W; (W3) near q | correct (3.3) |
| Lemma 0 | sum ε₁²r^{ε₁−2}, one vector θ̂(x_W), layers near ∂Q₀ | correct |
| 8.1 | S₁ finite, N(s₁′,δ₀/2) ⟹ N(s₁,δ₀); κ₁ before K, κ₀ | correct (Section 4) |
| 8.2, (8.1) | cells, ridge cubes, Whitney cubes; islands and saddle removed; A_{Q′}/A_Q | correct |
| Lemma P | both cases, uniform θ, order s₀ → ε | correct (3.4) |
| 9.1, 9.2 | 𝒜_{j+1} consists only of descendants of 𝒜_j; frozen cubes; (9.1) | correct |
| 9.3 | telescoping product of side ratios; ⌈·⌉ costs one factor | correct |
| Lemma D | coefficient ½ for k ≥ 3, also at the saddle; induction on k; (10.2) | correct (3.5) |
| 11.1 | (A1), (A2) in the three cases, points on common faces | correct |
| 11.2 | B(p_k,2ρ_*) ⊂ int Q′∖I; nested and disjoint cells; eigenvalues; no other critical points | correct |
| 11.3 | Lipschitz, range, Claims 1, 2, whole ball, \|∇φ\| | correct (3.6) |
| 11.4 | three kinds of cubes, ∂I_i, ∂Q₀, exponent 0.525 | correct |
| 11.5, Corollary 2 | support at distance ≥ τ^{1/4} from ∂Q₀; diameter; finite version | correct |
| P1 against Theorem 1 | word by word | identical |

## 2. List of issues (fatal / to be fixed / cosmetic), with the text of each fix

**Fatal: none. To be fixed: none.** The following are cosmetic (the text is correct as it stands; the changes make it easier to read).
- C1 (11.3, Claim 2). "By Claim 1 the ball contains no saddle point: x→p_k would give r^♯(x)→0" can be replaced by the direct reason: ρ(y) ≤ c₁₅|y−p_k| < |y−p_k|.
- C2 (Lemma I, Step 2). The claim λ_max(H₀)+λ_min(H₀) ≥ β/40 holds with β/2 (3.2). The proof as written is right.
- C3 (11.2). For B(p_k,2ρ_*) ⊂ int Q′ one uses 2ρ_* ≤ ½c₃ℓ_{Q′} < ¼ℓ_{Q′}, i.e. c₃ < ½. This is automatic (|I| ≥ c₃|Q′| and I lies in the ball of radius 0.15ℓ_{Q′}, of volume < ½|Q′|); say so.
- C4 (11.1). If x lies on a common face of several active cubes or cells, choose one of them; (A1), (A2) hold for each choice since the changes vanish near the faces. The text says "choose" only for the cubes.
- C5 (Section 13, last lines). "In dimension 2 the construction does not start: Lemma R needs e₂". More precisely: Lemma I is true for n = 2, only Lemma R fails, and the statements P1, P2 themselves are false for n = 2 (proof in 6.1 below). I suggest to add 6.1 as a remark; it shows that the use of n ≥ 3 is necessary.
- C6 (Section 1). The remark on Krylov and Safonov (no uniform margin together with a power of τ) is a heuristic and is marked as such. It is used nowhere: Part II works with the margin τA/ρ. I did not check it.
- C7 (Section 5). s_* is of the size C^{−20} because the term P·D²χ in (5.2) has only the reserve s^{1/20}. A different choice of exponents would give more room, but nothing depends on it.

## 3. The points that decide the validity, with my own derivation

### 3.1 Lemma R, inequality (5.2): independent derivation (traces on two-planes)

For a symmetric H and a two-plane Π let tr_Π H be the trace of H restricted to Π. J_φ(y) = max{tr_Π D²φ(y) : Π ∋ ν}. I do not use (4.1) of the text; I compute the trace on Π = span(ν,ξ) in the orthonormal basis (u,ξ), not in the basis (ν,v). This gives an exact formula in which the direction ξ is not disturbed at all.

*Lemma A1.* Let e₁, e₂, ξ be orthonormal, ν a unit vector, |ν−e₁| ≤ z ≤ 1/4, b = ν·ξ, u = (ν−bξ)/(1−b²)^{1/2}. Then (u,ξ) is an orthonormal basis of Π = span(ν,ξ), |u−e₁| ≤ 2z, |u·e₂| ≤ 1.04z, and for every symmetric H
 H(ν,ν)+H(v,v) = H(u,u)+H(ξ,ξ), v ∈ Π, v ⊥ ν a unit vector.
Proof. The projection to ξ^⊥ is a contraction and fixes e₁, so |ν−bξ−e₁| ≤ z; now |u−e₁| ≤ 2z by (4.2). u·e₂ = (ν·e₂)/(1−b²)^{1/2} and |ν·e₂| = |(ν−e₁)·e₂| ≤ z, |b| ≤ z. Both sides of the identity are tr_Π H. ∎

*The four terms.* In normalized units (Q = U, A_Q = ℓ_Q = 1), with t = x·e₂/w:
 D²φ′ = D²φ + χs^{1/4}g″(t) e₂⊗e₂ + s g′(t)(∇χ⊗e₂+e₂⊗∇χ) + s^{7/4}g(t)D²χ.
As e₂·ξ = 0, the second and the third matrix vanish on (ξ,ξ). So for every x ∈ U and every unit ν with |ν−e₁| ≤ z the sum H(ν,ν)+H(v,v) for H = D²φ′(x) is EXACTLY
 [D²φ(u,u)+D²φ(ξ,ξ)] + χs^{1/4}g″·(u·e₂)² + 2s g′·(∇χ·u)(u·e₂) + s^{7/4}g·(D²χ(u,u)+D²χ(ξ,ξ)).
With z = C₁s, σ = s^{1/10}, |D^kχ| ≤ Cσ^{−k}, g″ ≥ −C/σ, |g|, |g′| ≤ 1 the four terms are
 (a) ≥ s^{3/2}−4zs = s^{3/2}−O(s²) (type G(s): |D²φ| ≤ s and the sum on (e₁,ξ) is ≥ s^{3/2} at every x ∈ U);
 (b) ≥ −C s^{1/4}σ^{−1}z² = −O(s^{43/20}) (this is the ridge);
 (c) ≥ −C s σ^{−1}z = −O(s^{19/10}) (cut-off zone, slope of the corrugation);
 (d) ≥ −C s^{7/4}σ^{−2} = −O(s^{31/20}) (cut-off zone, size of the corrugation).
All exponents are > 3/2. So the sum is ≥ ½s^{3/2} for s ≤ s_*(n), at EVERY point of U, whatever the position relative to ridges, cut-off zone, faces and corners: the estimate never uses where x is. The tightest term is (d), with a gain of only s^{1/20}. This explains why s_* must be extremely small (about C^{−20}); it does not matter for the statement.

*Which ν occur.* |∇φ′−e₁| ≤ s√n/2+s+Cs^{7/4}σ^{−1} on all of U, so z = C₁s covers ν = the direction of ∇φ′ at any point of U, in particular at the centres of all subcubes. One pair (e_{Q′},ξ′) therefore serves the whole subcube Q′, as the definition of the type requires.

*(R4).* |D²φ′| ≤ Cs^{1/4}σ^{−1} = Cs^{3/20}. Side q_r ≈ s^{29/10}: normalized Hessian ≤ Cs^{61/20} ≤ s³ (61/20 > 3), normalized sum ≥ c s^{3/2+29/10} = c s^{44/10} ≥ s^{45/10}. Both conditions of type G(s³) hold, with gains s^{1/20} and s^{1/10}.
*(R3).* Cells: χ = 1 and g″ = 1, D²φ′ = s^{1/4}e₂⊗e₂+D²φ exactly. Side q_c ≈ s^{9/10}: normalized Hessian = s₁(ξ′⊗ξ′+O(s^{3/4})), s₁ = s^{1/4}q_c ∈ (½s^{23/20}, s^{23/20}]; type G(s^{4/5}) needs s₁(1+δ) ≤ s^{16/20} and s₁(1−2δ) ≥ s^{24/20}: true, as 16/20 < 23/20 < 24/20. A subcube that is not a cell lies within distance √n q_c of the cut-off zone or of a ridge zone; √n q_c ≤ √n σw because q_c ≤ s^{9/10} ≤ s^{17/20} = σw. Total fraction ≤ Cσ. 

**Result: Lemma R is correct**, including the transition zones. The only place where the sign of g″ matters is (b), and there it is multiplied by (u·e₂)² = O(s²). The dimension enters exactly here: one needs e₂ ⊥ e₁ AND e₂ ⊥ ξ (see Section 6).

### 3.2 Lemma I, inequality (6.3): independent derivation and the worst points

Write Φ = F∘y, ζ = ∇φ_Q−e₁ (|ζ| ≤ √n s₁), t = |y′|/R, b = μas₁κ(t) for t ≤ 1 and b = 0 for t > 1, β = max(s₁,b). The Hessian is EXACTLY M+E₁+E₂+E₃+E₄ with
 M = s₁e₃⊗e₃+μD²ψ,
 E₁ = (D²φ_Q−s₁e₃⊗e₃)+μψ₁D²φ_Q,
 E₂ = μψ₁₁(e₁⊗ζ+ζ⊗e₁+ζ⊗ζ)+μψ₁₂(ζ⊗e₂+e₂⊗ζ),
 E₃ = Σ_{j≥3}μ_j[ψ₁((e₁+ζ)⊗e_j+e_j⊗(e₁+ζ))+ψ₂(e₂⊗e_j+e_j⊗e₂)],
 E₄ = ψD²μ.
*Model.* t ≤ 1: the eigenvalues of M are s₁ (e₃), b (tangential), μas₁k″ ∈ [−b/2,b] (radial), 0 (n ≥ 4). So λ_max+λ_min ≥ max(s₁,b)−b/2 ≥ ½β. t > 1: |μD²ψ| ≤ as₁C₀ = s₁/20, so λ_max+λ_min ≥ s₁−s₁/20 = 0.95β. (The text claims only β/40.)
*Errors.* μ|∇ψ| ≤ Rβ (t ≤ 1: = Rtb; 1 ≤ t ≤ 2: ≤ aC₀Rs₁), hence |E₁| ≤ δ₀s₁+2Rβs₁; |E₂| ≤ 5|ζ|β ≤ 5√n s₁β; |E₄| ≤ C R²s₁. The delicate one is E₃ at the edge of supp μ, where b → 0 but ∇μ ≠ 0. For t ≤ 1, with |∇μ| ≤ C_μμ^{1/2}:
 |∇μ||∇ψ| ≤ C_μμ^{1/2}·aRs₁tκ = C_μR a^{1/2}(t²κ)^{1/2}(b s₁)^{1/2} ≤ C_μRβ, because t²κ ≤ t^{1/2} ≤ 1 and bs₁ ≤ β²;
for 1 ≤ t ≤ 2 it is ≤ C_μaC₀Rs₁. So |E| ≤ (δ₀+C₂(R+s₁))β with C₂ = C₂(n) independent of s₁, ε₂, R. With the choices of the text 2|E| ≤ 0.0046β, and
 λ_max(D²Φ)+λ_min(D²Φ) ≥ 0.495β for t ≤ 1, ≥ 0.945β for t > 1.
So (6.3) holds with a large reserve (the text needs β/80).

*Worst points, one by one.*
 1. |y′| with b = s₁: the sum of the model is exactly s₁−s₁/2 (radial eigenvalue −b/2): this is the minimum of (λ_max+λ_min)/β.
 2. Cut-off ring R ≤ |y′| ≤ 2R: loss ≤ s₁/20, paid by s₁ in the direction e₃. Here a ≤ 1/(20C₀) is used; C₀ does not depend on ε₂, because k and its derivatives on [1,2] are bounded uniformly for ε₂ ≤ ½.
 3. Edge |y″| → 1/8: E₃ ≤ CRβ by the computation above; no lower bound for μ is needed.
 4. Tips of the island, the saddle, the minimum: covered, since the estimate holds at every point of U and does not see the direction of ∇Φ (Fact 1). At the saddle F₁ = 0, so the term s₁e₃⊗e₃ of the model is absent from the true Hessian; this is inside the error bound, because μ|ψ₁| = 1 ≤ Rβ gives β ≥ 1/R ≥ 20 there.
 5. Near ∂Q: Φ = φ_Q, the Hessian is s₁(e₃⊗e₃+O(δ₀)).

*One vector for a whole Whitney cube.* w the centre of W, e = e_W, Π ∋ e the plane of Fact 1 at w. tr_ΠD²Φ(w) ≥ 0.49β_w. For z ∈ W the change of D²Φ is at most |F₁(w)|·|D²φ_Q(z)−D²φ_Q(w)|+C_Fc₈ ≤ (1+Rβ_w)2δ₀s₁+C_Fc₈. The first part has no smallness from the size of W (only the type N(s₁,δ₀) is known), but it is ≤ 4δ₀β_w, i.e. small relative to β_w also where F₁ is large. Fine.

*Critical points and level sets.* I recomputed: ∂₁F = 0 forces μ|∇ψ| ≥ 1, impossible for t ≥ 1 (|∇ψ| ≤ Rs₁/20) and for ψ = 0; so ∇μ = 0, y″ = 0, y₂ = 0, y₁ = −Rt, k′(t) = Λ. k′ has one maximum, at t = √2ε₂, with value 0.6204ε₂^{−1/2} = 2.48Λ > Λ, and k′(1) < Λ: two solutions t₋ < √2ε₂ < t₊ ≤ Λ^{−2}. D²F(y^±) = as₁(k″e₁⊗e₁+κe₂⊗e₂)+128|ψ|Σ_{j≥3}e_j⊗e_j: a minimum and a saddle of index 1, both nondegenerate for every n ≥ 3. On ∂N_F, F ≥ F(y⁺) with equality only at y⁺; so I_F = {F ≤ c_F}∩N_F is compact in N_F, contains no critical point except y⁻, does not contain y⁺, and is connected. ∇Φ = Dy^T∇F, D²Φ(q) = Dy^TD²F(y⁺)Dy: critical points and signatures are those of F. All constants depend only on n and s₁ ∈ S₁ (a finite set).

**Result: Lemma I is correct.** The ratios c₀ of the eigenvalues at the saddle are tiny (about R²Λ^{−3}) but depend only on n.

### 3.3 Coverage: why (J) holds at every point outside the islands after every step

After every generation Ω∖{p_k} is contained in the union of the closed cubes of 𝒫_j, of ⋃∂I_i and of ∂Q₀. Each cube of 𝒫_j carries type G(s_Q) for the CURRENT function on the whole closed cube, and (4.4) turns it into J_φ ≥ ½s_Q^{3/2}A_Q/ℓ_Q at each of its points. So no separate argument is needed for transition zones; what has to be checked is only that the type holds for each kind of new cube:
 - ridge cube (any subcube of side q_r of a subcube that is not a cell): (R4). The island step in a neighbouring cell changes the function only in the open interior of that cell, so the closed ridge cube is not affected.
 - cell for s < s₀₀: (R3).
 - Whitney cube of a treated cell: normalized Hessian ≤ C₅ω, normalized sum ≥ ηω for ONE v, with ω = (ℓ_W/ℓ_Q)(A_Q/A_W), η = s₁/160. With s_W = (ηω)^{2/3}: C₅ω ≤ s_W iff ω ≤ η²/C₅³. ω ≤ max(κ₀/c₄, 1/(Kc₄)): if |x_W−q| ≥ ℓ_Q use ℓ_W ≤ κ₀ℓ_Q, otherwise A_W ≥ c₄|x_W−q| ≥ c₄Kℓ_W. So the saddle, where A_W → 0, is harmless: only the ratio side/distance counts. Correct.
 - cubes that are not active: the function on them (closed cube, all derivatives) is never changed again.
 - ∂I_i: (I1) and Fact 1 for the gradient direction; ∂Q₀: φ = φ₀, J = ε₁²|y′|^{ε₁−2}.
*Near old islands and old saddles:* cubes W accumulate there, but only those with ℓ_W ≥ τ^{1/4} can ever be active and dist(W,I∪{q}) ≥ Kℓ_W; the function near I and q is that of the generation of I. The type numbers s_W → 0 near I and q, but the margin does not: J_φ ≥ (s₁/320)A_{Q′}/ℓ_{Q′} by the identity in (W2). This identity is essential in 11.4, and it is correct.

*Smoothness.* Every change is in C_c^∞(int Q) for an active Q (Lemma R: χ_σ vanishes near ∂Q; Lemma I: F∘y = φ_Q unless |y(z)| < 0.17); finitely many active cubes. So no matching across faces occurs. φ = |y′|^{ε₁} at distance < τ^{1/4} from ∂Q₀, because an active cube has a Whitney ancestor in 𝒫₀ with side ≥ τ^{1/4} and distance ≥ side.

### 3.4 The potential

w(Q) = |Q|s_Q^{−ε}ℓ_Q^{−ε/10}. Recomputed exponents of s (per ε): cell: −4/5+1−9/100 = +0.11; ridge cube: −3+1−29/100 = −2.29; fraction of ridge cubes ≤ C₁₀s^{1/10}.
 *s < s₀₀:* ratio ≤ e^{−0.1εX}+f(e^{2.3εX}−e^{−0.1εX}), X = log(1/s). First-order terms in ε: gain ≥ 0.063εX, loss ≤ C₁₀e^{−0.1X}·2.4εXe^{0.023X}; the loss is ≤ 0.01εX for X ≥ X₀ and all ε ≤ 1/100. So the factor is ≤ max(½,1−0.05εX₀), uniformly in s < s₀₀ (also for s → 0: then e^{−0.1εX} → 0 and the second term is ≤ 10ε). Correct; note that s₀ is chosen before ε, and that this is possible because both gain and loss are linear in ε.
 *s₀₀ ≤ s ≤ s₀:* here nothing improves in s; the gain is the volume |I| ≥ c₃|cell|. The new cubes have weights ≤ D^ε2^{iε} times ℓ_Q^{−ε/10}, and Σ_iV_i(2^{iε}−1) ≤ C₆h(ε)|Q′| with h(ε) → 0 (V_i ≤ C₆2^{−i}|Q′| from the tube estimate in (I2)). Factor ≤ D^ε(1−½c₃+C₆h(ε)) ≤ 1−c₃/4 for ε ≤ ε(n). D, c₃, C₆ depend on s₀, s₀₀, S₁, i.e. on n. Correct.
 *Constants independent of the generation:* the data of a cube that enter are only s_Q and ℓ_Q; the lemmas are scale invariant and are applied to one cube at a time. So θ < 1 is the same in all generations and for all τ.
 *Very bad or very small cubes* (s_Q < τ^{1/20} or ℓ_Q < τ^{1/4}) are never touched again; |Q| ≤ τ^{ε/40}w(Q), and Σw ≤ Φ₀ always. So their total volume, summed over ALL generations, is ≤ τ^{ε/40}Φ₀.
 *Number of generations:* J = ⌈c₉log(1/τ)⌉ with c₉ = c₉(n); after J steps the active part has Σ|Q| ≤ θ^JΦ₀ ≤ τ^{c₉log(1/θ)}Φ₀. Sum: |Ω| ≤ 2Φ₀τ^{c_V}, c_V = min(ε/40,c₉log(1/θ)) depends only on n; Φ₀ < ∞ by Lemma 0 since Σ_i2^{−i}2^{i(2/3+1/10)ε} < ∞. Correct.

### 3.5 The constants C_k do not grow (Lemma D)

Let K_k(j) = sup{|D^kφ_j(x)|ℓ_Q^{k−1}/A_Q : x ∈ Q ∈ 𝒫_j}. k = 1, 2: K₁ ≤ 2, K₂ ≤ 1 directly from the type. k ≥ 3, by induction on k. What happens to the k-th derivative in one generation:
 (a) *Lemma R, new cube Q′ of side ≤ r_Q = q_cℓ_Q:* old part K_k(j)(A_Q/A_{Q′})(ℓ_{Q′}/ℓ_Q)^{k−1} ≤ 2q_c^{k−1}K_k(j) ≤ 2q_c²K_k(j) ≤ ½K_k(j); new part ≤ 2C_k(ℓ_{Q′}/r_Q)^{k−1} ≤ 2C_k.
 (b) *Lemma I on a cell Q′:* k-th normalized derivative on Q′ ≤ M·(½K_k(j)+2C_k)+P_k, M = max sup|∂₁F| ≤ 1+2.49 (μ|ψ₁| ≤ aRs₁·sup k′ = 2.482), P_k from lower derivatives, which are bounded independently of j by the induction on k.
 (c) *passage to W ∈ 𝒲(Q′):* factor (ℓ_W/ℓ_{Q′})^{k−1}·A_{Q′}/A_W ≤ (ℓ_W/ℓ_{Q′})^{k−2}/c₄ ≤ κ₀/c₄ ≤ 1/M. Here k ≥ 3 is needed: one power of ℓ_W/ℓ_{Q′} is lost at the saddle (A_W ≥ c₄(ℓ_W/ℓ_{Q′})A_{Q′} only), one is kept.
 So K_k(j+1) ≤ max{K_k(j), ½K_k(j)+M_k} with M_k = 2C_k+P_k/c₄, hence K_k(j) ≤ max{K_k(0),2M_k} for all j. No growth. The choice κ₀ ≤ c₄/M is made in Section 8.1 before K, κ₀; c₄ and M belong to Lemma I and do not depend on κ₀. No circle.
 For k = 2 the same factor would be 1/c₄ and would not contract; this is not needed because (W2) bounds the second derivative by the type.

### 3.6 The scale function ρ and statement 4

ρ(y) = c₁₅·min{1, min_{Q∈𝒜}(r_Q+dist(y,Q)), min_k|y−p_k|} on closure(Ω)∖⋃B_k; 𝒜 is the finite set of all cubes that were active in some generation.
 *Lipschitz:* minimum of finitely many functions with constant ≤ 1, times c₁₅ ≤ 1/10. *Range:* r_Q ≥ ½s_Q^{9/10}ℓ_Q ≥ ½τ^{0.045+0.25} = ½τ^{0.295}, |y−p_k| ≥ ρ_* = c₁₆τ^{1/4}; so cτ^{0.3} ≤ ρ ≤ c₁₅ < 1, and ≥ τ for small τ. *Balls:* y ∈ closure(Q₀) and ρ ≤ r₀/4, so B(y,ρ(y)) ⊂ {3r₀/4 < |y′| < 1+r₀/4, |y″| < 1+r₀/4} ⊂ G₀. The ball contains no p_k because ρ(y) ≤ c₁₅|y−p_k|.
 *Local size.* For x in the ball let Q_x be the last active cube that contains x. All changes of later generations vanish near x. Then |D^kφ(x)| ≤ C A^♯(x)r^♯(x)^{1−k} with (A^♯,r^♯) = (1,1), (A_Q,r_Q) or (A_{Q′}d,ℓ_{Q′}d), d = min(1,|x−q|/ℓ_{Q′}). I checked the third case: for k ≥ 2 |D^kφ| ≤ CA_{Q′}ℓ_{Q′}^{1−k} ≤ CA_{Q′}ℓ_{Q′}^{1−k}d^{2−k}; for k = 1 use ∇φ(q) = 0.
 *r^♯(x) ≥ ρ(y)/(2c₁₅):* since ρ is a minimum over ALL active cubes, in particular over Q_x: ρ(y) ≤ c₁₅(r_{Q_x}+|x−y|) ≤ c₁₅r_{Q_x}+c₁₅ρ(y); in the third case also ρ(y) ≤ c₁₅(|x−q|+ρ(y)).
 *Lower bound for |∇φ(y)| by the size in the whole ball.* Let 𝖠 = sup A^♯ over the ball. |D²φ| ≤ CA^♯/r^♯ ≤ 2Cc₁₅𝖠/ρ(y), so ∇φ oscillates by ≤ 4Cc₁₅𝖠 in the ball. It remains to find one point of the ball with |∇φ| ≥ c𝖠, c independent of c₁₅. Take x* with A^♯(x*) ≥ 𝖠/2. Outside the islands (A2) gives it. If x* ∈ int I(Q′): y ∉ int I(Q′) because y ∈ closure(Ω); the segment [x*,y] lies in the ball and crosses ∂I(Q′) at a point x**, whose last active cube is the same Q ⊃ Q′ (no later active cube meets I(Q′)), and |x**−q| ≥ c₃ℓ_{Q′}, so |∇φ(x**)| ≥ c₄c₃A_{Q′} ≥ ½c₄c₃𝖠. Then c₁₅ is chosen small. Correct, also when the ball swallows several islands or cubes of very different generations: only the supremum matters.
 *All derivatives:* |D^kφ(x)| ≤ C𝖠(ρ(y)/2c₁₅)^{1−k} ≤ C_kAρ(y)^{1−k} on the whole ball, k ≥ 1.
 *Size of A:* A ≤ Cτ^{−1/100}; A ≥ c·min(A_Q,A_{Q′}d) ≥ cτ^{1/100+1/4}·τ^{1/4} = cτ^{0.51}. Within [τ,1/τ].
 *(J):* worst case is a cube made by Lemma R from an active Q: s_f ≥ s_Q³ ≥ τ^{3/20}, J ≥ ½s_f^{3/2}A_f/ℓ_f ≥ ¼τ^{9/40}A; with ρ ≥ cτ^{0.3}: J ≥ cτ^{0.525}A/ρ ≥ τA/ρ. The two other kinds have J ≥ cA. Correct.

## 4. Order of the constants

The list below was rebuilt from the proof (not copied from Section 15 there). Every constant depends only on earlier ones.
1. n; fixed functions ϑ, χ₀, μ, k and the family χ_σ → C₀, C_μ, a = 1/(20C₀), δ₀ = 1/4000.
2. Lemma R: its constants C, C_k, C₁₀ and s_* (n only). Lemma I: C₂ → R, s₂ (n only; independent of s₁, ε₂).
3. s₀ ≤ s_* with 8.1(a)-(c); s₀₀ = s₀^{5/4}; X₀ = log(1/s₀₀).
4. S₁ ⊂ [½s₀₀^{23/20}, s₀^{23/20}] ⊂ (0,s₂], finite.
5. For s₁ ∈ S₁: Λ = 1/(aRs₁), ε₂ = (4Λ)^{−2}, F, y^±, c_F, I_F → c₃, c₄, c₅, c₈, C₅, M; then κ₁ = min(1,c₄/M).
6. Lemma W (n, S₁, s₀, κ₁): K, κ₀, c₆, C₆.
7. D(s₀₀, κ₀, c₆) → ε(X₀, c₃, C₆, D) → θ. Then c₉(C₅, c₄) and c_V = min(ε/40, c₉log(1/θ)). Everything up to here depends only on n.
8. ε₁, r₀ → κ₂, c₇, C₇ (Lemma 0) → Φ₀, C_V = 2Φ₀ → C_k* (Lemma D, uses 𝐂(0)) → constants of (A1), (A2) → c₁₅, c₂₀; c₁₆ = c₃s₀₀^{9/10}/8 → c₀, C_j of the theorem.
9. τ_* last. Then τ, then J = ⌈c₉log(1/τ)⌉.
No circle. The two delicate places are: s₀ before ε (allowed, see 3.4) and κ₀ after c₄, M (allowed, see 3.5). R and s₂ must not depend on ε₂ (they do not: (6.3) holds for all ε₂ ≤ ½), because ε₂ is chosen from Λ = Λ(R,s₁) afterwards.

## 5. Interface with Part II

Compared word by word: Theorem 1 of `constructor_A.md`, P1 of `blind_statements_A.md`, Definition 1.1 of `constructor_B.md` (md5 cf1981f7b5a32c3edbc061a4e970c775).

| Definition 1.1 | supplied by Theorem 1 | remark |
|---|---|---|
| (S1) finitely many disjoint compact I_i ⊂ Q₀, smooth boundary, closure of the interior; points p_k, radii ρ_k ∈ [τ,1]; B_k disjoint, B_k ⊂ Ω | statements 2, 3; ρ_k = ρ_* = c₁₆τ^{1/4} | ρ_* ≥ τ for small τ |
| (S2) G open, G ⊃ closure(Ω), φ ∈ C^∞(G), φ = \|y′\|^{ε₁} near ∂Q₀ and on G∖Q₀, φ = ℓ_i on ∂I_i, φ > ℓ_i just outside | G = G₀, statements 1, 2 | φ is smooth inside the islands as well; Part II needs this (packets reach into islands, Lemma 4.5, Case 4) |
| (S3) ρ(y) ∈ [τ,1], B(y,ρ(y)) ⊂ G, τ² ≤ A ≤ τ^{−2}, \|D^jφ\| ≤ C_jAρ^{1−j} on the ball, all j ≥ 1, (J) ≥ τA/ρ | statement 4, with τ ≤ A ≤ τ^{−1} | for every y ∈ closure(Ω)∖⋃B_k, including ∂I_i, ∂Q₀, ∂B_k: checked, these points are treated in 11.3 and 11.4 |
| (S4) ∇φ(p_k) = 0, eigenvalues −a₂ < 0 < a_j ≤ a₁ = A_k, all ≥ c₀A_k in absolute value, a₁−a₂ ≥ c₀A_k, τ² ≤ A_k ≤ τ^{−4}; on B_k \|D^jφ\| ≤ C_jA_kρ_k^{2−j} (j ≥ 2), \|∇φ\| ≥ c₀A_k\|y−p_k\|, (J) ≥ c₀A_k off p_k | statement 3, with τ ≤ A_k ≤ τ^{−1} | c₀ independent of τ: checked (11.2) |
| V = \|Ω∩{\|y′\|<½,\|y″\|<½}\| | V ≤ \|Ω\| ≤ C_Vτ^{c_V} | statement 5 |
| constants c₀, C_j, C_V, c_V fixed along a sequence τ_i → 0 (Theorem R(2)) | constants independent of τ ∈ (0,τ_*] | yes |

**Result: the output of Part I is exactly the hypothesis of Part II.** I also searched Part II for uses of the profile that go beyond Definition 1.1 (number of islands or saddles, distances between islands, connectedness, diameter, values of φ deep inside islands). None: distances come from (S3) (its Lemma 4.4), the number of islands never enters a bound (supports are disjoint; Proposition 10.1 uses a Vitali covering), and no lower bound for the distance from ∂Q₀ is used. The word "connected" does not occur in P1; the islands of Part I are connected, Part II does not need it. I did not audit Part II.

## 6. Consistency with dimension 2

**6.1 For n = 2 the claims P1 and P2 are false (proof).** Let n = 2, Q₀ = {r₀ < |y| < 1}; then v ⊥ ν is unique up to sign and J_φ = Δφ. Suppose φ satisfies 1-4 of P1. Put φ̃ = φ on Ω, φ̃ = ℓ_i on I_i. φ̃ is Lipschitz and equals |y|^{ε₁} near ∂Q₀. For 0 ≤ η ∈ C_c^∞(Q₀), Green's formula in Ω gives −∫∇φ̃·∇η = ∫_ΩηΔφ+Σ_i∫_{∂I_i}η∂_{n_i}φ, n_i the outer normal of I_i; ∂_{n_i}φ ≥ 0 because φ > ℓ_i outside. So φ̃ is subharmonic, and its Riesz mass is the flux ∫_{∂Q₀}∂_nφ₀ = 2πε₁(1−r₀^{ε₁}) =: m, whatever the islands are. Hence w = φ̃−φ₀ (compact support) has Δw = a signed measure of total variation ≤ 2m, ∇w = (2π)^{−1}(x/|x|²)∗Δw, and ‖∇φ̃‖_{L^{3/2}(Q₀)} ≤ C(ε₁,r₀). On every ray φ̃ grows by 1−r₀^{ε₁}, so 2πr₀(1−r₀^{ε₁}) ≤ ∫_Ω|∇φ| ≤ |Ω|^{1/3}‖∇φ̃‖_{L^{3/2}}. Therefore |Ω| ≥ c(ε₁,r₀) > 0: even P2 fails for small ε. ∎

**6.2 The exact place where the proof stops for n = 2.** It is Lemma R, the choice of e₂ ⊥ e₁, ξ. In the plane the only possible corrugation direction orthogonal to e₁ is ξ itself. Then in my formula of 3.1 the ridge term is χs^{1/4}g″·[(u·ξ)²+(ξ·ξ)²] = χs^{1/4}g″ ≥ −Cs^{3/20} instead of −Cs^{43/20}, and (5.2) is false. No other corrugation can help: J = Δ and ∫_QΔφ′ = ∫_QΔφ ≤ Cs for changes with compact support, while the conclusion of Lemma R (cells with Δφ′ ≈ s^{1/4} on a fraction ≥ ½ and Δφ′ > 0 elsewhere) needs an integral ≥ ½s^{1/4}.
 All other steps survive in dimension 2. In particular Lemma I is true for n = 2 (drop y″ and μ): the trace of s₁e₂⊗e₂+D²ψ is ≥ s₁+½as₁κ for t ≤ 1 and ≥ 0.9s₁ in the ring. There an island uses up the mass s₁ that was stored before; in dimension 2 this store cannot be refilled, in dimension ≥ 3 Lemma R refills it: D²_{22} becomes ≈ s^{1/4} in the cells, and the equal negative mass is put on the ridges, where J does not see it since the plane (ν,ξ) is almost orthogonal to e₂. So the theorem is consistent with dimension 2, and the use of n ≥ 3 is visible and unavoidable.

**6.3 Same test for n ≥ 3 (flux test).** φ̃ defined as above is Lipschitz with φ̃ = φ₀ near ∂Q₀ and ∇φ̃ = 0 on the islands. Integrating ∂_{r}φ̃ over rays gives ∫_Ω|∇φ| ≥ c > 0, so sup_Ω|∇φ| ≥ c/|Ω|. With statement 4 (in the proof: |∇φ| ≤ Cτ^{−1/100}) this forces |Ω| ≥ cτ^{1/100}, i.e. c_V ≤ 1/100 in the form in which the theorem is proved. The proof gives c_V ≤ ε/40 ≤ 1/4000: no contradiction. (If the text had claimed c_V > 1/100, it would be wrong.) The mechanism is also right quantitatively: ∫_{Q∖I}∂₁φ′ = ∫_Q∂₁φ, so the mean slope outside the islands grows by 1/(1−|I|/|Q|) per generation, which is ≤ 2C₅. That gradient integrals of strict profiles can grow without bound for n = 3 is also Proposition 2.2 of [A1]; in dimension 2 it is impossible by 6.1.

**6.4 n = 3 separately.** y″ = y₃ ∈ ℝ. Lemma R: e₂ is ± the cross product of e₁ and ξ. Lemma I: (e₁,e₂,e₃) with e₃ = ξ; μ is a bump on (−1/8,1/8); E₃, E₄ have only j = 3; D²F(y^±) is diagonal with the third eigenvalue 128|ψ(y^±)| > 0. Fact 1 needs only n ≥ 2, (4.1) needs three orthonormal vectors. Tube estimate and Lemma 0: only the constants change (∂{|y″| < 1} = two planes). No step needs n ≥ 4.

## 7. Tests on examples and numerics

Numerics are not part of the verdict; they were used to try to refute the lemmas at the worst points. Code in `audit_code_A/` (written independently of `code_A/`; auxiliary functions piecewise polynomial of class C³, since only two derivatives matter).

**7.1 Chains of generations with the actual function (`stress_chain.py`, 7000-9000 digits).** Start cube of Lemma 0 (ε₁ = ½) with s between 10^{−60} and 10^{−120}, then up to four generations: Lemma R, then a ridge cube, a cube in the cut-off zone, at a corner, at a face, at the edge of a ridge, or a cell; for s ≥ s₀₀ Lemma I with its explicit F and a Whitney cube at the saddle, at ∂I, at a tip, in the ring R < |y′| < 2R, near the edge of supp μ, or far away; then Lemma R again in this cube, and so on (type numbers down to 10^{−3200}). In every new cube both conditions of type G(s) and J ≥ ½s^{3/2}A/ℓ were tested at the centre, at corners and at random points, with exact jets of the sum of all changes.

| run | chains | cubes tested | failures | max of \|normalized Hessian\|/s | min of sum/s^{3/2} | min J/s^{3/2} |
|---|---|---|---|---|---|---|
| n = 3 | 40 | 188 (91 ridge/cut-off/corner/face, 43 cells, 14 Whitney, 40 start) | 0 | 5·10^{−4} | 2.35 | 2.35 |
| n = 4 | 25 | 115 (55, 30, 5, 25) | 0 | 5·10^{−4} | 2.49 | 2.49 |
| n = 3, s₀ = 10^{−100} (9000 digits) | 30 | 139 (66, 32, 11, 30) | 0 | 4·10^{−6} | 2.41 | 2.41 |

In the same chains (λ_max+λ_min)/β for the island function was ≥ 0.5003 in all runs (needed: 0.0125), also at the saddle, at ∂I and at the tips. The normalized third derivative in all new cubes stays below 10^{−178} (second and third run): no growth with the generation, as Lemma D says.

**7.2 Worst-case input for (5.2) (`check_52.py`).** Random Hessians with |D²φ| ≤ s of full size and H(e₁,e₁)+H(ξ,ξ) = s^{3/2} exactly, points in ridges, cut-off zone, corners. Minimum of the sum divided by s^{3/2} (needed: ≥ ½):

| n | s = 10^{−40} | 10^{−60} | 10^{−80} | 10^{−120} |
|---|---|---|---|---|
| 3 | 0.83874 | 0.985577 | 0.998627 | 0.99999 |
| 4 | 0.857608 | 0.990596 | 0.999037 | 0.999987 |
| 5 | 0.895915 | 0.993043 | 0.99921 | 0.99999 |

The deficit 1−min decreases like s^{1/20}, exactly the reserve of term (d) in 3.1; the worst points are ridges inside the cut-off zone. So with these auxiliary functions the claim ≥ ½ starts to hold somewhere near s = 10^{−30}; the lemma is asymptotic, as stated.

**7.3 Inequality (6.3) (`check_63.py`),** n = 3, 4, 5, s₁ = 10^{−3}, 10^{−4}, R = 10^{−3}, 5·10^{−3}, random Hessians of type N(s₁,1/4000), 20000 points in each of four regions: minimum of (λ_max+λ_min)/β between 0.4957 and 0.4996 for |y′| ≤ R (also at the edge of supp μ and where b ≈ s₁), and 0.9497-0.9499 in the ring. This is the value ½−small, 0.95−small of my derivation.

**7.4 Controls (the tests can fail).** (i) Corrugation in the direction ξ instead of e₂ (the only possibility in dimension 2), 8 chains: all 11 cubes on a ridge with χ_σ ≠ 0 violate the condition, sum/s^{3/2} between −10^{281} and −10^{114}; the cubes at faces (χ_σ = 0) and the cells pass, as they must. (ii) a = 40/(20C₀) in Lemma I: ratio −1.00 in the ring for n = 3, 4, 5.

## 8. Does the theorem answer the question of the sheet

Part I alone is a statement about real functions and does not answer part (b) of the sheet. Together with Part II (audited by another reader, not by me) it does answer the question of the order in the following sense. The source (Nazarov, Polterovich, Sodin, Section 7.4) asks to extend their Theorem 1.4 (n = 2: positivity volume ≥ a/(log λ (log log λ)^{1/2})) and to explore the local asymmetry in higher dimensions; the sheet makes this precise as: find the optimal lower bound in terms of λ for Vol({f_λ>0}∩D)/Vol(D) over all balls D with {f_λ>0}∩½D ≠ ∅, for closed smooth (M^n,g), n ≥ 3. P1 plus Part II give metrics on S^n, arbitrarily close to the round one, for which the ratio is ≤ λ_j^{−c}; so no bound of the logarithmic type of dimension 2 (or of the real-analytic case) can hold for the class of smooth metrics, and with Mangoubi's lower bound c_gλ^{−(n−1)/2} the optimal bound for this class lies between two negative powers of λ. Still open: the exponent (the c produced here is extremely small: log(1/θ) is at most about c₃, the volume fraction of one island in its cell, which is a high power of s₀); other manifolds and generic metrics; balls of radius ≫ λ^{−1/2}. External consistency: Charron and Mangoubi (arXiv:2306.00159) and Charron (arXiv:2608.01345) show that every nodal domain of a smooth metric contains a ball of radius λ^{−1/2} times a power of an (iterated) logarithm; so a positive nodal domain that meets D_j cannot be contained in D_j. This agrees with P1: since J_φ > 0, φ has no local maximum in Ω (saddles have index 1), so every component of {φ > t}∩Ω reaches ∂Q₀.

## 9. Novelty and credit

P3 is confirmed as far as a short search allows (29 December 2026, web and arXiv: local asymmetry, positivity volume, sign distribution, smooth metrics, dimension ≥ 3, counterexample; envelopes, corrugations, truncated Laplacians). Found and compared: Mangoubi (arXiv:math/0703663, Theorem 1.2), Charron-Mangoubi, Charron (inner radius), Muirhead-Wigman (arXiv:2604.22567, random eigenfunctions), an unrefereed preprint of 22 September 2026 on harmonic functions (arXiv:2609.11444), Birindelli-Galise-Ishii (arXiv:1612.01700, operators that are sums of k extreme eigenvalues of the Hessian; maximum principles, no construction of this kind), the November 2026 version of arXiv:2103.11633 (the L¹ masses of f⁺ and f⁻ are balanced in balls of radius j_{n/2,1}λ^{−1/2}; no conflict, it concerns mass and a larger radius), arXiv:2612.37358 (22 December 2026, exponents for the nodal measure; no sign question). None of them contains P1, P2 or sets like the islands. Verdict: NEW AS FAR AS WE CAN TELL.
Credit in Section 14 of the constructor is accurate: I compared it with the text of the two manuscripts of 23 September 2026. Lemma 2.4 there ("Preparation": add CN^{−2}χh(Ns) with ds(∇φ) = 0 and ds(v) = 0; the old direction survives, where h″ > 1 all directions become good) is the first half of Lemma R; Lemma 3.2 and Proposition 3.3 of the second manuscript are the model of the iteration over many generations with constants measured at the current scale. A text search in both manuscripts for sublevel components, pockets or islands gives nothing; the radial wells of Lemma 3.2 there are functions of the variables transverse to the gradient and create no compact sublevel components.

## 10. Log
- 15:17-15:32 PT: brief, claims, complete reading of `constructor_A.md`, every inequality recomputed by hand.
- 15:45 PT: first version with the verdicts on Lemma R and Lemma I and the derivations of Section 3.
- until 17:05 PT: Sections 4-9, stress tests (3 runs), worst-case tests of (5.2) and (6.3), controls, literature. No change of a verdict.
