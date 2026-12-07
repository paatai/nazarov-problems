# Paper audit 1 — paper/skeleton-topology

Auditor: PAPER AUDITOR 1 (independent; `AUDIT_paper_2.md` was not opened).
Audited version: `main.tex` md5 11120c1960adbe76502c982479e2b253 (971 lines), `main.pdf` md5
f76aa724740349c7c589cdb956309b3a (25 pp.). Both files were unchanged during the audit (re-checked at 06:37 UTC).

**Status: COMPLETE** (2026-12-07, 06:06–06:45 UTC).

## Summary

The paper proves: (Theorem 1.4) almost surely the skeleton K is a connected, locally finite plane multigraph whose
faces are exactly the basins, all bounded; K has an isthmus exactly when U has a loop saddle; a vertex of degree one
forces a loop saddle with a zero-free bulb; a vertex carrying a loop has degree at least 4 unless it is incident to an
isthmus. (Theorem 1.5) Every admissible
configuration realised in a structurally stable way by an entire function occurs with positive probability.
(Theorem 1.6) Wheels, the monogon and all finite patches of the square, hexagonal and triangular tilings occur (the
triangular case is computer-assisted). (§7, Theorem 1.8) A hot-spot property: zero-free bulbs are not convex.
(§8, Proposition 1.9) A gap-counting inequality excluding the configuration Θ under an affirmative answer to
[Iva1, Question 12.4]. §9 gives numerics and §10 open problems. The paper says clearly, three times, that Question 12.5
of NSV07 remains open.

I checked the whole mathematical content line by line, reran both certificates, verified all quotations, locators and
references against the stored sources, and rebuilt the PDF. **I found no error that affects any stated theorem,
proposition or corollary.** I found eight local defects, all with short fixes (R1–R8):
- a false intermediate sentence in the proof of Proposition 3.3 (R1);
- a remark that fails in a degenerate case (R2);
- a notation clash (R3) and an unused constant (R4) in §5;
- a perturbation estimate in Lemma 5.2(c) applied outside the set where it holds (R5);
- a missing condition for identifying the unbounded face in the proof of Theorem 1.5 (R6);
- a concavity claim made on a domain where the defining series diverges (R7);
- a missing hypothesis in Lemma 6.7 (R8).

