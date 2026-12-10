# Audit of the paper `chemotaxis-bound`, version 7 (paper auditor 2)

## Header

- Problem N178. Title: "On $\gamma$-uniform $L^\infty$ bounds for a Fokker--Planck flow arising in chemotaxis-enhanced reactions".
- Audited files, as of commit 1308e224 (the later commit 4ac74b34 does not touch the folder):
  - `paper/chemotaxis-bound/main.tex`: md5 `e96199fa38f6b4045e7ffe9580a6bae6`, 2337 lines.
  - `paper/chemotaxis-bound/main.pdf`: md5 `2ca870cbec2572466080b4653ea3879f`, 60 pages.
  - `paper/chemotaxis-bound/STATUS.md`, section "Version 7" (file md5 `34cea0c52fcfdecc7e943e9a312a57f1`).
  - `paper/chemotaxis-bound/code/`:
    - `README.txt`, md5 `9404c55d6e617abd9c406ab6adaf72cb`;
    - the new folders `halftime_indep/` and `halftime_blind/`. All eleven md5s agree with STATUS, and the working tree of the folder is clean.
- Compared with version 6 FINAL: commit e364c265, `main.tex` md5 `1eef525f783712039711d283f998687e`.
- Record used:
  - `targets/chemotaxis-bound/AUDIT.md` (coordinator's verdict, seventh pass);
  - `constructor_G.md`, `audit_hostile_G.md`, `blind_statements_G.md`, `blind_reconstruction_G.md`;
  - the source `data/src/P126/main.tex`.
- Scripts: none written, and no folder `code_audit2_v7/` was created. The stored scripts were rerun from copies in `/tmp` (Section 5.12).
- The other auditor's report and folder were not opened. No git write command was run.

## Verdict: PASS WITH FIXES

The new material of version 7 is correct. I checked every step and every inequality of §§10.1–10.6, including the uniformity in $\gamma$:
- Theorem O;
- Lemmas 10.1(iii), 10.3, 10.4, 10.5 and 10.7;
- Proposition 10.8;
- Theorem P;
- Corollary Q;
- Proposition 10.11;
- Remark 10.12, as a conditional statement.

Other points:
- The † markers agree with the seventh-pass verdict.
- The credits to [KNRY] (Theorem 7.3 and the remark after it, item 4 of the remarks after Theorem 1.1) are given, with verbatim quotations.
- The build is clean and the formalities are satisfied.

Three passages need minimal, wording-level fixes:
- The abstract states the new lower bound without two hypotheses that it needs.
- One sentence in the proof of Lemma 10.3 asserts something false; the conclusion stays correct.
- Remark 10.10(a) attributes to all runs of item (h) a numerical range that only the runs of the blind reconstruction satisfy.

## Required fixes

### F1. Abstract, line 49: hypotheses of the new lower bound

Old:
```
For the chemotactic half-time $\tau_C$ of their reaction model with radial data we prove, in their notation,
```
New:
```
For the chemotactic half-time $\tau_C$ of their reaction model with radial data, $\rho_1(\cdot,0)$ of mass $M_0$ vanishing on $\{|x|<L/2\}$ and $L\ge8$, we prove, in their notation,
```

Reason: Theorem O assumes (S), which contains $\|\rho_1(\cdot,0)\|_1=M_0$, $\rho_1(\cdot,0)=0$ on $B_{L/2}$ and $L\ge8$. "In their notation" does not supply these hypotheses:
- In [KNRY] (source, l. 431–438) $\rho_1(\cdot,0)$ is only assumed to have mass at least $M_0$ in $B_L$ and mass $\ll M_0$ in $B_1$.
- The support condition $\{|x|\ge L/2\}$ appears there only for $\chi=0$ (l. 481–483).

Without it, the abstract's bound "for all values of the parameters" is false. Take radial data with all their mass $M_0$ in $\{1<|x|<2\}$. They satisfy the conditions of [KNRY] for every $L\ge2$. Under (1.6) and $\chi\gamma/\epsilon\ge c$, Theorem 1.1 of [KNRY] applied with $L=2$ bounds $\tau_C$ independently of $L$. The displayed lower bound, however, is at least $L^2/\max\{1,\gamma,\log(M_0/\theta)\}\to\infty$ as $L\to\infty$. The words "of mass $M_0$" make $M_0$ the total mass, as in Theorem O; in [KNRY] it is only a lower bound for the mass in $B_L$.

### F2. Proof of Lemma 10.3, line 1920: false intermediate assertion

Old:
```
The last expression is nonnegative, so $\int_{B_r}\rho_2(x,s)\,dx\ge\int_{B_r}g\,dx$ for all $r\ge0$,
```
New:
```
Since also $\int_{B_r}\rho_2(x,s)\,dx\ge0$, we get $\int_{B_r}\rho_2(x,s)\,dx\ge\pi\theta(\min\{r^2,1\}-\frac12)^+=\int_{B_r}g\,dx$ for all $r\ge0$,
```
The rest of the sentence (", where $g=\theta(\chi_{B_1}-\chi_{B_{r_1}})$ is the function of Section~\ref{sec:intro}.") is unchanged.

Reason: $\pi\theta(\min\{r^2,1\}-\frac12)<0$ for $r<r_1=2^{-1/2}$, so the assertion is false. The conclusion is right because $\int_{B_r}g=\pi\theta(\min\{r^2,1\}-\frac12)^+$, which is how the record states it:
- `constructor_G.md`;
- `audit_hostile_G.md` §6;
- Lemma C of `blind_reconstruction_G.md`.

### F3. Remark 10.10(a), line 2076: range of the numerical half-times

Old:
```
\numerical{} The computations in item~(h) of Section~\ref{sec:numerics} give $\tau_C$ between $0.27L^2/\gamma$ and $0.34L^2/\gamma$, also when $L^2/\gamma\ll1$,
```
New:
```
\numerical{} The runs of the blind reconstruction with $M_0=20\gamma$ in item~(h) of Section~\ref{sec:numerics} give $\tau_C$ between $0.27L^2/\gamma$ and $0.34L^2/\gamma$, also when $L^2/\gamma\ll1$,
```

Reason: only the main table of the blind reconstruction (`halftime_blind/n2_output.txt`: $M_0=20\gamma$, $\gamma\ge64$) gives $\tau_C\gamma/L^2\in[0.2724,0.3355]$. The other runs of item (h) are outside this range (the values follow from the $\tau_C$ quoted in item (h) and the stored outputs):
- The audit's runs (`out_coupled_radial.txt`, $L=16$) give $\tau_C\gamma/L^2=0.072$, $0.036$, $0.017$ for $\gamma=20$, and $0.371$ for $\gamma=40$.
- The blind's diffusive runs ($\gamma=64$, $L=32$) give $0.095$, $0.058$, $0.031$, $0.013$.

All three replacements were applied to a copy in `/tmp` and built with four pdflatex passes. The result had 0 errors, 0 warnings, 0 overfull or underfull boxes, 0 undefined references, and 60 pages. The same holds with the optional changes S1–S3 added.

## Optional suggestions

- **S1 (item (h), line 2178).** The sentence "Neither reaches the range $\gamma\ge\gamma_0$ of Theorem~\ref{thm:P}." is not checkable as written:
  - Line 2055 defines $\gamma_0$ only as some absolute constant $\ge1000$ satisfying two inequalities in terms of $\kappa_0$.
  - The blind runs use $\gamma=1024$ and $4096$.

  The conclusion is right for another reason. Those runs have $M_0=20\gamma$ and $\epsilon=\theta=1$, while $C_0\ge4\pi/\kappa_0>20$, so $a<0$. Suggested replacement:
  ```
  Neither satisfies the hypotheses of Theorem~\ref{thm:P}: the runs with $\gamma\ge1000$ below have $M_0=20\gamma$ and $\epsilon=\theta=1$, so that $a<0$, and the others have $\gamma<1000\le\gamma_0$.
  ```
- **S2 (abstract, line 49, after F1).** Theorems O and P also use $\supp\eta\subset B_2$ from (S), which [KNRY] do not assume: their $\eta$ is only $L^1$-close to $\chi_{B_1}$. This affects both the lower bound and the phrase "under their hypotheses, with a possibly larger constant in them". Suggested change: replace "with radial data, $\rho_1(\cdot,0)$ of mass" by "with radial data, $\rho_2(\cdot,0)$ supported in $B_2$, $\rho_1(\cdot,0)$ of mass".
- **S3 (proof of Theorem P, line 2059).** "and suppose that $\tau_C>T$." could read "and suppose that $\tau_C>T$ (otherwise $\tau_C\le T+1$ trivially)." This makes explicit why the conclusion "$\tau_C\le T+1$ as soon as (36)" holds in both cases.

## Checks performed

### 5.1 Build and formalities

- **Fresh build.** I ran four pdflatex passes of `main.tex` in a new directory under `/tmp`. The final log has:
  - 0 errors;
  - 0 LaTeX or package warnings (the only match of "warning" is the `infwarerr` package banner);
  - 0 overfull or underfull boxes;
  - 0 undefined references or citations.

  Passes 3 and 4 are silent, and the pdftotext output contains no "??". The document has 60 pages.
- **Comparison with the stored PDF.** The text extracted from the rebuilt PDF is identical to that of the stored `main.pdf`. The PDF md5s differ only through timestamps.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is on line 43, and `pdfauthor={Curated by Paata Ivanisvili}` on line 6. pdfinfo shows the same author.
- **Acknowledgment.** The acknowledgment sentence prescribed in ROLES.md appears verbatim and exactly once (line 2265). It is in the unnumbered subsection "Acknowledgments", before the bibliography.
- **Forbidden content.** No other company, laboratory or product names, e-mail addresses or affiliations occur (case-insensitive search). The only hit is "accompany".
- **Bibliography.** The two new entries are accurate:
  - [KS]: Krylov–Safonov, Izv. Akad. Nauk SSSR Ser. Mat. 44 (1980), no. 1, 161–175;
  - [Li]: Lieberman, *Second Order Parabolic Differential Equations*, World Scientific, 1996.

  The other entries are unchanged from version 6; [GJY] was already present.

### 5.2 Changes from version 6

A full diff against e364c265 gives the following changed regions:
- abstract (l. 49) and §1.4 (one sentence, l. 234);
- the new §1.8 (l. 337–387);
- §§1.10–1.11 (l. 400, 403, 405, 415–417);
- one sentence each in Remark 5.2 (l. 605), Remark 7.16 (l. 956) and after Corollary 9.20 (l. 1822);
- Section 10: (S5), the roadmap, Lemma 10.1(iii), the proof of Theorem O, and §§10.2–10.6, all new;
- Section 11: the code paragraph and item (h);
- §12.3, the sentences added in §12.4 and §12.5;
- the bibliography ([KS], [Li]).

Sections 2–9 are otherwise unchanged. The version-6 paragraph in §1.11 is kept (line 413).

### 5.3 Section 10.1

- **(S5) and $D$.** $D(t)$ equals the consumed mass of both species, and $D$ is continuous and nondecreasing. Hence $\tau_C>t$ whenever $D<\pi\theta/2$ on $[0,t]$.
- **Lemma 10.1(i) and (ii).** These are unchanged from version 6 apart from the bookkeeping: $\phi\ge e^{-\Lambda/8}$ on $B_2\times[0,t_\Lambda]$, $4\Lambda^2L^{-2}t_\Lambda\le\Lambda/16$, and $\Lambda e^{-3\Lambda/4}\le4/(3e)$.
- **Lemma 10.1(iii).** It keeps the reaction term in the weak form with $\psi=\phi$. Since $\rho_2(\cdot,s)$ vanishes outside $B_2$,
  $D(t)\le e^{\Lambda/8}\epsilon\int\!\!\int\rho_1\rho_2\phi\le M_0e^{-\Lambda/8}(1+4\Lambda^2L^{-2}t_\Lambda e^{-3\Lambda/4})\le2M_0e^{-\Lambda/8}$.
- **Proof of Theorem O.** I checked:
  - the identity $2\epsilon\theta M_0t_\Lambda e^{-\Lambda/8}=\epsilon\theta M_0L^2e^{-\Lambda/8}/(8(\omega\gamma+4\Lambda))$, which gives (A), and (iii), which gives (B);
  - the case analysis for $\Lambda=\Lambda_A$: $16\pi>1$, and $2>4/\pi$;
  - $\omega\gamma+4\Lambda_A\le(\omega+4)\Lambda_A$, since $\gamma\le\Lambda_A$;
  - the second statement with $\Lambda=\gamma$: $4\pi(\omega+4)\gamma e^{\gamma/8}$ and $\frac\pi4e^{\gamma/8}$.
- **Remarks in §1.8.** $\gamma>0$ suffices, since only $\Lambda\ge1$ is used. "The second entry is the smaller one when $\epsilon\theta L^2>2$" is correct.

### 5.4 Lemma 10.3 (mass comparison)

Apart from the sentence of F2, the proof is correct:
- **Concentration.** $\int_{B_r}\rho_2(s)\ge\theta\int_{B_r}\eta-D(s)$, so $g$ is less concentrated than $\rho_2(s)$ for $s\le t\le\tau_C$, using $D(\tau_C)=\pi\theta/2$.
- **Drift comparison.** This gives $\partial_r\Phi\le\partial_rH\le0$.
- **Frozen potential.** Freezing the potential at the time $t$ is the right way to use [KNRY, Proposition 4.2], whose hypothesis (4.5) is known only up to $\tau_C$.
- **Correction term.** It is $\le\frac12\|\rho_2(0)\|_1=\pi\theta\omega/2\le2\pi\theta$.
- **Representation.** $\tilde\rho=P_t\rho_1(\cdot,0)$ by Lemma 2.1(b).

### 5.5 Lemma 10.4 (arrival)

- **BESQ dimension.** For $|x|\ge1$, $R^2=|X|^2$ satisfies $d(R^2)=(4-\gamma/2)\,dt+2\sqrt2R\,dB$. This is BESQ of dimension $2-2\mu$, with $\mu=\gamma/8$, in the time $2t$, matching §8.1.
- **Gamma law.** Up to $\tau_1$ it coincides with a BESQ whose hitting time of $0$ has the law $|y|^2/(4G_\mu)$ [GJY]. So $\P(\tau_1\le s)\ge\P(G_\mu\ge|y|^2/(4s))$; the direction is correct.
- **Part (i).** It follows because $G_\mu$ dominates $G_1$ stochastically for $\mu\ge1$.
- **Part (ii).** Paley–Zygmund gives $\P(G_\mu\ge\mu/2)\ge\frac14\mu/(\mu+1)\ge\frac18$ when $|y|\le L$ and $s=4L^2/\gamma$.

### 5.6 Lemma 10.5 (trapping) and Remark 10.6

- **Step 1.**
  - $R=|X^z|$ is compared with the two-dimensional Bessel process [RY, Ch. IX, Thm 3.7], using $b\le1/r$, with both drifts extended below $\varrho/2$ by their common value. This gives $\P(T_\varrho\le\frac14)\ge p_0=\varrho^2e^{-(1+\varrho)^2}$.
  - The localization $X^w=w+\sqrt2W$ in $B_{r_1}$ gives the Dirichlet heat kernel floor $c_D>0$ on a compact set.
  - The strong Markov property is applied at $T_\varrho$.
- **Step 2.** $e^H\,dx$ is invariant, using only $\nabla e^H=e^H\nabla H$ and the uniqueness class of Lemma 2.1(b).
- **Step 3.** I checked the arithmetic:
  - $r_1^2-\varrho'^2=0.0775$;
  - $h(r)\le-\frac32(r-r_1)^2$;
  - $E_\gamma\le\pi\sqrt{8\pi/3000}+O(e^{-38})\le0.0916\pi$ for $\gamma\ge1000$;
  - $0.25-0.0775-0.0916\ge0.08$;
  - $c_3=0.08\pi c_4$.
- **Uniformity.** The bound is uniform in $u\ge\frac12$ and in $\gamma\ge1000$.
- **Remark 10.6.**
  - (a) states the credit and the source of $\log\gamma$ correctly.
  - (b) agrees with the record ($\gamma_1=16$, $c_3=0.004$).
  - The numbers in (c) are those of the stored outputs (Section 5.12).

### 5.7 Lemma 10.7, Proposition 10.8 and Remark 10.9

- **Equations (33)–(35).** I re-derived the flux formula, the equation for $u=2\pi r\rho_1$, and the rescaling $y=\gamma r$, $\tau=\gamma^2t$.
- **Coefficients.** On $(\frac14,\frac54)$: $|\beta|\le2$, $|\zeta|\le1+1/c$ (using $\epsilon\theta/\gamma^2=\epsilon/(\chi\gamma)\le1/c$), and $|\partial_r^2\Phi|\le3\gamma/2$. Hence $C_H(2+1/c)$.
- **Regularity.** $u\in W^{2,1}_{2,\mathrm{loc}}$, by (S1) and (S3).
- **Lemma 10.7.** It is the Krylov–Safonov inequality in a standard normalization, with the time gap.
- **Cylinders and chain.** The cylinders lie in $(\frac14,\frac54)\times[0,\infty)$ for $t_j\ge t'=\gamma^{-2}$ and $\gamma\ge12$. The chain $K_j\to K_{j+2}$ gives $\int_{t'}^{T+1}u\ge m/(2C_H\gamma)$.
- **Consumption.** With $m_*=4\pi(\log3)C_H\gamma/\epsilon$, (S5) gives $\rho_2\le\theta/3$ on $\frac12<|x|<1$. Then $D\ge\frac{2\theta}3\cdot\frac{3\pi}4=\frac{\pi\theta}2$, so $\tau_C\le T+1$.
- **Remark 10.9.** The heat-kernel counterexample to [KNRY, Lemma 8.2] is correct: the infimum bound is $(8\pi)^{-1/2}e^{-(d+2)^2/8}$, the integral lower bound is $c'd^{-3}e^{-d^2/8}$, and the ratio is $\le Cd^3e^{-(d+1)/2}$. The chain (8.8)–(8.9) of [KNRY] does start at $t_0=0$, against the lemma's hypothesis $t_0\ge\gamma^{-2}$.

