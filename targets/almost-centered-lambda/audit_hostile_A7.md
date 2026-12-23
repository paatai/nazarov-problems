Curated by Paata Ivanisvili

# Hostile audit A7 — N029, question (b), balls in ℝⁿ, n ≥ 3, the endpoint p = n/(n−2), all f

Tuesday 22 December 2026, 10:08 PT to 10:41 PT.
Audited file: `constructor_A7.md`, md5 49e4e871a1845f16c71b81de3a4d41d0, the same at the start and at the end. Also read: `constructor_A5.md` (the only input; Theorem 1 was derived again), `NOTE_endpoint.md`, `MAIN_READY_A7.txt`. No `blind_*` file on part 7 was opened. (I was also the auditor of parts 5 and 6, and I have read the blind reconstruction of part 6.)

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem.** For every n ≥ 3, p = n/(n−2): ‖M_λf‖_p^p ≥ (1+c_nλ)‖f‖_p^p for all 0 ≤ f ∈ L^p(ℝⁿ), 0 ≤ λ ≤ 1, with c_n > 0 depending only on n | **VALID** |
| **Corollary.** c′_nλ ≤ ε*(n,p,λ) ≤ (1+λ)ⁿ − 1 for Euclidean balls: the order is exactly λ | **VALID** |
| Lemma 1 (growth of the flux) | **VALID** |
| Lemma 2 (peaks), Lemma 3 (exchange) | **VALID** |
| Lemmas 4, 5, 6 (chains) | **VALID** |
| Section 4 (selection; (P1)–(P5); the algorithm stops) | **VALID** |
| **Proposition 7** (Σφ_k^p ≤ C_nG) | **VALID** |

**Required fixes: none.** Optional remarks: Section 6.
**Novelty:** new as far as I can tell (Section 5).
**What it means:** with N023 and item (xii) of the sheet, question (b) is answered for Euclidean balls for all n and all 1 < p < ∞: the order of the gain as λ → 0 is 1 if n ≤ 2 or p < n/(n−2), λ if n ≥ 3 and p = n/(n−2), and λ² if n ≥ 3 and p > n/(n−2).

## 2. Line-by-line check

q = p−1 = 2/(n−2), so (n−2)q = 2 and (n−2)p = n. These two identities are used everywhere, and correctly.

**The input, Theorem 1 of A5.** Used: for 0 < λ ≤ λ₀, all centres v, all r > 0 and R ≥ e²r, b(v,er) ≤ C(r/R)^β b(v,R) + C∫_{r<|w−v|<R} g|w−v|^{−2}(r/|w−v|)^β dw with cλ ≤ β ≤ Cλ, constants depending only on n. This is exactly its statement; it holds for every 0 ≤ f ∈ L^p, no monotonicity or symmetry of f is needed. I derived it again (admissible ball with centre (1−λ/4)y and radius |y|/4; harmonicity of |·|^{2−n} off 0 gives z(0) = (1−λ/4)^{2−n}; root β of the convex function z; sign of 𝖫ψ on the three intervals). C does not blow up for λ → 0.

**Section 1.**
- Reductions. M_λ is sublinear and bounded on L^p, so both sides are continuous in L^p, and C_c is dense. For f ∈ C_c, F is a supremum of functions with one modulus of continuity; F ≥ f everywhere. F^p−f^p−gF^q = f(F^q−f^q) ≥ 0. Monotonicity in λ reduces to λ ≤ λ₀; for λ > λ₀, 1+cλ₀ ≥ 1+cλ₀λ.
- (1.2): B(x,r′) ⊂ B(x′,r′+Lr) and (r′+Lr)/r′ ≤ 1+L. Correct. The two-sided bound for φ(x,Lr) follows with L−1 in place of L.
- **Lemma 1.** Case r′ ≥ R/8: 8ⁿ(r/R)^{n−2} ≤ 8ⁿ(r/R)^β since β ≤ 1 ≤ n−2. Case r′ < R/8: R/2 ≥ e²r′/2 because e² < 8. For w ∈ B(y,r′) the set of v ∈ B(y,r′) with r′/2 < |w−v| < er′/2 has measure ≥ cr′ⁿ also for w at the boundary (er′/2 > r′). B(v,R/2) ⊂ B(y,R). The mean of |w−v|^{−2} over v, |w−v| > r′/2, is ≤ C max(|w−y|,r′)^{−2}. Multiplication by (r/r′)^{n−2} ≤ (r/r′)^β, and r′ ≥ r in the integral. Correct.