Beyond-the-list items (each derived independently before I read the paper's proof):
- item 1, Proposition 3.3 (= Theorem 1.8(a)): **VALID**;
- item 3, Proposition 7.4 and Corollary 7.5: **VALID**;
- item 4, Proposition 7.6 and Theorem 1.8(c): **VALID**.

The flagged consequence "vertices of every degree d ≥ 3 occur" is **VALID**. Rerunning the certificates gave output
identical to the committed `.txt` files. The quotations are verbatim with correct locators, and the attributions and
references are correct. The build is clean, and the committed PDF is current (a fresh build differs only in the
timestamp and the document ID derived from it). The metadata is correct and the writing rule is respected.

## FINAL VERDICT: **PASS WITH MINOR REVISIONS** (R1–R8 below)

## Detailed checks

### 1. Mathematics (line by line)

- **§1 statements vs. proofs.** Theorems 1.4, 1.5, 1.6, 1.8, Proposition 1.9, the conjecture and the questions say
  exactly what is proved later (no overclaiming; the triangular case is marked computer-assisted at l. 54 and l. 143).
- **§2.** Formula (2.1) (∇U_g = conj(L) − z, Hessian entries, eigenvalues −1 ± |w|), the gradient-curve facts, the set
  𝒫₀, Definition 2.1 of 𝒫₁ and Lemma 2.2 (via [NSV07, Theorem 1.4] and Borel–Cantelli, as in the proof of
  [Iva1, Proposition 4.1]) are correct. Facts (F1)–(F5) agree with the cited statements of [Iva1] (see §3 below).
  Plane-topology facts (P1)–(P4) and Lemma 2.3 (an edge is a cut edge iff the same face lies on both sides) are
  correct.
- **§3, structure of K.** The following are correct:
  - Theorem 1.4(a): K is closed, connected, locally finite, with no isolated vertices; its faces are exactly the
    basins, each bounded and a topological disk whose boundary is the union of the closed edges ē_s with n(s,a) ≥ 1.
  - Lemma 3.1, and Lemma 3.2 (bulb: invariance, J_s ∩ K = {s}, connectedness of K ∩ Ω̄).
  - Theorem 1.4(b): isthmus ⇔ loop saddle ⇔ both sides of e_s in one face.
  - Theorem 1.4(c): degree one ⇒ loop saddle, K ∩ Ω̄ = σ ∪ {s, m}, zero-free bulb.
  - Theorem 1.4(d): a vertex carrying a loop has degree ≥ 4 or is incident to an isthmus.

  Proposition 3.3 is correct; see D1 and R1.
- **§4, patches.** Definitions (T1), (T2), Lemma 4.1 (an interior vertex of an admissible patch has the same degree in
  K) and Lemma 4.2 are correct. Remark 4.3: see R2.
- **§5, soft realisation.** Lemma 5.1, the ordered choice of constants (Steps 1–7), the Gronwall estimate (5.1),
  Lemma 5.2 (a), (b), Lemma 5.3 (basin control), Corollary 5.4 and the proof of Theorem 1.5 (rotation systems,
  Schoenflies, connectors, marked faces) are correct in substance. Precision defects: R3, R4, R5, R6.
- **§6, explicit configurations.**
  - Lemma 6.1 (symmetry) is correct. Lemma 6.2 (triangle lemma) is correct; see O1.
  - Proposition 6.3 (wheel, perturbation of z^N − 1, N ≥ 4) was recomputed: h, t₁ < 1 < √(N−2) < t₂ < √N < t₃,
    t₃² ∈ (N, N+1), the values of |w| and the critical values.
  - Proposition 6.4 (monogon; the function z e^z of [Iva1, Proposition 8.9]) is correct.
  - Propositions 6.5 and 6.6 (theta models, square and hexagonal) were recomputed. The bracket lower bounds are
    0.07941 − 0.01597 > 0 and 0.18646 − 0.00589 > 0, and w(e) ≤ 1 − π and w(e) ≈ −1.6259 respectively, as stated;
    for the concavity claim see R7.
  - Lemma 6.7: η_Λ(λ) = (π/A) λ̄ follows from the Legendre relation, and the periodicity of U_f from kπ = A and
    Σ p_j = 0; see R8.
  - Proposition 6.8 (computer-assisted): see §2 below.
  - The proof of Theorem 1.6 is correct.
- **Flagged consequence (l. 54, l. 143): "for every d ≥ 3 vertices of degree d occur with positive probability".**
  For d ≥ 4, the centre of the wheel patch of Proposition 6.3 (N = d) is an interior vertex with all faces marked,
  so by Lemma 4.1 it has degree d in K. For d = 3, use an interior vertex of a patch of the hexagonal tiling
  (Proposition 6.6 with Theorem 1.5 and Lemma 4.1). Faces bounded by 1, 3, 4 and 6 edges come from the monogon, the
  wheels or the triangular tiling, the square tiling and the hexagonal tiling. **VALID.**
- **§7.** Definition 7.1 (class 𝒟, property (H)), Lemma 7.2 (Poincaré linearisation of |z − a₀|²X at a₀, angle θ,
  Green's formula |Ω| = θ/2, existence of a critical point in Ω), Theorem 1.8(b), Remark 7.3 (disk example: the
  critical points are −a₀ and 2a₀, as stated), Proposition 7.4, Corollary 7.5, Proposition 7.6 and Theorem 1.8(c)
  are correct; see D2 and D3.
- **§8.**
  - Lemma 8.1: (a) by the sup-of-exit-times argument; (b) the gap G(e) is bounded by the two distinct sectors of
    B(a_out) adjacent to the darts of e; (c) the nesting int C(e′) ⊂ int C(e) gives a contradiction.
  - Lemma 8.2 (ℓ(m) ≤ deg(m) − M(m)).
  - Proof of Proposition 1.9: no loop at v; all three edges go from v to one vertex m; Euler's formula gives three
    faces Φ, Φ′, Ψ of Θ₀; G₀ = {d₁′, d₂′, d₃′} is an extra gap of Φ₃ at m; hence ℓ(m) ≤ deg(m) − M(m) − 1. This holds
    for either cyclic order of the darts at m.
  - The configuration Θ: 4 vertices, 6 edges, 3 bounded faces by Euler, admissible, no cut edge.

  All of the above was checked line by line and is correct.
- **§9.** Every number was recomputed from `code/numerics/*.txt`:
  - (i) 6437 maxima and 441 loop vertices with degrees 9–25; 264/6437 = 4.10%; 441 · 0.0410 = 18.1.
  - (ii) 12,796 maxima with 1008 loops, and 12,796 + 12,938 = 25,734.
  - (iii) 509 + 2509 = 3018 vertices of degree 3, split 478 + 2333 = 2811 and 31 + 176 = 207, with 0 having two or
    three two-edge faces. p = 207/9054 = 0.02286; 3018 (3p²(1−p) + p³) = 4.66; (1 − 0.001544)^3018 = 0.0094; the
    fraction of two-edge faces among all basins is (14706 + 73740)/(38390 + 191927) = 0.384.
  - The quoted [Iva1, §11] figures (8000 samples, 2,506,802 saddles, the bound 1.2·10⁻⁶ by the rule of three,
    383,906 maxima, 12,938 maxima) agree with [Iva1].
- **§10** is consistent with the body (Question 12.5 open; Θ, degree two, general realisation, the sphere).

### 2. Computer-assisted certificates

- **Rerun.** I copied `code/` to `/tmp/skel_paper_audit1/` and ran `constants.py`, `cert_tilings.py` and
  `cert_triangular_theta.py` (python-flint 0.9.0, one core, one thread). All three outputs are identical to the
  committed `.txt` files apart from timing. For example, for the triangular model: zero disc 10 > 6.4004; uniqueness
  0.37767 < 1 and 0.86314 < 2.2519; 106 enclosure, 320 mean-value and 118 outside boxes, depth 6;
  w(0) = −1.6259637 + 2.8162518 i, |w(0)| = 3.2519275 > 3.25. The theta certificate gives margins (V2) 0.7612,
  (V3) 1.073, (V4) 5.0778 > 1.6751, and (V1) uses 10457 boxes. The numbers quoted in Proposition 6.8
  (l. 658–675: 0.1, 0.3, 10457, w(0), 3.25) match.
- **Rigour.**
  - Ball arithmetic at 96 bits throughout. θ₁, ζ and ℘ are evaluated by the library's rigorous routines, which
    include truncation bounds, so no hand-written tail bounds are needed.
  - Boxes are converted to balls with outward-inflated radii.
  - The circle covers enclose every arc with a sagitta pad; the wrap-around gap 2π − 2·`math.pi` ≈ 2.4·10⁻¹⁶ is
    covered (I checked that the first-arc enclosure reaches −9.6·10⁻¹⁰ in sin).
  - Zero discs use the maximum principle on |u| = 0.3.
  - The uniqueness boxes use sup|w − w(v)| < |1 − |w(v)||, which gives at most one critical point and
    nondegeneracy.
  - The cover of T_δ uses either 0 ∉ G(box) or the mean-value test |G(c)| > (sup|w| + 1) · half-diagonal, which is
    valid because ‖D(conj L − z)‖ ≤ |w| + 1.
  - Theta certificate: (V2) with the maximum principle gives strict concavity; (V3) with the minimum principle gives
    injectivity of ∇U; (V4) excludes critical points in D(c, RC); (V1) covers the rest.
  - I verified the periodicity of the theta quotient (a′ = 3/2, a₀ = 1/2) and the formulas for L and w.
  - An independent Newton scan of T found only the critical points 0 and μ = −0.6733868 + 1.1663402 i, as certified.

  The only blemishes are cosmetic or float-rounding effects of order 10⁻¹² or less, against margins of at least
  0.76; see O4. **The certificates are rigorous for the purpose stated.**

### 3. Quotations and attribution

- **Question 12.5 (l. 72–74; locator at l. 76)** is verbatim against `data/src/P037/section12.tex` l. 84–93; the only differences are
  TeX markup (`{\em skeleton}`). In NSV07 the question environment shares the equation counter, numbered within
  sections. §12 has four earlier questions and no numbered display before l. 90, so the question is Question 12.5,
  in §12.4 "The skeleton topology". In the stored arXiv v3 PDF (54 pp., 5 Mar 2007), §12.4 begins on printed page 50
  and the question is on page 51, so "pages 50–51 of arXiv:math/0510654v3" is correct.
- **ICM 2010 twin (l. 76)** is verbatim against `data/src/P067/ICM2010-final.tex` l. 879–881. It sits in §2.2.3
  "Comments and questions", confirmed in the stored PDF text ("2.2.3. Comments and questions", sentence at line 674).
- **Attribution (l. 225–227).** The partition into basins is [NSV07, Theorem 1.2] (stored PDF: "Theorem 1.2
  (partition)"). The absence of long gradient curves is [NSV07, Theorem 1.4] ("long gradient curve", between
  Theorems 1.3 and 1.5). The §12.3 quotation "can be extracted from the analysis of perturbations of the polynomial
  z^n − 1" is verbatim (source l. 80–81, inside §12.3 "Statistics of the basins"), and the paraphrase (a lower bound
  for the tail of the number M of basins meeting at a maximum; M ≤ deg) is accurate. [NSV07, Question 12.6] (the
  sphere, l. 871) is correct.
