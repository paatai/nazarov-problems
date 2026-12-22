Curated by Paata Ivanisvili

## Version 1.2 (01:57 PT, 22 December 2026): a note on pairs with a very Liouville ratio (sheet N191, item (10)); the paper stays FINAL

Section 6.3, paragraph after the proof of Proposition 6.4, said that the answer is not known for any pair with a very Liouville ratio. For every a the packing measure is positive for comeager many such b (sheet N191, item (10), `targets/packing-cantor-sums-2/AUDIT.md`); no explicit one is known. Changed: this sentence and a dated note in brackets at the end of the paragraph; reference [N191] added. The sentence after Problem 2 on the lower densities stays true and is unchanged.
No theorem, proof or number of a statement changed. The author line is unchanged, the acknowledgment is the standard acknowledgment sentence (it was there before), and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
15 pages. `main.tex` md5 `e537bc1e88ae40d3fbf6adb88dd4fb4d`, `main.pdf` md5 `8f51f68968c3686944d4e4a89e71defd`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `a9b546860b5de23076a6422fc83ab359`, `main.pdf` md5 `f8ca43ffc67bb2ecf51379aa14918d4e`; its record follows.

## Version 1.1 (23:26 PT, 21 December 2026): one credit added; the paper stays FINAL

Anttila and Fraser (arXiv:2610.26119, Theorem 2.1) are cited: the Assouad dimension of the sums is 1 for irrational θ. Reference [AF] added. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. No theorem, proof, number or other sentence changed. The new passage was not seen by the two paper audits. Exact text: `REVISIONS.md`, section "Version 1.1".
15 pages. `main.tex` md5 `a9b546860b5de23076a6422fc83ab359`, `main.pdf` md5 `f8ca43ffc67bb2ecf51379aa14918d4e`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

# Status — paper/packing-cantor-sums

Revision 0 was written 2026-12-08 and finished about 15:10 UTC. Revision 1 applies the required fixes of both paper audits
(`REVISIONS.md`) and was finished about 15:55 UTC. Both times are by the system clock, and the writer ran no git commands
that write.

- Target: packing-cantor-sums (P058-Q4; problem N191).
  - The question is the paragraph "Natural measures on C_a + C_b" of §5 "Remarks and open questions" of Nazarov, Peres and
    Shmerkin, *Convolutions of Cantor measures without resonance* (arXiv:0905.3850v1; Israel J. Math. 187 (2012), no. 1,
    93–116): "We do not know whether C_a + C_b has positive d_a+d_b-dimensional packing measure when log b/log a is
    irrational (it is easy to see that it is finite)."
  - The paper quotes the whole paragraph verbatim from p. 19 of arXiv v1, lines 1110–1118 of the TeX source (checked against
    `data/src/P058/main.tex`). Only the Hausdorff-measure macro and the citation label are adapted, and the paper says so.
  - Also taken from arXiv v1 and checked there (`data/src/P058/main.tex`, `data/pdf/P058.txt`):
    - §1: the definitions of C_a and μ_a. NPS use d_a for dim_H C_a without a separate definition, and the paper says so.
    - p. 2: the Peres–Shmerkin theorem dim_H(C_a + λC_b) = min(d_a + d_b, 1) for irrational θ and λ ≠ 0.
    - p. 5: the dimension drop for rational θ and d_a + d_b ≤ 1, with "See [9] for a proof", where [9] is [PS].
    - §2.1: Ahlfors regularity of μ_a × μ_b.
    - Theorem 1.1, and the definition of the correlation integral and correlation dimension (TeX lines 204–226).
- Answer, with the scope of `targets/packing-cantor-sums/AUDIT.md`: **N191 is PARTIAL.** The relevant verdicts are the
  coordinator's of 2026-12-08 05:50 PT and the record of "Blind reconstruction E, level 2" of 06:06 PT.
  - Positive for almost every pair below the critical line, by Theorem A:
    - (i) for every a and Lebesgue-almost every b with d_a + d_b < 1, 𝒫^{d_a+d_b}(C_a + C_b) > 0;
    - (ii) the exceptional pairs lie in a planar Borel null set.
  - Negative on the critical line d_a + d_b = 1, for every pair (Proposition B, via Eroğlu's Theorem 2.13). So the printed
    range "d_a + d_b ≤ 1" is negative there.
  - Negative for rational log b/log a with d_a + d_b ≤ 1 (Proposition 3.2), conditional on [PS] and [Fa] as stated in the
    paper. Remark 3.4 gives a direct proof, which is a flagged item.
  - Finite for every pair: 𝒫^{d_a+d_b}(C_a + C_b) ≤ 4^{1+d_a+d_b} (Proposition 3.1).
  - Open: every fixed pair with d_a + d_b < 1 and log b/log a irrational, in particular every explicit pair.
    - §6 reduces the fixed-pair problem to a weighted shrinking-target sum along the rotation by α = log a/log b.
    - Proposition 6.4: for irrational α with β(α) = ∞, the correlation integral is not O(r^s).
    - Neither decides any irrational pair.
  - The abstract, §1.6 (Scope) and §7 (Open questions) all say this, and Appendix A begins by saying that the numerics
    decide the question for no pair.

## Paper
- `main.tex` / `main.pdf`, revision 1, **15 pp.**, titled "Packing measure of sums of Cantor sets: almost every pair, and the
  critical line".
- **md5 (revision 1, current files): `main.tex` 798c03a416d40d40a05c5cda0304e672 (699 lines); `main.pdf`
  8d8248f7ee2871610428f4fa04581902; 15 pp.**
  - The PDF CreationDate is 2026-12-08 15:50:15 UTC. pdfTeX embeds it and the document ID, so a rebuild reproduces the md5
    only with that date pinned. `SOURCE_DATE_EPOCH=1796745015` with `FORCE_SOURCE_DATE=1` gives
    8d8248f7ee2871610428f4fa04581902.
  - Revision 0 (audited) had `main.tex` md5 28eb6ace73920c8d8b934be1f24f0318 (696 lines) and `main.pdf` md5
    6a02727ace0f07527c1ceabfdb3d13c8, 14 pp., CreationDate 15:04:02 UTC. Paper audit 1 reproduced that md5 by a pinned
    rebuild.
  - Revision 1 adds text to §1.5 and one bibliography entry, which accounts for the extra page. All 53 label numbers are
    unchanged.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart; `\NoCaseChange` is the LaTeX-kernel command, as in
  `paper/quasisymmetry-scale/main.tex`), with no affiliation, address or e-mail.
  - PDF metadata: Author "Curated by Paata Ivanisvili", Title as above, Creator and Producer empty.
  - hyperref is loaded with `hidelinks,hypertexnames=false`, and the preamble follows `paper/quasisymmetry-scale/main.tex`.
