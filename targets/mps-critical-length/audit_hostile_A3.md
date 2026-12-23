Curated by Paata Ivanisvili

# Hostile audit A3 — target `mps-critical-length` (N138): Theorem 7 and Corollaries 8–12

- Audited file: `constructor_A3.md`, md5 7a6858c7cdd3d6b8952fc1c04f35d8bc. Statements: `blind_statements_A3.md`, md5 6eeade7d7c46205303bd535780eaa82f.
- Work of 22 December 2026, 03:03 PT to the time at the end. `blind_reconstruction_A3.md` was not opened, nor any other blind file except the statements. A folder in /tmp whose name points to a blind reader was seen in a listing and not opened.
- Code: `code_audit_A3/` (own programs). Third-party papers only in /tmp.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 7 (L² lower bound on a shorter interval ⇒ L¹ lower bound with weights 1/j) | **VALID WITH FIXES** (F1, wording of a constant) |
| Corollary 8 (Nazarov's theorem, c(T) ≥ c_0(T−1)³ for 1 < T ≤ 2) | **VALID WITH FIXES** (F3, the comparison with the literature) |
| Corollary 9 (upper uniform density < T; uniform version) | **VALID** |
| Corollary 10 (length 1, locally sub-critical 1-separated sets, all complex coefficients) | **VALID** |
| Corollary 11 (gaps → ∞, constant through T and the L² constant) | **VALID** (accept only the wording of Section 7) |
| Corollary 12 (sub-critical part plus K lattice runs) | **VALID WITH FIXES** (F2, the citation) |

No gap in any argument. The fixes change no step of a proof. N138 stays **PARTIAL**.
Novelty: new as far as I can tell; modest. The scheme is that of McGehee–Pigno–Smith and Nazarov; the first step is different (Section 6).

## 1. Theorem 7, line by line

**Step 0.** ∫_{I'}|1−e(ht)|²dt ≤ 4π²h²∫_I t²dt = π²h²T³/3 ≥ 2A gives h ≥ (6A)^{1/2}/(πT^{3/2}). Correct. A ≤ T is correct (one coefficient).

**Step 1.** v ↦ Σb_kc_k is well defined on V, because (7.1) makes the exponentials linearly independent on I'. Its norm is ≤ A^{−1/2}‖b‖_2. The Riesz representative of a functional L is conjugate linear in L, and \bar{Q_b} is this representative, so Q_b is linear in b. Hence Q_b = Σb_jq_j and (2.1) holds for all b at once. This is the point of the definition: a bound for each q_j alone would not be enough.

**Step 2.** ψ_j^♯(y) = q_j^♯(y)ĝ(y−λ_j) by Fubini, so ψ_j^♯(λ_k) = δ_jk ĝ(0) = δ_jk exactly. supp g is a compact subset of (−ρ,ρ), so ψ_j vanishes *near* ±T/2 and is a C^∞ function on the circle R/TZ. ĝ(x) = ĝ_0(ρx) gives |ĝ(x)| ≤ B/(1+ρ²x²). ‖g‖_2 = b_0ρ^{−1/2}, so ‖ψ_j‖_∞ ≤ b_0(ρA)^{−1/2}. (2.4): for fixed s the function Σb_je(−λ_js)q_j(·−s) is a translate of Q_{b(s)} with ‖b(s)‖ = ‖b‖; Minkowski gives the claim. The two lattice sums: 2Σ_{d≥0}(1+ρ²h²d²)^{−1} ≤ 2+π/(ρh), with h = γ and h = 1/T. Correct.

**Step 3.** #J_m ≤ 2^m gives Σ_{J_m}1/j ≤ 1 and Σ_{J_m}1/j² ≤ 2^{−m}. x_m is Lipschitz, so Σ|x̂_m(n)| < ∞ and h_m is in the disc algebra of the circle of length T; so is exp(−εΣh_l). ‖h_m‖² ≤ 2‖x_m‖². √2Σ_{l>m}2^{−l/2} = κ2^{−m/2} with κ = 2+√2. |e^{−z}−1| ≤ |z| for Re z ≥ 0. x ≤ ε^{−1}e^ε(1−e^{−εx}) on [0,1] and the telescoping sum give |F| ≤ A_0e^ε/ε. Correct.

**Step 4.** Recomputed term by term.
- (2.7) is Parseval for the L² functions G_l and p_le(λ_k·) on the circle; only n ≥ 0 occur.
- n = 0: only l = m contributes; the error is ≤ T^{−1/2}‖G_m−1‖/k.
- n ≥ 1, l ≥ m−1: (Σ|Ĝ_l(n)|²)^{1/2} ≤ T^{−1/2}‖G_l−1‖, since n ≠ 0. Σ_n|p_l^♯(λ_k+n/T)|² ≤ 2^{−l}(T/A)B²WW'. The sum over l is ≤ 4·2^{−m} (2 for m = 0) < 8/k. Correct.
- n ≥ 1, l ≤ m−2: j < 2^{l+1} ≤ 2^{m−1} and k ≥ 2^m, so λ_k−λ_j ≥ γ(k−j) > γ2^{m−1} = D > γk/4. All n are positive, so λ_k+n/T is *farther* from λ_j. Σ_{n≥1}(D+n/T)^{−4} ≤ T/(3D³), D^{−3/2} ≤ 8(γk)^{−3/2} ≤ 8γ^{−3/2}/k. With negative n the points λ_k+n/T would run through the block l, and the bound would fail; the one-sided spectrum is really used. Correct.
- (2.8) and (2.9) follow with the constants as printed.

**The order of the blocks** is right for real frequencies: G_m contains the *higher* blocks l > m, and the leak goes to frequencies above the block, where the distance is ≥ γ(k−j).

**Uniformity.** The bounds contain only T, ρ, A, γ and the absolute constants b_0, B. N, the λ_j and a do not occur, provided W and W' are read as the upper bounds 2+π/(ργ) and 2+πT/ρ (F1). *Monotonicity in A*: with γ from Step 0 every term of C_1 is non-increasing in A and 1/A_0 is increasing. Correct; also checked numerically.

## 2. The corollaries

**Corollary 8.** k^♯(x) = (2T'/π)cos(πT'x)/(1−4T'²x²) and Σ_{d≥1}2/(4T'²d²−1) = 1−(π/2T')cot(π/2T') recomputed. This gives A = cot(π/(T+1)), positive for T > 1. With γ = 1: A_0 ≍ (T−1)^{−1}, C_1 ≍ (T−1)^{−2} (third term), c ≍ (T−1)³. Evaluation of (2.9) for T−1 = 1, …, 10^{−5}: c/(T−1)³ lies between 3.0·10^{−5} and 8.4·10^{−5} (`exponent_check.py`).

**Corollary 9.** Kahane's theorem is used in the correct form (Section 3). *Compactness argument for the uniform constant*, attacked in each step: (i) A(Λ) is invariant under translations; (ii) the union of translates at mutual distance ≥ R_0+γ has gaps ≥ γ, and a closed interval of length R_0 meets at most one translate, so the local count is preserved; (iii) D⁺ ≤ θT < T' = (1+θ)T/2, strictly; (iv) Kahane's constant holds for all finite sums over the infinite union, so A(Λ_n) ≥ A(Λ_∞) > 0 for every n. This contradicts A(Λ_n) → 0. Correct. The constant is not explicit. The class is empty if θTR_0 < 1.

**Corollary 10.** With q = (1+δ/M)^{−1}: an interval of length R_0 with s ≥ M+1 points has s ≤ qR_0+M+1, which is ≤ θR_0, θ = (1+q)/2, as soon as R_0 ≥ 2(M+1)/(1−q). For s ≤ M use R_0 ≥ M/θ. The consequence "if C(1) = 0 …" is the correct contrapositive.

**Corollary 11.** T/2−ρ = T/4 for ρ = T/4, and the rank of λ_k is k+1. Correct.

**Corollary 12.** The delicate points hold.
- *Ranks in Λ, blocks of S.* #J_m ≤ 2^m, and λ_k−λ_j ≥ r(λ_k)−r(λ_j) for all λ_j < λ_k in Λ, in particular for λ_j ∈ S and λ_k ∈ R. So the terms with n ≥ 1 are ≤ C_1ε/r_k ≤ 1/(2r_k) at frequencies of R as well.
- *n = 0 at frequencies of R.* They do not vanish, since ψ_j is biorthogonal only within S. The bound (2W+4ρ^{−2})A^{−1/2}B/r_k is correct (T = 1; Σ_{r_j<r_k/2}1/r_j ≤ 1+log r_k ≤ r_k).
- *Absorption.* Σ_R|a_k||P_k| ≤ C_2Σ_R|a_k|/r_k ≤ C_2C_R∫_I|f|. No smallness is needed, because Σ_R|a_k|/r_k is bounded by ∫_I|f| independently of S. The result is Σ_Λ|a_j|/j ≤ (2eA_0/ε+(2C_2+1)C_R)∫_I|f|. Correct; there is no circularity.
- *C_R.* The bound 260.1 for one run in an *arbitrary* 1-separated set is **Theorem D** of the paper, read together with its proof. Corollary E of the paper assumes that Λ itself is a union of runs and does not give this (F2).

The reduction stated after Corollary 12 is correct as a statement about near-minimizing sequences for each fixed (R_0, θ, K).

## 3. Cited theorems against the sources

- **Kahane 1957**, Ann. Inst. Fourier 7, 293–314 (original read): Théorème 4 says that for a "suite régulière" (separated, p. 297) the infimum of the lengths |I| for which the L² norm on I is equivalent to the ℓ² norm of the coefficients is 2πΔ, for exponentials e^{iλx}. Δ is defined as the infimum of the uniform densities of well distributed sequences containing Λ, and it equals lim_t limsup_r n(r,r+t)/t (p. 303), which for separated sets is D⁺. In the normalization e(λt) the condition is |I| > D⁺. As used. (Restated in the same form in arXiv:1807.02619, Theorem 1.3.)
- **Jaming–Saba**, arXiv:2311.17714: Theorem C(iii)(b) and Theorem 4.2 have the exponent 15/2; the last sentence of Section 4 says that δ^{15/2} can be replaced by δ^{7+η} for any fixed η (F3). Question 3 asks for a quantitative version for gaps → ∞. As cited.
- **Jaming–Kellay–Saba–Wang**, arXiv:2409.07093 (J. Fourier Anal. Appl. 31 (2025), art. 23): after Theorem 1.5, "our proof uses a compactness argument so that we don't obtain an estimate … It would be interesting to obtain such an estimate." As cited. They also say that Haraux's constants "are difficult to compute explicitly".
- **Nazarov 1995** (the author's draft): window (π/2)cos πt ∗ ψ and diagonal dominance for gaps ≥ 1; the dual function is the same as here. No remark on density.

## 4. Attempts to break the claims (floating point, evidence only)

| Program | Test | Result |
|---|---|---|
| `dual_check.py` | every inequality (2.1)–(2.8) as a quotient left/right, for sets with clusters (gaps 0.15 and 0.3), random gaps, k^{1.7} with T = 0.4, T = 1, 1.2, 2.3; four choices of phases | all quotients ≤ 1 up to rounding ((2.4) is almost an equality); exactness of (2.2) to 10^{−6} or better; negative spectrum of G_m ≤ 2·10^{−10} |
| `cor12_check.py` | dual function of S at the frequencies of R, two types of sets with 2 runs, N = 144 to 640 | max r|P| on R between 0.63 and 0.71, not growing with N |
| `exponent_check.py` | exponent of Corollary 8, monotonicity of c in A, the bound A ≥ cot(π/(T+1)) | confirmed |
| `class_check.py` | smallest A over sets with λ_{k+M}−λ_k ≥ M+δ, four pairs (M,δ), N = 50 to 800 | independent of N (0.55, 0.45, 0.37, 0.83) |
| `ratio_search.py` | minimization of ∫|f|/Σ|a_j|/j over complex a for sub-critical patterns, N ≤ 64 | smallest value 0.42; no sign of decay beyond that of integer sets |
| constructor's two programs, rerun | numbers in Sections 4 and 5 of the audited file | reproduced |

Special cases: N = 1; sets with fewer than M+1 points; T' close to D⁺; S or R empty. Nothing fails.

*Is the statement trivial?* No. Splitting Λ into boundedly many sets with gaps ≥ 1+δ and using Nazarov's theorem for each fails, because the partial sums are not controlled in L¹. A window with diagonal dominance need not exist for sets with density < T but small gaps.

## 5. Fixes (all minor)

- **F1.** In Step 2 define W := 2+π/(ργ) and W' := 2+πT/ρ (upper bounds of the two suprema). As printed, W is a supremum over the given set, so C_1 and c in (2.8), (2.9) would depend on the λ_j.
- **F2.** Corollary 12 and the end of its proof: cite Theorem D of the paper (sum over the K runs) instead of Corollary E, and for slowly drifting pieces Theorem H (κ ≤ 10^{−3}, constant 272.68 for each piece) instead of Corollary I.
- **F3.** Corollary 8 and Section 6: "Jaming and Saba have the exponent 15/2" → "15/2, and 7+η for every η > 0 by a remark at the end of their Section 4".
- **F4.** Corollary 11: say that the constant is expressed through T *and the L² constant*; the latter depends on the sequence (Haraux's constant is explicit but, in the words of the four authors, difficult to compute).

Optional (mine): with |ĝ(x)| ≤ B(ρ|x|)^{−3/2} in the case l ≤ m−2 the same proof gives c(T) ≥ c_0(T−1)^{5/2}. Not needed.

## 6. Novelty

Searches on 22 December 2026: web searches with nine different formulations (density, Riesz sequence, biorthogonal functions, short intervals, Ingham–Beurling in L¹, Hardy's inequality on Paley–Wiener spaces, Kozma–Olevskii, thesis); arXiv listings; works citing Hudson–Leckband 1992, Jaming–Kellay–Saba (Math. Ann. 389), the survey and the paper with Wang (open citation data); zbMATH (partly unavailable). Read in the relevant parts: the survey (Theorem C, Section 4.2, open problems), the paper with Wang (introduction and Section 2), Kahane 1957 (pseudo-periods), Nazarov's draft (Section 1). Full text searched for density, Riesz sequences and biorthogonal functions: Jaming–Kellay–Saba (no occurrence), Kozma–Nitzan–Olevskii, arXiv:2110.02090 (only L²). Seen only as abstract, review or introduction: Mehrenberger, Komornik–Loreti and coauthors (only L²), Ohrysko, arXiv:2610.14981 (uses the known inequality), Dyakonov 1996 (H¹, integers).

- I found no L¹ inequality with weights 1/j under a density condition, and no statement "Riesz sequence on a shorter interval ⇒ L¹ bound". The survey and the paper with Wang state only the gap condition and the case of gaps → ∞.
- Known: the dual function (McGehee–Pigno–Smith; Nazarov); that density < |I| gives a Riesz sequence (Kahane, Beurling). New as far as I can tell: the use of exactly biorthogonal, spectrally localized functions in place of the window, and with it Theorem 7, Corollaries 9, 10, 12 and the constant in Corollary 11. The step is short, and specialists may consider it natural.
- **Not seen:** the full text of C. Saba's thesis (Bordeaux 2024; the archive showed a bot check, abstract only: quadratic frequencies, explicit bounds, gaps → ∞, lacunary and multidimensional sets; no density); M. Sababheh 2011.

## 7. Wording I accept for the sheet

> **(H1)** Let T > 0, 0 < ρ < T/2, A > 0. If ∫_{|t|≤T/2−ρ}|Σc_je^{2πiλ_jt}|²dt ≥ AΣ|c_j|² for all c ∈ C^N, then ∫_{|t|≤T/2}|Σa_je^{2πiλ_jt}|dt ≥ c(T,ρ,A)Σ|a_j|/j for all a ∈ C^N, with a constant that does not depend on N, λ and a.
> **(H2)** Hence inequality (1) at Δ = 1 holds for **all complex** a_j if the 1-separated set {λ_j} has at most θR_0 points in every interval of length R_0 (θ < 1 and R_0 ≥ 1 fixed; constant c(R_0,θ)); for instance if λ_{k+M}−λ_k ≥ M+δ for all k. The same holds if the 1-separated set {λ_j} is the union of such a set and K lattice runs, i.e. sets of consecutive λ_j in one coset of ℤ (constant c(R_0,θ,K)).
> **(H3)** More generally Nazarov's inequality holds on an interval of length T for all finite subsets of a separated set with upper uniform density < T.
> So a negative answer needs sets with arbitrarily long stretches of gaps < 1+δ, for every δ > 0, that are not covered by a set as in (H2) and boundedly many lattice runs. New as far as we can tell; the scheme of proof is that of McGehee–Pigno–Smith and Nazarov.

Do not write that a question of Jaming–Kellay–Saba–Wang is "solved"; write "the constant is expressed through T and the L² constant of the sequence on |t| ≤ T/4". Do not write "all sub-critical sets" without the uniform local condition: for D⁺ < 1 without fixed R_0, θ the constant depends on the set.

## 8. Sentences that become incomplete (not changed by me)

`paper/mps-inequality/main.tex`, discussion of Question 9.4: in (a), sets in Z ∪ (Z+θ) whose runs have bounded length are now covered (every change of coset costs min{θ,1−θ}), and so are such sets together with boundedly many long runs; in (b), sets in which every M consecutive gaps contain one gap ≥ 1+δ are covered. "Sets with long runs and many junctions are covered by neither" stays true. The dyadic chains (Question 9.2) stay open.

Final version: 22 December 2026, 03:26 PT.
