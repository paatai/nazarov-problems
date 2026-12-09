# Paper audit 2 — version 2

- Paper: `paper/skeleton-topology/main.tex` / `main.pdf`, "On the topology of the skeleton of the gradient flow of the Gaussian
  entire function potential", **version 2** (33 pp.), commit 9ef40f45 (problem N068; NSV Question 12.5).
- md5 checked at the start: `main.tex` 322fe5a9faf5ce22c354b5c1e39ca9e2, `main.pdf` f34ca6d61c5ec27a098d192ae884146f (both match).
- Independent of paper audit 1 v2 (not read): `AUDIT_paper_1_v2.md` and `code_audit1_v2/` were not opened.
- Scratch directory: `code_audit2_v2/` (own interval checks, small `.txt` outputs).
- **Status: COMPLETE**
- **Verdict: PASS WITH FIXES.** Theorem 1.11 [computer-assisted] and Corollary 1.12 are correct, and Question 12.4 of [Iva1] is
  clearly answered. There are **4 required fixes**, none of which changes a statement or a number:
  - **R1:** a proof gap. "The tubes contain no zero of g" does not follow from (C4)–(C5). The fix is text only, by removing that
    hypothesis from Lemma 8.7.
  - **R2–R4:** the floating-point decisions in (C4), (C5) and (C6) must become exact rational tests. For (C6) the alternative is a
    counting argument in Step 7. My exact recomputation reproduces every outcome.

  There are also 5 optional suggestions (§H).

---

## A. Build, metadata, author line, acknowledgment

- **Fresh build.** `main.tex` copied alone to `/tmp/a2v2build`; four `pdflatex -interaction=nonstopmode` passes (nice 10), all
  exit 0. Passes 1–2 ask for reruns (labels, outlines); passes 3–4 do not. Final log: no LaTeX/package warnings (the only hit for
  "warning" is the package name `infwarerr`), no undefined references or citations, no over- or underfull boxes.
- **PDF identical.** The fresh PDF (579,644 bytes, 33 pages, letter) equals the committed `main.pdf` byte for byte after
  normalising `/CreationDate`, `/ModDate` and `/ID`. So the committed PDF is current.
- **Metadata.** Info dictionary: Title = the paper title, Author "Curated by Paata Ivanisvili", Subject, Keywords, Creator and
  Producer empty; no XMP stream. Source: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 49), `pdfauthor` (l. 7).
- **Acknowledgment.** One line (l. 1085), the last line before the bibliography, unchanged from version 1. It is the only mention
  of software tools in the source and in the PDF text (scan in §F). The certification names only the open-source numerical
  libraries it uses (§1.6, §8.3, Remark 8.9), which is allowed.
- **Reruns of all of `code/`** (copy in `/tmp/a2v2code`, one core each, nice 10, `timeout 900`, at most 2 cores in total):

  | script | result | comparison with stored output |
  |---|---|---|
  | `cert_theta.py` (calls `cert_theta_W.py`, `ballg.py`) | exit 0, 67 s, ends with `ALL FAILURES: []` and **`RESULT: CERTIFIED`** | byte-identical to `code/cert_theta.txt` (md5 135a5eca…, as in `STATUS.md`) |
  | `constants.py` | ALL CHECKS PASSED, exit 0 | identical apart from the timing lines appended to the stored file |
  | `cert_triangular_theta.py` | ALL CHECKS PASSED, exit 0 | identical apart from timing lines |
  | `cert_tilings.py all` | CERTIFIED for square, hex, tri; exit 0 | identical apart from timing lines |

  md5 of the inputs as in `STATUS.md`: `cert_theta.py` 37d6dc47…, `cert_theta_W.py` db393cba…, `ballg.py` a3f381d6…,
  `g125_coeffs.txt` 0dda6dd7…. The `numerics/` scripts are Monte Carlo evidence that depends on another paper's pipeline. Section 9
  labels them as evidence and I did not rerun them; their stored outputs are unchanged since version 1.
- Small point: `STATUS.md` says that `cert_theta.txt` "has no timing lines", but its line 68 ends with "time 10s". This is
  harmless: my rerun took the same 10 s for that step, so the file is still identical.

**A: pass.**

---

## B. Literature, credit, bibliography

- **Neumaier, year.** Keep **1990**. The title verso of Encyclopedia Math. Appl. vol. 37 reads "© … 1990 … First published 1990"
  (LC record QA297.75.N49 1990). MathSciNet MR1100928 (92b:65004) and the author's own list give 1990 as
  well. The 1991 in the DOI metadata comes from the publisher's online record, which gives a print publication date of 25 January
  1991. The bibitem (vol. 37, Cambridge, 1990) is correct.
- **Kra69** (Computing 4 (1969), no. 3, 187–201), **Moo77** (SIAM J. Numer. Anal. 14 (1977), no. 4, 611–615) and **Tuc11**
  (Princeton UP, 2011) are correct as cited. They are credited where the Krawczyk test is used (§1.6, §8.3 (C1)).
- **Arb.** [Joh17] (IEEE Trans. Comput. 66 (2017), no. 8, 1281–1292) is cited for the ball arithmetic in §1.6 and §8.3, and its
  interface is named with its version (0.9.0, 128 bits). Correct.
- **NSV07.** Unchanged since version 1, with the quotation of Question 12.5 checked by both version-1 audits. Version 2 still says
  at every relevant place that Question 12.5 is open (§E).
