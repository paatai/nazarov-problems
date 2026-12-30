Curated by Paata Ivanisvili

# INTEGRATION — N028, target `sparse-information-loss-5B` (with part A2 of `sparse-information-loss-5`)

29 December 2026, 21:56 PT, by the integrator. All files are in the shared folder `integration/n028/` with the same relative paths as in the repository. Nothing was committed or pushed.

The label of N028 is **solved** (`progress: full`, `result: solved`) by the vote of a status panel, 3:0, on 29 December 2026; votes in `AUDIT.md`. The sheet is final (`SHEET_READY.txt`). One statement, the upper bound in Theorem 13(c), has one check so far (Claim 7) and is marked; no vote depends on it.

## (a) `problems.yaml`: complete new fields of the entry N028

Base: the entry of commit 59a98587f. All fields that are not named here stay as they are. `recorded` and `recorded_commit` are filled in by the coordinator.

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — solved: an open-ended question, answered for target exponents p > 1. For all Calderón–Zygmund operators together nothing is lost (known in substance). Against the natural families of m-linear Riesz transforms a power of the characteristic of the weights is lost, and the exact exponent is found, except in the following cases. Not decided: (a) all components of the m-linear Riesz transforms together, with different weights on the functions, if m = 2 and n ≥ 2 (the most usual bilinear case; for p = 2, p₁ = p₂ = 4 the exponent lies between 1/6 and 1/5), and if m ≥ 3 and min(p′, p₁, …, p_m) > 2, p′ = p/(p−1); (b) all components together, one weight, if n ≥ 2, p < 2 and mp < 2+p′; (c) target exponents p ≤ 1, and matrix weights. The label is the judgment of a panel of three readers (3:0, 29 December 2026; catalog/recheck/panel_N028_A.md, _B.md, _C.md); six earlier votes were “partial”. In detail: (1) All operators together: nothing is lost. An inequality that depends only on |f₁|, …, |f_m|, and monotonically and quasi-subadditively on |T[f₁, …, f_m]|, holds uniformly for all normalized m-linear Calderón–Zygmund operators if and only if it holds uniformly for all m-linear sparse operators (known in substance: Theorem 13.2 of the source and smoothed sparse operators). (2) Two weights: the cancellation is lost. There are positive, locally bounded weights σ, w on ℝⁿ for which f ↦ T(fσ) is bounded from L²(σ) to L²(w) with one constant for all normalized T with T1 = 0 and for all martingale transforms, while one sparse operator is unbounded. If consecutive cubes of the sparse family have ratio of sides at most 2^r, then the norm of the sparse operator is at most C·r times the supremum over all T with T1 = T*1 = 0 (normalized by L² norm, size constant and Dini integral), and the order r is attained; for kernels with a fixed Hölder modulus the factor is exponential in r. (3) One weight, class of operators: ‖A_S‖_{L²(w)} ≤ CΛ(1 + log₂[w]_{A₂}) sup‖T‖_{L²(w)}, supremum over the martingale transforms of the lattice of S, or over all normalized T with T1 = T*1 = 0 (Λ = Carleson constant), and the logarithm is attained; the same on L^p(w), 1 < p < ∞. (4) One weight, one operator or a finite family T₁, …, T_M with smooth homogeneous kernels Ω_j(x/|x|)|x|^(−n): the best exponent γ in ‖A_S‖_{L^p(w)} ≤ C[w]_{A_p}^γ max‖T_j‖_{L^p(w)} is found for all 1 < p < ∞ if the common zeros of the Ω_j have measure zero, in particular for real-analytic Ω_j. For p = 2 it is 1/4 if 1, T₁, …, T_M characterize the Hardy space H¹ and the Ω_j have no common zero (the Hilbert transform H; all Riesz transforms together), 1/3 if they characterize H¹ and have a common zero, and 1/2 if they do not characterize H¹ (one Riesz transform R₁, n ≥ 2). In terms of the norm alone: ‖A_S‖ ≤ C‖H‖^(3/2) and, for n ≥ 2, ‖A_S‖ ≤ C‖R₁‖² on L^p(w), both sharp. (5) m-linear operators: the number of functions without weight decides. If two functions carry no weight and have exponents greater than 1 (m ≥ 3), then for all pairs of weights the norm of the sparse operator A_{S,m} is at most C times the norm of one operator, a difference of two components of the m-linear Riesz transforms; for this class of inequalities nothing is lost, and the question is answered completely. For m = 2 and one weight at most the factor (log[w])^(1/2) is lost against two such components, sharp for n ≥ 2, p = 2. If all functions carry the same weight w ∈ A_{mp} (m ≥ 2, from L^{mp}(w) × … × L^{mp}(w) to L^p(w)), a power of [w] is lost, also against every finite family of homogeneous operators whose kernels have a common zero (u, …, u), and the exact exponent is found for the two natural families: 1/(mp + min(1, p−1)) against the m components of the m-linear Riesz transforms in the first coordinate (n ≥ 2, 1 < p < ∞), and 1/(mp+2) against all components in all coordinates together (n ≥ 1, p ≥ 2); for p = 2 these are 1/(2m+1) and 1/(2m+2). In terms of the largest norm N of the family alone: ‖A_{S,m}‖ ≤ C·N^(1+1/m)·log(e+N) in the first case and ‖A_{S,m}‖ ≤ C·N^(1+1/(m+1)) in the second one, both powers sharp. For all components and p < 2, with p′ = p/(p−1), the exponent is 1/(mp+p′) if mp ≥ 2+p′, and on the line (n = 1) it is max(1/(mp+p′), 1/(2mp+p−2)) in all cases; for n ≥ 2 the latter is proved for sparse families whose cubes have gaps. The tool is an m-linear version of the L log L theorem for the Hilbert transform: for f ≥ 0 supported in an interval I the integral of f·log(e+f/⟨f⟩_I) is at most C times the integral over I of |R^(1)(f, …, f)|^(1/m) + f. If the m functions carry different weights w₁, …, w_m (the setting of Theorem 17.1 of the source: from L^{p₁}(w₁) × … × L^{p_m}(w_m) to L^p(v), v = Πw_i^(p/p_i), here p > 1), a power of the joint characteristic is lost. Against the m components in the first coordinate the exact exponent is 1/(mp + min(p−1, p/max p_i)) for n ≥ 2, attained; for m = 2, p = 2, p₁ = p₂ = 4 it is 2/9, while it is 1/5 for one weight. Against all components it is 1/(p(m+2−2/p_min)), p_min = min(p′, p₁, …, p_m), if m ≥ 3 and p_min ≤ 2; for p ≥ 2 this is 1/(mp+2), as for one weight. For m = 2 and n = 1 the exact exponent against all components is found, too (the upper bound of this case has passed the hostile audit; its blind reconstruction is not finished). (2)–(5) are new as far as we can tell. Known before: the two-weight loss for the Hilbert transform alone (Lacey–Sawyer–Uriarte-Tuero, Reguera–Scurry); the bound C‖T‖² for one operator whose Ω has no zeros (contained in a theorem of Nieraeth); in (5), that some power of the norm is sufficient if all functions carry the same weight (the constants in the proof of a theorem of Cao, preprint of 2026, give the power 6m/(m−1); another power follows from Li–Moen–Sun together with Kakaroumpas–Nieraeth). The statement on a fixed Hölder modulus has one proof and one independent line-by-line check, and passed two audits of the paper; the version of (3) for p ≠ 2 has one proof and one independent check; two side statements of (4) that have one proof and no blind reconstruction are marked on the sheet; in (5), for one weight on all functions, the first power of the logarithm, and for p > 2 the bound C·N^(1+1/(m+1)) without a logarithm, have one proof, one independent check and two audits of the paper (with weaker logarithms they passed the hostile audit and the blind reconstruction); for different weights the first power of the logarithm in the upper bounds has been written down by one reader and is not audited (with higher powers the bounds passed the hostile audit). Open or not treated here: single operators that are not homogeneous or not smooth; (4) if the common zeros have positive measure; in (5): the cases (a), (b), (c) above; whether the root of the logarithm is needed against all bilinear Riesz transforms together; the pairs of weights for which all T with T1 = T*1 = 0 are bounded. Papers: final are sparse-information-loss, sparse-loss-one-weight (its parts on common zeros of the kernels were added after the two paper audits) and, for one weight on all functions, sparse-information-loss-multilinear (29 pages, passed two independent paper audits); drafts, paper audits pending, are sparse-information-loss-different-weights (37 pages, different weights) and multilinear-llogl (8 pages, one weight and p < 2)'
  short_title: 'What sparse operators lose: nothing against all Calderón–Zygmund operators together; against given ones a power of the characteristic of the weights: [w]^(1/4) for H, [w]^(1/2) for one Riesz transform, exact powers for m-linear Riesz transforms (open: all of them together, m = 2, n ≥ 2, different weights; p ≤ 1)'
  # status_refs: keep the 21 present items and add at the end
  - label: 'E. M. Stein, Studia Math. 32 (1969); m = 1: if f ≥ 0 and all Riesz transforms of f are integrable, then f belongs to L log L (periodic functions)'
    url: https://doi.org/10.4064/sm-32-3-305-310
    locator: Thm 2
  - label: 'M. Jodeit, C. E. Kenig, R. K. Shaw, Indiana Univ. Math. J. 32 (1983); local versions of this theorem'
    url: https://doi.org/10.1512/iumj.1983.32.32059
    locator: Section 2
  papers:
  - sparse-information-loss
  - sparse-loss-one-weight
  - sparse-information-loss-multilinear
  - sparse-information-loss-different-weights
  - multilinear-llogl
  target: sparse-information-loss-5B
  progress: full
  result: solved
