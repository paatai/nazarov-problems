Curated by Paata Ivanisvili

# INTEGRATION — N028, target `sparse-information-loss-5`

29 December 2026, 18:28 PT, by the integrator. All files are in the shared folder `integration/n028/` with the same relative paths as in the repository. Nothing was committed or pushed.

The label of N028 stays **partial**. New readers of a status panel should decide whether the exact one-weight result changes it. Different weights for the different functions, the setting of Theorem 17.1 of the source, are still open.

## (a) `problems.yaml`: complete new entry N028

Changed fields: `our_status` (item (5), the sentence on single checks, the list of open points), `short_title`, `status_refs` (three new items at the end), `papers` (one more), `target`, `recorded`, `recorded_commit`. All other fields are copied from the entry of commit 17c220ff8.

```yaml
- id: N028
  slug: what-information-is-lost-when-calder-n-zygmund-o
  title: what information is lost when Calderón–Zygmund operators are replaced by sparse operators?
  area: Weighted inequalities, Bellman functions and dyadic analysis
  catalog_ids:
  - P103-Q1
  source: 'Lerner–Nazarov, Intuitive dyadic calculus: the basics, Expositiones Mathematicae 37, no. 3, 225-265 (2019), arXiv:1508.05639'
  source_short: Lerner–Nazarov
  year: 2015
  literature_status: UNCLEAR
  solution_citation: ''
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the question has no single precise form; several precise versions of it are answered. (1) All operators together: nothing is lost. An inequality that depends only on |f₁|, …, |f_m|, and monotonically and quasi-subadditively on |T[f₁, …, f_m]|, holds uniformly for all normalized m-linear Calderón–Zygmund operators if and only if it holds uniformly for all m-linear sparse operators (known in substance: Theorem 13.2 of the source and smoothed sparse operators). (2) Two weights: the cancellation is lost. There are positive, locally bounded weights σ, w on ℝⁿ for which f ↦ T(fσ) is bounded from L²(σ) to L²(w) with one constant for all normalized T with T1 = 0 and for all martingale transforms, while one sparse operator is unbounded. If consecutive cubes of the sparse family have ratio of sides at most 2^r, then the norm of the sparse operator is at most C·r times the supremum over all T with T1 = T*1 = 0 (normalized by L² norm, size constant and Dini integral), and the order r is attained; for kernels with a fixed Hölder modulus the factor is exponential in r. (3) One weight, class of operators: ‖A_S‖_{L²(w)} ≤ CΛ(1 + log₂[w]_{A₂}) sup‖T‖_{L²(w)}, supremum over the martingale transforms of the lattice of S, or over all normalized T with T1 = T*1 = 0 (Λ = Carleson constant), and the logarithm is attained; the same on L^p(w), 1 < p < ∞. (4) One weight, one operator or a finite family T₁, …, T_M with smooth homogeneous kernels Ω_j(x/|x|)|x|^(−n): the best exponent γ in ‖A_S‖_{L^p(w)} ≤ C[w]_{A_p}^γ max‖T_j‖_{L^p(w)} is found for all 1 < p < ∞ if the common zeros of the Ω_j have measure zero, in particular for real-analytic Ω_j. For p = 2 it is 1/4 if 1, T₁, …, T_M characterize the Hardy space H¹ and the Ω_j have no common zero (the Hilbert transform H; all Riesz transforms together), 1/3 if they characterize H¹ and have a common zero, and 1/2 if they do not characterize H¹ (one Riesz transform R₁, n ≥ 2). In terms of the norm alone: ‖A_S‖ ≤ C‖H‖^(3/2) and, for n ≥ 2, ‖A_S‖ ≤ C‖R₁‖² on L^p(w), both sharp. (5) m-linear operators: the number of functions without weight decides. If two functions carry no weight and have exponents greater than 1 (m ≥ 3), then for all pairs of weights the norm of the sparse operator A_{S,m} is at most C times the norm of one operator, a difference of two components of the m-linear Riesz transforms; for this class of inequalities nothing is lost, and the question is answered completely. For m = 2 and one weight at most the factor (log[w])^(1/2) is lost against two such components, sharp for n ≥ 2, p = 2. If all functions carry the same weight w ∈ A_{mp} (m ≥ 2, from L^{mp}(w) × … × L^{mp}(w) to L^p(w)), a power of [w] is lost, and the exact exponent is found for the two natural families: 1/(mp + min(1, p−1)) against the m components of the m-linear Riesz transforms in the first coordinate (n ≥ 2, 1 < p < ∞), and 1/(mp+2) against all components in all coordinates together (n ≥ 1, p ≥ 2); for p = 2 these are 1/(2m+1) and 1/(2m+2). In terms of the largest norm N of the family alone: ‖A_{S,m}‖ ≤ C·N^(1+1/m)·log(e+N) in the first case and ‖A_{S,m}‖ ≤ C·N^(1+1/(m+1)) in the second one, both powers sharp. For all components and p < 2 the exponent is 1/(mp+p′) if mp ≥ 2+p′, p′ = p/(p−1); otherwise there are bounds from both sides. (2)–(5) are new as far as we can tell. Known before: the two-weight loss for the Hilbert transform alone (Lacey–Sawyer–Uriarte-Tuero, Reguera–Scurry); the bound C‖T‖² for one operator whose Ω has no zeros (contained in a theorem of Nieraeth). The statement on a fixed Hölder modulus has one proof and one independent line-by-line check, and passed two audits of the paper; the version of (3) for p ≠ 2 has one proof and one independent check; two side statements of (4) that have one proof and no blind reconstruction are marked on the sheet; in (5), for one weight on all functions, the first power of the logarithm, and for p > 2 the bound C·N^(1+1/(m+1)) without a logarithm, have one proof and one independent check (with weaker logarithms they passed the hostile audit and the blind reconstruction). Open: single operators that are not homogeneous or not smooth; (4) if the common zeros have positive measure; in (5): different weights for the different functions (the main reason why the answer is called partial); for the same weight on all functions the exponent against all components if p < 2 and mp < 2+p′; whether the root of the logarithm is needed against all bilinear Riesz transforms together; the pairs of weights for which all T with T1 = T*1 = 0 are bounded; matrix weights'
  openness_file: catalog/openness/A2_weights.md
  status_refs:
  - label: 'M. C. Reguera, J. Scurry, Proc. Amer. Math. Soc. 141 (2013); H bounded but M unbounded: two-weight boundedness is lost'
    url: https://doi.org/10.1090/s0002-9939-2012-11474-1
    locator: Thm 1.9
  - label: 'M. T. Lacey, E. T. Sawyer, I. Uriarte-Tuero, J. Funct. Anal. 263 (2012); the measures behind this example: a Cantor measure and point masses at the zeros of its Hilbert transform'
    url: https://doi.org/10.1016/j.jfa.2012.04.019
    locator: Section 10
  - label: 'M. T. Lacey, Hokkaido Math. J. 45 (2016); two-weight strong type: all Calderón–Zygmund operators together are equivalent to all sparse operators'
    url: https://doi.org/10.14492/hokmj/1470139402
    locator: Thm D
  - label: Z. Nieraeth, J. Funct. Anal. 290 (2026); the same equivalence on one Banach function space (after Rutsky), even for one non-degenerate operator T, with the factor C‖T‖²
    url: https://doi.org/10.1016/j.jfa.2025.111209
    locator: Thms 1.2, A
  - label: T. Hytönen, C. Pérez, Anal. PDE 6 (2013); mixed A₂–A_∞ bounds; [w]_{A₂} ≤ C‖T‖_{L²(w)} is false
    url: https://doi.org/10.2140/apde.2013.6.777
    locator: Thm 1.3; (1.5)
  - label: V. Fragkiadaki, I. Holmes Fay, Rev. Mat. Iberoam. 39 (2023); a sparse operator is the sum of a dyadic paraproduct, its adjoint and a martingale transform
    url: https://doi.org/10.4171/rmi/1400
    locator: Section 2.3
  - label: J. M. Conde Alonso, E. Lorist, G. Rey, arXiv preprint (2026); cancellative sparse forms recover H^p information
    url: https://arxiv.org/abs/2603.08446
    locator: Thms A, D
  - label: A. K. Lerner, arXiv preprint (2026); if T1 = 0, the averages in the sparse bound can be replaced by mean oscillations
    url: https://arxiv.org/abs/2605.25919
    locator: Thm 1.1
  - label: J. Li, arXiv preprint (2026); bilinear sparse bound with mean oscillations in both entries, equivalent to T1, T*1 ∈ L^∞
    url: https://arxiv.org/abs/2611.33783
    locator: Thm 1.2
  - label: 'K. Domelevo, S. Petermichl, arXiv preprint (2026); 2×2 matrix weights: sharp order Q(1+log Q)^{1/2}, below the convex-body Q^{3/2}'
    url: https://arxiv.org/abs/2611.29784
    locator: Thms 1–2
  - label: 'P. Honzík, A. K. Lerner, arXiv preprint (December 2026, unrefereed); rough homogeneous kernels: sharp power 3/2 of the A₂ characteristic, while sparse forms can give only the power 2'
    url: https://arxiv.org/abs/2612.32143
    locator: Thm 1; §7
  - label: S. Kakaroumpas, Trans. Amer. Math. Soc. 375 (2022); two-weight bounds for all sparse square functions do not imply that H is bounded
    url: https://doi.org/10.1090/tran/8524
    locator: Prop. 1.8
  - label: 'A. K. Lerner, arXiv preprint (December 2026, unrefereed); one-sided operators are bounded on L²(w) for one-sided A₂ weights, averages over intervals are not (qualitative theorem: Aimar–Forzani–Martín-Reyes 1997)'
    url: https://arxiv.org/abs/2612.03762
    locator: Thm 1.1; Section 1
  - label: A. W. Green, L. Petrov, B. D. Wick, arXiv preprint (2025, unrefereed); first quantitative one-sided A₂ theorem; sparse operators do not satisfy one-sided bounds
    url: https://arxiv.org/abs/2511.23313
    locator: Thm 1; Section 1
  - label: S. Janson, Math. Scand. 41 (1977); the necessary condition for singular integrals T₁, …, T_M to characterize H¹, and the minimal number of operators; this condition separates the exponents on one weight
    url: https://doi.org/10.7146/math.scand.a-11708
    locator: Thm 5; Cor. 4
  - label: A. Uchiyama, Acta Math. 148 (1982); the same condition is sufficient
    url: https://doi.org/10.1007/BF02392729
    locator: Cor. 2
  - label: A. K. Lerner, S. Ombrosi, C. Pérez, R. H. Torres, R. Trujillo-González, Adv. Math. 220 (2009); multiple weights; bounded m-linear Riesz transforms force the condition for multiple weights
    url: https://doi.org/10.1016/j.aim.2008.10.014
    locator: Thm 3.11
  - label: K. Li, K. Moen, W. Sun, J. Fourier Anal. Appl. 20 (2014); sharp bounds of m-linear sparse operators by the characteristic of the weights
    url: https://doi.org/10.1007/s00041-014-9326-5
    locator: Thm 1.4 (arXiv:1212.1054)
  - label: M. Cao, arXiv preprint (2026); the m-linear sparse operators are uniformly bounded if and only if all components of the m-linear Riesz transforms are bounded, also for products of Banach function spaces (no exponents)
    url: https://arxiv.org/abs/2610.35364
    locator: Thm 1.4
  - label: S. Kakaroumpas, Z. Nieraeth, Adv. Math. 486 (2026); a lower bound for the norm of a non-degenerate m-linear operator by the characteristic of the weights
    url: https://doi.org/10.1016/j.aim.2025.110744
    locator: Thm 6.13, Example 6.19 (arXiv:2412.15026)
  - label: A. Meskhi, Comment. Math. 59 (2019); lower bounds for the essential norm of m-linear Riesz transforms by averages of the weights
    url: https://doi.org/10.14708/cm.v59i1-2.6523
    locator: Thm 3.2
  papers:
  - sparse-information-loss
  - sparse-loss-one-weight
  - sparse-information-loss-multilinear
  target: sparse-information-loss-5
  progress: partial
  result: partial
  short_title: 'What sparse operators lose: nothing against all operators together; on one weight [w]^(1/4) against H, [w]^(1/2) against one Riesz transform; m-linear, m ≥ 2: nothing if two functions carry no weight, exact powers if all functions carry the same weight'
  keywords:
  - sparse domination
  - Calderón–Zygmund operators
  - Hilbert transform
  - Riesz transforms
  - A_p weights
  - two-weight inequalities
  - Hardy space H¹
  - multilinear singular integrals
  - multiple weights
  - martingale transforms
  - T1 theorem
  - sharp exponents
  recorded: '2026-12-29 18:28 PT'
  recorded_commit: '(to be filled in by the coordinator)'
```

