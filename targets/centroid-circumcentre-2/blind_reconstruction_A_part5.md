Curated by Paata Ivanisvili

# Blind reconstruction A, part 5: centroid and circumcentre relative to the mean width (Theorem 11; target `centroid-circumcentre-2`, problem N121), level 1

- Statement: `blind_statements_A_part5.md`, md5 b7247f48c81c09736b93689d2650db53. Read besides: `targets/centroid-circumcentre-3/blind_statements_A2.md` (md5 302ffa306fe35e4eaa2022c7e5e62fbf), which overlaps with it. No other file of the two folders was opened, no hints were used, and the sheet N121 was not read.
- The proofs are in `targets/centroid-circumcentre-3/blind_reconstruction_A2.md`, quoted as [B]; this file gives the translation and the steps of the proof.
- First version: 10:24 PT, 22 December 2026.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 11 (a), d ≥ 20 | VALID, own complete proof; the same proof gives all d ≥ 7 |
| Theorem 11 (b), d ≥ 4, diam K = 2R | VALID, own complete proof; for d = 4 it uses the quoted number .68965 |
| Theorem 11 (c) | VALID |

No correction of the statement is needed. Used as quoted in the statements file: contact points, the inequality of Minkowski and Radon, and the bound .68965 for d = 4. The general bound √((d−1)/(d+1)) is not used. The number 20 can be replaced by 7 with the same proof. The separate file `IDEA_mean_width.md` in this folder (own work after this reconstruction, not audited) goes on to all d ≥ 4, with a computer check of explicit inequalities for d = 4, 5, 6, and gives a second proof of (b) for d = 4, 5 without the quoted number.

## 2. The proof in short

Let κ_d = (d−1)/(2(d+1)γ_d) and M(K) = w̄(K)/(2γ_d), so κ_dw̄(K) = ((d−1)/(d+1))M(K). Let R = 1, o = 0, g = Gv with |v| = 1, G > 0.

**Key inequality** ([B], Theorem A). If p_j ∈ K are unit vectors, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0, x ∈ K, 0 < |x| ≤ 1, z = x/|x|, then

(1) M(K) ≥ 1+0.17Σλ_j(1−⟨p_j,z⟩²)−½(1−|x|).

It follows from the pointwise inequality w_K(u) ≥ Σλ_jf(⟨z,u⟩,⟨p_j,u⟩), f(b,a) = max(|b|,|a|)+|a|+sgn(b)a log⁺(|b|/|a|) ([B], Lemma 1; four elementary cases), from the closed form of the mean of f over the sphere ([B], Lemma 2), and from an inequality in one variable ([B], Lemma 3).

**Geometry** ([B], Lemma 4). If ⟨p_j,v⟩ ≥ −(1−ε) for all j and cos β = ⟨z,v⟩, then Σλ_j(1−⟨p_j,z⟩²) ≥ ε−sin²β.

**(a)** Let −(1−ε) = min_j⟨p_j,v⟩ over the contact points of a representation of o, and let x ∈ K have the largest height h = ⟨x,v⟩. Minkowski–Radon: (d+1)G ≤ dh−(1−ε). If G ≥ κ_dw̄(K), then (d−1)M(K) ≤ dh−1+ε. With δ = 1−|x|, B = 1−h/|x| (so h = (1−δ)(1−B), B ≤ 1/d, sin²β ≤ 2B) the inequality (1) gives

(0.17(d−1)−1)ε+(d−0.34(d−1))B+(d(1−B)−½(d−1))δ ≤ 0.

For d ≥ 7 all coefficients are positive, so ε = B = δ = 0, and then M(K) ≤ 1 for a body that contains the segment [−v,v] and has interior points; this is impossible. For d ≥ 20 the first coefficient is at least 2.23; there any constant larger than 1/19 in place of 0.17 is enough. The details are in [B], Section 4. ∎

**(b)** K contains ±e, |e| = 1, ⟨e,v⟩ = t ∈ [0,1]. Minkowski–Radon for −e: (d+1)G ≤ dh−t. The triangle conv{e,−e,x} gives M(K) ≥ ½(1+S), S² = 1+h²−t². If G ≥ κ_dw̄(K), then (d−1)(1+S) ≤ 2(dh−t), and this is possible only if (d−1)(1+(2−t²)^{1/2}) ≤ 2(d−t). For d ≥ 6 this fails for 0 ≤ t < 1 (concavity in t), and t = 1 is excluded by strict monotonicity of w̄. For d = 4 one gets G ≥ 9/13 > .692, against the quoted .68965. For d = 5 one gets G ≥ 50/63 and |g′| > .7776 for the projection g′ of g to e^⊥, against |g′| < .777 ([B], Lemma 5, own proof). The details are in [B], Section 5. ∎

**(c)** The convex hull of ±e and of a disc of radius η orthogonal to e at the height (1−η²)^{1/2} has R = 1, o = 0, diameter 2, |g| → (d−1)/(d+1) and w̄ → 2γ_d for η → 0 ([B], Section 6). So for C < κ_d and small η, |g−o| > C·w̄(K). ∎

## 3. Tests and literature

Tests: [B], Section 7. Literature: [B], Section 8. Two points of credit matter for the text around Theorem 11:

- The stability of Linhart's inequality M(K) ≥ R(K) is known with constants that depend on d: K. J. Böröczky, D. Hug, *A reverse Minkowski-type inequality*, Proc. Amer. Math. Soc. 148 (2020), 4907–4922, Theorem 1.4 (ii). The inequality (1) differs from it by a constant that does not depend on d.
- In the plane the sharp bound |g−o| ≤ 0.42787…·R is due to Yu. G. Dutkevich (1976) and P. R. Scott (1989).

I found no result that compares |g−o| with the mean width.
