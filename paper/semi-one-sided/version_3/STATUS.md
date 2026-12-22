Curated by Paata Ivanisvili

# Status — paper/semi-one-sided, version 3

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *On the logarithmic factor in Nazarov's semi-one-sided uniqueness theorem*; 24 pages, 16 references. Final version: 00:13 PT, 22 December 2026.
- Problem N134; the question stays open. Targets: `semi-one-sided` (versions 1 and 2) and `semi-one-sided-2` (new in version 3).
- Basis: version 2 (`main.tex` md5 `5082bc3013f94738230855b9a402ee97`, 21 pp., commit 97a8c8df), which had passed two paper audits.
  All changes are listed in `REVISIONS.md`, sections "Version 3, final" and "Version 3 (draft 1 …)".

| File | md5 |
|---|---|
| `main.tex` | 98609c2c1706de8f09e42bdac34c0dfc |
| `main.pdf` (24 pages) | ea98f50d60bf360b84c1c99f697e2b2f |
| `AUDIT_paper_1_v3.md` (fatal 0, major 0, minor 7) | c3e0ee0f2150801c6c30282bb55da90b |
| `AUDIT_paper_2_v3.md` (fatal 0, major 0, minor 7) | b0ce8e8915386069fbb4b338479a62c6 |
| `main.tex`, draft 1 of version 3 (read by both auditors) | 47ea70094b498a3a327ee1ddcc85a447 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or
underfull boxes; auxiliary files removed. The md5 of the PDF changes with every build. No git command that writes was run.

## Fixes of the two paper audits
All 14 points are applied (F1–F7 of audit 1, 1–7 of audit 2). They change sentences around the results; no theorem, lemma, constant or proof changed.
Wrong in draft 1, but not used in any proof: "no index is exceptional" in Remark 10.2; the claim, after Theorem G, that Remark 10.2 gives a better exponent
for every |F| > ½; "all results" in Section 2.5; and the lists of open cases in Sections 9.4 and 11, which overlooked Remark 10.3.

Where both audits treat the same point:
- F2 and 2 (exponent for |F| > ½): text of audit 2, "part (ii) and Remark 10.2". It is true for every ν > ½, since ν^(J_ν+3)/4 > 1/64.
- F1 and 1 (Remark 10.2): text of audit 1. The remark is better than Theorem G for ν ≥ 0.518, not for ν close to ½.
- F6 and 4 (Kozma–Olevskii, fast increasing Q): place of audit 1, after the quotation, as in the source.
- F3 and 6 (Section 9.4): "in general" from audit 1, because "all other heads" would say too much. F4 and 6 (Section 11, question (1)): both texts.

**Deviations from the audits:** none in content. F7 (Remark 10.4(d)) rests on a computation; the text now says so and gives the range j ≤ 45259. The script
is `code/check_remark_10_4d.py`.

**Reading by the merger** (neither the writer nor an auditor; 22 December 2026): Section 10, Proposition 8.1(c), Lemmas 2.2(b) and 2.6 and all new
sentences line by line, no error found; the rest of the paper once. Recomputed: both counterexamples to the false sentence in Remark 10.2, the comparison
of the exponents, and the statement in Remark 10.4(d). The quotation from Kozma and Olevskii was compared with arXiv:1202.5538, end of § 4.

## New in version 3
1. **Theorem G** (Section 1.3; proof in Section 10): Statement (L\*) holds for every F when the distances k_1 < … < k_n of the head from N satisfy
   gcd(k_{j+1},…,k_n) ∤ k_j for all j < n; |ĥ(N)| ≤ 4n^{1/8}ρ^{1/64} for |F| ≥ ½, and a bound with positive exponent for |F| ≥ ν, every ν > 0. The
   lacunary head {N − 2^j} is included.
2. **Proposition 8.1(c)**: for Problem Q it is enough to know (L\*) for |F| ≥ ν with one fixed ν < 1; constant 4 log C/((1−ν)ϑ), so 8 log C/ϑ for
   (L\*) itself (was 32 log C/ϑ) and 16A for (L\*_A) (was 64A).
3. Corrected sentences: the lacunary head is no longer called open or "the first open case" (Sections 1.3, 1.4, 8, 9.4, 11).
4. Credits: Kozma and Olevskii (2013), end of § 4, for the device of Theorem G and for the question on Privalov spectra; Nakazi (1984) for full blocks.
5. The acknowledgment is the sentence prescribed for new versions.

## Statements: source and checks
| Statement | Source | Checks |
|---|---|---|
| Theorem G(i) | Theorem R: `audit_hostile_A.md` § 3, second proof `blind_reconstruction_B.md` § 4 | blind reconstruction of level 1 VALID (constant 3); two readings of the auditor's proof (`AUDIT.md`; `second_look_printed_proofs.md`) |
| Theorem G(ii) | `blind_reconstruction_B.md` § 5 (the "Addition"); `audit_hostile_A.md` § 3, note (a) | proved there with 5(1+√2)^J √n instead of 6(1+√2)^J (n/ν)^{1/2}, same exponent; read by the auditor: VALID |
| Lemma 10.1 | Lemma 2.1 of `constructor_A.md` | audit and blind reconstruction A |
| Remark 10.2 | Theorem 1, Corollary 1 | audit and blind reconstruction A; √n instead of n: blind reconstruction A § 9, second look § 5 |
| Remark 10.3 | Theorem 2 | audit and blind reconstruction A |
| Remark 10.4(a), (b) | `constructor_A.md` § 5; `audit_hostile_A.md` § 3, note (b); `blind_reconstruction_B.md` § 6 | elementary; proof in the text |
| Remark 10.4(c), (d) | `audit_hostile_A.md` § 4; second look, C1 | (c) is an assessment, not a theorem; (d) has its proof in the text, except the statement on the divisors m ≤ 3000: computations of audit 1 and of the merger (added in the final version) |
| Proposition 8.1(c) | Theorem 4 with the constant 4 log C/(δϑ) | blind reconstruction A § 7 (own proof with 4), audit (proof with 16; the proof with 4 read line by line) |

## Deviations from the reports (checked by both paper audits)
- **Proof of Theorem G.** The printed proof takes the averaging identity of the auditor's proof and counts the exceptional indices by the ratio
  u_{j−1}/u_j > 3/2, as reconstruction B does. This gives both parts with one proof and the logarithmic number J_ν of exceptional indices. The same
  combination is described and checked in `second_look_printed_proofs.md`, § 5. The constant in (ii) comes from this proof.
- **Proof of Proposition 8.1(c).** The argument is that of Theorem 4, but it is written with the paper's own Lemma 2.6, applied with a/(2(1−ν)) in place
  of a. For this, Lemma 2.2(b) and Lemma 2.6 now say |{g ≠ 0}| ≤ ω|E| and |F| ≥ 1 − ω|E| (before: ≤ ωa and ≥ ½); their proofs give this without change.
- Not in the paper: Theorem 3 of `constructor_A.md` (a combination of Remarks 10.2 and 10.3), and note (c) of the audit (partly structured heads; one
  check only).
