**STATUS: PARTIAL**

Version 2 (04:45 AM PST, Mon Dec 21 2026): applies exactly the required fixes F1–F3 of `audit_hostile_A.md` §1, in the audit's wording; nothing else changed (version 1: md5 `16cc21d1…`, 681 lines). F1: the dependency sentence of §11 (Theorem B′\_K) and ledger row 12. F2: $\mathcal G^{(1)}$ is $(\frac32)^mA_{\mathcal G}$-admissible in (12.4), and $\theta_{\rm E}$, $C_{\rm E}$ are evaluated at $(\frac32)^mA_{\mathcal G}$ in (E1$_1$) and (s1$_m$) of 12.7. F3: §2 literature (arXiv:2501.10226 by Ancona, Gass, Letendre and Stecconi; Rivera–Vanneuville alone for "not known"; McAuley added).

(a) is proved, (b) is proved for $m=2$, and (c) is proved for every $m\ge3$ at speed $\sqrt n$; (b) for $m\ge3$ is proved only at the slower speed
$n^{m/(2(m-1))}$, and the full speed is reduced to one explicit missing lemma. For Kostlan's ensemble $f_n$ on $\mathbb S^2$:
$\mathbb P\{N(f_n)>(\nu_{BF}+\varepsilon)4\pi n\}\le Ce^{-c\sqrt n}$ (Theorem A₊) and, at the full speed, $\mathbb P\{N^{\ge\delta}(f_n)>(\nu_{BF}+\varepsilon)4\pi n\}\le Ce^{-cn}$ (Theorem B′\_K). The planar
argument extends to all dimensions: for every $m\ge2$, $\mathbb P\{N(f_n)>(\nu_{BF}+\varepsilon)V_n\}\le Ce^{-c\sqrt n}$, $V_n=\operatorname{vol}(\mathbb S^m)n^{m/2}$ (Theorem C, so $s_m=\frac12$ in (c)). For
$m\ge3$, $\mathbb P\{N^{\ge\delta}(f_n)>(\nu_{BF}+\varepsilon)V_n\}\le C\exp(-cn^{m/(2(m-1))})$ (Theorem B″; $n^{3/4}$ for $m=3$), short of the requested $n^{m/2}$. The full speed is reduced to Lemma U\_K^{(k)}
(exponential joint tails for the component counts of the $k$-dimensional Kostlan ensemble in separated boxes of size $O(n^{-1/2})$, $2\le k\le m-1$). For $m=3$ this is the same lemma that
would give (a) at speed $n$ for $m=2$, i.e. the Kostlan analogue of the open Lemma U. The new Kostlan-specific inputs replace the stationarity of the Bargmann–Fock field in the
mechanism of [CB] Theorems B, B′. They are Lemma K (a bound, uniform in $n$, for the complexified Kostlan kernel in centred gnomonic charts) and Lemma N (uniform complex suprema
and joint densities), which feed Propositions E\_K, J\_K, J\_K^mix and Lemma 9.7. The means come from the global NS16 asymptotics plus a frame bound, with no per-cell local limit. For
$m\ge3$ we add a face recursion over pieces of great $k$-spheres and a $k$-dimensional Lemma T. As far as our short searches show, all four theorems are new. Theorems C and B″ are
written as lists of changes to the $m=2$ proofs, and their checking is lighter than for $m=2$.

(Saves: 03:09, 03:16, 03:28, final 03:36 AM PST, Mon Dec 21 2026.)

# kostlan-upper-tail (N095(b), upper tail) — Constructor A

Curated by Paata Ivanisvili

Tags as in `targets/ROLES.md`: [proved] (full proof written here; audit pending), [conditional on X], [numerical] (evidence only), [failed].
[CB] = `targets/nodal-concentration-bf/constructor_B.md`, [KL] = `targets/kostlan-lower-tail/constructor_A.md` (see §1).

## Claims ledger

| # | Claim | Tag | Depends on |
|---|---|---|---|
| 1 | Lemma K: $\max(\lvert z\cdot\bar z'\rvert^n,\lvert z\cdot z'\rvert^n)\le e^{6\rho^2}e^{-n\delta^2/8}$ in centred charts, $n\ge100\rho^2$ (§4) | [proved; new] | — |
| 2 | Lemma N: (N1) $\mathbb E\Psi^*\le m_*(\rho)$; (N2) joint Borell–TIS tails of complex suprema; (N3) joint densities of $(P_j,\nabla P_j)$ at separated centres (§5) | [proved; new] | 1, (3.4), Borell–TIS, Cauchy, Weyl/Schur |
| 3 | Proposition E\_K: joint exponential moments of zeros on admissible families of arcs of length $\le n^{-1/2}$ (§6) | [proved] | 1, Jensen's formula, Borell–TIS, Gershgorin |
| 4 | Lemma 6.1: the coarse arcs of the cell boundaries are $A_*$-admissible, $A_*$ absolute ($m=2$) (§6) | [proved] | [KL] (8.1), (3.7) |
| 5 | Proposition J\_K: joint tails $\prod C_Je^{-c_J\sqrt{k_j}}$ for box counts at separated centres ($m=2$) (§7) | [proved] | 2, [CB] Lemma T and Lemma C, [KL] 10.2 |
| 6 | Corollary 8.2′, Lemmas 10.1′, 10.2′: uniform one-cell estimates in centred charts (§8) | [proved; transplanted] | (3.5), [KL] 7.3, 9.3, 10.1, 10.2 |
| 7 | (9.1)–(9.3): decomposition, stability, truncation inequality (§9) | [proved] | 4, [KL] 8.3, 8.4, 9.1, 9.2, [CB] (8.2) |
| 8 | Lemma 9.4: $\mathbb E\tilde X_j\le\mathbb EN(f;\operatorname{int}C_j)+O(s)+M\,\mathbb P\{\cdots\}$ ($m=2$) (§9) | [proved] | 3, 5, (3.5), [KL] 9.6 |
| 9 | Lemma 9.7: joint near-critical points, $\mathbb P(\bigcap_S\{\mathrm{Crit}_\mu\ne\varnothing\})\le q^{\lvert S\rvert}$ (§9) | [proved; new] | 2, Remark 5.3 |
| 10 | Lemma 9.8: few bad cells, at speed $\lvert J\rvert$ (§9) | [proved] | 9, [KL] 6.3, 7.4, 9.4, 9.5 |
| 11 | **Theorem A₊** ($m=2$, (a)): $\mathbb P\{N(f_n)>(\nu_{BF}+\varepsilon)4\pi n\}\le Ce^{-c\sqrt n}$; Corollary A₊1 (two-sided, with [KL]) (§10) | [proved] | 3–10, [CB] Lemma H, NS16 mean |
| 12 | **Theorem B′\_K** ($m=2$, (b), full speed): $\mathbb P\{N^{\ge\delta}(f_n)>(\nu_{BF}+\varepsilon)4\pi n\}\le Ce^{-cn}$; Corollary B′\_K1 (§11) | [proved] | as 11 without Lemma H; 5 only through its one-chart mean (Lemma 9.4); 3 for the grid arcs |
| 13 | Lemma T\_k ($k\ge2$): $N(u;Q)\le2(d-1)^k+E_{2\tau}(u;Q)$ (§12.2) | [proved] | [CB] Lemma T, Jordan–Brouwer, refined Bézout (Fulton Ex. 8.4.6) |
| 14 | Proposition J\_K^mix: joint tails $\prod C_Je^{-c_J\kappa_a^{1/k_a}}$ for mixed families of $k$-charts (§12.3) | [proved] | 2, 13, [KL] 10.2 on $\mathbb S^k$ |
| 15 | Lemma 12.1 and (12.1)–(12.4): face recursion, boundary family, packing (§12.4) | [proved] | [KL] 8.1, 8.4, 9.2 |
| 16 | Lemma H\_a: stretched-exponential joint tails ⇒ tail of $\sum(S_j-M)_+$ and of $\sum S_j$ (§12.5) | [proved] | — |
| 17 | Lemma 12.6: means for $m\ge3$ (§12.6) | [proved] | 3, 14, 15, (3.5), [KL] 9.6 |
| 18 | **Theorem C** (all $m\ge2$; (c) with $s_m=\frac12$): $\mathbb P\{N(f_n)>(\nu_{BF}+\varepsilon)V_n\}\le Ce^{-c\sqrt n}$ (§12.7) | [proved; written as changes to §10] | 3, 6, 7, 9, 10, 14–17, NS16 mean |
| 19 | **Theorem B″** ($m\ge3$, (b) at reduced speed): $\mathbb P\{N^{\ge\delta}(f_n)>(\nu_{BF}+\varepsilon)V_n\}\le Ce^{-cn^{m/(2(m-1))}}$ (§12.8) | [proved; written as changes to §§11, 12.7] | 18's inputs, Lemma H$_{1/(m-1)}$ |
| 20 | Remark 12.9: on cells without near-critical points every component meets a fine line grid (§12.9) | [proved; not used] | Lemma T\_m Steps 1–5 |
| 21 | (b) at the full speed $n^{m/2}$ for $m\ge3$ (§12.10) | [conditional on Lemma U\_K^{(k)}, $2\le k\le m-1$] | 18, 19, Lemma H$_1$ |
| 22 | Lemma U\_K^{(k)}: exponential joint tails of component counts of the $k$-dim Kostlan ensemble in separated $O(n^{-1/2})$-boxes (§12.10) | statement only; open (the smallest missing lemma) | — |
| 23 | Numerical checks of Lemma K, (N3), the covariance formula, the mean number of arc zeros (§13.2) | [numerical] | `code_A/check_lemmas.py` |

# Part I. Target, readings, literature

## 0. Target
Kostlan's ensemble $f=f_n$ on $\mathbb S^m$: $f(x)=\sum_{|\alpha|=n}(n!/\alpha!)^{1/2}\xi_\alpha x^\alpha$, $\xi_\alpha$ i.i.d. $N(0,1)$, so
$\mathbb Ef(x)f(y)=(x\cdot y)^n$. $N(f)$ = number of components of $Z(f)=\{x\in\mathbb S^m:f(x)=0\}$; $\nu=\nu_{BF}$ the Nazarov–Sodin
constant of the Bargmann–Fock field on $\mathbb R^m$; $V_n:=\operatorname{vol}(\mathbb S^m)n^{m/2}$; $\mathbb EN(f_n)=(\nu+o(1))V_n$ (NS16, Theorem 3
and §2.2, as recorded in item (8) of the sheet).
- (a) $m=2$: $\mathbb P\{N(f_n)>(\nu+\varepsilon)4\pi n\}\le Ce^{-c\sqrt n}$.
- (b) $N^{\ge\delta}(f_n)$ := number of components of geodesic diameter $\ge\delta/\sqrt n$; $\mathbb P\{N^{\ge\delta}(f_n)>(\nu+\varepsilon)V_n\}\le Ce^{-cn^{m/2}}$.
- (c) $m\ge3$ at some speed $n^{s_m}$, $s_m>0$, if the planar argument extends.

## 1. Readings (02:40–02:56 PT)
`targets/ROLES.md`; `targets/SEVENTH_PASS_CANDIDATES.md` (§2 in full); the N095 sheet (items (1)–(8), credit, "Still open");
`targets/nodal-concentration-bf/constructor_B.md` (Lemma T, Proposition E, Lemma C, Proposition J, Lemmas H, H′, Theorems B, B′,
§10), `constructor_A.md` (Lemmas 2–4, Theorem 2) and `AUDIT.md` there; `targets/kostlan-lower-tail/constructor_A.md` (§§5–12 in detail),
its `AUDIT.md` and `audit_hostile_A2.md`. Below, **[CB]** = `targets/nodal-concentration-bf/constructor_B.md`, **[KL]** =
`targets/kostlan-lower-tail/constructor_A.md` (numbering of those files: [CB] Lemma T, [KL] Lemma 6.3, etc.).

## 2. Literature and novelty (searches 02:58–03:06 PT)
Searches: web search ("Kostlan polynomials number of nodal components upper tail concentration large deviations 2025 2026");
arXiv API, sorted by date: abs:Kostlan ∧ concentration; abs:Kostlan ∧ components; abs:"nodal components" ∧ concentration;
abs:"upper tail" ∧ nodal; abs:Kostlan ∧ "large deviation"; abs:Kostlan ∧ rarefaction; "number of connected components" ∧
"exponential concentration". Findings:
- **Aguirre–Nguyen–Wang**, arXiv:2402.08773 (cited on the sheet as ANW25). One variable ($m=1$). Their Theorem 2.4 (quoting
  Diatta–Lerario and Granville–Wigman) is a *large-deviation* bound for the number of real roots of the one-variable Kostlan
  polynomial, $\mathbb P(N_{\mathbb R}\ge\tau\sqrt n)\le Cn^{3/2}e^{-D\tau^2}$, "effective only when $\tau\gg\sqrt{\log n}$", i.e. far above the
  mean; their footnote says the cited sources "focus more on Betti numbers and on higher dimension". Nothing near $\nu V_n$ for $m\ge2$.
- **Diatta–Lerario**, FoCM 22 (2022) (arXiv:1812.10137; source checked in /tmp): low-degree approximation; Theorem "constraint1"
  (Theorem 8 of the arXiv version): $\mathbb P\{b_0(Z(p))\ge\alpha d^n\}\le c_1e^{-c_2d}$ — counts of the order of the *maximal* count. **Gayet–Welschinger**
  (rarefaction near the maximum, curves) and **Ancona** (arXiv:2009.11951) likewise concern counts far above the mean. The sheet
  already records this.
