# Paper audit 1 of version 7: chemotaxis-bound (N178)

Paper: "On $\gamma$-uniform $L^\infty$ bounds for a Fokker--Planck flow arising in chemotaxis-enhanced reactions".
Auditor: paper auditor 1, 2026-12-10.

## Header

**Audited files** (commit 1308e224; the later commit 4ac74b34 does not touch `paper/chemotaxis-bound/`):

| file | md5 | notes |
|---|---|---|
| `paper/chemotaxis-bound/main.tex` | `e96199fa38f6b4045e7ffe9580a6bae6` | 2337 lines |
| `paper/chemotaxis-bound/main.pdf` | `2ca870cbec2572466080b4653ea3879f` | 60 pages |
| `paper/chemotaxis-bound/STATUS.md` | `34cea0c52fcfdecc7e943e9a312a57f1` | section "Version 7" (lines 1–142) |
| `paper/chemotaxis-bound/code/README.txt` | `9404c55d6e617abd9c406ab6adaf72cb` | |
| `code/halftime_indep/coupled_radial.py` | `a88e4b3000b2be418ed1029e3cd43580` | output `out_coupled_radial.txt` `92040f7f914a5018db97abe16b1d14e6` |
| `code/halftime_indep/b2_trapping_ie.py` | `2627863f54a68ac7e872ecaf9d18abb8` | output `out_b2_trapping_ie.txt` `af19c9da762687ae30ea3e5e28af60cc` |
| `code/halftime_blind/n1_trapping.py` | `34625067c6971f79a1920efb42c657a6` | output `n1_output.txt` `7c6119a68170bf15c50921ff13016c68` |
| `code/halftime_blind/n2_halftime.py` | `1b4086c582335852a4a39d7a13f59895` | used by the next two scripts |
| `code/halftime_blind/n2_runs.py` | `ea80915854fd37e9d34c985490f53080` | output `n2_output.txt` `e0654c6799a7d3f7b4732f87302c3867` |
| `code/halftime_blind/n2_diffusive.py` | `a3eeedb184530dfd14cc38a1f7ff41f7` | output `n2b_output.txt` `c02ff2f987bc83397b25bc10cf50be9a` |

**Compared with** version 6 FINAL (commit e364c265, `main.tex` md5 `1eef525f783712039711d283f998687e`), through the full diff
`git diff e364c265 1308e224 -- paper/chemotaxis-bound/main.tex` (320 insertions, 24 deletions; 15 hunks, all read).

**Records used**:
- `targets/ROLES.md` (`75d172d33b685f923181b853a76e43d5`).
- In `targets/chemotaxis-bound/`:
  - `constructor_G.md` (`a75da2795f9c4964ee1962a0efc9f1ff`), `audit_hostile_G.md` (`8537b7724c7253486bc89e9b56b2c842`);
  - `blind_statements_G.md` (`0d76b829c212002182ceef3ae25d0320`), `blind_reconstruction_G.md` (`0dd2ea709afb980624935ac3e1e1b177`);
  - `AUDIT.md` (`53ed055ea5c10b5c2a760a301048af18`, 277 lines, through "Coordinator's verdict, seventh pass").
- The source [KNRY]: `data/src/P126/main.tex` (`7b14e2c4b9a742e1d88a6a545486e276`) for statements, numbering and quotations, and
  `data/pdf/P126.pdf` (`cbdf1716bc2c46e52ce725f9aaf4ce08`, 52 pages) for the quoted page numbers.

I did not open `AUDIT_paper_2_v7.md` or the other auditor's folder, and I ran no git write command.

**Scripts**: none written; `code_audit1_v7/` was not created (the owner directive allows reproduction only, and none was needed).
- Reruns of all six seventh-pass commands of `code/README.txt` are in `/tmp/audit1_v7/rerun_20261210_205756/`. They ran from fresh copies of
  `halftime_indep/` and `halftime_blind/`, single-threaded (OMP, OPENBLAS, MKL and NUMBA thread counts 1, `PYTHONDONTWRITEBYTECODE=1`, nice 10).
- The clean rebuild is in `/tmp/audit1_v7/build_20261210_205923/`.
- A test build of the three required fixes is in `/tmp/audit1_v7/patched_210630/`.

Line numbers below refer to `main.tex` with md5 `e96199fa…`. Theorem, lemma and equation numbers are those of the compiled version 7, read
from the rebuilt `main.aux`; they match the numbering paragraph of STATUS.md.

## Verdict: **PASS WITH FIXES**

The new mathematics is correct. Each of the following holds as stated, and I checked every step and every displayed constant:
- the unmarked results: Theorems O and P, Corollary Q, Lemma 10.1(iii), Lemmas 10.3, 10.5 and 10.7;
- the results marked †: Lemma 10.4 and Propositions 10.8 and 10.11;
- the conditional statements of Remark 10.12(b) and (c).

The credit to KNRY Theorem 7.3 and the remark after it is fair, and the quotations are verbatim. The markers and the paragraph "Results added in
version 7" are accurate. The gap-regime failure is presented only conditionally. The formalities are clean, the four-pass rebuild has no error
or warning, and every stored output of the new code is reproduced byte for byte.

