Curated by Paata Ivanisvili

| claim | verdict |
|---|---|
| Lemma 1 | **VALID** |
| Theorem P, h\|I\| ≤ 2 | **VALID** |
| Theorem P, h\|I\| > 2 | **VALID** (the quoted theorem was opened and is quoted correctly; the part that is used has two other sources, Section 3.3) |
| "4 is the best absolute constant" | **VALID** |
| Theorem P′ (products with different steps) | **VALID** |
| Example against the log-mean form | **VALID** (limit 0.0215137302…) |
| Proposition 2 (i), (ii), also the second inequality of (i) in constructor_A2.md | **VALID** |

Fatal: 0. To be fixed: 1 (credit only, no influence on the proof). Cosmetic: 6. An optional stronger form with proof is in Section 5: the factor ½ can be added, and then the constant is exact for every N.

# N129, Theorem P: hostile audit of `targets/turan-measurable-sharp/constructor_A2.md`

md5 eb314d91eb5d6971bf4797b208208cfc; statements_A2.md md5 a9c6b4087f79839133f10de7a34165ff. Started 29 December 2026, 19:55 PT, finished 20:20 PT. Not opened: n129P_blind_reconstruction.md, n129P_blind_code and all other files on blind reconstructions. Programs: `n129P_audit_code/`.

## 1. Table: step – what I checked – result

L = |I|, δ = |E|, M = sup_E|p|, N = the given bound for the degree.

| step | what I checked | result |
|---|---|---|
| E compact | sup over a compact part of E is ≤ sup_E, \|K\| → \|E\|; the bound is continuous in \|E\| | correct |
| maximum point x | p is continuous on the closed interval, sup_I = max over the closure of I; Lemma 1 is applied to the closed interval; x may be an end point | correct |
| Lemma 1, reduction to S_t/S_x | \|sin(u+iv)\|² = sin²u+sinh²v; R² ≥ min(1, S_t²/S_x²); S_x = 0 gives R ≥ 1; α is taken mod 2π/h | correct |
| Lemma 1 (i) | \|t−α\| ≤ L < π/h because hL ≤ 2 < π; monotone and concave on [0, π/h] | correct |
| Lemma 1 (ii), ϱ+L ≤ π/h | r_t/r_x ≥ (r_t−ϱ)/(r_x−ϱ) ⇔ r_t ≤ r_x; r_x > ϱ in this case | correct |
| Lemma 1 (ii), ϱ+L > π/h | \|h(α−t)/2−π/2\| ≤ hL/4+hL/4 ≤ 1 | correct |
| same x for all factors | Lemma 1 holds for every x ∈ I with nonzero denominator; it is not used that x is the maximum of a factor; p(x) ≠ 0 gives nonzero denominators | correct |
| Pólya | applied to Π(t−z′_k) with real z′_k only (after the pointwise comparison), c = L^m(cos 1)^{−l}M/\|p(x)\| > 0; the inequality is true with 4(c/2)^{1/m} (program polya.py: 20,000 cases, ratio ≤ 1, = 1 for Chebyshev zeros) | correct |
| cases m = 0, l = 0, M = 0, constant factors, deg P < N, deg P = 0 | 4L/δ ≥ 4 > 1/cos 1 = 1.8508…, so missing factors do no harm | correct |
| folding (3.1) | one of the m intervals of length 2π/h contains a part of E of measure ≥ δ/m; its image has measure ≥ hδ/m; E* is compact | correct |
| Tikhonov–Yuditskii | arXiv:1809.09726v2, p. 3, Theorem 1.2: algebraic polynomials of degree n (all n, not only even n), E ⊂ circle measurable, \|E\| ≥ 2π−s, 0 < s < 2π, bound T_n(sec(s/4)) on the whole circle | quoted correctly |
| T_N(1/cos(s/4)) ≤ cot(\|E*\|/8)^N ≤ (8/\|E*\|)^N | (1+sin(s/4))/cos(s/4) = cot(\|E*\|/8), \|E*\|/8 ≤ π/4 | correct |
| \|E*\| = 2π; 2 < hL < 2π (I shorter than a period) | first case: closed set of full measure; second case: m = 1, the bound is for the whole circle, so also for I | correct |
| 2m ≤ hL | m = 1: hL > 2. m ≥ 2: 2m < 2ϑ+2 < 4ϑ < 2πϑ = hL. The quotient hL/(2m) is 1 at hL = 2+ and π/2 at hL = 2π+ | correct |
| \|E\| close to \|I\|, \|E\| = \|I\| | 4L/δ ≥ 4 is the only property that is used; nothing is divided by L−δ. For δ = L, hL = 2+ the estimates (3.1), cot u ≤ 1/u, 2m ≤ hL give exactly 4^N, and the true ratio is 1 | correct |
| suprema | sup_E is taken over the points of E, so also over compact parts; sup_I is attained on the closure of I; the supremum in the definition of A_N need not be attained, and Proposition 2 assumes attainment only in (ii) (ε = 0) | correct |
| sharpness of 4 | ((e^{iht}−1)/(ih))^k → t^k; T_N(2/δ−1)^{1/N}·δ → (1+√(1−δ))² → 4 | correct |
| Example | derived: 2log 2+4G/π−log π−log 4 = 4G/π−log π; numerically for δ = 0.5, 0.1, 10^{−2}, 10^{−4}, 10^{−8}: 0.0451, 0.0224, 0.02152, 0.0215137, 0.0215137 | correct |
| Proposition 2 | Section 3.4 | correct |
| Section 5, first item: "true for polynomials" | derived (transport of the arcsine law, zeros on both sides of I and complex zeros) | correct |