- Build: four pdflatex passes, in /tmp and then in place. There are no warnings, no undefined references and no over- or
  underfull boxes, and the auxiliary files are removed.
- The only mention of companies or software agents is the required last line before the bibliography, in the unnumbered
  "Acknowledgments" subsection and in the required wording. There is no other mention in the paper, this file,
  `REVISIONS.md` or `code/`, which were all grepped.
- **Removal switch for the fixed-pair material.** Lines 46–48 of `main.tex` define `\newif\iffixedpair` and set `\fixedpairtrue`.
  - With `\fixedpairfalse` the following are omitted:
    - the keyword "Liouville numbers";
    - the fixed-pair sentence of the abstract;
    - §1.4 "A fixed pair";
    - the sentences on §6 in §1.5, §1.6 and §1.7;
    - all of §6;
    - the sentences on §6 in §7. After Problem 2 a replacement sentence is printed instead (`\else`).
  - Tested on revision 0 and again on revision 1: four passes, clean log, 11 pp., and no remaining reference to §6 material.
    The remaining phrase "Liouville-type phenomena" in §1.5 is about Orponen's example. The edits of revision 1 are outside
    the `\iffixedpair` blocks.
- Structure:
  - §1: the question (verbatim quote), its precise form, the results (Theorem A, Proposition B), a fixed pair, relation to
    earlier work and credits, scope, organization;
  - §2: notation; the difference variables and facts (F1)–(F3); packing measure, with Lemma 2.3 (density) and Lemma 2.4
    (box dimension);
  - §3: Proposition 3.1 (finiteness), Proposition B (critical line), Proposition 3.2 (rational ratio), Remark 3.4;
  - §4: Lemma 4.1 (criterion), the transfer (4.2), the overlap counts (4.3), Lemma 4.4 (tightness);
  - §5: Theorem 5.1, Lemmas 5.3–5.5, the proof of the integral bound (5.2) with the constant (5.6), the proof of Theorem A,
    Remarks 5.7 and 5.8;
  - §6 (removable): Lemma 6.1, Lemma 6.2, Propositions 6.3 and 6.4, the paragraph after Proposition 6.4, and §6.4 "A
    reduction" ((6.5), Corollary 6.6, (6.7), (ML), (ML-E), the averaged form, Remark 6.8);
  - §7: open questions (Problems 1–3);
  - Appendix A: numerical evidence (Table 1).
- Written from `targets/packing-cantor-sums/`:
  - `NOTE.md`;
  - `constructor_A.md`, for the statements and proofs;
  - `audit_hostile.md`, for the fixes, the exact-overlap proof, the remarks on §6.4, the numerics and the literature;
  - `blind_reconstruction.md`, for the constant 4^{1+s}, ν ≠ 0 in Lemma 4.1 and the measurability fix for Theorem A(ii);
  - the verdicts in `AUDIT.md`, including "Blind reconstruction E, level 2".
  - Not used: `constructor_B.md`. Its claims are not audited, and `AUDIT.md` says that the paper uses the verified material
    only.
- Scripts are from `code_A/` and `code_hostile/` (see Reproducibility).

