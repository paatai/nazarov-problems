Curated by Paata Ivanisvili

# N027, the constant C(Q): hostile audit of `targets/a1-weak-type-constant/constructor_A.md`

Started 29 December 2026, 22:00 PT. Audited: version of 22:01 PT, md5 e282ed41e5acb640212ced75abb872c3. (It was changed after my start; the version of 21:55 PT, md5 e8b50b8d…, has the same Theorem 1 with the same proof. New at 22:01: the note on K steps in Corollary 3 and Section 7.) [R] = `constructor_A_recursion.md`, md5 163c86f4e60fcff6930bf70b7c695b35 (22:00 PT); [A] = `constructor_A.md`, md5 0c3d8e5800be88e3bac03ccf0780caea.

## Verdicts

| claim | verdict |
|---|---|
| **Theorem 1**, U(c,c,Q) ≥ 2^{−d}Q(1−(c/C)^{1/2})², all d, ε_J = ±1 and \|ε_J\| ≤ 1 | **VALID** |
| Corollary 2 | **VALID** |
| Corollary 3, also with K in place of K+⌈Q−1⌉ steps | **VALID** |
| Corollary 4 | **VALID** |
| Formula (11), d = 1, ε_J = ±1 | **VALID** |
| the last sentence after (11), "for every given Q > 1 … finitely many arithmetic operations", for the constant of the source (\|ε_J\| ≤ 1) | **VALID WITH FIXES** (issue 1: a citation is missing; it exists) |
| [R], Theorem 15 | **VALID** |
| [R], Corollary 17(b) | **VALID** (it follows from Theorem 1; Theorem 16 is not needed) |
| [R], Theorem 18(b) | **VALID** |

Fatal: 0. To be fixed: 1 (scope and citation, no influence on the proofs). Cosmetic: 4. Optional: a second, much shorter proof of the decisive Step 4 (Section 3), which makes (8), (9) and (a) to (c) superfluous.

## 1. Table: step – what I checked – result

λ = 1/N = 2^{−d}. Order of the constants: Q, d, C; c₀ < c₁ in (0, C); δ = D(c₀) > 0; θ; A = Nδ/Q; ν = θ/A. Nothing depends on a later choice.

| step | what I checked | result |
|---|---|---|
| (F1)–(F4) | compared with [A], Lemma 1 and (1.2); (F2): induction from the leaves, F is needed for all z ∈ ℝ², m ≤ w ≤ Qm, with m = min m_i | correct |
| Step 1 | the four corners (a₀,a₀), (a₀,b₀), (b₀,a₀), (b₀,b₀); weights of a′ on all four lines; (1−τ)+τ(1−τ) = 1−τ²; only D(b₀) ≥ 0 is used; a₀ = 0 is allowed | correct |
| Step 2, admissibility | ω, all its averages and min ω are unchanged; tψ = ty+Σε_JΔ_J(tφ) with the same ε_J; t > 0, so {tψ ≥ 0} = {ψ ≥ 0}; start at tz, min(ta,tb) = c₀, so Step 1 applies | correct |
| Step 2, (4) | U(tz,s) ≤ (s/Q)g(tz) by (F3); 1−t ≥ θ; B′ ≥ m\|x\| | correct |
| Step 2, (5) | B′ = λΣB_i, B_i ≥ m_i\|x_i\| ≥ m\|x_i\|; the suprema over the children are independent; only the root needs min(a,b) ≥ c₁ | correct |
| Step 3 | x(ν(z−p)) = νx; L is defined on all of ℝ²; (6) also at the corner (c₁,c₁): there L = Aw, V ≤ λAw | correct |
| Step 4(a) | N children, any number of them outside: one of them is enough; on an admissible line through z ∈ ℛ a point cannot have both coordinates < c₁; both cases of z_j | correct |
| Step 4(b), (8) | α = 0, α = β, β = 2s; the second bound needs α ≤ β ≤ 2s | correct |
| Step 4(c), (9) | υ ≥ λS; υ < λS with S ≥ 1, S < 1; υ = 0; S > 2; own derivation, and 4·10⁶ random triples (ξ,υ,λ), smallest slack 9·10⁻⁷ | correct |
| Step 5 | roots with min(a,b) = c₁ are not in ℛ, there F = V; children on the boundary: F = V ≤ L by (6); children outside: (7) and F ≤ V; obstacle | correct |
| (10), Step 6 | ν(z−p) = (C,C) at a = b = c₁+C/ν; D(C) = 0 by continuity; c₁ = (Cc₀)^{1/2} | correct |
| Corollary 2 | strict inequality η < 2^{−d}Q is needed and assumed | correct |
| Corollary 3 | C_K ≤ C; C_K > 0 because K > Q−1; D is continuous on [0,∞); points c ↓ C_K with U_K ≤ 0 | correct |
| K steps | k(p) = K for p < (Q−1)h: (ii) needs c ≥ p(Q−1); (iii) for p < (Q−1)h ≤ q as in 3.2 of [R], for q < (Q−1)h concavity of W^h_K; also for K < Q−1 | correct |
| Corollary 4 | C(Q) ≤ C(Q′) from the definition as a supremum over weights; both one-sided limits | correct |

