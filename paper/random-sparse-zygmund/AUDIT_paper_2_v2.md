# Paper audit 2 (independent), version 2 — `paper/random-sparse-zygmund/` (problem N233)

- **Auditor.** Paper auditor 2. This audit is independent: no other auditor's report on the paper was read.
- **Audited version.**
  - Version 2 (26 pp.), source commit `255cd2b6`.
  - `main.tex` md5 `cfb301f8ad002a2bb7e4505cfdfcda54`; `main.pdf` md5 `bb475f7087871e300a33a94660cdbe5e` (working tree).
  - Neither file was modified, and no git writes were made.
- **Scratch files.** `paper/random-sparse-zygmund/code_audit2_v2/`; the contents are listed at the end of §4.8.
- **Protocol.**
  - I read the paper first, as a referee would, and derived the key estimates of Section 9 and of Theorems 1.11 and 1.13 before reading their proofs.
  - Then I compared the paper with `targets/random-sparse-zygmund/AUDIT.md` (the coordinator's verdict, second pass), `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` and `STATUS.md`.
  - As instructed, the §1.6 sentence "Section 9 has not yet been audited in its written form" is not treated as an error.

Numbering follows the build:

| Label | Number |
|---|---|
| `thm:fixed` | Theorem 1.11 |
| `cor:poly` | Corollary 1.12 |
| `thm:bohr` | Theorem 1.13 |
| `cor:bohr` | Corollary 1.14 |
| `lem:tails` … `lem:fejergrid` | Lemmas 9.1–9.9 (Remark 9.6 = `rem:range`) |
| `cor:shape` | Corollary 9.10 |
| `rem:pseudo` | Remark 10.8 |
| `sec:numfixed` | §11.3 |

## 1. Verdict: **PASS WITH FIXES**

I found no mathematical error. Every new statement is proved as stated:

- Theorem 1.11 and Corollary 1.12;
- the new fixed-set statement for all $D$ after Corollary 1.12;
- Remark 9.6, Theorem 1.13, Corollary 1.14 and Corollary 9.10;
- Lemmas 9.1–9.9.

The statements that use Bourgain's theorem are proved modulo Bourgain/Talagrand, exactly as Theorem 1.9 is. The explicit constants, the new references, the rerun scripts and the formalities all check out.

Three text fixes are required:

1. **Notation clash.** The Bohr-type families $\cS_K(k)$ reuse the symbols $\cS_1(k)$ and $\cS_2(k)$ of Theorem 1.8 with a different meaning.
2. **The Bourgain-free statement for the test family** (after Corollary 1.14, and in §12):
   - $k_0=2$ does not cover the unions of cells; $k_0=2k$ is needed;
   - "$D_j\le n$" admits negative moduli of unbounded size.
3. **Overstatement in §1.4.** The text says "many more than $n^{2(1-p)}$ arcs", but Theorem 1.10 gives only $a_\eta(m)n^{2(1-p)-\eps}$.

Each old text below occurs exactly once in `main.tex`; `code_audit2_v2/apply_fixes.py` checks this (output in `apply_fixes.txt`). With all fixes applied, a scratch copy (`code_audit2_v2/build_fixed/`) builds cleanly: 26 pages, no LaTeX warnings after three passes, and no `??`.

## 2. Required fixes

### Fix 1 — notation clash $\cS$ (lines 250, 259, 260, 267, 838, 914, 1002)

Theorem 1.8 (line 179) defines $\cS_1(k)=\cA_k$ and $\cS_2(k)=\{F^{(D)}:D\in\N,\ F\in\cA_k\}$. Line 250 redefines $\cS_K(k)$, $K\in\N$, as the family of Bohr-type sets $E_{D,B}$, so $\cS_1$ and $\cS_2$ get a second meaning. This causes two problems:

- With the meaning from Theorem 1.8, the sentence "Up to null sets, $\cS_1(2k)$ contains the periodizations $F^{(D)}$, $F\in\cA_k$" (line 250) is false: $\cA_{2k}$ does not contain $F^{(D)}$ for $D\ge2$ in general.
- "For $K=1$, part (b) is essentially Theorem 1.8(b) with $j=2$" (line 266) compares the new $\cS_1(k)$ with the old $\cS_2(k)$.

**Fix.** Rename the Bohr-type family to $\mathcal G_K(k)$; the symbol $\mathcal G$ is used nowhere else in `main.tex`. The nine replacements below cover all occurrences. Afterwards neither `\cS_K` nor `\cS_1(2k)` remains, and the families of Theorem 1.8 (lines 179–186, 500, 506) are untouched.

**1a** (line 250, definition)

Old:
```tex
Let $\cS_K(k)$ be the family of the sets $E_{D,B}$
```
New:
```tex
Let $\mathcal G_K(k)$ be the family of the sets $E_{D,B}$
```

**1b** (line 250)

Old:
```tex
Up to null sets, $\cS_1(2k)$ contains
```
New:
```tex
Up to null sets, $\mathcal G_1(2k)$ contains
```

**1c** (line 259, Theorem 1.13(a))

Old:
```tex
every $E\in\cS_K(k)$ with $\mu(E)\ge m$, we have
```
New:
```tex
every $E\in\mathcal G_K(k)$ with $\mu(E)\ge m$, we have
```

**1d** (line 260, Theorem 1.13(b))

Old:
```tex
$C(E,A_n)\le2/c_{s_{K+1}}(m)$ for every $E\in\cS_K(k)$
```
New:
```tex
$C(E,A_n)\le2/c_{s_{K+1}}(m)$ for every $E\in\mathcal G_K(k)$
```

**1e** (line 267, Corollary 1.14)

Old:
```tex
holds for the family $\cS_K(k)$:
```
New:
```tex
holds for the family $\mathcal G_K(k)$:
```

**1f** (line 267, Corollary 1.14)

Old:
```tex
for all $E\in\cS_K(k)$ with $\mu(E)>0$
```
New:
```tex
for all $E\in\mathcal G_K(k)$ with $\mu(E)>0$
```

**1g** (line 838, proof of Corollary 1.14)

Old:
```tex
let $E=E_{D,B}\in\cS_K(k)$ with
```
New:
```tex
let $E=E_{D,B}\in\mathcal G_K(k)$ with
```

**1h** (line 914, §10.2)

Old:
```tex
for the Bohr-type sets of $\cS_K(k)$ with
```
New:
```tex
for the Bohr-type sets of $\mathcal G_K(k)$ with
```

**1i** (line 1002, §12)

Old:
```tex
they also cover the sets of $\cS_K(k)$ with
```
New:
```tex
they also cover the sets of $\mathcal G_K(k)$ with
```

### Fix 2 — the Bourgain-free statement for the test family (line 270; same issue at line 1002)

Line 270 claims that for $D_1,D_2\le n$, Corollary 1.12(c) with $k_0=2$ and $C_0=1$ gives the positive answer w.h.p. for "these sets". These are the boxes and, for fixed $k$, the unions of cells $I_1\times I_2$ of two partitions into at most $k$ arcs, with $D_1,D_2\in\Z\setminus\{0\}$. The claim has two defects.

**(i) Unions of cells need $k_0=2k$.**
- Up to finitely many points, such a set is a Boolean combination of the $2k$ periodized arcs $\{x:D_jx\in I\}$, $I\in\cP_j$. In general it is not a Boolean combination of two periodized arcs.
- Example: take $D_1=1$ and $\cP_2=\{\T\}$, and let $B$ be the union of three alternate cells of a partition of $\T$ into six arcs whose endpoints have pairwise irrational differences.
- Then $E$ is a union of three arcs with six boundary points. A Boolean combination of $F_1^{(D_1')}$ and $F_2^{(D_2')}$ has all its boundary points in four cosets of $\frac1{D_1'}\Z$ or $\frac1{D_2'}\Z$.
- By pigeonhole, two of the six endpoints would then have a rational difference, which is impossible.
- So $E\notin\mathcal B_n(2,C_0,\emptyset)$ for every $C_0$.

**(ii) Negative moduli.**
- For $D_j<0$ we have $\{x:D_jx\in I\}=(-I)^{(|D_j|)}$, and Corollary 1.12(c) needs $|D_j|\le n^{C_0}$.
- The condition "$D_j\le n$" also admits $D_j=-n^2$, which is not covered.

With the new text the statement is proved:
- $C(\cdot,A_n)$ and $\mu$ do not change under null modifications;
- Corollary 1.12(c) applies with $C_0=1$, $k_0=2$ (resp. $2k$) and any $s$ with $s(1-p)-p>2$ (resp. $>2k$).

**2a** (line 270, after Corollary 1.14)

Old:
```tex
For $D_1,D_2\le n$, Corollary~\ref{cor:poly}(c), with $k_0=2$ and $C_0=1$, gives the positive answer for these sets with probability tending to one, and without Bourgain's theorem.
```
New:
```tex
For $|D_1|,|D_2|\le n$, Corollary~\ref{cor:poly}(c), with $C_0=1$ and with $k_0=2$ for the boxes and $k_0=2k$ for the unions of cells, gives the positive answer for these sets with probability tending to one, and without Bourgain's theorem.
```

**2b** (line 1002, §12). This has defect (ii) only: "for all $D_1,D_2$" earlier in the same sentence ranges over $\Z\setminus\{0\}$.

Old:
```tex
gives it with probability tending to one for $D_1,D_2\le n$.
```
New:
```tex
gives it with probability tending to one for $|D_1|,|D_2|\le n$.
```

### Fix 3 — overstatement in §1.4 (line 273)

The sentence two sentences earlier gets, via Theorem 1.10 at the confidence level $1-\eta$, that such sets have more than $a_\eta(m)n^{2(1-p)-\eps}$ arcs. The summary sentence "have many more than $n^{2(1-p)}$ arcs" claims more. Nothing in the paper excludes counterexamples with between $a_\eta(m)n^{2(1-p)-\eps}$ and $n^{2(1-p)}$ arcs. STATUS flag 6 says that the phrase refers to Theorem 1.10, so it should quote that theorem's bound. The sentence is new in v2; v1 contains neither "What remains" nor "many more than".

Old:
```tex
What remains are sets that depend on $A_n$, have many more than $n^{2(1-p)}$ arcs, and are far from such Bohr structure.
```
New:
```tex
What remains are sets that depend on $A_n$, have more than $a_\eta(m)n^{2(1-p)-\eps}$ arcs, and are far from such Bohr structure.
```

## 3. Optional suggestions (not required)

All old texts quoted here are unique in `main.tex`.

- **O1 (line 914).** The phrase `that may depend on $A_n$ and have many more than $n^{2(1-p)}$ arcs.` is true as a statement of what has not been proved. It could still be aligned with Fix 3, e.g. `that may depend on $A_n$ and have more than $a_\eta(m)n^{2(1-p)-\eps}$ arcs, $m$ being their measure.`
- **O2 (Remark 10.8, line 939).**
  - *Eigenvector claim.* `so $f$ is close to a bottom eigenvector of $T^{A_n}_E$` says more than the data show. The data show that the Rayleigh quotient of $f$ is close to $\lambda_{\min}$, which does not make $f$ close to an eigenvector without a spectral gap. Suggested text: `so the Rayleigh quotient of $f$ is close to the bottom of the spectrum of $T^{A_n}_E$`.
  - *Range of $S$.* `gives $S=\emptyset$` should be `gives $S\cap(-n,n)=\emptyset$`. In the proof of Theorem 1.11 (line 722), $S$ ranges over all $r\ne0$, while the data bound $|\hc_E(r)|$ only for $0<|r|<n$. Only $S\cap(-n,n)$ enters $H$, so the conclusion $\ip{Hc}{c}/\|c\|^2\approx\varphi(m)-m$ stands.
- **O3 (line 701).** `which bounds the expected norm` could read `which bounds the moments of the norm`, since [Tr1, Theorem 1.1] is stated for $\mathbb E_p\|RAR\|$, $p\ge2$. The current wording is not wrong, because $\mathbb E_2\ge\mathbb E_1$.
- **O4 (line 252).** `for all moduli, at every confidence level below one, see Corollary~\ref{cor:bohr}.` applies only when $j_0=0$. In that case $\mathcal B_n\subset\mathcal G_{k_0}(2)$ up to null sets, whereas the fixed sets $G_l$ are not of Bohr type. Suggested text: `for all moduli and $j_0=0$, at every confidence level below one, see Corollary~\ref{cor:bohr}.`
- **O5 (§1.6, line 279; for the finalization update).** Besides the results 1.11–1.14, v1 also lacked Remark 10.8 and §11.3. The phrase `without the results numbered from~\ref{thm:fixed} to~\ref{cor:bohr},` could mention them.
- **O6 (notation).** The following symbols are reused, but each is defined locally and nothing is ambiguous:
  - $\theta$, the exponent in Corollary 1.12, versus $\theta(m)$ in Corollary 9.10;
  - $C=C_q(\eta)$ versus $C(E,A_n)$ in Theorem 1.13;
  - $\|y\|$, the distance to $\Z$ in §11.3, versus the norms.
- **O7 (literature).** [BT] is cited only for the decoupling. One sentence in §1.5 could relate Theorem 1.11 to the Bourgain–Tzafriri application of restricted invertibility to exponentials on sets of positive measure. That result gives a positive-density $\Lambda\subset\Z$ such that $(e_\lambda)_{\lambda\in\Lambda}$ is a Riesz sequence in $L^2(E)$, obtained by random selection followed by removal. The regime here is different: density $n^{p-1}\to0$, no removal, and w.h.p. statements. I did not check the theorem number in [BT].

## 4. Verification record

### 4.1 Focus 1 — the fixed-set statement for all $D$ (paragraph after Corollary 1.12)

**Fully proved.**

**Quantifiers.** $E$ is fixed with $\mu(E)>0$. The claim is that w.h.p. $C(E^{(D)},A_n)\le3/(2c_{s_2}(\mu(E)))$ simultaneously for all $D\in\N$.

**Case $D\ge n$.** Every residue class of $A_n\subset[n]$ modulo $D$ has at most one element. Lemma 2.1 then gives $C(E^{(D)},A_n)=\max_\rho C(E,\{\nu_\rho\})=1/\mu(E)$. Since $c_{s_2}(m)\le m/2$, this is at most $3/(2c_{s_2}(\mu(E)))$. This case holds for every realization, so no probability is involved.

**Case $D<n$.**
- The family $\{E^{(D)}:1\le D<n\}$ has $n-1\le n^{A_0}$ members, with $A_0=1$, and is chosen independently of $A_n$.
- Corollary 1.12(a) applies with $m=\mu(E)$ and $s=s_2$. Its hypothesis $A_0<s_2(1-p)-p$ holds strictly, since $s_2>2/(1-p)-1$ gives $s_2(1-p)>1+p$.
- **Uniformity in $D$.** All members have measure exactly $\mu(E)$. Hence the threshold $n_0(p,s_2,\mu(E),b)$ of Theorem 1.11, with $b=A_0+1=2$, is the same for all $D$.
- **Union bound.** It gives
  $$(n-1)\bigl[s_2!(1024L_n^3/c^2)^{s_2}n^{p-s_2(1-p)}+n^{-2}+e^{-N/4}\bigr]=O\bigl((\log n)^{3s_2}n^{1+p-s_2(1-p)}\bigr)+O(n^{-1})+ne^{-N/4}\to0.$$

**Comparison with Theorem 1.9(b).** We have $3/(2c_{s_2}(\mu))\le4/c_{s_2}(\mu/2)$, so "a better constant and without Bourgain's theorem" is accurate. The paper correctly says that only the periodizations, and not the totally bounded families of Theorem 1.9(b), are recovered.

### 4.2 Theorem 1.11 and Lemmas 9.1–9.5

I derived these before reading the proofs; my derivations agree with the paper.

**Frequency split.**
- With $\tau=c/(64L^{3/2})$, Parseval gives $\#S\le1/(4\tau^2)=1024L^3/c^2$.
- The matrix $H$ has zero diagonal, entries less than $\tau$, and squared row sums at most $\frac14$.
- $\|H\|\le\|\phi\|_\infty\le1+\frac12\sqrt{\#S}\le17L^{3/2}/c$.

**Deterministic bound.**
- $T-H_A$ is block-diagonal over the $S$-components, so $\lambda_{\min}\ge c-2\|H_A\|$ (eq. 9.2).
- Turán's lemma (Lemma 2.3) applies per component; $c_J(m)$ is decreasing in $J$ and increasing in $m$.

**Decoupling (9.1).**
- $\mathbb E_\eta 1_I Y1_J=Y/4$ (using the zero diagonal), and the tail form has factor 4.
- An exact enumeration for $n=8$ (12 matrices, 4 thresholds) gives a maximal ratio lhs/rhs of $0.248$.

**Matrix Bernstein [Tr2, Thm 1.6].**
- The hypotheses quoted at line 675 match arXiv:1004.4389v7 verbatim: independent centred $d_1\times d_2$ matrices, $\|Z_i\|\le R$ a.s., $\sigma^2=\max\{\|\sum\mathbb EZZ^*\|,\|\sum\mathbb EZ^*Z\|\}$, and tail $(d_1+d_2)\exp(-\frac{t^2/2}{\sigma^2+Rt/3})$.
- §2.1 of [Tr2] allows complex entries.
- In Lemma 9.2 it is applied with $d_1+d_2=n$, and the row-norm step uses scalar Bernstein, i.e. Lemma 9.1(a).

**Lemmas 9.1, 9.3, 9.4 and 9.5.**
- Lemma 9.1(a) holds in 200 random cases. Lemma 9.1(b) holds exactly (binomial, $n'<60$), with $(1-\log2)/2=0.1534\ge1/8$.
- The coupling in Lemma 9.3 holds as an exact identity, $\binom{n-N}{k-N}/(\binom nk\binom kN)=1/\binom nN$, and costs $e^{-N/4}$.
- Lemma 9.4's count $n\,s!\,(\#S)^s$ holds in 30 random cases.
- Lemma 9.5's grid arcs ($M^2+2$ of them) hold, with defects at most $2/M$, in 20000 random arcs.

**Constants.** All recomputed in `checks_v2.txt`; all pass.
- $4\cdot17=68$.
- $136\sqrt2=192.33\le193$.
- $\frac{16e}3\cdot\frac12\sqrt2=10.2513\le10.3\le6L/c$, using $L\ge\log16$ and $c\le\frac12$.
- $\frac{16}3\cdot\frac1{64}=\frac1{12}$.
- $68+193+6=267$ and $267/4100=0.0651<\frac1{12}$, so $t_*<c/6$ and $\lambda_{\min}\ge\frac23c$.
- $\vartheta\le2\nu^2\le\nu$ follows from $\nu\le c^2/(4100L^2)$.
- $8ne^{-L}=n^{-b}$ for $L=\log(8n^{b+1})$.
- $3/(2c_s)=3\cdot28^{2s-2}m^{-(2s-1)}$.

**Failure probability.** It is exactly $s!(1024L_n^3/c_s(m)^2)^sn^{p-s(1-p)}+n^{-b}+e^{-N/4}$.

**Sharpness.**
- The least $s$ with $s(1-p)>p$ is $s_1$. If $1/(1-p)\notin\Z$, then $s_1=\ell_1$ and $\ell_1(1-p)<1$; this was checked on a grid of 20001 values $p\in(\frac12,1)$.
- The lower bound for the arc comes from Theorem 1.4(a),(c) with $d=1$.

**The event depends on $E$** (line 233). For $\frac12<p<1$ we have $\ell_2\ge2/(1-p)-1>1/(1-p)+1\ge s_1+1$. Theorem 1.8(a) then shows that the bound $3/(2c_{s_1}(m))$ fails for small $m$ for some set chosen after $A_n$.

### 4.3 Corollary 1.12 and Remark 9.6

- **(a)** Union bound with $b=A_0+1$, for fixed $m$.
- **(b)** For $m\ge n^{-\theta}$: $c_s(\gamma n^{-\theta})$ is polynomial in $n^{-\theta}$. The conditions $4(2s-1)\theta<1-p$ (for the threshold $n^{(1-p)/2}\ge4100L^2/c^2$) and $A_0+2s(2s-1)\theta<s(1-p)-p$ (for the union bound) are exactly what is needed.
- **(c)** Inner grid approximation with $M=\lceil16k_0(2s-1)n^\theta\rceil$:
  - $\mu(E\setminus E')\le4k_0/M$;
  - Bernoulli's inequality with $x=1/(4(2s-1))$ gives $c_s(\mu(E'))\ge\frac34c_s(m)$, hence $3/(2\cdot\frac34c_s(m))=2/c_s(m)$;
  - $\#\mathcal F'_n\le(k_0+1)(M^2+2)^{2k_0}n^{C_0k_0}2^{2^{k_0+j_0}}$;
  - the uniformization through $N^\sharp$ is as in Lemma 2.6.
- **The $m$-range is correct:** fixed $m$ in (a), and $m\ge n^{-\theta}$ in (b) and (c). No statement claims all $m$ at once.
- **Remark 9.6** gives the obstruction through Proposition 1.5: for every $N$-set $A$, arcs of length at most $n^{-(1-p)-\eps'}$ violate $2/c_s$. Its constants check out: $\log(4\cdot28^{2s-2})\le7s$, and $7s+2s\ell\le3s\ell$ for $\ell\ge7$. It agrees with blind Proposition 4.5.

### 4.4 Theorem 1.13 and Corollary 1.14

**Lemma 9.7.** A rank-$\rho$ lattice has at most $(2n+1)^\rho$ points in $[-n,n]^s$; checked on 300 random $M$.

**Lemma 9.8 (uniform in $D\in\Z^K$).**
- The proof counts the coefficient matrices $M$, never the moduli $D$, so the bound is uniform in $D$.
- The bounds are $3^K(3sW)^{sK}n^{1+K}\delta^{s+1}$, with exponent $K+p-s\eps$ when $W=W_n$ and $K+1-(s+1)(1-p)$ for fixed $W$.
- The example $D=(n^2+1,-n^2)$ shows that large moduli cannot simply be discarded.

**Lemma 9.9 (Fejér; STATUS flag 1).**
- The proof uses Lemma 8.1 per arc, $\|\chi_I-\sigma_L\chi_I\|^2\le3/(\pi(L+1))$, summed over at most $k$ arcs per partition.
- Pointwise, $|\psi|\le\sum_je_j(D_jx)$, giving $\|\psi\|^2\le3kK^2/(\pi(L+1))$, with $0\le\Psi\le1$ and spectrum in $S_L(D)$.
- The blind reconstruction has the sharper $6/\pi^2$; the paper's $3/\pi$ is weaker but valid.
- Numerically, the largest ratio $\|\psi\|^2/\text{bound}$ is $0.032$ over 12 random 2-grid configurations.

**Proof of 1.13(a).**
- Exact block structure: cross-component entries vanish because $\operatorname{spec}\Psi\subset S_L(D)$.
- Per cluster: $\int\Psi|f_i|^2\ge(c-s\|\psi\|_2)\|f_i\|^2\ge\frac34c\|f_i\|^2$.
- Error term: by Hölder and Lemma 7.3 ($C_q(\eta)=2K(q)/\eta$, used exactly as in Theorem 1.9(a)/(7.1)), $\le\|\psi\|_2^{2/r}C^2\le c/4$.
- The identity $3K^2/(\pi\Gamma)=\min\{(c/4s)^2,(c/4C^2)^r\}$ holds.
- $\kappa\ge n^{(1-p-\eps)/K}/(4\Gamma)$ once $n^{(1-p-\eps)/K}\ge4\Gamma+4$.
- The probability is at least $1-\eta-3^K(3s)^{sK}n^{K+p-s\eps}$.
- There is no conflict with Proposition 1.5: for tiny $m$, $\Gamma(m)\gg W_n$, so $\kappa=0$.

**Corollary 1.14.** $\kappa(m,n')$ is nondecreasing in $n'$ and tends to infinity, so $N^\natural(m)<\infty$. The choice $\eta=(1-\alpha)/2$ and $n_\alpha$ is correct.

**The §11 test family is settled.**
- A box is a 2-grid set, so Corollary 1.14 with $K=2$, $k=2$ covers all $D\in(\Z\setminus0)^2$ at every confidence level below one, modulo Bourgain/Talagrand.
- For $1\le D_1,D_2\le n$, Corollary 1.12(c) with $k_0=2$, $C_0=1$ and $j_0=0$ covers it w.h.p. without Bourgain. This includes boxes adapted to $A_n$, because $\mathcal B_n$ contains every arc with modulus up to $n^{C_0}$.

### 4.5 Single-check items

- **Theorem 1.13(b).**
  - $s'=s_{K+1}$ is the least $s$ with $(s+1)(1-p)>K+1$.
  - With $L=L(k,K,m,q,\eta)$ fixed and $W=L$, Lemma 9.8's event has probability tending to 1.
  - The conclusion does not depend on $\eta$, so a probability of $1-\eta-o(1)$ for every $\eta$ gives w.h.p. The quantifiers (fixed $k$, $K$, $m$) are correct.
  - For $K=1$ it is essentially Theorem 1.8(b) with $j=2$, as stated.
- **Corollary 9.10** is the contrapositive of the proof of 1.13(a). That proof uses only $0\le\varphi\le1$, $|\psi|\le1$ and $\operatorname{spec}\varphi\subset S_L(D)$; $D$ may have zero entries. The constants of $\theta(m)$ check out.
- **Remark 9.6:** see §4.3.

### 4.6 Further constants and identities

All of these are in `checks_v2.txt`; all pass.

- §11.3 thresholds: the conditions on $n$ need $\log_{10}n\ge94.486$, and the first term is at most $\frac12$ only for $\log_{10}n\ge223.549$. These match the paper's "$n>10^{94}$" and "$n>10^{223}$", and `summary_v2.txt`.
- Remark 10.8: $\varphi(\frac14)=0.03424$ and $\varphi(\frac12)=0.15343$.
- Lemma 9.8: $1+K+s(1-p-\eps)-(s+1)(1-p)=K+p-s\eps$.
- $2/c_s=4\cdot28^{2s-2}m^{-(2s-1)}$, which gives the abstract's $F(m)=m^{2s-1}/(4\cdot28^{2s-2})$ and $m^{2s-1}/(3\cdot28^{2s-2})$.

### 4.7 Bibliography and credit

The three new entries were checked against Crossref and the primary sources (copies in `code_audit2_v2/refs/`).

- **[Tr2]** Found. Comput. Math. 12 (2012), no. 4, 389–434; arXiv:1004.4389 (v7). The quoted Theorem 1.6 is verbatim, and §2.1 there covers complex entries.
- **[Tr1]** C. R. Math. Acad. Sci. Paris 346 (2008), no. 23–24, 1271–1274.
  - Theorem 1.1 is the random principal submatrix bound, for $\mathbb E_p$ (see O3).
  - Proposition 2.1 is the decoupling, and Tropp calls it a refinement of "[1, Prop. 1.9]", where [1] is Bourgain–Tzafriri.
- **[BT]** Israel J. Math. 57 (1987), no. 2, 137–224. The locator "Proposition 1.9" is corroborated by Tropp's citation, and also by the citations in Hinrichs–Vybíral and Rauhut. I did not open [BT] itself.

Novelty and credit paragraphs:
- §1.3 credits the qualitative fixed-set statement to Theorem 1.9(b) and lists exactly what Theorem 1.11 adds; this is hostile S1, incorporated.
- §1.5 calls Lemma 9.2 a tail form of standard bounds.
- After Theorem 1.13: "the new content starts at $K=2$" (hostile M6).
- These paragraphs, and the list of new results in §1.5, are accurate.

### 4.8 Scripts

Reruns were done in `code_audit2_v2/rerun/`, with 2 threads and `nice`.

- `b1_nonadaptive.txt` and `pseudorandom_sublevel.txt` are **identical** to the stored outputs.
- `bohr2_adaptive.txt` is **identical** to the stored output except for the `time …s` fields.
- `summary_v2.py` on the rerun outputs is **identical** to `code/summary_v2.txt`.

An independent parser (`check_sec11.py` → `check_sec11.txt`) confirms every number quoted in §11.3 and Remark 10.8:

- **`b1_nonadaptive`:**
  - 72 runs; the arc is smallest in 63.
  - The periodized arc is smaller in 7 runs, by factors 1.087–8.613.
  - The $n/8$ arcs are smaller in 2 runs at $n=500$, by factors 1.048 and 1.013.
  - Cells with $m=\frac14$: $[0.1352,0.1569]$ at $n=500$ and $[0.1817,0.1869]$ at $n=8000$ for $p=0.6$; $[0.0782,0.0978]$ at $n=500$ and $[0.1126,0.1217]$ at $n=4000$ for $p=0.75$.
- **`bohr2_adaptive`:**
  - 11 runs; in the other 10 runs the ratios lie in $[1.805,2.640]$.
  - The ratio-1 run is $n=4000$, seed 0, $m=\frac14$, $(D_1,D_2)=(121,242)$, $h_1=h_2=\frac14$.
  - The largest components have $[4,8]$ points for $L=1$ and $[5,9]$ for $L=2$.
- **The tie.** In the run $n=4000$, seed 1, $m=\frac12$, I recomputed all $D\le3999$ with my own code (`check_tie.py`): the minimum $1.133583\cdot10^{-2}$ is the 4-term-progression value and is attained exactly at $D\in\{136,139,220,791\}$. So the minimizing pair $(139,220)$ contains a minimizer, as the paper says.
- **`pseudorandom_sublevel` (Remark 10.8):**
  - $\sqrt n\max|\hc_E|\le1.853$;
  - $\max|R-\varphi|=0.0029$ and $0.0064$, both at most $0.007$;
  - $\lambda\in[0.0296,0.0347]$ and $[0.1444,0.1530]$.

The script descriptions in §11.3 match the code: seeds, $D$ uniform in $[1,n-1]$ and in $[\lfloor n/4\rfloor,n]$, 30 pairs × 3 aspect ratios = 90 boxes, midpoints of the $G=2^{16}$ cells.

Contents of `code_audit2_v2/`:

| Path | Contents |
|---|---|
| `checks_v2.py` → `checks_v2.txt` | constants, identities and lemma checks |
| `check_sec11.py` → `check_sec11.txt` | §11.3 and Remark 10.8 numbers |
| `check_tie.py` → `check_tie.txt` | the tie |
| `apply_fixes.py` → `apply_fixes.txt`, `build_fixed/` | uniqueness of the old texts and the build with the fixes |
| `rerun/` | rerun outputs and `summary_v2.txt` |
| `build/` | clean build of the unmodified source |
| `refs/` | Tropp papers |
| `v1_v2.diff` | source diff v1 → v2 |

### 4.9 Formalities

- `pdfauthor={Curated by Paata Ivanisvili}` (line 5), `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 44), and the running head are exact.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." (line 1005).
- No company names appear in the source or the PDF other than in that prescribed sentence.
- `pdfinfo` reports 26 pages and author "Curated by Paata Ivanisvili".
- A clean build in a scratch copy (`code_audit2_v2/build/`) reproduces the text of the stored PDF.

### 4.10 Comparison with the pipeline documents

These documents were read after the independent pass.

- **`AUDIT.md`, second pass.** My findings agree on B1, B2, B2′ and B4/B4′ (Theorem 1.11, Corollary 1.12, Theorem 1.13 and Corollary 1.14), on the qualified novelty of B1, on "not for every $m$ at once", and on the §11 family being settled.
- **`audit_hostile_B.md`.** Its corrections are incorporated in the paper:
  - S1: novelty of B1, §1.3.
  - S2: the class $\mathcal B_n$ is stated with $D\le n^{C_0}$, with all moduli covered via Corollary 1.14.
  - M4: $\kappa=\max(\{0\}\cup\dots)$.
  - M5: fixed $m$ in 1.13(b).
  - M6: Bourgain-free for $K=1$; new from $K=2$.
  - M7: first sentence of Remark 10.8.
  - M8/M9: the §11.3 wording.

  The hostile auditor's Bourgain-free remark concerned **boxes** with $1\le D_1,D_2\le n$ and $k_0=2$, which is correct. The paper's sentence at line 270 extended it to unions of cells and to signed moduli, and that extension is the subject of Fix 2.
- **`blind_reconstruction_B.md`.**
  - Its Theorem 1 has the same constant 1024 and threshold 4100 as Theorem 1.11.
  - Proposition 4.5 matches Remark 9.6.
  - Lemmas 5.1–5.4 and Theorem 3 match Lemmas 9.7–9.9 and Theorem 1.13(a). It has $\Gamma$ with $6K^2/\pi^2$, versus $3K^2/\pi$ in the paper; both are valid.
- **`constructor_B.md`.** Its "every fixed set (B1)" novelty claim was corrected in the paper, as hostile S1 asked.
- **`STATUS.md`.**
  - Flag 1 (Γ(m) and Lemma 9.9): checked, §4.4.
  - Flag 2 (the new derivation after Corollary 1.12): proved, §4.1.
  - Flag 3 (single-check items): checked, §4.5.
  - Flag 5 (references): checked, §4.7.
  - Flag 6 ("≫ $n^{2(1-p)}$ arcs"): leads to Fix 3.

## Confirmation round (version 2, revision 1)

**Version checked.**
- Source commit `afb876a2`; `main.tex` is unchanged at HEAD `ff248f93`.
- `main.tex` md5 `a8e7b7198083b6a264476e87476889e6`; `main.pdf` md5 `b51e79079ea050b060debd3da695bcd9` (26 pp., working tree).
- No git writes. Scratch files are in `/tmp/rsz_a2_conf/`.

**Verdict: PASS.**

1. **My fixes are resolved.** All 12 Old/New blocks of §2 are applied verbatim: 1a–1i, 2a, 2b and 3.
   - Each new text occurs exactly once in revision 1.
   - Applying the 12 blocks to v2 (`255cd2b6`) reproduces revision 1, except at the three places in item 2.
   - No `\cS_K(` and no `\cS_1(2k)` remain, and the families $\cS_j(k)$ of Theorem 1.8 are unchanged.
2. **The other changes introduce no error.**
   - **Abstract (line 50).** It now reads "to families of polynomial size and, through an approximation by such families, to Boolean combinations of boundedly many sets $\{x:Dx\in I\}$ with arcs $I$ and $D\le n^C$". This is correct.
     - Corollary 1.12(c) approximates each $E\in\mathcal B_n$ from inside by a set $E'$ of the polynomial-size family $\mathcal F'_n$ and then applies (b). The family $\mathcal B_n$ itself is not of polynomial size.
     - "$D\le n^C$" means $D\in\N$, the convention the abstract sets earlier ($\{x:Dx\in E\}$ with $D\in\N$), as in $\mathcal B_n$.
   - **§12 (line 1000).** It now restricts to "all sets of measure at least $n^{-\theta}$, for a small $\theta>0$, in a family of polynomial size at once (…; by Remark 9.6 the restriction on the measure cannot be dropped)". This is correct.
     - The statement is Corollary 1.12(b), with $4(2s-1)\theta<1-p$ and $A_0+2s(2s-1)\theta<s(1-p)-p$.
     - By Remark 9.6, for every $N$-element set $A$, short arcs of length at most $n^{-(1-p)-\eps'}$ violate $2/c_s(\mu(E))$, and hence also $3/(2c_s(\mu(E)))$. Such arcs lie in polynomial-size families.
   - **§1.6 (line 279).** It now reads "Section 9 then passed two independent audits of the written text." `sec:fixed` resolves to Section 9, and this PASS confirms the sentence on the side of audit 2.
3. **Nothing else changed.** A word-level diff of v2 against revision 1 finds 27 changed spans; all of them belong to the 12 fixes and the three changes above. The line count is unchanged (1044).
4. **Build.**
   - A scratch copy (`/tmp/rsz_a2_conf/build/`, `pdflatex` three times) gives 0 warnings, no undefined references, no `??` and 26 pages.
   - Its `pdftotext` output is byte-identical to that of the working-tree `main.pdf`.
   - Formalities are unchanged: `pdfauthor` and the author line read "Curated by Paata Ivanisvili", the acknowledgment is exact, and there are no other company names.

The optional suggestions O1–O7 were not applied; none of them affects correctness.
