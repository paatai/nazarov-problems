Curated by Paata Ivanisvili

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 3, 29 December 2026, 17:41 PT).

**30 December 2026, 07:57 PT: note on a later paper.** Dated note in the abstract, Section 1.7 and Section 13: Question 10.4 of Jaye and Nazarov is answered with yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not (`paper/reflectionless-growth-remaining-orders`, version 1.1, final); the strong form ε = s/2 is open. One reference added; no theorem and no proof changed. `main.tex` md5 b3efda136ed01b49f65ef738703938fe (before: 5a85a9cc5179a5859fca8f16be681d57), `main.pdf` 32 pages.

**30 December 2026, 04:49 PT: note on a later paper.** Dated note in Section 13: Question 10.4 of Jaye and Nazarov is answered for many orders, for example for all s ≠ 3 if d ≤ 11 (`paper/reflectionless-growth-all-radii`, version 2.0, final). One reference added; no theorem and no proof changed. `main.tex` md5 5a85a9cc5179a5859fca8f16be681d57 (before: 3313a6ef65575a7e46b548dfbee67d2e), `main.pdf` 32 pages.

**29 December 2026, 23:38 PT: notes on a later paper.** The two notes on s = 2 now also mention the new paper `paper/reflectionless-growth-small-order` (then a draft, final since 30 December 2026): the case s = 2 along a sequence of radii, and all large radii for 1 < s <= 3. One reference added; no theorem and no proof changed. `main.tex` md5 3313a6ef65575a7e46b548dfbee67d2e (before: ddffbe28102237f72c3c8aa63f1fe573).

**Dated notes added.** 29 December 2026, 23:00 PT: three dated notes (Section 1.7, after Problem 2, Remark 14.22(b)) and one reference: `paper/reflectionless-all-dimensions` covers the range 8 < s < d−7 along a sequence of radii. In Remark 14.22(b) "the fields X_p do not give" is replaced by "the argument of this section gives no". No theorem and no proof changed. (Texts from the merge of the audits of `paper/reflectionless-all-dimensions`.) Now `main.tex` md5 ddffbe28102237f72c3c8aa63f1fe573, `main.pdf` md5 cc07a252ad13724c4ed29de24a111595 (the values in the table below are those of the version before the notes).

| | |
|---|---|
| Version | 3: Theorem 3 and Section 14, exponents above s/2 along a sequence of radii (problem N055) |
| Pages | 32 (draft of version 3: 31; version 2: 25) |
| `main.tex` | md5 f9b3b5cc6699a62d57411efe0c69568c (audited draft: 8cbb27892ded559bc9a118406006597e) |
| `main.pdf` | md5 75f779d7b096ecfb45e975d3fa3b4850 |
| Audit 1 | `AUDIT_paper_1_v3.md`, md5 576f4f12f9d8066b35f97ac567b73152: ACCEPT WITH FIXES (0 fatal, 0 major, 1 minor, 5 cosmetic); programs in `code_audit1_v3/` |
| Audit 2 | `AUDIT_paper_2_v3.md`, md5 d804fd0b7b6d66cbba3e1eb6ab7c9d79: ACCEPT WITH FIXES (0 fatal, 0 major, 1 minor, 1 cosmetic, 1 optional); programs in `code_audit2_v3/` |
| Sources | `targets/riesz-reflectionless-additions/`: `constructor_A.md`, `audit_hostile_BC.md`, `blind_reconstruction_BC.md`; verdicts in `AUDIT.md` there |
| Changes | `REVISIONS.md`, sections "Version 3" and "Version 3, final" |

**Fixes of the two paper audits.** (In the reports the program folders are called `riesz_code_audit1/` and `riesz_code_audit2/`.)

| Item | Place | What was done |
|---|---|---|
| Audit 2 no. 1 (minor): s = 8 is covered, the draft said the opposite | new Lemma 14.24; Theorem 3(ii) and its proof; paragraph after Theorem 3; abstract; Sections 1.7, 13; Remarks 14.21, 14.22(b), 14.23 | applied as proposed. Condition (14.2) is open in (s, κ), so for s > 5 some κ > 4 are admissible; exponents above s/2 now for 2 < s ≤ 8 and for all s > 2 if d ≤ 22. Auditor 1 had missed this point; in the merge he re-derived the lemma and checked it numerically (d = 10 to 4000) |
| Audit 1 M1 (minor, credit) | Section 14, "What is known" | the diagonalization and formula (i) of Lemma 14.12 are credited to [Eil] |
| Audit 1 C1 | same paragraph | case (a) is a version of the known theorem for s ≤ 5 |
| Audit 1 C2 | after (14.11) | "because 0 < b < τ" |
| Audit 1 C3 | Section 14.3, Step 1 | "because K is odd" |
| Audit 1 C4 | "What is known", biharmonic maps | how the field arises from [CWY] |
| Audit 1 C5 | abstract | range 1 < s < d−1 for Theorem 3 |
| Audit 2 no. 2 (cosmetic, optional) | one sentence after Lemma 14.24 | the end points g = (s+1)/2 (s > 3) and g = s+18−d (d ≥ 20) are admissible; the statements of Theorem 3(iii) and Remark 14.23 are unchanged |
| Audit 2 no. 3 (optional) | new Remark 14.25 | applied: (14.2) for l = 0 implies (14.2) for all l. The proof is complete in audit 2, and auditor 1 checked it in the merge |

No number of an old theorem, lemma or equation changed (Lemma 14.24 and Remark 14.25 stand at the end of Section 14). Merged by paper auditor 1; every changed place was read again in the compiled PDF.

**What is new.** Theorem 3: for a nonzero nice reflectionless μ and 1 < s < d−1, limsup R^{−g}μ(B(0,R)) = ∞ for every g < s−1 if s ≤ 5 or s ≥ d−3 or d ≤ 19, for every g < 4+ε(d,s) if s > 5, and for every g < (s+1)/2 if s ≥ max(3, d−7). This is the bound of Question 10.4 along a sequence of radii for 2 < s ≤ 8, for s > 2 with s ≥ d−7, and for s > 2 with d ≤ 22. It does not answer Question 10.4 (all large R).

**Credit (mandatory, from the hostile audit).** The positivity of the quadratic form in the limiting case κ = s−1 is a theorem of S. Eilertsen, J. Funct. Anal. 185 (2001), 342–366: his inequality (6) = (41), for λ in (0,2] ∪ [n/2−2, n/2), and the exact condition in the remark at the end of Section 5. The integrator read these places in a machine-read full text of the article (the PDF at the publisher could not be opened); the number of the theorem in Section 5 was not legible, so the paper cites the formula numbers.

**Which proof.** A combination. The multipliers (Lemma 14.12) and the inequalities for the arguments of Gamma functions (Lemmas 14.4 to 14.7) are those of the blind reader (exponents κ < s−1, no logarithm needed). The localization and the iteration (Section 14.3) are those of the constructor (Theorem A′, Steps 2 to 4), with the fixes B-1, B-3, B-4 of the audit. New in the integration, so to be checked with care: in Proposition 14.9 only the term l = 0 is kept, and it is compared with the kernel (|x||y|)^{−b}(|x|+|y|)^{1−s}; this replaces the spherical mean of the constructor and the full coercivity estimate of the blind reader.

---

Record of the earlier versions:

# Status — paper/reflectionless-growth

**22 December 2026, 15:15 PT: outdated status sentences corrected.** Abstract, Sections 1.3, 1.4, 1.7 and 13 (Question 10.4 is answered for s in three intervals; both questions of the problem on larger exponents for most non-integer s); reference [Iva]; standard acknowledgment sentence. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 a6b5e4cc68ab8900a2a4a52286ed3897, `main.pdf` md5 10e73da216f9291d2362bf82cb93b6a6, 25 pages (other md5 sums in this file are older).

**Current: version 2, revision 1 (2026-12-08), see "# Version 2" at the end of this file. Version 2 FINAL
(10:10 PT; both confirmations of revision 1 PASS).** Everything between this paragraph and "# Version 2" is the version-1 record,
unchanged.

