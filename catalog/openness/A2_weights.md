# Openness check A2: Lerner's inequality, weak \(A_1\) (Muckenhoupt–Wheeden), sparse and convex-body domination, matrix \(A_2\), Chang–Wilson–Wolff Bellman function

Scope: 15 candidate IDs from P089, P099, P103, P107, P109, P114, P135.
The IDs are P089-Q1, P089-Q2, P099-Q1, P099-Q2, P099-Q3, P103-Q1, P107-Q1, P107-Q2, P109-Q1, P109-Q2, P114-Q1, P114-Q2, P114-Q3, P135-Q1 and P135-Q2.
All searches and checks were run on 2026-12-06. Twins are grouped in one block, with a note on how each formulation differs.

## Summary

| Status | Count | IDs |
|---|---|---|
| SOLVED | 3 | P099-Q1 and P109-Q1 (twins; Hilbert transform by Lerner–Nazarov–Ombrosi 2020, dyadic martingale transforms by Osękowski 2021), P114-Q1 (negative; Domelevo–Petermichl–Treil–Volberg (DPTV), Invent. Math. 2026) |
| PARTIALLY SOLVED | 2 | P089-Q1, P099-Q2 |
| STILL OPEN | 8 | P089-Q2 and P107-Q2 (twins; the \(n=1\) argument found in this check is not in the literature), P107-Q1, P099-Q3 and P109-Q2 (twins), P114-Q2, P135-Q1, P135-Q2 |
| UNCLEAR | 2 | P103-Q1 (methodological question), P114-Q3 (form and pointwise versions claimed in an AI-assisted unrefereed preprint, v2 of Dec 2026; moved from PARTIALLY SOLVED in the re-check of 2026-12-20) |

- 2026-12-29: P135-Q1 is now SOLVED (working paper) and P135-Q2 PARTIALLY SOLVED (same text), after two complete independent readings of the proof; see the last lines of their blocks. P135-Q2 is also solved by this project (N034); this does not change the status in the literature.
- 2026-12-21: P114-Q3 is now SOLVED (preprint); see the last line of its block. The table gives the counts before this change.

Labelling note.
- P089-Q2/P107-Q2 is labelled STILL OPEN, as in its block: the short proof of the case \(n=1\) found during this check (given in the block) is not in the literature and is recorded as project progress, not as a literature result.
- P114-Q1 rests on arXiv:2402.06961, which has no journal reference on arXiv or OpenAlex as of 2026-12-06. It is treated as established because the 2026 survey literature (Petermichl, 9ECM) presents it that way and many follow-ups extend it.
- P114-Q3 rests on an unrefereed 2026 preprint, and only for the sparse-form formulation.

New findings that change catalogue assessments:
- **P109-Q1 is SOLVED (sharp power \(\alpha=1\)); the catalogue said "may still be open".**
  - Osękowski (Math. Z. 2021) proves the lower bound \(cQ\log Q\) for dyadic martingale transforms with signs \(\pm1\) and dyadic \(A_1\) weights on \([0,1)\).
  - An unrefereed 2017 preprint by Paata Ivanisvili and A. Volberg (arXiv:1711.10578) also states \(c[w]\log[w]\) for martingale transforms.
  - Together with the dyadic Lerner–Ombrosi–Pérez upper bound, this gives \(C(Q)\asymp Q\log Q\).
- **P089-Q2/P107-Q2 for \(n=1\):** \((p/(p-1))^{1/p}\) is the sharp constant for the uncentered maximal operator on \(\mathbb R\).
  - The proof uses hierarchical Cantor-type sets, the rising-sun lemma and inclusion–exclusion. It is half a page and is given in the block.
  - For parallelepipeds in \(n\ge2\), only \(p/(p-1)\le A^p\le(p/(p-1))^n\) is known, and the upper bound uses this \(n=1\) argument. Without it, the indicator of a cube gives \(A^p\le((p+1)/(p-1))^n\), since \(\|M\mathbf 1_{[0,1]}\|_p^p=\frac{p+1}{p-1}\) on \(\mathbb R\).
- **P089-Q1:** for the centered ball maximal operator, Lerner's inequality also fails at the endpoint \(p=n/(n-2)\), \(n\ge3\). The proof uses truncated Newtonian potentials and is given in the block. What remains open is only the middle range \(p_1(n)\le p<n/(n-2)\).
- **P114-Q3:** an unrefereed 2026 preprint (Laukkarinen–Lorist, arXiv:2608.24802) proves the following. Every \((r,s)\)-sparse form bound with \(1/r+1/s>1\) implies the \((r,s)\)-convex-body sparse form bound for \(\mathbb C^n\)-valued functions, with constant \(\lesssim n^{1+1/r+1/s}\). Two things remain: the pointwise formulation and the optimal dependence on \(n\).
- **Matrix weights, 2026 preprints:**
  - The exponent \(3/2\) is attained by every non-degenerate convolution Calderón–Zygmund operator (Bu–Yang–Yuan, arXiv:2609.33560).
  - The Hilbert-transform lower bound \(t^{1+1/(p(p-1))}\) holds for all \(p\) (Jiao–Quan–Wu–Xie, arXiv:2609.14584, as reported by Bu–Yang–Yuan).
  - For \(2\times2\) dyadic martingale multipliers the sharp growth is \(Q\sqrt{1+\log Q}\), not \(Q^{3/2}\) (Domelevo–Petermichl, arXiv:2611.29784). This is a concrete case for P103-Q1: convex-body sparse domination loses a factor of about \(Q^{1/2}/\sqrt{\log Q}\) there.
- **P135-Q1:** a non-rigorous value iteration in this check gives \(c\approx1.286\). That is only about 2% above the elementary lower bound \(1/(2\Phi(1))\approx1.2573\), and far below the catalogue's upper bound \(2.3956\).

## Shared search log (2026-12-06)

Tools:
- OpenAlex API (citing works, full-text and title search, DOI lookup).
- arXiv listing search: the HTML search pages were scraped, because the export API was unreliable here.
- zbMATH Open API.
- WebSearch (5 results per query, including MathOverflow-targeted phrasings) and WebFetch.
- Local TeX sources in `/workspace/data/src`: P107, P109, P114, P119, P135.

arXiv sources downloaded and grepped:
- 1807.04399, 1908.08425, 1908.08487, 2102.11568, 2211.15147, 2506.12315, 2508.13352.
- 2601.19272, 2609.14430, 2609.33560, 2610.10247, 2610.40820, 2611.29784.

arXiv abstract pages read:
- 1609.03889, 1711.10578, 1811.10478, 2210.00526, 2211.03121, 2301.00617, 2401.16153, 2402.06961.
- 2603.08446, 2605.19637, 2607.10753, 2608.24802, 2609.19597, 2611.22671, 2611.39239, 2611.39524, 2611.39778.

Search results:
- OpenAlex citing works (`cited_by_count`; titles scanned, relevant abstracts or full texts opened):
  - Lerner block: P107 (W2277224243) 5; P089 poster (W2552723761) 0; Zbarsky JGA 2021 (W2969372308) 2; Paata Ivanisvili–Zbarsky CRAS 2019 (W2847561777) 3; Pérez Lázaro JMAA 2020 (W2969219614) 1.
  - Weak \(A_1\) block: P099 (W2203539649) 25; P109 (W2806822249) 19; P119 = Lerner–Nazarov–Ombrosi (W2766087151) 33.
  - Sparse and matrix blocks: P103 (W2199906106) 288, keyword-filtered as described in the P103-Q1 block; P114 (W2577805260) 95, of which 14 are 2024–2026 works with titles matching sparse|convex|lower|sharp|3/2; DPTV (W4391831401) 49.
  - P135 (W4283585057): 0.
- OpenAlex full-text phrase search (hits):
  - "weak Muckenhoupt-Wheeden conjecture" 32; "weighted weak type" + "martingale transform" + "Bellman" (2019–2026) 8.
  - "Lerner's inequality" 27 (mostly unrelated uses of the phrase); "lower bounds" + "uncentered maximal" (2017–2026) 21.
  - "sparse operator" + "matrix weight" + "lower bound" (2024–2026) 10.
  - Works citing P103 with full text "sparse operators" + "information" (2020–2026) 26; works citing P103 with titles sharp|sparse (2023–2026) 49.
  - "Chang-Wilson-Wolff" + "Bellman" (2022–2026) 2; "dyadic suspension bridge" 1 (P135 itself).
- arXiv listing search, `all:` field (hits):
  - Lerner block: `Lerner maximal lower bound` 2; `centered maximal operator lower bounds` 22; `uncentered maximal function lower bounds` 3; `maximal operator fixed points` 295 (noise; first 35 titles scanned).
  - Weak \(A_1\) block: `weak Muckenhoupt Wheeden` 8; `"weak Muckenhoupt-Wheeden"` 1; `Muckenhoupt-Wheeden Bellman` 2; `Bellman function weak type A_1 weight martingale` 0; `Monge-Ampere Bellman weighted martingale transform` 0.
  - Sparse and matrix blocks: `convex body domination` 37; `matrix A_2 conjecture` 26; `"maximal function with exponent"` 0; `Treil Volberg matrix weights maximal function exponent 3/2` 0.
  - Chang–Wilson–Wolff block: `"Chang-Wilson-Wolff"` 10.
- zbMATH Open (hits):
  - Lerner block: `ab:"Lerner" & ab:"lower bound" & ab:"maximal"` 2; `ti:centered & ti:maximal & py:2017-2026` 16; `ti:maximal & ti:"lower bounds" & py:2017-2026` 21.
  - Weak \(A_1\) block: `ti:"Muckenhoupt-Wheeden" & py:2018-2026` 7; `ti:"weak weighted" & ti:martingale` 1.
  - Matrix and convex-body blocks: `ti:"matrix" & ti:"A_2" & py:2024-2026` 2; `ti:"matrix weights" & py:2024-2026` 32; `ti:"convex body" & py:2023-2026` 41 (2 relevant); `ti:sparse & ti:"convex body"` 2.
  - Chang–Wilson–Wolff block: `ti:Chang-Wilson-Wolff` 4.
  - These queries returned HTTP 404 (no hits or unsupported syntax): `ti:"Lerner" & ti:"maximal"`, `ti:"centered maximal" & ti:"lower bound"`, `ti:"Bellman function" & ti:"square function" & py:2021-2026`.
- WebSearch, 5 results per query:
  - "Osękowski "Explicit counterexamples to the weak Muckenhoupt-Wheeden conjecture" Haar multipliers A_1 log sharp martingale transform"
  - "Reznikov Volberg "weak type estimates of two different martingale transforms coincide""
  - "Osękowski "A weighted weak-type bound for Haar multipliers""
  - "Osękowski "Weighted weak-type inequality for martingales" Bulletin Polish Academy 2017 A_1 weight martingale transform" (an \(L^\infty\to L^{p,\infty}\) result, not the \(A_1\) problem)
  - "Bellman function proof weighted weak type (1,1) martingale transform A_1 weight upper bound Monge-Ampere Vasyunin Volberg"
  - "Domelevo Petermichl Treil Volberg "matrix A_2 conjecture fails" published journal"
  - "Treil Volberg "Matrix weights and a maximal function with exponent 3/2" sparse operator lower bound"
  - "positive sparse operator matrix weight L^2(W) lower bound [W]_{A_2}^{3/2} Lerner sparse operator vector-valued sharp exponent 2025 2026"
  - "Laukkarinen Lorist "Sparse domination implies convex body domination""
  - ""The matrix A2 conjecture" 9ECM Petermichl sparse operator open problem"
  - "Reguera Scurry "On joint estimates for maximal functions and singular integrals in weighted spaces""
  - ""uncentered maximal" lower bound sharp constant "p/(p-1)" solved OR counterexample OR "best possible" real line 2020..2026". This returned only P107 and 2026 results on the exact upper \(L^p\) norm of the centered operator (Madrid, arXiv:2609.12440; Ciccone–Hormozi–Madrid–Niksiński–Wróbel, arXiv:2610.10247). Those concern operator norms, not Lerner-type lower bounds.
  - Earlier phrasings on Lerner's inequality, centered lower bounds and Korry fixed points were also run; their hit lists were not retained.