**Section 2 (walks).** Only superharmonicity of Γ is used, never of f.
- The walk leaves 𝒢 after a time with exponential tail, because the steps are bounded below; W is bounded; mass of π = mass of m; (2.1) is the sum of the identities Γ*δ_x − Γ*u_{x,ϱ} = Γ_ϱ(·−x). Correct also for signed m.
- Γ_r ≥ cr^{2−n} for |v| ≤ r/2: the difference at |v| = r/2 is γ_nr^{2−n}(2^{n−2} − n/2 + (n−2)/8) > 0 for n ≥ 3, and it decreases in |v|.
- (2.2), (2.3): the comparisons ⅔ϱ(z) ≤ ϱ(x) ≤ 2ϱ(z), 𝒜_z ⊂ B(z,2ϱ(z)), the bounded covering, and the local integral ∫_{|v|<a}Γ = Ca² are correct. In (2.3) c′ depends on K′/k only. (2.4) is an identity.
- **Lemma 2.** δ ≤ 12D gives εδ ≤ 6D and m ≤ CD^{2−n}(εδ)^{−2}. For z ∈ B(x,3D): Γ*m ≥ γ_n(4D)^{2−n} and Γ*π ≤ γ_n(8D)^{2−n} (the exit points are outside B(x,11D)); the difference is ≥ ½γ_n(4D)^{2−n} for n ≥ 3. So cD^{2−n}(εδ)^{−2} ≤ W ≤ CD^{2−n}(εδ)^{−2} with constants depending only on n, **uniformly in ε and δ**. (f−Tf)₊ ≤ (f−Tf)+g because Tf ≤ f+g. Correct.
- **Lemma 3.** The balls B(y,Lt) are disjoint and in B(x,5d/4). (2.5): the sum of the φ_y has disjoint supports. (2.6): on B(y,Lt) t^{−2} ≤ C_Λϱ^{−2}. The lower bound c_Λ in (W_σP)(z) ≥ c_Λd^{2−n}t^{−2} uses (2.6) with a constant that is independent of c_* ≤ 1; so c_* can be chosen after c_Λ. Continuity argument: {σ : W_σ ≥ 0} is a closed interval (W_σ is affine in σ); a negative part can only live outside 𝒦, and N ≤ (NP)1_𝒢 forces N = 0. Correct. In the end ∫f dω_y = A_tA_{Λt}A_{Λt}f(y).

