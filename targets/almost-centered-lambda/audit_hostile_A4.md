Curated by Paata Ivanisvili

# Hostile audit of `constructor_A4.md` (N029, question (b) for bodies other than balls)

Audited file: `constructor_A4.md`, md5 ea1641d0172aafbf69b53a937e2ee4a0 (checked). Tuesday 22 December 2026, 04:44–@@END@@ PT.
Read: `constructor_A4.md`, `MAIN_READY_A4.txt`, `constructor_A.md` (for the lower bound), `AUDIT.md` of this target (record of the first two files), the sheets N029 and N023, `AUDIT.md` of `centered-lerner-inequality`. Not opened before this verdict: every `blind_*` file of the target (also `blind_statements_A4.md`, of which I only checked the md5), `constructor_A3.md`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Proposition 3(a) (existence of the limit at every point, every K) | **VALID** |
| Lemma 4 and Proposition 3(b) (∂K ∈ C³: M_λ(F^θ) ≤ (1+Cλ²)F̂^θ) | **VALID** |
| (6.1), (6.2) and Proposition 3(c) (polytopes, λ² log(1/λ)) | **VALID** |
| Theorem 1 (C³, p > p_0(K): order λ² exactly) | **VALID** |
| Theorem 2 (polytopes, p > p_0(K): between λ² and λ² log(2/λ)) | **VALID** |
| Table: order 1 for p < p_0(K); between λ² and λ at p = p_0(K) < ∞ | **VALID**, but both use the theorem of N023 (fix W2) |

I found no gap in the proofs. Two fixes of wording are required for the sheet (Section 5: W1, W2); neither changes a proof. Novelty: new as far as I can tell (Section 6).

## 2. The proof, checked line by line

*Definition.* The source (arXiv:1602.05895, Section 1.1) takes the supremum over bodies S with λS ∋ x. For S = a+rK this is ‖x−a‖_K ≤ λr, as in the file.

**Proposition 3(a).** F_ε = F∗φ_ε satisfies A_rF_ε = (A_rF)∗φ_ε ≤ F_ε everywhere. With the covariance of K normalized, Taylor's formula gives ΔF_ε ≤ 0. For radial φ_ε the functions F_ε increase to the superharmonic representative F̃ as ε ↓ 0. A_rF ≤ F̃ at every point follows from L¹_loc convergence, and liminf_{r→0}A_rF ≥ F̃ from lower semicontinuity. Correct for every K; no Harnack inequality is used or needed.

**Lemma 4.** (1) K_t = K_s+(t−s)(v+λK) and 0 ∈ v+λK, so the bodies increase. (2) ∂K_t moves with normal speed ⟨v,ν⟩+λh_K(ν) = τ ≥ 0, so (4.2) holds. (3) ∫_{K_0}(F−a) ≤ 0 is A_{1−λ}F(0) ≤ F̂(0). (4) For L = tv+ϱK, d ∈ C³ near ∂L inside L (standard: the distance function is as smooth as the boundary for C^k, k ≥ 2), ξ = y−d∇d, ν = −∇d and h_L(ν) = ⟨ξ,ν⟩; I recomputed the formula for T. T ∈ C² with norm ≤ Cλ, T ≥ 0. (5) Ψ = dTχ(d) vanishes on ∂L with inward derivative T, so Green's formula gives ΔΨ = τ dS|_{∂L}+1_LΔΨ: the density is exactly τ. (6) Sign: ∫(F−a)d(ΔΨ_t) = ∫Ψ_tΔF = −∫Ψ_tdμ ≤ 0. (7) The passage from F_ε to F uses only F_ε(0) ↑ F̂(0) < ∞ and L¹_loc convergence. Correct.

**Proposition 3(b).** The elementary inequality holds: the difference is positive for z ≠ 0 by strict concavity, of order z² at 0 and of order z at ∞. ζ ≤ 2, Q ≥ ζ²/(1+ζ), and for m > 1: m−1 ≤ Cλ(mζ+m−1), so m−1 ≤ 4Cλζ. Maximizing 4Cλζ−(c_θ/3)ζ² gives 12C²λ²/c_θ. Correct. Since c_θ is comparable to θ(1−θ) and λ_0 does not depend on θ, the constant is O(1/(1−θ)).

