# Hostile audit of `constructor_A.md` (target projection-body-fixed-points, N108)

Curated by Paata Ivanisvili

STATUS: FINAL (2026-12-09). Role: hostile auditor (`targets/ROLES.md`).
- Audited: `constructor_A.md` as of 2026-12-09 22:06 (483 lines), the ledger in `NOTE.md`, and `code_A/`.
- Not read: the blind reconstruction and the blind statements.
- No constructor file was edited, and there were no git writes. A bytecode cache that my rerun created in `code_A/` was removed.
- Scratch code and outputs: `code_hostile_A/`.

## 0. Bottom line

- **No fatal and no serious mathematical error.** I re-derived every [proved] claim line by line. All are VALID or VALID WITH
  FIXES. The fixes concern degenerate cases, citations and wording; none changes a statement that is used later.
- **Serious, but about novelty only (S1):** the proof of Thm 2.2 is labelled "NEW AS FAR AS WE CAN TELL". It is KNOWN IN
  SUBSTANCE. Weil 1971 proves the theorem the same way: count the facet directions of a zonotope (the hyperplanes spanned by its
  generators), compare with the number of generators, and analyse the equality case with real projective incidence theorems
  (Motzkin 1951, Kelly–Moser 1958). The lattice-theoretic phrasing (Greene, Heron) is a repackaging.
- **Moderate (M1):** §5 mixes tags ("First-order kernel [proved, formal]"; NOTE F7 "[proved] first order (formal)"). Also, the
  "First variation [proved]" bullet contains a sub-claim that is false for a general perturbation $\mu_1$.
- **Novelty of the main new items** (Thms 3.3, 3.5, Cor. 3.6, Thm 4.1, Prop. 4.2): NEW AS FAR AS WE CAN TELL.

## 1. Verdict table

| item | verdict | note |
|---|---|---|
| (Z1)–(Z7) standing facts | VALID | classical; constants rechecked (segment, disc $Z(\frac r4\lambda_E)$, (Z4) in $\mathbb R^3$, (Z7) symmetry); theorem numbers in Schneider's book not checked |
| Prop. 1.1 product formula (incl. $d_i=1$ convention $\Pi[-a,a]=[-1,1]$, $S_{[-a,a]}=\delta_1+\delta_{-1}$) | VALID | re-derived; the $d_i=1$ convention is the one that makes the formula true |
| Cor. 1.2 prism formula, constant $4$ | VALID | $\Pi(C\times[-h,h])=(4hRC)\times[-\lvert C\rvert,\lvert C\rvert]$; rerun: rel. err. $4.5\cdot10^{-16}$ |
| Prop. 1.3 (i)–(iv) | VALID | (iv): $\alpha_1/\alpha_2=1$ checked by (i) |
| Cor. 1.4 (products; balls as factors) | VALID WITH FIXES | m1: factors must be origin-centred; "(FP) factors ⇒ (FP), (P2) factors ⇒ (P2)" |
| Prop. 1.5 (FP) ⇒ (P2) | VALID | GL-invariance of $P$, Minkowski equality case, symmetry kills the translation; all correct |
| Lemma 2.1 (generators and weights of $\Pi Z$) | VALID | re-derived; rerun counts agree |
| Thm 2.2 (Weil), all directions (a)⇔(b)⇔(c) | VALID WITH FIXES | m3 (citations "as recalled"), m4 (zonotope step); novelty: S1 |
| Lemma 3.1 (1)–(4) | VALID WITH FIXES | m2: $\pm z$ degenerate case; Fubini step for "countably many $L$" |
| Lemma 3.2 ($T\star$ action, $\lvert\mathcal A\rvert=\lvert\mathcal R\rvert$) | VALID | needs $\mathcal A$ finite, which Thm 3.3 assumes |
| Thm 3.3 (trichotomy) | VALID WITH FIXES | m5: de Bruijn–Erdős equality case "projective plane" must be excluded over $\mathbb R$ |
| Thm 3.5 (i)–(iv) | VALID | all constants rederived: $\kappa=4\eta$, $\kappa=4(\eta+s)$, $\lvert C+I\rvert=\lvert C\rvert+4sh_C(e_2)$, $G\lvert E$, cancellations |
| Cor. 3.6 | VALID | Thm 3.3 + Thm 3.5(iii),(iv) |
| Thm 4.1 (revolution: cylinder or strictly convex) | VALID | case split $(A,B)$ against Thm 3.5 (i)–(iii) is complete |
| Normal form $T=\mathrm{diag}(a,a,b)$ | VALID WITH FIXES | m6: two group-theoretic steps to spell out |
| Prop. 4.2: $L^*1$, $(4/\pi)^n\le\lVert L^n\rVert\le(\pi/2)^n$, $r(L)\ge\sqrt2$ | VALID | re-derived; $L^*1$ concave in $\sin^2\theta$ with $L^*1'(0)=2(1/\pi-\pi/8)<0$ |
| Prop. 4.2 value $r(L)\approx\sqrt2$ [numerical] | VALID as [numerical] | independently corroborated (§3 below); remark "no genuine eigenvector" UNCLEAR (m8) |
| §5 "First variation [proved]" | VALID WITH FIXES | M1: the $E_3$ sub-claim holds only for $\mu_1$ carried by $\bigcup E_i$ plus atoms |
| §5 "First-order kernel [proved, formal]" | INVALID label | M1: a formal computation; tag [formal] |
| §5 second order [heuristic] | label correct | — |
| §6 numerics table | VALID WITH FIXES | m7: two misreported numbers |
| "only ellipsoids among strictly convex bodies of revolution" | correctly tagged | [open] (Lemma S) with [numerical] support, everywhere |
| §7 novelty labels | VALID WITH FIXES | S1 (Thm 2.2 proof), m9 (Prop. 1.5), m10 (citation slip) |

