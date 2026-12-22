Curated by Paata Ivanisvili

# Revisions of `main.tex`

## Version 1: answers to AUDIT_paper_1.md and AUDIT_paper_2.md

Both audits: PASS WITH MINOR REVISIONS. Every required change from both reports has been made. No theorem statement and no proof step changed in substance. Numbering of theorems, lemmas and equations is unchanged. Below, "A1-k" is item k of audit 1 and "A2-k" is item k of audit 2.

## Required changes

1. **NSV section numbers (A1-1).** The NSV citations now use the printed section numbers of arXiv:0707.3863:
   - `\cite[\S2.2]{NSV}` became `\cite[\S2.4]{NSV}` ("Operators T_w and shift invariance") in (G1), (A1) and (A2) of §2.1.
   - `\cite[\S2.6]{NSV}` became `\cite[\S2.7]{NSV}` ("Upper bounds for the increment of the argument", where good curves are defined) in Definition 2.1.

   Checked against the subsection order in `data/src/P042/JLM_15.tex`.
2. **Remark 3.2, which constraint limits t_R (A1-2).** The parenthetical "for the long arcs of Section 4 the last term in (b) limits the range of t_R" now reads: for the long arcs, the last term in Lemma 3.1(b) only requires t_R(log R)^5/R → 0, which is weaker than (1.4); the binding constraint on t_R is the cubic term in Step 2 of Section 5.
3. **§6.2, "exact" softened (A1-3).** "the decoupling is exact up to events of probability e^{-ω(a_R)}" now reads "for every fixed η > 0, the total decoupling error exceeds ηt_R only on events of probability e^{-ω(a_R)}".
4. **Shiffman–Zelditch setting (A1-4 and A2-5).** §1.1 now says:
   - the universal constant ζ(3/2)/(8π^{3/2}) appears in [SZ, Thm. 1.1] in the setting of random holomorphic sections of powers of a positive line bundle over a compact Kähler manifold (for instance, random SU(2) polynomials);
   - c_1 is obtained for the GEF in [KN, Thm. 1.4] and [BS, Thm. 1].

   Display (1.2) now ends with a period, so the new sentence starts cleanly.
5. **Ghosh–Nishry Theorem 5.2, "state" not "proved" (A1-5).** §6.4 now reads: "In their survey, Ghosh and Nishry state [GN, Thm. 5.2] that …". It adds that they indicate the result can be obtained by combining their results on the hole event with the approach of [Kri], but do not give the details. The identifier arXiv:1810.03268 was added to the [GN] bibliography entry.
6. **Remark 2.9(b), "at least" (A2-1).** "the shorter arc … contains |j−k|_*−1 of the arcs I_i" now reads "contains at least |j−k|_*−1 of the arcs I_i". The inequality |w_j − w_k| ≥ (2/π)|j−k|_* r is unchanged.
7. **Attribution of the bound on M(λ) (A2-2).** The sentence "Moreover, M(λ) ≃ min(|λ|^4,1), so M is bounded", which is a remark in [NS11] and not part of its theorem, was removed from Theorem 2.3. After the theorem, boundedness of M is now proved directly:
   - M is continuous;
   - s ↦ s^{-3}e^{-x/s} is unimodal with maximum 27e^{-3}x^{-3}, so Σ_{a≥1} a^{-3}e^{-x/a} differs from ∫_0^∞ s^{-3}e^{-x/s} ds = x^{-2} by at most 54e^{-3}x^{-3};
   - hence M(λ) = π^{-1} + O(|λ|^{-2}) as |λ| → ∞.

   The relation M(λ) ≃ min(|λ|^4,1) is now attributed to the remark after [NS11, Thm. 1.1].
