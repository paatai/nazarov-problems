# Status — paper/green-potential

- Target: green-potential (P011-Q3; problem N006). The question is whether the Green-potential conditions (8.1)–(8.6) in
  Theorems 8.2 and 8.3 of Nazarov, Treil and Volberg, *Bellman functions and two weight inequalities for Haar multipliers*
  (arXiv:math/9711209; J. Amer. Math. Soc. 12 (1999)), are necessary for the boundedness of the Hilbert transform
  H: L²(w⁻¹) → L²(v). The authors' sentence is quoted verbatim from `data/src/P011/main.tex`, lines 2024–2026 (§8, p. 29 of the
  arXiv PDF). The paper restates Theorems 8.2 and 8.3 from lines 2082–2114, and paraphrases the Remark in lines 2093–2101 and
  line 2118 (Theorem 8.3 imitates Theorem 0.3, whose statement is at lines 357–372, and its proof is left to the reader).
- Answer, with the scope of `targets/green-potential/AUDIT.md` (verdict, 22:36 PT):
  - (8.1) is necessary.
  - (8.2), (8.3), (8.5) and (8.6) are not necessary, even for weights positive a.e.
  - (8.4) is not necessary in NTV's measure formulation, where the weights may vanish on sets.
  - **Open:** whether (8.4) is necessary for weights positive a.e. or for doubling weights (Problem 8.3), and whether (8.2), (8.3),
    (8.5), (8.6) are necessary when w^{±1}, v^{±1} ∈ L¹ (Problem 8.4).
  - The abstract, §1.3 and §8 all say this.
- Paper: `main.tex` / `main.pdf`, **18 pp.**, titled "On the necessity of the Green-potential conditions of Nazarov, Treil and
  Volberg for the two-weight Hilbert transform".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with
    Creator and Producer empty.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography.
- Written from `targets/green-potential/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`).
  - The explicit pair of Theorem C is the blind reconstruction's pair G3: v = sin²(θ/2) and w = ∫P_ρ dν + |1+t|²/4. It is not
    the constructor's smeared-atom pair, so the hostile-audit fixes to the constructor's Theorem 3+ do not apply.
  - The Cantor part follows constructor §6.6 and the blind reconstruction's G4.
  - Literature tags are as required: Theorem A is KNOWN; Theorem B(i) is KNOWN in substance; the Cantor pair is KNOWN (LSUT).
    Its failure of (8.4), and Theorems C, D and E, are "new as far as we can tell".
