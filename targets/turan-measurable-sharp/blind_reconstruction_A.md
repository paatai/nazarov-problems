Curated by Paata Ivanisvili

# Blind reconstruction A: the constant 4 in Turán's lemma for measurable sets of small relative measure

Input read: only `blind_inputs/n129_measurable_statements.md` and the two rule files (`OWN_VM_RULES.md`, `CHECK_BRIEF.md`). No other text about the problem was opened.

**Level: 1** (no key lemmas requested or received).

| Claim | Verdict |
|---|---|
| Theorem A | PROVED (Section 6) |
| Theorem A′ | PROVED (Section 6; p ≢ 0 has to be assumed, otherwise the level set is all of I) |
| Theorem B | PROVED (Section 7) |

**Main idea.** For a finite union of intervals E there is an explicit probability measure ω_E on E (the pull-back of the arcsine law under a rational function whose lemniscate is E) such that ∫log|F|dω_E ≤ log(4ν/|E|) for *every* Cauchy transform F of a positive measure of mass ν (Section 1). Nazarov's idea to remove the frequencies one after the other and to average log|p′/p − iλ| over E then works with one fixed measure and costs only the factor (4/δ)(2m/S+1/π) per step, which is < 4/δ as soon as the span S of the frequencies (for |I| = 1) is ≥ 3m. For S ≤ 3m < 2πm there is room for one cluster of ≈ m zeros only, and this case is treated directly.

## 0. Conventions, black boxes, plan

**Conventions.** m = n − 1. A sum p(t) = Σ_{j=0}^m c_j e^{iλ_j t} has *exact order* m+1 if λ_0 < … < λ_m are real and all c_j ≠ 0 (m ≥ 0). S = S(p) = λ_m − λ_0 is its span. |p| does not change on ℝ if p is multiplied by e^{−i(λ_0+λ_m)t/2}; so we may assume λ_0 = −S/2, λ_m = S/2 (*centred* sums); p is then an entire function of exponential type S/2. D(a,r) is the open disc in ℂ, ℍ the open upper half plane, D = d/dt. Zeros are counted with multiplicity. By an affine change of the variable (which multiplies the frequencies by |I|) we may take **I = [0,1]** (by continuity the end points of I do not matter). 𝓔 is the family of all E ⊂ [0,1] that are finite unions of disjoint closed intervals of positive length.

**Black boxes used.**
* (N) Nazarov (box 1): sup_J|p| ≤ (316|J|/|E|)^m sup_E|p| for sums with at most m+1 terms, J a bounded interval, E ⊂ J measurable, |E| > 0. (Trivial for m = 0.)
* (Z) Langer (box 3): a sum of exact order m+1 and span S has at most m + Sb/(2π) zeros (with multiplicity) in every open vertical strip of width b.
* (R) Remez (box 4), only for Theorem B.

Halász' theorem (box 2) is not needed.

*Remark on multiplicities in (Z).* The count is by the argument principle, hence with multiplicity: on a vertical line Re z = a′ without zeros put w(y) = p(a′+iy); Re(e^{−iθ}w(y)) is a real exponential sum in y with at most m+1 terms, so for every θ for which it is not ≡ 0 it has at most m real zeros; hence the total change of arg w along the line is at most mπ in modulus (a larger change would give m+1 zeros for a set of θ of positive measure). On the horizontal sides at height ±H, H → ∞, one extreme term dominates and the change of the argument is S·(width) + o(1) altogether. So 2π·#zeros ≤ 2mπ + S·(width).

**Plan.** For E ∈ 𝓔 we construct a probability measure ω_E on E ("canonical measure") and prove for

  𝒟_E(p) := ∫log|p|dω_E − log sup_{[0,1]}|p|

the following statement.

**Theorem C.** For every η ∈ (0,1) there is δ_0 = δ_0(η) > 0 such that for all E ∈ 𝓔 with |E| = δ ≤ δ_0, all m ≥ 0 and all sums p of exact order m+1

  𝒟_E(p) ≥ −m·log((4+η)/δ).

Since ∫log|p|dω_E ≤ log sup_E|p|, Theorem A follows. Theorem C is proved by induction on m. If S ≥ 3m, one frequency is removed; this costs at most log(4/δ) (Section 3; the true cost is about log((4/δ)(2m/S + 1/π)), and 2/3 + 1/π < 1). If S ≤ 3m, then S < 2πm, there is room for only one cluster of ≈ m zeros in [0,1], and a direct analysis gives the bound without induction (Sections 4, 5).

## 1. The canonical measure of a finite union of intervals

### 1.1 Construction

Let E = ∪_{i=1}^K [α_i,β_i] with α_1 < β_1 < α_2 < … < β_K, and e := |E|/2. Put

  Φ(z) = ∏_{i=1}^K (z−β_i)/(z−α_i),  G(z) = (1+Φ(z))/(1−Φ(z)).

**(G1)** *G is a rational function of degree K, real on ℝ∪{∞}, G(ℍ) ⊂ ℍ, and G(z) = z/e + c + O(1/z) at ∞ (c real).* Indeed, for z ∈ ℍ the number arg((z−β_i)/(z−α_i)) ∈ (0,π) is the angle under which [α_i,β_i] is seen from z; the sum over i is the angle under which E is seen, hence lies in (0,π), so Φ(z) ∈ ℍ; and w ↦ (1+w)/(1−w) maps ℍ onto ℍ. Moreover Φ(z) = 1 − 2e/z + O(z^{−2}). The degree of Φ is K because all α_i, β_i are different.

**(G2)** *For real t: |G(t)| ≤ 1 ⇔ t ∈ E.* For real t with t ≠ α_i, |1+Φ| ≤ |1−Φ| ⇔ Φ(t) ≤ 0 ⇔ t ∈ E∖{α_1,…,α_K} (exactly one factor of Φ is negative inside a component of E, none outside E); and G(α_i) = −1, because Φ(α_i) = ∞.

**(G3)** *G(z) = z/e + c − Σ_{l=1}^{K−1} μ_l/(z−w_l) with real w_1 < … < w_{K−1} and μ_l > 0. Hence G′ ≥ 1/e on ℝ∖{w_l}.* By (G1) and reflection G maps −ℍ into −ℍ, so all poles are real or ∞. Near a finite pole w of order s, G maps a small upper half disc into ℍ, which forces s = 1 and a negative residue. The pole at ∞ is simple by (G1), so there are K−1 finite poles.

**(G4)** *For real x the equation G(t) = x has exactly K solutions t_1(x) < … < t_K(x); they are real and simple. With θ_i(x) := t_i′(x)/e we have θ_i(x) > 0, Σ_iθ_i(x) = 1, and for every Borel set A ⊂ ℝ and Borel φ ≥ 0*

  ∫_{G^{−1}(A)∩ℝ} φ(t)dt = e∫_A Σ_i θ_i(x)φ(t_i(x))dx;  in particular |G^{−1}(A)∩ℝ| = e|A|.

On each of the K intervals (−∞,w_1), (w_1,w_2), …, (w_{K−1},∞) G increases from −∞ to +∞; this gives K real simple solutions, and there are no others because deg G = K. Write G = P_K/N, N = ∏(z−w_l) monic of degree K−1, P_K of degree K with leading coefficient 1/e. The t_i(x) are the zeros of P_K − xN, so Σt_i(x) = ex + const, i.e. Σ_iθ_i = 1; and t_i′ = 1/G′(t_i) > 0. The integral formula is the change of variables t = t_i(x) on each interval.

**Definition.** ω_E is the probability measure on E with

  (1.1) ∫φ dω_E = (1/π)∫_{−1}^{1} Σ_iθ_i(x)φ(t_i(x)) dx/√(1−x²) = (1/(πe))∫_E φ(t)dt/√(1−G(t)²).

(The total mass is 1 since Σθ_i = 1; the second form is (G4) and (G2).) As |G| = 1 and G′ > 0 at the end points of E, the density of ω_E is at most C_E·dist(t,{α_i,β_i})^{−1/2}. Therefore functions with finitely many logarithmic singularities are ω_E-integrable, and

  U_E(z) := ∫log|t−z| dω_E(t)

