# AUDIT — flotation-homothety (P144-Q1 / N123)

## Claims under audit (constructor A, finished 2026-12-08 07:18 PT; `constructor_A.md`)
No counterexample. **Theorem 9**: if origin-symmetric planar K_n satisfy K_n^{D_n} = λ_nK_n with D_n → 1/2 and, after linear maps, converge in C² to a C²_+ body
K_0, then K_0 is an ellipse; **Corollary 10**: the continuation route from smooth non-elliptic Radon bodies to symmetric counterexamples fails (exact
obstruction k(x) = k(x*) at order λ², with k(x)k(x*) = c^{−4}); compactness form. Ingredients: Lemma 1 (cap-area reformulation; planar Meyer–Reisner identity;
midpoint characterization), Proposition 2 (limits are Radon bodies), Lemmas 3–4 (uniform second-order expansion, Ψ₂ = −h³κ_y/(6a³)), Lemmas 5–7 (conjugacy
involution; centro-affine relation), Lemma 8 (quadratic defect). Numerics: solves started at Radon bodies converge back to the disc. Main gap: Lemma L* (local
rigidity near ellipses uniform as D → 1/2); non-smooth Radon limits (e.g. the affine-regular hexagon) remain a possible source of counterexamples.

## Launched (2026-12-08 07:20 PT)
- Hostile audit (all claims + literature): bc-44fc5471… → `audit_hostile.md`.
- Blind reconstruction, level 1 (G1 = Lemma 1, G2 = Prop. 2, G3 = Lemma 4, G4 = Lemmas 5, 7, G5 = Lemma 8, G6 = Theorem 9 + Cor. 10): bc-df539bbb… →
  `blind_reconstruction.md`.

## Hostile audit (bc-44fc5471…, `audit_hostile.md`), finished 2026-12-08 07:47 PT — recorded by the coordinator
No gap; **overall VALID WITH FIXES**. Lemma 1 VALID WITH FIXES (F1: the uniform slope bound in the approximation step needs a corrected justification);
Proposition 2, Lemmas 3–8 VALID (Lemma 6 only a formal tool); **Theorem 9 VALID** (simplification: Lemma 8 is not needed — the trivial F ≥ F∘ψ suffices; the
C²_+ hypothesis on K₀ is redundant); Corollary 10 VALID WITH FIXES (F2: "every C² neighbourhood …" is false as written — replace by "there exist η, ε > 0 such
that …"; F3: "the continuation route fails in the C² topology"). Independent numerics confirm the key identities (c⁴k(x)k(x*) = 1 to 10⁻¹⁰ on an exact
non-elliptic Radon body). Novelty: Theorem 9, Corollary 10 and the single-body corollary NEW AS FAR AS WE CAN TELL; Proposition 2 known (Zawalski 2025);
Lemma 1(b) known (Meyer–Reisner 1991); Lemma 5 classical; Lemma 7's identity unstated but follows in one line from Balestro–Martini–Teixeira 2018 (cite it);
residual risk: Marcondes–Stancu 2026 read in abstract only.
Status: hostile passed.

## Blind reconstruction, level 1 (bc-df539bbb…, `blind_reconstruction.md`), finished 2026-12-08 07:48 PT — recorded by the coordinator
All six claims **VALID** with complete own proofs (numerics evidence only): G1 (Lemma 1; key step: for symmetric K the cap reflected through the chord midpoint
stays inside K, so every support line of K_δ cuts off exactly δ; the parenthetical needs λ ∈ (0,1); strict convexity suffices); G2 (Prop. 2; (a) even
‖Φ_λ − Φ₀‖ ≤ λR²/2 for every λ); G3 (Lemma 4; "common modulus" read as a modulus of ∂²_u on |u| ≤ r/2 with λ ≤ r/(2R)); G4, G5 (Lemmas 5, 7, 8; C_*
explicit); G6 (Theorem 9 + Corollary 10: on the limit body G3 and G5 force k(p) = k(p*), and G4 gives k(p)k(p*) = c⁻⁴, so k is constant and K₀ is an
ellipse). No substantive repair.