**Section 3 (chains).**
- **Constants.** Order: C₀, C₉, c₉, C₁₃, C₆, **A** (n only); θ from C₆θ^q ≤ ⅛; ε ≤ c₉ from C₁″θ ≥ **A**, possible because C₁″ = 2^{2n+1}C_Gε^{2−n} and n ≥ 3; then Λ, N_θ, K_θ, τ₁, τ from θ alone; κ from θ, ε; κ₂ ≤ ⅛κτ². There is no circle: Lemma 4 does not contain ε, κ, κ₂. All inequalities between constants that the text uses were also checked by a program (Section 4).
- **Lemma 4.** φ(y,r₁) ≤ C₁₃φ for r₁ ∈ [r,R] (Lemma 1, B(y,R) ⊂ Z). Drop: S_{Λr}(y) ≤ C₁₃Λ^{2−n}θ^{−1}S_r(y). Density of ω_y at most |B(0,Λt)|^{−1}, so A_tA_{Λt}A_{Λt}f ≤ (L/Λ)ⁿA_{Lt}f ≤ 3ⁿA_{Lt}f. Lemma 3 is applicable: Lt ≤ R/4 ≤ d/4, distances K_θr = 4LΛr ≥ 2Lt, B(x,60C₀R) ⊂ Z. A_{2d}f(x) ≤ S_R(x). The bound for #Y′ and then #Y depends on n, θ. Correct.
- **The window.** 3N_θ+2 annuli of width τ₁R; a ball of radius ½τ₁R meets at most two (the text says three). So a free annulus exists. E_r increases with r also across r = τR.
- The floor. The cost is ℓ^q∫g/δ² since (n−2)q = 2; it is continuous and non-increasing in s; at s = 1 it is ≤ θ^qκ₂φ^p ≤ κφ^p. So s exists, and s > 0 forces equality in (3.4).
- **Lemma 5.** (a): y ∈ E_r ⊂ Ê_r gives φ(y,2δ) ≥ ℓ for r ≤ 2δ ≤ R. (b): δ(w) ≤ (3/ε)max(|w−z|,r), B(z,r′) ⊂ Z. (c): if φ(z,r) ≥ 2C_Gℓ at r = ½εδ(z), then z ∈ Ê_r by (b) for all r′ ∈ [r,R]; for r < τR the free annulus puts z into B̄(x,bR), so z ∈ E_r and δ₀(z) ≤ r < δ(z), hence δ(z) = sR. Correct; no peak of flux ≥ 2C_Gℓ is overlooked in Reg.
- **Lemma 6.** #Y ≤ N_θ by Lemma 5(d), (3.5) and Lemma 4; |D_a| ≤ C_θr_aⁿ; ℓ^p r_a^{(2−n)p}r_aⁿ = ℓ^p. The number of non-empty D_a is ≤ C_θ/β by Lemma 1. This is the only place where 1/β appears.

**Section 4 (selection).**
- (4.1): Vitali with bounded radii; F ≥ ch on B_i by (1.2); Σ_h h^q1{F ≥ ch} ≤ CF^q for every q > 0.
- (4.2): r → 0 in (3.2) gives g(x) ≤ Cκ₂M₀f(x) ≤ Cκ₂F(x), since g is continuous.
- **b**, **d**, **a**_k are well defined; r_* and the upper bound of **d** depend on f and η, but they are used only for the existence of x_k and for the termination, not in an estimate.
- (P1)–(P5): correct. (P2) is the key: x_{k′} ∈ Reg_k and R_{k′} ≥ c₉δ_k(x_{k′}) would give φ(x_{k′},r) ≥ C₁″c₉^{n−2}θφ_k > C₁₃φ_k.
- Termination: two late chains with near centres and comparable radii contradict (P2). So for every x ∈ 𝒮, f(x) ≤ C₁h_k(x) for some k with x ∈ Reg_k.

