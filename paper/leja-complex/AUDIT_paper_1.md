STATUS: IN PROGRESS (paper auditor 1; started 2026-12-07 20:40 UTC; last save 21:05 UTC).

# Paper audit 1 — `paper/leja-complex/main.tex` (md5 ec66bcd9bb0309b8a33145205486b6a7)

Author: Curated by Paata Ivanisvili. Role: paper auditor 1 of 2 (independent; `AUDIT_paper_2.md` not read).

Scratch: /tmp/la1 (build, downloaded sources) and `paper/leja-complex/code_audit1/` (independent checks).

## Duty 6 — build, PDF, metadata, names

- `main.tex` md5 is ec66bcd9bb0309b8a33145205486b6a7, as required.
- Three pdflatex passes on a copy in /tmp/la1/build: all exit 0. The log has no LaTeX or package warnings, no undefined references or
  citations, no "Rerun" request, and no overfull or underfull boxes.
- The rebuilt PDF has 15 pages and the same size (465273 bytes) as the committed `main.pdf`. A byte comparison shows that the two files
  differ only in `/CreationDate`, `/ModDate` and the trailer `/ID`; `pdftotext -layout` output is identical. So the committed PDF matches
  the source.
- `pdfinfo`: Title "Polynomial Lebesgue constants for Leja points on circles and discs via a Moebius transfer"; Author "Curated by Paata
  Ivanisvili"; Creator and Producer empty.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. It prints as "Curated by Paata Ivanisvili" on p. 1 and in the running
  heads; there is no affiliation, address or e-mail.
- The sentence "This work was done with Grok Bot and Cursor agents." is the last text before `\begin{thebibliography}` (under the
  unnumbered heading "Acknowledgments").
- A case-insensitive search of `main.tex`, the PDF text, `STATUS.md` and `code/` finds no other company, lab, product or agent names.
  `code/` and `STATUS.md` name the open-source libraries numpy and mpmath, which are not company products.

Verdict: PASS.

## Duty 5 — numerics

- Reran `code/checks.py` and `code/lebesgue_table.py` (single-threaded) in /tmp/la1/code. Both outputs are byte-identical to the
  committed `code/checks.txt` and `code/lebesgue_table.txt`. Run times are 2.1 s and 6.8 s, as stated in §8.
- Every number quoted in the paper that comes from these files was compared:
  - Table 1: all 56 entries agree with `lebesgue_table.txt`. The row "arc |θ| ≤ 3, Leja, x_0 near 1" is the script's "x0=mid" row; the
    three other arc rows are its "x0=end" rows.
  - §8, Theorem C: |Q(a)| ∈ [0.700, 7.549], so "[0.70, 7.55]" (and "between 0.7 and 7.6" in Remark 6.1) is correct. The inequality of
    Theorem C(ii) holds with a large margin in all nine cases.
  - §8, Möbius transfer: max log-error 5.36·10⁻¹³ (< 6·10⁻¹³); max of log I_τ(y) − log I_τ(φy) is 2.2·10⁻¹⁶.
  - Remark 7.10: log I_1 = 4.0209, 6.2468, 8.0038, 8.8822 at q − 1 = 88, 986, 6764, 17710; log I_1/log q ∈ [0.8958, 0.9080] for
    54 ≤ q − 1 ≤ 17710; the optimal compositions are the Zeckendorf digits in all listed cases; min_{N≤10⁵} P_N^{1/z(N)} = P_1.
  - Remark 7.9: min_{N≤21} P_N^{1/z(N)} = P_1 = 1.86406… in 50 digits.
  - Corollary 7.6: P_1 = 1.864064…, P_2 = 2.518315…, P_1² = 3.474737….
- Small inconsistency (not in the paper): the docstring of `code/checks.py` says "about 15 s"; the script runs in about 2 s, as the paper
  and `STATUS.md` say (optional O-item below).

Verdict: PASS (evidence only; nothing numerical is used in a proof).

## Duty 3 — citations against the sources

Sources were downloaded to /tmp/la1/src only. The writer had not read [CT], [TT], [To] or [Ra]; each statement attributed to them was
checked against the text where it could be obtained.

