Curated by Paata Ivanisvili

## Version 1.6 (11:18 PT, 30 December 2026): the dated note no longer calls a question open; the paper stays FINAL

The question whether every disc of radius εn contains at most n−1 zeros is answered: yes (`paper/exponential-polynomial-zeros`, Section 4.1, revision 1; `paper/turan-canonical-mean`, Theorem 4.1). Changed: the last but one sentence of the dated note, and the version line. **The new words were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.6".
15 pages. `main.tex` md5 `765c13a4c7bec3cb20bf7985c0ff551f`, `main.pdf` md5 `b2991bb55d6ba3572cfbe035ccb950f2`.
The version before: `main.tex` md5 `747e8f0b56b6552195c59e5814a29ca3`; its record follows.

## Version 1.5 (20:58 PT, 22 December 2026): the abstract no longer calls the problem open; the paper stays FINAL

The abstract still said that the problem remains open; only the dated note below it said that it is solved (`paper/exponential-polynomial-zeros`; problem N125). The abstract now says that the problem was open when the paper was written and has been solved since. Its last sentence, on what is missing, is deleted, because that question is answered too. The dated note is adapted.
No theorem, proof or number of a statement changed. The author line is unchanged. The version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.5".
Acknowledgments: standard acknowledgment sentence.
15 pages. `main.tex` md5 `747e8f0b56b6552195c59e5814a29ca3`, `main.pdf` md5 `7cf2849d3d487bdd4889b78cd85671ce`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `51ba7844b347ba16a990111970821ccf`, `main.pdf` md5 `2a2593ffb04cbf0512bb64029f192f34`; its record follows.

## Version 1.4 (06:48 PT, 22 December 2026): a quotation corrected; the paper stays FINAL

Voorhoeve's result on small discs, quoted from the survey of van der Poorten, is on p. 28 (not p. 29) and is stated there for n >= 4 and radius at most 1/(8 Delta) (not n > 4). The page was read in the digital copy of the journal (image of the original page). Changed: abstract, Section 1.2 (item "The case l = 1"), last sentence of the dated note, version line. No theorem, proof or number of this paper changed. The constant 2/pi in the bound of Khovanskii and Yakovenko, (1.10c), was compared with the original (p. 108) and is correct in Section 1.2; no change. The corrections were found in the paper audits of `paper/exponential-polynomial-zeros` and in the record of N125. Exact text: `REVISIONS.md`, section "Version 1.4".
15 pages. `main.tex` md5 `51ba7844b347ba16a990111970821ccf`, `main.pdf` md5 `2a2593ffb04cbf0512bb64029f192f34`.

## Version 1.3 (05:51 PT, 22 December 2026): dated note that Problem 1 is solved; the paper stays FINAL

Problem 1 has a positive answer: at most (n-1) + C r zeros in every disc of radius r, for all n and r (`paper/exponential-polynomial-zeros`; target `exponential-sum-zeros-2`, hostile audit VALID; the new paper is draft 1). A dated paragraph after the abstract says so and lists what is superseded: Theorem D (up to the values of the constants), the statements that Problem 1 is open, and the open questions of Section 8 ((8.2) and Question 8.2, both answered positively). Theorems A, B, C and E are not superseded. One reference added, version line changed. No theorem, proof or number changed.
**The new paragraph was not read by the paper auditors.** Exact text: `REVISIONS.md`, section "Version 1.3". The line "Problem 1 remains open" in the older entries below is out of date.
15 pages. `main.tex` md5 `ac5b3c40519d224c9fa0212375db99a3`, `main.pdf` md5 `c1d861f0fbb91483fac98cdc5f4adda7`.

## Version 1.2 (01:03 PT, 22 December 2026): a statement on matrix integrals that would settle Problem 1 is cited; the paper stays FINAL

By Theorem E, a theorem stated by J. Novak (arXiv:2203.10746v1, 2022, Theorem 1.2: the HCIZ integral has no zeros in a complex neighbourhood of 0 of the natural size, uniformly in n) would give a positive answer to Problem 1. Its proof is written there for Taylor coefficients of order at most n; the extension to orders up to a constant times n^2 (Section 4.7 there) is described as a mechanism, and we could not complete it. So Problem 1 is still called open. The last paragraph of the subsection on known results says so; one reference added. (Version 1.1 is the credit correction of 20 December 2026.)
No theorem, proof or number changed. The version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
15 pages. `main.tex` md5 `09299c083aba5d1eeb46cd8ead09336a`, `main.pdf` md5 `ce96a5b9e867836ffdd219b588f21893`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1.1, the text before: `main.tex` md5 `dda2da7f64b0e5f6027cceb9a2517049`, `main.pdf` md5 `74a3245bdf32edc581c8cff693c456d4`; its record follows. The paper stays FINAL.

