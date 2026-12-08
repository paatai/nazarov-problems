# Hostile audit — N146, Theorem S (sharp lower bound for |{u ≤ −cδ}|)

Role: hostile auditor (`targets/ROLES.md`). Started 2026-12-08 21:05 UTC; complete (finish time at the end of the file).

## Version audited

- `targets/mini-observations/blind_reconstruction_N146.md`, md5 **757b4e98a62e36bb0c804ec0cdfc4b26** (verified at start with
  `md5sum`), §0 (notation, (P1)–(P4), Lemmas 0.1, 0.2), §1 (Lemma 1.1, Lemma 1.2, Theorem S, Corollary 1.4, Remarks 1.5–1.7),
  §3 (H3 example) and §4 (numerics).
- `targets/mini-observations/constructor_B_N146.md` §7 (Fact E, Theorem 3), for the matching upper bound.
- Scratch code and outputs: `code_hostile_N146_S/` (all runs at `nice -n 10`, at most 2 cores).

Setting (as in the task): U^μ(z) = ∫ log|z − ζ| dμ(ζ); u = U^μ + C, μ ≥ 0 compactly supported, μ(ℂ) ≤ 1, C ∈ ℝ, u ≤ 0 at every
point of [0,1]; E = {x ∈ [0,1] : u(x) ≤ −δ}, F = {x ∈ [0,1] : u(x) ≤ −cδ}; φ(t) = t^c (log(1/t))^{−2(1−c)}.

Claim audited (Theorem S): for c ∈ (0,1), δ_0 > 0, every admissible u, every δ ≥ δ_0 and 0 < |E| ≤ e^{−2},
|F| ≥ κ_2 φ(|E|), κ_2 = 4^{−c} e^{−2/δ_0}/32. Sharpness claim: for fixed c and δ the minimal |F| is ≍ φ(|E|).

## Verdicts (summary)