| Ref. | Source used | What the paper attributes to it | Result |
|---|---|---|---|
| [AN] | `data/src/P129` TeX and arXiv v1 PDF (19 pp.) | Theorem 2 (eq. (1.1) of the paper), Lemma 1 (R2), Lemma 2 (Key Lemma, D ≥ Δ > 0, constant 2/τ², κ = 9/8 + (2/λ)log(1/τ)), §3 (R1), §4, the universal bound τ⁻¹(2/τ)^{q−1}, "[3, pp. 562–563]" for uniformly perfect sets, Λ_n = O(n^{13/4}); the quote | All correct. The quote is verbatim, in "2. Main results", on p. 5 of v1. JAT 275 (2022) 105699 confirmed (Crossref). |
| [Po] | arXiv:2607.01836v2 TeX and .bbl | Lemma 1.1 (q ≥ 2, constant 2τ⁻², γ_τ = γ* + (2/λ)log(1/τ), γ* ≈ 0.6304), Remark 1.1 (log₂(3/2)), Theorem 1.1 (lower bound with the Widom factor, every τ-Leja sequence, every non-polar K ⊂ C), Theorem 1.2 (finite unions of intervals, γ_τ < 1), quote "requires significantly new ideas" | All correct; all uses are labelled as from an unrefereed preprint (F3 applied). |
| [Ha] | arXiv:2111.12974v1 TeX and PDF (37 pp.; v1 is the only version) | Remark 7.9: §§2.2, 2.3, 3; "(28)–(32)" for the decomposition and the shifts ε_i ∈ (−0.19, 0.3); "(49)" for the minorant P; "§3, proof of (54)" for ρ_H ≈ 1.13; Theorem 2(ii); N < 21 by computation | **Content correct, three equation numbers wrong** (see below). Theorem 2(ii) (= (7): min_N P_N(β) = P_1(β), 1 ≤ b ≤ 5), the notation φ = [0;1,1,…], F_1 = F_2 = 1, and "verify (31)–(33) for all n ≤ 7 and hence N < F_8 = 21 … assume n ≥ 8, N ≥ 22" are as stated. |
| [CT] | Acta Sci. Math. (Szeged) 70 (2004) 557–608, journal PDF (open at acta.hu) | Theorem 1.7 ends with "b) implies a) for any compact set E"; pp. 562–563 show that uniformly perfect sets satisfy b), using Pommerenke's capacity bound; issue "no. 3–4" | All correct (F2 applied). Theorem 1.7 is on p. 562; the discussion runs to p. 563 and uses [14] = Pommerenke, "Uniformly perfect sets and the Poincaré metric", Theorem 1 (cap(E ∩ D_r) ≥ c₁r). The proof of Theorem 1.7, (5.3), gives g(w) ≤ C r^κ for |w − z| = r, z ∈ E, which is the form used in Lemma 2.7. |
| [TT] | zbMATH review (Zbl 1193.41003); Andrievskii, arXiv:1612.00519, which restates [TT, Theorem 6.3] | subexponential growth for Leja points on [−1,1] and on compact sets with piecewise C² outer boundary | Correct ("outer boundary a finite union of C² or C^{1+α} arcs"; Theorem 6.3 is the case [−1,1]). IMA J. Numer. Anal. 30(2) 462–486 confirmed. |
| [To] | abstract (publisher record) and MTMT record | Λ_n^{1/n} → 1 for Leja and τ-Leja sequences on every compact set of positive capacity | Correct ("on a set of positive logarithmic capacity …; the same result is verified for the so-called τ-Leja points"). JAT 287 (2023) 105863 confirmed. Full text not obtained. |
| [Ra] | table of contents | standard facts in Chapters 2–5; regularity criterion in §4.2 | Consistent: Ch. 2–5 are Subharmonic functions, Potential theory, The Dirichlet problem, Capacity; §4.2 is "Criteria for regularity". Book text not obtained; the facts used are standard. |
| [CP] | zbMATH review (Zbl 1222.41003); restatement in [Ou] | Λ_k = O(k log k), Λ_{2^m−1} = 2^m − 1 | Correct. **But [CP] also proves a polynomial bound in a setting the novelty paragraph says was not covered** (see below). |
| [BCC] | zbMATH review; restatement in [Ou] | pseudo Leja sequences of Edrei growth M_n (M_n|w_n(a_n)| ≥ max_K|w_n|); structure of disc Leja sequences | Correct: τ-Leja = constant Edrei growth 1/τ; the structure statement matches [Ou, §1]. |
| [Ch13] | zbMATH review; [Ou]; abstract of [Ch15] | Λ_k ≤ 2k | Correct (indirectly: [Ou] and [Ch15] both state it). |
| [Ch15] | arXiv:1503.01731 TeX | Λ_k ≤ 3√(k(2^{σ₁(k)} − 1)) | Correct, with E_k = (e_0, …, e_{k−1}) (k points). ([Ou] restates it as √(3k(2^{s+1} − 1)); the paper follows [Ch15].) |
| [Ou] | arXiv:1607.02006 TeX; zbMATH review | Λ_k ≤ 2^{−p₀/2}k, 2^{p₀} the largest power of 2 dividing k; confirms Λ_k ≤ k of [CP] | Correct; [Ou] sums over k points, so the indexing agrees with Λ_n of the paper. JAT 213 (2017) 70–77 confirmed. |
| [Ir] | arXiv:1411.5527 TeX | sup_{j<k}‖L_{j,k}‖ ≤ πe^{3π} | Correct (Theorem 1.1 of [Ir]). The bibliography truncates the title (optional fix). |
| [BP], [Le], [Ze] | Crossref; zbMATH | bibliographic data | J. London Math. Soc. (2) 18 (1978), no. 3, 475–483 confirmed; [Le] confirmed via the zbMATH review of [Ou]. |

