Curated by Paata Ivanisvili

# Blind statements: centroid and circumcentre relative to the mean width in all dimensions d ≥ 4 (target `centroid-circumcentre-2`, problem N121)

Definitions and statements only. Written on 22 December 2026.

## Definitions

- K ⊂ ℝ^d, d ≥ 2, is a convex body: compact, convex, with interior points. |·| is the Euclidean norm, σ the rotation invariant probability measure on the unit sphere.
- g is the centroid of K (uniform density). B(o,R) is the smallest ball that contains K; o is the circumcentre and R the circumradius.
- w_K(u) = max_{x∈K}⟨x,u⟩−min_{x∈K}⟨x,u⟩ for unit vectors u, and w̄(K) = ∫w_K dσ is the mean width.
- γ_d = ∫|⟨e,u⟩|dσ(u), |e| = 1, is the mean width of a segment of length 1 (γ_2 = 2/π, γ_3 = ½).
- κ_d = (d−1)/(2(d+1)γ_d).

## Statements

**Theorem 1.** For every d ≥ 4 and every convex body K ⊂ ℝ^d,

|g−o| < κ_d·w̄(K).

**Theorem 2.** Let K ⊂ ℝ^d, d ≥ 2, be a convex body.

(a) |g−o| ≤ R·((1+(d+1)²(d²−1))^{1/2}−1)/(d+1)².

More precisely: let R = 1, o = 0 and g = Gv with |v| = 1, G > 0. Let p_1,…,p_n ∈ K be unit vectors and λ_j > 0 with Σλ_j = 1, Σλ_jp_j = 0, and let t = −min_j⟨p_j,v⟩ (so 0 ≤ t ≤ 1). Then

(d+1)²G²+2(1+dt)G ≤ d²−1.

(b) |g−o| ≤ C_dR for 2 ≤ d ≤ 6, where

| d | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| C_d | .4327 | .6025 | .6954 | .7540 | .7950 |

## May be quoted

- o is a convex combination of points of K at the distance R from o.
- Minkowski and Radon: −(K−g)/d ⊂ K−g.
- Linhart (1977): w̄(K) ≥ 2γ_dR for compact convex K, with equality only for segments.
- The mean width is additive under Minkowski addition and strictly monotone.
- Theorem 11 (a) of `blind_statements_A_part5.md`: Theorem 1 is true for d ≥ 20. So only 4 ≤ d ≤ 19 has to be proved.

## Not claimed

- Theorem 1 for d = 3. It is open here. For d = 2 the inequality is false (`targets/centroid-circumcentre-3/blind_statements_A2.md`, Theorem 5 (d)).
- That the constants in Theorem 2 are the best possible ones.

## Rules for the reconstruction

- Steps by computer are allowed if they come with error bounds. Say clearly which steps depend on a computer.
- Do not open: `IDEA_mean_width.md`, `code_blind_A_part5/`, `blind_reconstruction_A_part5.md`, `MAIN_READY_mean_width.txt`, constructor files and audits in this folder; `blind_reconstruction_A2.md`, `code_blind_A2/`, constructor files and audits in `targets/centroid-circumcentre-3/`. `blind_hints_mean_width.md` is level 2.
