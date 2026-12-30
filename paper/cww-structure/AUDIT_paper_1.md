Curated by Paata Ivanisvili

# N034 — paper audit no. 1: `paper/cww-structure/main.tex` and the sheet

**VERDICT: ACCEPT WITH FIXES** (0 fatal, 0 major, 6 minor, 3 cosmetic issues in the paper; 2 minor issues and the status sentences on the sheet). No theorem changes, no constant changes.

md5 of the `main.tex` that was read: `2c0ea903d9f54316f9d944028a51278a` (version 1.0, 26 pages); sheet `problem.tex`: `f87e6c6c361218be12061872473a0cd9`. Both files were taken from EX/integration/n034 (they were not yet in the branch). Started 29 December 2026, 21:03 PT; finished 22:20 PT.

**What was done.** Every proof of Sections 2-9 was derived again by hand. The first set of programs was read line by line against (C1)-(C7) and run; the second set was run. All certified statements were checked once more with own rigorous programs (Section 3). The statements about [NVV] and [Er26] were compared with the sources (Section 4). I found no gap in the logic of the proof. The proof depends on finite computations; it is a proof for a reader who accepts ball arithmetic or interval arithmetic with outward rounding.

## 1. Table of all statements

| statement | verdict | remarks |
|---|---|---|
| Abstract | VALID WITH FIX | sentence on the ends of the splittings is not right for integer s (issue 2) |
| Theorem 1.1 (i)-(vi) | VALID | every step of Section 9.2 derived again |
| Corollaries 1.2, 1.3; formula (1.3) | VALID | 1.3 needs the strict inequality in (F3), issue 1 |
| (F1), (F2), (F3) | VALID, (F3) WITH FIX | compared with the source; no computer needed there; issue 1 |
| Lemmas 2.1, 2.2, 2.3, 2.5, Proposition 2.4 | VALID | all formulas and constants recomputed by hand |
| Theorem 3.1, Lemma 3.2 | VALID | constants recomputed; no violation beyond rounding errors in 24 million random quadruples (80-bit arithmetic) |
| Lemma 3.3 (C1) | VALID | chain rule and the functions of `four_points.py` derived again; both programs run; own rigorous check |
| Proposition 4.1 (C2), Proposition 4.2, Lemma 4.3 | VALID | own rigorous check; c agrees with [Er26]; one assertion missing in the program (issue 6) |
| Proposition 4.4 (C3) | VALID WITH FIX | two places where the text does not describe the check exactly (issues 4, 5); own rigorous check |
| Lemmas 5.2, 5.3 | VALID | |
| Theorem 5.4 (C4) | VALID WITH FIX | half a sentence for the levels n > 40 (issue 3); own rigorous check |
| Lemma 5.5, Theorem 5.6, Corollary 5.7 | VALID | both cases of levels, domains after sorting, stars checked |
| Lemmas 6.1, 6.2, Proposition 6.3 (C5), Corollary 6.4 | VALID | (6.6) derived again; own rigorous check of (C5) for all zones |
| Proposition 6.5 | VALID | 16/7, window [0.7, 1.43], 7.11 > 7, 0.740 < 0.75, uniform o(1) |
| Lemma 7.1, Proposition 7.2, Lemma 7.3 (C6) | VALID | the four cases are complete; own rigorous check of (C6a)-(C6f) for all zones |
| Theorem 8.1 (C7) | VALID | also b >= 20; own rigorous check |
| Proposition 9.1 | VALID | strictness of Theorem 3.1 is used in the right cases |
| Section 10 (what the programs verify, margins) | VALID | all quoted margins found in the outputs |
| Section 11 (numbers) | VALID | all digits reproduced with an own model |
| Section 1.5 (credits) | VALID WITH FIX | issue 7 |
| Sheet: Theorem 1, Corollary 2, remaining text | VALID WITH FIX | issues S1, S2; status sentences S3 |

