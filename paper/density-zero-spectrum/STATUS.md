## Version 2.2 (09:03 PT, 22 December 2026): dated note, the question of Nazarov and Olevskii is answered; the paper stays FINAL

The answer is positive: `paper/uniform-density-zero-spectrum` (final). For indicator functions the question remains open. The abstract, Sections 1.1, 1.4 and 9 say so now, with the date; one reference is added. The theorems and problems of this paper are not affected.
No theorem, proof or number changed. **The new sentences were not read by the paper auditors of this paper.** Exact old and new text: `REVISIONS.md`, section "Version 2.2".
22 pages. `main.tex` md5 `20b905e00238bcbee22d275cbf3a9b2c`, `main.pdf` md5 `5ae38a0b211192316b9862fa4f651015`. Clean build, no warnings. Version 2.1, the text before: `main.tex` md5 `9fc41f27f3705028423f866943501732`, `main.pdf` md5 `12bf664004504738c28e53d3ccb5a7a2`; its record follows. Where the records below say that N161 is partial or that the question remains open, they describe the state before 22 December 2026.

## Version 2.1 (01:02 PT, 22 December 2026): one item added to the known results (regular spectra); the paper stays FINAL

B. Jaye and M. Mitkovski (Int. Math. Res. Not. IMRN 2022), Theorem 1.6, after J. Bourgain and S. Dyatlov (Ann. of Math. 2018), is cited: if the spectrum of a nonzero function in L^2(R) is regular in their sense, the function cannot vanish on intervals of a fixed length at bounded distances from each other. This restricts the support of examples with such spectra. Item added at the end of the list in Section 1.2; two references added.
No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 2.1".
22 pages. `main.tex` md5 `9fc41f27f3705028423f866943501732`, `main.pdf` md5 `12bf664004504738c28e53d3ccb5a7a2`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 2, the text before: `main.tex` md5 `f0247df9a185fdb32bfcf7a8914ef97f`, `main.pdf` md5 `3d983cee8acf618512a1d0a4e21d076e`; its record follows. The paper stays FINAL.

# Status — paper/density-zero-spectrum

## Version 2: FINAL (2026-12-09 01:49 PT; both version-2 paper audits passed with fixes; revision 1 confirmed by auditor 2 and failed by auditor 1 on one phrase; revision 2 confirmed by both with PASS — `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`, sections "Confirmation round 2 (version 2, revision 2)"; `main.tex` md5 f0247df9a185fdb32bfcf7a8914ef97f, `main.pdf` md5 3d983cee8acf618512a1d0a4e21d076e, 22 pp., source commit 5a6e5f66). History: Version 2, revision 2 — awaiting confirmation by both paper auditors (2026-12-09 01:46 PT: auditor 2 PASSED revision 1; auditor 1 FAILED it on one phrase in §1.3 (F_0 band-limited), fixed verbatim; `main.tex` md5 f0247df9a185fdb32bfcf7a8914ef97f, `main.pdf` md5 3d983cee8acf618512a1d0a4e21d076e, 22 pp.). History: Version 2, revision 1 — awaiting confirmation by both paper auditors (2026-12-09 01:41 PT, revision by the coordinator: audit 1 R1–R5 and audit 2 R1–R4 with their exact texts, overlapping items once (k₁ > 4W; the L² bound for a.e. limits, audit 1's wording); `main.tex` md5 a914b02886554f56c05322b42e1ea463, `main.pdf` md5 c2b268214be7f5774583962003be8d57, 22 pp.; see REVISIONS.md). History: Version 2: draft (awaiting two paper audits)

- Target: density-zero-spectrum (problem **N161** = P113-Q1), as for version 1 below. Written against
  `targets/density-zero-spectrum/AUDIT.md`, "Coordinator's verdict, second pass (00:37 PT)": the existence question of version 1
  (its Problem 2, `prob:dioph`: a Riesz skeleton with (S1), (S2) and Λ + [−W, W] + cℤ of full measure for every c > 0) has a
  positive answer, VERIFIED by the hostile audit and the blind reconstruction; with Berend (1990) and Bugeaud's Cor. 2.6 (and
  Pisot's theorem for non-Pisot ratios) it is a short corollary of known results; new as far as we can tell are only its
  application to the question of Nazarov and Olevskii (Corollary 8.11) and Propositions 8.12, 8.13. **N161 stays PARTIAL; the
  question remains open.** Version 2 says so in the abstract, §1.4, §1.5 and §9.
- Paper: `main.tex` / `main.pdf`, **22 pp.** (version 1: 15 pp.), same title; author line "Curated by Paata Ivanisvili" (amsart,
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, no affiliation, address or e-mail; pdfauthor identical); PDF Author
  "Curated by Paata Ivanisvili", PDF Title the title of the paper, Creator and Producer empty (`pdfinfo`). `main.tex` 901 lines,
  md5 272b4fc32c86bab6d20d69ea63afeba3; `main.pdf` md5 a66f7de8295b1210e58e91811517fa01.
  - Three pdflatex passes in a scratch directory: no errors, no warnings, no undefined references or citations, no overfull or
    underfull boxes (none above 5pt, and none at all). The first build had two overfull boxes (9.8pt in Remark 3.7(5); 27.9pt in
    Remark 8.14, from unbreakable file names); both were removed (rewording; `\allowbreak`). No auxiliary files in the paper
    directory.
  - The required acknowledgment line is unchanged and is still the last line before the bibliography; it is the only mention of
    companies or software agents in `main.tex`, `STATUS.md`, `REVISIONS.md` and `code/` (grep, 2026-12-09).
- Written from `targets/ROLES.md`, `AUDIT.md` (md5 0e60aaee…), `constructor_B.md` (md5 9177891a…), `audit_hostile_B.md`
  (md5 bc605ce9…; all fixes applied, list below), `blind_reconstruction_B.md` (md5 80a5b5ac…, level 2; its four precisions
  applied, list below; its forms of R3(c), of the random part of R4 and of R5 are used) and version 1 of `main.tex`
  (md5 12770e67…). Berend's paper was read in the published version (copy kept outside the repository); the statements cited from
  it (Prop. 2.1(1), (2), Prop. 2.2, Thm 3.2(1), Examples 5.2, 5.3) were checked there.
- Numbering: §1–§7 keep the numbering of version 1 (every label of version 1 that still exists has the same number), except that
  §1.6 "Verification" is new (version 1 had no verification paragraph) and "Organization" moves from §1.6 to §1.7; the new
  Corollary 1.3 follows Corollaries 1.1, 1.2. New §8 "Riesz skeletons with full periodizations" (Proposition 8.1 – Remark 8.14).
  Version-1 §8 "Open problems" → §9: Problem 1 unchanged; Problem 2 of version 1 (`prob:dioph`) removed as answered; Problem 3 of
  version 1 → Problem 2; new Problem 1′ (the instance θ = 11/2, A = 1 of Problem 1).
