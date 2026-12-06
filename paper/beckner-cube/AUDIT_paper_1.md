# Paper audit 1: `paper/beckner-cube/`

"Improved Beckner inequalities on the Hamming cube for all exponents between 1 and 2"

- Auditor: Paper Auditor 1. This audit is independent; no other paper audit was read.
- Material audited: `main.tex` (598 lines), `main.pdf` (12 pages), and the scripts and outputs in `code/`.
- Read for provenance only: `targets/ROLES.md`, `targets/beckner-cube/AUDIT.md`, `targets/beckner-cube/NOTE.md`, `paper/beckner-cube/STATUS.md`.
- Scratch work was done in `/tmp/audit1/`, outside the repository (details in Section 8).

## Summary

The paper answers the question of Ivanisvili, Nazarov and Volberg [INV17, Section 4]. For every p in (1,2), the Gaussian improvement M_p of Beckner's inequality from [IV17] also holds on the Hamming cube (Theorem 1.1).

The two-point inequality is obtained from a stochastic criterion (Theorem 1.3). This criterion extends the Davis / Barthe–Maurey lemma from b = 0 to general b by adding a correlated drift (b/a)B_t to the second coordinate; the Itô correction of that drift is controlled by M_y ≤ 0. For M_p, the hypotheses of the criterion are verified through the dual function U_k, where A_{M_p} becomes an explicit rank-one matrix, and through a Turán inequality for Hermite functions.

**Mathematics.** I re-derived every proof line by line and recomputed every formula, by hand and with my own symbolic and 30-digit numerical scripts. I found no mathematical error. The following are correct as stated:

- the main results, Theorem 1.1 and Theorem 1.3;
- every statement outside the verified list: Corollary 1.2(b), Remark 5.3, Corollary 1.4, Proposition 6.2, and Remarks 6.3 and 6.4.

**Quotation, compile, metadata.** The quotation of the question is verbatim and correctly located. PDF metadata and the writing rule are satisfied. The compile is clean except for one rerun warning after two pdflatex passes.

**Required changes.** These concern the literature, the wording and the build, not the mathematics:

1. A published paper is missing: Nayar–Rutkowski (2023), *A short direct proof of the Ivanisvili–Volberg inequality*, which gives a short direct proof of the p = 3/2 cube inequality (Corollary 1.4). The paper presents Theorem 1.3 as giving "a direct proof" of Corollary 1.4 and lists the previous proofs without this one.
2. Remark 5.3 derives an edge-isoperimetric inequality that is weaker than sharp inequalities now in the literature (Beltran–Ivanisvili–Madrid; Durcik–Ivanisvili–Roos; Durcik–Ivanisvili–Roos–Xie), and does not say so.
3. The quotation from the arXiv version of [IV20] in §1.4 stops in the middle of a sentence without an ellipsis.
4. "Interlacing of zeros described in [IV17, Lemma 7]" misdescribes that lemma.
5. `\ref` inside two section titles leaves a rerun warning after two pdflatex runs. A one-line fix was tested and gives a clean log.

**Novelty.** I found no work proving the cube inequality for p ≠ 3/2, and no version of the Barthe–Maurey lemma with b ≠ 0. The main novelty claims therefore stand.

## FINAL VERDICT: **PASS WITH MINOR REVISIONS**

---

## 1. Mathematical correctness (brief item 1)

Every item below was recomputed. "Verified numerically" means agreement to at least 1e-25 at many points for p in [1.02, 1.98], using my own Hermite implementation. That implementation is independent of `code/bc_lib.py`: it uses the mpmath Hermite function, the parabolic cylinder function and direct quadrature of (1.2).

### Theorem 1.3 (the stochastic criterion), Section 2

- **Step 1 (reduction to N = 1).**
  - The choice y' = (‖y+b‖+‖y−b‖)/2, b' = (‖y+b‖−‖y−b‖)/2 gives y' ± b' = ‖y ± b‖ and y' ≥ ‖y‖.
  - Monotonicity of M(x,·) for x ∈ J follows from (ii) and continuity, including at the endpoints of J.
  - Correct. This handles N ≥ 2, and it is where (ii) is needed.
- **Step 2 (further reductions).**
  - The set {x ± a ∈ J, y ≥ 0} is closed, and the points with x ± a ∈ J° and a ≠ 0 are dense in it.
  - The inequality is symmetric under (a,b) → (−a,−b).
  - The shift s_0 > 0 is removed by continuity.
  - Correct.
- **Step 3 (the supermartingale).**
  - Recomputed: ∂_rY = βu/Y, ∂_r²Y = β²(s_0+t)/Y³, ∂_tY = 1/(2Y).
  - Recomputed (2.3): ∂_t g + ½∂_r² g = ½⟨A_M ξ, ξ⟩ + β²(s_0+t)M_y/(2Y³), with ξ = (1, βu/Y). I checked this symbolically and on a concrete test function (residual 2e-13).
  - The Itô correction is exactly the M_y term, which is nonpositive by (ii). The localization by τ_m and the boundedness of the integrand on the compact set [−a,a]×[0,m] are handled correctly.
- **Step 4 (the limit m → ∞).**
  - P(τ > j+1) ≤ ρ P(τ > j): an interval of fixed length has the largest Gaussian measure when centred.
  - Eτ = a², from optional stopping for B_t² − t.
  - The dominating bound C_0(1+(|x|+a)^γ+((y+|b|)²+s_0+τ)^{γ/2}) is correct (it uses y ≥ 0), and it is integrable.
  - Correct.