## Numbering (constructor A → paper)
| constructor A | paper |
|---|---|
| §1 notation and elementary facts | §2.1–2.2, facts (F1)–(F3) |
| Prop. 2.1 (finiteness, 4·8^s) | Prop. 3.1 (4^{1+s}) |
| Prop. 3.1 (critical line) | Prop. B (stated in §1.3, proved in §3) |
| Prop. 3.2 (rational ratio) | Prop. 3.2; new Remark 3.4 |
| Lemma 4.1, Lemma 4.2 | Lemma 4.1, Lemma 4.4 |
| Theorem A (the bound (5.1)) | Theorem 5.1 (the bound (5.2), constant (5.6)) |
| Corollary A (i), (ii) | Theorem A (i), (ii) |
| Lemmas 5.1, 5.2, 5.3 | Lemmas 5.3, 5.4, 5.5 |
| §5.3 "Proof of (5.1)", §5.4 | §5.3 "Proof of the integral bound", §5.4 "Proof of Theorem A" |
| Remarks (1), (2), (3), (4) after §5.4 | Remark 5.7; the paragraph after Theorem A in §1.3; Remark 5.8; the credits in §1.5 |
| Lemmas 6.1, 6.2, Props. 6.3, 6.4 | Lemmas 6.1, 6.2, Props. 6.3, 6.4 |
| §6.4 "The missing lemma" (ML, ML-E) | §6.4 "A reduction": (6.5), Cor. 6.6, (6.7), (ML), (ML-E), Remark 6.8 (constant C_7 renamed C_5) |
| §7 Numerics | Appendix A |
| §8 Failed routes | not included |

## Contents and status of the results
Numbering is as in the compiled paper. "VERIFIED" means verified by the hostile audit and a blind reconstruction, according
to the coordinator's verdicts in `AUDIT.md`. "Flagged n" refers to the list of items flagged for the paper auditors below.

| Item | Statement | Source | Status |
|---|---|---|---|
| §1.1 | Verbatim quote of [NPS, §5], paragraph "Natural measures on C_a + C_b" | arXiv:0905.3850v1, p. 19, TeX lines 1110–1118 | checked against the source |
| Thm. A(i) | every a ∈ (0, ½) and Lebesgue-a.e. b ∈ (0, b^*(a)): 𝒫^{d_a+d_b}(C_a + C_b) > 0 | constructor A, Cor. A(i) | VERIFIED (hostile; blind V4; coordinator 05:50 PT). NEW as far as we can tell, but routine (credits below) |
| Thm. A(ii) | the pairs with d_a + d_b < 1 and 𝒫^{d_a+d_b}(C_a + C_b) = 0 lie in a planar Borel null set | constructor A, Cor. A; measurability fix of the blind reconstruction | VERIFIED (hostile; blind V4 with the fix). The written form is flagged 4 |
| Thm. 5.1 | Φ(r) = ∫_I r^{−s(b)} 𝒞_{ν_b}(r) db ≤ C_{a,I,m} for r ∈ (0, ½], with m ≥ 4/c_1; hence 𝒫^{s(b)}(C_a + b^mC_b) > 0 for a.e. b ∈ I | constructor A, Theorem A | VERIFIED (hostile: every constant; blind V4). C_{a,I,m} = 1.2512·10⁷ for a = 0.1, I = [0.1, 0.2], m = 7, as in the hostile audit |
| Lemmas 5.3–5.5 | \|φ′\| ≥ c_1(m+K)\|b^mB_b\| and monotonicity; S is an interval with Leb(S) ≤ 4r/(c_1(m+K)\|A\|) and S ⊂ T_K(A); Σ_{T_k(A)≠∅} 1/(m+k) ≤ C_4 | constructor A, Lemmas 5.1–5.3 | part of the verified proof of Theorem A |
| Remark 5.7 | without the factor b^m transversality fails | constructor A, Remark (1) | elementary |
| Remark 5.8 | G = {λ > 0 : 𝒫^s(C_a + λC_b) > 0} has full measure (projection theorem of [PSS]) and is invariant under multiplication by a^{±1} and b^{±1}; this does not reach λ = 1 | constructor A, Remark (3); hostile audit | flagged 5 |
| Prop. B | d_a + d_b = 1 ⇒ 𝒫^1(C_a + C_b) = 0 for every pair | constructor A, Prop. 3.1; [Er, Theorem 2.13] | VERIFIED (hostile; blind V2; coordinator). [Er, Theorem 2.13] was checked on arXiv:math/0610891v1, p. 11 |
| Prop. 3.1 | P^s_δ(C_a + C_b) ≤ 4^{1+s} for δ ≤ 1, so 𝒫^s(C_a + C_b) ≤ 4^{1+s} | constructor A, Prop. 2.1; blind V1 (constant) | VERIFIED (hostile; blind V1). Standard |
| Prop. 3.2 | θ rational and d_a + d_b ≤ 1 ⇒ 𝒫^{d_a+d_b}(C_a + C_b) = 0 | constructor A, Prop. 3.2 | **conditional on [PS] and [Fa]**, as the paper states before the proof; hostile-checked. Standard |
| Remark 3.4 | exact-overlap proof of Prop. 3.2 without [PS] and [Fa], for every d_a + d_b | hostile audit (its recommended written proof) | flagged 1 |
| Lemma 2.3 | Θ^s_*(ν, x) < L on F ⇒ ν^*(F) ≤ L 𝒫^s(F) | standard (cf. [TT], [Ma, Theorem 6.11]) | written here; flagged 2 |
| Lemma 2.4 | s > upper box dimension ⇒ P^s_0(F) = 0 | standard | written here; flagged 2 |
| Lemma 4.1 | ν ≠ 0: (i) M = liminf r^{−s}𝒞_ν(r) < ∞ ⇒ 𝒫^s(supp ν) ≥ 2^{s−2}ν(ℝ)²/M (+∞ if M = 0); (ii) 𝒫^s(supp ν) = 0 ⇒ r^{−s}𝒞_ν(r) → ∞ | constructor A, Lemma 4.1; blind V3 (ν ≠ 0) | VERIFIED (hostile; blind V3; coordinator). Standard. The explicit constant is flagged 3 |
| Lemma 4.4 | η{M_n ≤ L} ≥ c for infinitely many n ⇒ 𝒫^s(C_a + C_b) ≥ 2^s c/L | constructor A, Lemma 4.2 | verified according to the task statement; `AUDIT.md` lists it as VALID in the hostile audit and it is not in the blind list. Standard. The constant is flagged 3 |
| Lemma 6.1 | ℰ(r) = R(r) + ⅛ Σ_{j: a^j ≥ 2r} Σ_{k≥0} λ_{jk}^{d_b} g(λ_{jk}, r/a^j), with 0 ≤ R ≤ C_R = 1/(2(1−2a)(1−2b)) + 3/(1−2b); for λ > 0, Γ(λ, ρ) = 0 off [1−2a−ρ, (1+ρ)/(1−2b)] | constructor A, Lemma 6.1 | VERIFIED (hostile; blind E1; coordinator, 06:06 PT record), with the λ ≥ 0 fix (the paper states λ > 0) and the hostile audit's same-sign constant |
| Lemma 6.2 | (a) ∫Γ dλ ≤ 2ρ/(1−2b); (b) g(λ, ρ) ≥ 1/36 for 0 < ρ ≤ ρ_* and \|λ−λ_*\| ≤ ρ/(2(1−b)); (c) g(λ_*, ρ) = a^{−s}ℰ_{λ′}(ρ/a) | constructor A, Lemma 6.2 | VERIFIED (hostile; blind E2) |
| Prop. 6.3 | ℰ(r) ≥ N(r)/1152, with k ≥ 0 in N(r) | constructor A, Prop. 6.3 | VERIFIED with the fix k ≥ 0 (hostile; blind E3) |
| Prop. 6.4 | α irrational and β(α) = ∞ ⇒ sup_n ℰ(a^n) = ∞ | constructor A, Prop. 6.4 | VERIFIED with the fixes "α irrational, j_1 ≥ 1" (hostile; blind E4) |
| after Prop. 6.4 | rational α; the dense G_δ null set of such b; lim sup = ∞; consequence for proofs | paper | flagged 6 |
| §6.4, Cor. 6.6 | (6.5): ℰ(a^n) = R(a^n) + ⅛S_n; Cor. 6.6: (ML) ⇔ liminf r^{−s}𝒞_ν(r) < ∞, and (ML) ⇒ 𝒫^s > 0; (6.7), (ML-E), the averaged form ∫_I I^{(δ)}_{s(b)}(ν_b) db ≤ 2\|I\| + C_{a,I,m} log(1/(2δ)) | constructor A, §6.4; hostile audit | VALID in the hostile audit; not in blind E; flagged 7 |
| Remark 6.8 | badly approximable α: the count of Prop. 6.3 at r = a^n is O(1 + log^* n), with C_5 = 2/(ℓ_b(1−b)) | hostile audit (its C_7) | hostile only; flagged 8 |
| §7, Problems 1–3 | a fixed pair (including a = 1/10, b = 1/5 and badly approximable ratios); vanishing without resonance; correlation integrals | paper's formulation (constructor A, §6.4 for (ML)) | open; flagged 9 |
| Appendix A | Table 1 and the numbers in the text | `code/` | evidence only; flagged 10 |

