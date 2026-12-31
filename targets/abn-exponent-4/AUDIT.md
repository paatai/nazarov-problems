Curated by Paata Ivanisvili

# AUDIT: target `abn-exponent-4` (problem N131; 30 December 2026, PT)

**Subject.** The Amrein–Berthier–Nazarov inequality with the best constant C(E,Σ). Question of the sheet: is the best exponent κ* for all pairs of sets of finite measure equal to π? In the texts S is the set E of the sheet, and "exponent π" means A(S,Σ) = κ(S,Σ)/(2π) ≤ |S||Σ|/2.

## Verdict: all statements below are VERIFIED (hostile audit and blind reconstruction). N131 stays partial

**Main result.** If Σ is a union of at most two intervals, of any lengths and at any distance, then for every ε > 0 there is C(ε) with C(E,Σ) ≤ C(ε)e^{(π+ε)|E||Σ|} for every measurable E of finite measure. The sheet called this case the first open one. **Not proved:** the same for all pairs of finite unions, and uniform constants for sets that are spread over many distant places.

**Parts S, N, L** (added on 30 December 2026, after the first publication of this folder): tools for the general finite case. Theorem R1 in part S is an implication; its hypothesis on every set T is not proved. So these parts do not settle a new class of pairs.

**Parts U, P, Q, F** (added on the evening of 30 December 2026). *Part U* is about question (B), one constant for all measurable sets. Without any hypothesis: a localization inequality for all pairs of measurable sets, and bounds for sets with any number of pieces against several kinds of sets. **Under the hypothesis (FC), that is, if κ(E,Σ) ≤ π|E||Σ| for all pairs of finite unions (question (A), not proved):** the exponent π with uniform constants for further kinds of pairs (Theorems U4, U13, Corollary U8). One constant C(ε) for all pairs of measurable sets is not proved, also not under (FC). *Parts P, Q, F* are three more tools for question (A); they do not settle a new class of pairs of finite unions.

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
| S: `S_supremum/CLOSING_GAPS_FINAL_A.md` | e1208ae17b4350ad155d65e8ca46648e | cd811fadc4b699be349dfe5ec7626955 | `audit_hostile_A5.md`, 14:06–14:42 | `blind_reconstruction_A5.md`, 14:06–14:45 |
| S: `S_supremum/SUP_ARGUMENT_FINAL_A.md` | 23279b9a9db921e2bf8660af07bf9c83 | 4aef2f70fcf29ff27a13b870cfe9b41e | `audit_hostile_A5.md`, 14:06–14:42 | `blind_reconstruction_A5.md`, 14:06–14:45 |
| N: `N_noise/NOISE_FINAL_D.md` | a66c23e44a12d23bad400e87889bbc57 | 6572dc5caba8e34004101bf4b1dd6e49 | `audit_hostile_D2.md`, 14:06–14:38 | `blind_reconstruction_D2.md`, 14:06–14:22 |
| N: `N_noise/DEFECT_FINAL_D.md` | bce84d027f81f66b8b42684adab286c7 | 636f3b3e6915e111d6c8d0a526e3ce6a | `audit_hostile_D2.md`, 14:06–14:38 | `blind_reconstruction_D2.md`, 14:06–14:22 |
| L: `L_local_noise/LOCAL_NOISE_E.md` | ce055ef08ae12e033bd15b3796706f08 | 89a86eca75676db770698937c97cfd5d | `audit_hostile_LN.md`, 14:06–14:17 | `blind_reconstruction_LN.md`, 14:07–14:20 |
| U: `U_uniformity/uniformity_v2.md` | c926a6576ec0b3c802dc2427d4abeefb | 194ceaad160cd16b217eae44a2e1e7d7 | `audit_hostile_U.md`, 15:25–15:42 | `blind_reconstruction_U.md`, 15:25–15:46 |
| P: `P_point_reflection/POINT_REFLECTION_v2.md` | f6517e61ac3970ec4e94dd1fd7cb1903 | 5924404eaebbe321e3ac2b06827aa4c8 | `audit_hostile_PR.md`, 15:25–16:00 | `blind_reconstruction_PR.md`, 15:29–15:54 |
| Q: `Q_blocks/BLOCKS_v2.md` | 440c733a9325fce2aaea88f63d8755b0 | 5d9bd98dfb4261a6d710959af6083568 | `audit_hostile_BLOCKS.md`, 15:46–16:00 | `blind_reconstruction_BLOCKS.md`, 15:51–15:54 |
| F: `F_far_contents/FAR_CONTENTS_v2.md` | d358b01d534118734453c4623ae42e2b | 2fc545ae2e56d05af1f18ff2f240ea52 | `audit_hostile_FAR.md`, 15:44–15:58 | `blind_reconstruction_FAR.md`, 15:44–15:50 |

