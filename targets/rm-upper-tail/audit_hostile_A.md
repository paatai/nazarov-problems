# Hostile audit A — target `rm-upper-tail` (N095(a), the upper tail in dimensions m ≥ 3)

Curated by Paata Ivanisvili.

- **File audited:** `targets/rm-upper-tail/constructor_A.md`, md5 57cfd6d779835e72c9ea87f58acbdec6, 490 lines (re-checked 2026-12-21 06:14 and 06:38 PT),
  and `code_A/` (`face_counts.py`, `face_counts.out`). Line numbers below refer to this version.
- **Cited material read:** [CB] `targets/nodal-concentration-bf/constructor_B.md` (Lemma T, (B1)–(B11), Lemma C, Prop. E, Prop. J, Lemmas H, H′,
  Theorems B, B′, §10) and its `AUDIT.md`; [AU] `targets/analytic-upper-tail/constructor_A.md` (Lemma 0, Lemmas A1, A2, P, D, Col, Prop. E^τ,
  Lemma J₀, Prop. J^τ, Theorems AU, AL) and its `AUDIT.md`; [KU] `targets/kostlan-upper-tail/constructor_A.md` §12 (12.1–12.10) and its `AUDIT.md`;
  [KL] `targets/kostlan-lower-tail/constructor_A.md` §9; the paper `paper/nodal-concentration-bf/main.tex` (lem:wn, lem:NS, lem:morrey,
  lem:remainder, lem:hoeffding, lem:convex, lem:stab, cor:count, lem:fewbad, lem:sigma); the N095 sheet (items (1)–(10), proof in brief, credit,
  bibliography). Not opened: `blind_reconstruction_A.md`, `code_blind_A/`.
- **Third-party sources** (kept in /tmp only): BMR20 = arXiv:1811.08169v3 (full source), McA26 = arXiv:2601.04002v2 (full source),
  DRRV = arXiv:2108.08008 (full source), NS16 = arXiv:1507.02017 (full source).
- Written 2026-12-21: 06:07–06:16 PT (skeleton, then §§1–3); 06:36–06:41 PT (§§4–6, R5; §5 of the audited file re-read once more, no change).

## 1. Verdict summary

No fatal error found. Every [proved] row of the ledger (§0 of the audited file) survives; two rows need one-sentence fixes.

| Ledger row | Claim | Verdict |
|---|---|---|
| 1 | Lemmas 2.1–2.4 (derivative bounds, convolution bound, complexification Ψ, point laws) | VALID |
| 2 | Lemma 2.5 (P), (D), (Col) in ℝ^m | VALID |
| 3 | Lemmas 2.6, 2.7, 2.9 (white noise, remainder, few bad tiles) | VALID |
| 4 | Lemma 2.8 (Ω_*: regular zero sets on all rational coordinate planes) | VALID |
| 5 | Lemma 2.10 (ν>0, mean LLN on cubes, no singular zeros) | VALID |
| 6 | Lemmas 3.1, 3.2 (face recursion, skeleton counts, C_m) | VALID |
| 7 | Proposition 4.1 (segments; [AU] Prop. E^τ transplanted) | VALID |
| 8 | **Proposition 4.3** (k-face joint tails ∏ C_F e^{−c_F κ^{1/k}}), with Lemma 4.2 | **VALID** |
| 9 | Corollaries 4.4, 4.5 | VALID |
| 10, 11 | **Theorem U** (speed R, every q ∈ 𝒜_m, m ≥ 2) | **VALID** |
| 12 | **Theorem L** (diameter ≥ δ, speed R^{m/(m−1)}) | **VALID WITH FIX F1** (outer probability for N^{≥δ}) |
| 13 | β₀(m) = m suffices (Remark 2.11) | VALID |
| 14 | **Corollary 2S(a)** with Lemma 7.1 and [BMR20, Cor. 1.6] | **VALID** |
| 15–17 | Cor. 2S(b), speed R^m under (OBT_k) | correctly tagged conditional; the implications (Prop. 7.2) are VALID |
| 18 | Proposition 7.3 ((MEP_k) ⇒ (OBT_k)) | VALID |
| 19 | Remark 5.3 (m = 2 reduces to [CB], [AU]) | VALID WITH FIX F2 (wrong cross-reference) |
| — | Remarks 4.6, 5.1, 5.2, "where the speed is lost" (§6) | accurate |
| — | Examples (E1)–(E3), Remark 2.12 | VALID |
| — | Proposed sheet text §9 | accurate, no overclaim; optional R2, R3, R5 |
| 21 | Literature verdict | supported: Theorems U, L (m ≥ 3) NEW AS FAR AS WE CAN TELL; Cor. 2S(a) = Theorem U + known lower tail [BMR20] (§4) |

## 2. Per-claim findings

### 2.1 Proposition 4.3 and Lemma 4.2 (highest priority) — VALID

*Taylor–Cauchy on polydiscs (Step 1, l. 239–247).* φ_σ(ζ) = Ψ(c_σ + Σ ζ_l e_{i_l}) is holomorphic on a neighbourhood of the closed polydisc
D̄^k(0,ℓ): there |Im| ≤ √k ℓ ≤ √m ℓ_τ ≤ τ/4 < τ₁ = τ/2, and Ψ is holomorphic on T_{τ₁} (Lemma 2.3). Cauchy's estimate on the polyradius (ℓ,…,ℓ)
gives |c_α| ≤ Φ*_σ ℓ^{−|α|}; on Q_ℓ, |t_l| ≤ ℓ/2, so each term of order n is ≤ Φ*_σ 2^{−n}, and the number of terms is C(n+k−1,k−1) ≤ (n+1)^{k−1}.
Then Σ_{n>d}(n+1)^{k−1}2^{−n} ≤ 2^{−d−1}(d+2)^{k−1}Σ_j(1+j)^{k−1}2^{−j}, using d+2+j ≤ (d+2)(1+j); so τ_σ is correct (with a spare factor 1/2).
T_σ has real coefficients (Taylor polynomial of the real function u_σ), as the refined Bézout bound in (T_k)(ii) requires.

