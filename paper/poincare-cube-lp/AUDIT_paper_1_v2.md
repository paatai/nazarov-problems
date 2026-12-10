# Paper audit 1, version 2 — `paper/poincare-cube-lp/` (N205)

Auditor: paper auditor 1 (version 2), 2026-12-10. Audited: `main.tex` md5 `51b522e5ea50951a5e7803cbff53dd40` (commit
`6f9cd44f`, 903 lines), working-tree `main.pdf` md5 `bf09a363d666d5043f3d1e5b1885d115` (21 pp.), `STATUS.md` (section
"Version 2"). Sources read: `targets/ROLES.md`; under `targets/poincare-cube-lp/`: `AUDIT.md` (md5 `c59bff16…`),
`constructor_B.md` (`2a056e74…`), `audit_hostile_B.md` (`7f9b2f57…`), `blind_statements_B.md` (`40641187…`),
`blind_reconstruction_B.md` (`fd3da6af…`), `blind_reconstruction_B2.md` (`b56fdee3…`). These md5s match `STATUS.md`. I also
read `git diff e90500ca 6f9cd44f -- main.tex`, the stored outputs in `code/` that the paper quotes, and `AUDIT_paper_1.md` (for
the format only). I did not read the other paper audit. No git command that writes was run. Nothing was edited except this file
and `code_audit1_v2/`.

## Verdict: **PASS WITH FIXES**

The mathematics of Section 8 is correct. I checked every line of Theorem G and Corollary H, including Proposition 8.11 (‡). Every
inequality holds. The constants combine correctly: c₁ = 0.044, C₄ = 451, ε₂ = c₁/224 and c = c₁/4 = 0.011 prove Theorem G, and
any c < (2/5)c₁ = 0.0176 would also work. The corrected affine bound 0.044δ is right, and so is the mean-zero-derivative
threshold p ≥ 1.7689 (exact value 1.768826…). The Ehrhard credit and the proof sketch are correct, and all seven new
bibliography entries agree with the DOI registry's metadata.

The slip in the level-2 blind reconstruction (B2) is real but minor. It does not affect B2's proof of R2, so the claim that
Theorem G and Corollary H were verified by both kinds of pass is accurate.

Three fixes are required, all about wording and precision:
- **R1:** say in the paper that B2 has the slip and that it is harmless.
- **R2:** correct the "Marks" paragraph. As written, it says that the version given is always a blind reconstruction's, which
  is false for Lemma 8.7, Proposition 8.8 and Lemma 8.9.
- **R3:** make the definition of δ₁ in Proposition 8.11 complete.

The build is clean, and so are the formalities.

---

## 1. Theorem G and Corollary H, line by line

Notation as in the paper: 𝓡(y,h) = |y+h|^p − |y|^p − pF(y)h, 𝓠(s) = 𝓡(1,s), Φ_p = E|ψ′|^p − Var_p(ψ). Numerical spot
checks are in `code_audit1_v2/check_section8.py` (output `check_section8_output.txt`). They are evidence only. The verdicts rest
on the analytic checks below.

