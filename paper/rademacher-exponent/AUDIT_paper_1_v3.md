# Paper audit 1 (version 3) — paper/rademacher-exponent

- Paper: `paper/rademacher-exponent/main.tex` / `main.pdf`, version 3 ("An improved exponent in the distributional inequality for Rademacher Fourier series"), 33 pp., source commit 6e944e7e.
- md5 checked at the start and again at the end: `main.tex` 53fa36d780e87262eaf966dde60a8e6c, `main.pdf` 0f67ab9a47aa10008ec36f00aa40da0c. Both match `STATUS.md`.
- Version 2 for comparison: commit dfc458fd. I compared the two versions of `main.tex` as text only.
- Record read: `targets/ROLES.md`; `STATUS.md` (the version 3 item table, the flagged list and the reproducibility section); `targets/rademacher-exponent/AUDIT.md` (section "Coordinator's verdict, third pass"); `constructor_C.md`, `audit_hostile_C.md`, `blind_reconstruction_C.md`, `blind_statements_C.md`.
- Independent of paper audit 2 v3 (not read).
- Status: COMPLETE
- Scratch: `code_audit1_v3/` (`check_audit1_v3.py`/`.txt`, `build.txt`); build and reruns in /tmp/audit1_v3.

## Verdict: PASS WITH FIXES

The new mathematics is correct. I re-derived by hand every new statement and proof:
- Theorem 1.6, with the constants C₁₁ and C₁₂;
- Lemma 10.1 by the Cauchy–Binet route, including the truncation to a countable index set, the continuity of F and the sharpness example;
- Lemmas 10.2 and 10.3;
- Corollaries 10.4–10.6, with C₁₃ and the stability constants;
- Remarks 10.7 and 10.8;
- Proposition 11.3 and Lemma 11.5;
- Proposition 11.6, with C″, C₆′ and K_ν.

Every statement matches what the record verified, with no strengthening, and every † is placed correctly. The changes to the old sections are consistent with the new results. The credit sentences, including the one on vector-valued Turán lemmas, are accurate and suitably hedged. The bibliography is unchanged from version 2. The author line, `pdfauthor` and the acknowledgment are exact. The fresh build is clean, with 33 pages. `check_v3.py` reproduces `check_v3.txt` byte for byte, and my own checks pass.

There are two required fixes, both in heuristic text rather than in theorems:
- one sentence in §11 contradicts the heuristic it cites;
- one clause in the abstract states a heuristic conclusion as a fact.

## Required fixes

1. **§11, the paragraph after Problem 11.7 (`main.tex` l. 1400; PDF p. 33), fourth sentence.**
   - Old: `By Heuristic~\ref{heur:cantor2}, a gain $\frac{c\log n}nx$ on Cantor-type sets requires filling holes at about $\log n$ levels at once.`
   - New: `On Cantor-type sets as in Heuristic~\ref{heur:cantor2} but with hole density $\eta$ of order $\frac1n$ (within the range $\eta>\frac4n$ of Example~\ref{ex:holes}), a step that fills the holes of one level gains only about $\eta x$; so, by the reasoning of that heuristic, a gain $\frac{c\log n}nx$ on these sets requires filling holes at about $\log n$ levels at once.`
   - Deleting the sentence instead is also acceptable.
   - Reason: Heuristic 8.8 is about the sets of Heuristic 7.7, which have hole density η ≥ K log n/n, and its cost count uses η ≍ log n/n.
     - On those sets, a step that fills the holes of one level multiplies the measure by about (1 − η)⁻¹ ≥ 1 + K(log n)/n. One level therefore already gives a gain of order (log n/n)x, the gain of alternative (i) of Proposition 11.6. This is exactly why Heuristic 8.8 arrives at the power 3 on these sets.
     - So, as written, the sentence contradicts the heuristic it cites.
     - The record makes the claim only for η = C/n with C > 4: `constructor_C.md` §5.5(2) says "on the twisted Cantor sets with η = C/n (C > 4)", and §5.4 notes that "the paper takes η ≍ log n/n". The paper dropped this qualifier.

2. **Abstract (`main.tex` l. 57; PDF p. 1), last clause of the sentence on product sets.**
   - Old: `in particular, the Cantor-type sets on which the spreading scheme is slow satisfy the inequality with the power $2$.`
   - New: `in particular, the Cantor-type sets on which, heuristically, the spreading scheme is slow satisfy the inequality with the power $2$.`
   - Reason: that the scheme is slow on these sets is only heuristic (Heuristics 7.7 and 8.8). The body says so: Remark 10.7(b) has "if the heuristics are correct", and §1.6 says "the heuristics are not proofs". The abstract states it as a fact. This is the same kind of unlabelled heuristic claim as required fix 1 of the version 2 audit.

