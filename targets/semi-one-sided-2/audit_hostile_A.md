Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target semi-one-sided-2, problem N134)

Audited file: `constructor_A.md`, md5 d7edd9ed05808c9357aa9822f213647a (checked, equal to `MAIN_READY.txt`). Work: 21:47–22:31 PT, 21 December 2026. Read besides it: the sheet N134, the block N134 and lead L2 of `catalog/recheck/sweep2_E1.md`, the passages on the missing lemma in the project's paper `paper/semi-one-sided/main.tex`, and third-party papers (in /tmp only). No `blind_*` file was opened; the statements were taken from `constructor_A.md`.

## 0. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Lemma 2.1, Theorem 1 | **VALID** | every step re-derived; no fix in the proof |
| Corollary 1 (both parts: sufficient conditions for (G); the bound $5n\rho^{3/8}$ for $\lvert F\rvert\ge\frac34$) | **VALID** | |
| Theorem 2, Theorem 3 | **VALID** | |
| Lemma 4.1, Lemma 4.2, Theorem 4 | **VALID** | all changes of variables and the constant $16\log C/(\delta\vartheta)$ checked; one cosmetic fix (F5) |
| "This settles the lacunary head $\{N-2^j\}$, the first open case of the missing lemma" (§5, §9) | **OVERCLAIM as written; VALID WITH FIX F1** | the lemma on the sheet is for all $\lvert F\rvert\ge\frac12$ with absolute constants; the exponent $(1-2\beta)(1-\beta)$ of Theorem 1 tends to $0$ as $\lvert F\rvert\to\frac12$. I give a repair that is uniform on $\lvert F\rvert\ge\frac12$ (Theorem R, **mine**, needs its own check) |
| Novelty statement (§7) | **needs FIX F2** | the shift device, for exactly the spectrum $\mathbb Z_+\cup\{-2^n\}$, is in Kozma–Olevskii (2013), §4 |
| "a step for the question of the sheet" | only for the *lemma*, not for the *question* (§4 below) | no new uniqueness statement for $f$ follows |

**Overall: VALID WITH FIXES (all fixes concern the text, none the mathematics of Theorems 1–4).** No fatal error found.

## 1. Line-by-line check

