Curated by Paata Ivanisvili

# First paper audit of `paper/coefficient-problem-banach` (draft 1, 11 pages)

22 December 2026, PT. Work started 04:50, first version saved 05:20, final version 05:28.

| File | md5 | Remark |
|---|---|---|
| `main.tex`, audited | `d2abd1ff94f6b992b9758dc53a651364` | 480 lines; this is also the md5 in `STATUS.md`. The task text named `1b44b90d728235bd738328b63de855de`; no file with this md5 was in the folder. The version on disk was audited. |
| `main.pdf` | `fc9ea172730bfb18fbcbda39d1251852` | the text of a fresh compilation is identical |
| `code_audit1/fixes.diff` | see the end of the file | all findings below; tested with `patch -p1` |
| `code_audit1/optional_one_element.diff` | see the end of the file | optional addition 1, on top of `fixes.diff`: a stronger form of Theorems 1 and 2; needs a second check |
| `code_audit1/optional_ball_remark.diff` | see the end of the file | optional addition 2, on top of `fixes.diff`; needs a second check |

The report of the other auditor was not opened.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 6.

Every proof was read line by line and derived again. All statements are correct as they are stated in the body of the paper. The six findings concern the abstract, one missing earlier result and two clarifications. None of them changes a proof. In addition I propose a stronger statement that contains Theorem 1(a) and the second bound of Theorem 2 (optional addition 1 at the end).

## Findings

**1 (MINOR). The abstract does not say that the example is for real scalars.** Proposition 7 is proved for a real space, and the introduction says "at least for real scalars". The abstract says only that the inequality "cannot be omitted".

- Old: `and we give an example which shows that the inequality $\sum_j|x_j(f)|^2\le\|f\|^2$ cannot be omitted.`
- New: `and we give an example with real scalars which shows that the inequality $\sum_j|x_j(f)|^2\le\|f\|^2$ cannot be omitted.`

**2 (MINOR). Complex scalars and Ball's complex plank theorem.** The paper should say what is known for complex scalars. The construction of Section 5 does not work for them. There the numbers $-l/r_n$ divide an interval into pieces of length $1/r_n$. For complex scalars one would have to cover a disc of fixed radius by discs of the radii $a_{n,l}/|t|$, and by comparison of areas this needs $\sum_la_{n,l}^2\ge\mathrm{const}$ for every $n$. In a complex Hilbert space the Bessel inequality is not needed at all: this is the complex plank theorem (K. Ball, Bull. London Math. Soc. 33 (2001), no. 4, 433–442, Theorem 2: unit vectors $v_1,\dots,v_n$ in a complex Hilbert space, $\sum t_j^2=1$, then there is a unit vector $z$ with $|\langle v_j,z\rangle|\ge t_j$). The companion paper [CP] cites this theorem; here it is missing.

- Old: `if $F$ were a solution for them, then $F/\eta$ would be a solution for the numbers $a_j$.`
- New: the same sentence, followed by: `We do not know whether \eqref{eq:B} can be omitted for complex scalars. In complex Hilbert spaces it is not needed: by the complex plank theorem of Ball \cite{Ba01}, for all unit vectors $v_1,\dots,v_n$ of such a space and all $a_j\ge0$ with $\sum_ja_j^2\le1$ there is a vector $F$ with $\|F\|\le1$ and $|\langle F,v_j\rangle|\ge a_j$ for all $j$.`
- New entry of the bibliography before `\bibitem{BaH}`: `\bibitem{Ba01}` K. Ball, *The complex plank problem*, Bull. London Math. Soc. **33** (2001), no. 4, 433–442.

**3 (MINOR). Section 3.5: for many functions $A(\cdot)$ it is known that $X$ is large.** The section begins with "Here is an example in which the dual condition is known, but not whether $X$ is large." By [CP, Theorem 3] the space $X$ is large with respect to the families of this section if $A(\delta)\le A\exp(b\delta^{-\alpha})$ with $\alpha<\frac23$. Only for arbitrary finite functions $A(\cdot)$ this is open ([CP, Section 8, (2)]).

