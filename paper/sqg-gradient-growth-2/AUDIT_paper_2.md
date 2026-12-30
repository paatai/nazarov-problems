Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: paper/sqg-gradient-growth-2/main.tex, md5 cd4db5ad44f9a8dcdf571e31d04621f8 (commit df0d7c180), and main.pdf, md5 fd5613d414b04ab92bbb6bb94b6712c1, 13 pages. Started 2026-12-30 02:25 PT, finished 2026-12-30 02:50 PT. The report of the other auditor was not opened.

Theorems 1.1 and 1.2 are proved. No fatal issue. One major issue, which is not mathematical: the paper (and the sheet) attribute to Chen and Zhang a theorem in a form that they do not state. Five minor and four cosmetic issues. All replacement texts are written out; I compiled the paper with all of them (13 pages, no warnings about references).

# N165, paper audit 2 of 2: "Every power below one for the gradient growth in the critical surface quasi-geostrophic equation"

## 1. Statements

| statement | verdict | what I did |
|---|---|---|
| Theorem 1.1 | VALID | scaling with nu = D_2/pi, exponent 1-4 eps >= alpha; [L1, Theorem 3] needs non-zero data with mean zero: satisfied |
| Theorem 1.2 | VALID | all steps below; final gradient c kappa^(-1+2 eps) |
| (2.1), kernel bounds, order of constants | VALID | constants 1/2pi, killing rate 2/(pi x_1); no circular dependence (K before N, k_0, C_1) |
| Proposition 3.1 | VALID | all parts; also computed numerically for D = 24, 48 |
| Lemma 3.2 | VALID WITH FIX | issue 3 |
| Lemma 3.3 | VALID WITH FIX | issues 2, 3 |
| (3.1), (3.2), periodic background | VALID | symmetry (x_1+D, x_2+D_2), D_2/4D^2 >= kappa^(-eps/2) |
| Lemma 4.1 (no spectral gap) | VALID | (4.2) by integration along the leaves; (4.3), E_lambda, R_1, R_2 derived again; numerically J(h) >= 0 |
| Proposition 4.2 | VALID | Legendre transform, subgradient, commutators, exponents eps/4 and eps/5 |
| Lemma 5.1 | VALID | splitting f_1+f_2+f_3, antisymmetry, kappa^(eps/20) from Hoelder with 4 and 4/3; issue 8 is cosmetic |
| (6.2)-(6.5), time T, x_2^* | VALID | localization, V and g, (d_t+phi_* d_2)h = -phi_*' h |
| Lemma 6.1 (scaled 2x2 system) | VALID | matrix B entry by entry; numerically X_1(0)h/(x_1 r) in [0.988, 1.002] |
| Lemma 6.2, Lemma 6.3 | VALID | chain rule; near/far part; j = m uses the order m+2 |
| Proposition 6.4 | VALID | orders k_0-2n, domains D^(n), S_B, lower bound of b |
| Lemma 7.1 (new proof, read before by its author only) | VALID | both cases of S, constant 4aP_0, case e < 0 by reflection; numerically rho I^2/(a l P_0) <= 0.18 |
| Lemma 7.2 (new constant 1, read before by its author only) | VALID | d_1u_{*1} <= gamma s_1 on D^*; signs for e < 0; C_4 does not depend on C_1 |
| Lemma 7.3, Proposition 7.4 | VALID | strips S_m; five contributions; K/4-3C_0 >= 10 for K >= 40+12C_0 |
| Remark 8.1 | VALID | ODE for the maximum of the gradient; see optional item 1 |
| Abstract, Introduction | VALID WITH FIX | issues 1, 4, 5, 6, 10 |

## 2. Issues of the paper (old text, new text)

**Issue 1. Major (false statement about the work of others; no proof depends on it).** Place: Section 1.2, line 62 (first paragraph, last two sentences).

