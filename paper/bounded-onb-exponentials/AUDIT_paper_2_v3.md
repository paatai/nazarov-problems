# Paper audit 2 — version 3 of `paper/bounded-onb-exponentials/` (N187)

- Auditor: paper auditor 2, independent. I did not read any other auditor's report on this paper.
- Audited: `main.tex` md5 2da3a2b86b75ce79c15c2a53352962f5 and `main.pdf` md5 56d449f62bb49385d4b1ca21a49d8d0b
  (28 pp.; source commit 74cba5c2; the PDF is in the working tree). I verified both md5s.
- Compared with:
  - `targets/bounded-onb-exponentials/AUDIT.md` ("Coordinator's verdict, fourth pass");
  - `constructor_D.md`, `audit_hostile_D.md` and `blind_reconstruction_D.md`;
  - `paper/bounded-onb-exponentials/STATUS.md` (the version 3 section).
- Scratch work: `code_audit2_v3/` (section 4). I made no git writes and did not edit `main.tex`.
- Numbering below is that of the compiled PDF:
  - Lemma 7.1 = `lem:reduce2`; Lemma 7.3 = `lem:criteria`; Lemma 7.4 = `lem:structure`;
  - Proposition 7.6 = `prop:remainders`; Lemma 7.9 = `lem:spacing`; Remark 7.10 = `rem:monotone`;
  - Lemma 7.11 = `lem:sonine`; Lemma 7.13 = `lem:omega`; Proposition 7.14 = `prop:HD3`; Lemma 7.15 = `lem:contfrac`;
  - Lemma 7.16 = `lem:node`; Lemma 7.17 = `lem:bell`; Proposition 7.19 = `prop:HDm`; Remark 7.20 = `rem:fixedm`;
  - (7.2) = `eq:CV`; (7.12) = `eq:CF`; Problem 3 = `prob:flat`.

## Verdict: **PASS WITH FIXES**

The mathematics of the new Section 7 is correct. I found no error in any theorem, lemma or proof. The constants in the
statements of Theorems E–H hold:

- Theorem E: the proof gives C < 8.8733 (below the switching point) and C < 7.5995 (above it).
- Theorem G: (n₀(3, ½) + 3)^{1/2} = 5265.648 < 5266, with a margin of 3706 in n₀.
- Theorems F and H are uniform in n and D, as stated.

There are 8 required fixes. All of them are local text corrections:

- R1, R2: two displayed decimals in the proof of Theorem F are wrong. The α lower bounds are rounded up, and
  "C ≤ 649.49" is rounded down; the latter is quoted in the proof of Theorem G.
- R8: a numerical remark leaves out the Chebyshev block. The good-pair constants are at most 1.503, not 1.50.
- R3: §1.4 still credits Muldoon for the fixed-argument monotonicity.
- Scope:
  - R4: constants found only by the blind reconstruction are not labelled as unproved.
  - R5: conclusions are drawn from numerics as if proved: "√n" growth from two values of n, "must use cancellation",
    "cannot be uniform in m".
  - R7: the "essential case" of the open problem is stated inaccurately.
  - R6: the pass numbering differs from `AUDIT.md`.

None of the fixes changes a statement or a constant of Theorems E–H. All 17 replacements were applied to a copy in /tmp,
which builds cleanly (section 1.9).

## 1. What I checked

### 1.1 Section 7 read first, on its own

I read §7 before §1, `AUDIT.md` and the target files. Before reading each proof I derived the key step and then
compared it with the text.

- **Coordinates.**
  - e_D(x) = e^{iD/2}E(t_L(x)), with E(t) = e^{iΛt}, Λ = LD/2 and t_L = (2x−1)/L; W_L dx = dμ.
  - Π is the orthogonal projection onto 𝒫_{n−1} = span{U_k : k < n}, and V = (I−Π)(E𝒫_{m−1}) has dim V = m for Λ ≠ 0.
  - r_l = (I−Π)(EU_l), X_{kl} = ⟨EU_l, U_k⟩_μ = c_{k−l} − c_{k+l+2}, and the Gram matrix of the r_l is G = I − X*X.
  - (7.2) is (6.2) applied to the Chebyshev block followed by a basis of V, with B = max{b_L, B_V}.
- **Lemma 7.4 (structure).**
  - t^jE = (−i∂_Λ)^jE gives X_{kl} = [U_l(−i∂_Λ)γ_k](Λ), with γ_k = ⟨E, U_k⟩_μ = (2(k+1)/Λ)i^kJ_{k+1}(Λ).
  - DLMF (10.6.2) gives ∂_Λ log γ_k = σ_k = k/Λ − q_{k+1}.
  - Faà di Bruno gives ∂^jγ_k = γ_kY_j(σ_k, ∂σ_k, …).
  - ω_k = −∂σ_k and the Riccati equation ∂q_ν = 1 − ((2ν+1)/Λ)q_ν + q_ν².
  - Checked at 50 digits: max |X_{kl} − U_l(−i∂)γ_k| = 1.4·10⁻⁴².
- **Lemma 7.9 (node spacing).**
  - The recursions for d_j = q_j − q_{j+1} and for the second differences, the contraction factor κ = r² and
    β = θ/r = 1 + (1−θ²)^{1/2}.
  - The bounds ΛΔ_k ∈ [1, 1 + c_Δ] with c_Δ = 2r²/(1−r²).
  - All hypotheses of Lemma 6.9(b) hold for ν ≥ n+1 and Λ ≤ θ(n+1).
- **Lemma 7.3(b) (dual vectors).**
  - The head map is a bijection: it is surjective and dim V = m.
  - Absolute summability gives the bound B_V ≤ b_L(Σ_i(1+T_i)²)^{1/2}.
  - For m = 2 the explicit dual vectors and the weights (n+2+s)/(n+1) ≤ 1 + (s+1)/3 and
    (n+2+s)/(n+2) ≤ 1 + s/4 (n ≥ 2) are correct.