## 2. Findings by severity, each with an exact fix

### Fatal

None.

### Serious

**S1 (novelty overclaim, Thm 2.2).** Locations: `constructor_A.md` lines 21–22, 157–159, 447–448, 454; `NOTE.md` line 2 ("a
matroid proof of Weil's theorem") and line 97 (F3).

*Evidence.* Weil's paper itself is paywalled and was not read. Two sources pin down its method.
- Bourgain–Lindenstrauss, *Projection bodies*, GAFA Seminar 1986–87, Lecture Notes in Math. 1317 (1988), §1, item (v); full text
  read during this audit; paraphrased here, not quoted. A zonotope with $m$ pairwise non-parallel generators has at least $2m$
  facets. The case of exactly $2m$ facets is analysed by results on arrangements of points and hyperplanes in projective space,
  and that analysis is Weil's. Weil's argument consists of counting faces of polytopes plus such combinatorial statements on
  projective arrangements.
- Weil's reference list, taken from the publisher page. It cites Aleksandrov, Bonnesen–Fenchel, Coxeter 1962 (projective diagrams
  of zonohedra), Fenchel–Jessen, Kelly–Moser 1958 (ordinary lines), Petty and Schneider. It also cites Motzkin 1951, whose
  theorems $T_d$ say that $n$ points spanning a real projective space determine at least $n$ hyperplanes.

The constructor's proof follows the same steps:
1. Generator directions of $\Pi Z$ are the spanned hyperplanes (Lemma 2.1).
2. Hyperplanes $\ge$ points, applied twice.
3. Equality analysis.

Only the source of the equality case differs: lattice theory (Greene 1970, modular decomposition) instead of real incidence
geometry.

*Exact fix.*
- Lines 21–22. Replace "The result is KNOWN (Weil 1971); this proof is NEW AS FAR AS WE CAN TELL (Weil's paper not accessed)."
  with: "The result is KNOWN (Weil 1971), and the proof is KNOWN IN SUBSTANCE. Weil counts the facets of zonotopes and analyses the
  equality case with incidence theorems for points and hyperplanes in real projective space (Motzkin 1951; Kelly–Moser 1958); see
  Bourgain–Lindenstrauss 1988, §1(v). We quote the equality case from matroid theory instead (Greene 1970; Heron 1973)."
