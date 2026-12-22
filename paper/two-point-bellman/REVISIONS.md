# Revisions after paper audits 1 and 2 — two-point-bellman

Paper: "The two-point Bellman condition is not necessary for gradient estimates on the Hamming cube" (`main.tex`,
`main.pdf`). Input: `AUDIT_paper_1.md` (audit 1, "A1") and `AUDIT_paper_2.md` (audit 2, "A2"), both PASS WITH MINOR
REVISIONS with no mathematical error, on the version `main.tex` md5 1c77b038…, `main.pdf` md5 5ba7e7f1… (11 pp.).
Revised 2026-12-07. The audit reports and `code_audit1/`, `code_audit2/` were not modified.

**Line numbers.** Every edit replaced text inside an existing line of `main.tex` (one paragraph per line). The file has
547 lines before and after, so each old line number equals the new one ("l. N" below means old l. N = new l. N).
Changed lines: 91, 170, 303, 305, 311, 313, 321, 374, 376, 381, 383, 407, 409, 472, 476, 486, 488, 494, 498, 501, 506.
The author line (l. 35) and the acknowledgment line (l. 510–511) are unchanged, character for character.

## Required changes (all applied)

**A1-R1: §7.1(2), bounded ranges (l. 488).** The referee's replacement text was used. Its parenthetical became a separate
sentence after the tree argument: "Part (a) of Theorem D itself does not persist if J is bounded, since then the constant
sup_{x∈J}|x| is a real-valued two-point supersolution above |x| − Λy." The sentence now begins "If f is required to take
values in J, M is defined on J × [0,∞) and (29) is required whenever x ± a ∈ J, then the negative answer of Theorem D for
|x| − (π/2)y and F(x) = |x| persists whenever 0 is an interior point of J: …".
Check: the constant satisfies (29) with equality and is ≥ |x| ≥ |x| − Λy on J × [0,∞). Every state of T_t(4,2) started at
(0,0) has |x| ≤ 85t (stated for t = 1 right after the proof of Theorem D(a), l. 442), so each move of the tree has
x ± a ∈ J. Lemma 2.2 then applies on J × [0,∞) and gives M(0,0) ≥ t(13/4 − π) > 0 = F(0). Theorem D(b) gives the cube
bound for every f, in particular for J-valued f. "If J is bounded" is only a sufficient condition: part (a) fails for every interval J ≠ ℝ,
since on a half-line some affine function of x lies above |x| and satisfies (29) with equality. This remark was not
added to the paper.

**A1-R2 and A2-R4: novelty sentence, merged (l. 170).**
Old: "The results of this paper are new as far as we can tell, except for Theorem D(b) and the facts quoted from [BD, Da,
Wa]."
New: "The results of this paper are new as far as we can tell, except for the sufficiency direction, that is, the standard
Bellman induction of Lemma 2.2 and Corollary 2.3 and the estimate (30) in Remark 2.5 (see [IV, INV]); Lemma 2.4(b), which
is [INV, Corollary 2.3] once part (a) is known; the standard Lemma 3.1; Theorem D(b); and the facts quoted from [BD, Da,
Ha, INV, Wa]. In Theorem C, the principle that the least supersolution is the value function of an extremal problem is
the standard Bellman principle; the new part is its realization by relaxed pairs."
The new sentence contains every item of both lists:
- the sufficiency direction with [IV, INV] (A1) and "the standard Bellman induction" (A2);
- Lemma 2.4(b) = [INV, Cor. 2.3] once (a) is known (A1, A2);
- the standard Lemma 3.1 (A1, A2);
- Theorem D(b) (A1, A2);
- [Ha] (A1, A2);
- the sentence on Theorem C (A2).

I made two choices. Of Remark 2.5, only "the estimate (30)" is excepted, because that is its sufficiency content; the rest
of the remark restates Lemma 2.4(a), which is new, and Lemma 2.4(b), which is excepted separately. I also added [INV] to
the sources of quoted facts, because the paper quotes several results of [INV] (in §1.1 and §7.3(2)). Both choices only
narrow the novelty claim.

**A2-R1: Remark 5.1(3) (l. 409).** Replaced by the referee's text, verbatim. Check: each step was re-derived from
Theorem C(i), (ii), Theorems A(b), B(b), D(a) and Lemma 2.4(a). In Theorem B, (ii) gives 𝐌 ≤ x² − y², so 𝐌 is
real-valued. By (i), it is a two-point supersolution, hence a dyadic one, above Õ_K. Theorem B(b) then gives
𝐌(1/4, 0) ≥ 1/16.

