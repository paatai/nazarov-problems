Curated by Paata Ivanisvili

# Blind reconstruction B — lower bounds for the variance of the number of nodal components (random spherical harmonics, random plane wave)

Level 1 (statements only). Written in the night of 21–22 December 2026, Pacific time.

## 0. Reading record and verdicts

| time (PT) | file |
|---|---|
| 23:40, 21 Dec | rules file for blind reconstructions (outside the repository) |
| 23:40, 21 Dec | `targets/nodal-variance-lower/blind_statements_B.md` |
| 23:42, 21 Dec | `targets/nodal-variance-lower/blind_statements_C.md` (second task) |

No other file of the target folder and no other file about nodal counts was opened. The literature search (Section 8) was made after the first complete version of this report and of report C had been saved (01:15 PT, 22 December).

| Claim | Verdict | What is proved here |
|---|---|---|
| Theorem B: Var N(f_n) ≥ c n/log n | **VALID** | complete proof, exactly this power |
| Theorem B′: Var N(R;F) ≥ c R/log R | **VALID** | complete proof, exactly this power |

**Route.** f = h + αg with independent h, g and α = ε/(n log n). Given h, the number N(h+αg) depends only on the signs of h+αg at the saddles p of h with |h(p)| ≤ Cα(log n)^{1/2}. A positive proportion of the saddles with |h(p)| ≤ α carries a small nodal loop, and the sign at such a saddle changes N by exactly ±1, whatever the other signs are. The remaining problem is that the Gaussian values g(p) are dependent. It is solved by a lemma on Gaussian vectors that uses only the sum of the squares of the correlations and the second and third Hermite coefficients of indicator functions. The sum of the squares is estimated with the two-point function of the low saddles. The logarithm is the square of the factor (log n)^{1/2} in the height of the saddles that have to be controlled.

## 1. Conventions

**Sphere.** κ = (n(n+1))^{1/2}, 𝕏 is the sphere of radius κ in ℝ³ with geodesic distance d, f(x) = f_n(x/κ) for x ∈ 𝕏. Then Δf = −f on 𝕏 and 𝔼f(x)f(y) = K(x,y) = P_n(cos(d(x,y)/κ)). We have f(−x) = (−1)ⁿf(x). Put d_±(x,y) = min(d(x,y), d(x,−y)).

**Plane.** κ = R, 𝕏 = ℝ², f = F, K(x,y) = J₀(|x−y|), d_± = d = Euclidean distance.

D(x,r) is the open disc, ∇²u the covariant Hessian, ‖∇²u‖ its operator norm. Its trace is Δu. |u|_{C³(Ω)} is the supremum over Ω of |u|, |∇u|, |∇²u|, |∇³u|. exp_p are normal coordinates at p (a translation in the plane). On discs of radius 20 the metric of 𝕏 in normal coordinates and all its derivatives differ from the Euclidean ones by O(κ^{-2}). C ≥ 1 and c > 0 are absolute constants that may change; κ is always assumed to be large. |Ω| is the area.

**Parameters.** L = log κ, Λ = A₁L^{1/2}, α = ε/(κL), w = 2αΛ, η = κ^{-3/10}, M = ακ² = εκ/L. A₁ is a large absolute constant (Section 4), ε ∈ (0,1) is an absolute constant that is chosen at the end.

**Decomposition.** Let f₁, g be independent copies of f and h = (1−α²)^{1/2}f₁. Then h+αg has the law of f, so
(1.1) Var N(f) ≥ 𝔼 Var(N(h+αg) | f₁).

𝓔 denotes the linear span of the functions cos(k·x), sin(k·x) on ℝ², k ∈ ℝ², |k| = 1. All its elements satisfy Δu = −u.

## 2. Deterministic part

**Lemma 1 (saddles).** Let Q(y) = ½(y₁²−y₂²). There is an absolute δ₀ > 0 such that the following holds if H = Q+e on the closed unit disc D̄₁ and ‖e‖_{C²(D̄₁)} ≤ δ₀.
(a) H has exactly one critical point y\* in D̄₁. It is a nondegenerate saddle and |y\*| ≤ 2δ₀.
(b) H has exactly four zeros on the circle |y| = 1, one in each arc {|φ−(2k+1)π/4| < 1/4}, k = 0,…,3, and ∂_φH ≠ 0 there.
(c) If H(y\*) ≠ 0, then the zero set of H in D̄₁ consists of two disjoint arcs that join the four zeros in pairs. If H(y\*) > 0, then each arc joins two consecutive zeros between which H < 0 on the circle; if H(y\*) < 0, two consecutive zeros between which H > 0.

*Proof.* (a) ∇H(y) = (y₁,−y₂)+∇e(y), and ∇e is a contraction with small constant; so ∇H is injective and has one zero, which satisfies |y\*| ≤ 2δ₀; ∇²H is close to diag(1,−1). (b) On the circle H = ½cos2φ+e and ∂_φH = −sin2φ+O(δ₀). (c) Let H(y\*) > 0. By (a) and (b) the zero set is a compact one-dimensional manifold with the four points as boundary. It contains no closed curve, since inside such a curve H would have an extremum, but the only critical point is a saddle. So there are two arcs. The equation ∂₂H = −y₂+∂₂e = 0 defines a graph y₂ = ζ(y₁), |ζ|+|ζ'| ≤ Cδ₀, through y\*. The derivative of H(y₁,ζ(y₁)) is ∂₁H(y₁,ζ(y₁)) = y₁+∂₁e, which is strictly increasing in y₁ and vanishes only at y\*. So H ≥ H(y\*) > 0 on the graph. The graph joins the part of the circle near φ = 0 to the part near φ = π. So the arcs do not cross it, and the zeros near π/4, 3π/4 are joined, and those near 5π/4, 7π/4. The case H(y\*) < 0 is the same with the roles of y₁, y₂ exchanged. ∎