| Item | Verdict |
|---|---|
| Lemma 0.1 (g ≤ 2√dist(z,[0,1])) | **VALID** (constant 2 sharp) |
| Lemma 0.2 (Bernstein–Walsh: u ≤ μ(ℂ) g ≤ g) | **VALID** (cosmetic F1: the exceptional boundary point ∞) |
| Lemma 1.1 (two-constants estimate) | **VALID** (cosmetic F6: theorem number cited for cap K ≥ \|K\|/4) |
| **Lemma 1.2** (spreading lemma, sharp form) | **VALID** |
| **Theorem S** (8-adic covering) | **VALID** |
| Corollary 1.4 (H1 from Theorem S) | VALID (checked in passing) |
| H3 example at δ = 1 (blind §3) | VALID |
| **Sharpness claim** (minimal \|F\| ≍ \|E\|^c (log(1/\|E\|))^{−2(1−c)} at fixed c, δ) | **VALID WITH FIXES** (F2–F4: write out the general-δ computation or cite constructor B's Theorem 3(b); add one sentence on continuity in m; constants depend on (c, δ), not on (c, δ_0)) |
| Novelty of Theorem S and of the sharp order | **NEW AS FAR AS WE CAN TELL** (ingredients classical; §8) |

**Overall: VALID WITH FIXES.** No mathematical gap was found in Lemma 1.2 or Theorem S. The fixes are minor, fully specified
(§9), and concern the precise wording of the sharpness claim, two citation details and a numerics note. A strengthening found during the audit
(Theorem S′, §7: uniform in δ > 0, no δ_0, with the factor min{1, δ/log(1/|E|)}^{2(1−c)}) is recorded separately; it is not part
of the audited claim and has not been independently audited.

---

## 1. §0 of the blind file: notation, cited facts, Lemmas 0.1 and 0.2

**Measurability.** u is usc, so {u < a} is open and F_t = ∩_n {u < −t + 1/n} ∩ [0,1] is a G_δ set. Correct. μ = 0 gives u ≡ C
and |E| ∈ {0,1}; Theorem S assumes 0 < |E| ≤ e^{−2}, so μ ≠ 0 there. Correct.

**Cited facts.**
- (P1) Maximum principle on bounded open sets (Ransford, Thm 2.3.1, componentwise): correct as used. Extended maximum
  principle (Ransford, Thm 3.6.9): used only in Lemma 0.2 with the exceptional set {∞}; see F1 (cosmetic, avoidable).
- (P2) Frostman (Ransford, Thm 3.3.4(a)): p_ν ≥ I(ν) = log cap K **on all of ℂ**, with Ransford's sign convention
  p_ν(z) = ∫ log|z − w| dν(w), the same as the blind's U^ν. Correct. This global form is what makes Lemma 1.1 free of
  exceptional sets.
- (P3) Monotonicity of capacity; cap of a segment of length ℓ is ℓ/4; cap K ≥ |K|/4 for compact K ⊂ ℝ. The facts are correct
  and classical (Pólya–Szegő; proof: x ↦ |K ∩ (−∞, x]| is 1-Lipschitz and maps K onto [0, |K|], and
  capacity does not increase under 1-Lipschitz maps, Ransford Thm 5.3.1). **Citation number (F6, cosmetic):** the blind cites
  "Ransford Thm 5.3.5"; two independent citing papers (a 2024 arXiv paper on ergodic Jacobi operators, arXiv:2407.04962, Thm 2.5;
  a 2016 note of Totik on the Gauss–Lucas theorem) indicate that the linear bound is Ransford **Thm 5.3.2(c)** and that Thm 5.3.5
  is the planar-area bound m_2(K) ≤ π cap(K)²; the segment's capacity is Ransford Cor. 5.2.4 (and Table 5.1). I could not open
  the book itself; the coordinator should check the number before any write-up.
- (P4) Equilibrium potential of [α,β] at real points: classical; also re-proved in constructor B's Fact E. Correct.

**Lemma 0.1 (g ≤ 2√dist).** Checked every step. With w = 2z − 1 = cosh(ξ + iη), ξ = g(z) ≥ 0:
|w − 1|² = cosh²ξ cos²η − 2cosh ξ cos η + 1 + (cosh²ξ − 1) sin²η = (cosh ξ − cos η)², and likewise |w + 1| = cosh ξ + cos η
(both nonnegative because cosh ξ ≥ 1 ≥ |cos η|). So |w − 1| + |w + 1| = 2cosh ξ ≤ 2 + 2|w − q| for every q ∈ [−1,1], hence
cosh ξ ≤ 1 + dist(w,[−1,1]) = 1 + 2 dist(z,[0,1]), and cosh ξ ≥ 1 + ξ²/2 gives ξ ≤ 2√dist. **VALID.** Sharp at the endpoints
(z = 1 + d: cosh ξ = 1 + 2d exactly, ξ ~ 2√d); rerun of the blind's check: max g/(2√dist) = 0.99996 over 2·10^4 points.

**Lemma 0.2 (u ≤ μ(ℂ)g).** s = u − μ(ℂ)g is subharmonic on D = ℂ \ [0,1]; it is bounded above near [0,1] (g ≥ 0, u bounded
above on compacts) and near ∞ (u − μ(ℂ) log|z| → C uniformly because μ has compact support, and μ(ℂ)(g − log|z|) → μ(ℂ) log 4).
At ζ ∈ [0,1]: limsup s ≤ limsup u ≤ u(ζ) ≤ 0, which uses u ≤ 0 at **every** point of [0,1] (the hypothesis as stated). **VALID.**
F1 (cosmetic): Ransford's Thm 3.6.9 is formulated with ∂D ⊂ ℂ_∞ and polar exceptional sets; to avoid any discussion of whether
{∞} counts as polar, use the standard ε-trick: for ε > 0, s − εg is subharmonic on D, has limsup ≤ 0 at [0,1] and tends to −∞
at ∞, so the bounded-domain maximum principle on D ∩ {|z| < r} (r large) gives s − εg ≤ 0; let ε → 0.

## 2. Lemma 1.1 (two-constants estimate) — VALID

Statement: K ⊂ I ⊂ [0,1], K compact, k = |K| > 0, u ≤ −δ on K, ℓ = |I|, R ≥ 2ℓ, M = 2√R; then for y ∈ I,
u(y) ≤ M − (M+δ)θ, θ = log((R−ℓ)/ℓ)/log(4(R−ℓ)/k).

Line by line:
- θ ∈ [0,1]: numerator ≥ 0 since R − ℓ ≥ ℓ; denominator ≥ log 4 > 0 since R − ℓ ≥ ℓ ≥ k; numerator ≤ denominator iff k ≤ 4ℓ. ✓
- y ∈ K: u(y) ≤ −δ ≤ M − (M+δ)θ since θ ≤ 1. ✓
- γ = cap K: k/4 ≤ γ (P3) and γ ≤ cap(Ī) = ℓ/4 < ℓ ≤ R − ℓ, so the denominator log(R−ℓ) − log γ of h is > 0. ✓
- (1) U^ν harmonic off supp ν ⊂ K. ✓ (2) h ≤ 1 everywhere by (P2), so Φ ≥ −δ on ℂ (Φ is finite off K). ✓
- (3) |z − y| = R, t ∈ K ⊂ I, y ∈ I ⇒ |z − t| ≥ R − ℓ ⇒ U^ν(z) ≥ log(R−ℓ) ⇒ h(z) ≤ 0 ⇒ Φ(z) ≥ M. ✓
- (4) |z − y| ≤ R ⇒ dist(z,[0,1]) ≤ R (y ∈ [0,1]) ⇒ u(z) ≤ g(z) ≤ 2√R = M by Lemmas 0.1, 0.2. ✓
- K ∩ ∂D = ∅ because K ⊂ closed disc of radius ℓ ≤ R/2 about y. So Φ is continuous near ∂D, and at ζ ∈ ∂D:
  limsup_{z→ζ, z∈G} (u − Φ) ≤ u(ζ) − Φ(ζ) ≤ M − M = 0 (usc of u, (3), (4)). ✓
- At ζ ∈ K: limsup (u − Φ) ≤ u(ζ) − inf_ℂ Φ ≤ −δ + δ = 0, using u ≤ −δ at **every** point of K (K ⊂ E pointwise). ✓ No polar
  or irregular-point exception is needed; the blind's remark to this effect is correct.
- (P1) on the bounded open set G = D \ K (each component is a bounded domain; ∂(component) ⊂ ∂G ⊂ ∂D ∪ K) gives u ≤ Φ on G,
  and y ∈ I \ K ⊂ G. ✓
- U^ν(y) ≤ log ℓ (|y − t| ≤ ℓ on K), so h(y) ≥ log((R−ℓ)/ℓ)/log((R−ℓ)/γ) ≥ θ, because γ ≥ k/4 enlarges the (positive)
  denominator and the numerator is ≥ 0. Then u(y) ≤ Φ(y) = M − (M+δ)h(y) ≤ M − (M+δ)θ since M + δ > 0. ✓

Numerics (evidence): blind's 30 564 random tests rerun (identical output, max of sup_I u − bound = −0.047); my 548 (I, R)
pairs on the extremal endpoint family (where the bound is closest to tight), max of sup_I u − bound = −0.0028 < 0.

## 3. Lemma 1.2 (spreading lemma, sharp form) — VALID

Statement: κ_1 = 4^{−c}e^{−2/δ_0}/2; δ ≥ δ_0; K compact, u ≤ −δ on K, 0 < k = |K| ≤ e^{−2}, Λ = log(1/k) ≥ 2;
K ⊂ I ⊂ [0,1], |I| ≤ κ_1 k^c Λ^{−2(1−c)} ⇒ u ≤ −cδ on I.

- R = Λ^{−2} ≤ 1/4 (Λ ≥ 2), M = 2/Λ. ✓
- kΛ² ≤ 4e^{−2} < 1: t ↦ t log²(1/t) has derivative log(1/t)(log(1/t) − 2) ≥ 0 on (0, e^{−2}], value 4e^{−2} at e^{−2}. ✓
- ℓ ≤ κ_1 k^c Λ^{−2(1−c)} = κ_1 Λ^{−2}(kΛ²)^c ≤ R/2 (κ_1 ≤ 1/2). So Lemma 1.1 applies (and ℓ ≥ k > 0). ✓
- It suffices that θ ≥ (M + cδ)/(M + δ) = c + (1−c)M/(M+δ) (identity checked), and (1−c)M/(M+δ) ≤ M/δ ≤ M/δ_0 = 2/(Λδ_0). ✓
- (∗) RHS: (c + 2/(Λδ_0))·log(4(R−ℓ)/k) ≤ (c + 2/(Λδ_0))(log(4R) + Λ) ≤ c log(4R) + cΛ + 2/δ_0, using log(4R) ≤ 0 to drop
  (2/(Λδ_0)) log(4R). LHS: log((R−ℓ)/ℓ) ≥ log(R/2) + log(1/ℓ). ✓
- Rearranged: log(1/ℓ) ≥ cΛ + 2/δ_0 + c log 4 + log 2 + (1−c) log(1/R) = cΛ + 2(1−c) log Λ + log(1/κ_1), i.e. exactly
  ℓ ≤ κ_1 k^c Λ^{−2(1−c)}. ✓ (If the hypothesis is non-vacuous, i.e. k ≤ κ_1 k^cΛ^{−2(1−c)}, then (1−c)Λ > 2/δ_0, so
  c + 2/(Λδ_0) < 1 automatically; no hidden inconsistency.)

All inequalities hold for every δ ≥ δ_0 (δ enters only through M/δ ≤ M/δ_0). **VALID.**

Numerics (evidence): the blind's random algebra check (2·10^5 samples) is **vacuous for δ_0 ≲ 3·10^{−3}**, because
κ_1 = 4^{−c}e^{−2/δ_0}/2 underflows to 0 in double precision (log κ_1 = −∞, θ = +∞); this does not affect the proof. My
log-space rerun (`lemma12_logspace.py`, 40 000 samples, δ_0 ∈ [10^{−4}, 10^3], Λ ∈ [2, 10^5], δ/δ_0 up to 10^6): no violation of
ℓ ≤ R/2, max of (M − (M+δ)θ)/δ + c = −7.0·10^{−6} < 0. On the extremal endpoint family (`h3_anydelta.py`, (L2)), u(ℓ) + cδ < 0
in all 36 cases (δ ∈ {¼, 1, 4}, c ∈ {0.1, ½, 0.9}), and the true maximal admissible length x_{cδ} exceeds the lemma's ℓ by a
factor between 10.2 (δ = 1, c = 0.1) and 2·10^4 (δ = ¼, where e^{−2/δ_0} = e^{−8} is wasteful). So the lemma's length scale
k^c Λ^{−2(1−c)} is attained up to a constant: Lemma 1.2 is sharp in order.

## 4. Theorem S (8-adic covering) — VALID

- Properties of φ(t) = t^c (log(1/t))^{−2(1−c)}: (log φ)' = c/t + 2(1−c)/(t log(1/t)) > 0 ✓; (log(φ(t)/t))' =
  ((1−c)/t)(2/log(1/t) − 1) ≤ 0 iff t ≤ e^{−2} ✓; hence φ(Σt_i) ≤ Σφ(t_i) for t_i > 0, Σt_i ≤ e^{−2} (countable) ✓;
  φ(t/2)/t = 2^{−c} t^{c−1}(log(2/t))^{−2(1−c)} → ∞ ✓.
- [0,1] is not good: κ_1 < 1/2 and φ < 1 on (0, e^{−2}]. ✓ Members of 𝒥 have generation ≥ 1, length ≤ 1/8 < e^{−2}
  (0.125 < 0.1353) ✓, pairwise disjoint interiors (8-adic intervals are nested or interior-disjoint; two nested members would
  contradict maximality) ✓.
- (a) Density points x ∈ E outside the countable set {i8^{−j}}: I_j(x) ⊂ [x − 8^{−j}, x + 8^{−j}], so
  |I_j(x) \ E| = o(8^{−j}); for large j, |E ∩ I_j(x)| ≥ |I_j(x)|/2 > 0 and (κ_1/2)φ(|I_j(x)|/2) ≥ |I_j(x)|, so I_j(x) is good;
  the first good one is in 𝒥 (its strict ancestors are the I_{j'}(x), j' < j). Lebesgue's density theorem (E Borel) gives a.e.
  coverage, and interior-disjointness gives Σ_{𝒥}|E ∩ I| = |E|. ✓
- (b) Inner regularity + continuity of φ give compact K ⊂ E ∩ I with φ(|K|) ≥ φ(|E ∩ I|)/2 > 0 (so |K| > 0); then
  |I| ≤ κ_1 φ(|K|) = κ_1|K|^cΛ_K^{−2(1−c)}, |K| ≤ |I| ≤ 1/8 < e^{−2}, u ≤ −δ on K. These are exactly the hypotheses of
  Lemma 1.2, so u ≤ −cδ on the closed interval I, i.e. I ⊂ F. ✓
- (c) The parent I* is not good and |E ∩ I*| ≥ |E ∩ I| > 0, so it fails the length condition: 8|I| = |I*| >
  (κ_1/2)φ(|E ∩ I*|) ≥ (κ_1/2)φ(|E ∩ I|). ✓
- Conclusion: |F| ≥ |∪𝒥| = Σ|I| ≥ (κ_1/16)Σφ(|E ∩ I|) ≥ (κ_1/16)φ(|E|), κ_1/16 = 4^{−c}e^{−2/δ_0}/32 = κ_2. All sums are finite
  (Σ|I| ≤ 1). ✓

Quantifiers: c ∈ (0,1) and δ_0 > 0 fixed; the bound holds for every admissible u (any compactly supported μ ≥ 0 of mass ≤ 1,
support anywhere in ℂ, atoms on [0,1] allowed), every δ ≥ δ_0 and every value 0 < |E| ≤ e^{−2}; κ_2 depends only on (c, δ_0).
Nothing in the proof uses more than u ≤ 0 pointwise on [0,1], u ≤ −δ pointwise on E, μ(ℂ) ≤ 1. **VALID.**

Corollary 1.4 (checked in passing): max_y y²e^{−εy/2} = (4/(eε))² at y = 4/ε, and the threshold algebra is right. VALID.

## 5. The sharpness claim — VALID WITH FIXES

**(i) δ = 1 (blind §3).** Re-derived every identity of Lemmas 3.1–3.3 (V = e^α, W_0 = e^A, Y = S/Δ in constructor B's
notation; the formulas x = (W_0 − V)(W_0V − 1)/(V(W_0+1)²), f'(V) = W_0(V−1)²/(V(W_0V−1)(W_0−V)), the identity
(W_0²+1) − m(W_0²−1) = 2W_0, B'(V) = (1−m²)(V−1)/(V((1+m)V − (1−m))) ∈ [0,(1−m)/V], the bound
W_0(W_0+1)²/(W_0−1) = 2(1+m)/(m(1−m)²) ≤ 12/m for m ≤ ½, and β ≤ 1.5 log 3 + 1/e < 2.02). Proposition 3.4 and Theorem 3.5 follow
as written; in particular e^{−β/m} = W_0^{−(1+m)/m}(2m/(1−m))² = 4m²e^{−2}(1 + O(m)) and mL → 1 give the limit (2/e)^{2(1−c)}.
Correct. The blind's numerics reproduce exactly (range 0.6898–1.9072 over m ∈ [0.005, 0.2], c ∈ {¼, ½, ¾}; ρ_m/(4m/e²)^{1−c} ≤ 1.08
for m ≤ 0.01).

**(ii) Any fixed δ > 0 (the blind's unproved parenthesis "the same computation works at any fixed δ").** True, by either route:
- Constructor B, Theorem 3(b) (audited VALID in `audit_hostile_N146.md`; I re-checked steps (1)–(6): positivity m²/x ≤ 1, the
  inversion formula for U^{ν̃}, τ' = cosh log(S/Δ), f'(0) = m coth(A/2) − 1 = 0, f'' > 0, the two-sided bounds via
  log Y ≤ arccosh Y ≤ log 2Y and A ≤ 4m, and (64/3)e^4 < 1165): for every δ > 0 and m ≤ ½ with m(4 + 2 log(1/m)) ≤ δ,
  |{u_m ≤ −cδ}| ≤ 1200 (δ/log(1/|E_m|))^{2(1−c)} |E_m|^c.
- The blind's own route: Proposition 3.4 holds for every t > 0 with e^{12e^{−t/m}} in place of e^{12e^{−c/m}} (the proof only
  uses x_t ≤ m²e^{−t/m}); for t ∈ [cδ, δ] the factor is e^{O(e^{−cδ/m})}, L = log(e/|E|) = 1 + (δ+β)/m + o(1), mL → δ, hence
  |F| / (|E|^c L^{−2(1−c)}) → (4δ²e^{−2})^{1−c} = (2δ/e)^{2(1−c)}.
- Numerically (`h3_anydelta.py`, 60 digits, closed form checked against quadrature of U^μ + C to 15 digits and u = 0 on [m²,1]
  to 10^{−60}): |F|/φ(|E|) → (2δ/e)^{2(1−c)} for δ ∈ {¼, 1, 4}, c ∈ {0.1, ½, 0.9}; e.g. δ = 4, c = ½: 3.332, 3.015, 2.954, 2.944
  at m = 10^{−1}, …, 10^{−4}, limit 8/e = 2.943; δ = ¼, c = 0.1: 0.4916, 0.0882, 0.0525, 0.0481, limit 0.0475.

**(iii) What exactly is proved.** For every c ∈ (0,1) and δ > 0 there are s_1(c,δ) > 0 and constants such that, for
0 < s ≤ s_1,
  κ_2(c, δ) φ(s) ≤ inf{ |{u ≤ −cδ}| : u admissible, |{u ≤ −δ}| = s } ≤ 1200 δ^{2(1−c)} φ(s),
with κ_2(c,δ) = 4^{−c}e^{−2/δ}/32 (Theorem S with δ_0 = δ) and the upper constant improvable to (2δ/e)^{2(1−c)}(1 + o(1)).
Two points need to be said in the write-up (fixes F2–F4):
- F3: to get **every** small value s of |E| (not only a sequence), note that m ↦ |E_m| = x_δ(m) is continuous on (0, ½]
  (u_m(x) is jointly continuous in (m, x) on {0 < x < m²} and strictly increasing in x, so the root x_δ(m) depends continuously
  on m) and tends to 0 as m → 0 (|E_m| ≤ (16/3)m²e^{−δ/m}); by the intermediate value theorem every s ∈ (0, |E_{m_0}|] is
  attained, m_0 = m_0(δ) the largest m ≤ ½ with m(4 + 2 log(1/m)) ≤ δ. (Numerically m ↦ |E_m| is even increasing on a 200-point
  grid at δ = 1, 4.)
- F4: the constants depend on (c, δ), **not** on (c, δ_0) uniformly in δ ≥ δ_0: the upper constant grows like δ^{2(1−c)} while
  κ_2 is fixed, so Theorem S and Theorem 3 together do not determine the sharp order uniformly in δ ∈ [δ_0, ∞). The correct
  sentence is "for each fixed c ∈ (0,1) and δ > 0 the minimal |F| is ≍_{c,δ} |E|^c (log(1/|E|))^{−2(1−c)} as |E| → 0".
  (§7 shows how the δ-dependence can be made explicit and uniform.)
- F2: replace the blind's parenthesis "(The same computation works at any fixed δ; it is not written out here.)" by the
  computation in (ii) or by a citation of constructor B's Theorem 3(b).

## 6. Numerical attack (evidence only; `code_hostile_N146_S/`, outputs `*_out.txt`)

All runs used `nice -n 10` with one thread each (at most two at a time).
- **Reruns of `code_blind_N146/`:** `h3_extremal.py`, `spreading_check.py`, `lemma_algebra_check.py` reproduce the blind's §4
  numbers exactly (`rerun_blind_*_out.txt`). The algebra check is vacuous for δ_0 ≲ 3·10^{−3} (underflow, §3); repaired in
  `lemma12_logspace.py`.
- **Extremal family at general δ** (`h3_anydelta.py`): see §5(ii) and §3. The Theorem S slack |F|/(κ_2 φ(|E|)) along the family is
  between 157 (δ = 1, c = 0.1) and 3·10^5 (δ = ¼, c = 0.9): κ_2 is conservative by two to five orders of magnitude.
- **Hostile search for small |F|/φ(|E|)** (`random_configs.py`, `perturbed_endpoint.py`; δ ∈ {½, 1, 2}, c ∈ {¼, ½, ¾}; sublevel
  sets resolved down to lengths e^{−700} via log-distance parametrisation near atoms; only |E| ≤ e^{−2}):
  - atoms m at 0 and 1−m at 1 (catalog configuration): min ratio 1.28–2.85;
  - atoms m at 0 and 1−m at 2 (first-pass family O2′): min ratio 1.29–8.8;
  - 1500 random configurations (1–6 atoms; real, at 0, or complex with |Im| ≥ 0.02; total mass in [0.3,1]): min ratio 1.12–2.64;
  - the endpoint example discretised as x^{mn}·P(x) with n ∈ {100, 400} equal atoms at the quantiles of the continuous part
    (polynomial-type potentials): min ratio 0.50 (δ = ½, c = ¼) to 2.30, tracking the exact family at the same m, so polynomials
    realise the same order;
  - perturbations of the endpoint example (atom moved to p_0 ∈ {−10^{−3}m², −0.1m², 0.1m², 0.5m²}; support [b,1] with
    b ∈ {0.5, 0.8, 1.25, 2}·m² and reflected mass √b): moving the atom outside [0,1] empties E, moving it inside or changing b
    only **increases** the ratio (e.g. δ = 1, c = ½, m = 0.1: 1.12 for the exact example, 1.55–1.69 with p_0 > 0, 1.20–1.37 with
    b > m²); the rows with b < m² are exact examples with parameter √b. A first version of this run reported ratio 0 at
    log|E| = −709.09: an overflow artefact of my own code (1/x for x < 10^{−308}), fixed and superseded by
    `perturbed_endpoint_out.txt`.
  - Minimum of |F|/(κ_2φ(|E|)) in this search: 263; along the exact endpoint family (`h3_anydelta.py`) it is 157 (δ = 1,
    c = 0.1, m = 10^{−4}), the smallest value seen anywhere. Nothing approaches the bound of Theorem S, and nothing beats the
    exact endpoint family, whose ratio tends to (2δ/e)^{2(1−c)}; this is consistent with the blind's Remark 3.7 (the endpoint
    example maximises the background at an atom at 0).