## Credits (as printed in §1.5)
- Theorem A is new as far as we can tell, but it is a routine combination of two arguments, as recorded in `audit_hostile.md`
  and `AUDIT.md`:
  - the transversality method of Peres and Solomyak [PSo] (1998), applied to the subsets C_a + b^mC_b with b as the
    parameter;
  - the packing-measure argument of Peres, Simon and Solomyak [PSS] (2000).
- §1.5 also says that the subset C_a + b^mC_b is the device of [PSo, §2]. This pointer was checked against the source in
  revision 1: their §2 restricts the measure to a fixed cylinder.
- Since revision 1 (paper audit 2, Fix 1), §1.5 also states:
  - [PSo, Theorem 1.1(a)] already gives dim_H(K + C_b) = dim_H K + d_b for every compact K and almost every b ∈ (0, ½)
    with dim_H K + d_b < 1.
  - Hence dim_H(C_a + C_b) = d_a + d_b for every a and almost every b ∈ (0, b^*(a)), as Peres and Solomyak note in their
    discussion of the sets K_γ + K_λ.
  - Theorem A is the analogue of this statement for packing measure.
- Since revision 1 (paper audit 2, Fix 3), §1.5 also states that [PSS] proved almost-every-parameter packing results with
  the contraction ratio as the parameter, citing [So23, §§4.1, 5].
  - These cover transversal one-parameter families of homogeneous self-similar sets on the line, for instance the digits
    {0, 1, 3} with λ ∈ (¼, ⅓).
  - The claim of revision 0 that the treatment of the varying exponent s(b) = d_a + d_b "was not found in those papers" is
    deleted.
  - §1.5 now says that the exponent varies with the parameter as in those families of [PSS]. Here this is handled by the
    localization of the parameter in Lemma 5.4, the identity 2^{−k} = b^{kd_b} in §5.3 and the count of Lemma 5.5.
