Curated by Paata Ivanisvili

# Second check of three late remarks in "Testing conditions for the Carleson embedding of vector-valued Hardy spaces"

- Date and time: Tue Dec 22 09:54:07 AM PST 2026
- File read: `/agent/repos/nazarov-problems/paper/operator-carleson-embedding/main.tex` (818 lines)
- md5 of this file: `6a52abf7a1443102301574580c950d8f` (the same at the start and at the end of the check)
- Formula and theorem numbers are those of `main.pdf`: (1.1) known estimate, (1.3) adjoint, (2.4) corner of Hilbert's matrix, (6.1) the measure of Theorem 5(b), (7.3) the formula ∫|f'|² dv = ‖f‖² − |f(0)|².

## 1. Verdicts

| Item | Place | Mathematics | Claim about the literature | Verdict |
|---|---|---|---|---|
| (A) | Remark 8.4, lines 721-728 | every step is true; the statement follows completely from Theorem 7 | none | **VALID** |
| (B) | Remark 6.1, line 480, last four sentences | every step is true, even with the same constants | fair as a description of the words; one clause should be added, see B9 | **VALID** |
| (C) | Remark 6.2, lines 483-493 | every step is true; one easy estimate is used but not mentioned | fair | **VALID** |

I found no error and no real gap. I found several small imprecisions. They are listed with old and new wording in Section 5. The most important one is B9: the example in Remark 6.1 does not have the special form (density φφ\* with an analytic function φ) that is used in [Ry2, Theorem 1.3]. Section 6 gives an example that has this form. It is an offer, not a correction.

## 2. Item (A): Remark 8.4

**A0. Definition of J\*.** For a finite positive measure ν on D² and a bounded Borel function g put

  (J\*_ν g)(ζ,ω) = ∫ g(z,w) dν(z,w) / ((1 − z̄ζ)(1 − w̄ω)).

This is the form of (1.3) in two variables. If C_2(ν) < ∞, it is the Hilbert space adjoint of J_ν, because (J\*_ν g)(ζ,ω) = (g, J_ν k) in L²(ν), where k(z,w) = 1/((1 − ζ̄z)(1 − ω̄w)) is the reproducing kernel of H²(D²).

**A1. Choice of ν_s.** Let c be the constant of Theorem 7 and D_s = max(2, exp(16^s/c²)). Then c(log D_s)^{1/2} ≥ 4^s. So Theorem 7 gives ν_s with C_2(ν_s) ≥ 4^s, and with the test for all arcs with constant one.

**A2. I = J = T is allowed.** Section 2.1 says that all arcs are half-open or equal to T, and Section 1.1 says Q_T = D. Theorem 7 is stated for all arcs. So the box can be D², and ‖J\*_{ν_s} 1‖² ≤ ν_s(D²).

**A3. The mass of ν_s.** Let F = J\*_{ν_s} 1. At (ζ,ω) = (0,0) the kernel is 1, so F(0,0) = ν_s(D²). For F in H²(D²) the value F(0,0) is one Fourier coefficient, so |F(0,0)| ≤ ‖F‖. With A2 we get ν_s(D²) ≤ ν_s(D²)^{1/2}. The mass is finite, and it is not 0 because C_2(ν_s) > 0. So we may divide, and ν_s(D²) ≤ 1.

**A4. ν is finite.** ν = Σ 2^{-s} ν_s is a positive measure on D² with mass at most Σ_{s≥1} 2^{-s} = 1.

**A5. J\*_ν is well defined although C_2(ν) = ∞.** For fixed (ζ,ω) the kernel in A0 is bounded by 1/((1−|ζ|)(1−|ω|)), and ν is finite. So the integral converges absolutely. It is an analytic function on D² with the Taylor coefficients ∫ g z̄^j w̄^k dν, and (J\*_ν g, f) = ∫ g f̄ dν for polynomials f. So, whenever this function is in H²(D²), it is also the adjoint of the operator J_ν defined on polynomials, applied to g. This is the same convention as after (1.3).