The sentence mixes two theorems of [CZ]. I read the full text of arXiv:2611.11705. The hyperbolic point behind a travelling dipole and the energy--Casimir argument with a coercive second variation belong to Theorem 1.1 (finite energy; the vorticity gradient grows faster than e^(c t^beta) for every beta < 1, but double exponential growth is not claimed). The double exponential growth is Theorem 1.2; there the vorticity is bounded but neither integrable nor square integrable, and the mechanism is the Bahouri--Chemin cross on the torus, transported to the plane. Also "In our problem it is not [coercive]" is not proved anywhere; what is true is that Section 4 does not use coercivity.

Old:

```latex
Recently Chen and Zhang \cite{CZ} proved double exponential growth of the vorticity gradient for the Euler equation on $\R^2$, at the hyperbolic point behind a travelling dipole, with an energy--Casimir argument in which the second variation is coercive. In our problem it is not.
```

New:

```latex
Recently Chen and Zhang \cite{CZ} constructed two smooth solutions of the Euler equation on $\R^2$ whose vorticity gradients grow fast for all large times. The first one has finite energy, and its vorticity gradient grows faster than $e^{ct^\beta}$ for all $c>0$ and $\beta<1$; it uses the hyperbolic point behind a travelling dipole, which is controlled by an energy--Casimir argument with a coercive second variation. The second one has a bounded vorticity that is not integrable, and its vorticity gradient grows double exponentially; it uses the hyperbolic point of the Bahouri--Chemin cross. Our stability argument in Section~\ref{s:2} does not use coercivity.
```

**Issue 2. Minor (a step that is false as written; the fix is one constant).** Place: Section 3, proof of Lemma 3.3, line 137.

The function q with the listed properties does not exist for large D. Put m = log q/(2 mu). From |q'| <= 3 mu q and |q''| <= C mu^2 q one gets |m'| <= 3/2 and |m''| <= C' mu; since m(R) = R and m'(R) = 1, m(R+s) >= R+s-C' mu s^2. The text asks for m(R+s) <= R+1-s; for s = 1 this gives C' mu >= 1, which is false because mu = c'/D. The bound beyond R is used only for convergence, so a constant factor does no harm. With the new text q exists: let m be concave with slope 1 up to R and slope -1 from R+1/mu on, |m''| <= C mu; then m(x) <= 2R+2/mu-x for x >= R, so q <= e^4 e^(2 mu(2R-x_2)).

Old:

```latex
$q\le e^{2\mu(2R+1-x_2)}$ for $x_2\ge R$
```

New:

```latex
$q\le Ce^{2\mu(2R-x_2)}$ for $x_2\ge R$
```

**Issue 3. Minor (a range is missing).** Place: Section 3, proof of Lemma 3.2 (line 130) and of Lemma 3.3 (line 137).

The lower bound c x_1 log D is stated for x_1 <= A/2, and psi >= 2 is known for x_1 >= A. But the conclusion (the set where psi < 2 lies in a strip of the width C/log D) needs also A/2 < x_1 < A. The same estimate holds there: for 0 < x_1 <= A <= y_1 <= D/4 the kernel of Lambda^{-1} on functions of x_1 is (1/pi) log[(T+t)/(T-t)] with t = tan(pi x_1/2D), T = tan(pi y_1/2D), and this is >= (2/pi) t/T >= c x_1/y_1.

Old (1):

```latex
For $0<x_1\le A/2$, we have
```

New:

```latex
For $0<x_1\le A$ we have
```

Old (2):

```latex
for $x_1\le\frac A2$; so there
```

New:

```latex
for $x_1\le A$; so there
```

**Issue 4. Minor (description of the older paper).** Place: Section 1.3, line 69, first sentence.

[L1] (version 3, end of its Section 1) gives two reasons for the exponent 2/3, not three: fluid from the jumps of the steady state comes back, and the dissipation changes the values on both sides of the front, of which the argument tolerates only a very small change. A growth of errors by the factor e^{sigma t} is not named there; on the contrary, the main functional of [L1] decays like e^{-lambda t}.