8. **Unproved Ghosh–Nishry lower bound in §6.4 (A2-3).** The lower bound for all a ∈ (1,2) is now presented as an assertion that Ghosh and Nishry make without proof. The display with liminf ≥ −2δ³/3 is introduced by "If this assertion is granted, it gives". The parameter b in the point asymptotics is renamed τ in §6.4 and in the point-probability sentence of §1.3, to avoid a clash with the numerical constant b of Lemmas 2.8 and 3.1.
9. **Index set in the Dembo–Zeitouni theorems (A2-4; also A1-7).** A paragraph after Theorem 2.12 explains three things:
   - [DZ, Thm. 2.3.6] is formulated for sequences with speed n, and the remarks following it extend it to continuous-parameter families. [DZ, Thm. 4.2.13] is formulated for families indexed by ε → 0 with speed 1/ε.
   - Both statements and proofs carry over verbatim to families indexed by R → ∞ with speed a_R → ∞, where a_R need not be monotone.
   - Alternatively, the theorems can be applied along an arbitrary sequence R_k → ∞. This suffices for all limits in Theorem 1.1, since every limit superior or inferior as R → ∞ is attained along such a sequence.

   The inaccurate sentence "In [DZ] the theorem is stated with speed 1/ε, ε → 0" was removed. After Theorem 2.11, only the sentence on lower semicontinuity and essential smoothness remains, now citing [DZ, Thm. 2.3.6].

## Optional suggestions adopted

10. **Renamed error term (A1-6).** The error term ρ_R in Step 2 of §5 is renamed ε_R, to avoid a clash with ρ = √(40 log R).
11. **Endpoint α = 1/2 (A2-6).** After Corollary 1.2 a sentence now says: at α = 1/2, where φ(1/2) = 0, the limit in the Nazarov–Sodin question exists by the central limit theorem and (1.2), and equals log P{|ξ| > δ/√c_1} for a standard Gaussian ξ.
12. **Order of the partition proof (audit 2, §5 cosmetic).** The proof of (P1)–(P3) is reordered. (P3), and hence N ≥ L_0 + ℓ, is now proved before it is used in the proof of (P1).

## Optional suggestions not adopted

- **A1-8.** In the ICM quotation the glyph ϕ is kept, because φ (varphi) denotes x e^{-x} I_1(x) in Proposition 2.4. Both audits confirm that the words of the quotation are verbatim.
- **A2-7.** "American Mathematical Society" is kept in [HKPV]. It is a learned society, and both audits find this acceptable.
- **A2-8.** Tsirelson's later series on smooth linear statistics is not added; the audit does not require it.
- **Audit 2, §5 cosmetic.** The deliberately crude bound b_1ηR/(6t_R) in Lemma 4.2 is left unchanged; the audit calls it harmless.

## Compilation

- `latexmk -pdf main.tex` exits with code 0 and produces 16 pages.
- The log has no errors and no warnings: no undefined references or citations, and no overfull or underfull boxes.
- `latexmk -c` was run afterwards.
- In the PDF metadata, Author is "Paata Ivanisvili", and Creator and Producer are empty.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (01:34 PT, 22 December 2026): status sentences on the range 1 < α ≤ 2; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026 (status sentences that recent results made outdated), item 1; `targets/jlm-constants-2/AUDIT.md`; sheet N076.

1. Version line on the first page.
   - Old: `\date{}`
   - New: `\date{Version 1.1, 22 December 2026}`
2. Section 1.3, paragraph after Corollary 1.2.
   - Old: `The cases $\alpha=1$ and $\alpha>1$ remain open; see Section~\ref{sec:remarks}.`
   - New: `This paper does not determine the limit for $1\le\alpha\le2$. For $1<\alpha\le2$ it has been found since \cite{N076}; for $\alpha=1$ see Section~\ref{sec:remarks}.`
3. Section 6.4, the assertion of Ghosh and Nishry.
   - Old: `holds for all $a\in(1,2)$. If this assertion is granted, it gives`
   - New: `holds for all $a\in(1,2)$. This has been proved since \cite{N076}, and it gives`
4. Section 6.4, last sentences before the remark on the $\beta$-Ginibre ensembles.
   - Old: `and similarly for the lower tail. For $1<\alpha\le\frac43$ no matching upper bound is known, and the question of Nazarov and Sodin remains open. For $\frac43<\alpha<2$ the tail version would follow from a form of the point asymptotics that is uniform in $\tau$; we have not checked this.`
   - New: `and similarly for the lower tail. When this paper was written, no matching upper bound was known for $1<\alpha\le\frac43$, and we had not checked whether the tail version for $\frac43<\alpha<2$ follows from the point asymptotics. \emph{Note added in version~1.1 (December 2026).} Both have been settled since \cite{N076}: for every $\alpha\in(1,2)$ and every $\delta>0$ the quotient in the last display converges to $-\frac23\delta^3$, and so do the corresponding quotients for the lower tail and for $|n(R)-R^2|$. For $\alpha=2$ the limit in the question of Nazarov and Sodin exists as well; its value is contained in results of Ghosh and Nishry and is given in \cite{N076}. Together with Corollary~\ref{cor:main} and the central limit theorem, this gives the limit for every $\alpha\in[\frac12,2]$ except $\alpha=1$.`
