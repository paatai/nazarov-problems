Curated by Paata Ivanisvili

# Paper audit 1 of version 2 — `paper/mps-critical-length` (problem N138)

Tuesday 22 December 2026, times in Pacific time. Start 13:37, final draft read from 13:54, final version of this report 14:01.

**Audited file:** `/tmp/coord/drafts_N138/main.tex`, md5 **5d9846e5246107d76584e208464498fb** (22 pages; READY.txt of 13:53). Read before: draft 1 (md5 c91aa84d44210a609169afbc48392e84) for the first theorem. Also read: the seven changed passages of `mps-inequality_v5/main.tex`, md5 83ac6764f12f88e8e2d1ee71665c07bd.
Version 1 (md5 ce163593cbfa70fa2cc21dce4a97a8a0) passed two paper audits. I listed all line ranges in which the draft differs from it and read each of them completely; the unchanged parts were read once, without a new check of their proofs. The file of the second reader was not opened.
*My position:* I made the blind reconstructions of both new theorems (`targets/mps-alternating-cosets/blind_reconstruction_A.md`, `blind_reconstruction_A2.md`). I am not the writer of the draft.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 7** (and one MINOR for the companion paper). No statement and no constant changes.

    10|| Statement | Correct as printed, proof complete and correct? |
|---|---|
| Lemma 9.1 (common end of both proofs, constant 2^{k₀+10}B²) | yes |
| Theorem 1.9 from Proposition 9.2; Corollary 1.10 | yes |
| Lemma 9.3 (entire functions with prescribed zeros), Cases 1 and 2 | yes (one explanation added, m4) |
| Section 9.1, choice of the junctions, (9.6)–(9.8) — **(N1)** | yes |
| (9.9), (9.10), Lemma 9.4 — **(N1)** | yes |
| Proposition 9.5, with the L² bound by Parseval's identity — **(N2)** | yes (one explanation added, m5) |
| Proposition 9.2 | yes |
| Theorem 1.11 from Proposition 9.7, with c₃(1−2η)²/(1+Q); Corollary 1.12 | yes |
    20|| Lemma 9.8 (Kadec), with proof | yes |
| Proposition 9.7: completion, multiplier V and (9.18), functions T_k — **(N3)** | yes |
| Remark 9.6; the paragraph after the proof of Proposition 9.7 | yes (one sign, m6) |
| Section 1.6, last paragraph (what a small quotient implies) | yes |
| Question 10.2 and the three paragraphs after it | yes |
| Seven passages in version 5 of `paper/mps-inequality` | yes |

The three steps (N1)–(N3) that only the writer had checked are correct. This is also a second check of the multiplier V_k on the sheet N138 (Theorem F, Step 2, bound (11)): **correct**, including the form with the factor 1+1/dist(y,ℤ) used there.

## 2. What I derived again

    30|**Lemma 9.1.** Λ∖Λ′ ⊂ [1,2^{k₀}) has at most 2^{k₀}−1 elements. Terms k ≥ m−1: at most 16Bε2^{−m}; terms k ≤ m−2: 4ε2^{−k/2}·B2^{3k/2}λ^{−2} ≤ 4Bε2^k4^{−m}, sum ≤ 2Bε2^{−m}; together 18Bε2^{−m} ≤ 36Bε/λ. With ε = 1/(72B): |F| ≤ 144B², and 288(1+2^{k₀+1})+2^{k₀+1} ≤ 866·2^{k₀} ≤ 2^{k₀+10}. Lemma 2.1 applies, because |T_k| is Lipschitz on the circle and only finitely many T_k are not 0. Correct.

**Theorem 1.9, Corollary 1.10.** p_{i+1}−p_i ≥ r_{i+1}−r_i ≥ κr_i ≥ κp_i/(Q+1). In the corollary r_i = 2^i−i and λ_j−λ_1 < j+i−1 ≤ 2j. Correct.

**Lemma 9.3.** The product over q_i ≤ ζ < q_{i+1} is Γ(z−q_i+1)/Γ(z−q_{i+1}+g_{i+1}); this gives the product formula before (9.5), and the sines cancel except for one. The two asymptotic estimates hold on the closed ranges, since x+g ≥ ¼ and x+σ ≥ ½ there. *Case 1:* for y > ζ₀, y−ζ₀ ≤ g−1 ≤ ½ and the next zero has distance ≥ 1. *Case 2:* the critical product is x|g−x|h(1+x)h(1+g−x) with arguments in (1,2) and (¼,5/2); for y < ζ₀ we have ζ₀−1 ∈ Z and 1−(x−g) > ¼. The bound in the plane uses Stirling's formula in a closed half-plane only. Correct.

