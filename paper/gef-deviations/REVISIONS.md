# Revisions — paper/gef-deviations

## Round 1 (2026-12-07 11:05 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/gd_before_rev.tex (md5 55084d3c5b3480d07de07b2d683b2145); after: `main.tex` md5
f81b998390fdf66ea031b1971e4ecbe0, `main.pdf` md5 48053ab65985d50d79e9817c9150e933 (17 pp.; was 16).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (required) | Lemma 3.4(b), proof | point count renamed N (M is the open-mapping constant) |
| Audit 2 R2 (required; = audit 1 O2) | Lemma 3.4(b) | compact square: "taking $I=[0,1]^2$, a translate of $\rho I=[0,\rho]^2$ contains at most …" |
| Audit 1 R2 (required) | §1.3, Remark 5.1 | Krishnapur's parameter γ renamed τ (three places) |
| Audit 1 R3 (required) | Problem 7.2 | "cell of side $L(\kappa)$ …, where $L(\kappa)^2\sim4\log(1/\kappa)$ as $\kappa\to0$" |
| Audit 1 R4 + audit 2 R3 (required; merged) | §6 | "For the square lattices $L\Z^2$, the Gershgorin bound $1-\eps_L$ of Lemma~\ref{lem:gram}(a) is positive if and only if $L^2>3.1662866\ldots$, so Gershgorin's theorem alone gives no uniform positive lower bound at or below this covolume." |
| Audit 1 R5 + audit 2 R1 (required; merged) | §1.3 (Offord paragraph; conditional-bounds paragraph; "What is new", two sentences), §5.5, Problem 7.3 | the unconditional bound stated without proof in [GN19, §8.5] (derivable from their proof of Thm 8; non-trivial only for t ≫ r² log r; an upper bound of order exp(−Cc²r⁴/‖∇h‖²) for the probabilities at t = cr³; weaker than Cor. 4.2 for t ≪ r³); novelty: the matching lower bound at t = cr³ and the constants (4/A_± ± δ)c, and the main theorems, remain new as far as we can tell; Problem 7.3 uses audit 2's O7 wording ("at least of order $cr^4$ …, and at least of order $c^2r^4$ if one uses the remark in [GN19, §8.5]") |
| Audit 1 O1, O6, O7 (optional) | §1.3; abstract; Remark 1.5 | Krishnapur transfer mentioned; "Moreover, the cumulant generating function"; "$\ge0.991\cdot\frac4{A_\pm}$" |
| Audit 2 O1, O2, O5, O8 (optional) | §1.1; Remark 1.5; §1.4; Remark 5.1 | "A few lines after the theorem"; precise list of uses of the interpolation theorem; "with conditional probability at least $3/4$"; "does not extend to" |

Not applied (optional): audit 1 O3 / audit 2 O4 (constant c′ in Remark 3.8; the two versions differ), audit 1 O4 (issue numbers), O5 (new citation
SZZ08), audit 2 O3 (abstract), O6 (code). Note: audit 1 reports that its R5 finding is not independent of audit 2 (a commit message pointed
to [GN19, §8.5]); both audits checked the source themselves. Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 17 pp.;
metadata unchanged.

## Round 2 (2026-12-07 11:12 PT), after the round-1 re-reviews (audit 2 PASS; audit 1: one remaining change)
`main.tex` md5 fb3c4b63b1cc60b17208c67b5341ffef, `main.pdf` md5 79c8dc8e4750c812f54e2cbb04007abe (17 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 re-review (required) | §6 | `$L^2>3.1662866\ldots$` → `$L^2>3.1662865\ldots$` (exact threshold 3.16628655129…; recomputed by the coordinator with mpmath, 40 digits: ε_L − 1 = +3.1e−8 at 3.1662865, −2.9e−8 at 3.1662866) |

Not applied: audit 2's optional renaming of the paragraph header "Conditional deviation inequalities". Build: three passes, clean; 17 pp.

