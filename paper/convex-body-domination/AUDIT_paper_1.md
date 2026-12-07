**Status (2026-12-07 17:50 UTC): RE-REVIEW (round 2) COMPLETE — PASS. RR1 applied correctly; no remaining required
changes (see the last section). Round 1 (17:45 UTC): one required change, RR1. Original audit (17:25 UTC): PASS WITH
MINOR REVISIONS; items 1–7: six VALID, item 4 VALID WITH FIXES; R1, R2 required, O1–O8 optional.**

# Paper audit 1 — `paper/convex-body-domination/main.tex` (md5 9911f92f6b88ab04ee54203afcdc9e80), `main.pdf` (md5 39a9db92ba5c6c4783e2c431ae9208ff)

Auditor: paper auditor 1 (independent of auditor 2). Scratch in `/tmp/cbdp_audit1/`; own check code in `code_audit1/`.
The md5 sums above agree with `STATUS.md`.

## Duty 1 — Blind checks of items 1–7 of "Statements beyond the verified list"

Procedure: for each item I read the statement (and the definitions it depends on), derived it on paper, and only then read the
paper's proof. Caveat on blindness: the text of Remarks 4.11 and 4.12 came into view in the same screen as Remark 4.10, before
I had written down my derivations for items 4 and 5; the derivations below are nevertheless my own (they use different
intermediate steps where noted).

### Item 1 — Remark 3.2 (factor in Lemma 3.1 at least √m). **VALID**
Own derivation: K = Euclidean unit ball of ℝ^m, g = (r_1,…,r_m) Rademacher on Q = [0,1). Then h_K(g) = |g| ≡ √m, and
K·⟨⟨g⟩⟩_Q = sup_{|θ|≤1} ⟨|θ·g|⟩_Q ≤ sup ⟨|θ·g|²⟩^{1/2} = 1 (equality at θ = e_1). Ratio exactly √m. (Variant: K = [−1,1]^m gives
m/E|r_1+…+r_m| ~ √(πm/2), also ≥ √m.) The paper's remark is the same example, and it correctly adds that the best factor in
Proposition 1.5(2) is unknown (F1 respected). Cosmetic: the example is in d = 1; for general d use r_j(x_1) (O6).

### Item 2 — Lemma 4.9, written proof of Σ_j κ(j) = Σ_m ψ(m) and |κ(±1)| ≤ 1/2. **VALID**
Own derivation (space side): ∫(Hf_k)g_k = s_k Σ_{a,b<N} κ(b−a), κ(j) = ⟨Hw, v(·−j)⟩; κ(j) decays like |j|^{−3} (double
integration by parts with primitives W, V of w, v, ∫W = ∫V = 1/8, giving the same bound 1/(32π(|j|−1)³)); Φ(x) = ⟨Hw,v(·−x)⟩
has Φ̂ = −i sgn·ŵ·conj(v̂) = ψ; Poisson summation; ŵ(ξ) = (1−e^{−πiξ})(1−e^{−πiξ/2})/(2πiξ), v̂ = e^{−πiξ/2}ŵ, so
ψ(m) = sgn(m)χ_4(m)·2/(π²m²) for odd m and 0 for even m, Σψ(m) = 4G/π². Error = −Σ_m min(1, s|m|)κ(m), bounded by
s_k(1 + (ζ(2)+ζ(3))/(16π)) = 1.05664 s_k.
Comparison: the paper does the periodization on the frequency side (Ψ = Σψ(·+m), Fourier coefficients κ(j), absolutely
summable, uniform convergence, evaluate at 0) — equivalent and correctly justified: ψ is continuous (ŵ continuous, ŵ(0) = 0),
|ψ(ξ)| = |ŵ(ξ)|² ≤ 4/(π²ξ²), Σ|κ(j)| < ∞ from the decay bound. The Δ(x,y) mixed-difference argument is correct
(|∂_x∂_y (x−y)^{−1}| = 2|x−y|^{−3}, the rectangle between (x,y) and (j+½,½) stays in [j,j+1]×[0,1], where |x−y| ≥ |j|−1;
∫|w||y−½| = ∫|v||x−½| = 1/8 checked: 3/32+1/32 and 1/32+3/32). |κ(±1)| ≤ ‖w‖₂‖v‖₂ = 1/2 (Cauchy–Schwarz, H unitary).
Values at integers, the sign pattern of −i sgn(m) i^m, the boundary count (at most j pairs with b−a = ±j, none with b = a)
and 1 + (ζ(2)+ζ(3))/(16π) = 1.0566 < 1.06, 1.06/7 = 0.151 ≤ 0.16, c_H = 0.37122 ≥ 0.37: all correct.

### Item 3 — Remark 4.10 (scalar sparse bounds for S and H with absolute constants). **VALID**
Own derivation: S = Σ_K T_K, kernel h_{K+}(x)h_{K−}(y) + h_{K−}(x)h_{K+}(y): supported on K×K, constant on products of
grandchildren (Haar functions of the children are constant on grandchildren), sup norm 2/|K| (the two terms have disjoint
supports), T_K1_K = T_K^*1_K = 0, L²-bounded. So ½S is a (non-generalized) big Haar shift of complexity r = 1 in the sense of
[NPTV, §3.3] (checked in `data/src/P114/main.tex`, lines 1082–1096: kernels constant on R×S, R,S ∈ ch^{r+1}Q, ‖K_Q‖_∞ ≤ |Q|^{−1}),
splitting by parity of the generation gives two 1-separated ones [NPTV, Def. 3.6] (each L²-bounded, norm ≤ ½, since the T_K
act on mutually orthogonal two-dimensional Haar blocks), [NPTV, Thm. 3.7] with N = d = 1 and fixed ε gives classical
ε-sparse dyadic families (hence (1−ε)-sparse in the weak sense), the union is Carleson with the sum of the constants and hence
sparse by [LN, Lemma 6.3] (as also quoted in NPTV, line 550), and |Su| ≤ 2(|T^0u| + |T^1u|) ≤ 4C Σ_{S_0∪S_1}. H: Theorem 1.8
with n = 1 (absolute constants by item 6) or [NPTV, Thm. 3.4]. (PW_1) ⇒ (F^{r,s}_1) with the same (C,η) by Hölder.
The paper's remark contains exactly these steps. Optional: mention that the two parity parts are L²-bounded (part of NPTV's
definition of a generalized big Haar shift) (O7).

