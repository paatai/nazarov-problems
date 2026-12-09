# Hostile audit C: constructor C (third pass), log-spiral vertices (Problem 3, `prob:ML2`)

**Role.** Hostile auditor (`targets/ROLES.md`). Started 2026-12-09 20:02 UTC, finished 20:35 UTC. The blind reconstruction of this pass was not read.

**Audited versions** (md5 re-checked unchanged at the end):

| File | md5 |
|---|---|
| `constructor_C.md` (661 lines) | `f0b7f92601ec40f70af9422ca5b3f128` |
| `code_C/certify_gauge.py` | `2ccd5fc3959c17cabc6b5cf900c42e19` |
| `code_C/gauge_sector.py` | `f28459fcf90a54e49e4f19936d3c3880` |
| `code_C/spiral_pencil_fem.py` | `2129c149961d042442c4a5c6e42e2861` |
| `code_C/strict_gauge_check.py` | `fcb30fd3ef58ecdcd1d232e6371ec2e9` |
| `code_C/gauge_dense_check.py` | `a91261b9c937f2c4d0d004a94459609d` |

**Scratch.** `code_hostile_C/` holds scripts and `.out` files. All runs were single-threaded under `nice -n 10`, and no bytecode was written into `code_C/`.

**Overall verdict: VALID WITH FIXES.**
- **No fatal and no serious finding.** Every [proved] item is VALID or VALID WITH FIXES. The nine findings in §2 (m1–m9; m7 is optional) are all minor and fully specified, and none changes the statement of a result.
- **Cor. 4.9 (computer-assisted).**
  - The certificate reruns identically.
  - It was re-certified independently, with a different formula for τ_g², one-ulp outward rounding, exact rational gradients and an exact tiling check: sup τ_g ≤ 0.8903, 0.9235, 0.9565, 0.9811 on the four intervals (constructor: 0.9035, 0.9377, 0.9717, 0.9972).
- **Novelty.**
  - The methods of §§3–4 are KNOWN IN SUBSTANCE: Agmon–Nirenberg 1963 (not cited by C; precursor Lax 1957), Kondrat'ev 1967, Keldysh.
  - The statements at log-spiral vertices (Theorems S, D, U, U′; Cors. U.1, 4.8, 4.9; Props. 4.6, 4.7, P) are NEW AS FAR AS WE CAN TELL.

---

## 1. Verdict table

Line numbers refer to `constructor_C.md`.

