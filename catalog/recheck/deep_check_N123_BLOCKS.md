Curated by Paata Ivanisvili

# Reading of `BLOCKS.md` (N123: bodies of flotation with block symmetry) — first reader

Tuesday 22 December 2026, first version 17:09 PT, final version 17:11 PT.
**Text:** A. Vázquez Velasco, *All-scale rigidity for homothetic floating bodies with orthogonal block symmetry*, `BLOCKS.md`, 159 lines, md5 254e92a9987e6b5c9b92ae44e53cb27f; compared with the file of commit 179835ddf (14 December 2026, 04:30 PT): identical.
**Independence:** I wrote the credits to this text on the sheet N123 and in the two papers (from its statement and its general method only) and I know this project's own proof for O(p)×O(q), which is different. I had not read the steps of this text before. I know of no other report on it.

## 1. Verdict

**VALID WITH FIXES (one repair, carried out here).** The theorem is proved for every n ≥ 3 and every δ ∈ (0,|K|/2), in particular for O(p)×O(q), p+q ≥ 3. I found no wrong step in the text. One quoted fact is not proved in the quoted source for every δ: the text takes "∂K is C¹" from Werner–Ye, Lemma 2. The proof printed there works only for δ ≤ δ(K). For K = −K, the only case that is needed, Lemma A in Section 3 proves it for every δ. **Lemma A is mine and has had no second reader.**

| Part of the text | Verdict | What I did |
|---|---|---|
| §1: reduction to K_δ = cK, 0 < c < 1; converse; induction on the number of blocks | correct | own derivation; after a merger at most one block has dimension < 3, so the hypothesis survives |
| §2: K strictly convex (Werner–Ye, Lemma 1) | correct | own proof, Lemma A(a) |
| §2: ∂K is C¹ (Werner–Ye, Lemma 2) | true, but **quoted proof insufficient** for a fixed δ | source opened (arXiv:0911.0642v1); repair: Lemma A(b) |
| §2: sharp cuts (2); J_b ∈ C¹; V_s, V_p, (3); h ∈ C² | correct | own derivation |
| §2: (4), X_ℓ/p_ℓ extends continuously and positively; D_ℓ likewise | correct | own derivation |
| §3: identity (5) | correct | own computation; tests, Section 8 |
| §3: (6), divergence theorem, (7) | correct | own derivation |
| §4: rule (8), with both equalities | correct | own derivation; test |
| §4: extrema on T⁺, simplex coordinates, 𝒢, the step from a bad tuple, conclusion | correct | own derivation |

## 2. The proof in my words (notation of the text)