*Lemma T_k hypotheses.* (T_k) in §1.4 (l. 89) is word for word [KU] 12.2 (verified there). Here Q = Q_ℓ is compact convex, O = ℝ^k,
u_σ ∈ C^∞, and ∇u_σ ≠ 0 on Z(u_σ) on Ω_* (Lemma 2.8 applies because c_σ ∈ (ℓ/2)ℤ^m ⊂ ℚ^m). N°(σ) ≤ N(u_σ;Q_ℓ), and
2(d_σ−1)^k ≤ κ_σ/2 because d_σ−1 = ⌊(κ_σ/4)^{1/k}⌋. So E_{2τ_σ}(u_σ;Q_ℓ) ≥ κ_σ/2 ≥ 1. The extremum is a local extremum of u_σ on ℝ^k, so its
gradient vanishes, as Lemma 4.2 needs.

*Small-extremum probability (Steps 2–3).* On α_σ^c, 2τ_σ ≤ 2C_k(d+2)^{k−1}2^{−d}2^{d/4} = η_σ. On β_σ^c, ‖D²u_σ‖_op ≤ kΞ_σ ≤ K_σ on Q_ℓ^+.
Lemma 4.2 is correct as stated: |y−x| ≤ √kδ/2 ≤ 1/2 (δ ≤ 1/k), so [x,y] ⊂ Q^+; |u(y)| ≤ η + Kkδ²/8 ≤ (1+1/8)η; |∇u(y)| ≤ √kη/2; and
#(δℤ^k ∩ Q^+) ≤ ((ℓ+2)/δ+1)^k ≤ (4/δ)^k. The γ-bound: for a fixed choice of grid points the vector ((u_σ,∇u_σ)(y_σ))_G has block-diagonal part with
blocks that are principal submatrices of Σ_{m+1} (stationarity, Lemma 2.4(ii); smallest eigenvalue ≥ λ₀ by interlacing); off-diagonal entries are
≤ K₂(1+|Y_σ−Y_σ′|)^{−β} with |Y_σ−Y_σ′| ≥ D_F − 3√m ≥ D_F/2 (D_F ≥ 8√m); Schur with Lemma 2.5(P) gives ‖Y‖_op ≤ (k+1)K₂S_{β,m}(D_F/2) =
(k+1)K₂2^βS_{β,m}(D_F) ≤ λ₀/2; Weyl gives λ_min ≥ λ₀/2 and density ≤ (πλ₀)^{−Σ(k+1)/2}. Box volume 4η(2kη)^k times (4K/η)^k choices gives
g_σ = 4(8k)^k(πλ₀)^{−(k+1)/2}K_σ^kη_σ, and K_σ^kη_σ = 2C_k(d+2)^{k−1}2^{−5d/8}. All as written.

*How the product form is obtained without finite range.* No independence is used anywhere in Proposition 4.3. The three joint bounds come from
(α) Borell–TIS for the weighted sum Υ = Σ_A w_σΦ*_σ (w = t/|t|), whose variance proxy is a Schur row sum of the covariance bound
K₀(1+|Re z−Re w|)^{−β} of (B2^τ)_m over D_F-separated centres (|Re z − c_σ| ≤ √m, Lemma 2.5(P) with b = 2√m), so
P(∩_A α_σ) ≤ P{Υ − EΥ > |t|/2} ≤ exp(−|t|²/(8σ_α²)) = ∏ exp(−t_σ²/(8σ_α²)); (β) the same for the second derivatives (b = 3√m, constant K₂);
(γ) the joint Gaussian density just described. Step 4 assigns each face to one of the three events and uses min ≤ geometric mean, giving
∏(a^{1/3}+b^{1/3}+g^{1/3}). Decay of correlations (β > m) replaces independence exactly as in [CB] Prop. J and [AU] Lemma J₀. The argument
never uses the orientation I_σ except to pick the principal submatrix, so it holds for families of k-faces of mixed orientations, as claimed.

*Constants.* Each of a_σ, b_σ is doubly-exponentially small in d_σ and g_σ ≤ C(d+2)^{k−1}2^{−5d/8}, so all three are ≤ C_*2^{−d/2}; with
d_σ > (κ_σ/4)^{1/k} ≥ κ_σ^{1/k}/2 (k ≥ 2) each factor is ≤ 3C_*^{1/3}e^{−(log 2/12)κ_σ^{1/k}}. κ₀ exists because δ_σ → 0, t_σ → ∞, K_σ → ∞ as
κ_σ → ∞; Step 0 is a correct reduction. D_F exists (S_{β,m}(D) → 0).

*Remark 4.6* lists exactly what is used; I found no further hidden input (in particular no polynomial structure and no finite range).

### 2.2 Lemmas 3.1, 3.2 and 2.8 — VALID

*Lemma 3.1.* A component of the compact set Z(F)∩σ either lies in relint σ (then, by (Cnt)(a) in the chart, it is a component of Z(u_σ)
contained in int Q_ℓ, counted once by N°(σ)) or contains the component of Z(F)∩τ through one of its points on a facet τ — an injective
assignment. For k = 1 the components are isolated zeros (Ω_*), and vertices are not zeros. The number of chains of successive facets from a
k-face to a given l-face is (k−l)!, and Σ over the k−l facets containing ρ of (k−1−l)! is (k−l)!, so the induction closes. Checked by
enumeration for k ≤ 5 in `code_audit_A/` (evidence only).

