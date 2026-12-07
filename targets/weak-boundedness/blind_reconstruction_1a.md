# Blind reconstruction 1a — level 1

Role: blind reconstructor (level 1: only the hypotheses and the claimed conclusions were given; no other file of this
target folder, no `STATE.md` / `PROGRESS.md`, no git history was read). Sources used: `targets/ROLES.md`,
`problems/N036-*/problem.tex`, and the task statement.

## Setting (as given)
- N ≥ 1, 0 < d ≤ N; μ a positive locally finite Borel measure on ℝ^N with μ(B(x,r)) ≤ r^d for every (closed) ball.
- K a Calderón–Zygmund kernel of dimension d: |K(x,y)| ≤ C_K |x−y|^{−d} (x ≠ y), plus Hölder smoothness of order α
  (the smoothness will not be used below; only the size bound is used).
- T_ε f(x) = ∫_{|x−y|>ε} K(x,y) f(y) dμ(y); for bounded Borel E, F:
  ⟨T_ε χ_E, χ_F⟩ = ∫_F ∫_E 1_{|x−y|>ε} K(x,y) dμ(y) dμ(x)
  (absolutely convergent: the integrand is bounded by C_K ε^{−d} and μ(E), μ(F) < ∞).
- Cubes: closed, axis-parallel; balls: closed; λS = concentric dilate. Fix a > 1.
- (W1) ∃ A ≥ 1, C < ∞: |⟨T_ε χ_Q, χ_Q⟩| ≤ C μ(AQ) for all ε > 0 and all cubes Q.
- (W2)_a ∃ A ≥ 1, C < ∞: |⟨T_ε χ_{aQ}, χ_Q⟩| ≤ C μ(AQ) and |⟨T_ε χ_Q, χ_{aQ}⟩| ≤ C μ(A·aQ) for all ε, Q.
- (W3), (W4)_a: the same with closed balls B in place of cubes Q.

## Claims to reconstruct
- **(P2)** If N − 1 < d ≤ N, then for every μ, K as above and every a > 1: (W1) ⇔ (W2)_a and (W3) ⇔ (W4)_a.
- **(P3)** If N = 1, all four conditions (W1), (W2)_a, (W3), (W4)_a are equivalent.

## Plan
Everything reduces to one geometric-measure lemma (Interaction Lemma): for S a cube or a ball and N − 1 < d ≤ N,
  I(S) := ∫_S ∫_{aS∖S} |x−y|^{−d} dμ(y) dμ(x) ≤ C_I(N,d,a) μ(aS).
(Proof steps below: Step 0 reduction, Steps 1–4 proof of the lemma, Step 5 conclusions, Step 6 remarks; verdicts at
the end.)

---------------------------------------------------------------------------------------------------------------

## Step 0. Reduction of (P2) to the Interaction Lemma  [proved, modulo Lemma IL below]

**Lemma IL (Interaction Lemma).** Let N − 1 < d ≤ N, a > 1, μ as above. There is C_I = C_I(N,d,a) < ∞ such that for
every closed cube S and every closed ball S,
  I(S) := ∫_S ∫_{aS∖S} |x−y|^{−d} dμ(y) dμ(x) ≤ C_I μ(aS).
(Explicit value of C_I in Step 4.) Note I(S) is symmetric: by Tonelli, I(S) = ∫_{aS∖S} ∫_S |x−y|^{−d} dμ(y) dμ(x).

Assume Lemma IL. Write S = Q (cube) or S = B (ball); the argument is identical, so write S. All sets below are bounded,
so every pairing ⟨T_ε χ_E, χ_F⟩ is an absolutely convergent integral and is additive in E and in F for disjoint
unions. Since S ⊂ aS (a > 1), χ_{aS} = χ_S + χ_{aS∖S}, hence for every ε > 0

  (0.1) ⟨T_ε χ_{aS}, χ_S⟩ = ⟨T_ε χ_S, χ_S⟩ + ⟨T_ε χ_{aS∖S}, χ_S⟩,
  (0.2) ⟨T_ε χ_S, χ_{aS}⟩ = ⟨T_ε χ_S, χ_S⟩ + ⟨T_ε χ_S, χ_{aS∖S}⟩,

