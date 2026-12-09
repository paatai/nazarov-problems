# Paper audit 1, version 2: flotation-homothety (N123)

- Paper: `paper/flotation-homothety/main.tex` / `main.pdf`, version 2 (22 pp.), commit c2d59a59.
- md5 checked at the start: `main.tex` 75b718102ca59a6f1a7abc1e4306610e (matches), `main.pdf` 2fee416f9074125b1614ec20154bceac (matches).
- Independent of paper audit 2 v2 (`AUDIT_paper_2_v2.md` and `code_audit2_v2/` not read; no coordination).
- Scratch: `code_audit1_v2/check_v2.py` → `check_v2.txt` (exact rational and 50-digit arithmetic, one symbolic identity check;
  under 3 s at nice 10).
- Status: COMPLETE

## Verdict: PASS WITH FIXES

The new results are correct as stated. I re-derived §§5.2–5.9 line by line. Every constant was recomputed from the bound
chains in the proofs (section 1), and Table 1 is right to the printed digits. C_F = 1415.17 < 1416, and Step C gives
309.76·1416·2·10⁻⁶ = 0.877 < 0.88. So Theorem 1.5(a) holds with threshold 2·10⁻⁶ for all λ ∈ (0, 1/5], uniformly in λ, and
Theorem 1.5(b), Corollary 1.6 and Corollary 1.7 follow as written. The multiplier bounds √3/2 − 1/3 and 16λ²/π² hold; a
50-digit scan gives margins 1.22 and 1.83.

The hostile audit's fixes F1–F4 are applied correctly. Remark 6.5 is labelled as an outline that is not claimed, and the
identity it does state is correct. All 44 version-1 labels keep their numbers. The credits to ANRSY are accurate: their
compact-interval theorem is used exactly as stated, and the multipliers are theirs up to the factor cot β. The open problems
match the coordinator's verdict. All six DOIs resolve to the cited works. A fresh build is byte-identical to the committed
PDF (22 pages, clean log), and the scripts in `code/`, including `constants_local.py`, rerun byte-identically.

I could not read the 2026 flotation survey. The publisher lists the volume as not yet released (due 12 April 2027), and the
chapter page does not exist yet. The survey was submitted in 2024, so overlap with Theorem 1.5 is very unlikely, but this
remains a residual risk (section 3).

There is **one required fix**. §6.5 says the interpolation closes only for M > 8. It also closes at M = 8, because
18²·1416·2·10⁻⁶ < 0.92, so the paper's own proof works in C⁸ and the "m < 9" open-problem wording is wrong. No main result
is affected.

## Required fixes

### Fix 1. §6.5 (l. 914, 920, 930): the proof also closes at M = 8, so "M > 8" and "m < 9" are wrong

Why. With M = 8, Lemma 5.7 gives ‖f‖_{C³} ≤ 8(2 + 1/4)a^{1/2}Γ^{1/2} = 18a^{1/2}Γ^{1/2}. Step C (a ≤ C_F‖f‖²_{C³}) then gives
a ≤ 324·C_F·Γ·a. Since 324·1416·2·10⁻⁶ = 0.9176 < 1, this forces a = 0, under the same hypothesis Γ ≤ 2·10⁻⁶. Lemma 5.6
holds for every M ≥ 4, and nothing else in §§5.8–5.9 uses M = 9. In the borderline case the inequality is linear in a with a
coefficient below 1, so it closes. The sentence "closes only if 2(1 − 4/M) > 1, that is, M > 8" is therefore false, and
"m < 9 … remain open" understates what the paper's own proof gives. Constructor B (§9: "closes iff M > 8") and the hostile
audit ("is correct") made the same slip. For M ≤ 7 the exponent 2(1 − 4/M) is below 1 and the argument fails, as the paper
says. `check_v2.txt` gives the M = 8 constant (18), exponent (1.0), factor (0.917568) and threshold (2.18·10⁻⁶ > 2·10⁻⁶).

(a) l. 914. Old:

> The value $m=9$ comes from the proof. The second derivative $\partial_s^2\cE_\lambda$ involves $\rc_f'=f'+f'''$
> (Lemma~\ref{lem:chordseg}(d)), so Steps~A and~B of Section~\ref{ss:proofB} bound the Fourier coefficients by
> $\nrm f_{C^3}^2$, and the interpolation of Lemma~\ref{lem:interp} closes only if $2(1-\frac4M)>1$, that is, $M>8$.

New:

> The value of $m$ comes from the proof. The second derivative $\partial_s^2\cE_\lambda$ involves $\rc_f'=f'+f'''$
> (Lemma~\ref{lem:chordseg}(d)), so Steps~A and~B of Section~\ref{ss:proofB} bound the Fourier coefficients by
> $\nrm f_{C^3}^2$, and the interpolation of Lemma~\ref{lem:interp} closes only if $2(1-\frac4M)\ge1$, that is, $M\ge8$.
> For $M=8$ it does close: Lemma~\ref{lem:interp} gives $\nrm f_{C^3}\le18\,a^{1/2}\Gamma^{1/2}$, so Step~C gives
> $a\le18^2C_F\Gamma a$, and $18^2\cdot1416\cdot2\cdot10^{-6}<0.92$ forces $a=0$. Hence the same proof gives
> Theorem~\ref{thm:local} and Corollaries~\ref{cor:rigid}--\ref{cor:uniform} with $C^8$ (and $C^{8,\alpha}$) in place of
> $C^9$; we have stated them with $C^9$.

(b) l. 920. Old: `Any $m<9$ would be of interest.` New: `Any $m<8$ would be of interest.`

