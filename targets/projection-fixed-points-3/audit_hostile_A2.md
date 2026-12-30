Curated by Paata Ivanisvili

# N108, second part (constructor_A2.md): hostile audit

**Status: final, 29 December 2026, 22:47 PT.** Text under audit: `targets/projection-fixed-points-3/constructor_A2.md`, md5 5db3b0176fa404b56ed0f73ac58f37c3. I did not open any file named n108_A2_blind*. One automated reader; every proof below was recomputed by hand, a few formulas also numerically (Section 4).

**Overall: VALID WITH FIXES.** The main results (Claims 7 and 8) are correct, and every missing step can be closed by one or two sentences. One sentence is false as worded: part (ii) of the sheet text (FIX 7(a)); Claim 7 itself is stated correctly. The fixes are listed in Section 2 with exact text.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Claim 1 (duality) | VALID |
| Claim 2 (sufficient conditions, as implications) | VALID |
| Claim 3 (Theorem R), including the case E₁ = E₂ | VALID |
| Claim 4 (mean of sections) | VALID |
| Claim 5 (a), (b) | VALID |
| Claim 5 (c) | VALID WITH FIX 2 (f_K must be differentiable) |
| Claim 6 | VALID |
| Formula (9.1), regularity of h_{K_s} in s, Lemma 9.1 | VALID |
| Claim 7 | VALID WITH FIX 1 (one missing sentence) |
| Corollary 7a | VALID (credit, FIX 8) |
| Claim 8 | VALID |
| Local version [conditional on Abas 2026] | VALID (one sentence, FIX 1) |
| Short proof for bodies of revolution | VALID and complete |
| Corollary 9 [conditional on Abas 2026] | VALID WITH FIX 3 (wrong source for the isolation of ellipsoids) |
| Claim 10 and the example | VALID WITH FIX 4 (hypotheses, one missing line) |
| Second variation for a graph | VALID; FIX 5 (range of α) |
| Formula for the second derivative of the volume under "Failed", (i) | VALID (derived again) |
| Section 10, (a)–(c) | VALID; FIX 6 for the text around them |
| Section 10, (d), (e) | formulas confirmed numerically, not derived again |
| Section 11 (sheet text) | VALID WITH FIX 7: (ii) is false as worded, correct as meant |

Not checked: the tables of Section 5 (only the formula for the second variation at the ball, which is correct), the search for other solutions, Section 6 except items 1, 2, 6. Nothing of this is used in a proof.

## 2. Fixes (exact text)

**FIX 1 (Claim 7).** "The normals X_{t₀} of K_{t₀} cover all directions except ±a" is not proved. Replace by: "For fixed ω the numbers X₁ = −∂_sh_{K_s}(ω) and X₁′ = −∂_sh_{K′_s}(ω) are continuous and strictly increasing in s and tend to ±∞ for s → ±h, because ∂K and ∂K′ have a unique normal at their highest and lowest points. The same holds for X₁+t₀(X₁′−X₁). So X_{t₀} takes every direction except ±a exactly once, and v is a continuous function of X_{t₀}." After "as d ≥ 3 it is linear" add: "(let ℓ be the linear function that agrees with v on one hyperplane G ∌ a and at one point X₀ ∉ G ∪ ℝa; then v = ℓ at every X with a ∉ span(X,X₀), and these X are dense)".
*Local version:* add "(h_K(a) = h_{K′}(a) follows: otherwise the sections of one body would shrink to a point at a height where those of the other do not)".

**FIX 2 (Claim 5(c)).** The proof uses ∇f_K, but K ∈ 𝒦_+ gives only a continuous f_K. Add: "A solution in 𝒦_+^3 has f_K ∈ C^∞. Indeed the entries of D²h_{ΠK} on n^⊥ are Funk transforms of the functions x_ix_jf_K; the Funk transform maps H^σ(S²) into H^{σ+1/2}(S²), and H^σ∩L^∞ is an algebra. So f_K ∈ H^σ∩L^∞ gives f_{ΠK} ∈ H^{σ+1/2}∩L^∞ and f_K = c^{−2}f_{Π(ΠK)} ∈ H^{σ+1}∩L^∞; start with σ = 0."

**FIX 3 (Corollary 9).** Saroglou–Zvavitch 2017 (Theorem 1.1) needs a density close to a constant in L^∞ after a linear map, Ivaki 2018 needs closeness in C². Corollary B gives only convergence K_j → B in the Hausdorff metric. Replace the last sentence by: "But the ellipsoids are isolated among the solutions in the Banach–Mazur distance (sheet N108, ninth pass, d = 3, no regularity assumed; also Abas, second preprint, Corollary 2)." With this the proof is complete. An infinite symmetry group is covered by the same argument, since it contains all rotations about an axis.

