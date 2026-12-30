Curated by Paata Ivanisvili

# N017: the printed questions and what is proved (for the readers who vote on the label)

30 December 2026. This page gives facts only; it does not propose a label. Theorem numbers are those of `paper/two-weight-indicator-tests`; "II" means `paper/two-weight-doubling-cotlar-sadosky`, "P" means `paper/two-weight-polynomial-tests`, "C" means `paper/two-weight-no-finite-certificate`.

## The questions, verbatim
**P043-Q1** (Nazarov, Treil, Volberg, Math. Res. Lett. 15 (2008); arXiv:math/0702758, Section 0, p. 1). The paper is about T: L²(w) → L²(v).
> One of the most interesting cases is the case when T is the Hilbert transform, […] although the case of more general Calderón–Zygmund operators seems to be of great interest as well. For such operators no "real variable" necessary and sufficient condition is known.

Footnote 1, about the criterion of Cotlar and Sadosky for the Hilbert transform: "No generalization of this condition to other Calderón–Zygmund operators is known."

**P077-Q1** (Nazarov, Reznikov, Treil, Volberg, J. Anal. Math. 121 (2013); arXiv:1202.2406, Section 1.1, p. 1).
> The original (still open) question about two weight estimates for the singular integral operators is to find a necessary and sufficient condition on the weights u and v such that a Calderón–Zygmund operator T: L^p(u) → L^p(v) is bounded, i.e. the inequality ∫|Tf|^p v dx ≤ C∫|f|^p u dx for all f ∈ L^p(u) holds.

Neither source defines the class of operators or says what kind of condition is wanted. The restatement on the sheet N017 asks for the pairs of weights or measures by conditions of Muckenhoupt or Sawyer type, and also for an analogue of the Cotlar–Sadosky criterion.

## The answer in short
1. *Two arbitrary measures.* Smooth kernels without zeros: quadratic tests on indicators of cubes, all n and p. One Riesz transform and other kernels whose zeros come from a polynomial: tests on polynomials, p = 2. For p ≠ 2 such tests do *not* suffice for one Riesz transform, whatever the degree is (P, Theorem 1.4).
2. *One doubling and one arbitrary measure.* Every homogeneous kernel Ω(x/|x|)|x|^(−n) with a smooth Ω ≢ 0, whatever its zeros are: quadratic tests on indicators of cubes, all n and p.
3. *The class of all smooth kernels.* No criterion with tests on polynomials times indicators can hold for all of them: there is a smooth kernel, bounded on L²(dx), and a pair of weights for which all these tests are finite and T is unbounded (sheet, Theorem 2(iv)).
4. *Cotlar–Sadosky.* The condition for the Hilbert transform says that the inequality becomes true pointwise if one adds a quadratic form in (f, Hf) whose integral is zero for all f. For one multiplier operator with a smooth symbol that is not constant and for the vector of Riesz transforms, n ≥ 2, and for Haar multipliers with coefficients ±1 whose signs change infinitely often at almost every point all such quadratic forms are determined, and the condition holds only for trivial pairs of weights; for systems with analytic symbols in the plane it holds only if v is bounded on bounded sets. So it is not a criterion for these operators. If the quadratic form may also contain the images of f under any finite number of other multiplier operators (symbols smooth on a dense open set), the condition can be useful as a sufficient condition for n ≥ 3, but it is still not a criterion, for no operator on ℝⁿ, n ≥ 2, with a smooth homogeneous symbol that is not constant: it fails for the A₂ weights u = v = |x|^(−a), n−2 < a < n (C, Theorem 1.2).