- The conditional remark on N096/N088 (number of nodal components of random spherical harmonics) is not in the paper: it has no connection with
  Problem Q, with (L\*) or with the methods used here.
- The abstract lost three subordinate clauses and has 1912 characters.

## Points that a referee should check first
1. Section 10, Step 2: the lower bound 4u_j − 2u_{j−1} for the mean value, also when k_j ≡ −k_j (mod D_j).
2. Step 3: the number of exceptional indices and the choice of t.
3. Step 4: the order in which the exceptional terms are removed, and the case σ_r ≥ 1.
4. Proposition 8.1(c): Lemma 2.6 with a'_k > a_k = the bound for |E_k|, the parameters u, u_3, and the constant.
5. The sentences on what is open (Sections 1.3, 1.6, 9.4, 11) and Remark 10.4(d).
6. The quotation from Kozma and Olevskii (Section 1.5; arXiv:1202.5538, end of § 4) and the parenthesis on Nakazi in Section 8 (his formula as quoted
   in the introduction of arXiv:0708.3895, index sets S_n).

## Checks by computer
The proofs do not use them. One sentence of Remark 10.4(d) states the result of a computation: `code/check_remark_10_4d.py` (exact integers, standard library,
about 5 s; output `code/check_remark_10_4d_output.txt`). The other scripts are evidence only.
`code/check_v3.py` (standard library, about 2 s; output `code/check_v3_output.txt`, 20 of 20): the averages of Step 2 and the exceptional indices on 700
pairs (head, F) with exact rational measures, all constants of Section 10, the examples of Remark 10.4, the constants of Proposition 8.1(c).
`check_constants.py` and `check_v2.py` belong to versions 1 and 2 and are unchanged.

## Sources (md5)
`targets/semi-one-sided-2/`: `constructor_A.md` 40d92649e39f8bca42c3e9e06848db0a; `audit_hostile_A.md` 5de899da1c5ae6290a73a77e482b6029;
`blind_reconstruction_A.md` b9c34a06607cd52322ac0d8f7bb3ae92; `blind_reconstruction_B.md` ba903a9d2b90a6291e7013f539a21ab9;
`second_look_printed_proofs.md` 5f12d933ac49a0539cf97e583d5987be. New references: [KzO] and [Nk], bibliographic data checked on Crossref and arXiv.

## Optional additions, correct, but not in the paper
The rules for merging exclude optional additions, unless the task asks for them. Both have complete proofs and can be added at the end of Section 10.
1. **Privalov spectra** (`code_audit2_v3/optional_privalov.diff`; second version in `code_audit1_v3/optional_addition.diff`). Let k_1 < k_2 < … and
   D_j = gcd(k_{j+1}, k_{j+2}, …). If D_j ∤ k_j for all large j, then {−k_j} ∪ {0, 1, 2, …} is a Privalov spectrum. This extends the example {−2^n} of Kozma
   and Olevskii and is a partial answer to their question. Found by the writer for f ∈ L²; proved for convergent series by both auditors independently;
   read by the merger: correct.
2. **A few violations of (10.1)** (`code_audit1_v3/optional_addition.diff`). Theorem G(ii) holds for every head with J_ν + r in place of J_ν, where r is the
   number of indices j < n with D_j | k_j. Proved by audit 1; read by the merger: correct.

---

# Record of versions 1 and 2 (unchanged; `main.tex` and `main.pdf` in it mean the files of those versions)

# Status — paper/semi-one-sided

`main.tex` and `main.pdf` are now **version 2** (21 pp.); see the part "Version 2" at the end of this file. Everything before that
part is the unchanged record of version 1 (FINAL, 16 pp.).

- Target: semi-one-sided (P005-Q5; problem N134). The question is whether the factor log ab in Nazarov's semi-one-sided uniqueness
  theorem can be removed, i.e. whether e^{Cab} suffices. Source: F. L. Nazarov, *Local estimates of exponential polynomials and their
  applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5
  (1994), no. 4, 663–717. Theorem 2.4 has the rate e^{97ab log ab}, and Nazarov remarks that 97 can be replaced by 1 + ε, "but this is
  of no value because even the logarithmic factor might have been superfluous".
  - Theorem 2.4 and the remark are quoted verbatim in §1.1 from `data/pdf/arch_paper.tex`, lines 2339–2365 (end of §2.3), the
    location given in `targets/semi-one-sided/NOTE.md` §1. This file is the author's English AMS-TeX file dated 28 December 1992,
    identical to the archived copy cited in the bibliography.
  - §1.1 also explains that "\S4", "\S5" in the quote are §2.4, §2.5, and that "Theorem 2.3" is printed as Corollary 2.3.
  - Question Q5 is stated as Problem Q in §1.2, in terms of α_f(a) and β_f(b).
- Answer, with the scope of `targets/semi-one-sided/AUDIT.md`: **PARTIAL. Q5 is open.** It is reduced to the missing lemma (L\*),
  which is stated for n ≥ 1.
  - The logarithm is removed when the far part of f̂ on ℝ₋ is controlled by its actual L² tail, and for decreasing pointwise majorants
    (Theorem A, Corollaries A.1–A.2, C > 48 log 2). This is of low novelty.
  - The logarithm is removed for boundedly many η-adic scales (Theorem C, Corollary D.2), and replaced by log log ab when the spectrum
    stays polynomially close to the origin (Corollary D.1, C₀ > 1600).
  - Theorem 2.4 holds with every C > 64 (Corollary B.1). C > π is necessary (Proposition 1.1). (L\*) implies Q5 (Proposition 8.1).
  - The abstract ("this paper gives a partial answer"), §1.6 ("We do not answer Problem Q") and §9 all say this.
- Paper: `main.tex` / `main.pdf`, revision 1, **16 pp.**, titled "On the logarithmic factor in Nazarov's semi-one-sided uniqueness
  theorem".
  - md5 (revision 1): `main.tex` df86c0547260a22048075401f5919e22; `main.pdf` 7057deef818de5d876541f81bdec5947.
  - Audited version (first draft): `main.tex` 284332af827ab2a2163b243e764045f0; `main.pdf` 35274c98e2709d6482f6c3ecb97c709f; 16 pp.
    The changes are listed in `REVISIONS.md`.
  - Structure:
    - §1 Introduction: the question with the verbatim quote; reformulation and Problem Q; results; where the logarithm comes from;
      known results and credit; scope and organization.
    - §2 Preliminaries: notation and H² facts; rearrangements; random periodization; two disc estimates; the reduction lemma.
    - §3 The Gaussian threshold. §4 The near window: Theorem A. §5 Nazarov's step and the far part: Theorem B.
    - §6 One far scale: Theorem C, with the Euler-operator lemma. §7 Several scales: Theorem D. §8 The missing lemma.
    - §9 Summary and open questions; Acknowledgments; 11 references.
  - Author line is exactly "Curated by Paata Ivanisvili" (amsart, `\author{\NoCaseChange{...}}`), with no affiliation, address or
    email. PDF Author is "Curated by Paata Ivanisvili" (checked with `pdfinfo`), with Creator and Producer empty. hyperref is loaded
    with `hidelinks,hypertexnames=false`, and the preamble follows `paper/zygmund-exponent/main.tex`.
  - Revision 1 was built with three pdflatex passes (in /tmp; the PDF was copied): no warnings, no undefined references, no over- or
    underfull boxes. No auxiliary files are in the directory.
  - The only mention of companies or software agents is the required last line before the bibliography, unchanged in revision 1
    (checked by grep over `main.tex`, `STATUS.md`, `REVISIONS.md` and `code/`).