- Old: `Here is an example in which the dual condition is known, but not whether $X$ is large. Let $(T,\mu)$`
- New: `Here is an example in which the dual condition is known, but in general not whether $X$ is large. Let $(T,\mu)$`
- Old: `where $A(\cdot)$ is a finite function. Let $\beta\in(0,1]$. By \cite[Section~8, (2)]{CP} the space $X$ satisfies`
- New: `where $A(\cdot)$ is a finite function. Let $\beta\in(0,1]$. If $A(\delta)$ does not grow faster than $\exp(b\delta^{-\alpha})$ as $\delta\to0$, where $b\ge0$ and $\alpha<\frac23$, then $X$ is large with respect to the families considered below \cite[Theorem~3]{CP}; for arbitrary finite functions $A(\cdot)$ this is not known. But by \cite[Section~8, (2)]{CP} the space $X$ always satisfies`

**4 (MINOR). Ball's guess has two halves.** Ball asks for which spaces the property holds, and his guess is "Spaces of cotype 2". Corollary 4 concerns only one half: cotype 2 is sufficient (up to a power of a logarithm). The companion paper [LS, Remark 6.2] says this; here it should be said, too.

- Old: ``He writes that a natural guess would be ``Spaces of cotype~2''. We say that``
- New: ``He writes that a natural guess would be ``Spaces of cotype~2''. We consider only one half of this guess, namely that cotype~$2$ is sufficient. We say that``

**5 (MINOR). A phrase in the abstract cannot be understood there.** "For convex bodies in $\mathbb R^m$ the loss is at most a power of $\ln m$": no convex bodies were mentioned before, and the statement holds also for complex scalars.

- Old: `It follows that for convex bodies in $\R^m$ the loss is at most a power of $\ln m$, and that`
- New: `It follows that for $m$ functionals the loss is at most a power of $\ln m$, and that`

**6 (MINOR). The abstract omits the word "reflexive".** Theorem 6 is stated and proved for reflexive spaces $Y_N$. (For real scalars reflexivity is automatic, for complex scalars it is not.)

- Old: `by means of operators from duals of $2$-uniformly PL-convex spaces, and we give`
- New: `by means of operators from duals of reflexive $2$-uniformly PL-convex spaces, and we give`

## The special points of the task

**The iteration and the exponent.** Correct. One stage (Lemma 2.3) with $\alpha_j=R^{-n-1}a_j$ and $\rho=R^{-2n-2}\rho_{n+1}$: only indices with $|u_j(F_n)|<R^{-n}a_j$ contribute to $D_\alpha(F_n)$, so $D_\alpha(F_n)\le R^{-2n}\rho_n$ and the cost is $\frac{Rc_0}\mu R^{n+1}\rho_{n+1}^{-1/2}R^{-2n}\rho_n=C_1R^{-n}\rho_n^{1-\theta/2}$. An index $j$ is safe if $\rho_n<a_j^2$ and $C_2\rho_n^{1-\theta/2}\le\frac12a_j$; both are lower bounds for $\theta^n$ of order $\ln\frac e{a_j}$. So $R^n\le(2C_3\ln\frac e{a_j})^{\ln R/\ln\theta}$. The conditions $R>2/c^2$ and $\theta<2$ give all $\gamma>2\log_2(2/c^2)=2+4\log_2\frac1c$, and the value itself is not reached. The case $n=0$, the choice of the constants before $a$ and $z$ are given, and the scaling in Step 2 (the shifts must be scaled, too) are correct.

**Real and complex scalars.** The proof uses only $|x+h|^2+|x-h|^2=2|x|^2+2|h|^2$, $|x+h|+|x-h|\ge2\max(|x|,|h|)$ and the two signs $\pm h$. It is the same for $\mathbb R$ and $\mathbb C$. Theorem 6 uses all $\zeta\in\mathbb S$ and (1.7), which means different things for $\mathbb R$ and $\mathbb C$; the text says so. Only Proposition 7 is restricted to real scalars (findings 1 and 2).

**Theorem 2.** Correct. First bound: $c_0^3=\frac89c^3$, $R=4/c_0^2$, $\mu=2R$, $\frac{Rc_0}\mu s^{-1/2}R^2=8c_0^{-3}s^{-1/2}=9c^{-3}s^{-1/2}$. Second bound: the set $S$ has mass at most $\exp(1-\theta^n)\le s$, and $R^n\le(2\ln\frac es)^{\gamma/2}$. The set $S$ depends on $F$ and on $(a_j)$; the paper does not claim more. Completeness is not used (Remark 2.5 is right). The comparison with [CP, Theorem 8(a)] is correct.

