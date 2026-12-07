# Status — paper/exp-sum-zeros

- Target: exp-sum-zeros (P004-Q1; problem N125). Nazarov's Problem 1 from *On the theorems of Turán, Amrein–Berthier and
  Zygmund*, Zap. Nauchn. Sem. POMI 201 (1992), 117–123, p. 120 (motivating sentence at the bottom of p. 119); quoted verbatim
  in Russian, with translation and location, in §1.1, following `catalog/papers/P004.md` and `targets/exp-sum-zeros/NOTE.md`.
  The same question in Nazarov, Algebra i Analiz 5 (1993), §4.1 (lines 4773–4792 of the archived `paper.tex`) is quoted too.
  **Problem 1 remains open**; the paper says so in the abstract, in §1.2 and at the start of §8.
- Paper: `main.tex` / `main.pdf`, **15 pp.**, "Zeros of exponential sums in discs: partial results on a problem of Nazarov",
  author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Author "Curated by Paata Ivanisvili", Creator and
  Producer empty. Three or more pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes;
  auxiliary files removed. The only mention of companies or software agents is the required last line before the
  bibliography. `main.tex` 776 lines (md5 b6dc0a4b…), `main.pdf` md5 f1149cea….
- Written from `targets/exp-sum-zeros/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_A.md`,
  `blind_B.md`). Fixes F1–F9 of `audit_hostile.md` are applied (list below).

## Contents and status of the results
Numbering as in the compiled paper. Theorems A–E in §1.3 summarize the results proved in §§3–7.