**Hypotheses on h and g.** In the plane let U₀ = D̄(0,R), U₁ = D(0,R+3). On the sphere U₀ = U₁ = 𝕏. Both h and g are smooth and satisfy Δu = −u.
(H1) |h|_{C³(U₁)} ≤ Λ. (G1) |g|_{C³(U₁)} ≤ Λ.
(H2) There is no x ∈ U₁ with |h(x)| ≤ η³, |∇h(x)| ≤ η², ‖∇²h(x)‖ ≤ η.
In the plane also: (H3) there is no x with |x| = R, |h(x)| ≤ αΛ, |∂_τh(x)| ≤ αΛ (∂_τ the tangential derivative); (H4) h has no critical point p with R−1 ≤ |p| ≤ R+1, |h(p)| ≤ w.

Let W be the set of the critical points p ∈ U₀ of h with |h(p)| ≤ w. For p ∈ W let λ_p = ‖∇²h(p)‖, s_p = c₁λ_p/Λ (c₁ a small absolute constant), S_p = ∂D(p,s_p), and 𝓡 = U₀ ∖ ⋃_{p∈W}D(p,s_p).

**Lemma 2 (structure).** Assume (H1), (H2), (G1), and in the plane (H3), (H4), and κ ≥ κ₀(ε).
(i) Every p ∈ W is a nondegenerate saddle, λ_p > η, the closed discs D̄(p,s_p) are disjoint (and contained in D(0,R) in the plane), and h has exactly four zeros on S_p. They divide S_p into four open arcs on which h has alternating signs.
(ii) f = h+αg has exactly one critical point p' in D(p,s_p), and |f(p')−h(p)−αg(p)| ≤ 6α²Λ²/λ_p.
(iii) For σ ∈ {1,−1}^W let 𝒩_h(σ) be the number of closed curves that arise from the set Z(h)∩𝓡 if for every p ∈ W the four zeros on S_p are joined in pairs inside D(p,s_p): any two consecutive zeros between which h has the sign −σ_p are joined. If σ_p := sign f(p') ≠ 0 for all p ∈ W, then N(f) = 𝒩_h(σ). Here N(f) is the number of components of {f = 0} (sphere), or of those contained in the open disc D(0,R) (plane).
(iv) If σ and σ' differ at m points, then |𝒩_h(σ)−𝒩_h(σ')| ≤ m.

