Curated by Paata Ivanisvili

# Hostile audit A2 — `busemann-k-intersection-2`, part 2 (problem N118)

Audited file: `constructor_A2.md`, md5 10cbe15ab5498b9b090df5bc4bcdce1c. Audit of 22 December 2026, 05:37–@@END@@ PT, after the audit of part 1 (`audit_hostile_A.md`). No `blind_*` file of the target was opened.
Notation of the audited file: p = n/(n−k) ∈ (1,2), q = n/k > 2, Λ = T_k/T_k1 with multipliers m_j on H_{2j}, R(f) = ‖Λf‖_q/‖f‖_p, V_k(K) = |{|(‖·‖_K^{−n+k})^| > 1}|, d(K) = inf_E|K △ E|/|K| over centred ellipsoids E.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Theorem C (local theorem in the volume metric, all n ≥ 2, all real 0 < k < n/2, quadratic rate) | **VALID** | new as far as I can tell |
| Theorem C′ (functions, any sign) | **VALID** | new as far as I can tell; standard scheme |
| Corollary D (isotropic constant close to that of the ball) | **VALID**; a direct proof with an explicit rate is in Section 4.1 | new as far as I can tell |

**Overall: VALID WITH FIXES** (three small corrections of the text, Section 3; no gap in a proof).
The conjecture for k ∤ n stays open. Theorem C is local: δ depends on n and k and comes from the smallness conditions in Lemma 3 and Proposition 4, it is not computed.

## 2. What was checked

