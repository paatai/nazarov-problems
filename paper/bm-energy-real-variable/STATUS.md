# STATUS — paper/bm-energy-real-variable

Status: **Version 1: written, not yet audited** (2026-12-10). `main.tex` md5 `f1136e8237223cb94132f12dfc2f66ff`,
`main.pdf` md5 `5d3ce439cd63a2c9c837c7e71a85a113`, **13 pp.** Not committed: the writer ran no git commands that write.
Nothing under `targets/` was edited.

- Title: *An obstruction to the two-step real-variable proof of the Beurling–Malliavin energy theorem*
- Problem: N151. Prove the Beurling–Malliavin energy theorem (L(Ω) < ∞ and E(Ω/x) < ∞ imply that L^p_ω contains a
  nonzero function of arbitrarily small spectral width, p < ∞, and that ω_ε = e^{−P_ε*Ω} is fully admissible) by the
  real-variable method of Mashreghi–Nazarov–Havin. The question is quoted verbatim in §1.1 from [MNH06, §3.4, p. 729]
  (the "we regret to note" paragraph) and p. 730 (the statement of the general theorem and its p = ∞ form), checked
  against the local text `data/pdf/P038_scispace.txt`. The problem is **not** solved. The paper's answer is negative and partial,
  following the coordinator's verdict (`targets/bm-energy-real-variable/AUDIT.md`, line 39).
- Main theorem: **Theorem A** (= Proposition B of the write-up). For the train of logarithmic spikes
  Ω = Σ_{j≥4} H_j min{1, (4/j) log₊(ℓ_j/|x − x_j|)}, H_j = 2^j j^{−1/2}, x_j = 3·2^{j−1}, ℓ_j = 2^{j−2}, one has L(Ω) < ∞ and
  E(Ω/x) < ∞. For every ε ≥ 0 (with Ω_0 = Ω) and all C_0, C_1, no Ω_1 ∈ L¹(P) satisfies Ω_1 ≥ P_ε*Ω − C_0 with hΩ_1
  Lipschitz and (hΩ_1)′ ≤ C_1. So step (S1) of the method, a majorant with Lipschitz Hilbert transform, fails under the hypotheses
  of the energy theorem.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`. The
  unnumbered subsection "Acknowledgments" contains exactly "This work was done with Grok Bot and Cursor agents." (once).
  A grep of `main.tex` and `code/` for company and product names, e-mail patterns, URL patterns, `\url`, `\address`,
  `\email` and `\thanks` finds only the acknowledgment line. There are no URLs. arXiv numbers and DOIs appear only in the
  bibliography; the word "arXiv" appears once more in the novelty paragraph, as in other papers of the project.

# **FINAL (version 1; 2026-12-10 12:10 UTC)**: both paper audits confirmed revision 2 (PASS, PASS); `main.tex` md5 `00fea530c416f3a966f42c599a7268e9`,
# `main.pdf` md5 `54ac0c92cf7dbb5f3926385deea0f65e`, 14 pages; main.pdf committed. Paper 97.

## Version 1, revision 2 (coordinator, 2026-12-10 12:07 UTC) — confirmed by both paper auditors (PASS, PASS)

Revision 1: audit 2 confirmation PASS; audit 1 confirmation FAIL on audit 2's R4 only. The coordinator checked Crossref and OpenAlex: [KK24] is Lobachevskii J.
Math. 45(4), pp. 1841–1849 (DOI 10.1134/s1995080224601395). Revision 2 = one replacement: '1866--1874.' → '1841--1849.' (the original pages). `main.tex` md5
`00fea530c416f3a966f42c599a7268e9`; `main.pdf` md5 `54ac0c92cf7dbb5f3926385deea0f65e`, 14 pages; clean four-pass build.

## Version 1, revision 1 (coordinator, 2026-12-10 12:00 UTC) — audit 2 PASS; audit 1 FAIL on the [KK24] pages (fixed in revision 2)

Both paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1.md`: R1–R6; audit 2 `AUDIT_paper_2.md`: R1–R4); no mathematical error. Revision 1 = 13 exact
replacements (each Old occurred once): audit 1 R1 (§1.4: the hostile audit checked the original and corrected example of Remark rem:growth numerically),
R2 (§1.4: qualifications — Theorem A's weight checked by the hostile audit for 0 ≤ ε ≤ 1, ε > 1 ‡; Theorem B: blind 0 < β < 1 only, β = 1 hostile only),
R3a–c (citations Wei26, Va22, Va25 with bibitems), R4 (shadow script tests the weaker bound 20), R5 (‡ on Proposition 3.3 in this generality), R6a–b († on
Lemmas 5.1, 5.2); audit 2 R1 (end of the proof of Theorem A: hostile audit, this weight, 0 < ε ≤ 1; blind used its own weights), R2 (Example 6.2: f vanishes
at x_j, j > n_0, to order at least ⌈θ_j⌉), R3 (abstract: the naive local lemma was proposed as a step towards the energy theorem), R4 ([KK24] pages
1866–1874). STATUS code count corrected to 18 files (11 `.txt`). Problem sheet: Vasilyev's theorem cited as Thm. 1 (journal numbering = arXiv numbering).
`main.tex` md5 `bfec27cebd108c6ef0fee4b7b3beda87`; `main.pdf` md5 `a700500952c92c18512a70dea937642b`, **14 pages**; four pdflatex passes in
`/tmp/bmer_v1_rev1_115930`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no undefined references, no '??'.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `f1136e8237223cb94132f12dfc2f66ff` | amsart, 459 lines |
| `main.pdf` | `5d3ce439cd63a2c9c837c7e71a85a113` | **13 pages** |
| `STATUS.md` | | this file |
| `code/` | list below | 18 text files (6 `.py`, 1 `.sh`, 11 `.txt`), largest 2.4 KB |

- Build: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), four passes in the fresh directory `/tmp/bmerv-build`.
  Only `main.pdf` was copied back. Log: 0 errors, 0 LaTeX or hyperref warnings, no undefined references or citations, no
  overfull or underfull boxes. `pdftotext` shows no "??".
