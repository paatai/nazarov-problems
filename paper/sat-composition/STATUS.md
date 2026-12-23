# Status — paper/sat-composition

- Target: sat-composition (problem **N167** = P044-Q2).
  - Source: Nazarov and Shapiro, *On the Toeplitzness of composition operators*, Complex Var. Elliptic Equ. 52 (2007). The paper
    quotes verbatim the outline paragraph of the unnumbered Introduction (p. 2 of the authors' preprint dated December 1,
    2005; `data/pdf/P044.txt`, lines 86–92), which says that the conjectured characterization by "|φ| < 1 a.e. on ∂U" is
    false (their Theorem 3.4) and that they "have no simple alternative to offer".
  - It also quotes Shapiro, *Composition operators ♡ Toeplitz operators* (Contemp. Math. 525, 2010), p. 137: "The problem of
    characterizing those holomorphic selfmaps φ for which C_φ is asymptotically Toeplitz is, as far as I know, still open."
    On p. 136 of that paper "asymptotically Toeplitz" means strong convergence. Checked against the author-hosted offprint
    with the published pagination (kept in /tmp only; definition on p. 136, statement on p. 137).
- Answer, with the scope of `targets/sat-composition/AUDIT.md` (coordinator's verdict VERIFIED): **N167 SOLVED.**
  - Theorem A: for every holomorphic self-map φ of 𝔻 that is not a rotation and every g ∈ L²(m),
    ‖P_+(ψⁿg) − 1_{E∩O_>}ψⁿg‖ → 0, where ψ = ζ̄φ, E = {|φ| = 1} (radial limits), β is the unrestricted lower limit of the
    Julia quotient and O_> = {β > 1}. Hence lim‖S^{*n}C_φSⁿf‖² = ∫_{E∩O_>}|f∘φ|² dm for every f ∈ H².
  - Theorem B: for φ ≠ id, C_φ is SAT ⟺ S^{*n}C_φSⁿ → 0 strongly ⟺ β < 1 a.e. on E ⟺ a finite angular derivative with
    |φ′| < 1 a.e. on E ⟺ a radial limit of φ′ of modulus < 1 a.e. on E. If φ is not a rotation and these fail, then
    lim‖S^{*n}C_φSⁿ1‖² = m(E ∩ O_>) > 0.
  - No rate of convergence is claimed. Rates are listed as open (§9, Problem 1).
- Paper: `main.tex` / `main.pdf`, **revision 1, 13 pp.**, titled "Strongly asymptotically Toeplitz composition operators".
  - `main.tex` md5 b915598a2a34448d87d7437b828d565f, `main.pdf` md5 ae3de05d31f734c07575ce03a264667a.
  - The audited original (revision 0) was `main.tex` md5 65669d12a39c74b719f36a23dee34baa and `main.pdf` md5
    475212468dabf716fd115f04d8a0c28e. The changes are listed fix by fix in `REVISIONS.md`.
  - The author line is "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), with no affiliation, address or email. The PDF
    Author is "Curated by Paata Ivanisvili", the PDF Title is the title of the paper, and Creator and Producer are empty.
    hyperref is loaded with `hidelinks,hypertexnames=false`.
  - Built with three pdflatex passes (stable after the third): no errors, no warnings, no undefined references, no overfull
    or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection).
  - Structure:
    - §1: the question (verbatim quotes), known results, Theorems A and B, consequences, method, novelty and credits;
    - §2: notation, boundary values, the classical theorems (F1)–(F5) with hypotheses and references, the Schwarz–Pick
      consequence (2.1), the Julia quotient (Lemmas 2.2–2.4);
    - §3: the operators S^{*n}C_φSⁿ (Lemmas 3.1–3.3);
    - §4: sawtooth regions and the Cauchy–Carleson lemma (Lemmas 4.1, 4.2);
    - §5: the set {β > 1} (Lemma 5.1, Proposition 5.2);
    - §6: the set {β < 1} (Lemma 6.1, Proposition 6.2);
    - §7: proofs of Theorems A and B; Remarks 7.1 (operator form) and 7.2 (weighted composition operators);
    - §8: corollaries and examples ((8.1), Corollaries 8.2, 8.3, 8.6, 8.10, Remark 8.4, Lemma 8.5, Proposition 8.8,
      Examples 8.9, 8.11);
    - §9: open questions (rates; other spaces; adjoints);
    - Appendix A: numerical checks (evidence only), Tables 1 and 2.
