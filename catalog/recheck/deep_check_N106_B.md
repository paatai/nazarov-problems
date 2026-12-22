Curated by Paata Ivanisvili

# N106, second independent reading (reader B): the symmetric Mahler conjecture

**Verdict (21 December 2026; written at 23:00 PT, before the first report was opened; final version 23:30 PT): SOLVED. Theorem 1.1 of the source is proved. VALID, no gap, no repair needed. This holds for the inequality (all that the sheet asks) and also for the equality cases. The question of the sheet is answered completely: yes, in every dimension.**

The inequality part (Sections 2-6 of the source, about 11 pages) uses no unproved or cited theorem beyond textbook facts (Stokes, Sard, Cauchy-Binet, argument principle, Fatou, inverse function theorem, bipolar theorem). The equality part uses one cited theorem (Hansen-Lima, Acta Math. 1981), which I opened. When the verdict was written, the first report (`deep_check_N106_A.md`), the sweep files, `targets/` and the text of all outside commentaries were unopened (search results had shown a few of their sentences on the status, no mathematics that I used).

## 1. Source and versions

*The symmetric Mahler conjecture and its equality cases*, manuscript without named human authors, dated 22 September 2026, public since 6 October 2026, 26 pages, version 1, DOI 10.83295/35f2-3xu3, not refereed. TeX and PDF come from the public repository linked in the DOI record; the files are only in `/tmp/n106b`.

- PDF: md5 `3c90158ddc070a787ad1219f3c007bd4`.
- TeX (md5): `main.tex` `952afe9d19f9af8ededcf0a7b4d2f28b`; `introduction.tex` `88e0c123919ece6deeea7e721ae3ff3c`; `convex-preliminaries.tex` `e091f0163baab82ee3ca9d10d60f073b`; `lens.tex` `a30d023b766073540ee4605391536c86`; `holomorphic-mass.tex` `b9ceecb96ea6a0f59cc59558761cfc2e`; `feasibility.tex` `1c6cdb2b1cce3b58f6330ea2aee26358`; `simplex.tex` `25a8ce1cbeaa927d6175b633da5d37df`; `zero-deficit.tex` `fb2685a5bcce426d159d0e43296b6cae`; `median.tex` `dcf6b5cdb2a280b8c4a6fc4c1b107136`.
- I compiled the TeX: 26 pages, same text as the PDF. The current head of the repository (20 December 2026) has byte-identical files: no later version, no erratum.

## 2. Match

Question of the sheet (Nazarov, Petrov, Ryabogin, Zvavitch 2010, p. 1): "Let K ⊂ R^n, n ≥ 2, be a convex origin-symmetric body and let K* := {ξ ∈ R^n : x·ξ ≤ 1 ∀x ∈ K} be its polar body. Define P(K) = vol_n(K) vol_n(K*). Is it true that we always have P(K) ≥ P(B^n_∞) ...?"

Theorem 1.1 of the source: "For every integer n ≥ 1 and every origin-symmetric convex body K ⊂ R^n, |K||K°| ≥ 4^n/n!. Equality holds if and only if K is a linear Hanner body."

Same class (compact, convex, non-empty interior, K = −K), same polar, every n, and P(B^n_∞) = 2^n·2^n/n! = 4^n/n!. The first sentence is a complete positive answer. The second sentence proves the expected list of equality cases that the sheet mentions. Nothing of the question stays open.

## 3. Table