## 7. A strengthening noticed during the audit (Theorem S′; not part of the audited claim)

The blind's Remark 1.5 (take R = ρ²/Λ²) can be pushed to remove δ_0 altogether and to produce exactly the δ-dependence of the
extremal example. I checked the following proof line by line and numerically; it has **not** been independently audited.

**Lemma 1.2′.** Let c ∈ (0,1) and δ > 0 (any). Let K ⊂ [0,1] be compact, u ≤ −δ on K, 0 < k = |K| ≤ e^{−2}, Λ = log(1/k),
σ := min{(1−c)δ/Λ, ½}, κ′ := 4^{−c}e^{−2}/2. If K ⊂ I ⊂ [0,1] and |I| ≤ κ′ k^c σ^{2(1−c)}, then u ≤ −cδ on I.

*Proof.* Apply Lemma 1.1 with R = σ² ≤ ¼, M = 2σ. Since k ≤ ℓ ≤ κ′k^cσ^{2(1−c)}, we get k ≤ κ′^{1/(1−c)}σ² and then
ℓ ≤ κ′^{1/(1−c)}σ² ≤ R/2 (as κ′ < 2^{−(1−c)}). Next (1−c)M/(M+δ) ≤ 2(1−c)σ/δ ≤ 2(1−c)²/Λ =: τ/Λ with τ ≤ 2. As in the blind's
proof, (∗) with c + τ/Λ in place of c + 2/(Λδ_0) follows from log(1/ℓ) ≥ cΛ + τ + log(2·4^c) + 2(1−c) log(1/σ), which is
implied by ℓ ≤ e^{−2}(2·4^c)^{−1} k^c σ^{2(1−c)} = κ′k^cσ^{2(1−c)}. ∎

