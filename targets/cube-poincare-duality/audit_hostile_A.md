Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `cube-poincare-duality`, problems N207 and N205)

File audited: `constructor_A.md`, md5 `11c33c8732dd24d3b0c6e5860403ca6a` (checked), with `code_A/`. Audit: 21 December 2026, 14:07–14:35 PT. Auditor's code: `code_audit_A/`.

## 1. Verdict

**I tried to break every step and found no fatal error. All main claims are correct.** The certificate behind Theorem Q was re-verified from the printed table and the printed matrices with independent code.

| claim | verdict |
|---|---|
| Theorem Q (quartic inequality, equality cases) | **VALID WITH FIXES** (F1: one missing sentence of justification in the proof of Lemma 3.1; the identity itself is correct) |
| Theorem A ($2\le q\le4$, equality cases) | **VALID** |
| Theorem B ($\frac43\le p\le2$, equality cases) | **VALID** |
| Corollary C ($c_p=T_p=\kappa_p=1$ on $[\frac43,2]$) | **VALID** (wording of the header: F2) |
| N205 consequences ($\kappa_p\ne s_{p'}$, $(1-\kappa_p)/(1-s_{p'})=0$ near $p=2$; $p_n=\frac43$ in item (iii)) | **VALID** |
| Gaussian corollary | **VALID WITH FIXES** (F3: one false or unproved side remark; F4: extension to $W^{1,p}(\gamma_N)$, needed for the sheet) |
| Theorem H (Part II, Hilbert-valued functions, $1.9991\le p\le2$) | **VALID** |
| Item E' ($T_p<1$ on $[1,1.1122]$) | **VALID**, given the verified Theorem C(a) of `paper/poincare-cube-lp` |
| Novelty | **NEW AS FAR AS WE CAN TELL**; the literature section must be completed (F5, F6) |

No fix changes a statement of a theorem. The patch `code_audit_A/constructor_A_fixes.diff` contains F1–F6 (apply with `patch -p1` from the repository root).

## 2. Fixes (exact text)

**F1 (proof of Lemma 3.1, first paragraph).** The text says that both sides of (3.3) depend only on the seven region counts. For the block 3ooo this needs a reason, because its vectors depend on the order of $i<j<k$. The finite check uses one representative of each vector of counts, so the reason is part of the proof. Replace "and both sides of (3.3) depend only on these numbers." by
> and both sides of (3.3) depend only on these numbers. (For the block 3ooo the vectors depend on the order of $i,j,k$, but $G_{3ooo}$ does not change under simultaneous permutations of its rows and columns, so the sum over $i<j<k$ does not depend on the names of the elements. For all other blocks the sum over $I$ is visibly independent of the names.)

**F2 (header).** Problem N207 includes $p=1$, where the value $\sqrt{2/\pi}$ is claimed in two unrefereed 2026 preprints. Replace "the first exact values in N207 for $p<2$" by
> the first exact values for $1<p<2$ (at $p=1$ the value $\sqrt{2/\pi}$ is claimed in unrefereed 2026 preprints)

**F3 (§6, end of the Gaussian corollary).** The sentence "In Gauss space the constant $1$ is not sharp." is false at $p=2$ and is proved only near $p=2$. Replace it by
> In Gauss space the constant $1$ is not sharp for $p<2$ close to $2$: there the right side can be multiplied by $1-c(2-p)$ with some $c>0$ (item (vi) of N205).

**F4 (§6, after the proof of the Gaussian corollary).** Item (vi) of N205 is stated for $W^{1,p}(\gamma_N)$, the corollary for $C^2$ functions with bounded derivatives. Add
> The inequality extends to all $\phi\in W^{1,p}(\gamma_N)$: cut-off and mollification show that $C_c^\infty(\mathbb R^N)$ is dense in $W^{1,p}(\gamma_N)$, and the three terms are continuous in the norm of this space.