- Propositions 3.1, B and 3.2 and Lemmas 4.1 and 4.4 are standard, or immediate consequences of the cited results.
  - This is the task's "Propositions 2.1–3.2 and Lemmas 4.1–4.2 standard" in the paper's numbering.
  - The paper adds that the results of §6 are new as far as we can tell, and elementary.
- Orponen [Or] is cited as the hostile audit recommends; what it proves was checked on arXiv:1212.4813v1.
  - The example is the self-similar set K_u generated by x/4, (x+1)/4 and (x+u)/4, with u = Σ_j 4^{−λ_j},
    λ_j ∈ {3^{3^j}, 3^{3^j}+1} and u irrational.
  - dim_H K_u = log 3/log 4 (his Theorem 1.1, "the same as [Ho, Theorem 1.6]", a theorem of Hochman), and 𝒫^s(K_u) = 0.
  - The proof shows Θ^s_*(μ, x) = ∞ μ-a.e. (Claim 2.2). It uses [PSS, Corollary 2.2] and near-coincidences forced by the
    rational approximations of u.
  - This answers Question 2.3 of the Peres–Solomyak survey, quoted in his §1.
  - The paper uses it in §1.5 and in the comment after Problem 2.

## Fixes and where they are applied
- Prop. 3.1: the constant 4^{1+s} of the blind reconstruction (V1), instead of the constructor's 4·8^s.
- Lemma 4.1: ν ≠ 0 (blind V3). The paper adds the convention that the lower bound is +∞ when M = 0.
- Theorem A(ii): the measurability fix of the blind reconstruction, applied in §5.4.
  - Ψ_m(a, b) is the liminf of countably many functions of (a, b), each upper semicontinuous, so Ψ_m is Borel.
  - Hence the set Z = {Ψ_m = ∞ for every m}, which contains the exceptional set, is Borel.
  - Tonelli is applied on the plane.
- Prop. 6.3: k ≥ 0 in the definition of N(r) (hostile).
- Prop. 6.4: α irrational and j_1 ≥ 1 (hostile). The proof also fixes integers I ≥ 1 and n_0 ≥ 1 with a^{n_0} ≤ ρ_*.
- Lemma 6.1: the support statement is made only for λ > 0 (blind E1: it holds for λ ≥ 0 and fails for some λ < 0; only
  λ_{jk} > 0 is used). The same-sign part is bounded by r^s/(2(1−2a)(1−2b)) (hostile audit), whence the paper's C_R.
- Constants of blind E that the verdict allows but the paper does not use:
  - R < 3/(2(1−2b)) + 1/(2(1−2a)(1−2b));
  - g > 1/9;
  - ℰ ≥ N/32.
  The paper keeps the verified constants 1/36 and 1/1152.
- Corrections of the constructor's numerics (§7 there), made from the regenerated outputs in `code/`:
  - the lower end for (0.15, 0.2) is 0.9052, not 0.94;
  - for (0.05, 0.07) only n ≤ 20 is used. Radii below 10^{−27} are not used, since there double-double arithmetic is not
    reliable, and the paper says so;
  - the median of D_n for (1/9, 1/3) starts at 0.5189 at n = 1, not 0.81.
- Corrections made while writing:
  - Remark 5.8 proves invariance of G under a^{±1} and b^{±1} in both directions; the constructor's inclusion gives one
    direction only.
  - In §1.5, the sentence on the families of self-similar sets of [PSS] is stated from the zbMATH review Zbl 0963.28008,
    and the earlier pointer to [Or, §1] is removed: Orponen cites [PSS] only for its Corollary 2.2.
  - In Appendix A, the values of m used by `derivative_check.py` are listed (7, 21, 8, 200, 2000). The script computes
    ⌈4/c_1⌉ in floating point and gets 21 for c_1 = 0.2, which still satisfies m ≥ 4/c_1.
- Revision 1 applies the required fixes of both paper audits, each with the auditor's exact text; details are in
  `REVISIONS.md`. No other statement, proof or constant changed.
  - §1.5, line 132:
    - "every pair with d_a + d_b < 1". This is audit 1 R1 and audit 2 Fix 2; one wording, audit 2's, is used for both.
    - the sentence on [PSo, Theorem 1.1(a)] (audit 2 Fix 1);
    - the sentence on the contraction-ratio results of [PSS] (audit 2 Fix 3(a));
    - the "not found in those papers" claim, replaced (audit 2 Fix 3(b)).
  - Bibliography: the new entry [So23] (audit 2 Fix 3(c)).
  - Appendix A, line 645: "For the first four pairs of Table 1, which are irrational with s < 0.8," (audit 1 R2).
  - The optional suggestions (audit 1 O1–O8, audit 2 O1–O4) are not applied.

