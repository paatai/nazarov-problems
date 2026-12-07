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

## 1. Plan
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
- 04:55 — §3 (Nik) and §4 (Mar) written in full.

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
