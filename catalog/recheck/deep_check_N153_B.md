Curated by Paata Ivanisvili

# Deep check B (second independent reader): N153, the Erdős–Herzog–Piranian lemniscate conjecture

**Verdict: SOLVED (preprint).** I read the complete proof of Theorem 1.3 (all degrees, equality cases) line by line, together with the cubic manuscript on which the degree 3 rests, re-derived every step, and found no gap and nothing to repair. The finite computation was redone for **all** degrees 4–255 with my own programs, written from the text only (ball arithmetic, or double precision with explicit error terms); every scalar inequality and every cover that the proof needs was confirmed. The author's programs and the formal proof were not used.
Work: Monday 21 December 2026, 22:56 PT, to Tuesday 22 December 2026, 00:29 PT. This verdict was on file before the first report was opened (Section 9).

## 1. Citation
T. Zhang, *A proof of the Erdős–Herzog–Piranian lemniscate conjecture*, arXiv:2611.12830v1, 9 November 2026, 63 pages, unrefereed, only version (md5: PDF `58921877938c203dc51fc9693a6d1fa5`, source `f92ee1fb359f871952ccdc922f5530b0`).
For degree 3: B. E. Dahlke, *The cubic Erdős–Herzog–Piranian lemniscate inequality*, Zenodo, 21 May 2026, doi:10.5281/zenodo.20318611, 9 pages, unrefereed, only version (md5 `ffb31a50552f2c55d7e4065084fb9d52`).

## 2. Match with the question
Theorem 1.3, verbatim: "Let $p:\mathbb C\to\mathbb C$ be a monic complex polynomial of degree $n\ge1$, and set $p_0(z):=z^n-1$. Then $\ell(\partial E_1(p))\le\ell(\partial E_1(p_0))$. Equality holds if and only if $p(z)=(z-z_0)^n-e^{i\theta}$ for some $z_0\in\mathbb C$ and $\theta\in\mathbb R$." Here $\partial E_1(p)=\{|p|=1\}$ and $\ell$ is length.
The sheet asks for $|\{|p|=1\}|\le|\{|z^n-1|=1\}|$ for every $n\ge1$ and every monic $p$. Same objects, same quantifiers, no restriction. The equality cases are an addition. Nothing stays open.

## 3. Structure of the proof (own words)
A maximizer $p$ can be taken with all critical values on the unit circle $\mathbb T$. The Möbius maps $M_\beta(w)=w/(1-\beta w)$ are lifted to monic polynomials $F_\beta$ and source maps $\Phi_\beta$ with $F_\beta\circ\Phi_\beta=M_\beta\circ p$. Averaging the length over $|\beta|=r$, Parseval's identity and $r\to1$ give the **mass inequality**
$$\ell(\partial E_1(p))+\sum_{k\ge1}\mathcal E_k+\langle\Delta(F_\xi,\mathcal L_\xi)\rangle_{\xi\in\mathbb T}\le U_n,\qquad U_n-\ell(\partial E_1(p_0))<2\pi-8\log2=0.738\ldots,$$
where $\mathcal E_k\ge0$ and $\Delta(F,\mathcal L)=\lim_R(2nR-\ell(F^{-1}(\mathcal L\cap\{|w|\le R^n\})))\ge0$ is a Crofton integral that counts missing real zeros. If two critical values differ, then $\Delta$ is bounded below by an absolute constant times $(\text{diameter}/2)^{1/n}$ (*line estimates*). Together with lower bounds for $\mathcal E_k$ this contradicts maximality unless the critical values are very close; for a short arc a direct comparison (Lemma 3.14) gives $\ell(\partial E_1(p_0))-\ell(\partial E_1(p))\ge(2\tau)^{1/n}(\Delta-\text{error})$. So a maximizer with critical values on $\mathbb T$ has one critical value, $p=(z-z_0)^n+v$. A second variation (Lemma 16.1) shows that every maximizer has its critical values on $\mathbb T$. The line estimates are proved uniformly for $n\ge256$ (zeros of a derivative of order about $2\sqrt n$, interpolation on parallel lines) and by explicit scalar tests and covers for $4\le n\le255$.

