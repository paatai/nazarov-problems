Curated by Paata Ivanisvili

# REVISIONS — paper/ad-regular-zbar-kernel

## Revision 1 (responds to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`)

- Base: `main.tex` md5 b8aa2cebde7c68624e15e389c96f51b5 (commit 36780a8d), 17 pages.
- Revision 1: `main.tex` md5 c105cadb1560e628f7ba9ce39844a158, `main.pdf` md5 686572e4b0d443e2391a018f3e0cfcaf, **18 pages**.
- Statement numbering is unchanged (the label numbers in the `.aux` files are identical).
- Build: 3 pdflatex passes, with no warnings, no undefined references or citations, and no overfull or underfull boxes.
- No number cited from the computations changed, so the scripts were not rerun. Both auditors reran all four scripts on the
  draft, and the outputs were byte-identical.

Labels: A1-Fk / A1-Sk = auditor 1's required fix / suggestion; A2-Fk / A2-Sk = auditor 2's. Locations use the revision-1 numbering.

### Required fixes

**R1. Lemma 2.12: false inclusion, constant doubled (A2-F1a, F1b).** Location: Lemma 2.12, statement and proof.
- Statement: `… \le 2T^*_k1(p)+c_0/\delta_1` → `… \le 2T^*_k1(p)+2c_0/\delta_1`.
- Proof: "So 𝒜 … is contained in E_v∖E_{v′}, and (E_v∖E_{v′})∖𝒜 ⊂ E_v ∩ {|p−y| ≥ b}, …" is replaced by the auditor's text:
  𝒜 ⊂ E_v; E_v∖E_{v′} ⊂ {|p−y| ≥ a}; two error pieces, each at most c₀/δ₁.
- Deviation: none (verbatim). I re-derived the bound.

**R2. Propagation of R1 (A2-F1c, F1d).**
- Lemma 3.1, "Conclusion": `(M-c_0/\delta_1)/2` → `(M-2c_0/\delta_1)/2`.
- Remark 6.4: `(M-c_0/\delta_1)/2` → `(M-2c_0/\delta_1)/2`.
- Lemma 7.2 keeps 3/δ₁. Following A2-S8, it now says "By Lemma 2.12 (with c₀ = 1, since |K(ζ)| = 1/|ζ|)". That gives
  2/δ₁ ≤ 3/δ₁, and Lemma 2.12 only assumes |k(ζ)| ≤ c₀/|ζ|.
- These are the only uses of Lemma 2.12.
- Deviation: none.

**R3. Lemma 4.1(d): "finitely many Y_m" only for m < 0 (A1-F1).**
- Statement: "Only finitely many Y_m meet a bounded set; 𝒞_J and 𝒞_J^ext are closed, …" → "Only finitely many Y_m with m < 0 meet
  a bounded set; 𝒞_J^ext and 𝒞_J = E ∪ 𝒞_J^ext are closed, …".
- Proof of (d): the auditor's text, verbatim.
- Deviation: none.

**R4. Numerical statements labelled as numerical (A1-F2a–c, A2-F2a–b; merged).**
- §1.3, after Theorem B. Old: "The witness of Theorem A need not be a single letter: in the example of Section 10 all first-level
  integrals vanish."
  New, A1-F2a verbatim: "Numerically, the witness of Theorem A need not be a single letter: in the example H_7(r_0^*) of
  Section 10 all first-level integrals vanish within the error bounds of Table 1, which exclude rounding."
  - Deviation from A2-F2a: A1's wording is used instead of A2's parenthetical "(a numerical statement; the bounds do not include
    rounding)". The content is the same, and a single text satisfies both.
- §8, remark after the proof of Proposition C. Old: "The opening π/3 cannot be replaced by 2π/3: … The condition is not
  necessary either: … do not vanish."
  New, merged:
  > The computations of Section 10, which are numerical (their error bounds do not include rounding), indicate that the opening
  > π/3 cannot be replaced by 2π/3: the convex hull of the set H_7(r_0^*) is a regular hexagon, whose vertices are fixed points of
  > homotheties of the system, and all first-level integrals of K vanish there within the error bounds of Table 1. They also
  > indicate that the condition is not necessary: on the four-corner set (angles π/2) the computed first-level integrals of K are
  > non-zero by a wide margin relative to the error bounds of Table 1. Nothing else in the paper uses these two statements.
  - Deviation: A2-F2b's text, with "do not vanish (Table 1)" replaced by A1-F2b's "are non-zero by a wide margin relative to the
    error bounds of Table 1". A1's closing clause is shortened to "Nothing else in the paper uses these two statements", because
    the rounding caveat is already in the first sentence.
