# Paper audit 1, version 5: `paper/reflectionless-products/` (N060)

Auditor: paper auditor 1 (fifth version). Audited files: `main.tex` md5 `94ddd4f2b53b4027f819c5527d6f0e6b` (commit `1a8ac96e`),
working-tree `main.pdf` md5 `6dfbc779aa7ffa6d0623aa6afa003b85` (65 pages), `STATUS.md` ("Version 5"), and the new files of `code/`.
I compared them with version 4 (commit `cb887e26`, `main.tex` md5 `4dc20d0d…`) and with the fifth-pass records in
`targets/reflectionless-products/`: `constructor_E.md`, `audit_hostile_E.md`, `blind_statements_E.md`, `blind_reconstruction_E.md`
and `AUDIT.md` ("Coordinator's verdict, fifth pass"). I did not open the other auditor's report or folder. Following the owner
directive, no constants were pursued, and no new numerical computation was made. My only script is
`code_audit1_v5/check_fixes.py`, with its log in `code_audit1_v5/check_fixes_output.txt`; it checks strings and builds.
Line numbers refer to the audited `main.tex`, and theorem numbers to the fresh build.

## Verdict: PASS WITH FIXES

The mathematics of §1.7 and Section 12 is correct, and so are the revised passages of the version 4 text. I found no fatal,
serious or moderate problem. The seven required fixes are minor.

* R1 corrects a sign in the physical reading: the exterior mass repels.
* R2 fixes a notation clash, where `c` is both the value of the field and a multiplier.
* R3 adds the support condition of Theorem V′ to three summary sentences.
* R4 corrects a version 4 sentence that Theorem R(d) has made false.
* R5 corrects the verification record: the blind reconstruction was never given Theorem X′ or Corollary T′.
* R6 corrects two precision statements in item (p).
* R7 replaces a reference to "the status file" with a reference inside the paper.

## Required fixes (all minor)

Each Old string occurs exactly once in `main.tex`, and no New string occurs there. The script applied the 17 replacements in
the order listed to a copy of `main.tex`, checking that each Old still occurs exactly once when it is applied. It then built
the copy with four pdflatex passes in a fresh `/tmp` directory. Result: 0 errors, 0 warnings, 0 undefined references, 0
overfull and 0 underfull boxes, no `??` in the text, 65 pages, and the author line, `pdfauthor` and acknowledgment unchanged.
The unpatched source gives the same clean result.

**R1 (mathematics, physical reading; Remark 12.2(d), line 2066).** The pair potential −|x−y|^{1−β} is repulsive, and the
exterior mass interacts through the same kernel, so it repels. The force that ν^e exerts at x ∈ I is
G′ + c′ = W^e(x) = ∫k(x−τ)dν^e(τ) (renormalized). This is positive for mass to the left of x and negative for mass to the
right, so particles are pushed away from the exterior mass. That repulsion from both sides is why −G is a convex well, and
Remark 12.9(a) itself says "an atom repels nearby light mass". `constructor_E.md` (Remark (iii)) has no "attraction"; the
word entered in writing.
- Old: `which contains the attraction of the exterior mass`
- New: `which contains the repulsion by the exterior mass`

