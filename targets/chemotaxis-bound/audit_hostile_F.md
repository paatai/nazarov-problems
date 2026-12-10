# Hostile audit F — chemotaxis-bound (N178), sixth pass (constructor_F.md)

Audited file: `constructor_F.md` (480 lines, md5 `f70c6ea270dc2a0ad26cf681f4a49620`, checked before starting and again before writing), code `code_F/`.
Context read: `ROLES.md`, `NOTE.md`, `AUDIT.md`, `blind_statements_F.md` (statements only), `code_F/out_check_15.txt`, `code_F/out_check_234.txt`,
`code_A/RESULTS.txt`, and in `paper/chemotaxis-bound/main.tex` the statements and proofs of every label cited by F (list in §5). Not read: `code_blind_F/`
or any blind proof of pass 6. Auditor code and outputs: `code_hostile_F/` (four scripts, one thread, every run under 3 minutes). For the coordinator
to append to `AUDIT.md`.

## Overall verdict

**Theorem F1 (lower bound c γ^{1/2} T^{-1} log γ at every fixed T ∈ [1, γ^{1/2}], γ ≥ γ_0) is VALID. Theorem F8 (‖P_t‖_{1→∞} ≤ C γ^{1/2} log γ,
γ ≥ 100, t ≥ 1) is VALID, with a dependency disclosure (§8). Corollary F9 (exact order γ^{1/2} log γ on [1,2]) is VALID.**
I found no fatal, serious or moderate error. I re-derived every step, every quantifier and every displayed constant of §2 and §3. Every cited result
is used within its exact hypotheses. The claimed orders are correctly proved. The fixes (§7) are minor and fully specified:
- one constant that is wrong in the fifth digit, with no effect on c = 4·10⁻⁶;
- two wording/tag corrections: Lemma F6 is not an "independent" route, and the route remark needs the tag "granting rem:route";
- one notation clash;
- two optional additions.

Independent numerics (§6) agree with the constructor and give wide margins:
- F3: matches the constructor to four digits for γ = 10²…10⁸.
- F4: the rim-kernel floors hold with a margin of at least 5.8 (diagonal, 0.660 against 0.112) and 7.3 (window, 0.728 against 0.1).
- F2: the arrival density in the window holds with a margin of at least 5 against the 0.023 used.

Novelty: NEW AS FAR AS WE CAN TELL.

## 1. Per-claim verdicts