- **Above the switching point (Lemma 7.11, Sonin).**
  - u = √Λ J_ν, u″ = −Q_νu, and E_ν = u′² + Q_νu² has derivative Q_ν′u² ≥ 0 for ν ≥ ½, so E_ν ≤ lim E_ν = 2/π.
  - Cauchy–Schwarz with weights Q_ν ≥ 1 − v², then Perron–Frobenius: A ≥ 0 entrywise and increasing in v and v₃.
  - Σ_{ν≤n} ν² ≤ (n+1)³/3, which reduces to n(2n+1) ≤ 2(n+1)².
- **The switch.**
  - L = 1.24 for D ≤ 1.17(n+1) gives Λ = 0.62D ≤ θ(n+1), with θ = 0.7254.
  - L = 3 for D > 1.17(n+1) gives Λ = 1.5D > 1.755(n+1).
  - n = 1 reduces to Theorem D (3.31) by the swap; D ≤ 0 reduces to D > 0 by reflection; D = 0 is Proposition 3.1.

### 1.2 Theorem E (m = 2, C = 8.88): every constant in ball arithmetic

All values below were recomputed with python-flint (Arb, 256 bits) in `code_audit2_v3/verify_constants.py`,
independently of `code/`. They agree with `code/consts.py` and `code/m2_checks.py`.

| Quantity | Arb value | Paper |
|---|---|---|
| r = r_θ, β, c′, c_Δ, c″, a₋ | 0.429655958962, 1.68832756737, 0.860494551744, 0.452796673279, 3.06629906159, 0.160705715034 | ✓ |
| T₀, T₁ (closed forms = direct sums) | 1.78817183192, 4.20493704201 | 1.788172, 4.204937 ✓ |
| B_V, C below the switching point | 9.98593149916, **8.87329224785** | < 8.8733 ✓ |
| b_{1.24}^{1/2}, (m_{1.24}M_{1.24})^{1/4} | 1.30045709, 0.88857932268 | < 1.3005 ✓; 0.888579 (rounded) ✓ |
| λ_max(A) at v = v₃ = 1/1.755; ‖X‖²; λ_min(G) | 4.70177970722; 0.738328740717; ≥ 0.261671259283 | ✓ |
| 4/(3·1.755) < sin(φ₀ − 0.36) | 0.759734093 < 0.764947243 | ✓ |
| b₃(1 + a(0.36)); B_V; C above the switching point | 4.28198316; 11.83809827; **7.59945255** | < 7.5995 ✓ |

The displayed 0.888579, 4.281983 and 11.838098 are correct 7-digit roundings. The final inequalities hold with the
exact values, with margins of about 8·10⁻⁶ and 5·10⁻⁵, which are larger than the rounding errors.

Independent evidence (`lemma_sanity.py`): over the grids, the actual dual tails are T₀ ≤ 0.534 and T₁ ≤ 1.981, and the
actual λ_min(G) is ≥ 0.718 above the switching point. These are consistent with Remark 7.20(a).

### 1.3 Theorem G (m = 3, C = 5266), and where (1.1) enters

- **Below the switching point.**
  - Proposition 7.14 gives T_i = 21.9751008, 91.9122901, 96.4716761 (sum to s = 4000 plus a tail bound).
  - Hence B_V = 231.0269952 ≤ 231.03 and C = 205.2858109 ≤ 205.29 ✓.
  - The actual tails are ≤ 0.374, 2.275, 4.019.
- **Above the switching point, n ≥ n₀(3, ½) = 27 727 047.**
  - 1.17(n+1) ≥ 1.5(n+3)/√2 holds iff n ≥ 18.40, so "n ≥ 19" is right.
  - Theorem F with ε = ½ gives C = 649.4918 (see R1, R2).
- **n < n₀.** Lemma 7.1(b) gives C ≤ (n+3)^{1/2} < (n₀+3)^{1/2} = 5265.648 < 5266 ✓
  (5266² − (n₀+3) = 3706).
- **(1.1) and its constant.**
  - (1.1) is exactly [NOT, (9)]: ‖v‖_{L^∞(I)} ≤ N^{1/2}|I|^{−1/2}‖v‖_{L²(3I)}, constant 1.
  - NOT also gives the proof, which I re-derived. Take an orthonormal basis of the span in L²(I). Averaging gives
    x₀ ∈ I with |I|Σ|v_j(x₀)|² ≤ N. The span is shift invariant, and I + (x₀ − x₁) ⊂ 3I for x₁ ∈ I.
  - So the constant 1 is correct and is properly sourced.
  - It matters: with the constant √2 (the p = 2 case of the general L^p statement of [BE], as I read its review),
    Theorem G would give about 7447.
- **Lemma 7.1(b).**
  - (1.1) says exactly that K_{1_{3I}}(x,x) ≤ N on I.
  - Multisets follow by Proposition 2.8 with the fixed weight 1_{3I}.
  - Remark 2.3 with m = M = 1 gives max{1, N^{1/2}} = N^{1/2}.

### 1.4 Theorem F and (7.12), for ε = ½

- s_* = 0.628539361, δ = 0.551285598, a(δ) = 2.889908851, s₁ = 0.814269681, s₂ = 0.907134840, κ₁ = 0.580486768,
  |Ω| = 2.477305440.
- K₂ = 61.25162797, K₃ = 66.63577851, K₄ = 72.01992905.
- **α** = λ_min of (1/π)(I(j−l) − I(j+l+2))_{j,l<m}, with I(k) = ∫_{φ₂}^{π−φ₂} cos kφ dφ:
  - computed by Arb bisection with certified leading minors;
  - cross-checked by mpmath quadrature (`alpha_quad_check.txt`, 15 digits);
  - values: **α₂ = 0.1195803102, α₃ = 0.0141264483**, α₄ = 0.0011780708.
  - The paper's "α ≥ 0.1196, 0.01413" are therefore false as lower bounds. The paper's own scripts agree:
    `hd3_and_sep.txt` certifies α₂ ≥ 0.11958019 and α₃ ≥ 0.014126434, and `consts.txt` gives 0.1195803102 and
    0.0141264483.
- n₀ = 326 942, 27 727 047 and 4 657 117 483 ✓ (paper: 3.27·10⁵, 2.77·10⁷, 4.66·10⁹).
- C for n ≥ n₀ is 62.6472, **649.4918** and 8993.0009. The paper writes "C = 62.65, 649.49, 8993.0", and the proof of
  Theorem G uses "C ≤ 649.49", which is false by 0.0018.
