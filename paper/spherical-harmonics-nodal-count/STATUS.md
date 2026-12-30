Curated by Paata Ivanisvili

# STATUS: `paper/spherical-harmonics-nodal-count`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## 29 December 2026, 15:25 PT: Leydold's conjecture for nonsingular harmonics fails already in degree 10 (note, one reference)

The abstract, the text after the corollary on Leydold's conjecture and open question (4) say that this conjecture fails also for n = 10 (icosahedral harmonic, Dharmavaram et al., Phys. Rev. E 95 (2017), 062402; short proof in version 1.3 of the companion paper `paper/spherical-harmonic-components`). The reference to the companion paper now names version 1.3. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `674b277d4a33e1646fd9d4cb9b1aeb90`, `main.pdf` md5 `ad917c34bcfc9ec467ca4fdd565a1ebc`, 18 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `180246b4c8db75133eeee8543ca8d595`, `main.pdf` md5 `e1d2d9954600081af8b498931e8e7755`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

Final version of 22 December 2026, 08:25 PT, 18 pages. Draft 1 (07:30 PT, `main.tex` md5 31c741f344743c1fb2e8bcf7eb45f934) is the version that both auditors read.

- Title: *The number of nodal components of spherical harmonics*. Problem N089. 18 pages, `amsart`, 34 references, one figure.
- Targets: `targets/spherical-harmonics-count-upper` (upper bounds) and `targets/spherical-harmonic-components` (lower bounds, local theorem).
- Question of the source that stays open: the value of kappa_N = limsup n^-2 max N (Nazarov–Sodin, ICM 2010, Section 5.2). The paper says so in the abstract, in Section 1.1 and in Section 10.

| file | md5 |
|---|---|
| `main.tex` | 180246b4c8db75133eeee8543ca8d595 |
| `main.pdf` (contains a time stamp, so its md5 changes with every build) | e1d2d9954600081af8b498931e8e7755 |
| `anc/certify_constant.py` | 4b419352db479717ac3ef5ad2bdb77c1 |
| `anc/certify_constant.txt` (its output) | 635194d58b728d8f69373cb54cedb96e |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.
The certificate runs in about 3 seconds with the standard library of Python 3 only.

## Paper audits

| report | verdict | md5 | `fixes.diff` |
|---|---|---|---|
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES (fatal 0, major 1, minor 14) | ab547918da88c109b09dcf3192a57b82 | df101c86f2ea4a8e410051f9b709b26e |
| `AUDIT_paper_2.md` (with an addendum written at the merge) | ACCEPT WITH FIXES (fatal 0, major 1, minor 5) | c8ad690f8fddaea72c9fd330310d5942 | f89167da58bff907289a36fde00ec671 |

Both audits: all statements correct, all proofs complete; no theorem was changed.

**Applied fixes.** Major (the same point in both audits): Theorem 3(c), a bound for nonsingular harmonics and the existence of a singular maximizer are credited to Leydold's thesis (1993). Minor: abstract; names and ranges in "What was known"; comparison of Theorem 4(a) with the bound for nodal domains; integrability of log|f| in (F5); source of the tree; name of the covering map; condition in Remark 8.8 and the role of the computation; open questions (3), (4); label [Iva26]; link to the thesis.

**Where the audits differ, or their text was not taken literally.**
1. Leydold's bound D(f) <= (n-1)(n-3)+4 for nonsingular f: audit 2 wrote "proved", audit 1 "stated". The paper says "stated". Checked at the merge: the count of arcs in the thesis (pp. 67-70) is not complete for n >= 6; the bound is true, since for n >= 5 Theorem 1 gives less.
2. The credit for Theorem 3(c) stands after the sentence on part (a), not before it, because this sentence begins with "Thus"; the name is not repeated inside the theorem.
3. Remark 8.8: the condition theta_* > arcsin(1/(4s)) is stated before the construction uses it, with the numbers of audit 1.
4. The sentence after Theorem 4 (d <= 12 and large d) was left out of draft 1, because it had been checked once. Audit 1 checked it, and it was checked again at the merge (`code_audit2/check_merge.py`).