| id | claim | verdict |
|---|---|---|
| **F1** | **∃ bounded compactly supported ρ_0 with ‖P_Tρ_0‖_∞ ≥ 4·10⁻⁶ γ^{1/2}T^{-1} log γ, γ ≥ γ_0, 1 ≤ T ≤ γ^{1/2}** | **VALID** (m1 cosmetic, m4 notation) |
| F0 | bathtub on [t/2, t) | VALID |
| F-A | P(A_{τ_1} ∉ [L/γ, 4L/γ]) ≤ 2.5 s_0^{-γ/256} | VALID |
| F2 | window lower bound ≥ 0.023 γ^{1/2}ℓ/s − 1/Γ(μ+1) (the matching lower bound to Theorem J) | VALID |
| F3 | E_1 τ_{r_1} ≤ (0.8285 log γ + 1.67)/γ ≤ 2γ^{-1} log γ | VALID (numerically confirmed, §6) |
| F4 | rim kernel D_w(r_1,r_1) ≥ 0.112 w^{-1/2}; D_v(r_1,ρ) ≥ 0.1 v^{-1/2}; Ψ_{S'} bound | VALID (numerical margin ≥ 5.8; m4) |
| §2.6 | assembly: (F.1), (F.2), blocks, sum, passage to data, ess sup | VALID |
| §3.1 | re-derivation of `lem:tail` | VALID (`lem:tail` is now checked twice) |
| F5 | density of τ_a ≤ C_5 on [1/16, ∞), a ∈ [a_1, 1), r_0 ∈ (a, 1] | VALID (only finiteness of C_5 is used) |
| F6 | density of τ_a ≤ A_♭ ≤ C_6 γ^{1/2} on [1/8, ∞), a ≥ a_1, r_0 > a | VALID WITH FIXES (m2: wording only) |
| F7 | D_t ≤ K_♭ ≤ C_7 γ^{1/4} for t ≥ 1/4 | VALID |
| **F8** | **‖P_t‖_{1→∞} ≤ C γ^{1/2} log γ, γ ≥ 100, t ≥ 1** | **VALID** (dependency disclosure, §8) |
| **F9** | **2·10⁻⁶ γ^{1/2} log γ ≤ ‖P_t‖_{1→∞} ≤ C γ^{1/2} log γ, t ∈ [1,2], γ ≥ γ_0; β_1 = β_2 = ½** | **VALID** |
| route | t′_13 = c⁻¹(log γ + 2 log log γ + log σ⁻¹) + O(1) on the route of `rem:route` | VALID WITH FIXES (m3: tag as conditional on `rem:route`) |
| §4–§7 | relation to open items, open problems, novelty remarks | correct, except the m2 wording; optional m5, m6 |
| §5 | numerics | reproduced independently (§6) |

## 2. Theorem F1, step by step

**Parameters and γ_0.**
- From T ≤ γ^{1/2}: s_0 = γT/2 ∈ [γ/2, γ^{3/2}/2], so L ∈ [log(γ/2), (3/2) log γ].
- Hence α_* = 4L/γ + 8γ⁻¹ log γ ≤ 14 γ⁻¹ log γ ≤ v_min.
- K = ⌊log₂(v_max/v_min)⌋ gives 2U_{K−1} = 2^K v_min ≤ v_max, and (G2) gives K ≥ ¼ log₂ γ.
- (G2) at γ = 10^{26.25}: log₂(γ^{1/2}/(3·10⁴ log γ)) = 43.60 − 14.87 − 5.92 = 22.81 ≥ 1 + 21.80. So (G2) first holds at about 10^{26.25}, and
  "γ_0 = 10^{28} works" is correct.
- (G3) holds from γ ≈ 10², and (G4) from γ ≈ 10^{6.25} (`code_F`, checked by hand at the thresholds).
- |S|_m = r_1δ − δ²/2 ∈ [0.69δ, r_1δ]. All of (G1)'s side conditions hold: v_max ≤ 10⁻⁴, 8/γ ≤ v_min, and 4 log γ ≤ 0.4γ^{1/2}.

**Step 1, (F.1).**
- The identity form of `lem:skew` with Θ_0 = 0, and the wrapped normal density bounded below by its k = 0 term, give w_a(θ) ≥ (4πa)^{-1/2} e^{-φ_0²/(4a)} on |θ| < φ_0.
- On {A_T ≥ φ_0²} the exponential factor is ≥ e^{-1/4}, and |B| = 2φ_0|S|_m.
- One slip: e^{-1/4}(4π)^{-1/2} = 0.219696 < 0.2197 (m1). The constructor rounds the next constant down to 1.2·10⁻⁵, and
  0.219696 · 5.5·10⁻⁵ = 1.2083·10⁻⁵ ≥ 1.2·10⁻⁵. So no later number changes.

**Lemma F-A.**
- Before τ_1, d log R = −(γ/4)R⁻²dt + √2 R⁻¹dβ. At τ_1 (R = 1) this gives A_{τ_1} = (2/γ)(L + 2√2 N_{τ_1}), with ⟨N⟩ = A.
- By the Dambis–Dubins–Schwarz theorem (N = W(A)) and P(sup_u (W_u − λu) ≥ y) = e^{-2λy}, the two tails are at most ½ s_0^{-γ/256} + s_0^{-γ/32} and s_0^{-γ/64}.
- The sum is ≤ 2.5 s_0^{-γ/256}, since s_0 ≥ e.

**Lemma F2 (the lower bound is new; Theorem J gives only the upper bound).**
- Window: with y_0 = 2μT, W_0 = [T/(1+μ^{-1/2}), T/(1−μ^{-1/2})]. Then T − √2Tγ^{-1/2} ≥ T/(1 + 2√2γ^{-1/2}) is equivalent to √2x ≥ 4x² (x = γ^{-1/2}), which holds.
  So W_0 ⊃ [T − √2Tγ^{-1/2}, T].
- Part (a): f_0 ≥ 0.0518 γ^{1/2}/t on W_0, from the inverse-gamma law of T_0 = y_0/(2G_μ).
- Part (b): deconvolution of T_{1/2} = T_0 − S, with S ⊥ T_{1/2}, S ~ 1/(4G′_μ) and cut-off w_2 = 50/(μ−1). This gives 0.0512 − 0.0203 − 0.0066 ≥ 0.023.
  The absolute error 1/Γ(μ+1) is carried correctly into the statement.

**Lemma F3.**
- Dynkin with the scale and speed formula: E_1 τ_{r_1} ≤ f(1).
- The bound H(z) − H(y) ≤ −(κ/2)((z−r_1)² − (y−r_1)²) with κ = 0.85355γ, the Mills-ratio bound Φ(u) ≤ min{(π/2κ)^{1/2}, 1/(κu)}, and the tail
  √2u_1/(γ/4−2) give (0.8285 log γ − 0.1348 + 1.801)/γ. All arithmetic re-done.
- The true coefficient of γ⁻¹ log γ is ½: E_1 τ_{r_1} ≈ ∫ dy/|H′(y)| with H′(r) = −(γ/4r)(2r² − 1). The numerics approach it from below (0.478 at γ = 10⁸).
  The bound is conservative but correct.

**Lemma F4.**
- (a) From the start r_1, case (ii) of `lem:capture`(a), paths staying above r_1 + ρ_+/2, does not occur. Cases (i), (iii) and part (b) use only
  `eq:drift`, γ ≥ 4, ρ_+ = 4γ^{-1/2} ≤ 0.283 and μ′ > 0.
  - μ′ρ_+/2 = 3.4136 − 2.83γ^{-1/2} ≥ 3.21 needs γ ≥ 193.
  - P(R_u ∉ I) ≤ 2e^{-4} + 0.0404 + 2e^{-125} = 0.0770.
  - Cauchy–Schwarz on Chapman–Kolmogorov, with m(I) ≤ (r_1+ρ_+)e^{H(0)}|I| and H(r_1) = H(0), gives
    D_{2u} ≥ 0.9229²/(0.990 · 10.83) u^{-1/2} = 0.0794 u^{-1/2} ≥ 0.112 (2u)^{-1/2}.
- (b) Use (FP′) at the level r_1, then let y ↓ r_1 using (D1) and Fatou.
  - Below r_1 the drift is 1/r > 0, so R ≥ ρ + √2β until τ.
  - P(|N(0,1)| ≥ 0.1) = 0.9203, and 0.112 · 0.920 = 0.103.
  - The range v − τ ∈ [v/2, v] ⊂ [4/γ, 10⁻³] is correct.
- (c) Ψ_{S′} is a probability, P(R_v ∈ dρ) = D_v ρ dρ, and the exit term is 2e^{-(1/8)/(16v)}. The units are consistent because |S′|_m means ∫ρdρ (see m4).
- For γ < 4000 (part (a)) and γ < 8000 (parts (b), (c)) the v-ranges are empty. "γ ≥ 200" is then vacuous but harmless, since F1 uses γ ≥ 10⁸.

**Assembly (§2.6).**
- G_pre ∈ F_τ, and κ_c ⊥ F_{τ_1} with κ_c ~ τ_{r_1} under P_1.
- On G_pre: R ≥ r_1 on [τ_1, τ], so A_τ ≤ 4L/γ + 2κ_c ≤ α_*. Also A_T ≥ L/γ ≥ φ_0², since L ≥ log(γ/2) ≥ 1.
- On G_post: R⁻² ≤ 8, so A_T ≤ α_* + 8(T−τ).
- The strong Markov property at τ (R_τ = r_1, with the F_τ-measurable parameter T − τ) gives (F.2) exactly.

**Blocks.**
- The J_k are disjoint, and on {τ ∈ J_k}, v ∈ [U_k, 2U_k) ⊂ [v_min, v_max] ⊂ [8/γ, 10⁻³].
- (α_* + 8v)^{-1/2} ≥ (17U_k)^{-1/2}.
- Ψ_S(v) ≥ 0.05(2U_k)^{-1/2}|S|_m ≥ 0.0353 U_k^{-1/2}|S|_m. Here (G4) absorbs the exit term, since 0.05/√2 = 0.03536.
- Arrival mass per block. The shifted interval J_k − w (w ≤ ℓ_c) starts at s′ ≥ T − v_max − ℓ_c ≥ ½, and 2.6·10⁴/γ ≤ U_k ≤ v_max/2 ≤ s′/100.
  It lies in [T − 1.4γ^{-1/2}, T] ⊂ [T − √2Tγ^{-1/2}, T] ⊂ W_0, since ℓ_c ≤ 0.4γ^{-1/2} by (G1).
- Conditioning on κ_c, then F2, F-A and P(κ_c ≤ ℓ_c) ≥ ½ (F3, Markov), give ½(0.023γ^{1/2}U_k/T − 1/Γ(μ+1) − 2.5(γ/2)^{-γ/256}).
  This is ≥ 0.0065 γ^{1/2}U_k/T by (G3), because γ^{1/2}U_k/T ≥ v_min ≥ C_1/γ. **This is the one place where T ≤ γ^{1/2} is essential.**
  The other use, L ≤ (3/2) log γ, only affects α_*.

**Sum.**
- 0.0065 · 17^{-1/2} · 0.0353 = 5.565·10⁻⁵ ≥ 5.5·10⁻⁵ per block.
- 0.2197 · 5.5·10⁻⁵ ≥ 1.2·10⁻⁵ (also with 0.219696).
- Times K/4 ≥ log γ/(4 log 2): ≥ 4.33·10⁻⁶ γ^{1/2} log γ/T.

**Passage to data and the ess sup.**
- B is open, and x ↦ P(X^x_T ∈ B) is lower semicontinuous (`lem:rep`(d)). So for ρ_0 uniform on a small ball around x_0, P(X^x_T ∈ B) ≥ 0.93 P(X^{x_0}_T ∈ B).
- Then ∫_B P_Tρ_0 ≥ 0.93 · 4.33·10⁻⁶ γ^{1/2}T⁻¹ log γ |B| = 4.02·10⁻⁶ (…) by `lem:rep`(c), and ess sup ≥ the average over B.
- γ_0 does not depend on T, and no supremum over t is taken. So "at every fixed T" holds as stated.

## 3. Theorem F8: what changes on [1, 2]

The proof of `thm:L` at time 2 needed three ingredients that F supplies at time 1:
- the hitting density for hits in [¼, 1), where F6 covers [⅛, ∞) instead of [½, ∞) for `lem:densitya`;
- the radial bound from time ¼ (F7 instead of Theorem I, which starts at t ≥ 1);
- `lem:tail` at t_♭ = 0.0609 (in F5).

Splitting at ¼ removes the obstruction of `rem:Lnew`(d). I checked each piece.

**`lem:tail` (§3.1).**
- On [a, 1], b ≤ √2 − κγ^{-1/2} = −v_*. On [1, R_*], b = −(γ/4 − 1)/r ≤ −v_*.
- γ/4 − 1 − v_* = γ/4 − ((1+r_1)/2)γ^{1/2} + √2 − 1 > 0 for γ ≥ 100, so R_* > 1.
- The scale-function bound gives P(τ_{R_*} < τ_a) ≤ (1−a)v_*/(e^{γ/4−1−v_*} − 1).
- Up to τ_a ∧ τ_{R_*}, the comparison R ≤ r_0 − v_*t + √2β_t holds, and `lem:BM`(a) applies.

**F5.**
- This is the first step of `prop:iii` (`lem:Girsanov`, `lem:lag` with ℓ = 16γ⁻² ≤ 0.0016), followed by `lem:tail` at t_♭.
- Numbers: t − ℓ ≥ 1/16 − 0.0016 ≥ 0.0609; v_*(100) = 8.5355 − 1.4142 = 7.12; 7.12 · 0.0609 = 0.4336 > 0.2929.
- ε_5 is continuous and tends to 0, so C_5 < ∞. The value C_5 ≈ 1351 is numerical and not needed.

**F6.**
- Case a ≥ 1: `cor:arrivaldensity`(b).
- Case a < 1, r_0 ≤ 1: F5.
- Case a < 1 < r_0: τ_a = τ_1 + σ. Since τ_1 + σ ≥ ⅛ forces max(τ_1, σ) ≥ 1/16, the two events cover.
  The bounds are 16C_F γ^{1/2} ≤ 10.48γ^{1/2} (from `cor:arrivaldensity`(a)) plus C_5. Correct.
- **But** this is the same decomposition as the paper's proof of `lem:densitya` (main.tex, after line 1102: τ_a = τ_1 + σ, `cor:arrivaldensity`(a) for τ_1,
  the first step of `prop:iii` for σ), with the thresholds 1/16, 1/8 instead of 1/4, 1/2. So it is a re-verification, not "an independent proof" or
  "a second, independent route" (m2).