| item | verdict | what was checked |
|---|---|---|
| §8 preamble, (8.1) | correct | Φ_p(λu) = \|λ\|^pΦ_p(u); I = ρ∘𝒩⁻¹. |
| Thm 8.1 (Ehrhard) + sketch | correct, credited KNOWN | See §4 below. |
| Lemma 8.3(a),(b) for 1 < p ≤ 2 | correct | Subadditivity of t^{p−1}; for y < 0 < x, (A^q+B^q)/2 ≤ ((A+B)/2)^q. Then (b) follows from (a). Sampled max of 𝓡/(2^δ\|h\|^p) is 0.99983. |
| Lemma 8.3(c), p ≥ 3/2 | correct | (i) \|1+rs\| ≤ 2 gives \|1+rs\|^{p−2} ≥ 2^{−δ}. (ii) For s ≥ 1, f(u) = (1+u)^p − u^p − pu^{p−1} is nonincreasing (tangent line of the concave t^{p−1}), so f ≥ f(1) = 2^p−1−p ≥ 0.3284. (iii) For s ≤ −1 the bracket is ≥ (1−u)² + (p−1)u ≥ (1−u)² + u/2 ≥ 7/16, minimum at u = 3/4. (iv) (3/8)2^{−1/2} = 0.2652 > 1/4. The consequence E\|g′\|^p ≤ 2(4ε)^{p/2} follows from Jensen on {\|g′\| ≤ 1} and 4ε ≤ 1. |
| Lemma 8.4(a)–(e) | correct | (a) IBP: the polynomial growth kills the boundary terms. (b) (h_kρ)′ = −√(k+1) h_{k+1}ρ, then Parseval. Equality case ⇔ ĥ_k = 0 for k ≥ 2; E u² ≤ ½E u′² when û₀ = û₁ = 0. (c) d/dθ X_θ = Y_θ, Hölder in θ: (π/2)^{q−1}·(π/2). (d) MT ≤ u(M)²ρ(M) + 2√(TC), u(M)²ρ(M) ≤ 4C, 2√(TC) ≤ T + C, hence T ≤ 5C/(M−1). Hardy: M S_r ≤ q S_r^{1/q′} D^{1/q}. (e) Standard. |
| Lemma 8.5 (compactness) | correct | Hölder-½ equicontinuity on [−M,M]; bound on u_k(0); tails 2·10C + 2·10C = 40C over M−1 (Fatou); identification of the weak limit through ζ/ρ ∈ L². |
| Lemma 8.6 (spikes) | correct | 5η_k^{q_k} + 4(2/M)^{q_k}C_V, with (2/M)^{q_k} ≤ (2/M)^{3/2}. Then (a+b)^q ≤ 2^{q−1}(a^q+b^q) for the centred version (left implicit in the paper; see S5). |
| Lemma 8.7 (affine, p ∈ [1.9,2)) | correct | See §3. |
| Prop 8.8 (Eψ′ = 0) | correct | See §3. |
| Lemma 8.9 (linear term) | correct | E[F(a+Z)g] = E[θg], using Eg = E[Zg] = 0. **Case \|a\| ≤ 2:** \|θ\| ≤ δ(1+y²) ≤ 9δ(1+z²), with max_{0<t<1} t^{1−δ}log(1/t) = 1/(e(1−δ)) ≤ 0.736. **Case \|a\| > 2, \|z\| ≤ \|a\|/2:** δz²/2. **Case \|z\| > \|a\|/2:** \|a+r\| < 3\|z\|; the log bounds by the mean value theorem; the integral over {\|a+r\| < 1} is 2δ(1/(1−δ)² + log\|a\|/(1−δ)) ≤ δ(8 + 4log(2\|z\|)). Moreover t² + 4.1t − t log(3t) − 4 log(2t) is increasing on [1,∞) with value 1.2288 at t = 1, and 4.1² − 4·4.21 = −0.03 < 0. ‖1+Z²‖₃ ≤ 1 + 15^{1/3} = 3.4662 (exact value 28^{1/3} = 3.0366), and 13·3.467 = 45.07 ≤ 45.1. Sampled max of \|θ\|/(13δ(1+z²)) is 0.141. |
| Lemma 8.10 (blow-up, ¾) | correct | Negation with ε_B = δ_B = 1/k. Step 1: 1 ≤ t_k^{−δ_k} ≤ (ε₂δ_k)^{−δ_k/2} → 1, since δ log δ → 0. Step 3: E u_k² ≤ 2^δ·2/(p(p−1)). Step 4: E\|v_k\|^p ≤ 4t^δ, γ(·) ≤ 4t², E\|v_k\| ≤ 4^{1/p}(4t²)^{1/p′} = 4t^{2/p′}. Step 5: E[ZG_k] = EG_k′ = 0 and ‖Z‖_{p′} ≤ ‖Z‖₃. Step 6: x_k^{p_k} → x² as x_k → x, p_k → 2. |
| **Prop 8.11 (‡), c₁ = 0.044** | **correct** | See below. |
| Prop 8.13 (global compactness) | correct | E u_k² ≤ L_k^{δ_k} = e^{√δ_k}; E\|v_k\| ≤ L_k^{1−p_k} = e^{−(1−δ_k)/√δ_k}. Var_p(ψ_k) = E𝓡(m_k,h_k) because Eh_k = 0. The Hermite equality case gives U_* = ±Z. b_k → β by weak convergence tested against 1. E𝓠(g_k′) = \|b_k\|^{−p_k} − 1. |
| Proof of Thm G | correct | Φ^♭ = Φ_p − cδE\|ψ′\|^p; E\|ψ_k′\|^p = \|b_k\|^p(1+ε_k) with ε_k ≤ ε₀ ≤ ¼; c₁/2 − (5/4)(c₁/4) = 3c₁/16 = 0.00825 > 0. The negation is used with c = c₁/4 fixed and δ_k ∈ (0, δ₁], δ_k → 0; Proposition 8.13 applies with η_k = cδ_k → 0. |
| Proof of Cor H | correct | Thm 8.1 (equimeasurability and the gradient inequality) plus Thm G for ψ = φ^♯. κ^G_p ≥ (1−cδ)^{−1/p}. |
| Rem 8.14 (†) | accurately described | Matches `constructor_B.md` §4 and the hostile's table A: 0.79, 399, e^{6000}, 1.00602, 0.0016001, margin 0.0034δ, δ up to 1.177·10⁻⁶, c = c_A/8 = 0.00285. |
| Rem 8.15 ([numerical]) | correct | Var_p(ψ) = min_m E𝓡(m, ψ−m): the tangent line at m lies below \|·\|^p, with equality at m = Eψ. The ratios 1.000855 and 1.009958 at m = −0.25 match `explore_HL2_output.txt`. |
| Rem 8.16 (‡) | correct as a remark | CLT limit (φ ∈ C², bounded φ″, uniform integrability); the nonexpansivity remark is right; nothing on Problem 1.10 is claimed. |
| §9: Problem 9.1 and the lines after it | correct | p_G ≤ 2 − δ₀; p_G > 1 from √(2/π) < 1 at p = 1 (a mean-zero extremal gives Var₁ = E\|φ − Eφ\|) and continuity; p₀ ≥ p_G. All quoted numbers (1.121589, 1.034878, 1.017861, 1.003634; 0.243, 0.349, 0.357, 0.363) match `gauss1d_ratio_output.txt`. |

