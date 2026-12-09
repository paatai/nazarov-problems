# Hostile audit of constructor B (second pass) — N105 / P051-Q2

Author: Curated by Paata Ivanisvili. Hostile audit, second pass, 2026-12-09.

- **Audited text:** `constructor_B.md` (version of 2026-12-09) with `code_B/`.
- **Also read:** `ROLES.md`, `NOTE.md`, `AUDIT.md`, `audit_hostile.md`, `blind_statements_B.md`, and the parts of
  `constructor_A.md` that B cites ([A] §1, §2.1, §2.4, Lemma 2.4, L2, P3, P4, P7, R5′); `problems/N105-*/problem.tex`.
- **Scratch code and text outputs:** `code_hostile_B/`, scripts h1–h6. Downloaded sources were kept outside the repository.

## 0. Verdicts

| # | Item | Verdict |
|---|------|---------|
| 1 | §1: closed core Ã, P3 in half-line form (1.1), Lemma 1.1 | **VALID** |
| 2 | §2: plan T, gaps and centres, (I2), Lemma 2.1, Lemma 2.2 | **VALID** |
| 3 | Theorem R: cases L/R/I, identities (3.2), (3.3), Case I, summation | **VALID** |
| 4a | Equality (§3.3), "at most two gaps" | **VALID** |
| 4b | Corollary R′ (the mathematics) | **VALID** |
| 4c | The "global structure" claims (§0 row R′; §3.2; §3.4) | **VALID WITH FIXES** (wording; two of the claimed distinctions from [A] T1 are not distinctions; see S2) |
| 5a | Information hierarchy (§4) | **VALID** (the two LP values of the example are now exact, h6) |
| 5b | V0 (§5.1) | **VALID** (trivial, correctly used) |
| 5c | H (§5.2) | **VALID WITH FIXES** (the parenthesis "in effect, T must be affine and μ the model" is heuristic; M2) |
| 5d | V (§5.3) | **VALID**. Can be upgraded from [numerical] to a computer-assisted proof within class VT (interval enclosure, h2) |
| 6a | Product cases; failure of the fibrewise use of R | **VALID** |
| 6b | Proposition K2 | **VALID WITH FIXES** (regularity wording; M5) |
| 6c | Remarks (1)–(4) of K2, criteria for Unif ⊗ Exp | **VALID** (all values reproduced, h3; one third-decimal rounding) |
| 7 | K′ (ℝ^n, L¹-optimal plan) | **VALID WITH FIXES** (define T needle-wise for a fixed guiding function; cite [Kl, Thm 1.5], not Thm 1.2; M1). The tag [conditional] is over-cautious. The Bobkov–Nazarov inequality in ℝ^n then follows by routine reductions, listed in §7 below |
| 8 | Novelty | R, Lemma 2.2, the share identities, the hierarchy, V, the K2 comparison step: NEW AS FAR AS WE CAN TELL. **K′: KNOWN architecture** (Klartag, published memoir p. 65; Tsuji 2021) with a new 1D step. B's novelty sentence on K′ must be corrected (S1) |
| 9 | Status | n = 1: **answered** by R and R′ (one global plan for information and decomposition, one fixed model map for the estimates; caveat V). n ≥ 2: **not answered** in the transference-plan sense. The needle answer K′ is complete modulo routine reductions, but its route is known and it is localization, which BN p. 56 explicitly contrasts with transference plans |

**No fatal error was found.** Two serious issues concern how the results are presented and attributed, not their correctness:
S1 (K′ novelty and status) and S2 (the "global structure" claims of R′). Minor issues are M1–M10 in §10.

---

## 1. §1 Setting and tools — VALID

- **Closed core** (lines 37–39).
  - Ã is closed in K. Let x_k ∈ Ã with x_k → x ∈ K, and let Δ ∋ x be a nondegenerate compact interval. If x is interior to
    Δ, then x_k ∈ Δ eventually. If x is an endpoint of Δ, put Δ_k := conv(Δ ∪ {x_k}). Then
    |A∩Δ| ≥ |A∩Δ_k| − |Δ_k∖Δ| ≥ (1−δ)|Δ_k| − |Δ_k∖Δ| → (1−δ)|Δ|.
  - A_δ ⊂ Ã follows from the definition (NOTE line 29: all intervals Δ ∋ x).
  - |Ã∖A| = 0: at a point of Ã∖A the lower density of A is ≥ 1−δ > 0, while a.e. point of B has B-density 1.
