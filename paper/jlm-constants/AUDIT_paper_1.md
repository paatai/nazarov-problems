# AUDIT_paper_1 — referee report on `paper/jlm-constants/main.tex`

Paper: "Gaussian moderate deviations for the number of zeros of the Gaussian entire function" (Paata Ivanisvili; 16 pp.).
Auditor: paper auditor #1. Line numbers refer to `main.tex`; theorem numbers to the compiled PDF.

## VERDICT: PASS WITH MINOR REVISIONS

No mathematical error was found. Every statement and proof in §§2–5 was checked line by line against NSV (CMP 2008), NS (IMRN 2011), the ICM 2010 survey, DLMF and the other cited sources. Theorem 1.1 states exactly what §5 proves. The ICM question is quoted verbatim with the correct location. All 21 references exist and their metadata are correct, the writing rules are respected, and a fresh copy compiles cleanly. The required revisions are citation and wording fixes; none affects any proof.

Required minor revisions:

1. **Wrong NSV section numbers.** The paper cites NSV's internal LaTeX labels (`sect2.2`, `sect2.6`), not the printed numbers in arXiv:0707.3863, which §1.6 declares as its reference numbering. "Operators T_w and shift invariance" is **§2.4**, and "Upper bounds for the increment of the argument" (good curves) is **§2.7**. Change `\cite[\S2.2]{NSV}` to `\cite[\S2.4]{NSV}` in (G1), (A1) and (A2) (lines 145, 174, 175), and `\cite[\S2.6]{NSV}` to `\cite[\S2.7]{NSV}` in Definition 2.1 (line 151).
2. **Remark 3.2 (line 405), which term limits t_R.** The parenthetical "for the long arcs of Section 4 the last term in (b) limits the range of t_R" is misleading. That term only requires t_R(log R)^5/R → 0 (§5, Step 1), which (1.4) implies with room to spare. The exponent 15 comes from the cubic cumulant term in §5 Step 2, as §6.1 correctly says. Suggested wording: "(for the long arcs of Section 4 the last term in (b) requires t_R(log R)^5/R → 0, which is weaker than (1.4))".
3. **§6.2 (line 564).** "the decoupling is exact up to events of probability e^{-ω(a_R)}" overstates the result: outside those events the decoupling error is small (below ηt_R), not zero. Suggested wording: "the total decoupling error exceeds ηt_R only on events of probability e^{-ω(a_R)}".
4. **Shiffman–Zelditch credit (line 72).** The text reads "the same constant is obtained in [SZ, Thm 1.1], [KN, Thm 1.4] and [BS, Thm 1]". However, SZ Theorem 1.1 concerns zeros of random holomorphic sections (SU(m+1) polynomials) on compact Kähler manifolds as the degree N → ∞; the GEF itself is not treated there. Their universal constant ν_11 = ζ(3/2)/(8π^{3/2}) per unit boundary length coincides with the GEF constant. Suggested wording: "the same universal constant appears in [SZ, Thm 1.1] for random polynomials and sections on compact manifolds, and is obtained for the GEF in [KN, Thm 1.4] and [BS, Thm 1]".
5. **Ghosh–Nishry Theorem 5.2 (line 574).** The text says "Ghosh and Nishry [GN, Thm 5.2] proved that …". [GN] is a survey, and Theorem 5.2 is stated there as obtainable "using the results of [their CPAM paper, arXiv:1609.00084], together with the approach of [Krishnapur]", without a proof. Write "state" instead of "proved", or cite the paper that contains the proof. All GN locators used in the paper (§5, Conjecture 5.1/Remark 5.1, Theorem 5.2, §6) are correct in arXiv:1810.03268. Adding that identifier to the GN entry would match the other entries, which list arXiv numbers.

Optional (no effect on correctness):