- Written from `targets/semi-one-sided/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`)
  and the source `data/pdf/arch_paper.tex`.
  - All nine hostile-audit fixes are built in:
    1. (L\*) is stated for n ≥ 1, with the remark that n = 0 fails (N = 0, h ≡ 1, |F| = ½, ρ = 2^{−1/2}; F and ρ named in
       revision 1, optional 1-P2). In Proposition 8.1(c) the case of an empty head (s = 0) is covered by applying (L\*) with
       n = max(s, 1); this is allowed because (L\*) asks for at most n nonzero coefficients. The audit suggested Proposition 3.0 or
       Jensen instead; both routes work (see item 9 of the list below).
    2. Lemma 5.1(ii) (constructor Lemma 4.0(ii)) uses the identity log(μ_N/2) = log(1 − t/2) + (1/t − 1) log(1 − t) =
       −1 + Σ_{j≥2} t^j(1/(j(j+1)) − 1/(j2^j)), with t = 2/(N + 1). The case N = 1 (μ₁ = 1) is treated separately.
    3. Propositions 4.1, 5.3 and 6.3 and Theorem D (constructor Propositions 3.0, 4.2, 5.2 and Theorem D) hold for every δ at or
       above the defining quantity, up to ½ (for Proposition 5.3: 0 < δ ≤ 1/20, since its bound contains log(1/δ); δ > 0 added in
       revision 1, 1-M1a). The reduction Lemma 2.6 is stated this way. In Propositions 4.1, 6.3 and Theorem D the case δ = 0 follows
       because the bounds tend to 0 as δ → 0 (paragraph after Lemma 2.6, reworded in revision 1, 1-M1b).
    4. Remark 8.4 (the 1/n! counterexample) uses the limit (C(1 + ½ log N))^{N−1}/(N − 1)! → 0, for every fixed C.
    5. The constructor's §8 numerics are not reproduced. The paper makes no numerical claim about the head problem, so the wording fix
       about lacunary values, and the caveat that (L\*_A) needs A > π, are not needed.
    6. Corollary D.1: the number of occupied scales is at most ⌊K log₂(a_kb_k)⌋ + 1. The window moves with λ ≥ 0, so the +2 of the
       audit is not needed. With 49 the loss is (98 + o(1)) ab log log ab, so the threshold is 1568. The statement says C₀ > 1600, and
       the line after the proof says that every C₀ > 1568 works.
    7. Corollary D.2: the far measure after modulation is at most b_k, and the proof uses this.
    8. The (L\*\*) discussion is not included in the paper, so the fix with n′ is not needed.
    9. The paper has no general "Lemma 1.4". Each proof does its own final arithmetic with its own rate (Theorems A, B, C,
       Corollaries B.1, D.1, D.2, Propositions 4.3, 5.4, 8.1(c)), so the e^{ω_k} version is covered.
  - Exposition change: in Theorem C with λ < 0 the argument reads "x < −Λ′ − |λ| ≤ −2|λ|/η, hence ηT_k > 2|λ|". The constructor's
    sentence has the same conclusion but is garbled.
  - Literature tags as in `AUDIT.md` and `audit_hostile.md`:
    - Theorem A and Corollaries A.1–A.2: new as stated but of LOW novelty. §1.5 credits the classical pointwise one-sided results:
      Morgan's part (B), with Nazarov's remark that the constant is sharp also when f decreases on both sides; Dzhrbashyan's
      theorems, via [Hv, §2.2]; and Demange [De, §1.6].
    - Corollary B.1 only makes Nazarov's constant explicit and smaller.
    - Lemma 6.1 and Theorems C, D with Corollaries D.1, D.2 are new as far as we can tell. §1.5 credits annihilation by polynomials as
      classical, and cites Nazarov's ∏(· − λ_j) in the introduction to Ch. 3 (lines 2934–2945).
    - §1.5 says that no published improvement of the logarithm is known to us. An unrefereed 2026 preprint mentioned in the hostile
      audit is not cited.
- Not claimed:
  - the hostile auditor's π² sketch. After Proposition 4.3 the paper says only that the best constant in Theorem A lies in [π, 32]
    and that another method may give a better constant;
  - the blind file's Lemmas E and M (multi-scale, C₀ > 16 in Corollary D.1). Remark 7.3 says only that "a different multi-scale
    argument may give Corollary D.1 with a constant of order 16, but we do not claim this here";
  - the blind file's 8 log C/ϑ in place of 32 log C/ϑ (P5). It is not included; Proposition 8.1(c) has 32 log C/ϑ;
  - the constructor's numerics (§8 of `constructor_A.md`) and the (L\*\*) statement;
  - the heuristic at the end of §8, which is labelled "not a proof".