**(N1) Junctions, Lemma 9.4.** (i) ϱp_i·ϱ² ≤ p_{i+1}/ϱ, so [2^k,ϱ²2^k) contains at most one of the numbers p_i/ϱ, ϱp_i, and one of its halves is free. (ii) All g = 1−σ lie in (¼,11/8]. (iii) (9.3) fixes each t_j′ modulo 1; after the shifts the distances are > 1, so the integers q_{i+1}−g_{i+1}−q_i are > −⅜, hence ≥ 0. (iv) Λ′ ⊂ Z_k also for Γ₁, for s = 1 and above p_s. (v) For |y| ≤ ½p_i the numbers 1+|y−q| are ≥ p_i/3, and log Π_i(y) = O((1+|y|)/p_i), since log(p_i/ϱ)+log(ϱp_i) = 2log p_i; for |y| ≥ 2p_i the exponents add up to 0. The sums over i are bounded by (9.8), uniformly in s. The eight added junctions have total exponent −2. (vi) "Every junction with |y−q| < ¼c₀|y| is among them": checked for the three kinds of junctions; two such q would contradict (9.7). Correct.

**(N2) Proposition 9.5.** (9.11)–(9.13) and the tail 16^ky^{−5} ≤ 8^ky^{−4}: correct. The zeros Z′ of the run form an interval of x+ℤ on which E_P is b_y or 0. If y ∈ H∖Z′ lies below Z′, then i ≥ 2 and y ≤ p_i−1; if it lies above, then y ≥ p_{i+1}−g_{i+1}+1 ≥ p_{i+1}−¼. The constant 2/7 is right (m5). The two sums in the proof of (9.14) are ≤ C (exponent < 1) and ≤ C(2^k/v)^{1/4} (exponent ≥ −¼), and Σ_y(2^k/v)^{1/2} ≤ C2^k. So absolute values suffice. The remark that the argument needs only −½ < α < 1 is right.
    40|
**Theorem 1.11, Corollary 1.12.** After the translation λ₁ = 1 and λ_j ≤ (Q+1)j; so c = (1−2η)²/(C(1+Q)). For θ ∈ ℤ the arc has length 0. Correct.

**Lemma 9.8.** I computed the Fourier coefficients of cos 2πδt and sin 2πδt again; they agree with (9.15), and both series converge uniformly on I, also at ±½. At t = ½ the terms have the signs stated, so the moduli add up to 1−cos πδ+sin π|δ|. (δcos πδ)′ > 0 on [0,¼], because πδ tan πδ ≤ π/4. For each k the function Σ_nc_nm_k(δ_n)e(nt) has norm ≤ m_k(L)|c|. The functional has norm ≤ A|b|, and Riesz' theorem gives S. Completeness is not needed. Correct.

**(N3) Proposition 9.7.** f₁ = 0, since f₁ ∈ [x₀,x₀+η] ∋ 0 is an integer and η < 1. The ζ_n are different, also at the integers that are not among the n_j. cos(πη/2)−sin(πη/2) = √2 sin(¼π(1−2η)) ≥ 1−2η by concavity. V: poles in (−3M,−M) and (−6M,−4M). First part of (9.18): the denominators lie in (y+M,y+3M) and (y+4M,y+6M). Second part: ξ+m = ±r; |w_{−ξ+r}−w_{−ξ−r}|/r ≤ 2/M; for r ≥ 3M both weights are 0, and there are 3M smaller values of r: sum ≤ 6. For |y| ≥ 10M both sums are ≤ 4M/|y|. V ≥ (M/8M)² = 1/64 on J_k and |b/V| ≤ 64·2^{−k}M^{1/2}. E = VŜ is entire, since the poles are simple and Ŝ(n) = 0 for n ≤ 0; type ≤ π; yE(y) is integrable, so T_k ∈ C¹(ℝ). On I, T_k(t) = Σ_{y∈½+ℤ}T̂_k(y)e(−yt) with absolute convergence; this gives the bound for |T_k|, and Σ_{½+ℤ}|V|² ≤ CM. Third bound: M²y^{−2}·64A2^{−k/2}. Then k₀ = 0, Λ′ = Λ, B = CA. Correct.

**Section 10.** For the sets of Question 10.2 with θ in place of ½: λ_j−λ_1 = j+i−1+θ_i < 2j, where i is the number of the run; so Q = 2 is right, and the gaps 2±θ are > 1. For n = 2 the L² bound fails for L → ∞ by the Hilbert matrix. The sentence on the gaps 5/3 claims only that the case is undecided.

    50|**Companion paper, version 5.** All seven passages agree with the theorems. In Question 9.4(b), λ_j−λ_1 ≤ G(j−1), so Q = G is right. The numbers of [Iv2] that are cited (Theorems 1.5, 1.7, 1.9, 1.11, Corollaries 1.2, 1.6, 1.10, 1.12, Question 10.2, Sections 6 and 10) are those of the compiled draft.

**Nothing unproved has slipped in.** The stronger statement in Section 7 of `audit_hostile_A2.md` (one author, no audit) is not used or mentioned. The density condition is kept in every sentence on Question 9.4(a).

