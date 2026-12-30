Curated by Paata Ivanisvili

# N027, Propositions G1 to G4 (constructor G): hostile audit

Started 30 December 2026, 00:15 PT. Audited: `targets/a1-weak-type-constant/constructor_G.md` (md5 e0d8ef7b40e60118d8b907c2207f780c), Sections 3 to 6. [T] = `n027_DF_audit_hostile.md`, Section 4, with the fixes of `n027_E_audit_hostile.md`. I am constructor D of this target and hostile auditor of Theorem E; I took no part in G.

## Verdicts

| claim | verdict |
|---|---|
| **G1** (I), (II), (III) imply c = C, g ≤ F_φ, equality in zone a | **VALID** (issues 2, 3 cosmetic) |
| **G2** free boundary equation under the stated regularity | **VALID** |
| **G3** (a) no optimal jump from b ≥ 2QC; (b), (c) g = N for b ≥ B₁ | **VALID** (issues 4, 5 cosmetic) |
| **G4** F_φ violates its own jump inequality | **VALID WITH FIXES**: false if φ′(a) = 0; with the hypothesis φ′(a) < 0 correct (issue 1) |

## 1. Step table

| step | what I recomputed | result |
|---|---|---|
| G1, c ≥ C | (I) at b = a → c | correct |
| G1, use of (II) | in the converse of [T] t = A(b) ∈ supp φ″, the tangent from (b,0) has a slope q_b ∈ [\|φ′(t−)\|,\|φ′(t+)\|], so B(t+) ≤ b ≤ B(t−) and β ≤ b; β < t is harmless, L_t(β) is used only through concavity of g(t,·) | correct |
| G1, conclusion | f = min(g,F_φ) = g in zone b, = F_φ in zone a; f ≥ S; Lemma 1 of F | correct |
| G2, (1), (2) | slopes −σ ≥ −λ−λ′(B−a) in b; since B′ < 0, G₁ is used for a ≤ A(b): v′+σ−(B−a)σ′ ≥ λ in a | correct |
| G2, identity along the curve | by hand and with a computer algebra system (`sym.py`) | correct |
| G2, corner cut | both strict ⇒ both partial derivatives of G₁−G₂ are > 0, so g = min(G₁,G₂); G₃ concave in a and in b near z₀ (∂²G₁/∂a² ≤ 0 and ∂²G₂/∂b² ≤ 0 at z₀, other pure derivatives 0); positivity of G₃+ε−g away from z₀: see 3.1 | correct |
| G2, equation | σ′ = e−λ′, φ′ = −√λ′+e/(2√λ′), σ′+φ′² = e²/(4λ′); e ≤ 0; v″+2σ′−(B−a)σ″ = B′e | correct (also `sym.py`) |
| G3(a), g(z₊) | S\*(0,M) = M/4 for M ≤ 2 (ℓ(m) = 2m, M(b) = b/2 in (2.2) of [A]) and 1−1/M for M ≥ 2; both ≤ 1−1/C; h\*(m,M) ≤ m·S\*(0,M); the case b₊ ≤ 0 | correct |
| G3(a), X_p(z₋) | X_p ≤ Q−1+U(·,1) = N(a,b₋)+a(Q−1)/b₋, b₋ ≥ 2 | correct |
| G3(a), sum | S ≤ N+a[Q/b−1/(2C)−1/(2b₋)] | correct, also for b = 2QC |
| G3(b), s | s(b) ≤ ½ exists; concave in b; ½−Q/b ≤ s ≤ ½−1/b | correct |
| G3(b), B | ℓ_B(b₂) increases in B ≥ b₂ from ½−Q/b₂ to ½; s ≤ ℓ_B on (0,b₂] in both cases | correct |
| G3(b), T | T = (Q/B²)(B−a)(B−b)−(½−Q/B)(b−a) for b ≤ B; C¹ at b = B; slopes at the diagonal: difference 1−2Q/B ≥ 0; at a = 0: ℓ_B ≤ ½ | biconcave, correct |
| G3(b), end | f = min(g,T) ≥ S: g ≤ T for b ≤ b₂; S < N ≤ T for b > b₂ | correct |
| consequence (1) | λ_φ(b) = Λ(A,b) ≤ Λ(0,b) = ½−Q/b, so F_φ ≥ N in zone a | correct: (III) holds for b ≥ 2QC |
| G4 | F(z₊) = φ(a)², P = κφ²; (α,b₋) is in zone b for α < a (B decreases); condition ⇔ P > (φ−qu)² | correct if q > 0 |

