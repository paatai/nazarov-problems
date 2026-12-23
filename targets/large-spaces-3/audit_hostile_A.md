Curated by Paata Ivanisvili

# Hostile audit A: largeness up to a logarithm for every Banach space (N141, N142)

Audited: `constructor_A.md`, md5 `831fcda418ebd5b29ae3d0df2f845663`, with the statements `blind_statements_A.md`, md5 `283db502f13c30c75c488fe29c5e68b1` (named in the task; it contains no proofs).
Work: Tuesday 22 December 2026, 03:30 PT to 04:10 PT. `blind_reconstruction_A.md` was not opened before the verdicts below were saved. All programs in `code_audit_A/` are my own; the constructor's `code_A/check_steps.py` was read after them.

## 1. Verdicts

| claim | verdict | remark |
|---|---|---|
| **Theorem 1** (every Banach space; (D) and Bessel give a solution for all $(a_j)$ with $\sum a_j^2(\ln\frac e{a_j})^\gamma\le1$, also with shifts $z_j$) | **VALID** | every line re-derived; $C$ and $\gamma$ depend on $c$ only |
| **Corollary 2** (finitely large spaces, N142) | **VALID** | |
| **Corollary 3** ($L(K)\le C'(c)(\ln em)^{\gamma/2}$) | **VALID** | |
| **Corollary 4** (spaces of cotype 2) | **VALID** | no weak$^*$ limit is used: $X=Y^*$ is complete and Theorem 1 treats infinite $J$ directly |
| **Theorem 5** (finite largeness of Bang type passes to infinite systems) | **VALID** | constant $3/(k\beta^2)$, so $5/(k\beta^2)$ holds |
| **Proposition 6** (Bessel's inequality cannot be dropped in N142) | **VALID** | all numbers checked exactly; it cannot be dropped in Theorem 1 either (Section 4) |

No error, no gap. **N141 and N142 stay open; the result is partial for both.** Required: credits F1–F3 and one change of wording F4 (Section 6). None concerns the mathematics.

## 2. Line-by-line check of Theorem 1

* **(D).** The text states (D) for finitely supported $b\ge0$; the source has all positive $b$ with $\sum b_j^2=1$. The two are equivalent up to replacing $c$ by any $c'<c$: approximate $b$ in $\ell^2$ and use $\sum_j\lvert b_j-b_j'\rvert\,\lvert f_j\rvert\le\lvert b-b'\rvert_2\lVert f\rVert$. Automatically $c\le1$.
* **2.1.** $\phi'$ is continuous, $\phi(2)=-2$, $\phi(\rho)=-2-2/\kappa=-\rho$, $-\rho\le\phi\le0$. $g$ is $C^{1,1}$ on $E$; for $E=\mathbb C$ the Hessian has the eigenvalues $\phi''(r)\in\{-1,\kappa,0\}$ and $\phi'(r)/r\le0$, so the plane is covered. On a line the exceptional set is finite and $h'$ is Lipschitz, so $h-\kappa\lvert y\rvert^2t^2/2$ is concave: (2.1). (2.2) is the parallelogram identity on $\lvert x\pm y\rvert\le2$.
* **Lemma A.** $\sum_S\alpha_j\lvert y_j\rvert\ge\frac{c^2m}2$. The indices with $\lvert y_j\rvert>\alpha_j$ take at most $\sum\lvert y_j\rvert^2\le\frac{c^2m}4$ of it. By Cauchy–Schwarz $\sum_{S'}\lvert y_j\rvert^2\ge\frac{c^4m}{16}$. Gain minus loss: $-\frac{c^4m}{16}+\frac{c^2}8\cdot\frac{c^2m}4=-\frac{c^4m}{32}$. Correct. Only (D) for one finitely supported vector and (B) are used.
* **Lemma B.** There is no minimizer and none is needed: $\Psi_\alpha$ is bounded below, every step lowers it by at least $c^4s/128$, so the descent is finite. $\sum_im_i\le64\rho\mu/c^4$ and $m_i>s/2$ give the bound for the norm. Correct for infinite $J$, since $S$ is a finite part of the bad set.
* **Proposition C.** (2.4) for $i=0$ is (2.3), for every $z$. The costs are at most $\frac{2\sqrt2}cs_i^{1/4}$; their tails are at most $\frac{12}c2^{-(3/2)^i}$ (the ratio of consecutive terms is at most $2^{-1/2}$ and $1/(1-2^{-1/2})<4$). At stage $T(j)$ one bad index would give $a_j^2\le s_{T(j)}\le(ca_j/24)^4<a_j^2$. The later changes move the coordinate $j$ by at most $a_j/2$. The index $j$ may be bad at earlier stages; this does no harm. Correct.
* **2.5.** $\rho^{T}=((3/2)^{T})^{\gamma/2}$; the bound for $T(j)$, the factor $\Gamma=(\frac32\lambda)^\gamma$ and the scaling with $\varepsilon$ (also of $z$) are correct. $C(c)=6/(c\,\varepsilon(c))$ does not depend on $J$, $m$, $z$ or $X$. The remark on $s_{i+1}=s_i^{2-\beta}$ is correct: the stage costs $O(s_i^{\beta/2})$.
* **Where each hypothesis enters.** (B): the loss term in Lemma A and $\lvert f_j\rvert\le\lVert f\rVert$. Completeness: only the limit $F=\lim v_i$.

## 3. The other claims

* **Corollary 2, 3.** Correct. In Corollary 3 the replacement $a_j'=\max(a_j,m^{-1/2})$ costs a factor 2 in the sum; $\ln\frac e{\theta a_j'}\le l(1+\ln\frac1{\theta_1}+\frac\gamma2)$ holds because $l\ge1$ and $\ln l\le l$. $K$ may be lower-dimensional: $X$ is its span.
* **Corollary 4.** $q\ge1$ and $M\ge1$ are automatic, so $c=1/(qM)\le1$. Cotype 2 is used for one finite family $b_jy_j$, Hahn–Banach for one vector.
* **Theorem 5.** $d_j^2=\sum_{n\ge n(j)}2^{-n}=2^{-(n(j)-1)}$, and (4.1) is $1+\delta+\sum_{n\ge2}4^{n-1}8^{-(n-1)}=2+\delta$. $u_j\in Y$ needs the reflexivity of $Y_N$, or $T_N^*x_j^*\in Y_N$. The maximum over the finite torus exists and $y\ne0$. $\lVert w\rVert^2+kb_j^2\lVert u_j\rVert^2\le\lVert y\rVert^2$ is the mean of the convexity inequality, and $\lVert y\rVert\le\lvert b\rvert_2$ is (B). The cluster point keeps the lower bounds because $u_j\in Y$. $2\sqrt{2+\delta}\le3$ for $\delta\le\frac14$. Correct. The theorem and item (ix) on the sheet of N141 are different statements: (ix) needs convexity of the span of the $x_j^*$ in $X^*$, Theorem 5 needs operators into $X$.
* **Proposition 6.** $\sum a_j^2\le\frac14+\frac3{16}=\frac7{16}$; $\lvert l\rvert\le r_n$ because $\lvert x_nr_n/t\rvert<r_n$ and $r_n$ is an integer; $\frac{\lvert t\rvert}{2r_n}\le\frac n{2r_n}<e_n$ for $n\ge\lvert t\rvert$. Correct.

## 4. Attempts to break the claims

* **Examples on the two sheets.** (a) $X=$ finite sequences with the $\ell^2$ norm: (D) and (B) hold, the conclusion fails, but $X$ is not complete; the construction gives $v_i\in X$ without a limit in $X$. So completeness is needed. (b) Proposition 6: (D) holds with $c=\frac12$, (B) fails. A small multiple of its target lies in the logarithmic class and is still unsolvable (the same proof with $\eta a_j$, for $n\ge\lvert t\rvert/\eta$). So **(B) is needed in Theorem 1**, not only in N142. (c) Nazarov's ellipsoids with $L(K)\ge\mathrm{const}\cdot d(K)^{-2}$: no conflict, since $C(c)>c^{-2}$. (d) The spaces $C_\Lambda$, $\Lambda=\bigcup[2^n-r_n,2^n+r_n]$, that are not large (Kulikov–Saucedo–Tikhonov: $\inf r_n2^{-n}=0$): no conflict, because (D) fails for them. Given $k$, take $N$ with $r_N\le2^{N-3k-2}$ and $n_i=N-3(k-i)$, $i\le k$. The Riesz product with the frequencies $2^{n_i}$ has no other frequency in $\Lambda$, so $\sum_i\lvert\hat f(2^{n_i})\rvert\le2\lVert f\rVert_\infty$ on $C_\Lambda$; with $b=k^{-1/2}$ on these $k$ indices the constant in (D) is at most $2k^{-1/2}$.
* **Finite systems, one index, $\dim X<\infty$:** consistent.
* **Programs** (`code_audit_A/`, outputs `*.out`). `t1`: (2.1), (2.2) on $\mathbb R$ and $\mathbb C$ for $c=1,\,0.5,\,0.1,\,0.02$; the supremum of the second difference is $\kappa\lvert y\rvert^2$ (60 digits). `t2`: Lemma A for 4000 random bodies, real and complex, random and worst positions of $V$, 60 digits: always satisfied; the decrease is at least $7.9$ times the claimed one. `t3`: the whole iteration with the true constants, 120 digits, against an adversary that returns any $f$ allowed by (D) and (B), for $c=1,\,0.5,\,0.2$, real and complex, three kinds of $z$, and for a fixed Hilbert space: (2.4), every stage cost, $\lVert F\rVert\le6/c$ and $\lvert z_j+F_j\rvert\ge a_j/2$ hold in all 58 runs. `t4`: Theorem 5 for $C(T)$-type spaces with $Y_N=\ell_1^n$, nine systems. `t5`: Proposition 6 in exact arithmetic, 17 700 pairs $(t,x_n)$. The programs are evidence only.
* **Size of the constants** (`t6`; not a defect). $\gamma(1)=14.3$, and $C(1)$ from the text is about $10^{19}$. So the bound of Corollary 3 is a statement for very large $m$.

## 5. Literature and novelty

Read: the full text of Nazarov's paper, Lust-Piquard 1997 (last section), Verreault's survey (arXiv:2203.05540, the parts on Ball and Nazarov), MathOverflow 22587, and the titles of the works citing Lust-Piquard (12) and Ball's plank theorem (111). Searched: arXiv (17 queries), DataCite with Zenodo (14 queries), the preprint servers Hexagon and World Research State (its full public index: 12 195 texts, 17 678 questions), web search (6 queries). OpenAlex lists one work citing Nazarov's paper.

**What is known and must be named.**
1. *The logarithmic class is Nazarov's.* [N97, Part 3, Proposition]: "Suppose that a sequence of numbers $a_j\in(0,\frac12)$, say, satisfies the condition $\sum_ja_j^2\lvert\log a_j\rvert^\gamma<\infty$ with some $\gamma>2$. Then there is a function $F\in U(\mathbb T)$ for which $\lvert(F,\psi_j)\rvert\ge a_j$ for every $j$." There $X=U(\mathbb T)$, the $\psi_j$ satisfy Bessel's inequality and $\int\lvert\psi_j\rvert\ge\beta$, and the proof uses Kislyakov's correction theorem. (It is on the sheet of N139, but not in the audited text.)
2. *All Banach spaces, $\ell^1$ instead of $\ell^2$.* Ball's plank theorem (Invent. Math. 104 (1991)): if $\lVert x_j^*\rVert=1$ and $\sum w_j<1$, some $x$ in the unit ball has $\lvert x_j^*(x)-m_j\rvert\ge w_j$ for all $j$, for arbitrary shifts $m_j$. [N97, Part 5] and Lust-Piquard (last section) quote it in exactly this context. It uses neither (D) nor (B), only $\inf\lVert x_j^*\rVert>0$. It gives $L(K)\le\sqrt m/d(K)$ (for complex scalars: take real parts). This, and not "almost largeness", is the best earlier bound for general $K$ that I know.
3. *The scheme "repair the exceptional set, sum the costs".* It is the scheme of de Leeuw, Kahane and Katznelson, described in [N97, Part 1] with masses $b_k\to0$ and the condition $\sum_k\lVert F_{k+1}-F_k\rVert<\infty$.

**What is new.** The generality (every Banach space with (D)), the source of the test elements ((D) itself), the potential on the coefficient sequence, and that the ratio $\rho$ of the levels does not depend on the ratio $s_{i+1}/s_i$ of the masses; the last point is what gives a power of a logarithm. I found no such theorem and no statement that implies it. Corollary 4: for vectors with bounded biorthogonal functionals in a space of cotype 2, W. B. Johnson's argument (MathOverflow 22587) gives the better bound $C\log n$ for $n$ vectors; without biorthogonality I found nothing.

**Novelty verdict:** Theorem 1 and Corollaries 2–4: **new as far as I can tell**, after the credits F1–F3. Theorem 5: new as a general statement, method of Bang and Nazarov. Proposition 6: elementary, not found elsewhere.

## 6. Required fixes (literature and wording)

* **F1.** Section 7 and both sheets: name [N97, Part 3, Proposition] as the origin of the logarithmic class (for $X=U(\mathbb T)$, every $\gamma>2$).
* **F2.** Section 6, "Before, for general $K$ only bounds that are powers of $m$ were available (for example from "almost largeness" …)": replace by "Before, the best bound known to us for general $K$ was $L(K)\le\sqrt m/d(K)$, from Ball's plank theorem". Name Ball's theorem on the sheets: all Banach spaces, $\sum a_j<\infty$, also with shifts.
* **F3.** Section 7, "new here is … the change of levels": add that repeated corrections with summable costs are the scheme of de Leeuw, Kahane and Katznelson as described in [N97, Part 1].
* **F4.** Section 9 and `MAIN_READY.txt`: "true up to a logarithm(ic factor)" → "true up to a power of the logarithm, with an exponent that depends on $c$" (here $\gamma/2\ge7.1$).
* Optional. R1: say that (D) of the source gives (D) of the text with every $c'<c$. R2: say that by Proposition 6 the Bessel inequality is needed in Theorem 1 as well. R3: all $(a_j)\in\ell^p$, $p<2$, are covered, with $\lVert F\rVert\le C(c,p)\lVert a\rVert_p$; this contains the last statement of item (viii) on the sheet of N141.

## 7. Addition (mine; a second proof is mentioned in Section 10)

**"Almost largeness" at a polylogarithmic cost.** Let $X$ satisfy (B) and (D) with constant $c$, $a_j\ge0$, $\sum a_j^2\le1$, $z_j\in E$, $0<s\le\frac12$. Then some $F\in X$ with $\lVert F\rVert\le C(c)(\ln\frac1s)^{\gamma(c)/2}$ has $\lvert z_j+F_j\rvert\ge a_j$ for all $j$ outside a set $S$ with $\sum_Sa_j^2\le s$.

*Proof.* We may assume $a_j>0$. Run the iteration of Proposition C with the same number $T$ of stages for all $j$: put $\theta=\rho^{-T}/4$, $A_j=\rho^T\theta a_j=a_j/4$, shifts $\theta z_j$. Then $\sum A_j^2\le\frac1{16}$, so (2.4) holds for $i=0$ and hence for $i\le T$, and $\lVert v_T\rVert\le6/c$. At stage $T$ the weights are $\theta a_j$, so the set $S$ where $\lvert\theta z_j+(v_T)_j\rvert<\theta a_j$ satisfies $\sum_Sa_j^2\le\theta^{-2}s_T=16\rho^{2T}2^{-4(3/2)^T}$. Take $F=v_T/\theta$, $\lVert F\rVert\le\frac{24}c\rho^T$. Since $\rho^{2T}=((3/2)^T)^\gamma$, the mass is at most $C_0(c)2^{-2(3/2)^T}$. Let $T$ be the least integer with $(3/2)^T\ge\frac12\log_2\frac{C_0}s$. Then the mass is at most $s$, $(3/2)^T\le C_1(c)\ln\frac1s$, and $\rho^T=((3/2)^T)^{\gamma/2}$. $\square$

This holds for normed spaces too (no limit is taken). It replaces the bound $C_1c^{-3}s^{-2}\log\frac2s$ of item (vi) on the sheet of N141 when $s\to0$ and $c$ is fixed. So for all square-summable $(a_j)$ the loss is a power of $\ln\frac1s$, where $s$ is the mass that one gives up.

## 8. Wording that I accept for the sheets

> *Largeness up to a power of the logarithm, for every Banach space.* For every $c\in(0,1]$ there are $\gamma=\gamma(c)$ and $C=C(c)$ with the following property. Let $X$ be a real or complex Banach space with functionals $x_j\in X^*$ such that $\sum_j|x_j(f)|^2\le\|f\|^2$, and suppose that the dual condition holds with constant $c$. If $0<a_j\le1$ and $\sum_ja_j^2(\ln\frac e{a_j})^\gamma\le1$, then some $F\in X$ with $\|F\|\le C$ satisfies $|x_j(F)|\ge a_j$ for all $j$; for arbitrary scalars $z_j$ one can also get $|z_j+x_j(F)|\ge a_j$ for all $j$. One can take $\gamma=2\ln(2+16c^{-2})/\ln\frac32$. In particular, if all finite subsystems are solvable with norm at most $C_0$, the conclusion holds with $c=1/C_0$. In finite dimension: $L(K)\le C'(c)(\ln(em))^{\gamma(c)/2}$ for all compact symmetric convex $K\subset B_2^m$ with $d(K)\ge c$; before, the best bound known to us for general $K$ was $\sqrt m/d(K)$, from Ball's plank theorem. For $X=U(\mathbb T)$ a result for this class of sequences, with every $\gamma>2$, is due to Nazarov. New as far as we can tell in this generality.
>
> *Open:* the square-summable $(a_j)$ outside this class, that is, N141 and N142 themselves. A counterexample to either needs a sequence with $\sum_ja_j^2<\infty$ and $\sum_ja_j^2(\ln\frac e{a_j})^{\gamma(c)}=\infty$.

## 9. Files

`code_audit_A/`: `common.py`, `t1_potential.py`, `t2_lemmaA.py`, `t3_iteration.py`, `t4_theorem5.py`, `t5_prop6.py`, `t6_constants.py`, `t7_almost.py`, `t8_sidon.py` (Section 4(d)), with outputs `*.out`.
`t9_second_proof.py`, `t10_sheet_proof.py` (Section 10) and `t11_byproducts.py` (Section 11) were written after the blind reconstruction had been opened.

## 10. After the verdicts: the second proof (blind reconstruction, opened at 04:11 PT)

Sections 1–9 were saved at 04:10 PT (md5 `5a4034af8dca2042820e769b88476640`; since then only the title of Section 7 and the last line of Section 9 were changed). `blind_reconstruction_A.md` finds all claims VALID, with complete proofs of its own. I read them line by line as a third reader; no objection.

**A different and simpler proof of Theorem 1.** It uses $D_\alpha(F)=\sum_j(K\alpha_j-\lvert z_j+F_j\rvert)_+^2$ with $K=4/c^2$. For $\lvert x\rvert\le T$,
$$\tfrac12\bigl[(T-\lvert x+h\rvert)_+^2+(T-\lvert x-h\rvert)_+^2\bigr]\le(T-\lvert x\rvert)^2+\lvert h\rvert^2-2T(\lvert h\rvert-\lvert x\rvert)_+,$$
and for $\lvert x\rvert>T$ the left side is at most $\lvert h\rvert^2$. With $h=\pm(Kw)^{1/2}f$, $w=\sum_B\alpha_j^2$, one step of norm $(Kw)^{1/2}$ lowers $D_\alpha$ by $Kw$. No Cauchy–Schwarz inequality is needed; so the ratio of the levels is $4/c^2$ and not $2+16/c^2$. The rest is the same iteration. (Tests: `t9_second_proof.py`; `t10_sheet_proof.py` runs the proof with general $K>2/c^2$, $q<2$ literally, as it is printed on the sheet of N141.)

**What it adds; checked by me.**
* *Exponent.* $\gamma=2\ln(4/c^2)/\ln\frac32$ is enough, and even every $\gamma>2+4\log_2\frac1c$ (its Remark 3.3). Details: for $K>2/c^2$ and $h=\pm Kcw^{1/2}f$ the gain is $\mu w$, $\mu=K(Kc^2-2)$. Let $1<q<2$, $V_s=\exp(-q^s)$. The stage $s$ costs at most $C_2K^{-s}V_s^{1-q/2}$. The index $j$ is settled when $C_2V_s^{1-q/2}\le\frac12a_j$ (then also $V_s<a_j^2$), that is, for $q^s\ge C_3\ln\frac e{a_j}$, and the loss is $K^s\le(C_4\ln\frac e{a_j})^{\ln K/\ln q}$. For $K\downarrow2/c^2$, $q\uparrow2$ the exponent $2\ln K/\ln q$ tends to $2+4\log_2\frac1c$. For $c=1$ every $\gamma>2$ is enough, as in Nazarov's proposition for $U(\mathbb T)$. So the bracket in F4 is superseded: the power of $\ln m$ in Corollary 3 can be any number greater than $1+2\log_2\frac1c$.
* *Almost largeness.* Its Lemma 3 with $F=0$, $\alpha=a$, $v=s$ gives, for $\sum a_j^2\le1$ and $0<s<1$, an $F$ with $\lVert F\rVert\le8c^{-3}s^{-1/2}$ and $\lvert z_j+F_j\rvert\ge a_j$ outside a set of mass at most $s$: for every $s$ better than the bound $C_1c^{-3}s^{-2}\log\frac2s$ of item (vi) on the sheet of N141 (the second bound there, for complex scalars, is better when $c$ is small). Its inequality (i)$_s$ gives $\lVert F\rVert\le C(\ln\frac es)^{\gamma/2}$. So my addition in Section 7 has a second, independent proof.
* *Constants.* $C(1)\approx10^5$ instead of $10^{19}$; Theorem 5 with $2.4/(k\beta^2)$; another example for Proposition 6.

**`ADDENDUM_A.md`** (constructor, 04:05 PT), Corollary 2′: if $\sum_ja_j^2(\ln(ej))^\gamma<\infty$ for some enumeration, the problem is solvable. VALID: $a_j'=\max(a_j,\frac1j)$ satisfies $\ln\frac e{a_j'}\le\ln(ej)$.

**Wording for the sheets.** In Section 8 replace "One can take $\gamma=2\ln(2+16c^{-2})/\ln\frac32$" by "Every $\gamma>2+4\log_2\frac1c$ is possible; $C$ then depends on $c$ and $\gamma$". I recommend the second proof for the sheet.

## 11. Second reading of the by-products of the blind reconstruction (its Section 10)

They are not part of the claims, and their author asks for a separate check. I read both proofs line by line and tested them (`t11_byproducts.py`). They are not on the sheets.
* **10.1, (D) in terms of random signs: VALID.** With (B), (D) is equivalent, up to the constant, to $\mathbb E\lVert\sum_j\varepsilon_jb_jx_j^*\rVert_{X^*}\ge c_1\lvert b\rvert_2$ for finitely supported $b$ ($c_1=c^2/32$ in one direction, $c=c_1$ in the other). The contraction principle costs a factor 2 for each of the real and imaginary parts, hence $4\varrho$; $G_{i+1}\le\frac12(G_i+4\varrho)$; the interval for $2^{-i/2}$ has ratio $\sqrt2$, so an integer $i\ge0$ exists.
* **10.2, a weaker integral condition in the theorem of de Leeuw, Kahane and Katznelson: VALID.** With $\Delta(A)$ as defined there, $\int^\infty\Delta(A)(A\ln A)^{-1}dA<\infty$ implies that $X$ is large, also with shifts. Checked: $\sum e_j^2=9w\sum(\lvert f_j\rvert-b_j)^2\le\frac12\delta^2w$; on $B$ both signs give a new term of at most $e_j^2$ and the old term is at least $\delta^2\alpha_j^2$; $\int_{A_{s-1}}^{A_s}\frac{dA}{A\ln A}=\ln\frac32$; $V_sV_{s+1}^{-1/2}=V_s^{1/4}$, $A_sV_s^{1/4}=\exp(-(3/2)^s)$; $\prod(1+\delta_s)<\infty$. The condition of the theorem in [N97, Part 1] is $\int^\infty\Delta(A)A^{-1}dA<\infty$. I did not search the literature for this sharper form.
