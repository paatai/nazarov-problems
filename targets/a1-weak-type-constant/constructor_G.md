Curated by Paata Ivanisvili

# N027: is there one function φ with F_φ ≥ g and c = C(Q)? (constructor G)

**Status: 30 December 2026, 00:06 PT.** Sections 3 to 6: PROVED by hand (Section 4 under the regularity stated there), not yet read by anybody else. Section 2: NUMERICAL. The question itself (Conjecture F1\*) is open.
Notation of `constructor_F.md` (g, S, X_p, F_φ, zones a and b, B(a) = a+φ/|φ′|); [T] = `n027_DF_audit_hostile.md`, Section 4 (Theorem E, Lemma E1); L_a(b) = φ(a)²−(b−a)σ(a); κ = 1−1/Q; C = C(Q); N(a,b) = (1−a/b)(Q−b/2); d = 1, multipliers ±1.

## 1. Answer in short

**Conjecture F1\*.** For every Q > 1 there is a concave nonincreasing φ on [0,C], φ(0)² = Q, φ(C) = 0, ∫φ′² = ½, with g ≤ F_φ on ℝ², equality in zone a and on the part of zone b above the last jump.

1. I believe that it is true: it holds on lattices for Q = 1.03, 1.2, 2, 8, 50 within the tolerance (Section 2). I have no proof.
2. It is equivalent to the existence of a φ with (I), (II), (III) below; the essential point is (III): *no jump that starts in zone a is better than F_φ* (Section 3). If this and some regularity are assumed, the equation σ′ = −φ′² of F's formal derivation follows rigorously (Section 4). Proved here: no jump starts at a point with max(a,b) > 2QC, and g is known exactly for large b (Section 5).
3. Even if it is true, it does **not** give g from "one ordinary problem for φ": for every φ ∈ 𝒫_Q the function F_φ violates its own jump inequality in zone b (Section 6, PROVED). So F_φ is never the solution, there are always jumps below the free boundary, and φ depends on them.

## 2. Numerical evidence (NUMERICAL)

`code_G/low2s.cpp`: lattice lower bounds of g and S (300 levels). `code_G/fullstring.py`: taut string with the constraint g(a,·) ≤ L_a up to the zero of the line, then F_φ against g and S on all of {a < b}.

| Q | lattice lines | tolerance | c | max(g−F_φ), zone b | zone a | anchors with β > c_{i+1} |
|---|---|---|---|---|---|---|
| 1.03 | 397 | 10⁻⁷ | 2.063519 | 1.0·10⁻⁷ | 5.9·10⁻⁸ | 0 of 131 |
| 1.2 | 393 | 10⁻⁷ | 2.460435 | 1.0·10⁻⁷ | 1.0·10⁻⁷ | 1 of 154 |
| 2 | 402 | 10⁻⁷ | 4.571505 | 1.0·10⁻⁷ | 6.8·10⁻⁸ | 0 of 162 |
| 8 | 394 | 10⁻⁶ | 24.58553 | 1.0·10⁻⁶ | 1.0·10⁻⁶ | 1 of 141 |
| 50 | 401 | 10⁻⁴ | 208.617 | 1.0·10⁻⁴ | 1.0·10⁻⁴ | 1 of 127 |

The value in zone b is the tolerance itself (contact at the kinks). The single anchors that are not valid belong to one of the last nodes before the corner, where the lattice does not separate β and B(a). For Q = 2 near the corner the last jump is at (β−C)/(C−a) ≈ 0.10, the free boundary at (B(a)−C)/(C−a) ≈ 0.30, so there is a clear margin. This is a test on lattices, not a certificate.

## 3. What Conjecture F1\* needs (PROVED)

