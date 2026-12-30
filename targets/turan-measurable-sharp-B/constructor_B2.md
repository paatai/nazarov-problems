Curated by Paata Ivanisvili

# N129, measurable sets, all ratios |I|/|E|: exact constant 4 for small spread of the frequencies, and for small sets

Problem sheet: `problems/N129-sharp-constant-in-tur-n-s-lemma/`. Target (T) of the coordinator: limsup (1/n)log(sup_I|p|/sup_E|p|) ≤ log ρ(|I|/|E|) (or log(4|I|/|E|)), uniformly in measurable E ⊂ I and in the real frequencies. Constructor B, second report.
Started 4:35 PM PT, 29 December 2026; Theorem C found 5:15 PM, written 5:38–6:31 PM; this version: 6:48 PM PT, 29 December 2026.

**Status: PARTIAL (Theorems C, C′ PROVED; Theorem D PROVED conditional on the check of `targets/turan-measurable-sharp/constructor_A.md`).** (T) is proved, with a loss of a factor Cn only and for *all* measurable sets and *all* ratios, when the frequencies lie in an interval of length κ_0(n−1)/|I| (Theorem C), more generally of length κ_1(n−1)/|V| if E lies in an interval V ⊂ I (Theorem C′). For *all* real frequencies and small ratios |E|/|I| ≤ δ_0 the constant is exactly 4, not only 4 + o(1), and without any loss, for n ≥ n_0(|E|/|I|) (Theorem D). **Not claimed:** (T) for ratios |E|/|I| > δ_0 and spreads larger than κ_0(n−1)/|I|; anything about problem N234; the statement for every n without the factor Cn (that is, A_n^{meas} ≤ 4 for all n).

## 0. Claims

Notation: n ≥ 2, m = n − 1; an n-term sum is p(t) = Σ_{j=1}^nc_je^{iλ_jt}, λ_j ∈ ℝ, c_j ∈ ℂ; its spread is max λ_j − min λ_j; ρ(r) = 2r − 1 + 2√(r² − r) = (√r + √(r − 1))² ≤ 4r; C, κ_0, κ_1 are absolute positive constants (not computed).

> **Theorem C.** For all n ≥ 2, bounded intervals I, measurable E ⊂ I, |E| > 0, and n-term sums p with spread ≤ κ_0(n − 1)/|I|:
> sup_I|p| ≤ Cn(4|I|/|E|)^{n−1}sup_E|p|, and if |E| ≤ 0.8|I|, sup_I|p| ≤ Cn·ρ(|I|/|E|)^{n−1}sup_E|p|.
>
> **Theorem C′.** The same with Cn^{3/2} in place of Cn if E ⊂ V ⊂ I, V an interval, and the spread is ≤ κ_1(n − 1)/|V|; I ⊃ V is arbitrary.
>
> **Theorem D** (conditional on [A′] = constructor_A.md). There is an absolute δ_0 > 0 and for every δ ∈ (0, δ_0) an n_0(δ) such that for n ≥ n_0(δ), all intervals I, all measurable E ⊂ I with δ|I| ≤ |E| ≤ δ_0|I| and all n-term sums with real frequencies: sup_I|p| ≤ (4|I|/|E|)^{n−1}sup_E|p|.

The constant 4 and the function ρ are best possible (polynomials of degree n − 1, E an interval). For spread of order (n−1)/|I| polynomials are not the worst functions for a *given* set E (periodic E, progressions); the theorems compare with the interval of the same measure.

## 0.1. Claim ledger

