Curated by Paata Ivanisvili

# Hostile audit A6 — N029, question (b), balls in ℝ³, the endpoint p = n/(n−2) = 3

Tuesday 22 December 2026, 08:57 PT to 09:39 PT.
Audited file: `constructor_A6.md`, md5 f5b0f688b465f863feb99e27c6d28351, the same at the start and at the end. Also read: `constructor_A5.md`, `constructor_A3.md` (both with errata), `NOTE_endpoint.md`. The verdict and all sections except the numbers in Section 4 were saved at 09:32 PT. No `blind_*` file of this target was opened before that; the blind reconstruction was opened at 09:36 PT, after the instruction to record.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem** (n = 3): ‖M_λf‖₃³ ≥ (1+cλ)‖f‖₃³ for all 0 ≤ f ∈ L³(ℝ³), 0 ≤ λ ≤ 1, c > 0 absolute | **VALID** |
| **Corollary**: cλ ≤ ε*(3,3,λ) ≤ (1+λ)³ − 1, so the order is exactly λ | **VALID** |
| Lemma A (most of ‖f‖₃³ is seen by own pairs) | VALID |
| Lemma B (additivity of the fluxes at a point) | VALID |
| Lemma C (growth of the flux) | VALID |
| Lemma D (early payers), Lemma E (late payers, packing) | VALID |
| Inputs: [A5], Theorem 1; [A3], Proposition B for p = 3 | derived again, VALID |

**Required fixes: none.** Optional remarks: Section 6. n ≥ 4 is not claimed, and the reasons given in §7 of the file and in `NOTE_endpoint.md` are right.

## 2. Line-by-line check

I derived every step again. The points that carry the proof:

**Reductions (§1).** M_λ is sublinear and bounded on L³, so |M_λf − M_λf_k| ≤ M_λ|f − f_k| gives the passage from C_c to L³. F³ − f³ − gF² = f(F² − f²) ≥ 0. If 𝔇 < c₁∫f³, then Proposition B gives ‖M₀f‖₃ ≥ (1+c)‖f‖₃, which is enough for all λ ≤ 1. For λ > λ₀ monotonicity in λ is used. No constant depends on f or λ. The definition of M_λ (centres a with |x−a| ≤ λr) is that of the source.

**Lemma A.** (a) D³ ≤ εUD² is where p > 2 is needed. (b) The three terms add up to ∇P_τf; the first moment of the ball vanishes, so the second term has the factor ϑ²; the kernel of P_τA_sA_{2r} is at most C times that of P_{Kτ} with C independent of K (this needs K ≥ 64 or so). (c) A_rA_rf ≤ f+g+A_rg is right. η = c₂/C₃ depends on K, ϑ, R only, and C_*, κ_*, ϖ are fixed later, so there is no circle. (d) The energy identity for ∫χφ(u) with φ″ = 1 on the values that occur gives measure ≤ Cτ_m^{3/2}; P_τχ₁ ≤ Cτ_m^{3/2}p_{Kτ_m} for τ ≤ 4τ_m, because (K−4)τ_m + τ ≤ Kτ_m.

**Lemma B.** This is the heart of the proof. I checked:
- (3.1) and (3.2): m − π = W − WP; φ_y ≥ 0 and φ_y = 0 outside B(y,Ls); the supports of different poles are disjoint. So the number of poles does not enter.
- (3.3): only O_t ≤ Γ∗m₀ ≤ C/d is used. The constant depends neither on c_* ≤ 1 nor on the number of poles.
- (3.4): (1/18 − 1/74)/π = 0.0134 > 0 leaves room for the term with c_*; then the part of the potential from |x′−x| < θs is at most half of the rest. One gets c₆ = 3θc₅/(16ε³), and c₅, θ, c₆ are chosen before c_*.
- (iii): W_t is affine in t; on the core the new source is at most half of W_TP; outside the core the negative part satisfies N ≤ (NP)1_G and is iterated to 0. The set of good t is closed and open in [0,1].
- (3.5): only centred averages A_{ϱ(x)}f(x) ≤ f(x)+g(x) are used, with weight W₁ ≥ 0.
- Consecutive stages: exit points lie in B(z,22.1d_l), so the next start measure lies in B(z,3d_{l+1}) if d_{l+1} ≥ 23d_l; the terms ∫f dπ cancel, and the error ∫g dπ is paid by one pole of the stage. There is no loss per scale.

