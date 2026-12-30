Curated by Paata Ivanisvili

# N213: hostile audit of targets/heat-smoothing-7/constructor_A.md (Theorems A, B, C)

Started Wed 30 Dec 2026, 00:41 PT; finished Wed 30 Dec 2026, 00:57 PT. Text: constructor_A.md md5 bd85a3eaa0077a230614b4e4d46b521c (checked). No blind report was opened.

## 1. Verdicts
| claim | verdict |
|---|---|
| Lemmas 1, 2 (local inequality with c_T), 3, 4 | VALID |
| Theorem C (every q in (1,2], every f != 0) | VALID |
| Theorem A: (A1), (A2) for 2 <= p <= 4 with an absolute constant | VALID; the proof gives c = 1/(18e) for 0 < t <= 1 |
| Theorem B: (B1), (B2) | VALID; the constant can be taken absolute for 2 <= p <= 4 (issue 1) |
| Hilbert space values (4.8) | VALID WITH FIX (issue 2) |
| Gauss space (4.8) | VALID for Theorems A, B; for Theorem C one sentence is missing (issue 3) |
| Proposed sheet text (Section 8) | to be corrected: item number, one wrong word, constants (issue 4) |
No fatal issue. No random or adversarial numerical test violated an inequality.

## 2. Order of the constants
- Theorem C: no constants; q, L, T_1, t_1 are arbitrary.
- Theorem A, 0 < t <= 1: f in T_d fixed -> kappa_* = -t^{-1} log||P_t f||_p -> s_1 in (0,t/2) by averaging N(s,t-s) -> t_1 = s_1, T_1 = t-s_1 in (t/2,t) -> L = log(e/t) >= 1 -> (4.2),
  where the limit t -> infinity is taken for this fixed f, so C_f disappears. Nothing depends on n, d or p. t >= 1: steps of length 1. (A2): integration in t.
- Theorem B: m_p, M_p (two-point quotient) -> s = min(1, m_p/(2M_p k)) -> (A1) at time s -> the cases s < 1 and s = 1.

## 3. Step table
| step | what I checked | result |
|---|---|---|
| Lemma 1 | 2uD_iu - D_i(u^2) = 2(D_iu)^2; D_i((D_iu)^2) = 0; ordered pairs in Gamma_2 | OK (residual 2e-14) |
| Lemma 2 | product law W with marginals (1+-rho)/2; Var in y_i = (1-rho^2)(D_iu)^2; Pi_i commutes with D_j, i != j; bookkeeping (1+c_T)^2-(1+c_T) = c_T(1+c_T) | OK |
| Lemma 3 | expansion of F; the edge terms xy^a - x^a y cancel over a face; the rest is two weighted AM-GM brackets; each unordered pair and each face once | OK |
| Lemma 4 (i)-(v) | all signs; only (iii) (Lemma 3) and (v) (Lemma 2) are inequalities, both used in the right direction | OK (finite differences agree to 4e-6) |
| Lemma 4 (vi) | (x^a-y^a)(x-y) <= (x-y)^2 max(x,y)^{a-1}; D_i(u^2) = D_iu(u+sigma_iu); Cauchy-Schwarz for P_T | OK (numerically kappa <= 2.9 N) |
| Theorem C | coefficient of Cov: -(1+L)-l = -2l; perfect square; int 2c_T dt = L^{-1} log((1-e^{-2T(t)})/(1-e^{-2T_1})) | OK |
| (4.2) | B(t,T) <= C_f^p e^{-pdt}; Theorem C; divide by t | OK (adversarial minimum of the quotient 1.77 >= 1, at a Walsh function) |
| Step 2 | (d/ds) b(s,t-s) = -pN; b(0,t) <= 0 by Jensen; b(t,0) = -p kappa_* t; averaging on (0,t/2) | OK |
| Step 3 | Q <= (1+4l)N = (4L+5)N; (2/t)^{1/L} <= e because log 2 < 1 | OK |
| (A2) | f = int_0^infinity P_t Delta f dt (no mean value); (A1) for Delta f in T_d | OK |
| Theorem B | k >= m_p E h Delta h; identity 1/2 E(...)(...) = 1 - E Phi(f)P_s f; Hoelder; both cases | OK |
| 4.8 | real parts of scalar products throughout; elementary symmetric polynomials keep the level, CLT | OK with issues 2, 3 |