| Statement (numbers of the PDF) | Needed for the sheet | Verdict | What I checked |
|---|---|---|---|
| Lemma 2.1 (polars and volumes of sums) | no | VALID | fibre (1−p_A(x))A′, Beta integral k·B(k,l+1) = k!l!/(k+l)! |
| Lemma 2.2 (Hanner bodies give 4^d/d!) | only for sharpness | VALID | induction from Lemma 2.1, start P([−a,a]) = 4 |
| Lemma 3.1 (lens) | yes | VALID | all formulas recomputed; second proof of univalence, §4.1 |
| Lemma 3.2 (endpoint scaling) | no (equality only) | VALID | §4.1; numerically λ(1−η)/η − (2/π)log(1/η) → (2/π)(1+log(4/π)) |
| Lemma 4.1 (holomorphic mass) | yes | VALID | every sign and every boundary term, §4.2; second computation of the sphere flux; numerical test |
| Lemma 5.1 (S ≥ 1) | yes | VALID | Jacobians, radial substitution, reverse Fatou, §4.3 |
| Lemma 5.2 (no ties) | yes | VALID | §4.4 |
| Proposition 6.1 (simplex identity) | yes | VALID | law of the boundary point, factor 4^{−d}, disjoint interiors, §4.5 |
| Corollary 6.2 (every symmetric body) | yes | VALID | inner polytopes, §4.6 |
| Proposition 7.1 (optimal representation) | no | VALID | §5.1 |
| Proposition 8.1 (medians) | no | VALID | §5.2 |
| Lemma 8.2 (three balls) | no | VALID | §5.3 |
| Theorem 8.3 (cited: Hansen-Lima, Corollary 7.4) | no | statement confirmed in the source | §8 |
| Proposition 8.4 (equality ⇒ Hanner) | no | VALID, given Theorem 8.3 | polarity and Lemma 2.2 |
| Corollary 1.2 (even functions, constant 4^n) | no | VALID | direct proof of report A checked, see §13; the source cites Fradelizi-Meyer 2008 |
| Corollary 1.3 (entropy and transport) | no | not checked | rests on a cited equivalence; not used for Theorem 1.1 |

## 4. The proof of the inequality, re-derived

Let b_1,…,b_m ∈ R^d be non-zero, pairwise non-proportional and spanning, A = {X : |b_jX| ≤ 1 ∀j}, so A° = conv{±b_j}. For a set I of d independent rows let B_I be the matrix of these rows and D_I = |det B_I|.

**4.1 Lens.** F(z) = (8/π²) Σ_j (−1)^j z^{2j+1}/(2j+1)², so F′(z) = (8/π²) arctan(z)/z; the coefficients are summable, so F is continuous on the closed disk. For z = e^{is}, |s| < π/2, one has (1+iz)/(1−iz) = i cos s/(1+sin s) (multiply by the conjugate of the denominator: 2i cos s/(2+2 sin s)). Hence arctan z = π/4 + (i/2)arctanh(sin s), and
d/ds F(e^{is}) = izF′(z) = (8/π²)·i·arctan z = −(4/π²)arctanh(sin s) + (2/π)i.
So Im F(e^{is}) = t := 2s/π and Re F(e^{is}) = λ(t) with λ′(t) = −(2/π)arctanh(sin(πt/2)), λ″(t) = −sec(πt/2) < 0. Since F(±i) = ±i(8/π²)(π²/8) = ±i, λ(±1) = 0, so λ > 0 inside. F is odd with real coefficients, so F(−z̄) = −conj F(z), and the left half circle gives −λ(t)+it. On both half circles t runs through [−1,1] with constant speed 2/π. This is the boundary law: F(e^{iΘ}) = ελ(T)+iT with T uniform on [−1,1] and ε an independent fair sign.
*Second proof of univalence (mine).* The boundary values run exactly once, counterclockwise, through the Jordan curve {±λ(t)+it}. By the argument principle F takes every value inside once and no value outside, so F is a biholomorphism onto the inside D = {|t|<1, |v|<λ(t)}, which is convex because λ is concave. The proof in the source (1+zF″/F′ = sin(2w)/(2w) has positive real part for w = arctan z, |Re w| < π/4) is also correct; I recomputed it, including the sign of the derivative of the projection.
*Endpoint.* λ(1−η) = (2/π)∫_0^η log cot(πs/4) ds = (2/π)(η log(1/η)+O(η)); the ratio λ(1−δc)/λ(1−δ) → c uniformly for c in compact subsets of (0,∞).