There are three required fixes. Each is a local change of wording that alters no statement, number, marker or numbering:
1. **F1.** One false intermediate sentence in the proof of Lemma 10.3; its conclusion is true.
2. **F2.** One overstatement in §1.8 about KNRY Lemma 8.2, which contradicts the paper's own Remark 10.9 and §1.11.
3. **F3.** One numerical range in Remark 10.10(a) attributed to all runs of Section 11 item (h), although it holds only for one family of them.

I applied F1–F3 to a copy and rebuilt with four pdflatex passes: 0 errors, 0 warnings, no overfull or underfull boxes, 60 pages, numbering
unchanged.

## Required fixes (exact replacements in `main.tex`)

### F1 — line 1920 (proof of Lemma 10.3): a false intermediate claim

Old:
```
The last expression is nonnegative, so $\int_{B_r}\rho_2(x,s)\,dx\ge\int_{B_r}g\,dx$ for all $r\ge0$,
```
New:
```
Since also $\int_{B_r}\rho_2(x,s)\,dx\ge0$ and $\int_{B_r}g\,dx=\max\{\pi\theta(\min\{r^2,1\}-\frac12),0\}$, we get $\int_{B_r}\rho_2(x,s)\,dx\ge\int_{B_r}g\,dx$ for all $r\ge0$,
```
**Why.**
- The "last expression" is $\pi\theta(\min\{r^2,1\}-\frac12)$, which is negative for $r<r_1=2^{-1/2}$.
- The conclusion is true:
  - $\int_{B_r}g=\theta\,|B_r\cap(B_1\setminus B_{r_1})|=\max\{\pi\theta(\min\{r^2,1\}-\frac12),0\}$;
  - and $\int_{B_r}\rho_2\ge0$.