**Proposition G1.** Let φ on [0,c] be concave and nonincreasing, φ(0)² = Q, φ(c) = 0, ∫₀^cφ′² = ½, and assume
(I) g(a,b) ≤ L_a(b) for 0 ≤ a < c, a ≤ b ≤ B(a), B(a) = a+φ(a)/|φ′(a+)|;
(II) if φ is not affine near a ∈ (0,c), there is β ≤ B(a) with g(a,β) = L_a(β);
(III) S ≤ F_φ at all points of zone a.
Then c = C, g ≤ F_φ on ℝ², and g = F_φ in zone a.
*Proof.* By (I) at b = a → c, D(c) ≤ 0, so c ≥ C. By (II) the claim in Step 5 of [T] holds: g ≥ F_φ in zone a (the proof uses β ≤ c only to have β below the points b^{k+1}; if t = A(b) and β ≤ B(t+), then β ≤ b, and this is enough), and c ≤ C. Let f = min(g,F_φ). It is biconcave with the right boundary values and f(b,b) ≥ 0. In zone b f = g ≥ S, in zone a f = F_φ ≥ S. Lemma 1 of F gives g ≤ f. ∎

## 4. The free boundary equation without a formal argument (PROVED under the stated regularity)

**Proposition G2.** Let B be a C¹ function on an interval, B′ < 0, B(a) > C, with inverse A. Suppose that near the curve b = B(a)
g(a,b) = v(a)−(b−a)σ(a) for b ≤ B(a), g(a,b) = −λ(b)(b−a) for b ≥ B(a), with v, σ, λ ∈ C², v, λ′ > 0,
and that S ≤ g−η near the curve for some η > 0. Then φ = √v satisfies φ′ = −√(λ′(B)) < 0, B(a) = a+φ/|φ′| and **σ′ = −φ′²**.

*Proof.* Let G₁, G₂ be the two formulas, continued across the curve. *g is C¹.* Concavity in b and in a gives at (a,B(a))
(1) σ ≤ λ+λ′·(B−a), (2) v′+σ−(B−a)σ′ ≥ λ (λ, λ′ at B(a)).
Differentiation of G₁ = G₂ along the curve gives v′+σ−(B−a)σ′−λ = B′·[σ−λ−λ′(B−a)]. As B′ < 0, equality in (1) and in (2) are equivalent. Suppose that both are strict at z₀ = (a₀,b₀) on the curve. Then G₁−G₂ has a non-zero gradient at z₀ and g = min(G₁,G₂) near z₀. Put G₃ = ½(G₁+G₂)−ε−K(a−a₀)(b−b₀)−δ|z−z₀|² with a small δ > 0 and a large K. It is concave in a and in b near z₀, because ∂²G₁/∂a² ≤ 0, ∂²G₂/∂b² ≤ 0 at z₀ (limits from the sides where they are used), ∂²G₂/∂a² = ∂²G₁/∂b² = 0, and −2δ absorbs the error near z₀. G₃(z₀) = g(z₀)−ε, and for ε → 0 the set {G₃ < g} near z₀ shrinks to z₀: along the curve −K(a−a₀)(b−b₀)−δ|z−z₀|² ≥ c(a−a₀)², and at the distance r from the curve ½(G₁+G₂)−min(G₁,G₂) ≥ cr. So min(g,G₃) near z₀, continued by g, is biconcave, has the right boundary values, is ≥ S and is smaller than g at z₀. This contradicts Lemma 1. So there is equality in (1) and (2).
*The equation.* Now σ = λ+λ′·(B−a) and v = (B−a)(σ−λ) = λ′·(B−a)², so φ = √λ′·(B−a). Let e = B′·[2λ′+λ″·(B−a)]. Then σ′ = e−λ′ and φ′ = −√λ′+e/(2√λ′), so σ′+φ′² = e²/(4λ′). Concavity of G₂ in b for a ≥ A(b) gives 2λ′+λ″·(B−a) ≥ 0, so e ≤ 0. Differentiation of equality (2) along the curve gives v″+2σ′−(B−a)σ″ = B′·(λ′+σ′) = B′e ≥ 0. But the left side is ∂²G₁/∂a² ≤ 0. So B′e = 0, e = 0, σ′ = −λ′ = −φ′², and φ/|φ′| = B−a. ∎

## 5. The top zone (PROVED)