**Proposition 8.11 in detail.** Expansion (8.3) is exact: E\|1+g′\|^p = 1+ε because Eg′ = 0, and \|E(a+Z+g)\|^p = \|a\|^p
because Eg = 0.

Size of g: ‖g‖_p ≤ (π/2)‖g′‖_p ≤ (π/2)2^{1/p}·2ε^{1/2}, and π·2^{2/3} = 4.987 ≤ 5. This uses ε ≤ ε₀ ≤ ¼ and p ≥ 3/2.

Linear term: Lemma 8.9 applies, because g is Lipschitz with Eg = 0, E[Zg] = Eg′ = 0 (Lemma 8.4(a)), p ≥ 3/2 and δ ≤ ½. It gives
p·45.1·5 < 451 = C₄.

Main term: Lemma 8.7 applies because δ ≤ δ₁ ≤ 0.1.

Regime ε ≤ ε₂δ:
- 2^δ(π/2)^p·2 ≤ 2^{1/2}(π/2)²·2 = 6.979 ≤ 7.
- 7(4ε₂δ)^{p/2} = 28ε₂δ(4ε₂δ)^{−δ/2}, and the last factor is ≤ 2. In fact it is ≤ 1.61 for all δ ≤ 0.1 when ε₂ = 0.044/224.
- 56ε₂ = c₁/4.
- The linear term is ≤ c₁δ/4 once δ ≤ c₁²/(16C₄²ε₂) = 3.03·10⁻⁶.

Regime ε ≥ ε₂δ:
- C₄δε^{1/2} ≤ (c₁/2)δ + (C₄²/(2c₁))δε, by AM–GM with √c₁ and C₄ε^{1/2}/√c₁.
- Therefore Φ_p ≥ (c₁/2)δ + ε(¼ − C₄²δ/(2c₁)), and this is ≥ (c₁/2)δ once δ ≤ c₁/(2C₄²) = 1.08·10⁻⁷.