## 2. Issues

**1 (to be fixed). G4 is false at points with φ′(a) = 0.** A concave nonincreasing φ may be constant at the beginning. Example: φ = √Q on [0,t₁], φ′ = −1/(2√Q) on [t₁,c], c = t₁+2Q, t₁ > 2; all hypotheses hold. For 2 ≤ a < t₁ we have F_φ(a,b) = Q−(b−a)/2 for all b ≥ a, the largest value that X_p[F_φ] can have; so there is equality and no violation (confirmed on a grid, `testg.py`). In the proof u < φ(a)/q has no meaning for q = 0. Replace "and let a ∈ [2,c) be a point where φ is differentiable" by:

> *and let a ∈ [2,c) be a point where φ is differentiable and φ′(a) < 0 (there are such points: φ is concave, φ(c) = 0 and φ is not constant on [2,c]).*

With this the consequence "for every such φ, F_φ violates its own jump inequality" is correct. For φ ∈ 𝒫_Q all slopes are < 0 and nothing changes.

**2 (cosmetic). G1: F_φ for a general concave φ.** Lemma 3 of F is stated for polygons. Add:

> *For concave φ zone b is {a ≤ b ≤ B(a), a < c}, zone a is {b ≥ c, A(b) ≤ a ≤ b}, A(b) the largest maximum point of φ(a)/(b−a). F_φ is the pointwise limit of the functions F of the inscribed polygons on [0,c−η], continued from the last vertex with the slope σ/φ (their zeros tend to c); so F_φ is biconcave by Lemma 3.*

**3 (cosmetic). G1 rests on the converse in [T];** quote it with the line on λ′(b) = q_b² (issue 2 of `n027_E_audit_hostile.md`).

**4 (cosmetic). G3(a), "By Lemma 2(a) a jump … is vertical, a < C, b₊ < C".** Lemma 2(a) is for coordinates ≥ 0. Add: *if the other coordinate is negative, then g(z₊) = Q−|x₊| < Q−b/2 ≤ 0 for a horizontal jump, and g(z₊) < Q−a/2 ≤ 0 for a vertical one with a ≥ C, since C ≥ 2Q.*

**5 (cosmetic). G3(a), strictness.** S is a supremum. Add: *g(z₊) > 0 forces b₊ > −2Q, so b₋ < 2b+2Q and S(a,b) ≤ N(a,b)−a/(4(b+Q)).* The bound of X_p needs no U\*: ∂_sU ≤ 1 gives X_p ≤ X_1 = Q−1+U(·,1).

## 3. Points that decide the validity

**3.1. G2, the cut corner.** Put x = a−a₀, y = b−b₀ and let r be the distance from the curve. ½(G₁+G₂)−min(G₁,G₂) = ½|G₁−G₂| ≥ c₁r. On the curve xy ≤ −c₂|(x,y)|², because B′ < 0; hence −Kxy−δ|(x,y)|² ≥ (Kc₂−δ)|(x,y)|²−C₂K·r·|(x,y)| off the curve. The sum is ≥ (Kc₂−δ)|(x,y)|²+r(c₁−C₂K|(x,y)|) > 0 for 0 < |(x,y)| < c₁/(C₂K), if Kc₂ > δ. So first δ, then K, then the size of the neighbourhood, then ε. The order is consistent, and min(g,G₃) = g near the edge of the neighbourhood.
**3.2. G3(b)** uses only the germ s of g at a = 0 and no information on jumps for C ≤ b ≤ 2QC: there f = g ≥ S. This is why the exact form of g far out does not help for (III).
**3.3. G4** uses F_φ only at the points (α,b₋), α ≤ a, of zone b and at the diagonal. So it also shows that g ≠ F_φ somewhere in zone b, as stated.

## 4. Tests (one core)

