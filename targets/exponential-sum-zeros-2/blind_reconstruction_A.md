Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): zeros of sums of n exponentials in discs (N125)

Status of this file: FIRST VERSION, saved 06:01 PT (Pacific time, 22 Dec 2026; md5 of that version 51c89637bd7e0adb1692f9fdb225c4c2). It will be refined until 07:15 PT.

Read: only `targets/exponential-sum-zeros-2/blind_statements_A.md`. Nothing else of the folder, no other folder on the subject, no sheet, no git history. No literature search so far. `blind_hints_A.md` not opened so far.

Own work started 04:56 PT.

## Verdict table (first version)

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem 1 | NOT RECONSTRUCTED (so far) | Proved here: the small-disc case (at most n−1 zeros in every disc of radius ρ₀/Δ, ρ₀ absolute), collinear roots (C = 2/π), n ≤ 2, Δ = 0, and the general bounds (n−1) + (2/π)·L·r (L = length of a shortest path through the roots, so L ≤ C√n·Δ) and (3/2)(n−1) + CΔr. Missing: the step from "short path" to an O(Δ) cost; see Section 5. |
| Corollary 2 | VALID WITH FIXES, conditional on Theorem 1 | Needs l ≥ 1 (false for l = 0 if a disc of radius 0 is a point: e^{iz} − 1, n = 2, l = 0). Any δ < 1/C works. |
| Corollary 3 | VALID, conditional on Theorem 1 | γ = 1/C. |
| Corollary 4(a) | VALID, conditional on Theorem 1 | Same C. Case d = 0 by the multiplicity bound; if d′ = 0 the bound holds with d·d′ := 0 even for d = ∞. |
| Corollary 4(b) | VALID, conditional on Theorem 1 | Jensen's formula; conversely 4(b) implies Theorem 1 with C replaced by (e−1)C. |

## 1. Conventions and reductions

Throughout, p ∈ V_Q ∖ {0}, deg Q = n, the roots of Q (with multiplicity) are μ_1, …, μ_n, and N(p, B) is the number of zeros of p in a set B counted with multiplicity.

(R1) Multiplicity. A zero of p has multiplicity at most n−1: p is the solution of the order-n equation Q(D)p = 0 with initial data (p(z₀), …, p^{(n−1)}(z₀)) at z₀, so these cannot all vanish.

(R2) Shift of the roots. e^{−az}p ∈ V_{Q(·+a)}, same zeros. So we may assume the roots lie in the closed disc D̄(0, Δ).

(R3) Translation of the disc. p(· + z₀) ∈ V_Q. So we may assume the disc is D̄(0, r).

(R4) Scaling. If Δ > 0, p(z/Δ) ∈ V_{Q̃} with roots μ_k/Δ in D̄(0,1), and D̄(0,r) becomes D̄(0,Δr). So we may assume Δ = 1. If Δ = 0, Q = (ζ−μ)^n and p = e^{μz}P(z) with deg P ≤ n−1, so p has at most n−1 zeros in ℂ.

(R5) Additive constants are harmless once the small-disc case is known. If for all p, r one has N(p, D̄(0,r)) ≤ (n−1) + A + BΔr, and N(p, D̄(0,r)) ≤ n−1 whenever Δr ≤ ρ₀, then Theorem 1 holds with C = B + A/ρ₀. So the essential content of Theorem 1 is the coefficient 1 in front of n−1 for large Δr.

## 2. The corollaries from Theorem 1

Corollary 4(a). If d = 0, U is at most a point, and (R1) gives at most n−1 zeros. If d′ = 0, p = e^{μz}P with deg P ≤ n−1 (R4). Otherwise pick u ∈ U and a root μ; U ⊂ D̄(u, d) and the roots lie in D̄(μ, d′). Theorem 1 with r = d, Δ = d′ gives at most (n−1) + Cdd′ zeros. VALID (with the stated reading of d·d′ when d′ = 0, d = ∞).

Corollary 4(b). Jensen's formula: for every t > 0, m(t) = log|c| + k log t + ∫_0^t (N(s) − k) ds/s, where k is the order of p at z₀, c the leading Taylor coefficient there and N(s) the number of zeros in |z − z₀| < s. Hence m(t₂) − m(t₁) = ∫_{t₁}^{t₂} N(s) ds/s ≤ ∫_{t₁}^{t₂} ((n−1) + CΔs) ds/s = (n−1) log(t₂/t₁) + CΔ(t₂ − t₁). (Zeros on circles do not matter: N(s) differs from the closed-disc count only for countably many s.) VALID.
Converse: N(t) log(e) ≤ ∫_t^{et} N(s) ds/s ≤ (n−1) + CΔ(e−1)t, so 4(b) implies Theorem 1 for open discs with constant (e−1)C; closed discs by letting the radius decrease to r.