Reports (md5): `E_two_intervals/audit_hostile_E1.md` f4a0198e059b92a2f1c6abb9fa498cf4; `E_two_intervals/blind_reconstruction_E1.md` 73f652902ad82186c1ee6ea91bacc9ba; `E_two_intervals/audit_hostile_E2.md` 6d53b649b82f1f1018b37c597a58123f; `E_two_intervals/blind_reconstruction_E2.md` 41db6680f0490f8f2b0338185198fc1a; `B_many_intervals/audit_hostile_B.md` 7cb17dee4607ebb6086c6d343d6fcfee; `B_many_intervals/blind_reconstruction_B.md` 364ed160be76078f7172cf6198d8fea2; `R_reflection/audit_hostile_R.md` c9c87131cbf4da620c811760c5d07795; `R_reflection/blind_reconstruction_R.md` 281508d51880e6f826dc3cb15e6e981f; `R_reflection/audit_hostile_O2.md` 92c8ec50b2a233318bfac6f7ef7fa690; `R_reflection/blind_reconstruction_O2.md` 2d9a1385847ddb12f2ad11deb47518e7; `O_one_set/audit_hostile_O1.md` 07fbeeb9187fc351e3bcfd76cfbc48bf; `O_one_set/blind_reconstruction_O1.md` e2a0d8d46b0ffa71ada4739eff2de450; `D_bound/audit_hostile_D.md` 0e5daf95a2912700a591076a24a251a7; `D_bound/blind_reconstruction_D.md` 7150ed71e58b709f2dce2317bfac0635; `S_supremum/audit_hostile_A5.md` 7835bd5d6465bd1c8988deb035ae0ad9; `S_supremum/blind_reconstruction_A5.md` 7e627045abf295aae359fc6b70acff30; `N_noise/audit_hostile_D2.md` 4ec33fc98828d6960bc4273d19c18c9b; `N_noise/blind_reconstruction_D2.md` 0fc37f704c8639b80e83cdea5eb8f3df; `L_local_noise/audit_hostile_LN.md` c28642a5575b0ee92c145327fdd76738; `L_local_noise/blind_reconstruction_LN.md` eb43455a680399a7c4edc8208bd19666; `U_uniformity/audit_hostile_U.md` 31d15ab2bcd40f1c71560ef0618e90a8; `U_uniformity/blind_reconstruction_U.md` 8a9c891f109e927986254c0bb6fd282c; `P_point_reflection/audit_hostile_PR.md` b7eef2a8705fc6bbd1ec2cc476605e79; `P_point_reflection/blind_reconstruction_PR.md` 96dfef721703369ce78ab1b91f751a5c; `Q_blocks/audit_hostile_BLOCKS.md` bda5382c4f8872d557df3a4ca3b5cdbd; `Q_blocks/blind_reconstruction_BLOCKS.md` 48be9f3b62edfd97c1e3ca276f00bb35; `F_far_contents/audit_hostile_FAR.md` 445a08f1eccf82bcea4390b6d8c308db; `F_far_contents/blind_reconstruction_FAR.md` e8174d53ff4642cf4fc2912fdf07f04e. In the parts U, P, Q, F the corrected copy is called version 2 (`..._v2.md`), and the audited text in `audited/` is version 1.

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
| S, Lemma 1, Theorem R1: argument with the supremum over all pairs (an implication, its hypothesis is not proved) | tools | VALID WITH FIXES (S1, S2: two conditions were added) | PROVED, level 1, with the quoted rules as black boxes |
| S, Lemma G, Corollary G1: closing of gaps | tools | VALID | Lemma G PROVED, level 1; the corollary consists of special cases |
| S, Lemma E: reflection with filling | not stated; used in condition (G2) of Theorem R1 | VALID | (a), (b) PROVED from Theorem W of part R (this step: level 1); (c) not in the statements (elementary algebra) |
| N, NOISE, Theorem 1: short pieces in any number | tools, dust (i) | VALID | PROVED, level 1 |
| N, NOISE, Theorem 2: version for the transplantation bound | not stated | VALID | PROVED, level 1 |
| N, DEFECT, Lemma 8δ, Theorem 1δ: bounds for partners with small defect | tools, named only | Lemma 8δ VALID; Theorem 1δ VALID WITH FIXES (D1, D2: two missing steps) | PROVED, level 1 |
| N, DEFECT, Lemma 9: only partners with small defect remain | tools, with its complete proof | VALID | not in the statements (one line) |
| L, Theorem E1: clusters in any number, the distance to the nearest longer one counts | tools, dust (ii), (iii) | VALID WITH FIXES (I1 to I4, I6: short steps of the proof) | PROVED, level 1 |
| U, Theorem U7: localization, for all pairs of measurable sets | uniformity, localization | VALID (with a factor 1+ε) | PROVED, level 1, in a sharper form: factor 1, windows of length 8ℓ, constant log 2; this form is on the sheet |
| U, Theorem U10 and the example of its sharpness: any number of separated pieces against N intervals | uniformity, (i) | VALID | PROVED, level 1; the example in another form |
| U, Theorem U12 with Corollaries (a), (b): one porous scale; two porous sets | uniformity, (ii), (iii) | VALID | PROVED, level 1 |
| U, Theorem U1, Proposition U2: reduction to few places; quantitative reduction to finite unions | uniformity, (iv) (from U1) | VALID | PROVED, level 1 |
| U, Lemma R, Theorem U9: removal of pieces with explicit constants; coarse and fine structure | not stated | VALID | PROVED, level 1 |
| U, Proposition U11: removal against an arbitrary set | not stated | VALID | not in the statements |
| U, Theorem U4 with Lemma D: dust of small measure. **Conditional on (FC)** | uniformity, (v) | VALID | U4 PROVED, level 1, by a different proof |
| U, Theorem U13: isolated pieces in both sets. **Conditional on (FC)** | uniformity, (vi) (the example after U13) | VALID | the example PROVED, level 1; the general form with hypothesis (H) was not in the statements |
| U, Corollary U8 with its example: pairs with one good scale. **Conditional on (FC)** | uniformity, (vii) (the example) | VALID | PROVED, level 1, with an absolute R and without the term εT |
| U, Section 2: a refuted idea (Claim U3 of the blind statements) | not stated | not in the list of verdicts | PROVED, level 1 |
| U, Section 6: each of (X1) with (FC), and (X2) alone, implies κ* = π. (X1), (X2) are not proved | uniformity, sufficient conditions | implications correct | not in the statements |
| P, Theorem P: reflection to one point | tools, reflection to one point | VALID WITH FIXES (I1: one step) | PROVED, level 1, from the reflection theorem of part R |
| P, Theorem J⁺, Corollary: one long component, arbitrary near part, any far part | tools, named only | VALID; Corollary: one sentence (I3) | PROVED, level 1 |
| Q, Theorem Q, Corollaries 1 to 3: arbitrary blocks of the second set | tools, blocks | VALID; (b): one line (B1) | PROVED, level 1, from the reflection theorem of part R |
| Q, formula (2.1): pairs with long components | not stated | VALID WITH FIXES (B2: the class of functions in the hypothesis) | not in the statements |
| F, Lemmas 1 and 2, Theorem 3: far groups of components | tools, far groups | VALID; Theorem 3 WITH FIXES (F1, F2) | PROVED, level 1 |
| F, Corollary 4: explicit form | not stated | VALID | not in the statements |
| F, Corollary 5: far part against far part | not stated | VALID WITH FIXES (F3, F4) | the algebra PROVED for λ, λ′ ≥ 0; **false for λ′ < 0**, the sign condition is now in the text |

