Curated by Paata Ivanisvili

# N213, constructor Q: hostile audit of Theorems Q1, Q2, Q3

Audited text: `EX/n213_Q_audit_version.md` (md5 8ca7cf70fa088dd3856c127dcbccd3ac). Started 30 December 2026, 02:38 PT; finished 03:02 PT.
Not read: blind reconstructions, other audits of this target, notes of the constructor. Read because the text cites it: `targets/heat-smoothing-7/constructor_A.md` (Lemma 3, 4.1, 4.8). Read for novelty: the sheet, Cortooms (Hexagon preprint 2612.03357v2, complete), Heilman–Ivanisvili (arXiv 2612.36345, introduction), Wu–Yu (arXiv 2611.13040, statements and Remark 1).

## 0. Verdict per claim
- **Theorem Q1 (a), (b), (c): VALID.** No gap found. All constants depend on p only. Two places are completed below (Issues 2, 3); they do not change the statement.
- **Theorem Q2: VALID.** The remark in brackets ("one average alone allows only exponents ≤ 2") is true but has no proof in the text; a proof is given (Issue 4). The case m = 0 is known (Issue 5).
- **Theorem Q3: the identity is VALID** for every reversible Markov semigroup on a finite set. **The last sentence of Q3 is VALID WITH FIXES:** it is true on the cube for 0 ≤ c ≤ 1, and false for general symmetric semigroups (explicit example, Issue 1).
- Propositions 1 (also on the cube), 2, 3, 4 and Lemmas 1–3: VALID.
- "New for p > 4": right as far as I can tell (Section 6). No fatal issue.

## 1. Table of steps
| step | what I checked | result |
|---|---|---|
| §2, g ≥ c_0 > 0 | the degree-D Hermite part of z ↦ u(e^{−T}x+σz) is σ^D u^{(D)}(z), so g ≥ σ^{2D}e^{−2D(t_1+s)}‖f^{(D)}‖₂², uniformly for s in compact sets; needs T ≥ T_1 > 0, which holds | ok |
| §2, derivatives, s = 0 | only asserted in the text; proof in Issue 2 | ok, complete it |
| §3 (1), (3.1) | g'' = 2ρ_0𝖫g'−ρ_0²𝖫²g+4N_2, K_j'', law of X_{j−1} given X_j = K_{j−1}^r/K_j | ok |
| §3 (2)–(4) | symmetry of 𝖫_J, weights q_j = r^{m+1−j}, both square identities expanded, telescoping q_j = rq_{j+1} | ok |
| Prop. 1 on the cube | same algebra; own program, m = 1, 2, 3 | ok |
| §4 Lemma 1 | Bochner after X = C^{1/2}Z; also for singular C (some e_j = 1) by continuity | ok |
| Lemma 2, (4.1), (4.2) | ω̂_{j+1} = ω_j/r−as_j; induction for G_j, δ_j | ok |
| Prop. 2 | ∇v_j−2∇w_j = −∇ψ_j and ∇v_j−2∇log H_j = ∇ψ_j; the (Ψ⊗Ψ)-form; telescoping of 𝔞_l; covariance = Hessians | ok |
| Prop. 3 | main term 2a(1−a)y_j² per level; every other term has a factor ≤ M(r,m)/λ; only Cauchy–Schwarz in Hilbert–Schmidt norms, so no n | ok |
| §5 (Q2) | κ_0 = ρ_0ν_0 replaces the t-move; m = 0 needs no λ | ok |
| §6 Lemma 3 | 1+c_T = (1−e^{−2T})^{−1}, E\|∇²v\|² = <N(N−1)v,v>; vector values | ok |
| Prop. 4 | (i) 𝔼ν_j ≤ 0 by iterated (4.1); (ii); (iii) at s = 0 the density is g^q and \|∇g\|² ≤ 4gG | ok |
| §7 (a) | starting point s_1, Gronwall, L = log(e/t), Jensen for F(s) ≤ E\|P_{t_1+s}f\|^p, C_f only at s → ∞ | ok |
| §7 t ≥ 1, (b) | [t] ≥ t/2; splitting at t = 1/d | ok |
| §7 (c) | two-point bounds for vectors, X, Y correlated, cases s < 1 and s = 1 | ok, complete it |
| §8 | full recomputation; coefficient (ρ+κ)² | ok |

