Curated by Paata Ivanisvili

# STATUS: paper/sparse-maximal-function

Status: DRAFT, paper audit pending (two paper audits). Version 1.0, 30 December 2026, 03:21 PT. (Version 0.9, md5 86f66bfc7690b045697dfa6e1aac5d0d, was written before the blind reconstruction and was not published.)

"An L^1 estimate of the bilinear maximal function by a bilinear singular integral on the line". 28 pages, 20 references, `amsart`. Problem N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14): the third point of the list "What remains open" on the sheet, for n = 1. Record: `targets/sparse-maximal-function/AUDIT.md`.

| | |
|---|---|
| `main.tex` | md5 c4416490c5317d54d8d26a8e4ad4b3fc |
| Source | `targets/sparse-maximal-function/constructor_M.md`, md5 9a835f21b2fe4922e8bd0cbf22165cea |
| Hostile audit | `audit_hostile_M.md` in the same folder, md5 f88b545c6d76f8684086dc4ef076b742: all claims VALID |
| Blind reconstruction | `blind_reconstruction_M.md`, md5 2d07c0a33475ebd83e3500f25a397d20: Theorem 1 and Corollary 2 PROVED at level 2 (the construction and the statements of the key lemmas were given, without proofs); the exact inequality of Section 2 PROVED at level 1 |

## For the two paper auditors: read these first

They differ from the text that the hostile auditor checked.

1. (S1), Step 2: 𝒢 ≤ C_0‖𝓜‖_1 by Green's formula in the regions W_λ. New proof, from the blind reconstruction.
2. Lemma 4, the paragraph "For j > n_0": estimate of M_j by the Cauchy–Schwarz inequality. New proof, from the blind reconstruction.
3. 𝓜 is now sup_{y>0} f_y g_y, not sup_Q ⟨f⟩_Q⟨g⟩_Q. It is used in Proposition 3, (S5), Steps 1, 3 and 4, and in the last paragraph of Section 8.3. Remark 4 (the larger maximal function) depends on this; the hostile audit did not treat it.
4. (N2), (β): the reason for I ⊂ Q.
5. Sections 1.2 (converse), 1.3 and Remarks 1 to 4: written by the author of the paper; the texts of Remarks 1 to 3 follow the hostile audit. The credit to Stein in Section 1.3 was made exact after his note was opened: his Theorem 3 is stated there without proof.

Sources that nobody has opened: Coifman–Meyer–Stein, Theorem 1; the books of Conway, Doob and Garnett; Zygmund 1929. Of four papers that are cited only for comparison (Li–Sun, Li–Wick, Dalenc–Petermichl, Conde-Alonso–Rey) only the abstracts were read. All other quoted theorems were compared with their sources; see the table in `AUDIT.md`.

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs: no undefined references, one overfull box of 2.3 pt.