## Fixes of the hostile audits (all carried out in the corrected copies)

| Audit | What was changed |
|---|---|
| E1 (1–7) | Theorem 5: names of the two intervals; Theorem 4: the missing program `cert22.py` and a second one; the principle of Phragmén and Lindelöf for profiles with jumps; condition (β) in 9.9 with max{0,·}; Corollary 9 is about fixed shapes; programs of the numerical tests added |
| E2 (1–6) | short explanations in Lemma 14, Lemma 21, Theorem 12; two remarks that a statement uses the Main Theorem |
| B (1–4) | **Theorem 14(a): the choice of the set Ω was not justified; the corrected step is shorter.** "Sharp" means: best possible for all numbers q of intervals; for fixed q the exponent can be smaller. Three constants in lines that have enough room. Credit to Slepian and Reznikov |
| R (1–8) | **Lemma 2 needs the hypothesis ‖G‖₂ ≤ e^{Kt} in its second case; it is true where the lemma is used.** The statement of Theorem R speaks of a subsequence; ranges in (1.3) to (1.5); a complete proof of the determinant inequality in 7c in place of a quotation |
| O2 (1–5) | the same hypothesis in Lemma 2w; steps of positive length; two limits written out |
| O1 (1–6), D (1–6) | short additions; no statement is changed |
| A5 (S1–S5, C1, C2) | **Condition (G4) of Theorem R1 needs b ≤ ½−c_0; rule (B1) is for true bounds only.** Simplification S3: the second inequalities in (G1) and (G2) are not needed. S4: compared with the source, nothing had to be changed (see below). Short explanations |
| D2 (D1–D3, N1–N3) | **Theorem 1δ: no error term is allowed for small q, because the weight is 1/q; and the bounds are needed for slightly larger sets, whose defect may be larger.** The end points of the long cluster in Theorem 2 of NOISE; three explanations |
| LN (I1–I9) | **Convergence only in L¹ of bounded intervals (this is sufficient); R_1 does not depend on ε; the numbers g and c change for slightly larger sets.** The intervals U_k have disjoint closures; a factor ½ and a misleading word in the remarks; two sentences of Section 6 |
| U (R1–R13) | no gap; short additions with the texts of the auditor. The most useful ones: the constants in Proposition U11 (R4), ε = 1 in Theorem U10 (R5), a proof of the example with explicit constants (R6), the order of the constants in Theorem U13 (R9); one letter with two meanings is changed (R13) |
| PR (I1–I6) | **I1: reflections to the left and to the right need one and the same small enlargement s(t) of the set; the proof said only "apply the theorem to −S".** I3: uniformity in the Corollary. I4: a sentence of Example (1) was false for x_1 > 0. The range in a remark, two digits |
| BLOCKS (B1–B4, B6) | **B2: the hypothesis of (2.1) is needed for a larger class of functions.** B1: the reflections are used for all points outside S. B3: two conditions in the guide at the end of Section 2, which is not a theorem |
| FAR (F1–F4, W1) | **F1: the definition of a good set. F2, F3: which numbers are meant after small enlargements of the sets. F4: the system in Corollary 5 needs an a-priori bound. W1: these bounds must not be multiplied by θ in the argument with the supremum.** Six wrong digits; the sign condition of the blind reader |

