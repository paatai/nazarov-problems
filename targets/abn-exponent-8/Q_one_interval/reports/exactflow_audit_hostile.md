Curated by Paata Ivanisvili

# N131, exact flow (line C), Sections 1 and 2: hostile audit

Auditor: own machine. Started Thu Dec 31, 2026, 2:41 AM PST. Text: `n131_det_audit_version/exact_flow_C.md`, md5 3b66e10e1cc6be76f21d4f86735e2a36 (verified). Read for this audit: this file, the two rule files, and the results of two web searches (Section 7). Earlier knowledge: my own reports on other parts of N131; I had not seen this text before.
**STATE: finished Thu Dec 31, 2026, 02:50 AM PST.**

## Verdicts

| claim | verdict |
|---|---|
| The multiplier h, u, M (page 1) | VALID |
| Lemma 1, identity (1.2) | VALID (two clarifications) |
| (1.3) | VALID |
| Theorem 2 (S an interval, T a finite union) | VALID |
| 1−λ_0(S,T) ≥ e^{−π\|S\|\|T\|} for S or T an interval, T (S) a finite union | VALID |
| the same for measurable T, \|T\| < ∞ | VALID WITH FIXES (two lines are missing; Section 5, fix 1) |
| bracket after Theorem 2: "with the comb function u_T … the same proof works … the exponent is \|S\|·max u_T" | **WRONG** (false for N ≥ 4; remove it; Section 2) |
| Sections 3 to 6: claims of proof | implications and Lemma 3 VALID; no wrong claim of proof found |

**Main point.** Theorem 2 and its consequence are right; I also have an independent proof (Section 3). One claim in Section 2 is wrong: the bracket that the same proof works with the comb function u_T. It is false for N ≥ 4 and must be removed. Nothing else in the text uses it.

## 1. Table: step, what I checked, result