**Theorem S′.** For c ∈ (0,1), every admissible u, every δ > 0 and 0 < |E| ≤ e^{−2},
  |{u ≤ −cδ}| ≥ (4^{−c}e^{−2}/32) · |E|^c · min{(1−c)δ/log(1/|E|), ½}^{2(1−c)}.

*Proof.* The covering argument of Theorem S verbatim with φ_δ(t) := t^c min{(1−c)δ/log(1/t), ½}^{2(1−c)} and κ′ in place of
κ_1: φ_δ is continuous and strictly increasing; φ_δ(t)/t is the minimum of two nonincreasing functions on (0, e^{−2}], hence
nonincreasing, so φ_δ is subadditive there; φ_δ(t/2)/t → ∞; φ_δ < 1. ∎

Consequences (if confirmed): (a) Theorem S′ implies Theorem S with κ_2 replaced by 4^{−c}e^{−2}min{(1−c)δ_0, 1}^{2(1−c)}/32,
i.e. a power of δ_0 instead of e^{−2/δ_0} (the blind's Remark 1.5). (b) With constructor B's Theorem 3(b), for every δ > 0 and
0 < s ≤ s_1(c, δ) (s_1 as in F3, also taken so small that (1−c)δ/log(1/s) ≤ ½):
  (4^{−c}e^{−2}/32)(1−c)^{2(1−c)} ≤ inf{|F| : |E| = s} / ( s^c (δ/log(1/s))^{2(1−c)} ) ≤ 1200,
with constants depending on c only; the extremal family gives the limit (2/e)^{2(1−c)} for the middle quotient. So the sharp order
becomes |E|^c (δ/log(1/|E|))^{2(1−c)}, uniformly in δ, in the regime covered by the example. (c) It is consistent with H2:
as δ → 0 the bound tends to 0. Numerics (`uniform_variant_check.py`): 30 000 random parameter sets with δ ∈ [10^{−6}, 10^6]
(10 311 non-vacuous) give no violation of ℓ ≤ R/2 or of θ ≥ (M+cδ)/(M+δ); on the endpoint family for
δ ∈ {0.01, 0.1, 1, 10, 100} Lemma 1.2′ holds whenever non-vacuous, the slack of Theorem S′ is ≥ 324, and
|F|/(|E|^c(δ/Λ)^{2(1−c)}) → (2/e)^{2(1−c)} (e.g. δ = 100, c = ¼: 0.6546, 0.6334, 0.6315, 0.6312 → 0.6311).
Recommendation: if the project wants the uniform statement, give Lemma 1.2′/Theorem S′ their own audit; otherwise record
Theorem S as audited.

## 8. Novelty

**Searches done (2026-12-08, this audit; complementary to `audit_hostile_N146.md` §6, which covered the |E|^{c+ε} question).**
- OpenAlex (`openalex_citing_out.txt`, `openalex_abstracts_out.txt`): works citing BNS (W1784963091): still 4 (Yomdin 2011,
  Pleśniak 2013, Hedenmalm–Wennman 2018, a 2022 review), none on potentials. Works citing Erdélyi–Li–Saff, *Remez- and
  Nikolskii-type inequalities for logarithmic potentials*, SIAM J. Math. Anal. 25 (1994) (W1968097151): 21, all titles read; the
  relevant ones were inspected: Lubinsky 1997 (small values of polynomials: Cartan, Pólya; upper bounds for sublevel sets) and
  1999 (capacity of {|P| ≤ ε^n} under L_p normalisation; upper bounds), Andrievskii 2001 (Remez-type inequality in terms of
  capacity: sharp bound of e^{−U} when the capacity of the set where it is ≤ 1 is known), Andrievskii 2005/2006 and
  Andrievskii–Ruscheweyh 2006 (pointwise/local Remez-type inequalities on arcs and in the disc), Ganzburg 2001, Eichinger–Yuditskii
  2021 (pointwise Remez inequality). Works citing Brudnyi, *Local inequalities for plurisubharmonic functions*, Ann. of Math. 149
  (1999) (W2160773544): 35, all titles read (Bernstein/Remez/Markov inequalities, BMO-type properties of subharmonic and psh
  functions, volumes and covering numbers of sublevel sets, sampling, Lelong numbers); Nazarov–Sodin–Volberg 2003 and Brudnyi 2002,
  2009 bound sublevel volumes **from above**. Works citing Eichinger–Yuditskii: 4, on Chebyshev/residual polynomials.
- arXiv API, 20 queries on abstracts (`arxiv_search_out.txt`): `"local Remez"` (1, unrelated: (s,p)-valent functions);
  `Remez ∧ "logarithmic potential"`, `Remez ∧ subharmonic`, `Remez ∧ "incomplete polynomials"`, `sublevel ∧ "incomplete
  polynomials"`, `sublevel ∧ "logarithmic potential"`, `sublevel ∧ subharmonic ∧ interval`, `"two-constant" ∧ capacity ∧
  "Lebesgue measure"`, `"two constants theorem" ∧ polynomials`, `Bernstein-Walsh ∧ Remez`, `Remez ∧ "square root" ∧ endpoint`,
  `"Bernstein quasianalytic"`, `"Remez inequality" ∧ sharp ∧ "small sets"`, `"measure of the set where" ∧ polynomial ∧ small`,
  `Remez ∧ lemniscate ∧ measure` (all 0); `"level sets" ∧ "logarithmic potentials"` (1, unrelated); `"small values" ∧ polynomials
  ∧ interval ∧ measure` (1, unrelated); `"distribution function" ∧ "logarithmic potential"` (13, physics/orthogonal polynomials,
  unrelated); `"spreading lemma"` (5: BNS and four unrelated); `Borichev ∧ Sodin` (5, unrelated topics).
- Web (6 searches): the statement of Andrievskii's local Remez-type inequality (J. Anal. Math. 100 (2006) 323–336; review text
  not accessible; his survey arXiv:math/0601680, §3, states the Remez-type inequalities for exponentials of potentials in the
  regime where the exceptional set |{Q > 1} ∩ L| is **small**, with the square-root endpoint effect ((1+√(2u))/(1−√(2u)))^{ν(ℂ)});
  BNS + sublevel + potentials; two-level comparison of polynomial sublevel sets; local Remez + two-constants + capacity;
  incomplete polynomials + sublevel sets; recent solutions of the BNS problem. Only BNS itself addresses the two-level question.
  BNS (§2) call the "ideal" spreading statement |I| ≤ |E|^c 2^{1−c} "too good to be true", prove |I| ≤ |E|^{1/(2−c)+ε} for
  general E and |E|^{c+ε} for intervals E.

