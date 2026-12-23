Curated by Paata Ivanisvili

# Hostile audit A of `targets/centroid-circumcentre-3/constructor_A2.md` (N121; Theorem 5, Proposition 6)

File audited: md5 d1b580681a92a4bb545fad06889c0859. Tuesday 22 December 2026, start 10:10 PT, first version 10:16 PT, **FINAL 10:32 PT**. No `blind_*` file of the target was opened (I saw their names in folder listings). Programs: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 5 (a): d ≥ 4, diam K = 2R: \|g−o\| < κ_d·w̄(K) | **VALID** (d = 4, 5: with Theorem 7 of `targets/centroid-circumcentre/constructor_A2.md`, verified there) |
| Theorem 5 (b): the same for every K if d ≥ d_0, d_0 absolute | **VALID** |
| Theorem 5 (c): κ_d is optimal, also in the class diam K = 2R, every d ≥ 2 | **VALID** |
| Theorem 5 (d): false for d = 2 | **VALID** |
| Proposition 6: dimension-free stability, linear in ε | **VALID** |

No required fix. Status of N121: stays partial. Novelty: new as far as I can tell (Section 5).

## 2. Line-by-line notes

**Section 2.** (2.1) is Minkowski–Radon, (d+1)⟨g,v⟩ ≤ d·h_K(v)−h_K(−v), weakened by ⟨p,v⟩ ≥ −h_K(−v). (2.3) recomputed; Λ^++Λ^− ≤ 1 suffices. *Strictness in (2.2):* if K is not the simplex T, use W(K) > W(T) ≥ 1; if K = T has d+1 ≥ 3 vertices, equality for almost all u would give λ_j = ½ for all j. Right, also for d = 2.

**Theorem 5 (a).** diam K = 2R gives antipodal contact points ±p. The mean width of a planar set in R^d is (γ_d/2)·per. Reflection: |p−p'|² = 4(1+t²−s²), recomputed. F is concave in s, F(t,t) = 1−t.
- d ≥ 6: F(t,0) ≥ ½+√2/2−6/5 = 0.0071 > 0.
- d = 4, 5: the splitting at t²−s² = q is complete; the function dt−√(t²−q) is convex, so only the end points matter. Own ball arithmetic: 0.0440, 0.002535 (d = 4), 0.1961, 0.04019 (d = 5); c_4 = 0.689642 < 0.6897, c_5 = 0.748124 < 0.7482 proved from the definition of c_d. The margin 0.0025 for d = 4 is small but rigorous.
- The bound is sharp only at s = t = 1, where F = 0; the strict sign comes from W(K) > W(T) (d ≥ 3: K has interior points, T has none). So there is no loss of strictness near the needles.
- For d = 3 the same two-variable inequality is false (minimum −0.057), so the restriction d ≥ 4 is necessary for this proof.

**Theorem 5 (c), (d).** (c): o = 0, R = 1, diam = 2R for K_η; the cone with the apex e_1 has a vanishing share of the volume. (d): area 3/5+a, moment 0.65333…, perimeter 2+2a+2√0.4 recomputed; |g−o|/w̄ = 0.262502… > π/12 = 0.261799….

**Proposition 6.** The Gaussian form is right, E A = E|𝗀|.
- (4.2): both cases of Λ and 2(X−A)²/(2X−A) ≥ (X−A)²/X recomputed; for X < 0 replace G by −G.
- (4.3): sin θ ≤ √(2δ), and δ ≤ (1−a)/1000 because ε ≤ 1−a. So r_j ≥ −1+0.936(1−a). Right, with room.
- (4.4) right. *Case 1*: E[X−A | y] ≥ −0.003+0.0075; Jensen; X ≤ 3.
- *Case 2.* μ_+ > 0 and μ_− > 0 follow from μ_± ≥ (1−m)/2. A = 2N+2E_*; S_++S_−−4N = N(1−4μ_+μ_−)/(μ_+μ_−) with a factor in [0,1), and N ≥ −E_*: the sign is handled correctly. A maximum is at least the mean plus half of the mean absolute deviation: right. (4.5) follows.
- (4.6): y is independent of (b_j); v_−^{1/2} ≤ 1.03v_+^{1/2}; ρ_j ≤ τ_j+v_±^{1/2}; the coefficients 0.495 and 0.199 are right. For |r_j| ≤ 0.7 the function of z has its minimum at an end point (2.86, 1.386). For |r_j| > 0.7, Ψ(z) ≤ ½e^{−z²/2} with z²/2 > 48.
- (4.7): 0.19−0.001 ≥ 0.18, m ≥ ε/2, 5.5δ = 0.0055ε. Right.
*Dimension:* d, the number of points and the weights enter nowhere, so c_0 is absolute. The hypothesis ε ≤ 1 is used in Case 1.