| Item (line) | Tag | Verdict | What was checked |
|---|---|---|---|
| Lemma 1.1 (l. 70) | [proved] | VALID | Φ is a diffeomorphism and its inverse is as stated. The metric is \|dy\|² = e^{2t}(dt² + \|dω+βX dt\|²) and the volume form is e^{3t}dt dσ. Part (d) was checked in 30-digit arithmetic on a non-harmonic v (errors ≤ 1.1e−32; `check_identities.out` item 1). |
| Lemma 1.2, identity (1.1) (l. 98) | [proved] | VALID | The weak form uses only w ∈ H¹_loc with values in 𝒱 = H¹_0(Σ), so no regularity of ∂Σ is needed beyond the zero trace. Caccioppoli, testing with η²w: ∬η²(\|Dw\|²+\|∇w\|²) ≤ 4∬η′²w² ≤ 64πM₀²e^{s+1}. The constant holds because 64e = 173.97 < 174. |
| Lemma 2.1 (l. 143) | [proved] | VALID | L(μ) = −A(I−K(μ)); K₁ and K₂ are compact (Rellich holds for H¹_0 of any bounded open set); analytic Fredholm theorem. Symmetry μ ↦ μ̄ from real coefficients, μ ↦ −μ̄ from the adjoint identity (l. 149). |
| Theorem S (a)–(d) (l. 151) | [proved] | VALID | The factorization ℓ_μ(φ,φ) = (μ−iβκ)²−ρ² was checked on a 40-dimensional skew model (6.7e−16; `check_identities.out` item 4). Also checked: κ² ≤ ‖Jφ‖² ≤ m_X²‖∇φ‖²; \|Re z±\| ≥ ρ ≥ γ₁; \|Im z±\| ≤ \|β\|m_X\|Re z±\|. The resolvent bound follows from the angle between μ and z± (constant sin²(θ₀−θ_*)). Discreteness comes from Lemma 2.1. |
| S-2D (l. 176) | [proved] | VALID | log z maps the planar log-spiral domain onto a slanted strip; 𝔖 = {πn(1+β²)/ℓ} recomputed. |
| Lemma 3.1 (l. 186) | [proved] | VALID | Absolute convergence for Re μ < ½ follows from the energy bound of Lemma 1.2. Dominated convergence handles the truncated test functions; integration by parts in t. Meromorphic continuation by Lemma 2.1; holomorphy in \|Re μ\| < γ₁ by Theorem S. |
| Theorem X (l. 195) | [proved] | VALID WITH FIXES (m1, §0 only) | Vertical-line bounds come from S(c) with θ₀ = (θ_*+π/2)/2. Re 𝔖 is locally finite, since 𝔖 ∩ {\|Re μ\| ≤ σ} is bounded. The contour shift is tested against χ⊗ψ, and the residues solve the homogeneous equation. A Lipschitz Σ enters only through 𝒱. |
| Lemma 3.2 (l. 212) | [proved] | VALID | Compactness of the torus and linear independence of distinct exponentials. |
| Theorem D (l. 218) | [proved] | VALID WITH FIXES (m2, §0 only) | Two-sided bounds on H_h; Minkowski lower bound on [s−1,s]; asymptotics with error O(1/\|s\|). In (ii), H = O(r^K) for all K contradicts N ≤ S. The two cases are mutually exclusive since h ≢ 0. |
| Lemma 4.1 (l. 266) | [proved] | VALID | Domain monotonicity gives λ_k(Σ) ≥ λ_k(S²). Then ν_k ≥ (ℓ+½)² ≥ k/4 for k ≤ (ℓ+1)². Factorization K₂ = EE*. |
| Lemma 4.2 (l. 274) | [proved] | VALID | Block elimination for the linearization 𝕂. |
| Lemma 4.3 (l. 278) | [proved] | VALID (m7, optional) | The det₃ bound follows from Weyl's inequality and the scalar inequality; the latter holds with constant ≤ 1.000 for q ∈ [2,3] (`check_identities.out` item 3), so Γ = 9 is valid. The rank-one identity for 𝒟_{x,y} was re-derived from det₃(I+A) = det(I+A)·exp(−tr A + ½ tr A²). |
| Lemma 4.4 (l. 290) | [proved] | VALID | Hadamard factorization with genus p₀ = ⌊ρ⌋, and log\|E(u,p₀)\| ≤ C_λ\|u\|^λ for λ ∈ [p₀, p₀+1]. |
| Theorem U (l. 251, proof l. 300) | [proved] | VALID (attribution: m8) | See the note below the table. |
| Cor. U.1 (l. 318) | [proved] | VALID | m_X = sup_Σ sin ϑ = (1+((min ψ)₊)²)^{−1/2} re-derived. Uses the paper's Prop. D, whose status is: hostile audit plus both paper audits, no blind reconstruction. |
| Lemma 4.5 (l. 330) | [proved] | VALID | The conjugation ℓ^g_μ(φ,χ) = ℓ_μ(e^{μg}φ, e^{−μ̄g}χ) was expanded by hand. The identities of (c) (1+τ² = (1+β²\|X\|²)𝔞, the sup formula, the q-form) were checked on 2·10⁵ samples, error ≤ 1.3e−15 (`check_identities.out` item 2). The constant 2(1+β²) in (e) is correct. |
| Theorem U′ (l. 359) | [proved] | VALID | The numerical range of ℓ^g gives the θ_g sector. The proof of Theorem U goes through with Lemma 4.5(b,e) in Step 1 and the factor e^{−(1+2‖g‖∞)μ} in Step 3. |
| Prop. 4.6 (l. 370) | [proved] | VALID | Circulation: X·∇g has mean 0 on each orbit, so ess sup(1−βX·∇g) ≥ 1 near the orbit, which gives tan θ_g ≥ \|β\|x. For log-spiral cones, the orbit ϑ = c lies in Σ iff cot c > max ψ. |
| Prop. 4.7 (l. 379) | [proved] | VALID | First-order variation of τ_g² for g = εχφ_U near Z; strictness holds when Z misses the maximal orbits. |
| Cor. 4.8 (l. 394) | [proved] | VALID | Closedness of 𝒦 and joint continuity of τ_{g±,β} give a uniform η. |
| Cor. 4.9 (l. 403) | [proved, computer-assisted] | VALID WITH FIXES (m3, m4) | See §3. The rerun is identical to `output_certify.txt` (2 min 31 s), and an independent re-certification passed. The certified criterion implies tan θ_g < 1, hence θ_g < π/4 (Lemma 4.5(c)), and Theorem U′(2) applies. β < 0 follows by the reflection y₂ ↦ −y₂, since ψ is even. |
| Lemma 5.1 (l. 447) | [proved] | VALID WITH FIXES (m5) | ∂T meets S² transversally because Y is tangent to ∂T. The elliptic regularity citation needs H² regularity first. |
| Prop. P (l. 455) | [proved] | VALID | The formulas for H_{h_μ} and N_{h_μ} are correct, with the natural logarithm as in the paper (l. 62). \|C\| < A when ν ≠ 0. N is non-constant iff c ≠ 0 and ν log 2 ∉ πℤ. The ranges were reproduced from the reported eigendata (`check_identities.out` item 5): P1 [5.458, 6.754], P2 [4.897, 5.155], P5 [7.830, 8.910]. |
| PW, direction "Paley–Wiener property ⇒ Lemma M" (l. 546) | [proved] | VALID | Ŵ is entire, G = Ŵ, and uniqueness of the Laplace transform concludes. |
| §8(a), ledger row C1a (l. 579) | [proved] | VALID (m9, citation) | See the note below the table. |
| Other labels | [sketch], [heuristic], [numerical], [open] | Correct | U-d, U′-dual/horn, Re-bottom, LP and the uniformity remark of §8(a) are sketches. C1b is heuristic, with Missing Lemma A stated. M is open. The §6 items are [numerical] and reproduce (§4). |