| step | what I checked | result |
|---|---|---|
| 1. q on ℝ and in ℂ_+ | arg q(z) = sum of the angles under which z ∈ ℂ_+ sees the components of T, so 0 < arg q < π; q ≠ 0, ∞, 1 in ℂ_+. On T arg q = π, on ℝ∖T q > 0 | VALID |
| 2. ψ, poles | q′/q = Σ(β_j−α_j)/((z−α_j)(z−β_j)) > 0 on ℝ∖T; q runs from 0 to ∞ in each bounded gap, so q = 1 exactly once there; q ≠ 1 in the unbounded gaps; the numerator of 1−q has degree N−1, so these are all poles. c_i = 2τ/q′(p_i) > 0. ψ = z+const+O(1/z) | VALID |
| 3. T = ψ^{−1}(−τ,τ) | q < 0 ⟺ \|(1+q)/(1−q)\| < 1; ψ = −τ at α_j, +τ at β_j | VALID |
| 4. other singularities of h | ψ²−τ² = 4τ²q/(1−q)², h = 2τq^{1/2}/(1−q). Zeros only at the ends of T (simple, for ψ = τ and for ψ = −τ); h → 0 there like a square root, h is continuous (Hölder ½). No others | VALID |
| 5. sign of Im h | h = 2τ/(q^{−1/2}−q^{1/2}), q^{1/2} in the open first quadrant, so Im h > 0 in ℂ_+. Hence h = +iu on EVERY component (no alternating signs), h real on ℝ∖T, h ~ −c_i/(z−p_i) | VALID |
| 6. infinity, measure | h = z+const+O(1/z); Im h^+ = u1_T+πΣc_iδ_{p_i}; so h = z+const+(1/π)∫_Tu(t)dt/(t−z)+Σc_i/(p_i−z), and Im h ≥ Im z | VALID |
| 7. u ≤ ½\|T\|, M | 2x/(1+x²) ≤ 1; M is bounded and self-adjoint on PW_T | VALID |
| 8. Lemma 1 for F̂ ∈ C_c^∞(T) | F is a Schwartz function; f̂, f̂_< are smooth; f̂ = −f̂_< on ℝ∖T, so both continue analytically across the gaps; G := f̂_<·conj f̂ ∈ H¹(ℂ_+), G = −\|F(b)\|²/(4π²z²)+O(\|z\|^{−3}) uniformly in the closed half-plane | VALID |
| 9. the integrals over ℝ | ∫h^+\|f̂\|² and ∫h^+G converge only as limits of ∫_{−R}^R (integrand ~ 1/ω). Only imaginary parts are used, and Im h^+ has compact support | VALID; say "lim_{R→∞}∫_{−R}^R" |
| 10. poles p_i | h(ω+i0) means: the path passes above p_i. G and \|f̂\|² are analytic near p_i. Closing in ℂ_+ meets no pole; −c_i/(ω−p_i+i0) has imaginary part +πc_iδ. On the left side F̂ = 0 near p_i | VALID |
| 11. the factor | the half circle gives −(\|F(b)\|²/4π²)·iπ, so ∫h^+G = i\|F(b)\|²/(4π), purely imaginary | VALID |
| 12. from C_c^∞(T) to PW_T | every term of (1.2) is continuous on PW_T: F ↦ F(b) is bounded, M is bounded, ‖f̂‖ ≤ ‖F̂‖, and f̂(p_i) = (2πi)^{−1}∫_TF̂(η)e^{2πi(η−p_i)b}dη/(p_i−η) is a bounded functional, because p_i is not in the closure of T. C_c^∞(T) is dense in L²(T) | VALID; the last fact should be said |
| 13. mirror image, (1.3) | y → −y turns T into −T and u(ω) into u(−ω), so the multiplier for (−∞,a) is again M. This uses that h is purely imaginary on T (compare Section 2). Adding both inequalities gives (1.3) for all a ≤ b, all F ∈ PW_T | VALID |
| 14. B(σ) is differentiable | B(σ) = 1−∫_{−σ}^σ\|k_y⟩⟨k_y\|dy with the reproducing kernels k_y; y ↦ k_y is norm continuous. So B is C¹ in operator norm on [0,∞), B′ = −\|k_σ⟩⟨k_σ\|−\|k_{−σ}⟩⟨k_{−σ}\| (rank 2) | VALID |
| 15. −B′ ≤ 2π(MB+BM) | MF ∈ PW_T, so ∫_{\|y\|>σ}(MF)F̄ = ⟨BMF,F⟩ and 4πRe⟨BMF,F⟩ = 2π⟨(MB+BM)F,F⟩. MB+BM is bounded (‖·‖ ≤ \|T\|); it need not be ≥ 0 a priori, (1.3) shows that it is | VALID |
| 16. ordering | M commutes with e^{2πσM}, so d/dσ(e^{2πσM}Be^{2πσM}) = e^{2πσM}(2πMB+B′+2πBM)e^{2πσM} exactly; no commutator of M and B is needed | VALID |
| 17. σ → 0, integration | B(0) = Q_T = 1 on PW_T; norm-C¹ on [0,σ]; so e^{2πσM}B(σ)e^{2πσM} ≥ 1, B(σ) ≥ e^{−4πσM} = e^{−2π\|S\|M}. An S with another centre: translation, commutes with M | VALID |
| 18. last inequality, S ↔ T | u ≤ ½\|T\|. ‖P_SQ_T‖ = ‖P_TQ_{−S}‖, so T an interval and S a finite union is covered | VALID |
| 19. measurable T | the text has only the words "by approximation". The argument is short and complete, see Section 5, fix 1. It is for the number 1−λ_0, not for the weighted inequality (u is not defined for general T) | VALID WITH FIXES |
| 20. bracket on the comb function u_T | proof does not carry over, and the inequality is false for N ≥ 4: Section 2 | **WRONG** |

## 2. The wrong claim: "with the comb function u_T … the same proof works … the exponent is |S|·max u_T"

