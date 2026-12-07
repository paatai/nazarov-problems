# Revisions — paper/centers-mean-width

## Round 1 (2026-12-07 11:10 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/cmw_before_rev.tex (md5 303a5e5b47353d2ece54295897500d4a); after: `main.tex` md5
9533aa7797033bf5b4ed049f94cb81bc, `main.pdf` md5 d36da2c1c73c5c8b0f3c8ac5d0af05c8 (18 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 ⊇ audit 2 R1 (required) | abstract | "For bodies of revolution, $|\ip{s(K)-c(K)}u|<\frac12w_K(u)$ for every direction $u$, and the constant $\frac12$ is sharp for the direction of the axis." |
| Audit 1 R2 ⊇ audit 2 R3 (required) + audit 2 O4 | §1.6 | Lemma 4.1 removed from the list of new results: "… is an elementary estimate of Brunn--Minkowski type; we have not found it in the literature, but it may well be known."; "parts (i) and (iv) and the lower bound in (ii) of Theorem~\ref{thm:boundary}" |
| Audit 1 R3 (required; audit 2 R4 conflicts on the role of [Sh66] — audit 1's version used, it adds [Sh68]) | §1.2 and bibliography | vertex formula cited to [Sh66, formula (5)]; characterization to [Sh68, Sch71]; [Sch] §1.7 for definition, additivity, equivariance and §5.4 for the curvature-centroid interpretation; new entry [Sh68] (J. London Math. Soc. 43 (1968) 439–444) |
| Audit 2 R2 (required) | proof of Prop. 7.3 | "the latter tends to $|f_d(\ell)|$, and $|f_d(\ell)|=f_d(\ell)$ because $I_1^2\le I_0I_2$ by the Cauchy--Schwarz inequality" |
| Audit 1 O1, O2; audit 2 O1 (optional) | abstract; line 157 and title of Prop. 3.4; Remark 3.5 | "the question whether"; "supremum of the peak times"; "[the Steiner point and the peak times]"; "involves the supremum of the peak times over all directions, not their average" |
| Audit 1 O3 + audit 2 O5 (optional; merged) | line 213 | "is the perimeter bound of Theorem~\ref{thm:NRY} in strict form, because …" |
| Audit 2 O2, O3 (optional) | Prop. 7.5(d); line 785 | $t_\Sigma=\sum_it_i$; "the bodies that approach the supremum in Theorem~\ref{thm:mw}" |
| `STATUS.md` | contents; references; status | R1 wording; Lemma 4.1 "likely folklore"; [Sh68] added |

Not applied (optional): audit 1 O4 (κ → a in the proof of Theorem C), O5, O6–O8; audit 2 O6–O9. Build: three pdflatex passes, 0 warnings,
no over/underfull boxes; 18 pp.; metadata unchanged.
