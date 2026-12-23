Curated by Paata Ivanisvili

# Paper audit 1 of version 3 of `paper/gradient-curve-tail`

Final version, 22 December 2026.

* Audited file: `main.tex`, md5 `d6537d533ce24d67ba5a1feead8220f8`, the same at the start and at the end of the audit; 25 pages; `main.pdf` md5 `7f2428cacfe07baa4300817b4c5b7974`.
* Problem N064: Nazarov, Sodin, Volberg, GAFA 17 (2007), Question 12.2, order of decay of P{ℓ_z > R}.
* Replacement texts: `code_audit1_v3/fixes.diff` (tested). The report of the other auditor was not opened.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 5.** All theorems, propositions, lemmas and the corollary are correct as stated, and their proofs in this text are complete. The five minor issues concern a remark, a sentence of the abstract, a missing credit, a version number and one phrase.

## 1. Statements: what was checked before, and the result of this audit

"Before" counts independent checks of the statement and its proof before this audit. I read all proofs line by line, Sections 2 to 5 twice.

| Statement | Before | Proof in this text |
|---|---|---|
| Theorem 1.1, lower inequality, and Theorem 1.2 (Section 5) | twice (two paper audits of version 2) | complete and correct |
| Theorem 1.1, upper inequality | statement: twice (two different proofs, each with a hostile audit and a cross-check). Text of Section 4: not at all | complete and correct |
| Corollary 1.3 | on the problem sheet, follows from 1.1 | complete and correct |
| Theorem 1.4, Proposition 1.5 (Lemmas 2.2, 3.1, 3.2) | twice (two paper audits) | complete and correct |
| Proposition 1.6, 5·10⁴R³e^{−4R}, with Lemma 3.3 | not at all | complete and correct |
| Lemma 4.1 (strip; constants 16, 32, 96) | other constants: twice | complete and correct |
| Lemmas 4.2, 4.3 (rational approximation, energy) | in substance twice | complete and correct |
| Lemma 4.4 (counting of discs), Lemma 4.5 (crude bound) | new form: not at all | complete and correct |
| Vitali families (4.12), Section 4.5 (measure μ, neighbourhood E*) | new form: not at all | complete and correct |
| Lemmas 4.6, 4.7, 4.8 (typical points, Fatou, local maxima) | in substance twice | complete and correct |
| Proposition 4.9 (packing inequality) | in substance twice | complete and correct |
| Lemma 4.10, Proposition 4.11 (cost of depth) | in substance twice; this form for arcs: not at all | complete and correct |
| Remark after Proposition 4.9 (optimality of √(log R)) | not at all | **true only for more general K, see M1** |
| Remark 4.12 (sketch of the other proof), Remark 5.12 (heuristics) | – | correct as a sketch, resp. as heuristics |

**Comparison with the sources.** Section 4 follows `targets/gradient-curve-tail-3/exact_order_B.md` (md5 451f73d581b0ae6a60275b39f67a4652). The required fixes W1 (corner of the path inside the disc), W3 and W4 are in the text; W2 and W5 are not needed in this form. Remark 4.12 agrees with `constructor_A_sharp.md`. A comparison by program with version 2.1 (md5 5d03a52ef1cda1dde27bce5a13a30aba) shows that Section 5 differs from the audited text only in the heading, cross-references, one added sentence in Section 5.2 (correct), one removed remark and the last remark. Sections 2 and 3 differ only by Lemma 2.1 (moved), a direct argument for ℓ_z < ∞ (correct), Lemma 3.3 and the proof of Proposition 1.6.

**Claims against the sheet.** Theorems 1.1, 1.2 and Corollary 1.3 are the theorem of the sheet. Proposition 1.6 is not on the sheet; it is proved in the paper and implies item (ii) of the sheet, since 5·10⁴R³ ≤ 1.5·10⁶R⁴ for R ≥ 1. Nothing else goes beyond the sheet.

## 2. Notes on the proof check of the new text