## 4. The points that decide the validity (own derivations)
**4.1 Lemma 2.** Fix x, let rho = e^{-T}; W(y) = prod_i(1+rho x_iy_i) is a product probability density, so P_Th(x) = E_W h. In the variable y_i the function u has two values with
probabilities (1+-rho)/2, so its W-variance in y_i is (1-rho^2)(D_iu)^2, and (D_iu)^2 does not depend on y_i. With Pi_i = projection onto W-mean zero in y_i and 1/(1-rho^2) = 1+c_T:
E_W(D_iu)^2 = (1+c_T)||Pi_iu||^2. For i != j, Pi_iD_j = D_jPi_i (different variables), so E_W(D_iD_ju)^2 = (1+c_T)^2||Pi_iPi_ju||^2, and <Pi_iu,Pi_ju> = ||Pi_iPi_ju||^2 because the Pi_i are
commuting orthogonal projections. For A = (1+c_T) sum Pi_i: <Au,u> = P_TGamma(u)(x), ||Au||^2 = (1+c_T)^2 sum||Pi_iu||^2 + sum_{i!=j} E_W(D_iD_ju)^2 = P_TGamma_2(u)(x) + c_T P_TGamma(u)(x).
Cauchy-Schwarz <Au,u>^2 <= ||u||^2||Au||^2 is the claim. (For c_T -> infinity, i.e. T -> 0, the inequality becomes weak; this is the only source of the logarithm.)

**4.2 Theorem C.** On T = T_1+L(t-t_1), l = L+1: d/dt log B = -2q(N+(l/2)kappa), so Q = N+(l/2)kappa. With Lemma 4: d/dt N <= -(1+L)Cov(theta,mu) - 2qVar(theta) + 2c_TN,
(l/2)(d_t+L d_T)kappa = (l/2)(l d_Tkappa - 2Cov(theta,mu)) <= -(l^2/(2q))Var(mu) - l Cov(theta,mu). The sum of the Cov coefficients is -2l, so Q' <= -(1/(2q))Var_pi(2q theta + l mu) + 2c_TN <= 2c_TQ, as
kappa >= 0. Since 2c_tau = d/dtau log(1-e^{-2tau}), Gronwall gives Q(t) <= (1-e^{-2T_1})^{-1/L}Q(t_1). The factor 1/L appears because dT = L dt.

**4.3 Choice of L and price of the start.** From (4.2), d <= (1-e^{-2T_1})^{-1/L}Q(t_1). The start (t_1,T_1) lies on the diagonal s -> (s,t-s), where log B has slope -pN and falls by at most p kappa_* t;
the average over (0,t/2) gives N(t_1,T_1) <= 2kappa_* with T_1 >= t/2, so 1-e^{-2T_1} >= t/2. By (vi), Q(t_1) <= (4L+5)N(t_1,T_1). So d <= (2/t)^{1/L}(8L+10)kappa_*: a larger L makes the first factor small, but
costs a factor L. L = log(e/t) makes the first factor <= e, and d <= 18e log(e/t)kappa_*. With this start no other L does better (L(2/t)^{1/L} is smallest at L = log(2/t)).

**4.4 Uniformity in p.** p enters only through q = p/2 in (1,2] and a = q-1 in (0,1]. Lemma 3 needs only 0 < a <= 1 (at a = 1 it is an equality), Lemma 4 (vi) has the constant 8 for all a, and the constants in 4.6
do not contain p. So Theorem A holds with one absolute constant for 2 <= p <= 4, also as p -> 2. For p > 4 (a > 1) the inequality of Lemma 3 reverses (both the diagonal terms and the AM-GM brackets change sign), so the method stops at p = 4.

## 5. Issues (replacement text, complete)
**Issue 1 (improvement, recommended). Theorem B holds with an absolute constant for 2 <= p <= 4.** Section 1, replace Theorem B by:
> **Theorem B.** There is an absolute constant c > 0 such that for all 2 ≤ p ≤ 4, all n ≥ d ≥ 1 and all f ∈ T_d
>   (B1) E|f|^{p−2}f·Δf ≥ c (d/log(ed)) E|f|^p;   (B2) ‖e^{−tΔ}f‖_p ≤ exp(−c d t/log(ed))‖f‖_p for all t ≥ 0.

