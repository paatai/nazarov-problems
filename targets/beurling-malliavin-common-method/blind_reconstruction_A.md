Curated by Paata Ivanisvili

# Blind reconstruction A (N150, target `beurling-malliavin-common-method`)

Statements file: `blind_statements_A.md`, md5 c2b73b3f4d4bd9d692c94f8f5e298617. Complete proofs: `targets/bm-common-approach/constructor_A.md` (called **[C]** below), md5 d3bf150fa4f1064f016aeb75ddeba596.
Level 1 (hypotheses and conclusions only). First version of this report: 22 December 2026, 00:11 PT; final time at the end of the file.

## 1. Verdicts

| statement | verdict | where the proof is | only admissible tools? |
|---|---|---|---|
| **S1** (test with prescribed zeros) | **VALID** | [C] §2 (2.1)–(2.4), Proposition 6.1 | yes |
| **S2** (majorant for prescribed zeros) | **VALID** | [C] Lemmas 3.1, 3.3, 4.1, Propositions 5.1, Theorem A′ with $\Omega=0$ | yes |
| **S3** (hard half of BM2) | **VALID** | S1 + S2; [C] Corollary 7.2 | yes: no BM1, no multiplier theorem, no completeness theorem |
| **S4(a)** (Lipschitz weight and zeros) | **VALID** | [C] Theorem A, §7 | yes |
| **S4(b)** (finite energy and zeros) | **VALID** | [C] §12.1, §12.2 (Theorem F) | yes; one step (Lemma 12.2) is a duality argument in $L^2(I)$ and not an explicit formula |
| **S5**, (1)⇔(2)⇔(3) | **VALID** | [C] §12.3 (Theorem G) | (3)⇒(2): yes. (1)⇒(3): with integrability of $\log|f|$, as allowed |
| **S5**, equivalence with (4) | **VALID** | [C] §12.3 | yes |

No correction of the statements is needed. Comments on the statements are in Section 5.

## 2. Files seen, with times (PT)

*21 December 2026.* About 22:45–22:50: the sheet N150, `catalog/recheck/sweep2_E2.md`, `catalog/recheck/G.md`, and `targets/bm-energy-real-variable/NOTE.md` (an older target on N151, version of 8–11 December). That note describes the method of Mashreghi–Nazarov–Havin and of Vasilyev and mentions a "quantized test" (jumps of $hu$ by multiples of $\pi$ are real zeros); so the *idea* behind S1 was known to me
from there and from the task text, which proposed a "double obstacle" formulation. 23:38: list of file names of this folder. 23:38: my own `targets/bm-common-approach/SKETCH.md` written (complete route for S1–S4(a)). 23:39: `MAIN_READY.txt` of this folder (claims, one line each); this was before the instruction not to open it. 23:40–23:41: `blind_statements_A.md` of this folder.
*Not opened at any time:* `constructor_A.md`, `SKETCH.md`, `code_A/` and any audit file of this folder; any file of `beurling-malliavin-real-variable`. *22 December.* 00:05–00:10: web searches, after the proofs were written ([C] §15); no text of an older copy of this repository was opened.

So S1–S4(a) were reconstructed from my own route, fixed before the statements were read; for S4(b) and S5 the statements themselves (heavy cells, the quantity $m_I$) were a hint, the proofs are mine.

## 3. The route in short

*Notation.* $|D|u=(hu)'$ (distributions). "$hu+\eta x-\pi n_\Lambda$ is a.e. nondecreasing" means $|D|u=\pi\mu-\eta\,dx$ with a measure $\mu\ge\nu_\Lambda=\sum_\Lambda\delta_\lambda$.

**Kernel.** $k$ = smooth average over $1<M<2$ of $G_M(s)=\log\frac{M+\sqrt{M^2-s^2}}{|s|}$ ($|s|<M$), $0$ for $|s|\ge M$. Then $k\ge0$, $\operatorname{supp}k\subset[-2,2]$, $k(s)\ge\log\frac1{|s|}$, and $|D|k(\frac{\cdot-t}L)=\pi\delta_t-\frac1Lb(\frac{\cdot-t}L)$ with $b\ge0$, $\int b=\pi$, $b(s)+|b'(s)|(1+|s|)\le C\min(1,s^{-2})$.