Both regimes give Φ_p(a+Z+g) ≥ (c₁/2)δ. The substituted hypotheses match: Lemma 8.9 needs Eg = E[Zg] = 0 and p ≥ 3/2; Lemma 8.7
needs δ ≤ 0.1. The combination therefore proves the proposition, and with it Theorem G. The only gap is in the text: the closing
sentence defines δ₁ from the "small δ" conditions alone and omits δ ≤ δ_B, which is the hypothesis of the second regime (fix R3).

## 2. The slip in B2's Lemma 4.1 — decision

**The slip is real.** In Lemma 4.1, case a > 2 with \|z\| > a/2, B2 writes

  \|r(z)\| ≤ δ\|z\|(8/\|z\| + log(3\|z\|) + log(2\|z\|)) ≤ δ(8 + 2\|z\| log(3+\|z\|)) ≤ δΛ₂(z), where Λ₂(z) = 8 + z²/2 + 2\|z\| log(3+\|z\|).

- The first inequality is correct; I re-derived it.
- The middle inequality is equivalent to log(6z²) ≤ 2 log(3+\|z\|), that is, to 5z² − 6\|z\| − 9 ≤ 0. So it is **false for
  \|z\| > (3+3√6)/5 = 2.0697**. For example, at z = 10 the left side is 71.97 and the right side is 59.30.
- The final inequality is **true**. It is equivalent to h(z) := log(6z²/(3+\|z\|)²) − \|z\|/2 ≤ 0. For \|z\| ≥ 1 we have
  h′ = 6/(\|z\|(3+\|z\|)) − ½, which vanishes only at z₀ = (√57 − 3)/2. Hence max h = max(h(1), h(z₀)) = h(z₀) = −1.0277 < 0.

**The slip is minor and fixable.** Delete the middle term and use log(6z²/(3+\|z\|)²) ≤ \|z\|/2 for \|z\| ≥ 1, which holds
because the term z²/2 of Λ₂ absorbs the difference.

With this fix:
- Lemma 4.1 and its constant C_L are unchanged.
- The case \|a\| ≤ 2 of Lemma 4.1 is correct as written. Its ratio tends to 1 only as \|z\| → ∞ and stays below 1; the largest
  sampled value is 0.9495 (`locate_B2_max_output.txt`).
- B2's Proposition 6.1, Theorem 7.2 and Remark 7.3 need only C_L < ∞.

So **the slip does not undermine B2's proof of R2.**

There is a further consequence. B2's ℓ_a is the same affine approximant as the write-up's (α, β), and max(Λ₁, Λ₂) ≤ 13(1+z²):
the sampled max of the ratio is 0.628, and an analytic proof is easy, namely 5 + 12.5z² ≥ 2\|z\| log(3+\|z\|). So B2's corrected
lemma implies the bound \|θ\| ≤ 13δ(1+z²) of Lemma 8.9, and leaving Lemma 8.9 unmarked is justified.

**Verification claims and marks.**
- Correct: "Theorem G and Corollary H verified by both kinds of pass". The hostile audit checked the write-up's proof (c = 0.00285).
  B2 reconstructed Theorem G at level 2 (c = 1/40), and blind B proved Corollary H given Theorem G. The disclosure "at level 2"
  is correct.
- Correct: the ‡ on Proposition 8.11, the † on Remark 8.14 and on the explicit bound of Proposition 8.8, and the [numerical] tags.
- Missing: the paper does not mention the slip, although it replaces B2's linear-term lemma and relies on B2 for the two-pass
  claim. It must say so (fix R1).
- False as written: the Marks paragraph says that wherever the two passes argued differently, "the version given here is a blind
  reconstruction's". This is not true of Lemma 8.7, Proposition 8.8 and Lemma 8.9, which are the write-up's versions. The
  paragraph also does not say that Lemmas 8.3–8.6, 8.10 and Proposition 8.13 are steps of B2's proof (fix R2).

## 3. Affine bound 0.044δ and the mean-zero-derivative case

