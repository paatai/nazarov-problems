Curated by Paata Ivanisvili

## Version 1.1 (00:21 PT, 22 December 2026): status sentences; the paper stays FINAL

The question about the disc (Question 4) is answered on the problem sheet N147 (`targets/disc-capacity-2/AUDIT.md`). Changed: half a sentence on the scope in Section 1.4; a dated note at the end of Section 7 states the result and compares it with the interval. Reference [N147] added.

No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
12 pages. `main.tex` md5 `bd288f777b535d9d055f91abf015f6d3`, `main.pdf` md5 `c123a46b7121e4a392875bde25f1ec2c`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the audited text: `main.tex` md5 `c20309c00fe36f407fc6477ae105fd59`, `main.pdf` md5 `546ed67c61ef1d2f2f2f11aa73783fb4`; its record follows.

# Status — paper/sublevel-logarithmic-potentials

- Target: sublevel-logarithmic-potentials (problem N146; the second pass recorded in `targets/mini-observations/AUDIT.md`).
  - The source is A. Borichev, F. Nazarov and M. Sodin, *Lower bounds for quasianalytic functions, II. The Bernstein
    quasianalytic functions*, Math. Scand. 95 (2004), no. 1, 44–58 (doi:10.7146/math.scand.a-14448), arXiv:math/0301217.
    The passage is §6.2 "Potential theory approach", p. 57 of the journal version.
  - §1.1 quotes the passage verbatim, from "A minute's reflection suggests …" to "… to treat this problem by means of
    potential theory." (checked against the journal PDF and against the arXiv TeX source, l. 732–753; both kept in /tmp
    only). The quotation follows the journal version ("A minute's reflection", single quotes around ideal and asymptotic);
    the arXiv source has "A minute reflection", and the sentence after the quotation says so. The whole passage is on
    p. 57; the disc version ("One can also ask a similar question replacing the unit interval by the unit disk") is on
    p. 58 and is cited there (Question 4).
  - Every page number cited from [BNS] is a printed page of the journal version, and the bibliography entry says so
    (hostile N146 F5): §2, p. 46 (polynomial spreading lemma with |I| ≤ |E|^{1/(2−c)+ε}, 0 < ε < (1−c)/(2−c), |E| <
    κ(δ_0, ε, c_0), and the improvement to |I| ≤ |E|^{c+ε} for intervals E); p. 47 ("ideal statement" with |I| ≤ |E|^c 2^{1−c},
    "too good to be true"); §3, p. 50 (comparison lemma); §6.2, p. 57 (the Problem); p. 58 (the disc). All checked
    against the page headers of the journal PDF.