5. Bibliography, new entry.
   - Old: `\bibitem{NS10}`
   - New: `\bibitem{N076}
Curated by Paata Ivanisvili, \emph{Exact constants in the Jancovici--Lebowitz--Manificat law}, problem sheet N076 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem{NS10}`
6. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 7131acadc779e19bd5352fe584b6601a, `main.pdf` 996fec94738679a28d66f86b66d84341. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2.0 (03:25 PT, 22 December 2026): the complete answer for all α in [1/2, 2]; draft, before the paper audits

Reason: order of the coordinator of 22 December 2026, 02:46 PT, after N076 was recorded as solved. The text is new; version 1.1 (`main.tex` md5 7131acadc779e19bd5352fe584b6601a) is the basis for the question, the footnote on the hole constant, the variance proposition and a part of the credits.

1. **Title.** Old: "Gaussian moderate deviations for the number of zeros of the Gaussian entire function". New: "The exact constants in the Jancovici–Lebowitz–Manificat law for the zeros of the Gaussian entire function". Class `amsart`; the radius is called r, the function F.
2. **New results.** Theorem 1.1 (the answer for every α ∈ [1/2, 2]), Theorem 1.2 (large deviation principle at α = 1, the rate function at 0 and at ∞), Theorem 1.4 and Corollary 1.5 (1 < α ≤ 2 and all scales between √r and r²), Theorem 1.6 (variational formula, rate of convergence), Theorem 1.7 (explicit bound).
3. **Theorem 1.1 of version 1.1** (moderate deviations for √r ≪ t, t(log r)^15/r → 0) is now Theorem 1.3, in the full range √r ≪ t ≪ r and with another proof. Corollary 1.2 of version 1.1 is a part of Theorem 1.1. Sections 2.3–5 of version 1.1 (lemmas of Nazarov, Sodin and Volberg, decoupling lemma, long arcs and gaps) are dropped.
4. **Proposition 2.4 of version 1.1** (variance) is now Proposition 5.1, with a direct proof and in the form Var n(r) = 2r⁴ Σ_j e^{−2jr²}(I_0 − I_1)(2jr²); the series and the two constants are the same as before, since d/dx (x e^{−x} I_1(x)) = x e^{−x}(I_0(x) − I_1(x)).
5. **Removed sentences on what is open:**
   - Section 1.3: "This paper does not determine the limit for 1 ≤ α ≤ 2. For 1 < α ≤ 2 it has been found since [N076]; for α = 1 see Section 6."
   - Section 6.1: "We have not tried to reach the full range √R ≪ t_R ≪ R."
   - Section 6.3, "The case α = 1": "For α = 1 (deviations of order R, speed R) the existence of lim R^{−1} log P{|n(R) − R²| > δR} remains open", and the heuristic formula, which is now Theorem 1.2(b).
   - Section 6.4: the note added in version 1.1 and "this gives the limit for every α ∈ [1/2, 2] except α = 1".
6. **Credits.** Added: Tsirelson 2019, Buckley–Feldheim, Sodin–Wennman–Yakir, Le Doussal–Etzioni–Horovitz, Buckley–Nishry–Peled–Sodin, Ghosh–Nishry 2019, Basu–Dembo–Feldheim–Zeitouni, Ai–Fang–Hou, Nishry–Yakir. Dropped with the sentences that used them: Döring–Eichelsbacher, Kiro–Nishry, Nazarov–Sodin 2012, Shirai, and the reference to the problem sheet N076. The attribution to Ghosh and Nishry is in the table and in two paragraphs of Section 1.3.
7. Acknowledgments: the standard sentence, once.

`paper/gef-deviations`: the sentence that excluded α = 1 had already been corrected there at 02:58 PT (version 2.3 of that paper, `main.tex` md5 82972c32fae2c8520e5f68fcd95e58d1); it was compared with Theorem 1.1 and is right. Nothing was changed there.

md5: `main.tex` b6c28e3c86f8e0e4302d645790259c76, `main.pdf` da0174c8dd163d0d72834c284a3e8f27 (22 pages). Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2.0, final (04:24 PT, 22 December 2026): merge of the two paper audits of version 2

