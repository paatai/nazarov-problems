Curated by Paata Ivanisvili

# STATUS: paper/bm-common-approach

Status: draft 1, before the paper audits

- Title: *One construction for the two theorems of Beurling and Malliavin*. 24 pages, 33 references. Written 22 December 2026, 02:50–03:35 PT.
- Problem N150 (P038-Q1), solved. Targets: `bm-common-approach` (main source) and `beurling-malliavin-common-method` (the parallel target: Theorems 1.1, 1.2, 1.3).
- Theorems: 1.1 (Lipschitz weight and prescribed zeros), 1.2 (finite energy and prescribed zeros), 1.3 (criterion for full admissibility by heavy dyadic intervals), 1.4 (multiplier theorem with prescribed zeros), 1.5 (BM2 implies BM1), 1.6 (all admissible majorants), 1.7 (majorants on the integers), Proposition 11.1 (easier half of BM2, in a more general form).

| File | md5 |
|---|---|
| `main.tex` | fc4f957e4cc33a319c7f786bef125906 |
| `main.pdf` (24 pages) | 705a5643453a09790d9289b6eb6676e0 |
| source: `bm-common-approach/constructor_A.md` | dfbf782761fa37ebcff0c9869532c0cf (with the errata; without them d3bf150fa4f1064f016aeb75ddeba596) |
| source: `bm-common-approach/audit_hostile_A.md` | 5349b0e7cc3d3ec7991eb2df4a546aa2 |
| source: `bm-common-approach/blind_reconstruction_A.md` | ac53179703e1b8d4bf0cfbf986d9b41c |
| source: `beurling-malliavin-common-method/constructor_A.md` | 0fe04cfc580af6786b288f5646ccfebc |
| source: `beurling-malliavin-common-method/audit_hostile_A.md` | 032a0a6a2422cc0250c534c4c13472c6 |
| source: `beurling-malliavin-common-method/blind_reconstruction_A.md` | db71d4206eb644e1898d27541929f37f |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No git command that writes was run.

## Statements: source and checks
"Both" = hostile audit and blind reconstruction (level 1). The constructor is the one of `bm-common-approach`; the reconstruction is `blind_reconstruction_A.md` of the same target. The fixes F1–F7 of the audit are in the text.

| Paper | Source | Statement checked by | Printed proof |
|---|---|---|---|
| Theorem 1.1 | Theorem A | both (also as Theorem 2(a) of the parallel target) | constructor §§ 2–7 |
| Theorem 1.2 | Theorem F | both (Theorem 2(b) of the parallel target) | constructor § 12.1–12.2; audited, F7 (factor (1+\|x\|)^{−M}) included |
| Theorem 1.3 | Theorem G | both (Theorem 3 of the parallel target) | (3)⇒(2), (4)⇒(1), (3)⇒(4): constructor § 12.3; **(1)⇒(3): new short proof** (Lemmas 10.1, 10.2) |
| Theorem 1.4 | Theorem H | both | constructor § 8.3; **the inequality (11.1) has a new two-line proof** |
| Theorem 1.5 | Theorem C | both | reconstruction § 7, with the function L of Lemma 3.1 |
| Theorem 1.6 | Theorem D | both | (ii)⇒(i): reconstruction § 8.1; (i)⇒(ii): constructor § 10 with the simpler scale of Lemma 13.1 |
| Theorem 1.7 | Theorem E | both; for σ ≥ 1 (trivial) the reconstruction | reconstruction § 8.2, with Lemma 13.1; this replaces the longer argument with Lagrange interpolation of the constructor § 11 |
| Proposition 11.1 | Theorem B and Step 4 of Theorem D; Proposition 6.1 of the reconstruction | both | constructor (Jensen's formula, integrated) |
| Lemma 3.1 | Lemma 3.1 | hostile audit; the reconstruction found the same function (a supremum of peaks with power tails of exponent 2) with its own estimates | constructor § 3; in Part 3 the constant 10 in place of 18 |
| Lemma 4.1 | Lemma 4.1 | hostile audit | constructor § 4, for Λ in place of a general measure |
| Proposition 6.1 | Proposition 6.1 | hostile audit; the reconstruction has its own test (subharmonic functions and rounding) | constructor § 6 |
| Lemmas 8.1, 8.2 | Lemmas 8.1, 8.2 | hostile audit; Lemma 8.2(i), (ii) also in the reconstruction (Lemma 1.1) | constructor § 8 |

## New in this draft (the paper auditors should check these points first)
1. **Section 10.1, Lemmas 10.1 and 10.2.** The upper bound m_c(−log|f|) ≤ C(mean value + σ|c|) comes from Jensen's formula and an area mean. The constructor used the measure |D|u + πσ and the subharmonicity of the Poisson extension.
2. **(11.1):** the Poisson majorant of log⁺|F| is used twice, first at the height −h/2 and then for the shifted function at the height h/2.
3. **Lemma 13.1** and its use in Sections 13 and 14; (13.2) with the restriction |b_j| ≤ 6ℓ_0(a_j).
4. **Section 12:** the constants (m = 240, ε = min(1/960, σ/20)), and D*(Λ_i) ≤ 5σ/(9m).
5. **Remark 7.3** (a short proof of Theorem 2 of the source). The printed proof has one reader, the writer of the paper; the reconstruction proves the same statement with its own majorant (remark after (2.7) there). It is not recorded as a result.
6. **Remark 10.3** (condition (3) for Lipschitz weights): one reader.

## Points that a referee should check first in the old parts
1. Lemma 3.1: the growth estimate (3.4) with the factor θ_j, Part 2 of (d), the order of the choices B, A′, ϑ. The classical difficulty is a family with many scales that accumulate at one point.
2. Proposition 5.1(B): the constant in front of ρ is π(1+O(ε)). Only this gives the sharp condition σ > D*(Λ).
3. Proposition 6.1, (6.4): the measure μ_0 has no bounded density; its effect on −πhs is paid for by u through (2.8).
4. Lemma 9.2 (duality in L²(I)) and the absorption for the maximal heavy cells in Section 9.3.

## Deviations from the reports
- Not printed: complex Λ (Remark 13.1 of the constructor; checked once), the second proof of Theorems 1.1–1.3 with regularized cells (parallel target), the second proof of the reconstruction by quadratic minimization.
- Theorem 1.5 is stated for multisets, as in the statements file. The constructor's proof needs the assumption only for sets; this is not claimed in the paper.
- Credits: as demanded by F1–F6; in addition Koosis § 5 (1983) and Makarov–Poltoratski § 5 for one-sided majorants of weights of finite energy, as in the companion paper on N151.

## Literature
Bibliographic data checked with Crossref and arXiv on 22 December 2026 (books: publisher data). Opened for this draft: the source (Sections 2.1, 3.1, 3.3, 3.4), Makarov–Poltoratski (introduction), Khabibullin 2011 (pp. 40–41), Koosis 1983 (introduction), Kahane 1961/62, Poltoratski 2026, Limani 2026, Bergman 2025. Quotations were compared with these texts. Redheffer 1977 (remark after Theorem 78) and Koosis 1994 were read for the audit of the target and not opened again.
