Curated by Paata Ivanisvili

**30 December 2026, 05:42 PT: later preprints.** Abstract, and Section "What remains open": dated note that Problems 5 and 8 (S. Shao, arXiv:2612.41854 and arXiv:2612.41857) are answered positively in every dimension n ≥ 3 by unrefereed preprints (sheets N112, N113). Two references added; no theorem and no proof changed. `main.tex` md5 e6df31cbf9b1a0b5a0a00a56036f6130 (before: 9a0567e763afb92962422d1062ee3fde), `main.pdf` 17 pages.

**29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public.** The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2], [Vaz3], [Vaz4], [Vaz5] of the bibliography. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `9a0567e763afb92962422d1062ee3fde`, `main.pdf` md5 `73c4d9a52a14adcf50654d041fb889e0`, 17 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `8d228c599771b9c4751ce9b7ee246bb8`, `main.pdf` md5 `76173801d746869eda54d9eb59d3bc98`. Other md5 sums in this file are older.

**22 December 2026, 17:16 PT: dimension 13.** Preamble (macros `\settledfive`, `\openfive`; they are used in the abstract and in Sections 1.3 and 1.5); Section 1.3. Problem 5 is settled for 5 ≤ n ≤ 13 and for n ≥ n₀, open for n = 3, 4 and 14 ≤ n < n₀; for n = 13 the paper refers to the sheet N112 (`targets/busemann-petty-5-linear/AUDIT.md`, part A6). No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 8d228c599771b9c4751ce9b7ee246bb8, `main.pdf` md5 76173801d746869eda54d9eb59d3bc98, 17 pages (other md5 sums in this file are older).

**22 December 2026, 16:50 PT: credits to earlier texts, and the present dimensions.** Abstract; Section 1.3 (new paragraph "Earlier texts on high dimensions"); Section 1.5. The statements of Theorems 1 and 2, and Theorem 3 with the larger error term C n^(−1/16) log n, had been given before in unrefereed texts of A. Vázquez (14 December 2026; not checked by this project); "new as far as we can tell" stays only for Theorem 4 and for the error term in Theorem 3. Problem 5 is settled for 5 ≤ n ≤ 12 and open for n = 3, 4 and 13 ≤ n < n₀; Problem 8 is open for 7 ≤ n < n₀. These ranges are macros in the preamble (`\settledfive`, `\openfive`, `\openeight`). New references [Iv4], [Iv5], [Vaz1]–[Vaz5]; [N113] changed. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 e299d75d11bd41e2b6ab8d1e82901c04, `main.pdf` md5 c0bde514360c99f768ebfb368742e3b4, 17 pages (other md5 sums in this file belong to earlier versions).

**22 December 2026, 15:15 PT: outdated status sentences corrected.** Abstract, Sections 1.3 and 1.5 (Problem 8 is settled for n = 5 and open for 6 ≤ n < n₀; explicit neighbourhoods); references [N112], [N113]; this settles the two points of the last section of this file, and "5 ≤ n < n₀" above is now 6 ≤ n < n₀. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 7ce94df7435befac2685d279038b08d7, `main.pdf` md5 c7009123e0984ceccf7bddb8a863e990, 17 pages (other md5 sums in this file are older).

# STATUS: `paper/busemann-petty-high-dimensions`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** The fifth and eighth Busemann–Petty problems in high dimensions
- **Pages:** 17 (38 references)
- **Problems:** N112 (Problem 5), N113 (Problem 8). Both stay partial. The paper says so in the abstract, after Theorem 2 and in Section 1.5: Problem 5 is open for n = 3, 4 and 14 ≤ n < n₀, Problem 8 for 7 ≤ n < n₀; n₀ is an absolute constant that is not computed.
- **Targets:** `targets/volume-product-global/` (parts A, A2, A3), `targets/busemann-petty-5-linear/` (only its two general statements)
- **Final version:** 22 December 2026, 13:57 PT

**md5**
- `main.tex`: 3a673f2655472b2d9c0495fcf9bed276
- `main.pdf`: e619ad1c6123907b081df8c5a6e85574
- `audit1.md`: 173f5108bfb5c537487fb2fb9183391a (`code_audit1/fixes.diff` 929475ca3a48dd925705e39fd0ede523)
- `audit2.md`: 9a7cb5368988d8b7173a25be4a0105c2 (`code_audit2/fixes.diff` 71bf3496ff55ef8f8cd480bb44cc7414)

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch folder; no errors, no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Paper audits (draft 2, `main.tex` md5 3a29b9c0edab567d86f652893188bf0f)