*Where the proof breaks.* Let h_T = θ_j+iu_T on T_j. For (b,∞) the multiplier is h_T/i = M_T := u_T−iθ_j. For (−∞,a) one reflects: the comb function of −T is −conj h_T(−z̄), so on T_j the multiplier is u_T+iθ_j = M_T^*. So one gets
 |F(b)|² ≤ 4πRe∫_b^∞(M_TF)F̄, |F(a)|² ≤ 4πRe∫_{−∞}^a(M_T^*F)F̄,
with two different operators as soon as N ≥ 2 and the θ_j differ. The sum is not of the form BM_T+M_T^*B, and there is no flow inequality for B. (For u this problem does not exist, because h is purely imaginary on all of T.)

*The inequality 1−λ_0(S,T) ≥ e^{−2π|S|max u_T} is false.* As |S| → 0 with T fixed, the test function 1_S gives λ_0 ≥ ∫_T|S|sinc²(|S|ω)dω = |S||T|(1+o(1)), while 1−e^{−2π|S|max u_T} ≤ 2π|S|max u_T. So the claim would give |T| ≤ 2π·max u_T for every T. Take N intervals of length 1 with mutual distances ≥ L. Then u_T(x) = u_{T_1}(x)+E_xu_T(X_τ) (X_τ = exit point from T_1), u_T ≤ N/2, P_x(X_τ ∈ T∖T_1) ≤ C/L, so max u_T → ½ as L → ∞ and 2π·max u_T → π < 4 ≤ |T| for N ≥ 4. ∎
*Numbers* (T = N bars of length .3 with period 1; the last line was computed with two different programs):

| N | \|S\| | \|S\|\|T\| | max u_T | 1−λ_0 | e^{−2π\|S\|max u_T} | e^{−π\|S\|\|T\|} |
|---|---|---|---|---|---|---|
| 4 | .25 | .300 | .15398 | .76276 | .78516 (violated) | .38966 |
| 5 | .20 | .300 | .15444 | .76357 | .82360 (violated) | .38966 |
| 10 | .10 | .300 | .15514 | .76464 | .90712 (violated) | .38966 |

For N = 2, 3 I found no violation in 3000 random cases, but there is no proof. For N = 1 u_T = u. The asymptotic statement (exponent |S|·max u_T for (S,tT), t → ∞) is not touched.

(sinc x = sin πx/(πx).)

## 3. Independent proof of Theorem 2 (the remark at the end of the text, written out and checked)

Let S = (−σ,σ), m = e^{2πiσh}. By row 6 Im h ≥ Im z, so |e^{−2πiσz}m(z)| ≤ 1 in ℂ_+; that is m(ω) = e^{2πiσω}m_1(ω), m_1 ∈ H^∞(ℂ_+), |m_1| ≤ 1. Multiplication by m_1 maps H²(ℂ_+) into itself, so m_1(D) maps L²(−∞,c) into itself; e^{2πiσω} is the shift g ↦ g(·+σ). So m(D) is a contraction and maps L²(−∞,c) into L²(−∞,c−σ). On T m = e^{−2πσu}. For F ∈ PW_T and G = e^{−2πσM}F = m(D)F we get G = m(D)(F1_{(σ,∞)}) on (0,∞), so ∫_0^∞|G|² ≤ ∫_σ^∞|F|². The function conj m (boundary values from ℂ_−, the same on T) gives ∫_{−∞}^0|G|² ≤ ∫_{−∞}^{−σ}|F|². The sum is ⟨e^{−4πσM}F,F⟩ ≤ ∫_{ℝ∖S}|F|², Theorem 2. ∎
This proof needs neither Lemma 1 nor a derivative in σ nor the values f̂(p_i). I recommend to print it as the main or second proof. It also shows the defect of the bracket: with h_T the two functions G are e^{−2πσM_T}F and e^{−2πσM_T^*}F, which are different for N ≥ 2.

## 4. Numerical tests (Gauss nodes on every component; own programs)

