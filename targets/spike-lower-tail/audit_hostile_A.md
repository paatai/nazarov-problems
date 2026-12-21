Curated by Paata Ivanisvili

# Hostile audit A of `targets/spike-lower-tail/constructor_A.md` (N095, twelfth pass, rank 1)

Audited file: `constructor_A.md`, md5 at start 0bf476e352074fa679e3cad0e5f7b295 (771 lines), recorded 11:04 PT.
Code audited: `code_A/checks.py`, `code_A/checks_output.txt`. Own code: `code_audit_A/`.

**Verdict: VALID WITH FIXES.** Every mathematical claim of Theorem S (a)–(e), Corollary 10.1 and Lemmas 2.1, 3.1, 4.1, 5.1 is
correct as proved; I found no gap in any proof. The required fixes F1–F9 are minor: five concern the proposed sheet text (a missing
uniformity clause in (N)(a) that (N)(c$'$) and (N)(d) rely on; an undefined $c_{NS}(\nu)$ and a missing "$R\ge R_0$" in (N)(d); a
wrong location, "Appendix" instead of §7, for the Kurlberg–Wigman example; an undefined $\varepsilon$ in the Answer-box clause; the
overclaim "applies to every spectral measure" in the credit), and four concern the record (a factor 2 in Remark 2.2, the name of
the condition of (16) in Remarks 7.1(ii) and 10.2(iii), and two locations in §11). Literature: NEW AS FAR AS WE CAN TELL, with the
credit proposed by the constructor (Feldheim–Feldheim–Lakshmi Priya Proposition 1.1 for the mechanism in $m=1$; (18)(a), (18)(b);
Hegde and Lakshmi Priya for special cases), corrected as in F3 and F9 and optionally extended as in R4 and R9.

## 1. Per-claim table

| Claim | Where | Verdict | What I checked |
|---|---|---|---|
| §0 conventions | §0 | CORRECT | Open balls, $\rho^\sharp$, $N_S$ as in NS16 §1.1; inner probability, and $\mathbb P_*=\mathbb P$ under $(\rho1')$, $(\rho3)$ by `ns09-lower-tail` Lemma 3.2 (VERIFIED target). NS16's $2\pi$ convention changes only $c$ and the threshold. |
| L1 Lemma 2.1 (spectral split) | §2 | CORRECT | Hermitian isometry $J$; both identities for $J_{\mathbb C}$ (bilinear identity checked on Hermitian $g,h$, then $\overline{J_{\mathbb C}h}=J_{\mathbb C}h^*$); $\operatorname{Re}(e^{i\lambda_0\cdot x}A(x))=J(e_x\mathbf 1_B)$ uses $B_+\cap B_-=\emptyset$, true for open balls with $r\le\lvert\lambda_0\rvert$; $\mathbb E[A(x)A(y)]=0$ by the same disjointness; $\mathbb E\lvert A(0)\rvert^2=4\rho(B_+)$ (factor $2^2$); $G$ uncorrelated with $\operatorname{Re}A,\operatorname{Im}A$, hence independent (Gaussian Hilbert space); $C^1$ versions via the first part of `ns09-lower-tail` Lemma 3.1 (moment $M_{2+2b}$ only); a.s. identity on $\mathbb Q^m$, then everywhere. |
| L2 Lemma 3.1 (no compact component) | §3 | CORRECT | (1): $\lvert\operatorname{Im}z\rvert\ge\frac{\sqrt{15}}4t$, $\partial_uf=\operatorname{Re}(\partial_ua\,e^{i\lambda_0\cdot x})-\lvert\lambda_0\rvert\operatorname{Im}z+\partial_ug$, $\frac{\sqrt{15}}4-\frac12=0.468>0.46$. (2): the implicit-function graph over an open ball $D_p\subset u^\perp$ is connected and meets $\Gamma$, so it lies in $\Gamma$ and equals $Z(f)\cap U_p=\Gamma\cap U_p$; it may leave $E$ only if $\Gamma$ does, so the hypotheses are needed only on $\overline E$; $x\cdot v=y\cdot v$ on the graph has no local maximum ($v\in u^\perp$ exists because $m\ge2$); a compact $\Gamma$ attains its maximum: contradiction. Needs $f\in C^1$ near $\overline E$ only. |
| L3 Lemma 4.1, Corollary 4.2 | §4 | CORRECT | Regression $\mathcal B^\perp=\mathcal B-k\mathcal B(0)$ is independent of $\mathcal B(0)$ (both $\mathbb E[X\bar Y]$ and $\mathbb E[XY]$ vanish); $\lvert\mathcal B(0)\rvert^2\sim\mathrm{Exp}(1)$, $e^{-4s^2}-e^{-9s^2}\ge\frac12e^{-4s^2}$ for $s\ge1$; variance $\le1$ and canonical metric $\le\lvert y-y'\rvert$ for $\operatorname{Re},\operatorname{Im}\partial_j\mathcal B$, uniformly over probability measures on $\overline{B(0,1)}$; $\mathbb E\sup\lvert X\rvert\le\mathbb E\lvert X(0)\rvert+\mathbb E\sup X+\mathbb E\sup(-X)$; $M_1=2m(1+2K_DI_m)+1$; on $E_1\cap E_2$: $\lvert\mathcal B\rvert\ge(1-\delta)2s-\frac s2\ge s$ and $\lvert\nabla\mathcal B\rvert\le3s+4M_1\le M_*s$. Corollary 4.2: the rescaled field has spectral measure on $\overline{B(0,1)}$; $\lvert rx\rvert\le c\rho_S\le\delta_*$ on $K_R$; $\lvert\nabla A\rvert\le rM_*t\le t/4$. The cap $\lvert\mathcal B(0)\rvert\le3s$ is needed because $\nabla k(0)=i\int\eta\,d\mu\ne0$ in general, as the constructor says. |
| L4 Lemma 5.1 (remainder) | §5 | CORRECT | $\rho_G\le\rho$ bounds variances and canonical metrics (with $1-\cos\theta\le2\lvert\theta\rvert^{2b}$); covering numbers of a unit cube; Dudley on each cube; Borell–TIS for $\max_j\sup_Q\lvert G_j\rvert$ (index set $Q\times\{0,\dots,m\}\times\{\pm1\}$); at most $(2R\rho_S+2)^m$ lattice cubes meet $K_R$; union bound with $u=\sigma\sqrt{2\log(2N_R)}$; $C_1<\infty$ and non-decreasing in the moments. Uniform in $\lambda_0$ and $r$. |
| S(a) | §6 | CORRECT | $\lambda_0$ with $\rho(B(\lambda_0,r))\ge\frac12\rho^\sharp(r)$ (supremum need not be attained); $r<1\le\lvert\lambda_0\rvert$; $t=4C_1\sqrt{\log R}\ge\sigma_A$ for $R\ge R_0$; $E_A\in\sigma(A)$, $E_G\in\sigma(G)$ are events (countable dense subsets) and independent; hypotheses (i)–(iv) of Lemma 3.1 on $K_R$; $\frac3{16}e^{-32C_1^2\log R/\rho^\sharp}$. Remarks 6.2(iii) (threshold $\lambda_{\min}$: $t=4C_1\sqrt{\log R}/\lambda_{\min}$, $c=\lambda_{\min}c_0$) and 6.2(v) (uniformity through $\bar M_0,\bar M_2,\bar M_{2+2b}$) checked. |
| S(b) | §7 | CORRECT | (7.1) uses $\log R\le\log\frac1r$ for $c\le1$; (i)–(iii) as stated; Remark 7.1(i) needs $S$ convex with $0\in S$ and $(\rho1)$–$(\rho3)$ for (18)(b), which it states; Remark 7.1(ii): the ball-mass bound $\le\omega_mr^m\log\frac1r$ for spikes of height $k$ and width $e^{-k}$ checked in both cases. |
| S(c) | §8 | CORRECT | (P1)–(P6); with $k=\lfloor\log\frac1{2r}\rfloor$: $2r\le e^{-k}<2er$, hence $\rho^\sharp(r)\ge\omega_m(2e)^{\varepsilon-m}r^\varepsilon$; all moments finite ($H_kw_k^m=e^{-\varepsilon k}$); $(\rho1)$ = $M_4<\infty$, $(\rho2)$ = no atoms, $(\rho3)$, and $(\rho4)$ by NS16 Appendix C.2 since $0\in\operatorname{spt}\rho=\mathbb R^m$ (labels checked against NS16 Theorem 1). |
| S(c$'$) | §8 | CORRECT | Masses $e^{-k}$ fixed first, so the moment bounds $\mu_j$, hence $c,C^*,R_0^*$, do not depend on the widths; $w_k=\min(e^{-k},2c/R'_{k+1})$; for $2c/w_{k-1}<R\le2c/w_k$: $\rho^\sharp(c/R)\ge2^{-m}\omega_me^{-k}$ and $R>R'_k$, so $\omega(R)\ge\Theta_k$; $\log8\le3\log R$. |
| S(d) | §9 | CORRECT | Lemma 9.1 (i)–(iv) (the open arc $B(\lambda,r)\cap\mathbb S^1$ has length $4\arcsin\frac r2>2r$; subadditivity; uniform continuity); (9.1) with absolute constants because $M_j=1$; $\{N_R\le\kappa\pi R^2\}\subset\{\lvert N_R/\pi R^2-c_{NS}\rvert>\varepsilon\}$ for $\varepsilon=\frac12(c_{NS}-\kappa)$; (9.2). Lemma 9.2 via NS16 Appendix C.3. Remarks 9.3 consistent with Hegde Theorem 1.3 (exponent $(\log R)^{d+1}=\log^3R$ for $d=2$; $R\log R$ for $s=1$). |
| S(e), (10.1) | §10 | CORRECT | (10.2); Step 1: $\lvert v_e\rvert^2\ge h^2+(\partial_{f_2}h)^2\ge0.8A^2$ (uses $\lvert\lambda_0\rvert\ge1$, $r\le0.01$, $r\lvert x\rvert\le\frac1{20}$, one transverse derivative); Step 2: first row of $DY_e$ on $\{Y_e=0\}$, conditional Gaussian moments, $1+\lvert v_e\rvert+\lvert\nabla h\rvert+\lvert\nabla^2h\rvert\le6A\lvert\lambda_0\rvert^2$; Step 3: the choice of $A^2$ gives $\mathbb EN\le\frac\kappa2\operatorname{vol}(RS)$; Step 4: Lemma 8.1 with $\lVert Ah_*\rVert_H^2=A^2/(2\rho(B))$, $B$ a single ball as in `ns09-lower-tail` Lemma 8.2(i). Hypotheses of Lemma 8.3 ($C^2$ paths, $(\rho1)$, $(\rho3)$, deterministic $C^2$ shift, bounded open $O$) hold. Measurability of $E_\kappa$: $N(\cdot\,;RS)$ is measurable for the completed law of $F$ (`ns09-lower-tail` Lemma 3.2, used for $F+h$ in the verified proof of (18)(b)), and the laws of $F$ and $F+h$ are equivalent since $h\in H$, so Lemma 8.1 applies. |
| C10.1 | §10 | CORRECT | Ball bound $\rho(B(\lambda,r))\le C_7\log(2+\lvert\lambda\rvert)r^m$ for $\lvert\lambda\rvert\ge1$, $r\le r_0$; Besicovitch covering and inner regularity; (18)(b) on $B(0,2)$ (contrapositive of its first sentence, which holds for every $\varepsilon>0$). |
| N1 (numerics) | `code_A/` | REPRODUCED | I re-ran `code_A/checks.py`: identical output. The planar illustration is a sanity check only; my negative controls are in §6. |
| LIT | §11 | CORRECT WITH FIXES | All quoted statements match the sources (§4 below), except two locations: the Kurlberg–Wigman example is in §7 of arXiv:1707.00766v3, not in the Appendix (which contains only plots); Feldheim–Feldheim–Lakshmi Priya's remark on unbounded densities is just before their Conjecture 3, not after it (F3, F8). |
| Proposed sheet text | §13 | ACCEPTABLE WITH FIXES | F1–F4 and F9 (and optionally R3, R4, R7, R8, R9). |

## 2. Required fixes

F1–F4 and F9 concern the proposed sheet text (§13 of the constructor file); my §7 below already incorporates them. F5–F8 concern the
record (the constructor file).

**F1 (sheet, (N)(a): uniformity of the constants).** (N)(d) asserts absolute constants and (N)(c$'$) chooses the widths after the
constants of (a); both use that $C,R_0$ depend on $\rho$ only through moment bounds (Theorem S(a) in §1 and Remark 6.2(v) say so; the
sheet text does not). Replace
"(a) There are $c=c(m,S)>0$ and $C,R_0<\infty$ with"
by
"(a) There are $c=c(m,S)>0$ and $C,R_0<\infty$, depending only on $m$, $S$, $a$ and an upper bound for $\int(1+|\lambda|^{2+2a})\,d\rho$, with".
(Check: $|\lambda|^{2}$ and $|\lambda|^{2+2b}$, $b=\min(a,1)$, are at most $1+|\lambda|^{2+2a}$, so this bound controls
$M_0,M_2,M_{2+2b}$.)

**F2 (sheet, (N)(d): $c_{NS}(\nu)$ undefined; range of $R$).** Replace
"With \cite[Theorem~1.6]{Pri26}, for every $\kappa\in[0,c_{NS}(\nu))$, $a/\omega_\nu(1/R)-C'\le-\log\P\{N_R\le\kappa\pi R^2\}\le C\log R/\omega_\nu(1/R)$, $a=a(\nu,\kappa)>0$."
by
"Let $c_{NS}(\nu)$ be the almost sure limit of $N_R/(\pi R^2)$, which is positive \cite[Theorem~1 and Appendix~C.3]{NS16}. With \cite[Theorem~1.6]{Pri26}, for every $\kappa\in[0,c_{NS}(\nu))$ and $R\ge R_0$, $c'/\omega_\nu(1/R)-C'\le-\log\P\{N_R\le\kappa\pi R^2\}\le(C+3)\log R/\omega_\nu(1/R)$, where $c'=c'(\nu,\kappa)>0$ and $C'=C'(\nu)$."
(The "$+3$" absorbs $\log8\le3\log R$, $R\ge2$; $\omega_\nu\le1$. The letter $a$ of the constructor's text is renamed $c'$ because
$a$ is already the moment exponent of (N). NS16 Theorem 1 gives the limit "almost surely and" in $L^1$ under $(\rho1)$–$(\rho3)$ and
its positivity under $(\rho4)$; checked in arXiv:1507.02017v1.)

**F3 (sheet, credit, and bibitem KW18: location and scope of the Kurlberg–Wigman example).** In arXiv:1707.00766v3 the example
(uniform probability measure on $\pm(1,0),\pm(0,1),\pm(1,1)/\sqrt2$; the stable wave $2\cos x+\cos y$ without compact nodal
domains; "given any $\epsilon>0$, there exists $R_0$ such that the event $\mathcal N(f_\rho;R)/(4R^2)<\epsilon$, for all $R\ge R_0$,
occurs with positive probability"; with Ingremeau's $c_{NS}(\rho)>0$) is §7, "Spectral measures $\rho$ with $d_{NS}(\rho)>0$". The
Appendix (A) contains only plots of Cilleruelo-type eigenfunctions. Replace
"For spectral measures with finitely many atoms the count need not concentrate at all \cite[Appendix]{KW18}."
by
"For some spectral measures with finitely many atoms, for instance the uniform probability measure on $\pm(1,0),\pm(0,1),\pm(1,1)/\sqrt2$, the count does not concentrate at all \cite[\S7]{KW18}."
and in the bibitem KW18 replace "arXiv:1707.00766." by "arXiv:1707.00766 (section numbers refer to the arXiv version)."
(Source, §7: "let $\rho$ be the uniform probability measure supported on the six points $\pm(1,0),\pm(0,1),\pm(1,1)/\sqrt2$"; the
sections are 1 Introduction, 2 Discussion, 3 Kac–Rice premise, 4–6 proofs, 7 "Spectral measures $\rho$ with $d_{NS}(\rho)>0$",
Appendix A plots. I name the points because §7 proves the claim for this measure only.)

**F4 (sheet, Answer-box clause: undefined $\varepsilon$).** The Answer box has no $\varepsilon$ in this sense. Replace
"can be as large as $e^{-CR^\varepsilon\log R}$, even for smooth positive spectral densities with all moments finite,"
by
"can exceed $e^{-R^{\varepsilon}}$ for all large $R$, for any given $\varepsilon>0$, even for smooth positive spectral densities with all moments finite,"
(Check: (N)(c) with $\varepsilon/2$ gives $e^{-CR^{\varepsilon/2}\log R}\ge e^{-R^\varepsilon}$ for large $R$.)

**F5 (record, Remark 2.2: factor 2).** In §2, $B=B_+\cup B_-$, while `ns09-lower-tail` Lemma 8.2(i) has $B=B_r(\lambda_0)$, a single
ball. Replace "Cameron–Martin norm $\|h\|_H^2=1/(2\rho(B))$ of the unit-amplitude wave packet" by "Cameron–Martin norm
$\|h\|_H^2=1/(2\rho(B_+))$ of the unit-amplitude wave packet". (The next formula, $\frac12\|h\|_H^2=t^2/(4\rho(B_+))$, is already
correct.)

**F6 (record, Remarks 7.1(ii) and 10.2(iii): the condition of (16)).** The hypothesis of (16) is the restriction estimate (CM),
$\sum_k\sup_{k+[0,1]^m}|h|^2\le C_{CM}\|h\|_H^2$; the amalgam condition $\sum_j\operatorname{ess\,sup}_{j+[0,1)^m}p<\infty$ is only a
sufficient condition for it (sheet, item (16)). A density outside the amalgam class may still satisfy (CM), so "outside the amalgam
class" does not describe what is open. In Remark 7.1(ii) replace "(16) needs the amalgam-type condition (CM), which forces a bounded
density." by "(16) needs the Cameron–Martin condition (CM) (a restriction estimate, implied by the amalgam condition
$\sum_j\operatorname{ess\,sup}_{j+[0,1)^m}p<\infty$), which forces a bounded density." In Remark 10.2(iii) replace "densities with
$p\le C\log(2+|\lambda|)$ that violate the amalgam condition of (16), in particular bounded densities outside the amalgam class; e.g.
spikes of height $\log k$ (or $1$) and width $e^{-k}$ at $ke_1$ added to $e^{-|\lambda|^2}$." by "densities with
$p\le C\log(2+|\lambda|)$ for which (CM) of (16) fails, in particular bounded densities without (CM); e.g. spikes of height $\log k$ and
width $e^{-k}$ at $ke_1$ added to $e^{-|\lambda|^2}$ (unbounded, so (CM) fails). For spikes of height $1$ the amalgam condition fails;
whether (CM) holds is not addressed." (A single wave packet does not decide it: for a spike of height $H$ the ratio
$\sum_k\sup|h|^2/\|h\|_H^2$ of its packet is of order $H$.)

**F7 (record, §11: location of the Kurlberg–Wigman example).** In item 4 of "Searches done" replace "Kurlberg–Wigman arXiv:1707.00766
(§1, proof of Theorem 1.5, Appendix)" by "Kurlberg–Wigman arXiv:1707.00766v3 (§1, proof of Theorem 1.5, §7)", and in the bullet
"*Kurlberg–Wigman* (Adv. Math. 330 (2018); arXiv:1707.00766), Appendix:" replace "Appendix:" by "§7:".

**F8 (record, §11: location of the FFP remark).** Replace "after their Conjecture 3 they note that exponential concentration fails"
by "just before their Conjecture 3 (§1.6, "General exponential upper bounds") they note that the exponential upper bounds fail". (The
source: "Proposition 1.1 indicates that the exponential upper bounds of [bdfz] do not hold for spectral measures with unbounded
spectral density, or a singular spectral component, away from $\pm\pi\mathbb E[N_F(1)]$.")

**F9 (sheet, credit: "applies to every spectral measure").** (N)(a) needs $\int|\lambda|^{2+2a}d\rho<\infty$, and for Hegde's
measures it gives $e^{-CR^s\log R}$ only after the threshold $1$ in $\rho^\sharp$ is lowered (his measures may be supported in
$\{|\lambda|<1\}$; take $\lambda_{\min}=|\lambda_1|$ for some $\lambda_1\in\operatorname{spt}\rho\setminus\{0\}$, which exists
because the support spans). Replace
"(N)(a) gives $e^{-CR^s\log R}$ there and applies to every spectral measure."
by
"(N)(a), with the threshold in $\rho^\sharp$ lowered to $|\lambda_1|$ for some $\lambda_1\ne0$ in the support, gives $e^{-CR^s\log R}$ there, for the larger event $\{N_S(R;F)=0\}$, and (N)(a) applies to every $\rho$ as in (N)."

## 3. Optional remarks

**R1 (a shorter proof of S(a), which is literally the FFP split).** Lemma 2.1, Lemma 4.1 and Corollary 4.2 can be replaced by one
Gaussian coordinate, as in FFP §3. Let $h_*=\operatorname{Re}(e^{i\lambda_0\cdot x}\psi)$ be the packet of `ns09-lower-tail` Lemma
8.2(i) on $B_+=B(\lambda_0,r)$, $r=c/R$, $c\le\min(\frac1{20\rho_S},\frac15)$, so $\|h_*\|_H^2=1/(2\rho(B_+))$, $|\psi-1|\le r|x|\le\frac1{20}$
and $|\nabla\psi|\le r$ on $K_R$. Write $F=\xi\,h_*/\|h_*\|_H+G'$ with $\xi\sim N(0,1)$ the coordinate of $F$ along $h_*/\|h_*\|_H$ and
$G'$ independent of $\xi$. Projection onto the orthogonal complement lowers every variance and every canonical metric of $G'$ and
$\nabla G'$ below those of $F$ and $\nabla F$, so Lemma 5.1 holds for $G'$ with the same $C_1$. On
$\{\xi\ge t\|h_*\|_H\}\cap\{\sup_{K_R}|G'|\vee|\nabla G'|\le0.2t\}$, Lemma 3.1 applies with $a=(\xi/\|h_*\|_H)\psi$ and $t$ replaced
by $T=0.95\,\xi/\|h_*\|_H\ge0.95t$ (then $|\nabla a|\le\xi r/\|h_*\|_H\le T|\lambda_0|/4$ and $|G'|,|\nabla G'|\le0.2t\le T/4$). The
cost is $\mathbb P\{\xi\ge s\}\ge e^{-s^2}$ for $s=t/\sqrt{2\rho(B_+)}\ge2$, i.e. $e^{-t^2/(2\rho(B_+))}$. This is optional; the
constructor's proof is correct. It makes the credit sharper: the split is exactly FFP's single coordinate on a spectral window, with
small-ball probabilities replaced by Borell–TIS at level $\sqrt{\log R}$ and the $m=1$ zero count replaced by Lemma 3.1.

**R2 (Remark 3.2(iii), heuristic wording).** "on it $f$ has many critical points near the crests of the wave" is not proved and is
not needed. Suggested: "The event is not in general a critical-point hole: the transverse derivatives of $f$ along a crest are small
and need not have a sign, so critical points are not excluded; this is why ...".

**R3 ((N)(c$'$) wording).** "a density of the same kind" could be made explicit: "a density
$e^{-|\lambda|^2}+\sum_kH_k[\psi((\lambda-ke_1)/w_k)+\psi((\lambda+ke_1)/w_k)]$ with the same properties". The density can also be
chosen independently of $S$ (take $w_k\le1/(kR'_{k+1})$ and replace $\Theta_k$ by $k\Theta_k$ in the bookkeeping of §8), but the
sheet text, where $S$ is fixed first, does not need this.

**R4 (credit: Hegde's wave packets).** The closest technique in $m\ge2$ is Hegde's lower bound for critical-point holes: narrow
spectral packets around prescribed frequencies as Cameron–Martin directions (arXiv:2612.12353, Corollary 5.5) and, away from the
origin, two nearly parallel waves (Lemma 5.4), needed there because a single wave has critical points on its crests. For nodal holes
one wave suffices (Lemma 3.1), and the small-ball term is replaced by Borell–TIS. I suggest one sentence in the credit (included in
my §7 text); not required.

**R5 (numerical claim N1).** The ledger entry N1 is accurate. My negative controls (§6) show that the planar test is not vacuous:
violating any one of the hypotheses (ii)–(iv) of Lemma 3.1, or $m\ge2$, produces compact components.

**R6 ("Still open").** The constructor's own open question at the end of §8 (can an atomless $\rho$ have
$\mathbb P\{N_S(R;F)=0\}\ge R^{-C}$?) and the removal of $\log R$ from (N)(d) could be listed; the proposed replacement already lists
the second.

**R7 ((N)(e) constants).** "there are $c=c(S)>0$ and $C_\kappa<\infty$" could read "$C_\kappa=C(\kappa,F)<\infty$" (it depends on
$\kappa$, $m$, $K(0)$, $\Lambda$, $M_4$).

**R8 (Answer-box clause: "Lakshmi Priya's speed").** The Answer box does not say which speed is meant. Suggested: "and for planar
monochromatic waves the speed of Lakshmi Priya's concentration bound is sharp up to a factor $\log R$ for every atomless spectral
measure." Not required: the Background (sheet line 117) introduces her result.

**R9 (credit: the Kurlberg–Wigman mechanism).** KW18 §7 proves non-concentration by the same deterministic idea at an atomic
spectral measure: the field imitates, with positive probability, the stable function $2\cos x_1+\cos x_2$, which has no compact
nodal component. A clause such as "(the field imitates $2\cos x_1+\cos x_2$, which has no compact nodal component)" after the KW18
citation would show that (N)(a) is the atomless, quantitative version of this; not required.

## 4. Imported statements checked

Sources were downloaded to `/tmp/spikeaud/` (arXiv e-prints) and read in the relevant places; numbering was checked against the
theorem counters in the sources.

- **`targets/ns09-lower-tail/constructor_A.md`** (VERIFIED): Lemma 3.1 (first part: $C^1$ versions from moments), Lemma 3.2
  (measurability of $N_S$ under $(\rho1')$, $(\rho3)$), Lemma 8.1 (Cameron–Martin shift, $\mathbb P(F\in E)\ge\mathbb P(F+h\in E)^2e^{-\|h\|_H^2}$),
  Lemma 8.2(i) ($B=B_r(\lambda_0)$ a single ball, $\|h_*\|_H^2=1/(2\rho(B))$, $|\psi-1|\le r|x|$, $|\nabla\psi|\le r$,
  $|\nabla^2\psi|\le r^2$), Lemma 8.3 (Kac–Rice upper bound via Sard for the Gauss map, $C^2$ paths), Theorem 4(b) = sheet item
  (18)(b), with the fixes of `targets/ns09-lower-tail/AUDIT.md` (F5: route (B) for Lemma 8.3). Quoted correctly in §10.
- **`targets/rm-lower-tail/constructor_A.md` §10, Proposition D** (VERIFIED): the Borell–TIS-at-$\sqrt{\log R}$ device used for (11)
  and (18)(a). Consistent with the use in §5–§6.
- **NS16** (arXiv:1507.02017v1; J. Math. Phys. Anal. Geom. 12 (2016), no. 3, 205–278): Theorem 1 with $(\rho1)$ $\int|\lambda|^4d\rho<\infty$,
  $(\rho2)$ no atoms, $(\rho3)$ not supported on a linear hyperplane, $(\rho4)$ (Hermitian $\mu$ with $\operatorname{spt}\mu\subset\operatorname{spt}\rho$,
  bounded domain $D$, $\mathcal F\mu|_{\partial D}<0$, $\mathcal F\mu(u_0)>0$); the limit for bounded open convex $S\ni0$. Appendix C.2
  (Majer's criterion, under $(\rho3)$: an interior point of the convex hull of $\operatorname{spt}\rho$ in $\operatorname{spt}\rho$; "in
  particular ... when $0\in\operatorname{spt}(\rho)$") and C.3 (real-analytic closure; an infinite subset of the circle). All as quoted.
- **Lakshmi Priya** (arXiv:2012.10302v1, the only version; AIHP 62 (2026), no. 3, 1926–1968, DOI 10.1214/25-aihp1574, checked on
  Crossref): Result 1.2 ($c_{NS}(\nu)>0$ for atomless $\nu$ on $\mathbb S^1$, citing NS16 Theorem 1), Remark 1.4 ($\Delta f+f=0$),
  unnumbered Notation before Theorem 1.6 ($\nu$ on $[0,2\pi]$, $\Phi_\nu(t)=\nu(-\infty,t]$, $\omega_\nu$ its modulus of continuity),
  Theorem 1.6 ("There are constants $a_\nu,A>0$ such that for every $\epsilon>0$ and every $R>0$ ... $\le Ae^{-a_\nu\epsilon^{16}/\omega_\nu(1/R)}$"),
  Remark 1.7, Theorem 1.8 ($\psi>0$, $\sqrt\psi\in C^5(\mathbb S^1)$, "for every $\kappa>0$ small enough ... for every $R>0$,
  $\mathbb P(N_R/\pi R^2\le\kappa)\ge e^{-C_\kappa R}$"), §4 (13) ($N_r(f)$ = number of nodal components contained in $B_{g_n}(r)$).
  Numbering: one counter per section shared by Theorem, Result, Remark; Notation unnumbered. All as quoted. Her proof of Theorem 1.8
  (§6) uses a large coefficient on a circular Bessel-type wave whose nodal set is $\asymp R$ concentric circles, so it gives few
  components, not holes; it does not use the plane-wave mechanism.
- **Hegde** (arXiv:2612.12353v1): Theorem 1.1 ($p_R\le\exp(-c/m_R)$, $m_R=\sup_\eta\nu(B(\eta,R^{-1}))$,
  $\nu=|\xi|^2(1+|\xi|^2)^{\lfloor d/2\rfloor+1}\mu$, spanning support), Definition 1.2, Theorem 1.3 ($cR^s\le I_R\le CR^s(\log R)^{d+1}$ under (A)
  or (B); $CR^s\log R$ if $s=d$, or $s=d-1$ and $E\subset\mathbb S^{d-1}$), Example 1.5 (random plane wave, $cR\le I_R\le CR\log R$),
  the enclosed-extremum remark (§1 and §2.1), §2.2, Theorem 5.1 (shift inequality), Lemma 5.4 (two-wave profile), Corollary 5.5
  (approximating a finite sum of waves by packets). All as quoted.
- **Feldheim–Feldheim–Lakshmi Priya** (arXiv:2303.14808v3; J. Anal. Math. 158 (2026), no. 1, 211–232, DOI 10.1007/s11854-025-0426-8,
  online 3 Dec 2025, print May 2026, checked on Crossref): Theorems 1, 2 (own counter), Proposition 1.1 ($\int\lambda^2\log^2\lambda\,d\mu<\infty$,
  $\mu([X-\varepsilon,X+\varepsilon])>0$; $\mathbb P(N(T)/T\in[\frac{X-2\varepsilon}\pi,\frac{X+2\varepsilon}\pi])\ge e^{-cT}$; every $c>0$ if
  $\limsup\mu([X-\delta,X+\delta])/2\delta=\infty$; "obtained by estimating the probability that $F$ closely imitates a pure wave"), §3 (one
  real coefficient on $f_1\propto\mathbf 1_{\pm I}$, $I$ of length $\frac1{5T}$; remainder by Anderson's inequality, small-ball bounds and the
  Gaussian correlation inequality), §1.6 (remark before Conjecture 3; Problems and Conjectures share one counter, so the exponential
  concentration conjecture is Conjecture 3). As quoted, except the location (F8).
- **Kurlberg–Wigman** (arXiv:1707.00766v3; Adv. Math. 330 (2018) 516–552, DOI 10.1016/j.aim.2018.03.026, checked on Crossref): the
  example is §7 (F3, F7).
- **Feldheim–Feldheim–Muirhead** (arXiv:2605.20587): abstract (persistence and entropic repulsion for spectral singularity at the
  origin of order $\alpha\in[0,d)$). The constructor's description is accurate.
- **Dudley** (Adler–Taylor, Random Fields and Geometry, 2007, Theorem 1.3.3; Ledoux–Talagrand 1991, Theorem 11.17) and **Borell–TIS**
  (Adler–Taylor, Theorem 2.1.1): used within their hypotheses (centred Gaussian, countable or separable index set, a.s. bounded).
  Besicovitch covering theorem: standard.

## 5. Literature and credit

**Searches I did** (11:10–11:36 PT; raw outputs in `/tmp/spikeaud/lit/`, not in the repository).
1. *arXiv API* (`export.arxiv.org/api/query`, newest first, at most 60 results; hits screened by title and, where relevant,
   abstract): `abs:nodal AND abs:"plane wave" AND abs:probability` (5), `abs:nodal AND abs:"spectral measure" AND abs:probability` (2),
   `abs:"nodal domains" AND abs:"lower tail"` (0), `abs:nodal AND abs:hole` (60, none relevant), `abs:"nodal components" AND
   abs:concentration` (3), `abs:nodal AND abs:Gaussian AND abs:"rare event"` (1, unrelated), `abs:"zero set" AND abs:"stationary
   Gaussian" AND abs:hole` (0), `abs:"Nazarov-Sodin constant"` (3), `abs:"compact nodal"` (3, unrelated), `abs:monochromatic AND
   abs:nodal AND abs:deviation` (0), `abs:nodal AND abs:undercrowding` (0), `abs:nodal AND abs:"large deviations" AND abs:"Gaussian"`
   (1), `abs:"critical point" AND abs:hole AND abs:Gaussian` (10), `abs:nodal AND abs:"spectral density" AND abs:unbounded` (0),
   `abs:"no compact" AND abs:nodal` (60, unrelated), `abs:nodal AND abs:"number of components" AND abs:"exponential"` (1, unrelated),
   `abs:"nodal" AND abs:"persistence" AND abs:"Gaussian field"` (0). Relevant hits: Lakshmi Priya arXiv:2012.10302 (Pri26) and
   arXiv:2012.10857 (overcrowding of the zero count and nodal length, an upper-tail question), Rivera–Vanneuville arXiv:1711.05009,
   Rozenshein arXiv:1604.00638, Kurlberg–Wigman arXiv:1707.00766 and arXiv:1406.7449 (non-universality of $c_{NS}$),
   Beliaev–McAuley–Muirhead arXiv:1807.10209, Macci–Rossi–Vidotto arXiv:2206.15108 (moderate deviations of the nodal length), Hegde
   arXiv:2612.12353. None gives a nodal-hole or lower-tail lower bound from spectral mass near a non-zero frequency for $m\ge2$.
2. *Citation indexes*: a public citation index (graph API, queried by arXiv identifier) lists 24 works citing KW18 (all screened: variance, CLT, covariance formulas, Planck-scale
   counts, random-wave-model papers, Pri26 and McA26; none on holes or lower tails beyond Pri26), 1 work citing FFP26 (a stochastic
   PDE paper, unrelated) and none citing Hegde. OpenAlex refused further queries (daily budget exhausted) after one search, so I did
   **not** re-screen the constructor's list of 164 works citing NS16 (its §11 item 2); that part is **unchecked** by me.
3. *Full texts* (arXiv sources in `/tmp/spikeaud/`): as listed in §4.

**Per claim.**

| Claim | Status | Comment |
|---|---|---|
| Lemma 2.1, Lemmas 4.1, 5.1, Corollary 4.2 | KNOWN techniques | Gaussian Hilbert space split (FFP26 §3 for $m=1$), regression, Dudley, Borell–TIS. |
| Lemma 3.1 | elementary; not found stated | That a plane wave $t\cos(\lambda_0\cdot x)$ and its $C^1$-small perturbations have no compact nodal component is folklore (KW18 §7 uses the same stability for $2\cos x_1+\cos x_2$). |
| S(a) | NEW AS FAR AS WE CAN TELL ($m\ge2$) | Mechanism of FFP26 Proposition 1.1 ($m=1$, "imitates a pure wave"), with Borell–TIS at level $\sqrt{\log R}$ as in (18)(a) and (11). Special cases: Heg26 Theorem 1.3 with the enclosed-extremum remark (Ahlfors-regular spectra, up to $(\log R)^{m+1}$). |
| S(b) | NEW AS FAR AS WE CAN TELL | The $m=1$ analogue is the remark before FFP26 Conjecture 3 (exponential bounds fail for unbounded densities); complements (18)(b). |
| S(c), S(c$'$) | NEW AS FAR AS WE CAN TELL | No example with $(\rho1)$–$(\rho4)$, smooth positive density and holes of probability $\ge e^{-R^\varepsilon}$ (or $\ge R^{-\omega(R)}$) found. |
| S(d) | NEW AS FAR AS WE CAN TELL for general atomless $\nu$ | Known special cases: Pri26 Theorem 1.8 (sharper: no $\log R$, small $\kappa>0$, $\psi>0$, $\sqrt\psi\in C^5$; few components, not holes); Heg26 Example 1.5 and Theorem 1.3 (uniform or Ahlfors-regular $\nu$: $e^{-CR\log R}$ for the random plane wave). |
| S(e), Corollary 10.1 | NEW AS FAR AS WE CAN TELL | Method of (18)(b) (`ns09-lower-tail`, the sheet's own), with the frequency dependence made explicit. |

**The share of Feldheim–Feldheim–Lakshmi Priya.** The central idea of S(a), one Gaussian coordinate on a narrow spectral window
around a frequency carrying much mass, taken large so that $F$ imitates a pure wave, with the rest independent, is theirs
(Proposition 1.1 and §3 of arXiv:2303.14808v3, "obtained by estimating the probability that $F$ closely imitates a pure wave").
R1 shows that the proof of S(a) can be written as literally their split. What is added for $m\ge2$: the outcome is a nodal hole
instead of overcrowding (Lemma 3.1), the remainder is controlled by Borell–TIS at level $\sqrt{\log R}$ on the whole of $RS$ (their
small-ball and correlation-inequality bounds would cost $e^{-cR^m}$), and the quantitative form in terms of $\rho^\sharp(c/R)$. The
proposed credit names Proposition 1.1 and says exactly this; I agree with it.

**Plane-wave folklore for nodal holes, $m\ge2$.** The deterministic input is folklore, and KW18 §7 uses it for an atomic measure
(positive probability of no concentration). Lakshmi Priya's proof of Theorem 1.8 uses a circular wave (concentric nodal circles,
few components, not holes), and Hegde needs two nearly parallel waves because he excludes critical points, which a single wave has on
its crests. I found no source stating a lower bound for nodal holes (or lower deviations) of a stationary field with $m\ge2$ in terms
of the spectral mass near a non-zero frequency. Conclusion: **NEW AS FAR AS WE CAN TELL**, with the credit of the constructor's
§13 corrected by F3 and F9; R4 (Hegde's packets) and R9 (Kurlberg–Wigman mechanism) are optional additions.

## 6. Numerics

Evidence only; nothing in the verdict rests on it. All runs with one thread (`OMP_NUM_THREADS=1`) and `nice -n 10`, NumPy and
SciPy; the scripts only print, and their outputs are saved as `code_audit_A/*_output.txt`.

**N1 reproduced.** `code_A/checks.py` re-run: output identical to `code_A/checks_output.txt` (`diff` empty; md5
de062979bfd9bdbf8617dd0f28c83d67 for both).

**Lemma 3.1, deterministic cases** (`code_audit_A/lemma31_controls.py`, Part A). Box $(-20,20)^2$, grid $801^2$, $t=1$,
$f=\operatorname{Re}(a\,e^{i\lambda_0\cdot x})+g$. "Interior domains" are the components of $\{f>0\}$ and $\{f<0\}$ that do not touch
the boundary of the box; at this resolution one exists exactly when a compact nodal component lies in the box. Ratios are
$\min|a|/t$ (needs $\ge1$), $\max|\nabla a|/(t\lambda_0/4)$, $\max|g|/(t/4)$, $\max|\nabla g|/(t\lambda_0/4)$ (each needs $\le1$).

| Case | Ratios | Interior domains | $\min\lvert\partial_uf\rvert/(t\lambda_0)$ at zeros |
|---|---|---|---|
| A0: (i)–(iv) hold; $g$ = 60 bumps placed on crests and troughs at the limits | 1.146, 0.152, 0.999, 0.762 | 0 | 1.097 (Lemma 3.1: $\ge0.46$) |
| A1: (i) fails ($a$ vanishes on a circle) | 0.000, 0.753, 0.400, 0.000 | 9 | – |
| A2: (ii) fails (phase $0.05\lvert x\rvert^2$) | 1.000, 11.3, 0, 0 | 2 | – |
| A3: (iii) fails (two dips of depth $1.5t$) | 1.000, 0, 6.0, 0.91 | 1 | – |
| A4: (iv) fails ($g=\frac t4\cos(12x_1)e^{-x_2^2/18}$) | 1.000, 0, 1.0, 11.3 | 8 | – |
| A5: $m=1$, $\cos x+0.2\sin(0.3x)$ on $(-20,20)$ | – | 12 zeros, each a compact component | – |

**Lemma 3.1, random cases** (Part B). 20 trials: $\lambda_0\in\{1,3\}$, random direction $u$, circular complex amplitude with
spectrum in $B(0,0.02)$ normalized to $\min|a|=t$, random smooth $g$, and $t=\max(4\sup|g|,4\sup|\nabla g|/\lambda_0)$, so (iii)
or (iv) holds with equality. Result: no interior domain in any trial; $\min|\partial_uf|/(t\lambda_0)$ between 0.867 and 1.223.
Negative control: $g$ multiplied by 2, 4, 8 gives compact components in 0, 0 and 9 of the 20 trials (1 to 4 each). The thresholds
of Lemma 3.1 are sufficient and not sharp, as expected.

**Spectral estimates** (`code_audit_A/spectral_checks.py`).
- (a) S(c), $m=2$: $\min_{r\in[10^{-12},1/(2e)]}\max_k\rho(B(ke_1,r))/(\pi(2e)^{\varepsilon-2}r^\varepsilon)$ = 5.72, 2.49, 1.39 for
  $\varepsilon=0.5,1,1.5$. The bound of §8 holds.
- (b) Lemma 9.1 for $\nu_\gamma\propto|\sin\theta|^{-\gamma}$, $\gamma\in\{0,0.5,0.8\}$, $\delta\in\{10^{-4},\dots,10^{-1}\}$,
  with the exact distribution function (incomplete beta function, checked against quadrature to 8 digits):
  $\omega\le\omega^*\le2\omega$ and (ball mass at $r=\delta/2$) $\ge\omega^*(\delta)$ in all 12 cases. Fitted exponents of
  $\omega_\nu(\delta)$: 1.000, 0.500, 0.200, as Remark 9.3(ii)(1) predicts ($1-\gamma$). (A first run with a midpoint rule gave
  0.238 for $\gamma=0.8$; that was my discretization error at the singularity, not an issue in the record.)
- (c) S(e) Step 1, packet of the uniform measure on $B(\lambda_0,r)$, $\psi(x)=2J_1(r|x|)/(r|x|)$: the minimum of
  $h^2+(\partial_{f_2}h)^2$ (amplitude 1) over $r|x|\le\frac1{20}$ and $\angle(f_2,\lambda_0)\le0.05$ is 0.9969 for $|\lambda_0|=1$
  and 0.9994 for $|\lambda_0|=2,5$ ($r=0.01$ and $0.001$), so $\ge0.8$ as claimed. Negative control: 0.09 for $|\lambda_0|=0.3$
  and 0.36 for $|\lambda_0|=0.6$, both below 0.8, so the hypothesis $|\lambda_0|\ge1$ (or a threshold $\lambda_{\min}$ with changed
  constants) is needed there.

## 7. The LaTeX I would accept

This is the constructor's §13 with F1–F4 and F9 applied; optional remarks are listed after it and are not applied. The item number
stays (N).

**Answer box** (sheet line 142). Replace "and for $m\ge2$ and $C^2$ paths a lower tail at speed $R^m$ forces a locally bounded
spectral density." by
```latex
and for $m\ge2$ and $C^2$ paths a lower tail at speed $R^m$ forces a spectral density $p\in L^\infty_{\rm loc}$ with
$p(\lambda)=O(\log(2+|\lambda|))$; without such control at high frequencies the probability of having no nodal component in $RS$
can exceed $e^{-R^{\varepsilon}}$ for all large $R$, for any given $\varepsilon>0$, even for smooth positive spectral densities with
all moments finite, and for planar monochromatic waves Lakshmi Priya's speed is sharp up to $\log R$ for every atomless spectral
measure.
```

**Item** (after (22)).
```latex
\item[(N)] \emph{High-frequency spectral spikes.} Let $m\ge2$, let $F$ be a centred stationary Gaussian field on $\R^m$ with
covariance $\int e^{i\lambda\cdot x}d\rho(\lambda)$, where $\int|\lambda|^{2+2a}d\rho<\infty$ for some $a>0$, let $S$ be a
non-empty bounded open set, let $N_S(R;F)$ be the number of components of $Z(F)$ contained in $RS$ (inner probability if it is not
measurable; it is under $(\rho1)$--$(\rho3)$), and let $\rho^\sharp(r)=\sup_{|\lambda|\ge1}\rho(B_r(\lambda))$.
(a) There are $c=c(m,S)>0$ and $C,R_0<\infty$, depending only on $m$, $S$, $a$ and an upper bound for
$\int(1+|\lambda|^{2+2a})\,d\rho$, with $\P\{N_S(R;F)=0\}\ge\frac18\exp(-C\log R/\rho^\sharp(c/R))$ for $R\ge R_0$.
The threshold $1$ in $\rho^\sharp$ may be replaced by any fixed $\lambda_{\min}>0$ (this changes $c$ and $C$).
(b) If $\rho^\sharp(r)/(r^m\log\frac1r)$ is unbounded as $r\to0$, then $\limsup_{R\to\infty}R^{-m}\log\P\{N_S(R;F)=0\}=0$. So a lower
tail at speed $R^m$ forces $\rho(B_r(\lambda))\le Cr^m\log\frac1r$ for $|\lambda|\ge1$ and small $r$.
(c) For $\varepsilon\in(0,m)$, $\psi$ a radial $C^\infty$ bump with $\mathbf 1_{B_{1/2}}\le\psi\le\mathbf 1_{B_1}$ and
$p(\lambda)=e^{-|\lambda|^2}+\sum_{k\ge1}e^{(m-\varepsilon)k}\bigl[\psi(e^k(\lambda-ke_1))+\psi(e^k(\lambda+ke_1))\bigr]$, the
spectral density $p$ is even, smooth, positive, bounded on bounded sets, with all moments finite and $(\rho1)$--$(\rho4)$, and
$-\log\P\{N_S(R;F)=0\}\le CR^\varepsilon\log R$ for large $R$. For every $\omega(R)\to\infty$ a density of the same kind has
$\P\{N_S(R;F)=0\}\ge R^{-\omega(R)}$ for large $R$.
(d) Let $m=2$, let $\nu$ be an atomless symmetric probability measure on $\mathbb S^1$, $F_\nu$ the field with spectral measure
$\nu$, $N_R$ the number of components of $Z(F_\nu)$ contained in $B(R)$, and $\omega_\nu$ the modulus of continuity of the
distribution function of $\nu$ as in \cite{Pri26}. There are absolute constants $C,R_0$ with
$\P\{N_R=0\}\ge\frac18\exp(-C\log R/\omega_\nu(1/R))$ for $R\ge R_0$. Let $c_{NS}(\nu)$ be the almost sure limit of
$N_R/(\pi R^2)$, which is positive \cite[Theorem~1 and Appendix~C.3]{NS16}. With \cite[Theorem~1.6]{Pri26}, for every
$\kappa\in[0,c_{NS}(\nu))$ and $R\ge R_0$, $c'/\omega_\nu(1/R)-C'\le-\log\P\{N_R\le\kappa\pi R^2\}\le(C+3)\log R/\omega_\nu(1/R)$,
where $c'=c'(\nu,\kappa)>0$ and $C'=C'(\nu)$.
(e) If $F$ has $C^2$ paths and satisfies $(\rho1)$ and $(\rho3)$, then for every $\kappa>0$ there are $c=c(S)>0$ and
$C_\kappa<\infty$ with
\[
\P\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\ge\tfrac14\exp\bigl(-C_\kappa\log(2+|\lambda_0|)/\rho(B_{c/R}(\lambda_0))\bigr)
\qquad(R\ge1,\ |\lambda_0|\ge1).
\]
Hence, with (18)(b), for $C^2$ paths, $(\rho1)$--$(\rho3)$ and $S$ convex with $0\in S$, a lower tail at speed $R^m$ for one
$\kappa>0$ forces $\rho=p\,d\lambda$ with $p\in L^\infty_{\rm loc}$ and $p(\lambda)\le C\log(2+|\lambda|)$.
```

**Proof in brief**: the constructor's text (§13 of `constructor_A.md`, lines 720–734), unchanged. I checked each sentence against
the proofs: the event costs, the constant $0.46$, the graph argument, "arcs of length $2r$ lie in balls of radius $r$" (chord
$2\sin\frac r2<r$), and "length at least $0.89A$" ($\sqrt{0.8}=0.894$).
```latex
(N)(a): take $|\lambda_0|\ge1$ with $\rho(B_{c/R}(\lambda_0))\ge\frac12\rho^\sharp(c/R)$ and split
$F=\operatorname{Re}(A(x)e^{i\lambda_0\cdot x})+G$ by restricting the spectral measure to $B_{c/R}(\pm\lambda_0)$: $A$ is a circular
complex Gaussian field with spectrum in $B_{c/R}(0)$ and $\E|A(0)|^2=4\rho(B_{c/R}(\lambda_0))$, independent of $G$, whose spectral
measure is at most $\rho$. With $t\asymp\sqrt{\log R}$ the event $\{\inf_{R\bar S}|A|\ge t,\ \sup_{R\bar S}|\nabla A|\le t/4\}$ costs
$\exp(-Ct^2/\rho(B_{c/R}(\lambda_0)))$ (regression on $A(0)$ and Dudley's bound), and $\{\sup_{R\bar S}(|G|+|\nabla G|)\le t/4\}$ has
probability at least $\frac12$ (Borell--TIS on unit cubes and a union bound, uniformly in $\lambda_0$). On both events every zero of $F$
in $R\bar S$ has $|\partial_uF|\ge0.46\,t|\lambda_0|$, $u=\lambda_0/|\lambda_0|$, so $Z(F)\cap R\bar S$ is locally a graph over open
balls of $u^\perp$ and a linear function $x\cdot v$, $v\perp u$, has no local maximum on it; a compact component in $RS$ would carry
one ($m\ge2$). (b), (c) and (d) follow from (a): in (c) the bump pair at $\pm ke_1$ with $e^{-k}\asymp R^{-1}$ gives
$\rho^\sharp(c/R)\gtrsim R^{-\varepsilon}$, and $(\rho4)$ holds by \cite[Appendix~C.2]{NS16}; in (d) arcs of length $2r$ lie in balls of
radius $r$, $\omega_\nu$ is subadditive, and $c_{NS}(\nu)>0$ by \cite[Appendix~C.3]{NS16}. (e) is the proof of (18)(b) with the
Cameron--Martin shift $A\operatorname{Re}(e^{i\lambda_0\cdot x}\psi)$, $\psi$ the normalized spectral bump on $B_{c/R}(\lambda_0)$: as
$|\lambda_0|\ge1$, at every point of $RS$ the shift and its derivative across the wave fronts together have length at least $0.89A$, so the
Kac--Rice integrand is at most $CA^m|\lambda_0|^{2m}e^{-cA^2}$ and $A^2\asymp\log(2+|\lambda_0|)$ makes the mean count less than
$\frac\kappa2\operatorname{vol}(RS)$; the bound on $p$ follows by Besicovitch covering.
```
(The event for $G$ is written with $|G|+|\nabla G|$ here and with $\max(\sup|G|,\sup|\nabla G|)$ in §6; the difference is a factor
2 in $t$, harmless in a sketch.)

**Credit** (after the paragraph on (22)).
```latex
(N) is new as far as we can tell. Its mechanism, a field that imitates a pure wave of large random amplitude at a frequency carrying
much spectral mass, is that of \cite[Proposition~1.1]{FFP26} for $m=1$, where a pure wave of frequency $X$ has $X/\pi$ zeros per unit
length, so spectral mass at high frequency causes overcrowding of zeros; for $m\ge2$ a pure wave has no compact nodal component,
which is what (N)(a) uses. (N)(a) is the mechanism of (18)(a) moved away from the origin, and (N)(e) is the proof of (18)(b) with the
dependence on the frequency made explicit. For compactly supported symmetric $s$-Ahlfors-regular spectral measures (under the
conditions of \cite[Theorem~1.3]{Heg26}), \cite[Theorem~1.3]{Heg26} bounds critical-point holes, hence $\P\{N_S(R;F)=0\}$, below by
$e^{-CR^s(\log R)^{m+1}}$; (N)(a), with the threshold in $\rho^\sharp$ lowered to $|\lambda_1|$ for some $\lambda_1\ne0$ in the
support, gives $e^{-CR^s\log R}$ there, for the larger event $\{N_S(R;F)=0\}$, and (N)(a) applies to every $\rho$ as in (N). For
$m=2$, \cite[Theorem~1.8]{Pri26} proves the sharpness of \cite[Theorem~1.6]{Pri26}, without the factor $\log R$ and for small
$\kappa>0$, for spectral densities $\psi>0$ with $\sqrt\psi\in C^5$; (N)(d) gives it up to $\log R$ for every atomless $\nu$,
including $\kappa=0$. For some spectral measures with finitely many atoms, for instance the uniform probability measure on
$\pm(1,0),\pm(0,1),\pm(1,1)/\sqrt2$, the count does not concentrate at all \cite[\S7]{KW18}.
```

**"Still open"** (sheet lines 827–828): the constructor's replacement unchanged, i.e. replace "the lower tail at speed $R^m$ for
stationary fields with a bounded spectral density outside the Cameron--Martin condition of (16), and for locally bounded spectral
densities that are unbounded at infinity (between (16) and (18));" by
```latex
the lower tail at speed $R^m$ for stationary fields with a bounded spectral density outside the Cameron--Martin condition of (16),
and, for $C^2$ fields, with an unbounded spectral density $p\le C\log(2+|\lambda|)$ (between (16) and (N)(e)); whether the factor
$\log(2+|\lambda_0|)$ in (N)(e), and the factor $\log R$ in (N)(a) and (N)(d), can be removed;
```

**Audit record** (sheet line 835): replace the final "item (22): \texttt{targets/algebraic-upper-tail/AUDIT.md}." by
```latex
item (22): \texttt{targets/algebraic-upper-tail/AUDIT.md}; item (N): \texttt{targets/spike-lower-tail/AUDIT.md}.
```

**Bibitems** (new; FFP26 data and KW18 data checked by me on Crossref and against the arXiv sources 2303.14808v3 and 1707.00766v3;
keys FFP26 and KW18 are not yet used in the sheet).
```latex
\bibitem{FFP26} N.~D.~Feldheim, O.~N.~Feldheim, M.~E. Lakshmi Priya, \emph{A sharp transition in zero overcrowding and undercrowding
probabilities for stationary Gaussian processes}, J.\ Anal.\ Math.\ \textbf{158} (2026), no.~1, 211--232, DOI 10.1007/s11854-025-0426-8;
arXiv:2303.14808 (proposition numbers refer to the arXiv version).
\bibitem{KW18} P.~Kurlberg, I.~Wigman, \emph{Variation of the Nazarov--Sodin constant for random plane waves and arithmetic random
waves}, Adv.\ Math.\ \textbf{330} (2018), 516--552, DOI 10.1016/j.aim.2018.03.026; arXiv:1707.00766 (section numbers refer to the
arXiv version).
```
Existing bibitems used unchanged: NS16 (Theorem 1 and Appendix C are in arXiv:1507.02017v1), Pri26, Heg26.

**Optional, not applied:** R3 and R7 (wording in (N)(c$'$), (N)(e)); R4 (after "(N)(a) applies to every $\rho$ as in (N).":
"The closest technique for $m\ge2$ is Hegde's: narrow spectral packets as Cameron--Martin directions \cite[Corollary~5.5]{Heg26},
and two nearly parallel waves \cite[Lemma~5.4]{Heg26}, needed there because a single wave has critical points on its crests.");
R6 (add to "Still open": "whether an atomless $\rho$ can have $\P\{N_S(R;F)=0\}\ge R^{-C}$ for large $R$;"); R8 (Answer box
wording); R9 (Kurlberg–Wigman mechanism).

## 8. Progress log (PT, from `TZ=America/Los_Angeles date`)
- 11:04 start; md5 of `constructor_A.md` recorded (0bf476e3…, 771 lines); read `targets/ROLES.md`, `AUDIT.md` of this target,
  the constructor file in full, the N095 sheet (items (11), (16)–(22), proofs in brief, credits, "Still open", audit record).
- 11:04–11:15 line-by-line check of §§0–10 (Lemmas 2.1, 3.1, 4.1, 5.1, Corollary 4.2, S(a)–(e), Corollary 10.1); imported lemmas
  checked in `targets/ns09-lower-tail/constructor_A.md` §3, §8 and `targets/rm-lower-tail/constructor_A.md` §10; NS16 Theorem 1,
  Appendix C.2, C.3 checked in the source.
- 11:15 Lakshmi Priya (Theorems 1.6, 1.8, Notation, Result 1.2, Remark 1.4, (13), §6 proof), Hegde (Theorems 1.1, 1.3, Example 1.5,
  §2.2, §5), FFP (Proposition 1.1, §3, §1.6), KW18 (§7, Appendix) read; Crossref data for FFP, KW18, Pri26 checked; arXiv API
  version data checked. md5 of `constructor_A.md` unchanged at 11:23.
- 11:26 sections 1–4 saved (verdict, per-claim table, F1–F8, R1–R7, imported statements).
- 11:27–11:31 numerics: `code_audit_A/lemma31_controls.py` (21 s) and `code_audit_A/spectral_checks.py` (3 s) run with one thread
  and `nice -n 10`; outputs saved next to the scripts.
- 11:31–11:36 citation indexes (a public citation graph; OpenAlex out of budget), five more arXiv queries; KW18 §7 re-read (F3 now names
  the six points); F9, R8, R9 added. md5 of `constructor_A.md` unchanged at 11:34.
- 11:37 section 5 saved.
- 11:37–11:41 sections 6 and 7 saved; the $\gamma=0.8$ exponent in `spectral_checks.py` traced to my midpoint rule and fixed with
  the exact distribution function (exponents now 1.000, 0.500, 0.200); sheet item (16) re-read for F6.
- 11:41–11:43 second pass over Lemmas 3.1, 4.1, 5.1, Corollary 4.2, S(a), S(b), S(c$'$), S(d), S(e) Step 1 and Corollary 10.1:
  nothing new. Proof in brief pasted verbatim into §7 (checked with `diff`).
- 11:43 end. md5 of `constructor_A.md` at the end: 0bf476e352074fa679e3cad0e5f7b295 (771 lines), **unchanged** since the start.
  Unchecked by me: the constructor's screening of the 164 works citing NS16 (OpenAlex unavailable).