**FIX 4 (Claim 10).** In the statement: "differentiable at K and N with respect to the C²-norm of the support functions, DF(K)[g] = V(K,g,α) with an even α ∈ C²". In the proof, after "Λα = α": "V(K,K,α) = DF(K)[h_K] = 0 by dilation invariance, and Λh_K = 4h_K; since Λ is symmetric, it maps {V(K,K,g) = 0} into itself. So on this space the kernel of the second variation is exactly {Λg = g}, without a multiplier, and α lies in it."

**FIX 5 (second variation for a graph).** Add the range "s ∈ ℝ, α ∈ [0,2π)", and "V bounded with compact support in D (or: if the integrals converge absolutely)". The text gives no proof. A proof: |ΠK| = (4/3)∫_{D³}|D₀|dp³ with D₀ = [W₂−W₁,W₃−W₁], so |D₀|″ = sgn(D₀)D₀″+2δ(D₀)D₀′². On a line {⟨W,ω⟩ = s} one has D₀′ = ±det(1,w′_i,v_i), and the Blaschke–Petkantschin formula turns the δ-term into 8∬det Gram. The sgn-term is 8∫sgn(D₀)[V₁,V₂]dp³. With the angles θ_i of W_i−W₃, φ_i of V_i, Δ = θ₂−θ₁, the two other terms of the formula are 8∫sgn(sin Δ)|V₁||V₂|{sin(φ₁+φ₂−2θ₂)+sin(φ₂−φ₁)} and 8∫|sin Δ||V₁||V₂|cos(θ₁+θ₂−φ₁−φ₂); after symmetrization in 1,2 everything cancels except 8∫sgn(D₀)[V₁,V₂].