**Verdicts.**
- **Theorem S** (|F| ≥ κ_2|E|^c(log(1/|E|))^{−2(1−c)}): **NEW AS FAR AS WE CAN TELL.** No statement of this kind (any two-level
  lower bound with the exponent c and an explicit logarithmic factor) was found; BNS conjectured only |E|^{c+ε}.
- **Lemma 1.2** (sharp spreading lemma): **NEW AS FAR AS WE CAN TELL as a statement**; applied to (1/n) log|P| it improves BNS's
  polynomial spreading lemma from |E|^{1/(2−c)+ε} (general E) to the sharp |E|^c(log(1/|E|))^{−2(1−c)}, and it identifies the
  correct form of the BNS "ideal statement". The method (two-constants theorem with the Bernstein–Walsh majorant, Frostman, and
  cap K ≥ |K|/4) is classical and close in spirit to Remez-type inequalities in terms of capacity (Erdélyi–Li–Saff 1994,
  Andrievskii 2001, Brudnyi 1999), so it should be presented as a short classical argument, not as a new technique.
- **Sharp order** (Theorem S + the endpoint example): **NEW AS FAR AS WE CAN TELL.** The extremal measure itself is known (Lorentz's
  incomplete polynomials: Saff–Varga 1979, Mhaskar–Saff 1985), as already recorded in `audit_hostile_N146.md` (F2 there).
