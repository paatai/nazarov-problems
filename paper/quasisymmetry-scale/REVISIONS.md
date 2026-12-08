# Revisions — paper/quasisymmetry-scale

## Revision 1
2026-12-07 17:20 PT, after paper audits 1 and 2, both PASS WITH FIXES (dated 2026-12-08).
- Audit files: `AUDIT_paper_1.md` (md5 0603600fb7bf11befb0df6c78f16ec23) and `AUDIT_paper_2.md`
  (md5 ab9768ee2005e41f1f714e92e1c13396).
- Before (revision 0, saved as /tmp/qs_rev0/): `main.tex` md5 dca18737d18801b4c9b54360b8f1b478, `main.pdf` md5
  4cdf7bc9c38d9ebf7e6c10164b0eed8f, 14 pp.
- After (revision 1): `main.tex` md5 027c8ed299e0a01dd2da715c4b7311a7, `main.pdf` md5 07bde101451d1d5464130e435bb4b66d,
  14 pp.

Every required fix of both audits is applied: audit 1 P1–P5, S1, C1–C4; audit 2 M1–M5, S1–S2, C1–C3, P1–P3. When both
audits address the same passage, the paper has one text, and the "Request" column says how it was formed. Locations use
the numbering of the compiled paper. No statement of a theorem, proposition, lemma or corollary changed, and no constant
changed. Remarks 3.10 and 6.1 now contain the proofs supplied by the audits.