Audits: `AUDIT_paper_1_v2.md` (A1; MINOR 7) and `AUDIT_paper_2_v2.md` (A2; MINOR 4, four arXiv numbers, one optional addition). Both: ACCEPT WITH FIXES, FATAL 0, MAJOR 0; both say that every proof is complete. Base: `main.tex` md5 b6c28e3c86f8e0e4302d645790259c76. All fixes are applied. "A1-k" is issue k in Section 7 of A1, "A2-k" is correction k in Section 3 of A2.

After its first version A2 was compared by its author with A1; it now contains a joint patch of the fixes of both audits (`code_audit2_v2/fixes_merged.diff`, 17 replacements). The merged text agrees with this patch except for three short phrases (items 1, 2 and 7).

### Required fixes

1. **Variance formula, credit (A1-1, A2-1).** Both credits are in Section 5.1.
   - Old: "The asymptotics (1.2) are due to Forrester and Honner […] For the disc the variance takes the following form, for which we give a direct proof. We have not found the explicit formula (5.1) and the second term of the expansion in the literature. Only the leading term is used below."
   - New: Prosen's formulas (29), (30) of 1996 (one integral over [0,1]; Var n(r) = σr + O(1/r), σ ≈ 0.36847); the value σ = c₁ by Forrester and Honner; the formula of Nazarov and Sodin for linear statistics as before; the formula of Kiro and Nishry (Section 2.1 of their paper, with their reference to Kahane), written out for F: Var n(r) = (1/2π)∫_{−π}^{π} 2r⁴(1−cos φ)/(e^{2r²(1−cos φ)}−1) dφ; the remark that its geometric series is (5.1); "We have not found the second term of the expansion in the literature. Only the leading term is used below."
   - Section 1.1, old: "by Forrester and Honner [FH99]. Large fluctuations of n(r) obey". New: "by Prosen [Pr96], with a numerical value of c₁, and by Forrester and Honner [FH99]. Large fluctuations of n(r) obey".
   - Checked at the merge: both formulas in the originals, and numerically for r = 1/2, 1, 2, 3; Prosen's integral, the integral over the circle and (5.1) agree to 13 digits.
   - The sentence of A2 "The formula (5.1) is another form of Prosen's" is not used, because the relation to the formula of Kiro and Nishry is a direct one.
2. **White noise, credit (A1-2, A2-3).** Old: "The representation of F by white noise, the splitting of F into independent parts by cutting the noise along lines, and Hölder's inequality iterated over a hierarchy of scales are due to Tsirelson". New: "The representation of F by white noise is well known; see [Ts08, Lemma 6.2] and the proof of [Ts19, Theorem 5.25]. The splitting of F into independent parts by cutting the noise along lines, and Hölder's inequality iterated over a hierarchy of scales, are due to Tsirelson". Both places were checked: he calls the fact well known in each of them.
3. **The claim of the answer (A1-3).** Old: "We answer it for all these α." New: "We prove that the limit exists for all these α, and we determine it. For α ≠ 1 the value is explicit. For α = 1 it is given by the rate function of a large deviation principle, for which we have a variational formula but no closed formula."
4. **Abstract (A1-4).** Old: "This function is the Legendre transform of the limiting cumulant generating function". New: "Up to a scaling by 2π, this function is the Legendre transform of the limiting cumulant generating function".
5. **Proof of Proposition 5.1 (A1-5, A2-2).** Old: "and n(x) ≤ n(2r) for x ≤ 2r, where n(2r) has finite moments by (4.3)". New: "and n(x) ≤ n(r+1) for x ≤ r+1, where n(r+1) has finite moments by (4.3)". (Text of A2; A1 has n(2r+1). Both are right for all r > 0, since (4.3) needs a radius of at least 1.)
6. **Theorem 1.3 of the survey (A1-6).** Old: "Nazarov and Sodin state (1.3) as Theorem 1.3 and write:". New: "Nazarov and Sodin state (1.3), for all α ≥ 1/2, as Theorem 1.3 and write:". Checked in arXiv:1003.4237.
7. **Winding number (A1-7, A2-4).** Added after Buckley and Feldheim: "and, under weaker assumptions, in Azaïs, Dalmao and León [ADL23]". Both audits write "more general processes"; the words here follow the abstract of the paper ("mild conditions", one coordinate may be non-differentiable, general dependence of the coordinates).
8. **Finite Ginibre ensemble (A1-7).** Added: "see also Lacroix-A-Chez-Toine et al. [LGC19] for the finite Ginibre ensemble".
9. **Bibliography.** New entries ADL23, KN21, LGC19, Pr96 (journal data compared with Crossref). arXiv numbers added for BDFZ20, NY25, ST04, ST05 (A2, "Cosmetic"; each number was opened).
10. **This file (A1, Section 6)** now begins with the line "Curated by Paata Ivanisvili".