**F7.**
- Case 1: `prop:C` at the time t − ε ≥ ⅛ = δ² with δ = r_1/2, giving 2π · 320 = 640π.
- Case 3: 8/r² + 4/(r√t) ≤ 64 + 16√2 = 86.7 for t ≥ ¼, r ≥ r_1/2.
- Case 4: F0 with F6 on [t/2, t) ⊂ [⅛, ∞).
- Cases 5 and 6: as stated.
- K_♭ ≤ max{2010.6, 82.3 + 264.3γ^{1/4}} ≤ 640γ^{1/4} for γ ≥ 100. Here C_6 ≈ 145.6 and 21.9 · 145.6^{1/2} ≈ 264.3.

**F8.**
- Reduction: Step 0 at time 1.
- Targets near the origin: `prop:C` at time ½.
- Far starts (Steps 3′–6′ with s = ¾):
  - E Δ′ ≤ 4(3/4)^{1/2} = 3.46.
  - A_{3/4} ≥ (3/4)(R*)⁻², so ϑ ≤ 1 + (4π/3)^{1/2} R*.
  - Step 4′ reuses the time-2 bound by monotonicity.
  - Step 5′(b) needs r ≥ 1, which holds since r ≥ r_0/4 > γ^{1/2}.
- Large targets: 8/r² ≤ 0.8, (4/r) · 2√2 ≤ 3.58 and (4/r) · 2(8C_F)^{1/2}γ^{1/4} ≤ 18.3, so the total is ≤ 22.7.
  For ρ ≤ r/2, the factor 2^{-γ/4}K_♭ ≤ 1.