**Theorem U, Steps 1–4 re-derived.**
- **Entire transform.** Under Theorem D(ii), Ŵ is entire.
- **Order.** G_φ has order ≤ 2, via δG_φ and Lemma 4.4.
- **Phragmén–Lindelöf.** It is applied in \|arg μ\| < θ₀ and needs α = π/(2θ₀) > 2, i.e. θ₀ < π/4. This is exactly where θ_* < π/4 is used. Only the right half-plane is needed.
- **Paley–Wiener.** ∫\|g\|²e^{−2σt} ≤ M²e^{2σ}, so g = 0 on (−∞,−1); connectedness then gives h ≡ 0.
- **Completeness step.** The implication "no pole of Ŵ ⇒ W ≡ 0" is fully proved by Steps 3–4; no separate completeness theorem is invoked.

**§8(a) checked in detail.**
- E_f/\|y′\| = −r∂_rΨ, and E_f⁺/\|y′\| ≤ rφ′(r) = (log(1/r)(log log(1/r))²)⁻¹. This bound is nondecreasing and its Dini integral is exactly 1.
- The fixed-frame bound applies once e_f(4ρ₀) ≤ 1/32. It is a direct consequence of the paper's Theorem E(b),(c) and Cor. `cor:iterE` (see m9).
- Tilt-curve case: sup_θ(−r𝐚′·e_θ)⁺ = r\|𝐚′\|.

---

## 2. Findings by severity

### Fatal
None.

### Serious
None.

### Minor (each with an exact fix)

**m1. §0, Theorem X (l. 34): the restatement omits σ > 0.**
- *Fix:* replace "has, for every $\sigma$ outside a discrete set," by "has, for every $\sigma>0$ with $\sigma\notin\operatorname{Re}\mathfrak S$ (a discrete set),", as in the body (l. 195).

**m2. §0, Theorem D(i) (l. 39): Π is not "a finite trigonometric sum".**
- By l. 222, Π(s) = (2+2a)log 2 + log(G(s+log 2)/G(s)), where G is a positive trigonometric polynomial. So Π is almost periodic, but not a trigonometric polynomial.
- *Fix:* replace "(a finite trigonometric sum)" by "(the logarithm of a ratio of two positive trigonometric polynomials, $\Pi(s)=(2+2a)\log2+\log\frac{G(s+\log2)}{G(s)}$)".