**Theorem 5 (b).** If dt−β > d−1, then 1−t < ε/d with ε = 1−β ∈ (0,1], so x satisfies the hypothesis of Proposition 6 for d ≥ 1000. The comparison 1+ε/(d−1) < 1+c_0ε holds for d ≥ d_0. In the other case the strict sign comes from (2.2).

## 3. Numerical tests (`code_audit_A/`; evidence only, except the ball arithmetic)

1. `check_part2.py`: the end points in ball arithmetic; the inequality Ω ≥ bound on a grid of 2001×2001 points for d = 4,…,12 (minimum 0, at s = t = 1); stochastic ascent for (d+1)|g−o|/((d−1)W) with ±e_1 ∈ K: 0.993, 0.990, 0.982, 0.964 for d = 3, 4, 5, 6 (needles; bound 1); general contact sets in d = 3: 0.916, no counterexample to the conjecture for d = 3.
2. `check_prop6.py`: (4.1), (4.2), (4.5) and the identity A = 2N+2E_* for 60 000 random configurations, also nearly antipodal ones: no violation. The conditional mean is at least 9 times the bound (4.7). The smallest quotient (W−1)/ε found is 0.20–0.21 for n = 2, 3, 5, 9, 17, at ε = 1; the triangle conv{p,−p,v}, p ⊥ v, gives (√2−1)/2 = 0.207. There is no decrease with the dimension. So the true constant c_0 seems to be about 0.2, and the constant of the proof (about 10^{−25}) is only a matter of convenience.

## 4. Comparison with part 5 of `targets/centroid-circumcentre-2` (statements only)

| | here | part 5, Theorem 11 | agree? |
|---|---|---|---|
| constant | κ_d = (d−1)/(2(d+1)γ_d) | the same | yes |
| diam K = 2R | d ≥ 4, strict | d ≥ 4, strict | yes, identical |
| all K | d ≥ d_0, d_0 not estimated | d ≥ 20, by hand | consistent; **part 5 is stronger** |
| optimality | every d ≥ 2, needles | every d ≥ 2, needles | yes, identical |
| d = 2 | false: 0.26250 > π/12 | larger constant: 0.3353/(2γ_2) = 0.2633 | consistent |
| d = 3, extremal bodies for R | – | 0.4704 < ½ | consistent with κ_3 = ½ |

If part 5 is verified, Theorem 5 (b) is contained in it. Proposition 6 is then not needed for N121, but it is of independent interest. For (a), part 5 uses the computer-assisted Theorem 7 only for d = 4. I compared statements and did not audit part 5.

## 5. Literature and novelty

- J. Linhart, *Kantenlängensumme, mittlere Breite und Umkugelradius konvexer Polytope*, Arch. Math. 29 (1977), 558–560: title and pages confirmed at Crossref (the reference list of the next paper has "Körper" by mistake).
- K. J. Böröczky, D. Hug, Proc. Amer. Math. Soc. 148 (2020), 4907–4922, arXiv:1909.00782, Theorem 1.4: (i) V_1(K) ≥ 2R(K) with equality only for segments; (ii) V_1(K) ≤ (2+ε)R(K) implies S ⊂ K ⊂ S+γ_2R(K)√ε·B, constants depending on the dimension. The quotation is correct, and so is the remark that this gives only a term of order ε² in place of ε.
- arXiv and web searches (10:20–10:29 PT): nothing on the centroid, the circumcentre and the mean width.
*Verdict:* Theorem 5 and Proposition 6 (in this form): new as far as I can tell. Theorem 5 (a), (c) were found twice in this project.

## 6. Optional remarks (no fix required)

1. The ledger should say that (a) for d = 4, 5 depends on a computer-assisted theorem (Theorem 7 of the first target, computation for 3 ≤ d ≤ 99).
2. In Section 1 one could state c_0 < 0.21, from the triangle above.

## 7. Accepted wording for the sheet

"Let K ⊂ R^d be a convex body. If d ≥ 4 and diam K = 2R, then |g−o| < ((d−1)/(2(d+1)γ_d))·w̄(K). There is an absolute constant d_0 such that this holds for all K if d ≥ d_0. The constant is sharp in both cases (thin cones that converge to a segment). For d = 2 the inequality is false. Open: general bodies for 3 ≤ d < d_0." If Theorem 11 of part 5 is verified, replace d_0 by 20.