Old:

```latex
In \cite{L1} three effects limit the exponent to $\frac23$: the fluid of the front returns to the hyperbolic point, the viscous tail of the front disturbs its surroundings, and errors grow by the factor $e^{\sigma t}$ with the strain $\sigma$.
```

New:

```latex
The construction in \cite{L1} is limited to exponents below $\frac23$ for two reasons (see the end of Section~1 there): fluid from the jumps of the steady state returns to the hyperbolic point, and the dissipation changes the values on both sides of the front, while the argument tolerates only a very small change of these values.
```

**Issue 5. Minor (credit).** Place: Section 1.2, line 62, third sentence.

[KN] is quoted for the compression of fronts at a hyperbolic point. That paper perturbs a stable shear flow and proves growth of high Sobolev norms (abstract and Remark 3 there, where the scenario of Denisov is contrasted with it); [L1] describes it correctly. [HK] does use a hyperbolic point.

Old:

```latex
see Constantin, Majda and Tabak \cite{CMT}; for the equation without dissipation see also Kiselev and Nazarov \cite{KN} and He and Kiselev \cite{HK}.
```

New:

```latex
see Constantin, Majda and Tabak \cite{CMT}. For the equation without dissipation He and Kiselev \cite{HK} used a hyperbolic point to construct solutions that become singular or have exponentially growing second derivatives, and Kiselev and Nazarov \cite{KN} obtained growth of high Sobolev norms near a stable shear flow.
```

**Issue 6. Minor (more than what is proved).** Place: Section 1.3, line 69.

Proposition 4.2 controls the distance only for t <= T_0 = C_0 l and under the hypothesis (2.2).

Old:

```latex
is controlled for all times.
```

New:

```latex
is controlled up to the time $C\ell$.
```

**Issue 7. Cosmetic.** Place: Section 6.2, line 296.

The sets D_lambda are defined for 1 <= lambda <= 2 only, but D_{1/2} is used in Section 7.3 and in Section 7.4.

Old:

```latex
a number that depends on $K$ and $\eps$). For $1\le\lambda\le2$ let
```

New:

```latex
a number that depends on $K$ and $\eps$). For $\frac12\le\lambda\le2$ let
```

**Issue 8. Cosmetic.** Place: Section 5, proof of Lemma 5.1, line 287.

Where Theta_b is patched together, psi_b <= 1 allows psi_infinity slightly above 1, and then Theta_b can be positive (exponentially small). On {psi_b <= 7/8} one has Theta_b <= 0 exactly, and all cut-offs live on {psi_b <= 13/16}.

Old:

```latex
\le b$ on $\{\psi_b\le1\}$
```

New:

```latex
\le b$ on $\{\psi_b\le\frac78\}$
```

**Issue 9. Cosmetic.** Place: References, line 508, [CEF2].

The paper has appeared.

Old:

```latex
preprint, arXiv:2312.11636 (2023).
```

New:

```latex
J. Funct. Anal. \textbf{289} (2025), no.~9, 111086; arXiv:2312.11636.
```

**Issue 10. Cosmetic.** Place: Section 1.3, line 69.

That the fluid does not return in the time C l is shown in Section 6.3 (the trajectories stay in D^*), not in Section 3.

Old:

```latex
does not return in the time $C\ell$ (Section~\ref{s:1}).
```

New:

```latex
does not return in the time $C\ell$ (Sections~\ref{s:1} and~\ref{s:4}).
```

## 3. The sheet N165 (sentences about this paper)

**Issue S1. Major (the same error as issue 1).** Place: sheet, Theorem A, paragraph Credit.

See issue 1.

Old:

```latex
Chen and Zhang \cite{CZ} (preprint, November 2026) prove double exponential growth of the vorticity gradient for the Euler equation on $\R^2$ at a hyperbolic point, also with an energy--Casimir argument, but with a coercive second variation.
```