- §10, the paragraph on H_7(r_0): A1-F2c verbatim ("… vanish within the error bounds of Table 1, … : numerically, the witness …").
  Deviation: none.

**R5. Chousionis–Urbański (A1-F4, A2-F3a; merged).** Location: §1.2.
- Old: "… showed that for a fixed rotation-free separated set, the kernels for which the criterion applies are open and dense, and
  that symbolic principal values diverge almost everywhere. Neither result decides a given kernel on a class of sets."
- New: A2-F3a verbatim:
  - the extension to the OSC [CU15, Thm 4.1];
  - open and dense [Cor. 5.2];
  - symbolic principal values diverge a.e. and the maximal operator is unbounded on L^∞ [Thms 3.3, 3.5];
  - principal values fail a.e. if the pieces are at distance at least their diameters [Thm 3.6].
- The last sentence reads "None of these results decides the L²-boundedness of a given kernel on a whole class of sets".
- Deviation: the word "whole" is taken from A1-F4's last sentence. A2's text already contains all of A1's content (real-analytic
  real kernels, symbolic p.v., L^∞ maximal operator, a.e. failure under stronger separation).

**R6. Jaye–Merchán (A1-F3, A2-F3b; merged).** Location: §1.2 and the bibliography.
- Old: "Jaye and Merchán [JM21] studied the kernels z^n/|z|^{n+1} (n = 3 gives K̄) and proved rectifiability under hypotheses that
  self-similar sets do not satisfy."
- New, merged:
  > Jaye and Merchán [JM21, Theorem 1.1] proved, for odd n, that a finite measure μ with limsup_{r→0} μ(B(z,r))/r ∈ (0,∞)
  > μ-almost everywhere is rectifiable if the principal values of the operator with kernel z^n/|z|^{n+1} (n = 3 gives K̄) exist
  > μ-almost everywhere; under positive lower density this is due to Huovinen [Huo97]. Applied to the purely unrectifiable
  > AD-regular sets of this paper, this gives the failure of principal values of T_K1 on a set of positive measure, but not the
  > unboundedness of T_K. Their criterion for L²-bounded operators [JM21, Theorem 1.5] also assumes vanishing transportation
  > coefficients.
  - Deviation: A1-F3's two sentences, with A2's theorem number, plus A2-F3b's last sentence. A2's "positive and finite upper
    density" is the same hypothesis as A1's limsup condition.
- Bibliography: "preprint (2021), arXiv:2103.01155." → "Adv. Math. **400** (2022), Paper No. 108297; arXiv:2103.01155."
  This text is identical in both audits.

**R7. Novelty of the principal-value clause of Theorem A (A1-F5, A2-F3c; merged).** Location: §1.5.
- Old: "Theorem A in this generality (for particular rotation-free gaskets it follows from [CM14, Remark 2.5], since T_K and T_K̄
  are bounded together);"
- New:
  - In the list of new results: "Theorem A in this generality (for particular rotation-free gaskets its first statement follows
    from [CM14, Remark 2.5], since T_K and T_K̄ are bounded together), except for its statement on principal values;".
  - After the list:
    > The statement of Theorem A on principal values follows from known results, for every G: their failure on a set of positive
    > measure follows on all sets considered here from Huovinen's theorem quoted in Section 1 [Huo97] (see also
    > [JM21, Theorem 1.1]) together with [Mat82], and a zero–one law upgrades it to failure almost everywhere (Section 11); on
    > rotation-free sets with a stronger separation condition the failure almost everywhere is also in [CU15, Theorem 3.6]. What
    > is new in Theorem A, as far as we can tell, is the L²-unboundedness and, for finite G, the divergence of sup_ε|T_{K,ε}1|
    > almost everywhere.