- **(1.1).** The normalized restriction μ_H of μ to an open half-line H is κ-concave. [A] P3 for (H, μ_H, x0, E) gives
  μ_H(E) ≤ 1 − φ(μ_H((x0,β))) = χ(μ_H((y,x0))); multiplying by W gives (1.1). The case y = α is allowed. The mirror form follows
  by x ↦ −x, which preserves κ-concavity and Lebesgue sparsity.
- **Lemma 1.1.** χ(λx) ≤ λχ(x) for λ ∈ (0,1], by convexity and χ(0) = 0. Strictness for κ < 1, λ < 1, x > 0 holds because χ is
  strictly convex (φ is strictly concave for κ < 1: u^δ for κ = 0, a direct check otherwise). Pieces have w > 0, so x > 0.
- **Remark (used in item 4).** Lemma 1.1 is exactly the star-shapedness inequality that proves the superadditivity of χ in [A] T1:
  χ(u_J) ≤ (u_J/U)χ(U), followed by a linear sum.

## 2. §2 The plan and its ray information — VALID

- **Pushforward.** F_C is the (continuous) distribution function of the atomless μ_C, so (F_C)_#μ_C is uniform on (0,1) and
  T_#μ_C = μ. T is nondecreasing, with values in K̄.
  - T(x) ∈ {α, β} only where F_C(x) ∈ {0,1}.
  - μ-null pieces of C (isolated points, null Cantor sets) are harmless. For example, for C = {c_0} ∪ [c_1,c_2] the gap (c_0,c_1)
    has t = 0 ≤ u, so it is of type L with T(c_1) = α. Every case of the proof applies verbatim.
- **Centres.** F_C is constant on [a,b] because μ(C∩J) = 0. So T(a) = T(b) = z_J whenever a, b ∈ C. Endpoints outside C are α
  or β only.
- **Lemma 2.1:** immediate.
- **Lemma 2.2.**
  - (⇒) is (I2) at x = b and at x = a.
  - (⇐), accumulating gaps included. Let x ∈ C and T(x) ≤ y < x.
    - Every component of G = (y,x)∖C is an open interval whose right end lies in C (x ∈ C). So it is (max(a′,y), b′) for a
      gap J′ = (a′,b′) with b′ ∈ C ∩ (y,x].
    - Since T(b′) ≤ T(x) ≤ y < b′, the constraint (S_{J′}) applies at y.
    - B ∩ [c,x) = ∅ for c = sup G, because [c,x) ⊂ C.
    - The right ends b′ have supremum c, and |B∩(y,b′_n)| ↑ |B∩(y,c)| by monotone convergence.
  - The case T(x) = α ∉ K is covered because (I2) only quantifies over y ∈ K.

## 3. Theorem R — VALID

- **Bookkeeping.** Γ⁻ = u − st since μ(C∩(α,a)) = sF_C(a). Γ⁺ = v − s(1−t) since μ(C∩(b,β)) = s(1−F_C(b)) and μ({b}) = 0.
  Γ⁻ + m + Γ⁺ = 1 − s.
- **Cases exhaustive and exclusive.** m > 0 gives u < 1 − v, so exactly one of t ≤ u, u < t < 1−v, t ≥ 1−v holds.
  z ≤ a ⟺ t ≤ u because F is an increasing bijection with F^{−1}(0) = α.
- **"Case L forces b ∈ C"** (lines 109–110). If b = β, then C ⊂ (α,a] and t = F_C(a) = 1 > u = F(a). The other cases: in Case I,
  a = α would give t = 0 = u and b = β would give t = 1 = 1−v, both excluded. Correct.
- **Identities.** (3.2), (3.3) and both Case I identities were checked symbolically (`h1_identities.py`, all residuals 0).
- **Lemma 1.1 hypotheses.** In Case L, w = m ≤ W′ = m/(1−s) ≤ 1 and W = m+v ≤ 1. Similarly in the other cases.
- **(1.1) on the pieces.**
  - Case L: H = (a,β), x0 = b. The suffix constraint for w ∈ (a,b) is (I2) at b, since z ≤ a < w.
  - Case I, J⁺: H = (z,β), with free end the centre z ∈ K (t ∈ (0,1)), x0 = b. The constraint for w ∈ (z,b) is (I2) at b with
    T(b) = z.
  - Case I, J⁻ and Case R: the mirror form.
  - Each application is within the stated hypotheses of (1.1).
