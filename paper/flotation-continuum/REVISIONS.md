# Revisions in response to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`

Both audits returned PASS WITH MINOR REVISIONS. All required changes from both reports have been applied to `main.tex`. Neither audit found a mathematical error, and no statement or proof changed in substance. Line numbers below refer to the revised `main.tex`.

**Build.** `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` was run from a clean state and exited 0 after three pdflatex passes.

- The final log has no errors or warnings, no overfull or underfull boxes, and no undefined references or citations.
- The PDF has 12 pages, with Author "Paata Ivanisvili" and empty Creator and Producer fields.
- `latexmk -c` was then run, so the directory holds `main.tex`, `main.pdf`, the two audit reports and this file.

No git write command was run, and nothing outside this directory was written.

## Required changes

### Audit 1, R1, and Audit 2, item 1 (line 416): where Lemma 5.1 is used

- Old text: "estimate (c) is the new information, and it is the only place where Lemma 5.1 is used."
- New text: "Estimate (e) is the expansion of [ANRSY, p. 107]; estimates (a) and (c) are the new information. Lemma 5.1 is used only to bound 𝔐 in the proof of (a), and that bound is reused in (c)."
- This combines the two auditors' wordings. It is now consistent with §8.2(1), which places the use of Lemma 5.1 in the proof of Proposition 6.1(a).

### Audit 1, R2 (Step 5 of Lemma 5.1, lines 359–363): restrict the min formula to δ = δ(α)

- Step 5 now begins: "Let δ = δ(α) with α ∈ I, and let t(θ) = t_ρ(θ,δ)."
- Next comes "By Step 2(b), t(θ) ≥ cos α* − κΓ ≥ ½ cos α* > 0 for all θ", and only then the min formula, cited to [ANRSY, p. 99].
- The text then says: "the minimum is attained because t is continuous and positive."
- The general claim for all δ ∈ (0, vol₂K) is gone. The localization argument is unchanged.

### Audit 1, R3 (Step 4 of Lemma 5.1, line 357): the C¹ claim cited the wrong step

The two functions now have separate justifications:

- δ ↦ t_ρ(θ,δ) is C¹ on [δ'',δ'] by Step 2(b), applied at every α ∈ [α'',α'].
- δ ↦ cos α̂(δ) + T_{α̂(δ)}(ρ−1)(θ) is C¹ by the formula for (d/dα)T_α f in Step 3, since α̂ is smooth.

### Audit 1, R4 (line 107 in §1.4 and line 201 in (G1)): "uniqueness needs monotonicity" is inaccurate

- Both passages now read as the auditor suggested: "We obtain uniqueness from strict monotonicity of E(s,·) on a fixed neighborhood J of α_l, together with a lower bound for |E(s,·)| on J₀∖J (Proposition 6.2). Monotonicity is not implied by E = μ_l s + O(s^{3/2})."
- "Neighborhood" uses the paper's American spelling.
- In (G1), the next clause is attached with a colon: "...: it requires the α-increment of the remainder to be small compared with the transversality signal."

### Audit 1, R5 (Remark 7.4 in the compiled paper, called Remark 7.5 in the audit; lines 523–527): justify ‖ρ_{s''}‖ ≥ ½

Added before the displayed inequality: "Since s'' ≤ s₀ < γ₀ ≤ ¼, Lemma 4.2 gives ‖ρ_{s''} − 1‖ ≤ 2s'' ≤ ½, so ‖ρ_{s''}‖ ≥ ½."

The bound s₀ < γ₀ holds because s₀ ≤ s₁ and s₁ + 2L₁s₁^{3/2} < γ₀ by (3.1). The closing phrase now reads "..., because s'' < ¼".

### Audit 1, R6: one sup-norm notation

- Only ‖·‖ is used now. The ‖·‖_∞ subscripts in Theorem 1.1(iii) (line 95) and in §1.4 (line 107) were removed.
- The notation is defined at first use, in §1.3 (line 83): "‖f‖ = sup|f| is the sup-norm of a function f on T = ℝ/2πℤ".
- §2.1 (line 116) now refers back to that definition.
- No ‖·‖_∞ remains anywhere in the file.

### Audit 1, R7, and Audit 2, item 2 (line 138): the 4/π bound is not in ANRSY p. 104

The bound is now proved in the paper, and ANRSY is cited only for what it states:

- C_l, Π_l, C_l' and P are defined with "(cf. [ANRSY, p. 104])".
- The text then says: "Since ∫_T |cos lθ| dθ = 4, we have |Π_l f| ≤ (4/π)‖f‖, hence ‖P‖ ≤ 1 + 4/π < 3; the bound ‖P‖ ≤ 3 is the one stated in [ANRSY, p. 104]."
- Later uses are unaffected: the 4/π bound in Lemma 4.2 and ‖P‖ ≤ 3 in Lemma 3.1.

