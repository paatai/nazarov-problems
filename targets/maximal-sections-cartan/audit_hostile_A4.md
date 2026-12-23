Curated by Paata Ivanisvili

# N110: hostile audit A of `constructor_A4.md` (Sp(3)-invariant bodies in ℝ¹⁴, no closeness to the ball)

Object: `targets/maximal-sections-cartan/constructor_A4.md`, md5 fa7406a3dab85b3f399d8974199f08ec, Theorem 19, Corollary 20, Proposition 21, Lemmas 22–25. Tuesday 22 December 2026, from 12:53 PT (end: last line).
I read the text line by line and re-derived every formula by hand. Programs (my own): `code_audit_A/a4_*.py`. No `blind_*` file belonging to this report was opened. (As recorder I had read the blind reconstructions of the first three reports.)

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 19 (P_K, M_K constant ⟹ ball, for every Sp(3)-invariant convex body in ℝ¹⁴) | **VALID**; it is enough that P_K−M_K is constant near {det u = 0} (Section 5, mine) |
| Corollary 20 (exceptional dimensions 5 and 26 only) | **VALID** |
| Proposition 21 (section formula, m = 1, 2, 4) | **VALID** |
| Lemmas 22–25, (5.1), (6.1), (6.2) | **VALID** |

No fix is required. Two remarks on the wording: in Lemma 23 the assumption "M_K constant" is not used; in Lemma 24 "Compare with (3.3)" can be read off orbit by orbit from (1.1) with u = q, T = 0, so no variation of K is needed.

## 2. The formulas, recomputed by hand

- *(2.1) and (1.1).* p = −det Y = ϱ²−(9/4)λ²; ⟨x,u⟩ = −(3λ/2)(α+β)+(α−β)Y_∥; |Y_⊥|² = p−(t+2ℓα)(t+2ℓβ)/(α−β)². The a_i = |v_i|² have the Dirichlet density with the parameters m/2, and the Jacobian is (α−β)/∏(u_i−u_k); the powers of u_i−u_k add up to −(m−1), the factor α−β cancels. Correct, also for ℍ, where w ↦ Yw has the real determinant |det Y|⁴.
- *(3.1).* Proved again for symbolic a, b > 0; the logarithms cancel.
- *Lemma 22, part p−k.* −tT = −t²−2ηt sin ε; the constants 1/1920, 1/61440, 5z+16η² = 5ξ²+η². Correct.
- *Lemma 22, part (k−p)_+.* On {k > p}: x+y ≤ |T|p^{−1/2}+2|ℓT|p^{−1}; the bound CT⁴(p^{−1}+p^{−3}) is integrable against p⁴, uniformly in τ on bounded sets; for fixed p the scaled domain is bounded. g = θ⁴/(24p): the primitive at r_ζ is r_ζ²/4+ℓζr_ζ³/6, integration by parts gives (1/48)∫(R−ℓζ)^{−2}dζ. The factor 5/4 is right.
- *Lemma 23.* First term at t = τ sin ε: (U/2)τ²S sin²ε/cos³ε = (U/2)τ²S(ε²+(7/6)ε⁴+…). The second term is known up to o(ε⁴) uniformly for |t| ≤ c|ε| and is Lipschitz with the constant Cε³ in t, so it moves the maximum by O(ε⁶)+o(ε⁴). Correct.
- *Lemma 24.* ∂_ξ[z⁵(5ξ²+η²)] = 20ξz⁴(3ξ²−η²); the polynomial identity 417−1407v²+495v⁴−81v⁶ = (1−3v²)(417−156v²+27v⁴); Δg = 600(3ξ²−η²)/ξ³. Correct.
- *Lemma 25.* φ(w)−φ(v)−φ′(v)(w−v) = (w−v)²[66−9(w²+2wv+3v²)]; |v|, |w| ≤ 1/√3. Correct.
- *(5.1).* F(u_ε) = −sin 3ε; 28/81, 8/243, 112/729, 10/243. Correct.
- *Section 6.* 112J+960J_3 = 40∫z⁴Λ(ξ²+3η²); (i), (ii); (400/729)√(13/5) = 0.8848. The signs with τ = −J/S are right: −(320/243)τJ_3 = +(320/243)JJ_3/S.

## 3. The points of attack

1. **Order 4 of the maximum.** N = M_K−A_K is of class C⁴ in s near 0 (A_K ∈ H⁷, M_K constant), so its Taylor coefficients are those of the expansion in Lemma 23. No smoothness of K enters: z is Lipschitz, since |ξ′| ≤ 1/√3.
2. **Uniformity near the end points of the arc** (z → 0) and near the walls: the factor p⁴ takes care of both.
3. **"Ball" from one orbit of directions.** (P_K−A_K)(q) = 0 gives Λ = 0 for almost every η in the whole interval, because ξ²z⁴ > 0 there. Correct.
4. **Sp(3) in place of all of O(14).** The other groups of cohomogeneity one in ℝ¹⁴ have g = 1 or an even g (among them g = 6, m = 2); there no closeness is needed. So Corollary 20 is right.

## 4. Independent tests

