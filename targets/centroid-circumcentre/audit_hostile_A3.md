Curated by Paata Ivanisvili

# Hostile audit A3: `constructor_A3.md` (N121, Theorem 10: centroid and circumcentre of every convex body)

**Object:** `constructor_A3.md`, md5 31100391422b5e78ab7aaed74c0179e9; `code_A3/one_sided.py` b57a1382a91354c7c87d7db343b62810, `code_A3/large_d_one_sided.py` d29442d9faf38b4e3fca55378513ec38. Started 22 December 2026, 06:17 PT; verdict 06:57 PT; final 06:58 PT. No `blind_*` file was opened except `blind_statements_A3.md`.

## 1. Verdict

**Theorem 10: VALID.** For every d ≥ 3 and every convex body K ⊂ R^d: |g(K)−o(K)| < c_d·R(K), and c_d is optimal. No fatal, major or minor error in the proof. Four remarks on the wording (Section 7); none changes a statement.

* *Reduction (Sections 3–6 of the text).* I re-derived every line. It needs no extremal body, no compactness and no equality discussion: for a fixed body K and a fixed direction v the integral of ⟨x,v⟩−γ over K is split into finitely many convex pieces, and each piece is estimated directly. So no convex body is left out, and the number of contact points plays no role.
* *One-variable part (Sections 7, 8).* Verified twice: the constructor's programs were read line by line and rerun, and an own program with other formulas, another quadrature and another arithmetic proves (F0)–(F7) **for each 3 ≤ d ≤ 1000 and, in one computation, for all d ≥ 100**. The two ranges overlap, so the theorem does not depend on the constructor's programs.
* *Novelty:* new as far as I can tell for d ≥ 3 (Section 8).

## 2. The reduction, line by line

| Place | What was checked | Result |
|---|---|---|
| Sec. 2 | (2.1) ⟺ (Def); (2.2) ⟺ 𝔈′(0) = 0; (F2) ⟺ κh² > 1; 𝔈(0) = 0 | correct |
| (3.1)–(3.3) | signs for x_v < 0; equality cases of the Cauchy–Schwarz inequality, also for y_h = 0 | correct |
| Lemma G, Case 1 | x is an interior point of 𝒦, so the first-order condition holds for **all** y ∈ conv P; 𝔹(x,p_j) = 𝔹(x,x); x = p_j is excluded by (F1); |J| ≥ 2, |x| < 1; (a)–(d) | correct |
| Lemma G, Case 2 | separation at level 0 because 0 ∈ conv P and 𝒦 is a cone; x_0 ∈ 𝒦; the only possible points on the line Rx_0 are ±x_0/|x_0|; the lower one is excluded by (F1), the upper one is p_*; J is not empty and |J| ≥ 2 by the last statement of (b); 𝔹(−λ_*p_*,p_j) = 0; semidefinite Cauchy–Schwarz | correct, also if 𝔹(x_0,x_0) = 0 |
| Sec. 4, low points | Lemma B of [A] for y ∈ K with ⟨y,v⟩ ≤ −ε; strictness if h_K(v) = 1 | correct |
| Sec. 4, pieces | the 𝒞_j cover R^d and overlap in hyperplanes (n_i ≠ n_j, 𝔹 non-degenerate); p_j ∈ 𝒞_j, −p_j ∉ 𝒞_j, so K_j∩Rp_j = [0,p_j]; (4.2); polar coordinates (4.3); s²+τ² ≤ 1; (4.2) ⟹ (C) | correct |
| Theorem from Prop. 11 | some K_j has interior points; (s,τ) = (0,1) only for ω = v, a null set because d−2 ≥ 1 | correct; here d ≥ 3 is used |
| Sec. 5 (i) | (5.1); τ ≤ 0; s ≥ s_max by the triangle inequality on the sphere, (5.2) | correct |
| Lemma H | M° ⊂ M″; R′∩{ℓ ≤ γ} = conv{0,(1,0),c_R,c_L} ⊂ M°, also if the two rays meet at t with ℓ(t) = γ or do not meet; M″ = N(χ_1,χ_m) or a triangle; (5.3), (5.4) from the formula for triangles (recomputed); χ_2 ≤ χ_m, so u_{χ_2} **is** a direction of M and (C) may be used | correct |
| (6.1), (6.2) | dχ = −z²dX; (z^d)′ = −dXz^{d+2}; lower bound z(X_2)^d/d | correct |
| Central slice | ℓ(u_χ) = cosψ, sinχ = cos(φ+ψ); (C) ⟺ tanψ ≥ ρT; w′ recomputed; ψ_1 < π/2−φ ⟸ s < γ; w(ψ_1) = 𝔈(s) | correct |
| Sec. 6 (a) | Step 1: cotχ_h < θτ from κh² > 1; ℓ ≥ h on the added arc. Step 2: dW/dτ′ ≥ z_*^d(1/d−θ(ℓ_*−h)) ≥ 0 by (F4); the case θτ′ = X_1 by (F5) | correct |
| Sec. 6 (b), (c) | s = 0; s < 0: θτ ≥ θc, ψ_2 ∈ [−a_0,a_0], replacement by max(ψ_*,−a_0), cos(φ+ψ) > 0 because ε < h; max over ψ also if ψ̂ < −ψ_1 | correct |
| Optimality | [A], Section 7 (verified before) | correct |

