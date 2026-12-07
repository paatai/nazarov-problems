# Paper audit 1 — paper/sphere-skeletons

**Status: COMPLETE (2026-12-07 20:58 UTC).** Auditor 1 of 2 (independent; `AUDIT_paper_2.md` not read).
Version audited: `main.tex` md5 5f52cbdcbf8932a19133e6c3e270a29b (checked), `main.pdf` (21 pp.), `STATUS.md`, `code/`.
Sources were downloaded to /tmp only; scratch code and results are in `code_audit1/` (single-threaded, about 30 KB).

**Verdict: PASS WITH MINOR REVISIONS.**
- Required: R1–R5 (exact text below).
- Optional: O1–O8.

No mathematical statement exceeds the verified list, and every proof is correct apart from the gap fixed by R2. R1 corrects two
false remarks about the nondegeneracy hypothesis. R3–R5 fix an overstatement and two credits. All replacement strings occur exactly
once in `main.tex`. With R1–R5, O2 and O5 applied, a scratch copy compiles in three passes with no warnings, undefined references or
bad boxes (21 pp.).

## Duty 1. Statements, proofs, fixes, credits

### 1a. Statements against the verified list (`targets/sphere-skeletons/AUDIT.md`)
| Paper | Target | Status in the target | Paper consistent? |
|---|---|---|---|
| Thm 1.4(a)–(f); Lemmas 2.x, 4.1–4.4 | Thm 1 | verified (with F1, F2) | yes |
| Prop 1.5 | Prop 2 | verified (known: Sun Thm 1.4) | yes |
| Prop 1.6 | Prop 3 | hostile only (standard, Peixoto) | yes |
| Thm 1.7(a),(b); Lemmas 5.1, 5.2 | Lemmas 3.1, 3.2 + blind correction | verified | yes, but see R1 |
| Lemma 5.4; Thm 1.7(c),(d) | Thm 4 | verified | yes |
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
The only problem here is the sentence after Cor 3.2 (R3), which suggests that the conjecture can be proved by a first-variation
(Melnikov-type) computation. The target ledger records exactly that route as failed (NOTE.md L11 [failed]; NOTE.md §5, forbidden route: "First-order
Melnikov conditions alone cannot exclude persistent saddle connections").

### 1b. Line-by-line proof check
I read all proofs in `main.tex` (§§2–7 and §9, including every item that `STATUS.md` marks BEYOND; see Duty 2). Apart from the
points below, all proofs are correct as written.

- **R1 (the "cannot be dropped" claims are false as stated).**
  - Thm 1.7(b), second sentence, and the last clause of Lemma 5.2 read "a nondegenerate critical point is a local maximum if
    |R′| < 1 and a saddle if |R′| > 1". By the first sentence of (b), |R′| ≠ 1 already implies nondegeneracy, so these
    implications stay true without the word "nondegenerate".
  - Yet the paragraph after Theorem 1.7 and Remark 5.3 say that the word "cannot be dropped". The example {±1/√3, ±i} (0 is a
    degenerate local maximum with |R′(0)| = 1) refutes only the converse ("a local maximum has |R′| < 1").
  - The blind correction in the target ("a nondegenerate critical point is a maximum iff |R′| < 1"), the abstract ("a nondegenerate
    critical point is a maximum exactly when it is attracting") and `STATUS.md` all use the "if and only if" form, for which both
    remarks are correct. The proof of Lemma 5.2 (det Hess = φ₀²(1 − |R′|²), tr Hess = −2φ₀ < 0) gives both directions.
- **R2 (Cor 3.2, proof: Σ must be real-analytic; the flow-box claim for A ≠ A₁).**
  - The proof takes "a smooth transversal arc Σ" and concludes that Δ(A), the signed distance along Σ, is real-analytic. With Σ
    only C^∞, the crossing points u(A), v(A) and Δ are only C^∞, and the zero set of a nonzero C^∞ function can have positive
    measure. Σ must be a real-analytic arc, for example a short arc of a great circle.
  - "The square B is a flow box for Y_A" is false for A ≠ A₁ in the sense defined one sentence earlier (orbits need not be
    parallel segments). What is used, and what follows by continuity, is this: Y_A is transversal to Σ, and the forward orbit from
    each point of Σ leaves B through the exit side without meeting Σ again.
  - With R2 the proof is complete. I checked the rest:
    - continuous labelling of the branches on balls;
    - [CFL03, Remark 1 after Thm 1.1] (jointly analytic F gives an invariant manifold analytic in both variables); hypothesis (4)
      is automatic for a planar saddle, and Remark 2 there allows the A-dependent straightening;
    - the argument that an orbit crosses Σ at most once, via U_A;
    - A ∈ C ⇔ Δ(A) = 0;
    - the Lindelöf covering indexed by the connection (F3).
- **R3** (see 1a).
- Small inaccuracies: O1–O8.

### 1c. F1–F6 and the blind correction
- F1: the proof of Thm 1.4(e) uses "{m} and a connected set K″ ∋ m′" with K″ ∩ J = ∅. Applied.
- F2: distinct arrival directions via Lemma 2.3(b). Applied, and the proof is correct (BEYOND item 1).
- F3: the proof of Cor 3.2 is indexed by (ball, s, s′, δ, σ). Applied.
- F4: §1.3 ("deg p = N − 1 if ∞ ∈ A") and the proof of Lemma 5.1 allow a point of A at ∞; used for N = 3 and the petals. Applied.
- F5: the petal proof uses the invariant zero rays and bisecting rays and the 2m sectors. Applied.
- F6: Lemma 5.4 is phrased with local degrees and multiplicativity. Applied.
- Blind correction: the nondegeneracy hypothesis and the degenerate maximum at 0 for {±1/√3, ±i} (Remark 5.3) are applied, but the
  criterion is stated in "if" form only. See R1.

### 1d. Credits
- **HPZ Prop 1 (area 4π/N).** Credited in Thm 1.4(c), §1.4 and Lemma 4.1. In arXiv:1704.08238v2, Prop 1 holds for any n distinct
  points and is proved in §2 with Liouville's theorem (their Prop 11). Correct.
- **Sun Thm 1.4 (for Prop 1.5).** Credited; correct.
- **Kidambi, (N−1)² + 1 (thesis Prop 4.1), with Kidambi–Newton 2000 as "see also".** Credited. The three-vortex counts are
  attributed to the wrong proposition (R4).
- **Khavinson–Neumann method.** Credited.
- **Luce–Sète–Liesen gap.** Only alluded to ("handles the zeros with |r′| = 1 carefully"). LSL15 state that their proof "avoids a
  subtle inaccuracy" in part (2) of the proof of the Main Lemma of [KhN06]: the change of variable w = 1/z can create a singular
  zero (pp. 1–2 and Remark 2.8 there). The task lists this credit, so R5 makes it explicit.

## Duty 2. The 13 items of "Statements beyond the verified list" (STATUS.md)
| # | Item | Verdict |
|---|---|---|
| 1 | Lemma 2.3(b), arrival directions via the polar equation dφ/dr = g(r, φ) | VALID |
| 2 | Thm 1.4(f), first clause, by Liouville's formula (div_S X_A = N/2 > 0 would expand area on a point-free invariant component) | VALID |
| 3 | Cor 3.2, the written proof (labelling, flow box, [CFL03], Lindelöf); the remark for N ≤ 2 | VALID WITH FIXES (R2). The remark for N ≤ 2 (at most one saddle, no homoclinic gradient curve) is VALID |
| 4 | Remark 5.3, the expansion −4x² + 32x²y² − 4x⁴ − 4y⁴ + O(\|z\|⁶) and strictness | VALID. `code/check_exact.py` reproduces the expansion. U is even in x and in y, so there are no odd terms, and −4x² − 4y⁴ dominates where \|x\| ≲ y² |
| 5 | Lemma 5.5, winding-number index count (winding −1 at ∞, −k_p at each pole, so n₊ − n₋ = n − 1) | VALID |
| 6 | Remark 5.6(a), (c) | VALID. (a): LSL15 Thm 1.1 reads "at most 3(n−1) sense-preserving zeros, and at most 2(n−1) sense-reversing or singular zeros"; take n = N − 1, and after the rotation the zeros of R(z) − z̄ in ℂ are exactly the critical points (R(a_i) = −1/a_i ≠ ā_i). (c): Σ(deg v − 3) = 2N − 4 − M |
| 7 | Thm 1.8(b): antipodal pairs are not MS (R(z) = −z, critical great circle) | VALID |
| 8 | Thm 1.8(c), the six-map case analysis, Figure 1, the faces of maps (5) and (6) | VALID. `code/six_maps.py` rerun with identical output (6 maps) |
| 9 | Thm 1.9(c), adjacency of the loop ends via the 2m invariant sectors | VALID |
| 10 | Thm 1.9(d), cyclic order via Θ_k = R̂ ∪ γ_k and the faces P_k^L, P_k^R | VALID |
| 11 | §1.4: description of LSL15; [Kid99, Prop 4.1] and three vortices; CGS18 phrasing | VALID WITH FIXES (R4, R5). The LSL15 description is accurate but omits the gap (R5). The three-vortex counts (1, 3 or 5 nondegenerate stagnation points) are in thesis **Proposition 4.3**, not 4.1 (R4). The CGS18 phrasing is acceptable: Thm 2 is stated in terms of the coefficients ρ_m e^{iα_m} of the state in the eigenbasis of n₀·S, which are the Majorana coefficients in a frame centred at n₀ up to normalising constants |
| 12 | Remark 1.3(a), (b): mirror images; 𝒯_N = types of MS configurations | VALID |
| 13 | §9: Remark 9.2; the discussion after Question 9.3; Question 9.4; closing remark | VALID; optional precision in O7 |

## Duty 3. Citations (sources in /tmp)
- **[NSV07]:** the quotation matches `data/src/P037/section12.tex` lines 84–106 verbatim. In arXiv:math/0510654v3, §12.4 begins on
  printed p. 50 and Questions 12.5–12.6 are on printed p. 51, as stated. GAFA 17 (2007) no. 3, 887–935 (Crossref).
- **[HPZ21]:**
  - Prop 1, Thm 4 (n/(C log n) ≤ E[N] ≤ Cn/log n) and the §1.1 quotation (verbatim, including "whose edges formed by") check out.
  - Ann. Probab. 49 (2021) no. 1, 287–321.
- **[Sun15]:** Thm 1.4 ("In the complement of a subset of zero Lebesgue measure of H⁰(CPⁿ, O(m)), every section s has only
  non-degenerate isolated critical points"); the paper uses n = 1, m = N. J. Geom. Anal. 25 (2015) no. 1, 269–280.
- **[KhN06]:**
  - Thm 1 (at most 5n − 5 zeros) is proved with Fatou's theorem.
  - PAMS 134 (2006) no. 4, 1077–1085.
- **[LSL15]:**
  - Thm 1.1 is as quoted.
  - Thm 3.1 (maximal number of zeros implies no singular zeros) is a fair counterpart of Lemma 5.5.
  - CMFT 15 (2015) no. 3, 439–448.
- **[CGS18]:**
  - Thm 2: ρ_{s−1} = 0 at critical points; √s ρ_s ≷ √(2s−1) ρ_{s−2} decides maximum or saddle.
  - J. Phys. A 51 (2018) no. 16, 165202.
- **[CFL03]:** IUMJ 52 (2003) no. 2, 329–360. Remark 1 after Thm 1.1 is what the paper uses.
- **[Kid99]:** checked against the thesis full text (USC 1999); the title is correct.
  - Prop 4.1(1) gives at most N² − 2N + 2 = (N−1)² + 1 stagnation points (N > 2). Correct as cited in §1.4 and Remark 5.6(b).
  - The N = 3 counts are Prop 4.3 (R4).
- **[KiN00]:** Physica D 140 (2000) no. 1–2, 95–125 (Crossref). Full text not accessed; cited only as "see also".
- **[Pei62]:** Topology 1 (1962) no. 2, 101–120 (Crossref). **[PdM82]** Ch. 2 (Hartman–Grobman, stable manifold) and Ch. 4
  (Morse–Smale stability): appropriate.
- **[Hat02] Prop 2B.1:** gives only the two-component part of (P1). "Every point of Z lies on the boundary of both" follows in two
  lines from 2B.1(a) but is not stated there (O5).
- **[Die17]:**
  - Lemma 4.2.2 matches (P3) (checked in the author's free Chapter 4 preview).
  - Thm 4.2.9 is Euler's formula for **connected** plane graphs. (P3) states it with c components, but only c = 1 is used (line 478) (O6).
- **[Mil06] Thm 8.6** (Fatou) and **[MT01] §3.2** (rotation systems): standard. Not re-checked against a copy; the books are not
  freely available.
- **[Iva1] Thm B** (double edges and bridges with positive probability) and **[Iva3] Thm 1.4 and §2.4** match the project papers
  `paper/gef-basins` and `paper/skeleton-topology` (numbering from the compiled PDF). Both are cited as "Curated by Paata
  Ivanisvili", preprint 2026, and the titles match.

## Duty 4. Novelty
The paper's claims match `audit_hostile.md` ("Conclusions per claim"):
- "As far as we can tell", Thm 1.7(c) is new for N ≥ 5, and Thm 1.4(f), Thm 1.8(c) and Thm 1.9 are new.
- Known results are attributed (HPZ, Sun, Peixoto, KN/LSL, Kidambi, CGS18).
- The Platonic critical points "may be known".

The paper claims less than the hostile audit would allow: no novelty claim for Thm 1.4(b), (d), (e), nor for the global fixed-point
form of the criterion. There is no overclaim apart from R3, and the word "sharp" (O1).

## Duty 5. Numerics (evidence only; rerun, not quoted)
- **`code/six_maps.py`:** output identical to `six_maps.txt` (6 maps: M = 1: 1; M = 2: 5).
- **`code/check_exact.py`:** 5 min 24 s, single-threaded. Output identical to `check_exact.txt` (Platonic Hessians; the Remark 5.3
  series; the N = 3 family; the dipole N = 5; the petals m = 2..5).
- **Independent code** (`code_audit1/`):
  - Critical points: Newton's method in random charts from grids and pair midpoints, and, for N ≤ 4, the roots of the polynomial of
    degree (N−1)² + 1.
  - Every configuration is checked with Poincaré–Hopf.
  - Maxima are cross-checked by iterating f = conj ∘ R from the critical points of R (Fatou).
  - Separatrices are integrated on S² with DOP853.
  - Results are in `code_audit1/results.txt`.
- **Platonic:**
  - 10 / 20 / 50 critical points, with M = 4 / 8 / 20 = 2N − 4; the Fatou maxima agree.
  - Edge-midpoint eigenvalues −2.732, 0.732 / −4.000, 1.000 / −7.919, 1.919, as in (7.1).
  - G_A equals the polytope edges; K_A is simple and cubic with 6 / 12 / 30 edges.
- **N = 3, 20000 uniform samples:**
  - M histogram {1: 19119, 2: 881}; the paper has 833, a difference of 1.2σ for two independent samples.
  - All 881 skeletons with M = 2 are theta graphs (no saddle has both ascending separatrices at one maximum). No integration failures.
  - This supports §8 and Conjecture 9.1.
- **N = 4–8, M histograms** (uniform samples, Fatou cross-check on the first 500 each with 0 mismatches; Table 1 in brackets):

  | N | samples | M histogram | M = 2 fraction |
  |---|---|---|---|
  | 4 | 6000 | {1: 5478, 2: 515, 3: 4, 4: 3} | 8.6 % [8.8 %] |
  | 5 | 4000 (1 rejected) | {1: 3431, 2: 554, 3: 12, 4: 2} | 13.9 % [13.5 %] |
  | 6 | 3000 | {1: 2431, 2: 539, 3: 28, 4: 2} | 18.0 % [18.0 %] |
  | 7 | 2000 (1 rejected) | {1: 1582, 2: 380, 3: 34, 4: 3} | 19.0 % [21.4 %], 2.3σ; see the rerun below |
  | 8 | 1500 (3 rejected) | {1: 1090, 2: 371, 3: 34, 4: 2} | 24.8 % [25.9 %] |

  The M = 3 and M = 4 fractions agree within sampling error.
  N = 7 rerun (3000 samples, new seed, 4 rejected): {1: 2285, 2: 663, 3: 41, 4: 6, 5: 1}, so 22.1 % have M = 2.
  Pooled over both runs, 20.9 % [21.4 %] (0.6σ), so the first run's deviation was a fluctuation. No sample had M > 5.
- **M ≤ 2N − 4 search** (4 ≤ N ≤ 20):
  - Log-energy minimisers (3 runs), with 4 perturbations each and a 60-step greedy climb on M. 1275 evaluations, 0 Poincaré–Hopf
    failures, **no violation**.
  - Best M found: 4, 4, 8, 7, 10, 11, 12, 11, 12, 16, 16, 17, 19, 19, 22, 20, 23. The paper has 4, 5, 8, 7, 10, 11, 12, 11, 20,
    15, 16, 16, 20, 19, 22, 20, 26.
  - The values agree for 10 of 17 N. My minimiser did not reach the icosahedron at N = 12 (the exact icosahedron gives 20, see
    above). My search found more maxima at N = 13 and 15.
  - The paper's sentence "M = 2N − 4 was attained only for the Platonic values N = 4, 6, 12" describes its own search, and my
    search is consistent with it.

## Duty 6. Build and hygiene
- Three pdflatex passes on a scratch copy in /tmp: no warnings, no undefined references or citations, no overfull or underfull boxes;
  21 pages.
- The committed PDF matches the rebuild except CreationDate/ModDate and /ID (66 bytes); pdftotext output is identical.
  `main.tex` md5 matches.
- Metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer empty. The `\author` line is exactly "Curated by Paata
  Ivanisvili".
- The Acknowledgments section consists of exactly the prescribed one-sentence acknowledgment line from the task (checked
  character by character; not reproduced here because of the writing rule), directly before `\begin{thebibliography}`.
- No other company, lab, product or agent names in `main.tex` or in the PDF text.

## Duty 7. Writing
The writing is clear and careful. Statements, conditional results and numerical evidence are well separated.
- Overclaiming: R3, and "sharp" (O1).
- Imprecise cross-reference: O2.
- Imprecise sentences: O3, O4, O7.

## Required changes (exact text; line numbers refer to the audited `main.tex`)
**R1.** Line 151 (Theorem 1.7(b)). Replace
"A nondegenerate critical point $z_0\in\C$ is a local maximum if $|R'(z_0)|<1$ and a saddle if $|R'(z_0)|>1$."
with
"A nondegenerate critical point $z_0\in\C$ is a local maximum if and only if $|R'(z_0)|<1$, and a saddle if and only if $|R'(z_0)|>1$."

Line 516 (Lemma 5.2). Replace
"and a nondegenerate $z_0$ is a local maximum if $|R'(z_0)|<1$ and a saddle if $|R'(z_0)|>1$; this is Theorem~\ref{thm:crit}(b)."
with
"and a nondegenerate $z_0$ is a local maximum if and only if $|R'(z_0)|<1$, and a saddle if and only if $|R'(z_0)|>1$; this is Theorem~\ref{thm:crit}(b)."

After these changes, the paragraph after Theorem 1.7 and Remark 5.3 are correct as written.

**R2.** Line 384 (proof of Corollary 3.2). Replace
"and a smooth transversal arc $\Sigma\subset\mathcal B$ through $q$ that each of these segments crosses once and on which $U_{A_1}>U_{A_1}(q)-\eta/4$. By continuity, for $A$ in a small connected neighbourhood $\mathcal V_1\subset\mathcal V$ of $A_1$, the square $\mathcal B$ is a flow box for $Y_A$ with the same transversal $\Sigma$, $U_A<U_A(q)-\eta/2$ on the exit side and $U_A>U_A(q)-\eta/2$ on $\Sigma$."
with
"and a real-analytic arc $\Sigma$ through $q$ (for instance a short arc of a great circle), contained in the interior of $\mathcal B$ and transversal to $Y_{A_1}$, that each of these segments crosses at most once and on which $U_{A_1}>U_{A_1}(q)-\eta/4$. By continuity, for $A$ in a small connected neighbourhood $\mathcal V_1\subset\mathcal V$ of $A_1$, the field $Y_A$ is transversal to $\Sigma$, the forward orbit of $Y_A$ through each point of $\Sigma$ leaves $\mathcal B$ through the exit side without meeting $\Sigma$ again, $U_A<U_A(q)-\eta/2$ on the exit side and $U_A>U_A(q)-\eta/2$ on $\Sigma$."

**R3.** Line 387. Replace
"We expect that Conjecture~\ref{conj:P} can be proved by computing the first variation of $\Delta$ under the motion of one point of $A$, but we have not done so. Without it,"
with
"We do not know how to prove Conjecture~\ref{conj:P}. The first variation of $\Delta$ under motions of the points of $A$ is a Melnikov-type integral along the connecting orbit; since $A$ moves in a finite-dimensional space, it gives only finitely many linear conditions, and we have not been able to show that they cannot all vanish. Without Conjecture~\ref{conj:P},"

**R4.** Line 232. Replace
"the same proposition also describes the possible numbers of stagnation points for three vortices."
with
"Proposition~4.3 of~\cite{Kid99} describes the possible numbers of nondegenerate stagnation points for three vortices."

**R5.** Line 232. Replace
"Luce, S\`ete and Liesen~\cite{LSL15} gave a new proof, which handles the zeros with $|r'|=1$ carefully, and stated the refined bounds"
with
"Luce, S\`ete and Liesen~\cite{LSL15} pointed out a gap in one step of that proof (the change of variables $w=1/z$ used there can create zeros with $|r'|=1$), gave a new proof that avoids it, and stated the refined bounds"

## Optional changes
- **O1.** Line 69: "a sharp linear bound on the number of its vertices and edges" → "a linear bound on the number of its vertices and
  edges, attained for $N=3,4,6,12$".
- **O2.** Line 232: "(and the remark after it)" → "(and Remark~\ref{rem:general}(a))". The paragraph after Theorem 1.7 is not what
  these results imply.
- **O3.** Line 232: "The critical points of the Platonic configurations are equilibria of identical vortices and may be known" → "The
  Platonic configurations are fixed equilibria of identical vortices, and their stagnation points, the critical points of $U_A$, may
  be known".
- **O4.** Line 718: "and were classified after a re-run with other numerical settings" → "; $24$ of them were classified after a
  re-run with other numerical settings, and one (with $N=3$) by a combinatorial argument: its two maxima have degree $3$ and its
  computed rotation system has a single face, which is possible only for the theta graph with two tied darts swapped". This is the
  account in `audit_hostile.md` §3.
- **O5.** Line 334, (P1): "…lies on the boundary of both~\cite[Proposition~2B.1]{Hat02}" → "…lies on the boundary of both; the
  first assertion is \cite[Proposition~2B.1(b)]{Hat02}, and the second follows from \cite[Proposition~2B.1(a)]{Hat02}, since
  $S^2\setminus(Z\setminus\beta)$ is connected for every open subarc $\beta\subset Z$".
- **O6.** Line 336, (P3): "Euler's formula $V-E+F=1+c$ holds for a multigraph embedded in $S^2$ with $V$ vertices, $E$ edges, $F$
  faces and $c$ components" → "Euler's formula $V-E+F=2$ holds for a connected multigraph embedded in $S^2$ with $V$ vertices, $E$
  edges and $F$ faces". At line 478, "$1+1-3+3=2$" → "$2-3+3=2$".
- **O7.** Line 753: "the average degree $2S/M=2(N+M-2)/M$ of the vertices of $K_A$ therefore tends to infinity in probability" →
  "$N/M$, and hence $2(N+M-2)/M$ (the average degree of the vertices of $K_A$ when $A$ is Morse--Smale), therefore tends to
  infinity in probability".
- **O8.** Line 688: within one paragraph, $w$ denotes both $z/\eps$ and $1/z$. Write $\zeta=1/z$ in "In the chart $w=1/z$ on
  $|w|\le\delta$ …" and in the rest of that paragraph.

**Final verdict: PASS WITH MINOR REVISIONS (required R1–R5; optional O1–O8).**

## Re-review (round 1)

Scope, as requested: the inserted text (diff of `main.tex` against /tmp/ss_before_rev.tex, md5 5f52cbdc…), the build, the
committed PDF, and the metadata, author line and acknowledgment. `main.tex` has md5 3851a49defb7aaf65a716a345df516d3 and `main.pdf`
has md5 e79b5b8604f8082e5cddf3437ef22ce3, as stated. The diff changes exactly lines 69, 151, 232, 334, 336, 384, 387, 478, 516, 698
and 753, as listed in `REVISIONS.md`, Round 1. Line numbers below refer to the new `main.tex`.

**Inserted text.**
- Line 69 (my O1): "attained for $N=3,4,6,12$" is correct (the theta graph for $N=3$ and the tetrahedron, octahedron and
  icosahedron, as audited in Duty 1).
- Lines 151 and 516 (my R1) are verbatim.
- Line 384 (Corollary 3.2; my R2 merged with auditor 2's R7) is correct. $\Sigma$ is now a compact real-analytic arc in the interior
  of $\mathcal B$, with $q$ in its relative interior and transversal to $Y_{A_1}$. The continuity step on a small connected
  $\mathcal V_1$ gives transversality, exit through the exit side without a return to $\Sigma$, and the two strict inequalities for
  $U_A$. Hence the first-hit map from $\Sigma$ to the exit side is defined on all of $\Sigma$ and depends real-analytically on the
  point and on $A$ (CFL03, Remark 1, together with the analytic dependence of the flow), and the identity theorem applies on the
  connected set $\mathcal V_1$. This closes the gap that R2 addressed.
- Line 387 (my R3) is verbatim.
- Line 232 (§1.4). The Kidambi sentence (my R4) is verbatim. The Platonic sentence and the reference to the general bounds in
  Remark 5.6(a) are correct. The attribution of the $2n-2$ bound to [KhN06, Proposition 1] is correct: that proposition bounds the
  number of points with $\bar z=r(z)$ and $|r'(z)|\le1$ by $2n-2$, and its proof, which uses Fatou's theorem, needs no regularity
  assumption. The sentence on Luce, Sète and Liesen (my R5) is correct.
- Line 232, the remaining issue. The clause "and their proof gives at most $3n-3$ zeros with $|r'|>1$ when no zero has $|r'|=1$" is
  not accurate. The proof of Ansatz 1 in [KhN06] assumes that $r$ is regular (no zero with $|r'|=1$), but it derives the bound of at
  most $3n-3$ zeros with $|r'|>1$ only in its case (1), $\deg q\ge\deg p$, that is, $r(\infty)\ne\infty$. In case (2),
  $r(\infty)=\infty$, the proof applies case (1) to the function obtained by the change of variables $w=1/z$ and concludes only the
  total bound $5n-5$. That step needs the new function to be regular, which does not follow from the regularity of $r$ [LSL15, p. 2].
  This is exactly the gap described in the next sentence of the paper, so the clause as written claims that the defective step is
  valid for every regular $r$. Adding "and $r(\infty)\ne\infty$" restricts the clause to case (1), where the proof is correct, and
  agrees with the parenthesis in the next sentence.
- Line 334, (P1): the new derivation of the second statement from [Hat02, Proposition 2B.1(a)] is correct. $Z\setminus\beta$ is an
  arc, so its complement is connected. $W$ is open in that complement, and it is closed there because its closure lies in $W\cup Z$
  and misses $\beta\subset O$. $W$ is nonempty, and it is proper because it misses $\beta$.
- Line 336, (P3) (my O6): Euler's formula $V-E+F=2$ for connected multigraphs, cited as [Die17, Theorem 4.2.9], is correct. The
  passage from multigraphs on $S^2$ to plane graphs is explained in the unchanged line 338.
- Line 478: "$2-3+3=2$" is correct (three vertices $s,a_i,m$ and three edges).
- Line 698 (clustered against uniform samples): the figures are correct. For $N=5$ the constructor's outputs give the histogram
  $\{M=1: 9719,\ M=2: 275,\ M=3: 5\}$ for the 9999 accepted clustered samples (`targets/sphere-skeletons/code_A/out/c5.json`), so
  280 have $M\ge2$. The uniform histogram is $\{12896, 2026, 73, 5\}$ for $M=1,2,3,4$ (`u5.json`), so 2104 of 15000 have $M\ge2$.
  Clustered samples also have fewer maxima for $N=3$ (1 of 10000 against 833 of 20000) and for $N=4$ (113 of 10000 against 1786 of
  20000), the other values of $N$ with clustered samples.
- Line 753 (Markov's inequality) is correct. $2(N+M-2)/M=2+2(N-2)/M$, and $M/N\to0$ in probability by Markov's inequality and
  $\mathbb E M\le CN/\log N$ [HPZ21, Theorem 4].

**Build and PDF.** Three pdflatex passes on a copy in /tmp gave no LaTeX or package warnings, no undefined references and no
overfull or underfull boxes; the output has 21 pages. The rebuilt PDF has the same size as the committed `main.pdf` (493143 bytes) and
differs from it only in /CreationDate, /ModDate and /ID (70 bytes). The pdftotext outputs are identical, so the committed PDF matches
the source.

**Metadata, author line, acknowledgment.** By pdfinfo, the title is unchanged, the author is "Curated by Paata Ivanisvili", and
Creator and Producer are empty. Line 42, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and the one-sentence acknowledgment
directly before the bibliography (lines 755–756) are not in the diff, so they are unchanged.

**Optional.** In line 232 the pointer [LSL15, Theorem 1.1] supports the last clause ("stated the bound … for every $r$") rather than
"pointed out a gap"; it could be moved to the end of that sentence.

**Test of the remaining change.** The string "when no zero has $|r'|=1$. Luce" occurs exactly once. With the insertion below, the
three-pass build is still clean and has 21 pages.

**Verdict (round 1): one remaining change. In line 232 of `main.tex` (§1.4), replace "when no zero has $|r'|=1$. Luce" with "when no zero has $|r'|=1$ and $r(\infty)\ne\infty$. Luce"; with this change, PASS.**