### 5.8 Theorem P and Remark 10.10

- **Constants.** $2m_*+4\pi\theta\le\kappa_0C_0(\gamma/\epsilon+\theta)$, so $a'\ge a$.
- **Early slab.** $\Lambda=L^2\gamma^2/64-\omega\gamma/4\ge L^2\gamma^2/128$ and $t_\Lambda=\gamma^{-2}$.
- **Arrival and trapping.** The strong Markov property is applied at $\tau_1^y$, with $T-\tau_1^y\ge\frac12$, and gives (36).
- **First choice.** $\P\ge\frac18$; $\kappa_0M_0/2\ge m_*+2\pi\theta$ from $a'\ge0$; and $2e^{-\gamma^2/16}\le\kappa_0/2$.
- **Second choice.**
  - $a_0>0$, since $L^2\gamma^2/1024\ge\gamma^2/16>\log(4/\kappa_0)$.
  - $\P\ge e^{-a_0}$.
  - Both halves of $\kappa_0M_0e^{-a_0}$ are bounded as stated.
  - $a_0<a'$ implies $L^2/(4a_0)\le512\gamma^{-2}$.
- **Total.** $\frac32+512\gamma^{-2}\le2$.
- **Uniformity.** All constants are uniform in $\gamma\ge\gamma_0$.
- **Remark 10.10.** (b) agrees with `blind_reconstruction_G.md`:
  - $\gamma_0=64$, $C_0(c)=2000\max\{2\pi,14C_H(c)\}$, $a'=\min\{a,L^2\}$, $c=1/2048$;
  - (G1) and (G2), windows with $k\ge1$, and Lemma 10.3 applied once at $s+\frac12$;
  - $B\ge\max\{64,2C_0,\gamma_*\}$.

  For (a), see F3.