**Proposition 3(c).** (1) The number κ: for H ≠ H' with L∩{ρ_H = ρ_{H'} = 0} ≠ ∅ this set is a face in E_L, and Hoffman's bound applies because y ∈ L violates only the two inequalities ρ_H ≤ 0, ρ_{H'} ≤ 0. If both are ≤ κD, then max(ρ_H,ρ_{H'}) ≤ κC max(ρ_H,ρ_{H'}), so y ∈ E_L for small κ. (2) |∇Ψ| ≤ Cλ and |ΔΨ| ≤ Cλ/D: checked by differentiation. (3) No singular part on E_L: with a cut-off at distance δ from E_L the error is ≤ C·δ²·δ^{−1} → 0, because E_L has codimension 2. (4) (6.2): I recomputed Γ∗σ_t ≤ CΛλ log(1/λ) (region |e−ξ| ≥ 2Λλ: logarithm from the (n−2)-dimensional integral; the rest is O(Λλ) by scaling). σ_t has bounded potential, hence finite energy, so the domination principle applies. ∫F dϖ ≤ F̂(0) uses the Euclidean ball and superharmonicity only. (5) The final absorption with Λ = Λ(K,θ): correct, with Q ≤ ζ ≤ 2 and ∫D_t^{−2} over {D_t ≥ Λλ} ≤ C log(1/λ). For n = 2 the class 𝒮_K contains only constants.

**Section 7.** For p_1 > p_0(K), ε*_K(p_1,0) = 0 by the definition of the supremum, so almost fixed points f_j exist; no exact fixed point is needed. I checked: ∫_{Y_j}f_j^{p_1} ≤ Cδ_j^{p_1/2}; (i)–(iv) at x_j ∈ X_j∖Y_j; the bound ∫_{RK}|F_j−A_sF_j| ≤ C_φ(s²+√δ_j) (symmetry of A_s; F_j−A_sF_j+G_j ≥ 0); equicontinuity of A_sF_j in L¹; so (F_j) is totally bounded in L¹(RK). The limit satisfies A_sF ≤ F a.e. for all s and F̂(0) = lim A_sF(0) ≤ 1. F_j^θ → F^θ in L¹_loc, so (iv) passes to the limit with v_j → v ∈ λK. This contradicts Proposition 3, also if F = 0. The radii r_j may tend to 0 or ∞; this is harmless because of the normalization. In the conclusion the integral over X_j tends to 0. Correct.

**Lower bound.** Theorem 1 of `constructor_A.md`: I derived Lemma 1 (i)–(iv) and the parts (a), (b), (c) of the summation again. Correct; the constant c(n,p) does not depend on K.

## 3. The points of attack

(i) *From fixed points to all p > p_0(K).* Survives, see Section 2. If p_0(K) = ∞, the statements for p > p_0(K) are empty; see W1.
(ii) *Proposition 3(a) without a Harnack inequality.* Survives: only superharmonicity is used.
(iii) *C³, contact points of (1−λ)K and v+K.* At a contact point τ = 0. The proof never divides by τ; it needs only T ≥ 0 and T ∈ C². So thin lens-shaped gaps do no harm. (C^{2,1} is enough: then T ∈ C^{1,1}.) Test 2 below puts charges there.
(iv) *The logarithm for polytopes.* It is real for the local argument, see Section 4, A1, and Test 1. So it cannot be removed by a better choice of Ψ alone. Whether Theorem 2 needs it is open; the file says so.
(v) *Lower bound.* Checked again.
(vi) *Constants.* c = c(n,p); C depends on K, p through p_1 and θ = p_1/p. With p_1 = (p+p_0)/2 the proof gives, for ∂K ∈ C³, ε*_K(p,λ) ≤ C_K min(λ²/(p−p_0(K)), λ) for p_0(K) < p ≤ p_0(K)+1 and λ ≤ λ_0(K); this agrees with the order between λ² and λ at p = p_0(K).
(vii) *Numerics* (`code_audit_A4/`; floating point, evidence only).

