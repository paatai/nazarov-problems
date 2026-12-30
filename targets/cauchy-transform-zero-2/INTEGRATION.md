Curated by Paata Ivanisvili

# INTEGRATION: N054, targets cauchy-transform-zero-2 and cauchy-transform-zero-3

30 December 2026, 12:17 AM PT. Both targets have passed a hostile audit and a blind reconstruction (exception: Theorem 8 of `supplement_A2.md`, hostile audit only).

**Vote on the status, 30 December 2026: "partial", 2 to 1.** Reader A: solved in the sense of a criterion (60 to 40); reader B: partial (70 to 30); reader C: partial (65 to 35). Reports: `catalog/recheck/panel_N054_A2.md`, `panel_N054_B2.md`, `panel_N054_C2.md` (exact copies lie in this package). The six votes of 22 December 2026 (`panel_N054_1.md` to `_3.md`, `panel_4.md` to `panel_6.md`) were "partial".

## (a) Fields for `problems.yaml` (complete fields, valid YAML)

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: an open-ended question. Every solution is a sum of point masses and of a density on a rectifiable set. For every finite measure there is a necessary and sufficient condition. Positive measures: at almost every point without mass the small level domains of the logarithmic potential are asymptotically symmetric about the point, and every atom is asymptotically the conformal centre of its cell. Complex measures: at |ν|-almost every point without mass the square of the Cauchy transform has an approximate limit while the transform itself has none, and at every atom the residue of the square of the (truncated) transform tends to 0. This is a test for a given measure. For densities on rectifiable sets it is close to the equation, and at the atoms it is the equation in another form. On a line there is a formula for all positive solutions, with and without atoms; without atoms there is also a criterion for the comb-like domain, which answers the question of Melnikov, Poltoratski and Volberg (2008, p. 306). In the plane all solutions without atoms, positive or complex, are limits of explicit algebraic ones. For purely atomic solutions with infinitely many atoms every summable family of masses occurs. A set carries a non-zero complex solution without atoms if and only if it is not purely unrectifiable. For the sets in the plane that carry non-zero positive solutions without atoms there is no Borel criterion: the compact sets with this property form a complete analytic family. A question of Martínez-Finkelshtein and Rakhmanov has a negative answer: there are positive solutions of finite energy that are not critical with respect to any compact polar set (announced first, with other measures, in an unrefereed preprint of Koide). A status panel voted 2 of 3 for “partial” (30 December 2026; catalog/recheck/panel_N054_A2.md, panel_N054_B2.md, panel_N054_C2.md), because the criteria test a given measure and do not tell which measures there are. Open: a description of the positive solutions off a line that tells which measures there are, as the comb-like domains do on a line; the first open case are finite unions of disjoint real-analytic arcs. Open are also the positions of the atoms, some families of five or more complex masses, and explicit answers for special classes of sets, for example smooth arcs or subsets of real-algebraic curves. In detail: a solution is a finite complex measure ν whose principal-value Cauchy transform vanishes |ν|-almost everywhere; let Cν(z) = ∫dν(w)/(z−w). The explicit solutions live on finitely many disjoint C¹ arcs with end points a_i, b_i and have Cν = P(z)∏((z−a_i)(z−b_i))^(−1/2), where the degree of the polynomial P is less than the number of arcs. A complex measure without atoms is a solution if and only if it is a limit in total variation of such measures; if also the arcs converge in length to a given rectifiable set, this describes all densities on that set. A positive measure without atoms is a solution if and only if it is a limit of positive explicit solutions, in total variation after homeomorphisms of the plane that tend to the identity in the Lipschitz sense. These are approximation theorems, not parametrizations. On a line there are a formula (the exponential representation) and a geometric criterion: let {u+iv : 0 < v < πν(ℝ), u > H(v)} be the image of the upper half-plane under a primitive of Cν; then ν is a solution without atoms if and only if for almost every v H(v) > −∞ and limsup_(v′→v) (H(v′)−H(v))/|v′−v| ≤ 0. On a Lipschitz graph the solutions correspond to functions of the Smirnov class on both sides with equal boundary values. If ν has the masses m_j at the points z_j and its maximal Cauchy transform is |ν|-integrable, then ν is a solution if and only if (Cν)² = Σ m_j²(z−z_j)^(−2) almost everywhere; then ν(ℂ)² = Σ m_j² (this is the proof of Melnikov, Poltoratski and Volberg, who treat measures without atoms). The result that there is no Borel criterion is a statement on the sets that carry positive solutions, not on the measures, which form a Borel set; it does not concern finite unions of arcs. No finite union of arcs of concentric circles carries a non-zero positive solution without atoms, but every short arc does after adding countably many such arcs of arbitrarily small total length. The pull-back of a positive solution without atoms and with compact support on a line under a non-constant polynomial is a positive solution. Earlier results: a structure theorem for all complex measures at the points where the maximal Cauchy transform is finite (for positive measures Tolsa 2007, for complex measures on a line Jones and Poltoratski 2004); the square of the Cauchy transform of a solution without atoms does not jump across the carrier; all complex solutions with a finite exceptional set. Known before: complex solutions on every bounded set of positive length on a line (Widom 1960, Clancey 1975) and the correspondence between measures and domains on a line (Eremenko and Yuditskii 2012). Atoms: if the field at an atom z of mass m converges absolutely, then the area of the asymmetry of its level domain of area πr² is (8|C(ν)(z)|/m + o(1))r³ for most levels. Every finite system of positive point masses can be completed to a solution by an arbitrarily small density. New as far as we can tell: the two criteria for all measures, the approximation theorems, the criterion on a line, the structure theorem for complex measures with infinite density, the result on the sets that carry positive solutions, and that all summable families of masses occur.'
  progress: partial
  result: partial
  short_title: 'Measures whose principal-value Cauchy transform vanishes on them: a necessary and sufficient condition for a given measure, atoms included; a formula on a line; off a line no description that tells which positive ones there are'
