# Revisions after the paper audits — paper/nonsmooth-decay

Both paper audits of the 19-page version (main.tex md5 5c1e51d9…, 832 lines) returned **PASS WITH MINOR REVISIONS** and found no
mathematical error: `AUDIT_paper_1.md` (required R1(a)–(d), R2, R3; optional O1–O9) and `AUDIT_paper_2.md` (required R1; optional
O1–O6). Every required change was made. All optional suggestions were adopted except audit 2 O6; parts of audit 1 O1 and audit 2 O2
were adopted in a reduced form. Each is listed below, with the reasons. Section, lemma and line references are to the revised paper
unless stated otherwise.

This first part describes Revision 1 (19 pages). Revision 2, which adds the results for C^1 and C^{1,α} nonlinearities, is described
at the end, under "Revision 2"; its section, lemma and line numbers refer to the Revision 2 paper. Revision 2.1, the fixes requested by
paper audits 3 and 4 of Revision 2, follows under "Revision 2.1".

## Audit 1 — required

- **R1(a), §1.1 (old line 68).** *Asked:* the sentence "For a smooth nonlinearity such as the bilinear model, every bounded solution
  is smooth by [NZ, Theorem 1.3] …" is wrong; NZ Theorem 1.3 requires (1.2) on all of H, and the bilinear model satisfies it only
  near 0. *Done:* the sentence is replaced. The new text says that the manifold of [PZ1] consists of solutions of the bilinear model, so
  the quoted problem concerns G(x) = B(x, x). It also says that, since DG(z) = B(z,·) + B(·,z) depends linearly on z, this map does not
  satisfy (1.2) on all of H, as [NZ, Theorem 1.3] requires, unless G ≡ 0. So [NZ, Theorem 1.3] does not show that every bounded solution
  of the bilinear model is smooth; it applies to the solutions of small supremum norm. The restatement of NZ Theorem 1.3 just above
  (G ∈ C^∞(H; H), G(0) = 0, sup‖DG‖ ≤ 1/4, sup‖D^lG‖ < ∞ for l ≥ 2, bounded weak solutions) was checked against
  `data/src/P134/main.tex` (condition (1.2), Theorem 1.3, Remark 1.1) and is unchanged. In the same paragraph (old line 62),
  "it satisfies (1.2) near 0" now reads "it satisfies the bound on DG in (1.2) only near 0".
- **R1(b), §1.1 (old line 78).** *Asked:* "That problem concerns smooth nonlinearities, for which all bounded solutions are smooth, …"
  repeats the error; add that the scaling G ↦ λG(·/λ) also preserves (1.2). *Done:* the sentence now reads "That problem concerns a fixed
  smooth nonlinearity, the bilinear model, and asks for solutions that are not small in H^1." The suggested clause that
  [NZ, Theorem 1.3] covers only the small solutions is not repeated here, because the paragraph after the quotation now says it (R1(a)).
  Appended after "…which satisfies (H_γ) as well.": "The same scaling preserves (1.2); smallness is meaningful only for a fixed
  nonlinearity such as B(x, x), whose natural scale is 1/‖B‖." The last sentence of the paragraph now reads "The problem of [NZ] for
  the bilinear model remains open (Section 12)."
- **R1(c), §12, first item (old line 772).** *Asked:* the open problem is trivial as stated (G ≡ 0 qualifies); reformulate it for the
  bilinear model with B fixed. *Done:* the item is renamed "The bilinear model". It now asks: for a fixed bounded bilinear map B and
  G(x) = B(x, x), are there bounded decaying solutions that are not small in H^1, that is, backward extensions of the stable manifold
  of [PZ1]? It explains why the question is trivial for the class (1.2) as a whole: the class contains G ≡ 0 (with x(t) = Me^{−t}e_0,
  of H^1 norm M, for A as in Theorem A) and is invariant under G ↦ λG(·/λ). It also says that, for the bilinear model, [NZ, Theorem 1.3]
  applies to solutions of small supremum norm but not directly to solutions whose values reach the region where ‖DG‖ > 1/4. The old
  "Large solutions" item, which said the same, is merged into this item. The second question is made precise in "Intermediate
  regularity" (audit 2 O3 below).
- **R1(d), §1.5 (old line 170).** *Asked:* the summary of [Iv2] omits the hypothesis (1.2). *Done:* the sentence now states the
  hypotheses of [Iv2, Theorem A] exactly, checked against `paper/smooth-backward-uniqueness/main.tex`, lines 88–101. They are:
  G ∈ C^∞(H; H) satisfies (1.2), and, in addition, the Cauchy estimates ‖D^lG(z)‖ ≤ C l! ρ^{−l} hold for all l ≥ 2 and all z in a
  closed ball that contains x(t) for almost every t > 0, with constants C ≥ 0, ρ > 0. The locator [Iv2, Theorem A] is added.
- **R2, §1.5 (old line 172).** *Asked:* only Proposition D(b) uses [NZ, Lemma 2.3]. *Done:* the attribution now reads "(part (a) from
  the decomposition in the proof of [Iv1, Proposition 6.1], and part (b) from the energy argument in the proof of
  [Iv1, Proposition 6.2], which is based on [NZ, Lemma 2.3])". The sentence after the proof of Proposition D was already correct and is
  unchanged.