*Proof.* Let h_t = h+tαg, 0 ≤ t ≤ 1. *Step 1.* Let p ∈ W. As |h(p)| ≤ w ≤ η³ and ∇h(p) = 0, (H2) gives λ_p > η. The sum of the eigenvalues of ∇²h(p) is −h(p), so they are λ, −λ' with |λ−λ'| ≤ w and λ, λ' > 0. Take normal coordinates at p along the eigenvectors and put H(y) = h_t(exp_p(sy))/(λ_ps²). For s = s_p the C²(D̄₁)-distance of H to Q is at most
C(w+αΛ)/(λ_ps_p²) + Cw/λ_p + CΛs_p/λ_p ≤ C αΛ³/(c₁²η³) + Cw/η + Cc₁.
The first two terms tend to 0 as κ → ∞, because αη^{-3} = εκ^{-1/10}/L. So for small c₁ and large κ Lemma 1 applies for all t. For t = 0 it also applies with s = 10s_p. So p is the only critical point of h in D(p,10s_p), and the discs D̄(p,s_p) are disjoint. In the plane s_p ≤ c₁ < 1, and (H4) gives D̄(p,s_p) ⊂ D(0,R). This proves (i).
*Step 2.* The critical point p' of f = h₁ in D(p,s_p) exists and is unique by Lemma 1(a). On this disc ∇²h differs from ∇²h(p) by at most Cc₁λ_p. So αΛ ≥ |∇h(p')| ≥ ½λ_pd(p,p'), hence d(p,p') ≤ 2αΛ/λ_p, |h(p')−h(p)| ≤ λ_pd(p,p')² ≤ 4α²Λ²/λ_p and α|g(p')−g(p)| ≤ 2α²Λ²/λ_p. This is (ii).
*Step 3. If x ∈ U₀, h_t(x) = 0 and ∇h_t(x) = 0, then x ∈ D(p,s_p) for some p ∈ W.* We have |h(x)|, |∇h(x)| ≤ αΛ. By (H2) λ := ‖∇²h(x)‖ > η. The sum of the eigenvalues of ∇²h(x) is −h(x), so both have modulus at least λ/2. Since Λ·αΛ/λ² ≤ αΛ²η^{-2} → 0, the contraction principle gives a critical point p of h with d(x,p) ≤ 4αΛ/λ, and |h(p)| ≤ αΛ(1+C αΛ²η^{-2}) ≤ w. Moreover λ_p ≥ λ/2 and d(x,p) ≤ 8αΛ/λ_p < s_p. In the plane |p| ≤ R+1, so p ∈ D(0,R) by (H4). Hence p ∈ W.
*Step 4.* By Step 3, 0 is a regular value of h_t on 𝓡 for every t. By Lemma 1(b), h_t has four zeros on S_p, in fixed arcs of S_p, and the tangential derivative does not vanish there. By (H3), if |x| = R and h_t(x) = 0, then ∂_τh_t(x) ≠ 0. So {(x,t) : x ∈ 𝓡, h_t(x) = 0} is a compact manifold with boundary over [0,1], and its projection to [0,1] is a submersion, also on the boundary part. By Ehresmann's theorem it is a product. So the arcs and closed curves of Z(h_t)∩𝓡 depend continuously on t, and the way in which the arcs join the points on the circles S_p (and on ∂D(0,R)) does not change. Inside D(p,s_p) the zero set of f = h₁ is described by Lemma 1(c). This proves (iii). In the plane the components of {f = 0} that are contained in D(0,R) are exactly the closed curves.
(iv) It suffices to change σ at one point p. This replaces two arcs in D(p,s_p) by two other arcs with the same four endpoints. The closed curves that contain none of these arcs do not change. If the two arcs lie on two different closed curves, these are replaced by one closed curve; if they lie on one closed curve, it is replaced by one or two; if at most one of them lies on a closed curve and the other one on an arc that ends on ∂D(0,R), at most one closed curve disappears; if both lie on such arcs, at most one closed curve arises. ∎

**Special saddles.** A point p ∈ W is *special* if some arc of Z(h)∩𝓡 joins two consecutive ones of the four zeros on the same circle S_p. Let τ_p be the sign for which these two zeros are joined inside D(p,s_p) by the rule in Lemma 2(iii).

**Lemma 3.** Let J ⊂ W consist of special points. There is a function 𝒩' of (σ_p)_{p∈W∖J}, which depends on h and J, such that 𝒩_h(σ) = 𝒩'(σ|_{W∖J}) + Σ_{p∈J} 1{σ_p = τ_p}.

*Proof.* Let p ∈ J, let e₁,…,e₄ be the zeros in cyclic order and let the arc a join e₁ and e₂. If σ_p = τ_p, then e₁, e₂ and e₃, e₄ are joined in D(p,s_p); so a is closed to one closed curve, and e₃, e₄ are joined to each other. If σ_p = −τ_p, then e₂, e₃ and e₄, e₁ are joined; so e₃ and e₄ are joined to each other by a path through a. In both cases the rest of the configuration is the same as if a and the points e₁, e₂ were removed and e₃, e₄ were joined directly. So the number of closed curves is 1{σ_p = τ_p} plus a number that does not depend on σ_p. Now remove p and repeat this for the next point of J; its arc has not been changed. ∎

**Lemma 4 (independence of jets).** Let x₁,…,x_m ∈ ℝ² be distinct. The 3m linear functionals u(x_i), ∂₁u(x_i), ∂₂u(x_i) on 𝓔 are linearly independent. Consequently the Gaussian vector (F(x_i), ∇F(x_i))_{i≤m} is nondegenerate for the random plane wave F.

*Proof.* Let Σ_i(c_i+b_i·∇)u(x_i) = 0 for all u ∈ 𝓔. Then Σ_i(c_i+i b_i·k)e^{ik·x_i} = 0 for all unit vectors k = (cosφ, sinφ). The left side is an entire function of φ, so it vanishes for φ = φ₀+is, s > 0. There |e^{ik·x}| = exp(sinh(s) x·ν) with ν = (sinφ₀, −cosφ₀), and c_i+i b_i·k has modulus at least ce^s if b_i ≠ 0 and s is large. Choose φ₀ such that the numbers x_i·ν are different. As s → ∞ the term with the largest x_i·ν among those with (c_i,b_i) ≠ 0 dominates all others, a contradiction. The second statement follows, because the variance of Σ(c_i+b_i·∇)F(x_i) is the mean of |Σ_i(c_i+i b_i·k)e^{ik·x_i}|² over the unit circle. ∎

**Lemma 5 (loop model).** There are u\* ∈ 𝓔 with u\*(0) = 0, ∇u\*(0) = 0, |det ∇²u\*(0)| ≥ 3/4 and δ_\* ∈ (0,1/10) with the following property. Let h ∈ C²(D̄₁₀), D̄₁₀ = {|z| ≤ 10}, ‖h−u\*‖_{C²(D̄₁₀)} ≤ δ_\* and ∇h(0) = 0. Then
(i) |h(z)| > δ_\* for every critical point z ≠ 0 of h with |z| ≤ 9;
(ii) if 0 < s ≤ δ_\* and |h(0)| ≤ δ_\*s², then h has exactly four zeros on the circle |z| = s, and there is an arc in {h = 0}∩{s ≤ |z| ≤ 8} that joins two consecutive ones of them and meets the circle |z| = s only in its endpoints.

*Proof.* Let u₀(z) = cos z₂ − cos z₁ = 2 sin((z₁+z₂)/2) sin((z₁−z₂)/2) ∈ 𝓔. Its critical points are π(a,b), a,b ∈ ℤ, with the values (−1)^b−(−1)^a. Let 𝒞 be the set of the critical points c ∈ D̄₁₀ with value 0 (a ≡ b mod 2); there ∇²u₀(c) = (−1)^a diag(1,−1). By Lemma 4 there is v ∈ 𝓔 with v(0) = 0, ∇v(0) = 0 and v(c) = −1 for c ∈ 𝒞∖{0}. Let u\* = u₀+s₀v. We choose first a small d₀ < 1/10, then a small s₀ > 0, then a small δ_\*.
For small d₀ the functions ±u₀(c+d₀y)/d₀² are δ₀/2-close to Q in C²(D̄₁) for c ∈ 𝒞. So for small s₀, δ_\* Lemma 1 applies to ±h(c+d₀y)/d₀². The unique critical point c' of h in D(c,d₀) satisfies |c'−c| ≤ C(s₀+δ_\*), and for c ≠ 0 we get h(c') = −s₀+O(s₀²+δ_\*) ∈ [−2s₀,−s₀/2]. For c = 0 it is the point 0. On D̄₉ ∖ ⋃_{c∈𝒞}D(c,d₀) we have |u₀|+|∇u₀| ≥ c(d₀) > 0, so |h|+|∇h| ≥ c(d₀)/2. This proves (i).
Let 𝒮 = {0 < z₁+z₂ < 2π, 0 < z₁−z₂ < 2π}. This is a square with the corners 0, (π,π), (2π,0), (π,−π), u₀ > 0 in 𝒮 and u₀ = 0 on ∂𝒮. Outside the discs D(c,d₀) the zero set of h near each side of 𝒮 is one arc that is C¹-close to this side (implicit function theorem). At the three corners c ≠ 0 the critical value h(c') is negative. By Lemma 1(c) an arc of {h = 0} in D̄(c,d₀) joins the two zeros on ∂D(c,d₀) near the two sides of 𝒮 at c. Together these arcs form an arc of {h = 0} in {d₀ ≤ |z| ≤ 8} that joins the two consecutive zeros on |z| = d₀ near the two sides of 𝒮 at 0.
For s ≤ r ≤ d₀ the function r^{-2}h(ry) differs from Q in C²(D̄₁) by at most |h(0)|/r²+C(d₀²+s₀+δ_\*) ≤ δ₀. By Lemma 1(b) h has exactly four zeros on |z| = r, one in each of four fixed sectors, and {h = 0} is transversal to the circle there. So {h = 0}∩{s ≤ |z| ≤ d₀} consists of four arcs that join the circles |z| = s and |z| = d₀. We add two of them to the arc above. ∎

For p ∈ 𝕏 let 𝓜_p be the event that ‖h∘exp_p∘O−u\*‖_{C²(D̄₁₀)} < δ_\* for some O ∈ O(2).

**Corollary.** Under the hypotheses of Lemma 2, every p ∈ W with |h(p)| ≤ α and 𝓜_p (and |p| ≤ R−10 in the plane) is special, if κ ≥ κ₀(ε).

*Proof.* On 𝓜_p we have λ_p ≥ 1/2, so s_p ≥ cL^{-1/2} and |h(p)| ≤ α ≤ δ_\*s_p²; also s_p ≤ δ_\*. Lemma 5(ii) with s = s_p gives an arc of {h = 0} in D̄(p,8) that joins two consecutive zeros on S_p. It does not meet D(q,s_q) for q ∈ W∖{p}: otherwise d(p,q) < 9, |h(q)| ≤ w ≤ δ_\*, which contradicts Lemma 5(i). ∎

## 3. A lemma on Gaussian vectors

H_q are the monic Hermite polynomials, ϕ(t) = (2π)^{-1/2}e^{-t²/2}.

**Lemma 6.** There are absolute constants ε₃ ∈ (0,1) and c₅ > 0 with the following property. Let v_i, i ∈ J ⊔ I₀ ⊔ B, be finitely many unit vectors in ℝ^D, ξ a standard Gaussian vector in ℝ^D, X_i = ⟨ξ,v_i⟩, G_{ij} = ⟨v_i,v_j⟩, and
Σ\* = Σ_{i≠j; i,j∈J∪I₀} G_{ij}².
Let φ_i(t) = 1{t > θ_i} or φ_i(t) = 1{t < θ_i} with |θ_i| ≤ 1 for i ∈ J, and let Ψ be a measurable function of (X_i)_{i∈I₀∪B} with 𝔼Ψ² < ∞. If |B|+Σ\* ≤ ε₃|J|, then
Var(Σ_{i∈J}φ_i(X_i)+Ψ) ≥ c₅|J|.

*Proof.* *Step 1 (projections).* Let E = span(v_i : i ∈ I₀∪B) and T = Σ_{i∈J}|P_Ev_i|². Let V₀ be the matrix with the columns v_i, i ∈ I₀. The nonzero eigenvalues of V₀V₀ᵀ are those of G_{I₀I₀} = V₀ᵀV₀. Let E_g and E_b be the spans of the eigenvectors of V₀V₀ᵀ with eigenvalues in [½,∞) and in (0,½). Since Σ_k(μ_k−1)² = ‖G_{I₀I₀}−I‖²_{HS} ≤ Σ\* for the eigenvalues μ_k of G_{I₀I₀}, we have dim E_b ≤ 4Σ\*. Let F be the orthogonal complement of E_g in E = E_g+E_b+span(v_i : i ∈ B). Then dim F ≤ 4Σ\*+|B|. As P_{E_g} ≤ 2V₀V₀ᵀ,
Σ_{i∈J}|P_{E_g}v_i|² ≤ 2Σ_{i∈J}Σ_{j∈I₀}G_{ij}² ≤ Σ\*.
Let V_J be the matrix with the columns v_i, i ∈ J. Then
Σ_{i∈J}|P_Fv_i|² = tr(P_FV_JV_Jᵀ) ≤ ‖P_F‖_{HS}‖V_JV_Jᵀ‖_{HS} = (dim F)^{1/2}‖G_{JJ}‖_{HS} ≤ (4Σ\*+|B|)^{1/2}(|J|+Σ\*)^{1/2}.
Hence T ≤ (ε₃+(4ε₃)^{1/2}(1+ε₃)^{1/2})|J| ≤ 4ε₃^{1/2}|J|.
*Step 2.* Let w_i = v_i−P_Ev_i and K_{ij} = ⟨w_i,w_j⟩ for i,j ∈ J. Then K_{ii} = 1−|P_Ev_i|² ∈ [0,1], and 0 ≤ K ≤ G_{JJ} as matrices, so ‖K‖_{HS} ≤ ‖G_{JJ}‖_{HS}. Therefore
Σ_{i≠j}K_{ij}² ≤ |J|+Σ\*−Σ_iK_{ii}² ≤ Σ\*+2T.
*Step 3 (reduction).* Let S = Σ_{i∈J}φ_i(X_i) and Y = P_{E^⊥}ξ. The variable Ψ is a function of P_Eξ, and Y is independent of P_Eξ. So
Var(S+Ψ) ≥ 𝔼Var(S+Ψ | P_Eξ) = 𝔼Var(S | P_Eξ) = ‖S−𝔼[S|P_Eξ]‖² ≥ Var(𝔼[S|Y]).
For the last inequality note that Z = 𝔼[S|Y]−𝔼S is orthogonal to all functions of P_Eξ, so ⟨S−𝔼[S|P_Eξ],Z⟩ = ⟨S,Z⟩ = ‖Z‖².
*Step 4 (Hermite expansion).* Let φ_i = Σ_qc_i^{(q)}H_q in L²(ϕ), c_i^{(q)} = 𝔼φ_i(ζ)H_q(ζ)/q!, ζ ~ N(0,1). Since X_i = ⟨P_Eξ,v_i⟩+⟨Y,w_i⟩, we have 𝔼[H_q(X_i)|Y] = |w_i|^qH_q(⟨Y,w_i⟩/|w_i|) for q ≥ 1 (0 if w_i = 0), and the covariance of two such variables is q!⟨w_i,w_j⟩^q. So
Var(𝔼[S|Y]) = Σ_{q≥1}q!Σ_{i,j∈J}c_i^{(q)}c_j^{(q)}K_{ij}^q,
and every term of the sum over q is nonnegative. We keep q = 2 and q = 3. As H_qϕ = −(H_{q−1}ϕ)', we have c_i^{(q)} = ±H_{q−1}(θ_i)ϕ(θ_i)/q!. Also q!|c_i^{(q)}c_j^{(q)}| ≤ 1 and |K_{ij}|³ ≤ K_{ij}². So
Var(𝔼[S|Y]) ≥ Σ_{i∈J}(½θ_i²+⅙(1−θ_i²)²)ϕ(θ_i)²K_{ii}³−2Σ_{i≠j}K_{ij}² ≥ ⅙ϕ(1)²Σ_{i∈J}(1−3|P_Ev_i|²)−2(Σ\*+2T),
because ½s+⅙(1−s)² ≥ ⅙ for 0 ≤ s ≤ 1. The right side is at least ⅙ϕ(1)²|J|−(2ε₃+20ε₃^{1/2})|J|. Choose ε₃ small. ∎

*Remark.* The first Hermite coefficients are not used. They give the quadratic form Σa_ia_jK_{ij} with unknown signs of the a_i, and for this one would need a lower bound for the spectrum of K. In the second and third order the matrices (K_{ij}²), (K_{ij}³) are close to diagonal ones as soon as the sum of the squares of the off-diagonal elements is small.

## 4. Local laws

**Lemma 7.** (a) (Sphere.) In normal coordinates at any point the covariance K(exp_xu,exp_xv) differs from J₀(|u−v|) by O(κ^{-2}) in C^k(D̄₂₀×D̄₂₀), for every k.
(b) For x ∈ 𝕏 write ∇²f(x) = −½f(x)I + (A B; B −A) in an orthonormal frame. The variables f(x), ∇f(x), A, B are independent, centred, with the variances 1, ½ (each component of ∇f), s², s², where s² = ⅛−1/(4κ²) on the sphere and s² = ⅛ in the plane.
(c) |∇_x^i∇_y^jK(x,y)| ≤ C d_±(x,y)^{-1/2} if d_±(x,y) ≥ 8 and i,j ≤ 3.
(d) ℙ(|f|_{C³(D(x,1))} > t) ≤ Ce^{-ct²}. The same bound holds for the conditional law of f given f(x) = a, ∇f(x) = 0 with |a| ≤ 1.
(e) There are absolute R₀ ≥ 8, m ∈ ℕ and c > 0 such that the covariance matrix V(x,y) of (f(x),∇f(x),f(y),∇f(y)) has the following properties for large κ: V(x,y) ≥ c·I if d_±(x,y) ≥ R₀, and det V(x,y) ≥ c d_±(x,y)^m if L^{-2} ≤ d_±(x,y) ≤ R₀.

*Proof.* (a) We have P_n(cosθ) = Σ_{k≤n}(−1)^k(n+k)!/((n−k)!k!²) sin^{2k}(θ/2) and (n+k)!/(n−k)! = Π_{j≤k}(κ²−j(j−1)). So
P_n(cos(r/κ)) = Σ_k((−1)^k/k!²) Π_{j≤k}(1−j(j−1)/κ²) (κ sin(r/2κ))^{2k}.
The k-th coefficient differs from (−1)^k/k!² by at most k³/(κ²k!²). So P_n(cos(r/κ))−J₀(r) = O(κ^{-2}) locally uniformly for complex r, as functions of r². And d(exp_xu,exp_xv)² = |u−v|²+O(κ^{-2}) in C^k.
(b) The rotations about x act on f(x), ∇f(x), (A,B) by the weights 0, ±1, ±2, so these are uncorrelated. 𝔼|∇f|² = −𝔼fΔf = 1. By Bochner's formula and homogeneity 𝔼|∇²f|² = 𝔼(Δf)²−κ^{-2}𝔼|∇f|² = 1−κ^{-2}, and |∇²f|² = ½f²+2A²+2B². In the plane the term κ^{-2} is absent.
(c) K is a solution of Δu = −u in each variable. The bounds |P_n(cosθ)| ≤ (2/(πn sinθ))^{1/2} and |J₀(r)| ≤ Cr^{-1/2} give |K| ≤ Cd_±^{-1/2}, and interior elliptic estimates in x and in y give (c).
(d) |f|²_{C³(D(x,1))} ≤ C∫_{D(x,2)}f² by interior elliptic estimates, and by Jensen's inequality 𝔼exp(¼·mean of f² over D(x,2)) ≤ mean of 𝔼exp(f²/4) = √2. The conditional field is f−(f(x)−a)K(·,x)−2∇f(x)·∇_xK(x,·), in law. Its norm is at most |f|_{C³(D(x,1))}+C(1+|f(x)|+|∇f(x)|).
(e) If y is near −x, replace y by −y; this changes f(y) and ∇f(y) at most by a sign. The matrix V is diag(V₀,V₀) with V₀ = diag(1,½,½) plus blocks of size Cd_±^{-1/2}. This gives the first statement. For the plane wave det V is a function of r = |x−y| that is real analytic on ℝ and positive for r > 0 by Lemma 4. So det V ≥ cr^m on (0,R₀] for some m. On the sphere det V differs from this by O(κ^{-2}), which is smaller than ½cr^m for r ≥ L^{-2}. ∎

We fix A₁ so large that ℙ(|f|_{C³(D(x,1))} > ½A₁L^{1/2}) ≤ κ^{-20} for all x, also for the conditional laws in (d).

**Lemma 8 (counting).** Let Ω ⊂ 𝕏 be a Borel set of finite area, 0 < ω ≤ L^{-m₁} with a large absolute m₁, and let 𝒲(ω) be the set of the critical points p of h with |h(p)| ≤ ω. Then, with λ_p = ‖∇²h(p)‖:
(1) 𝔼Σ_{p∈𝒲(ω)∩Ω}(1+1/λ_p) ≤ Cω|Ω|;
(2) 𝔼#{p ∈ 𝒲(ω)∩Ω : λ_p ≤ t} ≤ Cωt⁴|Ω| for 0 < t ≤ 1;
(3) 𝔼#{p ∈ 𝒲(ω)∩Ω : |h|_{C³(D(p,1))} > Λ} ≤ Cκ^{-10}|Ω|;
(4) 𝔼#{(p,q) ∈ 𝒲(ω)² : p ∈ Ω, L^{-2} ≤ d_±(p,q) ≤ R₀} ≤ Cω²L^{m₁}|Ω|;
(5) 𝔼Σ_{p,q∈𝒲(ω)∩Ω, d_±(p,q)≥R₀}Φ(p,q) ≤ Cω²∫_Ω∫_ΩΦ for every Borel function Φ ≥ 0;
(6) 𝔼#{p ∈ Ω : ∇h(p) = 0, |h(p)| ≤ α, 𝓜_p} ≥ cα|Ω| for κ ≥ κ₀(ε).

*Proof.* The Kac–Rice formula with marks says: the expected number of the critical points p ∈ Ω of h with a mark property 𝒫_p is ∫_Ω𝔼[|det∇²h(x)|1{𝒫_x} | ∇h(x) = 0] p_{∇h(x)}(0)dx. It holds because h is smooth, ∇h(x) is nondegenerate, and almost surely det∇²h ≠ 0 at all critical points: A²+B²−¼h² has a bounded density and is independent of ∇h. The factor (1−α²)^{1/2} ∈ [½,1] is absorbed in the constants. The density p_{∇h(x)}(0) is between 1/π and 2/π.
(1), (2). Let ρ² = A²+B². The eigenvalues of ∇²h are −½h±ρ. So λ = ½|h|+ρ, |det∇²h| ≤ λ², and |det∇²h|/λ ≤ λ. As h, A, B are independent, (1) follows. If λ ≤ t then ρ ≤ t and |det∇²h| ≤ t²; the probability of ρ ≤ t is at most Ct². This gives (2).
(3) By the Cauchy–Schwarz inequality and the choice of A₁ (condition on h(x) = a, |a| ≤ ω, and ∇h(x) = 0).
(4), (5). Apply the formula to the field (x,y) ↦ (∇h(x),∇h(y)) on {d_±(x,y) ≥ L^{-2}}; its zeros are the pairs of critical points. The density of the pairs with |h(x)|, |h(y)| ≤ ω is
∫∫_{|a|,|b|≤ω}𝔼[|det∇²h(x)||det∇²h(y)| | h(x) = a, ∇h(x) = 0, h(y) = b, ∇h(y) = 0] p(a,0,b,0) da db.
If d_± ≥ R₀, then V ≥ cI, the density p is bounded, the conditional means of the second derivatives are bounded, and conditional variances are not larger than the unconditional ones. So the integrand is bounded, which gives (5). If L^{-2} ≤ d_± ≤ R₀, then p ≤ C(det V)^{-1/2} ≤ CL^m, ‖V^{-1}‖ ≤ C/det V ≤ CL^{2m}, and the conditional means are at most CL^{2m}ω ≤ C. This gives (4) with m₁ ≥ 2m.
(6) By (b) the density of the points is at least (1/π)∫_{−α}^{α}𝔼[|det∇²h(x)|1{𝓜_x} | h(x) = a, ∇h(x) = 0]p_{h(x)}(a)da. On 𝓜_x we have |det∇²h(x)| ≥ ½. It remains to show that ℙ(𝓜_x | h(x) = a, ∇h(x) = 0) ≥ c for |a| ≤ α and large κ. By Lemma 7(a) the conditional law of h∘exp_x on D̄₁₀ converges in C², uniformly in |a| ≤ α, to the law of the plane wave conditioned on F(0) = 0, ∇F(0) = 0. The addition theorem gives F(r,θ) = ζ₀J₀(r)+√2Σ_{k≥1}J_k(r)(ζ_kcos kθ+ζ'_ksin kθ) with independent standard Gaussian variables, and F(0) = ζ₀, ∇F(0) = 2^{-1/2}(ζ₁,ζ'₁). So the limit is F⁰ = √2Σ_{k≥2}J_k(r)(ζ_kcos kθ+ζ'_ksin kθ). The function u\* has an expansion of the same form with bounded coefficients, because e^{i k·x} has one and u\*(0) = 0, ∇u\*(0) = 0; it converges in C²(D̄₁₀). Finitely many coefficients of F⁰ are close to those of u\* with positive probability, and the remaining sum is independent of them and small with positive probability. So ℙ(‖F⁰−u\*‖_{C²(D̄₁₀)} < δ_\*) > 0. The set in question is open, so the lower limit of the conditional probabilities is at least this number. ∎

## 5. Proof of Theorem B

Here 𝕏 is the sphere, |𝕏| = 4πκ². Recall M = ακ² = εκ/L and w = 2αΛ = 2A₁αL^{1/2}. Note that
(5.1) w²κ³ = 4A₁²α²Lκ³ = 4A₁²ε·M, and wκ² = 2A₁L^{1/2}M.

**The sets.** As h(−x) = (−1)ⁿh(x), the set W is invariant under x ↦ −x. Let W₊ contain exactly one point of every pair {p,−p} ⊂ W (measurably chosen). Let
J⁰ = {p ∈ W₊ : |h(p)| ≤ α, and 𝓜_p or 𝓜_{−p} holds}, J = {p ∈ J⁰ : d_±(p,q) ≥ R₀ for all q ∈ W₊∖{p}},
B = {p ∈ W₊∖J : d_±(p,q) < R₀ for some q ∈ W₊∖{p}}, I₀ = W₊∖(J∪B).
(For odd n the function h is ≈ −u\* near −p if it is ≈ u\* near p; therefore the "or" in J⁰. At least half of the points counted in Lemma 8(6) correspond to points of J⁰.) Any two different points of J∪I₀ have d_±-distance at least R₀. Let Σ\* = Σ_{p≠q; p,q∈J∪I₀}K(p,q)².

**Lemma 9.** There are absolute constants c₃, c₄ > 0, C_\* and ε₀ ∈ (0,1) such that for ε = ε₀ and all large κ the following event 𝓗 (for f₁) has probability at least c₄: (H1) and (H2) hold, |J| ≥ c₃M, |B|+Σ\* ≤ ε₃|J|, |W₊| ≤ C_\*wκ² and Σ_{p∈W₊}1/λ_p ≤ C_\*wκ².

*Proof.* (H1) fails with probability at most Cκ²κ^{-20}: cover 𝕏 by Cκ² discs of radius 1.
(H2). Suppose that (H1) holds and that x violates (H2). Take a maximal set of points of 𝕏 with mutual distances at least η/Λ; it has at most Cκ²Λ²η^{-2} points. For the point y of this set next to x, (H1) gives ‖∇²h(y)‖ ≤ 2η, |∇h(y)| ≤ 3η², |h(y)| ≤ 4η³. By Lemma 7(b) this has probability at most Cη³·η⁴·η² for a fixed y. So the probability of the failure of (H2) is at most Cκ²Λ²η⁷+o(1) = CΛ²κ^{2−21/10}+o(1) → 0.
*Close points.* Let p, q ∈ W₊ be different with d_±(p,q) < L^{-2} and |h|_{C³(D(p,1))} ≤ Λ. Let q' ∈ {q,−q} with r = d(p,q') < L^{-2}; it is a critical point of h. Let e be the unit tangent field of the geodesic from p to q'. Since ∇h vanishes at both ends, the integral of ∇²h·e over the geodesic (in a parallel frame) is 0. So |∇²h(p)e| ≤ Λr. The eigenvalues of ∇²h(p) have the sum −h(p). So λ_p ≤ Λr+w ≤ L^{-1}. Hence every point p ∈ W₊ that has some q ∈ W₊∖{p} with d_±(p,q) < R₀ is counted in Lemma 8(2) with ω = w, t = L^{-1}, or in (3), or in (4). The expected number of these points is at most
C(wL^{-4}+κ^{-10}+w²L^{m₁})κ² = o(M),
since wκ² ≤ CL^{1/2}M and w²κ² ≤ C. So 𝔼|B| = o(M), and by Lemma 8(6) 𝔼|J| ≥ ½cα|𝕏|−o(M) ≥ 2c₃M with an absolute c₃.
*Size of J.* Two different points of J have d_± ≥ R₀ and |h| ≤ α. By Lemma 8(1), (5) with ω = α, 𝔼|J|² ≤ C(M+M²) ≤ CM², since M → ∞. The Paley–Zygmund inequality gives ℙ(|J| ≥ c₃M) ≥ 4c₄ with an absolute c₄ > 0.
*The sum of squares.* By Lemma 8(5) with ω = w and |K(x,y)|² ≤ Cd_±(x,y)^{-1},
𝔼Σ\* ≤ Cw²∫∫_{d_±≥R₀}d_±(x,y)^{-1}dxdy ≤ Cw²κ³ ≤ CA₁²ε·M by (5.1).
Choose ε = ε₀ so small that ℙ(Σ\* > ½ε₃c₃M) ≤ c₄. Also ℙ(|B| > ½ε₃c₃M) → 0. Finally Lemma 8(1) and Markov's inequality give the last two bounds outside an event of probability at most c₄, for a suitable C_\*. ∎

(In (5.5) below ε₀ has to be smaller than another absolute constant. The constants c₃, c₄, C_\* do not depend on ε.)

**Conclusion.** Let 𝓗 hold. Fix f₁. Let X_p = g(p) for p ∈ W₊. These are Gaussian variables with 𝔼X_pX_q = K(p,q), 𝔼X_p² = 1. Let σ̂_p = sign(h(p)+αX_p) for p ∈ W₊ and σ̂_{−p} = (−1)ⁿσ̂_p, and
N̂ = 𝒩_h(σ̂).
The map x ↦ −x maps Z(h), the discs D(p,s_p) and the arcs of Z(h)∩𝓡 to objects of the same kind. So p is special if and only if −p is special, and by the Corollary to Lemma 5 all points of J and −J are special. As h(−x) = (−1)ⁿh(x), we have τ_{−p} = (−1)ⁿτ_p, so σ̂_p = τ_p if and only if σ̂_{−p} = τ_{−p}. Hence Lemma 3 gives
(5.2) N̂ = Ψ((X_p)_{p∈I₀∪B}) + 2Σ_{p∈J}1{τ_p(X_p−θ_p) > 0}, θ_p = −h(p)/α ∈ [−1,1].
Lemma 6, applied to the vectors v_p that represent the variables X_p, gives
(5.3) Var(N̂ | f₁) ≥ 4c₅|J| ≥ 4c₅c₃M.

*Comparison of N(h+αg) with N̂.* Let 𝓖 be the event that |g|_{C³(𝕏)} ≤ Λ. It is independent of f₁, and ℙ(𝓖ᶜ) ≤ κ^{-17}. On 𝓖 Lemma 2 gives N(h+αg) = 𝒩_h(σ) with the true signs σ_p, almost surely (for fixed h, h+αg has almost surely no critical point with the value 0). The signs σ_p and σ̂_p agree unless |h(p)+αX_p| ≤ 6α²Λ²/λ_p. Let D be the number of the points p ∈ W₊ with this property. By Lemma 2(iv) |N(h+αg)−N̂| ≤ 2D on 𝓖. The density of X_p is at most ½, so 𝔼[D | f₁] ≤ 6αΛ²Σ_{p∈W₊}1/λ_p, and since D ≤ |W₊|,
(5.4) 𝔼[D² | f₁] ≤ |W₊|·6αΛ²Σ_{p∈W₊}1/λ_p ≤ 6C_\*²αΛ²w²κ⁴ = 24C_\*²A₁⁴α³L²κ⁴ = 24C_\*²A₁⁴ε²·M.
On 𝓖ᶜ we use N(h+αg) ≤ n² (Courant) and N̂ ≤ N(h)+2|W| ≤ Cκ². So
(5.5) ‖N(h+αg)−N̂‖_{L²(·|f₁)} ≤ C(A₁²ε)M^{1/2}+Cκ²κ^{-8} ≤ ½(4c₅c₃M)^{1/2}
if ε = ε₀ is small enough. By (5.3) and the triangle inequality for the standard deviation, Var(N(h+αg) | f₁) ≥ c₅c₃M on 𝓗. With (1.1)
Var N(f_n) ≥ c₄c₅c₃M = c₄c₅c₃ε₀ κ/log κ ≥ c n/log n. ∎

(N̂ ≤ N(h)+2|W|: a closed curve in the configuration of Lemma 2(iii) either is a component of Z(h), or it contains one of the 2|W| arcs in the discs D(p,s_p).)

The number of nodal domains is N(f_n)+1 almost surely. So the same bound holds for it.

## 6. Proof of Theorem B′

Now 𝕏 = ℝ², κ = R, h and g are defined on ℝ², U₀ = D̄(0,R), and N(f) is the number of the components of {f = 0} that are contained in D(0,R). The proof is the same with the following changes.

1. *No symmetry.* W₊ = W ⊂ D(0,R), d_± = d, the factor 2 in (5.2) and in |N−N̂| ≤ 2D is replaced by 1. J⁰ contains only points with |p| ≤ R−10. All sums over W are finite, so the Gaussian variables X_p lie in a finite-dimensional Gaussian space, and Lemma 6 applies.
2. *(H1), (H2)* are required on D(0,R+3). The proof is the same, with C R² discs.
3. *(H3) fails with probability at most CA₁²ε+o(1).* Let (H1) hold and let x violate (H3). Take Cκα^{-1/2} equidistant points on the circle |x| = R with distances at most α^{1/2}. For the point y next to x we have |∂_τh(y)| ≤ αΛ+2Λα^{1/2} ≤ 3Λα^{1/2} and |h(y)| ≤ αΛ+αΛα^{1/2}+Λα ≤ 3αΛ. For a fixed y this has probability at most C·αΛ·Λα^{1/2}, because h(y) and ∂_τh(y) are independent with bounded densities. The sum over the points is at most CκαΛ² = CA₁²ε. This is smaller than any given absolute constant if ε₀ is small.
4. *(H4) fails with probability o(1).* By Lemma 8(1) the expected number of these points is at most CRw = 2CA₁ε L^{-1/2}.
5. *A bound for N on 𝓖ᶜ.* If 0 is a regular value of f, let γ ⊂ D(0,R) be a closed nodal curve and Ω_γ the nodal domain that touches γ from inside. γ is the outer boundary curve of Ω_γ, so different curves have different Ω_γ. The first Dirichlet eigenvalue of Ω_γ is 1, so |Ω_γ| ≥ πj² by the Faber–Krahn inequality, where j is the first zero of J₀. Hence N(R;F) ≤ R²/j². The same bound holds for N(R;h).
6. *The sum of squares.* 𝔼Σ\* ≤ Cw²∫∫_{|x|,|y|<R}|x−y|^{-1}dxdy ≤ Cw²R³, as before.

So on an event of probability at least c₄/2 the variables f₁ satisfy (H1)–(H4) and the bounds of Lemma 9, and Var N(R;F) ≥ cM = cε₀R/log R. ∎

## 7. Remarks

**What the method gives.** Exactly n/log n and R/log R. The condition is 𝔼Σ\* ~ (wκ²)²/κ ≤ small·ακ². With the height w = 2A₁α(log κ)^{1/2}, which is needed because the maximum of g has the order (log κ)^{1/2}, this gives ακ log κ ≤ small. If only heights w ~ α had to be controlled, the same proof would give c·n. The number of low saddles that can be used is at most of the order of the dimension 2n+1 of the space of spherical harmonics in any case, because all g(p) are conditioned except those with p ∈ J. So this method cannot give more than order n.

**Where the statements could fail and do not.** (a) On the sphere the saddles come in antipodal pairs with fully dependent signs. This is why d_± and W₊ are used; it only changes constants. (b) Close pairs of low saddles are rare. The bound used here for the points with a close partner is o(n/log n). (c) First-order (linear) parts of the sum over J could cancel against the other saddles. The proof does not use them. (d) In the plane the boundary circle has near-tangencies with probability O(ε), not o(1); a small probability is enough.

**Numerical checks** (`code_blind_B/check_B.py`, output `check_B.out`; illustration only): the linear system in Lemma 5 has full rank (20 crossing points in the disc of radius 10), and for s₀ = 0.02 the positive cell next to 0 is isolated for h(0) < 0 and joined to the opposite cell for h(0) > 0; the lower bound of Lemma 6 is below Monte Carlo values of 𝔼Var(S|X_I) in three random examples; the variance s² in Lemma 7(b) for n = 5, 20, 60.

**Points to check first.** Lemma 6 (Steps 1 and 3), the order of the constants in Lemma 9 and (5.4), Step 1 of the proof of Lemma 2 (αΛ³η^{-3} → 0 with η = κ^{-3/10}, while κ²Λ²η⁷ → 0).

**Possible refinements (not proved here).** The bad directions in Step 1 of Lemma 6 are counted with the second moment of G−I. With the correlation functions of the low saddles of a higher fixed order one could use higher moments and would lose a smaller power of log n, but not less than (log n)^{1/2} in this way.

**External results used.** Kac–Rice formula with marks and for pairs; interior elliptic estimates; |P_n(cosθ)| ≤ (2/(πn sinθ))^{1/2}; Ehresmann's theorem for manifolds with boundary; Courant's theorem (sphere) and the Faber–Krahn inequality (plane) for a trivial upper bound on an event of tiny probability; the addition theorem for J₀.

## 8. Literature

Searches on 22 December 2026, 01:16–01:18 PT: arXiv (title and abstract; 19 queries around nodal domains, nodal components, component counts of Gaussian fields, variance, random plane waves, random spherical harmonics) and one web search. No result came from a copy of this repository. The closest papers were opened: F. Nazarov, M. Sodin (arXiv:2006.07730): Var N(f_n) ≥ n^σ with an unquantified σ > 0, for regular ensembles on the sphere and for spherical harmonics; D. Beliaev, M. McAuley, S. Muirhead (arXiv:2303.07823, version 2 of October 2025): their survey of known results states for the level 0 of the random plane wave only the lower bound R^η with a small unquantified η; M. McAuley (arXiv:2601.04002, February 2026): the same statement in its introduction. No paper with an explicit exponent at level 0 was found. **Verdict: new as far as I can tell.** The idea to use low saddles and an independent small perturbation is that of Nazarov and Sodin; I knew this idea before. The use of saddles with a small loop, and Lemma 6 in place of a bound for the operator norm of the correlation matrix, are what gives the exponent 1.