- **[Iva1], Question 12.4.** In `paper/gef-basins/main.tex` the theorem-like environments of §12 share one counter: Question
  (l. 878) = 12.1, Lemma = 12.2, Remark = 12.3, and Question (l. 900) = **12.4**, which reads "Is deg(m) − M(m) almost surely equal
  to the number of bridges at m?" (bridges there are loops of K here). The paper says clearly that this question is answered,
  negatively, here: abstract ("answers a question on loop counts negatively"), end of §1.1, the statement of Corollary 1.12 ("In
  particular, [Iva1, Question 12.4] has a negative answer"), §1.6 ("Question 12.4 of the companion paper [Iva1] is answered by
  Corollary 1.12") and §9. Credit for the earlier loop-count bound ([Iva1, Lemma 7.5(iii)]) is unchanged.
- The tools of the certification (cone conditions, chains of flow boxes, a region found by flood fill) are standard validated
  numerics and are credited collectively to [Tuc11]. That is adequate.
- 34 bibliography items, all cited, and no undefined citations.

**B: pass.** No change needed.

---

## C. Independent check of Theorem 1.11 and Corollary 1.12

I read §1.5 and §§8.2–8.5 line by line, and checked each step against the certified facts (C1)–(C6) before I compared it with the
sources.

### C.1 The lemmas
- **Lemma 8.4 (φ-form).** Correct: φ₁ = 0, 2φ₂/φ₀ = w(c), the Cauchy bound |φ_j| ≤ MR^{−j} with M = e^{|λ|R}P(|c|+R), and both
  displayed bounds, from L = λ + φ′/φ and w = φ″/φ − (φ′/φ)². In `ballg.py` the implementation is conservative where it must be:
  upper bound of |φ₀| in the numerator, lower bound in the denominator, lower end of m₀. The Taylor ("plain") form is also
  correct: the tail for g″ is overestimated by a factor 2, which is safe, and the bound for H = g′ − z̄g is right.
- **Lemma 8.5 (trap disk).** Correct, including (1+q)|p−c| < (1−q)r. With q_p ≤ 0.539 this holds with a factor of about 10⁸ to
  spare.
- **Lemma 8.6 (cone), including the L1 argument.** Correct:
  - G(z)e = (μ+η)(α+iβ) − (α−iβ) and the equations for α̇ and β̇ check out.
  - On the sides of the cone, |κ Re ξ − Im ξ| ≤ (1+κ²)ε α, which gives strict inflow.
  - The linear cone 𝒞₀ is invariant, and the unstable eigendirection e* lies in its interior, because a side ray cannot be an
    invariant ray under strict inflow.
  - So exactly one ascending separatrix starts into 𝒞.

  The constants of (C3) satisfy (8.2) with wide margins. For example, at (t₁,m): ε(1+κ²) = 0.168 < 2κμ = 0.693.
- **Lemma 8.7 (tube).** The argument is correct, but the hypothesis "contains no zero of g" is **not established** where the lemma
  is used (see **R1** below). The lemma does not need it: an ascending curve stays in {U ≥ U(γ(0))}, which is at positive distance
  from the zeros.
- **Lemma 8.8 (symmetric Jordan curve).** Correct.

### C.2 Steps 1–8
- **Step 1.** Correct except one sentence. "by (C5) and (C4) it contains no zero of g" does not follow: (C5) only says that the
  zeros in W⁺ are among a, ā, b, and (C4) excludes only the ten critical points (code: the distance loop runs over `crit` only).
  The fact itself is true. My exact computation (`code_audit2_v2/exact_checks.txt`) gives distances ≥ 0.6897 from ã, conj(ã)
  and b̃ to all P₁ and tube pieces, and the cone disks and trap disks are certified zero-free. → **R1**, a text-only fix.
  Everything else in Step 1 holds: the trap condition, the distinctness of the separatrices at s₁ and t₁, the mirror argument at
  t₂ (u ≠ ū), and "no real point" from limit points off ℝ.
- **Step 2.** Correct (ten distinct separatrices, T and Z Jordan curves, Lemma 8.8).
- **Step 3.** Correct. It needs every enlarged bounding box to lie inside the squares of ℛ. (C5) as stated says less ("meet no
  square that meets ∂ℛ"), but the argument closes by connectivity, and the code asserts the strong form, which my exact check
  confirms. → optional **O1**.
- **Step 4 (flag 3): verified.** The monotonicity argument is correct and does not need the sign of w(s₂):
  1. By Steps 2–3 and (C1), [m,v] contains no zero and no critical point other than m, s₂, v.
  2. ℝ is invariant, because G is real on ℝ.
  3. Each of (m,s₂) and (s₂,v) is a single gradient curve, on which U is strictly monotone.
  4. Since m and v are strict local maxima, U decreases from m to s₂ and from v to s₂.
  5. So both curves terminate at s₂. They are therefore its two ascending separatrices, and they start at m and v.

  The consistency remark is right: the eigenvalue of Hess U(s₂) along ℝ is w(s₂) − 1 > 0, and conversely the argument forces w(s₂)
  ≥ 1. I also certified w(s₂) ≥ 2.050690 independently (§D).
- **Step 5.** Correct (Z ∖ {m} ⊂ int T, T ∖ {m} ⊂ ext Z, closure(int Z) ⊂ int T ∪ {m}).
- **Step 6.** Correct.
  - Euler gives 1 + 1 − 4 + 6 = 4 faces, and the four disjoint nonempty open sets must be the four faces.
  - The sides of the six edges come from (P2).
  - Darts: an ascending curve crosses ∂D_p only inward, so each dart meets ∂D_p once, and no other edge meets D_p.
  - The boundaries ∂Ω₊ = ē₁ ∪ ē₂, ∂Ω₋ = ē₂ ∪ ē₃, ∂Ω₀ = Z ∪ T and ∂(ext T) = T are right.
- **Step 7.** Correct given (C6). (C6) itself rests on a floating-point check with a small logical gap (C.4(iii), **R4**). The step
  can avoid (C6) altogether: each of Ω₊, Ω₋, Ω₀ must contain a zero, by the same limit-set argument as later in the step; b ∈ Ω₀;
  and a is the only one of a, ā, b in {Im z > 0} ⊃ Ω₊. The basin identification that follows is correct.
- **Step 8.** (S1)–(S4) are correct. (S3) uses (C1) together with symmetry for ū, s̄₁, t̄₁ (optional **O4**). The localisation
  holds: |ã − (4.465769 + 0.731926i)| ≈ 4.9·10⁻⁷ and |b̃ − 6.273705| ≈ 1.3·10⁻⁷, both plus ρ₀, both < 10⁻⁶.
- **Comparison with Θ by rotation systems (flag 4): verified against the drawing.** In the TikZ code of Figure 1(d), at m the
  straight edge leaves at 0°, the upper and lower arcs (`bend left/right=20`) at ±20°, and [m,u], [m,w] at ±27.5°. So the
  counterclockwise order at m is ē₂, ē₁, f̄₁, f̄₃, ē₃, as in the paper. At v the edges arrive from 180° (straight), 200° (lower)
  and 160° (upper), giving ē₂, ē₃, ē₁, as in the paper. u and w have degree 2. The derivation of the order at m from the
  certified facts is correct: e₁, f₁ lie in the upper half-plane, the dart of ē₂ ends at m̃ + 0.1, and m̃ − 0.1 ∈ ext T separates
  f̄₁ from f̄₃. Mapping ext T to the unbounded face and moving H(∞) to ∞ is fine.
- **Corollary 1.12.** Correct: Theorem 1.11 plus the last paragraph of the proof of Proposition 1.9 (the vertex corresponding to v
  is interior, so it has degree 3 by Lemma 4.1, and Proposition 1.9 applies).

### C.3 Code: the three fixes required by the hostile audit
- **K1** (`cert_theta.py` l. 272–276). Implemented. w(s₂) ≥ 2.050690 and w(t₂) ≤ −4.317652 come from the Arb ball
  (w(c), r_w) over the Krawczyk square (`(w0.real − ew).lower()`), and w(s₂), w(t₂) are real by symmetry. A missing Krawczyk
  enclosure is a failure (l. 251–253).
- **K2** (l. 428–440). Implemented: the loop runs over `[P1] + pieces`. The output minima 0.0128 / 0.0425 agree with my exact
  values 0.012750 / 0.042500, which equal 0.85A, the entrance side of P₁.
- **K3** (`cert_theta_W.py` l. 98–108). Implemented: "closed square ⊂ open disk" is tested at the four corners in `Fraction`
  arithmetic on the binary64 corners, centre and radius.
- Further review of the code, no errors found:
  - The Krawczyk operator for (Re G, Im G) is correct, with the Jacobian over a disk ⊃ Q_p.
  - The zero test is a contraction argument.
  - The side normals have the right orientations: entrance, walls, exits of P₁, and the gates and walls of the pieces.
  - Consecutive pieces lie on opposite sides of their common gate, which follows from the exact strict-convexity and ccw test.
  - Σ_N lies in int D_p, checked in Arb.
  - The float midpoints of the bisection in `seg_ok` drift by at most about 14 × 1.3·10⁻¹⁵ < 10⁻¹³. That is the margin added
    to the radius.

### C.4 The three floating-point checks (flag 2)
My decision for each: **all three affect a conclusion**, so each needs a rigorous replacement (**R2–R4**). In each case my exact
recomputation shows that the outcome, and every number in the paper, is unchanged, so no statement changes.

- **(i) (C4): distances from the tubes to the ten points.** This affects a conclusion: the hypothesis of Lemma 8.7, since (C5) does
  not exclude the ten points.
  - The code decides "p ∉ P_i" by an exact strict-interior test of p̃ plus the float condition "distance to the sides ≥ 10⁻⁶".
  - A priori this is sound: rounding error of order 10⁻¹⁴, against |p − p̃| ≤ 1.5·10⁻¹⁰.
  - My exact rational recomputation gives minimum distances 0.012750 (s₁) and 0.042500 (t₁, t₂). No centre lies in a closed piece.
  - But it is not the exact decision that §8.3 promises elsewhere. → **R2**.
- **(ii) (C5): bounding boxes → grid indices.** This affects a conclusion: which squares are marked, hence W, Step 3, and "tube ⊂ W⁺"
  in Step 1.
  - The code computes the indices in floats with a margin of 10⁻⁹ side lengths. It enlarges only the polygons' boxes by 10⁻⁹,
    not the disks' boxes (l. 34, 39), unlike the definition before Proposition 8.3.
  - My exact recomputation from the paper's definition gives exactly 4168 marked squares, identical to the code. The enlargement
    is exactly 10⁻⁹ for every piece, and the squares meeting each closed box are found in `Fraction` arithmetic.
  - My own breadth-first flood fill gives W with exactly 41,024 squares, identical and symmetric, and W⁺ ∖ W = the same 4 squares.
  - Even without any enlargement the marking is the same, so no box edge lies within 10⁻⁹ of a grid line.
  - Every enlarged box lies inside the non-frame squares. → **R3**.
- **(iii) (C6).** This affects a conclusion: Step 7 as written. The code has a small logical gap, not only rounding:
  - For a polygon whose x-range comes within 10⁻⁹ of x₀ = Re ã, it computes y-values only from edges that cross the line x = x₀.
  - A piece that meets the line x = Re a (|Re a − x₀| ≤ 10⁻¹⁰) without crossing x = x₀ would therefore not be examined.
  - The disks are tested without margin.

  My exact strip test: the only piece of E_{s₁,v} ∪ E_{s₁,m} whose x-range meets [x₀ − 10⁻⁹, x₀ + 10⁻⁹] is piece 286 of s₁→m. Its
  bounding box lies 0.9541 above Im ã + 2ρ₀, so (C6) is true. → **R4**: either an exact strip test, or the counting argument of
  C.2, which removes (C6).
- **Other binary64 steps** ("nothing else rests on floats"). Several other steps use explicit margins, each with slack of at least
  10⁴ times the rounding error:
  - the order relations in (C1) (gaps ≥ 0.29 against a margin of 10⁻⁹);
  - the covering radii ½|Q−P|(1+10⁻⁹)+10⁻¹³, √2h(1+10⁻⁹) and √2ρ₀(1+10⁻⁹);
  - D_{s,p} ⊃ 𝒞_{s,p}, with slack 4ρ₀ − √2ρ₀;
  - the exit faces of the cones inside P₁: the code checks exactly that four binary64 points at α = A ± 3ρ₀, β = ±(κA + 3ρ₀) lie
    in P₁, and the rest is a margin argument with slack 3ρ₀ − √2ρ₀.

  §8.3 states most of these. They are sound a priori arguments and I do not require changes (optional **O5**: one sentence listing
  them).
- **ρ₀ and decimal constants.** In the code ρ₀ is the binary64 number 1e-10, which exceeds 10⁻¹⁰ by 3.6·10⁻²⁷, and the radii 0.1,
  0.08, 0.04, 0.02 are binary64 numbers too. This is harmless: my Krawczyk tests on squares of half-side ≤ 10⁻¹⁰ exactly succeed,
  with the critical points within 3·10⁻¹⁵ of the centres (§D). Optional **O2**.

### C.5 The new consequence: faces bounded by 2 and by 5 edges (flag 1)
The proof is correct and immediate, and needs no label.
- In Θ the marked faces are bounded by 2, 2 and 5 edges (Step 6: ∂Ω₀ = Z ∪ T consists of ē₁, ē₃, f̄₁, f̄₂, f̄₃).
- In an occurrence, the edges of the patch Γ_F are exactly the edges of K contained in Γ_F (proof of Theorem 1.4(a), "Patches").
  An equivalence maps edges to edges and boundaries to boundaries.
- So ∂B(a) is the union of exactly k closed edges of K.

This is the same reasoning as for "faces bounded by 1, 3, 4 and 6 edges" in Theorem 1.6, which both version-1 audits accepted.
Faces with 5 edges are new; faces with 2 edges also follow from Corollary 1.12. I suggest keeping the sentence as it is.

### C.6 The remark after Proposition 8.3 (flag 6)
"The separatrices from s₁ to m and from t₁ to m run very close to each other into m …; the 4 squares of W⁺ that are not in W lie
there." My computation shows:
- the two tubes are within 6·10⁻⁵ of each other at 5.271 + 0.872i, just above s₁;
- from there to m they stay within about 3.3·10⁻³ (5.6·10⁻⁴ for x ≤ 4.5), so "run very close to each other into m" is accurate;
- the 4 squares of W⁺ ∖ W are [5.21875, 5.234375] × ±[1.046875, 1.0625] and [5.25, 5.265625] × ±[0.953125, 0.96875], about
  2.65 from m and near the start of that close run.

So the paper is right, but "there" is easy to misread as "near m". `STATUS.md` flag 6 ("overlap near m") is inaccurate. Optional
**O3**. As the paper says, the proof never uses the grid to separate e₁ from f₁ (Steps 2 and 5 use disjointness of gradient
curves).

**C: Theorem 1.11 and Corollary 1.12 are correct.** One step of the written proof has a gap (R1). Three float-decided checks need
exact replacements (R2–R4). All are repairable without changing any statement, and the outcomes are confirmed exactly in §D.

---

## D. Own spot checks (`code_audit2_v2/`)
All scripts are mine. Outputs are the `.txt` files there; the dump of the certified objects is kept in `/tmp`.
- `dump_objects.py`. Runs `code/cert_theta.py` unchanged in-process (again CERTIFIED, `FAIL = []`) and pickles the centres, cones,
  P₁, tube pieces, marking, W and the extra squares.
- `exact_checks.py` → `exact_checks.txt`. All in exact rational arithmetic on the binary64 data:
  - (C4) distances, ten points and three zeros: min 0.012750 / 0.042500 to the ten points, ≥ 0.6897 to the zeros, no centre in a
    closed piece;
  - (C5) marking from the paper's definition, with an enlargement of exactly 10⁻⁹, of the binary64 10⁻⁹, or of 0: the marking is
    identical to the code's (4168) in all three cases; own flood fill gives |W| = 41,024, identical and symmetric; W⁺ ∖ W = the
    same 4 squares; all boxes inside the non-frame squares;
  - (C6) strip test: one piece meets the strip, vertical gap 0.9541;
  - location of the extra squares and the distance profile of the two close tubes (C.6).
- `indep_iv.py` → `indep_iv.txt`, in mpmath interval arithmetic (128 bits), without Arb and without the φ-form. It uses interval
  Horner evaluation of g, g′, g″ in a rotated variable to avoid the wrapping effect of rectangles, its own Krawczyk tests, and its
  own mean-value-form segment tests with exact bisection.
  - The 7 critical points: Krawczyk test on squares of half-side r₀ ≤ 10⁻¹⁰ (exact decimal, rounded down) succeeds, with critical
    points within 3·10⁻¹⁵ of the centres. Types: m, v, u maxima (|w| = 0.079160, 0.097413, 0.386810); s₂, t₂, s₁, t₁ saddles
    (|w| = 2.050690, 4.317651, 1.286678, 3.464856), matching Table 1.
  - **w(s₂) ≥ 2.050690 and w(t₂) ≤ −4.317651.**
  - Zeros a, b: complex Krawczyk test succeeds, and 0 ∉ g′(X).
  - The real order m < s₂ < v < b < t₂ and m < Re a < v holds.
  - Tube sides: from all 5558 sides (walls, gates, P₁ sides), I selected the 14 with the smallest float midpoint margin
    (≥ 3.3·10⁻⁴) or the smallest margin per half-length. All 14 are re-certified (up to 127 evaluations, depth ≤ 6).
- Also checked: `g125_coeffs.txt` has 200 lines and c₁₉₉ ≈ 1.63·10⁻¹⁸⁷ ≠ 0, so deg g = 199. The provenance formula of `STATUS.md`
  reproduces all 200 coefficients exactly (not used in the proof). The constants quoted in Proposition 8.3 are upward roundings of
  the certified output: q_p from 0.2474 / 0.5386 / 0.5090, and ε from 0.0617 / 0.0627 / 0.1438 / 0.1655 / 0.1041. The counts in
  §8.3 (8480 disks, 41,024 / 4168 / 4 squares, 20,604 evaluations) match the output.

---

## E. Consistency with version 1
- **Numbering unchanged.** I rebuilt version 1 (`main.tex` from commit 89e5361f, md5 d61296e3…, 25 pp.) in `/tmp` and compared
  the `.aux` files. All 64 version-1 labels have the same numbers in version 2. The 17 new labels are Table 1, Theorem 1.11,
  Corollary 1.12, §§8.1–8.5, (8.2), Proposition 8.3, Lemmas 8.4–8.8 and Remarks 8.9, 8.10, exactly as in the numbering map of
  `STATUS.md`. All cross-references resolve (§A).
- **Figure 1(d) fixed.** I rendered page 4 at 200 and 600 dpi. The three arcs from m to v stay inside the triangle: they leave m at
  ±20°, the sides at ±27.5°, and they meet only at m and v. The lens-shaped faces are clearly visible. The caption now says Θ occurs
  with positive probability by Theorem 1.11.
- **Question 12.5 and Conjecture 1.10 still open.** The abstract ("This question remains open."), §1.1 ("*Question 12.5 remains
  open*"), the paragraph after Corollary 1.12 ("Conjecture 1.10, which remains open, … does not answer Question 1.3") and §10
  ("*Question 12.5 of [NSV07] remains open.*") all say so. Proposition 1.9's "if [Iva1, Question 12.4] has an affirmative answer,
  then Θ is excluded" is now vacuous, but it is still correct, and §1.5 explains this.
- The replaced version-1 sentences (l. 222, 846, 858–860, §10(2), (4)) are consistent with the new results. "We do not know which,
  if either, is true" is gone. §9 now says that the equality fails with positive probability.

**E: pass.**

---

## F. Name scan
- `main.tex`, the PDF text and all files of `code/`, case-insensitive, with a list of company, product and tool names and with "@".
- The only genuine hit is the acknowledgment line (l. 1085). All other hits are substrings: "passage" (l. 77, 744, 1177),
  `smallmatrix` (l. 951), "Mathematical" in the DLMF item (l. 1105), "Usage" in docstrings, and the table preamble `@{}` (l. 865).
- No e-mail addresses. The author line is "Curated by Paata Ivanisvili" in the source, in the PDF and in the [Iva1], [Iva2] items.
- This report and the files in `code_audit2_v2/` contain no company names and no e-mail addresses.

**F: pass.**

---

## G. `STATUS.md`, part "Version 2", item by item
- **Summary.** Correct: title, author and metadata, 1193 lines, 33 pp., md5, clean four-pass build, acknowledgment, libraries
  named, PARTIAL status, places where Question 12.5 is said to be open. Upstream md5 sums (`AUDIT.md` ff3c2053, `constructor_B.md`
  0734c592, `audit_hostile_B.md` e1752c9e, `blind_reconstruction_B.md` 81a6e5f4) are correct. The coordinator's second-pass verdict
  marks Theorem B and Corollary B **VERIFIED**.
- **New results table.** Accurate. Two remarks:
  - The row for Lemma 8.7 should mention the zero hypothesis (R1).
  - The row for (C4) says "P₁ and the pieces avoid the ten critical points". That is right, and the zeros are not covered (R1).
- **Fixes applied 1–8, L1–L3, K1–K3.** All present in the text or code as described (checked in C.2, C.3, E).
- **Certification run.** Correct (exit 0, about 67 s, CERTIFIED, md5 sums, versions). One small error: "The output has no timing
  lines" — line 68 contains "time 10s" (harmless, see §A).
- **Numbering map.** Correct (E).
- **Flags.**
  1. Valid; keep (C.5).
  2. Each of the three float checks affects a conclusion. Exact replacements are required (R2–R4), and the outcomes are unchanged.
     Other steps use binary64 margins soundly (O5).
  3. Step 4 is verified (C.2).
  4. The rotations are verified against the drawing (C.2).
  5. The L1 argument, Lemma 8.8 and Step 3 are verified (C.1, C.2).
  6. 0.01275 confirmed exactly. The overlap of E_{s₁,m} and E_{t₁,m} is not "near m": the 4 squares are near 5.24 ± 1.0i, about
     2.65 from m, at the start of the close run (C.6). The judgement "harmless" is right.
  7. Remark 8.9 is fine as a non-proof remark.
  8. Neumaier: keep 1990 (B).
  9. Not quoting the real-coefficient frequencies is fine.
  10. The length is acceptable. Moving Lemma 8.4 and §8.3 to an appendix is optional.
  11. True: `paper/gef-basins` still poses Question 12.4 as open. Updating it is outside this paper; worth recording in that
      folder's status.

---

## H. Required fixes and optional suggestions

### Required (R1 is a text fix, R2–R4 are code fixes plus the matching sentences; none changes a statement or a number)

**R1 (proof gap: zeros in the tubes). Lemma 8.7 (l. 994, 998) and Step 1 (l. 1014).** (C4)–(C5) do not exclude a, ā, b from the
tubes, so "contains no zero of g" in Step 1 is unproved. Preferred fix, text only:
- l. 994, old: "such that $P_1\cup\dots\cup P_N$ contains no zero of $g$ and no critical point of $U$." → new: "such that
  $P_1\cup\dots\cup P_N$ contains no critical point of $U$."
- l. 998, old: "If $t^*=\infty$, the limit set of $\gamma$ would be a nonempty set of critical points in the compact set $P_i$,
  which contains no zero (Section~\ref{sec:potential}); so $t^*<\infty$" → new: "If $t^*=\infty$, then $\gamma([0,\infty))$ lies
  in $P_i\cap\{U\ge U(\gamma(0))\}$, since $U$ increases along $\gamma$; this set is compact and contains no zero of $g$, since
  $U(z)\to-\infty$ as $z$ tends to a zero. So the limit set of $\gamma$ would be a nonempty set of critical points in $P_i$
  (Section~\ref{sec:potential}), which is impossible; hence $t^*<\infty$"
- l. 1014, old: "by (C5) and (C4) it contains no zero of $g$ and no critical point of $U$." → new: "by (C5) and (C4) it contains
  no critical point of $U$."

Alternative: add "and none of the zeros a, ā, b" to (C4), and add `zer` to the exact distance check of R2. The exact distances
are ≥ 0.6897.

**R2 ((C4) distances, exact). `code/cert_theta.py` l. 429–438 and §8.3 l. 955.**
- Code: replace `dq = min(seg_dist(...))` / `dq < 1e-6` by an exact test in `Fraction` arithmetic. Compute the squared distance
  from p̃ to each side exactly (projection parameter clamped to [0,1]), and fail if `inside_convex(quad, zz)` or the squared
  distance is ≤ (10⁻⁶)². Print √(min) as now (`code_audit2_v2/exact_checks.py`, `dist2_seg`, does exactly this; values 0.012750
  and 0.042500).
- Text, old: "The distances between the tubes and the ten points of (C4) are computed in floating point; they exceed $0.012$, far
  more than the rounding errors and the size of the squares $Q_p$." → new: "That none of the ten points of (C4) lies in a polygon
  of a tube is decided exactly: the centre $\tilde p$ lies outside the polygon, at distance more than
  $10^{-6}>\sqrt2\rho_0$ from it, in rational arithmetic on the binary64 data. The smallest distance, $0.01275$, is attained by the
  rectangles $P_1$ at $s_1$; at $t_1$ and $t_2$ it is $0.0425$."

**R3 ((C5) marking, exact). `code/cert_theta_W.py` l. 15–44 and §8.3 l. 957.**
- Code: compute the enlarged boxes and the index ranges in `Fraction` arithmetic, with δ = `Fraction(1, 10**9)` applied to every
  piece, including the cone disks and trap disks (l. 34, 39 currently add no enlargement):
  `i0 = ceil((x1 − δ − X0)·64) − 1`, `i1 = floor((x2 + δ − X0)·64)`, and the same for j. Keep the assert that the ranges avoid the
  frame. My exact recomputation gives the same 4168 marked squares, the same W (41,024) and the same 4 extra squares.
- Text, old: "The conversion of bounding boxes to indices uses a margin of $10^{-9}$ side lengths, far more than the floating-point
  errors, and the enlargement by $10^{-9}$ is a further safety margin." → new: "The enlarged bounding boxes and the indices of the
  squares that meet them are computed exactly, in rational arithmetic on the binary64 data."

**R4 ((C6), close the logical gap). Choose one of the following.**
- (a) Code, `code/cert_theta_W.py` l. 175–205: for every piece of E_{s₁,v} ∪ E_{s₁,m} (cone disks, P₁, pieces, D_v, D_m),
  decide in `Fraction` arithmetic whether its x-range meets [Re ã − 10⁻⁹, Re ã + 10⁻⁹]. If so, require its y-range to avoid
  [−10⁻⁹, Im ã + 2ρ₀ + 10⁻⁹], using the bounding box of the piece. My exact version passes: one piece, gap 0.9541. Text, §8.3
  l. 959, old: "\emph{(C6)} is checked in floating point on the binary64 vertices of the pieces, with margins of $10^{-9}$, along
  the vertical line through $\Re\tilde a$; the pieces that meet this line are at vertical distance more than $0.95$ from the
  segment, which absorbs the difference between $a$ and $\tilde a$." → new: "\emph{(C6)} is checked exactly on the bounding boxes
  of the pieces: every piece whose bounding box meets the strip $|\Re z-\Re\tilde a|\le10^{-9}$ has its bounding box above the
  segment, at vertical distance more than $0.95$."
- (b) Text, Step 7 (l. 1037), replacing the first three sentences, from "The half-open segment" to "by Step~6.". New: "By Step 3,
  the faces $\Omega_+,\Omega_-,\Omega_0\subset\intr T$ contain no zero of $g$ other than $a,\bar a,b$, and they contain no critical
  point of $U$, since the ten points of (C4) lie on $\Gamma$. Let $Y$ be one of these faces. Its boundary consists of critical
  points and of separatrices, so $Y$ is invariant under the gradient flow. If $Y$ contained no zero, a gradient curve in $Y$ would
  stay in the compact set $\overline Y$, which contains no zero; so its limit set would be a critical point in $\partial Y$, which
  is not a local maximum, and if it were a saddle, the curve would be an ascending separatrix of a saddle on $\Gamma$, which lies in
  $\Gamma$. So each of the three faces contains one of $a,\bar a,b$. Since $b\in\Omega_0$ by Step 6 and $\Omega_+\subset\{\Im z>0\}$
  contains neither $\bar a$ nor $b$, we get $a\in\Omega_+$, and by symmetry $\bar a\in\Omega_-$." The next sentence, "Let $Y$ be one
  of these three faces and $a_Y$ the zero in it.", stays as it is. Then (C6), its paragraph in §8.3 and block [6] of the code may
  be deleted, or kept as a consistency check that is not used.

After R2–R4: rerun the certification, update the md5 sums and the description of the run in `STATUS.md`, and confirm "RESULT:
CERTIFIED" with unchanged numbers.

### Optional
- **O1** ((C5), l. 913): "meet no square that meets $\partial\mathcal R$" → "lie in the union of the squares that do not meet
  $\partial\mathcal R$". This is what the code asserts and what Steps 1 and 3 use ("covered by the squares that meet it").
- **O2** (§8.3): add "Decimal constants such as $\rho_0=10^{-10}$, $0.1$, $0.08$, $0.04$ and $0.02$ denote, in the program, the
  binary64 numbers nearest to them; this changes none of the arguments."
- **O3** (l. 918): "the $4$ squares of $W^+$ that are not in $W$ lie there" → "the $4$ squares of $W^+$ that are not in $W$ lie
  near $5.24\pm1.0\,i$, where the two separatrices meet, just above $s_1$ (and below $\bar s_1$)". Correct flag 6 of `STATUS.md`
  accordingly, and also "The output has no timing lines".
- **O4** (Step 8, l. 1042): "which are nondegenerate by (C1)" → "which are nondegenerate by (C1) and symmetry".
- **O5** (§8.3): one sentence listing the remaining binary64 steps with explicit margins (C.4), so that "every quantity that
  enters the proof is computed … in Arb" is literally accurate.

---

## Verdict
**PASS WITH FIXES.** Theorem 1.11 [computer-assisted] and Corollary 1.12 are correct.
- **4 required fixes:** R1, a one-sentence proof gap about zeros in the tubes, repaired by text only; R2–R3, exact versions of two
  floating-point checks, code plus one sentence each; R4, exact (C6) or the counting argument in Step 7.
- **5 optional suggestions** (O1–O5).

My independent exact and interval checks confirm every certified outcome and number. Question 12.5 and Conjecture 1.10 are still
stated as open. Build, metadata, credit, references, numbering and Figure 1(d) pass.

---

## Confirmation round (version 2, revision 1)

**Verdict: PASS.** All four required fixes are correctly applied. Every decisive comparison of the certification is now rigorous:
(C4), the (C5) marking and (C6) are decided in exact rational arithmetic, and the rest is in Arb or uses stated binary64 margins.
The other changes are correct and introduce no error or overclaim. The certification reruns to "RESULT: CERTIFIED", and the build
is clean.

- **What was checked.** Commit 547201d3, with md5 sums checked at the start; all match `REVISIONS.md` and `STATUS.md`:
  - `main.tex` dfc8bf41a9472a4df3626cd78c689622 (1193 lines);
  - `main.pdf` 966be0d2b9fb36ac6de09de354789859 (33 pp.);
  - `code/cert_theta.txt` a2d4c7905e9a4dc506a61ec79bd15d46;
  - `cert_theta.py` a0978b2b…, `cert_theta_W.py` 742a10db…, `ballg.py` a3f381d6… and `g125_coeffs.txt` 0dda6dd7… (the last two
    unchanged).
- **Sources read.** `REVISIONS.md`, section "Version 2, revision 1", and the diffs of `main.tex` and `code/` against 9ef40f45, both
  text only. Of the other audit I read only what `REVISIONS.md` quotes.
- **Scratch files.** All new scratch files are in `/tmp/a2v2r1code`, so no file other than this one was edited.

### 1. The required fixes R1–R4
- **What changed in `main.tex`.** I compared the old and new files word by word: exactly the 11 lines listed in `REVISIONS.md`
  changed (918, 921, 951, 955, 957, 959, 994, 998, 1014, 1026, 1042). The code diffs are exactly those quoted there.
- **R1 (Lemma 8.7 and Step 1).** Lines 994, 998 and 1014 carry my text verbatim, and the proof is correct:
  - U is continuous with values in [−∞, ∞), so P_i ∩ {U ≥ U(γ(0))} is compact and zero-free;
  - the limit-set fact of §2.1 then applies.

  No other step uses zero-free tubes. The remaining "no zero" claims of §8 concern certified disks and cones, Step 4 (via Step 3) and
  the compact sets in Step 7.
- **R2 ((C4), exact).** `seg_dist2` is the exact squared distance in `Fraction`, and a polygon fails if `inside_convex` holds or
  d² ≤ `Fraction(1, 10**12)`. The test is sound because `inside_convex` is an exact strict-interior test, and `convex_ccw` certifies
  P₁ (l. 347) and every piece (l. 402) exactly. The printed minima 0.012750 (s₁) and 0.042500 (t₁, t₂) equal my exact values. Line
  955 is correct: p ∈ Q_p and |p − p̃| ≤ √2ρ₀ < 10⁻⁶.
- **R3 ((C5) marking, exact).** The boxes are exact `Fraction`s, and δ = 10⁻⁹ is now added to every piece, including the disks.
  The indices are i0 = ⌈(x_min − δ − X0)·64⌉ − 1 and i1 = ⌊(x_max + δ − X0)·64⌋, which is my rule for closed squares. The frame
  condition is a `check`. Line 957 is correct.
- **R4 ((C6), exact).** The other audit's rectangle test was used instead of my options (a) or (b). It is valid:
  - the rectangle [Re ã ± ρ₀] × [0, Im ã + 2ρ₀] contains the segment, since |a − ã| ≤ ρ₀ with the same binary64 ρ₀ as the
    certified zero disk;
  - it tests every piece of E_{s₁,v} ∪ E_{s₁,m}: the cone disks with the binary64 centre and radius that define D_{s,p}, P₁, the
    tube pieces, D_v and D_m;
  - each test is a sound separation test in `Fraction`: the closed disk against the closed rectangle by exact distance; the convex
    polygons by bounding box or by an edge line with all four corners strictly outside.

  My strip test of version 2 still passes on the same objects (gap 0.9541). Line 959 is correct.
- **Comparison with my own exact rechecks.**
  - I reran `code/cert_theta.py` unchanged in-process with the harness of `code_audit2_v2/dump_objects.py`, which wrote to `/tmp`
    (78 s, CERTIFIED).
  - I then reran my `code_audit2_v2/exact_checks.py` on the revision-1 objects. Its output is **identical** to
    `code_audit2_v2/exact_checks.txt`. That covers (C4) distances 0.012750 / 0.042500, ≥ 0.6897 to the zeros; marking 4168
    "identical to the code's marking: True", now the exact marking; own flood fill |W| = 41,024 identical; W⁺ ∖ W the same 4
    squares; (C6) strip test true.
  - The centres, zeros, trap radii, cones, P₁, all tube pieces, and the `mark`, `W` and `EXTRA` arrays are identical to the
    version-2 dump.
- **Negative controls** (`/tmp/a2v2r1code/unit_r1.py`, run on the functions extracted verbatim from the revised code):
  - `bbox_mark` agrees with a brute-force closed-square rule on 4000 boxes whose edges lie within 2⁻⁵⁸ of a grid line ± 10⁻⁹, and the
    frame check fires when an enlarged box touches the first interior grid line;
  - `seg_dist2` agrees with an exact minimisation on 3000 random segments;
  - `disk_misses_rect` and `poly_misses_rect` give the right answer in tangent and touching cases, in both orientations, and in 4000
    random convex quadrilaterals checked against an exact separating-axis test (no unsound and no incomplete answer).
- **§8.3, l. 921.** It now lists every exact decision and the remaining binary64 steps with their margins: exit faces with margin
  3ρ₀ − √2ρ₀, order relations, and covering radii. It also adds my sentence on decimal constants. I checked the exit-face check in
  the code (l. 345–347): four binary64 corners at α = A ± 3ρ₀, β = ±(κA + 3ρ₀), tested exactly in the interior of P₁. "So every
  check of the certification is rigorous" is justified.

  One wording nit, not required: "Every quantity that depends on g is computed … in Arb" also covers the binary64 parameters μ, e, Y
  and y. These are floating-point proposals that enter only as exact parameters of inequalities checked in Arb, and §8.3 says so for
  Y and y. "Every bound on a quantity that depends on g" would be literal.

### 2. Other changes
- **l. 918.** "at distance about 0.3 to 0.4 from s₁ and s̄₁" is correct: the centres of the 4 squares lie 0.303 and 0.401 from the
  nearer of s₁, s̄₁, and about 2.65 from m. Not using my O3 wording is right, since distinct gradient curves do not meet.
- **l. 951.** "b is real" by the symmetry argument is correct.
- **l. 1026.** Correct: by (C1), v < t₂, so the open edge (m, v) misses f̄₂ ∩ ℝ = {t₂} and the other closed edges of Step 1.
- **l. 1042.** "(C1) and symmetry" is correct.
- **Statements unchanged.** No theorem, proposition, corollary or number changed. Lemma 8.7 now has a weaker hypothesis.
- **Not adopted.** O1 (wording of (C5)) and the R4 alternatives: the reasons given in `REVISIONS.md` are acceptable.
- **`STATUS.md`, part "Version 2".** Its changes are accurate. One nit, not required: it says that every run reproduces "time 10s"
  in l. 68, but my revision-1 rerun printed "time 11s". It is a wall-clock field.

### 3. Certification rerun
- **Run.** Copy of the four files in `/tmp/a2v2r1code`, run as `nice -n 10 timeout 900 python3 cert_theta.py`, single-threaded.
  Exit 0 after 73 s, with empty stderr; the output ends with `ALL FAILURES: []` and **`RESULT: CERTIFIED`**.
- **Comparison with `code/cert_theta.txt`.** Identical except the timing field in l. 68 ("time 11s" against "time 10s").
- **Comparison with the version-2 output.** Exactly the six lines listed in `REVISIONS.md` differ: the five (C4) lines, now
  "(exact)" with %.6f, and the (C6) line. Every certified bound and count is unchanged: 8480 segment checks, 4168 marked squares,
  |W| = 41,024, 4 extra squares, 20,604 evaluations.

### 4. Build, metadata, author line, acknowledgment
- **Build.** `main.tex` alone in `/tmp/a2v2r1build`, four `pdflatex` passes at nice 10, all with exit 0; reruns were requested only
  after passes 1–2.
- **Final log.** No warnings (the only hit is a package name), no undefined references or citations, no over- or underfull boxes,
  and no "??" in the text.
- **PDF.** 33 pages, and byte-identical to the committed `main.pdf` (581,342 bytes) after normalising `/CreationDate`, `/ModDate`
  and `/ID`.
- **Metadata.** Title unchanged; Author "Curated by Paata Ivanisvili"; Creator, Producer, Subject and Keywords empty; no XMP stream.
- **Author line and acknowledgment.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 49) and `pdfauthor` (l. 7) are
  unchanged. The acknowledgment (l. 1085) is unchanged and is still the only mention of software tools; the certification names only
  open-source numerical libraries.
- **Name scan.** Of `main.tex` and `code/`: no other hits than the version-2 false positives, and no e-mail addresses.

**Confirmation verdict: PASS.**