- Not claimed: sketch S3 of `audit_hostile.md` (unaudited). The paper's §8 mentions a related splitting idea ("add a small
  positive U to both weights") and says explicitly "We have not carried this out".

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the verdict in `AUDIT.md`. "BEYOND" means beyond the verified list:
these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1–1.2 | Verbatim quote; Theorems 8.2, 8.3; two misprints corrected (the square in the Poisson kernel; ΔG(μ) = −2πμ); reading of Thm 8.3; classes (R1)–(R5) of weights | from the source |
| Thm A = Prop. 3.1 | w(z)v(z) ≤ ‖H‖² for all z ∈ 𝔻 and all weights; proof via the rank-one commutator (3.1), with test function f = k̄w | KNOWN (Treil's argument in Sarason's 1994 note [Sa]; [NTV05, §3]); verified (A1 / G1) |
| Remark 3.2 | The rank-one part of H matters: for the conjugate function alone there is no bound sup wv ≤ C‖f ↦ f̃‖² (example: two small opposite arcs) | BEYOND |
| Thm B(ii) = Prop. 4.1 | Bounded weights: ‖H‖ ≤ (‖w‖∞‖v‖∞)^{1/2}; (8.2), (8.3) with C = (π/4)‖w‖∞‖v‖∞; ‖H₀‖ ≤ π(‖w‖∞‖v‖∞)^{1/2} | verified (Lemma 7 / G5, constant π); (i), (ii) elementary |
| Prop. 4.2 | Supports in closed arcs at distance d > 0: ‖H‖ ≤ (1+2/d)‖w‖₁^{1/2}‖v‖₁^{1/2} and ‖H₀‖ ≤ (8π/d²)‖w‖₁^{1/2}‖v‖₁^{1/2} | verified qualitatively (constructor Lemma 4); explicit constants BEYOND |
| Thm B(i) = Prop. 4.3 | 1 ≤ wv ≤ Q on 𝔻 ⟹ (8.1)–(8.6), with constants (3π/8)Q³ for (8.2) and (8.3), (3π/2)Q³ for ‖H₀‖, K ≤ (π/4)Q log Q, and (π²/64)Q²(3Q+2) log Q for (8.5) and (8.6); one-weight pairs (via Hunt–Muckenhoupt–Wheeden) satisfy 1 ≤ wv ≤ ‖H‖² | KNOWN in substance (Petermichl–Wittwer 2002); verified for one-weight A₂ pairs (Prop. 2 / G2). BEYOND: the general hypothesis 1 ≤ wv ≤ Q, the log(wv) argument for K, and the constants |
| Prop. 4.4 | (8.2), (8.3) with constant C and inf_𝔻 wv = c > 0 ⟹ ‖H₀‖ ≤ (1+C)²c^{−1/2} | BEYOND |
| Lemma 5.1 | Certificate: if Λ = ess sup \|1−t\|²w < ∞, then H: L²(w⁻¹) → L²(sin²(θ/2)) has norm ≤ ½(Λ^{1/2} + 2‖w‖₁^{1/2}) | verified (G3) |
| Lemmas 5.2–5.3, Thm C = Thm 5.4 | The pair ν([1−r,1)) = (log(e/r))^{−1/2}, w = ∫P_ρ dν + \|1+t\|²/4, v = sin²(θ/2). Then ‖H‖ < 5/2 and w ≥ c₁ > 0, and: (i) G(\|v′\|²w)(x)/v(x) → ∞ as x → 1; (ii) G(\|w′\|²v) ≡ ∞; (iii) M ≡ ∞; (iv) N(x)/v(x) → ∞ | NEW as far as we can tell; verified (G3; constructor Thm 3/3+ for the conclusion). BEYOND: Λ ≤ 5 (the blind had Λ ≤ 20) and the explicit sector estimates (c_K = π/9216) |
| Remark 5.5 | Classes: the Theorem C pair is in (R1), (R2), (R3) and (R5), but not (R4); by Lemma 2.5, H is bounded on trigonometric polynomials | (R1), (R2) verified. BEYOND: the (R3) and (R5) memberships (w ≥ c₁, log w and log v ∈ L¹); the auditor's S1, S2 are of this type and auditor-verified only |
| Cor. 5.6 | Truncations w_n: bounded weights, ‖H‖ < 5/2, best constants in (8.2), (8.3) → ∞ | BEYOND (part of Thm E) |
| Lemma 6.1 | The Hilbert transform of the Cantor measure has exactly one zero in each gap G, at distance ≥ 3⁻⁶\|G\| from its ends | BEYOND |
| Lemma 6.2 | Growth estimates (G1)–(G4) with explicit constants | constructor §6.6 in substance (hostile-checked); explicit constants BEYOND |
| Thm 6.3 | Two-weight theorem, cited: [LSSU, Theorem 1.3 of arXiv:1201.4319] together with [L] | cited, statement checked in the TeX |
| Prop. 6.4, Cor. 6.5 | LSUT pair (σ = Σ(2/9)^k δ at the zeros, ω = Cantor measure): Poisson A₂ ≤ 32C′/(2−α); both testing conditions for all intervals and all truncations, T² ≤ max(81(1+c₀⁻¹)², 4C_Σ); hence the LSUT inequality with an absolute constant 𝔑 | verified item (4): A₂ and testing on all intervals, as in constructor §6.6, hostile-checked. BEYOND: the written proof (pointwise bound (6.2), boundary/bulk split) and the A₂ constant 32C′/(2−α) |
| Lemma 7.1 | Stage-N smoothing: W_N (smeared atoms of width 2ε_N, ε_N = d_N²/16) and V_N = ω * box/(2ε_N), with ‖Hl(φW_N)‖_{L²(V_N)} ≤ (𝔑+1)‖φ‖_{L²(W_N)} | BEYOND (this route; verified in substance by constructor Thm 6 / G4) |
| Lemma 7.2, Prop. 7.3 | Gluing (‖·‖² ≤ 2(B² + Σ)); copies T_n(x) = 2⁻ⁿ + 8⁻ⁿx; glued pair has ‖H‖ ≤ (2/π)(2(𝔑+1)²+3)^{1/2} | verified in substance (Thm 6, Steps A–D / G4); constants BEYOND |
| Lemma 7.4, Prop. 7.5 | Cone estimates with ρ = c₀/8; ‖H₀‖ ≥ c⋆√N with c⋆ = πc₄ρ/(27√2), for the glued pair and for a single copy | verified in substance (G4: ‖H₀‖² ≳ N); this proof and its constants BEYOND |
| Thm D (§7.4) | Glued pair: weights supported in a closed arc and vanishing on sets of positive measure, H bounded, ‖H₀‖ = ∞; class (R1) only | NEW as far as we can tell (pair KNOWN: LSUT); verified item (4) |
| Thm E (§7.4) | Bounded weights with ‖H‖ ≤ B (B absolute) and arbitrarily large constants in (8.2), (8.3) or ‖H₀‖ | BEYOND (Cor. 5.6; single copy for ‖H₀‖) |
| Lemma 8.1, Cor. 8.2, remark after it | Obstruction O1 in quantitative form: if w ≥ A on an arc of half-width δ ≤ ¼, then ∫_{2δ≤\|θ−θ₀\|≤1} v⁻¹ ≥ (4a/(9π²B²)) log²(1/(2δ)) with a = Aδ/π; for the Theorem C weight, every admissible v has ∫v⁻¹ = ∞ | BEYOND (O1 of `audit_hostile.md`, made quantitative) |
| Problems 8.3, 8.4 and discussion | (8.4) for (R2)–(R5) or doubling weights; (8.2), (8.3), (8.5), (8.6) in (R4). Reductions: an unbounded weight is needed (Thm B(ii)); (8.2), (8.3) must fail or inf wv = 0 (Prop. 4.4); supports not in disjoint arcs (Prop. 4.2); the four-pair splitting remark | open; the splitting remark is BEYOND, not carried out, and S3 is not claimed |
| Lemmas 2.1–2.3, Def. 2.4, Lemmas 2.5–2.6 | Tools: Riesz inequality G(−Δs) ≤ 2πs; Laplacian formulas; embedding lemma (constant 2πΛ²/c; the mechanism of NTV's proof of Thm 8.2); boundedness on all of L²(w⁻¹); density; transfer to the line (constant (2/π)(B² + ‖W‖₁‖V‖₁)^{1/2}, the factor 2/9, and the norm bound with factor 1/π) | standard (blind's T1–T3); constants of Lemma 2.6 BEYOND |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Remark 3.2: for the conjugate function alone, no bound sup wv ≤ C‖f ↦ f̃‖² holds.
2. Prop. 4.2, explicit constants (1+2/d) and 8π/d².
3. Prop. 4.3 under the general hypothesis 1 ≤ wv ≤ Q, with the log(wv) argument for K and the stated constants.
4. Prop. 4.4: ‖H₀‖ ≤ (1+C)²c^{−1/2}, including the regularity claim for G(F).
5. Lemmas 5.2–5.3: Λ ≤ 5 (hence ‖H‖ < 5/2) and the sector estimates with c_K = π/9216.
6. Remark 5.5 and §1.3: the (R3) and (R5) memberships of the Theorem C pair, i.e. w ≥ c₁ > 0 and log w, log v ∈ L¹.
7. Cor. 5.6: Theorem E for (8.2) and (8.3).
8. The (8.4) route, a hybrid of constructor §6.6 and the blind's G4:
   - the zero lemma (Lemma 6.1) with c₀ = 3⁻⁶;
   - (G1)–(G4) with explicit constants;
   - the written A₂ and testing proof in Prop. 6.4, including the A₂ constant 32C′/(2−α);
   - stage-N smoothing with V_N = ω * box (Lemma 7.1);
   - the gluing constants (Lemma 7.2, Prop. 7.3);
   - the cone estimates with ρ = c₀/8 and the constant c⋆ (Lemma 7.4, Prop. 7.5).