## Optional suggestions

(a) **Theorem 1.6 (l. 158, p. 3): name the integer d.**
   - Corollaries 10.5(a) and 10.6, Remarks 10.7(a) and 10.8(b), and Proposition 11.3 use the specific value d = d_{Ω₁}; for example, d_X = s − 1 for an atom of s signs.
   - The statement only says that some integer d < c₀⁻¹ log(6/p) exists, and the identification with d_{Ω₁} is made only in the first line of §10.3. When c₀ is small, the statement alone does not give the exponent 2s + 3 of Corollary 10.5(a).
   - The proofs are correct as they stand, because §10.3 proves the theorem with d = d_{Ω₁}.
   - Old: `There is an integer $d$ with $0\le d<c_0^{-1}\log\frac6p$, depending only on $\Omega_1$, such that`
   - New: `There is an integer $d$ with $0\le d<c_0^{-1}\log\frac6p$, depending only on $\Omega_1$ (namely $d=d_{\Omega_1}$, defined in Section~\ref{sec:product}), such that`

(b) **§1.2, "Product sets" (l. 155, p. 3), for consistency with required fix 2.** The citation of the heuristics makes this sentence less misleading than the abstract, but the same hedge fits.
   - Old: `and so are the Cantor-type sets on which the spreading scheme is slow (Heuristics`
   - New: `and so are the Cantor-type sets on which, heuristically, the spreading scheme is slow (Heuristics`

(c) **§1.5, "Tools" (l. 187, p. 5).** For b = 0 and an atom of s signs, Theorem 1.6 gives the factor 10·4^s(A/m(G))^{2s+1}, while Remark 8.9 gives 2^s(A/m(G))^{2s+1}. The exponent is the same, but the constant is not.
   - Old: `it reduces to Remark~\ref{rem:atom}.`
   - New: `it reduces to Remark~\ref{rem:atom} up to the constant factor.`

(d) **Proposition 11.3, proof of (d) (l. 1316, p. 30).** Part (c) uses A as a free exponent ("for every A ≥ 1"), and in the same proof (d) uses A for the Turán constant (log₂A). The usage follows Corollary 9.2 and Remark 9.4, but here the two meanings are a few lines apart.
   - Old: `\le0.11+(2N_j+1)\log_2A\cdot L_j$, so`
   - New: `\le0.11+(2N_j+1)\log_2A\cdot L_j$, where $A\ge2$ is the constant of Theorem~\ref{thm:turanL2}, so`

(e) **Organization paragraph (l. 195, p. 6).** §11 now also contains Propositions 11.3 and 11.6, with proofs.
   - Old: `and Section~\ref{sec:open} lists open problems.`
   - New: `and Section~\ref{sec:open} lists open problems, with the shape of a counterexample (Proposition~\ref{prop:shape}) and a reduction of Problem~\ref{prob:DL} (Proposition~\ref{prop:reduction}).`

(f) **`STATUS.md` only; no change to the paper.**
   - Remark 10.7(a) is listed as "blind", but the last item of `audit_hostile_C.md` §2.3 also derives it, so it is covered by both passes. It correctly carries no †.
   - The conclusion of Remark 10.8(a), that the bilinear bound is attained up to constants, also appears in `audit_hostile_C.md` §2.7. So the † on Remark 10.8 is conservative, and the unflagged citation of that remark in §1.2 for the sharpness of the bilinear form is covered by both passes.
   - The flagged item that calls the Banach-valued Turán sentence the writer's own remark could cite `audit_hostile_C.md` §5, which says the same.

## 1. New statements and proofs

**Scope.** The text diff from version 2 to version 3 has 20 hunks:
- the preamble (the new macros `\dist` and `\auditonly`), the keywords and the abstract;
- in §1:
  - the "Product sets" paragraph with Theorem 1.6;
  - the end of §1.4;
  - the credit sentences of §1.5 ("Tools" and the end of "Applications");
  - the new §1.6 (Verification);
  - the Organization paragraph;
- the new † markers on Example 7.2, Remark 8.9 and Remark 9.3(c);
- one sentence each after Problem 7.4 and after Heuristic 7.7, at the end of Heuristic 8.8, and at the end of Remark 8.9;
- all of §10 (new);
- §11, which was §10:
  - Problem 11.1 now reads "Determine κ\* ∈ [2, 3]";
  - the discussion after it and Problem 11.2 are revised;
  - Proposition 11.3 through Problem 11.7 are new.

Problem 11.8 is Problem 10.3 of version 2, unchanged. The Organization sentence on §10 is accurate; see optional suggestion (e) for §11.