- Lemmas 0.1, 0.2, 1.1: **KNOWN/standard** (Lemma 0.1 is the elementary bound g_{[−1,1]}(w) ≤ √(2 dist(w,[−1,1])), sharp at
  the endpoints; Lemma 0.2 is the Bernstein–Walsh lemma for potentials; Lemma 1.1 is a two-constants estimate).
- Related work to cite: BNS 2004; Erdélyi–Li–Saff 1994; Brudnyi 1999; Andrievskii 2001 and his survey (arXiv:math/0601680, §3);
  Saff–Varga 1979, Mhaskar–Saff 1985 for the extremal measure.

## 9. Issues and fixes (all minor and fully specified; none affects a proof)

- **F1 (cosmetic, Lemma 0.2).** Replace the appeal to the extended maximum principle with exceptional point ∞ by the ε-trick of §1
  (or note that s is bounded above near ∞ and argue on D ∩ {|z| < r}). No change to the statement.
- **F2 (sharpness at general δ).** Replace "(The same computation works at any fixed δ; it is not written out here.)" by: "For any
  fixed δ > 0, Proposition 3.4 holds for all t > 0 with the factor e^{12e^{−t/m}}; hence along the family
  |F|/(|E|^c log(e/|E|)^{−2(1−c)}) → (2δ/e)^{2(1−c)}. Alternatively, constructor B's Theorem 3(b) gives
  |F| ≤ 1200(δ/log(1/|E|))^{2(1−c)}|E|^c whenever m(4 + 2 log(1/m)) ≤ δ."
