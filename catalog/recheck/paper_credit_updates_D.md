Curated by Paata Ivanisvili

# Credits and corrections in eleven papers, and the sheets N123, N143, N144, N145

22 December 2026, 00:21–01:10 PT (order of the coordinator of 00:21 PT). The exact old and new text of every change is in the `REVISIONS.md` of the paper, a summary at the top of its `STATUS.md`. All builds are clean (four runs, no warnings, no overfull or underfull boxes). The changed passages were read in the PDF. **The new sentences were not read by the paper auditors.** No git command that writes was run.

## 1. Papers

| Paper | Version | Pages | Change |
|---|---|---|---|
| `flotation-homothety-symmetric` | 1.1 | 16 | Credit to A. Stancu, arXiv:2612.31613 (18 December 2026, unrefereed), Theorem 1: one δ, bodies of revolution, and planar symmetric bodies with an axis of symmetry. Novelty sentence restricted (Section 1.2), description in Section 1.3. `REVISIONS.md` created. |
| `turan-small-sets` | 2.1 | 30 | **Propositions 10.2 and 10.3 are unconditional** (Halász 1983, Theorem 1); see Section 3. |
| `turan-constant` | 1.1 | 16 | Ratios close to 1: Halász 1983 (theorem and question) and Lorch–Russell 1988 credited; best known growth rate now min{e^{3.3√(r−1)}, 2r^r/(r−1)^{r−1}}. |
| `centers-mean-width` | 1.1 | 18 | Circumradius bound: Dutkevich 1976, Theorem 1, before Scott 1989 (two places). |
| `triangle-dissection` | 1.1 | 10 | Theorem A (a), (c) for connected pieces: contained in Ferudun, OEIS A397706 (29 September 2026). `REVISIONS.md` created. |
| `barker-larman-planar` | 1.1 | 14 | Haddad, arXiv:2612.32525, Theorem 1.1: exact counterexample in ℝ⁴ (unrefereed, computer-assisted). "The problem is open" in Section 1.1 now refers to 8 December 2026. |
| `exp-sum-zeros` | 1.2 | 15 | Novak, arXiv:2203.10746, Theorem 1.2, would settle Problem 1; the step beyond order n (Section 4.7 there) could not be completed; the problem stays open. Agrees with `targets/hciz-stable-nonvanishing/NOTE.md`. Version 1.1 is the credit correction of 20 December. |
| `density-zero-spectrum` | 2.1 | 22 | Jaye–Mitkovski 2022, Theorem 1.6, after Bourgain–Dyatlov 2018, with its consequence for the support. |
| `random-sparse-zygmund` | 2.1 | 26 | Burstein–Iosevich–Krause, arXiv:2609.12566, Corollary 1.2: Theorem 1.9 (a) with probability at least 1 − n^{−B}. |
| `lattice-lebesgue` | 3.1 | 39 | Alsalem, arXiv:2612.03970, Theorem 3.15 (unrefereed): if correct, L_N(W)/ln N → ∞ for n ≥ 2. |
| `abn-constant` | 1.1 | 7 | Acknowledgment only. |

The prescribed acknowledgment stands exactly once in all eleven papers. Every new version prints its version line on the first page. No page count changed. No theorem changed, except the two propositions of `turan-small-sets`. Four papers have one or two lines that only move a page break.

md5 (`main.tex`, `main.pdf`):

| Paper | `main.tex` | `main.pdf` |
|---|---|---|
| `flotation-homothety-symmetric` | 81a71c8d02bb1a9b80316a97c8a54efb | 5e5e84f32dc35d1ffaf115aa3f33b7a0 |
| `turan-small-sets` | 6264d8a1e28c3d9368585b14a2570e45 | 33bd7378c4ddf807a91a900f10bd0b7e |
| `turan-constant` | 9b0484d97b9c3f9f556adbac3721a044 | cff74cfa95dc53c7f36268048bafd736 |
| `centers-mean-width` | 99afa3cab0278987a15696838fe83eb1 | 45cade5eb66dfd5b483b0d519b48fdeb |
| `triangle-dissection` | d9dcbc7230cb5cc8b6f72803004cb328 | e3bf0682412872b2c174098c316c5438 |
| `barker-larman-planar` | 20c5612a575655a631b4902b1f6a4963 | 171196f54647aaf1c095bf7fba371f9c |
| `exp-sum-zeros` | 09299c083aba5d1eeb46cd8ead09336a | ce96a5b9e867836ffdd219b588f21893 |
| `density-zero-spectrum` | 9fc41f27f3705028423f866943501732 | 12bf664004504738c28e53d3ccb5a7a2 |
| `random-sparse-zygmund` | 65f1483906fec255dc90bc58a9fd45d9 | d029bdafa41d7e8cb6e550ecf1c9ab17 |
| `lattice-lebesgue` | b4b4c3fa6074e8289d5b61509f14d5fe | 5d6b467a6a9862eb7fd94cd4b4531d8a |
| `abn-constant` | 3d1a3ef06ba27a691d44846d00846462 | a7640c79e4fcde6bf1a4dfe2744b6364 |

