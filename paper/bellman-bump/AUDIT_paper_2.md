# Paper audit 2 — `paper/bellman-bump/` ("Nonexistence of a Bellman function for one-sided bumps")

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: `main.tex` md5 f25ab31f1c6de023a23019a10a1a9344 (632 lines), `main.pdf` md5 f44b7dcb2530b1770b81d07538325e35 (13 pp.).

Status: IN PROGRESS. Section "Blind derivations" was written after reading only §1, §2 (definitions, Lemmas 2.2, 2.4, 2.5) and the
*statements* of Propositions 3.1, 6.1, 7.1, 7.3 (plus NRV §§5–9 in `data/src/P087/main.tex`), and before reading the proofs in §§3–7.

## Blind derivations for 2(a)–(c) (written before reading the paper's proofs)

### 2(a) Proposition 3.1 / Remark 3.2 (dyadic example)
Data: I_k = [0, 2^{-k}] (0 ≤ k ≤ N), J_k = [2^{-k-1}, 2^{-k}] (0 ≤ k < N), so I_k = I_{k+1} ∪ J_k (left/right halves);
u = 2^N, v = s2^{-N} on I_N; u = 0, v = (3/2)s2^{-k} on J_k; a_{I_k} = 1/2 (k < N), a_{I_N} = 1, a_J = 0 otherwise.

- Every dyadic J ⊆ [0,1] is some I_k, or lies in some J_k, or lies strictly inside I_N.
- u_{I_k} = 2^k · 2^N · 2^{-N} = 2^k.
- v_{I_k} = 2^k s[4^{-N} + (3/4)Σ_{j=k}^{N-1} 4^{-j}] = 2^k s[4^{-N} + 4^{-k} − 4^{-N}] = s2^{-k}. Hence u_{I_k}v_{I_k} = s.
- A_{I_k} = 2^k[(1/2)Σ_{j=k}^{N-1}2^{-j} + 2^{-N}] = 2^k[2^{-k} − 2^{-N} + 2^{-N}] = 1; A_J = 0 for the other J. So A_J ≤ 1.
- L_{I_k} = 2^k[(1/2)Σ_{j=k}^{N-1} s2^{-j} + s2^{-N}] = s. So x_{I_k} = (2^k, s2^{-k}, s, 1), on L = uv. ✔
- u_Jv_J = 0 for J ⊆ J_k (u = 0 there), = s for J ⊆ I_N and for J = I_k. So u_Jv_J ≤ s (joint A₂ with constant s). ✔
- Σ a_J u_J L_J |J| = Σ_{k<N} (1/2)·2^k·s·2^{-k} + 2^N·s·2^{-N} = (N/2 + 1)s; u(I_0) = 2^N·2^{-N} = 1. ✔ Unbounded in N.
- Bump constant: ‖u‖_{L^Φ_{I_0}} = inf{λ: 2^{-N}Φ(2^N/λ) ≤ 1} = 2^N/Φ^{-1}(2^N), so ‖u‖_{L^Φ_{I_0}} v_{I_0} = s·2^N/Φ^{-1}(2^N) → ∞,
  because Φ convex with Φ(0) = 0 and ∫^∞dt/Φ < ∞ force Φ(t)/t → ∞. ✔ (unbounded bump constant; the example is consistent with the conjecture.)
- Emptiness of \ocW₁(δ,P,c,δ₁) for δ₁ < c: take s ≤ min{δ/2, P²}. All Bellman points lie in Ω̂ (x_J = (0, v_J, 0, 0) for J ⊆ J_k;
  (2^N, s2^{-N}, 0, 0) inside I_N; L = s ≤ P√s at x_{I_k}), uv ≤ δ/2, v > 0. Every J has a_J = 0 or L_J = u_Jv_J, so Lemma 2.5 with K = 1
  gives Δ(J) := B(x_J) − ½(B(x_{J+}) + B(x_{J−})) ≥ (c − δ₁)a_Ju_JL_J for every J, without (b). Summing |J|Δ(J) over |J| > 2^{-N-1}
  telescopes: (c − δ₁)(N/2 + 1)s ≤ B(x_{I_0}) − Σ_{|J| = 2^{-N-1}}|J|B(x_J) ≤ u_{I_0} = 1, false for N large. ✔ Needs B on Ω̂
  (the points x_J with u = 0, L = A = 0 are boundary points), hence \ocW₁, not 𝒲₁; it is weaker than Theorem 1.1 + Lemma 2.2(ii).
- Point to check in the paper: u vanishes on the J_k, so u is not a "weight" in the sense of line 49 ("positive almost everywhere").

Blind verdict 2(a): the statement is correct as stated (all values verified by hand).