is finite and continuous on ℂ, harmonic on ℂ∖E, and U_E(z) = log|z| + o(1) at ∞. (Continuity: sup_z∫_{|t−z|<r}|log|t−z||dω_E → 0 as r → 0, because the density is in L^{3/2}.)

**The function Λ.** Let C be a standard Cauchy variable and for κ > 0

  Λ(κ) := 𝔼 log(1+κ|C|) = (2/π)∫_0^∞ log(1+κu)du/(1+u²).

Λ is increasing. Since 1/|C| and |C| have the same distribution, 𝔼log|C| = 0 and

  (1.2) Λ(κ) = log κ + Λ(1/κ);  (1.3) Λ(s) ≤ 2s·log(e/s) for 0 < s ≤ 1.

Proof of (1.3): for u ≤ 1/s use log(1+su) ≤ su and ∫_0^{1/s}su du/(1+u²) = (s/2)log(1+s^{−2}) ≤ s·log(1/s) + (s/2)log 2; for u ≥ 1/s use 1+su ≤ 2su and ∫_{1/s}^∞ log(2su)u^{−2}du = s(1+log 2). The sum times 2/π is ≤ s(0.64·log(1/s) + 1.30).

**Boole's identity.** *If z_1,…,z_r are distinct real numbers, ν_k > 0, ν = Σν_k, F(t) = Σν_k/(t−z_k), then |{t ∈ ℝ: |F(t)| > y}| = 2ν/y for all y > 0.* The equation F(t) = y has r real solutions s_k > z_k, one to the right of each pole before the next pole (F decreases there), and from y∏(t−z_k) − Σ_kν_k∏_{j≠k}(t−z_j) = 0 we read Σs_k = Σz_k + ν/y; {F > y} = ∪(z_k,s_k) has measure ν/y. The set {F < −y} is treated in the same way.

### 1.2 The key inequality for real poles

**Lemma 1.1.** Let E, e = |E|/2 be as above, z_1,…,z_r real and distinct, ν_k > 0, ν = Σν_k, F(t) = Σν_k/(t−z_k), y_0 > 0. Then

  ∫ log√(F(t)²+y_0²) dω_E(t) ≤ log(2y_0) + Λ(ν/(e y_0)) = log(4ν/|E|) + Λ(|E|y_0/(2ν)).

*Proof.* The two forms of the bound agree by (1.2).

*Step 1 (trace).* For z ∈ ℍ we have Im F(z) < 0. So Q(z) := log(F(z) − iy_0), with arg ∈ (−π,0), is holomorphic in ℍ. It extends continuously to ℝ∖{z_k}, |Q(z)| ≤ C + |log|z−z_k|| near z_k, and Q(z) = Q(∞) + O(1/|z|) at ∞ with Q(∞) = log(−iy_0) = log y_0 − iπ/2. For real t

  Re Q(t) = log√(F(t)²+y_0²),  Im Q(t) = −π/2 + arctan(F(t)/y_0).  (1.4)

For x ∈ ℍ all K solutions t_i(x) of G(t) = x lie in ℍ. Let 𝒬 be a primitive of Q in ℍ. Then V(x) := Σ_i𝒬(t_i(x)) (solutions counted with multiplicity) is holomorphic in ℍ, and so is

  𝒯(x) := V′(x)/e = Σ_i θ_i(x)Q(t_i(x)),  θ_i = t_i′/e (the last formula at non-critical values x of G).

Every real x_0 has a neighbourhood in which the t_i(x) are K different holomorphic branches, real on ℝ. So 𝒯 extends continuously to ℝ∖{G(z_k)}, with at most logarithmic singularities at the finite points among the G(z_k), and 𝒯 = Σθ_iQ(t_i) on ℝ. As |x| → ∞ in ℍ∪ℝ one solution satisfies t_K(x) = ex + O(1), t_K′(x) = e + O(|x|^{−2}); the others satisfy t_l(x) = w_l − μ_l/x + O(|x|^{−2}), t_l′(x) = O(|x|^{−2}), Q(t_l(x)) = O(log|x|). Hence 𝒯(x) = Q(∞) + O(log|x|/|x|).

*Step 2 (contour integral).* Let R(x) = (x²−1)^{−1/2} be the branch in ℍ with R(x) ~ 1/x at ∞. On ℝ (boundary values from ℍ): R(x) = sgn(x)/√(x²−1) for |x| > 1, R(x) = −i/√(1−x²) for |x| < 1. Integrate 𝒯R over the boundary of {x ∈ ℍ: |x| < X}, with small indentations at ±1 and at the points G(z_k); the singularities are at most of the type |x∓1|^{−1/2}|log|x∓1||, so the indentations contribute nothing in the limit. The half circle contributes iπQ(∞) + o(1) as X → ∞. So

  −i∫_{−1}^1 𝒯(x)dx/√(1−x²) + ∫_{1<|x|<X} sgn(x)𝒯(x)dx/√(x²−1) = −iπQ(∞) + o(1).

Multiply by i/π and take real parts. By (1.1) and (1.4) the first term becomes ∫Re Q dω_E, and

  ∫log√(F²+y_0²)dω_E = log y_0 + lim_{X→∞} (1/π)∫_{1<|x|<X} sgn(x)·Im 𝒯(x) dx/√(x²−1).

By (1.4) and Σθ_i = 1, Im 𝒯(x) = −π/2 + Σ_iθ_i(x)arctan(F(t_i(x))/y_0). The constant −π/2 disappears because sgn is odd. Together with (G4) and (G2) we get the exact formula

  (1.5) ∫log√(F²+y_0²)dω_E = log y_0 + (1/(πe))∫_{ℝ∖E} sgn(G(t))·arctan(F(t)/y_0)·dt/√(G(t)²−1).

(The integral converges absolutely: at ∞ the integrand is O(t^{−2}).)

*Step 3 (rearrangement).* In (1.5) replace the integrand by its modulus and use the Hardy–Littlewood inequality ∫fg ≤ ∫_0^∞f*g*ds for f = arctan(|F|/y_0) and g = (G²−1)^{−1/2}·1_{ℝ∖E}. By Boole's identity f*(s) = arctan(2ν/(y_0s)). By (G4), |{t: 1 < |G(t)| < 1+σ}| = 2eσ, so g*(s) = ((1+s/(2e))²−1)^{−1/2}. With s = 2e(x−1) and κ := ν/(ey_0):

  ∫log√(F²+y_0²)dω_E ≤ log y_0 + (2/π)∫_1^∞ arctan(κ/(x−1)) dx/√(x²−1).

Integrate by parts with arcosh′(x) = (x²−1)^{−1/2}; the boundary terms vanish (arcosh 1 = 0; arcosh(x)·κ/x → 0). The last term becomes

  (2/π)∫_1^∞ arcosh(x)·κdx/(κ²+(x−1)²) = 𝔼 arcosh(1+κ|C|) ≤ 𝔼 log(2+2κ|C|) = log 2 + Λ(κ),

because arcosh(1+u) = log(1+u+√(u²+2u)) ≤ log(2(1+u)). ∎

*Check of (1.5) in the simplest case.* E = [−e,e], F = ν/t: G = t/e, and both sides have the κ-derivative (1+κ²)^{−1/2} (κ = ν/(ey_0)).

### 1.3 The key inequality for arbitrary poles

**Proposition 1.2.** Let E be as above, z_1,…,z_r ∈ ℂ arbitrary, ν_k > 0, Σν_k ≤ ν, F(t) = Σν_k/(t−z_k) (r = 0, F ≡ 0 is allowed), y_0 > 0. Then

  (1.6) ∫log max(|F|,y_0) dω_E ≤ log(4ν/|E|) + Λ(|E|y_0/(2ν)).

In particular

  (1.7) U_E(z) = ∫log|t−z|dω_E(t) ≥ log(|E|/4) for every z ∈ ℂ.

*Proof.* By (1.2) the right side of (1.6) is log(2y_0) + Λ(2ν/(|E|y_0)), which increases with ν and is ≥ log y_0. So r = 0 is trivial and we may assume Σν_k = ν. If all z_k are real, (1.6) follows from Lemma 1.1 (equal z_k are put together) since max(|F|,y_0) ≤ √(F²+y_0²). It remains to show: *the left side does not decrease (up to an arbitrarily small error) if one pole z_1 ∈ ℂ∖E is replaced by a suitable point of E;* doing this for one pole after the other we arrive at real poles.