## (b) Dated line for the block P103-Q1 in `catalog/openness/A2_weights.md`

```markdown
- 2026-12-29 (18:28 PT): status unchanged (UNCLEAR, no precise statement). **Further partial answer by this project** (sheet N028, Theorem 11; hostile audit and blind reconstruction VALID, `targets/sparse-information-loss-5/AUDIT.md`; paper `paper/sparse-information-loss-multilinear`, draft): m-linear operators, m ≥ 2, the same weight \(w\in A_{mp}\) on all functions, from \(L^{mp}(w)\times\dots\times L^{mp}(w)\) to \(L^p(w)\), \(1<p<\infty\). The best exponent of \([w]_{A_{mp}}\) in \(\|\mathcal A_{\mathcal S,m}\|\le C[w]^\gamma\max\|T\|\) is \(1/(mp+\min(1,p-1))\) against the components \(R_1^{(1)},\dots,R_1^{(m)}\) of the m-linear Riesz transforms (\(n\ge2\)) and \(1/(mp+2)\) against all components \(R_j^{(i)}\) (\(p\ge2\)); for \(p=2\) these are \(1/(2m+1)\) and \(1/(2m+2)\). For all components and \(p<2\) it is \(1/(mp+p')\) if \(mp\ge2+p'\). The best powers of the norm are \(1+1/m\) and \(1+1/(m+1)\). Still open: different weights for the different functions; all components if \(p<2\) and \(mp<2+p'\). Added to the literature: Cao, arXiv:2610.35364, Theorem 1.4 (qualitative equivalence, no exponents); Kakaroumpas–Nieraeth, Adv. Math. 486 (2026), 110744, Theorem 6.13 (arXiv:2412.15026); Meskhi, Comment. Math. 59 (2019), Theorem 3.2 (lower bounds of the norm by averages of the weights).
```

