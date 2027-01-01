Curated by Paata Ivanisvili

# STATUS — paper/small-exceptional-sets

**Status: FINAL (version 2.1; two independent paper audits for each of versions 1 and 2: ACCEPT WITH FIXES, all fixes applied; version 2.1 adds one remark, which has a second reading)**

*Turán's lemma with a small exceptional set*. Problem N234 (solved on 29 December 2026). Targets: `targets/small-exceptional-sets`, `targets/small-exceptional-sets-2`.

## Version 2.1, revision 1 (15:22 PT, 30 December 2026): a credit is added; the paper stays FINAL

Section 1.2 has one more sentence and one more reference: an older theorem of B. S. Tsirelson (1974), as in `paper/turan-small-sets`. No theorem, proof or number of a statement changed. The new sentence was not read by a paper auditor. `main.tex` md5 `f7e73ccee4123a1a1ab3e7b89796ed4b` (before: `f2d18197c8dddd06f86da8a66f282055`), `main.pdf` md5 `c9239cefd4deacdc8b105119330f7494` (contains a time stamp), 27 pages, 19 references. Build: three runs, no errors, no undefined references, no overfull boxes.

## Version 2.1 (30 December 2026, 14:22 PT): one remark on the L^q norms; the paper stays FINAL

**New: Remark 9.12(d).** For fixed q < ∞ a power of x is possible for all n ≥ 1, without an error term: ‖P‖_{L^q(I)} ≤ exp{C_q(x^{1/21}(log(e/x))^{2/3} + x^{1/max{2,q}}log(e/x))n}·‖P‖_{L^q(I∖E)} for |E| ≤ x ≤ 1/2; for q < 21 the second term can be omitted. So the logarithmic rate for all n is necessary only for q = ∞, or if the constant shall not depend on q. The proof is that of paper auditor 1 of version 2 (`AUDIT_paper_v2_1.md`, O1).

**Second reading** (`SECOND_READING_v2.md`, md5 `54a3c590879cd9ead6c5bf172f4e16c1`, 30 December 2026, 12:43 – 12:49 PT): Remark 9.12(d) VALID, in the text that is printed now; the inequality with x^{1/3}(log(en))^{14/3} in Section 10.2, which had one reader before, VALID, derived again.

| Change (exact texts: `version2_to_version2.1.diff`, `REVISIONS.md`) | Text by | Read by |
|---|---|---|
| Remark 9.12, new item (d) | auditor 1 of version 2, changed by the second reader | auditor 1, second reader, integrator |
| Section 1.1, after Corollary 1.5: the second rate there is not optimal | auditor 1, second reader | auditor 1, second reader, integrator |
| Section 1.1, after Theorem 1.4: the bound from [ZO] has the additional term C(log(en))^{14} | second reader | second reader, integrator |
| Abstract: "for the sup norm" added to the sentence on the optimal rate, which would be wrong for the L^q norms with fixed q | integrator | integrator only |
| Version line | — | — |

No theorem and no proof of version 2 changed, and no number of a statement or an equation changed. [Er, Theorem 2.4], which is quoted now, was compared with arXiv:1602.02315 by the second reader and by the integrator. Not checked in the second reading: the proofs of the quoted theorems, and Section 9, on which Remark 9.12(d) depends (both paper auditors of version 2 derived it).

| | |
|---|---|
| Pages | 27, 18 references |
| `main.tex` | md5 `f2d18197c8dddd06f86da8a66f282055` |
| `main.pdf` | md5 `d90096c2e0dc4906edd75546cdd404cb` (contains a time stamp) |
| The text before | version 2: `main.tex` md5 `7038837801b46569f81a5dd123e3e705`, `main.pdf` md5 `f9d368d7a35dc52bb4ce5b4f9f322c59` |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

`CHANGES_merge.md` is the record of the merge of version 1. Two published files referred to it, but it was missing in the repository; it is published now, unchanged except for a dated note at its beginning.

---

# Record of version 2 (final; the file STATUS.md of version 2 without its title)

**Version 2: final (two independent paper audits for each of versions 1 and 2: ACCEPT WITH FIXES, all fixes applied)**

*Turán's lemma with a small exceptional set*. Version 2, 30 December 2026, 12:32 PT. Problem N234 (solved on 29 December 2026; version 2 improves the rate only). Targets: `targets/small-exceptional-sets`, `targets/small-exceptional-sets-2`. Merged by paper auditor 1 of version 2.

