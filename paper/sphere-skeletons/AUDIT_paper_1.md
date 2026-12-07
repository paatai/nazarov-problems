# Paper audit 1 — paper/sphere-skeletons

**Status: COMPLETE except the numerics line in Duty 5 (second save, 2026-12-07 21:00 UTC).** Auditor 1 of 2 (independent; `AUDIT_paper_2.md` not read).
Version audited: `main.tex` md5 5f52cbdcbf8932a19133e6c3e270a29b (checked), `main.pdf` (21 pp.), `STATUS.md`, `code/`.
Sources were downloaded to /tmp only; scratch code is in `code_audit1/` (single-threaded, < 1 MB).

## Duty 1. Statements, proofs, fixes, credits

### 1a. Statements against the verified list (`targets/sphere-skeletons/AUDIT.md`)
| Paper | Target | Status in the target | Paper consistent? |
|---|---|---|---|
| Thm 1.4(a)–(f), Lemmas 2.x, 4.1–4.4 | Thm 1 | verified (with F1, F2) | yes |
| Prop 1.5 | Prop 2 | verified (known: Sun Thm 1.4) | yes |
| Prop 1.6 | Prop 3 | hostile only (standard, Peixoto) | yes |
| Thm 1.7(a),(b), Lemmas 5.1, 5.2 | Lemmas 3.1, 3.2 + blind correction | verified | yes, but see R1 |
| Lemma 5.4, Thm 1.7(c),(d) | Thm 4 | verified | yes |
| Lemma 5.5 | Lemma 3.3 | hostile only | yes |
| Thm 1.8 | Thm 5 | verified | yes |
| Thm 1.9 (dipoles, Platonic, petals, nested) | families | hostile only | yes |
| Conjecture 3.1 | Lemma P | open | stated as a conjecture: yes |
| Cor 3.2 | — | conditional on Lemma P | stated as conditional: yes |
| Conjecture 9.1 | Conjecture C (N = 3) | open | stated as a conjecture: yes |

Nothing exceeds the verified list. Lemma P appears only as Conjecture 3.1. The statements that depend on it say so:
- Cor 3.2 ("conditionally");
- Remark 1.3(b);
- §1.5;
- §9, first paragraph.