- Lines 157–159. Replace "The matroid route (Greene + Sylvester–Gallai) is NEW AS FAR AS WE CAN TELL." with "The matroid phrasing
  repackages Weil's argument (KNOWN IN SUBSTANCE)."
- Line 454. Novelty column: "result KNOWN (Weil 1971); proof KNOWN IN SUBSTANCE (Weil's facet count + projective incidences;
  matroid phrasing only)".
- Lines 447–448. Add "Weil 1971 itself relies on Motzkin 1951 and Kelly–Moser 1958."
- `NOTE.md` line 2. "a matroid proof of Weil's theorem" → "a matroid-language write-up of Weil's proof". Line 97 (F3): novelty
  column as for line 454.

### Moderate

**M1 (§5 labels; false sub-claim).** Locations: `constructor_A.md` lines 391–400 and line 40; `NOTE.md` line 104 (F7).

The formula $\delta\nu=4\sum_i(\pi_{e_i})_\#(|e_i\times w|\,\mu_1(dw))$ is correct: it is the exact derivative of the quadratic
map. The next sentence, however, is false for a general signed $\mu_1$: "On $E_3$ its non-atomic part is
$4R_{90}(\mu_1|_{E_3})^c$." Any part of $\mu_1$ off $E_1\cup E_2\cup E_3$ also contributes. For example, diffuse mass of $\mu_1$
gives non-atomic mass on $E_3$ through $\pi_{e_3}$.

The "First-order kernel" bullet also cannot be [proved] as stated. $T_1$ moving the atoms produces dipoles, not measures, so the
matching is formal. The constructor's own tag already says "formal".