- **Step 5 (exit distribution and Jensen).**
  - (τ, B_τ) and (τ, −B_τ) have the same law, so E[h(τ); B_τ = ±a] = ½ E h(τ).
  - φ_± are translates of τ' ↦ M(x±a, √τ') by (y±b)²+s_0 ≥ 0, hence convex by (iii) at x ± a ∈ J°.
  - Jensen's inequality with Eτ = a² completes the step. Correct.
- **Boundary cases.**
  - x at an endpoint of J: for J = [0,∞) and x = 0, x ± a ≥ 0 forces a = 0, and the claim is 2‖y‖^p ≤ ‖y+b‖^p + ‖y−b‖^p for M_p(0,y) = −κ_p y^p. This is covered by the density/continuity step and is also true directly.
  - y = 0: covered by letting s_0 ↓ 0.
  - a = 0: covered by density.
  - N ≥ 2: covered by Step 1.
- **Remark 2.1.**
  - (a) The deficit equals −⟨A_M v, v⟩ + o(|v|²); the right side is even in v = (a,b), so the error is in fact O(|v|⁴). Necessity of (ii) for N ≥ 2 follows from a = 0, b ⊥ y. Correct.
  - (b) Correct.
  - (c) Rests on the sketch in Remark 6.4, whose computations I verified (see below).

### Section 3 (Hermite functions)

- **Lemma 3.1.**
  - (a) Recurrences and the Hermite equation: correct.
  - (b) Expansion (3.2), with 3·binom(ν,4) = ν(ν−1)(ν−2)(ν−3)/8. The tail bound on {|Y| > x/2} is valid for both ν < 0 and ν ≥ 0. Correct.
  - (c) The Gamma-integral formula is correct, and verified numerically. The integral is finite and positive for every real x, which Remark 6.4 uses implicitly.
  - (d) The Wronskian / uniqueness argument is correct.
- **Lemma 3.2.**
  - w' = −(k−1)x e^{−x²/2} H_k is correct.
  - The contradiction argument for the existence of a zero, and parts (b) and (c), including H_{k+1}(R_k) = −H_k'(R_k), are correct.
- **Lemma 3.3.**
  - Both identities in (3.3) were verified symbolically and numerically.
  - Positivity of T_k and T_{k−1} on [R_k,∞) is correct; e^{−x²/2}T_ν → 0 because T_ν ~ x^{2ν−2}.
- **Lemma 3.4.**
  - t' = −kT_k/H_k², (log ψ)' = (k−1)T_{k−1}/(H_k H_{k−1}), and the limits are correct.

### Section 4 (the function M_p)

- **Lemma 4.1.**
  - d/dz (H_{k+1}H_k^{−p}) = (k+1)H_k^{−p−1}T_k, and F_k'(t) = −p H_k^{−1/k}.
  - F_k(t)/t^p → −κ_p, which agrees with [IV17, (11)].
  - Continuity of M_p at x = 0 and the bound |M_p| ≤ C_1(x^p+y^p) hold.
  - Correct.
- **Proposition 4.2.**
  - All five derivatives of U_k are correct, as is the heat equation U_PP + U_s/s = 0.
  - det DΨ = C²k²s^{2k−2}(H_{k−1}² + (k−1)T_{k−1}) > 0, and Ψ is a bijection onto (0,∞)².
  - M_p = Px − sy + U, M_x = P, M_y = −s. The homogeneity argument uses (k+1)U = sy − Px and p(1 − 1/(k+1)) = 1.
  - Verified by hand and numerically.
- **Proposition 4.3.**
  - ∇²M_p = (det DΨ)^{−1}[[U_ss, U_Ps], [U_Ps, U_PP]] and M_y/y = 1/U_PP.
  - A_{M_p} = vvᵀ/(U_PP det DΨ) with v = (U_Ps, U_PP): rank one and negative semidefinite. Verified, including numerically.
  - (iii): s/y = (Ck)^{−1}(x/C)^{(1−k)/k} ψ(z(y/x)) and the monotonicity argument are correct; the case x = 0 is correct.
- **Remark 4.4(b).** The closed form for p = 3/2 is correct; F_2(t) = Re(1+it)^{3/2}.

### Section 5 (proofs of the main results)