### 1.1 Lemma 10.1
- **(10.1).** In the Gram matrix of (y, v₁, …, v_d), with v_j orthonormal, the Schur complement of the identity block gives det Γ = ‖y‖² − Σ|⟨y, v_j⟩|² = dist(y, V)². For finite I, (10.1) is the Cauchy–Binet formula; both sides vanish when |I| ≤ d.
- **Countable I.** The truncated Gram matrices are (d+1)×(d+1) and converge entrywise, so their determinants converge. The right-hand side is a non-decreasing sum of non-negative terms with the full sum as its limit. Correct.
- **The exponent.** p_S = det 𝖠_S(x(θ)) is linear in the first column, so it is a combination of e(λ_iθ), i ∈ S. After merging equal frequencies it has at most d + 1 terms. Theorem 2.6, with the remark after it that allows fewer terms, gives the exponent 2d + 1. Summing over countably many S is justified by Tonelli. F is continuous because x(·) is continuous into ℓ²(I) (dominated convergence) and dist(·, V) is 1-Lipschitz.
- **Sharpness.** Σ_i C(d,i)(−1)^{d−i}e(iθ) = (e(θ) − 1)^d, and ∫F = Σ_i C(d,i)² = C(2d,d) by Parseval. On G = [0, ε) ∪ (1 − ε, 1), |e(θ) − 1| = 2|sin πθ| ≤ 2πε, so ∫_G F ≤ 2ε(2πε)^{2d} = π^{2d}m(G)^{2d+1}. Correct.

### 1.2 Lemmas 10.2 and 10.3
- **10.2(a)** is the Hanson–Wright argument of Lemma 3.1 at the single point θ = 0, with a truncation to |k| ≤ N and an L¹(Ω) approximation. Correct.
- **10.2(b)** is a trace argument. For orthonormal u_j in W_{Ω₁}, ∫_{Ω₁} K_u < dp/2, while ∫_{Ω₁} K_u ≥ (3/4)d(p − 2e^{−c₀d}). Hence p/4 < (3/2)e^{−c₀d}, that is, d < c₀⁻¹ log(6/p). Since this holds for every integer d ≤ d_{Ω₁}, W_{Ω₁} is finite-dimensional. The last claim of (b) follows from the spectral theorem. Correct.
- **The remark after Lemma 10.2.** For E = Ω₁ × 𝕋, ⟨T_E f, f⟩ = p‖f‖² because ∫_𝕋 |f(ω, θ)|² dθ = Σ|a_k|² for every ω. So T_E = pI, and Lemma 10.2(b) is not a special case of Theorem 1.3. Correct.
- **10.3.** r is independent of X and has mean 0, so S_X = 2^{−s}(εεᵀ ⊕ I). Its eigenvalues are s2^{−s} (on ε), 0 (multiplicity s − 1) and 2^{−s}, against the threshold p/2 = 2^{−s−1}. Hence d_X = s − 1, and d_Ω = 0 because S_Ω = I. My exhaustive check on 4 signs confirms d_X = s − 1 for every atom (`check_audit1_v3.txt`, [3]).

### 1.3 Theorem 1.6 and its proof
- **The operator.** ‖Ψ‖ ≤ √2, so 0 ≤ S̃ ≤ 2I.
- **dim Ṽ ≤ d + 1.** Let Y = {c : (c, 0) ∈ Ṽ}. A (d+1)-dimensional Y would contain a nonzero vector orthogonal to W_{Ω₁}, which contradicts Lemma 10.2(b). Y ⊕ 0 is the kernel of the functional (c, β) ↦ β on Ṽ. Correct.
- **(10.2) and (10.3).** (10.2) holds for almost every θ by Lemma 2.1(c). For (10.3): P commutes with S̃, so ⟨S̃x, x⟩ splits into a part on Ṽ^⊥, which lies in [(p/2)F, 2F], and a part on Ṽ, which lies in [0, (p/2)(1 + κ²)]. Correct.
- **Averaging.** ∫_𝕋 |f(ω,·) − b(ω)|² ≥ (1 − κ)² for almost every ω. Hence ∫F ≥ (p/2)((1 − κ)² − (1 + κ²)/2) = (p/2)·0.40125 ≥ p/5.
- **Restriction to G.** Lemma 10.1 is applied on the index set ℤ ⊔ {∗} with dim Ṽ ≤ d + 1, which gives the exponent 2d + 3; a smaller dimension is covered because g/A ≤ ½. The result is ∫_E |f − b|² ≥ (p/2)(p/5)(g/A)^{2d+3} = (p²/10)(g/A)^{2d+3}.
- **The case f = 0** is trivial: then b = 0.
- **C₁₁.**
  - log 10 + 2 log(1/p) = 2ℓ_p − (2 log 6 − log 10) < 2ℓ_p ≤ 2ℓ_pℓ_g;
  - (2d + 3) log(A/g) ≤ (2c₀⁻¹ℓ_p + 3)ℓ_g ≤ (2c₀⁻¹ + 1.68)ℓ_pℓ_g, because ℓ_p ≥ log 6 and 3 < 1.68 log 6 = 3.010;
  - the total is at most (2c₀⁻¹ + 3.68)ℓ_pℓ_g.
