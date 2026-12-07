# Revisions — paper/dirichlet-convex

Response to `AUDIT_paper_1.md` (items A1-R1–R4, A1-O1–O8) and `AUDIT_paper_2.md` (items A2-R1–R2, A2-O1–O7). Both reports: PASS WITH
MINOR REVISIONS.

- "Old" line numbers refer to the audited `main.tex` (md5 36407df22aa9c1a7f324f26256a20af2, 802 lines; the version in commit 3d9856b).
  "New" line numbers refer to the revised `main.tex` (md5 000ea833fd9f7934056fb1c0faf75301, 816 lines).
- Audit 1's line numbers agree with the old file. Audit 2 cites the credits paragraph as line 185 and the proofs of Corollaries 1.4 and 1.5 as
  lines 474 and 476. In the old file these are lines 184, 475 and 477.
- Commits made by other tasks in the shared working tree swept intermediate states of these files into the history (commits 0a20013 to
  c58d43a). The final `main.tex`, `main.pdf`, `STATUS.md` and `code/` first appear together in commit 8ec4181. The reviser ran no git write
  command. Please diff against commit 3d9856b (the audited version), or check the md5s at the end.

## Required changes

- **A1-R1 (old line 681, new line 685).** Applied verbatim. The window [0.0864, 0.434] is now attributed to the lim inf and lim sup of
  ρ(t,1)/log t as t → ∞, and only the last increment (0.16) is said to lie inside it.
- **A1-R2 + A2-R1, merged (old line 184, new line 184).** One sentence, in audit 2's wording because it is more accurate: [LPS] is
  d-dimensional, so the remark is about diagonal dilations "of the unit ball (the unit disc in dimension two)". The location is made exact.
  - New text: "At the end of \cite{LPS} (in the penultimate paragraph of its last section, ``Sharpness: analysis and discussion''; the sections
    are not numbered) the authors remark that the logarithmic factor may be necessary and that a sharp lower estimate is open, even for diagonal
    dilations of the unit ball (the unit disc in dimension two)."
  - Checked in the text of the open-access article: the remark is the penultimate paragraph of that section, and the last paragraph begins
    "Concluding, …".
  - The same error is fixed in `STATUS.md` (old lines 34, 98, 119, and the [LPS] note under References).
- **A2-R2 (old line 184, new line 184).** Applied verbatim: "proved that, for $a\ge b$ and $\lambda b\ge1$,
  $L_\lambda(W)\le C\sqrt{\lambda b}\,(1+\log\frac ab)$ with an absolute constant $C$ for every set …". This also settles A1-O6.
- **A1-R3 (old line 184, new line 184).** The main option (with the new reference [CoS]), with three adjustments:
  - "balanced sets", as in [Li06, §1.2] and [CoS, p. 617];
  - the exact location [CoS, Theorem 1 and Example 1];
  - "in both cases with boundary of finite upper Minkowski measure" (the term used in [CoS] and [Li06]), because Yudin's bound also needs this
    hypothesis.

  New text: "(upper bounds: Yudin \cite{Yu75} for balanced sets, that is, $\delta x\in W$ whenever $x\in W$ and $|\delta|\le1$, and Colzani
  and Soardi \cite[Theorem~1 and Example~1]{CoS} for all bounded open sets, in both cases with boundary of finite upper Minkowski measure, see
  \cite[\S1.2 and Theorem~4.1]{Li06}; for convex $W$ also Podkorytov's bound above; lower bounds: …". The bibitem [CoS] is added between
  [Ba] and [CP] (new lines 742–743). Line 186 ("the orders are classical") stays correct and is unchanged.
