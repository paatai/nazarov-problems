Curated by Paata Ivanisvili

# Hostile audit A of `targets/boundary-sign-change-lipschitz/constructor_A.md`

- **Audited file:** `constructor_A.md`, md5 `759292be1303be7dc7b22bdd0e528a74` (03:59 PT, 22 December 2026). Statements: `blind_statements_A.md`, md5 `2559ddee7d9a246b6f5fe70bbc8f3df6`.
- **Time (PT):** Tuesday 22 December 2026, 04:00–04:22.
- **Addendum of the constructor:** `constructor_A2.md`, md5 `081b18f4971f6f12c4c12e80280e79fa` (04:17 PT), read after Sections 1–9 were written: **VALID**; it states the same consequence as Section 5. (Its last sentence refers to another target and was not checked here.)
- **Not opened:** any blind reconstruction of this target.
- **Code (evidence only):** `code_audit_A/one_generation.py`, output `one_generation.out`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 2.1, 2.2, 2.4, 3.1, Corollary 2.3 | **VALID** |
| Proposition 4.1 (one generation of bumps), with the connectedness of the arc near its end points | **VALID** |
| Section 5.1–5.3 (iteration, limit curve, measure) | **VALID** |
| **Theorem 1** (Lipschitz constant ≤ τ, dimension ≥ d − 2 + cτ²) | **VALID** |
| **Theorem 2** (C¹ with modulus ω, ∫ω²dr/r = ∞, not σ-finite) | **VALID** |
| The two quoted results (Q1), (Q2) | quoted correctly; verified in this project; (Q2) is needed only for one fixed degree and then has a proof of a few lines (Section 4) |
| First sentence of the question of Gallegos | answered: **no** for d ≥ 3 |
| Novelty | **new as far as we can tell**; credits have to be added (Section 6) |

No mathematical fix is required. Six fixes of the text are listed in Section 7. One consequence that `constructor_A.md` does not mention: Theorem 2 also answers the **second** question in the same list (rectifiability), with "no", even for C¹ domains (Section 5).

## 2. The question in the source

Read: J. M. Gallegos, arXiv:2201.12307v3, Introduction, Theorem 1.1, "Further questions" and Section 2.

- *The set.* 𝒮′_Σ(u) = {x ∈ Σ : u^{-1}({0}) ∩ B(x,r) ∩ Ω ≠ ∅ for all r > 0}. This is 𝒵(h) of the target, without the restriction to B_{1/4}. It consists of boundary points; the zeros are interior zeros. 
- *The standing hypotheses.* Ω is a Lipschitz domain, Σ = B ∩ ∂Ω for a ball B centred on ∂Ω, Σ is a Lipschitz graph with slope τ < τ₀, u ≢ 0 is continuous on the closure and vanishes on all of Σ, div(A∇u) = 0. The example has A = I, h = 0 on all of S_f, h ≢ 0.
- *The question.* "Is it true that dim_M 𝒮′_Σ(u) ∩ K is at most d − 2 for any compact K ⊂ Σ (ε₁ ≡ 1)?" The upper Minkowski dimension is at least the Hausdorff dimension, so Theorem 1 is more than enough. For a formal match take p₀ in the support of μ, B = B(p₀,½) and K = S_f ∩ closure of B(p₀,¼): the measure μ restricted to K satisfies the same bound (5.3), so dim 𝒵(h) ∩ K ≥ d − 2 + cτ².
- *Small constants.* τ₀ in the source is "some positive constant depending only on d and the ellipticity". Theorem 1 gives examples for every τ > 0. So the bound d − 2 is false for every choice of τ₀. For d = 2 the set is finite [G, Theorem 1.1], so there the answer is yes; the content is d ≥ 3.
- The question is still listed as open in the thesis of Gallegos (2025), and it is not mentioned in the survey of Kenig and Zhao (La Matematica 5 (2026), no. 34).