- PDF metadata: Title as above (ASCII hyphen in "Beurling-Malliavin"), Author "Curated by Paata Ivanisvili"; Creator and
  Producer empty (`\pdfsuppressptexinfo`). The PDF md5 changes with every build (creation date). The value above is that of
  the copied file.

## Sources (read only; md5 at the time of writing)

| file | md5 | used for |
|---|---|---|
| `targets/ROLES.md` | `19bba85be9265b89591eacf5ef1875fc` | protocol, writing rule |
| `targets/bm-energy-real-variable/NOTE.md` | `0bd52558300c893801f1cb58909df0d7` | task note |
| `targets/bm-energy-real-variable/constructor_A.md` | `6711689d32fbf069e97b87595ee533f7` | all statements and proofs |
| `targets/bm-energy-real-variable/AUDIT.md` | `7bfafe81aeda051fa9d63c63989f4719` | verdict (line 39), authoritative |
| `targets/bm-energy-real-variable/audit_hostile.md` | `8515fedef8d200eee890ea4de692db76` | fixes, novelty, citations |
| `targets/bm-energy-real-variable/blind_reconstruction.md` | `1ead970f528e41818f1cbfa05fbd6ad6` | H1 counterexample, own proofs, examples |
| `problems/N151-real-variable-proof-of-the-beurling-malliavin-en/problem.tex` | `8153311ade75db27381d1ae620212660` | statement, source and location |
| `catalog/papers/P038.md` | `a8cac0ac37b801332e7e49f17210933f` | bibliographic data of [MNH06] |
| `catalog/openness/E2_approx_fourier.md` | `2d51e5f566475150333325cc759a5347` | openness record |
| `data/pdf/P038_scispace.txt` | `4670000db172cb75ffd2d55292d26732` | text of [MNH06]: quote, §1.11, §1.14, §1.18, reference list |
| `paper/heat-smoothing-real/main.tex` | `4309da2201f54557b8a723c7a3421dbd` | preamble and macros (format only) |