### Item 4 — Remark 4.11 (general lower-bound principle; S pattern gives pairing 0 for H). **VALID WITH FIXES**
Own check of the principle: I listed every property of f_k, g_k used in Lemmas 4.2–4.7 and Prop. 4.7. Besides (S1)–(S4) the
proofs use that **f_k and g_k vanish outside [0,1)** (Lemma 4.5, and through it the cases I ⊄ [0,1) and x ∉ [0,1)
of Prop. 4.7). This is part of the
definition of the test functions ("vanishing outside [0,1)") but is not among (S1)–(S4), which only constrain the functions on
[0,1) (S1, S3, S4) or on cells (S2). Without it the principle is false as stated. Explicit counterexample: let
Tu = (∫_1^2 u)·1_{[1,2)}. For all f, g one has |Λ_T(f,g)| = |⟨f⟩_I·⟨g⟩_I| ≤ |I|·⟨⟨f⟩⟩_I·⟨⟨g⟩⟩_I with I = [1,2), and
Tf ∈ ⟨⟨f⟩⟩_I1_I. So γ^{1,1}_n(T) ≤ 1 and γ^pw_n(T) ≤ 1. Now take the paper's patterns on [0,1) and add 1_{[1,2)} to every
f_k and g_k; (S1)–(S4) still hold. Then Σ_k∫(Tf_k)g_k = n, and the principle would give γ^{1,1}_n(T) ≥ n/4.27 > 1 for n ≥ 5.
Fix: see R1 in the verdict. Values in {−1,0,1} on [0,1) follow from (S1), so nothing else is missing.
Second statement: for the S pattern w = 1_{[0,¼)} − 1_{[¼,½)}, v = 1_{[½,¾)} − 1_{[¾,1)} = w(·−½), so v̂(m) = (−1)^m ŵ(m) and
ψ(m) = −i sgn(m)(−1)^m|ŵ(m)|² is odd in m (|ŵ(−m)| = |ŵ(m)| for real w), ψ(0) = 0, |ψ(m)| ≤ 4/(π²m²): the sum vanishes.
The κ-decay and Poisson justification of Lemma 4.9 carry over verbatim (∫|w||y−½| = ∫|v||x−½| = 1/8 again). Correct.

### Item 5 — Remark 4.12 (complex scalars; factor 4; comparison with [LL, Thm. A]). **VALID**
Own derivation: (a) if one family S dominates Tu_1 and Tu_2, then |Tu| ≤ |Tu_1| + |Tu_2| ≤ 2CΣ⟨|u|⟩_Q 1_Q, hence a complex
(1,1) (and by Hölder (r,s)) sparse form bound with constant 2C. Common family: for H, Theorem 1.8 with n = 2 applied to
(u_1,u_2) plus Prop. 1.5(1) with θ = e_1, e_2; for S, the union of the families for u_1 and u_2 (each a union of two parity
families) is dyadic and Carleson, hence sparse. (b) For real f, φ = φ_1 + iφ_2 with |φ_j| ≤ |φ| gives
⟨⟨f⟩⟩^ℂ ⊂ ⟨⟨f⟩⟩ + i⟨⟨f⟩⟩; for k = a+ib, l = c+id, |Σk_jl_j| ≤ |a·c| + |b·d| + |a·d| + |b·c| ≤ 4 K·L (same with conjugation).
So a complex bound with C_n yields a real one with 4C_n, and Theorem 1.6 gives C_n/η_n ≳ n. With LL's fixed sparseness
1/(2·3^d) this shows that the exponent in [LL, Thm. A] cannot be below 1 for r, s ∈ [1,2] (where 1/r + 1/s > 1 is LL's
hypothesis). The paper's remark is the same argument.

### Item 6 — Definition 5.1: H is a Dini CZO with c_K = 1/π, ω(t) = 4t/π. **VALID**
|K(x,y)−K(x',y)| = |x−x'|/(π|x−y||x'−y|) ≤ (2/π)|x−x'|/|x−y|² for |x−x'| ≤ ½|x−y| (since |x'−y| ≥ ½|x−y|); the same for
the second variable; the sum is ≤ (4/π)|x−x'|/|x−y|². ω linear, increasing, subadditive, ‖ω‖_Dini = 2/π. (3) holds (the
p.v. integral is absolutely convergent off the support), ‖H‖ = 1. Also checked (5.1): ω(2a) ≤ 2ω(a) and
ω(a)ln2 ≤ ∫_a^{2a}ω dt/t give Σ_{k≥0}ω(2^{−k−1}) ≤ (2/ln2)‖ω‖_Dini; for H: 4/π ≤ 4/(π ln 2).

### Item 7 — Lemmas 5.2–5.6 (n-independent vector-valued CZ theory, explicit constants). **VALID**
Own derivations, then comparison:
- Lemma 5.2: annuli 2^k r < |x−y| ≤ 2^{k+1}r inside the cube of side 2^{k+2}r; constant 4^dD_ω. Matches.
- Lemma 5.3, weak type of T: dyadic CZ decomposition at height λ; |G| ≤ 2^dλ, ‖G‖₂² ≤ 2^dλ‖F‖₁; Q_i* = 2√d Q_i,
  |x−c_i| ≥ √dℓ_i ≥ 2|y−c_i|; ∫_{|z|≥2ρ}ω(ρ/|z|)|z|^{−d}dz ≤ 2^dv_dD_ω (annuli 2^{k+1}ρ ≤ |z| < 2^{k+2}ρ);
  C_1 = 2^{d+2}‖T‖² + (2√d)^d + 2^{d+2}v_dD_ω. Checked; the only n-dependence would enter through |∫kB| ≤ ∫|k||B| for scalar
  kernels, which is dimension-free. G and B_i are in L^∞_c (all Q_i meet supp F and have bounded size), so (3) applies.
- Cotlar with square-root averaging: I derived the version with Kolmogorov's inequality for T(F1_B); the paper instead picks
  the good set E = {|T(F1_B)| ≤ t_0}, |E| ≥ ½|B'|, t_0 = 2C_1|B'|^{−1}∫_B|F| ≤ 2·4^dC_1v_d^{−1}MF(x) — correct and cleaner.
  c' = 4^dD_ω + 2·4^dC_1v_d^{−1}, c'' = (2^{d+1}v_d^{−1})² verified (|E|^{−1}∫_E ≤ 2|B'|^{−1}∫_{B'},
  |B'|^{−1}∫_{B'} h ≤ 2^dv_d^{−1}Mh(x) via the cube of side ε). The step from "|T_εF(x)| − c'MF(x) ≤ |TF(ξ)| on E" to the
  squared average needs the positive part; implicit but immediate (O8).
- Kolmogorov-type bound: I obtained |{(M|h|^{1/2})² > t}| ≤ 8c_dA/t by the same splitting at |h| = t/4; the paper's
  computation ∫_{|h|>t/4}|h|^{1/2} ≤ 2A t^{−1/2} + 2A t^{−1/2} = 4A t^{−1/2} is correct. C_♮ = 2c_dc' + 16c_dc''C_1.
