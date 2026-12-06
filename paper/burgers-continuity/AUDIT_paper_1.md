# Audit of `paper/burgers-continuity/` (Paper Auditor 1)

**Paper.** *On a question of Kiselev, Nazarov and Shterenberg: continuity in $H^r$, $0<r<\frac12$, for the critical fractal Burgers equation*, curated by Paata Ivanisvili. Source `main.tex` (654 lines), `main.pdf` (13 pages).

**Auditor.** Paper Auditor 1, working independently, 2026-12-06.

**Read.**
- `targets/ROLES.md`.
- The paper source and PDF, and `STATUS.md`.
- The verification record `targets/burgers-continuity/AUDIT.md`, and `NOTE.md`.
- For [KNS]: the TeX source `data/src/P046/main.tex`, the arXiv v1 text `data/pdf/P046.txt` and the journal version.
- The papers [AA] and Alibaud–Droniou–Vovelle.
- All scripts and outputs in `code/`.

**Not read.** Any other paper audit, or the target-level hostile and blind reports.

**Scratch.** `/tmp/audit1_build/`, with a fresh compile and my own numerical check `indep_check.py`. At most 2 cores were used.

---

## Summary

The paper answers the question in Remark 1 after Theorem 5.3 of Kiselev–Nazarov–Shterenberg (Dyn. PDE 5 (2008); arXiv:0804.3549). Let $u_0\in H^r(\mathbb T)$ be real with $0<r<\frac12$, and let $u$ be the solution of $u_t=uu_x-(-\Delta)^{1/2}u$ given by [KNS, Theorem 5.3]. Then:

- $u\in C([0,\infty);H^r)$;
- $\sup_t[u(t)]_r^2\le K_r[u_0]_r^2$, where $K_r=2^{1+2r}+\frac{3^{1+2r}}{2(1-2r)}+\frac{2^{3+4r}}{3}\le15+\frac{9}{2(1-2r)}$.

No boundedness of $u_0$ is assumed.

The proof works with $u_t+uu_x+\Lambda u=0$ and has these steps:

1. Three scalar properties of the equation:
   - $L^1$-comparison, used only with the constant $0$;
   - Galilean invariance, which gives the boosted comparison $\Phi_{u(t)}(h,\lambda)\le\Phi_{u_0}(h+\lambda t,\lambda)$;
   - the Oleinik bound $u_x\le1/t$.
2. A layer-cake splitting $[f]_r^2=\mathcal R(f)+\mathcal C(f)$ into a rarefaction part and a compression part.
3. $\mathcal R(u(t))$ is non-increasing.
4. A subdivision inequality.
5. A three-region bound for $\mathcal C(u(t))$, whose excess over $(1+1/M)^{1+2r}\mathcal C(u_0)$ tends to $0$ as $t\to0$.
6. A Hilbert-space lemma for continuity at $t=0$, and a restart argument for $t>0$.

**I checked every proof line by line and found no mathematical error.** In particular:

- The **corrected final step of the Oleinik proof (Lemma 3.5) is correct.**
- **Proposition 4.2 correctly identifies the [KNS] solution with the $L^1$-semigroup orbit.** This holds for every approximating sequence, every subsequence and every $p$, so the open uniqueness question of [KNS, Remark 2] does not interfere.
- All constants check, as do Theorem A and the **sharper bound $[u(t)]_r^2\le\mathcal R(u_0)+K_r\mathcal C(u_0)$**.

The other checks are also positive:

- **Quotation.** The quoted Theorem 5.3 and Remark 1 match the KNS TeX source (l. 2036–2063) verbatim and are correctly located.
- **References.** All 15 are accurate.
- **Novelty.** My literature search found no earlier answer to the question.
- **Extensions.** They are clearly labelled as not proved.
- **Build.** The paper compiles cleanly to 13 pages, and the metadata and the writing rule are in order.

**What remains is all wording**, with no change to any proof:

- One attribution is missing: the one-sided bound for fractal Burgers equations is [AA, Prop. 3.1].
- The [KNS] equation and page numbers belong to arXiv v1, while the bibliography cites the journal version.
- One sentence in the abstract is inaccurate.
- The numerical section is stated slightly more strongly than its data allow in three places.
- §9.2(3) gets an endpoint wrong.
- One sentence in the introduction claims more than Remark 3.3 shows.

My conclusions agree with the verification record (`targets/burgers-continuity/AUDIT.md`, verdict VERIFIED).

---

## FINAL VERDICT: **PASS WITH MINOR REVISIONS**

The six required changes below are local edits to wording. No proof needs to change, and none of them affects the validity of Theorem A.

---

## Required changes

### R1. Attribution of the Oleinik bound (l. 120 and l. 295)

[AA, Proposition 3.1] ("Oleĭnik's inequality") proves $\partial_xu(t)\le1/t$ in $\mathcal D'$ for entropy solutions of $u_t+(u^2/2)_x+(-\Delta)^{\lambda/2}u=0$ on $\mathbb R$, with $0<\lambda<1$ and bounded data. The proof applies the maximum principle to $\partial_xu_\varepsilon$ of a regularised solution, which is the same argument as Lemma 3.5. At present only [Ol] is cited for the one-sided bound.

- l. 120: replace `and \cite{Ol} for the one-sided bound.` by

```latex
and \cite{Ol} and \cite[Proposition~3.1]{AA} for the one-sided bound.
```

- l. 295: replace the sentence after Lemma 3.5 by

