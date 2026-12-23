Curated by Paata Ivanisvili

# Hostile audit A2: `targets/ball-chords-brightness/constructor_A2.md`

Audited file: md5 ebd00511b03651d5325271b089ac713a (22 December 2026, 08:06 PT). It uses Lemmas 1–6 and 7(a), (4.4), (5.4) and the formulas of Section 7.4 of `constructor_A.md` (md5 5474f02ba8b419a8f3e02fb14b0c1e31), which I audited before (`audit_hostile_A.md`).
No `blind_*` file was opened. `code_A2/` was opened only after my own programs had finished, except `direct_dim.py`, `control_new_condition.py` and the lines on $n\ge6$ in `verify_A2.py`, which I wrote afterwards.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 2′, $3\le d\le6$: constant hyperplane sections through $o$ and constant brightness, no extra hypothesis | **VALID** |
| Theorem 2′, $d\ge7$, with the ball condition $\frac2dV$ | **VALID** |
| Theorem 1, proof without a computer (Section 6), including the table of 8 lines | **VALID** |
| Theorem 2 ($d=3$) without a computer | **VALID** (it is Theorem 2′ for $d=3$) |
| The step "$h_K\ge\min\rho_K$ at the normal of every point" | **VALID**, and it is what carries $d=4,5,6$ (Section 3) |
| Novelty of Theorem 2′ | **NEW AS FAR AS I CAN TELL** (the searches of `audit_hostile_A.md`, Section 7, were not restricted to $d=3$) |

No gap was found and no repair was necessary. Interval arithmetic, Table 1, Lemmas 7(b) and 8 of `constructor_A.md` are no longer needed for Theorems 1 and 2; they remain as an independent second proof.

## 2. Line by line

* **(2.2).** Both maxima correct; the second one is the maximum over $x\ge-1$, so it holds for every $Q$. $c_2,\dots,c_5$ correct (difference to rigorous integrals below $10^{-11}$); $c_n/n$ decreases; $c_n\le\frac{2\log2}3(n+1)$ with equality at $n=2$.
* **Lemma 1.** The function $\int_0^{\vartheta(\tau)}V/V'$ is monotone in $\tau$, so its total decrease is at least the integral of the a.e. derivative: the inequality has the right direction. Only $|\Omega|\le\frac\omega2$ and the isoperimetric inequality on $S^n$ are used.
* **Lemma 2.** $\Psi$ is concave because $\Psi'=(2e^{n\tau}-1)^{-1}$ decreases; Jensen and $\int_\Omega F\le|\Omega|\eta$ are correct; $2e^y-1\ge(1+y)^2$.
* **Lemma 3.** The new step: $\min\rho_K=\min h_K$, because both are the largest $r$ with $rB\subset K$; so $\alpha=h_K(N(\theta))^n\in[D,1)$ and $k_1\le k\le\kappa$. The tangent plane of $u^{n+1}/w^n$, the choice of $u$, $w$, the expression for $Z$, the cancellation of the constant terms, the identity for $M$,
  $\frac a\alpha=1+\frac\delta{k(1+\kappa)}$ and the last inequality were derived by hand and checked symbolically for $n=2,\dots,6$. Bernoulli's inequality is used with exponents $\frac n2\ge1$ and $\frac2n\le1$, so $n\ge2$ is needed and sufficient. The lemma does not use $(n+1)q\ge1$; this matters in Section 5(b).
* **Lemma 4.** Case 1: the reduction to $p(\kappa)\ge3$ uses $1-k\kappa\ge0$ and $\beta\le3$; the factorization is exact, equality at $k=\frac13$ is harmless. Case 2: all products correct; the smallest margins are $1.7987$ against $\frac{16}9$ ($n=3$) and $1.629$ against $1.5625$ ($n=4$).
* **(5.1).** All coefficients of the table correct for $j\le10$, and the monotonicity beyond. $n=5$: only $j=5,6,7,8$ are negative; the polynomial is positive on $[0,1]$.
* **Section 5(b).** $f_n$ increases and then decreases, so its minimum on an interval is at an end; the bound for $d_*$ (projections on $e^\perp$ and on $u^\perp$) is correct, also in the direction of monotonicity; the smallest margins are $f_3(380)=2.0199>2$ and $f_2(60)=0.6545>0.62$.
* **Section 5(a), $n\ge6$.** The hypothesis gives $D\ge\frac2{n+1}$, $\frac D{2-D}\ge\frac1n$, and $(n+1)q\ge1$ automatically. $\frac2d<\frac{4d}{(d+1)^2}$ for $d\ge3$, so Theorem 2′ contains Theorem 4 for $k=d-1$, also its part near a ball.
* **Section 6, Step 1.** Claim on $W$, (6.1), (6.2) ($\phi$ and $\phi^2$ are convex as products of positive decreasing convex functions) and the polynomial inequality: correct, the last one checked exactly.
* **Section 6, Step 2.** $d_0=0.2189$: the difference is $0.00024>0$ and decreases in $d$. The monotonicity statements for $b^3J_1^+$, $T_\mu$, $Qa_Q^2$ and the second term are correct; the closest one is $\max a(2-a)^3(1+0.452a)=2.096<2.1<2.143$.