*Order of the constants:* p → q = p/2 → m (fix one, e.g. the least m ≥ 0 with q < 2^{m+1}) → r, a → M(r,m) → λ_0(r,m) → c_p. Then t → L = log(e/t); then f → s_1, T_1 (depend on f and t, but no bound uses more than T_1 ∈ [t/2,t]); C_f is used only in the limit s → ∞.

## 2. Issues, each with the complete text of the fix

### Issue 1 (to be fixed; statement of Q3, last sentence)
"So an outer average never costs convexity: log F is convex as soon as …" follows the sentence on the cube, but Q3 is stated for all symmetric Markov semigroups, the condition 0 ≤ c ≤ 1 is not repeated, and "for every point X" must also say for which R.
*In the generality of Q3 it is false.* Star graph with 400 leaves, uniform measure on its 401 points, 𝖫 = graph Laplacian (rate 1 on every edge), h_s = h with h = 4.8 at the centre, 1 on 200 leaves, 9 on the other 200; c = ½, κ = 0, ρ = 1, R_0 = 0. Then s ↦ log(P_{R−κs}h_s)(X) is constant for all X, R. But with the weights h^{3/2} (200·1, 200·27, 10.516), A = 3.8, −0.4667, 16.667 and Y = ½A+A_{1/2} = 3.0909, −0.5030, −26.518 one gets
(log F)''(0) = (3/2)E_ΠYA−((3/2)E_ΠA)² = −0.2757−0.1795 = −0.455 < 0 (program `star.py`, also by finite differences).
*Text of the fix (replace the last two sentences of Q3).*
> On the cube E_ΠMY ≥ 0 for 0 ≤ c ≤ 1. Hence, on the cube and for 0 ≤ c ≤ 1, an outer average does not cost convexity: let R_0+ρs ≥ 0 on an interval I. If s ↦ log(P_{R−κs}h_s)(X) is convex, where R−κs ≥ 0, for every X and every R, then log F is convex on I. (Only the second derivative at s = s_0 for R = R_0+(ρ+κ)s_0, s_0 ∈ I, is used.)
> *Proof.* Lemma 3 of constructor A with g = K, a = c gives E_Πμ(ν−ν_a) ≥ 0, where ν−ν_a = −M and μ = −Y; for c = 0 we have Y = 0. Now use Q3. ∎ (In Gauss space the same holds, because Proposition 2 with m = 0 reads E_ΠMY = 2c(1−c)E_Π(|∇²log K|²+|∇log K|²).)

Also add to Q3: "E is the mean with respect to an invariant probability measure for which 𝖫 is self-adjoint, and K > 0 (this holds if R_0+ρs ≥ 0)". The proof uses nothing else; the measure need not be uniform.

### Issue 2 (to be completed; §2, "all differentiations … are allowed, also at s = 0")
The claim is right but has no argument; near s = 0 the coefficient (1−e^{−2ρs})^{1/2} is not differentiable. *Text to insert.*
> **Lemma R.** Let S > 0 and let 𝒫_S be the set of all φ ∈ C^∞([0,S]×ℝⁿ) such that every derivative ∂_s^k∂_x^αφ is bounded by C(1+|x|)^M on [0,S]×ℝⁿ (C, M depend on k, α). (a) 𝒫_S is an algebra, stable under ∂_s, ∇, 𝖫; if inf φ > 0, then φ^σ (σ ∈ ℝ) and log φ are in 𝒫_S. (b) If φ ∈ 𝒫_S and ρ ≥ 0, then ψ(s,·) := P_{ρs}φ(s,·) is in 𝒫_S, inf ψ ≥ inf φ, and ∂_sψ = P_{ρs}(∂_sφ+ρ𝖫φ) = P_{ρs}∂_sφ+ρ𝖫ψ on [0,S]. (c) E∂_sφ = ∂_sEφ and Eφ_1𝖫φ_2 = −E∇φ_1·∇φ_2.
> *Proof.* (a) Chain rule; φ^{σ−k} has at most polynomial growth because inf φ > 0. (b) Let s > 0, e = e^{−ρs}, τ = (1−e²)^{1/2}, ψ(s,x) = ∫φ(s,ex+τz)dγ(z). Integration by parts gives ∫z·∇φ(s,ex+τz)dγ = τ∫Δφ(s,ex+τz)dγ, and ττ' = ρe². So ∂_sψ = P_{ρs}∂_sφ−ρe x·P_{ρs}∇φ+ρe²P_{ρs}Δφ = P_{ρs}∂_sφ+ρ𝖫ψ, and 𝖫P_{ρs} = P_{ρs}𝖫: the singular factor has disappeared. The right side P_{ρs}φ_1, φ_1 := ∂_sφ+ρ𝖫φ ∈ 𝒫_S, is continuous on [0,S]×ℝⁿ, so the formula also holds at s = 0. Iterate, with ∇P_{ρs} = eP_{ρs}∇. (c) Dominated convergence. ∎
> *Application.* Let f^{(D)} ≠ 0 be the component of highest degree D of f. Then |P_{t_1+s}f|² ∈ 𝒫_S, and g(s,x) ≥ (1−e^{−2(T_1+Ls)})^De^{−2D(t_1+s)}‖f^{(D)}‖_2² ≥ c_0 > 0 on [0,S]×ℝⁿ. By (a), (b) and induction all K_j are in 𝒫_S with inf K_j > 0. Since S is arbitrary, all formulas of Sections 3–6 hold for all s ≥ 0.