- **C₁₂.** ℓ_p ≤ log 3 + Λ ≤ log₂6·Λ and ℓ_g ≤ log A + Λ ≤ log₂(2A)·Λ, using Λ ≥ log 2 and μ(E) ≤ min{p, g}. Correct, and identical to blind R3.
- **The hypothesis on b.** The theorem assumes ‖b‖_∞ ≤ ‖f‖/20, with ≤ rather than the strict < of admissible triples. This is legitimate, because the proof uses only |b′| ≤ 1.

### 1.4 Corollaries 10.4–10.6 and Remarks 10.7–10.8
- **10.4.** Some i has 𝒫(Ω_i)m(G_i) ≥ μ(E)/K, and log(2/μ_i) ≤ log(2K/μ(E)). Correct.
- **10.5(a).**
  - g ≥ μ(E) > 0, and 2d_{X_ε} + 3 ≤ 2s + 3 (for s = 0 as well).
  - C₁₃: (s + 1)(log₂10 + 3 log₂A) − (log₂10 + 2s + (2s + 3) log₂A) = s(log₂10 − 2) + s log₂A ≥ 0.
  - log(A/μ) ≤ log₂A·Λ needs A ≥ 2, which holds.
- **10.5(b).** φ is constant on each atom X_ε (it is σ(ξ_j : j ∈ J)-measurable). Pigeonhole gives 𝒫(Ω₁ ∩ X_ε) ≥ 2^{−s}p, and E contains (Ω₁ ∩ X_ε) × (G + α_ε). Correct.
- **10.6.**
  - The error term 9δ(1 + log(4/δ)) follows from Lemma 2.8(b) with η = δ ≤ 1.
  - In (b): log(2/μ(R)) ≤ A′Λ; v = (a + 20)Λ² ≥ 20 log²2 = 9.609 > 9.6; t(1 + log(4/t)) is increasing on (0, 4], since its derivative is log(4/t); 1 + log 4 = 2.386 ≤ 2.39; (2.39 + 2v)e^{−v} is decreasing, since its derivative is (−0.39 − 2v)e^{−v}; and 9(2.39 + 19.2)e^{−9.6} = 0.0132 < ½. All correct.
  - The sentence after the corollary is correct: 2 ≤ exp(Λ²/log 2) because Λ ≥ log 2.
- **Remark 10.7.**
  - (a) follows from Theorem 1.6 and Lemma 10.3: 2(s − 1) + 3 = 2s + 1, and p²/10 = 4^{−s}/10.
  - "2d + 3 rather than 2d + 1" agrees with Remark 10.8(b).
  - (b) is correct, and the slowness of the scheme is hedged there ("if the heuristics are correct").
- **Remark 10.8.**
  - (a): |f_N| = |g_N| ≤ (2πε)^{2N} on E; ‖f_N‖² = C(4N,2N)16^{−N} ≥ (2√(2N))⁻¹; μ(E) = 2^{−2N}ε; 2πε ≤ ε^{1/2} because ε ≤ 1/(4π²); log(6/p) = log 12 + 2N log 2 ≤ 3.88N (tight at N = 1: 3.871); log(A/ε) ≤ 2 log(1/ε) because ε ≤ 1/A; and (1/4)(3.88N)(2 log(1/ε)) ≤ 2N log(1/ε).
  - (b): with b = 0, the sandwich has ‖S‖ ≤ 1 and ‖x‖ = 1, so ∫F ≥ p − p/2 = p/2, which gives (p²/4)(g/A)^{2d+1}. Also d_{X_N} = 2N, and ∫_E |f_N|² ≤ pπ^{4N}g^{4N+1}/(4N + 1) ≤ 2√(2N)π^{4N}pg^{4N+1}‖f_N‖².
  - (c) and (d) are correct; in (d), |f − b| ≥ 39/40 on E, and the curve e(kθ)e_k lies in ℂh ⊂ V.
  - My end-to-end check of (a) and (b) in 50-digit arithmetic passes in all 180 cases (N ≤ 10, ε down to 10⁻³⁰, 2 ≤ A ≤ 1/ε). The smallest ratio of the log-ratio to the right-hand side of (a) is 1.835 (`check_audit1_v3.txt`, [2]).