**Lemma C.** Theorem 1 of [A5] with centres w ∈ B(y,s), r = s/2, R ≥ 4s ≥ e²s/2, averaged over w. The left side is ≥ c·a(y,s), also for points x near the boundary of B(y,s). The limit statement holds because b(w,R) ≤ CR^{−2}‖f‖₁.

**Payment radius and Lemma D.** t(y,s) exists because lim H > κ₂a ≥ 2κ₀a, and t > C₈s by the own-pair condition. Lemma B is applied only at points x with |x−y| < t(y,s), with C₆d ≤ C₉t in both cases (d = 2^js and d = 2^{j₀}s). Discretization by cubes of side s, classes with distance ≥ 2Ls, residue classes of the scales: correct. Then 𝒰(x) ≤ CΣ_j2^{−jβ}F(x)² ≤ (C/β)F(x)²; here q = 2 > 1 is needed.

**Lemma E.** (F1)–(F4) are correct with C₉ = 4C₆+8. In (5.1) the number of cubes of one class through z is at most CF(z)/Σ, and the integral is taken over {F ≤ 2TΦ} only; so the factor Σ cancels. Vitali's lemma, (F1) and (F2) give the integral of g over {F ≥ cΦ}. The sums over Σ, α, Φ and j give C/β.

**Upper bound.** M_λf ≤ (1+λ)³M₀f. For u_R = min(1,1/|x|)1_{|x|<R}: ∫u_R³ = (4π/3)(1+3 log R), the part |x| ≥ 2R of ∫(M_λu_R)³ is O(1), so ε* ≤ (1+λ)³ − 1.

**Inputs.** [A5], Theorem 1: the sign of 𝖫ψ, the root β with cλ ≤ β ≤ Cλ and the boundary terms were derived again. [A3], Proposition B for p = 3: the same statement, up to the constant, is Proposition 4.1 of `paper/almost-centered-lower-bounds` (all p > 2), which I checked line by line today.

## 3. Attacks that failed

1. *Many poles.* Could the visits near one pole be used up by the others? No: the walk is not absorbed, and each pole changes the potential only inside its own ball B(y,Ls).
2. *Double counting over the scales.* Each stage has its own walk and its own gain; the same pole may occur in every stage. For f = 1/|x| the sum Σ a/d_l converges geometrically.
3. *Growing flux.* A flux that grows like ρ^γ, γ ≫ λ, reduces the gain per scale to about λ²/γ. But it has to be destroyed later, which costs a fixed multiple of its cube, while ∫f³ is only 1/(3γ) times this cube. The balance is γ ≈ λ, again the order λ. For p > 3 the cost of destruction tends to 0 at large scales; this explains the order λ² there.
4. *Splitting a flux before it is destroyed.* Destroying the flux a at a point x costs at least ca³ (Corollary 2 of [A5]); merging only increases a.
5. *Points y with a(y,s) = 0, small λ, f with rough modulus of continuity:* no problem; no finiteness of S_I + S_II is used.

## 4. Numerical tests (evidence only, `code_audit_A6/`)

- `radial_minimize.py`, `radial_small_lambda.py`: minimization of J = (∫(M_λf)³ − ∫f³)/∫f³ over **all** radial f, periodic in log|x| after multiplication by |x|, exact weights for the averages. The minimum of J/λ found is

  | λ | 0.1 | 0.05 | 0.02 | 0.01 | 0.005 |
  |---|---|---|---|---|---|
  | min J/λ found | 0.50 | 0.56 | 0.60 | 0.67 | 0.71 |

  The minimizers have a flux that grows by the factor e over about 0.05/λ units of log|x| and is then cut off. `check_cells.py`: for λ = 0.02, cells of a half and of a quarter of the size give values between 0.59 and 0.63. The method is local; for the smallest λ the values depend on the start and are only upper bounds for the minimum.
  For f = 1/|x| the value is about 3. So the order λ is not beaten by growth and destruction of the flux, but the constant for 1/|x| is not the best one.