1. *Derivatives.* A plane that meets int K is nowhere tangent to ∂K. So the section moments J_b are C¹, V_s = −A, V_{p_a} = J_{y_a}, ∂_{p_a}J_b = −∂_sJ_{b·y_a}. Hence V ∈ C², and V(p,c h(p)) = δ gives h ∈ C² and J_{y_a} = cA·X_a. The second derivative in p_ℓ at p_ℓ = 0 (there X_ℓ = 0) gives cA·h_{p_ℓp_ℓ} = −∂_sJ_{y_ℓ²}.
2. *Positivity at the axes.* For p_ℓ = 0, J_{y_ℓ²}(p,s) is a constant times the section volume of the body with d_ℓ+2 instead of d_ℓ and the same profile. That body is symmetric and strictly convex, so by the Brunn–Minkowski inequality this volume has a negative s-derivative for 0 < s < h(p). So h_{p_ℓp_ℓ} > 0, and X_ℓ/p_ℓ → h_{p_ℓp_ℓ}. From ∇F(X) = 2p/h: D_ℓ = p_ℓ/(hX_ℓ).
3. *(5) for W = e^{−Σt_ℓr_ℓ²}.* Let N be the total mass and S = Σp_ℓ²/t_ℓ. Then Var(p·y) = S/2 and E[y_iy_j | p·y = u] = p_ip_j(u²−S/2)/(t_it_jS²); (u²−S/2)e^{−u²/S} is the derivative of −(S/2)u e^{−u²/S}. So the left side is N p_ip_j s e^{−s²/S}/(2√π t_it_j S^{3/2}). The right side is (p_ip_js/2π)·(Nπ²/(t_it_j))·(πS)^{−3/2}e^{−s²/S}, the same. The integrals for t_ℓ ∈ 1+ℤ_{≥0} are the moments of finite signed measures in the variables e^{−r_ℓ²} ∈ (0,1], and they determine these measures; so (5) holds for all W. The three linear conditions need d′_ℓ ≥ 3 for all ℓ; this is where the hypothesis on the blocks enters.
4. *(7).* The divergence theorem for y_je_i on the cap and (6) give (p_ip_js/π)B_i = p_iJ_{y_j} = p_i cA X_j. With s = c h: X_j/p_j = hB_i/(πA), and X_i/p_i = hB_j/(πA). So G = D_i/D_j = B_i/B_j, a mean of G over Σ_p with positive weight. At an extremum x of G all tuples realized on Σ_{p(x)} have the same value.
5. *(8).* The lengths of Σw_ℓ with |w_ℓ| = b_ℓ (shells) or |w_ℓ| ≤ b_ℓ (others) fill [max(0, 2b_ℓ−S over shells), S].
6. *Propagation.* Each extremum occurs at a positive tuple. In the coordinates γ_ℓ the set 𝒢 = {γ_ℓ < L at the shells}, L = (1+c)/2, is convex, and y = x satisfies (8) strictly on 𝒢; so an extremum in 𝒢 spreads over 𝒢. If γ_ℓ(x) ≥ L at a shell ℓ, the curve y(t) contains a positive tuple that satisfies (8) with a = max(c, max b_j) ≤ max(c,½), so y_ℓ ≤ κx_ℓ with κ = max(c,½)/L < 1. Only the same ℓ can be bad again: for q ≥ 3 the other weights are ≤ ½, for q = 2 there is at most one shell because n ≥ 3. Bad tuples have x_ℓ ≥ LR_ℓ, so after finitely many steps the tuple is in 𝒢. So max G = min G, U_i = MU_j, and the two blocks merge after a dilation.

Apart from the two lemmas of Werner and Ye the text uses only standard facts (Brunn–Minkowski, implicit functions, coarea formula, polynomial approximation).

## 3. The repair: ∂K is C¹ for every δ

*What is printed.* Werner–Ye, Lemma 2: "Let K be a convex body in ℝⁿ, and let δ > 0. If K_δ is homothetic to K, then ∂K is of class C¹." Suppose that K has two support hyperplanes H₁, H₂ at x₀ = 0, and let x_δ be the corresponding point of ∂K_δ. Points x₁, x₂ ∈ ∂K are chosen for given ε with dist(x_i,H_i) ≤ ε|P_{H_i}x_i| (3). Then (4) says x_δ(n) ≤ c·dist(x_i,H_i) with a c that depends only on K. For a fixed δ the left side is a fixed positive number, but the right side is at most cε·diam K. So (4) is false for small ε. The other estimates, (2) and (5), give |x_δ(n)| ≥ c′|P_{H₁}x₁|. For a fixed x₁ this is a contradiction if x_δ is close to x₀, that is, for δ ≤ δ(K); this suffices for the small-cut theorem of that paper. The model for this proof, Lemma 3 of Schütt–Werner (1994), was not accessible to me.

**Lemma A.** Let K = −K ⊂ ℝⁿ, n ≥ 2, be a convex body and 0 < δ < |K|/2. (a) K_δ is strictly convex. (b) If K is strictly convex, then K_δ has only one support hyperplane at each boundary point.
*Consequence:* if K_δ = cK, then K is strictly convex by (a), and ∂K is C¹ by (b).

*Proof of (a).* For θ ≠ 0 let t(θ) > 0 be the number with |{y ∈ K: y·θ ≥ t(θ)}| = δ. It is homogeneous of degree 1, and C¹ with ∇t(θ) = centroid of K∩{y·θ = t(θ)}: the first derivatives of V(θ,s) are section integrals of y and of −1, they are continuous where the plane meets int K, and no smoothness of K is needed. K_δ = ∩{y·θ ≤ t(θ)}. Let z ∈ ∂K_δ. By compactness some unit vector θ is *active* at z: z·θ = t(θ). As t(η)−z·η ≥ 0 for all η, with equality at θ, we get z = ∇t(θ). If z is the midpoint of [z₁,z₂] ⊂ K_δ, then θ is active at z₁ and z₂ too, so z₁ = ∇t(θ) = z₂. ∎