# Status — paper/exp-sum-zeros

- Target: exp-sum-zeros (P004-Q1; problem N125). Nazarov's Problem 1 from *On the theorems of Turán, Amrein–Berthier and
  Zygmund*, Zap. Nauchn. Sem. POMI 201 (1992), 117–123, p. 120 (motivating sentence at the bottom of p. 119); quoted verbatim
  in Russian, with translation and location, in §1.1, following `catalog/papers/P004.md` and `targets/exp-sum-zeros/NOTE.md`.
  The same question in Nazarov, Algebra i Analiz 5 (1993), §4.1 (lines 4773–4792 of the archived `paper.tex`) is quoted too.
  (History) **Problem 1 remains open**; the paper says so in the abstract, in §1.2 and at the start of §8. (Solved since; see Versions 1.3 and 1.5 above.)
- Paper: `main.tex` / `main.pdf`, **15 pp.**, "Zeros of exponential sums in discs: partial results on a problem of Nazarov",
  author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Author "Curated by Paata Ivanisvili", Creator and
  Producer empty. Three or more pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes;
  auxiliary files removed. The only mention of companies or software agents is the required last line before the
  bibliography. `main.tex` 778 lines (md5 ecc1437b…), `main.pdf` md5 15d16723… (revised version; audited version:
  `main.tex` 776 lines, md5 b6dc0a4b…, `main.pdf` md5 f1149cea…, 15 pp.; changes listed in `REVISIONS.md`).
- Written from `targets/exp-sum-zeros/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_A.md`,
  `blind_B.md`). Fixes F1–F9 of `audit_hostile.md` are applied (list below).

## Contents and status of the results
Numbering as in the compiled paper. Theorems A–E in §1.3 summarize the results proved in §§3–7.