## 3. My own computations (`code_audit_A2/`)

1. **All numbers that the proofs use** (`verify_A2.py`, ball arithmetic and exact rational polynomials): 41 checks, all correct.
2. **The table of 8 lines** (same program): recomputed from the definitions of $L$, $R$, $T$, $u$. All 32 entries are correct and rounded in the safe direction, $L>R$ and $T>u$ in every line, and the intervals cover $[4.9,\infty)$. The smallest margins are $T-u=0.0295$ (line $10.5$–$20$) and $L-R=0.064$ (line $7$–$9$).
3. **Step 2 without the table** (`direct_A2.py`): $f_1(a,w)>\min\{2+2D_1(\eta),U(d_0)\}$ for all $Q\ge4.9$, $a_Q\le a\le1$, $w\ge1$, on boxes, without $\mu$ and without the monotonicity statements; $Q\ge45$ is treated at once. Verified. Also verified for $1.05\le Q\le4.9$ with $a\ge4^{-\eta}$.
4. **Condition (C)** directly on boxes: $n=2,3,4,5$ with $k_1=k_0(\eta)$, and $n=6,7,8,10,15$ with $k_1=\max(k_0,\frac1n)$, for all $\eta\in[0,\frac n{n+1}]$. Verified.
5. **The contradiction for $d=3,\dots,6$ without Lemmas 3, 4 and (5.1)** (`direct_dim.py`): $\Phi$ exceeds the upper bound of $2\varrho$ at every admissible $(Q,a,x)$, for $0.05\le\eta\le\frac n{n+1}$ and for all $Q\ge(n+1)^n$. Verified rigorously. (For $\eta<0.05$ I rely on the proof; there the quotient of the two bounds tends to $n+1$.)
6. **Is the new step needed?** (`control_new_condition.py`, floating point.) Smallest quotient (lower bound of $2\varrho-2$)/(upper bound, Lemma 2); a contradiction needs a value $>1$:

| $d$ | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| with $h_K(N(\theta))\ge\min\rho_K$ | 1.975 | 1.958 | 1.711 | 1.353 | 0.996 | 0.695 |
| without it | 1.112 | 0.543 | $<0$ | $<0$ | $<0$ | $<0$ |

   So the new line is essential for $d=4,5,6$, and the method, in this form, stops exactly at $d=7$. This agrees with the hypothesis for $d\ge7$ and with the remark at the end of Section 5 (which is not claimed and was not audited).
7. **Explicit bodies** (`tests_A2.py`, floating point): 160 convex bodies *without* symmetry in $\mathbb R^3,\dots,\mathbb R^6$ with (H1), not (H2), and $Q\le(n+1)^n$. Lemma 1, Lemma 2 (with $S_K(S)/\omega$ for $\varrho$), $\alpha\ge D$ and Lemma 3 (even with the actual $\alpha$ instead of the infimum) hold in all cases.

**Two irregularities, both explained.** (i) My first run of `direct_A2.py` on $[1.02,4.9]$ failed at $Q=1.02$: the boxes were too coarse; the true bounds there are $2+3.92\eta^2$ and $2+3.02\eta^2$, and with finer boxes $[1.05,4.9]$ is verified. (ii) The random test of Lemma 3 (`lemma3_check.py`) gave relative values down to $-3\cdot10^{-12}$;
with 60 digits they are $0$ up to $10^{-60}$: these points are the case of equality $\kappa=k$, $x=0$. When (C) is violated, $\Phi\ge g(\alpha)$ fails clearly, so the test is sensitive.

The programs of `code_A2/` (`table_chords.py`, `verify_numbers.py`, `check_reduction.py`) were read and run again: same output, formulas correct.