(c) l. 930. Old: `local rigidity near ellipses in $C^m$ with $m<9$ (in particular $m=2$)`
New: `local rigidity near ellipses in $C^m$ with $m<8$ (in particular $m=2$)`

These need no change, because they remain true as written: the abstract ("local rigidity in $C^2$ instead of $C^9$ … remain
open"), §1.6 ("in the $C^9$ topology; whether $C^2$ closeness suffices is open"; "converge to an ellipse in $C^2$ but not in
$C^9$"), the same phrase in l. 930, and Problem 6.4.

## Optional suggestions

1. **State the results in C⁸.** Theorem 1.5 and Corollaries 1.6–1.7 hold verbatim with C⁸ and C^{8,α}. The threshold
   2·10⁻⁶ is unchanged, and one can take γ = min{0.06, 2·10⁻⁶/C₈}. Adopting this means changing "9" to "8" in the
   abstract, §1.3, §1.6, §§5.8–5.9 and §6.5, and adjusting Fix 1(a) to "…, that is, $M\ge8$. We use $M=8$." It is a larger
   edit than required, so it is the writer's call.
2. **Abstract (l. 50), which result is used for what.** Corollary 1.6 uses Corollary 1.4, not [ANRSY]; l. 133 and l. 143
   say this correctly. Old: "Together with the theorem of Alfonseca et al.\ this gives, for every $D_0\in(0,\frac12)$, one
   $C^9$-neighbourhood of the ellipses that works for all $D\in[D_0,\frac12)$, and rigidity for $D$ near $\frac12$ in every
   $C^{9,\alpha}$-bounded class." New: "Together with the theorem of Alfonseca et al.\ this gives, for every
   $D_0\in(0,\frac12)$, one $C^9$-neighbourhood of the ellipses that works for all $D\in[D_0,\frac12)$; together with the
   first result it gives rigidity for $D$ near $\frac12$ in every $C^{9,\alpha}$-bounded class."
3. **Proof of Corollary 1.7 (l. 857).** For D₀ = 23/50 the interval I = [D₀, 23/50] is a single point. That is still a
   compact interval, and [ANRSY, Theorem 1.1] ("for every compact interval I ⊂ (0, ½)") covers it, so nothing is wrong. No
   change is needed; `I=[\min\{D_0,\frac25\},\frac{23}{50}]` would avoid the question.
4. **§1.4 (l. 153).** The modes ±2 are removed only in the next sentence, and m_{±2} = 0. Old: "with
   $\lambda^{-2}m_k\ge16/\pi^2$". New: "with $\lambda^{-2}m_k\ge16/\pi^2$ for $|k|\ge6$".
5. **Records outside the paper.** `STATUS.md` l. 538 ("why the proof needs m = 9 (M > 8 in Lemma 5.7)") and
   `targets/flotation-homothety/AUDIT.md` l. 47 ("Gaps: m < 9 (m = 2)") should follow Fix 1: the proof needs M ≥ 8, and the
   gap is m < 8.
6. **The survey.** Re-check the survey when the volume appears (due April 2027), and credit it if it states any of the
   open problems discussed here. If it is ever cited, the publisher gives the series volume as 33; the authors' pages and
   `STATUS.md` say 32.

## 1. New and changed statements and proofs, line by line

Line numbers refer to `main.tex` at md5 75b71810…. Every formula of §§5.2–5.9 was re-derived by hand; every constant was
recomputed in `code_audit1_v2/check_v2.py` **from the bound chains written in the proofs** (not from the definitions column of
Table 1), in exact rationals, with π and √3 in 50-digit arithmetic. All agree with Table 1 to the printed digits.

### 1.1 §5.2 set-up and Lemma 5.1 (l. 523–542)
- The sum-norm sentence (hostile optional item) is present and correct; the bounds that depend on it are |ζ| ≤ a₁ (Lemma 5.2(d)
  step 1), |𝗋_f^{(j)}| ≤ a_{j+2}, |b − PS| ≤ a₁ + a₂, and Lemma 5.7. (5.1) is correct for π-periodic g.
- Disc data (ℓ = 2√(1−u²), β₊ = θ + arccos u, ψ_B = id + π/2, Φ₀(B) ≡ 1): correct.
- "The proof … does not use Theorem 1.1" (l. 524): true; the proof of Theorem 1.5 uses Propositions 2.4, 2.6(b), (S1)–(S3),
  (K1)–(K3), Lemmas 3.1, 4.1 and §5.2–5.7 only. (F2 applied.)
- Lemma 5.1: |s|‖f‖_{C⁴} ≤ 5/4 · 1/10 = 1/8 on I; (ii) uses |s| ≤ 1 and |𝗋_f″| ≤ a₄. Correct. (S3) gives K_s; π-periodicity gives K_s = −K_s.

### 1.2 Lemma 5.2 and Table 1 (l. 544–629) — flagged item 3 (steps 2–8)
- (a) G = h_s(β)cos(β−θ) − h_s′(β)sin(β−θ) − u is C³ (h_s′ ∈ C³ as f ∈ C⁴), ∂_βG = −𝗋_s(β)sin(β−θ); IFT + uniqueness from
  Lemma 3.1 give β₊ ∈ C³(U); b = h_s(β)S + h_s′(β)C; P ∈ C², Ξ = −1/(PS³) ∈ C². Correct.
- (b) Lemma 3.1 (extended statement, see 1.9) with r = 9/10, R = 11/10: (9/10 − 11/50)/(11/10) = 34/55 > 3/5; 9/11 at u = 0. Correct.
- (c) G_s = ζ, G_θ = b, G_β = −PS, G_ss = 0, G_βs = −𝗋_f(β)S, G_ββ = −𝗋_s′(β)S − PC: all re-derived. The twice-differentiated
  implicit equation, ∂_sb = f(β)/S (the C²/S terms combine) and ∂_s²b = −ζ∂_sβ/S² = −ζ²/(PS³): correct.
- (d) Steps 1–8 re-derived; each uses only a₀ ≤ … ≤ a₃ ≤ 1/10, |s𝗋_f′|, |s𝗋_f″| ≤ 1/10, S ≥ σ₀, P ∈ [9/10, 11/10]:
  - step 2: |G_ββ| ≤ 1/10 + 11/10; c₂ = c₁²(6c₁/5 + 2) = 95000/6561 (uses a₁ ≤ a₂);
  - step 4: the three terms of P_ss with 2c₁a₁a₃ + (c₁²a₁² + c₂a₁a₂)/10 ≤ c₄a₃²;
  - step 6: the four terms of Q_ss with coefficients 1, 6, 6, 3; c₆ = 197/27, c₇ = 658700/6561;
  - step 8 (s = 1): b − PS = fS + f′C − 𝗋_fS, |Q_θ| ≤ a₃(1 + c₈a₂) + (33/10)c₈a₂ ≤ Q₋²c₉a₃ (uses a₂ ≤ 1/10 and a₂ ≤ a₃).
  All correct. Table 1 rows agree with the re-derivation exactly (rational rows) or to the printed digits (c₉ ≈ 359.67,
  Ξ₁ ≈ 193.07, Ξ₂ ≈ 17149.19, c_𝓔 ≈ 4043.53, c_𝓔′ ≈ 82.90). The table writes C_A = c_Φ/(√3 − 2/3), the text
  c_Φ/(2(√3/2 − 1/3)): equal.

### 1.3 Lemma 5.3 (l. 631–686) — flagged: boundary terms, |λv| ≤ u₀; generalisation of (a)
- (a), stated for every K ∈ 𝒦(r,R,𝗋₋,𝗋₊) and λ ∈ (0,1) (writer's generalisation, item 4): Taylor with integral remainder needs
  ℓ(θ,·) ∈ C² on [0, λh] ⊂ (−h, h), true by Lemma 3.1 since λ < 1; the substitution w = λv and Fubini give
  (λ²/2)∫₀^h ∂_u²ℓ(θ,λv)(h−v)²/2 dv = λ²𝓔_λ. π-periodicity from ℓ(θ+π,u) = ℓ(θ,−u). The generalisation is correct. The limit
  𝓔_λ → Ψ₂ is correctly marked "not used".
- (b) g(v,s) = (H(s) − v)²∂_u²ℓ(θ,λv;s) is C² on {|λv| < 7/8} × I, which contains [0,H(s)] × {s} since λH ≤ 9/40 < 7/8; both
  boundary terms vanish (g and ∂_sg vanish at v = H); with H ≤ 11/10 and λ ≤ 1/5, |λv| ≤ 11/50 = u₀. The bound
  Ξ₀a₀²H + Ξ₁a₀a₂H² + Ξ₂a₃²H³/6 ≤ c_𝓔a₃² is right.
- (c) Boundary term vanishes; |∂_θ∂_u²ℓ| ≤ 2c₉a₃ at s = 1; c_𝓔′ = (121/200)Ξ₀ + (1331/6000)c₉. Correct.
- (d) Leibniz twice gives (λ/2)f²∂_uℓ(θ,λH) + f∂_sℓ(θ,λH) + ½∫∂_s²ℓ; with |∂_uℓ| ≤ 8/3, |∂_sℓ| ≤ 2a₀/σ₀,
  |∂_s²ℓ| ≤ (20/9)a₁²/σ₀³, λ ≤ 1/5: c_Φ = 4/15 + 2/σ₀ + (11/10)/Q₋ = 11249/1215. Correct.
- (e) MVT in s with |ζ| ≤ a₁, S ≥ 9/11 at u = 0; ψ′ = b/(PS); b(θ,0;1) = ρ(θ+π/2) ≥ min h₁ ≥ 9/10. Correct.
- **Uniformity in λ:** λ enters only through λH ≤ u₀ (b, c, d) and the factor λ/2 ≤ 1/10 in (d); no constant depends on λ ∈ (0, 1/5].

### 1.4 Lemma 5.4 (l. 688–720) — flagged: sinc argument, Fubini
- (a) sin(k(π/2 − β)) = −(−1)^{k/2}sin kβ for even k; m_{±2} = 0; μ_k(π/2 − β) = tan β · m_k. Correct (checked to 10⁻⁵⁰).
  μ_k is exactly the multiplier of [ANRSY, p. 103] (`data/pdf/P144.txt`, l. 600–611).
- (b) sin β ≥ (3/π)β on [0, π/6]; −sinc′(x) = x∫₀¹σ²sinc(xσ)dσ ≥ x/π² on (0, π] (integral non-increasing, = π⁻² at π);
  (k² − 4)β²/(2π²) ≥ 16λ²/π². The case kβ > π: 0.5327 > 0.53 ≥ 2.12λ² > (16/π²)λ². Correct. A 50-digit scan
  (λ from 1/2 down to 5·10⁻⁸, k ≤ 400 and k up to 20002) gives min m_k/(√3/2 − 1/3) = 1.219 (k = 8, λ = 1/2) and
  min m_k/(16λ²/π²) = 1.832 (k = 14, λ = 1/2), as in the hostile audit.
- (c) ∂_sℓ(θ,u;0) = [f(θ + arccos u) + f(θ − arccos u)]/√(1−u²) (π-periodicity); the substitution a = arccos(λv) gives
  −sin(k arccos λ)/(kλ) for even k; Fubini applies since 1/√(1−λ²v²) is integrable; ∂_sΦ₀|₀ = f + f(·+π/2). Correct.

### 1.5 Lemma 5.5 and the remark after it (l. 722–746) — flagged: osc 𝓔 ≤ (π/2)‖𝓔′‖, F4
- (a) change of variables for the increasing C¹ bijection ψ with ψ(θ+π) = ψ(θ) + π; ∫₀^π(1 − ψ′) = 0. Correct.
- (b) Φ_λ(K) ≡ c (Prop. 2.4) and Lemma 5.3(a) give F = c − λ²𝓔 exactly; Lemma 4.1 then gives 𝒢 ≥ 0. Correct; Lemma 4.1 is a
  statement about the single body and applies at positive λ.
- (c) osc 𝓔 ≤ (π/2)‖𝓔′‖ is right (a maximum point and a π-translate of a minimum point lie within π/2); then
  ‖𝒢‖_{L¹} ≤ (11/9)·π·(π/2)c_𝓔′a₃·c_ψ1a₂, C_𝒢 = 1358.038 < 1359 (F4 applied).
- The writer's remark (linear part −2λ⁻²m_kf̂_k on k ≡ 2 (mod 4)) is consistent with Step B; it is explanatory only.

### 1.6 Lemmas 5.6, 5.7 (l. 749–795) — flagged: degree argument, F3
- 5.6 Step 1: h_{TL}(θ) = |Te(θ)|h_L(ϑ_T(θ)) for symmetric T. Step 2: eigen-decomposition of Y_z, |e^{Y_z}e|² =
  cosh 2ν + sinh 2ν cos(2θ − 2χ), Υ₀ = g₂(ν)e^{−2iχ}, g₂(ν) ≥ sinh 2ν/(4e^ν) ≥ ν/(2e^ν), |Υ − Υ₀| ≤ e^{|z|}‖f₁‖;
  ϱe^ϱ/3 < ϱ/(2e^ϱ) ⇔ e^{2ϱ} < 3/2 (e^{0.36} = 1.433); winding number −1 of z ↦ z̄ versus 0 for a map extending zero-free to
  the disc. Correct. F3 applied: ‖Y‖ = |z| < 3‖f₁‖ ≤ 3η, Y = 0 if f₁ = 0. Steps 3–4: t⁻¹ ≥ e^{−0.18}·0.94 = 0.785 > 0.78,
  |t − 1| ≤ 1.29C‴_Mη, ‖f‖_{C^M} ≤ 2.58C‴_Mη. Correct; C_M depends only on M. The sentence "We do not compute C_M" is accurate.
- 5.7: |f̂_k| ≤ min{a, Γ|k|^{−M}}; (n₀(n₀+1)/2)² ≤ N⁴ for N ≥ 1; the tail comparison; 8(2 + 1/5) = 17.6. Correct.

### 1.7 §5.8 proofs of Theorem 1.5(a), (b) (l. 797–847) — flagged: Step B identity, Step C arithmetic, λ range
- Step A: Taylor on [0,1]; constants have no k-th coefficient; |f̂_k| ≤ (c_Φa₁²/2)/(√3/2 − 1/3) = C_Aa₁². Correct.
- Step B: the coefficient identity (i^k − 1)𝓔̂_k = −2λ⁻²m_kf̂_k − 2(N_𝓔)^_k for k ≡ 2 (mod 4) is right: the first variation of
  𝓔_λ is λ⁻²(𝓛_λf − f − f(·+π/2)) (Lemma 5.3(a) for every K_s, differentiated at s = 0), multiplier λ⁻²(m_k − 1 − i^k), and
  (i^k − 1)(m_k − 1 − i^k) = −2m_k. All functions are π-periodic; the MVT bounds ‖𝓔∘ψ − 𝓔(·+π/2)‖ ≤ ‖𝓔′‖‖ψ − id − π/2‖.
  C_B = 4588.389, (π²/32)C_B = 1415.1745 = C_F < 1416 (C_A = 8.69 is smaller). Correct, uniformly in λ ≤ 1/5.
- Step C: modes |k| < 4 vanish (odd by π-periodicity, 0, ±2 by hypothesis); 1 ≤ 309.76C_Fa^{1/9}Γ^{8/9} ≤ 309.76·1416·2·10⁻⁶
  = 0.8772 < 0.88. Threshold 1/(17.6²C_F) = 2.2812·10⁻⁶ (l. 838). Correct.
- **But see Required fix 1:** at M = 8 the same Step C closes (Lemma 5.7 gives 18a^{1/2}Γ^{1/2}, and
  18²·1416·2·10⁻⁶ = 0.9176 < 1; threshold 1/(324C_F) = 2.18·10⁻⁶ > 2·10⁻⁶). So the §6.5 sentence "closes only if
  2(1 − 4/M) > 1, that is, M > 8" is false; constructor B ("closes iff M > 8") and the hostile audit ("correct") both missed the
  borderline case, where the inequality a ≤ 324C_FΓa is linear in a. For M ≤ 7 the exponent is < 1 and the argument does not
  close.
- (b): F1 applied (D ∈ (23/50, ½)). L = AK, Lemma 5.6 with η < γ ≤ 0.06, ‖f‖_{C⁹} ≤ C₉η < 2·10⁻⁶; (9/10)B ⊂ K′ ⊂ (11/10)B;
  Prop. 2.6(b) gives λ ≤ π(11/9)²(½ − D) < 121π/2025 = 0.18772 < 0.188 < 1/5. Correct. The §1.3 phrase "λ < 0.19" is consistent.

### 1.8 §5.9 Corollaries 1.6, 1.7 (l. 848–858) — flagged: Corollary 1.6 (one verifier), quantifier order
- Corollary 1.6: the first paragraph is version 1's Fix-E reduction for C⁹: h_E = |Te|, eigenvalues of T in [r/2, 2R] because
  |h_K − h_E| < r/2; h_{T⁻¹K} − 1 = |T⁻¹e|(h_K − h_E)∘θ_T. Quantifiers: (α, r, R, M) fixed, then C = C(r,R), then
  η < min{r/2, γ/C}, then ε₁ from Corollary 1.4, then ε = min{ε₁, 1/25}. The step D > ½ − 1/25 = 23/50 matches F1. Correct.
- Corollary 1.7: the case split at 23/50 matches Theorem 1.5(b); the step from ‖h_{K′} − 1‖ < γ_I to (1 − γ_I)B ⊂ K′ ⊂ (1 + γ_I)B
  is right (support-function bounds); [ANRSY, Theorem 1.1] is used exactly as stated (sup-norm closeness, compact D-interval,
  origin-symmetric K′, checked against `P144.txt` l. 74–76, p. 94). For D₀ = 23/50 the interval I = {23/50} is degenerate
  (harmless; see Optional 3).

### 1.9 Changed statements in §§1, 3, 6
- Lemma 3.1 (l. 323): sin(β₊ − θ) ≥ (r − |u|)/R is exactly the last line of the version-1 proof (r ≤ |u| + R sin(β₊ − θ), using
  b ≤ |p₊| ≤ R and sin(β₊ − θ) > 0); the version-1 special case r/(2R) is kept. Correct.
- §1.3 paragraph after Theorem 1.5 and after Corollary 1.7 (l. 133, 143): F2 applied in both places; accurate.
- §1.4 second paragraph (l. 153): a correct sketch of §§5.3–5.8 (the "λ⁻²m_k ≥ 16/π²" tacitly needs |k| ≥ 6; the modes ±2 are
  removed by the normalisation, so this is fine for a sketch).
- §6.1 last sentence and Remark 6.1 new paragraph (l. 867, 885): m_k = cot β·μ_k ≈ (k² − 4)λ²/6 for fixed k; the conditional
  "loses a factor λ⁻² … unless the quadratic remainder carries a factor λ²" is accurate and explanatory only.
- Remark 6.5 (l. 922–928), flagged item 6: labelled "which we only outline and do not claim" and "We have not checked all details
  of this route, and nothing in this paper depends on it". **Properly labelled.** The exact identity it states is checked here
  symbolically: with y = (F/h)e′, det(y, y′) = F²/h² and det(y′, y″) = F²𝗋(1 + e₁)/h³ for the stated e₁ (`check_v2.txt`);
  with κ[x] = 1/q and reparametrisation invariance this gives q·(q∘ψ) = F⁴/(1 + e₁). The claim F ∈ C² for h ∈ C³ is right
  (x ∈ C², φ ∈ C² with φ′ > 0, so ψ ∈ C² and F = det(x, x∘ψ) ∈ C²). The identity is proved in the remark; the route to m = 5 is
  not claimed. Fine.
- §6.5 paragraph after Problem 6.4 (l. 920): the argument (K₀ = TB by Theorem 1.1; Fix-E reduction in C²; Theorem 1.5(b) when
  the convergence is in C⁹) is correct.

## 2. Consistency with version 1

### 2.1 Diff of `main.tex`
I compared version 1 of `main.tex` (`git show 88c1f598:…`, 608 lines) with version 2 (991 lines); I did not diff the PDF.
There are 17 hunks, and all of them are in the `STATUS.md` change list:
- the PDF title and `\title` (new subtitle), and three new macros;
- the abstract (l. 50);
- §1.3: Theorem 1.5, Corollaries 1.6–1.7 and two paragraphs (l. 124–144);
- the new §1.4 paragraph (l. 153), §1.5 (l. 156), §1.6 (l. 159) and the organisation paragraph (l. 162);
- one sentence of Lemma 3.1, extended (l. 323);
- a new heading for §5.1 over the unchanged version-1 proofs (l. 481), and the new §§5.2–5.9 (l. 523–859);
- the last sentence of §6.1 (l. 867) and a new paragraph in Remark 6.1 (l. 884–885);
- §6.5 (l. 906, 912 and 914–930).

Everything else is unchanged: §§2–4, the version-1 proofs, §§6.2–6.4, the acknowledgment and the bibliography.

### 2.2 Numbering and cross-references
I compared the `.aux` files of fresh builds of both versions. All 44 version-1 labels keep their numbers. The 24 new labels
are Theorem 1.5, Corollaries 1.6–1.7, §§5.1–5.9, (5.1)–(5.2), Lemmas 5.1–5.7, Table 1, Problem 6.4 and Remark 6.5. This
matches the numbering map in `STATUS.md`. Problem 6.3 keeps its number and wording; it is now introduced as the question
asked by "an earlier version of this paper", so outside references to it stay valid. The log reports no undefined or
multiply defined references, and every `\ref` in the new text points to the intended statement (checked while reading for
section 1).

### 2.3 Abstract, introduction and credits
- The abstract and §1.3 state Theorem 1.5 and Corollaries 1.6–1.7 correctly: range (23/50, ½), the C⁹ norm and an absolute
  γ. Line 133 says that γ is not explicit. The abstract's summary of the second proof matches §§5.3–5.8.
- ANRSY are credited for local rigidity on compact subintervals of (0, ½): in the abstract, §1.1, §1.5, and Corollary 1.7
  and its proof. They are also credited for the multipliers: §1.4 ("up to a factor"), §1.5 ("multiplied by cot β"), Lemma
  5.4(a) and Remark 6.1. Both credits are accurate (`data/pdf/P144.txt` l. 74–76 and l. 600–611).
- Version 1's §1.6 sentence listing uniform local rigidity as open (Problem 6.3) is correctly replaced. "Without closeness
  to the disc" became "without closeness to an ellipse" (§1.6, §6.5), which is the accurate formulation.
- One wording point in the abstract is listed as Optional 2.

### 2.4 Open problems
The three open items of the coordinator's second-pass verdict appear consistently in the abstract, §1.6 and §6.5:
- the symmetric case for a single D, without closeness to an ellipse (Question (Q));
- m = 2 (Problem 6.4);
- non-smooth Radon limits such as the affine-regular hexagon (§1.6, l. 930).

The only inconsistency is the "m < 9" wording, which is Required fix 1. The new paragraph after Problem 6.4 correctly
explains what a positive answer would exclude.

## 3. Credits and novelty

### 3.1 The 2026 flotation survey
- **What it is.** M. A. Alfonseca, D. Ryabogin, A. Stancu and V. Yaskin, "On flotation, stability and related questions:
  A survey", Chapter 15 of *New Probes into Discrete and Convex Geometry* (J. Pach and G. Tóth, eds.), Bolyai Society
  Mathematical Studies, Springer Cham. Hardcover ISBN 978-3-032-25928-8; eBook ISBN 978-3-032-25929-5; book DOI
  10.1007/978-3-032-25929-5. The volume grew out of the Fall 2023 special semester at the Erdős Center.
- **Availability.**
  - The publisher's book page says the title "has not yet been released" and will be published on 12 April 2027 (series
    volume 33, XVI + 456 pages).
  - The chapter URL `…/978-3-032-25929-5_15` returns 404, and a bookseller lists the book as pre-release.
  - The authors' web pages say "to appear".
  - Acta Math. Sci. 45 (2025) 280–290 (doi:10.1007/s10473-025-0122-x, received 10 December 2024) cites the survey as
    "2024, submitted".
- **Searches.** I searched the arXiv API by title words, by abstract phrases ("convex body of flotation", "homothety
  conjecture", and "floating body" or "floating bodies" together with "survey"), and by author (the newest postings of the
  four authors and of Zawalski). I also searched Crossref and OpenAlex and ran several web searches. None of these found a
  preprint, abstract, slides or any text of the survey.
- **Conclusion.** I could not obtain or read the survey.
  - The evidence makes overlap with Theorem 1.5 or Corollaries 1.6–1.7 very unlikely. The survey was submitted in 2024,
    before the journal version of ANRSY appeared online (9 December 2025), and that journal version proves local rigidity
    only on compact subintervals. The survey also predates version 1's Problem 6.3, and the four authors' 2026 arXiv
    postings contain no such result.
  - The plausible overlap is that the survey poses related open questions, such as behaviour as D → ½. That would call
    for a credit once the survey appears.
  - This is a **residual risk**; see Optional 6.

### 3.2 Other literature
- 2026 items found:
  - [FRSY] (arXiv:2610.10229; cited and compared in §1.5);
  - [Za] (arXiv:2507.11850; cited);
  - [RMS] (cited);
  - the ANRSY journal version (cited);
  - Dann, Herscovici and Myroshnychenko, "Flotation rigidity for convex polytopes" (arXiv:2605.09776). This shows that
    polytopes are determined by liquid-level data, which does not overlap with this paper.
- No other 2026 survey on floating bodies or bodies of flotation was found.
- arXiv:2101.08384 (Alfonseca, Nazarov, Ryabogin, Yaskin: the fifth and eighth Busemann–Petty problems near the ball)
  concerns a different question; in the plane all Radon curves solve the fifth problem. No overlap.

### 3.3 Credits in §1.5
- Multipliers: m_k = cot β·μ_k(π/2 − β), where μ_k is the multiplier of [ANRSY, p. 103]. I verified this to 50 digits, so
  "multiplied by cot β" is exact. The lower bounds in Lemma 5.4(b) are the paper's own and are elementary. ANRSY's remark
  that μ_l(α) ≠ 0 for even l > 2 (`P144.txt` l. 622) is consistent with m_k > 0.
- Corollary 1.7 uses [ANRSY, Theorem 1.1] exactly as stated: K origin-symmetric, (1 − γ)B ⊂ K ⊂ (1 + γ)B, and a compact
  interval I ⊂ (0, ½).
- Calling Lemmas 5.6–5.7 "standard" is fair: they are a degree (winding-number) argument and Fourier interpolation.
- "Theorem 1.5 and Corollaries 1.6–1.7 are new as far as we can tell" is consistent with everything I found.

## 4. Bibliography
- There are 16 entries, unchanged from version 1. No reference was added or removed, and every entry is cited.
- I resolved each DOI through Crossref. Authors, title, journal, volume, issue, pages and year all agree with the paper:
  - ANRSY 10.33044/revuma.5089: Rev. Un. Mat. Argentina 69 (2026), no. 1, 93–108 (online 9 December 2025).
  - BMT 10.1007/s00605-019-01291-9: Monatsh. Math. 190 (2019), no. 2, 213–236.
  - BP 10.7146/math.scand.a-10457: Math. Scand. 4 (1956), 88–94.
  - Day 10.1090/S0002-9947-1947-0022312-9: Trans. Amer. Math. Soc. 62 (1947), 320–337.
  - MR 10.1007/BF00181409: Geom. Dedicata 37 (1991), no. 3.
  - MS 10.1007/s00010-006-2825-y: Aequationes Math. 72 (2006), no. 1–2, 110–138.
- The arXiv identifiers of FRSY (2610.10229v1) and Za (2507.11850v1) exist with the cited titles and authors. The RMS URL is
  as in version 1. The entries without a DOI (BL, Ra, St, SW1, SW2, WY) are unchanged and were checked in the version-1
  audits.
- The convention in §1.7 that page and statement numbers of [ANRSY] refer to the journal version holds: p. 103 and
  Theorem 1.1 match the journal text.

## 5. Author line, acknowledgment, writing rule
- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 44) with `pdfauthor` (l. 7) to match. The
  PDF shows it in mixed case, and the [Iv] entry uses the same form.