- *Multiplier:* 200 random T, N ≤ 4: Im h ≥ Im z, all c_i > 0, h minus the formula of row 6 is a real constant up to 4·10^{−8}.
- *Identity (1.2):* 120 random complex F, N = 1, 2, 3: relative error ≤ 1.5·10^{−8}.
- *Operator inequalities,* 200 random T for each line, S an interval. μ_1 = min spec of 2π(MB+BM)−(|k_σ⟩⟨k_σ|+|k_{−σ}⟩⟨k_{−σ}|); μ_2 = min spec of e^{2πσM}B(σ)e^{2πσM} on the grid (in the continuum the infimum is 1); r = min (1−λ_0)e^{π|S||T|}. Theorem 2 needs μ_1 ≥ 0, μ_2 ≥ 1, r ≥ 1:

| \|S\|\|T\| | N | μ_1 | μ_2 | r |
|---|---|---|---|---|
| 1 | 1 / 2 / 3 | 7e−3 / 4e−2 / 9e−2 | 1.12 / 1.06 / 1.04 | 5.0 / 5.3 / 5.9 |
| 2 | 1 / 2 / 3 | 2e−4 / 7e−3 / 4e−2 | 1.24 / 1.11 / 1.10 | 10.2 / 14.3 / 29.3 |
| 4 | 1 / 2 / 3 | 4e−8 / 2e−5 / 1e−4 | 1.47 / 1.25 / 1.19 | 16.4 / 31.8 / 82.0 |

No violation. (r = 16.4 for N = 1, |S||T| = 4 fits the asymptotic value 4(πc)^{1/2} = 17.8, c = 2π.)

## 5. Issues and fixes

1. **To be fixed (measurable T).** Add: "Let |T| < ∞, S a bounded interval. There are finite unions T_n with |TΔT_n| → 0 (cover T by an open set with nearly the same measure and take finitely many of its components; join components that touch). ‖P_S(Q_T−Q_{T_n})‖² ≤ |S||TΔT_n| (Hilbert–Schmidt norm), so λ_0(S,T_n) = ‖P_SQ_{T_n}‖² → λ_0(S,T), and |T_n| → |T|. Hence 1−λ_0(S,T) ≥ e^{−π|S||T|}." The same with S and T exchanged.
2. **Wrong, to be removed.** The bracket after Theorem 2 on the comb function. Possible text: "(For N ≥ 2 the comb function u_T cannot replace u here: its multipliers for the two half-lines are u_T−iθ_j and u_T+iθ_j, and the inequality 1−λ_0 ≥ e^{−2π|S|max u_T} is false for N ≥ 4.)"
3. **Cosmetic (Lemma 1).** Say that the integrals over ℝ are limits of ∫_{−R}^R (row 9), and that F ↦ f̂(p_i) is a bounded functional on PW_T (row 12).
4. **Cosmetic (Section 3 of the text).** In a proof of (OI) by a first violation the functions are F with Q_T1_{ℝ∖S}F = μe^{−2π|S|M}F, 0 < μ < 1, not only μ = 1: the infimum 1 belongs to the essential spectrum.

## 6. Sections 3 to 6 of the text, read only for claims of proof

- Section 3, "(OI) ⇒ exponent π with constant 1 for all measurable S, T": the implication is right (u ≤ ½|T|, then approximation of both sets in the Hilbert–Schmidt norm). (OI) itself is correctly called a conjecture.
- Section 4, "It gives the theorem": right as an implication. ⟨(XA+AX)F,F⟩ = 2ε⟨XF,F⟩ gives |F(a)|²+|F(b)|² = 4πε⟨XF,F⟩ ≤ 2π|T|ε, and moving both outer ends inwards for the total time |S|/2 gives log(1/ε) ≤ π|S||T|. (LY) is needed for every set S∩(a′,b′) on the way; it is stated for all ν, so this is covered.
- Section 4, "Proved: ν = 0": right. (1.3) is MA+AM ≥ Δ/2π, so Y = M−X solves YA+AY ≥ 0, and Y = ∫_0^∞e^{−sA}(MA+AM−Δ/2π)e^{−sA}ds ≥ 0; A ≥ e^{−π(b−a)|T|} > 0 by Theorem 2, so the integral converges.
- Section 5, Lemma 3: proof checked, VALID. (Plancherel in s with the factor 1/4π²; Re(A_O+iκ+Σz_i…) ≥ inf A_O > 0, so the resolvent is bounded and analytic in each z_i, Re z_i > 0, and continuous up to Re z_i = 0; Poisson formula in each variable; Cauchy–Schwarz; Tonelli. Finite measures ν on [a,b] are norm limits of finite sums of point masses, because y ↦ k_y is norm continuous.)
- Section 6: (BF) is called numerical, its consequence is a right implication; the commutator formula is called formal. The remark on finite propagation speed is right, see Section 3 above.
- The numerical claims of these sections were not repeated.