*Lemma 3.2.* (a) The facet multiplicity (m−l)2^{m−1−l} is right (choose the missing direction i₀ ∉ I, then one of two offsets in each of the m−1−l
new directions); max_l (m−1−l)!(m−l)2^{m−1−l} = (m−2)!(m−1)2^{m−2} ≤ C_m (C_m over-estimates by the factor m−1; harmless). (b) A connected
Γ ⊂ int Q with diam Γ ≥ δ > ℓ√m cannot lie in one open m-cell, so it meets the skeleton at a point p ∈ Q that is in no open cell, hence in a
facet of a cell C ⊆ Q. (c) is immediate. VALID.

*Lemma 2.8.* For fixed (v,I) and a unit cube U: if (g,∇g)(t) = 0 and L ≤ K then |g(t_a)|, |∇g(t_a)| ≤ K√k/(2n) at the nearest centre; the
density of (g,∇g)(t_a) is ≤ (2πλ₀)^{−(k+1)/2} (principal submatrix of Σ_{m+1}); the count n^k(K√k/n)^{k+1} → 0. Countably many (v,I,U). VALID.

### 2.3 Lemmas 2.1–2.7, 2.9, 2.10, Remark 2.11, Proposition 4.1, Corollaries 4.4–4.5 — VALID

- Lemma 2.1: for w in the polydisc D^m(z,ρ₀), |Im w| < τ/2 + τ/4 < τ and 1+|x| ≤ (1+|Re w|)(1+τ); Cauchy on the polydisc. VALID.
- Lemma 2.2: the two half-spaces cover ℝ^m. VALID.
- Lemma 2.3 ([AU] Lemma A1 in ℂ^m): the only dimension-dependent points are the Taylor remainder (m|h|²), L_q, and Kolmogorov–Chentsov on
  ℝ^{2m}, where moments of order 2m+2 give the exponent 2m+2 > 2m. VALID. Lemma 2.4: (ii) uses ∫q∂_iq = 0 and that q cannot be constant on lines
  (q → 0). VALID.
- Lemma 2.5: (P) dyadic shells and disjoint balls, (D) ℓ^∞ shells, (Col) greedy colouring with degree < P. VALID.
- Lemma 2.6 (Kolmogorov–Chentsov with exponent 2m > m), Lemma 2.7 (Morrey p = 2m on ⌈s⌉^m unit cubes; ‖∂^γk_H‖₂ → 0 needs |γ| ≤ 1 for
  H = ∂_iG_r, i.e. k_r ∈ C³ with L² derivatives, given by Lemma 2.1), Lemma 2.9 (for |j−k|_∞ = t ≥ 6, distance ≥ st−s−4 ≥ t/6; the bound
  |∂_ik_r| ≤ A′(1+|x|)^{−β} for r ≥ 1). VALID.
- Lemma 2.10: NS16 Theorem 1 is stated for every bounded open convex S containing the origin (checked in the source), so S = Λ°(0,1) is allowed;
  (ρ4) from NS16 App. C.1 (support not in any quadric Aλ·λ = b; the constructor's "zero set of a nonzero quadratic polynomial" is a stronger
  hypothesis, so it suffices), and spt ρ has positive measure. VALID.
- Remark 2.11: β > m enters only through c_{β,m}, S_{β,m}, Σ_{β,m}. Correct.
- Proposition 4.1: [AU] Prop. E^τ Steps 0–4 with m-dimensional Step 0 (3^m cubes), discs {|ζ| ≤ ℓ_τ} inside the strip, variance proxy via Lemma
  2.5(D) with b = 2ℓ_τ, Gershgorin via Lemma 2.5(P). Edges of 𝒦_ℓ have distinct midpoints in (1/(2N))ℤ^m, at most (2N+1)^m per closed unit cube.
  VALID.
- Corollary 4.4: P(∩_k E_k) ≤ ∏_k P(E_k)^{1/m}; for edges, centres ≥ D_F > √m apart give at most one midpoint per closed unit cube (diameter √m).
  Corollary 4.5: ⌈κ/(C_mn_s)⌉^{1/dim σ} ≥ (κ/(C_mn_s))^{1/m} in both cases κ/(C_mn_s) < 1 and ≥ 1; same-class tiles are ≥ s(p₁−1) ≥ D_F apart.
  VALID.

### 2.4 Theorem U (§5) — VALID

- *Decomposition (5.1).* A component in S(R) lies in some int Q_j with j ∈ J^+ or meets ∪_{J^+}∂Q_j, which is a union of facets of 𝒦_ℓ (corners
  of Q_j are in ℤ^m ⊂ ℓℤ^m since s is even and ℓ = 1/N); the latter are counted by Lemma 3.2(a). On Good_j, (Stab) with (u,g) = (F,−G_r) and
  thresholds (2μ,2μ) (tube radius 1) injects the components of Z(F) in int Q_j into those of Z(F_r) in Λ°(sj,s+2), and Crit_μ(F_r;Q_j^{+2}) = ∅;
  hence min(Ỹ_j,S_j) ≤ X̃_j + (S_j−M)_+. Correct.