## Map: statements, sources, checks

"H" = hostile audit, "B" = blind reconstruction (level 1 if nothing else is said). U = `targets/spherical-harmonics-count-upper`, L = `targets/spherical-harmonic-components`.

| paper | source of the statement | proof used in the paper | checks of the statement |
|---|---|---|---|
| Theorem 1, Lemmas 2.1–2.3, 3.1, 3.2 | U, Theorem 1 | mostly B (bijection of components, tree) | H, B valid |
| Theorem 2, Lemma 5.1 | U, Theorem 3 | B (Lemma 7 and Section 7) | H, B valid (two different proofs) |
| Theorem 3 (a), (c) | U, Corollary 2; (c) is due to Leydold (1993) | B; no decimals | H, B valid |
| Theorem 3 (b) | U, Corollary 2(b) | formula as in the sources; **new short proof of D < M_n**, see below | H, B valid |
| Theorem 4 (a) | U, Theorem 4(a) | as in the sources | H, B valid |
| Theorem 4 (b) | U, Theorem 4(b), form of the sheet | B (Jensen's formula; fundamental group) | H, B valid; form with the maximum: see below |
| Theorem 5 | U, supplement A2 | mixture of both proofs | H, B valid |
| Theorem 6, Lemmas 8.1–8.6 | L, Theorem 4 (lower bound 1/4 + c_0) | B, level 1 (`blind_reconstruction_T4_L1.md`), shortened | H, B (levels 1 and 2) valid |
| Corollary 7 | L, consequence of Theorem 4 | from Theorem 6 and Proposition 2.4 | H, B valid (in the stronger explicit form n >= 2128) |
| Theorem 8 | L, Theorem 3 | as in the sources, shortened | H, B valid |
| Proposition 2.4 | L, Proposition 1 (folklore) | shortened; D = N + 1 from the tree | H, B valid |

The fixes required by the hostile audits are in the text: Jung 2020, Leydold 1996 (Lemma 8 and Section 2), Harnack's bound, Brüning–Gromes, Bérard–Helffer 2014, Jakobson–Mangoubi, the folklore status of Proposition 2.4, the remark on the sentence of the source about (1/2 + o(1))n^2.

## Deviations from the sources (all of them checked by both paper audits)

1. **Theorem 3(b), proof of D(f) < M_n for nonsingular f.** The sources use Sturm's comparison theorem and decimals. The paper uses the convexity of P_n on [cos theta_n, 1], which gives sin theta_n > 2/(n+1) and so N(f) < n(n+1)/2. This argument was written for the paper. The last statement of (b) has o(n^2) in place of the O(n) of the sources, because the finer estimate of theta_n is not proved here.
2. **Theorem 4(b), the maximum of two terms.** B proves both lower bounds for the length of a component and states the sum lambda^2|T|/(4 pi j) + lambda|T|/(2s). Division of the total length by the smaller bound gives the maximum. This one-line step had one reader only; the complete proof is in Sections 6.2 and 6.3.
3. **Theorem 6** is proved without explicit bounds for n. The o(1) terms are in (A1)–(A3), (8.5), (8.6). The order of the limits is: eta -> 0 first, then theta_a and theta_b.
4. **Section 8.7:** theta_* > arcsin(1/28) by hand (new, five lines), and 0.00108 < c_0 < 0.00109 by the certificate, which is a new program (integers and fractions, directed rounding). The value agrees with the earlier interval computation, c_0 = 0.0010820722...
5. **Remark 8.8** (every odd s >= 3 in place of 7, degrees divisible by 4s): the general proof is in `blind_reconstruction_T4_L1.md` of L only; that s = 7 is the best choice is numerical, and the condition theta_* > arcsin(1/12) comes from the certificate. **Remark 8.7** (the neighbourhood in Theorem 8 does not contain a ball of radius C/n) follows from (8.3) and (8.7). The companion paper has the stronger radius 2n^-6.
6. **Theorem 1:** the bound 1 + (n-1)/sin theta_n is stated whenever N(f) is odd (B, remark in Section 4); the hostile audit covers odd n.

Points that a referee should check first: Lemma 5.1 (the interpolation argument with constants that do not depend on the positions of the sign changes), Steps 2, 3 and 5 in Section 5.3, Lemma 8.2 (the lower bound for the amplitude), condition (A3), Lemma 8.3(d), and (2) in Section 9.3.

## Relation to `paper/spherical-harmonic-components` (version 1.1, cited as the companion paper [Iva26])

Theorem 6, Corollary 7, Theorem 8 and Proposition 2.4 are also in the companion paper. It proves the explicit version: the number of nodal components exceeds m^2 + m for every n = 2m >= 2128 divisible by 28, with certified numerical constants. The present paper only quotes this and gives a shorter proof without explicit constants. The open problems 1 (second question) and 3 of the companion paper are answered here by Theorems 1 to 3. The companion paper was not changed.

## Left out on purpose (not checked twice)

- The remark that local arguments cannot give an upper bound below 1/pi (`constructor_A.md` of U, Section 5).
- The consequence of Theorem 4(b) for eigenfunctions of the square without singular zeros (`audit_hostile_A.md` of U, Section 8).
- The slightly better constant for the order ratio 26 (`constructor_B.md` of L), which was never audited.

## Literature

The data of all journal articles were checked in Crossref (for Peetre 1957 and Whitney 1957 it gives only the first page; for Bourgain 2015 it has no volume and pages, they are taken from the companion paper). The theorem numbers of Szegő (8.1.2) and Maggi (14.1) were read in the books, those of Gichev, Jung, Leydold 1996, Eremenko–Jakobson–Nadirashvili, Bérard–Helffer 2014, Jakobson–Mangoubi and Nazarov–Polterovich–Sodin in the arXiv versions or in the published text. Leydold's thesis was read by both paper audits (pp. 9 and 63-73, from the author's page). Not seen: V. N. Karpushkin's papers (known only through reviews and quotations). H. Donnelly's paper was not opened in the audits; the wording is that of the companion paper, which was checked against a review. Ambrosio–Fusco–Pallara: theorem numbers from the blind reconstruction.