6. The error term ρ_R in §5 Step 2 (line 528) clashes with ρ = √(40 log R) (lines 337, 412); consider renaming it, e.g. to ε_R.
7. Line 327 says that [DZ] states the Gärtner–Ellis theorem with speed 1/ε, ε → 0. The book was not available for this audit. My recollection of the 2nd edition is that Theorem 2.3.6 is formulated for sequences with speed n, and that a remark extends it to general speeds and continuous parameters; Theorem 4.2.13 is formulated for ε-families. Either way the application is legitimate: lim sup and lim inf as R → ∞ are attained along sequences R_n with a_{R_n} increasing. One sentence saying this would pre-empt a pedantic objection.
8. In the ICM quote (lines 89–91), the ICM prints φ because its preamble has `\renewcommand{\phi}{\varphi}`, while the paper prints ϕ. This is cosmetic. Since the paper uses `\varphi` for x e^{-x} I_1(x) in Proposition 2.4, keeping ϕ is defensible.

---

## 1. Correctness, line by line

### 1.1 Variance formula and c_1 = ζ(3/2)/(4√π) (Theorem 2.3, Proposition 2.4; lines 184–244)
- **Theorem 2.3** restates NS11 Theorem 1.1 faithfully (P064 `main.tex` lines 293–302; "M ≃ min(|λ|^4, 1)" at line 304). The paper uses it only for h ∈ C_0^∞, which avoids the extension by continuity (lines 608–610).
- **Step 1 (mollification).** With h_ε = 1_D * χ_ε, the bound |n(R,h_ε) − n(R)| ≤ ν_ε holds. Here ν_{1/2} ∈ L² and ν_ε → 0 a.s. by (G3), so L² convergence follows by dominated convergence. On the Fourier side, dominated convergence applies with |ĥ_ε|² M ≤ |1̂_D|² sup M. Correct.
- **Step 2.** The paper uses Weber's integral, DLMF 10.22.67, whose online text I fetched: ∫_0^∞ t e^{−p²t²} J_ν(at) J_ν(bt) dt = (2p²)^{−1} e^{−(a²+b²)/(4p²)} I_ν(ab/(2p²)). With a = b = κ and p² = q it gives F(q). Differentiating under the integral is justified since |J_1| ≤ 1. Then κ = 2π, q = π²/(aR²) gives x = 2aR² and 1/(2q²) = a²R⁴/(2π⁴), hence (2.1). Correct.
- **Step 3.** DLMF 10.29.1 (fetched) gives I_{ν−1} + I_{ν+1} = 2I_ν'. I recomputed the DLMF 10.40.1 coefficients: (1, 1/8, 9/128) for I_0, (1, −3/8, −15/128) for I_1, (1, −15/8, 105/128) for I_2. These give ½(I_0+I_2) − I_1 ≈ −1/(2x) + 9/(16x²), hence φ'(x) = (2πx)^{−1/2}(½ + 3/(16x) + O(x^{−2})). Summing over a gives c_1 = ζ(3/2)/(4√π) and c_2 = 3ζ(5/2)/(64√π). Correct.
- **Numerical confirmation** (mpmath: exact series (2.1) summed to a = 4000, plus a Hurwitz-zeta tail):

  | R | Var n(R) − c_1 R | R·(Var n(R) − c_1 R) |
  |---|---|---|
  | 2 | 0.019891904 | 0.03978381 |
  | 8 | 0.004462263 | 0.03569810 |
  | 32 | 0.001109098 | 0.03549114 |
  | 64 | 0.000554389 | 0.03548090 |

  The last column tends to c_2 = 0.0354774908…. Also R³(Var − c_1R − c_2/R) tends to 0.013968 = 45ζ(7/2)/(2048√π), consistent with the O(R^{−3}) remainder. The printed constants are correct: c_1 = 0.3684687400…; 1/(2c_1) = 2√π/ζ(3/2) = 1.3569672…; 2πc_1 = (√π/2)ζ(3/2).