## What the integrator did

1. All eight texts, the seven hostile audits and the shorter proof of the Main Theorem in `blind_reconstruction_E1.md` (C1 to C6) were read completely; the proofs were followed, but not every formula was derived again. Of the other blind reports the verdicts, the summaries and the remarks to the author were read. No contradiction between a text and a report was found.
2. **Certificates.** The six programs of text E, the program of the hostile auditor and the certificate of the blind reader were run again (`E_two_intervals/code/certificates_output.txt`, `code_blind_E1/cert_FI_output.txt`): same numbers of boxes, all passed.
3. **The tables of text B** were checked with an own program in ball arithmetic (`B_many_intervals/code_integration/check_tables.py`): all 19 rows and the other numbers in Theorems 13, 15 and 16. All digits agree with those of the hostile auditor, whose program was not in the exchange folder. The smallest margin in Theorem 16 is 5.03 per cent.
4. The example against the pointwise inequality (E, Section 10) was computed again with the program of the hostile auditor: 0.02125, 0.02968, 0.03935, 0.04440, 0.05243 for t = 10, 14, 17, 20, 23. This is numerical evidence, no proof.
5. Reznikov's paper was opened: Theorem 2.3 is as quoted.
6. **Parts S, N, L.** The five texts, the three hostile audits and the blind reports A5 and D2 were read completely; of the blind report LN the verdicts, the summary and the last part. No contradiction was found. (a) *Two statements that the hostile auditor A5 could not open were compared with the source.* The bound (S2) in Lemma 13 of `near_intervals.md` holds for every bounded function ℓ ≥ 0 that is monotone on each side of B, without a condition on its size; so it covers the bounds θβ_j > ½ and majorants that are different on the two sides. Theorem 1 of NOISE has no bounds of other components as input. So the condition that the hostile auditor names for Theorem R1 is satisfied. The rules (B1) to (B3) agree with `BOUND_FINAL_D.md`. (b) *The formulas of the sheet were tested in the form in which they are printed*, with an own program (`N_noise/code_integration/check_statements.py`): if E is an interval, the exponents are known exactly, and every bound gives a necessary condition. About 31,000 conditions for random clusters: none is violated; the largest quotient is .998, in the limit of large distances, where the bounds are sharp for trivial reasons. Closing of gaps: 1,500 pairs of sets. (c) Ten programs of the readers were run again in their new places, with the results of the reports.
7. **Parts U, P, Q, F.** The four texts, the four hostile audits and the four blind reports were read completely. No contradiction was found, except for the sign condition in Corollary 5 of part F. (a) *The fix I1 was compared with `limit_theorem.md`, Section 3, which the auditor did not have:* s(t) is chosen there from the integrals of log det 𝒦_s, which do not change under x → −x; so the same s(t) serves both directions. The blind reader avoids this point by another argument (Lemma 1 of `blind_reconstruction_PR.md`). (b) *The localization inequality is on the sheet in the sharper form of the blind reader, with its complete proof* (Lemmas W and U7′ of `blind_reconstruction_U.md`); this proof was checked line by line. (c) Own programs: `U_uniformity/code_integration/check_uniformity.py` (the localization inequality in the printed form for 780 random cases; the example of sharpness, same values as those of the auditor), `F_far_contents/code_integration/check_far.py` (formula (3.2), the corrected digits, the function in Lemma 1, Corollary 4 for 150 random configurations, largest quotient .999). (d) Programs of the readers were run again in their new places, with the results of the reports. The programs of the hostile auditor of part F were not in the exchange folder. (e) *Literature:* for sets that are porous on all scales the boundedness in Corollary (b) of Theorem U12 is known, see "Known and new".

