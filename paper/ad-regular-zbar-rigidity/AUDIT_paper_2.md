Curated by Paata Ivanisvili

# Paper audit 2: paper/ad-regular-zbar-rigidity/main.tex (version 0.9)

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 1 (issue 1, Section 9.7, Step 5; the statement is true, a short argument was missing, replacement text below). Cosmetic: 1. Optional improvements: 4.
Object: main.tex, md5 353c3a8be2f068a6774946d8cd5373af (read in EX/integration/n053/paper/ad-regular-zbar-rigidity/, because the commit was not on the remote at the start). The report of auditor 1 was not opened.
Started: Tuesday 29 December 2026, 11:08 PM PT. Finished: Tuesday 29 December 2026, 11:32 PM PT.

## A. Table of statements

| Statement | Result | What I checked |
|---|---|---|
| (1.2)-(1.4), Definition 1.3, coefficients of t, t², t³ | VALID | recomputed; ∂̄K = −∂(1/z), no point mass (∮K dz = 0 by the angle) |
| Proof of Theorem 1.1 from 1.4-1.6; Corollary 1.7 | VALID | logic only; depends on the three theorems |
| Corollary 1.2 | VALID | mean value argument recomputed (8/ε); K odd gives T*1 = −T1 and weak boundedness |
| Section 1.3: Re K = 4k_{−3/4}; −xy²/\|z\|⁴ is t = −1; three lines at 60° are reflectionless | VALID | recomputed |
| (2.1)-(2.6) | VALID | constants recomputed |
| 2.2 uniqueness, rescaling; Lemma 2.1 (line, poles) | VALID | recomputed for L = ℝ and for a general direction |
| Lemma 2.2 (bound for u) | VALID | sign and constants recomputed |
| Lemma 2.3 (limits, also finite order; D3) | VALID | C_0 is kept; γ_1..γ_{M−1} are exactly the numbers in the coefficients up to t^{M+1}; convergence of λ'_k from the coefficient of t² |
| 2.5: closed forms, g, law (2.12) | VALID | recomputed |
| Lemmas 3.1-3.6 | VALID | 3.1: density and tangents, two blow-ups; 3.2: hexagons, E ∩ ∂F = ∅; 3.3: D_b'(0) = 2πiν(D), characteristic; flat length: coarea inequality and connected complement; the others line by line |
| Lemmas 4.1-4.5 | VALID | generic φ; equicontinuity by Hausdorff limits; Radó; 4.5 by contradiction with uniform convergence near a compact set |
| Section 5.1, (5.1)-(5.4) | VALID | order of the choices (1)-(5); ∂P ∩ E = ∅; p may be large on ∂H, and only max_b p is used |
| Lemmas 5.1-5.3 | VALID | finiteness through Lemma 3.5; ω̃ locally constant |
| Lemma 6.1 (Y compact, ω̃ locally constant on Y) | VALID | also at the points of E |
| 6.3, (6.4), (6.5) | VALID | winding numbers of b' about all points of E, also outside the parallelogram |
| Lemma 6.2 (n = ω(e^{i+1}) − ω(e^i)) | VALID | orientation derived by hand, agrees with Figure 3 |
| Lemma 6.3 (main term) | VALID | arcs, windows, sign of the valley integrals |
| 7.1, (7.2), (7.3) | VALID | exponents of y^{m/m_j}; both functions vanish together |
| Proposition 7.1 (sign at infinity) | VALID | each term with n ≠ 0 is negative; needs that all ends lie in E ∩ P̃ (Lemma 5.1(b)); real-analytic continuation to (0,∞) |
| Lemma 7.3, Proposition 7.4 (γ is a polynomial) | VALID | Watson's lemma; Phragmén-Lindelöf in sectors of opening < π |
| Lemma 8.1 (almost every direction; D2) | VALID | Jacobian m\|ℓ'\|²x, injectivity by lifting backwards, measurability of Θ_N, null sets under θ ↦ −mθ |
| Lemma 8.2 (D1) | VALID | κ ≥ d + 1/m, so a_l = 0 for l ≤ dm; boundary terms vanish exactly for k ≤ d; d = 0 included |
| (9.1)-(9.3), Lemma 9.1 | VALID | γ converges because P_φ(t)/t ≠ 0 at 0 |
| 9.2, Lemma 9.2 (cubes, small boundary) | VALID | iteration recomputed; (D1)-(D3) see the list of sources |
| Lemma 9.3 (tame circles) | VALID | mean of the odd kernel is 0; Azuma exponent; measure count 0.4 − 0.05 − 0.05 ≥ 0.3 |
| Lemma 9.4 (γ meromorphic) | VALID | Fubini by (T2); n arbitrary |
| 9.5, (9.7), (9.8) | VALID | 4nκ = 1/8, Hölder 3/4 + 1/4 |
| Proposition 9.5 (moments at a pole) | VALID | dϖ = 0; σ^{3/2−1/4−1} = σ^{1/4}; continuation in τ from −N to 0 inside \|τ\| < \|N\|+1; 2n > 2\|N\|+1 |
| 9.7, Steps 1-4 (D4) | VALID | Cauchy formula through W and the cells; signs of ∂_x q, ∂_y q; [uC] − ½[C²] = ½(u₊+u₋)[C]; both logarithms recomputed |
| 9.7, Step 5 (D4) | VALID WITH FIX | issue 1 |
| (10.1)-(10.6), Lemma 10.1 | VALID | κ(w)(w − j w̄) = 1; partial fractions; exterior sums, all four parts |
| (10.7)-(10.9), Lemma 10.2 | VALID | (10.7) checked term by term; induction with the weights L(S)^p; the case h ≤ d(P)/2 or h ≤ d(P')/2 or neither |
| Lemma 10.3 | VALID | f_m has weight m, so q = m |
| Lemma 10.4 (drift) | VALID | j-part linear in β with at least one α; G² + 4GΣ⟨\|d_i\|⟩; exponent 1 − 2^{−m'} ≤ 1 − 2^{1−m} |
| Lemma 10.5 (Menger curvature, p_K) | VALID | algebra redone: p_K = \|σ_1\|² − 2 = −1 − 8 cos cos cos for circumradius 1; bounds −2 and +3 |
| Lemma 10.6 | VALID | the diagonal terms of \|u\|² have the right sign |
| Lemma 10.7 (D6), Corollary 10.8 | VALID | all six steps; b counts also l < k and l > n − n_1; ε_0 depends only on C_0, C_1, not on M |
| Lemma 10.9 (compactness) | VALID | Claims 1 and 2; f_h(0), g_h(0) bounded; order M means the coefficients up to t^{M+1} on both sides; the constant in u does not depend on r_0 |
| Lemma 10.10 | VALID | I_{m+1}(β) ≤ A I_m(β+p−1), β < 1/2 at the end |
| Lemma 10.11 | VALID | ℒκ = πδ, ℒ(f+jg) = 0, partial fractions (10.9) |
| Proposition 10.12, Step 1 | VALID | read twice; J may be increased in Lemma 10.9; counting (i)-(iii); x lies in the ancestor of generation i' − 2J; the supremum over all R of generation k (all τ) closes the estimate and is finite before it is absorbed |
| Proposition 10.12, Step 2 (D5) | VALID | see optional improvement 1 |
| Proof of Theorem 1.4 | VALID | bounds for γ_m^{(M)} from Q_φ = tγP_φ modulo t^{M+2}; 𝒲(μ) is closed under weak limits |
| (8.4)-(8.6), end of the proof of Theorem 1.6 | VALID | half turn, conj(R) from the real n_j^i, averages over [X,2X], integration by parts |

Second reading by the same auditor, with all formulas redone from the start: Sections 2-10 complete. No further defect. All passages D1-D6 of STATUS.md were read twice; D7 is a remark that is not used, D8 is notation.

## B. Issues

**1. Minor. Section 9.7, Step 5 (line 1086-1087 of main.tex).** "By the translation invariance of ν, ∂_x u = ∂_x C = 0 on the strip" is not justified: by (2.6) invariance of ν gives only C(z+h) = C(z)+a(h), u(z+h) = u(z)+b(h) with constants, and it must be shown that they vanish. The statement is true, because there are only finitely many lines. Replace the first five sentences of Step 5 (from "Now $E$ is a locally finite union" to "$u$ is constant on the strip.") by:

```latex
Now $E$ is a union of horizontal lines, and $\nu$ is a constant multiple of length on each of them, with a density of at least $1/(2C_0)$ by \eqref{eq:AD}. If $k$ of these lines meet $B(0,R)$, then each of them has a chord of length at least $2\sqrt3\,R$ in $B(0,2R)$, so $k\sqrt3\,R/C_0\le\nu(B(0,2R))\le4C_0R$ by \eqref{eq:up}. Hence there are only finitely many lines. By the proof of Lemma~\ref{l:line} and \eqref{eq:resc}, the functions in \eqref{eq:Cu} for a multiple of length on one horizontal line are constant on each side of this line. So $C$ and $u$ are constant on every component of $X$. Suppose that there is more than one line. Let $L_1$ and $L_2$ be two neighbouring lines, $L_1$ below $L_2$, with densities $D_1,D_2>0$. Then $u$ is constant on the strip between them.
```

**2. Cosmetic. Section 10.6, Claim 1 and Claim 2 (lines 1454-1481).** The letter ψ has two meanings in one proof: ψ(P) = φ(z_P) − φ(z_{Q'}) in Claim 1 and ψ = φ e^{t(f+jg)} in Claim 2. In line 1454 replace `$\phi(z_P)=\phi(z_{Q'})+\psi(P)$` by `$\phi(z_P)=\phi(z_{Q'})+\phi_1(P)$`, and in lines 1460-1464 replace every `\psi` by `\phi_1`.

## C. Quoted results

Opened (arXiv versions) and compared with the text:

| Source | Used for | Result |
|---|---|---|
| Jaye-Nazarov, arXiv:1307.3678 | the two quotations, Theorem 1.1, principal values, condition \|T_μ1\| bounded | verbatim; statements correct |
| Hytönen-Kairema, arXiv:1012.1985, Theorems 2.2 and 4.1 | (D1)-(D3) | 96·A_0^6·δ ≤ 1 holds for the metric constant 1 and δ = 1/100; the centre lies in the cube; (D3) is Remark 4.13 there (even with s_{k+1} in place of s_{k+2}) |
| Jaye-Nazarov II, arXiv:1507.08329, Proposition 3.1 | Section 1.3 | correct (Carleson family of non-LCV cubes = the criterion of David and Semmes) |
| Jaye-Merchán, arXiv:2103.01155 | Theorem 1.1 there; description of Huovinen's thesis (positive lower density, all odd k) | correct |
| Chunaev, arXiv:1601.07319; Chunaev-Mateu-Tolsa, arXiv:1607.07663 (Theorem 1), arXiv:1803.02854 (Corollary 2) | t < −√2 or t > −t_0, AD-regular case | correct, exactly Corollary 2 of the third paper; t = −√2 is excluded there, as in Section 11 |
| Mateu-Prat, arXiv:1912.11257 | Section 11, item 4 | correct (degree 2k+1 ≥ 3, kernel P(x)/\|x\|^{2k+d}) |

Not opened (books and older papers); statements compared with my knowledge and with reviews or lecture notes: Mattila-Melnikov-Verdera (review and a workshop summary: closed E, r/M ≤ length(E ∩ B(z,r)) ≤ Mr for 0 < r < diam E, truncated integrals; bounded on L² iff E lies in an AD-regular curve; this is the form used in 10.7), David-Journé, Christ (table of contents: Chapter VI is on spaces of homogeneous type), David 1984, David-Semmes, Melnikov 1995, Huovinen 1997 and 2001, Falconer Section 3.2, Mattila Theorems 6.2 and 18.1, Nadler Theorem 5.4, Rudin Theorems 12.14 and 13.5. I know no difference between these statements and the way they are used.

## D. Formal points and the sheet

- First page and pdfauthor "Curated by Paata Ivanisvili"; acknowledgments sentence exactly as prescribed; no other names of products or companies, no e-mail address. No undefined or duplicate label, every \cite has an entry, every entry is cited, no "??" in main.pdf (32 pages). I could not recompile (no TeX on this machine).
- Numbering of the statements in this report is that of main.pdf.
- Sheet EX/integration/n053/problems/N053-.../problem.tex (md5 f1032fd13721c7aed911235954509bf5, 15 pages): read are all parts that SHEET_READY.txt lists as new, and Theorems A-J (statements and main ideas). Main theorem, Corollary K, Theorems Y and Z agree with Theorem 1.1, Corollary 1.2, Theorem 1.6, Corollary 1.7. Formula in step 8 and the remark on the area measure of a disc (γ = 0) recomputed: correct. No undefined references. Before publication: delete the comment block CHECKS and replace "paper audit pending".

## E. Optional improvements

1. **10.7, Step 2.** Say where the T(1) theorem is stated for this setting and why the theorem of [MMV] applies to μ. Possible text: "The sharp truncations differ from smooth ones by at most a constant times the maximal function of $\mu$. Therefore \eqref{eq:T1} and the $T(1)$ theorem on spaces of homogeneous type \cite[Chapter~VI]{Ch} (see \cite{DJ} for $\mathbb R^n$) imply that ... By \eqref{eq:AD}, $\mu$ is comparable with length on $E$. So the theorem of Mattila, Melnikov and Verdera \cite{MMV} can be applied, and $\mu$ is uniformly rectifiable."
2. **9.2.** For (D3) cite "\cite[Remark~4.13]{HK}" (number of the arXiv version) instead of "see the proof of the second theorem".
3. **Section 11, item 5.** The question has a cheap partial answer by the method of the paper, and it should be said that M is to be independent of C_0. Possible addition: "Here $M$ should not depend on $C_0$. For given $C_0$ and $\eps>0$ there is an $M$ such that, for every such measure with the constant $C_0$, the set $\supp\nu\cap B(x,r)$ lies in the $\eps r$-neighbourhood of a line, for all $x\in\supp\nu$ and $r>0$: otherwise one could pass to a limit as in the proof of Theorem~\ref{t:F} and would obtain a contradiction to Corollary~\ref{c:class}." (The proof is complete as it stands, because \eqref{eq:cd} up to the order M is invariant under \eqref{eq:resc} with the same numbers γ_m.)
4. **Section 1.3.** For the summary "t < −√2 or t > −t_0" cite "\cite[Corollary~2]{CMT2}".

## F. Closing paragraphs

**(1) Does the theorem answer the question?** Yes. Jaye and Nazarov ask for an AD-regular measure on an unrectifiable set for which T_μ(1) is bounded off the support. Corollary 1.2 excludes such a measure in exactly this form, for "not rectifiable" and for "purely unrectifiable"; Theorem 1.1 does the same for boundedness on L²(μ) and gives uniform rectifiability. The finiteness of μ in Corollary 1.2 is part of the definitions in the source. Still open, and said so in the paper: the real part 4k_{-3/4} and the other k_t between −√2 and −t_0, the kernels conj(z)^m/z^{m+1} with m ≥ 2, weaker lower bounds for the density, higher dimensions, explicit constants, and the number of laws that are needed.

**(2) Novelty and credit.** Short search on 29 December 2026 (three web searches and the papers opened in part C; I did not go through the list of all papers that cite the source): no AD-regular example and no rectifiability theorem for conj(z)/z² without extra hypotheses. Nearest results: Jaye-Merchán 2022 (principal values, or boundedness together with flatness at small scales), Chousionis-Mateu-Prat-Tolsa 2012 and Chunaev-Mateu-Tolsa (real kernels k_t only), Hoffman-Jaye, arXiv:2510.26934 (all kernels together, other geometries). The paper gives the credit for the limit method, the curvature method, the reduction to 1/z and the direction "if" correctly. The laws of all orders, the function γ and the sign argument of Proposition 7.1 I have not found elsewhere.