- Target: reflectionless-growth (P104-Q3; problem N055).
  - The question is Question 10.4 of B. Jaye and F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II:
    Wolff potentials and rectifiability*, J. Eur. Math. Soc. 21 (2019), no. 2, 549–583 (doi:10.4171/JEMS/844),
    arXiv:1507.08329v1. It is in §10 "Behaviour at Infinity", p. 28 of arXiv v1 (TeX source `data/src/P104/main.tex`,
    the `ques` environment after Proposition 10.2 and the sentence after it).
  - The paper quotes Question 10.4 verbatim, including the sentence "We would be especially interested if one could answer
    this question with ε = s/2" (checked against `data/src/P104/main.tex` and `data/pdf/P104.txt`).
  - Every number cited from [JN2] is a printed number of arXiv:1507.08329v1, and the bibliography entry says so. Checked
    there: the quotation "The growth of a reflectionless measure at infinity is something we do not yet understand particularly
    well" (p. 25), the hope that this sheds light on Question 1.2 (p. 25; Question 1.2 itself on p. 4), Lemma 10.1 and the
    extended pairing for non-mean-zero φ (p. 25), the remark that Λ-reasonable measures are uniformly diffuse at infinity
    (p. 25), condition (10.1) (p. 25), Proposition 10.2 (p. 27) and its proof by the coordinate tests x_j (pp. 27–28; the
    proof is written for finite measures), §1.1 (flat measures cH^s|_L are reflectionless, p. 2), §1.3 ("infinite energy",
    p. 5; §1.3 runs from p. 3 to §2 on p. 5), §§2.1 and 2.3 (definitions, pp. 5 and 7–8), Lemma 9.3 (divergence of the
    Riesz field, p. 24). PDF page numbers equal printed page numbers in arXiv v1.
  - [JN1] numbers are those of arXiv:1409.8556v1, checked against `data/src/P097/main.tex` and `data/pdf/P097.txt`:
    §§3–5 (bilinear forms, reflectionless measures, nice measures) and §8 "Weak convergence results" (uniformly diffuse
    sequences with uniformly restricted growth).
- Answer, with the scope of `targets/reflectionless-growth/AUDIT.md` (coordinator's verdict, 2026-12-08 05:19 PT):
  **N055 is PARTIAL (modest).**
  - Question 10.4 remains open. No power lower bound for µ(B(0,R)) is proved, for any exponent a > 0, neither for all large
    R nor along a sequence of radii. The only unconditional lower bound for the growth of µ in the paper is µ(ℝ^d) = ∞
    (Lemma 2.4, known).
  - The abstract (second sentence: "We do not answer this question, which remains open"), §1.1 (last paragraph: "This paper
    does not answer Question 10.4"), §1.6 (Scope: "This paper does not answer Question 10.4, which remains open") and §9
    (first sentence: "Question 10.4 of [JN2] remains open") all say this.
  - Proved unconditionally: statements about isolated clusters (empty annuli) and light annuli. Theorem E is conditional on
    the light annulus lemma (LAL), which is stated as Problem 1 and not proved; even under (LAL) it gives growth only along a
    sequence and with an exponent a₀ ≤ 1/2 < s/2.
- Paper: `main.tex` / `main.pdf`, revision 1, **13 pp.**, titled "Isolated clusters and gaps in reflectionless measures for
  Riesz transforms" (short title "Isolated clusters in reflectionless measures").
  - `main.tex` md5 **00953388ee6fb597b30dcfd38bf2bc40**, `main.pdf` md5 **d2919194a3e6cec8b537f4f8e3b6e2ad**.
  - Revision 0 had `main.tex` md5 6e4c3e22eac31e30c8460d3b9045794f and `main.pdf` md5 864eec0e054cf1ddd17f3717bf3d01a9,
    also 13 pp. Revision 1 applies the five required fixes of the two paper audits (abstract, two sentences of §1.5, the proof
    of Corollary D(ii), Remark 8.2(a)); `REVISIONS.md` lists them with their locations. No statement, proof step or constant
    changed otherwise, and the numbering is unchanged.
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), with no affiliation, address or email.
    `\NoCaseChange` is the LaTeX kernel command; none of the existing papers defines it, and neither does this one. The PDF
    Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty; Title is the paper title. hyperref is loaded with
    `hidelinks` and `hypertexnames=false`. The preamble is that of `paper/quasisymmetry-scale/main.tex`, plus an `example`
    environment and notation macros, minus the unused lettered-lemma environment.
  - Built with four pdflatex passes (revision 1 as well): no warnings, no undefined references, no over- or underfull boxes.
    Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), in the required wording; revision 1 left it, the author line and the PDF metadata unchanged.
    A search of `main.tex`, the PDF text and `code/` for company, product and lab names finds nothing else.
  - Numbering: the main results are lettered (Proposition A, Theorems B, C, Corollary D, Theorem E; stated in §1.4, proved
    in §§3–6 and 8). Everything else is numbered by section with one shared counter (equations included).
  - Structure:
    - §1: the question (verbatim quote, with p. 25 context), definitions (Λ-nice, pairing, reflectionless, independence of
      the cut-off), precise form ((Q_s), (Q_JN), (P), (P′)), results (Proposition A, Theorems B, C, Corollary D, the light
      annulus statement (1.4), (LAL), Theorem E), method and relation to earlier work (credits), scope, organization;
    - §2: measure estimates (M1)–(M3), kernel estimates (K1)–(K4), Lemma 2.1, Remark 2.2, Lemma 2.4;
    - §3: Lemma 3.1 (splitting formula (3.2)), proof of Proposition A, Remarks 3.3 and 3.4;
    - §4: proof of Theorem B, Remark 4.1;
    - §5: proof of Theorem C, Remark 5.1 (quadratic variant), Remark 5.2;
    - §6: proof of Corollary D, Example 6.1 (lacunary spheres);
    - §7: Proposition 7.1 ((7.2) identity, (7.3) inequality), Remark 7.4 (F3), (7.5), Corollaries 7.6, 7.7, Remark 7.8 (F4),
      Corollary 7.9 (S1), Remark 7.10;
    - §8: Remark 8.1 (known cases of (LAL)), proof of Theorem E, Remark 8.2 (F5, flat measures, sequence only);
    - §9: Problems 1 (LAL) and 2 (growth along a sequence) with comments, §9.1 remarks on other approaches, §9.2 numerical
      checks (evidence only).