- Lemma 5.4: own proof with ε = 2√dℓ reproduces C_M = c_K(4√d)^d + 4^dD_ω exactly (size bound c_Kℓ^{−d} on
  {y ∉ 3Q, |x−y| ≤ r} inside the cube of side 2r; smoothness for |x−y| > r with |ξ−x| ≤ √dℓ = r/2). Matches. It holds for
  every x ∈ P, which Lemma 5.6 needs (it is applied at a chosen point x').
- Lemma 5.5: own proof via approximate continuity at Lebesgue points of F and of u = T(F1_{3P}) gives c_1 = 4·3^dC_1
  (bad set of the constant-part ≤ ¼|Q|, the other two o(|Q|)). Matches.
- Lemma 5.6: |E| ≤ 3^d|P|/α + 2(c_dC_M + C_♮)3^d|P|/β = |P|/2^{d+3} + |P|/2^{d+3} = |P|/2^{d+2}; P_j maximal dyadic subcubes
  with |P_j∩E| > 2^{−d−1}|P_j|; P does not qualify; |P_j∖E| ≥ ½|P_j|; Σ|P_j| ≤ 2^{d+1}|E| ≤ ½|P|; off ∪P_j the bound c_1α + β,
  on P_j the bound β via a point x' ∈ P_j∖E. Matches; c_* = c_1α + β correct.
- (Lemma 5.7, not in items 1–7, checked too: B = UAπ_V, T commutes with B, D_P ∈ V by testing θ ⊥ V. Correct. The
  degenerate case V = {0} is not mentioned in the lemma, but both theorem proofs treat m = 0 separately; see duty 2.)

## Duty 2 — Verified core as written
I read §§1–6 line by line against `targets/convex-body-domination/constructor_A.md`, `audit_hostile.md`, `AUDIT.md`
and, for constants, `blind_reconstruction_A.md` / `blind_reconstruction_B.md`. Everything below is correct as written.

- **Proposition 1.5.** (1): support functions of Minkowski sums add, and y ∈ K iff θ·y ≤ h_K(θ) for all θ, so (1.1) for f
  is equivalent to the scalar bounds for all θ·f with the same family. (2): Lemma 3.1 gives ⟨h_K(g)⟩_Q ≤ c_m^{-1}√m·K·⟨⟨g⟩⟩_Q
  ≤ √(π/2)·m·K·⟨⟨g⟩⟩_Q (John position of K, Lemma 2.4(2)); then (PW_n)(C,η) ⇒ (F^{1,1}_n)(√(π/2)nC, η). F1 is respected:
  no sharpness claim, Remark 3.2 gives only √m for Lemma 3.1, and §6.2(4) says that the best factor is unknown.
- **§4 (Theorems 1.6 and 1.7).** (S1)–(S4) hold for both patterns. The splitting into fine, transition and coarse
  indices (Lemma 4.1) is correct, and so are Lemma 4.2 (β_{1,1} = 1/4, β_{r,s} ≤ 1/2 for r,s ≤ 2) and Lemma 4.3 with
  Corollary 4.4 (the fine block: Gram matrices, Schur's test, ρ_L ≤ ρ_3 = 0.88393). Lemma 4.5 (intervals leaving [0,1))
  and Lemma 4.6 (N*) are also correct. The bound ∫N* ≤ 1 + (n/L)(1 + 1/ln 2) and the majorants m_{r,s}, m^pw
  are correct, and the numbers ∫m_{1,1} ≤ 4.27, ∫m_{r,s} ≤ 3.11 + 2.77/(σ−1) and ∫m^pw ≤ 4.07√n are reproduced by
  `code/` (see below).
  - Lemma 4.8 gives Λ_S(f,g) = n/2, and Lemma 4.9 gives Λ_H(f,g) ≥ 0.37n − 0.16 (item 2).
  - The final constants are right:
    - ½/4.27 = 1/8.54 and ½/4.07 = 1/8.14 ≥ 1/8.2;
    - κ_H(n) = 0.37 − 0.16/n ≥ 0.21;
    - (0.37n − 0.16)/4.27 ≥ 0.049n for n ≥ 1;
    - 0.21/4.07 = 0.0516 ≥ 0.051.
  - The blind reconstructions get stronger constants with their own test functions (n/5, 0.122n, √n/5, 0.122√n). These are
    consistent with the paper's weaker, verified ones, and they appear only in Remark 4.13. That remark is titled "Not part
    of our results", says they were not verified, and nothing uses them (item 14 of STATUS confirmed).
- **§5 (Theorems 1.8 and 1.9).** Lemmas 5.2–5.6 are item 7 above. The proofs of the theorems:
  - Lemma 5.7 (change of frame): B = UAπ_V commutes with T, and D_P ∈ V by testing θ ⊥ V. The case V = {0} is excluded in
    both theorem proofs ("if m = 0 … D_P = 0"), so the lemma is used only for m ≥ 1.
  - Theorem 1.8, local step: ⟨|AF|⟩_{3P} = c_m^{-1}M*_V(AK) ≤ c_m^{-1}√m ≤ √(π/2)m (AK ⊂ √m B_V), then
    AD_P ∈ √(π/2)c_*m·B_V ⊂ √(π/2)c_*m·AK (B_V ⊂ AK), and m ≤ n.
  - Theorem 1.8, iteration: generations have measure ≤ 2^{-k}|R|; a.e. x lies in finitely many generations; the sets E_P
    are disjoint with |E_P| ≥ ½|P| = (2·3^d)^{-1}|3P|.
  - Theorem 1.8, globalization: Q_0 together with the 3^d − 1 outer cubes of each 3^{k+1}Q_0 partitions ℝ^d, and each outer
    R satisfies 3R ⊃ 3^kQ_0 ⊃ supp f. Distinct P give distinct 3P, and the E_P are disjoint across different R. Hence
    γ^pw_n ≤ 2·3^d√(π/2)c_*n.
  - Theorem 1.9: D_P·g = AD_P·A^{-*}π_Vg; then Lemma 2.4(3), Lemma 2.1(2) and Lemma 2.8 (duality) give
    c_*c_m^{-2}M_V M*_V ≤ (π/2)c_*mC_0log(m+1), and L ⊂ 3^d⟨⟨g⟩⟩_{3P} gives |P|K·L ≤ |3P|K·⟨⟨g⟩⟩_{3P}.
    - The remainder is bounded by 3^{d/2}‖T‖‖f‖_∞‖g‖_∞2^{-k-1}|R| (Cauchy–Schwarz, and T⊗I_n has the norm of T). The double
      series converges absolutely, and only finitely many R meet supp g.
    - Hence γ^{1,1}_n ≤ 2·3^d·(π/2)C_0c_*n log(n+1) = π3^dC_0c_*n log(n+1).
  - The constants α = 2^{d+3}3^d, β = 2^{d+4}3^d(c_dC_M + C_♮), c_1 = 4·3^dC_1 and c_* = c_1α + β agree with
    blind reconstruction B. B's C_M uses (2·4^d/ln 2)‖ω‖_Dini where the paper uses 4^dD_ω, which is consistent by (5.1).
- **Corollary 1.10**: γ^{r,s}_n ≤ γ^{1,1}_n because ⟨⟨u⟩⟩_{L^1(Q)} ⊂ ⟨⟨u⟩⟩_{L^r(Q)}. All six inequalities follow.
- **Remark 5.8** matches [NPTV, Lemma 3.2] (ε = δd^{-1}, the factor Cd² in the last display of that proof). It also
  correctly says that Theorem 1.8 combined with Proposition 1.5(2) gives only n².
- **§6.**
  - Proposition 6.2 is correct: generations of measure ≤ (1−ε_0)^k|R|, |E_P| ≥ 3^{-d}ε_0|3P|, and strict containment from
    Σ|P_j| < |P|.
  - Remark 6.3 states hypotheses (i)–(iii) of [NPTV, Lemma 3.2] faithfully, checked against `data/src/P114/main.tex`.
    This covers C = C(T,N) independent of f and ε, and "covers" in the sense of NPTV's Definition 3.1. It also says where
    (iii) is used. F3 is applied.
  - Remark 6.4 is correct. For the John ellipsoid E = SB ⊂ K one has |Se_i| ≤ h_K(e_i) = 1, so det S ≤ 1 by Hadamard's
    inequality. Urysohn's inequality gives M*(AK) ≥ 2|det A|^{1/n}|B|^{-1/n}. The asymptotics are
    2c_n^{-1}|B|^{-1/n} = (1+o(1))·2·√(πn/2)·√(n/(2πe)) = (1+o(1))n/√e.
- **F2** is applied: no Theorem 4.1, (H6), R6 or statement about general T (grep for H6, R6 and "general operators" is empty).
- **Code.**
  - `code/check_constants.py` reran single-threaded in well under 1 s (standard library only). Its output is
    byte-identical to `code/check_constants.txt`, with all checks OK.
  - Cosmetic: its docstring says "Theorems 1.7 and 1.8" for the final constants, but in the compiled paper these are
    Theorems 1.6 and 1.7 (O1).
  - Own independent check, `code_audit1/check_pairings.py` (standard library, single-threaded, about 0.1 s; output in
    `code_audit1/check_pairings.txt`).
    - Method: it computes κ(j) = ⟨Hw, v(·−j)⟩ exactly in space variables, from the closed form
      ⟨H1_{[a,b)}, 1_{[c,d)}⟩ = (G(d−a) − G(c−a) − G(d−b) + G(c−b))/π with G(t) = t log|t| − t. No Fourier series is used.
    - H pattern: Σ_{|j|≤3000} κ(j) = 0.371226872698 = 4G/π² to 1.3·10^{-11}.
    - S pattern: the sum is 0 to 6·10^{-12}, which confirms Remark 4.11 independently of the Poisson-summation argument.
    - The decay bound |κ(j)| ≤ 1/(32π(|j|−1)³) holds for 2 ≤ |j| ≤ 60, with worst ratio 0.963 for H and 0.244 for S.
    - |κ(±1)| ≤ ½ holds.
    - For N ∈ {1,2,3,4,8,16}, the one-scale normalized pairing is within 1.0567/N of its limit (measured error ≈ 0.069/N
      for H).

## Duty 3 — Wording versus status
- **Novelty.** Theorems 1.6, 1.7 and 1.9 are "new as far as we can tell" (§1.4). Theorem 1.8 "may be folklore" and is
  described as standard vector-valued CZ theory, compare [Hyt, Ex. 5.10]. Proposition 1.5 is called elementary, and its
  part (2) is credited to the John normalization of [NPTV, Lemma 3.2] and [Hyt, Lemma 4.1]. All of this matches STATUS
  (R1 elementary, R2/R3/R5 new as far as we can tell, R4 possibly folklore).
- **Open problems.** (Q-pw) is "open as far as we know" (§1.3) and "remains open" (§6.1). The paper never claims anything
  about general T (F2). §6.1 says explicitly that it is not known whether (PW_1) implies (ML).
- **Credits.**
  - NPTV (the definitions, Theorems 3.4 and 3.7, Lemma 3.2), Hytönen (Proposition 4.6, Corollary 5.4, Examples 5.7 and
    5.10, Lemma 4.1) and Laukkarinen–Lorist (Theorem A, and the sparse sum inequality used in Lemma 2.2).
  - Lerner ((3.4)), Lorist–Nieraeth, Lerner–Nazarov (Lemma 6.3), and John, Figiel–Tomczak-Jaegermann, Lewis and Pisier for
    the John and ℓ-positions.
- **Overclaims found.** All concern the range of (r,s) for the lower bound. Theorem 1.6 is proved only for r, s ∈ [1,2]
  (where Lemma 4.2 gives β_{r,s} ≤ 1/2 and Corollary 4.4 applies). No lower bound for r > 2 or s > 2 is proved, and γ^{r,s}_n ≤ γ^{2,s}_n for r ≥ 2
  goes the wrong way for transferring one.
  These three places together form required change **R2**:
  - §6.2(3) (line 788) says that for 1/r + 1/s > 1 "the necessary loss is n". That is proved only for r, s ∈ [1,2] and
    only as a lower bound of order n. This is the clearest overclaim.
  - §1.4, the sentence after Theorem 1.7 (line 157), says "any implication from (F^{r,s}_1) to (F^{r,s}_n) … must lose a
    factor at least linear in n; in particular, for r,s ∈ [1,2] …". The words "in particular" make the first clause read as
    unrestricted in (r,s).
  - Abstract: "Hence the exponent of n in any general implication from scalar to convex body sparse forms is at least 1."
    The preceding sentence restricts to r,s ∈ [1,2], but read literally this sentence covers all (r,s).
- **Minor wording, optional.**
  - Abstract: "with a constant of order n^{1+1/r+1/s}" describes an upper bound (≲), and the hypothesis 1/r + 1/s > 1 is
    omitted (O2).
  - §1.1 (line 67): "The quoted passage asks whether …". The passage states a result and then says it was not proved in
    that generality; "raises the question whether" would be more exact (O3). The abstract's "asked, in effect" is fine.

## Duty 4 — Citations and quotations
- **Quotation.**
  - The two quoted paragraphs (lines 61–65) agree word for word with `data/src/P114/main.tex`, lines 359–361. After
    whitespace normalization the only differences are macro expansions: \bI_d → \mathbf I_d, \F^d → \mathbb F^d,
    \cz → Calderón–Zygmund, \ref{s:HaarShift} → 3.3.
  - In `data/pdf/P114_arxiv.txt` (header "arXiv:1701.01907v3 [math.CA] 19 May 2017") the passage is lines 127–134, on
    page 3 by form-feed count. This matches "Section 1, page 3 of arXiv:1701.01907v3".
  - It also agrees with the P114-Q3 passage in `catalog/papers/P114.md`.
- **[NPTV]**, checked in `data/src/P114/main.tex` and the arXiv text:
  - Lemma 3.2 (hypotheses (1)–(3) = the paper's (i)–(iii); proof with ε = δd^{-1} and Cd²); Theorem 3.4 (ω-CZOs with Dini
    ω, proof via Lemma 3.2 with r = 2, δ = 1/2); §3.3 (big Haar shifts); Definition 3.6 (r-separated); Theorem 3.7.
  - All numbers as cited, and the hypotheses are described correctly.
- **[Hyt]** (arXiv:2301.00617 TeX compiled in /tmp; numbering from the .aux file):
  - Lemma 4.1: John lifting, Σ‖f_i‖‖g_i‖ ≤ n^{3/2}⟨⟨f⟩⟩·⟨⟨g⟩⟩.
  - Proposition 4.6: single-scale ⇒ vector single-scale with ε_n = nε, C_n = Cn^{3/2}.
  - Corollary 5.4: a (1−nε)-sparse family, c_n = cn^{3/2}.
  - Example 5.7: Dini–CZOs. The class is the same as the paper's Definition 5.1 (ω on [0,½], increasing, subadditive, Dini;
    the kernel representation off the support; L²-bounded). It contains "[Ler16, (3.4)] is formally slightly weaker … as
    observed in [NPTV, Proof of Theorem 3.4]".
  - Example 5.10: Banach-valued CZOs, "the same proof of [Ler16, (3.4)]".
  - All as cited. The hypothesis of Proposition 4.6/Corollary 5.4 includes a covering clause: the estimate holds for every
    disjoint family Q_j not strictly contained in any Q̂_k and covering them. The paper's one-line summary in §1.3 omits it.
    It is not wrong, but given Remark 6.3's emphasis on NPTV's (iii), mentioning it would be more accurate (O4).
- **[LL]** (arXiv:2608.24802 TeX in /tmp):
  - Theorem A: 1 ≤ r,s < ∞, 1/r + 1/s > 1, η-sparse hypothesis, conclusion ≲_{d,r,s} n^{1+1/r+1/s}η^{-1}C_Sp with
    1/(2·3^d)-sparse {3P}, complex bilinear forms and ℂ^n-valued functions. Exactly as described in §1.3 and Remark 4.12.
  - Its complex bodies ⟨⟨x⟩⟩ = {⟨x,x*⟩ : x* ∈ B̄_{X*}} ⊂ ℂ^n, the bilinear dot product sup|Σa_jb_j|, and the sesquilinear
    remark (Remark 3.5) agree with Remark 4.12.
  - Theorem 3.4 is LL's non-dyadic main theorem. Its proof begins with Σ_{S_0}|Q|‖f‖‖g‖ ≤ η^{-1}∫M_{r,s}(f,g), which is the
    inequality of Lemma 2.2 as cited.
  - Small gap in the translation "γ^{r,s}_n ≲ n^{1+1/r+1/s}γ^{r,s}_1" in §1.3 item 3. For a *general* real form, passing
    from a real to a complex scalar sparse bound needs one more line than Remark 4.12 gives, since that remark treats only
    S and H. Split into the four real pairings and use the sparse sum inequality with LL's maximal-function step, which
    gives |Λ(u,v)| ≤ 4Cη^{-1}∫M_{r,s}(u,v). The statement is true; O5 suggests adding the line.
- **[LN]** (arXiv:1508.05639 TeX in /tmp): Definitions 6.1 and 6.2, then Lemma 6.3: "If S is Λ-Carleson, then S is
  1/Λ-sparse". It is for a dyadic lattice, which is how Remark 4.10 uses it. The additivity of Carleson constants under
  unions is stated in LN right after the lemma.
- **[Ler16]** (arXiv:1512.07247 TeX in /tmp, compiled): display (3.4) is the recursive claim
  |T(fχ_{3Q_0})|χ_{Q_0} ≤ c_nC_T|f|_{3Q_0} + Σ_j|T(fχ_{3P_j})|χ_{P_j}. With absolute values on the right, it is indeed
  "formally slightly weaker" than the difference form. Correctly cited.
- **[LoN]** (arXiv:2003.02233 TeX in /tmp): the abstract says "scalar-valued sparse domination of a multilinear operator
  implies vector-valued sparse domination for tuples of quasi-Banach function spaces, for which we introduce a multilinear
  analogue of the UMD condition". This matches §1.3 item 4.
- **MM\*-estimate** ([FTJ], [Lew], [Pis82], [Pis89, Chs. 2–3]): the attribution is standard (ℓℓ* ≤ mK(X) from FTJ and
  Lewis; K(X) ≲ log(d_X + 1) from Pisier). I did not inspect the full texts, as STATUS also says. The paper's statement
  "at most a constant multiple of the K-convexity constant" correctly absorbs (E|G|)² ≍ m when converting ℓ-norms to
  M, M*. "For m = 1 the product equals 1 for every A" is correct.
- **Bibliographic data** (Crossref, checked again):
  - NPTV: Adv. Math. 318 (2017) 279–306.
  - Hyt: JMAA 529 (2024), no. 2, 127565.
  - LN: Expo. Math. 37 (2019), no. 3, 225–265.
  - LoN: Math. Z. 301 (2022), no. 1. Crossref has article pages 1–35; the print pages 1107–1141 match LL's bibliography.
  - FTJ: Israel J. Math. 33 (1979), no. 2, 155–171.
  - Lew: Mathematika 26 (1979), no. 1, 18–29.
  - Pis82: Ann. of Math. 115 (1982), no. 2, first page 375.
  - All agree with the bibliography.

## Duty 5 — Build and writing rules
- **Build.** I copied `main.tex` to `/tmp/cbdp_audit1/build` and ran three pdflatex passes (TeX Live 2023). All exited 0.
  The log has no warnings, no undefined references or citations, and no over- or underfull boxes; the only grep hits are
  package names.
- **Committed PDF matches the source.**
  - The rebuilt PDF has 17 pages and the same size (470635 bytes).
  - `pdftotext -layout` output is identical.
  - All 17 pages rasterized at 50 dpi are pixel-identical.
  - The binaries differ only after byte 466853, in the CreationDate, ModDate and /ID of the trailer.
- **Metadata.**
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and PDF Author is exactly "Curated by Paata Ivanisvili".
  - Creator and Producer are empty. The usual pdfTeX banner key PTEX.Fullbanner is present; it is not one of the checked
    fields and contains no company name.
- **Acknowledgment.** In the source, the last line before `\begin{thebibliography}` (line 801) is exactly the
  acknowledgment sentence prescribed in the task, under `\subsection*{Acknowledgments}`. In the PDF, amsart sets the
  heading run-in on the same line ("Acknowledgments." followed by that sentence), as in the other papers of the repository.
- **Names.** I grepped the source and the PDF text for company, lab, product and agent names (a broad list of technology
  companies, AI labs and their products, "agent", "bot", "AI", "LLM", software names). The only hits are the prescribed
  acknowledgment line and "arXiv" in the citations, which is a preprint server and not a company.
- **Hygiene.**
  - Third-party sources were downloaded only to /tmp.
  - This audit wrote only `AUDIT_paper_1.md` and `code_audit1/` (12 KB). It did not edit `main.tex`, `STATUS.md` or
    `code/` and ran no git write commands.
  - I did not read `AUDIT_paper_2.md`.

## Verdict
**PASS WITH MINOR REVISIONS.**

Items 1–7: item 4 (Remark 4.11) is VALID WITH FIXES; items 1, 2, 3, 5, 6 and 7 are VALID. The verified core (Proposition
1.5, Theorems 1.6–1.9, Corollary 1.10, §§3–6) is as written, with F1–F3 applied and the constants right. `code/` reproduces
exactly. The quotation and citations are accurate, and the build and writing rules are met.

Required changes:
- **R1** (Remark 4.11, line 556). Replace "some functions $f_k,g_k$ with (S1)--(S4)" by "some functions $f_k,g_k$ vanishing
  outside $[0,1)$ with (S1)--(S4)". Without the support condition, which Lemma 4.5 and through it the cases
  I ⊄ [0,1) and x ∉ [0,1) of Proposition 4.7 use, the principle is false.
- **R2** (the range of (r,s) in the lower bound). Theorem 1.6 covers only r, s ∈ [1,2], so state that range in all three
  places:
  - (a) §6.2(3), line 788. Replace "the known loss is $n^{1+1/r+1/s}$~\cite[Theorem~A]{LL} and the necessary loss is $n$
    (Theorem~\ref{t:intro-forms} with Remark~\ref{r:complex})." by "the known loss is at most of order
    $n^{1+1/r+1/s}$~\cite[Theorem~A]{LL}, and for $r,s\in[1,2]$ a loss of order at least $n$ is necessary
    (Theorem~\ref{t:intro-forms} with Remark~\ref{r:complex}); for $r>2$ or $s>2$ we have no lower bound."
  - (b) §1.4, line 157. Replace "So Theorem~\ref{t:intro-forms} shows that any implication from $(\F^{r,s}_1)$ to
    $(\F^{r,s}_n)$ valid for all bilinear forms on $L^\infty_c(\R)\times L^\infty_c(\R)$ must lose a factor at least
    linear in $n$; in particular, for $r,s\in[1,2]$ the exponent" by "So Theorem~\ref{t:intro-forms} shows that, for
    $r,s\in[1,2]$ with $1/r+1/s>1$, any implication from $(\F^{r,s}_1)$ to $(\F^{r,s}_n)$ valid for all bilinear forms on
    $L^\infty_c(\R)\times L^\infty_c(\R)$ must lose a factor at least linear in $n$; in particular, for these $r,s$ the
    exponent".
  - (c) Abstract, line 51. Replace "Hence the exponent of $n$ in any general implication from scalar to convex body sparse
    forms is at least $1$." by "Hence, for such $r,s$, the exponent of $n$ in any general implication from scalar to
    convex body $(r,s)$ sparse forms is at least $1$."

Optional changes:
- **O1** `code/check_constants.py` docstring: "Theorems 1.7 and 1.8" → "Theorems 1.6 and 1.7".
- **O2** Abstract: "with a constant of order $n^{1+1/r+1/s}$" → "with a constant $O(n^{1+1/r+1/s})$ when $1/r+1/s>1$".
- **O3** §1.1, line 67: "The quoted passage asks whether" → "The quoted passage raises the question whether".
- **O4** §1.3 item 2: after "with exceptional set of relative measure $\varepsilon$" add "(and stable under replacing the
  exceptional cubes by any disjoint family covering them, compare Remark~\ref{r:NPTV})".
