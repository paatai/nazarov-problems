Curated by Paata Ivanisvili

# PAPER AUDIT 1: paper/bilipschitz-factorization-perturbative (N082)

**VERDICT: ACCEPT WITH FIXES.** No fatal and no major issue. All proofs were derived twice, line by line, and I found no gap. The fixes concern five sentences that claim more than the theorems or the sources give (issues 1-5, minor), three cosmetic points (6-8), and the sheet (9).

- main.tex md5 692be9ccacfb47deea024ff8b0448ee1 (898 lines, commit e23ed82f7), main.pdf 22 pages.
- Time: 29 December 2026, 21:26-21:50 PT. The report of the second paper auditor was not opened. Before my own reading was finished I did not open the target folders or the sheet.
- All replacements are in `n082_paper_audit1_code/fixes.py` (usage: OLD.tex NEW.tex). Every old text occurs exactly once. The result compiles: 23 pages, no undefined references, no overfull boxes, all label numbers unchanged, abstract 1553 characters.

## 1. Statements

| Statement | Verdict | Remarks |
|---|---|---|
| Theorem 1.1, Corollary 1.2 | VALID | Section 2 read twice; same statement as Theorem P of the sheet |
| Lemmas 2.1-2.4 | VALID | 16a^2-4a = -1/4 for a = 1/8; Harnack and W^{2,p} estimates in D(z,R/4) |
| Proposition 2.5 | VALID | order C_1, delta_1, eps_0 has no circle; sum in (2.11) at most -0.1575; [GT, Theorem 9.15] applies because the zero-order coefficient is <= 0 |
| Lemma 2.6 | VALID | both E and F grad psi vanish at the nodal set; Z is removed only at the end, for the bounded function U |
| Lemma 2.7 | VALID | case beta(z) = 0, beta(z') not 0: exchange works, R(z') >= 0.98 R(z) |
| Lemma 2.8 | VALID | coefficient (z/zbar)^2 conj(mu(1/zbar)) of the reflected map checked; Schwarz-Pick in C minus {0,1}; comparison with the principal solution |
| Remark 2.9 | VALID WITH FIX | issue 5 |
| Section 3 (description only) | VALID | (3.1), (3.2) checked; agrees with constructor_C.md: scale 4(abs F + rho abs grad F), exponent 1/6, norm C^{1,1/2} x C^{1/2}, factor 1/2 |
| Theorem 4.1, Theorem 5.1, Corollary 5.8 | VALID | the combination of the two sources is complete; constants max(K,L^2), max(L/c_K,4L^2) right |
| Lemma 5.2, Lemma 5.3 | VALID | order nu, C_1, T_0, then M, s, n, e; C_1 and eta_2 do not depend on M; (5.2): issue 6 |
| Lemma 5.4 | VALID | kernel convergence, second Herglotz case excluded by monotonicity in x; no Lipschitz property used |
| Lemma 5.5 and the quadrilaterals | VALID | frequency cut-off error C/(kn); Becker with 1/4; contraction constant 1/2; (5.5) |
| Lemma 5.6, Proposition 5.7 | VALID | bound 6.02 < 7; gaps chosen before n; flux inequality (5.10) with orientation for s = 1 and s = -1 |
| Theorem 4.2 with Lemmas 7.1-7.5 | VALID | (7.2), (7.4), (7.8), (7.9), both cases of (b), final case distinction; constants depend on q_0 only |
| Theorem 4.3 with Lemmas 6.2, 6.3 | VALID | 8 pi b <= 40 b; at most four sets; delta/2 <= delta; text around it: issues 1-3 |
| Theorem 4.4 | VALID | density for fixed phi, density of the phi not constant near the circle, Kuratowski-Ulam |
| Theorem 4.5 (K-quasiconformal) | VALID | this is a second complete reading: blow-up, U has degree 1, lower bound by quasisymmetry, representing measure, contradiction |
| Theorem 4.6 | VALID | coefficients converge a.e. near p; Teichmueller-Wittich-Belinskii; signs of alpha at p^1 and p^2 |
| Remark 6.1 | indicated only | the text says so; Section 4 states it as a fact: issue 8 |
| Linear remark after Section 7 | VALID | equals (A4) of the sheet |

## 2. Issues with replacement text

**Issue 1 (minor). Abstract, line 36: two hypotheses are missing.**

