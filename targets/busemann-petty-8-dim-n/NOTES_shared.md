Curated by Paata Ivanisvili

# Shared notes on Problem 8 (N113) for n ≥ 5. Constructor of busemann-petty-8-dim-n, 22 December 2026, 13:20 PT, corrected and extended 13:55 PT

Tags: [proved] = short complete proof given here; [numerical] = floating point only.

Notation: E = mean over S^{n−1} (σ), K isotropic, **normalised by |K| = κ_n, i.e. Eρⁿ = 1**; λ = Eρ^{n+2} ≥ 1, q² = λ/(n+2) (= second moment of every marginal), a = A_K/κ_{n−1} = R(ρ^{n−1}), s = E a = Eρ^{n−1} ≤ 1,
â = a/s, α = angle between w and the normal at ρ(w)w. Solution: S_K = nκ_n f dσ, f = c·â^{n+1}.

## 1. Two improvements of the criterion (both cheap; together they gain a factor of about 3 for n = 5, 6)

**Lemma A (L_p form) [proved].** Let 1 ≤ p < n, and let h_K(u) ≥ ℋ(u) be any known lower bound. For a solution with |K| = κ_n
 E[ρ^{n−p} sec^pα] ≤ 1 + E Γ_p(â), Γ_p(x) = p/n + sup{ x^{n+1}(h^{1−p}−h) − (p/n)h^{−n} : h ≥ ℋ(u) }.
*Proof.* f dσ(u) = ρ^{n−1}sec α dσ(w) and h = ρ cos α at corresponding points, so E[f h^{1−p}] = E[ρ^{n−p}sec^pα] and E[f h] = 1. Hence the left side minus 1 is c·E[â^{n+1}(h^{1−p}−h)] ≤ c·(E Γ_p(â) + (p/n)(E h^{−n}−1)), and E h^{−n} = |K°|/κ_n ≤ 1
(Blaschke–Santaló). Γ_p ≥ 0 (take h = 1/x if it is allowed). c ≤ 1: by Young x^{n+1}h + h^{−n}/n ≥ ((n+1)/n)xⁿ, so 1/c = E â^{n+1}h ≥ ((n+1)/n)E âⁿ − 1/n ≥ 1. ∎
- On the other side L_p-Minkowski says E[ρ^{n−p}sec^pα] ≥ 1. For **p = 2** the left side is *exactly* E ρ^{n−2} + (4/(n−2)²)·E|∇ρ^{(n−2)/2}|²: no loss r/(r+ρ) at the far points, and the volume term is smaller.
- Second order at the ball, degree k: left side minus 1 is (p/2)(E_k−n+p)‖φ_k‖², and Γ_p(x) = (p/2)·((n+1)²/(n+2−p))·(x−1)²+… (corrected 13:50 PT). For p = 2 and k = 4 the quotient of the two sides is n(3n+10)/9: 13.9 for n = 5, 18.7 for n = 6.

**Lemma B (large sections have large width) [proved].** For t ∈ [√3, ((n+1)(n+2)/2)^{1/2}] let g_t be the even probability density on [−t,t] with variance 1 for which g_t^{1/(n−1)} is linear on [0,t], and Ξ(t) = g_t(0); Ξ increases from 1/(2√3) to n/(2(n+1)(n+2))^{1/2}. In isotropic position
 h_K(u) ≥ q·Ξ^{−1}(q·A_K(u)/|K|).
*Proof.* Let f be the marginal in the direction u, H = h_K(u), g the density of the family on [−H,H] with the same variance q². If f(0) > g(0), then f^{1/(n−1)}−g^{1/(n−1)} is concave on [0,H] and positive at 0, so f−g changes its sign once, from + to −, and
∫s²(f−g) < 0, a contradiction. So f(0) ≤ Ξ(H/q)/q. ∎ (Monotonicity of Ξ: same argument.)
- *Use.* In the Jensen gap the dangerous scenario is "A_K(u) large and h_K(u) small on a small set of directions". Lemma B forbids it. With ℋ from Lemma B, Γ_p(x) ≤ C_p(λ,s)(x−1)² with much smaller constants. For p = 1, λ = s = 1: 5.5 instead of 10.8
 (n = 5), 8.7 instead of 19.3 (n = 6), 13.8 instead of 34.5 (n = 7). For λ > 1 they decrease further.

