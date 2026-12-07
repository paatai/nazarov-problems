# Revisions — paper/sparse-matrix-weights

## Round 1 (2026-12-07 05:42 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round: md5 d47e5293…; after: see `STATUS.md`. Line numbers refer to the version audited.

| Request | Location | Change |
|---|---|---|
| Audit 2 R1 (required) | l. 114 | "while $[W_N]\le3.9N$." → "while $[W_N]\le3.9N$ for $N\ge400$ (Lemma~\ref{l:char3})." |
| Audit 1 R1 (required) + audit 2 O5 | l. 163 | `\cite[\S4.3]{BCTW}` → `\cite[\S\S4.2--4.3]{BCTW}`, "which observes (just before Theorem~4.5 there) that …"; STATUS row of Thm 3.4 updated |
| Audit 1 R2 (required) | l. 124 | "and show, assuming the paraproduct lower bound of \cite[Lemma~5.1]{DPTV}, that pointwise domination … does not transfer …" |
| Audit 1 R2 (required) | l. 156 | "First, given the input from \cite[Lemma~5.1]{DPTV}, a pointwise bound …" |
| Audit 1 O2 | l. 156 (end) | "the growth of $\Pi$ proved in \cite{DPTV} comes from …" |
| Audit 1 O2 | Remark 8.9 | split: "… for Question~\ref{q:main}. Under Hypothesis~(H), by Theorem~\ref{t:C}(d), … carried by $R^{-+}$ and $R^{+-}$." |
| Audit 1 O1 | (3.1) | the coefficient λ_J renamed ξ_J (λ_J/λ_I keep their meaning in §§6–9) |
| Audit 1 O3 = audit 2 O4 | l. 99 | "For $p=2$ their weights are of the form $E^{\mathsf T}DE$ …" |
| Audit 1 O4 = audit 2 O7 | Lemma 2.3 label | "cf. [NPTV, Lemma 4.1]" |
| Audit 2 O1 | Thm 4.6(3),(4); proof; Cor. 4.9; Remark 6.5; §9.1; abstract; Theorem 1 | Σ_N ≥ N(N+1)(2N+7)/12 ≥ N²(N+2)/6 since (N+1)(2N+7) ≥ 2N(N+2), so Λ_N ≥ N^{3/2}/3; Theorem 1 constant 0.0215 → 0.043 ((0.9975/3.9)^{3/2}/3 = 0.04312); Cor. 4.9: X ≥ (N³/18 − 61N²)v for N ≥ 400 and 𝒳_d(Q) ≥ 4·10⁻⁴Q³ for Q ≥ 10⁴ (N = ⌊Q/3.9⌋ ≥ 2564 ≥ 2196, (0.9975/3.9)³/36 = 4.65·10⁻⁴); Remark 6.5: threshold ≥ N/2191 − ½ ≥ [W_N]/8545 − ½ (1/(9·16·3.9²) = 1/2190.24, 3.9·2191 = 8544.9) |
| Audit 2 O1 (code) | `code/dp3_checks.py` | the two checks of Theorem 4.6(4) now test N^{3/2}/3 and 0.043; rerun (7.6 s): output identical except those three lines (min Λ_N/(N^{3/2}/3) = 1.0013; grid minimum 0.043122; (0.9975/3.9)^{1.5}/3 = 0.043117) |
| Audit 2 O2 | l. 413 | "and $u=0$ on $I$ if $I$ is final." |
| Audit 2 O3 | l. 410 (proof of fact (b)) | exit cases added: if T is an exit of I′ ∈ 𝓘_k with k ≤ j, then k < j is impossible by (a) and k = j forces I′ = I |
| Audit 2 O6 | l. 161 | "(the same section of \cite{CU} also discusses vector-valued sparse operators)" |
| Audit 2 O8 | l. 96 | "… a lower bound $cQ^{3/2}$, over $2\times2$ weights with dyadic characteristic at most $Q$, for the operator …" |
| Audit 2 O9 | l. 161 | "(on $\R$, for the classical characteristic and sparse families from finitely many shifted dyadic grids)" |
| Audit 2 (coordinator note) | `STATUS.md` | TV marked as checked by paper audit 2 |

Build: three pdflatex passes, 0 warnings, 23 pages; PDF metadata unchanged (author "Curated by Paata Ivanisvili", empty Creator/Producer).

## Round 2 (2026-12-07 05:52 PT), after the round-1 re-reviews (audit 1 RR R3 = audit 2 RR-R1, the only remaining request)
| Request | Location | Change |
|---|---|---|
| Audit 1 R3 = audit 2 RR-R1 (required) | l. 161 | "(the same section of \cite{CU} also discusses vector-valued sparse operators)" → "(\cite[\S4]{CU} also discusses vector-valued sparse operators)" |

Only line 161 changed (diff against the round-1 source, md5 aba2aa4b…). Build: three pdflatex passes, 0 warnings, 23 pages; metadata
unchanged. New files: `main.tex` md5 8f263385c5f2b1875d5c1440cdff60f3, `main.pdf` md5 2adcfa13416916c9d22d4ef5c0bfd26b.
