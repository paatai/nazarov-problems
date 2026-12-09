# Correction audit 1 — `paper/mini-observations/`, version 2 (correction)

- **Paper:** "Four remarks on questions of F. Nazarov and coauthors", Curated by Paata Ivanisvili, 9 pp.
- **Audited:** version 2 (correction), commit 2c47f48b, against version 1 (FINAL), commit 724d6d11.
- **md5 checked:**
  - Version 2: `main.tex` 3adcb650ed788a190f6e259375d08c02 and `main.pdf` 35860e046b54bec72d92c0c2ec8f5334. The
    working tree and `git show 2c47f48b:…` agree.
  - Version 1: `main.tex` 9f389c49e9f1e7456866e81d88faeb97 (`git show 724d6d11:…`).
  - [AP] `paper/almost-periodic-centre/`, FINAL revision 1: `main.tex` 12a446493582d2457513a7a0253985e3, `main.pdf`
    7a1818b8d10be502af444d99ed64ae73, 16 pp.
  - [SLP] `paper/sublevel-logarithmic-potentials/`, FINAL revision 1: `main.tex` c20309c00fe36f407fc6477ae105fd59,
    `main.pdf` 546ed67c61ef1d2f2f2f11aa73783fb4, 12 pp.
- **Independent of correction audit 2 (not read).**
- Read: `REVISIONS.md` (section "Version 2 (correction)"), `STATUS.md`, `git diff 724d6d11 2c47f48b -- main.tex`, the
  full version-2 `main.tex`, and both companion papers in full (TeX source and compiled text).
- Date: 2026-12-09 01:00 UTC.

## Verdict: **PASS**

No required fixes. Every changed sentence is correct and states what [AP] and [SLP] prove. The §2 rewording
"small depending on c and ε" → "small" is correct, and it is neither weaker nor stronger than what §2 proves (check 2).
The restriction "for Bohr's notion" is correct and necessary. Nothing else changed. The build is clean.

## Check 1 — each changed sentence against [AP] and [SLP]

All cited numbers were checked in the compiled companion PDFs.

- **Abstract (2)**: "[SLP] proves it and determines the sharp order |E|^c(log(1/|E|))^{−2(1−c)}".
  - "Proves it" is [SLP, Corollary 1.2], which [SLP] titles "the 'asymptotic' bound of [BNS]". [SLP]'s Credits say
    "Corollary 1.2 proves this bound".
  - "Sharp order" is [SLP, Theorem 1.1], which gives the exact order for fixed c and δ.
  - The abstract does not state the quantifiers, which is acceptable for an abstract, since §2 now states them.
- **Abstract (4)**: "the natural version, with k ∈ ℤ and uniformly bounded f_k, has a positive answer, proved in [AP]".
  - For Bohr's notion this is the last sentence of [AP, Theorem A], which is exactly this case: f_k ∈ A(𝔻),
    sup_k max|f_k| < ∞, Bohr almost periodic at every ζ.
  - For Weyl and Besicovitch it is [AP, Corollary C], whose hypotheses are bounded harmonic f_k and almost every ζ,
    which is more general.
  - So the claim holds for all three notions listed just before it.