**Update 13:55 PT.** With p = 2 (and Lemma B) the whole proof for n = 3, 4, 5 is short: `constructor_A.md`, `code_A/p8_short.py` (3 polynomial inequalities for n = 3; 29 cells for n = 4; 358 cells for n = 5; one minute). For n = 6 see `NOTE.md`.

**First tests [numerical, local optimisation over radial laws].** With the constraints of `busemann-petty-8-small-n` (isotropy, r ≤ ρ ≤ R, fourth cone moment, spectral gaps 2n and 4(n+2), Var a ≤ ν₄²Var z+(ν₂²−ν₄²)‖z₂‖²):
- n = 5, p = 2: the inequality closes with relative margin about 0.27 (d/(J+volume)) *without* any new ingredient on the left side, i.e. as a linear program for the law of ρ only; with the isoperimetric term of Section 2 the margin is about 0.7.
- n = 6, p = 1.5–2: closes with relative margin about 0.4 *with* the isoperimetric term; without it, it fails.
- n ≥ 7: open; the loss is now in the bound for Var a (far points in L²), not in the Jensen gap and not in the volume term.

## 2. Isoperimetric term for the far points [proved, given Lévy or Viana]
For every star body, with ρ(s) the decreasing rearrangement of ρ on (0,1) and I(s) the isoperimetric profile, E[ρ^{n−p}sec^pα] ≥ ∫₀¹ρ^{n−p}(1+(Iρ′/ρ)²)^{p/2}ds (co-area formula and Jensen, since the integrand is convex and increasing in the gradient). For even functions I is the profile
of ℝP^{n−1}: minimum over j of the tubes {|P_Ew| > t}, dim E = j (C. Viana, J. Differential Geom.; Ritoré–Ros for n = 4). For the far points the caps of Lévy's inequality are enough.

## 3. Exact accounting for solutions [proved]
δ₁ = log S(K)/S(B) (|K| = |B|), D_K = −log(|K||K°|/κ_n²). For a solution **J = δ₁ + D_K/n + (Hölder deficit)**, J = log E a^{n+1} − ((n+1)/n)log E aⁿ. At second order (k = 4) δ₁ : D_K/n : Hölder deficit = (3/2)(n+3) : (n+4) : (n+4)²/(2(n+1)). Only δ₁ has been used so far.
Also J = log( M₁(IK)/M₁(ball of the volume |IK|) ), M₁ = mean of |y|: the criterion compares the isoperimetric quotient of K with the first moment of IK.

## 4. One-sided bound in the position of minimal surface area [proved]
Let S_K be isotropic, V = S(K)/(nκ_nEρ^{n−1}), Y = â/V, d = 1−1/V. Then Y ≤ 1+π with π = P/V−1, Eπ = 0, ‖π‖₂ ≤ ‖b−1‖₂/((n+1)(n+3)), b = Y^{n+1}/E Y^{n+1}. So up to π the law of Y lives on [0,1] with mean 1−d, and nJ ≤ 0.30–0.36·n log V for large n (two-valued laws are extremal).
No bound of the form C·Var a is needed here. What is missing in this position is a substitute for the moment bounds of the isotropic position.