*Lemma 2.1.* $2\log|g(0)|\le\int_S\log|g|^2+\int_{S^c}\log|g|^2$; concavity on each part; $H(\gamma')\le\log2$. If $\int_S|g|^2=0$ and $|S|>0$, then $g(0)=0$. $\log^+|g|^2\le|g|^2$, so the integrals make sense. The last step uses $\sigma\le\alpha$, which holds in every application ($2\rho\le2$, $\rho\le1$, $\sigma<1$). Correct.

*Theorem 1, Step 1.* With $D=\gcd(k_{j+1},\dots,k_n)$ and $k_j/D=p/q$ in lowest terms, (G) at $j$ says $q\ge2$. The shift $t=s/D$, $sp\equiv\lfloor q/2\rfloor\pmod q$, gives $k_it\in\mathbb Z$ for $i>j$ and $k_jt\equiv\lfloor q/2\rfloor/q\in[\frac13,\frac12]$ (the minimum is at $q=3$), so $|e(-k_jt)-1|\ge\sqrt3$. The multiplier $e(\nu t)-1$ vanishes at $\nu=0$ and at $\nu=-k_i$, $i>j$. After multiplication by $e(k_jx)$ the frequencies are $k_j-k_i\ge0$ ($i\le j$) and $k_j+m>0$; the frequency $0$ comes only from $a_j$. The terms with $i<j$ stay but have positive frequency, so their size is irrelevant. $\|g\|\le2$; $F^c\cup(F^c-t)$ has measure at most $2\beta$; on $S=F\cap(F-t)$ both $x$ and $x+t$ lie in $F$, so $\|g\|_{L^2(S)}\le2\rho$. Lemma 2.1 gives $|a_j|\le\frac{2\sqrt2}{\sqrt3}\rho^{1-2\beta}$, $\frac{2\sqrt2}{\sqrt3}=1.633$. For $j=n$ the function $e(k_nx)f$ is in $H^2$. Correct. *The converse in §5 is also correct:* if $k_it\in\mathbb Z$ for all $i>j$, then $Dt\in\mathbb Z$, so (G) at $j$ is necessary for this device.

*Step 2.* $f^\flat$ is an orthogonal projection of $f$; $\rho+1.64n\rho^{1-2\beta}\le3n\rho^{1-2\beta}$ since $\rho\le\rho^{1-2\beta}$ and $1+1.64n\le3n$. The case $\sigma\ge1$ is trivial. Correct.

*Corollary 1.* Divisibility chains and increasing $p$-adic exponents satisfy (G). For $\beta\le\frac14$: if $3n\rho^{1/2}\ge1$, then $5n\rho^{3/8}\ge5\cdot3^{-3/4}n^{1/4}>1$; otherwise the base $3n\rho^{1/2}<1$ and the exponent $1-\beta\ge\frac34$ give $\sqrt2(3n)^{3/4}\rho^{3/8}\le3.3\,n\rho^{3/8}$. Correct.

*Remark.* (G) is hereditary: for $\mathcal K'\subset\mathcal K$ the gcd over fewer elements is a multiple of $D$. So "head contained in $\{N-k_j\}$" is enough, as (S) says. For $n\le2$ (G) always holds.

*Averaging operator, Theorems 2, 3.* $\hat h_m(k)=\hat h(k)\mathbf 1[k\equiv N\ (m)]$; $|F_m|\ge1-m\beta$; Minkowski on $F_m$. In Theorem 3, $\rho^{1-2\beta_m}\le\rho^{1-2m\beta}$ and $x^{1-\beta_m}\le x^{1-m\beta}$ for $x<1$; the case where the bound exceeds $\sqrt2$ is separated correctly. Correct.

*Lemma 4.1.* $\xi=m\varepsilon v$: $\mathbb E\,\omega\varphi(m\omega)=\int_{m\varepsilon}^{2m\varepsilon}\xi(m^2\varepsilon)^{-1}\varphi(\xi)d\xi$. The weights satisfy $w_1\le2$, $w_2\le1$ (both suprema are attained in the limit, at $x\to2^-$ and on $(1,2)$; checked in exact arithmetic for $x<400$). Correct.

*Lemma 4.2.* $\hat g(m)=\omega^{1/2}\hat f_E(m\omega)$ (unfolding; checked numerically); $\{g\ne0\}\subset\omega E+\mathbb Z$ has measure at most $\omega a\le\delta$; $\mathbb E\|g\|^2\le\delta+2\le\frac52$; $\mathbb EX\le2\int_{\mathbb R_-\setminus\Sigma}|\hat f_E|^2\le4\eta$; $\mathbb E\#\mathcal M\le2a|\Sigma|/\delta$. Three events of probability at most $\frac14$ leave a good $\omega$. $h$ has at most $s=\#\mathcal M$ non-zero coefficients below $D$; $\int_F|h|^2\le\frac1{10}X\le1.6\eta$ and $\le1$, so $\rho^2=\min(1,2\eta)$ is admissible; $\max(s,1)\le s+1$ and $C\ge1$. $|\int_Ef|\le(2a/\delta)^{1/2}10^{1/2}|\hat h(D)|$. Correct.

*Theorem 4.* The sets $\Sigma_k'$ are right for both signs of $\lambda$: $(-\infty,\lambda)\setminus(\Sigma'_k+\lambda)$ equals $\mathbb R_-\setminus\Sigma_k$ for $\lambda\ge0$ and is contained in it for $\lambda<0$; $|\Sigma'_k|\le b_k+|\lambda|$. The coefficient of $a_kb_k$ is $\frac{8\log C}\delta-\frac{\vartheta C_Q}2<0$ exactly for $C_Q>\frac{16\log C}{\delta\vartheta}$; $\log a_k$ and $a_k|\lambda|$ are $o(a_kb_k)$ because $b_k\to\infty$. The good $\omega$ may depend on $k$ and $\lambda$; this is harmless. $\hat f_{E_k}\to0$ pointwise and $\to\hat f$ in $L^2$ give $f=0$. For $\delta=\frac12$ the constant is $32\log C/\vartheta$, in agreement with item (4) of the sheet. Consistency: the Gaussian forces $C_Q>\pi$, so $L(\delta;C,\vartheta)$ can hold only if $16\log C\ge\pi\delta\vartheta$; in particular $C=1$ is impossible, and there is no contradiction. Since $\alpha_f(a)\le\int_a^\infty\Phi^2$ and $\beta_f(b)\le\int_b^\infty\Psi^2$, the statement answers the question of the sheet in the form stated there, conditionally on $L$.