### 5.9 Corollary Q and the paragraph after it

- **(a).** $C_1=\log(C_0(1+\frac1c))$ and $a\ge\log(\epsilon M_0)-2\log\gamma-C_1$, from $\theta\le\gamma^2/(c\epsilon)$. Theorem P is used in the form $\tau_C\le L^2/\max\{\gamma/4,4a\}+2$, and both cases check:
  - if $\log(\epsilon M_0)\le\gamma$, then $\max\{\gamma/4,4a\}\ge Q/4$;
  - if $\log(\epsilon M_0)>\gamma$, then $4a\ge4\log(\epsilon M_0)-2(4\log\gamma+2C_1)\ge2\log(\epsilon M_0)\ge Q/4$, using $4\log\gamma+2C_1\le\gamma$.

  Also $a\ge0$ from $B\ge2C_0$, and $B_1(c)\ge\gamma_0$.
- **(b).** $\epsilon M_0\ge1$, $\max\{1,\gamma,8X\}\le8\max\{\gamma,X\}$ and $16(\omega+4)\le128$.
- **(c).** $\min\{2\log L,\log^+(2/(\epsilon\theta))\}\le K\log(\epsilon M_0)$.
- **(d).** $20\pi\le4\pi(\omega+4)$, $\omega\le4$, and $4L^2/\gamma+2\le6L^2/\gamma$ for $L^2\ge\gamma$.
- **The paragraph after Q.**
  - The extension to $e^{K\gamma}$ is correct, and so is the polynomial-regime statement with the qualifier "up to constant factors and the additive constant".
  - The conditions $L^2\ge Q$ and $L^2\ge\gamma\log\gamma$ are used correctly.
  - The comparison with Corollary E under $B\ge\max\{B(c),B_1(c)\}$ is correct.
  - The gap regime is described relative to $\max\{\epsilon M_0,e^\gamma\}$.