**F5 (§7, list of works).** The closest form of Theorem A in the literature is missing, and so are the results for non-negative functions. Add
> - Y. Zhang, Y. Yang (arXiv:2609.26287, Theorem 2.5): for $q\ge2$ and mean-zero real or complex $h$, $\|(\sum_j|D_j\Delta^{-1}h|^2)^{1/2}\|_q\le\frac\pi2\|h\|_q$; "no assertion is made that $\pi/2$ is optimal". For real $h$ and $2\le q\le4$ Theorem A replaces $\frac\pi2$ by the sharp constant $1$.
> - P. Ivanisvili, A. Volberg: for $f\ge0$ the inequality with a better constant is known on the cube for $p=\frac32$ (Rev. Mat. Iberoam. 36 (2020), 79–97, inequality (12), constant $1/\sqrt2$) and in Gauss space for $1<p\le2$ (Anal. PDE 10 (2017), 929–942, Corollary 3, explicit constant). These results do not cover sign-changing functions, and the extremal function $x_1$ changes sign.
> - S. Bobkov, B. Volzone (arXiv:2311.03506, p. 3) on the Gaussian $L^p$ constants: "the best constants $c_p$ are unknown except for $p=1,2$".

**F6 (§7, Credit).** The duality with the field $\nabla\Delta^{-1}(g-\mathbb Eg)$ is older than the graph version cited. Replace "the duality between gradient estimates and fields with prescribed divergence is that of Ivanisvili–Nazarov–Volberg (martingale fields) and Han–Wang (integrated semigroup)" by
> the duality between gradient estimates and fields with prescribed divergence is that of Ivanisvili–Nazarov–Volberg (martingale fields) and, for $p=1$ and the field $\int_0^\infty\nabla P_tg\,dt=\nabla\Delta^{-1}(g-\mathbb Eg)$, of Ivanisvili–Li–van Handel–Volberg (arXiv:1811.05584, §2); Han–Wang (Theorem 2.4) extend the second form to weighted graphs

**F7 (§11).** Use the patches `code_audit_A/n207_sheet.diff` and `code_audit_A/n205_sheet.diff` instead of the proposed text.

## 3. What I checked by hand

**(3.1)–(3.2).** $\hat g(S)=w(S)v_S$ and $|b|^2=\sum_{A,B}|A\cap B|v_Av_B\chi_{A+B}$ give the two quartic sums over ordered quadruples with $A+B+C+D=\emptyset$. The range and the product $v_Av_Bv_Cv_D$ are symmetric (real $g$), so the three pairings contribute equally; this is the factor $\frac13$. The empty quadruple has $X=3$ and contributes $m^4$, which cancels $-m^4$. Replacing $g$ by $P_tg$ multiplies each term by $e^{-ts}$, which gives the factor $\frac s4+4$.

**Lemma 3.1.** An element of $A\cap B$ lies in $C$ and $D$ together or in neither, because $A+B=C+D$; so an index in $A\cap B$ counts only if it lies in all four sets. An element of $U$ lies in exactly one of $A,B$ and exactly one of $C,D$. Degrees: block 0 has degree 4; 1e and 1o have degree 5; 2oo, 2oe, 2ee have degree 4; the blocks 3 have degree 3 (my program prints the same numbers).
*Finitely many points suffice.* (a) With $n_4=1+m$ the points used become all non-negative integer points of sum at most 5 in seven variables. A polynomial of degree at most 5 that vanishes there is zero ($\binom{12}{5}=792$ points and as many coefficients). (b) The same with $n_{BC}=1+\cdot$, $n_{BD}=1+\cdot$, degree at most 4, sum at most 4, three variables. The polynomial identity then covers all cases with the same empty sets, also those with $n_4=0$ in (a) or $n_{BC}=0$ in (b). (c) I recomputed the printed formula: both sides equal $\frac32\sigma^3+12\sigma^2$. The counts 1715 = 1419 + 260 + 36 are right.

**(3.4) and the conclusion.** $K$ is symmetric under $A\leftrightarrow B$ and $C\leftrightarrow D$, and $K(\emptyset,\emptyset;\cdot,\cdot)=0$, so adding the empty quadruple is harmless. For fixed $U$ the sum over ordered pairs with $A+B=U$ factorises, which gives $\langle\Phi,G\Phi\rangle$. The sign is right: $(e^{-16t}\varphi)'=-4e^{-16t}(-\frac14\varphi'+4\varphi)\le0$, and $e^{-16t}\varphi(t)\to0$. *Equality:* the three coordinates used in the text were recomputed from the table; they give $v_A=0$ for $|A|\ge2$, $mv_{\{i\}}=0$, $v_{\{i\}}v_{\{j\}}=0$.