### 1.2 Reduction of n(R) to arc increments (§2.1, lines 142–181)
- (G1)–(G3), Definition 2.1 and Lemma 2.2 are correct. Lemma 2.2 treats the three cases |ζ| < R, = R, > R and proves Ĩ ⊂ {|z| < |I|/2}.
- Integrability via NSV Claims 10-3 and 10-4 is correct.
- (A1) and (A2) match NSV §2.4, items (d)–(e), and the computation E Δ_I arg f = |I|R (P042 lines 644–730). The content is correct; only the section number is wrong (revision 1).
- (A3) (argument principle) and (A4) (invariance of the law under T_w and rotations) are correct.

### 1.3 Use of the NSV lemmas and their hypotheses (§2.3, lines 247–290)
- Lemma 2.5 is NSV Lemma 5 (P042 lines 738–755), with identical hypotheses and conclusion. The remark that the f_j live on an extension of the probability space is correct (NSV Appendix).
- Lemma 2.6 is NSV Lemma 8 (lines 827–833), identical.
- Lemma 2.7 is the "in particular" part of NSV Lemma 10 (lines 997–1010), with B taken from Lemma 9. Correct.
- Lemma 2.8 is NSV Lemma 11 (lines 1133–1164), with the same events Ω_1, Ω_2 and the same conditions R^{1/2} ≤ Λ ≤ R² and 1 < q < bΛ/(r² + log R). Remark 2.9 is correct on all three points:
  - (a) makes the "R sufficiently big" threshold numerical.
  - (b) observes that the geometry enters only through |w_j − w_k| ≥ (2/π)|j−k|_* r, so non-tiling families are allowed; NSV itself applies Lemma 11 to such families in Lemma 12.
  - (c) gets the goodness of Ĩ_j from Lemma 2.2.
- Lemma 2.10 (moments) is correct. The function Φ(t) = (1+t)⁴e^{2t} is integrable against the Lemma 2.7 tail, and the constants in (c) add up correctly: 1/6 + 1/2 + 1/32 ≤ 1.

### 1.4 Decoupling lemma (Lemma 3.1, lines 335–401)
- **Construction.**
  - By (3.1) the disks D(w_j, r/2 + Aρ) are disjoint.
  - The hypotheses of Lemma 2.5 hold: r_j = r/2 ≥ 1 and ρ ≥ max(1, √log(r/2)).
  - Since e^{−ρ²} = R^{−40}, P(G_j^c) ≤ 2e^{−R^{40}/2}.
- **The events U_j.** Lemma 2.6 with ε = R^{−20} gives p ≤ 100 r R^{−20} √(20 log R) ≤ ¼R^{−19}; this uses r ≤ (log R)⁴. On G_j \ U_j, (A1) and the equality of means give |E_j| ≤ πR^{−20}. Correct.
- **Part (a).** Cauchy–Schwarz with E E_j⁴ ≤ 16K_0 r⁸ gives E E_j² ≤ R^{−9}. Correct.
- **Part (b).**
  - Q = ⌈bΛ/(6(r² + log R))⌉ satisfies 2 ≤ Q < bΛ/(3(r² + log R)) and Q ≤ n.
  - The inclusion {|ΣE_j| ≥ Λ} ⊂ G^c ∪ {|𝒰| ≥ Q+1} ∪ Ω_1 ∪ Ω_2, with Λ/3 in the Ω's, is correct.
  - The hypotheses of Lemma 2.8 hold (R^{1/2} ≤ Λ/3 ≤ R², 1 < Q < b(Λ/3)/(r² + log R)).
  - The binomial bound (np)^{Q+1} ≤ R^{−18(Q+1)} ≤ R^{−3bΛ/(r² + log R)} is correct.
- **Remark 3.2** quotes NSV Lemma 12 (P042 lines 1521–1533) faithfully. Only the parenthetical is misleading (revision 2).