The arXiv source of [Va24] (arXiv:2203.16674, downloaded to `/tmp` only, not saved in the repository) was used to
check Vasilyev's numbering. Its main theorem is Theorem 1; Lemmas 1, 2, 3 and 4 are the global majorant lemma, the
local majorant lemma, the geometric lemma and the Hadamard–Landau estimate. Bibliographic data were checked against
the publishers' DOI metadata and against the reference list of [MNH06].

## Contents (paper numbering)

- §1.1: notation; the verbatim quotes [MNH06, §3.4, pp. 729, 730]; [BM1] = [BM62]; the record of openness
  ([BM62, Koo92, HJ94], [BeHa15], [Li26]).
  §1.2: the method. (S1) is Nazarov's theorem [MNH06, Thm 2, §2.1] and [Va24, Lemma 1]. (S2) is [MNH06, Thm 1, §1.14],
  with the one-sided remark of §1.11.
  §1.3: Theorem A (main); Theorem B (one-sided class, condition (1.1)); Theorem C †; Proposition D † (informal form of
  Proposition 7.3).
  §1.4: credits; novelty; verification, with the list of the hostile fixes, the blind findings and the legend of the markers.
  §1.5: organization.
- §2: standard facts (F1)–(F6) (Kolmogorov, M. Riesz–Smirnov, continuity of h in measure, energy via Fourier/Dirichlet,
  disjoint supports, products) and [MNH06, Theorem 1] in the form used.
- §3: Lemma 3.1 (Lemma N: Ω_1 ≤ P_y*Ω_1 + C_1 y); Remark 3.2 † (blind: hΩ_1 − C_1x nonincreasing suffices);
  Proposition 3.3 (cost of spikes; general positions and constants ‡); Remark 3.4 † (L^p version).
- §4: Lemma 4.1 (E(ψ_L) ≤ 2π²/L); proof of Theorem A; Remark 4.2 (Nazarov cost infinite); Remark 4.3 † (blind's examples
  Ω♮, Ω♯); "Interpretation" (labelled heuristic).
- §5: V_β ⊂ class of Theorem B. §5.1: Lemma 5.1 (local majorant without regularity), Nazarov cost N_δ, Lemma 5.2 (Nazarov
  cost criterion), additivity. §5.2: proof of Theorem B (Steps 1–4, (5.3)); Remark 5.4 † (endpoint condition needed;
  blind); Remark 5.5 † (known in substance: (i) hostile's envelope, (ii) blind's shadow, (iii) strictness examples).
- §6 (all †): Theorem 6.1 (quantized test; corollary of [BaHa06, Thms 1.2, 1.4] plus a direct proof via [MNH06, §§1.10–1.13]);
  facts (Φ1), (Φ2); proof of Theorem C; Example 6.2 (the weight of Theorem A satisfies (D1), (D2)).