- **R3, bibliography [PZ2].** *Asked:* [PZ2] is published. *Done:* the entry now ends "J. Math. Anal. Appl. 475 (2019), no. 1,
  190–202; arXiv:1701.04443." The title is unchanged; it matches the published one.

## Audit 2 — required

- **R1, bibliography [PZ2].** Same as audit 1 R3; done. The locator [PZ2, §1] is unchanged, as the auditor notes.

## Audit 1 — optional

- **O1, [NZ, Remark 1.2].** *Asked:* mention it near Lemma 2.9 and at the optimality remark after Theorem C, saying either that
  Lemma 2.9 extends to γ < 1 or that γ ≤ 1/4 is only for convenience. *Done (reduced form):* a sentence after Lemma 2.9 says that,
  by [NZ, Remark 1.2], the condition sup‖DG‖ ≤ 1/4 in [NZ, Theorem 1.3] can be weakened to sup‖DG‖ ≤ γ for any γ < 1, "with
  essentially no change in the arguments". It adds that only a sketch of the changes is given there, and that the paper uses Lemma 2.9
  only as stated, for γ ≤ 1/4. The optimality remark after Theorem C now ends with "for 1/4 < γ < 1 see the comment after Lemma 2.9".
  *Not done:* Lemma 2.9 is not extended to γ < 1, and the 1/4 in γ_p (Theorem 8.3) is not relaxed. NZ give only a footnote sketch,
  and an extension would be a new statement requiring verification.
- **O2, failure on L^1 (old lines 170 and 568).** *Done.* §1.5 now cites [PZ2, §1], [Z1, Lemma 1.3] and [NZ, §5] for "bounded for
  1 < p < ∞ but in general not for p = 1 or p = ∞". It says that the boundedness is proved in [PZ1, §4], that [PZ1, Example 4.7] shows
  the failure for p = ∞, and that the failure for p = 1 follows by duality. The paragraph after Lemma 8.2 gives the reason:
  T_A^* = T_{−A}, and T_{−A} is conjugate to T_A by the time reflection t ↦ −t. [NZ, §5] was re-checked (`data/src/P134/main.tex`,
  line 1779) and states both failures.
- **O3, "uniform" L^p bound (old line 150).** *Done:* §1.3 now says "The L^p bound for each fixed A is known [PZ1, PZ2, Z1], and its
  uniformity in A follows from the proof of Lemma 8.2; Theorem 8.3 follows from the uniform bound by a standard perturbation argument."
- **O4, notation clash.** *Done:* the L^2 bound in Theorem 8.1 is renamed N_0, in the statement, the paragraph after it, and the
  conclusion of the proof of Lemma 8.2 (N_0 = 1). A_0 remains only as the restriction of A in Section 4.
- **O5, Lemma 2.2.** *Done:* after the lemma, one sentence shows that the hypothesis g(t) → 0 is automatic. By the chord condition and
  x(t) → 0, g(t) has a limit g_∞, so (Ax)'(t) → g_∞. Then ⟨Ax(t), g_∞⟩ ≥ ½‖g_∞‖^2 t − C for large t, and Ax(t) → 0 forces g_∞ = 0.
- **O6, abstract attribution.** *Done:* the last sentence of the abstract now reads "The question of Nazarov and Zumbrun, which
  concerns the bilinear model G(x) = B(x, x) studied by Pogan and Zumbrun, remains open." This removes the misattribution "the
  bilinear model of Nazarov and Zumbrun". The suggested "and by Nazarov and Zumbrun" is omitted, because the same sentence already
  names them.
- **O7, MSC.** *Done:* 42B15 is replaced by 42A45.
- **O8, source of Proposition D (old line 172).** *Done, slightly reworded.* [Iv1, Propositions 6.1, 6.2] are backward-uniqueness
  statements, so Proposition D is not literally contained in them. The novelty list therefore says "Proposition D follows from the
  arguments of the companion paper [Iv1]", followed by the corrected attribution of R2. The sentence introducing Proposition D after
  Theorem C, which said "known in substance", now says the same, with the citation.
- **O9, script label.** *Done:* see audit 2 O4.

## Audit 2 — optional

- **O1, Remark 3.4(a).** *Done:* "…and the same properties, with the times in (iv) and (v) restricted to [0, ∞), that is, with
  0 < h ≤ min{1/2, t_0} in (iv) and t ≥ 0 in (v)."
- **O2, "Lemma 8.2 is known".** *Done at all three places:*
  - the novelty list in §1.5 says "Lemma 8.2 is known in substance [PZ1, PZ2, Z1]";
  - §1.3 distinguishes the fixed-A bound from its uniformity (audit 1 O3);
  - the paragraph after Lemma 8.2 begins "Lemma 8.2 is known in substance". It gives the fixed-A results with their locators and adds
    "The uniformity in A and the dependence of the bound on p are not stated there; they follow from the proof below". It also notes
    that the Mikhlin bounds hold uniformly in A.

  *Not adopted:* the clause "and also from the Mikhlin theorem for operator-valued symbols on Hilbert spaces". The pre-audit revision
  removed that route and its reference, and the paper proves Lemma 8.2 through Theorem 8.1 only. Reinstating it would need a precise
  statement and a reference.