**Corollary 4 and Ball's question.** The question is quoted correctly. The text of §3.4 (author's version) is: "… for any square-summable sequence $(w_i)$, there is a functional $\varphi$ in $X^*$ for which $|\varphi(x_i)|>w_i$ for every $i$. The obvious question is 'For which $X$ is this true?' A natural guess would be 'Spaces of cotype 2.'" Ball assumes real scalars; the corollary is for both. What the corollary says: if $Y$ has cotype 2 with constant $q$ and the unit vectors $y_j$ have the upper estimate with constant $M$, then there is a functional for all $(w_j)$ with $\sum_jw_j^2(\ln\frac e{w_j})^\gamma<\infty$, $\gamma>2+4\log_2(qM)$; the power depends on $q$ and $M$. It does not give all square-summable sequences, so the question stays open, also in the direction "cotype 2 is sufficient". The proof is correct: $q\ge1$ and $M\ge1$, the Bessel inequality by duality, one application of the cotype inequality to the vectors $b_jy_j$, no weak$^*$ limit.

**Corollary 5 and Theorem 6.** No weak$^*$ compactness is used, and none is needed. In Corollary 5 the passage from finite to infinite families is made in the dual condition (a finite part of $(b_j)$ carries most of the norm); then Theorem 1 treats the infinite family directly. In Theorem 6 the only compactness is that of $\mathbb S^{\mathbb N}$; the series $y(\zeta)$ converges uniformly by (4.3), and one functional $\phi$, which norms the extremal vector, serves for all $j$. The element $F=2\|y\|(k\beta^2)^{-1}T\phi$ lies in $X$ because the series for $T\phi$ converges absolutely in $X$. All constants were checked: $\Lambda_i=2^{1-i}$, $\sum\alpha_j^2\le\frac43$, $2(\frac43)^{1/2}<3$. Reflexivity is used exactly where the paper says.

**Proposition 7.** Correct. $\sum a_j^2\le\frac14+\frac3{16}=\frac7{16}$; since $r_n$ is an integer, the nearest integer $l$ satisfies $|l|\le r_n$; so $|u_n|\ge|t|\ge\frac12$ for all $n\ge|t|$, which is impossible in $c_0$.

**N141 and N142.** Both are correctly described as open. I found no proof and no counterexample. Theorem 1 restricts a counterexample, as Section 1.5 says; the restriction is stated correctly.