- **Audit 1:** ACCEPT WITH FIXES, FATAL 0, MAJOR 0, MINOR 10. **Audit 2:** ACCEPT WITH FIXES, FATAL 0, MAJOR 0, MINOR 10. Both auditors derived every proof again, in particular the new one in Section 7. No proof was changed.
- *The auditors.* Audit 1: its author had read `constructor_A.md` and a sketch of the direct proof of Problem 8 (not in this paper). Audit 2: its author wrote blind reconstruction B of the target (source of Proposition 3.1 and of parts of Section 4.2) and is also the merger. Audit 2 was complete before audit 1 was opened; after that only one equation number in its table was corrected.

**Applied fixes** (A1 = audit 1, A2 = audit 2)
- Abstract: "the volume product of *the intersection body of a convex body* is always almost maximal"; the old wording was false for intersection bodies of star bodies (A2.1).
- Section 1.2: when (1.3) gives new information (A1.7); "of smaller order than n⁻²", also in Remark 7.3(c) (A1.8).
- Section 1.3: the result of [OMN26] on solutions with finitely many harmonics (A1.5, read at the source by the merger); "as far as we can tell" (A1.6, A2.2).
- Section 1.4: the position (A2.3); moments (A2.4); the contribution of the high degrees (A1.1, A2.5); Problem 5 (A1.2, A2.6).
- Section 1.5: for which bodies (1.1) is open (A1.3, A2.7).
- Remark 5.3(b): what the three preprints state, and how (K) follows (A1.9).
- Section 7: (7.2) for the unbounded P, absolute constants for L (A1.10); θ ≤ 1 (A2.8). Section 8: Lemma 2.3 holds in every dimension (A2.9).
- [Reu26]: volume and pages (A1.4, A2.10).

**Deviations from the audits:** none in content. Where both audits propose a text for the same point (Sections 1.4, 1.5, 7.3) one wording was taken or both were joined. In A1.5 "has only finitely many nonzero spherical harmonics" became "is a finite sum of spherical harmonics".

## State of the results

| Paper | Source | Checks |
|---|---|---|
| Theorem 1 (Problem 5, n ≥ n₀) | `constructor_A.md`, Theorem 1 | hostile audit; two blind reconstructions; recorded; both paper audits |
| Theorem 2 (Problem 8, n ≥ n₀) | `constructor_A2.md`, Theorem 3; `constructor_A3.md`, Corollary 5(b) | two hostile audits; two blind reconstructions; recorded; both paper audits |
| Theorem 3 (volume product, error C(log n)²/n) | `constructor_A.md`, Theorem 2 with erratum E1 | hostile audit; two blind reconstructions; recorded; both paper audits |
| Theorem 4, (1.3), with (log n)³ | `constructor_A3.md`, Theorem 4, Corollary 5(c), with (log n)⁵ | with (log n)⁵: hostile audit and blind reconstruction; recorded. **With (log n)³:** new proof in Section 7, derived again line by line in both paper audits |
| Lemma 5.1, second form; Proposition 8.1 | `busemann-petty-5-linear`, Propositions 2, 3; its audit, Section 3 | hostile audit; blind reconstruction; both paper audits |
| Remark 5.3(a) (cube), Remark 5.3(b) (exponent < 1/3) | new | both paper audits; the number 0.54/n is marked as formal |
| Remark 7.3(c), quotient 6/((n+3)(n+4)) | `constructor_A3.md`; audit; blind reconstruction | five computations by hand; numerically for n = 3, 4, 5, 7, 8, 50 |

*Not in the paper:* the two stronger forms of Theorem 4 (factor n^(−1−1/40); the bound for small deficits), because they have only one proof.

