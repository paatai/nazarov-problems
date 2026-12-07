# Revisions — paper/dilation-lifting

## Round 1 (2026-12-07 12:26 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/dl_before_rev.tex (md5 726572534a34a98a71691c7f4a83aa7e); after: `main.tex` md5
d363057a89469acc5eb4055bff4d6b26, `main.pdf` md5 ffb9216c236d117a2eec3fe37a07f0cd (21 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (required; F8) | Remark 6.3, last sentence | Example 8.6 certifies (ii); Cor. 8.9(ii) is a second derivation through a right extension, "not a \Mixp\ certificate for the measure of (ii)" |
| Audit 1 R2 = audit 2 R3 (required; F8; audit 1's text) | paragraph after Conjecture 8.11 | right truncations: (BG) follows from (LC) by way of a certificate for the untruncated measure; "this derivation is not a \Mixp\ certificate for the truncated measure" |
| Audit 1 R3(a)–(d) (required) | Theorem D(c); Example 8.6; Cor. 8.9(ii); after Conjecture 8.11 | numerical failures labelled "numerically" |
| Audit 1 R4 (required) | §1.5, last sentence | "a positive answer would have to use arguments outside the classes above, such as the mechanisms listed here" |
| Audit 1 R5 (required) | Theorem D(b) | "$10/11=\varphi_\kappa(G(-2))$, the value required by \BG" |
| Audit 1 R6 = audit 2 R2 (required; audit 2's text) | statement of [FGu, Theorem 2] | Ψ convex usc "on the set of all Borel probability measures on $C$" |
| Audit 2 R1(a), (b) (required) | Cor. 7.7, last sentence; paragraph after Theorem C | no attainment claimed for n-dimensional pieces (nor for per-piece δ′) |
| Audit 1 O1–O5 (optional) | §1.4; abstract; Remark 5.2; after Cor. 8.9; §10 item 5 | comparison with Theorem B; "for $\kappa>0$, answer it negatively within the precisely defined classes"; Lemma borell(b) cited; "and the elementary monotone bound"; Remark 7.9(2)(ii) wording |
| Audit 2 O1, O2 (optional) | l. 772; §1.6 | inputs include Lemma facts(b); "the certificate formulation …, with its weak duality (the duality argument itself is standard)" |
| Audit 2 O5 | `STATUS.md` references | locators checked / not inspected recorded |

Not applied (optional): audit 1 O6, O7; audit 2 O3 (attribution in Theorem 1.1), O4 (script labels). Build: three pdflatex passes, 0 warnings,
no over/underfull boxes; 21 pp.; metadata unchanged.

## Round 2 (2026-12-07 12:34 PT), after the round-1 re-reviews (audit 1 PASS; audit 2: one remaining change)
`main.tex` md5 cdf69155c2b34a497ac3c6a865dbeadd, `main.pdf` md5 2f09aecbbaf9b194b729a0ad4c303c1d (21 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 2 re-review (required) | abstract | "for $\kappa>0$, answer it negatively" → "for $0<\kappa<1$, answer it negatively" (at κ = 1 a certificate reaches (BG), Remark 7.8(a); narrows audit 1's optional O2 text) |

