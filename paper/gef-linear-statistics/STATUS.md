Curated by Paata Ivanisvili

# STATUS: paper/gef-linear-statistics

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Merged 22 December 2026, 05:48–05:53 PT. FATAL 0, MAJOR 0 in both audits; MINOR 6 (audit 1) and 5 (audit 2). No theorem, no constant and no number of a statement or formula has changed. Every finding is answered in `REVISIONS.md`. The new PDF was read once completely.

| | |
|---|---|
| Title | *Rate functions for smooth linear statistics of zeros of the Gaussian entire function* |
| Problem | N078 (F. Nazarov, M. Sodin, ICM 2010, Section 1.4.4) |
| Targets | `targets/gef-linear-statistics-critical/` (t = κr; one formula for all t), `targets/gef-linear-statistics-2/` (t = cr³) |
| `main.tex` | md5 `2de233e2a0fe57c54ce408b78fb4d4c8` |
| `main.pdf` | md5 `f78974a057e635c1d79e3632b48abb72`, 27 pages, 34 references |
| `AUDIT_paper_1.md` | md5 `c1579552e5977faef944e3d15ceb2997` |
| `AUDIT_paper_2.md` | md5 `a87fe22f3bd6a472f8901ad520ef9744` |
| audited draft 1 | `main.tex` md5 `f1056a0e3ad43167f31c78dc1c017e8a`, `main.pdf` md5 `92c60c0ef67e32b5aa6786cd7f8f8878`, 26 pages, 28 references |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes |
| Numerical checks | `code/check_formulas.py`, output `code/check_formulas.txt`; own computations of the auditors in `code_audit1/` and `code_audit2/` (evidence only; no proof depends on them) |

**The title differs from the working title.** The working title is, up to one word, the title of `paper/gef-deviations`. Two papers with the same title cannot be cited side by side, so I changed it. To go back, change `\title` and `pdftitle` in `main.tex` and the new bibliography entry in Section 6 below.

## 1. What is not known, and what is excluded
- **No closed formula for the free energy p is known, and no good numerical values.** Known are the explicit part q, the bound 0 ≤ p − q < 0.084 on [−2/π, 0], and the value p(−2/π) = (log 2π − γ)/π = 0.401…. The paper says so in the abstract, after Theorem 1 and in Section 1.7.
- **Excluded:** ±h ≤ 0 and t/r³ → ‖h‖_{L¹}/π, the largest possible value. The paper says so in the abstract, after Theorem 6 and in Section 1.7.
- Not known: whether p is differentiable on (0, ∞); the constant in p′(s) ~ c log(1 + πs/2) as s ↓ −2/π.

## 2. Statements, sources and checks
H = hostile audit, B = blind reconstruction (level 1), R = line-by-line reading by a recorder. "Variant" = the proof in the paper differs from the checked proofs in the way described in Section 3; these proofs were read line by line by both paper auditors.