**Proposition G3.** (a) If b > 2QC and 0 < a ≤ b, then S(a,b) < N(a,b) ≤ g(a,b): no optimal jump starts there.
(b) There is a finite B₁ such that g(a,b) = (1−a/b)(Q−b/2) for all 0 ≤ a ≤ b, b ≥ B₁.
(c) Let s(b) = ∂_ag(0+,b). One can take for B₁ the number B ≥ 2QC with s(2QC) = ½−2Q/B+2Q²C/B².

*Proof of (a).* Let b ≥ C. By Lemma 2(a) a jump from (a,b) with g(z₊) > 0 is vertical, z_± = (a,b_±), a < C, b₊ < C, b₋ = 2b−b₊ > b. We use U ≤ U\* and Theorem 3 of [A]: with m = min(a,b₊), M = max(a,b₊) < C, g(z₊) ≤ Q−(a+b₊)/2+m(1−1/C) if b₊ > 0 (h ≤ m·S\*(0,M), S\*(0,M) = M/4 or 1−1/M), and g(z₊) = Q−(a−b₊)/2 if b₊ ≤ 0. In both cases g(z₊) ≤ Q−b₊/2+a/2−a/C. In the same way X_p(z₋) ≤ Q−(a+b₋)/2+a(1−1/b₋) = N(a,b₋)+a(Q−1)/b₋. Since ½[Q−b₊/2+a/2+N(a,b₋)] = N(a,b)+aQ/b−aQ/(2b₋), we get
S(a,b) ≤ N(a,b)+a[Q/b−1/(2C)−1/(2b₋)] < N(a,b) for b ≥ 2QC. And N ≤ g is concavity in a.

*Proof of (b), (c).* By concavity in a, s(b) exists and g(a,b) ≤ Q−b/2+a·s(b) for a ≥ 0. As a limit of concave functions s is concave on (0,∞); s(b) ≥ ½−Q/b by g ≥ N, and s(b) ≤ ½−1/b for b ≥ 2 by U ≤ U\*. For B ≥ 2Q let ℓ_B(b) = ½−2Q/B+Qb/B², the tangent of ½−Q/b at B. Put b₂ = 2QC. Since ℓ_{b₂}(b₂) = ½−Q/b₂ ≤ s(b₂) < ½ = lim_{B→∞}ℓ_B(b₂), there is B ≥ b₂ with ℓ_B(b₂) = s(b₂). Then s ≤ ℓ_B on (0,b₂]: if B > b₂, because s is concave, s(b₂) = ℓ_B(b₂) and s(B) ≥ ℓ_B(B); if B = b₂, because s−(½−Q/b) has its minimum 0 at b₂, so ℓ_B is the tangent of s. Let T be symmetric, T = Q−|x| for min(a,b) ≤ 0, and for 0 ≤ a ≤ b: T = Q−b/2+aℓ_B(b) if b ≤ B, T = N(a,b) if b ≥ B. This is the function F of `constructor_F.md`, Lemma 3, for one linear piece, with B in place of c₁ and λ₁ = ½−Q/B ≥ 0; it is biconcave (same proof), T(b,b) = Q(1−b/B)² for b ≤ B and 0 for b ≥ B, and T ≥ N. Let f = min(g,T). For max(a,b) ≤ b₂ we have g ≤ T, so f = g ≥ S. For b > b₂ (a ≤ b) S < N ≤ T by (a) and S ≤ g, so f ≥ S. By Lemma 1 of F g ≤ f ≤ T. For b ≥ B this is g ≤ N, hence g = N. ∎

*Consequences.* (1) In zone a (III) holds for b > 2QC for every φ, because F_φ ≥ N there (λ_φ(b) ≤ ½−Q/b). So only the bounded region C ≤ b ≤ 2QC is open. (2) If φ is as in Conjecture F1\*, then B(0+) = √Q/|φ′(0+)| is finite or φ′(0+) = 0, and g ≤ F_φ gives s ≤ ℓ_{B(0+)}, so B(0+) ≥ B₀ := the smallest B with s ≤ ℓ_B on (0,B]. Numerically there is equality: B₀ = 3.004, 7.150, 54.65 for Q = 1.2, 2, 8, and √Q/|φ′(0+)| from Section 2 gives 3.004, 7.149, 54.63. (3) *For constructor E:* the values g(a,b) = N(a,b) for b ≥ B₁ are exact. For Q = 2 the computations give g = N already for b ≥ 7.15.