*Exact fix.*
- Line 393. Replace "On $E_3$ its non-atomic part is $4R_{90}(\mu_1|_{E_3})^c$" with: "On $E_3$ its non-atomic part is
  $4\big[(\pi_{e_3})_\#(|e_3\times w|\,\mu_1(dw))\big]^c$. If $\mu_1$ is carried by $E_1\cup E_2\cup E_3$ plus atoms, this equals
  $4R_{90}(\mu_1|_{E_3})^c$ (for $w\in E_1\cup E_2$, $\pi_{e_3}(w)\in\{\pm e_1,\pm e_2\}$)."
- Line 395. "[proved, formal]" → "[formal]".
- Line 40. "[proved at first order, §5]" → "[formal first-order computation, §5]".
- `NOTE.md` F7. "[proved] first order (formal)" → "[formal] first order; [heuristic] beyond".

### Minor

**m1 (Cor. 1.4, lines 97–99; Prop. 1.3(iii),(iv)).** As defined in NOTE, (FP) and (P2) force $K$ to be origin-symmetric: $\Pi K$
and $\Pi^2K$ are. So a product with a non-centred factor is only a translate of a solution. Also, "any lower-dimensional solution"
mixes the two classes. Prop. 1.3(iii) needs every factor to solve (FP), and (iv) needs every factor to solve (P2).

*Fix.* Replace the first sentence with: "Every linear image of a product $K_1\times\dots\times K_m$ of origin-centred factors
solves (FP) [resp. (P2)] if each factor is a segment, a centred planar centrally symmetric body, a Euclidean ball $B^k$ ($k\ge3$)
(these solve both), or more generally a lower-dimensional solution of (FP) [resp. (P2)]." Balls as factors are correct:
$\Pi B^k=\kappa_{k-1}B^k$.

**m2 (Lemma 3.1(2), lines 175–179 and 186–194).**

*(a) Degenerate case.* The condition should be $\mu\big(S^2\setminus(U_z\cup\{\pm z\})\big)>0$. If
$\mu=\frac{m_z}2(\delta_z+\delta_{-z})$ (a segment), then $U_z=\emptyset$ and $\mu(S^2\setminus U_z)>0$, yet $\nu=0$. This is the only
case where the two conditions differ. If a rich line passes through $z$, then $\pm z\in U_z$ and the two sets coincide. If none
does, then $U_z=\emptyset$ and the conditions differ exactly when $\mu$ is carried by $\pm z$. Thm 3.3 is unaffected.

*(b) Fubini step.* "Only countably many $L$ carry $\mu\otimes\mu$-mass … namely the rich ones" needs one more sentence. *Fix:*
insert "For fixed $v\ne\pm z$, the $w$-section of the set of pairs on the line $L(v)=\mathrm{span}(z,v)$ is $L(v)\setminus\{\pm z\}$.
If $L(v)$ is not rich, $\mu|_{L(v)}$ is carried by one pair $\pm q$. If $q=\pm z$, the section is $\mu$-null. If $q\ne\pm z$, then
either $v=\pm q$, and the only charged $w$ are $\pm q$, where the weight $|v\times w|$ vanishes; or $v\in L(q)\setminus\{\pm q\}$,
which is $\mu$-null for each of the countably many atoms $q$. By Fubini, pairs on non-rich lines carry no
$|v\times w|\,\mu\otimes\mu$-mass."

**m3 (Thm 2.2 citations, lines 135–143).** "Statements as recalled, not re-checked" should be replaced with checked references.
- *Inequality and modular equality case.* Greene, *A rank inequality for finite geometric lattices*, J. Combin. Theory 9 (1970)
  357–364: in a finite geometric lattice of rank $n$, $W_{n-1}\ge W_1$, with equality iff the lattice is modular. The inequality
  is also due to Basterfield–Kelly 1968 (Heron's abstract credits both). "Modular ⇒ equality" is Dilworth's.
- *Equality structure in one step.* A. P. Heron, *A property of the hyperplanes of a matroid and an extension of Dilworth's
  theorem*, J. Math. Anal. Appl. 42 (1973) 119–131. A simple matroid has at least as many hyperplanes as elements. Equality holds
  iff it is a disjoint union of connected pieces, each a projective geometry or of rank $\le2$ (checked from the published
  abstract).
- *Real points.* Motzkin, Trans. Amer. Math. Soc. 70 (1951) 451–464, Theorem $T_d$.

*Fix.* Cite Heron for the structure of the equality case. This replaces the chain "modular ⇒ product of connected ⇒ projective
geometry or rank $\le2$ (Birkhoff; Veblen–Young)". Keep Sylvester–Gallai to exclude real projective planes.

**m4 (Thm 2.2, line 129).** "Since a polytope solving (FP) or (P2) equals a dilate or linear image of a projection body, it is a
zonotope" skips a step: a projection body that is a polytope is a zonotope.

*Fix.* "If $P$ is a polytope, $S_P$ is finitely supported, so $\Pi P$ is a zonotope, and so is $\Pi^2P$. Hence $P=T^{-1}\Pi P$
or $P=c^{-1}\Pi^2P$ is a zonotope."

**m5 (Thm 3.3, line 240; Remark line 152).** The de Bruijn–Erdős equality case is "near-pencil **or projective plane**". Over
$\mathbb R$ the projective plane is excluded by Sylvester–Gallai.

*Fix.* Add "(over $\mathbb R$ the other equality case of de Bruijn–Erdős, a finite projective plane, is excluded by
Sylvester–Gallai; cf. Motzkin 1951)" after "near-pencil" in both places.

**m6 (normal form of $T$, lines 352–358).** Two steps are implicit.
- $T^{-1}SO(2)_{e_3}T$ lies in the identity component of $\mathrm{Sym}(K)$, which is $SO(2)_{e_3}$. The closed subgroups of
  $O(3)$ that contain $SO(2)_{e_3}$ and not $SO(3)$ lie in $O(2)\times\{\pm1\}$.
- To pass from $T=\mathrm{diag}(aR,b)$ to $\mathrm{diag}(a,a,b)$ with $a,b>0$, use that $O(2)\times\{\pm1\}\subset\mathrm{Sym}(K)$
  for an origin-symmetric body of revolution. Reflections in planes containing the axis preserve every orbit circle, and
  $\mathrm{diag}(1,1,-1)=(-I)\circ(\text{rotation by }\pi)$.

*Fix.* Add these two sentences, plus: "The preliminary map $D=\mathrm{diag}(\alpha,\alpha,\beta)$ changes $T$ to
$|\det D|D^{-1}TD^{-1}$, which keeps the form $\mathrm{diag}(aR,b)$."

**m7 (§6 table, lines 416–418; `code_A/README.md`).** Two numbers are misreported.
- *Ball sanity check.* "$h\approx\pi$ (error $\le3\cdot10^{-4}$)". Rerun: $h_{\Pi B^3}(e_1)=3.1412676$ and
  $h_{\Pi B^3}(e_3)=3.1422498$, so the error is $6.6\cdot10^{-4}$ at $e_3$. The density check is also off by 21% in the first
  polar cell (7.60 versus $2\pi$).
- *Iteration floor.* "$\max|h-1|$ reaches the discretisation floor $\approx1.2\cdot10^{-4}$" holds for 10 of 13 orbits. At step
  40: mix $t=0.02$ is at $3.9\cdot10^{-4}$, mix $t=0.1$ at $1.65\cdot10^{-4}$, and cylinder$+10^{-3}$ball at $5.5\cdot10^{-3}$. All
  three are still decreasing geometrically.

*Fix.* "error $\le7\cdot10^{-4}$"; and "10 of 13 reach the floor $\approx1.2\cdot10^{-4}$ by step 40; the other three are still
decreasing ($3.9\cdot10^{-4}$, $1.7\cdot10^{-4}$, $5.5\cdot10^{-3}$)". Also mention that the first polar cell is the least
accurate, since the cylinder's Perron vector concentrates there. The eigenvalue is nevertheless corroborated independently (§3).

**m8 (Prop. 4.2, lines 382–383).** "with the top of the spectrum non-isolated (no genuine eigenvector in the limit)" is
speculation. My adjoint iteration (§3) shows $(L^*)^{2n}1/2^n$ converging to a bounded continuous profile, which does not support
it. Note also that $\max_\theta(L^*)^21=2.128>2$, so $r(L)\le\sqrt2$ does not follow from a two-step bound.

*Fix.* Replace with "This suggests $r(L)=\sqrt2$; the nature of the top of the spectrum is not settled [speculation]."

**m9 (Prop. 1.5 novelty, lines 14, 453; NOTE F2′).** "NEW AS FAR AS WE CAN TELL (minor)" overstates a two-line consequence of
Schneider's class reduction and $GL$-invariance. Schneider 2014, pp. 570–571, uses this exact step for minimisers (as quoted by
MSY 2025 §9.2). Saroglou 2015 (Prop. 2.1) and OMS 2021 (Prop. 1.1) work with the same inequality and its equality case.