- *Mean of X̃_j.* (Stab) with (u,g) = (F_r,G_r), thresholds (μ,μ), gives Ỹ_j ≤ N(F;Λ°(sj,s+4)) off {sup|G_r| ≥ μ}; (s2), (r2) give (ν+2η)s^m. Correct.
- *(E1₁).* Chebyshev with Prop. 4.1 (N₀ = (2N+1)^m) and |𝒢^{(1)}| log C_E ≤ θ_E x/2 by (s1): speed |J^+| ≍ R^m. Correct.
- *(E1_k), 2 ≤ k ≤ m−1.* (Col) on the k-face centres in (ℓ/2)ℤ^m gives P_𝒢 classes of D_F-separated faces; Prop. 4.3 is the hypothesis of (H_{1/k});
  (s1′) gives x ≥ 2P_𝒢C″_k|𝒢^{(k)}|; (H_{1/k})(ii) gives speed x^{1/k} ≍ R^{m/k} ≥ R^{m/(m−1)}. Correct.
- *(E2), (E4).* X̃_j and b_j are functions of F_r on Q_j^{+2}, F_r|_E is 𝓕(E + B̄(0,2r))-measurable, and sp > s+4+4r makes the enlarged tiles of one
  residue class disjoint; common means by stationarity; (Hoe). Speed R^m. Correct.
- *(E3).* (H_{1/m})(i) with Cor. 4.5 (classes mod p₁), M ≥ M₀: bound P₁exp(−(c_s/8)(ηs^m|J^+|/P₁)^{1/m}) ≍ e^{−cR}. This is the slowest event.
- *(E5).* |∇G_r| ≤ Σ_i|∂_iG_r| reduces to m+1 families; (Few) with (r3) and Lemma 2.9. Speed R^m. Correct.
- *Bad tiles.* On Bad_j ∩ {sup(|G_r|+|∇G_r|) < μ} a point of Crit_{2μ}(F) is in Crit_{3μ}(F_r); E b_j ≤ δ̄ by the choice of μ and (r1). Correct.
- *Tally.* (ν+2η)s^m + ηs^m (E2) + ηs^m (Bad) + ηs^m (E3) + ηs^m (skeleton) = (ν+6η)s^m per tile, and s^m|J^+| = vol S(R) + O(R^{m−1}) by
  (Ste). Correct. The parameter order (s, then p₁, M, δ̄, μ, r, p, R₀) has no circularity.

### 2.5 Theorem L (§6) — VALID WITH FIX F1

The choice N > √m/δ gives ℓ√m < δ, so Lemma 3.2(b) applies and the m-cells drop out; on Good_j the same injection bounds N^{≥δ}(F;int Q_j) by
Ỹ_j. (E3^δ) uses Cor. 4.5 for S_j^{(δ)} (faces of dimension ≤ m−1) with (H_{1/(m−1)})(i): speed (R^m)^{1/(m−1)}; (E1_{m−1}) has the same speed;
all other events are at speed R^m or R^{m/k} with k ≤ m−2. So the speed R^{m/(m−1)} is correctly derived, and the skeleton claim
("a component of diameter > ℓ√m meets the (m−1)-skeleton") is correct. For m = 2 this is speed R², matching [AU] AL.

Gap (minor, presentational): the file never says whether N^{≥δ}_S(R;F) is a random variable. Every predecessor states that this measurability is
not checked and that P means outer probability ([CB] (B11) and §9; [AU] §8, l. 411; [KU] §11, l. 432–433). The proof is an inclusion
{N^{≥δ} > …} ∩ Ω_* ⊂ (union of measurable events), so the outer-probability statement follows verbatim. Fix F1.

### 2.6 Corollary 2S(a), Lemma 7.1 and [BMR20, Corollary 1.6] — VALID

Checked against the source (arXiv:1811.08169v3, Corollary c:con_euc = Cor. 1.6, its proof in §5, and Corollary c:mix_euc = Cor. 1.3):

- *Hypotheses.* f a.s. C² stationary with (f(x),∇f(x),f(y),∇f(y)) nondegenerate for x ≠ y (stated before Cor. 1.3; Condition 2.1); a
  super-additive topological count N with the LLN (1.5) "for every affine stratified set B, N(sB)/(s^dVol B) → c_N in probability"; decay (1.4)
  |∂^ακ(x)| → 0 for |α| ≤ 2 (no rate). The constructor's quotation (l. 363–367) is accurate.
- *One-sided vs two-sided bound on κ.* The corollary is stated with the one-sided hypothesis κ(x) ≤ c₂e^{−β|x|^α}, but the bound actually proved,
  (1.6), is in terms of κ̄(r) = sup_{|x|≥r}|κ(x)|, which comes from the mixing bound (1.3) with ∫∫|κ|. So a bound on |κ| is what the proof needs;
  the derivatives need only tend to 0 (they enter only through the threshold c₁ of Cor. 1.3 for boxes at distance ≥ r). The constructor's
  hypothesis |K(x)| ≤ C_Ke^{−b|x|^α} is two-sided, and (1.4) holds by Lemma 2.4(i). Correct, and the parenthetical at l. 367–368 says exactly this.
- *Which LLN, for which sets.* The proof places (Vol B + o(1))(s/r)^d disjoint translates M_i of rB₀ (B₀ the closed unit cube with its face
  stratification) in sB and uses only "P[N(M_i)/r^d ≤ c_N − ε/2] < h eventually", i.e. the LLN in probability for one closed cube plus
  stationarity. The constructor supplies this from NS16 (L¹ on open centred cubes) and N(F;Λ°(x,t)) ≤ N(F;Λ(x,t)) ≤ N(F;Λ°(x,t+1)). Correct. The
  file is explicit that it uses the proof rather than the letter of the statement (which asks for every affine stratified set); that is legitimate
  and disclosed.
- *Topological count.* BMR20 §1.2 lists "the number of connected components of level or excursion sets that are fully contained in a set" as a
  super-additive topological count. Correct.
- *Speed.* r = c₃s^{d/(d+α)} gives (s/r)^d = c₃^{−d}s^{dα/(d+α)} and e^{−βr^α} = e^{−βc₃^αs^{dα/(d+α)}}, so both terms of (1.6) are
  exp(−Θ(s^{dα/(d+α)})). Correct.