*Example, two contact points ±p with ⟨p,v⟩ = s > 0.* Here Case 2 applies, a_j = ±p, and the two pieces are separated by the hyperplane 𝔹(p,·) = 0, which makes the angle arctan(ρT) with the plane spanned by v and p^⊥∩v^⊥. The sum of the two extremal values is 𝔈(s)+𝔈(−s) = E_d(s), the function of the verified supplement A2 (30 digits, d = 3, 4, 9, 60). So Theorem 10 refines Proposition 9 of [A2]: both summands are negative.

## 3. Own verification of (F0)–(F7): `code_audit_A3/own_check.cpp`

**Formula.** Notation of Section 8 of the text, but for every d ≥ 3: β = r_0² = 1/h²−1, A = 1+β, ε_1 = dβ/2, η = 1/(d−2), K = ndr_0³/3, ν = 1/((n−1)r_0) = (1+η)2ε_1/(3K), ω = (n−1)Tr_0, p(y) = (1−ηy)^{1/η}, G as in (8.2), x_* = C_*ω, C_* = ρ/((n−1)β). Then
 D(ω) = −nd𝔈(s)/(h^dc^{n−1}) = b−∫_{x_*}^{x_1}p(ωx)G(x)dx, b = c(1−ς)^d(1−ηωx_1)^n.
∫_0^1G = 1 is (2.1), and C_*G(0)+∫_0^1xG dx = L_0 := 1+η+ν√A is 𝔈′(0) = 0. Split the integral at 0 and 1 and use these two identities:

 D/ω² = Q_1−Q_2+Q_3+Q_4, with

 Q_1 = (b−1+ωL_0)/ω² = −½ν²λ(ν²ω²)+ν²c√A[s/(1+c)−c√A·Λ_1(ς)/d]−(1+η)[m/(1+x_1)+ηx_1²Λ_1(ηωx_1)]+L²E_2(−ωL),
 Q_2 = ∫_0^1x²q(ωx)G(x)dx, q(y) = (p(y)−1+y)/y²,
 Q_3 = −ω^{−2}∫_1^{x_1}p(ωx)G dx = (m/(1+x_1))²∫_0^1t(2+(x_1−1)t)H(ξ)p(ωξ)dt, ξ = 1+(x_1−1)t, H = G/(1−x²),
 Q_4 = ω^{−2}[∫_0^{x_*}p(ωx)G dx−x_*G(0)] = −C_*²ω∫_0^1t·p_1(C_*ω²t)G(C_*ωt)dt−C_*³ωG(0)∫_0^1t²[Γ+(1−Γ)/Y]dt, Y = (C_*ωt)², Γ = G/(G(0)(1−x²)) at x = C_*ωt, p_1(y) = (1−p(y))/y.