| Item | Statement | Status |
|---|---|---|
| §1 | problem, verbatim quotes, known results (Tijdeman, Voorhoeve, Nazarov's Lemma 4.2, Khovanskii–Yakovenko Theorem 2, Langer, Hayman's Theorem 7 with 0.025, and 0.0508 from Hayman's deduction with Rahman–Stankiewicz's Lemma A′ and Theorem 6′), statements, novelty | — |
| Lemma 2.1, Lemma 2.2 | zeros of order ≤ m−1 for m distinct frequencies; every p ∈ 𝓔_n uses n distinct frequencies of the closed unit disc; (P) ⟺ (P′) with the same δ | elementary |
| Prop. 2.3 | n = 2: N_p(D) ≤ ⌈2r/π⌉, attained by sin z; (P) for n = 2 iff δ ≤ π/2 | KNOWN (elementary); verified list |
| Cor. 2.4, Ex. 2.5 | collinear spectra: (P′) with δ = π/2 via Langer's lemma, sharp | KNOWN (Langer; Nazarov Lemma 1.3); verified list |
| end of §2.2 | non-collinear spectra: Khovanskii–Yakovenko Theorem 2 (path length), δ ≍ n^{-1/2} in general | KNOWN, cited (F1) |
| Lemmas 3.1–3.2, Thm. 3.3, Remark 3.5 | Turán's lemma and its interval version; N ≤ g(K)(n−1) + C_K r for all K > 1; K = 6 gives Nazarov's 4(n−1)+7r; two slips in Nazarov's proof of Lemma 4.2; Voorhoeve's 2(n−1)+(4/π)r is better at ε = 1 | KNOWN argument (Nazarov), re-optimised; verified list (F3) |
| Cor. 3.4 = Thm. D | N ≤ (1+ε)(n−1) + C(ε)r; (P) for l ≥ εn with δ(ε) | KNOWN: Tijdeman 1971, Theorem 1 (2.2) with s = t large (found by the literature re-check of 2026-12-20; credit corrected in the paper); our proof re-optimises Nazarov's argument; verified list |
| Lemmas 4.1, 4.2, Thm. 4.3 = Thm. E, Remark 4.4, Lemmas 4.5, 4.6 | Newton–Hermite; HCIZ for complex arguments; zero criterion Φ_Λ(x) = 0; factorisation p = C∏(w−a_j)g(w); Weingarten second moments, Lipschitz constant 2√n s | HCIZ classical; criterion new as a stated tool as far as we can tell; verified list (F5) |
| Lemmas 5.1–5.2, Thm. 5.3, Cor. 5.4 = Thm. A | RMS spread ≤ 0.26 ⟹ no p ∈ 𝓔_n vanishes on the n points; every open disc of radius 0.26 has ≤ n−1 zeros (Hayman: 0.025; 0.0508 with the refinements of Rahman–Stankiewicz; 1/8 for n > 4 attributed to Voorhoeve by van der Poorten 1977, p. 29) | NEW as far as we can tell; verified list; constants in `code/concentration_constants.txt` |
| Cor. 5.5 | further zero after n−1 zeros; 0.26 n/√(n−1) after an (n−1)-fold zero; N = n−1 in D(ā, 0.24√n) if s_a ≤ 0.1 | immediate from Thm. 5.3; **beyond the verified list**, checked by both paper audits |
| Prop. 5.6 | Cor. 5.4 for Hayman's quasi-polynomials (divided-difference approximation + Hurwitz) | audit fix F4; **beyond the verified list**, blind-checked by paper audit 1 |
| Prop. 5.7, Thm. 5.8 | SU(n) log-Sobolev constant 2/n ⟹ for s(x) ≤ 0.3358, \|e^{−in x̄ λ̄}Φ_Λ(x) − 1\| < 0.99978, so \|Φ_Λ(x)\| > 2.2·10⁻⁴\|e^{in x̄ λ̄}\|; radius 0.3358 in the second statement of Thm. 5.3, in Cor. 5.4 and in the displayed inequality of Cor. 5.5 (statement reworded after paper audit 2, R1) | NEW as far as we can tell; **beyond the verified list**, blind-checked by paper audit 1; `code/sun_constants.txt` |
| Thm. 6.1 = Thm. B(a), and Thm. B(b) for n ≥ 64 | (n−1)-fold zero: (i) Hermite–Genocchi form p(a+u) = C u^{n−1} E e^{iu⟨t,λ⟩}; (ii) (n−1)+eR in D(a,R); (iii) for n ≥ 64, \|e^{−iuλ̄}φ(u) − 1\| < 0.0755 and no other zero in D(a, 0.29√n) | (i) KNOWN (F6); (ii), (iii) NEW as far as we can tell; verified list; `code/contour_constants.txt` |
| Remark 6.2 | (1) 0.29√n for all n ≥ 2 (F(n) ≤ F(3) < 0.343, F decreasing; n = 2 by Prop. 2.3) = Thm. B(b) for 2 ≤ n ≤ 63; (2) 0.26 n/√(n−1) and 0.3358 n/√(n−1) (so Thm. 5.8 gives Thm. B(b) with a larger radius); (3) (P′) with δ = 1/(2e) for discs containing a | **beyond the verified list** (immediate consequences); (1) blind-checked by paper audit 2 |
| Thm. 6.3 = Thm. B(c) | no other zero in D(a, n/40) for n ≥ 117 (saddle point, Bromwich integral, monotone margin m(n), m(116) < 0 < m(117)) | NEW as far as we can tell; verified list (F2); `code/saddle_margin.txt` |
| Remark 6.4 | order n sharp: two-point spectrum {±1}, φ = Bessel function, first zero j_{(n−1)/2,1} = n/2 + O(n^{1/3}), Hurwitz | verified list |
| Thm. 7.1(a), Cor. 7.2 = Thm. C | s_a ≤ 0.1 ⟹ N(D(ā,R)) ≤ (n−1)+eR+0.28 (0.13 if s_a ≤ 0.05); (P′) with δ = 0.1535 for discs with \|z_0−ā\| ≤ r | NEW as far as we can tell; verified list |
| Thm. 7.1(b) | constant 0.0904 in place of 0.28 | **beyond the verified list**, blind-checked by paper audit 2 |
| remark after Thm. 7.1 | s_a ≤ 0.26 ⟹ +3.06 | **beyond the verified list**, checked by both paper audits (same proof; `code/concentration_constants.txt`) |
| Prop. 8.1, (8.2), Question 8.2 | (P′) ⟺ linear bound for radii 1 ≤ r ≤ εn; uniform excess in unit discs (disc case of the Khovanskii–Yakovenko §3.4 question) is open; positive answer to Question 8.2 ⟹ (8.2); the strengthened version (s_a ≤ r, K(r+R)) is equivalent to (P); lower bound for max\|g\| would answer Question 8.2 when g ≢ 0 (\|g(0)\| bounded below for s_a ≤ 0.3358) | proofs written for the paper; **beyond the verified list**, blind-checked by paper audit 2 |
| §8.1 | ρ_2 = π/2, ρ_n ≥ 0.26 (0.3358), ρ_3 ≤ 1.8498, ρ_4 ≤ π/√2; expectation that the two-point spectrum is extremal | observations, not used in proofs (F9); `code/evidence_checks.txt` |
| §9 | list of scripts | — |