- Shells, and the two clocks at ¼:
  - (i) `lem:upcross` gives ε(γ, ¼) = 0.15 · 1.25 · γ²e^{-γ/8}, so √ε ≤ Cγe^{-γ/16} as written. The contribution is bounded since k_♭ r_0 ≤ Cγ^{3/4}.
  - (ii) Uses Markov at v − ¼ ∈ (½, ¾] and F7 at time ¼.
  - (iii) On G, A_{1/4} ≥ ¼(2r_0)⁻² = α_0. F6 on [¼, 1) ⊂ [⅛, ∞) applies.
    12r_0²/b² ∈ [1, 48γ], both when a ≥ 1 (b = 2a ≤ r_0) and when a < 1 (b = 2, r_0 ≥ 2a_1). The arcsinh term then gives the log γ.

All cases give M ≤ Cγ^{1/2} log γ.

## 4. Corollary F9 and the route remark

**F9.**
- At each t ∈ [1, 2], F1 with T = t gives ≥ 4·10⁻⁶ γ^{1/2} log γ/t ≥ 2·10⁻⁶ γ^{1/2} log γ, and F8 gives the upper bound.
- The statements about N(γ, T) follow whether N(γ, T) is read at T or as the supremum over t ≥ T.
- log N/log γ = ½ + O(log log γ/log γ).
- VALID.

