Curated by Paata Ivanisvili

*Report of a fresh automated reader on Part 1 (Sections 3 to 10) of the first version of `main.tex` (md5 d1038f0a89dabbaf8e63f72aca6f9946), 29 December 2026, made on the order of the integrator before the paper audits. Line numbers refer to that version. All proposals were carried out in the present version. The scripts are not kept. Paper auditors should not read this file before they have finished their own audit.*

# Referee report, Part 1 of main_v1.tex (Sections 3-10, proof of Theorem 4.2)

Only main_v1.tex and main_v1.pdf were read. `L...` are line numbers of main_v1.tex; equation numbers are those of the PDF.

## Verdict

**Theorem 4.2 is proved.** I found no FATAL error and no GAP TO FIX in Sections 3-10. All exponents, constants and the order of the choices are correct. There are 16 MINOR points (four of them are only sentences that would help the reader) and 3 TYPOs. None of them changes a statement of a lemma or of the theorem. Three sentences in comments and in Remark 10.2 (issues 4, 11, 12) are not correct as they stand; no proof depends on the wrong wording.

Not checked: Part 2 (only the places where (P1)-(P4) are used were compared with Definition 4.1).

## Table: statement - what was checked - verdict

| Statement | What was checked | Verdict |
|---|---|---|
| (3.1), conventions | triangle inequality; Weyl for lambda_max + lambda_min | correct |
| Section 3.2, Part 1 | dependency graph of all constants, see below | no circularity; all constants depend only on n; list slightly incomplete (issue 6) |
| Definition 4.1 | consistency; cross-check with the places in Part 2 where (P1)-(P4) are used | sufficient, nothing missing |
| Lemma 5.1 (a), (b) | recomputed | correct |
| Definition 5.2, (5.1), (5.2) | recomputed; `s <= 1/(64n)` is exactly what (5.2) needs | correct (TYPO 18) |
| (6.1), cut-offs | recomputed; numerically | correct |
| Lemma 6.1 (R1), (R2) | sigma w = s^{13/16} >= q_c; amplitude/(sigma w) = s^{15/16}; slope s | correct |
| Lemma 6.1, trace formula and (6.2) | exact formula; errors s^2, s^{35/16}, s^{31/16}, s^{13/8}, all smaller than s^{3/2}; numerically with 60-150 digits | correct |
| Lemma 6.1 (R4), type G(s^3) | s^{49/16} <= s^3; s^{35/8}/8 >= s^{9/2} | correct |
| Lemma 6.1 (R3), types N and G(s^{7/8}), volume of the non-cells | s_1 = s^{1/4}q_c in (s^{9/8}/2, s^{9/8}]; &#124;E&#124; <= Cs^{3/4}; s^{9/8}/4 >= s^{21/16}; C/w slabs of width C sigma w | correct (issue 13) |
| (7.1)-(7.3) | k' = t mu, k'' in (-mu/2, mu]; by hand and numerically | correct |
| Lemma 7.1, Step 1, (I0), (I5) | Lipschitz constants, contraction, chain rule, coefficient 4 | correct |
| (7.4), constant 1/3 | three cases for b/s_1; outside 19/20 (numerically the minimum is 1/2) | correct |
| (7.5), error terms | 1/100 + s_1 + 3 sqrt(n) s_1 <= 1/50; 1/3 - 1/25 >= 1/4 | correct |
| Lemma 7.1, Step 3 (one plane per cube) | oscillation 2 delta_0 s_1 times 1 + R beta_W; 1/4 - 8/100 = 17/100 > 1/8 | correct (issue 15) |
| Lemma 7.1, Steps 4-5 (critical points, level sets) | max k' = 2.4816 T, two solutions, F >= F(y^+) on the sphere, h_F regular | correct |
| Lemma 7.1 (I2), (I3) | compactness, bi-Lipschitz map, collar inside I | correct (issue 16) |
| Lemma 7.1 (I4) | a_2/a_1 = 0.4941, perturbation <= a_1/100, 0.99 - 0.51 >= 0.404 | correct |
| Lemma 8.1 (W1)-(W3), (8.1) | parents, collar volume, C_2 omega <= (eta omega)^{2/3} iff omega <= eta^2/C_2^3, lower bound of s_W | correct (issue 3) |
| Lemma 8.2 | Hessian of &#124;y'&#124;^{1/2}, sum rho^{-3/2}/4, A_W in (1/2, sqrt 2) | correct (the bound rho_1 <= 1/(8 sqrt n) is never used) |
| Section 9.1, S_1 | interval, net, N(s_1', d0/2) implies N(s_1, d0): d0(3/4 + d0/8) <= d0 | correct (issue 1) |
| Section 9.2, (9.1) | factors 2 and 3/4 for cells and ridges; c_1/rho_0 >= 8 and C_2 rho_0 <= 1 for W | correct |
| Lemma 9.1, Case 1 | exponents 1/16 -> 1/32, 247/112 -> 5/2, 1/16 - 1/40 = 3/80 >= 1/32; one eps for all s; also numerically | correct |
| Lemma 9.1, Case 2 | 2/3 + 1/14 = 31/42 < 1; h(eps) -> 0; bracket <= 1 - c_1/2 + C h | correct (issues 1, 8) |
| Section 10.1, termination, (10.1), (10.2) | side halves; V(Q) >= delta^{-eps/14}&#124;Q&#124; at the end; inheritance by (9.1) | correct |
| Lemma 10.1 | 2q_c^{k-1} <= 1/2; 4(l_W/l_Q')^{k-2}/c_1 <= 1/2; K_k after K_i, i < k | correct, constants do not grow with j |
| Theorem 4.2, (P1), (P2), disjointness | nested and disjoint cells, dist(W, I u {q}) >= delta > 2 tau | correct (issue 10) |
| Theorem 4.2, (P3), derivatives on B(y, tau/2) | also when the ball enters an island or leaves Q_0 | correct (issue 9) |
| Theorem 4.2, (P3), tau^2 <= A <= 1/tau | c delta tau <= A <= C/delta | correct |
| Theorem 4.2, (P3), S_phi >= tau A | three kinds of cubes, boundary of Q_0, boundary of an island; worst case delta^{9/2}/4 | correct |
| Theorem 4.2, (P4) | A_Q'/l_Q' in [c delta, C delta^{-2}]; third derivatives: C delta^4 | correct (issue 5) |
| Volume, c_V = eps/70 | delta^{eps/14}, delta = tau^{1/5} | correct |
| Remark 10.2 | Green, mass 0.646 pi, &#124;y&#124;^{-1} in L^{3/2}_loc, Hoelder | correct (wording: issues 11, 12) |

## The order of the constants (Section 3.2, Part 1)

Every arrow is a dependence that I found in the proofs; there is no loop.

1. n -> cut-off functions (chi_0, vartheta, chi_sigma), C_0, a, R, delta_0.
2. -> C, C_k in (R1)-(R4), s_* (needs: sigma <= 1/4, C_1 s <= 1/4, (R1), (6.2), (R3), (R4)); s_2 = min(1/(64n), 1/(400 sqrt n)).
3. -> s_0 (needs: s_0 <= s_*, s_0^{9/8} <= s_2, C s_0^{3/4} <= delta_0/2, C s_0^{1/16} <= 1/2, Case 1 for all eps <= 1/100) -> s_00 -> S_1.
   The only danger of a circle is eps: it is chosen in step 6, but Case 1 holds for all eps <= 1/100 with the same s_0. So there is no circle.
4. -> c_1, C_2 (min and max over the finite set S_1), c_0 = min(2/5, c_1/C_2), and P_k as a FUNCTION of bounds of lower derivatives.
5. -> rho' = min(c_1/8, 1/C_2) -> K, rho_0, c, C of Lemma 8.1; rho_1 of Lemma 8.2 (depends on s_0).
6. -> D(n), then eps in Case 2 (depends on c_1, C of (W1), D).
7. -> K_3, K_4, ... one after the other (K_k depends on C_k, P_k(K_3,...,K_{k-1}); the factor 4 rho_0/c_1 <= 1/2 does not depend on k).
8. -> tau_* (depends on steps 1-6 and on K_3, not on K_k with k >= 4) -> tau -> delta = tau^{1/5}.

## Issues

All replacement texts were inserted in a copy (`/tmp/check/part1/patched.tex`, script `patch_part1.py`); the copy compiles without errors, undefined references or overfull boxes.

### 1. MINOR - Section 9.1, choice of $s_0$ (L483)

*Reason.* The proof of Lemma 9.1 uses `f <= 1/2` for all `s <= s_0`, also in Case 2, where the inequality of Case 1 plays no role. This is not among the conditions on `s_0`. Also, since eps is chosen after `s_0`, the text should say that the Case 1 inequality is required for all eps in (0,1/100] at once. (It is true: the two sufficient conditions `C'e^{-X/32} <= 1/128` and `C'Xe^{-X/32} <= 1/4` do not contain eps. So there is no circularity.)

Old text:

```latex
We fix $s_0=s_0(n)\le s_*$ with $s_0^{9/8}\le s_2$ so small that the constant $Cs^{3/4}$ in (R3) is at most $\delta_0/2$ for $s\le s_0$, and such that the inequality in Case~1 of the proof of Lemma~\ref{lem:potential} holds for $s\le s_0$. Let $s_{00}=s_0^{8/7}$.
```

Proposed text:

```latex
We fix $s_0=s_0(n)\le s_*$ with $s_0^{9/8}\le s_2$ so small that for all $s\le s_0$ the numbers $Cs^{3/4}$ and $Cs^{1/16}$ in (R3) are at most $\delta_0/2$ and $\frac12$, and the inequality in Case~1 of the proof of Lemma~\ref{lem:potential} holds for all $\eps\in(0,\frac1{100}]$ at once. (The exponent $\eps$ is chosen in Case~2 of that proof, after $s_0$. So it is important that $s_0$ does not depend on $\eps$.) Let $s_{00}=s_0^{8/7}$.
```

### 2. MINOR - Section 10.3, first lines (L596)

*Reason.* `we may assume that powers of delta absorb constants`: Theorem 4.2 needs one `tau_*` for the derivatives of ALL orders. The reader must know that no constant `C_i` with arbitrary `i` is absorbed. I checked this: only constants built from `c_1, C_2, s_0, S_1, rho_0` and, in (P4), the constant of the third derivatives (`K_3, P_3`) are absorbed. Also `tau_* <= 1/100` is needed for Definition 4.1.

Old text:

```latex
So $\tau=\delta^5$, and we may assume that powers of $\delta$ absorb constants.
```

Proposed text:

```latex
So $\tau=\delta^5$, and we may assume that a positive power of $\delta$ absorbs the constants $c,C$ below. These are finitely many constants that depend only on $n$. The constants $C_i$ in the estimates of the derivatives of order $i$ are not absorbed, with one exception for $i=3$ in the proof of (P4); they become the constants $C_j$ of Definition~\ref{def:profile}. So $\tau_*$ does not depend on the order of the derivatives.
```

Old text:

```latex
Let $\tau_*$ be small, $0<\tau\le\tau_*$, and use the iteration with $\delta=\tau^{1/5}$.
```

Proposed text:

```latex
Let $\tau_*\le\frac1{100}$ be small, $0<\tau\le\tau_*$, and use the iteration with $\delta=\tau^{1/5}$.
```

### 3. MINOR - Lemma 8.1 and Section 9.1, `K` and `rho_0` for all `s_1 in S_1` simultaneously (L454, L463, L483)

*Reason.* Lemma 8.1 gives `K, rho_0` for one `s_1`. A common choice for all `s_1 in S_1` needs that larger `K` and smaller `rho_0` are also allowed. This is true by the proof, but it is not said. The same for `c_1, C_2` in Lemma 7.1. (A common choice is convenient, not necessary: `K, rho_0` could also depend on `s_1 in S_1`.)

Old text:

```latex
\item[(W3)] $c_1(\ell_W/\ell_Q)A_Q\le A_W\le C_2A_Q$ for all $W\in\cW(Q)$, with $c_1,C_2$ from Lemma~\textup{\ref{lem:island}}.
\end{enumerate}
```

Proposed text:

```latex
\item[(W3)] $c_1(\ell_W/\ell_Q)A_Q\le A_W\le C_2A_Q$ for all $W\in\cW(Q)$, with $c_1,C_2$ from Lemma~\textup{\ref{lem:island}}.
\end{enumerate}
The same is true, with other constants $c,C$, for every larger $\mathsf K$ and every smaller $\rho_0=2^{-i}$.
```

Old text:

```latex
Finally $s_W\le s_0$ if $\eta\omega\le s_0^{3/2}$, and $s_W\ge(\eta\ell_W/C_2)^{2/3}$, because $\omega\ge\ell_W/C_2$.
```

Proposed text:

```latex
Finally $s_W\le s_0$ if $\eta\omega\le s_0^{3/2}$, and $s_W\ge(\eta\ell_W/C_2)^{2/3}$, because $\omega\ge\ell_W/C_2$. The only conditions on $\mathsf K$ and $\rho_0$ in this proof are lower bounds for $\mathsf K$ and upper bounds for $\rho_0$; this gives the last statement of the lemma.
```

Old text:

```latex
are chosen for all $s_1\in S_1$ simultaneously, with
\[
\rho'=\min\bigl(\tfrac18c_1,\,1/C_2\bigr).
\]
So they depend only on $n$.
```

Proposed text:

```latex
are chosen for all $s_1\in S_1$ simultaneously, with
\[
\rho'=\min\bigl(\tfrac18c_1,\,1/C_2\bigr).
\]
This is possible, because $S_1$ is finite and because the statements of the two lemmas remain true for smaller $c_1,c,\rho_0$ and larger $C_2,P_k,\mathsf K,C$. So they depend only on $n$.
```

### 4. MINOR - Text after Theorem 4.2 (L246)

*Reason.* `we do not know whether a better inequality is possible` is not correct as it stands. The proof gives `S_phi >= c delta^{9/2} A`. With `delta = tau^{1/m}`, m >= 5 fixed, all other parts of (P1)-(P4) hold as before (`r_Q >= delta^2 >= tau`, `A >= c delta tau >= tau^2`, `c delta <= A_k <= C delta^{-2}`), and one gets `S_phi >= tau^{5/m} A` with `c_V = eps/(14m)` and a threshold `tau_*` that depends also on m. So every positive power of tau is possible in the place of tau; open is only a constant factor.

Old text:

```latex
The factor $\tau$ in the inequality $\cS_\varphi\ge\tau A$ of (P3) tends to $0$ with $\tau$; we do not know whether a better inequality is possible, and only powers of $\tau$ matter in Part~2.
```

Proposed text:

```latex
The factor $\tau$ in the inequality $\cS_\varphi\ge\tau A$ of (P3) tends to $0$ with $\tau$. If one takes $\delta=\tau^{1/m}$ with a fixed $m\ge5$ instead of $\delta=\tau^{1/5}$ in Section~\ref{ss:verify}, then one gets the factor $\tau^{5/m}$ instead of $\tau$, with a smaller exponent $c_V$; we do not know whether a constant factor is possible. Only powers of $\tau$ matter in Part~2.
```

### 5. MINOR - Section 10.3, (P4) (L604)

*Reason.* The constant `c_0` of Theorem 4.2 is never named. From (I4) one gets `c_0 = min(2/5, c_1/C_2)`. (Optional: `c_0 = 2/5` is possible. With `u = t_+/eps` the equation `k'(t_+) = T` is `u(u^2+1)^{-3/4} = 1/4`, which does not contain `s_1`; at `u = 10` the left side is 0.314 > 1/4, so `u > 10`, `a_2/a_1 = (u^2/2-1)/(u^2+1) >= 49/101`, and `a_q >= (49/101-1/100)a_1 >= (2/5)(1.01 a_1) >= (2/5)A_q`.)

Old text:

```latex
The eigenvalues of $D^2\varphi(p_k)$ are described in (I4), with constants that depend only on $n$. In particular $A_k$ is comparable to $A_{Q'}/\ell_{Q'}$,
```

Proposed text:

```latex
The eigenvalues of $D^2\varphi(p_k)$ are described in (I4), with constants that depend only on $n$. So the statements on the eigenvalues hold with $c_0=\min(\frac25,c_1/C_2)$, and $A_k$ is comparable to $A_{Q'}/\ell_{Q'}$,
```

### 6. MINOR - Section 3.2, list for Part 1 (L205)

*Reason.* The list does not contain `rho_1` (Lemma 8.2), `c_0` and `C_j` (Definition 4.1). It would also help to say that `tau_*` depends on `K_3` only and not on the other `K_k`.

Old text:

```latex
(3)~The numbers $s_0$, $s_{00}=s_0^{8/7}$ and the finite set $S_1$ of Section~\ref{ss:numbers}. (4)~The constants of Lemma~\ref{lem:island} for $s_1\in S_1$. (5)~The constants $\mathsf K$, $\rho_0$ of Lemma~\ref{lem:whitney}. (6)~The exponent $\eps$ of the potential (Lemma~\ref{lem:potential}). (7)~The constants $K_k$ for the derivatives of order $k$ (Lemma~\ref{lem:derivatives}). (8)~The threshold $\tau_*$.
```

Proposed text:

```latex
(3)~The numbers $s_0$, $s_{00}=s_0^{8/7}$ and the finite set $S_1$ of Section~\ref{ss:numbers}. (4)~The constants $c_1,C_2$ of Lemma~\ref{lem:island} for $s_1\in S_1$, and with them the constant $c_0$ of Definition~\ref{def:profile}. (5)~The constants $\mathsf K$, $\rho_0$ of Lemma~\ref{lem:whitney} and $\rho_1$ of Lemma~\ref{lem:start}. (6)~The exponent $\eps$ of the potential (Lemma~\ref{lem:potential}). (7)~The constants $K_k$ for the derivatives of order $k$ (Lemma~\ref{lem:derivatives}), one after the other, and with them the constants $C_j$ of Definition~\ref{def:profile}. (8)~The threshold $\tau_*$; it depends on $K_3$, but not on $K_k$ for $k\ge4$.
```

### 7. MINOR - First line of Part 1 (L211)

*Reason.* `constants c, C depend only on n; if an index k is attached, they depend also on k` collides with the individual constants `C_0, C_1, c_1, C_2, C_3` of Sections 6 and 7, and in Lemmas 7.1, 8.1, 8.2 the constants depend also on `s_1`, `s_0`, `rho'`.

Old text:

```latex
In this part constants $c,C$ depend only on $n$; if an index $k$ is attached, they depend also on $k$.
```

Proposed text:

```latex
In this part constants $c,C$ depend only on $n$, unless a statement says that they depend also on other parameters. Constants $C_k$, $K_k$, $P_k$ in estimates of derivatives of order $k$ depend also on $k$. The constants $C_1$ in the proof of Lemma~\ref{lem:corr} and $C_0$, $c_1$, $C_2$, $C_3$ in Section~\ref{s:island} are individual constants, not members of such a family.
```

### 8. MINOR - Proof of Lemma 9.1, Case 2 (L520)

*Reason.* `By (W2) there is D(n)` covers the cubes `W`, but not the ridge cubes, and for the `W` one needs also a lower bound of `q_c`. The reason for both is `s >= s_00`.

Old text:

```latex
By (W2) there is $D=D(n)\ge1$ such that
```

Proposed text:

```latex
Since $s\ge s_{00}$, the numbers $s^3$, $q_c$ and $q_r$ are bounded from below by positive constants that depend only on $n$. So by (W2) there is $D=D(n)\ge1$ such that
```

### 9. MINOR - Section 10.3, (P3), derivatives, the case of no active cube (L610)

*Reason.* `is clear` hides that `x` may lie outside `Q_0`. One needs `x in G_0`, which follows from `tau/2 < 1/16`, and a lower bound of the gradient there: `|grad phi^(0)| = |y'|^{-1/2}/2 >= 2^{-3/2} > 1/3`.

Old text:

```latex
If $x$ lies in no active cube of any generation, then $\varphi=\varphi^{(0)}$ near $x$, and \eqref{eq:claimP3} is clear.
```

Proposed text:

```latex
If $x$ lies in no active cube of any generation, then $\varphi=\varphi^{(0)}$ near $x$, and \eqref{eq:claimP3} holds, because $x\in G_0$, all derivatives of $\varphi^{(0)}$ are bounded on $G_0$, $|\nabla\varphi^{(0)}|\ge\frac13$ there, and $\tau\le1$.
```

### 10. MINOR - Section 10.3, neighbourhoods of islands and saddles (L602)

*Reason.* `contained in some W with l_W >= delta`: the reason (all cubes of the chain are active) is missing. This is the point on which (P2), (P4) and the disjointness of balls and islands depend.

Old text:

```latex
A cube inside $Q'$ that is active in a later generation is contained in some $W\in\cW(Q')$ with $\ell_W\ge\delta$, and $\dist(W,I\cup\{q\})\ge\mathsf K\ell_W\ge\delta$.
```

Proposed text:

```latex
A cube inside $Q'$ that is active in a later generation is equal to or contained in some $W\in\cW(Q')$ that is active in the generation $j+1$, because new cubes are made only in active cubes. So $\ell_W\ge\delta$, and $\dist(W,I\cup\{q\})\ge\mathsf K\ell_W\ge\delta$.
```

### 11. MINOR - Remark 10.2 (L625)

*Reason.* `On each ray phi~ increases` is wrong as a statement: `phi~` need not be monotone on rays. Only the values at the two end points are used. It would help to say why a profile for n = 2 satisfies `Laplace phi >= 0` on all of Omega: (P3) away from the saddles; near `p_k` by (P4): `A_k - a_k - 2 c_0 A_k/8 >= 3c_0A_k/4 > 0`.

Old text:

```latex
satisfy (P1), (P2) and $\Delta\varphi\ge0$ on $\Omega$; in the plane $\cS_\varphi=\Delta\varphi$.
```

Proposed text:

```latex
satisfy (P1), (P2) and $\Delta\varphi\ge0$ on $\Omega$. (In the plane $\cS_\varphi=\Delta\varphi$ wherever $\nabla\varphi\ne0$. So the last condition follows from (P3) and, near the saddles, from (P4).)
```

Old text:

```latex
On each ray $\tilde\varphi$ increases from $8^{-1/2}$ to $1$, and $\nabla\tilde\varphi=0$ on the islands.
```

Proposed text:

```latex
On each ray the values of $\tilde\varphi$ at the two end points are $8^{-1/2}$ and $1$, and $\nabla\tilde\varphi=0$ almost everywhere on the islands.
```

### 12. MINOR - Remark 10.2, last sentence (L629)

*Reason.* `the equally large negative second derivative on the ridges`: pointwise it is larger, `s^{1/4}/sigma = s^{3/16}` against `s^{1/4}`; only the integrals over a period are equal.

Old text:

```latex
the equally large negative second derivative on the ridges is not seen by $\cS_\varphi$, because the plane of $\nu$ and $\xi$ is almost orthogonal to $e_2$.
```

Proposed text:

```latex
the negative second derivative on the ridges, which has the same integral and is even larger in size, is not seen by $\cS_\varphi$, because the plane of $\nu$ and $\xi$ is almost orthogonal to $e_2$.
```

### 13. MINOR (one sentence helps) - Lemma 6.1, proof of (R3) (L340)

*Reason.* Correct, but the reader has to find the matrix `E` alone. It has three parts: `s^{-1/4}D^2 phi` (size `s^{3/4}`), the factor `1/A'` and the change from `e_2` to `xi'` (both of size `s`).

Old text:

```latex
Then $|A'-1|\le Cs$ and $|\xi'-e_2|\le Cs$. The normalized Hessian on $Q'$ is $(q_c/A')D^2\varphi'=s_1(\xi'\otimes\xi'+E)$ with $s_1=s^{1/4}q_c$ and $|E|\le Cs^{3/4}$, which is type $\mathrm N(s_1,Cs^{3/4})$.
```

Proposed text:

```latex
Then $|A'-1|\le Cs$, and $|\xi'-e_2|\le Cs$, because $|\langle e_2,e'\rangle|=|\langle e_2,e'-e_1\rangle|\le Cs$. The normalized Hessian on $Q'$ is $(q_c/A')D^2\varphi'=s_1(\xi'\otimes\xi'+E)$ with $s_1=s^{1/4}q_c$ and
\[
E=\tfrac1{A'}\bigl(e_2\otimes e_2+s^{-1/4}D^2\varphi\bigr)-\xi'\otimes\xi',\qquad|E|\le C(s+s^{3/4})\le Cs^{3/4},
\]
which is type $\mathrm N(s_1,Cs^{3/4})$.
```

### 14. MINOR (one sentence helps) - Section 6, proof of (6.1) (L301)

*Reason.* Correct. The factor 1/2 between total variation and supremum should be explained.

Old text:

```latex
Indeed $\gamma'$ has mean value $0$ and total variation at most $2$ on a period, so $|\gamma'|\le1$, and then $|\gamma|\le1$ in the same way.
```

Proposed text:

```latex
Indeed, a continuous periodic function with mean value $0$ has a zero, so its absolute value is at most half of its total variation on a period. The total variation of $\gamma'$ on a period is $\int_0^1|\gamma''|\le2$, so $|\gamma'|\le1$, and then $|\gamma|\le1$ in the same way.
```

### 15. MINOR (one sentence helps) - Lemma 7.1, Step 3 (L417)

*Reason.* Correct. This is the most delicate step, because `D^2 phi_Q` has no modulus of continuity. One sentence should say which differences are put into `C_3c_1`, and that no third derivative of `phi_Q` is used.

Old text:

```latex
where $C_3$ depends only on $n$ and $s_1$, because the functions $\partial_1\psi\circ y$, $D^2\psi\circ y$ and $Dy$ have Lipschitz constants of this kind.
```

Proposed text:

```latex
where $C_3$ depends only on $n$ and $s_1$: apart from the first term on the right, the difference contains only the differences of $\partial_1\psi\circ y$, $D^2\psi\circ y$ and $Dy$ at the points $z$ and $x_W$, and these functions have Lipschitz constants that depend only on $n$ and $s_1$ (for $Dy$ the constant is $\sup_U|D^2\varphi_Q|\le2s_1$).
```

### 16. MINOR (one sentence helps) - Lemma 7.1, Step 6, (I3) (L439)

*Reason.* Correct. The set in (I3) contains a collar inside `I`; one has to say that this collar does not reach the minimum `y^-`, and why the constants do not depend on `phi`.

Old text:

```latex
the function $\nabla F$ vanishes only at $y^-$, an interior point of $I_F$, and at $y^+$, where $D^2F$ is invertible. This gives (I3).
```

Proposed text:

```latex
the function $\nabla F$ vanishes only at $y^-$, an interior point of $I_F$, and at $y^+$, where $D^2F$ is invertible. So $|\nabla F(y)|\ge c\min(1,|y-y^+|)$ on this set outside a small ball about $y^-$. If $c_1$ is small, the points $x$ in the last statement of (I3) are not in the preimage of this ball. This gives (I3). All constants depend only on $n$ and $s_1$, because up to a rotation $F$ depends only on $n$ and $s_1$, and because the maps $y$, $y^{-1}$ have the Lipschitz constant $1.01$.
```

### 17. TYPO - Line after Definition 4.1 (L237)

*Reason.* A volume is not a part of `Q_0`.

Old text:

```latex
The volume $|\Omega|$ is the part of $Q_0$ that is not covered by the islands.
```

Proposed text:

```latex
So $|\Omega|$ is the volume of the part of $Q_0$ that is not covered by the islands.
```

### 18. TYPO - Section 5, proof of (5.2) (L289)

*Reason.* In two consecutive lines `z` is a point of `U` (`|z| <= sqrt(n)/2`) and a number (`sqrt(n) s =: z`).

Old text:

```latex
By \eqref{eq:normalize}, $|\nu-e_Q|\le\sqrt n\,s=:z\le\frac14$. Lemma~\ref{lem:planes}(b) gives a plane $\Pi\ni\nu$ with an orthonormal basis $(u,\xi)$, $|u-e_Q|\le2z$. As $|H(u,u)-H(e,e)|=|H(u-e,u+e)|\le2|u-e||H|$ for unit vectors $u,e$, we get $\tr_\Pi D^2\varphi_Q\ge s^{3/2}-4zs=s^{3/2}-4\sqrt n\,s^2\ge\frac12s^{3/2}$.
```

Proposed text:

```latex
By \eqref{eq:normalize}, $|\nu-e_Q|\le\sqrt n\,s\le\frac14$. Lemma~\ref{lem:planes}(b) gives a plane $\Pi\ni\nu$ with an orthonormal basis $(u,\xi)$, $|u-e_Q|\le2\sqrt n\,s$. As $|H(u,u)-H(e,e)|=|H(u-e,u+e)|\le2|u-e||H|$ for unit vectors $u,e$, we get $\tr_\Pi D^2\varphi_Q\ge s^{3/2}-4\sqrt n\,s^2\ge\frac12s^{3/2}$; the last inequality is $s\le1/(64n)$.
```

### 19. TYPO - Sections 7.1 and 10.2 (L362, L578)

*Reason.* `in dependence of` is not English.

Old text:

```latex
Here $s_1>0$, and $\epsilon$ is chosen in dependence of $s_1$ as follows:
```

Proposed text:

```latex
Here $s_1>0$, and $\epsilon$ is the following function of $s_1$:
```

Old text:

```latex
We choose the $K_k$ one after the other, $K_k$ in dependence of $K_i$, $3\le i<k$.
```

Proposed text:

```latex
We choose the $K_k$ one after the other; the choice of $K_k$ depends on $K_i$, $3\le i<k$.
```

## Attempts to break the statements (all failed)

* Lemma 6.1: could the ridges destroy the trace for cubes Q' whose centre lies on a ridge? No: the plane is spanned by e_Q' and xi, and <u,e_2> = O(s) at every point, because the slope of the corrugation is O(s). The bad term is s^{3/16} s^2.
* Lemma 6.1: could a cell of type G(s^{7/8}) fail the upper bound? The Hessian there is 2 s^{9/8}, far below s^{7/8}.
* Lemma 7.1: gradient direction arbitrary, W close to the saddle: lambda_max + lambda_min >= (1/4) beta holds everywhere, also inside the island, so the direction of the gradient does not matter.
* Lemma 7.1, Step 3: near the origin the Hessian of psi is of size a s_1 eps^{-3/2} >> s_1, but it is Lipschitz with a constant that depends only on n, s_1; the only rough term is (1 + d_1 psi) D^2 phi_Q, and it is estimated relative to beta_W.
* Lemma 9.1: s -> 0 with fixed eps, and eps -> 0 with fixed s: the two conditions on X = log(1/s) are uniform.
* (9.1)/(10.2): near the saddle A_W is small, but A_W/l_W >= c_1 A_Q'/l_Q', so A_W l_W^{-2} even increases.
* Lemma 10.1: k = 3 is the worst case, (l_W/l_Q')^{k-2} <= rho_0 <= c_1/8.
* (P3): a ball B(y, tau/2) that enters an island cannot reach the minimum, because l_Q' >= c delta >> tau; a ball cannot come closer than tau/2 to a saddle.
* (P3), S_phi: cubes that stop because of small s_Q: s_f >= s_Q^3 >= delta^3, or (8.1) holds, which does not see s_W.
* n >= 3: there is no a priori bound in L^p, p > 1, for the gradient as in Remark 10.2; the gradient may grow like 1/l_Q, see (10.2). This is consistent with small |Omega|, since the integral of |grad phi| over Omega is bounded from below.

## Scripts (in /tmp/check/part1)

* `exponents.py`: exact bookkeeping of the exponents of Lemma 6.1, Lemma 9.1, Section 10.
* `corrugation.py`, `corrugation_hp.py`: Lemma 6.1 with explicit bump functions, s = 2^-40, ..., 2^-320, n = 3, 4.
* `island.py`: (7.1), (7.3)-(7.6), (I4) for n = 3, 4, 7. `integration.py`: corrugation + island + type G(s_W) near the saddle, 120 digits.
* `potential.py`: Lemma 9.1, one eps for all s. `patch_part1.py`: replacement texts, applied to a copy.

---

## Log of the reading (appended step by step)

### Step 0. First reading
Read L191-L630 twice. No fatal error seen in the first reading. Details follow.

### Step 1. Sections 3-5
* (3.1): | a/|a| - e | <= | a/|a| - a | + |a-e| = | 1-|a| | + |a-e| <= 2|a-e|. OK.
* lambda_max + lambda_min is 2-Lipschitz for the operator norm (Weyl). OK.
* Lemma 5.1(a): (zeta, zeta') is an orthonormal basis of Pi, H(zeta',zeta') >= lambda_min. OK.
* Lemma 5.1(b): b = <nu-e,xi>, projection to xi^perp fixes e, |nu-b xi-e| <= z, (3.1) gives 2z; <e,e_2>=0. OK.
* (5.1): |grad phi_Q - e_Q| <= s |z| <= s sqrt(n)/2; with s <= 1/(64n) this is <= 1/(128 sqrt n) < 1/2. OK.
* (5.2): z = sqrt(n) s <= 1/4; |H(u,u)-H(e,e)| <= 2|u-e||H| <= 4 z s = 4 sqrt(n) s^2 <= s^{3/2}/2 iff s <= 1/(64 n).
  Exactly the hypothesis. OK.

### Step 2. Section 6 (Lemma 6.1)
Script `part1/exponents.py` (exact fractions) and `part1/corrugation.py`, `corrugation_hp.py` (explicit bump functions,
exact Hessians, 60-150 digits, s = 2^-40 ... 2^-320, n = 3, 4, random Hessians with trace exactly s^{3/2}).
* (6.1): total variation of gamma' on a period is <= int |gamma''| <= 1+1 = 2, mean zero gives |gamma'| <= 1; |gamma| <= 1/2. OK.
* sigma w = s^{13/16} >= q_c; |D^k p| <= C_k s^{7/4}(sigma w)^{-k} = C_k s^{15/16}(sigma w)^{1-k}; slope s^{7/4}/w = s. OK.
* D^2 p = s^{7/4}[w^{-2} chi gamma'' e2xe2 + w^{-1} gamma'(..) + gamma D^2 chi]; coefficients s^{1/4}, s, s^{7/4}. OK.
* trace: on (xi,xi) matrices 2 and 3 vanish; on (u,u) they give chi s^{1/4} gamma'' <u,e2>^2 and 2 s gamma' <grad chi,u><u,e2>. Formula exact.
* errors: 4zs ~ s^2; s^{1/4} s^{-1/16} s^2 = s^{35/16}; s s^{-1/16} s = s^{31/16}; s^{7/4} s^{-1/8} = s^{13/8}. All > 3/2. OK.
* (R4): s^{23/8+3/16} = s^{49/16} <= s^3; (1/8) s^{35/8} >= s^{36/8}. OK.
* (R3): s_1 = s^{1/4} q_c in (s^{9/8}/2, s^{9/8}]; |E| <= C(s^{3/4}+s); 2 s^{9/8} <= s^{7/8}; s^{9/8}/4 >= s^{21/16}. OK.
* non-cells: sqrt(n) q_c <= sqrt(n) sigma^2 w <= sigma w; number of slabs <= C/w, width <= C sigma w; total C sigma = C s^{1/16}. OK.
* numerics: min trace / s^{3/2} = 0.93 ... 1.00 (needed: 0.5); |E|/s^{3/4} <= 0.72; all type conditions hold.

### Step 3. Section 7 (Lemma 7.1)
Script `part1/island.py` (explicit chi_0, C_0 = 6.19, n = 3, 4, 7, s_1 = s_2 and s_2/30, random phi_Q of type N(s_1, delta_0)).
* (7.1): k' = t mu, k'' = mu (eps^2 - t^2/2)/(t^2+eps^2), range (-mu/2, mu]. Checked by hand and by numerical differentiation. OK.
* (7.3): grad psi = a s_1 R k'(t) yhat, D^2 psi = a s_1 [k'' .. + (k'/t) ..]. OK. psi is smooth at 0 (function of |y|^2).
* Step 1: |zeta| <= (1.01) s_1 sqrt(n)/2; Dy = Id + e_1 zeta^t; y(U) contains B(0,0.4) (contraction on the ball of radius 0.45: 0.4+0.45/300 < 0.45);
  |y(z)| < 0.1 gives |z| < 0.1/(1-1/300) < 0.11. (I0) OK. (I5): D^k y = e_1 D^k phi_Q for k >= 2, coefficient d_1 F, |d_1 F| <= 1+2.49 <= 4. OK.
* (7.4): |y|<=R: max(b/2, s_1-b) >= max(s_1,b)/3 (cases b>=s_1, b>=2s_1/3, b<=2s_1/3). |y|>R: 1-2/40 = 19/20. OK. (Numerically the minimum is 1/2.)
* error terms: s_1/100; |d_1 psi||D^2 phi_Q| <= 2 s_1 R beta <= s_1 beta; (2x+x^2) beta <= 3 sqrt(n) s_1 beta with x = sqrt(n) s_1 <= 1.
  Sum <= (1/100 + 4 sqrt(n) s_1) beta <= beta/50. (7.5): 1/3 - 2/50 = 0.2933 >= 1/4. OK. (Numerically: error <= 0.0133 beta.)
* Step 3: the only non-Lipschitz quantity is D^2 phi_Q; oscillation <= 2 delta_0 s_1; factor |1+d_1 psi| <= 1+R beta_W, s_1(1+R beta_W) <= 2 beta_W;
  trace changes by at most 2*(4 delta_0 beta_W + C_3 c_1); 1/4 - 8/100 = 17/100 > 1/8. OK. Lip(Dy) <= sup|D^2 phi_Q|, no third derivatives needed. OK.
* Step 4: k' increasing on [0, sqrt2 eps], decreasing afterwards; max = sqrt2 3^{-3/4} eps^{-1/2} = 2.4816 T. Two solutions (t_-/eps = 0.263, t_+/eps = 15.906, for every s_1). OK.
* Step 5: F >= F(y^+) on the sphere |y| = R t_+, F(y^-) < F(y^+), h_F regular value. OK.
* Step 6: (I2), (I3) by compactness, constants depend on n, s_1 only because F depends on n, s_1 only (up to a rotation). OK.
* (I4): M_0 has eigenvalues a_1 (n-1 times), -a_2, a_2 < a_1/2 (numerically a_2/a_1 = 0.4941); perturbation (2/300+1/90000) a_1 < a_1/100; 0.99-0.51 = 0.48 >= 0.404. OK.

### Step 4. Integration test of Sections 6-8 (`part1/integration.py`, 120 digits)
Type G(s) -> corrugation -> one cell -> island, n = 3, 4, s = 2^-48, 2^-64, s_1 = s^{1/4} q_c (no rounding to S_1).
* cell: type N(s_1, 1e-11) (allowed 1/100). min(lambda_max+lambda_min)/s_1 = 0.98 (claimed >= 1/4). min S/s_1 = 0.98.
* saddle: eigenvalues/A_q = (-0.494, 1, 1[, 1]), |gradient| = 1e-121.
* Whitney cubes near q with omega <= eta^2/C_2^3: type G(s_W) with ONE xi for the whole cube, no violation.

### Step 5. Sections 8 and 9
* (W1): every point of Q\(I u {q}) lies in arbitrarily small admissible subcubes, sides are bounded by rho_0 l_Q, so maximal cubes exist; for l_W < rho_0 the
  parent has side 2 l_W <= rho_0, is a subcube of Q, is not admissible: dist(parent, I u {q}) < 2K l_W, plus diameter 2 sqrt(n) l_W. With (I2): volume <= C_2 (2K+2 sqrt n) rho_0 2^{-i}|Q|. OK.
* (W3): x_W is not in I, so (I3) applies; |x_W - q| >= K l_W; l_W <= 1 <= K. OK.
* (W2): C_2 omega <= (eta omega)^{2/3} iff omega <= eta^2/C_2^3. s_W^{3/2} A_W/l_W = eta. Lower bound: omega >= l_W/C_2. rho_0 <= c_1 needed for (I1). OK.
* Lemma 8.2: phi'' = -rho^{-3/2}/4, phi'/rho = rho^{-3/2}/2, sum rho^{-3/2}/4 >= 1/4. A_W = rho^{-1/2}/2 in (1/2, sqrt 2). OK.
* 9.1: s^{1/4}q_c(s) in (s^{9/8}/2, s^{9/8}]; N(s_1', d0/2) => N(s_1, d0): d0 s_1 (1/2 + d0/8 + 1/4) <= d0 s_1. OK.
* (9.1): cells/ridges: factors >= (1/2)*4 = 2 and <= (3/2)*(1/2) = 3/4. W: factors >= c_1/rho_0 >= 8 and <= C_2 rho_0 <= 1. OK.
* Lemma 9.1 Case 1: cell factor 2^{e/14} s^{e/16} <= s^{e/32} iff s <= 2^{-16/7}; ridge factor 2^{e/14} s^{-247e/112} <= s^{-5e/2} (33/112 to spare). 1/16-1/40 = 3/80 >= 1/32. OK.
  One eps for all s: the two conditions C' e^{-X/32} <= 1/128 and C' X e^{-X/32} <= 1/4 do not contain eps. Checked numerically (`part1/potential.py`): beyond the
  threshold of the text the inequality holds for all eps in (0, 1/100] and all X.
* Lemma 9.1 Case 2: 2/3 + 1/14 = 31/42 < 1; bracket f + (1-f)(1-c_1+C h) <= 1 - c_1/2 + C h; D^eps -> 1, h(eps) -> 0. OK.

### Step 6. Section 10
* Termination: active cubes of generation j have side <= 2^{-j}; A_J empty as soon as 2^{-J} < delta, so J <= 1 + log_2(1/delta) works. OK.
* (10.1): Q in P_J has s_Q < delta (then s_Q^{-e} > delta^{-e} >= delta^{-e/14}) or l_Q < delta; the other factor is >= 1 because s_Q <= 1, l_Q <= 1. Start: s_W >= c l_W^{2/3}
  gives sum_i C 2^{-i} 2^{i e 31/42} < infinity, uniformly in e <= 1/100. OK.
* (10.2): inherited by (9.1); for cells also when the cell is not a new cube, by (R1). OK.
* Lemma 10.1: factor 2 q_c^{k-1} <= 2 q_c^2 <= 1/2 after the corrugation; factor 4 (l_W/l_Q')^{k-2}/c_1 <= 4 rho_0/c_1 <= 1/2 after the island (needs k >= 3 and rho_0 <= c_1/8).
  K_k >= max(2 C_k, 2 P_k, start value), P_k depends on K_i, i < k only. So K_k does not grow with j. OK. (10.4) for k = 1, 2: (R1), type, (R2), (I3). OK.
* (P1): active cubes lie in active cubes of P_0, distance >= l_W >= delta from the boundary. OK.
* (P2), disjointness: checked for (a) cells with disjoint interiors, (b) nested cells: the smaller cell lies in an active W in W(Q'), dist(W, I u {q}) >= K l_W >= delta > 2 tau. OK.
* (P4): A_Q'/l_Q' in [l_Q'/2, 2 l_Q'^{-2}] in [c delta, C delta^{-2}] in [delta^5, delta^{-5}]; |D^3 phi| 2 tau <= C A_k tau/l_Q' <= C A_k delta^4. OK.
* (P3) derivatives: x in B(y,tau/2) may be in an island; then dist(x, boundary of I) < tau/2 because y is not in int I; collar version of (I3) applies; |x-q| >= tau/2. OK.
  log-Lipschitz argument is on a ball (convex) on which grad phi has no zero. OK.
* (P3) gradient: c delta tau <= A <= C/delta. OK. (P3) S_phi: three kinds of cubes and two kinds of boundary points; worst case ridge cube s_f = s_Q^3 >= delta^3, factor delta^{9/2}/4 >= delta^5. OK.
* Remark 10.2: Green, total mass 2 pi (1/2 - sqrt(8)/16) = 0.646 pi, kernel |y|^{-1} in L^{3/2}_loc, Hoelder 2/3 + 1/3 = 1. OK (wording "increases" is wrong).

### Step 7. Use of the profile in Part 2 (only a cross-check, not my part)
Lemma on the neighbourhoods of the islands, Cases A-C of the regular centres and the critical centres use only (P1)-(P4) as stated. No property of the profile is used that Definition 4.1 does not contain.