9. Theorem E for ‖H₀‖ via a single copy, with B = max(5/2, (2/π)((𝔑+1)²+1)^{1/2}).
10. Lemma 8.1, Cor. 8.2, and the remark that in (R4) the weight w cannot have such concentrations.
11. Lemma 2.6: the transfer constants.
12. §8: the four-pair splitting remark. It is stated as an idea only, not carried out; S3 is not claimed.

## References
Fourteen items.
- Checked against sources kept in /tmp (arXiv TeX, not in the repository):
  - [NTV97] (`data/src/P011/main.tex`): the quote, Theorems 8.2, 8.3 and 0.3, the Remark, and the continuous test functions in
    the proof (line 2120).
  - [LSSU]: Theorem 1.3 of arXiv:1201.4319 = `t:main` (theorem counter shared with equations: (1.1), (1.2), then Theorem 1.3).
    Truncations are suppressed in the testing conditions; the paper says so.
  - [LSUT]: Theorem 10.1 of arXiv:1001.4043 = `t.example`, §10 "A Counterexample to the Pivotal Conditions" (dual pivotal
    condition fails; boundedness deduced from their main theorem).
  - [NTV05]: §3 "Necessity in the Main Theorem" of arXiv:1003.1596. The arXiv comment says the article was written in 2005
    and posted in 2010; the bibliography says "preprint, 2005; arXiv:1003.1596, 2010".