- **A1-R4(a) (old line 697, new lines 701–705).** Applied, with the statement corrected (see below). New text: "According to
  \cite[Theorem~1.4]{Li06}, Gutierrez Gonzales \cite{Gu} proved a lower bound of a different kind: for every convex body
  $W\subset(-\pi,\pi)^2$ with $0\in\interior W$ and all sufficiently large $N$,
  $L_N(W)\ge CN^{1/2}(\int_0^{2\pi}\rho(\varphi)^{1/2}\dd\varphi)^2$ with a constant $C>0$, where $\rho(\varphi)$ is the radius of curvature
  of $\partial W$ at the point where $x_1\cos\varphi+x_2\sin\varphi$ attains its maximum on $W$; no smoothness of $\partial W$ is assumed.
  This bounds $L_N(W)$ from below by a multiple of $N^{1/2}$ unless $\rho=0$ almost everywhere, but it does not compare $L_N(W)$ with
  $\tL_N(W)$." (In the paper the inequality is displayed.)
- **A1-R4(b) (old line 699, new line 707).** Applied verbatim ("The simplest cases in which the inequality with $c=1$ is open are …").
- **A1-R4(c) (old line 708, new line 716).** Applied verbatim ("For the lower half see also the bound of \cite{Gu} quoted after
  Problem~\ref{prob:lower}.").
- **A1-R4(d) (new lines 751–752).** Bibitem [Gu] added after [DLMF], verbatim from the report. The data agree with zbMATH Open 0831.42004 (see
  below).

Correction to A1-R4(a). [Li06, Theorem 1.4] (p. 19 of the survey; read in the page image, not only in the extracted text) states the bound with
the **square** (∫_T ρ(φ)^{1/2} dφ)², for a convex set B contained in T². The report's text had the first power. For W ⊂ [−π, π]²,
∫_0^{2π} ρ(φ) dφ is at most the perimeter of W, which is at most 8π. By Cauchy–Schwarz, (∫ρ^{1/2})² ≤ 2π∫ρ ≤ 16π², so ∫ρ^{1/2} ≤ 4π and
(∫ρ^{1/2})² ≤ 4π∫ρ^{1/2}. Hence the squared form follows from the first-power form, and the sentence in the paper is true whichever form [Gu]
actually proves. Neither the survey nor the revised paper says whether C is absolute. The hypotheses W ⊂ (−π, π)² and 0 ∈ int W only
restrict the survey's statement to the class of the paper.

## Optional suggestions

| Item | Old line | New line | Decision |
|---|---|---|---|
| A1-O1 | 137; 496–502 | 137; 496–506 | Applied. This strengthens a statement; see the next section. `code/constants.py` is updated and was rerun. |
| A1-O2 | — | — | Declined. It improves only a constant in Theorem 1.6(b), at the cost of rewriting its statement and proof. When in doubt about a strengthening, decline. |
| A1-O3 | 652 | 656 | Applied: "agrees to $10^{-4}$ in relative terms". In `code/direct.txt`, 4.646572 against 4.646136: 4.4·10⁻⁴ absolute, 0.94·10⁻⁴ relative. |
| A1-O4 | 176 | 176 | Applied: the second [Li18] quotation now ends with its "?". |
| A1-O5 | 243 | 243 | Applied in substance: "would be open, nonempty, and closed in $U$, because all derivatives of $F$ vanish at a limit point of such points, so that $F$ vanishes near it by analyticity". |
| A1-O6 | 184 | 184 | Applied, as part of A2-R2 (λb ≥ 1, together with a ≥ b). |
| A1-O7 | 184 | 184 | Applied in audit 2's form (A2-O7): "see \cite[\S1 and Theorem~4.2]{Li06}" instead of "Theorems 1.3 and 4.2". [Li06, Theorem 1.3] is Liflyand's own lower bound, while the paper names Il'in (credited in [Li06, §1], proof of Theorem 1.1) and [LRZ] ([Li06, Theorem 4.2]). |
| A1-O8 | — | — | Declined. This is a research question, and acting on it would add new claims. Also, [Li06, Theorem 1.4] does not say that C is absolute, and [Gu] itself could not be consulted. |
| A2-O1 | 160; 697 | 160; 701 | Applied: "for every bounded measurable set" (as in Proposition 1.8). |
| A2-O2 | 477 | 477 | Applied: "the numerical value $1.9049\ldots$ of the last expression". |
| A2-O3 | 160; 420 | 160; 420 | Applied: "ellipses that are not centred at $0$ but contain $0$ in their interior", and "Theorem~\ref{thm:smooth} applies to $E+x_0$ if $0\in\interior(E+x_0)$". |
| A2-O4 | 117; 475 | 117; 475 | Applied: "for every $C\ge0$" and "Let $C\ge0$". |
| A2-O5 | — | — | Declined. Both audits found the Hessian argument correct as written, so there is no gain in replacing verified text. The sharper bound in (c) is a strengthening that is not needed. |
| A2-O6 | — | — | Declined. It would add a new statement (convergence of λ^{−1/2}L̃_λ(W)) that is not needed for any result. |
| A2-O7 | 184 | 184 | Applied: "see \cite[\S1 and Theorem~4.2]{Li06}", and Podkorytov's bound is added to the upper bounds ("for convex $W$ also Podkorytov's bound above"; sections of convex sets are intervals). |

## Further correction by the reviser
- [Yu75] (old line 795, new line 809). The translation pages 369–374, taken from the reference list of [Li06], are wrong. Now: "Mat. Zametki
  \textbf{17} (1975), no.~3, 401--405 (Russian); English transl. in Math. Notes \textbf{17} (1975), no.~3, 233--235,
  \url{https://doi.org/10.1007/BF01149012}". Verified against three sources. (1) The DOI metadata record 10.1007/BF01149012: V. A. Yudin,
  "Behavior of Lebesgue constants", Math. Notes 17, no. 3, 233–235, March 1975. (2) The Math-Net.ru table of contents of Mat. Zametki 17
  (1975), issue 3, which lists it at 401–405. (3) Reference [12] of [CoS], which gives 233–235.
- `STATUS.md`. The [LPS] location is fixed (see A1-R2 + A2-R1). The constants of Theorem 1.6(a) and of `code/constants.py`, the reference
  count (25) and the reference notes ([Li06], [LPS], [CoS], [Gu], [Yu75]) are updated. The relative accuracy in the brute-force check is
  stated. "## Status" is updated, and a dated line is appended to "## Audits".

## Changes that strengthen a statement (both referees: please re-check)

**A1-O1. Theorem 1.6(a) (new line 137):** 1 < lim L_λ(E)/L̃_λ(E) ≤ 1.12 + **0.45**√(a/b) (was 0.60). The proof is at new lines 496–506, and
only the bound on ∫_{ℝ²∖Q} h^{−3} changed. Notation as in §§4 and 6: E is a closed ellipse centred at 0 with semi-axes a ≥ b, u and v are
unit vectors along the major and minor axes, h(ξ) = (a²(ξ·u)² + b²(ξ·v)²)^{1/2} and A = (ab/π) h^{−3/2}.

*Proof.* The unchanged steps of the paper give S(E) ≤ (π/2)Λ̃(E) + (∫_{ℝ²∖Q} A²)^{1/2} (Cauchy–Schwarz on Q), ρ(E) ≤ S(E)/(√2 Λ̃(E))
(Theorem 1.2(iii)) and Λ̃(E) ≥ 1.8006 b^{1/2} (6.1).

1. Q = [−½, ½]² contains the disc of radius ½, so ℝ²∖Q ⊂ {|ξ| ≥ ½}.
2. Use polar coordinates with respect to the orthonormal basis (u, v): ξ = r(cos s·u + sin s·v), dξ = r dr ds, h(ξ) = r g(s) with
   g(s) = (a²cos²s + b²sin²s)^{1/2}. Then
   ∫_{ℝ²∖Q} h^{−3} ≤ ∫_{1/2}^∞ r^{−2} dr · ∫_0^{2π} g^{−3} ds = 2∫_0^{2π} g^{−3} ds = 4∫_0^π g^{−3} ds, since g has period π.
3. On (0, π), w = (a/b) cot s is a decreasing C¹ bijection onto ℝ. Here sin s > 0, sin²s = 1/(1 + cot²s) = (1 + b²w²/a²)^{−1},
   g² = sin²s (a²cot²s + b²) = b² sin²s (1 + w²) and dw = −(a/b) sin^{−2}s ds. Hence
   ∫_0^π g^{−3} ds = ∫_ℝ (b/a) sin²s · b^{−3} sin^{−3}s (1 + w²)^{−3/2} dw = (ab²)^{−1} ∫_ℝ (1 + b²w²/a²)^{1/2} (1 + w²)^{−3/2} dw
   ≤ (ab²)^{−1} ∫_ℝ (1 + w²)^{−1} dw = π/(ab²), because b ≤ a gives 1 + b²w²/a² ≤ 1 + w².
   So ∫_{ℝ²∖Q} h^{−3} ≤ 4π/(ab²). The old bound was 16√2/(ab²).
4. ∫_{ℝ²∖Q} A² = (a²b²/π²) ∫_{ℝ²∖Q} h^{−3} ≤ 4a/π, so (∫_{ℝ²∖Q} A²)^{1/2} ≤ (2/√π) a^{1/2} = 1.12838… a^{1/2} ≤ 1.1284 a^{1/2}.
5. ρ(E) ≤ π/(2√2) + 1.1284 a^{1/2}/(√2 · 1.8006 b^{1/2}) = 1.11072… + 0.44313…(a/b)^{1/2} ≤ 1.1108 + 0.4432(a/b)^{1/2}
   ≤ 1.12 + 0.45(a/b)^{1/2}. ∎

*Checks.*
- `code/constants.py` (rerun single-threaded) prints ab²∫_0^{2π} g^{−3} for a/b = 1, 4, 64, 1024: 6.28318530718 (= 2π), 4.28921088758,
  4.00246366504, 4.00001491121, all ≤ 2π. It also prints 2/√π = 1.1283791671 and 1.1284/(√2·1.8006) = 0.443129674492.
- These four values equal 4E(k) with k² = 1 − b²/a² (complete elliptic integral of the second kind, computed separately in /tmp), which is
  consistent with E(k) ≤ π/2.
- A separate script in /tmp integrated h^{−3} over ℝ²∖Q directly (over the square's complement, not the disc's), for a/b = 1, 2, 4, 16, 64
  and six orientations each. The largest value of ab²∫_{ℝ²∖Q} h^{−3} was 11.3137 (the disc, where it equals 16/√2), below the new bound
  4π = 12.566.
- Nothing else depends on the constant. Remark 1.9 and Problem 10.3 use only the order (a/b)^{1/2}, and no other occurrence of 0.60, 0.5947
  or 1.5142 remains in `main.tex`.

No other statement was strengthened. All other changes correct credits, hypotheses of cited results or wording.

## Verification of the new and changed references
- **[CoS]** L. Colzani and P. M. Soardi, Trans. Amer. Math. Soc. 266 (1981), no. 2, 617–627.
  - DOI metadata record 10.1090/S0002-9947-1981-0617555-7: authors, journal, volume 266, issue 2, pages 617–627, year 1981.
  - zbMATH Open 0503.42019: same data; it also links the stable DOI 10.2307/1998444.
  - The article itself, in an archived copy of the publisher's PDF (web archive snapshot of 14 April 2024; the publisher's site refused
    automated access). The first page reads "Volume 266, Number 2, August 1981", "L^p NORMS OF CERTAIN KERNELS ON THE N-DIMENSIONAL TORUS",
    p. 617.
  - The DOI record's title has "of the N-dimensional torus". The article, zbMATH and [Li06] have "on the", which the bibitem uses.
  - Content read: Example 1 (p. 619). The indicator function of a bounded open set whose boundary has finite upper Minkowski measure
    satisfies (3)–(6) with n = α = β = 0, "This example corresponds to the case considered by Yudin [12]".
  - Theorem 1(a) (p. 621) then applies with γ = min(1, α + ½, β + 3/2) = ½. For N = 2 we have n + γ = ½ < N/2, p_f = 4/3 and
    ‖F_R‖₁ ≤ A R^{N/2−(n+γ)} = A R^{1/2}.
  - The introduction (p. 617) records Yudin's bound for closed balanced sets with boundary of finite upper Minkowski measure.
- **[Gu]** E. Gutierrez Gonzales, 1993.
  - zbMATH Open 0831.42004 (retrieved by identifier): author "Gutierrez Gonzales, E."; title "A lower bound for two-dimensional Lebesgue
    constants"; Vestn. St. Petersbg. Univ., Math. 26, No. 2, 69–71 (1993); translation from Vestn. St-Peterbg. Univ., Ser. I, Mat. Mekh.
    Astron. 1993, No. 2, 119–121. This agrees with the bibitem.
  - The reference list of [Li06] has the same title, pages and spelling, but gives the Russian original the volume number 26. The bibitem
    follows zbMATH.
  - A bibliographic search of the DOI registry found no DOI.
  - The paper itself could not be consulted. The statement in the paper is therefore attributed explicitly to [Li06, Theorem 1.4] and copied
    from it.
- **[Yu75]** See "Further correction by the reviser".
- **[LPS]** The location of the remark was checked in the text of the open-access article. Its sections are unnumbered ("Introduction",
  "Upper estimates", "Sharpness: analysis and discussion"). The remark ("the logarithmic factor in the latter may be necessary … a sharp
  lower estimate is open even for the case where B is the unit ball …") is the penultimate paragraph of the last section.
- **[Li06]** In the survey PDF the reviser checked §1.2 (Yudin's hypotheses: balanced, finite upper Minkowski measure), Theorem 1.3
  (Liflyand), Theorem 1.4 ([Gu], page image), Theorem 4.1 ([CoS]) and Theorem 4.2 ([LRZ]).
- Third-party texts are kept in /tmp only.

## Build and checks
- Three pdflatex passes in the paper directory. The final log has no warnings, no undefined references or citations, and no over- or
  underfull boxes. The only log line containing "warning" is the banner of the package infwarerr.
- Auxiliary files were removed with `latexmk -c`.
- `pdfinfo`: Author "Curated by Paata Ivanisvili", empty Creator and Producer, 19 pages (unchanged).
- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The acknowledgment line is unchanged (old line 727, new line 735).
  No other company or product names appear.
- `code/constants.py` was rerun single-threaded (taskset -c 0, OMP/OPENBLAS/MKL threads = 1) from a copy in /tmp, and its output replaces
  `code/constants.txt`. Only the §6 lines changed. `code/direct.py` and `code/direct.txt` are unaffected and unchanged.

## md5 sums

| File | Old md5 | New md5 |
|---|---|---|
| `main.tex` | 36407df22aa9c1a7f324f26256a20af2 | 000ea833fd9f7934056fb1c0faf75301 |
| `main.pdf` (19 pp. → 19 pp.) | a70506fb7003e310676a7630e3c5a90d | eabbffc6cd6d582d819e1cd70a422479 |
| `STATUS.md` | bf05e0c001a3caba22eab2e4d09d2ef4 | 887ac7adf111511b48e9cbd30fd305c3 |
| `code/constants.py` | 391f7190d39b73b9383b4cab2825f6ca | 1331c284e7cca87edfb401b4d8f93f96 |
| `code/constants.txt` | ef4d61e5ec53bf218571ddcd2afd4362 | dbd5ab0074dd075b72c6981257eb5c4e |
| `code/direct.py` | 431be484b86580c5558ae3a39ba352b5 | unchanged |
| `code/direct.txt` | 13adb7d8a80816974eb1a7324700274f | unchanged |
| `REVISIONS.md` | — (new) | not listed in itself |