## 2. Issues with the complete text of each fix

**I1 (to be fixed; credit, no influence on validity).** Section 3 uses only sup|P| ≤ ((1+sin(s/4))/cos(s/4))^N = cot(|E*|/8)^N. This is older than (TY):
- V. V. Andrievskii, *A note on a Remez-type inequality for trigonometric polynomials*, J. Approx. Theory 116 (2002), no. 2, 416–424, formulas (1.7), (1.8): exactly this bound, for all complex polynomials of degree ≤ N and 0 < s < 2π (extract of the paper read; the same statement with its derivation is (3.35)–(3.38) of his survey arXiv:math/0601680, which I read).
- M. I. Ganzburg, *On a Remez-type inequality for trigonometric polynomials*, J. Approx. Theory 164 (2012), no. 9, 1233–1237, Theorem 1, (1.8): ‖Q‖ ≤ ½(2/sin(λ/4))^{2n} sup_E|Q| for complex trigonometric polynomials of degree n, |E| ≥ λ, 0 < λ ≤ 2π. This is the case of even N = 2n, with the factor ½ (extract of the paper read, not the whole paper).

New text for Section 6, after "Used: …":
> The estimate for the circle that is used in Section 3, sup|P| ≤ ((1+sin(s/4))/cos(s/4))^N if |P| ≤ 1 on a subset of the circle of measure ≥ 2π−s, 0 < s < 2π, is due to V. V. Andrievskii (J. Approx. Theory 116 (2002), 416–424, (1.7)–(1.8)); see also M. I. Ganzburg (J. Approx. Theory 164 (2012), 1233–1237, Theorem 1) for even N. The exact bound T_N(sec(s/4)) of Tikhonov and Yuditskii is not needed. So if the length of I is the period, Theorem P is known, even with 4/π in place of 4. New (as far as we know) are the intervals of other lengths, with one constant for all lengths.

**I2 (cosmetic), Remark in Section 3, last sentence.** With M+1 = n+o(n) places the bound is (4L/δ)^{N+o(N)}. This is ((4+o(1))L/δ)^N only if L/δ stays bounded. New text:
> If Λ lies in a progression with N′+1 terms, N′ ≥ N, the exponent is N′. So for n-term sums whose frequencies fill a progression up to o(n) places, sup_I|p| ≤ ((4+o(1))|I|/|E|)^{n−1} sup_E|p| holds uniformly for |E| ≥ δ_0|I|, for every fixed δ_0 > 0; for |E|/|I| → 0 the same follows from Theorem A of the first report.

(This also removes the letter M, which is sup_E|p| in the same section.)

**I3 (cosmetic), Section 3, before (TY).** The case M = 0 is not mentioned. Add: "If M = 0, then P vanishes on a set of positive measure, so P ≡ 0; let M > 0 and apply the following to P/M."

**I4 (cosmetic), Remark in Section 3.** "for hL → ∞ the constant 4/π": precisely, 8m/(hδ) = (4/π)(m/ϑ)L/δ, ϑ = hL/2π, m = ⌈ϑ⌉; so it is 4/π for hL ∈ 2πℕ and 4/π+O(1/(hL)) in general.