Sources (md5): `constructor_A.md` 7858a6983bf5d9406e7dffcaf743bb38, `constructor_A2.md` 0d6522a2cadeb543b926f97616f755de, `constructor_A3.md` d43bed5c9c4e654998c568fd11716596 (all with errata), `audit_hostile_A.md` b42e7892926c9eda476d052c316cb83b, `audit_hostile_A2.md` 39bfddce7357e253d39a8d985d4a91de, `audit_hostile_A3.md` 0257050975bae24693dad5873fbf3123, `blind_reconstruction_A.md` b34a51cd4f55963acc4465f1a1916104, `_B` 8804663e8d2ee49975f17f4512c9d51c, `_A2` d36a431d7204eda3870587472bd04fe4, `_A3` 33714d794a9a21198c4b7d28987535ae.

## How the proofs differ from the sources

1. *Position (Proposition 3.1):* proof of blind reconstruction B.
2. *High degrees (Lemmas 4.1–4.3):* one kernel for both sums in (4.1); Lemma 4.3 for all f with 0 ≤ f ≤ r·1_ω and all bodies with the property (ii).
3. *Degree 4 (Lemma 4.4):* the Poincaré inequality for |x|⁻³q(x,x,e_k,e_l) and |x|⁻³q(x,x,x,e_i); no auxiliary fields.
4. *Energy inequality (Proposition 5.2):* b ≤ C𝒩(r) without additive error. The part of ΔG of the degrees ≥ 8 stays in 𝒩; for the degrees 4 and 6 Hölder's inequality with the exponent 8 and b > 𝓔 are used.
5. *The body M (Proposition 6.2):* the splitting at ξ = 1 of blind reconstruction A. Problem 5 follows in one step.
6. *Theorem 4 (Section 7):* the coupling is Lemma A of blind reconstruction A3 (truncated second moment), with s = 1. From there on the proof is new. Both sources treat several ranges of the deficit and very small deficits separately. Here the kernel of Lemma 4.1 is used for the difference f of the two radial functions: the double integral is the mean of a second difference for two independent copies of the coupling, so it is ≤ C·τ² for all deficits at once (Proposition 7.2, Step 1). For degree 4 a crude estimate is enough (Step 2).

`code/`, `code_audit1/`, `code_audit2/`: numerical tests, evidence only, not mentioned in the paper.

## Literature

- *Opened at the source* (author or auditors): Busemann–Petty 1956, pp. 91, 92 (both quotations are exact); Klartag 2023 (Theorem 1.2, (1.1), (1.3), (1.4)); Carbery–Wright (Theorem 8); Lovász–Vempala (Theorem 5.14); Alfonseca–Kim (arXiv version: Theorem 2, Remark 3); Alfonseca–Nazarov–Ryabogin–Yaskin 2021 (Sections 1, 2); Milman–Shabelman–Yehudayoff (Section 9.2, the quotation); Balestro–Martini–Shonoda (Theorem 6.2); Ivaki (Section 1); Fish–Nazarov–Ryabogin–Zvavitch (Section 1); Eldan–Klartag (in part); the notes [OMN26] (in part).
- *Abstract only:* Lin–Tang, Lin–Xiong, Saroglou–Zvavitch, Klartag 2007, Song–Zhang, Bizeul–Klartag–Lehec, Balasubramanian–Kasiviswanathan.
- *Not opened:* Lutwak 1986, 1988, 1993, Hensley, Fradelizi, Borell, Busemann 1949, Schneider, Caffarelli, Figalli–Maggi–Pratelli, Liu–Xiong–Yang, Day, Petty; cited as in the companion papers or in the reports of the target. The bibliographic data were compared with Crossref, DataCite and zbMATH, for Lutwak 1993 with the bibliography of Milman–Shabelman–Yehudayoff.
- Searches on 22 December 2026 found no earlier result on either problem for general bodies in high dimensions, and nothing like Theorems 3 and 4.

## If other results change

- *Problem 8 for n = 5:* a proof is being checked (`targets/busemann-petty-8-small-n/constructor_A2.md`). If it is recorded, change here "5 ≤ n < n₀" (abstract, Section 1.5), "For n = 3 and n = 4" (Section 1.3) and, if it changes, the title of [Iv3].
- `paper/busemann-petty-5` (l. 52, 1350, 1352) and `paper/busemann-petty-revolution` (Section "What stays open") say that Problem 5, or both problems, are open without symmetry in all dimensions; now this is true only for n < n₀. Not changed here.