## Contents and status of the results
Numbering is as in the compiled paper; constructor numbering is from `constructor_A.md`. "Verified" refers to `AUDIT.md`. "BEYOND"
means beyond the verified list; both paper audits checked every BEYOND item (`AUDIT_paper_1.md` §3, `AUDIT_paper_2.md` §3).

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote (Theorem 2.4 and remark, l. 2339–2365); definition of majorizing in distribution (l. 2100–2111); Corollary 2.3 with e^{−66ab}/130 (l. 2116–2127) | from the source |
| §1.2 | α_f, β_f; Problem Q; no uniform inequality: an outer function in H²(ℂ₊) with \|f\| = 1 on [−a/2, a/2] and ε/(1 + x²) elsewhere gives β_f ≡ 0, α_f(a) ≤ (π/2)ε², ‖f‖² ≥ a (η renamed ε in revision 1, optional 1-P1) | definitions; the example is constructor Prop 2.2 (from `NOTE.md` §2) with the constant π/2 in place of π; BEYOND (hostile audit only) |
| Prop 1.1 (§3) | Gaussian e^{−πx²}: liminf e^{πab}(α_f + β_f) = 0, so C > π is necessary in Q5, and in Theorem A and Corollary A.1 (τ = β_f) | verified (constructor Prop 2.1) |
| Remark 3.1 | Dilations; Gaussian classes AB > C²/4; these bounds never verify Theorem 2.4's hypothesis (min(Aa², Bb²) ≤ √(AB)ab) | constructor remark after Prop 2.1; last clause BEYOND (elementary) |
| Lemma 2.1 | Rearrangements: f\* ≤ Φ; α_f(a) = ∫_a^∞(f\*)² is attained; same for β_f | standard (bathtub); proof written for the paper |
| Lemma 2.2 | Random periodization (a)–(e): E‖g‖² ≤ 2.375, weight ≤ 2, E# ≤ 4a\|S\| | constructor Lemma 1.1 = [Na] §2.1, Lemma 2.1, Prop 2.2 |
| Lemma 2.3 | ‖f − f_{E_k}‖ → 0 and f̂_{E_k}(λ) → 0 ⟹ f ≡ 0 | standard (last step of constructor Lemma 1.4) |
| Lemma 2.4 | G(h) ≤ √2ρ^{1/2}; truncated version √3ρ^{1/2} | constructor Lemma 1.2 |
| Lemma 2.5 | Poisson bound at radius ½; \|ĥ(L)\| ≤ 2^L e^{4/(3e)} G(h)^{1/3} | constructor Lemma 1.3 |
| Lemma 2.6 | Reduction lemma with parameters u, u₃ (2u + u₃ ≤ 1), a null set Z, \|Σ_far\| < ∞, 0 < δ ≤ ½; with u = u₃ = ¼ it gives exactly the constructor's events (‖g‖² ≤ 9.6, X ≤ 16δ, s ≤ 16a\|Σ_far\|) and the prefactor 2√(9.6a) | repackaging of the constructor's "three good events" (§§3–6) and the blind file's Lemma R; parametrization BEYOND; the paragraph after the lemma corrected in revision 1 (1-M1b) |
| Prop 4.1 | 12√a 2^{4aΛ} δ^{1/12} for every δ ≥ δ_E + τ(Λ) (constant 11.854) | constructor Prop 3.0 (fix 3); verified |
| Thm A, Cor A.1, A.2 | Log-free near window, C > 48 log 2 (48κ log 2 in A.2) | verified (constructor Thm A, Cor A.1–A.2); new as stated, LOW novelty |
| Lemma 4.2, Prop 4.3 | Two-constants bound at radius r; Theorem A and Cor A.1 with every C > 32, Cor A.2 with every C > 32κ (c(r) = 16 log(1/r)(1 + r)/(1 − r) → 32) | BEYOND (blind file T2 = Lemma A and P2); complete proof in the paper |
| Lemma 5.1 | Nazarov's step: (i), (iii) cited and sketched from [Na] l. 2420–2511; (ii) μ_N ≥ 2/e via the corrected identity | constructor Lemma 4.0 (fix 2) |
| Lemma 5.2 | Block form of Nazarov's Lemma 2.5: (e/2)^s 2^L e^{4/(3e)}(2^s(1 + log(1/G))^s G)^{1/3} | constructor Lemma 4.1 |
| Prop 5.3 | Far part through Nazarov's Lemma 2.5, every δ with 0 < δ ≤ 1/20 above the defining quantity | constructor Prop 4.2 (fix 3); δ > 0 added in revision 1 (1-M1a) |
| Thm B | C > 48κ log 2 + 64σ, with far measure ≤ σb/log(ab) | constructor Thm B; hostile audit VALID; not in the coordinator's list, BEYOND |
| Cor B.1 | Theorem 2.4 with every C > 64 | verified (constructor Cor B.1) |
| Prop 5.4 | Corollary B.1 with every C > 16 | BEYOND (blind file P3); complete proof in the paper |
| Lemma 6.1 | Euler-operator lemma: (i) 2√3ρ^{1/2}A_d ≤ 7ρ^{1/4}(32/η)^d; (ii) 11.8·2^Lρ^{1/6}A_d ≤ 23.6·2^Lρ^{1/12}(96/η)^d | hostile audit VALID (constructor Lemma 5.1); not named in the coordinator's verified list; its proof is reused in Theorem D (verified) through Lemma 7.1; re-derived independently in AUDIT_paper_2; NEW |
| Remark 6.2 | Why there is no logarithm per head term | constructor remarks after Lemma 5.1 |
| Prop 6.3 | 150√a 2^{4aΛ}(96/η)^{16a\|Σ_far\|} δ^{1/24}, every δ | constructor Prop 5.2 (fix 3) |
| Thm C | One far scale [−T, −ηT], C > 96κ log 2 + 384 log(192/η) | hostile audit VALID (constructor Thm C); not named in the coordinator's verified list; contained in Corollary D.2 (verified) up to constants, Remark 7.3; re-derived independently in AUDIT_paper_2; NEW |
| Lemma 7.1 | Stage lemma (R_d, the L^k growth by k) | constructor Lemma 6.1 |
| Prop 7.2 | Iteration over q groups: 2·2^Lρ^{1/8}(4900q²/η)^{3.05n} | constructor Prop 6.2 (bookkeeping rechecked) |
| Thm D | 13√a 2^{4aΛ}(4900q²/η)^{49a\|Σ_far\|} δ^{1/16}, every δ, q occupied scales | verified (constructor Thm D, fix 3); NEW |
| Cor D.1 | e^{C₀ab log log ab}, C₀ > 1600 (proof works for C₀ > 1568), spectrum in [−b(ab)^K, 0) | verified with fix 6; NEW |
| Cor D.2 | Boundedly many scales: C > 64κ log 2 + 784 log(19600q₀²/η) | verified with fix 7; NEW |
| Remark 7.3 | Theorem C is contained in Corollary D.2 up to constants; where the iteration loses; unclaimed remark on a constant of order 16 | constructor §6.1 remarks; informal |
| (L\*), (L\*_A), Prop 8.1 | (a) equivalence; (b) the critical window An ≤ log(1/ρ) ≤ 8n log(4en); (c) (L\*) ⟹ Q5 with every constant > 32 log C/ϑ, (L\*_A) ⟹ Q5 with > 64A | verified (constructor Prop 6.3, fixes 1 and 2) |
| List after Prop 8.1 | Proved cases: fixed n; dense heads (4^n ρ^{1/6}); one scale (224/η, ¼); q groups (2(4900q²/η)^{3.05}, ⅛) | from Lemma 2.5 of [Na], Lemmas 2.4–2.5, Lemma 6.1(i), Prop 7.2 (constructor §6.2) |
| Remark 8.2 | Lacunary test case N − 2^j; one operator p(θ) loses at least 2^{n(n−1)/2} | constructor §6.2; a computation showing that the method fails, not that (L\*) fails |
| Remark 8.3 | Nazarov's Lemma 2.5 is sharp for n = 1 (half-circle outer function, ratio → 4/(πe)); ϑ < ½ is needed in (L\*) | constructor Prop 2.3; hostile audit only, BEYOND |
| Remark 8.4 | The 1/n! strengthening of Nazarov's Lemma 2.5 is false | constructor §6.2 with fix 4; hostile audit only, BEYOND |
| §8, end | Heuristic: independent scales | heuristic, labelled "not a proof"; no claim |
| §9 | Summary (PARTIAL); open questions: (L\*), the best constant in Theorem A (in [π, 32]), Nazarov's 1 + ε, removing log log in Cor D.1 | open |