`sym.py`: all identities of G2, G3, G4. `testg.py`: on my own grid values g = N up to 5·10⁻¹⁵ for b ≥ 4.5 (Q = 1.5) and b ≥ 7.2 (Q = 2), and g > N by 4·10⁻⁵ at b = 6.9 (Q = 2); this agrees with G's 7.15. G4: for linear φ the violation is 0.05 to 0.06 (Q = 2, a = 2); for the φ of issue 1 it is 0.05 to 0.08 at a = 5 > t₁ = 4 and exactly 0 at a = 2.5.

## 5. The question of the sheet; novelty

G1 says precisely what is missing for "one concave function describes C(Q) and g above the jumps": (I), (II) and (III) for a < C, C ≤ b ≤ 2QC. G3 is an exact new piece of B_Q (g for large b). G4 shows that φ cannot be found from F_φ alone. None of them is an equation for C(Q). 

Novelty: a short search (two queries, 30 December) finds only results on the order of the constant for large Q (upper bound Q log Q by Lerner, Ombrosi and Pérez; lower bounds by Nazarov, Reznikov, Vasyunin and Volberg, then Q log Q by Ivanisvili and Volberg), nothing on the exact constant for fixed Q. The free boundary technique of G2 is standard; G1, G3, G4 look new for this problem.

Not audited: Sections 1, 2, 7, the programs of G, consequences (2), (3) of G3.

## 6. The open point (III): reductions H1 to H4 (own work, nobody has checked them), no proof

Notation: P = p(Q−1), κ = 1−1/Q, X_P the level function with the value P on the diagonal (0 ≤ P ≤ Q−1), X_P := g for P < 0.

**H1 (radial convexity).** *(ρ,P) ↦ X_P(ρz) is convex on (0,∞)×(−∞,Q−1] for every z; in particular ρ ↦ g(ρz) is convex. For all z₊, z₋ the function T(ρ) = ½g(ρz₊)+½X_{κg(ρz₊)}(ρz₋) is convex.*
*Proof.* First, X_P(b,b) ≥ max(P,0) for all b > 0: for b ≤ 2 and 0 ≤ P ≤ Q−1 we have X_P ≥ Q−1 ≥ P at (0,2) and X_P ≥ P at (2,2), hence X_P(a,2) ≥ P for 0 ≤ a ≤ 2; X_P(a,0) ≥ Q−1; concavity in b gives X_P ≥ P on [0,2]². Let ρ = ½(ρ₀+ρ₁). The function g(ρ·) is the least function of the problem (P) in which |x| is replaced by ρ|x| and b ≥ 2 by b ≥ 2/ρ. Put f = ½Σg(ρ_i·) and h = ½ΣX_{P_i}(ρ_i·), P = ½(P₀+P₁) ≥ 0. h is biconcave, = Q−ρ|x| for min(a,b) ≤ 0, ≥ f, and ≥ ½(P₀⁺+P₁⁺) ≥ P on the diagonal; so h ≥ X_P[f] (scaled problem). f satisfies all conditions of the scaled problem: for a jump with f(z₊) ≥ 0 take P_i = κg(ρ_iz₊); then ½g(ρ_iz₊)+½X_{P_i}(ρ_iz₋) ≤ g(ρ_iz) by (P) if P_i ≥ 0 and by concavity if P_i < 0; the mean over i is ½f(z₊)+½X_P[f](z₋) ≤ f(z). So g(ρ·) ≤ f, and then X_P(ρ·) ≤ h, because h ≥ f ≥ g(ρ·). For P < 0 use X_P = g. This is midpoint convexity of locally bounded functions. T is convex because X_P is nondecreasing in P. ∎

**H2.** *Assume (I). Then (III) has to be verified only for C ≤ b ≤ B(0) = √Q/|φ′(0+)|.*
*Proof.* For b ≥ B(0) we have F_φ = N on 0 ≤ a ≤ b (for b > B(0) the only maximum point of φ(a)/(b−a) is a = 0). By (I) and the assumption, S ≤ N on the line b = B(0). Let b > B(0), z = (a,b) = ½(z₊+z₋) a jump, g(z₊) > 0, ρ₀ = B(0)/b. The convex function ρ ↦ g(ρz₊) is bounded above for large ρ, so it is nonincreasing and g(ρ₀z₊) > 0; hence T(ρ₀) ≤ S(ρ₀z) ≤ N(ρ₀z). For large ρ, T(ρ) ≤ g(ρz) = N(ρz) by G3(b). ρ ↦ N(ρz) is affine and T is convex, so T(1) ≤ N(z). ∎ (Q = 2: B(0) ≈ 7.1 instead of 2QC ≈ 18.3.)