1. **L^p expansion with p < 2.** The second variation of ‖·‖_p^p is not defined on L^p, and no Taylor expansion of |1+h|^p is used where |h| is not small. Lemma 2(a) is a pointwise lower bound with t² for |t| ≤ τ and |t|^p for |t| > τ. It is true: |1+t|^p−1−pt is strictly convex with minimum 0 only at t = 0 and is asymptotic to |t|^p. Only a *lower* bound of ‖1+h‖_p and an *upper* bound of ‖1+Λh‖_q are needed, and the linear terms vanish because ∫h = ∫Λh = 0. Lemma 2(b) is true because q > 2.
2. **The remainder D.** ‖h‖_p^p ≤ D^{p/2}+D and D ≤ ‖h‖_p^p are correct, so D → 0 if and only if ‖h‖_p → 0. All error terms are O(D^s) with s ∈ {2/p, 2, q/2}, and each s > 1, because p < 2 < q, that is, because k < n/2. The mixed term between h₁ = h1_{|h|≤τ} and h₂ is treated by (1+κ), (1+1/κ), and ‖Λh₂‖_2 ≤ C‖h₂‖_p is Lemma 1.
3. **Lemma 1.** f_[k] ∈ L^{p,∞}(ℝⁿ), the Fourier transform maps L^{p,∞} to L^{q,∞} (real interpolation, 1 < p < 2), and the L^{q,∞} quasi-norm of a function homogeneous of degree −n/q is n^{−1/q} times its L^q(S) norm. L^p(S) → L²(S) by duality from H^{σ₀}(S) ⊂ L^q(S), σ₀ = n/2−k; the condition is n−2k ≥ 0; for 2σ₀ ≥ n−1 it is trivial. Correct. (The first bound is also Yaskin's Theorem 2.)
4. **Which eigenvalue is critical.** In direction h ∈ H_{2j} the second variation of log R is −½((p−1) − (q−1)m_j²)‖h‖²₂. For j = 1, (q−1)m₁² = ((n−k)/k)(k/(n−k))² = p−1 exactly: this is the zero mode of the orbit GL(n)·1, and H_2 is the whole tangent space of the ellipsoids modulo scaling. For j ≥ 2 the gap is (p−1)(1−(m_j/m₁)²) ≥ (p−1)(1−((2+k)/(2+n−k))²) > 0, since |m_j| decreases, and this is true exactly when k < n−k. So 0 < k < n/2 is enough and nothing about divisibility is used. For k > n/2 the sign is reversed, as it must be.
5. **Truncation and orthogonality.** h₁ is not orthogonal to H_0+H_2, but ‖P_ih₁‖_2 = ‖P_ih₂‖_2 ≤ C‖h₂‖_1 ≤ Cτ^{1−p}∫|h₂|^p ≤ CD, which contributes O(D²). Correct.
6. **Lemma 3.** ‖π_Af‖_p^p = |det A|‖f‖_p^p; ∫(π_Af)Y dσ = |det A|∫f(φ)|Aφ|^{−k}Y(Aφ/|Aφ|)dσ (integral of a function homogeneous of degree −n). So the equations are linear in f ∈ L¹(S) with coefficients that are smooth in A; at f = 1 the derivative in S is (n−k)θ·Sθ, an isomorphism of the traceless symmetric matrices onto H_2, also for n = 2. The implicit function theorem gives |c−1|+|S| ≤ C‖f−1‖_1. Correct.
7. **Invariance** R(π_Af) = R(f): exponents 1−1/q = 1/p. Correct; dist is invariant too.
8. **Signs.** f and h are only assumed real; a ≠ 0 follows from 2δ < 1, and R(−f) = R(f). For f = f_K > 0 the nearly best a is positive, because a ≤ 0 would give ‖f_K−af_E‖_p ≥ ‖f_K‖_p.
9. **From C′ to C.** V_k(K)/V_k(B_K) = R(f_K)^q. |a^{1/p}−b^{1/p}|^p ≤ |a−b| gives dist(f_K)^p ≤ d(K); |x^p−y^p| ≤ p|x−y|(x^{p−1}+y^{p−1}) and Hölder give d(K) ≤ C dist(f_K). Correct. If I_kK exists, then |I_kK| = (k/(n−k))^{n/k}V_k(K), also for continuous ρ_K (uniform approximation, Lemma 2.4 of the project's paper), so |I_kK|/|I_kB_K| = V_k(K)/V_k(B_K).
10. **Optimal rate.** For f = 1+εh with h ∈ H_4 smooth, log R = −½ε²(p−1)(1−(m₂/m₁)²)‖h‖²₂+O(ε³), and d(K) ≥ cε, because the ellipsoids near B differ from 1 by H_0+H_2 up to O(ε²). Correct.
11. **Corollary D.** Weak limits, tightness from ∫|x|² bounded, the bathtub principle, |K_i △ B| = 2|B|−2|K_i∩B| → 0. Correct for star bodies (only measurability is used), also the remark that L_K ≥ L_B with equality only for ellipsoids.
12. **Comparison with Yaskin.** His Theorem 5 (arXiv:2208.03882) assumes that K is close to the ball in the Banach–Mazur distance. Theorem C is a real extension also among the bodies for which I_kK exists; see Section 4.2.

## 3. Required fixes (text only)

1. **Section 3, proof of C.** "Let ‖f_K − af_E‖_p ≤ 2 dist(f_K)‖f_K‖_p" is not possible in general if dist(f_K) = 0. Write (dist(f_K)+ε′)‖f_K‖_p with ε′ > 0 and let ε′ → 0 at the end. (If dist(f_K) = 0, then R(f_K) = 1 by continuity, and C′ says that K is an ellipsoid.)
2. **Lemma 2(a), proof.** The function with a positive minimum (infimum) on |t| ≥ τ is φ(t)/|t|^p, not φ.
3. **Credits.** Give the sources: Christ, arXiv:1406.1210, Theorem 1.1 (the same form of the remainder, squared L^p distance with 1 < p < 2, for the Hausdorff–Young inequality) and Figalli–Zhang, Duke Math. J. 171 (2022), arXiv:2003.04037 (elementary inequalities for p < 2).

## 4. Additions of the auditor

### 4.1 Corollary D without compactness
**Claim.** For every star body K in ℝⁿ, n ≥ 2: d(K)² ≤ C_n((L_K/L_B)²−1). Hence Corollary D holds with η = c(n)δ², δ from Theorem C, and for these K, V_k(K)/V_k(B_K) ≤ exp(−c d(K)²).

*Proof.* Both sides are GL(n)-invariant, so let |K| = |B| = ω and S_K = L_K²ω^{1+2/n}I. Then (L_K/L_B)²−1 = (∫_K|x|²−∫_B|x|²)/∫_B|x|². Let m = |K∖B| = |B∖K| ≤ ω. We have ∫_K|x|²−∫_B|x|² ≥ ∫_{K∖B}(|x|²−1)dx, and among all sets of measure m outside B this integral is smallest for the shell {1 < |x|ⁿ < 1+m/ω}, where it equals ∫_0^m((1+v/ω)^{2/n}−1)dv ≥ (2^{2/n}−1)m²/(2ω), because (1+t)^{2/n}−1 ≥ (2^{2/n}−1)t for 0 ≤ t ≤ 1 by concavity. Since |K △ B| = 2m, the claim follows. ∎

### 4.2 Theorem C covers new bodies for which I_kK exists
Let 1 < k < n/2 be an integer (for k = 1 the body I_1K always exists). Let g_r be a smooth even bump of height 1 on two opposite caps of angular radius r, and f = 1+Mg_r with M = ar^{−(n−1−k)}, a > 0 small. With G as in Lemma 2.1(b) of the project's paper for g_r and k, |Ĝ(ty)| ≤ C_Nr^{n−1}(1+t(|x₀·y|+r))^{−N} for |y| = 1, x₀ the centre of the cap, so by T_kg_r(y) = ∫_0^∞Ĝ(ty)t^{k−1}dt we get |T_kg_r| ≤ Cr^{n−1−k}. So T_kf > 0 if a is small, and I_kK exists for K with ρ_K^{n−k} = f. Moreover max ρ_K → ∞ and ∫(f^p−1)dσ ≤ CM^pr^{n−1} = C′r^{k/(n−k)} → 0 as r → 0. These K are not close to an ellipsoid in the Banach–Mazur distance, but d(K) → 0, so |I_kK| < |I_kB_K| for small r by Theorem C.

## 5. Numerical checks (`code_audit_A2/part2_check.py`, output `part2_check.txt`; zonal functions, 400 even harmonics, independent of the author's code)

(n,k) = (5,2), (7,2), (8,3), (5,0.7).
- The exact second variation agrees with a finite difference to a relative error ≤ 2·10⁻⁴; in H_2 it vanishes (10⁻⁷).
- Proposition 4: 300 random h ⟂ H_0+H_2 per pair, 10⁻³ < ‖h‖_p < 0.2, max|h| up to 2·10⁶: log R(1+h)/D ≤ −0.049 in all cases.
- Section 4.2: spikes with max ρ_K up to 12 and T_kf ≥ 0.18·T_k1 > 0; log R < 0 in all cases.
- Section 4.1: 300 star bodies per pair: d-type quotient (|K △ B|/|K|)²/((L_K/L_B)²−1) ≤ 5.3 in isotropic position; log R < 0 in all cases.

## 6. Literature

Checked: Yaskin 2024, Christ 2014, Figalli–Zhang 2022, and arXiv:2607.09412 (July 2026; quantitative stability of the operator I² near the ball in H^s(S^{n−1}), s > (n−1)/2, a different statement: near-fixed points of I², uniform closeness). Searches (arXiv, OpenAlex citations of Yaskin 2024 and of the related papers, web) gave no local theorem for k-intersection bodies in the volume metric and no statement like Corollary D.

## 7. Wording that I accept on the sheet

> **The conjecture near ellipsoids, in the volume metric.** Let n ≥ 2 and 0 < k < n/2. There are δ, c > 0 depending only on n and k such that for every origin-symmetric star body K for which I_kK exists and for which d(K) = inf_E|K △ E|/|K| ≤ δ (E centred ellipsoids), |I_kK| ≤ e^{−c d(K)²}|I_kB_K|; so equality holds only for centred ellipsoids. The exponent 2 is optimal. Yaskin proved |I_kK| ≤ |I_kB_K| for bodies close to the ball in the Banach–Mazur distance; here K may have long thin spikes. For (n,k) = (5,2) this is the conjecture in a neighbourhood of the ellipsoids.
>
> **Consequence.** There is η = η(n,k) > 0 such that the conjecture holds for all K with L_K ≤ (1+η)L_B, L = isotropic constant.
>
> The proof follows the scheme of Bianchi–Egnell and Christ: normal form modulo GL(n), a pointwise inequality that replaces the second order expansion for p < 2, and the spectral gap of T_k beyond the harmonics of degree 2.

Not acceptable: "the conjecture holds for (5,2)" without the words "near ellipsoids"; any explicit value of δ or η.