**FIX 6 (Section 10).** "a body K ∈ 𝒦_+^d whose sections …" → "a solution K ∈ 𝒦_+^d whose sections …" (for a general K ∈ 𝒦_+ the boundary need not be of class C², and Dupin's indicatrix need not exist). "So the convexity implies" → "So this strict form of the convexity implies": convexity alone gives only that |ΠK_t| is constant.

**FIX 7 (sheet text).**
(a) Theorem (ii). K and its image under (q,s) ↦ (q,2s) have the same sections parallel to H up to translations, and both are solutions, but no shear maps one to the other. Replace the first sentence by: "Let $K'$ be a second solution of this kind and $H$ a hyperplane such that $K'\cap(H+x)$ is a translate of $K\cap(H+x)$ for every $x$."
(b) "they are ellipses" → "they are ellipsoids"; "this would give the same conclusion" → "strict convexity, except for a common linear map of the sections, would give the same conclusion".
(c) "A reduction": "Let $F$ be a differentiable $GL(3)$-invariant functional with $F(\Pi L)\ge F(L)$ for all $L$. Then every solution in $\R^3$ with a continuous positive density of $S_K$ at which the second variation of $|\Pi K|/|K|^2$ vanishes only in the directions of linear maps is a critical point of $F$."
(d) Add to the main steps: "(this is the classical convexity of the volume along shadow systems; for bodies of revolution it is used in the same way in \cite[Section~9]{Aba26a})".

**FIX 8 (credits).** Lemma 9.1: the generating vectors of the zonoid move parallel to a, so convexity is the theorem of Rogers–Shephard and Shephard on shadow systems (Abas says this himself in his Section 9.2). Corollary 7a, last sentence: the step "infinitely many linear symmetries ⇒ body of revolution ⇒ ellipsoid (or cylinder)" is Corollary 9.6 of Abas. Section 7: add the characterizations of ellipsoids by homothetic or elliptic parallel sections (Kubota; Aitchison 1970; Alonso–Martín, Discrete Comput. Geom. 2004).

## 3. The attacked points, one by one

1. **(9.1) and regularity in s.** h_{K_s}(ω) = min_{X₁}(h_K(X₁,ω)−sX₁) for |s| < h. As h_K ∈ C² and ∂²h_K/∂X₁² > 0 for ω ≠ 0, the minimizer is C¹ in (s,ω), so h_{K_s}(ω) is C² in (s,ω) jointly and ∂_sh_{K_s}(ω) = −X₁. The coarea formula gives dσ = |X|dS_{K_s}ds; the poles have no mass because S_K has a density. So (9.1) holds.
2. **Lemma 9.1.** The determinant is affine in t (a∧a = 0). |v_i|·Π_{j≠i}|X^j| is integrable, {det = 0} is a null set because S_K has a density, so the derivative may be taken under the integral; it is c∫v(y)a(y)dm. Correct.
3. **Claim 7.** The mean of convex functions |det_t| is affine, so |det_t| is affine for almost all d-tuples; if some tuple had a strict change of sign in (0,1), so would an open set of tuples, which has positive measure. At a tuple with X^d = Σα_iX^i the derivative at t₀ is (v_d−Σα_iv_i)det(X¹,…,X^{d−1},a). *Case a in the span:* then the last factor is 0 and nothing follows; this case is not needed (density argument in FIX 1). *d ≥ 3* is used exactly there: two vectors span at most a hyperplane. For d = 2 the claim is false, as it must be. *K_t is convex:* correct, and not even needed, since Lemma 9.1 speaks of the measure S_t. The constants c, c′ of K and K′ may differ; both derivatives vanish anyway because ∫ω dS_{K_s} = 0.
4. **Claim 8.** ∂K is C² with positive curvature at the highest point (h_K ∈ C², D²h_K > 0), so the normalized sections converge to {½Q ≤ 1}; since they are dilates of one body C, C is an ellipsoid. Before that τ is linear by Claim 7 for K and its image under −1 on H. Correct.
5. **Bodies of revolution.** With dm = σ dω dq and X = (χ(q),ω), |ΠK| is convex and 1-homogeneous in χ, |K|^{d−1} = const·‖Ξ‖_{1/(d−1)} is concave and 1-homogeneous (reverse Minkowski, strict up to factors for d ≥ 3), and the set of admissible χ (nondecreasing, mean 0) is a convex cone. I recomputed δ|K| = κ_{d−1}σ∫v s dq and δ|ΠK| = c(d−1)κ_{d−1}σ∫v s dq; with |ΠK| = c|K| every solution is critical. A critical point χ₀ satisfies |ΠK|−P₀|K|^{d−1} ≥ 0 everywhere, so K and the ball have the same P, and strictness gives χ_K = λχ_B, a linear image of the ball. All solutions of revolution in 𝒦_+^d are covered. (With a mass at the poles as a second parameter the same argument also covers bodies with flat ends.)
6. **Claim 10.** F(ΠL)−F(L) ≥ 0 near K and near N, with equality at both: legitimate. Symmetry of Λ: V(L,M,Π(X,Y)) = V(X,Y,Π(L,M)). Second variation of log P on {V(K,K,g) = 0}: 6V(K,Λg−g,g)/|K|. Then FIX 4.
7. **Claim 3.** Φ(K)+Φ(ΠK) = 0 is correct for every solution; ±η is allowed since f_{ΠK} > 0; 𝔰, 𝔴 are differentiable because the minimizing ellipsoids are unique. For E₁ = E₂ = B: (R₁−a)(R₂−a) = a²−b, ≥ 0 at an umbilic (S² has no line field), ≤ 0 by Alexandrov–Fenchel; equality forces K homothetic to B since D²h_K > 0. Correct.

## 4. Small numerical tests (one core, seconds; not part of a proof)

| Statement | Result |
|---|---|
| Graph formula, d = 3, a test pair (z,η) with a large g-term (−10.5) | δ-part 0.710 against 0.719; sgn-part 6.300 against 6.283 (Monte Carlo against quadrature) |
| Lemma 9.1 for the ball, v√(1−s²) = s³ | 77.96 against c∫v s dm = 4π⁴/5 = 77.93 |
| Section 10 (d), five random triples | both integrals equal π³F (31.006) up to 7·10⁻⁴ |
| Section 10 (e), the same triples | ratio to finite differences 0.991–1.014 |
| Section 6, item 1 (four generators) | P = 8, both sides of (N) agree for random segments |
| Section 6, item 2 (e_i ± e_j) | 0.41135 and 0.41186, as stated |

## 5. Literature: is Claim 8 known?

I found neither Claim 7 nor Claim 8. (How checked: Abas, list of theorems and all of Section 9 read; Mielke-Sulz, introduction read; the other papers and the web only searched by keywords. So this is not a proof of novelty.) Compared: Abas, first preprint (Theorems 1, 5, 7, all of Section 9, Corollary 9.6: only O(k)×O(l)-symmetry, finite angular degree, infinitely many symmetries); Mielke-Sulz, arXiv:2609.13517 (only bodies of revolution; another proof, by a determinant estimate); Saroglou, arXiv:1409.4347; Saroglou–Zvavitch 2017; Ivaki 2018 (local results); Chen–Feng–Li–Xi–Xu, Petty's inequality in ℝ³ (uses h_{Π²K}(e) ≥ 4|K|h_K(e)R_K(e), i.e. Brunn–Minkowski for the sections orthogonal to e; no classification of solutions). Characterizations of ellipsoids by homothetic parallel sections (Kubota, Aitchison, Alonso–Martín) need at least two directions; one direction is enough here only because of the equation. The wording "new as far as we can tell" is justified. New in Claim 8 is the step "τ is linear"; the rest is Dupin's indicatrix and the known case of revolution.