**Lemma 8.7.**
- B₁ ≥ 0 by subadditivity of t^β, and B₂ ≥ 0 by Jensen.
- For \|a\| ≥ 1: (a²+1)^β − a^{2β} ≤ β\|a\|^{−δ} (mean value theorem, β − 1 < 0), so B₁ ≥ 1 − p/2 = δ/2.
- For \|a\| < 1:
  - The Taylor remainder identity holds for both orders of s and s̄. On {\|Z\| ≤ 1}, max(S, s̄) ≤ 2s̄ because 2\|a\| ≤ 1 + a².
  - S − s̄ = Z² − 1 + 2aZ. I recomputed κ₂ = 2𝒩(1) − 1 − 2ρ(1) = 0.198748043 and κ₀ = 2κ₂ = 0.397496086 (quadrature and
    closed form).
  - κ₀ + 4a²κ₂ ≥ κ₀s̄ because 4κ₂ ≥ κ₀.
  - β(1−β) = pδ/4. The exponents are 2^{β−2} = 2^{−1−δ/2} and s̄^{β−1} = s̄^{−δ/2}, which gives pκ₀δ/2^{4+δ/2}·s̄^{−δ/2}. Since
    s̄ < 2, this is ≥ pκ₀δ/2^{4+δ}.
  - At p = 1.9 the value is 0.0440416 (rounded-down κ₀; increasing in p), which is ≥ 0.044.
- Direct quadrature gives Φ_p(a+Z)/δ = 0.3468 at p = 1.9, a = 0, increasing in \|a\|. The values quoted after the lemma (0.3468,
  0.3557, 0.3630, 0.3646; 0.36481…) match `r5_affine_scan_output.txt`.

**Proposition 8.8.**
- Var_p(ψ) = E𝓡(a, g) ≤ 2^δE\|g\|^p.
- Mills ratio: 𝒩̄(0)/ρ(0) = √(π/2), and the ratio decreases.
- ‖Sv‖₁ ≤ 4√(π/2)‖v‖₁, and ‖Sv‖₂ ≤ 2^{−1/2}‖v‖₂ (Hermite gap, because EG = E[ZG] = 0).
- Riesz–Thorin with θ = 2(q−1)/q gives exponents 2 − q and 2(q−1), so C^⊥_q = (4√(π/2))^{2−q}2^{1−q} = ½(8√(π/2))^{2−q}.
- g = Sg′ because Eg = Eg′ = 0.
- The threshold is log 2/log(16√(π/2)) = 0.2311739, so p ≥ 1.768826. Hence "1.769" and "1.7689" are both inside the proved
  range.
- The † on the explicit bound alone is right. The qualitative claim (Φ_p ≥ 0 on [1.769, 2]) was also proved by blind B, with a
  different constant (0.886).

## 4. Ehrhard reduction: credit and sketch

**Credit.** Crediting Theorem 8.1 as KNOWN, to Ehrhard [Ehr83, Ehr84] with [CK01], is correct and matches fix F3 of the hostile
audit. The DOI registry's metadata confirms all seven new entries:
- Ehr83: Math. Scand. 53 (1983), starting at p. 281.
- Ehr84: Ann. Sci. ÉNS (4) 17 (1984), no. 2, 317–332.
- CK01: Calc. Var. PDE 13 (2001), no. 1, 1–18.
- Bob97: Ann. Probab. 25 (1997), no. 1, 206–214.
- Bor75: Invent. Math. 30 (1975), no. 2, 207–216.
- ST74: English translation in J. Soviet Math. 9 (1978), 9–18.
- Pis86: LNM 1206 (1986), 167–241.

**Sketch.**
- Step (a):
  - T = 𝒩̄⁻¹∘μ is increasing, with T′ = ϱ/I(μ), because ρ(𝒩̄⁻¹(y)) = I(y).
  - Coarea gives m = ϱ a.e. Bobkov's inequality for θ(v) gives I(μ(t)) ≤ P(t) at Lebesgue points of P ∈ L¹.
  - Hölder gives G ≥ I(μ)^pϱ^{1−p}.
  - The substitution s = T(t) gives ∫T′^{1−p}I(μ) dt = ∫I(μ)^pϱ^{1−p} dt.
- Step (b):
  - v_ε = u + εy has no critical points, and its law has the continuous positive density ∫ε⁻¹ρ((t−u)/ε)dγ_n.
  - Convergence in probability gives convergence of the rearrangements at continuity points, and weak L^p compactness on
    (−M, M) gives lower semicontinuity.
  - Density of C_c^∞ handles general u, and ∫\|u^♯\|^p = ∫\|u\|^p.
