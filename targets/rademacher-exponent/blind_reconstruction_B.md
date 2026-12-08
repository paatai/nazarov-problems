STATUS (2026-12-08, blind reconstructor B, level 1): COMPLETE (§0–§8, self-audit §7 done). H1: VALID (with normalisation fixes;
exponent 3 times a log log factor, so kappa* <= 3). H2: VALID (exponent 2).

# Blind reconstruction B (level 1, second pass) — rademacher-exponent (N080)

Curated by Paata Ivanisvili

**Role.** Blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions H1, H2 were given, plus the hint in the
task message). No git writes. Scratch code: `code_blind_B/`.

**Blindness record.** Read: `targets/ROLES.md`, `NOTE.md`, `constructor_A.md`, the final paper `paper/rademacher-exponent/main.tex`,
and the NNS source (`data/src/P090/Rademacher_v2b.tex` and `appendices_inp_file_v1_3.tex`; published literature). Not read:
`constructor_B.md`, `audit_hostile_B.md`, `code_B/`, `AUDIT.md` (not opened at all), `blind_statements.md` (not opened; it may
contain level-2 material). `audit_hostile.md` and `blind_reconstruction.md` (first pass) were allowed but not needed and not opened.
Consequently the comparison "reconstruction vs. written proof" required by `ROLES.md` cannot be done by me; it is left to the
coordinator (the written second-pass proof is in a file I was not allowed to read).

## Summary of verdicts (details in §8)

| Statement | Verdict | What is proved here |
|---|---|---|
| **H1** ($\kappa^*\le3$) | **VALID** (with the normalisation fixes of §8.1) | $\log D(\nu)\le\log2+C_H\log^3\frac{12}\nu\,\bigl(1+\log\log\frac{12}\nu\bigr)$ for all $\nu\in(0,1]$; hence $(\mathrm{DI}_\kappa)$ for every $\kappa>3$, $\kappa^*\le3$ |
| **H2** (exponent 2 for coarse sets) | **VALID** | if every section is a union of arcs of length $\ge\ell$, then $\|f\|^2\le\exp\bigl(c\,L(L+\log\frac1\ell)\bigr)\int_E\lvert f-b\rvert^2$, $L=\log\frac{12}{\mu(E)}$; for $\ell\ge\mu(E)^{C_0}$ this is $\exp(c(1+C_0)L^2)$ |

**Key idea (H1).** In the spreading step of NNS (Appendix C, Lemma C.2) the part of the "gain set" $(E_\omega+n\tau)\setminus E_\omega$
lying in black intervals is bounded by $(\frac nM+\gamma)\,m(B_\omega)\le\frac nM+\gamma$, a quantity **not proportional to
$\mu(E)$**; to make it $\le\frac14\Delta\approx\frac{\mu}{8n}$ one needs $\gamma\approx\frac\mu n$ and $M\approx\frac{n^2}\mu$,
so each step costs $\exp(O(n\log\frac n\mu))=\exp(O(\log^2\frac1\mu))$. Counting more carefully (Lemma C): what is lost to black
intervals is at most (i) the part of $E$ inside black intervals, plus (ii) $n\tau$ per white interval followed by a black one, and
the number of white intervals is at most $m(E_\omega)/(\gamma\lambda)$. So the loss is **proportional to $\mu(E)$**, and one can
take $\gamma=\frac16$, $M\asymp n$. The part (i) is not lost either: inside each black interval we fill the maximal dyadic
subintervals of density $\ge\frac16$ (a stopping-time / Calderón–Zygmund selection), which **at least doubles** that part of $E$,
at the same cost. Result: every step gains $\ge\frac{3\mu}{8n}$ at cost $\exp(O(n\log n+\log\frac1\mu))=\exp(O(L\log L))$, and
the recursion gives $\log D\lesssim\int^1_\nu n(x)\,L(x)\log L(x)\,\frac{dx}x\asymp L^3\log L$.

**Key idea (H2).** Arcs of length $\ge\ell$ make the arithmetic-progression condition hold at the scale $\tau=\ell/(2n)$; then
one single spreading step over the whole circle (white = sections of density $\ge\mu/2$) costs
$(C/\mu)^{2n+1}(2n/\ell)^{2n}(Cn)^{4n}$ and fills a set $\Omega'\times\mathbb T$ with $\mathcal P(\Omega')>\mu/2$.

---

## 0. Setting, notation, black boxes

Notation as in the paper (`main.tex`): $Q=\Omega\times\mathbb T$, $\mu=\mathcal P\times m$, $\varphi_k=\xi_ke(k\theta)$,
$L^2_{\tt RF}$, $\|\cdot\|$ the norm of $L^2(Q)$, $E_\omega=\{\theta:(\omega,\theta)\in E\}$, $E-t=\{(\omega,\theta-t)\}$. A triple
$(E,f,b)$ is **admissible** if $\mu(E)>0$, $f\in L^2_{\tt RF}$, $b\in L^\infty(\Omega)$ with $\|b\|_\infty<\frac1{20}\|f\|$.
$D(\nu)=\sup\{\|f\|^2/\int_E|f-b|^2:(E,f,b)\text{ admissible},\ \mu(E)\ge\nu\}$; $D\ge1$ is non-increasing. Dyadic intervals:
$\mathcal D=\{[j2^{-r},(j+1)2^{-r}):r\ge0,\ 0\le j<2^r\}$ (subintervals of $[0,1)\cong\mathbb T$). For $I\in\mathcal D$, $I\ne[0,1)$,
$\widehat I$ is its dyadic parent. $L(x)=\log\frac{12}x$.

Black boxes (used exactly as stated; hypotheses checked where used):