### Issue 3 (to be completed; §7 (c), two-point bounds for vectors)
"Homogeneity and compactness" is not quite an argument: for vectors the quotient has no limit at the diagonal (it depends on the direction of x−y), and the Hölder bound for h^{−1} is only stated. Both are true, with explicit constants. *Text to insert.*
> **Lemma V.** Let p > 2 and x ≠ y in a real or complex Hilbert space. Then
> (4(p−1)/p²)|h(x)−h(y)|² ≤ Re<Φ(x)−Φ(y),x−y> ≤ 2|h(x)−h(y)|²,  |h^{−1}(x)−h^{−1}(y)| ≤ 2^{1−2/p}|x−y|^{2/p}.
> *Proof.* By symmetry and homogeneity |x| = 1, |y| = v ∈ [0,1], Re<x,y> = cv with −1 ≤ c ≤ 1. The middle term is A = 1+v^p−c(v+v^{p−1}), and |h(x)−h(y)|² = B = 1+v^p−2cv^{p/2}. Both are affine in c, so an inequality A ≥ mB or A ≤ MB holds for all c ∈ [−1,1] if it holds for c = 1 and c = −1.
> c = 1: A = (1−v)(1−v^{p−1}), B = (1−v^{p/2})². A ≤ B since v+v^{p−1} ≥ 2v^{p/2}. By Cauchy–Schwarz B = ((p/2)∫_v^1ρ^{p/2−1}dρ)² ≤ (p²/4)(1−v)∫_v^1ρ^{p−2}dρ = (p²/(4(p−1)))A.
> c = −1: A = 1+v^p+v+v^{p−1} ≥ (1+v^{p/2})² = B, and A ≤ 2(1+v^p) ≤ 2B since (1−v)(1−v^{p−1}) ≥ 0.
> For h^{−1} let α = 2/p. The claim is (1+v^{2α}−2cv^α)^{1/α} ≤ 2^{2(1−α)/α}(1+v²−2cv). The left side is convex in c (1/α > 1), the right side is affine, so again c = ±1 is enough: 1−v^α ≤ (1−v)^α and 1+v^α ≤ 2^{1−α}(1+v)^α. ∎
So m_p = 4(p−1)/p², M_p = 2, and the constant 2 for h^{−1} in the text is right also for vectors. The map h is C¹ (p/2 > 1), so h(f) has a gradient of polynomial growth and s^{−1}E<h(f),h(f)−P_sh(f)> increases to E|∇h(f)|² as s ↓ 0; this is what "dividing by 2s and s → 0" uses.

