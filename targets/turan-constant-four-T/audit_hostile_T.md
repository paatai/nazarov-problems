Curated by Paata Ivanisvili

# N129: hostile audit of Theorems T, S, Q (constant 4 without loss for small sets and for small spread)
Audited: n129_T_audit_version.md, md5 c2bcf7696c804e48b136ef9eaa021cdb, completely. Used and audited before: text Z (n129_Z_audit_version.md), exact interval theorem. Started 30 December 2026, 06:06 PT, finished 06:35 PT. No report of a blind reader was opened.

## Verdicts
| Claim | Verdict |
|---|---|
| Theorem Q (at most m zeros in every disc of radius ≤ κ₀m/σ) | **VALID** |
| Lemmas 3.2–3.6, **Theorem S** (i), (ii), (iii) | **VALID** |
| Section 4 (tools), Proposition 5.1 (dichotomy) | **VALID** |
| Lemmas 6.1–6.3, Proposition 6.5 | **VALID** |
| **Theorem T** ((T4) with the exact constant 4, no factor, all lists, all n, \|E\| ≤ δ₀\|I\|) | **VALID** |

No step has to be changed. The issues below are cosmetic, except the note on the relation to Theorem Z.

## Answers to the points to attack
1. **No factor > 1 is lost.** The final inequality is D_E(p;b) ≤ M log(4/|E|) with M = order of p ≤ n−1, and |p(b)| ≤ e^{D_E(p;b)}sup_E|p|; |E| is kept exactly (point 5). The sources of a possible loss and why it is absent: (A) of the dichotomy is an inequality without error term; the steps of text Z cost ≤ log(4/|E|)−1/100; in case (B) every error (ε₇, ε₈, θ) is paid by a fixed gain: log r₀ = log(1/20) per zero if b is close to J (in Case 1 of 6.5 ε₈ is absorbed by the term ε₈χ of N), log(2/3) or log(1/30) per removal for S > 60m, (t₀²/8)/(1+t₀²) per removal for κ₁m < S (critical point of log|p|−mN), log(1−x*) and 4/r₀ per zero left of x* for S ≤ κ₁m.
2. **n = 2, 3, repeated frequencies.** Nothing needs m large. In Theorem Q the errors are uniform in m ≥ 1: I₀(m/2) ≤ 2I₀(m) (m = 1: 1.52), Stirling with e^{1/24} < 1.1, 0.446 < 1.139. H_Λ with repetitions is allowed everywhere (Theorem Q, divided differences, Lemma 3.6, text Z); m = 0 is trivial.
3. **δ₀, κ₁ do not depend on n.** Order: K (absolute) → κ₀(K) → κ₁ = κ₀/50; r₀ = 1/20, K₃ = 60; C₈ → δ₃; then δ₀ such that ε₇, ε₈, η = L^{−2}, θ₁ = C₈L^{−3/2} are small against r₀, κ₁, C₈. In Theorem Q the only step with m in a condition is η < 1/(m+1) in the Reinhardt hull; it is used to contradict the maximality of ρ_*, so κ₀ does not depend on it.
4. **Moving a zero.** See (b) below: monotone in all six real cases; at s = y the function l is smooth; collisions with other zeros are harmless, because q^{(s)} = u₂(w−w(s)) and w is injective and analytic also at the points of t^. Zeros left of x* go to −1 and along the half circle, |s| ≤ 1; the change is ≤ 4/(1−x*) per zero, and this term is really needed (test: −2.9 per zero without it). Complex zeros of the given p do not matter: Lemma 3.6 replaces p by a maximiser with all m zeros in E.
5. **From measurable E to finite unions.** {x ∈ [0,1] : |p(x)| ≤ sup_E|p|} is a finite union of closed intervals and points and contains E. So there is E₁ ∈ Efin inside it with |E₁| = |E| exactly. The shape of E plays no role.
6. **Dichotomy.** It is a property of E alone: if one p (S ≤ 4m, any m) violates (A), then w_E is concentrated on an interval of length ≤ 10L^{−2} up to mass C₈L^{−3/2}. The balance is −mθL+0.7mθL; C₈ is chosen after the absolute constant of the error CmL^{−1/2} and before δ₃.

## Issues (cosmetic, with texts)
1. *2.2.* "There are absolute K ≥ 10⁶ and κ₀" is misleading: the proof needs K^{1/4} ≥ 32 and (1/8)log K much larger than 2 (the tail e^{−m((1/8)log K−2)} has to be small for m = 1, too). Text: "There are absolute constants K (large) and κ₀ > 0".
2. *Lemma 6.2.* "∫_{E∩J}log⁺(1/|y−w|)dw_E ≤ L+3": Lemma 4.1 (c) gives L+2log 2+2+o(1) = L+3.39. Write "≤ L+4". Nothing else changes.
3. *2.3.* Write "for 0 < η < 1/(m+1)" and "(η may depend on m; κ₀ does not)".
4. *Relation to text Z (for the integrator).* For |E| ≤ δ₀|I| Theorem T contains Corollary Z1 with ε = 0; only the gain e^{−(n−1−m_*)/200} of Theorem Z is not in T. So Theorem T should be the main statement, and Lemmas 1–6, Proposition 5 and Step 2 of Proposition 7 of text Z its tools. New statement for the sheet: the constant 4 is exact for all small sets; open are only the ratios δ₀ < |E|/|I| < 1−c (near 1 the theorem of the sheet N234 gives more).

