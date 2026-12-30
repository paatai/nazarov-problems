Curated by Paata Ivanisvili

# Addendum to the Gauss text: the exact decay for every time t (30 December 2026, integrator)

Setting: γ the standard Gaussian measure on ℝⁿ, N the number operator, p ≥ 2, p′ = p/(p−1), norms in L^p(γ). T_d = functions without Hermite terms of degree less than d. Known: ‖e^{−tN}f‖_p ≤ e^{−2dt/p}‖f‖_p on T_d (Theorem G; `paper/heat-smoothing-gauss-space`, Theorem 1.1). "The paper" below is this one.

| Statement | Who read it |
|---|---|
| (A) the upper bound for every t | blind reader (his (G3.1), level 1); derived again by the integrator |
| (B) it is exact for every t | integrator only, from Lemma 7.1 of the paper (two paper audits) |
| (C) bound for the lowest component | integrator only |

**(A)** For all n, d ≥ 1, f ∈ T_d and t ≥ 0
  ‖e^{−tN}f‖_p ≤ (1+(2/p)(e^{2t}−1))^{−d/2}‖f‖_p.        (1)
This contains the rate 2d/p, because log(1−2/p+(2/p)e^{2t}) ≥ (2/p)·2t (concavity). For t → ∞ the rate is d, as in L².

*Proof.* Let e^{2σ} = 1+(2/p)(e^{2t}−1). By Lemma G2 of the blind report ‖e^{−tN}g‖_{L^{p′}(ν_σ)} ≤ ‖g‖_{L^{p′}(γ)} for every polynomial g, extended to ℂⁿ. [Along σ = σ(t) the derivative of the left side is not positive: one needs dτ/dt ≤ 2τ+2/p, τ = (e^{2σ}−1)/2, and τ = (e^{2t}−1)/p gives equality.] By duality ‖e^{−tN}f‖_p ≤ N*_σ(f), and N*_σ(f) ≤ e^{−dσ}‖f‖_p by the convexity theorem. Density: Section 4.2 of the paper. ∎
In the paper the first step is used with e^{−(p/2)σN}; there t = (p/2)σ is larger than necessary, by Bernoulli's inequality. The sharp relation between t and σ is the condition of Janson for linear maps between Gaussian spaces, A+(p−1)B ≤ e^{2t}, quoted in Section 1.5 of the paper. So (A) also follows from his theorem and the convexity theorem.

**(B)** Let S_d(t) be the supremum of ‖e^{−tN}f‖_p/‖f‖_p over all n and all f ∈ T_d, f ≠ 0. Then S_d(t)^{1/d} → (1+(2/p)(e^{2t}−1))^{−1/2} as d → ∞, for every t ≥ 0. Functions of one variable are enough.

*Proof.* "≤" is (1). Let p > 2, r = p′, r/2 < a < 1, and f_{a,d} = g_a^{(d)}/g_1 as in (7.1) of the paper. Then f_{a,d} ∈ T_d and e^{−tN}f_{a,d} = e^{−dt}f_{a_t,d}, a_t = 1−(1−a)e^{−2t}. By Lemma 7.1 of the paper ‖f_{a_t,d}‖_p ≥ (d/(e(r−a_t)))^{d/2} and limsup_d (e/d)^{1/2}‖f_{a,d}‖_p^{1/d} ≤ (r−a)^{−1/2}. So
  liminf_d S_d(t)^{1/d} ≥ e^{−t}((r−a)/(r−a_t))^{1/2}.
Let a → r/2. Then r−a → r/2 and r−a_t → r−1+(1−r/2)e^{−2t}. With r/2 = p/(2(p−1)), r−1 = 1/(p−1), 1−r/2 = (p−2)/(2(p−1)) the square of the right side tends to
  (r/2)/((r−1)e^{2t}+1−r/2) = 1/((2/p)e^{2t}+1−2/p). ∎

**(C)** Let f be a polynomial in T_d and f_d its component of degree d. Then ‖f_d‖_p ≤ (p/2)^{d/2}‖f‖_p. The number p/2 is best possible for all d together, already for n = 1. (For functions that are not in T_d hypercontractivity gives (p−1)^{d/2} for the component of degree d.)

*Proof.* Multiply (1) by e^{dt} and let t → ∞. For the second claim take f_{a,d}: its component of degree d is ±H_d = ±f_{1,d}, because ∫f_{a,d}H_d dγ = (−1)^d d!. By Lemma 7.1 liminf_d (‖H_d‖_p/‖f_{a,d}‖_p)^{1/d} ≥ ((r−a)/(r−1))^{1/2}, and this tends to (p/2)^{1/2} for a → r/2. ∎

**Remarks.** 1. In flat space the bound e^{−dt/(p−1)} is already exact for every t, since the problem is invariant under scaling. 2. On the cube the conjecture is open for p > 2. By (B) and the central limit theorem a bound ‖e^{−tN}f‖_p ≤ e^{−dφ(t)}‖f‖_p for all n, d and all tail functions of level d can only hold with φ(t) ≤ ½log(1+(2/p)(e^{2t}−1)). 3. Numerical check: `code_integrator/check_gauss_times.py` (random polynomials; the functions f_{a,d} up to d = 1000 at three times for p = 3, 4, 8).

## Proposed text for the paper `heat-smoothing-gauss-space` (optional; needs one more reader first)
After Theorem 1.1:
"\begin{remark}\label{rem:alltimes} The proof gives more. For $p\ge2$, $f\in\mathcal T_d$ and all $t\ge0$ we have $\|e^{-tN}f\|_p\le\bigl(1+\frac2p(e^{2t}-1)\bigr)^{-d/2}\|f\|_p$. To see this, use in Lemma~3.3 the largest $\tau$ that is allowed by the theorem of Janson \cite[Theorem~2]{Jan97}, that is, $1+\frac p2(e^{2\tau}-1)=e^{2t}$, in place of $\tau=\frac2pt$. For every fixed $t$ this is exact to exponential order as $d\to\infty$: by Lemma~7.1 the functions (7.1) with $a\to\frac r2$ show that no smaller number than $\bigl(1+\frac2p(e^{2t}-1)\bigr)^{-1/2}$ is possible for the $d$-th root of the quotient. As $t\to\infty$ it follows that the component $f_d$ of degree $d$ of $f\in\mathcal T_d$ satisfies $\|f_d\|_p\le(\frac p2)^{d/2}\|f\|_p$.\end{remark}"
