Curated by Paata Ivanisvili

# Audit 1 of `paper/barker-larman-counterexample` (draft 2)

Audited file: `main.tex`, draft 2, md5 cb33d1031f1ee5b1569c01d0ace60dc4 (914 lines, 20 pages). During the audit it was replaced by the merged version, md5 c9571e2afa4d85a2b49484b9a7139d30 (912 lines, 20 pages); I checked that version too, see Section 6. December 22, 2026, 00:30–02:33 PT. `fixes.diff` (against draft 2): md5 07be8514c04bbc7c73463fc4e7319f35; `minor_only.diff`: md5 1a21be223f95a2b694c21f0c2a25dc9d.

**Verdict for draft 2: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 5. Verdict for the merged version: ACCEPT, no open issue.** All proofs are complete and correct with the general parameters `β = πp/N`, `N ≥ 4` even, `p` coprime to `N`. **Remark 11.1 can be promoted to the main theorem.** The exact statement is in Section 1, the tested change in `code_audit1/fixes.diff`.

| Part (general `N, p`) | Result |
|---|---|
| Lemma 2.1 (curve, positive curvature, chord formula) | correct |
| Lemma 2.2 (reduction for period `2π/N`), Theorem 2 | correct; `p` odd is used and holds because `N` is even |
| (3.1)–(3.6), types, time reversal (3.8)–(3.10), potentials (3.11) | correct |
| Lemma 4.1, (4.2), Lemma 4.2 (drift, limit `⅔ tan β`, no zeros) | correct |
| Section 5 (Gevrey calculus) | correct |
| Section 6 (Lemmas 6.1, 6.2, window condition) | correct |
| Proposition 7.1 (one correction) | correct; one inaccuracy in the wording of (c), M1 |
| Proposition 8.1 (infinitely many corrections) | correct |
| Section 9 (Lemmas 9.1, 9.2, Proposition 9.3) | correct for every `N` |
| Section 10 (both loops, gluing, size of `R − tan β`), Theorem 1 | correct |
| Remark 11.1 with (i) all radii `r_0 ≥ 1`, (ii) symmetry, number `N` of common boundary points | correct |

## 1. The statement that I accept as main theorem

**Theorem 1.** Let `N ≥ 4` be an even integer, let `1 ≤ p < N/2` be coprime to `N`, and put `β = πp/N`. Let Rot be the rotation of the plane by the angle `2π/N` about the origin. For every integer `k ≥ 2` and every `ε > 0` there is a convex body `K ⊂ ℝ²` with: (1) `∂K` is a `C^∞` curve with positive curvature, and `Rot²K = K`; if `N` is divisible by 4, then `K = −K`;
(2) `‖ρ_K − sec β‖_{C^k} < ε` and `B ⊂ int K`; (3) `ℓ_K(θ+2π/N) = ℓ_K(θ)` for all `θ`, that is, `ℓ_K = ℓ_{Rot K}`; (4) `Rot K ≠ K`.

**Corollary 1.** Let `r ≥ 1`. For every `k ≥ 2` and `ε > 0` there are convex bodies `K_1 ≠ K_2` with `ℓ_{K_1} = ℓ_{K_2}`, `K_i = −K_i`, `C^∞` boundaries of positive curvature, `B ⊂ int K_i` and `‖ρ_{K_i} − r‖_{C^k} < ε`; `K_2` is a rotation of `K_1`. (`N = 2^m ≥ 4`, `p < N/2` odd: the numbers `p/N` are dense in `(0,½)`, the radii `sec(πp/N)` are dense in `(1,∞)`, and `r = 1` is a limit.)

The case `N = 4`, `p = 1` is the present Theorem 1. For `r = 1` the corollary answers Problem 5 of [ANRY23] also in the local form in which it is stated there ("even in a small neighborhood of the unit ball"). This is a good reason for the promotion. The order of the choices is `(N,p)` first, then `δ`; the constants may blow up as `p/N → 0` or `p/N → ½` (the drift is proportional to `tan β`, and `Γ_±` has radius of convergence `π−2β`), and this does no harm.