- Deviation: one text containing every element of both. From A1: "its first statement", positive-measure failure from
  [Huo97, JM21] on all sets, a.e. failure from [CU15] under stronger separation. From A2: "except for its statement on principal
  values", for every G, Huovinen + [Mat82] + zero–one law (Section 11). It ends with the coordinator's point that the
  L²-unboundedness is what is new. Following A2's background ("what is new in Theorem A is the L² unboundedness and T*_K1 = ∞
  a.e."), it also names the a.e. divergence of the maximal truncations for finite G.

**R8. §11 item 3 is not open (A2-F3d).**
- Old: "Principal values for infinite groups. For infinite G, Theorem A gives unboundedness but not the failure of principal values
  almost everywhere."
- New: A2-F3d ("The maximal operator for infinite groups. … not T*_K1 = ∞ almost everywhere. The principal values of T_K1 fail to
  exist almost everywhere for every G. …", with the zero–one law), with two deviations:
  - `F^K_j(x)` → `\Psi^K_j(x)`. In the paper, F^k_J is introduced in §4 only for rotation and homothety words, and a letter j may
    have a reflection as linear part. Ψ^K_j is defined in Lemma 2.8 for every word, and F^k_J = Ψ^k_J where both are defined.
  - "(Lemma 2.13)" is added after [Mat82].
- I checked the identity T_{K,ε}1(x) = Ψ^K_j(x) + ε_{L_j}(T_{K,ε/r_j}1(S_j⁻¹x)) for x ∈ E_j, ε < δ₁. It is the change of
  variables of (KF), with dist(E_j, E∖E_j) ≥ δ₁.

**R9. Verification paragraph (A2-F4; coordinator).** Location: §1.5, second paragraph.
- Old: "… an independent blind reconstruction, which proved the statements from their formulations and, at a second stage, from the
  statements of the key lemmas, without access to the proofs."
- New:
  > … an independent blind reconstruction without access to the proofs. From the formulations alone, the blind reconstruction
  > proved Proposition C, Proposition D for subsets that are SSC self-similar sets, and special cases of Theorems A and B, among
  > them Theorem A for the four-corner set and for a hexagonal set (computer-assisted); at a second stage, given the statements of
  > the key lemmas, it proved the full chain of lemmas leading to Theorems A and B.
- Deviations from A2-F4, all from the record (`targets/ad-regular-zbar-kernel/blind_reconstruction_B.md`, status table and §7):
  - (i) Level 1 proved S5 (Proposition D) only for subsets that are SSC self-similar sets, by uniform disconnectedness (its
    Lemma U). The paper's Proposition D allows any similarities, so "Proposition D" alone would overclaim.
  - (ii) "special cases of Theorem A" becomes "special cases of Theorems A and B". Besides the two computer-assisted examples
    named by the coordinator, level 1 proved one computer-assisted irrational-rotation example and rotation-free k_t for
    t ∉ (−1, 0).
  - (iii) "proved all the results" becomes "proved the full chain of lemmas leading to Theorems A and B", which is the
    coordinator's description. Level 2 did not redo C and D.
  - Consequently "Proposition D was proved in both checks by different arguments" now reads "Proposition D was proved by the
    audit, and for SSC self-similar subsets by the blind reconstruction with a different argument".
- Also in this paragraph:
  - A2-S3 applied: "Lemma 3.1 (the audit in its scalar form)". The homothety-witness item moved from "not covered" to "covered by
    the second stage of the blind reconstruction" (B2 §8, steps 3–4).
  - One sentence added, in house style: two independent audits of the first version found no error in Theorems A, B or
    Propositions C, D, and their corrections, among them the factor 2 in Lemma 2.12, are incorporated.

### Optional suggestions

Applied (cheap, and checked where mathematical):
- A1-S1 / A2-S5. §1.2, CM Remark 2.5: "they verify it for K̄ … on many Sierpiński-type gaskets" → "they note that it gives the
  unboundedness of the operator with kernel K̄(z) = z³/|z|⁴ on many simple one-dimensional self-similar sets, such as the
  Sierpiński gasket" (A1's text).
- A1-S2. Remark 3.2: "three changes" → "four changes", adding "Fourth, the conclusion holds on a set of full measure, which we
  obtain by transporting along all words v and using Lemma 2.7; in [CM14] a counting argument gives a set of measure greater than
  1/2." The bibliography entries CM14 and CU15 now say "theorem numbers cited from this version" (arXiv). Both audits read the arXiv
  versions.
- A1-S3. Proof of Proposition D: "[CM14, Theorem 2.3] (or Lemma 3.1)" → "[CM14, Theorem 2.3] together with Lemma 2.11 (or
  Lemma 3.1 alone)".