## Statements beyond the verified list (checked by both paper audits)
Both paper audits found every item below correct (`AUDIT_paper_1.md` §3, `AUDIT_paper_2.md` §3), except the justification in the
paragraph after Lemma 2.6 (item 4), which was wrong for Proposition 5.3; it is corrected in revision 1 (1-M1a, 1-M1b).
1. Lemma 4.2 and Proposition 4.3 (from `blind_reconstruction.md`, T2 = Lemma A and P2): the two-constants bound at radius r, i.e.
   |h(z)| ≤ (2(1 + r)/(1 − r))^{1/2} ρ^{ν(1−r)/(1+r)}, and every C > 32 in Theorem A and Corollary A.1 (32κ in Corollary A.2). It
   uses c(r) = 16 log(1/r)(1 + r)/(1 − r) = 32 + (8/3)(1 − r)² + O((1 − r)³) and c(½) = 48 log 2. The paper gives a complete proof,
   and the result is not used elsewhere.
2. Proposition 5.4 (from the blind file, P3): Corollary B.1 with every C > 16. The proof uses Lemma 2.6 with u = η′/(2(1 + η′)) and
   u₃ = 1/(1 + η′), Nazarov's Lemma 2.5 applied directly (zero coefficients allowed in the list), the monotonicity of
   x ↦ n log(1 + x) − x on [n − 1, ∞), and ℓ_k ≥ (C/4)a_kb_k log(a_kb_k) − 1 (offset 0.648 < 1). The paper gives a complete proof, and
   the result is not used elsewhere.
3. Theorem B (constructor; hostile audit VALID; not in the coordinator's verified list). Corollary B.1 is proved directly from
   Proposition 5.3 and does not depend on Theorem B.
4. Lemma 2.6: the parametrization (u, u₃, the null set Z, |Σ_far| < ∞, δ > 0) and the paragraph after it on δ = 0 and on Σ_far
   of infinite measure. The first draft said that the bounds of Propositions 4.1, 5.3, 6.3 and Theorem D increase with δ. This is
   false for Proposition 5.3, whose bound contains log(1/δ) and is undefined at δ = 0 (audit 1, M1). Revision 1 states
   Proposition 5.3 only for δ > 0 (it is applied only with δ > 0, in Theorem B and Corollary B.1). In the other three results the
   bounds tend to 0 as δ → 0, so the case δ = 0 follows from the case δ > 0.
5. The no-uniform-inequality example in §1.2 (hostile audit only), with α_f(a) ≤ (π/2)ε².
6. Remark 8.3: the sharpness of Nazarov's Lemma 2.5 for n = 1 (constructor Prop 2.3, hostile audit only), and the consequence
   ϑ < ½ for (L\*).
7. Remark 8.4: the 1/n! counterexample, with fix 4 (hostile audit only).
8. Remark 3.1, last clause, and the sentence in §1.5 that Morgan's constant b₂ is sharp also when f decreases on both sides. This is
   read from [Na] l. 2159–2168, and b₂(2) = π comes from the formula at l. 2151–2155.
9. Proposition 8.1(c): the empty head (s = 0) is treated by (L\*) with n = max(s, 1), and δ_k carries the extra term
   e^{−2C_Qa_kb_k} so that δ_k > 0.
10. The pointer [Hv, §2.2] for Dzhrbashyan's one-sided theorems comes from the hostile audit. Both paper audits checked it in the
    text of the lecture (see References).
11. Lemma 6.1 and Theorem C: hostile-audited (hostile audit VALID), but not named in the coordinator's double-verified list, so they
    are labelled "hostile-audited" and not "verified" since revision 1 (2-S1, 2-S2). Both are proved in full in the paper, and both
    paper audits re-derived them. Theorem C is contained in Corollary D.2 (verified) up to constants (Remark 7.3), and the proof of
    Lemma 6.1 is reused in Theorem D (verified) through Lemma 7.1.

## References
Eleven items.
- Checked against the source in the repository:
  - [Na] `data/pdf/arch_paper.tex`, identical to the archived copy cited in the bibliography. Lines used:
    - contents of Ch. 2 (341–373);
    - Lemma 2.1 (1703–1757), including the bound Σ 1/k ≤ 1 at line 1732, and random periodization with Prop 2.2 (1760–1799);
    - the definition of majorizing in distribution (2100–2111) and Corollary 2.3 (2116–2127);
    - Morgan's theorem with b₁, b₂ and the remarks (2140–2168);
    - the quote (2339–2365);
    - Lemma 2.5 (2388–2396) and its proof (2399–2511), including μ_k ≥ 2/e at 2453–2456 and G′ at 2505;
    - the corollary and remark (2513–2546);
    - the proof of Theorem 2.4 (2550–2669);
    - the annihilation by ∏(· − λ_j) in the introduction to Ch. 3 (2934–2945).
  - zbMATH 0822.42001 for the bibliographic data of the translation; it also gives the Russian original, Algebra i Analiz 5 (1993),
    no. 4, 3–66.
- Bibliographic data checked on Crossref (each DOI resolves to the stated title, authors, journal, volume, issue, pages and year):
  [Mo] J. London Math. Soc. 9 (1934), no. 3, 187–192; [Ha] J. London Math. Soc. 8 (1933), no. 3, 227–231; [De] Mém. Soc. Math.
  Fr. (N.S.) 119 (2009), doi:10.24033/msmf.431 (also Zbl 1211.42010); [HJ] Ergeb. Math. Grenzgeb. (3) 28, Springer 1994; [Hv] NATO
  Sci. Ser. II 33, Kluwer 2001, 3–29; [Hö] Ark. Mat. 29 (1991), 237–240; [FBM] Bull. Amer. Math. Soc. 58 (2021), no. 3, 357–375;
  [Ga] GTM 236, Springer 2007; [Co] Reidel 1974.
  - A guessed DOI for [De] (…msmf.429) pointed to another memoir. The correct DOI was found by a Crossref bibliographic search.
- Checked on arXiv: [Mal] arXiv:2310.20188, title and author; no journal reference is listed.
- Inspected by the paper audits (the §2.2 pointer for [Hv] comes from `audit_hostile.md` §5, the §1.6 pointer for [De] from
  `NOTE.md`):
  - the text of [Hv] was inspected by paper audit 2 in the author's preprint of the lecture: §2.2 ("Fast decay of f and f̂ at
    infinity") describes Dzhrbashyan's "unilaterally sufficient" pairs;
  - the text of [De] was inspected by paper audit 2: §1.6 ("One-directional conditions") contains Theorems 1.6.5 (one-sided Morgan),
    1.6.7 (one-sided Hardy) and 1.6.8;
  - paper audit 1 checked the same two pointers (`AUDIT_paper_1.md` §3 item 10 and §6).
- Not inspected:
  - [Ga, Ch. II] (standard H² facts) and [Co] (Bell polynomials, Stirling numbers of the first kind; cited without chapter numbers);
  - the published translation of [Na]. Line numbers refer to the author's file, as the bibliography entry says.
- Deliberately not cited: the unrefereed 2026 preprint mentioned in the hostile audit, and the 2026 lecture notes listed in
  `NOTE.md`.

## Reproducibility (`code/`)
`code/check_constants.py` runs single-threaded in about 6 s, using only the standard library. Its output is
`code/check_constants_output.txt`: 44 checks, all pass. `code/` is unchanged in revision 1; rerun from a /tmp copy, it gives output
identical to `code/check_constants_output.txt`. It checks:
- the explicit constants: 11.854 < 11.9 (Prop 4.1); 1.6069 < 1.61, 11.861 < 12, 1.61·20^{−1/4} ≤ 1 (Prop 5.3); 0.648 < 1 (Prop 5.4);
  5 + 2/e ≤ 5.74, 6e^{4/(3e)}3^{1/6} < 11.8, 5.74 < 16/e, 4√3 < 7 (Lemma 6.1); 149.39 < 150 (Prop 6.3); 1.9613 < 2,
  3e^{0.01}/100 ≤ 0.031, 1/6 − 0.031 > 1/8, 1800e < 4900 (Prop 7.2); 12.796 < 13, 48.8 < 49 (Thm D); 1568 < 1600 (Cor D.1);
- the weight bounds of Lemma 2.2 on a grid x ≤ 400;
- c(½) = 48 log 2 and c(r) − 32 ≈ (8/3)(1 − r)² (Prop 4.3);
- the identity for log(μ_N/2) and the nonnegativity of its coefficients, and log(μ_N/2) + 1 ≥ 0 numerically for N ≤ 2·10⁵
  (Lemma 5.1(ii));
- the Gaussian bound of Prop 1.1 with exact erfc values;
- the formula of Remark 8.3 and the ratio → 4/(πe).

## Paper audits
Both audits are of the first draft: `main.tex` md5 284332af827ab2a2163b243e764045f0, `main.pdf` md5 35274c98e2709d6482f6c3ecb97c709f,
16 pp.
- Paper audit 1 (`AUDIT_paper_1.md`): **PASS WITH FIXES.** There is no mathematical error that affects any stated result. Required:
  - M1a: Proposition 5.3 stated for δ > 0;
  - M1b: the paragraph after Lemma 2.6 (the bound of Proposition 5.3 does not increase with δ);
  - S1: §9, second sentence;
  - C1: §1.5, where lines 2934–2945 of [Na] are in the introduction to Ch. 3, not in §2.5;
  - C2: proof of Proposition 8.1(b), where the range is 2513–2546;
  - the follow-up in `STATUS.md`.
- Paper audit 2 (`AUDIT_paper_2.md`): **PASS WITH FIXES.** There is no mathematical error and no gap. Required:
  - S1, S2: in `STATUS.md`, Lemma 6.1 and Theorem C were labelled "verified";
  - C1: §1.5, as 1-C1;
  - C2, C3: the same pointer in `STATUS.md`;
  - P1: "Nazarov's Lemma 2.5" in nine places.
- Revision 1 (md5 values below, 16 pp.):
  - applies every required item of both audits, with the auditors' exact replacement texts, merged where both address the same
    passage (1-C1 = 2-C1);
  - also takes the optional items that do not change content (1-P1–P4, 2-O2);
  - relabels Lemma 6.1 and Theorem C as hostile-audited.
- `REVISIONS.md` lists each change with its audit and item id, and the optional items not taken (1-P5, 2-O1).

## Status
- Revision 1 complete: 16 pp., clean build (three pdflatex passes; no warnings, no undefined references, no over- or underfull
  boxes); `main.tex` md5 df86c0547260a22048075401f5919e22, `main.pdf` md5 7057deef818de5d876541f81bdec5947.
- First draft (audited): `main.tex` md5 284332af827ab2a2163b243e764045f0, `main.pdf` md5 35274c98e2709d6482f6c3ecb97c709f, 16 pp.
- The author line and the acknowledgment line are unchanged. The author line is checked: "Curated by Paata Ivanisvili" in
  `\author{\NoCaseChange{...}}` and in the PDF Author field.
- **FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 df86c054…, main.pdf md5 7057deef…, 16 pp.).
Credit as recorded in `targets/semi-one-sided/AUDIT.md`: Theorem A new as stated but of low novelty (classical one-sided analogues credited); Theorems C, D and
Corollaries D.1–D.2 new as far as we can tell; Q5 open, reduced to (L*) for n ≥ 1 (N134 PARTIAL). Marked final 2026-12-08 00:28 PT.