### 1.5 Partition, variance identification and gaps (§4)
- (P1)–(P4) are correct, including |w(I_j) − w(I_k)| > L + ℓ − 1 > L + 2Aρ.
- The two couplings are never used together. S_Y is a function of f, so its law is the same on every extension (line 451). Correct.
- **Proposition 4.1.** It uses ‖E_X‖_2, ‖E_Y‖_2 ≤ NR^{−9/2} ≤ R^{−3} and ‖S̃_Y‖_2² ≤ NK_0ℓ⁴ = O(R/log R). Together with ‖S_X + S_Y‖_2 = 2π√(c_1R) + O(R^{−3/2}), the triangle inequality gives Nσ_L² = 4π²c_1R(1 + O((log R)^{−1/2})). Correct.
- **Lemma 4.2.**
  - Decoupling-error part: the side condition s ≤ (3N/b) log R holds, and all three terms are o(a_R) on the log scale.
  - Independent part: Chernoff with θ = s/(NK_0ℓ⁴) ≤ ℓ^{−2} gives an exponent of at least η² log R/(16πK_0(360A²)²), which tends to ∞. Correct.

### 1.6 Error terms at speed a_R = t_R²/R, exponential tightness, Gärtner–Ellis (§5)
- **Step 1.** Λ = ηt_R satisfies 3√R ≤ Λ ≤ R ≤ (3N/b)L². After dividing by a_R, all three terms of Lemma 3.1(b) tend to −∞; the third needs R/(t_R(log R)⁵) → ∞. Correct.
- **Step 2.**
  - Set θ = λt_R/(2πR); eventually |θ| ≤ (K_0L²)^{−1}.
  - Lemma 2.10(c) gives the quadratic term, which tends to c_1λ²/2 by Proposition 4.1.
  - The cubic term is at most (16K_0|λ|³/π²)·t_R(log R)^{15}/R → 0. This is exactly where (log R)^{15} is needed: N/a_R · θ³ · L⁶.
  - The limit Ψ(λ) = c_1λ²/2 is finite and differentiable on ℝ, so Gärtner–Ellis gives the LDP with good rate z²/(2c_1).
  - No separate exponential-tightness argument is needed: with Ψ finite on all of ℝ, goodness of the rate function and the full LDP are part of the conclusion.
- **Step 3.** Exponential equivalence (DZ Theorem 4.2.13) follows from Step 1 and Lemma 4.2, using the inclusion |(n(R)−R²)/t_R − Z_R| > η ⇒ |E_X| > πηt_R or |S_Y| > πηt_R. The inequalities for both (x,∞) and [x,∞), and for the lower tail, follow. Correct.
- **Corollary 1.2.** t_R = δR^α satisfies (1.4) for ½ < α < 1. The two one-sided events are disjoint, so the two-sided probability lies between their maximum and twice their maximum. Correct.

### 1.7 The range √R ≪ t_R ≪ R/(log R)^{15}
- **Lower end.** It is needed for Λ = ηt_R ≥ 3√R and for a_R → ∞.
- **Upper end.** The binding constraint is the cubic cumulant term in Step 2, of order t_R L_0⁵/R. The other constraints are weaker:
  - Step 1 needs t_R(log R)⁵/R → 0;
  - Lemma 4.2 needs t_R(log R)²/R → 0;
  - |θ|K_0L² → 0 needs t_R(log R)⁶/R → 0.
- **§6.1 generalisation** to L_0 = (log R)^{K/5} with 10 < K ≤ 15. I rechecked each exponent claimed there:
  - E S_Y² = O(R(log R)^{2−K/5});
  - the gap exponent is of order η²(log R)^{K/5−2};
  - Step 1 needs t_R(log R)^{2K/5−1}/R → 0;
  - the cubic term is O(t_R(log R)^K/R).

  The bound K ≤ 15 keeps L ≤ (log R)⁴, as Lemma 3.1 requires. Correct.