`fixes.diff` contains M1–M5 and the promotion: new Theorem 1, Corollary 1, Theorem 2 for all `(N,p)` (its proof is the present proof of Lemma 2.2, so the lemma disappears), general proof of Theorem 1 at the end of Section 10, abstract, Section 1.2–1.4, conventions, Section 11 reduced to three remarks. Figures and Section 1.4 keep the case `N = 4`, which is announced there.
`minor_only.diff` contains only M1–M5, for the case that you want to keep the present form. Both were tested: `patch -p1` in a copy of the folder, three runs of pdflatex, 20 pages, no warnings, no overfull or underfull boxes, no undefined references.

## 2. Proof check

I re-derived every formula with general `N, p`. Points that deserve a word:

1. **Lemma 2.1.** `x' = e^{iu}(−R+i(1+R'))`, `ω' = (R'(1+R')−RR'')/(R²+(1+R')²)`. For `|R−tan β|,|R'|,|R''| ≤ η` small the curvature `(1+ω')/|x'|` is positive, the total curvature is `2π`, so the curve is simple and convex. `ρ = (1+R²)^{1/2} > 1` gives `B ⊂ int K` without a condition on `ε`.
2. **Lemma 2.2.** `ℓ(u+2β) = R(u)+R(u+2β)+D[R](u)`. The difference uses that `4β = 2pϖ` is a period of `R` (period `2ϖ`), and the equivalence uses that `2β = pϖ` with `p` odd. Correct also for `N ≡ 2 (mod 4)`; `R` is `2π`-periodic because `N/2` is an integer. Checked from the geometry for ten pairs `(N,p)` (test 1).
3. **Standard form.** `Γ_±'(0) = 1`, `Γ_±''(0) = ±tan β`, `λ+λ^{−1}−2 = 4δ² = φ_0'(0)`, `φ_0(ϖ−y) = −φ_0(y)`; (3.6) holds for both signs, `f_0` gives `φ_0` in both cases. Time reversal changes `σ` to `−σ`; decreasing curves of type `σ` arrive (`q < 0`), those of type `−σ` leave (`q > 0`).
4. **Lemma 4.1.** `d_k = μ_k²−λ^{k−1}(1−λ)² = (1−λ^{k−1})(1−λ^{k+1})`. The right-hand side of (4.3) contains only coefficients of lower order, `μ_k/d_k ≤ 2/κ`, so the map is a contraction in `ν`, uniformly in `δ`. The bound `|𝒴_+−𝒴_−| ≤ Cκ|ζ|²` is correct: `D_1−D_0` has the coefficients `μ_k²c_k`. `c_σ = σ tan β (1−λ)(1+λ)/(2(1+λ+λ²))`.
5. **Drift.** `α = (1−λ)ζ𝔞(ζ)`, `𝔞(0) = 2c_σ/κ → ⅔σ tan β ≠ 0` because `0 < β < π/2`. So `|𝔞| ≥ ¼ tan β` and `Re(σ𝔞) > 0` for `|ζ| ≤ c_1`, `c_1` depending on the disc. This is the only place where `Γ_σ''(0) ≠ 0` is used.
6. **Gevrey calculus.** (a)–(f) and Lemma 5.2 are correct, including the combinatorial inequality `m!∏i!^{m_i} ≤ k!` in (c) and the fixed point argument in (d).
7. **Proposition 7.1.** (7.2) and the shift in (7.9): `Σ_i[b̂(ψ(x+i)+1)−b̂(ψ(x+i))] = −Σ_i[b̂(ψ(x+i)+1+α(x+i))−b̂(ψ(x+i)+1)]`, main term `−Σα(x+i)b̂'(x+i+1)`; with `i = n'+4`, `s = x+n'` the factor `α(s+4)` cancels. The factor `α ≈ κζ` against `b̂' ≈ e/(κζ)` gives `‖𝖫‖ ≤ CζΔ^{−2}e`, so *there is no negative power of `κ` in the linear term*, except through `Δ` (test 3).
   `E(x+1)−E(x)` is quadratic in `e` exactly because (ii) of the window condition has no constant; this comes from `∫_0^ϖφ_0 = 0` through Lemma 9.2(d), for every `N`. The support counts (`2 ≤ i ≤ 7`, `n' ∈ {−1,0,1}`, `n ∈ {8,…,13}`, `V_1 = 0` beyond `X+7.3`) are right. `b` has compact support, so `V_1` in (7.4) has compact support and the leaving curve is not changed further out.
