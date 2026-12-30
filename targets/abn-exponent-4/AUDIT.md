Curated by Paata Ivanisvili

# AUDIT: target `abn-exponent-4` (problem N131; 30 December 2026, PT)

**Subject.** The Amrein–Berthier–Nazarov inequality with the best constant C(E,Σ). Question of the sheet: is the best exponent κ* for all pairs of sets of finite measure equal to π? In the texts S is the set E of the sheet, and "exponent π" means A(S,Σ) = κ(S,Σ)/(2π) ≤ |S||Σ|/2.

## Verdict: all statements below are VERIFIED (hostile audit and blind reconstruction). N131 stays partial

**Main result.** If Σ is a union of at most two intervals, of any lengths and at any distance, then for every ε > 0 there is C(ε) with C(E,Σ) ≤ C(ε)e^{(π+ε)|E||Σ|} for every measurable E of finite measure. The sheet called this case the first open one. **Not proved:** the same for all pairs of finite unions, and uniform constants for sets that are spread over many distant places.

## Texts

The text that both readers had is in the subfolder `audited/` of each part. The text in the part itself is a corrected copy, in which every change is marked [FIX ...].

| Part, text | audited, md5 | corrected copy, md5 | hostile audit (PT) | blind reconstruction (PT) |
|---|---|---|---|---|
| E: `E_two_intervals/constructor_A.md` | 01067e3a18c2568a4f77dbb5f4e11088 | d697de97779788f9cbb67e6759edd98c | `audit_hostile_E1.md`, 10:52–11:38 | `blind_reconstruction_E1.md`, 10:52–13:42 |
| E: `E_two_intervals/near_intervals.md` | 03e16574acd67b1d847bf47509a883de | bd3ee8444a7593866f7b239d5547ab93 | `audit_hostile_E2.md`, 10:52–11:23 | `blind_reconstruction_E2.md`, 11:10–13:35 |
| E: `E_two_intervals/many_intervals.md` | 57ec6d13522443bf7c173bf44345cae7 | 2bcc6a2b403a90e984733d693d5c160c | `audit_hostile_E2.md`, 10:52–11:23 | `blind_reconstruction_E2.md`, 11:10–13:35 |
| B: `B_many_intervals/constructor_B.md` | 96a7c3026afe1f2a9f57a7cb5ef862da | 5d077264da761417ccfa41f5891171d3 | `audit_hostile_B.md`, 10:54–11:15 | `blind_reconstruction_B.md`, 11:12–13:59 |
| R: `R_reflection/limit_theorem.md` | 2024e8a98ceebb9332f4b02bdda1e26e | 3bf98b90a501bf137005335fe375f6f7 | `audit_hostile_R.md`, 10:52–11:50 | `blind_reconstruction_R.md`, 10:52–12:34 |
| R: `R_reflection/weighted_reflection.md` | 0d27366179c889d2b504cb741b2d4ad6 | 077373f265cbe6099ce49650fe192cd3 | `audit_hostile_O2.md`, 11:23–11:50 | `blind_reconstruction_O2.md`, finished 12:34 |
| O: `O_one_set/one_set.md` | 91d220d210439676c6b9f249668d505b | 24af3f396fd596fe23da60dda5af5f9b | `audit_hostile_O1.md`, 11:26–11:55 | `blind_reconstruction_O1.md`, 11:36–11:53 |
| D: `D_bound/BOUND_FINAL_D.md` | ccfd41e94a2de12bdfe7d1784dcee6d8 | e0af3c1f5ef2b57ae7d45f2eec5ade6a | `audit_hostile_D.md`, 12:35–13:15 | `blind_reconstruction_D.md`, 12:51–13:21 |

Reports (md5): `E_two_intervals/audit_hostile_E1.md` f4a0198e059b92a2f1c6abb9fa498cf4; `E_two_intervals/blind_reconstruction_E1.md` 73f652902ad82186c1ee6ea91bacc9ba; `E_two_intervals/audit_hostile_E2.md` 6d53b649b82f1f1018b37c597a58123f; `E_two_intervals/blind_reconstruction_E2.md` 41db6680f0490f8f2b0338185198fc1a; `B_many_intervals/audit_hostile_B.md` 7cb17dee4607ebb6086c6d343d6fcfee; `B_many_intervals/blind_reconstruction_B.md` 364ed160be76078f7172cf6198d8fea2; `R_reflection/audit_hostile_R.md` c9c87131cbf4da620c811760c5d07795; `R_reflection/blind_reconstruction_R.md` 281508d51880e6f826dc3cb15e6e981f; `R_reflection/audit_hostile_O2.md` 92c8ec50b2a233318bfac6f7ef7fa690; `R_reflection/blind_reconstruction_O2.md` 2d9a1385847ddb12f2ad11deb47518e7; `O_one_set/audit_hostile_O1.md` 07fbeeb9187fc351e3bcfd76cfbc48bf; `O_one_set/blind_reconstruction_O1.md` e2a0d8d46b0ffa71ada4739eff2de450; `D_bound/audit_hostile_D.md` 0e5daf95a2912700a591076a24a251a7; `D_bound/blind_reconstruction_D.md` 7150ed71e58b709f2dce2317bfac0635.

