Curated by Paata Ivanisvili

# Hostile audit A — target `algebraic-upper-tail` (N095(b)), `constructor_A.md`

**Audited version:** `constructor_A.md`, md5 `998463fa1cceeac4caeba0bcde77f56b`, 739 lines (recorded at 10:15 PT; unchanged at 10:41 PT and at the end
of the audit, 10:48 PT). Code: `code_A/kernel_check.py` (md5 `d4da8d29bbd5e115762705c8ab2861f2`), `code_A/kernel_check_output.txt`
(md5 `e7ef881f59d3b30ac96d1e2f23e101e0`). My code: `code_audit_A/`.

**Verdict: VALID WITH FIXES.** Theorem U\_X (a)–(e) is proved at the speeds stated: $\sqrt d$ for (a), (d) and (e); $d$ for (b) when $m=2$;
$d^{m/(2(m-1))}$ for (b) when $m\ge3$; and, on the double cover (c), the same speeds as (a) and (b). As the constructor says, the natural speed for (b) when $m\ge3$ is only conditional (13.10). The four required
fixes F1–F4 are local: one inference in the $m=1$ stability step, two citations, and one incomplete list. None of them changes a statement or a
speed. Literature: **NEW AS FAR AS WE CAN TELL**, both for $m\ge2$ outside Kostlan's ensemble and for $m=1$ (real zeros on real curves) outside
Kostlan's ensemble. For Kostlan with $m=1$, ANW25 Theorem 2.9 gives the two-sided bound at speed $\sqrt n/\log^{D_2}n$ on $[-C_E\sqrt n,C_E\sqrt n]$.
Part (e) removes that logarithm in the Gaussian case (§4).

**What I read.**
- `constructor_A.md` in full (§§0–18).
- [KoL] = `targets/kodaira-lower-tail/constructor_A.md`: §0, §2, §4, §§6′–10′, §12″ and §14.1, against its `AUDIT.md` (VERIFIED).
- [KU] = `targets/kostlan-upper-tail/constructor_A.md`, against its `AUDIT.md` (VERIFIED). I found every occurrence of: $O(m+1)$, invariance,
  rotation, antipodes, great circles and spheres, restriction, $e^{-n\delta^2/8}$, $\cos^n\delta$, and [KL] 7.4. I read the proof around each one.
- MM15: the arXiv source of 1310.3776, §0 (Theorem 0.1 and (0.6)).
- DLM06: the arXiv source of math/0404494, for theorem numbering.
- GW11 (arXiv 1005.3228): Theorems 1–2 and the closing question.
- Anc21 (arXiv 1806.10481v5): Theorem 1.1 and Remark 1.2.
- ANW25 (arXiv 2402.08773v1): Theorems 1.5, 2.4, 2.9 and 2.11.
- Kişisel–Bayraktar, arXiv 2604.18350: the full text.
- Ancona's habilitation: Chapter 1 statements and Chapter 6, "Further directions and open questions".
- The N095 sheet.

## 1. Per-claim table

Ledger rows are the constructor's (lines 29–49).