**I5 (cosmetic), proof of Proposition 2(ii).** Replace "If s = 1 then … so s < 1, |p| > s near y" by: "Since A_N ≥ 4·2^{−1/N} ≥ 2 and A_NTs = |E| ≤ T, we have s ≤ ½. So |p(y)| = 1 > s^N = sup_E|p|, and E has no points near y." (In the text |p| is compared with s instead of s^N; as s ≤ 1, the conclusion is the same.)

**I6 (cosmetic), after Proposition 2.** The paragraph "So if the best constant is attained …" uses that |p| has its maximum at an end point of I. This is always so; add:
> If ε = 0 and |p(x)| = 1 for some 0 < x < T, then, as in the proof, there is equality on [0, x] and on [x, T], and E has no points near x. So (ii) for [x, T] and, after a reflection, for [0, x] gives (log|p|)′(x) = −N/(T−x) and (log|p|)′(x) = N/x, a contradiction. So the maximum is attained only at end points of I.

**I7 (cosmetic), Section 2.** The Pólya inequality needs c > 0; for m ≥ 1 this is the remark "M > 0", which stands after the use. Put the sentence in brackets first.

## 3. The points that decide the validity, own derivations

### 3.1 Short steps (hL ≤ 2): why Pólya's inequality may be used

Pólya's inequality is not true for products of sines as such; it is used only after the pointwise comparison of Lemma 1. Own proof of the comparison: let u = h(t−α)/2, u_x = h(x−α)/2, |c−α| ≤ π/h (c the centre of I). Then |u|, |u_x| ≤ π/2+hL/4, and u, u_x vary in an interval U of length hL/2 ≤ 1. If U contains 0, or if U ⊂ [0, π/2] up to reflection, then |sin| is on U increasing and concave as a function of the distance from 0, and comparing with the chord gives |sin u|/|sin u_x| ≥ min(1, dist(t, z′)/L), where z′ is the point of the closed interval I that is nearest to α. If U contains ±π/2 in its interior, then |sin| ≥ cos(hL/2) ≥ cos 1 on U. These are all cases (0 ∈ U and π/2 ∈ int U exclude each other because hL/2 < π/2). An imaginary part of z adds the same number sinh²(hβ/2) to numerator and denominator and moves the quotient towards 1. So on I each factor of p(t)/p(x) is either ≥ |t−z′|/L or ≥ cos 1, and
 E ⊂ {t ∈ ℝ : Π_{k≤m}|t−z′_k| ≤ L^m(cos 1)^{−l}M/|p(x)|}.
This is a sublevel set of one real-rooted monic polynomial; Pólya gives δ. A factor of the second kind costs 1/cos 1 = 1.85, and the bound allows 4L/δ ≥ 4 for it.

### 3.2 Long steps (hL > 2): folding

I ⊂ J_1 ∪ … ∪ J_m, |J_i| = 2π/h, m = ⌈hL/2π⌉. Some J_i has |E ∩ J_i| ≥ δ/m; t ↦ ht mod 2π is injective on int J_i and multiplies the measure by h. So |E*| ≥ hδ/m, no matter how the other pieces overlap. |P| ≤ M on all of E*, because every point of E* comes from a point of E. If hL < 2π, nothing is folded (m = 1), E* lies in an arc of length hL, and the theorem for the circle bounds |P| on the whole circle, so on the arc. Then
 sup_ℝ|p| ≤ cot(|E*|/8)^N M ≤ (8m/(hδ))^N M, and 8m/(hδ) ≤ 4L/δ ⇔ 2m ≤ hL.
The last inequality fails for hL < 2; this is the only reason for Section 2. The worst case is hL = 2.

### 3.3 The estimate on the circle, second derivation without (TY)

*Let K ⊂ 𝕋 be compact, 0 < |K| = 2ω < 2π, P a polynomial of degree ≤ N, |P| ≤ 1 on K. Then |P| ≤ cot(|K|/8)^N on 𝕋.*
Proof. Let Ω = Ĉ∖K and g the Green function of Ω. Bernstein–Walsh: log|P(z)| ≤ N g(z,∞). For |z| = 1, g(z,∞) = g(z,0) by reflection in 𝕋. By Baernstein's theorem on circular symmetrization (Acta Math. 133 (1974), 139–169, Theorem 5; domains in the extended plane, sup_θ u(re^{iθ}) ≤ sup_θ v(re^{iθ})), g(z,0) ≤ g*(1,0), where g* belongs to Ω* = Ĉ∖{e^{iθ} : |θ−π| ≤ ω}. The map x = i(1+z)/(1−z) sends 1 to ∞, 0 to i and the arc to [−R,R], R = tan(ω/2). So g*(1,0) = log|(i+(−1−R²)^{1/2})/R| = log((1+(1+R²)^{1/2})/R) = log((1+cos(ω/2))/sin(ω/2)) = log cot(ω/4). ∎
Together with Andrievskii's paper and (TY) there are three independent sources for the step. Linear programming (circle.py, circle2.py; N ≤ 6, up to 4 arcs) agrees with T_N(1/sin(|K|/4)): equality for one arc, smaller values for several arcs.

