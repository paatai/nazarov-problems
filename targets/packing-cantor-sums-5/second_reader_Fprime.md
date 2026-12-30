Curated by Paata Ivanisvili

# N191: second reading of Theorem F′ (Section 6 of n191_5_audit_hostile.md, md5 d252de5966bc0d0622d8359d4956f2e9)

**Verdict: VALID.** Two replacements are recommended (R1, R2 below, exact text); they remove a dependence on measurability statements that I could not check, and do not change the argument. Remarks (a)–(d) of the audit: correct (see Section 4).
Read: the audit file, Sections 0–9; my own reconstruction (n191_5_blind_reconstruction.md, quoted as [BR]). Not read: the constructor's text; so "as in 9A" was replaced by my own derivation of the dense part ([BR], Lemmas A, B) and of the transversality ([BR], Lemma D (ii)).

## 1. Statement

0 < a < 1/3, Z_a = {b ∈ (0,1/3): d_a+d_b < 1, P^{d_a+d_b}(C_a+C_b) = 0}. Claim: dim_H Z_a = 0. It implies Theorem F (a β-regular, even a β-Frostman measure with β > 0 does not charge sets of dimension 0).

## 2. Line by line

| Step | What I checked | Result |
|---|---|---|
| Reduction to I | {b: d_a+d_b < 1} is an interval (0,b*); Z_a is a countable union of its parts in compact I = [b₁,b₂] with b₂ < min(b*,1/3); Frostman needs a Borel (analytic) set | OK; see R1 |
| Step 0 | θ(b) = log(1/a)/log(1/b) is C¹ with θ' ≠ 0 on I: bi-Lipschitz. Rational or Liouville θ: dimension 0 (Jarník–Besicovitch: dim{‖qθ‖ < q^{−τ} i.o.} = 2/(1+τ)). Not Liouville and irrational ⇒ ‖qθ‖ ≥ cq^{−τ₀} for all q ≥ 1 ⇒ b ∈ G_τ for integers τ ≥ max(τ₀,1/c). G_τ is closed. A β-Frostman measure vanishes on sets of dimension < β | OK |
| Discrepancy | Erdős–Turán with ‖hθ‖^{−1} ≤ τh^τ: D_N ≤ C(1/H+τH^τ/N), H = N^{1/(1+τ)}: ≤ C_τN^{−η}, η = 1/(1+τ), uniform in the starting point and in b ∈ G_τ | OK |
| Step 1, order of constants | β → A = 2/(βlog(1/a)); τ → η; then ρ' (depends on β, τ); then ε; then the cutting of I (depends on τ); for each τ finitely many pieces, so the final union is countable | OK |
| Step 2, dense part | (1+2^κ)^{m+m''} ≤ 3a^{−m(D_κ(b)+δ)}, tilted mass ≤ C(b)a^{m(D_κ(b)−ε)}, gain 2^{−κρ'(1+θ₁)m}: the exponent is κρ'(1+θ₁)log 2−2εlog(1/a) = ½κρ'(1+θ₁)log 2 > 0 | OK |
| Step 3, m > A log N | for fixed (J,K,c) one interval of b-length ≤ Ca^m (even Ca^m/(m₀+K)); only K ≤ C(J+1) ≤ C'N occur; ∫Non_b(J,m)dρ ≤ C N a^{βm}·2e^{m(1+θ₂)H(ρ')} ≤ C N a^{βm/2}; Σ_{m>A log N} gives C N·N^{−Aβlog(1/a)/2} = C | OK |
| Step 4, m ≤ A log N | for fixed b and c the point ξ_J lies in an arc of length ≤ Ca^m; ≤ N₁ values of K for each J; #{J < 2N: ξ_J ∈ arc} ≤ C N a^m+C_τN^{1−η}; total weight of the non-dense c: Σ_{t<ρ'(m+m'')}binom ≤ 2e^{m(1+θ₂)H(ρ')} ≤ 2min(a^{−βm/2},e^{mη/(2A)}) and e^{mη/(2A)} ≤ N^{η/2} | OK |
| Step 4, sum | Σ_{m≤A log N}[N a^{(1−β/2)m}+N^{1−η/2}] ≤ C N, since β ≤ 1 | OK |
| Step 5 | pairs (n,J) ↔ (J,m), m = n−J, one to one; Fatou in N; liminf_N of the averages finite ⇒ for infinitely many N some n ∈ (N,2N] has F_b(n) ≤ const ⇒ infinitely many n ⇒ Theorem P with H(n) = {J < J_λ} | OK |
| Subcopy | b^{m₀}C_b ⊂ C_b, so P^s(C_a+b^{m₀}C_b) > 0 ⇒ P^s(C_a+C_b) > 0 | OK |

## 3. Recommended replacements (exact text)