**Route remark (§3.4, lines 382–387).**
- The arithmetic is right: any admissible K_* is ≥ ‖P_1‖_{1→∞} ≥ 4·10⁻⁶ γ^{1/2} log γ, and K_* = Cγ^{1/2} log γ is admissible by F8.
  So log(πK_*²/(2σ)) = log γ + 2 log log γ + log σ⁻¹ ± C′.
- But the formula t′_13 = c⁻¹ log(πK_*²/(2σ)) is the content of `rem:route`, a granted remark: the KNRY §6 argument run with Q_1′. F8 removes only the
  separate grant "from the time 2". The tag **[proved]** must therefore read **[proved, granting `rem:route`]** (m3).
- The constructor's own caveat ("a statement about the route only, not about Q2(b) itself") is correct.

## 5. Cited results and their hypotheses

| cited | hypothesis needed | where used | satisfied |
|---|---|---|---|
| `lem:skew` (identity and inequality forms) | x ≠ 0, t > 0 | (F.1); F8 two clocks | yes |
| `lem:arrival`, (BESQ) of §1 | γ > 16, r_0 > 1; μ = γ/8 > 1 | F-A, F2, assembly | yes |
| Theorem J / `cor:arrivaldensity`(a),(b) | γ ≥ 100; r_0 > 1 (a); a ≥ 1, r_0 > a (b) | F6, F8 Step 5′(b), large targets | yes |
| `lem:capture` (cases (i), (iii), part (b)) | `eq:drift`, γ ≥ 4, ρ_+ ≤ 0.29, μ′ > 0 | F4(a) | yes (γ ≥ 193) |
| (D1), `eq:firstpassage`, (FP′), `eq:inward` | m-a.e. y on the far side of the level | F4(b), F7, F8 | yes |
| `prop:C` | t ≥ δ², δ = r_1/2 | F7 Case 1; F8 near the origin | yes (t − ε ≥ ⅛; ½ ≥ ⅛) |
| `thm:F`, `cor:offdiag`, `lem:target` | all t > 0 | F7, F8 | yes |
| `lem:Girsanov`, `lem:lag`, first step of `prop:iii` | γ ≥ 100, a ≥ r_1, r_0 > a, ℓ = 16γ⁻² | F5 | yes |
| `lem:tail` | γ ≥ 100, a ∈ [a_1, 1), r_0 ∈ (a, 1], v_*t > 1 − a | F5 | yes (re-derived) |
| `lem:bathtub`, `lem:bathtubmass`, F0 | density bound on the relevant interval | F7, F8 | yes |
| `thm:domination` (first inequality), `lem:moment` | 0 < s < t; all r | F8 | yes (s = ¾, t = 1) |
| `lem:upcross` | γ > 8, c ≥ 1, 0 < r ≤ c | F8 (i), (iii) | yes |
| `lem:circle` / `eq:circle` | V, α > 0 | F8 (iii) | yes |
| `lem:rep`(c),(d) | open B, probability data | passage to data, ess sup | yes |