* *Lemma 3.3.* Lemma 3.2 with g = 1{|G(0)| ≤ e^{−s}} gives P{τ_0>u, U(Z_0(u))≤−s} ≤ e^{−2u−2s}; integration over u ≥ t and Markov's inequality give (3.3) because the interval has length min(τ_0−t, ϑ_s). The sum is 7.537… ≤ 8.
* *Proposition 1.6.* The least k with λ_k ≤ 1 exists; for k ≥ 1 both cases of t = r²/(M+k)−1 give the factor 8e⁴. The number of u_k ≤ 2r is at most 2r+1−M, the other terms have sum at most 2.55e^{−r} < 1, so the sum is at most 2R−M. 16e⁸+e⁴ = 47749.9. On [1,2] the right side is at least 134.
* *Section 4.1.* The levels up to 3 log R suffice because 3 log 2 = 2.079 > 2. The part above −K has length at most R/√32.
* *Lemma 4.1.* One of the two corners is in the disc. The path gives y′−y ≤ 3δ/A, then |p−p′| ≤ √10 δ/A and 5√10 = 15.8 ≤ 16. In (b) the case δ > Aϱ gives 14ϱ.
* *Lemma 4.4.* If the energy near p is small, there is a circle of radius between 4ϱ and 8ϱ on which ψ_m oscillates by at most η_1. The cases u(p) ≥ −m_0 and u(p) < −m_0 both lead to (4.10) on a disc of radius min(2ϱ, r/16), a contradiction. Level m = 0 suffices for (b). The case of constant h_q′ is covered.
* *Lemma 4.5.* The number of dyadic gradient values on D(p_i,ϱ_i/3) is at most C(log R+log(r/ϱ_i)); the sum over dyadic radii converges.
* *Section 4.6.* The complement of S has measure at most ℓ_j/32; (4.19) holds; δ/a ≤ C2^j(1+j)⁴. In Lemma 4.6, 0.09 ≥ 1/12, 624·2·16 = 19968 ≤ 2·10⁴ < 2.25·10⁴.
* *Lemma 4.8.* On D(p,ϱ), ∂_yyU_q lies in [−2.234,−1.807]. The constants are chosen without circularity: c_1 does not depend on C_1 ≥ 1 or C_2; then C_2, then C_1. On the sides x = x_1, x_2 the perturbed potential is less than U_q(p), at (x_0,g(x_0)) it exceeds U_q(p)+0.8ε. The local maxima are nondegenerate by the choice of β, and all of them are counted in the whole plane by Lemma 4.7.
* *Proposition 4.11.* Green potential: log 15 = 2.708 < 2.71, minimum 0.5798 > 0.57, 0.57/2.71 = 0.210 ≥ 1/5; 1/5−19/400 = 0.1525 leaves enough room for log R and log ϱ. Case 1: 576 classes, 64^{m_0} connected sets. Case 2: 9e² = 66.5 < 67, Blaschke factors at most 0.249 < 1/e; the union bound over finite configurations converges.
* *Section 4.10.* In both ranges of j the product S_j·min(K_j,S_j) is at least cR^{3/2}(log R)^{1/4}; min_j 2^j(1+j)^{−4} = 0.0247.

All these constants were recomputed by an independent script, `code_audit1_v3/check_sections_3_4.py` (output in the `.txt` file, no failure). It also compares the exact covariances in Lemma 4.10 with the bound e^{−|d|²/4}.

## 3. Issues

### M1 (MINOR). Remark after Proposition 4.9: optimality of the factor √(log R)

Proposition 4.9 is stated for the fixed K of (4.1). For this K a better factor would not contradict Theorem 1.2, because the bound e^{−2T} for the travel time stays of order exp(−R^{3/2}(log R)^{1/4}/32). The argument of the remark uses the inequality for the smaller level K = (R/(ψ√(log R)))^{1/2}. I checked that the proof of Proposition 4.9 works, with the same constants, for all K between R^{1/2}/log R and R^{1/2} and T = R²/(64K). With this addition the remark is correct. A sentence of Section 1.3 refers to it.