### Optional addition of A2, Section 8: accepted

**Theorem 1.8.** (a) p is continuously differentiable; hence I and J are strictly convex, and every maximizer Q in Theorem 1.6(b) has mean flux p′(θ). (b) |p(θ) − T^{−1} log E e^{θν_T}| ≤ K(Θ)/T for |θ| ≤ Θ, and the same for Φ(T). Proof in the new Section 7.5 (Lemmas 7.5 and 7.6). Text: `code_audit2_v2/optional_differentiability.diff`, md5 0d2e5d08dbb102a5062d0b464f0459e8.

The proof was checked line by line at the merge. Points:
- Lemma 7.5: the estimate for one arc is contained in the proof of Lemma 2.5 with d in place of d_j, for every d ≥ 0; for j > D/2 the noise that is left out has distance at least j − 1/2, for j ≤ D/2 (then j ≤ D′) distance at least D/2; the points of all intervals are adjacent to the smaller strips, whose widths are at least 1.
- (7.7): the formula for the density; both bounds by Jensen's inequality.
- (7.8): the density of ϱ_m ⊗ ϱ_n against the product of four laws is at most G^{1/4} e^{Θ|Δ′|+Θ|Δ″|}, because m and n are smaller than m + n; the exponent of G is 1/4 + 1/4 = 1/2; the factor e^{C_Θ D} comes from Lemma 7.1(i).
- Lemma 7.6: Hölder's inequality with the weights 1/2 and 1/s_k, s_k = 4(k+1)², whose sum is 0.911 < 1; total exponent of G is (1/2)(1/2 + π²/24) = 0.456 ≤ 1/2; Σ x_k converges because 4^k beats 2^k and (k+1)^{16}; the induction gives γ ≤ C_4².
- Theorem 1.8(b): the passage from Φ(T) to ν_T uses two cuts, at 0 and at T; the infinite sum over k is treated by monotone convergence.
- Theorem 1.8(a): the exponential moments of U_T are bounded, so weak limits exist and the integrals converge; the atoms at x_1 and x_2 have mass at least e^{−2K} for every weak limit; the lower bound c_0 for the mass at λx_1 + (1−λ)x_2 does not depend on λ. No circularity: (4.4) and Lemmas 2.5 and 7.1 are proved without Theorem 1.8, and Theorem 1.6(b) is used only for the last sentence of (a).

Changes that go with it: the last sentence before Theorem 1.8; Section 1.5 (old: "nor whether p is differentiable. We do not expect the exponent 1/8 in Theorem 1.6(c) to be optimal."; new: "nor whether p is real-analytic. The exponent 1/8 in Theorem 1.6(c) is not optimal for bounded θ, by Theorem 1.8(b). The bound in Theorem 1.6(c) has the advantage that its dependence on θ is explicit."); one sentence in Section 4.1; "J is strictly convex" in the abstract.

Added at the merge, not in the audit: two sentences in Section 1.4 on the idea of the proof, and in Section 1.3 the credit "Theorem 1.8 follows a classical principle: a one-dimensional system has no phase transition if the interaction across a cut is bounded, uniformly in the size of the system; see Ruelle [Ru68] and Bricmont, Lebowitz and Pfister [BLP79]. Here this interaction is not bounded, but its exponential moments are (Lemma 7.6)." (Of these two papers the abstracts were read.)

No other theorem, proof or constant has changed; numbers of the old statements and formulas are the same.

md5: `main.tex` f87f6bcbdc9ac90c2f4c064bbad7a645, `main.pdf` 3196be85763530e6a80fdfb8b815e740 (25 pages). Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; the whole text was read once from beginning to end after the merge, and all pages were looked at. No git command that writes was run.