[R], Theorem 15 (used for (11)):

| step | what I checked | result |
|---|---|---|
| Step 1 | W_p ≤ ℓ_p+(Q−1)C\*/b for b ≥ C\*: from [A], 5.3; h(a,b) ≤ aS(0,b) = a(1−1/b); κt ≤ Q−1; beyond α both sides are affine in a and equal −p at a = b by (I1), because M(b) = Q | correct |
| Step 2 | w_k ≤ W_{p_k} by induction with 2.3 of [R], also for negative p_k; interpolation ≤ U(·,Q) by separate concavity | correct |
| Step 3 | N ≤ 2K; c_N ≤ (2Q²+5)h; (15); slopes of w_k in [−1, ½] on [0,B/2] (here p_k ≥ −1 and B ≥ 4KC̄ are used) | correct |
| Step 4 | interpolation error η/2 for a function with slopes in [−½, ½]; ℓ_{p_k}+p_kQ ≥ ℓ_p+pQ−(p−p_k)(Q−1), equality at a = b; F_p = W_p near the axes and for max(a,b) ≥ B/4, so F_p is concave on every coordinate line; diagonal: −p_k−η/4 | correct |
| Step 5 | reduction to P ∈ (0,B/4)²; Case 1: 0 ≤ b_± ≤ 2b < B/2, parity of the lattice points, rounding errors 5η/4+5η/4 ≤ c_k−c_i, w_i(a\*,b₊\*) ≥ 0; the consequence for all z; Case 2; Case 3 (θ, R′, the loss \|b₊\|/4) | correct |
| Step 6 | (13) from p = 0; (14): k(p) takes all values k(1), …, N; both ranges of p | correct |
| Corollary 17(b) | the value at c′ = 0 is Q > 0; C ≤ C̄ < B/4; the lattice point C^#_K+K^{−2} is in [0,B/4]; U ≤ (2Q²+5)/K there. The lower bound (17) follows from Theorem 1, since 2^{−d}Q(1−(c/C)^{1/2})² ≥ 2^{−d}Q(C−c)²/(4C²) ≥ (C−c)²/(16MC²) | correct |
| Theorem 18(b) | r(p) ≤ 1; (ii) for Q′: Q(1−r(p)) = Q′(1−p), −r(p) = −p+a₀(1−p); (iii): 2.3 of [R] also for levels ≤ 0 (its proof uses only G(P₊) ≥ q and D ≥ 0); (r(q)−r(p))Q = (q−p)Q′; p = 0 with 2.2 | correct |

## 2. Issues

**1 (to be fixed; scope and citation). The multipliers in (11).** The scheme of [R], Theorem 15, is for d = 1 and ε_J = ±1. The constant of the source is defined with |ε_J| ≤ 1 (arXiv:1612.03958, (1.1)). So the last sentence after (11) needs an argument that the two constants are equal. It exists: `paper/weak-type-multipliers` (problem N026, final), Theorem 3: for d = 1 the function 𝐁_Q is the same for ε_J = ±1 and for |ε_J| ≤ 1 (I compared the definitions: same level set {ψ ≥ 0}, same five variables, same domain). New text of the sentence:

> *For d = 1 the function 𝐁_Q, and so U and C(Q), are the same for ε_J = ±1 and for |ε_J| ≤ 1 (problem N026, `paper/weak-type-multipliers`, Theorem 3). So for every given Q > 1 and every ε > 0 finitely many arithmetic operations and comparisons, whose number is bounded explicitly, give an interval of length < ε that contains the constant C(Q) of the source.*

By the same theorem [R], Section 9, item 3 ("Whether the two functions are equal for d = 1 is open") and the last sentence of 6.3 there are outdated. New text: "For d = 1 the two functions are equal (N026, Theorem 3), so Theorem 15 also gives U for |ε_J| ≤ 1."