```latex
The one-sided bound is classical for the inviscid Burgers equation \cite{Ol}, and for entropy solutions of fractal Burgers equations with dissipation $(-\partial_{xx})^{\lambda/2}$, $0<\lambda<1$, it is proved by the same maximum-principle argument in \cite[Proposition~3.1]{AA}; the proof above uses only that $\Lambda$ satisfies the maximum principle of Lemma~\ref{lem:kernel}.
```

### R2. Version of [KNS] for equation and page numbers (l. 50 and l. 64)

The quotation and the numbers (79), (85), (95)–(97) and "p. 31" come from arXiv:0804.3549v1. I checked them against the TeX source and the arXiv text. The paper uses these numbers at l. 50–62, 85, 337 and 341.

The bibliography, however, cites the journal version, Dyn. PDE 5 (2008) 211–240. There the equations are numbered (80), (86) and (96)–(98), and Remark 1 is on p. 237. Theorem, lemma and remark numbers are the same in both versions.

- l. 50: replace `which is equation (79) of \cite{KNS}, and the main result` by

```latex
which is equation (79) of \cite{KNS} (we use the numbering of arXiv:0804.3549v1; in the journal version, (79), (85) and (95)--(97) are numbered (80), (86) and (96)--(98), and the numbering of theorems, lemmas and remarks is the same), and the main result
```

- l. 64: replace `(p.~31 of the arXiv version)` by

```latex
(p.~31 of arXiv:0804.3549v1; p.~237 of the journal version)
```

### R3. Abstract (l. 39): "The proof uses no energy estimate."

This is not accurate. Lemma 3.1 is the $L^2$ energy inequality. It is used in Lemma 4.1(b) and Proposition 4.2(c), and Theorem 8.2(c) uses Proposition 4.2(c). Replace it by

```latex
Apart from the elementary bound $\|u(t)\|_{L^2}\le\|u_0\|_{L^2}$, the proof uses no energy estimate.
```

A shorter alternative is "The proof uses no energy estimate in $H^r$."

### R4. Numerics (l. 85, l. 585 and the caption at l. 589)

**(a) l. 85.** The experiments use $\nu>0$, and for $r\ge0.4$ they are not converged in $\nu$, so they are evidence rather than proof. Replace `numerically it is not (Section~\ref{sec:numerics})` by

```latex
the experiments of Section~\ref{sec:numerics} indicate that it is not
```

**(b) Sampling times, l. 585 and caption l. 589.** `code/amplification.py` takes the maximum over $t=0$ together with the 48 times $t=kt_s/8$, $1\le k\le48$. The text says "48 equally spaced times in $(0,6t_s]$", which excludes $t=0$, yet the text also says that the value $1.0000$ means the maximum is attained at $t=0$. In both places replace `over $48$ equally spaced times in $(0,6t_s]$` by

```latex
over $t=0$ and the $48$ times $t=kt_s/8$, $1\le k\le48$,
```

**(c) Convergence in $\nu$, l. 585.** From `code/amplification_A10.txt` and `code/amplification_A40.txt`, halving $\nu$ and doubling $n$ changes the tabulated maxima by these amounts:

| $r$ | $\le0.3$ | $0.4$ | $0.45$ | $0.48$ |
|---|---|---|---|---|
| change | $\le0.0195$ | $0.064$ | $0.118$ | $0.168$ |

"For $r$ close to $\frac12$" should say explicitly that this includes $r=0.4$. Replace `Halving $\nu$ changes the tabulated values by less than $0.02$ for $r\le0.3$ but by up to $0.17$ for $r=0.48$ (the values increase), so for $r$ close to $\frac12$ they are not converged in $\nu$` by

```latex
Halving $\nu$ and doubling $n$ changes the tabulated values by less than $0.02$ for $r\le0.3$, but by up to $0.06$, $0.12$ and $0.17$ for $r=0.4$, $0.45$ and $0.48$ (the values increase), so for $r\ge0.4$ they are not converged in $\nu$ and should not be read as values for $\nu=0$
```

Also add at the end of the caption:

```latex
For $r\ge0.4$ the values are not converged in $\nu$ (see the text).
```

### R5. §9.2(3) (l. 571): the endpoint $s=\frac32-2\alpha$ is already known

[KNS, Theorem 6.1] (arXiv v1, p. 33) states: for $\alpha>\frac12$ and $u_0\in H^s$ with $s\ge\frac32-2\alpha$, $s\ge0$, there is a global solution in $C([0,\infty),H^s)$. So the open range is $0<r<\frac32-2\alpha$, not $0<r\le\frac32-2\alpha$. Replace `continuity in $H^s$ for $s>\frac32-2\alpha$ follows from \cite[Theorem~1.1]{KNS}, so the question is of interest for $\frac12<\alpha<\frac34$ and $0<r\le\frac32-2\alpha$` by

```latex
continuity in $H^s$ for $s\ge\frac32-2\alpha$ follows from \cite[Theorems~1.1 and~6.1]{KNS}, so the question is of interest for $\frac12<\alpha<\frac34$ and $0<r<\frac32-2\alpha$
```

### R6. Introduction (l. 98): "is false for $c\ne0$ (Remark 3.3)"

Remark 3.3 correctly says "need not be non-increasing", but it gives an example only for $c=1$. The introduction's sentence reads as a claim for every $c\ne0$. Do one of the following.

- **Weaken the sentence.** Replace `is false for $c\ne0$` by `can fail for $c\ne0$`.
- **Keep the sentence and add the general example** at the end of Remark 3.3:

```latex
The same computation with $v_0=\operatorname{sgn}(c)\cos2\pi x$ and $u_0=c+v_0+\frac{|c|}{10}\sin2\pi x$ gives $I'(0^+)=\frac95|c|>0$ for every $c\ne0$.
```

I checked this computation:
- $w(\cdot,0)-c=\frac{|c|}{10}\sin2\pi x$ is positive exactly on $(0,\frac12)$;
- $a(0,0)=\frac c2+\operatorname{sgn}c$ and $a(\frac12,0)=\frac c2-\operatorname{sgn}c$;
- $w=c$ at both endpoints, so the boundary term is $2|c|$;
- $\int_0^{1/2}\Lambda w(x,0)\,dx=\frac{|c|}{5}$.

---

## Optional suggestions

- **O1 (l. 120).** "the positivity of $\Lambda$ on which they rest" is not quite right, because (ii) uses only translation invariance and $\Lambda1=0$. Suggested wording: "the positivity and the maximum principle of $\Lambda$, on which (i) and (iii) rest".
- **O2 (state the sharper bound for (1.1) as well).** The map $u\mapsto-u$ exchanges the two parts: $\mathcal C(-f)=\mathcal R(f)$. So for the solution of (1.1) the sharper bound reads $[u(t)]_r^2\le\mathcal C(u_0)+K_r\mathcal R(u_0)$. Saying so after Theorem A saves the reader the translation.
- **O3 (Prop. 4.2(d), $T>1$).** The text is correct but terse. Say explicitly that the proof of [KNS, Theorem 5.3] constructs $u$ on $(0,1]$, and that for $t>1$ "the solution" means its smooth continuation, which is unique by Lemma 3.2.
- **O4 (l. 85 and l. 564).**
  - Replace "the case $s=\frac12$ is treated in [KNS, Section 6]" by "[KNS, Theorem 6.2]".
  - In §9.1, the phrase "the case $r=\frac12$ is treated in [KNS, Section 6] by different methods" follows a sentence about uniform bounds. Clarify that [KNS, Theorem 6.2] proves continuity in $H^{1/2}$, and that a bound of the form (1.2) at $r=\frac12$ is not stated there.
- **O5 (literature).**
  - At l. 85, next to [DDL, MW], consider citing C. H. Chan and M. Czubak, *Regularity of solutions for the critical N-dimensional Burgers' equation*, Ann. Inst. H. Poincaré Anal. Non Linéaire 27 (2010), no. 2, 471–501.
  - At l. 120, consider adding [AAO] to the sources for the $L^1$ theory behind Prop. 4.2(a)–(c).
- **O6 (uniqueness paragraph).** If the authors check that the $L^1$ kinetic theory of [AAO] applies on the circle, they could add, carefully hedged, that the constructed solution is also the kinetic solution of [AAO] with datum $u_0$.
- **O7 (PDF).** Author, Creator and Producer are correct. The PDF also carries the default `PTEX.Fullbanner` ("This is pdfTeX ... TeX Live 2023/Debian"). This does not violate the writing rule, but `\pdfsuppressptexinfo=-1` removes it if minimal metadata is wanted.

---

## What was checked

### 1. Mathematics, line by line

**§2 (preliminaries)**

- **Lemma 2.1.** I verified the closed form $c_r=2\pi(2\pi)^{2r}/(\Gamma(1+2r)\sin\pi r)$ from $\int_0^\infty(1-\cos y)y^{-1-2r}dy=\pi/(2\Gamma(1+2r)\sin\pi r)$. Parseval and Tonelli are used correctly. The scripts agree with quadrature to 13 digits.
- **Lemma 2.2 (kernel, maximum principle).** The second-order Taylor bound gives $\|\Lambda_\varepsilon f-\Lambda f\|_\infty\le\varepsilon\|f''\|_\infty/\pi$. The Fejér-mean argument and the maximum principle at a maximum point are correct.
- **Lemma 2.3 (positivity).** Correct, via $\Psi(b)-\Psi(a)\ge\varphi(a)(b-a)$ for the primitive $\Psi$ of a non-decreasing $\varphi$, and the symmetry of the kernel.
- **Lemma 2.5 (Galilean invariance).** Correct.
- **Lemma 2.6 (smooth solutions).** Data with non-zero mean are reduced to mean zero by $U_\psi(x,t)=-v(x-mt,t)+m$, and [KNS, Thm 3.1] is applied with $s=1$. The upgrade from the weak formulation to $C^1$ in time with values in $C^\infty$ is correct.

**§3 (scalar structure)**

- **Lemma 3.1.** $L^2$ bound: correct.
- **Lemma 3.2 ($L^1$-comparison with $0$).**
  - The smoothing $\eta_\varepsilon$ of $(\cdot)_+$ has $\Psi_\varepsilon\le\varepsilon/2$.
  - The transport term is $O(\varepsilon)$ after integration by parts.
  - The $\Lambda$ term is $\le0$ by Lemma 2.3.
  - Correct.
- **Remark 3.3.** Correct:
  - $a(0,0)=\frac32$ and $a(\frac12,0)=-\frac12$;
  - $\Lambda w(\cdot,0)=\frac{\pi}{5}\sin2\pi x$;
  - so $I'(0^+)=2-\frac15=\frac95$.

  Regularity up to $t=0$ comes from [KNS, Thm 3.1] with $s=3$.
- **(3.2) and Corollary 3.4 (boosted comparison).**
  - $|\Phi_f-\Phi_g|\le2\|f-g\|_1$.
  - Comparing $u$ with $v(x,t)=u(x+b-\lambda t,t)+\lambda$, taking $b=h+\lambda t_2$, and shifting time gives the boosted comparison.
  - Correct.