## (c) Files

| file (relative path) | what | md5 |
|---|---|---|
| `paper/sparse-information-loss-multilinear/main.tex` | new paper, 28 pages | 55b6d389a9a1c0b09b2bf111725dbe59 |
| `paper/sparse-information-loss-multilinear/main.pdf` | | 5f24f8fae30d4eb336b593f36882bc87 |
| `paper/sparse-information-loss-multilinear/STATUS.md` | new | 691c91b100b186014cbf0d255a1cbead |
| `targets/sparse-information-loss-5/AUDIT.md` | new | 2e215e10a4e537f90b1961798a008d24 |
| `targets/sparse-information-loss-5/INTEGRATION.md` | this file | |
| `targets/sparse-information-loss-5/code_integrator/exponents.py` | exact check of the exponents, not used in a proof | 87254a8050a7931351041fbfa2099f76 |
| `targets/sparse-information-loss-5/code_integrator/zero_weights.cpp` | numerical check of the weights in Section 7 of the paper, evidence only | ba8af5f3137e451b9052c257b1bdc6b9 |
| `targets/sparse-information-loss-5/code_integrator/majorant.py` | the same for the positive majorant, evidence only | 88b84a363a297c02a74f19180375e59f |
| `problems/N028-what-information-is-lost-when-calder-n-zygmund-o/problem.tex` | sheet, changed, 21 pages; made from the version with md5 b19232909250805a79eb2be2f40521df | d2761208b60f6d0b076ddefca0f8eba8 |
| `problems/N028-what-information-is-lost-when-calder-n-zygmund-o/problem.pdf` | | 0749d564b1c667ea13be5a5b85c87d3b |

