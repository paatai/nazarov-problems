# Revisions — paper/weak-boundedness

## Round 1 (2026-12-07 07:06 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/wb_main_before_rev.tex; after: `main.tex` md5 d464b230f47a65187f6424ba10cedcc8, `main.pdf` md5
63a98649e7447f90a0d3a5a531172aae (21 pp.). Line numbers refer to the audited version.

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 = audit 2 R2 (required) | §2, l. 176 | kept $C_K=4C$ with audit 2's integral argument: $\|K(x,y)-K(x',y)\|\le C\int_0^{\|x-x'\|}(\|x-y\|-s)^{-2}ds=\frac{C\|x-x'\|}{\|x-y\|(\|x-y\|-\|x-x'\|)}\le\frac{2C\|x-x'\|}{\|x-y\|^2}$, same for the other difference, so the sum in (1.2) is at most $4C\|x-x'\|/\|x-y\|^2$ |
| Audit 2 R1 (required) | proof of Prop. 7.2, l. 616 | $\mp$ → $\pm$ (twice): $\|p_k+te\pm\eta_ke^\perp-c_k\|^2=t^2+(R_k\pm\eta_k)^2$, so "the lower sign" is the lower layer, inside $B_k$ |
| Audit 2 R3 (required) | §1.1 quotation, l. 56, 58, 62; l. 92 | NTV's $\Lambda$ restored in the verbatim quotation ($\Lambda\ge1$, $\mu(\Lambda Q)$, $\mu(\Lambda Q')$); l. 92: "while $A$ (denoted $\Lambda$ in [NTV]) is a free enlargement …"; `STATUS.md` OCR note updated |
| Audit 1 O1 = audit 2 O4 | l. 79 | "This is the definition of [NTV, §0], where the two differences are bounded separately and any $\alpha>0$ is allowed; the two versions agree up to the constant." The formula for $T_\eps$ in the same paragraph moved to a display (to avoid an overfull line) |
| Audit 1 O2 | proof of Lemma 5.7, l. 449 | typo: $[\Lambda_i(t)c_i(t)+\Lambda_i(u)c_i(u)]$ |
| Audit 1 O3 | Prop. 6.5, l. 560 | strict choices: $\eta_k<(a-1)/2$ and $Y_k+\eta_k<Y_k-\frac12+\frac a2$ |
| Audit 1 O4 | Example R, l. 716 | "If $E\cup F$ meets only one layer of $\beta_n$, then $\mathrm{err}_n=0$" |
| Audit 1 O5 | proof of Lemma 7.1, l. 600–602 | the square written $[\xi,\xi+\ell]\times[Y_k'+\upsilon,Y_k'+\upsilon+\ell]$ (no reuse of $\alpha$, $\beta$) |
| Audit 1 O6 + audit 2 O5 | Remark 2.2, l. 179 | "besides elementary inclusions such as $\overline B(q,\ell)\subset3Q$ for $q\in Q$ and chord-length estimates (Lemmas 6.3 and 6.4 and the inclusions in the proof of Proposition 10.1), which hold verbatim for the open and half-open versions, only the following facts are used:"; last sentence: "If cubes of all orientations are admitted, Examples E1, S and R′ remain valid without change: the conditions claimed to hold concern all sets (E1) or balls (S, R′), and the failing cube conditions of E1 and S are witnessed by axis-parallel squares." |
| Audit 1 O7 | Question 11.3, l. 867 | "Open cases include all $d\in(0,N-1]\setminus\{1\}$ (for instance $0<d<1$ in $\R^2$), and, …" |
| Audit 1 O8 | l. 262 | `\cite[Chapter~V, \S6]{Zy}` |
| Audit 2 O3 | Question 11.4 | "By Proposition 8.2, the martingale quantity of §8 is at most $1+\frac12n^{1/4}$ under the constraints used there, so such an example would need a mechanism different from that of §8." |
| Audit 1 O9 | `STATUS.md` | "non-concentric pairs of discs" → "concentric pairs of discs with radius ratio larger than a" |

Not applied (optional, cosmetic; the stated constants are valid): audit 2 O1 (constant 48.4 for every a in Prop. 6.5), audit 2 O2 (sharper
constants in Theorem 1.2). Code unchanged. Build: three pdflatex passes, 0 warnings, no over/underfull boxes; metadata unchanged.