**A6. First inequality.** Let R = Q_I × Q_J. For bounded Borel h we have ∫ h dν = Σ 2^{-s} ∫ h dν_s. So J\*_ν 1_R = Σ 2^{-s} J\*_{ν_s} 1_R at every point of D². The norms in H²(D²) of the terms are at most 2^{-s} ν_s(R)^{1/2} ≤ 2^{-s}, so the series also converges in H²(D²). Convergence in H² implies convergence at every point, so the two sums are the same function. Hence J\*_ν 1_R is in H²(D²), and its norm is at most Σ 2^{-s} ν_s(R)^{1/2}.

**A7. Cauchy-Schwarz.** Σ 2^{-s} ν_s(R)^{1/2} = Σ 2^{-s/2} · (2^{-s} ν_s(R))^{1/2} ≤ (Σ 2^{-s})^{1/2} (Σ 2^{-s} ν_s(R))^{1/2} = 1 · ν(R)^{1/2}.

**A8. C_2(ν) = ∞.** ν ≥ 2^{-s} ν_s as measures. So ∫|f|² dν ≥ 2^{-s} ∫|f|² dν_s for all f in H²(D²), and C_2(ν) ≥ 2^{-s} C_2(ν_s) ≥ 2^s for every s.

**A9. Conclusion.** ν has all the properties that the remark states. Only Theorem 7 was used. **VALID.**

## 3. Item (B): Remark 6.1, last four sentences

Notation: δ_l = 16^{1−l} = 1 − r_l, b_l = (1 + r_l)/2 = 1 − δ_l/2, and A_l = {r_l ≤ |z| ≤ b_l}. Let ρ = (ρ_2,…,ρ_d) with ρ_l in [r_l, b_l], chosen independently. This means δ_l/2 ≤ 1 − ρ_l ≤ δ_l. Let μ_ρ be the measure (6.1) with ρ_l in the place of r_l.

**B1. Rank one.** On the circle with number l the form is |(f, φ_l(ζ))|² dm(ζ) with φ_l(ζ) = Σ_{j<l} (1/(l−j)) ζ^{n_j} e_j. So the density is φ_l φ_l\*. Since l ≥ 2, φ_l is never 0. So the rank is exactly one. The circles are disjoint because r_2 < r_3 < ….

**B2. Lower bound.** For j < l we have ρ_l^{n_j} ≥ r_l^{n_j} ≥ 3/4. So with the same function f_0 as in the paper

  ∫(dμ_ρ f_0, f_0) = (1/d) Σ_l (Σ_{j<l} ρ_l^{n_j}/(l−j))² ≥ (9/(16d)) Σ_{l=2}^d H_{l−1}² ≥ c log² d.

The constant is the same as before, and f_0 does not depend on ρ.

**B3. Upper bound for the conjugate measure.** The coefficient of ζ^p in Σ_{j<l} (1/(l−j)) ζ^{n_j} f_j(ρ_l ζ) is Σ_{j<l, n_j≤p} (1/(l−j)) ρ_l^{p−n_j} f̂_j(p−n_j). So C(μ̄_ρ) ≤ sup_p ‖M_p(ρ)‖², where M_p(ρ) has the entries ρ_l^{p−n_j}/(l−j) for j < l, n_j ≤ p. Row l contains only the radius ρ_l. So it does no harm to choose the radii independently. Let k ≤ d be the largest index with n_k ≤ p.

- Rows l > k: only j ≤ k occur, and the entries are between 0 and 1/(l−j). By (2.4) this part has norm at most π, for all radii.
- Rows 2 ≤ l ≤ k: only j ≤ k−1 occur, so p − n_j ≥ n_k − n_{k−1} ≥ (15/16) n_k. Also 1 − ρ_l ≥ (1/2) 16^{1−l}. So ρ_l^{p−n_j} ≤ exp(−(15/16)·4·16^{k−1}·(1/2)·16^{1−l}) = exp(−(15/8) 16^{k−l}). The squared Hilbert-Schmidt norm of this part is at most (π²/6) Σ_{s≥0} exp(−(15/4) 16^s) < 0.039. (With the old radii it was 10^{-3}.)