To copy together with them (written by others, now only in the shared folder `targets/sparse-information-loss-5/`): `BRIEF.md`, `constructor_A.md`, `blind_statements_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` (md5 sums in `AUDIT.md`), and the code folders `code_A`, `audit_code_A` that these texts name (they are not in the shared folder).

## (d) What was not done

1. The index, `README.md`, `REPORT.md` and the openness file were not edited (rules). The two older papers on N028 were not changed. One sentence in `paper/sparse-loss-one-weight/main.tex`, Section 14, item 6 ("If all functions carry the same weight, then a power is lost. The precise statements and their proofs are in [ML]") is still correct; a reference to the new paper could be added there at the next revision.
2. `constructor_A2.md` and `constructor_B.md` (p < 2; different weights) were not read for this work and are not used. If they are verified later, Section 9, items 1 and 5 of the paper, Corollary 4(c), and two items of "What remains open" on the sheet have to be changed.
3. Abstracts or bibliographic data only were checked for some standard references (list in `AUDIT.md`).
4. Stronger statements that only two people have read: see STATUS.md of the paper. A paper auditor should begin with Section 5 of the paper (new combination of the two sources).

## (e) LaTeX blocks for the sheet N028

The complete new sheet is in the folder `problems/…`. The changed blocks are:

**1. Header, item (5): replaces the text from "If all functions carry the same weight" to the end of the paragraph.**