- **O3, §12 "small first derivative".** *Done:* the item "Intermediate regularity" now reads: "Let 0 < γ ≤ 1/4. Is there, for some
  α ∈ (0, 1), a nonlinearity G ∈ C^1(H; H) with DG Hölder continuous of order α, G(0) = 0 and sup‖DG‖ ≤ γ, together with a bounded
  self-adjoint operator A and a bounded decaying solution of (1.1) that is not Lipschitz on any neighbourhood of some time t_0 > 0?"
  It goes on: for G ∈ C^1 such solutions exist (Corollary 10.3). For G ∈ C^2(H; H) with G(0) = 0, sup‖DG‖ ≤ 1/4 and sup‖D^2G‖ < ∞,
  [NZ, Remark 1.4], "which is stated there without a separate proof", gives C^1 solutions. Granting it, there are no such solutions for
  these G, and the curves of Theorems A–C are not solutions for any of them. In the same spirit, §1.3 now says "a C^1 nonlinearity
  with G(0) = 0 and sup‖DG‖ ≤ 1/4 gives H^1_loc solutions (Lemma 2.9), but not necessarily C^1 or Lipschitz ones". It previously
  said "with small derivative".
- **O4, `code/check_thmB.py`.** *Done:* the printed label is now "(proved bound (8/7) a = 0.5714)", matching §7 and Lemma 4.2, and
  the docstring states ‖x(t)‖ ≤ (8/7) a e^{−3t/4} ≤ ε e^{−3t/4}. The script was re-run, and `check_thmB_output.txt` was regenerated.
  Only the four labels changed; every number is identical. The values quoted in §7 still match: chord ratios 0.1326, 0.5287 (case P) and
  0.0748, 0.3083 (case N), residual at most 2.45·10^{−9}, and max ‖x(t)‖e^{3t/4} = 0.500000.
- **O5, [NZ, Remark 1.2].** *Done:* see audit 1 O1.
- **O6, why [JZ] is used.** *Not adopted.* The paper uses [JZ, Theorem 34] as stated. A sentence about a flaw in an earlier,
  uncited proof would be a claim about another paper that has not been checked here, and the paper's argument does not depend on
  that history.

## Compilation and files

- main.tex: 832 lines, md5 68ca4122fd25ad3848c0b86faa0cfdbf. main.pdf: **19 pages**, md5 1e74e85c9ec6d5caf5ae2647f231c9cd.
  pdflatex, three runs; the log has no warnings, overfull or underfull boxes, or undefined references, and auxiliary files are removed.
  The PDF metadata has Author "Curated by Paata Ivanisvili" and empty Creator and Producer.
- code/check_thmB.py (md5 447564f2849749acefa68b50f5c1e2b7) and code/check_thmB_output.txt (md5 4f0592542b8f65883ae61e414fc5b198)
  changed as described. The other scripts and outputs are unchanged.
- The mandated acknowledgment is still the last line before the bibliography. No other names of companies, labs or software agents
  appear in any file of this directory.

---

## Revision 2 — C^1 and C^{1,α} nonlinearities (applied 2026-12-21 02:49 PST; acknowledgments corrected 02:55 PST)

Revision 2 adds the verified result of the continuation run on the C^{1,α} threshold and the corrections that came with it. Sources:
- `targets/nonsmooth-decay/constructor_B.md`: claims B1–B5.
- `targets/nonsmooth-decay/audit_hostile_B.md`: no mathematical error; attribution fix H1; optional edits in §7 and §9.
- `targets/nonsmooth-decay/blind_reconstruction_B.md`: D1–D5 VALID with independent proofs. It also contributes the wording issue at
  old l. 619 (§8.2), an energy-only proof for α > 1/2 (§6.4), and the question of norm versus strong continuity (§8.3).
- The coordinator verdict in `targets/nonsmooth-decay/AUDIT.md` (2026-12-21 02:13 PT): B1, B2, B3, B4′ and B5 verified. Credit goes to
  NZ Remark 1.2, NZ Remark 1.4, the 2023 talk abstract, Prüss–Schnaubelt and Benedek–Calderón–Panzone. The open question about the
  weakest modulus of continuity of DG also comes from this verdict.
- The two optional points of the audit 1 re-review of Revision 1 (`AUDIT_paper_1.md`, "Optional (not blocking)").
- The reviser brief for Revision 2: the new section, the open problems and the disclosure sentence.

Line numbers below are those of the Revision 2 main.tex (1010 lines). "Old" line numbers refer to Revision 1 (832 lines).

### New Section 12, "Regularity for C^1 and C^{1,α} nonlinearities" (lines 784–939)

