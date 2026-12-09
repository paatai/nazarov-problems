STATUS (2026-12-09, hostile auditor C, third pass): COMPLETE. No fatal or serious errors. Lemma C1, Lemma C2, Theorem C,
Corollaries C′, C3, C4, the sharpness claim and the coverage claim (Cantor-type sets, Problem 10.2): VALID. Corollary C5, Lemma C6,
Proposition C7: VALID WITH FIXES (eight minor findings M1–M8 below; none changes a conclusion). Lemma C1 and Theorem C were not found in
the literature.

# Hostile audit C (third pass) — rademacher-exponent (N080): `constructor_C.md`

Curated by Paata Ivanisvili

**Audited version.** `targets/rademacher-exponent/constructor_C.md`, 360 lines, md5 `b0c49ac452dc91739ac000e447c97773` (commit
b560823f), and `code_C/` (`check_curve_turan.py`, `check_scale_growth.py`). Checked against the paper
`paper/rademacher-exponent/main.tex` (version 2), the NNS source `data/src/P090/`, and `AUDIT.md`, `audit_hostile.md`,
`audit_hostile_B.md`. The numbering of the paper is that of the compiled paper, as listed in the header of `constructor_C.md`; we checked
that list against the labels. "Line n" refers to `constructor_C.md`.

## 0. Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| Lemma C1 (curve-Turán, exponent $2d+1$) | **VALID** | Cauchy–Binet limit, merging and the use of Theorem 2.6 are correct; sharpness is provable (M4) |
| Lemma C2 (dimension lemma for events) | **VALID** | Lemma 3.1 at $\theta=0$ plus the count of Theorem 1.3 |
| Theorem C (product sets, any event, any $G$, random constants) | **VALID** | every step re-derived; finite model with $b\ne0$: 0 violations of any proof step in 25 235 pairs $(f,b)$ |
| Corollary C′ (unions of $K$ products) | **VALID** | |
| Corollary C3 (few-sign sections; twisted remark) | **VALID** | |
| Corollary C4 (stability) | **VALID** | Lemma 2.8(b) and the arithmetic are correct |
| Corollary C5 (shape of a counterexample) | **VALID WITH FIXES** | (c): order of quantifiers (M1); (d): closeness to $W_{E_j}$ is known only for $b_j=0$ (M2) |
| Lemma C6 (scale growth) | **VALID WITH FIXES** | $N=1$ iff $\tau>\frac1{16n^5}$, not $\frac1{8n^5}$ (M3); key inequality verified exhaustively |
| Proposition C7 (reduction of DL) | **VALID WITH FIXES** | "extra terms" must read "replaced" (M5); mixed alternatives need a linear potential in the doubling induction (M6) |
| Power 2 is sharp within product sets | **VALID** | the NNS extremal sets are product sets |
| Cantor-type sets of Heuristics 7.7, 8.8 and the candidates of Problem 10.2 are covered | **VALID** | they are product sets $\Omega_1\times G$; Theorem C allows every $\Omega_1$ and every $b$ |
| Novelty of Lemma C1 and Theorem C | **not found in the literature** | Lemma C1 is elementary and may be folklore; Theorem C extends Remark 8.9 |

The items labelled [failed] or [heuristic] (§5.2, §5.3, §5.4 last paragraph, §5.5, §6.1) are labelled correctly; none is used as a
proof. The open question of §6.3 is stated as open.

## 1. Method

1. Read `constructor_C.md` completely. Re-derived every [proved] item by hand against the paper: Lemma 2.1, Theorem 2.6, Lemma 2.8(b),
   Lemma 3.1, Theorem 1.3, the long-sections lemma (`lem:long`), Proposition 6.1, Remark 6.2, Lemma 8.1, Lemma 8.3, Propositions
   8.4–8.5, Corollary 8.6, Remark 8.9, Theorem 9.1, Corollary 9.2, Remarks 9.3–9.4, Problem 10.2; and NNS §4
   (`data/src/P090/section_Two-examples_v1_1.tex`).
2. Re-ran `code_C/`: both outputs are reproduced byte for byte (md5 `2bf9d776…` and `6364285c…`).
3. Independent numerics in `code_hostile_C/` (2 threads, `nice -n 10`, `timeout 600`; under 1 minute in total). See §4.
4. Literature: 7 web searches, the OpenAlex list of works citing NNS, 6 arXiv API queries. See §5.