**The ten points of STATUS.md.** (1) Theorem 5.4: the induction is right. Step (1) uses (b) for the lower level and (d) for one domain only; (d) is an inequality between numbers, so there is no circle. `zone_tree.py` checks (5.3) with separate suprema, (5.5) with the largest r of all lower levels, eta > 0, the condition for S_4, (5.10) and (d). (2) Lemma 5.3: (5.4), the two derivatives and the passage from the pair of constants to (r,r) are right; the Lipschitz bound follows from the upper right derivative, no differentiability of X_- , X_+ is used. (3) Theorem 5.6: right, also if u has the level N+1; after sorting z_j lies in the domain of sigma_j. (4) Proposition 6.3: the iteration only shrinks valid enclosures, (6.6) is right, the tail is at most 0.35 times the last term bound. (5) Proposition 6.5: right; m and n can be chosen since u_m 2^m and v_n 2^n have positive limits. (6) Lemma 7.3: complete; for a = 1 only (7.4) is used; the third part of Case I and Case IV are right. (7) i >= 10: remainder terms, mean value forms and the induction for K_i, delta_i are right (K-4 is justified, 3.90 < 4). (8) Lemmas 3.2, 3.3: right. (9) Section 9: right; for integers i the arc [q_i, r_i] is put together from zone i-1 and zone i, and both pieces overlap in [l_i, r_i]. (10) Citations: right, see Section 4.

## 2. Issues

No fatal issue, no major issue. All replacement texts below were put into a copy of the two files and compiled (no undefined reference, no overfull box; 27 and 7 pages). The script `n034_paper_audit1_code/apply_fixes.py` makes exactly these replacements in the two files and stops if a text is not found exactly once.

**1 (minor). Section 2.1, (F3), line 134.** [NVV, Section 2.6] states the inequality with >=. The strict form is needed in Corollary 1.3 for x >= sqrt3. It follows from the proof there. Replace the first sentence of (F3) by
```latex
\item\label{F3} (\S2.6) $2\Phi(M(a,b))>\Phi(a)+\Phi(b)$ if $a<b$ and $M(a,b)\ge\sqrt3$. (In \cite{NVV} this is stated with $\ge$. The proof there gives the strict inequality, because the coefficients $\frac{x^{2k}}{2k+1}-1$, $k\ge2$, of the series used there are positive for $x\ge\sqrt3$.) Moreover
```
**2 (minor). Abstract, line 40.** For an integer s the ends do not lie in the intervals of "two dyadic neighbours". Replace "Each point of $I_s$ has exactly one extremal splitting, and its two ends lie in the intervals of the two dyadic neighbours of $s$." by
```latex
Each point of $I_s$ has exactly one extremal splitting. If $s$ is not an integer, its two ends lie in the intervals of the two dyadic neighbours of $s$; if $s$ is an integer, they lie in $I_{s-1}$ (where $I_0=\{1\}$) and beyond $\sqrt3$.
```
**3 (minor). Theorem 5.4, step (5), line 518.** The program stops at n = 40. For n > 40 the text treats only the product of the factors in (5.5); (5.3), rW + r^2|J| < 1 and eta > 0 are needed there, too. After "is less than $1+10^{-6}$." insert
```latex
For $n>40$ the conditions \eqref{e:uniq}, $rW+r^2|J|<1$ and $\eta>0$ need no computation: by \eqref{e:der} $|P_a|,|P_b|,|R_a|,|R_b|\le10^{-15}T^3$ on $Q$, and $r\le4$.
```
**4 (minor). Proposition 4.4 (b), proof, line 410.** `zone_graph.py` treats only [zeta_c, zeta_E]. Existence and uniqueness of a(b) for 1/2 <= zeta <= zeta_c are verified in `zone_far.py` (assertions in `left`, for all cells of (C6a), (C6b)). Replace "which cover $[\zeta_c,\zeta_E]$; this is \ref{Hb}." by
```latex
which cover $[\zeta_c,\zeta_E]$. For $\frac12\le\zeta\le\zeta_c$ only the existence and uniqueness of $a(b)$ is claimed; there the same bounds for $\hat g$ and $D>0$ are checked by \prog{zone\_far.py}, together with \cert{C6a} and \cert{C6b}. This proves \ref{Hb}.
```
**5 (minor). Proposition 4.4, proof, "The interval N_{i+1}", line 416.** The interval used by the program is [z_i-0.003, z_i+0.003]; for i >= 3 it reaches beyond zeta_E (zeta_E - z_i = 0.0025, 0.0020), where lambda_{i+1} is not defined by (b). The program verifies the existence of a(b) and the hypotheses of Lemma 4.3 there as well. Replace "On an explicit interval of $\zeta$ around $z_i$ the quotient" by
```latex
On the interval $z_i-0.003\le\zeta\le z_i+0.003$ ($z_0-0.0007\le\zeta\le z_0+0.0029$ if $i=0$) the existence of $a(b)$ and the hypotheses of Lemma~\ref{l:curve} are verified as well; for $i\ge3$ its right end is a little larger than $\zeta_E$. On this interval the quotient
```
**6 (cosmetic). `chain.py`.** The last loop (all j >= 20 at once) uses z_j in [0.799, 0.8001] for 20 <= j < 26, too, but this is not asserted. It is true (I checked it: 0.79948... with radius at most 7e-5). Add after the computation of G:
```python
    for j in range(20, N): assert ZT.contains(Z[j])
```
**7 (minor, credit). Section 1.5, line 122.** The equation R(a_i,b_i) = g(a_{i+1},b_{i+1}) does not occur in [Er26] in this form. Replace "with the equation $R(a_i,b_i)=g(a_{i+1},b_{i+1})$," by
```latex
with the equation $R(a_i,b_i)=g(a_{i+1},b_{i+1})$ (in \cite{Er26} in the form $R(a_i,b_i)+L(a_{i+1})=0$, $L(a_i)=P(a_i,b_i)+L(a_{i+1})$),
```
**8 (cosmetic). (F2), line 133.** The proof of both facts about K is in Section 3.1 of [NVV]. Replace `(\S2.5) $K(x)` by `(\S2.5 and \S3.1) $K(x)`.