Section 4.7, replace "So it lies in [m_p,M_p] with 0 < m_p ≤ M_p < ∞." by:
> By the Cauchy–Schwarz inequality (h(α)−h(β))² = (∫_β^α h'(s)ds)² ≤ (α−β)∫_β^α(p²/4)|s|^{p−2}ds = (p²/(4(p−1)))(α−β)(Φ(α)−Φ(β)), so the quotient is ≥ m_p := 4(p−1)/p² ≥ 3/4 for 2 ≤ p ≤ 4. As a function of (p,α,β) it is continuous on
> [2,4]×{α²+β²=1}, also at the diagonal (by the mean value theorem), so it is ≤ M for some absolute M. We use m_p ≥ 3/4 and M_p := M below; then all constants are absolute. For p = 2 the claims follow from orthogonality.

(Numerically sup of the quotient = 1.125 for p = 4. In the case s = 1 the text gives k ≥ m_p/(2^p+1) ≥ 3/68.) Then (A2) also follows from (B1) by Hölder's inequality.

**Issue 2 (to be fixed). Section 4.8, Hilbert space values, Theorem B.** For vectors the quotient has no limit at the diagonal; it depends on the direction. Replace "In 4.7 the quotient is taken for vectors α, β in a plane; the same compactness argument works." by:
> In 4.7 all products are real parts of scalar products, and the quotient is taken for vectors α ≠ β, which span a real subspace of dimension at most 2. It is positive, because |x|^p/p is strictly convex and h is injective, and homogeneous of degree 0. Near a diagonal
> point (x,x) with 2|x|² = 1, for α−β = εv, |v| = 1, ε → 0, it tends to (|v_⊥|²+(p−1)v_∥²)/(|v_⊥|²+(p²/4)v_∥²) ∈ [4(p−1)/p², 1] uniformly in x and v, where v_∥ = Re⟨v,x⟩/|x| and v_⊥ = v−v_∥x/|x|. So it lies between two positive constants, which do not
> depend on H, and by the same argument with p ∈ [2,4] as a further variable not on p either. For y, z ∈ H, |y| ≥ |z|, and θ = 2/p ∈ [½,1] we have h^{-1}(y)−h^{-1}(z) = |y|^{θ−1}(y−z)+(|y|^{θ−1}−|z|^{θ−1})z; the first term is at most 2^{1−θ}|y−z|^θ, because |y−z| ≤ 2|y|, and the second at most |z|^θ(1−|z|/|y|) ≤ |y−z|^θ. So
> |h^{-1}(y)−h^{-1}(z)| ≤ 3|y−z|^{2/p}, which gives 1 ≤ (3^p+1)V in the case s = 1.

**Issue 3 (to be completed). Section 4.8, Gauss space.** Section 1 claims all three theorems, 4.8 only A and B. Add at the end of 4.8:
> Theorem C also holds for such f: for T > 0 the function 𝒬(t) = 𝒩+(ℓ/2)κ is a quotient of the integrals E g^aG, E g^aΔg and E g^q with a = q−1 > 0, which converge for the approximating functions on the cubes (all their moments are bounded). So the inequality passes to the limit.

**Issue 4 (to be fixed). Section 8, proposed sheet text.**
(a) The sheet already has an item (viii) (Gauss space); the new item must be (ix).
(b) Wrong word: "the function $\log B$ increases by at most $-p\log\|e^{-t\Delta}f\|_p$" must read "the function $\log B$ decreases by at most $-p\log\|e^{-t\Delta}f\|_p$" (its slope along $s\mapsto(s,t-s)$ is $-p\mathcal N\le0$).
(c) Replace "and for $2<p\le4$ also $\|e^{-t\Delta}f\|_p\le\exp(-c_pdt/\log(ed))\|f\|_p$ for all $t\ge0$. The constants do not change for functions with values in a Hilbert space, and the same holds in Gauss space." by (uses issue 1):
> and also $\E|f|^{p-2}f\,\Delta f\ge\frac{c\,d}{\log(ed)}\E|f|^p$ and $\|e^{-t\Delta}f\|_p\le\exp\big(-\frac{c\,d\,t}{\log(ed)}\big)\|f\|_p$ for all $t\ge0$. The same holds, with absolute constants, for functions with values in a Hilbert space, and in Gauss space; so for $2<p\le4$ statement (G) of (viii) holds with $c\,d/\log(ed)$ in place of $cd$.

(d) After "for $p>4$ nothing new is claimed." add: "The form inequality with the factor $(1+\lfloor\log_2d\rfloor)^{-2}$ and the case of Hilbert space values are already in \cite[Theorem~1]{Cort26}, for all $p\ge2$."

**Issue 5 (cosmetic). Section 6, first bullet.** After "(improvement of (log d)² to log d for 2 < p ≤ 4 …)" add: "(B1) improves the form inequality Re E⟨|f|^{p−2}f,Δf⟩ ≥ λ‖f‖_p^p of [Cort26, Theorem 1, (1)], which also holds for Hilbert space values." In the second bullet the bound for t ≥ 1 is immediate: P_{t_0} is a contraction from L² to L^p for t_0 = ½log(p−1) ≤ 0.55, so ‖P_tf‖_p ≤ e^{−(t−t_0)d}‖f‖_2 ≤ e^{−0.45td}‖f‖_p.

**Issue 6 (cosmetic). Section 4.6, Step 3.** (2/t)^{1/L} ≤ e, because log(2/t) ≤ log(e/t); so d ≤ 18e·log(e/t)·κ_* and c = 1/(18e) for 0 < t ≤ 1.

## 6. Comparison with Cortooms (Hexagon 2612.03357v2) and the sentences of the sheet N213 that change
Cortooms, Theorem 1 (2 ≤ p < ∞, Hilbert space values): Re E⟨|f|^{p−2}f,Δf⟩ ≥ λ‖f‖_p^p, ‖P_tf‖_p ≤ e^{−λt}‖f‖_p, ‖Δf‖_p ≥ λ‖f‖_p with λ = (p−1)d/(256p²(1+⌊log₂d⌋)²). His Theorem 5: no rate above (2/p+o(1))d is possible.
- For 2 < p ≤ 4 this text improves all three bounds from d/(log d)² to c·d/log(ed), and the heat bound for 0 < t ≤ 1 to c·d/log(e/t): for t ≥ d^{−ε} the rate is ≥ c·d/(1+ε log d), and for t of order 1 the full rate.
- For p > 4 nothing changes; the inequality of Lemma 3 reverses for a = q−1 > 1.
- The conjecture (rate c_pd) stays open for every p > 2; no example shows that a logarithm is necessary.

**Sentences of the sheet that change (exact text; "(ix)" is the new item, Section 8 of the text with issue 4):**
1. *Literature status:* replace "the best known rate is $c_p\,d/(\log d)^2$ in place of $c_p\,d$: Cortooms \cite{Cort26} (preprint)." by "the best known rate is $c_p\,d/(\log d)^2$ for all $p\ge2$ (Cortooms \cite{Cort26}, preprint) and, for $2<p\le4$, $c\,d/\log(ed)$ with an absolute constant $c>0$ (this project, see (ix))."
2. *Our progress:* at the end add "; for $2<p\le4$ the rate $c\,d/\log(ed)$, one logarithm better than \cite{Cort26}" and the state of the checks (hostile audit passed; blind reconstruction: state it).
3. *Previous results, item on \cite{Cort26}:* at the end add "For $2<p\le4$ the factor $(1+\lfloor\log_2d\rfloor)^{-2}$ is improved to $1/\log(ed)$ in (ix)."
4. *Previous results, "What remains open":* replace "The conjecture for every $p>2$, that is, the removal of the factor $(\log d)^2$; also its analogue in Gauss space, in dimension $m\ge2$." by "The conjecture for every $p>2$: for $2<p\le4$ the removal of the last factor $\log(ed)$, see (ix), for $p>4$ the removal of $(\log d)^2$; also its analogue in Gauss space, in dimension $m\ge2$ (for $2<p\le4$ it holds with the factor $\log(ed)$, see (ix))."
5. *Item (viii):* replace "For $p>2$ statement (G) is open." by "For $p>2$ statement (G) is open; for $2<p\le4$ it holds with $c\,d/\log(ed)$ in place of $cd$, see (ix)."
6. *"Still open" (Our progress):* replace "the conjecture for every $p>2$ on the full range of levels (for $p=6,10,14,\dots$" by "the conjecture for every $p>2$ on the full range of levels (for $2<p\le4$ only a factor $\log(ed)$ is missing, see (ix); for $p=6,10,14,\dots$".
All other sentences of the sheet stay correct.

## 7. What was not checked
Section 5 of the text (remarks on the last logarithm, the flat-space identity from notes_A.md; marked there as heuristic or as remarks, not used in the proofs), notes_A.md, the constructor's own numerical code, the paper of Poon.
My numerical checks are in `n213_A_audit_code/`: `check_lemmas.py` (Lemmas 2–4 and Theorem C for random f, n = 6), `check_dG.py` ((4.1) and Lemma 1), `adversarial.py` (Theorem C's differential inequality, (A1), (A2) optimized over f, n ≤ 10), `check_42.py`
((4.2) optimized over f), `two_point.py` (two-point inequality for scalars and vectors in the plane).

## 8. Does this answer the question of the sheet? Novelty and credit
(1) No. The heat smoothing conjecture of Mendel and Naor for real functions, rate c_pd, stays open for every p > 2. New: for 2 < p ≤ 4 one of the two logarithms of the best known rate is removed (rate c·d/log(ed), absolute c), and in the heat bound for
0 < t ≤ 1 the loss is only log(e/t). Open: the last logarithm for 2 < p ≤ 4, both for p > 4.
(2) A search on 30 December 2026 found no rate better than that of Cortooms (17 December 2026) for p > 2. The proof is different from his (no random restriction, no hypercontractivity): a two-parameter version of the monotonicity of parabolic frequency functions
(Poon 1996) with a Γ_2-type inequality for the kernel of e^{−TΔ} (Bakry–Émery calculus is related). As far as I can tell Theorem C and the rate d/log(ed) for 2 < p ≤ 4 are new. Credit for the form inequality and the case of Hilbert space values belongs to Cortooms.