### 1.5 §11: Proposition 11.3, Lemma 11.5, Proposition 11.6
- **Proposition 11.3.**
  - (a): (log 2 + L^{κ/2})² ≤ 4L^κ, and (L + L^{κ/2})² ≤ 4L^κ because κ/2 > 1 and L ≥ 1.
  - (b): C₁₃(L^{κ−1} + 1)L ≤ 2C₁₃L^κ.
  - (c) has the quantifier order of fix M1 and the s₀ of Lemma 5.3 (fix M2). The three bounds come from Lemma 5.4 (3/μ), Remark 9.4 (log(n/s₀) ≤ log n + A log(1/μ_j)) and Corollary 9.2 (ℓ = μ_j^A < 1). Each is O_A(L_j²), and L ≤ 3.6L_j.
  - (d): Proposition 6.1 gives 2 log(20/19) = 0.1026 ≤ 0.11, and log(A/μ_j) ≤ log₂A·L_j; then Remark 6.2 is applied with δ = ϱ_j⁻¹.
  - All correct.
- **The paragraph after Proposition 11.3.**
  - By Corollary 10.5(b), log ϱ ≤ C₁₁(s log 2 + O(Λ))·O(Λ), so escaping exp(CΛ³) for large C needs s ≳ Λ².
  - μ(E), Δ_s(E) and μ(∩_k(E − kt)) are integrals over ω of quantities of the section E_ω that are invariant under rotation. So the rotation invariance is right, and the sentence names only these sectionwise quantities, not the grid densities. This is consistent with the remark in `audit_hostile_C.md` §2.9 that the grid of Lemma 8.3 is not rotated.
- **The paragraph after Problem 11.4** is informal and accurate. For a twisted set, the quadratic form involves e(kφ)ξ_k, whose Gram matrix need not be the identity, so ‖S̃‖ ≤ 2 is not available.
- **Lemma 11.5.**
  - N ≥ 2 ⟺ τ ≤ 1/(2M_n), and then M_n ≤ M < 2M_n.
  - (11.1): (W + s)∖W is covered by the right ends of the runs, and a black J_i picks up G ∩ J_{i−1} only when J_{i−1} is black; i ↦ i − 1 is injective.
  - Case (C): 3n⁴/(8n⁵)·x′ + x/(8n) ≤ x′/(2n) ≤ x′/(2n′), with 3n⁴ < 8n⁵ ≤ M.
  - Case (S): 2x² ≤ x/(16n) by (8.1).
  - Strictness is handled when μ(W_γ) = 0.
  - All correct. The paragraph after the lemma is labelled heuristic, and (3n³)^{2n+1} ≈ e^{6n log n} is right.
- **Proposition 11.6.**
  - C″ = 2BC(log 2B + 1) works, because n ≤ 2BL and log L ≥ 1.
  - ψ_i is increasing, including across the jumps of n(·), and a_i is non-increasing.
  - The recursion (11.2) is correct in every case: x_*, (C_E) failing, case (S), a product subset with μ(R) ≥ y^{A′} (log(2/μ(R)) ≤ A′L(x)), and the hypothesis. As fix M5 requires, the term K_C D(ψ) does not remain.
  - (DI₃) with F = Λ_* + C₆′L³:
    - g_i ≤ log n/n < 1/100, and g_i/2 ≤ δ_i ≤ g_i ≤ 0.016L;
    - L³ − (L − δ)³ ≥ 3(0.984L)²δ ≥ 2.9L²δ;
    - the decrements are at least a_i exactly when C₆′ ≥ 4BC″/(2.9c);
    - F(x) − F(2x) ≥ 3 log 2·(0.87L)²C₆′ ≥ 1.3C₆′L², using L − log 2 ≥ 0.87L for L ≥ 2e.
  - The doubling step with Φ (fix M6) is correct:
    - x^# ∈ [ν, 2ν], and the choice x > x^#/(1 + c/n(ν)) gives ψ_i(x) > x^#;
    - Φ(x) − Φ(ψ_i(x)) = K_ν log(1 + g_i) ≥ a_i(x), because L_ν ≥ L(x);
    - T + a′ + a_max + K_ν log 2 = O(L_ν²).
  - The conclusion D(ν) ≤ e^{A₀log²(2/ν)} D(2ν) implies (7.1) with c = 1, so "a positive answer to Problem 7.4" is correct.
  - My check [1] tests every elementary inequality along the actual n(x) = ⌈BL(x)⌉ for B ≥ 2000, all c ∈ (0, 1] and C > 0 (300,000 samples), with C₆′ and K_ν at their smallest allowed values. All pass, with slack factors of at least 8.0 and 4.1 for the two alternatives in the F-step, and 7.8 and 4.0 in the Φ-step. ψ₁ and ψ₂ increase across 3,624 jumps of n(·), checked in 50-digit arithmetic.