# Version 2

(History) Version 2 was awaiting two independent paper audits; it is now FINAL (see "Version 2: status" below).

- Files: `main.tex` md5 1d83ab3d4714d534e0fc1d85f93cc9db (912 lines); `main.pdf` md5 74098e9a249de70b89de21c2c4fddfc6; **21 pp.**
  (version 1: 16 pp.).
- Build: three pdflatex passes in a fresh /tmp directory, with the PDF copied back. There are no warnings, no undefined references
  or citations, no over- or underfull boxes and no rerun request, and there are no auxiliary files in the paper directory. `pdfinfo`
  gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty. The title, the author line and the acknowledgment line
  are unchanged. A grep over `main.tex`, `STATUS.md`, `REVISIONS.md`, `code/check_v2.py` and `code/check_v2_output.txt` for names of
  companies or software agents finds only the mandated acknowledgment line.
- Sources: `targets/semi-one-sided/constructor_B.md` (constructor B), `audit_hostile_B.md` (hostile audit B),
  `blind_reconstruction_B.md` (blind reconstruction B), and the coordinator's verdict "on the second pass" at the end of
  `targets/semi-one-sided/AUDIT.md` (2026-12-08 02:27 PT).
- Answer: still **PARTIAL; Q5 is open.** Version 2 adds:
  - (L\*) for every head, the lacunary head included, when F contains an arc or a comb (Theorem E);
  - Q5 without the logarithm, for every spectral set, when the concentration set of f is a union of at most q intervals (Theorem F),
    and its corollary for a radially non-increasing majorant of |f| (Corollary F.1);
  - the statement of the remaining case (end of §9.4 and §10): heads spread over unboundedly many scales together with sets F that
    contain neither a comb nor an arc of length bounded below, for example nowhere dense sets of measure ½, which are not thick by
    arcs at any scale.
  - The abstract, §1.6 and §10 still say that the paper is a partial answer and that Problem Q is open.

## Version 2: new results (Section 9 "Arcs and combs: Theorems E and F")
Numbering is as in the compiled paper. "Verified" refers to the coordinator's verdict on the second pass, which lists constructor B's
Theorem 1, Corollary 4.3, Theorem 2, Corollary 5.2 (with f ∈ L²) and Proposition 6.1 (with ρ > 0). "BEYOND" means beyond this
double-verified list; every BEYOND item is flagged for the paper audits.

