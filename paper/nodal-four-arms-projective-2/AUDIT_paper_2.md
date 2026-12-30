Curated by Paata Ivanisvili

# Second hostile audit of paper/nodal-four-arms-projective-2 (N091, second round, Parts A, B, C)

**Verdict: ACCEPT WITH FIXES** (fatal 0, major 0, minor 6, cosmetic 4). With the fixes below all proofs are complete; all theorems are correct as stated, and no exponent changes. Read: `main.tex` md5 29fcedcea6bd87a6be84d552b11f6be7 (version 1.0, 24 pages), `main.pdf` md5 cc9c145634476dcf496266daa0e9419d, branch head 62cf844aa (contains cf9640b52). Audit from 11:43 PT to 12:19 PT, Wednesday 30 December 2026. The report of auditor 1 was not opened.

**Points that only the integrator had read:** Theorem 1.5(b) with Section 5.2, the new proof of Lemma 6.1, Section 9 with small spots and touched spots, Corollary 1.2(b): all four derived again, all correct. For Theorem 1.5(b) this is the separate check that the sheet N225 asks for.

## 1. Table of statements

| statement | verdict | what was checked |
|---|---|---|
| Section 2: Lemma 2.1, (2.1), (2.2), Lemma 2.2, lower bound in Theorem 1.4 | VALID | jumps 2 sgn v(x), pairs +-x, norm 2 pi N of the kernel operator, constant in (2.2), exponents 1.1, 29/33, -17/33+58/264 < -1/4, last step 0.09 pi m^{1/2} |
| Lemma 3.1 (decoupling), Sections 3.2, 3.3 | VALID | complex parameters, traces, L^{p'} norm of the density ratio, evenness, zero at t_j = 0, maximum principle; (3.1) and (3.2) again (issue 10: place of a quotation) |
| Proposition 3.2, Lemma 3.3, (3.9) | VALID | net argument, (a) with p = 5/4, bad event, high moments: colouring, choice of T_j, nearest-point map (only 2-cycles), all exponents in eps_0 |
| Upper bound in Theorem 1.4 (Section 4.1) | VALID | identity (4.1), sum over D^-, D^+, X; exponent 3/2+eps_0 |
| Proposition 4.1; Theorem 1.6(i)-(iii) | VALID | jumps, both cases of joined sectors, tangencies on the circles, boundary term; induction over beta; q_z arcs and q_z+1 components |
| Lemma 5.1; Theorem 1.5(a) | VALID | clusters, isolated simple point, number of tuples; exponents theta, k, theta_0, m; (5.1)-(5.4) agree with [NFA, Prop. 8.2, Lemmas 8.3, 9.1, 9.3, 9.4, Section 9.5] |
| Section 5.2; Theorem 1.5(b) (no separate check before) | VALID | strip d <= Y, splitting with r = d, integral over d, scales L <= 2R; agrees with [NFA, Section 11] (jumps, identity, remainder, points |q| < R/2) |
| Lemma 6.1 (coupling, new proof) | VALID WITH FIX (1) | recurrences with beta_k, antisymmetric matrices, |k| > n, Duhamel, Parseval, Laplacian in normal coordinates; also numerically (Section 4) |
| Lemma 6.2 (non-degeneracy) | VALID WITH FIX (2) | groups at the scales D_i, analytic family and finitely many Taylor coefficients (Roytwarf-Yomdin), van der Corput, comparison with the sphere |
| Lemmas 6.3, 6.4, 6.5 | VALID | nets; R^{-130}/R^{-600} and Bezout; (A_0+1)^2 e/2 >= 112 and mesh R^{-10} against s^{A_0+1} >= R^{-9.9} |
| Lemma 7.1 (structures) | VALID WITH FIX (3) | types, classes, all constants, (7.2) |
| Lemmas 7.2, 7.3 (monotone lemma), 7.4 | VALID | three cases of the motion; empty annulus; E^+ and E^- exclude each other; first s; saddle and arms, w/2-1 >= eta rho |
| Proposition 7.5 | VALID | determinant kappa_Sigma det, tilting, hypotheses (i), (ii) of Lemma 7.3, mean over q |
| Lemma 8.1; Theorem 1.3 | VALID WITH FIX (4) | pairs (x,u), K_0, sum over Q, error R^{-2-7 delta} against a = R^{-2-6 delta}; two applications; order of the constants (Section 8.1) |
| Section 9.1, 9.2: (P), Lemma 9.1 (Euler), 9.2, 9.3 | VALID | greedy choice (discs 3R_i disjoint), chain of non-crossing partitions, both cases of a bridge (parity), size, comparison functions w_1, w_2 |
| Section 9.3: (9.3), Lemma 9.4, choice of the noise level (9.4)-(9.6) | VALID | bad discs, gamma_* <= C p^{1/2}, trace zero so that det changes by v^2/4, pigeonhole over the levels |
| Lemmas 9.5 (touched spots), 9.6 (antipodal spots) | VALID | circles without spots, 2A_0, Markov; non-contractible loops, g^-(-x) = -g^+(x), counting of pairs |
| Lemmas 9.7, 9.8, 9.9; Section 9.7; Theorem 1.1(a), (b) | VALID | convex hull and limit relation (signs for odd n); h+u <= U at the four kinds of points, w^0, U, D_w, different w give different D_w; a_0, A_1, a_1; list of subtracted domains; plane as in [FPP, Section 8.3] |
| Corollary 1.2(a), (b) | VALID | alpha > 5/7; R^7 against the bound n^2 R^{-1-c} |
| Abstract, introduction, credits, Section 10 | VALID WITH FIX (5, 6) | see Sections 2 and 3 |
| Sheets N091 (11), (12), (14), (15), N096 Theorem 7, N088, N225; first paper | agree | see Section 3 |

## 2. Issues with replacement texts
Line numbers refer to `main.tex`. The program `n091_AUDIT_paper_P2_2_code/apply_fixes.py` contains all 16 replacements; put into a scratch copy they compile without errors, undefined references or overfull boxes (24 pages).

**1. [minor] Lemma 6.1(b).** For R_1 <= n < 3R_1 the disc B(o,11R_1) of the proof does not fit into the normal coordinates (11R_1 > pi N). The lemma is used only for n >= R^2.
  - line 529, old: `\textup{(b)} If $n\ge R_1$, then`
    new: `\textup{(b)} If $n\ge10R_1$, then`

**2. [minor] Lemma 6.2.** The proof for the sphere compares the covariances by Lemma 6.1(b), which covers the disc of radius 10R_1 and not 100R_1. All uses (Lemma 6.3, (7.2), Section 9.3) need only 10R_1.
  - line 549, old: `in a disc of radius $100R_1$.`
    new: `in a disc of radius $10R_1$.`

**3. [minor] Lemma 7.1(b).** "always N_y <= R^C" has a C of the order of J, so for E N_y^2 <= C an exceptional event of probability O(R^{-60}) is not small enough. The event in Lemma 6.3 is in fact smaller than every power.
  - line 609, old: `for $J\le q'\le Q_0$, where $Q_0$ is as large as we like if $\delta_6$ is small.`
    new: `for $J\le q'\le Q_0$, where $Q_0$ is as large as we like if $\delta_6$ is small; the exceptional event in Lemma~\ref{lem:clusters} comes from (Q4), so its probability is $O(R^{-A})$ for every $A$.`

**4. [minor] Lemma 8.1.** A_rho(x) refers to the disc about x in the metric of the space. In normal coordinates about q the discs about x != q of the two spaces are different, so chi need not have A_rho(x) in the space of G. It has A_{rho-1}(x), and the proof of Lemma 7.3 has room for this.
  - line 699, old: `If there is one, then $q$ is $(a,\rho)$-harmful for $\mathbb G$, with $\chi=\mathbb F-uK_q$, and $x\in\mathrm{NC}_{b_+}(\mathbb G)\cap Q$.`
    new: `Suppose that there is one, and let $\chi=\mathbb F-uK_q$. In the common coordinates the distances of the two spaces differ on $B(q,5R_1)$ by at most $CR_1^3n^{-2}\le1$. So the disc of radius $\rho-1$ about $x$ in the space of $\mathbb G$ is contained in the disc $B(x,\rho)$ of the space of $\mathbb F$, and $\chi$ has the property $A_{\rho-1}(x)$ in the space of $\mathbb G$. Hence $q$ is $(a,\rho-1)$-harmful for $\mathbb G$, and $x\in\mathrm{NC}_{b_+}(\mathbb G)\cap Q$.`
  - line 699, old: `We sum over $Q$ and use Proposition~\ref{prop:harmful} for $\mathbb G$:`
    new: `We sum over $Q$ and use Proposition~\ref{prop:harmful} for $\mathbb G$ and $\rho-1$; its proof gives $\pi_4^{\mathbb G}(\eta\rho)$ on the right side, because $\frac w2-1\ge\eta\rho$ in the proof of Lemma~\ref{lem:monotone} also for $w=\frac{\rho-1}{8J+4}-1$:`
  - line 701, old: `c\,a\,\pi_4^{\mathbb F}(\rho)-O(R^{-27})\le C\,\P\{q\text{ is }(a,\rho)\text{-harmful for }\mathbb G\}`
    new: `c\,a\,\pi_4^{\mathbb F}(\rho)-O(R^{-27})\le C\,\P\{q\text{ is }(a,\rho-1)\text{-harmful for }\mathbb G\}`

**5. [minor] Section 1.1, the source question.** The paraphrase changes the question: the authors ask for diameters much larger than 1/n and, as an example, for diameters comparable to n^{-alpha}, not at least n^{-alpha}. The first paper quotes it verbatim.
  - line 61, old: `Nazarov and Sodin \cite[Question~6.2]{NS10} asked for the mean of this number, in particular for $R=n^{1-\alpha}$ with $0<\alpha<1$.`
    new: `Nazarov and Sodin \cite[Question~6.2]{NS10} asked: ``Estimate the mean number of large components of the nodal set whose diameter is much bigger than $1/n$. For instance, of those whose diameter is comparable to $n^{-\alpha}$ with $0<\alpha<1$.'' We study $\E N_R(f_n)$, in particular for $R=n^{1-\alpha}$.`

**6. [minor] Section 1.3.** The two lower bounds are proved only for large n ([NFA, Theorems 1.2, 1.3]). For n = 1, 2 the number of nodal components is constant (1 and 2), so Var N(f_n) = 0 and the first bound is false; for n < 1/kappa_0 the maximum in (1.1) is over the empty set.
  - line 102, old: `Known are $cn^{1+\kappa}\le\Var N(f_n)\le Cn^{5/2}$ with a very small $\kappa>0$ \cite{NFA,VU}, and`
    new: `Known are $cn^{1+\kappa}\le\Var N(f_n)\le Cn^{5/2}$ for large $n$, with a very small $\kappa>0$ \cite{NFA,VU}, and`
  - line 106, old: `with an absolute constant $\kappa_0>0$ \cite[Theorem~1.3]{NFA}.`
    new: `for $n\ge n_0(\eps)$, with an absolute constant $\kappa_0>0$ \cite[Theorem~1.3]{NFA}.`

**7. [cosmetic] Section 9.3, bad discs.** The net for the centre has about (R/t_c)^2 = R^{6+2 eps} points up to logarithms, so the exponent is not at most 5. Harmless because of the 80 circles.
  - line 795, old: `where $C$ is an absolute constant that comes from the position of the centre and is at most $5$.`
    new: `where the first factor comes from the position of the centre, and $C\le7$ in the exponent.`

**8. [cosmetic] Lemma 7.1, proof of (a).** e_0 is a point here and the number b_+ r_1/100 a few lines later.
  - line 607, old: `(a) Let $s=s_0=R^{-\delta_6}$, and let $e_0=x,e_1,\dots,e_q$ be a maximal subset`
    new: `(a) Let $s=s_0=R^{-\delta_6}$, and let $p_0=x,p_1,\dots,p_q$ be a maximal subset`
  - line 607, old: `There are less than $J^2+1$ distances $|e_j-e_l|$,`
    new: `There are less than $J^2+1$ distances $|p_j-p_l|$,`
  - line 607, old: `For this type $|e_j-e_l|<s_{i-1}$ is an equivalence relation`
    new: `For this type $|p_j-p_l|<s_{i-1}$ is an equivalence relation`

**9. [cosmetic] Lemma 9.2, proof.** The closure can touch {d = 2r_0}, and then the functions are not equal in a neighbourhood of it. Equality on the closure is enough.
  - line 775, old: `does not meet $\{d(\cdot,\mathfrak c)\le2r_0\}$. Then $g^+=g^-$ in a neighbourhood of its closure, so it is a component`
    new: `does not meet the open set $\{d(\cdot,\mathfrak c)<2r_0\}$. Then $g^+=g^-=h$ on its closure, so it is a component`

**10. [cosmetic] Section 3.2.** The bound e^{-2k} for the variance is not in the statement of [LNC, Lemma 2.2] but in the proof of its part (d).
  - line 256, old: `By \cite[Lemma~2.2]{LNC}, in the units of $X$,`
    new: `By \cite[Lemma~2.2(b)]{LNC}, in the units of $X$,`
  - line 260, old: `at the points of $B(y,4)$ is at most $e^{-2k}$.`
    new: `at the points of $B(y,4)$ is at most $e^{-2k}$, by the proof of \cite[Lemma~2.2(d)]{LNC}.`

## 3. Quotations, credits, first paper, sheets
- **Opened and compared, hypotheses included:** [FPP] Theorems 1.1(a), 1.3, Lemmas 1.6, 2.1-2.3, 3.1, 3.2, 4.1, 7.2, 7.4, (2.1), (3.2), (7.9), Sections 1.5, 3.1, 7.3, 8.3, 9; [NFA] Theorems 1.1, 1.3, Lemmas 2.2, 2.6, 8.3, 9.1, 9.3, 9.4, Proposition 8.2, (8.4), Sections 9.5, 11; [LNC] Lemma 2.2, Theorem 4(a); [NDB] Theorem 8; [NLT] Lemma 3.1, Theorem 1.6; [VU] Theorem 1.1; arXiv versions of NS10 (Question 6.2), KMS12 (Theorem 1.4); for the sentences on earlier work also NS20, BMM20, BMM22, KST23, GV20, Riv21, MRV23 (not read completely). All fit, except for issues 5, 6 and 10.
- **Not opened** (books and journals): AT07, AW09, Jan97, RY97, KKL88, Tal94, Cha14, Fre97, SW01, BS07. Used from them are standard facts. The bibliographical data of 18 published items were compared with Crossref, NS10 with arXiv: correct.
- **Source question.** Question 6.2 of Nazarov and Sodin is answered only in part, and the paper says so: lower bound that tends to infinity for alpha > 5/7, order open, windows [n^{-alpha}, 2n^{-alpha}] open.
- **Credits.** Kahn-Kalai-Linial, Talagrand, Keller-Mossel-Sen, Rivera, Muirhead-Rivera-Vanneuville, Freedman, Nazarov-Sodin and Beliaev-McAuley-Muirhead are described correctly. L_n = (2 pi)^{1/2} p(0) follows from (2.2) and the Kac-Rice formula for the level; I derived it again. Two searches (30 December 2026) found no earlier bound of the type of Theorems 1.1, 1.3, 1.4, 1.5; this does not prove novelty.
- **First paper.** Its note of 30 December 2026 (exponents 7 and 5, L_n) and the note in `nodal-four-arms` agree with Theorems 1.1, 1.3, 1.4, 1.5.
- **Sheets.** N091 (11), (12), (14), (15), N096 Theorem 7, N088 and N225 (addition after (12)) state exactly what is proved here; R <= cn on N091 (15) is R <= n/20 in the paper. N091 (13) has n >= 13, the companion paper [NLT] n >= 11; this is intended (see `AUDIT.md` of the target). After the two paper audits the words "claimed, audit pending" on N225 can be removed: Section 5.2 is now checked.
- Remark 8.2(b) and Remark 9.10 describe the records correctly (inequality (12) of the blind report; constructor's text).

## 4. Own computations (folder `n091_AUDIT_paper_P2_2_code`; no proof depends on them)
- `coupling_l2.py`: the recurrence for Q_k holds to 10^{-9} (n = 40, 100, 200); N^2|Q(r)-J(r)| <= 0.11 (r+r^3) for all r < pi N, so C = 0.012 is enough in Lemma 6.1(a); for 1 << r << n the ratio to r^3/(24 N^2) tends to 1, as Duhamel's formula predicts. So "exact up to constants" in Section 1.6 is right.
- `sign_changes.py`, `sign_changes_steps.py` (triangulated sphere; the program verifies in every step that exactly one sign has a non-contractible loop): L_4 = 3.04 +- 0.05 (600 samples), L_8 = 5.38 +- 0.08 (800 samples; a first run with 200 samples gave 4.83 +- 0.14, a third one with 188 samples on three meshes 5.13 +- 0.15 without an effect of the mesh), L_16 = 8.7 +- 0.3 and 9.6 +- 0.4 (100 samples each), L_32 = 14.7 +- 1.1 (12 samples). The numbers 3, 5.4, 8.9, 15 in Section 1.2 are right within these errors. In the same runs (2 pi)^{1/2} p(0) = 3.0, 5.1, 8.2 for n = 4, 8, 16, which agrees with L_n = (2 pi)^{1/2} p(0). Output: `sign_changes_output.txt`.

## 5. Optional improvements
1. After Theorem 1.3 mention that the weaker bound c r^{-C} is known for all 1 <= r <= cn, even and odd n [NLT, Corollary 1.9]; for r > n^{2/5} and odd n this is not contained in Theorem 1.3.
2. Section 1.5: Rivera's event is also the existence of a non-contractible loop, on the torus; this makes the relation to T closer than the text says.
3. Section 1.6: give the constant, |Q(r)-J(r)| ~ r^3/(24 N^2).
4. Lemmas 7.2, 7.3: the inequalities on the B_j' are needed only on D (B_j' may stick out of D).
5. Section 9.6, (c): the bound for the gradient of u is not used and can be dropped, also in Lemma 9.9.
6. Section 1.2: give the statistical errors of the simulated values of L_n.

## 6. Formal points
First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: yes. No e-mail address, no other name of a company or AI product. Three runs of pdflatex: no error, no undefined reference, no overfull box; the text of the new PDF is identical with the PDF in the repository. All bibliography items are cited. Nothing in the repository was changed.