**R2 (notation; Corollaries W′ and M′ and their proofs, lines 411, 415, 2122, 2126).** §1.7 fixes `c` as "the value of its
field on the support". Corollaries W′ and M′ then reuse `c` as the multiplier of m₁. In the proofs the clash is explicit: "W_ν=c
almost everywhere on ℝ, and Proposition M gives ν=c m₁", and "with c>0 since supp ν=ℝ". The field of b·m₁ is constant (0 with
the normalization of eq:field), so with `c` read as in §1.7, "c>0" and "ν=c m₁" are wrong. Theorem V′ already uses `b`.
- R2a Old: `Let $\nu\ne0$ be non-atomic. Then $\nu$ is $c\,m_1$, $c\,(t-p)_+^{\beta/2}\dd t$ or $c\,(p-t)_+^{\beta/2}\dd t$ for some $c>0$ and $p\in\R$.`
- R2a New: `Let $\nu\ne0$ be non-atomic. Then $\nu$ is $b\,m_1$, $b\,(t-p)_+^{\beta/2}\dd t$ or $b\,(p-t)_+^{\beta/2}\dd t$ for some $b>0$ and $p\in\R$.`
- R2b Old: `then $m_{d-1}\otimes\nu$ is $0$, $c\,m_d$, or the image of $c\,(x_d)_+^{(s-d+1)/2}\dd m_d$ under a rigid motion.`
- R2b New: `then $m_{d-1}\otimes\nu$ is $0$, $b\,m_d$, or the image of $b\,(x_d)_+^{(s-d+1)/2}\dd m_d$ under a rigid motion.`
- R2c Old: `then $\nu=c\,m_1$ for some $c>0$. If $\nu$ is not a multiple of $m_1$`
- R2c New: `then $\nu=b\,m_1$ for some $b>0$. If $\nu$ is not a multiple of $m_1$`
- R2d Old: `and Proposition~\ref{prop:M} gives $\nu=c\,m_1$. If $\supp\nu=[p,\infty)$, then Theorem~\ref{thm:Vp}, after a translation, gives $\nu=c\,(t-p)_+^{\beta/2}\dd t$;`
- R2d New: `and Proposition~\ref{prop:M} gives $\nu=b\,m_1$ with $b>0$. If $\supp\nu=[p,\infty)$, then Theorem~\ref{thm:Vp}, after a translation, gives $\nu=b\,(t-p)_+^{\beta/2}\dd t$;`
- R2e Old: `and Proposition~\ref{prop:M} gives $\nu=c\,m_1$, with $c>0$ since $\supp\nu=\R$.`
- R2e New: `and Proposition~\ref{prop:M} gives $\nu=b\,m_1$, with $b>0$ since $\supp\nu=\R$.`

**R3 (statement accuracy; §1.6 line 380, §1.7 line 408, §1.9 line 454).** The hypothesis of Theorem V is
"ν((−∞,0))=0 and m₁|_(0,∞) ≪ ν". The absolute continuity on (0,∞) also forces supp ν ⊇ [0,∞). Theorem V′ therefore needs
supp ν = [0,∞) as well as the absence of atoms in (0,∞). Read literally, the three sentences claim that Theorem V holds with
m₁ ≪ ν replaced by "no atom in the interior of the support", and that is false. Counterexamples are (t−1)_+^{β/2}dt, and the
measures of Theorems X and Z with gaps, whose atoms sit at gap endpoints. The correct form is stated after Problem 1
(line 2197: "Theorem V holds with supp ν=[0,∞) in place of m₁|_(0,∞) ≪ ν").
- R3a Old: `The fifth version replaces this assumption by the assumption that no atom of $\nu$ lies in the interior of $\supp\nu$ (\S\ref{subsec:fifthresults}).`
- R3a New: `The fifth version replaces this assumption by the assumption that no atom of $\nu$ lies in the interior of $\supp\nu$, together with $\supp\nu=[0,\infty)$ in Theorem~\ref{thm:V} (\S\ref{subsec:fifthresults}).`
- R3b Old: `under \eqref{eq:H1} and the assumption that no atom lies in the interior of the support. If`
- R3b New: `under \eqref{eq:H1} and the assumption that no atom lies in the interior of the support, together with $\supp\nu=[0,\infty)$ in the case of Theorem~\ref{thm:V}. If`
- R3c Old: `it replaces absolute continuity by the absence of atoms in the interior of the support, or in a part of it.`
- R3c New: `it replaces absolute continuity by the absence of atoms in the interior of the support, or in a part of it (in Theorem~\ref{thm:Vp}, together with $\supp\nu=[0,\infty)$).`

**R4 (leftover version 4 claim; §1.10, "Results added in version 4", line 459).** The sentence ends "…the missing lemma after
Problem 1, where a counterexample need not have a singular part." That was correct in version 4, where a density vanishing on a
fat set could not be excluded (`audit_hostile_D.md`). It is now false. Let J ⊂ supp ν be an open interval on which W_ν is not
a.e. constant. By Theorem R(d), J contains an atom, and by Theorem AC no density vanishing on a fat set can occur. This is the
coordinator's item "no leftover claim that Lemma AC is missing in proved cases".
- Old: `and two overstatements about the missing lemma after Problem~\ref{prob:full}, where a counterexample need not have a singular part.`
- New: `and two overstatements about the statement then missing after Problem~\ref{prob:full}, which claimed that a counterexample has a singular part (this was not known in the fourth version; by Theorem~\ref{thm:R}(d), a counterexample has an atom in the interior of its support).`