## 4. Table (numbers of the PDF)
| statement | verdict | what was checked |
|---|---|---|
| Lemma 2.1 (existence, continuity, critical values on $\mathbb T$) | VALID | source read (Eremenko–Hayman, arXiv:0805.2295v2, Lemmas 4, 5). The second half also follows from Lemma 16.1 |
| Lemma 2.2 (degree 3) | VALID | complete cubic manuscript re-derived, Section 5 |
| Lemma 2.3, Rem. 2.4 (local maximum at $z^n-1$) | VALID | source read (Fryntov–Nazarov, §6): $\lvert L_p\rvert\le\lvert L_{p_0}\rvert-ca+C(r^2+a^2/r)$, $r=a^{2/3}$ |
| Lemma 2.5 | VALID | connection formula plus duplication formula: $2\pi\Gamma(x)/\Gamma(\frac{1+x}2)^2=2^xB(\frac12,\frac x2)$ |
| Lemma 2.6 (compactness) | VALID | rescaling by $K_k$, limit with all critical values $0$ is $z^n$ |
| Lemmas 2.7, 2.8, Rem. 2.9, Cor. 2.10 | VALID | Kuznetsova–Tkachev, Theorem 4, compared; $L^2$ boundary values; every arc is run through once |
| Lemmas 2.11, 2.13 | VALID | inverse branches; Crofton with $\frac12$ (unit segment gives $1$) |
| Lemma 2.14, (2.10) | VALID | residues at the zeros of $p'$; numerically exact for $n=3,\dots,8$ |
| Lemmas 2.15–2.19, Cor. 2.18, 2.20 | VALID | lift $H$, area theorem, weighted homogeneity of $R_n$; $\operatorname{cap}M_{i\tau}[-1,1]=\frac1{2\sqrt{1+\tau^2}}$ |
| Lemma 3.1, Rem. 3.2 | VALID | each of the $2n$ ends is eventually monotone in the normal direction; dominated convergence in $\theta$ |
| Lemma 3.3 (deformation) | VALID | $\partial_\beta(F\circ\Phi)=(F\circ\Phi)^2$; resultant identity bounds the critical values, Lemma 2.6 the coefficients; monodromy |
| Lemma 3.4 (circle to line) | VALID | clipped curves by Crofton; tails $O(R^{-1/n})$ uniformly, (3.12) re-derived |
| **Prop. 3.5, Cor. 3.6** (mass inequality) | VALID | leading part $z(1-\beta z^n)^{-1/n}$; negative part of $D_r$ is $O((1-r^2)^{1-1/n})$ because of Lemma 2.3 and compactness; Fatou; $J(x)+J(-x)>8\log2$ |
| Lemma 3.7, Cor. 3.8, Rem. 3.9 | VALID | only $(j,s)=(n,0)$ contributes to $w^{-n}$; numerically exact |
| Lemma 3.10, Cor. 3.12 | VALID | $1+2i\tau M_{i\tau}(r)=\frac{1+i\tau r}{1-i\tau r}$ |
| **Lemmas 3.13, 3.14** (short arc) | VALID | all three steps and all constants; diagonal terms with $v\le1$ have the good sign; $(0,n),(n,0)$ give $4\operatorname{Im}h_n\sin\vartheta$. Direct test: left side between $-0.02$ and $0.002$, bound $\ge1.3$ |
| Lemma 3.15 ($\kappa_5,\dots,\kappa_8$) | VALID | expansions and the four maxima ($\frac1{4\sqrt2}$, $0.2624$, $\frac{493}{1372}$, $\frac{2987}{5832}$) |
| Lemmas 3.16, 3.17 | VALID | first variation $\int A_1=0$; $\gamma_2=s_bh_{2n}-b[\beta]h_n$; numerically exact |
| Prop. 3.18 ($5\le n\le8$, line to circle) | VALID | rearrangement for the mean; own evaluation, Section 6 |
| Lemma 3.19, (3.50)–(3.52) | VALID | discriminant $=-27D$ (symbolic); second derivative bounds re-derived, tested at $4\cdot10^5$ random points for each $n$ |
| (4.1), $c_*>0.913$, Lemma 4.1 | VALID | area formula in the target angle; elliptic coordinates; $c_*=0.913893\ldots$ |
| **Lemma 4.2** (sampled derivative) | VALID | Jacobian $\lvert\operatorname{Im}(e^{i\theta_j}V)\rvert/k$, Fourier series of $P_k$, contour $\lvert\omega\rvert=\frac9{10}r$, constant $95/117$ |
| Lemma 4.3 | VALID | recurrence for the centred moments, $\frac{33W^2}{446(223-W)}=0.0293<\frac1{32}$ |
| **Theorem 5.1** ($n\ge256$) | VALID | every constant recomputed: $R<0.5768$, $S<2.2872$, $\sum\lvert w_i\rvert<9.141$, $M_h/n>0.3714$, $q^M(b/s)^k<0.0183$, last product $<2\cdot10^{-21}$; choice of $\theta$ and $E$; operator $w/\sin w$ |
| Theorem 5.2 | not needed | – |
| Lemma 6.1, **Prop. 6.2** ($n\ge28$) | VALID | constants by hand; also direct evaluation of the intermediate range for $28\le n\le400$ |
| Lemmas 7.1, 7.2, 7.3 | VALID | average over a disc, $\rho^2$ minimal at $\eta=0$; extreme points of a polytope of weights; prefix inequality |
| **Prop. 8.1** ($28\le n\le255$) | VALID | Newton bounds, Rolle count $c+j$, interpolation, $\|Q'\|\le V_0$, Rouché, (8.6); own evaluation |
| Lemmas 9.1–9.5, **Prop. 9.6** ($15\le n\le27$) | VALID | expansion of $(z-x)J(z+\frac x{m-1})$; majorant of prefix sums; closed walks of the companion matrix; collinearity used through $\lvert\sum\bar\zeta_iw_i\rvert=\lvert\sum\zeta_iw_i\rvert$; own evaluation |
| Lemma 10.1, (10.4)–(10.10), **Prop. 10.2** ($9\le n\le14$) | VALID | $J'(r)\le0$; $\operatorname{Re}A>\frac12$; Schwarz lemma twice; Newton identities for the strips; own evaluation |
| Lemmas 10.3, 10.4, **Prop. 10.5** (circle, $9\le n\le27$) | VALID | expansion of $R_9$, $\frac{23}{40}+\frac{13}{40}$; own evaluation |
| Lemma 11.1, **Prop. 11.2** ($n=8$) | VALID | arithmetic–geometric mean for $r_j^{-2}$; own evaluation |
| Lemma 12.1, **Prop. 12.2** ($n=6,7$) | VALID | charts A, B cover all $(f,g)$; tests (12.5), (12.6), sign of $\operatorname{sgn}(a)\sin((n-2)\theta+\varphi)$, paired heights; symmetries of the phases; own certificate |
| Lemmas 13.2, 13.3, **Prop. 13.1** ($n=5$) | VALID | (13.7), (13.8) re-derived; $d\le\frac56$; powers 20 and 30; own covers |
| Lemma 15.2, **Prop. 15.1** ($n=4$) | VALID | factorization of the parameter quartic (symbolic); own cover; Step 2: $0.5768<0.5780$ |
| **Lemma 16.1**, end of the proof | VALID | $V=-R_p/p'$ has a pole at a critical point off $\mathbb T$, so $\partial_t\partial_{\bar t}\ell>0$ |