- Written from `targets/sat-composition/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_statements.md`,
  `blind_reconstruction.md` (S1–S4), and the outputs in `code_A/`, `code_audit/`, `code_blind/`. The lemmas cited as [WAT] are
  from the companion paper `paper/wat-conjecture/` (revision 2, FINAL).
  - Required fixes of `AUDIT.md` (hostile audit R1–R4, blind S4):
    - R1 and S4 (rotations): "φ not a rotation" is a hypothesis of Corollary 8.3 (open sets V) and Corollary 8.6 (inner
      functions), and of the corresponding bullets in §1.3. Remark 8.4(a) shows it cannot be dropped: φ(z) = −z with V = 𝕋
      satisfies the other hypotheses and |φ′| ≡ 1, but C_φ is not SAT.
    - R2 ("converse of NS Theorem 3.4"): neither §1.3 nor Remark 8.4(b) calls Corollary 8.3 the converse. Remark 8.4(b) says
      exactly what is sharpened: in the setting of [NS, Theorem 3.4] the hypothesis sup_𝔻|φ′| < 1 can be replaced by
      |φ′| ≤ 1 on int J, and this weaker condition is also necessary. It also says that the literal converse is false (see
      item 3 of the list below).
    - R3 (Example 6.5 of the constructor, now Example 8.11): Example 8.11(iii) says that the proof of [NS, Theorem 3.4],
      localized to compact subarcs, covers all w ≤ 2 (including w = 2), and that Corollary 8.3 adds non-SAT for w > 2 and
      the value of the limit. Remark 8.4(c) explains the localization.
    - R4 (numerics for φ_w): Appendix A says that for φ_w the convergence is slow, of order about n^{−1/2}, and that S_n is
      still off by about 1.5·10⁻³ at n = 4096 (between 1.0·10⁻³ and 1.8·10⁻³ in Table 2). No number of correct digits is
      claimed for φ_w. Agreement to about 10⁻⁴ is claimed only for S_n minus the off-E mass.
  - Credits required by `AUDIT.md`, all in §1.5 and at the statements: Corollary 8.2 is attributed to Nazarov and Shapiro
    ([NS, Propositions 3.1 and 3.2]); in Corollary 8.6 the non-SAT statement is [NS, Theorem 3.3] and (8.7) is [NS, (17)];
    the "if" half of Corollary 8.3 is said to follow also from the method of [NS, Theorem 3.4] (Remark 8.4(c)). Lemmas 2.2
    and 2.3 are [WAT, Lemma 2.2] and [WAT, Lemma 4.1]; Lemma 5.1 is called a variant of [WAT, Lemma 5.1]; the sawtooth
    regions are credited to Privalov.
  - Credits added in revision 1 (paper audits): the special cases of Remark 7.2 with |φ| < 1 a.e. and with φ(0) = 0 are
    attributed to Salehi Sarvestani [Sa, Propositions 3.1 and 3.2], and [Sa] is cited in §1.2 (audit 1 C1, audit 2 C3);
    Lemma 8.5 is identified as the classical inequality that Nazarov and Shapiro quote from Littlewood's *Lectures on the
    Theory of Functions*, Theorem 215 (audit 2 C4); §1.2 says that the proofs of Theorems A and B do not use the main
    theorem of [WAT], which is used only in the illustration after Corollary 8.10 (audit 1 P1).
  - Novelty: Theorems A and B are "new as far as we can tell". §1.5 says: "The paper [LMMN] investigates strong asymptotic
    Toeplitzness of weighted composition operators; we could read only its abstract." Remark 7.2 ends: "We do not know
    whether this remark is contained in [LMMN]." The value of the limit and the bound arccos|φ(0)|/π in Corollary 8.6, and
    the "only if" half and the limit in Corollary 8.3, are "new as far as we know".
  - Classical theorems are stated with their hypotheses in §2.3: (F1) Fatou's theorem with the Poisson representation
    [ABR, Theorems 6.13 and 6.39] (6.13 added in revision 1, audit 1 O5); (F2) Julia–Carathéodory [CM, Theorem 2.44], [Sh1, Ch. 4]; (F3) Egorov [Fo, Theorem 2.33];
    (F4) Carleson's embedding theorem [Du, Theorem 9.3]; (F5) Cauchy's theorem, global form [Ru, Theorem 10.35]. Also cited:
    Littlewood subordination [Sh1, Ch. 1]; boundary values of H² functions [Du, Ch. 2] and [Du, Theorem 2.2]; continuity of
    Poisson integrals [ABR, 1.17]; Schwarz reflection [Ru, Theorem 11.14]; Löwner's lemma [Lö], [Po, Proposition 4.15] (its
    one-line Fourier proof is included in Proposition 8.8).
- Not claimed: any rate of convergence or uniformity in φ; anything about H^p (p ≠ 2), Bergman spaces or adjoints (listed as
  open in §9); the contents of [LMMN] beyond its abstract.

