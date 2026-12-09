# Blind reconstruction B — target bounded-onb-exponentials (N187), claims R1–R3

Role: blind reconstructor B (second pass). Read: `targets/ROLES.md`, `blind_statements_B.md`, the paper
`paper/bounded-onb-exponentials/main.tex`, `NOTE.md` §§1–2, and published literature (DLMF; Watson's treatise).
Not read: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, any audit file, git history.
Scratch code and outputs: `code_blind_B/` (all numerics at `nice -n 10`, one core, with `timeout 600`).

## Verdict

| claim | label | what is proved |
|---|---|---|
| **R1** (Theorem B1) | **[proved]** | Every multiset {0 (multiplicity n), D} has a C-good pair with **C = 2.86** if R2 is used exactly as stated, and **C = 2.64** with the sharper bound proved for R2 below. Both are below 3.31. |
| **R2** (Jacobi–Anger partial sums) | **[proved]** | The stated bound holds. The proof gives the sharper bound \|A_{a,b}(φ)\| ≤ (2/π) log cot(δ/4) + N(δ) < (2/π)[log cot(δ/4) + 2 + δ] ≤ a(δ). |
| **R3** (Proposition B2) | **[proved]** | As stated: sup_I \|Π(e^{iΛt}U_l)\| ≤ b₃ a(δ), and b₃(1 + a(0.2)) = 4.5696 < 4.6. The proof derives R3 from R2 through an exact formula for the projection. |

**Level reached: 2.** I found no false claim. Three remarks:

* In R2 the term −(b+1) in the hypothesis is redundant, since a ≤ b gives −a > −(b+1).
* For D = 0 the multiset is 0 with multiplicity n+1, so H(Ξ) = P_n, which has a 1-good pair (Proposition `prop:poly`).
* The paper file I was given defines only the semicircle weight W₀; it does not define W_L, b_L, m_L, M_L. §0 fixes my
  definitions. They reproduce the number in R3 (b₃(1 + a(0.2)) = 4.5696 < 4.6), and W₃ is the paper's W₀.

Constants of the R1 proof (the construction is the one described for orientation: L = 1.24 if D ≤ 1.17(n+1), else L = 3):

| regime | rigorous bound for C | numerical true value (evidence) |
|---|---|---|
| E: D ≤ 1.17(n+1), L = 1.24 | 2.63483 | 1.5028 (set by the polynomial part b_{1.24}(m M)^{1/4}) |
| U: D > 1.17(n+1), L = 3 | 2.85202 (R2 as stated) / 2.53109 (sharper R2) | ≤ 1.03 (set by admissibility (9/8)^{1/4}) |

---

## 0. Conventions, interpretation, cited results

I = [0,1], 3I = [−1,2]. *C-admissible weight* and *C-good pair* are as in Definition `def:good` of the paper.

**Semicircle weights (my reading of W_L, b_L, m_L, M_L).** For 1 < L ≤ 3 let J_L = [(1−L)/2, (1+L)/2], so that
I ⊂ J_L ⊂ 3I. Let t = t_L(x) = (2x−1)/L, so that x ∈ J_L ⟺ |t| ≤ 1 and x ∈ I ⟺ |t| ≤ 1/L. Put
W_L(x) = (4/(πL))(1−t²)^{1/2} on J_L and W_L = 0 elsewhere. Since dx = (L/2)dt,

  (0.1)  ∫ F(x) W_L(x) dx = ∫_{−1}^{1} F (2/π)(1−t²)^{1/2} dt =: ∫ F dμ,

where μ is the semicircle probability measure. Further, M_L := max W_L = 4/(πL) and
m_L := min_I W_L = (4/(πL))(1−L^{−2})^{1/2} (attained at x = 0, 1). Finally
b_L := (1−L^{−2})^{−1/2} = sup_{x∈I}(1−t²)^{−1/2}, so that (M_L/m_L)^{1/2} = b_L^{1/2}. W₃ is the paper's W₀.
Certified values (`code_blind_B/out_rigorous_constants.txt`):

* L = 3: b₃ = (9/8)^{1/2} = 1.0606601…, (m₃M₃)^{1/4} = 0.6419550…, (M₃/m₃)^{1/2} = (9/8)^{1/4} = 1.0298836…;
* L = 1.24: b = 1.6911886…, (mM)^{1/4} = 0.8885793…, (M/m)^{1/2} = 1.3004571…, and b(mM)^{1/4} = 1.5027553….

The form ⟨f,g⟩_{W_L} = ∫ f ḡ W_L is positive definite on every H(Ξ). Indeed, W_L > 0 on the interior of J_L, and a
nonzero element of H(Ξ) is real-analytic, so it does not vanish a.e. on J_L.

**Chebyshev polynomials.** U_k(cos φ) = sin((k+1)φ)/sin φ. By (0.1), ∫U_kU_l W_L dx = (2/π)∫_0^π sin((k+1)φ) sin((l+1)φ) dφ = δ_{kl}.
Polynomials are dense in L²(μ) (μ is compactly supported), so (U_k(t))_{k≥0} is an orthonormal basis of L²(μ). For x ∈ I,

  (0.2)  |U_k(t)| ≤ (1−t²)^{−1/2} ≤ b_L.

**Bessel facts.**
* (B1) Jacobi–Anger: e^{iΛ cos φ} = Σ_{k∈ℤ} c_k e^{ikφ}, where c_k := i^k J_k(Λ) (DLMF 10.12.3 together with
  J_{−k} = (−1)^k J_k, DLMF 10.4.1). Then c_{−k} = c_k, and Σ|c_k| < ∞ because |J_k(Λ)| ≤ (|Λ|/2)^k/k!
  (DLMF 10.14.4). So the c_k are the Fourier coefficients of φ ↦ e^{iΛ cos φ}.
* (B2) J_{ν−1}(x) + J_{ν+1}(x) = (2ν/x)J_ν(x) (DLMF 10.6.1). Also J_ν′ = (ν/x)J_ν − J_{ν+1} and
  J_{ν+1}′ = J_ν − ((ν+1)/x)J_{ν+1} (DLMF 10.6.2).
* (B3) Power series J_ν(x) = (x/2)^ν Σ_{m≥0} (−x²/4)^m/(m! Γ(ν+m+1)) (DLMF 10.2.2). By Bessel's equation
  (DLMF 10.2.1), w = x^{1/2}J_ν satisfies w″ = ((ν²−1/4)/x² − 1) w.
* (B4) **Watson's inequality** (Watson, *Treatise*, §13.74; quoted in the paper's proof of Lemma `lem:bessel`): for
  x > ν ≥ 1/2, J_ν(x)² ≤ J_ν(x)² + Y_ν(x)² ≤ 2/(π (x²−ν²)^{1/2}).

