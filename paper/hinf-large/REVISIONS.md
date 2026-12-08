# Revisions — paper/hinf-large

## Revision 1
- **Audited version:** `main.tex` md5 27a3b64ef478e2bf1ef8c52288ccc326, 680 lines; `main.pdf` md5
  4edc9258bd2255a510e5d24b8c6a179f, 15 pp.
- **Revision 1:** `main.tex` md5 35372423875ff14f355fbd6e0308062b, 679 lines; `main.pdf` md5
  8abef5bca30b4ecd47936b904e8122f9, 15 pp.
- **Build:** four pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes. Auxiliary files
  removed. The author line, PDF metadata and acknowledgment line are unchanged.

Every required fix of both audits is applied, with the auditors' exact replacement texts. Where both audits address the same
passage, the two texts are merged; these rows are marked "merged".

### Required fixes

| Audit, item | Location (revision 1) | New text, in brief |
|---|---|---|
| 1-M1 | Prop. 1.7(b), statement | "…, $1\le j\le n$, with $n\ge2$, satisfies $(B_\R)$ …" |
| 1-M1 | Proof of Prop. 1.7(b), §8 | "(for $n=1$ it is obvious)" deleted. |
| 1-M2 | Proof of Thm 4.1, display (4.2) and the next sentence | (4.2) is restricted to $(1\le j\le n,\ a_jb_j>0)$. The next sentence is "For $j$ with $a_jb_j=0$ we use only the trivial inequality $\lvert\Re\langle F_\lambda,\psi_j\rangle\rvert\ge0=a_jb_j^4/K_0$." |
| 1-M3 + 2-M1 (merged) | Remark 6.2 | "… would force $\overline{\hat\psi(n)}=\langle z^n,\psi\rangle=0$ for all $n\ge0$, that is, $\psi=0$." This is audit 2's text, which contains audit 1's conjugation bar. |
| 1-M4 | Corollary 1.5 | "Let $J$ be a countable set and let $\{\psi_j\}_{j\in J}$ be a system in $H^2$ that satisfies $(B_\R)$." |
| 1-S1 + 2-S1 (merged) | Remark 4.11 | Audit 1's text: "An independent argument, not reproduced here, gives a smaller constant. In it … That argument gives … $K\approx77.47$ … the bound $\frac\pi2K\beta^{-4}\approx121.7\beta^{-4}$ in Theorem 1.2 and every $C>\frac\pi2K\beta^{-4}$ in Theorem 1.3." It ends with a sentence merging both audits' disclaimers: "Since the argument is not reproduced and we have not verified it in full, these constants are not claimed in this paper, and nothing in the paper depends on them." |
| 2-S2 | Appendix A, paragraph "The variant of Remark 4.11" | "An implementation of the variant, which is not proved in this paper, gave …" |
| 2-S3 | Abstract | "… but to their corrections by anti-analytic functions obtained from a regularized partial minimization, so that the gradient stays bounded and becomes analytic in the limit as the regularization is removed, …" This replaces "best anti-analytic corrections", so no λ = 0 minimizer is presupposed. |
| 2-S4 | Appendix A, paragraph "Pipeline at λ = 0" | Retitled "Pipeline at λ = 0 (discrete model only)". New text: "In the discrete model the infimum over the discrete anti-analytic part is attained, so the discrete gradient at the maximizing signs has no negative discrete frequencies; this says nothing about the case λ = 0 of the paper (Remark 4.10)." |
| 1-S2 (first change) | §1.5, item (2) | "… we know no explicit form of the metric projection: it is characterized by a variational inequality, and formally by a Lagrange multiplier supported on the set where $\lvert P_Bf\rvert=s$." |
| 1-S2 (second change) | §1.5, item (2) | "… the estimates we tried, which are not included here, lose a factor that grows as $\min_ja_j\to0$." |
| 1-S3 | §1.5, item (3) | "But a numerical check, not reproduced here, shows that its derivative is in general not self-adjoint, so it is not the gradient of a functional on $H^2$; in particular, it is not the metric projection onto $sB_{H^\infty}$, which is the gradient of the convex functional $\frac12\lVert f\rVert_2^2-\frac12\operatorname{dist}(f,sB_{H^\infty})^2$. So Bang's inequality …" The rest of the sentence is unchanged. This also covers audit 2's optional O2. |
| 2-P1 | §1.3, after Thm 1.4 | Inserted after "Theorem 1.2 follows from Theorem 1.4 …": "The proofs give Theorems 1.2–1.4 in a stronger real-part form, with $\lvert\Re\langle F,\psi_j\rangle\rvert$ in place of $\lvert\langle F,\psi_j\rangle\rvert$ (Theorems 4.1 and 5.1); this form is used in Remark 9.5." The following sentence now reads "Together with the necessity of $(N_\beta)$, Theorems 1.2 and 1.3 give a characterization", to keep the flow. |
| 2-C1 | [dLKK] | "; Zbl 0372.42004" appended. |
| 2-C2 (= 1-C1, optional there) | [Ki2] | ", doi:10.5802/aif.1138" appended. |
| 2-C3 | [Na] | "407--419; Zbl 0908.42002. Quoted from …" |
| 2-C4 | [Ba2] | ", doi:10.1016/S1874-5849(01)80006-1" appended. |
| 2, STATUS.md | `STATUS.md` table | Row "Thm. 1.4": "\|⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*⁴/K₀ (real-part form proved; see the sentence after Thm 1.4)". Row "Remark 4.11": "worded as unproved (fix S1)". md5 values recomputed. |

