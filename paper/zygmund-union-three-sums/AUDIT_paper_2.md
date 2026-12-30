Curated by Paata Ivanisvili

# N132: paper audit 2 of paper/zygmund-union-three-sums (draft)

**Verdict: ACCEPT WITH FIXES** (fatal 0, major 0, minor 3, status 1; 6 optional). All theorems are VALID.
main.tex md5 3c9b2269838e621ed5b0c1abb1c8dc8c, commit feca9b1ba. Started 30 December 2026, 04:07 PT. Finished 04:40 PT. The report of the other auditor was not opened.

## 1. Statements
| Statement | Result |
|---|---|
| **Theorem 1.1** (Section 4.1, all J; Section 4.2 and Section 5, J = 2) | VALID, three proofs checked |
| **Theorem 1.2** | VALID; the wording of (i), (ii) must be made exact (correction 1) |
| **Proposition 1.3** | VALID |
| **Theorem 1.4**, examples after it | VALID |
| Lemmas 2.1, 2.2, Prop. 2.3 (quoted) | VALID; agree with their sources |
| **Proposition 3.1** | VALID |
| Lemma 4.1, (4.1) | VALID |
| Proposition 5.1 | VALID |
| Remarks 6.1, 6.2, Prop. 6.3 | VALID |
| Lemmas 7.1, 7.2, 7.3, Remark 7.4 | VALID |
| Remarks 8.1, 8.2 | VALID; first sentence of Section 8: correction 3 |

## 2. Necessary corrections (old text, new text)

**1 (minor, wording of a theorem). Theorem 1.2 (i), (ii).** "$C(E,\Lambda_1\cup\Lambda_2)$ is bounded for all ... and all $E$" can be read as "finite for every pair and every $E$". This is always true (Mikheev, as Section 1.3 says), and then (i) would say nothing. A common bound is meant and used in the proof.
Old: `\item[(i)] $C(E,\Lambda_1\cup\Lambda_2)$ is bounded for all $\Lambda_1,\Lambda_2\in\cZ_R$ and all $E$ with $\mu(E)\ge\frac12$.`
New: `\item[(i)] There is a common bound for the numbers $C(E,\Lambda_1\cup\Lambda_2)$ with $\Lambda_1,\Lambda_2\in\cZ_R$ and $\mu(E)\ge\frac12$.`
Old: `\item[(ii)] There is $m_0<\frac12$ such that $C(E,\Lambda_1\cup\Lambda_2)$ is bounded for all $\Lambda_1,\Lambda_2\in\cZ_R$ and all $E$ with $\mu(E)\ge m_0$.`
New: `\item[(ii)] There are $m_0<\frac12$ and a common bound for the numbers $C(E,\Lambda_1\cup\Lambda_2)$ with $\Lambda_1,\Lambda_2\in\cZ_R$ and $\mu(E)\ge m_0$.`
The same on the sheet, item (xxiv). Old: `(a) $C(E,\Lambda_1\cup\Lambda_2)$ is bounded for all $\Lambda_1,\Lambda_2\in\mathcal Z_R$ and all $E$ with $\mu(E)\ge\frac12$;` New: `(a) there is a common bound for the numbers $C(E,\Lambda_1\cup\Lambda_2)$ with $\Lambda_1,\Lambda_2\in\mathcal Z_R$ and $\mu(E)\ge\frac12$;`

**2 (minor, quotation). Section 1.1.** The question is only paraphrased; the companion papers and the sheet quote it. The source speaks of a bound "depending only on the measure of $E$".
Old: `In \cite[\S3.4]{N93} he writes that it remains unclear whether there is such a bound if $\Lambda=\Lambda_1\cup\Lambda_2$ is a union of two sets of this kind.`
New: ``In \cite[\S3.4, after Corollary~3.7]{N93} he writes that it remains unclear ``whether the estimate of the constant $C(E,\Lambda)$ depending only on the measure of $E$ is possible if $\Lambda$ is a union of two spectra, each of them satisfying (3.1)'', that is, if $\Lambda=\Lambda_1\cup\Lambda_2$ with $\Lambda_1,\Lambda_2\in\cZ_R$ for some $R$.``
(Compared with the sheet and with [Iv4], [Iv5], [Iv6]; I did not open the source.)

**3 (minor). Section 8, first sentence.** As printed it says that the question is open for every pair in which no set is a union of a bounded number of $B_3$-sets. For many of these pairs the answer is known, by [Iv4], [Iv5], [Iv6] and Theorem 1.4 (the sheet says "unless another hypothesis below holds").
Old: `The question of Nazarov remains open for two sets from $\cZ_R$ if none of them is a union of a bounded number of $B_3$-sets and the measure of $E$ is at most $\frac12$.`
New: `The question of Nazarov remains open for general pairs of sets from $\cZ_R$ and $\mu(E)\le\frac12$. By Theorem~\ref{thm:main} we may assume that neither of the two sets is a union of a bounded number of $B_3$-sets. For such pairs there are bounds only under further hypotheses, as in \cite{L4,L5,L6} and in Theorem~\ref{thm:classes}.`

