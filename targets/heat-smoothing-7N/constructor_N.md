Curated by Paata Ivanisvili

# N213, constructor A, second text: criterion (D) of the sheet is false for every p > 2, and weights of degree O(k) do not exist for general |f|, 2 < p < 4

Problem: N213 (heat smoothing conjecture of Mendel and Naor, real-valued case). Folder `targets/heat-smoothing-7N/` (written in `targets/heat-smoothing-7/`).
Times (PT): found Wednesday 30 December 2026, 05:05; checked numerically 05:10; this text 05:15.
**Corrected version, 30 December 2026, 06:37 PT:** the audited text (md5 f7928b057ec7ac9102f5ba5f8a0162f4) with the changes of Issues 1 to 6 of `audit_hostile_N.md`; no statement of a theorem was changed.

**Status: NEGATIVE RESULTS ON METHODS (complete proofs; hostile audit VALID WITH FIXES, blind reconstruction PROVED at level 1; see AUDIT.md).** The conjecture itself is neither proved nor refuted for any p > 2.
The proofs use one external result: the theorem of Heilman and Ivanisvili on exponents in (1,2) ([HI26], [HI26b] in the sheet; preprints; checked twice in this project according to the sheet).

## 1. Claims (self-contained)

> **Setting.** {−1,1}^n with the uniform probability measure, E its mean, w_S(x) = ∏_{j∈S}x_j, Δw_S = |S|w_S. P_j is the space of real functions of degree ≤ j (span of w_S, |S| ≤ j). A tail function of level D ≥ 1 is a real function orthogonal to P_{D−1}.
> For 0 < s ≤ 1 and R ≥ 0 put 𝔇_s(R) = Σ_{j=0}^{n−1} dist_{L²}(R, R^sP_j)², R^sP_j = {R^sg : g ∈ P_j}.
>
> **Theorem N1.** Let 2 < p < ∞. Then the supremum of 𝔇_{2/p}(R)/E RΔR over all n and all non-constant R ≥ 0 on {−1,1}^n is infinite. So inequality (D) of the sheet, item (vii)(a), is false for every p > 2.
>
> More precisely, let s ∈ (0,1), r = 2/(1+s) ∈ (1,2), and let F ≠ 0 be a tail function of level D. Then there is R ≥ 0 with
>   ‖R‖_2² ≤ ‖F‖_r^r,  E RΔR ≤ (r²/(4(r−1)))·‖F‖_r^{r−1}‖ΔF‖_r,  dist_{L²}(R, R^sP_j)² ≥ c_s‖F‖_r^r for all 0 ≤ j ≤ D−1,  c_s = 4^{−1−s}(1−2^{s−1})² > 0.
> Hence 𝔇_s(R)/E RΔR ≥ (4(r−1)c_s/r²)·D‖F‖_r/‖ΔF‖_r.
>
> **Theorem N2.** Let 1 < q < 2, q' = q/(q−1). For all c > 0 and C < ∞ there are n and V ≥ 0 on {−1,1}^n, V ≠ 0, such that with R = V^{q/2} and k = E RΔR/E R² > 0
>   |E VW| ≤ c‖V‖_q‖W‖_{q'} for every real function W of degree ≤ Ck.
> No sign condition on W is needed; in particular this holds for all sums of squares of functions of degree ≤ Ck/2.

Meaning of N2. For f ∈ T_d and p = 2q ∈ (2,4) a possible proof of the full rate was: find for V = |f|² a weight W = Σ|ψ_i|² of degree ≤ C·(p-energy of f) with E|f|²W ≥ c‖f‖_p²‖W‖_{q'}, and use that fψ_i is a tail function of level d − deg ψ_i in L².
N2 says that such weights do not exist for general |f|. (statement (***) in the working notes of Lines A and P.)

## 2. Claim ledger
- N1, N2: [proved], conditional only on the theorem quoted as (HI) below.
- Inequalities (2.1), (2.2) of the proof on random tail functions, n ≤ 8, p = 2.3, 3, 4, 6, 12, θ = 0.05, 0.25, 0.6: [numerical] 359 cases, smallest quotient dist²/bound 1.72, energy inequality never violated (`code_A/d_false_check.py`).
- Not tested numerically: an example with quotient 𝔇/E RΔR > 1. With the constants above it needs ‖ΔF‖_r ≤ δD‖F‖_r with small δ (for p = 4: δ < 0.008 with θ = 1/4 as in the proof, δ < 0.012 with the best θ), and the known examples have then a huge dimension. This explains why the tests quoted in the sheet (n ≤ 6 and one special family) found only quotients < 1.
- Entropy analogue (q → 1): [heuristic], not claimed.
- The conjecture for p > 2: [open].

## 3. External theorem

**(HI)** [HI26, Theorems 1 and 2; HI26b, Theorems 1.1 and 1.2; numbering as quoted in the sheet, section 2]. Let 1 < r < 2. For every δ > 0 there are n ≥ D ≥ 1 and a real tail function F ≠ 0 of level D on {−1,1}^n with ‖ΔF‖_r ≤ δD‖F‖_r.

## 4. Two elementary facts

E uΔv = ¼Σ_iE(u(x)−u(x^i))(v(x)−v(x^i)), where x^i is x with the i-th coordinate flipped. Let Φ_a(t) = sgn(t)|t|^a.

**(4.1)** For r > 1 and real a > b: (Φ_{r/2}(a)−Φ_{r/2}(b))² ≤ (r²/(4(r−1)))(a−b)(Φ_{r−1}(a)−Φ_{r−1}(b)).
*Proof.* The left side is ((r/2)∫_b^a|t|^{r/2−1}dt)² ≤ (r²/4)(a−b)∫_b^a|t|^{r−2}dt, and the last integral is (Φ_{r−1}(a)−Φ_{r−1}(b))/(r−1), because r−2 > −1. ∎

**(4.2)** If G: ℝ → [0,∞) satisfies |G(a)−G(b)| ≤ |Φ_{r/2}(a)−Φ_{r/2}(b)| for all a, b, then for every real F
  E G(F)ΔG(F) ≤ (r²/(4(r−1)))E Φ_{r−1}(F)ΔF ≤ (r²/(4(r−1)))‖F‖_r^{r−1}‖ΔF‖_r.
*Proof.* Apply (4.1) on every edge, then Hölder with ‖Φ_{r−1}(F)‖_{r/(r−1)} = ‖F‖_r^{r−1}. ∎

## 5. Proof of Theorem N1

Let s ∈ (0,1), r = 2/(1+s), θ ∈ (0,1), F ≠ 0 a tail function of level D. Replacing F by −F we may assume α := E F_+^r ≥ β := E F_−^r; α+β = ‖F‖_r^r. Put
  R = G(F), G(t) = t^{r/2} for t ≥ 0, G(t) = θ^{1/2}|t|^{r/2} for t < 0.
Then ‖R‖_2² = α+θβ ≤ ‖F‖_r^r. G satisfies the hypothesis of (4.2): for a, b of the same sign because θ ≤ 1, for opposite signs because |G(a)−G(b)| ≤ max(G(a),G(b)) ≤ |a|^{r/2}+|b|^{r/2} = |Φ_{r/2}(a)−Φ_{r/2}(b)|. This gives the bound for E RΔR.

*Distance.* R vanishes exactly where F = 0. Let v = F/R^s where F ≠ 0 and v = 0 elsewhere. For g ∈ P_j, j ≤ D−1, we have E v·R^sg = E Fg = 0. Note rs = 2−r and (r/2)(1−s) = r−1. Therefore
  E v² = E F²R^{−2s} = E F_+^{2−rs}+θ^{−s}E F_−^{2−rs} = α+θ^{−s}β ≤ θ^{−s}‖F‖_r^r,
  E vR = E F R^{1−s} = E F_+^r−θ^{(1−s)/2}E F_−^r = α−θ^{(1−s)/2}β ≥ α(1−θ^{(1−s)/2}) ≥ ½(1−θ^{(1−s)/2})‖F‖_r^r.
So for every g ∈ P_{D−1}: ‖R−R^sg‖_2 ≥ E v(R−R^sg)/‖v‖_2 = E vR/‖v‖_2, that is dist_{L²}(R,R^sP_j)² ≥ ¼θ^s(1−θ^{(1−s)/2})²‖F‖_r^r for 0 ≤ j ≤ D−1. With θ = 1/4 this is c_s‖F‖_r^r.   (Lower bounds: (2.1); energy: (2.2) in the ledger.)

*Conclusion.* D ≤ n, so 𝔇_s(R) ≥ D·c_s‖F‖_r^r. R is not constant: otherwise R ∈ R^sP_0, against the lower bound for j = 0. So E RΔR > 0. This proves the second part of N1. For p > 2 take s = 2/p, r = 2p/(p+2) ∈ (1,2) and F from (HI): the quotient is ≥ 4(r−1)c_s/(r²δ), and δ is arbitrary. ∎

*Remark.* The energy k = E RΔR/‖R‖_2² is at most C_pδD, while dist_{L²}(R,R^sP_j) ≥ c_p‖R‖_2 for all j < D. So functions of the form |f|·g with deg g ≤ Ck do not approximate |f|^{p/2} in general, for any constant C. According to the appendix of [HI26] (read by one reader only) one can take δ = C D^{−2ε_r}
with ε_r > 0; then a power of k is lost. The known positive results for tail functions (rates d/(log d)² for all p > 2) lose only logarithms. So the sign-free criterion is strictly weaker than what is true for tail functions: the signs of f cannot be ignored in this way.

## 6. Proof of Theorem N2

Let F be as in (HI) with exponent q and a constant δ to be chosen, and with E F_+^q ≥ ½E|F|^q. Put V_1 = 2F_+, V_0 = |F|. Then V_1−V_0 = F, ‖V_0‖_q = ‖F‖_q and ‖V_1‖_q ≥ 2^{1−1/q}‖F‖_q.
For m ≥ 1 consider on ({−1,1}^n)^m the functions V = V_1^{⊗m} and V_0^{⊗m}. In
  V_1^{⊗m}−V_0^{⊗m} = Σ_{i=1}^m V_0^{⊗(i−1)}⊗F⊗V_1^{⊗(m−i)}
every summand has only Walsh functions with at least D letters in the i-th block. So the difference is orthogonal to all W of degree < D, and for such W
  |E VW| = |E V_0^{⊗m}W| ≤ ‖V_0‖_q^m‖W‖_{q'} ≤ 2^{−m(1−1/q)}‖V‖_q‖W‖_{q'}.
*Energy.* t ↦ t_+^{q/2} satisfies the hypothesis of (4.2) with r = q. So R_1 = V_1^{q/2} = 2^{q/2}F_+^{q/2} has E R_1ΔR_1 ≤ 2^q(q²/(4(q−1)))δD‖F‖_q^q and E R_1² = 2^qE F_+^q ≥ 2^{q−1}‖F‖_q^q, hence E R_1ΔR_1/E R_1² ≤ A_qδD, A_q = q²/(2(q−1)).
The quotient is additive for tensor products, so k ≤ mA_qδD for R = R_1^{⊗m} = V^{q/2}; k > 0 because F_+ is not constant.
Choose m with 2^{−m(1−1/q)} ≤ c and then δ < 1/(mA_qC). Then Ck < D. ∎

## 7. Bearing on the question
- The implication (D) ⟹ conjecture in item (vii)(a) is correct but void: (D) is false for every p > 2. The inequality E HΔH+𝔇_{2/p}(|H|) ≥ d E H² and items (b)–(e) are not affected.
- For 2 < p < 4 weights W of degree O(k) (scalar or sums of squares) for |f|² do not exist in general. For p ≥ 4 the argument does not apply to sums of squares: it needs a tail function of small energy for an exponent q = p/2 < 2. (For p ≥ 4 the existence of such weights would imply the conjecture also for the exponent p/2 ≥ 2, by the argument of section 6. This remark gives nothing new: by Theorem N5 of `constructor_N2.md` such weights do not exist for general V, for any p > 2.)
- Consequently the ideas 1.72–1.79 of `notes_A.md` (non-focusing wave packets, truncated exponentials, entropy form) cannot give the full rate for 2 < p < 4 as long as they use only |f| and its p-energy. A proof there has to use that f is a tail function already in the construction of the weight, as the average e^{−TΔ}(e^{−tΔ}f)² in Theorem A does. For |f|², f a tail function of a level much larger than k, N2 says nothing.
- Nothing follows about the truth of the conjecture for p > 2.

## 8. Literature verdict
(HI) is used as a black box. The observation that a low energy tail function F for an exponent r < 2 gives the two non-negative functions 2F_+ and |F| with equal low-degree moments, and the consequences N1 and N2, were not found in the sources quoted in the sheet; no separate literature search was made for this text.

## 9. Hardest steps for an auditor
1. The identity rs = 2−r and the exponents in section 5 (E v², E vR).
2. (4.2) for G with values of opposite sign, and for t_+^{q/2}.
3. That (HI) is available for real functions on the cube with the generator form ‖ΔF‖_r ≤ δD‖F‖_r for every exponent r ∈ (1,2).
4. In section 6: the order of the choices (m first, then δ), and that no positivity of W is used.

## 10. Proposed text for the sheet (LaTeX)

In item (vii)(a) replace the sentences from ``Inequality (D) is open.'' up to the end of (a) by:

```latex
Inequality (D) is \emph{false} for every $p>2$, so this criterion cannot be used. Let $s=\frac2p$, $r=\frac{2p}{p+2}\in(1,2)$ and let $F$ be a real tail
function of level $D$ with $\E F_+^r\ge\E F_-^r$. For $R=(F_+^r+\frac14F_-^r)^{1/2}$ the function $v=F/R^s$ is orthogonal to $R^s\mathcal P_{D-1}$, and this gives
$\operatorname{dist}_{L^2}(R,R^s\mathcal P_j)^2\ge c_p\|F\|_r^r$ for all $j<D$, while $\E R\Delta R\le C_p\|F\|_r^{r-1}\|\Delta F\|_r$.
By \cite{HI26,HI26b} (preprints) the quotient $\|\Delta F\|_r/(D\|F\|_r)$ can be arbitrarily small for $1<r<2$. For products $R(x)=\prod_iR_i(x_i)$ the inequality
is true with $C=(1-\frac2p)^2$. In numerical tests (local search for $n\le6$, one special family for larger $n$) the quotient
$\mathfrak D_{2/p}(R)/\E R\Delta R$ was always less than $1$; the counterexamples have very large $n$.
```

In the paragraph ``Still open'' replace ``For $p>2$ inequality (D) in (vii) would be sufficient, and for the analogue (G) in Gauss space with $p=4$ certificates as in (viii)(b) with $\lambda=cd$ for all windows.'' by ``For the analogue (G) in Gauss space with $p=4$ certificates as in (viii)(b) with $\lambda=cd$ for all windows would be sufficient.''