### 1.8 Post-audit fixes (`targets/jlm-constants/constructor_A.md`, "Post-audit fixes")
| Fix | Status in `main.tex` |
|---|---|
| 1: positive-correlation remark | The erroneous "negatively correlated" claim does not appear. The paper makes no claim about the sign of correlations; the only occurrence of "correlat" is line 126 (clustering of correlation functions, unrelated). Nothing to fix; adding the corrected remark is optional. |
| 2: corrected variance numbers | The paper has no numerical table. Its only constants (c_1, c_2 = 0.03547749…, 1/(2c_1)) are correct and agree with the corrected values; my recomputation matches the corrected table (0.019892, 0.009098, 0.004462, 0.002221, 0.001109, 0.000554). No stale "0.04/R" or "0.75" remains. |
| 3: Prop. 7 error term | Not applicable. Proposition 4.1 uses a triangle-inequality argument, and the erroneous O((log R)⁶R^{−2.5}) bound does not occur. |
| 4: η-range | Incorporated. §6.1 uses K ∈ (10,15], which is equivalent to η ∈ (0,1] with L_0 = (log R)^{2+η}, so L ≤ (log R)⁴ in Lemma 3.1. |

## 2. Does the main theorem state exactly what is proved?
Yes.
- **Theorem 1.1** claims both one-sided limits, with > and < and with ≥ and ≤, plus the LDP with speed a_R and good rate z²/(2c_1). These are exactly the conclusions of §5 Steps 1–3.
- **Corollary 1.2** (two-sided and one-sided) is proved from it.
- **The abstract** agrees with the body, including Var n(R) = c_1R + O(R^{−1}) from Proposition 2.4.
- **Scope.** The paper claims to answer the ICM question only "on this range" ½ < α < 1. It explicitly does not claim point probabilities (line 117), and it says α = 1 and α > 1 remain open.

## 3. ICM quote and credit to prior work
- **ICM quote (lines 86–92).** It is word for word identical to the ICM source, `data/src/P067/ICM2010-final.tex` lines 533–541. The compiled ICM confirms "Part I, §1.4.3 'Comments and questions'" (p. 9) and that the JLM theorem is Theorem 1.3. The paper's 𝒫 is the ICM's `\PP` macro. The only difference is the glyph φ versus ϕ (item 8).
- **Footnote (line 94).**
  - The ICM indeed prints 3e²/4 (source lines 505–507).
  - Nishry's arXiv:0903.4970**v1** has 3e²/4, in the abstract, in Theorem 1 and in the claim S(r) = 2Σ log(a_n r^n) ≈ (3e²/4)r⁴; **v2** has e²/4.
  - Numerically, Σ_{k: r^{2k} ≥ k!} log(r^{2k}/k!)/r⁴ = 1.578, 1.760, 1.821, 1.839 at r = 5, 10, 20, 40, tending to e²/4 = 1.847.
  - The footnote is correct.
- **Forrester–Honner.** The formula is given as stated in NS11 §1.2 and ICM §1.1. arXiv:cond-mat/9812388 is the FH paper; NSV's own bibliography gives a different number, but the paper's is right.
- **Shiffman–Zelditch.** The same universal constant ν_11 appears, but the setting is compact manifolds (revision 4).
- **Kiro–Nishry, Theorem 1.4.** Var n_f(r) = (1+o(1)) ζ(3/2)/(4√π) √b(r²), which reduces to c_1 r for the GEF. Correct.
- **Buckley–Sodin, Theorem 1.** Var Δ_R(Γ) = ((√π/2)ζ(3/2) + o(1)) 𝓛(Γ,Γ) R, so the "2πc_1 per unit length" claim is correct.
- **Fenzl–Lambert.**
  - Their (1.2), for ½ ≤ γ < 1 with the constant √π, is proved via their Theorem 2.7.
  - γ = 1 is covered by their Proposition 1.2, with an explicit convex conjugate of the rate function.
  - γ = 2 is due to Shirai (Shi06, Theorem 1.1).
  - Their method rests on Kostlan's theorem, and Var ξ(D_r) ~ r/√π.
  
  All four claims are correct.
- **NSV.**
  - (1.3) is NSV Theorem 1.
  - The Krishnapur results are attributed as NSV does (P042 lines 246–256).
  - The quoted NSV remark matches P042 lines 434–437.
  - The description of the NSV lower bound in §6.2 (Taylor coefficients with |k − R²| ≤ 2R; e^{−3R^{2α−1}}) matches NSV §5.

  All correct.