## 2. Claim-by-claim checks

### 2.1 Lemma C1 — VALID

* *Theorem 2.6 applies.* Each $P_{\mathbf i}$ has real frequencies, at most $d+1$ distinct after merging equal ones; $I=[0,1)$, $e=G$ is
  measurable. For order $n'\le d+1$ the exponent $2n'-1\le2d+1$ may be increased because $A/m(G)\ge1$. If $P_{\mathbf i}\equiv0$ there is
  nothing to prove.
* *Infinite Cauchy–Binet.* The left side is a $(d+1)\times(d+1)$ determinant of inner products, which converge under truncation. Each
  minor uses only the coordinates in its subset, so the truncated sums are partial sums of the full series of nonnegative terms and
  increase to it. Correct (and checked numerically, §4).
* *Gram formula.* $\mathrm{dist}(y_0,V)^2=\mathrm{Gram}(y_0,\dots,y_d)/\mathrm{Gram}(y_1,\dots,y_d)$ holds also when $y_0\in V$ (both
  sides vanish), and $\Gamma>0$ for a basis. Correct.
* *Summation.* $F=\Gamma^{-1}\sum_{\mathbf i}|P_{\mathbf i}|^2$ is a countable sum of nonnegative continuous functions; Tonelli. Correct.
* Equivalently, Lemma C1 is the scalar Turán lemma applied to each Plücker coordinate of $x(\theta)\wedge v_1\wedge\dots\wedge v_d$, since
  $\mathrm{dist}(x,V)^2=\|x\wedge v_1\wedge\dots\wedge v_d\|^2/\|v_1\wedge\dots\wedge v_d\|^2$.
* The exponent $2d+1$ cannot be lowered (M4).

### 2.2 Lemma C2 — VALID

Lemma 3.1 is proved for each fixed $\theta$. Given orthonormal $u_1,\dots,u_d\in\ell^2(\mathbb Z)$, the functions $f_j=\sum_ku_{j,k}\varphi_k$
are orthonormal in $L^2_{\tt RF}$ and $K(\omega)=K_W(\omega,0)$, so the tail bound is Lemma 3.1 at $\theta=0$. For a unit vector $u\in V$,
$\langle Su,u\rangle<\frac p2$ strictly (its spectral measure lives on $[0,\frac p2)$). Then
$\frac34d\,(p-2e^{-c_0d})\le\int_{\Omega_1}K<\frac{dp}2$ gives $e^{c_0d}<\frac6p$ for every finite $d\le\dim V$, hence
$\dim V<c_0^{-1}\log\frac6p$. Also $0\le S\le I$ and $\langle Se_k,e_k\rangle=p$. "Verbatim with $\theta$ suppressed" is accurate.

### 2.3 Theorem C — VALID

* $0\le\widetilde S\le2I$, and $S$ is the compression of $\widetilde S$ to $\ell^2\oplus0$. Correct.
* *Min-max.* A $(d+2)$-dimensional subspace of $\widetilde V$ meets $\ell^2\oplus0$ in dimension $\ge d+1$; there
  $\langle Sc,c\rangle<\frac p2\|c\|^2$, but every $(d+1)$-dimensional subspace meets $V^\perp$, where $S\ge\frac p2$. So
  $\dim\widetilde V\le d+1$ (in particular $\widetilde V$ is finite-dimensional). The bound is attained in our finite model ($\dim\widetilde V=d+1$
  in all 35 cases).
* *(3.1).* $\widetilde V$ reduces $\widetilde S$, with $\widetilde S|_{\widetilde V}<\frac p2$ and $\frac p2\le\widetilde S|_{\widetilde V^\perp}\le2$. Both halves are correct.
* *Average over $\mathbb T$.* For a.e. $\omega$, $\int_{\mathbb T}|f(\omega,\cdot)-b(\omega)|^2dm\ge(1-\kappa)^2$ by Lemma 2.1(a) and the triangle
  inequality. Hence $\int_{\mathbb T}F\ge\frac p2\bigl[(0.95)^2-\frac{1.0025}2\bigr]=0.2006\,p$. Correct.
* *Lemma C1 on $G$.* $x(\theta)$ is an exponential curve in $\ell^2(\mathbb Z\sqcup\{*\})$ with $\alpha_*=\kappa$, $\lambda_*=0$. The frequency 0
  occurs twice and is merged, which Lemma C1 allows. With $\dim\widetilde V\le d+1$ the exponent is $2d+3$. Correct.