### 5.10 Proposition 10.11, §10.6 and Remark 10.12

- **Proposition 10.11.** It uses Lemma 10.3 at $t\le\tau_C$, Lemma 10.4(i) with $s=t-\frac12$, and Lemma 10.5. It needs only $\gamma\ge1000$ and the support hypotheses.
- **Remark 10.12.**
  - (a): the factor $L^2/a\asymp t$.
  - (b): I re-derived the conditional argument: $w\ge2$, Proposition 10.11 on $[s-w,s]$, $\lfloor w\rfloor$ unit intervals, and $D(s+1)\ge\pi\theta/2$. The statement is explicitly conditional on (T) and marked.
  - (c): the window is correct ($\epsilon M_0=B^2$, $\min\{N,N+\log2\}=N$); the "$+1$" only weakens the lower bound. It is marked, and "Granting (T)" is explicit.
  - (d): it is evidence only, and the quotation from [KNRY, Section 9] (source l. 3209) is verbatim.
- **§12.3.** It restricts Problem 12.4 to the gap regime. It describes the version-6 question and its answer accurately, and sets aside the case $L^2<\gamma$.

### 5.11 Consistency, credits and markers

- **Consistency.** The abstract (apart from F1), §1.4, §1.8, §§1.10–1.11, the added sentences in Remarks 5.2 and 7.16 and after Corollary 9.20, and Sections 11–12 agree with the theorems as proved. The half-time is described as open only in the gap regime, with the additive constant stated. Every statement depending on (T) is marked as conditional.
- **Credits.** The quotations from [KNRY] are verbatim against the TeX source. Their page numbers match the arXiv v1 text `data/pdf/P126.txt`:
  - item 4 after Theorem 1.1 (source l. 507; p. 5);
  - Theorem 7.3 and the remark after it (l. 2896, 2900; p. 41);
  - Lemma 8.2 (l. 3091–3100; p. 44);
  - the quotation in §12.5 (p. 6).

  Further:
  - The novelty statement in §1.11 matches the verdict: the arrival branch, the diffusive branch, Corollary Q(c),(d) and Proposition 10.11.
  - The account of the seventh pass in §1.11 matches `audit_hostile_G.md` (R1–R6, O1) and the verdict. This covers the blind's isolated packet and the findings on [KNRY, Proposition 4.3], (4.5) and Lemma 8.2.