- The acknowledgment (l. 933) is exactly the required line, unchanged from version 1.
- A whole-word search of `main.tex` and of the PDF text finds the software-tool names only on the acknowledgment line (one
  occurrence each). The paths under `code/` in the Table 1 caption (l. 570) and in §6.4 (l. 903) are file names, not tool
  names.
- `main.tex` contains no company names and no e-mail addresses. Under the writing rule the names are not repeated in this
  report. My scratch files contain no company names and no e-mail addresses.
- The style is plain and declarative, as in version 1. Unproved material is labelled: Remark 6.5 is "only outline and do
  not claim", the numerics are "evidence only", C_M and C₉ are "not computed", and γ is "not explicit".

## 6. Compilation and code
- **Build.** I copied `main.tex` alone to `/tmp/a1v2_build` and ran four
  `pdflatex -interaction=nonstopmode -halt-on-error` passes (pdfTeX 1.40.25, TeX Live 2023). I used
  `SOURCE_DATE_EPOCH=1796772190` and `FORCE_SOURCE_DATE=1`, the values recorded in `STATUS.md`, at nice 10 under
  `timeout 600`. All four passes exit 0.
- **Result.** The md5 is 2fee416f9074125b1614ec20154bceac, so the build is **byte-identical** to the committed `main.pdf`,
  including the dates and the /ID.