- **§2 "Scope and novelty"** (new l. 411–419). The paper always takes E = {u ≤ −δ}, and [SLP]'s lower bounds hold
  for every measurable E ⊂ F_δ(u), so they apply.
  - "For δ ≥ δ_0 > 0 and |E| ≤ e^{−2} … ≥ κ(c,δ_0)|E|^c(log(1/|E|))^{−2(1−c)}" is [SLP, Theorem 1.1(a)], with
    κ = 4^{−c}e^{−2/δ_0}/32.
  - "For every fixed δ this order is attained as |E| → 0" is [SLP, Theorem 1.1(b)]: F_δ(u) = [0,s] for all
    s ≤ (4/27)e^{−2δ}, with constant C(c,δ).
  - "Hence … for δ ≥ δ_0 and |E| small depending on c, ε and δ_0" is [SLP, Corollary 1.2], with
    s_0 = min{e^{−2}, (e²ε²κ/16)^{2/ε}}. [SLP] derives it from Theorem 1.1(a), so "Hence" is accurate.
  - "For ε < 1−c the dependence on δ_0 cannot be removed" is [SLP, Theorem 1.4(a)], last sentence, verbatim in
    substance.
  - "The logarithmically corrected bound κ(c)|E|^c(log(e/|E|))^{c−1} fails" is [SLP, Corollary 1.3], "In particular"
    sentence. It holds for every fixed δ, so in particular no κ(c) works.
  - "Apart from [SLP], we are not aware of later work on this problem" is consistent with [SLP] §1.4 ("apart from [MO]
    we are not aware of other work on the Problem").
- **§4 "Scope and novelty"** (new l. 693–704).
  - The natural version (k ∈ ℤ, sup_k max|f_k| < ∞, Bohr) is [AP, Theorem A].
  - The uniformly bounded Weyl and Besicovitch versions for k ∈ ℤ and k ≥ 0, without analyticity, are
    [AP, Corollary C]. For I = ℕ_0, [AP] states the result explicitly "with the notions of [Pre]", that is, with this
    paper's one-sided definitions (restrictions of two-sided sequences).
  - "By [AP, Theorem A] analyticity prevents this" is correct in the comment's setting: k ∈ ℤ, uniformly bounded
    f_k ∈ A(𝔻), Bohr's notion.
  - With these sentences, every bounded case of the question is accounted for: k ≥ 0 with Bohr's notion is negative
    (Proposition 4.2), and all other bounded cases are positive by [AP].
- The supporting citations in `REVISIONS.md` exist with the stated content: [AP, Remark 4.3] ("where the hypotheses
  enter") and [AP, Remark 7.2] ("Theorem C fails for Bohr almost periodicity … Weyl almost periodic").

## Check 2 — §2: "for |E| small depending on c and ε" → "for small |E|"

**Decision: the new wording is correct and exactly as strong as what §2 proves. No fix is required.**

1. **The reviser's justification is correct.** Read with a threshold s_0(c,ε) independent of δ, the old clause
   describes a bound that is false whenever ε < 1−c.
   - [SLP, Theorem 1.4(a)] gives, for each a ∈ (0,1/2), a polynomial potential and δ > 0 with {u ≤ −δ} = [0,a] and
     |{u ≤ −cδ}| ≤ 2a.
   - Since 2a < a^{c+ε} once a < 2^{−1/(1−c−ε)}, the bound fails for arbitrarily small a. The δ in these examples
     tend to 0.
   - For ε ≥ 1−c the bound is trivial: |E|^{c+ε} ≤ |E| ≤ |{u ≤ −cδ}|.
2. **Version 1's sentence was not false, so no mathematics of version 1 is altered.** Its claim, that §2 does not
   touch that bound, holds even in the δ-uniform reading.
   - Every example in §2 with small |E| either has δ > (log 2)/c (Theorem 2.2; Corollary 2.3, where
     δ_c = (2 log 2)/c), or is the potential of Proposition 2.1. In the second case the formula in the proof gives
     |{u ≤ −cδ}| ≥ |E|^c/2.
   - For the first group, [SLP, Corollary 1.2] with δ_0 = (log 2)/c gives a threshold depending only on c and ε.
   - The defect was only that the clause named, as "the authors' expected bound", a form now known to be false. It did
     so right before the new sentences saying that [SLP] proves the bound and that the δ_0-dependence cannot be
     removed. The change removes that tension.
3. **Not stronger.** The clause asserts only that §2 "does not touch" the bound and that the bound "is consistent with
   Corollary 2.3".
   - Both hold for every reading of "small": a threshold depending on (c,ε), on (c,ε,δ_0), or on (c,ε,δ).
   - It no longer gives [BNS] a quantifier they did not state. They wrote only "an 'asymptotic' lower bound
     |E|^{c+ε}".
   - The route they indicate is their comparison lemma, recalled in Remark 2.5, whose smallness condition depends on
     δ_0. That route naturally gives the δ_0-dependent form, which is the form [SLP, Corollary 1.2] proves.
4. **Not weaker.** What §2 proves about this bound is the consistency check, nothing more.
   - Corollary 2.3, at the single value δ = δ_c, gives an upper bound of order |E|^c(log(1/|E|))^{c−1}. This exceeds
     |E|^{c+ε} as |E| → 0, which is "for small |E|".
   - §2 proves only upper bounds, and none of its small-|E| examples has δ ≤ (log 2)/c. So §2 carries no information
     on how a threshold depends on δ, and no δ-quantifier belongs in this clause.
   - The exact quantifiers come from [SLP] and are stated two sentences later, correctly attributed to
     [SLP, Corollary 1.2] and [SLP, Theorem 1.4(a)].
   - Proposition 2.1, Theorem 2.2, Corollary 2.3, Remarks 2.4 and 2.5 and the introduction's summary of §2 are
     unchanged.

## Check 3 — "analyticity must enter any proof", now "for Bohr's notion"

The restriction is correct, and it is needed.

- **For Bohr's notion.** Each (ζ^k)_{k∈ℤ} is a single exponential, so it is Bohr almost periodic. The centre
  sequence δ_{k0} is not (Lemma 4.1(b)). So the Bohr statement fails for bounded harmonic families, and any proof
  must use analyticity. [AP, Remark 4.3] uses the same family for the same purpose.
- **For Weyl and Besicovitch.** ‖(δ_{k0})_k‖_B ≤ ‖(δ_{k0})_k‖_W = lim sup_L 1/L = 0, so δ_{k0} is Weyl and Besicovitch
  almost periodic. This is the note after Lemma 4.1 and [AP, Remark 7.2].
  - The example therefore gives no obstruction for these notions, and [AP, Corollary C] proves those versions for
    harmonic functions.
  - Unrestricted, the comment would contradict the preceding clause "for which no analyticity is needed".
- **Second comment.** Its "need not be almost periodic" is Bohr's notion, by the paper's convention, so it is
  consistent with the restriction.

## Check 4 — nothing else changed; bibliography

- **The diff.** `git diff -U0` has 7 hunks (+30/−12 lines; 793 → 811 lines), all accounted for by `REVISIONS.md`
  items 1–7.
  - No statement, proof, display, `\label` or `\ref` changed. The only `\ref` in a changed line is
    `Corollary~\ref{cor:log}`, which was re-wrapped.
- **Numbering.** I compared the `.aux` files of fresh /tmp builds of version 1 and version 2.
  - All 20 labels have identical numbers.
  - The citation keys of version 2 are those of version 1 plus {AP, SLP}.
  - Layout only: Proposition 4.2 now starts on p. 8 instead of p. 7.
- **Line map.** The old→new line map in `REVISIONS.md` was checked mechanically and is exact. The only
  differing line is the changed old l. 694.
- **No other outdated "open" statements.** No other sentence calls the bounded versions, the bound |E|^{c+ε} or the
  sharp order open.
  - The remaining "open" statements, the separated bump conjecture (§1) and the range 1 < p < n/(n−2) (§3), are not
    touched by [AP] or [SLP].
  - "We found no literature on the problem" (§4) refers to outside literature, as [AP] itself says.
- **Bibliography.** Both entries have the form "Curated by Paata Ivanisvili, \emph{exact title}, preprint, 2026.".
  - This is the form of [AP]'s own entry for this paper and the predominant form in the project.
  - Both titles match the companions' `\title` verbatim.
  - Alphabetical placement is correct: [AP] before [Bes], and [SLP] between [PL] and [Zb].

## Check 5 — fresh build

- **Build.** A copy of version 2's `main.tex` (md5 verified) was built in /tmp with
  `taskset -c 0 timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`, four passes.
  Every pass exited 0.
- **Log.** The final log has no errors, no LaTeX or package warnings, no over- or underfull boxes, and no undefined or
  multiply defined references or citations.
  - The only grep matches are package-info lines of infwarerr, rerunfilecheck and uniquecounter.
  - The log ends with "Output written on main.pdf (9 pages, 391411 bytes)".
- **PDF.** 9 pages.
  - Metadata: Title "Four remarks on questions of F. Nazarov and coauthors", Author "Curated by Paata Ivanisvili",
    Creator and Producer empty, no PTEX keys.
  - After removing /CreationDate, /ModDate and /ID, the fresh PDF is byte-identical to the shipped `main.pdf`.
    The extracted text is identical.
- **Author line, acknowledgment and citations.**
  - The author line "Curated by Paata Ivanisvili" appears on p. 1 and in the running heads.
  - The acknowledgment is the prescribed line, unchanged from version 1 (identical source line), placed just before
    the references.
  - [SLP] resolves at 7 places (abstract, and §2 six times) and [AP] at 4 places (abstract, and §4 three times).
- **Page placement.** The abstract is on p. 1, §2 "Scope and novelty" on p. 5, §4 "Scope and novelty" on p. 9, and
  the references end on p. 9.
- **Names and addresses.** `main.tex` contains no e-mail addresses. Company and product names appear only in the
  prescribed acknowledgment line.

## Non-blocking note (outside this correction)

- `paper/disc-capacity/main.tex` l. 77, a FINAL paper, still says "as far as we know, the asymptotic bound
  $|E|^{c+\eps}$ has not been proved", citing this paper's §2. After [SLP, Corollary 1.2] that sentence is outdated.
  This is a matter for that paper and does not affect this verdict.