## Items flagged for the paper auditors
Items 1–8 are beyond the double-verified list. Items 9–11 are text, numbers and pointers to check.
1. **Remark 3.4 (exact overlap).** The words u = 1^p, v = 0^q and u = 0^p, v = 1^q give the same translation 1 − ρ. So F is the
   attractor of at most 2^{p+q} − 1 maps of ratio ρ, its upper box dimension is less than d_a + d_b, and Lemma 2.4 applies. This
   is from the hostile audit, which recommends it as the written proof, and it was not blind-checked.
2. **Lemmas 2.3 and 2.4.** These are standard and were written here.
   - Lemma 2.3 is one half of the density theorem for packing measure. Its proof uses the Vitali covering theorem for Radon
     measures [Ma, Theorem 2.8], cited by number.
   - Lemma 2.4 is the dyadic box-counting bound for P^s_0.
3. **Constants of Lemmas 4.1 and 4.4.** The verified content is qualitative. The paper proves the explicit bounds
   𝒫^s(supp ν) ≥ 2^{s−2}ν(ℝ)²/M (Lemma 4.1(i)) and 𝒫^s(C_a + C_b) ≥ 2^s c/L (Lemma 4.4), with the transfer (4.2) and the overlap
   identity (4.3).
4. **Theorem A(ii), written form.** This is the measurability argument of §5.4 (Borel Ψ_m, Borel Z, Tonelli), written from
   the blind reconstruction's fix in the paper's own notation.
5. **Remark 5.8.**
   - G has full measure, because C_a + λC_b is similar to a projection of C_a × C_b, H^s(C_a × C_b) > 0 by [NPS, §2.1], and
     the projection theorem of [PSS] applies. That theorem was checked in [Ma04, §2], p. 16.
   - G is invariant under a^{±1} and b^{±1}, with both directions proved.
   - A full-measure invariant set need not contain 1.
6. **The paragraph after Proposition 6.4.**
   - For rational α the conclusion also holds (Remark 3.4 and Lemma 4.1(ii)).
   - For fixed a, the b with α irrational and β(α) = ∞ form a dense G_δ set of measure zero.
   - For such pairs lim sup r^{−s}𝒞_ν(r) = ∞, so a positive answer for every irrational θ cannot rest on bounds for ℰ that are
     uniform in the scale. The same point, in shorter form, is in the abstract and §1.4.
7. **§6.4.** The items are (6.5), Corollary 6.6, the energy (6.7), (ML-E), the averaged form
   ∫_I I^{(δ)}_{s(b)}(ν_b) db ≤ 2|I| + C_{a,I,m} log(1/(2δ)), and the shrinking-target paragraph. The hostile audit checked the
   ML/ML-E reduction and the averaged form; blind E did not include them.
8. **Remark 6.8.** For badly approximable α, the indices counted in N(a^n) satisfy a tower-type recursion, so there are
   O(1 + log^* n) of them. This is from the hostile audit (constant C_7, renamed C_5), and only the hostile audit checked it.
9. **Text written here.**
   - §1.2 (precise form; 𝒫^s ≡ 0 for s > 1);
   - §1.4 (a fixed pair);
   - §1.6 (scope);
   - the opening of §7, and the commentary after Problems 1–3. This includes the claim, from Lemma 2.3, that 𝒫^s = 0 forces
     Θ^s_* = ∞ almost everywhere, and the numerical summary "between 0.55 and 1.26 for four irrational pairs with s < 0.8 …
     down to radii between 3·10^{−12} and 10^{−27}".
10. **Appendix A.** Every number was taken from the outputs in `code/`, regenerated by `code/run_all.sh`. These include:
    - Table 1;
    - the (0.1, 0.13) cross-check [1.0612, 1.0694] against [1.0647, 1.0659];
    - the local-density figures;
    - the Theorem 5.1 averages (107.350–107.922 at r = 10^{−11}; 90.847; 106.18–107.48; the maximum 189.91 at b = 0.10140);
    - the transversality and counting figures, including the 100 flagged sequences, all with exactly zero increments of the
      wrong sign, from `transv_flags.py`.
11. **Literature pointers not checked against the source itself.**
    - [PSo, §2] was on this list in revision 0, at section level, as in the hostile audit. It was checked against the source
      in revision 1, together with [PSo, Theorem 1.1(a)] (see References), and is no longer an open pointer.
    - [Fa]: Hausdorff and upper box dimensions of self-similar sets coincide with no separation condition. The bibliographic
      data are checked on Crossref; the statement was checked only through zbMATH, not against the paper.
    - [Ma]: §5.10 (definition of packing measure), Theorem 2.8 (Vitali for Radon measures) and Theorem 6.11 (density theorem
      for packing measure), cited by number and not checked against the book.
    - [PSS]: two family statements in §1.5. The PDF of [PSS] was not read.
      - The {0, 1, u} statement is from the zbMATH review Zbl 0963.28008.
      - The contraction-ratio statement was added in revision 1, in paper audit 2's text. It is from [So23, §§4.1, 5], a
        survey by one of the three authors, which the paper cites for it.
    - [TT]: cited as the origin of packing measure and, with "cf.", for the density theorem.