## Numbering: constructor (`constructor_A.md`) → paper
| constructor_A.md | paper |
|---|---|
| (F1)–(F7) of §0, lower semicontinuity of β | (F1)–(F5) of §2.3, Lemma 2.2 (= [WAT, Lemma 2.2]), Lemma 2.3 (= [WAT, Lemma 4.1]), Lemma 3.3 (uses [NS, Theorem 2.2]) |
| (F8) Littlewood's partial-sum inequality | Lemma 8.5 (with a proof) |
| Lemma 1.1, Lemma 1.2, Lemma 1.3 | Lemma 3.1, Lemma 3.3, Lemma 3.2 |
| Lemma 2.1, Lemma 2.2 | Lemma 4.1, Lemma 4.2 |
| Lemma 3.1, Proposition 3.2 (with Remark 4.4) | Lemma 5.1, Proposition 5.2 (stated for g ∈ L²) |
| Lemma 4.1 | Lemma 2.4 |
| Lemma 4.2, Proposition 4.3 (with Remark 4.4) | Lemma 6.1, Proposition 6.2 (stated for g ∈ L²) |
| Theorem A (with Remark 5.3), Theorem B | Theorem A (stated for g ∈ L²), Theorem B; proofs in §7 |
| Remark 5.1 | §1.3 (text after Theorem B), §1.4 |
| Remark 5.2 | Remark 7.1 (strengthened, see the list below) |
| Corollary 6.1, 6.2, 6.3, Proposition 6.3′, Corollary 6.4, Example 6.5 | Corollary 8.2, 8.3 (with Remark 8.4), 8.6, Proposition 8.8, Corollary 8.10, Example 8.11 |
| §7 (numerics), ledger A19 (rates) | Appendix A, §9 Problem 1 |

