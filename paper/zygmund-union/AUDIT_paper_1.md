# Paper audit 1 — `paper/zygmund-union/` (independent)

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` was not read). Audited files: `main.tex`
(md5 d7cbbd2c0620040a1cebfb286aaf6c9e, 630 lines), `main.pdf` (md5 e5bccf15bc70e7ee86bf7c10f446f8c7, 15 pp.), `STATUS.md`,
`code/`. The md5 sums of `main.tex` and `main.pdf` were re-checked at the end of the audit and are unchanged. Plain line
numbers refer to `main.tex`; "N93 l. x" refers
to Nazarov's draft `paper.tex`, fetched into `/tmp/audit1/paper_naz.tex` from
https://web.archive.org/web/2022/https://users.math.msu.edu/users/fedja/Published/paper.tex (redirects to the snapshot
20230322034253; 5506 lines, md5 347f6f8b717c4c5e0c658726c2e49bb3; header line 330 "28/DEC/1992"). Other sources, all kept in
`/tmp/audit1/` and none saved in the repository: Nazarov's 1995 preprint `logp.tex` (snapshot 20230322021940), Kovrijkine's
thesis (OCR text of the scanned thesis, DOI 10.7907/0p2k-ah86), the Bonami–Demange survey (journal PDF), Sartori's paper
(published version, DOI 10.1007/s00220-023-04752-3, and preprint arXiv:2101.06985). Scratch scripts: `/tmp/audit1/*.py`.

## 1. Summary

- **Mathematics (task 1).** I read every statement and every proof line by line: Theorems 1.1–1.7, Lemmas 2.1–2.5,
  Remark 2.6, Definition 3.1, Theorem 3.2, Lemma 3.3, Proposition 3.4, Remark 3.5, Lemma 4.1, Lemma 5.1, Remark 5.2,
  Corollary 5.3, Example 5.4, Corollary 1.4 (direct proof), Remark 5.5, Lemma 6.1, Remarks 6.2–6.3, Remark 7.1, Remark 8.1,
  the bullets of §9 and the claims of §10. I found **no mathematical error, no gap, and no wrong constant or quantifier**.
  Every use of N93 (Corollary 3.5′, Theorem 1.4, Theorem 3.6, the statements in §3.4, and all cited line ranges) matches the
  draft. Lemma 3.3 is a correct reading of N93 l. 3521–3609 and 3840–3876, including the misprint correction for l. 3876.
- **Task 2.** My own derivation (Section 4, written before I read §6) agrees with Remarks 6.2–6.3 and gives slightly more:
  here σ_ess is exactly the two-point set, and the interval is sharp for every E, not only for arcs. The constants of
  Remark 5.2 (n ≤ 757R/m⁵ and log F_{R,2} ≤ BR²m⁻¹¹ log(2R/m)) are correct.
- **Task 3.** The quotation (line 71) is verbatim N93 l. 3778–3784. Attribution and the novelty phrasing ("as far as we
  can tell", lines 147 and 149) agree with `targets/zygmund-union/AUDIT.md`. I checked the cited content of N93 §§3.4–3.5,
  the Main lemma of [Na2], [Ko, §1.4.3, Lemma 5], [BD, §2] and [Sa, Theorem 4.3 and Appendix A].
- **Task 4.** All nine references agree with zbMATH and Crossref, and no company names appear.
- **Task 5.** The build is clean, the committed PDF is current, and the metadata, `\author` line and acknowledgment line
  are as required.
- **Task 6.** `code/checks.py` reproduces `checks.txt` byte for byte, and `code/smallest_case.py` reproduces
  `smallest_case.txt` byte for byte.
- **One substantive problem, in §9 (numerics, labeled as evidence only).** The search for small eigenvalues never tries
  periodized arcs {x : dx mod 1 ∈ I}. As a result, several entries of Table 1 lie **above rigorous upper bounds** that
  follow from the paper's own Lemma 2.1 and Remark 6.2, and the trend sentence "The values for A_p ∪ (A_p+1) increase
  slowly with p" is an artifact of the search. No theorem is affected, but Table 1, the text after it and the code must be
  revised (R1). There is also one inaccurate word in §10 (R2).

## 2. FINAL VERDICT

**PASS WITH MINOR REVISIONS.** Two changes are required. R1: correct the §9 numerics (lines 566–590 and
`code/smallest_case.py`/`.txt`). R2: correct the word "explicit" in line 594.

## 3. Detailed checks

### Task 1 — mathematics

**§1 (lines 54–155).**
- Definitions (1.1)–(1.2), Z_R, U_R and Φ_R ∈ [1/m, ∞] (f = e_λ) are correct, and so are (W) and (S).
- Line 94: N_Λ is unbounded for Λ₂ = Λ₁ + 1 with Λ₁ infinite ✓.
- Line 104: if Λ₂ ⊂ Λ₁ + r, then φ(λ′) = λ′ − r has K_φ ≤ R(Λ₁). An unanchored pair gives the pair (λ, λ′ − r) in Λ₁²
  with nonzero difference s + r ✓.
- Line 142: for fixed E the ranks in (c) are finite once δ_R(m) < m − sin(πm)/π, because ‖X_E‖_ess ≤ s(E) ≤ sin(πm)/π ✓.
- The statements of Theorems 1.1–1.7 (lines 90–140) are exactly what is proved.

**§2.**
- Lemma 2.1 (161–176):
  - (a) The reduction to μ(E) = m is correct.
  - (b) The partial-sum argument is correct.
  - (c) L²_{DΛ′+c} = {e_c·g(D·)}, and N_{DΛ′+c}(Dr) = N_{Λ′}(r), vanishing off DZ ✓.
  - (d) ✓.
- Lemma 2.2 (180–191):
  - (a) ‖g‖₄⁴ = |b₀|² + Σ_{r≠0}|b_r|² ≤ ‖g‖⁴ + R(‖g‖⁴ − Σ|c_γ|⁴) ≤ (1+R)‖g‖⁴. The passage to general g via Fatou is
    correct.
  - (b) The constant J(1+R)^{1/2} and the threshold 1/(4J²(1+R)) are correct. J = 2 gives √2(1+R)^{1/4} and
    μ_R = 1 − 1/(16(1+R)) ✓.
- Lemma 2.3 (193–210):
  - (a) The bathtub argument with u = cos(2πrx − θ) is correct (x ↦ rx preserves μ, and the level set has measure m).
  - (b) β′ = 1 − cos πm ≥ 0, and x − sin x ≥ x³/6 − x⁵/120 ≥ x³/12 because x² < π² < 10 ✓.
  - (c) ✓.
- Lemma 2.4 (212–226):
  - Nazarov's Turán lemma is checked at N93 l. 1114–1127: Σ|c_k| ≤ (14/μ(e))^{n−1} sup_e|p|.
  - Chebyshev gives μ(e) ≥ m/2, hence c_J = (m/2)(m/28)^{2J−2} ✓.
  - Monotonicity holds (c₃ ≤ π²m³/12 ≤ β ≤ m, and c_{J+1} = (m/28)²c_J).
- Lemma 2.5 (228–234) ✓.
- Remark 2.6 (236–238):
  - ∫_E|f|² ≤ μ^{1/2}‖f‖₄² ≤ 2(1+R)^{1/2}μ^{1/2}‖f‖². This is the hypothesis of Mikheev's theorem as stated at
    N93 l. 3724–3735.
  - The S_p remark is at N93 l. 3737–3744 ✓.

**§3.**
- Definition 3.1 (244–246) matches N93 l. 2916–2927 and the periodic version at l. 3879–3885.
- Theorem 3.2 (248–252) is N93 Corollary 3.5′ (l. 3889–3900). The hypotheses τ ≤ 1 and μ(Ẽ) < 1 are corrections (a)
  and (b) of l. 3827–3834, and the translation of rotations into translations is correct. The stated hypothesis ν > 0 is
  implicit in N93 (the bound divides by ν).
- Lemma 3.3 (257–270), compared with N93:
  - The white intervals and (\*\*) are at l. 3591. The L² Turán lemma (Lemma 3.3) is at l. 3491–3502. Lemma 3.4 is at
    l. 3611–3637, with γ = ν/(8μ(E)), t = nτ and M ≥ M₀ giving μ(E_w) ≥ ν/2.
  - Correction (c) is at l. 3840–3846. The case M₀τ > 1 is at l. 3848–3876, where "E′ = R∖E" in l. 3876 must indeed read
    "E′ = E".
  - The extension to M = 1/(Pτ) for every integer 1 ≤ P ≤ 1/(M₀τ) uses only M ≥ M₀ (≥ 8n > 1) and 1/(Mτ) ∈ N ✓.
  - In case (i) the period is white. Indeed γ ≤ 1/8 (since ν ≤ μ(Ẽ)), and γ ≤ 1 − μ(Ẽ) when μ(Ẽ) ≥ 1/8 (since
    ν ≤ 1 − μ(Ẽ)). The constant (A‴n³μ(Ẽ)²/ν²)^{2n} follows from M = 1/τ < M₀ and γ.
- Proposition 3.4 (272–310), every step re-derived:
  - J ≤ ⌈4n/m⌉.
  - ψ is continuous, the three bulleted identities hold, and ∫₀¹ψ = m_j − m_j² > m_j/(2n) because 1 − m_j > 1/(2n).
  - σ and τ = σ/n ∈ (0, 1] exist as claimed, and μ(G_t) > m_j/2.
  - A unit vector a ⊥ V exists because dim V ≤ N(m/2) ≤ n.
  - κ² = (n+1)K(m/2)κ̃² ✓.
  - Theorem 3.2 applies with ν = m_j/(2n) and μ(Ẽ) ≤ 1, giving 𝒲 ✓.
- Remark 3.5 (312–318):
  - It matches N93 l. 3911–4011: the Hilbert–Schmidt estimate ‖Q_E‖²_HS ≤ Rμ(1−μ) at l. 3936ff, and
    n(E) = [4R(1−μ)/μ] with n(E) = 0 iff μ ≥ 4R/(4R+1) at l. 4005–4011. The proof of Theorem 3.6 is at l. 4017–4262.
  - The Main lemma of [Na2] (`logp.tex` l. 94–117) has the hypothesis
    (4/μ(E′)²)Σ_{i≠j}|χ̂_{E′}(m_i − m_j)|² ≤ n+1 for all E′ ⊂ E with μ(E′) ≥ μ(E)/2. Its conclusion is
    μ(E₁∖E) ≥ μ(E)/(4n) and ∫_{E₁} ≤ {An⁵/μ(E)²}^{3n}∫_E. So "stated in this form, with this Hilbert–Schmidt count as
    hypothesis" is accurate.

**§4.**
- Lemma 4.1 (322–328) ✓. Every r lies in (D_j/2, D_jL_j], and D_j | r iff i = j. For i < j the pair is unique.
- Theorem 1.1 (330–336) ✓. A common translation into [1, L_j] keeps disjointness and R, E′_j has measure m₀, and
  Lemma 2.1(c) applies.

**§5.**
- Lemma 5.1 (342–352) ✓: the square sum is Σ N′(r)|χ̂(r)|² ≤ R′m′(1−m′), and η = c/2.
- Theorem 1.2 (354–364) ✓:
  - #C_γ ≤ J, (j, j′, γ, γ′) determines the pair, and γ ≠ γ′, so N′(r) ≤ J²R.
  - μ_* = 1 − 1/(4J²(1+R)) and K_* = 2.
  - n = max{N(m/2), 2J²(1+R)} ≥ ⌈1/(2(1−μ_*))⌉ ✓, and 𝒲 uses K(m/2) = 2/c_J(m/2).
  - The bound is uniform in the shifts s_j.
- Remark 5.2 (366–368): (1) ✓. (2) is checked under Task 2 below. (3) agrees with [Ko, §1.4.3, Lemma 5]: the fibres are
  {λ′ + m : 0 ≤ m ≤ M} with M = [ab], the coefficients are trigonometric polynomials of degree M estimated by Turán's
  lemma, R ≤ (M+1)·N·(1+[2b]), and "the rest of the argument is the same as in Nazarov's proof".
- Theorem 1.3 (370–378) ✓:
  - R(C_λ) ≤ R+2.
  - c_* comes from N93 Theorem 3.6 with ε = 1 for each ρ ≤ R+2. The clusters may be infinite, which N93 allows.
    R(Λ′) = 0 gives C ≤ 1/μ.
  - N′(r) ≤ 2R+2K.
  - (N1) holds with μ_R.
- Corollary 5.3 (380–386) ✓. If r ∉ H there are at most K pairs. If r ∈ H, there are at most T−1 choices of
  r₀ ∈ H∖{r}, with at most R pairs each, so K_φ ≤ K + R(T−1) ≤ K + RT. The reduction to Λ₁ ≠ ∅ is handled.
- Example 5.4 (388–390) ✓:
  - Ratios greater than 4 give differences in (¾x_k, x_k), so R(Λ_i) ≤ 1.
  - Unanchored differences lie in (¾N_l, N_l) for l > k and in (−5/4·N_k, −¾N_k) for l < k. These intervals are
    pairwise disjoint because ¾N_{k+1} > 3N_k > 5/4·N_k, so K_φ ≤ 1.
  - The pigeonhole argument against finitely many translates is correct.
- Corollary 1.4, direct proof (392–402) ✓:
  - R₀: λ ∈ (r, rq₀/(q₀−1)] determines λ″.
  - K₀ − 1 ≥ 1/(√q₀ − 1) gives (K₀/(K₀−1))² ≤ q₀, so an open interval with endpoint ratio ≤ q₀ contains at most one point
    of a q₀-lacunary set. Hence close pairs form a matching.
  - For non-close pairs, |r| < max ≤ K₀|r|.
  - R′(q₀) = 2R₀ + 4(1 + log K₀/log q₀) ✓.
- Remark 5.5 (404–406) ✓, re-derived:
  - The two points of Λ₁ are at distance ≤ 2|r|, so λ ≤ Y = 2q₀|r|/(q₀−1).
  - The count over (r, Y+r] or (|r|, Y] is ≤ 1 + log((3q₀−1)/(q₀−1))/log q₀.
  - {4^k} ∪ {4^k+1} is a union of two 2.5-lacunary sequences with R = ∞ ✓.

**§6.**
- Lemma 6.1 (412–439):
  - (a) #B ≤ 8LR ✓.
  - (b) The pairs form a matching, |φ̂(r)| ≤ |χ̂_E(r)|, and |∫(χ_E − φ)|g|²| ≤ 2(1+R)^{1/2}‖χ_E − φ‖‖g‖² by
    Lemma 2.2(b) with J = 2 ✓.
  - (c) The two sums are each ≤ 2k²/(π²L), so ε_L ≤ 4k(1+R)^{1/2}/(π√L) ✓.
- Theorem 1.6 (441–445) ✓:
  - The perturbation is finite rank, so Weyl's theorem applies, and the numerical range bounds σ(T⁰).
  - For X_E: Y = [[0, X*], [X, 0]], Q_i is Hilbert–Schmidt, and σ_ess(Y) ⊂ [−s, s]. Since Y² = X*X ⊕ XX*, spectral
    mapping in the Calkin algebra gives ‖X_E‖_ess ≤ s(E).
- Remarks 6.2 and 6.3 are discussed under Task 2.

**§7. Theorem 1.5 (457–505) ✓.**
- Step 0: the residue classes mod D are orthogonal on E, and Lemma 2.1(c) applies.
- The parameters L, n = 8LR, ν_* and 𝒲 are consistent.
- Step 1 ✓.
- Step 2:
  - (a) ψ_G(s) ≤ ks ✓.
  - (b) The Parseval formula is correct.
  - 1 − sinc x ≥ min{x², 1}/12: for |x| ≤ π this follows from x²/6·(1 − x²/20) and π² < 10, and for |x| > π from
    1 − 1/π ≥ 1/12.
  - Since |2πrs₀| ≥ πm_G/k, the average is ≥ ν_*.
- Step 3:
  - G♭_t ∈ 𝒜_k and G♭_t + it ⊂ G. Since nt < s ≤ m_G/(2k), μ(G♭_t) > m_G − ks ≥ m_G/2.
  - γ ∈ [ν/8, 1/8] and M₀ ≤ 8n/ν.
  - P = min{k, ⌊1/(M₀τ)⌋}. Either M′ ≤ 2M₀ (because ⌊x⌋ ≥ x/2 for x ≥ 1), or M′ = n/(ks) ≤ n/ν. In both cases
    A″n²M′/γ ≤ 128A″n³/ν².
  - The black arcs have total length < μ(Ẽ)/(1−γ), so μ(G∖W) ≤ ν/7 and μ(W) ≥ m_G + 5ν/14 ≥ m_G + ν_*/4.
