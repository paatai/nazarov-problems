# Revisions of `main.tex` in response to AUDIT_paper_1.md and AUDIT_paper_2.md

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