*No conflict with known theorems.* Tolsa (C¹ or small constant): the set where the normal derivative vanishes has surface measure 0. Gallegos and Cai: dimension ≤ d − 1 − ε₁ (Cai: quasiconvex Lipschitz domains; the domains of Theorem 1 with constant heights τσ_k are not quasiconvex with one modulus, because at the top of a bump of the k-th generation the graph falls by about τσ_k at the distance σ_k). McCurdy: convex domains; bumps are not convex. Kenig–Zhao: C^{1,Dini} domains; if ∫ω²dr/r = ∞ and ω is bounded, then ∫ω dr/r = ∞. The verified upper bounds of this project (d − 2 for C¹, d − 2 + ε(d,τ) for constant τ) are compatible with both theorems.

## 3. The proof, step by step

Everything was derived again. I list what was checked beyond reading.

**Lemma 2.1.** (a) y = (p₁ ± 2^{-9}, p₂, 2^{-9}) lies in B(p,2^{-8}) ∩ Ω_f because 0 ≤ p₃ ≤ τ. (b) ∫(p₁+x₁)²x₃² = αp₁²r⁵ + βr⁷, index at most 7 log 2, and 8 log 2 − 7 log 2 = 0.69 > ½; B(p,64·2^{-8}) ⊂ B₁. (c) from (b), sub-mean value for h² and H ≤ Cr³M². Constants do not depend on f.

**Lemma 2.2.** Both cases of the compactness argument are complete: the growth exponent 5/2 makes the limit a polynomial of degree ≤ 2, oddness leaves αx₃ + βx₃(e·x′), and the lower exponent 3/2 gives α = 0. In the second part, with ρ = E/K: the error terms are ≤ 2δar² ≤ 2aρE/K and a|x₃(e·x′)| ≤ 4aρE/K, against the main part aE|x₃|; so the index at q is 5 log 2 + O(1/K) + O(τ) < 6 log 2.

**Corollary 2.3.** C₂/δ′ ≤ (20δ′)^{-5/4} holds for small δ′; the centres stay in {|p′| ≤ 3/8}.

**Lemma 2.4.** A R² ≥ cM_R follows from the upper growth bound with exponent 5/2 < 3; P₁ = 0 from the lower one. The characterization of Z(f) on flat parts by ∂₃h = 0 is correct (a positive harmonic function in the half-space with zero boundary values is a multiple of y₃).

**Lemma 3.1.** Kelvin transform of the cone function; 1 + ν ≥ 15/8.

**Proposition 4.1.**
- *Connectedness of Γ ∩ B′(p,c₃σ′) (the repaired point).* The components of Γ^{-1}(B′(p,c₃σ′)) are relatively open intervals, and each is mapped monotonically into the open arc J_p. A component without an end point of the parameter interval would cover J_p, and there would be no second one. So two components contain the two end points of Γ, and both end points lie in B′(p,c₃σ′), at a distance < 2c₃σ′ < σ′. This contradicts the hypothesis. The hypothesis is checked in 5.1 (distance ≥ 0.38). Correct.
- *Disjoint discs.* |q_i − q_j| ≤ 3.5σ against 4σ/√1.01. Here the connectedness is used, correctly.
- *4.2.* h on the bump 𝔟_i is ≤ Cτρ_iAσ²: growth 5/2 at p, decay 3/2 at q_i. Harmonic measure ≤ C_Lρ_i^{-22/8}. Number of bumps ≤ Cρ^{5/4}, also for ρσ > c₃σ′ (Corollary 2.3 and at most C/s bumps in each ball of radius c₃σ′/8; s^{1/4} ≤ 1). The exponents add up to 1 − 11/4 + 5/4 = −1/2. For D_i > 2^{-10} the ratio M(q_i,σ)/M(p,σ) ≤ C/σ ≤ Cρ_i. Correct, and uniform in the generation.
- *4.3.* Order of the limits: L′ is fixed first, then τ₀, s → 0 and L₁ → ∞, then L′ → ∞. |W″| ≤ C_LL′^{-1/2} for all examples, |W′| ≤ 3 for small s, and a bounded harmonic function in the half-space is determined by its boundary values. The constants K and c₅ do not enter. Sign and phase of g(0,X₂) = −ψ(X₂ + t_p/σ) checked.
- *4.4.* Curvature: in the coordinates X the curvature of Γ is ≤ Kτ′s ≤ Kc₅τ, and the change is ≤ C₈τ with C₈ independent of K, c₅; so K = 2C₈ closes the induction. n′ = (1 − κn)m′(0) is exact. |κn| ≤ KC₄sτ′τ ≤ KC₄c₅τ².
- *4.5.* √(α² + β²) ≥ α + β²/4 for 0 ≤ α ≤ 3/2, |β| ≤ 1. The loss KC₄c₅τ² ≤ c₆τ²/32 against the gain c₆τ²/16. The parts of length L₁σ at the ends, where (4.3) is not known, cost length only through |κn| and are excluded by (2L₁+4)s₀ ≤ a/2. Correct also for subarcs at the ends of Γ.