- **The paragraph after Proposition 11.6** (one potential for the two alternatives) is correct.
- **The paragraph after Problem 11.7.**
  - Required fix 1.
  - The rest is consistent with Remark 8.7: M^{2n+1} = e^{O(n log n)} even with thresholds of order 1, and the factor (C₂n)^{4n} remains.
  - "Heuristically" covers the claims about the local approximation.

## 2. Statements against the record; the † labels

No statement goes beyond what was verified. Lemma 10.1, Lemma 10.2, Theorem 1.6 (with C₁₁ and C₁₂ as in blind R3), Corollaries 10.4, 10.5(a) and 10.6, and the sharpness statements match blind R1–R5 and hostile §§2.1–2.4 and 2.7. C₁₃, the explicit condition in Corollary 10.6(a) and the constants of Proposition 11.6 are new in the paper, and I re-derived them (§1 above). Propositions 11.3 and 11.6 and Lemma 11.5 match the constructor's C5, C7 and C6 with fixes M1–M3, M5 and M6. In particular, the hypothesis of Proposition 11.6 is restricted to case (C) and to sets without large product subsets, exactly as in C7.

The † labels are correct:

| Item | Checked by | † in the paper |
|---|---|---|
| Theorem 1.6; Lemmas 10.1–10.3; Corollaries 10.4, 10.5(a), 10.6 | blind R1–R4 and hostile §§2.1–2.4 | none (correct) |
| Remark 10.7(a), (b) | hostile §2.3 (last item) and §2.8; blind §4 | none (correct) |
| Corollary 10.5(b) | hostile §2.4 only | † on item (b) |
| Proposition 11.3, Lemma 11.5, Proposition 11.6 | hostile §§2.4–2.6 only | † on each |
| Remark 10.8 | blind R5 and §§2–3 (hostile §2.7 agrees with (a)) | † (conservative) |
| Example 7.2, Remark 8.9 / Remark 9.3(c) (earlier passes) | hostile only / blind only | † (added in version 3; version 2 had no marker) |

The list in §1.6 names exactly these † items, with the correct pass for each. Its coverage list (pass 1: Theorems 1.1, 1.3 and Proposition 6.1; pass 2: Theorems 1.4, 9.1 and Lemma 8.1; pass 3 as listed) agrees with `AUDIT.md`. "None of the main results depends on them" is true: the proofs of Theorem 1.6, of Corollaries 10.4, 10.5(a) and 10.6, and of all earlier main results use no † item. The unflagged sentences that rely on † items cite them explicitly:
- Remark 10.7(b) and the paragraph after Proposition 11.3 rely on Corollary 10.5(b);
- §7 relies on Proposition 11.6;
- §1.4 relies on Propositions 11.3 and 11.6, and flags them as checked by one pass.

## 3. Changes to the old sections
- **Abstract.** It is accurate, apart from required fix 2. "In both classes the power 2 is sharp" holds by the NNS sets (Remark 9.3(b), and §1.5 for product sets).
- **§1.2 and §1.4.**
  - The description of Proposition 11.3 ("no product set of measure at least exp(−log^{κ/2}), sections not depending only on ≤ log^{κ−1} signs, shift scale smaller than every power") is the family statement of 11.3(a)–(c).
  - "Reduce Problem 7.4, and with it (DI₃)" matches Proposition 11.6.
  - The one-pass status of both propositions is stated.
- **§7, Heuristic 8.8, Remark 8.9.**
  - Each new sentence is correct.
  - "By spreading alone" correctly limits the conclusion of Heuristic 8.8.
  - Remark 8.9 now points to Theorem 1.6 for general events and random constants.
- **The discussion after Problem 11.1.** "They are obstructions to the method, not to the inequality" is correct by Theorem 1.6. "Steps with a larger gain are needed only on sets that contain no product set of polynomial measure" is correct within the heuristic paragraph: sets with such a subset are finished at cost exp(O(L²)).
- **Problem 11.2.**
  - "Few", "few signs" and "small perturbations" match Corollaries 10.4–10.6.
  - The sentence about version 2 quotes Problem 10.2 of version 2 correctly (dfc458fd l. 1093).
  - "Not counterexamples, for any event Ω₁ and any random constant" is correct.
- **Numbering.**
  - All 78 labels of version 2 survive; 21 labels are new; there are no duplicate labels.
  - §10 of version 2 becomes §11, and Problems 10.1–10.3 become 11.1, 11.2 and 11.8.
  - The numbering agrees with the map in `STATUS.md`, and the final log has no undefined references.