**H3.** *In G1, (III) can be replaced by: S[ĝ] ≤ F_φ in zone a, where ĝ = min(g,F_φ) and S[ĝ] is the gain formed with ĝ instead of g.* So (III) is a statement about φ and the values of g in zone b only.
*Proof.* ĝ ≤ g gives S[ĝ] ≤ S[g] ≤ g; so ĝ ≥ S[ĝ] in zone b (there ĝ = g by (I)) and in zone a. g is the least function with these properties, so g ≤ ĝ. ∎

**H4 (a sufficient condition along vertical lines).** *Assume (I), c = C, and for all a ∈ (0,C), all b₊ with P = κg(a,b₊) > 0 and almost all b > B(a)*
∂_yX_P(a,y) ≤ ∂_bF_φ(a,b), y = 2b−b₊. (E)
*Then (III) holds.* *Proof.* For b ≥ C a jump with g(z₊) > 0 is vertical (Lemma 2(a), issue 4). Σ(b) = ½g(a,b₊)+½X_P(a,2b−b₊) and F_φ(a,·) are concave, Σ(B(a)) ≤ g(a,B(a)) ≤ F_φ(a,B(a)) by (I), and Σ′ ≤ ∂_bF_φ(a,·) on b > B(a) by (E). ∎
One always has P ≤ κσ(a)(C−b₊): for b₊ ≥ a, g ≤ L_a(b₊) and φ(a)² ≤ (C−a)σ(a) (Cauchy–Schwarz); for 0 ≤ b₊ < a use L_{b₊}(a) and that σ(t)/(C−t) is nondecreasing.
Numerical (`critE.py`; Q = 1.2, 1.5, 2, 3, 4; eight lines a, five heights b each, grid points b₊ ≥ a/2): (E) holds, the difference of the two sides is between −0.003 and −0.08, and the maximum over b₊ is always at the largest b₊ with g(a,b₊) > 0. There P → 0 and (E) is the concavity of F_φ(a,·). So it would be enough to prove that b₊ ↦ ∂_yX_P(a,2b−b₊), P = κg(a,b₊), is nondecreasing. (E) is false for some φ that satisfy (I) without contact (φ constant on [0,t], then linear, a a little larger than t); so a proof has to use (II).
Remark (conditional). In all computations X_P(·,y) is affine on [A(y),y] for y ≥ C, with ∂_a∂_yX_P = q_P(y)² ≤ q_φ(y)², q_φ(b) = max_tφ(t)/(b−t). If this is so, then ∂_a[∂_bF_φ(a,b)−∂_yX_P(a,2b−b₊)] = q_φ(b)²−q_P(2b−b₊)² ≥ 0 in zone a for fixed P, and (E) has to be checked only on the curve: ∂_yX_P(t,2B(t)−b₊) ≤ −σ(t) for t < C and P = κg(a,b₊), t ≤ a < C.

**What is missing.** H2 is the case A(b) = 0 of the following: in the part of zone a with A(b) = t, F_φ is affine on rays from the corner (t,t). But S is not convex on these rays, because X_P > g on the line a = t. I found no substitute. (III) is not a property of biconcave functions alone: if φ has a corner at t, a small bump can be added to F_φ in the part A(b) = t of zone a, and (I), (II) and φ do not change. So a proof must use the jump inequality.

**Numerical (one core).** S−F_φ is < 0 in zone a and decreases along a = const. from the last contact β(a) on; (β(a)−a)/(B(a)−a) ≈ 0.75 to 0.87 for Q = 2. If the two children of a jump get the probabilities w and 1−w, (III) still holds for w = 0.7, 0.3, 0.1, but the ratio grows to 0.93.

**Correction to my own file.** Formula (N3) of `constructor_D3.md` (marked NUMERICAL there) is not exact: for a smooth strictly concave φ and p > 0 its right side is convex in b just behind the contact, so X_p is larger (by up to 3·10⁻³ for Q = 2, `n3.py`). In the computations X_p = P+F_ψ above the last contact with g, with another concave function ψ, ψ(0)² = Q−P. Nothing that is marked as proved uses (N3).

Finished 30 December 2026, 01:29 PT.