- The write-up (constructor_G §1.3, (K1): "$\int_{B_r}g=\theta\pi(r^2-\frac12)^+$") and the blind reconstruction (Lemma C: "Also $\int_{B_r}\rho_2(t)\ge0$.
  Hence … $(\cdot)^+=\int_{B_r}g$") both have the correct step. The slip arose in the paper.
- The paper never uses the notation $(\cdot)^+$, hence the $\max\{\cdot,0\}$.
- The sentence continues unchanged with ", where $g=\theta(\chi_{B_1}-\chi_{B_{r_1}})$ is the function of Section 1."

### F2 — line 370 (§1.8): the claim about KNRY Lemma 8.2

Old:
```
which is false as stated (Remark~\ref{rem:lemma82})
```
New:
```
which is false as a statement about nonnegative solutions of equations of the form~(8.6) with bounded coefficients (Remark~\ref{rem:lemma82})
```
**Why.**
- KNRY Lemma 8.2 (TeX l. 3091–3100, PDF p. 44) is stated for "any non-negative solution to (8.6)". Here (8.6) is the specific equation with
  coefficients $\frac1r+\partial_rH$ and $-\frac1{r^2}+\partial_r^2H+\epsilon\rho_2$, where $H$ is the potential of the system.
- The counterexample of Remark 10.9 solves the heat equation, which is an equation *of the form* (8.6) with vanishing coefficients but not (8.6)
  itself.
- What is proved is therefore exactly what Remark 10.9 (l. 2049) and the paragraph "Results added in version 7" (l. 415) say. The §1.8 phrase
  "false as stated" is stronger and contradicts both.
- The replacement uses the wording of l. 415, which STATUS.md (discrepancy 4) also gives as the resolution.
- Whether the lemma fails for (8.6) with its actual coefficients is not shown and is not needed.

### F3 — line 2076 (Remark 10.10(a)): the numerical range is attributed to all runs of item (h)

Old:
```
The computations in item~(h) of Section~\ref{sec:numerics} give $\tau_C$ between $0.27L^2/\gamma$ and $0.34L^2/\gamma$
```
New:
```
The runs of the blind reconstruction with $M_0=20\gamma$ in item~(h) of Section~\ref{sec:numerics} give $\tau_C$ between $0.27L^2/\gamma$ and $0.34L^2/\gamma$
```
**Why.**
- The range holds for the eight runs of the main table of `halftime_blind/n2_output.txt` ($\tau_C\gamma/L^2=0.2724$ to $0.3355$). Item (h)
  reports it for those runs only.
- The other runs reported in item (h) lie outside it:

  | runs in item (h) | parameters | $\tau_C$ | $\tau_C\gamma/L^2$ |
  |---|---|---|---|
  | audit | $\gamma=20$, $L=16$ | $0.9189$, $0.4545$, $0.2229$ | $0.0718$, $0.0355$, $0.0174$ |
  | audit | $\gamma=40$, $L=16$ | $2.3733$, $2.3735$ | $0.371$ |
  | blind, $M_0=2(\gamma/\epsilon+\theta)e^a$ (`n2b_output.txt`) | $\gamma=64$, $L=32$ | $1.5129$, $0.9226$, $0.5029$, $0.2154$ | $0.095$, $0.058$, $0.031$, $0.013$ |

- Those runs are in the diffusive or arrival-limited regimes, so they do not contradict the conclusion that the additive constant is an
  artifact. But the sentence as written attributes the range to all of item (h).

## Optional suggestions

1. **l. 2076, Remark 10.10(a), first sentence.** "uses from [KNRY] only Propositions 4.2 and 4.3, through Lemma 10.3, and the mass equations
   (34) and (35)". The proof also uses the standing facts (S1)–(S3), which come from [KNRY, Theorem 3.3 and (3.5)], and [KNRY, (4.2)] inside
   Lemma 10.3. Possible addition: "…, and the mass equations (34) and (35), besides the facts (S1)–(S5);".
2. **l. 2082 and 2084, proof of Corollary Q.** $C_1:=\log(C_0(1+\frac1c))$ reuses the name of the constant of (1.7) fixed in Corollary E
   (l. 223). Rename it, e.g. to $C_2$ (four occurrences). The clash is harmless, since the proof does not use (1.7).
3. **l. 2233, §12.5.** "For radial data Corollary~\ref{cor:Q}(a) gives $\tau_C\le4L^2/\gamma+2$" omits the support assumption and (1.6) with
   $B\ge B_1(c)$. Possible wording: "For radial data supported in $\{L/2\le|x|\le L\}$, under (1.6) with $B\ge B_1(c)$, Corollary~\ref{cor:Q}(a)
   gives …".
4. **l. 1980, Remark 10.6(c), last sentence.** For $\gamma=16$ the minimum over $[\frac12,40]$ is attained at $u=U=40$ (`n1_output.txt`). So
   the outputs show only $\varphi(\frac12)\ge0.1732$, not that $\varphi$ is near equilibrium at the time $\frac12$. Possible wording: "So, for
   $\gamma\ge32$ and in the audit's runs, $\varphi$ is close to its equilibrium value already at the time $\frac12$; for every $\gamma$ it is far
   above the proved constants."
5. **l. 2178, item (h).** "independent of $\epsilon$ to four digits": $2.3733$ and $2.3735$ share four leading digits but differ in the fifth.
   "to within $10^{-4}$ in relative terms" would be exact.
6. **l. 415.** The list of files given to the blind reconstruction omits the project notes and the role file (`blind_statements_G.md` l. 4–6).
   Possible wording: "(the record of the first six passes, the project notes, version~5 of this paper, …)". This does not affect the stated
   independence from the seventh pass.
7. **l. 2078, Remark 10.10(b).** In the blind's notation, $C_H(c)$ means $C_H(\max\{2,1+\frac1c\})$ of Lemma 10.7. Writing it that way avoids
   confusion with the paper's $C_H:=C_H(2+1/c)$.

## Checks performed

### 1. Mathematics of §1.8 and Section 10

- **(S5).**
  - The exponential formula holds pointwise, since $\rho_1,\rho_2$ are continuous by (S1).
  - $D(t)$ equals the mass lost by each species. For $\rho_1$ this uses the weak form with $\psi=\zeta(\cdot/n)$.
  - $D$ is continuous and nondecreasing, and $\tau_C$ is characterized as stated.
- **Lemma 10.1 under (S), with $\gamma>0$.**
  - The proof never uses $\gamma\ge1$, only $\Lambda\ge1$, $L\ge8$, the support of $\rho_1(\cdot,0)$ and the drift bound.
  - For (iii), the weak form with $\psi=\phi$ keeps $\epsilon\iint\rho_1\rho_2\phi$, and $\phi\ge e^{-\Lambda/8}$ on $B_2\times[0,t_\Lambda]$, which contains
    $\operatorname{supp}\rho_2(\cdot,s)$.
  - Arithmetic: $4\Lambda^2L^{-2}t_\Lambda=\Lambda^2/(4\kappa)\le\Lambda/16$ and $\Lambda e^{-3\Lambda/4}\le4/(3e)$.
- **Theorem O and its proof.**
  - (A) is equivalent to $2\epsilon\theta M_0t_\Lambda e^{-\Lambda/8}<\pi\theta/2$, and (B) to $2M_0e^{-\Lambda/8}<\pi\theta/2$.
  - With $\Lambda=\Lambda_A$, either $e^{\Lambda_A/8}\ge\max\{1,\epsilon M_0L^2\}$ and $16\pi>1$, or $e^{\Lambda_A/8}\ge2M_0/\theta>4M_0/(\pi\theta)$.
  - $t_{\Lambda_A}\ge L^2/(16(\omega+4)\Lambda_A)$; the second statement is the case $\Lambda=\gamma$.
  - For $\gamma\ge1$ the theorem contains Theorem D.
  - "The second entry is the smaller one when $\epsilon\theta L^2>2$" is correct.
- **Lemma 10.3.** Correct apart from F1.
  - Bathtub inequality: $\int_{B_r}\rho_2(s)\ge\theta\int_{B_r}\eta-D(s)$.
  - Direction of KNRY Lemma 4.1: more concentrated gives the smaller $\partial_rH$. Hence $\partial_r\Phi\le\partial_rH\le0$ for $s\le t$.
  - KNRY Prop. 4.2 (TeX l. 1154–1170) with $H_1=\Phi(\cdot,\min\{s,t\})$ and $H_2=H$:
    - (4.4) holds with equality;
    - (4.5), $\partial_rH_2\ge\max_\phi\partial_rH_1$ "for all $t\ge0$ and $r>0$", holds for all $s$ because of the freezing.
  - The solution of (5.1) is $P_t\rho_1(\cdot,0)$ by Lemma 2.1(b).
  - $\rho_1\le\tilde\rho$ by comparison, since the absorption term makes $\rho_1$ a subsolution on $[0,t]$.
  - $\|\tilde\rho(t)-\rho_1(t)\|_1=D(t)$.
- **Lemma 10.4 (†).**
  - Squared Bessel identification of Section 8.1, Yamada–Watanabe uniqueness, $T_{1/2}\le T_0$.
  - Göing-Jaeschke–Yor law: $T_0\sim x/(2G_{1-\delta/2})$ with $\delta=2-2\mu$ and $x=|y|^2/2$.
  - $G_\mu=G_1+G'$ in law, so $\mathbb P(G_\mu\ge A)\ge e^{-A}$.
  - $A\le\mu/2$ when $s\ge4|y|^2/\gamma$, and Paley–Zygmund gives $\ge\frac14\mu^2/(\mu^2+\mu)\ge\frac18$ for $\mu\ge1$.
- **Lemma 10.5.**
  - Step 1:
    - the extended drifts agree at $\varrho/2$ ($H'=0$ on $[0,r_1]$) and are Lipschitz, so the comparison theorem [RY, IX.3.7] applies;
    - $p_0=\varrho^2e^{-(1+\varrho)^2}=0.0275$ for $\varrho=0.68$, since $\sqrt2W'_{1/4}$ has density $\pi^{-1}e^{-|x|^2}$;
    - Dirichlet heat-kernel floor $c_D>0$ on a compact set, and the strong Markov property at $T_\varrho$ with $\frac12-T_\varrho\in[\frac14,\frac12]$.
  - Step 2: $e^H\in L^1$ for $\gamma>8$, $\nabla e^H=e^H\nabla H$, uniqueness by Lemma 2.1(b).
  - Step 3:
    - $e^{-H(0)}\int_{B_{\varrho'}^c}e^H=0.0775\pi+E_\gamma$;
    - $h(r_1)=h'(r_1)=0$, $h''\le-3$, and continuity of $H$ at $r=1$;
    - $E_{1000}\le\pi\sqrt{8\pi/3000}+O(e^{-38})=0.09153\pi\le0.0916\pi$;
    - $0.25-0.0775-0.0916=0.0809\ge0.08$.
  - Remark 10.6(b): $e^{-25/8}/8=0.00549$, and $1-2^{2-\gamma/4}\ge\frac34$ for $\gamma\ge16$ gives $\ge0.004$. These are the blind's constants
    (blind_reconstruction_G §2).
- **(33)–(35).**
  - (33): drift bounds from the radial formula and $0\le\rho_2\le\theta$.
  - (34) and (35) are KNRY (8.3) and (8.6) with KNRY's $H$ read as $\Phi$ (TeX l. 3081–3085).
- **Lemma 10.7.**
  - This is the standard unit-scale Krylov–Safonov form, with sup over $(\tau_0-3,\tau_0-2)$ and inf over $(\tau_0-1,\tau_0)$, for nonnegative strong
    $W^{2,1}_{n+1}$ solutions ($n=1$) with bounded measurable $\beta,\zeta$.
  - Continuity follows from $W^{2,1}_2\subset C$ in one space dimension.
  - The citations [KS] and [Li, Ch. VII] are appropriate, and the bibliography entries are accurate.
- **Proposition 10.8 (†).**
  - Regularity: $\partial_t\rho_1=\Delta\rho_1-\nabla\rho_1\cdot\nabla\Phi+(\chi-\epsilon)\rho_1\rho_2\in L^\infty_{\rm loc}(L^2)$, so $u\in W^{2,1}_2$ away from $r=0$.
  - Flux bound (36).
  - Rescaled coefficients on $(\frac14,\frac54)$: $|\beta|\le(4+\gamma)/\gamma\le2$ and $|\zeta|\le\gamma^{-2}(16+\frac32\gamma)+\frac1c\le1+\frac1c$.
  - The choice of $a$ gives $r\in I\subset(\frac12,1)$ in all three cases.
  - Cylinders:
    - $Q$ corresponds to $(r_0\pm\frac2\gamma)\times(t_j-\gamma^{-2},t_j+3\gamma^{-2}]\subset(\frac14,\frac54)\times(0,\infty)$ for $\gamma\ge16$ and $t_j\ge\gamma^{-2}$;
    - the lower and upper cylinders are $I\times K_j$ and $I\times K_{j+2}$.
  - Chain: the $K_{j+2}$, $j<n$, are disjoint and lie in $(t',T+3\gamma^{-2})$, and the $K_j$ cover $(t',T)$.
  - Consequence: $\epsilon m_*/(4\pi C_H\gamma)=\log3$, and $D(T+1)\ge\frac{2\theta}3\cdot\frac{3\pi}4=\frac{\pi\theta}2$.
- **Remark 10.9.**
  - The quotation of Lemma 8.2 is verbatim.
  - Counterexample:
    - the future infimum is $\le(8\pi)^{-1/2}e^{-(d+2)^2/8}$;
    - on $(y_1,y_1+4/d)\times(1-16/d^2,1)$ the exponent is $\le d^2/8+2+O(d^{-2})$, so the past integral is $\ge c'd^{-3}e^{-d^2/8}$;
    - the ratio is $\le Cd^3e^{-(d+1)/2}$;
    - $d\ge4$ puts both windows inside $I'\times[0,1]$, and $w$ solves the heat equation for $t>t_0-\gamma^{-2}\ge0$.
  - The chain (8.8)–(8.9) starts at $k=0$, i.e. at $t_0=0$ (TeX l. 3129–3157).
- **Proof of Theorem P.**
  - Constants: $2m_*+4\pi\theta\le\kappa_0C_0(\gamma/\epsilon+\theta)$, so $a'\ge a$.
  - Early slab: $\Lambda=L^2\gamma^2/64-\omega\gamma/4$ gives $t_\Lambda=\gamma^{-2}$, and $\Lambda\ge L^2\gamma^2/128$ because $L^2\gamma\ge128\ge32\omega$.
  - Arrival and trapping: Lemma 10.3 is used only at $T<\tau_C$, together with the strong Markov property at $\tau_1^y$ and Lemma 10.5.
  - (37) together with Proposition 10.8 at $t'=\gamma^{-2}$.
  - First choice: $2e^{-L^2\gamma^2/1024}\le2e^{-\gamma^2/16}\le\kappa_0/2$.
  - Second choice:
    - $a_0>0$;
    - $\frac{\kappa_0}2M_0e^{-a_0}\ge2M_0e^{-L^2\gamma^2/1024}$;
    - if $a_0<a'$, then $a_0\ge L^2\gamma^2/2048$ and $L^2/(4a_0)\le512\gamma^{-2}\le\frac12$.
  - Final bound: $+\frac32+512\gamma^{-2}\le+2$.
- **Corollary Q.**
  - (a):
    - $M_0\ge\frac B2(\gamma/\epsilon+\theta)$ gives $a\ge0$;
    - $\gamma/\epsilon+\theta\le(1+\frac1c)\gamma^2/\epsilon$;
    - both cases of $\max\{\gamma/4,4a\}\ge Q/4$.
  - (b): $\log^+(2M_0/\theta)\le\log(\epsilon M_0)+\log^+(2/(\epsilon\theta))$ and $16(\omega+4)\le128$.
  - (c): $\log^+\min\{L^2,2/(\epsilon\theta)\}\le K\log(\epsilon M_0)$.
  - (d): $20\pi\le4\pi(\omega+4)$, and $4L^2/\gamma+2\le6L^2/\gamma$ for $L^2\ge\gamma$.
  - The paragraph after Corollary Q:
    - the $e^{K\gamma}$ form, since $Q\ge\gamma$;
    - the comparison with $\tau_D$ and with (1.7);
    - containment of Corollary E only for $B\ge\max\{B(c),B_1(c)\}$.
- **Proposition 10.11 (†).** As in the step "arrival and trapping", with $s=t-\frac12$; it needs only $\gamma\ge1000$ and the support hypothesis.
- **Remark 10.12 and §10.6.**
  - (a) is a heuristic, with the factor $L^2/a$ (the audit's R6).
  - (b) and (c) are stated only conditionally on (T) and carry †.
  - (d) is evidence.
- **Hypotheses of cited results.** I checked each against the source or the standard statement:
  - KNRY Theorem 3.3 and (3.5) for (S1)–(S3);
  - KNRY Lemma 4.1, (4.2) and Props. 4.2–4.3 (above);
  - KNRY (8.3) and (8.6);
  - Krylov–Safonov and Lieberman;
  - Göing-Jaeschke–Yor;
  - Revuz–Yor IX.3.7.

### 2. Credit and novelty

- **Quotations.** The quotations of item 4 after Theorem 1.1, of Theorem 7.3 with the remark after it, and of Lemma 8.2 are verbatim (TeX
  l. 507–508, 2895–2905, 3091–3100).
- **Page numbers.** The pages are 5, 41 and 44 in `data/pdf/P126.pdf`. The quotation from p. 6 in §12.5 is unchanged from version 6.
- **Removal of $\log\gamma$.** It is credited as "known in substance" and proved here, in §1.8 (l. 360–370), §1.11 (l. 403) and Remark
  10.6(a). This matches audit_hostile_G §10.
- **"Version 6 overlooked Theorem 7.3".** This is fair: the version 6 Problem 12.4, quoted in the diff, asked whether $\log\gamma$ is needed
  for $L^2<\gamma\log\gamma$ without citing Theorem 7.3.
- **"New as far as we can tell".** The list (l. 403) matches the audit's verdicts: the arrival branch of Theorem O, the diffusive branch of
  Theorem P, Corollary Q(c) and (d), and Proposition 10.11.
- **Tools.** The credits for the tools of Section 10 are appropriate.
- **Literature search.** The seventh-pass search is described neutrally, without names of products or companies.
- **Source of $\log\gamma$.** KNRY Theorem 6.7 (`thm:l1`), with $t_3=C(t_1+\dots)$ (TeX l. 2623–2640), is indeed where $\log\gamma$ enters the
  proof of Theorem 1.1 (Remark 10.6(a), §1.8).

### 3. Markers, §1.11, no overclaim

- **† marks.** † is on Lemma 10.4, Propositions 10.8 and 10.11, and Remark 10.12(b) and (c).
- **Unmarked results.** Each unmarked new result is covered by two independent checks or is a cited theorem:
  - Theorems O and P, Corollary Q(a)–(c), Lemma 10.5 and Lemma 10.1(iii) (the blind's (L3)) were proved by both checks;
  - Lemma 10.3 was checked by all three passes;
  - Lemma 10.7 is a cited theorem;
  - Corollary Q(d) follows directly from Theorems O and P.
- **Marker paragraph (l. 417).**
  - "The proof of Theorem P uses no other statement marked †" is correct: the identification of Section 8.1 is unmarked text.
  - "the explicit constants … were checked by the audit only" is correct.
- **[Numerical.] marks.** [Numerical.] is on the trapped-fraction sentence of §1.8, on Remark 10.6(c) and in Remark 10.10(a). Item (h) is
  unmarked, like items (a)–(g).
- **"Results added in version 7" (l. 415).**
  - All six required changes of the audit (R1–R6) and both wording points of O1 are present at the stated places.
  - What the blind was given matches blind_statements_G.md:
    - Theorem O with an unspecified constant and $\Lambda_A$ without 8 and 2;
    - Lemma 10.5;
    - Theorem P with unspecified constants;
    - Corollary Q(a)–(c).
  - What the blind proved matches its report.
  - Its access disclosure (§8 of its report) supports "saw no material of the seventh pass".
  - See optional suggestion 6 for the file list.
- **No overclaim on the gap regime.** The failure of the formula and of the belief in the gap regime is stated only conditionally on (T):
  - §1.8, end of l. 386;
  - Remark 10.12(b) and (c);
  - §12.3 and Problem 12.4.

### 4. Consistency

- **Passages read.** I read all of the following and found them consistent with the theorems:
  - the abstract;
  - the pointer at the end of §1.4 (l. 234);
  - §1.10;
  - the delay sentences in Remark 5.2 (l. 605), Remark 7.16 (l. 956) and after Corollary 9.20 (l. 1822);
  - the Section 10 introduction;
  - Section 11 (code paragraph and item (h));
  - §12.3 (retitled), Problem 12.4 and the paragraph after it;
  - §12.4 (l. 2230) and §12.5 (l. 2233; optional suggestion 3).
- **Half-time open only in the gap regime.** The half-time is presented as open only in the gap regime. The order for $L^2<\gamma$, where the
  bounds give $\tau_C=O(1)$, is explicitly "not pursued", which is consistent with "up to an additive constant" in the abstract and §1.8.
- **One inconsistency.** The only inconsistency found is F2.
- **Numbering.** The numbering paragraph of STATUS.md matches the aux file: Lemmas 10.3–10.5, Remark 10.6, Lemma 10.7, Proposition 10.8,
  Remarks 10.9–10.10, Proposition 10.11, Remark 10.12, equations (33)–(37), Problem 12.4, and Section 8.1 for the squared Bessel process.

### 5. Formalities

- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 43) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 6).
- **PDF metadata.** pdfinfo of the committed PDF: Author "Curated by Paata Ivanisvili", Creator and Producer empty, 60 pages. The running head
  keeps the case.
- **Acknowledgment.** The required acknowledgment sentence of ROLES.md occurs exactly once, verbatim, in the unnumbered Acknowledgments
  subsection: in `main.tex` (l. 2265) and in the pdftotext output.
- **Forbidden names.** A grep of `main.tex`, the PDF text, the STATUS v7 section, `code/README.txt` and the new code directories finds no other
  company, model or product name, no e-mail address, URL or affiliation. Matches in STATUS.md are only its statements that it checked this, and
  a quotation of the permitted sentence in an older section.
- **Bibliography.** [KS] is Krylov–Safonov, Izv. Akad. Nauk SSSR Ser. Mat. 44 (1980), no. 1, 161–175. [Li] is Lieberman, *Second Order
  Parabolic Differential Equations*, World Scientific, 1996. Both are accurate.
- **Clean rebuild.** Four pdflatex passes of `main.tex` in the fresh directory `/tmp/audit1_v7/build_20261210_205923/` gave:
  - 0 errors, 0 warnings (no "LaTeX Warning", package or font warning);
  - no undefined or multiply defined references or citations;
  - no overfull or underfull boxes;
  - 60 pages, and no "??" in the pdftotext output.
  - Its `pdftotext -layout` output is identical to that of the committed `main.pdf`. The md5 differs only through the build timestamp.

### 6. Numerics (reproduction only)

- **Byte identity with the seventh-pass code.** Each file of `code/halftime_indep/` and `code/halftime_blind/` is byte-identical (`cmp`) to
  its counterpart in `targets/chemotaxis-bound/code_hostile_G/` and `code_blind_G/`. The md5s agree with STATUS.md.
- **Reruns** (fresh copies, one thread):

  | command | wall time | result |
  |---|---|---|
  | `python3 n1_trapping.py` | | `n1_output.txt` identical |
  | `python3 n2_runs.py` | | `n2_output.txt` identical |
  | `python3 n2_diffusive.py` | | `n2b_output.txt` identical |
  | the three above together | 14 s | (STATUS: 3.8 + 9.0 + 1.2 s) |
  | `(python3 coupled_radial.py; python3 coupled_radial.py --fine)` | 41 s | identical to `out_coupled_radial.txt` from line 3 on; lines 1–2 are the stored comments that the script does not print |
  | `python3 b2_trapping_ie.py` | 306 s | `out_b2_trapping_ie.txt` identical |

- **Quoted numbers, checked against the outputs.**
  - §1.8 "between 0.44 and 0.49" and Remark 10.6(c): $0.4474$, $0.4729$, $0.4828$, the same at every $u\in[0.5,5]$ and for the three starting
    radii.
  - Blind trapping: $0.1732$, $0.2664$, $0.3256$, $0.4023$, $0.4480$; equilibrium $0.1729$, $0.2670$, $0.3256$, $0.4023$, $0.4480$;
    $U=40,40,40,20,10$.
  - Item (h), audit runs (fine mesh):
    - $\tau_C=0.9189$, $0.4545$, $0.2229$, so $\tau_C\log(\epsilon M_0)/L^2=0.05384$, $0.05326$, $0.05224$;
    - $2.3733$ and $2.3735$;
    - Theorem O bound $0.07839$, for which $\Lambda_A=\gamma=40$ because $8\log 20=24.0<40$;
    - Theorem D(ii) bounds $0.03147$ and $0.02298$.
  - Mesh change at most 1.3%: the largest is case 2, $0.2200$ against $0.2229$, i.e. 1.30% of the fine value. Cases 0, 1, 5 and 6 change by
    0.05%, 0.29%, 0.02% and 0.05%.
  - $\omega=1.103$.
  - Blind runs: $\tau_C\gamma/L^2$ from $0.2724$ to $0.3355$; $\tau_C=0.00524$ for $L=8$, $\gamma=4096$; and $\tau_Ca/L^2=0.030$, $0.036$,
    $0.039$, $0.034$ (stored $0.0295$, $0.0360$, $0.0393$, $0.0337$, from $\tau_C=1.5129$, $0.9226$, $0.5029$, $0.2154$).
  - The only misattribution is F3.
- **No new computation was made.**

## Confirmation of revision 1

Auditor: paper auditor 1, 2026-12-10. This section is appended to the report above (md5 `bcfd076956b896404d19f035b9de1f19`, lines 1–372
unchanged).

**Verdict: PASS.** No fix remains.

**Checked files** (commit 751b0f38, against the pre-revision commit 1308e224):

| file | md5 | notes |
|---|---|---|
| `paper/chemotaxis-bound/main.tex` | `13ce2e312f5f0d09ec60ff0bbe5cda6a` | 2337 lines; md5 as stated |
| `paper/chemotaxis-bound/main.pdf` | `3e80436a5d4729a1555809be3a982a77` | 60 pages, 978634 bytes; md5 as stated |
| `paper/chemotaxis-bound/STATUS.md` | `2ea3377354a50dfda2ae91dd966eb6e9` | top section "Version 7, revision 1" read |

- `git diff 1308e224 751b0f38 -- paper/chemotaxis-bound/main.tex` changes 10 lines in 9 hunks: l. 49, 370, 415, 1920, 1980, 2059, 2076,
  2078, 2178 and 2233. A character-level comparison of the old and new version of each changed line (in `/tmp/audit1_v7/rev1/`) shows the
  12 replacements listed in STATUS.md and nothing else. No line was added or removed, so the line numbers of this report still apply.
- I did not open `AUDIT_paper_2_v7.md`. I ran only read-only git commands (`log`, `show`, `diff`) and wrote no script in the repository. I
  made no computation: the numerical checks below read the stored outputs and the solver source.

### (a) My fixes

- **F1** (l. 1920), **F2** (l. 370) and **F3** (l. 2076): the new text of each occurs exactly once in the new `main.tex`, verbatim, and the
  old text no longer occurs. §1.8 and §1.11 now describe [KNRY, Lemma 8.2] in the same words.
- Optional suggestions 1, 3, 4, 5 and 7 are applied verbatim.
- Suggestion 6 is applied with the addition "and the role description". The addition is accurate: the packet of the blind reconstruction
  contained the role file in full (`blind_statements_G.md`, l. 3–5; `blind_reconstruction_G.md`, l. 7). The list in §1.11 now names every
  file of that packet.
- Suggestion 2 (renaming $C_1$) was not adopted; it was cosmetic.

### (b) The 12 changes

None introduces an error or an overclaim. Numbered as in STATUS.md:

1. **Proof of Lemma 10.3** (l. 1920): F1.
2. **§1.8** (l. 370): F2.
3. **Remark 10.10(a)** (l. 2076): F3. The range $0.27$–$0.34$ is that of the blind's runs with $M_0=20\gamma$ ($0.2724$ to $0.3355$).
4. **Abstract** (l. 49). The added hypotheses are the parts of (S) that the notation of [KNRY] does not already contain.
   - [KNRY] take $\rho_2(\cdot,0)=\theta\eta$ with $\eta$ radial and $\chi_{B_1}\le\eta\le1$, but do not bound its support, and they take
     $\rho_1(\cdot,0)\ge0$ smooth and decaying, with mass at least $M_0$ in $B_L$ (source, l. 424–439). (S) adds
     $\operatorname{supp}\eta\subset B_2$, $\|\rho_1(\cdot,0)\|_1=M_0$, $\rho_1(\cdot,0)=0$ on $B_{L/2}$ and $L\ge8$, and the abstract now
     states exactly these.
   - "For all values of the parameters" now refers to $\gamma,\epsilon,\theta,M_0>0$ and $L\ge8$, as in Theorem O.
   - The upper bound in the next sentence keeps its own hypotheses ("under their hypotheses", "for data supported in
     $\{L/2\le|x|\le L\}$"), which are those of Theorem P and Corollary Q. So the new clause does not understate them.
5. **Remark 10.10(a)** (l. 2076): "besides the facts (S1)--(S5)" (optional 1).
6. **§12.5** (l. 2233): optional 3. The sentence now carries the support and size hypotheses of Corollary Q. The remaining ones, (S) and
   $\chi\gamma/\epsilon\ge c$, are the setting of Theorem 1.1, with which the paragraph begins.
7. **Remark 10.6(c)** (l. 1980): optional 4.
   - In `n1_output.txt`, for $\gamma=32$, $64$, $256$ and $1024$, the minimum over $u\ge\frac12$ is attained at $u=0.50$ and lies within
     $0.0006$ of the equilibrium mass. For $\gamma=16$ it is attained at $u=40$.
   - The audit's values are the same for every $u\in[0.5,5]$.
   - So the restriction to $\gamma\ge32$ and the audit's runs is correct. "For every $\gamma$" is correct for the computed values, which
     are all at least $0.1732$.
8. **Item (h)** (l. 2178): "independent of $\epsilon$ to within $10^{-4}$ in relative terms" (optional 5).
   - `coupled_radial.py` returns as $\tau_C$ the first grid time $t=k\,dt$ at which the consumed mass reaches $\pi\theta/2$ (its l. 68–73).
     The fine mesh has $dt=10^{-4}$.
   - So the stored values $2.3733$ and $2.3735$ are exact grid times, two steps apart, with relative difference
     $2\cdot10^{-4}/2.3733=8.4\cdot10^{-5}<10^{-4}$. Rounding does not affect the statement.
9. **§1.11** (l. 415): optional 6; see (a).
10. **Remark 10.10(b)** (l. 2078): optional 7. Lemma 10.7 defines $C_H(K)$ for coefficients with $|\beta|,|\zeta|\le K$, and the blind's
    coefficient bounds are $2$ and $1+\frac1c$, so its constant is $C_H(\max\{2,1+\frac1c\})$. The paper's own proofs use the larger
    argument $2+\frac1c$ (l. 2008, 2055); the two are consistent.
11. **Item (h)** (l. 2178): "Neither satisfies the hypotheses of Theorem~P: …".
    - The runs of item (h) with $\gamma\ge1000$ are the blind's runs with $\gamma=1024$ and $4096$. They have $M_0=20\gamma$ and
      $\epsilon=\theta=1$.
    - In the proof of Theorem P, $C_0=\max\{8\pi(\log3)C_H,4\pi\}/\kappa_0$ with $\kappa_0=c_3/8\le\frac18$, since $c_3$ bounds a
      probability. So $C_0\ge32\pi>20$, and $a=\log\big(20\gamma/(C_0(\gamma+1))\big)<0$.
    - The other runs have $\gamma\in\{20,40,64,256\}$, and the proof takes $\gamma_0\ge1000$ (l. 2055).
    - The sentence is correct. It is also more precise than the old "Neither reaches the range $\gamma\ge\gamma_0$", which was not
      guaranteed for $\gamma=1024$ and $4096$, since $\gamma_0$ is only known to be at least $1000$.
12. **Proof of Theorem P** (l. 2059): "(otherwise $\tau_C\le T+1$ trivially)". This is correct: the proof concludes
    $\tau_C\le T+1=s+\frac32$ (l. 2063), and the insertion covers the case $\tau_C\le T$, which "suppose that $\tau_C>T$" had left implicit.

### (c) Clean build

Four passes of `pdflatex -interaction=nonstopmode` on the new `main.tex` (md5 checked) ran in the fresh directory
`/tmp/audit1_v7/build_rev1_211520/`, each with exit status 0. The final pass and `main.log` show:

- 0 errors and 0 warnings; the only match of "warning" is the banner line of the package infwarerr;
- no undefined references or citations;
- no overfull or underfull boxes;
- 60 pages (978634 bytes), and no "??" in the pdftotext output.

The `pdftotext -layout` output is identical to that of the committed `main.pdf`. The two PDFs have the same length and differ in 72 bytes,
all in CreationDate, ModDate and the derived /ID.

The first pass has one overfull box (3.66 pt, l. 2078–2079) while the references are still undefined. The build of the pre-revision version
has the same box in its first pass, and it disappears from the second pass on.

### Formalities

- The author line (l. 43) and `pdfauthor` (l. 6) are unchanged. pdfinfo of the rebuilt PDF gives Author "Curated by Paata Ivanisvili", with
  Creator and Producer empty.
- The required acknowledgment sentence occurs exactly once in `main.tex` and once in the PDF text. The only matches of the name grep are
  inside that sentence, as before the revision.
- The added text contains no name, e-mail address, URL or affiliation.