- A1-S4 / A2-S6. Proof of Proposition D: points of Q renamed y → q. k_H(z) = xy²/|z|⁴ keeps z = x + iy.
- A1-S5 / A2-S1. Abstract: "when some rotation angle is an irrational multiple of π" → "when the group generated by the linear parts
  is infinite".
- A1-S7. §1.2: "For measures of linear growth, …" → "For H¹|_E with 0 < H¹(E) < ∞ (and, in [CMT20], for every measure of linear
  growth), …". I used this conservative form rather than "hence for measures of linear growth", because I did not check the density
  reduction.
- A1-S8. Table 1: value "0" → "≈ 0 (within the bound)" for H_7(r_0^*), words 0,…,6.
- A1-S9 / A2-S7. Lemma 4.2(c): 16ρ_Q → 6ρ_Q. Checked: |a⁻² − b⁻²| = |1/a − 1/b|·|1/a + 1/b| ≤ (2ρ_Q/R²)(3/R) for |a| = R,
  |b| ≥ R/2, |a − b| ≤ ρ_Q.
- A2-S2. §1.4: G̃_J(z) = ∫_{𝒞_J^ext}[…] dν_J, "where 𝒞_J^ext is the part of the cone outside E, is bianalytic off 𝒞_J^ext".
- A2-S4. §11 item 2: added "For rotation-free systems, the fixed-point criterion itself extends to the open set condition
  [CU15, Theorem 4.1], for fixed points lying in the open set". This is the auditor's reading of CU15; I did not check it against
  the source.
- A2-S8. Lemma 7.2 parenthetical (see R2).
- A2-S9. `STATUS.md` updated.

Not applied:
- A1-S6. David 2001: naming the four-corner set and the non-homogeneity. Neither auditor nor I could obtain the note, so the
  sentence is unchanged.

## Revision 2 (2026-12-08 23:32 PT, coordinator)
Auditor 1's confirmation of revision 1 failed on one item (C1, `AUDIT_paper_1.md`, "Confirmation round (revision 1)"); applied verbatim:
- §1.2, l. 93: "rectifiability for measures of linear growth" → "rectifiability for $\cH|_E$ with $0<\cH(E)<\infty$" (David–Léger).
- §1.2, l. 95: removed "(and, in \cite{CMT20}, for every measure of linear growth)".
- Optional (auditor 1): "with some $t_0>0$ \cite{CMT20}, via the $L^2$-boundedness of $T_C$, which they obtain for every measure of linear growth;".
Reason: area measure on a square has linear growth and bounded T_{k_t}, but is not rectifiable. No other change. Clean build, 18 pp.

## Version 2.1 (04:17 PT, 22 December 2026): Huovinen's set is excluded; the paper stays FINAL

Reason: sheet N053, `targets/ad-regular-zbar-kernel-2/AUDIT.md` (22 December 2026): the operator is unbounded on Huovinen's set, and a measure that answers the question positively must have a very special blow-up limit.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 2.1, 22 December 2026}`
2. Abstract, last sentence.
   - Old: `The question of Jaye and Nazarov remains open for AD-regular sets without such a self-similar structure, for instance for Huovinen-type sets with unbounded subdivision numbers.`
   - New: `The question of Jaye and Nazarov remains open for AD-regular sets without such a self-similar structure. (Since this paper was written it has been shown that Huovinen's set, whose subdivision numbers are unbounded, is no example either; see Section~\ref{sec:open}.)`
3. Section 1.6, sentence after Proposition H.
   - Old: `Huovinen's set is a Moran-type set whose number of pieces per step is unbounded, so it is not covered by Theorems~\ref{thm:E} and \ref{thm:F} either.`
   - New: `Huovinen's set is a Moran-type set whose number of pieces per step is unbounded, so it is not covered by Theorems~\ref{thm:E} and \ref{thm:F} either. For the kernel $K$ it has been settled since; see Section~\ref{sec:open}.`