**Section 5.**
- *Graph and Lipschitz constant.* The supports of the b_k are pairwise disjoint and b_k ≥ 0, so f = sup b_k has Lipschitz constant sup τ_k.
- *Survival of the sign changes.* Lemma 2.2 with δ = 1/16 holds for h_{f_j} at p_j for **all** scales r ≤ 2^{-9}, with constants independent of j, and |h_f − h_{f_j}| ≤ Cσ_{j+1}^α. So the values ±cr^{5/2} at the two points at height r/2 pass to the limit. Correct.
- *The measure.* Mass of a piece = mass of its image, in all later generations. (5.3): r + (c₃/8)σ_k + 2aσ_k ≤ 7.5r; 18r ≤ 0.9c₃σ_{k−1}; length ≤ 20r on Γ_{k−1}, ≤ 40r on Γ_k. For the passage to the weak limit the discs have to be open.
- *Dimension.* s_* does not depend on τ. So D − 1 = log(1 + c₇τ²)/log(1/s_*) is of the order τ², not τ. The first order effect only moves the curve.
- *Theorem 2.* Existence of j_k; Σ_{j_{k−1} ≤ j < j_k}ω_j² ≤ Cω_{j_{k−1}}²; so Στ_k² = ∞. The jumps j_k − j_{k−1} may be unbounded; Proposition 4.1 holds for every s ≤ s₀, so this does no harm. Modulus: at most two terms are different from 0, 2(2 + C₉)c_* = 1. f is C¹ also on Γ_∞, because 0 ≤ f ≤ 2τ_k dist(·,Γ_∞) on supp b_k.
- *Not σ-finite.* μ(E) = 0 for every Borel set E ⊂ Γ_∞ with finite ℋ¹ measure, since μ(B(x,r)) ≤ ε(r)r. Correct.

**Section 6.** h(x,z,y_d) = h₃(x,y_d) is defined and continuous on the closure, since |(x,y_d)| ≤ |y|. Product measure: correct.

## 4. The two quoted results

(Q1) is Lemma 2.2 of `boundary-singular-set-dimension/constructor_A.md` for d = 3, (Q2) is Lemma 4 of `boundary-doubling-modulus/constructor_A.md` for d = 3, k = 2. Hypotheses and numbers agree ((d+3) log 2 = 6 log 2; μ₂ = (2·2+1+3) log 2 = 8 log 2; the c₁ of (Q2) is the constant c₁(3)/(1+μ₂) of Lemma 4). Both targets have a positive hostile audit and a positive blind reconstruction (`AUDIT.md` there), and no erratum concerns these lemmas. I read the proof of Lemma 2.2 (with Lemma 2.1 there) again: correct.

*The target does not depend on the hard part of Lemma 4.* There the point is uniformity in the degree k. Here k = 2 is fixed, and then a compactness argument is enough:

> **Lemma.** Let d ≥ 2, k ≥ 1, μ = (2k+1+d) log 2. There is τ_* = τ_*(d,k) > 0 such that: if D is τ_*-flat in B(p,64r₀), u ∈ C(D̄), u ≢ 0, is harmonic in D, u = 0 on ∂D ∩ B(p,64r₀) and N_u(p,r₀) ≤ μ − ½, then N_u(p,2^{-i}r₀) ≤ μ for all i ≥ 0.

*Proof.* Otherwise there are counterexamples u_j with τ_j → 0; let i_j ≥ 1 be the least i with N(p_j,2^{-i}r_j) > μ. Rescale so that p_j = 0, 2^{-i_j}r_j = 1 and H_{u_j}(0,2) = 1. Then H_{u_j}(0,1) < e^{-μ} and H_{u_j}(0,2^{l+1}) ≤ e^{lμ} for 1 ≤ l ≤ i_j. For a subsequence i_j is constant, = i, or i_j → ∞, and u_j → v locally uniformly in B(0,2^{i+1}), respectively in ℝ^d; v is harmonic in the upper half and 0 in the lower half, H_v(2) = 1 and H_v(1) ≤ e^{-μ}, so N_v(0,1) ≥ μ. By odd reflection H_v(s) = Σ_{m≥1}b_ms^{2m+d}, b_m ≥ 0. If i_j → ∞, then H_v(2^{l+1}) ≤ 2^{l(2k+1+d)} for all l, so b_m = 0 for m > k and N_v(0,1) ≤ (2k+d) log 2 < μ. If i_j = i, then Fatou's lemma gives N_v(0,2^i) ≤ μ − ½, and N_v(0,·) is nondecreasing since log H_v(e^t) is convex; so N_v(0,1) ≤ μ − ½. Both are contradictions. □

## 5. A further consequence

**Corollary (rectifiability).** *In the situation of Theorem 2 the set 𝒵(h) is not (d−2)-rectifiable; in particular there are such examples with f ∈ C¹.* If ℋ^{d−2}(𝒵(h) ∖ ∪_if_i(ℝ^{d−2})) = 0 with countably many Lipschitz maps f_i, then 𝒵(h) would be of σ-finite ℋ^{d−2} measure. The same holds in the situation of Theorem 1, where the dimension is larger than d − 2. This answers the second item of the list of Gallegos: "Is the set 𝒮′_Σ(u) (d−2)-rectifiable?" The answer is no for d ≥ 3, for every positive bound for the Lipschitz constant and also in C¹ domains.

## 6. Novelty and credits

*Searched (22 December 2026, 04:05–04:20 PT):* arXiv (13 queries: singular set, sign, nodal set, doubling index, critical set, unique continuation with boundary, Lipschitz, C¹, Dini, square Dini, rectifiable), titles and abstracts of all works listed on hexagonmath.org under analysis of PDEs, classical analysis and complex variables (718), the complete lists of World Research State, Crossref (3 queries), zbMATH (3), DataCite (3), web (3), the three works that cite [G] in one citation index (Cai; two papers of Kenig and Zhao; two other indices refused the queries), the thesis of Gallegos (2025), the survey of Kenig and Zhao (2026). No answer to the first or second question of [G] for d ≥ 3 and no example with ℋ^{d−2}(𝒵(h)) = ∞ was found. **New as far as we can tell:** Theorems 1 and 2, the corollary of Section 5.