## 7. Two closing paragraphs

*Does it answer the question?* Only in the case that one of the two sets is an interval. There the exponent π was known; the text adds the explicit constant 1 for all values of |S||T| and the weighted inequality with e^{−2π|S|u(ω)}. For two sets with gaps nothing is proved in this text.

*Novelty and credit (short search, two queries).* For an interval S and measurable T, Abreu and Speckbacher proved ‖P_SQ_T‖ ≤ ‖P_SQ_I‖, |I| = |T| (quoted in arXiv 2610.01299 as their Theorem 1.1; another proof in arXiv 2607.19192). So the scalar consequence for all T follows from the case of two intervals, that is from 1−λ_0(c) ≥ e^{−2c}, 2c = π|S||T|. The text should say this. For two intervals I found only weaker explicit bounds that hold for all c, for example 1−λ_0(c) ≥ e^{−2(c+1)}/(4(c+1)(c+4)) (preprint of October 2026, Zenodo 23261743, whose author does not claim novelty). I did not find 1−λ_0(c) ≥ e^{−2c} or the weighted inequality; but the search was short, and the literature on prolate functions should be checked before the word "new" is used.

*Not checked:* the numerical evidence in Sections 3 to 6; the asymptotic exponent |S|·max u_T; the quoted theorems (taken from abstracts and introductions).

## Appendix: program for the counterexample of Section 2 (output: 1−λ_0 = .764638, max u_T = .15514, e^{−2π|S|max u_T} = .907120)

```python
import numpy as np
N, s = 10, .1; al = np.arange(N)*1.; be = al+.3                       # T = 10 bars of length .3, period 1; |S| = .1
t, w = np.polynomial.legendre.leggauss(40)
X = np.concatenate([(a+b)/2+(b-a)/2*t for a, b in zip(al, be)]); r = np.sqrt(np.tile(.15*w, N))
lam0 = np.linalg.eigvalsh(s*np.sinc(s*(X[:, None]-X[None, :]))*r[:, None]*r[None, :])[-1]
# u_T' = R/sqrt|prod (x-al)(x-be)| on T, R monic of degree N with zeros z_j in T_j, integral over every bar = 0
th = (np.arange(4000)+.5)*np.pi/4000; z = (al+be)/2
x = (al+be)[:, None]/2-.15*np.cos(th)                                  # one row per bar
rest = np.array([np.sqrt(np.abs(np.prod([(x[j]-al[k])*(x[j]-be[k]) for k in range(N) if k != j], axis=0))) for j in range(N)])
for _ in range(60):                                                    # fixed point: z_j = weighted mean of x over bar j
    for j in range(N):
        g = np.prod([x[j]-z[k] for k in range(N) if k != j], axis=0)/rest[j]; z[j] = np.sum(x[j]*g)/np.sum(g)
u = max(np.abs(np.cumsum(np.prod([x[j]-z[k] for k in range(N)], axis=0)/rest[j])).max()*np.pi/4000 for j in range(N))
print('1-lam0 = %.6f   max u_T = %.5f   exp(-2 pi |S| max u_T) = %.6f   exp(-pi|S||T|) = %.6f' % (1-lam0, u, np.exp(-2*np.pi*s*u), np.exp(-np.pi*s*.3*N)))
```