1. `sweep_local.py`, plane, S² = sup (avg_{v+K}F−avg_{(1−λ)K}F)²/Var_{v+K}(F) over functions F harmonic in v+K. Disc: S²/λ² → 4.000. Square: S²/λ² = 6.3, 12.5, 20.6, 29.0 (v = (λ,0)) and 10.1, 20.0, 32.7, 46.0 (v = (λ,λ)) at λ = 10⁻¹, 10⁻², 10⁻³, 10⁻⁴: the increments per decade tend to a constant, that is, growth like log(1/λ). A finer discretization changes the values by at most 10⁻³ (tested for v = (λ,λ), λ = 10⁻², 10⁻³, 10⁻⁴).
2. `lemma4_charges.py`: the same supremum over superharmonic F (harmonic polynomials plus about 380 non-negative charges at distances λ/4,…,4λ from the boundary, many next to the contact point, and inside). Body x⁴+y⁴ ≤ 1: 4.56, 4.81, 5.02, 5.16 (axis) and 6.05, 6.41, 6.69, 6.86 (diagonal) at λ = 0.1, 0.05, 0.025, 0.0125, with decreasing increments; the charges add nothing. Square: 6.3, 7.8, 9.6, 11.6 and 10.2, 12.5, 15.4, 18.6, with increments that do not decrease. (A first version with another solver had not converged and was discarded.)
3. `prop3_and_p0.py` (A), ball of ℝ³, F = min(1,1/|x|), which has a kink: sup(M_λ(F^θ)/F^θ−1)/λ² (over a finite set of x and r) at λ = 0.1, 0.03, 0.01, 0.003 is 2.1, 2.4, 2.5, 2.5 (θ = 0.5); 5.1, 9.0, 9.9, 10.0 (θ = 0.8); 7.5, 21, 40, 47 (θ = 0.95); for θ = 1 it is 8.4, 27, 75, 249, that is, of order 1/λ. This is what (b) and the constant O(1/(1−θ)) predict.
4. `prop3_and_p0.py` (B), λ = 0, interval and square: here p_0 = ∞ (Zbarsky). The critical powers |x|^{−n/p} have a gain for every tested p ≤ 64; it decreases with p (factors 1.0066 and 1.0003 at p = 64). This is consistent with p_0 = ∞ but does not test it: a test function only bounds the best constant from above.
5. `cube_supersolution.py`, `cube_refine.py`, cube in ℝ³: |x|^{−β} satisfies A_rF ≤ F for all tested directions and radii if β ≤ 0.62, and fails for β ≥ 0.64 (worst case: the diagonal, r ≈ 0.64|x|). So numerically p_0(cube) ≤ 4.9, and Theorem 2 is not empty for the cube. For f = (1+|x|²)^{−α/2} the ratio sup(M_λf/f−1)/λ² stays bounded: 2.1, 2.0, 1.9, 1.9 (α = 0.3) and 4.7, 9.6, 4.5, 4.5 (α = 0.5). The value 9.6 at λ = 0.03 is not a quadrature error: it comes from radii r ≈ 0.62(1+|x|²)^{1/2}, where the average for λ = 0 is smaller than f only by the factor 1−0.007.

## 4. Additions of the auditor (not checked by a second reader)