- **Lemma 3.5 (Oleinik), checked with particular care.**
  - $q=u_x$ satisfies $q_t+uq_x+q^2+\Lambda q=0$, and $m(t)=\max_xq(\cdot,t)$ is Lipschitz.
  - At points where $m$ is differentiable, $m'(t)=q_t(x_t,t)$: $s\mapsto m(s)-q(x_t,s)\ge0$ vanishes at $s=t$.
  - Since $q_x(x_t,t)=0$ and $\Lambda q(x_t,t)\ge0$ by Lemma 2.2, $m'\le-m^2$ almost everywhere.

  The **new final step** fixes $t$ with $m(t)>0$ and sets $s_0=\inf\{s:m>0\text{ on }[s,t]\}$.
  - On $(s_0,t]$, $1/m$ is locally Lipschitz with $(1/m)'\ge1$ a.e. Hence $1/m(s)\le1/m(t)-(t-s)$, which is bounded.
  - Suppose $s_0>t_1$. By continuity $m(s_0)=0$, so $1/m(s)\to\infty$ as $s\downarrow s_0$, which contradicts the bound.
  - Hence $s_0=t_1$ and $1/m(t)\ge t-s$ for every $s\in(t_1,t]$, which gives $m(t)\le1/(t-t_1)$.
  - The case $m(t)\le0$ is trivial.

  **The step is correct and complete.**

**§4 (the solution of Theorem 5.3)**

- **Lemma 4.1.** Existence and the stated properties come from Lemmas 3.1, 3.2, 3.5 and Cor. 3.4 on $[\varepsilon,t]$, using $H^1$-continuity at $0$. Uniqueness comes from $L^1$-comparison on $[\varepsilon,t]$. Correct.
- **Proposition 4.2.** Parts (a)–(c) and (e)–(f) are correct:
  - (a) $S(t)$ is well defined: interlace two approximating sequences.
  - (b) Semigroup property.
  - (c) $L^2$ bound by Fatou's lemma.
  - (e) Galilean invariance, via Fejér means.
  - (f) $H^1$ for $t>0$, via [KNS, (97)] and Lemma 2.6.
- **Proposition 4.2(d): identification with [KNS].**
  - In [KNS, §5] the approximants $u^N$ are exact smooth solutions ([KNS, Thm 3.1]) with smooth data $u_0^N\to u_0$ in $L^p$, hence in $L^1$.
  - The limit is taken along a subsequence, in $\mathcal D'$, for every $t\in(0,1]$ ([KNS, §5, Step II and Lemma 5.2]).
  - By the uniqueness part of Lemma 4.1, $-u^N(t)=S(t)(-u_0^N)$, and this converges to $S(t)(-u_0)$ in $L^1$. Distributional limits are unique.
  - So *every* limit the construction produces, for any $p$, any data $u_0^N$ and any subsequence, equals $-S(t)(-u_0)$ on $(0,1]$.
  - For $t>1$, uniqueness of smooth solutions on $[1,T]$ is used.
  - Correct.
- **Why the uniqueness question does not interfere.** The open question of [KNS, Remark 2] is about weak solutions that are not known to be smooth for $t>0$. Theorem A is about the constructed solution. By Remark 4.3, that solution coincides with every solution that is smooth for $t>0$ and attains $u_0$ in $L^1$. The paper's discussion (§1 "Uniqueness" and Remark 4.3) is accurate and does not overclaim.
- **Lemma 4.4.** Correct:
  - (i) passes the boosted comparison to $L^1$ limits;
  - (ii) passes the Oleinik bound to $L^1$ limits;
  - the equivalence with $\Phi_{u(t)}(-h,\lambda)=0$ for $\lambda\ge h/t$ is immediate.

**§5 (the splitting and the rarefaction part)**

- **Layer-cake normalisation.**
  - $(a_+)^2=2\int_0^\infty(a-\lambda)_+d\lambda$ gives $\|(f-\tau_hf)_+\|_2^2=2\int_0^\infty\Phi_f(h,\lambda)\,d\lambda$.
  - Since $\|(\tau_{-k}f-f)_+\|=\|(f-\tau_kf)_+\|$, the two signs of $h$ combine. This gives $[f]_r^2=\mathcal R(f)+\mathcal C(f)$ with $\mathcal C(f)=2\int_0^\infty\|(f-\tau_hf)_+\|_2^2h^{-1-2r}dh=4\iint\Phi_f(h,\lambda)h^{-1-2r}$.
  - The factor $4=2\cdot2$ is right.
  - Independent check: $\mathcal R+\mathcal C$ matches the Fourier value to 7 digits.
- **Proposition 5.1 ($\mathcal R$ non-increasing).** Correct:
  - for steps $-h$, Lemma 4.4(ii) kills all levels $\lambda\ge h/t$;
  - the substitution $k=h-\lambda t$ and $(k+\lambda t)^{-1-2r}\le k^{-1-2r}$ give $\mathcal R(u(t))\le\mathcal R(u_0)$;
  - monotonicity in $t$ then follows by restarting.

**§6 (subdivision)**