## Contents and status of the results
Numbering is as in the compiled paper (unchanged in revision 1). "Verified" refers to `AUDIT.md`: the hostile audit together
with the blind reconstruction S1–S4. "BEYOND" means beyond the verified list; both paper audits checked these items on
revision 0 (see the list below).

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quotes of [NS, Introduction, p. 2 of the preprint] and [Sh2, p. 137]; definition [Sh2, p. 136] | from the sources (`data/pdf/P044.txt`, lines 86–92; the offprint of [Sh2]); the locator "Introduction" (unnumbered in the preprint) replaces "§1" since revision 1 (audit 2 C1) |
| §1.2 | Known results: [NS] Propositions 3.1, 3.2, Theorems 3.3, 3.4 (with ‖φ′‖_∞ = sup_𝔻\|φ′\|, p. 15 of the preprint), Theorem 2.2, §2 Remark (c); [WAT] (two lemmas, not its main theorem, in the proofs of Theorems A and B); [CN] (described through [CL, Theorem 1.3]); [CL]; [Sa]; [LMMN] (abstract only) | checked against `P044.txt` (lines 339, 606, 618, 654, 815–819), the arXiv version of [CL] (arXiv:1308.2214, /tmp only) and the full text of [Sa] (/tmp only); [CN] and [LMMN] from their abstracts; [Sa], the locator "p. 15 of the preprint" and the sentence on [WAT] added in revision 1 (audits 1 C1, C2, P1; audit 2 C2, C3) |
| Thm A | For non-rotations and all g ∈ L²(m): P_+(ψⁿg) − 1_{E∩O_>}ψⁿg → 0; the limit formula (1.2) | verified (constructor Theorem A and Remark 5.3; blind S1); NEW as far as we can tell (with the [LMMN] hedge) |
| Thm B | (a)–(e) equivalent for φ ≠ id; the limit m(E ∩ O_>) > 0 when they fail and φ is not a rotation | verified (constructor Theorem B and Lemma 1.2; blind S2); NEW as far as we can tell; the §1.3 sentence "depends only on E and on β restricted to E" carries the qualifier "for φ other than the identity" since revision 1 (audit 1 M2) |
| §1.4 | Local-frequency heuristic n(β − 1) | heuristic, called so in the text |
| (2.1) | 1 − \|g(z)\| ≥ (1 − \|z\|)(1 − \|a\|)/(1 + \|a\|\|z\|) | from [WAT, (2.1)] |
| Lemmas 2.2, 2.3 | β lower semicontinuous, O_> open, E_fin ⊂ E, E ∖ E_fin ⊂ O_>, φ′ = βζ̄φ on E_fin; {β = 1} null for non-rotations | VERIFIED in `targets/wat-conjecture/AUDIT.md` ([WAT, Lemmas 2.2 and 4.1]) |
| Lemma 2.4 | J → β nontangentially at every point of E_fin | verified (constructor Lemma 4.1) |
| Lemma 3.1 | S^{*n}C_φSⁿf = P_+(ψⁿ(f∘φ)); ‖T_n1‖² = Σ_{k≥n}\|\widehat{φⁿ}(k)\|² | verified (constructor Lemma 1.1); the second formula is used in [NS, proof of Theorem 3.4] |
| Lemma 3.2 | Dual-norm formulas for P_+ and P_− | verified (constructor Lemma 1.3); standard |
| Lemma 3.3 | For φ ≠ id: SAT ⟺ T_nf → 0 for all f (via [NS, Theorem 2.2]) | verified (constructor Lemma 1.2) |
| Lemma 4.1 | Geometry of the sawtooth regions Ω(K, h); arc length σ on ∂Ω ∩ 𝔻 is a Carleson measure (constant 1 + √2) | verified (constructor Lemma 2.1) |
| Lemma 4.2 | Cauchy–Carleson inequality (4.3) | verified (constructor Lemma 2.2; the hostile audit checked the index argument, including pinched regions and V = 𝕋); the written index argument follows the constructor's radial deformation |
| Lemma 5.1, Prop 5.2 | \|φ(z)\| < \|z\| on boxes at points of O_>; ‖P_−(1_Kψⁿg)‖ → 0 | verified (constructor Lemma 3.1, Proposition 3.2, Remark 4.4) |
| Lemma 6.1, Prop 6.2 | Egorov compacta with J < 1 − η on a sawtooth region; ‖P_+(1_Kψⁿg)‖ → 0 | verified (constructor Lemma 4.2, Proposition 4.3, Remark 4.4) |
| §7 | Proofs of Theorems A and B | verified (constructor §5); the choice ε = min{δ/2, m(E_η)/2}, needed for Lemma 6.1, is made explicit |
| Remark 7.1 | T_{ψⁿ}^*T_{ψⁿ} → T_{1_{E∩O_>}} and T_n^*T_n → C_φ^*T_{1_{E∩O_>}}C_φ, both in the strong operator topology | BEYOND (constructor Remark 5.2 has the weak operator topology and not the second statement) |
| Remark 7.2 | Weighted composition operators M_uC_φ, u ∈ H^∞ ∖ {0}, φ ≠ id: SAT ⟺ C_φ SAT; limit ∫_{E∩O_>}\|u\|²\|f∘φ\|² dm | BEYOND (proved, checked by both paper audits); the special cases \|φ\| < 1 a.e. (W SAT) and φ(0) = 0 (W SAT ⟺ \|φ\| < 1 a.e.) are due to Salehi Sarvestani [Sa, Propositions 3.1 and 3.2], credited since revision 1 (audit 1 C1, audit 2 C3); the [LMMN] hedge is kept |
| (8.1) | β(ζ) = \|φ′(ζ)\| where φ continues analytically across ζ and \|φ(ζ)\| = 1 | verified in substance (step "β on V" of constructor Corollary 6.2) |
| Cor 8.2 | φ(0) = 0, φ not a rotation: β > 1 on 𝕋, limit ∫_E\|f∘φ\|², SAT ⟺ m(E) = 0 | KNOWN ([NS, Propositions 3.1, 3.2]), credited; verified (constructor Corollary 6.1); the bound β > 1 is [WAT, Remark 5.6] |
| Cor 8.3 | Open V, φ not a rotation, continuous on 𝔻 ∪ V, \|φ\| = 1 on V, \|φ\| < 1 a.e. off V: limit ∫_{V∩{\|φ′\|>1}}\|f∘φ\|²; SAT ⟺ \|φ′\| ≤ 1 on V | verified (constructor Corollary 6.2; blind S4 with the rotation exclusion, R1); "if" half also by the method of [NS, Theorem 3.4] (credited); "only if" half and the limit new as far as we know; since revision 1 the abstract states the criterion with "other than rotations" and "radial limits of modulus less than 1 almost everywhere off V" (audit 1 M1), and the first §1.3 bullet takes V the interior of an arc J ≠ 𝕋 (audit 1 M3) |
| Remark 8.4 | (a) φ(z) = −z; (b) precise sharpening of [NS, Theorem 3.4], literal converse false; (c) "if" half by the localized proof of [NS, Theorem 3.4] | (a) from blind S4 and hostile R1; (b), (c) see items 3 and 4 of the list below; (c) is labelled as a sketch of an alternative proof since revision 1 (audit 2 O3) |
| Lemma 8.5 | Σ_{k≤N}\|\widehat{F∘ω}(k)\|² ≤ Σ_{k≤N}\|\hat F(k)\|² for ω(0) = 0 | KNOWN (classical: Nazarov and Shapiro quote it as a corollary of Littlewood's subordination theorem, from Littlewood's *Lectures on the Theory of Functions*, Theorem 215, and derive (8.7) from it in [NS, proof of Theorem 3.3]; the text says so since revision 1, audit 2 C4; constructor (F8)); the three-line proof via Littlewood subordination is BEYOND as written (checked by both paper audits) |
| Cor 8.6 | Inner non-rotations: (a) limit ∫_{O_>}\|f∘φ\|², so lim Σ_{k≥n}\|\widehat{φⁿ}(k)\|² = m(O_>); (b) automorphisms: m(O_>) = arccos\|a\|/π; (c) m(O_>) ≥ arccos\|a\|/π, not SAT | verified (constructor Corollary 6.3; blind S3); non-SAT is [NS, Theorem 3.3] and (8.7) is [NS, (17)], credited; the limit and the bound new as far as we know |
| Prop 8.8 | Direct proof of the bound via J_φ = Q(ω)J_ω and Löwner's lemma | verified (constructor Proposition 6.3′; the blind proof of S3 is of the same kind) |
| Example 8.9 | (a) S_c: O_> = {cos t > 1 − c} ∪ {1}, limit arccos(1 − c)/π for c < 2 and 1 for c ≥ 2; (b) b_r²: m(O_>) = arccos(max{−1, (3r² − 1)/(2r)})/π > arccos(r²)/π | BEYOND (β for S_c is [WAT, Example 7.2(b)]); Table 1 has numerics for (a) |
| Cor 8.10 | m(E ∖ E_fin) > 0 ⇒ not SAT, lim‖T_n1‖² ≥ m(E ∖ E_fin) | verified (constructor Corollary 6.4); the illustration with the Blaschke product of [WAT, Example 7.5] (β ≡ ∞ there; BEYOND in [WAT], checked by both of its paper audits) uses the main theorem of [WAT], the only place where it is used, as §1.2 says since revision 1 (audit 1 P1) |
| Example 8.11 | Outer φ_w = e^{−wH}, H the Herglotz integral of χ = cos²t on \|t\| < π/2: closed form (8.12) of β on V, g < π, (i) SAT ⟺ w ≤ 2, (ii) the limit for w > 2 lies in (0, 1/2] and equals 1/2 for large w (threshold 2π/(4 − π) ≈ 7.32 numerically), (iii) relation to [NS, Theorem 3.4] | closed form, g < π, (i), (ii) verified (constructor Example 6.5); the written antiderivative is BEYOND as worded (closed form checked against quadrature to 2·10⁻¹⁴ in `code/closed_form_check.py`); (iii) see item 3 of the list below; w* ≈ 1.418 and the threshold 7.32 are numerical and say so |
| §9 | Problems 1–3 (rates; other spaces; adjoints) | open questions; [NS, §4] and [CN] cited for adjoints; since revision 1 the claim in Problem 1 that ‖T_n1‖ can decay arbitrarily slowly is proved in the text by the auditors' example φ = zG (item 10 of the list below; audit 1 P2, audit 2 P1) |
| Appendix A | Tables 1 and 2 and the other checks | evidence only; every number copied from the outputs in `code/` (checked line by line) |