- Answer, with the scope of `targets/mini-observations/AUDIT.md` (coordinator's verdict on Theorem S, 2026-12-08 13:43 PT):
  **N146 SOLVED with the sharp order.** For fixed c ∈ (0,1) and δ ≥ δ_0 > 0 the minimal length of {u ≤ −cδ} over
  admissible u with |{u ≤ −δ}| = |E| small is of exact order |E|^c(log(1/|E|))^{−2(1−c)}, with lower constant depending on
  (c, δ_0) and upper constant depending on (c, δ).
  - Proved in the paper: Theorem 1.1(a) (lower bound, Theorem S of blind 1), Theorem 1.1(b) (examples at every fixed δ,
    with the general-δ computation), Corollary 1.2 (the |E|^{c+ε} bound expected by BNS), Corollary 1.3 (no bound
    κ|E|^c(log(1/|E|))^{−p} with p < 2(1−c); in particular the log-corrected form fails), Theorem 1.4 (the dependence on δ_0).
  - Not claimed: the uniform-in-δ bound (Theorem S′ sketched in `audit_hostile_N146_S.md` §7, unaudited) appears only as
    Question 1, and §1.4 Scope says "we do not decide whether a lower bound uniform in all δ > 0, such as
    κ(c)|E|^c min{1, δ/log(1/|E|)}^{2(1−c)}, holds". Optimal constants (Question 2), polynomials attaining the order
    (Question 3) and the disc (Question 4) are open. The second proof (blind 2) and the BNS route (constructor B) are
    sketched only (Remarks 6.1, 6.2) and are not used.
- Paper: `main.tex` / `main.pdf`, **revision 1**, **12 pp.**, titled "Sublevel sets of logarithmic potentials on an
  interval: the sharp order" (short title "Sublevel sets of logarithmic potentials").
  - Revision 1: `main.tex` md5 **c20309c00fe36f407fc6477ae105fd59**, `main.pdf` md5 **546ed67c61ef1d2f2f2f11aa73783fb4**
    (398211 bytes). The changes are listed in `REVISIONS.md` and summarized in the section "Revision 1" below.
  - Revision 0 (commit 44485466, audited): `main.tex` md5 1707fb6e4fdab926eda747181ad0659b, `main.pdf` md5
    bfc007c37f75bb65c8455f4c14786ade.
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), with no affiliation, address or
    email. The PDF Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty; Title is the paper title.
    Since revision 1, `\pdfsuppressptexinfo=-1` (guarded by `\ifdefined`) removes the PTEX.* keys from the PDF.
    hyperref is loaded with `hidelinks` and `hypertexnames=false`. Theorem-like environments share the equation counter,
    numbered within sections; Questions 1–4 are numbered separately.
  - Revision 1 was built with four pdflatex passes in /tmp (`nice -n 10`, `timeout 600`), all with exit code 0.
    - The log has no warnings, no undefined references or citations, and no over- or underfull boxes. Only `main.pdf`
      was copied back.
    - A second four-pass build from the same `main.tex` in another /tmp directory gives a PDF that differs only in
      /CreationDate, /ModDate and /ID.
    - The numbers of all labelled items and equations are the same as in revision 0 (the `.aux` files were compared).
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), in the required wording. A search of `main.tex`, the PDF text, `code/` and this file
    for company, product and lab names and for email addresses finds nothing else.
  - Structure (pages of the compiled PDF):
    - §1 (pp. 1–4): §1.1 the problem (verbatim quotation); §1.2 setting (Riesz measure (2π)^{−1}Δu, admissible functions,
      the harmonic-summand example [MO, §2], [MO, Proposition 2.1, Theorem 2.2, Corollary 2.3]); §1.3 Theorem 1.1, the
      two-sided bound for Φ_{c,δ}(s), Corollaries 1.2, 1.3, Theorem 1.4; §1.4 discussion (relation to the polynomial lemmas,
      method, examples, credits, related work, scope); §1.5 organization;
    - §2 (pp. 4–5): (P1), (P2), Lemmas 2.1–2.4, Remark 2.5;
    - §3 (pp. 5–6): Lemma 3.1, Lemma 3.2 ((3.3)), proof of Theorem 1.1(a), Remark 3.4, proof of Corollary 1.2;
    - §4 (pp. 7–10): (4.1), Lemma 4.2 ((4.3), (4.4)), Lemma 4.5 ((4.6), (4.7)), Lemma 4.8 ((4.9)), Proposition 4.10, proofs
      of Theorem 1.1(b) ((4.11)), Corollary 1.3 and Theorem 1.4(b), Remarks 4.12 (incomplete polynomials), 4.13 (heuristic);
    - §5 (p. 10): proof of Theorem 1.4(a);
    - §6 (pp. 10–11): Remarks 6.1 (second proof; titled "a sketch"), 6.2 (the route of BNS; titled "a sketch"),
      6.3 (polynomials);
    - §7 (p. 11): Questions 1–4; Acknowledgments; references (13 items, pp. 11–12).
    - Page shifts in revision 1: Theorem 1.4 is now on p. 3 (was p. 2), Lemma 3.2 on p. 6 (was p. 5), and §4 starts on
      p. 7 (was p. 6).
