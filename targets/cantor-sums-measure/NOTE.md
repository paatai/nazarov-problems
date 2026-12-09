STATUS (2026-12-09 14:25 PT): first pass audited (hostile + blind). Explicit certified pairs with intervals near Pourbarat's stable-intersection pair are correct but KNOWN in kind (Pourbarat 2015) — no progress claimed; N190 remains STILL OPEN. See AUDIT.md.

# Target cantor-sums-measure — Lebesgue measure / interior of C_a + λC_b (N190 = P058-Q3)

Curated by Paata Ivanisvili.

Status (catalogue): STILL OPEN (`catalog/openness/G_prob_comb.md`, block P058-Q3). Attack 2026-12-09 (note-writer +
constructor A, `constructor_A.md`, `code_A/`). Claim tags: [proved] (complete written proof; computer-assisted = exact
criterion + certificate script + its output), [conditional on X], [numerical] (evidence only), [failed], [open]. Novelty
labels: KNOWN (citation) / NEW AS FAR AS WE CAN TELL (searches listed in `constructor_A.md` §7). Nothing below is audited
(no `AUDIT.md` yet). **Version: v1 (2026-12-09 ~21:55 UTC).**

**Bottom line.** Both questions remain open for the test pair $(a,b)=(\frac14,\frac13)$. New: an exact-rational,
computer-assisted proof that for the explicit non-resonant pair $(a,b)=(\frac{1413}{5000},\frac{751}{2000})$ in the
mysterious region, $C_a+\lambda C_b$ has non-empty interior for **every** $\lambda\neq0$ (e.g. $C_a+C_b\supset[0.01,1.98997]$).
The same holds on the explicit box $[\frac{1413}{5000}\pm10^{-7}]\times[\frac{751}{2000}\pm10^{-7}]$, for all non-resonant pairs
in it. These pairs lie within $3\cdot10^{-5}$ of Pourbarat's resonant stable-intersection pair, so they are new only as
explicit, certified instances of a phenomenon already known to occur on a non-explicit open set. For $(\frac14,\frac13)$ the same search
finds no self-covering family ([failed]), and the part (b) numerics show no $\lambda$ with decaying measure ([numerical]).

## 1. Source (verbatim)
F. Nazarov, Y. Peres, P. Shmerkin, *Convolutions of Cantor measures without resonance*, Israel J. Math. 187 (2012), 93–116,
arXiv:0905.3850 (TeX `data/src/P058/main.tex`, lines 1101–1108), Section 5 "Remarks and open questions":

> \textbf{The measure of $C_a+\lambda C_b$}. In \cite{PeresShmerkin2009} it was asked whether $C_a+ C_b$ has positive
> Lebesgue measure whenever $d_a+d_b>1$ and $\log b/\log a\notin\mathbb{Q}$. Theorem \ref{th:example} suggests that $C_a +
> \lambda C_b$ may have zero Lebesgue measure for some nonzero values of $\lambda$ if $1/a$ and $1/b$ are Pisot numbers, but we
> do not have a proof. Even in this case, it could still be that $C_a+C_b$ has positive measure, but one would need a different
> method of proof.

[PeresShmerkin2009] = Y. Peres, P. Shmerkin, *Resonance between Cantor sets*, ETDS 29 (2009), 201–221.
Theorem \ref{th:example} = NPS Theorem 4.1 (`main.tex` lines 873–877): if $0<a<b<1/2$, $\log b/\log a\notin\mathbb Q$ and
$1/a,1/b$ are Pisot, there is a dense $G_\delta$ set $B\subset(0,\infty)$ with $\nu^\lambda_{a,b}$ singular for $\lambda\in B$.
NPS lemma `lemma:setofexceptions` (`main.tex` 970–976): $B=\{\lambda>0:|\lambda a^{-n}-b^{-m}|<\varepsilon$ for infinitely many $(n,m)\}$,
$\varepsilon=\frac12\operatorname{dist}(\{b^{-n}\},\mathbb Z+\frac12)$, in the coordinates $X_t=\sum_{j\ge0}\pm t^j$.

## 2. Notation and precise statement
- $0<a<1/2$: $C_a=\{(1-a)\sum_{j\ge0}\omega_ja^j:\omega_j\in\{0,1\}\}\subset[0,1]$; $C_a=aC_a\cup(aC_a+1-a)$; symmetric
  ($C_a=1-C_a$); thickness $\tau_a=a/(1-2a)$; $d_a=\log2/\log(1/a)$.
