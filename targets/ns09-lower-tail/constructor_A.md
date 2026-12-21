Curated by Paata Ivanisvili

# N095 credit check: the lower-deviation half of NS09 for general stationary fields (constructor A)

STATUS (09:19 PT, Mon Dec 21 2026): VERSION 2, COMPLETE (constructor A; revision after hostile audit A, with credit points
C1 (Hegde) and C2 (Lakshmi Priya) from the coordinator). Ready for the auditor's confirmation. No git write commands were run.

## Version 2 changes

Version 1 (08:01 PT; md5 98063993a2f9aba19e4efbe9e54b5611, 782 lines) was audited in `audit_hostile_A.md` (md5
4bac531aadb7668f9b4788ca9d3a0197, 753 lines; verdict VALID WITH FIXES, no claim invalid). Version 2 applies the required fixes
F1–F9 and the optional remarks R1–R11 of that audit. Section numbers below are those of this file.

| fix | what changed | where |
|-----|--------------|-------|
| F1 | Lemma K, step (iii): the lower volume bound is used only for radii $\le\pi/2$; for $\rho'/\sqrt n>\pi/2$ at most one ball occurs. Statement unchanged | §7, proof of Lemma K |
| F2 | BMW19 count nodal *domains*. New Lemma 7.4a: $N(F;B(R))\le\mathcal N(F;R)\le N(F;B(R+1))$, so BMW19's $c_{NS}(\rho)$ equals $\nu(0)$; Remark 7.4 now concludes for domains; BMW19's "$(\rho4)$" is $c_{NS}(\rho)>0$ | §7 Lemma 7.4a, Remark 7.4; ledger L7.4a, R7.4; §9.4 item (N) |
| F3 | Under the weaker hypotheses the bound holds for every $\kappa<\nu(\ell)\in[0,\infty]$ (finiteness and positivity of $\nu(\ell)$ are not reproved); (W3) kept; the self-contradictory "no kernel decay" phrase replaced | §5.1 Verdict V1/V11; ledger V1, V11; §9.2 sentence for (11) |
| F4 | Theorem 4(a): $\lvert\lambda\cdot x\rvert\le\frac14$; "$\varepsilon\in(0,\nu)$, $\nu>0$" | §8 Theorem 4(a) and its proof |
| F5 | The Kac–Rice step of Theorem 4(b) is now Lemma 8.3 (route (B) of the audit: Sard's theorem for the Gauss map, averaging over directions, a Fatou form of Kac–Rice; $C^2$ paths), with route (A) ($C^3$ paths, Azaïs–Wschebor) recorded as an alternative. Theorem 4(b) and the monochromatic-wave consequence are now [proved] | §8 Lemma 8.3, proof of (b), "Consistency and gaps"; ledger T4b, MRW, L8.3; §9.4 item (N+2); §10 |
| F6 | "No decay of correlations" removed from every credit text and qualified in the remark after Theorem 1 ((CM) forces $K\in L^2$) | §4 remark after Theorem 1; §6.3; §9.2 (1); §9.3 |
| F7 | Lemma K is the standard mean-value inequality at scale $n^{-1/2}$ (Gayet–Welschinger; Welschinger's survey, Prop. 2.8); removed from every novelty list | ledger LK; §6.3; §7 Lemma K and V8; §9.1 (8); §9.2 (8); §9.4 credit |
| F8 | Sheet text replaced by the audit's §7.4 text: $\nu(\ell)\in[0,\infty]$, $\kappa<\nu(\ell)$, $c=c(\kappa,\ell,F)$, $R_0=R_0(\kappa,\ell,F,S)$, nodal domains for BMW19, $N(f_n-\ell;U)$ defined, $n_0=n_0(\kappa,\ell,m,U)$, $C^2$ paths in (b) with Lemma 8.3. Items numbered (N), (N+1), (N+2) (item (15) of N095 is taken) | §9.4 |
| F9 | Last sentence of Remark 7.5 ("On $\mathbb S^d$ and $\mathbb T^d$ both inputs are classical") deleted; Remark 7.5 stays [conditional] | §7 Remark 7.5 |
| R1 | Lemma 3.4(iii): one-line proof from NS16 Theorem 1 with $S$ the cube | §3 Lemma 3.4 |
| R2 | Constant slips: $c=s_0^2/(16T^m)$ in Theorem 3; $4\arcsin\tau\le2\pi\tau$ per period in the proof of $(\ast)$; range $2r\lvert x\rvert\le\pi$ in Lemma 8.2(ii) | §7 Step 5; §8 |
| R3 | Šura-Bura parenthesis: $U\subset D$ suffices | §1 |
| R4 | Proposition 2(a) stated for continuous $q$ | §5 |
| R5 | Lemma 3.1: the $C^1$ version is constructed (mean-square derivative, Hölder version, identification) | §3 Lemma 3.1 |
| R6 | Proposition 2(d): only "bounded density $\not\Rightarrow$ (CM)" is strict; whether (CM) is strictly weaker than the amalgam condition is not shown | §5 |
| R7 | $\nu(\ell)$ uses the outer expectation when the count is not known to be measurable | §3 Lemma 3.4 |
| R8 | Lemma 3.2 for $F+h$: its proof applies verbatim | §8, proof of (b) |
| R9 | Remark (b) after Theorem 1 written with the explicit scale-dependent constants and the uniformity proviso | §4 |
| R10 | Informational (the citation-index screen was not repeated by the audit; its arXiv and web searches found nothing contradicting §6); recorded, no other change | §6.2 |
| R11 | Credit: within the project the route was first noticed in Remark (4) of the blind reconstruction of item (13) | §6.3; §9.4 credit |
| C1 | Hegde, arXiv:2612.12353 (coordinator, 09:1x PT). Lemma 4.1 (restriction estimate; with Corollary 3.8 it bounds sums of squared suprema of $\nabla h$ over small balls) cited next to (CM) and Proposition 2, and the novelty wording for (CM)-type estimates toned down (Proposition 2 is no longer listed as new); the architecture of his proof of Theorem 1.1 recorded as close to Theorem 1. Theorem 1.3 gives special cases of Theorem 4(b) for $s<m$ at the rate $e^{-R^{s+o(1)}}$ (a critical-point hole in a ball containing $RS$ forces $N_S(R;F)=0$); the novelty of 4(b) is now stated "in this generality (every $\rho$ whose restriction to some bounded open set has no bounded density, $m\ge2$)" | §1 (CM); §5 Proposition 2; §6.2 new bullet; §6.3 KNOWN (v)–(vii) and NEW; §8 Lemma 8.1 note, "Relation to the literature", "Consistency and gaps"; §9.1–§9.4 (credit for (1), (8), (11), (N), (N+2)(b)); §10; ledger P2, T4b, MRW, LIT |
| C2 | Lakshmi Priya, arXiv:2012.10302 (AIHP 62 (2026)). Theorem 1.8 ($m=2$, positive density $\psi$ on $\mathbb S^1$ with $\sqrt\psi\in C^5$, $\P\{N_R/\pi R^2\le\kappa\}\ge e^{-C_\kappa R}$ for small $\kappa$) recorded as another special case of Theorem 4(b); Lemma 5.1 cited as a restriction estimate of the (CM) kind | §1 (CM); §4 Remark (b); §5 Proposition 2; §6.2 her bullet; §6.3 KNOWN (v), (vii); §8 "Relation to the literature", "Consistency and gaps"; §9.1–§9.4; ledger P2, T4b, MRW, LIT |

All of R1–R11 are accepted; none is declined. R4 and R7 offered two options each; the choices are those listed. C1 and C2 were
supplied by the coordinator from the literature check of this target's blind reconstruction (the blind files were not opened);
each citation was checked here against the arXiv source in /tmp (statements read, numbering confirmed by compiling). Also
updated: this STATUS line, the claim ledger, §0 (the audit was read; the blind files of this target were not opened), §9.1 and
§10. The version-1 sentence in (17)(b) on the monochromatic wave is dropped from the sheet text (§9.4 notes). Nothing else
changed in substance.

Conventions. Every claim carries one tag: [proved] (complete proof here, standard facts cited), [conditional] (proof complete
modulo a named statement that is not proved here), [heuristic], [numerical], [failed]. "Item (k)" is item (k) of the N095 sheet
`problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` (as of 07:30 PT today). Third-party sources were read
from copies in `/tmp/ns09lit/` only; nothing third-party is stored in the repository. Constants are not chased.

## Claim ledger

| id | claim | tag |
|----|-------|-----|
| L1 | Witness count $S^\mu_U$: finite, monotone in $\mu$, $S^\mu_U\le N(\cdot;U)$, persistence under perturbations with $\sup\lvert h\rvert\le\mu$ (Lemma 2.2) | [proved] |
| L2 | $S^\mu_U$ is lower semicontinuous on $C(\bar U)$ in the sup norm, hence Borel (Lemma 2.3) | [proved] |
| L3 | Recovery: $S^\mu_U(g)\uparrow N(g;U)$ as $\mu\downarrow0$ when every zero of $g$ in $U$ is regular (Lemma 2.4) | [proved] |
| L4 | Hölder Bulinskaya: under $(\rho1')$, $(\rho3)$, a.s. no point with $F=\ell$, $\nabla F=0$ (Lemma 3.1) | [proved] |
| L5 | Measurability of $N_S(R;F-\ell)$ under $(\rho1')$, $(\rho3)$ (Lemma 3.2) | [proved] |
| L6 | $\nu(\ell)=\sup_t=\lim_t$ of $t^{-m}\E N(F-\ell;\Lambda_t)$; $\nu^\sharp(\ell)=\nu(\ell)$ under $(\rho1')$, $(\rho3)$; $\nu(0)=\nu_{NS}$ under $(\rho1)$–$(\rho3)$ (Lemma 3.4) | [proved] (last part cites NS16) |
| T1 | **Theorem 1** (criterion): (CM) implies the lower tail $\P^*\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for every $\kappa<\nu^\sharp(\ell)$, every level, every bounded open convex $S\ni0$; $c$ does not depend on $S$ | [proved] |
| P2a | $q^\sharp(x)=\sup_{\lvert y\rvert\le 1}\lvert q(x+y)\rvert\in L^1$ implies (CM) for $q*W$ | [proved] |
| P2b | spectral density in the Wiener amalgam $W(L^\infty,\ell^1)$ implies (CM); in particular $p\le C(1+\lvert\lambda\rvert)^{-m-\eta}$, or $p$ bounded with compact support | [proved] |
| P2c | (CM) implies $\rho\ll d\lambda$ with density $\le C_{CM}$ (up to a $2\pi$ factor) | [proved] |
| P2d | a bounded spectral density with $(\rho1)$ does not imply (CM) | [proved] |
| P2 | P2a–P2d are restriction estimates of a known kind (Lakshmi Priya, Lemma 5.1; Hegde, arXiv:2612.12353, Lemma 4.1); not found in print in this form, no novelty claimed for them | (literature, §1, §6) |
| V1 | Theorem 1 + P2a reprove the lower-tail inequality of item (1) completely (every $S$, $c=c(\varepsilon,q)$, $R_0=R_0(\varepsilon,q,S)$, prefactor 1 instead of 2); under weaker hypotheses only in the form "every $\kappa<\nu(\ell)\in[0,\infty]$" (F3) | [proved] |
| V11 | Same for item (11) at every level $\ell$ (same $\nu(\ell)$); not the other parts of (11) ($0<\nu(\ell)<\infty$, sharpness, optimality for Bargmann–Fock, McAuley's identification) | [proved] |
| LK | Lemma K: $\sum_j\sup_{C_j}\lvert P\rvert^2\le K\|P\|_B^2$ for Kostlan polynomials on separated cells of size $n^{-1/2}$, $K$ independent of $n$ (Fock-space mean value). A standard mean-value inequality (Gayet–Welschinger; Welschinger's survey, Prop. 2.8); proof given for completeness, not claimed as new | [proved] |
| N1 | Lemma K's scaling checked for $m=1$ on $(x_0^2+x_1^2)^{n/2}$ up to $n=1024$ (`code_A/lemmaK_check.py`) | [numerical] |
| T3 | **Theorem 3**: Kostlan on $\mathbb S^m$, every $m\ge1$, every level $\ell$, every open $U$: $\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)n^{m/2}\}\le e^{-c\operatorname{vol}(U)n^{m/2}}$, $\kappa<\nu_{BF}(\ell)$ | [proved] |
| V8 | Theorem 3 reproves the lower-tail inequality of item (8) completely, every $m\ge1$; not its optimality statements, not item (10) | [proved] |
| R7.3 | Trigonometric ensembles (item (13)) by the same route | [heuristic] (sketch only; item (13) is recorded independently) |
| L7.4a | Nodal domains versus nodal components: a.s. $N(F;B(R))\le\mathcal N(F;R)\le N(F;B(R+1))$ for regular $C^1$ fields (Lemma 7.4a) | [proved] |
| R7.4 | BMW19's band-limited limit fields, $\alpha<1$, $d\ge2$: lower tail at volume speed, every level, for nodal components; for nodal domains, BMW19's (1.11) in exponential form | [proved] |
| R7.5 | BMW19's band-limited ensembles $\Phi_T$ on compact manifolds, $\alpha<1$: lower tail at speed $T^d$ | [conditional] on a Plancherel–Pólya inequality for spectral subspaces and a uniform $C^1$ local Weyl law |
| L8 | Cameron–Martin shift inequality; spectral-bump shifts (Lemmas 8.1, 8.2) | [proved] |
| L8.3 | Kac–Rice upper bound for the number of components via $x_e$-extremal points, $C^2$ paths (Lemma 8.3: Sard for the Gauss map + Fatou form of Kac–Rice) | [proved] |
| T4a | **Theorem 4(a)**: $\rho(B_r(0))/(r^m\log\frac1r)\to\infty$ $\Rightarrow$ $\P\{N_S(R;F)=0\}\ge e^{-o(R^m)}$; reproduces item (11)'s sharpness bounds | [proved] |
| T4b | **Theorem 4(b)**: $m\ge2$, $C^2$ paths, no bounded density on some bounded open set $\Rightarrow$ $\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}=e^{-o(R^m)}$ for every $\varepsilon>0$. Special cases with rates: Hegde's Theorem 1.3 ($s$-Ahlfors-regular spectra, $s<m$, $e^{-R^{s+o(1)}}$, via critical-point holes) and Lakshmi Priya's Theorem 1.8 ($m=2$, random-wave class); new only in this generality | [proved] (v1: conditional on (KR); now via Lemma 8.3) |
| T4c | **Theorem 4(c)**: the $m=1$ analogue, with the threshold $\lvert\lambda_\infty\rvert/\pi$ | [heuristic] |
| MRW | Monochromatic random wave on $\R^d$, $d\ge2$: lower tail $\ge\frac14e^{-C_\varepsilon R^{d-1}}$ (for $d=2$ weaker than Lakshmi Priya's Theorem 1.8; Hegde's Theorem 1.3 gives $\P\{N_S=0\}\ge e^{-CR^{d-1}\log R}$ in every $d$; no novelty claimed) | [proved] (v1: conditional on (KR)) |
| LIT | Literature (§6.3): the lower-deviation step is KNOWN for eigenfunction ensembles (NS09, Rozenshein, Lakshmi Priya), the volume-speed lower tail is KNOWN for $m=1$ (BDFZ20 Prop. 1.3), Lemma K is a standard mean-value inequality, (CM)-type restriction estimates are KNOWN (Lakshmi Priya Lemma 5.1, Hegde Lemma 4.1), an argument of the same architecture is KNOWN for critical-point holes (Hegde Theorem 1.1); the use of the step without exceptional set for nodal counts of fields that are not eigenfunction fields, $m\ge2$, is NEW AS FAR AS WE CAN TELL, as a routine adaptation with no new method | (search record, §6) |

## 0. Reading record

Read in the repository: `targets/ROLES.md`; the N095 sheet (statement, items (1)–(14), the credit paragraph); `STATE.md`
(entries for items (8), (11), (12), (13) and this target); `targets/trig-lower-tail/blind_reconstruction_A.md` (allowed;
its Lemmas were *not* relied on: every lemma used below is proved here); `targets/rm-lower-tail/constructor_A.md` (item (11));
`targets/kostlan-lower-tail/constructor_A.md` §5–§12 (item (8)). Not opened: every in-flight folder and planning note listed
in the task, and `targets/trig-lower-tail/AUDIT.md`.
For version 2: read `targets/ns09-lower-tail/audit_hostile_A.md` in full, and §4 Remark (4) of
`targets/trig-lower-tail/blind_reconstruction_A.md` again (for R11). Not opened: `blind_statements_A.md`,
`blind_reconstruction_A.md` and `code_blind_A/` of this target (the blind reconstruction of this target was still running at
08:59 PT; at 09:1x PT the coordinator relayed two credit points from its literature check, and the blind files were still not
opened). For C1 and C2, read in `/tmp/ns09v2/` (arXiv sources, compiled to confirm numbering): Hegde arXiv:2612.12353 (Theorems
1.1, 1.3, 1.4, Corollaries 3.4, 3.8, Proposition 3.5, Lemma 4.1, Theorem 5.1 and the proof of Theorem 1.1) and Lakshmi Priya
arXiv:2012.10302 (Notation before Theorem 1.6, Theorems 1.6, 1.8, Lemma 5.1).

Read in `/tmp/ns09lit/` (arXiv sources; numbering below is that of the arXiv versions, checked by compiling where stated):
NS09 = Nazarov–Sodin arXiv:0706.2409v1 (Amer. J. Math. 131 (2009) 1337–1357; compiled: Claims 2.2–2.4, 2.11, Lemma 4.1,
Claim 4.2, Corollary 4.3); NS16 = arXiv:1507.02017; Rozenshein arXiv:1604.00638; Lakshmi Priya arXiv:2012.10302 (only v1 exists
on arXiv); Rivera–Vanneuville arXiv:1711.05009; Beliaev–Muirhead–Rivera arXiv:1811.08169; Beliaev–Muirhead–Wigman
arXiv:1901.09000; McAuley arXiv:2601.04002 (v2); Wigman's survey arXiv:2206.10020 (v3); Basu–Dembo–Feldheim–Zeitouni
arXiv:1709.06760 (compiled: Theorem 1.1, Proposition 1.3, Theorem 1.4); Sodin, *Lectures on random nodal portraits* (PDF from the
author's web page, 40 pages; Theorem 6, Lemma 15, Lemma 19, Question 7). Search logs are in §6.

## 1. Setting and notation

$F$ is a centred stationary Gaussian field on $\R^m$, $m\ge1$, with continuous sample paths, covariance
$K(x)=\E F(x)F(0)=\int e^{i\lambda\cdot x}\,d\rho(\lambda)$ and spectral measure $\rho$ (finite, symmetric). Its Cameron–Martin
space (= reproducing kernel Hilbert space of $K$) is
$$H=\Bigl\{h_g(x)=\int e^{i\lambda\cdot x}g(\lambda)\,d\rho(\lambda):\ g\in L^2(\rho),\ g(-\lambda)=\overline{g(\lambda)}\Bigr\},\qquad
\|h_g\|_H=\|g\|_{L^2(\rho)}$$
(standard: the map $g\mapsto h_g$ is the isometry of the closed span of $\{e^{-i\lambda\cdot y}\}_y$, which is all of
$L^2_{\rm herm}(\rho)$, onto the RKHS; see Aronszajn 1950 and Bogachev, *Gaussian Measures*, 1998, Ch. 2–3). For $F=q*W$
($W$ white noise on $\R^m$, $q\in L^2$) one has equivalently $H=\{q*\Phi:\Phi\in L^2(\R^m)\}$, $\|q*\Phi\|_H=\min\|\Phi'\|_2$ over
$\Phi'$ with $q*\Phi'=q*\Phi$.

Hypotheses used (not all at once):

* $(\rho1)$ $\int\lvert\lambda\rvert^4d\rho<\infty$ (NS16); $(\rho1')$ $\int\lvert\lambda\rvert^{2+2\alpha}d\rho<\infty$ for some
  $\alpha\in(\frac m{m+1},1]$ (weaker than $(\rho1)$);
* $(\rho3)$ $\rho$ is not supported on a linear hyperplane; $(\rho2)$, $(\rho4)$ as in NS16 (only quoted);
* **(CM)** there is $C_{CM}<\infty$ with
  $$\sum_{k\in\Z^m}\ \sup_{x\in k+[0,1]^m}\lvert h(x)\rvert^2\ \le\ C_{CM}\,\|h\|_H^2\qquad(h\in H).$$
  Restriction estimates of this kind are not new. Lakshmi Priya (arXiv:2012.10302, Lemma 5.1) bounds $\|h\|^2_{L^2(B(T))}$ by
  $CT^2\omega(1/T)\|h\|_H^2$ for large $T$ and spectral probability measures $\rho$ on the unit circle ($m=2$), $\omega$ the modulus of continuity
  of the distribution function of $\rho$ in the angle (her $\omega_\nu$; the source omits the square on the left). Hegde
  (arXiv:2612.12353, Lemma 4.1) bounds
  $\sum_{1\le\lvert\alpha\rvert\le k+1}\int_{B_{2R}}\lvert D^\alpha h\rvert^2$, $k=\lfloor m/2\rfloor+1$, by $C_0R^m\,m_R\,\|h\|_H^2$, where $m_R$ is
  the largest mass of a ball of radius $1/R$ for the weighted spectral measure $\lvert\lambda\rvert^2(1+\lvert\lambda\rvert^2)^k\rho(d\lambda)$; with
  an interior Sobolev inequality (his Lemma 3.7 and Corollary 3.8) this controls $\sum_j\sup_{D_j}\lvert\nabla h\rvert^2$ over disjoint balls $D_j$ of
  fixed radius in $B_R$ (proof of his Theorem 1.1), the gradient analogue of (CM). Both were checked against the sources in /tmp.

For a bounded open set $U$ and $g\in C(\bar U')$, $U'\supset\bar U$ (or $g\in C(\R^m)$), $N(g;U)$ is the number of connected
components of $Z(g)=\{g=0\}$ that are contained in $U$. (Whether $Z(g)$ is taken in $\R^m$ or in a compact $D\supset U$
does not matter: a component $C$ of $Z(g)\cap D$ with $C\subset U$ has, by the Šura-Bura lemma, a clopen neighbourhood in
$Z(g)\cap D$ inside $U$; since the open set $U$ lies in $\operatorname{int}D$, that neighbourhood is then clopen in $Z(g)$, so $C$
is a component of $Z(g)$.)
$\Lambda_t=(-\frac t2,\frac t2)^m$. $S$ is a bounded open convex set with $B(0,r_S)\subset S$; $N_S(R;g)=N(g;RS)$.
Superadditivity: if $U_1,\dots,U_n\subset U$ are disjoint open sets then $N(g;U)\ge\sum_iN(g;U_i)$ (components contained in
different $U_i$ are different).

## 2. Deterministic lemmas: the witness count

**Definition 2.1.** Let $U$ be a bounded open set, $g\in C(\bar U)$, $\mu>0$. A *$\mu$-witness* for $g$ in $U$ is a connected
open set $V$ with $\bar V\subset U$ such that

* (w1) $\lvert g\rvert>\mu$ on $\partial V$;
* (w2) there are $x_+,x_-\in V$ with $g(x_+)>\mu$ and $g(x_-)<-\mu$.

$S^\mu_U(g)$ is the largest $n$ for which there are $n$ pairwise disjoint $\mu$-witnesses for $g$ in $U$ ($0$ if none).

**Lemma 2.2 (finiteness, monotonicity, persistence).** [proved]
(i) $S^\mu_U(g)<\infty$; $S^{\mu'}_U(g)\ge S^\mu_U(g)$ for $\mu'<\mu$.
(ii) If $h\in C(\bar U)$ and $\sup_{\bar U}\lvert h\rvert\le\mu$, then $N(g+h;U)\ge S^\mu_U(g)$. In particular $S^\mu_U(g)\le N(g;U)$.

*Proof.* (ii) Let $V$ be a $\mu$-witness. On $\partial V$, $\lvert g+h\rvert\ge\lvert g\rvert-\mu>0$ by (w1). By (w2),
$(g+h)(x_+)>0>(g+h)(x_-)$; $V$ is open and connected, hence path connected, so $g+h$ vanishes somewhere in $V$. Let $C$ be the
component of $Z(g+h)$ through such a zero. $C$ is connected, meets $V$ and misses $\partial V$, so $C\subset V$ (otherwise $V$
and $\R^m\setminus\bar V$ would disconnect $C$). Thus each witness contains a whole component of $Z(g+h)$, contained in
$V\subset U$; disjoint witnesses give different components. Taking $h=0$ gives $S^\mu_U(g)\le N(g;U)$.
(i) Monotonicity is clear from the definition. Finiteness: let $\omega$ be a modulus of continuity of $g$ on $\bar U$ and
$\delta>0$ with $\omega(\delta)\le\mu$. By (w2) and connectedness every witness $V$ contains a zero $x_V$ of $g$. If
$B(x_V,\delta)\not\subset V$, some $y\in\partial V$ has $\lvert y-x_V\rvert<\delta$, so $\lvert g(y)\rvert\le\omega(\delta)\le\mu$,
contradicting (w1). So disjoint witnesses contain disjoint balls of radius $\delta$, and there are at most
$\operatorname{vol}(U)/(\omega_m\delta^m)$ of them. $\square$

No smoothness and no non-degeneracy of $g$ is needed for persistence; this is what removes the exceptional set of NS09 (see §6).

**Lemma 2.3 (lower semicontinuity).** [proved] $g\mapsto S^\mu_U(g)$ is lower semicontinuous on $C(\bar U)$ with the sup norm;
so is $g\mapsto\min(S^\mu_U(g),M)$, and finite sums of such functions over disjoint $U_j$. In particular these maps are Borel.

*Proof.* For a fixed family $V_1,\dots,V_n$ of disjoint connected open sets with closures in $U$, the set of $g$ for which every
$V_i$ is a $\mu$-witness is open: (w1) says $\min_{\partial V_i}\lvert g\rvert>\mu$ ($\partial V_i$ is compact and non-empty), and
(w2) is an open condition at finitely many points. $\{S^\mu_U\ge n\}$ is the union of these open sets over all families. $\square$

**Lemma 2.4 (recovery).** [proved] Let $U$ be bounded open and $g\in C^1$ on a neighbourhood of $\bar U$. Let
$C_1,\dots,C_n$ be distinct components of $Z(g)$ contained in $U$ with $\nabla g\ne0$ on $C_1\cup\dots\cup C_n$. Then there is
$\mu_0>0$ with $S^\mu_U(g)\ge n$ for $0<\mu<\mu_0$. Consequently, if $\nabla g\ne0$ on $Z(g)\cap U$, then
$S^\mu_U(g)\uparrow N(g;U)$ as $\mu\downarrow0$ (including the value $+\infty$).

*Proof.* Each $C_i$ is compact (closed, inside the bounded $U$). Near each point of $C_i$, $Z(g)$ is a connected $C^1$ graph,
hence contained in $C_i$; by compactness there is $d>0$ such that the closed $d$-neighbourhoods $C_{i,d}$ are contained in $U$,
pairwise disjoint, satisfy $Z(g)\cap C_{i,d}=C_i$, and $\nabla g\ne0$ on $C_{i,d}$. (If $x_k\in Z(g)\setminus C_i$ with
$\operatorname{dist}(x_k,C_i)\to0$, a subsequence converges to $x\in C_i$, and near $x$ the zero set lies in $C_i$, a
contradiction.) Put $2\mu_0=\min_i\min\{\lvert g(y)\rvert:\operatorname{dist}(y,C_i)=d\}>0$ and let $V_i$ be the component
containing $C_i$ of the open set $\{y:\operatorname{dist}(y,C_i)<d,\ \lvert g(y)\rvert<2\mu_0\}$. Boundary points of $V_i$ either
have distance $d$ from $C_i$ (then $\lvert g\rvert\ge2\mu_0$) or satisfy $\lvert g\rvert=2\mu_0$; so (w1) holds for every
$\mu<2\mu_0$. The maximum of $g$ over the compact $\bar V_i$ is attained at some $z$; $z\notin V_i$ because $\nabla g(z)\ne0$
there would contradict an interior maximum; so $z\in\partial V_i$ and $g(z)\ge0$ (as $g=0$ on $C_i\subset V_i$), whence
$g(z)\ge2\mu_0$ and $\sup_{V_i}g=\max_{\bar V_i}g\ge2\mu_0>\mu$. Likewise $\inf_{V_i}g\le-2\mu_0<-\mu$: (w2) holds. The $V_i$ are
disjoint with closures in $C_{i,d}\subset U$. With Lemma 2.2, $S^\mu_U(g)\le N(g;U)$ and monotonicity give the last claim. $\square$

## 3. Probabilistic lemmas

**Lemma 3.1 (regularity at a fixed level).** [proved] Assume $(\rho1')$ and $(\rho3)$. Then $F$ has a $C^1$ version whose
gradient is locally $\beta$-Hölder for every $\beta<\alpha$, and for every fixed $\ell\in\R$, almost surely there is no
$x\in\R^m$ with $F(x)=\ell$ and $\nabla F(x)=0$.

*Proof.* *The $C^1$ version.* Write $F(x)=\int e^{i\lambda\cdot x}dZ(\lambda)$ with $Z$ the Hermitian Gaussian random measure with
control measure $\rho$, and let $D_jF(x)=\int i\lambda_je^{i\lambda\cdot x}dZ(\lambda)$ (in $L^2(\P)$, as $\int\lambda_j^2d\rho<\infty$); it is
the mean-square derivative $\partial_jF$. Then $\E\lvert D_jF(x)-D_jF(y)\rvert^2=2\int\lambda_j^2(1-\cos\lambda\cdot(x-y))\,d\rho\le
C\lvert x-y\rvert^{2\alpha}\int\lvert\lambda\rvert^{2+2\alpha}d\rho$ (use $1-\cos t\le2\lvert t\rvert^{2\alpha}$), so Gaussian moments
and Kolmogorov–Chentsov give versions of $D_1F,\dots,D_mF$ that are locally $\beta$-Hölder for every $\beta<\alpha$. For fixed
$x,y$, $F(y)-F(x)=\int_0^1DF(x+t(y-x))\cdot(y-x)\,dt$ a.s. (mean-square calculus; the pathwise Riemann sums of the continuous
version converge pathwise and in $L^2(\P)$). As $F$ has continuous paths, a.s. this identity holds for all rational $x,y$, hence
for all $x,y$ by continuity of both sides; so a.s. $F\in C^1$ with $\nabla F=DF$ locally $\beta$-Hölder. (NS16 §1.1.1 and
Appendix A state the case $(\rho1)$, "$F\in C^{2-}$".) *Bulinskaya.* Fix $\beta\in(\frac m{m+1},\alpha)$. $G=(F-\ell,\nabla F)$ is locally
$\beta$-Hölder. $G(x)$ is Gaussian with $F(x)$ independent of $\nabla F(x)$ ($\E F(x)\partial_jF(x)=-\partial_jK(0)=0$ since
$K$ is even), $\operatorname{Var}F(x)=\rho(\R^m)>0$ and $\operatorname{Cov}\nabla F(x)=\int\lambda\lambda^{\mathsf T}d\rho$
positive definite by $(\rho3)$; so $G(x)$ has a density bounded by some $p_*$, uniformly in $x$. Fix a unit cube $D$ and
$L<\infty$; split $D$ into $\delta^{-m}$ cubes of side $\delta$ with centres $x_i$. On the event that the Hölder constant of $G$
on $D$ is at most $L$, a zero of $G$ in the $i$-th cube forces $\lvert G(x_i)\rvert\le L(\sqrt m\delta)^\beta$, which has
probability at most $C p_*L^{m+1}\delta^{\beta(m+1)}$. Summing, the probability of a zero in $D$ together with Hölder constant
$\le L$ is $\le Cp_*L^{m+1}\delta^{\beta(m+1)-m}\to0$ ($\delta\to0$). Let $L\to\infty$ and take a countable union of cubes. $\square$

**Lemma 3.2 (measurability).** [proved] Under $(\rho1')$, $(\rho3)$, for every bounded open $U$ and $\ell$,
$N(F-\ell;U)=\lim_{\mu\downarrow0}S^\mu_U(F-\ell)$ almost surely; each $S^\mu_U(F-\ell)$ is a random variable (Lemma 2.3), so
$N(F-\ell;U)$ is measurable for the completed σ-field. Without $(\rho1')$, $(\rho3)$ we use outer probability $\P^*$.

*Proof.* Lemmas 3.1 and 2.4. $\square$

**Lemma 3.3 (Gaussian isoperimetry in the Cameron–Martin space).** [proved; standard results cited] Let $D$ be a closed cube,
$X=C(D)$ (separable Banach), $\gamma$ the law of $F|_D$. Then $\gamma$ is a centred Gaussian Radon measure, its Cameron–Martin
space is $H_D=\{h|_D:h\in H\}$ with $\|h|_D\|_{H_D}=\min\{\|\tilde h\|_H:\tilde h|_D=h|_D\}$ (restriction of an RKHS,
Aronszajn 1950, §I.5), and for every Borel $A\subset X$ and $r\ge0$
$$\gamma_*(A+rU_{H_D})\ \ge\ \Phi\bigl(\Phi^{-1}(\gamma(A))+r\bigr),$$
$U_{H_D}$ the closed unit ball of $H_D$, $\Phi$ the standard normal distribution function (Borell, Invent. Math. 30 (1975)
207–216; Sudakov–Tsirelson, Zap. Nauchn. Sem. LOMI 41 (1974) 14–24; in this form Bogachev 1998, Theorem 4.3.3, as quoted in
Lakshmi Priya arXiv:2012.10302, §3, subsection "Isoperimetric inequality and the concentration result" (her numbering of that
Result was not checked), whose appendix also identifies the Cameron–Martin space of a
stationary process on a square). In particular, if $\gamma(A)\ge p_0$ and $r\ge a_0:=-\Phi^{-1}(p_0)$, then
$1-\gamma_*(A+rU_{H_D})\le\bar\Phi(r-a_0)\le\frac12e^{-(r-a_0)^2/2}$.

**Lemma 3.4 (the constants).** [proved; the last sentence cites NS16] Put
$\nu(\ell)=\sup_{t>0}t^{-m}\E N(F-\ell;\Lambda_t)$ and $\nu^\sharp(\ell)=\sup_{t>0,\mu>0}t^{-m}\E S^\mu_{\Lambda_t}(F-\ell)$, both in
$[0,\infty]$ ($\E$ is an outer expectation in the definition of $\nu(\ell)$ when $N(F-\ell;\Lambda_t)$ is not known to be measurable,
i.e. without $(\rho1')$, $(\rho3)$; Theorem 1 itself is stated through $\nu^\sharp$, which needs no such convention). (i) $\nu(\ell)=\lim_{t\to\infty}t^{-m}\E N(F-\ell;\Lambda_t)$, and the same for $\E S^\mu_{\Lambda_t}$ at fixed $\mu$.
(ii) $\nu^\sharp(\ell)\le\nu(\ell)$, with equality under $(\rho1')$, $(\rho3)$. (iii) Under $(\rho1)$–$(\rho3)$, $\nu(0)$ is the
Nazarov–Sodin constant of $F$.

*Proof.* (i) For $t'\ge t$, $\Lambda_{t'}$ contains $\lfloor t'/t\rfloor^m$ disjoint translates of $\Lambda_t$; superadditivity
(also for $S^\mu$: witnesses in disjoint subcubes are witnesses in the big cube) and stationarity give
$\E N(F-\ell;\Lambda_{t'})\ge\lfloor t'/t\rfloor^m\E N(F-\ell;\Lambda_t)$, so $\liminf_{t'}\ge$ every $t^{-m}\E N(\Lambda_t)$, i.e.
$\liminf\ge\sup\ge\limsup$. (ii) $S^\mu\le N$; equality by Lemma 3.2 and monotone convergence in $\mu$. (iii) NS16's Theorem 1
holds for every bounded open convex $S\ni0$, in particular for the cube $S=\Lambda_1$, and its $L^1$ convergence gives
$t^{-m}\E N(F;\Lambda_t)\to\nu_{NS}$; with (i), $\nu(0)=\nu_{NS}$. (Item (11) records the same identification.) $\square$

## 4. Theorem 1 (the criterion)

**Theorem 1.** [proved] Let $F$ be a centred stationary Gaussian field on $\R^m$, $m\ge1$, with continuous paths, satisfying
(CM). Fix $\ell\in\R$ and a bounded open convex $S\ni0$. For every real $\kappa<\nu^\sharp(\ell)$ there are
$c=c(\kappa,\ell,F)>0$, not depending on $S$, and $R_0=R_0(\kappa,\ell,F,S)<\infty$ with
$$\P^*\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}\qquad(R\ge R_0).$$
If moreover $(\rho1')$ and $(\rho3)$ hold, the event is measurable and $\nu^\sharp(\ell)=\nu(\ell)$; so for every $\varepsilon>0$
(and $\nu(\ell)<\infty$), $\P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for
$R\ge R_0(\varepsilon,\ell,F,S)$, with $c=c(\varepsilon,\ell,F)$; if $\nu(\ell)=\infty$ the bound holds for every $\kappa$. Under
$(\rho1)$–$(\rho3)$ and $\ell=0$, $\nu(0)=\nu_{NS}$.

The proof uses no mixing, no finite-range approximation, no rate of decay of correlations, no law of large numbers, no ergodicity
and no positivity of $\nu$. But (CM) implies a bounded spectral density (Proposition 2(c)), hence $K\in L^2(\R^m)$ by Plancherel:
the criterion does force an averaged form of decay of correlations, and the statement does not cover non-decaying correlations.
A law of large numbers is needed only to say that $\nu(\ell)$ is the typical value; positivity only to make the statement non-void.

*Proof.* If $\kappa\le0$ the event is empty. Let $0<\kappa<\nu^\sharp(\ell)$, $g=F-\ell$.

*Step 1 (one cube).* Pick $\eta>0$, $T>0$, $\mu_1>0$ with $T^{-m}\E S^{\mu_1}_{\Lambda_T}(g)>\kappa+2\eta$. Replacing $T$ by
$kT$ (superadditivity, Lemma 3.4(i)) we may take $T\ge1$. By monotone convergence choose $M\in\N$ with
$T^{-m}\E\min(S^{\mu}_{\Lambda_T}(g),M)>\kappa+\eta$, where $\mu=\mu_1$.
(When $(\rho1')$, $(\rho3)$ hold and one starts from $\nu(\ell)$, use Lemma 3.4(ii) to find $T,\mu_1$.)

*Step 2 (tiles and the good set).* Let $Q_j=Tj+(0,T)^m$, $j\in\Z^m$, and $J=J_R=\{j:\bar Q_j\subset RS\}$, $n=\lvert J\rvert$.
Since $(1-\theta)RS+\theta RB(0,r_S)\subset RS$ by convexity, every point $y$ of $(1-\theta)RS$, $\theta=2\sqrt mT/(Rr_S)$,
satisfies $B(y,2\sqrt mT)\subset RS$, so every closed tile containing $y$ lies in $RS$ and is in $J$:
$(1-\theta)^m\operatorname{vol}(RS)\le nT^m\le\operatorname{vol}(RS)$.
Let $D\supset\overline{RS}$ be a closed cube and, for $f\in C(D)$,
$\Sigma(f)=\sum_{j\in J}\min(S^\mu_{Q_j}(f-\ell),M)$; $\Sigma$ is lower semicontinuous (Lemma 2.3) and integer valued, so
$A=\{f\in C(D):\Sigma(f)\ge a\}$, $a=n(\kappa+\frac\eta2)T^m$, is open. By stationarity $\E\Sigma(F)\ge n(\kappa+\eta)T^m$, and
$\Sigma\le nM$; hence (reverse Markov) $\E\Sigma\le a+nM\,\P(\Sigma\ge a)$ gives
$$\P(F|_D\in A)\ \ge\ p_0:=\frac{\eta T^m}{2M}.$$

*Step 3 (persistence on most tiles).* Let $f\in A$ and $h\in H_D$ with $\|h\|_{H_D}\le r$; let $\tilde h\in H$ be the minimal
extension. Every closed unit cube meets at most $3^m$ of the closed tiles $\bar Q_j$ ($T\ge1$), so by (CM)
$\sum_j\sup_{\bar Q_j}\lvert h\rvert^2\le3^mC_{CM}\|\tilde h\|_H^2\le3^mC_{CM}r^2$, and the set $B$ of tiles with
$\sup_{\bar Q_j}\lvert h\rvert>\mu$ has $\lvert B\rvert\le3^mC_{CM}r^2/\mu^2$. By superadditivity and Lemma 2.2(ii),
$$N_S(R;f+h-\ell)\ \ge\sum_{j\in J\setminus B}N(f+h-\ell;Q_j)\ \ge\sum_{j\in J\setminus B}S^\mu_{Q_j}(f-\ell)\ \ge\ a-M\lvert B\rvert .$$
Take $r^2=s^2n$ with $s^2=\eta T^m\mu^2/(4\cdot3^mC_{CM}M)$. Then $M\lvert B\rvert\le n\eta T^m/4$ and
$N_S(R;f+h-\ell)\ge n(\kappa+\frac\eta4)T^m\ge(\kappa+\frac\eta4)(1-\theta)^m\operatorname{vol}(RS)\ge\kappa\operatorname{vol}(RS)$
once $R$ is so large that $(1-\theta)^m\ge\kappa/(\kappa+\frac\eta4)$.

*Step 4 (isoperimetry).* By Step 3 the event $\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}$ is contained in
$\{F|_D\notin A+rU_{H_D}\}$. By Lemma 3.3, its outer probability is at most $\frac12e^{-(r-a_0)^2/2}$ with
$a_0=-\Phi^{-1}(p_0)$. For $R$ large, $r\ge2a_0$ and $(1-\theta)^m\ge\frac12$, so
$(r-a_0)^2/2\ge r^2/8=s^2n/8\ge s^2\operatorname{vol}(RS)/(16T^m)$. Hence the claim with
$$c=\frac{s^2}{16T^m}=\frac{\eta\mu^2}{64\cdot3^mC_{CM}M},$$
which depends on $\kappa,\ell,F$ only (through $\eta,T,\mu,M$), not on $S$; $R_0$ depends on $S$ through $r_S$ and
$\operatorname{vol}(S)$. Measurability and $\nu^\sharp=\nu$ under $(\rho1')$, $(\rho3)$: Lemmas 3.2 and 3.4. $\square$

**Remarks.** (a) The proof is the lower-deviation step of NS09 (§4 there, see §6) with three changes: the exceptional set of
"unstable" functions and the uniform lower continuity lemma (NS09 Lemma 4.1) are replaced by the witness count, which is
persistent by definition (Lemma 2.2) and needs no non-degeneracy; the median is replaced by a set $A$ of probability bounded
below obtained from the mean by reverse Markov; the mean-value inequality for spherical harmonics (NS09 Claim 2.2) is
replaced by (CM). [proved]
(b) The proof gives a scale-dependent version: if on a family of $n$ tiles of a domain $\Omega$ one has
$\sum_j\sup_{\bar Q_j}\lvert h\rvert^2\le C(\Omega)\|h\|_H^2$, run Step 3 with $r^2=s^2n/C(\Omega)$, $s^2=\eta T^m\mu^2/(4M)$: then
$M\lvert B\rvert\le n\eta T^m/4$ and Step 4 gives the exponent $r^2/8=s^2n/(8C(\Omega))$, i.e. the bound
$e^{-c\,\#\{\text{tiles}\}/C(\Omega)}$, **provided** the per-tile mean bound of Step 1, and hence $p_0$, is uniform over the tiles
(automatic here by stationarity; it has to be checked separately in any non-stationary or scale-dependent application). For
spherical harmonics of degree $n$ on $\mathbb S^2$ with tiles of size $1/n$, NS09 Claim 2.2 gives $C\asymp n$ (with the
normalisation $\E\xi_k^2=1/(2n+1)$), so the speed is $n^2/n=n=\dim$, NS09's speed; for monochromatic waves on balls $B(R)$,
Lakshmi Priya's relation $\|h\|^2_{L^2(B(R))}\le CR\|h\|_H^2$ (her Lemma 5.1 for a bounded density on the circle, where
$\omega(1/R)\lesssim1/R$, §1) gives the speed $R^2/R=R$, hers. So for eigenfunction ensembles the
lower-tail speeds of NS09, Rozenshein and Lakshmi Priya are exactly what this scheme yields. [proved for the abstract
statement; the two eigenfunction instances are consistency checks, not re-proofs, since the mean bounds per tile for those
ensembles are not redone here]
(c) Constant 1 in front of the exponential (items (1), (11) have 2). [proved]

## 5. Proposition 2 (sufficient and necessary conditions for (CM)) and the verdicts on items (1) and (11)

For a function $q$ and $c>0$ put $q^\sharp_c(x)=\sup_{\lvert y\rvert\le c}\lvert q(x+y)\rvert$. If $q^\sharp_1\in L^1$ then
$q^\sharp_c\in L^1$ for every $c$ (cover $B(0,c)$ by $N(c)$ unit balls $B(z_i,1)$; $q^\sharp_c(x)\le\sum_iq^\sharp_1(x+z_i)$), $q$ is
locally bounded, and $q\in L^1\cap L^\infty\subset L^2$.

**Proposition 2.** (Restriction estimates of a known kind, compare Lakshmi Priya's Lemma 5.1 and Hegde's Lemma 4.1 quoted in §1,
and the Plancherel–Pólya inequality; the statements (a)–(d) were not found in print in this form, but no novelty is claimed for
them as a method.)
(a) [proved] If $F=q*W$ with $q$ continuous and $q^\sharp_1\in L^1(\R^m)$, then (CM) holds with
$C_{CM}\le\|q\|_1\|q^\sharp_{2\sqrt m}\|_1$. (Continuity, true under (W1$_m$), makes $q^\sharp$ measurable and $h=q*\Phi$ defined
everywhere; for discontinuous $q$ one would use essential suprema.)
(b) [proved] If $\rho=p\,d\lambda$ with $\|p\|_W:=\sum_{j\in\Z^m}\operatorname{ess\,sup}_{j+[0,1)^m}p<\infty$ (Wiener amalgam
$W(L^\infty,\ell^1)$), then (CM) holds with $C_{CM}\le C_m\|p\|_W$. In particular (CM) holds if $p(\lambda)\le C(1+\lvert\lambda\rvert)^{-m-\eta}$
for some $\eta>0$, or if $p$ is bounded with compact support.
(c) [proved] Conversely, (CM) implies $\rho=p\,d\lambda$ with $p\le(2\pi)^{-m}C_{CM}$ a.e.
(d) [proved] There is $\rho=p\,d\lambda$ with $0\le p\le1$, $\int\lvert\lambda\rvert^Nd\rho<\infty$ for every $N$, and $(\rho3)$, for
which (CM) fails. So (CM) lies between the amalgam condition and "bounded spectral density", and is strictly stronger than the
latter; whether it is strictly weaker than the amalgam condition is not shown here (nor whether the lower tail at volume speed
holds for the $\rho$ of (d)).

*Proof.* (a) For $h=q*\Phi$, Cauchy–Schwarz gives $\lvert h(x)\rvert^2\le\|q\|_1\int\lvert q(x-y)\rvert\lvert\Phi(y)\rvert^2dy$.
For $x\in\bar Q_k=k+[0,1]^m$, $\lvert q(x-y)\rvert\le q^\sharp_{\sqrt m}(k-y)$, and for $z\in(k-y)+[0,1]^m$,
$q^\sharp_{\sqrt m}(k-y)\le q^\sharp_{2\sqrt m}(z)$; the unit cubes $(k-y)+[0,1)^m$ are disjoint, so
$\sum_kq^\sharp_{\sqrt m}(k-y)\le\|q^\sharp_{2\sqrt m}\|_1$. Hence
$\sum_k\sup_{\bar Q_k}\lvert h\rvert^2\le\|q\|_1\|q^\sharp_{2\sqrt m}\|_1\|\Phi\|_2^2$; minimise over $\Phi$.

(b) Let $h=h_g$, $P_j=j+[0,1)^m$, $h_j(x)=\int_{P_j}e^{i\lambda\cdot x}g p\,d\lambda=e^{ij\cdot x}u_j(x)$ with
$u_j(x)=\int_{[0,1)^m}e^{i\lambda\cdot x}G_j(\lambda)d\lambda$, $G_j=(gp)(\cdot+j)$. Fix a Schwartz $\varphi$ with
$\hat\varphi=1$ on $[-1,2]^m$; then $u_j=u_j*\varphi$, so as in (a) (with $\varphi$ for $q$, and $\varphi^\sharp$ rapidly decreasing)
$\sum_k\sup_{\bar Q_k}\lvert u_j\rvert^2\le C_m\|u_j\|_2^2=C_m(2\pi)^m\int_{P_j}\lvert g\rvert^2p^2\le
C_m(2\pi)^ms_j\int_{P_j}\lvert g\rvert^2p$, $s_j=\operatorname{ess\,sup}_{P_j}p$ (Plancherel–Pólya). Since
$\sup_{\bar Q_k}\lvert h\rvert\le\sum_j\sup_{\bar Q_k}\lvert h_j\rvert$, Minkowski in $\ell^2(k)$ and Cauchy–Schwarz in $j$ give
$(\sum_k\sup_{\bar Q_k}\lvert h\rvert^2)^{1/2}\le\sum_j(C's_j\int_{P_j}\lvert g\rvert^2p)^{1/2}\le(C'\|p\|_W)^{1/2}\|g\|_{L^2(\rho)}$.
The two special cases have $\|p\|_W<\infty$.

(c) $\int\lvert h\rvert^2dx\le\sum_k\sup_{\bar Q_k}\lvert h\rvert^2\le C_{CM}\|h\|_H^2$. For a bounded symmetric Borel $E$ and
$g=1_E$, $h_g$ is the Fourier transform of the finite measure $1_E\rho$ and lies in $L^2$; a finite measure with
square-integrable Fourier transform is absolutely continuous with an $L^2$ density (Plancherel for tempered distributions). So
$\rho\ll d\lambda$, $\rho=p\,d\lambda$ ($p$ symmetric), and $(2\pi)^m\int_Ep^2\le C_{CM}\int_Ep$ for all such $E$; with
$E=\{p>(2\pi)^{-m}C_{CM}\}\cap B(0,N)$ this forces $\lvert E\rvert=0$.

(d) For $k\ge1$ let $L_k=k$, $r_k=\frac1{10}L_k^{-1}2^{-k/m}$, $c_k=10k^2e_1\in\Z^m$, $E_k^+=\bigcup_{v\in\{0,\dots,L_k-1\}^m}B(c_k+v,r_k)$,
$E_k=E_k^+\cup(-E_k^+)$, $p=\sum_k1_{E_k}$ (disjoint balls, $p\le1$, $\rho(E_k)\asymp2^{-k}$, all moments finite since
$\lvert\lambda\rvert\le20k^2$ on $E_k$). For $g=1_{E_k}$: $h(x)=2\operatorname{Re}\bigl(e^{ic_k\cdot x}D_k(x)b_k(x)\bigr)$ with
$D_k(x)=\sum_ve^{iv\cdot x}$ and $b_k(x)=\int_{B(0,r_k)}e^{i\lambda\cdot x}d\lambda$. At $x\in2\pi\Z^m$ with
$\lvert x\rvert\le1/(10r_k)$, $e^{ic_k\cdot x}=1$, $D_k(x)=L_k^m$ and $\operatorname{Re}b_k(x)\ge\frac12\lvert B(0,r_k)\rvert$, so
$h(x)\ge L_k^m\lvert B(0,r_k)\rvert$. These $\asymp r_k^{-m}$ points lie in different unit cubes, so
$\sum_k\sup\lvert h\rvert^2\gtrsim r_k^{-m}L_k^{2m}r_k^{2m}=L_k^{2m}r_k^m$, while $\|h\|_H^2=\lvert E_k\rvert\asymp L_k^mr_k^m$.
The ratio $\gtrsim L_k^m\to\infty$. $\square$

### 5.1 Comparison with items (1) and (11); verdicts

Item (11) assumes (W1$_m$) $q\in C^3$, $\partial^\alpha q\in L^2$ ($\lvert\alpha\rvert\le3$); (W2$_m$)
$\lvert q(x)\rvert\le A(1+\lvert x\rvert)^{-\beta}$, $\beta>m$; (W3) $q\not\equiv0$; item (1) is the case $m=2$. Then:

* (W2$_m$) gives $q^\sharp_1(x)\le2^\beta A(1+\lvert x\rvert)^{-\beta}\in L^1$, hence (CM) by Proposition 2(a). [proved]
* (W1$_m$) gives $\int\lvert\lambda\rvert^4\lvert\hat q\rvert^2d\lambda<\infty$, i.e. $(\rho1)\Rightarrow(\rho1')$. [proved]
* (W3) and $q\in L^1$ give $\hat q$ continuous and $\not\equiv0$, so $\lvert\hat q\rvert^2>0$ on an open set: $(\rho3)$. [proved]
* $\nu(\ell)$ of item (11) is $\lim_t t^{-m}\E N(F-\ell;\Lambda_t)=\sup_t$, the same as in Lemma 3.4; item (1) uses
  $\nu=\nu_{NS}=\nu(0)$. The sets $S$ are the same (bounded open convex, $0\in S$).
* Smoothness, and what it is needed for. Theorem 1 itself needs only continuous paths and (CM), if stated with outer probability
  and $\nu^\sharp(\ell)$. $(\rho1')$ and $(\rho3)$ (via the Hölder Bulinskaya Lemma 3.1) make the count measurable and give
  $\nu^\sharp=\nu$. The identification $\nu(0)=\nu_{NS}$ and the law of large numbers of NS16 use $(\rho1)$–$(\rho3)$ (and $(\rho2)$,
  ergodicity, for the almost-sure form); $\nu(\ell)<\infty$ uses NS16's moment bound for critical points under $(\rho1)$; positivity
  uses $(\rho4)$; McAuley's almost-sure law at level $\ell$ needs the $C^5$ hypothesis recorded in item (11). None of these enters
  the tail bound itself. [proved, as a bookkeeping statement about the proofs above]

**Verdict V1/V11.** [proved] Theorem 1 with Proposition 2(a) gives, for every $q$ satisfying (W1$_m$)–(W3), every level $\ell$,
every $\varepsilon>0$ and every bounded open convex $S\ni0$:
$\P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for $R\ge R_0$, with
$c=c(\varepsilon,\ell,q)$ independent of $S$ and $R_0=R_0(\varepsilon,\ell,q,S)$, i.e. the displayed inequality of item (11) and
(at $m=2$, $\ell=0$) of item (1), with prefactor $1$ instead of $2$. So the lower-tail inequalities of (1) and (11) are
**reproved completely**, by a shorter argument (no finite-range truncation, no Hoeffding over residue classes, no Borell–TIS
count of bad tiles, no Morrey inequality, no stability lemma along gradient lines; the decay hypothesis enters only through
$q^\sharp\in L^1$).

Under weaker hypotheses the same proof gives a weaker form. Replace (W2$_m$) by $q^\sharp_1\in L^1$ (e.g.
$\lvert q(x)\rvert\le(1+\lvert x\rvert)^{-m}\log^{-2}(2+\lvert x\rvert)$, which fails (W2$_m$) for every $\beta>m$), or $q*W$ by a field
whose spectral density lies in $W(L^\infty,\ell^1)$ (e.g. the band-limited fields with $p=1_{\{\alpha\le\lvert\lambda\rvert\le1\}}$,
$\alpha<1$, whose covariance decays only like $\lvert x\rvert^{-(m+1)/2}$, which is not integrable); replace (W1$_m$) by $(\rho1')$; keep
(W3), which gives $(\rho3)$. Then $\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for every
$\kappa<\nu(\ell)\in[0,\infty]$. This does **not** give $0<\nu(\ell)<\infty$: finiteness uses NS16's moment bound for critical
points, which needs $(\rho1)$, and positivity at level $\ell$ uses NS16's argument. So under the weaker hypotheses item (11)'s
inequality "with $\nu(\ell)-\varepsilon$" is reproved only in the form "for every $\kappa<\nu(\ell)$". [proved]

Not reproved by Theorem 1: $0<\nu(\ell)<\infty$ (item (11), via NS16's Lemmas 10 and 11 at level $\ell$); the identification with
McAuley's a.s. law of large numbers; the sharpness of $\beta>m$ (but see Theorem 4(a) below, which reproduces the two persistence
bounds of item (11) by the same argument); the optimality of the speed for the Bargmann–Fock field. The $L^1$ law of large numbers of (11) does follow
from Theorem 1 once $\nu(\ell)<\infty$ is known: with $X_t=N(F-\ell;\Lambda_t)/t^m$, $\E X_t\to\nu(\ell)$ (Lemma 3.4(i)) and
$\E(X_t-\nu)^-\le\varepsilon+\nu\P\{X_t<\nu-\varepsilon\}\to0$, so $\E\lvert X_t-\nu\rvert\to0$. [proved]

## 6. Literature (task 5): is the lower-deviation half of NS09 for non-eigenfunction fields in print?

### 6.1 What NS09 actually does (read in full, §4 of arXiv v1, numbering checked by compiling)

NS09 prove two-sided concentration of $N(f_n)/n^2$ around its median $a_n$ for random spherical harmonics. The engine is
**Lemma 4.1**: for every $\varepsilon$ there are $\rho>0$ and an *exceptional set* $E\subset\mathcal H_n$ with
$\P(E)\le C(\varepsilon)e^{-c(\varepsilon)n}$ such that $N(f+g)\ge N(f)-\varepsilon n^2$ for all $f\notin E$ and
$\|g\|\le\rho$. The lower deviation is then one line: for $G=\{N<(a_n-\varepsilon)n^2\}$,
"$G_{+\rho}\subset\{N<a_nn^2\}\cup E$", so $\P(G_{+\rho})<\frac34$ and Lévy's concentration (Claim 2.11, from
Sudakov–Tsirelson and Borell) gives $\P(G)\le2e^{-c\rho^2n}$. The proof of Lemma 4.1 uses, besides the stability Claim 4.2 /
Corollary 4.3 (a general statement for $C^1$ functions on a disc): the mean-value inequality Claim 2.2 (a band-limitation
property); the length estimate Claim 2.3 (to discard components of diameter $>R/n$) and the area (Faber–Krahn) estimate Claim 2.4
(to bound the number of small components per disc), which use that $f$ is an eigenfunction; and, to show that $E$ is exponentially
rare, Claims 2.10 (concentration of the norm) and 2.12 (independence of $f$ and $\nabla f$) with a *second* application of Lévy's
concentration (§4.2, "Unstable spherical harmonics are exponentially rare"). So in NS09 the lower-deviation step is **not** free
of eigenfunction input: it goes through Lemma 4.1, i.e. through the exceptional set and the control of small components. NS09's introduction says that the tools
"may work in a more general setting of random functions of several real variables" (end of §1), without a statement.

Theorem 1 keeps Claim 2.11 (in the Cameron–Martin form), replaces Claim 2.2 by its summed form (CM), replaces Corollary 4.3 by
the persistence of witnesses (Lemma 2.2, which needs no gradient bound), and removes the exceptional set, the length estimate and
the area estimate altogether, by (i) truncating the count per tile at $M$ and (ii) taking as the "good set" the event that the
truncated witness count is large, whose probability is bounded below by reverse Markov from the mean. These two devices are
elementary; they are exactly what removes the "small components" obstacle for the lower tail. [proved, by reading and §4]

### 6.2 The record, source by source

* **NS16**, §1.6.3 (quoted verbatim in the sheet): exponential concentration could not be proved for the other ensembles; "the
  difficulty is caused by the small components, which do not exist when $f_L$ is an eigenfunction"; open even for $m=1$. No
  distinction between the tails.
* **Sodin, *Lectures on random nodal portraits*** (notes of a mini-course at the St. Petersburg Summer School in Probability and
  Statistical Physics, June 2012; PDF from the author's page): Theorem 6 is
  NS09; Lemma 15 is NS09's Lemma 4.1 ("uniform lower semi-continuity of $N(f_n)/n^2$ outside a small exceptional set"), the lower
  deviation is deduced from it exactly as in NS09; Lemma 19 is the rarity of exceptional harmonics. **Question 7**: "Is it
  possible to extend the exponential concentration result to random functions that do not solve the Helmholtz equation? This
  question is open even in the one-dimensional case, that is, for zero crossings of sufficiently smooth Gaussian stationary
  processes on $\R^1$ ... The principal obstacle are small nodal domains." No remark that the lower tail is easier.
* **Rozenshein**, arXiv:1604.00638 (arithmetic random waves on $\mathbb T^d$): NS09's scheme for eigenfunctions, with the
  isoperimetric proposition and an exceptional set ($\P(F\setminus E)\le Ce^{-c\rho^2\dim}$ in the source).
* **Lakshmi Priya**, arXiv:2012.10302 (only v1 on arXiv; published AIHP 2026, not re-checked): a common theorem for Gaussian
  fields satisfying $\Delta_{g_n}F_n+F_n=0$ (her assumption A2), via an abstract concentration lemma ("essentially the argument
  following Lemma 4.1 in [NS]") that again requires uniform lower semicontinuity off an exceptional set, Bogachev's Theorem 4.3.3,
  and a Cameron–Martin vs. $L^2(B(R))$ relation (her Lemma 5.1, $\|h\|^2_{L^2(B(T))}\le CT^2\omega_\nu(1/T)\|h\|^2_{\mathcal H}$ for large $T$, i.e.
  $\le CT\|h\|^2_{\mathcal H}$ for a bounded density on the circle; a restriction estimate of the (CM) kind). Her Theorem 1.8
  ($\P\{N_R/\pi R^2\le\kappa\}\ge e^{-C_\kappa R}$ for spectral densities $\psi>0$ on $\mathbb S^1$ with $\sqrt\psi\in C^5$) is a special
  case of Theorem 4(b) (§8). Numbering of Theorems 1.6, 1.8 and Lemma 5.1 checked by compiling the arXiv source. Her §2
  explains that the obstacle is semi-locality (nodal length bounds), which she obtains probabilistically for eigenfunctions. No
  statement for non-eigenfunction fields; no remark on the lower tail alone. Her other arXiv papers (2012.10857 overcrowding,
  2303.14808 with N. and O. Feldheim, 2303.07165 harmonic functions) are not about lower concentration of component counts in
  $m\ge2$. A thesis was not found by these searches (not checked further).
* **Rivera–Vanneuville**, arXiv:1711.05009 (RV19), Theorem 1.4: lower concentration for planar fields with
  $\lvert\kappa(x)\rvert\le Ce^{-c\lvert x\rvert^2}$ at speed $s$ (side length), and polynomial speed for power decay $\alpha>4$,
  via quasi-independence; for Kostlan polynomials the concentration "is not known (neither from below nor from above)", and they
  "hope that the proof of Theorem 1.4 can be adapted" to the lower tail. No isoperimetric argument.
* **Beliaev–Muirhead–Rivera**, arXiv:1811.08169 (BMR20), Corollary 1.6 (Euclidean: $s^{2d-\alpha+\delta}$ for power decay,
  $\exp(-\gamma s^{d\alpha/(d+\alpha)})$ for stretched-exponential decay) and the Kostlan corollary (speed $n^{d/(d+2)}$; Corollary
  2.18 of arXiv v3 per the sheet); "our proof ... essentially follows the proof of [RV19, Theorem 1.4]". The only Cameron–Martin
  remark concerns approximations of the field in the proof of their covariance formula.
* **Beliaev–Muirhead–Wigman**, arXiv:1901.09000 (BMW19): Definition of the *nodal lower concentration property*,
  $\P(\mathcal N(F;R)/\operatorname{vol}B(R)<c_{NS}-\epsilon)=o(R^{-d})$ (eq. (1.11) in the source), which "quantifies the decay of
  the lower tail"; known under covariance decay $r_F(x)\le\lvert x\rvert^{-3d-\delta}$ [RV19, BMR20]; "it is plausible that all
  Gaussian fields satisfying $(\rho1)$–$(\rho4)$ satisfy the nodal lower concentration property"; and for band-limited ensembles
  (spectral window $[\alpha T,T]$, limit spectral measure the annulus $\alpha\le\lvert y\rvert\le1$): "it is not known ... whether the
  nodal lower concentration property (1.11) holds. We believe that the nodal lower concentration property should hold for both $F$
  and $\{\Phi_T\}_T$ for all $\alpha\in[0,1]$, in all dimensions $d\ge2$". (Supplied by the coordinator from the hostile audit of
  the trig target; checked here against the source.) This shows that the field did not regard even a polynomial lower tail for
  these ensembles as easy.
* **McAuley**, arXiv:2601.04002 (v2), introduction: [NS09] and [pri20] "rely heavily on specific properties of Laplace
  eigenfunctions. For general Gaussian fields, somewhat weaker lower concentration bounds were proven [rv19, bmr20]", with the
  speeds $O(R^{2d-\beta+\delta})$ and $O(\exp(-c'R^{d\alpha/(d+\alpha)}))$.
* **Wigman's survey**, arXiv:2206.10020 (v3): no discussion of exponential or lower concentration of component counts (searched
  for "concentrat", "isoperim", "Cameron", "Borell", "Tsirelson").
* **Basu–Dembo–Feldheim–Zeitouni**, arXiv:1709.06760 (BDFZ20), **Proposition 1.3** ($m=1$): if $X$ has absolutely continuous
  paths and a **bounded, continuous spectral density** $p$ with $\int\lambda^2p<\infty$, then
  $\P(N_X([0,T])-\alpha T\le-\eta T)\le Ce^{-c(\eta)T}$. Proof: zeros dominate sign changes of a lattice average, and Theorem 1.4
  (sign changes of a stationary sequence with continuous spectral density) by an $m$-dependent Fejér approximation, Hoeffding,
  and an exponential moment of $\sum\lvert Z_k\rvert$; no isoperimetry. So **for $m=1$, $\ell=0$ the volume-speed lower tail under a
  bounded (continuous) spectral density is KNOWN** (the sheet's "$m=1$: solved" entry already says the lower tail holds under
  weaker assumptions). Feldheim–Feldheim–Lakshmi Priya (arXiv:2303.14808) study undercrowding for $m=1$ with spectral measure on
  $\pm[B,A]$ (a transition to Gaussian decay below $\eta=B/\pi$), not the general lower tail in $m\ge2$.
* Others citing NS09 and screened (titles/abstracts): Nguyen arXiv:2008.04111 (intersections of toral eigenfunctions with a curve),
  Nguyen–Zeitouni arXiv:1912.12051 ($m=1$ trigonometric), Rivera arXiv:1602.08324 (hole probability, cut-off GFF), real-root
  papers for random polynomials ($m=1$), Sartori-type and chaos papers; none states a lower-tail bound at volume speed for a
  non-eigenfunction field in $m\ge2$, and none observes that the lower-deviation step of NS09 survives without the exceptional set.
* **Hegde**, *Critical point holes in smooth Gaussian fields*, arXiv:2612.12353 (submitted 8 December 2026; supplied by the
  coordinator in version 2 from the literature check of this target's blind reconstruction; read here in the arXiv source, numbering
  checked by compiling). For a $C^\infty$ stationary Gaussian field on $\R^d$, $d\ge2$, with spectral measure $\mu$ whose support spans
  $\R^d$, it estimates $p_R=\P\{\nabla f\ne0\text{ on }B_R\}$. Theorem 1.1: $p_R\le\exp(-c/m_R)$. Its proof is close in architecture
  to Theorem 1 here: a bounded local score on disjoint balls of fixed radius with positive mean by stationarity, the restriction
  estimate Lemma 4.1 with the interior Sobolev inequality (Corollary 3.8) to bound the Lipschitz constant of the averaged score on
  the Cameron–Martin space, and Gaussian concentration for Lipschitz functionals (his Proposition 3.5, from Ledoux) in place of
  isoperimetry with a reverse-Markov set. The event there (no critical point) needs no persistence argument; the nodal count is not
  treated. Theorem 1.3 (Ahlfors-regular compactly supported spectra, conditions (A) or (B)): $cR^s\le I_R\le CR^s(\log R)^{d+1}$;
  Theorem 1.4: densities $\asymp\lvert\xi\rvert^{-\beta}$ at the origin. Lower bounds come from Cameron–Martin shifts of symmetric events
  (Corollary 3.4, Theorem 5.1). Consequences here: Lemma 4.1 is a relative of (CM) (§1, §5), and Theorem 1.3 gives special cases of
  Theorem 4(b) for $s<m$ at a better rate (§8).

Searches done (07:20–08:00 PT): arXiv API `all:"lower concentration" AND all:nodal` (only RV19), `abs:"Cameron-Martin" AND
abs:nodal` (none), `all:"Cameron-Martin" AND all:"nodal domains"` (none), `all:isoperimetric AND all:nodal` (only spectral-geometry
papers), `all:Kostlan AND all:"lower tail"` (none), `all:"nodal lower concentration"` (none), author queries "Priya M E" /
"Lakshmi Priya"; Semantic Scholar: all 234 works citing NS09 screened by title and
abstract for concentrat|lower tail|large deviation|isoperim|Cameron|undercrowd|deviation (22 hits, listed in the log above, none
relevant beyond those discussed); the 18 works citing BDFZ20 (same screen; only $m=1$ polynomial results, BMR20, FFP23, Nguyen,
Nguyen–Zeitouni); works citing BMW19 (only 2 returned). OpenAlex was rate-limited today and was not used; the trig-lower-tail blind
reports an OpenAlex screen of the 164 works citing NS16 with the same outcome (not repeated here).

Version 2 (R10): the hostile audit repeated the screen independently (24 arXiv-API abstract queries, general web searches, and the
full texts or abstracts listed in its §6, among them Aguirre–Nguyen–Wang arXiv:2402.08773 §2, Beliaev–McAuley–Muirhead
arXiv:2303.07823 and Welschinger's survey) and found nothing that contradicts this section. It could not repeat the citation-index
screen (rate limits), so the forward-citation screen above rests on one session only.

### 6.3 Verdict (literature)

* **KNOWN**: (i) the lower-deviation *step* itself (isoperimetry + persistence), in NS09 §4 (Lemma 4.1 and the two lines after
  it), Sodin's notes (Lemma 15 and the proof of Theorem 6), Rozenshein, Lakshmi Priya — always for eigenfunction ensembles and
  always through an exceptional set; (ii) for $m=1$, $\ell=0$: the volume-speed lower tail under a bounded continuous spectral
  density, BDFZ20 Proposition 1.3 (different proof); (iii) the stability of components under sup-small perturbations away from
  near-critical points, NS09 Claim 4.2 / Corollary 4.3 (the paper of item (1) already credits its Lemma as a localized form of it);
  (iv) Lemma K (§7), which is the standard mean-value inequality at scale $n^{-1/2}$ for Bombieri (Fubini–Study) normalized
  polynomials, summed over separated cells: Gayet–Welschinger control $\sup_{B(0,R/\sqrt d)}\lvert\sigma\rvert^2$ by the $L^2$ norm on
  $B(0,2R/\sqrt d)$ in exactly this way (Welschinger, *Topology of random real hypersurfaces*, Rev. Colombiana Mat. 49 (2015)
  139–160, Proposition 2.8 and its proof, as checked by the hostile audit; not re-read here). It is not claimed as new;
  (v) restriction estimates of the (CM) kind for stationary fields: Lakshmi Priya, Lemma 5.1 ($L^2(B(T))$ norm against the
  Cameron–Martin norm, planar random-wave class), and Hegde, arXiv:2612.12353, Lemma 4.1 (derivative energy on $B_{2R}$ against
  $R^m m_R\|h\|_H^2$), which with his Corollary 3.8 bounds sums of squared suprema of $\nabla h$ over small disjoint balls (§1, §6.2);
  (vi) a concentration argument of the same architecture as Theorem 1 (local score on disjoint balls, mean by stationarity,
  restriction estimate, Gaussian concentration) for a different event, critical-point holes: Hegde's proof of his Theorem 1.1;
  (vii) special cases of Theorem 4(b) at better rates: Hegde's Theorem 1.3 (Ahlfors-regular spectra with $s<m$, via critical-point
  holes) and Lakshmi Priya's Theorem 1.8 (planar random-wave class), see §8.
* **NEW AS FAR AS WE CAN TELL**: that the lower-deviation step works for fields that are **not eigenfunction fields**, for every
  $m\ge2$ and every level, with no exceptional set, once the count is replaced by the truncated witness count and the median by a
  reverse-Markov set (Theorem 1), with $c$ independent of $S$; Theorem 3 at levels $\ell\ne0$ or for $U\ne\mathbb S^m$ (for $\ell=0$,
  $U=\mathbb S^m$ it is item (8)); Remark 7.4 (the band-limited limit fields of BMW19); and the converse direction, Theorem 4(b),
  **in this generality** (every $\rho$ whose restriction to some bounded open set has no bounded density, $m\ge2$; Theorem 4(a) is
  the argument of item (11)'s sharpness). Proposition 2 was not found in print in this form, but it is a restriction estimate of a
  known kind (KNOWN (v)) and no novelty is claimed for (CM)-type estimates. The route uses no mixing, no finite-range
  approximation and no rate of decay of correlations, although (CM) forces a bounded spectral density, hence square-integrable
  correlations. Qualifications: Theorem 1 is a **routine adaptation** of NS09's lower-deviation step, with no new method, and its
  architecture is close to Hegde's proof of his Theorem 1.1 (KNOWN (vi)); the ingredients are all classical and the novelty is the
  observation for nodal counts. Within this project the route
  was first noticed in Remark (4) of the blind reconstruction of item (13) (`targets/trig-lower-tail/blind_reconstruction_A.md`,
  §4, a side remark outside its claims and not audited: the $\R^m$ version for a bounded, compactly supported spectral density),
  and item (13) is recorded with that route. For $m=1$ the volume-speed lower tail is known in a closely related form (BDFZ20).
  None of the sources above makes the observation, and several of them (NS16 §1.6.3, Sodin's Question 7, RV19, BMW19, McAuley)
  list the lower tail for fields that are not eigenfunction fields as open, or as known only at weaker speeds.
* Consequence for the sheet: the recorded results (1), (8), (11) keep "new as far as we can tell"; their credit lines should add that
  the lower tail also follows from the lower-deviation half of NS09, with a restriction estimate of the kind of Lakshmi Priya's
  Lemma 5.1 and Hegde's Lemma 4.1 (§9). Item (13) already says the first part.

## 7. Theorem 3: Kostlan's ensemble on $\mathbb S^m$, every $m\ge1$ (task 3)

$f_n(x)=\sum_{\lvert\alpha\rvert=n}\xi_\alpha\sqrt{n!/\alpha!}\,x^\alpha$ on $\mathbb S^m\subset\R^{m+1}$, $\xi_\alpha$ i.i.d. $N(0,1)$, so
$\E f_n(x)f_n(y)=(x\cdot y)^n$. Its Cameron–Martin space is the space $\mathcal H_n$ of real homogeneous polynomials of degree $n$
with the Bombieri norm $\|P\|_B^2=\sum_\alpha a_\alpha^2\,\alpha!/n!$ for $P=\sum a_\alpha x^\alpha$ (the $\sqrt{n!/\alpha!}\,x^\alpha$ are
orthonormal); $f_n$ is the standard Gaussian vector of $(\mathcal H_n,\|\cdot\|_B)\cong\R^{D_n}$. With $\gamma_{\C}$ the standard
complex Gaussian measure $\pi^{-m-1}e^{-\lvert z\rvert^2}dA(z)$ on $\C^{m+1}$ one has $\int\lvert z^\alpha\rvert^2d\gamma_\C=\alpha!$ and
orthogonality of monomials, hence $\|P\|_B^2=\frac1{n!}\int_{\C^{m+1}}\lvert P\rvert^2d\gamma_\C$. Write
$\mu_P(E)=\frac1{n!}\int_E\lvert P\rvert^2d\gamma_\C$, a measure of total mass $\|P\|_B^2$. Distances on $\mathbb S^m$ are geodesic,
$B(x,s)$ is a geodesic ball.

**Lemma K (uniform (CM) on cells of size $n^{-1/2}$).** [proved; a standard mean-value inequality (§6.3(iv)), proved here for
completeness and not claimed as new] Let $0<\rho'\le\rho$, $n\ge1$, and let $C_j\subset\mathbb S^m$ be sets
with $C_j\subset\bar B(x_j,\rho/\sqrt n)$ such that the balls $B(x_j,\rho'/\sqrt n)$ are pairwise disjoint. Then for every
$P\in\mathcal H_n$
$$\sum_j\sup_{C_j}\lvert P\rvert^2\ \le\ K\,\|P\|_B^2,\qquad K=e^2(m+1)!\,N_0,\quad N_0=2\bigl(\tfrac\pi2\bigr)^{m-1}\Bigl(\frac{\pi(1+\rho)+\rho'}{\rho'}\Bigr)^m,$$
with $K$ independent of $n$.

*Proof.* (i) Sub-mean value in Fock space: for $G$ entire on $\C^{m+1}$ and $w\in\C^{m+1}$, $H(z)=G(z)e^{-z\cdot\bar w+\lvert w\rvert^2/2}$ is
entire and $\lvert H(z)\rvert^2=\lvert G(z)\rvert^2e^{-\lvert z\rvert^2}e^{\lvert z-w\rvert^2}$; the mean-value inequality for the
subharmonic $\lvert H\rvert^2$ on the unit ball $B(w,1)\subset\C^{m+1}\cong\R^{2m+2}$ (volume $\pi^{m+1}/(m+1)!$) gives
$\lvert G(w)\rvert^2e^{-\lvert w\rvert^2}\le\frac{e\,(m+1)!}{\pi^{m+1}}\int_{B(w,1)}\lvert G\rvert^2e^{-\lvert z\rvert^2}dA$.
(ii) For $x\in\mathbb S^m$ and $w=\sqrt n\,e^{i\varphi}x$, homogeneity gives $\lvert P(w)\rvert^2e^{-\lvert w\rvert^2}=n^ne^{-n}\lvert P(x)\rvert^2$.
Average (i) over $\varphi\in[0,2\pi)$: a fixed $z$ lies in $B(\sqrt ne^{i\varphi}x,1)$ only for $\varphi$ in an arc of length
$\le4\arcsin(1/\sqrt n)\le2\pi/\sqrt n$ (two such $\varphi$ satisfy $2\sqrt n\lvert\sin\frac{\varphi_1-\varphi_2}2\rvert<2$). With
$n^{-n}e^n\le e\sqrt n/n!$ (Stirling, $n!\le e\,n^{n+1/2}e^{-n}$) this gives
$$\lvert P(x)\rvert^2\le e^2(m+1)!\ \mu_P(\mathcal T(x)),\qquad\mathcal T(x)=\bigcup_\varphi B(\sqrt ne^{i\varphi}x,1).$$
(iii) Hence $\sup_{C_j}\lvert P\rvert^2\le e^2(m+1)!\,\mu_P(\mathcal T(C_j))$, $\mathcal T(C_j)=\bigcup_{x\in C_j}\mathcal T(x)$, and it suffices
that every $z$ lies in at most $N_0$ of the sets $\mathcal T(C_j)$. If $z\in\mathcal T(C_j)\cap\mathcal T(C_k)$, there are $x\in C_j$,
$y\in C_k$, $\theta$ with $\lvert x-e^{i\theta}y\rvert<2/\sqrt n$, i.e. $2-2\cos\theta\,(x\cdot y)<4/n$, so $\lvert x\cdot y\rvert>1-2/n$
and $\min(\lvert x-y\rvert,\lvert x+y\rvert)<2/\sqrt n$; then $x_k$ is within chordal distance $(2+2\rho)/\sqrt n$, hence geodesic
distance $\pi(1+\rho)/\sqrt n$, of $x_j$ or of $-x_j$. Fix $j_0$ with $z\in\mathcal T(C_{j_0})$; the disjoint balls
$B(x_k,\rho'/\sqrt n)$ of all $k$ with $z\in\mathcal T(C_k)$ lie in $B(\pm x_{j_0},(\pi(1+\rho)+\rho')/\sqrt n)$. If
$s:=\rho'/\sqrt n>\pi/2$, at most one such ball occurs: two open geodesic balls of radius $s>\pi/2$ always meet, since their centres
are at distance $\le\pi$ and the midpoint of a shortest arc between them is at distance $\le\pi/2<s$ from both; and $1\le N_0$.
If $s\le\pi/2$, the bounds $\frac{\operatorname{vol}B(x,s)}{\lvert\mathbb S^{m-1}\rvert}=\int_0^{\min(s,\pi)}\sin^{m-1}\le\frac{s^m}m$ (every
$s>0$) and $\int_0^s\sin^{m-1}\ge(\frac2\pi)^{m-1}\frac{s^m}m$ (only for $s\le\pi/2$, where $\sin t\ge\frac{2t}\pi$) bound their
number by $N_0$. $\square$

(The antipodal pairing is forced: $\mathcal T(x)=\mathcal T(-x)$ since $-x=e^{i\pi}x$, matching $P(-x)=(-1)^nP(x)$.)

*Numerical sanity check* [numerical] (`code_A/lemmaK_check.py`, evidence only, exact rational arithmetic for the norm): for $m=1$ the
polynomial $P=(x_0^2+x_1^2)^{n/2}$ equals $1$ on $\mathbb S^1$, so the sum over $\approx2\pi\sqrt n$ unit cells of $\sup\lvert P\rvert^2$ is
$\approx2\pi\sqrt n$; its Bombieri norm is $\|P\|_B^2=5.09,\ 10.07,\ 20.07,\ 40.12$ for $n=16,64,256,1024$ ($\approx\sqrt{\pi n/2}$), so the
ratio tends to $\approx5.01$: bounded, as Lemma K requires, and not small, so the $n$-independence in Lemma K cannot be improved to
decay. For random Kostlan polynomials the ratio is much smaller ($\le0.59$ at $n=256$ in three samples).

**Theorem 3.** [proved] Let $m\ge1$, $\ell\in\R$, $U\subset\mathbb S^m$ open and non-empty, and let $\nu_{BF}(\ell)$ be the constant
$\nu(\ell)$ of Lemma 3.4 for the Bargmann–Fock field $F_{BF}$ on $\R^m$ (covariance $e^{-\lvert x-y\rvert^2/2}$; $\nu_{BF}(0)$ is its
Nazarov–Sodin constant). For every $\kappa<\nu_{BF}(\ell)$ there are $c=c(\kappa,\ell,m)>0$ and $n_0=n_0(\kappa,\ell,m,U)$ with
$$\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)\,n^{m/2}\}\ \le\ e^{-c\operatorname{vol}(U)n^{m/2}}\qquad(n\ge n_0),$$
where $N(f_n-\ell;U)$ counts the components of $\{f_n=\ell\}\subset\mathbb S^m$ contained in $U$ (a random variable: for each $n$,
$f_n(x)\sim N(0,1)$ is independent of $\nabla_{\mathbb S^m}f_n(x)\sim N(0,nI_m)$, so Bulinskaya's lemma excludes critical points on
$\{f_n=\ell\}$ a.s., and Lemmas 2.3–2.4 apply on the sphere).

*Proof.* We may take $\kappa>0$. Everything in §2 is local and holds verbatim for open subsets of $\mathbb S^m$.

*Step 1 (the Bargmann–Fock target).* $F_{BF}$ satisfies $(\rho1')$ and $(\rho3)$, so $\nu^\sharp=\nu$ (Lemma 3.4). Choose $\eta>0$ with
$\kappa+4\eta<\nu_{BF}(\ell)$, then $T_0\ge1$, $\mu>0$, $M$ with $\E\min(S^\mu_{\Lambda_{T_0}}(F_{BF}-\ell),M)>(\kappa+3\eta)T_0^m$, and
$T=(1+\theta)T_0$ with $\theta>0$ so small that $(\kappa+3\eta)T_0^m\ge(\kappa+2\eta)T^m$. These depend only on $\kappa,\ell,m$.

*Step 2 (local limit).* For $x\in\mathbb S^m$ and an orthonormal frame $E$ of $T_x\mathbb S^m$ put
$g_{n}^{x,E}(u)=f_n(\exp_x(Eu/\sqrt n))$, $u\in\bar\Lambda_{T_0}$. By rotation invariance its law does not depend on $(x,E)$. Its
covariance is $\cos(d_n(u,v))^n$ with $d_n(u,v)=\frac{\lvert u-v\rvert}{\sqrt n}(1+O(T_0^2/n))$, which tends to
$e^{-\lvert u-v\rvert^2/2}$ uniformly on $\bar\Lambda_{T_0}^2$; and $\E\lvert g_n(u)-g_n(v)\rvert^2=2(1-\cos^nd_n)\le2n(1-\cos d_n)\le
nd_n^2\le C\lvert u-v\rvert^2$, so by Gaussian moments and Kolmogorov's criterion the laws are tight in $C(\bar\Lambda_{T_0})$, and
$g_n\to F_{BF}$ in law there. The functional $\min(S^\mu_{\Lambda_{T_0}}(\cdot-\ell),M)$ is bounded and lower semicontinuous
(Lemma 2.3), so by the portmanteau theorem there is $n_1$ with $\E\min(S^\mu_{\Lambda_{T_0}}(g_n-\ell),M)\ge(\kappa+2\eta)T^m$ for
$n\ge n_1$.

*Step 3 (cells).* Let $\eta_3>0$ with $(\kappa+\eta/2)(1-\eta_3)^2\ge\kappa$, and $s_*\in(0,1]$ with $\sqrt mT\,s_*^2\le\theta T_0/4$. By the Vitali covering theorem (for the doubling measure $\operatorname{vol}$ on $\mathbb S^m$) there are finitely many
pairwise disjoint closed balls $\bar B(y_i,s_i)\subset U$, $s_i\le s_*$, with $\sum_i\operatorname{vol}B(y_i,s_i)\ge(1-\eta_3)\operatorname{vol}(U)$.
In the normal chart $\exp_{y_i}$ take the cells $Q=\exp_{y_i}(w_k+\Lambda_T/\sqrt n)$, $w_k=Tk/\sqrt n$, $k\in\Z^m$, for all $k$
with $w_k+\bar\Lambda_T/\sqrt n\subset B(0,s_i)$. They are pairwise disjoint, lie in $U$, and their number $n_c$ satisfies
$n_cT^mn^{-m/2}\ge\sum_i(1-\sqrt mT/(s_i\sqrt n))^m\operatorname{vol}B(y_i,s_i)\ge(1-\eta_3)^2\operatorname{vol}(U)$ for large $n$ (use
$\operatorname{vol}_{\mathbb S^m}B(y,s)\le\omega_ms^m$). For the cell $Q$ with centre $x_k=\exp_{y_i}(w_k)$, let
$G_k=\exp_{y_i}^{-1}\circ\exp_{x_k}$ and $\psi_k(u')=\sqrt n\,(G_k(u'/\sqrt n)-w_k)$, so that $\exp_{x_k}(u'/\sqrt n)\in Q$ iff
$\psi_k(u')\in\Lambda_T$. $DG_k(0)=(D\exp_{y_i}(w_k))^{-1}$ has singular values $1$ and $\lvert w_k\rvert/\sin\lvert w_k\rvert\in[1,1+s_*^2]$,
so it is within $s_*^2$ of an orthogonal map $O_k$, and the second derivatives of $G_k$ on $\{\lvert a\rvert\le\frac12\}$ are bounded by
a constant $C_2$ (compactness). Hence for $\lvert u'\rvert\le\sqrt mT$:
$\lvert\psi_k(u')-O_ku'\rvert\le C_2mT^2/\sqrt n+s_*^2\sqrt mT\le\delta':=\theta T_0/2$ for $n$ large, and
$\exp_{x_k}(O_k^{-1}\Lambda_{T-2\delta'}/\sqrt n)\subset Q$ with $T-2\delta'=T_0$. A witness of $g_n^{x_k,E_k}-\ell$ in $\Lambda_{T_0}$, for the
frame $E_k$ that $O_k^{-1}$ defines, is mapped by the chart onto a witness of $f_n-\ell$ in $Q$. By Step 2,
$$\E\min(S^\mu_Q(f_n-\ell),M)\ \ge\ (\kappa+2\eta)T^m\qquad(n\ge n_2,\ \text{every cell }Q).$$

*Step 4 (good set).* For $f\in C(\mathbb S^m)$ let $\Sigma(f)=\sum_Q\min(S^\mu_Q(f-\ell),M)$ (lower semicontinuous) and
$A=\{P\in\mathcal H_n:\Sigma(P)\ge a\}$, $a=n_c(\kappa+\eta)T^m$. Then $\E\Sigma(f_n)\ge n_c(\kappa+2\eta)T^m$ and $\Sigma\le n_cM$
give $\P(f_n\in A)\ge p_0:=\eta T^m/M$.

*Step 5 (isoperimetry).* $\bar Q\subset\bar B(x_k,\sqrt mT/(2\sqrt n))$ ($\exp_{y_i}$ is 1-Lipschitz), and the centres of distinct cells
are at distance $\ge(\sin1)T/\sqrt n$ (geodesic balls of radius $\le1$ are convex and $\exp_{y_i}^{-1}$ is $(1/\sin1)$-Lipschitz there)
and at distance $\ge T/(2\sqrt n)$ from the boundary of their patch; so Lemma K applies with $\rho=\sqrt mT$, $\rho'=0.4T$, giving $K=K(m,T)$.
For $P\in A$ and $h\in\mathcal H_n$ with $\|h\|_B\le r$, at most $Kr^2/\mu^2$ cells have $\sup_{\bar Q}\lvert h\rvert>\mu$, and by Lemma
2.2(ii) and superadditivity $N(P+h-\ell;U)\ge a-MKr^2/\mu^2$. With $r^2=s_0^2n_c$, $s_0^2=\eta T^m\mu^2/(2MK)$, this is
$\ge n_c(\kappa+\frac\eta2)T^m\ge\kappa\operatorname{vol}(U)n^{m/2}$. Gaussian isoperimetry in $\R^{D_n}$ (Lemma 3.3, finite-dimensional
case) gives $\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)n^{m/2}\}\le\frac12e^{-(r-a_0)^2/2}$, $a_0=-\Phi^{-1}(p_0)$, which is
$\le e^{-c\operatorname{vol}(U)n^{m/2}}$ with $c=s_0^2/(16T^m)$ for $n\ge n_0$ (for $r\ge2a_0$, $\frac12e^{-(r-a_0)^2/2}\le e^{-r^2/8}$,
and $r^2/8=s_0^2n_c/8\ge s_0^2\operatorname{vol}(U)n^{m/2}/(16T^m)$ as $n_cT^m\ge\frac12\operatorname{vol}(U)n^{m/2}$). $\square$

**Verdict V8 (item (8)).** [proved] Theorem 3 with $U=\mathbb S^m$, $\ell=0$, $\kappa=\nu_{BF}-\varepsilon$ is the lower-tail inequality
of item (8), for every $m\ge1$, with $c=c(\varepsilon,m)$ and (after enlarging $C$ to cover $n<n_0$) any prefactor; it also gives every
level $\ell$ and every open $U\subset\mathbb S^m$, which item (8) does not state. It needs neither the white-noise representation of
Kostlan's ensemble, nor the cut-off, nor the uniform bounds for the complexified kernel, nor Borell–TIS, nor the law of large numbers
of NS16 (the latter only identifies $\nu_{BF}\operatorname{vol}(\mathbb S^m)$ as the limit of the mean). It does **not** reprove the
optimality statements of item (8) (even degrees via Pitt / Esary–Proschan–Walkup, odd degrees $Z(f_n)\cong\mathbb S^{m-1}$), nor item (10).
The one Kostlan-specific input, Lemma K, is the standard mean-value inequality at scale $n^{-1/2}$ for Bombieri-normalized
polynomials (§6.3(iv)), written here in Fock-space form; NS09's Claim 2.2 plays the same role for spherical harmonics. It is not
claimed as new.

**Remark 7.3 (trigonometric ensembles; sketch).** [heuristic] For $f_L$ of item (13), the Cameron–Martin norm is
$\|P\|^2=D(2\pi)^{-m}\|P\|_{L^2(\mathbb T^m)}^2$ on trigonometric polynomials with frequencies in $\Lambda_L$, and the torus
Plancherel–Pólya inequality (reproduce $P=P*\Phi_L$ with a de la Vallée-Poussin kernel, $\lvert\Phi_L(x)\rvert\le CL^m(1+L\lvert x\rvert)^{-m-1}$,
then argue as in Proposition 2(b)) gives $\sum_{\text{cells of side }1/L}\sup\lvert P\rvert^2\le CL^m\|P\|_{L^2}^2\le C'\|P\|^2$
uniformly in $L$ (as $D\asymp L^m$). Translation invariance replaces rotation invariance, flat charts replace normal charts (no
distortion), and the local limit has covariance $\lvert B\rvert^{-1}\int_Be^{i\lambda\cdot x}d\lambda$. This is the blind's route for
item (13), already recorded with credit to NS09; not written out here.

**Lemma 7.4a (nodal domains versus nodal components).** [proved] Let $d\ge2$ and $G\in C^1(\R^d)$ with $\nabla G\ne0$ on $Z(G)$.
Let $\mathcal N(G;R)$ be the number of nodal domains of $G$ (components of $\R^d\setminus Z(G)$) contained in $B(R)$. Then
$$N(G;B(R))\ \le\ \mathcal N(G;R)\ \le\ N(G;B(R+1)).$$

*Proof.* *Local picture.* For $p\in Z(G)$ the implicit function theorem gives an open box $Q_p\ni p$ in which $Z(G)$ is a connected
$C^1$ graph over a hyperplane, so $Q_p\setminus Z(G)$ has exactly two components $Q_p^\pm=Q_p\cap\{\pm G>0\}$, each with the whole
graph in its closure. Each $Q_p^\pm$ lies in one nodal domain $D^\pm(p)$; for $p'\in Z(G)\cap Q_p$ the sets $Q_{p'}^\pm\cap Q_p^\pm$ are
non-empty, so $D^\pm(p)$ is locally constant, hence constant, along each component $\Sigma$ of $Z(G)$; write $D^\pm(\Sigma)$.
*Inside domain.* Let $\Sigma$ be a bounded component. It is a compact connected $C^1$ hypersurface, so by the Jordan–Brouwer
separation theorem $\R^d\setminus\Sigma$ has exactly two components, $\operatorname{int}\Sigma$ (bounded) and $\operatorname{ext}\Sigma$
(unbounded), and $\Sigma$ is the boundary of each. Moreover $\operatorname{int}\Sigma\subset\operatorname{conv}\Sigma$: a point outside
the convex hull is joined to infinity by a ray that misses $\operatorname{conv}\Sigma$ (separating hyperplane). For $p\in\Sigma$ and
$Q_p$ small, $Q_p\cap Z(G)\subset\Sigma$, $Q_p$ meets both $\operatorname{int}\Sigma$ and $\operatorname{ext}\Sigma$, and each of the
connected sets $Q_p^\pm$ lies in one of them; so exactly one sign $\sigma(\Sigma)$ has $Q_p^{\sigma(\Sigma)}\subset\operatorname{int}\Sigma$
(constant along $\Sigma$ by local constancy). Put $D_\Sigma=D^{\sigma(\Sigma)}(\Sigma)$, the nodal domain adjacent to $\Sigma$ from
inside. It is connected, misses $\Sigma$ and meets $\operatorname{int}\Sigma$, so $D_\Sigma\subset\operatorname{int}\Sigma\subset\operatorname{conv}\Sigma$;
and $\Sigma\subset\partial D_\Sigma$, since every $p\in\Sigma$ is in the closure of $Q_p^{\sigma(\Sigma)}\subset D_\Sigma$.
*(i)* If $\Sigma\subset B(R)$ then $D_\Sigma\subset\operatorname{conv}\Sigma\subset B(R)$. The map $\Sigma\mapsto D_\Sigma$ is injective:
if $D_\Sigma=D_{\Sigma'}$ with $\Sigma\ne\Sigma'$, then $\Sigma'\subset\partial D_\Sigma\subset\operatorname{int}\Sigma\cup\Sigma$, so
$\Sigma'\subset\operatorname{int}\Sigma$, and symmetrically $\Sigma\subset\operatorname{int}\Sigma'$. The set
$\R^d\setminus\operatorname{int}\Sigma=\overline{\operatorname{ext}\Sigma}$ is connected, unbounded and misses $\Sigma'$, so it lies in
$\operatorname{ext}\Sigma'$; hence $\operatorname{int}\Sigma'\cup\Sigma'\subset\operatorname{int}\Sigma$ and
$\Sigma\subset\operatorname{int}\Sigma'\subset\operatorname{int}\Sigma$, which is absurd. So $N(G;B(R))\le\mathcal N(G;R)$.
*(ii)* Let $D\subset B(R)$ be a nodal domain and $W$ the unbounded component of $\R^d\setminus\bar D$ (it contains
$\R^d\setminus\bar B(R)$, connected as $d\ge2$). Then $\emptyset\ne\partial W\subset\partial\bar D\subset\partial D\subset Z(G)$. Take
$p\in\partial W$ and let $\Sigma$ be the component of $Z(G)$ through $p$. As $p\in\partial D$, $D$ contains $Q_p^+$ or $Q_p^-$, and then
$Z(G)\cap Q_p\subset\bar D$. As $p\in\partial W$, $W$ meets $Q_p\setminus\bar D$; so exactly one side, $Q_p^s$, lies in $D$, and $W$
meets $Q_p^{-s}$. The nodal domain $D'=D^{-s}(p)$ is connected, misses $D$ and $Z(G)\supset\partial D$, hence $\bar D$, and meets
$W$; so $D'\subset W$. By
constancy along $\Sigma$, $D^s(\Sigma)=D$ and $D^{-s}(\Sigma)=D'\subset W$; in particular $\Sigma\subset\bar D\subset\bar B(R)\subset B(R+1)$.
$W$ is connected, unbounded and misses $\Sigma\subset\bar D$, so $W\subset\operatorname{ext}\Sigma$; hence $Q_p^{-s}\subset\operatorname{ext}\Sigma$,
$\sigma(\Sigma)=s$ and $D_\Sigma=D$. So $D\mapsto\Sigma$ is injective (its left inverse is $\Sigma\mapsto D_\Sigma$) with values among the
components contained in $B(R+1)$: $\mathcal N(G;R)\le N(G;B(R+1))$. (Both inequalities hold with the closed ball $\bar B(R)$ in place
of $B(R)$ as well.) $\square$

**Remark 7.4 (band-limited fields, BMW19).** [proved] For $0\le\alpha<1$ let $F_\alpha$ be the stationary field on $\R^d$, $d\ge2$,
whose spectral measure is normalized Lebesgue measure on the annulus $\{\alpha\le\lvert\lambda\rvert\le1\}$ (the scaling limit of the
band-limited ensembles of BMW19; $\alpha=0$ is the flat-torus ball ensemble's limit). Its density is bounded with compact support, so
(CM) holds (Proposition 2(b)); $(\rho1)$–$(\rho3)$ hold, and NS16's condition $(\rho4)$ holds by Majer's interior-point criterion
(NS16, Appendix C), so $\nu(0)>0$. *Components.* Theorem 1 gives, at every level and for every $S$,
$\P\{N_S(R;F_\alpha-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ ($\nu(\ell)<\infty$ by $(\rho1)$).
*Domains.* BMW19's $\mathcal N(F;R)$ is the number of **nodal domains** lying in $B(R)$, their $c_{NS}(\rho)$ is the constant for
domains, and their "$(\rho4)$" means $c_{NS}(\rho)>0$. $F_\alpha$ is analytic and a.s. $\nabla F_\alpha\ne0$ on $Z(F_\alpha)$ (Lemma 3.1),
so Lemma 7.4a gives a.s. $N(F_\alpha;B(R))\le\mathcal N(F_\alpha;R)\le N(F_\alpha;B(R+1))$. With NS16's Theorem 1 for $S=B(0,1)$,
$\E\mathcal N(F_\alpha;R)/\operatorname{vol}B(R)\to\nu(0)$, i.e. $c_{NS}(\rho)=\nu(0)=\nu_{NS}>0$ (so BMW19's "$(\rho4)$" holds as well).
Theorem 1 with $S=B(0,1)$, $\ell=0$, $\kappa=\nu(0)-\varepsilon$ then gives, for $R\ge R_0$,
$$\P\{\mathcal N(F_\alpha;R)<(c_{NS}(\rho)-\varepsilon)\operatorname{vol}B(R)\}\le\P\{N(F_\alpha;B(R))<(\nu(0)-\varepsilon)\operatorname{vol}B(R)\}\le e^{-c\operatorname{vol}B(R)},$$
the nodal lower concentration property (1.11) of BMW19 for $F_\alpha$, $0\le\alpha<1$, in every $d\ge2$, with an exponentially small
bound in place of $o(R^{-d})$. (For $\alpha=1$, the monochromatic wave, the field is an eigenfunction field and its spectral measure is
singular; Lakshmi Priya treats it on $\R^2$.)

**Remark 7.5 (the ensembles $\Phi_T$ themselves).** [conditional] For BMW's band-limited ensembles on a compact manifold
(eigenfunctions with frequencies in $[\alpha T,T]$, $\alpha<1$, normalized to unit variance), the proof of Theorem 3 runs with Lemma K
replaced by the Marcinkiewicz–Zygmund / Plancherel–Pólya inequality for spectral subspaces
($\sum_{\text{cells of size }1/T}\sup\lvert P\rvert^2\le CT^m\|P\|_{L^2}^2$ for $P$ in the span of eigenfunctions with frequency $\le T$;
Filbir–Mhaskar, Ortega-Cerdà–Pridhnani), rotation invariance replaced by local convergence in law uniform in the base point (the
$C^1$ local Weyl law for the window $[\alpha T,T]$), and $\operatorname{vol}$ of the manifold in place of $\operatorname{vol}(\mathbb S^m)$.
Conditional on these two inputs (whose exact published forms were not checked here), BMW's lower concentration for $\Phi_T$, $\alpha<1$,
holds with speed $T^d$, for nodal components (the passage to nodal domains on a compact manifold, where Lemma 7.4a does not apply
as stated, is not addressed here). This remark must not enter sheet or credit text.

## 8. Theorem 4: the converse (task 4)

Notation: $\rho_S=\max_{x\in\bar S}\lvert x\rvert$, $d_S=\operatorname{diam}S$, $\lvert B_r\rvert=\omega_mr^m$,
$M_\Lambda(r)=\sup_{\lvert\lambda\rvert\le\Lambda}\rho(B_r(\lambda))/\lvert B_r\rvert$.

**Lemma 8.1 (Cameron–Martin shift).** [proved] For $h\in H$ and every set $E\subset C(D)$ measurable for the completed law of
$F|_D$: $\P(F\in E)\ge\P(F+h\in E)^2e^{-\|h\|_H^2}$.
*Proof.* The laws of $F$ and $F+h$ are equivalent with density $e^{\xi_h-\|h\|^2/2}$, $\xi_h\sim N(0,\|h\|^2)$ the Paley–Wiener
functional (Cameron–Martin theorem); Cauchy–Schwarz gives $\P(F+h\in E)\le\P(F\in E)^{1/2}(\E e^{2\xi_h-\|h\|^2})^{1/2}
=\P(F\in E)^{1/2}e^{\|h\|^2/2}$. $\square$ (This is the inequality used for the sharpness part of item (11), Proposition D of
`targets/rm-lower-tail/constructor_A.md`, there in white-noise form. Hegde, arXiv:2612.12353, bounds critical-point holes from below
with the variant $\P\{F\in h+A\}\ge e^{-\|h\|_H^2/2}\P\{F\in A\}$ for symmetric $A$, his Corollary 3.4, used in his Theorem 5.1.)

**Lemma 8.2 (spectral bumps).** [proved] Let $B=B_r(\lambda_0)$ with $\rho(B)>0$. (i) If $\lvert\lambda_0\rvert\ge r$, then for every
$\varphi$ the function $h(x)=\operatorname{Re}\bigl(e^{i(\lambda_0\cdot x+\varphi)}\psi(x)\bigr)$,
$\psi(x)=\rho(B)^{-1}\int_Be^{i(\lambda-\lambda_0)\cdot x}d\rho(\lambda)$, lies in $H$ with $\|h\|_H^2=1/(2\rho(B))$, and
$\lvert\psi-1\rvert\le r\lvert x\rvert$, $\lvert\nabla\psi\rvert\le r$, $\lvert\nabla^2\psi\rvert\le r^2$. (ii) If $\lvert\lambda_0\rvert<r$, then
$h_0(x)=\rho(B')^{-1}\int_{B'}\cos(\lambda\cdot x)\,d\rho(\lambda)$, $B'=B_{2r}(0)\supset B$, lies in $H$ with
$\|h_0\|_H^2=1/\rho(B')\le1/\rho(B)$ and $h_0(x)\ge\cos(2r\lvert x\rvert)$ for $2r\lvert x\rvert\le\pi$ (every use below has
$2r\lvert x\rvert\le\frac14$).
*Proof.* $h=h_g$ with $g=\frac1{2\rho(B)}(e^{i\varphi}\mathbf 1_B+e^{-i\varphi}\mathbf 1_{-B})$ (Hermitian; $B\cap(-B)=\emptyset$), using the
symmetry of $\rho$; $\|g\|_{L^2(\rho)}^2=2\rho(B)/(4\rho(B)^2)$. (ii) $g=\mathbf 1_{B'}/\rho(B')$. $\square$

**Lemma 8.3 (a Kac–Rice bound for the number of components).** [proved] Let $m\ge2$, let $F$ be a centred stationary Gaussian
field on $\R^m$ with $C^2$ paths satisfying $(\rho1)$ and $(\rho3)$, let $h\in C^2(\R^m)$ be deterministic, $G=F+h$, and let $O$ be
a bounded open set. Let $(e_1,\dots,e_m)$ be an orthonormal basis, $\mathcal C=\{e\in\mathbb S^{m-1}:\angle(e,e_1)<0.05\}$, and for
$e\in\mathcal C$ let $(f_1(e),\dots,f_m(e))$ be the image of $(e_1,\dots,e_m)$ under the rotation in $\operatorname{span}(e_1,e)$ that
takes $e_1$ to $e=f_1(e)$ (the identity if $e=e_1$). Put $Y_e=(G,\partial_{f_2(e)}G,\dots,\partial_{f_m(e)}G)$, a Gaussian field
with $C^1$ paths. Then
$$\E N(G;O)\ \le\ \sup_{e\in\mathcal C}\int_O\E\bigl[\lvert\det DY_e(x)\rvert\,\big|\,Y_e(x)=0\bigr]\,p_{Y_e(x)}(0)\,dx .$$

*Proof.* This is route (B) of the hostile audit (its §4.7). $N(G;O)$ is measurable: the proofs of Lemmas 3.1 and 3.2 apply
verbatim to $G$, since they use only that $(G,\nabla G)(x)$ has a density bounded uniformly in $x$, which a deterministic shift does
not change. Also $Y_e(x)=Z_e(x)+v_e(x)$ with $v_e=(h,\partial_{f_2}h,\dots,\partial_{f_m}h)$ and
$Z_e(x)=(F,\partial_{f_2}F,\dots,\partial_{f_m}F)(x)\sim N(0,\Sigma_e)$, $\Sigma_e$ non-degenerate ($F(x)\perp\nabla F(x)$ and $(\rho3)$)
and continuous in $e$.
*Step 1 (Sard).* Almost surely $\nabla G\ne0$ on $Z(G)$ (Lemma 3.1 for $G$), so $Z(G)$ is a $C^2$ hypersurface and its Gauss map
$\nu=\nabla G/\lvert\nabla G\rvert:Z(G)\to\mathbb S^{m-1}$ is $C^1$. Fix $e\in\mathcal C$, write $f_j=f_j(e)$. On a component
$\Sigma\subset O$ of $Z(G)$ (compact), a point $p$ maximizing $x\mapsto\langle x,e\rangle$ has $T_p\Sigma\subset e^\perp$, i.e.
$\nabla G(p)\parallel e$, i.e. $Y_e(p)=0$; distinct components give distinct points. At a zero $p$ of $Y_e$, $\nabla G(p)=ge$ with
$g\ne0$; with $H=\nabla^2G(p)$, the matrix of $DY_e(p)$ in the frame $(e,f_2,\dots,f_m)$ has first row $(g,0,\dots,0)$, so
$\det DY_e(p)=g\det(f_i^{\mathsf T}Hf_j)_{i,j\ge2}$, while $d\nu_p(f_j)=\lvert g\rvert^{-1}\sum_{i\ge2}(f_i^{\mathsf T}Hf_j)f_i$. So $p$ is a
non-degenerate zero of $Y_e$ iff it is a regular point of $\nu$. By Sard's theorem (for maps between manifolds of the same
dimension, here $m-1$, $C^1$ suffices), for $\sigma$-a.e. $e$ both $\pm e$ are regular values of $\nu$; for such $e$ every zero of
$Y_e$ in $O$ is non-degenerate and $N(G;O)\le N_{nd}(Y_e;O)$, the number of non-degenerate zeros of $Y_e$ in $O$.
*Step 2 (averaging).* Hence a.s. $N(G;O)\le\sigma(\mathcal C)^{-1}\int_{\mathcal C}N_{nd}(Y_e;O)\,d\sigma(e)$. The functional
$y\mapsto N_{nd}(y;O)$ is lower semicontinuous on $C^1$ (non-degenerate zeros in the open set $O$ persist under $C^1$-small
perturbations, by the inverse function theorem), and $(\omega,e)\mapsto Y_e$ is measurable in $\omega$ and continuous in $e$ with
values in a separable space of $C^1$ maps, hence jointly measurable. Tonelli gives $\E N(G;O)\le\sup_{e\in\mathcal C}\E N_{nd}(Y_e;O)$.
*Step 3 (a Fatou form of Kac–Rice).* Fix $e$, $Y=Y_e$. Let $\psi_\delta\ge0$ be continuous, supported in $B_\delta(0)$, with
$\int\psi_\delta=1$. The area formula for the $C^1$ map $Y$ (Federer, *Geometric Measure Theory*, 1969, 3.2.3 and 3.2.5; in the form
of Azaïs–Wschebor 2009, Proposition 6.1, as quoted by the audit) gives
$\int_O\psi_\delta(Y(x))\lvert\det DY(x)\rvert\,dx=\int\psi_\delta(u)N_u(Y;O)\,du$, $N_u=\#\{x\in O:Y(x)=u\}$, and by Sard
$N_u=N_{nd}(Y;O,u)$ (non-degenerate solutions) for a.e. $u$. As $u\mapsto N_{nd}(Y;O,u)$ is lower semicontinuous at $0$ (inverse
function theorem), $N_{nd}(Y;O)\le\liminf_{\delta\to0}\int_O\psi_\delta(Y(x))\lvert\det DY(x)\rvert\,dx$. Fatou and Tonelli give
$\E N_{nd}(Y;O)\le\liminf_\delta\int_O\int\psi_\delta(u)\Phi_x(u)\,du\,dx$, $\Phi_x(u)=\E[\lvert\det DY(x)\rvert\mid Y(x)=u]\,p_{Y(x)}(u)$.
By Gaussian regression ($(Y(x),DY(x))$ is jointly Gaussian; given $Y(x)=u$, $DY(x)$ is Gaussian with mean affine in $u$ and
covariance independent of $u$, with coefficients continuous in $x$), $\Phi_x(u)$ is continuous in $u$ and bounded for $x\in\bar O$,
$\lvert u\rvert\le1$; dominated convergence gives the limit $\int_O\Phi_x(0)\,dx$. No non-degeneracy of $(Y,DY)$ and no $C^2$ paths
of $Y$ are needed. $\square$

*Alternative (route (A) of the audit; recorded, not used).* If $F$ has $C^3$ paths (e.g. $\int\lvert\lambda\rvert^{6+\delta}d\rho<\infty$,
or $F$ analytic), $Y=(G,\partial_2G,\dots,\partial_mG)$ has $C^2$ paths, and Azaïs–Wschebor (2009), Theorem 6.2, with its hypothesis
(iv) supplied by Proposition 6.5(a) on an exhausting sequence of closed balls, gives the Kac–Rice formula with equality for the
single direction $e_1$. The audit checked these hypotheses against the book (Ch. 6, pp. 163–164 and 169); the book is not in /tmp
here, so this is quoted, not re-checked.

**Theorem 4.** Let $F$ satisfy $(\rho1)$–$(\rho3)$, and let $S$ be a bounded open convex set containing $0$.

(a) [proved] *(Concentration at the origin, logarithmic scale.)* If $\rho(B_r(0))/(r^m\log\frac1r)\to\infty$ as $r\to0$, then
$$\P\{N_S(R;F)=0\}\ \ge\ \P\{\min_{R\bar S}F>0\}\ \ge\ \tfrac14\exp\Bigl(-\frac{C\log R}{\rho(B_{1/(8\rho_SR)}(0))}\Bigr)=e^{-o(R^m)},$$
so, if $\nu>0$, no bound $\P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-c\operatorname{vol}(RS)}$ holds, for any
$\varepsilon\in(0,\nu)$. (For $\varepsilon=\nu$ the event is empty.)

(b) [proved; the Kac–Rice step is Lemma 8.3] *(Concentration in a bounded region.)* Let $m\ge2$, let $F$ have $C^2$
paths (e.g. $\int\lvert\lambda\rvert^{4+\delta}d\rho<\infty$), and suppose that the restriction of $\rho$ to some bounded open set is not
absolutely continuous with a bounded density. Then for **every** $\varepsilon>0$,
$$\lim_{R\to\infty}R^{-m}\log\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}=0 .$$
In particular a lower tail at the volume speed (at any $\varepsilon<\nu$) forces $\rho$ to have a locally bounded density.

(c) [heuristic] *($m=1$.)* If $\rho$ concentrates (in the sense of (b)) at frequencies $\lambda_0\to\lambda_\infty$, the same shift gives
$\P\{N_S(R;F)<(\lvert\lambda_\infty\rvert/\pi+\varepsilon)\operatorname{vol}(RS)\}\ge e^{-o(R)}$: the shifted process has about
$\lvert\lambda_0\rvert/\pi$ zeros per unit length. This contradicts a speed-$R$ lower tail only if $\lvert\lambda_\infty\rvert<\pi\nu$.

*Proof of (a).* Let $r=1/(8\rho_SR)$, so $\lvert\lambda\cdot x\rvert\le\frac14$ for $\lambda\in B_{2r}(0)$, $x\in R\bar S$, and $h_0\ge\cos\frac14>0.96$
on $R\bar S$ (Lemma 8.2(ii) with $\lambda_0=0$). As in Proposition D of item (11): $\E\sup_{[0,1]^m}\lvert F\rvert<\infty$, Borell–TIS on each of the
$\le(2\rho_SR+2)^m$ unit cubes meeting $R\bar S$ and a union bound give $H\le C\sqrt{\log R}$ with $\P\{\sup_{R\bar S}\lvert F\rvert\le H\}\ge\frac12$.
With $h=(2H/0.96)h_0$, $F+h\ge H>0$ on $R\bar S$ on that event, and Lemma 8.1 with $E=\{\min_{R\bar S}w>0\}$ gives the bound with
$\|h\|_H^2\le C\log R/\rho(B_{2r}(0))\le C\log R/\rho(B_r(0))$. $\square$

*Examples (consistency with item (11)).* For $q_\beta=(1+\lvert x\rvert^2)^{-\beta/2}$, $\frac m2<\beta\le m$, the spectral density
$\lvert\hat q_\beta\rvert^2$ behaves like $\lvert\lambda\rvert^{2\beta-2m}$ ($\beta<m$) or $\log^2\frac1{\lvert\lambda\rvert}$ ($\beta=m$) at $0$, so
$\rho(B_r(0))\asymp r^{2\beta-m}$ or $r^m\log^2\frac1r$, and (a) gives exactly the bounds $\frac14e^{-CR^{2\beta-m}\log R}$ and
$\frac14e^{-CR^m/\log R}$ of the sharpness statement of item (11). (a) is that argument written spectrally; no novelty is claimed for
it. Its hypothesis is a little stronger than "unbounded density at $0$"; (b) removes the logarithm at the price of Kac–Rice and of
proving "few components" instead of "no component".

*Proof of (b).* *Reduction.* If $\rho|_{B_\Lambda(0)}$ has no bounded density, then $\sup_{r\le1,\lvert\lambda\rvert\le\Lambda}\rho(B_r(\lambda))/\lvert B_r\rvert=\infty$
(otherwise $\rho\le M\,d\lambda$ on $B_\Lambda(0)$ by Besicovitch covering and Lebesgue differentiation), and covering $B_{r'}(\lambda)$ by $C_m(r'/r)^m$ balls of radius $r$ shows
$M_{\Lambda+1}(r)\ge C_m^{-1}\sup_{r\le r'\le1,\lvert\lambda\rvert\le\Lambda}\rho(B_{r'}(\lambda))/\lvert B_{r'}\rvert\to\infty$ as $r\to0$.
Given $R$, put $r=c_1/R$, $c_1=1/(80\rho_S)$, and pick $\lvert\lambda_0\rvert\le\Lambda+1$ with
$\rho(B_r(\lambda_0))\ge\frac12M_{\Lambda+1}(r)\lvert B_r\rvert$. Let $A\ge1$ (fixed below) and $h=A\,h_*$, where $h_*=h_0/0.9$ if
$\lvert\lambda_0\rvert<r$ and $h_*=$ the $h$ of Lemma 8.2(i) otherwise. Then
$\|h\|_H^2\le3A^2/(M_{\Lambda+1}(c_1/R)\,\omega_mc_1^mR^{-m})=o(R^m)$ for fixed $A$. By Lemma 8.1 with
$E_\varepsilon=\{N(\cdot\,;RS)<\varepsilon\operatorname{vol}(RS)\}$ (measurable for the completed laws of $F$ and $F+h$: Lemma 3.2 is
stated for $F-\ell$, but its proof applies verbatim to $F+h$, since the density bound for $(F+h,\nabla(F+h))(x)$ is unchanged by the
shift) it suffices to show
$\P(F+h\in E_\varepsilon)\ge\frac12$ for one $A=A(\varepsilon,F,S,\Lambda)$ and all large $R$; by Markov's inequality it suffices that
$$\E N(F+h;RS)\le\delta(A)\operatorname{vol}(RS),\qquad\delta(A)\to0\ (A\to\infty),\ \text{uniformly in }R\ge R_0(A)\text{ and }\lvert\lambda_0\rvert\le\Lambda+1.\qquad(\ast)$$

*Proof of $(\ast)$.* Take coordinates with $e_2=\lambda_0/\lvert\lambda_0\rvert$ (any $e_2$ if $\lambda_0=0$) and $e_1\perp e_2$ ($m\ge2$),
let $G=F+h$, and let $\mathcal C$, $f_j(e)$, $Y_e$, $Z_e$, $v_e$, $\Sigma_e$ be as in Lemma 8.3 and its proof, in these coordinates. By Lemma 8.3
with $O=RS$ it suffices to bound $\int_{RS}\E[\lvert\det DY_e\rvert\mid Y_e=0]\,p_{Y_e(x)}(0)\,dx$ by $\delta(A)\operatorname{vol}(RS)$,
uniformly in $e\in\mathcal C$. Fix $e$ and write $f_j=f_j(e)$; the rotation has angle $<0.05$, so $\angle(f_j,e_j)<0.05$ for every $j$.
By continuity of $e\mapsto\Sigma_e$ on $\bar{\mathcal C}$, $\|\Sigma\|:=\sup_e\|\Sigma_e\|<\infty$ and
$p_{Y_e(x)}(0)=p_{Z_e}(-v_e(x))\le c\,e^{-\lvert v_e(x)\rvert^2/(2\|\Sigma\|)}$ with $c$ independent of $e$. On $\{Y_e=0\}$,
$\lvert\det DY_e\rvert=\lvert\partial_{f_1}G\rvert\,\lvert\det(\partial_{f_i}\partial_{f_j}G)_{i,j\ge2}\rvert$ (Step 1 of Lemma 8.3); given
$Z_e(x)=-v_e(x)$, $\partial_{f_1}F$ has mean linear in $(\partial_{f_j}h)_{j\ge2}$ and $\nabla^2F$ (independent of $\nabla F$, since $K$ is
even) has mean linear in $h$, with covariances bounded uniformly in $e$. Hence
$\E[\lvert\det DY_e\rvert\mid Y_e=0]\le C(1+\lvert\nabla h\rvert)(1+\lvert h\rvert+\lvert\nabla^2h\rvert)^{m-1}$, $C$ independent of $e$.

Case $\lvert\lambda_0\rvert\le1/(8\rho_SR)$ (this includes $\lvert\lambda_0\rvert<r$): the phase $\lambda_0\cdot x+\varphi+\arg\psi$ (with
$\varphi=0$) stays in $[-0.2,0.2]$ on $R\bar S$, so $h\ge0.9A$ there, $p_{Y_e(x)}(0)\le ce^{-0.4A^2/\|\Sigma\|}$, and the integrand is
$\le C(1+A(\Lambda+2)^2)^me^{-0.4A^2/\|\Sigma\|}$.
Case $\lvert\lambda_0\rvert>1/(8\rho_SR)$ (then $r\le\lvert\lambda_0\rvert/10$): write $e^{i(\lambda_0\cdot x+\varphi)}\psi=a+ib$, $a^2+b^2\ge0.9$.
Then $h=Aa$, $\nabla h=A(-b\lambda_0+O(r))$, $\lvert\nabla h\rvert\le A(\lvert\lambda_0\rvert+r)$,
$\lvert\nabla^2h\rvert\le A(\lvert\lambda_0\rvert^2\lvert a\rvert+2\lvert\lambda_0\rvert r+r^2)$. Let $t=\sqrt{4m\|\Sigma\|\log A}/A$. On
$\{\lvert a\rvert\ge t\}$ the integrand is $\le C(1+A(\Lambda+2)^2)^mA^{-2m}$. On $X_2=\{\lvert a\rvert<t\}$ we have $\lvert b\rvert\ge0.9$
and, as $\langle e_2,f_2\rangle\ge\cos0.05$, $\lvert\partial_{f_2}h\rvert\ge A(0.9\cos(0.05)\lvert\lambda_0\rvert-r)\ge0.7A\lvert\lambda_0\rvert$; so for
$R\ge R_0(A)$ (so that $Ar\le1$) the integrand is
$\le C(1+A\lvert\lambda_0\rvert)e^{-0.24A^2\lvert\lambda_0\rvert^2/\|\Sigma\|}(1+C\sqrt{\log A})^{m-1}\le C'(\log A)^{(m-1)/2}$. Finally
$\operatorname{vol}(X_2)\le C_St\operatorname{vol}(RS)$ (this does not involve $e$): on each line parallel to $e_2$ the phase
$\Theta=\lambda_0\cdot x+\varphi+\arg\psi$ has derivative in $[0.89,1.11]\lvert\lambda_0\rvert$, the chord has length $\le Rd_S$, and per
period $2\pi$ of $\Theta$ the set $\{\lvert\cos\Theta\rvert<\tau\}$, $\tau=t/0.95$, has $\Theta$-length $4\arcsin\tau\le2\pi\tau$; with
$1/\lvert\lambda_0\rvert<8\rho_SR\le8d_SR$ this gives $\le Ct\,Rd_S$ per chord, and $C_S=Cd_S^m/\operatorname{vol}S$.
Altogether $(\ast)$ holds with $\delta(A)=C(F,m,S,\Lambda)\bigl((\log A)^{m/2}/A+A^{-m}\bigr)$, uniformly in $e\in\mathcal C$. $\square$

**Relation to the literature: special cases of (b).** [proved, as deductions from the cited statements, checked against the
sources in /tmp]
* *Critical-point holes (Hegde, arXiv:2612.12353, December 2026).* A compact component $\Sigma$ of $Z(F)$ contained in $RS$ bounds
  $\operatorname{int}\Sigma\subset\operatorname{conv}\Sigma\subset RS$ (Jordan–Brouwer, as in Lemma 7.4a), $F=0$ on
  $\Sigma=\partial\operatorname{int}\Sigma$, and a.s. $F\not\equiv0$ on $\operatorname{int}\Sigma$; so $F$ has an interior extremum, hence a
  critical point, in $RS\subset B(0,\rho_SR)$. Thus $\{\nabla F\ne0\text{ on }B(0,\rho_SR)\}\subset\{N_S(R;F)=0\}$ a.s., and
  $\P\{N_S(R;F)=0\}\ge p_{\rho_SR}$ in Hegde's notation ($p_R=\P\{\nabla f\ne0\text{ on }B_R\}$, $I_R=-\log p_R$). His Theorem 1.3:
  if the spectral measure is symmetric and $s$-Ahlfors regular ($cr^s\le\mu(B(\xi,r))\le Cr^s$ for $\xi\in E$, $r\le r_0$), with
  compact support $E$ spanning $\R^m$, and either (A) $0\in E$ or (B) a transversality condition (which holds when $s>1$ or $E$ lies on
  a sphere centred at $0$), then $cR^s\le I_R\le CR^s(\log R)^{m+1}$ for large $R$. For $s<m$ such a measure is singular (its ratio
  $\mu(B(\xi,r))/r^m\ge cr^{s-m}\to\infty$ on $E$), so these fields satisfy the hypotheses of (b), and Hegde's theorem gives
  $\P\{N_S(R;F)=0\}\ge e^{-R^{s+o(1)}}$: a special case of (b), with a rate and for the smaller event $\{N_S=0\}$.
* *The planar random-wave class (Lakshmi Priya, arXiv:2012.10302; AIHP 62 (2026)).* Her Theorem 1.8: for $m=2$ and a spectral
  probability measure on $\mathbb S^1$ with density $\psi>0$ (with respect to the uniform measure) and $\sqrt\psi\in C^5(\mathbb S^1)$,
  $\P\{N_R/\pi R^2\le\kappa\}\ge e^{-C_\kappa R}$ for every small $\kappa>0$ ($N_R$ the number of components in the disc of radius
  $R$). The spectral measure is singular, so this is again a special case of (b); the shift cost of the monochromatic-wave bullet
  below (cap mass $\asymp R^{-1}$, as $\psi$ is bounded below) gives the same rate $e^{-C_\varepsilon R}$.
* So (b) is new, as far as we can tell, only **in this generality**: every $\rho$ whose restriction to some bounded open set has no
  bounded density, $m\ge2$, with no structure assumed on the singular part; for Ahlfors-regular spectra with $s<m$ and for the planar
  random-wave class the known results are stronger.

**Consistency and gaps.** [proved, as statements about the results above]
* Theorem 1 needs (CM), which implies a bounded density (Proposition 2(c)); Theorem 4(b) shows that for $m\ge2$ and $C^2$ fields a
  locally bounded density is necessary for the volume speed. Between the two: densities that are bounded but not in the amalgam class
  (Proposition 2(d)), and densities locally bounded but unbounded at infinity ("escaping mass": $M_\Lambda$ bounded for every $\Lambda$,
  $\sup_\lambda$ infinite). Neither direction is decided there.
* $m=1$: BDFZ20 Proposition 1.3 (bounded continuous density $\Rightarrow$ speed $R$) is consistent with (c); Feldheim–Feldheim–Lakshmi
  Priya (arXiv:2303.14808) show, for spectral measures supported on $\pm[B,A]$, a change of the undercrowding behaviour at $\eta=B/\pi$,
  which is the threshold $\lvert\lambda_\infty\rvert/\pi$ of (c) in another guise. Spectral measures with atoms (e.g. $\cos$-type
  components) are the extreme case of (b)/(c).
* For the band-limited limit fields $F_\alpha$, $\alpha<1$, the density is bounded and Theorem 1 applies; for the monochromatic wave
  ($\alpha=1$) the spectral measure is singular, so Theorem 4(b) **does** apply to it in $d\ge2$, if $C^2$ — it does: the random wave
  is analytic. Hence for the monochromatic random wave on $\R^d$, $d\ge2$, $\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}=e^{-o(R^d)}$
  for every $\varepsilon>0$ [proved: Theorem 4(b) with Lemma 8.3; route (A) also applies, the field being analytic]; the cost of
  the shift is $\asymp A^2R^{d-1}$ (a cap of radius $1/R$ on the sphere $\lvert\lambda\rvert=1$ has mass $\asymp R^{1-d}$), so the lower
  tail is at least $\frac14e^{-C_\varepsilon R^{d-1}}$. For $d=2$ this is Lakshmi Priya's Theorem 1.8, which with her Theorem 1.6
  shows that the speed $R$ is sharp there, so for $d=2$ it is weaker than her result; in every $d\ge2$, Hegde's Theorem 1.3 ($E$ the
  unit sphere, $s=d-1$, where his upper bound improves to $I_R\le CR^{d-1}\log R$) gives $\P\{N_S(R;F)=0\}\ge e^{-CR^{d-1}\log R}$
  by the critical-point argument above. No novelty is claimed for this consequence.

## 9. Credit (task 6): proposed wording. Nothing here has been put into the sheet or the paper.

Version 2: §9.2–§9.4 adopt the hostile audit's replacement texts (its §7.2–§7.4) with the numbering $(N)$, $(N+1)$, $(N+2)$
(N095 item (15) is taken; the coordinator renumbers when recording), $C^2$ paths in $(N+2)$(b) (Lemma 8.3), and the credits to
Hegde (arXiv:2612.12353, proposed key Heg26, a new bibliography entry) and Lakshmi Priya ([Pri26] in the sheet, [LP26] in the
paper) supplied by the coordinator and checked against the sources (§6.2, §8).

### 9.1 Verdicts on the recorded items

* **Item (1)** (planar $q*W$, (W1)–(W3), speed $R^2$). The lower-tail inequality is reproved completely by Theorem 1 + Proposition 2(a)
  (V1), with prefactor 1; under weaker hypotheses Theorem 1 gives the bound for every $\kappa<\nu(\ell)\in[0,\infty]$ (§5.1). The
  *result* stays **new as far as we can tell** (no source states a volume-speed lower tail for a non-eigenfunction field in $m\ge2$;
  RV19, BMR20, BMW19 and McAuley state weaker speeds or list it as open; Hegde treats critical-point holes, not nodal counts). The
  *method* of the shorter proof is the lower-deviation half of NS09, with a restriction estimate of a known kind (Lakshmi Priya's
  Lemma 5.1, Hegde's Lemma 4.1), so the credit line should say that the lower tail also follows from it. The paper's own proof
  (BDFZ scheme) is correct as recorded and is still the one whose finite-range decomposition feeds items (3)–(6).
* **Item (8)** (Kostlan, every $m\ge1$, speed $n^{m/2}$). The lower-tail inequality is reproved completely by Theorem 3 (V8), with every
  level and every open $U\subset\mathbb S^m$ in addition; the optimality statements of (8) are not reproved. Result: **new as far as we
  can tell for $m\ge2$** (unchanged); method of the shorter proof: NS09's lower-deviation step plus the standard mean-value
  inequality at scale $n^{-1/2}$ (Lemma K), which plays the role that the restriction estimates of Lakshmi Priya and Hegde play for
  stationary fields.
* **Item (11)** ($\R^m$, every level, $\beta>m$). The lower-tail inequality at every level is reproved completely (V11); the existence and
  positivity of $\nu(\ell)$, McAuley's almost-sure law, and the sharpness statement are not (Theorem 4(a) reproduces the sharpness bounds by
  the same argument as Proposition D; Hegde's lower bounds for critical-point holes use the same Cameron–Martin shift, his Theorem 5.1).
  Result: **new as far as we can tell** (unchanged), with the same qualification as (1).
* No recorded item is shown to be **known**; none of the recorded proofs is shown to be wrong.

### 9.2 Proposed credit sentences (sheet style)

For (1), to follow "(1) is new as far as we can tell when the covariance is not compactly supported; ...":
> The lower tail in (1) also follows from the lower-deviation half of the argument of \cite{NS09} (Gaussian isoperimetry in the
> Cameron--Martin space), as we noticed after (1) and (11) were verified. Suppose $\sum_{k\in\Z^m}\sup_{k+[0,1]^m}|h|^2\le C\|h\|^2_H$
> for $h$ in the Cameron--Martin space $H$; this holds for $q*W$ whenever $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$, in particular
> under (W2). Then a shift of Cameron--Martin norm $s\sqrt{\operatorname{vol}(RS)}$ exceeds $\mu$ in sup norm on only a small fraction
> of the tiles. On the remaining tiles every component witnessed by a connected open set $V$, with $|F|>\mu$ on $\partial V$ and
> values above $\mu$ and below $-\mu$ in $V$, survives. With a reverse-Markov bound for the witnessed count truncated per tile,
> this gives speed $\operatorname{vol}(RS)$ at every level. In \cite{NS09} this step goes through an exceptional set that uses
> the eigenfunction property; for the lower tail alone the exceptional set is not needed. The route uses no finite-range
> approximation and no rate of decay of correlations, although the condition forces a bounded spectral density. The condition is
> a restriction estimate of a known kind (compare \cite[Lemma 5.1]{Pri26} and \cite[Lemma 4.1]{Heg26}), and \cite{Heg26} uses an
> argument of the same architecture, with Gaussian concentration, for critical-point holes. No new method is claimed for the route.

Keep the second instruction of version 1: replace "the new ingredients are the stability lemma and the Borell--TIS bound" by
"the new ingredients of the paper's proof are ...".

For (8), after "(8) is new for $m\ge2$ as far as we can tell: ...":
> The lower tail in (8) also follows, for every level and every open subset of $\mathbb S^m$, from the lower-deviation half of the
> argument of \cite{NS09}, as we noticed after (8) was verified. The ingredients are Gaussian isoperimetry for the Bombieri norm;
> the standard mean-value inequality at scale $n^{-1/2}$, which bounds the sum of $\sup|P|^2$ over separated cells of size
> $n^{-1/2}$ by a constant times $\|P\|_B^2$, uniformly in $n$ (it plays the role of the restriction estimates of
> \cite[Lemma 5.1]{Pri26} and \cite[Lemma 4.1]{Heg26} for stationary fields); and the local convergence of $f_n$ to the
> Bargmann--Fock field. That route does not use the white-noise representation, the cut-off or the complexified kernel bounds,
> which remain needed for (10). No new method is claimed for it.

(If a citation is wanted for the mean-value inequality, Gayet–Welschinger, J. London Math. Soc. 90 (2014) 105–120, as quoted in
Welschinger's survey, Proposition 2.8, per the audit; it would need a bibliography entry.)

For (11), after "... the consequence for the component count: $\beta>m$ is sharp in (11), and $\beta>2$ cannot be replaced by $\beta\ge2$ in (1).":
> As for (1), the lower tail in (11) also follows from the lower-deviation half of the argument of \cite{NS09}, as we noticed after
> (1) and (11) were verified. That route needs only (W3), $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$ and
> $\int|\lambda|^{2+2\alpha}|\hat q(\lambda)|^2d\lambda<\infty$ for some $\alpha>\frac m{m+1}$. Under these weaker hypotheses it
> gives the bound for every $\kappa<\nu(\ell)\in[0,\infty]$ in place of $\nu(\ell)-\varepsilon$; the facts $0<\nu(\ell)<\infty$ are
> proved under (W1$_m$)--(W3). Its key estimate is a restriction estimate of a known kind (compare \cite[Lemma 5.1]{Pri26} and
> \cite[Lemma 4.1]{Heg26}). No new method is claimed for it. The shift argument behind the sharpness statement is also used by
> \cite{Heg26} (Theorem 5.1 there) for lower bounds on critical-point holes.

For the "Previous results" bullet "$m\ge2$, general stationary fields: weaker bounds", no change is proposed (it describes the literature,
which is accurate as written).

### 9.3 Proposed remark for the introduction of `paper/nodal-concentration-bf`

The audit's replacement text (its §7.3), with one added sentence on restriction estimates; the paper's key for Lakshmi Priya is
[LP26], and Hegde would be a new entry.

> *An alternative route to the lower tail.* After this paper was written we noticed that Theorem 1.1 also follows from the
> lower-deviation half of the argument of Nazarov and Sodin \cite{NS09} for random spherical harmonics, namely Gaussian
> isoperimetry in the Cameron--Martin space. In \cite{NS09} that step is combined with the lower semicontinuity of the count
> outside an exceptional set, which relies on the eigenfunction property (it excludes small components). For the lower tail alone
> no exceptional set is needed. Count only the components of $Z(F)$ that are witnessed by a connected open set $V$ with $|F|>\mu$
> on $\partial V$ and with $F$ taking values above $\mu$ and below $-\mu$ in $V$; such components survive every perturbation of sup
> norm at most $\mu$. For suitable $\mu$ and tile size, the witnessed count truncated per tile has mean at least
> $(\nu-\varepsilon/4)\operatorname{vol}(RS)$. So by reverse Markov the set where it is at least $(\nu-\varepsilon/2)\operatorname{vol}(RS)$
> has probability bounded below. If $\sum_k\sup_{k+[0,1]^2}|h|^2\le C\|h\|_H^2$ on the Cameron--Martin space, which for $F=q*W$
> holds whenever $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$ and in particular under (W2), then a shift of Cameron--Martin norm
> $s\sqrt{\operatorname{vol}(RS)}$ exceeds $\mu$ in sup norm on few tiles, and isoperimetry gives the bound
> $e^{-c\operatorname{vol}(RS)}$. Restriction estimates of this kind are known (compare \cite[Lemma 5.1]{LP26} and
> \cite[Lemma 4.1]{Heg26}, where one is used in the same way for critical-point holes). This route uses no finite-range
> truncation, works at every level and in every dimension, and, with the mean-value inequality for the Bombieri norm in place of
> the Cameron--Martin condition, also gives the lower tail for Kostlan's ensemble at speed $n^{m/2}$. We keep the proof below
> because its finite-range decomposition is the one we use for the upper tail.

(Checked in version 1: §7 of the paper, "The upper tail", works with the truncation $F_r$, the remainder $G_r$ and the stability
lemma.)

### 9.4 Proposed sheet text for Theorems 1, 3, 4 (to be recorded only after audit, per `targets/ROLES.md`)

> (N) *Lower tail under a Cameron--Martin condition.* Let $F$ be a centred stationary Gaussian field on $\R^m$, $m\ge1$, whose
> spectral measure $\rho$ satisfies $\int|\lambda|^{2+2\alpha}d\rho<\infty$ for some $\alpha>\frac m{m+1}$ and is not supported on a
> linear hyperplane. Let $H$ be its Cameron--Martin space, and suppose $\sum_{k\in\Z^m}\sup_{k+[0,1]^m}|h|^2\le C_{CM}\|h\|_H^2$ for
> $h\in H$. This condition holds:
>
> * for $q*W$ when $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$;
> * when $\rho$ has a density $p$ with $\sum_{j\in\Z^m}\operatorname{ess\,sup}_{j+[0,1)^m}p<\infty$, for instance
>   $p\le C(1+|\lambda|)^{-m-\eta}$, or $p$ bounded with compact support.
>
> It implies that $\rho$ has a bounded density, and it does not follow from that.
>
> For $\ell\in\R$ let $\nu(\ell)=\sup_{t>0}t^{-m}\E N(F-\ell;(-\frac t2,\frac t2)^m)\in[0,\infty]$. Then for every $\ell$, every
> $\kappa<\nu(\ell)$ and every bounded open convex $S\ni0$ there are $c=c(\kappa,\ell,F)>0$, not depending on $S$, and
> $R_0=R_0(\kappa,\ell,F,S)$ with
> $\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for $R\ge R_0$.
>
> In particular, consider the limit fields of the band-limited ensembles of \cite{BMW19} (spectral measure uniform on
> $\{\alpha\le|\lambda|\le1\}$, $0\le\alpha<1$, $d\ge2$). The number of their nodal domains lying in $B(R)$ satisfies the nodal
> lower concentration property of \cite{BMW19}, with an exponentially small bound. (The number of nodal domains in $B(R)$ lies
> between the numbers of nodal components in $B(R)$ and in $B(R+1)$.)
>
> (N+1) *Kostlan's ensemble: every level and every open set.* Let $f_n$ be as in (8). Let $\nu_{BF}(\ell)$ be the constant
> $\nu(\ell)$ of (N) for the Bargmann--Fock field on $\R^m$, so $\nu_{BF}(0)=\nu_{BF}$, and let $N(f_n-\ell;U)$ be the number of
> components of $\{f_n=\ell\}$ contained in $U$. For every $m\ge1$, $\ell\in\R$, non-empty open $U\subset\mathbb S^m$ and
> $\kappa<\nu_{BF}(\ell)$ there are $c=c(\kappa,\ell,m)>0$ and $n_0=n_0(\kappa,\ell,m,U)$ with
> $\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)n^{m/2}\}\le e^{-c\operatorname{vol}(U)n^{m/2}}$ for $n\ge n_0$.
>
> (N+2) *The spectral density must be bounded.* Let $F$ satisfy $(\rho1)$--$(\rho3)$ of \cite{NS16}, and let $S$ be a bounded open
> convex set containing $0$.
>
> (a) If $\rho(B_r(0))/(r^m\log\frac1r)\to\infty$ as $r\to0$, then
> $\P\{N_S(R;F)=0\}\ge\frac14\exp\bigl(-C\log R/\rho(B_{c/R}(0))\bigr)=e^{-o(R^m)}$, with $c=c(S)$.
>
> (b) Suppose $m\ge2$, $F$ has $C^2$ paths, and the restriction of $\rho$ to some bounded open set is not absolutely continuous
> with a bounded density. Then $R^{-m}\log\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}\to0$ for every $\varepsilon>0$.
>
> Credit: (N) and (N+1) are the lower-deviation half of the argument of \cite{NS09}. New as far as we can tell is the observation
> that, for the lower tail alone, no exceptional set is needed (witnessed components, truncation per tile, a reverse-Markov bound
> for the mean), so that the argument applies to fields that are not eigenfunction fields; the same route gives the shorter proof
> of (13). The Cameron--Martin condition is a restriction estimate of a known kind (compare \cite[Lemma 5.1]{Pri26} and
> \cite[Lemma 4.1]{Heg26}), and \cite{Heg26} uses an argument of the same architecture, with Gaussian concentration, for
> critical-point holes; no novelty is claimed for the condition or the method. The resulting statements are new as far as we can
> tell beyond (1), (8), (11) and (13). Examples are the band-limited limit fields, for which \cite{BMW19} state that even the nodal
> lower concentration property is not known, and (N+1) for $\ell\ne0$ or $U\ne\mathbb S^m$. For $m=1$, level $0$ and a bounded
> continuous spectral density, the volume-speed lower tail is due to \cite{BDFZ20}. The mean-value inequality for the Bombieri
> norm used in (N+1) is standard. (N+2)(a) is the shift argument of the sharpness part of (11) (see also \cite{FFM26}); no novelty
> is claimed. (N+2)(b) is new as far as we can tell in this generality (every $\rho$ whose restriction to some bounded open set
> has no bounded density, $m\ge2$). Special cases are known with rates: a compact component of $Z(F)$ contained in $RS$ bounds a
> domain in $RS$ on which $F$ has an interior extremum, so $N_S(R;F)=0$ whenever $\nabla F$ has no zero in a ball containing $RS$,
> and \cite[Theorem 1.3]{Heg26} bounds the probability of the latter below by $e^{-R^{s+o(1)}}$ for symmetric, compactly
> supported, $s$-Ahlfors-regular spectral measures spanning $\R^m$ under its conditions (A) or (B), which for $s<m$ have no
> bounded density; for $m=2$ and spectral measures on the unit circle with a positive density whose square root is $C^5$,
> \cite[Theorem 1.8]{Pri26} gives $\P\{N_R/\pi R^2\le\kappa\}\ge e^{-C_\kappa R}$ for every small $\kappa>0$.

Notes on this text:

* Bibliography: NS09, NS16, Pri26, BMW19, BDFZ20 and FFM26 exist in the sheet's bibliography (the audit checked all but Pri26;
  Pri26 checked here). Heg26 (A. Hegde, *Critical point holes in smooth Gaussian fields*, arXiv:2612.12353, 2026) is a new entry.
  The paper (`paper/nodal-concentration-bf`) has NS09 and LP26 but no Hegde entry.
* The monochromatic-wave sentence that version 1 had in (17)(b) is dropped: for $d=2$ it is weaker than Lakshmi Priya's sharp
  result, and in every $d\ge2$ Hegde's Theorem 1.3 (sphere clause) gives $\P\{N_S(R;F)=0\}\ge e^{-CR^{d-1}\log R}$ (§8).
* "Not depending on $S$" in (N) is Theorem 1's $c$ (the audit confirmed the bookkeeping).

## 10. Open points and limits of this note

* Theorem 4(b) has no rate; for general singular $\rho$ even the order of $-\log\P$ is open here (Hegde's Theorem 1.3 gives it,
  up to logarithms and for the smaller event $\{N_S=0\}$, for Ahlfors-regular spectra). Route (A) for the Kac–Rice step (under
  $C^3$) is recorded in §8 but not used; Lemma 8.3 (route B) needs $C^2$ only.
* Gaps between Theorem 1 and Theorem 4: bounded densities outside the amalgam class (Proposition 2(d)); locally bounded densities with
  mass escaping to infinity; $m=1$ with $\lvert\lambda_\infty\rvert\ge\pi\nu$.
* The upper tail is untouched: the upper-deviation half of NS09 needs the uniform semicontinuity off an exceptional set, and that is
  exactly where small components enter (NS16 §1.6.3, Sodin's Question 7).
* Remark 7.3 (trigonometric) is a sketch; Remark 7.5 (band-limited ensembles on manifolds) is a sketch conditional on two inputs
  whose published forms were not checked.
* Literature: OpenAlex was unavailable on the first pass, a thesis of Lakshmi Priya was not located, and the published (AIHP)
  version of her paper was not re-read (arXiv v1 only, numbering checked by compiling the source); Hegde's paper was read in its
  arXiv source; the 2014 Gayet–Welschinger paper was not re-read (the hostile audit checked Welschinger's survey); the Semantic
  Scholar screen is by title and abstract only.