- Newer items found, none relevant to the upper tail near the mean: Kişisel–Bayraktar, arXiv:2604.18350 (Apr 2026; expected
  number of *large* components and nests of Kostlan curves, a lower-bound/barrier statement); Muirhead–Wigman, arXiv:2406.09659 (giant
  component of *excursion sets*, volume concentration); Subag, arXiv:2303.11924 (zeros of large polynomial *systems*, $N\to\infty$
  variables); Azaïs–Dalmao–De Castro, arXiv:2606.17665 (Jun 2026; tails of the *supremum* of the Kostlan–Shub–Smale field);
  Ancona, Gass, Letendre and Stecconi, arXiv:2501.10226 ("Zeros and critical points of Gaussian fields: cumulants asymptotics
  and limit theorems"). Rivera–Vanneuville, arXiv:1711.05009 (v3), §1, state that for Kostlan polynomials "the concentration
  inequality (1.1) is not known (neither from below nor from above)". McAuley, arXiv:2601.04002, is the sheet's most recent
  confirmation of openness (only weaker *lower* concentration bounds for general fields; superpolynomial concentration, its
  Corollary 2.5, for stationary fields on $\mathbb R^d$).
- **Verdict.** No upper-tail (exponential or stretched-exponential) bound near $\nu V_n$ for the nodal component count of Kostlan's
  ensemble in dimension $m\ge2$ was found. Theorems A₊, B′\_K, C and B″ below are **new as far as we can tell**; their mechanism is the planar
  Theorems B, B′ of [CB] (so "new" means: new statement, transplanted mechanism, new Kostlan-specific inputs Lemma K, Lemma N,
  Propositions E\_K, J\_K, J\_K^mix, Lemma 9.7, and for $m\ge3$ the face recursion of §12). The searches were short (about ten queries); a
  missed recent preprint is possible.

# Part II. The proof for $m=2$ (§§3–9 are written for general $m$ where not stated otherwise)

## 3. Setting and notation

Throughout $m\ge2$ unless $m=2$ is stated; constants $C_m$ depend only on $m$ (and the cut-off χ of [KL] §5) and may change from line to line.
**Complexification.** $f$ is a polynomial with real Gaussian coefficients, so it extends to $\mathbb C^{m+1}$ by the same formula, and
for $z,w\in\mathbb C^{m+1}$ (finite sums; $z\cdot w=\sum z_iw_i$ is the *bilinear* product)
$$\mathbb Ef(z)f(w)=(z\cdot w)^n,\qquad\mathbb Ef(z)\overline{f(w)}=(z\cdot\bar w)^n.\tag{3.1}$$
For $z\in\mathbb C^{m+1}$ and $\varphi\in\mathbb R$ put $X(z,\varphi)=\operatorname{Re}(e^{i\varphi}f(z))$: a centred real Gaussian process with $\sup_\varphi X(z,\varphi)=|f(z)|$ and,
using $\mathbb E[\operatorname{Re}A\operatorname{Re}B]=\frac12\operatorname{Re}(\mathbb EA\bar B+\mathbb EAB)$,
$$|\operatorname{Cov}(X(z,\varphi),X(w,\psi))|\le\max\big(|z\cdot\bar w|^n,|z\cdot w|^n\big).\tag{3.2}$$
**Centred charts.** For $c\in\mathbb S^m$ and a linear isometry $O:\mathbb R^m\to c^\perp$ (extended $\mathbb C$-linearly to $\mathbb C^m\to c^\perp_{\mathbb C}$) put
$$\psi_{c,O}(u)=\frac{c+Ou/\sqrt n}{|c+Ou/\sqrt n|}\ (u\in\mathbb R^m),\qquad P_{c,O}(w)=f\Big(c+\frac{Ow}{\sqrt n}\Big)\ (w\in\mathbb C^m),\qquad f^{c,O}=f\circ\psi_{c,O}.$$
$\psi_{c,O}$ is a diffeomorphism of $\mathbb R^m$ onto the open hemisphere $\{x\cdot c>0\}$ (gnomonic projection, scaled); it maps affine lines onto
open great semicircles (the image of $\{a+tb\}$ lies in the plane spanned by $c+Oa/\sqrt n$ and $Ob$); and it is $n^{-1/2}$-Lipschitz into
$(\mathbb S^m,d)$, $d$ = geodesic distance ($D\psi_{c,O}(u)=P_{x^\perp}O/(\sqrt n|c+Ou/\sqrt n|)$, $x=\psi_{c,O}(u)$, has norm $\le n^{-1/2}$, and $\mathbb R^m$ is convex).
By homogeneity
$$f^{c,O}(u)=\varrho(u)P_{c,O}(u),\qquad\varrho(u)=(1+|u|^2/n)^{-n/2}\in[e^{-|u|^2/2},1],\qquad|\nabla\varrho(u)|\le\varrho(u)|u|,\tag{3.3}$$
so $Z(f^{c,O})=Z(P_{c,O})\cap\mathbb R^m$, and these zero sets have the same components. Since $c\perp O\mathbb C^m$,
$(c+Ow/\sqrt n)\cdot(c+O\bar w/\sqrt n)=1+|w|^2/n$, so $\mathbb E|P_{c,O}(w)|^2=(1+|w|^2/n)^n\le e^{|w|^2}$.

**(3.4) The law of $P_{c,O}$.** With $c_{n,\beta}=(n!/((n-|\beta|)!\,n^{|\beta|}))^{1/2}\in(0,1]$ and i.i.d. $N(0,1)$ variables $\xi_\beta$,
$$P_{c,O}\overset{d}{=}\sum_{\beta\in\mathbb Z^m_{\ge0},|\beta|\le n}c_{n,\beta}\,\xi_\beta\frac{w^\beta}{\sqrt{\beta!}}\qquad\text{as random polynomials.}$$
*Proof.* The law of $f$ is $O(m+1)$-invariant (the covariance $(x\cdot y)^n$ is), so we may take $c=e_0$ and $O$ the coordinate embedding into
$\operatorname{span}(e_1,\dots,e_m)$. Writing $\alpha=(n-|\beta|,\beta)$: $f(1,w/\sqrt n)=\sum_{|\beta|\le n}(n!/\alpha!)^{1/2}n^{-|\beta|/2}\xi_\alpha w^\beta$ and
$(n!/\alpha!)^{1/2}n^{-|\beta|/2}=c_{n,\beta}/\sqrt{\beta!}$. (This is [KL] Lemma 11.1(a) for the polynomial factor.) $\square$

**Polydiscs and complex suprema.** $D(0,\rho)=\{w\in\mathbb C^m:|w_k|\le\rho\ \forall k\}$ (so $|w|\le\sqrt m\rho$ on it), and
$\Psi^*_{c,O}(\rho):=\max_{D(0,\rho)}|P_{c,O}|$.

**(3.5) Re-centring.** Let $(c,O)$ be a chart, $u_*\in\mathbb R^m$ with $|u_*|\le n$, $\varrho_*=(1+|u_*|^2/n)^{1/2}$, $c'=\psi_{c,O}(u_*)$, and $O':\mathbb R^m\to c'^\perp$ any linear
isometry. On $H_*=\{u_*+h:\varrho_*+u_*\cdot h/(n\varrho_*)>0\}$ put $T'(u_*+h)=O'^{-1}P_{c'^\perp}Oh/(\varrho_*+u_*\cdot h/(n\varrho_*))$. Then:
(a) $\psi_{c,O}=\psi_{c',O'}\circ T'$ on $H_*$, hence $f^{c,O}=f^{c',O'}\circ T'$ there;
(b) $T'(u_*)=0$, $DT'(u_*)=:L$ has singular values in $[\varrho_*^{-2},\varrho_*^{-1}]$, and $|D^jT'(u_*)|\le j!$ for $j\ge1$;
(c) if $|u_*||h|\le n/2$ then $u_*+h\in H_*$ and $|T'(u_*+h)|\le2|h|$;
(d) $T'$ maps every convex subset of $H_*$ onto a convex set, and segments onto segments.
*Proof.* (a) $c+O(u_*+h)/\sqrt n=\varrho_*c'+Oh/\sqrt n=(\varrho_*+c'\cdot Oh/\sqrt n)c'+P_{c'^\perp}Oh/\sqrt n$ and $c'\cdot Oh=(c\cdot Oh+(Ou_*)\cdot(Oh)/\sqrt n)/\varrho_*=u_*\cdot h/(\sqrt n\varrho_*)$;
divide by the positive coefficient of $c'$ and normalise. (b) $T'(u_*+h)=Ah/(1+b\cdot h)$ with $A=O'^{-1}P_{c'^\perp}O/\varrho_*$, $b=u_*/(n\varrho_*^2)$, $|b|\le|u_*|/n\le1$; the $j$-th
derivative at $h=0$ of $Ah\,(b\cdot h)^{j-1}$ has norm $\le j!|A||b|^{j-1}$, and $|A|\le\varrho_*^{-1}$. For the singular values: $|P_{c'^\perp}Ov|^2=|v|^2-(c'\cdot Ov)^2\ge|v|^2(1-|u_*|^2/(n\varrho_*^2))=|v|^2/\varrho_*^2$.
(c) $|b\cdot h|\le|u_*||h|/n\le\frac12$, so $|T'|\le|h|/(\varrho_*(1-\frac12))\le2|h|$. (d) $T'$ is a projective map $h\mapsto Ah/(1+b\cdot h)$ on the half-space where the
denominator is positive; such maps send segments to segments. $\square$
(For $u_*=0$ and $c'=c$ this is the identity up to the rotation $O'^{-1}O$; it is the centred-chart analogue of [KL] Lemma 8.1, same proof.)

**(3.6) Cells** ([KL] §8, unchanged). $s\ge16$, $n\ge ms^2$, $K=\lceil2\sqrt n/s\rceil$, $s'=2\sqrt n/K\in[s/2,s]$, face charts $y_i(v)=(e_i+v)/|e_i+v|$, cubes
$Q_j=Q_{i,k}=-\sqrt n\mathbf 1+s'(k+[0,1]^m)$, cells $C_j=y_i(Q_j/\sqrt n)$, $j=(i,k)\in J$, $|J|=(m+1)K^m$. By [KL] Lemma 8.3: the $2|J|$ sets $\pm C_j$ have
pairwise disjoint interiors and cover $\mathbb S^m$, $\sum_J\operatorname{vol}_n(C_j)=V_n/2$ ($\operatorname{vol}_n=n^{m/2}\operatorname{vol}$), $v_{\min}:=(1+m)^{-(m+1)/2}(s/2)^m\le\operatorname{vol}_n(C_j)\le s^m$,
and (packing; proof of [KL] 8.3(c), with $C_j$ replaced by a point, which only helps) for $x\in\mathbb S^m$, $t\ge0$:
$$\#\{k\in J:\delta(C_k,x)\le t/\sqrt n\}\le A_m(2t/s+2\sqrt m)^m,\qquad\#\{k:\delta(C_j,C_k)\le t/\sqrt n\}\le A_m(2t/s+2\sqrt m)^m,\tag{3.7}$$
where $\delta(x,y)=\arccos|x\cdot y|$ is the projective angle and $\delta(A,B)=\inf\delta(x,y)$. Since $Z(f)=-Z(f)$ ($f(-x)=(-1)^nf(x)$), components of
$Z(f)$ contained in $\operatorname{int}(-C_j)$ are the antipodes of those contained in $\operatorname{int}C_j$.

**(3.8) Cells in centred charts.** For $j=(i,k)$ let $v_j$ be the centre of $Q_j/\sqrt n$, $u_j=\sqrt nv_j$, $c_j=y_i(v_j)\in C_j$, $O_j:\mathbb R^m\to c_j^\perp$ a fixed linear
isometry, $\psi_j=\psi_{c_j,O_j}$, $f_j=f\circ\psi_j$, $P_j=P_{c_j,O_j}$, and $K_j=\psi_j^{-1}(C_j)$. By [KL] Lemma 8.1(a), $y_i(u/\sqrt n)=\psi_j(T_j(u))$ with
$T_j(u_j+h)=A_jh/(1+b_j\cdot h)$, $|A_j|\le1$, $|b_j|\le n^{-1/2}$; so $K_j=T_j(Q_j)$ is a **compact convex** set (as in (3.5)(d); $Q_j\subset\bar B(u_j,\sqrt ms/2)$ lies in the half-space
of $T_j$ since $\sqrt ms/(2\sqrt n)\le\frac12$), and $|T_j(u_j+h)|\le|h|/(1-|h|/\sqrt n)\le2|h|$ gives $K_j\subset\bar B(0,\sqrt ms)$. For $t\ge0$ let $K_j^{+t}=K_j+\bar B(0,t)$
(compact convex). Then
$$K_j^{+3}\subset\bar B(0,R_s),\quad R_s:=\sqrt ms+3;\qquad\psi_j(K_j^{+t})\subset\{x:d(x,C_j)\le t/\sqrt n\};\qquad\psi_j(K_j)=C_j.\tag{3.9}$$
By [KL] Lemma 8.4, $N(f;\operatorname{int}C_j)=N(f_j;\operatorname{int}K_j)$ and, for open $U$ with $\bar U$ compact, $N(f_j;U)=N(f;\psi_j(U))$. Counts in closed sets are random
variables by the decreasing-limit argument of [CB] (B11). Since $\delta(c_j,c_k)\ge\delta(C_j,C_k)$, separation of cells gives separation of chart centres.

**(3.10) Cited facts.** [CB] Lemma T (planar, deterministic); Borell–TIS and Schur/Gershgorin ([CB] (B5)); Jensen's formula ([CB] (B6)); [KL]
Lemmas 6.1–6.4 (white-noise representation; $f=F_r+G_r$ with $C^3$ versions; finite range: $F_r|_{E_1},\dots,F_r|_{E_k}$ are independent if the
$E_a$ are compact, closures of their interiors, and $\delta(E_a,E_b)>2\theta_0$, $\theta_0=\arcsin(2r/\sqrt n)$, $2r\le\sqrt n$; $O(m+1)$-invariance), 7.3, 7.4
($|\mathbb EG_r(x)G_r(y)|\le3e^{-n\delta(x,y)^2/(2\pi^2)}$), 9.1 (stability lemma in $\mathbb R^m$), 9.2 (counting facts), 9.3 (Morrey, $p=2m$), 9.4 (Hoeffding
over classes; the upper-tail version $\mathbb P\{\sum X_j\ge\sum\mathbb EX_j+t|J|\}\le e^{-2t^2|J|/(PM^2)}$ follows by applying 9.4 to $M-X_j$), 9.5 (few bad
cells, Borell–TIS), 10.2 (a.s. $f_n$ has no singular zero on $\mathbb S^m$); [CB] Lemma H, Lemma H′ and the expansion in their proofs.

## 4. Lemma K: the complexified Kostlan kernel in centred charts [proved; new]