- *Reduction cubes → RS.* Finitely many disjoint closed cubes B_i ⊂ S with (ν−ε/2)Σvol B_i ≥ (ν−ε)vol S; N(F;RS) ≥ Σ N(F;RB_i); a deficit for RS
  forces a deficit (ν−ε/2) for some RB_i; Cor. 1.6 applies to B = B_i (any affine stratified set, not necessarily containing 0). Correct.
- *Threshold.* mα/(m+α) ≥ 1 iff α ≥ m/(m−1) (equality at α = m/(m−1)). This is the right threshold for this route: it is where the BMR20 lower-tail
  speed reaches the upper-tail speed R. It is not claimed to be intrinsic. For (E3) (exponential decay, α = 1) the corollary does not apply, and the
  file does not claim it does. For Bargmann–Fock the lower-tail speed is R^{2m/(m+2)} (R^{6/5} for m = 3). Correct.
- *Lemma 7.1.* The Fourier computation is right: the transform of a q(x−·)+b·(∇q)(x−·)+… is e^{−2πix·λ}q̂(−λ)h(λ) with h as written; h is entire and
  vanishes on the open set {q̂(−·) ≠ 0}, so h ≡ 0; on the lines λ = μ − tw/|w|², p₁(t) + e^{2πit}p₂(t) ≡ 0 forces p₁ = p₂ = 0 (a rational function
  has a limit at ∞), hence a = c = 0 and b = d = 0. VALID. Numerical evidence for Bargmann–Fock in `code_audit_A/` (evidence only).

### 2.7 Propositions 7.2, 7.3 and Remarks 5.1–5.3

- Proposition 7.2: with (OBT_k), Cor. 4.4–4.5 hold with exponent 1 (after recolouring with the (OBT_k) separation D), and (H₁) = [CB] Lemma H′ puts
  (E3) (resp. (E3^δ)) and (E1_k) at speed |J^+|. VALID.
- Proposition 7.3: polydisc of radius ρℓ inside the tube (√mρℓ ≤ τ/4); remainder ≤ C_k(d+2)^{k−1}(2ρ)^{−d}Φ*; on {Φ* ≤ (2ρ)^{d/2}} the extremum
  has |u| ≤ 2C_k(d+2)^{k−1}(2ρ)^{−d/2} ≤ e^{−c_*⌈κ/2⌉^{1/k}} for κ ≥ κ₀ because (2ρ)^{−d/2} ≤ e^{−2c_*κ^{1/k}} when log(2ρ) ≥ 4·4^{1/k}c_*;
  E_{2τ} ≥ ⌈κ/2⌉ since it is an integer; the α-events have probability ≤ exp(−(2ρ)^d/(8σ²)) ≤ C′e^{−κ} since (2ρ)^d ≥ 2^{(κ/4)^{1/k}}; min trick
  with two factors. The variance proxy must be recomputed for the radius ρℓ (b = 2√kρℓ in Lemma 2.5(P)); this changes constants only. VALID.
- Remarks 5.1, 5.2 are accurate (independence only for F_r; analyticity only in Props. 4.1, 4.3; G_r only through one-tile suprema and (Few)).
- Remark 5.3: the m = 2 comparison is right in substance (C₂ = 1, the skeleton is the edges, (H_{1/2}) is [CB] Lemma H, speeds R and R²), but
  "Proposition 4.3 with k = 2 is [AU] Prop. J^τ for boxes of side ℓ" cites the wrong item: in [AU] the statement for boxes of side ℓ ≤ ℓ_τ is
  **Lemma J₀** (l. 303–314 of [AU]); Prop. J^τ is the side-L version obtained by tiling. Also Lemma J₀ counts components in the closed box and has
  exponent (log 2/24)√k, whereas Prop. 4.3 counts components in the open face and has (log 2/12)√κ, so "is" should be "is the same argument as".
  Fix F2.

### 2.8 Examples (E1)–(E3) and the proposed sheet text (§9)

- (E1): the Bargmann–Fock normalisation ∫q(x+w)q(w)dw = e^{−|x|²/2} is right; |q(x+iy)| = (2/π)^{m/4}e^{−|x|²+|y|²} is super-polynomially small on
  every tube; e^{−x^TMx} and P(x)e^{−|x|²} likewise, with covariances Q(x)e^{−(quadratic)}, so |K| ≤ Ce^{−b|x|²} and α = 2 ≥ m/(m−1) for every
  m ≥ 2. (E2): Re(1+z·z) ≥ (1−τ²)(1+|x|²) on T_τ (the difference is τ²|x|²), principal power, |q| ≤ (2/(1−τ²))^γ(1+|x|)^{−2γ}, β = 2γ > m iff
  γ > m/2, and K ≥ c(1+|x|)^{−2γ} since q > 0. (E3): |cosh(x+iy)|² = sinh²x + cos²y ≥ sinh²x + cos²τ for τ < π/2. Remark 2.12: σ₀² = K(0) = 1,
  Σ = −D²K(0) = I, so λ₀ = 1. All VALID.
- Sheet text (l. 446–490). Item (11) states exactly Theorems U, L and Corollary 2S(a), with the class of §1.2. "For m = 2 these are (5), (6) and (9)"
  is accurate: sheet item (9) has the same class with β > 2 and both bounds, (5), (6) are its Bargmann–Fock cases. "Two-sided concentration at speed R
  in every dimension" is qualified by the hypothesis on K. The credit paragraph is accurate on McA26 and DRRV (see §4); the low-degree mechanism is
  already credited to [DL22, Anc20, GW11] in the sheet (l. 280–281, 296), which (11) inherits via "the mechanism is that of (5), (6), (9) and (10)".
  No overclaim found. Optional: R2 (notation), R3 (outer probability in the sheet as well).