- **O5** §1.3 item 3 or Remark 4.12: add the one-line real-to-complex step for general forms. For real $u_j,v_k$,
  $|\Lambda(u,v)|\le\sum_{j,k}|\Lambda(u_j,v_k)|\le4C\eta^{-1}\int\mathcal M_{r,s}(u,v)$ by Lemma 2.2, and then
  [LL, proof of Thm 3.4] applies. This justifies "$\gamma^{r,s}_n\lesssim n^{1+1/r+1/s}\gamma^{r,s}_1$" for real forms.
- **O6** Remark 3.2: the example is on $[0,1)\subset\R$; for $d>1$ use $\rho_j(x_1)$ (cosmetic).
- **O7** Remark 4.10: mention that the two parity parts are $L^2$-bounded (norm $\le\frac12$), which is part of NPTV's
  definition of a big Haar shift.
- **O8** Lemma 5.3 (Cotlar step): write the positive part, $(|T_\varepsilon F(x)|-c'MF(x))_+\le|TF(\xi)|$ on $E$, before
  taking square roots.

## Re-review (round 1)

2026-12-07, 17:30–17:45 UTC. Revised `main.tex` (md5 7399bcb54493054971371d3d35ab56a2) and `main.pdf` (md5
02aa9a1c64d0e201aea9bad835a2ab74, 17 pp.), diffed against the pre-revision source `/tmp/cbdp_main_before_rev.tex` (md5
9911f92f6b88ab04ee54203afcdc9e80). The diff touches twelve lines (51, 67, 107, 119–121, 157, 536, 556, 726, 748, 788),
exactly the changes listed in `REVISIONS.md`. Preamble, author line, acknowledgment and bibliography are untouched.
Scratch: `/tmp/cbdp_audit1/rr1/`.

### 1. Changes requested by this audit
- **R1** (Remark 4.11, l. 556): applied. The range $\{-1,0,1\}$ added from audit 2 follows from (S1) once $f_k,g_k$
  vanish outside $[0,1)$, so it is harmless. The remark is now true.
- **R2(a)–(c)** (l. 788, l. 157, abstract l. 51): applied with the proposed wording.
- **O1**: the docstring now says "Theorems 1.6 and 1.7". This is the only change in `code/`. A rerun of
  `code/check_constants.py` gives output identical to `code/check_constants.txt`.
- **O7** (Remark 4.10, l. 536): correct. $T_K$ swaps $h_{K_-}$ and $h_{K_+}$ and vanishes on the orthogonal complement of
  their span. These two-dimensional spans are mutually orthogonal for distinct $K$, so each parity part of $\frac12S$ has
  $L^2$ norm at most $\frac12$.

### 2. Changes requested by audit 2
- **"Penultimate display"** (l. 119): correct (checked in `data/src/P114/main.tex`). In the proof of [NPTV, Lemma 3.2],
  the factor $Cd^2$ appears in the display $Tf\in Cd^2\mathcal E+\dots\subset Cd^2\langle\langle f\rangle\rangle_{3Q_0}+\dots$.
  The last display is $\sum_{Q\in\mathcal G}|Q|\le d\cdot(2d)^{-1}=1/2$.
  **Correction to my first report:** in Duty 2 (the Remark 5.8 bullet) I accepted "the factor Cd² in the last display".
  That was wrong, and audit 2 is right. No other place in the paper refers to that display.
- **§5.4 parenthetical** (proof of Theorem 1.9, l. 748): correct, and no new error.
  - $\|T(f1_{3P})\|_2^2\le\|T\|^2\|f\|_\infty^2|3P|$ and $\sum_{P\in\mathcal P_i}|3P|=3^d\sum_{P\in\mathcal P_i}|P|\le3^d|R|$,
    since the $P$ are disjoint subcubes of $R$.
  - With disjoint supports, $\sum_{P\in\mathcal P_i}1_PT(f1_{3P})$ converges in $L^2$.
  - Since $1_PD_P=1_PT(f1_{3P})-\sum_j1_{P_j}T(f1_{3P_j})$ with $P_j\in\mathcal P_{i+1}$, the same bound covers the sums of
    the $D_P$.
  - $g\in L^2$ then allows the exchange with the integral.
- **Remark 4.10, parity sentence**: correct; see O7 above.
- **Hytönen wording** (l. 120): acceptable.
  - The source requires the estimate "whenever $Q_j\subset Q_0$ are disjoint, not strictly contained in any $\hat Q_k$,
    and cover all $\hat Q_k$". For disjoint dyadic families this is equivalent to "every $\hat Q_k$ is contained in some
    $Q_j$", which is the meaning of "covers" in Remark 6.3.
  - If "covering" is read as covering the union, the paper's phrase asks for more. It then describes a slightly weaker
    result, which is still true.
  - Optional: add "(every exceptional cube contained in a cube of the family)".
- **§1.3 item 3, restricted sentence** (l. 121): correct for $S$ and $H$. The route is the first part of Remark 4.12,
  then [LL, Theorem A], then the second part of Remark 4.12 with the factor 4.
- **l. 67 and l. 107** ("leaves open whether"; "leads to the following questions"): accurate. The quoted passage says "We
  were not able to prove the result in such generality".
- **l. 726** ("as in the proof of [Ler16, Theorem 3.1]"): correct. The paper's partition ($Q_0$ and the $3^d-1$ outer
  cubes of each $3^{k+1}Q_0$) is the one built in that proof.
