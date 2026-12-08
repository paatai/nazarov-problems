# Status — paper/reflectionless-growth

**Current: version 2 (2026-12-08), see "# Version 2" at the end of this file. Version 2: awaiting two independent paper
audits.** Everything between this paragraph and "# Version 2" is the version-1 record, unchanged.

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