| Paper | Statement | Source | Checks of the statement | Proof in the paper |
|---|---|---|---|---|
| Lemma 3.1 | two correlation inequalities | `constructor_A`, `constructor_A3` Lemma 18 | H, B | constructor |
| Theorem 1(a) | p exists; finite iff s ≥ −2/π | `constructor_A` Thm 1, `constructor_A2` Thm 4 | H, B | existence: constructor; s < −2/π: reconstruction 2.1 |
| Theorem 1(b) | p − q convex, minimum 0 at 0 | `constructor_A3` Thm 7 | H, B | **variant 1** |
| Theorem 1(b) | bound (1.3) | reconstruction, Section 3 | B, R | reconstruction, one estimate changed (variant 5) |
| Theorem 1(b) | p(−2/π) = (log 2π − γ)/π | reconstruction, Section 7, Prop. 3 | B, R; no hostile audit of the target, but both paper audits | **variant 2** |
| Theorem 1(c) | lower bound (1.4) for p′ | `constructor_A4` Thm 10 | H, B | reconstruction (convexity and the exact value) |
| Theorem 1(c) | p ∈ C^{1,1} locally on (−2/π, 0) | `constructor_A4` Thm 12 | H, B | reconstruction, Section 8; Lemma 4.6 is **variant 3** |
| Theorem 2 | large deviation principle at t = κr, rate function J | `constructor_A` Thm 2 | H, B | lower bound: `constructor_A` Section 7, shortened; upper bound: `constructor_A3` 5.2 |
| (1.7), first relation | J(κ) as κ → 0 | quoted: `paper/tsirelson-moderate`, Cor. 3 | paper audits there | quoted |
| Theorem 3(a) | J′ = 4/A_+ iff κ ≥ κ_+ | `constructor_A` Thm 3, `constructor_A3` Cor. 8 | H, B | constructor |
| Theorem 3(b) | exact condition for κ_+ < ∞, examples | `constructor_A4` Cor. 11 | H, B | constructor; real-analytic example with an elementary proof by the preparation theorem (writer) |
| Theorem 3(c) | J strictly convex on [0, κ_+) | `constructor_A4` Cor. 13 | H, B | constructor |
| Theorem 3(d) | variational form of J | `constructor_A` Thm 3(b) | H, B | constructor |
| Theorem 4(a), (b) | all bounded h | `constructor_A3` Thm 6 | H, B | (a) constructor, (b) reconstruction, Section 6 |
| Remark 7.4 | Theorem 3(a), (b) under condition (A) | `constructor_A4` Cor. 11 | H, B | as in the sources |
| Theorem 5 | t = cr³ | `gef-linear-statistics-2`, `constructor_A` | H, B (there) | **variant 4** |
| Theorem A | t ≪ r, r ≪ t ≪ r³, t ≫ r³ | quoted: `tsirelson-moderate` Thm 2; `gef-deviations` Thms 1.2(a), 6.1 | paper audits there | quoted, not repeated |
| Theorem 6 | one formula, uniform in t | `constructor_A3` Cor. 9 | H, B | constructor |

Theorem 5 is proved in full because no other paper contains it.

New with the merge, from audit 1, short and checked by the second auditor: the squares in Theorem 1(a) can be replaced by other sets (after Proposition 5.1); log P{r n̄ ≥ t} ≤ −4rt/A₊ + r²P(4/A₊) + o(r²) uniformly in t (after Proposition 5.2), so the upper bound in Theorem A(ii) does not need the interpolation theorem; I_h(c) ≥ 4c/A₊ for all c (Section 9).

**Not used:** `code_audit1/optional.diff` (the excluded case ±h ≤ 0, t/r³ → ‖h‖₁/π, if the set {h ≠ 0} is, for example, convex; and an example for which the formula is false there). It has a proof by audit 1 and no second check. The paper still calls this case excluded.

## 3. Proofs that were new in draft 1
Both paper auditors read these proofs line by line and found them complete and correct (audit 1, Section 2.1; audit 2, Section 3).

1. **Section 4.5** (p − q convex). Polar coordinates for the vector of the Taylor coefficients, applied to ψ_ε, and ε → 0 after the limit of large discs. This replaces the Gibbs argument of the constructor and the small-value estimates of the reconstruction.
2. **Section 4.6** (value at −2/π). The trial measure and the estimates (i)–(iii) are those of the reconstruction. New: the tail F − F_N is removed by Jensen's inequality, and the error term Y is bounded by estimate (iv), Hadamard's inequality for the determinantal process, and by Step 4. In the reconstruction this was a comparison of exponential moments with Hölder's inequality.
3. **Lemma 4.6** (density of F̂(z) at 0 under the tilted law). The monotonicity in Q and the sparse lattice are from the reconstruction. New: the bound (4.13) follows from one comparison of covariances, with the function σ(z)F(√δ z), where σ is the sigma function of the lattice Hℤ². In the reconstruction there was a construction of interpolating functions with two sigma functions. The positivity of the kernel used here was also tested numerically (`code/check_formulas.txt`, part 3).
4. **Sections 8.3–8.6** (t = cr³). The polynomial has a fixed leading coefficient λ_r (1 for the upper bound, e^{−δr²} for the lower bound). So all zeros stay in a disc of radius r⁴ and no normalization by a supremum is needed. Localization, comparison and truncation are from the reconstruction.
5. **Smaller changes.** Proposition 5.1 includes the level w = 2/π; Remark 5.4 (exponential moments for every θ, end points included); Lemma 2.4 replaces the lattice estimates of the constructor; Lemma 7.1 uses disjoint discs; the estimate of x_k in Section 4.3.