Old:

    The proposition uses no information on the position of the zeros. The factor $\sqrt{\log R}$ cannot be replaced by $\psi(R)\sqrt{\log R}$ with $\psi(R)\to\infty$: we may assume that $\psi(R)\le\log R$, and with such an inequality for $K=(R/(\psi(R)\sqrt{\log R}))^{1/2}$ in \eqref{eq:K}, the proof in Section~\ref{sec:end} would give an upper bound for $\P\{\ell_0>R\}$ that contradicts Theorem~\ref{thm:lower}.

New:

    The proposition uses no information on the position of the zeros. Its proof works, with $T=R^2/(64K)$ as before, for every $K$ with $R^{1/2}/\log R\le K\le R^{1/2}$ in \eqref{eq:K}. In this generality the factor $\sqrt{\log R}$ cannot be replaced by $\psi(R)\sqrt{\log R}$ with $\psi(R)\to\infty$: we may assume that $1\le\psi(R)\le\log R$, and with such an inequality for $K=(R/(\psi(R)\sqrt{\log R}))^{1/2}$ the proof in Section~\ref{sec:end} would give $\P\{\ell_0>R\}\le\exp(-c\,\psi(R)^{1/2}R^{3/2}(\log R)^{1/4})$ for large $R$, which contradicts Theorem~\ref{thm:lower}.

Old (Section 1.3):

    it uses that $U$ is almost critical along the arc, and by Theorem~\ref{thm:lower} its dependence on $\log R$ cannot be improved.

New:

    it uses that $U$ is almost critical along the arc, and by Theorem~\ref{thm:lower} its dependence on $\log R$ is optimal in the sense explained after its proof.

### M2 (MINOR). Abstract: the description of the arc holds only in the main case

"Unless the travel time is unusually large" the curve has a long arc with U ≤ −K, but if this arc is at very deep levels (2^j > (log R)^{10}), |∇U| need not be small on it, and the paper then uses only the crude bound (4.16). For 2^j between 1 and (log R)^{10} the length is comparable to R only up to the factor (1+j)².

Old:

    a gradient curve of length $R$ has an arc of length comparable to $R$ on which $U$ is very negative and $|\nabla U|$ is mostly at most a negative power of $R$. We show that the area of the $C\sqrt{\log R}$-neighbourhood of this arc plus the number of zeros in it is at least of order $R\sqrt{\log R}$.

New:

    a gradient curve of length $R$ has a long arc on which $U$ is very negative. In the main case the length of this arc is comparable to $R$ and $|\nabla U|$ is at most a negative power of $R$ on most of it, and we show that the area of the $C\sqrt{\log R}$-neighbourhood of the arc plus the number of zeros in this neighbourhood is at least of order $R\sqrt{\log R}$.

### M3 (MINOR). Credit for the cost of depth (Section 4.9)

The first half of the proof of Proposition 4.11 uses the tools of the proof of [NSV07, Theorem 4.3]: a harmonic measure estimate makes f small in the discs that a deep curve crosses, Cauchy's inequalities pass to the Taylor coefficients, and coefficients at distant centres are almost independent ([NSV07, Lemma 3.1, Theorem 3.2]; Lemma 4.10 is a variant). The paper cites Theorem 4.3 only for its statement. New is the treatment of clusters of zeros.

Old (Section 1.3):

    so here an estimate in terms of the length is needed; this is the packing inequality (Proposition~\ref{prop:packing}).

New:

    so here an estimate in terms of the length is needed; this is the packing inequality (Proposition~\ref{prop:packing}). The probability of a deep arc is then estimated (Proposition~\ref{prop:cost}) with the tools of the proof of \cite[Theorem~4.3]{NSV07}: a harmonic measure estimate shows that $f$ is small in the discs that the arc crosses, and Taylor coefficients of $f$ at distant centres are almost independent \cite[Lemma~3.1 and Theorem~3.2]{NSV07}. In addition we have to take clusters of zeros into account.

Old (Section 4.9):

    The following lemma controls Taylor coefficients at several centres.

New:

    The following lemma controls Taylor coefficients at several centres; compare \cite[Lemma~3.1 and Theorem~3.2]{NSV07}.

### M4 (MINOR). Version of [KN06]

Proposition 1 and Theorem 1 of [KN06] are cited by number, but [KN06] is missing in the list of arXiv versions in Section 1.5.