| # | Claim (ledger) | Verdict | Notes |
|---|---|---|---|
| 1 | Lemmas 3.1–3.3 (atlas, metric comparison, cells, $\lvert J\rvert\asymp d^{m/2}$, $\lvert J_\partial\rvert=O((\sqrt d/s)^{m-1})$, packing) | correct | Lemma 3.1 is standard: real holomorphic coordinates at real points, and a real frame from $c_L$-averaging a local frame. The bound on $\lvert J_\partial\rvert$ holds because $\partial K_i$ lies in finitely many images of cube faces under the smooth transition maps. |
| 2 | Lemma 3.4 (a.s. regularity on affine slices) | correct after **F2** | The parametric transversality argument is right. The lower bound on the variance is mis-cited for $y\notin\sqrt d[-1,1]^m$ (it is true there). |
| 3 | **Lemma K\_X** | correct | Checked: (a) the weight identity $\lvert\mathbb EP(w)\overline{P(w')}\rvert=d^{-m}\lvert P_d(z,z')\rvert_{h^d}\,e^{d\psi_{i,v}(z)/2}e^{d\psi_{i',v'}(z')/2}$ (no stray frame factor); (b) (3.1) uniformly in $v\in[-2,2]^m$, by $C^3$ bounds on $\psi_i$ over $\bar T$; (c) MM15 Theorem 0.1 with $k=0$ holds at all points of $X$, including non-real ones. I checked the statement in the arXiv source: (0.7) holds for all $x,x'\in X$ under (0.6); (0.6) holds with $g^{TX}=g_\omega$ and any $\varepsilon<2\pi$; $dv_X=\omega^m/m!$; for large $p$ the kernel of $D_p$ is $H^0(X,L^p)$; and $c_0=c/\sqrt\pi$ because $\mathbf g=\pi g_\omega$; (d) $d_X(Z_i^{-1}(z),c)\le\Lambda_Z\rho/\sqrt d$ and the triangle inequality, with the right sign; (e) the pseudo-covariance identity $\mathbb EP(w)P(w')=\mathbb EP(w)\overline{P(\bar w')}$ (real coefficients, $P(\bar w)=\overline{P(w)}$). My own numerical check, with a non-toric metric that is not real analytic, is consistent (§5). |
| 4 | Lemma N\_X (N1)–(N3), (5.1)\_X, (5.2)\_X, Remark 5.3\_X | correct | (N3)\_X: the diagonal blocks are bounded below by [KoL] Corollary 8.2′ and the frame change (3.3) (at $y=0$, $\varrho=1$, $\nabla\varrho=0$). The off-diagonal blocks are handled by Schur's test plus (5.2)\_X. $D_N$ depends only on $m$, the atlas and $\Lambda$. |
| 5 | Table 5.5: all uses of the off-diagonal decay in [KU] | correct as a list of the decay uses (complete: I found no other use); row 12 needs **F3**; §5.4, the list of symmetry uses, needs **F4** | Each replacement needs only $\sum_t(1+t)^{m+1}e^{-c_0t}<\infty$ and a tail that tends to 0 over $d^{-1/2}$-separated families. This holds with constants uniform in $d$. |
| 6 | Proposition E\_X | correct | First factor: Borell–TIS plus Lemma K\_X ($\rho=2$) plus Schur over an admissible family. Second factor: Gershgorin with the variance in $[\frac12,\frac32]$ ([KoL] Corollary 8.2′) and Lemma K\_X ($\rho=0$). A.s. $f(c_e)\ne0$. |
| 7 | Lemma 6.1\_X (cell edges and seams covered by $O(\lvert J\rvert)$ arcs, admissible) | correct | The $4I(\sqrt d+1)$ seam arcs are $O(\lvert J\rvert)$, and the family is admissible by (5.1)\_X. |
| 8 | Proposition J\_X ($m=2$) | correct | [CB] Lemma T is applied to $P_{i,v}$, which is holomorphic on the needed polydisc for $v\in[-\frac34,\frac34]^m$ and $d\ge d_*$. The moments use Lemma K\_X only. |
| 9 | (9.1)\_X–(9.3)\_X, Lemmas 9.4\_X, 9.7\_X, 9.8\_X | correct | (9.1)\_X: every component either meets $B$ or lies in exactly one $\operatorname{int}C_j$. Lemma 9.8\_X: independence holds for $d_X$-separation greater than $4r/\sqrt d$ ([KoL] 6.1(e) is stated with $d_X$). |
| 10 | Theorem A\_X ($m=2$) | correct | The absorption (n0) of $M\lvert J_\partial\rvert$ holds because $M$ is fixed before $d$. The mean is (n1), [KoL] Corollary A″ for $N_d$ itself. (E2) has a constant slip (R1), which does not affect the speed. |
| 11 | Theorem B′\_X ($m=2$, speed $d$) | correct | Outer probabilities as in [KU] §11. |
| 12 | Lemma 12.1\_X, Corollary 12.2\_X = (c), (d) | correct | $\tilde N_d\le2N_d$, and $\tilde N^{\ge\delta}_d\le2N^{\ge\delta}_d$ for $d>(\delta/\iota_0)^2$: the lift of a component of diameter $<\iota_0$ lies in one sheet over a contractible ball, so diameters do not increase. (d) uses item (15) at speed $d^{m/2}\ge\sqrt d$. |
| 13 | Proposition J\_X^mix, Lemma 13.1, boundary family (13.1)–(13.4), means 13.6 | correct | |
| 14 | Theorem C\_X (every $m\ge2$, speed $\sqrt d$) | correct | |
| 15 | Theorem B″\_X ($m\ge3$, speed $d^{m/(2(m-1))}$) | correct | The constants in the admissibility conditions were not chased (owner directive). |
| 16 | 13.9: the four places where [KU] §12 used restrictions to great spheres | correct for [KU] §12 | One more restriction use, outside §12 ([KU] §9: zeros on great-circle arcs are a.s. finite), is covered by Proposition E\_X. Listed in **F4**. |
| 17 | (b), $m\ge3$, natural speed: conditional on Lemma U\_X^{(k)} | correct as a conditional statement | Not claimed as proved, as it should be. |
| 18 | Theorem E\_X ($m=1$) | correct after **F1** | The reduction to point counts and the constant $1/\pi$ are right: Kac–Rice for the covariance $e^{-t^2/2}$ gives $\frac1\pi\sqrt{-r''(0)}=\frac1\pi$; for Kostlan, $\operatorname{length}_{\mathbf g}(\mathbb RP^1)=\pi$ and the mean is $\sqrt d$. This matches Anc21's $\operatorname{Vol}_h(\mathbb R\Sigma)/\sqrt\pi$ in the convention $g_\omega$, because $\mathbf g=\pi g_\omega$. My numerics check it for a non-toric metric (§5). |
| 19 | Numerical check of Lemma K\_X | reproduced | The output is byte-identical on rerun (§5). |

## 2. Required fixes

**F1 (§14, the stability step for $m=1$, lines 602–604).** The text infers $\bar I_x\subset K_j^{+1}$ from "$I_x$ has length $<2$". That inference
does not hold: an interval of length $<2$ containing $x$ can reach distance almost 2 from $x$. Also, the bound $|f_j'|>2\mu$ is known only on
$K_j^{+2}$, so it can be used on $I_x$ only after $I_x\subset K_j^{+2}$ is shown. The conclusion is true, by a one-sided argument.

Replace
"then each zero $x\in K_j$ of $f_j$ lies in a component $I_x$ of $\{|f_j|<2\mu\}$ on which $|f_j'|>2\mu$; so $f_j$ is strictly monotone on $I_x$,
$I_x$ has length $<2$ and endpoints where $f_j=\pm2\mu$ with opposite signs; $F_{r,j}=f_j-G_{r,j}$ changes sign on $\bar I_x\subset K_j^{+1}$;
distinct $x$ give disjoint $I_x$."

by
"then for each zero $x\in K_j$ of $f_j$ let $I_x$ be the component of $\{|f_j|<2\mu\}$ containing $x$. If $[x,x+t]\subset I_x$ with $0<t\le1$, then
$[x,x+t]\subset K_j^{+1}$, so $|f_j'|>2\mu$ on $[x,x+t]$ (it contains no point of $\mathrm{Crit}_{2\mu}(f_j;K_j^{+2})$), $f_j'$ has constant sign there
and $|f_j(x+t)|>2\mu t$; hence $t<1$. The same holds to the left of $x$. So $\bar I_x\subset(x-1,x+1)\subset K_j^{+1}$, $f_j$ is strictly monotone
on $\bar I_x$, and $f_j=\pm2\mu$, with opposite signs, at the two endpoints; $F_{r,j}=f_j-G_{r,j}$ changes sign on $\bar I_x$; and distinct $x$ give
disjoint $I_x$, since $f_j$ has one zero in each $I_x$."

In the next sentence, after "and symmetrically", insert "(the same argument with $(F_{r,j},\mu,K_j^{+1},K_j^{+2})$ in place of
$(f_j,2\mu,K_j,K_j^{+1})$)".

**F2 (Lemma 3.4, proof, line 211).** For $y\in U\subset\sqrt d(-4,4)^m$ the text cites "§2" for $\operatorname{Var}f^{[i]}(y)\ge\frac12$. The §2
import, [KoL] Corollary 8.2′, is stated only for $u\in\sqrt d[-1,1]^m$. The bound holds everywhere, for the following reason.

Replace "$\sum_j\varphi_j(y)^2=\operatorname{Var}f^{[i]}(y)\ge\frac12$ (§2)" by
"$\sum_j\varphi_j(y)^2=\operatorname{Var}f^{[i]}(y)=d^{-m}P_d(x,x)=\operatorname{Var}f^{(x)}(0)\ge\frac12$ with $x=\kappa_i(y/\sqrt d)$. Here
$\varepsilon_i$ is a unit frame and real orthonormal bases are complex orthonormal bases ([KoL] Lemma 4.1(c)). The lower bound is
[KoL] Corollary 7.1′(a), which holds at every $x\in\mathbb RX$ for $d\ge d_1$."

**F3 (§2, line 126; table 5.5, row 12).** [KoL] Lemma 7.2 is the bound for the normal-chart remainders $G^{(x)}$ with $|u|\le A$. The atlas-chart
bound used here is [KoL] Corollary 8.2′, with constants $C,c$ and with $d\ge d_2(r,1)$.

In §2, replace "[KoL] Lemma 7.2: $\operatorname{Var}\partial^\alpha G^{[i]}(u)\le C_Ae^{-cr}$ ($|\alpha|\le3$, $u\in\sqrt d[-1,1]^m$)" by
"[KoL] Lemma 7.2 (normal-chart remainders $G^{(x)}$, $|u|\le A$) and its atlas-chart form [KoL] Corollary 8.2′:
$\operatorname{Var}\partial^\beta G^{[i]}(u)\le Ce^{-cr}$ ($|\beta|\le3$, $u\in\sqrt d[-1,1]^m$, $r\ge1$, $d\ge d_2(r,1)$)".

In row 12 of table 5.5, replace "[KoL] Lemma 7.2: $C_Ae^{-cr}$" by "[KoL] Corollary 8.2′ (from Lemma 7.2): $Ce^{-cr}$".

**F4 (§5.4, lines 278–280: the list of symmetry uses is incomplete).** "[KU] used $O(m+1)$-invariance in three places" is not accurate.
[KU] also uses rotation invariance in four further places:
- the proof of Lemma K, [KU] line 123;
- the first factor of Proposition E\_K, where the law of $\Psi^*_e$ comes from (3.4) and $f(c_e)\sim N(0,1)$, [KU] lines 233–237;
- the finite-range import [KL] 6.1(e), [KU] line 162;
- the re-centring (3.5), [KU] line 141.

[KU] also uses antipodal symmetry ((3.6), and the factor 2 in (9.1)) and restrictions to great circles outside §12 (§9, line 329). Every one of
these is handled in the constructor's proofs, but 5.4 is the place a reader checks.

Replace the paragraph 5.4 by:

"**5.4 What replaced the symmetries of the sphere.** [KU] used $O(m+1)$-invariance in seven places: (i) the proof of Lemma K (centre $e_0$,
coordinate embedding); (ii) the law of $P_{c,O}$ is the same for all charts ((N1)); (iii) the diagonal blocks of (N3); (iv) the one-cell estimates of
[KU] §8; (v) Proposition E\_K, where the law of $\Psi^*_e$ is the same for every arc and $f(c_e)\sim N(0,1)$; (vi) the finite-range decomposition
[KL] Lemma 6.1(e), with separation $2\arcsin(2r/\sqrt n)$; (vii) the re-centring (3.5), also used in (12.3). It used antipodal symmetry in (3.6) and
in the factor 2 of (9.1). It used restrictions to great circles and great spheres for the a.s. finiteness of zeros on arcs (§9: a nonzero
trigonometric polynomial on each great circle) and in 12.3, 12.4 and (12.3). Here: (i) is Lemma K\_X (§4); (ii) is replaced by Lemma K\_X on the
diagonal ($c=c'$); (iii) by [KoL] Corollary 8.2′ with the frame change (3.3); (iv) by [KoL] §§7′–10′, which are uniform in the base point because
DLM06 Theorem 4.18′ is; (v) by Lemma K\_X ($\rho=2$ and $\rho=0$) and $\operatorname{Var}f^{[i]}\in[\frac12,\frac32]$ (§6); (vi) by [KoL]
Lemma 6.1(e), with $d_X$-separation $>4r/\sqrt d$; (vii) by translation inside one atlas chart (13.9, item 3). Antipodal symmetry is not needed:
the cells cover $\mathbb RX$ itself ((9.1)\_X), and the double cover is handled by Lemma 12.1\_X. The restrictions are replaced by
Proposition E\_X (finiteness on arcs), Lemma 3.4, and the chart-coordinate pieces of 13.9 (items 1–3)."

## 3. Optional remarks

**R1 (constants; not chased, per the owner directive).** In (E2) of §10 (line 443), Hoeffding over $P$ classes, each with deviation
$\eta v_{\min}|J|/P$ and at most $|J|$ terms in $[0,M]$, gives $P\exp(-2(\eta v_{\min})^2|J|/(P^2M^2))$. The text has
$\exp(-2(\eta v_{\min})^2|J|/(PM^2))$. The speed $|J|$ is the same. I did not recompute the admissibility constants in 13.6–13.8.

**R2 ([KoL] Lemma 10.2′ on enlarged cubes, §8).** The constructor applies [KoL] Lemmas 10.1′ and 10.2′ to cubes of side $2s$ inside
$\sqrt d[-1,1]^m$. [KoL] states 10.1′ for every closed cube of side $\le s$ in $\sqrt d[-1,1]^m$. For 10.2′, the statement on such cubes follows from its
proof, which uses only Corollary 8.2′ at the points of the cube and Lemma 10.1′(c) on it, with constants depending on the side. The [KU] audit
accepted the same use. I accept it too; the constructor's §2 says so explicitly.

**R3 (the covariance part of Corollary 8.2′).** Where only $\operatorname{Var}f^{[i]}\in[\frac12,\frac32]$ and the non-degeneracy of
$(f^{[i]},\nabla f^{[i]})$ are used (Lemma N\_X, Proposition E\_X), $d\ge d_1$ suffices ([KoL] Corollary 7.1′). The threshold $d_2(r,1)$ is needed
only for the $G_r$ bounds. This changes nothing, because $r$ is fixed before $d$.

**R4 (§18 of the constructor).** "for Fubini–Study it is $\approx e^{\rho^2/2}$" at $v=1$ is right. The limit is
$e^{(\psi_{z\bar z}(v)+|\psi_{zz}(v)|)\rho^2}$, and at $v=1$ both terms equal $\frac14$. My check gives the analogous $e^{\rho^2}$ at $v=0$, where
$\psi_{zz}=0$: 2.72 for $\rho=1$ and 55–63 for $\rho=2$. At $\rho=3$, where $3/\sqrt d$ reaches the nearby bump for $d\le320$, the values
are 4518–11304, against $e^9\approx8103$.

**R5 (bibliography; for the coordinator).** Two existing bibitems can be completed. Both were checked against Crossref.
- The sheet's \cite{Anc20} (arXiv:2009.11951) is published: J. Eur. Math. Soc. (JEMS) 26 (2024), no. 4, 1423–1444, DOI 10.4171/JEMS/1311.
  Ancona's habilitation and the survey arXiv:2411.04705 list it the same way.
- \cite{ANW25} has volume 30 (Electron. J. Probab. 30 (2025), 1–43, DOI 10.1214/25-ejp1383).

The replacement bibitems are in §6.

**R6 (numbering of the external Bergman-kernel inputs).** I checked these against the sources.
- MM15: Theorem 0.1 and (0.6)–(0.7) are as cited, in the arXiv source of 1310.3776.
- DLM06: the constructor's "Theorem 4.18′" and "Theorem 0.3" are the journal numbering, the one MM15 itself uses ("[DLM06, Theorem 4.18]",
  "(4.89)"). In the arXiv source of math/0404494 (file dated 16 September 2005), the near-diagonal statement is the hard-coded
  "Theorem 3.18′", and the diagonal expansion is the theorem labelled `t0.3`, with $b_0=\mathrm{Id}_E$. [KoL] §2 (line 205) records the same
  correspondence. No change is needed.