## Remarks of the integrator (short, one reader only)

**R1. (h) for every measurable E.** The audited Corollary W1 is about finite unions. Let K be a finite union with a component [a,b] that satisfies (W1), (W2). For small h > 0 let K_h be the union of K+[−h,h] and [a−3h,b+3h]. Its long component has the length l+6h, its reaches are e_R−2h, e_L−2h (or 0), its first gaps are g_R−4h, g_L−4h. So (W1) holds, and (W2) holds because 3(e_R−2h) ≤ l+2g_R−6h ≤ (l+6h)+2(g_R−4h). Corollary W1 for K_h gives A*(K+[−h,h]) ≤ ½|K_h|, hence A*₊(K) ≤ ½|K|. Lemma 23 of `many_intervals.md` gives the statement on the sheet, with a constant that depends on K and ε.
**R2. The kinds (b), (c), (h) as clusters in (g).** Theorem 17 needs A*₊(K_i) ≤ ½|K_i|. If all components of K have lengths ≥ ¼|K|, the same is true for K+[−h,h], because the number of components is at most 4. Equal lengths and equal gaps are also kept. For (h) see R1. So Theorems 15 and 16 of text B and Corollary W1 can be used for K+[−h,h] and h → 0.
**R3. Theorem 21(b) in the form of the sheet.** d(T) ≥ h(T) means αm(T)+β ≤ ½ for an admissible pair (α,β) of the same set T. With m(S) ≤ m(Σ) the proof is one line.
**R4. Separated pieces.** With h = 2b/√η one has κ(b,h) ≤ (1+η/8)πb for 0 < η ≤ 1 (Θ(t) = 1+π²/(24(1+t)²)+…; the largest value of (κ/(πb)−1)/η is 0.103). So Theorem 14 of text B contains the earlier statement on separated pieces with an explicit distance.
**R5. The list of what is missing (sheet, uniformity, (2)).** Let (FC) hold and κ* > π. By the definition of κ* there are ε > 0 and pairs with T_n = |E_n||Σ_n| → ∞ and C(E_n,Σ_n) ≥ e^{(π+ε)T_n} (T_n → ∞, because C ≤ A_δe^{(8log 2+δ)T}). If for some K one of the two sets were, for infinitely many n, contained in K intervals of length at most K times its measure up to a part of relative measure θ(ε/2,K), then Theorem U4 with ε/2 would give C(E_n,Σ_n) ≤ C(ε/2,K)e^{(π+ε/2)T_n}, a contradiction for large n.
**R6. (iv) on the sheet** is Theorem U1 with exchanged roles and ℓ = |Σ|: then T/ℓ = |E|, and |E+[0,|E|]| ≤ K(K+1)|E|. **(iii) on the sheet** is Corollary (b) of Theorem U12; C(E,Σ) ≤ 2/δ ≤ 2e^X.