**From the paper:** Lemma `lem:rescale` (rescaling), Lemma `lem:invariance`(ii) (reflection), Proposition `prop:poly`
(polynomials), Theorem `thm:A` (only as an alternative for n = 1).

---

## 1. The Chebyshev–Fourier dictionary and an exact projection formula

**Lemma 1.1.** For g ∈ L²(μ) let (Tg)(φ) = g(cos φ) sin φ (φ ∈ ℝ; Tg is 2π-periodic and odd). Write
⟨F,H⟩ = (2π)^{−1}∫_{−π}^{π} F H̄ dφ, F̂(m) = (2π)^{−1}∫ F e^{−imφ} dφ, and S_nF = Σ_{|m|≤n} F̂(m) e^{imφ}. Let Π_n be
the orthogonal projection of L²(μ) onto P_{n−1}. Then:

* (a) ⟨g,h⟩_μ = 2⟨Tg,Th⟩, and T U_k = sin((k+1)φ);
* (b) T(Π_n g) = S_n(Tg); consequently (Π_n g)(cos φ) = S_n(Tg)(φ)/sin φ for φ ∈ (0,π) whenever Tg is continuous with
  absolutely summable Fourier series;
* (c) ⟨g, U_k⟩_μ = 2i·(Tg)^(k+1).

*Proof.* (a) By (0.1) with t = cos φ, ⟨g,h⟩_μ = (2/π)∫_0^π g(cos φ) h̄(cos φ) sin²φ dφ. The function Tg·\overline{Th}
is even, so the integral over (0,π) is half the integral over (−π,π).

(b) For odd F we have F̂(−m) = −F̂(m) and F̂(0) = 0. Hence S_nF = 2iΣ_{m=1}^n F̂(m) sin(mφ) = Tp, with
p = 2iΣ_{m=1}^n F̂(m) U_{m−1} ∈ P_{n−1}. Take F = Tg and h ∈ P_{n−1}. Then Th ∈ span{e^{imφ} : |m| ≤ n}, so by (a)
⟨g−p, h⟩_μ = 2⟨Tg − S_nTg, Th⟩ = 0, and therefore p = Π_n g. Under the extra hypothesis, both sides are continuous
functions equal in L², hence equal everywhere.

(c) We have ⟨Tg, sin((k+1)·)⟩ = ((Tg)^(−k−1) − (Tg)^(k+1))/(2i) = i (Tg)^(k+1), by oddness. Multiply by 2 and use (a). ∎

**Lemma 1.2.** Let Λ ∈ ℝ, l ≥ 0, n ≥ 1, and A_{a,b}(φ) := Σ_{k=a}^{b} c_k e^{ikφ}. Then:

* (a) ⟨e^{iΛt}U_l, U_k⟩_μ = c_{k−l} − c_{k+l+2}. In particular, for l = 0 and Λ ≠ 0,
  γ_k := ⟨e^{iΛt}, U_k⟩_μ = i^k (J_k(Λ) + J_{k+2}(Λ)) = i^k (2(k+1)/Λ) J_{k+1}(Λ).
* (b) For φ ∈ (0,π),

  (1.1)  Π_n(e^{iΛt}U_l)(cos φ) = [ e^{i(l+1)φ} A_{−n−l−1, n−l−1}(φ) − e^{−i(l+1)φ} A_{l+1−n, n+l+1}(φ) ] / (2i sin φ).

* (c) For l = 0, e^{iΛt} = Σ_{k≥0} γ_k U_k(t) uniformly on [−1,1]. Hence e^{iΛt} − Π_n e^{iΛt} = Σ_{k≥n} γ_k U_k(t)
  pointwise on [−1,1], and ‖e^{iΛt} − Π_n e^{iΛt}‖²_μ = Σ_{k≥n}|γ_k|².

*Proof.* G := T(e^{iΛt}U_l) = e^{iΛ cos φ} sin((l+1)φ) = (2i)^{−1}(e^{i(l+1)φ} − e^{−i(l+1)φ}) Σ_k c_k e^{ikφ}.
Hence Ĝ(m) = (2i)^{−1}(c_{m−l−1} − c_{m+l+1}), an absolutely summable sequence.

(a) By Lemma 1.1(c), ⟨e^{iΛt}U_l, U_k⟩_μ = 2iĜ(k+1) = c_{k−l} − c_{k+l+2}. For l = 0 this is
c_k − c_{k+2} = i^k(J_k + J_{k+2})(Λ), and (B2) turns it into the stated form.

(b) S_nG = (2i)^{−1}Σ_{|m|≤n}(c_{m−l−1} − c_{m+l+1})e^{imφ}. Put k = m−l−1 in the first sum (k runs over
[−n−l−1, n−l−1]) and k = m+l+1 in the second (k runs over [l+1−n, n+l+1]). This gives the bracket in (1.1) divided by
2i, and Lemma 1.1(b) finishes the proof.

(c) |γ_k| ≤ (2(k+1)/|Λ|)(|Λ|/2)^{k+1}/(k+1)! by (B1), and |U_k| ≤ k+1 on [−1,1]. So Σ_k γ_kU_k converges uniformly on
[−1,1] to a continuous function. That function equals e^{iΛt} in L²(μ), hence μ-a.e., hence everywhere on [−1,1] by
continuity. The norm identity is Parseval's identity in the orthonormal basis (U_k). ∎