(Later, 01:53 PT: `turan-small-sets` is at version 2.1, revision 1, after an independent reading of its Section 10.2; md5 values in its `STATUS.md`.)

## 2. Sheets

- **N143.** New item in "Previous results": the gap in the printed proof of Theorem A of Nazarov, Sodin and Volberg (interior maximum of |f|), and a complete repair of half a page. **It proves Theorem A exactly as stated**, with the unrounded Bang degree. The end-point case is taken from N144, item (5) (`targets/bang-degree-2`, Theorem 2 (a); verified there). Around the maximum the n zeros on the shorter side are divided out; the quotient lies in the class with shifted, smaller weights, and the end-point case is used on both sides.
  Tests: the inequality on which the last step rests, 635,595 admissible random cases, no violation; the theorem itself, 3,078 functions with an interior maximum, largest value 0.83e (bound e). **Not checked by a second reader; the sheet says so.**
- **N144, N145.** One pointer each to this repair. On N144 the case was listed under "What remains open".
- **N123.** Credit to Stancu (head, previous results, "What was known", credits of the second theorem, bibliography); index snippet with `our_status` and `status_refs` (already applied). The sheet did not name `paper/flotation-homothety-symmetric`, which contains the main theorems; added.
- **N161, N223, N233.** Version numbers in the line on the paper.

## 3. `turan-small-sets`: what changed in the mathematics

- Halász's Theorem 1 was read again in the publisher's version (p. 259): |f(0)| ≤ 30n²e^{6n√a} max_{a≤x≤a+1}|f(x)| for Re λ_j ≥ 0, 0 < a ≤ 1. His proof was not accessible.
- For real frequencies, the only case used, L. Lorch and D. Russell (part II, 1988) have a complete proof of an inequality of the same form with 3.29 in place of 6. I read it in full and found no error; it quotes an extremal polynomial of Lachance, Saff and Varga (1979), which I did not look up.
- Proposition 10.2 (E an interval): B(x) = 6√(2x/(1−x)); part (i) for δ ≤ 1/2, part (ii) for δ ≤ 1/3. Proposition 10.3 (E a union of at most m intervals): η = 3(4x)^{1/m} ≤ 1/4, B(x) = 6√3 (4x)^{1/(2m)}. In both ε_n = log(30n²). The argument is the one of version 2.
- This is the form that was checked in `targets/halasz-gap-inequality/audit_hostile_A.md`, Section 8 (VALID), and recorded on N234. Proposition 10.1 (frequencies in a lattice) stays conditional.
- Note for the recorder of N234: `targets/halasz-gap-inequality/NOTE_turan_small_sets.md`.

## 4. Sources

Read for this order or for `sheet_update_geometry.md`: Stancu, Theorem 1 and the outline of the proof; Halász, pp. 259–260; Lorch–Russell II, all pages; Novak, Theorems 1.2 and 4.9, Section 4.7; Burstein–Iosevich–Krause, Corollary 1.2; Haddad, Theorem 1.1; Jaye–Mitkovski, Theorem 1.6; Alsalem, Theorem 3.15; Dutkevich, Theorem 1 (statement in the publisher's preview). The proofs of the unrefereed preprints were not checked. The OEIS page could not be opened again today; the sentence rests on the reading for N230.

## 5. For the coordinator

1. **N143/N144: a second reader for the repair.** If it is confirmed, three places change: N144, item (5) ("at most 2𝔫_f in general") and "What remains open"; the remarks on N143 and N145; `targets/bang-degree-2/AUDIT.md`, "Open".
2. **`turan-small-sets`.** The mathematics has a second check, the printed text of Section 10.2 has none. A short reading of pages 25 and 26 is enough.
3. **N234.** Two places are outdated by version 2.1: the bracket at the end of item (vi) and "version 2" in the line on the paper (in the note for the recorder).
4. **`barker-larman-planar`.** The abstract and the open problems still say that the planar question is open, as N116 does. If the counterexample of `paper/barker-larman-counterexample` passes its checks, this paper needs another version.
5. **`lattice-lebesgue`.** Lines 1061, 1064 and 1449 of version 3 (quasi-periodic protrusions; named in `paper_credit_updates_C.md`, Section 5) are not changed. The match between the new theorem on N223 and Proposition E of the paper needs its own look.
