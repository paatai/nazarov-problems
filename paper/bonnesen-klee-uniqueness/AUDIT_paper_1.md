# Paper audit 1: N109, `paper/bonnesen-klee-uniqueness/` (version 1)

Object: `main.tex` md5 `17adf893d694160856e25c51c547f1dd`, `main.pdf` md5 `82ab12f1e353e7ec77d5e4902540d99d` (15 pages), source commit 81b01957.
Auditor: Paper Auditor 1. I worked independently and did not open any other auditor's report.

Read: `STATUS.md`; `targets/bonnesen-klee-uniqueness/AUDIT.md` (coordinator's verdict); `constructor_A.md`; `audit_hostile_A.md`; `blind_reconstruction_A.md`; `NOTE.md`; the companion paper `paper/bonnesen-sections/main.tex` (N110, md5 `bbd9a1f00c70bd89150ef835094033e5`, built so its label numbers could be checked); the arXiv TeX of NRZ13 (`data/src/P073/NRZMBall2.tex`); and the ANRY23 preprint text (`data/pdf/P137.txt`).

## Verdict: PASS WITH FIXES

I found no mathematical error. I checked every proof line by line: Proposition 3.4, Lemma 3.1, Theorem A, Lemmas 4.2–4.4, Theorem B, Corollary C, Lemmas 5.1–5.3, Proposition E and Theorem D. The four items new in this write-up (‡) are correct, except that Remark 6.2 uses the wrong smoothness class. There are five required fixes, all of wording or scope:

- the abstract and §1.4 each call Lemma U "the missing step" (two fixes);
- the smoothness class in §1.4 is wrong;
- §6.1 states a heuristic as a fact;
- the smoothness class in Remark 6.2 is wrong.

The scripts reproduce exactly. The bibliography needs no required replacement, and the formalities pass.

## 1. Scope

- **Proposition 6.1 (conditional formal uniqueness) is labelled correctly.**
  - Its title is "[formal uniqueness; conditional]", and it assumes "Lemma R, with exponent $m$". The families are $C^\infty$ maps into $C^m(S^2)$, and case (b) is "Lemma U$_m$ holds".
  - The paragraph after it says the result is conditional on Lemma R in case (a), and on Lemmas R and U$_m$ in case (b).
  - That paragraph also says, correctly, that Lemma U ($C^\infty$) suffices only for families that are smooth into every $C^k$. Lemma 4.2 replaces Lemma R for families in $E_L$.
  - The proof uses only the injectivity of $R$ on even continuous functions, which is the hostile audit's fix m1.
- **The constructor's Proposition 6.4(b) appears only as Remark 6.3(b).** It carries the hostile audit's corrected hypothesis (S1: real-analytic on $(-1,1)$, that is, on $S^2\setminus\{\pm e\}$). The remaining smooth non-analytic case is stated as open, and the remark is not used elsewhere.
- **Overclaims remain in the introduction, the abstract and §6.1.**
  - (i) The abstract and §1.4 say that Lemma U is "the missing step" for smooth bodies near the ball. By the paper's own analysis (§1.4 "Lemma U is exactly second-order uniqueness", Proposition 2.4, §6.1, §6.3), Lemma U gives only second-order uniqueness. Going further needs ingredients the paper does not have:
    - Lemma R plus a higher-order continuation, which only gives formal uniqueness of families;
    - or a uniform quantitative bound, which the numerics suggest fails.

    This is fixed by R1 and R2.
  - (ii) §1.4 says "together with Lemma U, for all smooth families". Proposition 6.1(b) needs Lemma U$_m$ for families that are $C^\infty$ into $C^m$. This is fixed by R3.
  - (iii) §6.1 says the operator $\chi\mapsto B(a,\chi)$ "is not elliptic" and cites §6.3. But §6.3 presents non-ellipticity as a heuristic that "is not used". This is fixed by R4.

## 2. Items new in this write-up (‡)

- **Remark 3.2: correct.**
  - $\mathbb E X^{2n}=\binom{2n}{n}4^{-n}$ for $X=\cos\alpha$, so the bracket divided by $4^{a+b}$ equals $\mathrm{Cov}(X^{2a},X^{2b})$.
  - The covariance is strictly positive because $\mathrm{Cov}(f(Y),g(Y))=\tfrac12\mathbb E[(f(Y)-f(Y'))(g(Y)-g(Y'))]>0$ for strictly increasing $f,g$ and non-constant $Y=X^2$.
  - `code_audit1/check_binary_and_beta.py` checks the moments and the identity exactly. (Wording suggestion O7.)
- **Remark 4.8(2): correct.** The product of the Taylor series of $\phi_\pm$ is $0$ in the integral domain $\mathbb R[[s]]$. If $\phi_+=\|g_2-g_1\|^2$ is $O(s^{2n})$ for every $n$, then the $C^\infty$ map $g_2-g_1$ has no non-zero Taylor coefficient.
- **Proof of Proposition 6.1: correct as a conditional proof.** I checked each step.
  - *Normalization.* $\pi_1$ is continuous on $C^m$, so subtracting $\pi_1 f_i$ keeps the families $C^\infty$ into $C^m$.
  - *Orders and identities.* The Taylor-order bookkeeping holds, and so do the relations $f_2-f_1=-d-b$ and $f_2-\sigma f_1=-d+a$.
  - *Projection equation.* $\mathcal S(\text{even},\text{odd})=0$, because the integrands are odd on the great circle. $R$ is bounded on $C^0$. Injectivity of $R$ on even continuous functions then gives $\gamma\ge\alpha+\beta$.
  - *Smoothness of $\mathcal E$.* $\mathcal E$ is $C^3$: $M$ by Lemma R, while $P$ and $V$ are quadratic and bounded by (2.1).
  - *Vanishing derivatives.* $\mathcal E\circ\sigma=\mathcal E$ and (F4) give $\mathcal E(0)=D\mathcal E(0)=D^2\mathcal E(0)=0$, hence $\|D\mathcal E(f)\|=O(\|f\|^2)$ and $\|D^2\mathcal E(f)\|=O(\|f\|)$.
  - *Key identity.* $B(b,a)=-B(d,e_1+e_2)+2(\mathcal E(f_1)-\mathcal E(f_2))$, using $B(\text{even},\text{odd})=0$.
  - *Two brackets.* The first bracket follows from the mean value theorem. The second follows from Lemma 4.4, applied on the open, convex set $\{\varphi \text{ odd}:\|e_2+\varphi\|_{C^m}<r'\}$, which is symmetric because $\sigma$ is an isometry. The points $z$ of Lemma 4.4 lie in the convex hull of $\pm\varphi_1,\pm\varphi_2$.
  - *Conclusion.* The leading coefficient gives $B(b_\beta,a_\alpha)\equiv0$, with $a_\alpha,b_\beta$ odd, of class $C^m$, non-zero and orthogonal to $H_1$. This contradicts Theorem A in case (a) and Lemma U$_m$ in case (b). In the analytic case the identity theorem finishes the proof.
  - *Cosmetic gap.* $r'$ is never defined (O6).
- **Remark 6.2: the analysis is correct, but the smoothness class is wrong.**
  - For $\alpha\ne\beta$, say $\alpha<\beta$, $(\varphi_1)_\alpha=a_\alpha/2$, so the lower-order leading coefficient is $2(\varphi_1)_\alpha$, a polynomial.
  - For $\alpha=\beta$, neither $a_\alpha$ nor $b_\alpha$ need be a polynomial. This correctly repairs the constructor's claim, which fails when the two orders are equal.
  - However, in the setting of Proposition 6.1 the other factor is only $C^m$. The statement needed is therefore Lemma U$_m$ with one polynomial factor, not Lemma U, which is stated for $C^\infty$ functions. This is fixed by R5.
  - "Even Lemma U with one polynomial factor is open" is correct as written, since Lemma U$_m$ implies Lemma U.

## 3. The other proofs (all verified)

- **Proposition 3.4 (the binary-form model).**
  - (a) and (b): the null cone, the kernel $q\,\mathbb C[x]$, and $\dim\mathcal H_m=2m+1=\dim\mathrm{Bin}_{2m}$.
  - (c): via (F5) and the Fischer decomposition.
  - (d): the real structure, $n(-\bar t,\bar s)=-\overline{n(s,t)}$.
  - (e): the normalization $\iota(Z_m)=\binom{2m}{m}(st)^m$, which equals the constructor's $2^m(2m-1)!!/m!$.
  - `code_audit1/check_binary_and_beta.py` checks (a), (d) and (e) exactly (for $m\le10$, and $m\le5$ for (d)), and the listed $\beta$ values. The stored `beta_majorana.py` covers (b) and (c).
- **Theorem A.**
  - The top degree comes from (F5) together with $i+j<k+l$ unless $(i,j)=(k,l)$.
  - $\beta_{k,l}\neq0$ follows from Lemma 3.1(c), using Vandermonde's identity and the term $i=a-1$.
  - $\iota$ is injective on $\mathcal H_m$, and $\mathbb C[s,t]$ is an integral domain.
  - Polarization gives the first statement.
  - Remark 3.6 (descending induction and unique factorization) is also correct.
- **Theorem B.**
  - Lemma 4.2 gives $C^3$ smoothness of $f\mapsto M_{K_f}$ on $E_L$, via duality and the implicit function theorem.
  - Lemma 4.3 gives evenness of $\mathcal E$, $D\mathcal E(0)=D^2\mathcal E(0)=0$, and the bounds (ii) and (iii).
  - Lemma 4.4 is proved by the double-integral identity.
  - The proof handles both signs at once. The bound (4.2) on $\|d\|$ and the bound (4.3) on $B(b,a)$ hold, and the conclusion follows from $c_L$ and from $\mathcal O_L=\{0\}$ for $L\le2$.
  - Remark 4.7 is correct as mathematics; O5 concerns its wording only.
- **Corollary C.** Real-analytic functions on an interval form an integral domain, and $x(s)$ is real-analytic.
- **Theorem D.**
  - For $d\ge4$ it uses Lemma 5.2 (linear algebra) and the latitude Lemma 5.3.
  - For $d=3$ it gives the odd, 1-homogeneous, Lipschitz decoration $\omega$ and the constant width of $K_2|E$ and of $F(K_2,\pm e)|E$.
  - It gives the characterization "body of revolution $\iff\omega$ linear $\iff F(K_2,e)$ is a point or a disc", and the strictly convex case.
  - It needs only data on $S^{d-1}\cap E$.
  - Remark 5.4, including the $K_Z+D$ example via Barbier's theorem and the isoperimetric inequality, is also correct.
- **Proposition E (all $d\ge2$).** It follows from Lemma 5.1 and the mirror lemma [CS, Lemma 4.1]; the shadow-boundary statement holds for strictly convex $K_2$.

## 4. Bibliography and citations

- **NRZ13** (checked against the arXiv TeX).
  - The quotation in §1 ("p. 2 of the arXiv version"), Theorem 2, and "Theorem 2 answers the analogue of the question of Bonnesen in even dimensions" are verbatim.
  - §2 of NRZ13 is "Reduction to a system of integral equations" and contains the section-volume formula.
  - §4 is "Proof of Theorem 2": $d=4$ by equimeasurability (Theorem 3 of §3), and even $d\ge6$ by Borsuk–Ulam (Lemma 3).
  - The attribution RY → GV, GSW and the use of GSW for equal $P$ are as stated.
  - The entry (Mathematika 59 (2013), 213–221; arXiv:1112.3976) is correct.
- **ANRY23** (checked against the authors' preprint).
  - The §6 quotation on p. 19, Problem 2 in §7 on p. 22, the closing sentence of the list, and Problem 1 are all verbatim.
  - The entry (Adv. Anal. Geom. 9, De Gruyter, 2023, 445–468, eds. Koldobsky and Volberg) is correct.
  - The page numbers refer to the preprint. This is said at the first citation (line 77) but not at line 90 (O9).
- **Gar26, p. 37.** The quotation matches `NOTE.md`'s transcription word for word. There is no local copy of the update, and I could not reach Gardner's site, so this check is second-hand; `STATUS.md` already flags it. Gar06 Problem 8.9 is cited only through Gar26, which is the right practice here.
- **Book locators.** Gar06 Thm 3.3.6 (Aleksandrov's projection theorem), Cor 7.2.7 (Funk's section theorem) and Ch. 3 (projections and Cauchy's formula) agree with the book's numbering as I know it. So do the following, though I did not check them against copies of the books:
  - Sch14 (2nd ed.) Thm 1.7.1 (sublinear functions are support functions), Thm 1.7.2 ($h_{F(K,u)}=h_K'(u;\cdot)$) and Cor 1.7.3 (differentiable iff the face is a single point; the gradient);
  - Roc70 Thm 25.5 (Cor 25.5.1 is the exact statement; O12);
  - ABR01 Ch. 5 (harmonic polynomials and the Fischer decomposition).
- **Other entries.** GRYZ12 (JDG 91 (2012) 261–279), GV94 (Adv. Math. 108 (1994) 367–399), GSW97 (Bull. LMS 29 (1997) 82–88), RY13 (PAMS 141 (2013) 2869–2874, arXiv:1201.0544, Cor. 2.3), NRZ14 (JAMS 27 (2014) 43–68, arXiv:1201.0393), Kle69, Maj32 (Nuovo Cimento 9 (1932) 43–50), BF87, Roc70, Sch14 and ABR01 are all correct. I checked NRZ14 against the arXiv and zbMATH metadata in `data/`, and GV94 and GSW97 against NRZ13's bibliography.
- No required replacement.

## 5. Credits and novelty

- **Novelty matches the coordinator.** `AUDIT.md` says "new as far as we can tell" for Theorems A, B and 6.2 (the paper's Theorem D); the paper says the same. Corollary C is described as a direct consequence of Theorem B, and Proposition E as an elementary consequence of the mirror lemma.
- **Credits are right.** The binary-form model is described as classical (Majorana). $\beta_{k,l}$, (1.3), the defect formula and the mirror lemma are credited to [CS].
- **The verification paragraph matches the audit files.** Its account of the hostile audit (S1 and m1–m7) and of the blind reconstruction agrees with `audit_hostile_A.md` and `blind_reconstruction_A.md`. The ‡ items are not used in the proofs of A, B, C, D or E: Remark 6.3(b) uses Lemma 3.1(c), not Remark 3.2.
- **N110 locators all match the compiled N110:** [CS, §2.1], [CS, Lemma 2.4], [CS, Lemmas 6.1 and 6.3], [CS, Theorem C], [CS, Lemma 5.6], [CS, Theorem 3.1, Step 1], [CS, Lemma 4.1] and [CS, Prop. 9.4].

## 6. Code

- **Rerun.** I reran all 13 scripts of `code/` in a scratch copy (`code_audit1/rerun_all.sh`; report in `code_audit1/rerun_report.txt`). Every output matches the stored `.txt` once timing lines and the `PAIR-DONE` marker are removed. `pair_L13/15/17.txt` were regenerated byte-identically. The total is about 11 minutes, single-threaded, which agrees with "about ten minutes".
- **Numbers in the text.** Every number in Table 1, §6.3 and §7 matches the stored outputs. This covers:
  - $\nu$, $\nu'$ and the pair rows of Table 1;
  - $\|V_a\|=1.328$, $\|V_b\|=1.098$, the term norms $5.048\times10^{-2}$, the 300-direction maximum $1.07\times10^{-4}$, and the independent check values 7.04e-4, 2.87e-4 and 9.13e-5;
  - the 21 candidates (including the zonal one) and the $H^{1/2}$ singular values;
  - six starts for the $\nu$ search, twelve for the pairs, and quadrature exact for the degrees involved;
  - 20000 samples per degree for degrees 6, 8, 10, 12 and 16;
  - the claims for `check_B_bilinear`, `check_R1_beta` and `check_R3_remainder`, and the "kappa_17" labelling note.
- **Slips at the level of rounding (O1–O3).**
  - The largest single-degree share is 0.334, slightly more than "a third".
  - The smallest ratio in `check_R3_remainder` is 7.555, not "7.6".
  - The targeted zonal search covered ratios in $(0.72,0.9)$, not all of $(2/3,1)$.
- **New check.** `code_audit1/check_binary_and_beta.py` (exact, sympy; output in `check_binary_and_beta.txt`) returns True for every check.

## 7. Formalities

- The author line and pdfauthor are exactly "Curated by Paata Ivanisvili", and the Creator and Producer fields are empty.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- No company names appear outside that sentence and the publishers in the bibliography.
- A clean rebuild in `/tmp/aud1-build` gives 15 pages with no undefined references or citations, no overfull boxes and one harmless underfull vbox (badness 3088). Its `pdftotext` output is identical to the shipped `main.pdf`; the md5 differs only through timestamps.

## Required fixes

Each "old" string occurs exactly once in `main.tex`.

**R1. Abstract, last sentence (scope).**
Old:
```
The missing step for smooth bodies near the ball is the absence of zero divisors of $B$ on smooth odd functions; numerically there are near zero divisors, so the polynomial result is quantitatively weak.
```
New:
```
For smooth bodies near the ball, uniqueness at second order is equivalent to the absence of zero divisors of $B$ on smooth odd functions modulo linear functions, which is open; numerically there are near zero divisors, so the polynomial result is quantitatively weak.
```

**R2. §1.4, first sentences (scope).**
Old:
```
Theorems~\ref{thmA} and~\ref{thmB} are restricted to spherical polynomials. The missing step for smooth bodies near the ball is the following statement.
```
New:
```
Theorems~\ref{thmA} and~\ref{thmB} are restricted to spherical polynomials. For smooth bodies near the ball, the first missing step, uniqueness at second order, is the following statement.
```

**R3. §1.4, summary of Proposition 6.1 (smoothness class).**
Old:
```
would give uniqueness to infinite order for smooth families through the ball whose Taylor coefficients are spherical polynomials, and, together with Lemma~U, for all smooth families (Proposition~\ref{prop:formal}).
```
New:
```
would give uniqueness to infinite order for smooth families through the ball whose Taylor coefficients are spherical polynomials, and, together with Lemma~U$_m$ (Lemma~U for odd functions of class $C^m$, where $m$ is the exponent in Lemma~R), for all smooth families (Proposition~\ref{prop:formal}); Lemma~U itself suffices for families that are smooth into $C^k(\Sp)$ for every $k$.
```

**R4. §6.1, the heuristic stated as a fact.**
Old:
```
that involve the operator $\chi\mapsto B(a,\chi)$, which is not elliptic (\S\ref{sec:numerics}); we do not know whether this is possible.
```
New:
```
that involve the operator $\chi\mapsto B(a,\chi)$, which heuristically is not elliptic (\S\ref{sec:numerics}); we do not know whether this is possible.
```

**R5. Remark 6.2, second sentence (smoothness class).**
Old:
```
If only $f_1$ has them, the argument needs Lemma~U only for pairs in which one factor is a spherical polynomial when $\alpha\ne\beta$:
```
New:
```
If only $f_1$ has them, the argument needs Lemma~U$_m$ only for pairs in which one factor is a spherical polynomial when $\alpha\ne\beta$ (Lemma~U suffices if $f_2$ is smooth into $C^k(\Sp)$ for every $k$):
```

## Optional suggestions

Each "old" string is unique in `main.tex`.

- **O1** (§6.3, Reading). `with at most a third in any single degree` → `with at most $0.334$ of it in any single degree`.
- **O2** (§7, `check_R3_remainder`). `between $7.6$ and $13.4$ on both branches` → `between $7.55$ and $13.37$ on both branches`.
- **O3** (§7, zonal scripts). `and a targeted search in degree at most $10$ found none.` → `and a targeted search in degree at most $10$ for ratios in $(0.72,0.9)$ found none.`
- **O4** (§7, zonal scripts; the claim is not proved in the paper). `A continuous solution would have to start at a zero of an auxiliary function` → `By the hostile audit's analysis, which is not reproduced here, a continuous solution would have to start at a zero of an auxiliary function`.
- **O5** (Remark 4.7(2)). `shows that this order is attained` → `indicates numerically that this order is attained`.
- **O6** (proof of Proposition 6.1; $r'$ is undefined). `For the second, $\sigma$ is an isometry of $C^m(\Sp)$, so $\{\varphi\text{ odd}:\|e_2+\varphi\|_{C^m}<r'\}$ is convex and symmetric,` → `For the second, fix $r'\in(0,r]$ such that the bounds on $D\cE$ and $D^2\cE$ above hold for $\|f\|_{C^m}<r'$; since $\sigma$ is an isometry of $C^m(\Sp)$, the open set $\{\varphi\text{ odd}:\|e_2+\varphi\|_{C^m}<r'\}$ is convex and symmetric,`.
- **O7** (Remark 3.2; strict positivity needs strictness). `Chebyshev's covariance inequality for the two increasing functions` → `Chebyshev's covariance inequality, in its strict form, for the two strictly increasing functions`.
- **O8** (§1.4; the bound is numerical). `while this ratio is at least about $0.36$ in degree $3$` → `while in degree $3$ this ratio appears to be at least about $0.36$`.
- **O9** (§1.2; page numbers are the preprint's, and the chapter is pp. 445–468). `The survey \cite[\S6, p.~19]{ANRY23}` → `The survey \cite[\S6, p.~19 of the authors' preprint]{ANRY23}`.
- **O10** (proof of Lemma 5.1; $K|u^\perp+tu$ has empty interior). `inclusion of convex bodies is equivalent to the inequality of their support functions` → `inclusion of non-empty compact convex sets is equivalent to the inequality of their support functions`.
- **O11** (§1.3; consistency with Lemma U). `asks whether $V_\varphi$ determines an odd function $\varphi$ up to sign and modulo $H_1$` → `asks whether $V_\varphi$ determines an odd smooth function $\varphi$ up to sign and modulo $H_1$`.
- **O12** (§2.1). `\cite[Thm.~25.5]{Roc70}` → `\cite[Thm.~25.5 and Cor.~25.5.1]{Roc70}`.
- **O13** (no text change). Before submission, confirm the Gar26 locator (p. 37, Version 3.0) and the book locators in Sch14, Roc70 and Gar06 against the sources themselves. I could check them only against my knowledge of the books and `NOTE.md`.

Scratch files: `code_audit1/rerun_all.sh`, `code_audit1/rerun_report.txt`, `code_audit1/check_binary_and_beta.py` and `code_audit1/check_binary_and_beta.txt`.

## Confirmation round (revision 1)

Object: source commit b1c1ad0b. `main.tex` md5 is `4131ea2519c36036bb48df451ad5ba76`; it matches both the working tree and the blob at `b1c1ad0b`. `main.pdf` md5 is `68760f41230fdc450ed38a993d5412a6`, 15 pages, in the working tree.

### Verdict: PASS

1. **R1–R5 are resolved.** I took the five Old/New blocks under "Required fixes" above (the committed `AUDIT_paper_1.md` is identical to this file) and applied them to `main.tex` at 81b01957. Each old string occurred exactly once. The result is byte-identical to `main.tex` at b1c1ad0b.
2. **Nothing else changed.** `git diff 81b01957 b1c1ad0b -- paper/bonnesen-klee-uniqueness/main.tex` has four hunks, which together contain exactly R1–R5:
   - the abstract (R1);
   - §1.4 (R2 and R3);
   - §6.1 (R4);
   - Remark 6.2 (R5).

   The byte-identity check in item 1 rules out any other change. `REVISIONS.md`, "Version 1, revision 1", describes the same changes.
3. **The rebuild is clean.** I rebuilt from the b1c1ad0b source in `/tmp/aud1-conf` with three pdflatex passes. It produced 15 pages with no errors, no undefined references or citations and no overfull boxes. The one underfull vbox (badness 3088, while the output routine is active) is the same harmless one as in version 1. The `pdftotext` output of the rebuild is identical to that of the shipped `main.pdf`.
4. **Formalities are unchanged and pass.**
   - The author line and pdfauthor are "Curated by Paata Ivanisvili", and Creator and Producer are empty.
   - The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
   - There are no other company names.

The optional suggestions O1–O13 were not applied. That is acceptable, since none of them is required.