## 6. Numerics (`code_hostile_F/`, independent of `code_F`)

| check | script | result | claim |
|---|---|---|---|
| F3: γ E_1 τ_{r_1}, γ = 10²…10⁸ (swapped-order quadrature, ratio-form exponents) | `f3_logspace.py` | 2.0751, 3.0904, 4.2128, 5.3557, 6.5044, 7.6549, 8.8059 (identical to `code_F`); ratio to log γ 0.45 → 0.478 (limit ½) | ≤ 0.8285 log γ + 1.67 = 5.49 … 16.93: holds with ratio ≤ 0.52 |
| F4: √v D_v(r_1, ρ), ρ ∈ [r_1 − √v/10, r_1], v ∈ [4/γ, 10⁻³], γ = 10⁴, 10⁵ (exact-in-time spectral solution of a conservative cell scheme, 2000–5300 cells) | `f3_f4_check.py` | ≥ 0.728 at every grid value v ≥ 8/γ (constructor: 0.71–0.82); ≥ 0.643 also for 4/γ ≤ v < 8/γ; maximum 0.820; halving the mesh changes nothing in 5 digits; mass 1.000000 | ≥ 0.112 (diagonal; smallest computed 0.660, at γ = 10⁵, v = 4/γ), ≥ 0.1 (window, v ≥ 8/γ): margins ≥ 5.8 and ≥ 7.3 |
| F2: s f(s)/γ^{1/2} on [T − √2Tγ^{-1/2}, T], T = 1, γ = 100, 400, 1600 (Talbot inversion of φ(y_0)/φ(½)) | `f2_arrival_density.py` | 0.123 – 0.141; maximum 0.141 ≈ (16π)^{-1/2} | window average ≥ 0.023 (pointwise margin ≥ 5); ≤ C_F = 0.655 (Theorem J) |
| T = 1 point-data peaks / γ^{1/2}, γ = 10³…10⁶ (data of `code_A/RESULTS.txt`) | `fit_peaks.py` | a + b log γ: b = 0.0077, maximum residual 0.0018; c γ^p: p = 0.069, maximum residual 0.0003; local slope 0.0059 → 0.0089 (asymptote 1/(16π^{3/2}) = 0.0112) | evidence only (see m6) |