- **Lemma 6.1.** Write $a_j=f(x+jh)-f(x+(j+1)h)\ge-\sigma$. For $\lambda,\sigma\ge0$ one has $\sum_j(a_j-\lambda)_+\le(\sum_ja_j+(N-1)\sigma-\lambda)_+$. Integrating and using translation invariance gives $N\Phi_f(h,\lambda)\le\Phi_f(Nh,\lambda-(N-1)\sigma)$. Correct.
- **Corollary 6.2.**
  - Take $\sigma=h/t$ and $N=\lfloor1+\theta\lambda t/h\rfloor$, and set $\lambda'=\lambda-(N-1)h/t\ge(1-\theta)\lambda$, so that $Nh+\lambda't=h+\lambda t$.
  - The boosted comparison at level $\lambda'$, monotonicity of $\Phi$ in the level and $N\ge\theta\lambda t/h$ then give $\Phi_{u(t)}(h,\lambda)\le\frac{h}{\theta\lambda t}\Phi_{u_0}(h+\lambda t,(1-\theta)\lambda)$.
  - Correct.

**§7 (Theorem 7.1, the compression part)**

All three regions and all constants are correct.
- **Region I** ($h\le\theta\lambda t$). Corollary 6.2 applies. Put $k=h+\lambda t$; then $h\le\theta k/(1+\theta)$ and $\lambda^{-2}\le(1+\theta)^2t^2/k^2$. Integrating $\int_0^ah^{-2r}dh$ (here $r<\frac12$ is used) gives $A_1=\frac{(1+\theta)^{1+2r}}{\theta^{2r}(1-\theta)(1-2r)}$.
- **Region II** ($\theta\lambda t<h<M\lambda t$). The $\lambda$-interval has length $<k/((1+\theta)t)$, and $h>\theta k/(M+1)$. This gives $A_2=\frac{(M+1)^{2+2r}}{(1+\theta)\theta^{1+2r}}$.
- **Region III** ($h\ge M\lambda t$). Here $h\ge Mk/(M+1)$, which gives the factor $(1+1/M)^{1+2r}$.
- **Constants at $\theta=\frac12$, $M=1$.**
  - $A_1=3^{1+2r}/(1-2r)$ and $A_2=2^{4+4r}/3$.
  - Using $E_1,E_2\le\frac12\mathcal C(u_0)$ gives $K_r=2^{1+2r}+\frac{3^{1+2r}}{2(1-2r)}+\frac{2^{3+4r}}3\le4+\frac{32}{3}+\frac{9}{2(1-2r)}\le15+\frac{9}{2(1-2r)}$.

**§8 (Theorem A)**

- **Theorem 8.2(a), including the sharper bound, checked in full.** $[u(t)]^2=\mathcal R(u(t))+\mathcal C(u(t))$. Proposition 5.1 gives $\mathcal R(u(t))\le\mathcal R(u_0)$. Theorem 7.1 with $E_i\le\frac12\mathcal C(u_0)$ gives $\mathcal C(u(t))\le K_r\mathcal C(u_0)$. Together these give $\mathcal R(u_0)+K_r\mathcal C(u_0)$, which is at most $K_r[u_0]_r^2$ because $K_r\ge1$. Correct.
- **Theorem 8.2(b).** Dominated convergence as $t\to0$ for fixed $M$ shows $E_1(t),E_2(t)\to0$. Then $M\to\infty$ and $(1+1/M)^{1+2r}\to1$ give $\limsup_{t\to0}\mathcal C(u(t))\le\mathcal C(u_0)$, and hence $\limsup[u(t)]_r^2\le[u_0]_r^2$. Correct.
- **Theorem 8.2(c) and Lemma 8.1.** Fourier coefficients converge, by $L^1$ convergence, and the limsup of the norms is controlled. In a Hilbert space this gives convergence in norm. Correct.
- **Theorem 8.2(d) (restart).** For $t_0>0$, $u(t_0)\in H^1$ by Prop. 4.2(f), and $u(t_0+s)=S(s)u(t_0)$. Correct.
- **Proof of Theorem A and Remark 8.3.** Correct.

### 2. Quotation, location and citations

- **Quotation.** Theorem 5.3 and Remark 1 are quoted verbatim from `data/src/P046/main.tex`: Theorem 5.3 is at l. 2036–2056 and Remark 1 at l. 2059–2063. The uniqueness question, Remark 2, is at l. 2065–2069.
- **Location.** The equation numbers and "p. 31" match arXiv v1 (`data/pdf/P046.txt`). In the journal version the equations are (80), (86) and (96)–(98) and Remark 1 is on p. 237; this is R2. "Immediately after Theorem 5.3, at the end of Section 5" is accurate.
- **Conventions.** [KNS] uses real data of mean zero and the sign $u_t=uu_x-\dots$. The paper handles both correctly, through $u\mapsto-u$, Lemma 2.6 and Prop. 4.2(e).
- **References.** All 15 entries match Crossref in authors, title, journal, volume, issue, year and pages: [AA], [AAO], [Ali07], [BO13], [BFW98], [CC03], [CC04], [DDL09], [DGV03], [KT05], [KNS08], [Kru70] (both the Russian original and the translation), [MW09]. [Ole57] and [Res95] are standard and correctly given.
- **Attribution.**
  - The positivity of $\Lambda$ ([CC03], [CC04], [Res95], [KNS, Lemma 5.1]) and $L^1$-contraction ([Kru70], [DGV03], [Ali07]) are correctly credited.
  - The one-sided bound needs [AA, Prop. 3.1] as well (R1).
  - Alibaud–Droniou–Vovelle contains none of the ingredients used (it is about shock formation and regularity), so leaving it uncited is acceptable.

### 3. Novelty