### Issue 4 (to be completed; bracket in Q2: "one average alone allows only exponents ≤ 2")
True, but there is no proof in the text. *Text to insert.*
> **Proposition.** For every q > 2 there are n and g_0 ∈ 𝒫 with inf g_0 > 0 such that s ↦ log E(P_sg_0)^q is not convex.
> *Proof.* Let a = q−1 > 1, w_1 = 3/(8q), B > a/(q(a−1)), τ = |x|²/n, g = exp(nW(τ)) with W(τ) = −(B/2)(τ−4−w_1/B)²; so W'(4) = w_1. By Propositions 1, 2 with m = 0, ρ_0 = 1 the second derivative of log E(P_sg)^q at s = 0 is
>  Var_Π(Y)−2a(a−1)E_Π(|∇²log g|²+|∇log g|²), Π = g^qγ/E g^q, Y = 2a𝖫log g+a(1+a)|∇log g|².
> Under Π the density of τ is a multiple of τ^{−1}exp(n[qW(τ)+½log τ−τ/2]); the bracket is strictly concave, has its maximum at τ = 4, and its second derivative there is −(qB+1/32). Here |∇log g|² = 4nτW'², |∇²log g|² = 4nW'²+O(1) and Y = ny(τ)+O(1), y = 4aW'(1−τ)+4aqτW'², with y'(4) = −(5/2)aw_1 (the terms with W'' = −B cancel at τ = 4). Laplace's method: as n → ∞, n^{−1} times the second derivative tends to
>  (25/4)a²w_1²/(qB+1/32)−40a(a−1)w_1² < 0.
> Fix such an n and replace g by g_0 = g+δ; as δ → 0, F = E g_0^q, F' = qE g_0^{q−1}𝖫g and F'' = qaE g_0^{q−2}(𝖫g)²+qE g_0^{q−1}𝖫²g converge (q > 2). So (log F)'' < 0 at s = 0, and for small s > 0 by Lemma R. ∎
Check without Propositions 1 and 2 (`range_opt.py`, from F, F', F''): the limit is confirmed (q = 2.5, B = 1: −0.542 at n = 10⁵, limit −0.55), and the failure occurs already for n = 31, 14, 10, 5 if q = 2.5, 3, 4, 6.

### Issue 5 (credit; to be added)
- *Q2 with m = 0 is known:* H. Wu, L. Yu, arXiv 2611.13040 (9 November 2026), Theorem 4: on weighted manifolds with Ric(L) ≥ 0 the Rényi entropy (1−α)^{−1}log∫u_t^α of a positive solution is concave along the heat flow for α ∈ [1,2], that is, log∫u_t^α is convex for 1 < α ≤ 2. Gauss space is included (Ric(L) = Id); the integrability conditions of that theorem hold for functions in 𝒫 with a positive lower bound. (Their Theorem 3, on the heat kernel, needs a bounded gradient of the weight and does not apply.) New in Q2 is m ≥ 1. Their Remark 1 says that they do not know whether [1,2] is optimal; the Proposition in Issue 4 shows that no exponent > 2 is possible in all Gauss spaces at once.
- *§7 (c)* is the argument of Cortooms, Section 4, (7) and (8); the inequality for Re E|f|^{p−2}<f,Nf> and the Hilbert-valued case, with d/(log d)², are his Theorem 1. The sheet says so; the text should, too.
- The ray with L = log(e/t), Lemma 3 and the starting point s_1 are from constructor A (credits there: Poon's frequency function, Γ₂-calculus).

### Issue 6 (cosmetic)
1. *Choice of m.* Write "let m be the least integer ≥ 0 with q < 2^{m+1}"; otherwise c_p is not a function of p. With this m, r → 2 and λ_0 → ∞ as p ↑ 8, 16, …. If one takes the least m with q ≤ (3/2)^{m+1}, then for m ≥ 1 r stays in a compact part of (1,2), and c_p is bounded below on every bounded set of exponents. For 2 < p ≤ 4 one can always take m = 0 (for p = 4 the constant 2a(1−a) is 0, which is enough), and no λ occurs.
2. *§7 (a).* β is continuous on [0,t] and C¹ on [0,t) (at s = t we have T = 0 and g may vanish); since 𝔼θ ≥ 0, the integral over [0,t] is the limit of the integrals over [0,t'], t' ↑ t. For t ≥ 1 the constant is c_p/2; take the smaller one in the statement.
3. *All of L^p.* Q1 is stated for finite sums. Text to add: "Let p ≥ 2 and f ∈ L^p(γ;𝓗) with ∫f h_α dγ = 0 for |α| < d. Choose polynomials f_i → f in L^p and let Π be the orthogonal projection onto degrees < d. By hypercontractivity ‖Πg‖_p ≤ (p−1)^{(d−1)/2}‖g‖_2 ≤ (p−1)^{(d−1)/2}‖g‖_p, so f_i−Πf_i ∈ T_d converges to f−Πf = f. Hence (a) and the last estimate of (c) hold for f. If Nf ∈ L^p in the sense of Hermite coefficients, (b) holds, because f = ∫_0^∞P_tNf dt."

### Issue 7 (status of remarks in §9; to be marked)
Not proved in the text and not audited here, because only notes are quoted: "a certificate that is local in the chain cannot exist on the cube", "no violation of log-convexity was found numerically", "the additional S-move is expected to remove [the logarithm]", "for p ≥ 4 only an inner functional with exponent r < 4 is needed". Mark them [heuristic] or [notes], or leave them out of a paper. The rest of §9 is right: with one average the coefficient of E|∇²log g|² is 2a(1−a), negative for q > 2, zero for q = 2.

## 3. The points that decide the validity (own derivations)

### D1. The sign: why Σ_jq_{j+1}𝔼𝓡_j ≥ 0 for λ large, and why n does not enter
Two levels (m = 1), computed by hand. Let x_{il}^{(k)} := e_{il}^k𝔼∇^kw_i·∇^kw_l (k = 1, 2; full contraction) and ω̂ := ((1−a)/r−a)ρ_0. From G_0 = d_0(ρ_0ψ_0), δ_1 = 𝔼[G_0|X_1] = d_1(ω̂w_1), Lemma 1 and r²e_1²Cov(b_0|X_1) = Λ_1−re_1²𝔼[Λ_0|X_1]:
 r𝔼𝓡_0+𝔼𝓡_1 = Σ_{k=1,2}{ rρ_0²[2a(1−a)x_{00}^{(k)}+a(1−3a)x_{01}^{(k)}−a²x_{11}^{(k)}]+a[2(1−a)ρ_1²+4ρ_1ω̂+ω̂²]x_{11}^{(k)} } + (a(1−a)²ρ_0²/r)(x_{11}^{(2)}−rx_{01}^{(2)}).
Put y_0 = ρ_0(x_{00})^{1/2}, y_1 = ρ_1(x_{11})^{1/2}. As |x_{01}| ≤ (x_{00}x_{11})^{1/2} = y_0y_1/(ρ_0ρ_1), this is at least
 2a(1−a)ry_0²+[2a(1−a)−4a|ω̂|/(ρ_0λ)−ra²/λ²]y_1²−(a/λ)[r|1−3a|+(1−a)²]y_0y_1  (for each k),
which is ≥ 0 for λ ≥ λ_0(r). The bad terms −a²|∇^kw_1|² and the cross terms come from the slow level 0 and carry ρ_0² or ρ_0ρ_1; the good term of level 1 carries ρ_1². The dimension could enter only through traces, but there is none: only full contractions occur, estimated by Cauchy–Schwarz. For r > 2 the leading coefficient 2a(1−a) is negative, for r < 1 (p < 2) too; this agrees with the known failure for 1 < p < 2.
The displayed formula agrees with the direct value to 15 digits for n = 1 and 8 digits for n = 2 (`two_level.py`). For general m the same count works: with x_j = (𝔼|∇^kw_j|²)^{1/2}, y_j = ρ_jx_j, level j has the good term ≥ 2a(1−a)y_j², and every other term is at most M times ρ_i²x_ix_l or ρ_i²x_lx_{l'} (l, l' > i) or ρ_iρ_{i−1}x_lx_{l'} (l, l' ≥ i), hence at most (M/λ)Σ_jy_j², M = M(r,m).

### D2. From the differential inequality to the rate: one inequality at one time
Let f ∈ T_d∖{0}, u = P_tf, g = P_T|u|² with T > 0, L > 0, λ ≥ λ_0, and let 𝔼 be the mean with density g^q/E g^q. Then
 (★) 𝔼θ+½(1+L)Λ·𝔼|∇log g|² ≥ d(1−e^{−2T})^{1/L}, Λ := Σ_{j=0}^mλ^j(q−r^j).
*Derivation.* At s = 0: b_l = r^lb_0, so −𝔼ν_j = a𝔼|b_0|²r^j(r^j+…+r^m) = r^j(q−r^j)𝔼|b_0|², and q_jρ_jr^j = q(1+L)λ^j. So y := −b' has y(0) = 2q𝔼θ+q(1+L)Λ𝔼|∇log g|². From y' ≤ 2c_{T+Ls}y: y(s) ≤ y(0)[(1−e^{−2(T+Ls)})/(1−e^{−2T})]^{1/L} ≤ y(0)(1−e^{−2T})^{−1/L}. Since b(s) ≤ log C_f−2qds for all s, 2qd ≤ y(0)(1−e^{−2T})^{−1/L}. ∎
Now |∇log g|² ≤ 4θ gives 𝔼θ·(1+2(1+L)Λ) ≥ d(1−e^{−2T})^{1/L}. At the point s_1 of §7: T_1 ≥ t/2, L = log(e/t), (1−e^{−2T_1})^{1/L} ≥ (t/2)^{1/L} ≥ 1/e and 𝔼θ ≤ 2κ_*. Hence κ_* ≥ d/(2e(1+4Λ)log(e/t)): in (a), for 0 < t ≤ 1, one can take
 **c_p = 1/(2e(1+4Λ)), Λ = Σ_jλ_0^j(q−r^j)**, which depends on p only (2 < p ≤ 4: m = 0, Λ = q−1, c_p ≥ 1/(10e)).
The function f enters only through C_f, which disappears as s → ∞; n enters nowhere.

## 4. Numerical tests (own programs, folder `EX/n213_Q_audit_hostile_code/`)
| program | test | result |
|---|---|---|
| `props12.py` | Props. 1, 2 against 6th-order differences of log F; f with values in ℝ²; (n,m) = (1,1), (1,2), (2,1) (n = 2 tests the matrix products and the covariance term) | agreement 6–9 digits |
| `prop1_cube.py` | Prop. 1 on the cube, (n,m) = (2,1), (2,2), (3,1), (3,2), (2,3) | 8 digits |
| `two_level.py`, `first_der.py` | formula of D1; −b'(0+) of D2 | 8–15 and 9 digits |
| `q3_cube.py` | Q3 on 20 random reversible chains with non-uniform measure, real c, ρ, κ of both signs; sign of E_ΠMY on cubes | identity ok (3·10⁻⁶); E_ΠMY ≥ 0 for c = 0, .2, .5, .8, 1, negative for c = 1.2, 2 |
| `star.py` | Issue 1 | (log F)''(0) = −0.455 |
| `shell_limit.py` | Q2 where it is most endangered: n → ∞, g_0 = thin shell \|x\| = y√n, exact limit of n^{−1}log F | one average: q = 2.5, 3 fail (−1.41, −3.08); two or three averages with total exponent 3.24, 3.61, 5.83: λ = 0.25, 1, 2 fail (down to −39), λ = 5, 20 convex |
| `range_opt.py` | Issue 4, finite n | failure for n = 31, 14, 10, 5 (q = 2.5, 3, 4, 6) |
| `lambda0.py` | explicit λ_0 from "diagonal minus absolute values" | total exponent 3 (m = 1): 5.25; 4 (m = 2): 4.0; 5 (m = 2): 6.75; r = 1.5, m = 3, 5: 3.5, 4.0; limit constant 2a(1−a) confirmed |
| `diffineq.py` | b'' ≥ −2c_T(−b') and Σq_{j+1}𝔼𝓡_j ≥ 0 at λ = λ_0, 97 random tail functions, p = 6, 10, n = 1, 2 | no failure |
| `core_ineq.py`, `core_radial.py` | (★) for Hermite polynomials H_d, optimised combinations of degrees d…d+10 (scalar, ℝ²), radial tail functions for n = 6, 40, 300; p = 6, 8, 10 | smallest quotient left/right: 1.7 |

The failures for small λ show that the tests can detect a wrong statement, and that λ_0 in Q2 is really needed.

## 5. What the results say about the question of the sheet
The sheet (Mendel–Naor; form (C1), (W)) asks for the rate c_pd for real tail functions *on the cube*, p > 2. Q1 is about Gauss space, where the question is statement (G) of item (viii) of the sheet. Q1 proves (G) for every p > 2 up to one factor log(e/t), respectively log(ed), in all dimensions and with values in Hilbert spaces. Not answered: the rate c_pd for any p > 2 in dimension n ≥ 2 (n = 1 is known in the form ‖Nf‖_p ≥ c_pd‖f‖_p: Eskenazis–Ivanisvili 2023, Corollary 2); whether the logarithm is needed; anything on the cube for p > 4, where d/(log d)² (Cortooms) stays the best bound. The cube implies Gauss space by the central limit theorem, the converse is not known; so Q1 does not improve the cube. For p ≤ 4 Q1 gives nothing beyond item (ix). For t ≥ 1 part (a) was known. Status of the sheet: still PARTIAL; items to change: (G) in (viii), (ix), "What remains open".

## 6. Novelty and credit
*Does Q1 for p > 4 follow from known results? As far as I can see, no.*
1. Hypercontractivity and orthogonality: with t_p = ½log(p−1), ‖P_tf‖_p ≤ ‖P_{t−t_p}f‖_2 ≤ e^{−d(t−t_p)}‖f‖_p for t ≥ t_p. So large t are easy for every p; the content of Q1 is t ≪ 1. For small t one gets ‖P_{2t}f‖_p ≤ ‖P_tf‖_{1+(p−1)e^{−2t}} ≤ ‖P_tf‖_2^θ‖P_tf‖_p^{1−θ} with θ ≍_p t, i.e. exp(−c_pdt²) (Meyer) and only √d in (b).
2. The result of the sheet for p = 4 in place of L² in item 1: again θ ≍_p t, so exp(−c_pdt²/log(e/t)); no gain. Interpolation inside T_d between p = 4 and ∞ is not available (sheet, (vii)(d)), and |f|^{p/4−1}f or f⊗f are not in T_d.
3. Cortooms gives d/(log d)² for all p ≥ 2, hence in Gauss space. Both of his proofs lose two logarithms. I tried to optimise the domain in his Section 6 (|arg u| ≤ π/2−η(|u|) instead of a sector): one needs ∫η dϱ/ϱ ≤ C and k∫dϱ/(ϱη) ≤ cd over a range of length log d in log ϱ, and Cauchy–Schwarz gives k(log d)² ≤ C'd again [heuristic]. So Q1 is not a small variant of his proof.
4. The dimension-free Markov–Bernstein inequality in Gauss space for p ≥ 2 (Ivanisvili, note of 18 September 2026) concerns functions of degree ≤ d in L^p. Tails in L^p, p > 2, correspond by duality to approximation (Jackson) estimates in L^{p'}, p' < 2 (Eskenazis–Ivanisvili 2023, Theorem 1). So it does not give Q1.
5. Search on 30 December 2026 (web, arXiv, preprint servers): nothing newer than Cortooms, version 2 (17 December), for p > 4; Heilman–Ivanisvili (22 December) quote it as the bound for p > 2.

So "new for p > 4" is right as far as I can tell. *New as far as I can tell:* the iterated averages with m ≥ 1, Propositions 1–3, Q2 for m ≥ 1, and Q3 in this form. *To be credited:* Cortooms (form inequality, short-time comparison, Hilbert values, first rate d/polylog d), Wu–Yu (Q2 for m = 0), Poon and Bakry–Émery (frequency functions, Γ₂), Meyer and Mendel–Naor (t ≥ 1), Eskenazis–Ivanisvili (n = 1).

## 7. Not checked
The constructor's programs; the notes quoted in §9; the central limit passage cube → Gauss space for Cortooms' theorem (used only for "known before"). The constants λ_0 in Section 4 are numerical; the existence of λ_0(r,m) is proved.
Lemma 3 of constructor A (cited in Q3) was recomputed by hand: in F(x;y,z) the terms xy^a−x^ay cancel along the edges of a face, and with m = βγ, m' = αδ the rest is 2(α^{a−1}+δ^{a−1})[am+(1−a)m'−m^am'^{1−a}]+2(β^{a−1}+γ^{a−1})[am'+(1−a)m−m'^am^{1−a}] ≥ 0 for 0 ≤ a ≤ 1; the terms i = j are ≥ 0. Also tested on random functions, cubes n = 2..4.