*Cited sources not opened:* Dolzhenko 1963 (classical Crofton formula), Duren, Ransford, Saff (textbook facts), Gonçalves (the inequality is proved in the text).

## 5. Degree 3
The cubic manuscript reduces to $p_\varphi(z)=z^3-3c^2z-\cos\varphi$, $2c^3=i\sin\varphi$. I re-derived: the normal form; $p_\varphi(2cx)=-\cos\varphi+i\sin\varphi\,T_3(x)$; the circle condition as two rays for $\eta=\frac{u^3-1}{u^3+1}$, $x=\frac12(u+u^{-1})$, $\lvert\cos\arg\eta\rvert=\sin\frac\varphi2,\cos\frac\varphi2$; the three-branch estimate (monotone in $t$, maximum at $\psi=\pi/6$); $K(c)\le3A(c)+B(c)$; $K<8$ for $c\le1/\sqrt2$ ($3\cdot2.29+\frac{10}9=7.981$); the final bracket $\le-\frac{50}7\lambda^2+\frac67\lambda^4<0$, hence $\ell(p_\varphi)<(1-\lambda^4)^{1/3}\,\ell(z^3-1)$ for $\varphi>0$. Complete and elementary; strict for two distinct critical values, as Lemma 2.2 states.

## 6. Finite computation: what was covered by own programs
| part | range | result (needed) |
|---|---|---|
| Prop. 8.1, all tests, with the best $M$ and with $M=1$ | all $n=28,\dots,255$ | $c\ge0.0385$ ($>0$, $n=32$); $Z\ge0.01963$ ($>0$, $n=30$); $V_0/(nr^{n-1}Z)\le0.0849$ ($<1$); $Y_0\le0.7065$ ($<1$, $n=31$) |
| Prop. 9.6 (own peeling table, own radii) | all $n=15,\dots,27$ | $\lvert\mathcal V\rvert/2\le0.93985$ ($<1$); collinearity ratio $\le0.83729$ ($<1$); worst case $n=15$ |
| Prop. 10.2 (128 radius intervals, own contours) | $n=9,\dots,14$ | $n\ge10$: both ratios $\le0.9188$ ($<1$); $n=9$: all caps (10.8) confirmed, variance $0.9322$, strip area $1.002$ ($>0.82$) |
| Prop. 11.2 | $n=8$ | caps (11.2) confirmed, variance $0.9631$, strip area $0.850$ ($>0.78$) |
| Lemma 12.1, all 128 entries of the table | $n=6,7$ | confirmed; 182 128 parameter boxes, $32\,768$ to $524\,288$ cells each |
| Prop. 12.2, all 64 subintervals each | $n=6$ / $n=7$ | certified area $\ge0.7302$ ($>0.73$) / $\ge0.7358$ ($>0.734$); subdivision needed exactly for 24–29 in 6B, 29–31 in 7A, 22–31 in 7B, as in the text |
| Lemma 13.2 / Lemma 13.3 | $n=5$ | areas $>7/4$ and $>5/2$ certified (32 352 parameter boxes) / 79 775 boxes of the four-parameter domain, none left |
| Lemma 15.2, 384 intervals | $n=4$ | $2.465,\ 1.593,\ 1.578$ on the three branches ($>1.45$) |
| circle comparisons (short arc and all larger diameters) | all $n=4,\dots,27$ | short-arc errors $0.8581$ ($n=5$, $<17/16$), $0.6802$ ($n=6$, $<0.73$), $0.5230$, $0.6840$, $0.7505$ ($n=9$, $<0.82$); adaptive cover of all larger diameters, every interval passes |
| Theorem 5.1, Lemma 4.3, Prop. 6.2 | $n\ge256$, $n\ge28$ | all constants recomputed, monotonicity in $n$ by hand |