## 4. A4 (criterion for κ_+, regularity of p): included
The blind check was finished at 04:25 PT, and `AUDIT.md` records A4 as verified since 04:40 PT (see also `NOTE_A4.md` in this folder). The results are in Theorem 1(b), (c), Theorem 3(b), (c), Remark 7.4 and Sections 4.6, 4.7, 6. No place is left open for it.

## 5. What a referee should check first
1. Lemma 3.1(a): the FKG inequality for the mixing variables, and the passage from finitely many points to the field.
2. Section 4.6, estimate (iv) and Step 4; then the final count: log Γ(K), log Γ(N), log Σ′_N, and K ≤ 3τN.
3. Lemma 4.6: the kernel inequality, and that s/δ stays in [−2/π, 0).
4. Section 4.5: the order of the limits (ϱ → ∞ first, then η → 0).
5. Proposition 5.1, upper bound: the order of the levels and the use of the lower bound for Q∖E_j.
6. Proposition 5.3: the constant c_1 does not depend on ε, and the limit ε → 0 when J is affine.
7. Lemma 8.1 (comparison) and Lemma 8.4 (the event G′ has probability close to 1; the coefficients).
8. The statements quoted from the two companion papers (Theorem A, (1.7), (9.2)).

## 6. Patches for the companion papers
**Applied on 22 December 2026, 21:22 PT** (both lists, with the optional items 8 and 9): `gef-deviations` is now version 2.6, `tsirelson-moderate` version 1.3. The text below is that of the merge.

The sentences of `paper/gef-deviations` that were outdated in version 2.3 (Problems 7.1 and 7.3 "open") were already corrected in version 2.4 (04:17 PT), with reference to the sheet [N078]. What remains is to cite this paper instead of the sheet. Version 2.5 of `paper/gef-deviations` (22 December 2026) only adds a missing credit (Drewitz–Liu–Marinescu; Shiffman–Zelditch–Zrebiec). I checked the patches again: every old text below occurs exactly once in version 2.5 and in `tsirelson-moderate` 1.2, and the theorem numbers quoted here did not change with the merge.

### `paper/gef-deviations/main.tex`, version 2.5 (md5 `503715fe6160d3c00ec99eb74f96f3cf`)
1. Old: `\date{Version 2.5, 22 December 2026}`
   New: `\date{Version 2.6, 22 December 2026}`
2. Old: `they have been found since \cite{N078} (see the notes after Problems~\ref{prob:rate} and~\ref{prob:macro}).`
   New: `they have been found since \cite{Iva26b} (see the notes after Problems~\ref{prob:rate} and~\ref{prob:macro}).`
3. Old: `Problems~\ref{prob:rate} and~\ref{prob:macro} have been answered in \cite{N078}; see the notes after them.`
   New: `Problems~\ref{prob:rate} and~\ref{prob:macro} have been answered in \cite{Iva26b}, by Theorems~2 and~5 there; see the notes after them.`
4. Old: `The limits exist for every $\kappa>0$ \cite{N078}.`
   New: `The limits exist for every $\kappa>0$ \cite[Theorem~2]{Iva26b}.`
5. Old: `The main steps of the proof are given in \cite{N078}.`
   New: `The proof, the case of bounded functions $h$, and one formula for all $t$ are in \cite{Iva26b}.`
6. Old: `The limits exist \cite{N078}. Let $h\not\equiv0$`
   New: `The limits exist \cite[Theorem~5]{Iva26b}. Let $h\not\equiv0$`
7. Bibliography, delete the entry that begins with `\bibitem[N078]{N078}`. After the entry `\bibitem[Iva26]{Iva26}` insert:
   `\bibitem[Iva26b]{Iva26b}`
   `Curated by Paata Ivanisvili, \emph{Rate functions for smooth linear statistics of zeros of the Gaussian entire function}, preprint (2026).`
8. Optional. Old: `then $J(\pm\kappa)$ is a linear function of $\kappa$ for large $\kappa$.`
   New: `then $J(\pm\kappa)$ is a linear function of $\kappa$ for large $\kappa$; the exact condition is given in \cite[Theorem~3]{Iva26b}.`