## Claims and verdicts

Level 1: the blind reader had only the statements. Level 2: he had also a list of the main steps, without proofs (`blind_level2_*.md`).

| Claim | Letter on the sheet | Hostile audit | Blind reconstruction |
|---|---|---|---|
| E, Main Theorem: two intervals against every set (computer-assisted) | (a) | VALID | PROVED, level 2; shorter proof, one inequality in place of three cases, own certificate |
| E, Theorem 1, Corollary 1: gaps at least the mean of the two longest lengths | contained in (d) | VALID | PROVED, level 1 |
| E, Theorems 2 to 7, Corollaries 8, 9 (tools and special cases) | not listed | VALID; Theorem 4: one program was missing | T2, T3, T7 PROVED (level 2), the others not in the statements |
| E, Corollary 10: two intervals and short ones | (f) | VALID | not in the statements; follows from (a) and Theorem 1 of `abn-exponent-3` |
| E, Theorem 15, Corollary 16: N components of different lengths | (d) | VALID | PROVED, level 1 |
| E, Theorem 12, Proposition 13: sets that nearly fill an interval; uniformity | (e), reductions (i) | VALID | PROVED, level 1 |
| E, Corollary 14: sets that nearly fill two intervals | (e) | VALID, given the Main Theorem | PROVED, level 2 |
| E, Theorem 17, Corollary 18: clusters | (g) | VALID | PROVED, level 1 |
| B, Theorem 14 (Claim 16): exponent κ(b,h), best possible for all numbers of intervals | gaps (i) | VALID WITH FIXES (one step) | PROVED, level 1 |
| B, Theorem 15 (Claim 17): equal lengths, equal gaps | (c) | VALID | PROVED, level 1 |
| B, Theorem 16 (Claim 18): every component at least a quarter | (b) | VALID; all numbers confirmed in ball arithmetic | PROVED, level 1 (numbers in double precision) |
| B, Theorems 10 to 13 | contained in (a), (d), (e) | VALID | not in the statements |
| R, reflection theorem and Corollary; Theorem Rw, Theorem W, Corollaries W1, W2 | (h) | VALID WITH FIXES (one hypothesis in Lemma 2) | PROVED, level 2 |
| O, Lemma 24, Theorem 19, Theorem 21: reduction to one set | reductions (ii) | VALID; the hypothesis of Theorem 21 is not proved | PROVED, level 1 |
| D, Theorem 1, Corollary 2, Lemma 3: bounds for short clusters that do not depend on the partner | gaps (ii) | VALID | PROVED, level 1 |

## Fixes of the hostile audits (all carried out in the corrected copies)

| Audit | What was changed |
|---|---|
| E1 (1–7) | Theorem 5: names of the two intervals; Theorem 4: the missing program `cert22.py` and a second one; the principle of Phragmén and Lindelöf for profiles with jumps; condition (β) in 9.9 with max{0,·}; Corollary 9 is about fixed shapes; programs of the numerical tests added |
| E2 (1–6) | short explanations in Lemma 14, Lemma 21, Theorem 12; two remarks that a statement uses the Main Theorem |
| B (1–4) | **Theorem 14(a): the choice of the set Ω was not justified; the corrected step is shorter.** "Sharp" means: best possible for all numbers q of intervals; for fixed q the exponent can be smaller. Three constants in lines that have enough room. Credit to Slepian and Reznikov |
| R (1–8) | **Lemma 2 needs the hypothesis ‖G‖₂ ≤ e^{Kt} in its second case; it is true where the lemma is used.** The statement of Theorem R speaks of a subsequence; ranges in (1.3) to (1.5); a complete proof of the determinant inequality in 7c in place of a quotation |
| O2 (1–5) | the same hypothesis in Lemma 2w; steps of positive length; two limits written out |
| O1 (1–6), D (1–6) | short additions; no statement is changed |

## What the integrator did

1. All eight texts, the seven hostile audits and the shorter proof of the Main Theorem in `blind_reconstruction_E1.md` (C1 to C6) were read completely; the proofs were followed, but not every formula was derived again. Of the other blind reports the verdicts, the summaries and the remarks to the author were read. No contradiction between a text and a report was found.
2. **Certificates.** The six programs of text E, the program of the hostile auditor and the certificate of the blind reader were run again (`E_two_intervals/code/certificates_output.txt`, `code_blind_E1/cert_FI_output.txt`): same numbers of boxes, all passed.
3. **The tables of text B** were checked with an own program in ball arithmetic (`B_many_intervals/code_integration/check_tables.py`): all 19 rows and the other numbers in Theorems 13, 15 and 16. All digits agree with those of the hostile auditor, whose program was not in the exchange folder. The smallest margin in Theorem 16 is 5.03 per cent.
4. The example against the pointwise inequality (E, Section 10) was computed again with the program of the hostile auditor: 0.02125, 0.02968, 0.03935, 0.04440, 0.05243 for t = 10, 14, 17, 20, 23. This is numerical evidence, no proof.
5. Reznikov's paper was opened: Theorem 2.3 is as quoted.