| | |
|---|---|
| Pages | 27 (version 1: 18), 18 references, `amsart` |
| `main.tex` | md5 `7038837801b46569f81a5dd123e3e705` (draft of version 2, the object of both audits: `612c07025260037f102de440acd9434b`; version 1: `e70763daad7cd56437f16b6c62642ae3`) |
| `main.pdf` | md5 `f9d368d7a35dc52bb4ce5b4f9f322c59` (contains a time stamp) |
| Audit 1 of version 2 | `AUDIT_paper_v2_1.md`, md5 `27b2931910ecb5c7d0221d3ea5a930ff`: 0 fatal, 0 major, 1 minor, 3 cosmetic; programs in `code_audit_v2_1/` |
| Audit 2 of version 2 | `AUDIT_paper_v2_2.md`, md5 `ad64ffc2e65b334c3e056b5d920580e5`: 0 fatal, 0 major, 1 minor, 3 cosmetic |
| Changes | `REVISIONS.md`; `version1_to_version2.diff` (version 1 against the final text); `code_audit_v2_1/merged_fixes.diff` (draft of version 2 against the final text) |
| Program | `code/check_power_rate.py` and its output: all inequalities "for large Z" of Section 9; evidence only |

Both auditors derived every line of Section 9 and of the proofs of Theorem 1.4 and Corollary 1.5 again. No theorem, proof or constant was wrong. No number of a statement or an equation changed.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

## New statements of version 2

- **Theorem 1.4.** sup_I|P| ≤ Cn·exp{Cx^{1/21}(log(e/x))^{2/3}n}·sup_{I∖E}|P| for all n ≥ 1, all sums P of n exponentials with real frequencies, all 0 < x ≤ 1/2 and all measurable E ⊂ I with |E| ≤ x.
- **Corollary 1.5.** For all n ≥ 1 and |E| ≤ x ≤ 1/10 the exponent Cn/log(1/x) is possible, for the sup norm and (with C_q) for the L^q norms, 0 < q < ∞. For the sup norm this order is optimal by (1.6).
- **Theorem 9.1.** sup_I|P| ≤ e^{4βn}·sup_{I∖E}|P| for 0 < β ≤ 1/2, n ≥ Cβ^{−8}, |E| ≤ cβ^{21}(log(e/β))^{−14}.

Quoted for Section 9: Nazarov's Theorem 1.5 of 1993; Theorem 1.4 and Proposition 4.3 of `paper/zygmund-exponent-one` (N133, version 1.2, final); the Nikolskii-type inequality [Er, Theorem 2.3] with the factor πn/2 (only for the small n in Theorem 1.4). There is no circle: the paper on N133 mentions this paper only in its introduction and in a remark on examples; its proofs do not use it.

## Fixes of the two paper audits of version 2

| Fix (1.x = report 1, 2.x = report 2) | Place | Class |
|---|---|---|
| 1.1 relation to [ZO]: for log(en) ≤ x^(−3/49) a direct consequence of [ZO, Theorem 1.4] has a smaller coefficient of n; bound for sup_I\|P\| for all n, with proof | Section 1.1, after Theorem 1.4; Section 10.2; sheet N234, "A linear rate at the centre" | minor |
| 2.1a, b, c credit and use of the Nikolskii-type inequality [Er, Theorem 2.3] (Kós, Denisov); why Corollary 2.2 is not sufficient in the proof of Theorem 1.4. The merger opened [Er]: the introduction speaks of the bound for \|f(0)\|, and the text says this now | Section 2.1; Section 1.1, after Corollary 1.5; Section 9.11 | minor |
| 2.2 the last sentences describe both parts | abstract | cosmetic |
| 2.3 "For all n this is Corollary 1.5" | Section 8, before Proposition 8.2 | cosmetic |
| 1.3 reason for the terms with log(en) and n^(5/2) in (9.4) | Section 9.3 | cosmetic |
| 1.4 letter λ in place of a in Lemma 9.2 (a is the index of P_a) | Lemma 9.2, proofs of Lemmas 9.5 and 9.6 | cosmetic |
| 1.2 "For the sup norm" | Section 10.1 | cosmetic |
| 2.4 the case \|X\| > 1/50 | Section 10.2; sheet | cosmetic |
| optional 2.O1: n ≥ Cβ^(−1)log(e/β) is sufficient in Theorem 9.1 (also in the hostile audit of the target, addition 2′; derived again by the merger) | Remark 9.12(c) | optional |
| optional 2.O2: Theorem 1.4 for the L^q norms, factor 4^(1/q)Cn (proof also in report 1, O1; derived again by the merger) | Remark 9.12(b) | optional |