**9 (cosmetic). Section 2.2, line 141.** The display is 3.7pt too wide. Replace it by
```latex
\begin{gather*}
\mu=\tfrac{a+b}2,\quad h=\tfrac{b-a}2,\quad d=1+h^2,\quad m=M(a,b)=\tfrac\mu{\sqrt d},\\
U=1+bh=d+\mu h,\quad V=1-ah=d-\mu h .
\end{gather*}
```
**S1 (minor). Sheet, Theorem 1 (iii).** At the ends of an arc B need not have a second derivative. Replace "$\mathbb B$ is real-analytic on every arc $I_s$, $s>0$, and $\mathbb B''+x\mathbb B'<0$ there." by
```latex
On every arc $I_s$, $s>0$, $\mathbb B$ coincides with a function $H_s$ that is real-analytic and satisfies $H_s''+xH_s'<0$ in a neighbourhood of $I_s$.
```
**S2 (minor). Sheet, proof of Corollary 2.** Same point as issue 1, and B <= c Phi is not mentioned. Replace "because $2\Phi(M(a,b))>\Phi(a)+\Phi(b)$ if $a<b$, $M(a,b)\ge\sqrt3$ \cite[\S2.6]{NVV}." by
```latex
because $\mathbb B\le c\,\Phi$ on $\R$, $\mathbb B=c\,\Phi$ on $[\sqrt3,\infty)$, and $2\Phi(M(a,b))>\Phi(a)+\Phi(b)$ if $a<b$, $M(a,b)\ge\sqrt3$ (\cite[\S2.6]{NVV}; the series in the proof there gives the strict inequality).
```
**S3 (status, after both paper audits are finished and the fixes are made).** (a) "Our progress": replace "The paper is a draft, and its audit is pending." by `Complete proofs and programs are in the paper \texttt{paper/cww-structure}, which passed two independent paper audits.` (b) "State of the checks": replace "its audit is pending. Corollary~\ref{c:attained} was added when the results were written up; it is not covered by these two checks." by `it passed two independent paper audits, which also cover Corollary~\ref{c:attained}.` (c) replace "draft, paper audit pending)" by `passed two independent paper audits)`.

## 3. Programs: what was run, what was checked independently