## 3. Fixes

Must-fix (one sentence each; no change to any statement's content):

- **F1** (Theorem L, §1.3 and §6). Add after Theorem L: "Measurability of N^{≥δ}_S(R;F) is not checked; ℙ of events defined by it is outer
  probability, and the proof bounds such an event by inclusion, on Ω_*, in a finite union of measurable events ([CB] (B11), [AU] §8, [KU] §11)."
- **F2** (Remark 5.3, l. 335; ledger row 19). Replace "Proposition 4.3 with k = 2 is [AU] Prop. J^τ for boxes of side ℓ" by "Proposition 4.3 with
  k = 2 is the argument of [AU] Lemma J₀ (boxes of side ℓ ≤ ℓ_τ), up to constants and open versus closed boxes".

Optional:

- **R1** (§7, l. 366–370). Say in one clause that the LLN hypothesis of [BMR20, Cor. 1.6] is stated for every affine stratified set and that only its
  use for closed cubes, in the proof, is verified here. (The file already says the proof uses only cubes; this makes the scope explicit.)
- **R2** (sheet text, proof in brief, l. 469–470). "joint tails ∏_iKe^{−κn_i^{1/k}}" reuses K (the covariance in the statement of (11)) and κ; write
  "∏_iCe^{−cn_i^{1/k}}".
- **R3** (sheet text). If the sheet ever adds the outer-probability convention for N^{≥δ} in (6), (9), add it to (11) too; as it stands (11) is
  consistent with (6), (9), (10).
- **R4** (Lemma 3.2). C_m can be taken (m−2)!(m−1)2^{m−2}; optional, no effect.
- **R5** (bibitem DRRV, l. 488, and §8). Cite arXiv:2108.08008v3, the corrected version (or the published version together with its erratum).

## 4. Literature verdict

*Checks of the constructor's §8 (l. 402–442) against the sources (full sources of McA26 v2, DRRV, BMR20 v3, NS16, and of arXiv:2303.07823; kept in /tmp).*

- **McA26** (arXiv:2601.04002v2). Theorem 2.3 (Basic + CovDecay-Int, every d; covers 𝒜_m) gives variance asymptotics and CLTs for component
  counts, hence only O(R^{−m}) tails by Chebyshev. The super-polynomial bounds (Theorem 2.4, Corollary 2.5) for component counts need either d = 2
  (case 2) or Assumption ArmDecay-NonCrit (cases 3, 4); case 1 is the Euler characteristic. The source says ArmDecay-NonCrit holds for |ℓ| > ℓ_c and
  "In the planar case, ℓ_c = 0 and so this will comprise all non-critical levels, however in higher dimensions it will not" (source l. 312), and, in
  Remark r:trunc_arm, that it "does not hold at all non-critical levels for d ≥ 3"; the weaker assumption that would cover all non-critical levels is
  stated as a conjecture. At ℓ = 0 in d ≥ 3 with ℓ_c > 0 we have |ℓ| < ℓ_c, so no super-polynomial bound of McA26 applies at the nodal level, and no
  bound there is exponential. The constructor's reading (l. 424–429) is accurate.
- **DRRV** (arXiv:2108.08008). Theorem 1.1: "If d ≥ 3 then ℓ_c(d) > 0" for Bargmann–Fock (source l. 156–157); the general version for positively
  correlated fields with fast decay (label thm:main in the source, under its Assumption ass1) is as stated. Accurate. The source read is v3 (July 2023),
  whose listing comment says the previous version stated Prop. 1.12 with a sprinkling that Section 5 cannot afford, fixed in v3 by a stronger
  sprinkling-free version; an erratum (2024) appears in the citation lists. v3 states Theorem 1.1 as quoted. See R5.
- **BMR20** (arXiv:1811.08169v3). Corollary 1.6 is a lower-tail bound for super-additive counts, any d; there is no upper tail (super-additivity gives
  only lower tails). Accurate (l. 430).
- **arXiv:2303.07823.** The quoted phrase is in the source (l. 324): "While weaker concentration bounds have also been established for N_⋆(R) in
  general [rv19, bmr20], these do not lead to improved bounds on the variance." Accurate (l. 431–432).
- **Eigenfunction fields.** [Pri26] = arXiv:2012.10302: the abstract covers monochromatic waves on ℝ² (growing balls), spherical harmonics on S² and
  arithmetic waves on T², all planar eigenfunction fields. [Roz] (a thesis) was not read; the constructor's description ("higher-dimensional tori")
  matches NS16 §1.6.3, quoted in the sheet. Not an obstruction to novelty for non-eigenfunction fields.
- Muirhead–Wigman (2406.09659) and Ancona–Gass–Letendre–Stecconi (2501.10226) as described (abstract/title level).

*Additional searches by this audit (2026-12-21, 06:18–06:33 PT).*

- arXiv API, sorted by date, hits since mid-2023 inspected by title, candidates by abstract: `abs:"nodal components"`; `abs:"nodal set" AND
  abs:components AND abs:Gaussian`; `abs:"excursion sets" AND abs:Gaussian AND abs:components`; `abs:"level sets" AND abs:Gaussian AND
  abs:components`; `abs:"connected components" AND abs:"Gaussian field"` (and "fields"); `abs:"Bargmann-Fock"`; `abs:"number of components" AND
  abs:Gaussian`; `abs:"Betti numbers" AND abs:"Gaussian field"`; `abs:"nodal domains" AND abs:random`; `abs:topological AND abs:"Gaussian fields"
  AND abs:concentration`; `abs:"upper tail" AND abs:"Gaussian field"` (0 hits); `abs:"large deviations" AND abs:"Gaussian field" AND abs:topolog`
  (0 hits); `abs:percolation AND abs:"Gaussian field" AND abs:dimension`; `abs:Nazarov AND abs:Sodin`; `abs:nodal AND abs:Gaussian`; and a first batch
  of combinations of "nodal components", "excursion set", "component count" with concentration / tail / deviation / exponential (one query of that
  batch failed on the network; the batch was rerun as above).
- Forward citations from a public citation graph: works citing BMR20 (27 records), NS16 (178 records) and McA26 (2 records); every record from 2023
  on was screened by title. (Another open citation index refused requests for this network and was not used.)
- Read at abstract level; none gives an exponential or stretched-exponential upper tail for component counts on ℝ^m, m ≥ 3: arXiv:2612.12353
  (probability of no critical point in a ball, −log p_R = R^{d+o(1)} for short-range fields — a hole, i.e. lower-tail-type, event); 2610.37240 and
  2403.03033 (CLTs for volume, surface area and Euler characteristic of the unbounded excursion component); 2501.14707 (fluctuations of cluster counts
  of the discrete Gaussian free field on ℤ^d); 2503.22434 (chemical distance); 2607.13308 (planar criticality); 2610.04452 (lattice CLTs);
  2012.10302 (= [Pri26]); 2406.09659; 2303.07823. The one-variable works citing NS16 (2402.08773, 2403.06353) concern real roots of polynomials.

*Verdict.*

| Claim | Verdict |
|---|---|
| Theorem U, m ≥ 3 (speed R, every q ∈ 𝒜_m) | **NEW AS FAR AS WE CAN TELL** |
| Theorem L, m ≥ 3 (diameter ≥ δ, speed R^{m/(m−1)}) | **NEW AS FAR AS WE CAN TELL** |
| Corollary 2S(a), m ≥ 3 | lower-tail half **KNOWN** ([BMR20, Cor. 1.6], hypotheses verified via Lemma 7.1); upper-tail half = Theorem U; the two-sided exponential concentration at speed R (Bargmann–Fock and \|K(x)\| ≤ Ce^{−b\|x\|^α}, α ≥ m/(m−1)) is **NEW AS FAR AS WE CAN TELL** |
| m = 2 | the repository's [CB], [AU] results, as the file says (ledger row 19) |

The constructor's verdict (l. 440–442) is supported. Its phrase "best previous two-sided bound … O(R^{−m})" is right as a two-sided statement; the
lower tail alone was already stretched-exponential (BMR20; speed R^{2m/(m+2)} for Bargmann–Fock), so the gap was the upper tail, which is how
the proof of Corollary 2S(a) (l. 364) splits the work.

## 5. What I did not check

- Proofs of cited repository results that are already audited, beyond checking that §1.4 quotes them with their hypotheses and that every use is
  within those hypotheses: [CB] Lemma H′, (B5), (B6), (B11), Theorem 10.2; [KU] 12.2 (Lemma T_k) and 12.5 (Lemma H_a); [KL] 9.1–9.6; [AU] Prop. E^τ
  Steps 1–4 (only the m-dimensional changes were checked).
- BMR20 internals: the proofs of Corollary 1.3 (mixing bound) and Theorems 1.1–1.2, and its framework of affine stratified sets beyond closed cubes.
- NS16 proofs (Theorem 1, Lemma 6, App. C.1): statements checked in the source only.
- Numerical values of constants (C_F, κ₀, D_F, M₀, R₀, …): only their existence and what they depend on.
- Ledger row 20 (Gevrey kernels; not attempted) and rows 15–17 beyond the implications of Proposition 7.2.
- [Roz], [DL22], [Anc20], [GW11] not re-read; arXiv:2205.09085 and 2501.10226 at abstract/title level only.
- Literature: arXiv titles and abstracts and three forward-citation lists only; no full-text search; journal-only items may be missed.
- Sheet items other than (5), (6), (9), (10), (11) and the credit paragraph.
- `blind_reconstruction_A.md` and `code_blind_A/` were not opened, as instructed.

## 6. Numerics (evidence only)

`code_audit_A/audit_checks.py` (at most 2 threads, `nice -n 10`; output `code_audit_A/audit_checks.out`, 8 lines). All checks pass:

1. Lemma 3.1: chain counts (k−l)! and the facet-sum identity, by enumerating the faces of [0,1]^k for k ≤ 5.
2. Proposition 4.3: 2(d−1)^k ≤ κ/2 and d > (κ/4)^{1/k} ≥ κ^{1/k}/2 for k ≤ 6, κ ≤ 2·10^5; the Taylor tail Σ_{n>d}(n+1)^{k−1}2^{−n} ≤
   C_k(d+2)^{k−1}2^{−d} for d < 300.
3. Corollary 4.5: ⌈κ/B⌉^{1/j} ≥ (κ/B)^{1/m}.
4. Lemma 7.1 for Bargmann–Fock (m = 2, 3, 4): the smallest eigenvalue of Cov(F(0), ∇F(0), F(w), ∇F(w)) is positive for |w| ∈ [0.02, 8] and
   decays like |w|^6 as w → 0 (8.5·10^{−5} at |w| = 0.4, 3.3·10^{−10} at |w| = 0.05), the rate of the trapezoid combination
   F(w) − F(0) − ½w·(∇F(0) + ∇F(w)) = O(|w|³); no degeneracy at positive distance.
5. mα/(m+α) ≥ 1 ⟺ α ≥ m/(m−1) for m ≤ 11; Bargmann–Fock lower-tail exponents 2m/(m+2) = 1, 1.2, 1.333, 1.429 for m = 2, …, 5.

The constructor's `code_A/face_counts.py`, re-run with output sent to /tmp, reproduces `code_A/face_counts.out` exactly.

## Addendum: item (11) and the class 𝒜_m

Written 2026-12-21, 06:44–06:45 PT. Read: item (11) of `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`
(md5 df7e01cfda06dacd713ffc09d8e1c34e, l. 223–239), from target `targets/rm-lower-tail/` (coordinator verdict VERIFIED, 06:24 PT, in its `AUDIT.md`).

**Answer: YES.** Let m ≥ 2 and q ∈ 𝒜_m(τ,A,β).

- (W3): q is real and q ≢ 0 by the definition of 𝒜_m (§1.2 of the audited file).
- (W2_m): put y = 0 in (H): |q(x)| ≤ A(1+|x|)^{−β} for all x ∈ ℝ^m, with the same A and the same β > m.
- (W1_m): q is the restriction to ℝ^m of a function holomorphic on T_τ, so q ∈ C^∞(ℝ^m). For x ∈ ℝ^m the polydisc D^m(x,ρ₀), ρ₀ = τ/(4√m), lies
  in T_τ (there |Im w| ≤ √mρ₀ = τ/4 and 1+|x| ≤ (1+τ)(1+|Re w|)), so Cauchy's estimate on it gives
  |∂^αq(x)| ≤ α!ρ₀^{−|α|}(1+τ)^βA(1+|x|)^{−β} for every α. This is Lemma 2.1 of the audited file (ledger row 1, VALID in §2.3). Since
  2β > 2m > m, (1+|x|)^{−2β} is integrable, so ∂^αq ∈ L²(ℝ^m) for every α, in particular for |α| ≤ 3.
- Same field, count and sets: F = q*W in both. At ℓ = 0, item (11) counts N_S(R;F−0) = N(F;RS), the components of {F = 0} = Z(F) contained in
  RS. This is N_S(R;F) = N(F;S(R)) of §1.1, with S(R) = RS. In both, S is a bounded open convex set containing 0.
- Same constant: item (11) defines ν(0) = lim_{t→∞} t^{−m}E N(F;(−t/2,t/2)^m) and identifies it with the Nazarov–Sodin constant of F
  ([NS16, Theorem 1]). Theorem U's ν is that constant, and Lemma 2.10(a) gives the same limit, E N(F;Λ°(0,t))/t^m → ν with
  Λ°(0,t) = (−t/2,t/2)^m. So ν(0) = ν.

**Consequence.** Item (11) at ℓ = 0 gives P{N_S(R;F) < (ν−ε)vol(RS)} ≤ 2e^{−c·vol(S)R^m} for R ≥ R_0. This is (LT_m) with s′ = m ≥ 1
(enlarge the constant to cover R < R_0). Corollary 2S(b) is "immediate from Theorem U and (LT_m)" (l. 376), so it holds unconditionally: for every
m ≥ 2, every q ∈ 𝒜_m and every ε > 0,
P{|N_S(R;F) − ν vol S(R)| > ε vol S(R)} ≤ Ce^{−cR} + 2e^{−c·vol(RS)} ≤ C′e^{−c′R} for R ≥ R_0.
The upper tail (Theorem U, speed R) is the bottleneck, and the lower tail has speed R^m. For m = 2 this is the remark in item (9) of the sheet
(l. 199–207). Corollary 2S(a) becomes a special case: its input from BMR20 (speed R^{mα/(m+α)}) is superseded by item (11), but it remains correct.
Ledger row 15 may then be tagged [proved] (Theorem U together with sheet item (11)). The rest of this file is unchanged.

## Confirmation of version 2

Written 2026-12-21, 06:54 PT, from the read-only `git diff b47c9984 -- targets/rm-upper-tail/constructor_A.md`. Version 1 (commit b47c9984):
md5 57cfd6d779835e72c9ea87f58acbdec6, 490 lines. Version 2 (working tree): md5 06242ff72302cf3fb16afdcb49491869, 508 lines.

**Answer: CONFIRMED.** The diff has 23 insertions and 5 deletions (490 + 23 − 5 = 508), in exactly six places:

| Change | Version 2 | As specified? |
|---|---|---|
| F1 | new paragraph after the statement of Theorem L, §1.3 (l. 84–85) | yes, the sentence of §3 F1 verbatim (in LaTeX) |
| F2 | Remark 5.3 (l. 338) | yes, the replacement of §3 F2 verbatim; the rest of the remark is unchanged |
| R1 | §7, proof of Corollary 2S(a) (l. 373–374) | yes, one clause (scope of the law of large numbers in [BMR20, Cor. 1.6]; only its use for closed cubes is verified) |
| R5 | §8 findings (l. 432) and bibitem DRRV in §9 (l. 492) | yes, both now read arXiv:2108.08008v3 |
| Ledger row 15 | l. 52 | yes, tag [proved], by Theorem U (row 11) and sheet item (11), citing the Addendum; the claim text is unchanged |
| Changelog | new section at the end (l. 495–508) | lists exactly these five changes; the md5 and line count it gives for version 1 are correct |

No other line changed. The list of sources read in §8 (l. 426) still says "2108.08008" without a version. That is right, since it records what was read.
As the changelog says, Corollary 2S(b) keeps its conditional wording in the Summary, in §1.3 and in the heading of its proof in §7 (l. 380, tag
[conditional on (LT_m)]). That wording remains true and its proviso is met by sheet item (11) (Addendum), so this is not an error. Aligning those
three places with row 15 is optional. The changelog's statement that the result is now N095 sheet item (12) matches the current sheet
(item (12), "Dimensions m ≥ 3: the upper tail").
