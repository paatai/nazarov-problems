Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): lower bound for the growth of the gradient, critical SQG

Read: `blind_statements_B.md` and the common rules. No other file of the project was opened. No literature search was made before the proof was written down.

| Claim | Verdict | Where |
|---|---|---|
| G_𝕋(M) ≥ c (M/log M)^{1/2} | **VALID**, complete proof | Sections 1–6 |
| G_ℝ(M) ≥ c (M/log M)^{1/2} | **VALID**, complete proof (from the torus example; in fact G_ℝ ≥ the torus ratio of every smooth mean-zero datum) | Section 7 |

No correction to the statement is needed. The datum on the torus is M times one fixed function: θ₀ = M f(x₁) sin x₂. The large gradient occurs at a time t ≤ (M log M)^{-1/2}. Literature verdict: Section 9 (new as far as I can tell; the inviscid mechanism is due to Drivas–Elgindi–Jeong).

## 0. Idea

Rescale: θ(x,t) = MΘ(x,Mt), κ = 1/M,

    Θ_t + U·∇Θ + κΛΘ = 0,   U = ∇^⊥ψ,  ψ = Λ^{-1}Θ,   Θ(0) = g,  |g| ≤ 1.                         (0.1)

The quotient ‖∇·(t)‖_∞/‖∇·(0)‖_∞ is the same for θ and Θ.

* In the class of functions that are odd in x₁ and odd in x₂ the function e = sin x₁ sin x₂ is the only lowest mode of Λ, so it is stable in L² for all times, also with dissipation (a Lyapunov functional).
  The square Q = (0,π)² is invariant and e is a vortex in Q; its closed streamlines {e = q} turn with an angular velocity Ω(q) that depends strictly monotonically on q, and the value of e determines the streamline. So a *typical* fluid particle keeps its streamline and its angular velocity.
* The datum g equals e except in a thin strip around the segment {x₁ = π/2}, which goes through the centre of the vortex and joins two boundary points; on the segment g = 0. A curve Γ beside the segment, on which g ≥ 1/4, is wound up ≥ cT times until the time T.
  The image of the segment is trapped between the windings of Γ. So at time T there are two points at distance ≤ C/T where Θ ≥ 1/4 − ε₁ and |Θ| ≤ ε₁, and ‖∇Θ(T)‖_∞ ≥ cT.
* ε₁ is the change of Θ along trajectories by dissipation, ε₁ ≤ κT sup‖ΛΘ‖_∞ ≤ CκTK log M if ‖∇Θ‖_∞ ≤ K on [0,T]. With K = c₂T this is small for T = (M/log M)^{1/2}. This is the only place where the logarithm is lost.

Notation. C, c > 0 are absolute constants that may change from line to line; C_η may depend also on the width η of the strip. Q = (0,π)², p_* = (π/2,π/2), e(x) = sin x₁ sin x₂. ‖·‖_p are norms on 𝕋². M ≥ 2, κ = 1/M.

## 1. The class 𝒮 and the datum

**Symmetries.** If Θ solves (0.1), so do −Θ(−x₁,x₂,t), −Θ(x₁,−x₂,t), Θ(π−x₁,π−x₂,t). Indeed, for a reflection R one has u[Θ∘R] = −R(u[Θ]∘R), because ∇^⊥(h∘R) = −R((∇^⊥h)∘R); so u[−Θ∘R]·∇(−Θ∘R) = −(u[Θ]·∇Θ)∘R, as required.
For the rotation x ↦ 2p_*−x one has u[Θ∘R] = −u[Θ]∘R and ∇(Θ∘R) = −(∇Θ)∘R, so the product is (u·∇Θ)∘R. Λ commutes with all these maps. By uniqueness the class

    𝒮 := { odd in x₁, odd in x₂, invariant under x ↦ (π−x₁,π−x₂) }

is preserved by the flow. For Θ ∈ 𝒮:

* ψ is in 𝒮, so ψ = 0 on ∂Q, and U is tangential to ∂Q; ∇ψ(p_*) = 0, so U(p_*,t) = 0.                 (1.1)
* The Fourier series of Θ contains only frequencies k = (k₁,k₂) with k₁k₂ ≠ 0. So |k| ≥ √2, with equality only for the function e; otherwise |k| ≥ √5.                                                     (1.2)

Let X(α,t) be the flow of U, X(α,0) = α. It is smooth and area preserving, X(·,t) maps Q onto Q and ∂Q onto ∂Q, and X(p_*,t) = p_*.

