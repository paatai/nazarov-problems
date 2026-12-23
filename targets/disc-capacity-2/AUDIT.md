Curated by Paata Ivanisvili

# AUDIT — target `disc-capacity-2` (N147; 21 December 2026, PT)

The question: Borichev, Nazarov and Sodin (Math. Scand. 95 (2004), §6.2) suggest a version of their sublevel-set problem on the unit disc, "with capacity instead of linear measure". Precise form (statement Q-δ₀ of `targets/disc-capacity/NOTE.md`): for logarithmic potentials u of mass ≤ 1 with u ≤ 0 on 𝔻 and u ≤ −δ on E ⊂ 𝔻, do δ ≥ δ₀ and small cap E imply cap{z ∈ 𝔻 : u ≤ −cδ} ≥ (cap E)^{c+ε}?

## Files
| File | md5 | Time |
|---|---|---|
| `constructor_A.md` (audited version) | 91fbe9fbcfd90de0231205a99a82ad4a | 22:12 PT |
| `constructor_A.md` (with Section 12, errata) | f6490ae4392f4879c91ccf029c4be6b0 | 23:36 PT |
| `audit_hostile_A.md` | 9bb117a5579e2b4d44758cbfc4eede10 | 23:28 PT |
| `blind_statements_A.md` (version 2) | fbe26b128572b28df424daaa9c881b6f | 22:09 PT |
| `blind_reconstruction_A.md` | b07ff298c9233c1c20e1d89b7e4a2af9 | 22:46 PT |

`code_audit_A/`, `code_blind_A/`: evidence only.

## Verdict (21 December 2026, 23:37 PT): VERIFIED
- **Blind reconstruction A, level 1 (22:46 PT): VALID**, all claims (Theorems 1, 2, 3(a), 3(b) and the consequences), from the statements alone, with complete own proofs. The step that brings the capacity from the set {U ≥ T}, which may leave the disc, back into the disc is different (reflection in a circle, component by component, constant 60). Additional result: in Theorem 3(b) the factor 1/c can be omitted if cδ ≥ R_*.
- **Hostile audit A (23:28 PT): VALID WITH FIXES** (wording and credits only). Lemmas 0–4, Proposition 5 and Theorems 1–3 are VALID as stated. Numerical attack with extremal functions: no violation (smallest quotients 0.868 and 0.852 against the proven constants 0.0015 and 0.0021).
- Recording (23:37 PT): the proof on the sheet was written out again from both reports and checked line by line; the additional result of the blind reconstruction was checked by the auditor.

## Fixes (all applied: Section 12 of `constructor_A.md`, and the sheet)
F1: "exact order for every pair (δ, cap E)" holds for δ ≤ log(1/cap E), with R_* in place of δ/log(1/cap E). F2: a false clause in Section 7, item 4 (used nowhere). F3: references. F4: the text for the sheet. F5: list of outdated sentences in the earlier paper, two of them false.

## What is known and what is new
Known: the two-constants theorem, Frostman's theorem, truncation of equilibrium potentials; upper bounds for the capacity of one sublevel set (Cuyt–Driver–Lubinsky 1996, Lubinsky 1999); a two-level inequality for the capacity relative to a domain (Kołodziej 2005; Benelkourchi–Guedj–Zeriahi). The Möbius family of Theorem 3(b) is from the project's paper of 7 December.
New as far as we can tell (two independent searches): Theorems 1–3 (on the sheet: Theorem 1 = Theorem 2 here, Theorem 2 = Theorem 3 here; Theorem 1 here is formula (3) of the sheet).

## What stays open
Nothing in the precise form. Not determined: the best constants, and the dependence on c in Theorem 3(b) for cδ < R_*. Not considered: length or area in the disc.

## Not on the sheet (one reader only)
Section 5 of `audit_hostile_A.md`: A1 (for δ ≥ log(1/cap E) the exact order is min{1, e^{(1−c)δ} cap E}), A2 (E in the closed disc and other weaker hypotheses), A3 (spreading lemma in the disc). Short proofs; no second check yet. *Update (22 December 2026, 23:18 PT):* checked since then. In version 2 of `paper/disc-capacity` A1 is Proposition 1.6 and A3 is Proposition 1.7 (paper audits 3 and 4: correct), and A2 for sets in the closed disc is Section 6.3 (second check: valid). The other parts of A2 (arbitrary sets E, measures without compact support, u ≤ 0 on the circle only) are not in the paper.

## Outdated sentences in earlier papers
- `paper/disc-capacity/main.tex` (md5 96191c63…): lines 55, 77, 84, 93, 191, 238, 293, 486–523; false: line 498 ("The mass near E must enter any proof") and line 508 ("therefore has to interpolate"). Table in Section 9 of `audit_hostile_A.md`.
- `paper/sublevel-logarithmic-potentials/main.tex`: line 140 (scope) and lines 500–502 (Question "the disc"). 

*Update (22 December 2026, 23:18 PT):* settled since then. Version 2 of `paper/disc-capacity` contains the theorems of this target, and the two false sentences are gone; `paper/sublevel-logarithmic-potentials` has a dated note with the reference since its version 1.1.

Recorded on the sheet N147 (solved in the precise form) at 23:37 PT.