**R5 (verification record and markers; §1.10 line 461, Theorem X′ line 425).** The paragraph "Results added in version 5" says
that both checks confirmed "Theorems V′ and X′, and Corollary T′". The blind reconstruction had level 1 statements only
(`blind_statements_E.md`: R1 MP, R2 AC, R3 structure, R4 (i) W′, (ii) full support, (iii) V′, R5 TH). Neither G′ (= X′) nor
T′ was among them, and `blind_reconstruction_E.md` never treats either. Only the adversarial audit checked them (table rows 10
and 11: T′ VALID WITH FIXES, G′ VALID).

For T′ the claim also contradicts the paper itself: T′ carries † in its statement (line 431), and the coordinator's verdict
lists T′ in neither group. For X′ the paper follows the coordinator's verdict ("Verified by two passes: … Theorem G′"), but that
line conflicts with the blind's statement file. By the legend (line 463), † marks "a statement … whose complete proof was
checked by only one of the two checks", so X′ should carry †. Its proof re-reads the version 4 proofs of X, Y, AH(a) and Z(i)
with a weaker hypothesis, and only the adversarial audit checked that re-reading. I checked it too (see below), and it is
correct.
- R5a Old: `Corollaries~\ref{cor:Wp} and~\ref{cor:Mp}, Theorems~\ref{thm:Vp} and~\ref{thm:Xp}, and Corollary~\ref{cor:Tp}; in particular,`
- R5a New: `Corollaries~\ref{cor:Wp} and~\ref{cor:Mp}, and Theorem~\ref{thm:Vp}; in particular,`
- R5b Old: `it did not reconstruct Proposition~\ref{prop:TH} and Corollary~\ref{cor:AC1}, which were checked by the audit only.`
- R5b New: `it did not reconstruct Proposition~\ref{prop:TH} and Corollary~\ref{cor:AC1}, and Theorem~\ref{thm:Xp} and Corollary~\ref{cor:Tp} were not among its statements; these four were checked by the audit only.`
- R5c Old: `Proposition~\ref{prop:TH}, Corollary~\ref{cor:AC1}, Proposition~\ref{prop:FAT}, the uniqueness in Remark~\ref{rem:MP}(b) and Remark~\ref{rem:AC} were checked in full by at most one of the two checks.`
- R5c New: `Theorem~\ref{thm:Xp}, Corollary~\ref{cor:Tp}, Proposition~\ref{prop:TH}, Corollary~\ref{cor:AC1}, Proposition~\ref{prop:FAT}, the uniqueness in Remark~\ref{rem:MP}(b) and Remark~\ref{rem:AC} were checked in full by at most one of the two checks.`
- R5d Old: `The statements of Theorem~\ref{thm:X}, Corollary~\ref{cor:Y}, Theorem~\ref{thm:AH}(a) and Theorem~\ref{thm:Z}(i) remain true if`
- R5d New: `\onepass\ The statements of Theorem~\ref{thm:X}, Corollary~\ref{cor:Y}, Theorem~\ref{thm:AH}(a) and Theorem~\ref{thm:Z}(i) remain true if`

*Alternative, if the coordinator keeps X′ among the two-pass results* (and then corrects nothing in `AUDIT.md`): replace R5a–R5d
by the following two pairs, which move only Corollary T′. Both Old strings were also checked to occur exactly once.
- R5a-alt Old: `Theorems~\ref{thm:Vp} and~\ref{thm:Xp}, and Corollary~\ref{cor:Tp}; in particular,`
- R5a-alt New: `Theorems~\ref{thm:Vp} and~\ref{thm:Xp}; in particular,`
- R5c-alt Old: the R5c Old above.
- R5c-alt New: `Corollary~\ref{cor:Tp}, Proposition~\ref{prop:TH}, Corollary~\ref{cor:AC1}, Proposition~\ref{prop:FAT}, the uniqueness in Remark~\ref{rem:MP}(b) and Remark~\ref{rem:AC} were checked in full by at most one of the two checks.`

**R6 (numerical record; item (p) of §13.3, line 2315).** Item (p) says "six scripts, run in double precision unless stated
otherwise".
* `check_thmJ_V.py` is described as using "$20$ digits", but its source sets `mp.mp.dps = 30` (line 11).
* `test_energy_discrete.py` has no precision stated, so it reads as double precision. In fact it computes the Hurwitz zeta
  values, the field F, V₀ and G with mpmath at 30 digits (`mp.mp.dps = 30`, line 29), and only the energies Φ in numpy double
  precision. The quoted field residuals "below 2·10⁻¹⁷" are meaningful only because of this.