**Not applied:**
- **1.O1** (L^q norms, fixed q < ∞: a power of x for ALL n ≥ 1, without an error term). Complete proof in `AUDIT_paper_v2_1.md`, ready to be inserted as Remark 9.12(d). Only auditor 1 has read it; by the rules a second reading is necessary. *(Note, 14:22 PT: the second reading is done, VALID; applied in version 2.1.)*
- 2.O3 (what Theorem 1.4 would give in Section 3 of `paper/zygmund-exponent-one`): not necessary, not checked.

# Record of the draft of version 2 (12:09 PT)

## Points for the two paper audits

The mathematics of Section 9 was checked twice in another form (`targets/small-exceptional-sets-2`: hostile audit VALID, blind reconstruction PROVED at level 2). The text of Section 9 is a shortened form, written by the integrator; the following points are new in it. They should be attacked first.

1. *Section 9.2.* Are (9.1) and Lemma 7.1 really the only places where Q, K, ϱ and x(β) enter in Sections 3 and 5 and in the proof of Proposition 7.2?
2. *Order of the constants, (9.3) and (9.4).* Everything "for large Z" must be independent of β, n, P, E, and C_9, C_10, C_11 must not depend on Z.
3. *Lemma 9.4*, one lemma for all growth estimates: the ranges of i and l, the case l = 1 > j, |τ| > 1, and the constant C_11.
4. *Lemma 9.5*: the choice of the largest bad index l.
5. *Lemma 9.6*: few terms (12DM), the thin set S′ (constants 0.95, 0.04, ζ), the final orders; the exponent 14 comes from here.
6. *Lemma 9.7*: the Fejér partition F_v, the frequencies of F_v for |v| ≥ 2, j = 0; the number m_0.
7. *Lemma 9.8*: the two cases, the error 2e^{ℓ−2κM}, the covering with multiplicity 2; the size of θ comes from here.
8. *Section 9.8*: the choice of a and b and the properties (a)–(c); Lemma 9.9 (contradiction argument; M_{j_*} may be as small as 1; the exponent 7 comes from here).
9. *Proposition 9.10*: μ−ℓ_j ≤ ℓ_*+g_j/8 for all j > j_*; the lower bound for y; the total loss.
10. *Lemma 9.11*: κ_0 = r/2.
11. *Theorem 1.4 and Corollary 1.5*: small n, and the claim that the proof of Theorem 1.3 works with ψ(x) = 1/log(1/x).
12. *Sections 1.1, 1.2, 10.1, 10.2*: exact credit, no exaggeration.

## Origin of the new parts, and who has checked them

Hs = hostile audit, Bs = blind reconstruction of the target `small-exceptional-sets-2`; I = the integrator.

| Paper | Source | Checked by |
|---|---|---|
| Theorem 9.1 | constructor, Theorem P (with e^{5βn}) | Hs, Bs, I |
| Lemma 9.2 | constructor, Lemma A | Hs, Bs, I |
| Lemma 9.3 | Hs, Lemma B′ (from N133, Proposition 4.3) | I |
| Lemmas 9.4, 9.5 | constructor, Lemmas 1, 2 and a part of Lemma 6; joined by I | Hs, Bs (original form), I |
| Lemmas 9.6, 9.7 | constructor, Lemmas 3, 4; partition with the Fejér kernel by I | Hs, Bs (original form), I |
| Lemma 9.8 | constructor, Lemma 5 | Hs, Bs, I |
| Section 9.8, Lemma 9.9 | constructor, Lemma 6; proof by contradiction as in Bs; choice of a, b by I | Hs, Bs (original form), I |
| Proposition 9.10 | constructor, Proposition 7; bookkeeping of version 1 (proposed by Hs, K5) | Hs, Bs (original form), I |
| Lemma 9.11 | constructor, Lemma 8 | Hs, Bs, I |
| Theorem 1.4, Corollary 1.5, Remark 9.12 | Hs, Additions 1–3; proof of Corollary 1.5 changed by I | Hs, I |
| Remark 9.13, Sections 1 and 10 (changes) | I | — |