- **What.** The new section is inserted before "Open problems", which becomes Section 13. It introduces the hypothesis (C^1_γ):
  G ∈ C^1(H; H), with G Fréchet differentiable and DG continuous in the operator norm, G(0) = 0 and sup‖DG‖ ≤ γ.
  - §12.1. Lemma 12.1 gives bounds on the frozen symbol m_{A,P_0}(ω) = (iωA + I − P_0)^{−1}, with no commutation between A and P_0
    assumed: ‖m‖ ≤ (1−γ)^{−1}, ‖ωm′‖ ≤ 2(1−γ)^{−2} and ‖ω^2 m″‖ ≤ 8(1−γ)^{−3}. Lemma 12.2 gives the uniform L^p bound
    C_{p,γ} ≤ C_1(1−γ)^{−3} max{p, (p−1)^{−1}}. Its proof goes through Theorem 8.1: a dyadic decomposition of the symbol, the kernel
    bounds, the Hörmander condition, and duality via T_{A,P_0}^* = T_{−A,P_0^*}. Lemma 12.3 is the frozen identity v = T_{A,P_0}F.
  - §12.2. Lemma 12.4 derives the differentiated equation (Ay)′ = −y + Py, where P(t) = DG(x(t)) is norm-continuous and Ay = −x + G(x)
    is bounded. **Proposition 12.5 is B1:** x′ ∈ L^p_loc for every p < ∞. The proof freezes P on short windows, sums a Neumann series in
    L^2 ∩ L^p, and concludes by uniqueness in L^2.
  - §12.3. Lemma 12.6: L^p differences of order β > 1/p give Hölder continuity of order β − 1/p. **Theorem 12.7 is B2:** if DG is
    α-Hölder on bounded sets, then x ∈ C^1, x′ is locally θ-Hölder for every θ < α, and x is locally Lipschitz.
  - §12.4. Corollary 12.8 has three parts.
    - (a) Corollary 10.3 is sharp in the Hölder scale (**B3**).
    - (b) γ_p^{opt,1} = 1 for every p < ∞, and γ_p^{opt} = 1 for p ≤ 2 (**B4′**).
    - (c) The case γ = 1 fails, by A = 0 and G = Id (**B5**).
- **Why and source.** These are constructor B's claims B1–B5, verified in the coordinator verdict of 2026-12-21 02:13 PT. The proofs
  are written in the style of the paper and reuse Theorem 8.1 (BCP), the proof of Lemma 8.2 (invertibility of I + iωA, duality) and
  Lemma 2.8 (NZ Lemma 2.3). The paper says that Lemma 12.2 is known in substance. It states Weis's operator-valued Mikhlin theorem
  [We, Theorem 3.4] with its hypotheses; R-boundedness is automatic in a Hilbert space, as hostile audit B §7 notes. The paper's own
  proof goes through Theorem 8.1, as for Lemma 8.2, because the uniformity in A and P_0 and the dependence on p and γ are used.
- **Remarks folded in.**
  - Remark 12.9(a): a locally Hölder DG suffices, and in particular so does every G ∈ C^2 with γ < 1. Source: hostile audit B, §5.2 and
    the verdicts on B2 and B3 ("a locally α-Hölder DG suffices"; "can be relaxed to G ∈ C^2"). This gives the C^1_loc part of the case
    r = 2 of NZ Remark 1.4, with γ < 1 in place of 1/4.
  - Remark 12.9(b): norm versus strong continuity of DG (blind reconstruction B §8.3). Proposition 12.5 uses norm continuity, and it is
    not known whether it holds when DG is only strongly continuous. For Theorem 12.7 the distinction does not arise, by the uniform
    boundedness principle.
  - Remark 12.9(c): p = ∞ cannot be reached (Corollary 12.8(a)). The curve of Theorem 9.1 is not a solution for any G satisfying
    (C^1_γ) with γ < 1. Source: blind reconstruction B §8.2.
  - Remark 12.10: an energy-only proof of x ∈ C^1 for α > 1/2, and the reason the iteration stalls for α ≤ 1/2 (blind reconstruction B
    §6.4).
- **Not adopted.** Hostile audit B (§9, verdict on B1) notes that B1 holds locally for every weak L^2_loc solution, bounded or not. The
  paper treats bounded solutions throughout and takes the continuity of x from Lemma 2.9.

### H1: Lemma 2.9 for every γ < 1 (lines 72, 78, 101, 127, 286–301, 604, 631, 705)

- **Asked.** Hostile audit B, fix H1, and item 3 of the brief. NZ steps 1–2 work for every γ < 1, as the footnote to NZ Remark 1.2 says.
  Update old lines 101, 127 and 289 and the remark after Theorem 8.3, citing NZ Remark 1.2. A short alternative proof may be included,
  credited as an alternative.
- **Done.**
  - Lemma 2.9 (l. 286) is now stated for (H_γ) with γ < 1. Its proof (l. 290) attributes it to NZ steps 1–2 together with NZ Remark 1.2
    and its footnote, and lists the changes:
    - the energy inequalities have −2(1−γ);
    - ‖AΔ_τx(t)‖ ≤ (1+γ)∫_t^{t+τ}‖x‖ replaces the bound with 2;
    - NZ Corollary 2.2 is applied to h := AΔ_τx/(2(1−γ)τ) and Δ_τx/τ;
    - the rate e^{−t} becomes e^{−2(1−γ)t}.

    The case A = 0 is treated separately. These changes were checked against the NZ source (arXiv:2203.14862v1: (2.3), (2.5),
    Corollary 2.2, and the footnote to Remark 1.2).
  - Old l. 289 ("only a sketch of the changes is given there. We use Lemma 2.9 only as stated, for γ ≤ 1/4") is replaced by a short
    alternative proof of the local part x ∈ H^1_loc (l. 293–301). It is credited as an integrated form of the energy argument of NZ that
    uses only Lemma 2.8, which is how hostile audit B §3.1 describes the constructor's Lemma H.
  - l. 72 (§1.1) now reads "Steps 1 and 2 of the proof of [NZ, Theorem 1.3] use only (H_{1/4}), and, as noted in [NZ, Remark 1.2], they
    work for every γ < 1", and it states the conclusion for γ < 1.
  - l. 101 and l. 127: "for γ ≤ 1/4" becomes "for γ < 1". The pointer "for 1/4 < γ < 1 see the comment after Lemma 2.9" is removed.
  - The novelty list (l. 176) says that Lemma 2.9 consists of NZ steps 1–2, which work for γ < 1 by NZ Remark 1.2.
  - Consequence for Theorem 8.3 (l. 604): γ_p := min{1/4, 1/(2C_p)} becomes γ_p := 1/(2C_p). Step 0 needs Lemma 2.9 only for γ ≤ 1/2,
    since C_p ≥ 1. The same change is made in §1.3 (l. 150) and in Remark 9.3(a) (l. 705). The lower bound c_0/p of Corollary 9.2 is
    unchanged.
  - Abstract: "For γ < 1 their argument still shows that bounded solutions lie in H^1_loc and decay exponentially."
  - l. 78: see "Other changes" below.