- `STATUS.md` (audit 2 O7): the two "penultimate" edits and the note on the exponent range are correct.

**Does anything still rely on the removed general claim? Yes, three statements.** (Q-form) is a question about real
forms: Definition 1.3 uses real functions ("Functions are real-valued unless stated otherwise"). [LL, Theorem A] concerns
complex forms, as the first sentence of Remark 4.12 says. After R3(b) the paper transfers LL's bound to real forms only
for $S$ and $H$, yet these three statements use it for every real form:
1. §1.3 item 3 (l. 121): "Laukkarinen and Lorist [LL, Theorem A] answered (Q-form) in the affirmative for
   $1/r+1/s>1$". The next sentence restricts to $T\in\{S,H\}$, which reads as inconsistent with this one.
2. §6.2(3) (l. 788): "For bilinear forms with $(r,s)$ sparse bounds, $1/r+1/s>1$, the known loss is at most of order
   $n^{1+1/r+1/s}$ [LL, Theorem A]".
3. Abstract (l. 51): "For $(r,s)$ sparse forms with $1/r+1/s>1$ this was proved by Laukkarinen and Lorist". Here "this"
   is the implication for operators on $\mathbb R^n$-valued functions.

`STATUS.md` line 18 (the upper end $1+1/r+1/s$ for general forms) depends on the same claim. Line 157 and Remark 4.12 use
only $S$ and $H$ and are unaffected.