## References
Eleven items (ten in revision 0; [So23] was added in revision 1). The bibliographic data of each article were checked on
Crossref (DOI, title, authors, volume, issue, pages, year).
- [Er]: doi:10.1088/0951-7715/20/5/005, Nonlinearity 20 (2007), no. 5, 1145–1161. Theorem 2.13 (arXiv:math/0610891v1, p. 11)
  was checked on the arXiv PDF, which is kept in /tmp only.
  - The hypotheses are homogeneous Cantor sets with closed convex hull [0, 1] and orientation-preserving maps; the
    conclusion is ℋ^{d_λ+d_γ}(C_λ + C_γ) = 0.
  - There is no hypothesis on the dimensions or the ratio. The bibliography entry says that theorem numbers refer to v1.
- [Fa]: doi:10.1090/S0002-9939-1989-0969315-8, Proc. Amer. Math. Soc. 106 (1989), no. 2, 543–554. Content via zbMATH (item 11).
- [Ma]: Cambridge Studies in Advanced Mathematics 44, Cambridge University Press, 1995. The numbers are cited without a check
  against the book (item 11).
- [Ma04]: doi:10.5565/PUBLMAT_48104_01, Publ. Mat. 48 (2004), no. 1, 3–48. §2 was checked on the journal's PDF, kept in /tmp
  only.
  - The Corollary on p. 16: for 0 < s < m and H^s(A) > 0, M^*_s(P_V(A)) > 0 for almost all V.
  - It continues: "Peres, Simon and Solomyak have shown in [PSS1] that M^*_s can be replaced by s-dimensional packing
    measure", where [PSS1] is [PSS].
- [NPS]: doi:10.1007/s11856-011-0164-8, Israel J. Math. 187 (2012), no. 1, 93–116. The content was checked against arXiv v1
  (see Target), and the bibliography entry says that numbers refer to v1.
- [Or]: doi:10.1088/0951-7715/26/11/2929, Nonlinearity 26 (2013), no. 11, 2929–2934. The content was checked on
  arXiv:1212.4813v1, kept in /tmp only (see Credits).
- [PS]: doi:10.1017/S0143385708000369, Ergodic Theory Dynam. Systems 29 (2009), no. 1, 201–221. Cited for the results as
  stated in [NPS, pp. 2, 5].
- [PSS]: doi:10.1007/BF02773577, Israel J. Math. 117 (2000), no. 1, 353–379 (zbMATH Zbl 0963.28008). The content was checked
  through [Ma04, §2] and the zbMATH review, and in revision 1, for the contraction-ratio results, through [So23, §§4.1, 5].
- [PSo]: doi:10.1090/S0002-9947-98-02292-2, Trans. Amer. Math. Soc. 350 (1998), no. 10, 4065–4087. In revision 1 the
  content was checked on a public copy of the journal PDF, kept in /tmp only.
  - Theorem 1.1(a): K is compact, and the family satisfies strong separation on an interval J. Then
    dim_H(K + C_λ) = dim_H K + dim_H C_λ for almost every λ ∈ J with dim_H K + dim_H C_λ < 1.
  - Their K_λ = {(1−λ)Σ a_nλ^n : a_n ∈ {0, 1}} is the paper's C_λ, and strong separation holds for λ < ½.
  - The discussion of Figure 1 says that, by Theorem 1.1(a), dim_H(K_γ + K_λ) = dim_H K_γ + dim_H K_λ for almost every
    point on each horizontal line, and by symmetry on every vertical line.
  - §2 restricts the measure µ to a fixed cylinder set of order N_I.
- [So23]: doi:10.3390/mca28030065, Math. Comput. Appl. 28 (2023), no. 3, Paper No. 65 (published 2023-05-04),
  B. Solomyak, "Notes on the transversality method for iterated function systems—a survey". It was added in revision 1 in
  paper audit 2's text. The bibliographic data were checked on Crossref, and §§4.1, 4.2 and 5 on the open-access PDF, kept
  in /tmp only.
  - §4.1: for almost every λ ∈ (¼, ⅓), the set of sums with digits {0, 1, 3} has zero Hausdorff measure and positive and
    finite packing measure in its dimension log 3/|log λ|. The survey attributes this to Peres, Simon and the author [29].
  - §5: for transversal families of homogeneous self-similar systems on the line, the packing measure in the dimension is
    positive and finite for almost every parameter in the subcritical region.
  - §4.2: the parameter in these families is the contraction ratio λ.
  - [29] of the survey is [PSS].
- [TT]: doi:10.1090/S0002-9947-1985-0776398-8, Trans. Amer. Math. Soc. 288 (1985), no. 2, 679–699 (pages also checked on
  zbMATH).

## Reproducibility (`code/`)
- Contents: 26 files, 112 KB on disk and 40 KB of data.
  - eight scripts: `bb.py`, `corr.py`, `ld.py`, `phi_check.py`, `phi_deep.py`, `derivative_check.py`, `transv_check.py`,
    `transv_flags.py`;
  - `run_all.sh`;
  - 17 output files `*_output.txt`.
- All scripts are single-threaded (numpy and the Python standard library). `run_all.sh` sets the thread variables to 1 and
  regenerates every output; it took 11 min 48 s of wall-clock time here.