### The remark after Theorem 8.3 (old l. 619, now l. 631)

- **Asked.** Item 2 of the brief, blind reconstruction B §8.2, hostile audit B §4.2 and §9, and the coordinator verdict. The sentence
  "The same proof with G ∈ C^1 and sup‖DG‖ ≤ γ_p gives nothing more, since B(t) is then DG(x(t)), still only a bounded measurable
  family" gives a wrong reason, because DG(x(t)) is then norm-continuous in t.
- **Done.** The remark now says the following.
  - For p = 2 the conclusion holds for every γ < 1, by Lemma 2.9.
  - For p = ∞ it fails for every γ > 0, by Theorem A, and also for G ∈ C^1, by Corollary 10.3.
  - The proof uses only that B(t) is measurable with ‖B(t)‖ ≤ γ, and it absorbs the perturbation on the whole line, which needs
    γ ≤ γ_p.
  - If G ∈ C^1, then B(t) can be replaced by DG(x(t)), which depends continuously on t in the operator norm. Freezing it on short time
    intervals gives x′ ∈ L^p_loc for every p < ∞ and every γ < 1 (Proposition 12.5).

### Open problems (Section 13, lines 941–947)

- "Intermediate regularity" is answered and replaced by "The modulus of continuity of DG" (l. 945).
  - The Hölder case is settled (Theorem 12.7, Corollary 12.8(a)), and continuity alone is not enough (Corollary 10.3).
  - The question asks for the weakest modulus of continuity of DG that forces all bounded solutions to be locally Lipschitz.
  - The proof of Theorem 12.7 needs a power modulus: it uses L^p with p < ∞, and Lemma 12.6 requires β > 1/p.
  - Along the curve of Corollary 10.3, the modulus at x(1) is logarithmic, of order (log(1/r))^{−1/2} (Remark 10.4(b)).
  - The item asks whether the square-Dini condition ∫_0^{1/2} ω(r)^2 dr/r < ∞ suffices. (log(1/r))^{−1/2} just fails this condition,
    and (log(1/r))^{−1/2−ε} satisfies it.

  It is stated as a question. Source: item 4 of the brief and the coordinator verdict.
- "The bilinear model" and "The singular set" are unchanged.

### Abstract and introduction