(For comparison: (a) is the case l = 0 of the paper's formula (`eq:cross`), up to the unimodular factor e^{iD/2}.)

---

## 2. R2 — partial sums of the Jacobi–Anger series  **[proved]**

**Theorem 2.1 (R2).** Let Λ > 0, let a ≤ b be integers, φ ∈ (0,π) and 0 < δ < min{φ, π−φ}. Suppose that
Λ sin ψ ≥ max{0, −a, −(b+1)} for all ψ ∈ [φ−δ, φ+δ]. Then

  |A_{a,b}(φ)| ≤ (2/π) log cot(δ/4) + N(δ) ≤ â(δ) < (2/π)[log cot(δ/4) + 2 + δ] ≤ a(δ),

where N(δ) := (1/π)∫_0^π δ dτ / |1 − exp(iδe^{iτ})|, N⁺(δ) := (1 + δ/π + δ²e^{δ/2}/16)(1 − δ²/12)^{−1/2} and
â(δ) := (2/π) log cot(δ/4) + N⁺(δ).

*Proof.* **Step 0 (integral representation).** Let f(θ) = e^{iΛ cos θ}, which is entire and 2π-periodic, and let
D(u) = Σ_{k=a}^{b} e^{iku}. By (B1),
(2π)^{−1}∫_{−π}^{π} f(φ−u)e^{iku} du = (2π)^{−1}∫ f(θ)e^{ik(φ−θ)} dθ = c_k e^{ikφ}, so

  A_{a,b}(φ) = (2π)^{−1} ∫_{−π}^{π} f(φ−u) D(u) du.

On ℝ, |f| = 1 and |D(u)| = |sin((b−a+1)u/2)/sin(u/2)| ≤ 1/|sin(u/2)|.

**Step 1 (far part).** Since d/du [2 log tan(u/4)] = 1/sin(u/2),
(2π)^{−1}∫_{δ≤|u|≤π} |f(φ−u)D(u)| du ≤ π^{−1}∫_δ^π du/sin(u/2) = (2/π) log cot(δ/4).

**Step 2 (near part: contour deformation).** The function u ↦ f(φ−u)D(u) is entire. Let Γ_δ be the upper semicircle
u = δe^{iτ}, traversed from τ = π to τ = 0. By Cauchy's theorem, ∫_{−δ}^{δ} f(φ−u)D(u) du = ∫_{Γ_δ} f(φ−u)D(u) du.
On Γ_δ write u = x+iy, so that |x| ≤ δ, y ≥ 0, ψ := φ−x ∈ [φ−δ, φ+δ], and u ∉ 2πℤ (as 0 < δ < 2π). There
D(u) = (e^{iau} − e^{i(b+1)u})/(1 − e^{iu}). Since cos(ψ−iy) = cos ψ cosh y + i sin ψ sinh y, for m ∈ {a, b+1}

  |f(φ−u) e^{imu}| = exp(−Λ sin ψ sinh y − m y).

This is ≤ 1. The hypothesis gives Λ sin ψ ≥ max{0, −m} for both values of m. If m ≥ 0, both terms of the exponent
are ≤ 0. If m < 0, then Λ sin ψ ≥ −m > 0, so the exponent is ≤ m sinh y − m y = m(sinh y − y) ≤ 0, because
sinh y ≥ y for y ≥ 0. Hence |f(φ−u)D(u)| ≤ 2/|1−e^{iu}| on Γ_δ, and

  |(2π)^{−1}∫_{−δ}^{δ} f(φ−u)D(u) du| ≤ (2π)^{−1}∫_{Γ_δ} 2|du|/|1−e^{iu}| = N(δ).

Together with Step 1 this proves the first inequality.

**Step 3 (N(δ) ≤ N⁺(δ)).** Here 0 < δ < π/2. On Γ_δ we have 1 − e^{iu} = −2i e^{iu/2} sin(u/2) and
|e^{iu/2}| = e^{−y/2}, with y = δ sin τ. For complex w = s+iσ,
|sin w|² = sin²s + sinh²σ ≥ (s² − s⁴/3) + (σ² + σ⁴/3) ≥ |w|² − |w|⁴/3, using 1 − cos v ≥ v²/2 − v⁴/24 and
cosh v − 1 ≥ v²/2 + v⁴/24. With |w| = δ/2 this gives |sin(u/2)| ≥ (δ/2)(1 − δ²/12)^{1/2}, so
δ/|1−e^{iu}| ≤ e^{(δ/2) sin τ}(1 − δ²/12)^{−1/2}. Using e^v ≤ 1 + v + v²e^v/2 for v ≥ 0, ∫_0^π sin τ dτ = 2 and
∫_0^π sin²τ dτ = π/2,

  N(δ) ≤ (1 − δ²/12)^{−1/2} π^{−1}∫_0^π e^{(δ/2) sin τ} dτ ≤ (1 − δ²/12)^{−1/2}(1 + δ/π + δ²e^{δ/2}/16) = N⁺(δ).

**Step 4 (N⁺(δ) < (2/π)(2+δ) for 0 < δ ≤ π/2).** Three bounds:

* δ²e^{δ/2}/16 ≤ δ·(π/2)e^{π/4}/16 < 0.21533 δ, so the numerator of N⁺ is ≤ 1 + 0.53364 δ.
* y := δ²/12 ≤ π²/48 < 0.618, and (1+y)²(1−y) = 1 + y(1−y−y²) ≥ 1, so (1−y)^{−1/2} ≤ 1 + y ≤ 1 + (π/24)δ < 1 + 0.13090 δ.
* Hence N⁺(δ) ≤ 1 + 0.66454 δ + 0.069854 δ².

Then (2/π)(2+δ) − N⁺(δ) ≥ 0.273239 − 0.027920 δ − 0.069854 δ². This is decreasing in δ ≥ 0 and equals
0.0570… > 0 at δ = π/2. (An interval-arithmetic grid check gives the same with margin ≥ 0.21:
`out_rigorous_constants.txt`.)

**Step 5.** sin(δ/2) ≤ δ/2 gives (2δ/sin(δ/2))^{1/2} ≥ 2, so (2/π)[log cot(δ/4) + 2 + δ] ≤ a(δ). ∎

*Remarks.* (i) Since a ≤ b, −a > −(b+1). The hypothesis is therefore equivalent to Λ sin ψ ≥ max{0, −a} on
[φ−δ, φ+δ]; for a ≥ 0 it holds automatically. (ii) The far part uses no hypothesis; the hypothesis is only needed on
[φ−δ, φ+δ]. (iii) Sample values (`out_check_R2.txt`): a(0.2) = 3.3082, while (2/π)log cot(0.05) + N(0.2) = 2.9728 and
â(0.2) = 2.9748. On 40,000 random admissible instances (Λ up to 500, windows touching the critical frequency),
max |A|/a(δ) = 0.388. On 20,000 further instances with the window edge at the critical frequency, the intermediate
bound (2/π)log cot(δ/4) + N(δ) holds with max ratio 0.469 (`out_check_R2_sharp.txt`). The bound is far from sharp.

---

## 3. R3 — second-cluster remainders  **[proved]**

**Theorem 3.1 (R3).** Let L = 3, φ₀ = arccos(1/3), n ≥ 1, 0 ≤ l < n, 0 < δ < φ₀, and Λ sin(φ₀−δ) ≥ n+l+1. Then
sup_I |Π_n(e^{iΛt}U_l)| ≤ b₃ â(δ) ≤ b₃ a(δ). Moreover, if D ≥ 1.56 n and Λ = 3D/2, then for every l < n the remainder
r_l = e^{iΛt}U_l − Π_n(e^{iΛt}U_l) satisfies sup_I |r_l| ≤ b₃(1 + a(0.2)) ≤ 4.56958 < 4.6. With the sharper bound,
sup_I |r_l| ≤ b₃(1 + â(0.2)) ≤ 4.21594.

*Proof.* Let x ∈ I and t = cos φ, so that φ ∈ [φ₀, π−φ₀] and sin φ ≥ sin φ₀ = 2√2/3 = 1/b₃. Take
ψ ∈ [φ−δ, φ+δ] ⊂ [φ₀−δ, π−φ₀+δ] ⊂ (0,π). The last interval is symmetric about π/2, so sin ψ ≥ sin(φ₀−δ), and therefore
Λ sin ψ ≥ n+l+1. Also δ < φ₀ ≤ min{φ, π−φ}. Theorem 2.1 applies to both windows in (1.1):

* window [a,b] = [−n−l−1, n−l−1]: max{0, −a, −(b+1)} = max{0, n+l+1, l−n} = n+l+1;
* window [a,b] = [l+1−n, n+l+1]: max{0, −a, −(b+1)} = max{0, n−l−1, −(n+l+2)} = n−l−1 ≤ n+l+1.

Both partial sums are bounded by â(δ) in modulus, so (1.1) gives
|Π_n(e^{iΛt}U_l)(cos φ)| ≤ 2â(δ)/(2 sin φ) ≤ b₃ â(δ).

For the second assertion, D ≥ 1.56n gives Λ ≥ 2.34n. The certified value
sin(φ₀−0.2) = (2√2 cos 0.2 − sin 0.2)/3 = 0.8577925… gives Λ sin(φ₀−0.2) ≥ 2.00723 n ≥ 2n ≥ n+l+1 for all l ≤ n−1.
So the first part applies with δ = 0.2. On I, |e^{iΛt}U_l| = |U_l| ≤ b₃ by (0.2), so
|r_l| ≤ b₃ + b₃a(0.2). The certified enclosures are b₃(1+a(0.2)) ∈ [4.569575, 4.569576] and
b₃(1+â(0.2)) ∈ [4.215931, 4.215932]. ∎

*Numerics* (`out_check_R3_ratio.txt`): the coefficient formula of Lemma 1.2(a) matches 30-digit quadrature, and identity
(1.1) holds to 4·10^{−16}. On 3,000 random admissible (n, l, δ, Λ) with n < 60,
max sup_I|Π| / (b₃a(δ)) = 0.161.

---

## 4. Two Bessel lemmas used for R1

**Lemma 4.1 (positivity).** For ν ≥ 1/2, J_ν(x) > 0 for 0 < x ≤ (ν² − 1/4)^{1/2}.

*Proof.* Let X = (ν² − 1/4)^{1/2} and w = x^{1/2}J_ν. By (B3), w″ = ((ν²−1/4)/x² − 1)w, and the coefficient is ≥ 0 on
(0, X]. Also by (B3), w(x) = c x^{ν+1/2}(1 + O(x²)) and w′(x) = c(ν+1/2) x^{ν−1/2}(1 + O(x²)) with c > 0, so
w > 0 and w′ > 0 on some (0, x_s]. Suppose w has a first zero x₁ ∈ (x_s, X]. On (0, x₁), w > 0, so w″ ≥ 0 and w′ is
nondecreasing; hence w′ ≥ w′(x_s) > 0 on [x_s, x₁], and w(x₁) ≥ w(x_s) > 0, a contradiction. ∎

**Lemma 4.2 (ratio bound).** Let ν ≥ 1/2 and 0 < x ≤ (ν² − 1/4)^{1/2}. Then

  ρ(x) := J_{ν+1}(x)/J_ν(x) < s_ν(x) := x / ((ν+1) + ((ν+1)² − x²)^{1/2}).

*Proof.* Let X = (ν²−1/4)^{1/2} < ν+1. By Lemma 4.1, ρ is C¹ on (0, X]. By (B2),

  ρ′ = F(x, ρ),  F(x, y) := 1 − (2ν+1)y/x + y².

Put σ := s_ν and R := ((ν+1)² − x²)^{1/2} > 0 on (0, X]. Then σ solves xσ² − 2(ν+1)σ + x = 0, i.e.
1 + σ² = 2(ν+1)σ/x, so F(x,σ) = σ/x. Differentiating the quadratic gives σ′ = (1+σ²)/(2(ν+1) − 2xσ). Since
(ν+1) − xσ = R, this equals (ν+1)σ/(xR) ≥ σ/x = F(x,σ). From (B3),

* ρ(x) = (x/(2(ν+1)))(1 + x²/(4(ν+1)(ν+2))) + O(x⁵),
* σ(x) = (x/(2(ν+1)))(1 + x²/(4(ν+1)²)) + O(x⁵),

so d := σ − ρ = x³/(8(ν+1)³(ν+2)) + O(x⁵) > 0 on some (0, x_s]. On (0, X],
d′ ≥ F(x,σ) − F(x,ρ) = d·h with h := σ + ρ − (2ν+1)/x, which is continuous. With H′ = h and H(x_s) = 0, the function
d e^{−H} is nondecreasing on [x_s, X], so d(x) ≥ d(x_s)e^{H(x)} > 0 there. ∎

(Numerically, `out_check_R3_ratio.txt`: max ρ/s_ν over ν < 200 and a grid of x is 0.99999999 < 1. The ratio tends
to 1 only as x → 0.)

**Corollary 4.3.** Let n ≥ 1, 0 < κ ≤ 0.96 and 0 < Λ ≤ κ(n+1). Put β_ν = νJ_ν(Λ). Then for all integers ν ≥ n+1,
β_ν > 0 and β_{ν+1}/β_ν < q*(κ) := κ/(1 + (1−κ²)^{1/2}).

*Proof.* For ν ≥ n+1 ≥ 2 we have Λ ≤ κν ≤ (ν² − 1/4)^{1/2}, because ν²(1−κ²) ≥ 4(1 − 0.9216) > 1/4. So
J_ν(Λ) > 0 by Lemma 4.1, and by Lemma 4.2 β_{ν+1}/β_ν = ((ν+1)/ν)ρ_ν(Λ) < ((ν+1)/ν)s_ν(Λ). Both factors are
nonincreasing in ν, so this is ≤ ((n+2)/(n+1))s_{n+1}(Λ). Since s_{n+1} is increasing in Λ, with ε = (n+1)/(n+2) < 1,
this is ≤ κ(n+2)/((n+2) + ((n+2)² − κ²(n+1)²)^{1/2}) = κ/(1 + (1−κ²ε²)^{1/2}) ≤ q*(κ). ∎

**Lemma 4.4 (mass of the projection).** Let n ≥ 1, Λ > n+1 and σ = (n+1)/Λ. With γ_k as in Lemma 1.2(a),

  Σ_{k=0}^{n−1}|γ_k|² = (4/Λ²)Σ_{ν=1}^{n} ν²J_ν(Λ)² ≤ (8/π) g(σ),  g(σ) := ∫_0^σ s²(1−s²)^{−1/2} ds = (arcsin σ − σ(1−σ²)^{1/2})/2.

*Proof.* (B4) applies, since ν ≤ n < Λ. The function x ↦ x²(Λ²−x²)^{−1/2} is increasing on [0, Λ), so
ν²(Λ²−ν²)^{−1/2} ≤ ∫_ν^{ν+1} x²(Λ²−x²)^{−1/2} dx. Summing,
Σ_{ν=1}^{n} ν²J_ν² ≤ (2/π)∫_0^{n+1} x²(Λ²−x²)^{−1/2} dx = (2/π)Λ² g(σ). ∎

---

## 5. R1 — Theorem B1  **[proved]**, C = 2.86 (R2 as stated) / C = 2.64 (sharper R2)

**Theorem 5.1 (R1).** For every n ≥ 1 and every real D, the multiset Ξ_{n,D} consisting of 0 with multiplicity n and
the point D has a C-good pair with C = 2.86. Using the sharper bound â(δ) of Theorem 2.1 instead of a(δ), C = 2.64.

**Construction (D > 0).** Take L = 1.24 if D ≤ 1.17(n+1) and L = 3 otherwise, and put Λ = LD/2. Let
r := e^{iΛt} − Π_n e^{iΛt}, computed in L²(μ), i.e. in L²(W_L) via t = t_L(x). Take the basis
u_k(x) = U_k(t_L(x)) for 0 ≤ k < n and u_n(x) = e^{iD/2} r(t_L(x))/‖r‖_μ, with the weight W_L, then rescale by Lemma
`lem:rescale`. The u_k (k < n) are the Gram–Schmidt orthonormalisation of 1, x, …, x^{n−1} in L²(W_L): U_k(t_L(x)) has
degree k and positive leading coefficient in x. u_n is the next Gram–Schmidt vector for e_D up to a unimodular factor.
So this is the construction described for orientation in `blind_statements_B.md`.

*Proof.* **Step 0 (reductions).**

* D = 0: the multiset is 0 with multiplicity n+1, H(Ξ) = P_n, and Proposition `prop:poly` gives a 1-good pair.
* D < 0: by Lemma `lem:invariance`(ii), a C-good pair for Ξ_{n,|D|} gives one for −Ξ_{n,|D|} = Ξ_{n,D}.

So let D > 0. The argument below works for all n ≥ 1; for n = 1, Theorem `thm:A` also applies.

**Step 1 (orthonormality and the reduction to one ratio).** x = (1+Lt)/2 gives e^{iDx} = e^{iD/2}e^{iΛt}, so
H(Ξ_{n,D}) = span{U_0(t), …, U_{n−1}(t), e^{iΛt}}. Since Λ ≠ 0, e^{iΛt} is not a polynomial, so r ≠ 0 and the family
(u_0, …, u_n) is an orthonormal basis of H(Ξ_{n,D}) in L²(W_L), by (0.1) and §0. By (0.2), |u_k| ≤ b_L on I for k < n.
Put R := sup_{|t|≤1/L} |r(t)|/‖r‖_μ. Lemma `lem:rescale` with m = m_L, M = M_L and B = max{b_L, R} gives a C-good pair with

  (5.1)  C = max{ b_L^{1/2}, max{b_L, R}·(m_L M_L)^{1/4} }.

**Step 2 (regime E: D ≤ 1.17(n+1), L = 1.24).** Here Λ = 0.62D ≤ κ(n+1) with κ = 0.7254. By Lemma 1.2(a),(c),
r = Σ_{k≥n} γ_kU_k pointwise, with |γ_k| = (2/Λ)β_{k+1} (β_ν = νJ_ν(Λ) > 0 for ν ≥ n+1 by Corollary 4.3), and
‖r‖_μ ≥ |γ_n|. By (0.2) and Corollary 4.3, for |t| ≤ 1/L,

  |r(t)| ≤ b_L (2/Λ) Σ_{ν≥n+1} β_ν ≤ b_L (2/Λ) β_{n+1} Σ_{j≥0} q*^j = b_L|γ_n|/(1−q*) ≤ b_L‖r‖_μ/(1−q*),

with q* = q*(0.7254) ∈ [0.4296559, 0.4296560]. So R ≤ b_L/(1−q*), and (5.1) gives

  C ≤ max{1.3004571, 1.5027553/(1 − 0.4296559)} = 2.6348225… (certified upper end 2.63482242).

**Step 3 (regime U: D > 1.17(n+1), L = 3).** Here Λ = 1.5D > 1.755(n+1), i.e. σ := (n+1)/Λ < σ₀ := 2/3.51 = 0.5698006….

* *Choice of δ.* Take δ₀ = 0.62. Then sin(φ₀−δ₀) = (2√2 cos 0.62 − sin 0.62)/3 = 0.5736536… ≥ σ₀ (certified), so
  Λ sin(φ₀−δ₀) ≥ Λσ₀ > n+1. Theorem 3.1 with l = 0 gives sup_I|Π_n e^{iΛt}| ≤ b₃â(δ₀) ≤ b₃a(δ₀).
* *Numerator.* Since |e^{iΛt}| = 1,

    sup_I |r| ≤ 1 + b₃a(δ₀) (or 1 + b₃â(δ₀)),  with a(0.62) ≤ 2.8599569 and â(0.62) ≤ 2.4320395.

* *Denominator.* μ is a probability measure, so ‖e^{iΛt}‖_μ = 1 and, by Lemma 1.2(c) and Lemma 4.4,
  ‖r‖²_μ = 1 − Σ_{k<n}|γ_k|² ≥ 1 − (8/π)g(σ) ≥ 1 − (8/π)g(σ₀), because g is increasing. Since 0.6063 < π/2 and
  sin 0.6063 = 0.5698308… ≥ σ₀ (certified), arcsin σ₀ ≤ 0.6063. Hence g(σ₀) ≤ (0.6063 − σ₀(1−σ₀²)^{1/2})/2 ≤ 0.0690238,
  (8/π)g(σ₀) ≤ 0.1757677, and ‖r‖_μ ≥ 0.9078724.
* *Conclusion of the regime.* R ≤ (1 + b₃a(δ₀))/0.9078724 ≤ 4.442742, or R ≤ 3.942809 with â. By (5.1),

    C ≤ max{1.0298836, max{1.0606602, R}·0.6419550} ≤ 2.852013 (R2 as stated) / 2.531082 (sharper R2).

**Step 4.** Taking the larger value over the two regimes gives C ≤ 2.8521 < 2.86 using R2 as stated, and
C ≤ 2.6349 < 2.64 using â. ∎

*Where the constants come from.* All decimal values in Steps 2–3 are interval-arithmetic enclosures from
`code_blind_B/rigorous_constants.py` (mpmath `iv`, 40 digits, outward rounding; output in
`out_rigorous_constants.txt`). Inverse trigonometric values never enter directly. φ₀ enters only through
sin φ₀ = 2√2/3 and cos φ₀ = 1/3, and arcsin σ₀ only through the checked inequality sin(0.6063) ≥ σ₀.

*Quality of the estimates* (evidence, `out_watson_bounds.txt`, `out_regime_*.txt`, `out_explore_construction.txt`):

* In regime E the true sup_{ν≥n+1} β_{ν+1}/β_ν approaches 0.42883 from below at the threshold (n < 400), against the
  proved 0.42966. Step 2 is essentially sharp except for the crude bound |U_k| ≤ b_L.
* In regime U the true ‖r‖_μ at the threshold is ≥ 0.9546 (proof: 0.9079). The true R is ≤ 1.21, against the proved
  4.44; the loss is in R2/R3, whose bound is about 6 times the true size.
* For n ∈ {2, 3, 4, 5, 6, 8, 10, 13, 16, 20, 25, 32, 40, 50, 64} and 80 values D ∈ [0.05, 4](n+1), the actual
  good-pair constant of the construction is 1.5028. It is attained by the polynomial part b_{1.24}(m M)^{1/4}.
  For n ≤ 48 and D/(n+1) ∈ [0.02, 1.17], the remainder ratio R stays below 1.67 in regime E.

---

## 6. Dependencies and points an auditor should check

1. **Watson's inequality (B4)** is the only external analytic input beyond standard DLMF identities, used in Lemma 4.4
   (regime U, lower bound for ‖r‖). It is quoted from Watson §13.74 as in the paper's proof of Lemma `lem:bessel`, for
   x > ν ≥ 1/2. Numerically, (J_ν² + Y_ν²)·π(x²−ν²)^{1/2}/2 ≤ 0.99999999 for 1 ≤ ν ≤ 300 on a grid of x ∈ (ν, 21ν].
2. **Contour step in R2.** The integrand f(φ−u)D(u) is entire, so the segment can be replaced by the semicircle without
   principal values. The splitting D = (e^{iau} − e^{i(b+1)u})/(1−e^{iu}) is used only on Γ_δ, where 1−e^{iu} ≠ 0. The
   hypothesis is used at the real parts x of points of Γ_δ, which lie in [−δ, δ].
3. **Projection formula (1.1).** It is exact for all real Λ, all l ≥ 0 and all n ≥ 1, and reduces R3 to two applications
   of R2. R3 is used in R1 only with l = 0.
4. **Ratio lemma 4.2.** The only delicate point is the start of the comparison at x → 0. It is handled by the explicit
   x³ term of σ − ρ; after that, d' ≥ hd with a continuous h.
5. **Interpretation.** W_L is the semicircle weight on the length-L interval centred at 1/2 (the statements file says
   only "an interval of length L"). b_L = (1−L^{−2})^{−1/2}, m_L = min_I W_L and M_L = max W_L. Any other interval of
   length L inside 3I and containing I would change only the constants in Step 2.

## 7. Files

* `code_blind_B/rigorous_constants.py`: certified constants (R2 Step 4 grid, R3 numbers, both regimes of R1).
* `code_blind_B/check_R2.py`: random test of R2 and values of N(δ), â(δ), a(δ).
* `code_blind_B/check_R2_sharp.py`: random test of the intermediate bound (2/π)log cot(δ/4) + N(δ).
* `code_blind_B/check_R3_ratio.py`: coefficient formula, identity (1.1), random test of R3, ratio lemma.
* `code_blind_B/check_watson_and_bounds.py`: Watson's inequality on a grid; true values of the quantities bounded in R1.
* `code_blind_B/explore_ratio.py`, `explore_regimes.py`: actual constants of the construction.
* `code_blind_B/out_*.txt`: outputs.