New:

```latex
Chen and Zhang \cite{CZ} (preprint, November 2026) construct two solutions of the Euler equation on $\R^2$ with fast growth of the vorticity gradient: one of finite energy, at the hyperbolic point behind a travelling dipole, also with an energy--Casimir argument, but with a coercive second variation (growth faster than $e^{ct^\beta}$ for every $\beta<1$), and one with bounded, not integrable vorticity, at the hyperbolic point of the Bahouri--Chemin cross (double exponential growth).
```

All other sentences about this paper are correct: the statement of Theorem A; the viscous form with D_2 = kappa^(-eps+o(1)); the scaling to T^2; "not a statement on data that are bounded in C^1(T^2)"; the plane by step (vi) (the datum is odd, so it has mean zero); parts (i)-(v) of the proof in brief; the limit of the method; the record of the checks (blind reconstruction: level 2 proved, level 1 not done, as its report says); version 1, 13 pages. The sheet describes [KN] correctly. Remark for the integrator: the rows of README.md and REPORT.md for N165 still speak of alpha < 2/3 (correct for the older paper); they have to be changed when this paper becomes final.

## 4. Optional improvements

1. *Remark 8.1.* Constantin and Vicol state the bound for Schwartz functions (Theorem 2.5, Corollary 2.6 there); for periodic functions their Theorem 2.3 has an alternative. After "\cite{CV}" one can add: "(Corollary~2.6 there; the proof uses only that $\theta(\cdot,t)$ is bounded and smooth on $\R^2$, so it also holds for periodic functions)".
2. *Lemma 6.1, front zone.* "for $|X_2|\le1$ $X_1$ grows exponentially in $\tau$ at a rate $\ge c$" needs both parts of (c). One can add: "(since $X_1|X_2|\le Cs_1$, either $|X_2|\le s_1^{1/2}$ and $-u_{*1}\ge\frac12U_0(X_1)$, or $X_1\le Cs_1^{1/2}$ and $-u_{*1}\ge\frac12\varphi_*'(X_2)X_1$)".
3. *Lemma 7.2.* After "The exponent $C_4$ does not depend on $C_1$": "(the bounds of first order in Lemma~\ref{l:flow} do not depend on $C_1$)".
4. *Theorem 1.2.* The proof gives $\|\nabla\Theta_0\|_\infty\le C\log\ell$, which is stronger than $C\ell$; one could say so.
5. *Notation.* $p_s$ is the heat kernel in Section 2 and $p$ the functional in Section 7; $N$ is a Lipschitz constant in the proof of Proposition 3.1 and the number of iterations later.

## 5. References and credits

| reference | checked how | result |
|---|---|---|
| [KNV] | arXiv math/0604185 | the sentence "At this moment we do not know how sharp the upper bound (1) is" is reported correctly; bound C exp exp(CM) correct |
| [MX] | arXiv 0901.1368, Theorem 1.1 | correct: plane, single exponential |
| [L1], Theorems 1, 2, 3 | version 3, md5 fd7b1b40107199de638f3915a84ef0f6 | quoted correctly; the summary of its limits is not (issue 4) |
| [CZ] | arXiv 2611.11705, full text | misdescribed (issue 1) |
| [CEF1], Theorem 1.3(b) | arXiv 2211.16536 | exact: the version with super- and subsolutions; order 2s = 1 |
| [CEF2] | arXiv 2312.11636, data base | content correct; has appeared (issue 9) |
| [KN] | arXiv 1106.4591 | shear flow, not a hyperbolic point (issue 5) |
| [HK], [De] | arXiv 1903.07485, 0908.3466 | correct: odd-odd data, hyperbolic flow at the origin, blow-up or exponential growth of the second derivatives (Theorem 1.1); steady state cos x+cos y with hyperbolic points |
| [GL] | arXiv 2512.08816 | estimates (3.27), (3.28) and Theorem 1.1 found; the deduction "G is unbounded" is that of [L1], not repeated |
| [CV] | arXiv 1110.0179 | correct, see optional item 1 |
| [DKSV] | arXiv 1203.6302, data base | data correct; "follows from the method" is the statement of [L1], not repeated |
| [AAC], [CMT], [Dr], [HMRW], [KM], [McS] | data base only; full texts not opened | bibliographic data correct |