- **Markers.** There are 33 uses of the † marker, as in STATUS. In Section 10 they are on:
  - Lemma 10.4 (l. 1933);
  - Proposition 10.8 (l. 2008);
  - Proposition 10.11 (l. 2096);
  - Remark 10.12(b) (l. 2112) and (c) (l. 2122).

  This matches the verdict: hostile-only for Lemma B1, Proposition P and Proposition T0, and conditional for Theorem T and its example. Theorem O, Lemma 10.5, Theorem P and Corollary Q are unmarked. These are two-pass statements; Q(d) follows from Theorem O and Q(a).

### 5.12 Numerics (stored outputs and short reruns only, per the owner directive)

- **Stored outputs against the text.** Every number in §1.8, Remark 10.6(c) and item (h) agrees with the stored outputs:
  - 0.4474, 0.4729 and 0.4828, constant for $u\in[0.5,5]$ and for starts at 1, 1.5 and 3;
  - 0.1732, 0.2664, 0.3256, 0.4023 and 0.4480, with $U=40,40,40,20,10$, and the equilibrium values 0.1729, 0.2670, 0.3256, 0.4023 and 0.4480;
  - $\tau_C=0.9189$, $0.4545$, $0.2229$, giving 0.0538, 0.0533 and 0.0522;
  - 2.3733 and 2.3735, with the lower bounds 0.078 (Theorem O) and 0.031, 0.023 (Theorem D(ii));
  - the mesh change of at most 1.3% (0.2200 against 0.2229);
  - $\tau_C\gamma/L^2\in[0.2724,0.3355]$, and $\tau_C=0.00524$;
  - 0.030, 0.036, 0.039 and 0.034.

  The setups described in item (h) match the scripts ($\omega=1.103$, $\eta$ on $B_{1.05}$, the $\sin^2$ profile, $L=32$).