- **Hatcher (l. 780).** In the published version (J. Spectr. Theory 15 (2025), 1367–1382) and in the arXiv version,
  Definition 1.4 is Neumann convexity and Proposition 1.5 is the no-interior-critical-point statement whose proof
  uses the Bessel function J₀. "A variant of the proof of [Hat25, Proposition 1.5] with V(p) − ½|z − p|² in place of
  a multiple of a Bessel function" is a fair description.
- **[Iva1] locators** were checked against `paper/gef-basins/main.pdf` (md5 de6f81a22ca78b736c2bc54276c3aedc):
  - (2.1)–(2.2), Lemmas 2.1(b),(c), 2.2, 2.3, Theorem 2.4 and §2.3 (basins homeomorphic to disks);
  - Proposition 4.1 = (F1); Lemma 7.1 = (F2); Lemma 7.4 = (F3); Lemma 7.5 and its proof (iii) = (F4);
    Lemmas 7.2, 7.3 = (F5);
  - Lemmas 8.3 (zero disk), 8.4 (maximum disk), 8.5 (derivative bounds); Proposition 8.9 (z e^z, a bridge);
    Lemma 10.1 (approximation with positive probability);
  - Remark 12.3, Questions 12.1 and 12.4, Theorem B;
  - the §11 counts (2,506,802 saddles; two double edges, each with a maximum of degree 2 between two nearly
    degenerate saddles; 12,938 maxima; 383,906 maxima; 8000 samples).

  All are correct. The terminology is translated correctly: an [Iva1] "bridge" is a loop of K (so "loops of K occur
  by [Iva1, Theorem B]" is right), and an [Iva1] "loop saddle" gives an isthmus of K, which [Iva1, Question 12.1]
  leaves open; the paper does not claim to settle it (l. 149).
- **[Iva2, Theorem 1]** (P(N₀ ≥ N) > 0 for all N ≥ 2) supports "basins with arbitrarily many neighbours" (l. 146).
- **Novelty** is stated as required: "As far as we can tell, the remaining results of this paper are new." (l. 227).
- **Openness.** The abstract (l. 54), l. 78 (emphasised) and l. 864 (emphasised) all say Question 12.5 remains open;
  nothing in the paper suggests otherwise.

### 4. References

- There are 30 entries (l. 877–971); every entry is cited and every citation has an entry (checked by script).
- Checked against a source, and correct:
  - [NSV07]: GAFA 17 (2007), no. 3, 887–935 (journal issue listing and the authors' institutional record);
  - [NS10]: ICM 2010 Vol. III, 1450–1484, New Delhi (arXiv journal reference and the proceedings table of
    contents);
  - [Hat25]: volume, year, pages and title (published version);
  - [Iva1] and [Iva2]: titles and the author line "Curated by Paata Ivanisvili" match the companion PDFs.
- The remaining entries (BB99, BW99, CS19, SW19, GW16, JM20 with erratum, Joh17, HS14, PWPK10, SSH06, ST04, Fle75,
  OS98, Pei73 and the books) agree with my knowledge of these standard references but were not re-checked against
  a source.
- The issue number "no. 3" of [Hat25] could not be confirmed from the sources I saw (O6).
- The references contain no technology-company, AI-lab or product names; publishers appear only as standard
  bibliographic data.
- The book locators (Diestel Lemma 4.2.2, Theorem 4.2.9; Hatcher Proposition 2B.1; Gilbarg–Trudinger Lemma 3.4;
  Arnold Ch. 5; Perko §2.7; Mohar–Thomassen §3.2; Gross–Tucker §3.2; DLMF 20.2.1, 20.2.5/6, 20.5.10, 23.2.6, 23.2.8,
  23.2.14, 23.2.17) were not re-read by me. They are the standard places, and the facts used from them are correct.

### 5. Build, metadata, writing rule

- I ran `pdflatex` three times in `/tmp/skel_paper_audit1/build`. Exit code 0 each time. `main.log` has no warnings,
  no overfull or underfull boxes, no undefined references or citations, and no rerun request. 25 pages.
- `pdfinfo`: Title correct; Author exactly "Curated by Paata Ivanisvili"; Creator and Producer empty. Source: l. 7
  (hypersetup), l. 8 (`\pdfsuppressptexinfo=-1`), l. 48 `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- **The committed `main.pdf` is current.** The `pdftotext` outputs are identical, and the binary differs only in
  CreationDate/ModDate and the trailer /ID (72 bytes in two regions).
- The last line before the bibliography (l. 875, under `\subsection*{Acknowledgments}`) is exactly the prescribed
  acknowledgment sentence, identical to the companion papers. A search of `main.tex`, the PDF text, `STATUS.md` and
  `code/` (including `numerics/`) finds no other mention of companies, AI labs or software agents.

## Derivations for STATUS items 1, 3, 4 (done before reading the paper's proofs)

Order of work: I read the definitions (§1.2, Definition 7.1), the preliminaries of §2 and the proof of Theorem 1.4(a)
(lines 1–310), and only the *statements* of Proposition 3.3 (l. 346–348), Lemma 7.2 (l. 696–704), Proposition 7.4
(l. 745–752), Corollary 7.5 (l. 760–766) and Proposition 7.6 (l. 776–778). The derivations below were written before
reading lines 311–355 and 706–797.

Standing notation: f ∈ 𝒫₁, s a loop saddle at a₀, J = δ₁ ∪ δ₂ ∪ {s, a₀}, Ω the bounded component of ℂ∖J.

### D1 (item 1, Proposition 3.3 = Theorem 1.8(a))

*Step 0 (invariance).* J is a union of two gradient curves, a saddle and a zero, so a gradient curve that meets Ω stays
in Ω on its whole interval of existence; its α- and ω-limits lie in Ω̄.

*Step 1 (J ∩ K = {s}).* The δⱼ are descending separatrices; they contain no critical point and are disjoint from every
ascending separatrix (equality would be a saddle–saddle connection, excluded in 𝒫₀). a₀ is a zero, not in K.

*Step 2 (the half edge).* Near s, J is the unstable manifold δ₁ ∪ {s} ∪ δ₂ (a smooth arc), and the stable manifold
σ₁ ∪ {s} ∪ σ₂ crosses it transversally, so by (P2) exactly one ascending separatrix, σ say, enters Ω. By Step 0 it stays
in Ω backwards in time, and it starts at a local maximum m ∈ Ω̄∖J = Ω (F1). The other one lies in ℂ∖Ω̄.

*Step 3 (the graph G = K ∩ Ω̄).* An edge e_{s'} meets Ω iff s' ∈ Ω (then the whole closed edge lies in Ω by Step 0) or
s' = s (then only σ ∪ {s, m}). Since Ω is bounded, Lemma 3.1 gives finitely many such edges and vertices. So G, with
vertex set (𝓜_f ∩ Ω) ∪ {s}, is a finite plane multigraph in which s has degree 1. For a vertex v ∈ Ω every ascending
separatrix starting at v stays in Ω and ends at a saddle of Ω or at s, so deg_G(v) = deg_K(v).

*Step 4 (faces of G).* (i) For a zero b ∈ Ω, B(b) is connected and disjoint from J (J∖{s} ⊂ B(a₀), s lies in no
basin), so B(b) ⊂ Ω; ∂B(b) ⊂ K ∩ Ω̄ = G; hence B(b) is a bounded face of G. (ii) W := B(a₀) ∩ Ω is connected: by
[Iva1, Lemma 2.2] the tails of δ₁, δ₂ in a small disk D(a₀,δ) are two cross-cut halves meeting only at a₀, so
D(a₀,δ) ∩ Ω is connected and contained in W, and every point of W flows inside Ω into it. (iii) E := (ℂ∖Ω̄) ∪ (J∖{s}) ∪ W
is open (each y ∈ J∖{s} has a disk neighbourhood in B(a₀) whose part in Ω lies in W), connected, disjoint from G, and
∂E ⊂ G (ℂ∖E = G ∪ ⋃_{b∈Ω} B(b), and the B(b) are open). So E is the unbounded face. Since ℂ∖G = E ⊔ ⨆_{b∈Ω} B(b), the
faces of G are exactly E and the basins of the zeros in Ω.

*Step 5 (conclusion).* By (P4) a finite plane multigraph has a cycle iff it has at least two faces (⇐: (P4); ⇒: the
interior of a cycle is not contained in the nowhere dense set G, and the points of it off G lie in a bounded face).
Hence Ω contains a zero ⇔ G has a cycle. Cycles of G avoid s (degree 1), so they are the cycles of K contained in Ω̄.
If Ω contains no zero, G is a finite forest; the tree containing s has a leaf v ≠ s; v ∈ Ω and deg_K(v) = deg_G(v) = 1.
The last sentence of Proposition 3.3 follows with Theorem 1.4(c).

*Comparison with the paper (l. 350–354).* The paper's H is my G. The paper uses the connectedness of K ∩ Ω̄
(Lemma 3.2(ii), which I checked) and proves the two implications directly. A zero b gives a bounded face B(b) of the
plane graph ∂B(b) ⊂ K ∩ Ω̄, hence a cycle by (P4). A cycle Z ⊂ Ω has its interior in Ω, and that interior meets a basin
B(b) ⊂ int Z, so b ∈ Ω. My route classifies all faces of G instead. Both are correct; the paper's is shorter. One
sentence of the paper is false as written (l. 353: "every edge of K at m ∈ Ω lies in Ω̄" fails for the edge e_s at
m_in), but its conclusion deg(m) = deg_H(m) is true for the reason in my Step 3; see R1.

**Verdict, item 1 (Proposition 3.3 / Theorem 1.8(a)): VALID** (wording fix R1).

### D2 (item 3, Proposition 7.4 and Corollary 7.5)

*Identity.* For real C² V and holomorphic q, ⟨q, ∇V⟩ = Re(q · conj(∇V)) = Re(q · 2∂_zV) = Re(qG). If ΔV = −2 then
∂_{z̄}G = ½ΔV = −1 and ΔΠ_q = 4 Re ∂_z(q ∂_{z̄}G) = −4 Re q′. For V = U, G = L − z̄ = 1/(z−a₀) + h, h smooth near a₀.

*Boundary values.* On δⱼ, ∇U is tangent to δⱼ and points away from a₀, so ∇U(y) = −|∇U(y)| v(y) and
Π_q(y) = −|∇U(y)|⟨q(y), v(y)⟩ ≥ 0 by (2); Π_q(s) = 0. Π_q is continuous on Ω̄∖{a₀} and superharmonic in Ω by (1).

*Case q(a₀) ≠ 0.* Π_q = ⟨q(a₀), e⟩/|z−a₀| + O(1) with e = (z−a₀)/|z−a₀|. The directions e of points of Ω near a₀ tend
to the closed sector of directions of Ω at a₀ (Lemma 7.2(a)), and ⟨q(a₀), ·⟩ ≥ c > 0 near that compact set by (3);
so Π_q → +∞ at a₀. Then {Π_q ≤ −ε} ∩ Ω̄ is a compact subset of Ω, so a negative infimum would be an interior minimum;
the strong minimum principle gives Π_q > 0 in Ω (Π_q is not constant).

*Case q(a₀) = 0.* qG = q/(z−a₀) + qh extends continuously to a₀ with value q′(a₀), and Re q′(a₀) ≥ 0 by (1) and
continuity. So min_{Ω̄} Π_q ≥ 0 unless attained inside; in all cases Π_q ≥ 0 in Ω, and either Π_q > 0 in Ω or Π_q ≡ 0.

*Contradiction.* Ω contains a critical point p of U (Proposition 3.3 / Lemma 7.2(d)), and Π_q(p) = 0. So Π_q ≡ 0, which
is impossible in the first case; in the second case Re q′ ≡ 0, so q(z) = iβ(z − a₀) with β ≠ 0 (q ≢ 0). Then ∇U is radial
about a₀ on Ω̄∖{a₀}, so δ₁ and δ₂ are radial segments from a₀, both ending at s, hence both equal to [a₀, s]: impossible.

*Corollary 7.5.* (a) q = z − c: Re q′ = 1, q(a₀) = a₀ − c satisfies (3), and (d/dt)|γ − c|² = 2⟨γ − c, γ′⟩ with γ′ a positive
multiple of v, so "|z−c| nonincreasing along δⱼ towards a₀" ⇔ (2) on δⱼ. (b) q ≡ d likewise.

*Comparison with the paper (l. 754–758, 768–771).* The paper handles the singularity at a₀ uniformly with
Π_q − ε log(|z − a₀|/R) instead of my case split, and applies the strong minimum principle to get Π_q > 0 or
Π_q ≡ 0. The critical point of Lemma 7.2(d) forces Π_q ≡ 0. For the endgame, the paper extends Π_q ≡ 0 to ℂ∖𝒵_f by
real-analyticity and uses invariance of U under the rigid motions generated by q (Re q′ ≡ 0). The discrete zero set
is invariant, so the motion is a rotation about a₀, and the critical point p would lie on a circle of critical
points, contradicting nondegeneracy. My endgame (both δⱼ would equal the radial segment [a₀, s]) is different; both
are correct. The proof of Corollary 7.5 is correct, and so is the remark at l. 771 (the case θ ≥ π).

**Verdict, item 3 (Proposition 7.4 and Corollary 7.5): VALID.**

### D3 (item 4, Proposition 7.6 and Theorem 1.8(c))

*Set-up.* W := V − V(p) + ½|z − p|² is harmonic in D, W(p) = 0, ∇W(p) = 0, W → −∞ at a₀ (so W ≢ 0), W ∈ C¹(D̄∖{a₀}),
and on ∂D∖{a₀}: ∂_nW = ∂_nV + ⟨y − p, n(y)⟩ = ⟨y − p, n(y)⟩. Assume, for contradiction, ⟨y − p, n(y)⟩ ≥ 0 on ∂D∖{a₀}.

*Step 1 (local picture at p).* W = Re h, h(z) = c(z−p)^k(1 + O(z−p)), c ≠ 0, k ≥ 2; so near p, {W > 0} and {W < 0}
consist of k ≥ 2 sectors each, alternating.

*Step 2 (negative nodal domains reach a₀; Hopf).* Let N be a component of {W < 0} with a₀ ∉ N̄. min_{N̄} W < 0 is
attained at some y. Not in N (W nonconstant), not on ∂N ∩ D (W = 0 there), so y ∈ ∂D∖{a₀}; for small r, D ∩ B(y, r) is
connected, has W < 0 and meets N, so it lies in N and W > W(y) there. Hopf's lemma [GT, Lemma 3.4] (interior ball:
∂D∖{a₀} is C^∞) gives ∂_nW(y) < 0, contradicting ∂_nW ≥ 0.

*Step 3 (only one negative nodal domain).* For small ε, D ∩ D(a₀, ε) is connected (class 𝒟) and W < 0 on it, so it
lies in one component N₀ of {W < 0}; by Step 2 every component of {W < 0} meets it, so {W < 0} = N₀ is connected.

*Step 4 (contradiction).* Two distinct negative sectors at p lie in N₀; joining short rays from p in them by an arc in N₀
(cut at the last/first hitting points) gives a Jordan curve C ⊂ N₀ ∪ {p} ⊂ D. Both local sides of C at p contain a
positive sector (alternation), so one positive sector lies in int C. Its positive nodal domain P is disjoint from C,
hence P ⊂ int C ⊂ D (ℂ∖D is connected, unbounded and disjoint from C). So P̄ ⊂ D, W = 0 on ∂P and W > 0 in P,
contradicting the maximum principle.

*Consequences.* If D were star-shaped w.r.t. p and ⟨y − p, n(y)⟩ < 0, then y + t(y − p) ∈ D for small t > 0 and y lies on
the segment from p to that point, so y ∈ D: impossible. A convex D is star-shaped w.r.t. every point. For Theorem 1.8(c):
Lemma 7.2 puts (Ω, a₀) in 𝒟 with V = U (∂Ω∖{a₀} = δ₁ ∪ {s} ∪ δ₂ is the C^∞ unstable manifold; ∂_nU = 0 since ∇U is
tangent to δⱼ and vanishes at s); Ω contains a critical point (Proposition 3.3), so Ω is not star-shaped w.r.t. any
critical point and not convex. The distance statement is Corollary 7.5(a) with c = a₀.

Sanity check of the hypotheses: for the disk D of radius 1/√2 with a₀ = 1/√2 one has V = log|z − a₀| − |z|²/2 exactly
(on |z| = |a₀| = R, ∂_r log|z − a₀| = 1/(2R) = R), and its only critical point in D̄ is −a₀ ∈ ∂D: consistent with
Proposition 7.6 (no interior critical point for a convex pair); the area identity |D| = θ/2 = π/2 is forced.

*Comparison with the paper (l. 780–796).* The paper uses the same function, (V(p) − ½|z − p|²) − V up to sign, and
the same three ingredients: alternating sectors at p, Hopf's lemma, and a Jordan curve through p. It arranges them
differently. Step 1: assuming the inequality, a Jordan curve in the negative nodal domain N₀ that reaches a₀,
together with (P2), shows that some negative sector at p lies in a nodal domain N ≠ N₀. Step 2: Hopf's lemma at the
minimum of the function on N̄ gives a boundary point y with ⟨y − p, n(y)⟩ < 0. My route proves the Hopf step first
(every negative nodal domain reaches a₀), then uses connectedness of D near a₀ to get a single negative nodal domain,
and closes with the maximum principle on a trapped positive nodal domain. Both are correct. The deduction of
Theorem 1.8(c) (l. 794–796) is correct: (Ω, a₀) ∈ 𝒟 with V = U by Lemma 7.2, a critical point in Ω by Lemma 7.2(d),
and the distance statement from Corollary 7.5(a). The attribution to [Hat25] is appropriate (§3 above).

**Verdict, item 4 (Proposition 7.6 / Theorem 1.8(c)): VALID.**

I also checked STATUS items 2 (Lemma 7.2 / Theorem 1.8(b)) and 5 (Lemmas 8.1, 8.2 / Proposition 1.9) line by line,
without independent derivations; both are correct (§1 above).

## Required changes

All are local; none changes a statement of a theorem, proposition or corollary.

- **R1 (l. 353, proof of Proposition 3.3).** The sentence "Every edge of $K$ at $m\in\Omega$ lies in $\overline\Omega$,
  since $J_s\cap K=\{s\}$, so $\deg(m)=\deg_H(m)=1$." is false when the leaf m is m_in: the half σ_out of the edge e_s
  lies outside Ω̄. Replace it by: "Every ascending separatrix that starts at $m\in\Omega$ lies in $\Omega$, because
  $\Omega$ is invariant; it belongs either to an edge of $K$ contained in $\Omega$ or, if it is $\sigma_{\rm in}$, to the
  edge $\sigma_{\rm in}\cup\{s\}$ of $H$. Hence $\deg(m)=\deg_H(m)=1$."
- **R2 (l. 377, Remark 4.3).**
  - Problem: if Γ₀ has an isolated vertex (e.g. Γ₀ is a single point), then no "finite subgraph of K (a finite union
    of closed edges, with the vertices on it)" is equivalent to Γ₀, whatever the plane graph. So the hypothesis holds
    vacuously, but the conclusion fails: an occurrence of the enlarged patch Γ does not produce a subgraph of K of
    that kind equivalent to Γ₀.
  - Fix: after "one may ask for a finite plane multigraph $\Gamma_0$" insert "without isolated vertices".
    Alternatively, change the parenthesis to "(a finite union of closed edges and of vertices)"; with either change
    the argument of the remark is correct as written.
- **R3 (notation X_g, Theorem 1.5 and §5).**
  - Problem: X_g denotes two different objects, and l. 385 uses both meanings in consecutive sentences.
    - The set ⋃_{a∈F} closure(B_g(a)): l. 124, 128, 382, 385 (second occurrence, "X_g contains no zero"), 391, 415
      (twice), 456, 465, 471, 473.
    - The vector field −∇U_g: l. 385 (first occurrence), 408 (twice, including X_f), 410, 423, 426, 430, 433, 439;
      X_f at l. 445, 447.
  - Fix: rename the set, e.g. to $\mathcal X_g$ (currently unused), at the listed set occurrences. Keep X_g, X_f for
    the fields, which matches X = −∇U_g in §2 (l. 239).
- **R4 (l. 442).** ν₂ is never used. Replace the sentence by "Finally, the constant $\nu_1$ in the proof of
  Theorem~\ref{thm:soft} below is chosen, and then $\eps$."
- **R5 (Lemma 5.2(c), l. 456, and its proof, l. 461).**
  - Problem: the proof applies (5.1) along the g-orbit of p_{s,j} up to y_{s,j}. But (5.1) holds only "as long as
    both orbits stay in N′" (l. 412), and N′ ⊂ N_η, the closed 2η-neighbourhood of X_g, while
    dist(y_{s,j}, X_g) > 3η (l. 415). So "passes within η of y_{s,j}" is not justified.
  - Part (c) is used only at l. 481, to conclude that δ_j(s(f)) leaves U_η, so a weaker distance suffices.
  - Fix, at l. 456: replace "at distance more than $2\eta$ from $X_g$" by "at distance more than $\eta$ from $X_g$".
  - Fix, at l. 461: replace "in case~(c) it passes within $\eta$ of $y_{s,j}$" by: "in case~(c) let $y'_{s,j}$ be the
    first point of $\delta_j(s)$ after $p_{s,j}$ at distance $3\eta/2$ from $X_g$, which exists because
    $\dist(y_{s,j},X_g)>3\eta$. The arc of $\delta_j(s)$ from $p_{s,j}$ to $y'_{s,j}$ lies in $N_\eta$; it does not
    meet $\bigcup_{a\in F}D_a$, since $D_a$ traps gradient curves and $\delta_j(s)$ does not terminate in $F$. So it
    lies in $N'$, at positive distance from $\bigcup_{a\in F}D_a$. By \eqref{eq:gronwall}, for $f$ close to $g$ the
    forward $f$-orbit of $p$ stays in $N'$ and passes within $\eta/4$ of $y'_{s,j}$, hence through a point at distance
    more than $\eta$ from $X_g$."
  - With R3, write $\mathcal X_g$ for the set here.
  - Alternative fix: state (5.1) on the closed 4η-neighbourhood of X_g minus ⋃ int D_a, with η < 1/4 and the
    zero-free condition of Step 1 imposed on that neighbourhood.
- **R6 (l. 498 and l. 500, proof of Theorem 1.5).**
  - Problem: l. 500 asserts that p_∞ lies on the boundary of "the face that contains ∞", for Γ_g⁺ and for Γ_f⁺. The
    choice at l. 498 ("a point $p_\infty$ with $|p_\infty|>R$") does not ensure this, because the arcs
    λ₁, …, λ_k (and λ₀) are not confined to D(0,R) and may enclose p_∞.
  - Fix, at l. 498: replace "to a point $p_\infty$ with $|p_\infty|>R$" by "to a point $p_\infty$ with
    $|p_\infty|>R$ such that $|z|<|p_\infty|$ for all $z\in\Gamma'\cup\lambda_0\cup\dots\cup\lambda_k$ other than
    $p_\infty$". Such a λ₀ exists: run inside the unbounded component of the complement of
    Γ′ ∪ λ₁ ∪ ⋯ ∪ λ_k to its first point on a large circle, then go radially outward.
  - Fix, at l. 500: replace ", namely the face that contains $\infty$, and similarly for $\Gamma_f^+$." by "; since
    the ray $\{tp_\infty:t>1\}$ meets neither $\Gamma_g^+$ nor $\Gamma_f^+$ (recall that
    $\Gamma_f\subset\overline{U_\eta}\subset D(0,R)$ by Lemma~\ref{lem:basins}, and that the added arcs lie in the
    disks $D_m$), this is the face that contains $\infty$, and similarly for $\Gamma_f^+$."
- **R7 (l. 631, proof of Proposition 6.6).**
  - Problem: "The function $\varphi$ is strictly concave on $[0,\infty)$" is false as written. The series
    Σ d_n sinh(2nβ), with d_n ≍ p^n and p = e^{−π√3}, diverges for β ≥ π√3/2, so φ is not defined there.
  - Fix: replace it by "The series converges for $0\le\beta<\pi\sqrt3/2$, an interval containing $[0,b_0]$, and
    $\varphi$ is strictly concave there, since
    $\varphi''(\beta)=-2\tanh\beta\,\operatorname{sech}^2\beta-16\sum_{n\ge1}n^2d_n\sinh(2n\beta)<0$ for $\beta>0$".
    (b₀ = π/(2√3) ≈ 0.907 < π√3/2 ≈ 2.72.)
- **R8 (l. 642, Lemma 6.7).** The zeros of ∏_j σ_Λ(z − p_j) are simple only if the p_j are pairwise incongruent
  modulo Λ. Replace "if $p_1,\dots,p_k\in\C$ satisfy" by "if $p_1,\dots,p_k\in\C$ are pairwise incongruent modulo
  $\Lambda$ and satisfy". The only application (l. 656, with ±p) satisfies this.

## Optional suggestions

- **O1 (l. 532, Lemma 6.2).** "If in addition $e$ is a saddle" is automatic. e is a nondegenerate critical point at
  which the gradient curve (e,h) terminates, so by [Iva1, Lemma 2.1(c)] it is not a local maximum, hence it is a
  saddle. The hypothesis could be dropped or turned into a remark.
- **O2 (l. 570).** $\bar A$ denotes the mirror image of A, but bars elsewhere denote closures ($\bar e_s$, $\bar D$,
  $\overline\Omega$). Suggest $A^*=\{\bar z:z\in A\}$.
- **O3 (symbol reuse).** Not wrong, but giving each meaning its own symbol would help the reader:
  - θ: Jacobi θ₁ in §6, and the angle of Ω in Lemma 7.2(c) and Remark 7.3;
  - η: the neighbourhood radius in §5, V_η in (F3) and §8, and the quasi-period η_Λ in Lemma 6.7;
  - κ: the Gronwall constant in (5.1), and κ² = π√3/2 in §6;
  - A: the area of a fundamental domain (Lemma 6.7), a region in the proof of Proposition 6.3 (l. 570), and the
    closed sector of directions (Corollary 7.5).
- **O4 (certificates).**
  - (a) `cert_triangular_theta.py` prints "PASS (V4) bound for |L - 1/(z-c)| … (worst certified margin -3.256)". That
    line only records MH (its test always returns True); print it as information rather than as a PASS with a
    negative margin.
  - (b) Some quantities use `float(arb.upper())`, which rounds to nearest rather than outward: MH in (V4), the upper
    bounds in (V2), and the M1 selection key in `cert_tilings.py`. Also, the circles in `cert_triangular_theta.py`
    are centred at the float midpoints of M and c, while (V4) uses |C| and 1/RC. For a strictly outward-rounded
    certificate, keep ball values (or add a 10⁻¹² safety term) and use 1/(RC + |c − c′|).
  - These effects are at most about 10⁻¹², against margins of 0.76 (V2), 1.07 (V3) and 3.40 (V4), so the results
    stand.
- **O5 (l. 351).** "as in the proof of part~(c)" could read "as in the proof of Theorem~\ref{thm:structure}(c)".
- **O6 ([Hat25]).** Add the DOI 10.4171/JST/569. I confirmed volume 15, year 2025, pages 1367–1382 and the title,
  but not the issue number "no. 3".

## Re-review (round 1)

Re-reviewer: PAPER AUDITOR 1. **Status: COMPLETE** (2026-12-07, 07:05–07:25 UTC).

Version checked: `main.tex` md5 d61296e397c14a767cc92e4972ea05ec (971 lines), `main.pdf` md5
16e0ddf2c1b32644e2eeed12c7da96ab (25 pp.), as committed in e6c7750. Both files were unchanged during the re-review
(re-checked at 07:20 UTC). I compared them with the audited version (`main.tex` 11120c19…, `main.pdf` f76aa724…, commit
704be79). I read `REVISIONS.md` in full and the required and optional changes of `AUDIT_paper_2.md`, which I may now open.

Scope of the revision: a word-level diff of the two `main.tex` files changes exactly the lines 124, 128, 282, 351, 353,
377, 382, 385, 391, 408, 415, 442, 456, 461, 465, 471, 473, 498, 500, 570, 588, 631, 642, 656, 694, 787, 830 and 843.
Every one of them is listed in `REVISIONS.md`, and `REVISIONS.md` lists no change that the diff does not show. Since
round 1 only `main.tex`, `main.pdf` and `STATUS.md` changed, and `REVISIONS.md` was added; `code/` is unchanged.

**VERDICT: PASS.** All required changes of both audits are applied correctly, and the revision introduces no error and
no new mathematical claim. Two optional notes (N1, N2) follow at the end.

### 1. My required changes R1–R8

- **R1 (l. 353): applied verbatim, correct.** The new sentence uses the paper's convention that ascending separatrices
  start at local maxima (l. 81, and the definition of deg(m) at l. 84).
- **R2 (l. 377): applied, correct.** "without isolated vertices" removes the degenerate case. The rest of the remark
  is unchanged and correct.
- **R3 (together with audit 2's R6): applied, correct.**
  - The set is now $\mathcal B_g$ at l. 124, 128, 382, 385 (second occurrence), 391, 408 (first), 415 (five times,
    counting the new text), 456, 461 (twice, new text), 465, 471, 473 and 500.
  - Every remaining $X_g$ or $X_f$ (l. 385 first, 408, 410, 423, 426, 430, 433, 439, 445, 447, 461) is the vector field.
    No macro conflicts, and \mathcal B is used for nothing else.
  - Correction to my round-1 list: I counted the first $X_g$ at l. 408 ("Fix $R_0$ with $X_g\subset D(0,R_0)$") as a
    field occurrence. It is the set, and the revision correctly renamed it.
- **R4 (l. 442): applied, correct.** ν₂ is gone, and only ν₁ is announced.
- **R5 (l. 415 and l. 461, reconciled with audit 2's R3): applied, correct. I checked the argument line by line.**
  1. Step 1 now takes η ∈ (0, 1/4). It requires every δ_j(s) that does not terminate in F to contain a point at
     distance more than 4η from $\mathcal B_g$. This is possible: δ_j(s) ∩ $\mathcal B_g$ = ∅ by Lemma 5.1(iii), and
     there are finitely many pairs (s, j).
  2. The point y_{s,j} (the first point of δ_j(s) at distance exactly 4η) exists by continuity of the distance along
     δ_j(s), which starts at s ∈ $\mathcal B_g$.
  3. The arc from s to y_{s,j} lies in the closed 4η-neighbourhood of the compact set $\mathcal B_g\subset D(0,R_0)$,
     hence in D(0, R₀+1) because 4η < 1. It contains no zero of g, being a piece of a regular orbit of X_g.
  4. In the proof of Lemma 5.2(c), y_{s,j} lies beyond p_{s,j}: the arc from s to p_{s,j} lies in
     Q_s ⊂ Q̂_s ⊂ D(s, η) (Step 3, l. 426, 436), at distance less than η from $\mathcal B_g$. The new parenthesis
     says exactly this. So the forward g-orbit of p_{s,j} reaches y_{s,j} in finite time in case (c), and reaches a
     point z₁ ∈ int D_a ∖ {a} in finite time in case (b), since it terminates at a.
  5. The arc A from p_{s,j} to z₁ or to y_{s,j} is compact and avoids 𝒵_g. So it has a compact neighbourhood
     N″ ⊂ D(0, R₀+1) ∖ 𝒵_g, which depends only on g and on choices made before f. On N″, X_f → X_g in C¹ (l. 408), and
     X_g is Lipschitz.
  6. Apply (5.1) on N″ with the usual continuation argument: the f-orbit cannot leave N″ while the bound stays below
     dist(A, ℂ ∖ N″). Hence, for f close to g and p close to p_{s,j}, the forward f-orbit of p passes within any
     prescribed distance of the endpoint of A.
  7. In case (b) the f-orbit enters int D_a and terminates at a(f) by (Z). In case (c) it passes within η of y_{s,j},
     hence through a point at distance more than 4η − η = 3η > 2η from $\mathcal B_g$. This is what the unchanged
     statement of Lemma 5.2(c) (l. 456) asserts.
  8. Shrinking η to (0, 1/4) affects no other step: N_η and N′ ⊂ D(0, R₀+1/2), U_η, the disks of radius less than η,
     and Q̂_s ⊂ D(s, η) are all used only through their defining properties.

  The argument is complete, and ε still depends only on g and on the constants fixed before f.
- **R6 (l. 498 and l. 500; this is audit 2's R4 in its alternative form): applied, correct.**
  - l. 498 now chooses p_∞ with |z| < |p_∞| for every z ≠ p_∞ in Γ′ ∪ λ₀ ∪ … ∪ λ_k. The existence argument (run
    inside the unbounded component to the first point of a circle {|z| = R₁}, then radially outward) is correct.
  - At l. 500 the ray {t p_∞ : t > 1} has modulus greater than |p_∞| > R. It therefore misses
    Γ_g ⊂ $\mathcal B_g$ ⊂ D(0, R), Γ_f ⊂ Ū_η ⊂ D(0, R), the added arcs in the disks D_m ⊂ D(0, R), and the connectors
    λ₀, …, λ_k.
  - Hence the unique face at p_∞ is unbounded in Γ_g⁺, and likewise in Γ_f⁺; it is the face that contains ∞.
- **R7 (l. 631): applied, correct.** The formula uses tanh β / cosh²β, which equals my tanh β · sech²β.
  - The series converges exactly for 0 ≤ β < π√3/2, since d_n ~ pⁿ = e^{−π√3 n} and sinh(2nβ) ~ e^{2nβ}/2.
  - The interval contains [0, b₀] (b₀ ≈ 0.907 < 2.72).
  - Both terms of φ″ are negative for β > 0, because d_n = pⁿ/(1 − (−p)ⁿ) > 0.
- **R8 (l. 642 and l. 656): applied, correct, and every application satisfies the new hypothesis.**
  - In the paper, Lemma 6.7 is invoked only at l. 656: the triangular model, with k = 2, zeros ±p, p = c(1+τ)/6 and
    A = 2π = kπ. The new sentence there checks the hypothesis: 2p = c(1+τ)/3 ∉ Λ = c(ℤ+τℤ), because 1/3 ∉ ℤ.
  - `code/cert_tilings.py` also relies on the lemma. Its square and hexagonal models have one zero per cell
    (k = 1, A = π), where the hypothesis is empty. Its triangular model uses ±c(1+τ)/6, as in the paper.

### 2. Audit 2's required changes as applied

- **R1 (l. 694): correct.** Definition 7.1 (l. 687) makes Ψ a C¹ diffeomorphism with DΨ(a₀) = I, so
  DΨ(z) = I + o(1) as z → a₀.
  - The t-derivative of arg Ψ(a₀ + εe^{it}) is 1 + o(1), uniformly in t. The total increase is a multiple of 2π equal
    to 2π + o(1), hence exactly 2π. So every ray from 0 is met exactly once, and Ψ(D(a₀, ε)) is star-shaped with
    respect to 0.
  - This yields the three claims of the remark:
    - the parameters t with argument in A form one interval of length θ/(1 + o(1)), which gives the arc of length
      (θ + o(1))ε;
    - Ψ(D ∩ D(a₀, ε)) = Σ(A) ∩ Ψ(D(a₀, ε)) is a union of radial segments over the connected arc A, hence connected;
    - the directions tend to Ā because Ψ(z) = z − a₀ + o(|z − a₀|).
  - The applied text goes slightly beyond audit 2's wording ("meets every ray", "star-shaped"). Both additions are
    correct, and the connectedness claim uses them.
- **R2 (= my R4), R3 (= my R5), R4 (= my R6) and R6 (= my R3):** see §1. The renaming covers audit 2's line list
  exactly, plus the new text at l. 415, 461 and 500.
- **R5 (l. 282): correct.** "meets one of the two components" is true, because for small ρ each component lies in a
  single face.

### 3. Optional changes

- **My O2 (l. 570): correct.** $A^*=\{\bar z:z\in A\}$ is defined and then used in $A\cup A^*\cup(0,t_3)$.
- **My O5 (l. 351): correct.** The reference now points to Theorem 1.4(c).
- **My O1, O3, O4 and O6: not applied.** `REVISIONS.md` gives a reason for each, and all four were optional. For O6,
  `REVISIONS.md` reports that the DOI record confirms the issue number; I did not re-check this.
- **Audit 2's O1 (l. 843): correct.** The third marked face of Θ is the interior of the triangle minus the closed
  disk bounded by the two outer m–v edges. That disk meets the triangle only at m, so the complement of the face in
  the sphere is connected and the face is simply connected. The two digons are Jordan domains.
- **Audit 2's O2 (l. 830): correct.** "which gives deg(m) − M(m) ≥ 1 whenever ℓ(m) ≥ 1" states accurately what
  [Iva1, Lemma 7.5(iii)] gives.
- **Audit 2's O3 (l. 787): correct.** It makes explicit that the disk {|ζ| < r} avoids the shortened polygonal arc.
- **Audit 2's O4 (l. 588): correct locator.** I checked DLMF §20.2 online. §20.2(iv), "z-Zeros", gives the zero set
  (m+nτ)π of θ₁, and 20.2.6 is the quasi-periodicity formula exactly as quoted. See N1.
- **Audit 2's O5: not applied.** This is harmless.
- **Audit 2's O6 (`STATUS.md`, now l. 14): applied.** The wording is neutral.
- **No new mathematical claim.** Only two statements changed in substance: Lemma 6.7 and Remark 4.3 each gained a
  hypothesis, which makes them weaker. Theorem 1.5 changed only by the renaming of the set. Every other change lies
  inside a proof or a remark and justifies a claim that was already made.

### 4. Build, PDF, metadata and writing rule

- **Fresh build.** I ran pdflatex three times in /tmp on one core. The log has no warnings, no overfull or underfull
  boxes, and no undefined or multiply defined references or citations. The PDF has 25 pages.
- **The committed PDF is current.** It has the same size (507363 bytes) and identical `pdftotext` output. The 66
  differing bytes lie only in CreationDate/ModDate and the trailer /ID.
- **Metadata.** Author is exactly "Curated by Paata Ivanisvili", Creator and Producer are empty, and Title is the
  paper's title. There is no XMP metadata stream. `\author` and `pdfauthor` are as the rule requires.
- **Writing rule.**
  - `main.tex` and the PDF text contain no company or product name except the required acknowledgment line (l. 875,
    unchanged, the last line before the bibliography).
  - `STATUS.md` and `REVISIONS.md` name no company, lab or product. They do name a not-for-profit DOI registry
    (`STATUS.md` l. 88 and 91, already present in round 1; `REVISIONS.md` l. 158 and 214); see N2.

### Optional notes (not required)

- **N1 (l. 588).** DLMF §20.2(iv) lists the zeros of θ₁ but does not say they are simple. Simplicity follows from the
  product formula, DLMF 20.5.1. Consider citing "§20.2(iv) and 20.5.1".
- **N2.** If the project reads the writing rule strictly, replace the DOI registry's name in `STATUS.md` (l. 88, 91)
  and `REVISIONS.md` (l. 158, 214) with a neutral phrase such as "the DOI metadata record". The registry is not a
  technology company, AI lab or product, so I do not count this as a violation.

**Final verdict (re-review, round 1): PASS.** No required change remains.