The three statements are true, by the reduction in RR1(a) below, so the problem is a missing justification, not a false
claim. Still, the note in `REVISIONS.md` that O5 is "not needed after R3(b)" does not hold.

### Remaining required change
- **RR1** (Remark 4.12 and §1.3 item 3). Option (a) is preferred.
  - **(a)** At the end of Remark 4.12, after "and Theorem~\ref{t:intro-forms} gives $C_n/\eta_n\gtrsim n$.", add:

    "Third, the bound of~\cite[Theorem~A]{LL} holds for every real form. Let $\Lambda$ satisfy
    $(\F^{r,s}_1)(C,\eta)$ with $1/r+1/s>1$, extend it bilinearly to complex functions, and let $u=u_1+iu_2$,
    $v=v_1+iv_2$ with $u_j,v_k\in L^\infty_c(\R^d)$ real. With $m(x)=\sup_{Q\ni
    x}\av{|u|^r}_Q^{1/r}\av{|v|^s}_Q^{1/s}$, Lemma~\ref{l:sparsesum} applied to the four families given for the pairs
    $(u_j,v_k)$ yields $|\Lambda(u,v)|\le\sum_{j,k}|\Lambda(u_j,v_k)|\le4C\eta^{-1}\int_{\R^d}m$. By~\cite[(2.1)]{LoN},
    as at the start of the proof of~\cite[Theorem~3.4]{LL}, there is a $\frac12$-sparse family $\cS$ with
    $\int_{\R^d}m\lesssim_{d,r,s}\sum_{Q\in\cS}|Q|\av{|u|^r}_Q^{1/r}\av{|v|^s}_Q^{1/s}$. So \cite[Theorem~A]{LL}
    applies to the complex extension of $\Lambda$ with constant $\lesssim_{d,r,s}\eta^{-1}C$, and the second part gives
    $\gamma^{r,s}_n(\Lambda)\lesssim_{d,r,s}n^{1+1/r+1/s}\gamma^{r,s}_1(\Lambda)$."

    In §1.3 item 3, replace "In our notation, for $T\in\{\Sib,H\}$ this gives
    $\gamma^{r,s}_n(T)\lesssim_{d,r,s}n^{1+1/r+1/s}$ (Remark~\ref{r:complex})." with "In our notation this gives
    $\gamma^{r,s}_n(\Lambda)\lesssim_{d,r,s}n^{1+1/r+1/s}\gamma^{r,s}_1(\Lambda)$ for every real form $\Lambda$, and
    $\gamma^{r,s}_n(T)\lesssim_{d,r,s}n^{1+1/r+1/s}$ for $T\in\{\Sib,H\}$ (Remark~\ref{r:complex})."

    Statements 2 and 3 are then justified as written. Audit 2's R3(a) text, which uses [Han18], is an equivalent
    alternative.
    - Why the reduction works:
      - for $n=1$, $(\F^{r,s}_1)$ is the scalar $(r,s)$ bound;
      - each family gives $|\Lambda(u_j,v_k)|\le C\eta^{-1}\int m$, because $|u_j|\le|u|$ and $|v_k|\le|v|$;
      - $\int m<\infty$ for $u,v\in L^\infty_c$, because $1/r+1/s>1$;
      - "sparse" in [LoN] means $\frac12$-sparse (its §2.2), and (2.1) there is the equivalence between
        $\|M_{\vec r}\|_{L^1}$ and sparse forms.

      So LL's hypothesis holds with $C_{\mathrm{Sp}}\lesssim\eta^{-1}C$ and sparseness $\frac12$.
    - Test build: three pdflatex passes on a copy containing both edits finish with no warnings and no over- or
      underfull boxes, and the paper stays at 17 pp.
  - **(b)** If no mathematics is to be added, qualify the three statements as statements about complex forms:
    - l. 121: "answered the analogue of (Q-form) for complex scalars in the affirmative for $1/r+1/s>1$";
    - l. 788: "For complex bilinear forms with $(r,s)$ sparse bounds";
    - l. 51: "For complex $(r,s)$ sparse forms with $1/r+1/s>1$ this was proved".

    This leaves the real case unaddressed, although it follows as in (a). Option (a) is therefore preferable. With (b),
    `STATUS.md` line 18 should also say that the upper end is known for complex forms.