### 2(b) Proposition 6.1 / Remark 6.2 (threshold K in NRV Theorems 6.1–6.2)
Checked against NRV TeX (`data/src/P087/main.tex`): Theorem 6.1 (`mainineq`, lines 701–738; proof lines 841–934), Theorem 6.2
(`thenglav`, lines 741–773), Lemma 6.4 (lines 788–831, the function T = 100√(uv) − uv/(A+1)), §7 (B₂, lines 936–1037), §8 (B₁,
lines 1039–1044: B₁ = CN − N∫_0^{N/A} ds/(sΨ₀(s)); for N/A > 1 the integral is not even defined since Ψ₀ lives on (0,1], and it tends to
−∞ as A → 0 — the reason for NRTV's variable N/(A+1)).

My derivation. Let G(x) = ∫_0^x ds/(sΨ(s)) on (0,1] (G(1) = 1), ψ(x) = x(1 − G(x)), and
B₁(N, A) := (A+1) ψ(N/(A+1)) = N(1 − G(N/(A+1))), (N, A) ∈ [0,1]², B₁(0, A) = 0.
- 0 ≤ B₁ ≤ N since N/(A+1) ∈ [0,1] and 0 ≤ G ≤ 1.
- ψ is concave: (xG(x))' = G(x) + 1/Ψ(x) a.e., a sum of increasing functions (Ψ decreasing), and xG(x) is absolutely continuous with
  limit 0 at 0; so xG is convex. Hence the perspective (N, M) ↦ Mψ(N/M) is concave on [0,1] × [1,2]; B₁ is concave on [0,1]².
- Gain in A: ∂_M[Mψ(N/M)] = ψ(x) − xψ'(x) = x/Ψ(x), x = N/M ∈ [N/2, N]; and x/Ψ(x) = x²/(xΨ(x)) ≥ (N/2)²/(NΨ(N)) = N/(4Ψ(N))
  (sΨ(s) increasing). So B₁(N, A) − B₁(N, A − a) ≥ aN/(4Ψ(N)). (A derivative-free version: Mψ(N/M) is concave in M, so the
  increment is ≥ a times the left derivative at M = A + 1, ≥ the same bound.)
- 𝒢(J) := ∫_0^∞ B₁(N_J(t), A_J)dt ∈ [0, u_J]. Since N_J = ½(N_{J+} + N_{J−}), A_J = ½(A_{J+} + A_{J−}) + a_J:
  𝒢(J) − ½(𝒢(J+) + 𝒢(J−)) ≥ (a_J/4)∫ N_J/Ψ(N_J) dt ≥ (a_J/4) u_J²/∫N_JΨ(N_J)dt ≥ a_J u_J² v_J/(4C_Φβ) (Cauchy–Schwarz, ∫N_J = u_J,
  (6.1), ‖u‖_{L^Φ_J}v_J ≤ β).
- 𝒞(J) := B(x_J) + λ𝒢(J), λ = 4cKC_Φβ. If L_J ≥ Ku_Jv_J: Lemma 2.5 gives ≥ (c − δ₁)a_Ju_JL_J (𝒢-part ≥ 0). If L_J < Ku_Jv_J:
  Lemma 2.5 with (b) gives ≥ −δ₁a_Ju_JL_J, and λa_Ju_J(u_Jv_J)/(4C_Φβ) ≥ c a_Ju_JL_J; total ≥ (c − δ₁)a_Ju_JL_J. With 0 ≤ 𝒞 ≤ (1 + λ)u_J,
  telescoping gives Σ a_Ju_JL_J|J| ≤ (1 + 4cKC_ΦBβ)/(c − δ₁)·u(I_0) (I get 4 where the paper states 8; 8 is weaker, so harmless).
- Normalizations: joint A₂ ⇒ u_Jv_J ≤ δ/2 after v ↦ tv (L ↦ tL, β ↦ tβ); NRV Lemma 6.4 ⇒ L_J ≤ P√(u_Jv_J) with an absolute P; Lerner's
  Carleson constant 2 ⇒ rescale a_J. The map B̃(u,v,L,A) = B(u, v/t, L/t, A) sends \ocWb_K(δ,P,c,δ₁) to \ocWb_K(tδ, P√t, c/t, δ₁/t)
  ((c_K): L/t ≥ Kuv/t ⇔ L ≥ Kuv; (d): δ₁ ↦ δ₁/t), so δ₁/c and K are preserved.
- K > 0 arbitrary; for K < 1 the class is smaller than for K = 1 (gain required on a larger set), so the useful range is K ≥ 1.

Blind verdict 2(b): the statement is correct (with constant 4 in place of 8 by my estimate).

### 2(c) Proposition 7.1 (scaling reduction; Hessian criterion) and Proposition 7.3 (no Cu − h(L,A)/v)
7.1(i). The classes are convex cones-with-constraints closed under infima of families: if B ∈ 𝒲_K, put B*(x) := inf_{μ>0} μ^{-1}B(R_μx).
Each μ^{-1}B∘R_μ ∈ 𝒲_K (Section 2.3). (a): values in [0, u]. (c_K), (b), (d): μ^{-1}B(R_μx) ≥ μ^{-1}B(R_μx') + (gain) ≥ B*(x') + (gain),
then take inf over μ. (e): an infimum of functions concave on a segment is concave on it. Invariance: B*(R_νx) = νB*(x). Hence for u > 0,
B*(u,v,L,A) = uB*(1, uv, L, A) = uF(uv, L, A). Same for 𝒲^b_K, \ocW_K, \ocWb_K (at u = 0, L = 0 and B = 0 by (a)). ✔

7.1(ii). With s = uv, B = uF(s, L, A): B_u = F + sF_s, B_v = u²F_s, B_L = uF_L, B_A = uF_A; B_uu = 2vF_s + uv²F_ss,
B_uv = 2uF_s + u²vF_ss, B_vv = u³F_ss, B_uL = F_L + sF_sL, B_uA = F_A + sF_sA, B_vL = u²F_sL, B_vA = u²F_sA, B_{LL,LA,AA} = uF_{..}.
For a direction (a, b, l, m) put σ = va + ub and w = (σ, l, m) (a linear bijection (a,b,l,m) ↦ (a,w) since u > 0). Then
d²B[(a,b,l,m)] = u wᵀ(d²F)w + 2a ξ·w − 2vF_s a², ξ = (2F_s, F_L, F_A).
(The F_s-terms 2va² + 4uab equal 4aσ − 2va²; with 2a(F_Ll + F_Am) this gives 2aξ·w − 2vF_sa².)
w = 0 ⇒ F_s ≥ 0. If F_s > 0, maximizing over a gives d²B ≤ 0 ⇔ u d²F + ξξᵀ/(2vF_s) ⪯ 0 ⇔ −d²F − (2sF_s)^{-1}ξξᵀ ⪰ 0. If F_s = 0, the
form is linear in a, so ξ·w = 0 for all w, i.e. F_L = F_A = 0, and d²F ⪯ 0. ✔ (criterion exactly as stated.) The first-order
conditions: 0 ≤ F ≤ 1, F_A ≥ 0, F_A ≥ cL on L ≥ Ks, F_L ≥ −δ₁L/s. ✔ Example: F = A (B = uA, bilinear, not concave) has F_s = 0,
d²F = 0 but F_A ≠ 0, so the conditions F_L = F_A = 0 in case (2) cannot be dropped.

7.3. Let X = Ω̂ ∩ {v > 0}, B = Cu − h(L,A)/v satisfy (a), (c_K), (e) on X.
- (a) at u = 0 (then L = 0): −h(0,A)/v ∈ [0,0], so h(0, A) = 0.
- (e) along v (u > 0 fixed, 0 < L < P√δ: the admissible v form a nondegenerate interval): −h/v concave in v ⇒ h(L,A) ≥ 0.
- (c_K) at a point with uv = L/K (possible for 0 < L ≤ min{Kδ, P²/K}): h(L,A') − h(L,A) ≥ (c/K)L²(A − A') for A' ≤ A.
- (e) on the segment from y = (u, v_a, L, 1) to (u, v_b, 0, 0), v_b ↓ 0 (inside X for fixed u): at parameter t,
  B(u, tv_a + (1−t)v_b, tL, t) ≥ tB(y) + (1−t)Cu, i.e. h(tL, t) ≤ t²h(L, 1) in the limit v_b → 0.
- With η(L, A) = h(L,A)/L²: η(L,1) ≥ η(tL, t) ≥ η(tL, 1) + (c/K)(1 − t); iterating, η(L,1) ≥ η(t^jL, 1) + j(c/K)(1−t) ≥ j(c/K)(1−t)
  for all j, impossible for the real number η(L, 1). ✔ (Holds for every K > 0 and C ∈ ℝ; the upper bound in (a) is not even needed.)

Blind verdict 2(c): both statements are correct as stated.

## Summary
(pending — draft verdicts below)

## FINAL VERDICT
(pending)

## Detailed checks (progress notes, 06:45 UTC)
- Thm 1.1 (§3.2): every point, segment and inequality re-derived — VALID (identical to my own cycle; see final text).
- Thm 1.2 (§4): every identity (4.1), membership (i)–(iv), move and the bound η/(cΛL₀) ≥ τ/2 re-derived by hand — no problem found.
- Thm 1.3 (§5): (5.1)–(5.3), Lemma 5.1, steps (1)–(6), recursion (5.4), limit ρ → 3K/(K+½)² re-derived — VALID.
- Prop. 3.1 proof, Prop. 6.1 proof, Prop. 7.1 proof, Prop. 7.3 proof: agree with my blind derivations.
- Found so far: Remark 3.2(2), line 271: "the condition (b) is not used" is listed as an improvement of Thm 1.1 over the example, but the
  example's argument (in \ocW₁, Lemma 2.5 in the gain region) does not use (b) either.
- Build: 3× pdflatex in /tmp clean (no warnings); committed PDF bit-identical to a rebuild with SOURCE_DATE_EPOCH = its CreationDate;
  pdfinfo Author/Creator/Producer as required; 13 pp.; the required acknowledgment line is line 596, the last line before the bibliography,
  and is the only such mention in main.tex/PDF/STATUS/code.
- code/check_cycles.py re-run: exit 0, 70 s, output byte-identical to code/check_cycles.txt (66361 exact checks).

## Required changes
(pending)

## Optional suggestions
(pending)