```latex
If all functions carry the same weight $w\in A_{mp}$ ($m\ge2$, from $L^{mp}(w)\times\dots\times L^{mp}(w)$ to $L^p(w)$), a power of $[w]_{A_{mp}}$ is lost, and we find the exact exponent for the two natural families: $1/(mp+\min(1,p-1))$ against $R_1^{(1)},\dots,R_1^{(m)}$ if $n\ge2$ and $1<p<\infty$, and $1/(mp+2)$ against all components $R_j^{(i)}$ together if $p\ge2$. For $p=2$ these are $\frac1{2m+1}$ and $\frac1{2m+2}$. For all components and $p<2$ the exponent is found if $mp\ge2+\frac p{p-1}$. Different weights for the different functions are open. The other open points are listed at the end of Section~\ref{sec:ours}.
```

**2. Section 2, item "Multilinear operators": replaces the last sentence.**

```latex
Lower bounds for the norms of $m$-linear Riesz transforms by averages of the weights are due to Meskhi \cite[Theorem~3.2]{Mes19} and to Kakaroumpas and Nieraeth \cite[Theorem~6.13]{KN26} (for one weight it gives $[w]_{A_{mp}}\le C\|T\|^{2p}$ for $T=\sum_iR_1^{(i)}$). Cao \cite[Theorem~1.4]{Cao26} (preprint) proves that the $m$-linear sparse operators are uniformly bounded if and only if all components $R_j^{(i)}$ of the $m$-linear Riesz transforms are bounded, even for products of Banach function spaces; he gives no relation between the bounds. We found no earlier result that bounds the norms of $m$-linear sparse operators by the norms of given $m$-linear singular integrals.
```

**3. After Theorem 10 (`t:mlin`): new theorem.** The last sentence of the paragraph before it now reads: "If all functions carry the same weight, then (c) shows that a power of $[w]_{A_{mp}}$ is lost. The next theorem gives the exact power."

```latex
\begin{theorem}[$m$-linear operators, the same weight for all functions: exact powers]\label{t:diag}
Let $m\ge2$, $1<p<\infty$, $p'=\frac p{p-1}$ and $w\in A_{mp}$. All norms are norms from $L^{mp}(w)\times\dots\times L^{mp}(w)$ to $L^p(w)$. Let $\mathcal S$ be $\Lambda$-Carleson. For $1\le i\le m$ and $1\le j\le n$ let $R_j^{(i)}$ be the operator with the kernel
$(x-y_i)_j\,|(x-y_1,\dots,x-y_m)|^{-mn-1}$; these are all components of the $m$-linear Riesz transforms.

$($a$)$ Let $\gamma_1=1/(mp+\min(1,p-1))$ and $N=\max\bigl(\|R_1^{(1)}\|,\|R_1^{(2)}\|\bigr)$. Then
\[
\|\mathcal A_{\mathcal S,m}\|\le C\,[w]_{A_{mp}}^{\gamma_1}\,N\qquad\text{and}\qquad\|\mathcal A_{\mathcal S,m}\|\le C\,N^{1+1/m}\log(e+N) .
\]
For $n\ge2$ neither $\gamma_1$ nor the power $1+\frac1m$ can be lowered, even if $N$ is replaced by the largest norm of $R_1^{(1)},\dots,R_1^{(m)}$.

$($b$)$ Let $N_2$ be the largest norm of all components $R_j^{(i)}$, and let $p\ge2$. Then
\[
\|\mathcal A_{\mathcal S,m}\|\le C\,[w]_{A_{mp}}^{1/(mp+2)}\,N_2\qquad\text{and}\qquad\|\mathcal A_{\mathcal S,m}\|\le C\,N_2^{1+1/(m+1)} .
\]
For every $n\ge1$ neither exponent can be lowered.

$($c$)$ Let $p<2$. Then $\|\mathcal A_{\mathcal S,m}\|\le C\,[w]_{A_{mp}}^{\gamma}\,N_2$ with $\gamma=\max\bigl(\frac1{mp+p'},\frac1{2mp-2}\bigr)$, and no exponent smaller than $\max\bigl(\frac1{mp+p'},\frac1{2mp+p-2}\bigr)$ is possible. So the best exponent is $\frac1{mp+p'}$ if $mp\ge2+p'$.
\end{theorem}

\noindent For $p=2$ the largest losses are $[w]_{A_{2m}}^{1/(2m+1)}$ against $R_1^{(1)},\dots,R_1^{(m)}$, $n\ge2$, and $[w]_{A_{2m}}^{1/(2m+2)}$ against all components. For $m=1$ these formulas give the exponents $\frac13$ and $\frac14$ of Theorem~\ref{t:class3}. For one Riesz transform and $m=1$ the exponent is $\frac12$; for $m\ge2$ two components in the
same direction are enough for the smaller loss in (a). \emph{How this was checked.} The hostile audit and the blind reconstruction cover the theorem with a weaker logarithm in two places: with $(\log(e+N))^2$ in (a), and with a factor $\log(e+N_2)$ in the second bound of (b) for $p>2$. The stronger forms stated here were found in the blind
reconstruction and were checked by one further reader.
```