- Bibliographic data checked on Crossref and zbMATH:
  - [HMW] Trans. AMS 176 (1973) 227–251.
  - [Hy] Proc. LMS (3) 117 (2018), no. 3, 483–526.
  - [L] Duke 163 (2014), no. 15, 2821–2840.
  - [LSSU] Duke 163 (2014), no. 15, 2795–2820.
  - [LSUT] JFA 263 (2012), no. 2, 305–363.
  - [PW] Michigan Math. J. 50 (2002), no. 1, 71–87. zbMATH gives 71–87; Crossref lists 71–88.
  - [TVZ] Rev. Mat. Iberoam. 13 (1997), no. 2, 319–360.
  - [Zh] JFA 138 (1996), no. 2, 477–501.
  - [NTV99] JAMS 12 (1999), no. 4, 909–928.
  - [Sa]: LNM 1573 (1994), problem-book chapter on pp. 293–358 (Crossref), Sarason's note on pp. 318–319.
  - [Ga]: GTM 236, revised first edition. Springer dates it 2007; zbMATH lists 2006.
- [N] (Nazarov's 1996 preprint) is cited as in `paper/five-conditions`. Not inspected.

## Reproducibility (`code/`)
`code/check_constants.py` runs single-threaded in about 1 s; its output is `code/check_constants.txt`, and all checks pass. It
checks:
- every elementary numerical inequality and constant identity used in §§4–8;
- the identities (3.1) and of Lemma 5.1, on random trigonometric polynomials (errors ≤ 1.3·10⁻¹⁴);
- the zero lemma, numerically for the 15 gaps of generations 0–3. Measured minimum of dist(z, ℝ∖G)/|G| = 0.31, against the
  guaranteed c₀ = 3⁻⁶.

## Status
**FINAL — version 2** (27 pp.; `main.tex` md5 526c6425…, `main.pdf` md5 518846a0…). Version 1 (19 pp.; now in `v1/`) passed two
independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `REVISIONS.md`). Version 2 adds Theorem F (the (R4) counterexample, verified
by a hostile audit and a blind reconstruction, `targets/green-potential/constructor_B.md`) with its proof in a new §8, replaces Problems 8.3, 8.4
by Problem 9.3 (doubling weights), and adds a proof that the first weight of Theorem C is not doubling; its changes passed two independent paper
audits (`v2/AUDIT_v2_paper_1.md`, `v2/AUDIT_v2_paper_2.md`; both round-1 confirmations PASS); details in `v2/STATUS_v2.md`.

## Audits
- 2026-12-06 23:55 PT: paper audit 1 (bc-897d2c78…) and paper audit 2 (bc-db48d1c8…) launched (time box ~3 h, incremental saving). Blind checks of the statements
  beyond the verified list, derived before reading the paper's proofs: audit 1 items 1, 2, 3, 4, 6, 10, 11 (and that item 12 is only an idea); audit 2
  items 5, 7, 8 (the whole (8.4) route), 9.
- 2026-12-07 00:24 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS**, no mathematical error. Blind checks, derived before reading
  the proofs: items 1 (Remark 3.2), 2 (Prop. 4.2; 1 + 2/d can be sharpened to 2/d), 3 (Prop. 4.3), 4 (Prop. 4.4), 6 (Remark 5.5 memberships),
  10 (Lemma 8.1, Cor. 8.2), 11 (Lemma 2.6) all VALID; item 12 is an idea only, no claim. Other proofs, `check_constants.py` (47 checks), citations,
  quotation, misprints, labelling, build, metadata and acknowledgment fine. Required: R1 (l. 111) "(R3) and (R5) are contained in (R2)" is false for
  (R3) — reword (no result changes); R2 (ll. 103, 231) NTV97's introduction states the M_v^{1/2}·M_w^{1/2} formulation for the Haar multipliers T_σ,
  not for H — reword the attribution (text in the report). Paper audit 2 pending.