Every unconditional statement is made for Morse–Smale configurations, or for configurations whose critical points are nondegenerate.
One exception, R3, is a sentence suggesting that the conjecture can be proved by a first-variation (Melnikov-type) computation.
The target ledger records exactly that route as failed (NOTE.md L11 [failed]; NOTE.md §5, forbidden route: "First-order Melnikov
conditions alone cannot exclude persistent saddle connections").

### 1b. Line-by-line proof check
I read all proofs in `main.tex`. Except for the points below, every proof is correct as written (§§2–7, including all items that `STATUS.md` marks BEYOND; see Duty 2).

- **R1 (the "cannot be dropped" claims are false as stated).**
  - Thm 1.7(b), second sentence, and the last clause of Lemma 5.2 read: "a nondegenerate critical point is a local maximum if
    |R′| < 1 and a saddle if |R′| > 1". The first sentence of (b) says |R′| ≠ 1 already implies nondegeneracy. So these
    implications stay true without the word "nondegenerate".
  - Yet the paragraph after Theorem 1.7 and Remark 5.3 say that the word "cannot be dropped". The example {±1/√3, ±i} (0 is a
    degenerate local maximum with |R′(0)| = 1) refutes only the converse ("a local maximum has |R′| < 1").
  - The blind correction in the target, and the abstract ("a nondegenerate critical point is a maximum exactly when it is
    attracting"), use the "if and only if" form, for which the remarks are correct. The proof of Lemma 5.2 (det Hess =
    φ₀²(1 − |R′|²), tr Hess = −2φ₀ < 0) gives both directions.
  - Fix: state (b) and Lemma 5.2 with "if and only if" (exact text in the verdict).
- **R2 (Cor 3.2, proof: Σ must be real-analytic).**
  - The proof takes "a smooth transversal arc Σ" and concludes that Δ(A), the signed distance along Σ, is real-analytic. With
    Σ only C^∞, the crossing points u(A), v(A) and Δ are only C^∞, and the zero set of a nonzero C^∞ function can have positive
    measure. So the argument needs Σ real-analytic with a real-analytic parametrisation, for example a short arc of a great circle.
  - In the same passage, "the square B is a flow box for Y_A" (for A ≠ A₁) is false in the sense just defined (orbits need not be
    parallel segments). What is used, and what follows by continuity, is this: Y_A is transversal to Σ, and the forward orbit from
    each point of Σ leaves B through the exit side.
  - With these changes the proof is complete. I checked the rest:
    - labelling of the branches on balls;
    - [CFL03, Remark 1 after Thm 1.1]: analytic F gives an invariant manifold analytic in both variables; the non-resonance
      condition (4) is automatic for a planar saddle; Remark 2 there allows the A-dependent straightening;
    - the "crosses Σ at most once" argument via U_A;
    - the equivalence A ∈ C ⇔ Δ(A) = 0;
    - the Lindelöf covering, indexed by the connection (F3).
- **R3** (see 1a): "We expect that Conjecture 3.1 can be proved by computing the first variation of Δ …" contradicts the target
  ledger and overstates what is known.
- Minor points (optional): O3 to O8 in the verdict.

### 1c. F1–F6 and the blind correction
- F1: Thm 1.4(e), proof, uses "{m} and a connected set K″ ∋ m′, K″ ∩ J = ∅". Applied.
- F2: distinct arrival directions via Lemma 2.3(b). Applied, and the proof is correct (BEYOND item 1).
- F3: Cor 3.2 is indexed by (ball, s, s′, δ, σ). Applied.
- F4: Lemma 5.1 and the text after (2.x) allow deg p = N − 1 when ∞ ∈ A; used for N = 3 and the petals. Applied.
- F5: the petal proof uses invariant zero rays and bisecting rays. Applied.
- F6: Lemma 5.4 is phrased with local degrees and multiplicativity. Applied.
- Blind correction (nondegeneracy hypothesis, degenerate maximum at 0 for {±1/√3, ±i}): applied, but the theorem is stated in
  "if" form. See R1.

### 1d. Credits
- HPZ Prop 1: area 4π/N, for every configuration. Credited in Thm 1.4(c), §1.4 and Lemma 4.1. Checked against arXiv:1704.08238v2:
  Prop 1 is stated for any n distinct points, and its proof in §2 uses Liouville's theorem (their Prop 11).
- Sun Thm 1.4 for Prop 1.5. Credited; checked against arXiv:1303.5349.
- Kidambi (thesis Prop 4.1, (N−1)² + 1) and Kidambi–Newton 2000 for N = 3, 4. Credited, but the three-vortex counts are attributed
  to the wrong proposition. See R4.
- Khavinson–Neumann method: credited.
- The Luce–Sète–Liesen gap is only alluded to ("handles the zeros with |r′| = 1 carefully"). LSL15 state that their proof "avoids a
  subtle inaccuracy" in the proof of the Main Lemma of KN: regularity is not preserved by the change of variable w = 1/z (LSL15,
  pp. 1–2 and Remark 2.8). The task lists this gap as a credit, so R5 makes it explicit.