- MathOverflow: two MathOverflow-targeted WebSearch queries were run, one on Lerner-type lower bounds and one on matrix \(A_2\), sparse operators and weak Muckenhoupt–Wheeden. Neither returned a thread.
- Surveys:
  - Cruz-Uribe, "Recent results on matrix weighted norm inequalities", arXiv:2508.13352 (2025).
  - Petermichl, "The matrix \(\mathbf A_2\) conjecture", Proc. 9th European Congress of Mathematics (2026), doi 10.4171/9ecm/29.
  - Duarte, "An introduction to pointwise sparse domination", Expo. Math. 42 (2024) 125605, doi 10.1016/j.exmath.2024.125605.
- Numerics for P135 (non-rigorous):
  - Method: value iteration from below for the least supersolution on \([0,\sqrt3]\), with the exact tail \(B(X)=B(\sqrt3)\Phi(X)/\Phi(\sqrt3)\) for \(X>\sqrt3\). Uniform grids of step \(\sqrt3/N\); 600–1200 values of \(\tau\in[\tau_{\min},1)\).
  - Runs:
    - \(N=600\), \(\tau_{\min}=0.05\): \(c=1.28373\).
    - \(N=1200\), \(\tau_{\min}=0.01\): \(c=1.28393\).
    - \(N=4800\), \(\tau_{\min}=0.01\): \(c=1.28591\).
    - \(N=4800\), \(\tau_{\min}=0.005\): \(c=1.28592\).
  - Coarse grids with \(\tau_{\min}\) under about 4 grid steps drift upward. That drift is an interpolation artifact and was discarded.

---

### P089-Q1: Lerner's inequality for the centered maximal function (\(n=1\), \(n=2\), and \(n\ge3\) with \(1<p<n/(n-2)\))
- Statement: for which \((n,p)\) is there \(\varepsilon>0\) with \(\|M_0f\|_p\ge(1+\varepsilon)\|f\|_p\) for all \(0\le f\in L^p(\mathbb R^n)\)? Here \(M_0\) is the centered maximal operator over balls, or over dilates of a symmetric convex body \(K\).
- Status: PARTIALLY SOLVED (\(n=1,2\) fully; \(n\ge3\) only near \(p=1\); failure for balls at \(p\ge n/(n-2)\)).
- Evidence:
  - Zbarsky, "Lower bounds and fixed points for the centered Hardy–Littlewood maximal operator", J. Geom. Anal. 31 (2021) 817–824, doi 10.1007/s12220-019-00301-4, arXiv:1908.08487.
    - Proves the inequality for \(d=1,2\), all \(p\in(1,\infty)\) and every centrally symmetric convex \(K\).
    - For \(d\ge3\) it proves only that \(q_0(K)>d/(d-2)\) for generic \(K\), where \(q_0(K)\) is the infimum of the \(p\) for which fixed points exist in \(L^p\).
  - Paata Ivanisvili–Zbarsky, "Centered Hardy–Littlewood maximal operator on the real line: lower bounds", C. R. Math. 357 (2019) 339–344, doi 10.1016/j.crma.2019.03.003, arXiv:1807.04399. Theorem 1: \(\|Mf\|_p\ge(p/(2(p-1)))^{1/p}\|f\|_p\) on \(\mathbb R\), which is nontrivial for \(p<2\).
  - Pérez Lázaro, "Lower bounds for the centered Hardy–Littlewood maximal operator on the real line", J. Math. Anal. Appl. 486 (2020) 123928, doi 10.1016/j.jmaa.2020.123928, arXiv:1908.08425: \(n=1\), all \(p\), with an explicit \(\varepsilon_p\).
  - Case \(n\ge3\), \(p\) near 1: comparison \(M_0f\ge2^{-n}M_uf\) together with P107, as noted by Paata Ivanisvili–Zbarsky and by Zbarsky.
  - Case \(n\ge3\), \(p>n/(n-2)\) (balls): fixed points \(\min(|x|^{2-n},1)\) give failure (Korry, Collect. Math. 2001; P089 Remark 1).
  - Endpoint \(p=n/(n-2)\) (balls), argument found in this check:
    - Let \(u=\min(|x|^{2-n},1)\), which is superharmonic, so \(M_0u=u\). Set \(f_R=(u-R^{2-n})_+\).
    - Then \(M_0f_R\le f_R+R^{2-n}\) on \(B_R\), \(M_0f_R\le R^{2-n}\) on \(B_{2R}\setminus B_R\), and \(M_0f_R\lesssim R^2|x|^{-n}\) off \(B_{2R}\).
    - At \(p=n/(n-2)\) this gives \(\|M_0f_R-f_R\|_p=O(1)\), while \(\|f_R\|_p^p\gtrsim\log R\). Hence \(\|M_0f_R\|_p/\|f_R\|_p\to1\), and the inequality fails at the endpoint too.
    - Korry's theorem says there are no fixed points at \(p=n/(n-2)\); this shows the inequality fails there anyway.
- Most recent confirmation of openness:
  - Zbarsky (arXiv 2019 / JGA 2021): "It is natural to ask what is the maximal \(p_{0}(K)\) for which if \(1<p<p_{0}(K)\) then [Lerner's inequality] holds." His results cover only \(d\le2\) and fixed points in \(d\ge3\).
  - No paper citing Zbarsky or Paata Ivanisvili–Zbarsky treats \(d\ge3\).
- Best known results now:
  - \(n=1,2\): yes for all \(p\) and all \(K\).
  - \(n\ge3\), balls: yes for \(1<p<p_1(n)\), where \(p_1(n)\) solves \(1+\frac1{(p-1)B(n)}=2^{np}\). Here \(B(n)\) is the Besicovitch constant of P107, so \(p_1(n)-1\) is exponentially small. No for \(p\ge n/(n-2)\); unknown for \(p_1(n)\le p<n/(n-2)\).
  - \(n\ge3\), generic \(K\): unknown between \(p_1\) and \(q_0(K)\).
- Searches done:
  - OpenAlex: citing P107 (5), Zbarsky (2), Paata Ivanisvili–Zbarsky (3), Pérez Lázaro (1); full text "Lerner's inequality" (27, mostly unrelated).
  - arXiv: `centered maximal operator lower bounds` (22), `maximal operator fixed points` (295, noise).
  - zbMATH: `ti:centered & ti:maximal & py:2017-2026` (16), `ab:"Lerner" & ab:"lower bound" & ab:"maximal"` (2).
  - WebSearch (centered lower bounds, Korry fixed points).
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=near the endpoint the extremal candidates are truncated Newtonian potentials, so one needs a quantitative "almost superharmonic implies \(|x|^{2-n}\) tails" statement with a power-type (not logarithmic) gain;
  suggested angle=for balls and \(n=3\), show \(\|M_0f-f\|_p\gtrsim\|f\|_p\) by comparing \(f\) with its least superharmonic majorant (Riesz decomposition). The tail \(|x|^{2-n}\notin L^p\) gives a power gap for \(p<n/(n-2)\).
- 2026-12-21: **settled by this project** (sheet N023; hostile audit and blind reconstruction VALID, `targets/centered-lerner-inequality/AUDIT.md`). For \(n\ge3\), \(1<p<n/(n-2)\) and every centrally symmetric convex body \(K\): \(\|f\|_p\le C(n,p)\|M_0f-f\|_p\) for all \(0\le f\in L^p\), with \(C\) independent of \(K\); the same proof gives \(n=1,2\), \(1<p<\infty\). So for balls the inequality holds if and only if \(n\le2\) or \(p<n/(n-2)\). The literature status stays PARTIALLY SOLVED (\(n=1,2\): Zbarsky, Pérez Lázaro); searches of 2026-12-21 found nothing for \(n\ge3\) beyond \(p\) near 1 (one more citing work: J. Wu, arXiv:2612.32660, 19 Dec 2026, in passing). Not on the list above: J. Martín, J. Soria, Ann. Acad. Sci. Fenn. Math. 31 (2006) 39–46, arXiv:math/0409017 (fixed points in rearrangement invariant spaces). Open: \(p_0(K)\) for \(n\ge3\) and bodies other than ellipsoids.
- 2026-12-21, 23:33 PT: **other bodies, settled in part by this project** (sheet N023; hostile audit and blind reconstruction VALID). For \(n\ge3\) and every \(K\): the inequality holds iff \(p<p_0(K)\), and \(1+\frac2nq_0(K)\le p_0(K)\le q_0(K)\), so \(p_0(K)>n/(n-2)\) iff \(q_0(K)>n/(n-2)\) (true for the cube and the cross-polytope). For \(K=B^{n-1}\times[-1,1]\), \(n\ge20000\): \(p_0(K)\le\frac{n-1}{n-3}<q_0(K)\), so on an interval of exponents there are no fixed points and the inequality fails. Correction: for \(n=2\) a constant independent of \(K\) follows from Zbarsky's theorem by compactness; it is not new. Also not on the list above: A. Fiorenza 1987 (no nonconstant fixed points for \(n\le2\)). Open: \(p_0(K)\) for any \(K\) with \(q_0(K)>n/(n-2)\), e.g. the cube; whether \(p_0=q_0\) for the cube, or for all \(K\) when \(n=3\)

### P089-Q2 / P107-Q2: is \((p/(p-1))^{1/p}\) sharp for the uncentered maximal function on \(\mathbb R\) and over parallelepipeds?
- Statement: is \(\inf_{0\le f\ne0}\|M_{\mathcal Q}f\|_p^p/\|f\|_p^p=p/(p-1)\)? Here \(\mathcal Q\) is the family of all intervals on \(\mathbb R\), or, in \(\mathbb R^n\), of all parallelepipeds with sides parallel to \(n\) fixed independent vectors (the strong maximal function after a linear change of variables).
- How each formulation differs: P089-Q2 (2013 poster) asks it first for the real line and then "the same question in the case of parallelepipeds". P107-Q2 (IMRN 2017) asks it for parallelepipeds in \(\mathbb R^n\), with \(n=1\) as the special case. The mathematical content is identical.
- Status: STILL OPEN in the literature for all n (this project settles it for every n — verified; paper final: paper/maximal-lower-bound; the n = 1 argument is also observation O3 of paper/mini-observations).
- Evidence:
  - Lower bound \(p/(p-1)\): Lerner (J. Anal. Math. 112 (2010)) for \(n=1\); P107 Corollary 1 (Paata Ivanisvili–Jaye–Nazarov, IMRN 2017 no. 8, 2464–2479, arXiv:1602.05895, doi 10.1093/imrn/rnw106) for parallelepipeds.
  - No paper after 2016 addresses sharpness; the citing works and searches below found nothing.
  - Proof of sharpness for \(n=1\) (this check):
    - Construction:
      - Fix \(N\ge2\), \(m\ge1\), \(K\ge1\). Let \(E\) be the hierarchical set in which every level-\(k\) cluster (\(k<K\)) of length \(\ell_k\) consists of \(N\) level-\((k+1)\) clusters separated by gaps of length \(\ell_{k+1}/m\). Level-\(K\) clusters are intervals, so \(\ell_k=(N+(N-1)/m)\ell_{k+1}\).
      - Let \(D_k=|E\cap C|/|C|\) for a level-\(k\) cluster \(C\). Then \(D_K=1\), \(D_0=(1+\frac{N-1}{Nm})^{-K}\), and \(D_k\) increases in \(k\). Put \(\rho=m/(m+1)\).
    - Covering step: on \(\mathbb R\), \(M=\max(M_L,M_R)\). If \(s<\rho D_{k+1}\), every level-\(k\) cluster lies, up to a null set, in both \(\{M_R1_E>s\}\) and \(\{M_L1_E>s\}\). Indeed, a point in a level-\(j\) gap (\(j\ge k+1\)) sees an adjacent level-\(j\) cluster on each side with average at least \(\rho D_j\ge\rho D_{k+1}\).
    - Level-set bound: the rising-sun lemma gives \(|\{M_{R}1_E>s\}|\le|E|/s\), and likewise for \(M_L\). Inclusion–exclusion then gives \(|\{M1_E>s\}|\le2|E|/s-|E|/D_k\). So \(s|\{M1_E>s\}|/|E|\le2-s/D_k\le2-\rho\) for \(s\in[\rho D_k,\rho D_{k+1})\) (with \(\rho D_{K+1}:=1\)), and \(\le2\) for \(s<\rho D_0\).
    - Integration: \(\|M1_E\|_p^p/|E|\le\frac p{p-1}\big[2(\rho D_0)^{p-1}+(2-\rho)(1-(\rho D_0)^{p-1})\big]\). This tends to \(p/(p-1)\) as \(m\to\infty\) and \(K/m\to\infty\).
    - Numerical cross-check with exact level-set computations: the level-set bound had no violations (e.g. \(N=2,m=9,K=12\)). Full ratios for moderate parameters are consistent with the bound: 1.140 for \(p=10\) (target 1.111), 1.322 for \(p=5\) (1.25), 1.690 for \(p=3\) (1.5).
  - Case \(n\ge2\):
    - The fiberwise lower bound \(p/(p-1)\) holds.
    - For products, \(M_S(f_1\otimes f_2)=Mf_1\otimes Mf_2\), so products of the one-dimensional near-extremizers give \((p/(p-1))^n\).
    - For product functions the ratio is exactly the product of the one-dimensional ratios, and their level sets carry a factor \(\log(1/s)^{n-1}\). So products cannot go below \((p/(p-1))^n\), and no non-product example doing better is known.