**A1. The logarithm is sharp for the sweeping argument of Section 6 of the file.** The argument with Ψ uses only that F is superharmonic near v+K and that A_{1−λ}F(0) ≤ F(0). (Global superharmonicity enters only in (6.2), for the part at distance ≤ Λλ from the edges; in the following example ½ ≤ F ≤ 3/2 near v+K, so that part is harmless.) *Let K be a polytope, n ≥ 2, 0 < θ < 1. For small λ and every v with ‖v‖_K = λ there is a function F, harmonic near v+K, with ½ ≤ F ≤ 3/2 on v+K, A_{1−λ}F(0) = F(0) = 1 and A_1(F^θ)(v) ≥ 1+cλ² log(1/λ).*
Proof. Let H_1 be a facet of K that contains v/λ, G a face of dimension n−2 of v+K contained in v+H_1, and H_2 the other facet at G. The layer (v+K)∖(1−λ)K has thickness τ_1 = 2λh_K(ν_1) at the first facet and τ_2 ∈ [0,Cλ] at the second. Let ζ be a complex coordinate in the plane orthogonal to G, equal to 0 on G; the image of v+K lies in a wedge with sides in the directions φ_1, φ_2, |φ_1−φ_2| ∈ (0,π). Let ζ_λ be the point with |ζ_λ| = λ on the bisector of the complementary wedge, and D = Re[e^{iγ}/(ζ−ζ_λ)], which is harmonic near v+K. Then
∫_{layer}D = (τ_1cos(γ−φ_1)+τ_2cos(γ−φ_2))|G|log(1/λ)+O(λ), ∫_{v+K}D² ≤ C log(1/λ), D(0) = O(1), A_{1−λ}D(0) = O(1).
The maximum over γ of the bracket is |τ_1e^{iφ_1}+τ_2e^{iφ_2}| ≥ τ_1|sin(φ_1−φ_2)| ≥ cλ; take this γ. K is not a ball, so there is a harmonic polynomial q with q(0) = 0 and mean 1 over K, which we may take homogeneous (the converse of the mean value theorem, Kuran). So with a suitable b = O(1) the function D̃ = D−D(0)+bq satisfies D̃(0) = 0 and A_{1−λ}D̃(0) = 0, and D̃ = D+O(1) on v+K. Let F = 1+ηD̃, η = c'λ, c' small; then |ηD̃| ≤ ½ and
A_1(F^θ)(v) ≥ 1+θη|K|^{−1}∫_{layer}D̃−Cη²|K|^{−1}∫_{v+K}D̃² ≥ 1+(c c'−C c'²)λ² log(1/λ)−Cλ² . ∎
This does not show that the logarithm is needed for F ∈ 𝒮_K or in Theorem 2: here F is controlled only near v+K.

**A2. Theorems 1 and 2 are not empty.** *Let n ≥ 3 and 0 < β < n−2. There is η > 0 such that p_0(K) ≤ n/β for every K that has a linear image between (1−η)B and (1+η)B.* Proof: we may assume that the covariance of K is a multiple of the identity. For r ≤ s_0|x|, Taylor's formula to order four gives A_r|·|^{−β}(x) ≤ (1−cr²/|x|²)|x|^{−β}. For r ≥ s_0|x| the averages over x+rK and x+rB differ by at most ω(η)|x|^{−β} with ω(η) → 0, because |·|^{−β} is locally integrable, and for the ball the average is ≤ (1−c(s_0))|x|^{−β}. So |x|^{−β} ∈ 𝒮_K, and min(1,|x|^{−β}) is a non-zero fixed point in L^p, p > n/β. ∎ This covers smooth bodies and polytopes close to a ball. For the cube only the numerical evidence of Test 5 is available.

**A3. The case p_0(K) = ∞, n ≥ 3.** The record of N023 lists as open whether α(K) = 0 can occur, and α(K) = 0 is equivalent to p_0(K) = ∞. *This happens if and only if 𝒮_K contains only constants.* Indeed, if α(K) = 0, the smallest fixed point v_K ≥ 1_K has a positive infimum c (two-sided bound v_K ≈ (1+‖x‖_K)^{−α}; in the record of N023 it is marked as read only, not verified twice). If c < 1, then (v_K−c)/(1−c) ∈ 𝒮_K is ≥ 1_K, so it is ≥ v_K, which gives v_K ≥ 1, a contradiction. So v_K = 1, and every F ∈ 𝒮_K is constant. (If F ≥ m on a small body, then F ≥ m everywhere.) The converse is clear.

## 5. Fixes