**Dated note, 30 December 2026.** Everything that is marked "I" or "Hs, I" in the last table has been derived again by both paper auditors of version 2.

---

# Record of version 1 (final; the file STATUS.md of version 1 without its title)

**Version 1: final (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

*Turán's lemma with a small exceptional set*. Version 1, 29 December 2026, 19:14 PT. Problem N234 (Nazarov's page of unsolved problems, problem 6): the answer is yes. Target: `targets/small-exceptional-sets`.

| | |
|---|---|
| Pages | 18 (audited draft: 15), 17 references, `amsart` |
| `main.tex` | md5 `e70763daad7cd56437f16b6c62642ae3` (audited draft: `b05abce96bbc80cb1209eb3828df458e`) |
| `main.pdf` | md5 `2bbca02bc260da3f29db22358f0b09a6` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `212f211d868696afbbc17db527c8ccee`: ACCEPT WITH FIXES (0 fatal, 1 major, 4 minor, 8 cosmetic); programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `cb003d657a9ea1768320d829253a6440`: ACCEPT WITH FIXES (0 fatal, 0 major, 9 minor, 7 cosmetic); its programs stayed on the auditor's machine and are described in the report |
| Changes | `code_audit1/merged_fixes.diff` (audited draft against the final text) |

Both auditors derived every step of all proofs again, independently of each other. No theorem, proof or constant was wrong. Both found, independently, that the text did not say how sharp Theorem 1.1 is (major in report 1, minor in report 2); this is now (1.6).

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes. The paper relies on no computation; the folders `code/` and `code_audit1/` are evidence only.

## Main statements

- **Theorem 1.1.** sup_I|P| ≤ exp{C(log log(1/x))²/log(1/x)·n}·sup_{I∖E}|P| for all n ≥ 1, all sums P of n exponentials with real frequencies, all 0 < x ≤ 1/10 and all measurable E ⊂ I with |E| ≤ x.
- **Corollary 1.2.** One nondecreasing B on (0,1), B(0+) = 0, for all measurable E with 0 < |E| < 1; no term o(n).
- **(1.6), new in the merge.** Every B as in Corollary 1.2 satisfies B(x) ≥ c/log(1/x) for 0 < x ≤ 1/2. So the rate of Theorem 1.1 is optimal up to (log log(1/x))² for the inequality without an error term. For n → ∞ and fixed x (B_∞) only the lower bound log((1+√x)/(1−√x)) ≥ 2√x is known.
- **Theorem 1.3.** The same for the L^q norms, 0 < q < ∞, with C_q.
- **Proposition 7.2.** For |E| ≤ x(β), log(1/x(β)) ≤ Cβ^{−1}log²(e/β): sup_I|P| ≤ 6C_*n^{5/2}e^{3βn}sup_{I∖E}|P|, for all n ≥ 1.
- **Proposition 8.2, new.** For n ≤ c_1x^{−1/3} the exponent 144n/log(1/x) is enough.
- **Proposition 8.3, new.** For the normalized norm over I∖E the constant in Theorem 1.3 does not depend on q, with n−1 in place of n; for the geometric means (q = 0) the exponent is linear in |E|.
- The only quoted theorem is Nazarov's Theorem 1.5 of 1993.

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 1 M1 = audit 2 no. 1 (major / minor) | abstract; Section 1.1, last paragraph; Section 1.2, *A lower bound* and new paragraph *The rate for all n*; Section 9.1; [Na95] | second lower bound (1.6) with a complete proof: text of audit 2 (independence of the exponentials, exponential moments) with the frame of audit 1; credit to the second concluding remark of Nazarov 1995; Section 9.1 separates the bound for all n from B_∞. The paragraph stands after (1.5), so that no equation number changes |
| Audit 1 m1 = audit 2 no. 2 (minor) | Section 1.2, *The circle* | normalized norms, as in the published paper (pp. 239–240, read by auditor 1); q ≤ 2 in the comparison of the rates; q > 2: not for all n without a factor, true with the factor √n (audit 2, O5) |
| Audit 1 m2 = audit 2 no. 4 (minor) | Section 2.1, before Lemma 2.1 | Zhang's formula (3), points at a distance of at most half the length; text of audit 2 |
| Audit 1 c1 = audit 2 no. 3 (minor) | Section 1.2, two places | "the logarithm in (1.4)" in place of "the right side" |
| Audit 2 no. 5 (minor), audit 1 optional 5 | Section 1.2, *Companion papers*; sheet, two places; Section "Older papers" below | "In large parts of these classes the rates … are better" |
| Audit 2 no. 6 (minor), audit 1 c6 | Section 9.2 | X ⊂ [−1/2, 1/2], constant depending on δ; text of audit 2, checked again in the proof of (vii)(b) on the sheet |
| Audit 1 m3 = audit 2 C5 | Section 1.3, *The step lemma* | growth condition on the coarser levels |
| Audit 1 m4 = audit 2 no. 7 (minor) | sheet, outline, items (2), (3) | the same condition |
| Audit 1 M1 = audit 2 no. 8 (minor) | sheet, header, Section 2, *Open* | second lower bound; the "expected bound" e^{A(n−1)√ε} is false for the sup norm, for all n and without a factor |
| Audit 1 m1 = audit 2 no. 9 (minor) | sheet, *Periodic analogue* | normalized norm |
| Audit 1 c2 | Lemma 2.1 | C_* ≥ 4, so that (2.10) follows from the statement |
| Audit 1 c3 = audit 2 C2 | Section 1.2, *General sets* | Friedland–Yomdin, Yu–Huang |
| Audit 1 c4 = audit 2 C3 | Section 1.2, *Companion papers* | additional factor Cn |
| Audit 1 c5 | Section 9.1 | "bounded from below only by a power of β" |
| Audit 2 C1 | Section 9.1 | "By the example after (1.4)" |
| Audit 2 C4 | [Na95]; sheet, four places | the remarks of 1995 have no numbers: first, second concluding remark |
| Audit 1 c7 = audit 2 C6 | `code/check_tools.py`, output | new numbers of the lemmas; program run again |
| Audit 1 c8 | this file | the archived sources were opened by both auditors |
| Audit 2 C7 | sheet, header | constant depends on q; absolute for the normalized norm |