### Optional suggestions taken
These change only presentation or bibliographic data. No statement, proof or constant changes.

| Audit, item | Location | New text, in brief |
|---|---|---|
| 1-C2, 2-O8 | [Bg]; [Bo] | [Bg]: "no.~6" added. [Bo]: "; Zbl 0574.46039" appended, as in zbMATH. |
| 1-P1 | §1.1, after the Part 5 quotation | "Here $U(\T)$ is the space of functions on $\T$ whose Fourier series converges uniformly, with the norm defined as the supremum of the $L^\infty$-norms of the partial sums (lines 714--718)." |
| 1-P2 | §6, first paragraph | "… compared with $a_j$ times the trivial upper bound $\lvert\langle F,\psi_j\rangle\rvert\le\lVert F\rVert_\infty\lVert\psi_j\rVert_*\le\frac\pi2\lVert\psi_j\rVert_*$, it loses the factor …" |
| 1-P3 | Remark 7.2 | "… that is, for $2\le p\le\pi/\arcsin(1/3)=9.244\ldots$." |
| 1-P4 | §5, proof of Thm 5.1, Steps 0–2 | The auxiliary weights $b_j$ are renamed $\tilde a_j$, to avoid the clash with $b=\lVert\psi\rVert_*$ of Lemma 4.8. The scale index $k$ is not renamed. |
| 1-P5 | Remark 9.5 | "… in the form with $\lvert\Re\langle F,\psi_j\rangle\rvert$ obtained in its proof (Section 4), gives …" |
| 1-P6 | §1.4 | "… so we take the cutoff height $R\asymp\beta^{-2}$ (by Remark 9.2, with only this information the test-function bound cannot be improved by more than a logarithm); …" |
| 2-O4 | Proof of Prop. 1.7(a) | The sentence pointing to `code/constants.py` is deleted. |
| 2-O7 | §1.6 | "… Nazarov's theorem applied to the real system $(\sqrt2\,\Re\psi_j,\sqrt2\,\Im\psi_j)$ on $\T\times\{1,2\}$ …" |

### Optional suggestions declined
These add or change content, so they are declined as instructed.

| Audit, item | Reason |
|---|---|
| 2-O1 | It would add a new interpretive statement to (A3); the point is already made in Remark 6.2. |
| 2-O3 | It would replace the proof in Remark 2.3. |
| 2-O5 | It would add a formula to Remark 6.2. |
| 2-O6 | It would add a new mathematical claim (equality in the weighted infimum). |

## Revision 2 (cosmetic, after both re-reviews of revision 1 passed)

| Point | Location | Change |
|---|---|---|
| Audit 1 re-review note | Proof of Proposition 1.7 | blank line restored between parts (a) and (b) (paragraph break; no text change) |
| Audit 2 re-review optional polish | Remark 4.11 | "gives" → "would give" (twice), for the unverified constants 77.47 and 121.7β^{−4} |

`main.tex` md5 df07c301bc917646a219f4cb878d718e; `main.pdf` md5 7eb603f0c08e91eb52ebacb10092415d (15 pp.; clean build).
