STATUS: FINAL (2026-12-09 12:10 UTC). Verdict VALID WITH FIXES. No fatal error. One serious issue (S1): the methodological
conclusion of §6.2 and §0.1, that no "one matched witness per scale" statement can prove (Q*₂), is not supported by Theorems 1–2 and
must be rewritten (replacement text in S1). All theorems (Lemmas 1.1–1.3, Theorems 1–4, B2-8, B2-9) hold. They need ten minor
wording or citation fixes (M1–M10). Five numerical statements in §7 are inaccurate (N1–N5); no proof uses them.

# N223 lattice-lebesgue — hostile audit B2 of `constructor_B2.md` and `code_B2/`

Curated by Paata Ivanisvili

Role: hostile auditor B2.
Audited text: `constructor_B2.md`, "Version 2 (2026-12-09)", 415 lines (md5 8b905ae21708aeee43ff1fb610d44f9f), and `code_B2/`
(`mlb_pieces.py`, `mlb_theta.py` and their outputs).
Reference: `paper/lattice-lebesgue/main.tex` (version 2): `prob:MLB`, `thm:A0`, `thm:A`, `thm:B`, `lem:Q`, `lem:W`, `lem:levels`,
`lem:coset`, `lem:free`, `prop:yudin`, `lem:yudin-step`, `thm:fat`, `cor:protrusions`, `cor:classes`.
Audit code: `code_hostile_B2/` (§7). All runs were made under `nice -n 10`, on at most 2 threads, each with `timeout 600`.

## 0. Verdicts

| id | claim | verdict | issues |
|---|---|---|---|
| B2-1 | Lemmas 1.1–1.3 (L² control, functions of one variable, axis lemma) | VALID | M4 (cosmetic) |
| B2-2 | Theorem 1: Λ-doubly Lipschitz sets have $O_{c,K,\Lambda}(\log N)$ good pairs; ML-B fails for the diamond | VALID WITH FIXES | M1, M2 |
| B2-3 | Theorem 2: random smooth-profile halos; probability ≥ 0.4; ML-B fails; $\|R\|\ge\sigma_\phi N/4$ | VALID WITH FIXES | M3 |
| B2-4 | Theorem 2 in $N^{O(1)}$ frames | sketch, as tagged; plausible | — |
| B2-5 | Theorem 3: (Q*₂) for unions of $m$ convex sets, $C_0^2/(1728\cdot9^m)$, $N\ge(1344m\sqrt C)^{4\cdot3^{m+1}}$ | VALID WITH FIXES | M5, M6, M7 |
| B2-6 | absolute constant for unions of convex sets | conjecture, as tagged | — |
| B2-7 | Theorem 4: rectilinear sets, $0.00218(\log_2N-3-(m-1)(2\log_2m+35.3))_+^2$; ML-B with $\theta=0$, $K=4$ | VALID WITH FIXES | M8, M9 |
| B2-8 | robust version of Theorem 4 | VALID WITH FIXES | M10 |
| B2-9 | thin frame on one side | VALID (elementary) | — |
| B2-10 | restricted versions of ML-B | (a) VALID; (b) sketch, as tagged; the conclusion drawn from them in §6.2 and §0.1 is INVALID | **S1** |
| B2-11 | extension of Theorem 3 to $n\ge3$ | failed, as tagged; agree | — |
| B2-12 | θ = 0 numerics | VALID WITH FIXES | N1–N5 |
| B2-13 | openness re-check | confirmed (§6) | — |
| B2-14 | numerics over all frequency centres | VALID (reproduced exactly) | — |

The reading of ML-B is correct throughout. In `prob:MLB` the pairs satisfy $8\le2^a,2^b\le N$, so they are exactly the admissible
pairs of the file. The frequency centres $\theta_{a,b}$ are arbitrary, and (ii) is a pointwise covering condition with multiplicity $K$.
Theorem 1 allows every $\theta$: the axis lemma does not depend on $\theta$. It uses (ii) only on the two coordinate axes, which is
weaker than (ii). Its count $n_s[\dots]=O(\log N)$ is explicit and defeats $c\ln^2N$ once
$\ln N>\frac1{c\ln2}[2\lceil\log_2(117.4/c^2)\rceil-1+2K(\frac{44}{3c}+2)]$. The diamond satisfies $Q_N\subset R^\diamond_N\subset[-N,2N]^2$,
so $C=2$ is correct. Theorem 2 likewise allows every $\theta$; only the at most $K$ boxes that contain $0$ are exempt.