**Section 5 (Proposition 7).**
- Types: if R_k = **d**(x_k) and s_k = 0, then φ(x_k,r) > c₈M = φ_k ≥ ℓ_k on [ρ,R_k), so x_k ∈ E_ρ and Lemma 1 gives M ≤ 2C_Gc₈M = M/4. Contradiction. Correct.
- (N): the balls B(x_k,R_k) with comparable e_k are disjoint by (P4), (P5); Vitali for the Z_k; equality in (3.2). Correct.
- (F): the part of the cost outside 𝓘_k is ≤ 4τ^{−2}κ₂φ^p ≤ ½κφ^p. The claim Σ1_{𝓘_k}h_k^q ≤ C_θF^q: nested pairs differ by the factor 4 (P3); for a pair that is not nested R_{k′} > c_θR_k, because w lies within (b_k+½τ)R_k of x_k and the annulus of width ½τ₁R_k belongs to Reg_k; so at most C_θ chains per level. Σ4^{−tq} converges for every q > 0. Correct.
- (A): A_{R_k}f(x_k) = S_{R_k}(x_k) = C₁″h_m(x_k), because S_r(x_k) is strictly smaller for r > R_k. The B_k with the same parent are disjoint. (f−T_εf)₊ has the integral ≥ ¾C₁″h_m(x_k)|B_k| over B_k. **The powers of ε cancel:** C₁″^qε² = (2^{2n+1}C_G)^q, because (n−2)q = 2. So (5.4) has a constant C₆ = C₆(n), and θ makes it a contraction, for every q > 0. (5.5) uses Lemma 5(b) at the scale δ/4 ≤ R_m. Every child has one parent. Correct.
- 𝒯 is finite, so ¼𝒯 can be absorbed.

**Section 6.** The constants do not depend on η; η → 0. Correct.

## 3. Points named in the task, and attacks that failed

1. *Superharmonicity, Riesz potentials at the endpoint.* f is never assumed superharmonic, and no potential of −Δf is used. The potentials are those of the occupation measures of the walks, with bounded densities and compact supports.
2. *Integrability at infinity.* f ∈ C_c after the reduction; φ(x,r) ≤ Cr^{−2}‖f‖₁ is used only to see that **d** is finite and that the radii are bounded. No constant depends on ‖f‖₁. The final inequality passes to L^p by density.
3. *Infinitely many peaks.* The number of chains is finite for f ∈ C_c and η > 0, but unbounded; all sums over chains are estimated by G or absorbed, with constants independent of their number. Peaks with small flux are never charged individually (this was the obstruction for n ≥ 5): they are bounded by their parent through (5.4). This follows from the peaks inequality, which is linear in f, and needs only q > 0.
4. *Packing.* (4.1) and (5.1) are Vitali arguments at one level; (5.3) is a bounded overlap argument. No Carleson type sum over all scales remains.
5. *Constants independent of f.* Checked above; r_*, sup **d** and the number of chains do not enter.
6. *λ near 1.* Monotonicity in λ; λ₀ = λ₀(n).
7. *Dimension 3.* p = 3, q = 2: nothing special is used, so this is a second proof of the theorem of part 6.
8. *λ = 0.* Lemma 6 gives nothing, as it must; Proposition 7 is still true and consistent with fixed points of M₀ not being in L^p.
9. *Too strong?* For p > n/(n−2) the gain is ≈ λ²; the proof must fail there. It does: (n−2)p > n makes the contributions of the scales in Lemma 6 grow towards the small scales, and (n−2)q > 2 destroys the cancellation in (5.4).

## 4. Numerics (evidence only; `code_audit_A7/`)

J(f) = (‖M_λf‖_p^p − ‖f‖_p^p)/‖f‖_p^p, p = n/(n−2). If the Theorem were false, min J/λ would tend to 0 with λ in some class of functions.

**(a) All radial functions** (`radial_minimize_n.py`; f = |x|^{2−n}φ(log|x|), subgradient descent from up to six starts for each λ, with one or several bumps; exact weights for the means over balls):

| min J/λ found | λ = 0.2 | 0.1 | 0.05 | 0.02 | 0.01 |
|---|---|---|---|---|---|
| n = 3 | 0.53 | 0.51 | 0.57 | 0.62 | 0.69 |
| n = 4 | 1.89 | 2.01 | 2.17 | 2.29 | 2.39 |
| n = 5 | 3.72 | 3.57 | 3.61 | 3.81 | 3.88 |

For |x|^{2−n} itself J/λ tends to n, as it should. The row n = 3 agrees with the audit of part 6. The method is local; the values are upper bounds for the minimum.