```

### Other fields

`literature_status: STILL OPEN` and `solution_citation: ''` do not change.

```yaml
  papers:
  - cauchy-pv-zero-density
  - pv-cauchy-structure
  - pv-cauchy-level-domains
  - pv-cauchy-complex-atoms
  target: cauchy-transform-zero-2
```

New keywords: "logarithmic potential", "level domains", "conformal centre", "quadratic differential", "point vortices".

New entries for `status_refs`:

```yaml
  - label: H. R. Haegi, Compositio Math. 8 (1951); critical points of the inner radius (conformal centres), used for the condition at the atoms
    url: https://www.numdam.org/item/CM_1951__8__81_0/
    locator: Section 1
  - label: M. Hampton, R. Moeckel, Trans. Amer. Math. Soc. 361 (2009); finitely many equilibria of four point vortices with real masses
    url: https://doi.org/10.1090/S0002-9947-08-04685-0
    locator: Theorem 1
  - label: P. K. Newton, V. Ostrovskyi, Nonlinearity 25 (2012); every configuration of an odd number of points is an equilibrium for suitable complex strengths
    url: https://arxiv.org/abs/1006.0543
    locator: Theorem 2
```

In the entry on O'Neil (1987) the locator should read: Lemma 1.2.1, Definition 3.1.1, Theorem 5.1.1 and its proof.

## (b) Line for `catalog/openness/B_riesz.md`, block of N054

Set the time of the commit.

- 2026-12-30 (time): literature status unchanged (STILL OPEN). **Result of this project** (hostile audits and blind reconstructions VALID; sheet N054, parts (G), (H), (I); `targets/cauchy-transform-zero-2/AUDIT.md`, `targets/cauchy-transform-zero-3/AUDIT.md`; **partial**, vote of a status panel 2 to 1 on 30 December 2026, `catalog/recheck/panel_N054_A2.md`, `_B2.md`, `_C2.md`; the six votes of 22 December were "partial"): a necessary and sufficient condition for every finite measure, atoms included, without a hypothesis. Positive measures: asymptotic symmetry of the small level domains of the logarithmic potential at almost every point without mass, conformal centres at the atoms. Complex measures: \((\mathcal C\nu)^2\) has approximate limits where \(\mathcal C\nu\) has none, and a residue tends to \(0\) at the atoms. This is a test for a given measure; for densities it is close to the equation, at the atoms it is the equation in another form. All infinite summable families of masses occur. Open: a description of the positive solutions off a line that tells which measures there are, as the comb-like domains do on a line (first open case: finite unions of disjoint real-analytic arcs); the positions of the atoms; special classes of sets.

Remark for the same block (checked by nobody else): Tolsa, arXiv:2512.14534, p. 5, writes that it is not known whether there are reflectionless measures (Riesz transform bounded in \(L^2\) and constant almost everywhere) for which the points of upper density zero have positive measure. For the Cauchy transform in the plane item (1) of the sheet seems to exclude this (case \(h\) = constant).

## (c) Files (all under `integration/n054/`, relative paths of the repository)

| file | state |
|---|---|
| `problems/N054-measures-in-c-whose-principal-value-cauchy-trans/problem.tex`, `.pdf` | changed; "partial"; 26 pages |
| `paper/pv-cauchy-level-domains/main.tex`, `main.pdf`, `STATUS.md` | new paper; version 2, 15 pages, final since 30 December 2026 (two independent paper audits) |
| `paper/pv-cauchy-complex-atoms/main.tex`, `main.pdf`, `STATUS.md` | new paper; version 2, 10 pages, final since 30 December 2026 |
| `targets/cauchy-transform-zero-3/` | texts of the constructor with `code_A/`, `audit_hostile_A.md` with `code_audit_A/`, `blind_reconstruction_A.md`, `AUDIT.md` |
| `targets/cauchy-transform-zero-2/` | texts of the constructor with `code_A/`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `AUDIT.md`, `INTEGRATION.md` |
| `catalog/recheck/panel_N054_A2.md`, `_B2.md`, `_C2.md` | reports of the three readers, exact copies of `panels/panel_A_N054.md`, `_B_`, `_C_`; the names were free |
| `DONE.txt`, `VERSION2_PLACES.md`, `SHEET_READY.txt`, `STARTED.txt`, `vote/`, `work/` | not for the repository |

Not changed: `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`, `catalog/openness/*`.

## (d) What could not be done

1. Theorem 8 of `supplement_A2.md` has the hostile audit only. It is on the sheet, (H)(d), with this remark, and it is not in the paper.
2. Theorem 2 of the third pass (approximation with the same large atoms) is on the sheet, (I)(b), and not in the paper, for the same reason: the approximation theorem of `targets/pv-cauchy-measures-3` is in no paper. A paper on parts (A) to (E) of the sheet would close this gap.
3. The older papers `pv-cauchy-structure` and `cauchy-pv-zero-density` do not mention the new results. A dated note at the end of Section 10 of `pv-cauchy-structure` would be useful.