**Optional points that were taken** (complete proof, two readings each):
- Proposition 8.2: proved by both auditors independently, with different proofs (audit 1, optional 1; audit 2, O7). Text of audit 1; it has the larger range of n and an explicit constant.
- Sharpness of (8.1), text after Proposition 8.2: audit 2, O4; read again and written out by auditor 1.
- Proposition 8.3: audit 2, O1, Appendix 1; every step derived again by auditor 1 and tested (`code_audit1/normalized_norms.py`).
- One sentence of the abstract (both reports).

**Not taken:** audit 1, optional 3 and 6; audit 2, O2, O3, O6 (matters of taste, no error); audit 1, optional 4 (lower bound c_q·x^{2/q} for q > 2): it rests on a remark that is stated without proof in the source.

No number of a section, theorem, lemma or equation changed; new numbers: (1.6), Proposition 8.2 with (8.2), Proposition 8.3 with (8.3). Merged by paper auditor 1; every changed place was read again in the compiled PDF.

## Relation to the older papers of the project on this problem

- `paper/turan-small-sets` (version 2.1, final) and `paper/turan-small-sets-2` (final). **Superseded:** the statement that Problem Q is open; as far as the existence of B with B(0+) = 0 is concerned, all positive answers for special classes; the necessary conditions for counterexamples (Section 12 of the first, Theorem 1.7 of the second paper).
- **Not superseded:** the rates (powers of |E|), which are better in large parts of these classes; the sharp rate for small spread and the lower bound B(x) ≥ log((1+√x)/(1−√x)) (Theorem B); the equivalence with the L² form (Proposition E) and with the central version (Proposition 1.1 of the second paper); the local bound (Theorem 3.1); the vector form of the zero-counting lemma (Theorem 9.2); the lattice inequality with holes; the linear rate for E ⊂ [2/5, 3/5] (sheet, item (vii)).
- Suggested sentence for both papers: `targets/small-exceptional-sets/INTEGRATION.md`, Section 4. The first paper quotes Nazarov's theorem on the circle with the norms of the preprint of 1995, which are not normalized (formula (1.2)); its Proposition 10.1 is not affected. See `CHANGES_merge.md`. *Note of 31 December 2026: both points are done. The two papers have a dated note on the answer since 29 December, and formula (1.2) has the normalized norms of the published paper since 30 December, 15:22 PT (version 2.1, revision 6, of the first paper).*