Volume, year and pages of all 16 journal articles agree with the data base of the publishers. Credits for the calibration, the energy-Casimir method and the wave activity are fair, and nothing known is claimed as new, as far as I can see.

*Formal points.* First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is the prescribed one; no other company or product names; no e-mail addresses; no undefined references; every label and every reference is used correctly. The paper compiles here without errors (one page 1.5 pt too high, as STATUS.md says).

*Deviations from the audited text.* A token comparison of main.tex with the audited proof (md5 c21b921b956a8ccd98573608d59ad23e) shows only the changes listed in STATUS.md. Deviations 1 and 2 there (new proof of Lemma 7.1, constant 1 in Lemma 7.2 and K >= 40+12C_0) are correct.

## 6. Own computations

Programs: n165_AUDIT_paper_2_2_code/steady.py and flow.py; numbers in the log below. They test Proposition 3.1, Lemma 4.1 (without weight), Lemma 6.1 and Lemma 7.1; no contradiction was found. The asymptotic regime of the theorem (powers of log 1/kappa against powers of kappa) cannot be reached numerically, so these are tests of the single inequalities only.

## Log
- 2026-12-30 02:25 PT: rules read, md5 confirmed.
- 02:28 PT, Sections 1 (statements), 2, 3 and Lemma 4.1 derived again. Scaling, kernels (constants 1/2pi, killing rate 2/(pi x_1) of the half-plane), monotone iteration, w_E, (a)-(d), Lemmas 3.2, 3.3, periodic background, calibration inequality (pair), (Rlow), R_1, R_2: correct. Issue noted: Lemmas 3.2/3.3 prove psi >= c x_1 log D only for x_1 <= A/2, the range A/2 < x_1 < A is used too.
- 02:29 PT, Proposition 4.2 derived again: (dual), (Alow), A' with subgradient, commutators, (ygr), final exponents (A(0) <= l^C kappa^(eps/2), delta = l^C kappa^(eps/4)): correct.
- 02:30 PT, Lemma 5.1 derived again (level sets, dissipation, splitting f_1+f_2+f_3, kernel on the torus, antisymmetrization, kappa^(eps/20), n >= C/eps, final disc): correct. Tiny point: "Theta_0 <= b on {psi_b <= 1}" is off by an exponentially small amount where Theta_b is patched; 7/8 instead of 1 is exact. Localization of Section 6 (loc), (Vg), (axes), data (datum): correct.
- 02:31 PT, Section 6 up to Lemma 6.2: (h), T, x_2^*; matrix B entry by entry (front zone: B_11 = O(e) because (d_s+u_*.grad)(x_1+h) = -phi_*'(x_1+h)+O(x_1^3+x_1^2 h); channel), first order, higher orders, last statement; (Grho); domains; Lemma 6.2: correct. (In the front zone with |X_2| <= 1 the growth rate >= c of X_1 also needs U_0(x_1) >= c x_1 when X_1 is of order 1; true by (c).)
- 02:32 PT, Lemma 6.3 (near/far splitting; j=m uses order m+2; v_1 by oddness), Proposition 6.4 (classes, orders k_0-2n, domains D^(n) -> D^(n+1), S_B, lower bound of b), Lemma 7.1 with the new proof (deviation 1 of STATUS.md: bathtub, set S where rho(s) >= rho/2, |x_1| <= h, rest I_2; case e<0 by the reflection x_1 -> -x_1): correct.
- 02:33 PT, evolution of p (I_1..I_4 from (loc), (Beq), u = U+v[w]), Lemma 7.2 (deviation 2 of STATUS.md: coefficient of p is 1; signs for e<0; C_4 independent of C_1), weight omega, Lemma 7.3 (strips S_m): correct.
- 02:34 PT, Proposition 7.4 (all five contributions; exponent K/4-3C_0 >= 10), end of the proof of Theorem 1.2, Section 8 (scaling, period 2 pi, M^alpha), Remark 8.1 (nonlinear maximum principle, ODE): correct. Issue noted: D_lambda is defined for 1 <= lambda <= 2 only, but D_{1/2} is used.
- 02:35 PT, quotations of [L1] (version 3, md5 fd7b1b40107199de638f3915a84ef0f6): Theorem 1 (alpha<2/3), Theorem 2 (exponent 2/3-10 eps, data bounded in C^1), Theorem 3 (non-zero, mean zero, |theta_0|<=M) are used correctly. To check: "three effects" (Section 1.3; [L1, end of Section 1] names two), and [KN] in the sentence on hyperbolic points ([L1] describes it as growth near a shear flow).
- 02:37 PT, sources opened: arXiv 2611.11705 (Chen, Zhang; full text): the travelling dipole and the energy-Casimir argument with coercive second variation belong to Theorem 1.1 (finite energy, growth faster than exp(c t^beta), beta<1); double exponential growth is Theorem 1.2, at the Bahouri-Chemin cross, vorticity bounded but not integrable. The sentences in Section 1.2 of the paper and on the sheet mix the two. arXiv 2211.16536, Theorem 1.3(b): sub/supersolution form, credit exact. arXiv 1106.4591 [KN]: perturbation of a stable shear flow, not a hyperbolic point.
- 02:38 PT, token diff of the paper against the audited constructor text (md5 c21b921b956a8ccd98573608d59ad23e): outside the introduction only the documented deviations; no transcription error.
- 02:42 PT, numerical tests (n165_AUDIT_paper_2_2_code/steady.py, flow.py). Steady flow by the monotone iteration for D = 24 and 48 (mesh 0.2): the iteration decreases on Q (up to 2e-14); d_2 psi >= 0 on H, d_1 psi >= 0 for 0<x_1<D/2; psi >= 2 on E with A = 2.6, 2.4; phi_*'(0) = 0.229, 0.266, phi_*' and U_0' >= 0. J(h) >= 0 for 400 random h each and for cut-off translates of psi_*. On the flow for D = 48, t = 30: X_1(0) h/(x_1 r) between 0.988 and 1.002 where X_1(0) <= 1/2, and d_1X_1 rho/rho_0 >= 0.98 (Lemma 6.1). First run of steady.py was wrong (oddness lost by rounding; corrected by projecting on odd functions).
- 02:47 PT, existence claims rechecked. Found: the function q in the proof of Lemma 3.3 cannot exist as described (|q''| <= C mu^2 q, |q'| <= 3 mu q and q = e^(2 mu x_2) up to R give log q(R+s)/(2 mu) >= R+s-C mu s^2, but the text asks for <= R+1-s; false at s = 1 for small mu). Harmless: use q <= C e^(2 mu (2R-x_2)). Sources opened: [MX] Theorem 1.1, [KNV] quotation, [CV] Theorem 2.3, 2.5, Corollary 2.6, [De], [HK], [KN], [CZ], [CEF1]; Crossref data of all 16 journal references: correct, except that [CEF2] has appeared (J. Funct. Anal. 289 (2025), no. 9, 111086). PDF: author, acknowledgments, no "??", no e-mail, 13 pages; labels and citations complete.
- 02:50 PT, all replacement texts inserted in a copy: compiles (13 pages, no undefined references); the sheet compiles, too. Report finished.