Corollary 2. Put μ_k = iλ_k ∈ D̄(0,1) and Q = Π(ζ − μ_k) (repetitions allowed; p ∈ V_Q). For l ≥ 1 and δ < 1/C, a disc of radius δl contains at most (n−1) + Cδl < l + n − 1 zeros. VALID for l ≥ 1. For l = 0 the statement is false if a disc of radius 0 is a point: n = 2, p = e^{iz} − 1 has the zero 0, that is l + n − 1 = 1 zero. So ℕ must mean {1, 2, …}. VALID WITH FIXES.

Corollary 3. The roots λ̃_k lie in D̄(0, n−1). Let j ≥ n (for j ≤ n−1 the right side is ≤ 0) and ρ = |z − z_j|. The closed disc D̄(z, ρ) contains z_1, …, z_j, so at least j zeros. If ρ = 0, z is a zero of multiplicity ≥ j ≥ n, contradicting (R1). If ρ > 0, Theorem 1 gives j ≤ (n−1) + C(n−1)ρ, i.e. ρ ≥ (j − (n−1))/(C(n−1)). So γ = 1/C works. VALID.

## 3. What is proved of Theorem 1

### 3.1 Two Rolle-type lemmas (variation of the argument)

For a continuous nonvanishing f on a curve, Var arg f is the total variation of a continuous branch of arg f. For f analytic near a segment or near a convex closed curve Γ, Crofton's formula gives Var arg f = ∫_0^π #{z : Im(e^{iα} f(z)) = 0} dα.

Lemma A (segment). If f is analytic near a segment I = {z₀ + t e^{iθ} : 0 ≤ t ≤ ℓ}, and f, f′ do not vanish on I, then Var_I arg f ≤ Var_I arg f′ + π.
Proof. For fixed α, g(t) = Im(e^{iα} f(z₀ + te^{iθ})) has g′(t) = Im(e^{i(α+θ)} f′). Real Rolle: #zeros g ≤ #zeros g′ + 1. Integrate over α ∈ [0, π) and use Crofton (the shift by θ does not change the integral). ∎

Lemma B (closed convex curve). If Γ is a convex closed polygon (or a smooth convex closed curve) and f, f′ do not vanish on Γ, then Var_Γ arg f ≤ Var_Γ arg f′ + 2π.
Proof. g_α = Im(e^{iα} f∘γ) is periodic; between two consecutive zeros its one-sided derivative changes sign, either at a zero of Im(e^{i(α+θ_i)} f′) inside a side, or at a corner. Integrating over α, the corners contribute the sum of the exterior angles, 2π. (For a smooth curve: g′ = Im(e^{iα} f′ γ′) and Var arg γ′ = 2π.) ∎

### 3.2 Bounds that follow

Write V_Γ(f) = Var_Γ arg f / (2π); then N(p, inside Γ) ≤ V_Γ(p) by the argument principle. Assume (R2) with roots in D̄(0, Δ) and choose the curves so that none of the finitely many functions below vanishes on them (possible: countably many zeros).

(i) Collinear roots: C = 2/π. If all μ_k lie on a line, rotate (z ↦ e^{iφ}z) and shift (R2) so that they are real, in [λ_min, λ_max], λ_max − λ_min ≤ 2Δ. On a horizontal line the function x ↦ p(x + ib) is a quasi-polynomial in x with real exponents; Lemma A applied to e^{−λ₁x}·(·) (a positive factor, so no change of argument) and induction on n give Var arg ≤ (n−1)π on every horizontal segment. In the strip |Im z| ≤ r′ the extreme terms dominate as Re z → ±∞, so all zeros of the strip lie in a rectangle [−X, X] × [−r′, r′]; letting X → ∞ the vertical sides contribute (λ_max − λ_min)·2r′ to the change of the argument. Hence N(p, strip) ≤ (n−1) + (λ_max − λ_min) r′/π ≤ (n−1) + 2Δr′/π. Every disc of radius r lies in such a strip (after rotation), r′ ↓ r. So Theorem 1 holds with C = 2/π for collinear roots. (For n = 2 the roots are always collinear: C = 2/π, sharp up to the rounding.)