- Other changes from version 1 (text diff against the version-1 source): MSC (11J71, 11K06 added) and keywords (IP-set, Pisot
  number); abstract (after the scope sentence: Berend's criterion and Pisot's theorem, geometric and random skeletons,
  sharpness, the non-empty class, the two restrictions); §1.3 (Corollary 1.3 and the paragraph after it); §1.4 (Riesz skeletons
  with Σ A_jk_j/k_{j+1} < ∞; the class of Corollary 8.11, on which Theorem 1 excludes all indicator functions; Problems 1, 1′);
  §1.5 ([Brd, Thm 3.2(1)] next to Lemma 3.5; a new paragraph with the credits for §8 and the novelty statement of `AUDIT.md`);
  §1.6 (new); §1.7 (one sentence on §8); Remark 3.7(5) (new); the paragraph after Corollary 5.3 (the version-1 sentence "no such
  Riesz skeleton is known" is replaced); one sentence after Proposition 7.3 (pointer to Proposition 8.12); §9 (bullets 1–3
  updated, bullet 4 new, the paragraph after Problem 1); bibliography 18 → 24 items.

### Contents of version 2 and their status
Numbering as in the compiled version 2. Categories: **both** = confirmed by the second-pass hostile audit and the blind
reconstruction (VERIFIED in `AUDIT.md`); **hostile-only**; **blind-only**; **new in the paper** = written for the paper, checked
by neither; **known (credited)** = known result, attributed in the paper (combined with the check category where both apply).
Items of §1–§7 and §9 that are not listed are unchanged; their status is in the version-1 record below.

| Item | Content | Category | Notes (constructor_B → paper; checks; credit) |
|---|---|---|---|
| Prop. 8.1 (Berend) | (H) and all A_j ≥ 1 ⟹ αΛ_{≥N} + ℤ dense for all α ≠ 0, N ≥ 1; Λ_{≥N} + (−ε, ε) + cℤ = ℝ | known (credited); both | constructor Thm 2; [Brd, Prop. 2.1(1)]; the proof (closed subsemigroup of 𝕋 is a group; finite case by 2q classes, blocks of q consecutive terms, greedy sums) is Berend's and labelled as his; hostile item 1 (S1); blind R1 (Thm 1.1) |
| Rem. 8.2(1) | converse when Σ A_j‖βk_j‖ < ∞ (e.g. bounded A_j and (H) fails) | known (credited); hostile-only | constructor Rem. 2.5; tail form of [Brd, Prop. 2.1(2)]; hostile item 4 |
| Rem. 8.2(2) | A_j ≥ 1 is needed | blind-only | blind Rem. 1.2(i); hostile m9 |
| Lemma 8.3 | under (S1) and (H): {n : ξ + nc ∈ Λ + (−ε, ε)} has infinitely many positive and negative n, for all c, ε, ξ | hostile-only | constructor Cor. 2.1; hostile item 2; proof by compactness of 𝕋 and Prop. 8.1 with N = 1 |
| Lemma 8.4 | ‖λ(p/q)^n‖ ↛ 0 for coprime p > q ≥ 2, λ ≠ 0 | known (credited); both | constructor Lemma 2.3; blind Lemma 2.2; special case of [Bu, Cor. 2.6] (m3); elementary proof kept |
| Thm 8.5 (Pisot) | Σ‖λθ^n‖² < ∞ ⟹ θ Pisot and λ ∈ ℚ(θ), for every real θ > 1 | known (credited) | [Pi], [Bu, Thm 2.1], [Sa, Ch. I, §3, Thm A] (m1); the blind proves it in its Appendix A; Hardy's theorem [Bu, Thm 2.5] mentioned, not used |
| Cor. 1.3 = Cor. 8.6(i), (ii) | k_j = Wθ^j, A_j = A, θ > 4A + 1 not Pisot (11/2; √30 for A = 1; transcendental θ): (S1), (S2), (H), Λ_{≥N} + (−ε, ε) + cℤ = ℝ | both; (ii) a short corollary of known results | constructor Thm 1(1), (2), Cor. 4.2; blind Lemma 2.1, Thm 2.3, Thm 4.1; hostile items 6, 9 |
| Cor. 8.6(iii) | Λ_{<J}/c equidistributed mod 1, uniformly over intervals | known (credited); hostile-only | constructor Thm 1(3); argument of [Brd, Prop. 2.2]; the constant κ_A (2A + 1 − D_A ≥ 16‖x‖², compactness) written for the paper |
| Rem. 8.7(1) | θ = 11/2: the group generated by Λ is 11Wℤ[½]; linear independence for transcendental θ and in Prop. 8.8 | hostile-only | constructor Rem. 2.4 (solenoid dual not reproduced); hostile item 7 |
| Rem. 8.7(2) | Cors. 5.5, 5.6 apply for A = 1 when θ ≥ 4d − 3, resp. θ ≥ 8r + 1 (example θ = 19/2) | hostile-only | hostile item 14; via Remark 5.7 and (r_J + W)/k_J < 1/(θ − 1) |
| Prop. 8.8 | independent ratios with densities ≤ D on [a, a + κ], a > 4A + 1, k_1 > 4W: (S1), (S2) for every realization; a.s. ℚ-independence and (H) | both (ℚ-independence hostile-only); a short corollary of known results (`AUDIT.md`) | constructor Thm 3 (uniform ratios; hostile item 8, m2); blind Thm 4.2 with Lemma 4.3 (bounded densities, c_* = 1/(4D(κ + 2)), p_* = ½), whose form is used |
| Rem. 8.9 | a hypothesis on the law is needed (ratios uniform on {6, 7}); only non-concentration is used | blind-only | blind Rems. 4.5, 4.6 |
| Prop. 8.10(a) | θ = (5 + √29)/2, A_j = 1: (S1), (S2), and ‖ξ/(Wθ)‖ ≤ 1/(θ − 1) + 1/θ = 0.43109… on Λ + [−W, W] | both; method credited | constructor Prop. 4; blind Prop. 3.1; hostile item 10; computation as in [Brd, Examples 5.2, 5.3] |
| Prop. 8.10(b) | integer θ ≥ 3: Λ ⊂ Wθℤ | both | constructor (integer θ); blind Prop. 3.2; hostile item 11 |
| Prop. 8.10(c) | Σ A_jk_j/k_{j+1} < ∞ ⟹ ‖Pξ‖ ≤ ¼ on Λ + [−W, W] for some P > 0; no growth condition | known (credited); both | constructor Prop. 5 (under (S1)); blind Prop. 3.3, whose form is used; [Brd, Thm 3.2(1)], compare [ET, Th. 5]; proof via Lemma 3.5 (η_j = k_j/k_{j+1}, P_0 = (1 + η_N)/k_N, bound 3/16) written for the paper |
| Cor. 8.11 | for these skeletons: hypotheses of Problem 1; (A1), (A2) for every c and α; (3.4) fails; no indicator functions; Theorem 2 and Cors. 6.2, 6.3 apply | hostile-only; new as far as we can tell (application) | constructor Cors. 5.1, 5.2; hostile items 13, 15 (m6); blind Rem. 2.4 notes (i) and the consequence for Theorem 1, without re-checking Remark 3.7(2) |
| Paragraph after Cor. 8.11 | Prop. 7.5 on the geometric skeletons with A = 1: the standing assumption k_J ≥ 32(r_J + W) fails for θ < 33; for θ ≥ 33, (7.6) forces 8CC_0C_NW·meas(S) < θ | hostile-only in substance; the explicit bound new in the paper | constructor Cor. 5.1 ("Prop. 7.5 non-uniform"); flagged |
| Prop. 8.12 | fibres K(α), c > 2W: two-sided; ≤ c_2N^s for all N ≥ 1, c_2 = 2(4(c + W)/W)^s; ≥ c_1N^s for large N; s = log(2A + 1)/log θ | hostile-only; new as far as we can tell | constructor Prop. 6; hostile item 16 (m5); constants recomputed for the paper |
| Prop. 8.13 | L²-bounded products F_0∏(1 + a_j cos(2πk_jt + φ_j)) converge in L² and a.e. to a function nonzero a.e. | both; new as far as we can tell | constructor Prop. 7; blind Thm 5.4 (norm convergence), whose route (Lemmas 5.1–5.3, approximate identity [St, Ch. III, §2]) the proof follows; hostile item 17 (m4, m10) |
| Paragraph after Prop. 8.13 | scope: not covered are complex a_j, several factors at one level, general functions | new in the paper | m4 |
| Rem. 8.14 | numerics | evidence only | code table below |
| Rem. 3.7(5) | Prop. 8.10(c) excludes Σ A_jk_j/k_{j+1} < ∞; bounded ratios give no exclusion in general; periodic gaps for integer and Pisot ratios | new in the paper | summary of Cor. 8.6 and Prop. 8.10 |
| §1.3 (after Cor. 1.3), §1.4, §1.5, §9, abstract | scope, credits and novelty after the second pass; Problem 1′ | new in the paper | follow the coordinator's verdict and the hostile audit's S1 |
| §1.6 | verification paragraph (both passes) | new in the paper | flagged |