**Credits.**
- Nazarov 1997: all quotations agree word by word with the archived text of the author. The conjecture, the second question, the class $\sum a_j^2|\log a_j|^\gamma<\infty$ for $U(\mathbb T)$ with $\gamma>2$ and the weights $\frac1{k(k+1)}$ are where the paper says. The page numbers of the Russian original could not be checked from this text.
- Ball 1991: the use for $\sum a_j<\infty$ and for $L(V)\le\sqrt m/d(V)$ is correct. Ball 2001 (handbook): correct. Ball 2001 (complex plank problem): missing, finding 2.
- Bang 1951: correct (as in Nazarov's paper).
- Lust-Piquard 1997: the last section was read. Example (c) (the dual condition as an embedding of $\ell^2$ into the envelope $E_0(X)$), Proposition 15, the "general coefficient problem" and the mention of Ball's theorem are described correctly. She does not decide the conjecture.
- Kislyakov: the 1988 paper was read. It confirms both statements about his 1981 paper, which I did not see: the result for $U$ ("this set is massive for a smaller space $U$"), and the general theorem ("Theorem on Massiveness (see [7], Section 2)").
- Johnson (MathOverflow 22587): correct.
- Kashin and Tzafriri: no credit is needed. Their joint papers (random sets of uniform convergence; lower bounds for maxima of random processes) and their theorem on coordinate restrictions of operators do not concern this problem. Theorem 2 is not a selection theorem of that kind: the exceptional set is small in mass and depends on $F$, and no such result is used in the proof.

## What was checked, statement by statement

| Statement | Result |
|---|---|
| (2.1), Lemmas 2.1–2.3, Proposition 2.4, (2.5) | VALID |
| Theorem 1 (a), (b), and the remarks after it (completeness, $\ell^p$, $J=\mathbb N$) | VALID |
| Theorem 2, Remark 2.5 | VALID |
| Section 3.1 (a)–(c), explicit dependence on $Q$ | VALID |
| Corollary 3; $L(V)\le\sqrt m/d(V)$ | VALID |
| Corollary 4 | VALID |
| Corollary 5; the statement that (1.1) is not used in the first part of Section 3.4 | VALID |
| Section 3.5 | VALID; [CP, Section 8, (2)] and [CP, Proposition 4.2] contain what is used; see finding 3 |
| Theorem 6, Remark 4.1 | VALID; the constant $\frac12$ in (1.7) for complex $L^1$ was derived again |
| Proposition 7 and the reduction to $z_j=0$ after it | VALID |
| Example in Section 1.4 ($\ell^2$ with doubled coordinates, $c=2^{-1/2}$) | VALID |
| All numbers cited from [LS], [CP], [HI] | agree with the present versions of these papers, md5 of `main.tex` `5341fdf6…`, `e8d28f9f…`, `e237bcb6…` (Theorem 1.5, Question 1.4, Proposition 3.7; Theorems 1, 5, 8(a), Corollaries 4, 6, Propositions 4.2, 5.1, (1.7), Sections 1.5, 5.4, 8; Corollary 1.5, Lemma 2.2) |

The parts that `STATUS.md` lists as seldom checked (general $R$ and $\theta$, the first bound of Theorem 2, 3.1(a), Corollary 3 from Theorem 1(a), Section 3.5, Theorem 6 for real scalars, Remark 4.1) were read with special care. No objection.

## Numerical controls (evidence only)

`code_audit1/checks.py`, output in `checks.txt`, one process, 6 seconds.

- Lemma 2.1: $8\cdot10^5$ random real and complex triples, both inequalities hold up to rounding.
- The iteration with the constants of the paper in four examples (doubled coordinates in complex $\ell^2$, a random tight frame of 600 functionals in real $\ell^2_{300}$, each also with shifts; the sup norm on $\mathbb Z/128$ with the characters): (2.3), (2.4), the decrease of $D_\alpha$ in Lemma 2.2 and (2.7) hold.
- First bound of Theorem 2 for the random frame, $s=0.3,\dots,0.01$: holds with room.
- Theorem 6 for one block $\ell^1_{12}$ (complex); Proposition 7 for $n\le12$: hold.

## Sources, searches, form

- Read for this audit: Nazarov (archived author's text), Ball 1991 (arXiv), Ball's handbook chapter (author's version, §3.4 and Theorems 11, 12, 15), Lust-Piquard 1997 (last section), Kislyakov 1988 (introduction and Part II, Section 1), MathOverflow 22587, Verreault's survey, second arXiv version (§5.3: only Nazarov's theorem and applications, no word on the two questions, as the paper says), the three companion papers. Not seen: Bang 1951, de Leeuw–Katznelson–Kahane 1977, Kislyakov 1981, Davis–Garling–Tomczak-Jaegermann 1984.
- Bibliographic data of all published entries agree with Crossref and zbMATH.
- Searches on 22 December 2026: arXiv (15 queries), DataCite with Zenodo (8), Crossref (3), a public server for preprints of machine-assisted papers (6) and a title index of such papers, zbMATH, web (5). Newer works on plank theorems (2025 and 2026, among them a short proof of Ball's theorem and a paper on strong polarization) and the extension of the theorem of Kahane, Katznelson and de Leeuw to smoothness spaces (J. Anal. Math. 158 (2025)) do not touch the two questions or Ball's question. "As far as we know, the results are new" is justified.
- Form: compiles without warnings; all 14 entries of the bibliography are cited; author line, metadata and the one sentence in the Acknowledgments are as required; no internal words.

## Optional addition 1 (needs a second check): one element for all levels

`code_audit1/optional_one_element.diff`: a new Section 2.6 (one page) and a few lines after Theorem 2. The proof uses only Proposition 2.4 and Bessel's inequality for $F-F_n$.

**Proposition.** Let $X$, $\{x_j\}$, $c$, $\gamma$ be as in Theorem 1. There are $C$ and $\kappa_1>0$ that depend only on $c$ and $\gamma$ such that for all $a_j\ge0$ with $\sum a_j^2\le1$ and all $z_j$ there is one $F\in X$ with $\|F\|\le C$,
$$\sum\{a_j^2:\ |z_j+x_j(F)|<\lambda a_j\}\le C\exp(-2\kappa_1\lambda^{-2/\gamma})\quad(0<\lambda\le1),\qquad\sum_{a_j>0}a_j^2\exp\Bigl(\kappa_1\Bigl(\frac{a_j}{|z_j+x_j(F)|}\Bigr)^{2/\gamma}\Bigr)\le C.$$

*Proof in short.* Let $G=\lim F_n$ in Proposition 2.4 (for $e^{-1/2}a_j$). If $|u_j(G)|<\frac12R^{-n}a_j'$, then $|u_j(F_n)|<R^{-n}a_j'$ or $|x_j(G-F_n)|>\frac12R^{-n}a_j'$. The first set has mass at most $\rho_n$ by (2.3). By (1.1) and (2.5) $\sum_j|x_j(G-F_n)|^2\le C_2^2R^{-2n}\rho_n^{2-\theta}$, so the second set has mass at most $4C_2^2\rho_n^{2-\theta}$. Now $R^n\le(\theta^n)^{\gamma/2}$.

Why it is useful:

- It contains Theorem 1(a) (look at one term of the second sum) and the second bound of Theorem 2 with the same $F$ for all $s$ (for $z_j=0$), up to constants.
- It gives a statement without any loss for all square-summable families: for every $p<\infty$ the sum $\sum_ja_j^2(a_j/|x_j(F)|)^p$ is bounded by a constant that depends only on $c$ and $p$. The conjecture is the case $p=\infty$. For $p=2$, unit vectors in a real Hilbert space and without Bessel's inequality this is the weighted strong polarization inequality (Galicer, Ortega-Moreno, Pinasco, arXiv:2606.02567, June 2026); the diff cites it.
- Remark 2.7 there: for a given $(a_j)$ the dual condition is needed only for $b_j$ proportional to $a_j$ on finite sets.
- Remark 2.8 there: for finite $J$, by the separation theorem, there is a random element $F$ of bounded norm that satisfies $|z_j+x_j(F)|\ge\lambda a_j$ for every single $j$ with probability at least $1-C\exp(-\kappa_2\lambda^{-2/\gamma})$, with constants that do not depend on the number of elements of $J$. The dual condition itself says only that a random $F$ in the unit ball has $\mathbb E|x_j(F)|\ge c'a_j$ for every $j$.

I did not find these statements in the literature that I read.

## Optional addition 2 (needs a second check): the other half of Ball's guess

`code_audit1/optional_ball_remark.diff` adds a remark after the proof of Corollary 4, with complete proof.

- If the question is read literally, for every infinite sequence separately, cotype 2 is not necessary. In the $\ell^1$-sum of the spaces $\ell^\infty_n$ no infinite sequence of unit vectors has an upper 2-estimate, so the property holds trivially; but this space has no finite cotype.
- If the norm of the functional is bounded by a constant for all finite families with $M=2$ and $\sum w_j^2\le1$, then the space has cotype $q$ for every $q>2$ (by the theorem of Maurey and Pisier).

Both facts are elementary. I did not search for them systematically.

The two optional diffs are independent of each other; each of them, and both together in either order, apply after `fixes.diff` and compile without warnings.

## Files

| File | md5 |
|---|---|
| `main.tex` at the end of the audit | d2abd1ff94f6b992b9758dc53a651364 |
| `code_audit1/fixes.diff` | 71c89c0a07a12efa8b2c35f9ba21f278 |
| `code_audit1/optional_one_element.diff` | d329bb9ece1ffc6b90e0902cbe70d470 |
| `code_audit1/optional_ball_remark.diff` | 4378cf9f33b6e9e41b64bf529ee0f0ec |

`code_audit1/make_fixes.py` writes the three diffs from `main.tex` and checks that every old text occurs exactly once.