- Abstract (l. 44): one new sentence on the result ("This is sharp in the Hölder scale: if G ∈ C^1, G(0) = 0 and sup‖DG‖ ≤ γ < 1, then
  for every A bounded solutions have derivatives in L^p_loc for every p < ∞, and they are C^1 if DG is in addition Hölder continuous on
  bounded sets."), plus the γ < 1 form of the H^1 statement (H1).
- §1.3 (l. 150–158).
  - The dependency sentence now covers Section 12.
  - γ_p := 1/(2C_p).
  - The "Third" paragraph now cites Proposition 12.5 (W^{1,p}_loc for every p < ∞ when γ < 1) in place of Lemma 2.9 with 1/4.
  - A new "Fourth" paragraph summarizes Proposition 12.5, Theorem 12.7 and Corollary 12.8.
- §1.5, new paragraph (l. 174), on the background of Section 12.
  - The case r = 2 of NZ Remark 1.4, which NZ state without a separate proof.
  - The talk abstract [Zu] (K. Zumbrun, Analysis of Fluids and Related Topics seminar, Princeton University, 9 February 2023, joint work
    with F. Nazarov), cited as an announcement of C^1 regularity for small solutions when |dG| ≤ γ < 1. Read for nonlinearities that
    are only C^1, the announcement is contradicted by Corollary 10.3, whose solutions are arbitrarily small (hostile audit B §7). The
    paper says that presumably the smoothness assumptions of NZ are understood there.
  - The freezing device is credited to Prüss–Schnaubelt [PS], and the multiplier bound to Benedek–Calderón–Panzone [BCP].
- §1.5, novelty list (l. 176).
  - Proposition 12.5 and Theorem 12.7 join the results on which the novelty rests, with "the methods are standard, and C^1 regularity
    was announced in [Zu]".
  - Lemmas 12.1, 12.3, 12.4 and 12.6 are called elementary, and Lemma 12.2 known in substance [We, Theorem 3.4].
  - Corollary 12.8 is listed as a combination of Corollary 10.3, Proposition 12.5, Theorem 12.7 and the example A = 0, G = Id.
- Organization (l. 179): "Sections 8–12 contain the further results".
- Bibliography (new entries).
  - [PS] J. Prüss and R. Schnaubelt, J. Math. Anal. Appl. 256 (2001), no. 2, 405–430 (l. 990–991).
  - [We] L. Weis, Math. Ann. 319 (2001), no. 4, 735–758 (l. 999–1000).
  - [Zu] the talk abstract (l. 1005–1006).

  The publication data were checked online.

### Other changes

- Remark 10.4(b) (l. 759) now makes the logarithmic modulus at x(1) explicit, using the clock:
  ‖DG(x(t)) − DG(x(1))‖ ≤ C(log(1/‖x(t) − x(1)‖))^{−1/2}. The old "So the construction does not give G ∈ C^{1,α}" is replaced by the
  consequence of Theorem 12.7: no G ∈ C^1 with G(0) = 0, sup‖DG‖ < 1 and DG Hölder on bounded sets has this x as a solution.
- Remark 10.4(c) (l. 761): the curve of Theorem 9.1 is not a solution for any such C^1 nonlinearity (Remark 12.9(c)).
- Audit 1 re-review, optional point 1 (old l. 570, now l. 582). Done: "and its failure for p = ∞, for a particular diagonal A, in
  [PZ1, Example 4.7]; this gives the failure for p = 1 for the same A".
- Audit 1 re-review, optional point 2 (l. 78). Done: "for Lipschitz nonlinearities with constant γ < 1, bounded decaying solutions are
  H^1 in time but need not be Lipschitz". This uses γ < 1 rather than the suggested 1/4, because of H1.
- Revision 1 items that were not done are now addressed.
  - Audit 1 O1 ("Lemma 2.9 is not extended to γ < 1, and the 1/4 in γ_p is not relaxed") is addressed by H1, after hostile audit B
    checked the extension against the NZ source.
  - Audit 2 O2 (the operator-valued Mikhlin theorem) is addressed by the paragraph after Lemma 12.2, which states [We, Theorem 3.4] with
    its hypotheses (checked by hostile audit B). The paragraph after Lemma 8.2 is unchanged except for optional point 1.

### Acknowledgments (lines 949–950)

- The Acknowledgments subsection now reads exactly "The proofs in this paper were generated using Grok Bot using Grok Build.", and the
  earlier acknowledgment ("This work was done with ...") is deleted. Source: `targets/ROLES.md` lines 7–9, the continuation-run rule,
  which for new versions supersedes the exception at line 67, as the coordinator confirmed after the first Revision 2 build. This
  matches `paper/exp-sum-zeros/` and `paper/large-spaces/`.
- The author line is unchanged ("Curated by Paata Ivanisvili"). There is no affiliation or e-mail, and no other product or company
  names.

### Compilation and files (Revision 2)

- main.tex: 1010 lines, md5 2b1badbd40c0e76a00f60c94f20c39c0. main.pdf: **25 pages**, md5 69004c048b971ee65e32763f4111f16a.
- Built with `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs. The log has no warnings, overfull or
  underfull boxes, or undefined references, and the auxiliary files are removed.
- PDF metadata: Author "Curated by Paata Ivanisvili", empty Creator and Producer. The font set is the same as in Revision 1, all fonts
  embedded.
- code/ is unchanged: Section 12 has no numerics. AUDIT_paper_1.md and AUDIT_paper_2.md are unchanged; they audit Revision 1.

---

## Revision 2.1 — fixes after paper audits 3 and 4 (applied 2026-12-21 03:27 PST)

Paper audits 3 and 4 of Revision 2 (main.tex md5 2b1badbd…, main.pdf md5 69004c04…) both returned **PASS WITH FIXES** and found no
mathematical error:
- `AUDIT_paper_3.md` (md5 ebd81a23…): required R1, optional O1–O5;
- `AUDIT_paper_4.md` (md5 d3ddd25f…): required R1 and R2, optional O1–O6.

As the coordinator's brief asked, all three required changes were made, together with the optional items that are pure wording or
citation: audit 3 O1–O5 and audit 4 O3–O6. Audit 4 O5 is the same URL as audit 3 O5. Audit 4 O1 and O2 were not adopted; they are new
mathematical claims, and the brief excludes them. No theorem, lemma, proof, constant or numbering changed, and neither did the author
line or the Acknowledgments.

Line numbers below are those of the Revision 2.1 main.tex (1010 lines). They are the same as in Revision 2, because the one preamble
addition shares line 4 with `\usepackage[hidelinks]{hyperref}`.

### Required

- **Audit 4 R1 — abstract (l. 44).** The old sentence contradicted Theorem 8.3 and two later sentences of the abstract: W^{1,p}_loc for
  γ ≤ γ_p; W^{1,p}_loc for every p < ∞, and C^1, for C^1 and C^{1,α} nonlinearities.
  - Old: "We show that no smoothing beyond this holds."
  - New: "We show that they need not be locally Lipschitz."

  "They" refers to the bounded solutions of the preceding sentence; the next sentence, the construction for A = diag(2^{−n}),
  elaborates it.
- **Audit 4 R2 — §1.5, background paragraph (l. 174): the reading of [Zu].** Corollary 10.3 uses a different G for each ε. So it
  contradicts a literal C^1 reading of [Zu] only if the smallness threshold depends on γ and A alone. The wording fix was used, not
  the alternative construction of audit 4 O1.
  - Old: "Read for nonlinearities that are only $C^1$, the second statement would contradict Corollary~\ref{cor:C1}, whose solutions
    are arbitrarily small; presumably the smoothness assumptions of \cite{NZ} are understood there."
  - New: "Read for nonlinearities that are only $C^1$, with a smallness threshold that depends only on $\gamma$ and $A$, the second
    statement would contradict Corollary~\ref{cor:C1}, whose solutions are arbitrarily small; presumably the smoothness assumptions
    of \cite{NZ} are understood there."
- **Audit 3 R1 — Remark 12.10 (l. 938).** At α = 1, which Theorem 12.7 allows, the two sides are equal. "After finitely many steps"
  needs only "≥", since (2α−1)/(2α) > 0.
  - Old: "$\eta_{k+1}-\eta_k=\frac12-(1-\alpha)\eta_k>\frac{2\alpha-1}{2\alpha}$"
  - New: "$\eta_{k+1}-\eta_k=\frac12-(1-\alpha)\eta_k\ge\frac{2\alpha-1}{2\alpha}$"

### Optional (wording and citations only)

- **Audit 3 O1 — the idea paragraph of Section 12 (l. 792).** Theorem 8.1 needs bounds on the kernel. The proof of Lemma 12.2 obtains
  them through a dyadic decomposition, and the range is 1 < p < ∞.
  - Old: "Theorem~\ref{thm:BCP} turns them into $L^p$ bounds for every $p<\infty$, and the variation of $P(t)$ ..."
  - New: "Through a dyadic decomposition of the kernel, Theorem~\ref{thm:BCP} turns them into $L^p$ bounds for $1<p<\infty$, and the
    variation of $P(t)$ ..."
- **Audit 3 O2 and audit 4 O3 — the dependency sentence in §1.3 (l. 150).** Audit 3: Corollary 12.8(b) uses the definition of
  γ_p^opt in Section 9. Audit 4: some remarks refer across sections, namely Remark 10.4(b),(c), the remark after Corollary 12.8 and
  Remark 12.9(c).
  - Old: "Sections~\ref{s:sobolev}--\ref{s:spiral} depend only on Sections~\ref{s:prelim} and~\ref{s:A}, except that
    Corollary~\ref{cor:threshold} also uses Theorem~\ref{thm:sobolev}; Section~\ref{s:holder} uses Sections~\ref{s:prelim}
    and~\ref{s:sobolev}, and, for Corollary~\ref{cor:holder}(a), Corollary~\ref{cor:C1}."
  - New: "Sections~\ref{s:sobolev}--\ref{s:spiral} depend only on Sections~\ref{s:prelim} and~\ref{s:A} (apart from remarks), except
    that Corollary~\ref{cor:threshold} also uses Theorem~\ref{thm:sobolev}; Section~\ref{s:holder} uses Sections~\ref{s:prelim}
    and~\ref{s:sobolev}, the definition of $\gamma_p^{\mathrm{opt}}$ in Section~\ref{s:power}, and, for
    Corollary~\ref{cor:holder}(a), Corollary~\ref{cor:C1}."
- **Audit 3 O3 — NZ Remark 1.4 for r = 2 (l. 174).** In NZ the remark is made under (1.2).
  - Old: "gives $C^1$ solutions for $\cG\in C^2$."
  - New: "gives $C^1$ solutions for $\cG\in C^2$ satisfying the size conditions of \eqref{eq:NZhyp}."
- **Audit 3 O4 — Section 13, "The bilinear model" (l. 943).** The paper uses NZ Remark 1.2 (γ < 1) elsewhere, so the threshold 1/4
  should not read as essential.
  - Old: "... but not directly to solutions whose values reach the region where $\|D\cG\|>\frac14$."
  - New: "... but not directly to solutions whose values reach the region where $\|D\cG\|>\frac14$ (or $\|D\cG\|\ge1$, if
    \cite[Remark~1.2]{NZ} is used)."
- **Audit 3 O5 and audit 4 O5 — URL of the event page in [Zu] (l. 1006).**
  - Old: "..., Princeton University, 9~February 2023."
  - New: "..., Princeton University, 9~February 2023,
    \url{https://www.math.princeton.edu/events/instantaneous-smoothing-and-exponential-decay-solutions-degenerate-evolution-equation}."

  The URL is the event page of the Princeton Mathematics department, under its canonical events path. On 2026-12-21 at 03:24 PST it
  returned HTTP 200 without a redirect, and it showed the title, the date (9 February 2023), the seminar series and the name of
  Nazarov. Audit 3 had checked the same page. To typeset the URL without underfull boxes, line 4 now reads
  `\PassOptionsToPackage{hyphens}{url}\usepackage[hidelinks]{hyperref}` (hyperref loads url.sty), so a URL may break after a hyphen.
  No other `\url` or `\nolinkurl` argument in the paper contains a hyphen, so no other line break changes. The link target is the full
  URL (checked with `pdfinfo -url`).
- **Audit 4 O4 — Corollary 12.8(a) (l. 912).** For uniformity with Theorem 12.7.
  - Old: "H\"older continuous of some order $\alpha>0$ on bounded sets"
  - New: "H\"older continuous of some order $\alpha\in(0,1]$ on bounded sets"
- **Audit 4 O6 — Theorem 8.3 (l. 604).** This makes visible what Steps 0 and 3 use; both facts follow from Lemma 8.2 (l. 585).
  - Old: "Let $2<p<\infty$ and $\gamma_p:=\frac1{2C_p}$, with $C_p$ as in Lemma~\ref{lem:multiplier}."
  - New: "Let $2<p<\infty$ and $\gamma_p:=\frac1{2C_p}$, with $C_p$ as in Lemma~\ref{lem:multiplier} (so $\gamma_p\le\frac12$, since
    $C_p\ge1$)."

### Not adopted

- **Audit 4 O1.** A single C^1 nonlinearity with non-Lipschitz solutions of arbitrarily small supremum norm, built from orthogonal
  copies of the construction of Corollary 10.3. It would be a new mathematical claim that needs its own check, and the brief excludes
  it. The conditional wording of R2 does not need it.
- **Audit 4 O2.** W^{2,p}_loc for every p < ∞ in Remark 12.9(a), when DG is locally Lipschitz. This is also a new claim, excluded by
  the brief. Remark 12.9(a) still claims only "the C^1_loc part" of the case r = 2 of NZ Remark 1.4, which audit 4 calls accurate.
- **Audit 4, note for the coordinator.** The N180 sheet still describes Revision 1. It is `problems/N180-…/problem.tex`, outside this
  folder, and is left to the coordinator.

### Compilation and files (Revision 2.1)

- main.tex: 1010 lines, md5 605a47b34767824cbd6ddf84d7e7a433.
- main.pdf: **25 pages**, md5 1164abab790d67ff63b9459b9191eeca, 567036 bytes.
- Built with `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs. The log has no warnings, overfull or
  underfull boxes, undefined references or rerun requests, and the auxiliary files are removed.
- **Word diff against Revision 2.** There are twelve changes in the body, all listed above: lines 44, 150 (two), 174 (two), 604,
  792 (two), 912, 938, 943 and 1006. The preamble line 4 also changed. The `pdftotext` output of a fresh Revision 2 build differs from
  that of the new PDF only in these items, apart from reflow.
- PDF metadata: Author "Curated by Paata Ivanisvili", empty Creator and Producer. All fonts are embedded. The only new font is CMTT8,
  the typewriter font of the URL in the bibliography.
- Unchanged:
  - the author line (l. 38);
  - the Acknowledgments (l. 949–950), exactly "The proofs in this paper were generated using Grok Bot using Grok Build.";
  - all numbering;
  - code/, AUDIT_paper_1.md to AUDIT_paper_4.md, code_audit3/ and code_audit4/.

## Revision 2.2 (12:52 PT, 21 December 2026): credits only

Requested by `targets/dini-threshold/audit_hostile_A.md` (F4) and supported by `targets/dini-threshold/blind_reconstruction_A.md` (§9).
- Related work: after the description of the proof of Theorem 12.7, three sentences say that the theorem is not new in substance and name the
  sources (Tanabe 1960; Campanato 1975; Acquistapace–Terreni 1985; Arendt–Batty–Bu 2004, Theorem 5.3).
- Novelty paragraph: Theorem 12.7 is no longer listed among the results on which the novelty rests.
- Bibliography: AT, ABB, Ca, Ta added.
No statement, proof or number changed.

## Revision 2.3 (21:27 PT, 21 December 2026): status of the question of the source

The question of [NZ, Section 5] has been answered since for solutions that are small in L^∞ (`targets/bounded-not-h1/AUDIT.md`; sheet N180). Requested by `targets/bounded-not-h1/audit_hostile_A.md` (F6). Three
sentences said that it "remains open"; exactly three lines of main.tex differ from Revision 2.2:
- l. 44 (abstract, last sentence): "is not treated here; it has been answered since, for solutions that are small in L^∞ (see the note in the last section)".
- l. 78 (introduction, last sentence of the paragraph after the Question): "was open when this paper was written; it has been answered since, for solutions that are small in L^∞ (see the note in Section 13)".
- l. 943 (Section 13, "The bilinear model"): "was open when this paper was written", followed by a dated note with the result (no proof; "will be given elsewhere").
No statement, proof, number or reference of the paper changed. main.tex 1022 lines, md5 fdf7830ba68a5b15a0de5c152cba0ced; main.pdf 25 pages, md5 8c54bcec0fcc895709c6bc59522e6a34; three runs, clean log, auxiliary files removed.

## Revision 2.4 (19:35 PT, 22 December 2026): one reference

1. `main.tex`, line 943
   - Old:
```
… $\sup_t\|x(t)\|<1/(2\|B\|)$ is in $H^1((0,\infty);\HH)$. The proof will be given elsewhere (problem N180 of this collection). Solutions of the bilinear …
```
   - New:
```
… $\sup_t\|x(t)\|<1/(2\|B\|)$ is in $H^1((0,\infty);\HH)$. The proof is in the companion paper \cite[Theorem~1 and Corollary~1.1(b)]{Iv3}. Solutions of the bilinear …
```
2. `main.tex`, line 981 (inserted)
```
\bibitem{Iv3}
Curated by Paata Ivanisvili, \emph{Bounded solutions of a degenerate evolution equation outside the $H^1$ stable manifold}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `37c978a2081da99a2725cd62a23cbff2`, `main.pdf` md5 `31173d208f8f9c9fad2778a70b1a3556`, 25 pages.