**4. Section "Proofs", after the ideas of Theorem 10: new outline.**

```latex
\medskip
\noindent\emph{Theorem~\ref{t:diag} (main steps).} Put $r=mp$, $\sigma=w^{-1/(r-1)}$, and $\alpha_P=\langle w\rangle_P\langle\sigma\rangle_P^{r-1}$, so $1\le\alpha_P\le[w]_{A_r}$. We may assume that the cubes of $\mathcal S$ that lie strictly inside a cube of $\mathcal S$ cover only a small part of it. We divide $\mathcal S$ into the levels $2^a\le\alpha_P<2^{a+1}$. Let
$f=\varphi\sigma\ge0$ and $g\ge0$ with $\|f\|_{L^r(w)}=\|g\|_{L^{p'}(w)}=1$. On one level the averages of $\sigma$ and of $w$ determine each other. Two families of stopping cubes, one for $(\varphi,\sigma)$ and one for $(g,w)$, show that
\begin{equation}\label{e:levels}
\sum_P\langle f\rangle_P^m\int_Pgw\le C(2^a\kappa_a)^{1/p}+C\sum_{P\in\mathcal P}\langle f\rangle_P^m\,g_P\,w(P).
\end{equation}
Here the first sum is taken over the cubes of the level, $\kappa_a$ is the best constant in $\sum_{P\subset Q}\sigma(P)\le\kappa_a\sigma(Q)$ for these cubes, $g_P$ is the infimum over $P$ of the dyadic maximal function of $g$ with respect to $w$, and $\mathcal P$ is a set of cubes of the level that
satisfies a Carleson condition with respect to $\sigma$.

\emph{The last sum, two components.} Let $N$ be as in (a). Every $P\in\mathcal P$ contains a cube $P_\sigma$ with $\sigma(P_\sigma)\ge c\,\sigma(P)$ and a set $F_P$ with $|F_P|\ge c|P|$ such that $(y-z)_1$ has a constant sign $s_P$ and $|(y-z)_1|\ge c\,\ell_P$ for $y\in P_\sigma$, $z\in F_P$, and the sets $F_P$ are disjoint. Let
$\xi_P=w(F_P)/w(P)$ and $\zeta_P=\sigma(F_P)/\sigma(P)$. By H\"older's inequality $|F_P|\le w(F_P)^{1/r}\sigma(F_P)^{1-1/r}$, so $\xi_P\zeta_P^{r-1}\ge c\,2^{-a}$. The operator $R_1^{(1)}$, applied to $\sigma\mathbf 1_{P_\sigma}$ and $\sigma\mathbf 1_P$, is at least $c\langle\sigma\rangle_P^m$ in absolute value on $F_P$; this
gives $\xi_P\le CN^p2^{-a}$. Hence $\zeta_P^{r-1}\ge cN^{-p}$, wherever the masses of $w$ and $\sigma$ lie in $P$. Now we use that $R_1^{(1)}-R_1^{(2)}$ has the kernel $(y_2-y_1)_1\,|(x-y_1,\dots,x-y_m)|^{-mn-1}$, whose sign does not depend on $x$. Let $c_P=\sigma(P)^{-1}\int_Pf$ and let $\varepsilon_P$ be independent
random signs. We insert
\[
f_1=\sum_{P\in\mathcal P}\varepsilon_Ps_P\,\zeta_P^{-1/r}c_P\,\sigma\mathbf 1_{F_P},\qquad f_2=\sum_{P\in\mathcal P}\varepsilon_Pc_P\,\sigma\mathbf 1_{P_\sigma},\qquad f_3=\dots=f_m=\sum_{P\in\mathcal P}c_P\,\sigma\mathbf 1_P .
\]
The norms of these functions in $L^r(w)$ are at most $C$. In the mean value of $(R_1^{(1)}-R_1^{(2)})(f_1,\dots,f_m)$ all terms are nonnegative at every point $x$, so there is no cancellation between different cubes, and we get $\sum_P\zeta_P^{1-1/r}\langle f\rangle_P^mg_Pw(P)\le CN$. So the last sum in \eqref{e:levels} is at most $CN^{1+1/m}$.
For the cubes with small $\zeta_P$ one can also use that $w(P)\le C2^a\zeta_P^{r-1}w(F_P)$ with disjoint $F_P$. This gives the bound $CN\,2^{a/(mp+1)}$.

\emph{The first term, two components.} It contains only $\sigma$. The cubes with much larger averages of $\sigma\mathbf 1_Q$ around them are absorbed. If the masses of $w$ and $\sigma$ are separated in the first direction, random signs give $2^a\kappa_a\le CN^p2^{ap/(2(r-1))}$. In the other cubes both masses lie in a slab orthogonal to
$e_1$. The part of $R_1^{(1)}(\sigma\mathbf 1_Q,\dots,\sigma\mathbf 1_Q)$ that comes from the slab has different signs on its two sides, and the part that comes from far away is almost constant near the cube. So $|R_1^{(1)}(\sigma\mathbf 1_Q,\dots,\sigma\mathbf 1_Q)|\ge c\langle\sigma\rangle_P^m$ on a large set on one side. This leads to
$2^a\kappa_a\le CN^{p(m+1)/m}$ and to $2^a\kappa_a\le C2^{a(1-1/r)}[w]_{A_r}^{1/r}N^{p/r}$, and these two bounds together give the exponent $1/(mp+p-1)$.

\emph{All components.} Every cube contains a smaller one with larger averages in which the masses of $w$ and $\sigma$ are separated in one of the $n$ directions. With random signs one gets bounds for square functions, for instance $\int(\sum_P\langle f\rangle_P^{2m}\mathbf 1_P)^{p/2}w\le CN_2^p$ over $P\in\mathcal P$, and $2^a\kappa_a\le CN_2^p2^{ap/(2(r-1))}$. For $p\ge2$
the cubes with small $\zeta_P$ satisfy a Carleson condition with respect to $w$, and the Cauchy--Schwarz inequality bounds the last sum in \eqref{e:levels} by $CN_2\,2^{a/(mp+2)}$. For $p>2$ there is a second bound that decreases in $a$; so the sum over the levels costs no logarithm.

\emph{Sharpness.} For (a) we use weights as in Theorem~\ref{t:mlin}(c): one of the weights $\sigma$, $w$ has a core with mass one on each of $k$ dyadic annuli, and the other one has peaks in a direction $\pm u$ orthogonal to $e_1$. If $p\le2$, then $\sigma$ has the core, if $p\ge2$, then $w$ has it. One gets $\|R_1^{(i)}\|\le Ck^m$,
$\|\mathcal A_{\mathcal S,m}\|\ge ck^{m+1}$ and $[w]_{A_r}\approx k^{mp+\min(1,p-1)}$. For (b) the core of $w$ is a Cantor measure with $J$ levels as in Theorem~\ref{t:H}(b), and $\sigma$ has peaks at its centres of symmetry. The kernels are odd. So the two halves of the core, seen from a peak, cancel each other, and only a martingale
with $J$ steps can break the symmetry. Up to powers of $\log J$ this gives $\|R_j^{(i)}\|\le CJ^{(m+1)/2}$, $\|\mathcal A_{\mathcal S,m}\|\ge cJ^{(m+2)/2}$ and $[w]_{A_r}\approx J^{(mp+2)/2}$ if $p\ge2$. The second lower bound in (c) comes from the same construction with $w$ and $\sigma$ exchanged. Complete proofs are in the paper named below. $\square$
```