Fix z_2,…,z_r, let A(t) = Σ_{k≥2}ν_k/(t−z_k) and Ψ(z) := ∫log max(|A(t)+ν_1/(t−z)|,y_0)dω_E(t). For every t ∈ E which is not a pole of A, the function z ↦ A(t)+ν_1/(t−z) is holomorphic in Ω := (ℂ∪{∞})∖E; so log max(|·|,y_0) of it is continuous and subharmonic in Ω. On compact subsets of Ω it lies between log y_0 and log(|A(t)|+C+y_0), which is ω_E-integrable. So Ψ is continuous and subharmonic in the domain Ω. By the maximum principle Ψ(z) ≤ sup_{ζ∈E} limsup_{Ω∋z′→ζ}Ψ(z′) for z ∈ Ω. For ζ ∈ E write

  Ψ(z′) = ∫log max(|A(t)(t−z′)+ν_1|, y_0|t−z′|)dω_E(t) − U_E(z′).

U_E is continuous. In the first integral the integrand is, for |z′−ζ| ≤ 1, at most log(C|A(t)|+C) (integrable), and for each t which is not a pole of A it is continuous in z′ (for t = z′ the maximum is ν_1 > 0; the maximum is never 0). By Fatou's lemma limsup_{z′→ζ}Ψ(z′) ≤ Ψ(ζ). Hence Ψ(z) ≤ sup_EΨ, as claimed.

For (1.7) take r = 1, ν_1 = 1: −U_E(z) ≤ ∫log max(1/|t−z|,y_0)dω_E ≤ log(4/|E|) + Λ(|E|y_0/2), and let y_0 → 0, using (1.3). ∎

## 2. Growth and local factorisation

Throughout this section p is a centred sum of exact order m+1, m ≥ 1, with span S, M := sup_{[0,1]}|p|, and **T := m + S**.

**Lemma 2.1 (growth).** For real x, y: log|p(x+iy)| ≤ log M + (S/2)|y| + m·(log 632 + log(1+|x|) + Λ(|y|)), where Λ(0) := 0.

*Proof.* For real s, (N) with J = [−|s|,1+|s|] ⊃ [0,1], |J| ≤ 2(1+|s|), gives |p(s)| ≤ (632(1+|s|))^m M. Let y > 0. In ℍ the function f(z) = p(z)e^{iSz/2} is bounded: |f(z)| ≤ Σ|c_j|e^{−(λ_j+S/2)Im z} ≤ Σ|c_j|, and it is continuous on the closure. So log|f(x+iy)| ≤ 𝔼 log|p(x+yC)| (Poisson integral of the boundary values; C standard Cauchy), and 1+|x+yC| ≤ (1+|x|)(1+y|C|). Since log|p(x+iy)| = log|f(x+iy)| + Sy/2, the claim follows. For y < 0 use p(z)e^{−iSz/2} in −ℍ. ∎