- Step 4: at most ⌈4/ν_*⌉ steps are needed.
- Remark 7.1 ✓.

**§8. Theorem 1.7 (513–544) ✓.**
- The two forms of (b) are equivalent, and (a)⇔(b) holds.
- (c)⇒(a): δ = min{δ_R, m′/2} and dim V_i ≤ 4Rm′(1−m′)/δ². The lower bound
  (m′ − δ/2)(‖g‖² + ‖h‖²) − 2(m′−δ)‖g‖‖h‖ ≥ (δ/2)‖f‖² holds. Then N = N′ + ⌊8Rm′/δ²⌋ and K = 2/δ.
- (a)⇒(c): the polar-decomposition argument is correct. n_i ≤ Rm(1−m)/δ², and f = g − Ug gives
  ∫_E|f|² ≤ 2δ‖f‖² = ‖f‖²/(2Φ_R), a contradiction. Then N′ = ⌊32Rm(1−m)Φ_R²⌋. The bound δ_R ≤ β(m)/4 follows from
  Remark 6.2 (Φ_R ≥ 1/β).
- (a)⇔(d) ✓.
- Finite sets: Lemma 2.1(b) ✓. Extremal sets: u − c has at most 2N zeros, the components are arcs with distinct
  endpoints, E_f ∈ 𝒜_N, Ψ is continuous, and sup = 1/Ψ(f_*) ≤ C(E_{f_*}, Λ) ✓.