*Fix.* "KNOWN IN SUBSTANCE (immediate from Schneider's class reduction; explicit statement not found)."

**m10 (§7 citation slip, line 435).** arXiv:2112.03729 is the single-author paper of Ortega-Moreno. The Ortega-Moreno–Schuster
paper (Adv. Math. 392 (2021) 108017) is arXiv:2104.11552.

*Fix.* Correct the identifier.

**m11 (wording, lines 349–350).** "every (P2) solution is a fixed point of the map $K\mapsto\Pi K$ on $P$-level sets" is
imprecise. A (P2) solution $K$ satisfies $P(\Pi K)=P(K)$, and $\Pi$ maps $K$ to a 2-periodic point modulo homotheties.

*Fix.* "every (P2) solution is an equality case of the class reduction, i.e. a 2-periodic point of $\Pi$ modulo homotheties."

## 3. Numerics (single thread, `nice -n 10`; files in `code_hostile_A/`)

The constructor's JSON files were not overwritten: reruns ran from copies in `/tmp`, and only stdout was kept.

| file | what | result |
|---|---|---|
| `rerun_zonotope_checks.out` | rerun of `code_A/zonotope_checks.py` | prism rel. err. $4.46\cdot10^{-16}$; direction counts $[3,3,3]$, $[4,4,4]$, $[4,6,7]$, $[5,10,20]$, $[5,6,7]$, as reported |
| `rerun_test_rev.out` | rerun of `code_A/test_rev.py` | $h_{\Pi B^3}=(3.1412676,\ 3.1422498)$; cylinder step $(1,\pi/2,0)$ with $(a,b)=(4,\pi)$ exactly |
| `zonotope_audit.py/.out` | independent exact zonotope code: $\lvert Z\rvert=8\sum\lvert\det\rvert$, generators $4a_i\times a_j$ of $\Pi Z$ | $P(TZ)=P(Z)$; $P(\Pi Z)<P(Z)$ for non-prisms (7.954, 7.986, 7.965 versus 8) and equality for prisms/cube; $\Pi^2Z=cZ$, $c=\lvert\Pi Z\rvert/\lvert Z\rvert$ (rel. err. $4\cdot10^{-16}$); points/planes: 5/10, 4/6, 4/4, 3/3, 5/6, 7/21, near-pencil 6/6, two collinear triples 6/11 |
| `cyl_linear_rerun.py/.out` | constructor's discretised $L$ (read-only import), azimuthal sensitivity | Perron $N=60$: 1.417313/1.417340/1.417355 ($N_\varphi=256/1024/4096$); $N=120$: 1.415867/1.415847; column sums at the end cells $\approx\pi/2$, $4/\pi$ |
| `adjoint_L.py/.out` | independent discretisation of $L^*$ on 2001 points of $[0,\pi/2]$ | $L^*1(0)=\pi/2$, $L^*1(\pi/2)=4/\pi$, monotone; $(L^*)^{2n}1=2^n$ at both ends; $\max(L^*)^21=2.1283$ at $\theta=\pi/4$; two-step ratios 1.42152, 1.41794, 1.41625 ($n=20,30,40$), Aitken $\approx1.4147$; normalised profile $\max f_{2n}/2^n$: 1.217, 1.308, 1.354, 1.379 (increments halving) |
| `rev_iterate_summary.out` | summary of `code_A/rev_iterate.json` | see m7; the near-cylinder orbit keeps singular fraction $0.97$ at step 10 and leaves the cylinder by steps 22–28 |