- **Searches.**
  - Several web searches for continuity in $H^r$ with $r<\frac12$, the critical fractal or dissipative Burgers equation with rough data, and "Kiselev Nazarov Shterenberg" together with "open question" or "Remark 1".
  - A scan of all 197 works that OpenAlex lists as citing [KNS], by title and abstract.
  - Crossref look-ups.
- **Result.** I found no paper that answers [KNS, Remark 1] or proves an $H^r$ bound for $r<\frac12$ for the critical equation. Related results are not the same question:
  - well-posedness in critical spaces ([DDL], [MW], Chan–Czubak);
  - entropy and kinetic $L^1$ theory ([Ali07], [AAO]).
- **The paper's claims.** It describes (i)–(iii) as "known in substance" and claims as new only the splitting combined with the boosted comparison, Prop. 5.1, the subdivision inequality, Theorem 7.1 and Theorem A, "as far as we can tell". This is appropriate.

### 4. Extensions and numerics

- **Extensions.**
  - §9.2 is titled "Possible extensions (not proved)" and says "We have not checked the details, and we do not claim them". This is properly labelled. The only problem is the endpoint in item (3) (R5).
  - I checked the side formulas in items (1) and (2): $\Phi_f(h,\lambda)\le\|(f-\tau_hf)_+\|_2^2/(4\lambda)$ and $(a_+)^q=q(q-1)\int_0^\infty(a-\lambda)_+\lambda^{q-2}d\lambda$. Both are correct.
  - §9.3 explicitly disclaims continuity of the data-to-solution map.
- **Numerics.** Every number in §10 matches the files in `code/`:
  - all 24 table entries;
  - the spectral tails, which are below $10^{-10}$;
  - the ratios $0.972$ and $0.864$;
  - $t\max u_x\le0.76$;
  - $\mathcal C/\mathcal C_0=1.48$;
  - the range $14$–$52$;
  - the Remark 3.3 values $1.797$, $0.0633$, $0.0318$ and $0.0281$.

  The section says it is not used in the proofs. The remaining wording problems are listed in R4.

### 5. Compile, metadata and writing rule

- **Compile.** `pdflatex` was run three times in `/tmp/audit1_build`. The first pass has the usual undefined references. In the final log there are 0 warnings, 0 overfull or underfull boxes and 0 undefined references. The output has 13 pages, and its text matches the committed `main.pdf`. The PDF text has no "??" and the bibliography renders in full.
- **Metadata (`pdfinfo`).**
  - Title: the paper title.
  - Author: exactly `Curated by Paata Ivanisvili`.
  - Creator and Producer: empty.
  - On `PTEX.Fullbanner` see O7.
- **Writing rule.** A search of `main.tex`, `STATUS.md`, `code/` and the PDF text for company or AI-lab names finds only the single permitted acknowledgment line (l. 603), which has the prescribed wording. The author line is exactly "Curated by Paata Ivanisvili", with no affiliation or e-mail. The only "University" in the PDF is in the [Res95] reference.

### 6. Independent numerical check (`/tmp/audit1_build/indep_check.py`)

- **Set-up.** My own solver: integrating-factor RK4, $2/3$ dealiasing, $n=1024$, $\nu=0.01$, $r=0.3$. Three data sets:
  - $6\sin2\pi x$;
  - a multi-mode trigonometric polynomial;
  - a rough random series with $|\hat u_0(k)|=k^{-0.9}$.

  Times $t\in\{0.01,0.03,0.06,0.1\}$.
- **Results.**
  - $\mathcal R(u_0)+\mathcal C(u_0)$ equals the Fourier value of $[u_0]_r^2$ to 7 digits.
  - No violation of the boosted comparison (Cor. 3.4) or of Cor. 6.2 for $\theta\in\{\frac14,\frac12,\frac34\}$.
  - $t\max u_x\le0.643$, and $\mathcal R(u(t))$ decreases in $t$.
  - The right-hand side of Theorem 7.1 ($\theta=\frac12$, $M=1$) is $4.0$–$14.4$ times $\mathcal C(u_0)$, always above $\mathcal C(u(t))$.
  - Remark 3.3 with $\nu=0$: $I(0)=0.0318309$, against the exact $1/(10\pi)$. The difference quotients are $1.7993$, $1.7980$ and $1.7953$, against the predicted $1.8$.

---

## Re-review

**Object.**
- Revised `main.tex` (md5 `788ff474be55ba50e316fcf59a0dcd6c`, 662 lines) and `main.pdf` (md5 `aa975bd7544826a11cd598b77905138c`, 14 pages).
- The writer's notes, `REVISIONS.md`.
- The new and changed files in `code/`.

I compared the revised source line by line with the version I audited. The changed lines are exactly those listed in `REVISIONS.md`: new l. 1, 40, 47, 65, 74, 84, 86, 99, 121, 256, 260, 264–268, 300, 342, 559, 569, 576, 580, 584, 590, 594 and 626–628. Every other line is unchanged, so the proofs I checked in the first round are untouched.

**Scratch.** `/tmp/audit1_rereview/` for the fresh build, and `/tmp/audit1_build/rereview_check.py` with its output `rereview_check.out` for my own computations. At most 2 cores were used.

### FINAL VERDICT (re-review): **PASS**

All six required changes are made correctly. The new example for every $c\ne0$ is correct; I checked it analytically and numerically. None of the changed passages introduces an error. The paper compiles cleanly, and the metadata and the writing rule are in order.

### The six required items