- Written from `targets/reflectionless-growth/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`. Numbering map (constructor → paper):
  - (K1)–(K4), (M1)–(M3) → same labels in §§2.1–2.2. (K2) is stated in the sharp quadratic form
    |D²K(w)[h,h]| ≤ s(s+1)|w|^{−s−2}|h|² (blind reconstruction; hostile `check_thm41_51_chain.py`: exact supremum s(s+1)),
    instead of the constructor's trilinear bound with c₂(s) = (s+1)(s+6).
  - Lemma 2.1 → Lemma 2.1 (+ Remark 2.2: consequence for [JN2, Lemma 10.1]); Lemma 2.2 → Lemma 2.4; Lemma 3.1 → Lemma 3.1,
    constructor (3.1) → (3.2).
  - Proposition 3.2 → Proposition A, identity (1.3). Theorem 4.1 → Theorem B. Theorem 5.1 → Theorem C.
  - Corollary 6.1 → Corollary D(i); Corollary 6.2 → Corollary D(ii) (lacunarity ratio called Θ); its Example → Example 6.1.
  - Proposition 7.1 → Proposition 7.1, constructor (7.1) → (7.2), constructor (7.2) → (7.3). Corollary 7.2 → Corollary 7.6;
    Corollary 7.3 → Corollary 7.7 (constant called κ instead of K₀); hostile S1 → Corollary 7.9.
  - LAL → (LAL) in §1.4, Remark 8.1, Problem 1. Theorem 8.1 → Theorem E.
  - Constructor §9 (failed routes) → only the first-moment, energy and blow-down remarks of §9.1 (each with its one-line
    reason); the constructor's "zero net force" identity (§9.1 there; re-derived in hostile §14) → Remark 3.4.
  - Changes of presentation: Prop. 7.1 uses the scale-invariant cut-off θ = min{1, max{0, (ρ₂/2+ρ−|x−p|)/ρ}} of the blind
    reconstruction (the constructor's "+1" was not scale invariant; harmless). The proof of Proposition A uses
    ε = (ρ₂−ρ₁)/3 as in the constructor. The estimate X ≤ 2∫_𝒜∫_Ω|x−y|^{1−s} with 𝒜 = Ω∖B̄(p,ρ) follows the blind reconstruction.

## Audit fixes and where they are applied
- F1 (Theorem 5.1, summed flatness bound): Theorem C, second display, with c₅(s, ⌊s⌋+2), the factor d − ⌊s⌋ − 1 and the
  hypothesis s < d − 1; last sentence of the proof of Theorem C.
- F2 (Corollary 6.2, b₁ = 0): Corollary D(ii) requires b_k ≤ βa_k only for k ≥ 2; the proof defines D_k and σ_k only for
  k ≥ 2 (all b_k > 0 there) and never uses k = 1.
- F3 (false "balanced" remark after (7.2)): replaced by Remark 7.4 (for flat measures X is of order at least ρ^sρ₂, the
  inequality (7.3) loses a factor of order ρ₂/ρ and is informative only for light annuli); numerics in §9.2(a)–(b).
- F4 (potential lower bound after Cor. 7.3): Remark 7.8, restricted to ρ < |x−p| < 2ρ.
- F5 (Theorem 8.1, "JN exponent" sentence): Theorem E states a₀ ∈ (0, 1/2]; the paragraph after Theorem E (§1.4),
  §1.6 and Remark 8.2(a) say that a₀ ≤ 1/2 < s/2, and what would be needed for a > s/2. Also in the abstract (a ≤ 1/2).
- S1 (strengthening): Corollary 7.9 with its two-line proof; used in (1.4) (§1.4), Remark 7.10, Remark 8.1(b), Problem 1.
- W6 remark of the blind reconstruction (standing hypotheses of Cor. 6.1 left implicit): Corollary D states them.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (hostile audit + blind reconstruction +
coordinator's verdict). "BEYOND" means beyond that verified list.

| Item | Statement | Source in target files | Status |
|---|---|---|---|
| §1.1 | Verbatim quote of [JN2, Question 10.4] with the sentence after it; the title and first sentence of [JN2, §10] quoted, the last clause of its second sentence paraphrased | `data/src/P104/main.tex`, `data/pdf/P104.txt` | checked against the source (pp. 25, 28 of arXiv v1) |
| §1.2 | Definitions; independence of the pairing from ψ | NOTE §2, constructor §1; hostile §0 | definitions as in [JN2, §§2.1, 2.3]; the independence argument (swap of halves) is elementary, written out in the paper |
| §1.3 | (Q_s), (Q_JN), (P), (P′); implications; flat measures show exponent s optimal; none proved | NOTE §2 (precise statements fixed for this target) | faithful reading as in NOTE; "none proved" rests on hostile §N |
| (M1)–(M3), (K1)–(K4) | measure and kernel estimates | constructor §1; blind §0 and W1–W5; hostile §1 | verified (hostile: VALID; blind) |
| Lemma 2.1 | Λ-nice ⇒ uniformly diffuse at infinity, quotient ≤ sΛδ | constructor 2.1; blind W1(a); hostile §2 | verified; routine (hostile §N) |
| Remark 2.2 | [JN2, Lemma 10.1] applies to Λ-nice µ under (10.1); (10.1) holds if µ(B(0,R)) = O(R^a), a < s | constructor 2.1; blind W1(b) | verified (blind W1: hypotheses of [JN2, Lemma 10.1] checked) |
| Lemma 2.4 | µ ≠ 0 ⇒ µ(ℝ^d) = ∞ | constructor 2.2; blind W1(c); hostile §3 | verified; KNOWN ([JN2, §1.3 and Prop. 10.2]); the remark that JN2's proof is written for finite measures is from the source |
| Lemma 3.1 | splitting formula (3.2) | constructor 3.1; blind W2; hostile §4 | verified; routine |
| Prop. A | gap ⇒ 𝐄 = −2𝐍 | constructor 3.2; blind W3; hostile §5 | verified; NEW as far as we can tell (short derivation from the JN2 virial mechanism) |
| Remark 3.3 | (a) pairing = −½𝐄 − 𝐍 without reflectionlessness; (b) bounded support ⇒ µ = 0 | (a) the proof of Prop. A; checked numerically in hostile `check_split_virial_discrete.py` (A) and blind `checks.py` (C5); (b) immediate | (a) read off from the proof; (b) BEYOND, one line (the compactly supported case of Lemma 2.4) |
| Remark 3.4 | zero net force under (10.1) | constructor §9.1 (route tried, not claimed); re-derived in hostile §14 | BEYOND the verified list (hostile only); not used |
| Thm B | µ(B̄(p,ρ₁)) ≤ s2^{2s+1}ρ₁^{s+1}I ≤ c₄ρ₁^{s+1}S/ρ₂, c₄ = s(s+1)2^{2s+1} | constructor 4.1; blind W4 (c₄ exact); hostile §6 | verified; NEW as far as we can tell |
| Remark 4.1 | c₄ ≥ 16; I > 0 if µ(C) > 0 | — | elementary |
| Thm C | λ_k ≤ c₅(s,k)(ρ₁/ρ₂)ρ₁²µ(C), c₅ = s(s+1)2^{s+2}(3/2)^{s+1}/(k−s−1); summed form (F1) | constructor 5.1; blind W5 (smaller c₅); hostile §7 (F1) | verified; NEW as far as we can tell; **constant from the blind reconstruction (flagged)** |
| Remark 5.1 | λ_k ≤ k c₅(s,k)²(ρ₁/ρ₂)²ρ₁²µ(C) | blind W5 "sharper form" | BEYOND (blind only; flagged) |
| Remark 5.2 | k = d: hyperplane; planes of dimension < s carry no mass | — | elementary |
| Cor. D | (i) S(p,Γρ) ≥ (Γ/c₄)D(p,ρ); (ii) lacunary shells ⇒ µ = 0 (F2) | constructor 6.1, 6.2; blind W6; hostile §§8–9 | verified; NEW as far as we can tell. Revision 1: "D(p,t) < D_j" corrected to "≤" in the proof of (ii) (audit 1 R3, audit 2 Fix 4) |
| Example 6.1 | lacunary sphere measures are nice, any growth R^a (0 < a ≤ s) | constructor 6.2 Example; hostile §9 ("The Example is correct") | verified; the explicit Λ = c_d + (1−Θ^{−s})^{−1} and the variant m_k = 1 (growth ≍ log R) are BEYOND, elementary |
| Prop. 7.1 | identity (7.2), inequality (7.3) with s(s+1)2^{s+4} | constructor 7.1; blind W7 (2^{s+4}); hostile §10 | verified; routine; **constant 2^{s+4} from the blind reconstruction (flagged)** |
| Remark 7.4 | flat measures: X ≥ (3/2)^{1−s} s ω_s²(2^s−1)ρ^sρ₂/4 (ρ₂ ≥ 16ρ) vs ½𝓔 ≤ sω_s²ρ^{s+1} | hostile F3 (order ρ^sρ₂ and numerics) | F3 applied; the explicit lower bound is the paper's polar-coordinate computation (BEYOND, elementary; flagged) |
| Cor. 7.6 | weak threshold ⇒ D ≤ (289/108)s(s+1)2^{2s+3}(ρ/ρ₂)S′ ≤ c₇(ρ/ρ₂)S′ | constructor 7.2; blind W7; hostile §11 | verified; routine; constants from the blind reconstruction (flagged) |
| Cor. 7.7 | diffuse annuli ⇒ D ≤ (19/18)s(s+1)2^{2s+5}(ρ/ρ₂)S′ ≤ c₇(ρ/ρ₂)S′ | constructor 7.3; blind W7; hostile §12 | verified; routine; constants from the blind reconstruction (flagged) |
| Remark 7.8 | κ ≥ 3^{1−s} (F4) | hostile F4 | F4 applied |
| Cor. 7.9 | µ(𝒜) ≤ η₀µ₁, η₀ = 2^{−s}/(9(sΛ/D+3)) ⇒ D ≤ c₇(ρ/ρ₂)S′, c₇ = s(s+1)2^{2s+6} | hostile S1; coordinator (AUDIT.md) | **checked by hostile auditor and coordinator, not blind-reconstructed (flagged)**; constant c₇ via Cor. 7.7 with the blind constant. Both paper audits: correct (audit 1 reconstructed it independently). Revision 1: the abstract calls the light-annulus version "a similar conclusion, with a larger constant" (audit 1 R5, audit 2 Fix 1) |
| Remark 7.10 | Cor. 7.9 contains Cor. 7.6; it gives no growth via §8 | hostile S1 remark | (a) elementary comparison of thresholds (144s ≥ 9(s+3)); (b) as in hostile S1 |
| Remark 8.1 | known cases of (LAL): η = 0 with C_* = 2c₄; threshold η₀ with C_* = c₇; diffuse and weak versions | constructor §8; hostile S1 | immediate from Thm B, Cor. 7.6, 7.7, 7.9 |
| Thm E | (LAL), λ ≥ 8, λ > C_* ⇒ µ(B̄(p,t_i)) ≥ (t_i/ρ₀)^{a₀}µ(B̄(p,ρ₀)), a₀ = log(1+η)/log(λ/2) ≤ 1/2 | constructor 8.1; blind W8; hostile §13 (F5) | verified as an implication from (LAL); routine conditional iteration |
| Remark 8.2 | (a) F5; (b) (LAL) consistent with flat measures; (c) sequence only | hostile F5; constructor §8 | (a) F5; since revision 1 "at most ½, which is less than s/2 for s > 1" (audit 1 R4; §8 allows s = 1); (b) elementary computation; (c) interpretive |
| §9, Problems 1–2 | (LAL); growth along a sequence; comments | constructor §10; hostile S1 | open; the heuristic after Problem 1 is labelled heuristic |
| §9.1 | first moments; 𝓔(µ\|_{B(0,R)}) ≤ 2sΛRµ(B(0,R)); blow-downs | constructor §9; NOTE §5 | elementary one-line facts; not used; the description of [JN1, §8] checked against arXiv:1409.8556v1 |
| §9.2 | numerical checks | `code_hostile/`, `code_blind/` → `code/` | evidence only |

## Items flagged for the paper auditors
Both paper audits checked items 1–5 and found each correct (audit 1 §§(1)–(2); audit 2 §2, "flagged items 1–5"); audit 1
reconstructed Corollary 7.9 independently.
1. **Corollary 7.9 (S1, threshold proportional to the density).** Proposed by the hostile auditor and checked by the coordinator,
   but not blind-reconstructed. Its two-line proof is in the paper: for x ∈ 𝒜, (M1) with r = ρ gives
   ∫_Ω|x−y|^{1−s}dµ(y) ≤ sΛρ + ρ^{1−s}µ(Ω) = ρD(sΛ/D + 1 + µ(𝒜)/µ₁), so Corollary 7.7 applies with κ = sΛ/D + 2, whose
   threshold 2^{1−s}/(18(κ+1)) equals η₀. The conclusion constant c₇ = s(s+1)2^{2s+6} combines S1 with the blind constant
   of Corollary 7.7 (the hostile audit states S1 with the constructor's 2^{2s+8}).
2. **Constants taken from the blind reconstruction** (each re-derived in the paper with a full proof):
   - Theorem C: c₅(s,k) = s(s+1)2^{s+2}(3/2)^{s+1}/(k−s−1) (constructor: 2^{s+4}(s+1)(s+6)(3/2)^{s+1}k/(k−s−1), larger by
     the factor 4k(s+6)/s). The proof uses |q(y)| ≤ s(s+1)2^{s+1}(I/ρ₂)|y−m|² from the sharp (K2) and the bound
     |tr(𝐘𝐐)| ≤ λ_k^{−1}∫|y−m||q|dµ with |y−m| ≤ 2ρ₁.
   - (7.3): s(s+1)2^{s+4} instead of 2^{s+6}, via ∫|y−m|²ψdµ ≤ 4ρ²µ(B̄(p,2ρ)) (also noted by the hostile audit, §10).
   - Corollaries 7.6 and 7.7: (289/108)s(s+1)2^{2s+3} and (19/18)s(s+1)2^{2s+5}, hence c₇ = s(s+1)2^{2s+6} in Corollaries
     7.6, 7.7, 7.9, in (1.4) and in Remark 8.1 (constructor: 2^{2s+8}).
   - (K2) in the sharp form s(s+1) (constructor: trilinear constant (s+1)(s+6)).
3. **Remark 5.1** (quadratic variant λ_k ≤ k c₅(s,k)²(ρ₁/ρ₂)²ρ₁²µ(C)): from the blind reconstruction only; not used.
4. **Remark 3.4** (zero net force under (10.1)): from the constructor's §9.1, re-derived in the hostile audit (§14); not in the
   verified list; not used.
5. **Remark 7.4**: the explicit lower bound for X on flat measures is the paper's computation (F3 gives the order and numerics).
6. Elementary additions, each proved in the paper in a few lines: the ψ-independence argument (§1.2), Remark 3.3(b),
   Remark 4.1, Remark 5.2, the explicit Λ and the m_k = 1 variant in Example 6.1, Remark 7.10(a), Remark 8.1,
   Remark 8.2(b), §9.1(b)–(c).
7. Literature statements rest on hostile §N (the 15 works citing JN2 and the works citing JN1 in a citation index, arXiv
   searches, full-text checks): "none
   of (P′), (P), (Q_JN), (Q_s) has been proved" (§1.3) and "We found no work on Question 10.4 itself or on lower bounds"
   (§1.5). The description of [CLL, Theorem 1.1] was checked against the preprint (arXiv v1: Theorem 1.1, hypotheses
   (1.2)–(1.4), and the sentence "The proof uses the coordinate tests and normalized cutoff functions of [7, Section 10]",
   where [7] is JN2), kept in /tmp only. Their notion of reflectionless includes a standing L²-boundedness condition
   (their Definition 2.1, p. 6); since revision 1 the paper says so in §1.5 (audit 1 R2, audit 2 Fix 3).
8. Not included: the blind reconstruction's alternative proof of Theorem 8.1 (record radius, weaker condition on λ); the
   hostile audit's folklore pointer for moment identities of odd kernels (not needed; reference not checked). Constructor B
   on (LAL) (launched according to `AUDIT.md`, "running" according to `NOTE.md`) had not delivered `constructor_B.md` when
   this paper was written; nothing from it is used. If it lands and is verified, Problem 1 and Remark 8.1 may need an update.

## Credits (as printed in §1.5)
Exactly as in `audit_hostile.md` §N and `AUDIT.md`: Lemma 2.4 (µ(ℝ^d) = ∞) known ([JN2, Prop. 10.2] and [JN2, §1.3, p. 5]);
the trace identity 𝓔(µ) = 0 for finite-energy reflectionless measures is [JN2, Prop. 10.2] (its proof), and the full matrix
version follows from the same argument; Proposition A, Theorems B and C and Corollary D are new as far as we can tell and are
short derivations from the virial mechanism of [JN2, §10]; Lemmas 2.1 and 3.1, Proposition 7.1 and its corollaries, and
Theorem E are routine; the closest related work is the unrefereed preprint [CLL] (Theorem 1.1, described neutrally; it assumes a
lower growth bound and finite orthogonal energy, and, since revision 1, the paper also states that their reflectionless measures
are required to have uniformly L²(µ)-bounded truncated Riesz transforms [CLL, Definition 2.1]; not checked, not used). The
rank-k divergence positivity behind Theorem C is related to [JN2, Lemma 9.3], as in hostile §N. Since revision 1, the first
paragraph of §1.5 says that a nonzero nice reflectionless measure has infinite mass (Lemma 2.4) and infinite energy
[JN2, §1.3, p. 5] (audit 1 R1, audit 2 Fix 2).

## Audit record
- Before the paper: `targets/reflectionless-growth/AUDIT.md` (hostile audit with fixes F1–F5 and strengthening S1, blind
  reconstruction level 1 with smaller constants, coordinator's verdict 2026-12-08 05:19 PT): N055 PARTIAL (modest).
- Paper audits and revision 1:

| Item | File (md5) | Version | Verdict / result | Required fixes | Optional suggestions |
|---|---|---|---|---|---|
| Paper audit 1 | `AUDIT_paper_1.md` (6172f2c28adb23bcfd6efe59061fcbf6) | revision 0: `main.tex` 6e4c3e22…, `main.pdf` 864eec0e… | **PASS WITH FIXES**: no mathematical error affects a result; every statement, proof and constant checked; PDF reproduced byte for byte; `code/` outputs reproduced | 5: R1 (false sentence in §1.5), R2 (CLL summary), R3 (Cor. D(ii) proof, "<" → "≤"), R4 (Remark 8.2(a), s = 1), R5 (abstract) | O1–O3 |
| Paper audit 2 | `AUDIT_paper_2.md` (8fca69463c754c1ee408c8eab3e964b4) | revision 0: `main.tex` 6e4c3e22…, `main.pdf` 864eec0e… | **PASS WITH FIXES**: every result correct and its proof complete, re-derived independently; rebuild identical up to dates; `code/` outputs reproduced | 4 (§6): Fix 1 (abstract) = R5, Fix 2 (§1.5) = R1, Fix 3 (CLL) = R2, Fix 4 (Cor. D(ii)) = R3 | §7, 1–3 |
| Revision 1 | `REVISIONS.md` | `main.tex` 00953388…, `main.pdf` d2919194…, 13 pp. | all five distinct required fixes applied, with the auditors' texts; where they differ, audit 1's text for the abstract and audit 2's texts for the two §1.5 sentences (reasons in `REVISIONS.md`) | R1–R5 = Fixes 1–4 + R4 | none applied |

- Re-reviews of revision 1: audit 1 **PASS** (all five fixes correctly applied; PDF reproduced byte for byte; md5 match); audit 2 **PASS**
  (all four fixes applied; the chosen wording at least as precise; clean build; md5 match).

## References
Three items, each checked against a primary source.
- [CLL]: arXiv abstract page of 2609.32179 (title, authors Lu Chen, Haolin Liu, Hongyu Liu; v1 of 2026-09-26); Theorem 1.1
  and the sentence on the coordinate tests of [JN2, §10] checked in the PDF (kept in /tmp only). Cited as a preprint.
- [JN1]: Crossref, doi:10.1007/s11854-018-0047-6: J. Anal. Math. 135 (2018), no. 2, 599–638. Section numbers of arXiv:1409.8556v1,
  as the entry says.
- [JN2]: Crossref, doi:10.4171/JEMS/844: J. Eur. Math. Soc. 21, no. 2, 549–583 (Crossref lists the issue date 2018-11-02;
  volume 21 is the 2019 volume, as in the catalogue). All cited numbers are those of arXiv:1507.08329v1, as the entry says.

## Reproducibility (`code/`)
numpy and scipy, single-threaded; each output file is next to its script; the directory is 40 KB. Evidence only.
- `code/check_virial_discrete.py` (output `check_virial_discrete_output.txt`, about 1 s): §9.2(a). Part A: pairing from
  definition (1.1) with two cut-offs equals −½𝐄 − 𝐍 on random atomic measures with a gap, (d,s) = (3,1.3), (4,1.7), (5,2.5),
  (6,3.9); largest relative mismatch 1.54e−14. Part B: X/ρ₂ = 57.340, 69.014, 74.263, 76.466 for ρ₂ = 8, 16, 32, 64 (plane,
  s = 2, ρ = 1); left side of (7.3) 2.467.
- `code/check_identity_flat.py` (output `check_identity_flat_output.txt`, about 3 s): §9.2(b). Identity (7.2) on a line
  (s = 1) and a plane (s = 2), h = 0.5, ρ = 1, ρ₂ = 10: terms 14.0310051354 and −13.1532743330, difference of the sides
  1.67e−15 (s = 1); 101.0112544489 and −95.8087530612, difference 8.15e−12 (s = 2).
- `code/check_kernel_facts.py` (output `check_kernel_facts_output.txt`, about 9 s): §9.2(c). (K1)–(K3) on 300 random samples
  (‖DK‖ relative error 7.5e−16, sup ratio for (K2) 1.0000000000000018, smallest slack in (K3) −2.7e−15, i.e. rounding);
  bound 9 in the proof of Prop. 7.1, largest ratio found 7.945; tr(𝐘𝐀𝐌) = tr(𝐀𝐏), relative error 8.6e−12; identity of
  Remark 3.3(a), max|𝐄 + 2𝐍 + 2·pairing| = 1.9e−12 against max|𝐄| = 500.6.
- The scripts are copies of `targets/reflectionless-growth/code_hostile/check_split_virial_discrete.py`,
  `code_hostile/check_identity_71_flat.py` and `code_blind/checks.py`. Changed: docstrings and comments (paper numbering),
  two printed labels ("(7.2)" → "(7.3)" in part B; "tr(XAM)" → "tr(YAM)"), and in part B of `check_virial_discrete.py` the
  constant of the printed right side of (7.3), 2^{s+6} → 2^{s+4}, to match the paper. All other printed numbers are identical
  to the audit runs. Revision 1 did not change `code/`.
- The paper auditors' scripts are in `code_audit1/` and `code_audit2/`; they were not changed.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 00953388…, `main.pdf` md5 d2919194…, 13 pp.).
Credit as recorded in `targets/reflectionless-growth/AUDIT.md`: Proposition A, Theorems B, C, Corollary D new as far as we can tell (short derivations
from the Jaye–Nazarov virial mechanism); N055 PARTIAL (modest); Question 10.4 open. Marked final 2026-12-08 06:40 PT.

(History) **awaiting confirmation of revision 1 by both paper auditors**

(History) Revision 0 was awaiting two independent paper audits; both returned PASS WITH FIXES.

# Version 2

**Version 2 FINAL** (passed two independent paper audits; both confirmations of revision 1 PASS on `main.tex` md5 def5dd67…, `main.pdf` md5 0fea57a7…,
25 pp.). Credit as recorded in `targets/reflectionless-growth/AUDIT.md` (second pass): the power lower bound new as far as we can tell; N055 PARTIAL; Question 10.4
(exponent s/2 + ε) open. Marked final 2026-12-08 10:10 PT. Version 2 replaces version 1 as the paper of N055.

(History) **Version 2: awaiting confirmation of revision 1 by both paper auditors.**

## Paper
- Date: 2026-12-08 (built 17:28 UTC). `main.tex` was edited in place from version 1.
- Title: "Power growth of reflectionless measures for Riesz transforms" (short title "Power growth of reflectionless measures");
  `pdftitle` changed accordingly. Version 1 was "Isolated clusters and gaps in reflectionless measures for Riesz transforms". The
  title does not say "non-integer dimension", because Theorem 1 holds for every real s ∈ (1, d), integers included.
- Revision 1 (current): `main.tex` md5 **def5dd6777232e9309c7583c82ec1763**, `main.pdf` md5 **0fea57a789323a170ba1bced23183cf2**,
  **25 pp.** See "Version 2, revision 1" below and `REVISIONS.md`.
- Version 2 as audited (revision 0): `main.tex` md5 197bbc325e48643e7dba015c0ccb0772, `main.pdf` md5
  e88870248c097b67c08643f2d0941833, 25 pp. Version 1 had 13 pp., with the md5 values recorded above. Copies of the version-1
  files and of version 2, revision 0, are kept in /tmp only.
- Unchanged:
  - the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor`;
  - the acknowledgment line, which is the only mention of companies or software agents;
  - the bibliography (three items).

  The preamble changed only in the title and five notation macros (`\cG`, `\Main`, `\Cross`, `\Far`, `\Ups`). PDF metadata:
  Title is the new title, Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- Build, in /tmp: pdflatex, four passes plus a fifth to confirm that the `.aux` file is stable. Passes 4 and 5 have no warnings,
  no undefined references or citations, and no over- or underfull boxes. There are no auxiliary files in this directory.
- A search of `main.tex`, the PDF text, `STATUS.md`, `REVISIONS.md` and `code/` for company, product and lab names finds only the
  acknowledgment line of the paper.
- Answer, within the scope of `AUDIT.md` (coordinator's verdict on the second pass, 2026-12-08 08:33 PT): **N055 PARTIAL (much
  stronger)**.
  - The paper proves the first power lower bound, as far as we can tell, for every s ∈ (1, d−1), with exponents below s/2.
  - Question 10.4 (exponent s/2 + ε) and (Q_s) remain open. This is stated in the abstract, §1.1 (last paragraph), §1.4 (after
    Theorem 1), §1.7 (Scope) and §13 (first sentence).

## Main results
- **Theorem 1** (power growth; stated in §1.4, proved at the end of §12). Let d ≥ 2, 1 < s < d, and let µ ≠ 0 be Λ-nice and
  reflectionless. Put a_*(s) = min{(s−1)/2, 1/s}. Define b_*(s) = (s−1)/(s+3) for 1 < s ≤ 2, and
  b_*(s) = max_{0<a<1/s} a/(1+(s−a)(1+(2+a)(s−2)/(1−as))) for s > 2. Then:
  - (i) limsup R^{−a}µ(B(0,R)) > 0 for every a < a_*(s);
  - (ii) µ(B(0,R)) ≥ cR^b for all large R, for every b < b_*(s);
  - (iii) the same holds for all R ≥ 1 with c = c(s, b, Λ) if µ(B(0,1)) ≥ 1; this is (U), new in §1.3;
  - for 1 < s < 2, also µ(B̄(p,R)) ≥ (D(p,ρ₀)/(λΛ))^b(R/ρ₀)^bµ(B̄(p,ρ₀)) for R ≥ ρ₀, with λ = λ(s,b).
- **Theorem 2** (light annulus lemma for 1 < s < 2; stated in §1.4, proved in §10). (LAL) holds with η_*, c₁ = 1/(s2^{2s+3}) and
  C_* = s(s+1)2^{2s+4}, all depending only on s. The density statement needs λ ≥ 8, the far-field statement λ ≥ 16.
- Unchanged from version 1: Proposition A, Theorems B and C, Corollary D and Theorem E (§1.5, proved in §§3–6 and 8). The
  hypothesis (LAL) of Theorem E is now proved for 1 < s < 2 (Remark 8.1(d), Remark 10.10(b)).

## Numbering map (version 1 → version 2)
- Title and abstract: rewritten; the headline is Theorem 1.
- §§1.1–1.3 keep their numbers. The last paragraphs of §1.1 and §1.3 now say what is proved, and (U) is added in §1.3.
- §1.4 "Main results" is new: a_*(s), b_*(s), Theorems 1 and 2, the cut energy and the test functions.
- Version 1 §1.4 "Results" → §1.5 "Gaps and isolated clusters". Its letters and the equation numbers (1.1)–(1.4) are unchanged;
  its last paragraph is updated.
- §1.5 Method → §1.6: a paragraph on the cut-lemma method is added and the credits are extended.
- §1.6 Scope → §1.7 (rewritten); §1.7 Organization → §1.8.
- §§2–8: numbering unchanged. A diff against version 1 shows three changes and nothing else:
  - in (M2), the integration variable τ is renamed u, because τ is a ratio of radii in §12;
  - Remark 8.1(d) is added;
  - one sentence is added at the end of Remark 8.2(c).
- §§9–12 are new (below).
- Version 1 §9 "Open problems" → §13:
  - Problem 1 ((LAL)) → Problem 1 "(LAL) for s ≥ 2", since Theorem 2 proves (LAL) for 1 < s < 2;
  - version 1 Problem 2 (growth along a sequence) is answered by Theorem 1(i) and replaced by Problem 2 "larger exponents"
    (some a ≥ a_*(s)? some a > s/2?);
  - the comments after the problems are rewritten;
  - §9.1 → §13.1, with (d) "Averaged cuts" added;
  - §9.2 → §13.2, with (d)–(h) added.
- New labels in §§9–12:
  - §9: (9.1) Y_ν, Lemma 9.2, (9.3) n_k, Lemma 9.4 with (9.5) and (9.6), Remark 9.7, Lemmas 9.8 and 9.9, Remark 9.10, (9.11) Υ_s,
    Corollary 9.12;
  - §10: Lemma 10.1 with (10.2) and (10.3), Remark 10.4, (10.5) ψ_𝒢, (10.6), Propositions 10.7 and 10.8, (10.9), Remark 10.10;
  - §11: Lemma 11.1, Corollary 11.2, Remark 11.3;
  - §12: Proposition 12.1, (12.2) (H_a), (12.3), (12.4), Theorem 12.5, (12.6), (12.7), (12.8), Remark 12.9.

## Sources
Written from `targets/reflectionless-growth/`; md5 values at the time of writing:

| File | md5 | Content |
|---|---|---|
| `constructor_B.md` | 2762f20b12b4c7e837be518addc80bcc | constructor B (finished 07:57 PT); main result Corollary 8.3 |
| `audit_hostile_B.md` | ddd70f60923e41a35f544d06f9ffbe6a | hostile audit B (08:23 PT): every claim VALID; overall VALID WITH FIXES (B1–B4 cosmetic, O1–O2 optional); literature and novelty check |
| `blind_reconstruction_B1.md` | 146c0b6ba1c629674f2dd79e31ec53d1 | blind B1 (08:24 PT): J1 cut lemma, J2 (LAL) for 1 < s < 2, J3 growth for all large R, 1 < s < 2; all VALID |
| `blind_reconstruction_B2.md` | c031fabe952226998bc800d057817b0d | blind B2 (08:33 PT): K1 cut lemmas for s ≥ 2 and their sharpness, K2 dichotomy, K3 power growth for every s > 1; all VALID |
| `AUDIT.md` | a98524957c2f35d62fecb91813b525d5 | coordinator's verdict on the second pass (08:33 PT): VERIFIED; "Paper version 2: make Corollary 8.3 the headline" |
| `NOTE.md` | 783bd574e529e9ccff13fe6dae70b5dd | target note (statements (P), (P′), (U), (Q_JN), (Q_s)) |

- Code: from `code_B/` and `code_hostileB/`, scripts were adapted into `code/`. `code_blindB1/` and `code_blindB2/` were read but
  not copied.
- The version-1 sources are unchanged: `constructor_A.md` 3f07fc3b2de81db8cdfb507afb20a60a, `audit_hostile.md`
  7ab47bef55961b5d1e1859104d1e8ad1, `blind_reconstruction.md` 44023c142cd3033f31af381c6228bf59.

## Constructor B → paper
- Lemma 1.1 and (1.2) → Lemma 10.1, with (10.2) and (10.3); Remark 10.4 relates it to (7.2). The profile ψ_𝒢 → (10.5), (10.6).
- Lemma 2.1 → Lemma 9.2. The dyadic step common to Lemmas 2.1, 7.1 and 7.4 is isolated as Lemma 9.4, with (9.3), (9.5) and (9.6).
  Remarks 2(a)–(c) → Remark 9.7(a), (b).
- Proposition 3.1 → Proposition 10.7. Its part (ii) is given in both forms: s ≤ 2, and all s, which is the constructor's (7.1).
- Theorem 4.1 → Theorem 2, proved in §10 after Proposition 10.7; η₀ is renamed η_*.
- Theorem 5.1 → Remark 10.10(b), via Theorem E.
- Lemma 6.1 → Lemma 11.1 (stall lemma, stated separately) plus the first paragraph of the proof of Corollary 11.2.
- Theorem 6.2 and Corollary 6.3 → Corollary 11.2, with a₁ renamed b₀ and λ(s) renamed λ₀(s). (U) for 1 < s < 2 is part of
  Theorem 1(iii).
- §7.1 → Proposition 10.7(ii), second form, and Remark 10.10(a).
- Lemma 7.1 → Lemma 9.8; Theorem 7.2 → Proposition 10.8 for s = 2; Theorem 7.3 → not included (see below).
- Lemma 7.4 → Lemma 9.9; Theorem 7.5 → Proposition 10.8 for s > 2, with c₂ explicit (fix B4).
- The sharpness remarks after Lemmas 7.1 and 7.4 → Remark 9.10. §7.4 (filament heuristic) → not included.
- The constants and the cut threshold Y_c of §8 → (9.11) Υ_s and Corollary 9.12. The constant Q_s → Z_s.
- Proposition 8.1 → Proposition 12.1, with (12.2)–(12.4).
- Theorem 8.2 → Theorem 12.5, with the choices (a)–(c) of τ.
- Corollary 8.3 → Theorem 1, proved at the end of §12, with (12.7) and (12.8).
- §8.4 → Remark 12.9, without the cone remark (fix B3).
- §9 (numerics) → §13.2(d)–(h).
- §10.3 → §13.1(d), with an explicit example. §§10.1, 10.2 and 10.4 → not included; the mechanism of §10.4 is that of
  Corollary 11.2.
- §11 → the first paragraph of §13, and Problem 2 with the paragraph after it.

## New results and their verification status
"VERIFIED" means that the item is in the coordinator's verified list of the second pass in `AUDIT.md` (hostile audit B and
blind reconstructions B1 and B2).

| Item | Statement | Source (constructor B) | Checked in | Status |
|---|---|---|---|---|
| Theorem 1 | power growth (i)–(iii) and the explicit bound for 1 < s < 2 | Cor. 8.3, §11 | hostile B §3; blind B2 K3 (exponents exactly as claimed) | **VERIFIED**; new as far as we can tell (hostile B §6) |
| Theorem 2 | (LAL) for 1 < s < 2, constants depending only on s | Thm 4.1 | hostile B §1; blind B1 J2 | **VERIFIED**; the case 8 ≤ λ < 16 is the paper's two-line comparison (blind B1 notes that λ ≥ 8 suffices, by another argument) |
| Lemma 9.2 | cut lemma for 0 < s < 2, no density bound, A_s = 1 + 2^{s+4}/((1−2^{−γ})(1−2^{−γ/2})²), γ = 1 − s/2 | Lemma 2.1 | hostile B §1; blind B1 J1; blind B2 (reproved, other constant) | **VERIFIED**; routine (maximal-function type) |
| Lemma 9.4 | dyadic bounds (9.5), (9.6) for every t | inside the proofs of Lemmas 2.1, 7.1, 7.4 | same | VERIFIED in substance; stated separately (flagged) |
| Remark 9.7 | (a) A_{1.5} ≈ 4.1·10⁴, order (2−s)^{−3}, improvable to (2−s)^{−1}, lower bound 1/(2(2−s)) for 15/8 ≤ s < 2; (b) the form ‖ν‖²L^{−s} is sharp, and the lemma fails for s ≥ 2 | Remark 2(a)–(c) | hostile B §1 (improvement, O1), §7 (Remark 2(b),(c) VALID) | (b) VERIFIED; in (a) the improved constant and the lower bound are the paper's (flagged) |
| Lemma 9.8 | cut lemma for s = 2: threshold (256 + 12800k_*)‖ν‖²L^{−2} | Lemma 7.1 | hostile B §2; blind B2 K1(a) (C = 1153, other route) | **VERIFIED** |
| Lemma 9.9 | cut lemma for s > 2: threshold A′_s‖ν‖^{s/(s−1)}Λ^{(s−2)/(s−1)}L^{−s/(s−1)} | Lemma 7.4 | hostile B §2; blind B2 K1(b) | **VERIFIED** |
| Remark 9.10 | sharpness: (a) thin planar sector (s = 2, logarithm), (b) chain of dense k-discs (s > 2) | remarks after Lemmas 7.1, 7.4 | hostile B §2, §5 (sharpness confirmed numerically); blind B2 K1 (the sector of (a), with the same constant 2/9; staggered clusters for s > 2) | (a) as in blind B2; (b) the paper's example (flagged) |
| (9.11), Cor. 9.12 | Υ_s, its monotonicity in m, and the cut lemma for all s > 1 | Y_c (§8) | hostile B §3 ("Constants / Y_c — VALID") | VERIFIED in substance; the packaging is the paper's (flagged) |
| Lemma 10.1 | radial virial identity Main + Cross = Far, bound (10.3) | Lemma 1.1, (1.2) | hostile B §1, §5 (numerics); used in blind B1, B2 | **VERIFIED** |
| Prop. 10.7 | virial inequality with a selected transition set 𝒢 ⊂ [2ρ,4ρ] | Prop. 3.1, (7.1) | hostile B §1, §2; blind B1 J2 | **VERIFIED** |
| Prop. 10.8 | (LAL) for s ≥ 2 with thresholds 10⁻⁴(1+ℓ)^{−1/2} (s = 2) and c₂(D/Λ)^{(s−2)/s} (s > 2) | Thms 7.2, 7.5 (B4) | hostile B §2 only | VALID by hostile B and in the coordinator's list as part of "§7"; **not blind-reconstructed (flagged)**; not used in the proofs of Theorems 1 and 2 |
| Remark 10.10 | (a) where s < 2 is used; (b) growth along a sequence for 1 < s < 2 via Theorem E | Thm 5.1, §7.1 | hostile B §1 | Thm 5.1 VERIFIED; (a) a reading of the proofs |
| Lemma 11.1 | stall lemma: I_>(p,R) ≤ (3s+4)D/(2R) | Lemma 6.1 | hostile B §1; blind B1 J3 (own route) | **VERIFIED** |
| Cor. 11.2 | all large R for 1 < s < 2 with exponent b₀ | Lemma 6.1, Thm 6.2, Cor. 6.3 | hostile B §1; blind B1 J3 | **VERIFIED** |
| Remark 11.3 | λ₀, a₀, b₀ for s = 1.5 | §6, `code_B/constants.py` | — | numerical values (`code/constants.py`) |
| Prop. 12.1 | far-cut virial inequality under (12.2) | Prop. 8.1 | hostile B §3; blind B2 K2 | **VERIFIED**; the paper states (3τ)^aM ≤ ΛT^s for all s, as Corollary 9.12 requires (one line) |
| Thm 12.5 | dichotomy for a < a_*(s), admissible τ in (a)–(c) | Thm 8.2 | hostile B §3; blind B2 K2 | **VERIFIED** |
| Remark 12.9 | why a < a_*(s) (heuristic) | §8.4 | — | labelled heuristic, not used |
| §13 | Problems 1 and 2 with comments; §13.1(d) | §11, §10.3 | — | open problems; §13.1(d) is the paper's example (flagged) |
| §13.2(d)–(h) | numerical checks | §9; hostile B §5 | — | evidence only |

## Fixes of hostile audit B and where they are applied
- B1 (the summary-table row cites a non-existent "Lemma 2.3"). The paper has no such lemma. The sharpness facts are Remark 9.7(b)
  and Remark 9.10, cited in §1.4, after Lemma 9.2 and in the discussion after Problem 1.
- B2 (notation clashes).
  - ℓ = log₂(Λ/D) throughout, in Proposition 10.8 and Theorem 12.5.
  - κ is not used in §§9–12 (version 1's κ remains in §7 only).
  - The tail term of Lemmas 9.8 and 9.9 is H′; T is only the radius τρ in §12.
  - The annulus is 𝒜, and the constants are A_s and A′_s.
  - Q_s is Z_s. The constructor's η₀ of Theorem 4.1 is η_*, because η₀ is the threshold of Corollary 7.9 in version 1.
- B3 (the cone remark of §8.4 is vacuous). It is omitted. Remark 12.9 keeps only the heuristic on the exponents and is labelled
  heuristic; the remark's last sentence says that other test functions are not excluded.
- B4 (c₂ explicit). Proposition 10.8 uses c₂(s) = min{2^{1−s}/42, (2^{1−s+s/(s−1)}/(84A′_s))^{(s−1)/s}}, the formula of B4. Part (b)
  of the proof checks that each of the three terms is at most (1/12)2^{1−s}ρ^{1−s}M².
- O1 (optional; better constant for s < 2).
  - Recorded in Remark 9.7(a): the order (2−s)^{−1}, with the constant 1 + 9·2^{s+4}/(1−2^{s−2}). This constant comes from the
    pointwise bound by the maximal function of the radial image of ν and the weak (1,1) bound with constant 3 (Vitali).
  - The hostile auditor's 1 + 2^{s+6}/(1−2^{s−2}) uses the constant 2, which is also valid for the centred maximal function on ℝ.
  - Not used in §§10–12, so all constants for s < 2 are those of Lemma 9.2, as in the three audit files.
- O2 (optional; the dependence of C_ε). In the proof of Theorem 1 for s = 2, C_ε is defined as an explicit supremum. Its dependence
  on ε, a, C_a, C₀ and ρ₀ is visible, and that dependence is used in (iii).

## Changes with respect to the sources (each proved in full in the paper)
1. Theorem 2 for 8 ≤ λ < 16: D(p,ρ) ≤ 8^sS(p,λρ/2) ≤ (2^{3s+4}/λ)S(p,λρ/2), and 2^{3s+4} ≤ C_*.
2. Lemma 9.4: the dyadic decomposition is stated once, for every t, with the two bounds (9.5) and (9.6). Lemmas 9.2, 9.8 and 9.9
   use it.
3. Corollary 9.12: one threshold Υ_s(m,L) for all s > 1. For s = 2, 13056 + 12800 log₂(ΛL²/m) follows from Lemma 9.8 via
   k_* ≤ 1 + log₂(ΛL²/‖ν‖). The proof checks the monotonicity in m, which Proposition 12.1 needs because it uses the bound
   ‖ν′‖ ≤ (3τ)^aM.
4. Remark 9.7(a): the lower bound 1/(2(2−s)) for the constant (uniform measure on a radial segment, 15/8 ≤ s < 2). Remark 9.7(b)
   also covers s = 2: equally spaced atoms give Y ≥ log(N/8)‖ν‖²L^{−2} on a set of measure > L/2.
5. Remark 9.10: explicit computations. The sector example (a) is that of blind B2. The chain of discs Δ_j = V ∩ B̄(c_j,w) in a
   ⌈s⌉-dimensional subspace (b) is the paper's; the constructor uses a radial chain of dense balls, blind B2 staggered clusters.
6. Theorem 1(iii) for all R ≥ 1. Blind B2 has R > 1; the case R = 1 follows from µ(B(0,1)) ≥ 1 after replacing c′ by min{c′,1}.
   The uniformity of c′ is obtained from the monotonicity of the bounds in M₀, D₀ and C₀.
7. Theorem 1 is stated for d ≥ 2 and 1 < s < d. The proofs use only s > 1, as the constructor notes; Question 10.4 concerns
   d ≥ 3, 1 < s < d−1.
8. Notation ‖ν‖ = ν(ℝ^d) (the constructor writes m). Main, Cross and Far denote the three terms of Lemma 10.1.

## Not included
- Constructor Theorem 7.3 (s = 2: growth at least exp(c√log R)), which Theorem 1 supersedes (b < 1/5 at s = 2), as hostile B also
  notes.
- Constructor §7.4 (filament heuristic); only one sentence of Remark 12.9 reflects it. Constructor §§10.1, 10.2 and 10.4 (routes
  that failed or were not needed).
- The cone remark of constructor §8.4 (fix B3).
- Blind B1's alternative route for J3 (first-passage radii; exponent ≈ 10⁻⁷).
- Blind B2's alternative constants: A_s = 1/4 + 144·2^s/(1−2^{s−2}); C = 1153 for s = 2 off a set of measure ≤ L/4;
  A′_s = 1/4 + 24·2^s·6^{1/(s−1)}(2 + (1−2^{2−s})^{−1}).
- The scripts of `code_blindB1/` and `code_blindB2/`.

## Items flagged for the paper auditors
1. **Proposition 10.8** ((LAL) for s ≥ 2 with thresholds depending on D(p,ρ)/Λ; constructor Theorems 7.2 and 7.5, with B4). It was
   checked by hostile B only; the blind reconstructions cover the s ≥ 2 cut lemmas but not this proposition. It is used only in
   Remark 8.1(d), Problem 1 and the comments after it, and not in the proofs of Theorems 1 and 2.
2. **Remark 9.10(b)**: the chain of k-discs and its density bound are the paper's. The order of the bound was confirmed
   numerically by hostile B and with other examples by the constructor and by blind B2. **Remark 9.10(a)**: the sector of blind
   B2, computation written out in the paper.
3. **Remark 9.7(a)**: the constant 1 + 9·2^{s+4}/(1−2^{s−2}), with Vitali constant 3 (hostile O1 has 1 + 2^{s+6}/(1−2^{s−2})), and
   the lower bound 1/(2(2−s)) from the uniform segment. **Remark 9.7(b)** for s = 2: the harmonic-sum example.
4. Theorem 2 for 8 ≤ λ < 16 (the paper's comparison D(p,ρ) ≤ 8^sS(p,λρ/2) ≤ (2^{3s+4}/λ)S(p,λρ/2)). Remark 8.1(d) uses it, so
   that (LAL), which §1.5 states for every λ ≥ 8, holds for 1 < s < 2.
5. **Lemma 9.4** (the unified dyadic decomposition, for every t) and **Corollary 9.12** (Υ_s and its monotonicity).
6. §13.1(d) (averaged cuts): the paper's example of a small ball at distance ≥ 2ε from p, with the loss factor of order
   (L/ε)^{s−1}. It illustrates constructor §10.3 and is not used.
7. Remark 12.9: heuristic, labelled as such and not used.
8. The values b_*(2.5) ≈ 0.025, b_*(3) ≈ 0.0105 and b_*(4) ≈ 0.0033 (§1.4, abstract) come from a grid search over a
   (`code/farcut_constants.py`) and are lower bounds for the maxima. Blind B2 gives 0.025 and 0.0105.
9. Text in §§1–8 that changed and was covered by the version-1 paper audits in its earlier form: the abstract, §1.1 (last
   paragraph), §1.3 ((U) and the last paragraph), §1.5 (last paragraph), §1.6 (cut-lemma paragraph and credits), §1.7, §1.8,
   (M2) (variable renamed), Remark 8.1(d), Remark 8.2(c).
10. The version-1 flagged items 1–8 above are unchanged; both version-1 paper audits checked items 1–5.

## Credits (as printed in §1.6)
The credits for version-1 results are unchanged. The following matches hostile B §6 and `AUDIT.md`:
- Theorems 1 and 2, Corollary 11.2, Propositions 10.7, 10.8 and 12.1 and Theorem 12.5 are new as far as we can tell.
- They are built on the radial virial identity (Lemma 10.1), the identity (7.2) for general radial profiles; like Proposition A,
  it is a localization of the mechanism of [JN2, Proposition 10.2].
- The cut lemmas (Lemmas 9.2, 9.8, 9.9) are routine estimates of maximal-function type (Remark 9.7). What is new, as far as we can
  tell, is their use to choose the transition set of the test functions.
- Lemma 11.1 is an elementary layer-cake estimate.
- "Apart from µ(ℝ^d) = ∞, we found no lower bound for the growth of reflectionless measures in the literature, and no work on
  Question 10.4 itself." This rests on hostile §N (version 1) and hostile B §6 (searches of 2026-12-08: the works citing JN2,
  recent surveys, the preprint [CLL], which assumes a lower bound).

## Reproducibility (`code/`)
numpy and scipy, single-threaded, 112 KB in total; each output file is next to its script. Evidence only. The scripts only print;
the output files were written by a wrapper kept in /tmp. Runtimes are wall-clock.

| Script (output `<name>_output.txt`) | Runtime | Paper | Origin |
|---|---|---|---|
| `check_virial_discrete.py` | 0.7 s | §13.2(a) | version 1 |
| `check_identity_flat.py` | 2.7 s | §13.2(b) | version 1 |
| `check_kernel_facts.py` | 8.9 s | §13.2(c) | version 1 |
| `cut_lemma_tests.py` | 8.5 s | §13.2(d) | `code_hostileB/cut_lemma_tests.py` |
| `virial_bounds_tests.py` | 1.5 s | §13.2(e) | `code_hostileB/virial_bounds_tests.py` |
| `identity_G_profile_plane.py` | 25.9 s | §13.2(f) | `code_hostileB/identity_G_profile_plane.py` |
| `sharpness_tubes.py` | 28.5 s | §13.2(g) | `code_hostileB/sharpness_tubes.py` |
| `constants.py` | < 0.1 s | §13.2(h), Remark 11.3 | `code_B/constants.py`, rewritten |
| `farcut_constants.py` | < 0.1 s | §13.2(h), §1.4 | `code_B/farcut_constants.py`, rewritten |

- Version-1 scripts. Only the paper title in the docstrings changed, and their outputs are byte-identical to version 1.
- Scripts from `code_hostileB/`.
  - Docstrings and comments use the paper numbering.
  - Printed labels changed: "Proposition 3.1" → "Proposition 10.7", "Proposition 8.1" → "Proposition 12.1", "relative" → "relative
    to main".
  - In `cut_lemma_tests.py`, the printed comparison constant "auditor A′_s" = 1 + 2^{s+6}/(1−2^{s−2}) was replaced by the constant
    1 + 9·2^{s+4}/(1−2^{s−2}) of Remark 9.7(a), with that label.
  - All test results are identical to the audit runs in `code_hostileB/*.out`.
- Scripts from `code_B/`. They were rewritten in the paper notation (A_s, η_*, C_*, λ₀, a₀, b₀; Z_s instead of Q_s). The printed
  numbers are identical to the constructor's (`farcut_constants.out`; `constants.py` re-run).
- Numbers quoted in §13.2:
  - (d): the median ratio is at most 6.9 for all test measures (Cantor ratio 0.45, s = 1.95).
    - Since revision 1 the paper separates two values at s = 1.95: the normalized length measure gives 19.3 (exact formula), and
      its approximation by 1500 equally spaced atoms, a test measure, gives 5.9.
    - The pointwise maximal-function bound holds with ratio at most 0.048.
  - (e): all contribution-to-bound ratios are below 0.41.
  - (f): the two sides are both ≈ 67.35 and differ by 1.3·10⁻⁴ after Richardson extrapolation; Main ≈ 721.48, Cross ≈ −654.13.
  - (g): the normalized cut energies lie between 1.08 and 3.1.
  - (h): A_{1.5} ≈ 4.1·10⁴, η_*(1.5) ≈ 1.0·10⁻³, λ₀(1.5) = 1344, a₀ ≈ 1.5·10⁻⁴, b₀ ≈ 6.2·10⁻⁵. For s = 1.5 and a = 0.2,
    log₁₀τ ≈ 68 and log₁₀λ ≈ 153.
- The version-1 auditors' directories `code_audit1/` and `code_audit2/` and the files `AUDIT_paper_1.md` and `AUDIT_paper_2.md`
  were not changed.

## Version 2, revision 1
- Date: 2026-12-08, 18:00 UTC.
- `main.tex` md5 **def5dd6777232e9309c7583c82ec1763**, `main.pdf` md5 **0fea57a789323a170ba1bced23183cf2**, **25 pp.**
- It applies the required fixes of the two version-2 paper audits, with the auditors' texts. `REVISIONS.md`, section "Version 2,
  revision 1", gives each change, its location, the audit it comes from, and why the combined text was chosen.

Audit record:

| Item | File (md5) | Version | Verdict / result | Required fixes | Optional suggestions |
|---|---|---|---|---|---|
| Paper audit 1, version 2 | `AUDIT_paper_1_v2.md` (7bb1a1ea21eadf31d8f9f9425760ea4f) | version 2: `main.tex` 197bbc32…, `main.pdf` e8887024… | **PASS WITH FIXES**: no mathematical error; every new statement and proof checked line by line, constants recomputed, Proposition 10.8 re-derived, flagged items 1–10 correct; PDF reproduced byte for byte | 1: R1 (§13.2(d) wording) | O1–O3; remarks on `STATUS.md` (§8) |
| Paper audit 2, version 2 | `AUDIT_paper_2_v2.md` (fe52879bb74c81849a96682b245dc6b0) | version 2: `main.tex` 197bbc32…, `main.pdf` e8887024… | **PASS WITH FIXES**: no mathematical error; the analytic core of §§9–12 re-derived independently; scope, credit, author line, metadata and build correct | 2: Fix 1 (§13.2(d) wording, = R1), Fix 2 (Proposition 12.1) | O1–O3 |
| Version 2, revision 1 | `REVISIONS.md` | `main.tex` def5dd67…, `main.pdf` 0fea57a7…, 25 pp. | the required fixes are applied: R1 = Fix 1, as one combined text; Fix 2 verbatim | R1, Fixes 1–2 | none applied |

Changes in the paper:
1. §13.2(d) (audit 1 R1 and audit 2 Fix 1). The list of tested measures now names "$1500$ equally spaced atoms" instead of
   "uniform". The sentence on the uniform measure now says two things: 19.3 is the value for the normalized length measure, the
   limit of equally spaced atoms; and its approximation by 1500 equally spaced atoms gives only 5.9 at s = 1.95, because most of
   the value comes from pairs closer than the spacing.
2. Proposition 12.1 (audit 2 Fix 2): "(this inequality holds without \eqref{eq:Ha})" after "$(3\tau)^aM\le\Lambda T^s$".

No statement, proof or constant changed. The numbering, the page of every label and the beginning of every page are as in
version 2.

Build: in /tmp, four pdflatex passes plus a fifth to confirm that the `.aux` file is stable. Passes 4 and 5 have no warnings,
no undefined references or citations and no over- or underfull boxes. The PDF metadata, the author line and the acknowledgment
line are unchanged. There are no auxiliary files in this directory, and `code/` is unchanged.

Correction of this record (audit 1 §8, records only). Flagged item 9 of version 2 lists the changed text of §§1–8, but it omits
the following passages, all checked by audit 1 and found correct:
- §1.2: S(p,t) is written with the variable u, and the definition of I_>(p,t) is new;
- §1.5, besides the last paragraph:
  - the first paragraph ("This was the starting point of this work, …");
  - the first sentence of "Light annuli";
  - the sentence introducing (LAL) ("The light annulus lemma asks for a constant instead");
  - the paragraph after (LAL) ("For 1 < s < 2, (LAL) holds …; for s ≥ 2 it is open").

Audit 1 also confirms that the statement "§§2–8: … three changes and nothing else" is exact.

## Status
**Version 2 FINAL** (see the status paragraph above; both confirmations of revision 1 PASS). (History) **Version 2: awaiting confirmation of revision 1 by both paper auditors.**

(History) Version 2 was awaiting two independent paper audits; both returned PASS WITH FIXES.