Old:

    in \cite{NSV07}, \cite{CPPR10a}, \cite{CPPR10b} and \cite{HPZ21} refer to the arXiv versions math/0510654v3, math/0611886v2, 0903.4647v1 and 1704.08238v2.

New:

    in \cite{NSV07}, \cite{CPPR10a}, \cite{CPPR10b}, \cite{HPZ21} and \cite{KN06} refer to the arXiv versions math/0510654v3, math/0611886v2, 0903.4647v1, 1704.08238v2 and math/0401188v2.

### M5 (MINOR). House style of the novelty statement

Old:

    Theorem~\ref{thm:main} is new as far as we know: we found

New:

    Theorem~\ref{thm:main} is new as far as we can tell: we found

### Remarks, no change necessary

* In the proof of Lemma 4.8 the letter M is the constant C_2(1+j), and in Step 5 also the matrix M(·) of Section 4.2. The meaning is clear from the argument; M_j for the constant would avoid it.
* `code/` still contains scripts and outputs of version 2 (`sim_flow`, `check_grid`, `check_constants`) that this version does not use. They should not accompany the paper.

## 4. Script

`code/check_spiral.py` (md5 19c33769c481be406ff7da8917cd35f6) was run again in a separate folder: 2 min 10 s, output identical to `code/check_spiral.txt` (md5 4e6ac54a94c40adfbc6bb1c9173ab24a). Its numbers of lemmas, sections and equations are those of version 3. The table in Section 5.2, the value 25.435 at R = 5·10¹¹ and the other numbers quoted in Section 5 agree with the output. It covers Section 5 only, as the paper says.

## 5. Sources, credits, novelty

Opened and compared with the paper:

* [NSV07], arXiv v3: the quotation of Section 12.2 is complete and exact, pages 49–50 (printed numbers); Theorems 1.2–1.5 and 4.3, Lemmas 2.4–2.6, 7.2, 9.3, 9.5, Proposition 8.2, Sections 8.1 and 9.2 (function zⁿe^{zR^{δ−1}−R^δ}/√n!, n = R², δ = 2/5) say what the paper uses.
* [KN06], arXiv v2: Proposition 1 (at most 2n−2 points with |r′| ≤ 1), Theorem 1 (5n−5); the method is credited there to [KS03], as in the paper. Lemma 4.7 has a complete proof from Fatou's theorem.
* [HPZ21], arXiv v2: (1.8), Proposition 6 (√π/4), Lemma 12. [CPPR10a], arXiv v2, Section 4. [CPPR10b], arXiv v1, Lemmas 4.1, 4.2. All as cited.
* [NS10], arXiv:1003.4237: Section 2.2 describes the basins and the results of [NSV07]; the length of the gradient curve does not occur. The paper says this correctly.
* The companion paper [Iva] (`paper/gef-basins`): title, Sections 2.1, 2.3, 6.1, 6.2, (N2), Lemmas 2.1(b), 2.2, 6.1(c), 6.2, Propositions 4.1, 6.3 have these numbers and contents. The title of [Iva2] is correct.
* Volumes, issues and pages of [CPPR10a], [CPPR10b], [DK21], [HPZ21], [KN06], [KS03], [ST04] agree with the registry of DOIs. Not opened: the books [CG93], [HKPV09], [Mat95], [Mil06], [Ran95]; the theorems quoted from them are standard and are used correctly.

*Search for earlier work* (web, and arXiv listings for "gravitational allocation", "Gaussian entire function" with "gradient", "random zeroes" with "gradient flow"): no result on the length of the gradient curves. The novelty statements are justified. No citation is undefined or unused.

## 6. House style and build

Author line and pdfauthor are as prescribed; one unnumbered Acknowledgments subsection with exactly the prescribed sentence; no other names, no companies, no e-mail addresses, no internal jargon. The text compiles without warnings, and the PDF has the same text as the committed one.

`fixes.diff`: every old text occurs exactly once in `main.tex`; `patch -p1` applies it without offsets; the result compiles in three runs without warnings, without overfull or underfull boxes, 25 pages.