## Duty 2. The 13 items of "Statements beyond the verified list" (STATUS.md)
| # | Item | Verdict |
|---|---|---|
| 1 | Lemma 2.3(b), arrival directions via the polar equation dφ/dr = g(r, φ) | VALID |
| 2 | Thm 1.4(f), first clause, by Liouville's formula (div_S X_A = N/2 > 0 on a point-free invariant component would expand area) | VALID |
| 3 | Cor 3.2, the written proof (labelling, flow box, [CFL03], Lindelöf); the remark for N ≤ 2 | VALID WITH FIXES (R2). The remark for N ≤ 2 is VALID |
| 4 | Remark 5.3, the expansion −4x² + 32x²y² − 4x⁴ − 4y⁴ + O(\|z\|⁶) and strictness | VALID. The expansion is reproduced by `code/check_exact.py`. U is even in x and in y, so there are no odd terms, and −4x² − 4y⁴ dominates in the region \|x\| ≲ y² |
| 5 | Lemma 5.5, winding-number index count (index sum n − 1; winding −1 at ∞, −k_p at poles) | VALID |
| 6 | Remark 5.6(a), (c) | VALID. (a): LSL15 Thm 1.1 gives "at most 3(n−1) sense-preserving zeros, and at most 2(n−1) sense-reversing or singular zeros", with n = N − 1, and the zeros of R(z) − z̄ in ℂ are exactly the critical points after the rotation. (c): Σ(deg v − 3) = 2N − 4 − M |
| 7 | Thm 1.8(b): antipodal pairs are not MS (R(z) = −z, critical great circle) | VALID |
| 8 | Thm 1.8(c), the six-map case analysis, Figure 1, faces of maps (5) and (6) | VALID; `code/six_maps.py` rerun: identical output (6 maps) |
| 9 | Thm 1.9(c), adjacency of the loop ends via the 2m invariant sectors | VALID |
| 10 | Thm 1.9(d), cyclic order via Θ_k = R̂ ∪ γ_k and the faces P_k^L, P_k^R | VALID |
| 11 | §1.4 beyond the hostile literature check: description of LSL15; [Kid99, Prop 4.1] and three vortices; CGS18 phrasing | VALID WITH FIXES (R4, R5). The LSL15 description is accurate but omits the gap (R5). The three-vortex counts (1, 3 or 5 nondegenerate stagnation points) are thesis **Proposition 4.3**, not 4.1 (R4). The CGS18 phrasing is acceptable (O7) |
| 12 | Remark 1.3(a), (b): mirror images; 𝒯_N = types of MS configurations | VALID |
| 13 | §9: Remark 9.2; the discussion after Question 9.3; Question 9.4; closing remark | VALID. Optional precision for the closing remark: O8 |

## Duty 3. Citations (sources in /tmp)
- **[NSV07]:** the quotation matches `data/src/P037/section12.tex` lines 84–106 verbatim. In arXiv:math/0510654v3, §12.4 starts on
  printed p. 50 and Questions 12.5–12.6 are on printed p. 51. GAFA 17 (2007) no. 3, 887–935 (Crossref).