### 3.4 Proposition 2

By definition of A = A_N: |F|·sup_J|p|^{1/N} ≤ A|J|·sup_F|p|^{1/N} for F ⊂ J, |F| > 0 (∗). (i) is (∗) with F = E (or E ∩ [t,T], E ∩ [0,t], where sup_F|p|^{1/N} ≤ s) and As ≤ |E|/((1−ε)T). (ii) For t < inf E take J = [t,T]. The function log|p(t)|−N log(1−t/T) is ≤ 0 near 0 and vanishes at 0, so its derivative at 0 is 0. If |p(y)| = 1, 0 < y < T, then (∗) on [0,y] (sup = |p(0)| = 1) and on [y,T] (sup = 1) gives |E∩[0,y]| ≤ Ays, |E∩[y,T]| ≤ A(T−y)s; the sum is |E| = ATs, so both are equalities, and sup over E∩[y,T] is again s^N (otherwise (∗) would be strict). s ≤ 1/A ≤ ½, so y has a positive distance from E, and the first part on [y,T] gives (log|p|)′(y) = −N/(T−y) < 0, so |p| > 1 to the left of y: contradiction. The existence of A_N < ∞ is Nazarov's theorem; the set of admissible constants is closed, so A_N itself is admissible (this is used).

## 4. Attempts to refute (programs in `n129P_audit_code/`; all with one core)

1. `lemma1.py`: 300,000 cases of Lemma 1, also hL = 2, α near the borders of the cases, x near α, large and tiny Im z: the better of the two alternatives always holds (smallest slack 4·10^{−9}, at hL → 0).
2. `lp.py`, `lp_climb.py`: for given N ≤ 5, h, E (unions of up to 4 intervals, also periodic sets and sets at both ends of I) the exact best ratio by linear programming (one may take p real). 759 random cases and hill climbing over E and h in four ranges of h|I|, also (2, 2.2): the ratio is always ≤ 0.998·½(4|I|/|E|)^N. The value 1 is approached only for h → 0, |E| → 0 (polynomials). For h|I| > 2 the largest values found are 0.84, 0.71, 0.59, 0.49 for N = 1, 2, 3, 4 (at h|I| = 2+).
3. `prod.py`, `prod_fine.py`: Theorem P′, N ≤ 12, hill climbing over z_k and different h_k, E = worst sublevel set: ≤ 0.99·½(4|I|/|E|)^N. (A value 1.02 for N = 2 on the coarse grid was a grid error; it disappears on the fine grid.)
4. `circle.py`, `circle2.py`: the theorem for the circle by linear programming; folding for 3,000 random sets E and h|I| ≤ 40; 2m ≤ hL and (3.1) for 200,000 values of hL, also next to 2 and to 2πk. No violation.
5. `polya.py`, `example.py`, `prop2.py`: Pólya's constant, the limit in the example, and Proposition 2(i) for near-extremal polynomials. (The last line of `example.py` shows 1.02 for Pólya's inequality; this is a grid error. `polya.py` computes the end points of the sets as roots and gives 1.0000.) All outputs: `output.txt`.
6. Situations in which the inequality could fail and does not: E in two pieces at both ends of an interval slightly longer than a period (they overlap after folding: m = 2, and the factor 2 is paid by hL > 2π > 4); h|I| = 2πk and E periodic such that E* is an arc (equality in the circle theorem; the constant is 4/π); |E| = |I| (ratio 1); N = 1 (known sharp value 2|I|/|E|−1 < 2|I|/|E|).

## 5. Optional: a stronger form with the exact constant for every N (own proof, not checked by anybody else)