## 6. F_φ is never a solution of its own jump inequality (PROVED)

For a biconcave f with f = Q−|x| for min(a,b) ≤ 0 and p ∈ [0,1] let X_p[f] be the least biconcave function that is ≥ f, equals Q−|x| for min(a,b) ≤ 0 and is ≥ p(Q−1) at (b,b), b ≥ 2 ((P) in `constructor_F.md`).

**Proposition G4.** Let φ on [0,c], c ≥ 2Q, be concave and nonincreasing, φ(0)² = Q, φ(c) = 0, ∫φ′² = ½, and let a ∈ [2,c) be a point where φ is differentiable. There are z₊ = (a,b₊), z₋ = (a,b₋), a ≤ b₊ < b₋ < B(a), z = ½(z₊+z₋), with F_φ(z₊) > 0 and, for p = F_φ(z₊)/Q,
½F_φ(z₊)+½X_p[F_φ](z₋) > F_φ(z).
*Proof.* Let q = |φ′(a)|, F = F_φ, b₊ = a; so F(z₊) = φ(a)² ∈ (0,Q] and P := p(Q−1) = κφ(a)². Take u = b₋−a with (1−√κ)φ(a)/q < u < φ(a)/q = B(a)−a. On [a,B(a)] F(a,·) is affine, so ½F(z₊)+½F(z₋) = F(z), and we have to show X_p[F](z₋) > F(z₋). The function X_p[F](·,b₋) is concave, ≥ F(·,b₋), and ≥ P at b₋. So X_p[F](z₋) is at least the value at a of the chord from (α,F(α,b₋)), α < a, to (b₋,P). For α close to a this value is > F(z₋) if (P−F(z₋))/u > ∂_aF(a,b₋) = σ−2qφ+q²u. As F(z₋) = φ²−uσ, this condition is P > (φ−qu)², and it holds because 0 < φ−qu < √κφ. ∎

*Consequence.* g is never equal to F_φ in all of zone b. The jump gain computed with F_φ in place of g is too large, so (III) cannot be verified from φ alone; one needs an upper bound of g below the last jump. In this sense the question "is the whole function given by one ordinary problem for φ" has a negative answer, also if Conjecture F1\* is true: φ gives g above the last jump, and the jumps below determine φ.

## 7. What is missing, and what I tried

(III) is open for a < C, C ≤ b ≤ 2QC, and (II) needs contacts with β ≤ B(a).
- *Scaling.* t ↦ S(tz) is convex (supremum of A′−tB′), F_φ(tz) is convex in zone a, too. S ≤ F_φ for small t (zone b) and for large t (Section 5). For convex functions this does not exclude a violation in between. At an outermost point of contact in zone a the expected cost B′ of the jump data must satisfy u(λ+bq²) ≤ B′ ≤ uλ+q²b(b−A(b)), u = b−a; I found no contradiction.
- *Horizontal comparison.* (III) says that a ↦ −S(a,b)/(b−a) is ≥ λ(b) for a ≥ A(b). In the computations (Q = 2) this function first decreases and then increases in a, and its minimum is to the left of A(b). A proof that it increases for a ≥ A(b) would give (III).
- *Vertical comparison.* If z₊ is fixed, the gain has the slope −J, J = −∂_bX_p(a,2b−b₊), and one needs J ≥ −∂_bF_φ(a,b) for b ≥ B(a). With explicit formulas for X_p this is ∫_α^a(q²−q_α²) ≥ 2√P·q_α(a−α)/(b₋−α) at b = B(a), α the point where the tangent of φ passes through (b₋,√P). It holds with a margin in the computations, but it is false for some values of g(z₊) that (I) alone would allow.
So a proof needs quantitative information on g in the jump zone. A computer-assisted proof for one Q would be possible with a certified upper table of g (constructor E).