**A2-R2: §7.1(1), restricted moves (l. 486).** Applied, in restructured form.
Old: "The proofs of all negative results above use only moves with b = 0 or |b| = y, so these results remain valid if (29)
is required only for |b| ≤ y, and also if in addition M is required to be non-increasing in y."
New: "… use only moves with b = 0 or |b| = y, except for the last sentence of Theorem A(b) and the conclusion M ≡ +∞
stated after the proof of Theorem D(a), which use Lemma 2.4(a), whose proof uses moves with |b| > y. So these results
remain valid if (29) is required only for |b| ≤ y, and also if in addition M is required to be non-increasing in y; the
two exceptions remain valid as well. Indeed, if g is one of the martingales in the proof of Theorem A(b), the two-point
tree of the proof of Corollary 2.3 for g, started at (p,y) instead of (p,0), ends at (g,(S(g)² + y²)^{1/2}), so Lemma 2.2
gives M(p,y) ≥ E Õ_c(g,S(g)) − y², which tends to +∞ as k → ∞. Similarly, started at (x,y), the tree T_t(m,2) has
E Y_N = √(mt² + y²) ≤ t√m + y, so its value is at least tV − |x| − Λy, with m and V > 0 as in the proof of Theorem D(a),
and M(x,y) = +∞."

The report names only Theorem A(b). The conclusion after the proof of Theorem D(a) rests on Lemma 2.4(a) too, so it is
also listed as an exception. The referee's optional addition shows that it persists; it is applied and flagged below.
Check (Theorem A(b)): the tree uses only dyadic moves (b = 0). Its states are
(E[g|F_j], (y² + Σ_{i≤j}(d_i g)²)^{1/2}), and Õ_c(x, (s² + y²)^{1/2}) = Õ_c(x,s) − y² because Õ_c = c x_+² − y². The
proof of Theorem A(b) shows that E Õ_c(g,S(g)) → +∞. The value E Õ_c(g,S(g)) − y² was checked exactly (symbolic y) for
p ∈ {−1, 0, 1/2, 2} and k = 2, …, 5 in a scratch script kept outside the repository.

**A2-R3: Remark 6.4 (l. 476).** "with κ > 0 and Λ, C ≥ 0" was changed to "with κ > 0, Λ > 0 and C ≥ 0", as requested.
Nothing is lost: the hypothesis with Λ ≤ 0 implies the one with Λ = 1.

## Optional suggestions

### Audit 1

**A1-O1: applied (l. 494).** "In particular Question 1.1 has a positive answer for Õ and F = φ" was changed to "In
particular, if φ is continuous, Question 1.1 has a positive answer for Õ and F = φ", because Question 1.1 is posed for
continuous obstacles. This only adds a hypothesis.

**A1-O2: applied (l. 91), with the referee's wording.**
Old: "Neither the monotonicity required in the footnote nor any regularity of M affects the question: every real-valued
M ≥ Õ satisfying (29) is continuous and non-increasing in y (Lemma 2.4)".
New: "Neither the monotonicity required in the footnote nor the smoothness used there to derive it needs to be imposed:
for every real-valued M ≥ Õ satisfying (29), y ↦ M(x,y) is continuous and non-increasing (Lemma 2.4)".
This is weaker than the old wording.

**A1-O3: applied in part (notation).** The referee's concrete suggestion was to rename the local K and f_±; both renames
were applied, together with some related ones:
- In the proof of Theorem A, the local constant K = |p| + 1 is now R (l. 303, 305, 311, 313). R also names a local
  constant in the proof of Lemma 6.1 (l. 445), a separate proof in §6, and is used nowhere else.
- The pairs f_± and f_ε in the proof of Theorem C(i) and in Remark 5.1(2) are now f^{(±)} and f^{(ε)} (l. 374, 376,
  381, 383, 407). The form f^{(±)} avoids the positive-part notation f^+. For consistency, g_± in Remark 6.3 is now
  g^{(±)} (l. 472).
- `\phi` was changed to `\varphi` in Remark 3.3(2) (l. 321), Proposition 7.1 and its proof (l. 494, 498) and the next
  sentence (l. 501), so that the whole paper uses the glyph of Lemma 4.1.

Declined: renaming d(·) = dist(·,{0,1}). It is told apart from the martingale differences d_k by argument versus
subscript, and the rename would change the statement of Theorem B (l. 108, 113) and its proof (l. 342–346).

**A1-O4: applied (l. 488).** The text now reads "Theorem A uses unbounded martingales, and Theorem A(b) fails if J is
bounded, since then c sup_{x∈J} x_+² − y² is a real-valued two-point supersolution above Õ_c." Check: with
C = c sup_J x_+², 2(C − y²) minus the right-hand side of (29) equals 2a² + 2b² ≥ 0, and C − y² ≥ c x_+² − y² = Õ_c on
J × [0,∞).