Interpretation:
- Over three decades, log γ growth with log log corrections cannot be told apart from a small power γ^{0.07}. Only the theorems settle the order.
- Hostile E's flat t = 2 values (0.057, 0.054, 0.055 γ^{1/2} for γ ≤ 1600) do not contradict F1. F1 is asymptotic: with C_1 = 3·10⁴ its scale range
  [v_min, v_max] is empty below γ ≈ 10¹³, and at the natural scale the range spans fewer than two e-folds when γ ≤ 1600.

## 7. Required fixes (all minor, fully specified)

- **m1 (cosmetic; lines 124, 125, 250).** Replace "e^{-1/4}(4π)^{-1/2} ≥ 0.2197" and the two later occurrences of 0.2197 by 0.2196 (exact value 0.219696).
  Nothing else changes: 0.2196 · 5.5·10⁻⁵ = 1.2078·10⁻⁵ ≥ 1.2·10⁻⁵, so c = 4·10⁻⁶ stands (4.33·10⁻⁶ · 0.93 = 4.02·10⁻⁶).
- **m2 (wording; lines 302, 403–404, 456).** Replace "an independent proof" and "a second, independent route" by:
  "Lemma F6 re-proves the weak form of `lem:densitya` by the same decomposition as the paper's proof (τ_a = τ_1 + σ; `cor:arrivaldensity`(a)
  for τ_1; the first step of `prop:iii` with `lem:tail` for σ), with the thresholds 1/16 and 1/8 in place of 1/4 and 1/2. It extends the interval to
  [⅛, ∞) but is not an independent reconstruction."
  Also add to the parenthetical at line 302: "(the case a < 1 < r_0 still has no blind reconstruction)".