- §7: Problem 7.1 (Lemma QN); Theorem 7.2 † ((QN) ⟺ full admissibility of ω_ε, via [BaHa06, Thm 1.2]); structured form;
  §7.2 K-coverings, Proposition 7.3 † (= Proposition F, constants c = 1/38400, K_0 = 8π²/c), (QN-loc) [failed];
  §7.3 Conjecture 7.4 (QN-loc′) with evidence, Remark 7.5 † (growth; the hostile's corrected example), Problem 7.6.
- §8: computations (six scripts, origin, outputs, rerun times).
- Acknowledgments; 14 references.

## Numbering map (paper ↔ write-up ↔ verification passes)

| paper | `constructor_A.md` | hostile audit | blind reconstruction |
|---|---|---|---|
| Theorem A (main) | Proposition B (§5) | §6: VALID; new as far as we can tell | H2 TRUE: Theorem 4.0, own examples (Remark 4.3) |
| Proposition 3.3 | proof of (B2) in §5, for this weight | §6 | Proposition 4.2 (a_j = 2^j) |
| Lemma 3.1 | Lemma N (§4) | §5: VALID (wording fix) | Lemma N (§4.1, general reading) |
| Lemma 4.1 | (B1) in §5 | §6 | Lemma 4.4 (constant C_0) |
| Theorem B | Theorem A (§3), condition (A1) | §4: VALID; known in substance | H1 false as posed (Prop. 3.1); Theorem 3.2 with endpoint condition |
| Lemma 5.1 | Lemma 1 (§1) | §2: VALID (#N(a) ≤ 11, τ finite) | Lemma 3.5 (local estimate) |
| Lemma 5.2 | Lemma 2 (§2) | §3: VALID WITH FIXES (η ≤ 6A_0, limit) | Proposition 3.4 |
| Remark 5.4 | — | — | Proposition 3.1 and the (←) variant |
| Remark 5.5 | Examples E1, E2 (§3) | §4 (envelope, BM1 reduction) | Lemma 3.3 (shadow), §3.4 |
| Theorem 6.1 | Theorem 1′ (§6) | §7: VALID; KNOWN ([BaHa06]) | — |
| Theorem C | Theorem D (§7) | §8: VALID WITH FIXES (C ≥ 0); new, modest | — |
| Example 6.2 | Example C (§7) | §8 | — |
| Problem 7.1 | Lemma QN (§8) | §9 | — |
| Theorem 7.2 | Theorem R (§8) | §9: (ii) via [BaHa06, Thm 1.2] | — |
| Proposition 7.3, Prop. D | Proposition F (§8) | §9: VALID | — |
| Conjecture 7.4 | QN-loc′ (§8) | §9 | — |
| Remark 7.5 | Lemma H discussion (§8) | §9: example wrong, corrected | — |

## Markers used (as defined in §1.4)

- † (`\onepass`, one verification pass only; the hostile audit unless said otherwise): Theorem C; Proposition D;
  all of §6 (Theorem 6.1, Example 6.2); Theorem 7.2; Proposition 7.3; Remark 3.2 (blind only); Remark 3.4; the sentence
  on the blind's Lemma 4.4 after Lemma 4.1 (blind only); Remark 4.3 (blind only); Remark 5.4 (blind only); Remark 5.5
  (each argument by one pass); Remark 7.5.
- ‡ (`\newinpaper`, written for the paper, checked by neither pass): the general positions a_j ∈ [2^j, 2^{j+1}] and
  the constants (2·4^7, 40, 80) of Proposition 3.3; the extension of the last step of the proof of Theorem A from
  0 < ε ≤ 1 to all ε > 0; `run_reruns.sh`.
- [numerical]: the energy ratios after Lemma 4.1; the sentence on numerical tests in Remark 3.2; the values in Remark 7.5;
  §8.
- [failed]: (QN-loc) with an absolute constant (end of §7.2).
- Unmarked: Theorems A and B, Lemma 3.1, Proposition 3.3 (apart from its ‡ form), Lemma 4.1, Lemmas 5.1 and 5.2, and
  the standard facts of §2. These are verified by both passes in the sense of §1.4 and AUDIT.md.

## Hostile fixes and blind findings: where they are

| item | where |
|---|---|
| Theorem B presented as known in substance (envelope reduction to BM1 / Vasilyev) | §1.3, §1.4, Remark 5.5(i) |
| Quantized test credited to [BaHa06, Thms 1.2, 1.4]; [MP07] | §1.3, §1.4, after Theorem 6.1 |
| Theorem R(ii) proved from [BaHa06, Thm 1.2]; caveat on boundedness of m removed | Theorem 7.2 |
| Wrong example of the write-up (h_j = 1, L_j = j²) replaced by h_j = 1, L_j = j/2 at j = 2^m | Remark 7.5 |
| "(hΩ_1)′ bounded above" read as "hΩ_1 Lipschitz with (hΩ_1)′ ≤ C_1" | Theorem A, Proposition 3.3; general reading in Remark 3.2 |
| #N(a) ≤ 11 (sources: 9), τ finite | Lemma 5.1(a), (c) |
| Lemma 2: η ≤ 6A_0, δ = η/(6A_0), limiting argument via (F3) and Arzelà–Ascoli | Lemma 5.2 |
| Theorem D needs C ≥ 0 | Theorem C |
| MNH (hγ)′ estimate is §3.6.4 (write-up: §3.6.3) | Theorem 6.1, proof (c) |
| Blind: H1 as posed (inside half-open blocks only) is false; true with the endpoint condition = (A1) | (1.1), Remark 5.4 |
| Blind: Lemma N for hΩ_1 − C_1x nonincreasing | Remark 3.2 |
| Blind: own examples Ω♮ (ε = 0), Ω♯ (all ε) | Remark 4.3 |
| Blind: shadow proof of Theorem B | Remark 5.5(ii) |

## Code inventory (`code/`)

All six scripts were copied unchanged from `targets/bm-energy-real-variable/code/` (write-up), `code_blind/` and
`code_hostile/` (md5s identical to the originals). The stored outputs were copied as well. `run_reruns.sh` copies the scripts to a fresh
`mktemp -d /tmp/bm-energy-rerun-XXXXXX` directory and runs each with `OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`,
`nice -n 10`, `timeout 900`. It then copies `rerun_*.txt` back. Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1. All exit codes
are 0. The four stored outputs are reproduced byte for byte. The two write-up scripts had no stored output; their reruns
reproduce the values quoted in the write-up.

| file | md5 | origin | rerun (wall) | result |
|---|---|---|---|---|
| `check_energy_logspike.py` | `f98533632b19ca9a2576e84ee51837d6` | write-up | 1.2 s | E(ψ_L)L/(2π²) = 0.4467, 0.6281, 0.7903, 0.8933 (L = 1, 2, 4, 8) |
| `rerun_check_energy_logspike.txt` | `84a1296e685d5fab7bfdffb3ec1eabcb` | rerun | | |
| `check_lemmaN.py` | `b829e3595ff35ab8c6673b441f7b4395` | write-up | 1.3 s | max normalized violation −1.1·10^{−6} (none) |
| `rerun_check_lemmaN.txt` | `196cf8f231d066b06fce8e4c49685584` | rerun | | |
| `energy_logspike.py` | `30d97ad9e7070ee418cccfabcf873bf6` | blind | 0.5 s | E(w_L)/L, L = 1..10: 8.79 → 18.05 |
| `energy_logspike.txt` / `rerun_energy_logspike.txt` | `f4b800b589dc9e578a7c8365e315e60f` (both) | blind / rerun | | identical |
| `lemmaN_check.py` | `21f52e893cd76d7e97a15fd54f5fb8c5` | blind | 4.0 s | max(f − P_y f − y max(hf)′) = −3.6·10^{−5} |
| `lemmaN_check.txt` / `rerun_lemmaN_check.txt` | `96a35ee0c0e4ddc265480c5671ec8dee` (both) | blind / rerun | | identical |
| `shadow_check.py` | `a9c3a21d533648a997f0ba9cfcab7911` | blind | 34.4 s | worst ratio 1.99; Hölder bound to 9·10^{−16} |
| `shadow_check.txt` / `rerun_shadow_check.txt` | `fd0ab0d0a7cc1aa015b615db410eedd5` (both) | blind / rerun | | identical |
| `check_lemmaH_example.py` | `576cdfd17d9691141170edbc4761e834` | hostile | 0.3 s | Ω_ε(x_j)/2^j for both examples of Remark 7.5 |
| `check_lemmaH_example.txt` / `rerun_check_lemmaH_example.txt` | `48286c7a429ac17701d66213ce644924` (both) | hostile / rerun | | identical |
| `run_reruns.sh` | `3df2eee7da7e7ebd142fd06d325303b2` | this paper (‡) | | rerun driver |
| `rerun_timings.txt` | `04483ca57bff0b88b3bd662a88c36dcf` | rerun log | | versions, exit codes, times; ends with "done" |

## Items for the two paper auditors

1. **Proposition 3.3** is stated for general a_j ∈ [2^j, 2^{j+1}], with constants 2·4^7, 40 and 80 recomputed by the writer
   (‡). The write-up proved it only for the weight of Theorem A (disjoint N_j, constants 1700 and 96), and the blind proved
   the case a_j = 2^j. Check the far-part bound, the bound 1 + t² ≤ 5·4^j on N_j and the multiplicity-two claim.
2. **Theorem A for all ε > 0**: the passes checked 0 < ε ≤ 1. The extension (r_j → ∞, so (2/π)arctan((r_j − 1)/ε) ≥ 1/2
   for large j) is marked ‡.
3. **Verification status of Theorem A**: the blind proved the existence statement with its own weights Ω♮ and Ω♯. The
   particular weight and all proofs written here were checked by the hostile audit. §1.4 states this; check that the
   wording is accurate.
4. **Lemma 3.1 proof**: written with the blind's normalization of (F2) (exact identity with the constant k_c) instead of
   the write-up's additive constants α(a, y). Check the substitution formula for k_c.
5. **Lemma 5.1** leans on [MNH06, §§2.6.6–2.6.8] and [Va24, p. 10, Lemmas 2–3] for the sums over neighbours, smaller and
   larger cells. The proof only indicates why no step uses regularity of f, as in the write-up.
6. **Vasilyev numbering**: the paper cites the arXiv numbering (Theorem 1, Lemmas 1–3) and says so in the bibliography.
   `problem.tex` cites "Thm. 1.1", perhaps the journal numbering, which was not available to check.
7. **Theorem C**: the part Ω^a is restricted to finite sums of functions in the class of Theorem B or its mirror, which
   contains V_β by §5. Check that this matches the write-up's "V_β^→ parts".
8. **Remark 5.4** uses the blind's (←) variant (spikes at the right ends of blocks) and Borichev's lemma in the form
   [BeHa15, Lemma 1.1]. That lemma was not checked against the full text of [BeHa15].
9. **Shadow script**: `shadow_check.py` prints "(lemma: <= 20)", while the blind's Lemma 3.3 gives 12. The paper states
   the lemma's constant 12 and notes that the message is from an earlier constant.
10. **Novelty paragraph**: the counts "40 works citing [MNH06]" and "4 works citing [Va24]" and the list of related works are
    taken from the hostile audit's search (§11). The "2026 preprint on radial Beurling–Malliavin multipliers in R^d" and
    "Vasilyev's multidimensional papers" are mentioned without bibliographic data, as in the audit. [BeHa15], [HM03a],
    [HM03b] were not checked against their full text (stated in the paper).
11. **Bibliography**: DOIs and pages checked against publisher metadata for [Va24], [BaHa06], [BeHa15], [MNH06]; [MP07],
    [HM03a/b], [BM62], [KK24] by journal metadata; [BeHa04] from the reference list of [MNH06] (Russian, Mat. Fiz. Anal.
    Geom. 11 (2004), no. 4, 380–407). [Li26] is cited as arXiv:2604.24900 as in `problem.tex`; not re-checked.
12. **Quote**: checked against the local text of [MNH06]. The second quote elides two passages with "[...]". Check that
    the page split (p. 729 for the first paragraph, p. 730 for the theorem) is right.
13. **Lemma H** (the write-up's growth bookkeeping) is only described in words in Remark 7.5 as a sketch "not verified".
    The Hardy-type comparison quoted there is attributed to the hostile audit.
14. Remark 3.2's claim "covers every reading of (hΩ_1)′ ≤ C_1" and Remark 5.5(ii)'s "Vasilyev's construction does not need
    absolute continuity" are the blind's and were not rechecked by the writer.