---

## Record of the draft (29 December 2026, 17:57 PT; `main.tex` md5 `b05abce96bbc80cb1209eb3828df458e`, 15 pages)

### Sources (folder `targets/small-exceptional-sets/`)

| File | md5 |
|---|---|
| `constructor_A.md` | 5f74b4980ed176cd2f65898b7b61f081 |
| `audit_hostile_A.md` | 81676f48bb105e12cd0cbe9e7d920c28 |
| `blind_reconstruction_B.md` (level 2) | b27fa7216abdf415fd152d3690773bde |
| sheet N234 (before this work) | f04faea43c1953c7dac013d637b8a0ae |

### Origin of every part, and who has checked it

H = hostile audit A of the target; B = blind reconstruction B (own proof); I = the integrator; A1, A2 = the two paper auditors. A1 and A2 derived every statement of the draft again; they are named only where they add something.

| Paper | Source | Checked by |
|---|---|---|
| (1.6) | Nazarov 1995, second concluding remark, without proof; proofs in both paper audits | A1, A2 |
| (2.1) growth outside I | constructor (0.1) | H, B, I |
| Lemma 2.1, Corollary 2.2 | auditor's Lemmas H′ and Ni′ (audit, 5.5), joined | auditor, coordinator, I |
| Lemmas 2.3, 2.4 | constructor, Lemmas 1, 1′; better constants | H, I; B proves a version with circles in place of discs |
| Kernel φ, (2.6) | integrator; found independently by B (2.2) | B, I |
| Kernels b_m, b_M, Lemma 2.5 | constructor's Lemma 2(ii), other product, M real | I; B has the same construction with another product |
| Lemma 2.6 | standard | I |
| Constants, Section 2.5 | constructor P3, changed; Γ as in B | I; `code/check_constants.py`, `code_audit1/constants.py` |
| Section 3, Lemma 3.1, Remark 3.2 | constructor P4, Lemma 3; the remark from B, Section 9 | H, B (with a floor for M_j in place of the factor b_n), I |
| Lemma 4.1 (step lemma) | constructor Lemma 4; cases (c), (d) merged | H (original form), B (Lemma B, also merged), I |
| Lemma 5.1 (level) | constructor Lemma 5, with 2^i in place of e^i | H, B (Lemma C), I |
| Proposition 6.1 | B, 6.1 (shorter than constructor's Proposition 6) | B, H (original form), I |
| Lemma 7.1, Proposition 7.2 | constructor Lemma 7, P8; partition with the Fejér kernel | H, B (6.2–6.4, other kernel), I |
| Proposition 8.1 (all n ≥ 1, no error term) | auditor 5.4 (Theorem 1⁺), with the new x(β) | auditor, coordinator for the original rate, I |
| Rate in Theorem 1.1 | integrator and B (Section 8), independently | B (n → ∞), I (all n) |
| Theorem 1.3 | B, 7.2; Case 1 (small n) by the integrator | B (with an error term), H (other proof), I |
| Proposition 8.2 | both paper audits, two different proofs | A1, A2 |
| Sharpness of (8.1); Proposition 8.3 | audit 2, O4 and O1 | A2, A1 |
| Sections 1.2 and 9 | integrator; changes of both paper audits | I, A1, A2 |

What the STATUS of the draft called "read by one reader only" (Proposition 8.1 with the new rate, the case of small n in Theorem 1.3, Sections 1.2 and 9) has now been read by both paper auditors.

### Notes

- Sources opened by the two auditors: Nazarov's web page (captures of 2008 and 2010) and his preprint of 1995 (both quotations are verbatim); Nazarov 1993 (TeX source of the English text: Theorem 1.5 with A = 316, Theorem I); Nazarov 2000, pp. 239–240; Halász 1983, pp. 259–260; Lorch–Russell 1988; Borwein–Erdélyi 2000; the arXiv papers. Not opened: Remez 1936, Turán 1953.
- Section 9.2, the parenthesis on sets at a distance δ from the ends: not proved in the paper; both auditors followed the proof of (vii)(b) on the sheet with N ≈ n/δ.

Note of 29 December 2026: one dated note and one reference (paper zygmund-exponent-one) were added after the audits; no statement, proof or number changed.