**4 (status, sheet).** Two sentences have to be changed when the paper is final: `The paper is a draft; its two audits are pending.` (Theorem D, end of "Credit and state of the checks") and `draft, two paper audits pending` (list of papers).

## 3. Optional corrections

**O1 (an explicit bound for J = 2; my own remark, needs a second reader).** "The proof gives no explicit function $F_{J,R}$" can be restricted to $J\ge3$. For $J=2$ the second proof is effective: *(2.2) holds with $N=\lceil CR^3m^{-16}\rceil$ and $\varepsilon=cm^{16}R^{-2}$, with absolute constants.* Proof. Let $D=\int_E\varrho\,d\mu<\varepsilon$. By Lemma 4.1 all $s_k$ are smaller than $\tau=\pi(c^{1/2}+(2/C)^{1/2})m^6/R$. So $S_\tau=\emptyset$, and (3.1) gives $\|g\|^2\le m^2\bigl[(\pi(c^{1/2}+(2/C)^{1/2})+2/C)^{1/3}+1/C\bigr]\le m^2/64$ for small $c$ and large $C$. By (4.1) $D\ge m-2(R/N)^{1/2}-\frac m4\ge\frac m2$, a contradiction. The explicit form of the reduction in [Iv2, Section 2.3] (with $c_0=\varepsilon$ there) then gives $F_{2,R}(m)=\exp\{CR^6m^{-33}\log(2R/m)\}$; I checked this last step only in outline.
**O2.** Section 1.3: [L6, Lemma 2.1] is named, but never used. Old: `We use it in the form of \cite[Lemma~2.1]{L6} and \cite[Lemma~2.2]{L4}.` New: `We use it in the form of \cite[Lemma~2.2]{L4}.`
**O3.** After Theorem 1.4: `For $n=0$ the theorem is known \cite[Theorem~1.1]{L4}.` New: `For $n=0$ the theorem is known \cite[Corollary~1.2(a)]{L4}.` (the case of two spectra; $D=0$, $R$ replaced by $\max\{R,T\}$).
**O4.** Section 1.4 and the proof of Prop. 3.1: "hexagon" is not explained. After "over all triples ... belong to $A$" add: `We call such a system $(b_i,k_i)$ a \emph{hexagon}.`
**O5.** Section 1.2: $a_{k+1}\ge3a_k$ is enough for a $B_3$-set (same proof).
**O6 (sheet, proof of (xxvi)).** Old: `in every step the set where the function is small loses at most the share $Z(q_i,S_i)/q_i$.` New: `in every step back the set where the function is not small loses at most the share $Z(q_i,S_i)/q_i$.` (The old text is correct only if "share" means a part of the circle.)