- 2026-12-07 00:26 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS**. Blind checks, derived before reading the proofs: items 5
  (Lemmas 5.2–5.3; c_K = π/9216 exactly), 7 (Cor. 5.6), 8 (the whole (8.4) route through Theorem D; c₀ = 3⁻⁶, C₃, c⋆ exactly) and 9 (Theorem E for
  ‖H₀‖) all VALID. Other proofs, `check_constants.py` (47 checks), clean build (PDF matches the rebuild), metadata, citations (LSSU Thm 1.3, LSUT
  Thm 10.1, NTV05 §3) and the verbatim quotation (p. 29) fine. Required (wording): R1 (ll. 103, 107, 231) the source never writes M_v^{1/2}HM_w^{1/2};
  its introduction uses that form only for the Haar multipliers T_σ, and its test functions are continuous (coincides with audit 1's R2); R2 (l. 100)
  "same paragraph" → "preceding paragraph". Optional O1–O7 (O7: Theorem E for weights bounded above and below). Reviser launched.
- 2026-12-07 00:48 PT: revisions applied (`REVISIONS.md`): required audit 1 R1 (l. 111 reworded, (R3) unchanged, every use of the classes checked), audit 1
  R2 merged with audit 2 R1 (ll. 103, 107, 231, plus the same phrase in Remark 5.5), audit 2 R2 (l. 100); optional applied: audit 1 O1, O3–O6 and audit 2 O1–O3,
  O5–O7; declined: audit 1 O2 and audit 2 O4 (reasons given); flagged strengthenings: Prop. 4.2 with 2/d, and the new Remark 7.6 (Theorem E also for weights
  bounded below, B + 1); clean build (three passes, no warnings, boxes or undefined references), metadata and acknowledgment unchanged, `check_constants.py`
  unaffected (rerun identical); main.tex md5 a4c64725207ee0f67f8387c6a9cbc71e, main.pdf md5 69db8f08bf549512e0018b2c69854ac8 (19 pp.). Awaiting
  confirmation by both auditors.
- 2026-12-07 00:57 PT: paper audit 1 re-review (round 1, main.tex md5 a4c64725…): **PASS** — both strengthenings re-derived before reading the revised proofs
  and VALID: Prop. 4.2 with 2/d (the kernel cot α − i has modulus 1/|sin α| ≤ 2/d off the support; the constant is used nowhere else) and Remark 7.6
  (Theorem E for weights bounded below, B + 1: adding ε to both weights changes ‖H‖ by o(1), and the constants in (8.2), (8.3) and ‖H₀‖ drop by at
  most o(1) by lower semicontinuity; consistent with Problem 8.4, which stays open); required changes of both audits applied completely; class
  statements (R1)–(R5) correct; attribution matches the source TeX; optional edits add no other claim; clean build, PDF current, metadata fine,
  constants script reproduces. Paper audit 2 re-review pending.
- 2026-12-07 01:00 PT: paper audit 2 re-review (round 1, main.tex md5 a4c64725…): **PASS** — both strengthenings re-derived before reading the new text and
  VALID (Prop. 4.2: |cot α − i| = 1/|sin α| ≤ 2/d; Remark 7.6: adding ε keeps ‖H‖ ≤ B + 1 and the constants in (8.2), (8.3) and ‖H₀‖ stay large by
  monotone convergence); required changes of both audits applied correctly (T_σ and T₀ match the source: its Theorem 0.2(4) covers T₀); class
  statements and table correct; optional edits add no other claim; clean build, PDF current, metadata fine, constants script reproduces.
  Optional, unaudited remark: the §8 idea of adding a small positive U (piecewise constant) might settle Problem 8.3 for a.e.-positive weights;
  it needs the full protocol (follow-up attack launched in `targets/green-potential/`). Status: **FINAL** (passed two independent paper audits).
- 2026-12-07 05:10 PT: version 2 audits: both PASS WITH MINOR REVISIONS (the same R1, applied), both round-1 confirmations PASS. Version 2 promoted to
  the top-level `main.tex`/`main.pdf`; version 1 kept in `v1/`. Status: **FINAL (version 2)**.

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 07a2b14569bfbd24e83d093426d94f86 (before: 526c642538e4934b8cb488f3ba6422d6), `main.pdf` 27 pages, md5 a978c1cfb1f30d7477e16392e7559910 (before: 518846a0925decd05078b2e4bde9fc1d); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
