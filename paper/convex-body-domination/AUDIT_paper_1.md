**Status (2026-12-07 17:35 UTC): IN PROGRESS — duty 1 (items 1–7) done; duties 2–5 pending.**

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
Proposition 1.5(2) is unknown (F1 respected). Cosmetic: the example is in d = 1; for general d use r_j(x_1).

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
definition of a generalized big Haar shift).

### Item 4 — Remark 4.11 (general lower-bound principle; S pattern gives pairing 0 for H). **VALID WITH FIXES**
Own check of the principle: I listed every property of f_k, g_k used in Lemmas 4.2–4.7 and Prop. 4.7. Besides (S1)–(S4) the
proofs use that **f_k and g_k vanish outside [0,1)** (Lemma 4.6 and the case x ∉ [0,1) of Prop. 4.7). This is part of the
definition of the test functions ("vanishing outside [0,1)") but is not among (S1)–(S4), which only constrain the functions on
[0,1) (S1, S3, S4) or on cells (S2). Without it the principle is false as stated (one can add arbitrary mass outside [0,1)).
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
  squared average needs the positive part; implicit but immediate.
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
- (Lemma 5.7, not in items 1–7, checked too: B = UAπ_V, T commutes with B, D_P ∈ V by testing θ ⊥ V. Correct; the degenerate
  case V = {0} is trivial but not mentioned; see duty 2.)

## Duty 2 — Verified core as written
(pending)

## Duty 3 — Wording versus status
(pending)

## Duty 4 — Citations and quotations
(pending)

## Duty 5 — Build and writing rules
(pending)

## Verdict
(pending)