## Not audited, not claimed

Parts I to IV, Theorem 8 and Proposition 9 of `constructor_B.md` (the hostile auditor read Proposition 4 and Theorem 5(a)); Section 21 of `many_intervals.md` and Section 26 of `one_set.md` (numerical evidence, plans); all numerical tests. The programs of the unaudited parts of text B are not in this folder. In the parts S, N, L: the hypothesis of Theorem R1, and Section 6 of `LOCAL_NOISE_E.md` (how the theorem is used). In part U: the hypothesis (FC), the statements (X1), (X2), (FC_𝕋) (so also Proposition U5, which assumes (FC_𝕋)), the conjecture (TB) and the numerical observations. In part Q: the last paragraph of Section 2, a guide. *Claim U14* in `U_uniformity/blind_statements_U.md` (sets with a regular structure at any number of scales) was proved by the blind reader, but it was not in the text that the hostile auditor had. So it has one check only; it is not contained in `uniformity_v2.md` and is not claimed on the sheet.

## What this means for the question

Answered: one of the two sets has at most two components, or belongs to one of the classes (b) to (h) of the sheet. Open: (A) κ(E,Σ) ≤ π|E||Σ| for two general finite unions with at least three components each; (B) constants that do not depend on K for sets in K intervals; the exact list of what is missing for κ* = π is in the section "Uniformity" of the sheet. By Theorem 21 question (A) is a question on one set; its hypothesis fails with the bounds of `one_set.md` for some explicit sets by about 0.02, and the better bounds of part D repair these examples (numerical). Theorem R1 of part S is a form of this reduction in which the bound ½|K| may be used for every cluster K of the set, as if the answer were known for K. The parts N and L give bounds for sets with many small pieces. Whether every set satisfies one of the conditions of Theorem R1 is not decided here.
The pointwise inequality that the sheet and the paper `abn-short-intervals` (Question 1.6 there) proposed as a route is probably false; only the inequality for the maximum is needed.

## Known and new