**5. Credits: replaces the paragraph on Theorem 10.**

```latex
Theorems~\ref{t:mlin} and~\ref{t:diag}: the theory of multilinear Calder\'on--Zygmund operators is due to Grafakos and Torres \cite{GT02}, multiple weights to \cite{LOPTT}. Part (d) of Theorem~\ref{t:mlin} is a corollary of Theorem~\ref{t:two}; parts (a)--(c) are new as far as we can tell.
Theorem~\ref{t:diag} is new as far as we can tell. The qualitative form of the comparison, without exponents, is a theorem of Cao \cite{Cao26}. That the norms of $m$-linear Riesz transforms are bounded from below by averages of $w$ and $\sigma$ over neighbouring cubes was known \cite{LOPTT,Mes19,KN26}; this is the first step of our proof. Stopping cubes, random signs and martingale
differences are standard tools.
```

**6. "What remains open": replaces the item "m-linear operators with weights on all functions".**

```latex
\item \emph{$m$-linear operators with different weights on the functions, $m\ge2$:} with which power of the joint characteristic of $(w_1,\dots,w_m)$ do the sparse operators lose against the components $R_j^{(i)}$? This is the setting of \cite[Theorem~17.1]{LN} and the natural case for $m\ge2$, and it is the main reason why the answer on this sheet is called partial. (For equal weights
and $p_1=\dots=p_m$ see Theorem~\ref{t:diag}. In the best power of the joint characteristic alone nothing is lost, see Section~\ref{sec:prev}.)
\item \emph{$m$-linear operators with the same weight on all functions:} the exponent in Theorem~\ref{t:diag}(c) if $mp<2+p'$ (for $m=2$ this is every $p<2$); the logarithm in Theorem~\ref{t:diag}(a); the loss against the single component $R_1^{(1)}$; other families of kernels, for instance kernels that vanish at $(u,\dots,u)$ but not at all points $(s_1u,\dots,s_mu)$, $s_i>0$, if $p>2$
(then we know only the lower bound in Theorem~\ref{t:mlin}(c)); target exponents $p\le1$.
```