- (n₀ + m)^{1/2} = 571.79, 5265.648 and 68243.08 ✓.
- The logic is correct:
  - inner-product identity, oddness of F, ‖Π(Eh)‖² ≤ 2Σ_{1≤|j|≤n}|F̂(j)|², Bernstein's inequality;
  - integration by parts on each arc;
  - Λs_* ≥ n+m, so Proposition 7.6 applies for every l < m;
  - constants that depend only on (m, ε).

### 1.5 Lemma 7.15 (Lemma A), Lemmas 7.16, 7.17, Proposition 7.19, and uniformity

- **The continued fraction is DLMF (10.10.2)** with ν = μ+1, valid when J_μ(Λ′) ≠ 0. On the real segment J_μ > 0 by
  Lemma 6.9(a).
- **Worpitzky's theorem [LW, pp. 35–36].** If |a_j| ≤ ¼ for all j, then the fraction converges, the approximants lie
  in |w| < ½ and the value lies in |w| ≤ ½. The approximants are analytic, so Montel–Vitali gives analyticity of the
  limit. The tails are again Worpitzky fractions.
- **The polydisc hypothesis.**
  - The worst corner is μ = (1−ρ)μ₀, Λ′ = (θ+ρ)μ₀, where |a₁| → (θ+ρ)²/(4(1−ρ)²).
  - This equals ¼ exactly when ρ = (1−θ)/2, so ρ ≤ (1−θ)/2 is necessary and sufficient uniformly in μ₀.
  - Numerically (`lemma_sanity.txt`) the corner gives |a₁| = 0.2499991 at ρ = 0.1373, and 0.284 > ¼ at a larger ρ.
  - The paper states the hypothesis and uses ρ = (1−θ)/3 ✓.
- **Lemma 7.15(b)** holds at every point where all |a_j| ≤ ¼, so (d) may be applied at (μ+1, Λ′) ✓. Also
  |Q| ≤ |Λ′|/|μ+1| ≤ (θ+ρ)/(1−ρ) < 1.
- **Lemma 7.15(c): identification of the limit.**
  - The real tails lie in [0, w_*].
  - The recursion a_j(μ+1) = a_{j+1}(μ) holds, and the Bessel ratio satisfies the same recursion.
  - The contraction then forces equality on the real segment, and the identity theorem extends it to the polydisc ✓.
  - Numerically the fraction equals J_{μ+1}/J_μ to 4·10⁻⁴¹ at complex points.
- **Lemma 7.16.**
  - u(μ) = Q(μ)²(2 + u(μ+1)) iterates to τ′ ∈ [1, 1 + c_Δ] ✓, with numerical τ′ ∈ [1.0000048, 1.431].
  - The Cauchy estimate for τ″ is ✓.
- **Lemma 7.17.**
  - Y_j − x₁^j contains only monomials of degree ≤ j−1.
  - Cauchy estimates on discs of radius ρ(ν₀+1)/2 together with Faà di Bruno give (7.18) ✓.
- **Proposition 7.19.**
  - Node spacing ≥ 1.
  - A₀ is unitriangular with entries ≤ binom(j,l)·3^{j−l}, and ‖A₁‖ = O(1/n), so a Neumann series works for n ≥ N(m).
  - Newton's formula is exact, the m-th divided difference of p vanishes, and |γ_{k+1}/γ_k| ≤ (4/3)r < 1.
- **Uniformity.** Every constant depends only on (m, j, l, θ). The bounds are therefore uniform in n and in
  Λ ∈ (0, θ(n+1)], as claimed.
- **Proposition 7.6 for all l ≥ 0 (new in v3).** Lemma 6.6 needs only Λ sin ψ ≥ −p. For p = −n+l+1 this follows from
  the hypothesis for p = −n−l−1, and |U_l| ≤ b₃ on |t| ≤ 1/3 holds for every l ✓.

### 1.6 Theorem H and Theorem H(b) (Corollary 4′): the cluster swap

- **(a)** 1.17(n+1) ≥ 1.5(n+m)/√2 holds iff n ≥ 9.700584m − 10.700584 (Arb).
  - For n ≥ max{N(m), 10m}, the below regime uses Proposition 7.19 and the above regime uses Theorem F with ε = ½.
  - The finitely many remaining n use Lemma 7.1(b).
- **(b)** Ξ_{m,n,−D} = Ξ_{n,m,D} − D, and Lemma 2.5(i), (ii) transfer good pairs. Multiplication by a unimodular
  exponential preserves orthonormality, sup norms and the weight. So Ξ_{n,m,D} has a C(min(n,m))-good pair, which is at
  most C̃(min(n,m)) ✓. No reflection x ↦ 1−x is needed.

### 1.7 Citations

| Citation | Finding |
|---|---|
| DLMF (10.10.2) | exactly the continued fraction used ✓ |
| Worpitzky [LW, pp. 35–36] | statement as used ✓ |
| Landau [La2, Theorem 2] | read in the text of [La2]. For real ν and real x ≠ 0 with J_{ν+1}(x) ≠ 0, ∂_ν[xJ_ν(x)/J_{ν+1}(x)] ≥ 2. Remark 7.10's consequence (J_{ν+1}(x)/J_ν(x) decreases in ν where it is positive) is correct ✓ |
| Muldoon [Mu] in Remark 7.10 | stated correctly (J_ν(ν)/J_{ν+1}(ν): equal order and argument; quoted from [La2, §2]) ✓ |
| Muldoon [Mu] in §1.4 | **still cited for the monotonicity of J_{ν+1}(x)/J_ν(x) in ν at fixed x, which is the error M3 introduced (R3)** |
| Sonin [Sz, §7.31] | the paper's E_ν = u′² + Q_νu² is Q_ν times Szegő's f; correct, and "a variant of" would be more precise (O5) |
| [NOT, (9)] for (1.1) | exact; the constant 1 is proved there (section 1.3) ✓ |

### 1.8 Scope