## 3. Literature

Checked: [LS] Rev. Mat. Iberoamericana 13 (1997), no. 2, 361–376 (MR1617649; abstract and introduction of the arXiv version math/9511212 read); [Kad] Dokl. Akad. Nauk SSSR 155 (1964), 1253–1254, English Soviet Math. Dokl. 5 (1964), 559–561 (Math-Net.Ru and the author's list of publications); [Yo] Chapter 1, Theorem 14: two papers that quote the book give this place (arXiv:2404.05469: p. 42 of the edition of 1980; arXiv:2401.08042: p. 36 of the edition of 2001). The book itself was not opened. A search on 22 December 2026 (14 arXiv queries and one web search, see `blind_reconstruction_A.md`, Section 8) gave no earlier result like Theorems 1.9 and 1.11.

    60|## 4. Issues (all MINOR; replacements in `code_audit_v2_1/fixes.diff`)

- **m1. Abstract.** "lie in an arc shorter than ½": the constant depends on the length of the arc and tends to 0 in the proof if it tends to ½, but the sentence continues "with a uniform constant". Now "in a fixed arc shorter than ½", as in the sentence on the arguments of the coefficients. The abstract then has 1917 characters (limit 1920).
- **m2. Section 1.5, last paragraph.** "if the starting *points* of the runs grow geometrically": Theorem 1.9 needs λ_j−λ_1 ≤ Qj and starting *ranks* that grow geometrically; for points alone Proposition 9.2 gives only the smaller weights 1/(1+λ_j−λ_1). "In many more cases" is replaced by the exact statement of Corollary 1.12.
- **m3. Section 1.7, idea of Theorem 1.9.** The list of what the construction needs omits the third property in (9.1), the decay of T̂ above the block; so the reader does not see why the eight junctions are added.
- **m4. Lemma 9.3, Case 2.** That ζ₀−1 belongs to Z needs a reason if m ≥ 1.
- **m5. Proposition 9.5.** "Except for a distance of at most ¼ …" is hard to follow; the two cases are written out, and the constant 2/7 becomes visible.
- **m6. Remark 9.6.** λ belongs to the i-th block and μ to the next one, so μ−λ = x+y+g, not λ−μ.
- **m7. Proposition 9.7.** "In particular, … in particular …" in one sentence (style).
    70|- **Companion paper, version 5** (`fixes_inequality_v5.diff`): the bibliography entry [Iv2] should say "version 2", because Theorems 1.9 and 1.11, Corollaries 1.10 and 1.12 and Question 10.2 do not have these numbers or this content in version 1.

*How to apply.* `patch -p1 < fixes.diff` in a folder with `main.tex` gives md5 **c2e104e9c3903e7a25142c22daa03ec0**: 22 pages, three runs without warnings, no overfull or underfull boxes, all labels and citations defined. The same file results from the scripts, if m1–m3 are made in `apply_v2.py` and m4–m7 in `section_chains.tex` (tested). For the companion: md5 18c4dc4e828da8b2c099e8c335f56f46, 25 pages, no warnings.

*Remarks, no change necessary.* (a) In Section 9.1 the letters c₀ and c₁ denote numbers that depend on κ; in Theorem 1.1 and Corollary 1.2 they are absolute constants. Both are introduced where they are used. (b) REVISIONS.md of the draft says "not yet read by a second reader"; this line has to be adapted when the files are placed. (c) The house style is kept: author line, pdfauthor, the exact Acknowledgments sentence; no names of tools elsewhere.

## 5. Numerical tests (`code_audit_v2_1/`, evidence only; written without the writer's scripts)

    80|- `check_section9.py`: Φ is computed from its definition, not from (9.5). Lemma 9.3: 400 random sets of up to 8 junctions, many at the smallest distance 1: |log(quotient)| ≤ 1.86·max(1, supremum of the sum). Lemma 9.4 and (9.14) for κ = 1, 3 to 9 runs, k = 7,…,10, jumps ½, 0.26, ¼, ¾, alternating .26/.74, random. The logarithm of the quotient in Lemma 9.4 levels off with the number of runs (jump ½, k = 8: largest value 9.05, 9.93, 10.17, 10.19 for 3, 5, 7, 9 runs). The sums of absolute values in (N2) stay bounded in k and s; that is a stronger test than one of the norm of T_k for chosen data.
- `check_multiplier.py`: (9.18) for k = 0,…,12: |V(y)|(1+|y|/M)² ≤ 24.2 on ½+ℤ and does not grow; the single sums with |ξ| < 2M are ≤ 2.0 (bound 6); the form on the sheet has the constant 12.3. T_k for |δ_n| ≤ 0.1, 0.2, 0.24 (random, a step, runs), k = 0,…,8: 2^{k/2}‖T_k‖₂ ≤ 7.0, Σ_{½+ℤ}|T̂_k| ≤ 18.7, no growth in k.