- R6a Old: `\texttt{check\_thmJ\_V.py} (blind reconstruction, $20$ digits)`
- R6a New: `\texttt{check\_thmJ\_V.py} (blind reconstruction, $30$ digits)`
- R6b Old: `\texttt{test\_energy\_discrete.py} (adversarial audit):`
- R6b New: `\texttt{test\_energy\_discrete.py} (adversarial audit; Hurwitz zeta values, fields and potentials with $30$ digits, energies in double precision):`

**R7 (reference outside the paper; Remark 12.9, line 2178).** "the scripts are listed in the status file" points the reader to a
project file that is not part of the paper. The list is item (p) of §13.3, and the other remarks refer there in the same way
("See item~(o) of \S\ref{subsec:numerics}").
- Old: `the scripts are listed in the status file.`
- New: `the scripts are listed in item~(p) of \S\ref{subsec:numerics}.`

## Optional suggestions (not required)

1. **Abstract, last sentences.** "Consequently, if no such weighted hyperplane lies in the interior of the support, [half-space
   result], and a reflectionless product measure with full support is a multiple of the Lebesgue measure as soon as … closure
   has length zero." Grammatically, the opening condition also governs the full-support clause. There it would make the null
   closure condition superfluous, while Corollary M′ needs only the null closure. Consider starting a new sentence: "Under the
   same condition, a reflectionless product measure with full support is a multiple of the Lebesgue measure as soon as …".
2. **Proof of Theorem MP, Step 4.** The identity ∬|k(Q₀(u)−Q₀(v))|du dv = ∬_{I×I}|k(t−τ)|dν dν needs only the push-forward
   (Q₀×Q₀)_#(m₁×m₁) = ν_I×ν_I, not "the injectivity of Q₀". Injectivity is used earlier, for Q₀(u) ≠ Q₀(v) when u ≠ v, which is
   what makes φ differentiable at D₀. Also, g̃ = g∘F₀ is defined where 0 < F₀ < m, that is ν-almost everywhere on I. It would
   be cleaner to say "ν-a.e. on I".
3. **Remark 12.2(b).** Correct as written. One could add that Φ is in fact strictly convex along linear interpolation (the
   kernel −|x|^{1−β} is conditionally strictly positive definite and the G-term is linear). This is why Step 5, the first-order
   condition for linear interpolation, characterizes the minimizer. It would also make the writer's correction of the draft
   ("not concave") explicit.
4. **Remark 12.2(e).** "the Riesz kernels |x−y|^{−s} with s<0, which include −|x−y|^{1−β}": with the usual convention the
   kernel for s<0 is −|x−y|^{−s}, with s = β−1 here. I could not check "[BHS, Theorem 4.4.8]" (STATUS item 5). A 2026 arXiv
   preprint (arXiv:2612.00172) cites the completely monotone criterion for conditional strict positive definiteness as
   [BHS, Thm. 4.4.7]. Please confirm the number, or cite [BHS, §4.4].
5. **Lemma 12.3, proof.** "Fubini's theorem, justified by the bounds below": the bounds are stated for h_t, while Fubini needs
   ∫_p^t|k(s−τ)−k(p−τ)|ds. That quantity is bounded uniformly in τ near p, by 2|t−p|^{1−β}/(1−β) + |t−p||p−τ|^{−β}, and by
   the same mean-value bound for |τ−p| ≥ 1. The step is fine, but the wording could name the absolute integrand.
6. **Paragraph after Problem 1 (line 2197).** "by Theorem R(c) and Proposition FAT": by the legend's last sentence this
   inherits the † of FAT, but the same paragraph writes "\onepass\ Proposition~\ref{prop:TH}" explicitly. For uniformity, write
   "\onepass\ Proposition~\ref{prop:FAT}". Alternatively, cite Theorem R(d) and Lemma pointwise, which give the ν-null set of
   positive length on which W_ν ≠ c without the dagger. In the same paragraph, "J" in "dense subset of Ā∩J" is not
   re-introduced; "for every open interval J ⊂ supp ν containing p" would help.
7. **Line 434.** "Two further statements were checked by one pass only" should say "by one check only". In the paper's
   terminology, a pass consists of two checks.
8. **Theorem X′.** After R5d, the second marker sentence ("\onepass\ The parts that correspond … carry the marker of Theorem X")
   is redundant. It may be kept or dropped.
9. **Inherited from version 4 (line 2197).** "has a continuous positive density there": the density is positive on the
   interior; t_+^{β/2} vanishes at 0.