- $\mu_a$ = Cantor–Lebesgue measure; $\nu^\lambda_{a,b}=\mu_a*(\mu_b\circ S_\lambda^{-1})$ (natural measure on $C_a+\lambda C_b$).
- $S(\rho):=C_a+\rho C_b\subset[0,1+\rho]$ ($\rho>0$). Because $C_b=1-C_b$: $C_a-\rho C_b=S(\rho)-\rho$, so sums and differences
  are translates and results on "arithmetic differences of middle Cantor sets" apply verbatim; $\lambda>0$ wlog.
- NPS coordinates: $X_a=\frac{2}{1-a}x-\frac1{1-a}$, so $\lambda_{\rm NPS}=\lambda\,\frac{1-b}{1-a}$; for $(\frac14,\frac13)$,
  $\lambda_{\rm NPS}=\frac89\lambda$.
- Middle-$\alpha$ notation: $C_\alpha$ (remove the middle $\alpha$) $=C_a$ with $a=(1-\alpha)/2$; Pourbarat writes $p=1/a$.
- Words: $t_u=(1-a)\sum_{j<n}u_ja^j$ ($u\in\{0,1\}^n$), $s_v=(1-b)\sum_{j<m}v_jb^j$; then for every $(n,m)$
  $$S(\rho)=\bigcup_{u,v}\big(a^nS(\rho b^m/a^n)+t_u+\rho s_v\big).\tag{R}$$
- **Mysterious region** $\mathcal R=\{(a,b)\in(0,\tfrac12)^2:\ d_a+d_b>1,\ \tau_a\tau_b<1\}$; resonant means
  $\log b/\log a\in\mathbb Q$.

**Question (a)** (Peres–Shmerkin). $d_a+d_b>1$, $\log b/\log a\notin\mathbb Q$ $\Rightarrow$ $\mathrm{Leb}(C_a+C_b)>0$?
**Question (b)** (NPS). If moreover $1/a,1/b$ Pisot (e.g. $a=\frac14,b=\frac13$): is there $\lambda\ne0$ with
$\mathrm{Leb}(C_a+\lambda C_b)=0$?
Interpretation: (a) is asked for every such pair; it is non-trivial only on $\mathcal R$. Its strongest positive form is
"$C_a+C_b$ contains an interval". The test pair is $(\frac14,\frac13)$: $\tau_a\tau_b=\frac12$,
$d_a+d_b=\frac12+\frac{\log2}{\log3}=1.13093$, $\log3/\log4\notin\mathbb Q$, and $4$, $3$ are Pisot.