- **Tsirelson** is ICM Theorem 1.4, with condition t log²r/r → 0. Correct.
- **Ghosh–Nishry** (checked in arXiv:1810.03268).
  - Conjecture 5.1 and Remark 5.1 ("c_β is derived from the (conjectured) CLT") are correct.
  - Theorem 5.2 (a ∈ (4/3,2), rate 2|b|³/3) is quoted correctly.
  - The claim that "the lower bound … can be shown to hold for a ∈ (1,2)" is correct.
  - §6 does call a ∈ (1,4/3] with β ≠ 2 "an interesting open problem". Correct.
  - The word "proved" is too strong (revision 5).

## 4. References
- **Coverage.** All 21 `\bibitem`s are cited, and every `\cite` key has an entry.
- **Crossref.** For the 16 journal articles (BS, DE, FL, FH, GN, JLM, KN, Kri, NS11, NS12, NSV, Nis, SZ, Shi, ST1, ST3), authors, titles, journals, volumes, issues, pages and years all match. DE, FL and NS12 have earlier online-first years; the print years cited are correct.
- **arXiv API.** All seven identifiers resolve to the right papers: 1003.4237 (NS10), 1003.4251 (NS11), 0707.3863 (NSV), 2003.07776 (FL), 0801.1050 (Tsi), cond-mat/9812388 (FH), 0903.4970v2 (Nis).
- **DLMF.** 10.22.67, 10.29.1 and 10.40.1 were fetched online and say what the paper uses.
- **Support.** Each citation supports its claim (see §3). NSV lemma numbers are correct; two NSV section numbers are wrong (revision 1).

## 5. Writing rules
- **Author.** `\author{Paata Ivanisvili}` only, with no affiliation, e-mail, `\thanks`, and with `\date{}`. PDF metadata: Author "Paata Ivanisvili", Title correct, Creator and Producer empty.
- **Company names.** I grepped `main.tex` case-insensitively, comments included, for grok, cursor, xai, openai, anthropic, google, microsoft, springer, elsevier, wiley, cambridge/oxford univ, hindustan, world scientific, amazon, nvidia, claude, gpt, llm and "AI". The only hit is line 585, which reads exactly "This work was done with Grok Bot and Cursor agents."
- **Publishers.** Commercial publishers are deliberately omitted: DZ gives only "New York, 1998", DLMF "Cambridge, 2010", NS10 "New Delhi, 2010". HKPV names the American Mathematical Society, a learned society rather than a company, which is acceptable.

## 6. Compilation
- **Procedure.** `cp -r /workspace/paper/jlm-constants /tmp/paper_audit1`; the `AUDIT_paper_*.md` files were removed from the copy unread. Then `latexmk -pdf -interaction=nonstopmode main.tex`.
- **Result.** Exit 0 after three pdflatex passes; 16 pages. No LaTeX or package warnings, no undefined references or citations, no overfull or underfull boxes.
- **Comparison.** `pdftotext` of the fresh PDF is identical to that of the committed `main.pdf`; the binaries differ only in timestamp and ID.

## Limitations of this audit
- NSV locators were checked against arXiv:0707.3863, the version the paper declares, and GN locators against arXiv:1810.03268; the typeset CMP and Constr. Approx. versions were not compared.
- The DZ book was not available, so the statements of Theorems 2.3.6 and 4.2.13 were checked against standard knowledge only (item 7).
- The FH and SZ originals were checked through their arXiv abstracts and through NS11 and the ICM survey, not read in full.

---

## Re-review of revised version

### FINAL VERDICT: PASS

All five of my required revisions are correctly made, and the Dembo–Zeitouni sentence is accurate: I checked it against the book itself. None of the other changes introduces an error. The revised paper compiles cleanly to 16 pages, and its theorem and equation numbering is unchanged. One optional citation is suggested below.

Scope: I read the revised `main.tex` (658 lines) against `REVISIONS.md`, diffed it against my pre-revision copy (`/tmp/paper_audit1/main.tex`), and re-read every changed passage in full. Line numbers below refer to the revised file. `AUDIT_paper_2.md` was not read.

