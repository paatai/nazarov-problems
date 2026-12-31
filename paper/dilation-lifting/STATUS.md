# Status — paper/dilation-lifting

- Target: dilation-lifting (P051-Q1; problem N104).
  - The question is whether the sharp dimensional dilation inequality (1.3) of Bobkov and Nazarov, *Sharp dilation-type
    inequalities with fixed parameter of convexity* (Zap. Nauchn. Sem. POMI 351 (2007), 54–78), can be derived from the
    dimension-free inequality (1.1)/(1.2) of Nazarov, Sodin and Volberg. More generally: can (K_κ) be derived from (LC)?
  - The authors' passage is quoted verbatim in §1.2, from `data/pdf/P051_bobkov.txt`, lines 24–40 (§1, pp. 54–55 of the
    Zapiski version). The quote matches `problems/N104-…/problem.tex`.
- Answer of this paper: **partial** (N104 is solved since 30 December 2026, 12:21 PT, see the last note of this file), with the scope of `targets/dilation-lifting/AUDIT.md` (coordinator's conclusions of 08:14 and 10:51 PT).
  - The question is made precise by five classes of derivations: (Cyl), (Lin), (Push), (1D+) and (Mix⁺).
  - Cylinder liftings are exact and never change κ (Theorem A).
  - No (Lin) or (Push) derivation gives (K_κ) for κ > 0, in particular not (1.3) (Theorem B, Jensen barrier).
  - For 0 < κ < 1, no (Mix⁺) gap certificate reaches (BG_κ) at the extremal measure, in particular at the cone minus a slab;
    the optimum is attained (Theorem C = Theorem 7.6).
  - For κ < 0 the gamma mixture is lossless at the extremal measure; the naive mixture lemma is false; certificates reach
    (BG_κ) in several classes; half-lines suffice (Theorem D).
  - **Open:** Conjecture H (Conjecture 8.11, numerical evidence only), and derivations outside the classes (§1.5, §10).
  - The abstract, §1.4–1.5, §8.5 and §10 all say this.
- Paper: `main.tex` / `main.pdf`, **21 pp.**, titled "Deriving dimensional dilation inequalities from the log-concave one:
  liftings, barriers and gap certificates".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with
    Creator and Producer empty.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
    `main.tex` md5 5d44969a770349953e9bb53c3fdebfcf, `main.pdf` md5 6dbca33bf4b02fb5759a37a5c5239760.
  - The only mention of companies or software agents is the required last line before the bibliography.
- Written from `targets/dilation-lifting/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `constructor_B.md`, `audit_hostile.md`,
  `audit_hostile_B.md`, `blind_reconstruction.md` and `blind_reconstruction_B.md`.
  - Fixes applied:
    - A2: μ(A_δ) > 0 and Dirac masses (Props 3.5, 4.2).
    - A3: the extremal clause needs 0 < |A_δ| < |K|; the cone equality is derived from BN §6 together with the cylinder lemma
      (Theorem B, discussion after Lemma 2.4).
    - A8: cite [DT] Prop. 8.2, monotone C² maps only (Remark 4.3).
    - F1: Remark 3.4(e) of constructor B is withdrawn, and the fairness remark says the opposite (Remark 7.9(2)(ii)).
    - F2: Prop. 8.7 is titled "(BG_κ) for two-piece V on the line"; for b < 0 the monotone part is used, not the gamma mixture.
    - F3: attainment is not claimed for the per-piece δ′ extension (Remark 7.8(b), §1.4).
    - F4: Lemma A.1 is proved in the appendix, with "compare [Bor74, Theorem 2.2]".
    - F5, F7, F8: numerical bounds are called numerical, not certified (§7.1 after Prop. 7.3, §9). The value of the second
      example of Remark 6.3 is the one on (−∞, 10).
    - F6: Remark 8.10 uses a Fatou argument and says "right extensions".
  - Literature tags: Theorem A(a) KNOWN ([BM, Lemma A.3], NSV's Claim, [DT, Prop. 8.1]). Theorem A(b) and Theorem D(a) are
    elementary consequences of known facts. Theorem B (elementary), Theorem C, Theorem D(b), (c) and the duality of §7 are "new as
    far as we can tell".
- Not claimed:
  - Lemma M′ (A6). It is reported only as a numerical finding (Remark 6.3), and A7 (the conditional theorem built on it) is not
    included.
  - Remark 3.4(e) of constructor B (withdrawn).
  - That Theorem 7.6 covers nonlinear combinations of the premises (said explicitly in Remark 7.9(2)(ii)).
  - Strong duality (§10, problem 3 says only weak duality is proved).
  - Attainment for the per-piece δ′ extension.
  - Certification of any number in §9.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the verdicts in `AUDIT.md`: A1–A5 and A8 (first pass); constructor B
items (second pass; constructor numbering in brackets). "BEYOND" means beyond the verified list: these items need a blind check by
the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.2 | Verbatim quote of BN, §1, pp. 54–55; Question 1.3 | from the source (`data/pdf/P051_bobkov.txt`, ll. 24–40) |
| Thms 1.1, 1.2 | (LC) [NSV §1, BN (1.2)]; (K_κ) [BN Thm 1.1] with μ(A_δ) > 0 | cited; checked against the NSV source and the BN text |
| §1.3, §3 (Defs 3.1–3.3, 3.6, 3.7) | The classes (Cyl), (Lin), (Push), (1D+), (Mix⁺); admissible sets 𝓑_b; (BG_κ) | verified (first-pass formalization; constructor B Def. 2.1). BEYOND: the wording of Def. 3.6 as written |
| Lemma 3.4 | (a) (LC) at a boundary gap with relative cores; (b) monotone bound λ(B′) ≤ δλ(J) | verified [Facts 1.1, 1.2] |
| Prop. 3.5 | Reduction of (K_κ), n = 1, to (BG_κ) via [DT] Lemmas 3.1–3.3, Props 4.4, 5.1 and BN Lemma 4.2 | verified [§1 reduction]. BEYOND: the wording as written (Step K ⊂ K′, Dirac case) |
| Lemma 3.8, Remark 3.9 | Certificate bound μ(B′) ≤ 1 − val; scope of (Mix⁺) | verified [(2.1), Remark 2.1] |
| Thm A(a) = Lemma 4.1 | Cylinder lemma: Ã_δ = K̃ ∩ P⁻¹(A_δ) | KNOWN; verified (A1) |
| Thm A(b) = Prop. 4.2 | (1.3) in ℝ^N for all bodies ⟺ (K_{1/N}) for all 1/N-concave measures | verified (A2, with fixes). BEYOND: written details (closure step via Lemma 2.3(d); K₀ ⊂ K′) |
| Remark 4.3 | (Push) in dimension one: only affine maps among monotone C² diffeomorphisms [DT Prop. 8.2] | verified (A8, with fixes) |
| Thm B = Thm 5.1 | Jensen barrier for (Lin) and (Push); strictness for κ > 0 and 0 < μ(A_δ) < 1 | verified (A3, with fixes). BEYOND: the cube example after Thm 5.1 |
| Remark 5.2 | What Thm 5.1 does not cover; example (i) with relative cores | explanatory. BEYOND: example (i) (elementary) |
| Prop. 6.1, (6.2) | ν_κ = ∫E_{s/m} γ_m(ds); (Lin) lossless at the extremal sets; (Mix) value S(δb); the gamma mixture of a general μ | verified (A4) [Prop. 3.1(a)] |
| Prop. 6.2 | Naive mixture lemma false: √2(π+2)/8 < 10/11 | verified (A5); new AFAWCT |
| Remark 6.3 | Strengthened lemma (M′) fails: (i) Bessel closed form, 0.9075152… < 10/11 at R = 5; (ii) 0.99883251… < 0.99888901… | numerical finding (hostile audit values; recomputed by `code/check_values.py`). The formula in (i) is from the hostile audit, BEYOND as written |
| Prop. 7.1, Cor. 7.2 | Weak duality (D1)–(D3); set duals; the class 𝓕 | verified, hostile only [Props 2.2, Cor. 2.3] |
| Prop. 7.3 | Reduction of (D1) to log-affine pieces via [FGu, Thm 2] | verified, hostile only [Prop. 2.4, wording F5] |
| Prop. 7.4 | κ < 0: Φ = Φ⁺ = S(δb) at the extremal measure | verified [Prop. 3.1] |
| Prop. 7.5 | Gap-level Jensen barrier; (a) monotone density; (b) bound with ℓ_max; κ = ½ example 0.6036 | verified [Prop. 3.2 and both bullets] |
| Thm C = Thm 7.6 | 0 < κ < 1: no (Mix⁺) certificate reaches (BG_κ) at ν_κ; Φ⁺ attained, hence < φ_κ(S(b)) | verified (hostile B + blind B) [Thm 3.3]; new AFAWCT. BEYOND: the written attainment argument (homeomorphism LC(K) → 𝒫([0,c]), Helly, usc Λ, no atom at c) |
| Lemmas 2.5, 2.6 | Log-concavity of tails; equality cases of (LC) at a gap on a bounded interval | ingredients of [Thm 3.3] (blind B: "an exponential piece cannot be completed log-concavely"). BEYOND: written proofs |
| Cor. 7.7 | The cone minus a slab: no (Mix⁺) certificate for the marginal reaches (BG_{1/n}) | verified [Thm 3.3 + cone] |
| Remark 7.8 | (a) κ = 1; (b) per-piece δ′ (no-certificate part); (c) n-dimensional pieces for cylinder sets; (d) coverings degenerate | verified, hostile only [Remark 3.4(a)–(d)]. BEYOND: written details of (b) (the identity x* = δb + (1−δ)s = δ′b′ + (1−δ′)s) |
| Remark 7.9 | Fairness: scope; coverings; premises for sets ⟺ 𝓑_b; signed relaxation is the dual of (Mix⁺); set-adapted decompositions tautological for κ > 0 | from hostile audit B (fairness section, F1). BEYOND: the written arguments of (2)(ii) and (2)(iii) |
| Lemma 8.1 | Combination lemma (monotone part + remainder satisfying its own (BG_κ)) | verified [Lemma 4.1] |
| Lemma 8.2, Remark 8.3 | Transport decomposition (Lemma T); (a)–(f) | verified [Lemma 5.1]; remarks hostile only [Remarks 5.2] |
| Prop. 8.4 | Level splitting val(c), 0 ≤ c ≤ p(b) | verified [Prop. 5.3]. BEYOND: the formulation with x_m ∈ [α, β] (mode possibly at an end) |
| Cor. 8.5 | Small cap | verified, hostile only [Cor. 5.4] |
| Example 8.6 | Exact rationals at the second counterexample; margin 366739335600/3334370474077037 ≈ 1.0998757·10⁻⁴ | margin verified by hostile B (+1.0998758e−4). BEYOND: the exact fractions (`code/check_values.py`) |
| Prop. 8.7 | (BG_κ) for V = max(1 − εx, 1 + ax) on ℝ; example 0.663358 vs 0.662252 | verified [Prop. 5.5, title per F2] |
| Lemma 8.8, Cor. 8.9 | Right-truncation transfer; half-lines suffice; truncations of two-piece V | verified [Lemma 5.6, Cor. 5.7] |
| Remark 8.10 | Right extensions do not help for κ > 0 | verified, hostile only, with F6 [Remark 5.8]. BEYOND: the written Fatou formulation with interval masses and the closing contradiction via Lemma 2.1(c) |
| Conj. 8.11 | Conjecture H on half-lines; known cases; first open cases | open; numerical evidence only |
| §9 | Numerics: values in the text; size of the barrier for κ = ½, ⅓ (two implementations); κ < 0 LP tests; scans of 360 + 1296 configurations | numerical, not certified (constructor B §§5.3, 5.4, 6; hostile B N2–N4; the 1296-configuration three-piece scan was not repeated independently) |
| §10 | Open problems, Conjecture H first | open |
| Lemma A.1 | Weak closedness of log-concave laws on [0, c] | BEYOND (own proof; hostile B suggested citing Borell 1974, Thm 2.2) |
| Lemmas 2.1–2.4 | Means and χ_κ; Borell's description and affine images; cores; extremal measures and the cone | standard / cited. BEYOND: written proofs of Lemma 2.2(b) (via compact sets) and Lemma 2.3(d) |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Lemma A.1: weak closedness of the log-concave probability measures on [0, c] (Dirac masses included), as proved in the
   appendix.
2. Theorem 7.6(c), the attainment argument as written. It covers the homeomorphism LC(K) → 𝒫([0,c]) onto its image, the
   compactness and Helly steps, the upper semicontinuity of Λ, and the absence of atoms of λ₀ at b and c.
3. Lemmas 2.5 and 2.6, as written: log-concavity of tails up to u₂; equality cases of (LC) at a gap on a bounded interval,
   including the exclusion of exponential pieces.
4. Remark 7.8(b): the proof details for pieces with their own δ′ (the guaranteed core [b′, t), the identity
   x* = δb + (1−δ)s = δ′b′ + (1−δ′)s, and the case analysis).
5. Remark 7.9(2)(ii) and (iii):
   - the premises for sets are equivalent to B′ ∈ 𝓑_b (choice λ = γ1_{(y,b)});
   - the signed-relaxation description of the (Mix⁺) bound;
   - set-adapted decompositions are tautological for κ > 0.
6. Remark 8.10, as written: the Fatou formulation with interval masses, the splitting of pieces at c, val = Z·val₀ + 1 − Z,
   and the contradiction with Theorem 7.6 via Lemma 2.1(c).
7. Proposition 8.4 with x_m ∈ [α, β] (the mode may be an end of K, i.e. V monotone).
8. Example 8.6: the exact rational values of G(b), μ(J), ∫_J(p − p(b))₊ and φ₋₁(G(b)), and the exact margin.
9. Proposition 3.5 and Definition 3.6 as worded (K ⊂ K′ for a supporting convex set K′; the list of what (1D+) does not use).
10. Proposition 4.2, written details: the step K₀ ⊂ K′, the use of Lemma 2.3(d) to pass to closed bodies, and the construction
    of K̃ with Q = [−½, ½]^m.
11. The cube example after Theorem 5.1 and example (i) of Remark 5.2.
12. Lemma 2.2(b) (affine images, via compact sets) and Lemma 2.3(d) (cores relative to int C and cl C).
13. Remark 6.3(i): the closed form e^{1/(2R)}K₁(1/(2R))/(2(1+R)) (from the hostile audit; recomputed numerically against
    quadrature).

## References
Twelve items.
- [BN] was checked against `data/pdf/P051_bobkov.txt`:
  - the quote (ll. 24–40, pp. 54–55) and the definition of A_δ (p. 54);
  - the endpoint form and universal measurability (§2, p. 57);
  - (1.4), Theorem 1.1, Lemma 3.1 and Borell's description (pp. 59–60), Lemma 3.3, Lemma 4.2, (4.6)–(4.7), §6.
- [NSV] was checked against `data/src/P020/main.tex`:
  - the §1 Proposition (Geometric KLS lemma);
  - the Remark at the end of §1 (log-concave measures; limits of projections of volumes);
  - the Claim in §1 (core of a cylinder ⊂ cylinder over the core).
- [DT] (`paper/dilation-transport/main.tex`): Lemma 2.1, Lemma 2.2, Lemma 2.4, Lemmas 3.1–3.3, Prop. 4.4, Prop. 5.1, Theorem 1.2,
  Prop. 8.1 (Steps 1–2), Prop. 8.2. The numbering was checked in the source.
- [BM]: checked against arXiv:1405.2961 v1 (kept in /tmp, not in the repository). There the cylinder lemma, in enlargement form,
  is Lemma 5.3. The published numbering "Lemma A.3" (Probab. Surv. 13 (2016) 57–88, DOI 10.1214/14-PS238 per Crossref) is taken
  from the audits; the published PDF could not be fetched.
- [FGu] Theorem 2 (n = 1, s = 0 case): statement as reported by hostile audit B (`audit_hostile_B.md`), not re-read from the
  source.
- [Bor74] Theorem 2.2: cited as "compare", following hostile audit B (F4); not inspected.
- [Fra], [Bob07], [Kla], [LS], [Tsu], [Bor75]: bibliographic data as in `paper/dilation-transport` and
  `problems/N104-…/problem.tex`. The content attributions ([Fra] Theorem 1, the remarks after it, s-affine extremals;
  [Bob07] Theorem 4.1 and the tensorization remark) follow hostile audit B's literature section.

## Reproducibility (`code/`)
`code/check_values.py` (Python 3, standard library and mpmath; single-threaded, under 1 s). Its output is
`code/check_values_output.txt`. It recomputes:
- the constant √2(π+2)/8 of Prop. 6.2 (closed form and quadrature);
- Remark 6.3(i): Bessel form against quadrature for R ∈ {2, 3, 4, 5, 10, 30, 100, 1000}; the inequality holds at R = 2 and
  fails for the other values;
- Remark 6.3(ii): 0.99883250946715175… against 900000/901001 = 0.99888901344171649…;
- Example 8.6 in exact rational arithmetic;
- the example after Prop. 8.7, by the closed form and by quadrature of the gamma mixture;
- the bound 0.6036 after Prop. 7.5.

The numerics of §9.2–9.3 (cutting-plane duals, LP tests, scans) are reported from `targets/dilation-lifting/code_B/` and
`code_auditB/` and were not rerun for the paper.

## Status
**FINAL** (passed two independent paper audits; audit 1 PASS on round 1, audit 2 PASS on round 2 — the only round-2 change is the
abstract range 0<κ<1 it asked for; main.tex md5 cdf69155…, main.pdf md5 2f09aecb…, 21 pp.). All required changes of both audits are applied
(see `REVISIONS.md`). Not inspected by the audits (hosting sites block automated access): [BM] published numbering, [Bor74] Thm 2.2,
[Bob07] Thm 4.1. Marked final 2026-12-07 12:35 PT.

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 838774cf64ebb7af4cbdac877506632a (before: cdf69155c2b34a497ac3c6a865dbeadd), `main.pdf` 21 pages, md5 e09d2ba3096dd17192e0d016ae4f6c8b (before: 2f09aecbbaf9b194b729a0ad4c303c1d); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.

**Later result (30 December 2026, 07:01 PT; the paper stays FINAL and is not changed).** The sharp inequality follows from the dimension-free one for all convex bodies in all dimensions, already from the one for discs in the plane (`paper/dilation-averages`, version 1.0, final; `targets/dilation-averages/AUDIT.md`). In this derivation the dimension-free inequality only returns averages of the definition of A_δ, and it can be left out; the exponent 1/n comes from the known proof by localization in dual form. N104 was labelled solved, as a remark about a method, from 06:53 PT to 10:26 PT on 30 December 2026; then it was set back to partial, because this derivation does not need the dimension-free inequality; since 12:21 PT it is solved by another derivation, see the last note of this file. So the last sentence of Section 1.5 (Question 1.3 remains open) is out of date, and problem (4) in Section 10 has the answer yes in this sense. The derivation lies outside of the classes of this paper, and the theorems of the paper stay as they are. The dilation inequality for κ-concave measures with κ < 0 follows in the same way, so Conjecture 8.11 is no longer needed for a derivation; as a statement about decompositions it is open.

**Later result (30 December 2026, 12:21 PT; the paper stays FINAL).** N104 is **solved, the answer is yes**, since 30 December 2026, 12:21 PT (commit d4d7849f9; votes 3 of 3, `catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`), by a new theorem: `targets/dilation-self-improvement-3/AUDIT.md`. (1.1), used for half-space cuts of convex bodies in all higher dimensions, gives the Brunn–Minkowski inequality for convex bodies with the exponent 1/n, by a change of scale; the known reduction to segments then gives (1.3). For the volume alone the Brunn–Minkowski inequality can take the place of (1.1); for homogeneous measures on cones (1.1) in all dimensions is necessary and sufficient. New paper: `paper/dilation-homogeneous` (final, version 1.0). Question 1.3 has the answer yes. Conjecture H is still open; it is not needed. No theorem of this paper changes: the new derivation applies (1.1) to auxiliary bodies and is not an average over liftings of A. *Dated note in the printed text (12:29 PT):* The end of Section 1.5 says now that the first part of Question 1.3 has a positive answer, by `dilation-homogeneous`, Theorem 1.1, and what this derivation does not do: it does not apply (1.1) to sets made from A and does not treat (K_κ) for general κ. Problem (4) in Section 10 points to this note. The new sentences were not read by the paper auditors. No theorem, no proof and no number of a statement changed; version number and status stay. `main.tex` md5 9ab17b2793531a05fcf76f7ec760a9e2 (before: 838774cf64ebb7af4cbdac877506632a), `main.pdf` 21 pages. Exact old and new text: `REVISIONS.md`.

**Dated note (30 December 2026, 12:48 PT; version number and status unchanged).** `paper/dilation-homogeneous` is final (version 1.0, two independent paper audits, commit feecf0353). In the bibliography entry [Hom] the word "(draft)" is removed; nothing else in the text changed. `main.tex` md5 f74aea12afb18da0757f68fd4f6f874c (before: 9ab17b2793531a05fcf76f7ec760a9e2), `main.pdf` 21 pages. Old and new text: `REVISIONS.md`.

**Correction (31 December 2026, 14:12 PT; version number and status unchanged).** Six references to [DT] (`paper/dilation-transport`) had the numbers of the version of 7 December 2026. In the present version of that paper (version 5) the one-dimensional theorem is Theorem 1.9 (it was 1.2), and Propositions 8.1 and 8.2 are Propositions 10.1 and 10.2. The statements are the same. Corrected: after Theorem A, in Section 1.6, in the proof of Lemma 2.2, in the proof of Proposition 3.5, after Lemma 4.1 and in Remark 4.3. The other numbers of [DT] that this paper quotes (Lemmas 2.1, 2.2, 2.4 and 3.1–3.3, Propositions 4.4 and 5.1, Section 4) are still right. The sections above keep the old numbers. Nothing else in the text changed. `main.tex` md5 81912fff2cec102adc65945d8fa348f5 (before: f74aea12afb18da0757f68fd4f6f874c), `main.pdf` 21 pages; three runs, no errors, no undefined references, no overfull boxes; old and new PDF compared word by word. Old and new text: `REVISIONS.md`.