| Item | New location | Status |
|---|---|---|
| R1: credit [AA, Prop. 3.1] for the Oleinik bound | l. 121, l. 300 | Resolved |
| R2: [KNS] numbering is arXiv v1, with the journal numbers | l. 47, l. 65 | Resolved |
| R3: abstract | l. 40 | Resolved |
| R4: numerics hedged, Table 1 times | l. 86, l. 590, caption l. 594 | Resolved |
| R5: $0<r<\frac32-2\alpha$ in §9.2(3) | l. 576 | Resolved |
| R6: statement about a constant $c\ne0$ | l. 99, Remark 3.3 (l. 256–268) | Resolved (both options taken) |

- **R1.** The description in l. 300 is accurate against [AA, Proposition 3.1]: entropy solutions on $\mathbb R$, bounded data, dissipation with symbol $|\xi|^\lambda$, $0<\lambda<1$, and a proof by the maximum principle applied to a viscous regularization.
- **R2.** The numbering note is correct:
  - (79), (85) and (95)–(97) are (80), (86) and (96)–(98) in the journal;
  - p. 31 of arXiv v1 is p. 237 of the journal;
  - theorem, lemma and remark numbers agree, and I also compared the section headings: §§1–6 are the same, and journal §6 begins on p. 237.
- **R3.** "No energy estimate in $H^r$" is accurate. The only energy-type estimate used is the $L^2$ bound of Lemma 3.1.
- **R4.**
  - The times now read "$t=0$ and the 48 times $t=kt_s/8$, $1\le k\le48$", which is what `amplification.py` computes.
  - Non-convergence for $r\ge0.4$ is stated in the text and in the caption, with the correct changes 0.06, 0.12 and 0.17.
  - l. 86 now says "indicate".
- **R5.** "$s\ge\frac32-2\alpha$ ... [KNS, Theorems 1.1 and 6.1] ... $0<r<\frac32-2\alpha$" is correct.
- **R6.** l. 99 now says the comparison with a constant "is not available in general: for every $c\ne0$ it fails for some smooth solutions". This is exactly what Remark 3.3 now proves.

### The new example for every $c\ne0$ (Remark 3.3, l. 264–268), checked in full

The data are $v_0=\operatorname{sgn}(c)\cos2\pi x$ and $u_0=c+v_0+\frac{|c|}{10}\sin2\pi x$, with $u=U_{u_0}$, $v=U_{v_0}$, $w=u-v$, $a=\frac12(u+v)$ and $I(t)=\int(w(t)-c)_+$.

**Regularity.** Both data are trigonometric polynomials. So, exactly as for $c=1$ (Lemma 2.6 with [KNS, Thm 3.1] for $s=3$, after the Galilean reduction to mean zero), $u,v\in C([0,\infty);H^3)\cap C^1([0,\infty);C(\mathbb T))$, and (B) holds at $t=0$.

**The equation for $w$.** $w_t=-\frac12(u^2-v^2)_x-\Lambda w=-(aw)_x-\Lambda w$.

**Right derivative.** $w(\cdot,0)-c=\frac{|c|}{10}\sin2\pi x$ is positive exactly on $(0,\frac12)$, and its zero set $\{0,\frac12\}$ is finite. So dominated convergence gives
$$I'(0^+)=\int_0^{1/2}w_t(x,0)\,dx=-\big[a(x,0)w(x,0)\big]_0^{1/2}-\int_0^{1/2}\Lambda w(x,0)\,dx.$$

**The two terms.**
- $a(x,0)=\frac c2+\operatorname{sgn}(c)\cos2\pi x+\frac{|c|}{20}\sin2\pi x$. Hence $a(0,0)=\frac c2+\operatorname{sgn}c$ and $a(\frac12,0)=\frac c2-\operatorname{sgn}c$.
- $w(0,0)=w(\frac12,0)=c$. So the boundary term is $-c\big[(\frac c2-\operatorname{sgn}c)-(\frac c2+\operatorname{sgn}c)\big]=2c\operatorname{sgn}c=2|c|$.
- $\Lambda w(x,0)=\frac{|c|}{10}\cdot2\pi\sin2\pi x$, so $\int_0^{1/2}\Lambda w(x,0)\,dx=\frac{|c|}{10}\cdot2\pi\cdot\frac1\pi=\frac{|c|}5$.

**Result.** $I'(0^+)=2|c|-\frac{|c|}5=\frac95|c|>0$. For $c=1$ this is the original example. Every fact listed in the paper is correct.

**A consistency check between $c$ and $-c$.** The reflection $f\mapsto-f(-\cdot)$ maps solutions of (B) to solutions, and it maps the data for $c$ to the data for $-c$. Because the means of $u$ and $v$ are conserved, $\int(w(t)-c)=0$. Hence $I_{-c}(t)=\int(c-w)_+=\int(w-c)_+=I_c(t)$ exactly.

**Numerical check.** I used my own integrating-factor RK4 solver with $n=4096$ and $\nu=0$, for $c\in\{-3,-1,-0.25,0.2,1,2.5\}$.
- $I(0)=|c|/(10\pi)$ to 7 digits.
- The Richardson-extrapolated difference quotients are $5.4014$, $1.8002$, $0.4500$, $0.3600$, $1.8002$ and $4.5010$. The predictions $\frac95|c|$ are $5.4$, $1.8$, $0.45$, $0.36$, $1.8$ and $4.5$.
- $I(t)$ keeps increasing up to $t=0.02$. For $c=-3$ it goes from $0.0955$ to $0.1886$.
- The boosted quantity $\int(u(x,t)-v(x-ct,t)-c)_+\,dx$ is non-increasing in every case, as Lemmas 2.5 and 3.2 require.
- The cases $c=\pm1$ give identical numbers, as the reflection argument predicts.