- MM07 (Theorems 4.1.24 and 4.2.1): the book was not available to me. I rely on the [KoL] record, and the constructor uses it only as
  "cf.".

## 4. Literature and credit

**Question.** Is an exponential upper tail at the mean level in print, either for $N_d$ on real projective manifolds ($m\ge2$, beyond Kostlan) or
for the number of real zeros on general real curves ($m=1$)?

**Sources checked.**
- **GW11** (Publ. Math. IHÉS 113 (2011) 69–96; arXiv 1005.3228).
  - Theorem 1 gives the bound $Cd^6e^{-Dd/a(d)}$ for real curves in a real surface with many components, at counts of the order of the
    maximal count.
  - Theorem 2 (real curves) gives $\mu\{\#(\sigma^{-1}(0)\cap\mathbb RX)\ge\sqrt d\,\epsilon(d)\}\le Cd^{3/2}e^{-D\epsilon(d)^2}$. This is
    effective only for $\epsilon(d)\gg\sqrt{\log d}$, so it says nothing at the mean level $\epsilon(d)=O(1)$.
  - The closing question concerns the maximal regime.
- **Anc21** (IMRN 2021, no. 9, 7004–7059; arXiv 1806.10481v5). Theorem 1.1 bounds $\mu\{|\#Z_s-\mathbb E\#Z_s|>c(d)\sqrt d\}$ by
  $O(c(d)^{-k}\sqrt d^{-1-\alpha})$, which is super-polynomial but not exponential. Remark 1.2 says: "For a real analytic metric $h$, it seems
  possible to improve the polynomial upper estimate of Theorem 1.1 by an exponential one. This is a work in progress."
  - Follow-ups: Ancona–Letendre (arXiv 1911.12182, Ann. H. Lebesgue 2021) gives moments, the SLLN and the CLT, with polynomial concentration.
  - AGLS25 (arXiv 2501.10226): cumulants and a polynomial concentration corollary for volumes (Corollary 1.11, as quoted on the sheet, (15) credit).
  - Ancona's habilitation (Université Côte d'Azur, defended 7 February 2025): Theorem 1.5.1 gives rarefaction near maximal Betti numbers at
    rate $O(e^{-c\sqrt d\log d})$. Corollary 1.5.7 (from AGLS25) gives polynomial concentration of volumes. Chapter 6, "Further directions and
    open questions", has nine questions and none is this one. None of these is exponential at the mean level.
- **Ancona 2024 papers** (arXiv 2402.11972, 2412.02486, on the curvature of random complex submanifolds): not relevant.
- **Diatta–Lerario** (FoCM 22 (2022); arXiv 1812.10137), **Ancona** (arXiv 2009.11951; JEMS 2024) and **Bayraktar–Karaca** (C. R. Math.,
  DOI 10.5802/crmath.596; arXiv 2212.02343). These are rarefaction results: near-maximal counts, or low-degree approximation at scale
  $\ell\gg\sqrt{d\log d}$. Not the mean level.
- **ANW25** (Electron. J. Probab. 2025, DOI 10.1214/25-ejp1383; arXiv 2402.08773v1, the version read).
  - Theorem 2.4 is the large-deviation bound $\mathbb P(N_{\mathbb R}\ge\tau\sqrt n)\le Cn^{3/2}e^{-D\tau^2}$, quoted from GW/DL. It is effective
    only for $\tau\gg\sqrt{\log n}$.
  - Theorem 2.9 (Elliptic = Kostlan, $m=1$; coefficients with log-Sobolev and a bounded density, Gaussian included) gives
    $\mathbb P(|N_I-\mathbb EN_I|\ge\varepsilon\sqrt n)\le e^{-(\varepsilon^{D_1}/\log^{D_2}n)\sqrt n}$ on $I=[-C_E\sqrt n,C_E\sqrt n]$, for
    $n^{-c}\le\varepsilon\le1$.
  - So the "Previous results" parenthesis on the sheet can now be settled. ANW25 gives the rate $e^{-c_\varepsilon\sqrt n/\log^{D_2}n}$ on that
    window, not $e^{-c\sqrt n}$. The window misses only an $O(n^{-1/2})$ arc around $\infty$, but the logarithmic loss is real.
  - Part (e) applied to $X=\mathbb CP^1$ gives the clean rate $e^{-c\sqrt d}$ on all of $\mathbb RP^1$, for Gaussian coefficients only.
- **"Ancona–Nishry–Wigman 2025 (Theorem 2.9)":** no such paper exists. The arXiv API author search for Ancona AND Nishry, and for Ancona AND
  Wigman, returned nothing. Theorem 2.9 with this content is ANW25 = Aguirre–Nguyen–Wang, which the sheet already cites correctly.
- **arXiv:2604.18350** (A. U. Ö. Kişisel, T. Bayraktar, "On nests and large components of random real algebraic curves", 2026). It is about
  expected numbers of large components and nests for Kostlan plane curves, and a lower bound for a separation probability. No tail bound for
  $N_d$.
- **Citation-index search** (a public citation-index API; a second index was rate-limited). I listed the papers citing GW11 (46, of which 19
  are from 2020 or later), Anc21 and ANW25. The index lists only 6 papers citing Anc21, so it is incomplete; the web searches below
  supplement it.
  - Topics: rarefaction (Ancona 2009.11951; Bayraktar–Karaca 2212.02343), stationary processes (BDFZ-type: arXiv 2007.03240, 2303.14808),
    eigenfunctions on tori (2008.04111), cumulants and moments (2112.08247, 2307.10659), Weyl polynomials (2609.06754), anti-concentration
    (2608.01670), the SLLN for real roots (2403.06353), surveys (2411.04705), patchworking (2602.06888).
  - None has an exponential upper tail at the mean level on general real algebraic manifolds or curves.
- **Web searches** (four queries, 2020–2026): exponential concentration of real zeros of random real sections; large deviations for
  components of random real algebraic hypersurfaces; follow-ups of Ancona's Remark 1.2; tails of Kostlan root counts. They found only the works
  above.

**Conclusion: NEW AS FAR AS WE CAN TELL.**
- (a)–(d) for $m\ge2$ outside Kostlan's ensemble; for Kostlan, $\tilde N_d$ is item (10) of the sheet.
- (e) for $m=1$ on every real curve with every real positive metric. For Kostlan with $m=1$ the two-sided bound was known up to a power of
  $\log n$ [ANW25, Theorem 2.9].

No new probabilistic method is claimed. The proof is the verified proof of item (10), with the exponential Bergman-kernel decay MM15 in place
of the Gaussian decay of Kostlan's kernel, plus the local and mean inputs of item (15). Credit: as in the constructor's §15, with the Kostlan
$m=1$ comparison stated as in §6 below.

## 5. Numerics

**Rerun of the constructor's code.** Command:
`OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -B kernel_check.py`. It took 15 s, and the output is byte-identical to
`kernel_check_output.txt` (copy in `/tmp`). No `__pycache__` was created.

**My independent check.** Files: `code_audit_A/lemmaK_nontoric.py` (md5 `4a9e219ed5ec2e2de1624aeef96ebf9a`) and its output
`lemmaK_nontoric_output.txt` (md5 `4010eebe53557fbd906b6970fbfad813`). It took 10 s on 2 threads with `nice -n 10`.

*Model.* $X=\mathbb CP^1$, $L=\mathcal O(1)$, $\psi=\log(1+|z|^2)+0.02\,\chi$, where $\chi$ is a sum of three $C^\infty$ bumps $e^{-1/(1-t)}$:
- two of them are centred at $0.4\pm0.5i$ (radius 0.6), a $c_X$-symmetric pair off the real line;
- one is centred at the real point $1.3$ (radius 0.5).

So the metric is real ($\chi(\bar z)=\chi(z)$) but neither toric nor real analytic. The constructor's three metrics are all toric, and toric metrics
make the monomials orthogonal. The curvature ratio to Fubini–Study lies in $[0.33,3.45]$, so the metric is admissible and far from
Fubini–Study. The monomials are not orthogonal, so the Gram matrix is computed by quadrature (Gauss–Legendre in $\cos\theta$, FFT in the angle).
At $\varepsilon=0$ it is the identity up to $5\cdot10^{-12}$ (control). The imaginary parts of the Fourier coefficients are $\le1.3\cdot10^{-16}$,
so the Gram matrix is real, as the real structure requires. $d\in\{40,80,160,320\}$.

Results:
1. **Normalisation.** $\mathbb E|P_v(0)|^2$ lies between 0.906 and 1.054 at $v\in\{0,0.4,1.3\}$, and it is within 2.3% of 1 at $d=320$
   (1.0174 at $v=0.4$, 1.0227 at $v=1.3$, 0.9998 at $v=0$).
2. **Diagonal at complex points, with a negative control.** $\max_{|w|=\rho}\mathbb E|P_v(w)|^2$ for $\rho=1,2,3$:
   - With the normalised weight $e^{-dH_v/2}$ it stays bounded as $d$ grows from 40 to 320. At $\rho=3$: 2801 to 6383 at $v=0.4$, and 22.3 to
     20.3 at $v=1.3$. This is consistent with a bound $C_Ke^{\Lambda\rho^2}$ with $\Lambda$ of order 1 ($6383\approx e^{0.97\cdot9}$).
   - With the unnormalised weight $e^{-d\psi(v)/2}$ it grows from $2\cdot10^7$ to $1.2\cdot10^{18}$ ($v=0.4$) and from $2.7\cdot10^7$ to
     $8.6\cdot10^{21}$ ($v=1.3$). This is the $e^{O(\sqrt d|w|)}$ growth that the normalisation to second order removes.
   - At $v=0$ the two weights coincide, because $\psi_x(0)=0$.
3. **Off-diagonal, $\rho=2$ torus.** The identity $\mathbb EP_v(w)P_{v'}(w')=\mathbb EP_v(w)\overline{P_{v'}(\bar w')}$ holds exactly in
   floating point (relative error 0), as it must once the Gram matrix is real. $G=\max(|\mathbb EP\bar P|,|\mathbb EPP|)$ decreases in $d$ for all
   four pairs. The pair $(0.2,1.0)$ has both centres inside bumps, where the metric is not real analytic.
   - For the three pairs with $d_{\mathbb RX}\ge0.62$, the local exponent $c_{\rm inc}=-\Delta\log G/(\Delta\sqrt d\cdot d_{\mathbb RX})$
     between consecutive degrees lies between 1.7 and 3.3.
   - The exception is the last step of $(-0.5,1.3)$: at $d=320$, $G\approx10^{-21}$ is below the quadrature floor, so that value of
     $c_{\rm inc}$ (1.2) is not meaningful.
   - For $(0.2,0.6)$, where $\sqrt d\,d_{\mathbb RX}\le6.7$, the exponent rises 0.24, 0.68, 1.99, so this pair is not yet in the
     asymptotic regime.
   - All of this is consistent with $e^{-c_0\sqrt d\,d_X}$. Numerics cannot test the value of $c_0$.
4. **The constant of (e).** The exact Kac–Rice mean is $\frac1\pi\int\sqrt{\partial_x\partial_y\log K|_{y=x}}$. Its ratio to
   $\frac1\pi\operatorname{length}_{\mathbf g}(\mathbb RX)\sqrt d$ is 0.9985, 0.9981, 0.9987, 1.0005 for $d=40,80,160,320$
   ($\operatorname{length}_{\mathbf g}=3.1549$, against $\pi$ for Fubini–Study).
   - Negative control: with $\operatorname{length}_{g_\omega}=\operatorname{length}_{\mathbf g}/\sqrt\pi$, the ratio is 1.77, which is $\sqrt\pi$.
   - Control: Fubini–Study at $d=160$ gives $12.649111=\sqrt{160}$.
   - This confirms $\nu_{BF}=1/\pi$ with the normalisation $\mathbf g=\pi g_\omega$ for a non-toric metric that is not real analytic.

As with the constructor's check, this tests the normalisation and the form of Lemma K\_X and the $m=1$ constant. It is not evidence for any
probabilistic step.

## 6. The LaTeX I would accept

Everything below uses only keys that already exist on the sheet: MM15, ANW25, GW11, Anc20, Anc21, GW16 and NS16. No new bibitem is needed.
The new item keeps the label (N).

**(i) Header summary ("Our progress" paragraph, lines 37–60).** After "while the upper tail at the natural speed $n^{m/2}$ remains open;", insert:

```latex
for the random real sections of $L^d$ over a real projective manifold of dimension $m\ge2$ the upper tail holds at speed $\sqrt d$, with
components of diameter at least $\delta d^{-1/2}$ at speed $d$ for $m=2$ and $d^{m/(2(m-1))}$ for $m\ge3$, and for $m=1$ the number of real
zeros on a real curve has the upper tail at speed $\sqrt d$, so that for every $m\ge1$ the count concentrates at speed $\sqrt d$ in both
directions, optimally for $m=1$ (new as far as we can tell);
```

**(ii) Answer box (line 141).** Replace "the same lower tail holds, at the optimal speed $d^{m/2}$, for the random real sections of $L^d$ over
every real projective manifold." with:

```latex
the same lower tail holds, at the optimal speed $d^{m/2}$, for the random real sections of $L^d$ over every real projective manifold, and
so does the upper tail at speed $\sqrt d$ for every $m\ge1$ (for $m=1$ this is the number of real zeros on a real curve, which therefore
concentrates at the optimal speed $\sqrt d$).
```

**(iii) New item, placed after (21) in the list of results.**

```latex
\item[(N)] \emph{Part (b): the upper tail for real algebraic ensembles.} Let $X$, $(L,h)$, $\mathbf g$, $s_d$, $N_d$, $\tilde X$ and
$\tilde N_d$ be as in (15), let $V_d=\operatorname{vol}_{\mathbf g}(\mathbb RX)\,d^{m/2}$, and let $N^{\ge\delta}_d$ (resp.\ $\tilde N^{\ge\delta}_d$)
be the number of connected components of $Z(s_d)\cap\mathbb RX$ (resp.\ of the zero set on $\tilde X$) of $\mathbf g$-diameter at least
$\delta d^{-1/2}$. For every $m\ge2$, $\varepsilon>0$ and $\delta\in(0,1]$ there are $c,C>0$ such that for all $d\ge1$
\[
\P\{N_d>(\nu_{BF}+\varepsilon)V_d\}\le Ce^{-c\sqrt d},\qquad\P\{N^{\ge\delta}_d>(\nu_{BF}+\varepsilon)V_d\}\le Ce^{-cd^{s_m}},
\]
with $s_2=1$ (the natural speed $d^{m/2}$ when $m=2$) and $s_m=m/(2(m-1))$ for $m\ge3$; the same bounds hold for $\tilde N_d$ and
$\tilde N^{\ge\delta}_d$ with $2V_d$ in place of $V_d$. For $m=1$ (real zeros on a real curve, $\nu_{BF}=1/\pi$),
$\P\{N_d>(\frac1\pi+\varepsilon)\operatorname{length}_{\mathbf g}(\mathbb RX)\sqrt d\}\le Ce^{-c\sqrt d}$ for all $d\ge1$. With (15),
$\P\{|N_d-\nu_{BF}V_d|>\varepsilon V_d\}\le Ce^{-c\sqrt d}$ for every $m\ge1$: $N_d$ concentrates at speed $\sqrt d$ in both directions,
and for $m=1$ this speed is optimal by (15). For $X=\mathbb CP^m$ and $L=\mathcal O(1)$ with the Fubini--Study metric and $m\ge2$, the
bounds for $\tilde N_d$ and $\tilde N^{\ge\delta}_d$ are those of (10).
```

**(iv) Proof in brief (after the proof in brief of (21)).**

```latex
(N): the proof of (10) is run on the finite-range decomposition, the cells and the local estimates of the longer proof of (15). The new
input is the exponential decay of the complexified kernel in real holomorphic charts: once a real holomorphic frame is normalised to second
order at a real centre (by a real affine holomorphic function in the exponent), \cite[Theorem~0.1]{MM15}, which holds at all points of $X$,
including the non-real points near $\mathbb RX$, gives $|\E P(w)\overline{P'(w')}|+|\E P(w)P'(w')|\le Ce^{\Lambda\rho^2}e^{-c\sqrt d\,d_X(x,x')}$
for the rescaled chart fields $P,P'$ at real centres $x,x'$ and complex $|w|,|w'|\le\rho$. Every use of the Gaussian decay in (10) is a sum
over a $d^{-1/2}$-separated family, which exponential decay controls equally well. The cells cover $\mathbb RX$ chart by chart, and no
antipodal symmetry is used. The $O(d^{(m-1)/2})$ cells on chart boundaries are absorbed deterministically. The components that meet the
seams between charts are counted through the zeros on short arcs, as for the cell boundaries in (10).
For $m\ge3$ the restrictions to great $k$-spheres are replaced by almost sure transversality on affine slices of the charts (parametric
transversality; $\mathbb RH^0(X,L^d)$ has no base point on $\mathbb RX$), and the recursion over faces runs in chart coordinates. For
$m=1$ the components are points and the stability lemma reduces to monotonicity. The statements for $\tilde N_d$ and $\tilde N^{\ge\delta}_d$
follow from $\tilde N_d\le2N_d$ and, for large $d$, $\tilde N^{\ge\delta}_d\le2N^{\ge\delta}_d$.
```

**(v) Credit (after the credit for (21)).**

```latex
(N) is new as far as we can tell for every $m\ge2$ outside Kostlan's ensemble, where the statement for $\tilde N_d$ is (10), and for $m=1$
outside Kostlan's ensemble, where \cite[Theorem~2.9]{ANW25} gives the two-sided bound with $\sqrt d/\log^{D_2}d$ in place of $\sqrt d$ on
$[-C_E\sqrt d,C_E\sqrt d]$ in the affine coordinate, a loss that (N) removes for Gaussian coefficients. The rarefaction results
\cite{GW11,Anc20} concern counts of the order of the maximal count;
\cite[Theorem~2]{GW11} bounds the probability of at least $\epsilon(d)\sqrt d$ real zeros on a real curve by $Cd^{3/2}e^{-D\epsilon(d)^2}$,
which is effective only for $\epsilon(d)\gg\sqrt{\log d}$; and the deviation bound near the mean \cite[Theorem~1.1]{Anc21} decays faster
than every power of $d$ but not exponentially (\cite[Remark~1.2]{Anc21} expects an exponential bound for real analytic metrics; (N) needs
no analyticity). No new probabilistic method is claimed: the proof is that of (10), with the exponential off-diagonal decay of the Bergman
kernel \cite[Theorem~0.1]{MM15} in place of the Gaussian decay of Kostlan's kernel, and with the local estimates and the mean of (15)
(for $m=1$ the mean is \cite[Theorem~1.1]{GW16}). New are the uniform bounds for the complexified kernel in real holomorphic charts,
obtained from \cite{MM15} at complex points after a real holomorphic frame is normalised to second order at a real centre, and the
bookkeeping for cells that cover $\mathbb RX$ chart by chart.
```

**(vi) "Previous results", item "$m=1$: solved" (lines 109–110).** Replace "(whether this includes the rate $e^{-c\sqrt n}$ for the
one-variable Kostlan ensemble was not checked)." with:

```latex
(for the one-variable Kostlan ensemble, \cite[Theorem~2.9]{ANW25} gives
$\P\{|N_I-\E N_I|\ge\varepsilon\sqrt n\}\le e^{-(\varepsilon^{D_1}/\log^{D_2}n)\sqrt n}$ for $n^{-c}\le\varepsilon\le1$ on
$I=[-C_E\sqrt n,C_E\sqrt n]$, for coefficients with a log-Sobolev inequality and a bounded density, Gaussian included: the rate
$e^{-c\sqrt n}$ up to a power of $\log n$).
```

**(vii) "Still open" (line 765).** Replace "the upper tail at speed $d^{m/2}$ for the real algebraic ensembles of (15);" with:

```latex
the upper tail at speed $d^{m/2}$ for the real algebraic ensembles of (15) when $m\ge2$ (proved in (N) for $N^{\ge\delta}_d$ when $m=2$;
for $m\ge3$ it would follow for $N^{\ge\delta}_d$ from exponential joint tails for the component counts of the restrictions of $s_d$ to the
coordinate $k$-faces of separated cells of size $O(d^{-1/2})$ in real holomorphic charts, $2\le k\le m-1$, an algebraic analogue of Lemma~U);
```

**(viii) Audit record (line 787).** Replace "item (21): \texttt{targets/potential-clusters/AUDIT.md}." with the following, keeping the
trailing `\\`:

```latex
item (21): \texttt{targets/potential-clusters/AUDIT.md}; item (N): \texttt{targets/algebraic-upper-tail/AUDIT.md}.
```

**(ix) Bibitems.** No new key is needed. The keys used by (N) were checked as follows:
- MM15: Math. Ann. 362 (2015), no. 3–4, 1327–1347; Crossref DOI 10.1007/s00208-014-1137-0; arXiv:1310.3776.
- GW11: Publ. Math. IHÉS 113 (2011), 69–96; arXiv:1005.3228.
- Anc21: IMRN 2021, no. 9, 7004–7059, DOI 10.1093/imrn/rnz051 (Crossref).
- GW16: JEMS 18 (2016), no. 4, 733–772, as on the sheet.

All of these match the sheet. Optional completions (R5), checked against Crossref:

```latex
\bibitem{ANW25} A.~Aguirre, H.~H.~Nguyen, J.~Wang, \emph{Concentration of the number of real roots of random
polynomials}, Electron.\ J.\ Probab.\ \textbf{30} (2025), 1--43, DOI 10.1214/25-ejp1383; arXiv:2402.08773 (theorem numbers refer to
the arXiv version).
\bibitem{Anc20} M.~Ancona, \emph{Exponential rarefaction of maximal real algebraic hypersurfaces}, J.\ Eur.\ Math.\ Soc.\ (JEMS)
\textbf{26} (2024), no.~4, 1423--1444, DOI 10.4171/JEMS/1311; arXiv:2009.11951.
```

## 7. Progress log (PT)

- 10:15: started. md5 of `constructor_A.md` recorded (998463fa1cceeac4caeba0bcde77f56b, 739 lines). Read `targets/ROLES.md` and `AUDIT.md`.
- by 10:33: read `constructor_A.md` in full (§§0–18); skeleton written. Rerun of `code_A` identical; md5 unchanged at 10:33.
- 10:41: imports from [KoL], [KU], MM15, GW11, Anc21 and ANW25 checked; F1–F4 identified; own numerics written and run; citation-index and web
  searches done. Sections 1–5 written.
- 10:47: §6 (LaTeX) written. Bibliographic data checked against Crossref. DLM06 numbering checked in its arXiv source (R6).
- 10:48: end-of-audit check. `constructor_A.md` is **unchanged** (md5 998463fa1cceeac4caeba0bcde77f56b, 739 lines), and `code_A/` is
  unchanged (d4da8d29…, e7ef881f…). There is no `__pycache__` anywhere in the target. No git command was run except reads.