## What is proved, case by case
| Operator | p = 2 | p ≠ 2 |
|---|---|---|
| Kernel with n+1 (p ≠ 2: M(n,p)) derivatives and \|k(x,y)\| ≥ c\|x−y\|^(−n): Hilbert transform, vector of Riesz transforms, Beurling–Ahlfors, Ω(x/\|x\|)\|x\|^(−n) with smooth Ω without zeros | **necessary and sufficient:** two tests on indicators of cubes (Theorem 1.1) | **necessary and sufficient:** quadratic tests on indicators of cubes (Theorem 1.1) |
| Polynomial P(x,y) times a non-degenerate kernel, for example one Riesz transform, all higher Riesz transforms (if P(t,t) ≠ 0 is possible, only for pairs of measures with P(t,t) = 0 at every common point mass t) | **necessary and sufficient:** tests on polynomials times indicators (Theorem 1.4). Indicators alone are not enough for one Riesz transform, n ≥ 2 (Proposition 12.4) | only sufficient: quadratic A_p and tests (Theorem 1.2). Tests on polynomials of any fixed degree are not enough for one Riesz transform (P, Theorem 1.4) |
| Every kernel that is non-degenerate in one direction at every point and scale, for example Ω(x/\|x\|)\|x\|^(−n) with any smooth Ω ≢ 0, **if one of the two measures is doubling** (the other one is arbitrary) | **necessary and sufficient:** two tests on indicators of cubes (II, Theorem 1.1) | **necessary and sufficient:** quadratic tests on indicators of cubes (II, Theorem 1.1) |
| All other degenerate kernels with these derivatives | only sufficient: A₂ and two tests (Corollary 1.3). There is a kernel for which all tests on polynomials hold and T is unbounded; among homogeneous kernels this happens for all regular zeros of infinite order (P, Theorem 1.3) | only sufficient (Theorem 1.2); the same for all p (P, Theorems 1.3, 1.4) |
| Kernels with fewer derivatives, for example Hölder continuous kernels | nothing new | nothing new |
| Analogue of the Cotlar–Sadosky criterion | negative results: the condition of the same form is not a criterion for one operator, for the Riesz vector (n ≥ 2), for analytic systems in the plane, for Haar multipliers (II, Theorems 1.5 to 1.8) and for all R_jR_k in ℝ³ (II, Proposition 6.1); with any finite number of auxiliary operators for no operator with a smooth symbol that is not constant (C, Theorem 1.2). A condition of a different form: nothing | the form known for the Hilbert transform and p > 2 fails, too (C, Theorem 1.6); for one Riesz transform no local expression in (f,Tf) works, for every p (C, Theorem 1.5) |

All pairs of locally finite measures are allowed, with common point masses. For weights u, v take σ = u^(1−p′)dx and w = v dx. (If u^(1−p′) is not locally integrable, then for a non-degenerate kernel the inequality holds only if v = 0 almost everywhere: some f ≥ 0 in L^p(u) with compact support has an infinite integral, and |Tf| is infinite away from its support.)

## Points that a reader may weigh differently
1. **Boundedness** means that the smooth truncations T_{a,b} are bounded uniformly in a, b, and the tests are uniform in a, b, too. For measures without common point masses, so for all weights, this is equivalent to the existence of a bounded operator with the kernel k (Liaw and Treil, arXiv:1010.6184).
2. **Kind of condition.** The conditions are tests of the operator on simple functions (Sawyer type), not conditions on averages of the weights alone. For the Hilbert transform a condition of this kind was published under the title "a real variable characterization" (Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey, 2014).
3. **Global tests.** T𝟏_Q is integrated over the whole space, not only over Q.
4. **"A Calderón–Zygmund operator"** can mean each operator of the class or the usual examples. For the first reading the rows on the other degenerate kernels and on kernels with few derivatives are missing in part, and the counterexample in row 4 says that no criterion with such tests covers the whole class; for the second one the first three rows matter, and there the case of one Riesz transform with p ≠ 2 and two measures that are not doubling is missing. For this case it is proved that polynomials are the wrong test functions, but no criterion is known.
5. **The footnote** of P043-Q1 is a remark, not a question; the restatement on the sheet makes it a second part. The results on it are negative and concern conditions of the same form only; whether this answers the second part is a matter of reading.