and, using only the size bound |K(x,y)| ≤ C_K |x−y|^{−d} and 0 ≤ 1_{|x−y|>ε} ≤ 1,

  (0.3) |⟨T_ε χ_{aS∖S}, χ_S⟩| ≤ C_K I(S) ≤ C_K C_I μ(aS),   |⟨T_ε χ_S, χ_{aS∖S}⟩| ≤ C_K I(S) ≤ C_K C_I μ(aS),

uniformly in ε > 0.

*(W1) ⇒ (W2)_a* (resp. (W3) ⇒ (W4)_a). Suppose |⟨T_ε χ_S, χ_S⟩| ≤ C μ(AS) for all ε, S. Put A' := max(A, a),
C' := C + C_K C_I. By (0.1), (0.3): |⟨T_ε χ_{aS}, χ_S⟩| ≤ C μ(AS) + C_K C_I μ(aS) ≤ C' μ(A'S).
By (0.2), (0.3): |⟨T_ε χ_S, χ_{aS}⟩| ≤ C μ(AS) + C_K C_I μ(aS) ≤ C' μ(A'·aS), because AS ⊂ A·aS ⊂ A'·aS and
aS ⊂ A'·aS (concentric dilates, A' ≥ 1, a > 1). So (W2)_a (resp. (W4)_a) holds with constants (A', C').

*(W2)_a ⇒ (W1)* (resp. (W4)_a ⇒ (W3)). Suppose |⟨T_ε χ_{aS}, χ_S⟩| ≤ C μ(AS) for all ε, S (only the first half of
(W2)_a is needed). By (0.1), (0.3): |⟨T_ε χ_S, χ_S⟩| ≤ C μ(AS) + C_K C_I μ(aS) ≤ C' μ(A'S), with A', C' as above.

So (P2) follows from Lemma IL, with explicit constants: (A, C) ↦ (max(A,a), C + C_K C_I) in both directions.
Only the size condition on K is used; Hölder smoothness, and the truncation structure beyond 0 ≤ 1_{|x−y|>ε} ≤ 1,
play no role.

---------------------------------------------------------------------------------------------------------------

## Step 1. Dyadic grid, boundary cubes, and capture of the pairs  [proved]

Notation. S is a closed cube (centre c, side ℓ) or a closed ball (centre c, radius ρ). Put λ := ℓ (cube) or λ := ρ
(ball); Γ := ∂S (topological boundary); F := aS ∖ S. For k ≥ 0: λ_k := 2^{−k} λ and
  𝒢_k := { ∏_{i=1}^N [c_i + n_i λ_k, c_i + (n_i+1) λ_k) : n ∈ ℤ^N }.
