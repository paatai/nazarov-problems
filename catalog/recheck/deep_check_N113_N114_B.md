Curated by Paata Ivanisvili

# Second reader's check: N114 and N113 (n = 3)

**(A) N114: CONFIRMED.** Theorem 1 of text 1, case n = 3: an origin-symmetric convex body in R^3 whose central sections all have the same perimeter is a ball. No body as asked for in N114 exists.

**(B) N113, n = 3: CONFIRMED.** Theorem 3 of text 2: K must be an ellipsoid centred at the origin. The proof covers the weak sense of the equation as it stands. It says nothing about N113 for n ≥ 4.

I found no gap and no wrong step in either proof. This supports SOLVED (answer: no) for N114 and PARTIALLY SOLVED (n = 3, answer: yes) for N113. Checked on 28 December 2026 without knowledge of the first reader's opinion.

Text 1 is arXiv:2612.37613v1 (*A characterization of the Euclidean ball by the surface areas of its central sections*), text 2 is arXiv:2612.37716v1 (*Solutions to the sixth and eighth Busemann-Petty problems in R^3*), both by Ryabogin, Tatarko, Yaskin and Zvavitch.

## Text 1: what I checked

Sections 2–5 and Corollary 2, re-derived by hand line by line. The proof in short: put X(E,u) = h_{K∩E}(u)^{n−2} for a plane E and a unit vector u in E. After scaling to r = 1, Cauchy's surface area formula turns the hypothesis into ∫X = 1. The second moment ∫X² equals J(F) for an explicit function F(u,v), where J(f) = ∫f² − (1/(n−2))∫|∇_v f|², and Lemma 4 gives J(F−1) ≤ 0. So ∫(X−1)² = 0 and every central plane section is a unit disc.

I went through n = 3 separately, because that is N114; every step holds there. The symmetry of K is really used: without "Af even" Lemma 4 fails (f(u,v) = ⟨u,e⟩ has average 0 in every hyperplane, but J(f) = 1/n).

- b_a, (3.4), and (2.4) for an ellipse: 12 digits. (4.4), (4.7), (4.8) for n = 3, 4, 5: 8 to 10 digits.
- Off-centre ellipsoid in R^3: both sides of (2.6), and of (3.1) with a = 1, are 0.7472823892. In R^4, on both sides: 0.5153573009 in (2.6), 0.4598250263 in (3.1) with a = 2.
- Lemma 4: under its hypotheses the maximum of J(f)/∫f² is 0 up to 10^−12, for polynomials of degree ≤ 4 (n = 3, 4) or ≤ 3 (n = 5), and for n = 3 on all components of L²(SO(3)) with ℓ ≤ 60.

## Text 2: what I checked

Sections 1–5, Theorem 11 and Corollary 12 line by line; Corollary 13 only roughly. The proof for problem 8 in short: with H = 3|K|/|∂K| we have ∫(h_K − H) dS_K = 0. The equation and ρ_K ≤ h_K turn this into ∫(ρ_K − H)[R(ρ_K²)]^4 dσ ≤ 0 (Lemma 5). In isotropic position, Lemmas 6–10 show that this integral is strictly positive unless ρ_K is constant.

- D_j at H = 3/4 and H = 1, exactly: 39/16, 3/16 (j = 2); 63/64, 1/6 (j = 4); 175/256, 223/128 (j = 6), as printed. The minimum over even j < 400 is 1/6.
- (5+2√2)/(3/5) = 13.047 < 16; β/α = 1.8257 < 2; (√2−11)/10 = −0.9586 > −1. Lemma 10: 0.20323 + 1.01847 = 1.22170 < 5/4.
- Section 3: centroid constant 3/8, bound (16/9)^{3/2} = 64/27 = 2.370. On 13 test bodies (3.4) and the bound hold up to grid error; the ball and an ellipsoid attain the bound, the cube gives 1.964, the octahedron 1.783, a cylinder 2.154.
- Section 5 on 11 test bodies in isotropic position: all inequalities hold. For the cube, the lower bounds in (5.10) and (5.12) read 0.1996 ≥ Q_H = 0.1501 ≥ 0.0692.
- Section 6: c_{5,4} = −3/8, c_{5,6} = −11/64, c_{5,8} = 39/2048, and the formula for c_{n,4} is right. The coefficient in (6.4) agrees numerically to 6 digits for 12 pairs (n,ℓ). Corollary 13: h_D(a) = 23.80 and 23.89 (claimed ≤ 24), V_6 = 57/70, V_7 = 1293/1925, final ratios ≤ 0.898 and ≤ 0.985.