- **Reruns.** I reran the stored scripts from fresh copies in `/tmp`, single-threaded:
  - `n1_trapping.py` (3.8 s), `n2_runs.py` (9.0 s) and `n2_diffusive.py` (1.2 s) reproduce their outputs byte for byte;
  - `coupled_radial.py` plus `--fine` (41.9 s) reproduces `out_coupled_radial.txt` byte for byte, after the two comment lines documented in the README.
  - `b2_trapping_ie.py` (about 5 minutes) was not rerun; its quoted values were checked against the stored file.

## Confirmation of revision 1

**PASS.** No remaining fix.

### Files checked

- `main.tex`: md5 `13ce2e312f5f0d09ec60ff0bbe5cda6a`, commit 751b0f38, 2337 lines.
- `main.pdf`: md5 `3e80436a5d4729a1555809be3a982a77`, 60 pages.
- `STATUS.md`: top section "Version 7, revision 1".

I compared `main.tex` with the pre-revision version (commit 1308e224, md5 `e96199fa38f6b4045e7ffe9580a6bae6`). The diff consists of exactly the 12 replacements listed in STATUS. They are on lines 49, 370, 415, 1920, 1980, 2059, 2076 (two), 2078, 2178 (two) and 2233, and no other line changed. The other auditor's report was not opened, and no git write command was run.