- (e)⇔(a) ✓.
- Remark 8.1 (546–548) ✓: |∫(χ_E − χ_{E″})|f|²| ≤ 2(1+R)^{1/2}μ(E△E″)^{1/2}‖f‖².

**§9 (550–590).**
- Question 9.1 and its consequences for (S) and (W) (line 558) ✓.
- Bullets (560–562) ✓. I re-derived K_φ ≤ #i(A): for fixed r and d = i(a), the equation a′ − a = r + d ≠ 0 has at most
  one solution in a Sidon set.
- The A_p are Sidon sets [ET] ✓.
- Line 564 (extremal sets in 𝒜_N; unbounded number of arcs; not preimages) ✓.
- Numerics: see Task 6 and R1.

**§10 (592–594).** Correct, except for the word "explicit" (R2).

### Task 2 — statements beyond the verified list of `AUDIT.md`

The verified list is A1.3 (Theorem 1.1), A3 (Theorem 1.2), A4/A4′ (Theorem 1.3 and Corollary 1.4), A5 (Theorem 1.6),
A6/A6-arc (Theorem 1.5) and A7.1/Cor. A2 (Theorem 1.7), with fixes F1–F6. The statements below go beyond it; all were
checked in Task 1.

| statement | lines | verdict |
|---|---|---|
| Lemma 2.2: constants √2(1+R)^{1/4}, μ_R | 180–191 | correct |
| Lemma 2.3(b): β(m) ≥ π²m³/12 | 197, 208 | correct |
| Lemma 2.4: explicit c_J(m), monotonicity | 212–226 | correct |
| Proposition 3.4: explicit n, 𝒲, exponent ⌈4n/m⌉ | 272–310 | correct |
| Remark 5.2(2): n ≤ 757R/m⁵, log F_{R,2} ≤ BR²m⁻¹¹ log(2R/m) | 367 | correct (below) |
| Corollary 5.3; Example 5.4 | 380–390 | correct |
| Corollary 1.4, direct proof (R₀, K₀, R′(q₀)); Remark 5.5 | 392–406 | correct |
| Lemma 6.1(c) | 421, 434–438 | correct |
| Remark 6.2 (sharpness) | 447–449 | correct (Section 4) |
| Remark 6.3 (V = L²_B, dim ≤ 8LR, K = 2/β(m)) | 451–453 | correct (needs ε_L ≤ β(m)/2, as stated) |
| Remarks 7.1, 8.1; "Moreover" part of Theorem 1.7; line 142; δ_R ≤ β/4 (line 534) | various | correct |
| §9 bullets and line 564 | 560–564 | correct |
| §9 numerics, Table 1 | 566–590 | **not correct as presented: R1** |
| §10: "constants … explicit" | 594 | **inaccurate: R2** |

**Remark 5.2(2), re-derived.** For J = 2 we have c₂ = β, and β(m/2) ≥ π²(m/2)³/12 = π²m³/96. Hence
N(m/2) = ⌊16R(m/2)(1−m/2)/β(m/2)²⌋ ≤ 8Rm·96²/(π⁴m⁶) = 73728R/(π⁴m⁵) = 756.89R/m⁵ < 757R/m⁵ (π⁴ = 97.409). Also
2J²(1+R) = 8(1+R) ≤ 16R ≤ 757R/m⁵, so n ≤ 757R/m⁵. Since n ≥ 16, log(4A‴n⁵/m²) ≤ C log(2R/m), and the factor
1 + 2(n+1)/β(m/2) is polynomial in R/m. Therefore log 𝒲 ≲ (R/m⁵) log(2R/m). With ⌈4n/m⌉ ≲ R/m⁶ this gives
log F_{R,2} ≤ log 2 + ⌈4n/m⌉ log 𝒲 ≤ BR²m⁻¹¹ log(2R/m) ✓.

### Task 3 — quotations and attribution

- **Quotation (lines 70–72)** is word-for-word identical to N93 l. 3778–3784. The context sentence (line 69, "Immediately
  after this theorem and its Corollary 3.7, in §3.4") and the identification in line 73 ((3.1) is R(Λ) < ∞, and C(E,Λ)
  is the constant in (3.2)) agree with N93 l. 3697–3717.
- **Zygmund (line 65).** N93 l. 3697: "In 1948, Zygmund proved the following uniqueness theorem", with (3.1) and (3.2).
  The phrase "we use the formulation of [Na1, §3.4]" is appropriate.
- **(1.3)** = N93 Theorem 3.6 (l. 3754–3760) ✓.
- **Mikheev** (line 85 and Remark 2.6) = N93 l. 3721–3744 ✓.
- **Nazarov's expansion scheme** (line 145, the "[Nazarov]" label of Proposition 3.4, Remark 3.5) ✓:
  - "the only place where (3.1) is used" agrees with N93 l. 3936 and with Nazarov's own remark at l. 3778.
  - The "Main lemma" of the 1995 preprint is as described.
- **Fixed shifts** (line 147, Remark 5.2(3)):
  - N93 §3.5 (l. 4265–4330): a partition Σ = ∪Σ_j with sup μ(Σ_j) < ∞ and the bounded cross term R̃(Σ), which is
    condition (3.4). Fibres are estimated by Chapter 2, and the cross terms separately ✓.
  - Kovrijkine is as described above ✓.
  - "the case Λ₂ ⊂ Λ₁ + r … is known for each fixed r, with a constant depending on r" ✓.