The two parts have different rows. So ‖M_p(ρ)‖² ≤ π² + 0.039 < 9.91 < 10. Hence C(μ̄_ρ) < 10 for all ρ. This is again the constant 10 of Theorem 5(b).

**B4. The annuli are disjoint.** On A_l we have 1 − |z| ≥ (1/2) 16^{1−l} = 8·16^{−l}. On A_{l+1} we have 1 − |z| ≤ 16^{−l}.

**B5. From circles to annuli.** In polar coordinates dA = 2ρ dρ dm(ζ), z = ρζ. The area of A_l is b_l² − r_l² = δ_l (1 − (3/4) δ_l). Put c_l = 1/A(A_l). Then 16^{l−1} ≤ c_l ≤ 1.05·16^{l−1}, and on A_l we have c_l dA = dσ_l(ρ) dm(ζ) with a probability measure σ_l on [r_l, b_l]. Let μ' be the measure with

  ∫(dμ' f, f) = Σ_l c_l ∫_{A_l} |Σ_{j<l} (1/(l−j)) (z/|z|)^{−n_j} f_j(z)|² dA(z).

If we integrate first over ζ and then over the radii, we see that ∫(dμ' f, f) is the average of ∫(dμ_ρ f, f) over ρ, with the product of the laws σ_2,…,σ_d. The same is true for the conjugate measures. Therefore

- ∫(dμ̄' f, f) ≤ sup_ρ C(μ̄_ρ) ‖f‖² ≤ 10 ‖f‖²: the upper bound survives, because an average of numbers ≤ 10‖f‖² is ≤ 10‖f‖²;
- ∫(dμ' f_0, f_0) ≥ c log² d: the lower bound survives, because the same f_0 works for every ρ.

*Normalization.* The multiple of the area must depend on l. It has to be about 16^{l−1}, so that every annulus gets a mass of about 1. One common multiple for all annuli would not work. If c_l is changed by factors between two positive constants, only the final constants change.

**B6. Rank with respect to area.** The density of μ' with respect to dA is c_l φ_l(z/|z|) φ_l(z/|z|)\* on A_l, which has rank one, and it is 0 outside of the annuli. The same is true with respect to (1 − |z|²) dA.

**B7. The loss.** By (1.1) and ‖B̄‖ = ‖B‖ we have Int(μ') = Int(μ̄') ≤ C·C(μ̄') ≤ C, and C(μ') ≥ c log² d. So the box condition loses the factor c log² d also for measures with a density of rank one with respect to area. The four sentences are correct up to here.

**B8. The sentence about [Ry2, Section 1].** The text after Theorem 1.3 of [Ry2] is: "Note that Theorem 1.3 asserts a smaller estimate of dimensional growth than Proposition 1.2. It may still be that Theorem 1.3 is sharp for measures with rank one-valued density function." In [Ry2] the *norm* of the embedding is used, and the quotient has to be read for measures of intensity one, as in Corollary 1.4 there. So (log N)^{1/2} there is the factor log d here, and log N there is log² d here. So it is fair to say that it was left open there whether the loss is smaller for densities of rank one. The current public preprint version is still version 1 and has the same sentence. According to the publisher's extract, the corrigendum is about the proof of Lemma 4.5. I did not see the printed article.

**B9. A point that the authors should know.** The quoted sentence can be read in two ways.

1. *Wide reading:* all measures with a density of rank one. Then μ' of B5 gives the answer. But in this reading the answer also follows at once from [Ry2, Proposition 1.2]. Take the measure μ from there, cut off near the unit circle, so that it lives on {|z| ≤ 1−h}. If h is small, this changes C(·) as little as we like. Cut {|z| ≤ 1−h/2} into cells E of very small diameter. Write μ(E) = Σ_i λ_i e_i e_i\*, cut E into d pieces of equal area, and spread λ_i e_i e_i\* over the piece with number i. The new measure has a density of rank at most one. On {|z| ≤ 1−h/2} the unit ball of H²(C^d) is bounded and equicontinuous. So C(·) changes as little as we like, and Int(·) grows at most by the factor 2.
2. *Narrow reading:* measures φφ\*(1−|z|²) dA with an **analytic** φ. This is the form in [Ry2, Theorem 1.3], and the abstract of [Ry2] and the text after the quoted sentence stress this form. The measure μ' is not of this form. Its density is 0 on open sets, for example near z = 0, so an analytic φ would be 0 everywhere. So Remark 6.1 does not decide the narrow question, and a reader could think that it does.

The sentence in our paper is true and fair. But I recommend a clause that says this, or the stronger example of Section 6, which answers the question in both readings.

**Conclusion.** **VALID**, with a recommended better wording.

## 4. Item (C): Remark 6.2

**C1. ‖φ‖ ≤ π.** φ(z) = Δ(z) Γ Δ(z) with Δ(z) = diag(z^{n_1},…,z^{n_d}) and Γ = (1/(j−k))_{j≠k}. Hilbert's inequality says ‖Γ‖ ≤ π. (One can see it directly: the entries 1/(j−k) are the Fourier coefficients of the function Σ_{m≠0} e^{imθ}/m = i(π−θ), 0 < θ < 2π, and this function is bounded by π.) Since ‖Δ(z)‖ ≤ 1 for |z| ≤ 1, we get ‖φ(z)‖ ≤ π for |z| ≤ 1.

**C2. Formula (7.3).** Direct check: ∫|z|^{2s−2} dv = 4∫_0^1 r^{2s−1} log(1/r) dr = 1/s² for s ≥ 1. So for f = Σ z^s x_s we get ∫|f'|² dv = Σ_{s≥1} |x_s|² = ‖f‖² − |f(0)|².

**C3. Upper bound.** φ' is a polynomial and v(D) = 1, so ν is a matrix measure. We have (dν f, f) = (φ'\*φ' f, f) dv = |φ' f|² dv. By the product rule φ'f = (φf)' − φf'. In L²(dv): ‖(φf)'‖ ≤ ‖φf‖_{H²} ≤ π‖f‖ by C2 and C1, and ‖φf'‖ ≤ π‖f'‖ ≤ π‖f‖. So ‖φ'f‖ ≤ 2π‖f‖, and ∫(dν f, f) ≤ 4π²‖f‖². By Section 2.1 polynomials f are enough. So C(ν) ≤ 4π² (about 39.5).

**C4. The conjugate measure.** By (B x̄, x̄) = (B̄x, x), see the proof of Theorem 5(a), we have (dν̄ f, f) = (dν f̄, f̄) = |φ' f̄|² dv. So ∫(dν̄ f, f) = ∫|φ' f̄|² dv.

**C5. The j-th coordinate.** Let f = d^{−1/2}(z^{n_1},…,z^{n_d}), so ‖f‖ = 1. Then (φ' f̄)_j = d^{−1/2} Σ_{k≠j} ((n_j+n_k)/(j−k)) z^{n_j+n_k−1} z̄^{n_k} = d^{−1/2} z^{n_j−1} Σ_{k≠j} ((n_j+n_k)/(j−k)) |z|^{2n_k}. This is the formula in the remark.

**C6. Lower bound on 1 − 2/n_j ≤ |z| ≤ 1 − 1/n_j, 2 ≤ j ≤ d.** Here n_j ≥ 64.

- k < j: (n_j+n_k)|z|^{2n_k} ≥ n_j (1 − 2/n_j)^{2n_k} ≥ n_j (1 − 4n_k/n_j) ≥ (3/4) n_j, because (1−x)^m ≥ 1 − mx and n_k ≤ n_j/16. We divide by j − k > 0 and add up: the sum of the terms k < j is at least (3/4) n_j H_{j−1}.
- k > j: n_j + n_k ≤ 2n_k, |j − k| ≥ 1 and |z|^{2n_k} ≤ exp(−2n_k/n_j). The sum of the moduli is at most n_j Σ_{i≥1} 2·16^i exp(−2·16^i) < 10^{−12} n_j. So the claimed n_j/100 is very generous.
- The factor |z|^{n_j−1} ≥ (1 − 2/n_j)^{n_j} ≥ (1 − 2/64)^{64} > 1/8. **The remark does not mention this estimate.** It is needed, because the factor is in the displayed formula. It is easy.

Since H_{j−1} ≥ 1, the modulus of the j-th coordinate is at least (1/8)(3/4 − 1/100) d^{−1/2} n_j H_{j−1}.

**C7. The v-measure of the annulus.** On it log(1/|z|) ≥ 1 − |z| ≥ 1/n_j, and its area is (1/n_j)(2 − 3/n_j). So the v-measure is at least (2/n_j²)(2 − 3/64) ≥ 2/n_j². (The true size is about 6/n_j².)

**C8. Sum.** |φ' f̄|² is the sum of the squares of the coordinates. For coordinate j we use only the annulus with number j. (The annuli need not be disjoint for this.) So ∫(dν̄ f, f) ≥ (c/d) Σ_{j=2}^d H_{j−1}² ≥ c log² d, because H_{j−1} ≥ log j.

**C9. Conclusion for μ = ν̄.** μ̄ = ν, so C(μ̄) ≤ 4π², and C(μ^∨) = C(μ̄) by Theorem 5(a). Also C(μ) = C(ν̄) ≥ c log² d. This is the property in (b) with 4π² in the place of 10.

**C10. The first sentence and [Ry1].** I compared it with [Ry1], arXiv version 4. (In the text file the bars are lost. In the PDF one sees that (8) has f(z) and (5') has f(z̄).)

- Corollary 1.11 of [Ry1] is about the measure (Dφ)\*(Dφ)(1−|z|²) dA with Dφ = zφ' + φ and a bounded analytic φ. The analytic embedding is bounded and the antianalytic one is not. So this measure plays the role of ν in our remark, and μ = ν̄.
- Its proof of the upper bound is the product rule for D and the boundedness of φ. This is C3.
- Its lower bound uses Proposition 1.6 and Theorem 1.4. In Section 5.2 the function is diag(z^k) A diag(z^l) with a scalar matrix A, and ‖φ‖ = ‖A‖. The operator there is at least as large as the Schur product S_B(A), B = ((1+m)/(1+m+n))^α. The matrix A is not explicit; Bennett's criterion is used.
- Now take α = 1 and let A be Hilbert's matrix 1/(j−k) at the places (n_j, n_k), and 0 elsewhere. Then φ is the function of our remark. For k < j we have B ≥ 16/17, and for k > j we have B ≤ (5/4)16^{j−k}. The vector d^{−1/2}(1,…,1) shows ‖S_B(A)‖² ≥ (1/d) Σ_{j≥2} ((16/17 − 1/12) H_{j−1})² ≥ c log² d. Theorem 1.4 of [Ry1] (which I used as stated) then gives the lower bound c log² d for the antianalytic embedding.

So the description is fair. The sentence in Section 1.3 of our paper, that the order log² d is not stated in [Ry1] but can be obtained from the proof there, is also fair: I found no statement about finite dimensions or about growth in [Ry1]. The differences are small: φ' and dv in the place of Dφ and (1−|z|²) dA, an explicit matrix, and a direct proof of the lower bound.

**Conclusion.** **VALID.**

## 5. Small imprecisions, with old and new wording

None of these changes is needed for the truth of the statements. I checked that every old wording occurs exactly once in the file. I also checked, on a private copy outside the repository, that the new text compiles without errors and without overfull lines.

**(A-i)** The integral in two variables is not written anywhere in the paper; (1.3) is for one variable.

Old:
```latex
here $J_\nu^*$ is defined by the integral, as in \eqref{eq:adj}.
```
New:
```latex
here $J_\nu^*$ is defined by the integral $(J_\nu^*g)(\zeta,\omega)=\int\frac{g(z,w)\,d\nu(z,w)}{(1-\bar z\zeta)(1-\bar w\omega)}$, as in \eqref{eq:adj}.
```

**(A-ii)** It is not said that the test is used with I = J = T.

Old:
```latex
Then $\nu_s(\D^2)=(J_{\nu_s}^*\one_{\D^2})(0,0)\le\nu_s(\D^2)^{1/2}$, so $\nu_s(\D^2)\le1$, and $\nu=\sum_s2^{-s}\nu_s$ is finite.
```
New:
```latex
The condition with $I=J=\T$ gives $\nu_s(\D^2)=(J_{\nu_s}^*\one_{\D^2})(0,0)\le\|J_{\nu_s}^*\one_{\D^2}\|\le\nu_s(\D^2)^{1/2}$, so $\nu_s(\D^2)\le1$, and $\nu=\sum_s2^{-s}\nu_s$ is finite.
```

**(A-iii)** The first inequality in the display needs J\*_ν 1_R = Σ 2^{-s} J\*_{ν_s} 1_R (step A6).

Old:
```latex
For $R=Q_I\times Q_J$ the Cauchy--Schwarz inequality gives
```
New:
```latex
Let $R=Q_I\times Q_J$. As $\nu$ is finite, $J_\nu^*\one_R=\sum_s2^{-s}J_{\nu_s}^*\one_R$ pointwise, and this series converges in $H^2(\D^2)$. So the Cauchy--Schwarz inequality gives
```

**(B-i)** "With other constants" can be "with the same constants". The normalization of the area is not given. "Densities of rank one" should say with respect to which measure.

Old:
```latex
The estimates in the proof of (b) hold, with other constants, for every radius in $[r_l,\frac12(1+r_l)]$ in the place of $r_l$; so one can replace the circles by these annuli, which are disjoint, and arc length by multiples of the area measure. Hence the loss $\log^2d$ occurs also for densities of rank one.
```
New:
```latex
The estimates in the proof of (b) hold, with the same constants, if for each $l$ the radius $r_l$ is replaced by any radius in $[r_l,\frac12(1+r_l)]$. These annuli are disjoint. So one can replace arc length on the $l$-th circle by the area measure on the $l$-th annulus, multiplied by a constant such that its total mass is one, and $\zeta$ by $z/|z|$ in the factors $\zeta^{-n_j}$: the new measure is an average of measures with circles, so both estimates remain true. Hence the loss $\log^2d$ occurs also for densities of rank one with respect to the area measure.
```

**(B-ii)** The words "it" and "them" are hard to follow, and the special form in [Ry2] should be mentioned (step B9).

Old:
```latex
In \cite[Section~1]{Ry2} it was left open whether it is smaller for them.
```
New (shortest version):
```latex
In \cite[Section~1]{Ry2} it was left open whether the loss is smaller for densities of rank one. (The measures there have a density $\phi\phi^*$ with an analytic function $\phi$ with respect to the area measure with the weight $1-|z|^2$; our measure does not have this special form.)
```
Or use the stronger text of Section 6.

**(C-i)** "Hilbert's matrix" is the name of (1/(p+q−1)) in Section 2.3. Here it is (1/(j−k)). The small differences to [Ry1] could be named.

Old:
```latex
With Hilbert's matrix and lacunary exponents the proof of \cite[Corollary~1.11]{Ry1} gives another explicit measure with the property in (b), with a larger constant.
```
New:
```latex
With the matrix of Hilbert's inequality and lacunary exponents the proof of \cite[Corollary~1.11]{Ry1} gives, after small changes, another explicit measure with the property in (b), with a larger constant. (In \cite{Ry1} one has $z\phi'+\phi$ and $1-|z|^2$ in the place of $\phi'$ and $2\log\frac1{|z|}$, the matrix is not explicit, and the lower bound is deduced from \cite[Theorem~1.4]{Ry1}; here we check it directly.)
```

**(C-ii)** The step from the matrix to φ is not explained.

Old:
```latex
The matrix $(\frac1{j-k})_{j\ne k}$ has norm at most $\pi$ by Hilbert's inequality, so $\|\phi\|\le\pi$ on $\D$.
```
New:
```latex
The matrix $\Gamma=(\frac1{j-k})_{j\ne k}$ has norm at most $\pi$ by Hilbert's inequality, and $\phi(z)=\Delta(z)\Gamma\Delta(z)$ with $\Delta(z)=\operatorname{diag}(z^{n_1},\dots,z^{n_d})$; so $\|\phi\|\le\pi$ on $\D$.
```

**(C-iii)** The factor |z|^{n_j−1} is not estimated (step C6). I would make this change in any case.

Old:
```latex
with a sum of at most $\frac1{100}n_j$. The $v$-measure
```
New:
```latex
with a sum of at most $\frac1{100}n_j$. Moreover $|z|^{n_j-1}\ge(1-\frac2{n_j})^{n_j}\ge\frac18$, because $n_j\ge64$. The $v$-measure
```

## 6. Offer: a rank one example with an analytic function φ

This part goes beyond the question. It is my own addition, and nobody else has read it. One quick search did not show it in print, but this is not a literature check. It would answer the question of [Ry2] also in the narrow reading of B9: in [Ry2, Theorem 1.3] one could write log N in the place of (log N)^{1/2}, with a measure of the same form. The idea is to add up the rows of the example with separated frequencies.

Text that could replace the last sentence of Remark 6.1:
```latex
In \cite[Section~1]{Ry2} it was left open whether the loss is smaller for densities of rank one. The measures there have the density $\phi\phi^*$, with an analytic function $\phi$, with respect to $(1-|z|^2)\,dA$, where $dA$ is the area measure with $A(\D)=1$. The loss $\log^2d$ occurs also for measures of this form. To see this let $e_1,\dots,e_d$ be the standard basis of $\C^d$ and
\[
\phi(z)=\sum_{1\le j<l\le d}\frac{n_l}{l-j}\,z^{n_l+n_j}e_j,\qquad d\mu'=\phi\phi^*\,(1-|z|^2)\,dA .
\]
We use $\int|z|^{2a}(1-|z|^2)\,dA=\frac1{(a+1)(a+2)}$. With $f_0$ as in the proof of (b), the function $(f_0,\phi)=d^{-1/2}\sum_ln_l\bar z^{n_l}\sum_{j<l}\frac1{l-j}|z|^{2n_j}$ is a sum of orthogonal terms, one for each $l$. So
\[
C(\mu')\ge\int|(f_0,\phi)|^2(1-|z|^2)\,dA=\frac1d\sum_{l=2}^d\ \sum_{i,j<l}\frac{n_l^2}{(l-i)(l-j)(a_{ij}+1)(a_{ij}+2)}\ge\frac7{10d}\sum_{l=2}^dH_{l-1}^2\ge c\log^2d,
\]
where $a_{ij}=n_l+n_i+n_j$, because $a_{ij}+2\le\frac{37}{32}n_l$. On the other hand $(d\ovl{\mu'}f,f)=|g|^2(1-|z|^2)\,dA$ with $g=\sum_ln_lz^{n_l}F_l$ and $F_l=\sum_{j<l}\frac1{l-j}z^{n_j}f_j$. As $\sum_{l:\,n_l\le q}n_l\le\frac{16}{15}q$, the Cauchy--Schwarz inequality gives
\[
\int|g|^2(1-|z|^2)\,dA\le\sum_{q\ge1}\frac1{q^2}\Bigl|\sum_{l:\,n_l\le q}n_l\hat F_l(q-n_l)\Bigr|^2\le\frac{16}{15}\sum_{p\ge0}\sum_{l=2}^d\frac{n_l}{n_l+p}\,|\hat F_l(p)|^2 .
\]
Fix $p$, let $k$ be as in the proof of (b), and let $S_p=\sum_{j:\,n_j\le p}|\hat f_j(p-n_j)|^2$, so $\sum_pS_p=\|f\|^2$. The terms with $l>k$ have a sum of at most $\pi^2S_p$ by \eqref{eq:hilbert}, and the terms with $l\le k$ one of at most $\sum_{l\le k}16^{l-k}\,\frac{\pi^2}6S_p\le2S_p$. So $C(\ovl{\mu'})\le\frac{16}{15}(\pi^2+2)<13$ and $\Int(\mu')\le C$.
```

If this text is used, the sentences about the annuli could be left out, and the place in Section 1.3 where the measure of [Ry2, Theorem 1.3] is described could point to it.

Check of the numbers: (32/37)² = 0.748 ≥ 7/10. (16/15)(π²/6) = 1.755 ≤ 2. (16/15)(π²+2) = 12.66. Terms with different l have different angular frequencies, so they are orthogonal. If n_k ≤ p, then n_l/(n_l+p) ≤ n_l/n_k = 16^{l−k}. If no n_j is ≤ p, then all F̂_l(p) are 0.

## 7. Numerical evidence (in addition to the proofs)

Small scripts, one core, low priority. They are in `code_second_check/` (`check_A.py`, `check_B.py`, `check_C.py`, `check_analytic.py`, `check_analytic2.py`). For (B) and (C) the different Fourier modes separate, so C(·) is a maximum of norms of finite matrices. I compared these formulas with a direct integration on a grid for d = 3 for (B) and (C); all printed digits agree.

- **(A)** 20 random families of 5 measures with 7 atoms on D², scaled so that the test holds with constant one. For ν = Σ 2^{-s}ν_s the largest value of ‖J\*_ν 1_R‖²/ν(R) was 0.53 (must be ≤ 1), the largest mass was 0.72 (must be ≤ 1), and C_2(ν) ≥ 2^{-s}C_2(ν_s) held always.
- **(B), circles.** Random and extreme radii in [r_l, (1+r_l)/2], d = 2, 3, 5, 8, 12, 16, 20. The largest C(μ̄_ρ) was 2.94 (bound 10). The lower bound with f_0 was always at least 1.06 times (9/(16d)) ΣH². C(μ_ρ) was at least 0.80 log² d.
- **(B), annuli with normalized area.** d = 2, 5, 10, 20, 40: C(μ̄') = 1.00, 1.69, 2.29, 2.86, 3.41. The value at f_0 was 0.34, 1.76, 3.78, 6.68, 10.52, which is between 0.68 and 0.77 times log² d.
- **(C)** d = 20: the modulus of the j-th coordinate divided by d^{−1/2} n_j H_{j−1} is between 0.111 and 0.362 on the annuli. The sum of the moduli for k > j is at most 2.2·10^{−13} n_j. The v-measure times n_j² is between 5.92 and 6.00. C(ν) = 4.05 for d = 20 and 4.95 for d = 80 (bound 39.48). The value of ∫(dν̄ f, f) is between 0.82 and 1.21 times log² d for d = 2,…,80.
- **(C10)** ‖Γ‖ stays below π, and ‖S_B(A)‖/log d is between 0.92 and 1.36 for d = 2,…,80.
- **Section 6.** The value at f_0 is between 0.73 and 0.82 times log² d for d = 2,…,80. C(μ̄') is about 0.85, 1.17, 1.53, 1.74 for d = 2, 3, 4, 5 (bound 13). Here the modes do not separate. I used polynomials of degree up to 1.3·10^6, so these four numbers are approximations from below. A bound from above, taken from the middle of the proof, stays below 5.4 for d ≤ 160.

## 8. What I opened and what I did not open

Opened:
- `main.tex` (all lines), and `main.pdf` only to compare the numbers of the remarks and formulas;
- `/tmp/pa2_n010/lit/1608.06728.txt`, lines 1-240 and a word search, and page 3 of the PDF of the same paper;
- `/tmp/pa2_n010/lit/1604.05505.txt`, lines 1-470, 600-870, 1130-1310 and a word search, and pages 4, 7, 21 of the PDF of the same paper;
- the public preprint pages of these two papers, and a web search for the corrigendum of [Ry2] and for densities of rank one;
- my own scripts and my own test copy of the source in `/tmp/ref_oce_work/`.

Seen only as names in a directory listing: the first entries of `/tmp/merge4_operator-carleson-embedding/`, and the list of files in the literature folder.

Not opened: every other file in the folder of the paper (the audit files, the status file, the revision file and the code folders), everything in `targets/` and `problems/`, and everything else in `/tmp/merge4_operator-carleson-embedding/`. I changed nothing in the repository and ran no git command.

Used as stated, not checked: Theorem 7 of the paper for (A), and Theorem 1.4 of [Ry1] for the comparison in C10. Not seen: the printed versions of [Ry1] and [Ry2] and the full text of the corrigendum.
