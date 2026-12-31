Curated by Paata Ivanisvili

# AUDIT — target `pv-cauchy-measures-3` (N054; 22 December 2026, PT)

Third target on N054 (measures in ℂ whose principal-value Cauchy transform vanishes almost everywhere on the measure). Earlier targets: `targets/pv-cauchy-measures-2/AUDIT.md` (structure of the solutions; used here as verified), `targets/cauchy-pv-zero-density/AUDIT.md`.

## Verdict (22 December 2026, 09:15 PT): VERIFIED — N054 stays PARTIAL (stronger)

ν is a finite Borel measure on ℂ, C(ν) the principal value of its Cauchy transform, Cν(z) = ∫dν(w)/(z−w). A *solution* is a complex ν with C(ν) = 0 |ν|-almost everywhere. *Elementary solutions* with the disjoint C¹ arcs γ_1,…,γ_m (end points a_i, b_i): Cν = P/ρ, ρ = ∏((z−a_i)(z−b_i))^{1/2}, P a polynomial of degree < m; with atoms: a rational function in place of P. The arcs of an elementary solution are those that occur in ρ.
- **Theorem 1.** (a) A complex measure without atoms is a solution if and only if it is a limit in total variation of elementary solutions without atoms. (b) With atoms: the same with all elementary solutions, and with the hypothesis C(ν)(z) = 0 at every atom z. (c) On a line: with intervals, and with real P for real ν.
- **Corollary 2.** For a countably 1-rectifiable E with H¹(E) < ∞ and g ∈ L¹(H¹|_E): C(gH¹|_E) = 0 almost everywhere on E if and only if gH¹|_E is a limit in total variation of elementary solutions ν_n without atoms, γⁿ being the union of the arcs of ν_n, with H¹(E Δ γⁿ) → 0.
- **Theorem 3** (ν ≥ 0 on ℝ, m = ν(ℝ) > 0). (a) Exponential formula for all solutions without atoms, with two sets E, F subject to (i) and (iii). (b) With the image {0 < v < πm, u > H(v)} of the upper half-plane under a primitive of Cν: ν is a solution without atoms if and only if for almost every v H(v) > −∞ and limsup_{v′→v}(H(v′)−H(v))/|v′−v| ≤ 0. This answers the Question of Melnikov, Poltoratski and Volberg (Publ. Mat. 52 (2008), p. 306). (c) Approximation in total variation by positive finite-gap solutions of the same mass.
- **Theorem 4.** On a Lipschitz graph: one-to-one correspondence with functions of the Smirnov class on both sides with equal boundary values; the positive solutions are given by a sign condition.
- **Theorem 5** (`supplement_A.md`). A positive measure without atoms is a solution if and only if for every d ∈ (0,1/4) it is, up to d in total variation, the image of a positive elementary solution without atoms under a motion of size d. The same for real measures.
- **Theorem 6** (`supplement_A.md`). The approximation in Theorem 1(a) by the elementary solution on short arcs with the masses ν(I_j). Existence and uniqueness for given arcs and masses hold in general (Lemma 1 of `blind_reconstruction_supplement_A.md`).

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | ee91454daf0ba98d5265ca7f1de45c26 at the audit; now 0cb30c9809ce1e7d3bc09b683ff4f233 (new last section "Errata after the audit") | Theorems 1, 3, 4, Corollary 2 |
| `supplement_A.md` | 0289f7f866f57a5403bc4d1391465b81 at the audit; now 366f0f640989fc900d7ba8db59d3b600 (new last section "Errata after the audit") | Theorems 5, 6 |
| `blind_statements_A.md` | c39500be89215296481ac8693f3ef5a4 | statements for the blind reader, Theorems 1, 3, 4, Corollary 2 |
| `blind_statements_supplement_A.md` | 4a62ebd17b0ae6d18b7f2b7b90f22526 | statements for the blind reader, Theorems 5, 6 |
| `audit_hostile_A.md` | bd004b889f3f211507f654ce06d399d4 | hostile audit of both files; code `code_audit_A/` |
| `blind_reconstruction_A.md` | 421dade2df80705afd91931fe00ef05d | blind reconstruction, Theorems 1, 3, 4, Corollary 2 |
| `blind_reconstruction_supplement_A.md` | 4d1e8ad4edc2b160bc77014d15497421 | blind reconstruction, Theorems 5, 6; code `code_blind_A/` |

The programs are numerical evidence; no proof uses them.

## Checks

1. *Hostile audit A* (07:39–08:21 PT; final before the auditor opened any blind report): all claims VALID, no error in a proof; fixes F1–F8 on credit and wording. Attacked: the choice of the arcs and the mass near their ends, the step from the compact set to arcs, the correction by the Hahn–Banach theorem, the atoms, existence of the principal values of the limit; Theorem 3(b) in both directions, also for the value −∞; Lemma 7.1 on unbounded graphs; for Theorems 5 and 6 the kernels of small norm, the compactness argument with the periodic chain, the grading of the lengths, the arcs on which the density is real.
2. *Blind reconstructions, level 1* (statements only; no hints exist for this target): all claims VALID with complete own proofs. (a) Theorems 1, 3, 4, Corollary 2: started 07:40 PT, last change of the file 08:47 PT. The proof of Theorem 1 is different: a bound ‖ψ‖₄ ≤ S‖C(ψ)‖_{L⁴(A)} for all subsets A of fixed arcs, from ∫(ψ+iHψ)⁴ = 0 on the line, and its dual. In Theorem 3(b) the second half uses only the one-sided linear bound for H. (b) Theorems 5, 6: started 08:01 PT, last change 08:47 PT. The key estimate is proved by an energy bound in ℓ² and weights, not by compactness; the "if" part by analytic dependence on the motion. Both reports give 08:40–08:55 PT for their searches in the literature, which is later than the last change of the files; this concerns the time stamps only.
   *Corrections asked for:* the meaning of "carried by the arcs" in Corollary 2 and in Theorem 6 (errata W1, W2; applied on the sheet by the definition of the arcs of an elementary solution). The hostile audit had used this meaning without saying that the words allow another one.