**m3. Cor. 4.9(a) (l. 407–408): the tiling argument is incomplete as written.**
- Positive orientation plus a star-shaped boundary polygon does not exclude an overlap compensated by an uncovered hole. The certificate needs the triangles to *cover* P_I.
- *Fix (text):* replace "All triangles are positively oriented, and the boundary nodes, sorted by angle, form a polygon star-shaped about $0$ (all consecutive cross products are $>0$). So the triangles tile the closed polygon $P_I$." by "All triangles are positively oriented. The boundary nodes, sorted by angle, form a polygon star-shaped about $0$ (all consecutive cross products are $>0$). The oriented boundary of the sum of the triangles is this polygon: every interior edge occurs in exactly two triangles, with opposite orientations, and the remaining edges are the polygon edges. By the degree argument every point of the closed polygon $P_I$ lies in some triangle."
- *Fix (code):* add the edge check to `certify_gauge.py`; `tiling_check` in `code_hostile_C/independent_certificate_check.py` is a template.
- *Status:* the property holds for all four meshes, checked exactly (144 unmatched edges, equal to the 144 polygon edges).

**m4. Cor. 4.9(b),(d) (l. 411–417): three rigor statements are asserted but not checked by the script.**
- (i) "$\nabla_zg$ is enlarged by $\pm10^{-10}$" is not compared with the actual float error.
  - *Fix:* append "(a posteriori, an exact rational recomputation of the P1 gradients from the floating-point nodes and nodal values gives errors $\le1.2\cdot10^{-15}$)", or add this check to the script (function `exact_gradients` in `code_hostile_C/independent_certificate_check.py`).
- (ii) The containment step (b) evaluates `np.log` and `np.cos`, which are not correctly rounded.
  - *Fix:* add "Library evaluations of $\log$ and $\cos$ in (b) have errors below $10^{-15}$, far below the margin $1.3\cdot10^{-2}$."
- (iii) The right endpoint is the double nearest to 1.15, which is 1.14999999999999991…, below 1.15. The relative 10⁻¹² outward rounding of every β₂-dependent term already covers β ≤ 1.15·(1+10⁻¹²), but this should be explicit.
  - *Fix:* in `certify_gauge.py` use `np.nextafter(1.15, 2.0)` as the right end of the last interval, or add "the relative outward rounding covers $\beta\le1.15(1+10^{-12})$".
- None of the three affects the conclusion (§3).

**m5. Lemma 5.1 (l. 452): the regularity citation skips H² regularity.**
- [GT, Lemma 9.17] is an a priori estimate for u ∈ W^{2,p} ∩ W^{1,p}_0, and [GT, Thm 9.15] is an existence theorem. Neither applies directly to a weak solution φ ∈ H¹_0.
- *Fix:* replace "$L^p$ theory on $C^{1,1}$ (here $C^2$) domains [GT, Thm 9.15 and Lemma 9.17], applied to each component in local charts with the right side in $L^2$, then $L^{p}$ for all $p<\infty$ by bootstrap and Sobolev embedding," by the following. "Global $H^2$ regularity [GT, Thm 8.12] ($C^{1,1}$, here $C^2$, boundary; Lipschitz principal coefficients; lower-order terms moved to the right side, which lies in $L^2$), applied to each component in one stereographic chart (Σ̄ avoids the south pole), gives $\phi\in H^2(\Sigma)$. The right side then lies in $L^p$ for every $p<\infty$. [GT, Thm 9.15] gives a solution in $W^{2,p}\cap W^{1,p}_0$, which equals $\phi$ by uniqueness in $W^{2,2}\cap W^{1,2}_0$ ([GT, Lemma 9.17] with $p=2$),"

**m6. §6 (table, l. 523): the P3 angle conflicts with the text.**
- The table gives "1.23 (50.8°)", while the text (l. 507) and the ledger (l. 654) give 52.2°. Both are right for different eigenvalue sets: 52.15° is the last member 19.777+25.452i of the n=64 run in `output_pencil.txt`, while 1.23 comes from the eigenvalues computed by `gauge_sector.py`.
- *Fix:* replace "1.23 (50.8°)" by "1.23 (50.8°; eigenvalues computed by `gauge_sector.py`; the n=64 run above reaches 1.29, i.e. 52.2°)".