For x ∈ [0,1], y = ±1 the factor of m is ≤ 6.45 + 0.70 + Λ(1) ≤ 8.1, because Λ(1) = (2/π)∫_0^∞log(1+u)du/(1+u²) = (2/π)((π/4)log 2 + 0.91597) < 0.94 (0.91597 is Catalan's constant; any absolute bound for Λ(1) would do).

**Lemma 2.2 (two elementary averages).** For every z ∈ ℂ

 (i) 9∫_0^{1/3}∫_{2/3}^1 |log|(t_2−z)/(t_1−z)|| dt_2dt_1 ≤ 15;  (ii) ∫_0^1 |log|(t±i−z)/(t−z)|| dt ≤ 8.

*Proof.* If |z−1/2| ≥ 3, then |t_1−z|, |t−z| ≥ 2.5 and the numerator differs from the denominator by at most 1, so the logarithms are ≤ |log(1−1/2.5)| < 1. If |z−1/2| < 3, then |t−z| < 4 and |t±i−z| < 5 for t ∈ [0,1], so |log|t−z|| ≤ log 4 + log⁺(1/|t−z|), |log|t±i−z|| ≤ log 5 + log⁺(1/|t±i−z|), and ∫_ℝ log⁺(1/|t−z′|)dt ≤ ∫_{−1}^1log(1/|s|)ds = 2 for every z′ ∈ ℂ. So (i) is ≤ 2(log 4+6) < 15 and (ii) is ≤ (log 5+2)+(log 4+2) < 8. ∎

**Proposition 2.3 (local factorisation).** There is an absolute constant C_1 (C_1 = 400 is admissible) with the following property. Let 0 < ρ ≤ 1, let 𝒩_ρ be the family of the zeros z_k of p with −ρ < Re z_k < 1+ρ, and

  g_ρ(z) := p′(z)/p(z) − Σ_{k∈𝒩_ρ} 1/(z−z_k).

Then g_ρ is holomorphic in the strip −ρ < Re z < 1+ρ, |𝒩_ρ| ≤ m + S(1+2ρ)/(2π) ≤ T, and

  |g_ρ(z)| ≤ C_1T/ρ² for z ∈ Q_ρ := {−ρ/2 ≤ Re z ≤ 1+ρ/2, |Im z| ≤ 1}.

*Proof.* The bound for |𝒩_ρ| is (Z) (note (1+2ρ)/(2π) ≤ 3/(2π) < 1). Put 𝒩 = 𝒩_ρ, g = g_ρ.

(a) *Oscillation of g.* p has order ≤ 1, so by Hadamard's factorisation p′/p(z) = const + Σ_k(1/(z−z_k)+1/z_k) with Σ|z_k|^{−2} < ∞ (with the usual change if some z_k = 0). Hence for z, z_0 ∈ Q_ρ

  g(z) − g(z_0) = Σ_{k∉𝒩} (z_0−z)/((z−z_k)(z_0−z_k)).

|z−z_0| ≤ √(4+4) < 3. If Re z_k ∈ [1+ρ+l, 2+ρ+l) or Re z_k ∈ (−1−ρ−l, −ρ−l], l = 0,1,2,…, then |z−z_k|, |z_0−z_k| ≥ ρ/2+l ≥ (ρ/2)(1+l). By (Z) each of these half open strips of width 1 contains at most m + S/(2π) ≤ T zeros. So |g(z)−g(z_0)| ≤ 2·Σ_l 3T·4/(ρ²(1+l)²) = 4π²T/ρ² ≤ 40T/ρ².

(b) *Good points.* Let E_0 = {t ∈ [0,1]: |p(t)| ≤ 3160^{−m}M}. If |E_0| > 0, then (N) gives M ≤ (316/|E_0|)^m·3160^{−m}M; so |E_0| ≤ 1/10. In the strip we write p(z) = ∏_{k∈𝒩}(z−z_k)·e^{h(z)} with h holomorphic, h′ = g.

(c) *Re g at one point.* Choose (t_1,t_2) at random, uniformly in [0,1/3]×[2/3,1]. The probability that t_1 ∈ E_0 or t_2 ∈ E_0 is ≤ 6|E_0| ≤ 0.6. By Lemma 2.2(i) the expectation of Σ_{k∈𝒩}|log|(t_2−z_k)/(t_1−z_k)|| is ≤ 15T, so the sum exceeds 60T with probability ≤ 1/4. Hence there is a pair with t_1,t_2 ∉ E_0 and sum ≤ 60T. For it

  |∫_{t_1}^{t_2}Re g dt| = |log|p(t_2)/p(t_1)| − Σ_{k∈𝒩}log|(t_2−z_k)/(t_1−z_k)|| ≤ m·log 3160 + 60T ≤ 69T,

and since t_2−t_1 ≥ 1/3 there is t_0 ∈ [0,1] with |Re g(t_0)| ≤ 207T.

(d) *Im g at two points.* By Lemma 2.2(ii) and |E_0| ≤ 1/10 there is t ∈ [0,1]∖E_0 with Σ_{k∈𝒩}|log|(t+i−z_k)/(t−z_k)|| ≤ 16T. By Lemma 2.1

  −∫_0^1 Im g(t+is)ds = Re h(t+i) − Re h(t) = log|p(t+i)/p(t)| − Σ_{k∈𝒩}log|(t+i−z_k)/(t−z_k)| ≤ S/2 + 8.1m + m·log 3160 + 16T ≤ 33T.

(t+i is not a zero of p, since otherwise the sum would be infinite.) So Im g ≥ −33T at some point of Q_ρ. With t−i in place of t+i we get +∫_0^1Im g(t−is)ds ≤ 33T, so Im g ≤ 33T at some point of Q_ρ.

(e) By (a), (c), (d): |Re g| ≤ (207+40/ρ²)T, |Im g| ≤ (33+40/ρ²)T on Q_ρ; so |g| ≤ 400T/ρ². ∎

## 3. The long case S ≥ 3m: removal of one frequency

**Lemma 3.1.** Let δ_1 := 10^{−14}. Let E ∈ 𝓔, |E| = δ ≤ δ_1, and let p be a centred sum of exact order m+1, m ≥ 1, with span S ≥ 3m. Then there is a sum q of exact order m with

  𝒟_E(p) ≥ 𝒟_E(q) − log(4/δ).

If S ≥ 100m, then even 𝒟_E(p) ≥ 𝒟_E(q) − log(1.4/δ).

*Proof.* Let q_± := p′ ∓ i(S/2)p. The coefficient of e^{iλ_jt} in q_+ is i(λ_j−S/2)c_j, which vanishes only for λ_j = λ_m = S/2; in q_− it is i(λ_j+S/2)c_j, which vanishes only for λ_j = λ_0. So q_± have exact order m. Since q_− − q_+ = iSp, one of them, called q, satisfies

  sup_{[0,1]}|q| ≥ (S/2)·sup_{[0,1]}|p|.  (3.1)

Apply Proposition 2.3 with ρ = 1/200. Here T = m+S ≤ (4/3)S, so |g_ρ| ≤ 400·(4/3)·40000·S ≤ 2.14·10⁷S on [0,1]. With F(t) := Σ_{k∈𝒩_ρ}1/(t−z_k) and A := 2.2·10⁷S we get on [0,1], outside the finitely many zeros of p,

  |q/p| = |F + g_ρ ∓ iS/2| ≤ |F| + A ≤ (1+1/200)·max(|F|, y_0), y_0 := 200A = 4.4·10⁹S.

The number of terms of F is at most ν := m + 1.01·S/(2π). Proposition 1.2 (all masses equal to 1) gives

  ∫log|q/p|dω_E ≤ log(1+1/200) + log(4ν/δ) + Λ(δy_0/(2ν)).  (3.2)

Since ν ≥ 0.16S, we have δy_0/(2ν) ≤ 1.4·10^{10}δ ≤ 1.4·10^{−4}, and by (1.3) Λ(1.4·10^{−4}) ≤ 2.8·10^{−4}(1+8.9) ≤ 0.003. Hence

  ∫log|q/p|dω_E ≤ log(4ν/δ) + log 1.0101.  (3.3)

(log|p| and log|q| are ω_E-integrable.) From (3.1) and (3.3)

  𝒟_E(p) = ∫log|q|dω_E − ∫log|q/p|dω_E − log sup|p| ≥ 𝒟_E(q) + log(S/2) − log(4ν/δ) − log 1.0101
   = 𝒟_E(q) − log( (4/δ)·(2ν/S)·1.0101 ).

Finally 2ν/S = 2m/S + 1.01/π. For S ≥ 3m this is ≤ 0.6667 + 0.3215 = 0.9882, and 0.9882·1.0101 < 0.9982 < 1. For S ≥ 100m it is ≤ 0.02 + 0.3215 = 0.3415, and 4·0.3415·1.0101 < 1.4. ∎

*Remark.* It is essential that one and the same measure ω_E is used for p and q: no part of E is lost in the removal, and there is no factor depending on m.

## 4. One cluster of zeros

**Lemma 4.1.** There are absolute constants C_2, L_* ≥ 64 such that the following holds. Let L ≥ L_*, ρ := e^{−L}, 0 < ε ≤ 1/(2L). Let p be a centred sum of exact order m+1, m ≥ 1, with span S ≤ 3m, let a ∈ [0,1], and suppose that the number N_1 of zeros of p in D(a,ρ) satisfies N_1 ≥ (1−ε)m. Let P_1 be the monic polynomial with these zeros. Then

  log sup_{[0,1]}|p| ≤ log|(p/P_1)(a)| + m·ψ(L,ε),  ψ(L,ε) := C_2(εL + L^{−1/2}log L).

*Proof.* All conditions "L large" below are conditions on absolute constants. Put

  r = L^{−2}, r_1 = r² = L^{−4}, r_2 = r_1² = L^{−8}, R = r_1/2, k_3 = ⌊L^{−1/2}m⌋.

For L large: ρ ≤ r_2, r_1 ≤ 1/4, r_2+R+ρ ≤ r_1, 2ρ ≤ L^{−1/2}. We translate the variable by a: from now on a = 0 and [0,1] is replaced by [−a,1−a] ⊂ [−1,1]. So it suffices to bound |p(s)| for real |s| ≤ 1. Let f := p/P_1; f(0) ≠ 0.

*(1) Upper bound for p near 0.* By Proposition 2.3 with "ρ = 1" we have p′/p = Σ_{k∈𝒩_1}1/(z−z_k) + g_1, |𝒩_1| ≤ m+3S/(2π) ≤ 2.5m and |g_1| ≤ C_1(m+S) ≤ 4C_1m on D(0,1/2). Let P_2 be the monic polynomial of the k_2 zeros with ρ ≤ |z_k| < r. In D(0,r) p = P_1P_2e^{h_1} with h_1 holomorphic, h_1′ = g_1 + Σ_{k∈𝒩_1,|z_k|≥r}1/(z−z_k); so |h_1′| ≤ 4C_1m + 2.5m·(2/r) ≤ (4C_1+5)m/r for |z| ≤ r/2. By (Z), N_1+k_2 ≤ m+3m·2r/(2π) ≤ (1+r)m, hence k_2 ≤ (ε+r)m. For |z| ≤ r_1 (≤ r/2) we obtain, since |z−z_k| ≤ |z_k|(1+r_1/ρ) ≤ |z_k|·2r_1/ρ ≤ |z_k|/ρ for the zeros of P_2,

  |f(z)/f(0)| = |P_2(z)/P_2(0)|·e^{Re(h_1(z)−h_1(0))} ≤ ρ^{−k_2}e^{(4C_1+5)mr} ≤ e^{ψ_1m},  ψ_1 := εL + L^{−1} + (4C_1+5)L^{−2},

  (4.1) |p(z)| ≤ |f(0)|·(|z|+ρ)^{N_1}·e^{ψ_1m} for |z| ≤ r_1.

For L large ψ_1 ≤ 1.

*(2) Splitting.* Let N := N_1−k_3. Then 0 < N ≤ m. Indeed N ≥ (1−ε−L^{−1/2})m > 0. If ρm < 1, then N_1 ≤ m+3ρm/π < m+1, so N ≤ N_1 ≤ m. If ρm ≥ 1, then N ≤ m+ρm−(L^{−1/2}m−1) ≤ m, because (L^{−1/2}−ρ)m ≥ ρm ≥ 1. Also N_1 ≤ 2m.

Choose N of the m+1 frequencies of p, λ^1,…,λ^N, and call the set of them Λ′. Let p_1 be the element of span{e^{iλz}: λ ∈ Λ′} with p_1^{(l)}(0) = p^{(l)}(0) for 0 ≤ l < N (it exists and is unique, Vandermonde), and p_0 := p − p_1. Then p_0 vanishes at 0 to order ≥ N.

*(3) p_1 is negligible.* By Newton's interpolation formula at the nodes λ^1,…,λ^N, for λ ∈ Λ′ and real z,

  e^{iλz} = Σ_{j=1}^N Δ_j(z)·∏_{i<j}(λ−λ^i) =: Σ_{l=0}^{N−1}λ^lB_l(z),

where Δ_j(z) is the divided difference of μ ↦ e^{iμz} at λ^1,…,λ^j; |Δ_j(z)| ≤ |z|^{j−1}/(j−1)! (Hermite–Genocchi). Since |λ^i| ≤ S/2, the coefficient of λ^l in ∏_{i<j}(λ−λ^i) is at most C(j−1,l)(S/2)^{j−1−l} in modulus; therefore

  |B_l(z)| ≤ Σ_{j−1≥l} (|z|^{j−1}/(j−1)!)·C(j−1,l)·(S/2)^{j−1−l} ≤ (|z|^l/l!)·e^{S|z|/2}.

If p_1 = Σ_{λ∈Λ′}b_λe^{iλz}, then p_1(z) = Σ_lB_l(z)Σ_λb_λλ^l = Σ_l(−i)^lp_1^{(l)}(0)B_l(z). By Cauchy's estimate on |z| = ρ and (4.1), |p_1^{(l)}(0)| = |p^{(l)}(0)| ≤ l!·ρ^{−l}(2ρ)^{N_1}e^{ψ_1m}|f(0)|. So for real |z| ≤ 1

  |p_1(z)| ≤ |f(0)|·e^{(ψ_1+3/2)m}·2^{2m}·Σ_{l<N}ρ^{N_1−l} ≤ |f(0)|·e^{4m}·2ρ^{k_3+1}.

As k_3+1 ≥ max(1,L^{−1/2}m), ρ^{k_3+1} ≤ exp(−max(L,L^{1/2}m)); and 4m ≤ ½L^{1/2}m because L ≥ 64. Hence

  (4.2) |p_1(z)| ≤ 2e^{−L/2}|f(0)| for real |z| ≤ 1.

*(4) Bound for p_0.* Let k := m−N ≤ m−N_1+k_3 ≤ (ε+L^{−1/2})m and

  q := (D−iλ^1)⋯(D−iλ^N)p_0 = (D−iλ^1)⋯(D−iλ^N)p.

(The operator kills p_1.) q is a sum over the m+1−N = k+1 frequencies outside Λ′. Put u_0 = p_0, u_j = (D−iλ^j)u_{j−1}. Then u_j vanishes at 0 to order ≥ N−j, so for j ≤ N we have u_{j−1}(s) = ∫_0^s e^{iλ^j(s−t)}u_j(t)dt. Iterating this N times and using |e^{iλ(s−t)}| = 1 we get

  (4.3) |p_0(s)| ≤ (|s|^N/N!)·sup_{[−1,1]}|q| for real |s| ≤ 1.

To estimate q let first t ∈ J := [−r_2,r_2]. Write ∏(X−iλ^j) = Σ_lA_lX^l, |A_l| ≤ C(N,l)(S/2)^{N−l}. By Cauchy's estimate on |z−t| = R and (4.1) (note |z| ≤ r_2+R ≤ r_1), |p^{(l)}(t)| ≤ l!·R^{−l}(r_2+R+ρ)^{N_1}e^{ψ_1m}|f(0)|. Since r_2+R+ρ ≤ 1 and N_1 ≥ N,

  |q(t)| ≤ Σ_l C(N,l)(S/2)^{N−l}l!R^{−l}·(r_2+R+ρ)^N·e^{ψ_1m}|f(0)|
   = N!·Σ_l ((SR/2)^{N−l}/(N−l)!)·((r_2+R+ρ)/R)^N·e^{ψ_1m}|f(0)| ≤ N!·e^{3mR/2}·(1+4r_1)^N·e^{ψ_1m}|f(0)| ≤ N!·e^{(ψ_1+5r_1)m}|f(0)|,

because (r_2+ρ)/R ≤ 2r_2/R = 4r_1. By (N) for the (k+1)-term sum q on [−1,1] ⊃ J, |J| = 2r_2,

  sup_{[−1,1]}|q| ≤ (316/r_2)^k sup_J|q|.

With (4.3): |p_0(s)| ≤ |f(0)|·exp(m[(ε+L^{−1/2})(6+8log L) + ψ_1 + 5r_1]) for |s| ≤ 1.

*(5) Conclusion.* Denote the square bracket by ψ_2. By (4.2) and m ≥ 1, |p(s)| ≤ |f(0)|(e^{ψ_2m}+2e^{−L/2}) ≤ |f(0)|e^{(ψ_2+2e^{−L/2})m} for real |s| ≤ 1, and ψ_2+2e^{−L/2} ≤ C_2(εL+L^{−1/2}log L) with an absolute constant C_2. ∎

*Remark.* The lemma holds for all m ≥ 1 with the same function ψ; for small m one has k_3 = 0, and if in addition N_1 = m then k = 0 and q is a single exponential.

## 5. The case S ≤ 3m

**Proposition 5.1.** For every η ∈ (0,1) there is δ_2 = δ_2(η) > 0 such that for all E ∈ 𝓔 with |E| = δ ≤ δ_2, all m ≥ 1 and all centred sums p of exact order m+1 with span S ≤ 3m:  𝒟_E(p) ≥ −m·log((4+η)/δ).

*Proof.* Put ℓ := log(4/δ). "ℓ large" means ℓ ≥ an absolute constant, unless η is mentioned. C denotes absolute constants. Let sup_{[0,1]}|p| = 1.

**5.1 Set-up.** By (1.7), U_E ≥ −ℓ on ℂ. U_E is continuous, harmonic off E and tends to +∞ at ∞, so its minimum over ℂ is attained at a point of E (minimum principle). Fix such a point a ∈ E and put

  v := −U_E(a) = −min_ℂU_E, x := ℓ − v.

Since |t−a| ≤ 1 on E we have v ≥ 0; so 0 ≤ v ≤ ℓ and 0 ≤ x ≤ ℓ. Parameters:

  ρ = ℓ^{−2}, ε = ℓ^{−1/2}, θ = 1/ℓ, K = ℓ/2, ρ_1 = ℓ^{−4}.

Let 𝒩 := 𝒩_{1/50} be the set of zeros with −1/50 < Re z_k < 1+1/50, N_0 := |𝒩|. By (Z), N_0 ≤ m+3m·1.04/(2π) ≤ 1.5m. In this strip p(z) = ∏_{k∈𝒩}(z−z_k)·e^{h(z)}, and by Proposition 2.3 (T ≤ 4m) |h′| ≤ C_4m on [0,1] with C_4 = 10⁴C_1. Let 𝒞 := {k: |z_k−a| < ρ} ⊂ 𝒩, N_1 := |𝒞|, P_1 := ∏_{k∈𝒞}(z−z_k),

  b := N_1/m, b′ := (N_0−N_1)/m; b+b′ ≤ 1.5; b ≤ 1+ρ

(the last inequality by (Z) for a strip of width 2ρ: N_1 ≤ m+3m·2ρ/(2π)). Let H(t) := (1/m)log|(p/P_1)(t)|; H(a) is finite. For t ∈ [0,1]

  H(t)−H(a) = (1/m)Σ_{k∈𝒩∖𝒞}log|(t−z_k)/(a−z_k)| + (1/m)Re(h(t)−h(a)).

Integrating log|p| = Σ_{k∈𝒞}log|t−z_k| + mH(t) and using U_E(z_k) ≥ −v we get

  (5.1) (1/m)∫log|p|dω_E ≥ −bv + H(a) − (1/m)Σ_{k∈𝒩∖𝒞}T(z_k) − C_4∫|t−a|dω_E(t),

  T(ζ) := ∫log⁺(|a−ζ|/|t−ζ|)dω_E(t).

**5.2 Estimates for T and for ∫|t−a|dω_E.** *For all ζ ∈ ℂ with |ζ−a| ≥ ρ and ℓ large*

  (5.2) T(ζ) ≤ (x+ε_2)(1+ε_3) + 2ℓ^{−2}, (5.3) ∫|t−a|dω_E ≤ ℓ^{−4} + 2(x+ε_2)/ℓ, (5.4) T(ζ) ≤ ℓ−x+log 4,

*where ε_2 := 1/ℓ + Λ(2ℓ⁴e^{−ℓ/2}) + 4ℓ^{−3} and ε_3 := 2log(4ℓ)/ℓ; both tend to 0 as ℓ → ∞.*

Proof of (5.4). Let d = |a−ζ|, s = |t−ζ|, t ∈ E. If d ≤ 3, then s ≤ 4 and log⁺(d/s) ≤ log(4/s), so T(ζ) ≤ log 4 − U_E(ζ) ≤ log 4+v. If d > 3, then s ≥ d−1 ≥ 2d/3 and T(ζ) ≤ log(3/2) ≤ log 4+v.

Proof of (5.2), (5.3). Apply Proposition 1.2 to F(t) = 1/(t−a)+θ/(t−ζ) (total mass 1+θ) with y_0 := e^K/ρ_1 = ℓ⁴e^{ℓ/2}. Here |E|y_0/(2(1+θ)) ≤ δy_0/2 = 2ℓ⁴e^{−ℓ/2}. So

  ∫log max(|F|,y_0)dω_E ≤ ℓ + log(1+θ) + Λ(2ℓ⁴e^{−ℓ/2}).

Add ∫log|t−a|dω_E = −v. With Π(t) := |t−a|·max(|F(t)|,y_0) = max(|1+θ(t−a)/(t−ζ)|, y_0|t−a|):

  (5.5) ∫log Π dω_E ≤ x + 1/ℓ + Λ(2ℓ⁴e^{−ℓ/2}).

Let E_1 = {t ∈ E: |t−a| ≤ ρ_1}, E_2 = E∖E_1. On E_1 we have |t−ζ| ≥ ρ−ρ_1 ≥ ρ/2, so Π ≥ 1−2θρ_1/ρ = 1−2ℓ^{−3} and log Π ≥ −4ℓ^{−3}. On E_2 we have Π ≥ y_0ρ_1 = e^K, i.e. log Π ≥ K > 0. Hence by (5.5)

  (5.6) ∫_{E_2}log Π dω_E ≤ x+ε_2, ω_E(E_2) ≤ (x+ε_2)/K = 2(x+ε_2)/ℓ.

(5.3) follows, because |t−a| ≤ ρ_1 on E_1 and ≤ 1 on E_2. For (5.2) let again d = |a−ζ| ≥ ρ, s = |t−ζ|. On E_1: s ≥ d−ρ_1, so log⁺(d/s) ≤ −log(1−ρ_1/d) ≤ 2ρ_1/ρ = 2ℓ^{−2}. On E_2 we claim

  log⁺(d/s) ≤ log Π + log(4/θ).

If s ≥ θd/4 this is clear, since log Π ≥ 0. If s < θd/4, then |t−a| ≥ d−s ≥ 3d/4 and θd/s > 4, so Π ≥ θ|t−a|/s − 1 ≥ (3/4)(θd/s) − (1/4)(θd/s) = θd/(2s), and log(d/s) ≤ log Π + log(2/θ). Integrating over E_2 and using (5.6) we get T(ζ) ≤ 2ℓ^{−2} + (x+ε_2) + log(4ℓ)·2(x+ε_2)/ℓ, which is (5.2).

**5.3 Case A: N_1 ≥ (1−ε)m.** Apply Lemma 4.1 with L = log(1/ρ) = 2log ℓ and ε = ℓ^{−1/2}. Its hypotheses L ≥ L_*, ε ≤ 1/(2L) hold for ℓ large. Since sup_{[0,1]}|p| = 1,

  H(a) ≥ −ψ_ℓ, ψ_ℓ := ψ(2log ℓ, ℓ^{−1/2}) = C_2(2ℓ^{−1/2}log ℓ + (2log ℓ)^{−1/2}log(2log ℓ)) → 0 (ℓ → ∞).

Insert this, v = ℓ−x, (5.2) and (5.3) in (5.1):

  (1/m)∫log|p|dω_E ≥ −bℓ + x·[b − b′(1+ε_3) − 2C_4/ℓ] − ψ_ℓ − b′(ε_2(1+ε_3)+2ℓ^{−2}) − C_4(ℓ^{−4}+2ε_2/ℓ).

For ℓ ≥ 400: b ≥ 1−ε ≥ 0.95, b′ ≤ 1.5−b ≤ 0.55. So for ℓ large the square bracket is positive, and since x ≥ 0 this term may be dropped. As bℓ ≤ (1+ρ)ℓ = ℓ+1/ℓ, we obtain

  (1/m)∫log|p|dω_E ≥ −ℓ − ε_4(ℓ), ε_4(ℓ) := 1/ℓ + ψ_ℓ + ε_2(1+ε_3) + 2ℓ^{−2} + C_4(ℓ^{−4}+2ε_2/ℓ) → 0.

The function ε_4 does not depend on m, p, E. If ℓ ≥ ℓ_A(η), then ε_4(ℓ) ≤ log(1+η/4), and the right side is ≥ −log(4/δ) − log(1+η/4) = −log((4+η)/δ).

**5.4 Case B: N_1 < (1−ε)m.** Now b < 1−ε. First a crude bound for H(a). Let x* ∈ [0,1] with |p(x*)| = 1. Subtracting the formulas for (1/m)log|p| at x* and for H at a we get

  H(a) = (1/m)Σ_{k∈𝒩∖𝒞}log(|a−z_k|/|x*−z_k|) − (1/m)Σ_{k∈𝒞}log|x*−z_k| + (1/m)Re(h(a)−h(x*)).

For k ∈ 𝒩∖𝒞: |x*−z_k| ≤ |a−z_k|+1 and |a−z_k| ≥ ρ, so the quotient is ≥ ρ/(1+ρ) ≥ ρ/2. For k ∈ 𝒞: |x*−z_k| ≤ 1+ρ ≤ 2. So

  H(a) ≥ −1.5·log(2/ρ) − 1.5·log 2 − C_4 ≥ −3log ℓ − C.

Next let T* := max_{k∈𝒩∖𝒞}T(z_k) (0 if 𝒩 = 𝒞), and consider Y := b(ℓ−x)+b′T*.

*If x ≤ ℓ/2*, then by (5.2) Y ≤ b(ℓ−x)+b′x + b′(ε_2(1+ε_3)+ε_3x+2ℓ^{−2}). The function b(ℓ−x)+b′x is affine in x, so on [0,ℓ/2] it is at most max(bℓ, (b+b′)ℓ/2) ≤ max((1−ε)ℓ, 0.75ℓ) = (1−ε)ℓ (ε ≤ 1/4). The other terms are ≤ C+1.5·log(4ℓ), since ε_3x ≤ log(4ℓ).

*If x > ℓ/2*, then by (5.4) Y ≤ (b+b′)(ℓ−x)+b′log 4 ≤ 0.75ℓ+C ≤ (1−ε)ℓ+C.

So in both cases Y ≤ ℓ−ℓ^{1/2}+C·log ℓ+C, and (5.1), with ∫|t−a|dω_E ≤ 1, gives

  (1/m)∫log|p|dω_E ≥ −Y + H(a) − C_4 ≥ −ℓ + ℓ^{1/2} − C·log ℓ − C ≥ −ℓ = −log(4/δ)

for ℓ large. This is better than required. So Proposition 5.1 holds with δ_2(η) = 4e^{−ℓ_2(η)}, where ℓ_2(η) is the maximum of ℓ_A(η) and finitely many absolute constants. ∎

*Where S ≤ 3m was used.* (i) N_0 ≤ 1.5m, i.e. the zeros near [0,1] cannot form two clusters with ≈ m zeros each; this is what makes the square bracket in Case A positive and gives 0.75ℓ in Case B. (ii) e^{S/2} ≤ e^{3m/2} in Lemma 4.1. (iii) |h′| ≤ C_4m.

## 6. Proof of Theorems C, A and A′

**Theorem C** with δ_0(η) := min(δ_1, δ_2(η)). Fix E ∈ 𝓔 with |E| = δ ≤ δ_0(η). Induction on m. For m = 0, |p| is constant on ℝ and 𝒟_E(p) = 0. Let m ≥ 1 and suppose the assertion is true for m−1. 𝒟_E(p) does not change if p is centred. If S ≤ 3m, use Proposition 5.1. If S > 3m, Lemma 3.1 gives a sum q of exact order m with

  𝒟_E(p) ≥ 𝒟_E(q) − log(4/δ) ≥ −(m−1)log((4+η)/δ) − log(4/δ) ≥ −m·log((4+η)/δ). ∎

(The induction loses nothing because δ_0 and E are the same in all steps, and Lemma 3.1 and Proposition 5.1 hold for all m with the same δ_0.)

**Theorem A.** Let 0 < η < 1 (for η ≥ 1 use δ_0(1/2)), I = [0,1] (Section 0), p an n-term sum, E ⊂ [0,1] measurable, 0 < δ := |E| ≤ δ_0(η). Let m′+1 be the number of the non-zero coefficients of p; m′ ≤ n−1. If p ≡ 0, there is nothing to prove. Let 𝓜 := sup_E|p|. Then 𝓜 > 0, because the zeros of p are isolated. If m′ = 0, then |p| is constant and the claim is trivial ((4+η)/δ > 1). If |p| is constant on [0,1], it is trivial as well. Otherwise the function 𝓜²−|p(t)|² = 𝓜²−p(t)·conj p(t) is real analytic on ℝ and not ≡ 0. So E⁺ := {t ∈ [0,1]: |p(t)| ≤ 𝓜} is a union of finitely many closed intervals and points; E ⊂ E⁺, so |E⁺| ≥ δ. Cutting E⁺ at a suitable point and omitting isolated points we find E′ ∈ 𝓔, E′ ⊂ E⁺, |E′| = δ. By Theorem C

  log 𝓜 ≥ ∫log|p|dω_{E′} ≥ log sup_I|p| − m′log((4+η)/δ) ≥ log sup_I|p| − (n−1)log((4+η)/δ). ∎

**Theorem A′** (for p ≢ 0; for p ≡ 0 the set in the statement is I and the inequality is false for trivial reasons). *A ⇒ A′.* Let η > 0, δ_0 = δ_0(η) from Theorem A and let L_0 satisfy (4+η)e^{−L_0} < δ_0. Let L ≥ L_0, E = {t ∈ I: |p(t)| ≤ e^{−L(n−1)}sup_I|p|} and suppose |E| > (4+η)e^{−L}|I|. Choose δ′ with (4+η)e^{−L} < δ′ ≤ δ_0, δ′|I| ≤ |E|, and a measurable E′ ⊂ E with |E′| = δ′|I|. Theorem A gives sup_I|p| ≤ ((4+η)/δ′)^{n−1}e^{−L(n−1)}sup_I|p| < sup_I|p|, a contradiction. *A′ ⇒ A* (for completeness, with 2η in place of η): given E with |E| = δ|I|, let e^{−L} := δ/(4+2η); if δ is small, L ≥ L_0(η), and |{|p| ≤ e^{−L(n−1)}sup_I|p|}| ≤ (4+η)e^{−L}|I| < |E|, so sup_E|p| > e^{−L(n−1)}sup_I|p|. ∎

## 7. Proof of Theorem B

Fix n ≥ 2, m = n−1. By scaling I = [0,1].

**7.1 Lower bound.** Let 0 < δ < 1, E = [0,δ], P(t) = T_m(2t/δ−1) = Σ_{j=0}^m b_jt^j. Then sup_E|P| = 1, P(1) = T_m(2/δ−1). The functions p_τ(t) = Σ_j b_j((e^{iτt}−1)/(iτ))^j are sums with frequencies in {0,τ,…,mτ}, and p_τ → P uniformly on [0,1] as τ → 0. So G_n(δ) ≥ T_m(2/δ−1). With X = 2/δ−1, X+√(X²−1) = (1+√(1−δ))²/δ and T_m(X) ≥ ½(X+√(X²−1))^m; hence liminf_{δ→0}δ^mG_n(δ) ≥ ½·4^m = 2^{2m−1} = 2^{2n−3}.

**7.2 Pólya's inequality.** *If P is a monic polynomial of degree m (complex coefficients), s > 0, then |{t ∈ ℝ: |P(t)| ≤ s}| ≤ 4(s/2)^{1/m}.* Let E be this (compact) set, |E| > 0, b = max E and X > 0 so large that E ⊂ [b−X,b]. By (R) (for complex polynomials apply it to Re(e^{iϑ}P) with a suitable ϑ) and T_m(y) ≤ ½((2y)^m+1) for y ≥ 1,

  |P(b−X)| ≤ s·T_m(2X/|E|−1) ≤ (s/2)((4X/|E|)^m+1).

Divide by X^m and let X → ∞: 1 ≤ (s/2)(4/|E|)^m.

**7.3 Upper bound: reduction.** Suppose limsup_{δ→0}δ^mG_n(δ) > 2^{2m−1}. Then there are c_0 > 2^{2m−1}, δ_i → 0, n-term sums p_i with sup_{[0,1]}|p_i| = 1 and measurable E_i ⊂ [0,1], |E_i| = δ_i, with sup_{E_i}|p_i| ≤ δ_i^m/c_0. As in the proof of Theorem A we may assume E_i ∈ 𝓔. We pass to subsequences freely.

(a) *Fewer than m+1 non-zero coefficients.* Then by Theorem A (η = 1/2, at most m terms) 1 ≤ (5/δ_i)^{m−1}·δ_i^m/c_0 → 0, a contradiction. So p_i has exact order m+1; we take it centred, with span S_i.

(b) *S_i ≥ 100m.* By the second part of Lemma 3.1 and Theorem C (m−1 in place of m), for i large

  log sup_{E_i}|p_i| ≥ 𝒟_{E_i}(p_i) ≥ −log(1.4/δ_i) − (m−1)log((4+η)/δ_i),

so 1.4·(4+η)^{m−1} ≥ c_0 > 2·4^{m−1}. This is false if η = η(m) > 0 is so small that (1+η/4)^{m−1} ≤ 1.4.

(c) So we may assume S_i < 100m: all frequencies lie in [−50m,50m].

**7.4 Compactness.** For λ = (λ_0,…,λ_m) ∈ 𝒦 := [−50m,50m]^{m+1} (coincidences allowed) let V_λ be the (m+1)-dimensional space of the solutions of ∏_{j=0}^m(D−iλ_j)y = 0, and let Φ_l^λ ∈ V_λ (0 ≤ l ≤ m) be the solution with (Φ_l^λ)^{(j)}(0) = δ_{jl} (0 ≤ j ≤ m). These are entire functions which depend continuously on λ, locally uniformly in ℂ. The function (λ,b) ↦ sup_{[0,1]}|Σ_lb_lΦ_l^λ| is continuous and positive on the compact set 𝒦×{b ∈ ℂ^{m+1}: |b| = 1}, so it has a positive minimum there. Hence the vectors (p_i^{(l)}(0))_{l≤m} are bounded, and for a subsequence λ^{(i)} → λ* and p_i → p_* ∈ V_{λ*} uniformly on compact subsets of ℂ; sup_{[0,1]}|p_*| = 1.

A zero of p_* has multiplicity at most m (uniqueness theorem for the differential equation). Let a_1 < … < a_K be the zeros of p_* in [0,1] with multiplicity exactly m (K ≥ 0), and

  c_j := |p_*^{(m)}(a_j)|/m! > 0.

**7.5 Measure of E_i.** *Let t_0 ∈ [0,1] be a point where p_* has a zero of multiplicity μ ≤ m−1 (μ = 0: no zero). Then there is a disc D(t_0,r) with |E_i ∩ D(t_0,r)| = o(δ_i).* Choose r such that p_* has no zero in the closed disc except possibly t_0. By Hurwitz' theorem, for large i, p_i has exactly μ zeros in D(t_0,r), all close to t_0; let P_i be the monic polynomial with these zeros. Then p_i/P_i → p_*/(z−t_0)^μ uniformly on the closed disc (by the maximum principle, from the convergence on the boundary circle), and the limit has no zeros there; so |p_i| ≥ c|P_i| on D(t_0,r) with c > 0. If μ = 0, E_i ∩ D(t_0,r) = ∅ for large i. If μ ≥ 1, each point t of E_i ∩ D(t_0,r) has distance ≤ (δ_i^m/(cc_0))^{1/μ} from a zero of P_i; so |E_i ∩ D(t_0,r)| ≤ 2μ(δ_i^m/(cc_0))^{1/μ} = O(δ_i^{m/(m−1)}) = o(δ_i).

*At a_j:* given κ ∈ (0,1) there is r > 0 such that for large i |p_i| ≥ (1−κ)c_j|P_{i,j}| on D(a_j,r), with a monic polynomial P_{i,j} of degree m; (same argument; p_*/(z−a_j)^m has modulus c_j at a_j). By 7.2

  |E_i ∩ D(a_j,r)| ≤ 4·(δ_i^m/(2c_0(1−κ)c_j))^{1/m} = 4(2c_0(1−κ))^{−1/m}c_j^{−1/m}δ_i.

[0,1] is covered by finitely many discs of the two kinds. So δ_i = |E_i| ≤ o(δ_i) + 4(2c_0(1−κ))^{−1/m}δ_i·Σ_{j=1}^Kc_j^{−1/m}. Letting i → ∞ and then κ → 0:

  (7.1) 1 ≤ 4(2c_0)^{−1/m}·Σ_{j=1}^K c_j^{−1/m} (in particular K ≥ 1).

**7.6 Claim: Σ_{j=1}^K c_j^{−1/m} ≤ 1.** With (7.1) the claim gives 2c_0 ≤ 4^m, i.e. c_0 ≤ 2^{2m−1}, a contradiction; so Theorem B follows from the claim.

(i) *For every j and all real t: |p_*(t)| ≤ c_j|t−a_j|^m.* Put u_0 = p_*, u_l = (D−iλ*_l)u_{l−1} for l = 1,…,m. u_m solves (D−iλ*_0)u = 0, so |u_m| is constant on ℝ, and |u_m(a_j)| = |p_*^{(m)}(a_j)| = m!c_j. For l ≤ m, u_{l−1}(a_j) = 0 and so u_{l−1}(t) = ∫_{a_j}^t e^{iλ*_l(t−s)}u_l(s)ds. Iterating m times: |p_*(t)| ≤ m!c_j|t−a_j|^m/m!.

(ii) *K = 1.* Let x* ∈ [0,1], |p_*(x*)| = 1. By (i) c_1^{−1/m} ≤ |x*−a_1| ≤ 1.

(iii) *K ≥ 2.* Let i < j and τ = a_j−a_i. V_{λ*} is invariant under translations, and its elements with a zero of order ≥ m at a_i form a one-dimensional space (y ↦ (y^{(l)}(a_i))_{l≤m} is an isomorphism of V_{λ*} onto ℂ^{m+1}). Both p_* and p_*(·+τ) belong to it; so p_*(t+τ) = γp_*(t) with a constant γ ≠ 0. All elements of V_{λ*} are O((1+|t|)^m) on ℝ because the λ*_l are real; if |γ| ≠ 1, |p_*(t_0+kτ)| = |γ|^k|p_*(t_0)| would grow exponentially for k → +∞ or k → −∞ (take p_*(t_0) ≠ 0). So |γ| = 1, |p_*| has the period τ, and c_i = c_j. Hence all c_j are equal to one number c, and |p_*| has all the periods a_{j+1}−a_j. For each j ≤ K−1 there is a point x′ ∈ x*+ℤ(a_{j+1}−a_j) in [a_j,a_{j+1}] with |p_*(x′)| = 1, and (i) for a_j and for a_{j+1} gives c^{−1/m} ≤ min(x′−a_j, a_{j+1}−x′) ≤ (a_{j+1}−a_j)/2. Summation over j = 1,…,K−1: (K−1)c^{−1/m} ≤ (a_K−a_1)/2 ≤ 1/2. So Σ_jc_j^{−1/m} = Kc^{−1/m} ≤ K/(2(K−1)) ≤ 1. ∎

## 8. Self-check

**Order of the constants.** (1) C_1 = 400 (Prop. 2.3), absolute. (2) ρ = 1/200, δ_1 = 10^{−14} (Lemma 3.1), absolute. (3) C_2, L_* (Lemma 4.1), depend only on C_1. (4) C_4 = 10⁴C_1. (5) Given δ: ℓ = log(4/δ), and ρ = ℓ^{−2}, ε = ℓ^{−1/2}, θ = 1/ℓ, K = ℓ/2, ρ_1 = ℓ^{−4} are functions of ℓ only. (6) ε_2, ε_3, ψ_ℓ, ε_4 are functions of ℓ only and tend to 0. (7) Given η: ℓ_A(η) with ε_4(ℓ) ≤ log(1+η/4) for ℓ ≥ ℓ_A(η); then δ_2(η), δ_0(η) = min(δ_1,δ_2(η)). Nothing depends on n, p, the frequencies or E. Only in Theorem B (n fixed) η is chosen depending on n in step (b), and compactness is used for S < 100(n−1).

**Uniformity in the frequencies.** The frequencies enter only through m, S and the two uniform facts (N) and (Z). Small and coinciding-in-the-limit frequencies are allowed (all estimates are in terms of T = m+S); large S is treated by Lemma 3.1 only, where all error terms are O(S) compared with the main term ≈ S/δ.

**Points that decide the validity, checked separately.**
1. *Key inequality (1.6).* The formula (1.5) was verified by hand for E an interval and F = ν/t, and numerically (agreement to 3·10^{−5}) for six random examples with 1–3 components and 1–3 real poles. The inequality ∫log|F|dω_E ≤ log(4ν/|E|) was also tested numerically for 4000 random sets E (1–6 components, also with very different scales) and random F with real and complex poles: the largest value of the difference (left minus right) was 0.006 with 1500 nodes. This excess is quadrature error at the logarithmic singularities: for the 60 worst cases the maximal excess goes down as the number of nodes grows (2.1·10^{−2}, 2.8·10^{−3}, 6.8·10^{−4}, 1.2·10^{−4} for 300, 1500, 7500, 37500 nodes). Almost all of these cases have one component, where equality holds for poles in E.
2. *The same measure for p and q in Lemma 3.1.* ω_E depends only on E. This is why the induction has no loss.
3. *2ν/S < 1 for S ≥ 3m, and N_0 ≤ 1.5m for S ≤ 3m.* 2/3+1/π = 0.985 < 1 and 1+3/(2π) = 1.477 < 1.5. The two ranges overlap: the removal step works for S/m > 2π/(π−1) = 2.934, the one-cluster argument for S/m < 2π.
   Theorem C itself was tested on 900 random sums (m ≤ 6, S/m between 0.13 and 33, E = level sets, 10^{−3} ≤ δ ≤ 0.063). 167 of them were discarded because the level was below 10^{−11}Σ|c_j|, where double precision has a noise floor that would favour the inequality; one of the remaining 733 gave −∞ in double precision (a quadrature node at which p was rounded to 0) and was recomputed with 60 digits. For all 733 the quantity 𝒟_E(p)/m + log(4/δ) was positive; the smallest value was 0.0197 (for m = 1), and 0.42 among the 402 cases with S/m ≥ 2.5. (An earlier run with 150 sums had no such filter and is not used.) This is only a sanity check for moderate δ and small m, no part of the proof.
4. *Lemma 4.1 for small m.* All inequalities were checked for m = 1 (N = 1, k = 0, q a single exponential of constant modulus) and in general no step uses m → ∞; the error is e^{mψ} with the same ψ for all m ≥ 1. High precision test (450 digits) with m = 1,2,4,8,12, S/m = 0.3, 1.5, 3, cluster radius 10^{−6}: with all m zeros in the cluster (1/m)log(sup|p|/|(p/P_1)(a)|) was always negative, with m−1 zeros in the cluster it was at most 0.33.
5. *Case B.* The gain ℓ^{1/2} beats the losses O(log ℓ) from H(a) and from T.
6. *Degenerate cases.* p ≡ 0, sums with vanishing coefficients, |p| constant, |E ∩ …| = 0: treated in Section 6. For p ≡ 0 the inequality of Theorem A′ is false (the level set is I), so p ≢ 0 has to be added there.

**Not used:** Halász' theorem (box 2). **Not claimed:** any useful value of δ_0(η), L_0(η).

Finished (complete version, all sections re-read once): 29 December 2026, 18:05 Pacific time.