## The points that decide the validity, own derivation
**(a) Theorem Q.** Let p have m zeros in D(0,1), none else in D(0,K), κ = σ/m small. g = p/∏(z−t_j) satisfies |zg′/g| ≤ 36m/√K on |z| ≤ K/4 (growth (2.1) + Harnack), so ψ = zp′/p = m(1+O(K^{−1/2})) for √K ≤ |z| ≤ K/4. Laplace transform on the ray through z₀: the exponent is −mE₀(x)(1+O(ε₂)), so B(ψ/z) = z p(z)e^{−ψ}I₀(1+small), uniformly in m ≥ 1. Winding numbers on |ζ| = mK^{−3/4}: z: −1, p(z): −m, so B: −(m+1) and A = B∏(ζ−ν_j): 0. So A has no zeros in this disc, and ζB′/B = −(m+1)+small for 1000σ ≤ |ζ| ≤ s₀/2. The inverse transform is again a one-point saddle integral, and p ≠ 0 for K/2 ≤ |z| ≤ 2K. Continuation: I(X) = ∏j!·det(f_j(x_k))/∏(x_k−x_j) is entire, I(0) = 1; if I ≠ 0 on Ω(ρ), then also on the Reinhardt domain with 2Kρ in place of Kρ, hence (1/I is holomorphic there) on its logarithmically convex hull, which contains Ω((2K)^ηρ).
**(b) Moving a zero (x* < 1 fixed, κ := log(Y/Y₀), |κ| ≤ 2·10⁻⁴|y−s||x*−s|).** With Y₀ = 1/(y−s)−1/(x*−s):
| s moves | y | (y−s)Y₀ or \|s−y\|\|Y₀\| | conclusion |
|---|---|---|---|
| right, s > x* | y > s | (y−x*)/(s−x*) ≥ e^{y−s} | Re Y ≥ 1/(y−s) |
| right | x* < y < s | (y−x*)/(s−x*) ≤ e^{−(s−y)}, Y₀ < 0 | \|Y\| ≤ 1/(s−y) |
| right | y < x* | Y₀ > 0 | Re Y > 0 > 1/(y−s) |
| left, s < x* | y < s | (x*−y)/(x*−s) ≥ e^{s−y}, Y₀ < 0 | Re Y ≤ −1/(s−y) |
| left | s < y < x* | (x*−y)/(x*−s) ≤ e^{−(y−s)/2} | Re Y ≤ 1/(y−s) |
| left | y > x* | Y₀ < 0 | Re Y < 0 < 1/(y−s) |

The bound for κ is the area theorem in D(0,100): |B(a,b)| ≤ ρ²/((ρ²−|a|²)(ρ²−|b|²)), ρ = 100, integrated over [s,y]×[s,x*]. When all zeros are at 1, the function is φ^Λ, and r(log|φ|)′ = −r²V(1+θ)/((m+1)(m+2)) ≤ 0.
**(c) Concentrated sets.** The induction in 6.5 is right: if b is an inner maximum of log|p|−mN on X_−, then Re(p′/p)(b) = mN′(b) ≤ −m(1−40ε₈)/(1−b), and one extreme frequency has |Im(p′/p)(b)−λ| ≥ sm/2. So (1−b)|p~(b)/p(b)| ≥ m((1−40ε₈)²+t²)^{1/2}, t = s/40, while the mean of log|p~/p| is ≤ log(4m/|E|)+log(1+80ηt)+ε₇. For t ≥ κ₁/40 this is a gain that does not depend on m, s. The end point b = a_J−r₀ is treated by Lemma 6.2 (S ≤ 60m) or by the factor 2/(sr₀) ≤ 2/3.

## Own tests (folder n129_T_audit_code; no proof)
- `t1_q_and_s.py` (50 digits). *Theorem Q*, m = 1,…,6: smallest |I(X)| over random and adapted pairs with |ν| ≤ 1, |X| ≤ cm: ≥ 0.71 for c = 0.05, ≥ 0.10 for c = 0.3, 0.027 for c = 0.45, m = 6; no zero of I found; this agrees with Remark 2.4 (κ₀ < 1/2). *(3.2)*, *Theorem S (ii)*, *Lemma 3.4* for spreads 0.01m … 2m, m ≤ 5: no violation; equality in (3.2) only if all zeros are at 1 (difference 10⁻⁴⁹); without the k₀ term (3.2) fails by up to 2.9 per zero; |θ(r)| ≤ 0.001 for spread 0.1m, ≤ 0.115 for spread m (> 1/8 only for larger spread).
- `t2_functional.py`: F = [log max_I|p|−∫log|p|dw_E]/m−log(4/|E|), maximised over the zeros in E and the gaps, n = 2,…,6, |E| = 0.001,…,0.8, E with 1–3 intervals (several hundred optimisations in all runs): F ≤ 0 always; the value 0 is approached only by p close to a polynomial with all zeros at one end of I, E = [0,δ]. So the functional is sharp, and there is no hidden room. (A first version gave positive values, +0.0002 with 32 digits and up to +1.3 for spread > 2π; both were errors of my quadrature: too few digits, and additional zeros of p in E sitting on a node. Recomputed: −4·10⁻⁶, −0.395, −0.637, −0.119.)
- `t3_quotient.py`: sup_I|p|/sup_E|p| for the best set E of measure 0.03,…,0.9, n = 2,…,6, real and complex zeros, gaps from 10⁻⁶ (almost repeated frequencies) to 30: at most 0.4984·(4/|E|)^{n−1}, for small spread (Theorem S) and in general.