9. Optional. Old: `The proofs in Section~\ref{sec:huge} do not use it either.`
   New: `The proofs in Section~\ref{sec:huge} do not use it either. The sharp constant $4/A_\pm$ can also be proved without the interpolation theorem \cite{Iva26b}.`

### `paper/tsirelson-moderate/main.tex`, version 1.2 (md5 `209adc47f77a192e6d3c2763738bcfcd`); not asked for, same reason
1. Old: `\date{Version 1.2, 22 December 2026}`
   New: `\date{Version 1.3, 22 December 2026}`
2. Old: `Problems~7.1 and~7.3 of \cite{Iva26} have been answered since \cite{N078}.`
   New: `Problems~7.1 and~7.3 of \cite{Iva26} have been answered since \cite{Iva26b}.`
3. Old: `The limits exist for every $\kappa>0$ \cite{N078}. For real $s$ let`
   New: `The limits exist for every $\kappa>0$ \cite[Theorem~2]{Iva26b}. For real $s$ let`
4. Bibliography: as in item 7 above.

If the theorem numbers of this paper change in a later draft, items 3, 4, 6, 8 (first list) and item 3 (second list) change with them.

## 7. Bibliography
- The four entries added with A4 were checked in Crossref: Berndtsson, Math. Ann. 312 (1998), 785–792; Cordero-Erausquin, Math. Z. 249 (2005), 401–410; Hörmander, Acta Math. 113 (1965), 89–152; Seip–Wallstén, J. Reine Angew. Math. 429 (1992), 107–113 (Crossref gives 107–114; the page range is that of `gef-deviations`). Chafaï, arXiv:2608.19358: title and abstract read in arXiv.
- Not opened for this draft: the papers of Hörmander, Berndtsson, Cordero-Erausquin and Seip–Wallstén. They are cited for standard facts and for credit, following `constructor_A4`, `AUDIT.md` and `gef-deviations`.
- Theorem, corollary and problem numbers quoted from the two companion papers were compared with `gef-deviations` 2.4 and `tsirelson-moderate` 1.2; they are the same in `gef-deviations` 2.5.
- The six entries added with the merge: Drewitz–Liu–Marinescu (Theorem 1.2, Example 3.5) and Shiffman–Zelditch–Zrebiec (Theorem 1.5) were compared with the arXiv texts by both auditors; Jancovici–Lebowitz–Manificat, Nazarov–Sodin–Volberg and Sodin–Tsirelson I, III with Crossref and zbMATH.

## 8. Sources (md5)
| file | md5 |
|---|---|
| `gef-linear-statistics-critical/constructor_A.md` | 5cb44cf099bf4fef8a1ac3d64cfcc138 |
| `…/constructor_A2.md` | cab6ffb83d6a4b0901726359442f5d3f |
| `…/constructor_A3.md` | 282f115feb0f6f553871309c31a2f2d0 |
| `…/constructor_A4.md` | 9fb326fdb57bf2498f5666fcd9e4cf17 |
| `…/audit_hostile_A.md` | 6d38a711930f8fd6dd2b25905fb16be6 |
| `…/audit_hostile_A3.md` | 137f2e0b7b5e22b592fc569c6ce577af |
| `…/audit_hostile_A4.md` | fa5e098c2ca1532cd6e80651c7359b9b |
| `…/blind_reconstruction_A.md` | c7f7e8f8c09d05c36280c259aabcb832 |
| `…/NOTE_completeness.md` | 724396a9f538b3e15c0e3dac60f4b24c |
| `…/AUDIT.md` | 9ab22d67a43fc9a00c4a5758959aa941 |
| `gef-linear-statistics-2/constructor_A.md` | abf1530900e87e14ed9f5289fd57317e |
| `gef-linear-statistics-2/audit_hostile_A.md` | 4f0e8a2ef777245200135dacf97cac29 |
| `gef-linear-statistics-2/blind_reconstruction_A.md` | e56df6c1dc46476258c68c2f70b70789 |
| `gef-linear-statistics-2/AUDIT.md` | 0e70cae4ed695a9f9dd3238cef93a828 |
| `problems/N078-*/problem.tex` | 52225da09c0abedcc71f6100bd3a4e10 (when draft 1 was written) |