- **F3 (every small value of |E|).** Add: "m ↦ |E_m| is continuous on (0, ½] (joint continuity and strict monotonicity of u_m(x)
  in x on (0, m²)) and tends to 0, so every s ∈ (0, |E_{m_0(δ)}|] is the value of |E| for some u_m."
- **F4 (constants).** State the two-sided result as "for each fixed c ∈ (0,1) and δ > 0, inf{|F| : |E| = s} ≍_{c,δ}
  s^c (log(1/s))^{−2(1−c)} as s → 0, with lower constant 4^{−c}e^{−2/δ}/32 and upper constant 1200δ^{2(1−c)}"; do not claim
  constants depending only on (c, δ_0) for the upper bound. (Theorem S′ in §7 would make both constants depend on c only, after the
  factor (δ/log(1/s))^{2(1−c)} is pulled out.)
- **F5 (numerics note, §4 of the blind file).** The random algebra check is vacuous for δ_0 ≲ 3·10^{−3} (κ_1 underflows); say
  so or use the log-space version. Evidence only.
- **F6 (citation number, (P3)).** Cite cap K ≥ |K|/4 for compact K ⊂ ℝ as Ransford Thm 5.3.2(c) (not 5.3.5, which appears to be
  the planar-area bound), after checking the book; or cite Pólya–Szegő / give the one-line contraction proof of §1.