- **Qualitative results** (line 149: Zygmund, Mikheev as quoted in N93, [HJ], [BD]) ✓. [BD, §2] proves "Zygmund's
  original theorem on finite unions of lacunary sets" by three steps: smoothing χ_E with de la Vallée Poussin means,
  removing finitely many points (their Lemma 2.13), and a Zygmund/Turán lemma on bounded clusters (their Lemma 2.14). This
  matches "smoothing of χ_E and removal of finitely many frequencies, as presented in [BD]".
- **[Na2], [Sa]** (line 149) ✓. The published version of [Sa] has "Theorem 4.3 (Nazarov)" and "Appendix A:
  Log-integrability … we provide the proof of Theorem 4.3 … we claim no originality". The latest preprint version numbers
  these Theorem 2.6 and Appendix B; the paper cites the journal, so its numbering is correct.
- **Novelty.** The only novelty claims are line 147 ("What is new in Theorem 1.2, as far as we can tell, is the uniformity
  in the translations") and line 149 ("As far as we can tell, Theorems 1.1, 1.3, 1.5, 1.6 and 1.7 and Corollary 1.4 are
  new"). Both are consistent with the NEW-AFAWCT classifications in `AUDIT.md` (A3 uniformity; mechanism N93 §3.5 and
  Kovrijkine). No unqualified claim of novelty or priority appears anywhere (searched for "new", "first", "novel").

### Task 4 — references (zbMATH / Crossref)

| item | lines | check |
|---|---|---|
| [BD] | 601–602 | zbMATH 1107.30021: Collect. Math. 2006, Spec. Iss. (vol. 57, Extra), 1–36 ✓. Volume 57 could be added (O5). |
| [ET] | 604–605 | Crossref 10.1112/jlms/s1-16.4.212: J. London Math. Soc. s1-16 (1941), no. 4, 212–215 ✓ |
| [HJ] | 607–608 | zbMATH 0827.42001: Ergebnisse (3) 28, Berlin 1994 ✓ (publisher omitted) |
| [Ko] | 610–611 | Ph.D. thesis, California Institute of Technology, 2000, title "Some Estimates of Fourier Transforms" ✓ (DOI 10.7907/0p2k-ah86, O5) |
| [Mi] | 613–614 | zbMATH 0314.42012: Mat. Sb. 98(140) (1975), [no. 4], 538–563; translation zbMATH 0371.42006 and Crossref 10.1070/SM1975v027n04ABEH002525: Math. USSR-Sb. 27 (1975), no. 4, 481–502 ✓ |
| [Na1] | 616–617 | zbMATH 0801.42001: Algebra i Analiz 5 (1993), no. 4, 3–66; translation zbMATH 0822.42001: St. Petersburg Math. J. 5 (1994), no. 4, 663–717 ✓. File date 28 December 1992 (N93 l. 330) and archive URL ✓ |
| [Na2] | 619–620 | title as in `logp.tex` ✓; 1995 from the archived preprint list ✓; archive URL ✓ |
| [Sa] | 622–623 | Crossref 10.1007/s00220-023-04752-3: Comm. Math. Phys. 402 (2023), no. 2, 1513–1549 ✓ |
| [Zy] | 625–626 | zbMATH 0032.06301: Ann. Soc. Polon. Math. 21 (1948), 52–69 ✓ |

The bibliography contains no company names: publishers are omitted, and only a university and an archive URL appear.

### Task 5 — build and metadata

- I compiled 3 × `pdflatex` in `/tmp/audit1/build`. The log has no LaTeX or package warnings, no undefined references
  and no over- or underfull boxes (the only match for "warning" is the package name `infwarerr`). The PDF has 15 pages.
- The committed PDF is current. After normalizing /CreationDate, /ModDate and /ID, the rebuilt PDF is byte-identical
  to `main.pdf` (504380 bytes), and the `pdftotext` outputs are identical.
- `pdfinfo`: Title "On Nazarov's question about unions of two Zygmund spectra"; Author "Curated by Paata Ivanisvili";
  Creator and Producer empty. The source has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 43) and the
  matching `\hypersetup` (line 5) ✓.
- Line 597, the last line before the bibliography, is exactly the prescribed acknowledgment sentence. A case-insensitive
  search for company, lab, product and agent terms in `main.tex` and `code/` finds no other occurrence ✓.

### Task 6 — code

- `code/checks.py` rerun in `/tmp/audit1/code_run`: output byte-identical to `checks.txt` ✓.
- `code/smallest_case.py` rerun (97 s; I inserted only one `np.savez` line to dump the sets, with no change to the
  random-number calls): output byte-identical to `smallest_case.txt` ✓.
- Code review:
  - `gram` is exact for |x − y| < G/2. This holds, since all elements are ≤ 8240 < 16384.
  - `values_at_midpoints` evaluates at cell midpoints ✓.
  - Line 566 describes `adversarial` correctly (an arc, a random set, four sublevel sets, ≤ 40 alternations) and the
    local searches correctly (150 proposals).
- Additional tests (`/tmp/audit1/sidon_beta.py`, `periodized_check.py`, `periodized_all.py`, `exact_union.py`): see R1.

## 4. Task 2 — my own derivation of the sharpness in Remarks 6.2–6.3 (written BEFORE reading §6)

At this point I had read only the statement of Theorem 1.6 (lines 124–126: σ_ess(T_E) ⊂ [μ(E) − s(E), μ(E) + s(E)] with
s(E) = sup_{r≠0} |χ̂_E(r)|, and ‖X_E‖_ess ≤ s(E)) and line 128 ("In general the interval cannot be shortened").

**Claim D1.** Let Λ1 = {4^j : j ≥ 0}, Λ2 = Λ1 + 1, Λ = Λ1 ∪ Λ2, and let E ⊂ T be measurable with 0 < μ(E) = μ < 1.
Put c = χ̂_E(1). Then σ_ess(T_E) = {μ − |c|, μ + |c|} and ‖X_E‖_ess = |c|. If E is an arc of length m ∈ (0, 1), then
|c| = s(E) = sin(πm)/π, so σ_ess(T_E) = {m − sin(πm)/π, m + sin(πm)/π}. Thus both endpoints of the interval of Theorem 1.6
belong to σ_ess(T_E): the interval is the convex hull of σ_ess and cannot be shortened at either end. Moreover,
μ − s(E) = m − sin(πm)/π equals the lower bound of Theorem 1.6 (equality in the bathtub bound of Lemma 2.3).

*Proof.*
- (i) Λ1 ∩ Λ2 = ∅, since 4^j + 1 is 2 or odd > 1, while 4^k is 1 or even. R(Λ1) = R(Λ2) = 1, since by base-4 digits
  4^j − 4^k (j ≠ k) determines (j, k).
- (ii) Use the orthonormal basis e_{4^j}, e_{4^j+1}. The matrix of T_E is G_{λ,λ′} = ⟨T_E e_{λ′}, e_λ⟩ = χ̂_E(λ − λ′).
  Group the basis into the 2-dimensional blocks H_j = span{e_{4^j}, e_{4^j+1}}. Within H_j the matrix is
  [[μ, c̄], [c, μ]], with eigenvalues μ ± |c|. Let B be the block-diagonal part and K = T_E − B. The entries of K are
  χ̂_E(4^j − 4^k + ε) with j ≠ k and ε = a − b ∈ {−1, 0, 1} (a, b ∈ {0, 1}; ε = 0 occurs twice). Since 4^j − 4^k is a
  nonzero multiple of 3, and these numbers are distinct for distinct ordered pairs (j, k), the integers 4^j − 4^k + ε
  are pairwise distinct and nonzero (the residue mod 3 recovers ε). Hence ‖K‖²_HS ≤ 2 Σ_{r≠0} |χ̂_E(r)|² = 2(μ − μ²) < ∞,
  so K is Hilbert–Schmidt and self-adjoint.
- (iii) B has the two eigenvalues μ ± |c|, each of infinite multiplicity (if c = 0, then B = μ·I). So σ_ess(B) = {μ ± |c|},
  and by Weyl's theorem σ_ess(T_E) = σ_ess(B + K) = σ_ess(B).
