# Revisions after the paper audits — paper/nonsmooth-decay

Both paper audits of the 19-page version (main.tex md5 5c1e51d9…, 832 lines) returned **PASS WITH MINOR REVISIONS** and found no
mathematical error: `AUDIT_paper_1.md` (required R1(a)–(d), R2, R3; optional O1–O9) and `AUDIT_paper_2.md` (required R1; optional
O1–O6). Every required change was made. All optional suggestions were adopted except audit 2 O6; parts of audit 1 O1 and audit 2 O2
were adopted in a reduced form. Each is listed below, with the reasons. Section, lemma and line references are to the revised paper
unless stated otherwise.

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