8. **Proposition 8.1.** `Σ_jΔ_j ≤ ϱ_*/4`. With `A_0 = 8a+10`, `a' = a+1`: `Λ_j^{a'}e_j ≤ Cδ²(δe^{12a'κ})^j`; `ζ_jΔ_j^{−4} ≤ Cδ²e^{−2κj}` (here `ζ_0 ≤ δ^6` pays for `Δ^{−4} ≈ κ^{−4}`); `e' ≤ δe^{−2κj}e_j = e_{j+1}`. The functions do not depend on `e_0`, as needed in 10.4.
9. **Section 9 for general `N`.** `h_0−4/N² = ½(Q²−𝔰²)` with `𝔰 = (4/N)sin(Ny/2)`, `τ' = −1/𝔰`, `0 < 𝔰 ≤ 4/N ≤ 1`. (9.5): in the base `|Im τ| ≤ 2c_3` holds because the last term is real for real `ζ`, so its imaginary part is `O(|ζ||arg ζ|)`; the order of the constants `ε_1`, `c_3`, `c_4` is right. `τ(ϖ−¾ε_1) = τ_0−0.144+…` and `τ(ε_1/4) = τ_3−3.91+…` lie in `(τ_4,τ_5)`. (c) uses `H_A(0,0) = H_A(z_*)`, the period of `H_A` in `y`.
   Proposition 9.3: with `ē ≤ δ^{30}` all exponents in the induction are right (`7, 14, 15, 17, 18`; `t_0 ≥ δ³`).
10. **Section 10.** (10.2) and (10.3) are right for both signs. The curve near `(ϖ,0)` belongs to the corrections of the side `−σ`, and for `v ≥ 3δ^6` it is the unperturbed curve; so the first window at `(0,0)` is not influenced. Gluing: at `u = 0` both sides are the analytic function `w^0_+(−u)` plus flat terms; at `u = ϖ` both sides are `(w^0_++φ_0)(u−ϖ)` plus flat terms. The second argument (stable and unstable manifold) is also correct.
11. **Theorem 1 and Remark 11.1.** `R(ϖ/2) > tan β > R(3ϖ/2)` gives `Rot K ≠ K`. `Rot²K = K`; `K = −K` if `4 | N`; `Rot K = −K` if `N ≡ 2 (mod 4)`. `∂K ∩ ∂Rot K` consists of the `N` points with `u ∈ ϖℤ`.

## 3. Issues in draft 2 (all MINOR; exact replacements in the diffs; all applied in the merged version)

| | Place | Issue | Fix |
|---|---|---|---|
| M1 | Prop. 7.1(c) | "The points in (b)" have `x ∈ [X+0.3,X+2.7]`, but Step 6 proves the independence of `(n,x)` only for `x ∈ I_0' = [X+0.4,X+2.6]` (these points already cover the window, and the proof of Prop. 8.1 needs no more) | restrict (c) to the points that start in `[X+0.4,X+2.6]` |
| M2 | Section 3.3 | decreasing curves are defined "on an interval of small positive numbers", but Lemma 9.2 uses the notion on `[ε_1/4,ϖ)` | "a small `C¹` function on an interval in `(0,∞)`" |
| M3 | (4.3) | full stop before "where" | comma |
| M4 | Section 1.3 | results of [BL01] are quoted without place, one of them through [HR26]; I compared them with the full text: Theorem 1 (constant chords), Theorem 2 (chords near the unit circle), Theorem 4 (subspaces of dimension `j ≤ n−2`), Lemma 2 (number of vertices, method of C. A. Rogers). [BL01] also remarks that the planar conjecture is a question about several invariant circles of one map; this should be credited | places added, one sentence added |
| M5 | Section 1.3 | an unrefereed manuscript of October 12, 2026 (reference 10 of [Che26]) treats all dimensions `n ≥ 4`, before [Had26b] | one neutral sentence |