- **Log.** There are no warnings, no overfull or underfull boxes, no undefined or multiply defined references, and no
  rerun request after pass 4.
- **Metadata.** The PDF metadata give:
  - Title: "Symmetric planar bodies homothetic to their convex bodies of flotation: local rigidity and C² limits as the
    density tends to one half";
  - Author: "Curated by Paata Ivanisvili";
  - Subject, Keywords, Creator and Producer: empty;
  - CreationDate = ModDate = 2026-12-08 23:23:10 UTC;
  - 22 pages, PDF version 1.5.
- **Code.** I copied `code/` to `/tmp/a1v2_code` and reran `constants_local.py` (md5 78232b26…) and `test_radon.py`, which
  imports `geom.py`. Both outputs are byte-identical to the committed `constants_local_output.txt` (md5 4f4b5c08…) and
  `test_radon_output.txt` (md5 261cb282…).
- **Independent check.** `code_audit1_v2/check_v2.py` recomputes the constants from the bound chains in the proofs rather
  than from `constants_local.py`. It agrees with Table 1. It also contains the multiplier scan, the M = 7, 8, 9 closing
  factors and the symbolic check of the Remark 6.5 identity (output in `check_v2.txt`).

## Confirmation round (version 2, revision 1)

- Revision checked: commit 914bc551. md5 checked: `main.tex` 1b12e5b8b302a2c87c28ec92af044cb5 and `main.pdf`
  b735ff4080ed49bac4fbb146d51a9540, both matching the working tree and the commit; 22 pp. Also checked:
  `code/constants_local.py` 4cc6249f91f81a5122016db47ca1a937 and `code/constants_local_output.txt`
  af1135098e98a8ee0fb8fd0ec9756f2e.
