# Blind reconstruction B2 (level 2) — Proposition P9 (block-structured exponential sums)

Role: blind reconstructor, **level 2** (statements of the key lemmas C1, NT, Nik, Mar, PP given without proofs).
Read: `targets/ROLES.md`, `NOTE.md` §§1–3, `paper/turan-constant/main.tex`. NOT read: `constructor_A.md`, `code_A/`,
`NOTE.md` §§4–7, `audit_hostile.md`, `AUDIT.md`, other blind files.

Started: 2026-12-07 04:42 UTC.

## 0. Claims to reconstruct
- (Nik) For f ∈ E_{s0} with frequencies in [0, Λ0]: sup_I|f| ≤ N ‖f‖_{L²(I)}, N = √2 (2A_N)^{s0−1}, C_2 = N².
- (Mar) sup_I|f'| ≤ M_0 sup_I|f| with M_0 = M_0(s0, Λ0).
- (PP) |∫_W |P|² − ∫_W ‖h‖²| ≤ c_4 T² H, c_4 = 5 C_2 max{M_0, M_0²}, T = 2π/D ≤ 1/4, W = [a, a+T] ⊂ I.
- (P9) sup_I|P| ≤ C √m e^{B_9(x)(n−1)} sup_{I\E}|P|, B_9(0+) = 0 (claimed O(x^{1/6})), constants depending only on s0, Λ0, κ.
- (C1) used as established (verified).

## 1. Plan (initial; items 1–2 were superseded by the arguments actually used in §§3–4)
1. (Nik) from (NT) with F = {|f| ≤ ‖f‖₂ /√(something)} via Chebyshev.
2. (Mar) via factorization or via a compactness/normal-family style argument; record which constant.
3. (PP) expand |P|² = Σ_{j,k} e^{i(j−k)Dt} h_j \bar h_k over one period; integrate by parts once; bound the off-diagonal
   sum with Hilbert's inequality.
4. (P9) large-D: good periods, sum (PP), compare ∫_G |P|² with H; C1 on each good period; sup_I|P| ≤ √(m C_2 H).
   small-D: C1 directly (spread ≤ (m−1)D + Λ0 ≤ ...).
5. Check constants depend only on (s0, Λ0, κ).