Conclusion: the reported numbers are reproduced except for the two items in m7. The value $r(L)\approx\sqrt2$ is corroborated by
an independent method (adjoint iteration, no binning of directions).

## 4. Novelty

**Searches done.**
- arXiv full text or abstracts: Saroglou 2015 (arXiv:1409.4347; Adv. Appl. Math. 67 (2015)); Saroglou–Zvavitch (arXiv:1511.03381);
  Ivaki; Ortega-Moreno–Schuster (arXiv:2104.11552); Mielke-Sulz (arXiv:2609.13517); Milman–Shabelman–Yehudayoff (arXiv:2408.08171;
  Invent. Math. 241 (2025)). MSY §9.2 confirms the Schneider observation and the Weil citation.
- Bourgain–Lindenstrauss 1988 (full text).
- Weil 1971: reference list from the publisher page; text paywalled.
- Gardner's *Geometric Tomography* update V3.0 (Problem 4.4: local results only).
- arXiv API searches, all fields:
  - "projection body" with each of matroid, "geometric lattice", "Sylvester-Gallai", zonotope+Weil, zonoid+atom: 0 hits;
  - "projection body operator"+"fixed point": 0 hits;
  - "projection body(ies)"+"body (bodies) of revolution" and "second projection body": only Saroglou 2015;
  - Petty+"class reduction": only OMS 2021.
- What those two hits contain:
  - Saroglou 2015 treats bodies of revolution only through a lower bound for $P$ (its Thm 1.8) and a formula for
    $h_{\Pi^2K}$ at the axis (its Lemma 5.4).
  - Its Thm 1.2 ($\Pi^2K\subseteq8V(K)K$ for zonoids in $\mathbb R^3$, with equality iff symmetric cylinder) is an extremal
    statement; there is no classification of (P2).
  - OMS 2021 Prop. 1.1 is the class-reduction inequality (Schneider, Lutwak), not the implication (FP) ⇒ (P2).
- Journal references checked against DOI metadata.
- Lutwak's survey not accessed (cited via Ivaki as an open-problem source).

