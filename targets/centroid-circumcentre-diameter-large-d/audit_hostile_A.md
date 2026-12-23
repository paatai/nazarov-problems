Curated by Paata Ivanisvili

# Hostile audit A of `targets/centroid-circumcentre-diameter-large-d/constructor_A.md` (N121; Theorems 1, 2)

Files audited: `constructor_A.md`, md5 e85b252ea6b14bf968e639c4a0e2d6ce (version of 11:01 PT; the version of 11:00 PT had another md5), and `corrections_A.md`, md5 e50bbdc10f796aa8801b41cc861f97d2 (11:04 PT, read after my first verdicts were on file). Tuesday 22 December 2026, start 11:01 PT, first version 11:04 PT, **FINAL 11:19 PT**. No `blind_*` file of the target was opened. Programs: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (a): G_d > √((k−1)/(2(k+1)))·(d−k+1)/(d−k+2), 2 ≤ k ≤ d−1; G_d > (1/√2)(d−1)/(d+3), d ≥ 3; G_d > (d−2)/(2(d−1)) > c_d/2, **every d ≥ 5** | **VALID** |
| Theorem 1 (b): \|g−o\| ≤ (1/√2)(1−4/d+Cd^{−3/2})·diam K for every d ≥ 2 and every K, C absolute | **VALID** |
| Theorem 2 (i), (ii): nearly extremal bodies | **VALID** |

No mathematical fix. One required fix of wording, in the proposed sheet text only (F1, Section 6). Novelty: new as far as I can tell. N121 stays partial.

## 2. The points of attack

**Theorem 1 (a).**
- *K_ε.* Convex (ball, cylinder over P, circular cone with 0 < ε ≤ π/4); it contains the unit vectors (q_j,0) with 0 in their convex hull, so o = 0 and R = 1. Diameter: ⟨ξ,ξ'⟩ ≥ −1/(k−1) on P×P by bilinearity, ⟨z,z'⟩ ≥ 0 because 2ε ≤ π/2. It is exactly √(2k/(k−1)) for every ε, so no limit is needed for D.
- *Centroid, ε → 0, strictness.* |z| and z/|z| are independent; E|z| does not depend on ε. So the strict inequality of Jensen (X is not constant) survives the limit.
- *Range of k.* n = d−k+1 ≥ 2 is used in (E X^{n/2})^{1/n} ≥ (E X)^{1/2}; for n = 1 this step fails, so k ≤ d−1 is right. The two choices k = (d+1)/2 and k = d/2+1 are ≤ d−1 for all d ≥ 3, d ≥ 4. Moments of the uniform distribution on a simplex, E_P|ξ|² = 1/(k+1), and the polynomial 4d³+16d²+12d−16: recomputed.
- *c_d < (d−2)/(d−1) for d ≥ 5.* η = 1−2/(d(d−1)), the constant 4 in q_d, Bernoulli, q_6 < 0.546, and for d = 5 the cubic bound (0.004747 < 0.00475 < 0.00492): recomputed by hand and in ball arithmetic. Left side minus right side of the equation for c_d is strictly decreasing in γ, so the sign decides. The margin for d = 5 is small (c_5 = 0.74812 < 0.75) but rigorous. For d = 3, 4 the comparison fails, as it must: c_3 > 1/2, c_4 > 2/3.