## Sources used (md5)

| file | md5 |
|---|---|
| U `constructor_A.md` (with errata) | 017b6f301c05f8702416a024da947048 |
| U `constructor_A2.md` | 2b04ed213471a15aec3cc5b109db25a0 |
| U `audit_hostile_A.md` | b06befd3e14fd7c4bfbb2b0d32f454ce |
| U `blind_reconstruction_A.md` | 53f779a22f6c22c160d7054dd3b33c9b |
| U `AUDIT.md` | dfcc68e7ff35d7262892da3cc0b542c9 |
| L `constructor_A.md`, `constructor_A_lemmaT.md` | 58db3c21060e90dfa4fd6d076b579f9f, eefbebd522b3aa612beb6b2b5455be2e |
| L `audit_hostile.md`, `audit_hostile_lemmaT.md` | f4029f134f644d48a005b52bbcb8cac2, e62cfb37d46eb05b3a0adec4505aefbb |
| L `blind_reconstruction.md` | 8731ba783e15a5bef8249ebe7484825e |
| L `blind_reconstruction_T4_L1.md`, `blind_reconstruction_T4_L2.md` | 4aff10596a8fd73b9a3b75037a5a396b, 0e4681982235bf8a9bab4f30e9035b81 |
| L `AUDIT.md` | 19780d1b2ab186d980ec5241566c3ed5 |
| sheet N089, `problem.tex` | bec1346b191c0e595d4e9bee1bf98165 |
| `paper/spherical-harmonic-components/main.tex` | 333df31b5515f96588efdbf7353b0ab1 |