## The weak sense in (B)

Text 2 calls f_K the *continuous* density of S_K. In the weak sense the density equals C·A_K^4 only almost everywhere, where A_K(θ) is the area of K ∩ θ^⊥. But A_K is continuous, so S_K = C·A_K^4 dω as measures, and C·A_K^4 is the continuous density the paper asks for; C > 0 because S_K(S²) > 0. The equation is used only once, in Lemma 5, as an equality of measures. The linear map to isotropic position respects this sense (re-derived and tested). One sentence in the paper could say so; the proof needs no addition. A measure S_K with a singular part is not covered, and N113 does not ask for it.

## Typing errors and omissions

**Real gaps:** none.

**Typing errors.** Text 1: p. 2 "in Sections 3"; p. 4 full stop missing after "θ ∈ [0, 2π)". Text 2: p. 3 comma missing after "[5]"; p. 14 the last "≥" before the gradient estimate is an equality; p. 15 "two negative terms" should be "the two negative terms".

**Small omissions, with the missing line:**

- Text 1, before (4.6): the Goodey–Weil identity is quoted without a word on the circle, which is the case n = 3. There |cos s|'' + |cos s| = 2(δ_{π/2} + δ_{−π/2}) gives (4.4) directly, with c_3 = 2/π. The printed formula is right.
- Text 1, (2.8) and Section 3.2: ∇ρ_K must be the spherical gradient, which is not said. Only ⟨∇ρ_K(u), v⟩ with v ⊥ u enters, so nothing changes.
- Text 2, p. 14, bound for (ρ_K − H)(z²+2z+3)/M_2: trivial if ρ_K ≥ H; if ρ_K < H, use ρ_K > 3/4 and the factor < 16.
- Text 2, p. 15: the strict inequality for ‖ψ−2φ‖² is not explained. Equality would force ρ_K ≡ α, hence φ ≡ 0; "≤" would also do.

**Overstatement.** Text 1, p. 1 calls Theorem 1 "a complete answer" to Gardner's Problem 7.6, which is about two bodies K and L. Theorem 1 covers only L = ball. This does not matter for N114.

## Comparison with the problems

- N114: same bodies and same hypothesis (text 1 writes the common perimeter as 2πr), no smoothness assumed. Settled completely.
- N113: same equation, no smoothness and no closeness to the ball assumed. Settled for n = 3. For n ≥ 4 text 2 only quotes the known result near the ball (Adv. Math. 390, 2021); its Section 6 is about the functional |K|^{n−1}|(IK)°|, not about this equation.

## Search, 28 December 2026

- Both texts: only v1 on arXiv (22 December), no journal reference, no withdrawal. In both the authors disclose automated assistance.
- Companion [14] with counterexamples (i)–(iii), *Counterexamples to uniqueness from the surface areas of central sections*: public since 23 December 2026 on the preprint server Hexagon, https://hexagonmath.org/2612.06353 (v1); I did not find it on arXiv. Items (i), (ii), (iii) are its Theorems 3, 2, 1. The server labels it a mix of human-written and automatically generated text.
- I found no public objection. The only reviews I found are automated ones (23 December, minor remarks only; 24 December).
- Also found: F. D. Fei, *The sixth Busemann–Petty problem in dimension three*, Zenodo, 15 December 2026, https://doi.org/10.5281/zenodo.25217520. It claims the inequality of Theorem 1 of text 2 one week earlier. By its abstract it concerns only problem 6.

## Not checked

- Cited theorems (Cauchy, Goodey–Weil, centroid and Minkowski inequalities, spherical multipliers, simplex and cross-polytope formulas) were taken as known. I re-derived or tested their constants but did not look up the sources.
- N113 agrees word for word with Problem 8 in arXiv:2101.08384, which also states the weak sense. I did not see Busemann and Petty's article (1956) or Gardner's book.
- The proofs in the companion and in Fei's text, the historical remarks, and Corollary 13 beyond the numbers above.
- The numerical tests are floating-point runs: they support the check by hand but certify nothing.

Written on 28 December 2026 by an automated reader of this project. The report of the first reader: `deep_check_N114_A.md`, `deep_check_N113_n3_A.md`.