### Fixes of `audit_hostile_B.md` (all applied)
- S1 (fixes 1–4, and the paper items of §7): Proposition 8.1 is [Brd, Prop. 2.1(1)], with Berend's proof labelled as his;
  Remark 8.2(1) is the tail form of [Brd, Prop. 2.1(2)]; Corollary 8.6(iii) is proved by the argument of [Brd, Prop. 2.2];
  Proposition 8.10(a) follows [Brd, Examples 5.2, 5.3]; Proposition 8.10(c) is [Brd, Thm 3.2(1)], compare [ET, Th. 5]; Lemma 8.4
  is a special case of [Bu, Cor. 2.6]; [Brd, Thm 3.2(1)] is cited next to Lemma 3.5 in §1.5 (the audit's "l. 135"). The answer
  is a corollary (Corollary 8.6) derived from [Brd] and Pisot's theorem, not a theorem; the novelty paragraph is rewritten (§1.5,
  second paragraph); [Brd] and [Bu] are in the bibliography.
- m1: Theorem 8.5 is called Pisot's theorem, with [Pi], [Bu, Thm 2.1], [Sa, Ch. I, §3, Thm A].
- m2: Proposition 8.8 assumes k_1 > 4W (the blind's form); this is weaker than the audit's k_1 > 4W(a − 1)/(a − 1 − 4A) and
  suffices by the proof given (k_J − 4r_J ≥ k_1).
- m3: [Bu, Cor. 2.6] in Lemma 8.4.
- m4: the paraphrases of Proposition 8.13 are narrowed (§1.3, §9 bullet 4, the paragraph after Problem 1, the paragraph after
  Proposition 8.13).
- m5: Proposition 8.12(ii) for all N ≥ 1 with explicit c_2.
- m6: no Λ_θ notation; "the Riesz skeleton with k_j = Wθ^j and A_j = A".
- m7 (summary wording of `constructor_B.md`): the summary sentences of the paper follow the coordinator's verdict.
- m8: the remark with the Weber reference (constructor Rem. 2.2) is not reproduced; not applicable.
- m9: A_j ≥ 1 in Proposition 8.1 ("positive integers") and Remark 8.2(2).
- m10 (optional): [Zy, Vol. I, Ch. V], [Pe] and [St] are cited for Proposition 8.13.
- Optional pointer of verdict-table item 10 ("cf. [Ber90, Ex. 5.2–5.3]"): taken (§1.5).

### Precisions of `blind_reconstruction_B.md` (all applied)
1. The criterion needs every A_j ≥ 1: Proposition 8.1 assumes positive integers A_j; Remark 8.2(2) gives the counterexample.
2. The random statement needs a non-concentration condition: Proposition 8.8 assumes bounded densities; Remark 8.9 gives the
   two-point counterexample and isolates the property used (P(‖ρ_jm‖ < c_*) ≤ 1 − p_*).
3. R5 holds with convergence in L² norm: Proposition 8.13 (Step 1), and also almost everywhere.
4. Pisot's 1938 theorem covers all real θ > 1: Theorem 8.5 ("No algebraicity of θ is assumed"); Hardy's theorem for algebraic θ
   is only mentioned.

### Flagged for the two paper audits (version 2)
1. Proof of Proposition 8.1: Berend's argument as written for the paper from [Brd, Prop. 2.1(1)] (block sums in the finite
   case; signs when some x_j equals the endpoint e); compare with Berend's text.
2. Proposition 8.10(c): the application of Lemma 3.5 (choice of N with Σ_{j≥N} a_j ≤ 1/16 and k_N ≥ 17 max{W, r_N}; hypotheses
   of Lemma 3.5; the bound 3/16).
3. Proposition 8.12: the constants c_2, c_1 and the choice of J in (ii), (iii).
4. Proposition 8.13: Step 3 (the cut-off ψ_{R_J} with k_{J+1} − W′ > 2R_J) and Step 4 (null sets; isolated real zeros of 1 + u_j).
5. Corollary 8.6(iii): the constant κ_A and uniformity over intervals.
6. The paragraph after Corollary 8.11 (Proposition 7.5 on these skeletons; the bound θ).
7. §1.6, against `AUDIT.md` and the two second-pass reports. It is new; its account of the first pass is taken from the version-1
   record below (both checks: Theorems 1, 2, Corollary 6.2, Lemma 3.5 / Corollary 3.6(a)).
