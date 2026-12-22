Curated by Paata Ivanisvili

# Hostile audit A: Problem 8 of Busemann and Petty in ℝ³, ℝ⁴, ℝ⁵ by one short argument (N113)

Audited file: `constructor_A.md`, md5 35125281e27f10d5ffb8474f46b57d11 (not changed during the audit). 22 December 2026, 14:22–14:39 PT. No `blind_*` file of this folder was opened; `NOTE.md` and `NOTES_shared.md` were not read and are not covered. The auditor also audited the two files [A] and [A2] (`../busemann-petty-8-small-n`) and wrote the record there.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Proposition 1 (L₂ form of the criterion, all n ≥ 3, every position) | **VALID** |
| (F1)–(F5), Lemmas 1–5 | **VALID** |
| Section 5: certificates, formula (5.3), (a), (b) | **VALID** |
| Proposition 2 (the computation), n = 3, 4, 5 | **VALID**; all 390 cells proved again with an own program |
| Theorem B_n and Theorem A_n, n = 3, 4, 5 | **VALID** |
| Section 11 (proposed sheet text) | VALID WITH FIXES (F1, F2 in Section 5 below) |

No gap was found. The fixes concern wording only. Novelty: Section 6. The file adds no new dimension, as it says itself.

## 1. The proof, step by step

**Section 2.** (i) and (ii) hold for every convex body with 0 inside: S_K is the image of the surface measure of ∂K under the normal, ⟨x,ν⟩ = ρ cos α, the area element is ρ^(n−1) sec α dw, and ρ is Lipschitz. So (1/(nκ_n))∫h⁻¹dS_K = E[ρ^(n−2) sec²α] = V₂. With N = V·E[h a^(n+1)]/A one gets V₂ = N^θ·E[a^(n+1)/x]/E[a^(n+1)x]; the powers of N are right (1 − 2/n = θ).
(iii) The direction is right: E x⁻ⁿ ≤ 1 enters through the term −(2/n)(1 − E x⁻ⁿ) ≤ 0. (iv) The minimum of bx + x⁻ⁿ/n is ((n+1)/n)b^(n/(n+1)); so E[a^(n+1)x] ≥ 1. (v) is needed: only because E[a^(n+1)(1/x−x)] ≥ 0 may one drop the denominator E[a^(n+1)x] ≥ 1. V₂N ≥ V² and V ≥ N^((n−1)/n) give it. No isotropy is used, so the inequality holds in every position.
*Γ:* the derivative of the bracket is y^(−n−1)(2 − a^(n+1)(y^(n−1)+y^(n+1))); I derived g″ = G(y_*) again; G increases for n ≥ 2, G(1) = 2/n.

**Section 3.** (F1)–(F5) and Lemmas 2, 3 were derived again. In (F4) and Lemma 3 the function τ^p − α − βτ² is convex in τ² for p > 2 and concave for p = 1, which gives the two signs. In Lemma 3 the average over u uses E a = 1 and l ≥ 0; replacing s by s_max is right for both signs (if A − l s_max < 0 the bound is trivial). The pair (A,l) may depend on the cell. In Lemma 2 the comparison density has a larger support than f_u, so f_u ≠ g.

**Section 4.** Lemma 4: 4(n+2) − 2n = 2n+8; F₂ = (F−cQ−k)₂ because (Q(ρ))₂ = 0. x^((n−2)/2) is a concave function of x^(n−1), so E F ≤ 1. Lemma 5: the multipliers are 1/(n−1), 3/((n−1)(n+1)), then decreasing.

**Section 5.** Signs in (5.2): all E H_j ≤ 0. The certificate for an empty cell has the right sign (0 < Ση_jH_j − m₁y, but the mean is ≤ 0). (E F − B₁)(E F − 1) ≤ 0 gives the bound of (E F)². N^θE Γ ≤ N^θC E U ≤ N_b^θC E U holds also if E Γ < 0. The interval for a and the values s_min, (q/N^(1/n))_min are taken on the safe side. (b): I computed 𝓕(1) = 0 and 𝓕′(1) = 8(n+2)(1−B₁)/(n−2), so m₁ is right, and 0 ≥ E 𝓕 = E[𝓕+m₁y] ≥ εE(ρ−1)².