Here b = e^{−ωL}, L = ½ν²ωλ(ν²ω²)+νc√A·Λ(ς)+(1+η)x_1Λ(ηωx_1), λ(u) = log(1+u)/u, Λ(u) = −log(1−u)/u, Λ_1(u) = (Λ(u)−1)/u, E_2(u) = (e^u−1−u)/u², m = (x_1²−1)/ω = (1+η)(2/(3K))cA^{3/2}(1−ς/2)/(1−ς)².
Nothing is singular at ω = 0. No derivative of 𝔈 is needed. λ decreases, Λ, Λ_1, E_2 increase, p and q decrease in y and in η (q = 0 for d = 3), and Γ, −Γ′ decrease in Y; so all these functions are enclosed by their values at the ends of an interval. (Limit for d → ∞, ω → 0: 1/6−1/10+1/6 = 7/30.)

**Program.** C++, double precision, each operation widened outwards (one unit in the last place; four for exp, log1p, atan). Integrals: first-order Riemann sums of interval values. h is enclosed with the recursion mC_m = sin a·cos^{m−1}a+(m−1)C_{m−2}. The program shows D/ω² > 0 or D > 0 on cells that cover the whole range of ω. ρ is computed from (2.2); its agreement with (8.4) is tested.

| Range | Result |
|---|---|
| each d with 3 ≤ d ≤ 1000 | (F0)–(F6) verified, (F7) for d = 3, empty for d ≥ 4; 172173 cells |
| all d ≥ 100 at once: ε_1 ≤ 0.22677 (40 intervals), β ∈ [0,4.54·10⁻³], η ∈ [0,1.021·10⁻²], 1/d ∈ [0,0.01] | (F6) verified, 14417 cells; K ∈ [0.8328,1.0045], C_* ∈ [0.4101,0.5372]; (F0)–(F5) and "(F7) is empty" follow as in Section 8 (s_max < 0.4472, s_max > 1.12ε_1) |
| the same for all d ≥ 1000 | (F6) verified, 15011 cells; K ∈ [0.9192,1.0006], C_* ∈ [0.4144,0.4641]. The constructor has [0.9190,1.0004] and [0.4138,0.4650]; the enclosures are consistent |

The bound ε < 0.2260 for d ≥ 100 is (6.1) of [A]. Running time about 5 minutes and 15 seconds.

## 4. The constructor's programs

* **What they prove.** `one_sided.py`: for each integer 3 ≤ d ≤ 999, with h enclosed as the root of (2.1): (F0)–(F5); 𝔈 < 0 on [−min(ε,s_max),0)∪(0,s_max]; (F7) for d = 3. `large_d_one_sided.py`: for all (ε_1,β,η) ∈ [0,0.1051]×[0,2.11·10⁻⁴]×[0,1.003·10⁻³], with K and C_* defined by the two identities, D″ > 0 for |ω| ≤ 0.36 and D > 0 for all other ω with x_1² ≥ 0, x_* ≤ 1. These boxes contain the parameters of every d ≥ 1000.
* **Reading.** Both programs do what the text says. Checked in particular: the Taylor bound uses U⁺ and both ends of the interval; the end −ε is included by an upper bound for arccos; the relative factors θ and their error δ·∫|·|, also for x > 1; the second derivative of the integral with moving ends; the expansion of d·log(1−ς) and (1/η)log(1−ηy). Both use D(0) = D′(0) = 0, which is exact.
* **Rerun:** "ALL VERIFIED", 404460 cells, 286 s; "ALL VERIFIED", 28617 cells, 17 s.
* (7.1), (7.2) agree with automatic differentiation of (2.3) (80 digits), (8.1)–(8.3) with (2.3) (76 digits), (8.4) with (2.2) (40 digits): `code_audit_A3/identities.py`.
* Section 8, "The other facts": all numbers recomputed by hand; correct.

## 5. Attacks that failed