## 4. Credit and bibliography
- **"Theorem 1.6 is new as far as we can tell."** This is hedged, and it agrees with `audit_hostile_C.md` §5: no work treating product sets was found. For the remark that, for b = 0 and atoms, Theorem 1.6 "reduces to Remark 8.9", see optional suggestion (c).
- **Lemma 10.1 "may well be known".** This agrees with hostile §5 ("may be folklore").
- **The vector-valued Turán sentence is accurate.**
  - For P(t) = Σ_{j≤m} c_j e^{iλ_j t} with c_j in a Banach space, apply the scalar lemma to φ∘P, where φ is a norming functional at a point where ‖P‖ is maximal. φ∘P has at most m terms, so this gives the sup-norm Turán lemma with an exponent that grows with m. L²-type versions follow in a Hilbert space by summing over coordinates, again with an exponent of order m.
  - Applied to P_{V⊥}x(θ), which has as many terms as x(θ), this gives nothing when x has infinitely many frequencies.
  - This is exactly the distinction the sentence draws. "We have not found in the literature" is hedged, and hostile §5 found no such source either.
- **"Product sets have not been treated separately".** This agrees with hostile §5.
- **Bibliography.** The `thebibliography` environment is identical to version 2 (the two version-2 paper audits checked its 12 entries). All 12 entries are cited, and there are no uncited entries.

## 5. Author line, acknowledgment, writing rule
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 47) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 7). pdfinfo shows the Author as "Curated by Paata Ivanisvili", with Creator and Producer empty, no custom metadata and no metadata stream. Line 1 is `\pdfsuppressptexinfo=-1`.
- **Acknowledgment.** Line 1407, under `\subsection*{Acknowledgments}`, is byte-identical to the required sentence: it has the same md5 as the required sentence followed by a newline. It is unchanged from version 2 and is the last line before the bibliography.
- **No e-mail addresses, affiliations or company names.**
  - `main.tex` contains no `@`, and no `\address`, `\email`, `\curraddr`, `\urladdr` or `\thanks`.
  - A case-insensitive search for company, product and tool names matches only the acknowledgment line.
  - The words "University" occur only in bibliography entries (a publisher and a thesis institution).
- **This report and my scratch files** contain no company names and no e-mail addresses.

## 6. Build and code
**Build** (fresh copy in /tmp/audit1_v3, nice 10, timeout 600; summary in `code_audit1_v3/build.txt`).
- Three pdflatex passes, each with exit code 0. LaTeX and package warnings per pass: 600, 2, 0. The first pass has only undefined references; the second has only the two standard rerun notices.
- The final log has no warnings, no overfull or underfull boxes, and no undefined references or citations.
- pdfinfo: 33 pages, letter size, with the metadata above. The size is 702,971 bytes, the same as `main.pdf` in the working tree, whose pdfinfo fields also agree apart from CreationDate and ModDate. I did not diff the PDFs.
- **Commit state of the PDF.** The version 3 `main.pdf` (md5 0f67ab9a…, written at 04:01 UTC, the time of its CreationDate) is in the working tree only. The PDF in HEAD and in 6e944e7e is still the version 2 PDF (md5 a88c8d66…), so `git status` lists `main.pdf` as modified. This matches "source committed in 6e944e7e"; the version 3 PDF should be committed together with the fixes.

**Code** (one thread, nice 10).

| script | result | output |
|---|---|---|
| `code/check_v3.py` (md5 743df9d6…) | 20 PASS, "ALL PASS", 6.1 s | byte-identical to `code/check_v3.txt` (md5 856fd32f…) |
| `code_audit1_v3/check_audit1_v3.py` (mine) | ALL PASS, 4.3 s | `check_audit1_v3.txt` |

What `check_v3.py` covers, and the limits of that coverage:
- It covers the elementary constants of Theorem 1.6, Corollaries 10.5 and 10.6, Remark 10.8, and Proposition 11.3(d).
- It checks (10.1), the sharpness example and Lemma 10.3 exactly or numerically.
- It checks the proof of Theorem 1.6 on finite sign models: dim Ṽ ≤ d + 1, (10.2), (10.3), and ∫F ≥ p/5 (minimum 0.4513p).
- It checks Lemma 11.5 exactly on ℤ/480.
- For Proposition 11.6 it checks the numerical facts, at random points of the parameters.
- My hand derivations agree with all 20 checks.

My script adds three checks:
- **[1]** The inequalities of Proposition 11.6 along the actual step function n(x), at the worst-case C₆′ and K_ν, including the monotonicity across the jumps.
- **[2]** Remark 10.8(a) and (b) end to end, in 50-digit arithmetic.
- **[3]** An exhaustive computation of d_{Ω₁} for all 65,535 events of the model with 4 signs. Eigenvalues equal to p/2 are treated exactly. The atoms give d = s − 1, and d = log₂(1/p) is attained, as in Remark 10.8(c).

  This last check is informational only, because c₀ is not explicit. The largest excess of d over log₂(1/p) is 1, at p = 1/2, which is consistent with Lemma 10.2(b).

## Confirmation round (version 3, revision 1)