## 10. Recommendation

- Lemma 1.2: **VALID**. Theorem S: **VALID**. Sharpness claim: **VALID WITH FIXES** (F2–F4, wording only). Overall
  **VALID WITH FIXES**; no gap.
- This audit is part (a) of the standard in `ROLES.md`. Once an independent fresh agent's blind reconstruction (from the
  hypotheses and the conclusion of Theorem S only) also rates it VALID, Theorem S can be recorded as **verified**, together
  with the sharp order "for fixed c and δ the minimal |{u ≤ −cδ}| is ≍_{c,δ} |E|^c(log(1/|E|))^{−2(1−c)}" (lower bound Theorem S;
  upper bound constructor B's Theorem 3, verified earlier). This answers BNS's §6.2 Problem ("estimate from below") with the exact
  order, not only the |E|^{c+ε} conjecture. Novelty: new as far as we can tell; present the method as classical (two-constants,
  Bernstein–Walsh, capacity of linear sets) and cite Erdélyi–Li–Saff, Brudnyi, Andrievskii and the incomplete-polynomial literature.
- Optional: audit Theorem S′ (§7), which would make the sharp order explicit and uniform in δ (|E|^c(δ/log(1/|E|))^{2(1−c)}) and
  replace e^{−2/δ_0} by a power of δ_0.

Finished 2026-12-08 21:29 UTC.
