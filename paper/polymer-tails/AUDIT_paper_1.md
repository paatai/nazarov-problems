STATUS (2026-12-07 19:00 UTC): IN PROGRESS. Build, metadata, names, numerics and citations done (no defect found apart from
the items below). Line-by-line proof check done; the per-item write-up of the 15 BEYOND items is being added.

# Paper audit 1 — `paper/polymer-tails/main.tex` ("The right tail of the free energy of directed polymers in weak disorder")

Auditor: paper auditor 1 of 2 (independent; `AUDIT_paper_2.md` not read). Role and standards: `targets/ROLES.md`.
Audited version: `main.tex` 75707 bytes (md5 76e179850c66a64cc521dd50045157db), `main.pdf` 463192 bytes (both mtime
2026-12-07 18:24 UTC), `STATUS.md` 15688 bytes (mtime 18:26 UTC), `code/collisions.py` (md5 4279cf6b58576a926503b70552018ac4),
`code/collisions_out.txt`.
Verified sources compared: `targets/polymer-tails/{NOTE,AUDIT,constructor_A,audit_hostile,blind_reconstruction_A,blind_reconstruction_B}.md`.
Scratch: `/tmp/ptpaper_aud1/` (third-party sources were downloaded there only; nothing else was written in the repository).

## Duty 3. Citations (each cited statement compared with the source)