*Cited theorems.* The only external result used in a proof is Jensen's inequality $\log|g(0)|\le\int_{\mathbb T}\log|g|$ for $0\ne g\in H^2$ (Garnett, Chapter II, Section 4): hypotheses satisfied everywhere, since all functions to which it is applied are in $H^2$.

## 2. Required fixes

**F1 (overclaim).** Statement (4) of the sheet asks for *absolute* $C,\vartheta$ and *all* $|F|\ge\frac12$. Theorem 1 gives $\vartheta(\beta)=(1-2\beta)(1-\beta)\to0$ as $\beta\to\frac12$, and Theorem 2 with $m=3$ needs $|F|>\frac23$. So the sentences "Corollary 1 proves the desired inequality for this head for every $F$ with $|F|>\frac12$" (§5) and "This settles the lacunary head, which was the first open case of the missing lemma" (§9) are not correct as they stand. Correct is: the inequality holds with fixed constants for $|F|\ge\frac34$ (Corollary 1; $C=5$, $\vartheta=\frac38$), and by Theorem 4 this range is enough for the application. Either say this, or add Theorem R below.

**F2 (credit).** G. Kozma, A. Olevskii, *Perturbing PLA*, J. Anal. Math. 121 (2013), 279–298, arXiv:1202.5538, is cited only for its Theorem 2. The end of its §4 (after the Conjecture) contains the device and the example: a set $\Lambda$ is called a Privalov spectrum if a series with spectrum in $\Lambda$ that converges to $0$ on a set $E$ of positive measure is trivial; "The trick of shifting by $\beta$ employed above is useful also for this problem. For example, $\Lambda=\{-2^n\}_{n=1}^\infty\cup\mathbb Z^+$ is a Privalov spectrum. To see this, it is enough to shift by $\beta=2^{-k}$ …". They ask how sparse $Q$ must be for $-Q\cup\mathbb Z^+$ to be a Privalov spectrum, and add: "This problem was considered by F. Nazarov in the early 90s in an unpublished work (private communication)." So the mechanism of Theorem 1, and its qualitative conclusion for exactly the head $\{N-2^j\}$, are known. This must be said in §7 and on the sheet (for a collection of Nazarov's problems the second quotation is also of interest in itself). The same omission is in the block N134 of `sweep2_E1.md`.

**F3 (scope).** Add the two facts of §4 below: (G) forces $n\le1+\log_2k_n$, and no new case of the *question* follows.

**F4 (consistency of the sheet).** If item (7) is added, three older passages become false or misleading and must be changed: the last sentence of item (4) ("the first open case is the lacunary head"), the paragraph "Still open" ("already for the lacunary head"), and the status line ("the general question reduces to …": add the third pass). The paper (Section "The missing lemma", Remark "the lacunary test case", and the list of open questions) has the same sentences; a note there is enough.

**F5 (cosmetic).** In the proof of Theorem 4 the term $O_\delta(1)$ also contains $\frac\vartheta2\log2$; write $O_{\delta,\vartheta}(1)$.

## 3. Repair of F1 (mine): the bound for all $|F|\ge\frac12$

**Theorem R.** In (S) let $\mathcal K$ satisfy (G) and $\varphi:=|F|\ge\frac12$. Then $|\hat h(N)|\le4n^{1/4}\rho^{1/64}$. So statement (4) of the sheet holds for all heads with (G), for all $|F|\ge\frac12$, with $C=4$, $\vartheta=\frac1{64}$.

*Proof.* Let $D_j=\gcd(k_{j+1},\dots,k_n)$ for $1\le j<n$ and $D_0=\gcd(k_1,\dots,k_n)$. Then $D_{j-1}=\gcd(k_j,D_j)$, and (G) says that $D_{j-1}$ is a *proper* divisor of $D_j$. Let $c_\nu$ be the Fourier coefficients of $\mathbf 1_F$, $u_j=\sum_{D_j\mid\nu}|c_\nu|^2$ and $A(t)=|F\cap(F-t)|=\sum_\nu|c_\nu|^2e(\nu t)$. Then $\varphi^2\le u_{n-1}\le\dots\le u_0\le\varphi$. Averaging over $t=s/D_j$, $0\le s<D_j$,
$$\frac1{D_j}\sum_t|e(-k_jt)-1|^2A(t)=2u_j-\sum_{\nu\equiv k_j\,(D_j)}|c_\nu|^2-\sum_{\nu\equiv-k_j\,(D_j)}|c_\nu|^2\ \ge\ 2u_j-2(u_{j-1}-u_j),$$
because a frequency $\nu\equiv\pm k_j\pmod{D_j}$ is divisible by $D_{j-1}$ but not by $D_j$. Call $j<n$ *bad* if $u_{j-1}-u_j>\varphi^2/2$. The sum of these differences is at most $\varphi-\varphi^2$, so the number of bad $j$ is less than $2(1-\varphi)/\varphi\le2$: there is at most one. If $j$ is good, the average is at least $\varphi^2$, so some $t\in\frac1{D_j}\mathbb Z$ has $|e(-k_jt)-1|^2A(t)\ge\varphi^2$; as $A(t)\le\varphi$ and $|e(-k_jt)-1|\le2$, this $t$ has $|e(-k_jt)-1|\ge\sqrt\varphi$ and $A(t)\ge\varphi^2/4\ge\frac1{16}$. With this $t$ Step 1 of Theorem 1 gives $\sqrt\varphi|a_j|\le2\sqrt2\rho^{1/16}$, that is $|a_j|\le4\rho^{1/16}$; also $|a_n|\le\sqrt2\rho^{\varphi}\le4\rho^{1/16}$.

Subtract all terms with good $j$ and the term $j=n$. The new function $f_1$ has $\|f_1\|\le1$ and $\|f_1\|_{L^2(F)}\le\rho+4n\rho^{1/16}\le\sigma_1:=5n\rho^{1/16}$, and at most one negative frequency $-k_i$. Put $B:=\sqrt2(1+\sqrt2)^{1/2}\sigma_1^{1/4}\le2.2\cdot5^{1/4}n^{1/4}\rho^{1/64}<4n^{1/4}\rho^{1/64}$; we show $|\hat h(N)|\le B$. If $\sigma_1\ge1$, then $B>1$ and this is trivial. Let $\sigma_1<1$. If there is no bad index, Lemma 2.1 for $f_1\in H^2$ gives $|\hat h(N)|\le\sqrt2\sigma_1^{\varphi}\le\sqrt2\sigma_1^{1/2}\le B$. If $i$ is the bad index, Lemma 2.1 for $e(k_ix)f_1\in H^2$ gives $|a_i|\le\sqrt2\sigma_1^{1/2}$. Subtracting this term gives $f_2\in H^2$, $f_2(0)=\hat h(N)$, $\|f_2\|\le1$, $\|f_2\|_{L^2(F)}\le\sigma_2:=(1+\sqrt2)\sigma_1^{1/2}$. If $\sigma_2\ge1$, then $B=\sqrt2\sigma_2^{1/2}>1$; otherwise Lemma 2.1 gives $|\hat h(N)|\le\sqrt2\sigma_2^{\varphi}\le\sqrt2\sigma_2^{1/2}=B$. $\square$

*Notes.* (a) The argument works for every fixed $\varphi>0$: fewer than $2(1-\varphi)/\varphi$ bad indices, removed one after the other (or by Nazarov's Lemma 2.5). (b) A bad index does occur for $|F|=\frac12$: for the comb $F=\{\cos2\pi2^ix>0\}$ and $k_j=2^i$ all admissible shifts give $F-t=F^c$. (c) The same first step, for arbitrary heads, removes every term at which (G) holds, at no cost; what is left is the set of terms at which (G) fails. So for $|F|\ge\frac34$ the missing lemma also holds if these remaining terms form a head of a type that is already settled (a block next to $N$, boundedly many scales, boundedly many terms). (d) The averaging identity, the count of bad indices and the existence of the shift were tested in exact form on about 2100 random and structured sets (`code_audit_A/check_repair.py`) and exhaustively on all unions of cells of measure at least $\frac12$ on four small grids (199605 sets, `check_repair_exhaustive.py`): no exception.

## 4. Is it a step for the question of the sheet?

1. *(G)-heads are very thin.* By (G) $D_0\mid D_1\mid\dots\mid D_{n-1}=k_n$ is a strict chain of divisors, so $n\le1+\Omega(k_n)\le1+\log_2k_n\le1+\log_2N$ (sharp for $1,2,4,\dots$). For heads with more terms Theorem 1 never applies, and the factor $n$ in it is never larger than $1+\log_2N$.
2. *Heads produced by the reduction.* They are $\{|m|:m\omega\in\Sigma\}$ with random $\omega$. If $\Sigma\subset[-T,0)$, then $N\le2aT/\delta$, so (G) needs $\#\mathcal M\le1+\log_2(2aT/\delta)$. For such short heads Nazarov's Lemma 2.5 loses only $(1+\log\frac1G)^{\#\mathcal M}$; this loss is harmful only if $\#\mathcal M\gtrsim ab/\log ab$, that is, for spectral sets that reach the distance $a^{-1}2^{c\,ab/\log ab}$. Moreover random heads almost never satisfy (G): for $n$ independent uniform integers up to $10^6$ the share is $1$, $0.27$, $0.027$, $1.1\cdot10^{-3}$, $1.9\cdot10^{-5}$ for $n=2,\dots,6$. I see no class of spectral sets for which Theorem 1 gives a new uniqueness statement.
3. *Theorem 2 adds nothing in the reduction.* Averaging $h$ over the shifts $i/m$ is, up to a constant factor and the substitution $t\mapsto mt$, the same as periodizing $f_E$ with the step $m\omega$ instead of $\omega$ (it keeps the coefficients $\hat f_E(jm\omega)$). "No multiple of $m$ in the head" then means that the head for the step $m\omega$ is empty, and in that case no lemma is needed.
4. *Theorem 4* is the only part that concerns the question itself. It is a correct and useful, but simple, variant of the project's Proposition on (L$^*$).
5. *The lacunary head was an easy test case.* For $|F|>\frac23$ the average over three shifts by $\frac13$ removes the whole head at once (Theorem 2, $m=3$), and by Theorem 4 the restriction $|F|>\frac23$ costs nothing. The real difficulty is in heads without arithmetic structure ($k_j=\lfloor\theta^j\rfloor$, random heads), as §5 of the file says.

**Conclusion.** The result settles the test case named on the sheet and removes it as a possible obstruction. It does not settle, or bring closer in a measurable way, any case of Nazarov's question. It should be recorded as a partial result *on the missing lemma*, with this restriction said in the text.

## 5. Numerical checks (evidence only; `code_audit_A/`)

* `check_thms123.py`: exact Gram matrices on the circle, extremal value by duality (no relaxation), 10 heads with (G), $\beta\in[0.02,0.48]$, $\rho=10^{-2},10^{-4},10^{-6}$, eight kinds of sets, each improved by alternating maximization ($F:=$ sublevel set of the extremal function). No violation; largest quotient (value)/(bound): $0.19$ (Theorem 1), $0.63$ (Theorem 2), $0.15$ (Theorem 3). The values do not grow with $n$.
* `check_repair.py`, `check_repair_exhaustive.py`: Theorem R (see above); extremal values for $|F|=\frac12$, comb sets and heads $2,\dots,2^n$; size of (G)-sets by brute force; share of random heads with (G).
* `check_thm4.py`: suprema of $w_1,w_2$; Monte Carlo for the three estimates of Lemma 4.2 with 12 random triples $(f,E,\Sigma)$; the unfolding formula by quadrature. No failure.
* The constructor's own check (`code_A/chain_check.py`) maximizes a correct relaxation (factor at most $\sqrt2$); its output is consistent with mine.

## 6. Literature and novelty

*Read:* Kozma–Olevskii, arXiv:1202.5538 (Sections 1–4; see F2; two citation databases list no citing work); Nazarov's unpublished 1995 preprint on the logarithm of lacunary series (archived copy; nothing on spectra $\mathbb Z_+\cup(-\Lambda)$). *Searched in full text:* Kozma–Olevskii, *Menshov representation spectra* (arXiv:math/0510616); the same authors, *Singular distributions and symmetry of the spectrum* (arXiv:1301.2636); Havin's 2001 survey and the lecture notes arXiv:2604.24900 on the uncertainty principle (Zygmund's and Mikheev's theorems for sparse spectra; no version with a sparse negative part added to $\mathbb Z_+$); Nazarov–Nishry–Sodin, arXiv:1301.0529 (method of small shifts for Rademacher series, credited there to Chapter 3 of Nazarov's 1993 paper); Kovrijkine's thesis; Nakazi (1984) and Pourahmadi–Inoue–Kasahara (2007) for the block formula, which the file quotes correctly. *Web searches:* one-sided spectra with sparse negative part, "Privalov spectrum", Turán-type lemmas in $H^2$, prediction with added observations.

*Novelty verdict.* Theorems 1 and 3: the device and the qualitative statement for $\{-2^n\}\cup\mathbb Z_+$ are **known** (Kozma–Olevskii 2013, §4); the quantitative finite form and the gcd condition are **new as far as I can tell**, of low technical novelty. Theorem 2: averaging over a finite group of shifts, elementary; new as stated as far as I can tell. Theorem 4: variant of the project's own Proposition on (L$^*$); low novelty. No improvement of the logarithm in Nazarov's Theorem 2.4 was found in the literature.

## 7. Wording that I accept on the sheet

```latex
\item[(7)] \emph{Heads with arithmetic structure} (third pass). Let $h$, $n$, $N$, $\rho$ and $F$ be as in (4), but with
$|F|=1-\beta\ge\frac34$, and let the head be contained in $\{N-k_1,\dots,N-k_n\}$, $k_1<\dots<k_n$, where
$\gcd(k_{j+1},\dots,k_n)\nmid k_j$ for all $j<n$ (for instance $k_1\mid k_2\mid\dots\mid k_n$, so in particular $k_j=2^j$). Then
$|\hat h(N)|\le5n\rho^{3/8}$. For $\frac12<|F|<\frac34$ the bound is $\sqrt2(3n\rho^{1-2\beta})^{1-\beta}$, whose exponent tends to $0$ as
$|F|\to\frac12$. If no $k_j$ is divisible by $m$ and $m\beta<1$, then $|\hat h(N)|\le\sqrt2\rho^{1-m\beta}$. In the reduction (4) it suffices
to know the lemma for $|F|\ge1-\delta$ with one fixed $\delta\in(0,\frac12]$; then every constant larger than $16\log C/(\delta\vartheta)$ is
admissible. So the lacunary head $\{N-2^j\}$ is not an obstruction to this approach.
\emph{Limits.} The gcd condition forces $n\le1+\log_2k_n$, and the heads that the reduction produces from a general spectral set do not
satisfy it; no new case of the problem itself follows. Open: heads without such structure, for instance $k_j=\lfloor\theta^j\rfloor$.
\emph{Proof in brief.} For a translation $t$ that fixes all distances larger than $k_j$ modulo $1$, the function $h(\cdot+t)e(-Nt)-h$ has
$N-k_j$ as its lowest frequency and is small on $F\cap(F-t)$; Jensen's inequality bounds the coefficient at $N-k_j$. So all head
coefficients are small, and they can be subtracted at once.
\emph{Credit.} For spectra of this kind the translation device is in Kozma and Olevskii (J.\ Anal.\ Math.\ \textbf{121} (2013), end of \S4), who use it to show
that a non-zero trigonometric series with spectrum in $\mathbb Z_+\cup\{-2^i:i\ge1\}$ cannot converge to $0$ on a set of positive measure, and
who mention unpublished work of Nazarov from the early 1990s on such spectra. The quantitative form is new as far as we can tell.
```

After an independent check of Theorem R, the second and third sentences may be replaced by: "Then $|\hat h(N)|\le4n^{1/4}\rho^{1/64}$ for all $|F|\ge\frac12$, and $|\hat h(N)|\le5n\rho^{3/8}$ for $|F|\ge\frac34$; so the statement in (4) holds for these heads", and then the word "settled" is correct for the lacunary head.

Bibliography entry: `G.~Kozma, A.~Olevski\u{\i}, \emph{Perturbing PLA}, J.\ Anal.\ Math.\ \textbf{121} (2013), 279--298; arXiv:1202.5538.`

In item (4) replace "for other sets $F$ the first open case is the lacunary head $\{N-2^j:1\le j\le n\}$" by "for other sets $F$ see (7)", and in "Still open" replace "already for the lacunary head (…)" by "for heads without arithmetic structure, for instance $k_j=\lfloor\theta^j\rfloor$ (…)".