**4.2 Holomorphic mass.** Claim: if f : U → C^N is holomorphic, U ⊂ C^d open, f^{-1}(0) = {0}, f = H+O(|z|^{k+1}) with H homogeneous of degree k and H ≠ 0 off 0, and {|f|² ≤ s} is compact in U for all s<1, then ∫_{|f|<1} Σ_{|I|=d}|det(∂f_I/∂z)|² dV ≥ (πk)^d/d!.
- *Convention.* d^c = (i/4)(∂̄−∂), so dd^c = (i/2)∂∂̄, dd^c|z|² = Σdx_j∧dy_j, (dd^cv)^d = d! det(v_{z_i z̄_j}) dV, and d^cv(ξ) = ½ Im(Σ v_{z_j}ξ_j) = −¼dv(iξ).
- *Level sets.* τ = |f|², γ = d^c log τ. On {τ = s} (s regular) dτ = 0, so d^cτ = sγ and dd^cτ = s dγ there. Stokes on E_s = {τ<s}, whose closure is compact in U with smooth boundary: s^{−d}∫_{E_s}(dd^cτ)^d = ∫_{∂E_s}γ∧(dγ)^{d−1}.
- *Removing the zero.* On E_s∖B_ε the form γ∧(dγ)^{d−1} is smooth, because τ>0 there. The outer boundary counts with +, the sphere S_ε (oriented outward from the ball) with −: s^{−d}∫_{E_s}(dd^cτ)^d − ∫_{S_ε}γ∧(dγ)^{d−1} = ∫_{E_s∖B_ε}(dd^c log τ)^d ≥ 0, since log|f|² is plurisubharmonic. The sign goes the right way for a lower bound.
- *Small spheres.* ε^{−2k}τ(εz) → T(z) = |H(z)|² in C² on an annulus (Taylor series, T>0), and d^c kills the constant 2k log ε, so ∫_{S_ε}γ∧(dγ)^{d−1} → ∫_Sα∧(dα)^{d−1}, α = d^c log T|_S.
- *Value of the flux.* α_t = kα_0+tβ with α_0 = d^c log|z|²|_S, β = d^c(log T−k log|z|²)|_S. For V = iz: α_0(V) = ½ and β(V) = 0 (homogeneity), and the flow of V preserves α_t. Cartan: ι_V dα_t = −d(α_t(V)) = 0. So ι_V(β∧(dα_t)^{d−1}) = 0; a form of top degree on S^{2d−1} killed by a nowhere zero field is 0. The derivative in t of ∫α_t∧(dα_t)^{d−1} is d∫β∧(dα_t)^{d−1} = 0. At t = 0 the value is k^d∫_{|z|<1}(dd^c|z|²)^d = k^d d!·π^d/d! = (πk)^d.
- *Second computation (mine).* dα is the pull-back from P^{d−1} of kω+dd^cφ, where ω = dd^c log|z|² has ∫_{P^{d−1}}ω^{d−1} = π^{d−1} and φ is a smooth function. Integrating over the Hopf circles gives 2π·(k/2)·(kπ)^{d−1} = (πk)^d.
- *Conclusion.* ∫_{E_s}(dd^cτ)^d ≥ s^d(πk)^d for every regular s; regular values tend to 1 by Sard; monotone convergence; (dd^cτ)^d = d!Σ_I|det Z_I|²dV by Cauchy-Binet.
- *Boundary and infinity.* Nothing is assumed about f or U at the boundary: only compact sublevels with s<1 occur. There is no integral over an unbounded set. The integral over {τ<1} may be infinite a priori; this does no harm to a lower bound.
- *Meaning.* It is the classical inequality "volume ≥ multiplicity × volume of the flat disc" for the analytic set f({τ<1}) in the unit ball of C^N, with multiplicity k^d at 0.

**4.3 S ≥ 1.** For I as above and independent uniform angles let Z_I = B_I^{-1}(F(e^{iθ_i}))_{i∈I}, P_I = Prob{b_jZ_I ∈ D̄ ∀j}, S = Σ_IP_I. Let g = F^{-1}, Ω = {z ∈ C^d : b_jz ∈ D ∀j}, h_j = g(b_jz), f_k = (h_1^k,…,h_m^k), τ_k = Σ|h_j|^{2k}.
- *Hypotheses of 4.2.* f_k = 0 only at 0 (g vanishes only at F(0) = 0, the rows span); the leading term ((g′(0)b_jz)^k)_j is non-zero for z ≠ 0; {τ_k ≤ s} is bounded, and its limit points have b_jz ∈ F({|w| ≤ s^{1/2k}}), a compact subset of D, so it is compact in Ω.
- *Minors.* The row of h_j^k is a multiple of b_j, so only independent I count: Σ_IM_{I,k} ≥ (πk)^d/d!.
- *Change of variables.* u_i = h_i(z), i ∈ I, is injective on Ω. M_{I,k} is the integral of k^{2d}Π|u_i|^{2k−2} over the image of {τ_k<1}, which lies in {Σ_{i∈I}|u_i|^{2k}<1, b_jB_I^{-1}(F(u_i)) ∈ D ∀j}. With u_i = ρ_i^{1/k}e^{iθ_i}: k²r^{2k−2}r dr = kρ dρ. So M_{I,k}/k^d ≤ ∫_{Σρ_i²<1} 1{b_jB_I^{-1}(F(ρ_i^{1/k}e^{iθ_i})) ∈ D ∀j} Πρ_idρ_idθ_i, a measure of total mass π^d/d! that does not depend on k.
- *Limit.* For ρ_i>0 the points converge to Z_I(θ), because F is continuous on the closed disk. If a row of the limit is outside the closed set D̄, the indicator is 0 for large k. Reverse Fatou (functions ≤ 1, finite measure): limsup M_{I,k}/k^d ≤ (π^d/d!)P_I. Finitely many I, so 1 ≤ S. Ties only increase P_I, so they do not matter here.