| Citation in the paper | Source read | Result |
|---|---|---|
| [HKLN], §1.1 quote (remark 3 of §1) | `data/src/P131/Factorization_discrete_v2.tex`, lines 386–391 | Verbatim: whitespace-normalised string comparison is identical. |
| [HKLN, Thm 2.1], [Si95, Thm 1] | same TeX, lines 534–539 | HKLN Thm 2.1 = L² convergence of Z^t_{x,s} for α_dλ < 1, "corresponds to Theorem 1 in [Sinai_95]". Correct. |
| [HKLN, remarks after Thm 2.1], [Bo89] | same TeX, lines 541–556 | Martingale property credited to Bolthausen there. Correct. |
| [JL25, Thm 2.1] (§1.4, Remark 4.3, §7) | arXiv:2405.04335 TeX | Standing assumption E[e^{β|ω|}]-type: λ(β) < ∞ for all β ≥ 0; p*(β) defined from sup_n E[W_n^p]; `thm:tail` (Theorem 2.1): P(W_∞ > u) ≍ u^{−p*(β)} in weak disorder, with ≍ as described in the paper; W_n without the starting site. Correct. |
| [CH02, Thm 1.5] | authors' revised text (Hu's web page) | d ≥ 3, Gaussian, 0 < β < √log(1/q_d) (the Gaussian L² region): P(log Z_n ≤ β²n/2 − u) ≤ C₁ exp(−u²/C₁) for all u > 0, C₁ independent of n. Correct. [Mo10], [HKN26] and [BA09] also cite it as Thm 1.5. |
| [Mo10, Prop. 1] | arXiv:0807.1685 TeX | Bounded ξ (in [−1,1]), L² region: Q(log Z_N ≤ Nλ − u) ≤ C exp(−u²/(16Cβ²)) for all N ≥ 1, u > 0. First proposition of the paper. Correct. |
| [LZ22, Prop. 4.1] | arXiv:2005.12706 TeX | First numbered result of §4: for β ∈ (0, β_{L²}), under a concentration inequality for 1-Lipschitz functions with exponent γ > 1, P(log Z^Λ_{N,β}(x) ≤ −t) ≤ c_β exp(−t^γ/c_β), uniformly in N and Λ. Correct. |
| [JN25, Thm 1.2] | arXiv:2410.06801 TeX (`revision2.tex`) | Remark 1.1 then Theorem 1.2 (`thm: lower tail concentration`): under (CONC) (satisfied by bounded ω with γ = 2) and p*(β) > 1 + 2/d, P(Z_n ≤ 1/u) ≤ C exp(−(log u)^γ/C) for all u ≥ 1, n. So C exp(−v²/C) at u = e^v for bounded ω. Correct. |
| [CTT17, Lemma 3.3 and Prop. 3.4]; "restated in [JN25]" | arXiv:1505.04927 TeX; JN25 TeX | §3 of CTT: Thm 3.1, Lemma 3.2, Lemma 3.3 (`th:improve`, distance to convex sets), Prop. 3.4 (`th:conve`: P(f ≤ a−t)P(f ≥ a, \|∇f\| ≤ c) ≤ C₁′exp(−(t/c)^γ/C₂′) for differentiable convex f). JN25 Theorem E is introduced as "taken directly from [CTT17, Lemma 3.3 and Proposition 3.4]". "Essentially contained" is accurate (CTT has unspecified constants; the paper's Lemma 2.7 has explicit ones). |
| [HKN26, Thm 2.5] | arXiv:2605.09377 TeX | Fifth theorem of §2 (`thm:continuous_Talagrand`): semi-discrete model, Wiener-process noise, β small: Q(Z_0^{y,t} < e^{−u}) < c e^{−u²/c} for all t, u > 0. Correct. |
| [BA09] (sharp up to constants; [Cor. 1]; [Lemma 4]) | published AIHP version (numdam PDF) and arXiv:0704.3758 v1 TeX | Published version: R_ε(T) = −ln Q(Z(T) ≤ e^{(λ−ε)T}); Cor. 1(ii): R_ε(T) ≍ T^{1+d} iff ∫₁^∞ G^{−1/d} < ∞ (light negative tail); Lemma 4: path family Λ with range ≥ K₁(1+t)^d and multiplicities ≤ K₂((1+t′)/(1+t))^d. Correct as cited. Note: in arXiv v1 the same statements are Cor. 2 and Lemma 3, but the bibliography cites only the published version, so no change is needed. |
| [CGM09] | arXiv:0906.4254 (reprint of the AAP article) | Thm 1.1: directed last-passage percolation (Model 1), (1/n^{d+1}) log P(Z_n ≤ (µ−ε)n) < 0 iff Σ f(2ⁿ)^{−1/d} < ∞. Matches "lower-tail large deviations at speed T^{1+d}". Correct. |
| [Ta95, Thm 4.1.1] | numdam PDF of the IHÉS article | U_A(x) and f_c(A,x) as in the paper; Theorem 4.1.1: ∫exp(f_c²(A,x)/4)dP(x) ≤ 1/P(A). Correct. |
| [Ho63, Thm 2] | not downloaded | Standard (Hoeffding's inequality for bounded summands, exp(−2t²/Σ(b_i−a_i)²)); the paper's use (range 2, so exp(−2m²/(4k))) is correct. |

Bibliographic data: all 13 DOIs resolve on Crossref to the stated journal, volume, issue, pages and year; HKN26 matches the
arXiv API. Two cosmetic differences only: JL25's published title capitalises "Directed Polymers"; Mo10 is published under
"Gregorio Moreno" (the entry says so).

## Duty 5. Reproducibility of `code/`
`code/collisions.py` was copied to `/tmp/ptpaper_aud1/` and rerun single-threaded (45 s). Its output is byte-identical to
`code/collisions_out.txt`. The table in §6 matches the output after rounding, and the local exponents 1.45, 1.65, 1.80
(log₂ of successive ratios of n·E[L_T]) are correct. The truncation explanation in §6 was checked separately (see item 15 below).

## Duty 6. Build, metadata, names
- Three pdflatex passes (pdfTeX 1.40.25, TeX Live 2023) on a scratch copy: pass 1 has only the usual first-pass undefined
  references, pass 2 only "Label(s) may have changed", pass 3 has no warnings, no undefined references and no over- or
  underfull boxes. 16 pages.
- The committed `main.pdf` is byte-identical to the rebuilt PDF except for /CreationDate, /ModDate and /ID (62 differing bytes);
  `pdftotext` output is identical. So the PDF matches the source.
- `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and Producer empty. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
  is on line 42.
- Line 660 "This work was done with Grok Bot and Cursor agents." is the last text line before `\begin{thebibliography}` (line 662).
- No other company, laboratory, product or agent name occurs in `main.tex`, `main.pdf` (text), `STATUS.md` or `code/`.

(Duties 1, 2, 4, 7 and the verdict follow.)