## Coordinator's verdict (2026-12-08 07:48 PT)
**VERIFIED (hostile audit + blind reconstruction): Theorem 9** — C² limits (after linear normalisation) of origin-symmetric planar solutions of K^D = λK with
D → 1/2 are ellipses; **Corollary 10** (with F2, F3) — the continuation route from smooth non-elliptic Radon bodies to symmetric counterexamples fails in the
C² topology; compactness form. Supporting: Lemma 1 (with F1), Proposition 2 (known: Zawalski 2025), Lemmas 3–8. Credits: Meyer–Reisner 1991 (Lemma 1(b)),
Zawalski 2025 (Prop. 2), Balestro–Martini–Teixeira 2018 (Lemma 7's identity follows in one line). **N123 PARTIAL**: the symmetric global case for a single D,
local rigidity uniform as D → 1/2 (Lemma L*) and non-smooth Radon limits remain open.


## Second pass (constructor B, finished 2026-12-08 13:50 PT; `constructor_B.md`, md5 607831ba831a06ef4fd184e898af675e, commit 9e47c29f)
Claims: **Theorem B** — (a) if h_K = 1 + f with f ∈ C⁹, f̂_0 = f̂_{±2} = 0, ‖f‖_{C⁹} ≤ Γ_0 = 2·10⁻⁶, and K^D = λK for some D ∈ (0, ½), λ ∈ (0, 1/5], then
K = B; (b) there is an absolute γ > 0 such that every origin-symmetric K with K^D = λK for some D near ½ and ‖h_{AK} − 1‖_{C⁹} < γ for some A ∈ GL(2)
is an ellipse (Problem `prob:local` of the published paper answered positively with m = 9, ε = 1/25). Corollaries (C1) (C^{9,α}-bounded classes as
D → ½) and (C2) (with ANRSY Thm 1.1: a neighbourhood uniform on [D_0, ½)). Mechanism: Φ_λ − Φ_0 = λ²𝓔_λ exactly; for solutions Lemma lem:FFpsi gives
𝒢 = 𝓔_λ∘ψ − 𝓔_λ ≥ 0, and ∫𝒢ψ′ = ∫𝓔_λ(1 − ψ′) is quadratic in f; multipliers m_k/λ² ≥ 16/π² on k ≡ 2 (mod 4), m_k ≥ √3/2 − 1/3 on k ≡ 0 (mod 4);
|f̂_k| ≤ 1416‖f‖²_{C³}; interpolation forces f = 0. Gaps: m < 9 (m = 2), non-smooth limits, Question (Q) at a single D.
- Hostile audit B (bc-6726f3f0…, `audit_hostile_B.md`, md5 8ba79e30…), finished 14:24 PT: overall **VALID WITH FIXES**. (P0)–(P10) VALID (Lemma
  lem:FFpsi applies at positive λ because Φ_0 = c − λ²𝓔_λ holds exactly); Lemmas B0–B6 VALID; Theorem B(a) VALID (C_* = 1415.17 ≤ 1416, threshold
  2.28·10⁻⁶ > 2·10⁻⁶, 16/π² right, all bounds uniform in λ); Theorem B(b) and (C1) VALID WITH FIXES; (C2) VALID. Fixes: **F1** ½ − 12/25 = 1/50, so
  the stated range of B(b) does not match ε = 1/25 (used in (C1)); the proof's own bound covers D > 23/50 — restate B(b) with D ∈ (23/50, ½)
  (recommended; then ε = 1/25 is right); F2 "Theorem thm:main is not used" is false for (C1) (used via cor:compact); F3 in B5 ‖S‖ < 3η → ≤; F4 ledger
  row 10: 1359, not 1358; optional: state the sum-norm convention in §3. Novelty: Theorem B(a), B(b), (C1), (C2) NEW AS FAR AS WE CAN TELL (works
  citing ANRSY, arXiv, web; the 2026 flotation survey not read). `code_B/` reruns byte-identically; independent numerics agree.
- Blind reconstruction B, level 1 (bc-9d68efbc…, `blind_reconstruction_B.md`, md5 6f9bf950…), finished 14:51 PT: H1 (Problem prob:local, positive
  answer) **VALID** with m = 5 (so m = 9 a fortiori) and ε = 1/25 (the direct argument covers every ε ≤ 1/9; with ANRSY any ε < ½), γ absolute (not
  explicit only because some smoothness/interpolation constants were not evaluated), by a different route: exact identities before linearising —
  0 ≤ F − F∘ψ ≤ C(F′)² and a new identity q·(q∘ψ) = F⁴/(1 + e₁) (checked numerically) — force rh³ ≈ const and d₂ ≲ λ²(d₄ + d₃²); interpolation with
  the C⁵ bound gives d₂ ≲ γλ³; only then linearise at the disc, with a derivative-free remainder and |m_k| ≥ 1.4λ². H2 (uniform neighbourhood on
  [D_0, ½)) **VALID**: γ(D_0) = min{γ_H1, γ_ANRSY([D_0, ½ − 1/9])}, ANRSY Thm 1.1 used exactly as stated (sup-norm closeness, compact D-interval).

## Coordinator's verdict, second pass (14:52 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Theorem B** — Problem `prob:local` of the published paper has a positive answer: there is an
absolute γ > 0 such that every origin-symmetric planar convex body K with K^D = λK for some D ∈ (23/50, ½) and ‖h_{AK} − 1‖_{C⁹} < γ for some
A ∈ GL(2) is an ellipse (normalised form, Theorem B(a): ‖f‖_{C⁹} ≤ 2·10⁻⁶ with f̂_0 = f̂_{±2} = 0 forces K = B); **(C1)** rigidity in every
C^{9,α}-bounded class as D → ½; **(C2)** with ANRSY Thm 1.1, for every D_0 ∈ (0, ½) a C⁹-neighbourhood of the ellipses, uniform for D ∈ [D_0, ½), in
which every solution is an ellipse. Fixes F1 (range (23/50, ½), matching ε = 1/25), F2–F4. NEW AS FAR AS WE CAN TELL. The blind reconstruction's
m = 5 has one proof only (not used in the recorded statement). **N123 stays PARTIAL (stronger):** the symmetric global case for a single D, smaller m
(m = 2) and non-smooth Radon limits such as the affine-regular hexagon remain open. Paper: version 2 of `paper/flotation-homothety/`.

## Third pass (constructor C, finished 2026-12-08 18:31 PT; `constructor_C.md`, md5 c3362979bd3b9b75232202b28a1bbf2f, commit 387cc494)
Claims: **Theorem C4** — (a) normalised: h_K = 1 + v, v ∈ C⁴, v̂_0 = v̂_{±2} = 0, ‖v‖_{C⁴} ≤ Γ₄ = 1.37·10⁻⁴, K^D = λK for some D ∈ (0, ½) and
λ ∈ (0, 0.4] ⇒ K = B; (b) GL(2) form: K^D = λK with D ∈ (½ − 1/9, ½) and ‖h_{AK} − 1‖_{C⁴} < γ₄ = 3.8·10⁻⁷ for some A ∈ GL(2) ⇒ K is an ellipse
centred at the origin (explicit; second pass: C⁹, D ∈ (23/50, ½), γ not explicit). Ingredients: Proposition A (expansion step at C⁴,
d₂ ≤ 189.3λ²d₄; Lemma X by interval arithmetic) and the new **Proposition C′** (linear step from d₂ ≤ min{0.01, 0.026λ²} alone, no condition on
d₁/λ³; duality on the degenerate Fourier modes), so no interpolation is needed. Also: variant λ ≤ ½ (ε = 0.152, γ₄ = 1.95·10⁻⁷); Theorem C5;
explicit normalisation constants C₄ ≤ 357.6, C₅ ≤ 1394, C₉ ≤ 1.74·10⁸; explicit γ ≥ 1.15·10⁻¹⁴ for the second pass's m = 9 theorem; the C⁴
statement on (D₁, ½) via ANRSY Theorem 1.1. Gaps: m = 3 fails in this scheme by a factor 1/λ at frequencies near 1/λ (two-scale estimate missing);
m = 2 no foothold.
- Hostile audit C (bc-418b0997…, `audit_hostile_C.md`, md5 db8343e491428dab03ae8b9dcbdd2934), finished 19:06 PT: overall **VALID WITH FIXES**, no
  fatal or serious issue, thirteen minor fixes (§2). C4(a) VALID; C4(b) VALID (λ < 0.3493); Prop C′ VALID and new (Lemma L needs a one-line C²
  justification, fix m6); variant VALID WITH FIXES (C_A′ = 310.02, so c₀′ must be 0.02173, not the rounded 0.0217); C5 VALID (second proof: add
  d₂ ≤ η₀ to Prop C; γ₅′ from the unrounded Γ₅); C₄, C₅ (holds at s = 2.742, not 2.75), C₉ VALID WITH FIXES; m = 9 γ ≥ 1.15·10⁻¹⁴ VALID; the C⁴
  statement on (D₁, ½) VALID (ANRSY Thm 1.1 within its hypotheses). `code_C/` reruns byte-identically; every constant reproduced independently.
- Blind reconstruction C, level 2 (bc-d73f5ffa…, `blind_reconstruction_C.md`, md5 20108239c8af29feef8e3914ccd2f7cc), finished 19:15 PT, from
  `blind_statements_C.md` only: Theorem C4(a), (b), Prop C′ and Prop A **all proved**, with better constants certified in outward-rounded interval
  arithmetic: C_A = 15.36, c₀′ = 0.63, Γ₄ = 0.01 (capped only by the hypothesis d₄ ≤ 0.01), C₄ ≤ 95.19 for η ≤ 10⁻⁴, γ₄ = 10⁻⁴, ε = 1/9 (any
  ε ≤ 0.1223); variant λ ≤ ½: C_A = 22.21, c₀′ = 0.42, γ₄ = 10⁻⁴, any D > 0.3471. Not reached: C₄ ≤ 357.6 on the lemma's full range η ≤ 0.06
  (blind: 483.4), which the theorem never uses. No statement believed false.

## Coordinator's verdict, third pass (19:17 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Theorem C4** — every origin-symmetric planar convex body K with K^D = λK for some
D ∈ (½ − 1/9, ½) = (7/18, ½) and ‖h_{AK} − 1‖_{C⁴} < 3.8·10⁻⁷ for some A ∈ GL(2) is an ellipse centred at the origin; normalised form: v̂_0 = v̂_{±2} = 0,
‖v‖_{C⁴} ≤ 1.37·10⁻⁴ and λ ≤ 0.4 force K = B; **Proposition C′** (new); the variant with λ ≤ ½ (D ∈ (0.348, ½), γ₄ = 1.95·10⁻⁷, with c₀′ = 0.02173);
**Theorem C5**. Hostile only: the explicit normalisation constants (with fixes), the explicit γ ≥ 1.15·10⁻¹⁴ for the m = 9 theorem, and the C⁴
statement on (D₁, ½), which follows from C4(b) and ANRSY Theorem 1.1 exactly as the blind-verified item (C2) of the second pass. The blind's
better constants (Γ₄ = 0.01, γ₄ = 10⁻⁴) are blind-only. All fixes of `audit_hostile_C.md` §2 are to be applied in the paper. NEW AS FAR AS WE CAN
TELL (openness re-checked 2026-12-09). **N123 stays PARTIAL (stronger):** the symmetric global case for a single D, local rigidity in C^m for m < 4
(m = 2, 3) and non-smooth Radon limits such as the affine-regular hexagon remain open. Paper: version 3 of `paper/flotation-homothety/`.

## Fourth pass (constructor D; `constructor_D.md`, md5 2d8395a401d69e3d7c1f7eafe53a6ae1, commit 487c3a1f)
Target: local rigidity near ellipses in C^m, m < 4. Claims: Lemma D.1 (C⁴ enters the proof of thm:local only through (E3), (E4)); Lemmas D.2, D.3
(exact chord identities ∂_θb = −b∂_ub − u, ∂_θℓ = −∂_u𝒢, ∂_θ𝒢 = −∂_uℋ − uℓ; an exact formula for (Φ_λ − Φ₀)″ without fourth derivatives); Lemmas
D.4–D.6 ((E3′) ‖λ²𝓔″‖ ≤ 1.6348λd₃, (E4′) osc(𝓔 − Ψ₂) ≤ 1.7023λd₃, computer-assisted); Proposition D.7 (d₂ ≤ 100.75λd₃); **Theorem D.8** (C³: if
‖h_{AK} − 1‖_{C³} < 3.3·10⁻⁶(½ − D), D ∈ (7/18, ½), then K is an ellipse); **Theorem D.9** (C²: ‖h_{AK} − 1‖_{C²} < 1.37·10⁻³(½ − D)²); Lemma D.10,
Proposition D.11 (an explicit second-variation symbol: the order λ in (E3′), (E4′) cannot be improved; a uniform result must use frequencies
≳ 1/λ); Theorem D.12 (uniform C³ rigidity, conditional on (T1), (T2)).
- Hostile audit D (bc-9320307b…, `audit_hostile_D.md`, md5 e24702d5a7ce61b63983f12a1427ebb7), finished 10:32 PT: **VALID WITH FIXES; no fatal or serious
  issue.** Items 1, 3, 4 VALID; items 2, 5–8 VALID WITH FIXES; symbolic checks and interval re-certification confirm every identity and constant
  (C″_A ≤ 100.05, Γ₃ ≥ 2.599·10⁻⁴). Minor fixes: Φ₀ is C³, not only C² (false claim in D.2's corollary); three Γ′ bounds printed rounded down; the
  condition γ_u ≤ η₁ missing in D.12. **Novelty:** ANRSY (Rev. Un. Mat. Argentina 69 (2026)) already gives C⁰ local rigidity at every fixed D, hence
  C² and C³ local rigidity at fixed D qualitatively; new are the explicit neighbourhoods ∝ (½ − D) and (½ − D)², the exact chord identities, the C³
  forms of (E3), (E4) with the sharp order λ, and the obstruction (D.11); D.9's part (a) is the paper's prop:Cprime.
- Blind reconstruction D, level 1 (bc-3cb65634…, `blind_reconstruction_D.md`, md5 bd7c0120e3c49a7be31d11310638d6c4), finished 10:24 PT, from
  `blind_statements_D.md`: R1 (C⁴ only in (E3), (E4)), R2 (C³ forms with constants 0.6357 and 0.9770, better than claimed; order λ sharp: best
  constants ≥ 0.1215λ and 0.0139λ), R3 (Theorem D.8 with Γ₃ = 3.5·10⁻⁴, γ₃ = 5.3·10⁻⁶), R4 (Theorem D.9 with γ₂ = 1.5·10⁻³) — all **proved**, constants
  interval-certified, at least as good as claimed.

## Coordinator's verdict, fourth pass (10:33 PT)
**VERIFIED (hostile audit + blind reconstruction), with the fixes of `audit_hostile_D.md`, as an INCREMENTAL result:** explicit local rigidity near
ellipses in C³ and C² with neighbourhoods ‖h_{AK} − 1‖_{C³} < 3.3·10⁻⁶(½ − D) and ‖h_{AK} − 1‖_{C²} < 1.37·10⁻³(½ − D)² for D ∈ (7/18, ½) (qualitatively
known at each fixed D from ANRSY's C⁰ rigidity; new are the explicit sizes and their dependence on ½ − D); the exact chord identities; the C³ forms
of (E3), (E4) with the sharp order λ; and the obstruction showing that a uniform C³ (or C²) result must use the equation at frequencies ≳ 1/λ.
NEW AS FAR AS WE CAN TELL (incremental). Uniform C³ rigidity remains conditional on a tame cubic-remainder estimate. **N123 stays PARTIAL
(stronger).** Not added to the paper in the time available (the final paper is version 3); recorded on the problem sheet.

## Fifth pass (constructor E, finished 2026-12-10 03:44 PT; `constructor_E.md`, 650 lines, md5 0d6998a42ca36030e8cab710408c4821) — UNAUDITED
Claims (all [proved], constants interval-certified in `code_E/constants_E.py`, λ₀ = 2/5): Lemma E.1 (key identity: R(β₊(θ,u)) = u² + b², 𝒢 = ½[R∘β₊(u) − R∘β₊(−u)],
Φ_λ′ = ½ℓ(θ,u₁)h′ + [R(τ⁺) − R(τ⁻)]/(4λ), R = h² + h′²), Lemma E.2 (endpoint maps); **Theorem E.3 = (T2a′) = prob:tame**: ‖N_λ(f)‴‖ ≤ (3.7252 d₁d₃ + 4.1626 d₂²)/λ
+ 5.5059 d₁d₃, C_N ≤ 5.9276; **Prop. E.4 = (T2b)**: ‖G‖ ≤ C_L(κ)‖L_λG‖ for G without modes |k| ≤ ⌈κ/λ⌉, λ ≤ sin(κ/16), C_L ≈ 37κ⁻², C_L(0.091) ≤ 4478.3 (Neumann
series + Bohr–Favard above |k|β₀ = 3; band classes k ≡ 0, 2 mod 4, Poisson summation, Carlson inequality); **Prop. E.5 = (T1)** (two-scale, any split):
d₂ ≤ 2.2200λ²‖ϱ_<″‖ + 7.5917λ‖ϱ_>′‖ + 179.50λ²d₃ + 14.761λd₁d₂; **Theorem E.6 = Theorem D.12 (uniform C³ local rigidity)**: (a) normalised solutions with
‖f‖_C³ ≤ 2.29·10⁻⁷, λ ≤ 2/5, are the disc; (b) K^D = λK, D ∈ (7/18, ½), ‖h_AK − 1‖_C³ < 1.87·10⁻⁹ ⟹ ellipse, uniformly in D (the paper's C⁴ theorem with C³).
Uses the paper's set-up lemmas and the verified fourth-pass Lemmas D.2–D.4, Prop. D.7, Thm D.8. Numerics: ratios to the proved bounds ≤ 0.97.

## Launched (2026-12-10 03:50 PT)
- Hostile audit E (bc-a86d351b…) → `audit_hostile_E.md` (code in `code_hostile_E/`).
- Blind reconstruction E, level 1 (`blind_statements_E.md`: R1 key identity, R2 tame remainder, R3 high-frequency inversion, R4 two-scale step, R5 uniform C³
  rigidity; bc-bad606f5…) → `blind_reconstruction_E.md` (code in `code_blind_E/`).

## Blind reconstruction E (bc-bad606f5…, `blind_reconstruction_E.md`), finished 2026-12-10 04:10 PT — recorded by the coordinator
**R1, R2, R4 PROVED; R5 PROVED ASSUMING R3; R3 NOT RECONSTRUCTED; no counterexample, no discrepancy.** R1 (key identity) proved, no extra hypotheses (λ < 1
suffices for (c)), checked numerically to ~3·10⁻¹⁴. R2 (tame remainder) proved without (N) or d₃ ≤ η₀: K₁ ≤ 1.0986, K₂ ≤ 3.2540, K₃ ≤ 1.2753 plus a K₄d₂² term
(K₄ ≤ 2.0620), C_N ≤ 4.0788 (claimed 5.9276; the gain is an exact cancellation of the f′f‴ terms); on 113 test bodies ‖N‴‖ ≤ 0.48 × the bound. R4 (two-scale step)
proved: A_< ≤ 2.517, A_> ≤ 8.386, A₀ ≤ 152.95, A_q ≤ 20.49 (claimed 2.2200, 7.5917, 179.50, 14.761, plausible; larger A_q from a cubic Taylor remainder). R5 (uniform
C³ rigidity) proved assuming R3 (C_L(0.091) ≤ 4478.3) and its own R4: γ_u = 1.097·10⁻⁶, γ′_u = 8.97·10⁻⁹, independent of D (claimed 2.29·10⁻⁷ and 1.87·10⁻⁹ are smaller,
so consistent). R3 (high-frequency inversion): no rigorous explicit C_L; single modes force C_L ≳ 6κ⁻² (order κ⁻² sharp); a non-rigorous kernel estimate gives
C_L(0.091) ≈ 1.1·10³ < 4478.3. → R3 needs an independent check before Theorem E.6 can be verified: blind reconstruction E2 (level 2, R3 only) launched.

## Hostile audit E (bc-a86d351b…, `audit_hostile_E.md`), finished 2026-12-10 04:12 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal, serious or moderate finding; six minor fixes.** VALID: E.1 (key identity), E.2 (endpoint maps), **E.3 (tame remainder: a positive answer to
prob:tame)**, (E3-2s)/(E4-2s), E.5 with Remarks 0–1. **E.4 (T2b) VALID WITH FIXES**: the asymptotic is 36.95κ⁻²(1 + O(κ²)) (not O(κ³)); the ledger's claim that all
hypotheses of rem:conditional are proved must say (T2b) only for λ ≤ sin(κ/16) (E.6 does not need more). **E.6(a) VALID WITH FIXES** (2.29935·10⁻⁷ → 2.2993·10⁻⁷;
γ_u = 2.29·10⁻⁷ stands). **E.6(b) VALID WITH FIXES** (λ bound 0.349067; assume h_AK ∈ C³). Constants recomputed with own interval arithmetic (independent of code_E):
C_N ≤ 5.92751, **C_L(0.091) = 4478.20**, A_< 2.21998, A_> 7.59166, A₀ 179.4927, A_q 14.76064, C′_A 100.7496, Γ₃ ≤ c′₀/C′_A, C₃ 122.2372, absorption 0.4982 ≤ ½, admissible
γ′_u up to 1.8734·10⁻⁹. Numerics: E.1(c) to 10⁻¹³ (its symmetric form fails without K = −K); worst ratios 0.98 (Lemma E.2), 0.113 (Thm E.3), 0.58/0.27 ((E3-2s)/(E4-2s)).
Novelty: **E.6(b) (uniform C³ rigidity) and E.3 NEW AS FAR AS WE CAN TELL** (ANRSY's neighbourhood degenerates as D → ½; Schütt–Werner, Stancu, Werner–Ye treat small δ).
Uniform C² rigidity remains open; N123 stays PARTIAL (stronger). Awaiting blind E2 (R3) before the verdict.

## Launched (2026-12-10 04:15 PT)
- Blind reconstruction E2, level 2 (R3 only, with the constructor's one-line strategy as a hint; bc-223cab72…) → `blind_reconstruction_E2.md` (code in `code_blind_E2/`).

## Blind reconstruction E2 (bc-223cab72…, `blind_reconstruction_E2.md`), finished 2026-12-10 04:32 PT — recorded by the coordinator
**R3 PROVED (level 2, R3 only; no extra hypotheses).** C_L(κ) = 2/cos(κ/16) + B₀(κ) + B₂(κ), each B_j a Carlson bound (‖ψ_j‖₂‖ψ_j′‖₂)^{1/2} for the inverse multiplier on one
residue class (k ≡ 0, 2 mod 4), ψ_j explicit integrals with λ-independent majorants; C_L(κ) ≤ 9.557/κ² on (0, ½], κ²C_L → 8.4412; **C_L(0.091) ≤ 1016.58** (ball
arithmetic, `code_blind_E2/certify.py`), which implies the claimed 4478.3. Lower bound: every admissible constant is ≥ 1/(1 − sinc κ) ≥ 6/κ² (724.85 at κ = 0.091);
LP evidence ≈ 870. Route: residue-class split, Poisson summation, Carlson on ℝ (the Neumann series and Bohr–Favard step are not needed). Caveat: R3's range
λ ≤ sin(κ/16) is narrower than rem:conditional's λ ≤ κ/2 (extension only sketched; Theorem E.6 needs only the narrower range).

## Coordinator's verdict, fifth pass (2026-12-10 04:35 PT)
**VERIFIED (hostile audit E: VALID WITH FIXES; blind reconstruction E: R1, R2, R4 proved, R5 proved given R3; blind reconstruction E2, level 2: R3 proved).**
Verified: Lemma E.1 (key identity Φ_λ′ = ½ℓh′ + [R(τ⁺) − R(τ⁻)]/(4λ)); **Theorem E.3 (tame cubic remainder: Problem prob:tame answered positively; C_N ≤ 5.9276,
blind C_N ≤ 4.0788)**; Proposition E.4 ((T2b) for λ ≤ sin(κ/16); C_L(0.091) ≤ 4478.3 confirmed by the hostile audit (4478.20) and improved by blind E2 to ≤ 1016.58);
Proposition E.5 ((T1), two-scale); **Theorem E.6 (uniform local rigidity in C³): (a) normalised solutions with ‖f‖_C³ ≤ 2.29·10⁻⁷ and λ ≤ 2/5 are the disc;
(b) if K^D = λK with D ∈ (7/18, ½) and ‖h_AK − 1‖_C³ < 1.87·10⁻⁹ for some A ∈ GL(2) (h_AK ∈ C³), then K is an ellipse — the neighbourhood does not depend on D**
(blind E's own chain gives γ_u = 1.097·10⁻⁶, γ′_u = 8.97·10⁻⁹, consistent). Required fixes (hostile E): asymptotic O(κ²); ledger: (T2b) only for λ ≤ sin(κ/16);
2.29935·10⁻⁷ → 2.2993·10⁻⁷; λ bound 0.349067; assume h_AK ∈ C³. Novelty: E.3 and E.6(b) NEW AS FAR AS WE CAN TELL. **N123 stays PARTIAL (stronger).** Open:
uniform local rigidity in C², the symmetric global case for a single D, non-smooth Radon limits. Paper version 5 writer launched.