**4.4 No ties.** For j ∉ I, b_jB_I^{-1} = (c_i) has two non-zero entries c_a, c_b (rows are not proportional). With the other phases fixed, (θ_a,θ_b) ↦ c_aγ(θ_a)+c_bγ(θ_b)+const has Jacobian det(c_aγ′(θ_a),c_bγ′(θ_b)). The tangent (±λ′(t),1) takes every direction at most once on each branch, so for each θ_a there are at most two bad θ_b. Off this null set the map is a local diffeomorphism, so the preimage of the null set ∂D is null. Fubini over the other phases: Prob{b_jZ_I ∈ ∂D} = 0.

**4.5 Simplices.** For X ∈ int A let L_X = {Y : |b_jY| ≤ λ(b_jX) ∀j}, a polytope with 0 inside. By the boundary law Z_I = Y+iX with t = B_IX and Y = Y_{I,ε}(X) := B_I^{-1}(ε_iλ(b_iX)); b_jZ_I ∈ D̄ means |b_jX| ≤ 1 and |b_jY| ≤ λ(b_jX). For each ε the law of (ε,t) is 4^{−d}dt, and dt = D_IdX. So P_I = 4^{−d}D_I∫_AΣ_ε1{(I,ε) feasible at X}dX, where feasible means Y_{I,ε}(X) ∈ L_X.
Let T_{I,ε} = conv(0,{ε_ib_i}_{i∈I}) ⊂ A°, volume D_I/d!. If e = Σα_iε_ib_i with all α_i>0, then eY ≤ Σα_iλ(b_iX) on L_X with equality only at Y_{I,ε}(X). So a common interior point of two feasible simplices forces the same vertex Y. For different sets I the vertex then has a tight row outside one of them: excluded for a.e. X by 4.4 (a null set of θ is a null set of X for each ε). For the same I and different ε it would force λ(b_iX) = −λ(b_iX): impossible, λ>0. Hence for a.e. X the feasible simplices have disjoint interiors and lie in A°:
4^d/d! ≤ (4^d/d!)S = ∫_AΣ_{feasible}(D_I/d!)dX = ∫_A|Σ_X|dX ≤ |A||A°|.
Measurability: finitely many closed conditions, continuous in X.

**4.6 All bodies.** Let Q = K°, aB ⊂ Q, Q_j = hull of a finite symmetric ε_j-net of Q. Then h_{Q_j} ≥ h_Q−ε_j ≥ (1−ε_j/a)h_Q on unit vectors, so (1−δ_j)Q ⊂ Q_j ⊂ Q and K ⊂ Q_j° ⊂ (1−δ_j)^{−1}K. One vertex from each antipodal pair of vertices of Q_j gives rows as in 4.5 with A = Q_j°. Volumes converge. No smoothness is used.

## 5. The equality cases, re-derived

Let P(K) = 4^n/n!, Q = K°, ‖·‖ = p_Q, d = n+1, B = K⊕_1[−1,1], C = B° = Q×[−1,1]. By Lemma 2.1, P(B) = P(K)·4/(n+1) = 4^d/d!.