> **Theorem P⁺.** Under the hypotheses of Theorem P, sup_I|p| ≤ ½(4|I|/|E|)^N sup_E|p|. The same is true in Theorem P′ if 0 < h_k ≤ 2π/(3|I|). For every N the number ½·4^N cannot be replaced by a smaller one. So for sums with n ≥ 2 frequencies in a progression with n terms the best constant A in (A|I|/|E|)^{n−1} is exactly 4·2^{−1/(n−1)}, for measurable sets E as well as for intervals.

*Proof.* (a) hL ≤ 2π/3. Lemma 1 is true with ½ in place of cos 1: its proof uses only L < π/h and |h(α−t)/2−π/2| ≤ hL/2 ≤ π/3. Use Pólya's inequality with the exact constant 4(c/2)^{1/m}. With c = L^m2^lM/|p(x)| we get for m ≥ 1: |p(x)|/M ≤ ½(4L/δ)^m2^l ≤ ½(4L/δ)^N. For m = 0: |p(x)|/M ≤ 2^l ≤ 2^N ≤ ½4^N ≤ ½(4L/δ)^N. This also proves the statement on P′.
(b) hL > 2π/3. Let m = ⌈hL/2π⌉, y = hL/(4m), v = hδ/(4m) ≤ y. Then π/6 < y ≤ π/2 (m = 1: y = hL/4; m ≥ 2: hL > 2π(m−1) ≥ πm, so y > π/4). By (3.1) v ≤ |E*|/4 ≤ π/2. Let κ = cot(|E*|/8) ≥ 1. By (TY)
 sup_ℝ|p|/M ≤ T_N(1/sin(|E*|/4)) = ½(κ^N+κ^{−N}) ≤ ½(κ+1/κ)^N = ½(2/sin(|E*|/4))^N ≤ ½(2/sin v)^N
(for |E*| = 2π the left side is ≤ 1). Since v/sin v increases on (0, π/2], 1/sin v ≤ (y/v)/sin y = (L/δ)/sin y < 2L/δ.
(c) For I = [0,1], E = [1−δ,1], h → 0 the ratio tends to T_N(2/δ−1), and δ^N T_N(2/δ−1) → 2^{2N−1} as δ → 0. ∎

For even N the bound ½(2/sin(|E*|/4))^N in (b) is Ganzburg's Theorem 1, so (TY) is needed only for odd N. The value 4·2^{−1/(n−1)} is the lower bound for A_n on the sheet; it is the exact value for all real frequencies and intervals for n = 2, 3. `half.py` (50 digits): the quotient in (b) is ≤ 1; it is 1 only for N = 1, hL = 2π/3, |E| = |I|.

If this is used, the case distinction "hL ≤ 2 / hL > 2" of the text becomes "hL ≤ 2π/3 / hL > 2π/3", and Section 3 needs neither cot u ≤ 1/u nor 2m ≤ hL.

## 6. What was not checked

Section 4 of the text apart from Proposition 2 (the list of settled cases refers to Theorems A, C, D, E of other reports), and the numerical statements in Sections 4 and 5 (tagged [numerical] there; the code in code_A was not run). Not opened: M. I. Ganzburg, *Polynomial inequalities on measurable sets and their applications*, Constr. Approx. 17 (2001), 275–306; by the review it contains constants for trigonometric and exponential polynomials, so it should be opened before novelty is claimed.

## 7. Does it answer the question of the sheet? Novelty and credit

(1) *The sheet* N129 asks for the best constant A in Nazarov's inequality (∗), for two intervals and for measurable sets. Theorem P gives the value 4 for measurable sets only if the n frequencies lie in an arithmetic progression with n terms (and for products of N factors with small steps). It does not answer the question for general real frequencies; open remains sup_nA_n^{meas} = 4 for these, in particular for |E| > δ_0|I| and intermediate spread. The text says this correctly. With P⁺ the value for progressions is known for every n.

(2) *Novelty.* For |I| = one period the result is known with better constants (Andrievskii 2002; Ganzburg 2012; exact bound: Tikhonov–Yuditskii 2020). For h → 0 it is Remez' inequality. A statement for progressions and intervals of arbitrary length with one constant was not found (four searches on 29 December 2026: Remez inequality on intervals shorter than the period, Turán–Nazarov inequality with constant 4, arcs of the circle; the nearest result is Andrievskii–Ruscheweyh 2005, Theorem 3.7 in the survey arXiv:math/0601680, for arbitrary Jordan arcs, which gives nothing for |E| ≤ |I|/2). The proof is short; the new points are Lemma 1 for short intervals and the folding with 2m ≤ hL.