- **[HPZ21]:**
  - Prop 1 (any n distinct points), Thm 4 (n/(C log n) ≤ E[N] ≤ Cn/log n), and the §1.1 quotation (verbatim, including "whose edges
    formed by") all check out.
  - Their §2 proof uses Liouville's theorem.
  - Ann. Probab. 49 (2021) no. 1, 287–321.
- **[Sun15]:** Thm 1.4 ("In the complement of a subset of zero Lebesgue measure of H⁰(CPⁿ, O(m)), every section s has only
  non-degenerate isolated critical points"). J. Geom. Anal. 25 (2015) no. 1, 269–280.
- **[KhN06]:**
  - Thm 1 (≤ 5n − 5) is proved with Fatou's theorem applied to Q = r̄ ∘ r̄.
  - PAMS 134 (2006) no. 4, 1077–1085.
- **[LSL15]:**
  - Thm 1.1 bounds are as quoted.
  - Thm 3.1 (maximal number of zeros implies no singular zeros) is a fair counterpart of Lemma 5.5.
  - Remark 2.8 describes the change of order that avoids the KN inaccuracy.
  - CMFT 15 (2015) no. 3, 439–448.
- **[CGS18]:**
  - Thm 2: ρ_{s−1} = 0 at critical points; √s ρ_s ≷ √(2s−1) ρ_{s−2} decides maximum or saddle. This is an equivalent local criterion.
  - J. Phys. A 51 (2018) no. 16, 165202.
- **[CFL03]:** IUMJ 52 (2003) no. 2, 329–360. Remark 1 after Thm 1.1 says what the paper uses (see R2).
- **[Kid99]** (thesis full text, USC 1999, "Integrable point vortex motion on a sphere"):
  - Prop 4.1(1): at most N² − 2N + 2 = (N−1)² + 1 stagnation points. Correct.
  - Prop 4.3: N = 3 has 1, 3 or 5 nondegenerate stagnation points. Mis-attributed in the paper (R4).
- **[KiN00]:** Physica D 140 (2000) no. 1–2, 95–125 (Crossref). Cited only as "see also"; full text not accessed.
- **[Pei62]:** Topology 1 (1962) no. 2, 101–120 (Crossref). [PdM82] Ch. 2 (Hartman–Grobman, stable manifold) and Ch. 4
  (Morse–Smale stability): standard and appropriate.
- **[Hat02] Prop 2B.1:** gives only the two-component part of (P1). "Every point of Z lies on the boundary of both" is a two-line
  consequence of 2B.1(a), not part of the statement (O5).
- **[Die17]:** Lemma 4.2.2 (edge on a cycle: two faces; otherwise one) matches. Thm 4.2.9 is Euler's formula for **connected** plane
  graphs. (P3) states the c-component form, but only c = 1 is used (line 478) (O6).
- **[Mil06] Thm 8.6** (Fatou: the immediate basin of an attracting cycle contains a critical point) and **[MT01] §3.2** (rotation
  systems): standard, but not re-checked against a copy (the books are not freely available).
- **[Iva1] Thm B:** double edges and bridges occur with positive probability (`paper/gef-basins/main.tex`). **[Iva3] Thm 1.4 and
  §2.4:** numbering checked in the compiled PDF of `paper/skeleton-topology`. Both are cited as "Curated by Paata Ivanisvili",
  preprint 2026, and the titles match.

## Duty 4. Novelty
The paper's claims match `audit_hostile.md` "Conclusions per claim":
- "as far as we can tell", Thm 1.7(c) is new for N ≥ 5;
- Thm 1.4(f), Thm 1.8(c) and Thm 1.9 are new;
- known results are attributed (HPZ, Sun, Peixoto, KN/LSL, Kidambi, CGS18);
- the Platonic critical points "may be known".

The paper claims less than the hostile audit allows (it does not claim novelty for Thm 1.4(b), (d), (e), or for the global fixed-point
reformulation). There is no overclaim, except the wording "sharp" (O1).

## Duty 5. Numerics (evidence only)
- `code/six_maps.py`: output identical to `six_maps.txt` (6 maps: M = 1: 1, M = 2: 5).
- `code/check_exact.py` (5 min 24 s, single-threaded): output identical to `check_exact.txt`. It covers the Platonic Hessians, the
  Remark 5.3 series, the N = 3 family, the dipole N = 5 and the petals m = 2..5.
- Independent code (`code_audit1/sk.py`, `platonic.py`, `sampling.py`, `search.py`). Critical points are found by Newton's method in
  random charts from grids and pair midpoints, and by the degree-((N−1)²+1) polynomial for N ≤ 4. Maxima are cross-checked by
  iterating f = conj ∘ R from the critical points of R (Fatou). Separatrices are integrated on S² with DOP853.
  - Platonic: 10 / 20 / 50 critical points, with M = 4 / 8 / 20 = 2N − 4. The Fatou maxima agree. Edge-midpoint eigenvalues
    are −2.732, 0.732 / −4.000, 1.000 / −7.919, 1.919, as in (7.1). G_A equals the polytope edges. K_A is simple and cubic, with 6 /
    12 / 30 edges.
  - N = 3, 20000 uniform samples: M histogram {1: 19119, 2: 881}. The paper has 833; the difference is 1.2σ for two independent
    samples. All 881 skeletons with M = 2 are theta (no saddle has both ascending separatrices at the same maximum). There were
    no failures and no Fatou mismatches.
  - N = 4, 6000 uniform samples: {1: 5478, 2: 515, 3: 4, 4: 3}, consistent with Table 1 (8.6 % vs 8.8 % for M = 2).
  - (to be completed: N = 5–8 histograms and the M ≤ 2N − 4 search)

## Duty 6. Build and hygiene
- Three pdflatex passes on a scratch copy in /tmp: no warnings, no undefined references or citations, and no overfull or underfull
  boxes. 21 pages.
- The committed PDF matches the rebuild except CreationDate/ModDate and /ID (66 bytes); pdftotext output is identical.
  `main.tex` md5 matches.
- Metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer empty. The author line in `main.tex` is exactly "Curated by
  Paata Ivanisvili".
- "This work was done with Grok Bot and Cursor agents." is the only text of the Acknowledgments section, directly before
  `\begin{thebibliography}`.
- No other company, lab, product or agent names in `main.tex` or the PDF text.

## Duty 7. Writing
The writing is clear and careful, and the statements are well separated from the evidence. Overclaiming: R3, and "sharp" (O1).
Cross-reference slip: O2.

## Verdict
(to be finalised after the numerics)