**m7. Lemma 4.3 (l. 278): Γ = 9 is valid but loose (optional, no fix required).**
- The scalar inequality log\|(1+z)e^{−z+z²/2}\| ≤ Γ_q\|z\|^q holds with Γ_q ≤ 1 for q ∈ [2,3]. The value at q = 2 is attained at z = −2, and Γ_3 ≈ 0.58.

**m8. §0 (l. 13–14) and §9 (l. 618–627): the Agmon–Nirenberg precedent is not cited.**
- Agmon–Nirenberg (Comm. Pure Appl. Math. 16 (1963), 121–239) treat t-invariant elliptic problems in cylinders written as ODEs in a Banach space, under resolvent hypotheses in sectors. They prove:
  - asymptotic expansions in exponential solutions (Theorem X);
  - completeness of exponential solutions;
  - unique continuation at infinity, i.e. rapidly decaying solutions vanish (the scheme of Theorem U).
- Their tools are the Fourier–Laplace transform, Paley–Wiener, contour deformation and Phragmén–Lindelöf. Lax (Comm. Pure Appl. Math. 10 (1957), 361–389) is the precursor: for translation-invariant elliptic problems in cylinders, square-integrable solutions decay exponentially.
- C cites Agmon–Nirenberg only for log-convexity (l. 567). The "Mellin–Floquet reduction" listed as NEW (l. 621) is a change of variables.
- *Fix in §9:* replace "The method of §§2–3 is Kondrat'ev's (Trudy MMO 16, 1967) and Kozlov–Maz'ya–Rossmann's operator-pencil theory, in its simplest $t$-invariant form; §4 is the classical Keldysh/Agranovich completeness argument (Phragmén–Lindelöf plus Carleman's determinant) adapted to a gyroscopic pencil." by the following. "The method of §§2–3 is that of Agmon–Nirenberg (Comm. Pure Appl. Math. 16 (1963)) and Kondrat'ev (Trudy MMO 16, 1967) for $t$-invariant elliptic problems in cylinders, in its simplest form. The proof of Theorem U is Agmon–Nirenberg's unique continuation at infinity (see also Lax, Comm. Pure Appl. Math. 10 (1957)), with the order of the resolvent obtained from Carleman's determinant as in Keldysh's completeness theorem. The spiral-specific inputs are Theorem S and the angle condition $\theta_*<\pi/4$."
- *Further fixes in §9:* delete "the exact Mellin–Floquet reduction of spiral vertices," from the NEW list, and after "every individual tool" insert "and the overall scheme of the proofs of Theorems X and U".
- *Fix in §0 (l. 14):* replace "(a Keldysh-type completeness argument)" by "(the Agmon–Nirenberg unique continuation at infinity, with a Keldysh-type order bound)".

**m9. §8(a) (l. 579) and ledger row C1a (l. 658): cite the verified paper result instead of the hostile-only Cor. F.2.**
- The [proved] claim rests on constructor B's Cor. F.2, which `AUDIT.md` lists as hostile-audited only (VALID WITH FIXES, wording fix F.2-i).
- The same bound follows from the paper's own results:
  - Theorem E(b),(c) at each scale with θ = e_f(4t) gives the factor 1+15.96θ;
  - equivalently, Cor. `cor:iterE` with η̄(t) = 4e_f(4t), since η_D(0,t) ≤ t⁻¹ ess sup_{\|w′\|<4t}E_f ≤ 4e_f(4t), gives exp(23.04∫e_f(4t)dt/t);
  - so the factor exp(23.1∫…) stays valid.
- *Fix:* replace "[proved; a direct application of Cor. F.2 of `constructor_B.md`]" by "[proved; Theorem E(b),(c) of the paper at each scale with $\theta=e_f(4t)$, iterated as in its Corollary `cor:iterE` (equivalently, the fixed-frame variant of Cor. F.2 of `constructor_B.md`)]". In ledger row C1a, replace "(via Cor. F.2)" by "(via paper Thm E / Cor. iterE)".

---

## 3. Corollary 4.9: rerun and independent re-certification