- (iv) The matrix entries of X_E are ⟨X_E e_{4^k}, e_{4^j+1}⟩ = χ̂_E(4^j − 4^k + 1). The part j = k equals c·U, where
  U e_{4^j} = e_{4^j+1} is unitary from L²_{Λ1} to L²_{Λ2}. The rest is Hilbert–Schmidt (same count). So ‖X_E‖_ess = |c|.
- (v) For an arc E = [a, a + m], |χ̂_E(r)| = |sin(πrm)|/(π|r|) ≤ sin(πm)/π, because |sin(rθ)| ≤ |r|·|sin θ| for r ∈ Z
  (by induction, |sin((n+1)θ)| ≤ |sin nθ| + |sin θ|); alternatively use Lemma 2.3(a). So s(E) = |c| = sin(πm)/π. ∎

**Claim D2 (every E, not only arcs).** Let 0 < μ(E) < 1. Then s(E) > 0, and it is attained at some r0 ≠ 0
(Riemann–Lebesgue). Run the same argument with Λ2 = (Λ1 + r0) ∖ Λ1; at most one point is removed, since 4^j + r0 = 4^k has
at most one solution. The entries of K are χ̂_E(4^j − 4^k + ε r0). Each integer r has at most 3 representations (one per ε,
by the Sidon property), and each occurs at most twice in the matrix, so ‖K‖²_HS ≤ 6 Σ |χ̂_E(r)|² < ∞. This gives
σ_ess(T_E) = {μ − s(E), μ + s(E)}. So for every E, [μ − s, μ + s] is the convex hull of σ_ess(T_E) for some union of two
Sidon sets (R = 1): the bound of Theorem 1.6 is sharp for every E, not only for arcs.

**Remarks.**
- μ + s(E) ≤ μ + sin(πμ)/π ≤ 1, because μ + sin(πμ)/π is increasing on [0, 1] with value 1 at μ = 1. So the form
  [μ − s, min(1, μ + s)] of the blind reconstruction is the same interval.
- Since σ_ess ⊂ σ, an arc gives min σ(T_E) ≤ m − sin(πm)/π. Hence C(E, Λ1 ∪ Λ2) ≥ 1/β(m) ≥ 6/(π²m³)·(1 + O(m²)) for
  this union of two Sidon sets (compare Φ_R(m) ≥ 1/m from f = e_λ).
- The essential spectrum is a two-point set here. Theorem 1.6 claims only containment in the interval, and "cannot be
  shortened" is correct in the sense that both endpoints are attained.

**Numerics** (`/tmp/audit1/sharp.py`, exact Fourier coefficients of arcs, Λ1 = {4^j : 0 ≤ j < 18}, Λ2 = Λ1 + 1,
36 frequencies, m ∈ {0.05, 0.1, 0.25, 0.5, 0.75, 0.9}):
- s(E) = |χ̂_E(1)| = sin(πm)/π to 6 digits (s computed over 1 ≤ r < 4000).
- The compression to the 6 highest blocks has eigenvalues m ± sin(πm)/π to 6 digits; for example, at m = 1/4 it has
  0.024921 and 0.475079, six times each.
- The full 36 × 36 matrix has 13–18 eigenvalues within 10⁻³ of each endpoint, plus a few outliers (finite rank). For
  example, its minimum eigenvalue at m = 1/2 is 0.073276 < 0.181690 = 1/2 − 1/π.
- Two antipodal arcs [0, 0.1] ∪ [0.5, 0.6] give χ̂_E(1) = 0 < s(E) = |χ̂_E(2)| = 0.1871. So for unions of arcs,
  Λ2 = Λ1 + 1 gives σ_ess = {μ}: one arc is needed for Λ2 = Λ1 + 1, while D2 covers every E with a shift r0 adapted to E.

**Comparison with the paper (after reading §6).**
- Remark 6.2 (lines 447–449) uses the same pair (Λ1 = {4^j : j ∈ N}, Λ2 = Λ1 + 1), the same s(E) = |χ̂_E(1)| = sin(πm)/π
  and the same test vectors g^±_j = (e_{4^j} ± θe_{4^j+1})/√2 (∫_E|g^±_j|² = m ± s ✓). It concludes with a correct
  lemma: an orthonormal sequence with ⟨Tg_j, g_j⟩ ≤ c forces inf σ_ess(T) ≤ c, together with Theorem 1.6. The
  conclusion (both endpoints lie in σ_ess, and m − s = β(m)) agrees with D1.
- The paper gives no reason for |sin(πrm)|/(π|r|) ≤ sin(πm)/π (O1).
- Remark 6.3 (lines 451–453) is correct: if ε_L(E) ≤ β(m)/2, then Lemma 6.1(b) and s ≤ sin(πm)/π give
  ∫_E|g|² ≥ (β(m)/2)‖g‖² on L²_{Λ⁰}.

## 5. Required changes

### R1 — §9 numerics: Table 1 and the text after it (lines 566, 568–584, 586, 588; `code/smallest_case.py`, `code/smallest_case.txt`)

**Problem.** Two elementary, rigorous upper bounds for inf{min σ(T_E|L²_S) : μ(E) = m} follow from the paper itself:

- **(B1)** If S has two elements a < b, the infimum is ≤ β(m). Take E = {x : (b − a)x ∈ I} with |I| = m and the test
  vector (e_a − θe_b)/√2 of Remark 6.2 (Lemma 2.1(a),(c)). At m = 1/4, β = 2.492·10⁻².
- **(B2)** If S contains an l-term progression a + d{0, …, l−1}, the infimum for S is ≤ the infimum for {0, …, l−1}, by
  Lemma 2.1(a) (monotonicity in Λ) and Lemma 2.1(c) with E = {x : dx ∈ F}. The paper's own calibration values (line 586,
  `smallest_case.txt`) are:
  - l = 3: 1.47·10⁻³ (m = 1/4) and 4.98·10⁻² (m = 1/2);
  - l = 4: 7.26·10⁻⁵ (m = 1/4) and 1.13·10⁻² (m = 1/2).

Table 1 violates both bounds:

- **Sidon column.** The entries 2.6, 2.7, 2.8, 2.8·10⁻² at p = 17, 23, 29, 31 exceed (B1), and 2.5·10⁻² at p = 13 is
  essentially equal to it.
- **A_p ∪ (A_p+1) column at m = 1/4.**
  - Every A_p ∪ (A_p+1) in the table contains a three-term progression (for p = 7: 0, 16, 32), so by (B2) every entry
    must be ≤ 1.47·10⁻³. The table lists 3.0–5.7·10⁻³.
  - For p = 17, 19, 31 it contains a four-term progression: 36, 206, 376, 546 (p = 17); 81, 196, 311, 426 (p = 19);
    128, 378, 628, 878 (p = 31). So these entries must be ≤ 7.26·10⁻⁵, which is 60–80 times smaller than the listed
    4.4, 5.1, 5.7·10⁻³.
- **A_p ∪ (A_p+1) at m = 1/2.** The infimum is ≤ 1.13·10⁻² at p = 17, 19, 31, outside the stated range [0.028, 0.054].
  The values 5.39 and 5.38·10⁻² at p = 29, 31 exceed the l = 3 bound 4.98·10⁻².

**Cause.** The starting sets of the descent (line 566: an arc, a random set, and four sublevel sets of random
trigonometric polynomials) include no set adapted to a large difference d. The alternating descent then stops in a poor
local minimum. The sets realizing (B1) and (B2) are periodized arcs {x : dx mod 1 ∈ I}.

**Evidence.** Each value below is the exact smallest eigenvalue for an explicit set of measure m.

*Exact, without a grid* (`exact_union.py`; χ̂_E(r) = χ̂_I(r/d)·[d | r]; best d over all positive differences of S),
together with the grid descent of `periodized_check.py` for A_p ∪ (A_p+1), at m = 1/4:

| p | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|
| Sidon, Table 1 | 2.2e-2 | 2.2e-2 | 2.5e-2 | 2.6e-2 | 2.4e-2 | 2.7e-2 | 2.8e-2 | 2.8e-2 |
| Sidon, periodized arc (exact) | 2.05e-2 | 1.27e-2 | 1.27e-2 | 5.86e-3 | 5.86e-3 | 5.73e-3 | 5.86e-3 | 5.86e-3 |
| A_p∪(A_p+1), Table 1 | 3.7e-3 | 3.0e-3 | 3.9e-3 | 4.4e-3 | 5.1e-3 | 5.3e-3 | 5.5e-3 | 5.7e-3 |
| A_p∪(A_p+1), periodized arc, then descent | 6.8e-4 | 7.6e-4 | 4.5e-4 | 7.26e-5 | 7.26e-5 | 8.6e-4 | 4.5e-4 | 7.26e-5 |

*The paper's own grid code* (`gram`, `descend` from `smallest_case.py`, G = 2^15), applied to the paper's own sets
(dumped from the identical rerun), started from grid periodized arcs (8 best d, ≤ 30 alternations), at m = 1/4:

| p | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|
| random, Table 1 | 6.8e-3 | 7.3e-5 | 5.7e-3 | 7.3e-5 | 1.4e-2 | 5.6e-4 | 1.5e-3 | 1.4e-2 |
| same set, periodized start | 2.3e-4 | 7.3e-5 | 2.3e-4 | 7.3e-5 | 1.5e-3 | 4.0e-4 | 4.8e-5 | 7.3e-5 |
| searched, Table 1 | 2.2e-6 | 2.6e-6 | 2.5e-3 | 3.0e-7 | 1.1e-3 | 5.4e-4 | 1.5e-3 | 4.0e-3 |
| same set, periodized start | 2.2e-6 | 2.6e-6 | 1.0e-3 | 3.0e-7 | 2.3e-4 | 4.0e-4 | 7.4e-5 | 8.8e-4 |
| single, Table 1 | 7.3e-5 | 5.2e-4 | 1.5e-3 | 4.6e-4 | 1.5e-3 | 5.5e-3 | 5.0e-3 | 4.7e-3 |
| same set, periodized start | 7.3e-5 | 5.2e-4 | 1.5e-3 | 4.6e-4 | 1.5e-3 | 1.5e-3 | 1.5e-3 | 1.5e-3 |

*At m = 1/2*, taking the better of the Table 1 value and the periodized start for each p, the ranges become:

| column | stated range | corrected range |
|---|---|---|
| Sidon | [0.125, 0.141] | unchanged |
| A_p ∪ (A_p+1) | [0.028, 0.054] | [0.011, 0.048] |
| random | [0.041, 0.067] | [0.011, 0.048] |
| searched | [0.014, 0.044] | [0.011, 0.044] |
| single | [0.016, 0.068] | [0.016, 0.050] |

The value 1.13·10⁻² is the four-term-progression value at m = 1/2.

**Consequences for the text.**
- "The values for A_p ∪ (A_p+1) increase slowly with p" (line 588) is false for the infimum; it is an artifact of the
  search.
- "this is a check of the method" (line 586) overstates. For l = 2 the arc start is itself an exact minimizer, so the
  agreement checks the eigenvalue computation, not the search.
- Some per-p comparisons in line 588 change. At p = 19 and 31 (m = 1/4), and at p = 17, 19, 31 (m = 1/2), the
  configuration A_p ∪ (A_p+1), which Theorem 1.2 covers, is now smaller than the searched one.
- Many of the smallest values are attained, to three digits, by preimages {x : dx ∈ I} of a single arc. Theorem 1.5
  (k = 1) bounds such sets uniformly, so these values carry no evidence towards a counterexample. This supports line 590.

**Required action.**
- (a) In `code/smallest_case.py`, function `adversarial` (lines 74–93), add as starting sets the grid versions of the
  periodized arcs E_d = {x : dx mod 1 ∈ [0, m)}, with exactly mG cells. For example, take the mG cells j with the
  smallest value of (d(j + ½)/G) mod 1. Use every positive difference d of S, or at least the ~10 values of d with the
  smallest initial eigenvalue. Keep the existing starts as well, so that values can only decrease. Use the same starts
  in the calibration. Rerun and replace `code/smallest_case.txt`.
- (b) Line 566: add the periodized arcs to the list of starting sets.
- (c) Lines 568–584: replace all entries of Table 1 by the new output. The searched configurations, and hence the
  columns R(A_p ∪ B), #i(A_p), K_φ and R(S), may change. Check that no entry exceeds (B1), and that no entry exceeds the
  l-progression value whenever the set contains an l-term progression.
- (d) Line 586:
  - Replace "this is a check of the method" by "this checks the computation of the eigenvalues (for l = 2 an arc is an
    exact minimizer)".
  - Add the bounds (B1) and (B2), with their one-line proofs (the test vector of Remark 6.2; Lemma 2.1(a),(c)).
  - Add that every A_p ∪ (A_p+1) in the table contains a three-term progression, and that for p = 17, 19, 31 it contains
    a four-term progression.
  - Update the sentence on the value 7.3·10⁻⁵, which will now occur more often.
- (e) Line 588:
  - Delete "The values for A_p∪(A_p+1) increase slowly with p."
  - Restate "The searched displacements give the smallest values, …" and "… except for p = 7 their values are larger
    than those of the progressions with the same value of R" according to the new data.
  - Replace the m = 1/2 ranges by those of the new output. The present evidence gives the corrected ranges in the
    m = 1/2 table above.
- (f) Line 590 (recommended): add one sentence saying that the smallest values found are attained by (or near)
  preimages {x : dx ∈ I} of single arcs, to which Theorem 1.5 with k = 1 applies uniformly.
- (g) The numerics description in `STATUS.md` (lines 47–49) should mention the new starting sets. That file belongs to
  the reviser, not to this audit.

**Alternative without a rerun (less preferable).** Keep the table, but mark the entries that violate (B1) or (B2), add
the improved values listed above, and delete the trend sentence and the phrase "check of the method".

### R2 — line 594: "The constants obtained in our proofs are explicit"

This conflicts with line 371 ("We do not know how B_ρ depends on ρ"). The bound G_{R,K} of Theorem 1.3 involves the
constants B(1, ρ) of N93 Theorem 3.6, which are not explicit. All bounds also contain the absolute constants A″ and A‴ of
N93, which are not given. Theorem 1.1 has no constant at all.

Replace the sentence by, for example: "The bounds in Theorems 1.2 and 1.5 and Corollary 1.4 are explicit up to the
absolute constants of [Na1], and the bound in Theorem 1.3 also involves the constants of [Na1, Theorem 3.6]; all of them
are far from those in (1.3), and we have not tried to optimize them."

## 6. Optional suggestions

- **O1.** Line 448: justify |sin(πrm)|/(π|r|) ≤ sin(πm)/π, for instance with "by Lemma 2.3(a)" or
  "since |sin rθ| ≤ |r||sin θ|".