1. **Few or degenerate contact sets.** `cells_exact.py`: 2250 random contact sets in R³, R⁴, R⁵ with 2 to d+2 points and 660 degenerate ones (x_0 on the boundary of 𝒦, p_* ∈ P). (a)–(d), (4.2) and −p_j ∉ 𝒞_j hold in all cases. For 8485 polytopes, also thin ones, the pieces were integrated exactly: the largest value of ⟨g(K_j),v⟩−γ is −0.0076, the largest value of ⟨g(K),v⟩−γ is −0.0151. (A first version with sampled directions, not kept, gave a few small positive values. I evaluated the same bodies exactly, 8976 for d = 3 and 2961 for d = 4: the largest value of a piece is −0.0197. So these were sampling errors.)
2. **Planar inequality without Section 6.** `planar.py`: V(χ_1,χ_2) on a grid of all admissible (s,τ,χ_1,χ_2) for d = 3, 4, 5, 10, 40, 200 is negative, close to 0 only near s = 0, τ = 1. Random convex polygons with (C): negative.
3. **Search near the extremal bodies.** `climb.py`, d = 3, 4: thin polytopes with slightly tilted contact points; best values 0.5902 < c_3 and 0.6706 < c_4.
4. **d = 2.** (F3) fails, and the null-set argument fails too. The text does not claim d = 2.

## 6. Is the statement what the sheet asks?

Yes. Item (1) under "What remains open" of the sheet N121 asks whether |c(K)−o| ≤ c_dR for every convex body if d ≥ 3. Theorem 10 answers it, with strict inequality. It contains Theorem C (a), (b), (c) and Theorem D of the sheet for d ≥ 3: o ∈ aff P gives (a), and c_d < √((d−1)/(d+1)) gives (c). So G_d = c_d for every d ≥ 2. Those older parts keep their own value: the proofs of (a), (b), (c) use no computer.
It does not answer items (2)–(4). For the diameter it gives, with Jung's theorem, c_d/2 ≤ sup|g−o|/diam K ≤ c_d√(d/(2(d+1))); this is not sharp.

## 7. Remarks (wording only; no correction of a statement)

* **R1.** Section 1, "does not use [A2] except for two formulas": the text uses (2.2), (3.1), (3.2), (4.3), the substitution of Section 4 and the bound ε < 0.105 of Section 6 of [A2]. All are elementary and were recomputed here.
* **R2.** Section 5 (i): add the trivial cases ℓ(u_χ) ≤ 0 for χ > π/2, s ≥ 0, τ ≤ 0, and ℓ(1,0) = s < h for χ = 0.
* **R3.** Section 9, "Equality in the limit occurs only for s = 0, τ = 1, i.e. for thin bodies …" is a remark without proof. The computation shows it for the planar problem, not for sequences of bodies. It must not go on the sheet.
* **R4.** The range of the computation can be stated in a better way: 3 ≤ d ≤ 99 one by one, and all d ≥ 100 in one computation (Section 3).

## 8. Novelty

Searches on 22 December 2026, 06:50–06:56 PT (web and arXiv: centroid, centre of mass, circumcentre, Chebyshev centre, smallest enclosing ball, convex body, higher dimension): only the planar results of Eggleston (1969), Dutkevich (1976) and Scott (1989), and the work on the boundary centroid by Nazarov–Ryabogin–Yaskin and by Myroshnychenko–Ryabogin–Tatarko–Yaskin. **Verdict: new as far as I can tell for d ≥ 3.** I did not find the decomposition of a body by an indefinite quadratic form in this context.

## 9. Wording that I accept for the sheet

```latex
\begin{theorem}[centroid and circumcentre]
Let $d\ge3$. For every convex body $K\subset\R^d$ we have $|g-o|<c_dR$, and the constant $c_d$ is sharp for every $d\ge3$.
\end{theorem}
\noindent For $d=2$ the inequality $|g-o|\le c_2R$ is the theorem of Dutkevich and Scott quoted in Section~\ref{sec:prev}. So $c_d$ is the best
constant in every dimension. The last step of the proof, an inequality for one explicit function of one variable, was checked by a rigorous
computation (interval arithmetic): for each $3\le d\le99$ separately, and for all $d\ge100$ at once after a rescaling. Everything else is proved
by hand.
```

Status of N121 after the record: still partial (items (2)–(4) stay open).

## 10. Files

`code_audit_A3/`: `own_check.cpp`, `own_check_output.txt` (Section 3; `./own_check 3 1000 0`, `./own_check 3 2 100 40`, `./own_check 3 2 1000 40`); `identities.py`, `cells_exact.py`, `planar.py`, `climb.py` with outputs (tests; no proof uses them); `rerun_constructor_programs.txt`.