## Remarks of the integrator (short, one reader only)

**R1. (h) for every measurable E.** The audited Corollary W1 is about finite unions. Let K be a finite union with a component [a,b] that satisfies (W1), (W2). For small h > 0 let K_h be the union of K+[−h,h] and [a−3h,b+3h]. Its long component has the length l+6h, its reaches are e_R−2h, e_L−2h (or 0), its first gaps are g_R−4h, g_L−4h. So (W1) holds, and (W2) holds because 3(e_R−2h) ≤ l+2g_R−6h ≤ (l+6h)+2(g_R−4h). Corollary W1 for K_h gives A*(K+[−h,h]) ≤ ½|K_h|, hence A*₊(K) ≤ ½|K|. Lemma 23 of `many_intervals.md` gives the statement on the sheet, with a constant that depends on K and ε.
**R2. The kinds (b), (c), (h) as clusters in (g).** Theorem 17 needs A*₊(K_i) ≤ ½|K_i|. If all components of K have lengths ≥ ¼|K|, the same is true for K+[−h,h], because the number of components is at most 4. Equal lengths and equal gaps are also kept. For (h) see R1. So Theorems 15 and 16 of text B and Corollary W1 can be used for K+[−h,h] and h → 0.
**R3. Theorem 21(b) in the form of the sheet.** d(T) ≥ h(T) means αm(T)+β ≤ ½ for an admissible pair (α,β) of the same set T. With m(S) ≤ m(Σ) the proof is one line.
**R4. Separated pieces.** With h = 2b/√η one has κ(b,h) ≤ (1+η/8)πb for 0 < η ≤ 1 (Θ(t) = 1+π²/(24(1+t)²)+…; the largest value of (κ/(πb)−1)/η is 0.103). So Theorem 14 of text B contains the earlier statement on separated pieces with an explicit distance.

## Not audited, not claimed

Parts I to IV, Theorem 8 and Proposition 9 of `constructor_B.md` (the hostile auditor read Proposition 4 and Theorem 5(a)); Section 21 of `many_intervals.md` and Section 26 of `one_set.md` (numerical evidence, plans); all numerical tests. The programs of the unaudited parts of text B are not in this folder. The texts NOISE, DEFECT, LOCAL_NOISE, CLOSING_GAPS and SUP_ARGUMENT of the same line are being checked at the moment and are not part of this folder.

## What this means for the question

Answered: one of the two sets has at most two components, or belongs to one of the classes (b) to (h) of the sheet. Open: (A) κ(E,Σ) ≤ π|E||Σ| for two general finite unions with at least three components each; (B) constants that do not depend on K for sets in K intervals. By Theorem 21 question (A) is a question on one set; its hypothesis fails with the bounds of `one_set.md` for some explicit sets by about 0.02, and the better bounds of part D repair these examples (numerical).
The pointwise inequality that the sheet and the paper `abn-short-intervals` (Question 1.6 there) proposed as a route is probably false; only the inequality for the maximum is needed.

## Known and new

Known: Nazarov (1993) and Jaming (2007), exponential bounds with constants that are not sharp; one interval (Abreu and Speckbacher 2026, preprint); periodic unions of intervals against an interval (Slepian 1978, Reznikov 2010); two intervals of equal length (`abn-two-intervals`). New as far as we can tell (short searches of the auditors, 30 December 2026): all statements in the table above. Tools: Boole's map, comb functions, rearrangement inequalities, polarization, Loewner's equation, the L² theorem for ∂̄ in vector bundles, Wiener–Masani factorization.

*Names in the texts.* "Round 3" is `../abn-exponent-3/constructor_A.md`. "[L]" and limit_theorem.md are in `R_reflection`; constructor_A.md, near_intervals.md, many_intervals.md in `E_two_intervals`; one_set.md in `O_one_set`. "The sheet" is `problems/N131-…/problem.tex` in its version before this package. In file names of the reports O2 belongs to part R, and D was called BOUND. In the programs only one path was changed (`code_blind_E1/slit.py`), and three output files got a first line.

## Recorded

30 December 2026, 14:47 PT. This folder was published in commit fdc414e0a (14:39 PT). Entered: `problems.yaml` (N131), `catalog/openness/E1_uncertainty.md` (P005-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N131 stays **partial**, literature status STILL OPEN; no count changed.