- **O2.** Lines 448–449: one could add two facts. Here σ_ess(T_E) = {m − s(E), m + s(E)} exactly (block-diagonal part
  plus a Hilbert–Schmidt part, then Weyl's theorem). For every E, not only arcs, the interval is sharp with
  Λ₂ = (Λ₁ + r₀)∖Λ₁ and |χ̂_E(r₀)| = s(E) (Claim D2 in Section 4).
- **O3.** Line 128: "cannot be shortened" could read "neither endpoint can be removed".
- **O4.** Line 248: no change needed. The hypothesis ν > 0 in Theorem 3.2 is implicit in N93, where the bound divides
  by ν.
- **O5.** Line 602 [BD]: add the volume ("Collect. Math. **57** (2006), Vol. Extra, 1–36"). Line 611 [Ko]: one could add
  DOI 10.7907/0p2k-ah86.
- **O6.** Line 586: the progression values for l ≥ 3 are also values found by the search, that is, upper bounds; say so.

## Re-review (round 1)

**Version checked.**

| file | md5 | size |
|---|---|---|
| `main.tex` | 5e65a45150ef6251c5442830b5aab737 | 630 lines |
| `main.pdf` | db06364575676a77654b59f9cbed1f46 | 16 pp. |
| `code/smallest_case.py` | dbb99684e2915a30502d2a61fbcc194c | 394 lines |
| `code/smallest_case.txt` | d9a31e68e8fc7f915443b26b493dc154 | 188 lines |
| `code/checks.py`, `code/checks.txt` (unchanged) | 8b430c47449dc4638d9866e0749b576f, 06ba677cb04489fd6bf7a86cc0f9fe42 | |
| `REVISIONS.md`, `AUDIT_paper_2.md` (read) | 4fa2b28eac8e7a23e1597fae3d3f14fb, f215bbc3bf2f79c9ecd6011935423d51 | |

- I compared the revision with the audited version by a word-level diff of every line. The audited version is `main.tex`
  md5 d7cbbd2c0620040a1cebfb286aaf6c9e with the old script b0bb17f3…, both taken from commit 1b329d7 with read-only git.
- The changed lines are 49, 65, 128, 142, 147, 367, 371, 381, 385, 405, 448, 566, 575–582, 586, 588, 590, 594, 611 and
  614. The file still has 630 lines, and every change replaces text within an existing line.
- Every change is listed in `REVISIONS.md`, and nothing else changed.

**Verdict: PASS.** No required change remains.

### Item 1 — my R1 (§9) and my R2

**Rerun.**
- `code/smallest_case.py` was rerun in /tmp (numpy 2.5.5, one thread). Its output is byte-identical to `smallest_case.txt`.
  The wall time was 4 min 41 s, because a second job was running on the machine; the user CPU time was 72 s.
- The rows of Table 1 (lines 575–582) are character for character the "Table 1" rows printed by the script.
- The columns R(A_p∪B), #i(A_p), K_φ and R(S) are unchanged from the audited version. In the value columns every entry
  decreased or stayed the same, and the new values agree with my round-1 evidence tables or are slightly smaller.

**Code review.**
- `gram` is exact for E = {x : dx ∈ F}, with χ̂_E(r) = χ̂_F(r/d) when d | r and 0 otherwise.
- `periodized_mask` is the grid version I proposed.
- `descend` with d > 1 takes the heaviest residue class mod d and the function g with f(x) = e_ρ(x)g(dx). This is
  correct, since the matrix is block-diagonal over the classes.
- `descend` returns the eigenvalue of the set for which it was computed. `refine` uses no random numbers.
- `report` takes min(value found, v_l) for the longest progression and asserts that the result is ≤ β(m).
- Line 566 describes the code correctly:
  - the six old starts and the ten best periodized arcs, each used exactly and as a grid set with d = 1;
  - at most forty alternations from each start;
  - local searches with the six old starts at the beginning and at the end, and proposals evaluated by at most ten
    alternations from the best set so far;
  - a final evaluation from the periodized arcs.

**Independent check.** I used a script in /tmp, not saved in the repository. It reconstructs all 80 sets (8 primes, 5
columns, m = 1/4 and 1/2) from the printed configurations. It recomputes values with closed-form arc coefficients, with
no FFT and no grid.
- **Progression values.** Every printed v_l (l = 2, …, 8, at both values of m) is the exact value of an arc for
  {0, …, l−1}, to the printed digits. Hence the bounds (B1) and (B2) used at line 586 are rigorous, independently of the
  search.

  | l | v_l at m = 1/4 | v_l at m = 1/2 |
  |---|---|---|
  | 3 | 1.471151·10⁻³ | 4.984184·10⁻² |
  | 4 | 7.262746·10⁻⁵ | 1.133583·10⁻² |
  | 5 | 3.347778·10⁻⁶ | 2.331431·10⁻³ |

- **Longest progressions.** A brute-force routine gives the printed length for all 80 sets, and every printed
  progression lies in its set.
- **Bounds.** Every one of the 80 reported values is ≤ β(m) and ≤ v_l for the longest progression in the set.
  - At m = 1/4 the largest entry is 2.0·10⁻², below β(1/4) = 2.492·10⁻².
  - Every A_p∪(A_p+1) and every random set contains a three-term progression, and their entries are ≤ v₃.
  - These sets contain a four-term progression: A_p∪(A_p+1) for p = 17, 19, 31; random for p = 11, 17, 29, 31; searched
    for p = 7, 11, 17, 29; single for p = 7. All their entries are ≤ v₄ = 7.2627·10⁻⁵. In particular
    A₁₇∪(A₁₇+1) = 7.2627·10⁻⁵, against 4.4·10⁻³ in the audited version.
  - At m = 1/2 the same holds with β(1/2) = 0.1817, v₃ = 4.984·10⁻² and v₄ = 1.134·10⁻².
- **Substitutions by v_l.** All 13 print the factor 1.000000000. So the value found exceeds v_l by less than 5·10⁻¹⁰
  relative, as line 586 says.
- **Periodized arcs.** Every best periodized-arc value printed agrees with my exact value. The maximal relative
  deviation is 3.3·10⁻⁵, which is rounding, and the printed d is optimal among all positive differences. Every set found
  that is a single arc reproduces its value.
- **Quoted progressions.** The progressions at line 586 lie in A_p∪(A_p+1): 0, 16, 32 for p = 7; 36, 206, 376, 546 for
  p = 17; 81, 196, 311, 426 for p = 19; 128, 378, 628, 878 for p = 31.

**Text of §9.**
- **Line 586.**
  - (B1) and (B2) are proved by Lemma 2.1(a),(c) and the 2×2 computation of Remark 6.2.
  - The list v₂, …, v₈ = 2.5, 1.5, 7.3, 3.3, 1.5, 6.5, 2.8 equals the "rounded" line of the output.
  - My O6 is applied: the values for l ≥ 3 are described as values found by the search, that is, upper bounds.
  - "Agrees to five digits with β(1/4)" is right (2.4921·10⁻² against 2.492092·10⁻²), and so is "this checks the
    computation of the eigenvalues".
  - The value 7.3·10⁻⁵ occurs in exactly eight entries: p = 7 single, p = 11 random, p = 17 A∪ and random, p = 19 A∪,
    p = 29 searched, p = 31 A∪ and random. All eight are 7.2627·10⁻⁵ = v₄, and every one of these sets has longest
    progression 4.
- **Line 588.**
  - Row minima: the searched displacements give the minimum for p = 7, 11, 17 (2.2223·10⁻⁶, 2.5912·10⁻⁶, 2.9646·10⁻⁷).
    These are the three smallest values in the table; the next is 4.79·10⁻⁵.
  - For the other primes the row minimum is the random set at p = 13 and 29, and A_p∪(A_p+1) at p = 19. At p = 23 the
    random and searched sets both give 4.0228·10⁻⁴, and at p = 31 A_p∪(A_p+1) and the random set tie.
  - The three smallest cases use d = 10, 30, 40 with F a single arc. The bottom eigenvector puts 99% of its mass on 4, 5
    and 4 frequencies, and the values on these frequencies are 7.2627·10⁻⁵, 1.5942·10⁻⁵ and 7.2627·10⁻⁵.
  - The searched configurations have R ≤ 7. Compared with v_{R+1}, the searched value is smaller only at p = 7
    (2.22·10⁻⁶ < v₅ = 3.35·10⁻⁶), as stated.
  - The m = 1/2 ranges come from the extremes 0.12483–0.14066, 0.011336–0.048200, 0.011336–0.047519, 0.011336–0.043998 and
    0.015707–0.049842, rounded outward. The m = 1/2 progression values are correct.
- **Line 590.** I recounted from the output.
  - 32 of the 40 entries at m = 1/4 are attained, to five digits, by a single periodized arc. In 31 of them the set found
    is {x : dx ∈ I} with one arc. For the single set at p = 7, the value 7.2627·10⁻⁵ equals the exact periodized arc with
    d = 32. No entry relies on v_l alone.
  - Six more have F with two or three arcs: A∪ at p = 13 (d = 55, 2 arcs), searched at p = 13 (d = 5, 3 arcs), single at
    p = 17 (d = 204, 2 arcs), random and searched at p = 23 (d = 51, 2 arcs), and A∪ at p = 29 (d = 135, 2 arcs).
  - The exceptions are A₇∪(A₇+1) (d = 1, 21 arcs) and the single set at p = 11 (d = 1, 488 arcs).
  - Theorem 1.5 applies as stated: E = {x : Dx ∈ F} with F ∈ 𝒜_k. Closures of unions of cells differ only by null sets.
- **Deleted and reworded sentences.** None remains: "increase slowly", "check of the method", "three times … to three
  digits", "the smallest values, down to …", and the old ranges and table values.
- **No conclusion depends on the old values.** Line 152 and §10 quote no numbers, lines 588–590 rest on the new data, and
  `STATUS.md` was updated consistently (my R1(g)).

**R2 (line 594).** The sentence was replaced verbatim by the one I proposed. It is accurate: Theorems 1.2 and 1.5 and
Corollary 1.4 are explicit up to the constants A″ and A‴ of [Na1], and Theorem 1.3 also involves B_ρ (cf. line 371).

### Item 2 — audit 2's items as applied

- **R1 (line 586).** The value is now 3.3·10⁻⁶; the output gives 3.3478e-06, and values are now rounded once, from the
  doubles.
- **O1.** The ranges are rounded outward; see Item 1.
- **O2 (lines 381, 385, 405).** λ − λ′ is now used throughout, consistent with (1.5) at line 59 and with line 102.
  - I re-derived the proof of Corollary 5.3. Here H(λ′) = {r ∈ H : λ′ + r ∈ Λ₁} and φ(λ′) = λ′ + min H(λ′).
  - For r ∉ H there are at most ρ₁₂(r) ≤ K unanchored pairs.
  - For r ∈ H we have r ∈ H(λ′), so r₀ = min H(λ′) ∈ H∖{r}, and (λ′+r₀, λ′+r) ∈ Λ₁² has difference r₀ − r ≠ 0. This
    gives at most R(T−1) pairs, so K_φ ≤ K + RT.
  - Exchanging Λ₁ and Λ₂ indeed replaces ρ₁₂(r) by ρ₁₂(−r).
  - Remark 5.5: if r < 0, then λ′ = λ + |r| ∈ (|r|, Y + |r|]; if r > 0, then λ = λ′ + r ∈ (r, Y]. The bound on K_φ is
    unchanged.
  - ρ₁₂ occurs nowhere else. Line 104 (φ(λ′) = λ′ − r for Λ₂ ⊂ Λ₁ + r) is unaffected and correct.
- **O3 (line 367, Remark 5.2(1)).**
  - For J ≤ 2, write Λ = (Λ ∩ (Γ+s₁)) ∪ (Λ∖(Γ+s₁)). Both parts are subsets of translates of Γ ∈ 𝒵_R, so Λ ∈ 𝒰_R; the
    definition of 𝒰_R at line 76 does not require disjointness.
  - Γ ∪ (Γ+1) with Γ = {4^j} has N(1) = ∞.
  - For J ≥ 3, suppose Λ = Γ ∪ (Γ+1) ∪ (Γ+2) = Λ₁ ∪ Λ₂. For each j, two of 4^j, 4^j+1, 4^j+2 lie in one Λ_i, with
    difference 1 or 2. The triples are disjoint for distinct j, so by pigeonhole over j some N_{Λ_i}(1) or N_{Λ_i}(2) is
    infinite.
  - The old sentence was inaccurate for J ≤ 2. The new one is correct and proved in place.
- **O4 (lines 49, 65).** Draft lines 4280–4281 read "It is worth recalling, however, that Zygmund himself proved his
  theorem for Fourier series with the Hadamard gaps". The new line 65 is consistent with line 149 (finite unions,
  "see Zygmund [Zy], …") and with draft line 3697. zbMATH has no review text for [Zy].