**A1-O5: applied (code).** Section 2 of `code/exact_checks.py` now prints, and states in its comment,
"E[G_j|F_j] = E[partial_j f|F_j]", which is what it computes (`rhs = cond_exp(pj, n, j)`; variable `dj` renamed `pj`). In
section 3 the local constant K is renamed R, as in the paper. Rerun with `taskset -c 0 python3 exact_checks.py >
exact_checks.txt`: exit 0, about 5 s, "all assertions passed". The output differs from the previous one only in that label
(line 37 of `code/exact_checks.txt`).

### Audit 2

**A2-O1: applied (l. 476); this is a strengthening, see below.**
Old: "satisfies E Õ_η(f,|∇f|) ≤ |Ef| + η by Theorem D(b)".
New: "satisfies E Õ_η(f,|∇f|) ≤ √((Ef)² + η²), with equality for constant functions, because √(f² + η²) ≤ √((Ef)² + η²) +
|f − Ef| and E|f − Ef| ≤ (π/2)E|∇f| (Theorem D(b))".

**A2-O2: declined (l. 476).** The claim is correct, since M ↦ M − βx preserves (29) and the order. But it is a
generalization that nothing in the paper uses, and I declined it to keep new claims to a minimum.

**A2-O3: applied (l. 506).** "thus 1/c_p ≤ Λ_2pt(p) ≤ s_{p'}^{−p}" was changed to "thus, by (30) (Remark 2.5),
1/c_p ≤ Λ_2pt(p) ≤ s_{p'}^{−p}". Check: by (30), an admissible M for Λ gives the cube inequality for Λ, so
Λ_2pt(p) ≥ Λ_cube(p) = 1/c_p.

**A2-O4: applied, all four parts (l. 472).**
- (a) "For Λ ≥ s_1 the obstruction in Theorem D(a) is caused by the moves with b ≠ 0" is placed directly after the
  definition of s_1, which opens the remark, so that s_1 is defined before it is used. A colon joins it to the existing
  statement that a real-valued dyadic supersolution U ≥ |x| − Λy with U(x,0) ≤ |x| exists if and only if Λ ≥ s_1.
- (b) The citation is now "[INV, (5) and the paragraph following it]". It was checked against the source of [INV]: the
  sharpness statement is the second sentence of the paragraph after display (5).
- (c) "(martingale convergence in L¹)" was added after ∫|g_n| → ∫|g|.
- (d) The concatenation now says that g^{(+)} and g^{(−)} are padded to a common dimension.

## Changes that strengthen a statement (both referees: please re-check)

1. **§7.1(1), l. 486 (optional part of A2-R2).** The conclusion "M ≡ +∞" stated after the proof of Theorem D(a) is now
   asserted also when (29) is required only for |b| ≤ y, and also when M is in addition required to be non-increasing in
   y. The old text claimed this implicitly, through a justification that was not literally true. The proof is in the
   paper ("Similarly, started at (x,y), the tree T_t(m,2) …"); here are the details:
   - T_t(m,2) uses only dyadic moves (b = 0), split moves (|b| = y) and stops.
   - Its x-coordinates and its alive and dead branches are those of the tree started at (0,0), with x-coordinates shifted
     by x. That tree has E|X_N| = (3m+1)t/4 (proof of Lemma 6.1, k = 2), so E|X_N| ≥ (3m+1)t/4 − |x|.
   - On a branch still alive at the last dyadic move, Y_N = 2^{k(m−1)}(mt² + y²)^{1/2}, which happens with probability
     2^{−k(m−1)}; every other branch ends with Y = 0.
   - E Y_N = √(mt² + y²) ≤ t√m + y.
   - Hence the value E|X_N| − Λ E Y_N is at least tV − |x| − Λy, where V = (3m+1)/4 − Λ√m > 0 for m > 16Λ²/9.
   - Lemma 2.2 gives M(x,y) ≥ tV − |x| − Λy for every t > 0, so M(x,y) = +∞.

   E Y_N and E|X_N| were checked exactly (symbolic t and y) for (m,k) ∈ {(1,1), (2,1), (2,2), (3,2), (4,2), (3,3), (5,2)}.
   The statement of Theorem D(a) is unchanged.
2. **Remark 6.4, l. 476 (A2-O1).** The cube bound for Õ_η(x,y) = √(x² + η²) − (π/2)y was |Ef| + η; it is now
   √((Ef)² + η²), with equality for constant functions, so no smaller bound F is possible. Proof (in the paper):
   t ↦ √(t² + η²) is 1-Lipschitz, so √(f² + η²) ≤ √((Ef)² + η²) + |f − Ef| pointwise; then take expectations and use
   E|f − Ef| ≤ (π/2)E|∇f|, the inequality of Theorem D(b). Numerical sanity check: over 20000 random f on {−1,1}^n with
   n ≤ 4 and η ∈ {0.01, 0.3, 1, 4}, the largest value of E Õ_η(f,|∇f|) − √((Ef)² + η²) was −9.5·10⁻⁵.

Other new mathematical text, which does not strengthen a statement but should also be re-checked:
- the argument from (p,y) in §7.1(1) (A2-R2, required);
- the constant sup_J|x| in §7.1(2) (A1-R1, required);
- "Theorem A(b) fails if J is bounded" in §7.1(2) (A1-O4);
- the justification in Remark 5.1(3) (A2-R1, required).

## Changed lines (old l. = new l.)

| Line(s) | Place | Items |
|---|---|---|
| 91 | §1.1, after Question 1.1 | A1-O2 |
| 170 | Related work | A1-R2 + A2-R4 |
| 303, 305, 311, 313 | proof of Theorem A | A1-O3 (K → R) |
| 321 | Remark 3.3(2) | A1-O3 (`\phi` → `\varphi`) |
| 374, 376, 381, 383 | proof of Theorem C(i) | A1-O3 (f_± → f^{(±)}) |
| 407 | Remark 5.1(2) | A1-O3 |
| 409 | Remark 5.1(3) | A2-R1 |
| 472 | Remark 6.3 | A2-O4; A1-O3 (g_± → g^{(±)}) |
| 476 | Remark 6.4 | A2-R3; A2-O1 |
| 486 | §7.1(1) | A2-R2, including its optional part |
| 488 | §7.1(2) | A1-R1; A1-O4 |
| 494, 498, 501 | Proposition 7.1, its proof, next sentence | A1-O1 (l. 494); A1-O3 (`\phi` → `\varphi`) |
| 506 | §7.3(2) | A2-O3 |

## Build and checks

- `pdflatex -interaction=nonstopmode -halt-on-error main.tex` was run three times, with exit 0 each time. The third-pass
  log has no warnings, no undefined references or citations, and no overfull or underfull boxes. `latexmk -c` then
  removed the auxiliary files.
- The PDF now has 12 pages (11 before), because the added text pushes the end of §7.3 and the references onto p. 12.
- PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty, Title unchanged.
- Apart from the required acknowledgment line, there are no company or product names in `main.tex`, the PDF text,
  `code/`, `STATUS.md` or this file.

| File | md5 before | md5 after |
|---|---|---|
| `main.tex` (547 lines) | 1c77b0387ab2adfcd8e36efa62826faf | 04dc9894d11d5ad07aee0f1585b45408 |
| `main.pdf` | 5ba7e7f172466fa83cfeaddbe976df63 (11 pp.) | dea744187b57ba67cc71ebddcf84f37f (12 pp.) |
| `code/exact_checks.py` | a43fc06b4bc3972c5a8a2ab0657b0562 | 54060e0c4b31f883deb32660d7f04fe2 |
| `code/exact_checks.txt` | 6132b56be47124527c2fb57d3c757e2b | 9a974dae30e9f45d253619c504f6eed9 |
| `STATUS.md` | ce24c0cab6b0783a10ba81704c0880e7 | ebb0e469d18dfe6c8df54730e9e15e62 |

## Version 1.1 (23:08 PT, 21 December 2026): the L¹ constant, and open question (2)

Reason: the sharp constant in the L¹ Poincaré inequality on the cube is known (sheet N206), and the first part of question (2) in §7.3 is answered for 4/3 ≤ p < 2 by `paper/cube-poincare-duality` (Corollary 1.1 and Section 6.3). Places of `main.tex` that differ from version 1 (the final text of 7 December 2026):

1. §1, paragraph "Related work", after "the constant $\pi/2$ was improved in \cite{ILvHV}, an unrefereed preprint.": added "(Note added in version~1.1: the sharp constant is $\sqrt{\pi/2}$, by two preprints of 2026, Tomar \cite{Tom} and Han and Wang \cite{HW}.)"
2. §7.3, open question (2), after "Is $\Lambda_{\rm 2pt}(p)=1/c_p$ for $1<p<2$?": added "(Note added in version~1.1: not for $\frac43\le p<2$. For these $p$ one has $c_p=1$ \cite[Corollary~1.1]{CPD}, while $\Lambda_{\rm 2pt}(p)\ge s_p^p>1$ by the case $b=0$ of the two-point inequality, where $s_p$ is the constant of Davis \cite[Section~6.3]{CPD}.)"
3. Bibliography: new entries [CPD], [HW], [Tom].
4. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull boxes, no undefined references. 12 pages, metadata unchanged.
md5: `main.tex` e3edec8517fc2b9d9d8ec3a23c0fdad1, `main.pdf` 2ea857a0425b562c9fc11e0aad7321d9.