## 3. Known results (exact statements, checked against the sources where available)
| # | statement | where it applies in $(a,b)$ | reference |
|---|---|---|---|
| K1 | $\tau_a\tau_b\ge1\Rightarrow C_a+C_b=[0,2]$ | thick region | Newhouse gap lemma; Astels, TAMS 352 (2000) (for two sets his normalized-thickness test is $\tau_1\tau_2\ge1$) |
| K2 | symmetric homogeneous sums are a Cantor set, $[0,2]$, or an M-Cantorval | all | Mendes–Oliveira, Nonlinearity 7 (1994) Cor. B; Anisca–Ilie, CMB 44 (2001); Anisca–Chlebovec, Nonlinearity 22 (2009) |
| K3 | $\log b/\log a\notin\mathbb Q$, $(a,b)\in\mathcal R\Rightarrow C_a+C_b\ne[0,2]$ | all non-resonant pairs in $\mathcal R$ | Mendes–Oliveira Thm D (as summarized in Solomyak 1997, Remark 3); Pourbarat, ETDS 2023, item I) (as quoted in arXiv:1306.5880v12) |
| K4 | resonant curves: for $\gamma=\lambda^\theta$, $\theta\in\{n,\frac{n+1}n\}$, $C_\gamma+C_\lambda=[0,2]$ iff $\gamma\ge1-2\lambda$; Pourbarat (ETDS 2023) extends this to every rational $\theta$ (interval iff $\tau\tau'\ge1/\gamma$ and a floor/ceiling identity) | explicit **resonant** pairs in $\mathcal R$ with an interval, e.g. $(\lambda^2,\lambda)$, $\lambda=\sqrt2-1$ ($\tau\tau'=0.631$) | Mendes–Oliveira Thm D; Pourbarat ETDS 2023 |
| K5 | resonant dimension drop: $b=a^{p/q}$, $2^{p+q}-1<a^{-p}<2^{p+q}$ $\Rightarrow$ $\dim(C_a+C_b)<1$ though $d_a+d_b>1$ (so Leb $=0$, empty interior) | arcs listed in `code_A/region_table.txt` (e.g. diagonal $a=b\in(\frac14,\frac13)$) | Solomyak 1997 Remark 2; Peres–Shmerkin 2009; Mendes, PAMS 127 (1999) |
| K6 | for every $a$, $\mathrm{Leb}(C_a+C_b)>0$ for a.e. $b$ with $d_a+d_b>1$ (hence a.e. on every horizontal/vertical line in $\mathcal R$) | a.e. | Solomyak, Indag. Math. 8 (1997) Thm 1; Peres–Solomyak TAMS 350 (1998) (general compact $K$, a.e. $\lambda$) |
| K7 | Solomyak 1997 Remark 4: "It is not known whether positive Lebesgue measure implies nonempty interior for the sums $K_\gamma+K_\lambda$, or even if this is true generically or typically in $\mathcal R$." | — | Solomyak 1997 |
| K8 | resonant pair $1/a=\gamma^{40}$, $1/b=\gamma^{31}$, $\gamma=1.0321$ ($a=0.282572$, $b=0.375513$, $\tau\tau'=0.98006$) has a recurrent compact set, hence stable intersection; by openness, a **non-explicit** open set of pairs (including non-resonant ones) in $\mathcal R$ whose sums contain intervals | neighbourhood of that point, radius not given | Pourbarat, Commun. Contemp. Math. (2015), arXiv:1306.5879 |
| K9 | perturbative interval creation: arbitrarily close (in the IFS sense) homogeneous / self-similar sets with $\widetilde K+rK'\supset$ interval; "still open whether the sum contains an interval for a.e. $(a,b)\in\mathcal R$" | not middle-$\alpha$ pairs themselves | Takahashi, TAMS (2019), arXiv:1710.10066; JMAA (2019), arXiv:1808.05758 |
| K10 | lateral-thickness tests (Moreira's generalized thickness test, Honary–Moreira–Pourbarat, Pourbarat JDE 2019) reduce to $\tau_a\tau_b>1$ for symmetric middle Cantor sets | nothing new in $\mathcal R$ for middle-$\alpha$ | Moreira 1996; Honary–Moreira–Pourbarat 2005; Pourbarat 2019 |
| K11 | Hunt–Kan–Yorke (TAMS 1993), Kraft (Amer. Math. Monthly 1994), Nowakowski (arXiv:2102.11194), Pathak (arXiv:2307.08135): thickness conditions for intersections; exact characterisation of when $C(a)-C(b)$ is an interval for central Cantor sets; intervals in sums and products. For constant ratios these give nothing beyond K1, K3, K4 | — | as cited |
| K12 | Peres–Shmerkin 2009: $\dim_H(C_a+\lambda C_b)=\min(1,d_a+d_b)$ for all $\lambda\ne0$ (non-resonant). NPS Thm 1.1/4.1: correlation dimension; singular $\nu^\lambda$ on a dense $G_\delta$ (Pisot case) | — | as cited |

**What is known for explicit pairs in $\mathcal R$.** Interval known: only resonant pairs (K4), plus the non-explicit
neighbourhood of K8. Empty interior / measure zero known: only resonant pairs (K5, and other resonant Cantor-set cases).
For explicit **non-resonant** pairs in $\mathcal R$ we found nothing in the literature, in either direction. The table of
region boundaries and points is `code_A/region_table.txt`. Not accessed in full: Pourbarat ETDS 2023 (its abstract says it
"explicitly present[s] pairs ... which have stable intersection, while not satisfying the generalized thickness test"; we
could not check whether these are non-resonant middle-$\alpha$ pairs), Pourbarat DCDS 2018 (abstract: all triples
$(\alpha,\beta,\lambda)$ with $C_\alpha-\lambda C_\beta$ a closed interval; such pairs are covered by K3/K4), Pourbarat DCDS
2024, Gorodetski–Northrup 2018 and Hare–Mendivil–Zuberman 2013 (abstracts only).

## 4. Results of this attack (details and proofs in `constructor_A.md`)
- Criterion (§2 there): a family $\{F(\rho)\}_{\rho\in[\rho_0,\rho_1]}$, $0<\rho_0<\rho_1<\infty$, with every
  $x\in F(\rho)$ in some child image $a^nF(\rho b^m/a^n)+t_u+\rho s_v$ ($(n,m)\neq(0,0)$, $\rho b^m/a^n\in[\rho_0,\rho_1]$)
  satisfies $F(\rho)\subset S(\rho)$.
- Certificate (§3): $(a,b)=(\frac{1413}{5000},\frac{751}{2000})$, $\rho\in[\frac34,\frac32]$ in 2000 log-uniform cells, moves
  $(1,1),(2,2),(2,3),(3,4),(4,5)$; 1,209,834 child images checked in exact rationals; 0 failures
  (`code_A/verify_02826_03755.txt`). A second family, searched with child margin $10^{-6}$, passes the exact check for all
  $(a,b)$ in the box $[\frac{1413}{5000}\pm10^{-7}]\times[\frac{751}{2000}\pm10^{-7}]$ at once (`code_A/verify_box_02826_03755.txt`).
  Of six neighbouring rational pairs, $(\frac{283}{1000},\frac38)$ is certified the same
  way; the other five collapse even with $\tau\tau'$ up to 0.994. Pairs on the 31/40 curve deeper in $\mathcal R$ collapse too.
  Success requires closeness to Pourbarat's point, not to the thickness curve (`code_A/batch_certs.txt`).
- $(\frac14,\frac13)$: no self-covering family at relative ρ-resolutions down to $3.5\cdot10^{-5}$ (§4).
- Easy structural facts (§5): $\lambda\mapsto\mathrm{Leb}\,S(\lambda)$ is upper semicontinuous; the sets
  $Z=\{\lambda:\mathrm{Leb}\,S(\lambda)=0\}$ and $P=\{\lambda:\operatorname{int}S(\lambda)\ne\emptyset\}$ are invariant under
  $\lambda\mapsto a\lambda$ and $\lambda\mapsto\lambda/b$; so $Z\ne\emptyset\Rightarrow Z$ is a dense $G_\delta$, and $P\ne\emptyset\Rightarrow P$ is dense.
- Part (b) numerics (§6): each exact digit coincidence $\lambda_{\rm NPS}=3^m/4^n$ costs a one-time drop of 15–17% in the
  outer measure at depth $n$. No $\lambda$ with decaying measure was found.

## 5. Forbidden / false routes
- Singularity of $\nu^\lambda$ (NPS Thm 4.1) does not give $\mathrm{Leb}(C_a+\lambda C_b)=0$.
- Outer approximations $U_{n,m}$ with unbalanced scales ($b^m/a^n$ far from 1) "stabilise" spuriously (e.g. $U_{10,12}=U_{11,13}$
  for $(\frac14,\frac13)$; depths $n=m$ for $(0.3,0.36)$): the hull is self-covering at those relative scales. Even balanced
  outer approximations are only **upper** bounds for the measure; no lower bound follows from them.
- Families that contain the hull endpoints cannot be self-covering in $\mathcal R$ for non-resonant pairs: gaps accumulate at
  $0$ and $1+\rho$ (this is the mechanism behind K3). A search started from the full hulls reports a spurious "fixed point" whose
  endpoint components shrink below floating-point resolution (seen for $(0.2826,0.3755)$). Start from $[\delta_0,1+\rho-\delta_0]$.
- ρ-uniform cells cost an erosion of $\Delta\rho\cdot s_v$ per child image, which does not shrink with depth. Where $S(\rho)$ has
  gaps of size $\ll\Delta\rho$ (for $(0.3,0.36)$ the balanced outer approximation of $S(1)$ has 117 components whose 116 gaps
  total $8.3\cdot10^{-5}$), the erosion cascades and the
  search collapses. This is a limit of the method, not evidence against intervals.

## 6. Claims ledger
| id | claim | tag | novelty |
|---|---|---|---|
| C1 | recurrent-family criterion (stated above) | [proved] (`constructor_A.md` §2) | KNOWN in substance (recurrent compact sets: Moreira–Yoccoz 2001; Pourbarat 2015; Takahashi 2019); our cell formulation is routine |
| C2 | $(a,b)=(\frac{1413}{5000},\frac{751}{2000})\in\mathcal R$, non-resonant: $C_a+\rho C_b\supset F_i$ for all $\rho\in[\frac34,\frac32]$; $C_a+C_b\supset[0.01,1.98997]$ | [proved] computer-assisted, exact rationals (`code_A/verify_cert.py`, `cert_02826_03755.json`, `verify_02826_03755.txt`) | NEW AS FAR AS WE CAN TELL as an explicit certified pair; KNOWN in kind (K8: Pourbarat's point is at distance $3\cdot10^{-5}$, inside a non-explicit open set) |
| C3 | for that pair, $\operatorname{int}(C_a+\lambda C_b)\neq\emptyset$ for every $\lambda\neq0$ | [proved] (C2 + invariance §5) | same as C2 |
| C3b | box version: for every $(a,b)\in[\frac{1413}{5000}\pm10^{-7}]\times[\frac{751}{2000}\pm10^{-7}]\subset\mathcal R$ and $\rho\in[\frac34,\frac32]$, $C_a+\rho C_b\supset F_i$ (one family for the whole box), so $C_a+C_b\supset[0.01,1.98997]$; interior for all $\lambda\ne0$ at every non-resonant pair of the box | [proved] computer-assisted, exact rationals (`code_A/verify_box.py`, `cert_02826_03755_m6.json`, `verify_box_02826_03755.txt`; `constructor_A.md` §3.5) | NEW AS FAR AS WE CAN TELL as an explicit open set of pairs; KNOWN in kind (K8) |
| C4 | $(\frac{283}{1000},\frac38)$ (non-resonant, $\tau\tau'=0.978$): same conclusions as C2 and C3 (`code_A/cert_0283_0375.json`, `verify_0283_0375.txt`) | [proved] computer-assisted, exact rationals | same as C2 |
| C4' | the uniform-cell search succeeds only near Pourbarat's point: log ratio within about 0.002 of 31/40 **and** $\tau\tau'\approx0.98$. Nearby pairs with $\tau\tau'$ up to 0.994 fail, and so do pairs on the 31/40 curve with $\tau\tau'\le0.915$ (`code_A/batch_certs.txt`, `gfp_runs.txt`) | [numerical] | — |
| C5 | upper semicontinuity of $\lambda\mapsto\mathrm{Leb}\,S(\lambda)$; invariance of $Z,P$; $Z\ne\emptyset\Rightarrow$ dense $G_\delta$ | [proved] | KNOWN in substance (folklore; cf. Pourbarat arXiv:2411.14861 corollaries to Thm A for interior) |
| C6 | $(\frac14,\frac13)$: the greatest-fixed-point search finds no ρ-uniform self-covering family (cells of relative width $\ge3.5\cdot10^{-5}$, moves up to $(3,4)$; 2000 cells with moves up to $(4,5)$; up to pruning and rounding) | [failed] | — |
| C7 | $(\frac14,\frac13)$, $\lambda=1$: balanced outer measures $1.7627,1.6897,1.6765,1.6366,1.6311$ at depths $n=4,\dots,12$; 12-adic covers $[1.6450,1.6496]$ at $k=6$ | [numerical] (upper bounds only) | — |
| C8 | part (b): exact coincidences $\lambda_{\rm NPS}=3^m/4^n$ give a one-time 15–17% drop at depth $n$; no decay found on an 800-point scan of $\lambda_{\rm NPS}\in[1,\frac43)$ | [numerical] | NEW AS FAR AS WE CAN TELL (as numerics) |
| C9 | the slope-tracking prototype `tgfp.py` (affine-in-ρ endpoints) reproduces the thick case but multiplies overlapping slivers on $(0.3,0.36)$ | [failed] (unfinished tool) | — |

**Smallest missing lemma (a), for $(\frac14,\frac13)$:** a recurrent family, i.e. a compact $\rho$-range $I\ni1$ and non-empty
finite unions of intervals $F(\rho)$, $\rho\in I$, with every point of $F(\rho)$ in a child image
$\frac1{4^n}F(\rho\,4^n/3^m)+t_u+\rho s_v$. Our searches find no family that is uniform on ρ-cells of relative width
$\ge3.5\cdot10^{-5}$. **For (b):** a drop-compounding estimate: there is $\theta<1$ such that every $\lambda^*$ is a limit of
$\lambda$ with $\mathrm{Leb}\,S(\lambda)\le\theta\,\mathrm{Leb}\,S(\lambda^*)$. Together with C5 this would make
$\{\lambda:\mathrm{Leb}\,S(\lambda)=0\}$ a dense $G_\delta$.