**2 (cosmetic). "Finitely many arithmetic operations".** The scheme also uses comparisons (w_j(P₊) ≥ 0, linear programs), and (11) contains a square root. If Q is rational, all numbers in the scheme are rational, and r = (2(2Q²+5)/(QK))^{1/2} can be replaced by a rational number in [r, 1). An explicit count: at most 2K+1 linear programs with at most (4C̄K³+5)² unknowns; for r ≤ ½ the length of the interval in (11) is at most 64Q²r+4K^{−2}, because C^#_K < C(Q) ≤ 8Q² and (1−r)^{−2}−1 ≤ 8r.

**3 (cosmetic). Conditions in (11).** Write "for K ≥ 10Q with K > 2(2Q²+5)/Q".

**4 (cosmetic). (F3).** For |ε_J| ≤ 1 one needs concavity on all admissible segments ([A], Lemma 1(c)), if Section 3 below is used. Steps 1 and 4(b) need it only in a and in b.

**5 (cosmetic). Section 3, Step 4.** The letter y is already the second variable of U (y = −(a+b)/2). Another letter for b−a would help. With Section 3 below this letter disappears.

## 3. The points that decide the validity (own derivations)

**3.1. Splittings that leave ℛ: a second, shorter proof of (7).** It uses only (5), (F3) and concavity of U(·,s) on admissible segments; (8), (9) and (a) to (c) of Step 4 are not needed. I recommend it for the paper. Complete text:

> *Let z ∈ ℛ and let some z_j be outside the closure of ℛ. Let z₋ be the mean of the other z_i, so that z = λz_j+(1−λ)z₋, and let z\* be the point of the segment [z,z_j] on the boundary of ℛ. All these points are on one admissible line. Write z = λ′z\*+(1−λ′)z₋. As z\* lies between z and z_j, we have λ′ ≥ λ and z\* = μz_j+(1−μ)z₋ with λ′μ = λ. The function |x| is convex, so*
>
> λ′|x\*|+(1−λ′)|x₋| ≤ λ|x_j|+(1−λ)|x₋| ≤ λΣ|x_i|.
>
> *On the boundary of ℛ we have L(z\*,w,m) = Aw−θm|x\*| (Step 3), and L(z₋,w,m) ≥ −θm|x₋| by (F3), wherever z₋ is. L(·,w,m) is concave on the line. Hence, with λ′ ≥ λ, λA = δ/Q and (5),*
>
> L(z,w,m) ≥ λ′Aw−θm[λ′|x\*|+(1−λ′)|x₋|] ≥ (w/Q)δ−θm·λΣ|x_i| ≥ λΣV(z_i,w_i,m_i). ∎

(λ′ = λ/(λ+ϱ(1−λ)) if z\* = z+ϱ(z_j−z), 0 < ϱ < 1.) The argument covers every N, every position of the other z_i, and points z_i on the boundary. It shows why A = Nδ/Q is the right size: the weight of a child outside can be as small as λ. Test: `step4_short.py`, 10⁶ random configurations with λ = ½, …, 1/64.

**3.2. The scaling step.** Let 𝒟(z,w,m) be the set of admissible data (φ,ψ,ω) that start at (z,w,m). For 0 < t ≤ 1 the map (φ,ψ,ω) → (tφ,tψ,ω) is a bijection of 𝒟(z,w,m) onto 𝒟(tz,w,m): φ and ψ have the same multipliers, and the class of weights does not see φ, ψ. The gain is the same because the level is 0; this is the only place where the special level matters. So with A′, B′ for the data and t = c₀/min(a,b):

A′−B′ = (A′−tB′)−(1−t)B′ ≤ V(tz,w,m)−θB′ ≤ (w/Q)D(c₀)−θB′.

The first inequality needs t ≤ c₀/c₁ only, so (4) and (5) hold for all roots with min(a,b) ≥ c₁. The term −θB′ is what the barrier needs: B′ ≥ λΣm_i|x_i| gives exactly the function |x| that L has on the boundary.

**3.3. The supersolution.** F = min(V,L) in ℛ, F = V elsewhere. The three possible failures are excluded: a child on the boundary with V > L (excluded by (4), since Aw ≥ (w/Q)δ), a child outside (7), a root on the boundary (there F = V, and V satisfies the main inequality with V ≥ F at the children). F needs no continuity and no concavity; (F2) is an induction on finite trees.

