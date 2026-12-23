Curated by Paata Ivanisvili

**Version 1.2 (16:20 PT, 22 December 2026).** The sentences that called the question open (abstract, Sections 1.1 and 1.5, items 1–3 of Section 10) now say that N210 was proved later and cite [Iva26b] (`paper/saw-maximal-paths-plane`) and [Iva26c] (`paper/saw-maximal-paths-all-dimensions`); no theorem, proof or number changed; the new sentences were not seen by the two paper audits. 20 pages, clean build; `main.tex` md5 `d9bbb09a786e6e42ca248a6f55961fdf`, `main.pdf` md5 `a7eae524e4cc6f142ae37d80d0ed80fd`.

## Version 1.1 (23:26 PT, 21 December 2026): one credit added; the paper stays FINAL

Jacquet (Electron. J. Probab. 28 (2023), Theorem 1.4; Stochastic Process. Appl. 179 (2025), Theorem 1.5) is cited: the analogue of Question 1.1 for optimal paths of first-passage percolation, and why it does not answer the question. References [Jac23], [Jac25] added. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. No theorem, proof, number or other sentence changed. The new passage was not seen by the two paper audits. Exact text: `REVISIONS.md`, section "Version 1.1".
20 (was 19) pages. `main.tex` md5 `f8a626daa21ea436d89d84e510b60af9`, `main.pdf` md5 `d6df87623ae171631f86bf527fda4d00`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

# Status — paper/saw-maximal-paths

**Status: FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 1dbbd779…,
`main.pdf` md5 2098c6ab…, 19 pp.). Credit and scope as recorded in `targets/saw-maximal-paths/AUDIT.md`: Theorems A and C
(constructor B's Theorem B10, Theorem B1 and Corollary B2) new as far as we can tell but modest; Theorem B (the reduction,
from constructor A) by a standard van den Berg–Kesten device; the transfers of DKNPS routine; Q1 open for every law (N210
PARTIAL). Marked final
2026-12-08 10:26 PT. (History: revision 1 was awaiting confirmation by both paper auditors; both re-reviews returned PASS.)

## Target and source

- Target: saw-maximal-paths (P121-Q1; problem N210). This is the non-directed version of Theorem 1 of Duminil-Copin, Kesten,
  Nazarov, Peres and Sidoravicius, *On the number of maximal paths in directed last-passage percolation*, Ann. Probab. 48 (2020),
  no. 5, 2176–2188, arXiv:1801.05777 ("DKNPS"). Source TeX: `data/src/P121/exponentially-many-paths-finite5.tex`.