**Lemma 4.1.** The pointwise bound $|h_0|^2+r|h_1|^4\ge\ell_r(|h|)$ uses only the triangle inequality in $E$, so a vector-valued target costs nothing. The minimiser $a(x)\in[0,|g(x)|]$ gives a real decomposition of a real $g$, so only real functions enter the hypotheses. The scaling $\ell_r(t)=t^2\ell_{rt^2}(1)$ and the integral with $0<\theta<1$ give the exact constant 1. *Extra point:* $\nu$ is the uniform probability on $\Omega$ plus a unit mass at $*$, and $R$ is linear; the $q$-norms are $\mathbb E|Tg|^q+|\mathbb Eg|^q$. The hypothesis at $q=2$ is Parseval, at $q=4$ Theorem Q. *Equality for $2<q<4$:* the integrand in $r$ is non-negative and continuous, so equality holds for every $r$; $\ell_r(t)/r\to t^4$ (both bounds rechecked) gives equality in Theorem Q.

**Section 5.** (2.1), $|\psi|^q=|f|^p=f\psi$, Hölder on $\Omega\sqcup\{*\}$, Theorem A, and the division are correct; $p=\frac43$ corresponds to $q=4$. In the equality case $|\mathbb Ef|^p+\mathbb E|\nabla f|^p=\mathbb E|f|^p>0$, so equality in Theorem A follows, and $f=|\psi|^{q-2}\psi$. $T_p\ge1$ follows from Theorem B for $f-\mathbb Ef$; $x_1$ gives the upper bounds.