- Step (c) is right.

The sketch is correct and adequate for a known theorem; it is labelled a sketch, and it follows blind B's R1. Optional precision
points are listed under S2 and S3.

## 5. Marks

- † (hostile only): Theorem C(b), Remarks 3.5 and 3.6, Remark 7.1(a),(b), the bound ½(16√(π/2))^{2−p}, Remark 8.14, and
  p_G ≤ 2 − 10⁻⁶. All are correct.
- p₀ = 2 − 10⁻⁶ appears unmarked in the credits, but each time it is said there that only the hostile audit checked it.
  Acceptable.
- ‡ (writer's own): Proposition 8.11 and Remark 8.16 in version 2; the version-1 items are unchanged. Correct. The sentence
  "only Proposition 8.11 … is used in the proofs" is true: Theorem G's proof uses Proposition 8.11, and no other marked statement
  is used in any listed proof.
- [numerical]: the values after Lemma 8.7, Remark 8.15, p_* and p_G ≈ 1.1156. Correct.
- Fix R2 is required, because the general sentence of the Marks paragraph is inaccurate for §8.

## 6. Build and formalities

**Original source.** I ran four `pdflatex` passes in a fresh `/tmp/pcl2-audit1`:
- 0 errors, 0 LaTeX or package warnings, no undefined references or citations, no "??" in the PDF text, and no overfull boxes;
- eight underfull `\hbox`es, all in the `sloppypar` file list of §10, as reported in STATUS;
- 21 pages;
- PDF Title as in STATUS, Author "Curated by Paata Ivanisvili", Creator and Producer empty.

**Formalities.**
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are present.
- The prescribed acknowledgment sentence occurs exactly once, verbatim, in both the TeX source and the PDF.
- A grep for company names, product names, e-mail patterns, URLs, `\address`, `\email`, `\thanks` and affiliation words matches
  only the acknowledgment line. The `doi:`/arXiv identifiers are not URLs.

**Fixed copy.** `apply_fixes.py` checks that each Old string occurs exactly once in `main.tex` (R1: 1, R2: 1, R3: 1) and
applies all three fixes to a copy, which I built with four passes in a fresh `/tmp/pcl2-audit1-fixed`:
- 0 errors, 0 warnings, 0 overfull boxes, no "??";
- the same eight underfull `\hbox`es;
- 21 pages.

I checked the rendered text of the three passages.

---

## Required fixes (exact; each Old occurs exactly once in `main.tex`)

**R1. §1.7, "Results added in version 2": disclose B2's slip and why it is harmless.**

Old:
```
and for the linear term (Lemma~\ref{lem:G-linear}) in place of its own; this gives $c=c_1/4$ with $c_1=0.044$.
```
New:
```
and for the linear term (Lemma~\ref{lem:G-linear}) in place of its own; this gives $c=c_1/4$ with $c_1=0.044$. In the second blind reconstruction's proof of its own bound for the linear term, one intermediate inequality is false for $|z|>2.07$; its final pointwise bound holds, because it contains the term $\frac12\delta z^2$, and it is at most $13\delta(1+z^2)$ for the same affine approximation of $F(a+z)$ as in Lemma~\ref{lem:G-linear}. So that reconstruction also covers Lemma~\ref{lem:G-linear}, and its proof of Theorem~\ref{thmG} is not affected.
```

**R2. §1.7, "Marks": the general sentence is false for Lemma 8.7, Proposition 8.8 and Lemma 8.9 (write-up's versions), and
it does not say that Lemmas 8.3–8.6, 8.10 and Proposition 8.13 are steps of B2's proof.**

Old:
```
the lemmas of Section~\ref{sec:gauss} named above), the version given here is a blind reconstruction's.
```
New:
```
the proof of Theorem~\ref{thmG}), the version given here is a blind reconstruction's; in particular Lemmas~\ref{lem:G-pointwise}--\ref{lem:G-spikes}, \ref{lem:G-blowup} and Proposition~\ref{prop:G-global} are steps of the second blind reconstruction's proof, and not all of them occur in the write-up. The exceptions are Lemma~\ref{lem:G-affine}, Proposition~\ref{prop:G-meanzero} and Lemma~\ref{lem:G-linear}, which are given in the write-up's version, as checked (for Lemma~\ref{lem:G-affine}, corrected) by the hostile audit.
```

**R3. End of the proof of Proposition 8.11 (‡): δ₁ must also satisfy δ ≤ δ_B (the second regime) and δ ≤ 0.1 (Lemma 8.7).**

Old:
```
The conditions ``for small $\delta$'' depend only on $c_1$, $C_4$ and $\eps_2$, which gives $\delta_1$.
```
New:
```
The conditions ``for small $\delta$'' depend only on $c_1$, $C_4$ and $\eps_2$; together with $\delta\le0.1$ and $\delta\le\delta_B$ they give $\delta_1$.
```

## Optional suggestions (not required)

- **S1 (§1.5).** "The two inputs that are not soft are a bound for the affine functions $a+x$ (Lemma~\ref{lem:G-affine}) and a
  Gaussian Hardy inequality" leaves out the linear-term bound, Lemma 8.9, which is equally explicit. For example, write "The
  inputs that are not soft are bounds for the affine functions $a+x$ (Lemma~\ref{lem:G-affine}) and for the linear term
  (Lemma~\ref{lem:G-linear}), and a Gaussian Hardy inequality".
- **S2 (sketch of Theorem 8.1, step (b)).** "then $\psi$ is locally absolutely continuous" could read "then $\psi$ agrees
  almost everywhere with a locally absolutely continuous function". For the nondecreasing $u^\sharp$ that function is $u^\sharp$
  itself, since a monotone function equal a.e. to a continuous one is that function.
- **S3 (credit).** If the writer can check them, give section or theorem numbers in [Ehr84] and [CK01] for the Pólya–Szegő
  statement. Ehrhard's note "Un principe de symétrisation dans les espaces de Gauss", Probability in Banach Spaces IV, Lecture
  Notes in Math. 990 (1983), 92–101, which the DOI registry also lists, could be cited as well. Not needed for correctness.
- **S4 (§9, after Problem 9.1).** The short argument for $p_G>1$ is new in version 2 and is unmarked. It is the Gaussian analogue
  of the folklore remark of §1.2, so leaving it unmarked is defensible. Alternatively, add \newinpaper.
- **S5 (Lemma 8.6, last line).** After "Finally $|\E V_k|\le\|V_k\|_{q_k}$", one could add "and
  $|x-y|^{q}\le2^{q-1}(|x|^q+|y|^q)$".
- **S6 (after both paper audits pass).** In "Marks", replace "and those added in the second version await audit" by "and those
  added in the second version were checked by its two paper audits", as was done for version 1.

## Files (`code_audit1_v2/`, all small text files)

- `check_section8.py`, output `check_section8_output.txt` (about 20 s, mpmath, 50 digits):
  - the B2 middle and final steps, with the closed-form threshold 2.0697 and the maximum −1.0277;
  - sampled pointwise bounds for B2's Lemma 4.1 and for Lemma 8.9;
  - Lemma 8.9's auxiliary inequalities;
  - κ₀, κ₂ and 0.0440416;
  - the threshold 0.2311739 of Proposition 8.8;
  - the constants of Lemma 8.3;
  - every constant of Proposition 8.11 and of the proof of Theorem G.
- `locate_B2_max.py`, output `locate_B2_max_output.txt` (11 s, numpy grid with a 30-digit re-evaluation): the maximum of B2's
  pointwise ratio, 0.9495 < 1.
- `apply_fixes.py`, output `apply_fixes_output.txt`: checks that each Old occurs exactly once and writes the fixed copy.
  Usage: `python3 apply_fixes.py ../main.tex /tmp/<dir>/main.tex`.

---

## Confirmation of revision 1

**Result: PASS.**

What was confirmed (2026-12-10):
- Commit `4ee0a89f`. Its `main.tex` has md5 `84c5f4da5ee824143f629105b27450b4`, the same in the commit and in the working tree.
- Working-tree `main.pdf`: md5 `f57def337adc8da869577bb51309edc4`, 21 pages. The PDF is not in the commit (held back).
- I read `git diff 6f9cd44f 4ee0a89f -- paper/poincare-cube-lp/main.tex` in full, both as a line diff and as a word diff.

**(a) My fixes are in place.**
- R1 is in place verbatim.
- R2 is in place in substance. The merged sentence contains my text and adds two things: "Theorem~\ref{thm:ehrhard} and" in
  the parenthesis, and the closing clause on the blind reconstructions.
- R3 is replaced by a fuller sentence that contains my two conditions, δ ≤ 0.1 and δ ≤ δ_B.

**(b) The merged and other changes are correct.**

*"Theorem 8.1 and".* This is correct. The write-up and the first blind reconstruction argued differently, and the credits say
that the sketch given is the first blind reconstruction's proof. The Marks sentence now agrees with that.

*"the blind reconstructions proved versions of them with other constants".* This is correct for all three results:
- **Lemma 8.7** has two blind versions, both with other constants: 0.205δ on [1.9, 2) (first blind reconstruction, R5) and
  0.1δ for δ ≤ 0.005 (second blind reconstruction, Lemma 3.1).
- **Proposition 8.8** was proved on [1.769, 2] in the form Var_p ≤ 0.886·E|ψ′|^p (first blind reconstruction, R4).
- **Lemma 8.9** corresponds to the bound with Λ₁, Λ₂ and C_L = 11.51 (second blind reconstruction, Lemma 4.1). The slip in its
  proof is disclosed by R1, and its final bound holds.

*The new formula for δ₁.* Apart from the ε-dependence handled by ε₀ = ε_B, the proof of Proposition 8.11 imposes exactly these
conditions on δ:
1. δ ≤ 0.1, for Lemma 8.7. This also gives p ≥ 3/2, which Lemmas 8.3 and 8.9 need.
2. Two conditions that the proof calls "for small δ", both on the line ending "for small $\delta$":
   - (4ε₂δ)^{−δ/2} ≤ 2. This depends only on ε₂, and the left side tends to 1 as δ → 0.
   - C₄(ε₂δ)^{1/2} ≤ c₁/4, that is, δ ≤ c₁²/(16C₄²ε₂).
3. In the second regime, δ ≤ δ_B.
4. In the second regime, δ ≤ c₁/(2C₄²).

The term **c₁/(2C₄²) is required, and it is correct.** That regime ends with
(c₁/2)δ + ε(¼ − C₄²δ/(2c₁)) ≥ (c₁/2)δ, which needs the coefficient of ε to be nonnegative, since ε ≥ ε₂δ > 0.
Indeed ¼ − C₄²δ/(2c₁) ≥ 0 exactly when δ ≤ c₁/(2C₄²), which is about 1.08·10⁻⁷. The proof states this bound explicitly rather
than as "for small δ", so it must appear separately in δ₁. My R3 omitted it; the replacement repairs that.

So δ₁ = min{0.1, δ_B, c₁/(2C₄²), δ₂} is complete and lies in (0, 0.1], as the statement requires. Here δ₂ depends only on c₁,
C₄ and ε₂, so δ₁ depends only on these and on δ_B.

**(c) Nothing else changed.**
- The `main.tex` diff consists of these three lines only: 3 insertions and 3 deletions, at source lines 223, 224 and 743.
- No other part of `main.tex` changed.
- `code/` is unchanged.

**(d) Fresh build.** I extracted `git show 4ee0a89f:paper/poincare-cube-lp/main.tex` into a fresh `/tmp/pcl2-audit1-rev1` and
ran four `pdflatex` passes:
- 0 errors.
- 0 warnings. The only line matching "warning" is the banner of the `infwarerr` package.
- No undefined references, no overfull boxes and no "??".
- The same 8 underfull `\hbox`es as before, all in the file list of §10.
- 21 pages, Author "Curated by Paata Ivanisvili".
- The `pdftotext` output is byte-identical to that of the working-tree `main.pdf`; the PDF md5 differs only through build
  metadata.
- The three revised passages render correctly.

**Reminder, not blocking.** S6 still applies. Once both confirmations pass, "those added in the second version await audit" in
Marks can be updated.
