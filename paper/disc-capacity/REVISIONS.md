# Revisions — paper/disc-capacity

## Round 1 (2026-12-07 15:16 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/dc_before_rev.tex (md5 be9c19e6c1839627949bbcb626470a06); after: `main.tex` md5
96191c6350debf3cba7814361d8c1290, `main.pdf` md5 ac44d2f3dc635eb4cbe85c6f58227730 (11 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 = audit 2 R2 (required; audit 1's text) | abstract | "with equality when $u$ is a negative multiple of a Green function and $E=\{u\le-\delta\}$" |
| Audit 1 R2 = audit 2 R1 (required; audit 1's text) | §1.3 | "and, for $E\subset\overline D(a,\eta/2)$ with $\eta=1-|a|$, up to the factor $\frac c23^{-c}\eta^{1-c}$, whose order $\eta^{1-c}$ is sharp." |
| Audit 1 R3 (required) | §1.3, one-atom bullet | "If $0<m\le1$, …" |
| Audit 2 R3 (required) | bibliography [BGZ] | Complex analysis and digital geometry, Uppsala 2009, pp. 57–74; arXiv:0802.3265 |
| Audit 2 O1–O7 (optional) | abstract; Remark 6.3; Prop. C(iii); Remark 7.2(c); Remark 4.3; (Q_unif); §1.1 | "this order is sharp"; "at most $e(2m)^{1-c}$"; "$\asymp_c$"; the supremum tends … (bounded by Lemma S(ii)); "Theorem A rests on two classical facts"; "$\gamma\in[0,1)$"; "a factor at least of order $(\log(1/|E|))^{1-c}$" |

Not applied (optional): audit 1 O1–O11, audit 2 O8–O12 (wording). Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 11 pp.;
metadata unchanged.