**5.1 Proposition 7.1.** Take t_jQ ⊂ Q_j ⊂ Q with t_j → 1, C_j = Q_j×[−1,1], B_j = C_j°. The rows are vertices of C_j, so they lie in Q×{±1}. By 4.5 the missing volume ∫_{B_j}(|C_j|−|Σ_{j,X}|)dX is at most P(B_j)−4^d/d! → 0. Given X ∈ int B and e ∈ ∂C take small balls U near X and V near e, closure of V inside int C. If Σ_{j,Z} missed V for all Z ∈ U, the missing volume would be ≥ |U||V|. So there are X_k → X, e_k → e with e_k ∈ Σ_{j_k,X_k}, that is, a feasible simplex with rows c_{ik} and a vector Y_k. The inequality |hY_k| ≤ λ(hX_k) extends from vertices to h ∈ C_{j_k}, because λ is concave; so Y_k ∈ λ(0)B_{j_k} is bounded. All data live in fixed compact sets. In the limit: e = Σθ_ic_i, c_i ∈ Q×{±1}, c_iY = λ(c_iX), |hY| ≤ λ(hX) on C, and 1 = p_C(e) ≤ Σθ_i ≤ 1. The limit rows may be dependent; independence is not used. The comparison Σα_iλ(c_iX) = ξY ≤ Σβ_jλ(h_jX) is then immediate.

**5.2 Proposition 8.1.** Points 0,x,y; p_1 = ‖x‖, p_2 = ‖y‖, p = ‖x−y‖, a = p_1−p_2, s = p_1+p_2, A_± = (p±a)/2 ≥ 0. Use 5.1 at X_δ = (δu,1−δ), u ∈ int K (its gauge is δp_K(u)+1−δ < 1) and ξ = (x−y,a), whose gauge is max(p,|a|) = p. The weights with σ_i = ±1 add up to A_±, so r_± = Σ_{σ_i=±1}α_ib_i satisfy r_++r_− = x−y, ‖r_±‖ ≤ A_±. Since (b,σ)·X_δ = σ(1−δ(1−σ⟨b,u⟩)) and λ is even, Lemma 3.2 gives the normalized cost 1−σ⟨b,u⟩+o(1), uniformly in b ∈ Q, σ = ±1. The competitor (x−y,a) = p_1(x/p_1,1)+p_2(−y/p_2,−1) has cost s−⟨x+y,u⟩+o(1). So ⟨x+y,u⟩ ≤ h_{D_0}(u)+s−p with D_0 = {r_+−r_−}, a compact convex set. By continuity and homogeneity this holds for all u with (s−p)h_Q(u) on the right, hence x+y ∈ D_0+(s−p)Q, and m = x−r_+ = y+r_− has ‖m‖ ≤ (s−p)/2, ‖x−m‖ ≤ A_+, ‖y−m‖ ≤ A_−. The three sums of bounds are exactly p_1, p_2, p, so m is a median.

**5.3 Lemma 8.2 and the end.** If d_i = ‖m−x_i‖ and t = d_1−r_1>0, then d_j+t ≤ r_j for j = 2,3, and the point at distance t from m on [m,x_1] lies in all three balls. The theorem of Hansen and Lima then gives Q = T(H), H a Hanner polytope, and K = T^{−T}H°.

## 6. The points named in the task