- **m3 (tag; line 386 and ledger line 476).** Replace **[proved]** and "proved" by **[proved, granting `rem:route`]**.
- **m4 (notation; lines 109, 200, 220).** |S|_m and |S′|_m denote ∫ρ dρ. In the proof of F4(a) (line 208), m is the speed measure, and m(S) = e^{H(0)}∫_S ρ dρ
  on the plateau. Rename the quantity to |S|_ρ, or add "(radial Lebesgue measure, not the speed measure m)" at line 200.
- **m5 (optional, after Theorem F1).** Add: "Since B ⊂ B_{r_1}, the bound also holds for the ess sup over B_{r_1}. Hence K_* restricted to B̄_{r_1}
  is ≥ cγ^{1/2} log γ, which answers the parenthetical in `thm:L`."
- **m6 (optional; lines 58–59 and 419–420).** Replace "grow like a + b log γ times γ^{1/2}, as F9 predicts" (and "growth like a + b log γ …, as
  F1/F9 predict") by "are consistent with (a + b log γ)γ^{1/2}. A power γ^{0.57} fits these seven points at least as well (maximum residual 0.0003
  against 0.0018), so the numerics cannot separate the two; F9 does." The remark that a pure γ^{1/2} law would be flat stays correct.

## 8. Dependency disclosure (must accompany F8 and F9's upper bound)

Theorem F8 uses Lemma F6 in its case a < 1 < r_0. This happens in Proposition F7 (Case 4 with a_1 ≤ r < 1 < r_0; Case 6 at the level a_1 with r_0 > 1)
and in part (iii) of the two-clock split (levels a ∈ [a_1, 1) with r_0 > 1). That case of the γ^{1/2} hitting-density bound has now been re-derived by
the third, fifth and sixth audits. All three re-derivations follow the same argument, and **no blind reconstruction** exists yet. The verification paragraph after
`lem:densitya` in the paper should be updated to record the sixth pass and to say that F6 is the same argument. `lem:tail`, previously one-pass, is now
checked twice (constructor F §3.1, and this audit).

## 9. Novelty

- I re-searched works citing KNRY (arXiv:2004.06441; J. Eur. Math. Soc. 25 (2023) 2641–2696) as of December 2026. Passes 1–5 had checked 17 of them;
  none addresses the γ-dependence of ‖P_t‖_{1→∞} or Remark 6.3.
- New since then: An–Kiselev–Yao, "Reaction enhancement by flux-limited chemotaxis" (arXiv:2508.13704; J. Math. Biol. 92 (2026), article 57).
  It treats a flux-limited model with bounded drift |b| ≤ v_0 and Aronson-type kernel bounds. It does not treat the KNRY potential, the factor γ in
  KNRY Theorem 3.1 (‖ρ‖_∞ ≤ Cγ‖ρ_0‖_1, t ≥ 1), or Remark 6.3.
- The techniques (skew product, BESQ hitting laws, dyadic summation) are KNOWN. **Theorems F1 and F8 and Corollary F9 are NEW AS FAR AS WE CAN TELL.**
- Q2(b) (KNRY Remark 6.3 in its original form) remains open, and the literature status of N178 is unchanged.

## 10. Most dangerous step

- **F1:** the arrival mass per block. Lemma F2 is a new lower bound, matching Theorem J's upper bound. It comes from the deconvolution T_{1/2} = T_0 − S, whose
  absolute error 1/Γ(μ+1) must be beaten by 0.023γ^{1/2}U_k/T. That comparison is (G3), and it is where T ≤ γ^{1/2} is essential. I checked it by hand
  and numerically (pointwise margin at least 5 at moderate γ).
- Next in danger for F1: the rim floor of F4 (numerical margin at least 5.8).
- **F8:** the γ^{1/2} hitting density in the case a < 1 < r_0 (F6). It is correct, but it is the same argument as `lem:densitya` and has had no blind reconstruction.