### Audit 1, R8 (line 541): Whyburn's "(9.3)"

**Verified.** The statement was checked against a publicly accessible full-text copy of Whyburn's *Topological Analysis* (Princeton Math. Ser. 23, 1958).

- Location: Chapter I ("Introductory Topology"), §9 ("Limit theorem. Applications"), item (9.3), p. 12 of that copy.
- Exact text: "If A and B are disjoint closed subsets of a compact set K such that no component of K intersects both A and B, there exists a separation K = K_a + K_b, where K_a and K_b are disjoint compact sets containing A and B, respectively."
- This is exactly the statement used. Here K = Z = f⁻¹(0) is compact, and A and B are the zeros on the two vertical sides, which are disjoint because a < b.
- Audit 2 independently reports the same locator ("Chapter I, item (9.3)").
- The citation now reads "Whyburn's separation lemma [Wh, Ch. I, (9.3)]". The rest of the crossing-lemma proof is self-contained.

## Optional suggestions adopted

Each is local wording, and each was checked.

- **A1-O1 (line 378).** Now reads "with Γ ≤ 2s and Λ ≤ C_Λ√s". Since the right-hand side of (5.1) increases with Γ and Λ, it is at most C₅·2s(2s + C_Λ√s)|α'−α''|.
- **A1-O2 and A2-O4 (lines 539 and 547).** §8.1 now states that parts (b), (d) and (e) of Proposition 6.1 hold on [0, s₂] with the same proofs. Those proofs use only (2.5) and (3.2), applied with ‖ρ−1‖ ≤ min{2s̄, s₁+r₁} < γ₀, and not Lemma 5.1. Accordingly, s_* ∈ (0, s₂] in the counting argument.
- **A1-O3, in part, and A2-O1.**
  - The inverse of α ↦ δ(α) is renamed α̂ (lines 327, 329, 347 and 357), so it no longer clashes with α(s).
  - δ'(α) = 2 sin²α is now written dδ/dα (line 122), so it no longer clashes with δ' = δ(α').
- **A1-O4 ((G2), line 203).** The text now says that ANRSY's claim is correct as an existence statement, since a reflection can be composed with the symmetry of K_s in the first coordinate axis. What is missing is a proof that every affine bijection is a similarity, which Lemma 7.1 supplies.
- **A1-O5 (line 554).** "Evenness in s is expected:" is replaced by "This is consistent with the following exact symmetry:".
- **A1-O6 (line 65).** Added "for D in a fixed compact subinterval of (0, ½)" to the description of ANRSY's Theorem 1.1, whose statement is "For every compact interval I ⊂ (0, ½) ...".
- **A1-O7 (line 547).** Now reads "Let 0 < s' ≤ s_*/2".
- **A1-O8 (line 541).** The crossing lemma now assumes a < b and c < d.
- **A1-O9 (line 517).** Now reads "any zero found there ... in a neighborhood of α_l contained in J₀ (which can be arranged by shrinking that neighborhood) is our α(s)".
- **A1-O10 (line 594).** The publisher name was removed from [Wh], which now reads "Princeton Math. Ser., No. 23, Princeton, NJ, 1958".
- **A2-O3 (line 434).** A new paragraph after Proposition 6.2 says that uniqueness is necessarily local:
  - For l = 5, μ₂₅ and μ₄₅ vanish at α₂₅ ≈ 1.54122 and α₄₅ ≈ 1.55437.
  - Both angles lie in (π/2 − π/10, π/2).
  - Since cos 25θ, cos 45θ ∈ C₅', dF_α is not invertible on C₅' at these angles. Hence J₀ cannot contain them, and η₀ < α₂₅ − α₅ ≈ 0.1196.
  - Both angles were recomputed from (2.3) with l = 25 and l = 45. A sign scan of μ_{5m} for 2 ≤ m ≤ 80 on (π/2 − π/10, π/2) finds exactly these as its first two zeros.
- **A2-O5 (line 72).** Now reads "With the bifurcation technique that [ANRSY, p. 102] borrows from [CR, Theorem 3.2]". ANRSY p. 102 says "the basic technique from bifurcation theory that we borrowed from [3, Theorem 3.2, p. 171]".
- **A2-O6 (line 201).** Now reads "A direct combination of it with the dilation identity ... only yields an upper bound of order ...".
- **A2-O7 (line 292).** Lemma 5.1's proof now says "We require Γ₀ ≤ ¼ (so that ρ ≥ ¾)".

## Optional suggestions not adopted

- **The other notation clashes in A1-O3 and A2-O2.** These are k, R, Q, T, M, κ and φ. They are left as they are, because each symbol's meaning is fixed by its local context. Renaming them would touch many formulas without changing any statement.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.