**Rerun.** `code_hostile_C/rerun_certify.out` (2 min 31 s, single core) reproduces `code_C/output_certify.txt` line for line:
- the four bounds are 0.9035, 0.9377, 0.9717, 0.9972 (CERTIFIED);
- the fifth interval [1.15, 1.17] gives 1.0141 (FAIL), as reported;
- the certified containment bounds on the four certified intervals are max F_β ≤ −1.325e−2, −1.362e−2, −1.319e−2, −1.357e−2.

**Code review of `certify_gauge.py`.**
- The interval bound uses outward relative rounding of 10⁻¹² after every operation or short chain of operations. A correctly rounded operation has relative error ≤ 2⁻⁵³, so this is valid.
- The chart q-form (l. 415) equals the frame form of Lemma 4.5(c) (1.3e−15 on 2·10⁵ samples).
- The star-shapedness of Σ_β in the chart was re-derived: d/dϑ[cot ϑ − ψ(φ−β log sin ϑ)] = −(1+c²) + βψ′c < 0 when \|βψ′\| < 2. So Σ_β ⊂ P_I iff F_β ≤ 0 on ∂P_I, and the Lipschitz remainders for the sampling gaps are as stated.
- Remaining documentation gaps: m3 and m4.

**Independent re-certification** (`code_hostile_C/independent_certificate_check.py`, output `.out`; 2 min 17 s). It uses the same meshes and the same gauges, built with C's own routines.

| Check | Result on all four intervals |
|---|---|
| (a) exact rational P1 gradients | max \|G_float − G_exact\| ≤ 1.2e−15 |
| (b) exact orientation and edge-chain tiling | all 3456 triangles positive; boundary chain equals the polygon |
| (c) interval bound, direct form, 1-ulp `nextafter` rounding, own sub-boxes | sup τ_g ≤ 0.8903, 0.9235, 0.9565, 0.9811 (last interval: 576 sub-boxes per triangle, 6 β-subintervals) |
| (d) containment cross-check, 4000 angles × 21 values of β, root finding | min(r_P − r_Σ) = 8.6e−3 to 9.2e−3 > 0 |

- The direct form used in (c) is (1+β²x₂)((1−β∇g·X_e)² + \|∇g\|²(1+r²)²/4) − 1.
- Self-test (`selftest_interval_bound.out`): on the first interval, 8·10⁵ random (point, β) samples per β-subinterval satisfy box bound − point value ≥ 5.7e−6. The direct form and the q-form agree to 1.4e−15.
- The independent bounds lie between the sampled maxima (0.8896, 0.9228, 0.9558, 0.9806) and C's bounds, as they must.
- **Conclusion:** tan θ_g < 1 for every β ∈ [0.99, 1.15], so the claim of Cor. 4.9 holds.

---

## 4. Numerics (§6): reruns and labels

- **Pencil FEM.** `rerun_pencil_cheap.py` (1.6 s) reruns the half-space validation at n = 24 and P1, P2, P5 at n = 32. It reproduces `output_pencil.txt` digit for digit; for example, P1 gives λ₁ = 3.834506, μ = 3.408092 ± 0.641276i, N ∈ [5.4626, 6.7592], and max \|arg μ\| = 20.10°.
- **Theorem S on the data.** Re μ ≥ γ₁ and \|Im μ\| ≤ \|β\|m_X Re μ hold for every computed eigenvalue in every case (largest ratio 0.73).
- **Strict-gauge check.** `strict_gauge_check.py` reruns identically (`rerun_strict_gauge.out`). The explicit gauge of Prop. 4.7 gives tan θ_g = 0.9940 (P5) and 0.9853 (P1) at β₀, and reaches only β₀ + 0.01 for P1, as stated at l. 538.
- **Labels.** P-num, Val, U′-num and P3-num are correctly tagged [numerical]. "Converged to 3 digits" for P1 is supported by n = 32 versus n = 64: 3.408 vs 3.405, and N range [5.463, 6.759] vs [5.459, 6.754]. The only label issue is m6.
- **Not rerun.** The n = 64 cases, the threshold scans of `gauge_sector.py` and `gauge_dense_check.py`. These are [numerical] only, and the one [proved] claim resting on gauges (Cor. 4.9) was re-certified independently.

---

## 5. Novelty