3. *Recorder*, who is also the hostile auditor: one complete reading of both blind reports, 09:06–09:08 PT, no gap found. Checked again in detail: Lemma 1 of the supplement report (energy argument), Lemmas 1–3 and Section 8.4 of the first report, the argument for the preimages of sets on a line under polynomials.

## Decision on the label

Three neutral readers were asked whether N054 is solved. All three votes are PARTIAL, with a certainty of about 70 %, 70 % and 65 % (`catalog/recheck/panel_N054_1.md`, `panel_N054_2.md`, `panel_N054_3.md`, 09:03–09:08 PT). The decision was taken after the first two. Main reasons: Theorems 1 and 5 are approximation theorems and give no test for a given measure; for positive measures, the class of the source, it is open which sets carry solutions; solutions with atoms. The auditor had recommended "solved" with a qualification and called it a judgement call. **N054 stays partial**; the words "full characterization" are not used.

## Fixes

W1, W2, W3 (wording), F1 (credit for the correspondence with H), F2 (non-negative and complex measures), F3 (E and F are not free), F4 (Widom, Clancey, classical method), F5 (compact support in the source), F6 (sign in S5), F7 (tools): errata at the end of `constructor_A.md` and `supplement_A.md`; applied on the sheet where they concern it. The result of Aleksandrov of 1979 (F4) is in the errata only.
**R1 (found by the recorder; it concerns the constructor's text and also Section 7 of the audit).** "Conjecture 5.13 of Martínez-Finkelshtein and Rakhmanov is false" says more than what was verified. Verified is the negative answer for *compact* polar sets, that is, to Problem 5.1 of the list of W. Van Assche (2008). The sheet says exactly this.

## Not verified: not on the sheet, not part of the record

- `audit_hostile_A.md`, Section 5.3 (Proposition M: a positive solution without atoms that gives measure 0 to every C² arc, so that the motion in Theorem 5 cannot be avoided); Section 3.3 (second proof of Theorem 3(b) with the formula C(ν)(x(v)) = −πg(x(v))·D⁺H(v)); Section 5.4 (Theorem 5 for positive measures with atoms, outline).
- Remarks of the three readers on positive solutions on real-analytic arcs: `catalog/recheck/panel_N054_1_remark.md`, `panel_N054_3_remark.md`, and point 3 of `panel_N054_2.md` (a cubic). Readers 1 and 3 state that they did not open the other votes; both give a proof of the same statement: if a real-analytic arc carries a non-zero positive solution without atoms, it is a segment. There is no hostile audit of it yet.
- The remark on atomic solutions in `panel_N054_2.md`.
On the sheet with the note "checked by the hostile audit only": preimages of sets on a line under polynomials carry positive solutions (`constructor_A.md`, Section 8).

## Known and new

Known: the form P/ρ on given arcs; Theorem 3(a) (exponential representation); in Theorem 3(b) the correspondence between measures and domains (Melnikov, Poltoratski and Volberg; Eremenko and Yuditskii 2012); complex solutions on every bounded set of positive length on a line (Widom 1960, Clancey 1975); the model of Theorems 1(c) and 3(c) for Jacobi matrices (Poltoratski and Remling 2011); the method of Theorem 4.
New as far as we can tell: Theorem 1, Corollary 2, the criterion in Theorem 3(b), Theorem 4 as stated, Theorems 5 and 6.

## Recorded: N054 stays partial

Closed: the first item of "What remains" on the sheet, all densities on a given rectifiable set, in the sense of approximation (Corollary 2), and with a parametrization on a Lipschitz graph (Theorem 4). Answered: the Question of 2008 on comb-like domains.
Open: (i) which rectifiable sets carry a non-zero positive solution without atoms; (ii) a characterization of the solutions with atoms (Theorem 1(b) keeps the equation at the atoms as a hypothesis, so it says nothing about purely atomic measures).
The sheet: new parts (A) = Theorem 1, Corollary 2, Theorem 6; (B) = Theorem 5; (C) = Theorem 3; (D) = Theorem 4. The old items (1)–(5) keep their numbers.

## Sentences that become outdated (not changed)

- `paper/pv-cauchy-structure/main.tex`, l. 699 ("We do not have a description of the weights g …"): answered in the sense above. L. 138–140: for sets on a line the existence of complex solutions is in Clancey 1975 (credit). A short note is enough. *(Done on 22 December 2026: dated note at the end of Section 10; the credit to Widom and Clancey is in Section 1.3.)*
- `targets/pv-cauchy-measures-2/AUDIT.md`, section "Recorded": "Open: a description of all weights g for a given rectifiable set E".

**Added on 2026-12-30, 15:27 PT.** The approximation theorem of this folder (limits in total variation) is the first step in the proof of a parametrization of all finite complex solutions: Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom).

**Added on 2026-12-30, 22:55 PT.** N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