**Lemma K.** Let $(c,O)$, $(c',O')$ be charts, $\delta=\delta(c,c')$, $\rho\ge0$, $w,w'\in\mathbb C^m$ with $|w|,|w'|\le\rho$, $z=c+Ow/\sqrt n$, $z'=c'+O'w'/\sqrt n$. Then
$$|z\cdot\bar z'|,\ |z\cdot z'|\ \le\ \cos\delta+\frac{2\rho\sin\delta}{\sqrt n}+\frac{\rho^2}n,\qquad\text{and if }n\ge100\rho^2:\quad\max\big(|z\cdot\bar z'|^n,|z\cdot z'|^n\big)\le e^{6\rho^2}e^{-n\delta^2/8}.$$
*Proof.* $z\cdot\bar z'=c\cdot c'+c\cdot O'\bar w'/\sqrt n+(Ow)\cdot c'/\sqrt n+(Ow)\cdot(O'\bar w')/n$. Here $|c\cdot c'|=\cos\delta$; $c\cdot O'\bar w'=(O'^{\mathsf T}c)\cdot\bar w'$ and
$|O'^{\mathsf T}c|=|P_{c'^\perp}c|=\sqrt{1-(c\cdot c')^2}=\sin\delta$, so $|c\cdot O'\bar w'|\le\rho\sin\delta$; likewise $|(Ow)\cdot c'|\le\rho\sin\delta$; and $|(Ow)\cdot(O'\bar w')|\le\rho^2$.
The same for $z\cdot z'$ (replace $\bar w'$ by $w'$). Let $q=\cos\delta+2\rho\sin\delta/\sqrt n+\rho^2/n\ (>0)$. If $\delta\le\pi/3$: $1-\cos\delta=2\sin^2(\delta/2)\ge0.45\delta^2$
($\sin x\ge0.954x$ for $0\le x\le\pi/6$), so $q^n\le e^{n(q-1)}\le\exp(-0.45n\delta^2+2\rho\sqrt n\delta+\rho^2)\le\exp(-0.25n\delta^2+6\rho^2)$, using
$2\rho\sqrt n\delta\le0.2n\delta^2+5\rho^2$. If $\pi/3<\delta\le\pi/2$ and $n\ge100\rho^2$: $q\le\frac12+0.2+0.01\le e^{-0.34}$, so $q^n\le e^{-0.34n}\le e^{-n\delta^2/8}$ as $\delta^2\le2.47$. $\square$
[numerical: `code_A/check_lemmas.py`, part (1): over $2\cdot10^5$ random configurations ($m\le4$, $\rho\le5$, biased to small $\sqrt n\delta$) the ratio of the
left side to $e^{6\rho^2-n\delta^2/8}$ stays below 1; see §13.]

*Remark 4.1.* With $\delta=0$, $c=c'$, $O=O'$ this gives $\mathbb E|P_{c,O}(w)|^2\le e^{\rho^2}$, and with (3.2), every real process $X(c_j+Ow_j/\sqrt n,\varphi_j)$ built from
charts with centres at projective distance $\ge D/\sqrt n$ and $|w_j|\le\rho$ has covariances $\le e^{6\rho^2}e^{-D^2/8}$: this is the Kostlan replacement for
[CB] (B1)–(B2), and it is **uniform in $n\ge100\rho^2$**.

## 5. Lemma N: suprema and joint densities in centred charts [proved; new]

**(5.1) Packing of separated centres.** If $c_1,\dots,c_N\in\mathbb S^m$ have pairwise projective angles $\ge D/\sqrt n$ with $2\le D\le\pi\sqrt n$, then for every $x$ and $t\ge0$,
$\#\{k:\delta(c_k,x)\le t/\sqrt n\}\le2^m(1+t)^m$. *Proof.* Choose $\sigma_k=\pm1$ with $d(\sigma_kc_k,x)=\delta(c_k,x)$. The points $\pm c_k$ are pairwise at geodesic distance
$\ge D/\sqrt n$ ($d\ge\delta$, and $d(c,-c)=\pi$), so the balls $B_d(\sigma_kc_k,D/(2\sqrt n))$ are disjoint, and they lie in $B_d(x,(t+D/2)/\sqrt n)$. For $\varrho\le\pi/2$,
$(2/\pi)^{m-1}\omega_m\varrho^m\le\operatorname{vol}B_d(\cdot,\varrho)\le\omega_m\varrho^m$ (polar coordinates, $\frac2\pi t\le\sin t\le t$), and the upper bound holds for all $\varrho$; so the number is
$\le(\pi/2)^{m-1}(1+2t/D)^m\le2^m(1+t)^m$. $\square$ Consequently, for such a family and $D\ge2$,
$$\max_j\sum_{k\ne j}e^{-n\delta(c_j,c_k)^2/8}\le\sum_{t\ge\lfloor D\rfloor}2^m(2+t)^me^{-t^2/8}=:\epsilon_m(D)\xrightarrow[D\to\infty]{}0,\qquad\max_j\sum_ke^{-n\delta(c_j,c_k)^2/8}\le1+\epsilon_m(2).\tag{5.2}$$

**Lemma N.** Let $\rho\ge1$.
**(N1)** $\mathbb E\Psi^*_{c,O}(\rho)\le m_*(\rho):=\sqrt{2/\pi}\,\big(\sum_{k\ge0}\rho^k/\sqrt{k!}\big)^m$ and $\mathbb E\Psi^*_{c,O}(\rho)^2\le m_*(\rho)^2\pi/2$, for all $n$ and all charts.
**(N2)** Let $n\ge100m\rho^2$, let $(c_j,O_j)_{j\in S}$ be charts with pairwise $\delta(c_j,c_k)\ge2/\sqrt n$, and $t_j\ge2m_*(\rho)$. Then
$$\mathbb P\Big(\bigcap_{j\in S}\{\Psi^*_{c_j,O_j}(\rho)>t_j\}\Big)\le\prod_{j\in S}e^{-t_j^2/(8\sigma_N(\rho)^2)},\qquad\sigma_N(\rho)^2:=e^{6m\rho^2}(1+\epsilon_m(2)).$$
**(N3)** Let $\lambda_0(\rho)=1/(8(1+\rho)^2)$. There are $D_N(\rho)$ and $n_N(\rho)$ (depending on $m,\rho$) such that for $n\ge n_N$, charts $(c_j,O_j)_{j\in S}$ with pairwise
$\delta(c_j,c_k)\ge D_N/\sqrt n$, and real points $y_j\in\mathbb R^m$ with $|y_j|\le\rho$, the Gaussian vector $(P_j(y_j),\nabla P_j(y_j))_{j\in S}$ ($P_j=P_{c_j,O_j}$) has covariance
matrix with smallest eigenvalue $\ge\lambda_0/2$, hence a density bounded by $(\pi\lambda_0)^{-(m+1)|S|/2}$.

*Proof.* (N1) By (3.4), $\Psi^*_{c,O}(\rho)\overset d=\max_{D(0,\rho)}|\sum c_{n,\beta}\xi_\beta w^\beta/\sqrt{\beta!}|\le\sum_\beta|\xi_\beta|\rho^{|\beta|}/\sqrt{\beta!}$, and $\sum_\beta\rho^{|\beta|}/\sqrt{\beta!}=(\sum_k\rho^k/\sqrt{k!})^m$;
take expectations ($\mathbb E|\xi|=\sqrt{2/\pi}$) and, for the second moment, Minkowski in $L^2$.
(N2) Put $T=(\sum_St_j^2)^{1/2}$, $\beta_j=t_j/T$, $\Upsilon=\sum_S\beta_j\Psi^*_j(\rho)$. Υ is the supremum of the countable centred Gaussian family $\sum_j\beta_jX(z_j,\varphi_j)$,
$z_j=c_j+O_jw_j/\sqrt n$, $w_j$ in a countable dense subset of $D(0,\rho)$, $\varphi_j$ rational, and is a.s. finite. By (3.2), Lemma K (with $\sqrt m\rho$ in place of ρ) and
the Schur test, each member has variance $\le e^{6m\rho^2}\max_j\sum_ke^{-n\delta(c_j,c_k)^2/8}\le\sigma_N^2$ (5.2). $\mathbb E\Upsilon\le m_*\sum\beta_j\le\sum t_j\beta_j/2=T/2$, while Υ>T on the
intersection. Borell–TIS: probability $\le e^{-(T/2)^2/(2\sigma_N^2)}=\prod e^{-t_j^2/(8\sigma_N^2)}$.
(N3) *Diagonal blocks.* By $O(m+1)$-invariance take $c=e_0$, $O$ the coordinate embedding: $P(y)=f(1,y/\sqrt n)$ and $\mathbb EP(y)P(y')=(1+y\cdot y'/n)^n=:k(y,y')$ for real
$y,y'$. Differentiating (finite sums), with $a=1+|y|^2/n$: $\operatorname{Var}P(y)=a^n$, $\operatorname{Cov}(P(y),\partial_iP(y))=a^{n-1}y_i$,
$\operatorname{Cov}(\partial_iP(y),\partial_lP(y))=a^{n-2}(a\delta_{il}+(1-\frac1n)y_iy_l)$. So the covariance is $a^{n-2}M$, and for $v=(v_0,v')$,
$$v^{\mathsf T}Mv=(av_0+y\cdot v')^2+a|v'|^2-\tfrac1n(y\cdot v')^2\ \ge\ (av_0+y\cdot v')^2+|v'|^2$$
since $a|v'|^2-(y\cdot v')^2/n=|v'|^2+(|y|^2|v'|^2-(y\cdot v')^2)/n$. For $|v|=1$ and $\epsilon=1/(2(1+|y|))\le\frac12$: if $|v'|\ge\epsilon$ the form is $\ge\epsilon^2$; otherwise
$|v_0|\ge\sqrt{3}/2$ and $|av_0+y\cdot v'|\ge a|v_0|-|y|\epsilon\ge0.86-0.5$, so the form is $\ge0.129\ge\epsilon^2/2$. As $a^{n-2}\ge1$ ($n\ge2$), the block has $\lambda_{\min}\ge\epsilon^2/2\ge\lambda_0(\rho)$.
*Off-diagonal blocks.* For $j\ne k$, $|\alpha|,|\alpha'|\le1$: $\mathbb E\partial^\alpha P_j(y_j)\partial^{\alpha'}P_k(y_k)=\partial^\alpha_w\partial^{\alpha'}_{w'}\mathbb E[P_j(w)P_k(w')]$ at $(y_j,y_k)$, and
$(w,w')\mapsto\mathbb EP_j(w)P_k(w')=(z_j(w)\cdot z_k(w'))^n$ is a polynomial bounded, on the product of unit polydiscs around $(y_j,y_k)$ (where $|w|,|w'|\le\rho+\sqrt m$), by
$e^{6(\rho+\sqrt m)^2}e^{-n\delta(c_j,c_k)^2/8}$ (Lemma K, $n\ge100(\rho+\sqrt m)^2$). Cauchy's estimates (radius 1 in each variable) bound the entry by the same quantity.
*Block Gershgorin.* Write the covariance as $B+E$, $B$ block-diagonal. By Weyl's inequality $\lambda_{\min}(B+E)\ge\lambda_0-\|E\|_{\rm op}$, and by the Schur test
$\|E\|_{\rm op}\le(m+1)e^{6(\rho+\sqrt m)^2}\epsilon_m(D)\le\lambda_0/2$ for $D\ge D_N(\rho)$ ((5.2); separation $\ge D/\sqrt n$, $D\ge2$). Density: $(2\pi)^{-k/2}\det^{-1/2}\le(2\pi\cdot\lambda_0/2)^{-k/2}$, $k=(m+1)|S|$. $\square$

*Remark 5.3 (conversion from $f^{c,O}$ to $P_{c,O}$).* By (3.3), if $|u|\le\rho$, $|f^{c,O}(u)|\le\mu$ and $|\nabla f^{c,O}(u)|\le\mu$, then $|P_{c,O}(u)|\le\mu e^{\rho^2/2}$ and
$|\nabla P_{c,O}(u)|\le(|\nabla f^{c,O}|+|P_{c,O}||\nabla\varrho|)/\varrho\le\mu e^{\rho^2/2}(1+\rho e^{\rho^2/2})$. So $\mathrm{Crit}_\mu(f^{c,O};E)\subset\mathrm{Crit}_{\kappa(\rho)\mu}(P_{c,O};E)$ for
$E\subset\bar B(0,\rho)$, $\kappa(\rho)=e^{\rho^2}(1+\rho)$, where $\mathrm{Crit}_\mu(u;E)=\{x\in E:|u(x)|\le\mu,|\nabla u(x)|\le\mu\}$.

## 6. Proposition E\_K: joint exponential moments of zeros on short great-circle arcs [proved; new input, transplanted mechanism]

An **arc** is a closed arc $e$ of a great circle of geodesic length $\ell_e\le1/\sqrt n$; $c_e$ is its midpoint and $b_e\perp c_e$ a unit tangent at $c_e$. A finite
indexed family $\mathcal E$ of arcs (repetitions allowed) is **$A$-admissible** if $\#\{e\in\mathcal E:\delta(c_e,x)\le t/\sqrt n\}\le A(1+t)^{m+1}$ for all $x\in\mathbb S^m$, $t\ge0$.

**Proposition E\_K.** For $m\ge2$ and $A\ge1$ there are $\theta_{\rm E}=\theta_{\rm E}(A,m)>0$ and $C_{\rm E}=C_{\rm E}(A,m)\ge1$ such that for $n\ge400$ and every $A$-admissible family $\mathcal E$,
$$\mathbb E\exp\Big(\theta_{\rm E}\sum_{e\in\mathcal E}\#(Z(f)\cap e)\Big)\le C_{\rm E}^{|\mathcal E|}.$$
In particular ($|\mathcal E|=1$ is 1-admissible) $\mathbb E\#(Z(f)\cap e)\le C_0:=\log C_{\rm E}(1,m)/\theta_{\rm E}(1,m)$ for every arc $e$ (Jensen's inequality), and every
sub-family of an $A$-admissible family is $A$-admissible.

*Proof.* This is the proof of [CB] Proposition E with the Bargmann–Fock kernel replaced by Lemma K; we write out every step. Let $N=|\mathcal E|$, $\phi_e(\zeta)=f(c_e+\zeta b_e/\sqrt n)$
($\zeta\in\mathbb C$; a polynomial), $\Psi^*_e=\max_{|\zeta|\le2}|\phi_e(\zeta)|$. The point $(c_e+\tau b_e/\sqrt n)/|\cdot|$ is at angle $\arctan(\tau/\sqrt n)$ from $c_e$ along the great circle of
$e$, so by homogeneity the zeros of $f$ on $e$ correspond to real zeros of $\phi_e$ with $|\tau|\le\sqrt n\tan(1/(2\sqrt n))\le0.55$. A.s. $f(c_e)\ne0$ for all $e$ (each $f(c_e)\sim N(0,1)$).
Jensen's formula ([CB] (B6), radius 2) gives a.s. $\#(Z(f)\cap e)\le\log_2(\Psi^*_e/|f(c_e)|)$. With $a=\theta/\log2$ and Cauchy–Schwarz,
$\mathbb Ee^{\theta\sum\#(Z\cap e)}\le(\mathbb E\prod_e(\Psi^*_e)^{2a})^{1/2}(\mathbb E\prod_e|f(c_e)|^{-2a})^{1/2}$.
*First factor.* $\phi_e(\zeta)=P_{c_e,O_e}(\zeta e_1)$ for an isometry $O_e$ with $O_ee_1=b_e$, so by (3.4) $\Psi^*_e\overset d\le\sum_k|\xi_k|2^k/\sqrt{k!}$ and $\mathbb E(\Psi^*_e)^2\le\bar m^2:=\max(1,(\sum_k2^k/\sqrt{k!})^2)$.
$\Phi:=(\sum_e(\Psi^*_e)^2)^{1/2}$ is the supremum of the countable centred Gaussian family $\sum_e\beta_eX(c_e+\zeta_eb_e/\sqrt n,\varphi_e)$ over rational $\beta\ge0$ with $|\beta|\le1$,
rational $\zeta_e$ ($|\zeta_e|\le2$) and $\varphi_e$. By (3.2), Lemma K ($\rho=2$, $n\ge400$) and Schur, each member has variance at most
$$\sigma_{\rm E}^2:=e^{24}\sup_{e}\sum_{e'}e^{-n\delta(c_e,c_{e'})^2/8}\le e^{24}\sum_{t\ge0}A(2+t)^{m+1}e^{-t^2/8}<\infty$$
(group $e'$ by $\lfloor\sqrt n\delta(c_e,c_{e'})\rfloor=t$ and use admissibility with $x=c_e$). $\mathbb E\Phi\le\sqrt N\bar m$. With $Y=(\Phi-\mathbb E\Phi)_+$: $\Phi^2/N\le2\bar m^2+2Y^2/N\le2\bar m^2e^{Y^2/(N\bar m^2)}$,
so $\mathbb E(\Phi^2/N)^{aN}\le(2\bar m^2)^{aN}\mathbb Ee^{aY^2/\bar m^2}$; Borell–TIS gives $\mathbb P\{Y>u\}\le e^{-u^2/(2\sigma_{\rm E}^2)}$, hence $\mathbb Ee^{\lambda Y^2}\le2$ for $\lambda\le1/(4\sigma_{\rm E}^2)$. By AM–GM,
$\prod_e(\Psi^*_e)^{2a}\le(\Phi^2/N)^{aN}$. So if $a\le\bar m^2/(4\sigma_{\rm E}^2)$ the first expectation is $\le2(2\bar m^2)^{aN}\le A_{\rm E}^N$, $A_{\rm E}=2(2\bar m^2)^a$.
*Second factor.* Let $D_{\rm E}\ge2$ be such that $\sum_{t\ge\lfloor D_{\rm E}\rfloor}A(2+t)^{m+1}e^{-t^2/2}\le\frac12$. The graph on $\mathcal E$ joining $e\ne e'$ when $\delta(c_e,c_{e'})<D_{\rm E}/\sqrt n$ has
maximal degree $<A(1+D_{\rm E})^{m+1}$ (admissibility with $x=c_e$), so greedy colouring splits $\mathcal E$ into $P\le A(1+D_{\rm E})^{m+1}$ classes, each $D_{\rm E}$-separated (repeated
arcs fall into different classes). By Hölder over the classes, $\mathbb E\prod_e|f(c_e)|^{-2a}\le\prod_{\rm classes}(\mathbb E\prod_{e\in{\rm class}}|f(c_e)|^{-2aP})^{1/P}$. In one class the vector
$(f(c_e))$ has unit variances and covariances $(c_e\cdot c_{e'})^n$, of modulus $\cos^n\delta\le e^{-n\delta^2/2}$; the off-diagonal row sums are $\le\frac12$ (grouping by $t$ as
above), so by Gershgorin every principal submatrix has $\lambda_{\min}\ge\frac12$ and every subvector indexed by $S$ has density $\le\pi^{-|S|/2}$. Using $|t|^{-b}\le1+|t|^{-b}1_{|t|<1}$,
$b=2aP\le\frac12$, and expanding the product, $\mathbb E\prod_{i\le l}|f(c_{e_i})|^{-b}\le(1+2\pi^{-1/2}/(1-b))^l\le4^l$. So the second factor is $\le4^N$ if $2aP\le\frac12$.
Take $\theta_{\rm E}=\log2\cdot\min(\bar m^2/(4\sigma_{\rm E}^2),1/(4P))$, $C_{\rm E}=2\sqrt{A_{\rm E}}$. $\square$

**Lemma 6.1 (the coarse arcs are admissible) [proved; new, elementary].** Let $m=2$, $s\ge16$, $n\ge2s^2$. Divide each edge of each cube $Q_j$, $j\in J$,
into $\lceil s'\rceil$ equal segments, and let $\mathcal E_{\rm co}$ be the family of their images under $y_i(\cdot/\sqrt n)$. These are arcs (gnomonic images of segments of length
$\le1$; $y_i$ is 1-Lipschitz, [KL] (8.1)); they cover $\bigcup_J\partial C_j$; $|\mathcal E_{\rm co}|\le4(s+1)|J|$; and $\mathcal E_{\rm co}$ is $A_*$-admissible with an absolute $A_*$.
*Proof.* Only admissibility needs proof. An arc of $\mathcal E_{\rm co}$ coming from $Q_j$ has $c_e\in C_j$, so $\delta(C_j,x)\le\delta(c_e,x)$; by (3.7) at most $A_2(2t/s+2\sqrt2)^2\le A_2(t+3)^2$
cells contribute arcs with $\delta(c_e,x)\le t/\sqrt n$. Fix such a cell and one of its 4 edges. The edge is a segment of $[-\sqrt n,\sqrt n]^2$ cut into pieces of chart length
$s'/\lceil s'\rceil\ge8/9$; $y_i(\cdot/\sqrt n)$ maps it into one great circle, along which it moves with speed $\ge(1+m)^{-1}n^{-1/2}=\frac13n^{-1/2}$ (singular values of $Dy_i$ are
$\ge\varrho^{-2}\ge(1+m)^{-1}$ on $[-1,1]^m$, [KL] (8.1)), so the arcs have length $\ge\frac8{27}n^{-1/2}$ and consecutive (geodesic) midpoints are at arc distance $\ge\frac8{27}n^{-1/2}$;
the image lies in the face $\mathbb F_i$, whose geodesic diameter is $<\pi$, so arc distance on it is geodesic distance. The midpoints within geodesic distance $t/\sqrt n$ of $x$
(resp. of $-x$) lie on a sub-arc of length $\le2t/\sqrt n$, so there are at most $\frac{27}4t+1$ of each. Hence
$\#\{e:\delta(c_e,x)\le t/\sqrt n\}\le A_2(t+3)^2\cdot4\cdot2(7t+1)\le A_*(1+t)^3$. $\square$

## 7. Proposition J\_K: joint stretched-exponential tails of box counts ($m=2$) [proved; new input, transplanted mechanism]

**Proposition J\_K.** Let $m=2$ and $R\ge1$. There are $D_J(R)$, $C_J(R)$, $n_J(R)$ such that, with the absolute constant $c_J=(\log2)/32$: for $n\ge n_J$,
every finite family of charts $(c_j,O_j)_{j\in S}$ with pairwise $\delta(c_j,c_k)\ge D_J/\sqrt n$, all compact convex $E_j\subset\bar B(0,R)\subset\mathbb R^2$ and all integers $k_j\ge1$,
$$\mathbb P\{N(P_j;E_j)\ge k_j\ \ \forall j\in S\}\le\prod_{j\in S}C_Je^{-c_J\sqrt{k_j}},\qquad P_j=P_{c_j,O_j},\quad N(P_j;E_j)=N(f^{c_j,O_j};E_j).$$
In particular (one chart) $\mathbb EN(f^{c,O};E)\le C_1(R):=\sum_{k\ge1}C_J(R)e^{-c_J\sqrt k}$ for every chart and every compact convex $E\subset\bar B(0,R)$.

*Proof.* (The proof of [CB] Proposition J, with Lemma N in place of (B1)–(B4).) A.s. $f$ has no singular zero on $\mathbb S^2$ ([KL] Lemma 10.2), so a.s. $\nabla P_j\ne0$
on $Z(P_j)\cap\mathbb R^2$ for all $j$ (by (3.3), at a zero $\nabla P_j=\nabla f^{c_j,O_j}/\varrho$, and $\psi_j$ is a diffeomorphism). Put $\rho_J=2R+3$, $\Psi^*_j=\Psi^*_{c_j,O_j}(\rho_J)$.
*Step 0.* As in [CB]: it suffices to treat $k_j\ge k_0$ for a $k_0=k_0(R)\ge24$ fixed below (drop the other constraints; enlarge $C_J$).
*Step 1 (deterministic).* Let $d_j=\lceil\sqrt{k_j}/2\rceil+2$, so $2(d_j-2)^2<k_j$ ($k_j\ge24$). $P_j$ is a polynomial; let $T_{d}$ be its Taylor polynomial at $0$ of degree $<d$.
Cauchy's estimates on the polydisc $D(0,2R)$ give $|\partial^\alpha P_j(0)|\le\alpha!\,\Psi^*_{c_j,O_j}(2R)\,(2R)^{-|\alpha|}\le\alpha!\,\Psi^*_j\,(2R)^{-|\alpha|}$, and the Taylor
expansion of the polynomial $P_j$ at $0$ is finite and exact, so for $x\in[-R,R]^2\supset E_j$ (there are $k+1$ multi-indices of order $k$):
$|P_j(x)-T_{d_j}(x)|\le\Psi^*_j\sum_{k\ge d_j}(k+1)2^{-k}=2(d_j+2)2^{-d_j}\Psi^*_j=:\tau_j$. [CB] Lemma T(ii) ($Q=E_j$, $O=\mathbb R^2$, $u=P_j$,
polynomial $T_{d_j}$ of degree $\le d_j-1$) gives $N(P_j;E_j)\le2(d_j-2)^2+E_{2\tau_j}(P_j;E_j)$. Hence a.s. on $\{N(P_j;E_j)\ge k_j\}$ there is a local extremum $x\in E_j$ of $P_j$
with $0<|P_j(x)|\le4(d_j+2)2^{-d_j}\Psi^*_j$.
*Step 2 (two events).* Let $t_j=2^{d_j/4}$, $\eta_j=4(d_j+2)2^{-d_j}t_j$, $K_j=4t_j$, $h_j=\eta_j/K_j=(d_j+2)2^{-d_j}\le1$, $\alpha_j=\{\Psi^*_j>t_j\}$, and
$\gamma_j=\{\exists y\in h_j\mathbb Z^2\cap\bar B(0,R+1):|P_j(y)|\le2\eta_j,\ |\partial_1P_j(y)|\le\eta_j,\ |\partial_2P_j(y)|\le\eta_j\}$. On $\alpha_j^c$: the extremum of Step 1 has $|P_j(x)|\le\eta_j$;
and for real $x'$ with $|x'|\le R+2$, Cauchy on the unit polydisc around $x'$ (contained in $D(0,\rho_J)$) gives $|\partial^\alpha P_j(x')|\le2t_j$ for $|\alpha|=2$, so
$\|D^2P_j\|_{\rm op}\le4t_j=K_j$ on $\bar B(0,R+2)$. [CB] Lemma C (its proof uses only Taylor's formula on the segment $[x,y]$, $|y-x|\le h_j/\sqrt2<1$) gives a point
$y\in h_j\mathbb Z^2\cap\bar B(0,R+1)$ with $|P_j(y)|\le2\eta_j$, $|\nabla P_j(y)|\le\eta_j$. So a.s. $\{N(P_j;E_j)\ge k_j\}\subset\alpha_j\cup\gamma_j$.
*Step 3 (joint bounds).* (α) If $t_j\ge2m_*(\rho_J)$ (true for $k_j\ge k_0$), (N2) gives $\mathbb P(\bigcap_A\alpha_j)\le\prod_Aa_j$, $a_j=e^{-t_j^2/(8\sigma_N(\rho_J)^2)}$, for $n\ge200\rho_J^2$ and separation $\ge2/\sqrt n$.
(γ) For a fixed choice of points $y_j$, $j\in G$, (N3) with $\rho=R+1$ (separation $D_N(R+1)$, $n\ge n_N(R+1)$) bounds the density of $(P_j(y_j),\nabla P_j(y_j))_{j\in G}$ by
$(\pi\lambda_0)^{-3|G|/2}$, $\lambda_0=\lambda_0(R+1)$; the box has volume $\prod_G16\eta_j^3$; the number of choices is $\le\prod_G(2(R+2)/h_j)^2$. So $\mathbb P(\bigcap_G\gamma_j)\le\prod_Gg_j$,
$$g_j=64(R+2)^2(\pi\lambda_0)^{-3/2}\eta_j^3h_j^{-2}=64(R+2)^2(\pi\lambda_0)^{-3/2}\eta_jK_j^2=C(R)(d_j+2)2^{-d_j}t_j^3=C(R)(d_j+2)2^{-d_j/4}.$$
*Step 4.* For disjoint $A\sqcup G=S$, $\mathbb P(\bigcap_A\alpha_j\cap\bigcap_G\gamma_j)\le(\prod_Aa_j\prod_Gg_j)^{1/2}$; summing over the $2^{|S|}$ splittings,
$\mathbb P\{\bigcap_S(\alpha_j\cup\gamma_j)\}\le\prod_S(a_j^{1/2}+g_j^{1/2})$. Since $d_j\ge\sqrt{k_j}/2+2$: $g_j^{1/2}\le C(R)(\sqrt{k_j}+10)^{1/2}2^{-\sqrt{k_j}/16}\le C'(R)e^{-c_J\sqrt{k_j}}$ and
$a_j^{1/2}=e^{-2^{d_j/2}/(16\sigma_N^2)}\le C'(R)e^{-c_J\sqrt{k_j}}$. Take $D_J=\max(2,D_N(R+1))$, $n_J=\max(n_N(R+1),200\rho_J^2)$. The last claim: $\mathbb EN=\sum_{k\ge1}\mathbb P\{N\ge k\}$. $\square$

*Remark 7.1.* Every ingredient that used stationarity of the Bargmann–Fock field in [CB] (equal laws of $\Psi^*_c$ for all $c$, identity covariance of $(F,\nabla F)$) is
replaced by a bound uniform over charts and over $n\ge n_J$: (N1) for the means, (N2) for the joint upper tails, (N3) for the joint densities.

## 8. Uniform one-cell estimates in centred charts [proved; [KL] §§7, 10 re-centred]

Let $r\ge1$, $p=2m$, $R\ge1$, $n\ge n_8(R):=12+m(R+2)^2$, and $(c,O)$ any chart; $g^{c,O}=g\circ\psi_{c,O}$ for $g\in\{f,F_r,G_r\}$.

**Corollary 8.2′.** For $|u_*|\le\sqrt m(R+1)$ (so $\varrho_*^2\le2$) and $|\beta|\le3$: $\operatorname{Var}\partial^\beta G_r^{c,O}(u_*)\le C_me^{-r^2/32}$, $\operatorname{Var}\partial^\beta F_r^{c,O}(u_*)+\operatorname{Var}\partial^\beta f^{c,O}(u_*)\le C_m$, and
$(f^{c,O}(u_*),\nabla f^{c,O}(u_*))$ has a density $\le D_m':=(2\pi)^{-(m+1)/2}2^m$.
*Proof.* By (3.5)(a), $g^{c,O}=g^{c',O'}\circ T'$ near $u_*$ with $c'=\psi_{c,O}(u_*)$; Faà di Bruno and (3.5)(b) ($|D^jT'(u_*)|\le j!$) write $\partial^\beta g^{c,O}(u_*)$ as a combination, with coefficients
bounded by $C_m$, of at most $C_m$ derivatives $\partial^{\beta'}g^{c',O'}(0)$, $|\beta'|\le|\beta|$; apply [KL] Corollary 7.3. Density: $(f^{c,O}(u_*),\nabla f^{c,O}(u_*))=(f^{c',O'}(0),L^{\mathsf T}\nabla f^{c',O'}(0))$
with $(f^{c',O'}(0),\nabla f^{c',O'}(0))\sim N(0,I_{m+1})$ ([KL] 7.3) and $\det(L^{\mathsf T}L)^{-1/2}\le\varrho_*^{2m}\le2^m$ by (3.5)(b) ($\varrho_*^2\le2$). $\square$ (This is [KL] Corollary 8.2 with the face chart
replaced by a centred chart; the proof is the same.)

**Lemma 10.1′.** For $g\in\{G_r,F_r,f\}$, $|\alpha|\le2$: $\mathbb E\sup_{\bar B(0,R)}|\partial^\alpha g^{c,O}|^p\le C_m(R+1)^mV_g^{p/2}$ ($V_{G_r}=e^{-r^2/32}$, $V_{F_r}=V_f=1$). Hence
(a) $(\mathbb E\sup_{\bar B(0,R)}(G_r^{c,O})^2)^{1/2}\le C_m(R+1)^{1/2}e^{-r^2/64}$; (b) $\mathbb P\{\sup_{\bar B(0,R)}|G_r^{c,O}|\ge\mu\}+\mathbb P\{\sup_{\bar B(0,R)}|\nabla G_r^{c,O}|\ge\mu\}\le C_m\mu^{-p}(R+1)^me^{-pr^2/64}$;
(c) $\mathbb P\{\sup_{[-R,R]^m}|\nabla f^{c,O}|>A\}+\mathbb P\{\sup_{[-R,R]^m}\|\nabla^2f^{c,O}\|>A\}\le C_m(R+1)^mA^{-p}$ (here $[-R,R]^m\subset\bar B(0,\sqrt mR)$; use $\sqrt mR$ for $R$).
*Proof.* [KL] Lemma 10.1's proof: cover by the $\le(2R+3)^m$ closed unit cubes of $\mathbb Z^m$ meeting the ball (all inside $\bar B(0,R+\sqrt m)$), apply Morrey ([KL] 9.3) pathwise,
take expectations, use $\mathbb E|Y|^p=c_p(\operatorname{Var}Y)^{p/2}$ and Corollary 8.2′; Markov for (b), (c). $\square$

**Lemma 10.2′ (uniform Bulinskaya).** For $\mu\in(0,1]$, $A\ge1$: $\mathbb P\{\mathrm{Crit}_\mu(f^{c,O};\bar B(0,R))\ne\varnothing\}\le C_m(R+1)^m[(1+A\sqrt m)^{m+1}\mu+A^{-p}]$. So for every $\varepsilon'>0$
there is $\mu_*(\varepsilon',R,m)>0$ such that this probability is $\le\varepsilon'$ for all $\mu\le\mu_*$, all charts and all $n$ as above.
*Proof.* [KL] Lemma 10.2's proof on $[-R,R]^m$ (tiles of side $\le\mu$, centres $u_l$ with $|u_l|\le\sqrt mR$, densities from Corollary 8.2′, and Lemma 10.1′(c)). $\square$

## 9. The decomposition, one cell at a time ($m=2$ where stated) [proved; transplanted with new bookkeeping]

Fix $s\ge16$, $n\ge\max(2s^2,12)$; cells, charts and $K_j$ as in (3.6)–(3.9); $r\ge1$ with $4r^2\le n$; $\mu\in(0,1]$; $M\in\mathbb N$. Write $F_{r,j}=F_r\circ\psi_j$, $G_{r,j}=G_r\circ\psi_j$ (so
$f_j=F_{r,j}+G_{r,j}$ on $\mathbb R^m$, all $C^3$), and
$$\mathrm{Good}_j=\{\mathrm{Crit}_{2\mu}(f_j;K_j^{+2})=\varnothing\}\cap\{\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})=\varnothing\}\cap\{\sup_{K_j^{+2}}|G_{r,j}|<\mu\},$$
$$\tilde Y_j=N(F_{r,j};K_j^{+1}),\qquad\tilde X_j=\min(\tilde Y_j,M)\,1[\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})=\varnothing],\qquad S_j=N(f_j;K_j^{+2}).$$
$\tilde X_j$ is a $[0,M]$-valued random variable (as in [CB] (B11)) and a function of $F_r|_{\psi_j(K_j^{+2})}$.

**(9.1) Global decomposition ($m=2$).** A.s.
$$N(f)\le2\sum_{j\in J}N(f;\operatorname{int}C_j)+2\sum_{e\in\mathcal E_{\rm co}}\#(Z(f)\cap e),$$
and the same with $N^{\ge\delta}$ in place of $N$ on both sides of the first term. *Proof.* A component Γ of $Z(f)$ either meets $B\cup(-B)$, $B=\bigcup_J\partial C_j$, or lies in
$\bigcup_{j,\pm}\operatorname{int}(\pm C_j)$, a disjoint union of open sets (3.6), hence in one of them. Components of the second kind number
$\sum_J(N(f;\operatorname{int}C_j)+N(f;\operatorname{int}(-C_j)))=2\sum_JN(f;\operatorname{int}C_j)$ (antipodal symmetry, (3.6)). Components of the first kind are disjoint and each contains a point of
$Z(f)\cap(B\cup-B)$, which has at most $2\#(Z(f)\cap B)\le2\sum_{\mathcal E_{\rm co}}\#(Z(f)\cap e)$ points (Lemma 6.1; a.s. finite: on each great circle $f$ is a nonzero trigonometric
polynomial a.s.). Diameters are preserved by $x\mapsto-x$. $\square$

**(9.2) Stability, per cell.** $N(f;\operatorname{int}C_j)=N(f_j;\operatorname{int}K_j)\le N(f_j;K_j)$, and
$$N(f_j;K_j)\le\tilde Y_j\le S_j\ \text{on }\mathrm{Good}_j;\qquad\tilde Y_j\le S_j\ \text{on }\{\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})=\varnothing,\ \sup_{K_j^{+2}}|G_{r,j}|<\mu\}.$$
*Proof.* [KL] 9.1 (stability lemma in $\mathbb R^m$) with $u=f_j$, $g=-G_{r,j}$, thresholds $2\mu$ for $|u|$ and $|\nabla u|$ ($\ell=1$): for a component Γ of $Z(f_j)$ contained in $K_j$,
$W_\Gamma=\{\operatorname{dist}(\cdot,\Gamma)<1\}\subset\operatorname{int}K_j^{+1}$; hypothesis (a) holds since $\mathrm{Crit}_{2\mu}(f_j;K_j^{+2})=\varnothing$ and (b) since $|G_{r,j}|<\mu$ on $K_j^{+2}$. So Γ ↦ $C_\Gamma$,
a component of $Z(F_{r,j})$ inside $W_\Gamma\subset K_j^{+1}$, is injective. Second claim: $u=F_{r,j}$, $g=G_{r,j}$, thresholds μ, $\ell=1$, components contained in $K_j^{+1}$, tubes inside
$\operatorname{int}K_j^{+2}$. (Convexity: $\{\operatorname{dist}(\cdot,K)<1\}\subset\operatorname{int}(K+\bar B(0,1))$.) $\square$