| Item | Statement | Source | Status |
|---|---|---|---|
| Lemma 9.1 | Annihilating measure μ = μ₁ ∗ … ∗ μₙ, μ_j = ½(δ₀ − e^{−2πik_jε_j}δ_{ε_j}), ε_j = min(1/(2m_j), ℓ/(2n)): at most 2ⁿ atoms, all in [0, ℓ/2], ‖μ‖ ≤ 1, μ̂(k_j) = 0, \|μ̂(N)\| ≥ (ℓ/e)ⁿ | blind Lemma 1 (there with the angle Δ = πℓ) | BEYOND (single-verified); complete proof in the paper |
| Thm E(i) | F contains an open arc of length ℓ ∈ (0, 1]: \|ĥ(N)\| ≤ √2(e/ℓ)ⁿρ^{ℓ/2}, for every head and every n ≥ 0 | blind Theorem 1; implies constructor Corollary 4.3 (verified) | BEYOND (stronger constants); complete proof in the paper; NEW as far as we can tell |
| Thm E(ii) | F contains a comb A_{M,α}: \|ĥ(N)\| ≤ √2(2e)ⁿρ^{1/4}, independent of M | blind Lemma 2 and Corollary 3; implies constructor Theorem 1 (verified: √2·51200ⁿρ^{1/32}), since 2e < 51200 and ρ^{1/4} ≤ ρ^{1/32} | BEYOND (stronger constants); complete proof in the paper; NEW as far as we can tell |
| Remark 9.2 | No logarithm per head term; head terms at distance ≥ n/ℓ cost nothing; the exponent ¼ for a half circle is consistent with Remark 8.3 (ϑ < ½) | blind §2.1 | informal |
| Thm F | Q5 without the logarithm when E is a union of at most q intervals, every C > 128q log(2eq) (≈ 216.7 for q = 1) | blind Theorem 5; implies constructor Theorem 2 (verified: C > 1024 log 51200 for q = 1, C > 6144q² log(100·8^{576q⁴}) in general) | BEYOND (stronger constant); complete proof in the paper; q = 1 PARTLY KNOWN, q ≥ 2 NEW as far as we can tell |
| Cor F.1 | f ∈ L²(ℝ), \|f(x)\| ≤ Φ(\|x − x₀\|) with Φ non-increasing; every C > 128 log(2e) | constructor Corollary 5.2 (verified, with f ∈ L²), with the constant of Theorem F | statement verified; the constant BEYOND; PARTLY KNOWN |
| Remark 9.3 | Σ an interval: Theorem A for Σ_k = [−b_k, 0) (C > 48 log 2); Theorem C with κ = 2, η = ½ for any interval (C > 192 log 2 + 384 log 384 ≈ 2418.1) | hostile audit B §2.7 (fix 2) | BEYOND (hostile audit only); proof in the remark |
| Remark 9.4 | Classical route for q = 1: Paley–Wiener and [Ko, Lemma 1] give Theorem F for q = 1 with every C > 24π(1 + κ), κ = log₂(6c_K); κ = 2 log₂ 72 with the constants of [EV, Theorem 4.1] | hostile audit B §2.8 (the auditor's completed argument, which replaces constructor Remark 5.3; fix 3), with J = [−2b, \|λ\|] | BEYOND (hostile audit only; the auditor calls it "self-checked once"); the auditor's constant 432 is not stated, see item 4 below |
| Prop 9.5 | Half-line Remez inequality for Paley–Wiener functions with the kernel K(σ) = (π²σ)⁻¹ log\|(1 + σ)/(1 − σ)\|; Theorem F for q = 1 and Corollary F.1 with every C > 512/π² ≈ 51.9 | blind Proposition 7 and the explicit route of Corollary 8 (Cauchy–Schwarz with ‖K‖₂² = 2/π²) | BEYOND (single-verified); complete proof in the paper |
| §9.4, first paragraph | Fixed weights continuous on the closed disc; the half-circle weight W = −¼ log(1/ρ)(1 + e^{−2πiα}z)²: Re W ≥ −log(1/ρ) on the arc, Re W ≥ 0 off it, Re W ≤ −(1/16) log(1/ρ) on \|z\| ≤ ½ | constructor B §§2–4 (entire weights); the facts are rechecked in `code/check_v2.py` | BEYOND (motivation; elementary) |
| Prop 9.6 | Weights continuous on the closed disc and independent of h give sup_h e^{sup_{\|z\|≤r₀} Re W}‖e^{−W}h‖₂ ≥ 1 when int(𝕋∖F) is dense; 0 < ρ ≤ 1; false for ρ = 0 | statement: constructor Proposition 6.1 (verified with ρ > 0; hostile fixes 4 and 5), in the formulation of blind Proposition 6; proof: blind Proposition 6 (normalized Poisson kernels) | statement verified; the proof BEYOND (single-verified) |
| §9.4, end; §10 | The remaining case; open questions (1) (L\*) for F without a comb or a long arc, (2) F thick by arcs at one scale, (3) the best constant in Theorem F for q = 1 lies in [π, 512/π²] | constructor B §6.2; blind §3 and §5 | open |

## Version 2: credits
As in the coordinator's verdict and `audit_hostile_B.md` §4:
- Theorem E (constructor Theorem 1 and Corollary 4.3, in the stronger form of the blind file) is new as far as we can tell. §1.5 says
  that the statement is natural and that the case of an arc may be known to experts. It names the closest results: Nazarov's Turán
  lemma [Na, Theorem 1.5, l. 1237–1246] (finite exponential sums), Kovrijkine's local Remez inequality [Ko, Lemma 1] (no head), and the
  two-constants theorem (n = 0). The averaging over rotations is called an elementary device that is not claimed as new.
- Theorem F for q ≥ 2 is new as far as we can tell.
- Theorem F for q = 1 and Corollary F.1 are PARTLY KNOWN: not found stated, but they follow in a few lines from the Paley–Wiener theorem
  [PW] and Kovrijkine's Lemma 1 [Ko] (O. Kovrijkine, Proc. Amer. Math. Soc. 129 (2001), no. 10, 3037–3047). This is said in §1.3,
  §1.5 and Remark 9.4, and Proposition 9.5 gives the same route with an explicit constant. Their pointwise analogue is classical, as
  recalled in §1.5.

## Version 2: items beyond the double-verified list (flagged for the paper audits)
1. Theorem E, both parts, with the stronger constants of the blind file, and Lemma 9.1. The proofs in the paper are complete and
   follow blind Lemma 1, Theorem 1, Lemma 2 and Corollary 3. Theorem E is stated for n ≥ 0, so the empty head needs no special
   treatment in the proof of Theorem F (version 1 used n = max(s, 1) in Proposition 8.1(c), which is unchanged).
2. The threshold C > 128q log(2eq) in Theorem F (blind Theorem 5) and C > 128 log(2e) in Corollary F.1. The proof of Theorem F uses
   Lemma 2.6 exactly as the proof of Proposition 8.1(c) does, and the fact that F contains an open arc of length 1/(2q), which follows
   from the proofs of Lemmas 2.2(b) and 2.6 (F = {g = 0}, and {g ≠ 0} lies in the image of ωE in 𝕋).
3. Proposition 9.5 (blind Proposition 7) and its consequence with C > 512/π² (the explicit route of blind Corollary 8). The blind
   file's numerical constant 22.263 is not stated.
4. Remark 9.4, the auditor's completed classical argument, rewritten with J = [−2b, |λ|] (the auditor's L = 2 and ε = 1). The paper
   bounds |J| by 3b and κ/(1 + κ) by 1, so its threshold 24π(1 + κ) is cruder than the auditor's 8πLκ. The auditor's constant
   C > 16π log₂ 384 ≈ 432 is not stated. It rests on the constant 96 that the auditor read
   off Kovrijkine's proof, and Egidi and Veselić [EV, Remark 4.2(3)] say that they could reproduce Kovrijkine's lemma only with the
   exponent 2 log M/log 2 in place of log M/log 2. The paper states the threshold as 24π(1 + κ) with κ = log₂(6c_K), and gives the
   explicit value κ = 2 log₂ 72 from [EV, Theorem 4.1]; this gives C > 24π(1 + 2 log₂ 72) ≈ 1005.8, which is not written as a number.