- Changes relative to the sources:
  - `bb.py`, `corr.py`, `ld.py` are from `targets/packing-cantor-sums/code_A/`. `bb.py` and `ld.py` are unchanged; `corr.py`
    has one docstring line changed, which now points to §2.2 of the paper.
  - `phi_check.py`, `phi_deep.py` and `transv_check.py` are from `code_hostile/`, with docstrings and comments changed to the
    paper's numbering. In addition, `transv_check.py` has one printed label changed: "Lemma 5.3:" became "Lemma 5.5:".
  - `derivative_check.py` is `code_hostile/lemma51_check.py`, renamed, with its docstring changed to the paper's numbering
    (Lemma 5.3).
  - `transv_flags.py` is new. It replays the random stream of `transv_check.run` and diagnoses the 100 sequences flagged as
    not strictly monotone for (a, I) = (0.2, [0.02, 0.25]).
- Comparison of the regenerated outputs with the originals:
  - Ten outputs are byte-identical: both `corr` runs, `ld_irr6`, `ld_rat2`, `ld_crit`, both `phi_check` runs, `phi_deep` and
    `derivative_check`.
  - Six outputs differ only by the shell timing lines at the end of the originals: the five `bb` runs and `ld_irr1`.
  - `transv_check_output.txt` differs only in the four renamed labels.
  - `transv_flags_output.txt` is identical to an earlier scratch run of the same diagnosis.
- md5 (first 8 hex digits): `bb.py` da7f4260, `corr.py` 4c19a3a3, `ld.py` 47a74684, `phi_check.py` 801101a8, `phi_deep.py`
  faf4b436, `derivative_check.py` d0dfd57a, `transv_check.py` c4f0a296, `transv_flags.py` c4e18fa8, `run_all.sh` f8b21994.
- Evidence only: no statement of the paper depends on these computations.

## Audit record
- Revision 0 (`main.tex` md5 28eb6ace73920c8d8b934be1f24f0318, `main.pdf` md5 6a02727ace0f07527c1ceabfdb3d13c8, 14 pp.) went
  to two independent paper audits.
  - Paper audit 1 (`AUDIT_paper_1.md`, md5 48225d1cc789482812d8305d39eadece; scratch files in `code_audit1/`) returned
    PASS WITH FIXES.
    - R1 (required): §1.5, line 132, "every pair" becomes "every pair with $s<1$".
    - R2 (required): Appendix A, line 645, "the four irrational pairs with $s<0.8$" becomes "the first four pairs of
      Table 1, which are irrational with $s<0.8$".
    - O1–O8 are optional and were not applied.
  - Paper audit 2 (`AUDIT_paper_2.md`, md5 b16a657429f0068a8ac7c1d6976cced6; scratch files in `code_audit2/`) returned
    PASS WITH FIXES. Its required fixes are all in §1.5 and the bibliography.
    - Fix 1: [PSo, Theorem 1.1(a)], with Theorem A as its analogue for packing measure.
    - Fix 2: "every pair with $d_a+d_b<1$".
    - Fix 3: the contraction-ratio results of [PSS], cited through the new entry [So23], and deletion of the claim "not
      found in those papers".
    - O1–O4 are optional and were not applied.
- Revision 1 (`main.tex` md5 798c03a416d40d40a05c5cda0304e672, `main.pdf` md5 8d8248f7ee2871610428f4fa04581902, 15 pp.)
  applies all required fixes with the auditors' exact texts; R1 and Fix 2 use one wording, audit 2's. The list is in
  `REVISIONS.md`. Neither auditor has confirmed it yet.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 798c03a4…, `main.pdf` md5 8d8248f7…,
15 pp.: audit 1 — both fixes applied, the new passages accurate, md5 reproduced; audit 2 — its three §1.5 fixes character for character, [So23] matches
Crossref, clean build). Credit as recorded in `targets/packing-cantor-sums/AUDIT.md`: Theorem A new as far as we can tell but routine (Peres–Solomyak 1998 +
Peres–Simon–Solomyak 2000); N191 PARTIAL; the fixed irrational pair open. Marked final 2026-12-08 08:00 PT.

(History) **Status: awaiting confirmation of revision 1 by both paper auditors** (revision 1: `main.tex` md5
798c03a416d40d40a05c5cda0304e672, `main.pdf` md5 8d8248f7ee2871610428f4fa04581902, 15 pp.).
- History: revision 0 (`main.tex` md5 28eb6ace73920c8d8b934be1f24f0318, `main.pdf` md5 6a02727ace0f07527c1ceabfdb3d13c8,
  14 pp.) went to two independent paper audits, and both returned PASS WITH FIXES (see Audit record).
- Credit as recorded in `targets/packing-cantor-sums/AUDIT.md`:
  - Theorem A and Theorem 5.1 (the constructor's Corollary A and Theorem A) are new as far as we can tell, but routine.
    The paper cites Peres–Solomyak 1998, Peres–Simon–Solomyak 2000 and Orponen 2013.
  - Since revision 1, §1.5 also credits two results: [PSo, Theorem 1.1(a)], of which Theorem A is the analogue for packing
    measure, and the contraction-ratio results of [PSS], cited through [So23].
- The fixed irrational pair remains open, so N191 is PARTIAL.
- §6 is VERIFIED (hostile audit and blind E, level 2) and is kept in its own removable section, following the verdict.