**Reproduction.** First set (`code/`): all programs run again (python-flint 0.9.0, 8 cores, about 45 s together); the outputs are identical with the stored files, apart from the lines with times. I compared the programs line by line with the statements (C1)-(C7) and with the text of the proofs. Second set (`code/second/`): all five programs run again, all end with CERTIFIED; I did not read them line by line.

**Own rigorous checks** (own formulas, own programs in `n034_paper_audit1_code/`; intervals of IEEE doubles with outward rounding, library values of exp and erfc widened by 1e-13; only `own_chain.py` and `own_ends.py` use ball arithmetic):

| statement | program | result |
|---|---|---|
| (C1) | `own_four.py` | A >= 0.16, B >= 0.17 on 37,610 boxes that cover [0, 0.7321] x [0,1]^2 (the true minima are larger; the bounds are not sharp) |
| (C2) | `own_chain.py` | sign conditions on own boxes Z_j for j < 26 and for all j >= 26 at once; the same digits of T_j, z_j, Lambda_j, G_j (j <= 11); c = 1.28611247743893899777215730190321033377 (error below 1.4e-39). This interval overlaps with the certified one of [Er26] divided by sqrt(2 pi). His 30-digit controls z_0,...,z_10 agree with the z_j in all 18 printed digits |
| (C3) | `own_tree.py`, `own_far.py` | slope on [x_c, e_{i+1}] > 0.30; windows with K_1,...,K_5 >= 674, 137, 137, 148, 151 and K_i >= 149 for i >= 6; (c), (d) of Proposition 4.4 |
| (C4) | `own_tree.py` | zones 0-4 and all i >= 5 at once, levels up to 60: r^ <= 0.0655, 0.870, 2.252, 3.069, 3.393, 3.643; left side of (5.3) >= 0.444, eta >= 0.290, quotient in (d) <= 0.032 |
| (C5) | `own_ends.py` | zones 0-11 one by one and all i >= 10 at once: (b) <= -0.0010, (c) <= -0.0012, (a) >= 0.0011; own recursion for the labels 2^-n, 1-2^-n |
| (C6a)-(C6e) | `own_far.py` | zones 0-6 and all i >= 7 at once: E >= 0.0011 in (a), margin >= 0.0025 in (b), all boxes of (c), (d), quotient > 0.48 in (e) |
| (C6f), (C7) | `own_c6f_c7.py` | sup g/(sqrt3-a)^4 <= 0.4775 < 0.48, for b <= sqrt3 <= 0.2514 < 0.3; (8.2), (8.3); p_min = 1.225323, p_c = 1.228856, B(a_1) = 0.2566063, M(1,3.5) <= 1.405564 < a_1 |

So every certified statement of the paper was confirmed by a third program that uses no code of the two sets (only `own_ends.py` takes the enclosures of T_i, Lambda_i, G_i from `chain.py`; `own_chain.py` confirms them). The numbers agree with the margins printed in the paper.

**Own numerical model** (`model.py`, floating point, written from the definitions): `sec11.py` reproduces c, T_j, z_j, G_j and the table of Section 11 to every printed digit; `scan.py` finds E(a,b) >= -9e-10 (rounding) in the unit c phi(sqrt3) T_i^5 for 900,000 pairs in the zones 0-5, b also beyond sqrt3, and the eight values of B; `compare_lower.py`: B lies above the certified lower bound of the paper cww-constant at all its nodes up to 1.7272 (difference between -2e-12 and 1.2e-9); `cover.py`: 0.0196, 0.6785, 2.3037, 3.2465 percent. The limits 0.3160, 0.2002, 0.2005, 0.1265, 0.0928, the four approximations of B(1.2) and the certified positions of q_1,...,r_3 (from x_c, rho_{i+1}, a_{i+1}, e_{i+1} in `zones_output.txt`) are right.

## 4. Comparison with the literature (sources opened)