1. *Mass lemma, Stokes.* Signs, orientation, boundary terms: §4.2, all correct. No boundary regularity of the lens domain is used in the lemma; continuity of F up to the circle is used only for k → ∞. No integral at infinity.
2. *Lens and endpoint scaling.* §4.1; both formulas also confirmed numerically (error 2·10^{−31} on the circle). The endpoint scaling is used only for the equality cases.
3. *Tensorization, induction.* None in the inequality: the argument works directly in each dimension d. The equality part adds one dimension once (B = K⊕_1[−1,1]); no limit in the dimension.
4. *Approximation.* By inner polytopes of K°, not by smooth bodies; both volumes converge by the homothetic sandwich (§4.6).
5. *n = 1, 2, 3.* n = 1: one row, S = P_I = 1, equality for every interval. n = 2: Mahler's bound 8; n = 3: 32/3, as in Iriyeh-Shibata and Fradelizi-Hubard-Meyer-Roldán-Pensado-Zvavitch. Tests in §7.
6. *Cube and Hanner polytopes.* Cube: one basis, all 2^d signs feasible, Σ_X = cross-polytope for every X, S = 1. For all Hanner polytopes that I tried (d ≤ 5) Σ_X = A° for every sampled X, as the theorem requires.
7. *Local results.* Nazarov-Petrov-Ryabogin-Zvavitch (cube) and Kim (all Hanner polytopes; P(K) ≥ P(B^n_∞)+c(n)δ, where δ is the Banach-Mazur distance to the nearest Hanner polytope minus 1, if δ is small) prove strict local minimality modulo GL(n). This agrees with the equality list: in each dimension there are finitely many Hanner polytopes up to GL(n), so the minimizers are isolated modulo GL(n). The growth is linear in explicit examples: for the square with two opposite corners cut at depth η, |A||A°| = (4−η²)(2+η/(2−η)) = 8+2η+O(η²); for the 3-cube with x+y+z ≤ 3−η, |A||A°| = 32/3+(8/9)η+O(η²).
8. *Bourgain-Milman constants.* In the form P(K)^{1/n} ≥ c·P(B^n_∞)^{1/n} the theorem gives c = 1. Known before: π/4 (Kuperberg; Berndtsson's proof by complex integrals), (π/4)³ (Nazarov's proof with Hörmander's theorem). These are weaker, so there is no conflict. The loss disappears because the boundary law of Im F is exactly uniform (see §7, last item).
9. *Key inequality in dimension 1 and 2.* §7.

## 7. Attempts to refute; numerical tests (own programs)

- **d = 2, S in three ways** (phases on a grid; sum of the triangle areas; area of the union, computed geometrically). In all 18 examples the three values agree to about 10^{−3} and 1 ≤ S ≤ |A||A°|/8: square 1.0000 ≤ 1.0000; hexagon 1.054 ≤ 1.125; octagon 1.082 ≤ 1.172; regular 10-gon (5 rows) 1.096 ≤ 1.194; 24-gon 1.118 ≤ 1.227; square with corners cut (η = 0.02, 0.1, 0.3, 0.6) 1.001, 1.007, 1.024, 1.044 ≤ 1.005, 1.024, 1.064, 1.105; eight random polygons.
- **The most dangerous case, near the square.** For the square with corners cut at depth η the function |Σ_X| is piecewise constant with explicit boundaries, so S can be computed almost to machine precision: S−1 = 5.4·10^{−2}, 6.6·10^{−3}, 2.9·10^{−4}, 1.06·10^{−5}, 3.5·10^{−7}, 1.14·10^{−8}, 3.65·10^{−10} for η = 1, 10^{−1}, …, 10^{−6}. By hand: S−1 = κη^{3/2}(1+o(1)) with κ = ½∫_0^1((λ−xλ′)cos(πx/2))^{1/2}dx = 0.3671, positive; the computed ratios are 0.3617 and 0.3651 for the last two values. So S > 1 near the square, and S−1 is much smaller than |A||A°|/8−1 ≈ η/4: the main part of the deficit is missing volume.
- **d = 3, 4, 5, pointwise test.** For random X the sum of the volumes of the feasible simplices must be ≤ |A°| for a.e. X, not only on average. Found: max over X of the ratio = 1.000000 in all 21 examples, and S ≥ 1. For the cube, the cross-polytope (d = 3, 4) and five mixed Hanner polytopes (d = 4, 5) the ratio is 1 for every X. Dodecahedron S = 1.135 ≤ 1.320, icosahedron 1.142 ≤ 1.320, rhombic dodecahedron 1.109 ≤ 1.250, 24-cell 1.215 ≤ 1.500. The test is sensitive: a wrong transpose in my first program broke both properties at once.
- **Mass lemma.** Homogeneous maps (d = 2, 3; N = 2 to 5; k = 1, 2, 3, 6): ratio to (πk)^d/d! equal to 1 within the statistical error (0.1 % in the runs with 3·10^6 points). Maps of §4.3 for the hexagon: normalized mass 1.005, 1.009, 1.017, 1.033, 1.040, 1.051, 1.055 for k = 1, 2, 4, 8, 16, 64, 256; limit S = 1.054. In dimension 1 with N = 1, 2, 3, 4 (deterministic quadrature, k = 1, 2, 3, 5): all values between 1.0000 and 1.0022, never below 1.
- **Search for a counterexample.** Random descent on |A||A°| from random polytopes (d = 3, 4, 5; 4 to 10 pairs of facets at the start) never went below 4^d/d!. The smallest values are 1.000000 times this number, at polytopes with 3 or 4 pairs of facets for d = 3 (as cube and octahedron) and 4 or 5 for d = 4 (as cube and octahedron × interval). Random perturbations of size ε of five Hanner polytopes (d = 3, 4) raise the product by at least 0.04ε in relative terms (300 trials each), in line with Kim's theorem.
- **Would the argument prove something false?** (a) *Non-symmetric bodies*, where 4^n/n! is false (simplex): for a row with −α ≤ bX ≤ β one would need a domain with F(0) = 0 and Im F(e^{iθ}) uniform on [−α,β]; the mean value property gives (β−α)/2 = Im F(0) = 0. So the method needs symmetry exactly here. (b) *A constant above 4*, false by the cube: if Im F(e^{iθ}) has density φ on [−1,1], the method gives (2/sup φ)^d/d!, and sup φ ≥ 1/2. So 4 is the best possible value, reached exactly by the uniform law. (c) *Upper bound of Blaschke-Santaló*: 4^n/n! ≤ π^n/Γ(1+n/2)² for all n, equality for n = 1.

## 8. Cited theorems

- **Hansen, Lima, Acta Math. 146 (1981), 1-23, Corollary 7.4** (opened; PDF md5 `3be7cf19ae4aebf48b63aad7012fe41a`): "Every finite dimensional Banach space with the 3.2.I.P. can be obtained by forming l_1- and l_∞-sums of the real line." Setting on p. 1: real Banach spaces; "Any n balls in X intersect provided any k of them intersect", closed balls B(x,r) with arbitrary radii. Lemma 8.2 gives exactly this with n = 3, k = 2. Condition (4) of their Theorem 3.6 is the median property of (0,x,y). The proof of the corollary was not re-derived (refereed; not needed for the sheet).
- The background citations (Gross for the map, Demailly for Lelong numbers) are not used as premises; both facts are proved in the text.

## 9. Repairs

None needed. Cosmetic only: the letter D is used for the lens domain, for D_I = |det B_I|, for the missing volume D_j in (7.7) and for D_0 in Section 8.

## 10. The weakest points and why they hold

1. *Everything rests on S ≥ 1, a limit k → ∞ of an inequality for f_k.* The loss could hide in the enlargement of the domain or in the limit; but only upper bounds of M_{I,k} are needed, the measure is fixed and finite, and the closed set D̄ is used in the limit. Finite-k values were computed separately.
2. *The sphere flux for a non-homogeneous f with N>d.* Two computations (homotopy with Cartan's formula; fibre integration over P^{d−1}) and the numerical test give (πk)^d.
3. *Overlap of the feasible simplices.* If they overlapped on a set of positive measure of X, S could exceed (d!/4^d)|A||A°|. This is excluded by uniqueness of the maximizer plus Lemma 5.2, and by the pointwise numerical test.
4. *Exact constant.* It needs the density of Im F(e^{iθ}) to be exactly 1/2; this is the one-line computation in 4.1.
5. *(Equality only.) Degenerate limits of feasible bases.* Boundedness of Y_k comes from the polar sandwich, not from the bases, so dependence of the limit rows is harmless.

## 11. Provenance and reception

Manuscript without named human authors; automated assistance disclosed by the authors. One version. A machine-checked formalization accompanies it; it was not used here in any way. The curator is not an author.

State of 21 December 2026 (three arXiv title and abstract searches on "Mahler", six more on related terms, seven web searches): **no objection, erratum or withdrawal found; no published complete human check found.**

- *Expository.* R. Assouline had public notes on the whole proof (October 2026), which said that he had not completely verified it; the page is no longer online (HTTP 404), no reason is given, and no objection of his is known. E. Kienzle illustrates a related symplectic manuscript and says that he did not check the details. V. Ramos (seminar talk, 29 October 2026, a simple symplectic proof for unconditional bodies) says that he had not checked all details. B. Grechuk (web note, 2 December 2026) and an online encyclopedia (entry of 16 December 2026) report the theorem as proved, without a check of their own. G. Kalai (blog, 7 October 2026): the results still need to be verified by human mathematicians.
- *Citing papers.* M. Winter, arXiv:2610.09990 ("Assuming this solution is correct", Kalai's flag conjecture follows); Y. Lian, F. Xue, arXiv:2610.34396 (Makai's inequality in dimension n from the symmetric theorem in dimension n+1; stated as implications); H. Li, Y. Wan, Y. Zhang, arXiv:2612.28784 (17 December 2026: preprints "reported proofs"); D. M. Jimenez Cuevas, arXiv:2612.27953 ("currently undergoing community verification").

## 12. Proposed text for the sheet

> **Literature status:** SOLVED (preprint). The answer is yes: for every n ≥ 1 and every origin-symmetric convex body K ⊂ R^n, |K||K°| ≥ 4^n/n!, with equality exactly for the invertible linear images of Hanner polytopes [SM26, Theorem 1.1]. The source is an unrefereed manuscript without named human authors (22 September 2026, public since 6 October 2026, version 1, 26 pages); automated assistance disclosed by the authors. Its proof is complete and human-readable; proof checked independently twice by this project (December 2026), no gap. The status does not rest on the machine-checked formalization that also exists.
> Idea: a conformal map F of the disk onto a convex lens for which Im F(e^{iθ}) is uniform on [−1,1]; a lower bound for the mass of the powers (F^{-1}(b_jz))^k at their zero (Lelong number); as k → ∞ this gives 4^d/d! ≤ ∫_A|Σ_X|dX with Σ_X ⊂ A° for every symmetric polytope A. The equality cases also use a theorem of Hansen and Lima [HL81].

Bibliography:

- [SM26] *The symmetric Mahler conjecture and its equality cases*, manuscript without named human authors, September 22, 2026 (public October 6, 2026), version 1, 26 pp., DOI 10.83295/35f2-3xu3.
- [HL81] A. B. Hansen, Å. Lima, *The structure of finite dimensional Banach spaces with the 3.2. intersection property*, Acta Math. **146** (1981), 1-23, DOI 10.1007/BF02392457.

## 13. Comparison with the first report (opened after the verdict)

Report A reaches the same verdict for every statement; there is no contradiction. Both readers re-derived the lens, the mass lemma, S ≥ 1, the simplex identity and the equality part independently, and the constants, limits and null sets are treated in the same way. Both name the same weak points. Differences:

- *Only here:* the argument-principle proof of univalence, the second computation of the sphere flux over P^{d−1}, the high-precision test near the square with its asymptotic constant, the search for a counterexample.
- *Only in A:* the disc instead of the lens as a test (S = 1 exactly); a direct proof of Corollary 1.2; and a **second derivation of the inequality** (its Section 5) that avoids Lemma 5.2 and the count of simplices. I checked the last two.
  - *Second derivation: correct.* With J_k(v,t) = ∫_0^v k²|g|^{2k−2}|g′|²dv′ and Φ_k = Σ_jJ_k(b_jY,b_jX)b_j one has dd^cτ_k = Σ_idΦ_{k,i}∧dX_i, and Y ↦ Φ_k is the gradient of a convex function, so the mass is ∫_A|Φ_k(X,·)|dX. The identity k²|g|^{2k−2}|g′|² = (k/2)∂_v|g|^{2k}·(π²/8)/Re arctan g gives J_k ≤ (πk/4)(1+ε)|g|^{2k}+ε away from the ends of the lens, hence Φ_k ∈ ((πk/4)(1+ε)+mε)A° on {τ_k<1}; the ends contribute o(1)·k^d as δ → 0. Dividing by (πk/4)^d gives 4^d/d! ≤ |A||A°|. My numerical check: J_k/((πk/4)|g|^{2k}) = 1.0005, 1.0007, 1.0016 at k = 640 for t = 0, 0.4, 0.8.
  - *Corollary 1.2: correct.* For even φ with φ(0) = 0 apply Theorem 1.1 to {(x,s) ∈ R^{n+m} : ‖s‖_1 ≤ 1−φ(x)/m}; its volume (2^m/m!)∫(1−φ/m)_+^m is at most (2^m/m!)∫e^{−φ}, that of the polar is at most (2^m m^{−n})(∫e^{−φ*}+o(1)) (reverse Fatou; the domination comes from the bound for φ near 0), and 4^{n+m}/(n+m)!·m!m^n/4^m → 4^n.
- A's remark that Σ_X need not be convex for d ≥ 3 agrees with my picture of Σ_X as a union over the normal cones of L_X. The proof does not use convexity.

With this second complete reading the condition of the status policy (two independent complete readings, no gap) is met. N106 was recorded as SOLVED (preprint) on 21 December 2026, 23:30 PT.