| Request | Location | Change |
|---|---|---|
| Audit 1 O3 (optional, wording) | abstract | "of every disc (of radius below the injectivity radius) whose concentric half-disc meets it" |
| Audit 1 C4 (required; audit 1's text; covers audit 2 O1) | §1.1, first sentence | "proved that if $\lambda\ge3$ and the positivity set … meets the concentric half-disc $\frac12D$ of a metric disc $D$ whose radius is less than the injectivity radius of the metric, then" |
| Audit 2 P1 (required; audit 2's text) | §1.1, location of the quotation | "; p.~31 of arXiv:math/0402412v2)"; the source-file line numbers are removed |
| Consistency with audit 1 C4 | §1.2, paragraph after Question (a) | "and for $\lambda\ge3$ and every radius less than $\pi$, the injectivity radius of $\Sph$, the ratio in question lies between …" |
| Audit 1 O4 (optional, wording) | §1.3, after Theorem A | "only $n_0(c)$ does, and our choice of $n_0(c)$ tends to $\infty$ as $c\to\jo$" |
| Consistency with audit 1 P5 and O5 and audit 2 S1 | §1.3, paragraph after Lemma C; Remark 4.12, last sentence | "the construction indeed fails for every $c>\jo$" is followed by ", in the parameter range of Proposition 7.1" (§1.3) and ", in the parameter range considered there" (Remark 4.12) |
| Audit 1 O2 = audit 2 O2 (optional; audit 1's text) | Remark 3.9 | adds "(the left side of the equation, applied to $\mathcal R$, is holomorphic in $(z,w,z_0,w_0)$ and vanishes on the totally real set $w=\bar z$, $w_0=\bar z_0$, hence identically)" |
| Audit 1 C2 = audit 2 C2 (required) | Remark 3.10, first sentence | "the basis functions of [NPS, Lemma 6.6] (with $N=n$)" (was Lemma 6.1, a source label) |
| Audit 2 P3 (required) | Remark 3.10 | the polynomial of [NPS, Theorem 6.1] is now $\mathcal P_N(w)=\sum_j\alpha_jw^j$, so $P_N$ denotes only the Legendre polynomial; "$\Re f_N=\frac12T_N[\mathcal P_N(2\,\cdot/\delta)]$" |
| Audit 2 M4 (required; block M4 verbatim; covers audit 1 O1) | Remark 3.10, sentences 4–5 | the definition of $M_N$, with $P_N^{(j)}(\sqrt{1-s^2})=A_j+sB_j(s)$; $j=1$, $s=1$ give $M_N\ge(1-\frac2{N+1})\sum_j\lvert\alpha_j\rvert\ge\frac12\max_{\lvert w\rvert=1}\lvert\mathcal P_N(w)\rvert$ for $N\ge3$; $\mathcal P_N(w)=Q_N(r_Nw)$, where $Q_N$ is the Taylor polynomial of $G(w)=E(w+R)-E(R)$, $R>2c_4+1$, $\lvert G-Q_N\rvert\le\frac12$ on $\overline D(0,r_N)$ and $e^{r_N}=N^{1/(2c_6)}$; by Lemma 4.1, $\lvert\mathcal P_N(1)\rvert\ge\exp(e^RN^{1/(2c_6)})-e^{e^R}-2c_4-\frac12\ge\exp(N^{c'})$ with $c'=1/(2c_6)$ |
| Consistency with audit 2 M4 | Remark 3.10, last sentence | "with their parameters $R$ and $r_N$ replaced by our $R$ and $\rho$" (was "with their scaling parameter $r_N$ replaced by our $\rho$") |
| Audit 1 C1 = audit 2 C1 (required) | Lemma 4.1, header | "[NPS, (6.3), (6.4)]" (was (6.2), (6.3), source labels) |
| Audit 1 O7 (optional, wording) | §4.1, paragraph after Lemma 4.1 | "decays very rapidly as $w\to\infty$ within the support of $\bar\partial\chi$" |
| Audit 2 O3 (optional; completes the sketch) | Remark 5.1 | adds "with $j_0(R,\theta)$ in place of $j_0(R)$ in (N1) and with $(3/\eta)(1-\eta/2)^n$ in place of $\tau_n$ in (N4)" |
| Audit 1 P3(b) = audit 2 M5, second part (required; audit 1's text, which contains audit 2's bound $r\le\pi/2$) | §6, sentence after the proof of Proposition B | "Proposition B implies that the positivity set of a nonzero harmonic cannot be confined to a strip of width at most $r$ around one diameter of a cap of radius $r$, if $4\jo/(n+\frac12)\le r\le\pi/2$." |
| Audit 1 P1 = audit 2 M3 (required; audit 1's block P1, with "even with a larger constant" and "because circles have measure zero" from audit 2's block M3) | Remark 6.1, last sentence | replaced by a proof: "cannot be interchanged, even with a larger constant"; for $f=-P_n(\langle\npole,\cdot\rangle)$, $n\ge2$ and $\vartheta_{n,1}<s<\vartheta_{n,2}$, $\mathrm{ratio}(f,B(\npole,s))=(\cos\vartheta_{n,1}-\cos s)/(1-\cos s)\to0$ as $s\downarrow\vartheta_{n,1}$; $(y,t)\mapsto\mathrm{ratio}(f,B(y,t))$ is continuous and positive on the compact set $\{f=0\}\times[2\vartheta_{n,1},2\pi]$, hence at least some $m_n>0$ there; so $\mathrm{ratio}(f,B(y,2s))\ge m_n>4\,\mathrm{ratio}(f,B(\npole,s))$ for $s$ close to $\vartheta_{n,1}$ and every zero $y$, and the same with any larger constant; the numbers for $s=1.01\,\vartheta_{n,1}$, $n\in\{20,50,200\}$ remain as an example |
| Audit 1 O5 (optional, precision) | §7.1, after the proof of Proposition 7.1 | "Thus the threshold $\jo$ is sharp for the construction of Section 4, in the parameter range of Proposition 7.1." |
| Audit 1 P3(a) = audit 2 M5, first part (required; identical texts) | §7.2, first paragraph | "of a cap of radius $r$ with $4\jo/(n+\frac12)\le r\le\pi/2$" |
| Audit 1 P2 = audit 2 M1 (required; audit 2's opening, audit 1's "singular" clause and example) | §7.2, sentence after Proposition 7.2 | "It does not say that the limit off $V$ is nonzero, so it does not force that limit to be singular across $V$: the alternative $b\equiv0$ is allowed by the statement, and it holds, for instance, if $M_n$ is the maximum of $\lvert f_n\rvert$ on the cap, this maximum is attained near $V$, and $F_n\to0$ locally uniformly on $B_K\setminus V$." The sentence "Nor does …" is kept |
| Audit 1 P4 = audit 2 M2 (required; identical texts) | §7.3 | "forces the positivity set to meet every cap of radius larger than $\vartheta_{n,1}$" |
| Audit 1 P5 = audit 2 S1 (required; merged) | §8, after Problem 1 | "By Proposition 7.1, for $K>\jo$ the construction of Section 4 with $c=K$ and the parameters of that proposition ($a\ge a_1$, $R\ge R_1(a)$ and $\rho_n\to\infty$) does not give this." Problem 1 itself is unchanged |
| Audit 1 S1 = audit 2 S2 (required; audit 2's text, which contains audit 1's) | §8, after Problem 3 | "For $c<\jo$, Theorem A′ shows that such a bound would be sharp up to the constant; for $c\ge\jo$ a matching upper bound is the subject of Problem 1." |
| Audit 2 P2 = audit 1 O6 (required) | §8, after Problem 3 | "The footnote of [NPS] mentioned in the introduction" (was "quoted") |
| Audit 1 C3 = audit 2 C3 (required; merged) | bibliography, [NPS] | "arXiv:math/0402412v2 (the theorem, section, lemma, equation and page numbers cited in this paper refer to this version)." |
| Audit 2 C3, part outside the paper | `STATUS.md` | the locations in [NPS] are the printed numbers of arXiv v2: p. 31, footnotes 1 (p. 2) and 2 (p. 3), Theorem 1.4, Lemma 6.6, Theorem 6.1, (6.3)–(6.4), §6.2; no source-file line numbers |
| Consistency with audit 1 C2 = audit 2 C2 | `code/independent_checks.py`, module docstring | "the basis of NPS Lemma 6.6 in arXiv v2" (was "the NPS Lemma 6.1 basis"); a comment only, so no output changes |

Not applied (optional):
- audit 1 O8, a pointer to the chapter on zeros in [Sz]: that location in the book was not checked;
- audit 1 O9, the unchecked sketch for $c=\jo$: excluded by the revision request, and Problem 1 still includes $K=\jo$.

Audit 2 O1 is covered by audit 1 C4, audit 1 O1 by audit 2 M4, and audit 1 O6 by audit 2 P2.

Build: three pdflatex passes; no warnings, no undefined references, no over- or underfull boxes; 14 pp.; the PDF Author
metadata and the author line are unchanged, and the acknowledgment line is unchanged; auxiliary files removed.