- **(BB1)** [paper Lemma `lem:large`, NNS §2.9] $D(\nu)\le2$ for $\nu\in[\frac9{10},1]$.
- **(BB2)** [paper Lemma `lem:smallshifts`, which rests on the dimension lemma `thm:dim`] Let $E$ be measurable, $f\in L^2_{\tt RF}$,
  $b\in L^2(\Omega)$, $n\in\mathbb N$, $\tau>0$, $\varrho\in(0,1]$ with $\mu(\bigcap_{k=0}^n(E-kt))\ge\varrho$ for all $t\in(0,\tau]$
  and $n\ge d(\varrho):=\lfloor c_0^{-1}\log\frac6\varrho\rfloor+1$. Then $f\in\mathrm{Exp}_{\tt loc}(n,\tau,\varepsilon,L^2(\Omega))$
  for every $\varepsilon>\varepsilon_0$, $\varepsilon_0^2=\frac{2(n+1)}\varrho\int_E|f-b|^2$.
  (I re-read the proof of `thm:dim`: trace of $T_E$ on a subspace of $W_E$ versus the Hanson–Wright lower tail of
  $K_W=\sum_j|g_j|^2$; and of `lem:smallshifts`: kernel of $\mathbb C^{n+1}\to V_{E',b}$. Both look correct to me; they are not
  the object of this reconstruction.)
- **(BB3)** [NNS Lemma 2.1, Appendix A] absolute $C_1$: every $g\in\mathrm{Exp}_{\tt loc}(n,\tau,\varepsilon,\mathcal H)$ has a set
  $\Lambda_g$ of $n$ real frequencies with $\sum_j\|\hat g(j)\|^2\Theta^2_{\tau,\Lambda_g}(j)\le(C_1n)^{4n}\varepsilon^2$. (Appendix A
  imposes no relation between $n$ and $\tau$; I checked it.)
- **(BB4)** [Nazarov's $L^2$ Turán lemma, paper Thm `thm:turanL2`] absolute $A\ge2$: for an exponential polynomial $p$ with at most
  $n'$ distinct real frequencies, an interval $I$ and $e\subset I$ with $m(e)>0$:
  $\int_I|p|^2\le(A\,m(I)/m(e))^{2n'-1}\int_e|p|^2$; since $A\,m(I)/m(e)\ge2$ the exponent may be raised to any larger number.
- **Parameters** [paper Lemma `lem:params`]: $B=\max\{2000,c_0^{-1}+1\}$, $n(x)=\lceil BL(x)\rceil$. Then (N1) $n(x)\ge d(\frac x2)$;
  (N2) $n(x)\ge5$; (N4) $BL(x)\le n(x)\le2BL(x)$ and $n(\cdot)$ is non-increasing.
- **Basic fact** [paper Lemma `lem:basic`(a)] $\int_{\mathbb T}|f(\omega,\theta)|^2dm(\theta)=\|f\|^2$ for a.e. $\omega$; hence
  $\int_{\mathbb T}|f(\omega,\cdot)-b(\omega)|^2\ge(\|f\|-|b(\omega)|)^2\ge(\frac{19}{20})^2\|f\|^2\ge0.9\|f\|^2$ for admissible triples.

## 1. Lemma A — one error function for all short intervals

**Lemma A.** Let $g\in\mathrm{Exp}_{\tt loc}(n,\tau,\varepsilon,L^2(\Omega))$ with $0<\tau<1$. There are a set $\Lambda$ of $n$ real
frequencies and a non-negative $\Phi\in L^2(Q)$ with $\|\Phi\|\le(C_2n)^{2n}\varepsilon$ ($C_2$ absolute) such that: for every interval
$J\subset[0,1)$ and every $M\ge1$ with $m(J)\le M\tau$ there is a function $p^J(\omega,\theta)=\sum_{\lambda\in\Lambda}c^J_\lambda(\omega)e(\lambda\theta)$
with $|g(\omega,\theta)-p^J(\omega,\theta)|\le M^n\Phi(\omega,\theta)$ for every $\theta\in J$ and a.e. $\omega$.

*Proof.* This is the proof of NNS Lemma 2.2 (Appendix B); the only point is that $\Phi$ there does not depend on the partition.
Let $\Lambda=\{\lambda_1,\dots,\lambda_n\}=\Lambda_g$ from (BB3), $\tilde\varkappa=(C_1n)^{2n}\varepsilon$,
$I_k=(\lambda_k-\frac1\tau,\lambda_k+\frac1\tau)$, $\tilde I_k=(\lambda_k-\frac2\tau,\lambda_k+\frac2\tau)$, $E_0=\mathbb R\setminus\bigcup I_k$,
$E_k=I_k\setminus\bigcup_{j<k}I_j$, $g_k$ the spectral projection of $g$ onto $E_k$ (so $g=\sum_{k=0}^ng_k$, $\|g_0\|\le\tilde\varkappa$,
and $g_k$, $k\ge1$, is a trigonometric polynomial in $\theta$ with $L^2(\Omega)$ coefficients), $n_k=\#(\Lambda\cap\tilde I_k)\le n$,
$D_k=\prod_{\lambda_j\in\tilde I_k}e(\lambda_jx)\frac d{dx}e(-\lambda_jx)$, $h_k=D_kg_k$, $\tilde h_k=\tau^{n_k}h_k$. NNS show
$\|\tilde h_k\|\le(6\pi)^{n_k}\tilde\varkappa$. Put $\Phi=|g_0|+\sum_{k=1}^n\mathfrak M\tilde h_k$, where $\mathfrak M$ is the
Hardy–Littlewood maximal function in $\theta$ over intervals $\subset[0,1]$; then
$\|\Phi\|\le\tilde\varkappa+\sum_kC_{\mathfrak M}(6\pi)^{n_k}\tilde\varkappa\le(C_2n)^{2n}\varepsilon$ (NNS). None of $\Lambda,g_k,h_k,\Phi$
depends on $J$ or $M$. Now let $J\subset[0,1)$ be an interval with $m(J)\le M\tau$, $M\ge1$. NNS Lemma B.1 (repeated integration of
$D_k\phi=h_k$ from the left endpoint of $J$; valid for any interval $J\subset[0,1]$) gives $p^J_k$ with frequencies in
$\Lambda\cap\tilde I_k$ and, for $x\in J$ and a.e. $\omega$,
$$|g_k(\omega,x)-p_k^J(\omega,x)|\le m(J)^{n_k}\frac1{m(J)}\int_J|h_k(\omega,s)|ds=\Bigl(\frac{m(J)}\tau\Bigr)^{n_k}\frac1{m(J)}\int_J|\tilde h_k(\omega,s)|ds\le\max\Bigl(1,\frac{m(J)}\tau\Bigr)^{n_k}\mathfrak M\tilde h_k(\omega,x)\le M^n\mathfrak M\tilde h_k(\omega,x).$$
With $p^J=\sum_{k\ge1}p^J_k$: $|g-p^J|\le|g_0|+M^n\sum_k\mathfrak M\tilde h_k\le M^n\Phi$ on $J$. $\square$

(NNS state Lemma 2.2 only for the intervals of a uniform partition of length $M\tau$, $\frac1{M\tau}\in\mathbb N$; the proof gives
Lemma A verbatim.)

## 2. Lemma B — white-part lemma for an arbitrary family of disjoint intervals

**Lemma B.** Let $g\in\mathrm{Exp}_{\tt loc}(n,\tau,\varepsilon,L^2(\Omega))$, $0<\tau<1$, $M\ge1$, $\gamma\in(0,1]$, $E\subset Q$
measurable. For each $I\in\mathcal D$ let $\Omega_I\subset\Omega$ be measurable, such that: $m(I)\le M\tau$ if $\Omega_I\neq\emptyset$;
$m(I\cap E_\omega)\ge\gamma\,m(I)$ for $\omega\in\Omega_I$; and for each $\omega$ the intervals $\{I:\omega\in\Omega_I\}$ are pairwise
disjoint. Let $W=\bigcup_I\Omega_I\times I$ (measurable). Then for every $b\in L^2(\Omega)$
$$\int_W|g-b|^2\,d\mu\le5\Bigl(\frac A\gamma\Bigr)^{2n+1}\Bigl[\int_{W\cap E}|g-b|^2\,d\mu+M^{2n}(C_2n)^{4n}\varepsilon^2\Bigr].$$

*Proof.* By Lemma A and countability of $\mathcal D$, there is a null set $N_0\subset\Omega$ such that for $\omega\notin N_0$ and every
$I\in\mathcal D$ with $m(I)\le M\tau$: $|g-p^I|\le M^n\Phi$ on $I$. Fix $\omega\notin N_0$ and $I$ with $\omega\in\Omega_I$, and let
$P=p^I(\omega,\cdot)-b(\omega)$, an exponential polynomial with frequencies in $\Lambda\cup\{0\}$ (at most $n+1$). Then
$\int_I|g-b|^2\le2\int_I|P|^2+2M^{2n}\int_I\Phi^2$; by (BB4) with $e=I\cap E_\omega$,
$\int_I|P|^2\le(A/\gamma)^{2n+1}\int_{I\cap E_\omega}|P|^2$; and $\int_{I\cap E_\omega}|P|^2\le2\int_{I\cap E_\omega}|g-b|^2+2M^{2n}\int_{I}\Phi^2$.
Hence, using $(A/\gamma)^{2n+1}\ge2$,
$$\int_I|g-b|^2\le4\Bigl(\frac A\gamma\Bigr)^{2n+1}\int_{I\cap E_\omega}|g-b|^2+\Bigl(4\Bigl(\frac A\gamma\Bigr)^{2n+1}+2\Bigr)M^{2n}\int_I\Phi^2\le5\Bigl(\frac A\gamma\Bigr)^{2n+1}\Bigl[\int_{I\cap E_\omega}|g-b|^2+M^{2n}\int_I\Phi^2\Bigr]$$
(all integrals in $d\theta$ at fixed $\omega$). Sum over the disjoint intervals $I$ with $\omega\in\Omega_I$, integrate in $\omega$ (Fubini;
$W$ is a countable union of measurable rectangles) and use $\int_W\Phi^2\le\|\Phi\|^2\le(C_2n)^{4n}\varepsilon^2$. $\square$

(For the uniform partition into intervals of length $M\tau$ this is NNS Lemma C.1. The new freedom is that the intervals may be
of different lengths, as long as all lengths are $\le M\tau$.)

## 3. Lemma C — combinatorics of one spreading step (the black-interval count)

Fix a measurable $F\subset\mathbb T$ (a section), $t>0$, $n\in\mathbb N$, and an integer $r\ge0$ with $\lambda:=2^{-r}\ge nt$.
Let $\mathcal P_\lambda=\{J_i=[i\lambda,(i+1)\lambda):0\le i<2^r\}$ and let $J^+$ be the cyclic successor of $J$. Call $J\in\mathcal P_\lambda$
**white** if $m(J\cap F)\ge\frac16\lambda$ and **black** otherwise; $W_1$ = union of white, $B$ = union of black intervals. For black
$J$ let $\mathcal S(J)$ be the set of maximal dyadic intervals $I\subset J$ with $m(I\cap F)\ge\frac16m(I)$ ("stopping intervals").
Put $\mathcal J(F)=\{J\text{ white}\}\cup\bigcup_{J\text{ black}}\mathcal S(J)$, $W(F)=\bigcup\mathcal J(F)$, and
$A_t(F)=\{\theta:\theta+kt\in F,\ 0\le k\le n\}$.

**Lemma C.** (a) $\mathcal J(F)$ consists of pairwise disjoint dyadic intervals of length $\le\lambda$, each with $m(I\cap F)\ge\frac16m(I)$.

(b) $\displaystyle m(W(F)\setminus F)\ \ge\ \frac1n\Bigl[m(F\setminus A_t(F))-m(F\cap B)-\frac{6nt}\lambda\,m(F)\Bigr]+2\,m(F\cap B).$

(c) If $\lambda\ge48nt$, then $m(W(F)\setminus F)\ge\frac1n\bigl[m(F\setminus A_t(F))-\frac18m(F)\bigr]$.

*Proof.* (a) White intervals are disjoint; two maximal dyadic subintervals of $J$ are disjoint or nested, and nested contradicts
maximality; stopping intervals lie in black intervals. The density bound holds by definition.

*Black part.* Let $J$ be black and $I\in\mathcal S(J)$. Then $I\ne J$ (as $m(J\cap F)<\frac16 m(J)$), so $I\subsetneq\widehat I\subset J$,
and by maximality $m(\widehat I\cap F)<\frac16m(\widehat I)=\frac13m(I)$. Hence $m(I\cap F)<\frac13m(I)$ and
$m(I\setminus F)>\frac23m(I)>2m(I\cap F)$. By Lebesgue's differentiation theorem along dyadic intervals, for a.e. $\theta\in F$ the
dyadic intervals containing $\theta$ have $F$-density $\to1$; for such $\theta\in J$ some dyadic $I\ni\theta$, $I\subset J$, has
density $\ge\frac16$, and the largest dyadic interval between $I$ and $J$ containing $\theta$ with this property belongs to
$\mathcal S(J)$. So $\mathcal S(J)$ covers a.e. point of $F\cap J$, and $m\bigl((\bigcup\mathcal S(J))\setminus F\bigr)\ge2m(F\cap J)$.
Summing over black $J$: $m((W(F)\cap B)\setminus F)\ge2m(F\cap B)$.

*White part (exits).* For $\theta\in F\setminus A_t(F)$ let $\kappa(\theta)=\min\{k\in\{1,\dots,n\}:\theta+kt\notin F\}$, $X_k=\{\kappa=k\}$
(measurable), so $F\setminus A_t(F)=\bigsqcup_{k=1}^nX_k$, and let $e(\theta)=\theta+\kappa(\theta)t\notin F$ ("exit point"). Let
$S=\{\theta\in F\setminus A_t(F):e(\theta)\in W_1\}$ and $S_k=S\cap X_k$. The translate $S_k+kt$ is contained in $W_1\setminus F$ and has
measure $m(S_k)$, hence
$$m(W_1\setminus F)\ \ge\ \max_km(S_k)\ \ge\ \frac1n\,m(S).$$

*What is lost.* Let $\theta\in(F\setminus A_t(F))\setminus S$, i.e. $e(\theta)\in B$, and let $J\ni\theta$. Since $0<\kappa(\theta)t\le nt\le\lambda$,
$e(\theta)\in J\cup J^+$. If $J$ is black, $\theta\in F\cap B$. If $J$ is white, then $e(\theta)\notin J$, so $e(\theta)\in J^+$, $J^+$ is
black, and (in the lifted coordinate) $r_J\le e(\theta)\le\theta+nt$, where $r_J$ is the right endpoint of $J$; thus
$\theta\in[r_J-nt,r_J)$. Therefore, with $N_{wb}=\#\{J\text{ white}:J^+\text{ black}\}$,
$$m\bigl((F\setminus A_t(F))\setminus S\bigr)\le m(F\cap B)+nt\,N_{wb},\qquad N_{wb}\le\#\{J\text{ white}\}\le\frac{m(F)}{\lambda/6}.$$
**This is the point:** the loss is $\le m(F\cap B)+\frac{6nt}\lambda m(F)$, proportional to $m(F)$; NNS bound the corresponding
quantity by $(\frac n M+\gamma)m(B_\omega)$, proportional to the total length of the black intervals.

Combining, $m(W(F)\setminus F)=m(W_1\setminus F)+m((W(F)\cap B)\setminus F)\ge\frac1nm(S)+2m(F\cap B)$, and
$m(S)\ge m(F\setminus A_t(F))-m(F\cap B)-\frac{6nt}\lambda m(F)$, which is (b). For (c), $\frac{6nt}\lambda\le\frac18$ and
$2m(F\cap B)-\frac1nm(F\cap B)\ge0$. $\square$

*Measurability.* For $F=E_\omega$, whether $I\in\mathcal J(E_\omega)$ is decided by the countably many measurable functions
$\omega\mapsto m(I'\cap E_\omega)$, $I'\in\mathcal D$. So $\Omega_I:=\{\omega:I\in\mathcal J(E_\omega)\}$ is measurable, and Lemma B
applies to $W=\bigcup_I\Omega_I\times I=\{(\omega,\theta):\theta\in W(E_\omega)\}$. Also $A_t(E_\omega)=(\bigcap_{k=0}^n(E-kt))_\omega$.

*Numerical sanity check* [numerical, evidence only]: `code_blind_B/check_lemmaC.py` verifies (a)–(c) and the intermediate
inequalities in exact integer arithmetic on $\mathbb Z_{2^{15}}$ for 2686 random sets (unions of random intervals, multi-level
Cantor-type sets, dust plus an interval, Bernoulli sets, random multiscale sets, Cantor sets with hole density $\asymp1/n$),
random $n\in[2,32]$, $t$, $\lambda$: all checks pass (`check_lemmaC_out.txt`). At the progression-failure step used in §4 the
observed gain is $\ge2.58\cdot\frac{3\mu}{8n}$ on Cantor sets with hole density $\asymp\frac1n$, so the order $\frac\mu n$ of the
guaranteed gain cannot be improved in general within this scheme.

## 4. Proposition D — one spreading step: gain $\ge\frac{3\mu}{8n}$ at cost $e^{O(n\log n+\log(1/\mu))}$

For $x\in(0,1)$ and $n=n(x)$ put
$$L_D(x)=1+5(6A)^{2n+1}\Bigl[1+(96n)^{2n}(C_2n)^{4n}\,\frac{4(n+1)}x\Bigr].$$

**Proposition D.** Let $(E,f,b)$ be admissible, $x:=\mu(E)<\frac9{10}$, $n:=n(x)$. Then at least one of the following holds:

- **(D1)** $\|f\|^2\le\frac5x\,L_D(x)\int_E|f-b|^2\,d\mu$;
- **(D2)** there is a measurable $\widetilde E\supset E$ with $\mu(\widetilde E)\ge x\bigl(1+\frac3{8n}\bigr)$ and
  $\int_{\widetilde E}|f-b|^2\,d\mu\le L_D(x)\int_E|f-b|^2\,d\mu$.

*Proof.* For $t\ge0$ let $A_t=\bigcap_{k=0}^n(E-kt)\subset E$ and $a(t)=\mu(A_t)$. Since
$|\mathbf 1_{A_t}-\mathbf 1_{A_s}|\le\sum_{k}|\mathbf 1_{E-kt}-\mathbf 1_{E-ks}|$ and translation is continuous in $L^1(Q)$ (as in the
paper's Lemma `lem:Delta`), $a$ is continuous, and $a(0)=x$. Write $\varepsilon_0^2=\frac{4(n+1)}x\int_E|f-b|^2$.

*Case I: $a(t)<\frac x2$ for some $t\in(0,\frac1{48n}]$.* Let $\tau_*=\sup\{\tau>0:a(t)\ge\frac x2\ \forall t\in(0,\tau]\}$. By
continuity $\tau_*>0$, $a\ge\frac x2$ on $(0,\tau_*]$, and $\tau_*$ is a limit from the right of points where $a<\frac x2$
(otherwise $\tau_*$ would not be the supremum), so $a(\tau_*)=\frac x2$; moreover $\tau_*<\frac1{48n}$. By (N1), $n\ge d(\frac x2)$,
so (BB2) with $\varrho=\frac x2$, $\tau=\tau_*$ gives $f\in\mathrm{Exp}_{\tt loc}(n,\tau_*,\varepsilon,L^2(\Omega))$ for every
$\varepsilon>\varepsilon_0$. Let $r=\lfloor\log_2\frac1{48n\tau_*}\rfloor\ge0$, $\lambda=2^{-r}\in[48n\tau_*,96n\tau_*)$ and
$M=\lambda/\tau_*\in[48n,96n)$; note $\tau_*<1$.

Apply Lemma C to every section $F=E_\omega$ with $t=\tau_*$ and this $\lambda$, and let $W=\{(\omega,\theta):\theta\in W(E_\omega)\}$.
By Lemma C(c), integrated over $\omega$ (note $A_{\tau_*}(E_\omega)=(A_{\tau_*})_\omega$),
$$\mu(W\setminus E)\ge\frac1n\Bigl[\mu(E\setminus A_{\tau_*})-\frac x8\Bigr]=\frac1n\Bigl[x-\frac x2-\frac x8\Bigr]=\frac{3x}{8n}.$$
By Lemma C(a) and the measurability remark, Lemma B applies with $\gamma=\frac16$, $\tau=\tau_*$, this $M$ (all intervals have length
$\le\lambda=M\tau_*$):
$\int_W|f-b|^2\le5(6A)^{2n+1}\bigl[\int_E|f-b|^2+(96n)^{2n}(C_2n)^{4n}\varepsilon^2\bigr]$ for every $\varepsilon>\varepsilon_0$. The set
$W$ does not depend on $\varepsilon$, so we may let $\varepsilon\downarrow\varepsilon_0$. With $\widetilde E=E\cup W$:
$\mu(\widetilde E)=x+\mu(W\setminus E)\ge x(1+\frac3{8n})$ and
$\int_{\widetilde E}|f-b|^2\le\int_E|f-b|^2+\int_W|f-b|^2\le L_D(x)\int_E|f-b|^2$. This is (D2).

*Case II: $a(t)\ge\frac x2$ for all $t\in(0,\frac1{48n}]$.* Put $\tau=\frac1{48n}<1$ and $M=\frac1\tau=48n$; by (BB2),
$f\in\mathrm{Exp}_{\tt loc}(n,\tau,\varepsilon,L^2(\Omega))$ for $\varepsilon>\varepsilon_0$. Use $\lambda=1$ in Lemma C: for each $\omega$,
$\mathcal J(E_\omega)=\{[0,1)\}$ if $m(E_\omega)\ge\frac16$, and $\mathcal J(E_\omega)=\mathcal S([0,1))$ otherwise. By Lemma B (all
intervals have length $\le1=M\tau$) and $\varepsilon\downarrow\varepsilon_0$, $W:=\{(\omega,\theta):\theta\in W(E_\omega)\}$ satisfies
$\int_W|f-b|^2\le(L_D(x)-1)\int_E|f-b|^2$ (as $48n<96n$). By the black part of the proof of Lemma C,
$m(W_\omega\setminus E_\omega)\ge2m(E_\omega)$ if $m(E_\omega)<\frac16$; and $W_\omega=\mathbb T$ if $m(E_\omega)\ge\frac16$. Let
$\Omega_L=\{\omega:m(E_\omega)>1-\frac1n\}$.

- (IIa) If $\int_{\Omega_L}m(E_\omega)\,d\mathcal P\le\frac x2$: for $\omega\notin\Omega_L$ the gain $m(W_\omega\setminus E_\omega)$ is
  $\ge2m(E_\omega)$ (if $m(E_\omega)<\frac16$) or $=1-m(E_\omega)\ge\frac1n\ge\frac{m(E_\omega)}n$ (if $\frac16\le m(E_\omega)\le1-\frac1n$).
  Hence $\mu(W\setminus E)\ge\frac1n\int_{\Omega\setminus\Omega_L}m(E_\omega)\,d\mathcal P\ge\frac x{2n}\ge\frac{3x}{8n}$, and
  $\widetilde E=E\cup W$ gives (D2).
- (IIb) If $\int_{\Omega_L}m(E_\omega)\,d\mathcal P>\frac x2$: then $\mathcal P(\Omega_L)>\frac x2$ and $\Omega_L\times\mathbb T\subset W$
  (as $1-\frac1n\ge\frac16$). By the basic fact of §0, $\int_{\Omega_L\times\mathbb T}|f-b|^2\ge0.9\,\mathcal P(\Omega_L)\|f\|^2>0.45\,x\|f\|^2$,
  so $\|f\|^2\le\frac1{0.45x}\int_W|f-b|^2\le\frac5xL_D(x)\int_E|f-b|^2$. This is (D1). $\square$

(Case II replaces the "many long sections" lemma of NNS/the paper; no sub-Gaussian estimate is needed.)

**Cost bound.** Let $C_2'=\max(C_2,1)$, $\beta_2=1.5+2.2\log(6A)+2\log96+4\log C_2'$, $C_D=2B(\beta_2+6\log(2B))+12B+1$. Then for
$x\in(0,1)$
$$\log L_D(x)\le\Lambda(x):=C_D\,L(x)\bigl(1+\log L(x)\bigr),$$
and $\Lambda$ is non-increasing. *Proof.* With $Y=(96n)^{2n}(C_2n)^{4n}\frac{4(n+1)}x\ge1$, $L_D\le11(6A)^{2n+1}Y$, so
$\log L_D\le\log11+2.2n\log(6A)+2n\log96+4n\log C_2'+6n\log n+\log(4(n+1))+L$ (using $2n+1\le2.2n$ by (N2) and
$\log\frac1x\le L$). Since $n\ge5$, $\log11+\log(4(n+1))\le1.5n$, so $\log L_D\le\beta_2n+6n\log n+L$. By (N4), $n\le2BL$ and
$\log n\le\log(2B)+\log L$, whence $\log L_D\le2BL(\beta_2+6\log2B)+12BL\log L+L\le C_DL(1+\log L)$. $\square$

## 5. The recursion and H1

Let $\psi(x)=x\bigl(1+\frac3{8n(x)}\bigr)$ (increasing, since $n(\cdot)$ is non-increasing) and $\Lambda'(x)=\log\frac5x+\Lambda(x)$
(non-increasing). Since $\log\frac5x\le L(x)$: $\Lambda'(x)\le(1+C_D)L(x)(1+\log L(x))$.

**Lemma E.** For $x\in(0,\frac9{10})$: $D(x)\le e^{\Lambda'(x)}\,D\bigl(\min\{\psi(x),\frac9{10}\}\bigr)$.

*Proof.* Let $(E,f,b)$ be admissible with $y=\mu(E)\ge x$. If $y\ge\frac9{10}$, the ratio is $\le2\le\frac5x\le e^{\Lambda'(x)}$ by
(BB1). If $y<\frac9{10}$, apply Proposition D at $y$. In case (D1) the ratio is $\le\frac5yL_D(y)\le\frac5xe^{\Lambda(x)}=e^{\Lambda'(x)}$.
In case (D2) the triple $(\widetilde E,f,b)$ is admissible, $\mu(\widetilde E)\ge\psi(y)\ge\psi(x)$, so
$\|f\|^2\le D(\min\{\psi(x),\frac9{10}\})\int_{\widetilde E}|f-b|^2\le D(\min\{\psi(x),\frac9{10}\})\,e^{\Lambda(x)}\int_E|f-b|^2$. As $D\ge1$,
all cases are covered. $\square$

**Theorem H1′.** For every $\nu\in(0,1]$,
$$\log D(\nu)\le\log2+C_H\,L(\nu)^3\bigl(1+\log L(\nu)\bigr),\qquad L(\nu)=\log\frac{12}\nu,\quad C_H=\frac{160B(1+C_D)}9 .$$

*Proof.* For $\nu\ge\frac9{10}$ use (BB1). Otherwise let $\mu_0=\nu$, $\mu_{k+1}=\psi(\mu_k)$; since $n(\mu_k)\le n(\nu)$, $\mu_k$ grows
at least geometrically and there is a first $s$ with $\mu_s\ge\frac9{10}$; also $\mu_s\le\frac{43}{40}\mu_{s-1}<1$ by (N2). Iterating
Lemma E and using (BB1), $\log D(\nu)\le\log2+\sum_{k<s}\Lambda'(\mu_k)$. Fix $k<s$, write $L_k=L(\mu_k)$, $n_k=n(\mu_k)\le2BL_k$. Then
$\mu_{k+1}-\mu_k=\frac{3\mu_k}{8n_k}\ge\frac{3\mu_k}{16BL_k}$, i.e. $1\le\frac{16BL_k}3\cdot\frac{\mu_{k+1}-\mu_k}{\mu_k}$. For
$x\in[\mu_k,\mu_{k+1}]$: $x\le\frac{43}{40}\mu_k$, so $\frac1{\mu_k}\le\frac5{4x}$, $L_k\le\log\frac{15}x\le2L(x)$ (as $x<1$), and
$1+\log L_k\le2(1+\log L(x))$. Hence
$$\Lambda'(\mu_k)\le(1+C_D)\frac{16B}3\,L_k^2(1+\log L_k)\frac{\mu_{k+1}-\mu_k}{\mu_k}\le(1+C_D)\frac{160B}3\int_{\mu_k}^{\mu_{k+1}}L(x)^2\bigl(1+\log L(x)\bigr)\frac{dx}x .$$
Summing over $k<s$ and substituting $u=L(x)$:
$\sum_{k<s}\Lambda'(\mu_k)\le(1+C_D)\frac{160B}3\int_{\log12}^{L(\nu)}u^2(1+\log u)\,du\le C_HL(\nu)^3(1+\log L(\nu))$. $\square$

**Corollary H1 (normalised).** There is an absolute $C$ such that for every admissible $(E,f,b)$ with $\mu=\mu(E)\in(0,1)$:
$$\int_Q|f|^2\,d\mu\le\exp\Bigl(C\log^3\frac2\mu\cdot\max\Bigl\{1,\log\log\frac2\mu\Bigr\}\Bigr)\int_E|f-b|^2\,d\mu .$$
Consequently $(\mathrm{DI}_\kappa)$ holds for every $\kappa>3$, i.e. $\kappa^*\le3$.

*Proof.* $\|f\|^2\le D(\mu)\int_E|f-b|^2$. For $\mu<1$: $L(\mu)\le3.59\log\frac2\mu$ and $1+\log L(\mu)\le2.28+\log\log\frac2\mu$. If
$\mu\le2e^{-e}$ then $\log\log\frac2\mu\ge1$ and $\log D(\mu)\le\log2+3.28\cdot3.59^3C_H\log^3\frac2\mu\log\log\frac2\mu$; if
$\mu>2e^{-e}$ then $D(\mu)\le D(2e^{-e})$, a constant, and $\log^3\frac2\mu\ge(\log2)^3$. For $\kappa>3$:
$\log^3\frac2\mu\max\{1,\log\log\frac2\mu\}\le C_\kappa\log^\kappa\frac2\mu$ because $\log\frac2\mu\ge\log2$. $\square$

*Remarks.* (i) As in the paper's Corollary `cor:main`, this gives
$\mu\{|f-b|<e^{-\lambda}\|f\|\}\le2\exp\bigl(-c(\lambda/\log(2+\lambda))^{1/3}\bigr)$. (ii) Iterating Lemma E $\le2n(\nu)+1$ times gives
$D(\nu)\le\exp\bigl(CL(\nu)^2(1+\log L(\nu))\bigr)D(\min\{2\nu,\frac9{10}\})$: the doubling lemma of Problem `prob:DL` **up to a factor
$\log L$** in the exponent. The full Problem DL (cost $e^{O(L^2)}$) and the removal of the $\log\log$ are not obtained: the
$\log\log$ comes from $(C_1n)^{4n}$ in (BB3) and from $M^{2n}$ with $M\asymp n$.

## 6. H2 — coarse sets: exponent 2 in one step

**Theorem H2′.** There is an absolute $c_H$ with the following property. Let $(E,f,b)$ be admissible, $\mu=\mu(E)<1$, $\ell\in(0,1]$,
and suppose that for a.e. $\omega$ the section $E_\omega$ is a union of arcs, each of length $\ge\ell$. Then
$$\|f\|^2\le\exp\Bigl(c_H\,L(\mu)\Bigl(L(\mu)+\log\frac1\ell\Bigr)\Bigr)\int_E|f-b|^2\,d\mu,\qquad L(\mu)=\log\frac{12}\mu .$$
In particular, if $\ell\ge\mu^{C_0}$ ($C_0>0$), then $\|f\|^2\le\exp(c_H(1+C_0)L(\mu)^2)\int_E|f-b|^2\le\exp(13c_H(1+C_0)\log^2\frac2\mu)\int_E|f-b|^2$.

*Proof.* Let $n=n(\mu)$ and $\tau=\frac\ell{2n}\le\frac1{10}$.

*Progression condition.* Fix $\omega$ with $E_\omega\ne\mathbb T$ a union of arcs of length $\ge\ell$. Every point of $E_\omega$ lies in an
arc of length $\ge\ell$ contained in $E_\omega$, so each connected component $K$ of $E_\omega$ is an arc of length $|K|\ge\ell$ (and there
are at most $1/\ell$ of them). If $K$ has endpoints $a<a+|K|$ and $t\in(0,\tau]$, then $nt\le\frac\ell2\le\frac{|K|}2$ and every
$\theta\in(a,a+|K|-nt)$ satisfies $\theta+kt\in K$ for $0\le k\le n$; so $m(\bigcap_{k=0}^n(K-kt))\ge|K|-nt\ge\frac{|K|}2$. Summing over the
disjoint components, $m(\bigcap_k(E_\omega-kt))\ge\frac12m(E_\omega)$ (trivial if $E_\omega=\mathbb T$). Integrating,
$\mu(\bigcap_{k=0}^n(E-kt))\ge\frac\mu2$ for all $t\in(0,\tau]$. By (N1) and (BB2),
$f\in\mathrm{Exp}_{\tt loc}(n,\tau,\varepsilon,L^2(\Omega))$ for every $\varepsilon>\varepsilon_0$, $\varepsilon_0^2=\frac{4(n+1)}\mu\int_E|f-b|^2$.

*One step over whole sections.* Let $\Omega'=\{\omega:m(E_\omega)\ge\frac\mu2\}$. Since $\int_{\Omega\setminus\Omega'}m(E_\omega)<\frac\mu2$,
$\mathcal P(\Omega')\ge\int_{\Omega'}m(E_\omega)>\frac\mu2$. Apply Lemma B with $M=\frac1\tau=\frac{2n}\ell$, $\gamma=\frac\mu2$,
$\Omega_{[0,1)}=\Omega'$ and $\Omega_I=\emptyset$ for $I\ne[0,1)$ (length $1=M\tau$; density $m(E_\omega)\ge\gamma$ on $\Omega'$); with
$W=\Omega'\times\mathbb T$ and $\varepsilon\downarrow\varepsilon_0$:
$$0.45\,\mu\|f\|^2<\int_W|f-b|^2\le5\Bigl(\frac{2A}\mu\Bigr)^{2n+1}\Bigl[1+\Bigl(\frac{2n}\ell\Bigr)^{2n}(C_2n)^{4n}\frac{4(n+1)}\mu\Bigr]\int_E|f-b|^2,$$
the lower bound by the basic fact of §0. Taking logarithms, with $n\le2BL$, $\log n\le\log2B+L$, $\log\frac1\mu\le L$ and $L\ge\log12$,
every term is $\le c\,L(L+\log\frac1\ell)$: $(2n+1)\log\frac{2A}\mu\le4.4BL(\log2A+L)$, $2n\log\frac{2n}\ell\le4BL(\log4B+L)+4BL\log\frac1\ell$,
$4n\log(C_2'n)\le8BL(\log C_2'+\log2B+L)$, and the remaining terms ($\log\frac1{0.45\mu}+\log10+\log\frac{4(n+1)}\mu$, using
$1+Y\le2Y$ for the bracket) are $\le3L+4+\log(12B)$. This gives the claim with an absolute $c_H$
(depending only on $A,B,C_2$). For the last form use $L(\mu)\le3.59\log\frac2\mu$. $\square$

*Remarks.* (i) The hypothesis enters only through the progression condition at scale $\ell/(2n)$; any set satisfying
$\mu(\bigcap_{k\le n}(E-kt))\ge\frac12\mu$ for $t\le\tau$ obeys the same bound with $\ell$ replaced by $2n\tau$. (ii) **The dependence on
$\ell$ (on $C_0$) cannot be removed unless $\kappa^*=2$:** finite unions of rectangles $\Omega_i\times I_i$ ($I_i$ arcs) are dense in
the measure algebra of $Q$, and $E\mapsto\int_E|f-b|^2$ is absolutely continuous, so a bound $\exp(CL^2)$ uniform in $\ell$ would give
$(\mathrm{DI}_2)$ for all sets. (iii) H2 does not use H1. For the single-scale sets of the paper's Lemma `lem:singlescale` with
$\ell\ge\mu^{C_0}$, Theorem H2′ gives the whole inequality, not only one step.

## 7. Self-audit (points a hostile referee should check)

1. **Lemma A uses the proof, not the statement, of NNS Lemma 2.2.** I re-derived it from Appendix B: $\Lambda$, the spectral
   pieces $g_k$, $h_k=D_kg_k$ and $\Phi=|g_0|+\sum\mathfrak M\tilde h_k$ are built before any partition is chosen; Lemma B.1 is valid on
   every interval $J\subset[0,1]$; the factor is $\max(1,m(J)/\tau)^{n_k}\le M^n$. Intervals much shorter than $\tau$ are allowed
   (factor $\le1$). This is the only place where intervals of different lengths enter.
2. **Lemma B** is NNS Lemma C.1 for an $\omega$-dependent family of disjoint dyadic intervals; Turán's lemma (BB4) is scale
   invariant, so only the density $\gamma$ matters. Measurability: countable union of rectangles. Exceptional null sets: countably
   many intervals.
3. **Lemma C** is elementary and deterministic. The two counts that replace NNS Lemma C.2 are: (exit translates) the $n$ maps
   $X_k\to X_k+kt$ are injective translations, giving the factor $\frac1n$; (loss) an exit lands in a black interval only if the
   starting point is in a black interval or within $nt$ of the right end of a white interval followed by a black one, and the
   number of white intervals is $\le6m(F)/\lambda$. Stopping intervals: parent density $<\frac16$ forces density $<\frac13$;
   a.e. covering by dyadic Lebesgue differentiation. Checked numerically in exact arithmetic (§3).
4. **Choice of $\tau$.** The progression scale is the first failure point $\tau_*$ of $a(t)=\mu(\bigcap_{k\le n}(E-kt))\ge\frac\mu2$
   (continuity of $a$), not the scale $s_0/n$ given by $\Delta_s(E)=\frac\mu{2n}$ as in NNS §2.13; at $\tau_*$ exactly half of $E$
   exits within $n$ steps, which is what Lemma C needs. If no failure occurs below $\frac1{48n}$ (Case II), whole sections are used.
5. **The set $\widetilde E$ does not depend on $\varepsilon$** (it is defined from $E$, $n$, $\tau_*$, $\lambda$ only), so passing to
   $\varepsilon=\varepsilon_0$ is immediate.
6. **Constants.** All constants are explicit in $A$ (Turán), $C_1,C_2$ (NNS Appendices A–B, through $C_2$), $c_0$ (dimension lemma,
   through $B$): $C_D$ in §4, $C_H=160B(1+C_D)/9$ in §5, $c_H$ in §6.
7. **Consistency checks.** (a) The NNS extremal example ($E_N=X_N\times[-e^{-CN},e^{-CN}]$, loss $e^{cN^2}$, $L\asymp N$) is consistent
   with both H1 and H2 (its sections are arcs of length $\mu^{O(1)}$, and H2′ gives $e^{O(L^2)}$, matching the lower bound). (b) The
   paper's Heuristic `heur:cantor` (single-scale spreading cannot beat exponent 4 on Cantor-type sets) rests on the per-step cost
   $M^{2n}\ge\exp(2n\log\frac1{\eta\mu})$, i.e. on the NNS choice $M\asymp n/\Delta$; with Lemma C one may take $M\asymp n$ and
   $\gamma=\frac16$, the per-step cost on those sets is $e^{O(n\log n)}$ and the heuristic count gives exponent $3+o(1)$, in agreement
   with H1. The heuristic is therefore not an obstruction (it was labelled heuristic in the paper). (c) The guaranteed gain
   $\frac{3\mu}{8n}$ is of the right order for this scheme (numerics in §3: Cantor sets with hole density $\asymp\frac1n$ gain only
   $\approx2.6\times\frac{3\mu}{8n}$ at the step), so $\kappa^*\le3$ is the natural limit of spreading with progressions of length
   $n\asymp L$.
8. **What is not proved.** $(\mathrm{DI}_3)$ itself (the $\log\log$ factor remains), Problem DL with cost $e^{O(L^2)}$, and any
   improvement of the lower bound $\kappa^*\ge2$.

## 8. Verdicts (level 1)

### 8.1 H1 ($\kappa^*\le3$) — **VALID**, with two normalisation fixes
The literal statement in the task needs two fixes, both of the kind allowed by "or the paper's equivalent normalisation":
- *The constant $b$.* For unrestricted constants the inequality is false: $f=\varphi_0=\xi_0$, $b\equiv1$, $E=\{\xi_0=1\}\times\mathbb T$
  give $\mu(E)=\frac12$, $\int_E|f-b|^2=0<\|f\|^2=1$. With the paper's condition ($b$ a random constant, $\|b\|_\infty<\frac1{20}\|f\|$;
  this covers $b=0$) it is proved.
- *The factor $\log\log\frac2\mu$* is negative for $\mu>\frac2e$, so the literal right-hand side would be $<\int_E|f-b|^2\le\|f\|^2$
  there (false for $b=0$, $f\ne0$). Replace it by $\max\{1,\log\log\frac2\mu\}$, or use $\log\frac{12}\mu$ and $\log\log\frac{12}\mu$.

Proved (Theorem H1′, Corollary H1): $\log D(\nu)\le\log2+C_H\log^3\frac{12}\nu\bigl(1+\log\log\frac{12}\nu\bigr)$, i.e.
$\int_Q|f|^2\le\exp\bigl(C\log^3\frac2\mu\max\{1,\log\log\frac2\mu\}\bigr)\int_E|f-b|^2$; hence $(\mathrm{DI}_\kappa)$ for every $\kappa>3$
and $\kappa^*\le3$. **Exponent obtained: $3$ (with an extra $\log\log$ factor).** Key idea: the measure lost to black intervals in
the NNS spreading step is proportional to $\mu(E)$ (Lemma C), and the black part of $E$ is itself at least doubled by filling
dyadic stopping intervals of density in $[\frac16,\frac13)$; so every step gains $\ge\frac{3\mu}{8n}$ at cost
$e^{O(n\log n+\log(1/\mu))}$ instead of $e^{O(n\log(n/\mu))}$. In the language of the hint (Lemma C(b) with $\lambda\ge48n\tau_*$):
if the black part satisfies $\mu(E\cap B)\ge\frac\mu{16}$, the stopping intervals alone gain $\ge2\mu(E\cap B)\ge\frac\mu8$ (and the
step at least doubles the measure when $\mu(E\cap B)\ge\frac\mu2$); otherwise the exit count gains
$\ge\frac1n(\frac38-\frac1{16})\mu=\frac{5\mu}{16n}$. Both cases are cheap, and the recursion
$\log D\lesssim\int_\nu^1n(x)L(x)\log L(x)\frac{dx}x$ gives $L^3\log L$.

### 8.2 H2 (exponent 2 for coarse sets) — **VALID**
Proved (Theorem H2′): if every section of $E$ is a union of arcs of length $\ge\ell$, then
$\|f\|^2\le\exp\bigl(c_HL(L+\log\frac1\ell)\bigr)\int_E|f-b|^2$ with $L=\log\frac{12}{\mu(E)}$; for $\ell\ge\mu(E)^{C_0}$ this is
$\exp(c_H(1+C_0)L^2)$, **exponent 2**, with a constant that must depend on $C_0$ unless $\kappa^*=2$ (Remark (ii) of §6). Key idea:
the arcs give the progression condition at scale $\ell/(2n)$, and a single spreading step over whole circles (white = sections of
relative measure $\ge\mu/2$) costs only $(C/\mu)^{2n+1}(2n/\ell)^{2n}(Cn)^{4n}$.

### 8.3 Comparison with the written proof
Not performed: the second-pass constructor file is outside what I was allowed to read. For the coordinator's comparison, the
load-bearing steps of this reconstruction are: Lemma A (one error function for intervals of all lengths $\le M\tau$), Lemma C
(loss proportional to $\mu(E)$ plus stopping intervals in black intervals), the choice of $\tau$ as the first failure point of the
progression condition, and the recursion of §5.