**7. Audit records and paper (last paragraph, now set with `\sloppy`).**

```latex
For Theorem~\ref{t:diag} see \texttt{targets/\allowbreak sparse-\allowbreak information-\allowbreak loss-5}.
...
Paper for Theorem~\ref{t:diag}: Curated by Paata Ivanisvili, \emph{Multilinear sparse operators and multilinear Riesz transforms on a weighted space} (\texttt{paper/\allowbreak sparse-information-\allowbreak loss-\allowbreak multilinear/\allowbreak main.pdf}, 28~pp.; draft, paper audit pending). It contains complete proofs of Theorem~\ref{t:diag}, bounds by powers of the norm for $p<2$, and the lower bounds for general
homogeneous kernels.\par}
```

**8. Bibliography: three new items at the end.**

```latex
\bibitem{Mes19} A.~Meskhi, \emph{Essential norm estimates for multilinear singular and fractional integrals}, Comment.\ Math.\ \textbf{59} (2019), no.~1--2, 81--93; DOI 10.14708/cm.v59i1-2.6523.
\bibitem{KN26} S.~Kakaroumpas and Z.~Nieraeth, \emph{Multilinear matrix weights}, Adv.\ Math.\ \textbf{486} (2026), 110744; DOI 10.1016/j.aim.2025.110744; arXiv:2412.15026 (numbering of the arXiv version).
\bibitem{Cao26} M.~Cao, \emph{Multilinear extrapolation on Banach function spaces}, preprint (2026), arXiv:\allowbreak 2610.35364.
```

---

# Part A2 (one weight, all components, p < 2): integration

29 December 2026, 21:32 PT, by the integrator of the parts A2 and 5B.

N028 has one entry in `problems.yaml`. The complete new fields (`our_status`, `short_title`, `status_refs`, `papers`, `target`), the dated line for `catalog/openness/A2_weights.md`, the list of files with md5 and the list of what was not done are in `targets/sparse-information-loss-5B/INTEGRATION.md`. They contain the results of part A2, too. **They replace the fields proposed above in this file, also the label:** N028 is now `progress: full`, `result: solved` (panel of three readers, 3:0).

New for part A2: `paper/multilinear-llogl/` (main.tex, main.pdf, STATUS.md), the section "Part A2" in `AUDIT.md`, `code_integrator/a2_proposition31.py` and `.log`. On the sheet: Theorem 11(d), Theorem 12, the last line of the table on the first page, outline, credits, open list.

The panel has judged both parts together. Every statement of part A2 on the sheet has passed the hostile audit and the blind reconstruction. The paper is a draft, its audit is pending.