| Item | Statement | Status |
|---|---|---|
| §1 | problem, verbatim quotes, known results (Tijdeman, Voorhoeve, Nazarov's Lemma 4.2, Khovanskii–Yakovenko Theorem 2, Langer, Hayman's Theorem 7 with 0.025, Rahman–Stankiewicz), statements, novelty | — |
| Lemma 2.1, Lemma 2.2 | zeros of order ≤ m−1 for m distinct frequencies; every p ∈ 𝓔_n uses n distinct frequencies of the closed unit disc; (P) ⟺ (P′) with the same δ | elementary |
| Prop. 2.3 | n = 2: N_p(D) ≤ ⌈2r/π⌉, attained by sin z; (P) for n = 2 iff δ ≤ π/2 | KNOWN (elementary); verified list |
| Cor. 2.4, Ex. 2.5 | collinear spectra: (P′) with δ = π/2 via Langer's lemma, sharp | KNOWN (Langer; Nazarov Lemma 1.3); verified list |
| end of §2.2 | non-collinear spectra: Khovanskii–Yakovenko Theorem 2 (path length), δ ≍ n^{-1/2} in general | KNOWN, cited (F1) |
| Lemmas 3.1–3.2, Thm. 3.3, Remark 3.5 | Turán's lemma and its interval version; N ≤ g(K)(n−1) + C_K r for all K > 1; K = 6 gives Nazarov's 4(n−1)+7r; two slips in Nazarov's proof of Lemma 4.2; Voorhoeve's 2(n−1)+(4/π)r is better at ε = 1 | KNOWN argument (Nazarov), re-optimised; verified list (F3) |
| Cor. 3.4 = Thm. D | N ≤ (1+ε)(n−1) + C(ε)r; (P) for l ≥ εn with δ(ε) | routine, not found stated; verified list (credit to Nazarov's argument) |
| Lemmas 4.1, 4.2, Thm. 4.3 = Thm. E, Remark 4.4, Lemmas 4.5, 4.6 | Newton–Hermite; HCIZ for complex arguments; zero criterion Φ_Λ(x) = 0; factorisation p = C∏(w−a_j)g(w); Weingarten second moments, Lipschitz constant 2√n s | HCIZ classical; criterion new as a stated tool as far as we can tell; verified list (F5) |
| Lemmas 5.1–5.2, Thm. 5.3, Cor. 5.4 = Thm. A | RMS spread ≤ 0.26 ⟹ no p ∈ 𝓔_n vanishes on the n points; every open disc of radius 0.26 has ≤ n−1 zeros (Hayman: 0.025) | NEW as far as we can tell; verified list; constants in `code/concentration_constants.txt` |
| Cor. 5.5 | further zero after n−1 zeros; 0.26 n/√(n−1) after an (n−1)-fold zero; N = n−1 in D(ā, 0.24√n) if s_a ≤ 0.1 | immediate from Thm. 5.3; **beyond the verified list** |
| Prop. 5.6 | Cor. 5.4 for Hayman's quasi-polynomials (divided-difference approximation + Hurwitz) | audit fix F4; **beyond the verified list** |
| Prop. 5.7, Thm. 5.8 | SU(n) log-Sobolev constant 2/n ⟹ radius 0.3358 in Thm. 5.3, Cor. 5.4 and Cor. 5.5 | NEW as far as we can tell; **beyond the verified list**; `code/sun_constants.txt` |
| Thm. 6.1 = Thm. B(a), (b) | (n−1)-fold zero: (i) Hermite–Genocchi form p(a+u) = C u^{n−1} E e^{iu⟨t,λ⟩}; (ii) (n−1)+eR in D(a,R); (iii) no other zero in D(a, 0.29√n) for n ≥ 64 | (i) KNOWN (F6); (ii), (iii) NEW as far as we can tell; verified list; `code/contour_constants.txt` |
| Remark 6.2 | (1) 0.29√n for all n ≥ 2 (F(3) < 0.343, F decreasing; n = 2 by Prop. 2.3); (2) 0.26 n/√(n−1) and 0.3358 n/√(n−1); (3) (P′) with δ = 1/(2e) for discs containing a | **beyond the verified list** (immediate consequences) |
| Thm. 6.3 = Thm. B(c) | no other zero in D(a, n/40) for n ≥ 117 (saddle point, Bromwich integral, monotone margin m(n), m(116) < 0 < m(117)) | NEW as far as we can tell; verified list (F2); `code/saddle_margin.txt` |
| Remark 6.4 | order n sharp: two-point spectrum {±1}, φ = Bessel function, first zero j_{(n−1)/2,1} = n/2 + O(n^{1/3}), Hurwitz | verified list |
| Thm. 7.1(a), Cor. 7.2 = Thm. C | s_a ≤ 0.1 ⟹ N(D(ā,R)) ≤ (n−1)+eR+0.28 (0.13 if s_a ≤ 0.05); (P′) with δ = 0.1535 for discs with \|z_0−ā\| ≤ r | NEW as far as we can tell; verified list |
| Thm. 7.1(b) | constant 0.0904 in place of 0.28 | **beyond the verified list** |
| remark after Thm. 7.1 | s_a ≤ 0.26 ⟹ +3.06 | **beyond the verified list** (same proof; `code/concentration_constants.txt`) |
| Prop. 8.1, (8.2), Question 8.2 | (P′) ⟺ linear bound for radii 1 ≤ r ≤ εn; uniform excess in unit discs (disc case of the Khovanskii–Yakovenko §3.4 question) is open; positive answer to Question 8.2 ⟹ (8.2); lower bound for max\|g\| would answer Question 8.2 when g ≢ 0 | proofs written for the paper; **beyond the verified list** |
| §8.1 | ρ_2 = π/2, ρ_n ≥ 0.26 (0.3358), ρ_3 ≤ 1.8498, ρ_4 ≤ π/√2; expectation that the two-point spectrum is extremal | observations, not used in proofs (F9); `code/evidence_checks.txt` |
| §9 | list of scripts | — |

## Statements beyond the verified list
Complete proofs are in the paper; these need a blind check by the paper audits:
1. Theorem 5.8 with Proposition 5.7 (radius 0.3358; SU(n) log-Sobolev inequality with constant 2/n, Herbst, Poincaré;
   B(0.3358) < 0.99978).
2. Theorem 7.1(b) (cluster constant 0.0904).
3. Proposition 5.6 (Hayman's quasi-polynomials; audit fix F4).
4. Remark 6.2(1) (0.29√n for all n ≥ 2).
5. Corollary 5.5, Remark 6.2(2)–(3), the remark after Theorem 7.1 (+3.06 for s_a ≤ 0.26).
6. Proposition 8.1, the implications from Question 8.2 to (8.2) and to (P), and the Jensen remark in §8.

Omitted from the paper: radius 0.15n for n ≥ 120 (blind reconstruction B, not hostile-checked) and A6u (ℓ¹ criterion and
ℓ¹ cluster bound, hostile-valid only).

## Audit fixes applied
F1 (Khovanskii–Yakovenko Theorem 2 cited for the path-length bound, §1.2, §2.2); F2 (monotone margin, n ≥ 117, Thm. 6.3);
F3 (Remark 3.5 and the paragraph before it: "at most", corrected logarithm, Voorhoeve better at ε = 1); F4 (Prop. 5.6);
F5 (Lemma 4.2: both sides entire, vanishing on ℝ^{2n}; McSwiggen (1.2)); F6 (after Thm. 6.1: Hermite–Genocchi, B-splines,
Carlson, Mazanti–Boussaada–Niculescu); F7 (no later improvement of Hayman's Theorem 7 found, §1.2); F8 (known disc bounds
and Rahman–Stankiewicz in §1.2); F9 (§8.1: j_{(n−1)/2,1} for the two-point spectrum, π(n−1) for equispaced real nodes).

## References
Twenty items. Checked against the sources (kept in `/tmp`, not in the repository): [Ha] Hayman 1973, Theorem 7 (max{0.025,
0.15n^{-1/2}}), Theorem A (Tijdeman) and p. 118; [KY] Theorem 2, (1.10a)–(1.10c), §3.3 with Voorhoeve's bound (3.4), §3.4
(Chebyshev excess question); [RS] title, volume, pages, and that Theorem 7 of [Ha] is not improved; [McS] (1.2), (1.3);
[MM] Lemma 16, Theorem 15 and its proof (constants 6/N on U(N), 2/N on SU(N), Hilbert–Schmidt metric), Corollary 17
(exp(−Nt²/(12L²))), appendix conventions; [Na1] Russian text against `catalog/papers/P004.md`, DOI from `NOTE.md`; [Na2]
archived `paper.tex`: Lemma 1.3, (1.2), §4.1, Lemma 4.2 and its proof (lines 4642–4677), lines 4773–4792; [DLMF] 10.9.4,
10.21.40; [Fr] arXiv metadata (cited neutrally as an unrefereed preprint). Cited only through secondary sources: [Ti] (via
[Ha]), [Vo] (via [KY]), [Le] Theorem 5.3 (via [MM]). Bibliographic data of [Ca], [dB], [HC], [IZ], [La], [MBN], [Ro], [Tu]
not re-checked against the originals.

## Code
`code/`: `concentration_constants.py`, `contour_constants.py`, `saddle_margin.py`, `sun_constants.py`,
`turan_constants.py` (interval arithmetic, mpmath.iv) and `evidence_checks.py` (floating point, fixed seed; evidence only),
each with its `.txt` output. All rerun on the final numbering (exit code 0); every constant quoted in the paper matches
the outputs. Total size 60 KB.

## Status
**DRAFT COMPLETE — awaiting two independent paper audits.**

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