## 4. Checks, section by section (derived again; saved as I go)
- **Section 1.2, remarks after Theorem 1.1:** a_{k+1} > 3a_k gives a B_3-set (cancel common elements, compare the largest remaining one); a lacunary sequence is a union of m such sequences with q^m > 3. OK.
- **Section 2.1:** (2.1), Lemma 2.1 OK.
- **Section 3, Prop. 3.1:** (F1), (F2), the bound for #S_tau, Y, Z, eigenvalues >= -1/N, (3.3), tr Z^3 >= y^3 - R/N; the list of hexagons (q_i != p_i, so only the two 3-cycles, also if the p_i are not different); Case 1; Case 2 (positions of the six factors, k_1 = a_3-b_2, k_2 = a_2-b_2, k_3 = a_3-b_3, b_1 = a_1-k_1; Cauchy-Schwarz in a_3) all derived again. OK.
- **Section 4.1:** order of the constants OK (eta_0 is chosen before tau, tau before N); (S and -S), #S <= L, both estimates 1/4 eta_0 OK.
- **Section 4.2, Lemma 4.1:** s_0 = 0; at most 2R pairs for r != 0, k; the lower bound 4 int_0^{m/4} sin(2 pi t) dt = (4/pi) sin^2(pi m/4) >= 2m^2/pi OK. Second proof for J = 2 and (4.1) OK.
- **Section 5, Prop. 5.1:** (a)-(d) OK (each b' determines s; 4n^2/K + 16n^2/K).
- **Section 6.1, (i) => (iii) and (iii) => (ii):** (6.1), (6.2), the threshold 1/2 - c^2/4, N >= 4R/(m-m_1)^2 OK. Remark 6.2: c(R) -> 0 OK (even part = odd part up to the sign, up to the values outside the half circle); {-22,-12,-4,0,2,28} is a B_2-set.
- **Section 6.2, Prop. 6.3:** facts (1)-(4); Step 1 (both norms -> 1/2, the finite set D does not depend on l, sum |c(k)| <= 1/2, F = -1/2 on E, equality case); Step 2 (translates, linear independence against (2)) OK.
- **Section 6.3, Prop. 1.3:** |a_{n,i}| <= i^{-1/2}, the limit group (torsion-free, classes different, Z_1), convergence of the squares (i, j <= 4 eps_0^{-2}, dichotomy for H_0), conclusion with (alpha-beta)(alpha+beta) = 0 OK.
- **Section 7.1, Lemmas 7.1, 7.2:** OK (|F_1+g| <= (F_1 rho)^{1/2}, |F_2+g| <= (F_2 rho)^{1/2}, ||G_0|| <= 4 needs N >= R; affine subspace without 0).
- **Lemma 7.3 and Section 7.2:** G_i, H_r, the step from i to i-1 (at least q-Z good j for |G_i(x)| > delta_i), Jensen (n = 0 included), heredity of the class (M decreases for subsets), choice of the constants, D >= delta_0^2 kappa^2/8 OK. Example with a prime q and the threshold 1/q for one class r prime to q OK. Remark 7.4: smallest eigenvalue 2-|u+v| = 2-2|cos(pi m/q)| OK.
- **Quoted results compared with their sources:** [Iv4, Lemmas 2.1(b), 2.2] give Lemma 2.2; [Iv6, Prop. 5.1] = Prop. 2.3 (eta_0 = cm/128, c depends on J and m only); [Iv5, Theorem 1.2(b)] with D_0 = 0 and [Iv5, Definition of En] fit Prop. 5.1 word for word (same n, same range K <= nu <= n/K); [Iv4, Theorem 8.1(a)], [Iv4, Theorem 1.1] (n = 0, D = 0, the two sets in the right order), [Iv6, Cor. 1.4(a)], [Iv2, Section 1.8] (lacunary sequence and Sidon set) OK.
- **Numerical tests** (`n132_paper_3s_audit2_code/`, `outputs.txt`): Prop. 3.1 and every step of its proof (tr Z^2 <= R, eigenvalues >= -1/N, tr Z^3 <= R(tau+1/N), y <= kappa_1) in 6400 cases with many popular differences, no violation, largest quotient 0.27; Lemma 4.1 and (4.1) for the functions that are smallest on E, no violation (0.13); Prop. 5.1: largest K*sum/n^2 = 1.26 (bound 20), (a) always true; Remark 6.2: 0.175 < 0.18 found again.
- **Section 8:** |w(k)| <= s_k^{1/2}, liminf ||g|| >= m/2, falsity of Prop. 3.1 for two B_2-sets (the bound for #S_tau uses only B in Z_R) OK, given [Iv4, Theorem 8.1(a)].

## 5. Novelty, literature, sheet, formal points
- **Novelty.** Four searches (30 December 2026: unions of Sidon and $B_h$-sets with bounds that depend only on $\mu(E)$; Mikheev's theorem in quantitative form; Hare; Saucedo and Tikhonov). No earlier result like Theorem 1.1, 1.2 or 1.4 found. The constants in Hare's paper (opened) depend on the sets $E$ and $S$, not only on the measure. Bounds in terms of the measure and the $\Lambda(p)$-constant alone are known for sets of measure close to 1 only. The estimate of $\operatorname{tr}Z^3$ is a standard moment method; the paper does not claim it as new.
- **[Ha] (opened).** Theorem B is for uniformizable $\Lambda(2)$-sets, which contain all $\Lambda(p)$-sets, $p>2$; the condition concerns the finite subgroups of the dual group and is empty for connected groups. The two sentences on Hare (Sections 1.3, 6.2) and that on Mikheev are correct.
- **Data of the references** compared with Crossref or arXiv: [BC], [Ha], [Mi], [SL], [Fr] correct. **Not opened:** [Na], [Mi], [Zy1], [Zy2], [BC], [SL], [Fr].
- **Sheet N132** (Theorem D, its proof, items (xxiv)-(xxvii), "What remains open", property (8) of a counterexample): agrees with the paper; the hypotheses, the constants and the numbers of the statements are the same. "At most $2/\tau$ numbers $k$" is correct. Changes: corrections 1 and 4, optional O6.
- **Formal points.** Three runs of pdflatex: 10 pages, no warnings, no undefined references; author line, pdfauthor and acknowledgments sentence as required; no other names of companies or AI products; no e-mail addresses; every reference is cited.