### (a) My fixes

- **F1 with S2 (line 49): applied verbatim.** The new text is "with radial data, $\rho_2(\cdot,0)$ supported in $B_2$, $\rho_1(\cdot,0)$ of mass $M_0$ vanishing on $\{|x|<L/2\}$ and $L\ge8$, we prove, in their notation,". The abstract now states the hypotheses of Theorem O that go beyond the setting of [KNRY].
- **F2 (line 1920): applied in equivalent wording, which is correct.** The new text is "Since also $\int_{B_r}\rho_2(x,s)\,dx\ge0$ and $\int_{B_r}g\,dx=\max\{\pi\theta(\min\{r^2,1\}-\frac12),0\}$, we get …".
  - $\int_{B_r}g=\pi\theta(\min\{r^2,1\}-\min\{r^2,\frac12\})$, which equals that maximum.
  - Together with the preceding inequality, this gives the claim for all $r\ge0$.
- **F3 (line 2076):** applied verbatim.
- **S1 (line 2178) and S3 (line 2059):** applied verbatim.

### (b) The other seven changes

None introduces an error or an overclaim.

- **Line 370 (§1.8).** [KNRY, Lemma 8.2] is "false as a statement about nonnegative solutions of equations of the form (8.6) with bounded coefficients".
  - This is exactly the scope of the counterexample of Remark 10.9, the heat equation with vanishing coefficients.
  - The wording agrees with Remark 10.9 and with §1.11.
  - Nothing is claimed about solutions of the system.