**Theorem A_n.** The equation is invariant under linear maps and dilations; Proposition 1 and Theorem B_n contradict each other unless the isotropic image is a ball.

## 2. The computation

`code_audit_A/verify_audit.cpp` (md5 6fc6ebe370b366ca176afc5c5dea4419) is my own program; it reads only the numbers of the three .json files. Double precision with outward rounding in every operation; Taylor forms of second order and bisection. Everything is proved in interval arithmetic, also Lemma 3 (12000 boxes) and the constant C: for all a in the interval, by bisection in a, with 20001 values of τ in Lemma 2 and with Lemma 1 near a = 1. Near the ball the double zero is not divided out; instead the second derivative is proved to be positive for 0.98 ≤ t ≤ 1.02. The covering of all λ ∈ [1,(n+2)/3], N ∈ [1,√λ] is checked without a tolerance.

| n | cells | near the ball | empty | with E 𝓕 ≥ m₀ > 0 | smallest m₀ | result |
|---|---|---|---|---|---|---|
| 3 | 3 | 3 | 0 | 0 | – | all proved, covering complete |
| 4 | 29 | 5 | 18 | 6 | 0.0659 | all proved, covering complete |
| 5 | 358 | 3 | 222 | 133 | 0.00125 | all proved, covering complete |

The numbers of Proposition 2 are confirmed. With my finer tables all constants C could be lowered by 2 per cent. Running time: about half a minute. `mutate.py`: 18 damaged certificates (C, B₁, ε, m₀, k, c′, the ends of a cell, a constant of Lemma 3, a wrong sign, a negative multiplier) are rejected, and two removed cells are found as gaps.
*Table for n = 3* (`table_n3.py`): with C = 6.995, 6.542, 6.241 and 1−B₁ = 0.01467, 0.01902, 0.01553 the inequality with ε = 2 is proved; with the stored parameters ε = 7.3, 6.0, 4.6 is accepted. So n = 3 needs three polynomial inequalities of degree 20 in x^(1/2), three for B₁, and the bound for Γ.

## 3. Numerical attack (evidence only)

`attack_short.py`: *ellipsoids in any position* (they are solutions; n = 3, 4, 5, 6, 9; one half axis from 0.2 to 4): V₂ from the gradient of ρ agrees with V₂ from dS_K, and Proposition 1, (iv), (v) hold. *Isotropic bodies of revolution* (120 for each n = 3, 4, 5; 60 for n = 6, 7, 8): (F2)–(F5), Lemmas 1–5, C(a−1)² ≥ Γ, E F ≥ B₁ and E 𝓕 ≤ V₂ − N^θ(1+E Γ) hold in the cell that contains the body; no body lies in an empty cell. The largest quotient E Γ/(V₂/N^θ−1) found, with random bodies and by maximisation, is 0.0205; it must stay below 1.
`polytopes.py`: |x_i| ≤ 1, Σ|x_i| ≤ c, from the cross-polytope to the cube, n = 3, 4, 5, λ up to 1.155: the same.
*Second order at the ball:* for ρ = 1+φ, φ zonal of degree 4, the left side is (3n+10)‖φ‖² (found 18.998, 22.000, 25.002), as in Section 8, item 3. The formulas of the remark in Section 1 for general p are right.

## 4. Points that were attacked without success

1. V₂ and dS_K for bodies that are not smooth. 2. The case E Γ < 0. 3. Step (v) without isotropy. 4. Lemma 3 if h(u) > H′ (see F5). 5. Gaps between cells, in particular at the overlapping ends of the λ-intervals and at λ = (n+2)/3. 6. The rounding of B₁, C and N_b. 7. The use of λ ≤ λ_b in c_pλ^(p/2)N.

## 5. Findings (all minor)