**Datum.** Let χ ∈ C_c^∞((−1,1)) be even, 0 ≤ χ ≤ 1, χ(0) = 1. For 0 < η ≤ 1/4 let m(x₁) := 1 − χ((x₁−π/2)/η) on [0,π], extended as an even 2π-periodic function, and

    g(x) := m(x₁) sin x₁ sin x₂.

g ∈ C^∞(𝕋²) ∩ 𝒮 (m(π−x₁) = m(x₁)), 0 ≤ g ≤ e ≤ 1 in Q, g = e in {x ∈ Q: |x₁−π/2| ≥ η}, and g = 0 on the segment

    c_0 := {π/2} × [0,π],   p_* ∈ c_0,  the end points of c_0 are on ∂Q.

‖g−e‖_2² ≤ 4·2η·π, so ‖g−e‖_2 ≤ C√η. ‖∇g‖_∞ ≤ C/η.

Let Θ be the solution of (0.1) with this g (global and smooth by Kiselev–Nazarov–Volberg), |Θ| ≤ 1.

## 2. Three bounds under the hypothesis ‖∇Θ‖_∞ ≤ K

In Sections 2–5 let T > 0, 1 ≤ K ≤ M, and assume

    ‖∇Θ(t)‖_∞ ≤ K   for 0 ≤ t ≤ T.                                                                      (H)

**Lemma 1.** ‖∇²Θ(t)‖_∞ ≤ C_η M^{15} for 0 ≤ t ≤ T.

*Proof.* Put Y := ‖Λ⁴Θ‖_2² = ‖Δ²Θ‖_2², Z := ‖Λ^{9/2}Θ‖_2². Since div U = 0,

    ½Y' + κZ = −⟨Δ²(U·∇Θ) − U·∇Δ²Θ, Δ²Θ⟩,

