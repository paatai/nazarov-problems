Curated by Paata Ivanisvili

# REVISIONS — paper/nodal-count-near-round-metrics

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | a77b6c234999fbcabdb24e6df5b2b2c0 | 1112 lines, 25 pages, 36 references; read completely by both paper auditors |
| **final** | 5ccb609f54ce48cb7bd6eff52a43581c | 1119 lines, 25 pages, 40 references (06:59 PT, 22 December 2026) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (F1–F6, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (issues 1–6, `code_audit2/fixes.diff`). These are all changes (15 replacements, 4 of them new entries of the bibliography). No theorem, no constant and no number of a section, statement or formula changed. The numbers of the bibliography changed.

| Place | Change | Source | Text used |
|---|---|---|---|
| Section 1.1, last paragraph | potentials: "an open cone of potentials V, which contains arbitrarily small ones"; before: "an open cone of small potentials V" | A2-6 | A2 |
| Section 1.5, first paragraph | credit for the averaging method: Moser 1970, Weinstein 1977 | A1-F1 | A1 |
| Section 1.5, ellipsoids | the proof in the unrefereed manuscript [He] was not checked; the exchange of the lists for two equal axes follows from formula (3) in [EK] | A1-F3 | A1 |
| Section 1.5, nodal domains | credit: single eigenfunctions with few nodal domains (Stern, Lewy); generic invariant metrics in dimension three and higher with exactly two nodal domains (Cianci–Judge–Lin–Sutton, Jung–Zelditch) | A1-F2, A2-1 | A1 |
| Section 4.1 | k is chosen for the arguments of Sections 5 and 7; before: Section 5 only | A2-3 | A2 |
| Proof of Proposition 4.2, Step 4 | the factor I₁ = 1 + J₁/m of the main term is written, with its limit | A1-F5 | A1 |
| Proof of Proposition 5.1, Step 2 | reason why F_{W'}^*F_W is a pseudodifferential operator: iterated commutators and Beals's theorem [Zw, Theorem 8.3] | A1-F4 | A1 |
| Proof of Proposition 5.1, Step 3 | c₀ has its support near ℝ² × 𝒪′ | A2-4 | A2 |
| Section 6.1 | the range of s_𝐳 is stated where s_𝐳 is chosen | A2-5 | A2 |
| Section 8.2 | credit: for smooth one-parameter families of metrics Lemma 8.1 is contained in Maji–Mukherjee–Saha, Theorem 4.1 | A2-2 | A2 |
| Bibliography | new: Cianci–Judge–Lin–Sutton, Jung–Zelditch, Moser, Weinstein | A1-F1, A1-F2, A2-1 | data compared with Crossref |
| Preamble | unused macro removed | A1-F6 | — |

Checked at the merge before use: the repaired step of Proposition 5.1 (if B conjugates Weyl symbols up to O(h²), then [Op(a),B] = h²Op(r)B with a symbol r, so an iterated commutator with j operators is O(h^{j+1}); this is more than Beals's theorem needs, and with cut-off functions it applies on W ∩ W′); the number of Beals's theorem in the book of Zworski; the limit in Step 4 of Proposition 4.2; formula (3) of [EK] (for an oblate ellipsoid the eigenvalues of one cluster decrease in |m|, so the increasing list is N_{2l}, …, N_0).

Not used, because optional: the three remarks in Section 7 of audit 1 (Yuan–Li on scarring in higher dimensions; a numerical test of the two waves as an addition to Remark 10.4; a remark on the numbers κ(h)).