**(b) Two peaks, n = 4, 5** (`two_peaks.py`, five parameters: growth of the flux before and after the two peaks merge, core, cut-off, ratio of the fluxes; `two_peaks_fine.py` evaluates the best configurations on a finer grid). Values on the fine grid, in brackets one of the two peaks alone:

| J/λ | λ = 0.2 | 0.1 | 0.05 | 0.025 |
|---|---|---|---|---|
| n = 4 | 2.79 (2.79) | 2.58 (2.66) | 2.92 (2.88) | 2.99 (2.95) |
| n = 5 | 4.86 (4.85) | 4.69 (4.70) | 4.60 (4.36) | 4.49 (4.48) |

On the coarse grid of the search the minima are 1.6 to 2.4 (n = 4) and 2.9 to 3.6 (n = 5); there the sharp cut-off is not resolved and J is underestimated. In both cases two peaks do not do much better than one, and nothing tends to 0. Control: two superharmonic peaks, λ = 0: relative gain 4·10⁻⁵ or less.

**(c) Many peaks** (`many_peaks.py`; Monte Carlo; 30 random clusters of clusters with up to 27 peaks for each n and λ, compared with one peak with the same parameters): n = 4: min J/λ = 2.5 for λ = 0.1 and 0.05; n = 5: 3.7 and 3.9 (statistical error 0.2 to 0.3). The median of the ratio to one peak is 1.0. This is the situation which was the obstruction for n ≥ 5 in the method of part 6.

**(d) Lemmas 2 and 3 with g ≠ 0** (`lemmas_with_errors.py`; the constructor tested g = 0; radial f, λ = 0, random functions and local search). Lemma 2: the largest ratio of the left side to the right side without C is, for ε = 0.5, 0.2, 0.07: 0.8, 0.6, 0.5 (n = 3); 2.2, 1.8, 1.8 (n = 4); 9.5, 6.8, 7.7 (n = 5). So it does not grow for ε → 0. Lemma 3: the smallest ratio stays above 0.11 for Λ = 1, 3, 10.
*Note.* A first run gave a ratio of 321 for n = 4, ε = 0.07. The cause was a quadrature error of 5·10⁻⁵ in the weights of very small balls, which is multiplied by δ^{−2}. With exactly normalized weights it disappeared (largest value 1.8 after the local search). All results in this section were computed with exact weights.

**(e) Constants** (`constants_check.py`): 3600 instances of the inequalities between the constants, for n from 3 to 20 and extreme values of C_G, C₆, c_*, C_*: the choice in the stated order satisfies all of them.

## 5. Literature and novelty

Searches of 22 December 2026: five queries to arXiv (maximal operator with critical exponent and fixed points; lower bounds for the centred operator; almost centred; quantitative Liouville theorems for superharmonic functions; maximal function and superharmonic) and three web searches. Relevant hits:
- Korry, Collect. Math. 52 (2001): M₀ has a non-constant fixed point in L^p(ℝⁿ) if and only if n ≥ 3 and p > n/(n−2). At p = n/(n−2) this is only qualitative.
- The source (arXiv:1602.05895): dependence on λ "essentially qualitative". It is still the only hit on arXiv for "almost centered" together with "maximal" in the abstract.
- Zbarsky (arXiv:1908.08487), Ivanisvili–Zbarsky, other lower bounds (arXiv:1908.08425, 2601.19272): nothing at p = n/(n−2), no order in λ.
- arXiv:2610.10247 (October 2026): norms from above.
- L^q-Liouville property for superharmonic functions, sharp exponent n/(n−2) (for example arXiv:2412.15420): qualitative.

Verdict: the Theorem, Proposition 7 and Lemma 2 in this form are new as far as I can tell. The tools are standard: stopped random walks and the potentials of their occupation measures, Vitali's lemma, a stopping time selection of Calderón–Zygmund type.

## 6. Optional remarks (no change of the proof)