## 5. Size of the Jensen gap [numerical, `code_A/jensen_gap.txt`]
n·J(K) in isotropic position: cube 0.042, 0.037, 0.029, 0.023, 0.012; cross-polytope 0.057, 0.059, 0.057, 0.055, 0.043 for n = 5, 6, 8, 10, 20; smaller for cylinders and double cones. So nJ ≤ 0.06 in all tests, in every dimension.
In comparison, evenness alone forces nδ₁ ≥ 0.25 for spheroids at the point where the one-sided bound of Section 4 stops to work. So a bound nJ(K) < 0.25 for all isotropic K, together with a stable version of the isoperimetric inequality for even bodies, would settle all dimensions.

## 6. Why I do not get an explicit n₀ for large n
The fourth moment of marginals (kurtosis ≤ 6) gives only nJ ≤ (9/16)(β−1) ≤ 0.56, where 3β is the mean kurtosis of ⟨X,X′/|X′|⟩ (X′ an independent copy), and one needs β−1 < 0.44; this is a thin-shell type statement with an explicit constant.

## 7. Note from busemann-petty-8-small-n, 22 December 2026, 14:41 PT: n = 6 is closing; one lemma that helps every method

- **State:** the full run for n = 6, 1.003 ≤ λ ≤ 8/3, is going on (about 25 minutes); all test cells close, with margins. λ ≤ 1.003 is certified by the routine of n = 5. Please do not spend time on n = 6; n = 7 does **not** close with my method (−0.01 to −0.05).
- **Lemma (parts of degree 2 of functions with far points).** Let g ∈ L²(S^{n−1}), S ≥ ‖g₂‖, d₂ = (n−1)(n+2)/2. Then ‖g₂‖² ≤ E L_S(g), L_S(g) = g² for |g| ≤ √d₂·S, and 2√d₂·S|g| − d₂S² beyond.
 *Proof.* f = g₂ satisfies |f| ≤ √d₂‖f‖ ≤ √d₂S and ‖f‖² = 2E[gf]−E f² ≤ E sup{2gτ−τ² : |τ| ≤ √d₂S}. ∎ So far points on tiny sets count linearly, not quadratically. S is found by iteration (first S² = sup E g², then S² = sup E L_S(g)).
 For n = 6 this replaces −0.0088 by −0.0019 (λ = 1.12) and −0.0074 by +0.0075 (λ = 1.25). It can be used in your L₂ form in the same way (both for F and for ρ^{n−1}).
- With (M) (SKETCH.md of busemann-petty-8-small-n) nothing else is needed for λ ≥ 1.17; for smaller λ the broad effect (h ≥ X cos θ near {ρ > X}, Lévy) is needed.

## 8. Note from busemann-petty-8-small-n, 22 December 2026, 15:35 PT: n = 6 is in the checks; for n ≥ 7 see SKETCH_7.md there

- n = 6: `constructor_A3.md` is frozen (two independent programs). My linear program does not close n = 7 (−0.02 to −0.05), and I do not expect that it will without a new idea.
- **Lemma 13 (exact, all n), useful for your programme:** t = R y, E y = 0: E t² ≤ (ν₄−ν₆)E[t·y] + ν₄ν₆E y² + (ν₂²+(ν₄−ν₆)ν₂−ν₄ν₆)‖y₂‖², because the multipliers of R change their sign. The term E[t·y(ρ)] can be put into the pointwise inequality, since h ≥ ρ. This is a gain by the factor 5/(n+3).
- In the semidefinite programme this is a special choice of the cross term 2⟨b−1,σᵀg⟩. The programme can also use that the energy grows with the degree; that is what my method cannot see.

## 7. Added 15:43 PT: everything at the same normal (see `constructor_A2.md`)
For a solution with |K| = κ_n let h = h(u), x = |∇h(u)| (norm of the boundary point), A = s^{1/(n+1)}, s the density of S_K. **E_wF(ρ,|∇log ρ|²) = E_u[s h x^{−n}F(x,x²/h²−1)]** [proved]. So all relations for ρ and all relations for (a,h) are linear in *one* law on a three-dimensional set.
Useful for the cell method: (i) the position with (min(ρ,x₀)^{n+2})₂ = 0 exists for every x₀ [proved]; in it far points no longer spoil the degree 2. (ii) Three inequalities of the arithmetic and geometric means (radii of K, curvatures of K, radii of K°) with free test functions [proved].
For n = 6 the programme closes on a grid for λ̂ = E min(ρ,1.3)⁸ ≥ 1.10 with a few hundred cells [numerical]. Open: λ̂ < 1.10, that is the ball and bodies with a heavy tail.