- **[NVV], arXiv:2204.01336v1 (PDF and LaTeX source).** Quotation right (p. 4; the source writes $\mathcal B$, as the paper does). (F1) = Section 2.3 (least supersolution; all real pairs are covered, M(x-,x+) formula there). (F2): majorant in Section 2.5, its proof and the supersolution property in Section 3.1; B(1)=1/2 in Section 2.7. (F3) = Section 2.6, but there the inequality is stated with >=, not with > (issue 1). None of these parts uses the computer. The induction for A((s+t)/2) >= M(A(s),A(t)) is Section 3.2, with exactly the two cases named in the paper (s of level n and t of a lower level; both of level n); the two elementary inequalities for M needed there (Sections 4.3, 4.4) are proved by computer; Theorem 3.1 of the paper is their analogue. Statement right. Section 2.8 (extremal functions at binary rational values) right.
- **[Er26], version 1 of 26 December 2026 (PDF, 15 pp., and landing page).** L = log(-F'/phi), P, R and formula (12) for the b-derivative of R are the functions of Section 2 of the paper. T = R + L(m) = 0 and L(a) = P + L(m) give R(a_i,b_i) = g(a_{i+1},b_{i+1}) (not written there in this form, see issue 7). c: C = 1/(2F(1)) = 3.22380590030416921980...; divided by sqrt(2 pi) this is 1.28611247743893899777, the value of the paper; V_0 is his backward recursion (21) summed up. Limit of the quotients: root 0.20051... of 1-5y+8y^5 (Theorem 6). Quotation "the full pointwise identification of B between the contact levels open" right. "Automated assistance disclosed by the author": right (statement on the landing page). The dates are right.
- [BD15], [BGH], [CWW], [SVZZ], [NVV]: bibliographic data compared with the Crossref records, all right. The texts of [BD15], [BGH], [CWW], [SVZZ] were **not** opened (none of them is used in a proof). [N033]: file exists in the repository.

## 5. The sheet problems/N034-*/problem.tex

- Compiles (7 pages), no undefined references; no e-mail addresses. Statement, source, page of the quotation right.
- Theorem 1 of the sheet agrees with Theorem 1.1 of the paper: (iv) is weaker than in the paper (no factor T, no lower bound), the rest is the same. One wording is not exact (issue S1).
- Corollary 2 with its proof is right; I checked every step (two half-sentences are missing, issue S2).
- The enclosures of I_1, I_2, I_3 on the sheet follow from the sharper positions at the end of Section 11 of the paper.
- The report of the results of [Er26] (Theorems 1 and 6, order (sqrt3-x)^5) is right.
- The header sentence "The paper is a draft, and its audit is pending" and the paragraph "State of the checks" must be updated after the paper audits (S3).

## 6. Formal points, optional improvements, limits of this audit

**Form.** First page and pdfauthor right; acknowledgments sentence present; no company or product names elsewhere in the paper, in STATUS.md or in the programs; no e-mail addresses; no undefined references. The main.pdf in the folder agrees with a new build (26 pages). Eight output files (`code/*_output.txt`, `code/second/four_point_log.txt`) do not begin with the line "Curated by Paata Ivanisvili"; add it.

**Optional.**
1. Section 10.1: add the margins of (C6f) (0.4775 < 0.48, see above) and (C7).
2. README: name the version of `python-flint` (0.9.0 works).
3. Section 11: say where the certified positions come from: x_c < q_{i+1} <= rho_{i+1}, a_{i+1} < r_{i+1} < e_{i+1}.
4. A figure with the arcs I_1, I_{3/2}, I_2, or a small table of the symbols lambda, Lambda, xi, l, L.
5. Sheet: use the sharper positions of the paper: $[1.4054,1.4075]\subset I_1\subset[1.4011,1.4077]$, $[1.6201,1.6333]\subset I_2\subset[1.6136,1.6337]$, $[1.7010,1.7094]\subset I_3\subset[1.6989,1.7096]$.
6. Sheet, "Role of the computer": "(one for step 1," should be "(two for step 1,", since (C1) consists of two inequalities.

**The word "solved" on the sheet.** The question asks for a formula or for the extremal splittings. The second form is answered completely, and the sheet says that no closed formula is known. I have no objection to "solved".

**Not done.** The second set was run, but not read line by line. [BD15], [BGH], [CWW], [SVZZ] were not opened (bibliographic data checked). The files of the target folder were not used, except AUDIT.md, which I read after my own reading of the paper was finished. The report of the other paper auditor was not opened. The numerical statements on the sheet about W_* were tested only by `compare_lower.py`.