- *Section formula, exact:* for one orbit and m = 2, 4 the moments E t^k, k = 0,…,4, computed from (1.1) for all u, agree identically in (a,b,ℓ,R) with the invariant theory (E t = 0, E t² = |u|²|x|²/d, E t³ = F(u)F(x)/40 resp. /112, E t⁴ = 3|u|⁴|x|⁴/(d(d+2))); E t⁵ has the right form |u|²|x|²F(u)F(x).
- *Lemma 22, one orbit, 30 digits:* the quotient of the remainder and the predicted fourth-order term tends to 1 with an error O(ε²) (5·10⁻⁵ at ε = 0.005), six cases.
- *Lemma 24:* 12 digits at five points; the mean value over the sphere is right in 15 digits.
- *Section 6:* all inequalities for 4000 random polygons; right side of (5.1)/(P_K−A_K)(q) at most 0.382; Lemma 25 with a quotient ≥ 1.25.
- *The relation ℓ_4(P_K−A_K) = 0 for bodies without smoothness* (eight polygons with 6 to 24 vertices), from (1.1) only: relative error at most 4·10⁻¹⁴. This is also an independent test of Theorem 2 of the first report for m = 4.

## 5. A stronger statement (mine)

**Let K ⊂ ℝ¹⁴ be any Sp(3)-invariant convex body and w(ε) = (P_K−M_K)(u_ε). Then w has a Taylor expansion of order 4 at 0, w = w_0+w_2ε²+w_4ε⁴+o(ε⁴), and (28/81)w_2−(8/243)w_4 ≥ (1−0.885)w_0 ≥ 0, with w_0 = 0 only for balls. So Theorem 19 holds if only P_K−M_K is constant, and only near {det u = 0}.**

*Proof.* For M_K−A_K this is Lemma 23 (valid for all K); for A_K it is the part t = 0 of the proof of Lemma 22: the coefficients are integrals of polynomials over the arc, so they are continuous for the Hausdorff metric. For P_K: write x of norm 1 in the closed chamber as (ℓ,R), R = ξ/√2 ≥ √3/(2√2), ℓ = √(3/2) η. By (1.1) with t = −2ℓu_2−ℓ(x−y)+(x+y)Rσ, −1 ≤ σ ≤ 1,
f_ε(x) := ∫_G|⟨u_ε,g·x⟩|dg = 90(ab(a+b))^{−3}∫∫W(x+y)Ψ dxdy, Ψ = ∫_{−1}^1(1−σ²)|kσ−c|dσ, k = (x+y)R, c = 2ℓu_2+ℓ(x−y).
If |c| ≤ k, then Ψ = Ψ_0 := k/2+c²/k−c⁴/(6k³). If |c| > k, then 0 ≤ Ψ−Ψ_0 = k(4r/3−½−r²+r⁴/6) ≤ Ck r(r−1)³, r = |c|/k. Here r−1 ≤ 2|ℓu_2|/k ≤ C|ε|/(x+y), because |ℓ| ≤ R; and {|c| > k} is contained in a strip of width C|ε| along one of the sides x = 0, y = 0. So the contribution of this set is at most C∫∫_{strip}xy(x+y)[|ε|³(x+y)^{−2}+ε⁴(x+y)^{−3}]dxdy ≤ C|ε|⁵, uniformly in x. The rest is a polynomial in ℓ, 1/R, R with coefficients that are smooth in ε. So P_K(u_ε) = ½∫f_εdS_K has an expansion of order 4, and its coefficients are integrals of continuous functions against the surface area measure S_K, hence continuous for the Hausdorff metric. By Theorem 2 of the first report ℓ_4(P_K−A_K) = 0 for smooth K, and in the limit for all K. With N = M_K−A_K, N(q) = 0, this gives ℓ_4(P_K−M_K) = −ℓ_4(N), and Section 6 of the report, which does not use that P_K or M_K is constant, bounds this by 0.885(P_K−A_K)(q) = 0.885w_0. As ℓ_4(w) = w_0−(28/81)w_2+(8/243)w_4, this is the claim. If w is constant near q, then w_0 ≤ 0.885w_0, w_0 = 0, and K is a ball. ∎

## 6. Literature and novelty

As for the first three reports. The section formula (coordinates: the middle eigenvalue and its eigenline) is an elementary computation of the type used for orbital measures of rank one perturbations; I know no source for (1.1). New as far as I can tell: Theorem 19.

## 7. Accepted wording for the sheet N110

Item (v): replace the exceptional set {5,14,26} by {5,26}, "and not for d = 8" by "and not for d = 8, 14", and at the end "in dimensions 5, 26". Item (vi): after the proof add

```latex
The same holds for the $Sp(3)$-invariant convex bodies in the space $\R^{14}$ of traceless Hermitian $3\times3$ matrices over the quaternions. There the relation between $P_K$ and $A_K$ at $q$ contains also the fourth derivative of $M_K-A_K$; its part that is not quadratic in the
deviation from the ball has a favourable sign, because $\tau\mapsto\tau^4$ is convex, and the Cauchy--Schwarz inequality gives a bound with the constant $0.89<1$.
```

(Final version, 13:05 PT.)