### Other changed passages: no new errors

- **l. 1** (`\pdfsuppressptexinfo=-1`). The fresh PDF has no `PTEX` entries.
- **l. 74** (which solution Theorem A refers to). This is consistent with the convention after Prop. 4.2 (l. 349). I checked that $u(x,t)\mapsto u(x+mt,t)+m$ maps solutions of (1.1) to solutions.
- **l. 84 and l. 559** (the sharper bound for (1.1)). $\mathcal R(-f)=\mathcal C(f)$ follows directly from (5.2), which gives $[u(t)]_r^2\le\mathcal C(u_0)+K_r\mathcal R(u_0)$. Correct.
- **l. 86.**
  - [KNS, Theorem 6.2] is the $H^{1/2}$ result.
  - [ChCz] does treat data in $L^2(\mathbb R^N)$. Its arXiv abstract (0810.3055) says: "existence of smooth solutions given any initial datum in $L^2(\mathbb R^N)$".
  - The new bibliography entry (l. 626–628) matches Crossref (doi 10.1016/j.anihpc.2009.11.008: vol. 27, no. 2, 471–501, 2010).
- **l. 121 and l. 260.** Correct.
- **l. 342** (Prop. 4.2(d) for $t>1$).
  - The quotation "it is sufficient to work with $t \leq 1$" is in KNS Step II (TeX l. 1891).
  - Uniqueness of the smooth continuation via Lemma 3.2 is correct: two smooth solutions on $[1,T]$ that agree at $t=1$ coincide.
- **l. 569** (§9.1, optimising the constant).
  - $\min_{0<\theta<1}(1+\theta)^2/(\theta(1-\theta))=8$, attained at $\theta=\frac13$: the critical-point equation $2\theta(1-\theta)=(1+\theta)(1-2\theta)$ gives $\theta=\frac13$. The value at $\theta=\frac12$ is $9$.
  - As $r\uparrow\frac12$ the $A_1$ term dominates, so the ratio of the optimum to $K_r$ tends to $\frac89$.
  - My brute-force minimisation over $0<\theta<1$, $\theta\le M\le3$ reproduces `constants.txt`. The optima are $7.6646$, $10.4490$, $15.3855$, $27.9933$ and $50.2274$ for $r=0.1,0.2,0.3,0.4,0.45$, which are $0.936$–$0.945$ of $K_r$. At $r=0.4999$ the ratio is $0.8892$.
  - "About $0.94\,K_r$" and "tends to $\frac89$" are both correct.
- **l. 576, 580 and 584.** Correct. l. 580 only disclaims a further claim.
- **l. 590 and the caption at l. 594.** Every number matches `code/inviscid_A7.txt` and `code/inviscid_A10.txt`. My own solver ($n=16384$, $\nu=0$, a different time-stepping scheme from the writer's) reproduces them to all printed digits:

| Case | Spectral tail | $t\max u_x$ | Ratios $[u(t)]_r^2/[u_0]_r^2$ |
|---|---|---|---|
| $A=7$, $t=1.3\,t_s$ | $1.97\cdot10^{-8}$ | $0.5157$ | $1.04142$ ($r=0.48$), $1.06060$ ($r=0.49$) |
| $A=10$, $t=1.15\,t_s$ | $2.37\cdot10^{-10}$ | — | $1.13028$ ($r=0.45$), $1.18295$ ($r=0.48$) |
| $A=10$, $t=1.2\,t_s$ | — | $1.4088$ | — |

  - At $A=7$, a tail of $1.97\cdot10^{-8}$ means "smaller than $2\cdot10^{-8}$" holds, though only just.
  - At $A=10$ and $t=1.2\,t_s$, $t\max u_x>1$ violates the Oleinik bound, so the run is no longer resolved, as the text says.
  - The "resolved" claims rest on grid agreement of $1.46\cdot10^{-12}$ and $3.68\cdot10^{-12}$.
  - The wording is suitably hedged ("evidence only", "indicate").

### Compile, metadata and writing rule

- **Build.** I copied the revised `main.tex` to `/tmp/audit1_rereview/` and ran `pdflatex` three times.
  - The final log has 0 warnings, 0 overfull or underfull boxes and 0 undefined references.
  - The output has 14 pages and no "??", and its text is identical to the committed `main.pdf`.
  - The md5 sums of `main.tex` and `main.pdf` match `REVISIONS.md`.
- **Metadata (`pdfinfo`).** Author is exactly `Curated by Paata Ivanisvili`. Creator, Producer, Subject and Keywords are empty, and there are no `PTEX.*` entries.
- **Writing rule.** I searched `main.tex`, `REVISIONS.md`, `STATUS.md`, `code/` and the PDF text for company and AI-lab names. They appear only on the single permitted acknowledgment line. That line is new l. 608 and is still the last line before the bibliography. There is no affiliation or e-mail.
- **This report.** My first round quoted the acknowledgment line verbatim in §5. I have replaced the quotation with a neutral reference, so that this file also complies with the rule in `ROLES.md`.

### Optional (no action needed)

- The labels [CC10] (Chan–Czubak) and [CC03], [CC04] (Córdoba–Córdoba) are easy to confuse. [ChCz10] would avoid that.
- In the general-$c$ paragraph of Remark 3.3, adding "so the boundary term is $2|c|$" would make the arithmetic fully explicit.