- **F1.** Header and Section 11: the left side is not "exactly a Dirichlet energy"; V₂ − Eρ^(n−2) is one. Write "it contains the Dirichlet energy of ρ^((n−2)/2) without loss".
- **F2.** Section 11: Proposition 1 uses the isoperimetric inequality, too (step (v)); name it. The measure must be normalised (on the sheet σ is not; use the mean E). For n = 4 and 5 say that the last step is computer-assisted.
- **F3.** Section 6, table for n = 3: 1−B₁ is rounded down in the first two rows. Write 0.01467 and 0.01902 (checked, Section 2).
- **F4.** Section 6: in `verify_short.py` the constant C is in double precision and the covering has a tolerance of 10⁻⁹. For a proof refer to `p8_short.py` (ball arithmetic) and `code_audit_A/verify_audit.cpp` (interval arithmetic, no tolerance).
- **F5.** Lemma 3: add that for h(u) > H′ there would be only one change of sign, so this case does not occur (or f_u = g).
- **F6.** Section 7, "a stronger criterion for n ≥ 6": this is not shown, and it is not true at second order. For degree 4 the quotient of the two sides is n(3n+10)/9 here and (n+1)(n+3)/3 for the criterion with V (p = 1), which is larger (n = 5: 13.9 against 16). Write "a second criterion".

*Independence.* Proposition 1, the lower bound with the Dirichlet energy and the certificates are independent of [A] and [A2]. The comparison lemmas ((F1)–(F5), Lemmas 2 and 3) and the multipliers are the same as there. So the file confirms Theorems A₄ and A₅ by another criterion and another computation, but it is not an independent proof of these lemmas; they were checked in the audits of [A], [A2] and here.

## 6. Literature and novelty

Three web searches (14:28–14:36 PT: Problem 8 and newer global results; the L₂ Minkowski inequality with Problem 8; the deficit of ∫h⁻¹dS_K as an energy). Known for all n ≥ 3: the local theorem (Alfonseca, Nazarov, Ryabogin, Yaskin, Adv. Math. 390 (2021)). The L_p Minkowski inequality is due to Lutwak (1993). I found neither Proposition 1 nor a global result for any n ≥ 3 outside this project.
**Verdict:** Proposition 1 NEW AS FAR AS WE CAN TELL. Theorem A_n, n = 3, 4, 5: known from this project; new and much shorter proof.

## 7. Accepted sheet text (N113)

```latex
\emph{A second proof for $n=3,4,5$.} Let $\E$ be the mean over $S^{n-1}$, let $\E\rho_K^{n-1}=1$, and put $a=A_K/\kappa_{n-1}$, $N=|K|/\kappa_n$ and
$V_2=\E\rho_K^{n-2}+\frac4{(n-2)^2}\E|\nabla\rho_K^{(n-2)/2}|^2$. Then $V_2=\frac1{n\kappa_n}\int h_K^{-1}dS_K$. If $K$ satisfies (2), then the inequalities of
Blaschke--Santal\'o and Cauchy--Schwarz and the isoperimetric inequality give, in every dimension $n\ge3$ and in every position,
\[
\frac{V_2}{N^{(n-2)/n}}-1\le\E\,\Gamma_2\bigl(a,h_KN^{-1/n}\bigr),\qquad\Gamma_2(a,x)=\sup_{y\ge x}\Bigl[a^{n+1}\Bigl(\frac1y-y\Bigr)+\frac2n\bigl(1-y^{-n}\bigr)\Bigr].
\]
For $n=3,4,5$ the strict opposite inequality holds for every $K$ in isotropic position that is not a ball. The proof uses the spectral gap for $\rho_K^{(n-2)/2}$ and the bound
$\Gamma_2\le C(a-1)^2$; the constant $C$ is moderate, because in isotropic position large central sections force a large width. It ends with inequalities between explicit
functions of one variable, proved in interval arithmetic ($3$, $29$ and $358$ cells for $n=3,4,5$).
```

If the text is used, say that this proof has a hostile audit; I know of no blind reconstruction at the time of this report.

**Recommendation.** For a paper this is the better proof for n = 3, 4, 5: one argument, 390 cells altogether, no Faber–Krahn inequality, three cells for n = 3.