(1a) If q = 0 and phi = 1, then h = id works for all F; Theorem 4.1 assumes that phi is not constant in the half disc. (1b) Theorem 4.3 excludes only solutions with 0 < inf phi <= sup phi < infinity. Its proof uses that log(phi/phi_0) is bounded (Lemma 6.2) and does not cover positive solutions that vanish on a part of the circle (for q = 0, for example, a Poisson kernel).

*(1a), line 36.* Old:
```latex
If $\varphi$ is given before $F$, then neither $\|Dh\|$ nor
```
New:
```latex
If $\varphi$ is given before $F$ and is not constant in the disc of radius $\frac12$, then neither $\|Dh\|$ nor
```

*(1b), line 36.* Old:
```latex
and no constant exists if the smallness of $q$ is measured in the conformally invariant norm
```
New:
```latex
and for solutions $\varphi$ that are bounded from above and below no constant exists if the smallness of $q$ is measured in the conformally invariant norm
```

**Issue 2 (minor). Section 1.4, line 82: the same for the text of the introduction.**

(2a) In Theorem 4.1 the solution F depends on K, and h maps the disc onto the disc with h(0) = 0; "for quasiconformal h" is too general. (2b) as (1b).

*(2a), line 82.* Old:
```latex
then for every $L$ there is a solution $F$ for which no homeomorphism $h$ with $F=\varphi\cdot(U\circ h)$, $U$ harmonic, is $L$-bi-Lipschitz in $\frac12\D$; and for quasiconformal $h$ each of the two bounds $\|Dh\|\le L$, $\|Dh^{-1}\|\le L$ fails separately (Theorem~\ref{thm:onesided}).
```
New:
```latex
then for all $K$ and $L$ there is a solution $F$ for which no homeomorphism $h$ with $F=\varphi\cdot(U\circ h)$, $U$ harmonic, is $L$-bi-Lipschitz in $\frac12\D$; and if such an $h$ is a $K$-quasiconformal homeomorphism of $\D$ onto $\D$ with $h(0)=0$, then each of the two bounds $\|Dh\|\le L$, $\|Dh^{-1}\|\le L$ fails separately (Theorem~\ref{thm:onesided}).
```

*(2b), line 82.* Old:
```latex
is open; the answer is no if $\|q\|$ is replaced by the conformally invariant norm (Theorem~\ref{thm:inv}).
```
New:
```latex
is open; for solutions $\varphi$ that are bounded from above and below by positive constants the answer is no if $\|q\|$ is replaced by the conformally invariant norm (Theorem~\ref{thm:inv}).
```

**Issue 3 (minor). Section 4.2, lines 308 and 316: the same for the text around Theorem 4.2.**

The question in italics allows all positive solutions, the next theorem only those with two-sided bounds. The heading sentence (3b) is true for Theorem 4.2 only.

*(3), line 316.* Old:
```latex
The next theorem gives a negative answer if the smallness of $q$ is measured in the conformally invariant norm $\sup(1-|z|^2)^2|q(z)|$.
```
New:
```latex
For solutions $\varphi$ that are bounded from above and below by positive constants, the next theorem gives a negative answer if the smallness of $q$ is measured in the conformally invariant norm $\sup(1-|z|^2)^2|q(z)|$.
```

*(3b), line 308.* Old:
```latex
The following results are negative results for one $F$ against all positive solutions $\varphi$.
```
New:
```latex
The following results are negative results for one $F$ against all positive solutions $\varphi$, against all solutions $\varphi$ with two-sided bounds, or against generic ones.
```

**Issue 4 (minor). Lines 85 and 344: the results of [Iv0].**

The theorems of [Iv0] on the map of [NPS] are proved for constant potentials q = lambda, lambda not 0, abs lambda small (abstract and Corollary for the one-sided bound). The text reads as if they held for all q. For all smooth q the statement is contained in Theorem 4.1, because the map of [NPS] is quasiconformal from the disc onto the disc with h(0) = 0. In line 344 the bounds C^{-1} <= phi <= C of Theorem 4.6 should be mentioned.

*(4a), line 85.* Old:
```latex
For one fixed positive solution $\varphi$ the particular map of \cite{NPS} is not uniformly Lipschitz \cite{Iv0}.
```
New:
```latex
For small constant potentials $q\ne0$ and one fixed positive solution $\varphi$ the particular map of \cite{NPS} is not uniformly Lipschitz \cite{Iv0}.
```