## Statements beyond the verified list
Both paper audits checked items 1–9 on revision 0 and found each of them correct and fully proved, or labelled (audit 1 §2,
audit 2 §4.7). Revision 1 adds the credit to [Sa] for the special cases of item 2 (audit 1 C1, audit 2 C3), the statement
that the inequality of item 7 is classical (audit 2 C4), and the label "sketch" for the alternative proof in item 4 (audit 2
O3). Item 10 is the auditors' own text, added in revision 1; it needs confirmation by the paper audits.
1. Remark 7.1: strong (not only weak) operator convergence T_{ψⁿ}^*T_{ψⁿ} → T_{1_{E∩O_>}} for non-rotations, from Theorem A
   applied to u ∈ H² and multiplication by ψ̄ⁿ (modulus ≤ 1, modulus 1 on E); hence T_n^*T_n → C_φ^*T_{1_{E∩O_>}}C_φ strongly.
2. Remark 7.2: for u ∈ H^∞ ∖ {0} and φ ≠ id, M_uC_φ is SAT if and only if C_φ is SAT. The non-SAT direction: if S^{*n}WSⁿ1 → v,
   then v_n = 1_{E∩O_>}ψⁿu → v, v = ψv, |v| = 1_{E∩O_>}|u|, so ψ = 1 on a set of positive measure, and the boundary function of
   φ(z) − z vanishes there ([Du, Theorem 2.2]), so φ = id.