*Required (wording; sheet and summary).*
**W1.** Say that the statements for p > p_0(K) are empty if p_0(K) = ∞. This is the case for n ≤ 2, and for n ≥ 3 it is not excluded for every K. The table and the sentence "for smooth bodies the answer is now complete except at p = p_0(K)" should carry this condition, and also that the value of p_0(K) is not known for any K with p_0(K) > n/(n−2).
**W2.** Two entries of the table use N023, not only the definition of p_0(K): that the gain is positive for *every* p < p_0(K), and that it is 0 at p = p_0(K) (then M_λ ≤ (1+λ)ⁿM_0 gives the bound Cλ). Quote N023 for both.

*Optional.* **O1.** Add references for four standard facts that the file uses with the right hypotheses: d ∈ C³ near a C³ boundary (Gilbarg–Trudinger, Section 14.6), the regularized distance (Stein, *Singular Integrals*, Section VI.2), Hoffman's error bound, the domination principle. (I did not look these books up; the section numbers are from memory.) **O2.** §8, remark 4 uses (1+|x|²)^{−β/2} ∈ 𝒮_K. This needs a line: this function is |x|^{−β} convolved with a positive multiple of (1+|x|²)^{−(2n−β)/2}, and 𝒮_K is closed under such convolutions. **O3.** The lower constant is c(n,p), independent of K.

## 6. Literature and novelty

*Searched* (04:46–05:26 PT): arXiv API, "almost centered" with "maximal" in abstracts: only the source (arXiv:1602.05895); three further queries on fixed points, lower bounds and superharmonic functions; the works citing the source (5) and Zbarsky's paper (2) in OpenAlex; two web searches. *Read:* Zbarsky, arXiv:1908.08487, complete (definitions of p_0(K), q_0(K); Theorems 1 and 3; nothing on λ > 0, and no statement that q_0(K) < ∞ for all K). First page and keyword search only: arXiv:2211.15147, 2210.00526, 2610.10247, 2610.35760; no statement on M_λ with a rate in λ found.
*Known:* the exponents p_0(K), q_0(K) and the superharmonicity of fixed points (Zbarsky; Korry for balls); Jensen's inequality for powers. *Verdict:* Lemma 4, Proposition 3(b), (c), Theorems 1 and 2: **new as far as I can tell**.

## 7. Wording accepted for the sheet

```latex
\emph{Question (b) for other bodies.} Let $K\subset\R^n$ be a centrally symmetric convex body, and let $p_0(K)\in(1,\infty]$ be the supremum of the exponents $p$ for which
$\varepsilon^*_K(n,p,0)>0$, that is, for which the centered operator of $K$ has a gain (problem sheet N023: $p_0(K)=\infty$ for $n\le2$; for $n\ge3$ we have
$p_0(K)\ge\frac n{n-2}$, with equality for ellipsoids and strict inequality for example for cubes). \emph{For $p<p_0(K)$ the gain does not decay as $\lambda\to0$. Let $p>p_0(K)$.
If the boundary of $K$ is of class $C^3$, then $c\lambda^2\le\varepsilon^*_K(n,p,\lambda)\le C\lambda^2$ for $0<\lambda\le1$. If $K$ is a polytope, then
$c\lambda^2\le\varepsilon^*_K(n,p,\lambda)\le C\lambda^2\log\frac2\lambda$. Here $c>0$ depends only on $n$ and $p$, and $C$ depends only on $K$ and $p$.} For $p=p_0(K)<\infty$, and for all
other bodies and $p\ge p_0(K)$, the gain lies between multiples of $\lambda^2$ and $\lambda$. For $n\ge3$ we do not know $p_0(K)$ unless it is equal to $\frac n{n-2}$, and we do not know
whether $p_0(K)=\infty$ is possible; in that case the statement for $p>p_0(K)$ is empty.
```
The idea of the proof in Section 12 of the file is accurate and can be used. *Still open:* whether the logarithm is necessary for polytopes; the order for p > p_0(K) and bodies that are neither of class C³ nor polytopes; the order at p = p_0(K).