- Revision checked: commit e3d120b6. md5 checked at the start and again at the end: `main.tex` eb4fa1eba1f073af2aa15141cd09a808, `main.pdf` ac73095a4777d71090450d6a1f3481b6. As stated in the brief, the PDF is in the working tree and is not committed.
- Read: `REVISIONS.md`, section "Version 3, revision 1", and the text diff `git diff 6e944e7e e3d120b6 -- paper/rademacher-exponent/main.tex`. The diff has 7 one-line hunks, with 7 insertions and 7 deletions. I read the other auditor's report only as far as `REVISIONS.md` and the brief describe it.

### Verdict: PASS

Both required fixes are resolved, and the five optional changes are applied with my texts and introduce no error. Nothing else in `main.tex` changed. The fresh build is clean, with 33 pages.

**Required fix R1** (§11, the paragraph after Problem 11.7, l. 1400): resolved. Auditor 2's wording is acceptable. The new sentence reads: "Heuristically, as in Heuristic 8.8, a step at a single scale fills the holes of at most one level of a Cantor-type set with hole density η, or of a twisted version of it, and so gains about ηx; for η of order 1/n, below the range η ≥ K log n/n of Heuristic 7.7, a gain (c log n/n)x would therefore require filling holes at about log n levels at once."
- It is labelled as a heuristic.
- It states the mechanism of Heuristic 8.8 (one level per single-scale step, gain about ηx), and it draws the "about log n levels" conclusion only for η of order 1/n. It says explicitly that this is below the range η ≥ K log n/n of Heuristic 7.7, which removes the contradiction my fix targeted. For η in that range the sentence no longer claims anything, and indeed one level gives about ηx ≥ K(log n/n)x there.
- "Or of a twisted version of it" agrees with the record (`constructor_C.md` §5.5(2) states the claim for twisted Cantor sets with η = C/n). It also agrees with the next sentence of the paragraph. The length-scale argument of Heuristic 8.8 is the same in rotated sections, and the quantities that fix the scale are invariant under rotating the sections (the paragraph after Proposition 11.3).
- My text also named the lower limit η > 4/n of Example 7.2. Leaving it out is acceptable in a labelled heuristic stated up to orders of magnitude.

**Required fix R2** (abstract, l. 57): resolved, with exactly my text ("on which, heuristically, the spreading scheme is slow").

**Optional changes.** Each uses exactly my text, and none introduces an error.
- **(a)** Theorem 1.6, l. 158: "(namely d = d_{Ω₁}, defined in Section 10)". d_{Ω₁} is defined in §10.2, Lemma 10.2(b) gives 0 ≤ d_{Ω₁} < c₀⁻¹ log(6/p), and §10.3 proves the theorem with this d. So the statement now supports its uses in Corollaries 10.5(a) and 10.6, Remarks 10.7(a) and 10.8(b), and Proposition 11.3.
- **(b)** §1.2, l. 155: "on which, heuristically, the spreading scheme is slow (Heuristics 7.7 and 8.8)". Correct.
- **(c)** §1.5, l. 187: "it reduces to Remark 8.9 up to the constant factor". Correct, since 10·4^s against 2^s gives the same exponent 2s + 1.
- **(d)** Proposition 11.3, proof of (d), l. 1316: "where A ≥ 2 is the constant of Theorem 2.6". Correct: the A of Proposition 6.1 is the constant of Theorem 2.6.
- **(e)** Organization, l. 195: "with the shape of a counterexample (Proposition 11.3) and a reduction of Problem 7.4 (Proposition 11.6)". Correct.
- My suggestion (f) concerned `STATUS.md` only and was not applied to the paper, which is fine.

**Nothing else changed.**
- The 7 hunks are exactly R1, R2 and (a)–(e).
- The author line (l. 47), `pdfauthor` (l. 7) and the acknowledgment line (l. 1407) are unchanged; the acknowledgment has the same md5 as before.
- `code/` is unchanged (`check_v3.py` 743df9d6…, `check_v3.txt` 856fd32f…), so no rerun is needed.
- In `STATUS.md`, only the status line changed.

**Build** (fresh copy in /tmp/audit1_v3r1, nice 10, timeout 600).
- Three pdflatex passes, each with exit code 0. LaTeX and package warnings per pass: 606, 2, 0. The first pass has only undefined references, and the second only the two standard rerun notices.
- The final log has no warnings, no overfull or underfull boxes, and no undefined references or citations.
- pdfinfo: 33 pages; the Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty; there is no custom metadata and no metadata stream. The size is 703,722 bytes, the same as the working-tree `main.pdf`. I did not diff the PDFs.
- All 99 label numbers are the same as in the draft build. The only page change is that Problem 11.4 moves from p. 30 to p. 31.