*(4b), line 344.* Old:
```latex
cannot be used for a Lipschitz version, whatever solution $\varphi$ one takes after $F$. For $\varphi$ given before $F$ this was shown in \cite{Iv0}.
```
New:
```latex
cannot be used for a Lipschitz version, whatever solution $\varphi$ with given two-sided bounds one takes after $F$. For $\varphi$ given before $F$ this was shown in \cite{Iv0} for small constant potentials $q\ne0$; for all smooth $q$ with $q\not\equiv0$ in $\frac12\D$ it is contained in Theorem~\ref{thm:onesided}.
```

**Issue 5 (minor). Remark 2.9, line 262: the construction is not exactly that of [NPS].**

Where beta = 2 the function phi_1 = 1-psi is a solution, as the remark says. But the construction of [NPS] with phi_1 uses F/phi_1, and here P = (1+psi)F. Both have the same conjugate function, since grad P - E = (1-psi) grad F + F grad psi = phi_1^2 grad(F/phi_1), but P = (1-psi^2)F/phi_1. So the two agree only up to terms of second order. Also "non-Lipschitz" should be "no bound that is uniform in F". Nothing in the proof depends on the remark.

*(5), line 262.* Old:
```latex
the construction is that of \cite{NPS}, but with a positive solution that depends on the nodal domain and is equal to $1$ on its boundary. The choice of one solution for the whole disc is what makes the map of \cite{NPS} non-Lipschitz: its Beltrami coefficient does not vanish on the nodal set.
```
New:
```latex
the construction is, up to terms of second order in $\psi$, that of \cite{NPS} with the positive solution $\varphi_1=1-\psi$, which depends on the nodal domain and is equal to $1$ on its boundary. Indeed $\nabla P-E=(1-\psi)\nabla F+F\nabla\psi=\varphi_1^2\nabla(F/\varphi_1)$, so $P$ and $F/\varphi_1$ have the same conjugate function, and $P=(1-\psi^2)F/\varphi_1$. In \cite{NPS} one solution serves the whole disc; then the Beltrami coefficient does not vanish on the nodal set, and there is no Lipschitz bound that is uniform in $F$ (Theorem~\ref{thm:onesided}).
```

**Issue 6 (cosmetic). (5.2), lines 422-424: "hence in the closed disc" holds for the outer bound only.**

The middle term contains cos T, and -A cos T is subharmonic, so the first inequality does not pass from the circle to the disc by the maximum principle. Only sigma M^{-1} Re B <= pi+3 eta is used in the disc (Lemma 5.6), and this is right.

*(6a), line 422.* Old:
```latex
For later use we note that (S3) gives on $\partial\D$, hence in $\overline{\D}$,
```
New:
```latex
For later use we note that (S3) gives on $\partial\D$
```

*(6b), line 424.* Old:
```latex
\sigma M^{-1}\re B\le\varsigma\theta_0+3\eta-\varsigma T-A\cos T\le\pi+3\eta .
\end{equation}
```
New:
```latex
\sigma M^{-1}\re B\le\varsigma\theta_0+3\eta-\varsigma T-A\cos T\le\pi+3\eta ,
\end{equation}
and by the maximum principle $\sigma M^{-1}\re B\le\pi+3\eta$ in $\overline{\D}$.
```

**Issue 7 (cosmetic). Line 85: [KX26].**

The abstract of [KX26] says that its constructions match the estimates of [LMNN25], "which are therefore sharp". The sentence should name these estimates.

*(7), line 85.* Old:
```latex
For large potentials the logarithmic loss that it causes is sharp \cite{KX26}.
```
New:
```latex
For large potentials the logarithmic loss that it causes in the estimates of \cite{LMNN25} cannot be avoided \cite{KX26}.
```

**Issue 8 (cosmetic). Line 331: the parenthesis after Theorem 4.4.**

It is stated as a fact; the proof is only indicated in Remark 6.1.

*(8), line 331.* Old:
```latex
because $\varphi$ may vanish on an arc of the circle.)
```
New:
```latex
because $\varphi$ may vanish on an arc of the circle; see Remark~\ref{rem:generic}, where the proof is indicated.)
```

*(8b), line 586.* Old:
```latex
\begin{remark}
If $\mathcal P_C$ is replaced by
```
New (only a label):
```latex
\begin{remark}\label{rem:generic}
If $\mathcal P_C$ is replaced by
```