## 1. Fatal issues

None.

## 2. Serious issue

**S1. The conclusion "no one-matched-witness-per-scale statement can prove (Q*₂)" is unsupported.**
Location: §6.2, last two sentences (lines 295–296); §0.1, lines 32–35 ("in any frame"; "(B) certificates that are not one matched
piece per scale"); §6.1, lines 290–291 ("matched pieces do not see random fine structure, in any frame"); ledger B2-10.

Why it does not follow:

1. For (Q*₂) one only needs certificates for sets with $\|R\|\le A\ln^2N$ (for some $A\ge c(C)$), since other sets satisfy the bound
   trivially. The halo of Theorem 2 has $\|R\|\ge\sigma_\phi N/4$, so it says nothing about ML-B restricted to sets of small norm.
2. Theorem A0 holds in frames chosen depending on $R$. For $U\in\mathrm{GL}_2(\mathbb Z)$ the piece of $UR$ equals
   $\int_{U^{\mathsf T}(\theta+D)}|\sum_{m\in R}w(Um-v)e(m\cdot s)|\,ds$. Its window is the Fourier transform of $(U^{\mathsf T})_*\mu_{a,b}$, so the
   proof of `thm:A` bounds it by $\int_{U^{\mathsf T}(\theta+E)}|F_R|$. Hence (Q*₂) follows from ML-B with frames $U_{a,b}$ that depend on $R$ (and on
   the pair), provided the sets $U_{a,b}^{\mathsf T}(\theta_{a,b}+E_{a,b})$ cover $\mathbb T^2$ at most $K$ times.
3. The diamond satisfies ML-B in a single frame. Take $U=\begin{pmatrix}1&0\\1&1\end{pmatrix}$, which maps the edge direction $(1,-1)$ to $e_1$
   and $(1,1)$ to $(1,2)$. The two acute vertices then become wedges $\{x\ge0,\ 0\le y\le2x\}$. In wide windows ($L_1\ge\Gamma'L_2$) such a wedge
   is a quadrant up to weighted density $O(L_2/L_1)$, so `thm:A` and `lem:Q` give $\asymp\ln^2N$ good pairs with $\theta=0$, $K=4$. The
   constructor's own Remark 2 of §2 makes the same point through the index-2 sublattice.

So neither counterexample refutes "ML-B for $\|R\|\le A\ln^2N$, in frames adapted to $R$", and that statement would still imply (Q*₂).

What is true, and slightly stronger than B2-10(a), follows from Theorem 1 applied in each frame. Fix any finite set
$F\subset\mathrm{GL}_2(\mathbb Z)$ independent of $N$. ML-B in the frames of $F$ fails even for sets with $\|R\|\le A\ln^2N$. Take
$R_N=\mathbb Z^2\cap P_N$, where $P_N$ is the square of side $N(\cos\alpha+\sin\alpha)+2$ centred at the centre of $Q_N$ and rotated by an angle
$\alpha\in(0,\pi/4)$ with $\tan\alpha\notin\mathbb Q$. Then:

- $Q_N\subset R_N\subset[-N,2N]^2$, and $\|R_N\|\asymp\ln^2N$ (Yudin below, the polygon upper bound $C\,s\ln^2N$ above).
- For each $U\in F$, $U(R_N)=\mathbb Z^2\cap U(P_N)$ is a parallelogram whose edge directions $Ur_\alpha$, $Ur_\alpha^\perp$ are not axis-parallel,
  because $U^{-1}e_i$ are rational directions. So $U(R_N)$ is $\Lambda_U$-doubly Lipschitz with $\Lambda_U$ independent of $N$.
- Theorem 1 needs no containment hypothesis, and a covering condition in the original torus restricts to a covering condition in each
  frame, since $U^{\mathsf T}$ is a bijection of $\mathbb T^2$. So there are $O_{F,\alpha,c,K}(\log N)$ good pairs in total.

Only frames that depend on $R$ or $N$ (or on the scale) remain open for this route.

Concrete fix:

- In §6.2, replace "So no 'one matched witness per scale' statement … (compare `prop:F`)" by:

  > "Theorems 1 and 2 refute ML-B as stated (standard frame, no restriction on $\|R\|$). Theorem 1, applied frame by frame, also refutes
  > it in any fixed finite set of $\mathrm{GL}_2(\mathbb Z)$ frames for sets with $\|R\|\le A\ln^2N$ (an irrationally rotated square).
  > Theorem 2 refutes it in boundedly many frames [sketch], but only for sets of norm $\asymp N$. Not refuted, and still sufficient for
  > (Q*₂) via Theorem A0 in $R$-dependent frames (overlap measured after the change of frame): ML-B restricted to $\|R\|\le A\ln^2N$ with
  > frames chosen depending on $R$."
- In §0.1, lines 34–35, replace "(B) certificates that are not one matched piece per scale" by "(B) a restriction to sets of small norm".
- In line 32 and lines 290–291, replace "in any frame" by "in $N^{O(1)}$ frames [sketch], for sets of norm $\asymp N$".
- In B2-10, add this conclusion as a separate item tagged [sketch], keeping (a)–(c).

## 3. Minor issues (mathematics)

**M1 (Theorem 1, lines 99–100, "Consequently ML-B fails").** Theorem 1 is stated for one centre per admissible pair. ML-B supplies
centres only for its own $\ge c\ln^2N$ pairs. Fix: add "extend to the remaining admissible pairs by $\theta_{a,b}=0$. Since
$0\notin S'_a$, the box $E_{a,b}$ meets neither axis, and the hypothesis of Theorem 1 still holds." Alternatively, state Theorem 1 for an
arbitrary subset of pairs; the proof is unchanged.

**M2 (Remark 1 of §2, lines 115–117, a.e. reading).** The boxes containing $\{0\}\times I$ contain either $[0,\epsilon)\times I$ or
$(-\epsilon,0]\times I$. The two families must be counted separately, so the bound per $b$ becomes $2K(\frac{44}{3c}+2)$. Fix: replace
"the same count works" by "the same count works with $K$ replaced by $2K$".

**M3 (Theorem 2, Count, line 175).** "By (ii) at most $K$ pairs have $0\in\theta_{a,b}+E_{a,b}$" uses (ii) at the single point $0$, which
is correct for ML-B as stated. Under an a.e. reading this becomes $4K$: the components of $\theta_1+S'_a$ are of the form $[\alpha,\beta)$ or
$(\alpha,\beta]$, so each box containing $0$ contains one of the four quadrant neighbourhoods of $0$. Fix: add this sentence. The conclusion
is unchanged.

**M4 (Lemma 1.3, proof, line 74).** "$\Pi\le\int P_{L_1}\cdot\int|\psi|$" is an equality, since $G_f$ factorizes. Cosmetic.

**M5 (Lemma 4.1, lines 195–203).** The proof gives $2\sqrt{wD}+1$ (with $Q=\sqrt{D/w}\ge1$). The stated $3\sqrt{wD}+1$ is correct but loose.
Cosmetic; the constant 5.05 in Theorem 3 could become 3.37.

**M6 (Theorem 3, proof, line 223).** "In the plane the inradius is at least a third of the minimal width" is true, but needs a citation:
Steinhagen's inequality, planar case $w\le3r$, with equality for the equilateral triangle.

**M7 (Theorem 3, Remark 1, lines 229–236, novelty).**

- For a fixed configuration, the result follows directly from the paper's `thm:fat` together with `cor:protrusions`(ii), with the better
  constant $C_0^2/48$. The full-dimensional pieces form a set $W_0$ that satisfies (H) with $\gamma=1$ at an extreme point in any lattice
  direction, because the extreme point lies in one convex body. The degenerate pieces lie on at most $m$ lines. A "uniform form of
  `thm:slab`" is not needed.
- Fixed unions of non-overlapping convex polygons with integer vertices are classical: Travaglini 1993, Theorem 1, attributed there to
  Podkorytov. The paper cites it after `cor:classes`; Nazarov–Podkorytov 1995 recall the bound for all closed polygons.

Fix: state that the novelty of Theorems 3 and 4 is only the uniformity: pieces and cuts may depend on $N$ arbitrarily, Theorem 4 has an
absolute constant and needs no upper containment. Cite the items above (see §6).

**M8 (Theorem 4, proof, line 273, "By `thm:B`").** The statement of `thm:B` compares $R$ with a quadrant $S(v,\sigma)$ or its complement,
with vertex at the window centre $v$. Here $S(v,\sigma)=\{\sigma_i(k_i-v_i)\ge0\}$ is closed at $v$. Of the ten $2\times2$ patterns with
$\Delta_{IJ}\ne0$, only $S(v,(+,+))$ and its complement are literally covered. Two are checkerboards ($\Delta_{IJ}=\pm2$), which are
neither. Six are quadrants or co-quadrants with vertex $v-(1,0)$, $v-(0,1)$ or $v-(1,1)$ instead of $v$. The proof is nevertheless
complete: it decomposes $S$ into a constant, two half-planes and
$\Delta_{IJ}1_{S(v,(+,+))}$, then applies Lemma 1.1 and `thm:A` with $\theta=0$, $K=4$. Numerically the checkerboard corner gives
$T=0.1012=2\times0.0506$ (`pieces_check_N64.txt`). Fix: "By Lemma 1.1, `lem:Q` and `thm:A` (as in the proof of `thm:B`)".

**M9 (Theorem 4, lines 250–251, "ML-B holds for this class with $\theta=0$, $K=4$ and $c$ absolute").** ML-B quantifies over all $N$. The
count $\ge c\ln^2N$ with absolute $c$ holds only for $N\ge N_0(m)$, e.g. when $(m-1)(2\log_2m+35.3)\le\frac12\log_2N-3$. Fix: say "for
$N\ge N_0(m)$" (or "with $c=c(m)$ for all $N$").

**M10 (B2-8, §5 Remark 2, lines 280–282).** With $\epsilon'=3.5\cdot10^{-6}/m$ each gap excludes $2\log_2m+37.25$ values of $a$, not
$35.3$. The extra lines cost $\log_2(1.5\cdot10^5m')+1$ further scales. The constant stays $\frac14(0.0174-\sqrt{7.34\cdot10^{-5}})>0.00218$.
Fix: state the resulting bound,
$0.00218\,(\log_2N-3-(m-1)(2\log_2m+37.3)-\log_2(1.5\cdot10^5m')-1)_+^2$.

## 4. Minor issues (numerics, `code_B2/`)

None of these affects a proof.

**N1 (§7.1, lines 321–322).** "$n=4$ and $n=8$ differ by at most … $0.0028$ off [the diagonal]" is false in the constructor's own files
(`pieces_N128_n4.txt` vs `pieces_N128.txt`, diamond $N=128$):

- $(5,6)$: $0.1107$ vs $0.1060$ (difference $0.0047$);
- $(4,6)$: $0.0337$ vs $0.0300$ (difference $0.0037$).

Fix: "$0.0047$ off it, all at the largest scale $b=\log_2N-1$".

**N2 (method, lines 314–316; `mlb_pieces.py` line 69, $P=4\cdot$side).** The periodized window makes the largest-scale entries
($b=\log_2N-1$) inaccurate by up to 13%, in both directions. At $L=N/2$, $P=8N$ the aliasing term is $0.043$, $0.076$, $0.095$ at
$|k-v|=2L,3L,4L$, against $\hat\beta=0.81,0.62,0.41$ (`direct_check.txt`). Exact windows (`pieces_check.py`, Gauss–Legendre, linear FFT
convolution) give:

| set, $N$, pair | `code_B2` | exact window |
|---|---|---|
| octagon, 64, (5,5) | 0.1357 | 0.1215 |
| diamond, 64, (5,5) | 0.4162 | 0.3953 |
| diamond, 128, (5,6) | 0.1060 | 0.1109 |
| diamond, 256, (3,7) | 0.0076 | 0.0067 |

All other compared entries of the main tables agree within 3%. Fix: use exact windows ($1_R$ has finite support, as in `mlb_theta.py`) or $P\ge32L$, or
flag the last column as ±15%.

**N3 (§0.5 line 46, §7.1 lines 344–345, B2-12).** With exact windows the last two entries of the diamond row $a=3$ are $0.0135$
($(3,6)$, $N=256$) and $0.0067$ ($(3,7)$, $N=256$). At $N=128$ the first two are $0.1009$ and $0.0292$; there the $n=4$ values $0.0971$,
$0.0288$ are 1–4% low. The successive ratios become $\approx3.4,2.2,2.0$, closer to $L_1/L_2$. Fix: replace $0.0076$ by $0.0067$ and the
ratio $1.8$ by $2.0$.

**N4 (§7.1 line 347, B2-12, "halo $\approx(2\text{–}2.5)/\sqrt{L_1L_2}$").** At small and middle scales the constructor's own values give
$\sqrt{L_1L_2}\cdot\max_vT$ between $1.22$ and $2.47$. Examples: $(5,5)$ at $N=128$: $1.22$; $(5,5)$ and $(6,6)$ at $N=256$: $1.32$, $1.39$;
$(3,6)$ at $N=128$: $1.26$. Fix: "$(1.2\text{–}2.5)$".

**N5 (§7.1, lines 349–350).** "the pairs with $L_1L_2\ge2^{10}$ and $\max L_i\le N/4$ are already below the square's level" is false at
$N=256$: the halo has $(6,4)$: $0.0597$ and $(4,6)$: $0.0571$ (`pieces_N256.txt`). The square is $\approx0.052$ at such pairs ($0.0523$ at
$(4,5)$, $N=128$; the square was not run at $N=256$). Fix: add "except $(4,6),(6,4)$ at $N=256$", or require $L_1L_2\ge2^{11}$.

The tables in §7.1 and §7.2 match the output files. Symmetry of the matrices, the $\pm0.0002$ agreement between $N=128$ and $N=256$ for
$b\le\log_2N-2$, and the $(5,6)\leftrightarrow(6,7)$ match ($0.1109$ exact at $N=128$) are confirmed.

## 5. What was checked and holds

- **Lemma 1.2.**
  - Poisson summation gives $\sum_j\hat\beta(j/L)=8L$, and the Abel summation is correct.
  - $\mathrm{TV}(\hat\beta)=2.389\le8/3$ (mpmath).
  - Numerically, over 300 random cases (including half-infinite and long intervals): $\max|\psi|\,\|t\|=0.486\le11/6$ and
    $\max|\psi|/(8L)=0.994\le1$.
- **Lemma 1.3.**
  - The inclusion $(\theta+D)-\operatorname{supp}\mu\subset\theta+E$ holds: $S_a-[-\frac1{8L},\frac1{8L}]\subset S'_a$.
  - Random test: 2292 nontrivial cases, no violation.
  - The largest observed $\Pi L_2\cdot$(distance of the nearer component's far end) is $0.447$, within the allowed $11/6+\Pi/2$.
- **Theorem 1.**
  - The column bound $2\Lambda|j|+2$ holds, including empty columns and empty $J$.
  - $\delta\le(28\Lambda+1.34)L_1/L_2$ follows from Lemma W(a),(d); numerically the worst ratio is $0.598$ over 800 random $(N,a,b,v)$.
  - The covering count $4K\rho_bL_2=K(\frac{44}{3c}+2)$ per $b$ and the count of remaining pairs are correct.
- **Theorem 2.** Every constant was recomputed (`constants_check.txt`): $28.444$, $22.39$, $103.76$, $6.485=64/\pi^2$, the Hoeffding
  exponent $1.00035$, $26.135$, $2745.8$, $4\sqrt\pi=7.09$, $4e^{-4}=0.073$, and $4\mathcal N/N^6=0.61$ at $N=2^{12}$. The following
  steps are correct: Bernstein's inequality for the frequency-shifted sum, the grid factor 2, the union bound, the fourth moment
  $3\sigma^4+\sigma^2$, Hölder, Talagrand's inequality for the convex 1-Lipschitz map, the probability $0.42$, and the count.
- **Theorem 3.**
  - Pigeonhole over $J_j$; thin/fat with $w_i\ge N^{1-\delta}$; Lemma 4.1 with $D=2\sqrt2CN$; $q=p+1$ and `lem:free` (needs $q>p$);
    `lem:coset`.
  - Lemma 4.2 against `lem:yudin-step`: $n=2$, $a_2=C_0^2/12$, $b_2=64$. The identity $A_m=\mathbb Z\cap K_m$ is used only in
    $\|A_m\|\ge\phi_1(\rho i/(2D'))$, which holds for supersets by `eq:mps-sets`. `lem:levels` needs only $k_1\ge u$.
  - Constants $5.05$, $7m\sqrt C$, $21$, $1344$, $1728$, and the $N_0$ hypothesis checked for $m=1,2,3,5$, $C=1,4$.
  - Yudin's theorem is used only through the paper's self-contained `lem:yudin-step` (`prop:yudin` cites Yudin and DEKL (1.10)), within
    its hypotheses.
- **Theorem 4.**
  - Bad scales $2\log_2(1/\epsilon')=2\log_2m+34.25$, plus one for the integer count.
  - Clusters and the coarse grid: unbounded cells are empty because $R$ is finite, which also forces $|X|,|Y|\ge2$.
  - Existence of $\Delta_{IJ}\ne0$ by two-dimensional telescoping.
  - At $\theta=0$ the constant and half-plane terms vanish on $D_{a,b}$.
  - The error set, $\delta<7.47\cdot10^{-5}$, $\sqrt\delta<0.00865$, $\Pi\ge0.00875$, and the bounds $>0.00218$, $0.00454$, $0.00113$.
  - `thm:A` with $\theta=0$, $K=4$ ($S'_a$ meets only $S'_{a\pm1}$). With $c=0.00875$, `thm:A0` also applies (giving $c^2/K$); the
    linear form of `thm:A` used in the proof is stronger.
- **B2-8.** $3.733\cdot10^{-5}$, $7.34\cdot10^{-5}$, $16/(3\cdot1.5\cdot10^5)=3.56\cdot10^{-5}$.
- **B2-9.** `lem:levels` with $\mu=-w$ and `eq:mps-sets`; the sum $\ge\ln\frac{N+w+1}{w+1}$.

## 6. Literature, novelty, openness

- **Fixed configurations are known.**
  - Travaglini (Colloq. Math. 65, 1993), Theorem 1, attributed to Podkorytov: for every finite union $P$ of non-overlapping convex
    polyhedra with integer vertices and $0\in\operatorname{int}P$, $c_1\log^nN\le\|D_{NP}\|_1\le c_2\log^nN$.
  - Nazarov–Podkorytov 1995 recall the bound for all closed bounded polygons; Belinsky 1977 covers convex polyhedra; Yudin covers convex
    sets.
  - For dilates of a fixed union of convex sets, or of a fixed rectilinear polygon, the bound also follows from the paper's
    `thm:fat`/`cor:classes`(c) and `cor:protrusions`(ii) (M7).
- **Two-sided uniform results.** Kolomoitsev–Lomako (TAMS 2018) give a uniform lower bound only for convex polyhedra between boxes,
  one-sided ($P\subset\mathbb R^d_+$, their Theorem 4.2). Kolomoitsev–Liflyand (PAMS 2020) treat simplices. I found no uniform two-sided
  statement for unions of $N$-dependent convex pieces or for rectilinear sets with $N$-dependent cuts. Theorems 3 and 4 are new in this
  uniformity, as far as I can tell.
- **Ash–De Carli.** Ash–De Carli (TAMS 2009, §1.3) state without proof that for $p=1$ "the expected lower bound $\gamma\log^m(1+N)$ is
  valid" for every bounded set with nonempty interior. As in the earlier audits, this is an unsupported assertion, not a result. The file
  should mention it next to the novelty claim.
- **ML-B.** The negative answer is new; ML-B is the paper's own problem.
- **Openness (searches 2026-12-09).** Searches for Lebesgue constants of unions of polygons, rectilinear and non-convex sets, Nazarov's
  conjecture, and December 2026 preprints found nothing after 2026-12-06 on Conjecture C, (Q*₂) or ML-B. arXiv:2612.03970 exists ("A Proof
  of the Inverse and Strong Littlewood Conjectures", 2026-12-02); it is one-dimensional, as the file says.

## 7. Independent numerics and scratch code (`code_hostile_B2/`)

| file | content | output |
|---|---|---|
| `constants_check.py` | every displayed constant of Lemmas 1.2, W, Theorems 1–4, B2-8 (mpmath / floats) | `constants_check.txt`, all pass |
| `pieces_check.py` | θ = 0 pieces for all centres $v\in[-N,2N]^2$: exact windows on $\lvert j\rvert\le J$, linear zero-padded FFT convolution, Gauss–Legendre in $S_a,S_b$; sets square, diamond, octagon, checkerboard corner | `pieces_check_N64.txt`, `pieces_check_N128_256.txt` |
| `direct_check.py` | brute-force pieces at single centres, exact vs periodized window; aliasing term | `direct_check.txt` |
| `lemma_checks.py` | random tests of Lemma 1.2, Lemma 1.3 and Theorem 1's δ bound | `lemma_checks.txt` |
| `theta_check.py` | pieces over all θ on the $P$-grid (exact DFT, FFT correlation), axis-avoiding maximum $A$ | `theta_check.txt` |

The independent θ-search reproduces the axis-avoiding maxima of §7.2 to four decimals at the constructor's maximizing centres
($N=64$; square, diamond, octagon):

- $(3,5)$: $0.1506$, $0.1836$, $0.2008$;
- $(3,6)$: $0.1458$, $0.0883$, $0.1677$.

It uses the same discretization (Riemann sums on the same grid), so it confirms the implementation; the constructor's $P$-doubling check
covers the discretization error. Away from the largest scale, the exact-window θ = 0 values agree with the main tables of `code_B2`
within 3% (square, diamond, octagon at $N=64$; diamond at $N=128,256$).