Known: Nazarov (1993) and Jaming (2007), exponential bounds with constants that are not sharp; one interval (Abreu and Speckbacher 2026, preprint); periodic unions of intervals against an interval (Slepian 1978, Reznikov 2010); two intervals of equal length (`abn-two-intervals`). New as far as we can tell (short searches of the auditors, 30 December 2026): all statements of the parts E, B, R, O, D in the table above. Tools: Boole's map, comb functions, rearrangement inequalities, polarization, Loewner's equation, the L² theorem for ∂̄ in vector bundles, Wiener–Masani factorization. Parts S, N, L: the closing of gaps is a simple consequence of a known method (comparison of multiple integrals for exit times: Brascamp, Lieb and Luttinger 1974; Bañuelos, Latała and Méndez-Hernández 2001; related: Beurling's shove theorem, contractions and logarithmic capacity), and the argument with the best constant θ is a standard one; its use here was not found elsewhere. The bounds for dust are new as far as we can tell. Part U: if both sets are porous on all scales (for example steps in the construction of Cantor sets), the boundedness in Corollary (b) of Theorem U12 is known: J. Bourgain, S. Dyatlov, Ann. of Math. 187 (2018), 825–867, Proposition 3.3 (regular sets), and S. Dyatlov, L. Jin, Acta Math. 220 (2018), 297–339, Lemma 5.4 (porous sets are contained in regular ones); Theorem U12 needs only the scales between (log X)/b and X/b for one number X. The other results of part U are new as far as the auditor and the integrator know; there was no systematic search. Part F: multipliers from subharmonic functions and the L² theorem for ∂̄ are standard (theory of Beurling and Malliavin; Koosis, The Logarithmic Integral); their use for groups of frequencies and the explicit cost 2/π were not found elsewhere. Parts P and Q: no new search.

*Names in the texts.* "Round 3" is `../abn-exponent-3/constructor_A.md`. "[L]" and limit_theorem.md are in `R_reflection`; constructor_A.md, near_intervals.md, many_intervals.md in `E_two_intervals`; one_set.md in `O_one_set`. "The sheet" is `problems/N131-…/problem.tex` in its version before this package. In file names of the reports O2 belongs to part R, and D was called BOUND. In the programs only one path was changed (`code_blind_E1/slit.py`), and three output files got a first line. In the parts S, N, L: "[B]" is `D_bound/BOUND_FINAL_D.md`, "[Nz]" is `N_noise/NOISE_FINAL_D.md`; the reports call the folders of programs `n131_A5_audit_code` (here `S_supremum/code_audit_A5`) and so on. Six programs got a new path to programs of other parts, three output files a first line. In part U: "Proposition 13(b) of A" is in `E_two_intervals/near_intervals.md`, constructor_B.md in `B_many_intervals`; the blind statements have their own numbers: Claims U7, U9, U10, U12, U1, U2, U4, U8 and R are the results with the same names, Claim U3 is Section 2, Claim U13 is the example after Theorem U13. In the parts P, Q: "[W]", "[L]" are in `R_reflection`, "[P]" is part P. Four programs got new paths.

## Recorded

30 December 2026, 14:47 PT. This folder was published in commit fdc414e0a (14:39 PT). Entered: `problems.yaml` (N131), `catalog/openness/E1_uncertainty.md` (P005-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N131 stays **partial**, literature status STILL OPEN; no count changed.

30 December 2026, 16:29 PT. The parts S, N, L were published at 16:24 PT in commit 73ea273ff. Entered: the same files as above, without the STATUS files of the papers. N131 stays **partial**, literature status STILL OPEN; no count changed.

30 December 2026, 18:23 PT. The parts U, P, Q, F were published at 17:57 PT in commit 22eb44c19. Entered: the same files as for the parts S, N, L. N131 stays **partial**, literature status STILL OPEN; no count changed.

**Paper (31 December 2026, 05:06 PT, commit 62eeed4ce).** Case (a), two intervals against an arbitrary set (part E), is in `paper/abn-exponent-two-intervals`, version 1.0, final after two paper audits. The printed proof is the one of `E_two_intervals/blind_reconstruction_E1.md`, parts C1 to C6, with a new program for the certificate.