5. Proposition 9.6: the verified statement, proved as in blind Proposition 6. The sentence after it says why ρ > 0 is needed and that
   neither the head nor |F| ≥ ½ is used.
6. §9.4, first paragraph: the facts about the half-circle weight, and the description of the bounds that weight arguments give.
7. Remark 9.3: the case split for Σ an interval from hostile audit B §2.7.
8. §10, open questions (2) and (3). The lower bound π in (3) holds because, for the Gaussian of Proposition 1.1, the sets that attain
   α_f(a) are the intervals [−a/2, a/2], so α_f^{(1)} = α_f.
9. Remark 9.2 and the sentences in §1.3 and §1.4 that describe the mechanism.

## Version 2: hostile-audit fixes (`audit_hostile_B.md` §6)
1. Corollary 5.2 with f ∈ L²: Corollary F.1 begins "Let f ∈ L²(ℝ)". Applied.
2. Σ an interval: Remark 9.3 cites Theorems A and C (κ = 2, η = ½), not Corollary A.1. Applied.
3. Remark 5.3: replaced by the auditor's completed argument (Remark 9.4), with the smallness set S = [−2b, 0)∖Σ inside ℝ₋ and with E
   first translated into [−a/2, a/2]. Applied.
4. Proposition 6.1 with ρ > 0: Proposition 9.6 assumes 0 < ρ ≤ 1, and the text after it explains why. Applied.
5. "Independent of h": said in Proposition 9.6 (the weight W is fixed before the supremum over h) and in the paragraph before it.
   Applied.
6. One constant for q = 1: the paper states 128 log(2e) (Theorem F, Corollary F.1) and 512/π² (Proposition 9.5); the constructor's
   1024 log 51200 is not used. Applied.
7. §7 of the constructor (spectral avoidance): not in the paper, so not needed.
8. Credit for q = 1: §1.3, §1.5 and Remark 9.4. Applied, with the constant handled as in item 4 above.
9. Optional strengthening of Proposition 6.1 (F contains no arc up to a null set): not taken. The paper keeps the verified hypothesis
   that the interior of 𝕋∖F is dense.

## Version 2: references
Fourteen items; [EV], [Ko] and [PW] are new.
- [EV] M. Egidi and I. Veselić, Ann. Henri Poincaré 21 (2020), no. 12, 3757–3790, doi:10.1007/s00023-020-00957-7. The bibliographic
  data were checked on Crossref. The text (arXiv version, read in /tmp only) was used for Theorem 4.1 (Kovrijkine's lemma with
  12/|A| and the exponent 2 log M/log 2) and Remark 4.2(3) (Kovrijkine's exponent is log M/log 2). Their reference [21] is
  Kovrijkine's paper.
- [Ko] O. Kovrijkine, *Some results related to the Logvinenko–Sereda theorem*, Proc. Amer. Math. Soc. 129 (2001), no. 10, 3037–3047,
  doi:10.1090/S0002-9939-01-05926-3. The bibliographic data were checked on Crossref. The text was not accessible from this
  environment; the form of Lemma 1 stated in Remark 9.4 is taken from [EV, Theorem 4.1 and Remark 4.2] and `audit_hostile_B.md` §2.8,
  and the paper leaves its constant c_K unspecified.
- [PW] R. E. A. C. Paley and N. Wiener, *Fourier Transforms in the Complex Domain*, Amer. Math. Soc. Colloq. Publ. 19, 1934,
  doi:10.1090/coll/019. Title, authors, publisher and year were checked on Crossref.
- [Na]: one new pointer, Theorem 1.5 (the Turán lemma) at l. 1237–1246 of `data/pdf/arch_paper.tex` (checked; this file has the same
  md5 as the copy used for the line numbers of version 1).

## Version 2: reproducibility (`code/`)
- `code/check_v2.py` is new. It runs single-threaded in under 1 s, using only the standard library, and its output is
  `code/check_v2_output.txt`: 28 checks, all pass. It checks:
  - Lemma 9.1 on 1440 random head patterns (number and position of the atoms, ‖μ‖ ≤ 1, μ̂(k_j) = 0, |μ̂(N)| ≥ (ℓ/e)ⁿ);
  - the multiplier identity for T_μ, the entropy bound used in Theorem E(i), the residue-class identity of Theorem E(ii), and the comb
    as the preimage of a half circle;
  - the comparisons with constructor B's constants, 128 log(2e) ≈ 216.72, the constant of Remark 9.3 and κ = 2 log₂ 72;
  - the integrals of Proposition 9.5 (2/π, −log 2, the two integral formulas for K, ∫K = 1, ‖K‖₂² = 2/π², the averaging identity on two
    test sets, 512/π² ≈ 51.88);
  - the facts about the half-circle weight in §9.4.
- `code/check_constants.py` is unchanged; rerun from a /tmp copy, it passes 44/44 with output identical to
  `code/check_constants_output.txt`.

## Version 2: status
- Version 2 paper audits: audit 1 (`AUDIT_paper_1_v2.md`) PASS WITH FIXES (M1 translation in §9.3; C1 Egidi–Veselić state, not prove; P1 "half
  the length"); audit 2 (`AUDIT_paper_2_v2.md`) PASS WITH FIXES (S1–S3: arcs only with constants depending on the length, in the abstract, §1.6 and §10;
  C1; P1). Both found no mathematical error.
- Version 2, revision 1 applies all required fixes (`REVISIONS.md`): `main.tex` md5 5082bc3013f94738230855b9a402ee97, `main.pdf` md5
  c3139111112bf76b69a04c44754cb357, 21 pp.; clean build.
- **Version 2: FINAL** (passed two independent version-2 paper audits; both re-reviews of version 2, revision 1 PASS on main.tex md5 5082bc30…,
  main.pdf md5 c3139111…, 21 pp.). Version 2 supersedes version 1 (commit e1a545c). Credits as recorded in `targets/semi-one-sided/AUDIT.md` (second pass):
  q = 1 and the radial-majorant case partly known (Paley–Wiener + Kovrijkine); the arc/comb theorem and q ≥ 2 new as far as we can tell; Q5 open in general
  (N134 PARTIAL). Marked final 2026-12-08 03:32 PT.
- (First v2 draft: `main.tex` md5 1d83ab3d4714d534e0fc1d85f93cc9db, `main.pdf` md5 74098e9a249de70b89de21c2c4fddfc6.)
- Version 1 (FINAL): `main.tex` md5 df86c0547260a22048075401f5919e22, `main.pdf` md5 7057deef818de5d876541f81bdec5947, 16 pp.
- Weakened relative to the sources: the auditor's C > 432 for q = 1 is replaced by an absolute constant 24π(1 + κ) (item 4 above);
  Corollary F.1 assumes f ∈ L²; Proposition 9.6 assumes ρ > 0.