### R1. My five required revisions
1. **NSV section numbers: fixed.** The citations are now `\cite[\S2.4]{NSV}` in (G1), (A1) and (A2) (lines 145, 174, 175), and `\cite[\S2.7]{NSV}` in Definition 2.1 (line 151). No `\S2.2` or `\S2.6` remains.
2. **Remark 3.2 (line 407): fixed.** It now reads: "the last term in (b) only requires t_R(log R)^5/R → 0, which is weaker than (1.4); the binding constraint on t_R is the cubic term in Step 2 of Section 5". This is correct and consistent with §6.1.
3. **§6.2 (line 566): fixed.** It now reads: "for every fixed η > 0, the total decoupling error exceeds ηt_R only on events of probability e^{−ω(a_R)}". This is exactly what §5 Step 1 and Lemma 4.2 give.
4. **Shiffman–Zelditch (line 73): fixed and accurate.** This time I read SZ Theorem 1.1 in the full text (arXiv:math/0608743v3). It treats a positive Hermitian line bundle L over a compact m-dimensional Kähler manifold and sections in H^0(M, L^N), and states "In particular, ν_11 = ζ(3/2)/(8π^{3/2})". The polynomial case is their Corollary 1.2, which is SU(2) for m = 1. The new sentence describes this setting correctly. Display (1.2) now ends with a period.
5. **Ghosh–Nishry (lines 576–584, 608): fixed and accurate.** I re-fetched arXiv:1810.03268.
   - The paper now says GN "state" Theorem 5.2, which "can be obtained by combining their results on the hole event with the approach of [Kri], but [they] do not give the details". This matches the survey (p. 17): "Using the results of [32], together with the approach of [40] it is possible to establish …". There, [32] is Ghosh–Nishry, *Gaussian complex zeros on the hole event* (arXiv:1609.00084), and [40] is Krishnapur (J. Stat. Phys. 2006), i.e. the paper's `[Kri]`. The survey contains no proof.
   - The formula exp(−(2|τ|³/3)R^{3a−2}(1+o(1))) for 4/3 < a < 2 is GN's, with their b renamed τ.
   - The lower bound for a ∈ (1,2) is now presented as an assertion without proof, followed by "If this assertion is granted, it gives …". That is its correct status.
   - The GN bibliography entry now ends with "arXiv:1810.03268".

### R2. Dembo–Zeitouni indexing (line 333; line 327)
I checked this against the book itself: *Large Deviations Techniques and Applications*, 2nd ed. (1998), corrected printing (2010), §2.3 and §4.2.2.
- **Assumption 2.3.2 and Theorem 2.3.6** are formulated for a sequence {μ_n} with speed n: Λ(λ) = lim_{n→∞} (1/n) Λ_n(nλ), with bounds on limsup and liminf of (1/n) log μ_n.
- **Remark (a) after Theorem 2.3.6** reads: "All results developed in this section are valid, as in the statement (1.2.14) of the LDP, when 1/n is replaced by a sequence of constants a_n → 0, or even when a continuous parameter family {μ_ε} is considered, with Assumption 2.3.2 properly modified."
- **Definition 4.2.10 and Theorem 4.2.13** (exponential equivalence) are formulated for families {μ_ε}, ε → 0, with speed 1/ε, via limsup_{ε→0} ε log P_ε(Γ_δ) = −∞.
- **Secondary sources** use the same numbering: Gerhold (arXiv:2009.01644) quotes Assumption 2.3.2 in sequence form, and Giuliano–Macci (Theory Probab. Math. Statist., 2014) cite the remarks after Theorem 2.3.6.

So the paper's sentence is accurate on all counts:
- "Theorem 2.3.6 is formulated for sequences with speed n (the remarks following it extend it to continuous-parameter families)" is correct.
- "Theorem 4.2.13 for families indexed by ε → 0 with speed 1/ε" is correct.
- The alternative route, applying the theorems along an arbitrary sequence R_k → ∞, is covered by Remark (a) with constants a_n → 0. It suffices because each limsup and liminf as R → ∞ is attained along some sequence.
- Line 327 says that a finite, differentiable Ψ is lower semicontinuous and essentially smooth. This is correct: with domain ℝ, steepness holds vacuously.