**Section 6.** $c_p\le T_p$ is clear. $s_{p'}<1$ for $p<2$ is Lemma 2.5(b) of the verified paper. $f_*$ is odd, so $\mathbb Ef_*=0$ and $T_p\le R_p(f_*)<1$ on $[1,1.1122]$. The remark on orderings is correct: the average over all orders of the martingale differences is $Tg$. Gaussian corollary: $D_{il}f_M=M^{-1/2}x_{il}\partial_i\phi(\zeta)+O(M^{-1})$ uniformly, $t\mapsto t^{p/2}$ is Hölder continuous, and $|\phi|^p$ grows at most quadratically, so all three terms converge.

**Part II.** I rechecked every constant.
- Lemma 8.1: $(1+\frac\delta2)(1+\delta)^2\le1+4\delta$ and $(1+\frac\delta2)(1-3.4\delta)\ge1-4\delta$ for $\delta\le\frac14$.
- Lemma 8.2: Bessel's inequality applies in each coordinate of $H_{\mathbb C}$; $\int_0^1(1-\rho^2)^{-1/2}d\rho=\frac\pi2$.
- Lemma 8.3: on $\operatorname{Re}z=1+\tau$ one has $|\Phi|\le1$ and $\|\Phi\|_2\le\alpha^{-1-\tau}$; the split at $|B|=\alpha$ and the three lines theorem with $\theta=\tau/(1+\tau)$ are correct; $\theta/(1-\theta)=\tau$.
- Lemma 8.4: $v\le4t-2t^2\le2$; the constants 55, 3.69 and 1.14 are correct.
- Final step: off $Z$ one has $\max(|L|,|k|)\ge\delta\max(s,|k|)$; $\frac34(2.001)^2\cdot3.69<11.1$; the two brackets at $\delta=10^{-3}$ are $0.00594$ and $0.15317$, larger than $\frac1{200}$ and $\frac17$; $1.9991/0.9991<2.001$.

**Section 9.** Item 1 is correct (exact recomputation). $q\ge9.92$ corresponds to $p\le1.1122$. The last sentence of item 2 is correct: Lemma 4.1 and its proof hold with any $q_1>2$ in place of 4.

## 4. What I checked by computer (`code_audit_A/`)

1. `certificate_independent.py` (nothing imported from `code_A`; the matrices are read from the LaTeX of `constructor_A.md`, the table is typed from the printed table).
   - All ten matrices are symmetric and positive definite: exact leading minors and exact coefficients of the characteristic polynomial. The printed pivots agree.
   - (3.3) holds as an identity of polynomials in the region counts, for each of the 11 choices of empty sets (none, 4 choices of one, 6 choices of two).
   - (3.3) holds for all quadruples of subsets of $\{1,\dots,n\}$, $n\le7$ ($2\,097\,151$ quadruples for $n=7$), in integers. It fails for the empty quadruple (12 against 0), so the exclusion is needed.
   - $-\frac14\varphi'(0)+4\varphi(0)$ equals the sum of squares exactly for random rational $g$, $n\le4$. Here $F(P_tg)$ is computed pointwise on the cube as a polynomial in $e^{-t}$, without (3.1)–(3.2).
2. `numerics_poincare.py` (evidence).
   - All functions on $\{-1,1\}^n$, $n\le7$: the smallest $R_p$ found for $p=\frac43,1.5,1.8$ is $1$, at single coordinates; the best value away from them is $1.0825$ for $p=\frac43$. The largest dual ratio is $1$; away from constants and coordinates it is $0.8142$ for $q=4$.
   - 15000 perturbations of $x_1$, of $1$ and of $c+x_1$ ($10^{-3}\le\varepsilon\le2$): the deficit is positive in all cases.
   - Functions of the Hamming weight and of ($x_1$, weight of the others), $n\le1500$: no value below $1$ for $p=\frac43$. As a control the same search finds $R_p=0.9926$ for $p=1.1$, $n=1500$, and $0.939$ for $p=1.05$. This agrees with the verified range $\kappa_p<1$ on $[1,1.1122]$.
   - Limit $n\to\infty$: at $p=\frac43$ the weight functions give $1.1136$ ($n=400$) and $1.1123$ ($n=1500$); the one-dimensional Gaussian minimum is $1.1118$. The Gaussian ratio crosses $1$ between $p=1.11$ and $p=1.12$, as in the paper.
3. I reran the three exact scripts of `code_A`; they reproduce the stored outputs.
4. `part2_and_examples.py`: Lemmas 8.1–8.4, the final lower bound of Theorem H, Lemma 4.1 for random maps, the exact example of §9, and $R_p(f_*)$ from the 114 integers of the paper ($0.8955$ at $p=1$, $0.99735$ at $p=1.1122$, $1.263$ at $p=\frac43$). All agree with the text.

## 5. Novelty

**Verdict: NEW AS FAR AS WE CAN TELL** for Theorems Q, A, B, Corollary C, Theorem H and the answers to N205. I found no statement of $c_p=1$ or $T_p=1$ for real functions and $1<p<2$ in all dimensions, no quartic inequality of this type, and no sum-of-squares certificate for it. The Gaussian corollary is new for sign-changing functions outside the range of N205 (vi). For $\phi\ge0$ an explicit constant is known (F5); it is $2^{-1/2}$ at $p=\frac32$ and $6^{-1/3}$ at $p=\frac43$.

Searches (21 December 2026): 18 arXiv listing queries (cube or hypercube with Poincaré, sharp, gradient, Riesz transform, sum of squares; Gaussian $L^p$ Poincaré; $p$-Laplacian), the works citing the two source papers, arXiv:1811.05584, arXiv:2407.12674, arXiv:2611.09620, Ben-Efraim–Lust-Piquard and Ivanisvili–Volberg ($\frac32$) in a citation index, and 11 web searches. Exact statements:
- Durcik–Ivanisvili–Roos (arXiv:2407.12674v2, §1.5; Adv. Math. 503 (2026), 111264), $1\le p\le2$, complex $f$: "The value of $C_p$ remains unknown except for $p=2$ where $C_2=1$." Theorem 1.10: $\|\nabla f\|_p\ge\|f-\mathbf Ef\|_p$ for $p\ge1.00114$ and $\{0,1\}$-valued $f$. Part II (arXiv:2602.20462, Theorem 1.3) proves $p=1$ for such $f$ and says "it is still open to determine the sharp constant in this inequality for *real-valued* $f$".
- Zhang–Yang (arXiv:2609.26287, Theorem 2.5): the dual inequality with $\frac\pi2$, see F5. This is the closest result.
- Ivanisvili–Li–van Handel–Volberg (arXiv:1811.05584, §§2–3, 12): the duality with $\int_0^\infty\nabla P_tg\,dt$ and its norm at most $\frac\pi2$ on $L^\infty$.
- Han–Wang (arXiv:2611.09620, Theorem 1.1 and Theorem 2.4) and the preprint on the $L^1$ constant (DOI 10.5281/zenodo.23524863): $p=1$ only.
- Domelevo–Ivanisvili–Petermichl–Volberg (arXiv:2606.20289, Theorem 1.1): $\|\vec Rf\|_p\le C(p-1)\|f\|_p$, $p\ge2$, for $\nabla\Delta^{-1/2}$. arXiv:2609.09040 (Theorem 1.2) and arXiv:2609.03993: $\nabla\Delta^{-1/p}$, $1<p\le2$, constants not sharp. arXiv:2606.28793: Banach-valued $\Delta^{-1}D_j$ with the factor $\sqrt n$.
- Bobkov–Volzone (arXiv:2311.03506), Gauss space: "the best constants $c_p$ are unknown except for $p=1,2$".
- Warning: the introduction of arXiv:2611.31854 says that "the optimal constants for Poincaré–Wirtinger inequalities on Hamming cubes" were obtained in Ben-Efraim–Lust-Piquard, arXiv:1811.05584 and Ivanisvili–Volberg ($\frac32$). I checked these works. None of them claims a sharp constant for real functions and $1<p<2$ (Ben-Efraim–Lust-Piquard: $\frac\pi2$, no sharpness claim; arXiv:1811.05584: $p=1$; Ivanisvili–Volberg: $f\ge0$).

## 6. Sheets

`n207_sheet.diff` and `n205_sheet.diff` apply with `patch -p1` from the repository root (tested on a copy). Both sheets compile in three runs with no error, no undefined reference and no overfull box (4 pages each); I looked at all pages.
- **N207:** new status line, new section "Our progress" (four statements, proof in brief, credits, open range, disclosure sentence once, audit record), updated items in "Previous results", two new references.
- **N205:** new status line; the answer near $p=2$ stands at the start of the section; (iii) is marked as superseded; (vi) now has the range $[\frac43,2]$; new item (vii); "Still open", "What remains open", credits, audit records and the note on the paper are corrected; one new reference.

The status lines say "passed hostile audit and blind reconstruction". Apply the patches only after the blind reconstruction has passed.

## 7. Remarks for the coordinator

1. The final paper `paper/poincare-cube-lp/main.tex` states the uniform inequality near $p=2$ as its main open problem (abstract, Problem 1.10, §9). Theorem B answers it. The paper needs a note or a new version.
2. Equality cases are special to real functions. For the complex function $f=x_1+ix_2$ one has $|f|^2=|\nabla f|^2=2$, so equality holds for every $p$. The theorems and the patches claim equality cases only for real $f$, so they are correct. A small search ($n\le5$) found no violation of the quartic inequality for complex $g$ (evidence only).
3. *A free corollary, not part of the audited claims.* For $1<p\le\frac43$, $T_p\ge(2/\pi)^{4-3p}$. This is larger than both published bounds, $(2/\pi)^p$ and $s_{p'}^p$.
   Proof. Let $C=\frac\pi2$, so $\|Tg\|_\infty\le C\|g\|_\infty$ (proof of Lemma 8.2) and $\mathbb E|Tg|^4\le\mathbb Eg^4$ (Theorem Q). For $\lambda>0$ let $g_1=\operatorname{sgn}(g)\min(|g|,\lambda)$ and $g_0=g-g_1$. Then $|Tg|\le|Tg_0|+C\lambda$, so $\mathbb E(|Tg|-C\lambda)_+^4\le\mathbb E(|g|-\lambda)_+^4$. Multiply by $\lambda^{q-5}$, $q>4$, and integrate over $\lambda>0$: $C^{-(q-4)}\mathbb E|Tg|^q\le\mathbb E|g|^q$. For $\mathbb Ef=0$, $q=p/(p-1)$ and $\psi=|f|^{p-2}f$, (2.1) and Hölder give $\mathbb E|f|^p\le C^{p(1-4/q)}\mathbb E|\nabla f|^p$, and $p(1-\frac4q)=4-3p$. $\square$
   It needs a second check before it is used. The patches do not contain it.