**Searches done** (web search, 2026-12-09), with what each found:
1. "harmonic functions logarithmic spiral cone boundary vertex unique continuation": Dipierro–Felli–Valdinoci (unique continuation in cones with Neumann data, Ann. IHP C 2020; arXiv:1903.11520), Kriventsov–Li (Rev. Mat. Iberoam. 41 (2025)), Ancona (positive harmonic functions in cones and cylinders, Rev. Mat. Iberoam. 2010). No spiral vertices.
2. Agmon–Nirenberg 1963: content confirmed through Nirenberg's EQUADIFF (Prague 1962) summary. It covers expansions in exponential solutions, their completeness, and unique continuation at ∞ for t-invariant problems in cylinders, by Fourier–Laplace transform, Paley–Wiener, contour deformation and Phragmén–Lindelöf.
3. Lax 1957 (Comm. Pure Appl. Math. 10): a Phragmén–Lindelöf theorem in harmonic analysis. Per Nirenberg's summary, it shows that square-integrable solutions of translation-invariant elliptic problems in cylinders decay exponentially.
4. Kozlov–Maz'ya, *Differential equations with operator coefficients* (1999), on general ODEs with operator coefficients; Kozlov–Maz'ya–Rossmann (AMS Surveys 85, 2001); Kozlov–Maz'ya (Funct. Anal. Appl. 1988); Maz'ya–Plamenevskii. Except for the 1999 book, these concern conical points (Mellin pencils). The search found no treatment of spiral similarities in any of them.
5. "elliptic … invariant under spiral similarity … quadratic pencil gyroscopic": nothing relevant. A spectral study of spiral quantum waveguides (Archimedean spirals) is a different problem.
6. "doubling index boundary Lipschitz domain arXiv 2025 2026": Engelstein–Jeznach–Sire (arXiv:2502.03294, higher codimension, C^{1,1}), Gallegos (arXiv:2201.12307, small Lipschitz constant), arXiv:2506.19130 and arXiv:2507.23614 (interior), Kenig–Zhao survey (2026). None treats spiral vertices.
7. "spiral cone / logarithmic spiral cone / twisted cone harmonic … vanishing order": only Kriventsov–Li, plus an unrelated paper on log-spiraling helicoids (minimal surfaces, Comm. Anal. Geom. 2018).

The paper's own bibliography and C's §9 list were also checked: Adolfsson–Escauriaza, Kukavica–Nyström, Adolfsson–Escauriaza–Kenig, LMNN, Zhu–Zhuge, Cai–Zhuge, Kenig–Zhao, Kenig–Zhu–Zhuge, Felli–Ferrero, Kriventsov–Li.

**Why the existing boundary results do not apply.** Log-spiral cones with β ≠ 0 and non-constant ψ have:
- arbitrary Lipschitz constant;
- no tangent cone, so they are not "conical" in the sense of Kriventsov–Li Def. 1.1;
- for C's profiles, no convexity: the angular second derivative ψ + ψ″ − βψ′ of the graph function takes negative values (for ψ = 0.3+0.5cos 2x it equals 0.3 − 1.5cos 2x + β sin 2x);
- no quasiconvexity, since the Euler defect βrψ′ has fixed size at all scales.

So none of the C^{1,α}/C^{1,Dini} (Adolfsson–Escauriaza, Kukavica–Nyström), convex (Adolfsson–Escauriaza–Kenig), quasiconvex (Zhu–Zhuge), polytope (Cai–Zhuge), small-constant (Gallegos, Tolsa) or conical-point (Felli–Ferrero, Kriventsov–Li) results covers them.

**Per-item verdicts.**