| item | verdict |
|---|---|
| Prop. 1.1–Cor. 1.4 (products, prism constant 4) | KNOWN IN SUBSTANCE (Weil bodies / symmetric cylinders, Saroglou 2015; elementary) |
| Prop. 1.5 (FP) ⇒ (P2) | KNOWN IN SUBSTANCE (Schneider's class reduction; explicit statement not found) |
| Thm 2.2 result | KNOWN (Weil 1971) |
| Thm 2.2 proof | KNOWN IN SUBSTANCE (Weil's facet count + projective incidences; matroid language only) — downgrade from NEW |
| Lemmas 3.1–3.2 (atoms, rich lines, line parts of $\Pi Z(\mu)$ in $\mathbb R^3$) | NEW AS FAR AS WE CAN TELL (elementary tools) |
| Thm 3.3 trichotomy | NEW AS FAR AS WE CAN TELL |
| Thm 3.5, Cor. 3.6 | NEW AS FAR AS WE CAN TELL |
| Thm 4.1 (bodies of revolution: cylinder or strictly convex) | NEW AS FAR AS WE CAN TELL |
| Prop. 4.2 (cylinder linearisation, $r(L)\in[\sqrt2,\pi/2]$) | NEW AS FAR AS WE CAN TELL (minor) |
| §5 cube | formal computation; not a result |

## 5. What was checked line by line (for the record)

- **§1.**
  - $S_{K_1\times K_2}$ decomposition and Cauchy; $\Pi C=2RC$ for planar $C$.
  - Prism: lateral faces of height $2h$ give $4h$.
  - $\Pi(TK)=|\det T|T^{-t}\Pi K$ and $|\Pi(TL)|=|\det T|^{d-1}|\Pi L|$.
  - $V(\Pi K[d-1],\Pi K)=V(K[d-1],\Pi^2K)$ and Minkowski's inequality with equality iff homothetic.
  - Origin symmetry of both sides removes the translation; $c=|\Pi K|/|K|$ from Prop. 1.3(i); $T^{-t}T$ maps $K$ to a dilate.
- **§2.**
  - Lemma 2.1: grouping of the $(d-1)$-subsets by spanned hyperplane; weights positive.
  - (b)⇒(c): $|\mathcal H(\mathcal B)|=N$ from the uniqueness of generating measures; the two-step inequality; modularity;
    Sylvester–Gallai excludes rank-3 projective pieces; direct sums of vector matroids give a direct sum of spans.
  - (c)⇒(a): Prop. 1.3. (a)⇒(b): Prop. 1.5.
- **§3.**
  - Lemma 3.1: (1) via planar (Z4); (2) via the $(v,w)$ split with factor $4m_z$, checked on prisms against Cor. 1.2; (3), (4) via
    Fubini.
  - Lemma 3.2: $T\star$ preserves atoms, lines and the diffuse part.
  - Thm 3.3, all cases:
    - $\mu_d=0$ with $|\mathcal L_c|\le1$: atoms on $\ell_0$ give no line part, one atom off $\ell_0$ gives the prism;
    - $\mu_d\ne0$: $\mathcal L_c(\nu)=\{z^\perp\}$ and $\mathcal R=\mathcal L_c$; near-pencil or $[\mathrm{col}_n]$ via the
      incidence-preserving bijection.
  - Thm 3.5 (i)–(iv): structure of $\Pi K$, $\Pi^2K$; matching of line parts; evaluation at $e_3$ via (Z6); direct computation
    of $h_W$ on $E$; cancellation. Each case ends in $(\Pi Z)|E=\{0\}$, which contradicts full-dimensionality.
- **§4.**
  - Rotation invariance forces atoms at $\pm e_3$ and $\mathcal L_c\subset\{E\}$.
  - Disc radius $2B/\pi$; cylinder $(A,B)=(1,\pi/2)$.
  - Thm 4.1 case split.
  - Normalizer of $SO(2)$ in $GL(3)$ is $\{\mathrm{diag}(aR,b)\}$.
  - $L^*1$ formula from $|T_0^{-1}(v\times w)|$ with $T_0=\mathrm{diag}(4,4,\pi)$.
  - The pole↔equator 2-cycle gives $(L^*)^{2n}1(0)=2^n$.