* *Measurability and Fubini.* $\theta\mapsto x(\theta)\in H$ is continuous (dominated convergence), so $F$ and $\langle\widetilde Sx,x\rangle$ are
  continuous. $\int_E|f-b|^2=\int_G\int_{\Omega_1}|f-b|^2\,d\mathcal P\,dm$ by Tonelli. The inner integral equals
  $\langle\widetilde Sx(\theta),x(\theta)\rangle$ for a.e. $\theta$, by Lemma 2.1(c). Correct.
* *Constants.* Since $\log\frac{2A}g\ge\log4$ and $\log\frac6p\ge\log6$: $\log\frac{10}{p^2}\le2\log\frac6p$, so one can take
  $C_{11}=\frac2{\log4}+2c_0^{-1}+\frac3{\log6}$; and $\log\frac6p,\log\frac{2A}g\le\log\frac{12A}\mu\le C\log\frac2\mu$. Correct.
* For an atom with $s$ fixed signs, $S$ restricted to $\ell^2(J)$ is $2^{-s}\epsilon\epsilon^{\mathsf T}$, so $d=s-1$. Theorem C then
  reproduces the exponent $2s+1$ of Remark 8.9, now with random constants allowed.

### 2.4 Corollaries C′, C3, C4, C5

* **C′ — VALID.** $\mu(E)\le\sum_i\mathcal P(\Omega_i)m(G_i)$ gives some $\mu_i\ge\mu(E)/K$; then use monotonicity of $E\mapsto\int_E$.
* **C3 — VALID.** The average of $m(G_\epsilon)$ over the $2^s$ atoms is $\mu$, so some $m(G_\epsilon)\ge\mu$. *Twisted remark:* $\phi$ takes at
  most $2^s$ values; by pigeonhole some value $\alpha$ has $\mathcal P(\Omega_1\cap\{\phi=\alpha\})\ge2^{-s}p$, and
  $E\supset(\Omega_1\cap\{\phi=\alpha\})\times(G+\alpha)$. Correct.