**Theorem 1 (b).**
- *Step 1.* (4.1) is exact. If τ > 4(1+δ)/d, nothing is left to prove. Otherwise δ ≤ 2τ gives δ ≤ 8/(d−8), and E u, E|x'|², δ ≤ C/d with absolute constants. *Few contact points* cause no problem: k points give δ ≥ 1/(k−1), so for bounded k one is in the first case for large d. *Small d:* C ≥ 4√d_0 and Jung. So C depends neither on K nor on d.
- *Step 2.* (i), (ii) follow from Brunn–Minkowski and one change of sign, with Γ(p+1); Grünbaum's constant 1/e is used for both half-spaces through g. Right.
- *Step 3.* The Lemma N ≤ δ·Id needs only ⟨p_i,p_j⟩ ≥ −δ and Σλ_jp_j = 0. Correct and sharp. c_j ≥ −E u−δ, 1−Λ ≤ Cd^{−1/2}, (4.3), (4.4): right.
- *Step 4.* φ_j ≥ 0 is Lipschitz (b is a seminorm of x', H has a bounded derivative), and p_j ∈ K, so the flux is ≥ 0. (4.6) recomputed; the omitted term −buH'(b)W is ≥ 0 and stands on the smaller side; |β_j| ≤ 2√δ. (d+2)W−2(e+ΛA) = (d+2)a+2e because (d+2)A = 2. (4.5) recomputed.
- *Step 5.* Every term checked. In R_1 only c_j ≤ ε is needed (negative c_j help); Σ_Jλ_jc_j ≤ 0 in R_2; the cubic term is ≤ (Σ_Jλ_jℓ_j⁴)^{1/2} because bH ≤ 1, and its mean is ≤ Cd^{−3/2} by Step 2 (ii).
- *Step 6.* The error C(E e²)^{1/2} alone would only give d^{−5/4}; it is absorbed by E a*/(2δ), which was kept in (4.3). Right.

**Theorem 2.** E(b−δ)² = o(d^{−2}) from the square completed in (4.3); Borell's lemma for the moments of b; (5.1); the second relation with h = 1. All terms of order o(d^{−2}) checked, including those that the file does not list. (5.2) together with (θ−1)+(υ−1) ≤ 2+o(1) and θ ≥ 1 (Jung) forces θ, υ → 2. (ii): the rank of N is ≥ 1/δ for every admissible choice of the p_j. Both parts are sharp for the bodies of (a) with k ≈ d/2.

**Remarks in Section 6** (k contact points: diam K ≥ √(2k/(k−1))·R; G_d ≤ (1/√2)(d/(d+1))^{3/2}): right.

**`corrections_A.md`:** all six items are right and complete as far as I can see. Item 1 is a prudent correction; the withdrawn sentence is probably true (Section 3, item 5).

## 3. Own tests (`code_audit_A/`; items 1, 2 rigorous, the rest evidence only)

1. `check_lower.py`, ball arithmetic: c_d < (d−2)/(d−1) for 5 ≤ d ≤ 150; the numbers for d = 5, 6, 7.
2. The bound with the stated k is > (1/√2)(d−1)/(d+3): exact integers, 3 ≤ d < 2000.
3. Genuine bodies K_ε in R⁵, R⁶, R¹⁰, R²⁰ (random points, ε = 0.1 or 0.05): |g|/diam = 0.3885, 0.4179, 0.5016, 0.5888, above the elementary bounds and above c_d/2.
4. `check_upper.py`: the Lemma for 20 000 random contact sets (largest |N|/δ = 1.000000); (4.6) by differentiation in the complex plane (relative error 3·10^{−15}); (4.3), (4.4), (4.7), (4.8) and the sign of the flux for cones about regular simplices, d ≤ 400, and for 1206 random configurations with unequal weights, 558 of them with contact points outside J: no violation. *Disclosure:* my first run showed negative fluxes. The cause was my sampling (the weights were concentrated on a few points); with correct sampling all values are ≥ 0 up to about two standard errors.
 For k ≈ d/2: d(1−√2|g|/D) = 3.68, 3.82, 3.92, 3.96 for d = 50, 100, 200, 400; for k = d/4 it is about 5.2 (theory 16/3); (θ−1)(υ−1) tends to 1 in both cases, in agreement with (5.2).
5. `check_not_optimal.py`: cutting K_ε by slightly inclined planes through the facets of P does not change o, R and diam K, and it increases |g| for d = 5,…,10, 12, 15, 20, 30 (best k). So the bodies of (a) are not optimal in these dimensions.

## 4. Comparison with Proposition 4 of `targets/centroid-circumcentre-3/constructor_A.md` (Δ_d = G_d)

| Proposition 4 there | here |
|---|---|
| (i) Δ_d < 1/√2 | weaker than G_d ≤ (1/√2)(d/(d+1))^{3/2} (Section 6) and than Theorem 1 (b) |
| (ii) Δ_d → 1/√2 | contained in Theorem 1, now with the rate 4/d |
| (iii) Δ_d > c_d/2 for d ≥ 5, ball arithmetic for d ≤ 20 | the same statement, by hand |
| Δ_5 > 0.3905, table of numerical values | consistent; the numbers for single d there are better than the elementary bound (0.3750 for d = 5) |

No contradiction. For d = 10 the exact value (3.1) with k = 5 is 0.5047, slightly above the entry 0.501 of the table there. *For the recorder:* after this theorem Proposition 4 (ii), (iii) need not be stated separately, and no computation is needed for (iii). The body for k = 3 is the one that I proposed as a remark in `centroid-circumcentre-3/audit_hostile_A.md` (Section 6); the constructor states that he opened no audit file.

## 5. Literature and novelty

arXiv, Crossref and web searches, 11:13–11:15 PT: for this pair only the planar papers (Eggleston 1969, Dutkevich 1976, Scott 1989) and Jung's theorem. The tools are standard and correctly quoted.
*Verdict:* Theorem 1 (b), the rate in (a), and Theorem 2: new as far as I can tell (short search). G_d > c_d/2 for d ≥ 5 was known in this project.

## 6. Fixes

- **F1 (required, sheet text in Section 9 only).** The sketch of the upper bound uses all contact points. The proof does not work in this form: contact points with ⟨g,p_j⟩ > d^{−1/2} have to be left out, and their contribution is absorbed by a part of ½E|x−g|². Replace from "so with b(x)²" to the end of the sketch by:

```latex
so with $b(x)^2=\sum_{j\in J}\lambda_j\ip{x-g}{p_j}^2$ we get $\tau\ge\mathbb E(u+b)$. Here $J$ is the set of the contact points with $\ip g{p_j}\le d^{-1/2}$; the others have total weight $O(d^{-1/2})$.
Integrate the divergence of the fields $u\,H(b)(\ip{x-g}{p_j}+A)^2(x-p_j)$, $j\in J$, $A=\frac2{d+2}$, $H(b)=(2A-b)^+/(b^2+A^2)$, over $K$ and add with the weights $\lambda_j$. The fluxes are nonnegative, and this gives
$\mathbb E(u+b)\ge2A$ up to $O(d^{-3/2})$ and one term that is absorbed by the part of $\frac12\mathbb E|x-g|^2$ that belongs to the contact points outside $J$.
```

- *Optional.* Use the wording of `corrections_A.md`, item 1. Say that (ii) of Theorem 2 is sharp (bodies of (a), k ≈ d/2). The letter e has three meanings (unit vector, Euler's number, Σ_Jλ_jℓ_j).

## 7. Accepted wording for the sheet

The theorem in Section 9 is correct as it stands; the sketch with F1. Open, item (2): "the best constant relative to the diameter for each fixed d ≥ 3 (for d = 3, 4 the value c_d/2 is possible; for d = 2 it is known, Eggleston)". Do not call the error term d^{−3/2} sharp: this is not known. The bodies of (a) with k ≈ d/2 give 1−4/d+O(d^{−2}), so the lower bound shows no loss of order d^{−3/2}.