Still optional: the Hytönen precision above, and my earlier O6 and O8, which were not applied.

### 3. Build, PDF, metadata
- **Build.** Three pdflatex passes on a copy in `/tmp/cbdp_audit1/rr1/build/` each exit with status 0. The log has no
  LaTeX or package warnings, no undefined references or citations, no rerun request and no overfull or underfull boxes;
  its only match for "warning" is a package banner.
- **Committed PDF.** The built PDF has 17 pages and 471572 bytes, the same as the committed one.
  - The pdftotext output is identical.
  - All 17 pages rendered at 80 dpi are pixel-identical.
  - All 70 differing bytes lie inside the CreationDate, ModDate and /ID strings.

  So the committed PDF matches the source, and both md5s match `REVISIONS.md` and `STATUS.md`.
- **Metadata.** Both PDFs have Title "On the dimension dependence of convex body domination", Author "Curated by Paata
  Ivanisvili", and empty Creator and Producer.
- **Unchanged parts of the source.** Lines 1–48, including the hypersetup and
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, are unchanged. So are the Acknowledgments subsection (l. 800–801,
  directly before the bibliography) and the bibliography, byte for byte.
- **Writing rule.** A name grep finds no company or product names in `main.tex` outside the mandated acknowledgment line,
  and none in `REVISIONS.md` or in this report.