*Credits that are missing.* The quadratic effect is classical in related problems, and this should be said:
1. *Quasicircles.* There are k-quasicircles of Hausdorff dimension ≥ 1 + ck² (J. Becker, Ch. Pommerenke, Ann. Acad. Sci. Fenn. Ser. A I Math. 12 (1987), 329–333), and the dimension is at most 1 + k² (S. Smirnov, Acta Math. 205 (2010), 189–197). In the plane the zero set of a solution of div(A∇u) = 0 with |A − I| small is, near a zero of order one, a quasiconformal image of a segment, and all quasicircles with small k occur in this way; so this is the interior analogue for nodal lines.
2. *Square Dini condition* as the condition for finite length or measure of curves and surfaces: J. M. Anderson, J. Becker, F. D. Lesley, *On the boundary correspondence of asymptotically conformal automorphisms*, J. London Math. Soc. (2) 38 (1988), 453–462; T. Toro, *Geometric conditions and existence of bi-Lipschitz parameterizations*, Duke Math. J. 77 (1995), 193–227; M. Badger, J. T. Gill, S. Rohde, T. Toro, *Quasisymmetry and rectifiability of quasispheres*, Trans. Amer. Math. Soc. 366 (2014), 1413–1431.
3. *Nodal sets with infinite measure in the interior.* W. Jiang, J. Wang, arXiv:2609.17224 (September 2026), Proposition A.1: in the plane there are continuous coefficients and a solution with bounded doubling index whose nodal set has infinite length; the proof uses an asymptotically conformal quasicircle of infinite length. The mechanism (small deviations that are not square summable) is the same; the statement concerns the nodal line in the interior, not a set of codimension two at the boundary.

What is new is that the boundary of the domain can produce such a curve as the set where h changes sign, with estimates that are uniform in the generation.

## 7. Fixes (text only)

1. **Header and Section 7:** add the corollary of Section 5 (second question of the list of [G]).
2. **Section 8:** add the credits 1–3 of Section 6.
3. **Section 1, (Q2):** say that c₁ is not the constant c₁(d) of the quoted Lemma 4 (there the condition is τ(1+μ_k) ≤ c₁(d)); optional: the short proof of Section 4.
4. **5.3:** B′(x,r) is the open disc (used for μ(B′) ≤ lim inf μ_j(B′)).
5. **Header:** the answer "no" is for d ≥ 3; for d = 2 the set is finite [G, Theorem 1.1].
6. **References:** [G]: no. 4, Paper No. 113. [KZ1]: no. 1, 1–88. [KZ2] is published: Adv. Nonlinear Stud. 23 (2023), no. 1, 20220058. arXiv:2402.08881: Trans. Amer. Math. Soc. 378 (2025), no. 5, 3721–3754. In 7.2 "the larger set" is to be read for general domains; for C^{1,Dini} domains the two sets agree on the boundary [G, Proposition 1.9].

## 8. Numerical test (evidence only)

`one_generation.py` solves the problem of one row of bumps (period 4) above the half-space for the profile η with largest slope 1, by the expansion in τ up to order 7. The error is controlled on the true boundary: 4·10^{-10} for τ = 0.1 and 1.4·10^{-6} for τ = 0.3, against data of size 2·10^{-2} and 5·10^{-2}. Results: the first Fourier coefficient of ψ is positive (1.0·10^{-4}), c₆ = 5.4·10^{-8}; the nodal curve is τψ(X₂) + O(τ²) with a constant 7·10^{-4}; the gain of length per period, divided by τ²c₆/2, is 1.15, 1.53, 3.7 for τ = 0.1, 0.3, 1 and tends to 1 as τ → 0. The gain is of second order, as claimed.

## 9. Accepted wording for the sheet

> *(d ≥ 3.) There are c, τ₀ > 0, depending only on d, such that for every τ ≤ τ₀ there are a domain above the graph of a function with Lipschitz constant at most τ and a harmonic function h ≢ 0, zero on the graph, for which the set 𝒵(h) of the boundary points near which h changes sign has Hausdorff dimension at least d − 2 + cτ². So the bound d − 2, which is true for C¹ domains, is false for Lipschitz domains, however small the constant is. This answers a question of Gallegos (no).*
>
> *Let ω be a modulus of continuity, ω(r)/r nonincreasing, with ∫₀¹ω(r)²dr/r = ∞. Then there are such examples with f ∈ C¹, |∇f| as small as we like and ∇f with modulus of continuity ω, for which 𝒵(h) is not of σ-finite (d−2)-dimensional Hausdorff measure. In particular 𝒵(h) need not be (d−2)-rectifiable, even in C¹ domains; this answers a second question of Gallegos (no).*
>
> *New as far as we can tell.*