- **Line 415 (§1.11).** "The project notes and the role description" is correct. The packet listed in `blind_statements_G.md` (l. 3–5) and `blind_reconstruction_G.md` (l. 7–8) contains the note file and the role file, besides the files already named.
- **Line 1980 (Remark 10.6(c)).** The new sentence is supported by the stored outputs:
  - For $\gamma=32$, $64$, $256$ and $1024$, the blind's minimum over $u\in[\frac12,U]$ is attained at $u=0.50$. It matches the equilibrium mass to within $0.0006$: $0.2664$ against $0.2670$ at $\gamma=32$, and equal to four digits for the others.
  - For $\gamma=16$ the minimum is attained at $u=40$ ($0.1732$, against equilibrium $0.1729$), so excluding $\gamma=16$ is right.
  - The audit's values are the same to four digits for $u\in[0.5,5]$. At $\gamma=1000$ they agree with the equilibrium value $q/2\approx0.4475$ of `audit_hostile_G.md` §4.
  - "For every $\gamma$ it is far above the proved constants" refers to the computed values of $\gamma$, as the [Numerical.] context shows. These values are at least $0.17$, against the blind's $c_3=0.004$ (for $\gamma\ge16$) and the smaller $c_3$ of Lemma 10.5.
- **Line 2076 (Remark 10.10(a)).** "Besides the facts (S1)–(S5)" is accurate. The proof of Theorem P uses (S1) and (S3) (the latter from [KNRY, (3.5)]) for the regularity and the bounded drift, (S2) in Lemma 10.3, (S4) for radial symmetry, and (S5) for the consumption.
- **Line 2078 (Remark 10.10(b)).** $C_H(\max\{2,1+\frac1c\})$ is correct.
  - The blind defines $C_H(c):=C_H(K(c))$ with $K(c)=\max\{2,1+1/c\}$ (`blind_reconstruction_G.md`, l. 38).
  - Its Harnack lemma uses the same cylinders as Lemma 10.7 (l. 141–148).
  - The new form fits the paper's notation $C_H(K)$.
- **Line 2178 (item (h)).** "Independent of $\epsilon$ to within $10^{-4}$ in relative terms" holds: $|2.3735-2.3733|/2.3734=8.4\cdot10^{-5}$.
- **Line 2233 (§12.5).** "For radial data supported in $\{L/2\le|x|\le L\}$, under (1.6) with $B\ge B_1(c)$, Corollary~Q(a) gives …" is correct as a pointer to Corollary Q(a). Its other hypotheses are (S) and $\chi\gamma/\epsilon\ge c$. The sentence is more precise than before and claims nothing beyond Corollary Q(a).

### (c) Build

I ran four pdflatex passes in the fresh directory `/tmp/audit2v7/rev1_build_211536`. The final log has:
- 0 errors;
- 0 LaTeX, package or class warnings (the only match of "warning" is the `infwarerr` package banner);
- 0 overfull or underfull boxes;
- 0 undefined references, and no rerun request.

The pdftotext output contains no "??", and the document has 60 pages. Its text is identical to that of the committed `main.pdf`; the PDF md5s differ only through timestamps.

Formalities:
- pdfinfo shows the author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- Line 43 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and `pdfauthor` is identical.
- The prescribed acknowledgment sentence occurs exactly once (line 2265).
- No other company or product names, e-mail addresses or affiliations occur.
- The 33 † markers are unchanged.