```

Claim 7 is finished (29 December 2026, 23:06 PT): the words "(the upper bound of this case has passed the hostile audit; its blind reconstruction is not finished)" are deleted in `our_status`.

## (b) Dated line for the block P103-Q1 in `catalog/openness/A2_weights.md`

```markdown
- 2026-12-29 (21:56 PT): status unchanged (UNCLEAR, no precise statement). **Label of the sheet N028: solved, as an open-ended question** (panel of three readers, 3:0, `catalog/recheck/panel_N028_A.md`, `_B.md`, `_C.md`; six earlier votes were "partial"). New results of this project (Theorems 11(d), 12, 13; `targets/sparse-information-loss-5B/AUDIT.md`, `targets/sparse-information-loss-5/AUDIT.md`; papers `paper/sparse-information-loss-different-weights` and `paper/multilinear-llogl`, drafts). (i) *Different weights* \(w_1,\dots,w_m\), the setting of Theorem 17.1 of the source with \(p>1\): in \(\|\mathcal A_{\mathcal S,m}\|\le C[\vec w]^\gamma\max\|T\|\) the best exponent is \(1/(mp+\min(p-1,p/\max p_i))\) against \(R_1^{(1)},\dots,R_1^{(m)}\) (\(n\ge2\), attained) and \(1/(p(m+2-2/p_{\min}))\) against all components \(R_j^{(i)}\), \(p_{\min}=\min(p',p_1,\dots,p_m)\), if \(m\ge3\) and \(p_{\min}\le2\); for \(p\ge2\) this is \(1/(mp+2)\). The case \(m=2\), \(n=1\) is found, too (hostile audit VALID, blind reconstruction not finished). (ii) *One weight*, all components, \(p<2\), on the line: \(\max(1/(mp+p'),1/(2mp+p-2))\). (iii) An \(m\)-linear \(L\log L\) theorem on the line. Not decided: all components and different weights for \(m=2\), \(n\ge2\) (for \(p=2\), \(p_1=p_2=4\) the exponent lies between \(1/6\) and \(1/5\)) and for \(m\ge3\), \(p_{\min}>2\); all components, one weight, \(n\ge2\), \(p<2\), \(mp<2+p'\) (families without gaps); \(p\le1\). Added to the literature for \(m=1\): Stein, Studia Math. 32 (1969); Jodeit–Kenig–Shaw, Indiana Univ. Math. J. 32 (1983).
```

## (c) Files

| file (relative path) | what | md5 |
|---|---|---|
| `problems/N028-what-information-is-lost-when-calder-n-zygmund-o/problem.tex` | FINAL sheet, 25 pages; made from md5 13f96587670ecb982ecba198fba315f0 | 486f25c29db936432cde68585a00e935 |
| `problems/N028-what-information-is-lost-when-calder-n-zygmund-o/problem.pdf` |  | a22069f59019f7ec52dacc4e0be2e4a4 |
| `header_solved.tex` | copy of the first page; not to be copied into the repository | 2fa922f96e76d530c7dc236ea16a2ae8 |
| `paper/sparse-information-loss-different-weights/main.tex` | new paper, 37 pages, draft | c14e48111f676bf84d4f62ddff938e4b |
| `paper/sparse-information-loss-different-weights/main.pdf` |  | 52c305d73b3bb9eb5200afb41312bcde |
| `paper/sparse-information-loss-different-weights/STATUS.md` | new | 7fc2454744c8b129f75a97fba8dc121f |
| `paper/sparse-information-loss-different-weights/code/README.md` | Appendix A of the paper | 0491523aebe2993b40e85ed1ef15cc1d |
| `paper/sparse-information-loss-different-weights/code/c1_c3.log` | Appendix A of the paper | cf0a8a522425d963dfcf63e1b4947bee |
| `paper/sparse-information-loss-different-weights/code/c1_c3.py` | Appendix A of the paper | 147959a8fe37fef2a35538aa1d3c60b7 |
| `paper/sparse-information-loss-different-weights/code/c2.cpp` | Appendix A of the paper | facb379744c706311ecc280ad8a1a30c |
| `paper/sparse-information-loss-different-weights/code/c2.log` | Appendix A of the paper | 06eb5e3005702b8100ae08d9853e84b7 |
| `paper/sparse-information-loss-different-weights/code/c2_tail.log` | Appendix A of the paper | 8804bb14d363ebad193904a52202deb9 |
| `paper/sparse-information-loss-different-weights/code/c2_tail.py` | Appendix A of the paper | cdd1f2ff6475419f475389598271ff9f |
| `paper/multilinear-llogl/main.tex` | new paper, 8 pages, draft | facd9390dd9eb59922006f3e10b264f1 |
| `paper/multilinear-llogl/main.pdf` |  | abd08adc705faffaa53134d6f0cba2e2 |
| `paper/multilinear-llogl/STATUS.md` | new | d260365de23d1bd2536f96509c356272 |
| `targets/sparse-information-loss-5B/AUDIT.md` | new | a05bed4631884425ede3bb75871ba168 |
| `targets/sparse-information-loss-5/AUDIT.md` | changed: part A2 added at the end | 7a49071857f981c427299df70ccfe33e |
| `targets/sparse-information-loss-5/INTEGRATION.md` | changed: part A2 added at the end | a052f4a73c3746c58f43746fcb1e82cc |
| `targets/sparse-information-loss-5/code_integrator/a2_proposition31.py` | numerical control of Proposition 3.1 of the paper on part A2, evidence only | 8f9a89068f2377d4ec96b690bd16155b |
| `targets/sparse-information-loss-5/code_integrator/a2_proposition31.log` | its output | 5382ec193dc3bf5d48d9be37047c95bb |

To copy together with them (written by others, now in the shared folder): `targets/sparse-information-loss-5B/constructor_B.md`, `blind_statements_B.md`, `numerical_statements_B.md`; `n028_B_audit_hostile.md` as `audit_hostile_B.md` with the folder `n028_B_audit_code/`; `n028_B_blind_reconstruction.md` as `blind_reconstruction_B.md`, when it is finished. For part A2: `targets/sparse-information-loss-5/constructor_A2.md`, `n028_A2_audit_hostile.md`, `n028_A2_blind_reconstruction.md` with their code folders, and the statements file.

**Do not copy** the folder `integration/n028/paper/sparse-information-loss-multilinear/`. It is an older draft by another integrator; the repository has the final version 1.0.

## (d) What was not done

1. The upper bound in Theorem 3 of the paper on different weights (Claim 7) has only one check. (Done on 29 December 2026, 23:06 PT: the blind reconstruction is finished and proves it; the marks on the sheet are removed.)
2. The change to one logarithm in the upper bounds (paper on different weights) and the use of the blind reader's proofs in the paper on part A2 have been read by the integrator only. Both STATUS.md files say so, and say where a paper auditor should begin.
3. The final paper on one weight (`paper/sparse-information-loss-multilinear`, version 1.0) was not changed. Its Section 9 lists as not treated: item 1 (all components, p < 2), now answered on the line; item 5 (different weights), now answered except for the cases above; and the inequality (9.2), now proved for n = 1. A reference to the two new papers can be added at the next revision.
4. The index, `README.md`, `REPORT.md`, `OPEN_STATUS.md` and the openness file were not edited (rules).
5. The search for earlier results on different weights was short. We found no source for the exponents.

## (e) Notes for other sheets and papers

1. No other sheet mentions N028 (search in `problems/*/problem.tex`, commit 59a98587f).
2. `catalog/recheck/`: copy the three reports of the panel as `panel_N028_A.md`, `panel_N028_B.md`, `panel_N028_C.md`; the sheet, `problems.yaml` and the openness line quote these names.
3. Three STATUS.md files of older papers call the problem "partial". The papers themselves need no change. Proposed new text:
   - `paper/sparse-information-loss/STATUS.md`, line 13: replace "partial: four precise versions of the question are answered." by "labelled solved since 29 December 2026 (open-ended question; panel of three readers). This paper answers four precise versions of it."
   - `paper/sparse-loss-one-weight/STATUS.md`, line 16: replace "partial." by "labelled solved since 29 December 2026 (open-ended question; panel of three readers). This paper treats m = 1 and one weight."
   - `paper/sparse-information-loss-multilinear/STATUS.md`, line 7: replace "partial: m ≥ 2, all functions carry the same weight." by "labelled solved since 29 December 2026 (open-ended question; panel of three readers). This paper: m ≥ 2, all functions carry the same weight." Line 47: add "Both texts have been integrated: `paper/multilinear-llogl` and `paper/sparse-information-loss-different-weights` (drafts)."
4. `paper/sparse-information-loss-multilinear/main.tex`, Section 9, items 1 and 5, and `paper/sparse-loss-one-weight/main.tex`, last note: still correct, because they say "not treated here". References to the two new papers can be added at the next revision.

## (f) Sheet

The complete new sheet is in the folder `problems/…`; what was changed, and where the conditions of the panel are met, is in `SHEET_READY.txt`.