8. Locators: [Bu, Thm 2.1, Thm 2.5, Cor. 2.6], [Sa, Ch. I, §3, Thm A] and [St, Ch. III, §2] were checked in texts available
   online (the last one is also the blind's locator), not in printed copies; [ET, Th. 5] is taken from the audit and was not
   checked against the source.
9. Remark 8.14: the scripts use the numbering of `constructor_B.md` (map below); the quoted numbers were checked against the
   output files.
10. The version-1 record below contains, in its Status paragraph, the sentence "The paper is not final.", which contradicts the
    FINAL marking in the same paragraph; it is left unchanged as history.

### References (version 2)
Twenty-four items: the eighteen of version 1, and [Brd] Canad. J. Math. 42 (1990), no. 4, 575–589, [Bu] Cambridge Tracts in
Math. 193 (2012), [ET] Proc. London Math. Soc. (3) 7 (1957), 598–615 (the three DOIs as printed resolve to these data on Crossref,
checked 2026-12-09); [Pi] Ann. Scuola Norm. Sup. Pisa (2) 7 (1938), no. 3–4, 205–248 (Numdam); [Sa] Heath, 1963; [St] Princeton
Math. Ser. 30, 1970 ([Pi], [Sa], [St] printed without DOI).

### Code (version 2)
All files are evidence only. Each copied file is byte-identical to its source (checked with `cmp`); both scripts were re-run on
2026-12-09 (Python 3.12, numpy, mpmath; together about 13 s, single-threaded) and reproduced their outputs byte for byte.

| File | Content | Source |
|---|---|---|
| `code/dioph_numerics.py` → `code/dioph_numerics_out.txt` | (S1) margins for J ≤ 14; largest gaps modulo c of truncated skeletons, against 2W, for θ = 11/2, the Pisot ratio, θ = 6 and random ratios; star discrepancies | `code_B/` |
| `code/audit_B_checks.py` → `code/audit_B_checks_out.txt` | A: exact (S1), (S2) and Remark 5.7 margins (Fractions, J ≤ 80); B: the Pisot example (max ‖λ/(Wθ)‖ = 0.238516 over Λ_{<15}); C: exact coverage at periods 11^aW/2^m; D: fibre counts; E: κ_A; F: the norm identity with phases | `code_hostile_B/` |
| `code/checks.py` → `code/checks_out.txt` | as in version 1 | unchanged |

Labels in the scripts → version 2: "Problem 2" = Problem 2 of version 1 (`prob:dioph`); "Theorem 1", "Theorem 1(2)" = Corollary
8.6(ii); "Theorem 1(3)" = Corollary 8.6(iii); "Theorem 3" = Proposition 8.8; "Proposition 4" = Proposition 8.10(a);
"Proposition 6" = Proposition 8.12; "Proposition 7" = Proposition 8.13; "Remark 5.7" = Remark 5.7.

### Log (version 2)
- 2026-12-09: version 2 written in place by the paper writer from the second-pass record; build clean (22 pp.). Awaiting two
  paper audits.

## Version 1 (FINAL, 15 pp.) — history
The record below is the status of version 1, unchanged except for the heading levels; its numbering is that of version 1 (§8
there is §9 in version 2; its Problem 2 is answered and removed, its Problem 3 is Problem 2 in version 2).

- Target: density-zero-spectrum (problem **N161** = P113-Q1), `targets/density-zero-spectrum/`.
  - Source: Nazarov and Olevskii, *A function with support of finite measure and "small" spectrum*, in: 50 Years with Hardy
    Spaces, Oper. Theory Adv. Appl. 261 (2018), 389–393; arXiv:1701.09114. The paper quotes verbatim the Remark at the end of §2
    (p. 4 of arXiv v1; `data/src/P113/main.tex`, line 221): "It remains an open question, however, if Q can have *uniform*
    density 0, i.e., if it is possible that lim_{R→∞} sup_{x∈ℝ} (1/2R)|Q ∩ (x−R, x+R)| = 0."
  - §1.1 explains the reading: Q is the spectrum of a function vanishing off a set of finite measure; an earlier sentence of
    the same remark says |Q ∩ (−R, R)| cannot be bounded, so F ≠ 0; the theorem of the source concerns general F (with F an
    indicator as a refinement), and the question is read for general nonzero F (Question 1).
- Answer, with the scope of `targets/density-zero-spectrum/AUDIT.md` (coordinator's verdict: Theorem B and Theorem H with
  Corollaries H.1–H.2 VERIFIED; **N161 = PARTIAL**): **the question remains open; the results are partial.** This is said in
  the abstract, in §1.1 and §1.4 (Scope), and at the start of §8.
  - Theorem 1 (constructor's Theorem B): if Λ ∪ (Λ + Λ) is 4W-separated, no indicator of a set of finite positive measure has
    its spectrum in Λ + [−W, W]. Riesz skeletons with (S1), (S2) satisfy the hypothesis and have D*(Λ + [−W, W]) = 0.
  - Theorem 2 (constructor's Theorem H, in the audit's form without ℚ-independence): for a Riesz skeleton with (S1), the space
    H_{Λ,W} has no zero divisors; hence the support of every nonzero F ∈ H_{Λ,W} meets each of its translates and reflections
    in positive measure (Corollary 6.2) and the generic modulation F_θ is nonzero a.e. (Corollary 6.3).
  - Known results presented as known, with proofs: Benedicks periodization (Lemma 3.1, Corollary 3.2, Proposition 3.3),
    Corollary 3.4, the nested-interval Lemma 3.5 and Corollary 3.6 (the constructor's Theorem L and Corollary L_d, in the
    strongest verified form; case d = 1 is a special case of Nazarov 1993 §3.5).
  - Scope and novelty (revision 1, after both paper audits; stated in the abstract, §1.3 after Corollary 1.1, §1.4, after
    Corollary 5.3, and the first item of §8):
    - Nazarov 1993 §3.5 holds under his partition condition (3.4), which covers the dyadic condition and also skeletons whose
      differences of distinct elements are more than 4W apart (§1.2(5)); Riesz skeletons satisfying (S1) violate (3.4)
      (Remark 3.7(2), the proof of audit 1).
    - The periodization argument also excludes fast-growing Riesz skeletons (Corollary 3.6) and skeletons in a lattice pℤ with
      p > 2W (Corollary 3.4(a)). The density-zero skeletons carrying singular measures in Corollary 1.1 = Corollary 5.3 lie in
      4Wℤ and are excluded for every function by Corollary 3.4(a).
    - Theorem 1 is new in its generality (besides the separation of Λ ∪ (Λ + Λ), no growth or arithmetic hypotheses). It gives
      information not available from (3.4) or periodization only for separated sets whose periodizations Λ + [−W, W] + cℤ all
      have full measure (and which violate (3.4)). No such Riesz skeleton is known (Problem 2).
    - Theorem 2 is not affected (it concerns all of H_{Λ,W}, not only functions vanishing off sets of finite measure) and is
      the clearly new result.
  - Not claimed: any example; any exclusion of general F on skeletons for which Λ + [−W, W] + cℤ has full measure for every
    c > 0 (Problem 1); the existence of Riesz skeletons with (S1), (S2) and full periodizations (Problem 2, restricted to Riesz
    skeletons in revision 1, with a sentence of expectation labelled as such); anything about the general (non-Riesz) form of
    Problem 2, which both audits sketch by random constructions whose sets satisfy (3.4), so that Nazarov's theorem already
    handles them.
- Paper: `main.tex` / `main.pdf`, **revision 1, 15 pp.**, titled "Spectra on separated skeletons and a question of Nazarov and
  Olevskii". Changes from revision 0 (14 pp.) are listed fix by fix in `REVISIONS.md`.
  - `main.tex` md5 12770e67d3cca47fa024aede222df18d, `main.pdf` md5 da3d1bc7ec8ff2dc6be91e27c85900c1.
  - Revision 0 (audited by both paper audits): `main.tex` md5 d0f6e5b7af80fca38d7d7f438a80eac6, `main.pdf` md5
    6989ddada2e666aec013191ccefb97c8.
  - The author line is "Curated by Paata Ivanisvili" (amsart, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`), with no
    affiliation, address or email. The PDF Author is "Curated by Paata Ivanisvili", the PDF Title is the title of the paper, and
    Creator and Producer are empty (checked with `pdfinfo`). hyperref is loaded with `hidelinks,hypertexnames=false`.
  - Built with three pdflatex passes: no errors, no warnings, no undefined references, no overfull or underfull boxes.
    Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), worded exactly as required (checked by grep over the directory, including `STATUS.md`,
    `REVISIONS.md` and `code/`; revision 1 rechecked).
  - Structure:
    - §1: the question (verbatim quote, Question 1), known results (1)–(5) ((5): Nazarov's theorem under his partition
      condition (3.4)), Theorems 1 and 2 with Corollaries 1.1, 1.2, scope, novelty and credits, organization;
    - §2: notation; Lemma 2.1 (uniform density is a limit and an infimum), Lemma 2.2 (Paley–Wiener facts), Lemma 2.3
      (amplitudes), facts on compact abelian groups;
    - §3: periodization (Lemma 3.1, Corollary 3.2, Proposition 3.3 = (A1), (A2), Corollary 3.4), nested intervals (Lemma 3.5),
      Corollary 3.6, Remark 3.7 (1)–(4) ((2) includes the failure of (3.4) for Riesz skeletons);
    - §4: Riesz skeletons (Lemma 4.1), singular measures (Proposition 4.2);
    - §5: Lemma 5.1 (convolution blocks), proof of Theorem 1, Corollaries 5.3–5.6, Remarks 5.7–5.9;
    - §6: Lemma 6.1 (zero-one law), proof of Theorem 2, Corollaries 6.2, 6.3, Remark 6.4;
    - §7: Proposition 7.1 (the Amit–Olevskii set has uniform density zero), Proposition 7.2 (variant of [AO, Theorem 1]),
      Proposition 7.3 (circle iteration), Proposition 7.4 (norm identity), Proposition 7.5 (fourth-moment criterion) and the
      kurtosis remark;
    - §8: summary of the frontier, Problems 1–3 (Problem 2 for Riesz skeletons only).
- Written from `targets/density-zero-spectrum/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`, and the scripts in `code_A/`, `code_audit/`, `code_blind/` (read, not copied).
  - Required fixes of `audit_hostile.md` §6, all applied:
    - Fix 1 (Theorem L, Corollary L_d not new): replaced by Corollary 3.6, proved by Lemma 3.5 and Proposition 3.3 (no (L2), no
      growth condition beyond ratio ≥ 4d + 1 and k_1 ≥ 9W); called known in §1.5 and Remark 3.7(2) (special case of
      [Na, §3.5] for d = 1). The fourth-moment method survives only as the conditional Proposition 7.5.
    - Fix 2 (Remark L.1): the "[open]" label is dropped; §8 states that Hadamard skeletons {0, ±k_j} carry no example
      ([Na, §3.5], first bullet; in revision 1 the bullet is stated under Nazarov's partition condition (3.4)) and the
      frontier bullets follow the audit's list.
    - Fix 3 (§9 M1): Problem 1 carries the hypothesis "Λ + [−W, W] + cℤ has full measure for every c > 0", necessary by (A1);
      the Diophantine question is recorded as Problem 2 (as an existence question; restricted to Riesz skeletons with (S1),
      (S2) in revision 1).
    - Fix 5 (Corollary B.1): the dilation for W ≥ 1/2 is written out (Corollary 5.3), and the proof says that Proposition 4.2
      uses integer k_j and the sub-skeleton with A_j = 1.
    - Fix 6 (Remark B.8): Remark 5.9 measures separation in the norm whose closed W-ball is the smear set (in revision 1 the
      disjoint sets are the norm balls μ + B_{2W}, audit 1 M1).
    - Fix 7 (Proposition F): "3 +" in the proof of Proposition 7.3.
    - Fix 8 (§7.3 identity): |F_0|² in Proposition 7.4.
    - Fix 9 (optional, Proposition D): Proposition 7.1 says that AO's Lemma 5 is stated with κ = 1 and that the explicit sets
      satisfy it with κ = 6, which suffices.
    - Fix 11: Lemma 6.1 is labelled folklore.
    - Fix 12 (Remark B.3, bullet 2): the full-projection heuristic and "Prop A does not cover Theorem B" are deleted;
      Corollary 3.6(b) and Remark 3.7(1) say that Proposition 3.3 excludes all F for fast-growing Riesz skeletons, and §1.4
      says that Theorem 1 is new only for skeletons without periodic gaps (in revision 1: and violating (3.4)).
    - Fix 13 (Corollary L.2): Proposition 7.5 has no "consequently" clause.
    - Fix 14 (integer skeletons): Corollary 3.4 and §8 say "Λ ⊂ cℤ with 2W < c" (for integer k_j: W < 1/2).
    - Fix 15 (Theorem H): Theorem 2 assumes only (S1), with the lift to 𝕋^ℕ through box coordinates; Corollaries 6.2 and 6.3
      use θ ∈ 𝕋^ℕ and θ_t = (k_jt)_j.
    - Fix 4 and fix 10 concern the note-keeper and constants of the removed proofs; not applicable.
  - The proof of Theorem 1 follows the blind reconstruction's route (block equations, a Lipschitz path of idempotents in L¹(K),
    ‖Φ_x − Φ_y‖_1 = ‖Φ_x − Φ_y‖_2²); the audit records that this route and the constructor's are both valid.

### Numbering: constructor (`constructor_A.md`) → paper
| constructor_A.md | paper |
|---|---|
| Lemma 1.1 | Lemma 2.1 |
| Lemmas 2.1, 2.2, Proposition A, Corollary A.3 | Lemma 3.1, Corollary 3.2, Proposition 3.3, Corollary 3.4 |
| Theorem L, Corollary L_d (fourth moments) | Corollary 3.6 (blind form, via Lemma 3.5 = blind Lemma 2.2); Remark 3.7 |
| Remark L.1 | dropped ("[open]" label invalid); its kurtosis point is the remark after Proposition 7.5 |
| Lemma S, Proposition C | Lemma 4.1, Proposition 4.2 |
| Theorem B (blind D1; blind Lemma A) | Theorem 1; Lemma 5.1 |
| Corollaries B.1, B.2, B.6, B.7 | Corollaries 5.3 (and 1.1), 5.4, 5.5, 5.6 |
| Remarks B.3 (bullets 1, 3, 4), B.5, B.8; Remark B.4 | Remarks 5.8 (1)–(4), 5.9; B.4 not reproduced |
| Lemma 7.4 (tail lemma), Theorem H, Corollaries H.1, H.2 | Lemma 6.1, Theorem 2, Corollaries 6.2 (and 1.2), 6.3 |
| Proposition D, Proposition E | Propositions 7.1, 7.2 |
| Proposition F (§7.1), §7.3 identity, Corollary L.2 | Propositions 7.3, 7.4, 7.5 |
| Lemma 7.2 (doubling), §8 (failed routes) | not reproduced |
| §9 M1, M3 | Problems 1, 3; Problem 2 is the Riesz case of the audit's Diophantine question (revision 1) |

### Contents and status of the results
"Verified" refers to `AUDIT.md`: the hostile audit together with the blind reconstruction. "BEYOND" means beyond the verified
list; these items are listed below for the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote of [NO, Remark at the end of §2]; Question 1 | from the source (`data/src/P113/main.tex`, line 221; p. 4 of arXiv:1701.09114v1) |
| §1.2 | Known results (1)–(5): [Be], [AB], Nazarov's inequality [Na]; [Ka], [KV], [Ki], [KP]; the containing sets in [NO], [Ki, KP]; [AO, Theorems 1, 2]; [Na, §3.5] under the partition condition (3.4) | from `NOTE.md` and `audit_hostile.md` §2.1; (5) in revision 1 is audit 1's block S1 (checked by audit 1 against [Na, §3.5]); see "Weakened or hedged" below |
| Thm 1 | No indicator on Λ + [−W, W] when Λ ∪ (Λ + Λ) is 4W-separated | VERIFIED (hostile audit; blind D1; both paper audits); NEW in its generality; information beyond (3.4) and periodization only for separated sets with full periodizations violating (3.4), and no such Riesz skeleton is known (§1.4) |
| Cor 1.1 = Cor 5.3 | (S1)–(S2) skeletons for every W and (A_j): D* = 0, no indicators, and (for suitable k_j) a singular measure with Fourier transform supported in Λ + [−W, W] | verified (Corollary B.1 with fix 5); the written dilation is BEYOND as written; revision 1 adds that the skeletons constructed for (iii) lie in 4Wℤ and are excluded for every function by Corollary 3.4(a) (audit 2 S2) |
| Thm 2 | No zero divisors in H_{Λ,W} under (S1) | VERIFIED (hostile audit §3.13; blind D4; both paper audits); NEW as far as we can tell; not affected by the scope fixes |
| Cor 1.2 = Cor 6.2, Cor 6.3 | Recurrence of the support; generic modulation nonzero a.e.; {θ : F_θ vanishes off S} closed, null, contains 0 | VERIFIED (Corollaries H.1, H.2, in the 𝕋^ℕ form of fix 15) |
| Lemmas 2.1–2.3 | Fekete; Paley–Wiener facts; amplitudes | standard (constructor Lemma 1.1; blind §1) |
| Lemma 3.1, Cor 3.2, Prop 3.3, Cor 3.4 | Benedicks periodization; (A1); (A2) for c\|S\| < 1; lattice and finite-band exclusions | verified (Proposition A, Corollary A.3); KNOWN in substance (Benedicks), credited; the written route for (A2) is item 6 below |
| Lemma 3.5, Cor 3.6 | Nested intervals; no example for Λ^{[d]} with k_1 ≥ 9W, ratio ≥ 4d + 1, or Riesz skeletons with k_{j+1} ≥ 9j²A_jk_j | (a) verified (blind Lemma 2.2, Theorem 2.3, Remark 2.5(a); audit §2.2); KNOWN (fix 1); (b) in this form BEYOND (the audit's §2.2(c) has (2^{j+2} + 1)A_jk_j) |
| Remark 3.7 | (1) tails; variant of (a) without k_1 ≥ 9W; (2) comparison with [Na, §3.5], failure of (3.4) for Riesz skeletons with (S1) and for Λ^{[d]}, d ≥ 2; (3) H-sets; (4) density zero of the excluded sets | the variant of (a) in the last sentence of (1) = blind Remark 2.5(c); the failure of (3.4) in (2) is audit 1's block S2 (revision 1); the rest BEYOND (items 2–5 below) |
| Lemma 4.1 | (a) separation; (b) \|(Λ + [−W, W]) ∩ I\| ≤ 8W(C_J/k_J)ℓ; (c) k_j ∈ cℕ with (S1), (S2) | verified (Lemma S); the explicit recursion in (c) with k_j ∈ cℕ is BEYOND as written |
| Prop 4.2 | Riesz product ν with ν̂ supported in Λ_1 + [−W, W], W < 1/2 | verified (Proposition C); KNOWN method (Riesz products [Zy], [Pe]) |
| Lemma 5.1 | Convolution blocks h_μ | verified (blind Lemma A) |
| Cors 5.4–5.6 | Bounded perturbations; finitely valued F; \|F\| finitely valued | verified (Corollaries B.2, B.6, B.7) |
| Remarks 5.7–5.9 | Conditions for Riesz skeletons; scope remarks; ℝⁿ | 5.7 refines the constructor's paragraph after Corollary B.7 (BEYOND as worded, item 9 below); 5.8(1) = Remark B.3, first bullet; 5.8(2), (4) = Remark B.3, third bullet; 5.8(3) = Remark B.5; 5.9 = Remark B.8 with fix 6 (the written sketch is BEYOND, item 10) |
| Lemma 6.1 | Zero-one law on 𝕋^ℕ for Fourier support in Box_A | verified (Lemma 7.4); folklore (fix 11) |
| Remark 6.4 | (1) no independence needed; (2) Theorem 2 does not exclude examples; (3) instability of the support condition | (1), (2) from the audit; (3) BEYOND (derived from Corollary 6.3) |
| Prop 7.1 | AO's set Q has D*(Q) = 0; S has periodic gaps; approximate concentration; no exact concentration | verified (Proposition D, with fix 9: κ = 6) |
| Prop 7.2 | Periodic gaps and d_*(spec F) < ε_E(σ) imply F = 0 | verified (Proposition E); minor variant of [AO, Theorem 1]; the written form is item 11 below |
| Prop 7.3 | Circle iteration: indicator of A, \|A\| = 1/4, block count o(X) | verified (Proposition F with fix 7); KNOWN construction (circle version of [NO]); the paragraph after it is item 12 below |
| Prop 7.4 | Norm identity with \|F_0\|² | verified (§7.3 identity with fix 8); the "Consequently" sentence is BEYOND |
| Prop 7.5 | Fourth-moment criterion (⋆) | verified (main conditional statement of Corollary L.2; fix 13); new as far as we can tell, minor; the remark after it is item 14 below |
| §8 | Frontier bullets; Problems 1–3 | from the audit's fixes 2, 3; first bullet and Problem 2 with the paragraph after it are audit 1's blocks S4, S5 (= audit 2 S3) in revision 1; the expectation sentence is labelled ("we expect … we have not proved this") |

### Statements beyond the verified list (flagged for the paper audits)
Both paper audits checked items 1–16 on revision 0 and found no mathematical error. Revision 1 changes items 10, 14 and 16
(audit 1 M1, audit 2 P1, audit 1 S5 = audit 2 S3) and adds to item 3 the failure of (3.4) (audit 1 S2). Text written by the
writer in revision 1, not by an auditor, is limited to the merging of the scope statement (rows 1, 4, 5, 6, 9 and 13 of
`REVISIONS.md`) and the renaming C_J → L_{J,0} in row 7; it uses only Proposition 3.3, Corollary 3.4(a) and Remark 3.7(2).
1. Corollary 3.6(b) in the form k_1 ≥ 9W, k_{j+1} ≥ 9j²A_jk_j, with η_j = 1/(16j²A_j), (33/32)·8j²A_j ≤ 9j²A_j and
   Σ_j A_jη_j = Σ_j 1/(16j²) < 1/8.
2. Remark 3.7(1): the tail statement Λ + [−W, W] ⊂ Λ_{≥j_0} + [−W′, W′], W′ = r_{j_0} + W.
3. Remark 3.7(2): for d ≥ 2, and for Riesz skeletons under (b), the 2j + 1 disjoint intervals k_{j+1} + {0, ±k_1, …, ±k_j} +
   [−W, W] lie in [k_{j+1}/2, 2k_{j+1}), so the dyadic condition of [Na, §3.5] fails (the audit states the failure in §2.1).
4. Remark 3.7(3): for increasing integers k_j and η < 1/2, {P : ‖Pk_j‖ ≤ η for all j} is an H-set.
5. Remark 3.7(4): the skeletons of Corollary 3.6(b), and Λ^{[d]} with ratio ≥ 4d + 2, satisfy (S1) and (S2), so the excluded
   sets have uniform density zero (r_J ≤ (9/8)A_{J−1}k_{J−1} ≤ k_J/8; C_J/k_J ≤ k_1^{−1}∏_{j<J}(3j²)^{−1}; for A_j = d:
   k_J − 4r_J ≥ (4d + 2)k_{J−1}/(4d + 1) > 4W and C_J/k_J ≤ 2^{1−J}/k_1).
6. Proposition 3.3(A2): the written route (u = e^{2πiNt/p}·conj(g_α) has no negative coefficients and vanishes on E; F. and
   M. Riesz plus [Du, Theorem 2.2]); Borel measurability of the exceptional set B.
7. Lemma 4.1(c): the recursion k_J = c(⌊4(r_J + W)/c⌋ + 1 + JC_J), giving C_J/k_J ≤ 1/(cJ).
8. Corollary 5.3: the dilation s = 4W, W′ = 1/4, k_j = sk′_j, and ν̂(ξ) = ν̂′(ξ/s) for the image of ν′ under x ↦ x/s.
9. Remark 5.7: through the inclusions ⋃_{i≤n} iΛ ⊂ ι(Box_{nA}) and ⋃_{i≤n} i(Λ − Λ) ⊂ ι(Box_{2nA}), Corollary 5.5 applies
   when k_J > 4(d − 1)(r_J + W) and Corollary 5.6 when k_J > 8r(r_J + W) (the constructor's condition k_J > 4nr_J + ρ is
   stronger).
10. Remark 5.9: the written sketch for ℝⁿ (the Lipschitz bound of Lemma 2.2 along every line, so that Φ_x is constant along
    every line); in revision 1 with the norm balls μ + B_{2W} (audit 1 M1).
11. Proposition 7.2: Nazarov's Turán-type lemma is used in the weak form sup_I|p| ≤ A(A|I|/|E|)^{n−1} sup_E|p| (the extra
    factor A only weakens it), and the threshold is ε_E(σ) = π²σ²/(18 log(3A/σ)); the written proof (the kernel c_N cos^{2N}(πx),
    J′ = [σ/3, 2σ/3], Fatou over α) should be checked against the constructor's.
12. The interpretation paragraph after Proposition 7.3 (a proof through single fibres must use more than these two properties).
13. Proposition 7.4, "Consequently": sup_J‖F_J‖_2 < ∞ and F_0 ≠ 0 imply Σ_j a_j(t)² < ∞ a.e. (monotone convergence; F_0 ≠ 0
    a.e. since it is entire).
14. The remark after Proposition 7.5: M_J/σ_J⁴ = (35/18)^{|L|} for X_t = β(t)∏_{j∈L}(1 + cos 2πφ_j), and such amplitudes arise
    for the truncated Riesz products F_0∏_{j=J}^{N}(1 + cos 2πk_jt). In revision 1 (audit 2 P1) the hypothesis M_J ≤ Cσ_J⁴
    holds for them only with a constant C growing like (35/18)^{|L|}, instead of "fails".
15. Remark 6.4(3), derived from Corollary 6.3(ii).
16. Problem 2 as an existence question, and the sentence "We expect a positive answer, for instance for Riesz skeletons with
    A_j = 1 whose ratios k_{j+1}/k_j are bounded and whose k_j are chosen generically, but we have not proved this"
    (heuristic, labelled). In revision 1 Problem 2 asks only for Riesz skeletons with (S1), (S2) (audit 1 S5 = audit 2 S3).

### Weakened or hedged relative to the notes
- [Na, §3.5] is quoted with "C depending only on |E| and on the two bounds" of condition (3.4) (revision 1; revision 0 had
  the dyadic bound sup_k|Σ ∩ I_k|), without an explicit form of the constant.
- Nazarov's Turán-type lemma is used in a weak form (item 11 above).
- [NO] and [Ki, KP]: the statement "uniform density 1" is made for the containing sets only; the text says that these
  constructions give no information on the uniform density of the spectrum itself.
- [KV] is described as a nonzero function F (not an indicator) vanishing off a set of finite measure with |ℝ ∖ spec F| = ∞,
  following the description in [NO].
- [AO, Lemma 5] is used with κ = 6 (its explicit sets), not with the stated κ = 1.
- Bibliography: in revision 1 the pages 397–411 of the Russian original of [Ka], the series volume 28 of [HJ] and the
  Russian original of [Ki] (Zap. Nauchn. Sem. POMI 467 (2018), 108–115) are added (audit 1 P7, audit 2 O1 and O2; confirmed
  in zbMATH on 2026-12-08); [LS] is cited in the Russian original only. The pointers "[Kahane 1962, §VI.3]" and "[Zygmund, Vol. I, p. 317]" for the
  nested-interval argument, which could not be checked, were removed in favour of "[Zy, Vol. I, Ch. IX]" (H-sets), and the
  Kahane entry was dropped.
- Nothing in the verified list was weakened.

### References
Eighteen items. Bibliographic data checked in this session on Crossref (the twelve DOIs as printed: [AB], [Be], [HJ], [Ka],
[KV], [Ki], [KP] (Paper No. 33), [Ko], [NO] (Oper. Theory Adv. Appl., *50 Years with Hardy Spaces*, pp. 389–393), [OU1],
[OU2], [Pe]); [AO] and [NO] arXiv identifiers 1711.04131 and 1701.09114 from the arXiv abstract pages (writing session);
[Na], [LS], [Du], [Ru], [Zy] are printed without DOI; their data were not re-checked in this session, except the
chapter and section numbers of [Zy] (below). Revision 1: the Russian-original data of [Ka] and [Ki] and the series volume of
[HJ] were confirmed in zbMATH (open API) on 2026-12-08.
- Locators in cited works and their sources:
  - [NO, Remark at the end of §2; p. 4 of arXiv:1701.09114v1]: `data/src/P113/main.tex`, line 221; the containing set
    Q_0 ∪ ⋃((k_n + 2Q_{n−1}) ∪ (−k_n + 2Q_{n−1})) from the same source.
  - [AO, Theorem 1, Theorem 2, Lemma 5 and the proof of Theorem 2]: as recorded in `NOTE.md` and `audit_hostile.md`.
  - [Na, §3.5] (pp. 53–57 of the Russian original): as recorded in `audit_hostile.md` §2.1.
  - [Du, Theorem 2.2] (boundary function of a nonzero H^p function is nonzero a.e.): the same citation as in
    `paper/sat-composition/STATUS.md`, where it is corroborated by a citing paper.
  - [Zy, Vol. I, Ch. V, §7] (Riesz products, p. 208) and [Zy, Vol. I, Ch. IX] (Riemann's theory; §6 "Sets of uniqueness and sets
    of multiplicity", p. 344): checked against the table of contents of the second edition; H-sets appear in the corresponding
    chapter of the 1935 edition (§§11.12, 11.51).
  - [Ru, Ch. 1]: standard facts on compact abelian groups.

### Reproducibility (`code/`)
`code/checks.py` → `code/checks_out.txt` (9 KB, pure Python, single-threaded, no third-party packages, about 2 s, writes only
to standard output; run as `python3 -B checks.py`). Evidence only. It checks, mostly in exact rational arithmetic:
- Lemma 3.5 and Corollary 3.6: the nested-interval point for perturbed sequences with d = 2 (12 levels, max ‖Pλ‖ = 0.1016 ≤ 1/8)
  and for a Riesz skeleton with A_j = 2 (7 levels, max ‖Pλ‖ = 0.0367);
- Lemma 4.1: the recursion of (c), the separation of Λ + Λ, and the bound of (b) on 300 random intervals (max ratio 0.311);
- Proposition 7.3: the identities ∫G_n = ∫F_{n−1}G_n = 0, ∫G_n² = ½∫F_{n−1}²(1 − F_{n−1})², I_n = I_{n−1} − ∫G_n² and the
  spectral supports exactly for n ≤ 4; 0 ≤ F_4 ≤ 1 on a grid; the block-count bound 3 + 4n(X) + 16(X + 1)/(3n(X)) for R = 1, 3,
  10 and X up to 10¹²;
- the moments E(1 + cos 2πφ)² = 3/2, E(1 + cos 2πφ)⁴ = 35/8;
- the κ = 6 bound for the explicit Amit–Olevskii sets on sampled intervals (max 3.267).

### Audit record
- Revision 0 (2026-12-08): written against `targets/density-zero-spectrum/AUDIT.md` (N161 PARTIAL), with all required fixes of
  the hostile audit and the credits of its literature table. `main.tex` md5 d0f6e5b7af80fca38d7d7f438a80eac6, `main.pdf` md5
  6989ddada2e666aec013191ccefb97c8, 14 pp.
- Paper audit 1 (`AUDIT_paper_1.md`, on revision 0): **PASS WITH FIXES**. Required: S1–S5 (scope relative to Nazarov's
  partition condition (3.4): §1.2(5), Remark 3.7(2), §1.4, §8 first bullet, Problem 2), M1 (Remark 5.9, norm balls), C1
  (description of the sentence before the quote). Optional: P1–P7. No mathematical error in Theorems 1, 2 or their proofs.
- Paper audit 2 (`AUDIT_paper_2.md`, on revision 0, with scripts in `code_audit2/`): **PASS WITH FIXES**. Required: S1
  (abstract scope), S2 (lattice skeletons of Corollaries 1.1 and 5.3), S3 (Problem 2 for Riesz skeletons), C1 (integer N in
  Proposition 7.1), P1 (remark after Proposition 7.5). Optional: O1–O4. No mathematical error in Theorems 1, 2 or their
  proofs.
- Revision 1 (2026-12-08): every required fix of both audits applied with the auditors' texts, merged into one scope statement;
  optional wording and bibliographic items taken or declined as listed in `REVISIONS.md`. `main.tex` md5
  12770e67d3cca47fa024aede222df18d, `main.pdf` md5 da3d1bc7ec8ff2dc6be91e27c85900c1, 15 pp.

### Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 12770e67…, main.pdf md5 da3d1bc7…, 15 pp.).
Credit as recorded in `targets/density-zero-spectrum/AUDIT.md` and the paper audits: Theorem 1 new in its generality (no known Riesz skeleton where it adds
information beyond Nazarov's condition (3.4) or periodization); Theorem 2 (no zero divisors; recurrence) new as far as we can tell; the question open
(N161 PARTIAL). Marked final 2026-12-08 00:58 PT. (A leftover sentence "The paper is not final." from before that date was removed by the coordinator on 2026-12-09; version 1 passed both paper audits.) Credit: Theorem 1 new in its generality,
with information beyond Nazarov's condition (3.4) and the periodization argument only for separated sets whose periodizations
all have full measure (no such Riesz skeleton is known); Theorem 2 (constructor's H) new as far as we can tell and not affected;
Theorem L and Corollary L_d known (Corollary 3.6; Nazarov 1993 §3.5); Propositions 3.3, 4.2, 7.3 known methods; Proposition 7.2
a minor variant of Amit–Olevskii Theorem 1. N161 PARTIAL; the question of Nazarov and Olevskii remains open.