- **O5 (line 371).** μ(E′)^{−(2+ε)} ≤ μ(E′)^{−3} for μ(E′) ≤ 1 and ε ≤ 1. Draft lines 3754–3756 indeed say "for an
  arbitrarily small ε > 0".
- **O6 (line 147).** Draft lines 4333–4338 are the Chapter 2 bound ∫_E|f_j|² ≤ (1 − e^{−Aμ(E)μ(Σ_j)})‖f_j‖². Its proof is
  §2.2 of the draft ("Strong annihilation of sets of finite measure", lines 1857–2137), which uses "a special case of the
  Turan lemma (Theorem 1.4)" at line 2037.
- **O7 (line 142).** "Shrinking the arcs", rather than one arc, is the correct version. Then C(E,Λ) ≤ C(E′,Λ) ≤
  F^arc_{R,k}(m) by Lemma 2.1(a) and Theorem 1.5 with D = 1.
- **O8.** Not applied. It was optional and would add claims, so this is fine.
- **O9 (lines 611, 614).** [Ko] now reads "O. E. Kovrijkine", and the DOI 10.7907/0p2k-ah86 resolves to the thesis
  record. [Mi] now has "no. 4", which agrees with my Task 4 check.
- **O10 (abstract).** "With nonzero index" is correct and agrees with the definition at line 122.

### Item 3 — my optional suggestions; new errors; new claims

- **My optional suggestions.**
  - O1 is applied (line 448, "by Lemma 2.3(a)").
  - O3 is applied (line 128, "neither endpoint of the interval can be removed"). This is correct: Remark 6.2 puts both
    endpoints in σ_ess.
  - O6 is applied (line 586), and the [Ko] DOI from O5 is added.
  - The [BD] volume from O5 was rightly not added. zbMATH 1107.30021 gives "Collect. Math. 2006, Spec. Iss., 1–36" with no
    volume number, and the entry matches this. My round-1 "vol. 57" should not be used.
  - O2 was not applied, because it would add claims; this is fine. O4 needed no change.
- **New errors.** I found none in any changed line.
- **New mathematical content.** It consists only of elementary statements proved in place:
  - (B1) and (B2) at line 586;
  - the J ≤ 2 and J ≥ 3 statements of Remark 5.2(1);
  - the parentheticals at lines 142 and 371;
  - the application of Theorem 1.5 at line 590.

  No new theorem, unproved claim or novelty claim was added.

### Item 4 — build, metadata, writing rule

- **Build.** I ran pdflatex three times in /tmp, each with exit code 0. The log has no warning, no undefined reference
  and no over- or underfull box; the only matches are informational lines of the `rerunfilecheck` package. The PDF has
  16 pages.
- **Committed PDF.** After normalizing /CreationDate, /ModDate and /ID, the rebuilt PDF is byte-identical to `main.pdf`
  (511433 bytes), and the `pdftotext` outputs are identical. The committed PDF is current.
- **Metadata.** `pdfinfo` gives Title "On Nazarov's question about unions of two Zygmund spectra", Author "Curated by
  Paata Ivanisvili", and empty Creator and Producer.
- **Writing rule.**
  - Line 597, the last line before the bibliography, is unchanged and is exactly the prescribed acknowledgment sentence.
  - A case-insensitive search of `main.tex` and `code/` for company, lab, product and agent terms and for e-mail domains
    finds no other occurrence.
  - The only new URL is a DOI link, and no publisher is named.
- **Other code.** `code/checks.py` is unchanged; its rerun is byte-identical to `checks.txt`.

### Remaining required changes

None.

### Optional (no action needed)

- **O-RR1.** The calibration of v_l uses ten starting sets plus the periodized arcs and at most sixty alternations
  (`smallest_case.py` line 306, output line 3). Line 566 gives forty alternations for the sets of Table 1, and the paper
  does not describe the calibration settings. This is harmless, since each v_l equals the exact value of an arc to the
  printed digits. One could add "(ten starting sets, at most sixty alternations)" at line 586.