## 2. Progress log
- 04:4x — skeleton written. Next: read `paper/turan-constant/main.tex` for the precise form of NT / C1-like statements.
- 04:51 — paper read (§§1–3: Langer's lemma, Hadamard factorization, Theorem A machinery). Proof sketches found for all items:
  (Nik) via (NT) on the sublevel set {|f| < ηM}, η = (2A_N)^{-(s0-1)} (frequency bound NOT needed);
  (Mar) via moment recurrence + Taylor + polynomial Markov (explicit, elementary; avoids the Hadamard route, whose
  |g'/g| bound would need a bound on Im β as well as Re β);
  (PP) via one integration by parts with the antiderivative vanishing at both ends of the period, then Hilbert's
  inequality with constant π applied pointwise in t; gives c_4 = 2 C_2 M_0 (≤ claimed 5 C_2 max{M_0, M_0²});
  (P9) good periods + C1 rescaled; small-D case by C1 directly. Writing full proofs next (§3–§6), then numerics.
- 04:53 — §3 (Nik), §4 (Mar), §5 (PP), §6 (P9) written in full. Next: numerical sanity checks (§7), code in
  `code_blindB2/` (≤ 2 cores).
- 05:10 — numerics done (§7), Remark 6.1 on the reading of n added, verdicts in §8. Final consistency pass next.
- 05:11 — consistency pass done; reconstruction complete (level 2). No git commands run; only this file and
  `code_blindB2/` (3 scripts, 24 KB) written.

Conventions. ‖·‖ is the Euclidean norm on C^m; ‖g‖_2 = ‖g‖_{L²(I)}; sup means pointwise sup (all functions here are
continuous). For an exponential sum f ≢ 0, "active frequencies" are the distinct frequencies with nonzero coefficient after
merging, Λ(f) is their spread. E_s ⊂ E_{s'} for s ≤ s' (zero coefficients are allowed).

## 3. (Nik) — proof [proved here]

**Cited theorem (NT)** (Nazarov, St. Petersburg Math. J. 5 (1994), Thm 1.5; NOTE §3 gives A_N = 316). For f ∈ E_s with real
frequencies and complex coefficients, a bounded interval J and a measurable F ⊂ J with |F| > 0:
sup_J|f| ≤ (A_N|J|/|F|)^{s−1} sup_F|f|.

**Lemma 3.1 (Nik).** Let s0 ≥ 1 and f ∈ E_{s0} with arbitrary real frequencies. Then sup_I|f| ≤ N‖f‖_2 with
N = √2 (2A_N)^{s0−1}. (The hypothesis "frequencies in [0, Λ0]" is not needed.)

*Proof.* Let M = sup_I|f|; if M = 0 there is nothing to prove. If s0 = 1, |f| is constant on I, so ‖f‖_2 = M ≤ N‖f‖_2.
Let s0 ≥ 2, η := (2A_N)^{−(s0−1)} and F := {t ∈ I : |f(t)| < ηM} (relatively open, so measurable). If |F| > 0, (NT) with
J = I, s = s0 gives M ≤ (A_N/|F|)^{s0−1} sup_F|f| ≤ (A_N/|F|)^{s0−1} ηM, hence |F|^{s0−1} ≤ A_N^{s0−1} η, i.e.
|F| ≤ A_N η^{1/(s0−1)} = A_N/(2A_N) = 1/2. So in all cases |I \ F| ≥ 1/2, and |f| ≥ ηM on I \ F, whence
‖f‖_2² ≥ η²M²/2, i.e. M ≤ √2 η^{−1} ‖f‖_2 = N‖f‖_2. ∎

So C_2 := N² = 2(2A_N)^{2(s0−1)} depends only on s0. **(Nik): VALID** (constant exactly as claimed).

## 4. (Mar) — proof with an explicit constant [proved here]

**Lemma 4.1 (Mar).** Let s ≥ 1, Λ ≥ 0, f(t) = Σ_{k=1}^s c_k e^{iρ_k t} with c_k ∈ C and ρ_k ∈ [0, Λ]. Then
sup_I|f'| ≤ M_0 sup_I|f| with

  M_0 = M_0(s, Λ) := 2 K γ e^γ δ^{−(s−1)},  γ := max{1, sΛ/ln 2},  K := (2(s−1)²)^{s−1} (K := 1 if s = 1),
  δ := min{1, s!/(2eKγ^s)}.

(Only |ρ_k| ≤ Λ is used.)

*Proof.* Step 1 (moments). Put m_r := Σ_k c_k ρ_k^r (r ≥ 0). Then f^{(r)}(0) = i^r m_r, and since |m_r| ≤ (Σ_k|c_k|)Λ^r,
f(t) = Σ_k c_k Σ_r (iρ_k t)^r/r! = Σ_{r≥0} i^r m_r t^r/r! for all real t (absolutely convergent double series), and likewise
f'(t) = Σ_{r≥1} i^r m_r t^{r−1}/(r−1)!.

Step 2 (recurrence). Let π(ζ) = Π_{k=1}^s (ζ − ρ_k) = ζ^s + Σ_{l=0}^{s−1} e_l ζ^l; e_l is ± the elementary symmetric
polynomial of degree s − l in the ρ_k, so |e_l| ≤ C(s,l) Λ^{s−l}. For r ≥ 0, 0 = Σ_k c_k ρ_k^r π(ρ_k) = m_{r+s} + Σ_{l<s} e_l m_{r+l}.
(Repeated ρ_k are harmless.)

Step 3 (growth). Let M := max_{0≤l<s}|m_l|. Claim: |m_r| ≤ Mγ^r for all r ≥ 0. For r < s this holds as γ ≥ 1. If it holds up
to r + s − 1, then |m_{r+s}| ≤ Σ_{l<s} C(s,l)Λ^{s−l} Mγ^{r+l} = Mγ^r((γ+Λ)^s − γ^s) ≤ Mγ^{r+s}, because
(1 + Λ/γ)^s ≤ e^{sΛ/γ} ≤ e^{ln 2} = 2.

Step 4 (derivative). For t ∈ [0,1], |f'(t)| ≤ M Σ_{r≥1} γ^r/(r−1)! = Mγe^γ.

Step 5 (M is controlled by sup_I|f|). Fix δ ∈ (0,1] and split f = p + R on [0, δ], p(t) = Σ_{r<s} i^r m_r t^r/r!. For
t ∈ [0, δ]: |R(t)| ≤ M Σ_{r≥s} (γδ)^r/r! ≤ M (γδ)^s e^{γδ}/s! (use s!/(s+q)! ≤ 1/q!). The polynomial p has degree ≤ d := s − 1
and p^{(r)}(0) = i^r m_r. Markov's inequality (A. A. Markov; complex coefficients via Re(ξ̄q) with |ξ| = 1; rescaled to an
interval of length δ): sup_{[0,δ]}|q'| ≤ (2d²/δ) sup_{[0,δ]}|q| for deg q ≤ d. Iterating, |m_r| ≤ (2d²/δ)^r sup_{[0,δ]}|p|
for r < s. If s ≥ 2 then 2d²/δ ≥ 2, so M ≤ (2d²/δ)^{s−1} sup_{[0,δ]}|p| = Kδ^{−(s−1)} sup_{[0,δ]}|p|; if s = 1, p ≡ m_0 and
the same holds with K = 1. Hence
  M ≤ Kδ^{−(s−1)} (sup_I|f| + M(γδ)^s e^{γδ}/s!) = Kδ^{−(s−1)} sup_I|f| + M·Kγ^s δ e^{γδ}/s!.
With δ = min{1, s!/(2eKγ^s)}: K ≥ s! (K_2 = 2 = 2!, and K_{s+1}/K_s ≥ 2s² ≥ s+1), so γδ ≤ s!/(2eKγ^{s−1}) ≤ 1/(2e) < 1,
e^{γδ} ≤ e, and Kγ^sδe^{γδ}/s! ≤ 1/2. Therefore M ≤ 2Kδ^{−(s−1)} sup_I|f|.

Step 6. sup_I|f'| ≤ Mγe^γ ≤ 2Kγe^γ δ^{−(s−1)} sup_I|f| = M_0 sup_I|f|. ∎

Examples: M_0(1, Λ) = 2γe^γ·1 with δ irrelevant (true optimal constant: Λ); M_0(2, 1) ≈ 9.4·10³. Huge but explicit,
depending only on (s0, Λ0). (Also non-explicitly: by compactness of [0,Λ0]^{s0} and continuous dependence of the fundamental
system of Π_k(d/dt − iμ_k) on μ, the optimal constant is finite; not needed given Lemma 4.1.)

**Remark 4.2 (the hinted constant M_0 = K_0 + Λ0 + 2N_0²e^{K_0}).** I re-derived it at sketch level with the paper's tools
(Langer (a),(b), far-zero lemma, (eq:logder) with θ = 1/2, so I centred at 0, window W = 1): write f = e^{iρ_1t} f_1,
f_1 = C e^{βz} Q R, g := Ce^{βz}R, so f_1 = gQ and g'/g = β + R'/R. With u = s0 − 1, v = Λ0/π:
deg Q = N ≤ u + v =: N_0; |R'/R| ≤ Σ_W ≤ u + 2v on I; |Re β| ≤ (π(2u+v)(u+2v))^{1/2} ≤ (3√π/2)(u+v) (paper (eq:beta)).
**Caveat:** |g'/g| needs |β|, not only |Re β| (the paper bounds only Re β, which is all Theorem A needs). Im β is bounded by
the argument principle along a horizontal segment {x + iy_*: |x| ≤ 1/2} (y_* → 0): arg e^{βz} changes by Im β; |Δ arg Q| ≤ πN;
|Δ arg R| ≤ Σ_W/2; and |Δ arg f_1| ≤ π(2u + v), because Im(ξ̄ f_1(x+iy_*)) is an exponential sum with ≤ 2s0 − 1 terms
(frequencies ±ρ_k, 0 merged) and spread ≤ 2Λ0, so Langer (a) gives ≤ 2u + v real zeros on the segment. Hence
|Im β| ≤ (3π + 1/2)u + (2π + 1)v and |g'/g| ≤ (3√π/2 + 3π + 3/2)u + (3√π/2 + 2π + 3)v = 13.58(s0−1) + 3.802Λ0 ≤ K_0. Then
sup|f_1'| ≤ K_0 sup|f_1| + sup|g|·2N_0² sup|Q| ≤ (K_0 + 2N_0²e^{K_0}) sup|f_1| (osc_I log|g| ≤ K_0; Markov for Q), and
|ρ_1| ≤ Λ0 adds Λ0. So the hinted K_0 is reproduced exactly **provided the Im β bound is included**; I did not see how the
constructor handled Im β. Irrelevant for P9, which only needs some M_0(s0, Λ0) (Lemma 4.1).

**(Mar): VALID** (my constant: Lemma 4.1; the hinted explicit constant is consistent with the sketch above).

## 5. (PP) — proof, with the better constant c_4 = 2C_2M_0 [proved here]

**Lemma 5.1 (Hilbert's inequality, finite form, constant π).** For m ≥ 1 and u, v ∈ C^m (indices 0, …, m−1):
|Σ_{j≠k} u_j \bar v_k/(j−k)| ≤ π‖u‖‖v‖.

*Proof.* Let σ(θ) = i(π − θ) on (0, 2π), 2π-periodic; |σ| ≤ π. Its Fourier coefficients are σ̂(0) = 0 and, for ℓ ≠ 0,
σ̂(ℓ) = (1/2π)∫_0^{2π} i(π−θ)e^{−iℓθ}dθ = (i/2π)·(2π/(iℓ)) = 1/ℓ. With A(θ) = Σ_j u_j e^{−ijθ}, B(θ) = Σ_k v_k e^{−ikθ}
(trigonometric polynomials, so the termwise computation is exact):
Σ_{j≠k} u_j\bar v_k/(j−k) = Σ_{j,k} u_j\bar v_k σ̂(j−k) = (1/2π)∫_0^{2π} σ A \bar B dθ, of modulus ≤ π‖A‖‖B‖ = π‖u‖‖v‖
(Cauchy–Schwarz and Parseval in L²(dθ/2π)). ∎

**Lemma 5.2 (PP).** Let P = Σ_{j<m} e^{ijDt}h_j, h_j ∈ E_{s0} with frequencies in [0, Λ0], h = (h_j)_j, H = ∫_I‖h‖²,
T = 2π/D ≤ 1 and W = [a, a+T] ⊂ I. Then
  |∫_W|P|² − ∫_W‖h‖²| ≤ 2T ∫_W ‖h'(t)‖‖h(t)‖ dt ≤ 2C_2M_0 T² H.
So (PP) holds with c_4 = 2C_2M_0 ≤ 5C_2 max{M_0, M_0²}; the hypothesis T ≤ 1/4 is not needed (only W ⊂ I).

*Proof.* |P(t)|² = ‖h(t)‖² + Σ_{j≠k} e^{i(j−k)Dt} h_j(t)\overline{h_k(t)}. For ℓ ∈ Z∖{0} let
Ψ_ℓ(t) = (e^{iℓDt} − e^{iℓDa})/(iℓD). Then Ψ_ℓ' = e^{iℓDt} and Ψ_ℓ(a) = Ψ_ℓ(a+T) = 0 (e^{iℓDT} = e^{2πiℓ} = 1): this is the
exact orthogonality over a full period. Integrating by parts (the h_j are smooth),
∫_W e^{iℓDt}φ = −∫_W Ψ_ℓ φ' for φ = h_j\bar h_k. Hence
  O := ∫_W(|P|² − ‖h‖²) = −(1/(iD)) ∫_W [S_t(h',h) − S_a(h',h) + S_t(h,h') − S_a(h,h')] dt,
where S_τ(x, y) := Σ_{j≠k} e^{i(j−k)Dτ} x_j\bar y_k/(j−k), evaluated at x = h'(t) or h(t), y = h(t) or h'(t). Lemma 5.1 with
u_j = x_j e^{ijDτ}, v_k = y_k e^{ikDτ} gives |S_τ(x,y)| ≤ π‖x‖‖y‖. So |O| ≤ (4π/D)∫_W‖h'‖‖h‖ = 2T∫_W‖h'‖‖h‖.
By (Nik) and (Mar) applied to each h_j: for all t ∈ I, ‖h(t)‖² ≤ Σ_j sup_I|h_j|² ≤ C_2 Σ_j‖h_j‖_2² = C_2H and
‖h'(t)‖² ≤ M_0² Σ_j sup_I|h_j|² ≤ M_0²C_2H. Hence ∫_W‖h'‖‖h‖ ≤ T·M_0C_2H. ∎

(Without Hilbert's inequality, |Ψ_ℓ(t)| ≤ t − a would give an extra factor m; the Hilbert step is what makes the error
independent of m.) **(PP): VALID**, with the claimed c_4 (indeed with 2C_2M_0 ≤ c_4).

## 6. Proposition P9 — proof [proved here, conditional only on C1 (given as verified) and NT]

**C1 as used.** For P ∈ E_n, n ≥ 2, with spread Λ and measurable E ⊂ I with |E| = y: if u = max{√y, (Λy/(n−1))^{1/3}} ≤ 1/2
then sup_I|P| ≤ e^{7.2u(n−1)} sup_{I∖E}|P|. It also holds with |E| ≤ y: enlarge E inside I to a measurable E' with |E'| = y
(possible for y ≤ 1); sup_{I∖E'}|P| ≤ sup_{I∖E}|P|.

**Constants** (all depend only on s0, Λ0, κ; A_N is absolute):
- C_2 = 2(2A_N)^{2(s0−1)}; M_0 = M_0(s0, Λ0) from Lemma 4.1 (any admissible Markov constant works); c_4 = 2C_2M_0 (or the
  claimed 5C_2 max{M_0, M_0²}; the proof only uses that (PP) holds with c_4).
- T_* = min{1/4, 2π/Λ0, 1/(4(C_2 + c_4))} (with 2π/Λ0 := +∞ if Λ0 = 0), D_* = 2π/T_*, K_A = κD_* + Λ0.
- x_9 = min{1/16, 1/(16C_2²), 1/(256π²(κ+1)²), 1/(8K_A)}.
- B_9(x) = 7.2·max{x^{1/4}, (2π(κ+1))^{1/3} x^{1/6}, (K_A x)^{1/3}} ≤ 7.2·max{1, (2π(κ+1))^{1/3}, K_A^{1/3}}·x^{1/6} for x ≤ 1.
- C = √(2C_2) ≥ 2.

**Claim.** For every D > 0, every P as in P9 and every measurable E ⊂ I with |E| ≤ x, 0 < x ≤ x_9:
sup_I|P| ≤ C√m e^{B_9(x)(n−1)} sup_{I∖E}|P|.

*Proof.* (F1) Every frequency of P lies in [0, (m−1)D + Λ0], so Λ(P) ≤ (m−1)D + Λ0 (also when frequencies of different
blocks merge or cancel). (F2) By Cauchy–Schwarz and the bound ‖h(t)‖² ≤ C_2H of Lemma 5.2,
sup_I|P| ≤ sup_t Σ_j|h_j(t)| ≤ √m sup_t‖h(t)‖ ≤ √(mC_2H). (F3) H > 0, since P ≢ 0.

*Case A: D ≤ D_*.* By (F1) and m − 1 ≤ κ(n−1), Λ(P) ≤ κ(n−1)D_* + Λ0 ≤ K_A(n−1) (n − 1 ≥ 1). So
u = max{√x, (Λ(P)x/(n−1))^{1/3}} ≤ max{√x, (K_Ax)^{1/3}} ≤ 1/2 (x ≤ 1/16, x ≤ 1/(8K_A)), and C1 gives
sup_I|P| ≤ e^{7.2u(n−1)} sup_{I∖E}|P| with 7.2u ≤ B_9(x) (√x ≤ x^{1/4}); and C√m ≥ 1.

*Case B: D > D_*.* Then T = 2π/D < T_*, so T < 1/4, TΛ0 < 2π and (C_2 + c_4)T < 1/4. Let W_i = [iT, (i+1)T],
0 ≤ i < K := ⌊1/T⌋; these are the full periods in I, and |I ∖ ∪_i W_i| = 1 − KT < T. Call W_i good if |E ∩ W_i| ≤ √x·T.
If b ≥ 1 periods are bad then b√xT < Σ_bad|E ∩ W_i| ≤ x, so the bad periods have total length bT ≤ √x. With G the union of
the good periods, |I ∖ G| ≤ √x + T.
*L² mass on G.* By Lemma 5.2 on each good period and KT ≤ 1: ∫_G|P|² ≥ ∫_G‖h‖² − Kc_4T²H ≥ ∫_G‖h‖² − c_4TH, while
∫_{I∖G}‖h‖² ≤ |I∖G|·C_2H ≤ (√x + T)C_2H. Hence ∫_G|P|² ≥ H(1 − C_2√x − (C_2 + c_4)T) > H/2 (C_2√x ≤ 1/4).
As ∫_G|P|² ≤ |G|·max_{good W} sup_W|P|² ≤ max_{good W} sup_W|P|², some good period W = [a, a+T] has sup_W|P|² > H/2.
*C1 on W.* P_W(τ) := P(a + Tτ), τ ∈ I, lies in E_n with exactly n active frequencies Tρ and spread
TΛ(P) ≤ 2π(m−1) + TΛ0 < 2πκ(n−1) + 2π ≤ 2π(κ+1)(n−1). E_W := {τ ∈ I : a + Tτ ∈ E} has |E_W| = |E ∩ W|/T ≤ √x. With y = √x:
u_W = max{x^{1/4}, (TΛ(P)√x/(n−1))^{1/3}} ≤ max{x^{1/4}, (2π(κ+1))^{1/3}x^{1/6}} ≤ 1/2 (x ≤ 1/16,
x ≤ 1/(256π²(κ+1)²)). C1: sup_W|P| = sup_I|P_W| ≤ e^{7.2u_W(n−1)} sup_{I∖E_W}|P_W| = e^{7.2u_W(n−1)} sup_{W∖E}|P|
≤ e^{B_9(x)(n−1)} sup_{I∖E}|P|.
*Conclusion.* By (F2), sup_I|P| ≤ √(mC_2H) < √(2mC_2)·sup_W|P| ≤ C√m e^{B_9(x)(n−1)} sup_{I∖E}|P|. ∎

**Checks.** (i) Every constant is a function of (A_N, s0, Λ0, κ) only; nothing depends on D, m, n, E or P. (ii) B_9(x) =
O(x^{1/6}) and B_9(0+) = 0. (iii) The large-D threshold must include T ≤ 2π/Λ0 (to get TΛ0 ≤ 2π ≤ 2π(n−1)); the small-D
constant K_A then depends on κ, s0, Λ0 through D_*; both are fine for fixed (s0, Λ0, κ). (iv) √m ≤ (1 + κ(n−1))^{1/2} = e^{o(n)}.
(v) The decomposition P = Σ e^{ijDt}h_j enters only through H and (PP); n enters only through C1 and m − 1 ≤ κ(n−1).
(vi) Side remark (same proof): the threshold x^α·T, 0 < α < 1, gives B(x) = O(x^{α/3}); the claim's x^{1/6} is α = 1/2.

**Remark 6.1 (reading of "n active frequencies in total").** Above, n = number of active frequencies of P itself (NOTE §2:
distinct frequencies merged, nonzero coefficients), which is the reading under which C1 is applied with exactly n terms.
If instead n means the nominal count n_nom = Σ_j #(active frequencies of h_j) (so the hypothesis is m − 1 ≤ κ(n_nom − 1) and
the conclusion has e^{B(x)(n_nom−1)}), P9 still holds with B = O(x^{1/6}), but Case A needs one more step, because blocks may
merge or cancel when D ≤ Λ0 (example: Λ0 = 1, D = 1/2, h_j = a_j + b_je^{it/2} with a_k = −b_{k−1} leaves
P = a_0 + b_{m−1}e^{imt/2}: n_P = 2, n_nom = 2m, spread m/2). Fix: Case B is unchanged, since D > D_* ≥ Λ0 makes the
ranges [jD, jD + Λ0] pairwise disjoint, so n_P = n_nom. In Case A, if P ≡ 0 or n_P = 1 the claim is trivial; otherwise let
ν = (n_P − 1)/(n_nom − 1) ∈ (0, 1]. If ν ≤ x^{1/6}, NT with F = I∖E (|F| ≥ 1/2) gives the exponent
log(2A_N)(n_P − 1) ≤ log(2A_N)x^{1/6}(n_nom − 1). If ν > x^{1/6}, then Λ(P)/(n_P − 1) ≤ K_A/ν < K_A x^{−1/6}, so
u_P ≤ max{√x, K_A^{1/3}x^{5/18}} ≤ 1/2 for small x, and C1 gives the exponent 7.2u_P(n_P − 1) ≤ 7.2u_P(n_nom − 1). So
B^{nom}(x) = max{B_9(x), log(2A_N)x^{1/6}, 7.2K_A^{1/3}x^{5/18}} = O(x^{1/6}), with x_9 shrunk accordingly. The two readings
therefore give the same conclusion; under the natural (merged) reading no extra step is needed.

**(P9): VALID** (given C1 and NT).

## 7. Numerical sanity checks (evidence only; code in `code_blindB2/`, 2 threads)
- `hilbert_norm.py`: ‖A_m‖ for A_{jk} = 1/(j−k): 1.0 (m=2), 2.484 (m=10), 3.0519 (m=100), 3.1306 (m=1000), 3.1358 (m=2000);
  always < π and → π, consistent with Lemma 5.1 (constant π sharp asymptotically).
- `pp_check.py`: 960 trials (s0 ∈ {1,…,4}, Λ0 ∈ {0.5, 3, 10}, m ∈ {2, 5, 20, 100, 300}, D ∈ [8π, 160π], random a; random,
  sparse (zero blocks), near-confluent "aligned" and Hilbert-phase coefficient patterns), Gauss–Legendre quadrature (refinement
  800 → 1600 nodes changes |O| by 2·10⁻¹² relative). Worst ratio |∫_W|P|² − ∫_W‖h‖²| / (2T∫_W‖h'‖‖h‖) = 0.3645 ≤ 1
  (near-confluent aligned case, m = 300). Consistent with Lemma 5.2.
- `mar_nik_check.py`: explicit M_0(s, Λ) of Lemma 4.1 (e.g. 2.8·10², 8.3·10⁸ for (s, Λ) = (2, 0.5), (3, 0.5)) dominates the
  empirical Markov ratios: random sums ≤ 8.3; polynomial limits T_{s−1}(2u_ε − 1) give ≈ 2(s−1)² (2, 8, 18, 31.8), as they
  should (one entry, s = 5, Λ = 0.5, is a double-precision cancellation artefact: coefficients ~10¹⁶). Moment growth
  max_r |m_r|/(Mγ^r) ≤ 1 in 60-digit arithmetic (random and near-confluent frequencies). Nikolskii ratios ≤ 2.15 ≪ N.

## 8. Verdicts (blind reconstruction, level 2)

| Item | Verdict | Constant obtained here |
|---|---|---|
| (Nik) from (NT) | VALID | N = √2(2A_N)^{s0−1}, as claimed; frequency bound not needed |
| (Mar) | VALID | M_0 = 2Kγe^γδ^{−(s0−1)} (Lemma 4.1); hinted K_0-formula reproduced if Im β is bounded too (Remark 4.2) |
| (PP) | VALID | c_4 = 2C_2M_0 ≤ claimed 5C_2 max{M_0, M_0²}; T ≤ 1/4 not needed |
| P9 | VALID (given C1, NT) | C = √(2C_2), B_9 = O(x^{1/6}), x_9 and D_* explicit in §6 |

Key ideas. (Nik): (NT) on the sublevel set {|f| < (2A_N)^{−(s0−1)} sup|f|} shows that set has measure ≤ 1/2. (Mar): the
moments m_r = Σ c_kρ_k^r satisfy the recurrence of Π(ζ − ρ_k), so |m_r| ≤ γ^r max_{l<s}|m_l|; Taylor at 0 plus polynomial
Markov on a short interval [0, δ] bounds max_{l<s}|m_l| by sup_I|f|. (PP): the antiderivative of e^{iℓDt} vanishing at both
ends of a full period gives one integration by parts with no boundary terms; Hilbert's inequality (symbol i(π − θ)) bounds the
off-diagonal sum by 2T∫_W‖h'‖‖h‖ uniformly in m. (P9): for D > D_*, the periods meeting E in relative measure > √x have total
length ≤ √x; (PP) and (Nik) put L²-mass ≥ H/2 on the good periods, so some good period carries sup|P| ≥ √(H/2) ≥ sup_I|P|/√(2C_2m);
C1 on that period (rescaled: E-measure ≤ √x, spread ≤ 2π(κ+1)(n−1)) gives the x^{1/6} rate. For D ≤ D_*, the spread is
≤ (κD_* + Λ0)(n−1) and C1 applies directly.

Issues found (none fatal): (1) c_4 can be lowered to 2C_2M_0. (2) The explicit M_0-formula needs a bound on |Im β| (not only
|Re β| as in Theorem A of the paper); with the horizontal argument-principle bound of Remark 4.2 the claimed K_0 is reproduced;
P9 only needs existence of M_0 anyway. (3) "n" should be read as the number of active frequencies of P after merging; under the
nominal reading Remark 6.1 supplies the extra step for D ≤ Λ0. (4) Large-D threshold must include T ≤ 2π/Λ0; all thresholds
depend only on (s0, Λ0, κ). Comparison with the written proof was not possible by design (constructor file not read); the
reconstruction follows the level-2 hints exactly, except that (Mar) is proved by a different (moment/Taylor) argument.