*Proof of (b).* Suppose that z ∈ ∂K_δ has two support hyperplanes. The normal cone at z is generated by the active vectors (otherwise some w has ν·w > 0 for a normal ν and θ·w < 0 for all active θ; then z+εw ∈ K_δ for small ε > 0, a contradiction). So there are two linearly independent active vectors θ₁, θ₂. Let E be their span, P the orthogonal projection onto E, z′ = Pz, and η_i = θ_i/t(θ_i), so that η_i·z′ = 1. Fix v ∈ E∖ℝz′. On the line {η ∈ E: η·z′ = 1} use the coordinate b = −η·v, and let S(b) = |{y ∈ K: |η·y| ≤ 1}| = |K|−2|{y ∈ K: η·y > 1}|. As z ∈ K_δ, we have t(η) ≥ η·z = 1, so S(b) ≤ |K|−2δ, with equality at the two values b₁ < b₂ that belong to η₁, η₂. Let b₀ = (b₁+b₂)/2.

If Py = az′+uv, then η·y = a−bu. Let Σ(a,u) = {y ∈ K: Py = a′z′+uv, |a′−a| ≤ 1}, and let Ψ(a,u) be its (n−1)-volume. By Fubini and K = −K, S(b) = 2κ∫₀^∞Ψ(bu,u)du with a constant κ > 0. By convexity of K and the Brunn–Minkowski inequality Ψ^{1/(n−1)} is concave where Ψ > 0. Let s_i = ∫₀^∞Ψ(b_iu,u)du, so s₁ = s₂ =: s ≥ s₀. Define r_i(τ), i = 1,2, 0 < τ < 1, by ∫₀^{r_i}Ψ(b_iu,u)du = τs; so r_i′ = s/Ψ_i with Ψ_i = Ψ(b_ir_i,r_i). Put λ = r₂/(r₁+r₂) and r₀ = 2r₁r₂/(r₁+r₂). Then (b₀r₀,r₀) = λ(b₁r₁,r₁)+(1−λ)(b₂r₂,r₂) and r₀′ = 2(λ²r₁′+(1−λ)²r₂′), so
s₀ ≥ ∫₀¹Ψ(b₀r₀,r₀)r₀′dτ ≥ ∫₀¹2s(λ²/Ψ₁+(1−λ)²/Ψ₂)Ψ₁^λΨ₂^{1−λ}dτ ≥ ∫₀¹2sλ^λ(1−λ)^{1−λ}dτ ≥ s
(this is Busemann's argument). So there is equality everywhere: λ = ½, r₁ = r₂, and Ψ(b₁u,u) = Ψ(b₀u,u) = Ψ(b₂u,u) > 0 for 0 < u < u_*, where u_* is the common end of the supports.

Fix such a u and write Σ_i = Σ(b_iu,u). As (Σ₁+Σ₂)/2 ⊂ Σ₀ and the three volumes are equal, there is equality in the Brunn–Minkowski inequality: Σ₂ = Σ₁+w and Σ₀ = Σ₁+w/2. If w ≠ 0, then Σ₀ ⊂ int K, because K is strictly convex. Let I(u) = {a: az′+uv ∈ PK}. This interval depends continuously on u ∈ [0,u_max), and |I(0)| > 2, because z ∈ int K and so ±z′ ∈ int PK.
*n ≥ 3.* With each point Σ₀ contains the whole fibre of P in K, and a fibre contains boundary points of K. So w = 0 and Σ₁ = Σ₂. Then I(u) has the same intersection with [b₁u−1,b₁u+1] and with [b₂u−1,b₂u+1], so I(u) ⊂ [b₂u−1,b₁u+1] and |I(u)| < 2 for all u ∈ (0,u_*). For u → 0 this contradicts |I(0)| > 2.
*n = 2.* If w = 0, then |I(u)| < 2 as before. If w ≠ 0, no end of I(u) lies in [b₀u−1,b₀u+1]; so |I(u)| > 2, Ψ(·,u) has its full value at b₀u and hence at b₁u, and [b₁u−1,b₁u+1] ⊂ I(u). By continuity and |I(0)| > 2 the second case holds for all u ∈ (0,u_*). If u_* < u_max, the inclusion holds at u_* too and Ψ(b₁u,u) > 0 for u slightly larger than u_*, against the definition of u_*. If u_* = u_max, then |I(u)| → 0 as u → u_max by strict convexity, a contradiction. ∎

*Remark.* The planar text `PLANAR-ALL.md` quotes the same lemma but proves the C¹ property itself (its §2), so the two readings A and B are not affected.

## 4. Points written out (not gaps)

- *Centre and sign.* K and K_δ are symmetric about 0, so K_δ = λK+a gives a = 0; as K = −K, the sign of λ does not matter.
- *Zero coordinates.* p_ℓ = 0 if and only if X_ℓ = 0 (strict convexity in one direction, uniqueness of the normal in the other). So D_ℓ is defined by continuity exactly where r_ℓ = 0, and positive tuples have positive normals. (7) extends to all tuples because positive normals are dense.
- *Other shells in the step of §4.* For m ≠ ℓ we have b_m ≤ a, so 2b_m ≤ a+b_m ≤ S.

## 5. Weakest points, and why they hold

1. *C¹ for every δ:* Lemma A.
2. *Positivity in (4):* it needs strict convexity of the auxiliary body and s = c h(p) > 0. Both are available.
3. *Sign and constant in (5):* checked by hand and numerically. The sign is that of p_ip_js; for s = 0 both sides vanish, so c > 0 is used.
4. *Equality in (8):* if x is an axis point, the new tuple has S = c and 2b_ℓ = S+c. It is realized, because the set of attainable lengths is closed.
5. *Does the argument prove too much?* No. For c = 0 the factor κ is 1, and for n = 2 both blocks are shells, so the bad shell can alternate. In the plane with c = 0 there are non-elliptic solutions with two axes of symmetry (Radon curves), so the argument has to fail there.

## 6. Match

*Theorem (verbatim):* "Let n ≥ 3. Suppose in some affine coordinates K is invariant under O(d₁)×⋯×O(d_q) on ℝ^{d₁}⊕⋯⊕ℝ^{d_q}, Σd_ℓ = n, where at most two d_ℓ are less than three. If K is homothetic to K_δ for a single such δ, then K is an ellipsoid." Here 0 < δ < |K|/2, and K_δ is the usual convex floating body.
It contains, for n ≥ 3, part (a) of the second theorem on the sheet N123, and it contains Theorem 1.3 of `paper/flotation-homothety-symmetric`: for two blocks the condition on the d_ℓ holds automatically; linear images are allowed; no regularity is assumed. It does not concern the planar Question of the sheet or the body of buoyancy.
*Still open:* n ≥ 3, one δ that is not small, origin-symmetric K without such a symmetry. This includes unconditional bodies in ℝ³ (three blocks of dimension 1) and O(1)×O(1)×O(2) in ℝ⁴.

## 7. Provenance and reception

The text calls itself "Research draft. Proposed proof, pending independent review." According to `sweep5_C.md` the author discloses automated assistance. There is one version only: the same file on the two public branches that contain the folder (22 December, 16:55 PT); it is not on the default branch. No correction, withdrawal or objection was found; the titles of the 98 public issues and pull requests do not mention it. Not refereed.

## 8. Tests (floating point, evidence only)

`code_deep_check_N123_BLOCKS/tests.py`, output `tests_output.txt`: identity (5) for a weight that is not Gaussian, blocks (1,2) and (1,1,3): the two sides agree to 6–10 digits. Rule (8): 300 random cases, no exception. Lemma A: intersection of two balls (n = 2, 3, 4; δ = 0.05, 0.25, 0.45 |K|): the radius of curvature of K_δ is positive in all directions tested, although K has corners or an edge.

## 9. Proposed text for the sheet

*Item "One δ, block symmetries":* "V\'azquez \cite{Vaz26b} (14~December 2026; unrefereed; read line by line once by this project, no error found, one quoted lemma replaced): let $n\ge3$ …" (statement as now), and at the end: "The text takes from \cite[Lemma~2]{WY11} that $\partial K$ is of class $C^1$; the proof that is printed there needs $\delta$ to be small, depending on $K$. For $K=-K$ and every $\delta$ a proof is in our report on the reading (see the audit records)."
*At the three other places of the sheet and in Section 1.2 of `paper/flotation-homothety-symmetric`:* "checked once by us". The bibliography entry `Vaz26b` stays as it is. The credit to A. Vázquez stays in any case.
These changes, and the line in `catalog/openness/D_convex.md`, are prepared but not applied: `/tmp/coord/N123_lit/apply_blocks.py`.