Error control: ball arithmetic with 100–160 bits for all scalar tests; for the covers double precision, cell test $\min D>\frac18\sum U_jw_j^2+10^{-9}$ (rounding error below $10^{-11}$).

## 7. Attempts to refute
* *Line estimates.* For $F=z^{n-1}(z-a)$, $a^n=2n\big(\frac n{n-1}\big)^{n-1}$ (critical values $0$ and $-2$, line $\mathbb R$) the polar equation $\rho=a\sin((n-1)\theta)/\sin(n\theta)$ of $\operatorname{Im}F=0$ gives the deficit exactly: $\Delta=\frac{2(n-1)a}n-\int_0^\pi\big(\sqrt{\rho^2+\rho'^2}-\rho'\big)\,d\theta=1.78,\ 2.00,\ 2.10,\ 2.16,\ 2.19,\ 2.20,\ 2.21,\ 2.21,\ 2.21$ for $n=4,\dots,12$. Nothing smaller was found among all polynomials with two critical points, all with critical values $-1$ ($n-2$ times) and $1$, and 386 with random collinear critical values (diameter 2; length by quadrature, which agrees with the exact formula to $3\cdot10^{-5}$). The proof needs only $1.45,\ 1.0625,\ 0.73,\ 0.734,\ 0.78,\ 0.82$ for $n=4,\dots,9$ and $0.875$ for $n=10,11,12$. So in all these examples the estimates hold with a factor $1.2$ ($n=4$), $1.9$ ($n=5$), $2.5$ to $2.9$ ($6\le n\le12$) to spare.
* *Mass inequality,* $n=3$: for five values of $\varphi$, $\ell(p)+\langle\Delta\rangle+2\pi(I_0-1)\lvert h_3\rvert^2$ lies between $9.293$ and $9.434$, below $U_3=9.8398$.
* *Lemma 3.14:* eight examples with $n=4,5,6$; $\ell(p_0)-\ell(p)$ equals $(2\tau)^{1/n}\Delta(F,\mathbb R)$ up to $0.5\%$.
* *Main theorem:* 90 random polynomials, $n=3,\dots,8$: no violation.
* *Coefficient bands and contour lemma:* 60 random root sets, 15 random polynomials: no violation. *Strips of Prop. 12.2:* 26 796 random admissible slices inside certified strips: each has a nonreal zero.
* *Limits:* $n=2$ (one critical value), $\delta\to0$ (covered by Lemma 3.14), coinciding critical values with different critical points ($\delta>0$ is all that is used), $n\to\infty$ (Tao's theorem agrees).

## 8. The weakest points, and why they hold
1. *$r\to1$ in Prop. 3.5.* Fatou needs a lower bound for $D_r$; it comes from local maximality of $z^n-1$ (refereed) and compactness. The constant is not explicit, but none is needed.
2. *Lemma 3.14.* The error is bounded from one side only; the discarded terms have the right sign. Confirmed numerically.
3. *Tight tests* ($Z=0.0196$ at $n=30$; area $0.7302$ against $0.73$ at $n=6$). They are tight because the parameters were chosen just good enough: for $6\le n\le12$ the smallest deficits found are $2.5$ to $2.9$ times the value needed (Section 7).
4. *Lemma 4.2*, the only place with oscillatory integrals: exact analytic powers and a contour shift, no stationary phase.
5. *Degree 3 rests on another unrefereed manuscript.* Its proof is five pages of elementary analysis and was checked completely.
No repairs.

## 9. Provenance, reception, comparison
Automated assistance disclosed by the author (language editing, figures, exploratory discussion); he states that the arguments are his own. A public supplement contains his programs (not run here; all numbers in the text agree with mine or are weaker). He also published a formal proof; not used. No second version, erratum, withdrawal or objection found on 22 December 2026 (arXiv, web searches). The problem page 114 of the Erdős problems site (edited 21 December 2026) still credits Tao for large $n$ and carries no exposition; other trackers list the paper as a claim without review. No published human check found.
An expert's public list of open problems (read on 22 December 2026) now says that the problem is solved completely by Zhang; the expert is thanked in the paper, and this is not a review. A Zenodo note of 6 December 2026 (doi:10.5281/zenodo.24894614), which I could not open and know only from the first sweep, announces a second, computer-assisted proof for $n=3$.

*Comparison with the first report* (`second_check_N153.md`, opened on 22 December 2026, 00:10:50 PT, after the verdict above was saved; md5 of my version at that moment `f90ce68e2b728f9553dae0d88d62a9fb`).
* Same match, and the same verdict for every statement that the proof uses: VALID, no repair. Both readers checked the cubic manuscript completely. The first reader also checked Theorem 5.2, ran the author's programs and read the statement of the formal proof; I did none of these three.
* Same numbers where the computation has no free choices: $c_{\min}=0.0385$, $Z_{\min}=0.0196$, $Y_0\le0.7065$; $0.93985$ and $0.83729$ for $n=15$; short-arc errors $1.3562,\ 0.8581,\ 0.6802,\ 0.5230,\ 0.6840,\ 0.7505$ for $n=4,\dots,9$. The same $y$-intervals need the signed or the paired test.
* Elsewhere the certified values differ, because meshes and contours differ, and all of them suffice. Examples (first report / here / needed): $n=6$: $0.7343$ / $0.7302$ / $>0.73$; $n=7$: $0.7395$ / $0.7358$ / $>0.734$; $n=10$: $0.931$ / $0.919$ / $<1$.
* One numerical remark of the first report needs a correction, without influence on the proof (its Section 6, item 4, and Section 8, place 5): its smallest deficits for $n=6,\dots,10$, namely $2.5,\ 3.3,\ 4.1,\ 5.9,\ 6.9$, are not minimal. The exact values for $z^{n-1}(z-a)$ are $2.10,\ 2.16,\ 2.19,\ 2.20,\ 2.21$. So "more than three times larger" than needed ($n=6,7$) should read "2.9 times".
* Changed in this report after the first one was opened: this section; the deficits in Section 7 and item 3 of Section 8 (my earlier values were root counts on a grid, inaccurate near multiple roots); the credit to Wang for $n=2$. Verdict and table are unchanged.

## 10. Proposed text for the sheet
Literature status: `SOLVED (preprint, 2026; proof checked independently twice by this project)`.
```latex
\item \textbf{Solution in every degree (preprint).} Zhang \cite{Zh} (arXiv:2611.12830v1, November 9, 2026, unrefereed;
automated assistance disclosed by the author) proves $|L_p|\le|L_{p_0}|$ for all $n\ge1$ and all monic $p$, with equality
iff $p=(z-z_0)^n-e^{i\theta}$. The critical values of a maximizer are moved by M\"obius maps until the unit circle becomes a
line; the length lost is a Crofton integral of missing real zeros. The estimates are uniform for $n\ge256$ and
computer-assisted for $4\le n\le255$; $n=2$ is due to Wang \cite{Wa} and Eremenko--Hayman \cite{EH}, $n=3$ to Dahlke \cite{Dah}
(preprint). This project checked both preprints line by line twice, and recomputed all finite estimates for
$4\le n\le255$ with its own programs. Refereed or accepted: $n=2$ \cite{Wa,EH} and all large $n$ \cite{Tao}.
```
The bibliography entries `Zh`, `Dah`, `EH`, `Tao` of the sheet are correct. New entry (abstract read on the page of the journal: "we solve the case n=2 of a conjecture proposed by Erdos, Herzog and Piranian"):
```latex
\bibitem{Wa} C.~Wang, \emph{The arc length of the lemniscate $|w^2+c|=1$}, Acta Math.\ Sci.\ Ser.~A (Chin.\ Ed.)
\textbf{18} (1998), no.~3, 297--301 (in Chinese).
```
The items "Small degrees", "Claimed full solution" and "Most recent confirmation of openness" of the sheet have to be adapted.