* **C4 — VALID.** Lemma 2.8(b) gives $\int_F|f|^2\le4\eta(1+\log\frac4\eta)\|f\|^2$ for $\mu(F)\le\eta\le4$; take $\eta=\delta$. Also
  $2\delta\|b\|_\infty^2\le\frac\delta{200}$; subtract from $\frac{p^2}{10}(\frac gA)^{2d+3}$. *In particular:* if $\mu(R)\ge\mu(E)^{A'}$, the
  right side is $\ge\exp(-CA'^2\log^2\frac2{\mu(E)})$, while $9\delta(1+\log\frac4\delta)\le C\delta^{1/2}$. Correct.
* **C5 — VALID WITH FIXES.**
  * (a) is correct with $C_j>4C_{12}$: $\log\frac{2K}\mu\le2L^{\kappa/2}$ because $\kappa>2$.
  * (b) is correct with $C_j>2C_{13}$.
  * (c) and (d) need fixes: M1, M2.

### 2.5 Lemma C6 — VALID WITH FIXES

* *The inequality.* The following are all correct:
  * the covering $(\widetilde G+s)\setminus\widetilde G\subset((W+s)\setminus W)\cup(((G+s)\setminus\widetilde G)\cap B)$;
  * the run bound $m((W+s)\setminus W)\le s\cdot\#\{\text{white}\}=s\,m(W)/(M\tau)$ for $s\le M\tau$;
  * the black-interval bound (when the preceding interval is white, its part is already counted).

  An exhaustive exact check over all subsets of $\mathbb Z/16$, plus random subsets of $\mathbb Z/64$ and $\mathbb Z/256$, finds no violation
  in 99 466 592 checks. It finds 73 676 cases of equality with a positive right side, so neither constant (1 or 2) can be lowered.
* *Case (C).* $\frac{3n^4}M\le\frac3{8n}$ uses $M\ge M_n$, which holds when $N\ge2$; $2\beta_E\le\frac x{8n}$; $x'\ge x$; $n'\le n$. Correct.
* *Case (S).* $2x^2\le\frac x{16n}$ by (8.1), and $\frac{2n^4}M\le\frac1{4n}$. Correct.
* The $N=1$ threshold needs a fix: M3.

### 2.6 Proposition C7 — VALID WITH FIXES

* *Recursion.* For $x\le x_*$:
  $D(x)\le\max\{e^{\Lambda_*},\frac3x,e^{C_{A'}L^2},K'(x)D(\psi'(x)),K''(x)D(\psi''(x)),K_S(x)D(2x)\}$.
  * The Theorem C term: a product subset of measure $\ge y^{A'}$ ($y=\mu(E)\ge x$) has $p,g\ge y^{A'}$, so the ratio is at most
    $\exp(CA'^2L(y)^2)\le\exp(C_{A'}L(x)^2)$, with $C_{A'}=O(A'^2)$.
  * $\psi'$ and $\psi''$ are increasing in $x$, because $\log n/n$ decreases in $n$.
  * One may take $\log K'=C''L\log L$ and $\log K''=C''L$, which are non-increasing in $x$.
* *Step (iii).* The exact gain is $C_6'(L^3-(L-\delta)^3)$ with $\delta=\log(1+\frac{c\log n}n)\ge\frac{c\log n}{2n}$. Using $n\le2BL$ and
  $\log n\ge\log L$, this is at least $\frac{2.9}{4B}cC_6'L\log L\ge\frac{1.4cC_6'}{2B}L\log L$. Correct. Numerically, for
  $c\in[0.01,1]$ and $L\in[2e,10^6]$ the two inequalities hold with margins $\ge2.06$ and $\ge3.21$. The factor $2.9L^2$ needs
  $\delta\le0.016L$; this holds after replacing $c$ by $\min\{c,1\}$, which costs nothing.
* *Variant (ii) and step (iv).* Variant (ii) is analogous. Step (iv) holds with margin 1.40. Finally $C_{A'}L^2\le F(x)$ once $C_6'\ge C_{A'}$.
* *Sup argument with a per-set choice.* With $q=1+c/n(x^\#/2)$, every $x>x^\#/q$ has $\psi'(x),\psi''(x)\ge qx>x^\#$. So the argument of
  Proposition 8.5 works even when each set picks its own alternative (0 failures in 20 000 random checks).
* *$(\mathrm{DI}_3)$.* $\log D(\nu)\le\Lambda_*+C_6'L^3$ and $L\le3.6\log\frac2\nu$. Correct.
* The wording of the proof and the doubling induction need fixes: M5, M6.

### 2.7 Sharpness within product sets — VALID

NNS §4: $E_N=X_N\times T_N$ with $X_N=\{\xi_{2j}=\xi_{2j+1},\ j<N\}$ and $T_N$ an arc of length $\asymp e^{-CN}$ is a product set, with
ratio $\ge e^{cN^2}=\exp(c'\log^2\frac1\mu)$ (also paper Remark 9.3(b)). An atom times a short arc gives the same order. The bilinear bound
$\exp(C\log\frac6p\log\frac{2A}g)$ is attained up to constants in this family.

### 2.8 Coverage of the Cantor-type sets and of Problem 10.2 — VALID

The sets of Heuristics 7.7 and 8.8 are $\Omega_1\times G$ with $G$ a multi-level Cantor-type set. Problem 10.2 asks about Cantor-type sets
"with $\Omega_1$ not of the form in Remark 8.9", which are still product sets. Theorem C covers every event $\Omega_1$ and every random
constant, so none of these sets can violate $(\mathrm{DI}_\kappa)$ for $\kappa>2$; they remain hard for the spreading method, as stated.

### 2.9 Remaining text

* §5.4, last paragraph: the claim that the method "cannot tell twisted Cantor sets from product ones" is labelled [heuristic]. Note that the
  grid of Lemma 8.3 is fixed, not rotated by $\phi(\omega)$, so only the sectionwise statistics coincide. Acceptable as labelled.
* §5.4 / Corollary C3: "it must depend on $\gtrsim\log^2\frac1\mu$ signs to escape the power 3" follows from the twisted remark
  ($sL\gtrsim L^3$).
* §6.2(d): the Thue–Morse computation has the right order of magnitude. That case is anyway covered by Remark 8.9.

## 3. Findings by severity

**Fatal:** none. **Serious:** none.

**Minor.**

**M1. Corollary C5(c), lines 162–168: order of quantifiers.**
* *Problem.* The text reads "for all large $j$: … (c) $s_0(E_j)<\mu_j^A$ for every fixed $A$". Remark 9.4 gives the ratio bound
  $\exp(C_7L(L+\log\frac n{s_0}))$, so $s_0\ge\mu_j^A$ contradicts the hypothesis only once $C_jL_j^\kappa>C_7(A+2)L_j^2+O(1)$, that is, for
  $j\ge j_0(A)$. Also, $s_0(E_j)$ is defined only when $(\mathrm C_{E_j})$ holds. That holds for large $j$, since otherwise the long-sections
  lemma gives a ratio $\le3/\mu_j$.
* *Fix.* "(c) For every fixed $A\ge1$ and all $j\ge j_0(A)$: $E_j$ satisfies $(\mathrm C_{E_j})$, $s_0(E_j)<\mu_j^A$, and it is not the case
  that almost every section of $E_j$ is a finite union of closed arcs of length $\ge\mu_j^A$ (`lem:long`, Remark 9.4, Corollary 9.2)."

**M2. Corollary C5(d), line 169: "lies close to $W_{E_j}$ (Proposition 6.1, Remark 6.2)".**
* *Problem.* Remark 6.2 is stated and proved for $b=0$ only ("For $b=0$ the problem is spectral"). For $b_j\ne0$ the paper gives no closeness
  to $W_{E_j}$. The coefficient count is fine for every $b$, since Proposition 6.1 carries the factor $(\frac{19}{20})^2$.
* *Fix, option 1.* Add "if $b_j=0$".
* *Fix, option 2.* Use the operator of Theorem C on all of $Q$:
  * define $\langle\widetilde T_j(g,\beta),(g,\beta)\rangle=\int_{E_j}|g-\beta b_j'|^2$ on $L^2_{\tt RF}\oplus\mathbb C$, with
    $b_j'=20b_j/\|f_j\|$;
  * then $0\le\widetilde T_j\le2I$ and $T_{E_j}$ is its compression, so $\widetilde W_j=\mathbf 1_{[0,\mu_j/2)}(\widetilde T_j)$ has
    $\dim\widetilde W_j\le\dim W_{E_j}+1$ by the min-max step;
  * $(f_j,\frac{\|f_j\|}{20})$ lies within distance $(2\delta_j/\mu_j)^{1/2}\|f_j\|$ of $\widetilde W_j$, where
    $\delta_j=\int_{E_j}|f_j-b_j|^2/\|f_j\|^2$.

  The summary (line 32) and §6.2 (line 301) use only the coefficient count and need no change.

**M3. Lemma C6 and §5.1, lines 180 and 197–198: threshold for $N=1$.**
* *Problem.* The text says "$N\ge2$ (i.e. $M\ge M_n=8n^5$)" and "When $N=1$ we have $\tau>\frac1{8n^5}$". In Lemma 8.3,
  $N=\lfloor\frac1{M_n\tau}\rfloor$ if $M_n\tau\le1$ and $N=1$ otherwise. Hence $N=1$ iff $\tau>\frac1{2M_n}=\frac1{16n^5}$, and $N=1$ also
  occurs with $M=\frac1\tau\in[M_n,2M_n)$.
* *Fix.*
  * "$N\ge2$ (then $M_n\le M<2M_n$)";
  * "When $N=1$ we have $\tau>\frac1{16n^5}$, and Remark 9.4 ends the recursion at cost $C_7L(L+\log(16n^5))=O(L^2)$";
  * "until $\tau>\frac1{16n^5}$".

  No conclusion changes.

**M4. Lemma C1, sharpness (line 35, ledger line 343 "sharpness [numerical]"): can be upgraded to [proved].**
* *Argument.* Let $x$ have at least $d+1$ distinct frequencies with nonzero coefficients and $\sum|\alpha_i|^2|\lambda_i|^{2d}<\infty$, for
  example finitely many frequencies.
  * $V=\mathrm{span}\{x(t_0),x'(t_0),\dots,x^{(d-1)}(t_0)\}$ has dimension $d$: a $d\times d$ minor is a nonzero Vandermonde-type
    determinant.
  * $\int_{\mathbb T}F>0$, because the curve spans more than $d$ dimensions.
  * Taylor's formula in $\ell^2$ gives $\mathrm{dist}(x(\theta),V)\le C|\theta-t_0|^d$, so $\int_{|\theta-t_0|<g/2}F\le C'g^{2d+1}$.

  Hence for each fixed $d$ the exponent $2d+1$ cannot be lowered as $g\to0$. This matches the constructor's numerics and ours (local
  slopes 2.75, 4.96, 7.01 for $d=1,2,3$).

**M5. Proposition C7, proof, line 247: "Proposition 8.4 holds with the extra terms $\exp(C_{A'}L^2)$ … and $K'(x)D(\psi'(x))$".**
* *Problem.* If the term $K_C(x)D(\psi(x))$ stays in the maximum, step (iii) fails for it with $F=\Lambda_*+C_6'L^3$: the gain is about
  $\frac{3C_6'L^2}{4n}\asymp\frac{C_6'}BL$, against the cost $C_5L\log L$.
* *Fix.* "with the term $K_C(x)D(\psi(x))$ replaced, for sets in case (C), by $e^{C_{A'}L^2}$ (sets containing a product set of measure
  $\ge x^{A'}$) or by $K'(x)D(\psi'(x))$ resp. $K''(x)D(\psi''(x))$ (the other sets)".

  The intended reading is clear from "Step (iii) becomes".

**M6. Proposition C7, proof, line 252: "The doubling inequality follows as in Corollary 8.6".**
* *Problem.* The hypothesis lets each set choose (i) or (ii). The induction of Corollary 8.6 uses one ratio $q$ and one cost per step. With
  $q=1+\frac cn$ and cost $a=C''L\log L$ it gives $J\,a\approx\frac nc\,C''L\log L=O(L^2\log L)$, which loses the factor that the proposition
  is meant to save.
* *Fix.*
  * Run the sup argument for
    $\Phi(x)=T+a'+a_{\max}+\log D(2\nu)+K\log^+\frac{2\nu}x$ on $[\nu,2\nu]$, where
    $T=\max\{\Lambda_*,\log\frac3\nu,C_{A'}L(\nu)^2\}$, $a'=\log K_S(\nu)$, $a_{\max}=C''L(\nu)\log L(\nu)$ and $K=\frac{2BC''}cL(\nu)^2$.
  * Both alternatives cost at most $K$ per unit of $\log x$ (numerically at most $0.5K$).
  * Pick $x\in S$ with $x>x^\#/(1+\frac c{n(\nu)})$. If $\psi_i(x)<2\nu$, then $a_i+\Phi(\psi_i(x))\le\Phi(x)$. If $\psi_i(x)\ge2\nu$, the
    overshoot is absorbed by $a_{\max}$. So $\Phi(\nu)-\log D(2\nu)=O(L^2)$.
  * If the alternative is chosen globally, Corollary 8.6 applies verbatim.
  * Also state explicitly that the alternative may depend on the set.

  The $(\mathrm{DI}_3)$ part is unaffected.

**M7. §0, line 39, and §5.1, line 199: wording.**
* *Problem.* Line 39 says a cheap step "saves $\le6n\log n$". Lemma C6 bounds the scale ratio from below, so $\approx6n\log n$ is the
  guaranteed saving, not an upper bound (the table at line 211 states it correctly).
* *Fix.* "is guaranteed to save only $\approx6n\log n$". At line 199 ("$\ell(E)\ge3k\log n$ roughly"), $n$ decreases along the chain;
  write $\sum_i\log(3n_i^3)$.

**M8. §7, item 3, lines 322–327: the Cantor-set cases are uninformative.**
* *Problem.* On the window of frequencies $0,\dots,15$, $S$ is non-diagonal only on pairs of frequencies at distance $\le2$ (atom) or $1$
  (NNS event), while the Cantor-type sets have Fourier mass only at multiples of 4. So $\lambda_{\min}=\mu$ exactly for these events
  (`check_curve_turan_out.txt`, lines 61–67): the minimizer is a single exponential, and these rows say nothing about Cantor structure.
  (The constructor's atom fixes $\xi_0,\xi_1,\xi_2$; its Cantor sets have period $\frac14$.) The same happens in our finite model for the
  3-sign atom and the NNS event on the Cantor set (minimum $=pg$, §4), but not for the 5-sign atom. Item 3 also tests $b=0$ only.
* *Fix.* State this next to the existing caveat at line 327, and point to a test with random constants (`code_hostile_C/check_thmC.py`).

## 4. Numerics (`code_hostile_C/`)

| Script (output) | What it tests | Result |
|---|---|---|
| `check_C1.py` (`check_C1_out.txt`) | **A** identity $F=\Gamma^{-1}\sum|P_{\mathbf i}|^2$ with repeated and non-integer frequencies; **B** exact global minimum over all $d$-dimensional $V$ of $\int_GF/\int F$ (Dinkelbach iteration with eigendecomposition) against $\tau_{d+1}(G)=\min$ over $(d+1)$-subsets of frequencies of $\min\int_G|p|^2/\int|p|^2$, which is the $A$-free content of the proof; **C** Cauchy–Binet under truncation; **D** exponent | **A** max error $6.5\cdot10^{-15}$ (60 cases), merged orders $\le d+1$; **B** 320 cases, 0 violations, equality ($1.0000$) when the curve has exactly $d+1$ frequencies, $A_{\rm eff}\le0.71$; **C** subset sums equal the truncated Gram determinants and increase to the full one; **D** slopes $2.75/4.96/7.01$ vs $3/5/7$ |
| `check_thmC.py` (`check_thmC_out.txt`) | Theorem C in a finite model: 10 signs (1024 atoms), $f=\sum_{k<10}a_k\xi_ke(k\theta)$, complex random constants $|b|\le\frac1{20}\|f\|$. 7 events (atoms with 3 and 5 fixed signs, NNS pairing, random $p=\frac18,\frac1{32}$, majority, balanced) × 5 sets (arcs 0.3, 0.1, 0.05; three arcs; two-level Cantor set). Alternating exact minimization over $f$ (trust-region step) and $b$ (clipping), 6 starts × 120 iterations. At every iterate, five checks: $\dim\widetilde V\le d+1$; (3.1) on 800 points; $\int_{\mathbb T}F\ge0.2p$; $\int_GF\ge\tau_{\dim\widetilde V+1}\int F$; final bound | 25 235 pairs, **0 violations** of all five checks; $\dim\widetilde V=d+1$ attained in every case; matrix formula = midpoint rule to 10 digits; random constants lower the computed minimum by a factor $\le2.05$ |
| `check_C6_exact.py` (`check_C6_exact_out.txt`) | Lemma C6 inequality: all $2^{16}$ subsets of $\mathbb Z/16$, all $N\mid16$, all thresholds, all $s\le|J|$; random subsets of $\mathbb Z/64$, $\mathbb Z/256$ | 99 466 592 exact integer checks, 0 violations, 73 676 equalities |
| `check_C7_recursion.py` (`check_C7_recursion_out.txt`) | Proposition C7: steps (iii-i), (iii-ii), (iv) for $B=2000$, $L\in[2e,10^6]$, $c\in[0.01,1]$ (cancellation-free form of $L^3-(L-\delta)^3$); monotonicity of $\psi',\psi''$; the $q$-bound of the sup argument; cost per unit of $\log x$ | margins $\ge2.06$, $\ge3.21$, $\ge1.40$; $\psi',\psi''$ increasing; 0/20 000 $q$-failures; cost per unit $\log x\le0.5\cdot\frac{2B}cC''L^2$ |

## 5. Literature and novelty

Searches (2026-12-09):
* Web searches: Turán/Nazarov lemma for vector-valued exponential polynomials and distances to subspaces; Cauchy–Binet and Plücker
  arguments with Turán's lemma; follow-ups of the NNS distributional inequality; product sets and events.
* OpenAlex: works citing NNS (20). The only 2026 item is unrelated.
* arXiv API: 6 queries.

Findings:
* *Lemma C1.* Turán–Nazarov for exponential polynomials with values in a Banach space, i.e. finite sums $\sum f_je_j$ with scalar
  exponential polynomials $f_j$, is standard: apply the scalar lemma to linear functionals. We found no source treating
  $\mathrm{dist}(x(\theta),V)$ for a curve with infinitely many frequencies, with an exponent depending only on $\dim V$. Lemma C1 is a short
  consequence of Cauchy–Binet (equivalently, Plücker coordinates) and Theorem 2.6, and may be folklore.
* *Theorem C.* Not found. The closest results are the paper's Remark 8.9 (atoms, $b=0$, the special case $d=s-1$) and the NNS example,
  which gives sharpness. No work improving the exponent or treating product sets was found; the published state remains NNS (power 6).

**Novelty verdict:** new as far as we can tell (Lemma C1 possibly folklore).