- `walk_many_poles.py`: the walk of Lemma B with 33 poles (a full lattice of spacing 2Ls in B(z,d)) and with one pole, Monte Carlo: for δ ≤ 18s, d·W₀·max(δ,s)² lies between 41 and 58 in the first case and between 45 and 75 in the second. (About 1% of the walkers in the first case were stopped before they had left G.) The mean of W₁ over B(y,s) stays ≥ 0 for c_* up to about 0.65 and 0.8.
- `walk_two_poles.py`: two poles, deterministic, axisymmetric (smaller G, L = 4): W₁ ≥ 0 in every cell for c_* ≤ 0.53.
- The constructor's `code_A/lemma_B_walk_check.py` was run again: same numbers.

## 5. Literature and novelty

Searches on 22 December 2026 (arXiv, web): nothing on the order of the gain at the critical exponent. Known: no fixed point of M₀ in L^p for p ≤ n/(n−2) (Korry 2001; for the endpoint and Lorentz spaces also Martín and Soria, arXiv:math/0409017). Recent papers on maximal operators that I looked at (arXiv:2610.10247, 2610.35760, 2211.15147) treat other questions. **Novelty: new as far as I can tell**, both the theorem and Lemma B. The tools (stopped random walks, Vitali's lemma, Littlewood–Paley theory, a packing argument of Carleson type) are standard and are named as such.

## 6. Optional remarks (no change of the proof)

- O1, §2 (d): say that Vitali's lemma is used with balls whose radius is at least half of the supremum; this gives τ ≤ 4τ_m.
- O2, §4: {t(y,s) > τ} = {H_{y,s}(C₉τ) < κ₀a(y,s)} is open, so the sets I, II and Y(Q) are measurable.
- O3, §3: the constants of Lemma B depend on η and Λ, which are fixed in §2; "absolute" is right in this sense.
- O4, §5: take half-open cubes, so that every pair belongs to exactly one Q.
- O5: by linear invariance the theorem holds for ellipsoids in ℝ³.

## 7. Accepted wording for the sheet

"*For n = 3, where p₀ = 3, the order is λ for all functions: there is an absolute constant c > 0 with ‖M_λf‖₃³ ≥ (1+cλ)‖f‖₃³ for all 0 ≤ f ∈ L³(ℝ³) and 0 ≤ λ ≤ 1.* So cλ ≤ ε*(3,3,λ) ≤ (1+λ)³ − 1 for Euclidean balls, and by linear invariance for ellipsoids. For n ≥ 4 and general f the order at p = p₀ remains open between λ² and λ; on radial non-increasing functions it is λ. New as far as we can tell."

Not to be written: anything on n ≥ 4 for general f, a value of c, or other bodies at p = p₀(K).

## 8. Sentences that become outdated

- Sheet N029: "Question (b) in short" (balls, p = n/(n−2)); item (xii), last sentence of the statement; item (xv), title "(partial)" and "For general f the order … remains open"; "Still open".
- `problems.yaml`, `our_status`: two places on n ≥ 3 and p = n/(n−2).
- `catalog/openness/A2_weights.md`, lines of 22 December on part (b): add one dated line.
- `paper/almost-centered-lower-bounds/main.tex`, l. 838 (open problem (2)): for n = 3 the order is now λ.
- `paper/uncentered-maximal-dimension/main.tex`, l. 1315 (note of version 5.3: "for p = n/(n−2) its order lies between λ² and λ"): true, but incomplete for n = 3.
- `constructor_A5.md`, §5 (last sentence), `NOTE_endpoint.md` ("not yet audited"): errata.