This also settles my optional item 7. The corresponding "Limitations" bullet above no longer applies.

### R3. Other changes: no new errors
- **Theorem 2.3 and the boundedness of M (lines 184–192).** The clause M ≃ min(|λ|⁴, 1) is no longer in the statement; it is now a parenthetical remark, attributed to NS11 (after their Thm 1.1).
  - The new boundedness proof is correct. The function s ↦ s^{−3}e^{−x/s} peaks at s = x/3 with value 27e^{−3}x^{−3}, so the sum and the integral differ by at most 2·max = 54e^{−3}x^{−3}. The integral ∫_0^∞ s^{−3}e^{−x/s} ds equals x^{−2}. Hence M(λ) = π^{−1} + O(|λ|^{−2}).
  - Numerical check (explicit sum plus Hurwitz-zeta tail): |Σ_a a^{−3}e^{−x/a} − x^{−2}| is at most 0.185 times the stated bound for x ∈ [0.5, 3000], and M(λ) → 1/π.
  - Only sup M is used later (proof of Proposition 2.4, line 206), so dropping the ≃ clause leaves no gap.
- **Remark 2.9(b) (line 287).** "at least |j−k|_* − 1 of the arcs" is correct.
- **Endpoint α = ½ (line 117).** The new sentence is correct. Since φ(½) = 0, the normalisation is trivial, and by the CLT, Var n(R) ~ c_1R and Slutsky, P{|n(R) − R²| > δ√R} → P{|ξ| > δ/√c_1}. The point probabilities now use τ.
- **§5 Step 2 (line 530).** The error term ρ_R has been renamed ε_R, and no ρ_R remains. ε_R is local and subscripted, so it does not clash with the other uses of ε.
- **(P1)–(P3) (line 423).** (P3) is now proved first, and N ≥ L_0 + ℓ is derived from it before (P1) uses it. The original proof of (P1) said "as soon as N ≥ L_0 + ℓ" but never derived that condition. I rechecked each inequality: 2πR/L_0 ≥ N ≥ 2πR/(L_0+ℓ) − 1 ≥ πR/L_0 − 1 ≥ R/L_0; L ≥ L_0; 2πR/N < L_0 + ℓ + 1; ℓ ≤ 3Aρ.
- **Unchanged parts.** No theorem statement, hypothesis or constant changed: the abstract, Theorem 1.1, Corollary 1.2 and (1.4) are identical to the previous version.

### R4. Optional suggestion (does not affect correctness)
- **Line 117.** The endpoint sentence invokes "the central limit theorem" for n(R) without a citation. NS11's normality theorem needs h ∈ C_0^α with α > 0, which excludes the indicator of the disk. The CLT for n(R) is in [NS12], which is already in the bibliography; its arXiv abstract (1005.4113) says it proves "asymptotic normality of fluctuations of … the number of zeroes in measurable domains of large area". I suggest writing "by the central limit theorem \cite{NS12}".

### R5. Compilation of the revised version
- **Procedure.** `cp -r /workspace/paper/jlm-constants /tmp/paper_audit1_rev`; the `AUDIT_paper_*.md` files and `main.pdf` were removed from the copy unread. Then `latexmk -pdf -interaction=nonstopmode main.tex`.
- **Result.** Exit 0 after three pdflatex passes; 16 pages. No LaTeX or package warnings, no undefined references or citations, no overfull or underfull boxes.
- **Numbering.** All 39 `\label` numbers are identical to those of the pre-revision version.
- **Comparison.** `pdftotext` of the fresh PDF is identical to that of the committed `main.pdf`.
- **Metadata.** Author "Paata Ivanisvili", Title correct, Creator and Producer empty.
- **Company names.** The grep hits only the acknowledgment (line 587), which reads exactly "This work was done with Grok Bot and Cursor agents."
- **Directory.** The paper directory contains no build leftovers.