4. Section 15 (what remains open), item (1), beginning of the sentence on Huovinen's set.
   - Old: `Huovinen's set, whose subdivision numbers are unbounded, is the natural test case: Proposition~\ref{prop:H} excludes`
   - New: `Huovinen's set, whose subdivision numbers are unbounded, was the natural test case when this paper was written: Proposition~\ref{prop:H} excludes`
5. Section 15, item (1), end: dated note.
   - Old: `for instance with gaps $\delta_1(a)$ that tend to $0$ along the environment, are an intermediate case.`
   - New: `for instance with gaps $\delta_1(a)$ that tend to $0$ along the environment, are an intermediate case.

\emph{Note added in version~2.1 (December 2026).} The test case is settled \cite{N053}: $T_K$ is unbounded on $L^2(\cH|_{E_H})$, so Huovinen's set gives no positive answer to Problem~\ref{prob:JN}. More generally, let $\mu$ be AD-regular and not uniformly rectifiable, and let $T_K$ be bounded on $L^2(\mu)$. A blow-up limit of $\mu$ is a weak limit of measures $s_i^{-1}\mu(x_i+s_i\,\cdot\,)$ with $x_i\in\supp\mu$ and $s_i/\diam(\supp\mu)\to0$. Then one of the blow-up limits of $\mu$ is reflectionless for $K$, a certain quadratic density is constant on it, and its support is neither contained in a line nor piecewise $C^1$. Whether there is such a measure is not known; if there is none, the answer to Problem~\ref{prob:JN} is no.`
6. Bibliography, new entry at the end, so that the numbers of the other references do not change.
   - Old: `\end{thebibliography}`
   - New: `\bibitem{N053} Curated by Paata Ivanisvili, \emph{An AD-regular purely unrectifiable measure with bounded $\bar z/z^2$ singular integral?}, problem sheet N053 (with a proof for Huovinen's set) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\end{thebibliography}`
7. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 8209e6ee4b4be8ad3fafc53e6b83883e, `main.pdf` b7e88ad8843a9ef739d8ad8d6803511b. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings and no undefined references; one overfull box of 3.09pt in Section 9.3 and one underfull vertical box, both as in version 2; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2.2 (29 December 2026)

Dated notes in Section 1 and in the list of open questions, one reference: the question for the kernel is answered (no) in `paper/ad-regular-zbar-rigidity`.

**Correction of 2026-12-30, 00:12 PT** (version number unchanged). From `main.tex` md5 a244a1cdea9d5fec1ae561498129b1a2 to 4024fff64c797515d781f7be4aa9958f:
1. Section 1. Old: `and, as recalled in \cite[\S1]{JN18}, the condition $\|T_\mu(1)\|_{L^\infty(\C\setminus\supp\mu)}<\infty$ is equivalent to the boundedness of $T_\mu$ on $L^2(\mu)$.` New: `and the condition $\|T_\mu(1)\|_{L^\infty(\C\setminus\supp\mu)}<\infty$ implies the boundedness of $T_\mu$ on $L^2(\mu)$. (In \cite[\S1]{JN18} the two conditions are called equivalent. For a fixed measure the converse is false: for length on a segment, $T_\mu$ is bounded on $L^2(\mu)$, but $T_\mu(1)$ is unbounded near the end points.)`
2. Layout only: `\allowbreak` in Section 9.3 (after $\zeta^{(k)},$); `\enlargethispage{4pt}` after `\maketitle`; `\looseness=-1` at the beginning of the abstract.

**Abstract, 2026-12-30, 00:15 PT** (version number unchanged). From `main.tex` md5 4024fff64c797515d781f7be4aa9958f to be03be4f18999d5e3b3457bab1be23bd. Old: `The question of Jaye and Nazarov remains open for AD-regular sets without such a self-similar structure. (Since this paper was written it has been shown that Huovinen's set, whose subdivision numbers are unbounded, is no example either; see Section~\ref{sec:open}.)` New: `For AD-regular sets without such a self-similar structure this paper does not decide the question of Jaye and Nazarov. (Since it was written the question has been answered: there is no such measure, see Section~\ref{sec:intro}.)`
