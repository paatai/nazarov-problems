# Status — paper/haar-lp-two-weight

- Target: haar-lp-two-weight (catalogue P011-Q1; problem N004). The question is whether, for p ≠ 2, the list of conditions copied
  from the case p = 2 characterizes the uniform two-weight L^p estimate for the Haar multiplier family {T_σ} of Nazarov, Treil and
  Volberg, *The Bellman functions and two weight inequalities for Haar multipliers* (arXiv:math/9711209; J. Amer. Math. Soc. 12
  (1999)).
  - The question is quoted verbatim from `data/src/P011/main.tex`, lines 2430–2437 (§10 "Concluding remarks", item 1), p. 35 of the
    arXiv PDF). The next sentence, on the Cotlar–Sadosky approach (lines 2439–2440), is paraphrased.
  - The sentence of the published version (JAMS 12, p. 911) is quoted verbatim from the published full text; see References.
- Answer, with the scope of `targets/haar-lp-two-weight/AUDIT.md` (coordinator's conclusion, 04:58 PT): **YES for every 1 < p < ∞.**
  - 𝔑 ≈_p C_B1^{1/p} + C_B2^{1/p} + C_B3^{1/p′} + C_B4^{1/p} + C_B5^{1/p′}, with constants depending only on p.
  - Equivalently, the L^p Sawyer-type testing conditions (a_p) for the family suffice.
  - The copied list is read as fixed in `NOTE.md`: (b_p) with the Carleson conditions in square-function form (B2), (B3).
    Remark 1.4(iii) says that other ways of copying them are not considered.
  - The case p < 2 follows by duality.
  - The paper also states the result for sequences a bounded above and below (Remark 10.2; BEYOND, item 10). It says explicitly
    that nothing is claimed for sequences a that are unbounded or not bounded away from 0.
  - The abstract, §1.3 and §1.4 state this scope.
- **The hostile auditor recommended an independent expert reading before any public claim** (`audit_hostile_C.md`, final
  section; `AUDIT.md`, "Novelty" and the coordinator's conclusion). The result runs against the authors' 1997 expectation and the
  1999 sentence on p. 911.
- Paper: `main.tex` / `main.pdf`, **16 pp.** (amsart), titled "Two-weight L^p inequalities for the Haar multiplier family: the
  copied list suffices".
  - Author line "Curated by Paata Ivanisvili" (`\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with Creator and
    Producer empty.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
    `main.tex` md5 94153950ad0ffc69a6bacbca1f8d290d, `main.pdf` md5 9dd7f9abfee28b5d719eeb213a92062d.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection).
- Written from `targets/haar-lp-two-weight/`:
  - `NOTE.md` (statement, reading of the lists, literature);
  - `constructor_A.md` (Theorems A, B, C, the reduction; post-audit fixes);
  - `constructor_B.md` (M1: Theorems 1–3);
  - `constructor_C.md` (Lemma 1, M2, Theorem 4; only quoted, in Remark 8.4);
  - the audits `audit_hostile.md`, `audit_hostile_B.md`, `audit_hostile_C.md` (including the literature-conflict analysis);
  - the blind reconstructions `blind_reconstruction.md` (Theorems B, C), `blind_reconstruction_B.md` (M1) and
    `blind_reconstruction_C.md` (M2);
  - `AUDIT.md`.
- Choice of routes:
  - Theorems B and C follow the blind reconstruction, §§3–6, with the same constants. In Prop. 6.2 the factor √2 of the blind
    reconstruction is written as A_{p′}^{−1}; since A_{p′} ≥ 2^{−1/2}, this is the same bound or a smaller one.
  - M1 follows `blind_reconstruction_B.md` (Lemmas 1–5), with the same constant √p·Λ.
  - M2 follows `blind_reconstruction_C.md` (Lemmas A–D): maximal testing, the Carleson estimate with the potential
    ⟨v⟩^{1+2/p}⟨w⟩^{2−2/p}, and the bootstrap. It is shorter than constructor C's packing and Dubins route. Remark 8.4 mentions that
    route and quotes its bound (constructor C, Theorem 3) without proof.
- Not claimed:
  - the individual-multiplier problem;
  - general sequences a;
  - other ways of copying the Carleson conditions;
  - sharp constants.
  The first, second and fourth are among the open questions of §10. The third is set aside in Remark 1.4(iii).

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the verdicts recorded in `AUDIT.md`. "BEYOND" means beyond the verified
list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quotes: [NTV97] §10 item 1) (p. 35 of arXiv v1) and [NTV99] p. 911 | from the sources (p. 911 from the published full text) |
| §1.2, Remark 1.4 | (E_p) with finite truncations; (a_p) = (A1), (A2); (b_p) = (B1)–(B5), with r^μ_I = Δ_Iμ/⟨μ⟩_I in place of NOTE's p_I, q_I; Remark 1.4(i): including I = J changes constants by explicit amounts | reading as fixed in `NOTE.md`; Remark 1.4(i) verified (constructor A, Rem. 1.4, with the hostile fix C2) |
| Thm 1.1 (main) | 𝔑 ≈_p 𝒦 for all 1 < p < ∞, and 𝒦 ≈_p C_A1^{1/p} + C_A2^{1/p′} | VERIFIED (AUDIT.md: constructor C Theorem 4, hostile C VALID, built on Theorem C and M1, M2 VERIFIED); the explicit assembly constants in §9 are BEYOND (item 1) |
| Thm 1.2 (Theorem C) | For p > 2: 𝔑 ≈_p [w,v]_{p,p} + C_B2^{1/p} + C_B3^{1/p′} + C_B4^{1/p} + C_B5^{1/p′} + C_LT^{(p−2)/(2p)}; dual statement for p < 2 | VERIFIED (constructor A Thm C; hostile C5; blind reconstruction §6) |
| Thm 1.3(i) (M1) | [w,v]_{p,p} ≤ √p C_B1^{1/(2(p−1))} Λ^{(p−2)/(2(p−1))} ≤ √p Λ | VERIFIED (constructor B Thms 1–3; hostile B; blind B, same constant) |
| Thm 1.3(ii) (M2) | C_LT ≤ [2^{2/p}p(p−2)^{−2}((p²/(p−1))C_B1^{2/p} + (p+2)C_B1^{(p−2)/(p(p−1))}C_B5^{1/p′}Λ^{1/(p−1)})]^{p/(p−2)} | VERIFIED route (blind C, Theorem §6; hostile C for constructor C's Theorem 3). This closed form uses C_M ≤ Λ^{p′} (Lemma 7.1) directly, where blind C has the larger M_p^{1/p}: BEYOND (item 2, arithmetic) |
| §1.4 (a)–(e) | Relation to the literature | consistent with the literature-conflict analysis of `audit_hostile_C.md`; the reading of [NTV99] §4 in (a) (general positive a, whole-line testing) is BEYOND (item 11); the quotations in (b)–(e) were checked in the sources (References) |
| Remark 2.1 | Truncations: T^𝒜_σ = ½(T^{𝒜′}_{σ′} + T^{𝒜′}_{σ″}); suprema along exhausting sequences | BEYOND (item 3, elementary) |
| Lemma 2.2 | Duality identity; the swap (v,w,p) ↦ (w,v,p′) permutes the conditions | verified (used in the blind reconstruction for (A2) and p < 2) |
| §2.2, Thm 2.3 | Khintchine (optimal constants [Haa]), Burkholder (β_t = t* − 1, [Bu88, Thm 3.1]), Doob, Treil [Tr, Thm 2.1] | cited with hypotheses; Treil's statement checked in the arXiv text |
| Lemmas 3.1, 3.2 | Identities for disbalanced Haar functions; four-term splitting; duality Σ_3 ↔ Σ_2^* | verified (blind §3); also checked numerically (`code/`) |
| Lemma 4.1 | Burkholder's inequality for disbalanced Haar sums; ‖(Σ|d^μ_I f|²)^{1/2}‖ ≤ 2β_t‖f‖ | verified (blind Lemma 4.1) |
| Lemma 4.2 | (a) ℛ-boundedness of Haar projections; (b) [w,v]_{p,p} ≤ 2(B_p/A_p)𝔑; (c) C_B1 ≤ [w,v]^p; for p = 2, [w,v]_{2,2} ≤ C_B1^{1/2} | (a)–(c) first part verified (blind §6); the p = 2 clause BEYOND (item 4) |
| Lemma 4.3 | Quadratic embedding for t ≤ 2, constant 2^{1+1/t} t′ A^{1/t} | verified (blind, Σ_3 step, same constant); the written grouping by π(I) is new wording |
| Lemma 4.4 | Necessity of a Carleson condition, constant t/(t − q) | verified (blind, lower bound for C_LT) |
| Lemma 4.5 | Σ_4 and the paraproduct bound via Treil's theorem (K_0, K_par) | verified (blind §6) |
| Thm 5.1, Props. 5.2–5.3 | The copied lists coincide, with C_B1 ≤ 2^p min(C_A1, C_A2^{p−1}), C_B2 ≤ (2/A_p)^p C_A1, C_B4^{1/p} ≤ 4(C_A1^{1/p} + β_pC_B2^{1/p}), and conversely C_A1^{1/p} ≤ C_B1^{1/p} + β_pC_B2^{1/p} + ¼C_B4^{1/p}; duals | VERIFIED (constructor A Thm B; hostile C3; blind §5, same constants) |
| Prop. 6.1 | Upper bound (6.1) for p > 2 | verified (blind (6.1)); the p = 2 clause BEYOND (item 4) |
| Prop. 6.2 | Lower bounds, K_1, K_2, C_LT^{(p−2)/(2p)} ≤ (p/(4(p−2)))^{1/2}K_2𝔑 | verified (blind §6, with √2 in place of A_{p′}^{−1}) |
| Remark 6.3 | Σ_1 via the two-weight Stein inequality [Vu17, Lemma 3.2], [St]; [Vu17, Lemma 3.1] | citations, checked in the arXiv TeX of [Vu17] (item 12) |
| Lemma 7.1 | Maximal testing C_M ≤ Λ_p^{p′}, all 1 < p < ∞ | p > 2 verified (blind B Lemma 5; blind C Lemma A; constructor C Prop. 2.1 with fix F1); 1 < p ≤ 2 BEYOND (item 5, same proof) |
| Lemmas 7.2–7.4, proof of Thm 1.3(i) | Finite Carleson embedding; Sawyer-type theorem for maximal operators (constant 2t′); L^{p/2}-duality; C_MT ≤ C_B1^{p/((p−1)(p−2))} C_M | verified (blind B Lemmas 1–4) in the case λ_Q = ⟨w⟩_Q, t = s; general λ, t BEYOND (item 6) |
| Remark 7.5 | (b_p) ⇒ ‖M(gv)‖_{L^{p′}(w)} ≤ 2pΛ_p‖g‖_{L^{p′}(v)} for all p | BEYOND (item 6). The hostile-checked Cor. 2.2 of constructor B derives a maximal bound from (E_p), not from (b_p) |
| Lemmas 8.1–8.3 | Two-variable inequality with c_1, c_2; Carleson estimate with Φ_I = V_I^{1+2/p}W_I^{2−2/p}; bootstrap C_LT ≤ ((s/4)K_Φ)^s | verified (blind C Lemmas B, C, D, same constants); also checked numerically |
| Remark 8.4 | The second route (coronas, packing, Dubins) and its bound C_LT ≤ c(p)C_B1^{2/(p−2)}(1 + κ)^{9/8} | quoted from constructor C Thm 3 (hostile C VALID); not reproduced (item 9) |
| §9 | Assembly: lower bound, K_3, γ_p, the upper bound for p > 2, the case p = 2, duality for p < 2 | VERIFIED in substance (constructor C Thm 4; hostile C); explicit constants BEYOND (items 1, 4) |
| Remark 10.1 | Whole-line testing is equivalent | BEYOND (item 7, immediate from Thm 1.1; compare hostile audit A's addition) |
| Remark 10.2 | Bounded sequences a: c𝔑 ≤ 𝔑^a ≤ C𝔑 by convexity; the Sawyer-type theorem for {T_0(σa)} | BEYOND (item 10) |
| Remark 10.3 | Which conditions are used where; the growth of C(p) as p ↓ 2 | BEYOND (item 8, descriptive) |
| §10 questions | Constants; general a; other families; individual multipliers; independence of (B1)–(B5) | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. §9 (assembly):
   - K_3 = C_B1^{1/p} + C_B3^{1/p′} + C_B5^{1/p′}, Λ ≤ p(p−1)K_3 and [w,v]_{p,p} ≤ p^{3/2}(p−1)K_3;
   - the homogeneity count (p−2)/(p−1) + 1 + 1/(p−1) = 2;
   - C_LT^{(p−2)/(2p)} ≤ γ_pK_3 with γ_p = [2^{2/p}p(p−2)^{−2}(p²/(p−1) + (p+2)(p(p−1))^{1/(p−1)})]^{1/2};
   - the final explicit bound 𝔑 ≤ C(p)𝒦;
   - the explicit lower bound C_A1^{1/p} + C_A2^{1/p′} ≤ max(2, β_p)𝒦.
2. Thm 1.3(ii) in the closed form with Λ^{1/(p−1)}. It combines Lemmas 7.1, 8.2 and 8.3 using C_M ≤ Λ^{p′}, where blind C has
   M_p^{1/p} ≥ Λ^{p′/p}.
3. Remark 2.1: the averaging identity for truncations, and the equality of 𝔑 with the norm of untruncated operators when the
   limits exist.
4. The direct quantitative p = 2 case. This consists of:
   - Lemma 4.2(c), second part: [w,v]_{2,2} ≤ C_B1^{1/2};
   - the p = 2 clause of Prop. 6.1, with Σ_2 bounded by 4√2C_B2^{1/2} via Lemma 4.3;
   - the resulting bound 𝔑 ≤ 4C_B1^{1/2} + 4√2C_B2^{1/2} + 4√2C_B3^{1/2} + ¼C_Tr(2)max(C_B4^{1/2}, C_B5^{1/2}) in §9.
   The p = 2 theorem itself is [NTV97, Theorems 0.1–0.3].
5. Lemma 7.1 for 1 < p ≤ 2. The proof is the same as for p > 2: Doob's constant (p′)′ = p and Burkholder's constant β_{p′} = β_p.
6. Lemma 7.3 for general λ and t, and Remark 7.5: (b_p) implies the two-weight dyadic maximal inequality with constant 2pΛ_p for
   every 1 < p < ∞, and its swapped form.
7. Remark 10.1: whole-line testing, as in [NTV99], is equivalent to (E_p).
8. Remark 10.3: (B2) and (B4) enter the upper bound for p > 2 only through Lemma 4.5. The constant C(p) of the proof is
   unbounded as p ↓ 2, because γ_p is of order (p−2)^{−1}.
9. Remark 8.4. It quotes constructor C's Theorem 3, C_LT ≤ c_1(p)C_B1^{2/(p−2)}(1 + κ)^{9/8} with κ = C_M/C_B1^{1/(p−1)} (hostile C
   VALID), and describes that route in one sentence. The description should be checked against `constructor_C.md`, §§1–3.
10. Remark 10.2 (bounded sequences a), by convex combinations of sign vectors:
    - c𝔑 ≤ 𝔑^a ≤ C𝔑, and the analogous bounds for C^a_A1, C^a_A2;
    - hence the L^p Sawyer-type theorem for {T_0(σa)}_σ when 0 < inf a ≤ sup a < ∞, with constants depending on p and
      sup a / inf a.
11. The literature reading in §1.4(a), checked against the published full text of [NTV99], not against a file in the repository:
    - The Sawyer-type theorem of [NTV99, §4], called there the main result, is stated for T_0(σa) with an arbitrary fixed positive
      sequence a and whole-line testing.
    - Hence Theorem 1.1 contradicts the p. 911 sentence only if that sentence refers to the family {T_σ} (or to sequences bounded
      above and below).
    - The authors of [NTV99] state there that they cannot decide the individual case T_0(a) and expect a negative answer.
    - [NTV08] later proved the individual case at p = 2.
    `NOTE.md` and `audit_hostile_C.md` read the sentence literally as being about the family. The paper gives both readings
    neutrally.
12. Remark 6.3 and §1.4(e), citations to [Vu17]:
    - Lemma 3.2 (two-weight Stein inequality ⟺ quadratic A_p);
    - Lemma 3.1 ([σ,w]_{p,q} ≈ [w,σ]_{q′,p′});
    - Theorem 4.1 (square function);
    - Theorem 5.1 (under the quadratic A condition, ℛ-boundedness of a family of shifts ⟺ quadratic testing).
    All numbering is that of arXiv:1504.05759.

## References
Nineteen items. Theorem, lemma and section numbers of [LT], [Tr], [Vu16] and [Vu17] refer to their arXiv versions; the paper
says so in §1.5.

Checked against sources kept in /tmp (arXiv TeX or text, not in the repository), or in `data/src/`:
- [NTV97] (`data/src/P011/main.tex`): the quote (lines 2430–2437), the Cotlar–Sadosky sentence, and Theorems 0.1–0.3.
- [NTV99]: the p. 911 sentence and the §4 statement (family T_0(σa), arbitrary positive a, whole-line testing; the individual
  case left open).
  - Checked in the published full text, obtained through a web search and read in a scratch file outside the repository.
  - A direct download of the publisher's PDF was refused, so the PDF was not inspected.
- [ALSU] (arXiv:2301.10046 TeX):
  - Remark 2 relays [NTV99, p. 911] and Nazarov's unpublished note, "for general Haar multipliers";
  - the preceding remark and the construction: two-tailed A_p, both testing conditions, unboundedness derived from the failure of
    the quadratic Muckenhoupt condition of [HV].
- [Vu16] (arXiv:1412.2127 TeX): the quotation in §1 (line 95), and the remark in §4 ("Well localized operators") on the quantitative
  consequence for individual multipliers T^μ.
- [Vu17] (arXiv:1504.05759 TeX):
  - §3, Lemmas 3.1–3.2;
  - Theorem 4.1 (characterization, square function);
  - Theorem 5.1 (assumes the quadratic A_{p,q} condition; ℛ-boundedness ⟺ quadratic testing);
  - Theorem 1.1 in the introduction.
- [LT] (arXiv:1507.05570 TeX): Theorem 1.8 (p ≤ 2), Theorem 1.9 (p > 2, adjoint testing), and the §3 counterexample (triadic;
  Lebesgue measure against the Cantor measure; free symbol).
- [Tr] (arXiv:1201.1455 text): Theorem 2.1, with the local testing conditions as stated in Theorem 2.3.

Bibliographic data checked on Crossref:
- [ALSU] J. Anal. Math. 156 (2025), no. 1, 27–33, with four authors (Alexis, Luna-Garcia, Sawyer, Uriarte-Tuero). `NOTE.md` and
  `problem.tex` list three authors ("AST").
- [Ha] Israel J. Math. 219 (2017), no. 1, 71–114, with the published title "Two-weight inequality for operator-valued positive
  dyadic operators by parallel stopping cubes".
- [HV] Mathematika 64 (2018), no. 1, 284–302.
- [LT] J. Funct. Anal. 275 (2018), no. 1, 45–72.
- [NTV99] JAMS 12 (1999), no. 4, 909–928.
- [NTV08] Math. Res. Lett. 15 (2008), no. 3, 583–597.
- [Sa] Studia Math. 75 (1982), no. 1, 1–11.
- [Tr] Abel Symposia 9, pp. 185–195 (Crossref dates it 2014; cited as Springer, 2015).
- [Vu16] J. Fourier Anal. Appl. 22 (2016), no. 5, 1059–1075.
- [Vu17] Studia Math. 237 (2017), no. 1, 25–56.
- [Du] Illinois J. Math. 6 (1962), no. 2. Pages 226–241 as in `audit_hostile_B.md`; Crossref lists no pages.

Other references:
- [CS]: title "On some L^p versions of the Helson–Szegő theorem" and data checked in published reference lists (MR 730075).
  `problem.tex` has "version".
- [LSU] arXiv:0911.3437: preprint, as listed on arXiv.
- [Bu88] Theorem 3.1 (constant q* − 1) as cited in `blind_reconstruction_B.md`; not re-inspected.
- [Bu66], [Haa], [Do], [St]: standard data, not re-inspected. [Do] and [St] are cited without a location.

## Reproducibility (`code/`)
`code/check_lemmas.py` (numpy, single-threaded, about 4 s; 22 KB) writes `code/check_lemmas.txt`: **20 checks, all pass**.

The computations are exact on finite dyadic trees: random positive weights are constant on the cells of length 2^{−L} of [0,1),
with L = 5, 7, 8 or 9 depending on the check. Five weight families are used: two log-normal families, a spiky family, power weights and a multiscale
family. All checked statements are local, so they are tested with their local constants. The checks are:
- identity (1.1), Lemma 3.1 (a)–(d) and Lemma 3.2 (i), (ii): relative errors ≤ 2·10⁻¹²;
- Lemmas 4.1, 4.3 and 4.4 (the latter in the form proved, with the proof's test function);
- Theorem 5.1 (i)–(iv) for one interval J with its ancestor, maximizing over all 2^16 sign patterns, for both the original and the
  swapped problem;
- Lemma 7.1 for every J, for 1 < p < ∞ including p ≤ 2. The ratio 1 is attained at single cells, where the bound is an equality.
- Lemmas 8.2 and 8.3 and Theorem 1.3(ii) (maximal ratios 0.20, 0.85, 0.11);
- Lemma 8.1 on a grid, for ten values of p;
- the constant and exponent identities of Sections 7–9.

The quadratic A_p constant is not computed: it is a supremum over sequences.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 4ba25128…, main.pdf md5 427405a6…,
16 pp.).
- Every required change of both audits is applied (audit 1 R1, R2; audit 2 R1–R4), and the optional ones except audit 1 O6, O7; the
  re-reviews' remaining optional style notes were not applied.
- The hostile audit's recommendation of an independent expert reading before any public claim still applies (the result runs against the
  authors' 1997 expectation and the 1999 sentence on p. 911).
- Current files: `main.tex` md5 4ba251285e303b0e294b368172d04d6a, `main.pdf` md5 427405a6f1a2b0f6c857443b26f1221b (16 pp.).

## Audits
- 2026-12-07 05:43 PT: paper audit 1 (bc-0911650e…) and paper audit 2 (bc-bccce590…) launched (time box ~3 h). Blind checks of the statements
  beyond the verified list, derived before reading the paper's proofs: audit 1 items 1–6; audit 2 items 7–12.
- 2026-12-07 06:14 PT: paper audit 1 (bc-0911650e…, `AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS.** Items 1–6 all VALID by independent
  derivation (closed form of Thm 1.3(ii) agrees numerically to 4·10⁻¹⁵; Remark 2.1 with an optional wording fix); core proofs match the verified
  arguments, constants right; `check_lemmas.py` reproduces the committed output (20/20); wording neutral; all quotations and theorem numbers
  check out, including the published [NTV99] sentence; clean build. Required R1 (l. 765: drop the leading "The" from the [NTV97] title), R2
  (l. 66: unmatched parenthesis); optional O1–O7.
- 2026-12-07 06:16 PT: paper audit 2 (bc-bccce590…, `AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS.** Items 7–12 all VALID (item 9 matches
  `constructor_C.md` §§1–3; item 11 checked against the published [NTV99] text); §§3–9 and constants correct; code reproduces; own checks in
  `code_audit2/` pass; clean build. Required R1, R2 (swapped I₋/I₊ labels in the proofs of Lemmas 7.1 and 8.2; R1 is hostile C's fix F1, which had
  not reached the paper), R3 (abstract: "two estimates, new as far as we can tell,"), R4 (= audit 1 R1); optional O1–O6. The hostile audit's
  recommendation of an independent expert reading before any public claim still applies.
- 2026-12-07 06:16 PT: revision round 1 applied by the coordinator (all required changes; optional changes except audit 1 O6, O7); see `REVISIONS.md`.
  Re-reviews by both auditors launched.
- 2026-12-07 06:20 PT: re-review by paper audit 2 (round 1): **PASS** (all 17 changed lines checked; Remark 10.2 bound verified; audit 1's changes
  correct; clean build; PDF matches source). Three optional wording fixes (l. 171 repeated "write", l. 722 repeated "reported", l. 106 name
  the conditions) held back unless another revision round is needed. Waiting for audit 1's re-review.
- 2026-12-07 06:21 PT: re-review by paper audit 1 (round 1): **PASS** (its R1, R2, O1–O5 applied; sign corrections in Lemmas 7.1 and 8.2 correct under
  Δ_I f = ⟨f⟩_{I₋} − ⟨f⟩_{I₊} and consistent with the rest of each proof; the new [NTV99] quotation verbatim; clean build). Paper marked FINAL.

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 16bbf9f916ffb76467b77a323a3249d1 (before: 4ba251285e303b0e294b368172d04d6a), `main.pdf` 16 pages, md5 7ccac35dd6bca0f572e15855c4dd7b5d (before: 427405a6f1a2b0f6c857443b26f1221b); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