Optional: for an inner body `L` that is not a disc there are non-circular planar bodies all of whose chords tangent to `L` have the same length (D. Ryabogin, arXiv:2010.09864, with Wegner's examples; J. Jerónimo-Castro, F. G. Jimenez-Lopez, E. Morales-Amaya, Discrete Comput. Geom. 2023, arXiv:2108.12753). This is a different question, but a reader may ask.

## 4. Numerical tests (`code_audit1/`, evidence only; written independently of all other code of the project)

| Script | What it tests | Result |
|---|---|---|
| `t1_reduction.py` | Lemmas 2.1, 2.2 from the geometry (chords found by intersecting the curve with the line), (3.6), (3.8) for ten pairs `(N,p)`, up to (16,7) and (30,7) | identity (2.4) and chord formula (2.3): errors `≤ 3·10^{−15}`; positive curvature; conjugacy `≤ 5·10^{−16}` |
| `t2_drift.py` | Lemma 4.1, (4.2), Lemma 4.2, (4.7) for nine pairs, `δ = 0.1, 0.01, 0.001`, 40 digits | (4.1), (4.2) exact; `α/((1−λ)ζσ tan β) → 0.666666`, between 0.624 and 0.667 for `|ζ| ≤ 0.8/N`, both signs |
| `t3_one_step.py` | one correction (7.2) with the exact map, `(4,1), (6,1), (8,3), (10,3)`, both signs, `δ = 0.05, 0.02, 0.01`, two values of `ζ` | `e'/(eζ)` has a finite limit as `κ → 0` and is independent of `ζ`: no hidden negative power of `κ`; the new `E'` has mean value 0 over a period |
| `t5_separatrix.py` | Lemma 9.2: `w_in+δ𝔰 = O(δ²)`, `τ` grows by `δ+O(δ²)`, `H_0` changes by `O(δ²)`, six pairs | all constants stable for `δ = 0.04, 0.02, 0.01` |
| `t4_bodies.py` | Sections 7–10 together: true separatrices for `δ = 0.1`, two or three corrections on both sides, `R` from (10.4), chord lengths from (2.3) at 8 points `v`, some of them in the corrected zones on both sides of both fixed points | see below |

`t4_bodies.py`, `sup|E'|` in the successive windows (`σ = +`, then `σ = −`), and the final test:

| `(N,p)` | radius | `σ = +` | `σ = −` | max `|ℓ(v+2π/N)−ℓ(v)|` | max `|R(v+2π/N)−R(v)|` |
|---|---|---|---|---|---|
| (4,1) | 1.41421 | 8.7e-19, 1.2e-19, 1.2e-20 | 1.0e-21, 1.3e-22, 1.3e-23 | 9e-47 | 0.20 |
| (6,1) | 1.15470 | 6.7e-20, 6.3e-21, 2.7e-22, 2.0e-24 | 5.2e-21, 4.9e-22, 1.7e-23, 1.4e-25 | 7e-47 | 0.09 |
| (8,1) | 1.08239 | 2.2e-20, 1.3e-21, 2.8e-23 | 5.7e-21, 3.2e-22, 6.2e-24 | 5e-47 | 0.06 |
| (8,3) | 2.61313 | 4.4e-19, 7.4e-20, 7.6e-21 | 1.3e-22, 2.3e-23, 2.9e-24 | 1e-45 | 0.34 |
| (10,3) | 1.70130 | 4.2e-20, 4.7e-21, 3.1e-22 | 1.1e-21, 1.2e-22, 5.7e-24 | 4e-46 | 0.12 |
| (12,5) | 3.86370 | 2.2e-19, 4.1e-20, 4.1e-21 | 5.1e-23, 1.0e-23, 1.3e-24 | 5e-46 | 0.50 |
| (14,3) | 1.27905 | 8.0e-21, 5.0e-22, 1.2e-23 | 1.8e-21, 1.1e-22, 2.3e-24 | 9e-47 | 0.05 |
| (32,1) | 1.00484 | 7.7e-22, 2.8e-24, 3.4e-27 | 7.1e-22, 2.5e-24, 3.0e-27 | 1e-47 (after one correction) | 0.013 |

The first column of numbers in each case is the gap of the unperturbed separatrices. The equality of the chords up to rounding (46 digits), with `f` changed on both sides, tests all signs in Sections 3 and 10; the decay in the windows tests Section 7. After the first and the second correction `|∫E'|` over a period is at most `8·10^{−6}` times `sup|E'|` (interpolation and quadratic errors; there is no constant term). The case (32,1) is a pair near the unit disc.

## 5. Credit, literature, style

* Read in the source: [BL01] (Conjecture 2, Theorems 1, 2, 4, Lemma 2), [ANRY23, §7] (Problem 5 and the sentence after it are quoted correctly), [FRSY26, §1] ("remains open even in the plane"), [BT19, §5] (two links, disjoint strips `I^a, I^b`, map `(x,y) ↦ (x,y+ψ(x))`: described correctly), abstracts of [HR26], [Had26a], [Had26b], [Che26], [YZ17]. Bibliographic data of the other journal articles agree with Crossref ([San51] is not listed there).
* The statements about [Iv1] agree with the companion paper, and the promoted theorem agrees with its Theorem A (even denominators only) and Theorem B(b) (many common boundary points near discs with odd denominator).
* Search for the planar problem (web, arXiv, October–December 2026): no other solution found. "As far as we know, Theorem 1 is new" is justified.
* Author line, pdfauthor, Acknowledgments sentence: exact. No other tools, companies, e-mail addresses. Abstract and introduction claim nothing beyond the theorems. The text compiles without warnings.

## 6. The merged version (md5 c9571e2afa4d85a2b49484b9a7139d30)

It is the result of `fixes.diff` (md5 90134a063d6c14aa8f20758771fa1ce4) with eight further changes; nothing else is different. I checked each of them:

1. Abstract: "with the closed unit disc in its interior". True for all bodies, `ρ_K = (1+R²)^{1/2} > 1`.
2. Section 1.2: one line of layout.
3. Section 1.3: "claims" for the unrefereed manuscript on `n ≥ 4`. Fine.
4. Section 1.5: "This paper does not decide whether …". Fine.
5. Conventions: absolute constants depend at most on `N` and `p`. This is what the proofs give.
6. Lemma 9.2: `ε_1 ≤ min{c_0, c_1/8}`. Correct, and useful: `m_σ(v)` in part (a) is then defined for `0 < v ≤ ε_1`.
7. Section 10.2, why the curve is a graph between `X_∘` and `X_0`: `x_{n+1} = x_n∘x_1` holds for `x ∈ [X_∘, x_1(X_∘)]`, because the initial curve is invariant and `x_1(x) ∈ I`; `x_n` is increasing, `x_n(x_1(X_∘)) = x_{n+1}(X_∘)`. So the intervals `[x_n(X_∘), x_{n+1}(X_∘)]` follow each other and every position occurs once. Correct.
8. Remark 11.3: `r` is now explained by a reference to Corollary 1. Correct.

Theorem 1, Corollary 1 and Theorem 2 are printed there exactly in the form of Section 1 and of `fixes.diff`. It compiles in three runs without warnings (20 pages); author line, pdfauthor and Acknowledgments are exact.