**3.4. Lower bound of the recursion, and K steps.** With h = 1/K, c = Q(Q−1)h, k(p) = K for p < (Q−1)h: F̂_p+pQ = W^h_K+c for all these p. So (iii) for two such levels is λ-concavity of W^h_K, and for p = 0 one gets U(·,Q) = W₀ ≤ W^h_K+c. If K < Q−1, this is the case for all p ∈ [0,1], and the bound is true (and larger than Q).

## 4. Own numerical tests (`n027_constant_audit_code/`, one core; not part of any proof)

`solve.c` is an own solver for d = 1, ε_J = ±1: the slope recursion on a lattice, from below and from above. Q = 2, mesh 0.025 on [0,12]², 80 levels: the two results differ by at most 0.0233 (allowed: 2Q(Q−1)/K = 0.05). First zero on the diagonal 4.525 (coarser than the text, C ≈ 4.56).

| c/C (C = 4.56) | 0.25 | 0.5 | 0.8 | 0.9 | 0.95 |
|---|---|---|---|---|---|
| U(c,c,2), below / above | 1.114 / 1.116 | 0.556 / 0.563 | 0.127 / 0.141 | 0.044 / 0.061 | 0.014 / 0.032 |
| lower bound (1) | 0.248 | 0.086 | 0.011 | 0.0027 | 0.0007 |

- `tests.py`, random c₀, c₁, z, s, splittings: smallest slack in Step 1: 1.6·10⁻⁵, (4): 0.0024, (5): 0.0024, (6): 0.0050, (7): 0.0055, V ≤ L: 0.0008; 8·10⁴ to 2·10⁵ cases each. In (8) the smallest value is −0.0031 = −mesh/8; this is the error of the bilinear interpolation next to the diagonal.
- `tests2.py`: K steps, Q = 1.3, 2, 3.5, K = 2, …, 160: the error of W^h_K is ≥ 0 and its largest value is between 9 % and 52 % of Q(Q−1)/K. For Q = 2 the bounds (3) are 4.4 ≤ C ≤ 9.4 (K = 20) and 4.5 ≤ C ≤ 5.7 (K = 160); these are floating-point values with mesh 0.1, not certified. Theorem 18(b) and Corollary 4: 15 pairs Q < Q′ between 1.5 and 3.5, no violation; equality in 18(b) for min(a,b) ≤ 0, as it must be.
- Attempts to refute (1) near c = C and for small c failed; (1) is far from sharp.

## 5. The proposed sheet text (`SHEET_TEXT_A.tex`, read completely)

The theorem and the outline agree with the audited text; ϖ = 2^{−d}, K > (Q−1)/ϖ, (b) = (3). It does not contain (11), so issue 1 does not concern it. In the outline "L dominates every splitting that leaves the quadrant" can now be explained in one sentence: "because L is concave on the line of the splitting, L = Aw−θm|x| on the boundary of the quadrant and L ≥ −θm|x| everywhere".

## 6. The question of the sheet; novelty

(1) The source asks for 𝐁_Q and for "the constant we are interested in", C(Q) (arXiv:1612.03958, Section 3.2). Together with the recursion of [R] the theorem gives C(Q) for every Q > 1 as a limit with explicit two-sided error bounds; for d = 1 even by finitely many arithmetic operations up to any given error. This is a complete algorithmic description, not a formula and not an equation for C(Q). Open: an equation or a closed form, the best power in (1) (the numbers suggest that 2 is not the best one), and a certified decimal value of C(2). Whether this counts as an answer is not decided here.
(2) A short search (two queries, and the source itself) found only results on the order of C(Q): Lerner–Ombrosi–Pérez (upper bound Q log Q), Nazarov–Reznikov–Vasyunin–Volberg (lower bound), Ivanisvili–Volberg. I found no two-sided numerical bounds for a fixed Q. To compare a least supersolution with a rescaled copy of itself in order to get nondegeneracy at a free boundary is a standard idea for obstacle problems; its use for this Bellman function, with the scaling of (φ,ψ) in Step 2, is new as far as I can see. This is not a proof of novelty.

## 7. Not checked

[A] apart from Lemma 1, (1.2), Theorem 3 as it is used in Theorem 15 (5.1, 5.3), and [R], Theorem 10(a), (b): these were audited before; I read their statements and the proofs of 2.2, 2.3, 3.1, 3.2 of [R]. Read, but not checked: [R], Theorems 16, 18(a), (c), (d), Corollary 12, Proposition 13, Lemma 14. Not read: the constructor's programs; other audits and blind reconstructions of this target.

Finished 29 December 2026, 22:15 PT.