10. **Remark 12.9(c).** The signs of V′ come from 11 sample points per β (t = −1.5, −1.1, −1.01; −0.99, …, −0.01; 0.3, 2, 5).
    "at the sampled points" would be more precise. The entry is marked [numerical] in any case.

## What I verified

**Build and formalities.** I built `main.tex` with four pdflatex passes in a fresh `/tmp` directory. The result has 0 errors,
0 warnings, no undefined references, no `??`, 0 overfull and 0 underfull boxes, and 65 pages, and its text is identical to
`pdftotext` of the working-tree `main.pdf`. The formalities are in order:
* `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` (pdfinfo agrees).
* The acknowledgment "This work was done with Grok Bot and Cursor agents." occurs exactly once, in the source and in the PDF.
* There are no other company or product names, e-mails or affiliations. The only URLs are `doi.org` links.

The seven new DOIs ([BHS], [CCH], [CFP], [CSW], [DOSW], [Mc], [ST]) and [La] resolve on Crossref to the cited works, with
matching volumes, issues and pages.

**Theorem MP (Steps 1–5).**
* The splitting W_ν = W^i + W^e − C_I holds at admissible points, and (EL) holds ν-a.e. on I under (H1).
* G is C² and concave with G″ = (W^e)′ < 0 (ν^e ≠ 0 by Theorem F). G extends continuously to Ī, since W^e ∈ L¹(I).
* V₀ = U^i + G differs from V by a constant.
* Φ is finite on 𝒦.
* The quantile facts hold: F₀ is continuous, F₀∘Q₀ = id, and Q₀ is strictly increasing into I.
* Along Q_s, the convexity of s ↦ φ(|Q_s(u)−Q_s(v)|) and of −G∘Q_s holds, with the sign of the derivative for u<v.
* The right derivative is computed by monotone convergence, with the integrability from (H1) and L¹(ν_I).
* The antisymmetrization with g̃ is justified by Fubini.
* The vanishing of the first variation by (EL) gives minimality.
* Step 5: the derivative of the quadratic t ↦ Φ((1−t)ν_I + t m δ_x) and the Frostman inequality V₀ ≤ V̄ on Ī are correct.
  Equality holds ν_I-a.e., and by closedness on supp ν_I ⊇ I∩supp ν, which gives the every-point form.

**Remark 12.2.** (a) The uses of (H1) and of the no-atom hypothesis are correctly described. (b) There is no concavity claim.
The † uniqueness sketch is correct: D₁ = D₀ a.e. gives Q₁ = Q₀ + h, and strict convexity of −G gives h = 0. (c) Monotone
minimality with atoms is correct, since g is a function of Q₀. (d) Correct except "attraction" (R1). The c′ term is not a
multiplier, which is right. (e) The credits match the hostile audit's m6.

**Lemma 12.3 (cusp).** The expansion with o(|t−p|) is correct. The elementary inequality
||a+h|^{1−β} − |a|^{1−β}| ≤ 2^β|h||a|^{−β} holds in both cases, the far bound is correct, and dominated convergence applies.

**Theorem AC and Remark 12.4 (†).** Correct: Poisson positivity, and continuity of W_ν via Lemma contfield.

**Theorem R.** (a) The gap argument uses T(iii), and degenerate components are excluded. (b) Correct. (c) The edge argument and
the null-closure contradiction via Lemma 12.3 are correct, as is the Baire argument (locally closed ⇒ Baire; countable without
isolated points ⇒ empty). (d) Correct, including W_ν = c a.e. on J∖Ā.

**Proposition FAT (†), Corollaries W′ and M′, Theorem V′.** Correct (modulo R2 notation). In V′, a = 0 comes from (H1) as in
the proof of Theorem V.

**Theorem X′.** I verified the meta-claim (STATUS item 4) against the version 4 proofs. m₁|_{supp ν} ≪ ν enters the proof of X
only to get σ-harmonicity on the interiors of the nondegenerate components (now from Theorem AC), and for n = 0 through
Theorem V (now V′). Y, AH(a) and Z(i) use it only through X. For the converse directions, absolute continuity ⇒ no interior
atom, by the §1.7 argument with Theorem R(d). The inherited daggers are stated correctly.

**Corollary T′ (†).** Correct, including the rewritten support step (STATUS item 3). From x ∉ supp ν, a point y ∈ (b,x)∩supp ν
and x′ ∈ (b,y)∖supp ν, the gap containing x′ is bounded, with both endpoints in supp ν∩(b,x). T(iii) gives an atom there, a
contradiction. Lemma dirichlet(c) is applied within its hypotheses, and the "side of the support" wording (m3) is in place.