## 4. Remarks (no change of the file is required)

* **R1.** The extra hypothesis for $d\ge7$ is needed by the method in this form; whether the theorem needs it is open. The sheet should say so.
* **R2.** The credit F1 of `audit_hostile_A.md` holds in every dimension: a counterexample to Bonnesen's question has no point through which all hyperplane sections have the same volume, by [MM96, Theorem 3]. Theorem 2′ is not needed for that.
* **R3.** On the sheet, Theorem 2′ replaces the explicit condition $\frac{4d}{(d+1)^2}$ of Theorem 4.

## 5. Wording that I accept for one record of both parts (it replaces Section 9 of `audit_hostile_A.md`)

```latex
\item[(iv)] \emph{Sections or chords through a fixed point} (side results). Let $K\subset\R^d$, $d\ge3$, be a convex body with the origin in its interior and with $P_K$ constant. No smoothness is assumed.

(a) If $3\le d\le6$ and all sections of $K$ by hyperplanes through the origin have the same volume, then $K$ is a ball centred at the origin. For $d\ge7$ the same holds if, in addition, $K$ contains a ball centred at the origin whose hyperplane sections through the origin have
at least $\frac2d$ times the volume of those of $K$; we do not know whether this condition can be omitted.

(b) If $d=3$ and all chords of $K$ through the origin have the same length, then $K$ is a ball centred at the origin.

(c) Let $k$ be an integer, $\frac{d-1}2<k\le d-1$. There is $\varepsilon_d>0$ such that, if $(1-\varepsilon_d)B\subset K\subset(1+\varepsilon_d)B$ and all $k$-dimensional sections of $K$ through the origin have the same
$k$-volume, then $K$ is a ball centred at the origin.

Statement (b) gives an affirmative answer to a question of Gardner printed in \cite[Question~13]{RYZ12}; all three statements are new as far as we know. Hence a counterexample to Bonnesen's question in $\R^3$ has no
equichordal point in its interior. (That a counterexample, in any dimension, has no point through which all hyperplane sections have the same volume is contained in \cite[Theorem~3]{MM96}, because $M_K$ is constant.)

\emph{Idea of the proof of} (a). Let $n=d-1$, let $\rho$ and $h$ be the radial and the support function, and $s$ the product of the principal radii of curvature as a function of the outer normal. After a dilatation
$\rho(\theta)^n+\rho(-\theta)^n=2$. If $K$ is not a ball, let $Q$ be the essential supremum of $s/h^n$ over the normals with $h<1$. For $Q\le d^n$ one gets $\Delta\log\rho\le n(1-Q^{-1/n})$ on $\{\rho<1\}$; so the isoperimetric
inequality on the sphere bounds $\min\rho$ from below, and the spectral gap of the sphere bounds the surface area of $K$ from above. At a normal where $Q$ is almost attained, the relation between the curvatures at the two ends
of a chord, together with $h\ge\min\rho$, bounds the sum of the values of $s$ at two opposite normals, which is constant, from below. The two bounds contradict each other; larger $Q$ are excluded by simpler estimates.
The proof of (b) is similar, with $\rho(\theta)+\rho(-\theta)=2$. The final inequalities between elementary functions are proved by hand and, for $d\le6$, also checked by computer.
\item[(v)] \emph{Lemma V without the mean term.} If $\varphi\in C^3(S^{d-1})$ is odd, $d\ge3$, and $\int_{C_u}(\partial_u\varphi)^2$ does not depend on $u$, then $\varphi=0$: the integral is the cosine transform of
$\langle\nabla\varphi,\nabla X\rangle+\frac12X^2+\frac12|\nabla^2\varphi|^2+\frac{d-1}2|\nabla\varphi|^2$, $X=\Delta\varphi$, and one looks at the maximum of $|X|$.
```

N110 stays partial; the sentence "Still open: …, Lemma V" stays unchanged.

## 6. Limits of this audit

* One auditor; the blind reconstruction was not consulted. The proofs were derived line by line once and then read a second time.
* Not audited, because not claimed: the remark on $d=7$ at the end of Section 5, and `code_A2/test_bodies_dimension.py`.
* The text of Gardner's book could not be checked (see `audit_hostile_A.md`, Section 6); so the sheet cites the survey.

Code: `code_audit_A2/` (each `.txt` is the output of the program with the same name; about seven minutes in total on one core, most of it `tests_A2.py`).