- **Lemma 5.1 (tensorization).** Correct, including |∇f(x',ε)|² = h² + ‖∇g + ε∇h‖².
- **Proof of Theorem 1.1.** The hypotheses of Theorem 1.3 hold with γ = 2. Correct.
- **Lemma 5.2.**
  - φ_a' = pH_k^{−1/k}(ψ^{−1} − 1) > 0.
  - φ_b' = pH_k^{−1/k}((H_k'(z)/H_k'(R_k))^{1/k} − 1) > 0, using H_k'' = k(k−1)H_{k−2} > 0 on [R_k,∞).
  - Correct.
- **Corollary 1.2(a),(b).** Correct.
- **Remark 5.3.**
  - |∇1_A|² = w_A/4 and the stated inequality are correct.
  - At p = 3/2, μ = 1/2 it gives (2−√2)2^n, as in [IV17, Section 1.2].
  - See required change R2.
- **Corollary 1.4.** Every step is correct:
  - u = √((r+x)/2), v = √((r−x)/2), y = 2uv;
  - M_x = 3u/2, M_y = −3v/2, M_xx = −M_yy = 3u/(4r), M_xy = 3v/(4r), M_y/y = −3/(4u);
  - A_M = −(3/(4ur))(v,−u)ᵀ(v,−u) ⪯ 0;
  - d/dτ M(x,√τ) = −3/(8u), which increases in τ;
  - the growth bound holds and J = ℝ is admissible.

### Section 6 (the duality method and exponents p > 2)

- **Lemma 6.1.**
  - All a⁴ coefficients were recomputed symbolically.
  - With V_21 = −sV_40 and V_02 = −V_20 + s²V_40, the a² coefficient vanishes and the a⁴ coefficient is −V_40/12. Equivalently, the deficit is (a⁴/6)∂_P⁴V + O(a⁶).
  - Correct.
- **Proposition 6.2.**
  - ∂_P⁴U_k = −Ck(k−1)(k−2)s^{k−3}H_{k−3}(P/s) is correct, and it is negative on Ω for k > 2 by Lemma 3.2(c).
  - The "consequently" clause is correct.
- **Remark 6.3.**
  - The cubic U_2 gives equality in (6.1): verified, since Σ_± [(P±a)³ − 3(P±a)(s²+a²)] = 2(P³ − 3Ps²).
  - For 1 < k < 2 the sign of ∂_P⁴U_k is positive, by Lemma 3.1(c).
  - The remark explicitly makes no claim. No unsupported claims.
- **Remark 6.4 (labelled a sketch).** All expansions were re-derived symbolically and are correct:
  - t = (k/z)(1 + (k−1)/z² + O(z⁻⁴));
  - F_k = 1 − (k+1)/(2z²) − 7(k²−1)/(8z⁴) + O(z⁻⁶);
  - F_k(t) = 1 − p(p−1)t²/2 + p(p−1)²(2−p)t⁴/8 + O(t⁶);
  - the a⁴ coefficient p(p−1)(p−2)(9−4p)/12. It is negative for 1 < p < 2 and positive for 2 < p < 9/4.

  Hypothesis (i) is [IV17, (17)], and (ii) follows from F_k decreasing. The claimed failure of (iii) (concavity) is correct, because for 0 < k < 1 both H_{k−1} > 0 and T_{k−1} > 0 hold on all of ℝ. The paper's own Lemmas 3.1 and 3.3 do not state this on all of ℝ; it follows from [IV17, Lemmas 7 and 8] (see optional suggestion O3). The remark claims nothing beyond what is computed.

### Section 7 and Table 1

- Every entry of Table 1 was reproduced to all printed digits.
- The closed forms R_2, …, R_5, κ_{3/2} = 2^{−1/2} and κ_{4/3} = 6^{−1/3} were confirmed.
- The ratio H_k'(R_k)^{p−1}/s_{p'}^p is 18.868 at p = 1.05 and 1.0241 at p = 1.97.
- The numbers quoted in items 1–9 agree with the shipped `code/*.txt`. Examples: 11 275 two-point tests with no violation; maximum cube excess −2.3e-20; eigenvalue ratio ≤ 1.3e-18 (so "10^{−17}" is correct); 0.01155 at p = 2.1.

### My own stress tests (not in the paper)

- **Two-point inequality.** 720 tests at nine values of p in [1.05, 1.95] and N ≤ 3. They included x = a, x = 0, y = 0, b ⊥ y, b ∥ y, and perturbations along the null direction of A_{M_p}. No violation; the smallest normalized deficit was ≥ 4e-14, consistent with rounding.
- **Cube inequality.** Random functions on cubes with n ≤ 5, including Boolean functions and functions with zeros. No violation.
- **Sharpness of (1.10).** On the tested functions the ratio of the left side to the right side was at most 0.33 (p = 1.1), 0.59 (p = 1.5) and 0.90 (p = 1.9). The paper makes no sharpness claim, and neither does [IV17] for its Corollary 3.

## 2. Statements beyond the verified list (brief item 2)

| Statement | Verdict |
|---|---|
| Corollary 1.2(b), the cube inequality with constant H_k'(R_k)^{p−1} | Correct. It follows from Lemma 5.2(b) and Theorem 1.1. The novelty sentence should say that what is new is this constant (see O1). |
| Remark 5.3 | The computation is correct, but the inequality is weaker than known sharp results, and the remark must say so or be removed (R2). |
| Corollary 1.4 (p = 3/2, real-valued f, J = ℝ) | Correct. The claim that this is "a direct proof" must acknowledge [NR23] (R1). |
| Proposition 6.2 | Correct. |
| Remarks 6.3 and 6.4 | No unsupported claims. Remark 6.3 explicitly makes no claim; Remark 6.4 is a labelled sketch, all its computations check out, and its qualitative claims are supported by [IV17]. |

## 3. Quotation and citations (brief item 3)

### The source question

The quotation in §1.1 was compared word for word with `data/pdf/P117.txt`. It matches verbatim, from "In [6], we improved the Beckner inequality" to "formula (16) saves the day)." The location is correct: Section 4 "Questions", first paragraph, p. 1075 of C. R. Math. 355 (2017). Reference [6] there is [IV17], and formula (16) is the dual representation of Re(x+iy)^{3/2}, as the paper says.

### The [IV20] quotation in §1.4

The arXiv version 1608.04021, Section 3, reads: "Brownian motion approach developed in [BM] can be used to obtain (3) but only for a particular case b=0. The general case b≠0 is essential for our purposes and it creates difficulty in proving (3)." The paper's quotation ends at "creates difficulty''", in the middle of the sentence and without an ellipsis (R3). The bracketed substitution "[the two-point inequality]" is fine.

### "[IV17, Lemma 7]" after Lemma 3.2

The published text of Lemma 7 says: for k ≤ 0, H_k has no real zeros; for n < k ≤ n+1, H_k has n+1 real zeros; and "each zero is increasing function of k". It cites [EM99, Theorem 3.1]. It says nothing about interlacing (R4).

### Other internal pointers checked against the sources (all correct)

- [IV17]: (2), (6), (11), (14), (17), (29); Proposition 2; Corollary 3; Lemma 8, which is Lemma 2 of arXiv:1606.08500; Sections 1.2 and 2.2.
- [INV17]: (8), (11), (16); Theorems 1.1, 1.4 and 2.3; Section 4.
- [INV18]: Corollary 2.3, which is the N → 1 reduction; (33); (34)–(35); Lemma A.4, which is exactly the b = 0 case with the same stopping-time and Jensen proof; Section 2, which contains the history of the Davis argument; and the footnote noting that M_y ≤ 0 is needed.
- [Har26]: Hariya, arXiv:2604.12462. It proves a Gaussian improvement for 4/3 ≤ p < 2, as the paper states.