### Verdict (round 1)
**Not yet PASS. One required change remains, RR1:** the real-form use of [LL, Theorem A] in §1.3 item 3, §6.2(3) and the
abstract. Either add the reduction to Remark 4.12 (option (a)) or qualify the three statements as complex (option (b)).
All other revisions are applied correctly and introduce no error, and the build and PDF are clean. Once RR1 is applied as
written and the paper rebuilds cleanly, I would pass it; checking the inserted text is enough, and no further full review
is needed.

## Re-review (round 2)

2026-12-07 17:47–17:50 UTC. This round checks only the RR1 insertion, the build, the PDF and the metadata. `main.tex` has
md5 938d226945c3044f04b535c8f7ddae98 and `main.pdf` md5 de5e44374794e3e5aaf6cf968269f818 (17 pp.), both as stated in
`REVISIONS.md`. The comparison is against `/tmp/cbdp_main_before_rr1.tex` (md5 7399bcb54493054971371d3d35ab56a2).
Scratch: `/tmp/cbdp_audit1/rr2/`.

- **Diff.** Exactly two lines change (121 and 560), and the line count is unchanged at 841.
- **Remark 4.12 (l. 560).** The "Third, …" paragraph is appended at the end of the remark. It is character-for-character
  identical to RR1(a) and to my round-1 test build.
- **§1.3 item 3 (l. 121).** The merged sentence is correct.
  - The general part is my RR1(a) text.
  - "$\lesssim_{r,s}$" for $T\in\{\mathsf S,H\}$ is right: these operators act on $\mathbb R$, so $d=1$. The standing
    assumption $1/r+1/s>1$ of the item applies.
  - "the sibling Haar shift and the Hilbert transform of Theorem 1.6 below" is accurate. Both are defined in the sentence
    just before Theorem 1.6 (l. 143) and used in it, so "below" is right.
  - The PDF renders the sentence as intended.
- **Build.** Three pdflatex passes on a copy each exit with status 0. The log has no warnings, no undefined references or
  citations, and no overfull or underfull boxes.
- **Committed PDF.** It matches the source.
  - The rebuilt PDF has the same length (473237 bytes) and identical pdftotext output.
  - All 17 pages rendered at 80 dpi are pixel-identical.
  - All 64 differing bytes lie inside the CreationDate, ModDate and /ID strings.
- **Metadata.** Unchanged: Title "On the dimension dependence of convex body domination", Author "Curated by Paata
  Ivanisvili", and empty Creator and Producer.
- **Unchanged parts of the source.** Lines 1–48 (hypersetup, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`) are
  byte-identical to the original pre-revision source. So are the Acknowledgments subsection (l. 800–801, directly before
  the bibliography) and the bibliography.
- **Writing rule.** The only name-grep hit is the mandated acknowledgment line.

**Verdict (round 2): PASS — the paper may be marked final.**