**Issue 9 (minor). Sheet `problems/N082-*/problem.tex` (md5 af39a488dcddc20320eff807f64884d1).** I compared all statements: Theorem P = Theorem 1.1; (A2) = Corollary 5.8; (A4) = linear remark after Section 7; (A5)-(A10) = Theorems 4.1-4.6; (A1) is the last sentence of Theorem 4.1. Hypotheses, constants and the list of open points agree. One sentence is too general, as in issue 1:
- line 277, old: `the answer is no, for all constants at the same time (A7).` New: `the answer is no, for all constants at the same time, if only solutions with $0<\inf\varphi\le\sup\varphi<\infty$ are admitted (A7).`

Status sentences, to be changed when both paper audits are finished:
- line 211, old: `this new text has not yet been audited.` New: `this new text was then read line by line by two independent paper auditors.`
- line 268, old: `this stronger form has had no separate check so far.` New: `this stronger form was checked in the paper audits.`
- line 345, old: `22~pp., 29~December 2026; draft, paper audit pending)` New: `23~pp., 29~December 2026; paper final, passed two independent paper audits)`

## 3. Optional improvements

1. Section 1.5: besides [CZZ25] one can name I. Guillen-Mola, arXiv:2407.21145, Section 6.2: for symmetric A with determinant 1 that is Hoelder continuous near the boundary the map is C^{1,alpha} there, and for A depending on one variable only it is bi-Lipschitz. For A = phi^2 I the first case applies only if phi is constant. I opened this source.
2. Proof of Lemma 2.8, second sentence: add "and $|\mu|\le\kappa$ in $\C$", because the map h is defined on the whole sphere.
3. STATUS.md, item 7: Theorem 4.5 now has a second reader.

## 4. Sources and checks

- Opened: [NPS] arXiv versions 1 and 2 (quotation verbatim; Lemmas 3.3, 3.4, Theorems 1.4, 1.5, 2.2, 3.2, Section 5 used correctly), [CZZ25, Section 6], [KX26], [Iv0], [Iv1] (its Theorem B is the area estimate of Section 1.3).
- Not opened: the journal version of [NPS], [AM94], [Bec], [CL], [FJM], [KU], [Lax], [Mal] and the books [Ahl], [AIM], [GT], [LV]. The number of [AIM, Theorem 16.2.1] is confirmed by arXiv:1711.00041. The other theorem numbers in these sources are the usual ones, but I did not see the pages.
- Bibliographic data confirmed by Crossref: AM94, Bec, FJM, KU, Lax, LM19, LMNN25, Mal, NPS. [CL] was not found there.
- Two web searches for an earlier Lipschitz or C^1 version: nothing found. This is not an exhaustive search.
- `n082_paper_audit1_code/identities.py`: own check of (2.9), Lemma 2.1, w_z and w_zbar in Section 2.7, the reflection in Lemma 2.8, (3.1), (4.1), the matrix in Lemma 7.4, (7.2), the radial stretch in Section 8, the radius of Omega. All errors are below 1e-130 or exactly 0. No proof depends on it.
- Formal points: first page and pdfauthor right; acknowledgment sentence right; no other product names; 18 references, all cited; no double labels.

## 5. Working notes (dated)

# Paper audit 1 of paper/bilipschitz-factorization-perturbative (N082)

VERDICT: IN PROGRESS
main.tex md5 692be9ccacfb47deea024ff8b0448ee1 (commit e23ed82f7). Started 29 Dec 2026, 21:26 PT; this note 21:26 PT.