**(9.3) The truncation inequality.** $N(f_j;K_j)\le\tilde X_j+(S_j-M)_++M\,1[\mathrm{Good}_j^c]$. *Proof.* [CB] (8.2), verbatim with (9.2): on $\mathrm{Good}_j$ the indicator in
$\tilde X_j$ is 1; if $\tilde Y_j\le M$ then $N(f_j;K_j)\le\tilde X_j$, otherwise $N(f_j;K_j)\le S_j\le M+(S_j-M)_+$; off $\mathrm{Good}_j$, $N(f_j;K_j)\le S_j$. $\square$

**Lemma 9.4 (means of the truncated counts; $m=2$).** There is an absolute $C_{\rm fr}$ such that for $n\ge n_{\rm fr}(s)$ and every $j$:
$$\mathbb E\tilde X_j\le\mathbb EN(f;\operatorname{int}C_j)+4(s+1)C_0+C_{\rm fr}(s+1)+M\,\mathbb P\{\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\}.$$
*Proof.* By (9.2), $\tilde X_j\le S_j$ unless $\sup_{K_j^{+2}}|G_{r,j}|\ge\mu$, and $\tilde X_j\le M$ always; so $\mathbb E\tilde X_j\le\mathbb ES_j+M\,\mathbb P\{\cdots\}$. Next
$S_j\le N(f_j;\operatorname{int}K_j^{+3})=N(f;\hat C_j)$, $\hat C_j:=\psi_j(\operatorname{int}K_j^{+3})$. A component of $Z(f)$ contained in $\hat C_j$ lies in $\operatorname{int}C_j$, or meets $\partial C_j$, or misses $C_j$
(if it meets $C_j$ but not $\partial C_j$, its intersection with $C_j$ is open and closed in it). So $S_j\le N(f;\operatorname{int}C_j)+\#(Z(f)\cap\partial C_j)+N(f_j;W_j)$, $W_j:=\{u:0<\operatorname{dist}(u,K_j)<3\}$
(chart invariance; $\psi_j^{-1}(\hat C_j\setminus C_j)=W_j$). $\partial C_j$ is covered by $\le4(s+1)$ arcs of $\mathcal E_{\rm co}$, so $\mathbb E\#(Z\cap\partial C_j)\le4(s+1)C_0$ (Proposition E\_K).
*The frame $W_j$.* Let $\mathcal U$ be the closed unit squares $U_l=l+[0,1]^2$, $l\in\mathbb Z^2$, meeting $W_j$, and $\mathcal S$ the unit lattice edges meeting $W_j$. A component of $Z(f_j)$ contained in $W_j$
lies in some $\operatorname{int}U_l$ with $U_l\in\mathcal U$, or meets an edge of the unit lattice at a point of $W_j$; so $N(f_j;W_j)\le\sum_{\mathcal U}N(f_j;\operatorname{int}U_l)+\sum_{\mathcal S}\#(Z(f_j)\cap\sigma)$.
Each $U_l\in\mathcal U$ contains a point $p\notin K_j$ with $\operatorname{dist}(p,K_j)<3$, so $U_l\subset N_j:=\{\operatorname{dist}(\cdot,\partial K_j)\le3+\sqrt2\}$, whose area is $\le2(3+\sqrt2)\operatorname{per}K_j+\pi(3+\sqrt2)^2$
(Steiner's formula outside, [KL] 9.6 inside) with $\operatorname{per}K_j\le2\pi\sqrt2s$ ($K_j\subset\bar B(0,\sqrt2s)$, monotonicity of perimeter for convex sets). So $|\mathcal U|\le C(s+1)$ and
$|\mathcal S|\le4|\mathcal U|$, $C$ absolute. Each $\psi_j(\sigma)$ is an arc, so $\mathbb E\#(Z(f_j)\cap\sigma)\le C_0$. For $U_l\in\mathcal U$ let $u_l$ be its centre ($|u_l|\le R_s+2$, as $N_j\subset\bar B(0,\sqrt2s+3+\sqrt2)$), $c'=\psi_j(u_l)$ and $T'$ as in
(3.5) ($n\ge n_{\rm fr}(s)$ ensures $|u_l|\cdot\frac{\sqrt2}2\le\frac n2$): $T'(U_l)$ is compact convex in $\bar B(0,\sqrt2)$ and $N(f_j;\operatorname{int}U_l)=N(f^{c',O'};\operatorname{int}T'(U_l))\le N(P_{c',O'};T'(U_l))$,
whose mean is $\le C_1(\sqrt2)$ (Proposition J\_K, one chart, $n\ge n_J(\sqrt2)$). Hence $\mathbb EN(f_j;W_j)\le C(s+1)(C_1(\sqrt2)+4C_0)=:C_{\rm fr}(s+1)$. $\square$

**(9.5) Bad cells.** $\#\{j:\mathrm{Good}_j^c\}\le B_1+B_2+B_3$ with $B_1=\#\{j:\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})\ne\varnothing\}$, $B_2=\#\{j:\mathrm{Crit}_{2\mu}(f_j;K_j^{+2})\ne\varnothing\}$,
$B_3=\#\{j:\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\}$. If $x\in\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})$ and $|G_{r,j}(x)|,|\nabla G_{r,j}(x)|<\mu$ then $x\in\mathrm{Crit}_{2\mu}(f_j;K_j^{+2})$; so
$$\mathbb P\{\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})\ne\varnothing\}\le\mathbb P\{\mathrm{Crit}_{2\mu}(f_j;K_j^{+2})\ne\varnothing\}+\mathbb P\{\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\}+\mathbb P\{\sup_{K_j^{+2}}|\nabla G_{r,j}|\ge\mu\}.\tag{9.6}$$
Only one-cell probabilities of $\nabla G_r$ enter (through (9.6)); joint control of $\nabla G_r$ over many cells, which would need covariance bounds for derivatives of $G_r$, is avoided
by treating $B_2$ with Lemma N:

**Lemma 9.7 (joint near-critical points of $f$) [proved; new].** Let $m\ge2$, $\rho\ge1$, $q\in(0,1)$. There are $\mu_c(q,\rho)>0$, $D_c(\rho)\ge2$ and $n_c(\rho)$ such that for $n\ge n_c$,
$\mu\le\mu_c$, charts $(c_j,O_j)_{j\in S}$ with pairwise $\delta(c_j,c_k)\ge D_c/\sqrt n$ and compact $E_j\subset\bar B(0,\rho)$:
$\mathbb P(\bigcap_{j\in S}\{\mathrm{Crit}_\mu(f^{c_j,O_j};E_j)\ne\varnothing\})\le q^{|S|}$.
*Proof.* By Remark 5.3, $\mathrm{Crit}_\mu(f^{c_j,O_j};E_j)\subset\mathrm{Crit}_{\mu'}(P_j;E_j)$, $\mu'=\kappa(\rho)\mu\le1$. Fix $t\ge2m_*(\rho+2)$ with $e^{-t^2/(16\sigma_N(\rho+2)^2)}\le q/2$, let
$\alpha_j=\{\Psi^*_{c_j,O_j}(\rho+2)>t\}$, $K=2mt$. On $\alpha_j^c$, Cauchy on unit polydiscs gives $\|D^2P_j\|_{\rm op}\le K$ on $\bar B(0,\rho+1)$. Let $h=\min(1,\mu'/K)/\sqrt m$. If
$x\in\mathrm{Crit}_{\mu'}(P_j;E_j)$ and $y\in h\mathbb Z^m$ is nearest to $x$, then $|y-x|\le\min(1,\mu'/K)/2$, $|\nabla P_j(y)|\le\mu'+K|y-x|\le2\mu'$ and
$|P_j(y)|\le\mu'+\mu'|y-x|+K|y-x|^2/2\le2\mu'$. So the event is contained in $\bigcap_S(\alpha_j\cup\gamma_j)$, $\gamma_j=\{\exists y\in h\mathbb Z^m\cap\bar B(0,\rho+1):|P_j(y)|\le2\mu',|\nabla P_j(y)|\le2\mu'\}$.
(N2) gives $\mathbb P(\bigcap_A\alpha_j)\le(q/2)^{2|A|}$; (N3) (separation $D_N(\rho+1)$, $\lambda_0=\lambda_0(\rho+1)$) and a union over grid points give $\mathbb P(\bigcap_G\gamma_j)\le g^{|G|}$ with
$g=(2(\rho+2)/h)^m(4\mu')^{m+1}(\pi\lambda_0)^{-(m+1)/2}\le C(\rho,m)(1+t)^m\mu$. As in Step 4 of §7, the probability is $\le(q/2+g^{1/2})^{|S|}\le q^{|S|}$ once $g^{1/2}\le q/2$, which
defines $\mu_c$. $D_c=\max(2,D_N(\rho+1))$, $n_c=\max(n_N(\rho+1),100m(\rho+2)^2)$. $\square$

**Lemma 9.8 (few bad cells) [proved].** Let $\bar\delta\in(0,1]$ and $\rho=R_s$. Split $J$ into classes $J_1,\dots,J_{P_c}$ with $\delta(C_j,C_k)\ge D_c(\rho)/\sqrt n$ inside a class
($P_c\le1+A_m(2D_c/s+2\sqrt m)^m$ by (3.7) and greedy colouring), and into classes $J'_1,\dots,J'_P$ with $\sqrt n\,\delta(C_j,C_k)>2\pi r+4$ inside a class ($P\le1+A_m(2(2\pi r+4)/s+2\sqrt m)^m$).
Suppose $\mu\le\mu_c(\bar\delta/(e^2P_c),\rho)/2$, and that the right side of (9.6) is $\le\bar\delta/2$ for all $j$, and $\mu\sqrt{\bar\delta}\ge2m_H$, $m_H:=\max_j(\mathbb E\sup_{\psi_j(K_j^{+2})}G_r^2)^{1/2}$. Then for
$n\ge\max(n_c(\rho),4r^2,ms^2)$:
$$\mathbb P\{B_1\ge\bar\delta|J|\}\le e^{-\bar\delta^2|J|/(2P)},\qquad\mathbb P\{B_2\ge\bar\delta|J|\}\le P_ce^{-\bar\delta|J|/P_c},\qquad\mathbb P\{B_3\ge\bar\delta|J|\}\le e^{-\mu^2\bar\delta|J|/(8\sigma_H^2)},$$
with $\sigma_H^2:=3\sup_j\sum_ke^{-(\sqrt n\delta(C_j,C_k)-4)_+^2/(2\pi^2)}\le3\sum_{t\ge0}A_m(2(t+1)/s+2\sqrt m)^me^{-(t-4)_+^2/(2\pi^2)}=:\sigma_*^2<\infty$ (independent of $s\ge16$, $n$, $r$).
*Proof.* $B_1$: the indicators are functions of $F_r|_{\psi_j(K_j^{+2})}$; by (3.9) $\delta(\psi_j(K_j^{+2}),\psi_k(K_k^{+2}))\ge\delta(C_j,C_k)-4/\sqrt n>2\pi r/\sqrt n\ge2\theta_0$ inside a class $J'_a$
($\arcsin x\le\pi x/2$), and these sets are compact and closures of their interiors, so the indicators in a class are independent ([KL] Lemma 6.3); their means are
$\le\bar\delta/2$ by (9.6); the upper Hoeffding bound (3.10) with $t=\bar\delta/2$, values in $[0,1]$, gives the claim. $B_2$: Lemma 9.7 (with $2\mu\le\mu_c$, $E_j=K_j^{+2}\subset\bar B(0,\rho)$, centres $c_j$
separated since $\delta(c_j,c_k)\ge\delta(C_j,C_k)$) gives, for a class $J_a$ and $k=\lceil\bar\delta|J|/P_c\rceil$, $\mathbb P\{\#\{j\in J_a:\cdots\}\ge k\}\le\binom{|J_a|}kq^k\le(e|J|q/k)^k\le(eP_cq/\bar\delta)^k\le e^{-k}$
with $q=\bar\delta/(e^2P_c)$; union over classes. $B_3$: [KL] 9.5 with $H=G_r$ on $T=\mathbb S^m$, $E_j=\psi_j(K_j^{+2})$, threshold μ, fraction $\bar\delta$, and [KL] Lemma 7.4 with
$\delta(x,y)\ge\delta(C_j,C_k)-4/\sqrt n$ for $x\in E_j$, $y\in E_k$; the row sums are bounded by grouping $k$ according to $\lfloor\sqrt n\delta(C_j,C_k)\rfloor$ and (3.7). $\square$

## 10. Theorem A₊: the upper tail for $m=2$ at speed $\sqrt n$ [proved; assembly transplanted from [CB] Theorem B]

> **Theorem A₊.** Let $m=2$. For every $\varepsilon>0$ there are $c>0$ and $C<\infty$ such that for all $n\ge1$
> $$\mathbb P\{N(f_n)>(\nu_{BF}+\varepsilon)\,4\pi n\}\le Ce^{-c\sqrt n}.$$

**Corollary A₊1 (two-sided concentration at speed $\sqrt n$).** With item (8) of the sheet ([KL] Theorem A, $m=2$, speed $n$):
$\mathbb P\{|N(f_n)-\nu_{BF}4\pi n|>\varepsilon4\pi n\}\le Ce^{-c\sqrt n}+Ce^{-cn}$. This is the Kostlan analogue of the sheet's item (5) together with (1).

*Proof of Theorem A₊.* The event shrinks as ε grows, so let $0<\varepsilon\le1$; put $\eta=\varepsilon/7$, $V=V_n=4\pi n$. Choose, in this order:
- (n1) $n_1(\eta)$ with $\mathbb EN(f_n)\le(\nu+\eta)V_n$ for $n\ge n_1$ (NS16, Theorem 3 and §2.2; see §0).
- (s) $s\ge16$ with **(s1)** $8(s+1)\log C_{\rm E}(A_*,2)\le\theta_{\rm E}(A_*,2)\,\eta v_{\min}$ and **(s2)** $4(s+1)C_0+C_{\rm fr}(s+1)\le\eta v_{\min}$, where $v_{\min}=3^{-3/2}s^2/4$
  (possible since $v_{\min}/s\to\infty$; $A_*$, $C_0$, $C_{\rm fr}$ are absolute: Lemma 6.1, Proposition E\_K, Lemma 9.4). Put $R_s=\sqrt2s+3$, take $D_J=D_J(R_s)$, $C_J=C_J(R_s)$,
  $c_J$ from Proposition J\_K, and $P_1=1+\lfloor A_2(2D_J/s+2\sqrt2)^2\rfloor$.
- (M) $M\in\mathbb N$, $M\ge\max(\eta v_{\min},M_0(C_J,c_J,\eta v_{\min},P_1))$ ($M_0$ from [CB] Lemma H); $\bar\delta=\eta v_{\min}/(3M)\in(0,1]$.
- (μ) $\mu\in(0,1]$ with $2\mu\le\mu_c(\bar\delta/(e^2P_c),R_s)$ (Lemma 9.7; $P_c$ as in Lemma 9.8, it depends on $s$ only) and $2\mu\le\mu_*(\bar\delta/4,R_s)$ (Lemma 10.2′).
- (r) $r\ge1$ with $C_m\mu^{-p}(R_s+1)^2e^{-pr^2/64}\le\min(\bar\delta/4,\eta v_{\min}/M)$ (Lemma 10.1′(b)) and $C_m(R_s+1)^{1/2}e^{-r^2/64}\le\mu\sqrt{\bar\delta}/2$ (Lemma 10.1′(a)).
  Then $P=1+\lfloor A_2(2(2\pi r+4)/s+2\sqrt2)^2\rfloor$.
- (n0) $n_0\ge\max(n_1,2s^2,400,4r^2,n_J(R_s),n_J(\sqrt2),n_c(R_s),n_{\rm fr}(s),n_8(R_s))$ such that $|J|\ge P_1/(\eta v_{\min})$ for $n\ge n_0$ ($|J|=3K^2\ge12n/s^2$).

Let $n\ge n_0$. *Deterministic step.* By (9.1), (9.2), (9.3),
$$N(f)\le2\sum_J\tilde X_j+2\sum_J(S_j-M)_++2M(B_1+B_2+B_3)+2\sum_{e\in\mathcal E_{\rm co}}\#(Z(f)\cap e).\tag{10.1}$$
*Means.* By Lemma 9.4, (s2) and (r): $\sum_J\mathbb E\tilde X_j\le\sum_J\mathbb EN(f;\operatorname{int}C_j)+2\eta v_{\min}|J|$. The open sets $\pm\operatorname{int}C_j$ are pairwise disjoint and
$N(f;\operatorname{int}(-C_j))=N(f;\operatorname{int}C_j)$, so $2\sum_JN(f;\operatorname{int}C_j)\le N(f)$ ([KL] 9.2(b)), and by (n1) $\sum_J\mathbb E\tilde X_j\le\frac12(\nu+\eta)V+2\eta v_{\min}|J|$.
*Six exceptional events.*
(E1) $\sum_{\mathcal E_{\rm co}}\#(Z\cap e)>\eta v_{\min}|J|$. By Proposition E\_K (Lemma 6.1: $A_*$-admissible, $|\mathcal E_{\rm co}|\le4(s+1)|J|$) and Chebyshev, its probability is
$\le\exp(-\theta_{\rm E}\eta v_{\min}|J|+4(s+1)|J|\log C_{\rm E})\le e^{-\theta_{\rm E}\eta v_{\min}|J|/2}$ by (s1).
(E2) $\sum_J\tilde X_j\ge\sum_J\mathbb E\tilde X_j+\eta v_{\min}|J|$. In a class $J'_a$ of Lemma 9.8 the $\tilde X_j$ are independent (functions of $F_r$ on the sets $\psi_j(K_j^{+2})$, as for $B_1$
there); the upper Hoeffding bound gives probability $\le e^{-2(\eta v_{\min})^2|J|/(PM^2)}$.
(E3) $\sum_J(S_j-M)_+\ge\eta v_{\min}|J|$. Colour $J$ into $\le P_1$ classes with $\delta(C_j,C_k)\ge D_J/\sqrt n$ inside a class ((3.7), greedy). For $B$ inside a class and integers
$k_j\ge1$, Proposition J\_K ($E_j=K_j^{+2}$, compact convex in $\bar B(0,R_s)$; centres separated as $\delta(c_j,c_k)\ge\delta(C_j,C_k)$) gives $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_BC_Je^{-c_J\sqrt{k_j}}$.
[CB] Lemma H (with $P_1$ classes and $\eta v_{\min}$ in place of η; admissible by (M), (n0)) bounds the probability by $P_1\exp(-\frac{c_J}8\sqrt{\eta v_{\min}|J|/P_1})$.
(E4)–(E6) $B_i\ge\bar\delta|J|$, $i=1,2,3$: by Lemma 9.8, whose hypotheses hold by (μ) and (r) (the right side of (9.6) is $\le\bar\delta/4+\bar\delta/4$), the probabilities are
$\le e^{-\bar\delta^2|J|/(2P)}$, $P_ce^{-\bar\delta|J|/P_c}$, $e^{-\mu^2\bar\delta|J|/(8\sigma_*^2)}$.
*Conclusion.* Outside (E1)–(E6): $\sum_J\tilde X_j\le\frac12(\nu+\eta)V+3\eta v_{\min}|J|$, $\sum_J(S_j-M)_+\le\eta v_{\min}|J|$, $M(B_1+B_2+B_3)\le3M\bar\delta|J|=\eta v_{\min}|J|$ and
$\sum_{\mathcal E_{\rm co}}\#(Z\cap e)\le\eta v_{\min}|J|$, so (10.1) and $v_{\min}|J|\le\sum_J\operatorname{vol}_n(C_j)=V/2$ give
$$N(f)\le(\nu+\eta)V+12\eta v_{\min}|J|\le(\nu+7\eta)V=(\nu+\varepsilon)V.$$
So $\{N(f_n)>(\nu+\varepsilon)V_n\}\subset$ (E1)∪…∪(E6) — measurable events, so no measurability of $N(f_n)$ is needed — and its probability is
$\le C'e^{-c'\sqrt{|J|}}\le C'e^{-c''\sqrt n}$, the slowest term being (E3) and all others $\le e^{-c|J|}$. For $n<n_0$ enlarge $C$. $\blacksquare$

*Remark 10.2 (where $\sqrt n$ comes from).* Exactly as in [CB] Remark 8.1: only (E3) is slower than $e^{-c|J|}$, because Proposition J\_K gives joint tails $e^{-c\sqrt k}$ for
box counts. Every other step runs at speed $|J|\asymp n$. Joint tails $e^{-ck}$ for the box counts $S_j$ (the Kostlan analogue of Lemma U) would give speed $n$ by [CB]
Lemma H′.

## 11. Theorem B′\_K: large components for $m=2$ at speed $n$ [proved; transplanted from [CB] Theorem B′]

For a set $A$ in a chart let $N^{\ge\delta}(u;A)$ be the number of components of $Z(u)$ contained in $A$ of Euclidean diameter $\ge\delta$; on the sphere, $N^{\ge\delta}(f;U)$ counts
components contained in $U$ of geodesic diameter $\ge\delta/\sqrt n$, and $N^{\ge\delta}(f)=N^{\ge\delta}(f;\mathbb S^m)$. Measurability of $N^{\ge\delta}$ is not checked; $\mathbb P$ of events defined
by it is outer probability, and every bound below is by inclusion in measurable events ([CB] (B11)).

> **Theorem B′\_K.** Let $m=2$. For every $\varepsilon>0$ and $\delta\in(0,1]$ there are $c>0$, $C<\infty$ such that for all $n\ge1$
> $$\mathbb P\{N^{\ge\delta}(f_n)>(\nu_{BF}+\varepsilon)4\pi n\}\le Ce^{-cn}.$$
> Here $\nu_{BF}$ is the constant of **all** components; as in [CB] §9 this is not concentration of $N^{\ge\delta}$ about its own mean.

**Corollary B′\_K1.** For $m=2$, $\varepsilon>0$, $\delta\in(0,1]$: $\mathbb P\{N(f_n)>(\nu+\varepsilon)4\pi n\}\le Ce^{-cn}+\mathbb P\{N^{<\delta}(f_n)>\frac\varepsilon2 4\pi n\}$, where $N^{<\delta}$ counts the
components of geodesic diameter $<\delta/\sqrt n$. So only components of diameter $o(1/\sqrt n)$ can prevent the speed $n$ in (a).

*Proof.* As the proof of Theorem A₊ with the following changes. Put $h=\delta/2$.
(i) (9.1) holds for $N^{\ge\delta}$ (already stated), and $N^{\ge\delta}(f;\operatorname{int}C_j)\le N^{\ge\delta}(f_j;K_j)$: $\psi_j$ is $n^{-1/2}$-Lipschitz, so a component of geodesic diameter $\ge\delta/\sqrt n$ has
chart diameter $\ge\delta$.
(ii) Let $\mathcal G_j$ be the set of edges of the lattice $h\mathbb Z^2$ meeting $K_j^{+2}$ ($|\mathcal G_j|\le n_h:=2(2R_s/h+3)^2$) and $S^{(\delta)}_j=\sum_{\sigma\in\mathcal G_j}\#(Z(f_j)\cap\sigma)$. A connected set of
diameter $\ge2h$ meets an edge (a connected subset of the complement of the grid lines lies in one open square, of diameter $h\sqrt2<2h$), so
$N^{\ge\delta}(f_j;K_j^{+2})\le S^{(\delta)}_j$, and as in [CB] (9.1), using (9.2):
$N^{\ge\delta}(f_j;K_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M\,1[\mathrm{Good}_j^c]$ (on $\mathrm{Good}_j$: $N^{\ge\delta}(f_j;K_j)\le\min(\tilde Y_j,S^{(\delta)}_j)\le\min(\tilde Y_j,M)+(S^{(\delta)}_j-M)_+$; off it,
$N^{\ge\delta}(f_j;K_j)\le S^{(\delta)}_j$).
(iii) *Truncation tails at speed $|J|$.* The indexed family $\mathcal E^{(\delta)}=(\psi_j(\sigma))_{j\in J,\sigma\in\mathcal G_j}$ consists of arcs (length $\le h/\sqrt n$). It is $A^{(\delta)}$-admissible with
$A^{(\delta)}=36A_2n_h$: an arc from cell $j$ has its midpoint in $\psi_j(K_j^{+3})\subset\{d(\cdot,C_j)\le3/\sqrt n\}$, so $\delta(c_e,x)\le t/\sqrt n$ forces $\delta(C_j,x)\le(t+3)/\sqrt n$, which by (3.7)
holds for at most $A_2(2(t+3)/s+2\sqrt2)^2\le36A_2(1+t)^2$ cells, each contributing $\le n_h$ arcs. Let $\theta_1=\theta_{\rm E}(A^{(\delta)},2)$, $C_1'=C_{\rm E}(A^{(\delta)},2)$. For $B\subset J$, the sub-family
$\mathcal E^{(\delta)}_B=(\psi_j(\sigma))_{j\in B,\sigma\in\mathcal G_j}$ is $A^{(\delta)}$-admissible, $\sum_{j\in B}S^{(\delta)}_j=\sum_{e\in\mathcal E^{(\delta)}_B}\#(Z\cap e)$ and $|\mathcal E^{(\delta)}_B|\le n_h|B|$. Using $e^{\theta(x-M)_+}\le1+e^{\theta(x-M)}$ and
expanding the product,
$$\mathbb Ee^{\theta_1\sum_J(S^{(\delta)}_j-M)_+}\le\sum_{B\subset J}e^{-\theta_1M|B|}\,\mathbb Ee^{\theta_1\sum_{\mathcal E^{(\delta)}_B}\#(Z\cap e)}\le(1+e^{-\theta_1M}C_1'^{\,n_h})^{|J|}.$$
In (M) replace $M\ge M_0$ by $e^{-\theta_1M}C_1'^{\,n_h}\le\theta_1\eta v_{\min}/2$ (keep $M\ge\eta v_{\min}$); Chebyshev and $\log(1+y)\le y$ give
$\mathbb P\{\sum_J(S^{(\delta)}_j-M)_+>\eta v_{\min}|J|\}\le e^{-\theta_1\eta v_{\min}|J|/2}$. This replaces (E3); Lemma H and the joint (multi-chart) part of Proposition J\_K are not used ($P_1$ and the condition $|J|\ge P_1/(\eta v_{\min})$ are dropped); the one-chart mean $C_1(\sqrt2)$ of Proposition J\_K still enters through Lemma 9.4 and (s2), and $n_0$ keeps $n_J(\sqrt2)$.
*Conclusion.* (E1), (E2), (E4)–(E6) are unchanged (the variables $\tilde X_j$, $B_i$ do not involve δ). Outside the six events, $N^{\ge\delta}(f)\le(\nu+7\eta)V$ exactly as in §10, and now all six
probabilities are $\le Ce^{-c|J|}\le Ce^{-c'n}$. $\blacksquare$

# Part III. Dimensions $m\ge3$

## 12. (c) at speed $\sqrt n$ for every $m$, and (b) at speed $n^{m/(2(m-1))}$

**12.1 What is dimension-free.** Lemma K, Lemma N, Remark 5.3, Proposition E\_K, §8, the definitions of §9 with (9.2), (9.3), (9.5), (9.6), Lemma 9.7, Lemma 9.8 and
the events (E2), (E4)–(E6) of §10 are written for general $m$ (with (3.7) and $A_m$) and hold for every $m\ge2$ as they stand. Four places use $m=2$: Lemma 6.1 and (9.1)
(cell boundaries are unions of arcs, so components meeting them are counted by points), Proposition J\_K (planar Lemma T), and the frame bound of Lemma 9.4 (unit-lattice
edges are arcs). For $m\ge3$, $\partial C_j$ is $(m-1)$-dimensional and a component of $Z(f)$ may meet it in a set of any dimension $\le m-2$. Points on arcs are replaced by
components on pieces of great $k$-spheres, $1\le k\le m-1$ (12.4), whose counts have joint tails $e^{-c\kappa^{1/k}}$ (12.3). For (a)/(c) this costs nothing (the cell term
already runs at speed $|J|^{1/m}$); for (b) it is the bottleneck (12.8–12.10).

**12.2 Lemma T\_k [proved; [CB] Lemma T with two replacements].** Let $k\ge2$, $Q\subset\mathbb R^k$ compact convex, $O\supset Q$ open, $u\in C^2(O)$ with $\nabla u\ne0$ on $Z(u)$. Then
(i) $N(u;Q)\le\#\{x\in Q:x$ a local extremum of $u$, $u(x)\ne0\}$; (ii) if $P$ is a real polynomial of degree $\le d$ ($d\ge1$) with $|u-P|\le\tau$ on $Q$, then
$N(u;Q)\le2(d-1)^k+E_{2\tau}(u;Q)$.
*Proof.* Steps 1–7 of [CB] Lemma T with these changes. A component Γ of $Z(u)$ contained in $Q$ is closed in $O$ and contained in $Q$, hence compact; it is a connected
$C^2$ hypersurface (implicit function theorem). The Jordan curve theorem is replaced by the Jordan–Brouwer separation theorem for compact connected $C^1$ hypersurfaces
(E. L. Lima, Amer. Math. Monthly 95 (1988); Guillemin–Pollack, *Differential Topology*, Ch. 2 §5): $\mathbb R^k\setminus\Gamma$ has exactly two components, $D_\Gamma$ bounded and $E_\Gamma$ unbounded,
and $\partial D_\Gamma=\partial E_\Gamma=\Gamma$. In Step 1 half-planes become open half-spaces; Step 2 (the flow box $\Psi:\Gamma\times(-\mu,\mu)\to W_\Gamma$; $A^\pm$ are connected because Γ is) and
Steps 3–6 are unchanged (discs become balls). In Step 7 the bounded components $V_1,\dots,V_\ell$ of $\{p>t\}$ give, for small $a\in\mathbb R^k$ with $-a$ a regular value of $\nabla p$
(Sard), distinct points $z_i\in V_i$ with $\nabla p(z_i)=-a$ and $D^2p(z_i)$ invertible, i.e. nondegenerate real common zeros of $g_l=\partial_lp+a_l$ ($l\le k$, degree $\le d-1$). The
planar gcd argument is replaced by: a nondegenerate real zero is an isolated point of the complex variety $V=\{g_1=\dots=g_k=0\}\subset\mathbb C^k$ (holomorphic inverse function
theorem); an isolated point of $V$ is an irreducible component of the intersection of the projective closures of the hypersurfaces $\{g_l=0\}$; and by the refined Bézout
theorem (W. Fulton, *Intersection Theory*, Example 8.4.6: the degrees of the irreducible components of an intersection of hypersurfaces in $\mathbb P^k$ add up to at most the
product of their degrees) there are at most $\prod_l\deg g_l\le(d-1)^k$ of them. (If some $g_l$ is constant, or $d=1$, then $D^2p$ has a zero row everywhere and $\ell=0$.) So
$\ell\le(d-1)^k$, and Steps 5–7 give (ii). $\square$

**12.3 $k$-charts and Proposition J\_K^mix.** For $1\le k\le m$ a *$k$-chart* is a pair $(c,O)$, $c\in\mathbb S^m$, $O:\mathbb R^k\to c^\perp$ a linear isometry; $\psi_{c,O}$, $P_{c,O}$ ($w\in\mathbb C^k$) and
$f^{c,O}$ are defined by the formulas of §3. Extending $O$ to an isometry $\bar O:\mathbb R^m\to c^\perp$ gives $P_{c,O}(w)=P_{c,\bar O}(w,0)$ and $\psi_{c,O}(u)=\psi_{c,\bar O}(u,0)$; so $\psi_{c,O}$ maps $\mathbb R^k$
diffeomorphically onto the open hemisphere $\{x\cdot c>0\}$ of the great $k$-sphere $\mathbb S_{c,O}:=\mathbb S^m\cap\operatorname{span}(c,O\mathbb R^k)$, it maps affine $l$-planes into great $l$-spheres, it is
$n^{-1/2}$-Lipschitz, and (3.3) holds. The restriction of $f$ to $\operatorname{span}(c,O\mathbb R^k)\cong\mathbb R^{k+1}$ is the Kostlan polynomial in $k+1$ variables (covariance $(x\cdot y)^n$), so for
$k\ge2$ ([KL] Lemma 10.2 in dimension $k$) a.s. $f|_{\mathbb S_{c,O}}$ has no singular zero and $\nabla P_{c,O}\ne0$ on $Z(P_{c,O})\cap\mathbb R^k$.

> **Proposition J\_K^mix [proved; §7 with the changes below].** Let $R\ge1$. There are $D_J(R)$, $C_J(R)$, $n_J(R)$ (depending also on $m$) such that, with $c_J=(\log2)/32$:
> for $n\ge n_J$, every finite family of $k_a$-charts $(c_a,O_a)_{a\in S}$ with $2\le k_a\le m$ and pairwise $\delta(c_a,c_b)\ge D_J/\sqrt n$, all compact convex $E_a\subset\bar B(0,R)\subset\mathbb R^{k_a}$
> and all integers $\kappa_a\ge1$,
> $$\mathbb P\{N(P_a;E_a)\ge\kappa_a\ \ \forall a\in S\}\le\prod_{a\in S}C_Je^{-c_J\kappa_a^{1/k_a}}.$$
> For $k_a=m=2$ this is Proposition J\_K. One chart: $\mathbb EN(P_{c,O};E)\le C_1(R):=\max_{2\le k\le m}\sum_{\kappa\ge1}C_Je^{-c_J\kappa^{1/k}}$.

*Proof.* Write $k=k_a$. *Lemma N for $k$-charts.* $\Psi^*_{c,O}(\rho):=\max_{D(0,\rho)}|P_{c,O}|$ ($D(0,\rho)\subset\mathbb C^k$) is $\le\Psi^*_{c,\bar O}(\rho)$, so (N1) and (N2) hold verbatim. In (N3) the vector
$(P_a(y_a),\nabla P_a(y_a))$ ($\nabla$ in $\mathbb R^k$) is a sub-vector of $(P_{c_a,\bar O_a}(y_a,0),\nabla P_{c_a,\bar O_a}(y_a,0))$; the joint covariance of the family is a principal submatrix of the
matrix of (N3), so its smallest eigenvalue is $\ge\lambda_0/2$ (Cauchy interlacing) and the density is $\le(\pi\lambda_0)^{-\sum_a(k_a+1)/2}$.
*Step 1.* Treat $\kappa_a\ge\kappa_0(R)\ge4$ (Step 0 of §7). Put $d_a=\lfloor(\kappa_a/4)^{1/k}\rfloor+2$, so $2(d_a-2)^k\le\kappa_a/2<\kappa_a$ and $d_a\ge(\kappa_a/4)^{1/k}+1$. There are $\le(l+1)^{k-1}$
multi-indices of order $l$, so Cauchy on $D(0,2R)$ gives $|P_a-T_{d_a}|\le\tau_a:=\Psi^*_a\sum_{l\ge d_a}(l+1)^{k-1}2^{-l}\le C_kd_a^{k-1}2^{-d_a}\Psi^*_a$ on $[-R,R]^k$, and Lemma T\_k(ii) gives,
a.s. on $\{N(P_a;E_a)\ge\kappa_a\}$, a local extremum $x\in E_a$ of $P_a$ with $0<|P_a(x)|\le2\tau_a$.
*Step 2.* $t_a=2^{d_a/(2(k+1))}$, $\eta_a=2C_kd_a^{k-1}2^{-d_a}t_a$, $K_a=2kt_a$, $h_a=\eta_a/(K_a\sqrt k)$, $\alpha_a=\{\Psi^*_a>t_a\}$. On $\alpha_a^c$: $|P_a(x)|\le\eta_a$; Cauchy on unit
polydiscs gives $\|D^2P_a\|_{\rm op}\le K_a$ on $\bar B(0,R+2)$; the nearest $y\in h_a\mathbb Z^k$ to $x$ has $|y-x|\le\eta_a/(2K_a)\le\frac12$, $|\nabla P_a(y)|\le\eta_a/2$ and
$|P_a(y)|\le\eta_a+\eta_a^2/(8K_a)\le2\eta_a$. So a.s. $\{N(P_a;E_a)\ge\kappa_a\}\subset\alpha_a\cup\gamma_a$, $\gamma_a=\{\exists y\in h_a\mathbb Z^k\cap\bar B(0,R+1):|P_a(y)|\le2\eta_a,\ |\partial_lP_a(y)|\le\eta_a\ \forall l\}$.
*Step 3.* (N2): $\mathbb P(\bigcap_A\alpha_a)\le\prod_Aa_a$, $a_a=\exp(-2^{d_a/(k+1)}/(8\sigma_N^2))$. (N3) and a union over $\le(2(R+2)/h_a)^k$ grid points: $\mathbb P(\bigcap_G\gamma_a)\le\prod_Gg_a$,
$g_a=(2(R+2)/h_a)^k\,4\eta_a(2\eta_a)^k(\pi\lambda_0)^{-(k+1)/2}=C(R)\,\eta_aK_a^k=C(R)\,d_a^{k-1}2^{-d_a/2}$.
*Step 4.* As in §7: the probability is $\le\prod_S(a_a^{1/2}+g_a^{1/2})$, and $a_a^{1/2}+g_a^{1/2}\le C(R)2^{-d_a/8}\le C(R)\exp(-\frac{\log2}8(\kappa_a/4)^{1/k})\le C(R)e^{-c_J\kappa_a^{1/k}}$
($4^{-1/k}\ge\frac12$). $D_J,n_J$ as in §7 (with $D_N(R+1)$, $n_N(R+1)$, $200\rho_J^2$). $\square$

**12.4 Pieces of great spheres; the face recursion [proved; new bookkeeping].** For a closed set $G$ contained in a great $k$-sphere $\mathbb S_G$ ($1\le k\le m-1$) let $\operatorname{relint}G$ be
its interior relative to $\mathbb S_G$ and
$$N^\circ(G):=\#\{\text{components of }Z(f|_{\mathbb S_G})\text{ contained in }\operatorname{relint}G\}\ (k\ge2),\qquad N^\circ(G):=\#(Z(f)\cap\operatorname{relint}G)\ (k=1).$$
A *$k$-piece* is $G=\psi_{c,O}(E)$ with $(c,O)$ a $k$-chart and $E\subset\mathbb R^k$ compact convex with nonempty interior; then $\mathbb S_G=\mathbb S_{c,O}$, $\operatorname{relint}G=\psi_{c,O}(\operatorname{int}E)$, and by
[KL] Lemma 8.4 on $\mathbb S_G\cong\mathbb S^k$ and (3.3), $N^\circ(G)=N(f^{c,O};\operatorname{int}E)\le N(P_{c,O};E)$ for $k\ge2$.

**Lemma 12.1 (recursion).** Let χ be a face chart $y_i(\cdot/\sqrt n)$ or a centred chart $\psi_{c,O}$, and Φ a closed $k$-dimensional cube ($1\le k\le m-1$) in an affine $k$-plane, inside the
domain of χ. Then χ maps every face $\Phi'$ of Φ onto a closed subset of a great $(\dim\Phi')$-sphere, and if $f$ vanishes at no vertex of Φ,
$$\#\{\text{components of }Z(f)\cap\chi(\Phi)\}\le\sum_{\Phi'\text{ face of }\Phi,\ \dim\Phi'\ge1}(k-\dim\Phi')!\,N^\circ(\chi(\Phi')).$$
*Proof.* Let $G=\chi(\Phi)$. A component Λ of the compact set $Z(f)\cap G$ either lies in $\operatorname{relint}G$ — then it is a component of $Z(f|_{\mathbb S_G})$ contained in $\operatorname{relint}G$ ([KL] 9.2(a)
on $\mathbb S_G$, since $Z(f|_{\mathbb S_G})\cap G=Z(f)\cap G$ and $G$ is the closure of $\operatorname{relint}G$) — or it meets $\chi(\partial\Phi)=\bigcup_{\text{facets}}\chi(\Phi')$, and then it contains a component of $Z(f)\cap\chi(\Phi')$
for a facet $\Phi'$. Distinct Λ are disjoint, so $\#\{\Lambda\}\le N^\circ(G)+\sum_{\text{facets}}\#\{\text{components of }Z(f)\cap\chi(\Phi')\}$. Induct on $k$ (for $k=1$ the facets are vertices, where $f\ne0$); a face
of dimension $l$ is reached from Φ by $(k-l)!$ chains of facets. $\square$

**The boundary family.** Let $m\ge3$. For $j=(i,k')\in J$ subdivide each of the $2m$ facets of $Q_j$ into $\lceil s'\rceil^{m-1}$ closed $(m-1)$-cubes of side $s'/\lceil s'\rceil\in[\frac89,1]$ (all in the
lattice $-\sqrt n\mathbf1+(s'/\lceil s'\rceil)\mathbb Z^m$), and let $\mathcal G$ be the indexed family of all pairs (subcube Φ, face $\Phi'$ of Φ with $\dim\Phi'\ge1$), with pieces $G=y_i(\Phi'/\sqrt n)$;
$\mathcal G^{(k)}$ = those with $\dim\Phi'=k$, $\mathcal G(j)$ = those coming from $Q_j$. A.s. $f$ vanishes at none of the countably many vertices.
- **(12.1)** A.s. $N(f)\le2\sum_JN(f;\operatorname{int}C_j)+2(m-1)!\sum_{G\in\mathcal G}N^\circ(G)$, and the same with $N^{\ge\delta}$ in the first term.
- **(12.2)** $|\mathcal G(j)|\le2m3^{m-1}(s+1)^{m-1}$, so $|\mathcal G^{(k)}|\le2m3^{m-1}(s+1)^{m-1}|J|$.
- **(12.3)** Every $G\in\mathcal G^{(k)}$ is a $k$-piece $G=\psi_G(E_G)$, $\psi_G=\psi_{c_G,O_G}$, with $c_G=y_i(u_{\Phi'}/\sqrt n)\in C_j$ ($u_{\Phi'}$ the centre of $\Phi'$) and $E_G\subset\bar B(0,\sqrt m)$ compact
  convex; for $k=1$, $G$ is an arc (§6).
- **(12.4)** For $x\in\mathbb S^m$, $t\ge0$: $\#\{G\in\mathcal G:\delta(c_G,x)\le t/\sqrt n\}\le A_{\mathcal G}(1+t)^m$, $A_{\mathcal G}=A_{\mathcal G}(m)$ (independent of $s,n$). In particular $\mathcal G^{(1)}$ is $(\frac32)^mA_{\mathcal G}$-admissible.

*Proofs.* (12.1): as (9.1): a component of $Z(f)$ meeting $B=\bigcup_J\partial C_j$ meets some $y_i(\Phi/\sqrt n)$ (these cover $\partial C_j=y_i(\partial Q_j/\sqrt n)$), hence contains a component of
$Z(f)\cap y_i(\Phi/\sqrt n)$ — injectively, by disjointness; apply Lemma 12.1 ($k=m-1$, $(m-1-\dim\Phi')!\le(m-1)!$). (12.2): $\lceil s'\rceil\le s+1$, and an $(m-1)$-cube has $\le3^{m-1}$ faces.
(12.3): [KL] Lemma 8.1(a) at $u_{\Phi'}$, with an isometry $O':\mathbb R^m\to c_G^\perp$ chosen so that $O'(\mathbb R^k\times0)=c_G^\perp\cap\operatorname{span}\mathbb S_G$, gives $y_i(u/\sqrt n)=\psi_{c_G,O'}(T(u))$ with
$T(u_{\Phi'}+h)=Ah/(1+b\cdot h)$, $|A|\le1$, $|b|\le n^{-1/2}$. $y_i$ maps the affine $k$-plane of $\Phi'$ into $\mathbb S_G$ and $\psi_{c_G,O'}^{-1}(\mathbb S_G)=\mathbb R^k\times0$, so $T(\Phi')\subset\mathbb R^k\times0$; $T$ is
projective, so $E_G:=T(\Phi')$ is compact convex; $|h|\le\sqrt k/2$ gives $|T|\le2|h|\le\sqrt m$; $O_G:=O'|_{\mathbb R^k}$. For $k=1$: $y_i(\cdot/\sqrt n)$ is $n^{-1/2}$-Lipschitz ([KL] (8.1)). (12.4): $u_{\Phi'}$
lies in the half-lattice $-\sqrt n\mathbf1+\frac{s'}{2\lceil s'\rceil}\mathbb Z^m$ (spacing $\ge\frac49$), a lattice face is determined by its centre, and a face lies in $\le C_m$ indexed pairs. On $[-1,1]^m$,
$d(y_i(v),y_i(v'))\ge|v-v'|/(1+m)$ (the image of $[v,v']$ is a geodesic arc in $\mathbb F_i$ of length $<\pi$, and the singular values of $Dy_i$ are $\ge(1+m)^{-1}$). So, for each face chart and each of
$\pm x$, the centres with $\delta(c_G,x)\le t/\sqrt n$ lie in a chart ball of radius $(1+m)t$, which contains $\le C_m(1+t)^m$ half-lattice points. $\square$

**12.5 Lemma H\_a [proved; [CB] Lemma H with $\sqrt{\cdot}$ replaced by a power].** Let $a\in(0,1]$, $C\ge1$, $c>0$, and let $(S_j)_{j\in J}$ be $\mathbb Z_{\ge0}$-valued random variables, $J=J_1\sqcup\dots\sqcup J_P$,
such that for every class $J_b$, $B\subset J_b$ and integers $\kappa_j\ge1$: $\mathbb P\{S_j\ge\kappa_j\ \forall j\in B\}\le\prod_BCe^{-c\kappa_j^a}$.
(i) For $\eta>0$ there is $M_0(C,c,a,\eta,P)$ such that for $M\ge M_0$ and $|J|\ge P/\eta$: $\mathbb P\{\sum_J(S_j-M)_+\ge\eta|J|\}\le P\exp(-\frac c8(\eta|J|/P)^a)$.
(ii) With $C'':=C\sum_{k\ge1}e^{-ck^a/2}$: for $x\ge\max(P,2PC''|J|)$, $\mathbb P\{\sum_JS_j\ge x\}\le P\exp(-\frac c8(x/P)^a)$.
*Proof.* By a union bound over classes it suffices to show $\mathbb P\{\sum_{J_b}(S_j-M)_+\ge y\}\le e^{-cy^a/8}$ for $y=\eta|J|/P$ in (i), resp. with $M=0$ and $y=x/P$ in (ii); note $y\ge1$. If the
sum is $\ge y$ then $\sum_{J_b}\min((S_j-M)_+,y)\ge y$. Put $\theta=c/(4y^{1-a})$ and $w_k=e^{\theta\min(k,y)}-e^{\theta\min(k-1,y)}\ge0$, so $e^{\theta\min((S-M)_+,y)}=1+\sum_{k\ge1}w_k1[S\ge M+k]$; $w_k=0$ for
$k>\lceil y\rceil$, and for $k\le\lceil y\rceil\le2y$, $w_k\le\theta e^{\theta k}$ with $\theta k=\frac c4k^a(k/y)^{1-a}\le\frac c42^{1-a}k^a\le\frac c2k^a$. Expanding the product over $J_b$ and using the hypothesis for each
subset and each choice of $(k_j)$: $\mathbb E\prod_{J_b}e^{\theta\min((S_j-M)_+,y)}\le(1+\beta)^{|J_b|}$, $\beta=\sum_kw_kCe^{-c(M+k)^a}$. (ii): $\beta\le\theta C''$, so by Chebyshev the probability is
$\le e^{-\theta y+\theta C''|J|}\le e^{-\theta y/2}=e^{-cy^a/8}$ as $C''|J|\le y/2$. (i): $(M+k)^a\ge2^{a-1}(M^a+k^a)$ (concavity) and $\frac c42^{1-a}<c2^{a-1}$, so
$\beta\le\theta\,C e^{-c2^{a-1}M^a}\sum_ke^{-c2^{a-1}(1-2^{-2a})k^a}=:\theta A(M)$ with $A(M)\to0$; choose $M_0$ with $A(M_0)\le\eta/(2P)$; then $A(M)|J|\le y/2$ and the bound is $e^{-\theta y/2}$ again. $\square$

**12.6 Lemma 9.4 for $m\ge3$ (means) [proved].** There is $C'_{\rm fr}=C'_{\rm fr}(m)$ such that for $n\ge n_{\rm fr}(s)$ and every $j$:
$\mathbb E\tilde X_j\le\mathbb EN(f;\operatorname{int}C_j)+C'_{\rm fr}(s+1)^{m-1}+M\,\mathbb P\{\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\}$.
*Proof.* As Lemma 9.4, with two changes. (1) The components of $Z(f)$ contained in $\hat C_j$ that meet $\partial C_j$ number $\le(m-1)!\sum_{G\in\mathcal G(j)}N^\circ(G)$ (proof of (12.1)), and
$\mathbb EN^\circ(G)\le C_2:=\max(C_0,C_1(\sqrt m))$ by Proposition E\_K ($k=1$) and Proposition J\_K^mix (one chart, (12.3)); with (12.2) this is $\le C_m(s+1)^{m-1}$ in mean. (2) The frame: let $\mathcal U$
be the closed unit cubes $U_l=l+[0,1]^m$ meeting $W_j$. A component of $Z(f_j)$ contained in $W_j$ lies in some $\operatorname{int}U_l$, or meets a facet Φ of the unit lattice at a point $p\in W_j$, and
then Φ is a facet of a cube of $\mathcal U$ (every cube containing $p$ meets $W_j$); so by injectivity and Lemma 12.1 (chart $\psi_j$),
$N(f_j;W_j)\le\sum_{\mathcal U}N(f_j;\operatorname{int}U_l)+(m-1)!\sum_{U_l\in\mathcal U}\sum_{\Phi'}N^\circ(\psi_j(\Phi'))$ over the faces $\Phi'$ of $U_l$ with $1\le\dim\Phi'\le m-1$ (with $N^\circ$ read in $f_j$-coordinates via
[KL] Lemma 8.4). Every $U_l\in\mathcal U$ lies in $N_j=\{\operatorname{dist}(\cdot,\partial K_j)\le3+\sqrt m\}$, whose volume is $\le C_m(s+1)^{m-1}$ (Steiner's formula outside, with the quermassintegrals of
$K_j\subset\bar B(0,\sqrt ms)$ bounded by those of the ball; [KL] 9.6 inside, with the surface area of $K_j$ at most that of the ball); so $|\mathcal U|\le C_m(s+1)^{m-1}$. Re-centring at the centre of
$U_l$ (resp. of $\Phi'$) by (3.5), with $O'$ adapted to the great sphere as in (12.3), turns $U_l$ into a compact convex subset of $\bar B(0,\sqrt m)\subset\mathbb R^m$ and $\psi_j(\Phi')$ into a $k$-piece with
$E\subset\bar B(0,\sqrt m)$ (an arc if $k=1$); all means are $\le C_2$. $\square$

**12.7 Theorem C.**
> **Theorem C [proved; written as changes to §10].** Let $m\ge2$. For every $\varepsilon>0$ there are $c>0$, $C<\infty$ such that for all $n\ge1$
> $$\mathbb P\{N(f_n)>(\nu_{BF}+\varepsilon)\operatorname{vol}(\mathbb S^m)n^{m/2}\}\le Ce^{-c\sqrt n}.$$
> So (c) holds with $s_m=\frac12$ for every $m\ge3$; for $m=2$ this is Theorem A₊.

*Proof.* The proof of Theorem A₊ with these changes ($V=V_n$, $\eta=\varepsilon/7$). (1) (12.1) replaces (9.1): the last term of (10.1) becomes $2(m-1)!\sum_{\mathcal G}N^\circ(G)$. (2) Lemma 12.6
replaces Lemma 9.4, and (s2) becomes $C'_{\rm fr}(s+1)^{m-1}\le\eta v_{\min}$ (possible: $v_{\min}\asymp s^m$). (3) (E1) is replaced by the events
(E1$_k$) $\sum_{\mathcal G^{(k)}}N^\circ(G)>x:=\eta v_{\min}|J|/((m-1)(m-1)!)$, $k=1,\dots,m-1$. For $k=1$, Proposition E\_K ((12.4): $\mathcal G^{(1)}$ is $(\frac32)^mA_{\mathcal G}$-admissible) and Chebyshev give
$\le\exp(-\theta_{\rm E}x+|\mathcal G^{(1)}|\log C_{\rm E})\le e^{-\theta_{\rm E}x/2}$ ($\theta_{\rm E}$, $C_{\rm E}$ evaluated at $(\frac32)^mA_{\mathcal G}$) under **(s1$_m$)** $4m3^{m-1}(s+1)^{m-1}\log C_{\rm E}((\frac32)^mA_{\mathcal G},m)\le\theta_{\rm E}((\frac32)^mA_{\mathcal G},m)\,\eta v_{\min}/((m-1)(m-1)!)$.
For $k\ge2$, colour $\mathcal G^{(k)}$ greedily into $P_{\mathcal G}\le1+A_{\mathcal G}(1+D_J(\sqrt m))^m$ classes with $\delta(c_G,c_{G'})\ge D_J(\sqrt m)/\sqrt n$ inside a class ((12.4)); Proposition J\_K^mix ($R=\sqrt m$,
(12.3)) gives the hypothesis of Lemma H$_{1/k}$ for $\tilde N_G:=N(P_{c_G,O_G};E_G)\ge N^\circ(G)$, and Lemma H$_{1/k}$(ii) gives $\mathbb P\{\sum_{\mathcal G^{(k)}}\tilde N_G\ge x\}\le P_{\mathcal G}\exp(-\frac{c_J}8(x/P_{\mathcal G})^{1/k})$,
provided **(s1$_m'$)** $4m3^{m-1}P_{\mathcal G}C''(s+1)^{m-1}\le\eta v_{\min}/((m-1)(m-1)!)$ and $x\ge P_{\mathcal G}$ (true for $n\ge n_0$). (4) (E3): Proposition J\_K^mix ($k_a=m$, $E_j=K_j^{+2}\subset\bar B(0,R_s)$)
and Lemma H$_{1/m}$(i) give $\le P_1\exp(-\frac{c_J}8(\eta v_{\min}|J|/P_1)^{1/m})$. (5) Parameters: $R_s=\sqrt ms+3$, $P_1=1+\lfloor A_m(2D_J(R_s)/s+2\sqrt m)^m\rfloor$, $(R_s+1)^m$ in (r), and $n_0$
also $\ge ms^2$, $n_J(\sqrt m)$. (E2), (E4)–(E6), the means and the conclusion are unchanged: outside all events
$N(f)\le(\nu+\eta)V+6\eta v_{\min}|J|+2\eta v_{\min}|J|+2\eta v_{\min}|J|+2(m-1)(m-1)!\,x\le(\nu+7\eta)V$. The slowest probability is (E3), $\exp(-c|J|^{1/m})$, and $|J|\ge(m+1)(2\sqrt n/s)^m$. $\blacksquare$

**12.8 Theorem B″ (large components, $m\ge3$).**
> **Theorem B″ [proved; written as changes to §11 and §12.7].** Let $m\ge3$, $\varepsilon>0$, $\delta\in(0,1]$. There are $c>0$, $C<\infty$ such that for all $n\ge1$
> $$\mathbb P\{N^{\ge\delta}(f_n)>(\nu_{BF}+\varepsilon)\operatorname{vol}(\mathbb S^m)n^{m/2}\}\le C\exp(-c\,n^{m/(2(m-1))}).$$
> For $m=3$ the speed is $n^{3/4}$ (target $n^{3/2}$); as $m\to\infty$ it tends to $\sqrt n$ (target $n^{m/2}$).

*Proof.* As Theorem C, with the cell term of §11 adapted. (ii′) Let $h=\delta/(2\sqrt m)$ and $H_h=\{u:u_l\in h\mathbb Z\text{ for some }l\}$. A connected set of diameter $\ge\delta>h\sqrt m$ is not contained in
one open cube of the lattice $h\mathbb Z^m$, so it meets $H_h$. Let $\mathcal G^\delta_j$ be the indexed family of pairs (Φ, $\Phi'$): Φ a closed $(m-1)$-cube of the lattice $h\mathbb Z^m$ (inside $H_h$) meeting $K_j^{+2}$,
$\Phi'$ a face of Φ with $\dim\Phi'\ge1$; pieces $\psi_j(\Phi')$; $|\mathcal G^\delta_j|\le n_h:=C_m(R_s/h+2)^m$. Put $S^{(\delta)}_j=(m-1)!\sum_{\mathcal G^\delta_j}N^\circ(\psi_j(\Phi'))$. Each component of $Z(f_j)$ contained in $K_j^{+2}$
of diameter $\ge\delta$ meets some such Φ and contains a component of $Z(f_j)\cap\Phi$, injectively; with Lemma 12.1, $N^{\ge\delta}(f_j;K_j^{+2})\le S^{(\delta)}_j$, and as in §11(ii),
$N^{\ge\delta}(f_j;K_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M1[\mathrm{Good}_j^c]$.
(iii′) *Joint tails of $S^{(\delta)}_j$.* Re-centre each piece at the centre of $\Phi'$ ((3.5), (12.3)): it is a $k$-piece with $E\subset\bar B(0,\sqrt m)$ and centre within $3/\sqrt n$ of $C_j$. Split $J$ into
$P'$ classes with $\delta(C_j,C_k)\ge(D_J(\sqrt m)+6)/\sqrt n$ inside a class ((3.7)); then pieces of distinct cells of a class have centres $D_J(\sqrt m)/\sqrt n$-apart. For $B$ inside a class and
integers $\kappa_j\ge1$: if $S^{(\delta)}_j\ge\kappa_j$ then some piece $G_j\in\mathcal G^\delta_j$ has $\tilde N_{G_j}\ge\lceil\kappa_j/(n_h(m-1)!)\rceil$ ($\tilde N_G=N(P_G;E_G)$ for $k\ge2$, $\#(Z\cap G)$ for arcs). For a fixed
choice $(G_j)_B$, split $B=B_1\sqcup B_2$ (arcs, higher pieces); Proposition E\_K with Chebyshev (an arc family with one arc per cell of a class is admissible by (3.7)) bounds the $B_1$-event by
$\prod_{B_1}C_{\rm E}e^{-\theta_{\rm E}\kappa'_j}$, Proposition J\_K^mix bounds the $B_2$-event by $\prod_{B_2}C_Je^{-c_J\kappa_j'^{1/k_j}}$ ($\kappa_j'=\lceil\kappa_j/(n_h(m-1)!)\rceil$), and the intersection has probability $\le$ the
geometric mean of the two. A union over the $\le n_h^{|B|}$ choices gives $\mathbb P\{S^{(\delta)}_j\ge\kappa_j\ \forall j\in B\}\le\prod_BC_he^{-c_h\kappa_j^{1/(m-1)}}$, with $C_h,c_h>0$ depending on $m,s,\delta$ (use
$\kappa'^{1/k}\ge\kappa^{1/(m-1)}/(n_h(m-1)!)$ for $k\le m-1$). Lemma H$_{1/(m-1)}$(i) then gives $\mathbb P\{\sum_J(S^{(\delta)}_j-M)_+\ge\eta v_{\min}|J|\}\le P'\exp(-\frac{c_h}8(\eta v_{\min}|J|/P')^{1/(m-1)})$ for
$M\ge M_0(C_h,c_h,\frac1{m-1},\eta v_{\min},P')$ and $n\ge n_0$. This replaces (E3).
*Conclusion.* As in §11 and 12.7; the slowest events are this one and (E1$_{m-1}$), both at speed $|J|^{1/(m-1)}\asymp(n^{m/2})^{1/(m-1)}$. $\blacksquare$

**12.9 Remark (on good cells every component is seen by a line grid) [proved; not used above].** Let $Q\subset\mathbb R^m$ be compact convex, $u\in C^2$ near $Q$ with $\nabla u\ne0$ on $Z(u)$,
$\mathrm{Crit}_\mu(u;Q)=\varnothing$ and $\|D^2u\|_{\rm op}\le K$ on $Q$. Then every nodal domain $\Omega_\Gamma$ of Lemma T\_m (Γ a component of $Z(u)$ contained in $Q$) contains the ball $B(x_\Gamma,r_0)$,
$r_0=(2\mu/K)^{1/2}$: $\nabla u(x_\Gamma)=0$ and $x_\Gamma\notin\mathrm{Crit}_\mu$ give $|u(x_\Gamma)|>\mu$; if $y\in\partial\Omega_\Gamma$ were at distance $r_1<r_0$, then $[x_\Gamma,y]\subset\bar\Omega_\Gamma\subset Q$ and Taylor gives
$|u(y)|\ge|u(x_\Gamma)|-Kr_1^2/2>0$, contradicting $u=0$ on $\partial\Omega_\Gamma$. Hence, for a grid $L_h$ of lines parallel to $e_1$ through $\{0\}\times h\mathbb Z^{m-1}$ with $h\sqrt{m-1}/2<r_0$, a line of $L_h$
enters $\Omega_\Gamma$ and leaves it at a zero of $u$ on $\partial\Omega_\Gamma\cap Q$; each zero is the exit point for at most two domains (the two sides of a regular zero), so $N(u;Q)\le2\#(Z(u)\cap L_h\cap Q)$.
So on cells with no near-critical point and bounded Hessian, **all** components (not only large ones) are counted by zeros on arcs, with exponential moments (Proposition E\_K).
The thin-tube obstruction to line grids (a connected set of diameter δ can avoid all lines of a grid when $m\ge3$) occurs only in the bad cells, whose number is $\le\bar\delta|J|$
except with probability $e^{-c|J|}$ (Lemma 9.8). What the argument cannot control at speed $|J|$ is the *number of components inside the few bad cells*: the bound
$P\{\sum_J(S_j-M)_+\ge\eta|J|\}$ needs joint tails of $S_j$ beyond a fixed level $M$, and these are only stretched-exponential.

**12.10 The smallest missing lemma for (b) at full speed, $m\ge3$.**
> **Lemma U\_K^{(k)} [open].** Let $2\le k\le m-1$, $R\ge1$. There are $D,C<\infty$, $c>0$, $n_*$ such that for $n\ge n_*$, every family of $k$-charts with pairwise $\delta(c_a,c_b)\ge D/\sqrt n$, all
> compact convex $E_a\subset\bar B(0,R)\subset\mathbb R^k$ and integers $\kappa_a\ge1$: $\mathbb P\{N(P_a;E_a)\ge\kappa_a\ \forall a\}\le\prod_aCe^{-c\kappa_a}$.

*Claim [proved, conditional on Lemma U\_K^{(k)} for $2\le k\le m-1$].* Theorem B″ holds at the full speed $n^{m/2}$.
*Proof.* In 12.8 (iii′) and in (E1$_k$) of 12.7 the exponent $\kappa^{1/k}$ becomes $\kappa$, so the joint tails of $S^{(\delta)}_j$ and of $\tilde N_G$ are $\prod Ce^{-c\kappa}$; Lemma H$_1$ (i) and (ii) give speed $|J|$
for (E3) and (E1$_k$); every other event already runs at speed $|J|\asymp n^{m/2}$. $\square$

*Why this is the right lemma.* (1) Restricted to the great $k$-sphere $\mathbb S_{c,O}$, $f$ is the Kostlan ensemble on $\mathbb S^k$ (12.3), so Lemma U\_K^{(k)} is a statement about the $k$-dimensional
Kostlan ensemble alone: exponential joint tails for component counts in separated boxes of size $O(n^{-1/2})$ — the Kostlan analogue of Lemma U in dimension $k$. (2) For $m=3$ the only
case is $k=2$, and Lemma U\_K^{(2)} also gives (a) at the full speed $n$ for $m=2$ [sketch: cover $K_j^{+2}$ by unit squares; components not inside one square meet unit edges, i.e. arcs; so $S_j$
inherits exponential joint tails and [CB] Lemma H′ applies, cf. Remark 10.2]. So **(b) at full speed for $m=3$ and (a) at full speed for $m=2$ rest on the same missing lemma**, which the sheet
records as open even for Bargmann–Fock. (3) Deterministic counting cannot replace it [heuristic, not checked]: a polynomial of degree $d$ in $m\ge3$ variables can presumably have $\asymp d^{m-1}$
components of diameter $\ge1$ in a unit box (e.g. tubes over the $\asymp d^2$ ovals of a Harnack-type curve in $(u_1,u_2)$, closed off at the box scale by a slowly varying factor in the
remaining variables), while the hyperplane detector bounds the large-component count of a cell only by $C(s/\delta)d^{m-1}$; with $d\asymp\kappa^{1/(m-1)}$ this is the tail $e^{-c\kappa^{1/(m-1)}}$, exactly the
speed of Theorem B″. (4) For $m=2$ the large-component
detector is a line grid, zeros on lines have exponential moments by Jensen's formula, and this is why (b) holds at full speed there (Theorem B′\_K).

# Part IV. Tables, numerics, attack points

## 13. Summary tables

**13.1 Transplanted unchanged vs new.**

| Ingredient | Status | Origin / where |
|---|---|---|
| Cells, packing (3.6)–(3.7); cited facts (3.10) | transplanted unchanged | [KL] §§6–10, [CB] |
| Complexification (3.1)–(3.2), centred charts, law (3.4), re-centring (3.5), convex $K_j$ (3.8)–(3.9) | new, elementary ((3.5) is the centred form of [KL] Lemma 8.1) | §3 |
| Lemma K (complexified kernel in centred charts, uniform in $n$) | new | §4 |
| Lemma N (N1)–(N3), Remark 5.3 (uniform complex suprema, joint densities) | new; replaces the stationarity inputs (B1)–(B4) of [CB] | §5 |
| Proposition E\_K (exponential moments of zeros on short arcs) | mechanism of [CB] Proposition E; new kernel input | §6 |
| Lemma 6.1 (coarse arcs admissible) | new, elementary | §6 |
| Propositions J\_K, J\_K^mix (joint tails $e^{-c\kappa^{1/k}}$) | mechanism of [CB] Proposition J; new inputs (Lemma N, Lemma T\_k) | §7, §12.3 |
| Corollary 8.2′, Lemmas 10.1′, 10.2′ | [KL] 8.2, 10.1, 10.2, re-centred | §8 |
| (9.1)–(9.3) decomposition, stability, truncation | [KL] 9.1–9.2 and [CB] (8.2), with arcs | §9 |
| Lemmas 9.4, 12.6 (means from the global NS16 mean plus a frame bound) | new bookkeeping | §9, §12.6 |
| Lemma 9.7 (joint near-critical points without derivative covariances of $G_r$) | new | §9 |
| Lemma 9.8 (few bad cells) | [KL] 9.4, 9.5 plus Lemma 9.7 | §9 |
| Theorems A₊, B′\_K (assembly) | [CB] Theorems B, B′ | §§10–11 |
| Lemma T\_k, $k\ge3$ | [CB] Lemma T with Jordan–Brouwer and refined Bézout | §12.2 |
| Face recursion Lemma 12.1, boundary family (12.1)–(12.4) | new bookkeeping | §12.4 |
| Lemma H\_a | [CB] Lemma H with a general power | §12.5 |
| Theorems C, B″ | new statements; assembly as in §§10–11 | §§12.7–12.8 |
| Remark 12.9; reduction to Lemma U\_K^{(k)} | new observation; the lemma is open | §§12.9–12.10 |

**13.2 Numerics [numerical; evidence only].** `code_A/check_lemmas.py` (output `code_A/check_lemmas.out`; one core, about a minute).
(1) Lemma K: over $2\cdot10^5$ random configurations ($m\le4$, $\rho\le5$, $n\ge100\rho^2$, biased to $\sqrt n\delta=O(1)$) the largest ratio of the left side to $e^{6\rho^2-n\delta^2/8}$ is $0.319$.
(2) (N3): over $10^5$ random $(m,n,y)$ the smallest ratio $\lambda_{\min}(M)/(8(1+|y|)^2)^{-1}$ is $8.0001$, attained near $y=0$ where $\lambda_{\min}=1$ (so the bound holds with a factor at least 8 to spare in all trials); the formula $a^{n-2}M$
agrees with the covariance computed exactly from the coefficient law (3.4) to relative error $3\cdot10^{-14}$ ($n=60$, $m=2$).
(3) Mean number of zeros on a great-circle arc of length $n^{-1/2}$ ($n=400$): $0.3177$ (Monte Carlo, $4\cdot10^4$ samples, standard error about $0.0024$), against the exact Kac–Rice value $1/\pi=0.3183$ (the restriction to a great circle is
stationary with covariance $\cos^n$). This is the constant $C_0$ regime of Proposition E\_K.

**13.3 Steps an auditor should attack hardest** (in this order).
1. **Lemma K**: the case split at $\delta=\pi/3$, the absorption $2\rho\sqrt n\delta\le0.2n\delta^2+5\rho^2$, and its uses with $|w|\le\sqrt m\rho$ in (N2) and $|w|\le\rho+\sqrt m$ in (N3) (thresholds $n\ge100m\rho^2$,
   $n\ge100(\rho+\sqrt m)^2$). Everything that replaces stationarity rests on it.
2. **(N3)**: the identity $v^{\mathsf T}Mv=(av_0+y\cdot v')^2+a|v'|^2-(y\cdot v')^2/n$ and the case split for $\lambda_{\min}$; Cauchy estimates for the off-diagonal blocks (the kernel $(z_j(w)\cdot z_k(w'))^n$ is a
   polynomial in $(w,w')$); the Schur bound with (5.2).
3. **Propositions J\_K, J\_K^mix**: a.s. regularity of the zeros of $P_j$ on $\mathbb R^k$ (from [KL] 10.2 on $\mathbb S^k$); the Taylor bound on $[-R,R]^k$ from Cauchy on $D(0,2R)$; the balance
   $t=2^{d/(2(k+1))}$ giving $g\propto d^{k-1}2^{-d/2}$; uniformity in the chart and in $n$.
4. **Lemma T\_k for $k\ge3$**: the refined Bézout citation (Fulton, Example 8.4.6) and the step "isolated point of the affine intersection ⇒ irreducible component of the projective one";
   Jordan–Brouwer for compact $C^2$ hypersurfaces; the flow box of Step 2 in dimension $k$.
5. **Decompositions (9.1), (12.1) and Lemma 12.1**: injectivity of the boundary counts, [KL] 9.2(a) applied on great spheres, the a.s. absence of zeros at the (countably many) vertices.
6. **Means (Lemmas 9.4, 12.6)**: the trichotomy for components inside $\hat C_j$; the frame covering by unit cubes inside $N_j$ and its volume; re-centring via (3.5) with $|u_l|\le R_s+2$.
   The upper bound for the mean comes only from the global NS16 asymptotics; no local limit per cell is used.
7. **Admissibility** (Lemma 6.1 and (12.4)) with constants independent of $s$ and $n$: the lower bound $(1+m)^{-1}$ on the speed of the face charts and the half-lattice count.
8. **Lemma 9.7**: discretization constants, the conversion of Remark 5.3, and the requirement $2\mu\le\mu_c$ in Lemma 9.8.
9. **Finite-range independence** in Lemma 9.8 and (E2): the sets $\psi_j(K_j^{+2})$ are compact, closures of their interiors, and at projective distance $>2\theta_0$ inside a class.
10. **Parameter order** in §10 and in Theorems C, B″: $s$ (with (s1), (s2), (s1$_m$), (s1$_m'$)), then $M$, $\bar\delta$, μ, $r$, $n_0$; $P_1$ depends on $s$ and $D_J(R_s)$, $M_0$ on $P_1$, μ on $\bar\delta$, $r$ on μ.
11. **Theorems C and B″ are written as lists of changes** to §§10–11; each changed event ((E1$_k$), (E3), (iii′)) should be re-derived in full by the auditor.
12. **Measurability**: outer probability for $N^{\ge\delta}$; counts in closed sets as decreasing limits.

**13.4 Not done.** (b) at the full speed $n^{m/2}$ for $m\ge3$ (missing Lemma U\_K^{(k)}, $2\le k\le m-1$, §12.10); (a) at speed $n$ for $m=2$ (the Kostlan analogue of Lemma U; not attempted,
as instructed). No constant was optimized.