and the right side is a sum of integrals ∫∂^βU·∇∂^γΘ Δ²Θ, |β|+|γ| = 4, |β| ≥ 1. Let F := ∇Θ, |F| ≤ K. We use: Riesz transforms are bounded on L^p(𝕋²), 1 < p < ∞; the Gagliardo–Nirenberg inequalities ‖∇^jF‖_{6/j} ≤ C‖F‖_∞^{1−j/3}‖∇³F‖_2^{j/3}, j = 1,2,3,
for periodic F (they follow from Hölder's inequality and integration by parts); the Sobolev inequality ‖h‖_{8/3} ≤ C‖Λ^{1/4}h‖_2 for periodic h with mean zero.
If |β| ≥ 2, then ∂^βU is a Riesz transform of ∇^{|β|−1}F, and by Hölder's inequality with the exponents 6/(|β|−1), 6/|γ|, 2 the integral is at most CK‖∇³F‖_2‖Δ²Θ‖_2 ≤ CKY.
If |β| = 1, it is at most ‖∇U‖_4‖∇⁴Θ‖_{8/3}² ≤ CK‖Λ^{17/4}Θ‖_2². All frequencies are ≥ 1, so Y ≤ ‖Λ^{17/4}Θ‖_2², and by interpolation ‖Λ^{17/4}Θ‖_2² ≤ ‖ΛΘ‖_2^{1/7}Z^{13/14} ≤ (CK)^{1/7}Z^{13/14}. Hence

    ½Y' + κZ ≤ CK^{8/7}Z^{13/14} ≤ (κ/2)Z + CK^{16}κ^{−13},     Y' + κY ≤ Y' + κZ ≤ CK^{16}κ^{−13},

and Y(t) ≤ Y(0) + CK^{16}κ^{−14} ≤ C_ηM^{30}. Finally ‖∇²Θ‖_∞ ≤ C‖Λ⁴Θ‖_2. ∎

**Lemma 2.** ‖ΛΘ(t)‖_∞ ≤ K(3 + log⁺(‖∇²Θ(t)‖_∞/K²)). So ‖ΛΘ(t)‖_∞ ≤ 16 K log M for 0 ≤ t ≤ T, if M ≥ M_0(η).

*Proof.* For h ∈ C²(𝕋²), |h| ≤ 1, Λh(x) = (4π)^{−1}∫_{ℝ²}(2h(x)−h(x+z)−h(x−z))|z|^{−3}dz. The second difference is at most |z|²‖∇²h‖_∞, 2K|z| and 4. We use these bounds for |z| < r, r < |z| < 1/K, |z| > 1/K, and get
|Λh(x)| ≤ ½r‖∇²h‖_∞ + K log(1/(Kr)) + 2K. Take r := min(1/K, K/‖∇²h‖_∞). The second claim follows from Lemma 1. ∎

**Transport.** Along trajectories (d/dt)Θ(X(α,t),t) = −κ(ΛΘ)(X(α,t),t). So for all α and all 0 ≤ t ≤ T

    |Θ(X(α,t),t) − g(α)| ≤ ε₁ := 16 κTK log M          (M ≥ M_0(η)).                                   (2.1)

## 3. Stability in L²

**Lemma 3.** Let D := Θ − e. Then ‖D(t)‖_2 ≤ η₁ := C(√η + κTK) for 0 ≤ t ≤ T, provided that √η + κTK ≤ c.

*Proof.* Let Φ := ‖Θ‖_2² − √2‖Λ^{−1/2}Θ‖_2². From (0.1), ½(d/dt)‖Θ‖_2² = −κ‖Λ^{1/2}Θ‖_2², and, because ⟨U·∇Θ,ψ⟩ = −⟨Θ,∇^⊥ψ·∇ψ⟩ = 0, ½(d/dt)‖Λ^{−1/2}Θ‖_2² = ⟨Θ_t,ψ⟩ = −κ‖Θ‖_2². Therefore, with (1.2) and the
normalisation ‖Θ‖_2² = Σ_k|Θ_k|²,

    Φ = Σ_k (1 − √2/|k|)|Θ_k|² ≥ 0,        Φ' = −2κ Σ_k (|k| − √2)|Θ_k|² ≤ 0.

Write Θ(t) = a(t)e + w(t), w ⊥ e. The mode e does not contribute to Φ, and for the other modes 1 − √2/|k| ≥ 1 − √(2/5) > 1/3. So ⅓‖w(t)‖_2² ≤ Φ(t) ≤ Φ(0) ≤ ‖w(0)‖_2² ≤ ‖g−e‖_2² ≤ Cη.
Next, ‖Λ^{1/2}Θ‖_2² ≤ ‖Θ‖_2‖∇Θ‖_2 ≤ 4π²K, so ‖Θ(t)‖_2² ≥ ‖g‖_2² − 8π²κTK, and with ‖e‖_2 = π, ‖g‖_2 ≥ π − C√η,

    π²a(t)² = ‖Θ(t)‖_2² − ‖w(t)‖_2² ≥ π² − C(√η + κTK).

Also a² ≤ ‖g‖_2²/π² ≤ 1. So a² ≥ 1/4 on [0,T] if √η + κTK ≤ c; a(0) = ⟨g,e⟩/π² > 0, a is continuous, so a > 0 and 0 ≤ 1−a ≤ 1−a² ≤ C(√η+κTK). Now ‖D‖_2 ≤ ‖w‖_2 + π(1−a). ∎

The velocity of e is u_e := ∇^⊥e/√2. Put V := U − u_e = ∇^⊥Λ^{−1}D. Then ‖V(t)‖_2 = ‖D(t)‖_2 ≤ η₁, and ‖U(t)‖_6 ≤ C‖Θ(t)‖_6 ≤ C.                                                                    (3.1)

## 4. Typical particles

**Angle variable.** The orbits of u_e in Q∖{p_*} are the closed convex curves γ_q = {x ∈ Q: e(x) = q}, 0 < q < 1. On γ_q we have |ẋ₁| = 2^{−1/2} sin x₁|cos x₂| = 2^{−1/2}(sin²x₁−q²)^{1/2}. So the period is

    P(q) = 2√2 ∫_{arcsin q}^{π−arcsin q} (sin²s − q²)^{−1/2} ds = 4√2 𝐊(√(1−q²)),      𝐊(k) = ∫_0^{π/2}(1−k²sin²φ)^{−1/2}dφ,

(substitute s = π/2−z, sin z = √(1−q²) sin φ). 𝐊 is strictly increasing, so Ω(q) := 2π/P(q) is a smooth, strictly increasing function on (0,1). Put 4ω₀ := Ω(5/8) − Ω(3/8) > 0.
Let ϑ: Q∖{p_*} → ℝ/2πℤ be 2π/P(q) times the time that the flow of u_e needs from the point (arcsin q, π/2) of γ_q to x. ϑ is smooth, u_e·∇ϑ = Ω(e), and ϑ increases by 2π along each γ_q. Let φ be the polar angle about p_*, oriented like ϑ (clockwise). On Q∖{p_*}
the function ϑ−φ has a smooth real valued branch b, because both angles increase by 2π along each γ_q. Let ζ ∈ C_c^∞((1/16,15/16)), ζ = 1 on [1/8,7/8], and define the closed 1-form

    β := dφ + d(ζ(e)b)   on Q̄∖{p_*}.

Then β = dϑ on A₁ := {x ∈ Q: 1/8 ≤ e(x) ≤ 7/8}, and |β(x)| ≤ C/|x−p_*|.                                 (4.1)

**Lemma 4.** Let G_A := {α ∈ Q: α₁ < π/2−η, 5/8 < e(α) < 3/4}, G_B := {α ∈ Q: α₁ < π/2−η, 1/4 < e(α) < 3/8}. If ε₁ + η₁ ≤ c, then there are points A ∈ G_A, B ∈ G_B with

    ∫_0^T β(U)(X(A,s),s)ds − ∫_0^T β(U)(X(B,s),s)ds ≥ 2ω₀T.

*Proof.* Let α ∈ G := G_A ∪ G_B, s ∈ [0,T], x := X(α,s). Then g(α) = e(α), and by (2.1) |e(x) − e(α)| ≤ |Θ(x,s)−g(α)| + |D(x,s)| ≤ ε₁ + |D(x,s)|. Assume ε₁ ≤ 1/32.
If |D(x,s)| ≤ 1/32, then e(x) ∈ [3/16,13/16], so x ∈ A₁, β(U)(x) = dϑ(u_e+V) = Ω(e(x)) + dϑ(V), and |β(U)(x,s) − Ω(e(α))| ≤ C(ε₁+|D(x,s)|+|V(x,s)|).
If |D(x,s)| > 1/32, i.e. x ∈ E_s := {|D(·,s)| > 1/32}, we use |β(U)(x,s)−Ω(e(α))| ≤ C|U(x,s)|/|x−p_*| + C. Note |E_s| ≤ 2^{10}‖D(s)‖_2² ≤ Cη₁². The map X(·,s) preserves the area and maps G into Q. With Hölder's inequality (1/6+2/3+1/6 = 1) and (3.1)

    ∫_G |β(U)(X(α,s),s) − Ω(e(α))| dα ≤ C(ε₁ + ‖D‖_2 + ‖V‖_2) + C|E_s| + C‖U‖_6 ‖|x−p_*|^{−1}‖_{L^{3/2}(Q)} |E_s|^{1/6} ≤ C(ε₁ + η₁^{1/3}).

So J(α) := T^{−1}∫_0^Tβ(U)(X(α,s),s)ds − Ω(e(α)) satisfies ∫_G|J| ≤ C(ε₁+η₁^{1/3}). The areas of G_A and G_B are at least μ₀ > 0 for all η ≤ 1/4. If C(ε₁+η₁^{1/3}) < ω₀μ₀, then |J| ≤ ω₀ at some point A ∈ G_A and at some point B ∈ G_B.
Since Ω(e(A)) − Ω(e(B)) ≥ Ω(5/8)−Ω(3/8) = 4ω₀, the claim follows. (The integrals are finite because X(A,s), X(B,s) ≠ p_*.) ∎

## 5. Winding

Let A, B be as in Lemma 4. Let Γ_0 be the following curve from A to B: from A along γ_{e(A)} to the line x₂ = π/2, then along this line to the left until the level e(B), then along γ_{e(B)} to B. On γ_q ∩ {x₁ < π/2} we have sin x₁ = q/sin x₂, so x₁ decreases when x₂ moves to π/2. Hence Γ_0 stays in

    {x ∈ Q: x₁ < π/2−η, 1/4 < e(x) < 3/4},      and g = e > 1/4 on Γ_0,   Γ_0 ∩ c_0 = ∅,   |∫_{Γ_0}β| ≤ C.

Let Γ_T := X(Γ_0,T), c_T := X(c_0,T). By (2.1), (1.1) and because X(·,T) is bijective,

    Θ(·,T) ≥ 1/4 − ε₁ on Γ_T,     |Θ(·,T)| ≤ ε₁ on c_T,     Γ_T ∩ c_T = ∅,     p_* ∈ c_T, c_T is connected and meets ∂Q.          (5.1)

**Γ_T is long.** The map (σ,s) ↦ X(Γ_0(σ),s) takes values in Q∖{p_*}, and β is closed. By Stokes' theorem

    ∫_{Γ_T}β = ∫_{Γ_0}β + ∫_0^Tβ(U)(X(B,s),s)ds − ∫_0^Tβ(U)(X(A,s),s)ds ≤ C − 2ω₀T.

Since ζ(e)b is bounded, the total change of the polar angle φ along Γ_T is at least 2ω₀T − C in absolute value.

**Two close points.** Let φ̃ be a continuous branch of the polar angle along Γ_T, and let R be a ray from p_*, with polar angle φ₀. By the intermediate value theorem there are at least N ≥ (2ω₀T−C)/(2π) − 1 integers j for which there is a point z_j ∈ Γ_T ∩ R at which φ̃ = φ₀+2πj.

*Claim: for i ≠ j the closed segment [z_i,z_j] ⊂ R contains a point of c_T.* Otherwise the closed curve that consists of the part of Γ_T between z_i and z_j and of the segment [z_j,z_i] does not meet c_T. Its winding number about p_* is ±(j−i) ≠ 0, because φ is constant on the segment.
Its winding number about a point y₀ ∈ c_T ∩ ∂Q is 0, because the curve lies in the convex set Q̄ and y₀ can be moved to infinity outside Q̄. But the winding number is constant on the connected set c_T, which contains p_* and y₀. Contradiction. (In particular z_i ≠ z_j.)

The N points z_j lie on the segment R ∩ Q̄, whose length is at most π/√2. So two of them have distance at most π/(√2(N−1)), and between them there is a point y ∈ c_T. Together with (5.1): there are z ∈ Γ_T, y ∈ c_T with

    |z−y| ≤ π/(√2(N−1)),     Θ(z,T) − Θ(y,T) ≥ 1/4 − 2ε₁,      ‖∇Θ(T)‖_∞ ≥ (1/4−2ε₁)·√2(N−1)/π.        (5.2)

## 6. Conclusion for the torus

Put c₄ := √2ω₀/(16π²), T := (M/log M)^{1/2}, K := c₂T. Then κTK log M = c₂, so ε₁ = 16c₂ and κTK ≤ 2c₂. First fix η ∈ (0,1/4] and then c₂ ∈ (0,c₄/2] so small that ε₁ = 16c₂ and η₁ = C(√η+2c₂) satisfy the smallness conditions in Lemmas 3 and 4, and ε₁ ≤ 1/16. Both are absolute constants.
Let M ≥ M_0, so that Lemma 2 applies, 1 ≤ K ≤ M, and N−1 ≥ (2ω₀T−C)/(2π)−2 ≥ ω₀T/(2π).

If (H) were true, then (5.2) would give ‖∇Θ(T)‖_∞ ≥ (1/8)(√2/π)(ω₀T/(2π)) = c₄T > c₂T = K, a contradiction to (H). So

    sup_{0≤t≤T} ‖∇Θ(t)‖_∞ > c₂ (M/log M)^{1/2}.                                                          (6.1)

Since ‖∇g‖_∞ ≤ C/η is an absolute constant and θ₀ := Mg satisfies ‖θ₀‖_∞ ≤ M, we get G_𝕋(M) ≥ c(M/log M)^{1/2}. **The claim for 𝕋² is proved.** ∎

## 7. The plane

What is used for θ₀ ∈ C_c^∞(ℝ²): the global solution (Choi) is smooth, bounded together with all its derivatives on [0,t₀]×ℝ² for every t₀ (it is in C([0,t₀];H^s) for all s), and |Θ| ≤ ‖Θ(0)‖_∞.

**Proposition 5.** Let g ∈ C^∞(𝕋²), |g| ≤ 1, ∫g = 0, 0 < κ ≤ 1, let Θ be the periodic solution of (0.1), t₀ > 0. Let χ₁ ∈ C_c^∞(ℝ²), 0 ≤ χ₁ ≤ 1, χ₁ = 1 for |x| ≤ 1, and g_R(x) := χ₁(x/R)g(x). Let Θ^R be the solution of (0.1) on ℝ² with the datum g_R. Then

    ‖∇Θ(t₀)‖_∞ ≤ liminf_{R→∞} ‖∇Θ^R(t₀)‖_∞.

Since |g_R| ≤ 1 and ‖∇g_R‖_∞ ≤ ‖∇g‖_∞ + C/R, the Proposition, applied to the g of Section 1 and to a time t₀ with ‖∇Θ(t₀)‖_∞ > c₂(M/log M)^{1/2}, gives data θ₀ = Mg_R ∈ C_c^∞(ℝ²) ⊂ 𝒮(ℝ²) and hence **G_ℝ(M) ≥ c(M/log M)^{1/2}**.

*Difficulty.* The periodic solution does not decay, and the velocity is a singular integral with a kernel of size |z|^{−2}. The remedy is to normalise the velocity by a function of t alone (a Galilean shift, which does not change ‖∇Θ‖_∞) and to compare in a weighted L² space.

**7.1. The normalised velocity.** Let 𝒦(z) := (z₂,−z₁)/(2π|z|³), the kernel of ∇^⊥Λ^{−1}. For f ∈ C¹(ℝ²) with f, ∇f bounded let

    𝒯f(x) := p.v.∫ [𝒦(x−y) − 1_{|y|>1}𝒦(−y)] f(y) dy.

For |y| ≥ 2|x|+2 the bracket is at most C|x||y|^{−3}. So 𝒯f is well defined, and |𝒯f(x)| ≤ C(‖f‖_∞ log(2+|x|) + ‖∇f‖_∞).

(a) *If f is also in L², then 𝒯f = ∇^⊥Λ^{−1}f − b[f], b[f] := ∫_{|y|>1}𝒦(−y)f(y)dy.* Clear, since 1_{|y|>1}𝒦 ∈ L².

(b) *If f is smooth, periodic and has mean zero, then 𝒯f = ∇^⊥Λ^{−1}f − b[f] with ∇^⊥Λ^{−1}f defined by the Fourier series and b[f] := lim_{r→∞}∫_{1<|y|<r}𝒦(−y)f(y)dy.* For f = e^{ik·y}, k ≠ 0, the integrals ∫_{δ<|z|<r}𝒦(z)e^{−ik·z}dz are bounded uniformly in δ, r, k and tend to
the symbol ik^⊥/|k| of ∇^⊥Λ^{−1}, and replacing {|x−y| < r} by {|y| < r} changes the integral by at most C|x|r·r^{−2} → 0. Then sum the rapidly convergent Fourier series.

(c) *Let ρ(x) := (1+|x|²)^{−5/4}. Then ‖𝒯f‖_{L²(ρ)} ≤ C‖f‖_{L²(ρ)}.* Let S₀ := {|x|<2}, S_j := {2^j ≤ |x| < 2^{j+1}} for j ≥ 1, f_i := f1_{S_i}, F_i := ‖f_i‖_2, G_i := 2^{−5i/4}F_i, so ‖f‖²_{L²(ρ)} ≈ ΣG_i². We estimate 2^{−5j/4}‖𝒯f_i‖_{L²(S_j)}.
 - i ≥ j+2: |𝒯f_i| ≤ C2^j2^{−3i}∫|f_i| ≤ C2^{j−2i}F_i on S_j; this gives C2^{−5j/4}·2^j·2^{j−2i}·2^{5i/4}G_i = C2^{−3(i−j)/4}G_i.
 - |i−j| ≤ 1: ‖∇^⊥Λ^{−1}f_i‖_2 ≤ F_i, |b[f_i]| ≤ C2^{−2i}∫|f_i| ≤ C2^{−i}F_i; this gives CG_i.
 - i ≤ j−2: |∇^⊥Λ^{−1}f_i| ≤ C2^{−2j}2^iF_i on S_j, and |b[f_i]| ≤ C2^{−i}F_i; this gives C(2^{−9(j−i)/4} + 2^{−(j−i)/4})G_i.

 So the total is at most CΣ_i2^{−|i−j|/4}G_i, and Young's inequality in ℓ² proves (c).

**7.2. The shift.** Let Y_R, Y be the solutions of the ordinary differential equations Y_R' = b[Θ^R(·+Y_R,t)], Y' = b[Θ(·+Y,t)], Y_R(0) = Y(0) = 0. The right sides are bounded and Lipschitz in Y_R, Y (for Θ^R because Θ^R, ∇Θ^R ∈ L^∞_tL²; for Θ because of the Fourier series in (b)), so the solutions exist on [0,t₀]. Put

    Θ̃^R(x,t) := Θ^R(x+Y_R(t),t),     Θ̃(x,t) := Θ(x+Y(t),t).

By (a), (b), 𝒯Θ̃ = U(·+Y) − Y', and the same for Θ̃^R. So both functions solve ∂_tΘ̃ + 𝒯Θ̃·∇Θ̃ + κΛΘ̃ = 0. The difference w := Θ̃^R − Θ̃ satisfies |w| ≤ 2, w(0) = g_R − g and

    w_t + 𝒯Θ̃^R·∇w + 𝒯w·∇Θ̃ + κΛw = 0.                                                                   (7.1)

**7.3. The weighted estimate.** Let I(t) := ∫ρw²dx. Everything in (7.1) is O(log(2+|x|)), so we may differentiate under the integral. div 𝒯f = 0, |∇ρ| ≤ Cρ, and the boundary terms on {|x| = r} are O(r·r^{−5/2}log r) → 0. Therefore

    −2∫ρw 𝒯Θ̃^R·∇w = ∫w² 𝒯Θ̃·∇ρ + ∫w² 𝒯w·∇ρ ≤ C‖𝒯Θ̃‖_∞ I + C‖w‖_∞∫ρ|w||𝒯w| ≤ C_Θ I,
    −2∫ρw 𝒯w·∇Θ̃ ≤ 2‖∇Θ̃‖_∞‖w‖_{L²(ρ)}‖𝒯w‖_{L²(ρ)} ≤ C_Θ I,

by (c); here C_Θ depends on Θ, t₀ but not on R (𝒯Θ̃ = U(·+Y)−Y' is bounded). For the last term we use the pointwise inequality 2wΛw ≥ Λ(w²) (Córdoba–Córdoba; it holds for bounded smooth functions because 2wΛw−Λ(w²) = (2π)^{−1}∫(w(x)−w(y))²|x−y|^{−3}dy) and Fubini's theorem:

    −2κ∫ρwΛw ≤ −κ∫ρΛ(w²) = −κ∫w²Λρ ≤ CκI.

Indeed |Λρ(x)| ≤ C(1+|x|)^{−3} ≤ Cρ(x): for |x| ≥ 2 the second differences ρ(x+z)+ρ(x−z)−2ρ(x) are O(|z|²|x|^{−9/2}) for |z| < |x|/2, which contributes O(|x|^{−7/2}), and |z| > |x|/2 contributes O(ρ(x)|x|^{−1}) + O(|x|^{−3}‖ρ‖_1); note ρ ∈ L¹(ℝ²).
So I' ≤ C_ΘI with C_Θ independent of R, and

    I(t₀) ≤ e^{C_Θt₀}I(0),      I(0) ≤ ∫_{|x|>R}|x|^{−5/2}dx = CR^{−1/2} → 0      (R → ∞).

**7.4. End of the proof.** Choose R_n → ∞ such that ‖∇Θ^{R_n}(t₀)‖_∞ tends to the lower limit and w = Θ̃^{R_n}(t₀)−Θ̃(t₀) → 0 almost everywhere. For almost all x, y

    |Θ̃(x,t₀)−Θ̃(y,t₀)| = lim_n |Θ̃^{R_n}(x,t₀)−Θ̃^{R_n}(y,t₀)| ≤ liminf_n ‖∇Θ^{R_n}(t₀)‖_∞ |x−y|.

So the Lipschitz constant of Θ(t₀) is at most the lower limit. ∎ **The claim for ℝ² is proved.**

## 8. Remarks and checks

**8.1. What the proof uses.** Global existence, uniqueness and smoothness (Kiselev–Nazarov–Volberg on 𝕋², Choi on ℝ²), the maximum principle and the pointwise inequality of Córdoba–Córdoba, Riesz transforms on L^p, Sobolev and Gagliardo–Nirenberg inequalities on 𝕋². No theorem about mixing, twisting or stability of flow maps is quoted.

**8.2. Why e = sin x₁ sin x₂ and not the shear flow sin x₂.** For sin x₂ the lines x₂ = y and x₂ = π−y carry the same value and move in opposite directions. So L²-stability alone does not prevent that typical particles change from one line to the other, and the displacement of a typical particle is not controlled.
In the square Q the value of e determines the streamline, and the central symmetry fixes the centre p_*, so that the winding about p_* is a homotopy invariant. Both facts are used.

**8.3. Where the logarithm comes from.** Only from ‖ΛΘ‖_∞ ≤ CK log M in Lemma 2; the pointwise control (2.1) is needed on the curves c_0 and Γ_0, which are null sets. On average there is no loss (‖ΛΘ‖_2 = ‖∇Θ‖_2). I did not find a way to remove the logarithm.
The exponent 1/2 comes from the linear growth of the winding together with κTK ≲ 1, K ≈ T. I have no proof of a larger exponent.

**8.4. Special cases.** (a) η → 0, i.e. g = e: then Θ = e^{−√2κt}e and there is no growth; the proof breaks down because c_0 is no longer a zero set. (b) One-dimensional data θ₀ = f(x₂) and radial data solve the linear equation, and ‖∇θ(t)‖_∞ ≤ ‖∇θ₀‖_∞; so the claim is not trivial.
(c) The scaling θ(λx,λt) does not change the quotient, so the growth cannot be produced by scaling. (d) The hypothesis M ≥ M₀ is needed only for the constants.

**8.5. Numerical checks (evidence only).** The formula P(q) = 4√2𝐊(√(1−q²)) agrees with the integrated orbits to 10 digits (q = 0.1, 0.25, 0.5, 0.75, 0.95). A pseudo-spectral solution of (0.1) with the datum of Section 1 (η = 1/2) shows that Φ decreases, and that ‖∇Θ(t)‖_∞ first grows and then decays.
Its maximum, reached at t ≈ 12–14, is about 4.6 for M = 100 (256² points), 15 for M = 200 (384² points) and 25 for M = 400 (512² points), from the initial value 3.7–3.8. (Moderate resolution, small M; this illustrates the mechanism and does not test the exponent.)

## 9. Literature (searched after the proof was on file, from 00:37 PT on 22 December 2026)

No search result came from a copy of this repository.

* **Upper bounds.** Kiselev–Nazarov–Volberg (Invent. Math. 167 (2007)): ‖∇θ‖_∞ ≤ C‖∇θ₀‖_∞ exp exp(C‖θ₀‖_∞), with the remark that the sharpness is not known. Choi (Nonlinearity 36 (2023) 2166–2192, arXiv:2112.06416, Main Theorem 2): ‖∇θ‖_∞ ≤ C_γ‖∇θ₀‖_∞ exp(C_γ‖θ₀‖_∞^{1+γ}) on ℝ² for every γ > 0.
* **Inviscid equation.** Kiselev–Nazarov (Abel Symposium 2010, arXiv:1106.4591): arbitrarily large finite growth of H^s norms, s ≥ 11, near a shear flow. He–Kiselev (Duke Math. J. 170 (2021) 1027–1041): exponential growth of ∇²θ in the odd–odd class, unless the solution blows up in finite time.
  Drivas–Elgindi–Jeong (Invent. Math. 238 (2024) 331–370, arXiv:2305.09582), Theorem 3.10: ‖∇θ(t)‖_{L¹} ≥ ct near sin x₂ (or finite-time blow-up), by L²-stability and winding. **So the inviscid mechanism of Sections 3–5 is known and must be credited to them.**
* **Warning.** The current arXiv version of that paper (v3, 2 December 2026) contains a correction: the general theorems on the stability of twisting (Theorem 1.1 and Theorem 2.5) are *false as published*, with a counterexample; for Theorem 2.2 the authors do not know whether it is true as stated, and they give a replacement. Their application to SQG survives with a new argument. For this they use, in A.3.4, the state sin x sin y in the odd–odd class
  with central symmetry about (π/2,π/2), which is also the choice made here (independently; I saw it only after Sections 1–7 were written). Any proof of Theorem B⁺ that quotes the published Theorem 1.1, 2.2 or 2.5 has to be repaired; the proof above does not quote them.
* **Dissipative equation.** Guo–Luo (arXiv:2512.08816, 2025–26): for every ε there are smooth solutions of the critical equation whose H¹ norm (also H^s, s > 1) grows by a factor ≥ 1/ε; the mechanism is mixing by a radial flow during a time in which the flow map stays controlled. The theorems contain no rate in terms of ‖θ₀‖_∞ and no statement on ‖∇θ‖_∞.
* **Verdict.** I found no lower bound for G(M) of the form M^a, a > 0. As far as I can tell Theorem B⁺ is new; the new part compared with Drivas–Elgindi–Jeong is the quantitative treatment of the dissipation (Lemmas 1 and 2, estimate (2.1)) and the passage to the plane.