## Working notes
- 21:28 PT: Section 2 (Lemmas 2.1-2.8, Prop. 2.5, end of the proof) and Corollary 1.2 derived again. Order of constants C_1 -> delta_1 -> eps_0 has no circle; (2.10), (2.11) recomputed (-0.1575 <= -1/8); gluing in Lemma 2.6 and the case beta(z) = 0 != beta(z') in Lemma 2.7 are right; reflection coefficient in Lemma 2.8 right. No error so far. Literature claims of Section 1 still to be checked.
- 21:29 PT: (3.1), (3.2), (4.1), (4.2), Lemma 5.2 (coupling, claim (1), (2), heights), Lemma 5.3 (S1)-(S3) derived again: right. Candidate (cosmetic): after Lemma 5.3, (5.2) says "on the circle, hence in the closed disc" for a chain whose middle term is not subharmonic; only the outer bound pi+3 eta passes to the disc.
- 21:31 PT: Lemma 5.4 (blow-up, kernel, Herglotz), Lemma 5.5 (cut-off in frequency, Becker with 1/4, fixed point with constant 1/2, quadrilaterals), Lemma 5.6 (bound 6.02+o(1) <= 7, 7 eta), Prop. 5.7 (gaps before n; flux for s = 1 and s = -1 with orientation), Theorem 5.1, proof of Theorem 4.1, Cor. 5.8: derived again, right.
- 21:34 PT: Section 6 (Theorem 4.4, boxes, Lemma 6.2 with 8 pi b <= 40 b, Lemma 6.3, Theorem 4.3 (a), (b)) and Lemmas 7.1, 7.2, 7.3 derived again: right.
- 21:36 PT: Lemmas 7.4, 7.5, places, (7.8), (7.9), end of Theorem 4.2; Theorem 4.5 (no second reader before) and Theorem 4.6: derived again, right. First pass complete: no mathematical error. Next: sources, sheet, own tests, second look.
- 21:38 PT: sources: NPS v2 Section 7.1 quoted verbatim, v1 remark right, Lemmas 3.3, 3.4, Theorems 1.4, 1.5, 2.2, 3.2, Section 5 used correctly; [CZZ25, Section 6], [Iv0], [Iv1, Theorem B] right; [KX26]: one loose wording. Sheet: Theorem P = 1.1, A2 = Cor. 5.8, A4 = remark (2) after Section 7, A5-A10 = 4.1-4.6: same statements.
- 21:39 PT: own program n082_paper_audit1_code/identities.py: (2.9), Lemma 2.1, w_z, w_zbar, (3.1), (4.1), Lemma 7.4, (7.2), radial stretch, reflection of Lemma 2.8, radius of Omega: all exact. One web search: no earlier C1/Lipschitz version found.
- 21:41 PT: Section 3 agrees with constructor_C.md (scale, 4(|F|+rho|grad F|), exponent 1/6, C^{1,1/2} x C^{1/2} norm, factor 1/2, path variant = constructor A). ISSUES confirmed: [Iv0] treats only constant q (lines 85, 344); Theorem 4.3 excludes only factors with two-sided bounds (abstract line 36, line 82, line 316); Section 1.4 "for quasiconformal h" must be "K-quasiconformal, K fixed"; abstract: "given before F" needs "not constant in the half disc"; [KX26] wording. Next: second look at Section 2, 5.4-5.6, 4.5.
- 21:42 PT: second look at Section 2 (lines 100-268): every step confirmed again (constants, exchange step in Lemma 2.7, reflection, removal of Z). NEW ISSUE: Remark 2.9 (line 262) "the construction is that of [NPS]": with phi_1 = 1-psi one has grad P - E = (1-psi)grad F + F grad psi = phi_1^2 grad(F/phi_1), so the conjugate function is that of [NPS], but P = (1+psi)F is not F/phi_1 (difference of order psi^2); also "non-Lipschitz" -> "not uniformly Lipschitz".
- 21:44 PT: second look at Lemmas 5.2-5.6, Prop. 5.7, proofs of Theorems 5.1 and 4.1, Cor. 5.8 (lines 361-574) and at the proof of Theorem 4.5 and the first half of 4.6 (lines 833-870): every step confirmed again; only (5.2) "hence in \bar D" is too much (only the outer bound is used, in Lemma 5.6).
- 21:45 PT: formal checks: 18 references, all cited, data confirmed by Crossref for AM94, Bec, FJM, KU, Lax, LM19, LMNN25, Mal, NPS; no undefined/double labels; abstract 1439 characters; no names except in the acknowledgments. ISSUE LIST (draft): 1 abstract (not constant; two-sided bounds), 2 Section 1.4 (K fixed; two-sided bounds), 3 text after Thm 4.2, 4 [Iv0] only constant q (lines 85, 344), 5 Remark 2.9, 6 (5.2), 7 [KX26], 8 parenthesis after Thm 4.4. Next: second look at Sections 6, 7.
- 21:46 PT: second look at Section 6 (lines 575-646): every step confirmed again. Titles of [Iv0], [Iv1], [CZZ25], [KX26] right.
- 21:48 PT: second look at Section 7 (lines 647-832): Lemmas 7.1-7.5, places, (7.6)-(7.9), both cases of (b), conclusion, linear remark: every step confirmed again. Next: compile the fixes in a copy, write the report.
- 21:48 PT: 12 replacements compile (23 pages, no overfull boxes, no undefined references, label numbers unchanged). [AIM, Theorem 16.2.1] confirmed through arXiv:1711.00041 (the book itself was not opened). Second web search: only cases with constant determinant or coefficients of one variable have a bi-Lipschitz map (arXiv:2407.21145, Section 6.2); no earlier C1/Lipschitz version for A = phi^2 I.