- Most recent confirmation of openness: P107 (2017): "We wonder if the constant \(\bigl(\frac{p}{p-1}\bigl)^{1/p}\) is the best possible in Corollary 1 … We think that the argument presented in [ler] … does not extend to high dimensions \(n>1\)." No later statement was found. The 5 works citing P107 (Pérez Lázaro, Zbarsky, Paata Ivanisvili–Zbarsky, Lerner 2026, arXiv:1706.07539) do not address it.
- Best known results now:
  - \(n=1\): the infimum equals \(p/(p-1)\) (this check).
  - \(n\ge2\) (rectangles): \(p/(p-1)\le\inf\|M_Sf\|_p^p/\|f\|_p^p\le(p/(p-1))^n\), using the \(n=1\) argument; from published results and the indicator of a cube alone, the upper bound is \(((p+1)/(p-1))^n\).
- Searches done:
  - OpenAlex: citing P107 (5) and P089 (0); full text "lower bounds" + "uncentered maximal" (2017–2026, 21).
  - arXiv: `uncentered maximal function lower bounds` (3), `Lerner maximal lower bound` (2).
  - zbMATH: `ti:maximal & ti:"lower bounds" & py:2017-2026` (21).
  - WebSearch: the "(p/(p-1))" sharp-constant query (5; nothing relevant).
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high for writing up and checking \(n=1\), medium for \(n=2\); key difficulty=for rectangles the level sets of \(M_S\) carry \(\log(1/s)\) factors for product-like sets, so one needs non-product sets whose strong maximal function behaves like a one-parameter operator, or a genuinely two-dimensional improvement of the lower bound;
  suggested angle=compute \(\|M_S1_E\|_p^p/|E|\) exactly for unions of axis-parallel rectangles arranged hierarchically in both directions ("staircase" Cantor sets). In parallel, try a two-parameter rising-sun or Bellman argument for a bound \(A^p\ge(p/(p-1))^{1+\delta}\).

### P107-Q1: the true dependence of \(A(n,p,\lambda)-1\) on the dimension \(n\) and on \(\lambda\)
- Statement: for the almost-centered operators \(M_\lambda\) over dilates of a symmetric convex body \(K\subset\mathbb R^n\), find the order of the best \(\varepsilon(n,p,\lambda)\) in \(\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p\). There are two parts: (a) as \(n\to\infty\), e.g. \(\lambda=1\) with balls or cubes; (b) as \(\lambda\to0\).
- Status: STILL OPEN.
- Evidence:
  - P107: \(A(n,p,1)=(1+\frac1{(p-1)B(n)})^{1/p}\), with \(B(n)\) the Besicovitch overlap constant (exponential in \(n\)). The dependence on \(\lambda\) is only qualitative (compactness).
  - Later works only re-use Besicovitch-type constants:
    - Pan–Dong, "Lower bounds for uncentered maximal functions on metric measure space", arXiv:2210.00526. These are uniform lower bounds on spaces with the Besicovitch covering property.
    - Lerner, "On an improved restricted reverse weak-type bound for the maximal operator", Bull. LMS 58 (2026), doi 10.1112/blms.70419, arXiv:2601.19272. This bounds a related quantity, \(C_n(\lambda)\ge1+(1-\lambda)/(B_n\lambda)\), and states that its proof follows the method of P107.
  - Case \(n=1,2\): \(\varepsilon(n,p,\lambda)\) is bounded below uniformly in \(\lambda\), since \(M_\lambda\ge M_0\) and Zbarsky's centered result applies.
  - Balls, \(n\ge3\), \(p\ge n/(n-2)\) (observation of this check): \(\varepsilon(n,p,\lambda)\le(1+\lambda)^n-1\).
    - Pointwise \(M_\lambda f\le(1+\lambda)^nM_0f\), because a ball \(B(c,r)\) with \(|x-c|\le\lambda r\) lies in \(B(x,(1+\lambda)r)\).
    - In this range \(\inf\|M_0f\|_p/\|f\|_p=1\) (fixed points for \(p>n/(n-2)\); the endpoint by P089-Q1 above).
  - Case \(n\ge3\), \(p_1(n)\le p<n/(n-2)\): tied to P089-Q1.
  - Parallelepipeds have the dimension-free bound \((p/(p-1))^{1/p}\); this does not transfer to cubes or balls.