## Statements beyond the verified list
Complete proofs are in the paper. Both paper audits checked all six items and found them correct; each item except 5 was
also blind-checked, i.e. derived independently by one audit before it read the paper's proof:
1. Theorem 5.8 with Proposition 5.7 (radius 0.3358; SU(n) log-Sobolev inequality with constant 2/n, Herbst, Poincaré;
   B(0.3358) < 0.99978). Blind-checked by paper audit 1 (`AUDIT_paper_1.md`, derivation 2(a)). The statement of
   Theorem 5.8 was reworded after paper audit 2 (R1): it now claims |Φ_Λ(x)| > 2.2·10⁻⁴|e^{in x̄ λ̄}| for s(x) ≤ 0.3358,
   not the 0.127 of Theorem 5.3. Since the revision it is also cited after Theorem B, for the larger radius 0.3358 n/√(n−1).
2. Theorem 7.1(b) (cluster constant 0.0904). Blind-checked by paper audit 2 (`AUDIT_paper_2.md` §4, 2(a)).
3. Proposition 5.6 (Hayman's quasi-polynomials; audit fix F4). Blind-checked by paper audit 1 (derivation 2(b)).
4. Remark 6.2(1) (0.29√n for all n ≥ 2). Blind-checked by paper audit 2 (§4, 2(b)). Since the revision, Theorem B(b) is
   stated for every n ≥ 2 and rests on this remark for 2 ≤ n ≤ 63.
5. Corollary 5.5, Remark 6.2(2)–(3), the remark after Theorem 7.1 (+3.06 for s_a ≤ 0.26). Checked by both audits.
6. Proposition 8.1, the implications from Question 8.2 to (8.2) and to (P), and the Jensen remark in §8. Blind-checked by
   paper audit 2 (§4, 2(c)). The sentence of §8 that limited the lower bound for |g(0)| to s_a ≤ 0.267 was corrected
   to 0.3358 (audit 1, R1 = audit 2, R2).

Omitted from the paper: radius 0.15n for n ≥ 120 (blind reconstruction B, not hostile-checked) and A6u (ℓ¹ criterion and
ℓ¹ cluster bound, hostile-valid only).

## Audit fixes applied
F1 (Khovanskii–Yakovenko Theorem 2 cited for the path-length bound, §1.2, §2.2); F2 (monotone margin, n ≥ 117, Thm. 6.3);
F3 (Remark 3.5 and the paragraph before it: "at most", corrected logarithm, Voorhoeve better at ε = 1); F4 (Prop. 5.6);
F5 (Lemma 4.2: both sides entire, vanishing on ℝ^{2n}; McSwiggen (1.2)); F6 (after Thm. 6.1: Hermite–Genocchi, B-splines,
Carlson, Mazanti–Boussaada–Niculescu); F7 (no later improvement of Hayman's Theorem 7 found, §1.2); F8 (known disc bounds
and Rahman–Stankiewicz in §1.2); F9 (§8.1: j_{(n−1)/2,1} for the two-point spectrum, π(n−1) for equispaced real nodes).
The revisions requested by the two paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`) are listed in `REVISIONS.md`.

## References
Twenty-two items. Checked against the sources (kept in `/tmp`, not in the repository): [Ha] Hayman 1973, Theorem 7 (max{0.025,
0.15n^{-1/2}}), Theorem A (Tijdeman) and p. 118; [KY] Theorem 2, (1.10a)–(1.10c), §3.3 with Voorhoeve's bound (3.4), §3.4
(Chebyshev excess question); [RS] title, volume, pages, Lemma A′ (1.5) and Theorem 6′ (pp. 166–167), which inserted into Hayman's
deduction of Theorem 7 [Ha, pp. 129–130] give (√5−1)/(4e√5) > 0.0508 in place of 0.025 (RS do not discuss Theorem 7;
checked during the revisions, see `REVISIONS.md`); [McS] (1.2), (1.3), and the issue "no. 3–4" (the publisher lists
Vol. 67, No. 3/4; Crossref lists issue 3); [MM] Lemma 16, Theorem 15 and its proof (constants 6/N on U(N), 2/N on SU(N),
Hilbert–Schmidt metric), Corollary 17 (exp(−Nt²/(12L²))), appendix conventions; [Na1] Russian text against
`catalog/papers/P004.md`, DOI from `NOTE.md`; [Na2] archived `paper.tex`: Lemma 1.3, (1.2), §4.1, Lemma 4.2 and its proof (lines 4642–4677), lines 4773–4792; [DLMF] 10.9.4,
10.21.40; [Fr] arXiv metadata (cited neutrally as an unrefereed preprint). Cited only through secondary sources: [Ti] (Theorem A via
[Ha]; Theorem 1, (2.2), via its restatement in [Wa], Numdam STNB_1971____A4_0), [Vo] (via [KY]; the 1/8 result via [vdP], p. 29, read from a poor scan), [Le] Theorem 5.3 (via [MM]). Bibliographic data of [Ca], [dB], [HC], [IZ], [La], [MBN], [Ro], [Tu]
not re-checked against the originals.

## Code
`code/`: `concentration_constants.py`, `contour_constants.py`, `saddle_margin.py`, `sun_constants.py`,
`turan_constants.py` (interval arithmetic, mpmath.iv) and `evidence_checks.py` (floating point, fixed seed; evidence only),
each with its `.txt` output. All rerun on the final numbering (exit code 0); every constant quoted in the paper matches
the outputs. Rerun again after the revision, unchanged: exit code 0, outputs byte-identical to the committed `.txt` files;
`concentration_constants.py` takes about half a minute of CPU time, the others a few seconds. Total size 60 KB.

## Status
**FINAL** (passed two independent paper audits; both round-3 confirmations PASS on main.tex md5 a7c76bdf…, main.pdf md5 b6c307ec…; `REVISIONS.md` rounds 1–3).
Credit correction of 2026-12-20 (no mathematical change, not re-audited): Theorem D credited to Tijdeman's Theorem 1, (2.2); Voorhoeve's 1/8 for n > 4
(as reported by van der Poorten) added; acknowledgment replaced by the standard sentence. Now main.tex md5 dda2da7f…, main.pdf md5 74a3245b…; see `REVISIONS.md`.

## Audits
- 2026-12-06 20:03 PT: paper audit 1 (bc-f1c6cf9a…) and paper audit 2 (bc-6f60e92c…) launched. Blind checks of the statements beyond the verified list:
  audit 1 re-derives items 1 (radius 0.3358 via SU(n)) and 3 (quasi-polynomials) and checks item 5; audit 2 re-derives items 2 (cluster constant 0.0904),
  4 (0.29√n for all n ≥ 2) and 6 (§8 reduction).
- 2026-12-06 20:38 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS** — mathematics correct throughout (HCIZ criterion,
  Meckes–Meckes constants 6/n on U(n) and 2/n on SU(n), Hayman's Theorem 7, Khovanskii–Yakovenko Theorem 2, the saddle-point n/40 proof); its blind
  derivations of item 1 (radius 0.3358) and item 3 (quasi-polynomial extension) agree with the paper; all six scripts reproduce byte-identically;
  clean build (15 pp.); metadata, quotations and acknowledgment fine; Problem 1 stated as open. Required: R1 (l. 691) the claim that the |g(0)| lower
  bound fails for s_a > 0.267 contradicts Theorem 5.8 (positive up to 0.3358) — replace 0.267 by 0.3358. Optional O1–O5. Revisions wait for audit 2.
- 2026-12-06 20:58 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS** — no mathematical error; every constant checks; all six scripts
  reproduce; build and metadata clean; its blind derivations of items 2 (cluster constant 0.0904), 4 (0.29√n for all n ≥ 2) and 6 (§8 reduction) done.
  Required: R1 (l. 503–505) reword Theorem 5.8 — read literally it claims |Φ| > 0.127 for s(x) ≤ 0.3358, but only |Φ| > 2.2·10⁻⁴ is proved; R2 (l. 691)
  = audit 1's R1 (0.3358, not 0.267); R3 (l. 53, 131, 135, before 140) drop 'n ≥ 64' from Theorem B(b) (Remark 6.2(1) proves it for every n ≥ 2) and
  note that Theorem 5.8 gives a larger radius; R4 (l. 114, 129) Rahman–Stankiewicz's Theorem 6′ inserted into Hayman's proof gives 0.0359 instead of
  0.025 (state the comparison accordingly).
- 2026-12-06 21:18 PT: revisions applied (`REVISIONS.md`): all required changes (audit 1 R1; audit 2 R1–R4), optional audit 1 O3, O5 and audit 2 O1(a),
  O2(i), O4–O6, O7 (second half) applied, the rest declined with reasons; `main.tex` md5 ecc1437b…, 778 lines; `main.pdf` md5 15d16723…, 15 pp.;
  `code/` unchanged. Awaiting confirmation by both auditors.
- 2026-12-06 21:25 PT: re-reviews requested from both paper auditors (revised main.tex md5 ecc1437b…, main.pdf md5 15d16723…).
- 2026-12-06 21:35 PT: paper audit 1 re-review (round 1, md5 ecc1437b…): **PASS** — the diff against the audited version is exactly the 13 hunks of `REVISIONS.md`; its R1 applied (l. 693, 0.3358, both bounds named; β(0.267) > 0 and 1 − B(0.3358) = 2.207·10⁻⁴ rechecked); audit 2's R1 (B(0.3358) = 0.9997793 < 0.99978, rerun), R3 and R4 (0.02542 → 0.035949, ratio exactly √2; no overstated factor) correct; optional changes correct, no new unproven claim; fresh build byte-identical to the committed PDF; metadata and writing rule fine. Paper audit 2 re-review pending.
- 2026-12-06 21:40 PT: paper audit 2 re-review (round 1, md5 ecc1437b…): **PASS WITH MINOR REVISIONS** — R1–R3, audit 1's R1 and all optional changes correct; no new claims; clean build. One remaining change R4′ (correcting its own R4): Rahman–Stankiewicz's Lemma A′ also improves the coefficient bound Hayman uses on p. 129, so with Theorem 6′ Hayman's argument gives (√5−1)/(4e√5) > 0.0508, not 0.0359. Applied by the coordinator (round 2, `REVISIONS.md`): 0.0359 → 0.0508 at l. 53, 114, 129 with the Lemma A′ wording; main.tex md5 2b9e69e5…, main.pdf md5 6596f0f4…, 15 pp., clean 3-pass build; confirmations of the round-2 version requested from both auditors.
- 2026-12-06 21:43 PT: paper audit 2 re-review (round 2, md5 2b9e69e5…): **PASS** — R4′ is the only change (l. 53, 114, 129) and is worded correctly; no 0.0359 remains; no overstated factor; clean build, PDF current, metadata unchanged. Optional: l. 114 uses b_k and ρ₀ without defining them. Paper audit 1 round-2 confirmation pending.
- 2026-12-06 21:50 PT: paper audit 1 round-2 confirmation **PASS** (R4′ the only change; 0.0508 verified against the page images of [Ha] and [RS]: Lemma A′ (1.5) bounds the b_k of P(D) = ∏(D − ω′_ν), radius (√5−1)/(4e√5Δ) = 0.0508397…, exactly 2× Hayman's 0.0254). Round 3: audit 2's optional note applied (l. 114 restated without the undefined symbols b_k, ρ₀; `REVISIONS.md`), main.tex md5 a7c76bdf…, main.pdf md5 b6c307ec…; round-3 confirmations requested from both auditors.
- 2026-12-06 21:52 PT: paper audit 2 round-3 confirmation (md5 a7c76bdf…): **PASS** — the l. 114 clause is the only change and accurately describes Lemma A′ (with ρ₀ = Δ′ its bound (n/2)^{k/2}Δ′^k is Hayman's Δ′^k n^{k/2} times 2^{−k/2}, k ≥ 2); clean build, PDF current, metadata unchanged. Paper audit 1 round-3 confirmation pending.
- 2026-12-06 21:54 PT: paper audit 1 round-3 confirmation (md5 a7c76bdf…): **PASS** — the l. 114 clause is the only change and accurately describes Lemma A′ (factor 2^{−k/2} in the k-th coefficient, k ≥ 2; verified on both page images); clean build, PDF current, metadata unchanged. Status: **FINAL** (passed two independent paper audits).
- 2026-12-20 20:24 PT: credit correction after the literature re-check (batch F): Theorem D is Tijdeman's Theorem 1, (2.2), with s = t large; Voorhoeve's δ = 1/8 for l = 1, n > 4 (as reported by van der Poorten) cited in the abstract and §1; acknowledgment now "The proofs in this paper were generated using Grok Bot using Grok Build." No statement or proof changed; clean 3-pass build (no warnings, no boxes, no '??'), 15 pp.