- **Blind-only constants.**
  - Two passages present these constants as established without saying they are unaudited and not proved here:
    §1.5 ("it proved … 177 …, 10.72 …, T_i ≤ 2.62, 13.39, 18.57, Theorem G with the constant 2190") and the paragraph
    after the proof of Theorem G ("An independent proof … gives …").
  - Each matches `blind_reconstruction_D.md`: 177, 10.72 for ε ≥ 0.6541, T_i ≤ 2.619, 13.389, 18.565, 2190 with
    n₁ = 25168, and the finding ρ ≤ (1−θ)/2.
  - None was checked by an audit (STATUS, flagged item 3) → R4.
  - The version-2 sentences on 2.86 are in the same position; R4a covers them, and O1 gives optional local edits.
- **Numerical claims stated as conclusions.**
  - §8, "Cancellation is needed": the ℓ¹ growth "roughly like n^{1/2}" rests on n = m = 32 and 64 only, with doubling
    factors 1.29 and 1.38.
  - The conclusion "a proof … must use cancellation" is drawn from one particular basis.
  - Remark 7.20(c), "cannot be uniform in m", and §8, "degrades exponentially in m", rest on m = 2, 4, 8.
  - → R5.
  - "Slow growth for m = n" is correctly labelled as evidence ("Numerical evidence for m = n", "consistent with growth
    like c log n; the data neither support nor refute a uniform bound"), and so are the abstract ("numerical evidence of
    slow growth") and Table 1.
- **Open problem.**
  - Problem 3, its sufficiency (by (7.2) and Lemma 7.1(a)), "not known to be necessary", the kernel condition and its
    proof for m ≍ n, and the closing list of open questions are accurate. I recomputed 9.4835 ≤ 9.49 and
    51.666 ≤ 51.7; w_a = 0.316339 and 0.358427.
  - One sentence is not accurate: "By Theorem H(b) the essential case is m ≍ n". H(b) leaves every regime with
    min(n,m) → ∞ open, for example m ≈ n^{1/2}, and §1.3 says this correctly ("can fail, if at all, only when both
    clusters are large") → R7.
- **Pass numbering.**
  - The paper says "three passes" and calls the two-cluster round "the third pass".
  - In `AUDIT.md` that round is the fourth pass, with sections "Fourth pass" and "Coordinator's verdict, fourth pass";
    the third pass (constructor C) was never audited.
  - The `code/` docstrings label the new scripts "Constructor D" and "Hostile audit D".
  - STATUS (flagged item 7) records the mismatch, but the paper does not resolve it → R6.
- **Numerical remark with a wrong number.**
  - §1.3 ("bounded on I by 1.69 … good-pair constants at most 1.50") and Remark 7.20(b) leave out the Chebyshev block.
  - By (7.2), C ≥ b_{1.24}(m_{1.24}M_{1.24})^{1/4} = 1.502755 for every n.
  - `cheb_block_sup.txt` shows that the Chebyshev block alone reaches 1.691188 on I for every n ≥ 128.
  - The constructor's summary said "at most 1.51", and version 2 said "1.503" (Remark 6.10(a)) → R8.

### 1.9 Scripts (`code/`) and build

- **New v3 scripts, run from a /tmp copy** (`code/` itself untouched; Python 3.12, python-flint, mpmath):
  - `consts`, `m2_checks`, `hd3_and_sep`, `worpitzky_check`, `lemma_z_check`, `energy_m3_probe`, `dual_gram` and
    `bessel_checks`: every `.txt` output is byte-identical to the shipped one (runtimes 0–20 s).
  - The three parametrised scripts were run on subsets with the parameters in their output headers:
    - `equal_l1` (L = 1.24 and L = 3, all shipped cases);
    - `fixed_m_scan` (L = 3: m ∈ {2,3,4,8}, n ∈ {32,128,512}, D/n ∈ {1.17, 6}; L = 1.24: m ∈ {2,4,8}, n = 512, D/n = 0.25);
    - `equal_kernel` (L = 3, n = m ∈ {16,32,48,64}, D/n = 1.5).
  - All 41 fresh lines equal shipped lines apart from the timing column.
- **Version 1 and 2 scripts.**
  - `check_separated`, `check_ap_construction`, `check_clusters`, `check_one_point` (568 s here under load) and
    `two_cluster_evidence` (622 s) give output identical to the shipped files apart from the timing column and the
    total-time line.
  - `two_cluster_semicircle.py` (305 s with 6 workers; unchanged since version 2) was not rerun.
- **Where the paper's decimals come from.**
  - Both `consts.txt` and `hd3_and_sep.txt` print the correct α and C = 649.492. The errors of R1 and R2 come from
    rounding when the values were transcribed.
  - Every numerical value I checked in Remarks 7.10 and 7.20 and in §8 matches the outputs:
    - Remark 7.10: 0.999036, 0.997291, 1.4520292;
    - Remark 7.20(a): 0.560/2.054, 0.289, 1.168, −0.156753, 1.44705, |a₁| ≤ 0.197, 0.68, 10⁻³¹;
    - Remark 7.20(b): λ_min 0.72, 0.48, 0.27, 0.0070 and 0.998, 0.994, 0.989, 0.94 (the n = 512 rows);
    - §8: kernel ranges [0.606, 0.785] and [1.326, 1.505]; Gram–Schmidt 1.60/1.98/2.08/2.14/2.74; Löwdin 1.56–1.92;
      λ_min ≈ 2.7·10⁻³⁶; window values 1.69 (1.693, see O3), 1.887, 2.186; the energy probe 0.66 and 1.15.
- **Formalities.**
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` ✓.
  - pdfinfo: Author "Curated by Paata Ivanisvili", Creator and Producer empty ✓.
  - The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." ✓.
  - A search of `main.tex`, `code/` and STATUS for company, product and model names and e-mail addresses finds only
    that line ✓.
- **Clean build** (/tmp/audit2_v3_build, four pdflatex passes, TeX Live 2023):
  - 28 pages; no LaTeX warnings, undefined references or multiply defined labels;
  - two overfull boxes, 2.05 pt and 2.10 pt, as STATUS says;
  - the pdftotext output is identical to that of the shipped `main.pdf`.
  - With R1–R8 applied (/tmp/audit2_v3_fixed, `code_audit2_v3/apply_required_fixes.py`) the build is equally clean:
    28 pages, no warnings, the same two boxes.

## 2. Required fixes

Each old text occurs exactly once in `main.tex` (checked with exact string counts). The new texts were test-built.

### R1. Theorem F constants (§7.5, paragraph after (7.12), p. 20)

The certified values are α₂ = 0.1195803, α₃ = 0.0141264 and C(n ≥ n₀) = 62.6472, 649.4918, 8993.0009.

Old (two texts in the same paragraph):
```latex
$\alpha\ge0.1196$, $0.01413$, $0.001178$ (certified by Sylvester's criterion)
```
```latex
for $n\ge n_0$ the proof gives $C=62.65$, $649.49$, $8993.0$
```
New:
```latex
$\alpha\ge0.11958$, $0.014126$, $0.001178$ (certified by Sylvester's criterion)
```
```latex
for $n\ge n_0$ the proof gives $C\le62.65$, $649.50$, $8993.01$
```

### R2. Proof of Theorem G (§7.6)

Old:
```latex
the proof of Theorem~\ref{thm:F} with $\varepsilon=\frac12$ gives $C\le649.49$
```
New:
```latex
the proof of Theorem~\ref{thm:F} with $\varepsilon=\frac12$ gives $C\le649.5$
```

### R3. Credits: remove Muldoon from the fixed-argument monotonicity (§1.4, third paragraph)

Muldoon's theorem concerns J_ν(ν)/J_{ν+1}(ν). Remark 7.10, which this sentence points to, already says so.

Old:
```latex
is known (Muldoon \cite{Mu}, Landau \cite[Theorem~2]{La2}; Remark~\ref{rem:monotone})
```
New:
```latex
is known (Landau \cite[Theorem~2]{La2}; Remark~\ref{rem:monotone})
```

### R4. Label the reconstruction-only constants as unaudited and unproved

(a) §1.5, end of the paragraph.

Old:
```latex
The constants $8.88$ and $5266$ were checked by the audit only.
```
New:
```latex
The constants $8.88$ and $5266$ were checked by the audit only. The constants that only a reconstruction obtained, namely $2.86$ and the sharper bound after Lemma~\ref{lem:JA} (second pass), and $177$, $10.72$, $T_i\le2.62,\ 13.39,\ 18.57$ and $2190$ (fourth pass), were not checked by the adversarial audits, and their proofs are not given here; we quote them without proof, and nothing in this paper depends on them.
```
(If R6 is not adopted, write "(third pass)" instead of "(fourth pass)".)

(b) The paragraph after the proof of Theorem G.

Old:
```latex
An independent proof (Section~\ref{subsec:verification}) gives $T_i\le2.62,\ 13.39,\ 18.57$ and the constant $2190$.
```
New:
```latex
The blind reconstruction (Section~\ref{subsec:verification}) reports the smaller bounds $T_i\le2.62,\ 13.39,\ 18.57$ and the constant $2190$; these were not audited and are not proved here.
```

### R5. State the numerical conclusions as evidence

(a) §8, paragraph "Cancellation is needed": heading.

Old:
```latex
\emph{Cancellation is needed.} Write the degree-order
```
New:
```latex
\emph{Cancellation appears to be needed} (numerical evidence). Write the degree-order
```

(b) Same paragraph.

Old:
```latex
grow with $n$, roughly like $n^{1/2}$ in the range computed: from $3.75$ to $4.85$
```
New:
```latex
grow with $n$ in the cases computed: from $3.75$ to $4.85$
```

(c) Same paragraph. The factors are 4.850/3.753 = 1.292 and 10.943/7.921 = 1.382.

Old:
```latex
as $n=m$ goes from $32$ to $64$ (\texttt{equal\_l1.py})
```
New:
```latex
as $n=m$ goes from $32$ to $64$, that is, by the factors $1.29$ and $1.38$, against $2^{1/2}=1.41$ for growth like $n^{1/2}$ (only these two values of $n$ were computed; \texttt{equal\_l1.py})
```

(d) Same paragraph. The numerics concern one basis and two values of n; they do not show that every proof must use
cancellation.

Old:
```latex
So $b_L\sum_k|Q_{kj}|$, the quantity behind Lemma~\ref{lem:criteria}(b) and every bound through absolute values of coefficients, is off by a factor that grows with $n$, and a proof for $m\asymp n$ must use cancellation in $\sum_kQ_{kj}U_k(t)$,
```
New:
```latex
So, in the computed cases, $b_L\sum_k|Q_{kj}|$, the quantity behind Lemma~\ref{lem:criteria}(b) and every bound through absolute values of the coefficients of this basis, is off by a factor that grows with $n$. This suggests that a proof for $m\asymp n$ has to use cancellation in $\sum_kQ_{kj}U_k(t)$,
```
The rest of the sentence ("for instance by writing the basis vectors as … in Proposition~\ref{prop:remainders}.") stays
unchanged.

(e) §8, paragraph "Two large clusters: what is missing".

Old:
```latex
through a quantity that degrades exponentially in $m$:
```
New:
```latex
through a quantity that, numerically, degrades exponentially in $m$:
```

(f) Remark 7.20(c). The claim rests on m = 2, 4, 8.

Old:
```latex
So the method of Proposition~\ref{prop:HDm} cannot be uniform in $m$, and neither can the bound through $\lambda_{\min}(G)$ above the switching point.
```
New:
```latex
This suggests that the method of Proposition~\ref{prop:HDm} cannot be made uniform in $m$, and neither can the bound through $\lambda_{\min}(G)$ above the switching point.
```

### R6. Pass numbering consistent with `AUDIT.md` and `code/` (§1.5)

Old:
```latex
The results were checked in three passes, each consisting of an adversarial audit, which tried to break the statements and their proofs, and an independent blind reconstruction, which proved the statements without access to the proofs.
```
New:
```latex
The results come from four passes. Nothing from the third pass is used; each of the other three was checked by an adversarial audit, which tried to break the statements and their proofs, and by an independent blind reconstruction, which proved the statements without access to the proofs.
```
Old:
```latex
In the third pass, for Section~\ref{sec:twoclusters},
```
New:
```latex
In the fourth pass, for Section~\ref{sec:twoclusters},
```

### R7. The essential open case (§8, first sentence of "Two large clusters: what is missing")

Old:
```latex
By Theorem~\ref{thm:H}(b) the essential case is $m\asymp n$.
```
New:
```latex
By Theorem~\ref{thm:H}(b) the essential case is that of two large clusters, $\min(n,m)\to\infty$; Problem~\ref{prob:two} is the case $m=n$.
```

### R8. Good-pair constants of the computed bases: 1.503, not 1.50 (§1.3 and Remark 7.20(b))

By (7.2) the Chebyshev block enters with b_{1.24}, so C ≥ b_{1.24}(m_{1.24}M_{1.24})^{1/4} = 1.502755. Numerically,
the block reaches 1.691188 on I for every n ≥ 128 (`code_audit2_v3/cheb_block_sup.txt`). The value 1.686 is the
maximum over the second blocks only.

(a) §1.3, last sentence of the paragraph after Theorem H.

Old:
```latex
numerically the bases of the proofs are bounded on $I$ by $1.69$ for all computed $m\le8$, giving good-pair constants at most $1.50$ (Remark~\ref{rem:fixedm})
```
New:
```latex
numerically, for all computed $m\le8$, the second blocks of the bases of the proofs are bounded on $I$ by $1.69$ and the Chebyshev block by $b_{1.24}=1.6912$, giving good-pair constants at most $1.503$ (Remark~\ref{rem:fixedm})
```

(b) Remark 7.20(b).

Old:
```latex
The largest supremum on $I$ is $1.686$, below $b_{1.24}=1.691$; the corresponding good-pair constants are at most $1.50$.
```
New:
```latex
The largest supremum on $I$ of these functions is $1.686$, below $b_{1.24}=1.691$; since the Chebyshev block reaches $1.6912$ on $I$ for $n\ge128$, the corresponding good-pair constants are at most $b_{1.24}(m_{1.24}M_{1.24})^{1/4}<1.503$.
```

## 3. Optional suggestions (not required)

- **O1. Version-2 sentences on 2.86.** Mark them locally as unaudited, in line with R4a:
  - §1.3: `an independent proof gives $2.86$,` → `an independent, unaudited proof gives $2.86$,`;
  - Remark 6.10(a): `An independent proof gives $C=2.86$.` → `An independent, unaudited proof gives $C=2.86$.`;
  - after Lemma 6.6: `An independent proof, which deforms the segment` → `An independent, unaudited proof, which deforms the segment`.
- **O2. Remark 7.10, "So c′, c″ and c_Δ cannot be improved."**
  - As written this rests on numerics (ratios 0.999036 and 0.997291).
  - It is in fact provable. Put s = (1−θ²)^{1/2}. Then β = θ/r = 1+s and c′ = 1/(s(1+s)) = f′(θ), where
    f(s) = (1−(1−s²)^{1/2})/s is the Debye limit of J_{ν+1}(sν)/J_ν(sν).
  - Adding this one-line reason would justify "attained asymptotically" in §1.4.
- **O3. §8, window values.**
  - For n = m = 32 the largest value in the window is 1.693 (L = 1.24, D/n = 1.8).
  - The L = 1.24 grid stops at D/n = 1.8 for n = 32.
  - Suggested wording: "at most about 1.69".
- **O4. §8, "so a solution of Problem 3 must use the structure of V"** rests on "we know of no general theorem".
  Suggested wording: "will presumably have to use".
- **O5. Lemma 7.11.** Say that it is "a variant of" Sonin's argument [Sz, §7.31]: E_ν = Q_ν·f with Szegő's
  f = u² + u′²/Q_ν. The energy-probe sentence after Theorem G could also say "about 0.66 (n ≤ 512)", since the Sonin
  bound at Λ = 2.2(n+1) increases with n (0.637, 0.655, 0.660 for n = 32, 128, 512).
- **O6. `code/` docstrings.**
  - They use internal labels ("Constructor D", "Hostile audit D", "Lemma H/R1/E/A/T/Z", "Theorem 1–4") and refer to
    `constructor_D.md`, which does not ship with the paper.
  - A one-line map to the paper's numbering in each new docstring would help readers; it would not change the outputs.
- **O7. §1.4, Theorem C sentence** (unchanged from version 2): "the open case of Problem 2 concerns gaps of order n_*".
  No uniform constant is known for any distance below 4.6n², so "concerns in particular gaps of order n_*" would be
  more exact.
- **O8. Theorem E display.** "9.985932·0.888579 < 8.8733" multiplies by a rounded-down factor (the true value is
  0.88857932). The inequality is certified by `consts.py`, but writing 0.888580 keeps the displayed chain monotone.

## 4. Files in `code_audit2_v3/`

| File | Content |
|---|---|
| `verify_constants.py` / `.txt` | Arb (256 bits) recomputation of every constant of §7, written independently of `code/`: weights; a(δ); the below-switch constants; T₀, T₁ (closed form and direct sum); Theorem E above and below the switch; Proposition 7.14 tails; Theorem F for ε = ½ (α by certified bisection, n₀, C); the threshold n ≥ 19; the Theorem H slope and intercept; the §8 kernel constants. `[FAIL]` lines mark the displayed decimals that are false as bounds (α₂ ≥ 0.1196, α₃ ≥ 0.01413, 649.49), and display-rounding checks (0.888579, 4.281983, 11.838098) that are harmless |
| `alpha_quad_check.py` / `.txt` | α for m = 2, 3, 4 by mpmath quadrature of the Gram entries (15 digits) |
| `lemma_sanity.py` / `.txt` | mpmath checks of Lemmas 7.4, 7.9, 7.13, 7.15 (both ρ; worst corner), 7.16, and the actual tails and λ_min for Theorem E and Proposition 7.14 |
| `cheb_block_sup.py` / `.txt` | sup on I of the Chebyshev block for L = 1.24 and n ≤ 2048, and the resulting good-pair constant (R8) |
| `apply_required_fixes.py` | applies R1–R8 (17 replacements) to a copy of `main.tex`; used for the test build in /tmp |

The reruns of `code/` were done in /tmp/code_run (a copy). Their outputs were compared with the shipped files and are
not stored here.

## Confirmation round (version 3, revision 1)

- Audited: `main.tex` md5 65bc3400fdda55a6ec4150aed4f8e71e and `main.pdf` md5 ae906f60d5a5ea67629b70db9efb15ad
  (29 pp.; commit 00ee32c3; the PDF is in the working tree). I verified both md5s.
- I read the whole diff of `main.tex` from 74cba5c2 to 00ee32c3 (54 lines) and checked every changed sentence, including
  the fixes merged from `AUDIT_paper_1_v3.md`.
- New scripts: `confirm_v3r1.py`, `confirm_v3r1_outputs.py` and `confirm_v3r1_meanq.py`, with their `.txt` outputs, in
  `code_audit2_v3/`. All three end with "ALL OK" or match the paper. `code/` was not modified.
- I made no git writes and did not edit `main.tex`.

### Verdict: **PASS**

All eight required fixes of this report are in place. The new proof of the constant-1 form of (BE) is correct, and every
use of (BE) is covered. The other merged changes introduce no error. The build is clean and the formalities hold. No
fix remains.

### C1. The required fixes R1–R8

| Fix | Where | Status |
|---|---|---|
| R1 | Theorem F paragraph after (7.12) | ✓ `$\alpha\ge0.11958$, $0.014126$, $0.001178$` and `$C\le62.65$, $649.50$, $8993.01$`. Certified: α₂ = 0.1195803102, α₃ = 0.0141264483, α₄ = 0.0011780708; with the factor 0.641949 the proof gives C = 62.64718, 649.49207, 8993.00417. |
| R2 | proof of Theorem G | ✓ `$C\le649.50$` (649.49207). |
| R3 | §1.4 | ✓ Muldoon is no longer credited for the fixed-argument monotonicity. The new wording, "it follows from a theorem of Landau [La2, Theorem 2] (Remark 7.10); Muldoon [Mu] proved a related monotonicity for equal order and argument", agrees with the statement of Muldoon's theorem in Remark 7.10. |
| R4 | §1.5 and after Theorem G | ✓ 2.86, the sharper bound after Lemma 6.6, 177, 10.72, T_i ≤ 2.62, 13.39, 18.57 and 2190 are listed as not audited, not proved here and not claimed, and nothing depends on them. O1 is also adopted (§1.3, after Lemma 6.6, Remark 6.10(a)). |
| R5 | §8 and Remark 7.20(c) | ✓ All six places are now stated as evidence, with more hedging than I asked for ("were computed only for n = 32 and n = 64", "does not determine a rate", "if this persists", "the evidence is m ≤ 8"). |
| R6 | §1.5 | ✓ "four passes. The third pass was not audited, and nothing from it is used here", and "In the fourth pass". |
| R7 | §1.3, §8 (twice) | ✓ The essential open case is min(n,m) → ∞, and Problem 2 is the case m = n. |
| R8 | §1.3 and Remark 7.20(b) | ✓ "the Chebyshev block by b_{1.24} < 1.6912, giving good-pair constants below 1.503", and "b_{1.24}(m_{1.24}M_{1.24})^{1/4} < 1.503" (true value 1.502755). |

The writer's deviations from my wording are all correct:

- **R8b.** My text "reaches 1.6912 on I for n ≥ 128" was inaccurate, because the supremum is 1.691188 (`cheb_block_sup.txt`).
  The revision's "comes close to b_{1.24} (its supremum on I exceeds 1.6911 for n ≥ 128)" is right.
- **Recomputed ranges.** I recomputed both with more digits (`confirm_v3r1_meanq.txt`):
  - the growth factors from n = 32 to n = 64 are 1.29224–1.39076, matching "between 1.292 and 1.391";
  - the means of |Q_{n+j,j}|² are 0.006789–0.152932, matching "between 0.0067 and 0.153".

### C2. The constant-1 form of (BE): Lemma 7.1(b) and its uses

**The statement in [BE].**

- I read the theorem in the authors' preprint of [BE] (T. Erdélyi's web page, `shift_sub.pdf`); the zbMATH review states the same.
- The theorem: if V_n ⊂ C[a,b] is shift invariant of dimension n+1 and p ∈ (0,2], then
  ‖f‖_{L∞[a+δ,b−δ]} ≤ 2^{2/p²}((n+1)/δ)^{1/p}‖f‖_{L_p[a,b]}.
- For p = 2, [a,b] = 3I and δ = |I|, this is (1.1) multiplied by 2^{1/2}.
- The proof in [BE] begins with exactly the constant-1 estimate, its display (3): |f(0)| ≤ (n+1)^{1/2}‖f‖_{L²[−1,1]}. It is
  obtained from an orthonormal basis on [−½,½], a point t₀ with Σ|L_k(t₀)|² ≤ n+1, and a shift.
- So both new sentences on [BE] (after (1.1), and in Lemma 7.1(b)) are accurate, and audit 1's finding is confirmed.
- In the first round I checked the constant-1 inequality through this averaging argument, but I did not compare it with
  the theorem as stated in [BE].

**The proof in Lemma 7.1(b).** It is complete and correct. Step by step:

1. H(Ξ) is N-dimensional and translation invariant. Its nonzero elements are nonzero entire functions, so
   ∫_{−1/2}^{1/2}|v|² is a norm on H(Ξ) and an orthonormal basis (v_k) of H(Ξ) in L²([−½,½]) exists.
2. Σ_k|v_k|² integrates to N over an interval of length 1. So some y₀ ∈ [−½,½] has Σ_k|v_k(y₀)|² ≤ N, and by
   Cauchy–Schwarz, |v(y₀)|² ≤ N∫_{−1/2}^{1/2}|v|².
3. Put w = v(· + x − y₀) ∈ H(Ξ). Then w(y₀) = v(x) and ∫_{−1/2}^{1/2}|w|² = ∫_{x−y₀−1/2}^{x−y₀+1/2}|v|² ≤ ∫_{x−1}^{x+1}|v|²,
   since |y₀| ≤ ½. For x ∈ I, [x−1, x+1] ⊂ [−1, 2] = 3I.
4. The substitution y = a + ℓs maps span{e^{iξ_j y}} onto span{e^{iℓξ_j s}}, which again has N distinct frequencies. This gives
   (1.1) on [a, a+ℓ] with the factor ℓ^{−1/2}.
5. So K_{1_{3I}}(x,x) ≤ N on I, and by (2.1) every orthonormal basis in L²(3I) is bounded by N^{1/2} on I. Multisets
   follow from Proposition 2.8 and Remark 2.3, unchanged from version 3.

**Every use of (1.1).** These are all occurrences of `\eqref{eq:BE}`:

- §1.2(c), a remark;
- the comment after Lemma 2.4, which compares constants and does not use (1.1);
- Remark 2.6;
- Lemma 7.1(b);
- Remark 8.1;
- the kernel bound of §8, whose constants I rechecked (3/(2a·w_a) = 9.4835 and 51.666, against 9.49 and 51.7).

Lemma 7.1(b) is used in three proofs:

- Theorem F, for n < n₀;
- Theorem G, for n = 1 and for n < n₀(3,½);
- Theorem H, for finitely many n.

The proof of Theorem E does not use Lemma 7.1(b): for n = 1 it uses Lemma 7.1(a) and Theorem D. So the new sentence after
Lemma 7.1 is accurate. With the
constant 1, Lemma 7.1(b) gives (n+m)^{1/2}, and Theorem G's constant stands: (27727047 + 3)^{1/2} = 5265.648 < 5266.

### C3. The other merged changes

**Decimals of §7** (`confirm_v3r1.txt`, Arb at 256 bits). Every changed decimal is a valid bound:

- r < 0.4296560 and β = 1.6883275…;
- c′ < 0.8604946, c_Δ < 0.4527967, c″ < 3.066300, a₋ < 0.1607058 and η̄ < 0.580353;
- T₀ < 1.788172, T₁ < 4.204938 and B_V < 9.985932; also 9.985932·0.888580 < 8.8733;
- λ_max(A) < 4.701780, and the chain 4/(3·1.755) < 0.759735 < 0.764947 < sin(φ₀−0.36) (the last value is 0.7649472);
- b₃(1+a(0.36)) < 4.281984, 2^{1/2}·4.281984·0.261671^{−1/2} = 11.838106 < 11.83811, and 11.83811·0.641949 < 7.5995;
- δ = 0.55128…, a(δ) < 2.890, and K_m < 61.252, 66.636, 72.020;
- (n₀+m)^{1/2} < 571.8, 5265.7, 68243.1, each the maximum in (7.12);
- B_V < 231.03 and C ≤ 205.29 (Theorem G).

**The integers n₀.**

- The revision now prints n₀ = 326942, 27727047, 4657117483, defined with the exact α.
- I bracketed each α from both sides, to width below 10⁻⁴⁰: a Sylvester lower bound and a Rayleigh-quotient upper bound.
- The quantity 4s_*²K_m²|Ω|/(πα²) is then 326941.879, 27727046.935 and 4657117482.862, so the three ceilings are
  certified.

**Numerical remarks** (`confirm_v3r1_outputs.txt`, parsed from the shipped `code/` outputs). Every changed statement
matches:

- Remark 7.10: 0.999036, 0.997291 and 1.4520292. The "0.3%" margins are 0.10%, 0.27% and 0.17%.
- Remark 7.20(a):
  - tails 0.56045 and 2.05449;
  - ‖X‖² ≤ 0.288903 and sup|r_l| ≤ 1.16815;
  - −0.156753 and 1.4470537;
  - 0.19666 and 0.67892 (`bessel_checks.txt`), and 0.19571 and 0.67793 (`worpitzky_check.txt`).
- Remark 7.20(b), (c):
  - the grids are as described;
  - the largest supremum is 1.6861;
  - all eight λ_min ranges hold over n ∈ {32, 128, 512};
  - the head-domination ratios are 2.139, 11.62 and 349.0.
- Energy probe after Theorem G: at most 0.6600 for Λ ≥ 2.2(n+1), increasing in n, and between 1.0109 and 1.1548 at the
  switching point.
- §8:
  - the five cases, with factors as in C1;
  - W_{1.24}: 1.677–1.691 for D/n ≤ 1.65, the turning point D/n = 1.613 included;
  - the window values 1.693, 1.887 and 2.186, on the grids described (step 0.05 for n = 64).

**Wording changes** are correct:

- "a variant of" Sonin's argument, with E = Q_ν·(u² + u′²/Q_ν), and E′ = Q_ν′u² rechecked;
- "numerically close to optimal (Remark 7.10)";
- "concerns in particular gaps of order n_*";
- "for example m ≍ log n, or m ≍ n", which is consistent with Theorem H(b);
- §1.3: 5266 "comes from the threshold of Theorem F and Lemma 7.1(b) below it".

### C4. Build and formalities

- **Clean build.** /tmp/audit2_v3r1_build, four pdflatex passes:
  - 29 pages, no errors, no LaTeX warnings, and no undefined or multiply defined references;
  - the two known overfull boxes, 2.05 pt and 2.10 pt;
  - one new notice, "Underfull \vbox (badness 10000) has occurred while \output is active", on page 27. It has no visible
    effect: I rendered and inspected the page.
  - The pdftotext output is identical to that of the shipped `main.pdf`.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` ✓.
  pdfinfo gives the same Author, with Creator and Producer empty.
- **Acknowledgment.** Exactly "This work was done with Grok Bot and Cursor agents." ✓
- **Company names.** A scan of `main.tex` for company, product and model names and e-mail addresses finds only "an AI assistant" and
  "an AI assistant", both in the acknowledgment line ✓.

### C5. Optional (not required)

- **The n₀ citation.** The Theorem F paragraph cites `consts.py` and `hd3_and_sep.py` for n₀ = 326942, 27727047,
  4657117483.
  - `consts.txt` prints 326941.88, 27727046.94 and 4.657117483·10⁹, whose ceilings these are.
  - `hd3_and_sep.txt` prints the slightly larger admissible values 3.26943·10⁵, 2.77271·10⁷ and 4.65713·10⁹, because it
    uses cruder lower bounds for α.
  - Citing `consts.py` alone for the integers would avoid the apparent mismatch.