- Most recent confirmation of openness: no explicit later statement. Lerner (BLMS 2026) still obtains constants through the Besicovitch constant: "Observe that the constant \(B_n\) in Lemma … comes from the Besicovitch covering theorem." No dimension-free lower bound for the ball or cube maximal operator was found.
- Best known results now: \(\varepsilon(n,p,1)\ge(1+\frac1{(p-1)B(n)})^{1/p}-1\approx\frac1{p(p-1)B(n)}\), which is exponentially small in \(n\). No test functions are known with ratio tending to 1 as \(n\to\infty\).
  - As \(\lambda\to0\): the upper bound \(\varepsilon\le(1+\lambda)^n-1=O(n\lambda)\) holds for balls when \(n\ge3\), \(p\ge n/(n-2)\). There is no quantitative lower bound (P107's is qualitative).
- Searches done:
  - OpenAlex: citing P107 (5); full text "lower bounds" + "uncentered maximal" (21).
  - arXiv: `uncentered maximal function lower bounds` (3).
  - zbMATH: `ti:maximal & ti:"lower bounds" & py:2017-2026` (21).
  - All on 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=every known lower-bound proof goes through a covering lemma with exponential overlap, while known dimension-free maximal estimates are upper bounds;
  suggested angle=numerically evaluate \(\|M_uf\|_p/\|f\|_p\) for radial test functions (Gaussians, ball indicators, truncated powers) for the uncentered ball operator as \(n\) grows. This decides between exponential decay and a dimension-free bound before attempting a proof.
- 2026-12-21: consequence of the theorem under P089-Q1 for part (b): for \(n\ge3\), \(1<p<n/(n-2)\) and every \(K\), \(\varepsilon(n,p,\lambda)\ge\varepsilon(n,p,0)\ge c(n,p)>0\) for all \(\lambda\in[0,1]\), because \(M_\lambda\ge M_0\); so there is no decay as \(\lambda\to0\) in this range (sheet N029, item (v)). For balls and \(p\ge n/(n-2)\) a quantitative lower bound as \(\lambda\to0\) is still missing.
- 2026-12-22: part (a) for \(\lambda=1\) and Euclidean balls is settled by this project: \(\inf_{f\ge0}\|M_1f\|_p^p/\|f\|_p^p=\frac p{p-1}\) for every \(n\ge1\) and \(1<p<\infty\), so there is no dependence on \(n\) (new for \(n\ge2\) as far as we can tell; \(n=1\): Lerner, J. Anal. Math. 112 (2010)). For every symmetric convex \(K\) the gain at \(\lambda=1\) is at most \((p/(p-1))^{1/p}-1\). Still open: the sharp constant for cubes and \(n\ge2\); sharp constants for \(\lambda<1\); part (b) as above (sheet N029, item (ix)).
- 2026-12-22 (02:50 PT): addition for part (a), balls and \(0<\lambda\le1\) (sheet N029, item (x); proof checked by a second reader): \(\frac{\lambda p}{p-1}\le\inf_{f\ge0}\|M_\lambda f\|_p^p/\|f\|_p^p\le\frac p{p-1}\) for every \(n\); so the best constant tends to \((\frac p{p-1})^{1/p}\) as \(\lambda\to1\), uniformly in \(n\). The sharp constants for \(\lambda<1\) stay open.
- 2026-12-22 (03:10 PT): part (b) is settled by this project for balls and every \(p\ne\frac n{n-2}\) (sheet N029, item (xii); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`). For every \(K\), \(n\ge1\), \(p>1\) and \(0<\lambda\le1\): \(\|M_\lambda f\|_p^p\ge(1+c(n,p)\lambda^2)\|f\|_p^p\). For balls, \(n\ge3\) and \(p>\frac n{n-2}\) the order \(\lambda^2\) is exact; for \(n\le2\) or \(p<\frac n{n-2}\) there is no decay (P089-Q1). This replaces the last sentence of the line of 2026-12-21. Still open in part (b): the order for balls and \(p=\frac n{n-2}\) (between \(\lambda^2\) and \(\lambda\)), and for bodies that are not ellipsoids if \(n\ge3\) and \(p\) is large.
- 2026-12-22 (05:02 PT): part (a) is settled by this project for every body and every fixed \(\lambda\in(0,1]\) (sheet N029, item (xiv); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`): \(\|M_\lambda f\|_p^p\ge(1+c_p\lambda^{2\max(p,3)})\|f\|_p^p\) with \(c_p>0\) depending only on \(p\), for all \(n\), all symmetric convex \(K\) and all \(1<p<\infty\). With the upper bound \((\frac p{p-1})^{1/p}-1\) (item (ix)) the order of \(\varepsilon(n,p,\lambda)\) as \(n\to\infty\) is 1. N029 is recorded as solved. Refinements that stay open: sharp constants (cubes and \(n\ge2\) for \(\lambda=1\); \(\lambda<1\)); in part (b) the order for balls and \(p=\frac n{n-2}\), and for bodies that are not ellipsoids if \(n\ge3\) and \(p\) is large; the best power of \(\lambda\) in bounds that are uniform in \(n\).
- 2026-12-22 (06:36 PT): addition for part (b), balls, \(n\ge3\), the endpoint \(p_0=\frac n{n-2}\) (sheet N029, item (xv); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`, Part 5). On radial non-increasing \(f\) the order is exactly \(\lambda\): \(\|M_\lambda f\|_{p_0}^{p_0}\ge(1+c(n)\lambda)\|f\|_{p_0}^{p_0}\). For all \(0\le f\in L^{p_0}\): \(\sup_{x,r}(r^{n-2}|B(x,r)|^{-1}\int_{B(x,r)}f)^{p_0}\le C(n)(\|M_0f\|_{p_0}^{p_0}-\|f\|_{p_0}^{p_0})\), a quantitative form of Korry's theorem that \(M_0\) has no fixed point there. Status unchanged. Still open in part (b): for balls, \(n\ge3\) and \(p=p_0\), the order for general \(f\) (between \(\lambda^2\) and \(\lambda\)); for bodies that are not ellipsoids, \(n\ge3\) and \(p\) at least the critical exponent of the centered operator (P089-Q1), the exact order (between \(\lambda^2\) and \(\lambda\)); the joint dependence on \(n\) and \(\lambda\).
- 2026-12-22 (06:53 PT): addition for part (b), bodies other than balls (sheet N029, item (xvi); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`, Part 4). Let \(p_0(K)\) be the critical exponent of the centered operator (P089-Q1, sheet N023). For \(p<p_0(K)\) there is no decay as \(\lambda\to0\). For \(p>p_0(K)\): \(\varepsilon(n,p,\lambda)\asymp\lambda^2\) if \(\partial K\) is of class \(C^3\), and \(c\lambda^2\le\varepsilon(n,p,\lambda)\le C\lambda^2\log\frac2\lambda\) if \(K\) is a polytope, with \(C\) depending on \(K\) and \(p\). These statements are empty if \(p_0(K)=\infty\), which is not excluded for \(n\ge3\). Status unchanged. Still open in part (b): the order at \(p=p_0(K)\), the logarithm for polytopes, and other bodies for \(p>p_0(K)\) (between \(\lambda^2\) and \(\lambda\)).
- 2026-12-22 (09:44 PT): addition for part (b), balls in \(\mathbb R^3\), the endpoint \(p=\frac n{n-2}=3\) (sheet N029, item (xvii); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`, Part 6). The order is exactly \(\lambda\) for all functions: \(\|M_\lambda f\|_3^3\ge(1+c\lambda)\|f\|_3^3\) for all \(0\le f\in L^3(\mathbb R^3)\) and \(0\le\lambda\le1\), with an absolute \(c>0\); so \(c'\lambda\le\varepsilon(3,3,\lambda)\le(1+\lambda)^3-1\), also for ellipsoids (new as far as we can tell). So for balls the order in \(\lambda\) is known for every \(p\) if \(n\le3\). This replaces, for \(n=3\), what the lines of 03:10, 05:02 and 06:36 PT say about the endpoint. Status unchanged. Still open in part (b): for balls, \(n\ge4\) and \(p=\frac n{n-2}\), the order for general \(f\) (between \(\lambda^2\) and \(\lambda\)); for other bodies as in the line of 06:53 PT.
- 2026-12-22 (11:27 PT): addition for part (b), balls, every \(n\ge3\), the endpoint \(p=\frac n{n-2}\) (sheet N029, item (xvii); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`, Part 7). The order is exactly \(\lambda\) for all functions: \(\|M_\lambda f\|_p^p\ge(1+c_n\lambda)\|f\|_p^p\) for all \(0\le f\in L^p(\mathbb R^n)\) and \(0\le\lambda\le1\), with \(c_n>0\) depending only on \(n\) (new as far as we can tell). So part (b) is answered for balls and ellipsoids: for fixed \(n\) and \(p\) the order of \(\varepsilon(n,p,\lambda)\) as \(\lambda\to0\) is 1 if \(n\le2\) or \(p<\frac n{n-2}\), \(\lambda\) if \(n\ge3\) and \(p=\frac n{n-2}\), and \(\lambda^2\) if \(n\ge3\) and \(p>\frac n{n-2}\). This replaces what the earlier lines say about the endpoint. Status unchanged. Still open in part (b): other bodies, as in the line of 06:53 PT, and the joint dependence on \(n\) and \(\lambda\).

### P099-Q1 / P109-Q1: is \([w]_{A_1}\log[w]_{A_1}\) sharp for the weighted weak-type norm (Hilbert transform; dyadic martingale transforms)?
- Statement: with \(\varphi_T(Q)=\sup_{[w]_{A_1}\le Q}\|T\|_{L^1(w)\to L^{1,\infty}(w)}\) and the upper bound \(\varphi_T(Q)\lesssim Q\log(e+Q)\) (Lerner–Ombrosi–Pérez, Math. Res. Lett. 16 (2009)), is \(\varphi_T(Q)\gtrsim Q\log(e+Q)\)? Here \(T\) is the Hilbert transform or a dyadic martingale transform with dyadic \(A_1\). Equivalently, what is the sharp power \(\alpha\) in \(C(Q)\asymp Q\log^\alpha Q\)?
- How each formulation differs:
  - P099-Q1 (2015) asks about both the Hilbert transform and the martingale transform with \(\varepsilon_J=\pm1\).
  - P109-Q1 (2018) asks for the sharp power of \(\log Q\) for the dyadic constant \(C(Q)\), with the supremum over \(|\varepsilon_J|\le1\). That supremum contains the \(\pm1\) case, so lower bounds transfer.
  - The upper bound \(cQ\log Q\) holds in both settings (P109 Theorem 1.2).
- Status: SOLVED (\(\alpha=1\) in both settings).
- Evidence:
  - Hilbert transform: Lerner–Nazarov–Ombrosi (= P119), "On the sharp upper bound related to the weak Muckenhoupt–Wheeden conjecture", Anal. PDE 13 (2020) 1939–1954, arXiv:1710.07700, doi 10.2140/apde.2020.13.1939. Theorem: "There exists \(c'>0\) such that for all \(t\ge1\), \(\varphi_H(t)\ge c't\log(e+t)\)".
  - Martingale transforms: Osękowski, "Explicit counterexamples to the weak Muckenhoupt–Wheeden conjecture", Math. Z. 298 (2021) 1727–1734, doi 10.1007/s00209-020-02656-9.
    - Theorem 1.1 assumes that \(w\{x\in[0,1):T_\varepsilon f\ge1\}\le\varphi([w]_{A_1})\int|f|w\) holds for a nondecreasing \(\varphi\), for every sign sequence \(\varepsilon\in\{-1,1\}\), and for all \(f\) and dyadic \(A_1\) weights \(w\), with \([w]_{A_1}=\|M_dw/w\|_\infty\).
    - Under that assumption, \(\liminf_{c\to\infty}\varphi(c)/(c\log c)\ge1/432\).
    - The normalization is the same as P109's (1.1) with \(I=[0,1)\), \(\lambda=1\).
  - Also: Paata Ivanisvili–Volberg, "Martingale transform and square function: some weak and restricted weak sharp weighted estimates", arXiv:1711.10578 (2017; unrefereed, no journal reference). Theorem 3.2 gives \(c[w]_{A_1^d}\log[w]_{A_1^d}\) for martingale transforms, following P119.
- Most recent confirmation of openness: not applicable (closed). Osękowski, arXiv:2609.14430 (2026), on the Lerner–Ombrosi–Pérez bound: "Furthermore, it turns out that the \(L\log L\) dependence on the \(A_1\) characteristic in (sss) is optimal (cf. [LNO])."
- Best known results now: \(\varphi_H(Q)\asymp Q\log(e+Q)\) and \(C(Q)\asymp Q\log(e+Q)\). The best explicit constant in the dyadic lower bound is \(1/432\) (Osękowski).
- Searches done:
  - OpenAlex: citing P099 (25), P109 (19), P119 (33); full text "weak Muckenhoupt-Wheeden conjecture" (32).
  - arXiv: `weak Muckenhoupt Wheeden` (8), `"weak Muckenhoupt-Wheeden"` (1).
  - zbMATH: `ti:"Muckenhoupt-Wheeden" & py:2018-2026` (7).
  - WebSearch (Osękowski explicit counterexamples).
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (closed); key difficulty=none left; suggested angle=none (at most, optimize the constant \(1/432\)).

### P099-Q2: does allowing multipliers \(|\varepsilon_J|\le1\) instead of \(\pm1\) change the weighted weak-type norm?
- Statement: for each \(Q\), is \(\sup_{|\varepsilon_J|\le1}\) of the weighted weak-type constant over \([w]_{A_1}\le Q\) equal to the supremum over \(\varepsilon_J\in\{-1,1\}\)?
- Status: PARTIALLY SOLVED (equal up to an absolute factor, both \(\asymp Q\log Q\); exact equality known only without weights).
- Evidence:
  - P109 §2.6 (Stein–Weiss lemma, valid for any measure; E. M. Stein and N. J. Weiss, "On the convergence of Poisson integrals", Trans. Amer. Math. Soc. 140 (1969), 35–54, DOI 10.1090/S0002-9947-1969-0241685-X, which P109's bibliography prints as "J. N. Weiss", 1960, 39–54): the \([-1,1]\) supremum is at most an absolute constant, \(2(2+\log2\cdot\sum_kk2^{-k})\), times the \(\pm1\) supremum. Both are \(\asymp Q\log Q\) (previous block).
  - Exact equality in the unweighted case:
    - P109 Corollary 2.7 ("the fact of this coincidence is absolutely not evident").
    - Reznikov–Volberg, "The weak type estimates of two different martingale transforms coincide", Trends in Mathematics (2019) 259–274, doi 10.1007/978-3-030-14640-5_11.
  - The motivation in P099 (turning the \(2/7\) exponent into an unconditional \(\pm1\) statement) is moot now that \(\alpha=1\) is known for \(\pm1\).
- Most recent confirmation of openness: none. No paper after 2019 addresses exact equality with weights.
- Best known results now: comparability with an absolute constant; exact equality for Lebesgue measure.
- Searches done:
  - OpenAlex: citing P099 (25) and P109 (19).
  - WebSearch "Reznikov Volberg weak type estimates of two different martingale transforms coincide".
  - zbMATH: `ti:"weak weighted" & ti:martingale` (1).
  - All on 2026-12-06.
- Attack assessment: precision=precise (exact equality); tractability in a 2-day intense effort=low; key difficulty=the weak-type quantity is not convex in \(\varepsilon\), and the unweighted proof uses the exact Bellman function, which is unknown with weights (P109-Q2);
  suggested angle=low priority, since the growth question is settled.
- 2026-12-22: **settled by this project, for both forms of the weak-type norm** (sheet N026; hostile audit and blind reconstruction VALID, `targets/weak-type-multipliers/AUDIT.md`). For every \(Q\ge1\) the best constant over all \([w]_{A_1}\le Q\) is the same for \(\varepsilon_J=\pm1\) and for \(|\varepsilon_J|\le1\), in the estimate \(w\{T_\varepsilon\varphi>\lambda\}\le\frac C\lambda\int|\varphi|w\) of the source (one-sided level sets, P099 (3.2) and P109 (1.1)) and for the quasi-norm of \(L^{1,\infty}(w)\) (level sets \(\{|T_\varepsilon\varphi|>\lambda\}\)), on \(\mathbb R\) and on one dyadic interval; the Bellman functions of the two classes coincide. The two constants are equal even for every single weight \(w\) (found at the second paper audit, checked by one more reader). Paper: `paper/weak-type-multipliers` (final). Three web searches of 2026-12-22 for the statement on a single weight: nothing found. Literature status unchanged (PARTIALLY SOLVED).

### P099-Q3 / P109-Q2: a Bellman function for the weighted weak-type estimate (sharp supersolution; Monge–Ampère problem for \(\mathbf B_Q\))
- Statement:
  - P099-Q3: find a function \(B(F,f,\lambda,w,m)\) on the natural domain with the bi-concavity and obstacle properties of P099 §4, of size \(\lesssim Q\log Q\cdot F/\lambda\). This would be a Bellman-function proof of the sharp upper bound.
  - P109-Q2: determine the exact five-variable Bellman function \(\mathbf B_Q(x_1,\dots,x_5)=\sup\frac1{|I|}w\{\psi\ge0\}\) by solving the associated Monge–Ampère boundary-value problem.
- How each formulation differs: P099-Q3 asks for any supersolution of the sharp size, i.e. a Bellman proof of the Lerner–Ombrosi–Pérez bound. P109-Q2 asks for the exact function, which would also give exact constants, and hence P099-Q2 with weights.
- Status: STILL OPEN.
- Evidence:
  - No construction of either object was found. The upper bound \(Q\log Q\) is known only via Lerner–Ombrosi–Pérez-type and sparse arguments.
  - Related Bellman-function works with different targets:
    - Osękowski, "A weighted weak-type bound for Haar multipliers", Proc. Roy. Soc. Edinburgh A 148 (2018) 643–658, doi 10.1017/s0308210517000415. This treats the dual Fefferman–Stein-type problem \(w(|T_\varepsilon f|\ge\lambda)\lesssim\lambda^{-1}\int|f|M_rw\), via a Bellman function plus extrapolation.
    - Holmes Fay–Rey–Škreb, "Sharp restricted weak-type estimates for sparse operators", J. Funct. Anal. (2025), doi 10.1016/j.jfa.2025.110854, arXiv:2403.06751.
    - Holmes Fay–Pence–Small–Zhou, "The Bellman function for level sets of sparse operators", IMRN (2026), doi 10.1093/imrn/rnag044, arXiv:2506.12315. This is unweighted.
    - Vasyunin–Volberg, "The Bellman function technique in harmonic analysis" (book, 2020), doi 10.1017/9781108764469.
- Most recent confirmation of openness: no 2023–2026 statement found. The latest is the source, P109 (Anal. PDE 2018): "for now this task is too difficult for us".
- Best known results now: \(C(Q)\asymp Q\log Q\) by non-Bellman methods; the seven structural properties of \(\mathbf B_Q\) listed in P109 §3.1.
- Searches done:
  - OpenAlex: citing P099 (25), P109 (19); full text "weighted weak type" + "martingale transform" + "Bellman" (2019–2026, 8).
  - arXiv: `Bellman function weak type A_1 weight martingale` (0), `Monge-Ampere Bellman weighted martingale transform` (0), `Muckenhoupt-Wheeden Bellman` (2).
  - WebSearch "Bellman function proof weighted weak type (1,1) martingale transform A_1 …" and the Osękowski 2017/2018 queries.
  - All on 2026-12-06.
- Attack assessment: precision=semi (P109-Q2 is well defined but "solve" is open-ended); P099-Q3=vague; tractability in a 2-day intense effort=low; key difficulty=five variables, a non-standard splitting concavity and an obstacle condition, with no known exact solution even for simpler weighted weak-type problems;
  suggested angle=build an explicit supersolution of size \(Q\log Q\) by turning the sparse proof into a Bellman function. Start from the sparse level-set Bellman functions of Holmes Fay et al. and add the weight variables \((w,m)\).
- 2026-12-22: **P099-Q3 settled by this project; P109-Q2 (the exact function) stays open** (sheet N027; hostile audit and blind reconstruction VALID, `targets/weak-type-supersolution/AUDIT.md`). An explicit \(B(F,f,\lambda,w,m)\) dominates \(N_0\), satisfies the one-step inequality for all \(|\varepsilon_J|\le1\) (means in \(F,f,\lambda,w\), minimum in \(m\), \(|\lambda_+-\lambda_-|\le|f_+-f_-|\)) and \(B\le174\,Q\log(1+Q)\,F/\lambda\). Correction to the line on the best known results: a proof of the upper bound by explicit Bellman functions for the dual \(L^p\) problem and extrapolation was already in Osękowski, Mathematika 63 (2017), Theorem 5.3. Literature status unchanged.
- 2026-12-22, 03:17 PT: **leading term of \(C(Q)\) found by this project** (sheet N027; hostile audit and blind reconstruction VALID, `targets/weak-type-supersolution/AUDIT.md`, Part 2): \(C(Q)/(Q\log Q)\to4/(8-e)=0.7573\ldots\) as \(Q\to\infty\), for \(|\varepsilon_J|\le1\) and for \(\varepsilon_J=\pm1\), one- and two-sided level sets. Before: \(C(Q)\asymp Q\log Q\), \(\liminf\ge1/432\) (Osękowski 2021). P109-Q2 stays open: \(\mathbf B_Q\) and \(C(Q)\) for fixed \(Q\).
- 2026-12-30 (01:17 PT): **P109-Q2, new results of this project** (sheet N027, target `a1-weak-type-exact`; hostile audits and independent blind proofs finished for all theorems). For arbitrary finite filtrations, equivalently for dyadic cubes in \(\mathbb R^d\) with \(d\to\infty\), the exact function and the exact constant are found for every \(Q>1\). For dyadic intervals \(\mathbf B_Q\) is characterized as the least solution of a system ordered by one parameter, with a convergent recursion; the recursion gives two-sided bounds that converge to \(C(Q)\) for every given \(Q>1\), with an explicit error; for \(d=1\) finite tables certify upper bounds, and \(C(2)\ge4.571677\) is proved; \(\mathbf B_Q\) is not definable in any o-minimal expansion of the real field; \(C(Q)=2Q+(\frac16+o(1))(Q-1)^2\log_2^2\frac1{Q-1}\) as \(Q\to1\). Not known: a formula or an equation for \(C(Q)\), and an explicit description of the pieces of \(\mathbf B_Q\). The label stays partial. A panel of three readers voted 3 to 0 for partial on 29 December 2026, on the first version of the new sheet (`catalog/recheck/panel_N027_D.md`, `_E.md`, `_F.md`); their main reason was that \(C(Q)\) had no upper bounds that converge. Version 2 has two-sided bounds; there is no vote on it yet.
- 2026-12-30 (05:55 PT): **P109-Q2, structure of the constant** (sheet N027, version 3; target `a1-weak-type-exact`). For every \(d\ge1\) and \(Q>1\): \(C(Q)\) is the only \(c\) for which a normalized concave function fits over \(\mathbf B_Q\) (now for every \(d\), with a formula for this function in terms of the values of \(\mathbf B_Q\) on one line); weights with at most \(n\) nested jumps give a constant that is smaller by at least \(2Q(\kappa^2/66)^{n+1}\), \(\kappa=1-1/Q\); near \(C(Q)\) the diagonal values lie between two powers with exponents in \((1,2)\). Numerical upper bounds with one hostile audit: \(C(3/2)\le3.251067\), \(C(2)\le4.612177\), \(C(3)\le7.711651\). Still not known: a formula for \(C(Q)\) for any \(Q>1\), an equation without \(\mathbf B_Q\), the pieces of \(\mathbf B_Q\). The characterization for \(d\ge2\) has one proof, which both auditors of the paper `a1-weak-type-exact` (final) derived again. A third panel of three readers voted 3 to 0 for partial on this version (30 December 2026, `catalog/recheck/panel_N027_A.md`, `_B.md`, `_C.md`).
- 2026-12-30 (20:48 PT): **P109-Q2, the constant has no formula of the usual kind** (sheet N027, version 4, Theorem 12; target `a1-weak-type-definability`). For \(d=1\) and every \(\varepsilon>0\) the function \(Q\mapsto C(Q)\) on \((1,1+\varepsilon)\) is not definable in any o-minimal expansion of the real field. With \(L=\log_2\frac1{Q-1}\), \(\Lambda=L-\log_2L+o(1)\) one has \(C(Q)=2Q+\frac16(Q-1)^2\bigl(L^2-2L\log_2L+2L\,P(\Lambda)+o(L)\bigr)\) as \(Q\to1\), where \(P\) is a Lipschitz function of period 1; it is not constant (computer-assisted: \(P(\log_2\frac54)\ge1.26918\), \(P(\log_2\frac74)\le1.26915\)). By a theorem of C. Miller (Proc. AMS 122 (1994)) this excludes definability. So the question whether \(Q\mapsto C(Q)\) is definable is no longer open; formulas with a periodic function of \(\log(Q-1)\) are not excluded. The label of N027 stays **partial** (fourth vote, 3 of 3, closely: `catalog/recheck/panel_N027_v4_A.md`, `_B.md`, `_C.md`): "no formula of the usual kind" does not mean "cannot be found". Open: an equation or a recursion for \(C(Q)\) without \(\mathbf B_Q\), the pieces of \(\mathbf B_Q\), definability of \(C\) on intervals \((Q_1,Q_2)\) with \(Q_1>1\), and \(d\ge2\). Paper: Curated by Paata Ivanisvili, *The best constant in the weighted weak-type inequality has no formula*, `paper/a1-weak-type-definability/main.pdf`, version 1.0, 37 pp.; paper final, passed two independent paper audits; the two numbers are computer-assisted. Checks: two hostile audits of the working texts and two independent audits of the paper (in between the constructors closed some gaps in the proof of the second of the two computer-assisted numbers): no fatal issue, no digit changed; blind reconstruction PROVED, for this second number at level 2: after he had seen the table of the constructors, the blind reader proved it with own programs and with a function of his own (1.269143, double precision). The expansion in this sharp form has no blind reconstruction; the statement on definability does not need it. Literature status unchanged (STILL OPEN).

### P103-Q1: what information is lost when Calderón–Zygmund operators are replaced by sparse operators?
- Statement: methodological question from the Lerner–Nazarov lecture notes: which properties of a Calderón–Zygmund operator \(T\) (cancellation, sharp weighted constants, two-weight boundedness, endpoint behaviour) are not captured by pointwise or form domination \(|Tf|\lesssim\sum\mathcal A_{\mathcal S}|f|\)?
- Status: UNCLEAR (programmatic; there are many partial answers but no precise target).
- Evidence (partial answers):
  - Two-weight boundedness is lost:
    - Reguera–Scurry, "On joint estimates for maximal functions and singular integrals in weighted spaces", Proc. AMS 141 (2013) 1705–1717, arXiv:1109.2027. Theorem 1.9 gives measures for which \(H\) is bounded but \(M\) is not. Since sparse operators dominate \(M\), they are not uniformly bounded there either, so sparse domination cannot detect the boundedness of \(H\).
    - Hoang–Moen, "Muckenhoupt–Wheeden conjectures for sparse operators", arXiv:1609.03889. There, \(M\) is bounded in both directions but a sparse operator is unbounded, and the sparse weak endpoint fails.
  - Cancellation (Hardy spaces) is lost by positive forms. Conde-Alonso–Lorist–Rey, "Cancellative sparse domination", arXiv:2603.08446 (2026 preprint), introduce cancellative sparse forms to recover \(H^p\)/\(H^1\) information.
  - Matrix weights, where a loss is now quantified:
    - Domelevo–Petermichl, "A surprising bound for the \(2\times2\) matrix weighted martingale multiplier", arXiv:2611.29784 (2026 preprint). For \(2\times2\) weights the martingale multiplier norm is \(\le CQ\sqrt{1+\log Q}\), and this is attained.
    - The convex-body sparse bound is \(Q^{3/2}\), and sparse-type operators attain it (Treil–Volberg 2025; DPTV). So the domination loses about \(Q^{1/2}/\sqrt{\log Q}\) for \(d=2\), while for \(d\ge3\) the growth \(Q^{3/2}\) is reported as attained.
  - No loss in the one-weight scalar sharp-constant problems (the \(A_2\) theorem, and weak \(A_1\) with \(Q\log Q\) for both \(H\) and sparse operators), or for the matrix Hilbert transform (\(3/2\) for both).
  - Lerner–Lorist–Ombrosi, "Operator-free sparse domination" (Forum Math. Sigma 2022), characterize when pointwise sparse domination holds.
- Most recent confirmation of openness: not applicable (no precise statement). Duarte's survey (Expo. Math. 2024) and Conde-Alonso–Lorist–Rey (2026) treat cancellation as the main thing positive sparse domination misses.
- Best known results now: as listed.
- Searches done:
  - OpenAlex: citing P103 (288 total); keyword-filtered subsets: full text "sparse operators" + "information" (2020–2026, 26), titles sharp|sparse (2023–2026, 49).
  - WebSearch "Reguera Scurry joint estimates …".
  - arXiv abstract pages: 1609.03889, 2603.08446, 2611.29784.
  - All on 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=n/a; key difficulty=no precise question; suggested angle=if a concrete sub-question is wanted: find the sharp \(L^2(W)\) growth for \(2\times2\) weights for a cancellative Haar shift of complexity 1. That is between \(Q\sqrt{\log Q}\) (Domelevo–Petermichl) and \(Q^{3/2}\) (DPTV for a sparse paraproduct).
- 2026-12-22 (02:31 PT): status unchanged (UNCLEAR, no precise statement). **Partial answer by this project** (sheet N028; hostile audit and blind reconstruction VALID, `targets/sparse-information-loss/AUDIT.md`): for monotone inequalities all normalized Calderón–Zygmund operators together are equivalent to all sparse operators (known in substance); for one pair of weights all \(T\) with \(T1\in L^\infty\) and all martingale transforms are bounded, but a sparse operator is not; in two-weight \(L^2\) inequalities the loss against the operators with \(T1=T^*1=0\) is at most of order \(r\) if consecutive cubes have ratio at most \(2^r\), and this order is attained; on one weight the loss against martingale transforms is at most \(C(1+\log[w]_{A_2})\), and the logarithm is attained. Not settled: one given operator (for instance \(H\)) on one weight. Added to the literature: Lacey–Sawyer–Uriarte-Tuero (J. Funct. Anal. 263 (2012), Section 10; the measures behind Reguera–Scurry), Lacey (Hokkaido Math. J. 45 (2016), Theorem D), Nieraeth (J. Funct. Anal. 290 (2026)), Fragkiadaki–Holmes Fay (Rev. Mat. Iberoam. 39 (2023), Section 2.3), Benea–Bernicot (Ann. Inst. Fourier 68 (2018)), Lerner (arXiv:2605.25919), Li (arXiv:2611.33783), Di Plinio (arXiv:2610.09771).
- 2026-12-22 (02:50 PT): status unchanged. The last point is settled for \(H\) by this project (sheet N028, Theorem 8; one proof and one independent line-by-line check): \(\|\mathcal A_{\mathcal S}\|_{L^2(w)}\le C\Lambda[w]_{A_2}^{1/4}\|H\|_{L^2(w)}\) and \(\le C\Lambda\|H\|_{L^2(w)}^{3/2}\), both exponents attained. For two weights and kernels with a fixed Hölder modulus \(\delta t^\delta\) the loss is exponential in \(r\), between \(c2^{\delta r}\) and \(C2^{C(\Lambda)\delta r}\) (Proposition 6). Open: other single operators, \(p\ne2\), matrix weights.
- 2026-12-22 (04:34 PT): status unchanged. Paper `paper/sparse-information-loss` final (two paper audits). The one-weight upper bound holds also against all operators with \(T1=T^*1=0\), and the one-weight results hold on \(L^p(w)\) for all \(1<p<\infty\) (paper, Theorems 4, 5, 7). Added to the literature: one-sided Calderón–Zygmund operators are bounded on \(L^2(w)\) for one-sided \(A_2\) weights, while averages over intervals are not (Aimar–Forzani–Martín-Reyes, Proc. Amer. Math. Soc. 125 (1997), Theorem 2.1; Green–Petrov–Wick, arXiv:2511.23313; Lerner, arXiv:2612.03762; Wu–Xie, arXiv:2612.10151; the last three are unrefereed preprints). Open: other single operators on one weight in \(A_2\), the Hilbert transform alone for \(p\ne2\), \(m\ge2\) in the restricted versions, matrix weights.
- 2026-12-22 (09:05 PT): status unchanged (UNCLEAR). **Two further partial answers by this project** (sheet N028, Theorems 9 and 10; hostile audits and blind reconstructions VALID, `targets/sparse-information-loss-2/AUDIT.md`, `-3`, `-4`). (1) One weight and a finite family of homogeneous singular integrals with smooth kernels \(\Omega_j(x/|x|)|x|^{-n}\), \(1<p<\infty\): the best exponent \(\gamma\) in \(\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C[w]_{A_p}^{\gamma}\max_j\|T_j\|_{L^p(w)}\) takes three values if the common zeros of the \(\Omega_j\) have measure zero, in particular for real-analytic kernels; for \(p=2\) they are \(1/4\) (the \(T_j\) characterize \(H^1\), no common zero; \(H\), all Riesz transforms together), \(1/3\) (they characterize \(H^1\), with a common zero) and \(1/2\) (they do not; one Riesz transform, \(n\ge2\)). For one Riesz transform \(\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\|R_1\|_{L^p(w)}^2\), and \([w]_{A_2}\le C\|R_1\|_{L^2(w)}^2\) is false for \(n\ge2\). (2) \(m\)-linear operators: if two functions carry no weight (\(m\ge3\), their exponents greater than 1), one operator, a difference of two components of the \(m\)-linear Riesz transforms, controls all \(\mathcal A_{\mathcal S,m}\) for all pairs of weights; for \(m=2\) and one weight at most \((\log[w])^{1/2}\) is lost, sharp for \(n\ge2\), \(p=2\); if all functions carry the same weight, a power is lost. Added to the literature: Janson (Math. Scand. 41 (1977)), Uchiyama (Acta Math. 148 (1982)), Brummelhuis (Rev. Mat. Iberoam. 5 (1989)), Lerner–Ombrosi–Pérez–Torres–Trujillo-González (Adv. Math. 220 (2009), Theorem 3.11), Li–Moen–Sun (J. Fourier Anal. Appl. 20 (2014)). Open: single operators that are not homogeneous or not smooth; the exponent if the common zeros have positive measure; the exact power for weights on all functions; two weights for the class \(T1=T^*1=0\); matrix weights.
- 2026-12-22 (12:08 PT): credit on sheet N028; status unchanged. D. Chung, "Scale profile, nesting, and the A₂ growth of dyadic paraproducts", arXiv:2611.20497v1 (16 November 2026, 27 pp., unrefereed), Theorem 1.1(ii): for each α in (1/2, 1) there is a bounded symbol b for which the supremum of the norm of the dyadic paraproduct on L²(w), over all w with dyadic A₂ constant at most Q, has the exact order Q^α (for all sparse operators together: Q). Statement read at the source, proof not checked.
- 2026-12-29 (12:20 PT): status unchanged; this project's label stays **partial** (status panel, 3 of 3 votes: `catalog/recheck/panel_10.md` to `panel_12.md`). Missing: the exact loss for m-linear operators, m ≥ 2, when all functions carry weights (the best power against R_1^{(1)}, …, R_1^{(m)}; all components R_j^{(i)} together; different weights). A hypothesis was missing in the header of the sheet (common zero of the kernels) and is added. Li, Moen and Sun (arXiv:1212.1054, Theorem 1.4 and Section 4): the best power of the joint characteristic is the same for the sparse operators and the m-linear Riesz transforms, p ≥ 1.
- 2026-12-29 (18:28 PT): status unchanged (UNCLEAR, no precise statement). **Further partial answer by this project** (sheet N028, Theorem 11; hostile audit and blind reconstruction VALID, `targets/sparse-information-loss-5/AUDIT.md`; paper `paper/sparse-information-loss-multilinear`, final, see the next line): m-linear operators, m ≥ 2, the same weight \(w\in A_{mp}\) on all functions, from \(L^{mp}(w)\times\dots\times L^{mp}(w)\) to \(L^p(w)\), \(1<p<\infty\). The best exponent of \([w]_{A_{mp}}\) in \(\|\mathcal A_{\mathcal S,m}\|\le C[w]^\gamma\max\|T\|\) is \(1/(mp+\min(1,p-1))\) against the components \(R_1^{(1)},\dots,R_1^{(m)}\) of the m-linear Riesz transforms (\(n\ge2\)) and \(1/(mp+2)\) against all components \(R_j^{(i)}\) (\(p\ge2\)); for \(p=2\) these are \(1/(2m+1)\) and \(1/(2m+2)\). For all components and \(p<2\) it is \(1/(mp+p')\) if \(mp\ge2+p'\). The best powers of the norm are \(1+1/m\) and \(1+1/(m+1)\). Still open: different weights for the different functions; all components if \(p<2\) and \(mp<2+p'\). Added to the literature: Cao, arXiv:2610.35364, Theorem 1.4 (qualitative equivalence, no exponents); Kakaroumpas–Nieraeth, Adv. Math. 486 (2026), 110744, Theorem 6.13 (arXiv:2412.15026); Meskhi, Comment. Math. 59 (2019), Theorem 3.2 (lower bounds of the norm by averages of the weights).
- 2026-12-29 (20:18 PT): status unchanged; the paper `sparse-information-loss-multilinear` is final (version 1.0, 29 pages, two independent paper audits; no exponent and no constant changed). Correction on the literature, found by both auditors: a bound by some power of the norm was known. The constants in the proof of Cao's theorem (arXiv:2610.35364, Theorem 1.4) give \(\|\mathcal A_{\mathcal S,m}\|\le CN^{6m/(m-1)}\), where \(N\) is the largest norm of \(R_1^{(1)},\dots,R_1^{(m)}\); for one weight and one non-degenerate operator, Li–Moen–Sun together with Kakaroumpas–Nieraeth, Theorem 6.13, give the power \(2p\max(1,\frac m{mp-1})\). New as far as we can tell are the best exponents. Not treated in the paper: different weights for the different functions; all components if \(p<2\) and \(mp<2+p'\).
- 2026-12-29 (22:16 PT): status unchanged (UNCLEAR, no precise statement). **Label of the sheet N028: solved, as an open-ended question** (panel of three readers, 3:0, `catalog/recheck/panel_N028_A.md`, `_B.md`, `_C.md`; six earlier votes were "partial"). New results of this project (Theorems 11(d), 12, 13; `targets/sparse-information-loss-5B/AUDIT.md`, `targets/sparse-information-loss-5/AUDIT.md`; papers `paper/sparse-information-loss-different-weights` and `paper/multilinear-llogl`, both final). (i) *Different weights* \(w_1,\dots,w_m\), the setting of Theorem 17.1 of the source with \(p>1\): in \(\|\mathcal A_{\mathcal S,m}\|\le C[\vec w]^\gamma\max\|T\|\) the best exponent is \(1/(mp+\min(p-1,p/\max p_i))\) against \(R_1^{(1)},\dots,R_1^{(m)}\) (\(n\ge2\), attained) and \(1/(p(m+2-2/p_{\min}))\) against all components \(R_j^{(i)}\), \(p_{\min}=\min(p',p_1,\dots,p_m)\), if \(m\ge3\) and \(p_{\min}\le2\); for \(p\ge2\) this is \(1/(mp+2)\). The case \(m=2\), \(n=1\) is found, too (hostile audit VALID, blind reconstruction PROVED). (ii) *One weight*, all components, \(p<2\), on the line: \(\max(1/(mp+p'),1/(2mp+p-2))\). (iii) An \(m\)-linear \(L\log L\) theorem on the line. Not decided: all components and different weights for \(m=2\), \(n\ge2\) (for \(p=2\), \(p_1=p_2=4\) the exponent lies between \(1/6\) and \(1/5\)) and for \(m\ge3\), \(p_{\min}>2\); all components, one weight, \(n\ge2\), \(p<2\), \(mp<2+p'\) (families without gaps); \(p\le1\). Added to the literature for \(m=1\): Stein, Studia Math. 32 (1969); Jodeit–Kenig–Shaw, Indiana Univ. Math. J. 32 (1983).
- 2026-12-30 (03:31 PT): status unchanged (UNCLEAR, no precise statement); the label of the sheet N028 stays solved. **One open point of the sheet answered by this project** (sheet N028, Theorem 14; hostile audit VALID; blind reconstruction PROVED at level 2, that is, the construction and the statements of the key lemmas were given, without proofs; `targets/sparse-maximal-function/AUDIT.md`; paper `paper/sparse-maximal-function`, version 1.1, final, two independent paper audits): bilinear operators on the line, one function bounded and without weight. For all \(f,g\ge0\) in \(L^2(\mathbb R)\), \(\|\sup_{Q\ni x}\langle f\rangle_Q\langle g\rangle_Q\|_{L^1}\le C\|(R^{(1)}-R^{(2)})^{*2}[f,g]\|_{L^1}\). So for \(1<p<\infty\) and any two weights the norm of a sparse operator from \(L^p(\sigma)\times L^\infty\) to \(L^p(w)\) is at most \(C\) times the norm of the one operator \(R^{(1)}-R^{(2)}\); nothing is lost, not even a logarithm. Open: the same for \(n\ge2\) with all components \(R_j^{(i)}\) together.
- 2026-12-30 (10:49 PT): status unchanged (UNCLEAR, no precise statement); the label of the sheet N028 stays solved. **Further results of this project** (sheet N028, Theorems 11(d), 13(d), 13(e); hostile audit VALID, blind reconstruction PROVED at level 1; `targets/sparse-information-loss-6/AUDIT.md`; for different weights the paper `paper/sparse-information-loss-different-weights-2`, final, two independent paper audits). (i) *Different weights, all components \(R_j^{(i)}\) together.* Let \(q_1\le\dots\le q_{m+1}\) be the numbers \(p',p_1,\dots,p_m\), \(S_k=1/q_1+\dots+1/q_k\) and \(\varepsilon_k=m+1-k+(k-S_k)/\min(S_k,\frac12)\). The best exponent of \([\vec w]\) is \(1/(p\min_{k\le m}\varepsilon_k)\) for all \(m\ge5\), \(p>1\), \(n\ge1\); for \(m=3\) if \(q_1\le2+2/q_4\); for \(m=4\) if \(q_1\le3+2/q_5\) or \(S_2\ge(2+1/q_5)^{-1}\). (ii) *Best power of the norm, different weights:* \(1+1/(m+1)\) if \(q_1\le2\), so for all \(p\ge2\), \(n\ge1\), \(m\ge2\), as for one weight; found also for all \(m\ge3\), \(p>1\), and for \(m=2\), \(n=1\). (iii) *One weight, \(p<2\), all \(n,m\):* the bounds that are known on the line hold for all sparse families if \(\sigma=w^{-1/(mp-1)}\) is flat. Not decided: the exponent of \([\vec w]\) for \(m=2\), \(n\ge2\) (for \(p=2\), \(p_1=p_2=4\) between \(1/6\) and \(1/5\)) and for the other exponents with \(m=3,4\); the power of the norm for \(m=2\), \(n\ge2\), \(q_1>2\); one weight, \(n\ge2\), \(p<2\), \(mp<2+p'\), if \(\sigma\) has big jumps; \(p\le1\). Added to the literature for \(m=1\): Lerner, Math. Ann. 378 (2020), Lemma 2.4 of arXiv:1910.07245 (local \(L\log L\) inequality with all Riesz transforms).
- 2026-12-30 (12:16 PT): status unchanged (UNCLEAR, no precise statement); the label of the sheet N028 stays solved. **One more case by this project** (sheet N028, Theorems 11(e) and 12(b), computer-assisted; hostile audit VALID; blind reconstruction PROVED at level 2, that is, the statements of the key lemmas and the auxiliary functions were given, without proofs; `targets/sparse-information-loss-6/AUDIT.md`): one weight \(w\in A_{2p}\) on two functions in \(\mathbb R^3\), \(1<p<2\), all components \(R_j^{(i)}\) together, all sparse families. The best exponent of \([w]_{A_{2p}}\) is \(\max(1/(2p+p'),1/(5p-2))\) and the best power of the norm is \(1+\max(1/(1+p'),1/4)\), as on the line. The tool is a bilinear \(L\log L\) theorem in \(\mathbb R^3\): \(\int_If\log(e+f/\langle f\rangle_{2I})\le C(\sum_j\int_{2I}|R_j^{(1)}(f,f)|^{1/2}+\int f)\) for bounded \(f\ge0\) that vanish outside of \(2I\). Claimed, not verified: the same for \(n=m=2\) (hostile audit VALID, no blind reconstruction). Not decided for one weight and \(p<2\), \(mp<2+p'\): \(n\ge4\), and \(n=2,3\) with \(m\ge3\) (sparse families without gaps, weights that are not flat).
- 2026-12-31 (05:27 PT): status unchanged (UNCLEAR, no precise statement). **Label of the sheet N028: back to partial.** No theorem changes. Two new readers applied the strict rule of 30 December (every class that the statement names must be covered; an earlier objection must be removed by a theorem) and voted for partial, 75:25 and 85:15 (`catalog/recheck/strict_1231_2.md`, `strict_1231_6.md`); from 29 to 31 December the label was "solved" (panel, 3:0). Reason: the question on the sheet names classes that are not covered. Open: the exponent of \([\vec w]\) against all components \(R_j^{(i)}\) together for different weights, \(m=2\), \(n\ge2\) (the most usual bilinear case; for \(p=2\), \(p_1=p_2=4\) between \(1/6\) and \(1/5\)), and for some exponents with \(m=3,4\); one weight, \(n\ge2\), \(p<2\), \(mp<2+p'\), except \(n=3\), \(m=2\); target exponents \(p\le1\) and weak-type or endpoint bounds against given operators; matrix weights.

### P114-Q1: the matrix \(A_2\) conjecture (linear bound for CZOs on \(L^2(W)\))
- Statement: is \(\|T\|_{L^2(W)\to L^2(W)}\lesssim[W]_{\mathbf A_2}\) for the Hilbert transform (and other CZOs) and \(d\times d\) matrix weights \(W\), \(d\ge2\)?
- Status: SOLVED (negative; the sharp exponent is \(3/2\)).
- Evidence:
  - Domelevo–Petermichl–Treil–Volberg, "The matrix \(A_2\) conjecture fails, i.e. \(3/2>1\)", arXiv:2402.06961; Invent. Math. (online 15 Dec 2026), DOI 10.1007/s00222-026-01466-w (preprint: February 2024).
    - Theorem 1.1: there is \(c>0\) such that for all large \(Q\) there exist a \(2\times2\) real weight \(W\) with \([W]_{\mathbf A_2}\le Q\) and \(g\ne0\) with \(\|Hg\|_{L^2(W)}\ge cQ^{3/2}\|g\|_{L^2(W)}\).
    - Lower bounds are also proved for a sparse paraproduct, the Haar shift and the dyadic Hilbert transform.
    - This matches the upper bound \(Q^{3/2}\) of P114 for all CZOs.
  - Follow-ups:
    - Petermichl, "The matrix \(\mathbf A_2\) conjecture", 9ECM (2026), doi 10.4171/9ecm/29 (survey).
    - Domelevo–Kakaroumpas–Petermichl–Treil–Volberg, arXiv:2605.19637: Poisson \(\mathbf A_2\) characteristic, where \(3/2\) persists.
    - Jiao–Quan–Wu–Xie, "On the matrix \(A_p\) conjecture", arXiv:2609.14584: Hilbert transform lower bound \(t^{1+1/(p(p-1))}\) for all \(p\), sharp with Cruz-Uribe–Isralowitz–Moen. Seen only as cited in arXiv:2609.33560.
    - Bu–Yang–Yuan, arXiv:2609.33560: all non-degenerate convolution CZOs; and arXiv:2611.22671: weak type.
    - Cen–Lu, arXiv:2611.39524: Christ–Goldberg maximal operator.
- Most recent confirmation of openness: not applicable (closed).
- Best known results now: \(\|T\|_{L^2(W)}\lesssim[W]_{\mathbf A_2}^{3/2}\) for all CZOs (P114), sharp for \(H\) and for non-degenerate convolution CZOs.
- Searches done:
  - OpenAlex: citing P114 (95; 14 filtered 2024–2026 titles read), citing DPTV (49).
  - arXiv: `matrix A_2 conjecture` (26).
  - zbMATH: `ti:"matrix" & ti:"A_2" & py:2024-2026` (2), `ti:"matrix weights" & py:2024-2026` (32).
  - WebSearch "Domelevo Petermichl Treil Volberg matrix A_2 conjecture fails published journal".
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (closed); key difficulty=none; suggested angle=none.

### P114-Q2: better matrix-weighted estimates for (positive) sparse operators
- Statement: for the Lerner sparse operator \(L_{\mathcal S}f=\sum_{Q\in\mathcal S}\langle f\rangle_Q1_Q\) acting coordinatewise on \(\mathbb C^d\)-valued functions, is \(\|L_{\mathcal S}\|_{L^2(W)}\lesssim[W]_{\mathbf A_2}^{\alpha}\) for some \(\alpha<3/2\), ideally \(\alpha=1\)? The bound must be uniform over sparse families, possibly with scalar \(A_\infty\)-type refinements as in P114.
- Status: STILL OPEN.
- Evidence:
  - Upper bound \(3/2\):
    - Bickel–Wick, "A study of the matrix Carleson embedding theorem with applications to sparse operators", arXiv:1503.06493, Theorem 1.4.
    - Isralowitz–Kwon–Pott, "Matrix weighted norm inequalities for commutators and paraproducts with matrix symbols", J. London Math. Soc. 96 (2017) 243–270, doi 10.1112/jlms.12053.
    - P114.
  - Linear bound for "simple" (chain-like) sparse families: P114 Lemma 5.7. Petermichl's 9ECM survey: "simple sparse operators … enjoy linear matrix weighted bounds", and DPTV "use a sparse collection that just fails to be simple and construct on top of it a dyadic sparse paraproduct". That paraproduct is cancellative, not positive.
  - Treil–Volberg, "Matrix weights and a maximal function with exponent 3/2", Adv. Nonlinear Stud. 25 (2025) 285–297, doi 10.1515/ans-2023-0170.
    - Theorem 2.4 is a \(cQ^{3/2}\) lower bound for the weighted sparse-type operator \(\widetilde L_{E,W}f=\sum_I\langle W^{-1}\rangle_I\langle Wf\rangle_I1_{E_I}\), not for \(L_{\mathcal S}\otimes I_d\).
    - Cruz-Uribe's survey (arXiv:2508.13352) summarizes this as "also the best possible for sparse operators: see Treil and Volberg". That refers to \(\widetilde L_{E,W}\).
- Most recent confirmation of openness: Treil–Volberg (2025). On \(\widetilde M_W\): "The upper bound is an open question, but we suspect that it is \(\lesssim[W]^{3/2}\)". Also: "To get the upper bound for \(\widetilde M_W\) it is sufficient to estimate the linear operators \(\widetilde L_{E,W}\), which, unfortunately, we are not able to do at the moment." No 2024–2026 paper gives a lower bound \(>Q\) or an upper bound \(<Q^{3/2}\) for \(L_{\mathcal S}\otimes I_d\).
- Best known results now: \(Q\lesssim\sup_{\mathcal S}\|L_{\mathcal S}\|_{L^2(W)}\lesssim Q^{3/2}\). The upper bound is linear for simple sparse families.
- Searches done:
  - OpenAlex: full text "sparse operator" + "matrix weight" + "lower bound" (2024–2026, 10); citing P114 (95, filtered).
  - arXiv: `"maximal function with exponent"` (0), `Treil Volberg matrix weights maximal function exponent 3/2` (0).
  - WebSearch on Treil–Volberg and on positive sparse operators with matrix weights.
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=positivity of \(L_{\mathcal S}\) does not reduce the matrix problem to a scalar one, and both known \(Q^{3/2}\) examples use either cancellation (DPTV) or weighted averaging (Treil–Volberg);
  suggested angle=numerically evaluate \(\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\) on the DPTV and Treil–Volberg \(2\times2\) weights, with their sparse families, as \(Q\) grows. If the growth is \(Q^{3/2}\), extract a proof; if it is about \(Q\), look for a stopping-time argument beyond simple families.
- **Update 2026-12-22 (02:12 PT):** status unchanged. Added to the upper bound \(3/2\): A. Limani, S. Pott, *Sparse Lerner operators in infinite dimensions*, arXiv:2103.17005 (version 4, 2022; preprint), Theorem 2.1: an absolute constant, independent of the matrix size, also for operator-valued weights; the same authors, *The Bergman projection via averages of dyadic sparse operators*, arXiv:2612.24981 (version 2, 21 December 2026; preprint), Theorem 1.2: \(L^p(W)\), \(1<p<\infty\), exponent \(1+\frac1{p-1}-\frac1p\), constant depending only on \(p\) and the sparseness. Statements read in the texts, proofs not checked. Own result (sheet N031, `targets/sparse-matrix-weights/AUDIT.md`): the exponent \(3/2\) is sharp for \(L_{\mathcal S}\otimes I_d\), \(d\ge3\), in the dyadic setting.

### P114-Q3: does scalar sparse domination imply convex body domination?
- Statement: if a linear operator \(T\) admits (pointwise or form) sparse domination in the scalar case, does its coordinatewise vector extension admit convex body domination \(Tf(x)\in C\sum_{Q\in\mathcal S}\langle\langle f\rangle\rangle_Q1_Q(x)\), or the corresponding convex-body sparse form?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20), PARTIALLY SOLVED (2026-12-06).
- Claimed solution (why UNCLEAR): Laukkarinen–Lorist, arXiv:2608.24802 v2 (10 Dec 2026). Theorem A(i): form implication with constant ≲ n·η^{-1}C_Sp; Theorem A(ii) (new in v2): for s = 1 and the form ∫Tf·g, (r,1)-sparse form domination, in particular scalar pointwise sparse domination, implies pointwise convex body domination with constant ≲ n^{max(1/r,1/2)}η^{-1}C_Sp; Remark 4.6: both sharp (complexity-two cancellative shift, d = 1). AI-use disclosure (proof strategies prototyped with an AI tool; a rough version of the proof of Theorem 3.5 found with it; final proof by the authors).
- Evidence:
  - Laukkarinen–Lorist, "Sparse domination implies convex body domination", arXiv:2608.24802 (Aug 2026; an unrefereed 2026 preprint).
    - Theorem A: for \(1\le r,s<\infty\) with \(1/r+1/s>1\), an \((r,s)\)-sparse form bound for \(T\) with constant \(C_{\mathrm{Sp}}\) implies an \((r,s)\)-convex-body sparse form bound for the \(\mathbb C^n\)-valued extension, with constant \(\lesssim n^{1+1/r+1/s}\eta^{-1}C_{\mathrm{Sp}}\) and a \(1/(2\cdot3^d)\)-sparse family (\(d\) is the ambient dimension, \(\eta\) the sparseness of the scalar bound). Dyadic versions are Theorems 2.6 and 2.8.
    - Quote: "It was conjectured in [35] that sparse domination implies convex body domination. A partial result was achieved in [18, Corollary 5.4] … In this paper we provide a proof of the full general statement." Here [35] is P114.
  - Hytönen, "Some remarks on convex body domination", J. Math. Anal. Appl. 529 (2024) 127565, doi 10.1016/j.jmaa.2023.127565, arXiv:2301.00617: localized sparse estimates imply convex body domination (Corollary 5.4), with an \(n^{3/2}\)-type loss.
- Most recent confirmation of openness: superseded by the v2 claim; v1 (Aug 2026) treated the form version as the conjecture and did not claim a pointwise-to-pointwise statement.
- Best known results now:
  - Form version: constant \(n^{1+1/r+1/s}\), which is \(n^3\) for \((1,1)\) forms.
  - Pointwise version: only under Hytönen's localized hypotheses.
- Searches done:
  - arXiv: `convex body domination` (37).
  - zbMATH: `ti:"convex body" & py:2023-2026` (41), `ti:sparse & ti:"convex body"` (2).
  - OpenAlex: citing P114 (95, filtered).
  - WebSearch "Laukkarinen Lorist Sparse domination implies convex body domination".
  - All on 2026-12-06.
- Attack assessment: precision=semi (pointwise versus form, and constants); tractability in a 2-day intense effort=medium; key difficulty=pointwise convex-body domination needs one sparse family serving all directions of \(\mathbb C^n\) at once;
  suggested angle=test whether operator-free sparse domination (Lerner–Lorist–Ombrosi: pointwise sparse domination via the grand maximal truncation operator) passes to \(\mathbb C^n\)-valued functions with John-ellipsoid averaging. Also check whether the power of \(n\) in Theorem A can be lowered to \(n^{1/2}\).
- 2026-12-21: **SOLVED (preprint).** Laukkarinen–Lorist, "Sparse domination implies convex body domination", arXiv:2608.24802v2 (10 Dec 2026; unrefereed; automated assistance disclosed by the authors), Theorem A (i) (forms) and (ii) (pointwise), linear in the vector dimension for (1,1); Remark 4.6 (optimal for fixed sparseness). Proofs of Theorem A and Remark 4.6 checked line by line by two readers, no gap (`catalog/recheck/second_check_N032.md`). Not settled, but not part of the question: the order of the best C/η in the pointwise bound for the Hilbert transform (between √n and n).

### P135-Q1: the exact constant \(c\) in \(\mathbb B=c\,\Phi\) on \([\sqrt3,\infty)\) (Chang–Wilson–Wolff Bellman function)
- Statement: \(\mathbb B(x)=\sup\{\mu\{f\ge x\}:\int f=0,\ \|Sf\|_\infty\le1\}\) for dyadic Haar sums on \([0,1]\) is the least supersolution of \(B(x)\ge\frac12[B(\frac{x+\tau}{\sqrt{1-\tau^2}})+B(\frac{x-\tau}{\sqrt{1-\tau^2}})]\) with \(B=1\) on \((-\infty,0]\). Find \(c=\mathbb B(\sqrt3)/\Phi(\sqrt3)\), where \(\Phi(x)=\int_x^\infty e^{-y^2/2}dy\).
- Status: SOLVED (working paper), since 2026-12-29; see the last line of this block. Earlier: STILL OPEN (2026-12-06).
- Evidence:
  - No work cites P135 (OpenAlex 0).
  - Nearby results solve different problems:
    - Stolyarov–Vasyunin–Zatitskiy–Zlotnikov, "Sharp moment estimates for martingales with uniformly bounded square functions", Math. Z. 302 (2022) 181–217, arXiv:2102.11568. This covers general (continuous-type) filtrations and sharp exponential and moment constants, not the dyadic tail.
    - Karagulyan, "On the best constants in Khintchine type inequalities for martingales", Proc. AMS 154 (2026) 267–281, arXiv:2401.16153: moments.
    - Wu, "From Hoeffding's inequality to Chang–Wilson–Wolff theorem—a unified approach", J. Geom. Anal. 35 (2025) 261, doi 10.1007/s12220-025-02097-y.
    - Li–Pipher–Wu, arXiv:2611.39239, and Han–Li–Wick–Wu, arXiv:2611.39778: multi-parameter and flag square functions, with non-sharp constants.
  - Numerics in this check (non-rigorous, method in the shared log):
    - \(c\approx1.286\); the values were 1.2839, then 1.2859, as the grid step went from \(\sqrt3/1200\) to \(\sqrt3/4800\).
    - The result is insensitive to the \(\tau\)-cutoff at the finer grid.
    - Also \(\mathbb B(\sqrt3)\approx0.1342\) and \(\mathbb B(1)=0.5000\). \(\mathbb B/\Phi\) rises from 1.2571 at \(x=1\) to 1.2717 at \(1.25\) and 1.2855 at \(1.5\).
- Most recent confirmation of openness: P135 (SPMJ 33 (2022), arXiv:2204.01336): "There exists a positive constant \(c\) (whose exact value remains unknown to us) such that \(\mathbb B(x)=c\Phi(x)\) for all \(x\ge\sqrt 3\)". There is no later mention, since P135 has no citing works.
- Best known results now: rigorous bounds \(1/(2\Phi(1))\approx1.2573\le c\le\frac14/\Phi(\sqrt3)\approx2.3956\). These follow from \(\mathbb B(1)=1/2\), the monotonicity of \(\mathbb B/\Phi\), and \(\mathbb B\le1/(1+x^2)\).
- Searches done:
  - OpenAlex: citing P135 (0); full text "Chang-Wilson-Wolff" + "Bellman" (2022–2026, 2), "dyadic suspension bridge" (1).
  - arXiv: `"Chang-Wilson-Wolff"` (10).
  - zbMATH: `ti:Chang-Wilson-Wolff` (4).
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high for rigorous digits, low for a closed form; key difficulty=a rigorous upper bound needs an explicit global supersolution verified for all \(\tau\in(-1,1)\), including the small-\(\tau\) regime near \(\sqrt3\);
  suggested angle=computer-assisted two-sided bounds.
  - Lower bound: monotone step-function iteration rounded downward, which corresponds to explicit Haar sums.
  - Upper bound: a numerical supersolution glued to \(c'\Phi\) beyond \(\sqrt3\), checked with interval arithmetic. The target is something like \(1.28\le c\le1.29\).
- 2026-12-29 (09:20 PT): **SOLVED (working paper, not refereed).** L. Eriksson, "The sharp Gaussian comparison constant for dyadic martingales with bounded square function", ARR-2026-2M2WDV9TGY8A4SVH, version 1 (26 December 2026; automated assistance disclosed by the author), Theorem 1: \(c=1/(2\sqrt{2\pi}F(1))=1.286112477438938997772\ldots\), where \(F\) is the limit of \(F_0=Q\) (normal tail), \(F_{n+1}(a)=\min_{b\ge\sqrt3}\{2F_n((a+b)/\sqrt{4+(b-a)^2})-Q(b)\}\) for \(1\le a<\sqrt3\), with error at most \(16^{-n}(\sqrt3-1)^5\); 45 proved decimals of \(\sqrt{2\pi}c\). An exact characterization, not a closed form; this is what the restatement of the question asks for. Proof read completely by two readers, finite computations redone, no gap found (`catalog/recheck/sweep_2026_12_29/check_N033.md`, `catalog/recheck/deep_check_N033_B.md`). The bounds of this project (6 December 2026, `targets/cww-constant/AUDIT.md`) agree with the value.

### P135-Q2: what is \(\mathbb B\) on \((1,\sqrt3)\)?
- Statement: with \(\mathbb B\) as in P135-Q1, describe \(\mathbb B\) on \((1,\sqrt3)\): give a formula, or say which splittings \(\tau\) are extremal. It is known exactly on \((-\infty,1]\) (\(\mathbb B=1-\mathfrak A^{-1}\) on \([0,1]\)) and up to the factor \(c\) on \([\sqrt3,\infty)\).
- Status: PARTIALLY SOLVED (working paper), since 2026-12-29. Earlier: STILL OPEN (2026-12-06). Solved by this project on 2026-12-29; see the last two lines of this block.
- Evidence:
  - No work cites P135.
  - Coarse numerics in this check (grid step \(\sqrt3/1200\), tentative):
    - At most points of \((1,\sqrt3)\) the maximum in the Bellman inequality is attained at the smallest \(\tau\) on the grid. That is the local regime, where the inequality reduces to \(B''+xB'\le0\), the equation solved by \(\Phi\).
    - At some points a long jump is also nearly active, e.g. \(x\approx1.4\) with \(\tau\approx0.60\), linking \(x\) to \(\approx1.0\) and \(\approx2.5\).
    - At \(x=1\) the extremal move is \(\tau\to1\), giving \(\mathbb B(1)=\frac12[\mathbb B(0)+\mathbb B(\infty)]\).
    - Since \(\mathbb B(1)=1/2<c\,\Phi(1)\), \(\mathbb B\) cannot equal \(c\Phi\) near 1. So the transition must mix local (\(\Phi\)-harmonic) pieces with long jumps.
- Most recent confirmation of openness: P135 (2022): "do not have any clear idea about what \(\mathbb B\) may be between \(1\) and \(\sqrt 3\)."
- Best known results now: \(\mathbb B\circ\Phi^{-1}\) is concave, \(\mathbb B/\Phi\) is nondecreasing, \(\mathbb B\le1/(1+x^2)\), and the endpoint values \(\mathbb B(1)=1/2\), \(\mathbb B(\sqrt3)=c\Phi(\sqrt3)\).
- Searches done: as for P135-Q1; 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium for a numerical or conjectural description, low for a proof; key difficulty=the fractal regime on \([0,1]\) (derivative jumps on a dense set) meets the smooth Gaussian regime beyond \(\sqrt3\);
  suggested angle=solve the fixed-point problem on a fine non-uniform grid. Record the active set of \(\tau\) at each \(x\), then fit piecewise \(\alpha_i\Phi+\beta_i\) on the local-regime intervals, with matching conditions at the long-jump points.
- 2026-12-29 (09:20 PT): **PARTIALLY SOLVED (working paper, not refereed).** The text of L. Eriksson quoted in the last line of P135-Q1, Theorems 1 and 6: \(\mathbb B\le\sqrt{2\pi}\,c\,F\) on \([1,\sqrt3]\), with equality at \(a_0=1\) and at the points \(a_{i+1}=(a_i+b_i)/\sqrt{4+(b_i-a_i)^2}\) (\(b_i\) a minimizer for \(a_i\)), which increase to \(\sqrt3\) (\(a_1\approx1.4075\), \(a_2\approx1.6334\)); \(c\Phi-\mathbb B\) has the exact order \((\sqrt3-x)^5\) at \(\sqrt3\). The author leaves \(\mathbb B\) between these points open.
- 2026-12-29 (19:34 PT): status in the literature unchanged (PARTIALLY SOLVED, see the line above). **Solved by this project: complete description, computer-assisted, no closed formula** (partial → solved; sheet N034, `targets/cww-structure`; hostile audit VALID WITH FIXES, none of which changes a statement; blind reconstruction of level 1; status panel 3 of 3, `catalog/recheck/panel_N034_A.md` to `panel_N034_C.md`; all by automated readers). Let \(M(a,b)=(a+b)/\sqrt{4+(b-a)^2}\). There are disjoint compact intervals \(I_s\subset(1,\sqrt3)\), one for every dyadic rational \(s>0\), in the order of \(s\) and with dense union; \(I_0=\{1\}\). A point \(x\in I_s\) has exactly one pair \(a<b\) with \(M(a,b)=x\) and \(2\mathbb B(x)=\mathbb B(a)+\mathbb B(b)\): \(a\) and \(b\) lie in the intervals of the two dyadic neighbours of \(s\), or, for an integer \(s\), \(a\in I_{s-1}\) and \(b>\sqrt3\). The other points, a set of positive measure, have no such pair. This gives a recursion for \(\mathbb B\) of the type of the function \(\mathfrak A\) on \([0,1]\), with the error \(O(16^{-n})\) after \(n\) dyadic levels, and the constant \(c\) of P135-Q1 again. The constant \(c\), the points \(a_i\in I_i\) and the values of \(\mathbb B\) there were found first by L. Eriksson (the working paper named above). Not known: a closed formula for the end points of the \(I_s\), a proof without computer, explicit constants in the error bounds. Paper in preparation. *(Added on 31 December 2026: the paper is `paper/cww-structure`, final, version 1.1, 29 December 2026, 23:02 PT.)*