(ii) Triangles: (3/2)(n−1) + CΔr. On a segment I in direction e^{iθ}, order the roots by Im(μ e^{iθ}) and apply Lemma A along the chain p, (D−μ₁)p, (D−μ₂)(D−μ₁)p, …, each time multiplied by the exponential of the current root; switching the exponential from μ_k to μ_{k+1} costs |Im((μ_{k+1}−μ_k)e^{iθ})|·|I|, and these costs telescope. Result: Var_I arg p ≤ (n−1)π + 3Δ|I|. Summing over the three sides of a triangle around D̄(0, r): N ≤ (3/2)(n−1) + CΔr. Coefficient 3/2, not 1.

(iii) Closed curve: (n−1) + (2/π) L r, L = length of the polygonal path μ_1 → μ_2 → … → μ_n (any order). Lemma B along the circle |z| = r′ with the chain e^{−μ₁z}p, e^{−μ₁z}p₁, e^{−μ₂z}p₁, …: each derivative step costs exactly 1, each switch costs V(e^{(μ_{k+1}−μ_k)z}) = 2|μ_{k+1} − μ_k| r′/π, and the last function e^{−μ_n z}p_{n−1} is constant. Hence N ≤ (n−1) + (2r/π)·L. A shortest path through n points of D̄(0,Δ) has length ≤ C√n·Δ (snake through strips of width Δ/√n), so N ≤ (n−1) + C√n·Δr. Coefficient 1, but the r-term is not absolute.

### 3.3 Small discs, every n (Hayman-type, with an absolute radius)

Proposition H. There is an absolute ρ₀ > 0 such that no p ∈ V_Q ∖ {0}, roots of Q in D̄(0,1), has n zeros (with multiplicity) in a closed disc of radius ρ₀.

Proof (own; uses two standard facts: the Harish-Chandra–Itzykson–Zuber formula and concentration of measure on U(n)).
Let G(z; μ) = ∫_{U(n)} exp(tr(Z U M U*)) dU with Z = diag(z_1..z_n), M = diag(μ_1..μ_n). By HCIZ, det[e^{z_i μ_j}] = V(z) V(μ) G(z; μ) / c_n with c_n = Π_{k<n} k! and V the Vandermonde products; G is entire in all variables. Using divided differences in z (functionals) and in μ (the Newton basis [μ_1..μ_k]_ζ e^{ζz} of V_Q), the matrix of the functionals "divided differences of p on the multiset z_1..z_i" against the Newton basis has determinant ±G(z; μ)/c_n, by continuity also for repeated z's and μ's. If p ∈ V_Q ∖ {0} vanishes on the multiset {z_1..z_n}, this matrix has a kernel, so G(z; μ) = 0.
Now let |z_i| ≤ ρ, |μ_j| ≤ 1. f(U) = tr(ZUMU*) is 2ρ√n-Lipschitz for the Hilbert–Schmidt distance, E f = tr Z · tr M / n, and on U(n) an L-Lipschitz function satisfies P(|f − Ef| ≥ t) ≤ 4 exp(−n t²/(cL²)) = 4 exp(−t²/(4cρ²)). With X = f − Ef: G = e^{Ef} E e^X and |E e^X − 1| = |E(e^X − 1 − X)| ≤ E(|X|² e^{|X|}) ≤ C′ρ² < 1 for ρ ≤ ρ₀. So G ≠ 0. ∎

Consequence: Theorem 1 holds for Δr ≤ ρ₀ with the bound n−1, and by (R5) Theorem 1 is equivalent to the weaker bound (n−1) + A + BΔr for Δr ≥ ρ₀.

## 4. Numerical evidence (not part of any proof)

`code_blind_A/explore_excess.py`, output `code_blind_A/explore_excess.txt`: for n ∈ {6, 10, 16, 24}, roots in four configurations (Chebyshev points of [−1,1], roots of unity, random in the disc, two clusters at ±1) and n−1 prescribed zeros in four patterns in D̄(0, r), r ∈ {1, 3, 6}, the coefficients are fixed by the n−1 zeros and all zeros in D̄(0, r) are counted by the argument principle (120 digits). The excess (count − (n−1)) is 0 except n = 6, r = 6 (values 1–2) and n = 10, r = 6 (value 1). No sign of an excess growing with n.

## 5. Missing step (first version)

The proof of Theorem 1 is not reconstructed. The smallest missing step, as of this version: a bound (n−1) + O(1 + Δr) for roots spread in two dimensions. Both Rolle-type routes above stop short of it: per-side orderings (Lemma A) cost π per derivative on each side (coefficient s/2 for an s-gon), and one closed curve (Lemma B) costs exactly 1 per derivative but forces a single order of the roots, whose path length is of order √n·Δ for spread roots.

## 6. Literature

Not searched yet (rules: only after the proofs are written down).
