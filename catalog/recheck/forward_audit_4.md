Curated by Paata Ivanisvili

# Forward audit 4: N062, N151, N161 (entries counted as "solved here")

22 December 2026. First version 15:38 PT, final version 15:40 PT. Read for each problem: sheet, `problems.yaml`, README row, `AUDIT.md`, verdict tables of the audits and blind reconstructions, the passage of the source, and the complete proof of the main theorem. None of the three is my own earlier work. **No DOUBT.**

| Problem | Verdict | Question fully answered? | Audit / blind files (md5 as in `AUDIT.md`) | Own attack | Text changes |
|---|---|---|---|---|---|
| N062 | **KEEP** | Yes: every sector, every analytic f in 𝔻 with f(0) = 0 | `targets/bergman-angular-mass-2/`: `audit_hostile_A.md` (VALID); `blind_reconstruction_A.md` (level 1, complete) | proof on the sheet read line by line: correct; thresholds of Theorem 2 confirmed numerically | none |
| N151 | **KEEP, TEXT** | Yes: 1 ≤ p < ∞ and p = ∞ (all ω_ε), with exactly the two hypotheses of the source | `targets/beurling-malliavin-real-variable/`: `audit_hostile_A.md` (VALID); `blind_reconstruction_A.md` (level 1, complete, other proofs) | every step of Theorems A, B, C re-derived: correct; consistent with the weights that have no two-sided majorant | "no harmonic extension" can be attacked; one theorem of the paper was added after its audits |
| N161 | **KEEP** | Yes for functions F ∈ L²(ℝ), and this is what the source asks. Open for F = 1_S; sheet, `our_status` and README row say so | `targets/density-zero-spectrum-3/`: `audit_hostile_A.md`, `audit_hostile_B.md` (VALID); `blind_reconstruction_A.md`, `blind_reconstruction_B.md` (level 1, complete). Stronger forms: `audit_hostile_A3.md`, `blind_reconstruction_A3.md` (level 2; (E) level 1) | proof on the sheet and the proofs of (A)–(E) in the paper read line by line: correct; no conflict with known uniqueness theorems | none (one optional line in `AUDIT.md`) |

**N062**
1. *Question.* arXiv:math/0410341, Section 1: "It remains an open question whether (1.6) persists for arbitrary analytic functions f in 𝔻 vanishing at the origin." Quoted exactly. Marshall and Smith (1999, Section 1) pose the same problem. Theorem 1 answers it for all openings; nothing is left.
2. *Attack.* Extreme case f = 1−(1−z)^{−α}, α = 2−2ε/π: total mass about 4.9/ε, sector about 1.4ε, share about 0.3ε² (the sheet claims ≤ 24ε²). For (p, β) = (1, −½) and (2, 0) the share tends to 0 below the critical angle, like 1/log at it, and to a positive number above it, as Theorem 2 says.
3. *After the checks.* Theorem 1 was not changed. The strong form of Corollary 3 has two proofs, and I re-derived it (only Hamilton's theorem is used); the bound 24ε² has two readers.

**N151**
1. *Question.* The source asks no yes/no question; it regrets that the energy theorem is not yet proved "by using our elementary approach" (§3.4, p. 729; quotation exact). The entry is a new proof of a theorem of 1962, and title, `short_title` and sheet say so. The final report should say "real-variable proof of", never "proved".
2. *Method.* §0.5 of the source excludes complex variables, harmonic functions, potential theory, conformal maps and the Dirichlet integral. The proof respects this, but `our_status` says that no "harmonic extension" is used, while P_ε∗Ω is the harmonic extension at height ε (the source writes ω_ε = |Ext ω|(x+iε)). The paper words it correctly; index and sheet should follow it.
3. *One check only.* Theorem 1.7 of the paper (Makarov–Poltoratski for faster phases) was added after the two paper audits; the sheet lists it as if it had passed both. I read its proof line by line: correct.
4. *Priority* (no dated entry on the sheet). arXiv, all 23 hits for "Beurling–Malliavin", and one web search, 22 December 2026: no earlier real-variable proof.

**N161**
1. *Functions or sets?* **Functions.** Section 1 of the source fixes F ∈ L²(ℝ); title and abstract speak of "a function"; the Theorem gives such an F and adds "In addition, F can be chosen as the indicator function of S". The Remark asks: "In the conditions of the Theorem, it can not be bounded. […] It remains an open question, however, if Q can have uniform density 0". The label is right.
2. *Wording.* The authors' own example is an indicator function, so a reader may expect one. The words "open for indicator functions" must stay in every short text, also in the final report.
3. *Priority.* A web search now returns the sentence that the question was "answered negatively" in December 2026 by two texts on level-zero tilings (Hexagon 2612.00652; DOI 10.5281/zenodo.24788181). I opened both abstracts: they concern the density of the set of translations, another question. No conflict.
4. *After the checks.* The arrangement of the proof on the sheet had no second reader when it was recorded; it now has three (status audit 3, sheet check c, this audit). `AUDIT.md` still says the opposite.

Exact old and new texts: `/tmp/coord/forward/4.md` (N151: three changes; N161: one optional change in `AUDIT.md`).