- Read: `REVISIONS.md`, section "Version 2, revision 1"; the diffs c2d59a59..914bc551 of `main.tex` and `code/` (text only,
  compared line by line and word by word); `STATUS.md` l. 548. I read nothing of the other audit beyond what `REVISIONS.md`
  quotes.
- Scope of the revision: in `main.tex` exactly seven source lines changed (50, 153, 747, 857, 914, 920, 930), each as quoted
  in `REVISIONS.md`. The line count is unchanged (990 lines).

### Verdict: PASS

The required fix is applied correctly. The claim that the results also hold in C⁸ is justified exactly by the M = 8
computation, and nothing is overclaimed. All other changes are correct. The build and the code reruns are byte-identical
to the committed files.

### C1. Required fix (l. 914, 920, 930; `STATUS.md` l. 548)
- **The l. 914 text.** It uses audit 2's wording, which has the same content as my Fix 1(a). Each step checks:
  - "closes exactly when 2(1 − 4/M) ≥ 1, that is, M ≥ 8" is accurate as a statement about this argument. For M ≥ 8 the
    constant of Lemma 5.7, 8(2 + 1/(M − 4)), is at most 18, and a ≤ Γ, so Step C closes for Γ ≤ 2·10⁻⁶. For 5 ≤ M ≤ 7 the
    exponent is below 1 and Step C gives only an upper bound on a.
  - For M = 8, Lemma 5.7 (stated for M ≥ 5) gives the constant 8(2 + 1/4) = 18 and exponents ½, ½. Step C then gives
    a ≤ C_F·a₃² ≤ 324·C_F·Γ·a, and 324·1416·2·10⁻⁶ = 0.917568 < 0.92 < 1 forces a = 0. Steps A and B need only
    ‖f‖_{C⁴} ≤ 1/10, which follows from ‖f‖_{C⁸} ≤ 2·10⁻⁶ in the sum norm.