**One formula.** $u(x)=\int k\big(\frac{x-t}{L(t)}\big)dm(t)$, where $m$ contains the prescribed zeros $\nu_\Lambda$ and, if a weight is given, auxiliary zeros; every zero $t$ has its own scale $L(t)$. Then $u\ge0$ and $|D|u=\pi m-\int\frac1{L(t)}b\big(\frac{x-t}{L(t)}\big)dm(t)\,dx$.

**One lemma ([C] Lemma 3.1).** For a short family $\{I_j\}$ and $\varepsilon>0$ the function $L=\frac1\varepsilon+\sup_jAl_j\big(1+\frac{|x-c_j|}{A'l_j}\big)^{-2}\min\big(1,\frac{|x|}{|c_j|}\big)^2$ (finitely many $j$ omitted, $l_j=|I_j|$, $c_j$ the centre, $A=2/\varepsilon$, $A'$ large) satisfies: $L\ge|I_j|/\varepsilon$ on $I_j$, $|L'|\le\varepsilon$, $L\in L^1(P)$, and
$\int\beta\big(\frac{x-t}{L(t)}\big)\frac{dt}{L(t)}\le\int\beta+\varepsilon C_\beta$ for all $x$ whenever $0\le\beta\le C_\beta\min(1,s^{-2})$. The reason is $L(x+s)\le9L(x)+\kappa|s|^{2/3}L(x)^{1/3}$ for $|s|\le|x|/2$ with small $\kappa$.

**Where $\Lambda$ is too dense ([C] Lemma 4.1).** Rising sun lemma: for $\rho>D^*(\Lambda)$ there is a short disjoint family $I_j=(a_j,b_j]$ with $\#(\Lambda\cap I_j)=\rho|I_j|$ and no points of $\Lambda$ elsewhere (for a general measure: density $\le\rho$ elsewhere).

## 4. Proofs, statement by statement

**S2.** Let $D^*(\Lambda)<\rho<\sigma'$, $\{I_j\}$ as above, $L$ from the lemma, $u=\sum_{\lambda}k(\frac{\cdot-\lambda}{L(\lambda)})$ (for the finitely many $\lambda$ in omitted $I_j$ a large constant scale). On $I_j$ the mass is $\rho|I_j|$, and $|I_j|\le\varepsilon L$, so comparing $\nu_\Lambda|_{I_j}$ with $\rho\,dt|_{I_j}$ costs only the oscillation of
$t\mapsto\frac1{L(t)}b(\frac{x-t}{L(t)})$ on $I_j$: $\int\frac1{L}b\,d\nu_\Lambda\le\rho\big(\int\frac1Lb\,dt+\varepsilon\int L|\partial_t(\tfrac1Lb)|dt\big)\le\rho(\pi+C\varepsilon)$. Hence $|D|u\ge\pi\nu_\Lambda-\rho(\pi+C\varepsilon)-\text{small}\ge\pi\nu_\Lambda-\pi\sigma'$. $u\in L^1(P)$ since
$\int u\,dP\le C\int\frac{L}{1+t^2}d\nu_\Lambda\le C\rho\int L\,dP$; $u\in L^2_{loc}$ since locally only finitely many terms are $\ne0$. ([C] Propositions 5.1, Theorem A′.) $\square$

**S1.** Let $\pi R$ be the nondecreasing function, $\mu_0=dR$, $N(x)=R(x)+a_1x$ with $a_1=\frac12(\sigma-\frac\eta\pi)$, $s=N-[N]-\frac12$, $W=\pi hs$, $w_0=u+W$. Then $hw_0=\pi(n_\Lambda+[N])-\pi\sigma_1x+const$, $\sigma_1=\frac\eta\pi+a_1<\sigma$, so the outer function $O=e^{-w_0-ihw_0}$ satisfies $O=c\,e^{2\pi i\sigma_1x}\overline O$, and $f=O\cdot\big(\frac{e^{2\pi iax}-1}{2\pi iax}\big)^K$,
$Ka=\sigma-\sigma_1$, has spectrum in $[0,\sigma]$ once it is in $L^2$. The point is the estimate of $W$ from below when $dN$ has no bounded density. With $\mu_0(x,\tau)=\mu_0((x-\tau,x+\tau))$: $s(x+\tau)-s(x-\tau)\le\min(1,N(x+\tau)-N(x-\tau))$, so
$$W(x)\ge-\int_0^\varepsilon\min(1,\mu_0(x,\tau))\frac{d\tau}\tau-\log\frac1\varepsilon-C\log(2+|x|)-C .$$
On the other hand $\partial_y(P_y*u)=\eta-\pi P_y*\mu$, $\mu=\nu_\Lambda+\mu_0$, gives for a.e. $x$ the identity $u(x)=P_\varepsilon*u(x)-\eta\varepsilon+\frac12\int\log(1+\frac{\varepsilon^2}{(x-t)^2})d\mu(t)\ge P_\varepsilon*u(x)-\eta\varepsilon+\int_0^\varepsilon(\nu_\Lambda+\mu_0)(x,\tau)\frac{d\tau}\tau$. The two $\mu_0$-terms cancel in the right direction:
$$-w_0(x)\le-P_\varepsilon*u(x)-\int_0^\varepsilon\nu_\Lambda(x,\tau)\frac{d\tau}\tau+\log\frac1\varepsilon+C\log(2+|x|)+C\qquad(0<\varepsilon\le1). $$
This gives (a) for $\varepsilon\le1$; for $\varepsilon>1$ use $P_\varepsilon*u\le P_1*u+\eta(\varepsilon-1)$. With $\varepsilon=1$ the $\nu_\Lambda$-term gives $|f(x)|\le C|x-\lambda|^{n}$ near a point $\lambda$ of multiplicity $n$, so $f$ vanishes to order $\ge n$. (b): $-pw_0+p\theta u=-p(1-\theta)w_0-p\theta W$; the first term is $\le C\log(2+|x|)+C$, and
$\int e^{p\theta|W|}dP<\infty$ by Zygmund's theorem because $|s|\le\frac12$ and $p\theta<1$. $K$ large, independent of $p,\theta$, finishes the proof. ([C] Proposition 6.1.) $\square$

**S3.** S2 with $\sigma'\in(D^*(\Lambda),\sigma)$, then S1(a) with $\eta=\pi\sigma'$, $\varepsilon=1$: $e^{-P_1*u}\le1$. $\square$

**S4(a).** Cover $\{\Omega>0\}$ by the maximal dyadic intervals $J_i$ with $\sup_{J_i}\Omega\ge\frac12|J_i|$; they are disjoint, $\Omega\le|J_i|$ on $J_i$, and short because $\int_{J_i}\Omega\ge\gamma|J_i|^2$. Take $L$ for the union of the families $\{I_j\}$ and $\{J_i\}$, and $dm=d\nu_\Lambda+dt$. The term $dt$ does not change the balance ($\pi-\int\frac1Lb\,dt\ge-C\varepsilon$), and it gives
$u\ge\frac12L$, so $P_1*u\ge\frac14(L-1)\ge4\Omega-C$. Apply S1(a) with $\varepsilon=1$. ([C] §7.) $\square$

**S4(b).** Let $G=(q+1)\Omega$. Call a cell (of any size) heavy if $m_c(G)\ge\delta|c|$; let $\mathcal A$ be the maximal ones. Off $\bigcup\mathcal A$ (and off $(-1,1)$) $G=0$ a.e. For $c\in\mathcal A$ the parent $\hat c$ is not heavy, so there is $\mu_c$ on $\hat c$ with mass $<2\delta|c|$ and $\int\log\frac{8|c|}{|x-t|}d\mu_c\ge G$ a.e. on $c$.
*$\mathcal A$ is short:* $m_I(g)\le C\big(\frac1{|I|}\int_Ig+E_I(g)^{1/2}\big)$, $E_I$ the energy over $I\times I$ ([C] Lemma 12.2: by duality $m_I(g)=\sup\int g\nu$ over $\nu\ge0$ with potential $\le1$, and $|\int(g-g_I)(\nu-\nu(I))|\le CE_I(g)^{1/2}$ by Plancherel). So either $\int_cG\ge c\delta|c|^2$, or $E_c(G)\ge c\delta^2|c|^2$; in the second case, with $\kappa=G/x$ and $|x|\asymp2^j$ on $c$,
$E_c(G)\le9\cdot4^jE_c(\kappa)+$ a term that is absorbed, and $\sum_cE_c(\kappa)\le E(\kappa)<\infty$. Now take $L$ for $\{I_j\}\cup\mathcal A$ and $dm=d\nu_\Lambda+\sum_cd\mu_c+dt$ (finitely many cells and $(-1,1)$ get a finite measure and a large constant scale). Since $L\ge8|c|$ near $c$ and $k(s)\ge\log\frac1{|s|}$, $u\ge G$ a.e.; since $\sum\mu_c$ has density $O(\delta)$ at the scale $L$,
$|D|u\ge\pi\nu_\Lambda-\pi\sigma'$. S1(a) gives $|f|\le C_\varepsilon e^{-P_\varepsilon*u}\le C_\varepsilon\omega_\varepsilon$, and S1(b) with $\theta=\frac1{q+1}$ gives $\int|f|^p\omega^{-p}\le\int|f|^pe^{p\theta u}<\infty$ for $1\le p\le q$. ([C] §§12.1–12.2.) $\square$

**S5.** *(3)⇒(2).* Given $\varepsilon_0$, let $A_1$ be such that $P_{\varepsilon_0}*\Omega\le A_1P_1*\Omega^\flat$. $\mathcal A_{\delta/A_1}$ is the family of the maximal cells of length $\ge1$ with $m_c(A_1\Omega^\flat)\ge\delta|c|$; it is short by (3). The construction of S4(b) with $G=A_1\Omega^\flat$, $\Lambda=\emptyset$ gives $u\ge G-C$, $|D|u\ge-C\delta$. S1(a), $\varepsilon=1$.
*(1)⇒(3).* Let $|f|\le\omega_{\varepsilon_0}$, spectrum in $[0,\sigma]$, $u=-\log|f|\ge\gamma_0\Omega^\flat$, $|D|u=\pi\mu-\pi\sigma$. For a cell $c$, $h=|c|\geq 1$, the identity in S1 with $\varepsilon=h$ and $hP_h*\mu\le\sigma h+P_h*u$ show that on $c$ the function $u$ is at most $C(P_h*u(x_c)+\sigma h)$ plus the logarithmic potential of a measure on $\bar c$ of mass $\le C(P_h*u(x_c)+\sigma h)$ (mass outside $\bar c$ is moved to the
nearest point of $\bar c$). So $\gamma_0m_c(\Omega^\flat)\le C(P_h*u(x_c)+\sigma h)$, and for $\sigma\ll\gamma_0\delta$ every $c\in\mathcal A_\delta$ satisfies $P_{|c|}*u(x_c)\ge\delta'|c|$. *Disjoint intervals with this property form a short family* ([C] Lemma 8.2): the Poisson average is not local, so one first selects ([C] Lemma 8.1) a subfamily $\mathcal G$ that carries half of
$\sum|c|^2$ and has $\sum_{\mathcal G}\frac{|c|^2}{(t-x_c)^2+|c|^2}\le40\pi$ for all $t$.
*(4)⇒(1).* $f(\cdot+i)$. *(3)⇒(4)* under the regularity condition: $\Omega\le\alpha_1P_1*\Omega+b$, and (3) is invariant under $\Omega\mapsto\alpha_1\Omega$. ([C] §12.3.) $\square$

## 5. Tests and comments

1. *Not trivial, not false.* S3 is false for $\sigma<D^*(\Lambda)$ (easy half, [C] Theorem B), so the threshold is right; for $\sigma=D^*(\Lambda)$ the statements claim nothing. S2 for $\Lambda=\emptyset$: $u=0$. S1 for $\eta=0$, $u=0$, $\Lambda=\emptyset$ is trivial.
2. *Multiplicity.* $\Lambda=\{2^j\text{ with multiplicity }N_j\}$: S3 says that all $\sigma>0$ are possible if $\sum N_j^24^{-j}<\infty$. This agrees with the direct computation: the zero of order $N_j$ costs $\int k(\frac{x-2^j}{L_j})N_jdP\asymp N_jL_j4^{-j}$ with $L_j\asymp N_j/\varepsilon$.
3. *The criterion S5 on spikes.* $\Omega=\sum_jH_j\varphi(\cdot-2^j)$ with a fixed smooth bump $\varphi\ge0$, $\varphi\geq1$ on $[0,1]$, $\operatorname{supp}\varphi\subset[-1,2]$: $m_c(\Omega^\flat)\asymp\frac{H_j}{\log(2+|c|)}$ for the cells $c=[2^j,2^j+2^i)$, so $\mathcal A_\delta$ is short for all $\delta$ iff $\sum_j\big(\frac{H_j}{2^j\log(2+H_j)}\big)^2<\infty$.
This is exactly what zeros of order $\asymp H_j/\log(2+H_j)$ at $2^j$ give (item 2). Here $E(\Omega/x)<\infty$ means $\sum_jH_j^24^{-j}<\infty$, which is stronger by the factor $\log^2$; so S5 is not a reformulation of the energy theorem, and with $\Omega\asymp2^j$ at $2^j$ it admits a weight of infinite energy.
4. *Blocks do not cover $[-1,1)$.* Harmless: $\Omega^\flat$ is bounded there. In S4(b) this interval has to be treated separately, because $\Omega$ may be unbounded there.
5. *Strengthenings that come for free.* S1: for a.e. $x$, $|f(x)|\le C(1+|x|)^{-M}e^{-P_1*u(x)}\prod_{|x-\lambda|<1}|x-\lambda|$. S4(a): one-sided Lipschitz $\Omega$ suffices ([C] Remark 7.3). S3, S4(a) hold for complex $\Lambda$ with the zeros swept to $\mathbb R$ ([C] Remark 13.1). S4(a) holds with $e^{-\Omega}=1/\max(1,|F|)$, $F$ of Cartwright class (multiplier theorem with prescribed zeros, [C] Theorem H).
6. *Is BM1 hidden in the proof of S3?* No: with $\Omega=0$ no auxiliary zeros occur, $u\ge0$ from the start, and nothing has to be multiplied. But the *statement* S3 implies BM1 by Jensen's formula ([C] Theorem C), so S3 is not a weaker statement than BM1.

## 6. Literature (after the proofs were written)

S3 and S4(a) are classical statements (Beurling–Malliavin); S4(b) for $\Lambda=\emptyset$ is their energy theorem. A direct proof of S3 without the multiplier theorem was not found in the literature; details, and the two papers that come closest (Koosis, Ann. Inst. Fourier 44 (1994), for a variable scale in BM1; Khabibullin–Talipova–Khabibullin, St. Petersburg Math. J. 26 (2015), for a dual criterion for
zero sets), are in [C] §15. For S5 I did not find the criterion in the texts opened; Koosis (Ann. Sci. École Norm. Sup. 16 (1983)) has a necessary and sufficient condition in terms of the existence of a majorant, under the regularity condition that is used in (4).

## 7. Weakest points of this reconstruction
The proofs of S1–S5 in [C] have been re-read once by me and by nobody else. The steps to check first are listed in [C] §16; for the present statements the most important ones are Lemma 3.1(d) (all other parts are routine once it is true), the inequality for $-w_0$ in S1, and Lemma 12.2 with the absorption in S4(b).

**Final version:** 00:21 PT, 22 December 2026. No code was written for this report (`code_blind_A/` is not needed); three numerical sanity checks of the kernel identity, of Lemma 3.1(d) and of the sign of the bracket are in `targets/bm-common-approach/code_A/`.