Each 𝒢_k is a partition of ℝ^N into half-open cubes of side λ_k; every P ∈ 𝒢_k is the disjoint union of its 2^N
children in 𝒢_{k+1}; for k < k' every P' ∈ 𝒢_{k'} lies in exactly one P ∈ 𝒢_k.
Boundary cubes: 𝒢_k^∂ := { P ∈ 𝒢_k : dist(P, Γ) ≤ λ_k }.

(1.a) *Segment crossing.* If x ∈ S and y ∈ F then x ≠ y, and there is z ∈ Γ on the segment [x, y]; hence
dist(x, Γ) ≤ |x−y| and dist(y, Γ) ≤ |x−y|. Proof: φ(t) = x + t(y−x); T := {t ∈ [0,1] : φ(t) ∈ S} is closed
(S closed), 0 ∈ T, 1 ∉ T. Let t* = max T < 1. Then φ(t*) ∈ S and φ(t) ∉ S for t ∈ (t*, 1], so φ(t*) ∈ ∂S.

(1.b) *Neighbours.* If x ∈ P_1 ∈ 𝒢_k, y ∈ P_2 ∈ 𝒢_k and |x−y| ≤ λ_k, then P_2 = P_1 + λ_k e for some
e ∈ {−1,0,1}^N. Proof: write P_1 = ∏[α_i, α_i+λ_k), P_2 = ∏[β_i, β_i+λ_k), β_i − α_i ∈ λ_k ℤ. If β_i ≥ α_i + 2λ_k then
y_i ≥ β_i ≥ α_i + 2λ_k > x_i + λ_k, contradicting |x_i − y_i| ≤ |x−y| ≤ λ_k; symmetrically β_i ≤ α_i − 2λ_k is
impossible. Write 𝒩(P_1) for these 3^N cubes; P_2 ∈ 𝒩(P_1) ⇔ P_1 ∈ 𝒩(P_2).

(1.c) *Splitting by scale.* S × F is the disjoint union of Ω_∞ := {(x,y) : |x−y| > λ_1} and
Ω_k := {(x,y) : λ_{k+1} < |x−y| ≤ λ_k}, k ≥ 1 (all pairs have |x−y| > 0 by (1.a)).

*Large scales.* aS is contained in the closed ball B̄(c, R_a), R_a := a√N ℓ/2 (cube) or aρ (ball); by the growth
condition μ(F) ≤ μ(aS) ≤ R_a^d. Hence
  ∫∫_{Ω_∞} |x−y|^{−d} dμ dμ ≤ λ_1^{−d} μ(S) μ(F) ≤ (R_a/λ_1)^d μ(S) = C_∞ μ(S),
  C_∞ := (a√N)^d (cube), (2a)^d (ball).

*Small scales.* Let k ≥ 1 and (x,y) ∈ Ω_k; let P_1, P_2 ∈ 𝒢_k contain x, y. By (1.a), dist(P_1, Γ) ≤ dist(x, Γ) ≤
|x−y| ≤ λ_k, so P_1 ∈ 𝒢_k^∂; likewise P_2 ∈ 𝒢_k^∂; by (1.b), P_2 ∈ 𝒩(P_1). Hence
Ω_k ⊂ ⋃_{P_1 ∈ 𝒢_k^∂} ⋃_{P_2 ∈ 𝒩(P_1) ∩ 𝒢_k^∂} (S ∩ P_1) × (F ∩ P_2), and with |x−y|^{−d} < λ_{k+1}^{−d} = 2^d λ_k^{−d} on Ω_k
and uv ≤ (u² + v²)/2,
  ∫∫_{Ω_k} |x−y|^{−d} ≤ 2^d λ_k^{−d} Σ_{P_1} Σ_{P_2 ∈ 𝒩(P_1)} μ(S∩P_1) μ(F∩P_2)
                      ≤ 2^{d−1} 3^N λ_k^{−d} Σ_{P ∈ 𝒢_k^∂} [ μ(S∩P)² + μ(F∩P)² ]
(each P has at most 3^N neighbours, and the neighbour relation is symmetric). Therefore

  (1.d) I(S) ≤ C_∞ μ(S) + 2^{d−1} 3^N ( Σ(S) + Σ(F) ),   where for a bounded Borel set G
        Σ(G) := Σ_{k ≥ 1} Σ_{P ∈ 𝒢_k^∂} λ_k^{−d} μ(G ∩ P)².

The whole point is now to show Σ(G) ≤ C μ(G) (Steps 2–3). The naive bound λ_k^{−d} μ(G∩P)² ≤ c_0 μ(G∩P) only gives
Σ(G) ≲ ∫_G log(λ/dist(x,Γ)) dμ(x), which is NOT ≤ C μ(G) in general (μ|_G concentrated in a thin layer along Γ);
a genuinely quadratic argument is needed.

---------------------------------------------------------------------------------------------------------------

## Step 2. Few boundary subcubes: the only place where d > N − 1 enters  [proved]

**Lemma C (counting).** Let M_N := 4N√N(1+√N). For all k ≥ 0, m ≥ 1 and P ∈ 𝒢_k,
  #{ P' ∈ 𝒢_{k+m}^∂ : P' ⊂ P } ≤ M_N 2^{m(N−1)}.
(This holds for every d; it is a statement about Γ = boundary of a cube or sphere.)

Proof. Put s := λ_{k+m}, L := λ_k = 2^m s, t := (1+√N) s. If P' ∈ 𝒢_{k+m}^∂ then every q ∈ P' satisfies
dist(q, Γ) ≤ diam(P') + dist(P', Γ) ≤ √N s + s = t, i.e. P' ⊂ U_t := {q : dist(q,Γ) ≤ t}. The cubes P' are pairwise
disjoint, have Lebesgue measure s^N and lie in P ∩ U_t, so their number is ≤ |P ∩ U_t| / s^N. It suffices to show
  (2.a) |P ∩ U_t| ≤ 4N√N · t · L^{N−1},
since then the number is ≤ 4N√N (1+√N) s L^{N−1} / s^N = M_N (L/s)^{N−1} = M_N 2^{m(N−1)}.

*Cube.* Γ = ∂Q lies in the union of the 2N hyperplanes H_{i,±} = {q_i = c_i ± ℓ/2}, so U_t ⊂ ⋃_{i,±} {|q_i −
(c_i ± ℓ/2)| ≤ t} and |P ∩ {|q_i − h| ≤ t}| ≤ 2t L^{N−1}. Hence |P ∩ U_t| ≤ 4N t L^{N−1}.

*Ball.* Γ = ∂B(c,ρ) =: Σ_ρ and dist(q, Σ_ρ) = | |q−c| − ρ |, so U_t = {ρ − t ≤ |q−c| ≤ ρ + t}. By polar coordinates
about c, |P ∩ U_t| = ∫_{max(0,ρ−t)}^{ρ+t} H^{N−1}(P ∩ Σ_r) dr ≤ 2t sup_r H^{N−1}(P ∩ Σ_r), Σ_r := ∂B(c,r).
For N = 1, H^0(P ∩ Σ_r) ≤ 2. For N ≥ 2 split Σ_r into the 2N closed pieces Σ_r^{i,σ} := {c + ru : σ u_i = max_j |u_j|}
(i ≤ N, σ = ±1). On Σ_r^{i,σ} one has σu_i ≥ 1/√N > 0, so the piece lies in the open hemisphere {σ(q_i − c_i) > 0},
which is the graph q_i − c_i = σ(r² − |q' − c'|²)^{1/2} over the open disc {|q' − c'| < r} (q' := q with the i-th
coordinate deleted); its area element is r/|q_i − c_i| dq' = dq'/|u_i| ≤ √N dq'. The projection q ↦ q' maps
P ∩ Σ_r^{i,σ} injectively into the projection of P, an (N−1)-cube of side L. Hence H^{N−1}(P ∩ Σ_r^{i,σ}) ≤ √N L^{N−1}
and H^{N−1}(P ∩ Σ_r) ≤ 2N√N L^{N−1}. So |P ∩ U_t| ≤ 4N√N t L^{N−1} in all cases. ∎

*Choice of m.* Since d > N − 1 we can fix
  m := ⌈ log_2(2 M_N) / (d − N + 1) ⌉,  so that  γ := 2^{md} / (M_N 2^{m(N−1)}) = 2^{m(d−N+1)}/M_N ≥ 2.
This is the only use of d > N − 1: an m-generation descent along Γ produces at most M_N 2^{m(N−1)} < 2^{md}
boundary subcubes, i.e. strictly fewer than the factor 2^{md} by which the "d-dimensional capacity" λ^d shrinks.

---------------------------------------------------------------------------------------------------------------

## Step 3. A quadratic potential (Bellman-type) inequality on trees  [proved]

**Lemma T.** Let 𝒯 be a rooted tree in which every node has finitely many children. Let q > 1, b ≥ 1 with
γ := q^d / b > 1, c_0 > 0. Suppose each node P carries a scale r_P > 0 and a weight w(P) ≥ 0 with
  (i) r_{P'} = r_P / q for every child P' of P;   (ii) P has at most b children;
  (iii) w(P) ≤ c_0 r_P^d;                          (iv) Σ_{P' child of P} w(P') ≤ w(P).
Then Σ_{P ∈ 𝒯} r_P^{−d} w(P)² ≤ C_T w(root), with C_T := 2c_0 γ/(γ−1).

Proof. Put κ := 1/(γ−1) (so κγ = 1+κ), C_T = 2c_0(1+κ), g(θ) := C_T θ − κθ² for θ ∈ [0, c_0] (g ≥ 0 there since
C_T ≥ κc_0), and θ_P := w(P)/r_P^d ∈ [0, c_0].

*One-step inequality:* for every node P with children P'_1, …, P'_{b'} (0 ≤ b' ≤ b),
  (3.a) θ_P² + q^{−d} Σ_i g(θ_{P'_i}) ≤ g(θ_P).
Let θ := θ_P, x_i := θ_{P'_i}, M := q^{−d} Σ_i x_i. By (i), (iv): M r_P^d = Σ_i x_i r_{P'_i}^d = Σ_i w(P'_i) ≤ w(P) = θ r_P^d,
so 0 ≤ M ≤ θ ≤ c_0. By Cauchy–Schwarz and (ii), Σ_i x_i² ≥ (Σ_i x_i)²/b = q^{2d}M²/b (trivially true if b' = 0, since then
M = 0). Hence
  LHS of (3.a) = θ² + C_T M − κ q^{−d} Σ_i x_i² ≤ θ² + C_T M − κγ M² = θ² + C_T M − (1+κ) M²,
  g(θ) − [θ² + C_T M − (1+κ)M²] = C_T(θ − M) − (1+κ)(θ² − M²) = (θ − M)[C_T − (1+κ)(θ + M)] ≥ 0,
because θ − M ≥ 0 and (1+κ)(θ + M) ≤ 2c_0(1+κ) = C_T. This proves (3.a).

*Induction.* For a node P and n ≥ 0 let Φ_n(P) := Σ r_{P'}^{−d} w(P')² over the descendants P' of P (P included) at
most n generations below P. Claim: Φ_n(P) ≤ r_P^d g(θ_P). For n = 0: r_P^{−d} w(P)² = r_P^d θ_P² ≤ r_P^d g(θ_P), since
θ² ≤ g(θ) ⇔ (1+κ)θ ≤ C_T, true for θ ≤ c_0. For n ≥ 1, by the induction hypothesis applied to the children and by (i):
Φ_n(P) = r_P^d θ_P² + Σ_i Φ_{n−1}(P'_i) ≤ r_P^d [θ_P² + q^{−d} Σ_i g(θ_{P'_i})] ≤ r_P^d g(θ_P) by (3.a).
Letting n → ∞ (monotone convergence for the nonnegative series) and using g(θ) ≤ C_T θ:
Σ_{P∈𝒯} r_P^{−d} w(P)² ≤ r_root^d g(θ_root) ≤ C_T w(root). ∎

Remark (sanity, c_0 = 1, q = 2). For a chain (b = 1) with w(P_k) = min(M, 2^{−kd}), M = 2^{−Kd}, the sum is exactly
M(1 + 2^d − M)/(2^d − 1); for uniform spreading over b = 2^{N−1} children per generation, w = min(M 2^{−(N−1)k}, 2^{−kd})
per node at depth k and M = 2^{−Kβ}, β := d − N + 1 > 0, it is exactly M(1 + 2^β − M)/(2^β − 1) (the depth-k level
contributes M² 2^{kβ} for k < K and 2^{−kβ} for k ≥ K). Both are linear in M, as the lemma predicts. The quadratic penalty
−κθ² is what turns "at each step, mass is either lost or concentrated into fewer than q^d cubes" into a bound.

---------------------------------------------------------------------------------------------------------------

## Step 4. Proof of Lemma IL, with constants  [proved]

Fix a bounded Borel set G (G = S or G = F) and put c_0 := (√N/2)^d. Every P ∈ 𝒢_k lies in the closed ball of radius
√N λ_k/2 about its centre, so μ(G ∩ P) ≤ c_0 λ_k^d.

*Forest.* For j ∈ {1, …, m} let 𝒯_j have node set ⋃_{n≥0} 𝒢^∂_{j+nm}, roots 𝒢^∂_j, and let the parent of
P' ∈ 𝒢^∂_{j+(n+1)m} be the unique P ∈ 𝒢_{j+nm} with P' ⊂ P; this P belongs to 𝒢^∂_{j+nm} because
dist(P, Γ) ≤ dist(P', Γ) ≤ λ_{j+(n+1)m} ≤ λ_{j+nm}. Every P ∈ 𝒢^∂_k, k ≥ 1, is a node of exactly one 𝒯_j (j ≡ k mod m).
Each tree of 𝒯_j (rooted at some P_0 ∈ 𝒢^∂_j) satisfies the hypotheses of Lemma T with r_P := λ_{k(P)}, q := 2^m,
b := M_N 2^{m(N−1)} (Lemma C), w(P) := μ(G ∩ P), c_0 as above: (i) is the scale relation, (ii) is Lemma C, (iii) was
just shown, (iv) holds because the children are pairwise disjoint subsets of P. By the choice of m, γ = q^d/b ≥ 2, so
C_T ≤ 4c_0. Lemma T gives Σ_{P in the tree of P_0} λ_{k(P)}^{−d} μ(G∩P)² ≤ 4c_0 μ(G ∩ P_0). The roots P_0 ∈ 𝒢^∂_j are
pairwise disjoint, so summing over roots and then over j = 1, …, m:

  (4.a) Σ(G) ≤ 4 m c_0 μ(G)   for every bounded Borel G.

*Conclusion.* Insert (4.a) for G = S and G = F into (1.d) and use μ(S) + μ(F) = μ(aS) (S ⊂ aS, F = aS ∖ S):

  I(S) ≤ C_∞ μ(S) + 2^{d−1} 3^N · 4 m c_0 (μ(S) + μ(F)) ≤ C_I μ(aS),

  C_I(N,d,a) := C_∞ + 2^{d+1} 3^N m (√N/2)^d = C_∞ + 2 · 3^N · N^{d/2} · m,
  C_∞ = (a√N)^d for cubes, (2a)^d for balls,   m = ⌈ log_2(8N√N(1+√N)) / (d − N + 1) ⌉.

So Lemma IL holds; C_I = O_{N,a}(1/(d − N + 1)) as d ↓ N − 1. (In particular I(S) < ∞; this also re-proves μ(∂S) = 0,
which is not needed separately.) ∎

---------------------------------------------------------------------------------------------------------------

## Step 5. (P2) and (P3)  [proved]

**(P2).** Let N − 1 < d ≤ N, a > 1, μ, K as in the setting. Lemma IL holds for all cubes and all balls (Step 4), so by
Step 0: (W1) ⇔ (W2)_a and (W3) ⇔ (W4)_a, with (A, C) ↦ (max(A,a), C + C_K C_I(N,d,a)) in each direction. ∎

**(P3).** Let N = 1. A closed cube in ℝ is a closed interval [c − s, c + s] = B̄(c, s), a closed ball, and conversely;
concentric dilates agree: λ[c−s, c+s] = [c − λs, c + λs] = λB̄(c,s). Hence (W1) and (W3) are literally the same
statement, and so are (W2)_a and (W4)_a. Since N − 1 = 0 < d ≤ 1 = N, (P2) gives (W1) ⇔ (W2)_a. Therefore all four
conditions are equivalent (and, as a ↦ (W2)_a is equivalent to (W1) for every a > 1, also independent of a).
(Degenerate cubes/balls of size 0, if admitted, are irrelevant: μ({x}) ≤ r^d for all r > 0, so μ({x}) = 0 and both
sides of every inequality vanish.) ∎

---------------------------------------------------------------------------------------------------------------

## Step 6. Remarks, robustness, sanity checks

(6.a) *The dilate aS on the right of Lemma IL cannot be replaced by S.* N = 1, d = 1, μ = ½·Lebesgue on [1−η, 2]
(growth: μ([x−r,x+r]) ≤ r), S = [0,1], a = 3: μ(S) = η/2 but I(S) = ¼ ∫_{1−η}^{1} ∫_1^2 (y−x)^{−1} dy dx ≥ c η log(1/η).
So the interaction is controlled by μ(aS), not by μ(S); this is why the dilation constant becomes max(A, a) in Step 0.
This is harmless because (W1)–(W4) allow any fixed A ≥ 1.

(6.b) *Lemma IL fails at d = N − 1 (so the hypothesis d > N − 1 is genuinely used by this route).* N = 2, d = 1,
Q = [0,1]², a > 1, an integer k_0 ≥ 1 with 2^{−k_0} ≤ (a−1)/2,
  μ := ¼ H¹⌊({1}×[0,1]) + Σ_{k≥k_0} (8k²)^{−1} H¹⌊({1+2^{−k}}×[0,1]).
A closed disc of radius r meets a segment in length ≤ 2r, so μ(B(x,r)) ≤ r/2 + (2r/8)(π²/6) < r. The face {1}×[0,1]
lies in Q and the k-th segment lies in aQ∖Q (k ≥ k_0). For y on the k-th segment,
∫_0^1 (4^{−k} + (s − y_2)²)^{−1/2} ds ≥ ∫_0^{1/2} (4^{−k} + u²)^{−1/2} du = asinh(2^{k−1}) ≥ k log 2, hence
I(Q) ≥ Σ_{k≥k_0} (8k²)^{−1} · ¼ · k log 2 = ∞ while μ(aQ) < 1. (This only shows that the absolute-value route needs
d > N − 1; I did not try to decide whether (P2) itself fails for d ≤ N − 1 — not asked.)

(6.c) *What is actually used.* Only |K(x,y)| ≤ C_K|x−y|^{−d} (no smoothness, no antisymmetry), the growth bound on
closed balls, and the geometry of Γ through Lemma C. The segment-crossing fact (1.a) holds for any set S (closed or
not), and the argument is insensitive to which truncation is used (one- or two-sided), since only
|1_{trunc}(x,y) K(x,y)| ≤ C_K |x−y|^{−d} enters (0.3).

(6.d) *Numerical sanity check of Lemma T* [numerical — evidence only, not part of the proof]. Python scripts were kept
outside the repository (`/tmp/blind1a_lemmaT_check2.py`). (1) The one-step inequality (3.a) with g(θ) = C_Tθ − κθ²
was tested on 2·10^5 random admissible configurations for (q, b, d) ∈ {(2,1,0.5), (2,1,1), (2,2,1.2), (2,2,1.5),
(2,3,1.7), (2,2,1.05), (4,3,1), (8,50,2)}: the minimal slack was ≥ 0 in every case (between 8·10^{−8} and 2·10^{−6},
i.e. near-equality configurations, e.g. θ → 0).
(2) Value iteration for the worst-case value V(θ) = sup Σ r^{−d}w²/r_root^d (c_0 = 1), using only feasible
(mass-non-increasing) grid configurations, gave sup_θ V(θ)/θ ≈ 5.57, 2.97, 13.94, 5.68, 53.43 versus
C_T = 6.83, 4.00, 15.45, 6.83, 58.71 for (2,1,0.5), (2,1,1), (2,2,1.2), (2,2,1.5), (2,2,1.05): below C_T and close to
it (for the chain b = 1 the exact worst case is θ(1+q^d)/(q^d−1) = 5.83θ and 3.00θ). A first run that rounded the
children's allowed mass *up* to the grid gave ratios above C_T; that discretisation creates mass (violates (iv)) and
was discarded as invalid.

(6.e) *Comparison with the written proof.* Not performed: the blindness rule of this task forbids opening any other
file of this target folder. The coordinator should compare: the load-bearing points to check in the written proof
are (1) that it bounds the interaction by μ of the dilate (6.a), not of S, and (2) how it gets a bound linear in μ
across all scales (here: the counting Lemma C, which needs d > N − 1, combined with the quadratic potential of
Lemma T). Showing only μ(∂S) = 0 would not suffice, and using the naive bound λ^{−d}μ(G∩P)² ≤ c_0 μ(G∩P) at each
scale loses a logarithm (end of Step 1).

---------------------------------------------------------------------------------------------------------------

## Verdicts (blind reconstruction, level 1)

- **(P2) — VALID (reconstructed).** For N − 1 < d ≤ N, every μ with μ(B(x,r)) ≤ r^d, every kernel with
  |K(x,y)| ≤ C_K|x−y|^{−d}, and every a > 1: (W1) ⇔ (W2)_a and (W3) ⇔ (W4)_a, with
  (A, C) ↦ (max(A,a), C + C_K C_I) in both directions, where
  C_I = C_∞ + 2·3^N·N^{d/2}·⌈log_2(8N√N(1+√N))/(d−N+1)⌉, C_∞ = (a√N)^d (cubes), (2a)^d (balls).
  The key Lemma IL, I(S) ≤ C_I μ(aS), was proved independently: Steps 1–4.
- **(P3) — VALID (reconstructed).** For N = 1, cubes and balls (and their dilates) coincide, so (W1) ≡ (W3) and
  (W2)_a ≡ (W4)_a; since 0 < d ≤ 1 satisfies d > N − 1, (P2) gives (W1) ⇔ (W2)_a. All four are equivalent: Step 5.
- Level: **1** (no key-lemma statements were supplied; none were needed).
- No issue with the claimed statements was found. Not compared with the written proof (6.e).