- **"Hence Theorem 1.5 and Corollaries 1.6 and 1.7 remain true with C⁸ in place of C⁹ (with C₈ in place of C₉, and with
  m = 8 in Corollary 1.6)".** This is justified exactly as far as that computation, plus two lemmas whose stated ranges
  already cover the case:
  - Theorem 1.5(a): the only M = 9 step is Step C (l. 831–835), which the computation above replaces; the threshold
    2·10⁻⁶ is kept.
  - Theorem 1.5(b): uses Lemma 5.6 with M = 8. The lemma is stated for M ≥ 4, which gives C₈ and
    γ = min{0.06, 2·10⁻⁶/C₈}. The bound λ < 0.188 does not depend on M.
  - Corollary 1.6: uses Corollary 1.4 with m = 8, which is stated for m ≥ 2. The Fix-E constant depends only on r and R
    once m is fixed.
  - Corollary 1.7: the case D ≤ 23/50 uses only sup-norm closeness.
  - The remark claims nothing beyond this. It does not change the threshold sentence at l. 838, which is about C⁹, and it
    does not claim a C⁸ threshold other than 2·10⁻⁶.
- **No overclaim in the statements or the abstract.**
  - Theorem 1.5, Corollaries 1.6–1.7, l. 133 and the abstract keep C⁹ and C^{9,α}. These are weaker than what §6.5 now
    records, so they are consistent with it.
  - The open-problem statements remain true: the abstract ("local rigidity in C² instead of C⁹"), §1.6 and l. 930 ("in C²
    but not in C⁹"), Problem 6.4, "m < 8" at l. 920 and l. 930.
  - Cosmetic only: l. 914 still opens "The value $m=9$ comes from the proof", and then shows that M = 8 also works. In
    context this says that the stated value 9 comes from the proof as written, not that 9 is necessary. It is not
    misleading, and no change is required.
- **Code and record.** The M = 8 additions to `code/constants_local.py` (Cint8 = 18, threshold8 = 1/(324·C_F) =
  2.1809·10⁻⁶, the exact check 917568/10⁶ < 92/100 < 1, and 324·C_F·2·10⁻⁶ = 0.91703) are correct. They agree with my
  `check_v2.txt` (M = 8: constant 18, exponent 1.0, factor 0.917568, threshold 2.18095·10⁻⁶). `STATUS.md` l. 548 is
  correct.

### C2. The other changes
- **Abstract (l. 50).** My optional item 2, verbatim. "Together with the first result it gives rigidity …" correctly
  attributes Corollary 1.6 to Corollary 1.4, a consequence of Theorem 1.1, and not to [ANRSY].
- **§1.4 (l. 153).** "for $|k|\ge6$" matches Lemma 5.4(b), and m_{±2} = 0.
- **Remark after Lemma 5.5 (l. 747).** "Being a solution enters Lemma 5.5 only through part (b), and part (b) is used only
  in the proof of part (c)" is accurate:
  - (a) holds for every body;
  - (b) is the only part that uses Φ_λ(K) ≡ c;
  - the proof of (c) uses (b), together with (a) and Lemma 5.3(c), (e);
  - Step B of §5.8 cites only Lemma 5.5(c) (l. 829);
  - the other mentions of (b) (l. 867, 885) are descriptive.
  The added words "enters Lemma 5.5" also make the sentence's subject clear, since the equation is used directly in Step A.
- **Proof of Corollary 1.7 (l. 857).** I = [min{D₀, 2/5}, 23/50] is my optional item 3, verbatim. In the case
  D₀ ≤ 23/50 this interval is non-degenerate, compact, contained in (0, ½), and contains [D₀, 23/50]. Correct.
- The optional suggestions that were not adopted are listed with reasons in `REVISIONS.md`. None of them is needed for
  correctness.

### C3. Build, metadata, code
- **Build.** I copied `main.tex` alone to the fresh directory `/tmp/a1v2_r1_build` and ran four
  `pdflatex -interaction=nonstopmode -halt-on-error` passes (pdfTeX 1.40.25) with `SOURCE_DATE_EPOCH=1796774703` and
  `FORCE_SOURCE_DATE=1`, at nice 10 under `timeout 600`. All passes exit 0. The result has md5
  b735ff4080ed49bac4fbb146d51a9540, **byte-identical** to the committed `main.pdf`.
- **Log.** No warnings, no over- or underfull boxes, no undefined or multiply defined references and no rerun request. All
  73 `\newlabel` entries, with their numbers and pages, are identical to those of the audited version's build.
- **Metadata.** `pdfinfo` gives:
  - the unchanged title (with "C²");
  - Author "Curated by Paata Ivanisvili";
  - empty Subject, Keywords, Creator and Producer;
  - CreationDate = ModDate = 2026-12-09 00:05:03 UTC;
  - 22 pages, PDF version 1.5.
- **Author line and acknowledgment.** The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is unchanged and
  appears in the PDF running heads. The acknowledgment (l. 933) is unchanged and is the only line of `main.tex`, and of the
  PDF text, that names software tools (names not repeated here).
- **Code.** I copied `code/` to `/tmp/a1v2_r1_code`. `constants_local.py` reproduces `constants_local_output.txt`
  byte for byte and ends "all checks passed", including the three new M = 8 checks. `test_radon.py` reproduces
  `test_radon_output.txt` byte for byte (md5 261cb2823850c5972aba6899c0dee9c5).