3. The literal converse of [NS, Theorem 3.4] is false, rigorously (Remark 8.4(b), Example 8.11(iii)): the Fourier coefficients of
   χ are O(k⁻³) (χ′ absolutely continuous, χ″ of bounded variation), so φ_w and φ_w′ are continuous on 𝔻̄; φ_w satisfies the
   hypotheses of [NS, Theorem 3.4] with J = E_0 except possibly ‖φ_w′‖_∞ < 1; and ‖φ_w′‖_∞ ≥ sup_V|φ_w′| = w/2. For w = 2,
   C_{φ_2} is SAT and ‖φ_2′‖_∞ ≥ 1. (The audit's examples were the identity map and numerics for w ∈ (1.42, 2]; the identity does
   not satisfy the hypotheses of [NS, Theorem 3.4] with J ≠ 𝕋, so it is not used.) The numerical statement for w ∈ (w*, 2] is
   kept and labelled numerical.
4. Remark 8.4(c): on each compact subarc of V there are only finitely many points with |φ′| = 1, because q = zφ′/φ is
   holomorphic near V and equals |φ′| on V; so the proof of [NS, Theorem 3.4] applies after excising small arcs. The audit
   states that the "if" half follows from NS's method; this written argument is new.
5. Example 8.9: (a) the value arccos(1 − c)/π (c < 2), 1 (c ≥ 2), for S_c, larger than arccos(e^{−c})/π; (b) the formula for
   b_r², with r² − (3r² − 1)/(2r) = (1 − r)²(2r + 1)/(2r) > 0, showing that equality in Corollary 8.6(c) fails in general.
6. Example 8.11: the written evaluation of the integral for β (the substitution θ = τ − x, the decomposition of
   cos²(θ + x)/(1 − sin θ) and its antiderivative). The result (8.12) is the constructor's closed form.
7. Lemma 8.5: the three-line proof (F_N = partial sum; (F − F_N)∘ω vanishes to order N + 1 at 0; Littlewood subordination).
8. Corollary 8.3, proof: the reflection is done with a continuous logarithm L of φ on the convex set D ∩ 𝔻̄ and
   [Ru, Theorem 11.14] applied to iL after a Möbius map (the constructor used the reflection formula and Morera).
9. Corollary 8.10, illustration: for the Blaschke product B of [WAT, Example 7.5], O_> = 𝕋 and ‖T_nf‖ → ‖f∘B‖ for every f,
   although T_n → 0 weakly.
10. §9, Problem 1 (revision 1; audit 2's S-P1 with the closing clause of audit 1's P2): if φ = zG with G outer, |G| = e^{−h}
   on 𝕋 and 0 < h ≤ 1 a.e., then m(E) = 0, so the limit is 0 by Corollary 8.2, while T_n1 = Gⁿ and
   ‖T_n1‖² = ∫_𝕋 e^{−2nh} dm ≥ e^{−2} m{h < 1/n}, which tends to 0 as slowly as we like for a suitable h, since |G| on 𝕋 can
   be prescribed. Audit 2 checked this text (its "Check of S-P1").

## References
Nineteen items ([Sa] added in revision 1). Bibliographic data was checked on Crossref (DOIs as printed), the mEDRA DOI
registry ([Sa]), arXiv, publisher pages or the source itself; no item was invented.
- [NS]: quotes and theorem numbers checked against the preprint text `data/pdf/P044.txt` (outline paragraph lines 86–92;
  §2 Remark (c) line 339; Propositions 3.1, 3.2 lines 606, 618; Theorem 3.3 line 654; (17) line 692; the meaning of ‖·‖_∞
  line 815; Theorem 3.4 line 817; the choice of the compact subarc J_1 and van der Corput's lemma on pp. 17–18 of the
  preprint; Theorem 2.2; §4). Page numbers in the paper are those of the preprint, as stated there. Crossref:
  doi:10.1080/17476930601065342.
- [Sh2]: p. 136 (definition) and p. 137 (open problem) checked against the author-hosted offprint with the published
  pagination 117–139 (PDF kept in /tmp only). Crossref: doi:10.1090/conm/525/10366.
- [CL]: Crossref (doi:10.1080/17476933.2013.836189, CVEE 59 (2014), no. 10, 1351–1362). Theorem 1.3 (non-identity
  automorphisms: C_φ and C_φ^* are not SAT, combining [NS] and [CN]) checked against arXiv:1308.2214 (/tmp only).