### Bibliographic data

| Key | Checked against | Status |
|---|---|---|
| BM00 | Ann. Inst. H. Poincaré Probab. Statist. 36 (2000), no. 4, 419–434 (independent bibliographies) | correct |
| Bec89 | Proc. Amer. Math. Soc. 105 (1989), no. 2, 397–400 | correct |
| Dav76 | Duke Math. J. 43 (1976), 697–704, December issue (no. 4); doi 10.1215/S0012-7094-76-04354-4 | correct |
| EM99 | Proc. Roy. Soc. Edinburgh Sect. A 129 (1999), no. 1, 57–75 (bibliography of [IV17]) | correct |
| Har26 | arXiv:2604.12462, v2 21 Apr 2026, Y. Hariya | correct |
| INV17 | C. R. Math. 355 (2017), no. 10, 1072–1076; doi 10.1016/j.crma.2017.09.013 | correct |
| INV18 | Discrete Anal. 2018, Paper No. 1, 18 pp.; doi 10.19086/da.3113 | correct |
| IV17 | Anal. PDE 10 (2017), no. 4, 929–942; doi 10.2140/apde.2017.10.929; arXiv:1606.08500 | correct |
| IV20 | Rev. Mat. Iberoam. 36 (2020), no. 1, 79–97; doi 10.4171/RMI/1122; arXiv:1608.04021 | correct |
| MRT49 | Proc. Indian Acad. Sci. Sect. A 29 (1949), 391–393 (bibliography of [IV17]) | correct |

## 4. Novelty and literature search (brief item 4)

### Method

- Forward citations of [INV17], [INV18], [IV17] and [IV20] in open citation indexes (OpenAlex and others).
- arXiv and web full-text searches, for example: "Beckner inequality Hamming cube" with "Hermite"; "two-point inequality" with "Brownian motion" and "b ≠ 0"; "Poincaré inequality Hamming cube nonnegative f^p"; "improved Beckner discrete cube".
- zbMATH Open.

### Works examined

- Ivanisvili–Volberg, arXiv:1711.10578.
- Ivanisvili–Li–van Handel–Volberg, arXiv:1811.05584.
- Li–Volberg, arXiv:1802.04411.
- The Vasyunin–Volberg monograph (2020): no chapter on the cube or on Beckner's inequality.
- Ivanisvili–Russell, Anal. PDE 2023.
- **Nayar–Rutkowski 2023.**
- Cordero-Erausquin–Eskenazis, J. London Math. Soc. 2024.
- **Beltran–Ivanisvili–Madrid**, arXiv:2303.06738.
- **Durcik–Ivanisvili–Roos**, Adv. Math. 503 (2026), 111264.
- **Durcik–Ivanisvili–Roos–Xie**, arXiv:2602.20462.
- Duggal–Malliaris–Melbourne–Roberto, Ann. Probab. 2026 (arXiv:2403.00969). This treats Bakry–Émery diffusions, not the cube; no overlap.
- González-Riquelme–Madrid, 2026.
- Bakry–Gentil–Scheffer, Studia Math. 2018.
- Barthe–Ivanisvili, Bobkov's inequality via optimal control (Gaussian).
- Hariya 2026, which is [Har26].
- Huang–Ivanisvili, arXiv:2607.19769: a flow proof of a different (hypercontractive) two-point inequality.
- Zhang–Yang, arXiv:2609.26287.

### Findings