Findings.

1. **[Ha] equation numbers (required, R3).** In arXiv:2111.12974v1 the decomposition of P_N(φ) is the unnumbered display in §2.2,
   the explicit shifts are (19) and the bounds ε_i < 0.3 and ε_i > −0.19 are (20) and (21). The pseudo-concavity is (28); the
   minorant P is (29) (with P* in (30)), with its parameters fixed in Corollary 5 and the bound P_{q_k}(β, ε) ≥ min{P(a), P(b)} in the
   unnumbered display after (29). The value min{P(−0.19), P(0.3)} ≈ 1.13 appears in §3 in the proof of (32). In v1, (49) is an
   estimate for 2|sin π(ℓβ + (−β)^{n+2})| in §4 (case b = 5) and (54) is a bound for ε̃_{2,0} in §4. So "(28)–(32)", "(49)" and
   "proof of (54)" are wrong for the version the bibliography names. The mathematical content of Remark 7.9 is right. `STATUS.md`
   (table row "Remark 7.9", item 11 and the sources list) repeats the wrong numbers and says they were "re-checked against the arXiv
   v1 text"; it also cites "definition (27), shifts (31)–(32)", which are not the right places either.
2. **[CP] and the novelty paragraph (required, R4).** According to the zbMATH review, [CP] also proves that if ∂K is an
   Alper-smooth Jordan curve and φ maps the exterior of the disc conformally onto the exterior of K, then the Lebesgue constants of
   φ(E_k), the images of a disc Leja sequence, grow at most polynomially. These are interpolation sequences of Leja type on sets that
   are neither real nor the disc. The sentence "polynomial bounds for Lebesgue constants of Leja-type sequences were known only on
   subsets of the real line [AN,Po] and for Leja sequences (τ = 1) of the closed unit disc started on the unit circle
   [CP,Ch13,Ch15,Ou]" is therefore too broad. Replacing "Leja-type sequences" by "Leja and τ-Leja sequences" and mentioning the [CP]
   result fixes it. The list of new results is not affected: arcs, finite unions of arcs and uniformly perfect proper subsets of
   circles are not bounded by Jordan curves, and for K = T or the closed disc the map φ is the identity, so the [CP] result concerns
   Leja sequences (τ = 1) started on T, which the paper already lists as known.
3. **[AN] bibliography note (optional, O2).** The bibitem says "Page and line references are to arXiv version 1", but the paper gives
   no line references.
4. **[Ir] title (optional, O3).** The arXiv title is "A uniform bound for the Lagrange polynomials of Leja points for the unit disk
   and applications in multivariate Lagrange interpolation" (title of the TeX source); the bibitem omits the second half.

Verdict: PASS WITH FIXES (R3, R4).

(Duties 1, 2, 4 and 7 follow.)