**Proposition TH (†) and Corollary AC1 (†).** All inequalities are correct (constants not pursued). The lower-local-dimension
restatement in §1.7 is equivalent to the hypothesis of AC1.

**Hostile fixes, (AC-atom) and Problem 1.**
* m1 (strict minima dense in Ā∩J) is in place.
* m2, the fat Cantor example: Λ is Lipschitz and nondecreasing, strictly increasing at two-sided limit points of K, constant off
  K. The composition is absolutely continuous, with strict minima at the q_j.
* m5 (the zero measure in W′) is in place.
* (AC-atom) ⇔ the full Lemma AC, via R(d). The status of Problem 1 under (H1) is stated correctly.

**Revised version 4 text.** Remarks 8.13(b), 11.8(a) and 11.13(b), the paragraph after Lemma gap, the growth paragraph, the
§13 introduction and the answer to the half-line problem are consistent with Section 12. Apart from R4, no passage still says
that Lemma AC is missing in a case that is now proved.

**Markers.** † is on TH, AC1, FAT, the uniqueness in Remark 12.2(b) and Remark 12.4. T′ carries † (inherited from Lemma
dirichlet(c)), and X′ carries the inherited daggers of X(ii) (bounded components) and X(iii). There is no ‡ in the version 5
material. The only marker problem is R5.

**Numerics.** Every number in Remark 12.9 and item (p) matches the stored outputs:
* The gaps 0.26918 … 0.18871, the limits 0.2274/0.2113/0.1855 and 0.0754/0.0696/0.0603, and g/W₀ = 0.279 … 0.403.
* Residuals below 10⁻¹³, fitted exponents near 1/(1+β/2), and the 30-digit gaps for N = 8.
* Field residuals ≤ 1.59·10⁻¹⁷, gradients ≤ 8.5·10⁻¹⁰, and max G″ = −0.651/−0.620/−0.558.
* None of the 60 competitors lowers Φ, and the split and cusp ratios agree to 4 digits.
* |V′| ≤ 2.35·10⁻⁵ on the sampled points of [0,∞).

The exception is the two precision descriptions in R6.

## Confirmation of revision 1

**PASS.** Checked files: `main.tex` md5 `ce1c6aa0f39aae3e04a93f6739b1ef55` (commit `d9ecab96`, identical to the working tree) and
working-tree `main.pdf` md5 `0039190ad59d2dc701277dad1bf85f26` (65 pages). The comparison source is the audited commit
`1a8ac96e` (md5 `94ddd4f2…`). All checks were run in `/tmp`.

**(a) My fixes are in place, and (c) nothing else changed.** I took the audited source and applied 19 replacements in order:
the 17 pairs of this report (R1, R2a–e, R3a–c, R4, R5a–d in the main variant, R6a–b, R7), then the other auditor's two
replacements, `\cite[Theorem~4.4.8]{BHS}` → `\cite[\S4.4]{BHS}` in "negative exponents …" (line 451) and in "Hardin and Saff …"
(line 2068). Each Old occurred exactly once when applied. The result equals the revision 1 `main.tex` byte for byte, so the
8 hunks of `git diff 1a8ac96e d9ecab96 -- main.tex` contain exactly these 19 replacements and nothing else.

**(b) The other change is correct.** "[BHS, §4.4]" is a sound pointer for the conditional positive definiteness behind the Riesz
equilibrium theory with negative exponents. A 2026 preprint (arXiv:2612.00172) cites, from this book, Theorem 4.4.7: strict
complete monotonicity of −f′ gives conditional strict positive definiteness of f(|x−y|²). This covers f(t) = −t^{(1−β)/2},
that is the kernel −|x−y|^{1−β}. The book is confirmed by its ISBN 978-0-387-84808-2, which matches our DOI. A section-level
citation also avoids the unverified theorem number of version 5.

**(d) Build.** Four fresh pdflatex passes give 65 pages, 0 errors, 0 warnings, 0 undefined references, 0 overfull and 0
underfull boxes, and no `??`. The `pdftotext` output is identical to that of the working-tree `main.pdf`. `pdfauthor` is
"Curated by Paata Ivanisvili", and the acknowledgment sentence occurs once in the source and once in the PDF.

The corrected fifth-pass ledger in `targets/reflectionless-products/AUDIT.md` (X′ and T′ one pass) agrees with the revised
§1.10.
