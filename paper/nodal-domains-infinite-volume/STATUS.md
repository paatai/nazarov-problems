Curated by Paata Ivanisvili

# STATUS — paper/nodal-domains-infinite-volume

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: "Nodal domains of infinite volume and slowly decaying volume tails for stationary Gaussian fields". Version 1.1, Tuesday 29 December 2026, 22:15 PT. 12 pages, 20 references, `amsart`. (Version 1.0, the audited draft: 29 December 2026, 21:28 PT, 11 pages, 17 references, `main.tex` md5 04cfc7fefdf6b0af82b340e45736a625.)
- Problem N093 (Nazarov–Sodin 2016, Section 1.1.3, p. 208). Target: `targets/nodal-domain-volume-literal`.
- **The random plane wave, and the question for all planar fields with k → 0, stay open.** The abstract and Sections 1.1 and 1.4 say so.

| File | md5 |
|---|---|
| `main.tex` | 5995f093b3af1e8577daa9d62831c7b5 |
| `main.pdf` | f0cf636e6a6ff100bc900b2e1ad4e29e |
| `AUDIT_paper_1.md` | 3078fa56d4660e03ab33d22dda300a1d |
| `AUDIT_paper_2.md` | 34cbf369383dfdb099b1b56aa85dbf75 |

Both audits: fatal 0, major 0. Audit 1: 6 minor, 3 cosmetic; audit 2: 5 minor, 5 cosmetic. Programs: `code_audit1/`, `code_audit2/`, `code/check_constants.py`; no proof depends on them.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No number of a theorem, lemma, remark or equation changed.

## Fixes

A1 = audit 1, A2 = audit 2, O = optional improvement.

| Item | Place | Done |
|---|---|---|
| A1-F1 | Lemmas 5.1, 5.4 | K and n_0 depend also on r |
| A1-F2, A2-2 | Section 1.4 | Beliaev's remark on symmetry; spectral measures with four atoms (Kurlberg–Wigman); text of A2 |
| A1-F3 | Section 1.2 | Alexander refers to the proof of Gandolfi–Keane–Russo, he does not apply their theorem |
| A1-F4, A2-3 | Section 8 | simplest counterexample ψ_0(t_1,t_2) = g(t_1−t_2); lattice example; what Gandolfi, Keane and Russo say on p. 1148 |
| A1-F5 | Section 8 | Theorem 2.2 is used in Alexander's paper only for Theorem 3.4 |
| A1-F6 | Section 1.4 | step from an unbounded nodal domain to an unbounded level line; k → 0 cannot be replaced by ergodicity |
| A1-C1 | proof of Lemma 5.3 | why S meets both half-axes |
| A1-C2, A2-O6 | Section 5.3 | simpler distinction of the two cases (the condition on diam S_0 was superfluous) |
| A1-C3 | Section 8 | page of Theorem 2.2 |
| A2-1 | abstract | the question is open in general for k → 0, not for every field with k of variable sign |
| A2-4 | Section 1.4, problem (1) | results, conjecture and question of Muirhead, Rivera and Vanneuville |
| A2-5 | Section 1.4 | the decay is assumed for q and ∇q, F = q∗W |
| A2-6, A2-7, A2-10 | Section 1.4 | exact reference; hypotheses of Alexander's Theorem 3.4; the case γ = 1 |
| A2-8, A2-9 | Section 5, proof of Lemma 5.4 | range and maximum norm; all points of the squares |
| A2-O1 | Remark 4.3 | a third proof of Lemma 4.2, by the theorem of Köhler-Schindler and Tassion; it uses neither Alexander nor Gandolfi–Keane–Russo |
| A2-O2, O3, O4 | Sections 1.1, 1.2 | 1−ε cannot be replaced by 1; normalization of the source; "contained in the ball" |

Deviations from the texts of the audits:
1. A1-F4 and A2-3 concern the same place. The field ψ_0 and the independent diagonals on ℤ² are from A1; the credit to p. 1148 is from A2. The lattice example of A2 (ψ on hℤ²) is left out, because the diagonals give the same with less.
2. A1-F5 stands two sentences later than proposed, so that the next sentence keeps its subject. The sentence before it now names both fields, ψ_0 and ψ.
3. A2-9: the large squares that touch Q have distance at most nr (not Mr) from Q; written so.
4. A2-O1: two clauses were added, the probability ½ for squares and the ergodicity.
5. Not applied: A1-O1, A1-O2, A1-O3 and A2-O5 (optional; not needed, and the literature of A2-O5 was not compared by a second reader).

The merger compared the new quotations with the sources: Kurlberg–Wigman, Section 2.3; Muirhead–Rivera–Vanneuville, Assumption 1.1, Theorem 1.3, (1.2), Conjecture 1.11, Question 1.12; Nazarov–Sodin, Section 1.2.1; Muirhead–Vanneuville, Assumption 1.5; Beliaev, Section 4.3. All changed places were read again in the PDF (pages 1–3, 7–12).

## How often the statements were checked

- Theorems 1.1, 1.2, 1.3: constructor, hostile audit, blind reconstruction (level 1) and both paper audits. The printed proofs come from the blind reconstruction; both paper auditors derived them again line by line, Lemma 5.1 included, and tested the deterministic step of its proof by two independent programs.
- Proposition 1.4: found in the hostile audit; both paper auditors compared it with the text of the journal (Alexander 1996, pp. 1656, 1665–1667; Gandolfi–Keane–Russo 1988). Alexander's Theorem 2.2 is false as printed; with the invariance under the two reflections neither of them sees a gap.
- Theorem 1.3 is a consequence of a theorem of Duminil-Copin, Rivera, Rodriguez and Vanneuville and is credited to them.

## Sources

| Source | md5 | Used for |
|---|---|---|
| `targets/nodal-domain-volume-literal/constructor_S.md` | 820257ece4978c0ed4fad9898e5ee92d | statements; idea of all constructions |
| `n093_blind_reconstruction.md` (level 1) | c880b7fb1e493de65c42518beb336791 | proofs of Theorems 1.1, 1.2 and 1.3 as printed |
| `n093_audit_hostile.md` | 815db96c1dfb16a387316d1fee936880 | credits, scope, Section 8 (first form of the counterexample) |

The proofs of the blind reconstruction were chosen, because they are shorter: Theorem 1.1 needs no monotonicity of ω and gives entire paths; in Theorem 1.2 a two-scale argument replaces the multi-scale argument of the constructor.

## New

Theorem 1.1 (every m ≥ 2, all conditions of the source: infinite volume with probability at least 1 − ε, no tail bound on the event of finite volume). Theorem 1.2 (planar isotropic fields with k ≥ 0, k → 0: arbitrarily slow tails). Proposition 1.4 (Theorem 2.2 of Alexander 1996 needs one more hypothesis).
