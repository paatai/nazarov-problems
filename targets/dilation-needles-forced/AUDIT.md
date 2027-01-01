Curated by Paata Ivanisvili

# AUDIT — target `dilation-needles-forced` (problem N105; 29 December 2026, PT)

**Note, 29 December 2026, 19:12 PT: the status of N105 has changed** (superseded: partial again since 31 December 2026, see the last line of this file)**.** Since 29 December 2026, 19:09 PT, N105 is **solved as printed; the answer is yes**. The section "Status of N105" below describes the state before. This is a change of the reading of the printed sentence, decided by three new readers (3 of 3: `catalog/recheck/panel_N105_A.md`, `panel_N105_B.md`, `panel_N105_C.md`); no theorem and no verdict of this file changed. For n ≥ 2 the proof is also a localization argument, and this sentence stays next to the label. Not asked in print, and open: a proof for n ≥ 2 that does not split μ into measures on segments. Details: entry N105 of that day in `catalog/recheck/LOG.md`.

**Subject.** Bobkov and Nazarov (Zap. Nauchn. Sem. POMI 351 (2007), Section 1, p. 56) write that it is "not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one", and use localization instead. The paper `paper/dilation-transport` (version 4) has a positive answer for n = 1 and, for n ≥ 2, one plan (Monge's map) whose proof cuts the measure into needles. Its Problem 12.1 asks which segments suffice and whether there is a proof without needles. This target answers the first question by a criterion. It does not answer the second one.

## Verdict (29 December 2026, 1:27 PM PT): VERIFIED WITH FIXES (hostile audit and blind reconstruction passed)

The hostile audit found no error in any proof. Its fixes F1–F6 concern the scope of the statements (closed sets, strict convexity) and the interpretation, which claimed more than is proved. The blind reader proved every claim independently, without a hint. The two readers found the same limits (closed sets A; families that are not closed; strict convexity), each with an own counterexample.

Setting: K ⊂ ℝⁿ closed and convex, μ a probability measure on K, C ⊂ K closed, 0 < μ(C) < 1, δ ∈ (0,1). For x ∈ C, z ∈ K condition (1) says that A has density at least 1 − δ on the segment [x,z]. φ is the function of the sharp inequality.

1. **Theorem 1 (duality).** For a closed family 𝓕 ⊂ C×K the condition (1) on 𝓕 implies μ(A) ≥ b for all closed A (equivalently: for all Borel A) if and only if μ on K∖C is a superposition of measures on the segments of 𝓕, plus a rest, of value at most 1 − b. These needles may cross. Extreme values coincide and the minimum is attained. True for every Borel probability measure μ.
2. **Corollaries 1, 2.** The same for transference plans (closed A) and for the full information C ⊂ A_δ.
3. **Theorem 2.** Let n ≥ 2 and let (μ,C) be one of the strictly convex extremal pairs (E₊), (E₀), (E₋) for κ > 0, κ = 0, κ < 0. A family suffices for the sharp bound (for every closed A) if and only if its closure contains all needles of the localization method; a plan suffices if and only if its support contains them; the optimal superposition is unique.
4. **Corollaries 3, 4.** The same for maps; such pairs exist for all n ≥ 2, κ ≤ 1/n and μ(C) ∈ (0,1).

**What is not proved** (the main point of the hostile audit; the blind reader was not asked): a theorem that there is no proof without needles. Theorem 1 says that a sufficient family *carries* a certificate by needles; it is not a statement about the way in which a proof works.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 8c08cbb1df79e2a5e71480e417b9ae20 | the audited text (complete proofs); not changed after the audit |
| `blind_statements_A.md` | b5cbda174ce57660c3e8b795b5063fe9 | statements given to the blind reader |
| `audit_hostile_A.md` | f27fafa1247b9d47555f24d6343e6258 | hostile audit, finished 1:27 PM PT; programs in `code_audit_A/` |
| `blind_reconstruction_A.md` | ca23b62ac03ec97e8589ef9e0642b060 | blind reconstruction, level 1 (no hint), finished 1:16 PM PT; programs in `code_blind_A/` |
| `paper/dilation-transport/main.tex`, version 5 | see `STATUS.md` there | Section 13: complete proofs with all fixes built in |

## Claims and verdicts

Names as in `constructor_A.md`. "Blind": proved from the statement alone, level 1. Audited file: md5 8c08cbb1df79e2a5e71480e417b9ae20.

| Claim | Hostile audit | Blind reconstruction | In the paper |
|---|---|---|---|
| Lemma 1 (closed sets, closure, 𝓕_π) | VALID | proved (Lemmas 6, 7) | Lemma 13.12 |
| Lemma 2 (averages vanish at infinity) | VALID | proved (Lemma 4) | Lemma 13.10 |
| Lemma 3 (duality) | VALID | proved (Lemma 5) | Lemma 13.11 |
| Lemma 4 (from densities to sets) | VALID | proved in another way (Lemmas 2, 3) | Lemmas 13.8, 13.9 |
| Theorem 1 | VALID; heading "every proof is a decomposition into needles" must go (F1) | proved | Theorem 13.1 |
| Corollary 1 (plans) | VALID for closed A; "if" false for Borel A (F3) | proved for closed A; own counterexample for Borel A (7.1) | Corollary 13.2 |
| Corollary 2 (full information) | VALID | proved | Corollary 13.3 |
| Lemma 5 (the three pairs) | VALID | proved (Lemma 8) | Lemma 13.13 |
| Lemma 6 (case of equality) | VALID | proved (Lemma 10) | Lemma 13.14 |
| Theorem 2, first statements | VALID | proved (Lemmas 9, 10) | Theorem 13.4 |
| Theorem 2(a) | VALID for closed A; "if" false for Borel A (F3) | proved; "only if" twice | Theorem 13.4(a) |
| Theorem 2(b) | VALID for closed A; "if" false for Borel A (F3) | proved | Theorem 13.4(b) |
| Theorem 2(c) (uniqueness) | VALID | proved, with formulas for ν₀ and m | Theorem 13.4(c) |
| Corollary 3 (maps) | VALID | proved | Corollary 13.5 |
| Corollary 4 (all n ≥ 2, κ ≤ 1/n, u) | VALID | proved | Corollary 13.6 |
| Title, "proves the theorem that there is none", "Meaning" | INVALID as written (F1, F4) | not given to the blind reader | not used |

## Fixes required by the hostile audit and where they were carried out

| Fix | Content | Done in |
|---|---|---|
| F1 | a sufficient family *carries a superposition of needles*; this is not a statement about proofs; "proves the theorem that there is none" is deleted | title of Section 13, Theorem 13.1, Section 13.4; abstract, Section 1.6, Problem 12.1 of the paper; sheet; `INTEGRATION.md` |
| F2 | these needles may cross, for some sufficient plans they must (see correction 5 below), and they are not the needles of the paper (Remark 8.12, Section 11) | Section 13.1 (definition), Section 13.4(b), Proposition 13.17 with proof |
| F3 | "for every closed A" in Corollary 1 and Theorem 2(a), (b); the "if" parts fail for Borel A and for families that are not closed | the statements of Corollary 13.2 and Theorem 13.4; Remark 13.16 with proofs |
| F4 | "at least the needles"; "the strictly convex extremal pairs (E₊), (E₀), (E₋)" | the text after Theorem 13.4, Section 13.4(c), Remark 13.19; abstract, sheet |
| F5 | what is not claimed: sequences of plans (E2), equal maps in the extremal pairs (E4), Theorem 1 applies to every proof (E5), plans that depend on A | Section 13.4(a), (c), (d), (e); Proposition 13.18 (E2), Remark 13.20 (E4) |
| F6 | "It gives a criterion"; references for the duality | Section 13.2 (known dualities), Problem 12.1; bibliography |

(The numbers are those of version 5 of the paper, compared with the pdf after the last build.)

## Which proof was taken, and what the integrator changed

- **From the blind reconstruction** (shorter or cleaner): the identity for the value of a superposition (Lemma 1 there), one space C₀(X) for the duality (Lemma 5 there), the sets {0 < {|w|²/ε} < f(w)} in place of random cubes (Lemmas 2, 3 there), the height function h with values 0 on ∂C and 1 at the ends of the needles (Lemma 8 there), the order (c), (a), (b) in Theorem 2, the counterexample with a Borel set (7.1 there), the example without strict convexity (7.3 there).
- **From the constructor's text:** the three extremal pairs, and the formula for μ along the needles from the homogeneity of the density. The explicit set A₀∖(small ball) for the necessity, in the form of the blind reconstruction (5.6 there), is Remark 13.15.
- **From the hostile audit:** E1 (needles that must cross), E2 (plans without extremal needles), E4, E5, the remark that Theorem 1 holds for every Borel probability measure, the lower bound (b−μ(C))/(1−δ) for the mass that the needles carry.
- **New by the integrator, to be checked first in the paper audit:** (1) Theorem 1 for every Borel probability measure is proved by a random shift in the blind reader's sets (one line of Fubini) and not by the auditor's grid argument with atoms. (2) In all three extremal pairs μ({h ≤ λ}) = M_κ(u,1;1−λ) with u = μ(C); this gives one formula for the density along the needles. (3) E1 for every δ ∈ (0,1), with translations in place of affine maps. Tests of these three points: `code_integrator/check_section13.py` (evidence only). *(Added on 31 December 2026: both auditors of version 5 of `paper/dilation-transport` have checked the three points: correct; Theorem 13.1, Lemma 13.13 and Proposition 13.17, see `AUDIT_v5_1.md` and `AUDIT_v5_2.md` there. The paper is final since 29 December 2026, 17:41 PT.)*

## Corrections of statements

1. "Sufficient" for a plan or for a family that is not closed is tested on closed sets A only. For Borel sets A the "only if" parts stay true and the "if" parts are false (two independent counterexamples: Section 9 of the audit, Section 7.1 of the blind reconstruction).
2. Theorem 1 does not need a density of μ (Section 5 of the audit).
3. Strict convexity in (E₊), (E₀), (E₋) cannot be dropped (E3 of the audit; 7.3 of the blind reconstruction).
4. "Exactly the needles of the localization method" is replaced by "at least these needles".
5. F2 says that the needles must cross "for some pairs". What E1 proves is this for some sufficient *plans*. For every pair (μ,C) the plan of Monge's map is sufficient, its needles lie on transport rays and do not cross. The paper says it in this way.
6. Corollary 1, last sentence ("needles which decompose μ on K∖C and prove the inequality"): not printed as a part of the corollary; the content is in Section 13.4(a), without the word "decompose".

## Credits to be added (all opened by the integrator on 29 December 2026)

Duality of fractional covering and packing: H. G. Kellerer, Z. Wahrsch. Verw. Gebiete 67 (1984), 399–432 (summary on the publisher's page); R. Aharoni, R. Holzman, M. Krivelevich, R. Meshulam, *Fractional planks*, Discrete Comput. Geom. 27 (2002), 585–602 (Section 2: covering number = matching number, from Kellerer's Corollary 2.18; full text); S. Artstein-Avidan, B. A. Slomka, Israel J. Math. 209 (2015), 125–155, arXiv:1310.7892 (Theorem 1.3; full text). Dilation inequalities: H. Tsuji, arXiv:2104.04705 (already cited), and Electron. J. Probab. 29 (2024), 1–31, arXiv:2305.07268. The closedness of condition (1) for closed A is in Bobkov–Nazarov, p. 57.

## Status of N105

Not decided by this record. The auditor's opinion (Section 13.3 there): no change for n ≥ 2, because the three readers of 22 December 2026 ask for a proof without needles or for a theorem that excludes it, and this target gives neither. A neutral memo for a new panel is in `INTEGRATION.md`. All checks were made by automated readers.

**Note, 31 December 2026, 05:27 PT: N105 is partial again** (from 29 December, 19:09 PT, to 31 December: solved as printed). Two new readers applied the stricter rule of 30 December: `catalog/recheck/strict_1231_3.md`, `strict_1231_8.md`. For n ≥ 2 the proof is a localization argument, the method that the source uses “instead” of transference plans, and no theorem has removed this objection. No theorem and no verdict of this file changed. Open: a proof for n ≥ 2 that does not split μ into measures on segments.