- O1, §3, the window: a ball of radius ½τ₁R meets at most two of the annuli, not three. The number 3N_θ+2 is more than enough.
- O2, §4: 𝒳 is measurable: it is the projection of {(x,r): f(x) > 0, S_r(x) ≥ ½f(x), (x,r) not quiet}, a countable union of compact sets.
- O3, §1: "λ₀ is so small that β ≤ 1" means that λ₀ of A5 is decreased if necessary.
- O4, §3, (3.1): κ ≤ 1 and κ ≤ θ^q, which are used for κ₂ ≤ τ² and in Lemma 6, follow from 9ε^{−2}κθ^{−q} ≤ θ/(2C_G).
- O5, §5, type (F): if s_k ≥ ½τ, then 𝓘_k is empty and (5.2) is a contradiction; so this does not happen. Nothing has to be changed.
- O6, §7: Proposition 7 for λ = 0 is a statement on M₀ alone. It would be worth a sentence in a later version of the paper.

## 7. Accepted wording for the sheet

*Item (xvii), now for all n ≥ 3:* "Let n ≥ 3, p₀ = n/(n−2), and let M_λ be the operator for Euclidean balls in ℝⁿ. There is a constant c > 0, depending only on n, such that ‖M_λf‖_{p₀}^{p₀} ≥ (1+cλ)‖f‖_{p₀}^{p₀} for all 0 ≤ f ∈ L^{p₀}(ℝⁿ) and 0 ≤ λ ≤ 1. So with the upper bound in (xii) c′λ ≤ ε*(n,p₀,λ) ≤ (1+λ)ⁿ − 1 with c′ = c′(n) > 0, and by linear invariance the same holds for ellipsoids: the gain has exactly the order λ. New as far as we can tell."

*Summary of question (b):* "For Euclidean balls (and ellipsoids) the order of ε*(n,p,λ) as λ → 0 is known for all n and p: it is 1 if n ≤ 2 or p < n/(n−2), λ if n ≥ 3 and p = n/(n−2), and λ² if n ≥ 3 and p > n/(n−2)."

*Idea of the proof:* two inequalities from stopped random walks (the fluxes r^{n−2}·(mean of f over B(x,r)) of separated places add up; the peaks inequality, Lemma 2), chains of places and scales with flux ≥ θφ, at most C/λ scales by Step 1 of (xv), a selection of chains, and the cancellation ε^{−(n−2)q}ε² = 1.

*What stays open in (b):* bodies K that are not ellipsoids, as in (xvi): the order at p = p₀(K); p > p₀(K) if K is neither of class C³ nor a polytope; the logarithm for polytopes; and the joint dependence on n and λ. Constants c_n are not computed, and their dependence on n is not studied.

*Not to be written:* a value or a rate of c_n; other bodies at p = p₀(K); "question (b) is solved" without the restriction to balls and ellipsoids.

## 8. Sentences that become outdated

- Sheet N029: head line ("known only in part": now complete for balls and ellipsoids); "Question (b) in short"; (xii), sentence on p ≠ n/(n−2) (true, add a reference to (xvii)); (xv), title "(partial)" and last sentences; (xvi), the sentence on p = p₀(K) (true, add: for ellipsoids it is λ); (xvii), statement and last paragraph; "Still open"; the note on the second paper.
- `problems.yaml`, N029: `our_status` (two places on n ≥ 4) and `short_title`.
- `catalog/openness/A2_weights.md`: one dated line for part (b).
- `AUDIT.md`, Parts 3, 5 and 6 (open points); `constructor_A5.md`, E4; `constructor_A6.md`, §7; `NOTE_endpoint.md` ("Open: n ≥ 4").
- `paper/almost-centered-lower-bounds/main.tex`, l. 838, open problem (2): answered for balls; its last sentence (other bodies) stays true.
- `paper/uncentered-maximal-dimension/main.tex`, l. 1315, note of version 5.3: "for p = n/(n−2) its order lies between λ² and λ": it is λ.