- The paper quotes the DKNPS sentence verbatim ("It also seems very likely that the theorem can be generalized to the non-directed
  case. … which would require a certain amount of work."). It sits in Section 1, p. 2 of arXiv:1801.05777v1, after the outline
  of the proof. I checked it against line 290 of the source TeX and against the arXiv v1 PDF.
- All DKNPS numbers are those of arXiv v1, which has one counter for all results: Theorems 1–2, Propositions 3–4, Corollary 5,
  Lemma 6, Definition 7, Lemma 8, Lemmas 9–10, Definition 11, Lemma 12, Remarks 13–14, and Claims 1–2 in the proofs of Lemma 9
  and Theorem 2. Footnote 1 of the paper lists this numbering. The journal numbering was not checked. The paper cites the
  point-to-point remark as "the remark following [DKNPS, Lemma 12]"; it is Remark 14 of v1.
- Written from `targets/saw-maximal-paths/`: `AUDIT.md` (coordinator's verdicts), `NOTE.md`, `constructor_A.md`,
  `constructor_B.md`, `audit_hostile.md`, `audit_hostile_B.md`, and `blind_reconstruction_A.md` to `blind_reconstruction_D.md`.
  The directed companion `paper/lpp-weights/` is cited as [Iva26], with its exact title.

## Scope (up to version 1.1; N210 is solved since 22 December 2026, 16:10 PT: sheet N210, Theorem 1; version 1.2 says so)

- Question Q1 (more than 2^{δn} maximal self-avoiding paths, outside an event of probability e^{−δn}) **remains open for every
  law**. The paper says so in:
  - the abstract (last sentence);
  - §1.1, after Question 1.1 ("We do not know the answer for any law ν");
  - §1.5 (Scope);
  - §10, item 1.
- What is proved:
  - a reduction: when the top weight percolates, Q1 ⟺ (Sat) (Theorem B);
  - a weak form of Q1 in d = 2 for q ≥ 0.99 (Theorem A);
  - (Sat) on the infinite cluster, and (Sat) with a stretched-exponential rate (Theorem C);
  - routine transfers of DKNPS, explicit examples, and obstructions.
- (Sat) is not proved in the paper for q > p_c^site(ℤ^d). It holds for q < p_c^site (Remark 4.4), where Theorem B(b) does not apply. Since 22 December 2026 it is proved for every d ≥ 2 and 0 < q < 1 (sheet N210, Corollary 2).
- S15 (the conditional assembly) is **withdrawn** and is not stated. Its false hypothesis (ML-B) appears only as a cautionary
  example: Example 7.8, last sentence.
- The point-to-point problem is not considered (§1.5, §10 item 4).

## Paper

- `main.tex` / `main.pdf`, revision 1, **19 pp.** The changes from revision 0 are listed in `REVISIONS.md`.
- Title: "Maximal self-avoiding paths in random environments: a reduction and a stretched-exponential count".
- md5 of revision 1:
  - `main.tex`: `1dbbd7794ca89ec00846f2ab12c8ccb0` (951 lines, 101977 bytes)
  - `main.pdf`: `2098c6ab4a5c947960aea04965b8824f` (19 pp., 499831 bytes)
- md5 of revision 0, the version both paper audits read:
  - `main.tex`: `5c31c733159e8ee905f95747d78e1606`
  - `main.pdf`: `618825c75d409b6e9ddd50380af7bc6a`
- Author line and metadata:
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart). As in `paper/quasisymmetry-scale`,
    `\NoCaseChange` is the predefined command, which keeps the name in mixed case. There is no affiliation, address or e-mail.
  - PDF metadata: Author "Curated by Paata Ivanisvili"; Title as above; Creator and Producer empty. The engine banner is
    suppressed (`\pdfsuppressptexinfo=-1`, as in `paper/basin-tails`).
  - hyperref is loaded with `hidelinks,hypertexnames=false`.
- Build (revision 1): four pdflatex passes in a fresh scratch directory. There are no warnings, no undefined references or
  citations, and no over- or underfull boxes. No auxiliary files are in the paper directory. The page breaks are those of
  revision 0.
- The only mention of companies or software agents is the required last line before the bibliography, in an unnumbered
  "Acknowledgments" section, in the required wording. A grep of `main.tex`, the PDF text, `STATUS.md`, `REVISIONS.md` and
  `code/` finds no other company, product or AI-lab name.
- Structure:
  - §1: the question with the verbatim quote; Theorems A, B, C and Corollary 1.3; supporting results; related work and
    novelty; Scope; organisation.
  - §2: preliminaries. Binomial bounds (2.2), Hoeffding (2.3), the multi-valued map principle (Lemma 2.4), *-animals
    (Lemma 2.7), Timár (Lemma 2.8), outer boundaries (Lemma 2.9), finite clusters (Corollary 2.10), van den Berg–Kesten for
    decreasing events (Lemma 2.11).
  - §3: transfers from DKNPS (Propositions 3.1–3.2, Corollary 3.3, Lemma 3.4, Definition 3.5, Remark 3.6, Lemma 3.7,
    Lemma 3.8, Corollary 3.9).
  - §4: proof of Theorem B (Theorem 4.1), Lemma 4.2, Corollary 4.3, Remark 4.4.
  - §5: proof of Theorem C (Lemma 5.1, Remark 5.2, Lemma 5.3, Lemmas 5.4–5.7, Remark 5.8).
  - §6: proof of Theorem A, and Remark 6.1.
  - §7: local surgery (Lemma 7.1, Example 7.3, Lemma 7.4, Example 7.5, Lemma 7.6, Remark 7.7, Example 7.8).
  - §8: obstructions (Lemma 8.1, Remark 8.2, Proposition 8.3, Remark 8.4, and the list of the places where DKNPS use
    directedness).
  - §9: the remaining gap in d = 2 ((Conf), (Fin), (Fat), Proposition 9.1, Remark 9.2, (NM), Table 1).
  - §10: open questions.

## Paper audits

Both audits read revision 0 and returned **PASS WITH FIXES**. Neither found a mathematical error. Both found the scope
statements, credits, quotation, bibliography, author line, acknowledgment and build correct.

| Audit | File | Scratch code | Verdict | Required fixes |
|---|---|---|---|---|
| Paper audit 1 | `AUDIT_paper_1.md` | `code_audit1/` | PASS WITH FIXES | Fix 1 (§1.1, the description of DKNPS Theorem 1); Fix 2 (§9.2, "grows with the box" is false for h = 3) |
| Paper audit 2 | `AUDIT_paper_2.md` | `code_audit2/` | PASS WITH FIXES | F1 (Remark 8.2, threshold rounded the wrong way); F2 (§9.2, the same point as Fix 2) |
| Re-review of revision 1, audit 1 | `AUDIT_paper_1.md`, appendix | — | **PASS**: exactly the six listed lines changed (67, 98, 162, 323, 742, 848); Fixes 1–2 verbatim; the other four changes accurate (root of Remark 8.2 recomputed, 0.94536764883…); rebuild byte-identical with the creation date pinned; md5 values match | none |
| Re-review of revision 1, audit 2 | `AUDIT_paper_2.md`, appendix | — | **PASS**: F1 with its exact text; F2 with audit 1's text, checked against Table 1; O1, O2, O5 as intended; the new DKNPS sentence correct; nothing else changed; clean build with identical PDF text; md5 values match | none |

Revision 1 (`REVISIONS.md`) applies the following changes, each with the auditor's exact text:
- Fix 1;
- Fix 2 = F2, with audit 1's text; the choice is explained in `REVISIONS.md`;
- F1, also corrected in item 3 of "Items flagged" below;
- audit 2's optional O1 (Θ is the support of ν), O2 ("in particular" instead of "equivalently" in Lemma 3.4) and O5
  (Nakajima's hypothesis that the distribution is useful).

Not applied: audit 2's O3 (it adds a mathematical statement) and O4 (it changes a constant; both audits call it immaterial),
and audit 1's two optional suggestions. No statement, proof or constant changed.

For the confirmation of revision 1:
- the six changes, listed with old and new text in `REVISIONS.md`;
- that nothing else changed: a word-level diff of `main.tex` against revision 0 shows only these six changes, and every page
  of `main.pdf` ends with the same line as in revision 0;
- the build: four passes, no warnings or bad boxes, 19 pages.

## Results, sources and verification status

In the table, "hostile A" is `audit_hostile.md`, "hostile B" is `audit_hostile_B.md`, and "blind A–D" are the four blind
reconstructions. All verdicts are those of the coordinator in `AUDIT.md`.

| Paper | Statement | Source item | Verification | Credit in paper |
|---|---|---|---|---|
| **Theorem A** | d = 2, q ≥ 0.99: P(\|Π_max\| ≤ 2^{t_n}) ≤ e^{−3t_n}, t_n = c_Θ√n/ln n | B10 (constructor B), = C3 (blind D) | VERIFIED (hostile B with F1, F2; blind D) | new as far as we can tell, modest |
| **Theorem B(a)**, Theorem 4.1 | P(M_n ≤ n+1−m) ≤ P(T_n ≥ m) ≤ P(D_n ≥ m) ≤ (1−θ_n)^m ≤ (1−θ_d(q))^m, d ≥ 2 | S14′ (hostile A), in the stronger form of blind C | VERIFIED (hostile A; blind C) | van den Berg–Kesten on disjoint closed cutsets, a standard device |
| **Theorem B(b)** | θ_d(q) > 0: Q1 ⟺ (Sat) | S14′(b), using S8 | VERIFIED (hostile A; blind C) | as above |
| Corollary 1.3 | Q1 depends on ν only through q (when θ_d(q) > 0) | immediate from Theorem B(b) | consequence of a verified result | — |
| **Theorem C(a)** | d = 2, q ∈ [0.99,1), n ≥ 10^4: P(\|C(0)\| = ∞, N_n < 2^{n/100}) ≤ e^{−n/400} | intermediate step of blind D's proof of C1 (= B1) | VERIFIED as part of C1 (blind D) | new as far as we can tell, modest |
| **Theorem C(b)** | P(0 ↔ ∂B_{⌊εn⌋}, N_n ≤ 2^{δ₁n}) ≤ e^{−δ₁n}, δ₁ = min(10^{−3}, ε) | B1, in blind D's form (any fixed fraction of n) | VERIFIED (hostile B; blind D) | new, modest |
| **Theorem C(c)** | P(1 ≤ N_n ≤ 2^{n/1000}) ≤ e^{−2√n} | B2 (= C2) | VERIFIED (hostile B; blind D) | new, modest |
| Lemma 2.4 | multi-valued map principle | DKNPS Lemma 6; S5 | VERIFIED (hostile A; blind A A3) | DKNPS |
| Lemmas 2.7–2.9, Cor. 2.10 | *-animal bound; Timár; outer boundary; finite-cluster bound | blind A (A5), blind D (C2), [Tim13] | VERIFIED as parts of A5 and C2 | standard |
| Lemma 2.11 | BK for decreasing events | blind C | VERIFIED (blind C) | [BK85] |
| Props 3.1–3.2, Cor. 3.3 | M_n ≥ μn; many turns | S1–S3 | VERIFIED | routine transfer of DKNPS Props 3–4, Cor. 5 |
| Lemma 3.4 | k bifurcations ⇒ 2^{⌈k/(2d+1)⌉} maximal paths | S4 | VERIFIED | routine transfer (DKNPS Lemma 8) |
| Def. 3.5, Lemma 3.7 | SAW-local maps, counting bound | S6–S7 | VERIFIED (cosmetic F1) | routine transfer (DKNPS Def. 7, Lemma 8) |
| Lemma 3.8, Cor. 3.9 | raising lemma; (Sat) ⇒ the nearly saturated case | S8 | VERIFIED | routine transfer (DKNPS Lemma 10) |
| Lemma 4.2, Cor. 4.3 | 1−θ_2(q) < 1/92; P(M_n ≤ n+1−m) ≤ 92^{−m} | S14(a) (blind A: 92^{−m}) | VERIFIED | — |
| Remark 4.4 | (Sat) for (2d−1)q < 1, and for q < p_c^site | §5.2 of constructor A, with F6 | VERIFIED (hostile A, F6) | elementary / [AV08] |
| Lemma 5.1, Remark 5.2 | switches and bumps; supports must contain the path neighbours | B9 (= C4(a)) with blind D's convention; blind D's counterexample | VERIFIED (hostile B; blind D) | new, modest |
| Lemma 5.3 | U-turn shortcuts | B11 (= C4(b)) | VERIFIED | new, modest |
| Lemmas 5.4–5.7 | Peierls bound along a line; binomial bound; axis walk with detours; loop erasure | blind D §4 (proof of C1) | VERIFIED as part of C1 | — |
| Lemma 7.1, Lemma 7.4 | comparison identity; neutralising surgery (a)–(f) | S9, S10 | VERIFIED (hostile A with F2; blind B B1) | new, modest |
| Lemma 7.6, Remark 7.7 | end reservoir, with total maps Ψ_{u,γ} | S11 | VERIFIED (hostile A with F3; blind B B2 and its total-map extension) | new, modest |
| Example 7.3 | the DKNPS surgery can destroy maximality | E1 | VERIFIED (numbers 19 and 2 reproduced) | new |
| Example 7.5 | Φ^N creates maximal paths that are not switches | E2, reworded as in blind B §B5 / F3 | VERIFIED as reworded | new |
| Example 7.8 | g ≥ ω_y does not imply that π stays maximal | hostile A H1 (blind B §B6.4 has a different counterexample) | VERIFIED (exhaustive check, a = 3, R = 2, 3, 4) | cautionary example for the withdrawn (ML-B) |
| Lemma 8.1, Remark 8.2 | combs: F_n paths all of whose turns are blocked | S12 | VERIFIED (blind B B3) | new, modest |
| Proposition 8.3, Remark 8.4 | tree no-go when (2d−1)q < 1 | S13 | VERIFIED (blind B B4: needs only bq < 1 and finite Θ) | new, modest |
| Proposition 9.1 | (Sat) ⟺ (Conf); (Fin) ⇒ (Conf); (Fat) ⇒ (Conf) | B8, with hostile B F3 | VERIFIED (hostile B) | new, modest |
| (NM), Table 1 | the remaining gap; exact enumerations | ML-NM (open); constructor B §4 | numerics only, evidence; rechecked here | — |

## Fixes and where they are applied

- Hostile A F1 (S5–S7: the finite set of weights). §3.3, first paragraph: Λ ⊃ Λ_n contains all sites that the maps modify.
- Hostile A F2. The sentence after the proof of Lemma 7.4: "granted π ∈ Π_max(ω′) — a global condition, by (b), which can fail
  …". It points to Example 7.8.
- Hostile A F3. Remark 7.7: Lemma 7.6 explains the detour competitor σ, but not the other 15 paths of class (f).
  - F3 says that these 15 paths enter y* from π_{k−1} = (2,0). This is false for one of them, which enters y* from (1,1):
    (0,0),(0,−1),(1,−1),(2,−1),(2,0),(1,0),(1,1),(2,1),(3,1),(3,2),(3,3).
  - The paper says instead that, in each of the 15 paths, the subpath between the visits to π_2 and π_4 contains y* and sites
    of π in its interior. This was checked with `code/surgery/check_B5_classf.py`.
- Hostile A F4, F5 (S15): not applicable, since S15 is withdrawn.
- Hostile A F6. Remark 4.4, case q < p_c^site.
  - The paper cites Antunović–Veselić [AV08] instead of the list in F6. Its Theorem 3 (arXiv:0707.1089v3) gives
    P_p(|C_x| ≥ n) ≤ e^{−α_p n} for p < p_H, and its abstract says that the results apply to site percolation.
  - §1.5 and §10 item 2 say accordingly that (Sat) holds for q < p_c^site.
- Blind B §B5 / F3 (rewording of E2), applied in Example 7.5:
  - σ is not a switch through (π_2, y, π_4) and is not ω-maximal;
  - σ is τ^y for three ω-maximal τ (one is given);
  - 14 of the 16 class-(f) paths are not single switches of any ω-maximal path, with one example and the reason.
- Blind B B2 (Ψ is a partial operation): the maps Ψ_{u,γ} are defined on all of SAW_n (identity elsewhere), and there are
  ≤ 2N(V) of them (the paragraph before Lemma 7.6).
- Blind A A3 (implicit conditions). Lemma 2.4 requires 𝒮(ω) finite and nonempty, 𝓔 ≠ ∅ and ε > 0. Definition 3.5 requires K ≥ 1.
- Hostile B F1 (binomial sum).
  - (2.2) gives Σ_{j≤sN} C(N,j) ≤ e^{NH(s)} for s ≤ 1/2, and Σ_{j≤K} C(N,j) ≤ (N+1)^K, with complete proofs.
  - These bounds are used in Corollary 3.9, Proposition 3.2 and §6.
- Hostile B F2 (normalisation min Θ = 0, max Θ = 1): §1.1, the display before Question 1.1.
- Hostile B F3 (the rate for (Sat) must include δ₁):
  - Proposition 9.1(a): δ₁ = min(δ, 1/400)/2;
  - Proposition 9.1(c): min(δ,η)/2 for (Conf), and δ₁ = min(δ, η, 1/200)/4 for (Sat).
- Blind D, C4(a) (supports contain π_{k±1}): the definition before Lemma 5.1, Remark 5.2 (counterexample N₁₂ = 7 < 8), and
  `code/local_moves/`.
- Blind D, C1 (any fixed fraction of n; δ₁ = 10^{−3} uniformly in q): Theorem C(b), for every ε ∈ (0,1].
- Corrections made while writing:
  - Blind D §4.3 says that the ray sites are visited only during the ray segments. This is not used, and it is false in general:
    a detour may visit open ray sites at skipped positions. The proof of Lemma 5.6 uses only that the positions 0, …, n are
    covered by the ray segments and the skipped intervals.
  - §8.3 item (i) cites DKNPS Corollary 5 (maximal paths have many turns), not Proposition 4.
  - (LD3) in the proof of Proposition 8.3 is stated on [Eω_0, 1] only. On [0, Eω_0) the rate function can be infinite when
    ν({0}) = 0.
  - Theorem 4.1 is stated for d ≥ 2, the setting of the paper. Blind C notes that it holds for every d ≥ 1.

## Items flagged for the paper auditors

These items were flagged for the audits of revision 0, and both audits checked them (audit 2 answers them one by one in its
§3). Item 3 records the threshold of Remark 8.2 as corrected in revision 1.

1. **Theorem C follows blind D's route, not constructor B's.**
   - It walks along the horizontal axis, detours around closed *-clusters (Timár), loop-erases, and uses ≥ n/100 bumps in the
     first half (Lemma 5.1). DKNPS Theorem 1 is not used.
   - Theorem C(a), on the event {|C(0)| = ∞}, is an intermediate statement of blind D's proof of C1. It is not one of the
     constructor's numbered claims. Please check that the event (H), conditions (g1)–(g4) and the constants of §5.4 give it as
     stated, for n ≥ 10^4.
   - (b) and (c) are derived from (a) and Corollary 2.10. The exponent 2 in (c) can be replaced by any constant below 3.05
     (Remark 5.8, blind D).
2. **Assembly of Theorem A (§6)** from Corollary 4.3 (92^{−m}), Lemma 3.8 with u = m and L = 2^{t_n}, and Theorem C(c).
   - Lemma 3.8 is the writer's explicit-constant packaging of the second part of DKNPS Lemma 10. It is used for both
     Corollary 3.9 and Theorem A. Please check that max(1, ((1−q)/q)^{K_u}) = 1 for q ≥ 1/2, and the exponent bookkeeping in §6.
   - Corollary 4.3 is obtained from Theorem 4.1 and Lemma 4.2. Blind A's direct barrier argument is not reproduced.
3. **Writer's additions that the audits did not see in this form:**
   - Corollary 1.3, a reformulation of Theorem B(b);
   - the Borel–Cantelli sentence after Theorem C;
   - the terminology "free/blocked turn";
   - Remark 3.6: (L2) is equivalent to the cardinality bound |Π_max(ω′)| ≤ K^{|S|}|Π_max(ω)|. This is hostile A's
     observation under S5–S7, written out with an explicit construction of the maps;
   - Example 7.3: the same ω′ arises for V the ℓ¹-ball of radius 2 around y, as in DKNPS;
   - the proof of Lemma 2.7 by a breadth-first encoding (a(s) ≤ C(8s, s−1));
   - the proof of Lemma 8.1 by a bijection with V/H words (Fibonacci count);
   - the proof of Proposition 8.3 with a self-contained Galton–Watson lower bound (block length L, survival probability
     ρ_L > 0) instead of the law of large numbers for branching random walks;
   - Remark 9.2 (trees and lines as regions I).

   Remark 8.2 is not a writer's addition: it is constructor A's discussion of S12, with hostile A's sharper threshold
   μ ≤ 0.94536 (the root of ln 2 − H(μ) = ln φ is 0.9453676…; constructor A has μ ≤ 0.93).
4. **Citations to check.**
   - [DKNPS]: arXiv v1 numbering (see above).
   - [Tim13, Lemma 2 and Theorem 4], with numbering from arXiv:0711.1713v2. Hostile B confirmed the statements.
   - [Hoe63, Theorem 2]; [DZ98, Section 2.2] (Cramér, Chernoff, properties of I); [AN72, Chapter I] (Galton–Watson survival
     when m > 1).
   - [AV08], new for F6; see above.
   - [Zha19] is an unpublished arXiv preprint.
   - The related-work descriptions of [Nak19], [Zha19], [Lac14a], [Lac14b], [GGM17], [FJ22] and [GK94] were compared with the
     published abstracts. Bibliographic data were checked against Crossref and arXiv.
5. **Numerics (Table 1, §9.2).**
   - The values come from constructor B (`code/enumeration/nham.c`, `run_all.sh`, `summary_B.txt`). Every entry was rechecked
     by the writer with an independent unpruned depth-first enumeration (`code/enumeration/recheck/`).
   - The rechecks cover:
     - h = 0 for all five rows;
     - all single holes for 5×5 and 6×6 (both sources) and for 7×7 with source (0,0); the 7×7 minimum is 24648, at the
       hole (1,1);
     - all pairs of holes for 5×5 and 6×6 (both sources).
   - The h = 3 entries (all equal to 1) and the forcing examples of the text were checked with `examples.sh`. The 7×7 entries
     for h = 2, 3 are left blank because they were not rechecked (constructor B gives 439 for h = 2).
   - The ladder values for L = 12 (67, 242) were computed by the writer (`ladder.py`). Constructor B lists L = 4, 8, 16, 24, 32.
6. **Example 7.5 and Remark 7.7**, wording about the 15 class-(f) paths through y*. This corrects F3; see "Fixes" above.

## Code (`code/`)

Copied verbatim, with md5 equal to the source file:
- `surgery/` ← `targets/saw-maximal-paths/code_blindB/`: `saw_tools.py`, `check_B5.py` (Examples 7.3, 7.5),
  `check_B5_classf.py` (class (f), Remark 7.7).
- `surgery_h1/` ← `code_hostile/`: `saw_tools.py`, `check_E1_E2_H1.py` (Examples 7.3, 7.5, 7.8).
- `local_moves/` ← `code_blindD/`: `c4_minimal_counterexample.py` (Remark 5.2).
- `enumeration/` ← `code_B/`: `nham.c`, `run_all.sh`, `summarize.py`, `summary_B.txt` (Table 1).

Written by the writer:
- `enumeration/recheck/`: `indep_enum.c`, `loop1.sh`, `loop2.sh`, `par7.sh`, `ladder.py`, `examples.sh` (Table 1 and §9.2).
- All of them `cd` to their own directory; `par7.sh` no longer uses a `/tmp` path.

All the scripts were rerun from the copied locations. Their output agrees with the paper.