- [CN]: Crossref (doi:10.1016/j.jmaa.2013.06.030, JMAA 408 (2013), no. 2, 541–546). Only the abstract was readable (the
  publisher's PDF was not accessible); the paper describes its result through [CL, Theorem 1.3].
- [LMMN]: Crossref (doi:10.1080/17476933.2023.2196417; CVEE 69 (2024), no. 7, 1195–1213; published online 2023). **Only the
  abstract could be read**; the full text was not accessible. The novelty statements are hedged accordingly (§1.5, Remark 7.2).
- [Sa] (added in revision 1, audit 1 C1, audit 2 C3): M. Salehi Sarvestani, *Toeplitzness of weighted composition
  operators*, Math. Anal. Contemp. Appl. 2 (2020), no. 1, 1–8, doi:10.30495/MACA.2020.679850. The DOI is registered with
  mEDRA, not with Crossref, and resolves to the journal's article page. The mEDRA record gives the author, the title, the
  journal, volume 2, issue 1, April 2020; the journal's page metadata gives pages 1–8; the article's header reads "Volume 2,
  Issue 1, 2020, pp. 1-8". Propositions 3.1 and 3.2 were read in the article PDF (/tmp only) and match the text of
  Remark 7.2: Proposition 3.1, W = C_{ψ,φ} is SAT with zero symbol if |φ| < 1 on the circle; Proposition 3.2, if φ ≠ z,
  φ(0) = 0, ψ ≠ 0 and W is SAT, then |φ| < 1 a.e.
- Literature search for novelty: the works citing [NS] (21 items, from the hostile audit, re-listed for this paper through a
  bibliographic index) were checked by title and abstract; none characterizes the SAT composition operators for φ(0) ≠ 0.
  [Sa] treats the weighted case with |φ| < 1 and with φ(0) = 0; both paper audits found it independently. It has nothing for
  φ(0) ≠ 0, so the novelty statements are unaffected (audit 1 C1).
- [BH], [Lö], [LP], [ABR], [Po], [Sh1]: Crossref (DOIs as printed). The pages 621–630 of [BH] are as in the reference list
  of [NS].
- [CM]: CRC Press, 1995. [Du]: Pure and Applied Mathematics, vol. 38, Academic Press, 1970. [Fo]: 2nd ed., Wiley, 1999.
  [Pr]: 2nd ed., Deutscher Verlag der Wissenschaften, 1956. [Ru]: 3rd ed., McGraw-Hill, 1987. [DLMF]: §18.12 online.
- [WAT]: the companion paper `paper/wat-conjecture/` (FINAL), cited as "Curated by Paata Ivanisvili, The WAT conjecture for
  composition operators, preprint, 2026". Its numbering was checked against its compiled revision 2: §2.2, (2.1),
  Lemma 2.2, Lemma 4.1, Lemma 5.1, Remark 5.6, Example 7.2(b), Example 7.5.
- Theorem numbers in books, and their sources:
  - [Ru, Theorems 10.35 and 11.14] (Cauchy's theorem, global form; Schwarz reflection) checked against independent sources
    quoting the third edition.
  - [Du, Theorem 9.3] (Carleson embedding): cited so by the constructor and the blind reconstruction, and corroborated by
    citing works.
  - [Du, Theorem 2.2] (log|f| ∈ L¹ for f ≢ 0 in the Nevanlinna class, so the boundary function is nonzero a.e.):
    corroborated by a citing paper (Sánchez-Pérez and Szwedek, J. Fourier Anal. Appl. 29 (2023), article 26, quoting
    "[Duren], Theorem 2.2" for this statement) and by the blind reconstruction.
  - [ABR, 1.17, Theorems 6.13 and 6.39], [CM, Theorem 2.44], [Sh1, Ch. 1, Ch. 4], [Fo, Theorem 2.33], [Po, Proposition 4.15]: the same
    citations as in [WAT], where both paper audits found them corroborated.
  - [LP], [Pr], [Lö]: cited for the theorems named after their authors (through [WAT, Lemma 4.1]), for the sawtooth regions,
    and for Löwner's lemma; their contents were not checked.

## Reproducibility (`code/`)
Copies of the scripts and outputs of `targets/sat-composition/code_A/`, `code_audit/` and `code_blind/` (120 KB in total). All
are single-threaded (`OMP_NUM_THREADS=1`; the line was added to `sup_scan.py`, `closed_form_check.py` and
`outer_prediction_grid.py`, which use only numpy, scipy and pocketfft) and write only to standard output. Their comments use
the constructor's numbering (for example "Example 6.5" is Example 8.11 here, "Cor. 6.2" is Corollary 8.3). Evidence only.
Rerun for this paper with outputs identical to the stored ones: `sat_check.py`, `outer_check.py`, `sup_scan.py`,
`closed_form_check.py`, `outer_prediction_grid.py` (about 6 s in total).
- `sat_check.py` → `sat_check_out.txt`: automorphisms and degree-2 Blaschke products (Table 1, first six rows).
- `outer_check.py` → `outer_check_out.txt`: the outer maps φ_w, w = 1, 3, 4, 5, 10 (Table 2; w = 1 in the text).
- `closed_form_check.py`, `sup_scan.py`, `outer_prediction_grid.py`: the closed form (8.12), max_𝕋|φ_w′| and w* ≈ 1.418,
  the predictions m{β > 1} on a grid (w = 2.2: about 0.006).
- `singular_inner_check.py` → `singular_inner_check_out.txt` (hostile audit): the S_c rows of Table 1 (Laguerre recursion,
  checked against mpmath and the FFT).
- `products_check.py` → `products_check_out.txt` (hostile audit): singular inner factors with an atom inside or outside E;
  φ_w at w = 2 (S_16384 = 0.0010) and w = 2.2 (S_16384 = 0.0073, off-E mass 0.0011); f = 1 + z for automorphisms with
  |a| = 0.3 and 0.6 (agreement 4.1·10⁻⁵ and 1.4·10⁻⁵ at n = 16384).
- `cantor_outer_check.py` → `cantor_outer_check_out.txt` (hostile audit): the Cantor-type set with 63 gaps (124 components of
  E ∩ O_> at w = 1; S_16384 − P = 0.0029, off-E mass 0.0033, P = 0.0437).
- `multiarc_outer_check.py` → `multiarc_outer_check_out.txt` (hostile audit): an outer map whose set E has 7 arcs.
- `sat_numerics.py` → `sat_numerics_out.txt` (blind reconstruction): automorphisms, a singular inner function, outer maps,
  a Blaschke product, and the bound m(O_>) ≥ arccos|φ(0)|/π for 2000 random Blaschke products of degrees 1 to 5.
- `cantor_check.py` → `cantor_check_out.txt` (blind reconstruction): an outer map whose set E is a 32-arc Cantor-like set.

## Audit record
- Revision 0 (2026-12-08): written against `targets/sat-composition/AUDIT.md` (N167 SOLVED), with all required fixes (R1–R4
  and the S4 rotation exclusion) and the required credits. `main.tex` md5 65669d12a39c74b719f36a23dee34baa, `main.pdf` md5
  475212468dabf716fd115f04d8a0c28e, 13 pp.
- Paper audit 1 (`AUDIT_paper_1.md`, on revision 0; md5 values matched): **PASS WITH FIXES.** No gap in any proof. Required:
  M1 (abstract: the arc criterion needs "not a rotation" and |φ| < 1 a.e. off V), M2 (§1.3: "for φ other than the
  identity"), M3 (§1.3, first bullet: J ≠ 𝕋), C1 (credit Salehi Sarvestani 2020 in §1.2 and Remark 7.2, new bibitem),
  C2 ("p. 15 of the preprint"), P1 (§1.2: only the proofs of Theorems A and B avoid the main theorem of [WAT]), P2
  (Problem 1: prove "can decay arbitrarily slowly"). Optional: O1–O5. Scripts in `code_audit1/`.
- Paper audit 2 (`AUDIT_paper_2.md`, on revision 0; md5 values matched): **PASS WITH FIXES.** No mathematical error and no
  gap. Required: C1 (§1.1: the outline quote is in the preprint's unnumbered Introduction), C2 (= audit 1 C2), C3 (= audit 1
  C1, with its own sentence for Remark 7.2), C4 (Lemma 8.5 is the classical inequality that Nazarov and Shapiro quote from
  Littlewood), P1 (= audit 1 P2, with the lower bound). Optional: O1–O4. Scripts in `code_audit2/`.
- Revision 1 (2026-12-08; `REVISIONS.md`): every required fix of both audits applied with the auditors' replacement texts,
  merged where both audits address the same passage (Remark 7.2: audit 2's sentence followed by audit 1's; Problem 1:
  audit 2's text followed by audit 1's closing clause). Optional suggestions taken, wording only: audit 1 O2, O3, O4, O5;
  audit 2 O2, O3, and O4 (this file). Not taken, because they add content: audit 1 O1 and audit 2 O1. Theorem statements,
  proofs and numbering are unchanged; 13 pp. `main.tex` md5 b915598a2a34448d87d7437b828d565f, `main.pdf` md5
  ae3de05d31f734c07575ce03a264667a.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 b915598a…, main.pdf md5 ae3de05d…, 13 pp.).
Credit as recorded in `targets/sat-composition/AUDIT.md`: Theorems A and B new as far as we can tell (hedged with respect to Lindström et al. 2023,
closed access); Nazarov–Shapiro and Salehi Sarvestani credited for the special cases; N167 SOLVED; rates open. Marked final 2026-12-07 21:19 PT. Nothing in the verified list was weakened; the only hedges are
the novelty sentence on [LMMN] (abstract only, kept unchanged) and the R4 wording of the numerics. The paper is not final.

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 f761d5f86c88cff0f88071919690016f (before: b915598a2a34448d87d7437b828d565f), `main.pdf` 13 pages, md5 129d597a1ae58d4bbccb27c25affde9f (before: ae3de05d31f734c07575ce03a264667a); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
