Curated by Paata Ivanisvili

# STATUS — paper/packing-cantor-sums-exceptional

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 08:17 PT: dated note.** One sentence was added in Section 9.3, question (1): for (1/4, 1/5) and (1/8, 8^(−(1+√5)/2)) no near-coincidence is exact. Source: sheet N191, item (14); `targets/packing-cantor-sums-6/AUDIT.md`. No theorem and no proof was changed; version number and status stay. `main.tex` md5 5570da1eae4266a815a0d3bc0ba88b08 (before: f2c7508ba1d3db3b12f12e5f76ebcad1), `main.pdf` 13 pages.

"Packing measure of sums of Cantor sets: exceptional sets of dimension zero". Version 1.0, final text of 30 December 2026, 00:05 PT. Problem N191 (F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850, Section 5); the problem stays PARTIAL. Second paper on N191; the first one, `paper/packing-cantor-sums` (final, version 1.2), is not changed. Target: `targets/packing-cantor-sums-5`.

| | |
|---|---|
| Pages | 13 (audited draft: 12), 19 references, `amsart` |
| `main.tex` | md5 `f2c7508ba1d3db3b12f12e5f76ebcad1` (audited draft: `691eb3e314bbb581d44f1eb12f72661a`) |
| `main.pdf` | md5 `be9e1aea326b384d8cacbbdc2a0aa841` (contains a time stamp) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `4be0e12f2215a463c5096b7676e1c7b4`: ACCEPT WITH FIXES (0 fatal, 0 major, 3 minor, 4 cosmetic); `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `8b724c89f31caa5e0826e576fe4a15fb`: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 4 cosmetic); `code_audit2/` (in the report: `n191_paper_audit2_code/`) |
| Changes | `code_audit1/merge_fixes.py` (all replacements), `code_audit1/merged_fixes.diff` |

Both auditors derived every proof again, independently of each other. No theorem, proof or constant was wrong. Merged by paper auditor 1.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. All 46 labels have the same numbers as in the audited draft.

## Fixes

| Place | Audit 1 | Audit 2 | What was done |
|---|---|---|---|
| Abstract | 1, 7 | – | assumptions s < 1 and log b/log a irrational in the statement on λ; "for every pair with s < 1 that is given by a formula" |
| 1.2, after Theorem 1.2 | – | 3 | "dense" refers to the interval {b : d_a+d_b < 1} |
| 1.2, example with E_K | 2 | 2 | a < 1/3; conclusion from Theorem 1.2 (see below) |
| 1.5 | 4 | 4 | weight 2^{(2+α)h(ρ)m}, h the binary entropy (text of audit 2) |
| Lemma 2.1, end of the proof | – | 5 | covers instead of decompositions |
| Lemma 4.2 | 5 | – | the radius changes when one divides by z′ |
| Lemma 6.3; proof of Theorem 1.2 | 3 | 1 | j_0 depends only on a and I, not on the measure (text of audit 2) |
| 6.3, sets G_τ | – | 6 | why they are Borel sets |
| Lemma 8.2 | 6 | – | "the values of (U,V) at a point of [c_i]" |

*Example with E_K.* Both texts add a < 1/3. Audit 2 deduces the statement from Corollary 1.3 and quotes for this the upper regularity of the measure H^{δ_K} on E_K from [MU]. The final text uses Theorem 1.2 directly: a set of dimension 0 is a null set of H^{δ_K}, and α ↦ a^{1/α} is bi-Lipschitz on [1/(K+1),1] (audit 1, with the interval of audit 2). So no regularity estimate has to be quoted; [MU] is used only for 0 < H^{δ_K}(E_K) < ∞.

## Not applied (optional suggestions, each in one report only)

- Audit 1: E_{a,b} is invariant under multiplication by a^{±1} and b^{±1} (Section 9.2); Theorem 1.1 for all real λ ≠ 0.
- Audit 2: Theorem 1.2 for all a for which the first inequality in (1.1) holds for all n (Section 9.1); another letter for the dilation S_y; reference to [Ma, Theorem 6.11].

## Sources that no paper auditor opened

[BG], [KN], [Ma], [Mat], [MU], [TT] and the text of [PSS]. [PSS, Proposition 1.3] was compared with arXiv:1204.2121, (1.11); [Mat] is used in the form of [BMS, Theorem 9.4], which was opened. The half of [TT, Theorem 5.4] that is needed is proved in Lemma 2.1. The theorems of [Sh], [Ho], [NPS], [ShSo], [Or], [Po] and [BMS] that the paper quotes were compared with the sources by both auditors. [Er] was opened by auditor 2, [H1] by auditor 1.

## What the programs show (evidence only, no proof depends on them)

`code_audit1/near_coincidence_sums.py`: the sums of Proposition 4.3 for (a,b) = (1/10,1/7). `code_audit2/lemma31.py`: brute-force test of Lemma 3.1; `alive.py`: number of the indices in Theorem 1.6; `fixes.py`: the replacements of audit 2 alone. The output files were made at the merge.

## Older record

- Version 1.0 (draft), 29 December 2026, 23:34 PT, 12 pages, `main.tex` md5 `691eb3e314bbb581d44f1eb12f72661a`: the object of both audits. Sources in `targets/packing-cantor-sums-5/`: `constructor_A.md` (md5 f0d7654d…), `audit_hostile_A.md` (d252de59…), `blind_reconstruction_A.md` (d08c01e1…), `second_reader_Fprime.md` (20082b75…). Where the two texts differ, the shorter proof was taken, mostly the one of the blind reconstruction (see `AUDIT.md`).
- New in the paper: Theorem 1.1 (known before: dimension ≤ s), Theorem 1.2 (known before: Lebesgue measure 0, for all a < 1/2), Theorem 1.5 (criterion), Theorem 1.6 (algebraic pairs), Theorem 1.7 (what remains for a given pair). Not claimed: positivity for any explicit pair.
- The integrator was the hostile auditor of the target and found Theorem 1.2 in its present form. The points that he had listed for the paper auditors were checked by both of them.