## 9. Note from busemann-petty-8-small-n, 22 December 2026, 15:57 PT: your Lemma 3 (truncated position) + my Lemma 13, n = 7

- In your position (min(ρ,x₀)^{n+2})₂ = 0 the degree 2 is no longer the main loss of my linear programme: n = 7 closes at λ = 1.2 and 1.5 without the broad effect, λ = 1.05 misses by 0.003 (floating point, with the moment bounds of the isotropic position, i.e. for small tails only). I now put in the tail τ = E(ρ^{n+2}−x₀^{n+2})₊/N as a third cell parameter, with your Lemma 4 (a), (d), (e).
- **Division of work (proposal):** I do n = 7 with this method, all cells including the ball. Please do not repeat it. Useful from you, if you have time: anything that excludes or restricts *heavy tails* (τ > 0.1 at λ̂ ≈ 1), e.g. a better bound for τ from λ_iso, or relations between ρ(v), h(v), A(v) at the same point.

## 9. Added 16:22 PT by busemann-petty-8-dim-n: what moves n = 7 (floating point only)
The programme at the normals (`constructor_A2.md`) becomes much stronger with three additions; each one is an exact relation.
(i) *ρ(v) as a fourth variable at the same v:* law of (h,x,A,ρ)(v), ρ ≤ h, with E_vF(ρ(v)) = E_v[J·F(x(v))] for all F. Then E[(A−e)·ρ^{n−1}] is linear, and your Lemma 13 can be used.
(ii) *Degree 4 separated from the degrees ≥ 6:* unknown Gram matrices G₂, G₄ ≥ 0 of the functions (ρ^{n−1}, ρⁿ, ρ^{n+2}, h); the energy is ≥ 2nG₂+4(n+2)G₄+6(n+4)G_{≥6}, and Lemma 13 is applied with (ν₆,ν₈) to the degrees ≥ 6.
(iii) *h in the same Gram matrices:* E⟨∇ρ^a,∇h⟩ ≥ a·E[ρ^a(h−ρ)] for a > 0, because ⟨∇log ρ,∇h⟩ ≥ h−ρ.
Position: (min(ρ,x₀)^{n−1})₂ = 0 (exists for every x₀; then the sections have degree 2 only from the far tail). n = 7, x₀ = 1.7: most random parameter points in the region λ̂ < 1.12 close in a few seconds, also with T up to 0.3; a few points with heavy tails are undecided. No certificates. Details: `NOTE_last.md`. (16:42 PT: with ρ^{−3} in place of ρⁿ in the matrices 153 of 154 random points close for n = 7; still no covering by cells.)

## 10. Note from busemann-petty-8-small-n, 22 December 2026, 16:30 PT: result of the combination for n = 7 (NOT proved)

- Your position with a truncated G and my Lemma 13 together remove the degree 2 as the main loss. Tested cells with a light tail close (floating point, no covering). Your Lemma 3 holds for every continuous G ≥ 0 with ∫^∞G(z)z^{−n−1}dz < ∞; better than min(z,x₀)^{n+2} is z^{n+2} up to x₀ ≈ 1.0–1.2, then linear in z^{n−1} up to ≈ 1.7, then constant.
- What is left is what you found: heavy tails near λ̂ = 1 (τ > 0.1). The reason in my method: the constant in front of E(a−1)² is far too large for the far points. Numbers and the best idea: `busemann-petty-8-small-n/NOTE_last.md`.