**R1 (replaces the sentence "b ↦ P^{s(b)}(C_a+C_b) is Borel (…)" and the choice of ρ).** "Let F_b(n) = Σ φ_{n−J}(ξ_J), the sum over J_* ≤ J < n, where J_* ≥ J_λ for all b ∈ I (all quantities formed with b), and Z' = {b ∈ I : N^{−1}Σ_{N<n≤2N}F_b(n) → ∞ as N → ∞}. For fixed m and J, φ_m(ξ_J) is a Borel function of b (P(|U−zV_b| ≤ r) is upper
semicontinuous in (z,r,b)), so Z' is a Borel set. If b ∈ I∖Z', there are Λ and infinitely many n with F_b(n) ≤ Λ, and Theorem P gives P^{s(b)}(C_a+C_b) > 0. Hence Z_a ∩ I ⊂ Z', and it suffices to show dim_H Z' = 0. Suppose dim_H Z' > β > 0. By Frostman's lemma there is a Borel probability measure ρ on Z' with
ρ(B(x,r)) ≤ C_ρr^β." In Step 5 the contradiction is then: liminf_N N^{−1}Σ_{N<n≤2N}F_b(n) < ∞ for ρ-almost every b, but it is ∞ on Z'.
**R2 (replaces C(b) ≤ k and the set G).** "For every b with θ(b) ∉ ℚ the dense configurations contribute at most C(b)Σ_m e^{−cm} to every F_b(n). So only the non-dense part has to be averaged, and Steps 3–5 are used on G_τ ∩ I'." (No measurability of b ↦ C(b) is needed.)

## 4. Independent proof in the notation of [BR], and comparison

Let ρ be β-Frostman on the Borel set Z' (R1), S_m(J,b) the sparse sum of [BR, Section 4] with parameter ρ₀, A := 4/(βlog(1/a)). Fix τ, η = 1/(1+τ), and ρ₀ with h(ρ₀)(1+θ₂)log 2 ≤ min{½βlog(1/a), η/(2A)}.
*Deep part.* [BR, Lemma D (ii)]: ρ(B_c) ≤ C(a^m/K)^β ≤ Ca^{βm}. For J < 2N at most CN values of K and at most Cm values of m' occur, so ∫S_m(J,b)dρ ≤ CNm·a^{βm/2} without any regularity of ρ, and Σ_{m>A log N}CNm a^{βm/2} ≤ CN·N^{−2}log N·C ≤ C.
*Shallow part.* For b ∈ G_τ and every c with t(c) < ρ₀(m+m'), near-coincidence at (J,K) puts ξ_J into an arc of length ≤ Ca^m ([BR], proof of statement 4), so Σ_{J<2N}S_m(J,b) ≤ C2^{h(ρ₀)(m+m')}(Na^m+C_τN^{1−η}) ≤ C_τ(Na^{(1−β/2)m}+N^{1−η/2}) for m ≤ A log N; the sum over these m is ≤ C_τN.
Hence ∫_{G_τ}N^{−1}Σ_{N<n≤2N}Σ_{J_*≤J<n}S_{n−J}(J,b)dρ ≤ C_τ for all N ≥ 2. Fatou, [BR, Lemma 6.1] (dense part, for the fixed b) and Theorem P finish as in Section 2. ∎
*Comparison.* In [BR] (and in Theorem F) regularity is used at one place only: the number of windows K with T_K ∩ spt ρ ≠ ∅ is ≤ CJ^β, to compensate ρ(B_c) ≤ C(a^m/J)^β at **every** depth. F′ observes that the loss of a full factor N is harmless for m > A log N, and that for m ≤ A log N no average over b is needed. This is a real
simplification of the hypothesis, not only of the wording.

*The remarks of the audit.* (a) correct: α = θ(b), b = a^{1/α} is locally bi-Lipschitz, H^{δ_K} on F_K is positive, finite and gives no mass to sets of dimension 0. (b) correct with the quoted theorem of Hochman (quoted by me from memory: outside a set of b of packing dimension 0 one has Δ_n(b) ≥ c^n for infinitely many n; for a < 1/3 the bound at a holds for
all n, so the same n serve both); nothing else needs b < 1/3 (V_b ≥ 1−2b > 0; cylinders are disjoint in the space of digits). (c) correct. (d) correct: with η = 1/(1+τ) Step 4 gives Σ_J Non(J,m) ≤ C(Na^{m/2}+N^{1−η/2}) for m ≤ A log N.

## 5. Record

Not checked: the constructor's Section 9A itself, Remark 9.1, "sheet item (3)"; Jarník–Besicovitch and Hochman's theorem are quoted from memory.
Started Tue Dec 29 11:13:36 PM PST 2026; finished Tue Dec 29 11:15:45 PM PST 2026.
