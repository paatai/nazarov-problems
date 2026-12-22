Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): lower bound for the growth of the gradient, critical SQG

Read: `blind_statements_B.md` and the common rules. No other file of the project was opened. No literature search was made before the proof was written down.

| Claim | Verdict | Where |
|---|---|---|
| G_𝕋(M) ≥ c (M/log M)^{1/2} | **VALID**, complete proof | Sections 1–6 |
| G_ℝ(M) ≥ c (M/log M)^{1/2} | **VALID**, complete proof (from the torus example; in fact G_ℝ ≥ the torus ratio of every smooth mean-zero datum) | Section 7 |

The datum on the torus is M times one fixed function: θ₀ = M f(x₁) sin x₂. The large gradient occurs at a time t ≤ (M log M)^{-1/2}.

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
for periodic F with mean zero; the Sobolev inequality ‖h‖_{8/3} ≤ C‖Λ^{1/4}h‖_2 for periodic h with mean zero.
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