- **Summation.** B ⊂ K∖A ⊂ K∖C, the gaps are countably many and disjoint, and Σ_J μ(J) = 1 − s (μ(∂J) = 0).
- **Numerical cross-check (B's `pieces_R.py`).** The piece sums never exceed χ(1−s) beyond rounding (1 + 5·10⁻¹⁵). This is
  consistent with the proof.

## 4. Equality, Corollary R′ and the global-structure claims

- **Equality — VALID.**
  - Equality forces equality in Lemma 1.1 for every piece, so W = W′ by strictness.
  - The vanishing of the nonnegative terms in (3.2), (3.3) and in the Case I identities gives the stated conditions.
  - Γ⁺ = 0 means that (b,β)∖C is an empty open set, so J is the last gap. Similarly, Γ⁻ = 0 means that J is the first gap.
  - Every gap is first or last, so there are at most two gaps; a type I gap is the only gap.
  - The BN extremal configuration has one gap, of type L with z = a = α. Correct.
- **R′ — VALID.** A′ = A ∪ Ã, μ(A′) = μ(A), C = Ã, Lemma 2.1, and φ is monotone.
- **Global-structure claims** (§0 line 11; §3.2 lines 140–144; §3.4 lines 162–181) — **VALID WITH FIXES.**
  - **Accurate:**
    - One plan T: μ_Ã → μ supplies the information ((I2), which uses only the plan's rays), the decomposition (its centres) and
      the orientation of every one-sided estimate.
    - Every piece is bounded by a model interval in the coordinate of T_+. The P3 map of the half-line (y,β) is T_+∘A_y by
      self-similarity, and T_− = T_+∘R; both identities were checked symbolically (h1).
    - "No gap-dependent map" is accurate as a contrast with [A] P4. There, the split points z*_J come from the single-gap plans
      μ_{K∖J} → μ, one per gap.
  - **Not distinctions** (see S2):
    - "No superadditivity across gaps." Lemma 1.1 is the same inequality, applied the same way (once per piece, then a linear
      sum), as in the proof of superadditivity in [A] T1. The only difference is that the starting weight W is not 1.
    - "One canonical map ν_κ → μ with the model's reflection." The self-similarity rewriting applies verbatim to the half-line
      pieces of [A] T1/P4. In [A], the gap-dependent plans enter only through the split points z*_J.
  - **The genuine difference from [A] T1.** The decomposition uses the centres of one plan instead of the single-gap centres,
    and the hypothesis is (I2) instead of C ⊂ Ã. This is a real but modest improvement. For one interior gap, R is [A] P4
    (B says so, line 144).
  - §3.2 line 140, "Neither choice can be made without the plan", is too strong. [A] T1 makes a different choice without the
    global plan and still gets the sharp constant, via superadditivity. The sentence is true only for the share mechanism.
  - "Single plan" is accurate in the sense above. It does **not** mean that the estimate is carried by the plan: the estimate is
    P3 through T_+, and §5.3 shows that the plan's Jacobian cannot carry it.

## 5. §4–§5

- **5a. Hierarchy — VALID.**
  - The inclusions are Lemma 2.1 and the definitions.
  - Insufficiency of (H_T) is [A] P7, which was audited. The configuration quoted (B ⊃ [x0−ℓ, x0)) violates (I2) at x0, as stated.
  - The example showing (I2) ⊊ core property is correct. Suffix from b: (1−δ)z ≤ (1−δ)y for y ≥ z. Prefix from a: B ∩ (a,y) = ∅
    for y ≤ z. And a ∉ Ã when (1−δ)(b−z) > z−a. The uniform-law instance is also correct.
  - The LP values for C = [0,2] ∪ [3,10), truncated Exp(1), δ = ½ have closed forms (`h6_hierarchy_example.py`).
    - Full core property: the optimum is the uniform density δ on (2,3), so the maximal ratio is 0.978133846….
    - (I2): density δ on (2,z], then density 1 on (z, z+δ(3−z)), with z = 2.910643…. The maximal ratio is 0.979322279….
    - Both agree with B's LP (0.97813, 0.97932). The tag "LP values numerical" can become [proved].
  - Wording (M3), line 199. "sufficient … exactly when it is read on initial pieces" compares only two readings (whole segments
    and all initial pieces). Intermediate information is not classified.
- **5b. V0 — VALID.** Z = T on C′ = T^{−1}(A): μ(Z(C′)) = μ(A∩T(C)) = μ(A) and ∫_{C′} p/s = μ_C(T^{−1}A) = μ(A). It is trivial,
  and it is correctly used only to justify restricting the information.
- **5c. H — VALID WITH FIXES.**
  - Hölder for power means: M_γ(a;t)·M_1(b;t) ≥ M_κ(ab;t), with 1/κ = 1/γ + 1. Equality holds iff a_i^γ ∝ b_i.
  - With T′ = p/(s p∘T), equality gives (p(Tx)/p(x))^{γ+1} = 1/s, i.e. p(Tx) = s^{κ−1}p(x). The model computation is correct.
  - The parenthesis "in effect, T must be affine and μ the model" is not proved. What follows is T′ = s^{−κ} wherever equality
    holds, so T is affine on each interval of C (M2).
- **5d. V — VALID, and stronger than tagged.**
  - The structural argument is correct:
    - τ is nonincreasing, since T(x) > x on (0,x0] and condition (c) and the jump rule both give dτ ≤ 0.
    - The requirement Z(x) ∉ B gives τ ≥ (T(x)−l)/(T(x)−x) below each crossing point.
    - The pointwise minimum of admissible τ is admissible.
    - g is decreasing, so the VT bound is at most ∫g(τ_min) dμ_C.
  - Independent recomputation (`h2_vt_recheck.py`):
    - The core is (0, x0] exactly, x0 = 0.06538495149025435 (rational arithmetic on the configuration; no other core points).
    - s = 0.26271672403947541016…, φ(s) = 0.72023345457303164962…, μ(A) = 0.90059132185783414….
    - The step times are 0, 0.0606301415589, 0.112641996684, 0.215354035622, 0.381431946636. The last carries μ_C-mass
      0.69077615.
    - The optimal VT bound is 0.652537808000247968743684963916; the same digits come out at 40 and 80 digits.
    - **Interval enclosure** (crossing roots enclosed at both ends of each τ-interval):
      bound ∈ [0.65253780800024796874368496391617333…, …336869…] < φ(s) ∈ [0.72023345457303164962300523094406768…].
      Deficit 0.0677.
  - So V is a computer-assisted theorem **within class VT** as defined in lines 221–224. B's own caveat (§9: a "soft" VT with
    only measurable τ is not covered) stands.
  - The positive side (one interval of B) was re-derived: τ* = (b2−b1)/(x*−b1) < (b2−b1)/(x0−b1) ≤ δ, so the bound exceeds
    g(δ) = φ(s).
  - Text values are rounded (λ = 4.60710 for 4.607066985…; the endpoints of B). The exact values are in `code_B/configs.py`.

## 6. §6: product cases and Proposition K2

- **Product cases (i), (ii) — VALID.** The Knothe map is (T_1(x_1), x′), respectively the identity in x_1. The line measures are
  factors of μ, hence κ-concave. R on lines plus Fubini.
- **Fibrewise failure — VALID.**
  - Strict Jensen loss for non-constant s(x_1).
  - The Knothe map for Unif ⊗ Exp is T = (T_1, x_2 − h(x_1)), by memorylessness.
  - The slant computation is correct: (I2) at λ = 1 forces h(x_1+λ*D) ≤ h(x_1), which fails for increasing h.
- **K2 — VALID WITH FIXES (M5).**
  - **Step 1.** Here |B_{x_1}| ≤ δ by (H_T) at the boundary point, since λ is proportional to arc length; then the bathtub
    under (b).
  - **Step 2.** G = δ·id + (1−δ)T_1 is an increasing bijection of I. T^{(δ)} maps the fibre over x_1 increasingly into the fibre
    over G(x_1), starting at Φ(x_1,1−δ). By (a), R_δ is the part of U strictly below Γ, so R_δ ∩ T^{(δ)}(C) = ∅.
  - **Step 3.** This is Bobkov's estimate at the fixed time δ:
    - Minkowski: Π(δ + (1−δ)a_i) ≥ (δ + (1−δ)(a_1a_2)^{1/2})² = M_{1/2}(1, a_1a_2; δ).
    - Borell: p is γ-concave with γ = κ/(1−2κ).
    - Hölder, with 1/γ + 2 = 1/κ and γ + ½ > 0 for every κ < ½ (κ = ½ means p constant, γ = ∞).
    - M_κ(p, p/s; δ) = (p/s)φ(s).
  - **Step 4** is immediate.
  - The exponent condition κ ≤ ½ is automatic for κ-concave measures with a density on ℝ².
  - Regularity fix (M5): Φ involves b∘T_1, and b is convex, hence locally Lipschitz. Say "Φ locally Lipschitz; (a) up to null
    sets, with the area formula" instead of "C¹ diffeomorphism" when h or b has corners.
- **Remarks — VALID.**
  - (1): the identity 1 − μ(R_δ) = s^δ∫a^δ(δ+(1−δ)a) has residual ≤ 10⁻³¹ (h3), and the AM–GM step is correct.
  - (2): the orientation statement is correct.
  - (4): R_δ satisfies (I2) along all Knothe rays when the second factor is Exp(1). The interior rays are vertical translates of
    the boundary rays, and R_δ is downward closed.
- **Criteria for Unif ⊗ Exp — VALID** (`h3_k2_criteria.py`, adaptive quadrature for T_1, 2001 points in x_1).

  | shape | min D·h′ ((a)) | margin of (b) (point) | min d log ρ/dλ (brute force) | μ(R_δ)/χ(1−s), δ = 0.25 / 0.5 / 0.8 |
  |---|---|---|---|---|
  | 0.3 + 1.2x | 0 | 0.369714 (x = 0) | +2.8·10⁻³ | 0.953754 / 0.972323 / 0.990237 |
  | 0.3 + 2\|x−½\| | 0 | 0.316971 (x = ½) | +2.9·10⁻³ | 0.963606 / 0.977990 / 0.992151 |
  | 1.4 − 4(x−½)² | 0 | 0.640738 (x = 0) | +4.0·10⁻³ | 0.967499 / 0.980461 / 0.993101 |
  | 0.1 + 2.5x (steep) | 0 | −0.507444 (x = 1) | −4.2·10⁻³ | 0.868735 / 0.923523 / 0.973313 |

  - All of B's numbers are reproduced. The one exception is a rounding in the cap row: B gives 0.968 / 0.981, while the values are
    0.9675 / 0.9805 (M7).
  - The table row K2 says "for μ₁ ⊗ Exp(1) the bound is attained". The bound attained is μ(R_δ), not χ(1−s); μ(R_δ) < χ(1−s)
    for non-constant h (M6).
- **2D LP — evidence only.** The LP with relaxed cells is not a relaxation of the continuum problem in either direction. Its
  value 0.943 at the higher ray density is below μ(R_δ)/χ(1−s) = 0.964, although R_δ is admissible (Remark 4). So "all values
  below the target" (line 330) carries no rigorous weight (M9). B already tags it [numerical].

## 7. K′ (ℝ^n via the L¹-optimal plan) — VALID WITH FIXES

**Exact hypotheses** ([Kl] = Klartag, Mem. AMS 249 (2017) no. 1180; checked in the arXiv source of the memoir, whose theorem
numbering is used here).
- Thm 1.2 is the needle decomposition. The statement K′ needs is **Thm 1.5, "localization theorem with a guiding function"**:
  - n ≥ 2;
  - (M,d,μ) is a geodesically convex n-dimensional weighted Riemannian manifold, without boundary, of class CD(κ_K, N) with
    N ∈ (−∞,1) ∪ [n,∞];
  - f ∈ L¹(μ), ∫f dμ = 0, and ∫|f(x)| d(x_0,x) dμ(x) < ∞.
- Conclusions:
  - (A) a 1-Lipschitz maximizer u of ∫uf dμ exists;
  - (B) f = 0 a.e. off Strain[u], and ∫_I f dμ_I = 0 on ν-a.e. needle;
  - (C) the needles are transport rays of u, with u(γ(t)) = t.
- For M = K ⊂ ℝ^n open convex and μ = p dx with p smooth and positive: CD(0,N) ⟺ p^{1/(N−n)} concave (N > n), log-concave
  (N = ∞), convex (N < 0). By Borell's characterization (γ = κ/(1−nκ) = 1/(N−n)), this is exactly κ-concavity with κ = 1/N.
- For f = 1_C/s − 1 (bounded), the moment condition is a first moment of μ.

**Points to check.**
1. *Needles are κ-concave.* A CD(0,N)-needle has density ρ with ρ^{1/(N−1)} concave; in 1D this is κ-concavity, since
   κ/(1−κ) = 1/(N−1). For N = ∞ the needle is log-concave; N < 0 corresponds to κ < 0. Correct.
2. *Core fraction exactly s.* ∫_I f dμ_I = 0 ⟺ μ_I(C) = s. Since f ≠ 0 everywhere, μ(K∖Strain[u]) = 0. Correct.
3. *"The transport rays of T are the needles [Kl, Thm 1.2]"* (line 343). Thm 1.2 says nothing about a plan, and "the Monge plan
   chosen monotone along each ray" is not unique. Correct logic:
   - fix a guiding function u by Thm 1.5(A);
   - take its needles (B), (C);
   - **define** T on each needle I as the monotone map μ_I(·∩C)/s → μ_I.
   Then T_#μ_C = ∫ T_{I#}(μ_I(·∩C)/s) dν = ∫μ_I dν = μ by disintegration, and the rest of the proof is unchanged.
4. *Is T L¹-optimal, and does mass move one way on each needle?* This is the parenthesis in line 347. It needs the mass balance
   ∫_{I∩{u ≥ r}} f dμ_I ≥ 0 for all r. That holds in the standard L¹ theory (Evans–Gangbo, Caffarelli–Feldman–McCann), but it
   is not part of Klartag's statements. **It is not needed:** the proof uses only (1)–(3) and (I2) for the needle-wise T.
5. *(I2) restricts to the 1D (I2) on I.* Correct.
6. *Approximation steps.* K′ as stated has Klartag's hypotheses as hypotheses and needs none. To get the BN inequality in ℝ^n
   for every κ-concave μ and Borel A:
   - (i) **Truncation** to a bounded convex K_1 ⋐ K. The normalized restriction μ_{K_1} is κ-concave, and
     A_δ ∩ K_1 ⊂ (A relative to K_1)_δ, since there are fewer segments. Let K_1 ↑ K. This removes the moment condition.
   - (ii) **Smoothing** on K_1 at a scale below dist(K_1, ∂K). Mollify p^γ (concave for γ > 0, convex for γ < 0) or log p
     (κ = 0); for κ = 1/n, p is constant. This preserves the concavity type, gives a smooth positive density, and converges
     uniformly on K_1, hence in total variation. A and A_δ do not change.
   - (iii) **Closed core.** Take C ⊂ (A relative to K_1)_δ compact with μ(C) close to μ(A_δ), and A′ = A ∪ C. Then
     |A_δ∖A| = 0, by the 1D density argument on a.e. line and Fubini, so μ(A′) = μ(A). (I2) holds for every plan because
     C ⊂ A_δ.
   - (iv) n = 1 is Theorem R itself.
   - In ℝ^n, Ã need not be closed (A = K minus a segment), which is why (iii) uses compact subsets.
   - These steps are routine; **there is no real gap**. Neither B nor [A] R5′ writes them out.

**Verdict.** K′ is correct after fix 3 and is a theorem under the hypotheses of [Kl, Thm 1.5]. The BN corollary in ℝ^n is complete
modulo (i)–(iii). So the tag "[conditional]" is mis-calibrated (M1). It is a **complete needle proof, not a transference-plan
proof**:
- the plan enters only through its rays, which are the needles;
- for the BN corollary (C ⊂ A_δ), (I2) holds for **every** plan, so the plan carries no information beyond the needle
  decomposition;
- K′ = (needle localization with guiding function 1_C/s − 1) + (R on each needle). NOTE Q2 allows this form, but B must state that
  only the 1D step is a transport step.

## 8. Novelty

**Searches done in this pass** (scripts and outputs in `code_hostile_B/`):
- **OpenAlex `filter=cites:`** (h4), complete lists screened by title and abstract:
  - Klartag 2017 (W2272180618): 130 citing works. Only Tsuji 2021 (AGMS) and Tsuji 2024 (EJP) concern dilation.
  - Tsuji 2021 (W3155491006): 1 citing work (Tsuji 2024).
  - BN 2008 (W2031568495): the 20 works B lists.
  - Fradelizi 2009 (W2122977648): 30 works; dilation-related hits: Bobkov–Melbourne 2016, Tsuji 2021 and 2024, Lafi–Zvavitch
    2025, and a discrete Remez paper (2023). None is a transport proof.
- **arXiv API** (h5), 13 queries: dilation with needle, optimal transport, Knothe, concave measure, sharp log-concave; Remez with
  transport; Nazarov–Sodin–Volberg; transference plan; needle decomposition with one-dimensional.
  - New hits checked by abstract: arXiv:2610.21669 ("dilation" there means scaling; unrelated) and arXiv:2502.10382 (Talagrand's
    convexity problem; unrelated).
  - Other hits were already screened in the first pass or by B.
- **Sources grepped:** the arXiv source of [Kl] (no dilation statement in the arXiv version) and Tsuji 2021 (arXiv:2104.04705).

**What the literature says.**
- **Known needle proof of the sharp dilation inequality.** Tsuji 2021 §1 (the theorem attributed to Klartag there) cites
  [Kl, p. 65] (published version) for the sharp dilation inequality on geodesically convex weighted manifolds with Ric_N ≥ 0, and notes that it recovers BN
  in ℝ^n for κ ∈ (−∞, 1/n]. Tsuji proves a generalization (Ric_N ≥ K) through Klartag's needles, and remarks that for K = 0 it
  recovers Klartag's statement "by combining … with the decreasing rearrangement used in [NSV] and [BN]".
- **Localization versus transference plans.** BN p. 56 (quoted in `problem.tex`): "not known whether one may reach sharp
  dilation-type inequalities by virtue of suitable transference plans, even in dimension one. Instead, here we apply the
  Lovász–Simonovits localization lemma". Tsuji 2021 §1 calls Klartag's needles "this localization method … extended … through
  optimal transport theory", and contrasts it with Bobkov's triangular maps, which give only "a weak type". So the source and the
  later literature treat needle proofs as localization, not as transference-plan proofs.

**Conclusions.**
- **Theorem R** (with Lemma 2.2 and the share identities): **NEW AS FAR AS WE CAN TELL.**
  - No proof through the rays of the monotone plan μ_C → μ, its centres, or a share identity was found.
  - It is a modest variant of [A] T1: the same P3 and the same convexity inequality, with weaker information and a different
    decomposition.
  - Neither Klartag nor Tsuji makes it known. Their 1D step is NSV/BN surgery plus rearrangement.
- **K′: KNOWN architecture.** Needles with a guiding function that fixes the mass of the core on every needle, followed by a sharp
  1D inequality on each needle, is [Kl, p. 65] / Tsuji 2021.
  - The only new ingredient is the 1D input (R, or [A] T1 as in R5′), together with the remark that the needle-wise information
    needed is (I2) of the needle-wise monotone map. That remark is vacuous for the BN corollary.
  - B's sentence (lines 413–414) "combining them with R into a one-plan statement is new as far as we can tell" overstates this.
    B's §8 cites Tsuji 2021 only as "needles + rearrangement" and never mentions [Kl, p. 65] (S1).
- **Is a needle proof "a transport proof"?** Only in the broad sense that the localization is built from an L¹ transport problem.
  In the sense of the question (BN p. 56; NOTE (BB)), no.
- **Others** (as B claims): the information hierarchy, V, and the K2 replacement of BB's inclusion T^{(δ)}(C) ⊂ A by the bathtub
  bound μ(B) ≤ μ(K∖T^{(δ)}(C)) are NEW AS FAR AS WE CAN TELL. K2's Jacobian step is KNOWN [Bob07].
- **Caveat:** works indexed neither by OpenAlex nor by arXiv could be missed; MathSciNet and zbMATH were not available.

## 9. Status assessment

- **n = 1 (Q1, and the "single global plan" question of `problem.tex`): answered** by R and R′.
  - A single global transference plan supplies everything used about A: the BB plan μ_Ã → μ, which in n = 1 is the monotone map,
    equal to both the Knothe and the Brenier map. It gives the information ((I2), weaker than the core property), the
    decomposition (its centres) and the orientation.
  - Every piece is bounded by P3 through one fixed model map ν_κ → μ, with sharp constants.
  - The answer must carry its caveat: it is a hybrid of (BB) and (MT) in NOTE's terms. The plan's Jacobian is not the estimating
    device, and by V (now rigorous within VT) it cannot be, even for one boundary gap and with times chosen knowing A.
  - The clean n = 1 picture is: the plan's ray information suffices (R, and it is the right information, §4); the plan's Jacobian
    estimate does not (V; P7 for (H_T)).
- **n ≥ 2 (Q2): not answered in the transference-plan sense.**
  - Knothe: the product cases are proved. K2 (n = 2, supergraph cores, hypotheses (a), (b)) is proved and sharp for μ₁ ⊗ Exp(1)
    in the sense of Remark (4). The smallest missing lemma, K2 without (b), is correctly identified.
  - Needles: K′ gives a complete proof of BN in ℝ^n modulo the routine reductions (i)–(iii) of §7. But it is a localization proof
    along a known route ([Kl, p. 65], Tsuji 2021), and only its 1D step is a transport step.
- **Recommended record for P051-Q2 / N105:**
  - n = 1 answered (R, R′, with the V caveat);
  - n ≥ 2 partially: Knothe open beyond K2; ℝ^n by the known needle localization with a transport 1D step.
  - Do **not** record K′ as "a single global plan suffices in ℝ^n" without the localization qualification.

## 10. Issues, ranked

**Fatal:** none.

**Serious** (fix before the results are recorded as B states them; no effect on correctness):
- **S1. K′ novelty and status overstated.** Locations: §0 rows K′ and the paragraph at line 28 ("In R^n the L¹-optimal plan
  already works"); §6 lines 349–351 ("the sharp form follows from the ray information of one global plan"); §8 lines 413–414.
  - The needle route to the sharp inequality in ℝ^n is in print ([Kl, p. 65]; Tsuji 2021), and the plan carries no information
    beyond the needles in the BN case.
  - Fix:
    - present K′ as "Klartag's needle localization (guiding function 1_C/s − 1) + Theorem R on each needle";
    - cite [Kl, p. 65] and Tsuji 2021 for the architecture;
    - state that the transport step is the 1D step only;
    - do not present K′ as an answer to BN's transference-plan question.
- **S2. "Global structure" claims of R′ overstated.** Locations: §0 line 11, §3.4 lines 179–181, and §3.2 line 140.
  - "No superadditivity across gaps" and "one canonical map with reflection" are not distinctions from [A] T1, for the reasons
    in item 4c.
  - Fix:
    - say that R differs from T1 by its decomposition points (the centres of one plan instead of the single-gap centres of
      [A] P4) and by its hypothesis ((I2) instead of C ⊂ Ã);
    - say that the per-piece step is the same star-shapedness of χ;
    - replace "Neither choice can be made without the plan" by "the share mechanism needs the plan's centres".

**Minor** (fully specified):
- **M1. K′ proof and tag.**
  - Replace the identification via [Kl, Thm 1.2] by the needle-wise definition of T for a fixed guiding function, [Kl, Thm 1.5]
    (§7, point 3).
  - Delete the parenthesis "on each needle all mass moves one way", or add the mass-balance argument.
  - Retag: K′ [proved under the hypotheses of [Kl, Thm 1.5]]; BN in ℝ^n [proved modulo reductions (i)–(iii)], or write them out.
- **M2.** In H (§0 line 15 and §5.2), replace "in effect, T must be affine and μ the model" by "equivalently T′ = s^{−κ} on C,
  so T is affine on each interval of C".
- **M3.** §4 line 199: "exactly when" → "when …, and not when … (of these two readings)".
- **M4.** V: upgrade the tag to "[proved, computer-assisted, within class VT]" citing the interval enclosure, or keep [numerical]
  and note that the enclosure exists. Update §9's first bullet accordingly.
- **M5.** K2 regularity: Φ is locally Lipschitz (b is convex); state (a) up to null sets with the area formula when h or b has
  corners.
- **M6.** Table row K2: "the bound is attained" → "the bound μ(R_δ) of Step 1 is attained (it is < χ(1−s) for non-constant h)".
- **M7.** Cap-shape ratios: 0.9675 / 0.9805 / 0.9931 (B: 0.968 / 0.981 / 0.993).
- **M8.** §3.2 line 140: see S2.
- **M9.** 2D LP (§6 lines 326–338): add that the cell-relaxed LP is not a relaxation (0.943 < μ(R_δ)/χ(1−s) = 0.964 with R_δ
  admissible), so its values are not bounds in either direction.
- **M10.** §4: the LP values 0.97932 / 0.97813 have closed forms (h6). Replace "[LP values numerical]" by "[proved]".

## 11. Scripts (`code_hostile_B/`)

| script | checks | output |
|---|---|---|
| `h1_identities.py` | share identities (3.2), (3.3), Case I; self-similarity; (M2); the §3.4 global-coordinate identity; the involution R | `h1_identities_output.txt` (all hold) |
| `h2_vt_recheck.py` | V: exact core, forced τ, bound at 40/80 digits, interval enclosure | `h2_vt_recheck_output.txt` |
| `h3_k2_criteria.py` | K2 criteria (a), (b), brute-force ray-density monotonicity, μ(R_δ)/χ(1−s), Remark (1) identity | `h3_k2_criteria_output.txt` |
| `h4_openalex.py` | OpenAlex citing-work screens (Klartag 2017, Tsuji 2021, BN 2008, Fradelizi 2009) | `h4_openalex_output.txt` |
| `h5_arxiv.py` | arXiv API queries | `h5_arxiv_output.txt` |
| `h6_hierarchy_example.py` | closed-form optima of the §4 example ((I2) versus core property) | `h6_hierarchy_example_output.txt` |