| Item | Verdict | Basis |
|---|---|---|
| Lemmas 1.1–1.2 (spiral coordinates, "exact Mellin–Floquet reduction") | KNOWN IN SUBSTANCE | A change of variables: a spiral-invariant domain becomes a straight cylinder with t-independent coefficients, the setting of Agmon–Nirenberg and Kondrat'ev. C's claim of NEW should be dropped (m8). |
| Lemma 2.1, Lemmas 4.1–4.4, Lemma 5.1 | KNOWN | Analytic Fredholm theorem, Weyl asymptotics, Carleman/Simon bounds for det₃, Hadamard–Borel, elliptic regularity. |
| Theorem S (spectral sector \|Im μ\| ≤ \|β\|m_X\|Re μ\|, angle θ_*) | NEW AS FAR AS WE CAN TELL | Statement specific to the gyroscopic pencil of spiral vertices. The proof is the standard numerical-range argument for quadratic pencils (Markus; Kozlov–Maz'ya–Rossmann Ch. 1). |
| S-2D | KNOWN | Conformal map; paper Theorem C. |
| Theorem X | KNOWN IN SUBSTANCE | Agmon–Nirenberg 1963; Kondrat'ev 1967; Maz'ya–Plamenevskii; Kozlov–Maz'ya 1999. Only the H¹_0 weak setting is needed for Lipschitz Σ. |
| Theorem D | NEW AS FAR AS WE CAN TELL (statement); method KNOWN | A corollary of Theorem X. It is the non-conical counterpart of Kriventsov–Li Thm 1.1, where the doubling index has a unique limit in [0,∞]: at spiral vertices that limit is replaced by an asymptotically quasi-periodic Π. |
| Theorem U | NEW AS FAR AS WE CAN TELL (statement); proof KNOWN IN SUBSTANCE | No prior strong unique continuation result at log-spiral boundary vertices was found. The proof is Agmon–Nirenberg's unique continuation at infinity (precursor: Lax 1957), with the Keldysh/Markus order bound. |
| Cor. U.1 | NEW AS FAR AS WE CAN TELL | Partial positive answer to `prob:ML2` for \|β\|m_X < 1; uses the paper's Prop. D. |
| Lemma 4.5, Theorem U′ | NEW AS FAR AS WE CAN TELL | Conjugation by e^{μg} amounts to changing the radial function in the Mellin transform, an elementary device. The angle formulation with a spiral-homogeneous gauge was not found. |
| Props. 4.6, 4.7, Cor. 4.8 | NEW AS FAR AS WE CAN TELL (elementary) | Circulation obstruction and strict improvement. |
| Cor. 4.9 | NEW AS FAR AS WE CAN TELL (computer-assisted) | Specific to one profile; independently re-certified (§3). |
| Prop. P | NEW AS FAR AS WE CAN TELL | The exact modes are elementary. The phenomenon, a doubling index that is periodic and non-constant in log r forever at a boundary point of a Lipschitz domain, contrasts with the unique limit at conical points (Kriventsov–Li). The existence of such a mode is [numerical] only. |
| §8(a) (C¹ non-rotating models) | KNOWN IN SUBSTANCE | Direct application of the paper's Theorem E / Cor. `cor:iterE`, which the paper itself rates known in substance (Zhu–Zhuge Remark 3.6, LMNN Lemma 4). |

**Comparison with C's §9.** C's own list of NEW items (l. 621–624) agrees with the table above except in two respects:
- the "exact Mellin–Floquet reduction" should be dropped;
- the proofs of Theorems X and U should be credited to Agmon–Nirenberg (and Lax), not only to Kondrat'ev and Keldysh/Agranovich (m8).

C's "KNOWN in substance: every individual tool" is correct but incomplete: the whole scheme of §§3–4, not only its individual tools, is Agmon–Nirenberg's.

---

## 6. Files in `code_hostile_C/`

| File | Content |
|---|---|
| `check_identities.py` / `.out` | Lemma 1.1(d) in 30 digits; Lemma 4.5(c) identities and the certificate's chart formula; the det₃ scalar constant of Lemma 4.3; the Theorem S(a) factorization; Prop. P ranges. |
| `rerun_certify.out` | Rerun of `code_C/certify_gauge.py`, identical to `output_certify.txt`. |
| `independent_certificate_check.py` / `.out` | Independent re-certification of Cor. 4.9 (checks (a)–(d) of §3). |
| `selftest_interval_bound.py` / `.out` | Randomized self-test of the independent interval bound. |
| `rerun_pencil_cheap.py` / `.out` | Cheap rerun of `spiral_pencil_fem.py` (validation, P1, P2, P5 at n = 32). |
| `rerun_strict_gauge.out` | Rerun of `code_C/strict_gauge_check.py`, identical to `output_strict_gauge.txt`. |

No PDFs, no third-party sources, all files < 15 kB.