| claim | tag |
|---|---|
| Theorem C | [proved], C.1–C.7 (uses Turán's lemma with constant 4e, Nazarov's lemma for small n, Remez' inequality) |
| Proposition C5: for spread ≤ κ_0m and m zeros in [0,1] there are no other zeros in a large disc | [proved], C.4 |
| (6.1): second order formula for the unitary (HCIZ) integral, error O(κ_0s² + 1/m) | [proved], C.5–C.6; [numerical] check, Section N |
| Proposition C8 (growth from V to far points, any test measure), Theorem C′ | [proved], C.8 |
| Theorem D | [conditional on constructor_A.md], C.9 |
| Fekete reduction (C.1), test measure of Section N.3 | [proved] |
| (T) for spread > κ_0(n−1)/|I| and |E|/|I| > δ_0 | open |
| power trick for "all n" | [failed], Section N |
| induction by removing an extreme frequency with the constant 4 per step | [failed] (n = 4, 6), Section N |

## 1. Idea of the proof of Theorem C

Fekete points of E for H_Λ reduce the problem to a function p ∈ H_Λ with m zeros t_k in E. Then p(t) = Π(t − t_k)·φ(t). The factor φ is the unitary integral of Harish-Chandra–Itzykson–Zuber; for small κ it has no zeros near I and (1/m)log|φ(t)/φ(0)| = ½s²(2t̄t − t²) + O(κ_0s²t) + O(1/m), where s² is the variance of λ_j/m and t̄ the mean of the t_k (|I| = 1). This is ≥ 0 on [0,1] if t̄ ≥ ½ + O(κ_0), and if t̄ is smaller, Π t_k^{−1} ≥ t̄^{−m} is large and compensates it. The rest is Pólya's inequality in the form ∫log|t − t_k| dμ_E(t) ≥ log(|E|/4).

## C.1. Reduction to a function with m zeros in E

*Normalisation.* By inner regularity E is compact, and since a compact set is the intersection of a decreasing sequence of finite unions of closed intervals (the constants will not depend on E) we may assume that E is a finite union of closed intervals of positive length. Let sup_I|p| = |p(x_0)|. On one of the sides of x_0 the density of E is at least |E|/|I|; the spread condition is preserved on a shorter interval, and ρ is increasing. So let x_0 = 0, I = [0,1] (affine change of variable, reflection), and let 0 ∉ E (otherwise nothing to prove). For (C.2) the density may become > 0.8 on the side chosen; then we shrink E there to density |E|/|I|. Multiply p by an exponential such that Σλ_j = 0; then |λ_j| ≤ κ_0m.

*Fekete points.* Let (t_0, …, t_m) ∈ E^{n} maximise |det(f_j(t_k))|, f_1, …, f_n a basis of H_Λ; the maximum is > 0 because E is infinite and H_Λ consists of entire functions. The Lagrange functions ℓ_k ∈ H_Λ, ℓ_k(t_i) = δ_{ki}, satisfy |ℓ_k| ≤ 1 on E, and p(0) = Σ_kp(t_k)ℓ_k(0). So

 (C.3) |p(0)| ≤ n·max_k|ℓ_k(0)|·sup_E|p|.

Let ℓ be the ℓ_k with the largest |ℓ_k(0)|; renumber such that its zeros among the Fekete points are t_1, …, t_m. So ℓ ∈ H_Λ, ℓ(t_1) = … = ℓ(t_m) = 0, t_k ∈ E ⊂ (0,1], |ℓ| ≤ 1 on E. We may assume ℓ(0) ≠ 0.

It remains to bound log|ℓ(0)|.

## C.2. Growth and the a priori bound

C_0, C_1, … are absolute constants ≥ 1, C an absolute constant that may change. In C.2–C.4: |Λ| = n = m + 1, |λ_j| ≤ κm, Σλ_j = 0 (not used before C.5), t_1, …, t_m ∈ [0,1] distinct, 0 ≠ p ∈ H_Λ, p(t_k) = 0 for all k, Q(z) = Π(z − t_k), φ = p/Q (entire), M = max_{[0,1]}|p|.

(2.1) *|p(z)| ≤ M(C_0 max(1,|z|))^m e^{κm|Im z|} for z ∈ ℂ.* For real x this is Turán's lemma, |p(x)| ≤ (4e(1 + |x|))^mM. As p has exponential type ≤ κm and ∫log⁺|p(t)|(1 + t²)^{−1}dt < ∞, log|p(x + iy)| ≤ κm|y| + (|y|/π)∫log|p(t)| dt/((x − t)² + y²), and the Poisson mean of log(1 + |t|) is ≤ C + log(1 + |x| + |y|).

**Lemma C1.** Let R ≥ 8, 0 < κ ≤ R^{−4}, and suppose that φ has no zeros in |z| ≤ R. Then, with η_1 = C_1/log(1/κ), |log|φ(z)/φ(0)|| ≤ η_1m for |z| ≤ R/2, and |φ(0)| ≥ e^{−η_1m}M.

*Proof.* Let R′ = κ^{−1/2} ≥ R². On |z| = 2R′ we have |Q| ≥ (2R′ − 1)^m, and (2.1) gives |φ| ≤ MC^m; so |φ| ≤ MC^m in |z| ≤ 2R′. Let x_1 ∈ [0,1], |p(x_1)| = M. As |Q(x_1)| ≤ 1, |φ(x_1)| ≥ M. By Jensen's formula in the disc with centre x_1 and radius 2R′ − 1 the number N(r) of the zeros of φ in |z − x_1| ≤ r satisfies N(R′) ≤ Cm and N(r) ≤ Cm/log(R′/r) for r ≤ R′/2. Let φ = F·Πβ_j, β_j the Blaschke factors of the disc D(x_1, R′) at the zeros z_j of φ in this disc. log|F| is harmonic, ≤ log M + Cm, and ≥ log M at x_1; by Harnack's inequality |log|F(z)/F(x_1)|| ≤ C(R/R′)m for |z| ≤ R/2. All |z_j| > R, so |z_j − x_1| ≥ R − 1, |z − x_1| ≤ R/2 + 1 ≤ (5/7)|z_j − x_1|, and |log|β_j(z)/β_j(x_1)|| ≤ CR/|z_j − x_1|. Split the zeros into the groups 2^i(R − 1) ≤ |z_j − x_1| < 2^{i+1}(R − 1), i ≥ 0:

 Σ_jR/|z_j − x_1| ≤ 2Σ_i2^{−i}N(2^{i+1}R) ≤ Cm/log(R′/R) + Cm(R/R′)^{1/2} ≤ Cm/log(1/κ);

for 2^{i+1}R ≤ (RR′)^{1/2} we used N ≤ Cm/log(R′/R), for the other i N ≤ Cm and 2^{−i} ≤ 2(R/R′)^{1/2}; and log(R′/R) ≥ ½log R′ = ¼log(1/κ). So |log|φ(z)/φ(x_1)|| ≤ Cm/log(1/κ) for |z| ≤ R/2. Use this for z and for 0. ∎

If φ has no zeros in |z| ≤ R, let **h = (1/m)log(φ/φ(0))**, analytic in |z| < R (and a little beyond), h(0) = 0. By Lemma C1, the Borel–Carathéodory inequality and Cauchy's estimate,

(2.2) |h(z)| ≤ 2η_1 for |z| ≤ R/4, |h′(z)| ≤ 16η_1/R for |z| ≤ R/8.

## C.3. Laplace's method and the function B

**Lemma C2.** There are absolute constants ε_1 ∈ (0, 1/100), m_1, C such that the following holds with c_3 = 0.004. Let m ≥ m_1, G : [0,∞) → ℂ measurable, G(x) = e^{mg(x)} for |x − 1| ≤ ¼, where g is analytic in {x ∈ ℂ : |x − 1| < ½} and |g| ≤ ε ≤ ε_1 there, and ∫_{|x−1|>1/4} x^me^{−mx}|G(x)|dx ≤ e^{−(1+c_3)m}. Let f(x) = log x − x + g(x). Then f′ has exactly one zero x_* in |x − 1| ≤ ¼, |x_* − 1| ≤ 5ε, and

 J := ∫_0^∞x^me^{−mx}G(x)dx = e^{mf(x_*)}(2π/m)^{1/2}(1 + θ), |θ| ≤ C(ε + m^{−1/2}) < ½, |f(x_*) + 1| ≤ 3ε. In particular J ≠ 0.

*Proof.* In |x − 1| ≤ ¼: |1/x − 1| ≥ (4/5)|x − 1|, |g′| ≤ 4ε, |g″| ≤ 32ε. Rouché's theorem gives x_*, and (4/5)|x_* − 1| ≤ 4ε. Integrate over |x − 1| ≤ ¼ along the two segments from ¾ to x_* and from x_* to 5/4. There −f″ = 1/x² + O(ε), Re(−f″) ≥ 0.6, |Im f″| ≤ Cε, the directions of the segments differ from the real one by O(ε), so Re(f(x) − f(x_*)) ≤ −¼|x − x_*|², and the usual Laplace asymptotics hold with −f″(x_*) = 1 + O(ε). Further |f(x_*) + 1| ≤ |log x_* − x_* + 1| + ε ≤ 3ε, so the rest of the integral is smaller than the main term by the factor e^{−(c_3−3ε)m}m^{1/2}. ∎

*The function B.* Let ω(s) = Π(s − λ_j) and B(s) = ω(s)·Σ_jc_j/(s − λ_j) for p = Σc_je^{iλ_jt} (for repeated λ_j: B/ω is the rational function (3.1)); B is a polynomial of degree ≤ m, B ≢ 0. For |s| > κm put e^{iα} = −i|s|/s. Then −ise^{iα} = −|s|, and integrating e^{iλ_jz}e^{−isz} along the ray of direction e^{iα} we get

(3.1) B(s)/ω(s) = i∫_0^∞p(e^{iα}ϱ)e^{−|s|ϱ}e^{iα}dϱ (|s| > κm),
(3.2) p(z) = (1/2πi)∮_{|s|=a}B(s)e^{isz}ω(s)^{−1}ds (z ∈ ℂ, a > κm).

**Lemma C3.** There are absolute constants r_0 ∈ (0, ε_1/10], X_* ≥ 2 with the following property. Let R ≥ 4X_*/r_0, κ ≤ R^{−4}, η_1 ≤ ε_1/8, m ≥ m_1, φ without zeros in |z| ≤ R. Then for 4X_*/R ≤ |s|/m ≤ 2r_0

(3.3) B(s) = iφ(0)(−im)^n·ω(s)s^{−n}·J(s), J(s) = ∫_0^∞x^me^{−mx}G_s(x)dx,

where G_s satisfies the assumptions of Lemma C2 with

(3.4) g(x) = (1/m)Σ_klog(1 − t_k/z) + h(z), z = mx/(is), |g| ≤ 3|s|/m + 2η_1.

So B(s) ≠ 0. If Λ = (0, …, 0), this holds for all 0 < |s|/m ≤ 2r_0 (with h = 0).

*Proof.* Let r = |s|/m. In (3.1) put ϱ = x/r; then the point on the ray is z = e^{iα}x/r = mx/(is), |s|ϱ = mx, and we get (3.3) with G_s(x) = p(z)/(φ(0)z^m). If |z| < R, p(z) = φ(0)z^mΠ(1 − t_k/z)e^{mh(z)}. For |x − 1| ≤ ½: 1/(2r) ≤ |z| ≤ 3/(2r) ≤ R/4, |t_k/z| ≤ 2r ≤ 1/10; this gives (3.4) and |g| ≤ ε_1. For x ≤ rR/4 (that is |z| ≤ R/4) we have |G_s(x)| ≤ (1 + r/x)^me^{2η_1m}, and

 ∫_{x≤rR/4, |x−1|>1/4}x^me^{−mx}|G_s|dx ≤ e^{(2η_1+r)m}∫_{|y−1|>1/5}y^me^{−my}dy ≤ Ce^{(2η_1+r−1.017)m} (y = x + r).

For x > rR/4 ≥ X_*, |z| = x/r ≥ R/4 ≥ 1, and by (2.1) and Lemma C1 |G_s(x)| ≤ e^{η_1m}C_0^me^{κmx/r}, κ/r ≤ κR ≤ 1/10; so this part of the integral is ≤ ∫_{X_*}^∞(eC_0xe^{−0.9x})^mdx ≤ e^{−2m} if X_* is large. For Λ = 0 φ is constant and the first estimate holds for all x. ∎

## C.4. p has no other zeros near I

From here on R is a fixed absolute constant, R ≥ 4X_*/r_0 (chosen in C.6), and κ ≤ κ_0, m ≥ m_0, where κ_0, m_0 are absolute constants, sufficiently small and large (depending on R). We call p **good** if φ has no zeros in |z| ≤ R and B has no zeros in |s| ≤ r_0m.

**Lemma C4.** If p is good, then φ has no zeros in |z| ≤ 2R and B has no zeros in |s| ≤ 2r_0m.

*Proof.* The second statement is contained in Lemma C3. So log|B| is harmonic in |s| < 2r_0m. By (3.3) and Lemma C2, (1/m)log|B(s)| = K + O(ε′) for |s| = 2r_0m, K = (1/m)log(|φ(0)|m^n) − 1, ε′ = 6r_0 + 6η_1 + κ/r_0 + (log m)/m (with an absolute constant in O), and by the maximum and minimum principles this holds in |s| ≤ 2r_0m. Let b(σ) = (1/m)log(B(mσ)/B(0)), analytic in |σ| < 2r_0, b(0) = 0; then |b(σ)| ≤ Cε′ for |σ| ≤ r_0.

Let R/2 ≤ |z| ≤ 2R. In (3.2) take |s| = m/|z| (≥ m/(2R) > κm) and s = mζ/z, |ζ| = 1:

 p(z) = B(0)(z/m)^m·(1/2πi)∮_{|ζ|=1}e^{m(iζ + g_2(ζ))}ζ^{−n}dζ, g_2(ζ) = b(ζ/z) − (1/m)Σ_jlog(1 − λ_jz/(mζ)).

For ½ ≤ |ζ| ≤ 2 we have |ζ/z| ≤ 4/R ≤ r_0 and |λ_jz/(mζ)| ≤ 4κR ≤ 1/8, so |g_2| ≤ ε″ := Cε′ + 9κR. With ζ = −ie^{iθ} the integral is a unimodular constant times (1/2π)∫_{−π}^πe^{m(e^{iθ} − iθ + g_2)}dθ. For real θ, Re e^{iθ} = cos θ ≤ 1 − 2θ²/π², so the part ¼ ≤ |θ| ≤ π contributes at most e^{m(1 − 1/80 + ε″)}; near 0 the exponent is analytic, 1 − θ²/2 + O(|θ|³) + g_2, and as in Lemma C2 the integral over |θ| ≤ ¼ is e^{m(1 + O(ε″))}(2π/m)^{1/2}(1 + θ′), |θ′| < ½, if ε″ is smaller than an absolute constant and m is large. This holds if r_0 is small (we take it so from the beginning), κ_0 is small and m_0 is large. So p(z) ≠ 0, moreover |p(z)| ≥ e^{−Cm}|φ(0)| there. ∎

**Proposition C5.** Let κ ≤ κ_0, m ≥ m_0. Then every p ∈ H_Λ ∖ {0} (|λ_j| ≤ κm) which vanishes at m distinct points t_1, …, t_m ∈ [0,1] is good. So p has exactly the zeros t_1, …, t_m in |z| ≤ 2R.

*Proof.* Fix Λ and the t_k. For ϑ ∈ [0,1] the functions f_{j,ϑ}(z) = [ϑλ_1, …, ϑλ_j]_se^{isz} (divided differences in s), 1 ≤ j ≤ n, form a basis of H_{ϑΛ}; they depend continuously on ϑ, and for ϑ = 0 they are (iz)^{j−1}/(j−1)!. Let 𝒳 be the compact set of the pairs (ϑ, a), ϑ ∈ [0,1], a ∈ ℂ^n, |a| = 1, for which p_{ϑ,a} = Σa_jf_{j,ϑ} vanishes at t_1, …, t_m. φ = p_{ϑ,a}/Q and B depend continuously on (ϑ, a), uniformly on compact sets. Let 𝒳_g ⊂ 𝒳 be the set of the pairs with good p_{ϑ,a}.

𝒳_g is open in 𝒳, because "no zeros on a compact set" is an open condition. 𝒳_g is closed: if good functions converge, then by Lemma C4 the functions φ have no zeros in |z| < 2R and the B no zeros in |s| < 2r_0m; the limits are not identically zero, so by Hurwitz' theorem they have no zeros there either, and the limit is good. For ϑ = 0 every element is good: p = cQ, φ = c, and B has no zeros in 0 < |s| ≤ 2r_0m by the last statement of Lemma C3, and B(0) = (−i)^mp^{(m)}(0) = (−i)^mm!c ≠ 0.

Suppose 𝒳 ∖ 𝒳_g ≠ ∅. It is compact; let ϑ_* be the smallest ϑ that occurs in it. ϑ_* > 0. For every ϑ < ϑ_* there is a pair (ϑ, a_ϑ) ∈ 𝒳 (m linear conditions, n = m + 1 unknowns), it is good, and a limit point (ϑ_*, a) of these pairs as ϑ ↑ ϑ_* is good because 𝒳_g is closed. The fibre of 𝒳 over ϑ_* is the unit sphere of a complex vector space of dimension ≥ 1, so it is connected; its good part is open, closed and not empty. So all of it is good, a contradiction. ∎

(So H_Λ is a Chebyshev system on the disc |z| ≤ 2R, at least for zero sets of which m points lie in [0,1]; the number of zeros does not grow with κm, as Langer's lemma would allow.)

## C.5. The relations between h and B

Let p be as in Proposition C5 (κ ≤ κ_0, m ≥ m_0) and Σλ_j = 0; so p is good. Put τ = (1/m)Σδ_{t_k}, ν = (1/m)Σδ_{λ_j/m}; τ is a probability measure on [0,1], ν has mass n/m and lives on [−κ_0, κ_0]. Let b(σ) = (1/m)log(B(mσ)/B(0)), |σ| < 2r_0, and

 𝒢_τ(z) = ∫dτ(t)/(z − t), 𝒢_ν(g) = ∫dν(x)/(g − ix), H = h′, g(z) = 𝒢_τ(z) + H(z), m_k = ∫x^kdν(x); m_1 = 0, m_2 =: s² ≤ 2κ_0², |m_k| ≤ κ_0^{k−2}s² (k ≥ 2).

**Lemma C6.** Let 1/r_0 ≤ ϱ ≤ R/(8X_*) and k ≥ 1. Then

(5.1) (1/(k+1))·(1/2πi)∮_{|z|=ϱ}g(z)^{k+1}dz = i^km_k + e_k, |e_k| ≤ (C/m)(5/(4ϱ))^k.

*Proof.* By (3.3) and Lemma C2, for 4X_*/R < |σ| < 2r_0, s = mσ,

 b(σ) = const + ∫log(1 − x/σ)dν(x) + f_σ(x_*) + r(σ), f_σ(x) = log x − x + ∫log(1 − t/z)dτ(t) + h(z), z = x/(iσ),

where x_* = x_*(σ) is the critical point of f_σ in |x − 1| ≤ ¼ and r = (1/m)log(1 + θ) is analytic, |r| ≤ 1/m. With z as variable, f_σ = log(iσ) + log z − iσz + ∫log(1 − t/z)dτ + h(z). The critical equation is 𝒢_τ(z) + h′(z) = iσ, that is σ = −ig(z), and the derivative of the critical value with respect to σ is 1/σ − iz(σ). So b′(σ) = ∫dν(x)/(σ − x) − iz(σ) + r′(σ) − 1/(mσ) (ν has mass 1 + 1/m). With β(g) := ib′(−ig), analytic in |g| < 2r_0, this is

(5.2) β(g(z)) = z − 𝒢_ν(g(z)) + r_2(z), |r_2(z)| ≤ C|z|/m, for 1/r_0 ≤ |z| ≤ R/(8X_*).

Indeed, for such z we have |zg(z) − 1| ≤ 2/|z| + 16η_1|z|/R < ¼, so σ = −ig(z) lies in the annulus 6X_*/R ≤ |σ| ≤ 5r_0/4 (where |r′(σ)| ≤ C/(m|σ|)), x = iσz = zg(z) satisfies |x − 1| < ¼ and is therefore the critical point x_*(σ), that is z(σ) = z; and i∫dν/(σ − x) = −𝒢_ν(g) for σ = −ig. The curve g(|z| = ϱ) lies in {κ_0 < |g| < 2r_0} and winds −1 times around each point of |g| ≤ κ_0, since zg(z) is close to 1. As β is analytic in the disc |g| < 2r_0, ∮β(g(z))g(z)^kg′(z)dz = 0 for k ≥ 0. Insert (5.2): ∮zg^kg′dz = −(1/(k+1))∮g^{k+1}dz, and ∮𝒢_ν(g)g^kg′dz = −2πi∫(ix)^kdν(x). This gives (5.1) with e_k = (1/2πi)∮r_2g^kg′dz, |g| ≤ 5/(4ϱ), |g′| ≤ C/ϱ². ∎

## C.6. H is −s²(z − t̄) up to a small relative error

Let t̄ = ∫t dτ(t), the mean of the t_k.

**Lemma C7.** There is an absolute constant C_4 such that |h′(w) + s²(w − t̄)| ≤ C_4(κ_0s² + 1/m) for |w| ≤ 2 (if R is large, κ_0 small, m_0 large, as absolute constants). Hence for t ∈ [0,1]

(6.1) |h(t) − ½s²(2t̄t − t²)| ≤ C_4(κ_0s² + 1/m)t.

*Proof.* **(a) Level curves of 𝒢_τ.** For |z| ≥ 3 and t ∈ [0,1], |z/(z − t) − 1| ≤ 1/(|z| − 1) ≤ ½. So ½ ≤ |z𝒢_τ(z)| ≤ 3/2, and for |z|, |z′| ≥ 3 the number zz′(𝒢_τ(z) − 𝒢_τ(z′))/(z′ − z) = ∫zz′dτ(t)/((z − t)(z′ − t)) has positive real part and modulus ≤ 9/4 (the argument of z/(z − t) is ≤ 30°). So 𝒢_τ is univalent in |z| > 3, its image contains the disc |ς| < 1/6, and |z − z′| ≥ (4/9)|zz′||𝒢_τ(z) − 𝒢_τ(z′)|. For 0 < q < 1/6 let Γ_q = {|z| > 3, |𝒢_τ(z)| = q}, a Jordan curve in {1/(2q) ≤ |z| ≤ 3/(2q)}, and Ω_q ⊃ {|z| ≤ 3} its interior; Ω_q decreases in q. Let 0 < q < q′ < 1/6 and q″ = (q + q′)/2. For w ∈ Ω_{q′} the function 1/(z − w), z = 𝒢_τ^{−1}(ς), is analytic in |ς| < q′ and vanishes at ς = 0; by the distance estimate |z − w| ≥ c(q′ − q)/q′² for |ς| = q″. So

(6.2) 1/(z − w) = Σ_{k≥1}E_k(w)𝒢_τ(z)^k for z ∈ Γ_q, |E_k(w)| ≤ C(q′²/(q′ − q))q″^{−k}.

E_k is a polynomial of degree k − 1 that depends only on τ; from 1/z = ς − t̄ς² + …: E_1 = 1, E_2(w) = w − t̄.

**(b) The equation for H.** Fix q_0 = r_0/8 (so 3q_0 < 1/6), and let R ≥ 32X_*/q_0. For q_0 ≤ q ≤ 3q_0 the curves Γ_q lie in 1/r_0 ≤ |z| ≤ R/(8X_*). In (5.1) replace the circle by Γ_q (g is analytic in the annulus; the numbers e_k do not depend on the contour) and expand g^{k+1} = (𝒢_τ + H)^{k+1}. The term without H gives 0 (for k ≥ 1, 𝒢_τ^{k+1} = O(|z|^{−2}) at ∞ and is analytic outside [0,1]). So

 (1/2πi)∮_{Γ_q}𝒢_τ^kH dz = i^km_k + e_k − N_k(H), N_k(H) = (1/(k+1))Σ_{j=2}^{k+1}C(k+1, j)(1/2πi)∮_{Γ_q}𝒢_τ^{k+1−j}H^jdz.

Multiply by E_k(w), w ∈ Ω_{q′}, and sum over k ≥ 1; by (6.2) and Cauchy's formula

(6.3) H(w) = H_lin(w) + ℰ(w) − Σ_{k≥1}E_k(w)N_k(H), H_lin = Σ_{k≥2}i^km_kE_k = −s²(w − t̄) + Σ_{k≥3}i^km_kE_k(w), ℰ = Σ_{k≥1}e_kE_k.

**(c) Estimates.** Constants C_5, … depend only on q_0, so they are absolute. By (6.2) with q_0/2, q_0 in place of q, q′ we have |E_k(w)| ≤ C q_0(4/(3q_0))^k on Ω_{q_0}; and |e_k| ≤ (C/m)(5q_0/16)^k by (5.1) with ϱ = 4/q_0. So for κ_0 ≤ q_0/4

 |H_lin| ≤ C_5s², |Σ_{k≥3}i^km_kE_k| ≤ C_5κ_0s², |ℰ| ≤ C_5/m on Ω_{q_0}.

Let a(q) = sup_{Ω_q}|H|. The length of Γ_q is ≤ C/q, because |𝒢_τ′(z)| ≥ c|z|^{−2} for |z| ≥ 3 (the numbers (z/(z − t))² have argument ≤ 60° and modulus ≥ 9/16). By Taylor's formula

 |N_k(H)| ≤ (C/q)(1/(k+1))[(q + a)^{k+1} − q^{k+1} − (k+1)q^ka] ≤ (C/q)k a²(q + a)^{k−1}, a = a(q).

If a(q) ≤ (q′ − q)/4, then 1 − (q + a)/q″ ≥ (q′ − q)/(4q″), and with (6.2) Σ_k|E_kN_k| ≤ C(q′²/(q(q′ − q)q″))a²Σk((q + a)/q″)^{k−1} ≤ C_6a²(q′ − q)^{−3} on Ω_{q′}. So with S = s² + 1/m

(6.4) a(q′) ≤ C_5S + C_6a(q)²(q′ − q)^{−3} for q_0 ≤ q < q′ ≤ 3q_0, a(q) ≤ (q′ − q)/4.

**(d) Iteration.** Let q_j = q_0(2 − 2^{−j}), a_j = a(q_j), j ≥ 0; q_{j+1} − q_j = q_02^{−j−1}. By (2.2) a_0 ≤ 16η_1/R ≤ ε_2, where ε_2 is as small as we like if κ_0 is small. (6.4) reads a_{j+1} ≤ C_5S + C_78^ja_j² if a_j ≤ q_02^{−j−3}. Let c_8 ∈ (0,1) be a small absolute constant, S ≤ 2κ_0² + 1/m_0 ≤ c_8², and let J be the largest integer with 8^JS ≤ c_8. By induction

 a_j ≤ 2C_5S + ε_264^{−j} for 0 ≤ j ≤ J + 1:

for j ≤ J the right side is ≤ q_02^{−j−3}, and a_{j+1} ≤ C_5S + 2C_78^j(4C_5²S² + ε_2²64^{−2j}) ≤ C_5S + C_5S + ε_264^{−j−1}, if 8C_7C_5c_8 ≤ 1 and 128C_7ε_2 ≤ 1. Since 64^{−J−1} < (S/c_8)² ≤ S, a(2q_0) ≤ a_{J+1} ≤ (2C_5 + 1)S.

**(e) Conclusion.** The disc |w| ≤ 2 lies in Ω_{3q_0}. (6.3) and the estimate of (c) with q = 2q_0, q′ = 3q_0 give |H(w) − H_lin(w)| ≤ C_5/m + CS² ≤ C(κ_0s² + 1/m) there, and |H_lin(w) + s²(w − t̄)| ≤ C_5κ_0s². This is the first claim. Integrate from 0 to t; h(0) = 0. ∎

## C.7. End of the proof of Theorem C

*Choice of the constants:* first C_0, ε_1, X_*, then r_0 (Lemma C3 and Lemma C4), q_0 = r_0/8, R = 32X_*/q_0, then C_4, …, C_7, c_8, ε_2, and finally κ_0 so small and m_0 so large that all the conditions above hold and C_4κ_0 ≤ 1/100, κ_0 ≤ 1/20, C_4/m_0 ≤ 1/1000.

For n − 1 < m_0 the inequalities (C.1), (C.2) follow from Nazarov's lemma sup_I|p| ≤ (316|I|/|E|)^{n−1}sup_E|p| if C is large. Let m = n − 1 ≥ m_0, let E ⊂ (0,1] and ℓ be as in C.1, and apply C.2–C.6 to p = ℓ. Put L = (1/m)log|ℓ(0)|. For t ∈ [0,1], (1/m)log|ℓ(t)| = L + (1/m)Σ_klog|1 − t/t_k| + Re h(t), and this is ≤ 0 on E.

**Proof of (C.1).** Integrate against the equilibrium measure μ of E. As t_k ∈ E, ∫log|t − t_k|dμ(t) ≥ log cap E ≥ log(|E|/4). So

(7.1) L ≤ log(4/|E|) − 𝔅, 𝔅 = (1/m)Σ_klog(1/t_k) + ∫Re h dμ.

By (6.1) and Jensen's inequality

(7.2) 𝔅 ≥ log(1/t̄) + ½s²∫t(2t̄ − t − 2C_4κ_0)dμ(t) − C_4/m.

If t̄ ≥ ½ + C_4κ_0, the first two terms are ≥ 0. If t̄ < ½ + C_4κ_0 ≤ 0.51, the first term is ≥ 0.67 and the second one ≥ −s² ≥ −0.01. So 𝔅 ≥ −C_4/m, |ℓ(0)| ≤ e^{C_4}(4/|E|)^m, and (C.3) gives (C.1). ∎

**Proof of (C.2).** Let now |E| ≤ 0.8. Let ω be the harmonic measure of ℂ ∪ {∞} ∖ E at the point 0 and G the value at 0 of the Green function of this domain with pole at ∞. For z ∈ E, ∫log|t − z|dω(t) = log|z| − G (all points of E are regular). So integration of (1/m)log|ℓ| ≤ 0 against ω gives L ≤ G − ∫Re h dω. By the theorems of Bernstein–Walsh and Remez G = lim_k(1/k)log sup{|P(0)| : deg P ≤ k, |P| ≤ 1 on E} ≤ log ρ(1/|E|).

*Case t̄ ≥ ½ + C_4κ_0.* By (6.1) ∫Re h dω ≥ ½s²∫t(2t̄ − t − 2C_4κ_0)dω − C_4/m ≥ −C_4/m, so |ℓ(0)| ≤ e^{C_4}ρ(1/|E|)^m.

*Case t̄ < ½ + C_4κ_0.* By (7.1), (7.2) L ≤ log(4t̄/|E|) + 0.011, and 4t̄e^{0.011} ≤ 2.04·1.012 < 2.07, while ρ(1/δ) = (1 + √(1 − δ))²/δ ≥ (1 + √0.2)²/δ > 2.09/δ for δ ≤ 0.8. So L < log ρ(1/|E|).

In both cases (C.3) gives (C.2). ∎

*Best possible.* For (C.2): polynomials of degree m are limits of n-term sums with frequencies in an arbitrarily short interval, and T_m(2r − 1)^{1/m} → ρ(r). For (C.1): ρ(r)/r → 4 as r → ∞. ∎

## C.8. Theorem C′: E in a short interval V, I arbitrary

> **Theorem C′.** There are absolute constants κ_1 > 0, X_2 ≥ 1 and C such that the following holds. Let V be a bounded interval, E ⊂ V measurable, |E| > 0, p a sum of n exponentials with real frequencies in an interval of length κ_1(n − 1)/|V|.
> (a) If E is a finite union of closed intervals, x ∈ ℝ, dist(x, V) ≥ X_2|V| and n is larger than an absolute constant, then |p(x)| ≤ Cn^{3/2}e^{(n−1)G_E(x)}sup_E|p|, where G_E is the Green function of ℂ ∪ {∞} ∖ E with pole at ∞.
> (b) For all n ≥ 2 and every interval I ⊃ V, sup_I|p| ≤ Cn^{3/2}(4|I|/|E|)^{n−1}sup_E|p|, and if |E| ≤ 0.8|I| also sup_I|p| ≤ Cn^{3/2}ρ(|I|/|E|)^{n−1}sup_E|p|.

So the restriction on the spread involves only the length of an interval that contains E, not |I|. (a) says that for far points x polynomials are extremal for *each* set E ⊂ V, up to Cn^{3/2}. Both are consequences of the following statement, in which E does not occur.

> **Proposition C8.** Let m = n − 1 ≥ m_0, |λ_j| ≤ κ_1m, Σλ_j = 0, and let ℓ ∈ H_Λ ∖ {0} vanish at m distinct points t_1, …, t_m ∈ [0,1]. Let X ≥ X_2 and let μ be a probability measure on [0,1]. Then
>
> (8.0) log|ℓ(−X)| ≤ ∫log|ℓ|dμ + Σ_k[log(X + t_k) − ∫log|t − t_k|dμ(t)] + ½log m + C.

(For polynomials ℓ of degree m there is equality without the last two terms.)

*Proof of (a).* Let V = [0,1], x = −X (affine map, reflection). By C.1, |p(−X)| ≤ n|ℓ(−X)|sup_E|p| for some ℓ ∈ H_Λ with m zeros t_k ∈ E and |ℓ| ≤ 1 on E. Take for μ the harmonic measure of ℂ ∪ {∞} ∖ E at −X. As in C.7, ∫log|t − t_k|dμ = log(X + t_k) − G_E(−X). So (8.0) gives |ℓ(−X)| ≤ Cm^{1/2}e^{mG_E(−X)}. ∎

*Proof of (b).* Small n are covered by Nazarov's lemma, if C is large. Let |p(x)| = sup_I|p| and I_x = conv(V ∪ {x}) ⊂ I. If dist(x, V) < X_2|V|, let I′ = I_x if |E| ≤ 0.8|I_x| or if we only want the first inequality, and otherwise I_x ⊂ I′ ⊂ I with |I′| = |E|/0.8. Then |I′| ≤ 1.25(X_2 + 1)|V|, and Theorem C applies to I′ if κ_1 ≤ κ_0/(1.25(X_2 + 1)). If dist(x, V) ≥ X_2|V|, use (a) (after an approximation of E by finite unions of intervals) and Remez' theorem G_E(x) ≤ log ρ(|I_x|/|E|). ∎

*Proof of Proposition C8.* We use the notation of C.5, C.6 for p = ℓ (κ_1 ≤ κ_0), S = s² + 1/m, lead = |B(0)|/m!. C denotes absolute constants (they depend on q_0).

*Step 1: comparison with the polynomial with the same τ.* By C.6(a) β_τ(ς) := 𝒢_τ^{−1}(ς) − 1/ς is analytic in |ς| < 1/6, real for real ς, β_τ(0) = t̄; put b_τ(σ) = −i∫_0^σβ_τ(iσ′)dσ′. *We have |β − β_τ| ≤ CS for |g| ≤ q_0 and so |b(σ) − b_τ(σ)| ≤ CS|σ| for |σ| ≤ q_0.* Indeed, let z ∈ Γ_{2q_0}, ς = 𝒢_τ(z), g = g(z) = ς + H(z), |H| ≤ CS by C.6(d). By (5.2) β(g) = 1/ς + β_τ(ς) − 𝒢_ν(g) + O(1/m), and |1/g − 𝒢_ν(g)| ≤ C/m + |∫x²g^{−2}(g − ix)^{−1}dν| ≤ CS because ∫x dν = 0. So |β(g) − β_τ(g)| ≤ CS on the curve g(Γ_{2q_0}), which surrounds {|g| ≤ q_0}; use the maximum principle, and b′(σ) = −iβ(iσ).

*Step 2: |(1/m)log|φ| − (1/m)log lead| ≤ CS on [0,1].* The formula for p(z) in the proof of Lemma C4 is valid for z ∈ Γ_{2q_0} (|z| ≥ 1/(4q_0) = 2/r_0), and Laplace's method gives there

 ℓ(z) = c·(2πm)^{−1/2}B(0)m^{−m}e^{mΨ(z)}(1 + O(ε″ + m^{−1/2})), |c| = 1, Ψ(z) = crit_σ[b(σ) + iσz − log σ − ∫log(1 − x/σ)dν(x)],

the critical value near |σ| = 1/|z| (σ = ζ/z). The polynomial P(z) = lead·Π(z − t_k) has |B_P(0)| = m!lead = |B(0)|, and the same formula holds for it with Λ = 0 and its function b_P, where |b_P(σ) − b_τ(σ)| ≤ C|σ|/m by Step 1 for Λ = 0. The two functions of σ differ by at most CS near the critical point, hence also the critical values, and |log|ℓ(z)/P(z)|| ≤ CSm + C ≤ C′Sm. So the harmonic function (1/m)log|φ| − (1/m)log lead is ≤ CS in modulus on Γ_{2q_0}, and hence in Ω_{2q_0} ⊃ [0,1].

*Step 3.* Since log|ℓ(t)| = Σ_klog|t − t_k| + log|φ(t)|, Step 2 gives

(8.1) (1/m)log lead ≤ (1/m)∫log|ℓ|dμ − (1/m)Σ_k∫log|t − t_k|dμ(t) + C_9S.

*Step 4: upper bound at −X.* Let q_1 = q_0/2, κ_1 ≤ q_1/4, 0 < a ≤ a_0, a_0 < q_1 a small absolute constant, and let Γ be the boundary of the rectangle |Re σ| ≤ q_1, −q_1 ≤ Im σ ≤ a. With x_j = λ_j/m and s = mσ in (3.2)

 |ℓ(−X)| ≤ (|B(0)|m^{−m}/2π)∫_Γexp{m[Re b(σ) + X Im σ]}Π_j|σ − x_j|^{−1}|dσ|.

On the upper side σ = ξ + ia. Re b_τ(ξ + ia) is even in ξ (β_τ is real on ℝ), so by Step 1 Re b(ξ + ia) ≤ b_τ(ia) + C(ξ² + S). Let j_1, j_2 be the indices of the two smallest |x_j|; recall (1/m)Σx_j² = s². As log(1 + y²/a²) ≥ (y²/q_0²)log(1 + q_0²/a²) for |y| ≤ q_0 (concavity in y²) and Σx_j = 0,

 Π_{j≠j_1,j_2}|ξ + ia − x_j|^{−1} = a^{−(m−1)}exp{−½Σ_{j≠j_1,j_2}log(1 + (ξ − x_j)²/a²)} ≤ a^{−(m−1)}exp{−(m/2)q_0^{−2}log(q_0/a)(ξ² + s²)}

for m ≥ 20, while ∫_ℝ|ξ + ia − x_{j_1}|^{−1}|ξ + ia − x_{j_2}|^{−1}dξ ≤ π/a. So if a_0 is small, the upper side contributes at most Ca^{−m}exp{m[aX + b_τ(ia) − C_9s²]} (the term CS = Cs² + C/m of the exponent costs a constant factor). On the other three sides |σ − x_j| ≥ q_1/2, Im σ ≤ a, |b| ≤ C, so they contribute at most e^{maX}(C/q_1)^{n}, which is ≤ e^{−m}a^{−m}e^{maX + mb_τ(ia)} for a ≤ a_0. (The estimates are uniform in X ≥ 0; as C_9s² ≤ 1 the last bound is not larger than the first one.)

Choose a = a_X = ∫dτ(t)/(X + t) ∈ [1/(X+1), 1/X]; a_X ≤ a_0 if X_2 = 1/a_0. Then −X = 𝒢_τ^{−1}(−a_X), that is X + β_τ(−a_X) = 1/a_X. So the function χ(X) = a_XX + b_τ(ia_X) − log a_X has the derivative χ′(X) = a_X + a_X′[X + β_τ(−a_X) − 1/a_X] = a_X, and χ(X) − log X → 1 as X → ∞; hence χ(X) = 1 + ∫log(X + t)dτ(t). As |B(0)|m^{−m}e^m = lead·m!m^{−m}e^m ≤ Cm^{1/2}lead,

(8.2) (1/m)log|ℓ(−X)| ≤ (1/m)log lead + (1/m)Σ_klog(X + t_k) − C_9s² + (1/m)log(Cm^{1/2}).

(8.1) and (8.2) give (8.0). ∎

## C.9. Theorem D: small measurable sets, all real frequencies — the constant is exactly 4

This section uses `targets/turan-measurable-sharp/constructor_A.md` (Theorem A′ and its proof), quoted as [A′]; there it is shown that the base constant is 4 + o(1) as |E|/|I| → 0, for all real frequencies. We remove the o(1).

> **Theorem D** (conditional on the check of [A′]). There is an absolute constant δ_0 > 0, and for every δ ∈ (0, δ_0) there is n_0(δ), such that for all n ≥ n_0(δ), all bounded intervals I, all measurable E ⊂ I with δ|I| ≤ |E| ≤ δ_0|I| and all sums p of n exponentials with real frequencies
>
> sup_I|p| ≤ (4|I|/|E|)^{n−1} sup_E|p|.

*Equivalent form.* Let I = [0,1], sup_I|p| = 1, E_γ = {t ∈ I : |p(t)| ≤ e^{−γm}}, m = n − 1. If γ ≥ γ_0 and n ≥ N_0(γ) (N_0 locally bounded), then |E_γ| < 4e^{−γ}. (If Theorem D fails for E, p, let γ = log(4/|E|); then E ⊂ E_γ and |E_γ| ≥ 4e^{−γ}.)

*Proof.* Suppose the statement is false. Then there is a sequence of examples with |E_γ| ≥ 4e^{−γ}, γ → ∞ and n → ∞ faster than any prescribed function of γ. o(1) denotes quantities that tend to 0 along this sequence, C absolute constants. We may assume that all coefficients of p are ≠ 0 (if only m′ + 1 of them are ≠ 0, then |p| ≤ e^{−γ′m′} on E_γ with γ′ = γm/m′ ≥ γ, and we consider m′, γ′; if m′ stays bounded, |E_γ| ≤ 316e^{−γm/m′} by Nazarov's lemma). Let E = E_γ, |p(x_1)| = 1, x_1 ∈ [0,1], and fix κ′ = 1/100, κ″ = κ′/4. We write (NL) for Nazarov's lemma sup_J|g| ≤ (316|J|/|F|)^{N}sup_F|g|, F ⊂ J, for sums g of at most N + 1 exponentials.

**Step 1: the frequencies are concentrated.** *There are ξ_* ∈ ℝ and c → 0 such that all but o(m) points of Λ lie in [ξ_* − cm/2, ξ_* + cm/2]; c tends to 0 as slowly as we like.*

We use the notation of [A′], Sections 8 and 9, with L = γ: f = A(D)p ∈ H_{Λ_in}, |Λ ∖ Λ_in| = o(m), N_1 = |Λ_in| − 1, the centres y ∈ 𝒴, the numbers b_y, the window length w_+ ≤ 3. By [A′], Section 9, |E| ≤ (4 + o(1))e^{−γ}Σ_{y∈𝒴}b_y + o(1)e^{−γ}, and Σb_y ≤ 2/π + o(1) if 𝒴 has more than one point. Since |E| ≥ 4e^{−γ}, 𝒴 = {y} and b_y ≥ 1 − o(1). Let |f(x′)| = sup_I|f| ≥ e^{−o(1)m} ([A′], Lemma 13), τ = |x′ − y|. By [A′], Lemma 3, b_y ≤ (1 + o(1))max(τ, 4w_+γ^{−3}); so τ ≥ 1 − o(1). By the proof of that lemma, for every enumeration λ_1, …, λ_{N_1+1} of Λ_in,

 f(x′) = Σ_{j=0}^{N_1}γ_j[λ_{j+1}, …, λ_{N_1+1}]e^{i(x′−y)·}, |γ_j| ≤ 2(2w_+/(γ³N_1))^je^{o(1)m}N_1!b_y^{−N_1}.

For real μ_0, …, μ_k, k ≥ 2, and τ > 0,

(9.1) |[μ_0, …, μ_k]e^{±iτ·}| ≤ C√k·(τ^k/k!)·max_{ξ∈ℝ}Π_{i=2}^k(1 + ((ξ − μ_i)τ/k)²)^{−1/2}

(the divided difference is (1/2πi)∫e^{iτs}Π(s − μ_i)^{−1}ds over the line Im s = −k/τ; use |s − μ_i| ≥ k/τ and the Cauchy–Schwarz inequality for the factors i = 0, 1). As τ ≤ 1 and b_y ≥ 1 − o(1), one of the N_1 + 1 terms shows that for some j

 e^{−o(1)m} ≤ (Cγ^{−3})^j·max_ξΠ_{i≥j+3}(1 + ((ξ − λ_i)τ/m)²)^{−1/2}.

So j = o(m), and there is ξ_* with Σ_{i≥j+3}log(1 + ((ξ_* − λ_i)τ/m)²) = o(m). Hence for each fixed c > 0 all but o(m) points of Λ are in [ξ_* − cm/2, ξ_* + cm/2], and we can let c → 0 slowly. ∎(Step 1)

Let ξ_* = 0 (multiply p by an exponential) and let c → 0 so slowly that log(1/c) = o(γ).

**Step 2: elimination of frequencies, two general facts.** For a finite set M ⊂ ℝ ∖ {0} let A_M(D) = Π_{μ∈M}(1 − D/μ), D = −i d/dt. We always eliminate the points of M one after the other, in the order of decreasing |μ|.

(2a) *Let g ∈ H_{Λ_1}, |Λ_1| ≤ n, M ⊂ Λ_1, and let |λ| ≤ 2|μ| for μ ∈ M, λ ∈ Λ_1 ∖ M. Let J be an interval, |J| ≤ 1, b := max(|J|, m/min_M|μ|), and F ⊂ J, |F| > 0. Then the mean over F of Σ_{μ∈M}log(1 + X_μ) is at most |M|·(1 + log(1 + Cb/|F|)); here X_μ = |g_μ′|/(|μ||g_μ|), g_μ the function before the elimination of μ. Note |A_M(D)g| ≤ |g|Π(1 + X_μ).* This is the proof of [A′], Lemma 9: g_μ has at most m + 1 frequencies, all in [−2|μ|, 2|μ|]; the weak type estimate there (after rescaling J to length 1, with the parameter max(m, |μ||J|)) gives |{t ∈ J : X_μ > u}| ≤ (C/u)max(m/|μ|, |J|).

(2b) *Going back.* *Let K_l ≥ 1 or K_l = c, g ∈ H_{Λ_1}, Λ_1 ⊂ Λ, r ∈ (0,1]. There are ξ_± ∈ ±[K_lm, 2K_lm] such that for g_low (the part of g with frequencies in Λ_low = Λ_1 ∩ (ξ_−, ξ_+)) and g^♯ = A_M(D)g = A_M(D)g_low, M = Λ_1 ∖ Λ_low:*

 |g_low(t)| ≤ (C(1 + 1/(rK_l)))^{m}·sup_{|x|≤r}|g^♯(t + x)|, t ∈ ℝ.

Proof: choose ξ_± by averaging such that Σ_{λ∈Λ, |λ−ξ_±|<K_lm/2}log(K_lm/|λ − ξ_±|) ≤ 4n. Let Π = {ξ_− ≤ Re s ≤ ξ_+, |Im s| ≤ y_0}, y_0 = 40m/r, ĝ_t(s) = Σ_{λ∈Λ_low}g^♯_λe^{iλt}/(s − λ), g^♯_λ the coefficients of g^♯. Then g_low(t) = (1/2πi)∮_{∂Π}ĝ_t(s)A_M(s)^{−1}ds. By (a), (b) in the proof of [A′], Lemma 1, |ĝ_t| ≤ 3y_0^{−1}sup_{|x|≤r}|g^♯(t + x)| for |Im s| = y_0, and on the vertical sides |ĝ_t| ≤ C^mΠ_{λ∈Λ_low,|λ−ξ_±|<3y_0}(3y_0/|λ − ξ_±|)·y_0^{−1}sup|g^♯| ≤ (C(1 + y_0/(K_lm)))^my_0^{−1}sup|g^♯|. For μ ∈ M and s ∈ ∂Π, |1 − s/μ| ≥ |μ − ξ_±|/|μ|, which is ≥ 1/5 if |μ − ξ_±| ≥ K_lm/2 and ≥ |μ − ξ_±|/(3K_lm) otherwise; so |A_M(s)|^{−1} ≤ C^m. The length of ∂Π is ≤ C(K_lm + y_0) ≤ C^my_0. (For K_l = c the constant is (C/c)^m = e^{o(γ)m}.)

**Step 3: E lies in a short interval up to measure e^{−3γ}.** *There is an interval V ⊂ [0,1], |V| ≤ 10e^{−(1−2κ′)γ}, with |E ∖ V| ≤ e^{−3γ}.*

Apply (2b) to p with K_l = c, r = ½: g := A_M(D)p ∈ H_{Λ″}, Λ″ = Λ ∩ (ξ_−, ξ_+), |M| = o(m) by Step 1, p = p″ + p_o the corresponding splitting, |p″(t)| ≤ e^{o(γ)m}sup_{|x|≤1/2}|g(t + x)|.

*g is small on large parts of E:* by (2a) with J = [0,1], b ≤ 1/c, for F ⊂ E, |F| ≥ e^{−4γ}, there is F′ ⊂ F, |F′| ≥ |F|/2, with |g| ≤ e^{−(1−o(1))γm} on F′. *sup_{[−1,2]}|g| ≥ e^{−o(1)γm}:* suppose sup_{[−1,2]}|g| ≤ e^{−ςγm} with a fixed ς ∈ (0,1) for a subsequence. Then |p″| ≤ e^{−ςγm/2} on [0,1], |p_o(x_1)| ≥ ½ and |p_o| ≤ 2e^{−ςγm/2} on E, |E| ≥ 4e^{−γ}; but p_o has o(m) terms, so (NL) gives |p_o(x_1)| ≤ (316e^γ)^{o(m)}·2e^{−ςγm/2} < ½, a contradiction.

The frequencies of g lie in an interval of length ≤ 4cm, c → 0; so by Langer's lemma g has at most (1 + o(1))m zeros z_k in D(½, 8), and |g| ≤ e^{Cm}sup_{[−1,2]}|g| there. As in [A′], (F8) and (5.1): if t ∈ [0,1] and |g(t)| ≤ e^{−(1−o(1))γm}, then

(9.2) Σ_klog(1/|t − z_k|) ≥ (1 − o(1))γm (sum over the zeros in D(½, 8) with |t − z_k| < 1).

*A disc with almost all zeros.* Let r = e^{−(1−κ′)γ}, F ⊂ E, |F| = 4e^{−γ}, and F′ as above. Let F″ be the set of the t ∈ F′ such that D(t, r) contains fewer than (1 − κ″)m zeros. We show |F″| < |F′|. Cover [0,1] by ≤ 9/r intervals Q of length ≤ r/4 with disjoint interiors and centres c_Q, let Z_Q be the set of the zeros in D(c_Q, 5r/8), |Z_Q| = θ_Qm. If t ∈ F″ ∩ Q, then D(c_Q, 5r/8) ⊂ D(t, r), so θ_Q < 1 − κ″, and the zeros outside Z_Q have distance ≥ r/2 from t. Their number is at most (1 − θ_Q + o(1))m, so (9.2) gives Σ_{z_k∈Z_Q}log(1/|t − z_k|) ≥ [1 − o(1) − (1 − θ_Q)(1 − κ′)]γm = [κ′ + θ_Q(1 − κ′) − o(1)]γm. By Pólya's inequality

 |F″ ∩ Q| ≤ 4exp{−(1 − κ′)γ − (κ′ − o(1))γ/θ_Q} (and F″ ∩ Q = ∅ if θ_Q = 0).

Each zero belongs to at most C sets Z_Q, so Σθ_Q ≤ C. For the Q with θ_Q ≥ ¼ (at most C) the bound is ≤ 4e^{−γ}exp{−κ′γ((1 − κ″)^{−1} − 1) + o(1)γ} ≤ e^{−γ−κ′κ″γ/2}. For θ_Q < ¼ we have exp{−κ′γ/(2θ_Q)} ≤ e^{−2κ′γ} and exp{−(κ′/2 − o(1))γ/θ_Q} ≤ θ_Q, so the sum over these Q is ≤ C·4e^{−(1−κ′)γ−2κ′γ} ≤ e^{−γ−κ′γ/2}. So |F″| = o(1)e^{−γ} < |F′|. Hence there is y_1 ∈ E such that D(y_1, r) contains at least (1 − κ″)m zeros of g.

*The rest of E.* Let V = {t ∈ [0,1] : |t − y_1| ≤ r_V}, r_V = 5e^{−(1−2κ′)γ}, and suppose |E ∖ V| > e^{−3γ}. There is F′ ⊂ E ∖ V, |F′| ≥ ½e^{−3γ}, with (9.2) for t ∈ F′. The zeros in D(y_1, r) contribute to (9.2) at most log(1/(r_V − r)) ≤ (1 − 2κ′)γ each, so the at most (κ″ + o(1))m other zeros contribute at least [1 − o(1) − (1 − 2κ′)]γm = (2κ′ − o(1))γm. By Pólya's inequality |F′| ≤ 4exp{−(2κ′ − o(1))γ/(κ″ + o(1))} ≤ e^{−7γ}, a contradiction (2κ′/κ″ = 8). ∎(Step 3)

Let E_0 = E ∩ V; |E_0| ≥ 4e^{−γ} − e^{−3γ}. By (NL) 1 = |p(x_1)| ≤ (316|conv(V ∪ {x_1})|/|E_0|)^me^{−γm}, so |conv(V ∪ {x_1})| ≥ 1/80. By reflection let x_1 be to the left of V. Let T ≤ 1 be the right end of V and d(t) = T − t; so 1/80 ≤ d(x_1) ≤ 1.

**Step 4: elimination of the far frequencies.** Let K = e^{(1−4κ′)γ}, Λ_3 = {λ ∈ Λ : |λ| > Km}, o_3 = |Λ_3| = o(m), Λ_c = Λ ∖ Λ_3, N = |Λ_c| − 1 = m − o_3, μ_1, …, μ_{o_3} the points of Λ_3 in the order of decreasing modulus, f_0 = p, f_i = (1 − D/μ_i)f_{i−1}, f = f_{o_3} ∈ H_{Λ_c}. All coefficients of f_i are ≠ 0. We use (2a) with J = V, b ≤ 10e^{−(1−4κ′)γ}: the mean of Σ_ilog(1 + X_i) over a set F ⊂ E_0 of measure ε|E_0| is at most o_3(4κ′γ + log(1/ε) + C). Applied to the set where this sum is larger than the given bound this shows: for each ε ∈ (0,1) we have Σ_ilog(1 + X_i) ≤ o_3(4κ′γ + log(1/ε) + C) on E_0 up to a set of measure ≤ ε|E_0|. Take ε = e^{−κ′γ} and ε = e^{−2γ}: there are compact sets E_g ⊂ E_1 ⊂ E_0 with

(9.3) |E_1| ≥ (1 − 2e^{−2γ})|E_0|, |E_1 ∖ E_g| ≤ 2e^{−κ′γ}|E_0|,
 |f_i| ≤ e^{−γm+3γo_3} on E_1, |f_i| ≤ e^{−γm+6κ′γo_3} on E_g, 0 ≤ i ≤ o_3.

**Step 5: the high part of f_i is negligible.** Let K_l = e^{γ/2} and let f_i = f_{i,low} + f_{i,high} be the splitting at the points ξ_± of (2b) (with Λ_1 = the set of frequencies of f_i). *Then |f_{i,high}| ≤ e^{−γm/3} on [−2,2] for all i.*

Let g^♯ = A_M(D)f_i, M the set of the frequencies of f_{i,high}; |M| = o(m), |μ| ≥ K_lm for μ ∈ M. By (2a) with J = V, F = E_1, b ≤ e^{−γ/2}, there is F′ ⊂ E_1, |F′| ≥ e^{−γ}, with |g^♯| ≤ e^{−(1−o(1))γm} on F′. By (NL) |g^♯| ≤ (Ce^{−γ/2}/|F′|)^me^{−(1−o(1))γm} ≤ e^{−(½−o(1))γm} on {t : dist(t, V) ≤ e^{−γ/2}}. By (2b) with r = e^{−γ/2} (rK_l = 1) |f_{i,low}| ≤ C^me^{−(½−o(1))γm} on V. So |f_{i,high}| ≤ e^{−(½−o(1))γm} on E_1, and since f_{i,high} has o(m) terms, (NL) gives |f_{i,high}| ≤ (Ce^γ)^{o(m)}e^{−(½−o(1))γm} ≤ e^{−γm/3} on [−2,2].

**Step 6: a lower bound for f.** *There is x_* ∈ ℝ with d_0 ≤ d(x_*) ≤ 2, d_0 := e^{−γ/4}, and |f(x_*)| ≥ e^{−o_3}d(x_*)^m.*

Let W(t) = −log d(t) − C_5(2 − d(t)/d_0)_+² − C_5(d(t) − 1)_+², Θ_i = max{(1/m)log|f_i(t)| + W(t) : d_0 ≤ d(t) ≤ 2}. By (NL) the supremum of |f_i| over d_0 ≤ d ≤ 2d_0 is at most C^m times the supremum over 2d_0 ≤ d ≤ 4d_0, and the supremum over 1 ≤ d ≤ 2 at most C^m times the one over ½ ≤ d ≤ 1. So if C_5 is a large absolute constant, every maximum point t_0 satisfies 1.5d_0 ≤ d(t_0) ≤ 1.5. In {d_0 ≤ d ≤ 2} the function W is C^{1,1} with |W′| ≤ C/d_0, |W″| ≤ C/d_0². We show

(9.4) Θ_i ≥ Θ_{i−1} − (1/m)log(4/3), 1 ≤ i ≤ o_3.

As Θ_0 ≥ (1/m)log|p(x_1)| − log d(x_1) ≥ 0, this gives Θ_{o_3} ≥ −o_3/m, which is the claim, because the last two terms of W are ≤ 0.

Let t_0 be a maximum point for f_{i−1} and M_0 = |f_{i−1}(t_0)|. By induction Θ_{i−1} ≥ −1, so M_0 ≥ e^{−m}d_0^m = e^{−m−γm/4}. Write f_{i−1} = g_0 + h_0 (low and high part as in Step 5); |h_0| ≤ e^{−γm/3} ≤ e^{−γm/20}M_0 on [−2,2]. For |t − t_0| ≤ d_0/2 we have |f_{i−1}(t)| ≤ M_0exp{m[W(t_0) − W(t)]}, and W(t_0) − W(t) = −W′(t_0)(t − t_0) + O((t − t_0)²/d_0²) = O(1). So G(z) = g_0(z)e^{mW′(t_0)(z−t_0)}/M_0 satisfies log|G(t)| ≤ log 2 + Cm(t − t_0)²/d_0² for real t, |t − t_0| ≤ d_0/2, and, since the frequencies of g_0 are ≤ 2K_lm in modulus, log|G(z)| ≤ Cm(1 + K_ld_0) =: mY for |z − t_0| ≤ d_0/2 ([A′], (F7)). In the half-disc {|z − t_0| < d_0/2, Im z > 0} the harmonic measure of the arc at z = x + iy, |z − t_0| ≤ d_0/4, is ≤ C|y|/d_0 and the harmonic extension of (t − t_0)² is ≤ C((x − t_0)² + |y|d_0). So log|G(z)| ≤ log 2 + Cm|z − t_0|²/d_0² + CmY|y|/d_0 there, the same in the lower half-disc, and |G| ≤ C for |z − t_0| ≤ d_0/(mY). By Cauchy's estimate |G′(t_0)| ≤ CmY/d_0, and

 |g_0′(t_0)| ≤ CM_0m(1/d_0 + K_l) ≤ M_0·Km/8.

Further |h_0′(t_0)| ≤ Cϱ^{−1}sup_{|z−t_0|≤ϱ}|h_0| with ϱ = min(d_0/2, 1/|μ_i|); all frequencies of h_0 are ≤ |μ_i| in modulus, so |h_0| ≤ C^msup_{[−2,2]}|h_0| there and |h_0′(t_0)| ≤ C^m(|μ_i| + 1/d_0)e^{−γm/20}M_0 ≤ M_0|μ_i|/8. Since |μ_i| > Km, |f_{i−1}′(t_0)| ≤ M_0|μ_i|/4 and |f_i(t_0)| = |f_{i−1}(t_0) + if_{i−1}′(t_0)/μ_i| ≥ ¾M_0. This proves (9.4).

**Step 7: weighted Fekete points and the test measure.** Let w = 1 on E_g and w = e^{−3γo_3} on E_1 ∖ E_g; w is upper semicontinuous on the compact set E_1. Let (t_0, …, t_N) ∈ E_1^{N+1} maximise |det(f_j(t_k))|Πw(t_k) (f_j a basis of H_{Λ_c}). The Lagrange functions satisfy |ℓ_k(t)|w(t) ≤ w(t_k) on E_1, and by (9.3) |f(t_k)|w(t_k) ≤ e^{−γm+6κ′γo_3}. So f(x_*) = Σf(t_k)ℓ_k(x_*) gives, for one of the functions ℓ = ℓ_k/w(t_k),

(9.5) |f(x_*)| ≤ (N + 1)e^{−γm+6κ′γo_3}|ℓ(x_*)|, ℓ has N distinct zeros in E_1, log|ℓ| ≤ 3γo_3·1_{E_1∖E_g} on E_1.

*The test measure.* Let x = x_*, J_1 = [T − |E_1|, T], φ_1(t) = T − |E_1 ∩ [t, T]| for t ∈ [x, T]. Then φ_1(t) ≥ t, |φ_1(t) − φ_1(t′)| ≤ |t − t′|, and φ_1 maps 1_{E_1}dt to the Lebesgue measure on J_1. Let ω_1 = w_1(u)du be the harmonic measure of ℂ ∪ {∞} ∖ J_1 at x, and dμ(t) = 1_{E_1}(t)w_1(φ_1(t))dt, a probability measure on E_1. For ζ ∈ J_1, ∫log|u − ζ|dω_1(u) = log|ζ − x| − log ρ(r_1), r_1 = d(x)/|E_1|. Hence for z ∈ E_1

(9.6) ∫log|t − z|dμ(t) ≥ ∫log|φ_1(t) − φ_1(z)|dμ(t) = log(φ_1(z) − x) − log ρ(r_1) ≥ log(z − x) − log ρ(r_1).

As d(x) ≥ d_0 is much larger than |E_1|, w_1(u) ≤ C((u − T + |E_1|)(T − u))^{−1/2}, so μ(F) ≤ C(|F|/|E_1|)^{1/2} for F ⊂ E_1; in particular μ(E_1 ∖ E_g) ≤ Ce^{−κ′γ/2}.

*End of the proof.* Apply Proposition C8 to ℓ ∈ H_{Λ_c}, after the affine map of V to [0,1] and multiplication by an exponential which makes the sum of the frequencies 0: the spread of Λ_c is ≤ 2Km, 2Km|V| ≤ 20e^{−2κ′γ}m ≤ κ_1N/2, N ≥ m/2, dist(x_*, V) ≥ X_2|V|. (8.0) with the measure μ, (9.5) and (9.6) (z = zeros of ℓ) give

 log|ℓ(x_*)| ≤ 3γo_3·Ce^{−κ′γ/2} + N log ρ(r_1) + C log m ≤ o_3 + N log ρ(r_1) + C log m.

With Step 6 and (9.5), writing d = d(x_*),

(9.7) m log d − o_3 ≤ −γm + 6κ′γo_3 + o_3 + (m − o_3)log ρ(d/|E_1|) + C log m.

Now ρ(r) = 4r((1 + √(1 − 1/r))/2)² ≤ 4re^{−1/(2r)}, |E_1| ≥ (1 − 2e^{−2γ})(4e^{−γ} − e^{−3γ}), and d ≤ 2; so log ρ(d/|E_1|) ≤ γ + log d + 3e^{−2γ} − |E_1|/(2d) ≤ γ + log d − 0.9e^{−γ}. As log d ≥ −γ/4 and κ′ = 1/100, (9.7) gives

 0 ≤ −o_3(γ + log d) + 6κ′γo_3 + 2o_3 − 0.9e^{−γ}(m − o_3) + C log m ≤ −o_3(γ/2 − 2) − 0.4e^{−γ}m + C log m.

For large γ and m ≥ N_0(γ) the right side is negative, a contradiction. ∎

## Q. How this bears on the question of the sheet

* The sheet asks for A_∞^{meas} = limsup A_n^{meas} (all ratios). Lower bound 4. Known now: A = 4 for two intervals, all n (exact paper); base constant 4 + o(1) for measurable E as |E|/|I| → 0 (constructor A).
* Theorem C: the constant is 4 for all measurable sets and all ratios if the normalized spread κ = spread·|I|/(n−1) is ≤ κ_0. So polynomials are, uniformly in n and E, a strict local maximum of the problem. Theorem D: for |E|/|I| ≤ δ_0 the constant is exactly 4 for all real frequencies and large n; so the o(1) in constructor A's theorem can be omitted.
* *What remains for A_∞^{meas} = 4:* ratios |E|/|I| ∈ (δ_0, 1) with κ > κ_0. In this range p can have more than n − 1 zeros near I. All numerical competitors there are far from 4: progressions give at most 8/π, and the non-polynomial local maxima found in the optimization over Λ and E (first report, Section 7) have |E|/|I|·(growth)^{1/(n−1)} ≤ 1.8.
* *All n:* the exact form is (X). The theorems here lose Cn (Cn^{3/2}).

## N. Numerics, side results and failed attempts

**N.1. Checks** (`code_B/hciz_check.py`, `code_B/zero_count.py`, python-flint, 600–800 bits). (a) For n = 8, 14, 20, κ = 0.3, 0.6, 1.2, random Λ and zeros in [0,1], (1/m)log|φ(t)/φ(0)| divided by ½s²(2t̄t − t²) is (n−1)/(n+1) up to 1–2 % (the factor is the exact variance of the unitary integral). (b) For n = 8, 14 and random frequencies, two clusters, or progressions, p has exactly m zeros in |z − ½| ≤ 1/κ + 0.6 if κ ≤ 1 (one exception: 14 instead of 13 zeros for two clusters, κ = 1, at the radius 1.6), and extra zeros appear in |z − ½| ≤ 1 for two clusters and κ = 2, for random frequencies and κ = 4.

**N.2. The power trick** (from "n → ∞" to "all n") needs a construction that turns an n-term sum p into N-term sums with growth (growth of p)^{(N−1)/(n−1)}, N → ∞. p^k has as many terms as the k-fold sumset of Λ, which is k(n−1)+1 only for progressions. So it works for n = 2 (sup_I|p| ≤ (4|I|/|E|)sup_E|p| follows from the asymptotic statement; the exact constant is in the exact paper, Corollary 7) and for progressions only.

**N.3. A test measure for measurable sets.** Let χ : [0,|E|] → E be the monotone measure preserving map and μ = χ_*(arcsine law of [0,|E|]). Then ∫log|t − z|dμ(t) ≥ log(|E|/4) for all z ∈ ℂ, because |χ(x) − χ(x′)| ≥ |x − x′|; and μ(F) ≤ C(|F|/|E|)^{1/2}. It can replace the equilibrium measure in C.7 and is absolutely continuous, so weak type estimates can be integrated against it.

**N.4. Induction by removing one frequency** (`code_B/kratio.py`). With K_{Λ,E}(x,x) = sup{|p(x)|²/∫_E|p|² : p ∈ H_Λ}, E ⊂ [0,T], |E| = δ, consider q = (δ/4T)²·min_{λ = max Λ, min Λ}K_{Λ,E}(0,0)/K_{Λ∖λ,E}(0,0). If q ≤ 1 held always, then K_{Λ,E}(0,0) ≤ δ^{−1}(4T/δ)^{2(n−1)} and A_n^{meas} ≤ 4 for all n. Search over Λ and unions of 2–3 intervals: sup q = 0.75 for n = 2, 0.9375 for n = 3 (the values for coinciding frequencies and an interval at the far end), but 1.056 for n = 4 (two double frequencies at distance 4.67/T, E a tiny interval), and q is unbounded for n = 6 (0 can be a node of H_{Λ∖λ}). [failed]

**N.5. Large κ.** If |p(0)| = max_{[0,T]}|p|, one of the extreme frequencies λ_e satisfies |p′(0)/p(0) − iλ_e| ≥ S/2, S the spread, while p has at most m + ST/2π zeros in the strip over [0,T] and |{t : |Σ1/(t − z_k)| > u}| ≤ 4Z/u for Z points z_k ∈ ℂ. So removing λ_e costs a factor C_μ(1/π + 2/κ)T/|E|, where C_μ depends on the measure over which log|p| is averaged (4e for Lebesgue measure on E). For large κ this is smaller than 4T/|E|. But the base of this induction (κ of order 1) is not available with the constant 4 for the same average. [not used]

## L. Literature

Used and read: Turán's lemma and Nazarov's lemma in the form of F. Nazarov, Algebra i Analiz 5 (1993), Theorem 1.5 and Lemma 1.3 (Langer); the project papers `turan-small-sets` (Theorem B, the earlier bound for small spread) and `turan-exact-l2/constructor_A.md`; `turan-measurable-sharp/constructor_A.md` (for Theorem D). J. Novak, *On the complex asymptotics of the HCIZ and BGW integrals*, arXiv:2006.04304v1 (2020, marked "preliminary version"): Theorem 1.4 states, for complex coupling |z| ≤ ε and matrices of norm ≤ 1, a uniform expansion of the logarithm of ∫exp(zN tr AUBU*)dU, in particular that the integral has no zeros. This would give Proposition C5 and (6.1) for real points; we do not use it (its Theorem 4.4 is only sketched there) and prove what is needed directly.

Searches (29 December 2026, arXiv API): "Remez" with "exponential sums" / "exponential polynomials", "Turán" with "Nazarov" and "inequality", "Itzykson–Zuber" with "zeros", zeros of exponential polynomials in discs. Relevant hits: O. Friedland, arXiv:2606.24823 (new proof of the measurable inequality, no sharp constant); A. Brudnyi, Y. Yomdin, *Norming sets and related Remez-type inequalities*, J. Aust. Math. Soc. 100 (2016), 163–181, arXiv:1312.6050 (found by title, not read).

Verdicts: Theorems C, C′, D: NEW AS FAR AS WE CAN TELL. The second cumulant formula for the unitary integral is classical; the zero-freeness for small coupling is claimed in Novak's preprint for bounded matrices (our Proposition C5 is a different formulation with an independent proof).

Credit: Fekete points in Remez-type problems, Pólya's inequality |E| ≤ 4 cap E, Bernstein–Walsh, Remez; the resolvent polynomial B and the formulas (3.1), (3.2) are standard since Turán, Halász and Nazarov and are used in the same way in constructor_A.md.

## H. The steps an auditor should attack hardest

1. Lemma C1: the zeros of φ between R and κ^{−1/2} (the sum ΣR/|z_j − x_1| ≤ Cm/log(1/κ)); it makes h small, and everything starts from this.
2. Lemma C3: the contour of integration in (3.1) for complex s, the tail x > rR/4 (Turán's constant C_0 against xe^{−0.9x}).
3. Proposition C5: openness, closedness and the argument with the first bad parameter ϑ_*; in particular that B, not only φ, is controlled.
4. Lemma C6: the sign and the winding number (−1), the error e_k, and that β is analytic in the whole disc |g| < 2r_0 (this is where B has no zeros is used).
5. Lemma C7(d): the iteration with loss of domain.
6. (7.2) and the two cases of (C.2) (numbers 0.67, 2.07, 2.09).
7. C.8, Step 4: the removal of two factors and the uniformity in X; Step 2 (comparison of |φ| with the leading coefficient).
8. C.9, Step 1: (9.1) and the use of [A′], Section 9; Step 3: the sum over the intervals Q.
9. C.9, Step 6: the maximum point t_0 of |f_{i−1}|e^{mW} (two-sided control, the half-disc estimate) and Step 5, on which it rests (order of the quantifiers: γ large, then m ≥ N_0(γ)).
10. C.9, Step 7: weighted Fekete points, the test measure (9.6), and the balance (9.7) (coefficients of o_3γ and of e^{−γ}m).

## S. Proposed sheet text (LaTeX)

```latex
\begin{itemize}
\item \emph{Measurable sets, small spread of the frequencies: the constant is $4$ for all ratios.} Let $\rho(r)=2r-1+2\sqrt{r^2-r}\le4r$. There are absolute
constants $\kappa_0>0$ and $C$ such that for all $n\ge2$, all intervals $I$, all measurable $E\subset I$ with $|E|>0$ and all $p(t)=\sum_{j=1}^nc_je^{i\lambda_jt}$ whose real
frequencies lie in an interval of length $\kappa_0(n-1)/|I|$,
\[
\sup_I|p|\le Cn\Bigl(\frac{4|I|}{|E|}\Bigr)^{n-1}\sup_E|p|,\qquad\text{and}\quad \sup_I|p|\le Cn\,\rho(|I|/|E|)^{n-1}\sup_E|p|\ \text{ if }|E|\le0.8|I|.
\]
If $E$ lies in an interval $V\subset I$, it is enough that the frequencies lie in an interval of length $\kappa_1(n-1)/|V|$ (with $Cn^{3/2}$). The constant $4$ and the function
$\rho$ are best possible.

\emph{Proof in brief.} Let $I=[0,1]$, $|p(0)|=\sup_I|p|$, $m=n-1$. Fekete points of $E$ for the space $H_\Lambda=\operatorname{span}\{e^{i\lambda_jt}\}$ reduce the problem, up to a
factor $n$, to a function $p\in H_\Lambda$ with $|p|\le1$ on $E$ and $m$ zeros $t_k\in E$. Write $p(t)=\prod_k(t-t_k)\,\varphi(t)$. By a continuity argument in the spread and
Laplace's method for the polynomial $B(s)=\prod_j(s-\lambda_j)\sum_jc_j/(s-\lambda_j)$ the function $\varphi$ has no zeros in a large disc, and
$\frac1m\log|\varphi(t)/\varphi(0)|=\frac{s^2}2(2\bar tt-t^2)+O(\kappa_0s^2t+\frac1m)$, where $\bar t$ is the mean of the $t_k$ and $s^2$ the variance of $\lambda_j/m$. Integrate
$\log|p|\le0$ against the equilibrium measure of $E$ and use $\int\log|t-t_k|\,d\mu_E(t)\ge\log(|E|/4)$: this gives
$\frac1m\log|p(0)|\le\log\frac4{|E|}-\log\frac1{\bar t}-\frac{s^2}2\int t(2\bar t-t)\,d\mu_E+\dots$, and the sum of the last two main terms is $\le0$, because
$\bar t\ge\frac12$ or $\log(1/\bar t)\ge\log2$.
\item \emph{Small measurable sets: exactly $4$, for all real frequencies.} There is an absolute $\delta_0>0$ such that for $0<\delta<\delta_0$, $n\ge n_0(\delta)$, all measurable
$E\subset I$ with $\delta|I|\le|E|\le\delta_0|I|$ and all $p$ with $n$ real frequencies, $\sup_I|p|\le(4|I|/|E|)^{n-1}\sup_E|p|$. (The asymptotic theorem says that for a near-extremal $p$ all but
$o(n)$ frequencies are concentrated and $E$ lies, up to a negligible part, in one very short interval $V$; the far frequencies are eliminated one by one, each of them at a cost smaller than $4|I|/|E|$, and the
first theorem is applied to $V$. The slack $\log(4r)-\log\rho(r)\approx1/(2r)$ absorbs the errors.)
\item \emph{Open:} is $\lim_nA_n^{\rm meas}=4$? What is missing are ratios $|E|/|I|$ bounded away from $0$ together with frequencies that are spread over an interval of length
$>\kappa_0(n-1)/|I|$.
\end{itemize}
```

Bibliography entries (in addition to those of the sheet):
`\bibitem{Rem} E.~J.~Remez, \emph{Sur une propri\'et\'e des polyn\^omes de Tchebycheff}, Comm. Inst. Sci. Kharkov \textbf{13} (1936), 93--95.` (already on the sheet)
`\bibitem{Nov} J.~Novak, \emph{On the complex asymptotics of the HCIZ and BGW integrals}, arXiv:2006.04304 (2020).` (only if the remark on the unitary integral is kept)