- Written from `targets/mini-observations/`: `AUDIT.md` (N146 sections), `constructor_B_N146.md` (md5 fef02414…),
  `audit_hostile_N146.md` (fb080644…), `blind_reconstruction_N146.md` (blind 1, 757b4e98…), `audit_hostile_N146_S.md`
  (1b0c4b64…), `blind_reconstruction_N146_S.md` (blind 2, 1038478e…); all md5 values agree with `AUDIT.md`. Companion paper
  `paper/mini-observations/` ([MO], FINAL). Numbering map (source → paper):
  - Blind 1: (P1) maximum principle → (P2); Lemma 0.1 → Lemma 2.1 (with the explicit formula for g and its harmonicity);
    Lemma 0.2 → Lemma 2.2 (proof changed, hostile S F1); (P4) → Lemma 2.3; (P2) Frostman and (P3) cap K ≥ |K|/4 → replaced by
    Lemma 2.4, with Remark 2.5 (item 1); Lemma 1.1 → Lemma 3.1; Lemma 1.2 → Lemma 3.2 ((3.3)); Theorem S → Theorem 1.1(a),
    proved in §3; Corollary 1.4 (= H1) → Corollary 1.2; H2 → Theorem 1.4(a), proved in §5; §3 construction and Lemma 3.1 →
    (4.1) and Lemma 4.2; Lemma 3.2 → Lemma 4.5; Lemma 3.3 → Lemma 4.8; Proposition 3.4 (t ∈ [c,1]) → Proposition 4.10 (all
    t > 0); Theorem 3.5 (δ = 1) → Theorem 1.1(b) (every δ > 0) and Corollary 1.3; Remark 3.6 → Remark 4.13; Remark 3.7 → not
    included.
  - Constructor B: Theorem 1 and Corollary 5.2 → Corollary 1.2 (proved here through Theorem 1.1(a)) and Remark 6.2 (the
    constructor's route, sketched); Lemmas 3.1–3.5, 4.1–4.5 and §5 → Remark 6.2 only; Theorem 2 → Theorem 1.4(a) (the paper
    uses the explicit polynomial of blind 1 H2, not the constructor's Weierstrass construction); Fact E → Lemma 2.3 (proof
    by Jensen's formula); Theorem 3 ((1)–(2), (7.1), (a), (b) and the failure for p < 2(1−c)) → Lemma 4.2, Theorem 1.1(b),
    Corollary 1.3 (the constant 1200δ^{2(1−c)} of (b) is replaced by the writer's constant, item 2); §8 → Questions.
  - Blind 2: Part A (S2) → Theorem 1.1(b) (limit (2δ/e)^{2(1−c)}), the Green-function identity in Remark 4.12 (stated, not
    used) and Theorem 1.4(b) (the order δ_0^{2(1−c)}); Part B (S1) → Remark 6.1 (sketch, constants quoted).
  - Hostile S §7 (Theorem S′) → Question 1 only.

## Audit fixes and where they are applied
From `audit_hostile_N146.md` §7:
- F1 (null set in the exceptional set): Remark 6.2, B_n = {|u_n − u| > η} ∪ {u = −∞} ∪ {u_n = −∞}, "whose measure tends to 0".
- F2 (attribution of the measure): Remark 4.12 (ν_m/(1−m) is the Mhaskar–Saff extremal measure for w(x) = x^{θ/(1−θ)},
  θ = m [MS, Example 1, (3.4)], the case of Lorentz's incomplete polynomials [Lo]; the restricted range [θ², 1] is due to
  Kemperman–Lorentz [KL] and Saff–Varga [SV], see [MS, p. 72]; [ST] for the general theory); §1.4 "The examples" and Credits
  ("The measures used in Theorem 1.1(b) are classical"); abstract ("the extremal measures of Lorentz's incomplete
  polynomials, with an atom added at the endpoint 0"). The novelty claimed is the use of these measures for the Problem.
- F3 (related work): §1.4 "Related work": [ELS, Theorem 2.1] (checked in the article: sharp upper bound for
  max_{[−1,1]} exp(U^μ + c) when U^μ + c ≤ 0 on a set of measure ≥ 2 − s, μ a probability measure), [Br], [An1], [An2],
  and the sentence "Neither [ELS] nor [Br] contains a two-level comparison of the type of the Problem".
- F4 (wording): the paper nowhere says "answers the question as posed". It says that Corollary 1.2 proves the bound
  |E|^{c+ε} that BNS expected (abstract, Credits), that Theorem 1.1 determines the order for every fixed c and δ (§1.3), and
  that the lower constant is uniform in δ ≥ δ_0 while the upper constant depends on δ (paragraph after Theorem 1.1).
- F5 (source description): the bibliography entry [BNS] and §1.1 (journal page numbers; the arXiv variant of the first
  sentence).
- F6 (optional, BNS Lemma 3.3 for λ > 1): not applicable; the paper does not reproduce the polynomial lemmas.

From `audit_hostile_N146_S.md` §9 and the coordinator's fix list in `AUDIT.md`:
- F1 (Bernstein–Walsh without the extended maximum principle): Lemma 2.2, η-trick on the bounded sets
  G_r = {|z| < r} \ [0,1] and (P2) only.
- F2 (sharpness at general δ): Proposition 4.10 for every t > 0 (with the factor exp(12e^{−t/m})), Theorem 1.1(b) for every
  δ > 0, Step 3 of its proof (limit (2δ/e)^{2(1−c)}). The constructor's Theorem 3(b) is not used (item 2).
- F3 (continuity of m ↦ |E_m|): Step 2 of the proof of Theorem 1.1(b) (joint continuity of (m, x) ↦ u_m(x) and strict
  monotonicity in x; s_m → 0; s_{1/2} ≥ (4/27)e^{−2δ}; intermediate value theorem).
- F4 (δ-dependence of the upper constant): Theorem 1.1(b) (constant (e⁴/4)^c(δ+3)^{2(1−c)}), the two-sided display for
  Φ_{c,δ}(s) and the sentence after it, §1.4 Scope, Question 1.
- F5 (numerics, log-space algebra check): `code/check_lower_bound.py` checks Lemma 3.2 in 60-digit arithmetic for
  δ_0 ∈ [10^{−3}, 10^3], so the check is not vacuous for small δ_0. Evidence only.
- F6 (Ransford citation): the proof of Lemma 2.4 avoids both cap K ≥ |K|/4 and Frostman's theorem. In revision 0,
  Remark 2.5 cited them as [Ra, Theorem 5.3.2(c)] and [Ra, Theorem 3.3.4]. Since revision 1 it cites them as
  [Ra, p. 138] and [Ra, §3.3], locations verified against the book (item 7 and the section "Revision 1").

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (hostile audits and blind reconstructions, with the
coordinator's verdicts of 2026-12-08 13:04 and 13:43 PT).

| Item | Statement | Source in target files | Status |
|---|---|---|---|
| §1.1 | verbatim quotation of [BNS, §6.2] (p. 57); arXiv variant | journal PDF, arXiv TeX l. 732–753 | checked against the source |
| §1.2 | admissible u; Riesz measure (2π)^{−1}Δu; harmonic summand [MO, §2]; [MO, Prop. 2.1, Thm 2.2, Cor. 2.3] | constructor B §2; hostile N146 §4.1 | checked against the FINAL [MO] |
| Thm 1.1(a) | \|F_{cδ}\| ≥ κ\|E\|^c(log(1/\|E\|))^{−2(1−c)}, κ = 4^{−c}e^{−2/δ_0}/32, δ ≥ δ_0, 0 < \|E\| ≤ e^{−2} | blind 1 Theorem S; hostile S; blind 2 S1 (other method) | verified |
| Thm 1.1(b) | F_δ(u) = [0,s] for s ≤ (4/27)e^{−2δ}, \|F_{cδ}\| ≤ (e⁴/4)^c(δ+3)^{2(1−c)}s^c(log(1/s))^{−2(1−c)}; limit (2δ/e)^{2(1−c)} | constructor B Thm 3; blind 1 Thm 3.5; blind 2 S2; hostile S F2–F4 | verified; explicit constant and threshold by the writer (item 2) |
| Cor. 1.2 | \|E\|^{c+ε} for \|E\| ≤ s_0 = min{e^{−2}, (e²ε²κ/16)^{2/ε}} | constructor B Thm 1, Cor. 5.2; blind 1 Cor. 1.4 | verified; s_0 computed by the writer |
| Cor. 1.3 | no bound with p < 2(1−c); log-corrected bound fails | constructor B Thm 3; hostile N146 §4.6; blind 1 Thm 3.5 | verified |
| Thm 1.4(a) | polynomial examples with F_δ = [0,a], \|F_{cδ}\| ≤ 2a; κ and s_0 depend on δ_0 | constructor B Thm 2; blind 1 H2 | verified; revision 1: in the proof, the instance of ψ for Thm 1.1(a) is extended by 1 on (e^{−2},1] and s′ = e^{−2} is used (statement unchanged) |
| Thm 1.4(b) | κ′ ≤ (2δ_0/e)^{2(1−c)} | blind 2 (κ ≍ δ_0^{2(1−c)}); `AUDIT.md` | consequence of Thm 1.1(b); formulation by the writer (item 3) |
| Lemma 2.1 | g = arccosh((\|w−1\|+\|w+1\|)/2); log\|2z−1\| ≤ g ≤ 2√dist | blind 1 Lemma 0.1 | verified; explicit formula standard |
| Lemma 2.2 | Bernstein–Walsh u ≤ μ(ℂ)g | blind 1 Lemma 0.2; hostile S F1 | verified; proof by the η-trick (F1) |
| Lemma 2.3 | potential of the arcsine distribution | constructor B Fact E; blind 1 (P4) | verified; proof by Jensen's formula (writer) |
| Lemma 2.4, Rem. 2.5 | probability measure ν on compact K ⊂ ℝ with U^ν ≥ log(\|K\|/4) on ℂ | replaces blind 1 (P2), (P3); hostile S F6 | proved in the paper (item 1); revision 1: Rem. 2.5 adds that the lemma implies cap K ≥ \|K\|/4 and is the potential-level form of the contraction argument |
| Lemma 3.1 | two-constants estimate | blind 1 Lemma 1.1 | verified |
| Lemma 3.2 | spreading lemma for potentials, (3.3) | blind 1 Lemma 1.2 | verified |
| §3, Rem. 3.4 | 8-adic stopping time; role of δ_0 | blind 1 Theorem S | verified; Remark 3.4 by the writer |
| Lemma 4.2 | ν_m, μ_m, C_m; u_m = 0 on [m²,1]; (4.3) | constructor B Thm 3 (1)–(2); blind 1 Lemma 3.1 | verified |
| Lemma 4.5 | ρ-parametrization (4.6), ψ and ψ′ (4.7) | blind 1 Lemma 3.2 | verified |
| Lemma 4.8 | u_m = m log x + Θ(ρ); A_m; Θ(R) − Θ(ρ) ≤ 12x/m | blind 1 Lemma 3.3 | verified |
| Prop. 4.10 | A_m e^{−t/m} ≤ x_t ≤ min{m²e^{−t/m}, A_m e^{−t/m}e^{12e^{−t/m}}}; 4e^{−4}m² ≤ A_m ≤ 16e^{−2}m², A_{1/2} = 4/27 | blind 1 Prop. 3.4; hostile S F2 | verified for t ∈ [c,1]; all t > 0 per F2; bounds for A_m by the writer (elementary) |
| Rem. 4.12 | incomplete polynomials; external field Q; Green-function identity (not used) | hostile N146 F2; blind 2 Part A | attribution checked in [MS] (item 6) |
| Rem. 4.13 | heuristic | blind 1 Remark 3.6; [MO, Remark 2.4] | labelled heuristic, not used |
| Rem. 6.1 | second proof (sketch) with κ = (1−c)e^{−(1−c)/2}τ_0^{2(1−c)}/(32e(3−2c)) | blind 2 Part B | sketch only (item 4); revision 1: titled "a second proof; a sketch", Cartan-type estimate credited to [Ca, Théorème III] |
| Rem. 6.2 | the route of BNS (sketch) | constructor B §§3–5; hostile N146 F1, §1 (slips of the source) | sketch only (item 5); revision 1: labelled a sketch in its title and last sentence (paper audit fixes F1, R1), missing factor 2 located |
| Rem. 6.3 | spreading and comparison for polynomials; [MO, Remark 2.5] | — | proved in the paper (item 3); revision 1: P ≢ 0 |
| Questions 1–4 | uniformity in δ; optimal constant; polynomials; the disc | hostile S §7; [BNS, p. 58] | open |
| `code/` | three scripts | — | evidence only |

## Items flagged for the paper auditors (revision 0)
1. **Lemma 2.4 (writer's replacement for cap K ≥ |K|/4 and Frostman's theorem).** The measure is the image of the arcsine
   distribution on [0, k] under the generalized inverse τ of σ(x) = |K ∩ (−∞, x]|; the proof uses |x − τ(t)| ≥ |σ(x) − t| and
   Lemma 2.3. Blind 1 used (P2) and (P3) with Ransford's book instead. Lemma 2.3 is proved by Jensen's formula (constructor B's
   Fact E uses a different computation).
2. **Constants in Theorem 1.1(b).** The constant (e⁴/4)^c(δ+3)^{2(1−c)}, valid for every m ∈ (0, ½], and the threshold
   s ≤ (4/27)e^{−2δ} are the writer's; they follow from x_t ≤ m²e^{−t/m}, A_m ≥ 4e^{−4}m² and A_{1/2} = 4/27 (Proposition 4.10)
   and the inequality mL_m < δ + 3 (Step 1). Constructor B's Theorem 3(b) (constant 1200δ^{2(1−c)} under m(4 + 2 log(1/m)) ≤ δ)
   is neither used nor cited. The limit (2δ/e)^{2(1−c)} agrees with blind 2 and hostile S §5. `code/check_examples.py` checks
   the constant, the threshold, mL_m < δ + 3 and the limit.
3. **Writer's formulations**, each proved in the paper: the explicit s_0 of Corollary 1.2; Corollary 1.3 for every
   p < 2(1−c) and the remark "For p = 0 and δ > (log 2)/c, Corollary 1.3 is contained in [MO, Theorem 2.2]"; the general ψ in
   Theorem 1.4(a); Theorem 1.4(b) (blind 2 and `AUDIT.md` record that κ ≍ δ_0^{2(1−c)} is the correct order; the inequality
   κ′ ≤ (2δ_0/e)^{2(1−c)} is derived here from Theorem 1.1(b)); Remark 3.4; Remark 6.3 (the spreading statement for polynomials
   with |I| < 2^{1−c}κ_1|E|^c(log(2/|E|))^{−2(1−c)}, and the comparison inequality for the sets 𝓔_P(δ) of [BNS, §3]).
4. **Remark 6.1** rests on blind 2 Part B (rated VALID in `AUDIT.md`), which is not reproduced. The remark states the method,
   the scale D = min{(1−c)δ/(8L), ½}² and the constant of blind 2, says "We do not give the details", and nothing depends on it.
5. **Remark 6.2** is a sketch of constructor B's proof of Theorem 1 (rated VALID by hostile N146; blind 1 proved H1 by the route
   of this paper). The three slips of the source it mentions are those listed by constructor B (§3) and confirmed by hostile
   N146 (§1). The reduction "replacing δ by a number larger than (1−c)δ" and the exponents t = c + ε/3, γ = ε/3 are the
   writer's summary of constructor B §5, not a complete proof.
6. **Citations checked in this run** (third-party texts kept in /tmp only): [BNS] (journal PDF and arXiv source); [ELS,
   Theorem 2.1]; [MS, Example 1, (3.4)] and [MS, p. 72] (the restricted range is credited there to Kemperman–Lorentz and
   Saff–Varga); [MO] (FINAL companion, title and numbers). [Lo], [KL] and [SV] are cited for their content as described in
   [MS] and in hostile N146 F2; they were not read. [An1] and [An2] are described by title and abstract only; [Br] by its
   abstract; [ST] is cited without a theorem number.
7. **Ransford.** The book was not accessed in this run; its numbers were checked only against secondary sources. [Ra,
   Theorem 2.3.1] (maximum principle) and [Ra, Theorem 3.3.4] (Frostman) are also the numbers used in blind 1 (§0);
   [Ra, Theorem 5.3.2(c)] (cap K ≥ |K|/4 for compact K ⊂ ℝ) is the number given by hostile S F6 (blind 1 had Theorem 5.3.5);
   [Ra, Theorem 3.1.2] (potentials are subharmonic, and harmonic off the support) and [Ra, Corollary 5.2.4] (capacity of a
   segment) appear in no target file. Please check all five against the book. Only Theorems 2.3.1 and 3.1.2 are used in
   proofs, as (P2) and (P1); the other three appear only in remarks (the sentence after Lemma 2.3 and Remark 2.5).
   *Resolved in revision 1:* both paper audits confirmed the five numbers against secondary sources only. In revision 1,
   Theorem 3.1.2 is verified against the book itself, and the other four citations are replaced by verified
   section, chapter or page citations (section "Revision 1", item 3).
8. **Stated without proof and not used:** the identity u_m = g_m(·,∞) − m g_m(·,0) and the external-field description in
   Remark 4.12; the heuristic Remark 4.13.
9. **Not included:** blind 1 Remark 3.7 (extremality among potentials with an atom of mass m at 0); constructor B's
   Weierstrass proof of Theorem 2; Theorem S′.

## Credits (as printed in §1.4)
As in `AUDIT.md`, `audit_hostile_N146.md` §6 and `audit_hostile_N146_S.md` §8: the Problem is due to BNS, who expected the
bound |E|^{c+ε} and indicated a route through their comparison lemma; Corollary 1.2 proves this bound, and the route is
outlined in Remark 6.2; the measures used in Theorem 1.1(b) are classical (Remark 4.12: Mhaskar–Saff, Lorentz,
Kemperman–Lorentz, Saff–Varga); as far as we can tell, Theorem 1.1, Corollaries 1.2 and 1.3 and Theorem 1.4 are new, and so
is the use of these measures for the Problem; the method of proof of Theorem 1.1(a) is classical (Bernstein–Walsh, a
two-constants estimate, capacity of linear sets, a stopping time), and Theorem 1.4(a) is elementary. Related work: [ELS],
[Br], [An1], [An2]; apart from [MO] we are not aware of other work on the Problem. Since revision 1, Remark 6.1 also
credits its Cartan-type estimate to the Boutroux–Cartan lemma [Ca, Théorème III, p. 273].

## References
Thirteen items since revision 1 ([Ca] added; twelve in revision 0). Each DOI was checked against its Crossref record (2026-12-08), and each arXiv identifier against the arXiv
API (BNS: math/0301217; Brudnyi: math/9903199, journal reference Ann. of Math. (2) 149 (1999), no. 2, 511–533; Andrievskii:
math/0601680, journal reference Surveys in Approximation Theory 2 (2006), 1–52).
- [An1] Complex Variables Theory Appl. 45 (2001), no. 1, 35–46, doi:10.1080/17476930108815367.
- [An2] Surv. Approx. Theory 2 (2006), 1–52; arXiv:math/0601680 (no DOI).
- [BNS] Math. Scand. 95 (2004), no. 1, 44–58, doi:10.7146/math.scand.a-14448 (Crossref gives the first page 44; the journal
  PDF runs to p. 58); arXiv:math/0301217 (page numbers cited refer to the journal version, as the entry says).
- [Br] Ann. of Math. (2) 149 (1999), no. 2, 511–533, doi:10.2307/120973; arXiv:math/9903199.
- [Ca] H. Cartan, Ann. Sci. École Norm. Sup. (3) 45 (1928), 255–346, doi:10.24033/asens.786 (revision 1).
  - The DOI metadata record agrees with the entry.
  - Théorème III (Chapitre II, §14, p. 273) was read in the openly accessible article (kept in /tmp only).
  - It says that the points M with MP_1 × ⋯ × MP_n ≤ hⁿ lie in at most n discs whose radii sum to 2eh.
- [ELS] SIAM J. Math. Anal. 25 (1994), no. 2, 365–383, doi:10.1137/S0036141092234888.
- [KL] Indag. Math. (Proceedings) 82 (1979), no. 1, 13–26, doi:10.1016/S1385-7258(79)80004-9.
- [Lo] in: Padé and Rational Approximation (E. B. Saff and R. S. Varga, eds.), Academic Press, New York, 1977, pp. 289–302,
  doi:10.1016/B978-0-12-614150-4.50031-9.
- [MO] companion paper `paper/mini-observations/` (FINAL), title as in its `main.tex`: "Four remarks on questions of
  F. Nazarov and coauthors"; cited numbers §2, Proposition 2.1, Theorem 2.2 ((2.1) for δ > (log 2)/c), Corollary 2.3,
  Remark 2.4, Remark 2.5, all checked against its compiled text.
- [MS] Constr. Approx. 1 (1985), no. 1, 71–91, doi:10.1007/BF01890023.
- [Ra] London Mathematical Society Student Texts 28, Cambridge University Press, 1995, doi:10.1017/CBO9780511623776.
  The cited locations were verified in revision 1 against the publisher's preview pages of the book (section
  "Revision 1", item 3).
- [ST] Grundlehren der mathematischen Wissenschaften 316, Springer, Berlin, 1997, doi:10.1007/978-3-662-03329-6.
- [SV] Trans. Amer. Math. Soc. 249 (1979), no. 1, 163–186, doi:10.1090/S0002-9947-1979-0526316-X (Crossref also lists
  the second DOI 10.2307/1998917 for the same article; the publisher's DOI is cited).

## Reproducibility (`code/`)
Python 3.12 with mpmath 1.3 and numpy; the output of each script `X.py` is `X_output.txt` next to it; the directory is 48 KB.
Evidence only; no proof uses it. Fixed random seeds; a second run reproduced all three outputs byte for byte. Runtimes
are wall clock, sequential, `nice -n 10`, one core. For revision 1 the three scripts were rerun on copies in /tmp (one
thread each): 8.5 s, 5.4 s and 7.4 s. All outputs are byte-identical to the committed files, and `code/` is unchanged.
- `check_preliminaries.py` (8.6 s; Lemmas 2.1–2.4): |g − log|J^{−1}(w)|| ≤ 4.6e−26, max g/(2√dist) = 0.999866, max(log|2z−1| − g) < 0;
  Bernstein–Walsh on 30 random discrete admissible potentials, max(u − μ(ℂ)g) = −4.6e−5; arcsine potential vs quadrature
  ≤ 1.6e−30; Lemma 2.4 for unions of 1, 2, 4 random intervals: min(U^ν − log(|K|/4)) = −1.2e−30 (rounding; equality on K for one
  interval), 0.0082, 0.12.
- `check_lower_bound.py` (4.9 s; Lemmas 3.1, 3.2, Theorem 1.1(a)): Lemma 3.2 algebra over 20000 random parameters (60 digits,
  δ_0 ∈ [10^{−3}, 10^3], Λ ∈ [2, 10^6]): min(log(R/2) − log ℓ) = 0.0253, min(θ − (M + cδ_0)/(M + δ_0)) = 7.0e−7; Lemma 3.1 on the
  examples of §4 and §5 (2400 evaluations): min margin 0.0613; Theorem 1.1(a) on the examples (margins ≥ 5.0 in log scale) and
  on 62 random discrete admissible potentials (grid of 400001 points; min log ratio 5.53; min |F_{cδ}|/φ(|F_δ|) = 1.24).
- `check_examples.py` (6.5 s; Lemmas 4.2, 4.5, 4.8, Proposition 4.10, Theorems 1.1(b), 1.4(a)): mass of ν_m and (4.3) against direct
  quadrature (≤ 1e−58); (4.6), ψ and Θ representations; Proposition 4.10 on 400 random (m, t) (for t/m ≤ 60 the normalized
  gap e^{t/m}(log x_t − log(A_m e^{−t/m})) lies in [0.229, 0.569] ⊂ [0, 12]); A_{1/2} = 4/27, A_m/m² → 4e^{−2}; a table of
  r = f_m/(s_m^c L_m^{−2(1−c)}) for c ∈ {¼, ½, ¾}, δ ∈ {0.1, 1, 5}, m down to 10^{−5} (|E| down to 10^{−217158}), with r below
  the constant of Theorem 1.1(b) and converging to (2δ/e)^{2(1−c)}; 300 random (c, δ, m): min B/r = 2.85, min(δ + 3 − mL_m) = 2.04;
  solving s_m = s for s = 10^{−3}, …, 10^{−300}; Theorem 1.4(a) examples (|F_{cδ}|/a ≤ 1.98; δ/a tends to log(1/(1−c))/log(1/c)).

## Revision 1
Both independent paper audits of revision 0 passed the paper with fixes. Neither found a mathematical error.
- `AUDIT_paper_1.md` (md5 8c69546c…): PASS WITH FIXES, one required fix (F1), optional suggestions O1–O9.
- `AUDIT_paper_2.md` (md5 2b0a1534…): PASS WITH FIXES, two required fixes (R1, R2), optional suggestions O1–O6.

`REVISIONS.md` records every change with the audit item, the old → new line numbers and the exact old and new texts.

1. **Required fixes.**
   - F1 + R1, merged: Remark 6.2 is titled "the route suggested in [BNS]; a sketch". It ends with "We only outline this
     argument; the details are not given, and nothing in this paper depends on this remark."
   - R2: the abstract now says that for ε < 1 − c the dependence on δ_0 cannot be removed. The qualifier is placed in the
     separate sentence "A polynomial example shows that …" proposed by audit 1 O1. That sentence is not governed by
     "Consequently", because the claim comes from Theorem 1.4(a). This is the only deviation from a required fix's
     exact text.
2. **Optional suggestions adopted** (pure corrections or clarifications):
   - Audit 1: O1 (with R2), O2 in the proof only (statement of Theorem 1.4(a) unchanged), O3, O4, O5, O6 in part,
     O7, O8, O9.
   - Audit 2: O1, O2 (in audit 1's notation δ_{{a}}), O3 in part (via audit 1 O4), O4, O5, O6.
   - Not adopted, with reasons in `REVISIONS.md` §D: the auditors' form of O2 / O6(i), which changes a theorem
     statement; audit 1 O6's references for Lemmas 2.1, 2.2 and 3.1; audit 2's bold δ; a global renaming of R.
   - No theorem statement or result was changed.
3. **Ransford citations.** The book itself is not openly accessible: the one digitized copy is restricted (search-inside
   refused, HTTP 403), and a book-search service returned HTTP 429. The publisher's pages for the book
   (doi:10.1017/CBO9780511623776) show free preview images of Contents p. vii, the first pages of Chapters 3 and 5
   (pp. 53, 127) and Index p. 225. From these:
   - [Ra, Theorem 3.1.2], used as (P1), is verified verbatim on p. 53: "p_μ is subharmonic on ℂ, and harmonic on
     ℂ \ (supp μ)". Definition 3.1.1 on the same page is the paper's U^μ. The citation is kept.
   - (P2): [Ra, Theorem 2.3.1] became "the maximum principle for subharmonic functions on domains [Ra, §2.3]". §2.3 is
     "The Maximum Principle", p. 29 (Contents).
   - Remark 2.5, Frostman's theorem: [Ra, Theorem 3.3.4] became [Ra, §3.3]. §3.3 is "Equilibrium Measures", p. 58
     (Contents).
   - Remark 2.5, cap K ≥ |K|/4: [Ra, Theorem 5.3.2(c)] became [Ra, p. 138]. The Index (p. 225) has "capacity, estimate
     via … length, 138".
   - After Lemma 2.3, capacity of a segment: [Ra, Corollary 5.2.4] became [Ra, Chapter 5]. Chapter 5 is "Capacity",
     pp. 127–160. Definition 5.1.1 on p. 127, c(K) = e^{I(ν)}, matches the convention of Remark 2.5.
   - Not verifiable from accessible material: the numbers 2.3.1, 3.3.4, 5.2.4 and 5.3.2(c). They no longer appear in
     the paper.
   - No second reference was added:
     - (P1) is verified directly and the section for (P2) is verified.
     - The capacity facts are used only in context sentences; Lemmas 2.3 and 2.4 are proved in the paper.
     - The open-access survey [An2] was checked and does not state these facts.
4. **Checks.** The build is clean (four passes; no warnings, no undefined references or citations, no over- or
   underfull boxes). The paper has 12 pages, and the PDF metadata is as described above. The three scripts reproduce
   their outputs byte for byte. The author line and the acknowledgment line are unchanged. No company name or e-mail
   address was added to any file.
5. **Note for the coordinator** (outside this directory; not edited): audit 1 §3 notes an imprecision in the
   `problems.yaml` record of N146. "s₀ must depend on δ₀" holds only for ε < 1 − c, since for ε ≥ 1 − c the bound is
   trivial. The paper states the restriction (Theorem 1.4(a), and since revision 1 also the abstract).

## Status
**FINAL** (2026-12-08 15:56 PT; passed two independent paper audits: both PASS WITH FIXES on revision 0, and both confirmed revision 1 with PASS — `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, sections "Confirmation round (revision 1)"; revision 1: `main.tex` md5 c20309c00fe36f407fc6477ae105fd59, `main.pdf` md5 546ed67c61ef1d2f2f2f11aa73783fb4, 12 pp., commit ced3116a). (History) revision 1 was awaiting confirmation by both paper auditors
