# Paper audit 1: `paper/busemann-petty-5/`, version 1

Paper Auditor 1, working independently. I did not read the other auditor's report (`AUDIT_paper_2.md`) or scratch
folder (`code_audit2/`). Date: 2026-12-10 (UTC).

- **Audited files.** `main.tex`, md5 `acb3b45dc8d9e1ca294b4bb3d2bbfc88` (confirmed at the start and at the end;
  identical to the copy in commit `83bd8d08`), and the working-tree `main.pdf`, md5 `f3bec709d01d1fe8ac8ea54cc48ab7b6`
  (confirmed; 14 pages; not overwritten or deleted).
- **Read.** `main.tex` (all 546 lines), `STATUS.md`, and in `targets/busemann-petty-5-8/`: `AUDIT.md` (the
  coordinator's verdict, the verified record), `NOTE.md`, `constructor_A.md`, `audit_hostile_A.md`,
  `blind_reconstruction_A.md`, `blind_statements_A.md`, `code_A/README.md`, `code_A/newton_rev_restart.txt`.
  The literature I obtained and read is listed in §4. Sources were kept in `/tmp` and not copied into the repository.
- **Scratch.** My scripts and their outputs are in `paper/busemann-petty-5/code_audit1/` (list at the end). Builds and
  reruns were done in fresh directories under `/tmp`.
- I made no git writes of any kind. I edited nothing except this report and `code_audit1/`.

## Verdict: PASS WITH FIXES

**Mathematics.** Every theorem, proof and formula I checked is correct: Theorems A–C, Proposition D, all lemmas,
corollaries and remarks of §§2–4, and the claims in §6. Nothing changes the statement of a theorem. I re-derived the
two arguments marked ‡ (Corollary 2.7(b),(c)), and they are correct. I confirmed Proposition D numerically and
independently, to 3.3·10⁻⁵ relative in 15 cases, including n = 3, …, 6 and mixed harmonics.

**Required fixes.** There are ten (F1–F10, several in more than one part):

* **One numerical error affects a quoted constant (F8).** The ten polytope values of §5.4 are too high by
  1.4·10⁻³ to 8.2·10⁻³. These include the cube, the octahedron, the cuboctahedron, the prism and the six random
  polytopes. The constant of §5.4 is therefore c₃ ≈ 0.69, not 0.67: the octahedron's deficit ratio is 0.691 and its
  exponent is 0.635, not 0.670 and 0.613. The cause is that the script takes the support function of IK as a maximum
  over grid points. For polytopes IK has ridges, so this maximum errs at first order in the grid spacing, not at second
  order as the script assumes. The paper's ball and ellipsoid controls are smooth and cannot detect this. I recomputed
  all ten polytopes, with exact section areas and with the ridges and corners of IK sampled explicitly; the values are
  stable to 7·10⁻⁵. The same hull method puts the five other bodies in ℝ³ (the ℓ_p balls and the cylinder) 8.6·10⁻⁵
  to 6.6·10⁻⁴ below the quoted values, which changes their fourth decimal. My cylinder value agrees with the paper's
  revolution code to 5·10⁻⁶. Conjecture S still holds in every case. The smallest polytope margin is 0.098, for the
  cuboctahedron, and the smallest margin of the 15 bodies is 0.0191, for ℓ_{1.5}.
* **Credit and attribution.**
  * F1: in the cited journal version of AK15 the theorem used is Theorem 3.5, not Theorem 1.
  * F5: MM12 Theorem 3 rests on their inequality (2), not on the inequality the paper uses.
  * F10: Spektor's 2026 preprint (arXiv:2607.09412) is not cited. It computes the spectrum of the linearized
    intersection body operator at the ball, (n−1)λ_k with (n−1)λ₄ = 3/(n+1), and the contraction rate 3/(n+1) per
    application of I. That is exactly the rate observed in §5.2. The hostile audit's search table lists this preprint
    as relevant, and [Gar26] cites it. Proposition D (the volume product) is not in it, so its novelty stands.
* **Small statements.**
  * F2: the KYZ11 entry needs the issue number and the arXiv number.
  * F3: line 80 says literally that an ellipsoid's neighbourhood "contains no other solution", but it contains all
    other ellipsoids.
  * F4: a typo.
  * F6: in Lemma 3.8 the functions 𝓕_k depend on R and Z.
  * F7: five quoted bounds are rounded the wrong way, or hold only after a transient.
* **Least-squares follow-up (F9).** I reproduced the unkept follow-up computation of §5.3. Every number of the
  original follow-up output matches. The claims can stay, and the "not kept, not rerun" disclosure can be replaced by
  a reference to the script, if the coordinator copies it into `code/`.

**Formalities and reruns.** The formal requirements are met: author line, `pdfauthor`, acknowledgment, no names or
e-mail addresses, and a clean 14-page rebuild. All 14 scripts rerun to byte-identical outputs.

## 1. Mathematics

I checked every statement and proof in §§1–4 and §6 line by line. The non-routine checks are listed here.

**§1.** The quoted Problem 5 matches ANRY21 §1. The cone formulation matches ANRY21 §2 and ANRY23 §5:
vol(cone) = (1/n) h_K(θ) A_K(θ). The equivalence (1.2) and the GL(n)-invariance with constant C|det T| are correct.
Line 80 is false as worded (F3): every ellipsoid is a solution, and the Banach–Mazur distance does not separate
ellipsoids. The excluded classes and their credits (line 84) are correct (§4).

**Lemma 2.2.** The map φ_t(y) = y − t⟨y,w⟩u sends u^⊥ onto (u+tw)^⊥: ⟨φ_t(y), u+tw⟩ = t⟨y,w⟩ − t⟨y,w⟩ = 0. Its
Gram determinant is 1 + t²|w|², and the radial function of the preimage is ρ(φ_t ξ). The one-sided derivative of
ρ^{n−1} = ‖·‖^{1−n} is −(n−1)ρⁿ‖·‖′(ξ; −au). Also −‖·‖′(ξ; −au) = a m⁻ (a ≥ 0) or a m⁺ (a < 0), which is
a m̄ − |a|ω/2. Domination holds since |φ_t ξ| ≥ 1. So (2.2) and the concave-kink statement are correct. I also
checked (2.2) independently on the cube: the closed form of Remark 2.4, (4 − |ε|)√(2 + ε²) with ε = √2 tan t,
agrees with exact polygon areas to 10⁻¹³.

**Theorem 2.3 / A.** From A = C/h and Schneider Thm 1.7.2, A′(u;w) = −(A/h) h_F(w). With (2.2) this gives
h_F(w) = (h/A)(½h_Z(w) − ⟨b,w⟩). The extension to λu + w is correct. The strict convexity of Z_u follows from the
generating measure ρⁿω_uσ_u, which is absolutely continuous; then h_Z is differentiable off 0, and every proper face
is a point (Schneider Cor. 1.7.3). Typo at line 198 (F4).

**Corollaries 2.6, 2.7.** In Corollary 2.6, a face of K inside the strictly convex F(K,u) is F(K,u) or a point.
Corollary 2.7(b) ‡: for almost every unit w ∈ H, F(B,w) = {b}. Take s with ⟨w + sν, p⟩ = h_B(w) > 0. The maximum
of ⟨w + sν, ·⟩ over B ∪ {±p} is attained exactly at b and p, so [p,b] is a 1-dimensional face. Correct.
Corollary 2.7(c) ‡: the projection onto H is a bijection v^⊥ → H, since ν ∉ v^⊥. For u ∈ v^⊥ over w,
F(B,u) = F(B,w), because B ⊂ H. Then F(K,u) = b + [−v,v], since ⟨u,v⟩ = 0. Correct. In (d), the
ℓ_{3/2}-ball in ℝ³ is indeed not a zonoid: B_q^m is a zonoid for m ≥ 3 only if q ≥ 2. A citation would help (S3).

**Remark 2.8 (Brunn).** ½(K_t + K_{−t}) ⊂ K₀ together with Brunn–Minkowski gives vol(K_t) ≤ A_K(u). For the
cylinder, K_t = B + (t/⟨v,u₀⟩)v for |t| ≤ h_K(u₀), so equality holds. When F(K,u) is a point, vol(K_t) → 0, so the
inequality is strict. The logic is correct. The attribution to MM12 Theorem 3 is not (F5, §4).

**Corollaries 2.9, 2.10, Remark 2.11.** In Corollary 2.10: there are countably many facets; ω_{e_n} is constant on
the equator; the normal cone lies in span(ξ, e_n) and contains ξ. For n = 3 the normalized normals are
(e₁ + e₃ tan ν)/R, so ω = 2 tan ν₀/R. Then h_Z = R³ · (2 tan ν₀/R) · 4 = 8R² tan ν₀, and the radius is
(Z/(πR²)) · ½ · 8R² tan ν₀ = (4/π) Z tan ν₀. Correct.

**§3.1.** I re-derived each step:
* (3.1): the parametrization w cos t + η sin t, the factor s|cos t| and c_n = 2|S^{n−3}|/(n−1).
* The limit n ↓ 2 and the Volterra structure.
* Lemma 3.3: I_j′ = 2s(j−1)I_{j−1}, s^{n−3}𝒜_n[g] = c_n I_k, and d/ds(s/H) = Y_y/(h² cos α) with
  Y_y = h cos α − h′ sin α.
* Proposition 3.4: s = 0 gives C = Z vol_{n−1}(B^{n−1}) R^{n−1}, and s = 1 gives R vol_{n−1}(K ∩ e₁^⊥).
  For n = 3 the area is πRZ.

**Theorem B.** h_K = R cos ν on |ν| ≤ ν₀ gives the band {|x′| = 1/R, |x_n| ≤ tan ν₀/R} ⊂ ∂K°. Hence the
equatorial modulus of convexity of K°, and so that of the dilate IK, vanishes for small ε. AK15 (published
Theorem 3.5) states, for every symmetric convex body of revolution with n ≥ 4 and without smoothness assumptions,
δᵉ_IK(ε) = c_K ε² + O(ε³) with c_K > 0. AK15 Definition 2.2 is the same modulus (axial chords, invariant under axial
and transversal dilations). So the proof is correct; only the locator needs fixing (F1).

**§3.2 (ℝ⁴).** Lemma 3.5: 𝒜₄[g](s) = (4π/3)G(s)/s and C = (4π/3)ZR³. A ridge would force G to be constant, hence
g = 0. Lemma 3.6 is standard and correct. For Theorem C(a), I recomputed H′(1⁻) = ZR³(G(1) − G′(1))/G(1)² with
G(1) = ZR² and G′(1) = Z³, which gives R − Z²/R. This yields the β² coefficient and the radius Z²/R. For (b), I
checked ρ² = R² + (1 − R²/Z²)y², g = R³(1 + (3/2)(1 − R²/Z²)z²) + o(z²), G/s and H, giving the radius R²/Z.

**Lemmas 3.7, 3.8 and Theorem C(c),(d).** I checked the coefficients in (i)_k and (ii)_k: 3ZR^{2k+2}/(2k+1),
R³r_p^{2k}, ZR²r_e^{2k} and −3RZ^{2k}/(2k). The exact checks in `code/r4_jets.txt` (pivots ZR²r_e^{2k} and
R³r_p^{2k}) and `code/jet_recursion_check.txt` agree. The 𝓕_k depend on R and Z through P_k, Q_k, r_e and r_p (F6).
The proof of (c) uses exactly this, and (d) follows.

**Theorem C(e).** 2H g^{1/3} = c and HG = ZR³s give G′ = κG³/s³ and G^{−2} = κs^{−2} + c₂. Then
g = κ(κ + c₂s²)^{−3/2}, and ρ^{−2} = κ^{1/3} sin²ψ + κ^{−2/3}(κ + c₂) cos²ψ, which is an ellipse with semi-axes R
and Z. As a consistency check, c = 2ZR, so κ = R^{−6}. Correct.

**Remark 3.9** is labelled as a formal count, which is appropriate.

**§4, Proposition D.** I re-derived the expansion of ⟨ρⁿ⟩⟨h^{−n}⟩ with h = 1 + εφ + ½ε²|∇φ|² + O(ε³). This
gives n²(⟨φ²⟩ − ⟨φ⟩²) − (n/2)⟨|∇φ|²⟩ = −Σ q_k‖φ_k‖². The other steps are also correct:
* IK_ε is a dilate of 1 + ε(n−1)𝓡φ + O(ε²), and since the first variation at the ball vanishes, the O(ε²) part
  enters only at order ε³.
* The closed form of λ_k = P_k^{(n)}(0) and the ratio (k+1)/(n+k−1) < 1, so (n−1)|λ_k| ≤ 3/(n+1) for even
  k ≥ 4, with equality at k = 4.
* For n = 2, (n−1)|λ_k| = 1.
* The two consequences of Conjecture S, with the restriction to convex bodies correctly stated.

My independent numerical check is in §2.3. The bound on the multipliers is also in Spektor (F10).

**Remark 4.1** is correct; for the literature see §4.

**§6.** "Its linearized version holds" (line 470) is stated without proof. I re-derived it. The first-order part of
(R4) at the ball, for ρ = 1 + εf(cos ψ), a = f(s) and b = f(√(1−s²)), is sb′ = c − 3a − b. Applying it at
√(1−s²) gives ((1−s²)/s)a′ = 3b + a − c. The power series then give b_k = −3a_k/(2k+1) and
a_{k+1} = ((2k+1)² − 9)a_k/(2(k+1)(2k+1)), which vanishes at k = 1. So f = c₀ + c₁t², as claimed. The hostile audit
checked the same recursion. The open problems agree with the record: Lemma F, n = 3, odd n and n ≥ 6, regularity,
and the general problem.

## 2. Numerics

### 2.1 Reruns

I copied `code/` to `/tmp/bp5-audit1-run` and reran all 14 scripts there, single-threaded
(`OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`); `rev_tools.py` is a module. Every stored output is **byte-identical** to
the rerun: 20 files, counting the printed outputs `test_rev.txt`, `rev_iterate_3_4.txt`, `lyapunov_test.txt`,
`r1_check.txt`, `r3_reduction_check.txt`, `r4_jets.txt`, `r6_check.txt` and `writer_checks.txt`. This includes the
writer's `lyapunov_test.json`. All stderr was empty. Run times: `r4_jets.py` 674 s and `rev_iterate.py` 612 s; §7's
"about 11" and "about 10 minutes" are correct. The others took `newton_rev.py` 138 s, `santalo_3d.py` 47 s,
`santalo_random.py` 36 s, and under 10 s each for the rest. No bytecode was written into `code/`.

### 2.2 Every quoted number of §5

`code_audit1/verify_numbers.py` recomputes each summary number from the stored JSON and TXT files. For §5.6 I read
the text outputs directly. Results:

| § | quoted | recomputed | status |
|---|---|---|---|
| 5.1 | ellipsoid residual "at most 1.0×10⁻⁷" | 1.0136×10⁻⁷ (semi-axes (2,½), n = 5) | **F7(a)** |
| 5.1 | cylinder 3×10⁻⁹; 4/π to 3.3×10⁻⁶; T(ellipse) 7.7×10⁻⁸ | 2.956×10⁻⁹; 3.272×10⁻⁶; 7.711×10⁻⁸ | ✓ |
| 5.2 | 30 runs to the ball | max distance 2.9×10⁻⁶ (n = 3), 4.4×10⁻¹⁰ (n = 4) | ✓ |
| 5.2 | residual "at most 4.0×10⁻⁶ (n = 3), 7.0×10⁻¹⁰ (n = 4)" | 4.0045×10⁻⁶, 7.0457×10⁻¹⁰ | **F7(b)** |
| 5.2 | convexity test: all at steps 5 and 40; fails at step 0 for 7 bodies per dimension, incl. the second bump | as stated | ✓ |
| 5.2 | "every five steps … 0.23–0.24" (cylinder, ℝ³) | 0.229, **0.200**, 0.243, 0.233, 0.239, 0.237, 0.238, 0.237 | **F7(c)** |
| 5.2 | about 0.078 (cylinder, ℝ⁴) | 0.070, 0.071, 0.079, 0.078, 0.078, 0.073, then at storage precision | ✓ |
| 5.3 | 28/30 with residual ≤ 4.4×10⁻¹⁶; 6.7×10⁻³, 8.1×10⁻³; amplitudes; 8 coefficients | 4.441×10⁻¹⁶; 6.666×10⁻³, 8.085×10⁻³; as stated | ✓ |
| 5.4 | 56 bodies × 4 dimensions; 16 × 2; 256 cases, 252 distinct | 224 + 32; 4 duplicates with identical values | ✓ |
| 5.4 | smallest margin 3.8×10⁻⁷ (band ε = 2·10⁻⁴, w = 0.08, ℝ³), deficit 4.5×10⁻⁷ | 3.816×10⁻⁷, 4.512×10⁻⁷ | ✓ |
| 5.4 | ellipsoids "≤ 5.2×10⁻⁹" | 5.221×10⁻⁹ | **F7(d)** |
| 5.4 | 3D: cube, octahedron, cuboctahedron, prism, random polytopes | match `santalo_3d.json`, but biased upward by 1.4–8.2×10⁻³ (§2.3) | **F8** |
| 5.4 | 3D: ℓ_{1.2}, ℓ_{1.5}, ℓ₃, ℓ₆, cylinder; agreement with the revolution code 1.4×10⁻⁴; all margins > 0.019; controls 2.1×10⁻⁴; 271/266 | match `santalo_3d.json`; 1.32×10⁻⁴; 0.0193; 2.120×10⁻⁴; 271/266; but the five values are biased upward by 8.6×10⁻⁵ to 6.6×10⁻⁴ (§2.3) | **F8** (values only) |
| 5.4 | max deficit ratio 0.670 (octahedron); exponent ≤ 0.613 | 0.6702, 0.6126 from the stored data; corrected 0.691, 0.635 | **F8** |
| 5.4 | revolution ratios 0.601, 0.392, 0.282, 0.216; 9/(n+1)² | 0.6009, 0.3918, 0.2820, 0.2163; 0.5625, 0.36, 0.25, 0.1837 | ✓ |
| 5.5 | band: 1+1.92×10⁻⁴; IK 1+3.04×10⁻⁴ (n = 3), 1+4.1×10⁻⁴ (n = 4) | 1.923, 3.043, 4.105 (×10⁻⁴) | ✓ |
| 5.6 | Lemma 2.2 vs finite differences "to within 10⁻⁴" | up to 1.91×10⁻⁴ (kink sums of random polytope 0; 1.5×10⁻⁵ relative) | **F7(e)** |
| 5.6 | double cone, ℓ₃-disc, apex ±(0.3,0.1,1): about 2×10⁻⁵ relative | 1.0–1.6×10⁻⁵; kink sum to 2×10⁻¹⁶ | ✓ |
| 5.6 | (R4) vs quadrature; E_{1.3,0.7} to 10⁻⁹; H′(1⁻) differs from R − Z²/R | 7 digits; 1.000000000; 0.99698 vs 0.95077 | ✓ |
| 5.6 | jets: k ≤ 3 symbolic; orders 12 and 10 with random rationals; order 22 exact, three (R,Z), control 1.1ZR³ | as stated | ✓ |
| 5.6 | multipliers for n ≤ 10, k ≤ 40; −2.3333, −1.3124; −4.1532, −1.6225 | as stated (values at ε = 0.01) | ✓ |

The BM-distance argument of §5.5 is correct. The admissible S form a convex set invariant under the symmetry group,
so the group average is admissible and has the form diag(a, …, a, b).

### 2.3 The values of §5.4 in ℝ³ for bodies not of revolution (F8)

`code/santalo_3d.py` computes h_IK(u) as max_j A(θ_j)⟨θ_j, u⟩ over 40000 Fibonacci points. Its docstring says
this underestimates h_IK "by O(grid spacing^2)". That holds where IK is smooth. For a polytope K, however, A_K is not
smooth across the great circles v^⊥ (v a vertex), where the combinatorial type of the section changes. IK then has
ridges over these circles and corners at their intersections. For instance, for the octahedron A has conical maxima
at ±e_i. For all u in the normal cones of these ridges and corners, a set of positive measure, the grid maximum
misses h_IK at first order in the grid spacing. vol((IK)°) is therefore overestimated by about C·N^{−1/2}.

The controls in the script (ball, ellipsoid) are smooth, so they do not see this.

I did two computations:

* `polytope3d_check.py`: exact polygon section areas (checked against ½∮ρ² to 1.6·10⁻⁷ on 2000 random planes),
  then IK ≈ the convex hull of A(θ_j)θ_j and (IK)° ≈ its polar polytope, with exact volumes. With Fibonacci points
  only, the products drift like N^{−1/2}: octahedron 0.73564, 0.73246, 0.73076 for N = 5·10⁴, 2·10⁵, 8·10⁵. The ball
  control converges like 1/N, to 1.0000002. Adding dense samples of the singular circles stabilizes the values:
  0.72908, 0.72904, 0.72901.
* `polytope3d_all.py`: all ten polytopes of `santalo_3d.py`, with the random ones regenerated from the same seed,
  using Fibonacci points, dense circle samples and the circle intersection points (corners), at N = 2·10⁵ and
  8·10⁵. Ψ̄(K) is computed exactly.

| body | Ψ̄(K) | Ψ̄(IK) paper | Ψ̄(IK) corrected | margin | deficit ratio | exponent |
|---|---|---|---|---|---|---|
| cube | 0.6079 | 0.8103 | 0.8062 | 0.198 | 0.494 | 0.433 |
| octahedron | 0.6079 | 0.7372 | **0.7290** | 0.121 | **0.691** | **0.635** |
| cuboctahedron | 0.7599 | 0.8627 | 0.8575 | 0.098 | 0.593 | 0.560 |
| hexagonal prism | 0.6839 | 0.8702 | 0.8689 | 0.185 | 0.415 | 0.370 |
| random polytope 0 | 0.7035 | 0.8704 | 0.8681 | 0.165 | 0.445 | 0.402 |
| random polytope 1 | 0.6546 | 0.7876 | 0.7831 | 0.129 | 0.628 | 0.577 |
| random polytope 2 | 0.6663 | 0.8183 | 0.8150 | 0.149 | 0.554 | 0.504 |
| random polytope 3 | 0.6784 | 0.8553 | 0.8517 | 0.173 | 0.461 | 0.414 |
| random polytope 4 | 0.6448 | 0.8019 | 0.7948 | 0.150 | 0.578 | 0.523 |
| random polytope 5 | 0.6877 | 0.8559 | 0.8516 | 0.164 | 0.475 | 0.429 |

The values at N = 2·10⁵ and 8·10⁵ agree to 7·10⁻⁵ (largest difference 6.2·10⁻⁵, random polytope 5). The paper's
errors fit the first-order mechanism. For the cube, C ≈ 0.81 from my plain-grid runs predicts
0.8062 + 0.81/√40000 = 0.8102, against the stored 0.8103. For the octahedron, C ≈ 1.52 predicts 0.7366, against the
stored 0.7372.

Consequences:
* All ten margins stay positive (0.098 to 0.198), so the conclusion "Conjecture S holds in all computed cases" is
  unaffected.
* The quoted values, the random-polytope margin range (0.129 to 0.173, i.e. "0.13 to 0.17" rather than "0.13 to
  0.18") and the constant change: the largest deficit ratio in ℝ³ is 0.691 (octahedron), not 0.670, and the largest
  exponent is 0.635, not 0.613.
* The ratio 0.67 was itself the hostile audit's correction of 0.62 (line 156). It rested on the same biased data.
* `code/deficit_ratio_check.txt` and `code/writer_checks.txt` repeat the biased values (0.670, 0.613, cube 0.8103, …).
  F8 therefore includes the matching §7 change.

**The other five bodies** (`smooth3d_check.py`). The same grid maximum gives a smaller upward bias for the ℓ_p balls
and the cylinder. I recomputed them with the hull method. The radial functions are in closed form, and the section
areas use the periodic trapezoid rule with 1024 points per great circle. The Fibonacci grids have N = 2.5·10⁴, 10⁵
and 4·10⁵ directions, and the values are extrapolated in 1/N from the last two. Ψ̄(K) uses 10⁶ directions and agrees with the stored
values to 2·10⁻⁵.

| body | Ψ̄(K) | Ψ̄(IK) paper | Ψ̄(IK) at N = 10⁵, 4·10⁵ | extrapolated | margin | deficit ratio | exponent |
|---|---|---|---|---|---|---|---|
| ℓ_{1.2} | 0.8230 | 0.8915 | 0.891072, 0.890889 | **0.8908** | 0.068 | 0.617 | 0.594 |
| ℓ_{1.5} | 0.9554 | 0.9747 | 0.974556, 0.974566 | 0.9746 | 0.0191 | 0.570 | 0.565 |
| ℓ₃ | 0.9554 | 0.9775 | 0.977402, 0.977419 | 0.9774 | 0.022 | 0.506 | 0.501 |
| ℓ₆ | 0.8230 | 0.9137 | 0.913599, 0.913605 | 0.9136 | 0.091 | 0.488 | 0.464 |
| cylinder | 0.7500 | 0.8964 | 0.896255, 0.896250 | 0.8962 | 0.146 | 0.415 | 0.381 |

* The stored values are too high by 6.6·10⁻⁴ (ℓ_{1.2}), 1.1·10⁻⁴ (ℓ_{1.5}), 8.6·10⁻⁵ (ℓ₃), 1.2·10⁻⁴ (ℓ₆) and
  1.3·10⁻⁴ (cylinder). Four of these are within the paper's control accuracy of 2.1·10⁻⁴. Still, each quoted
  four-decimal value is off in its last digit, and ℓ_{1.2} by 7 units.
* My cylinder value, 0.896249, agrees to 5·10⁻⁶ with the paper's revolution code, which gives 0.896244
  (`lyapunov_test.json`). This is an independent validation of the hull method on a body with edges. The hull method
  also reproduces the ball: 0.9999967 at N = 8·10⁵, and 1.0000002 extrapolated (`polytope3d_check.txt`).
* For ℓ_{1.2} the values decrease more slowly than 1/N: the successive differences are 5.5·10⁻⁴ and 1.8·10⁻⁴.
  Extrapolating with the observed ratio gives 0.89080 instead of 0.89083, so the fourth decimal is secure.
* The largest deficit ratio among these five bodies is 0.617 and the largest exponent 0.594. Both are below the
  octahedron's, so c₃ ≈ 0.69 and the exponent bound 0.635 stand. The smallest margin of all 15 bodies is ℓ_{1.5}'s,
  0.0191, so "all margins exceed 0.019" remains true.

### 2.4 Independent checks of Proposition D and of a sample of Conjecture S

* **Proposition D** (`propD_check.py`). This is an independent implementation. Sphere averages use Gauss–Jacobi
  quadrature, the support function uses Brent maximization per direction, and the sections use exact quadrature
  through the zonal formula. The second-order coefficients come from Richardson extrapolation. I took 15 cases:
  n = 3, 4, 5, 6 with φ = P₄, P₆, P₈, and three mixtures (P₂ + P₄ + ½P₆ for n = 3, 4, and
  0.3P₀ − 0.7P₂ + 0.4P₄ + 0.2P₈ for n = 5). The computed coefficients of Ψ(K_ε)/Ψ_B and Ψ(IK_ε)/Ψ_B agree with
  −Σq_k‖φ_k‖² and −Σq_k(n−1)²λ_k²‖φ_k‖², with worst relative error 3.3·10⁻⁵, and with the paper's −21/9, −21/16,
  −54/13 and −1.6226. The closed form of λ_k agrees with P_k^{(n)}(0) to 6·10⁻¹⁷. Also
  max (n−1)|λ_k|/(3/(n+1)) = 1 over n ≤ 10, even 4 ≤ k ≤ 40, attained at k = 4. Proposition D is confirmed.
* **Conjecture S sample** (`conjS_sample_check.py`). This is an independent revolution code with closed-form
  radial functions, a global grid plus Brent support functions and exact Abel-type sections, run at two resolutions.
  I took the two thin bands, ℓ₃, ℓ₈ and a zonal bump in ℝ³ and ℝ⁴ (10 bodies). All Ψ̄(K), Ψ̄(IK) and margins agree
  with `lyapunov_test.json`, typically to 10⁻⁹ and for ℓ₈ to 3·10⁻⁶. The two smallest margins are reproduced:
  3.8157·10⁻⁷ (ℝ³) and 7.2552·10⁻⁷ (ℝ⁴).

### 2.5 The least-squares follow-up of §5.3 (F9)

**Which claims depend on it.** The sentence "In the original computation, whose follow-up script was not kept …"
(line 451) depends on it. It claims three things: (i) the n = 3 run reaches the ball after a restart; (ii) the n = 4
run stalls on the boundary of the convexity constraint; (iii) T takes the convex body of the n = 4 endpoint to the
ball. Nothing else depends on it. "No solution other than the ball was found" rests on (i)–(iii).

**Reproduction** (`ls_followup_check.py`). The script imports `code/newton_rev.py` and `code/rev_tools.py`
unchanged and starts from the stored endpoints in `code/newton_rev.json`.

* *n = 3, trial 7.* A restart of the same problem reaches the ball (residual 2.2·10⁻¹⁶, 57 evaluations; the original
  output has 64). Its stored endpoint is not convex between the 400 penalty points: min(h″+h) = −2.8·10⁻⁴ on 20001
  points, against −1.1·10⁻⁷ on the penalty grid. This is harmless, because the restart leaves that point.
* *n = 4, trial 5.* The endpoint has min(h″+h) = 4.2·10⁻⁸, i.e. it lies on the convexity boundary.
  * Restarts with 600 and 3000 evaluations stall at 7.5·10⁻³ and 5.94·10⁻³ (ell_dist 1.17·10⁻²).
  * The body defined by the endpoint has residual 8.0838587·10⁻³ and discrete-convexity gap 4.6454·10⁻⁷.
  * T reduces its residual to 3.696·10⁻⁵ after 10 steps.
  * The search with J = 16 stalls at 7.5446·10⁻³ (ell_dist 1.0932·10⁻², min(h″+h) = 6.47·10⁻⁸, 2500 evaluations).

Every one of these n = 4 numbers is identical to `targets/busemann-petty-5-8/code_A/newton_rev_restart.txt`.

**Decision.** Neither weaken nor remove; the claims are confirmed. The disclosure can be replaced by a reference to
a stored script (F9). This requires copying `code_audit1/ls_followup_check.py` (it finds `newton_rev.py` in its own
directory if present) and its output into `code/`. If the coordinator prefers not to add audit code, the current
lines 451 and 483 are accurate and can stay.

## 3. Claims versus the verified record

| record (`targets/busemann-petty-5-8/AUDIT.md`) | paper | status |
|---|---|---|
| faces: points or (n−1)-dim strictly convex facets, translates of a zonoid; none of dim 1..n−2 | Thm A(i),(ii), Thm 2.3, Cor 2.6 | ✓ |
| polytopes (Campi, Zhang), double cones (MM12 Thm 8), cylinders (Brunn) credited | lines 84, 152; Cor 2.7; Rem 2.8 | ✓ (MM12 Thm 3 locator: F5) |
| C¹ ⇒ strictly convex | Thm A(iii), Cor 2.9 | ✓ |
| Thm A NEW | line 154 | ✓ |
| bodies of revolution strictly convex for n ≥ 4 (Thm A + AK15) | Thm B, credited at line 152 as "known in substance" for the key step | ✓ (locator: F1) |
| ℝ⁴: endpoint radii, infinite-order contact, analytic ⇒ ellipsoid, Radon meridian ⇒ ellipsoid NEW | Thm C(a)–(e), line 154 | ✓ |
| formal second-order Santaló increase (new) | Prop D labelled [formal], "new as far as we can tell" | ✓; the multiplier bound in it is also in Spektor 2026 (F10) |
| Conjecture S numerical only | "[numerical]", 266 pairs | ✓ (3D values: F8) |
| N112 PARTIAL (modest) | title, abstract, §6 "remains open in every dimension n ≥ 3" | ✓ |
| N113 no progress | line 152 and Rem 4.1: "we claim no progress" | ✓ |
| open: Lemma F, odd n and n ≥ 6, the general problem | §6 | ✓ |

The abstract matches the theorems. One small point: "Consequently … or with a meridian that is a Radon curve" (S1).
Theorem C(e) has its own proof and does not follow from (c). The labels are used consistently: [formal] for
Proposition D, [numerical] for §5 and the Conjecture S evidence, and ‡ for the two new arguments. The account of the
two verification passes (line 156) agrees with the record files. The exception is "c₃ ≈ 0.67" (F8).

## 4. Literature and attribution

Every bibliography entry is cited, and every cited statement was checked against the source.

- **ANRY21** (arXiv:2101.08384, local source `data/src/P130`). The quoted Problem 5 (§1), the cone formulation (§2),
  GL(n)-invariance (§1), Theorem 1 (BM neighbourhood of the ball) and the planar Radon-curve examples (§1) are all as
  cited. Adv. Math. 390 (2021) 107920 is correct.
- **ANRY23** (local `data/pdf/P137_kent.txt`). §5 recalls the original formulation and gives the simplified
  argument; "simplified version" is fair. The bibliographic data is correct.
- **MSY25** (arXiv:2408.08171 v4). Theorem 1.1 (star bodies, n ≥ 3, I²K = cK iff centred ellipsoid) and
  Corollary 1.2 are as cited. The quotation in §1.1 is verbatim from §9.2, including the inner reference to Lut93
  Open Problem 12.6. Invent. Math. 241 (2025), no. 2, 509–558 is correct. "this is the step used in [MSY25, Cor. 1.2]"
  (Remark 4.1(c)) is fair: it is the same homogeneity step followed by Theorem 1.1.
- **AK15**. I read the arXiv source and the published PDF. The theorem used is **Theorem 3.5** in the cited
  Canad. J. Math. version and Theorem 1 only on arXiv (F1). It is stated for all symmetric convex bodies of
  revolution, n ≥ 4, with c_K bounded above and below by absolute constants. Remark 3.6 there says the statement
  fails for n = 3 (double cone), as the paper says in §6. The entry is correct apart from "no. 1" and the arXiv
  number: 67 (2015), no. 1, 3–27, DOI 10.4153/CJM-2013-039-4.
- **MM12** (full text). Theorem 8 (double cones vs the Busemann isoperimetrix, derived "from (3)") is as cited. The
  Busemann isoperimetrix is a dilate of (IK)°. Inequality (3), λ(K) ≤ λ_{d−1}(K ∩ u^⊥)λ₁(K|l_u) ≤ dλ(K), contains
  the paper's vol(K) ≤ 2h_K(u)A_K(u) as its left half, so line 230's "[inequality (3)]" is correct. But **Theorem 3**
  (cylinders vs the Holmes–Thompson isoperimetrix) is derived "From (2)", i.e. from λ(K) ≤ λ_{d−1}(K|u^⊥)λ₁(K,u),
  projection times chord. "Use the same inequality … [Theorem 3]" is therefore inaccurate (F5). Colloq. Math. 127
  (2012) 133–142 is correct.
- **Cam99** (ℝ³ polytopes are not intersection bodies of star bodies) and **Zha99** (n > 3) are correct, including
  the bibliographic data.
- **KYZ11**. arXiv:1006.1546 is Kim–Yaskin–Zvavitch, *The geometry of p-convex intersection bodies*, Adv. Math.
  226 (2011), no. 6, 5320–5337, DOI 10.1016/j.aim.2011.01.011 (checked against the arXiv record and the DOI
  metadata). The question "Does IK have to be closer to the ball than K?" is in its introduction. Theorem 5 (arXiv
  numbering) is: for p ∈ (0,1) and 1 < c < 2^{1/p−1}, for all large n there is a p-convex K ⊂ ℝⁿ with
  cⁿ d_BM(K,B) < d_BM(IK,B). So the paper's description is accurate. I could not reach the publisher's version to
  confirm that it numbers the theorem the same way. Adding the arXiv number fixes the reference (F2). The attribution
  of arXiv:1006.1546 to Koldobsky–Yaskin–Zymonopoulou in `targets/intersection-twisted/audit_hostile.md` is wrong
  (outside this paper).
- **FNRZ11, Bus49, Bir35, Day47, BP56, Lut93, Pet85, Caf90a, Caf90b, Sch14** (Thm 1.7.2: h′(u;·) = h_{F(K,u)};
  Cor. 1.7.3: differentiability iff the face is a point). All are used as stated, with correct data.
- **MdP14**. Theorem 1.1 is Petty's theorem without regularity assumptions: a body whose curvature function is a
  multiple of h^{−n−1} is an ellipsoid. It uses Caffarelli's regularity theory [Caf90a]. Remark 4.1(a),(b) cite it
  correctly. Kodai Math. J. 37 (2014) 586–594 is correct.
- **Gar26** (Version 3.0, September 14, 2026, full text). Problem 8.7 is consistent with Remark 4.1(c). The same
  section cites Spektor [256] for quantitative stability of the MSY theorem.
- **Missing: Spektor 2026** (arXiv:2607.09412, v1 July 2026, single author), *Quantitative stability of the
  intersection body operator near the ball, and the dynamical origin of the two-dimensional degeneracy*:
  * Theorem 1.2: the linearization of I at the ball multiplies degree-d harmonics by (n−1)μ_d, where μ_d is the
    paper's λ_d; (n−1)μ₄ = 3/(n+1); the multipliers of I² are strictly decreasing for d ≥ 4; the gap is
    1 − 9/(n+1)².
  * Corollary 1.5: near the ball the non-ellipsoidal part contracts by at most 3/(n+1) + o(1) per application of I.

  The paper's multiplier bound (Prop. D), the decay rate 3/(n+1) in §5.2 (T = polar ∘ I, and the polar map acts as
  −1 on radial perturbations at first order) and the number 9/(n+1)² in §5.4 all coincide with this. The full text
  contains nothing on the volume product, polar bodies or Santaló, so Proposition D and Conjecture S remain new as
  far as I can tell. The hostile audit lists this preprint in its search table; the paper does not cite it (F10).
- **Line 154**, "The literature search of the hostile audit described below covered …". The list agrees with the
  hostile audit's search table, which also has Spektor 2026 (add it under F10).

## 5. Build and formalities

- I built a copy in a fresh `/tmp` directory with four LaTeX passes. There were no warnings, overfull or
  underfull boxes, undefined references or "??". The result has 14 pages. Its extracted text is identical to that of
  the working-tree `main.pdf`.
- The author line and `pdfauthor` are exactly "Curated by Paata Ivanisvili". `pdfcreator` and `pdfproducer` are
  empty, and `\pdfsuppressptexinfo` is set.
- The acknowledgment is exactly: "This work was done with Grok Bot and Cursor agents."
- `main.tex` contains no other company, product or tool names, no e-mail addresses, no affiliations and no
  addresses.
- `\newinpaper` (‡), `\formal` and `\numerical` are defined and used consistently.
- After applying all fixes below, the copy still builds cleanly (`code_audit1/check_fixes.txt`).

## Required fixes

Each old text below occurs exactly once in `main.tex`. `code_audit1/check_fixes.py` checks this, applies all fixes
to a copy in `/tmp/bp5-audit1-fixbuild`, and rebuilds it (output in `code_audit1/check_fixes.txt`). The line numbers
refer to the audited `main.tex`.

### F1. Lines 86, 152, 324 and 504: AK15 locator

The bibliography cites the Canad. J. Math. version. There the theorem used is Theorem 3.5. "Theorem 1" is its
number only in arXiv:1304.3359.

**Old (line 86)**
```latex
\emph{Bodies of revolution.} Alfonseca and Kim \cite[Theorem~1]{AK15} proved
```
**New**
```latex
\emph{Bodies of revolution.} Alfonseca and Kim \cite[Theorem~3.5]{AK15} proved
```
**Old (line 152)**
```latex
it follows from \cite[Theorem~1]{AK15} and \eqref{eq:IK}.
```
**New**
```latex
it follows from \cite[Theorem~3.5]{AK15} and \eqref{eq:IK}.
```
**Old (line 324)**
```latex
This contradicts \cite[Theorem~1]{AK15}, by which,
```
**New**
```latex
This contradicts \cite[Theorem~3.5]{AK15}, by which,
```
**Old (line 504)**
```latex
\emph{On the local convexity of intersection bodies of revolution}, Canad. J. Math. \textbf{67} (2015), 3--27.
```
**New**
```latex
\emph{On the local convexity of intersection bodies of revolution}, Canad. J. Math. \textbf{67} (2015), no.~1, 3--27; arXiv:1304.3359.
```

### F2. Line 528: the KYZ11 entry

The exact entry is below. The locator "Theorem 5" (line 458) is verified in the arXiv numbering; the arXiv number
lets the reader find it.

**Old (line 528)**
```latex
\emph{The geometry of $p$-convex intersection bodies}, Adv. Math. \textbf{226} (2011), 5320--5337.
```
**New**
```latex
\emph{The geometry of $p$-convex intersection bodies}, Adv. Math. \textbf{226} (2011), no.~6, 5320--5337; arXiv:1006.1546.
```

### F3. Line 80: "contains no other solution"

Every ellipsoid solves (BP5), and all ellipsoids are at Banach–Mazur distance 1 from each other. So every
Banach–Mazur neighbourhood of an ellipsoid contains other solutions.

**Old (line 80)**
```latex
By $GL(n)$-invariance every ellipsoid has a Banach--Mazur neighbourhood that contains no other solution.
```
**New**
```latex
Since the Banach--Mazur distance is $GL(n)$-invariant, the same neighbourhood serves for every ellipsoid: it contains no solution other than ellipsoids.
```

### F4. Line 198: typo

**Old (line 198)**
```latex
Moreover $v\mapsto|\langle\xi,w+tv\rangle|$ is differentiable at $t=0$
```
**New**
```latex
Moreover $t\mapsto|\langle\xi,w+tv\rangle|$ is differentiable at $t=0$
```

### F5. Line 230: MM12 Theorem 3 rests on a different inequality

MM12 derive Theorem 3 (cylinders, Holmes–Thompson isoperimetrix) "From (2)": λ(K) ≤ λ_{d−1}(K|u^⊥)λ₁(K,u),
projection times chord. The paper's inequality is the left half of their (3), section times width. The right half of
(3) gives their Theorem 8.

**Old (line 230)**
```latex
Martini and Mustafaev use the same inequality for the Holmes--Thompson isoperimetrix \cite[Theorem~3]{MM12}.
```
**New**
```latex
Martini and Mustafaev derive their result on double cones \cite[Theorem~8]{MM12} from the right-hand half of the inequality \cite[inequality~(3)]{MM12} whose left-hand half is used below, and their result on cylinders and the Holmes--Thompson isoperimetrix \cite[Theorem~3]{MM12} from the analogous inequality for projections and chords \cite[inequality~(2)]{MM12}.
```

### F6. Line 396: the functions 𝓕_k depend on R and Z

P_k, Q_k depend on R, and P′_k, Q′_k on Z. The coefficients involve r_e = −1/(2a₁) and r_p. The proof of
Theorem C(c) uses that the recursion is the same for all bodies with the same R and Z.

**Old (line 396)**
```latex
with functions $\cF_k,\cF'_k$ that do not depend on $K$.
```
**New**
```latex
with functions $\cF_k,\cF'_k$ that depend only on $R$, $Z$ and the indicated coefficients.
```

### F7. Lines 445, 448, 454, 462: five quoted bounds

The stored outputs give the following. The ellipsoid residual is 1.0136·10⁻⁷. The residuals after 40 steps are
4.0045·10⁻⁶ and 7.0457·10⁻¹⁰. The five-step ratios for the cylinder in ℝ³ are 0.229 and 0.200 before step 10 and
0.233–0.243 afterwards. The ellipsoid controls give 5.221·10⁻⁹. The largest Lemma-vs-finite-difference discrepancy
is 1.91·10⁻⁴.

**Old (line 445)**
```latex
is at most $1.0\times10^{-7}$ for $n=2.5,3,4,5$.
```
**New**
```latex
is at most $1.1\times10^{-7}$ for $n=2.5,3,4,5$.
```
**Old (line 448)**
```latex
with residual after $40$ steps at most $4.0\times10^{-6}$ for $n=3$ and $7.0\times10^{-10}$ for $n=4$.
```
**New**
```latex
with residual after $40$ steps at most $4.1\times10^{-6}$ for $n=3$ and $7.1\times10^{-10}$ for $n=4$.
```
**Old (line 448)**
```latex
every five steps it is multiplied by $0.23$--$0.24\approx(3/4)^5$ for the cylinder in $\R^3$,
```
**New**
```latex
from step $10$ on, every five steps it is multiplied by $0.23$--$0.24\approx(3/4)^5$ for the cylinder in $\R^3$,
```
**Old (line 454)**
```latex
$|\bar\Psi(IK)-\bar\Psi(K)|\le5.2\times10^{-9}$
```
**New**
```latex
$|\bar\Psi(IK)-\bar\Psi(K)|\le5.3\times10^{-9}$
```
**Old (line 462)**
```latex
of exact section areas, to within $10^{-4}$,
```
**New**
```latex
of exact section areas, to within $2\times10^{-4}$,
```

### F8. Lines 454, 456, 156 and 491: the values in ℝ³ for bodies not of revolution, and the constant c₃

See §2.3. The ten polytope values are too high by 1.4·10⁻³ to 8.2·10⁻³. As a result c₃ ≈ 0.69, and the
exponent bound is 0.635. The five other values (ℓ_p balls, cylinder) are too high by 8.6·10⁻⁵ to 6.6·10⁻⁴, which
changes their fourth decimal. The first block also corrects "15 bodies … that are not of revolution": one of the 15
is the cylinder. The New texts use my values (`code_audit1/polytope3d_all.txt`, `code_audit1/smooth3d_check.txt`).

The coordinator must choose how to back them in `code/`:

* (a) copy `polytope3d_check.py`, `polytope3d_all.py` and `smooth3d_check.py` with their outputs into `code/`, and
  apply the §7 bullet below. It records that they supersede the values of these 15 bodies in `santalo_3d.*`,
  `deficit_ratio_check.txt` and `writer_checks.txt`. The scripts read `santalo_3d.json` from their own directory
  when it is there. Or:
* (b) correct `santalo_3d.py`: replace the grid maximum by the hull computation for all bodies, add the singular
  circles and corners for the polytopes, and fix its docstring. Then rerun `santalo_3d.py`, `deficit_ratio_check.py`
  and `writer_checks.py`, and quote their outputs. These should agree with the tables in §2.3 to about 10⁻⁴.
  Replace the §7 bullet below by a note that the values were recomputed.

**Old (line 454)**
```latex
For $15$ bodies in $\R^3$ that are not of revolution, computed on spherical Fibonacci grids, $\bar\Psi$ goes from $0.6079$ to $0.8103$ for the cube, from $0.6079$ to $0.7372$ for the octahedron, from $0.7599$ to $0.8627$ for the cuboctahedron, from $0.6839$ to $0.8702$ for a hexagonal prism, from $0.8230$ to $0.8915$ ($\ell_{1.2}$), $0.9554$ to $0.9747$ ($\ell_{1.5}$), $0.9554$ to $0.9775$ ($\ell_3$) and $0.8230$ to $0.9137$ ($\ell_6$), and from $0.7500$ to $0.8964$ for the cylinder (which agrees with the computation for bodies of revolution to $1.4\times10^{-4}$),
```
**New**
```latex
For $15$ bodies in $\R^3$, all of them except the cylinder not of revolution, computed on spherical Fibonacci grids, $\bar\Psi$ goes from $0.6079$ to $0.8062$ for the cube, from $0.6079$ to $0.7290$ for the octahedron, from $0.7599$ to $0.8575$ for the cuboctahedron, from $0.6839$ to $0.8689$ for a hexagonal prism, from $0.8230$ to $0.8908$ ($\ell_{1.2}$), $0.9554$ to $0.9746$ ($\ell_{1.5}$), $0.9554$ to $0.9774$ ($\ell_3$) and $0.8230$ to $0.9136$ ($\ell_6$), and from $0.7500$ to $0.8962$ for the cylinder (which agrees with the computation for bodies of revolution to $10^{-4}$),
```
**Old (line 454)**
```latex
with margins between $0.13$ and $0.18$ for six random polytopes; all margins exceed $0.019$. The ball and an ellipsoid are reproduced to $2.1\times10^{-4}$, with upward bias.
```
**New**
```latex
with margins between $0.13$ and $0.17$ for six random polytopes; all margins exceed $0.019$. In these computations $IK$ is replaced by the convex hull of the points $A_K(\theta)\theta$, which lie on $\partial IK$, and $(IK)^\circ$ by the polar polytope. For the polytopes the section areas are exact, and $\theta$ runs over $8\times10^5$ grid directions together with dense samples of the great circles $v^\perp$, $v$ a vertex, and of their intersection points; the section function is not smooth across these circles, so $IK$ has ridges and corners there. These values change by less than $10^{-4}$ when the grid is reduced to $2\times10^5$ directions. For the other five bodies the section areas are computed by quadrature, and the values are extrapolated in $1/N$ from grids of $N=10^5$ and $4\times10^5$ directions, which give values differing by less than $2\times10^{-4}$. The same computation reproduces the ball to $4\times10^{-6}$. A maximum of $A_K(\theta)\langle\theta,u\rangle$ over $4\times10^4$ grid directions reproduces the ball and an ellipsoid to $2.1\times10^{-4}$, with upward bias, but at the ridges it underestimates $h_{IK}$ at first order in the grid spacing; it gave values higher by up to $8\times10^{-3}$ for the polytopes and up to $7\times10^{-4}$ for the other bodies.
```
**Old (line 456)**
```latex
is $0.670$ in $\R^3$, attained by the octahedron, so $c_3\approx0.67$ on this sample;
```
**New**
```latex
is $0.691$ in $\R^3$, attained by the octahedron, so $c_3\approx0.69$ on this sample;
```
**Old (line 456)**
```latex
a different statistic, is at most $0.613$ in $\R^3$.
```
**New**
```latex
a different statistic, is at most $0.635$ in $\R^3$.
```
**Old (line 156)**
```latex
the constant $c_3\approx0.67$ of \S\ref{sec:numsantalo} (given as $0.62$ in the original write-up)
```
**New**
```latex
the value of the constant $c_3$ of \S\ref{sec:numsantalo} (given as $0.62$ in the original write-up)
```
**Old (line 491; option (a))**
```latex
(original write-up): bodies in $\R^3$ that are not of revolution, \S\ref{sec:numsantalo}.
```
**New**
```latex
(original write-up): bodies in $\R^3$ that are not of revolution, \S\ref{sec:numsantalo}. Its values for the $15$ bodies other than the ball and the ellipsoid, and the corresponding lines of \texttt{deficit\_ratio\_check.txt} and \texttt{writer\_checks.txt}, are superseded by those of the next item.
\item \texttt{polytope3d\_check.py}, \texttt{polytope3d\_all.py}, \texttt{smooth3d\_check.py}, outputs with the same names and extension \texttt{.txt} (paper audit): exact section areas, the first-order error of the grid maximum, and $\bar\Psi(K)$, $\bar\Psi(IK)$ for these $15$ bodies.
```

### F9. Lines 451, 483 and 488: the least-squares follow-up (requires copying a script)

See §2.5. The claims are confirmed. This fix replaces the disclosure by the reproduced numbers. It requires copying
`code_audit1/ls_followup_check.py` and `ls_followup_check.txt` into `code/`. The script then runs unchanged, in a few
minutes. If the coordinator does not want to add audit code, skip F9; the present text is accurate.

**Old (line 451)**
```latex
In the original computation, whose follow-up script was not kept and which we did not rerun, the first of them reaches the ball after a restart, and the second stalls on the boundary of the convexity constraint, while the convex body it defines is iterated to the ball by $T$; it was read as a local minimum of the penalized problem.
```
**New**
```latex
Restarted from its endpoint, the first reaches the ball. The second, restarted with up to $3000$ evaluations, stalls at residual $5.9\times10^{-3}$ on the boundary of the convexity constraint, and with $16$ coefficients at $7.5\times10^{-3}$; the convex body defined by its endpoint is taken to the ball by $T$, with residual $3.7\times10^{-5}$ after $10$ steps. We read it as a local minimum of the penalized problem.
```
**Old (line 483)**
```latex
The follow-up computation for the two stalled least-squares runs mentioned in \S\ref{sec:numls} has no stored script and is not included.
```
**New**
```latex
The follow-up computation for the two stalled least-squares runs of \S\ref{sec:numls} is \texttt{ls\_followup\_check.py} (paper audit); it reproduces the output of the original follow-up computation, whose script was not kept.
```
**Old (line 488)**
```latex
\item \texttt{newton\_rev.py}, outputs \texttt{newton\_rev.txt}, \texttt{newton\_rev.json} (original write-up): \S\ref{sec:numls}.
```
**New**
```latex
\item \texttt{newton\_rev.py}, outputs \texttt{newton\_rev.txt}, \texttt{newton\_rev.json} (original write-up): \S\ref{sec:numls}.
\item \texttt{ls\_followup\_check.py}, output \texttt{ls\_followup\_check.txt} (paper audit): the follow-up of the two stalled runs of \S\ref{sec:numls}.
```

### F10. Lines 82, 448, 430, 154 and 540: credit Spektor 2026

See §4. Spektor computed the multipliers (n−1)λ_k of the linearized intersection body operator at the ball. He
proved that the sequence is maximal at k = 4, with value 3/(n+1), and that near the ball the non-ellipsoidal part
contracts at that rate. These are the multiplier bound in Proposition D and the rate observed in §5.2. Proposition D
itself is not in Spektor's paper.

**Old (line 82)**
```latex
proved that the ball is a local attractor of the intersection body operator \cite{FNRZ11}.
```
**New**
```latex
proved that the ball is a local attractor of the intersection body operator \cite{FNRZ11}. Spektor computed the spectrum of its linearization at the ball, which multiplies the even spherical harmonics of degree $k$ by $(n-1)\lambda_k$ in the notation of Proposition~\ref{propD}, and showed that near the ball the non-ellipsoidal part of the shape contracts by the factor $3/(n+1)+o(1)$ per application of $I$ \cite[Theorem~1.2, Corollary~1.5]{Spe26}.
```
**Old (line 448)**
```latex
the multipliers of Proposition~\ref{propD} on harmonics of degree at least $4$:
```
**New**
```latex
the multipliers of Proposition~\ref{propD} on harmonics of degree at least $4$, which is the contraction rate of \cite[Corollary~1.5]{Spe26}:
```
**Old (line 430)**
```latex
so $(n-1)\lambda_2=-1$, $(n-1)\lambda_4=\frac3{n+1}$ and $|\lambda_{k+2}/\lambda_k|=\frac{k+1}{n+k-1}<1$.
```
**New**
```latex
so $(n-1)\lambda_2=-1$, $(n-1)\lambda_4=\frac3{n+1}$ and $|\lambda_{k+2}/\lambda_k|=\frac{k+1}{n+k-1}<1$ (see also \cite[Theorem~1.2]{Spe26}).
```
**Old (line 154)**
```latex
\cite{ANRY21,ANRY23,MSY25,AK15,MM12,Cam99,Zha99,KYZ11,FNRZ11,Gar26}
```
**New**
```latex
\cite{ANRY21,ANRY23,MSY25,AK15,MM12,Cam99,Zha99,KYZ11,FNRZ11,Gar26,Spe26}
```
**Old (line 540)**
```latex
\bibitem[Sch14]{Sch14} R.~Schneider, \emph{Convex Bodies: The Brunn--Minkowski Theory}, 2nd expanded ed., Encyclopedia Math. Appl. \textbf{151}, Cambridge Univ. Press, Cambridge, 2014.
```
**New**
```latex
\bibitem[Sch14]{Sch14} R.~Schneider, \emph{Convex Bodies: The Brunn--Minkowski Theory}, 2nd expanded ed., Encyclopedia Math. Appl. \textbf{151}, Cambridge Univ. Press, Cambridge, 2014.

\bibitem[Spe26]{Spe26} S.~Spektor, \emph{Quantitative stability of the intersection body operator near the ball, and the dynamical origin of the two-dimensional degeneracy}, preprint, arXiv:2607.09412, 2026.
```

## Optional suggestions (not required)

1. **Abstract.** "Consequently a solution of revolution in ℝ⁴ with a real-analytic meridian, or with a meridian that
   is a Radon curve, is an ellipsoid": the Radon case (Theorem C(e)) has its own proof and does not follow from the
   contact statement. "Consequently a solution … with a real-analytic meridian is an ellipsoid, and so is one whose
   meridian is a Radon curve" would avoid the implication.
2. **§5.6, line 462.** "with $u$ orthogonal to an edge" reads as orthogonal to the edge direction. The script takes
   u = v₁ × v₂, normal to the plane through the origin and the edge. Suggest: "with $u$ normal to the plane through
   the origin and an edge, so that the edge lies in $u^\perp$ and $\omega_u>0$ on an arc".
3. **Corollary 2.7(d).** Cite a source for "the $\ell_{3/2}$-ball in $\R^3$ is not a zonoid": ℓ_q^m-balls with
   m ≥ 3 are zonoids exactly when q ≥ 2, e.g. via Schneider [Sch14, §3.5 and its notes].
4. **§6, linearized Lemma F.** The recursion that makes the claim checkable could be added in one line:
   b_k = −3a_k/(2k+1), a_{k+1} = ((2k+1)² − 9)a_k/(2(k+1)(2k+1)).
5. **`code/santalo_3d.py`.** Whatever is decided under F8, its docstring ("underestimated by O(grid spacing^2)") is
   wrong for polytopes.
6. **§5.3.** The convexity penalty is imposed on 400 points. The stored endpoint of the stalled n = 3 run is not
   convex between them (min(h″+h) = −2.8·10⁻⁴ on a fine grid). This is harmless, since the restart reaches the ball,
   but "a penalty for h″+h < 0 on 400 points" would be more precise.

## Files in `code_audit1/`

* `verify_numbers.py`, `verify_numbers.txt`: every summary number of §§5.1–5.5 recomputed from the stored JSON and
  TXT files of `code/`.
* `propD_check.py`, `propD_check.txt`: independent check of Proposition D (§2.4).
* `conjS_sample_check.py`, `conjS_sample_check.txt`: independent recomputation of 10 Conjecture S cases of revolution
  (§2.4).
* `polytope3d_check.py`, `polytope3d_check.txt`: exact section areas; cube and octahedron with and without the
  singular circles; ball control (§2.3).
* `polytope3d_all.py`, `polytope3d_all.txt`: all ten polytopes of `santalo_3d.py` (§2.3, F8).
* `smooth3d_check.py`, `smooth3d_check.txt`: the five other bodies in ℝ³ (ℓ_p balls, cylinder) by the hull method
  (§2.3, F8).
* `ls_followup_check.py`, `ls_followup_check.txt`: reproduction of the least-squares follow-up (§2.5, F9).
* `check_fixes.py`, `check_fixes.txt`: uniqueness of every old text, application of all fixes to a scratch copy, and
  a clean rebuild.