- **The cube inequality for all p ∈ (1,2) with M_p.** No paper proves Theorem 1.1 for any p ≠ 3/2. The novelty claim for Theorem 1.1 stands.
- **"Harrison 2026."** No such paper was found. The intended reference is presumably Hariya 2026, which is [Har26]. It is a Gaussian result, and the paper describes it correctly.
- **Theorem 1.3 for b ≠ 0.** I found no earlier stochastic criterion with b ≠ 0. [IV20] states explicitly that the Brownian approach gave only b = 0, and [INV18, Lemma A.4] is the b = 0 case. The claim stands, subject to the check of [NR23] described below.
- **Corollary 1.2(b).** The qualitative inequality is known with the smaller constant s_{p'}^p, for all real f, from [INV17, Theorem 1.1]; the paper says so after Corollary 1.2. What is new is the constant H_k'(R_k)^{p−1} for f ≥ 0.
- **Missed reference 1: Nayar–Rutkowski.** P. Nayar and J. Rutkowski, *A short direct proof of the Ivanisvili–Volberg inequality*, Geometric Aspects of Functional Analysis, Israel Seminar (GAFA) 2020–2022, Lecture Notes in Math. 2327 (2023), 291–296, doi:10.1007/978-3-031-26300-2_10 (Zbl 1548.42048). Its abstract says: "We provide a short and direct proof of this inequality", that is, of Re E(f+i|∇f|)^{3/2} ≤ Re(Ef)^{3/2} for real-valued f. This is exactly Corollary 1.4. The full text was not openly accessible to me, so I could not compare methods. Its reference list contains only [Bec89], [IV20] and [INV18]; it cites neither Barthe–Maurey nor Davis, which makes a Brownian-motion argument like Theorem 1.3 unlikely. The author should still read it and say in one sentence how the two proofs differ (R1).
- **Missed reference 2: sharp edge-isoperimetry (relevant to Remark 5.3).**
  - Beltran–Ivanisvili–Madrid, Theorem 1.1: E h_A^{log_2(3/2)} ≥ μ*(log_2(1/μ*))^{log_2(3/2)} for all A, sharp on subcubes.
  - Durcik–Ivanisvili–Roos, Theorem 1.1: E h_A^β ≥ μ(log_2(1/μ))^β for β ≥ 0.50057 and μ ≤ 1/2.
  - Durcik–Ivanisvili–Roos–Xie: the critical exponent β = 1/2.

  Here h_A(x) is the number of neighbours of x ∈ A outside A, and Σ_x w_A^β = Σ_{x∈A} h_A^β + Σ_{x∉A} h_{A^c}^β with β = p/2. I compared these bounds numerically with Remark 5.3, using μ on a grid down to 1e-40 and p on a grid in (1,2):
  - For p ≥ 2 log_2(3/2) ≈ 1.17, the bound from [BIM, Theorem 1.1, (1.10)], applied to A and to its complement, exceeds the right side of Remark 5.3 at every μ. The ratio is at least 1.01, with the minimum as p → 2 at μ = 1/2.
  - For 1.07 ≤ p < 1.17, [DIR, Theorem 1.1] together with the sharp bound E h_A^{0.53} ≥ 2μ(1−μ) for μ ≥ 1/2 from [BIM] again dominates Remark 5.3.
  - At p = 3/2 and μ = 1/2, the known results give Σ_x w_A^{3/4} ≥ 2^n, against (2−√2)2^n ≈ 0.586·2^n in Remark 5.3.

  Remark 5.3 is therefore an illustration with no independent value, and the paper should say so (R2).

## 5. Exposition, compile, metadata, writing rule (brief item 5)

### Compile

I copied `main.tex` to /tmp and ran `pdflatex -interaction=nonstopmode` twice. Both runs exit with status 0 and produce 12 pages, with no overfull or underfull boxes and no undefined references or citations. After the second run the log still contains one warning:

`Package rerunfilecheck Warning: File 'main.out' has changed.`

This comes from `\ref` inside the titles of Sections 2 and 5: the PDF bookmarks change between the first and second runs. A third run gives a clean log. With the fix in R5, two runs give a clean log (tested; still 12 pages).

### PDF metadata (shipped `main.pdf` and my recompiled copy)

- Title: "Improved Beckner inequalities on the Hamming cube for all exponents between 1 and 2".
- Author: exactly "Curated by Paata Ivanisvili".
- Creator, Producer, Subject and Keywords are empty, and there is no PTEX banner (`\pdfsuppressptexinfo=-1`).

All as required.

### Author line

The author line is exactly "Curated by Paata Ivanisvili", on the title page and in the running heads (`\NoCaseChange`), with no affiliation or e-mail.

### Writing rule

I searched `main.tex`, the text extracted from the PDF, `code/` and `STATUS.md` for company and lab names, product names and e-mail domains. The only hit is the prescribed acknowledgment line (line 562 of `main.tex`), which matches the prescribed wording exactly. This report reproduces neither that line nor any such name.

### Numbering and notation

Theorem-like environments are numbered consecutively within sections, and equations are numbered by section; all cross-references resolve correctly. Minor notational overloads are listed under O5.

## 6. Required changes

**R1. Cite [NR23] and reword the "direct proof" claims for p = 3/2.**

- Abstract. Replace "and a short direct proof of the known case $p=3/2$ for real-valued $f$" by:
  "and a short proof, via the criterion, of the known case $p=3/2$ for real-valued $f$".
- §1.1. After "A second proof, by a duality method, was given by Ivanisvili, Nazarov and Volberg~\cite{INV17,INV18}." insert:
  "A short direct proof was given by Nayar and Rutkowski~\cite{NR23}."
- §1.3. Replace "With $J=\R$ we obtain a direct proof of the case $p=3/2$:" by:
  "With $J=\R$ we obtain another proof of the case $p=3/2$:"
- Header of Corollary 1.4. Change `[\cite{IV20,INV17}]` to `[\cite{IV20,INV17,NR23}]`.
- §1.3, the paragraph after Corollary 1.4. Replace the first two sentences by:
  "Corollary~\ref{cor:32} is not new: it was proved in \cite{IV20} with computer assistance, in \cite{INV17,INV18} by the duality method, and by a short direct argument in \cite{NR23}. Theorem~\ref{thm:criterion} gives another proof, without duality and without computer assistance: the hypotheses (i)--(iii) for $\re(x+iy)^{3/2}$ are verified in a few lines (Section~\ref{sec:proofs})."
- After reading [NR23], add one sentence saying how its argument differs from the stochastic one. If [NR23] turns out to use a Brownian or correlated-drift argument, the claim "Theorem 1.3 is new for b ≠ 0" must be adjusted.
- Bibliography entry:
  `\bibitem[NR23]{NR23} P.~Nayar and J.~Rutkowski, \emph{A short direct proof of the Ivanisvili--Volberg inequality}, in: Geometric Aspects of Functional Analysis, Israel Seminar (GAFA) 2020--2022, Lecture Notes in Math. \textbf{2327}, 2023, pp.~291--296, doi:10.1007/978-3-031-26300-2\_10.`

**R2. Remark 5.3: say that sharper results are known, or delete the remark.** If the remark is kept, append after its last sentence:

"Much sharper inequalities of this type are known. Write $h_A(x)$ for the number of neighbours of $x\in A$ outside $A$, so that $\sum_xw_A^\beta=\sum_{x\in A}h_A^\beta+\sum_{x\notin A}h_{A^c}^\beta$. The sharp bound $\E h_A^\beta\ge\mu(\log_2(1/\mu))^\beta$ for $\mu\le\frac12$ is proved in \cite{BIM} for $\beta\ge\log_2(3/2)$ and in \cite{DIR} for $\beta\ge0.50057$; see \cite{DIRX} for $\beta=\frac12$. For instance, for $\mu=\frac12$ and $p\ge2\log_2(3/2)$, \cite[Theorem~1.1]{BIM} applied to $A$ and to its complement gives $\sum_xw_A(x)^{p/2}\ge2^n$. The inequality above is included only as an illustration of \eqref{eq:cubepoincare}."

This uses only (1.9)–(1.10) of [BIM] and the integrality of h_A, so it is checkable by hand. Bibliography entries (update the widest label in `\begin{thebibliography}{...}` accordingly):

- `\bibitem[BIM]{BIM} D.~Beltran, P.~Ivanisvili, and J.~Madrid, \emph{On sharp isoperimetric inequalities on the hypercube}, arXiv:2303.06738` (accepted in Trans. Amer. Math. Soc.; add the final volume and pages).
- `\bibitem[DIR26]{DIR} P.~Durcik, P.~Ivanisvili, and J.~Roos, \emph{Sharp isoperimetric inequalities on the Hamming cube near the critical exponent}, Adv. Math. \textbf{503} (2026), Paper No.~111264; arXiv:2407.12674.`
- `\bibitem[DIRX26]{DIRX} P.~Durcik, P.~Ivanisvili, J.~Roos, and X.~Xie, \emph{Sharp isoperimetric inequalities on the Hamming cube II: The critical exponent}, preprint, 2026, arXiv:2602.20462.`

**R3. Complete the [IV20] quotation in §1.4.** Replace "and it creates difficulty'' (quoted from the arXiv version of \cite{IV20})" by:

"and it creates difficulty in proving [the two-point inequality]'' (quoted from the arXiv version of \cite{IV20})"

Alternatively, end the quotation with "[\dots]''.

**R4. Fix the description of [IV17, Lemma 7] after Lemma 3.2.** Replace "Part (c) is consistent with the interlacing of zeros described in \cite[Lemma~7]{IV17}, which is based on \cite{EM99};" by:

"Part (c) is consistent with \cite[Lemma~7]{IV17} (from \cite[Theorem~3.1]{EM99}), which gives the number of real zeros of $H_\nu$ and shows that each zero increases with $\nu$;"

**R5. Clean log after two pdflatex runs.** Change the two section titles to:

```latex
\section{Proof of \texorpdfstring{Theorem~\ref{thm:criterion}}{Theorem 1.3}}\label{sec:criterion}
\section{Proofs of \texorpdfstring{Theorem~\ref{thm:main} and Corollaries~\ref{cor:beckner} and~\ref{cor:32}}{Theorem 1.1 and Corollaries 1.2 and 1.4}}\label{sec:proofs}
```

Tested: two runs now give a log with no warnings, 12 pages and unchanged metadata.

## 7. Optional suggestions

- **O1. Novelty paragraph.** Change "Theorem~\ref{thm:main} and Corollary~\ref{cor:beckner}(b) are new for $p\ne3/2$" to "Theorem~\ref{thm:main} and Corollary~\ref{cor:beckner}(b) (with the constant $H_k'(R_k)^{p-1}$; with the smaller constant $s_{p'}^p$ the inequality holds for all real $f$ by \cite[Theorem~1.1]{INV17}) are new for $p\ne3/2$".
- **O2. §1.3.** Change "Thus Theorem~\ref{thm:criterion} says that, under the convexity condition (iii), the Gaussian condition implies the cube condition" to "... under the monotonicity condition (ii), which is necessary, and the convexity condition (iii), the Gaussian condition (i) implies the cube condition".
- **O3. Remark 6.4.** Say explicitly that H_k, H_{k−1} and T_{k−1} are used on all of ℝ there, while §1.2 defines H_ν only on (0,∞). Cite [IV17, Lemmas 7 and 8] for H_{k−1} > 0 and T_{k−1} > 0 on ℝ when 0 < k < 1; Lemma 3.1(c) only gives positivity for x > 0. Lemma 6.1 also gives the first-order terms for the reader's convenience, which is fine.
- **O4. Remark 2.1(c).** Add "(this relies on the computation sketched in Remark 6.4, which is not carried out in full)". Alternatively, give the one-variable expansion of the deficit for M_p, 2 < p < 9/4, in full; it is short.
- **O5. Notation.**
  - Y denotes a Gaussian random variable in §1.2 and in the proof of Lemma 3.1, but the function Y(r,t) in §2. Consider renaming the latter, for example Q(r,t).
  - t is both time in §2 and the argument of F_k.
  - s is the dual variable, and s_0 and s_{p'} also appear.

  None of these causes an error.
- **O6. Corollary 1.2(b).** Consider a sentence noting that optimality of the constant is not addressed. [IV17] makes no sharpness claim for its Corollary 3 either, and on small cubes the ratio of the two sides stayed ≤ 0.90 in my tests.
- **O7. Related-work paragraph.** Optionally mention that flow and two-point methods for other cube inequalities have appeared recently (for example Huang–Ivanisvili 2026, arXiv:2607.19769). This is not required.

## 8. Record of checks (scratch, outside the repository)

All files are in `/tmp/audit1/`:

- `sym_check.py`: SymPy checks of the drift identity (2.3), the a⁴ coefficients of Lemma 6.1, the expansions of Remark 6.4, and A_M for Re(x+iy)^{3/2}.
- `drift2.py`: (2.3) on a concrete test function (residual 2e-13).
- `num_lib.py`: an independent mpmath implementation of H_ν, R_k, κ_p, t, z, F_k, M_p and U_k.
- `num_check1.py`: Hermite identities, the asymptotics, the Gamma integral, Table 1 and the closed forms.
- `num_check2.py`: the formulas of Propositions 4.2 and 4.3, hypothesis (iii), ψ, Lemma 5.2, and the limit of F/t^p.
- `num_check3.py`: two-point tests, cube tests, the ratios in (1.10), and near-extremal families.
- `iso_cmp.py`, `iso_cmp2.py`, `iso_cmp3.py`: the comparison of Remark 5.3 with [BIM] and [DIR].
- `orig2/`: the recompiled original. `fixtest/`: the R5 fix compiled twice, giving a clean log.

## Re-review

This section covers the revised `main.tex` (617 lines, 13 pages) together with `REVISIONS.md`. I compared it with the version of my first audit (commit 953be4d, read from git without writing) using a word diff, and I read all 26 changed hunks. I did not read the other audit.

### Verdict: **PASS**

All five required changes are made correctly, and the revision introduces no new mathematical, citation or numbering errors. The suggestions O8–O10 below are optional.

### Required items

**R1 ([NR23] and the "direct proof" wording): resolved.**

- [NR23] is now cited in five places: §1.1, the header of Corollary 1.4, the paragraph after Corollary 1.4, the novelty paragraph and the bibliography. The abstract now says "a short proof, via the criterion", and §1.3 says "another proof".
- The bibliography entry is correct: the editors, Lecture Notes in Math. 2327, pp. 291–296, and the DOI.
- The paragraph after Corollary 1.4 now says what [NR23] does: its Lemma 1 is the N = 1 case of (1.11) for Re(x+iy)^{3/2}, for all real x, a, y, b, proved directly for this function.

*What I could read of [NR23].* I could obtain only the same free preview of pp. 291–292 that the writer used. I found no open full text, thesis or preprint version. The preview confirms the writer's reading:

- Lemma 1 ("Main Inequality") is the inequality for all real x, y, a, b with M = Re(x+iy)^{3/2}.
- Lemma 2 is the tensorization step, assuming t ↦ M(x,t) is nonincreasing.
- Section 2 proves Lemma 1 and Section 3 proves Lemma 2.
- The only references are Beckner 1989, [IV20] and [INV18].
- The note contrasts its "short and direct proof of Lemma 1" with two earlier proofs. One is the computer-assisted proof of [IV20]. The other is the minimax argument of [INV18], which it calls indirect.

The M of [NR23] is given by an explicit formula that is even in y. So its Lemma 1 for all real y is exactly the N = 1 case of (1.11), as the paper says.

*Novelty judgment.* The new wording is accurate: "as far as we can tell, Theorem 1.3 is new as a general criterion for b ≠ 0; for the particular function Re(x+iy)^{3/2} its conclusion is the known two-point inequality …, whose case N = 1 has a short direct proof in [NR23, Lemma 1]".

- Nothing in the accessible pages suggests a general statement in [NR23]. The title, the abstract and the outline of the note concern only this one inequality, and the note is six pages long.
- The wording no longer claims anything about the particular function. It therefore stays correct whatever method [NR23] uses in its Section 2, including a stochastic one.
- The hedge "as far as we can tell" covers the pages nobody could read.

One precision is worth adding; see O8. [INV17, Theorem 2.3] is also a general sufficient condition for (1.11) with b ≠ 0. Its hypotheses, however, are stated for an M obtained from a dual function U by [INV17, (12)]. The paper describes this route in §1.4 and §6, and Proposition 6.2 shows that the two criteria differ in scope (the exact dual U_k fails for p < 3/2). This is therefore not an error.

**R2 (Remark 5.3): resolved.** The remark is now labelled an illustration of (1.9). Part (a) compares it with [INV17, Theorem 1.1], and part (b) cites the sharp edge-isoperimetric results. I checked:

- The identity |∇(2·1_A − 1)|² = w_A, and the resulting bound Σ_x w_A^{p/2} ≥ s_{p'}^p(1 − |1−2μ|^p)2^n.
- The numbers in (a), recomputed with my own mpmath script, not the writer's code.
  - At μ = 1/2 the [INV17] bound is the larger one at every p = 1.01, …, 1.99; the smallest ratio is 1.006, at p = 1.99.
  - At p = 3/2 the two values are 0.7732 and 2 − √2 = 0.5858.
  - For p = 3/2, the difference of the two bounds changes sign exactly once on (0, 1/2], at μ_* = 0.250262. The remark's bound is the larger one below μ_*.
  - These values agree with `code/compare_constants.txt`.
- The identity for Σ_x w_A^β in terms of h_A in (b).
- The three citations in (b):
  - [BIM, Theorem 1.1] for β ≥ log₂(3/2).
  - [DIR, Theorem 1.1] for β ≥ 0.50057.
  - [DIRX, Theorem 1.1], which I read in the arXiv source. It is the case β = 1/2, E√h_A ≥ |A|√(log₂(1/|A|)) for |A| ≤ 1/2, with the same h_A and the same normalized |A| as the paper.
- The consequence at μ = 1/2, Σ_x w_A^{p/2} ≥ 2^n with equality for half-cubes. It follows for all 1 < p < 2 as stated, because h_A is integer-valued.
- The bibliographic data.
  - [BIM]: Trans. Amer. Math. Soc. 380, No. 1 (2027), 533–552, confirmed in zbMATH Open. The DOI registry so far lists only the online date, 20 August 2026.
  - [DIR]: Adv. Math. 503, article 111264, October 2026, confirmed in the DOI registry.
  - The titles and authors of all three entries are correct.

**R3 (the [IV20] quotation): resolved.** It now ends "creates difficulty [\dots]''", which renders as "[. . . ]".

**R4 ([IV17, Lemma 7]): resolved.** The sentence after Lemma 3.2 now says that the lemma, taken from [EM99, Theorem 3.1], gives the number of real zeros of H_ν and states that each zero increases with ν. It also restates Part (c) correctly: H_{k−1}, H_{k−2} and, for k > 2, H_{k−3} have no zeros on [R_k, ∞).

**R5 (`\texorpdfstring`): resolved.** Both section titles use it. The hard-coded bookmark texts "Theorem 1.3" and "Theorem 1.1 and Corollaries 1.2 and 1.4" match the label numbers in the aux file. The `\clearpage` added before §3 leaves no visible gap, because page 5 is full.

### Other changed passages

- **Remark 2.1(a), the new argument that (ii) is necessary: correct.**
  - With a = 0 and N = 1, (1.11) says that y ↦ M(x,|y|) is midpoint concave on ℝ, so it is concave because it is continuous.
  - An even concave function is nonincreasing on [0, ∞), hence M_y ≤ 0.
  - The pointer [INV18, p. 8, footnote 1] is correct. That footnote derives M_y ≤ 0 from the same inequality, via concavity at a = 0 and a Taylor argument at y = b = 0, so "compare" fits.
  - §1.3 now correctly says that (ii) is necessary already for N = 1.
- **The comparison paragraph after Corollary 1.2: correct.**
  - Its statement of [INV17, Theorem 1.1] matches the source: 1 < p ≤ 2, real-valued f, the same gradient normalization, and s_q the smallest positive zero of 1F1(−q/2; 1/2; x²/2).
  - The half-cube example at p = 3/2 is right: for E|∇1_A|^{3/2}, [INV17] gives 0.2734 and (1.9) gives 0.2071.
- **Novelty paragraph.** The point that the new content of Corollary 1.2(b) is the constant agrees with Table 1.
- **Table 1 caption: correct.**
  - The ratio is 99.4073 at p = 1.01 and 1.00078 at p = 1.999, strictly decreasing on the stated grid.
  - Both constants tend to 1, because H_1'(R_1) = 1 and s_2 = 1.
  - I recomputed these values independently, and they agree with the code output.
- **§6.** [INV17, (10)–(12)] are the coercivity condition, the main inequality and the definition of M. [INV17, Theorem 2.3] is the two-point inequality with b. The pointer is correct.
- **Remark 6.4: correct.**
  - H_ν on ℝ is the function of [IV17, §1.2], which agrees with (1.3) on (0, ∞) by Lemma 3.1(d).
  - The sign of (log ψ)' = (k−1)T_{k−1}/(H_kH_{k−1}) on (R_k, ∞) follows from [IV17, Lemmas 7 and 8], since k − 1 < 0.
- **Remaining small changes: all correct.**
  - The qualifier added in Remark 2.1(c).
  - The rename of Y to Q in §2, which is complete. The remaining Y's are the Gaussian variable of (1.3) in Lemma 3.1, and Q is not used elsewhere.
  - The additions to §7.
  - The new bibliography label width.
  - The header of Corollary 1.4, the abstract and §1.1.

### Compile, metadata, writing rule

- **Compile.** I ran pdflatex twice in `/tmp/bk_audit1_rr/build/`.
  - The second log has no warnings, no overfull or underfull boxes, no undefined references and no rerun request.
  - Between the two runs, only the order of one citation entry in the aux file changes; all labels are identical.
  - The PDF has 13 pages, and its extracted text equals that of the shipped `main.pdf`.
- **Metadata.** I ran `pdfinfo` on both my rebuild and the shipped PDF.
  - Title as in the paper, and Author "Curated by Paata Ivanisvili".
  - Creator and Producer are empty, and there is no XMP stream or engine banner.
  - The author line on p. 1 and in the running heads is exactly "Curated by Paata Ivanisvili", with no affiliation or e-mail.
- **Writing rule.** I searched case-insensitively for company, lab and publisher names in `main.tex`, the PDF text, `REVISIONS.md`, `STATUS.md` and `code/`. The only hit is the acknowledgment line, apart from one false positive (a substring of "Bellman").
- **First-audit optional items.** O1–O6 were adopted. O7 was not, which is fine since it was optional.

### Optional suggestions (non-blocking)

- **O8. Novelty paragraph.** Consider "Theorem 1.3 is new as a criterion for b ≠ 0 stated directly in terms of M". You could follow it with "(the duality theorem [INV17, Theorem 2.3] gives (1.11) for functions obtained from a dual function; see Section 6)". This forestalls the objection that [INV17, Theorem 2.3] is already a general route to b ≠ 0.
- **O9. Remark 5.3, first sentence.** The claim "it is weaker than known results, in two ways" is shown in the remark only at μ = 1/2, and, for p = 3/2, at μ ≥ μ_*. Part (a) itself shows that for μ < μ_* the remark's bound beats the [INV17] bound. Consider writing "at μ = 1/2 it is weaker than known results".
  - My first-audit comparison suggests that the results in (b) give a larger bound than the remark for every μ when p ≥ 1.07.
  - For p close to 1 and very small μ, I could not confirm this from the known bounds, so the unqualified claim is not established.
- **O10. Layout.** The `\clearpage` before §3 is harmless now, but it may leave a gap after later edits to §1–§2. If those sections change, re-check the layout.

### Record of re-review checks (scratch, outside the repository)

All files are in `/tmp/bk_audit1_rr/`:

- `orig.tex`: the audited version, read from git.
- `wdiff.txt`: the word diff.
- `nr_7eb720.pdf` and `nr_preview.txt`: the preview of [NR23], pp. 291–292.
- `dirx/`: the arXiv source of [DIRX].
- `rr_numbers.py`: the independent recomputation of the ratio range, the μ = 1/2 comparison and μ_*.
- `build/`: the two-run compile, its logs and the page render.

### FINAL VERDICT (re-review): **PASS**
