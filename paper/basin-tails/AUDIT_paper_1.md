# Paper audit 1 — `paper/basin-tails/main.tex` (13 pp.)

## Verdict: PASS WITH MINOR REVISIONS

The mathematics is correct. Both theorems are proved as stated, and the paper agrees with the verified record in `targets/basin-tails/AUDIT.md`. Every numerical constant I re-derived holds. The NSV statements and the question are quoted verbatim, and the numbering is correct. Nothing is overclaimed, and the order of decay is clearly stated as open. The paper compiles cleanly, and every program in `code/` reproduces its shipped output exactly. Two one-line corrections are required; both concern secondary statements, not the theorems.

### Required revisions

1. **l.122 (§1.3, paragraph "The gap").** The paper says "Monte Carlo data from [Iva] suggest that $\log\P(N_0=n)\approx-0.9n^2$ for $3\le n\le6$". As written this is false. The data are $-0.71,-2.34,-5.82,-10.96$, whereas $-0.9n^2=-8.1,-14.4,-22.5,-32.4$. Only the second differences (about $-1.8$) match. Replace the claim with "$\log\P(N_0=n)=-0.9n^2+O(n)$ for $3\le n\le6$ (second differences about $-1.8$)", as at l.507.
2. **l.367 (Remark 3.8(i)).** The paper says "although some of them must have diameter at least $\frac12\sqrt N$ (Remark 5.3(ii))", where "them" means $B(o)$ and the $B(b_k)$. Remark 5.3(ii) does not support this. It only produces a long basin among *all* basins whose closures meet $\bar D(0,\rho)$, and that basin need not be $B(o)$ or a $B(b_k)$.
   - The claim itself is true. Apply the proof of Lemma 5.1 to the $N+1$ pairwise disjoint basins $B(o),B(b_0),\dots,B(b_{N-1})$. Each $\overline{B(b_k)}$ meets $\overline{B(o)}$, at $s_k$. The argument then gives one of them diameter $\ge\frac12\sqrt{N+1}$.
   - Fix: replace "(Remark 5.3(ii))" by "(apply the proof of Lemma 5.1 to the $N+1$ basins $B(o),B(b_0),\dots,B(b_{N-1})$)", or state Remark 5.3(ii) in this sharper form.

### Optional (not required for PASS)

3. **l.507.** $\log(1.7\cdot10^{-5})=-10.98$, not $-10.96$. The value $-10.96$ is presumably the logarithm of the unrounded estimate, and the companion (§11, l.873) prints the same pair. Either print $-10.98$ or give the unrounded estimate. The second differences and conclusions are unaffected.
4. **l.118.** The paper says forcing the GEF into such a neighbourhood "costs $\exp(-\frac12N^2\log N-O(N^2))$ (Lemma 4.1)". Lemma 4.1 proves only a lower bound for the probability. Suggest "has probability at least $\exp(-\frac12N^2\log N-4N^2)$ (Lemma 4.1)". The matching upper bound, to leading order, comes from [Kri06] (Remark 4.3).
5. **l.49 vs l.107, l.511.** The abstract's "$-C$" is an additive constant, while (1.2) and §7 use "$-\log C$" with $C$ from Theorem 2. Using one form throughout would avoid confusion.
6. **l.69.** The omitted NSV passage (NSV `section12.tex`, l.52–68) also contains "Clearly, $N_z$ equals the number of saddle points of the potential $U$ connected with the sink $a_z$ by gradient curves", whose precise form is Lemma 2.1. "Concerns the mean of $N_z$" is accurate, but mentioning that sentence would help the reader.
7. **l.173 (outer probability).** One could add that the proof of NSV Theorem 1.4 (NSV §6) bounds the event by inclusion in explicitly defined measurable events ($\Omega_j$, $\Omega_*$). That is what justifies reading (LC) for $\P^*$.
8. **§7, (M1), l.522.** One could cite A. Haimi, L. Odelius and J. L. Romero, *Local repulsion between zeros and critical points of the Gaussian entire function*, arXiv:2510.06821 (2025), as context. On a disc of radius $\rho\to0$ they show $\E[\mathcal N^{c,+}_\rho(\mathcal N^{c,+}_\rho-1)]\asymp\rho^7$ for the saddle points. This is strong local repulsion of saddles, consistent with the analogy behind $\kappa=2$. It concerns second-order correlations, not overcrowding, so it does not give (M1).

---

## A. Mathematics, line by line

### A1. The flower (§3, l.178–369)

- **Setup.** $r=\frac12$, $g=z(z^N-r^N)$, $\eps_N=r^{N+1}/(100N)$, $\cF_N=\{\sup_{|z|\le1}|f-g|\le\eps_N\}$. On $|z|\le0.51$ the Cauchy bounds give $|h'|\le\eps/0.49\le2.05\eps$ and $|z||h'|\le1.05\eps$.
- **Lemma 3.1, coordinates.** $z=\phi(v)=\frac12e^{v/N}$, $W_f=N\,U_f\circ\phi$. The decomposition of $\nabla W_f$ into the model term ($P=Ne^v/(1-e^v)$) plus the perturbation term $E$ is correct, and so are the critical-point and separatrix correspondences.
- **Lemma 3.2, estimates.** I re-derived every constant by hand; `check_constants.py` Part A confirms them over $N\in[100,2000]$ and log-spaced $N\le10^7$:
  - on $Q'$: $e^x\le0.0262$, $|P|\le2.7$, $|g|\ge0.91r^{N+1}$, $N|E|\le0.053$, $N|E'|\le0.212$;
  - on $T$: $|E|\le0.022$;
  - on $|v|=1$: Bernoulli tail $\le0.001425$, $\Re\beta\ge0.415$, $|\beta|\le1.585$, $|e^v-1|\ge0.232$, $|E|\le0.071$;
  - on $A_0$: $|P|\le0.2768$, $N|E|\le0.048$, and $\rho_1\ge0.4714>\frac14$.
- **Lemma 3.3, signs (C), (D), (E), (A), (B).** All verified:
  - (C), saddle box: $\tau\le0.0209$, $\tau_2\le0.043$, $\partial_{yy}W_f\ge0.228$. Left side $0.4727>0$; right side $0.774-1.746+0.053/N<0$; top side $>0.12$.
  - (D), channel: $N\psi(t)$ is unimodal on the relevant range, so its minimum $1.6784$ is attained at an endpoint. This is the tightest constant in the paper, but the inequality it feeds, $\partial_xW_f\le-0.882$, has a large margin. The top side gives $0.938$.
  - (E): $|f'|\ge35r^N>0.46r^N\ge|z||f|$ on $\phi(\Delta)$, and $\ip{\nabla W_f}{v}\ge-1+0.415N-0.071>0$ on $\partial\Delta$.
  - (A): $>0.47$. (B): $0.98r^N>0.07r^N$, and $|g|\ge\eps$ on $|z|=\frac14$.
- **Lemma 3.4, saddle box (degree argument).** A unique, nondegenerate saddle in $Q$. Its descending separatrices exit through the open left and right sides; corners are excluded because $\dot y$ points inward on the closed top and bottom sides.
- **Lemma 3.5, funnel $K=T\cup\Delta$.** The boundary (l.236) is the segment $L$, the two segments $[\ell+1,-\frac{\sqrt3}2]\times\{\pm\frac12\}$ and the arc $|\theta|\le5\pi/6$. It has two convex corners and two reflex corners, the latter at $(-\frac{\sqrt3}2,\pm\frac12)$. The trap lemma (Lemma 2.2(c), "inward for every piece containing $p$") is valid at both convex and reflex corners. The zero-disk lemma (2.2(d)) on $\phi(\Delta)$ then gives termination at $b$.
- **Lemma 3.6, centre.** The sign on the annulus $A_0$ and the zero disk $D_0$ give termination at $o$, and $D_0\subset B(o)$.
- **Proposition 3.7.** Correct:
  - the case $k=0$;
  - the rotation $f_k=\omega^{-k}f(\omega^k\cdot)\in\cF_N$;
  - distinctness of the $b_k$ (disjoint sectors of half-angle $1/N<\pi/N$);
  - invariance under $\lambda f$;
  - $0\in D_0\subset B(o)$, so $a_0=o$, with no extra almost-sure hypothesis needed.
- **Reduction to Lemma NS.** Lemma 2.1 is [Iva, Lemma 7.3] (`lem:NS` in the companion), stated for $f\in\cP_0$. Saddles with one descending separatrix ending at $a$ and the other at distinct $b_k\ne a$ give $N(a)\ge N$. The proposition supplies exactly this.
- **Companion citations.** All checked: [Iva, Lemmas 2.1, 2.2, 8.2, 8.3], §2.3, Proposition 4.1, §6.2, Proposition 6.3, Lemma 7.6, and $\cP_0$ at the start of §7.

### A2. The Gaussian ball (Lemma 4.1, l.373–407)

- **Coefficients.** $c_{N+1}=1$, $c_1=-r^N/\sqrt{(N+1)!}$, all others zero.
- **The event.** The events $G_k$ and $G_\infty$ are independent, and on their intersection $\sup_{|z|\le1}|f-\lambda g|\le\eps'$. Also $\P(G_k)\ge\delta_k^2e^{-4}$.
- **Tail.** Markov gives $\P(G_\infty^c)\le2\sqrt\pi/(\eps'\sqrt{(m+1)!})\le\frac12$. The case $m=N+1$ is handled correctly.
- **Estimates in (4.1).** I re-derived each one:
  - $\Delta_N\le1.7N$ (worst 1.624N);
  - $m+1\le1.4N$ (1.389N);
  - $\Lambda\le\frac12N\log N+0.44N$ (0.387N);
  - $2(m+1)\Lambda\le N^2\log N+3.03N^2$ (3.015N²);
  - $\sum\log k!\ge\frac12N^2\log N-0.76N^2$ (0.750N²);
  - $\log2+4(m+1)\le0.06N^2$;
  - total $3.85\le4$.
- **Remark 4.2.** The exact right side of (4.1) exceeds $\frac12N^2\log N$ by $1.900N^2,\ 1.606N^2,\ 1.339N^2,\ 1.248N^2,\ 1.232N^2$ (rerun of `lemmaG_check.py`), with maximum $1.9003\le1.91$.

### A3. Theorem 1, both forms (l.85–95, l.409–419)

- **(a), $N\ge100$.** $\lambda_N\cF_N$ is closed in $H$, so Borel, and $\cP_0$ contains a Borel set of full measure. Proposition 3.7 and Lemma 4.1 then give (a).
- **(b), first inequality.** $\frac12\cdot100^2\log100+4\cdot100^2=63025.85\le63026\le63009+2\log2+16=63026.39$. The function $\frac12N^2\log N+4N^2$ increases in $N$.
- **(b), "$\ge\exp(-22735N^2\log N)$".** At $N=2$, $22735\cdot4\log2=63034.79>63026.39$, and the difference $(22734.5\log N-4)N^2-63009$ increases in $N$. The margins are 0.535 and 8.418, also confirmed by `check_constants.py`.
- **Against the record.** This is exactly the record's form "$C=22735$ for all $N\ge2$" (`AUDIT.md` l.20; `blind_reconstruction.md` l.38 and l.241–242, where $22735\cdot4\log2=63034.6$). The intermediate $e^{-63009}$ form is a slightly stronger, correctly proved version of the same chain.

### A4. Theorem 2 (§5, l.435–478)

- **Quoted statements.** (P) = NSV Theorem 1.2 and (LC) = NSV Theorem 1.4 match the NSV source verbatim (`data/src/P037/intro_a.tex`). The definition of $Q(w,s)$ ("side length $2s$") and the conventions for absolute constants and for the flow $\dot Z=-\nabla U(Z)$ are also correct.
- **Translation.** $E(w,R)=T_w^{-1}E(0,R)$ holds, and $T_w$ is a homeomorphism that preserves $\gamma$ (NSV Lemmas 2.4–2.6). This gives (2.1) for $\P^*$.
- **Lemma 5.1, area.** Correct: $\overline{B(a_0)}\subset\bar D(0,\rho)$, neighbours lie in $\bar D(0,2\rho)$, and $(N_0+1)\pi\le4\pi\rho^2$.
- **Lemma 5.2.**
  - Case $|b|\le3\rho$ needs $\rho/(2\sqrt2)-\frac12>\rho/4$, i.e. $\rho>4.83$. Case $|b|>3\rho$ needs $(2\rho-2)/\sqrt2>\rho/2$.
  - The arc of a gradient curve joining the two square boundaries exists in both cases.
  - Lattice counts for $\rho\ge8$: $\pi(3\rho+1+1/\sqrt2)^2\le33\rho^2$ (32.4ρ² at $\rho=8$) and $\pi(\rho+2+1/\sqrt2)^2\le6\rho^2$ (5.63ρ²). Monotonicity of $R(\log R)^{3/2}$ then gives $39C_0\rho^2$.
- **Proof of Theorem 2.**
  - $\rho=\sqrt N/2\ge128$, and $N_0\ge N>4\rho^2-1$.
  - $\{N_0\ge N\}\subset\mathcal E_\rho$ up to a null set, so the bound by $\P^*(\mathcal E_\rho)$ is legitimate.
  - $\log(\sqrt N/16)\ge\frac14\log N$ for $N\ge16^4$, which gives $c_0/128$; absorbing the factor $N$ gives $c=c_0/256$. Small $N$ are covered by enlarging $C$.
- **Palm conventions.** $N_z(f)=N_0(T_zf)$, so $N_z$ has the law of $N_0$. Because every basin has the same area $\pi$, the law of $N_0$ equals the Palm law [Iva, Proposition 6.3]. The paper applies both statements correctly (l.115, l.140, l.507).

### A5. §7 (l.509–528)

- **Labelling.** The section is labelled "Nothing in this section is used elsewhere, and the statements labelled heuristic are not proved". (M1) and (M2) are introduced with "neither of which we can prove", and §7.5 makes no conjecture.
- **Algebra.** $\kappa\alpha/(\kappa+\alpha)>\frac12\iff2\kappa\alpha>\kappa+\alpha\iff\kappa(2\alpha-1)>\alpha$ (the corrected condition, l.525). With $\theta=\alpha/(\kappa+\alpha)$ the two exponents agree, and $\kappa=2,\alpha=1$ gives $2/3$. "Neither estimate alone improves Theorem 2" is right.
- **Length bound.** The $\frac12(N-1)$ bound follows from the disjoint discs $D(s_k,\frac12)$, at most one of which contains $a_0$.
- **Valley remark.** If $U_{yy}\ge0$ and $\Delta U=-2$, then $U_{xx}\le-2$.
- **Remark 4.3** (Krishnapur). Labelled "conditional on [Kri06]; not part of Theorems 1 and 2". The quoted [Kri06, Theorem 1] matches the arXiv abstract page verbatim in content. The general statement is explicitly marked "whose proof we have not written out". This satisfies the record's condition.

## B. Consistency with the verified record

- **Bounds.** The lower bound (for $N\ge100$ and the $C=22735$ form for $N\ge2$) and the upper bound $C\exp(-c\sqrt N(\log N)^{3/2})$ via NSV Theorems 1.2 and 1.4 are exactly the record.
- **NSV numbering.** Correct throughout, checked against the shared equation counter in the NSV TeX: Theorem 1.2 partition, 1.3 diameter, 1.4 long gradient curve, 1.5 distance to sink, §2.2 operators $T_w$, §6, §8.1, §9, §12.3, Question 12.4. NOTE.md's early off-by-one numbering does not appear anywhere.
- **No overclaiming.** "Theorem 2 is a short consequence of [NSV07, Theorems 1.2 and 1.4]" (l.124). The open order of decay is stated at l.113 and l.511. The companion's §12.3 sketch is acknowledged (l.120).

## C. Quotation, novelty, bibliography

- **Quotation (l.71–75).** Verbatim from NSV `section12.tex` l.49–73, with the omission correctly marked "[…]". "§12.3, Statistics of the basins" is correct. The text of arXiv v3 (`data/pdf/P037.txt`) confirms that Question 12.4 is on printed page 50, so the location at l.77 is correct.
- **Novelty (searched through Dec 2026).** I found no prior bounds for the tails of $N_z$. I checked:
  - all 71 citing works of NSV in a bibliographic citation index;
  - arXiv keyword searches (the only relevant hit is NSV itself);
  - web searches for Question 12.4 and for saddle overcrowding.

  The closest recent work, arXiv:2510.06821, concerns local correlations and does not touch these tails (optional item 8). The paper's novelty claim (l.124) is accurate and suitably hedged.
- **Bibliography.** All entries are correct:
  - [NSV07]: GAFA 17 (2007), no. 3, 887–935;
  - [Kri06]: J. Stat. Phys. 124 (2006), no. 6, 1399–1423, arXiv:math/0510588;
  - [NS10]: ICM 2010 Vol. III, 1450–1484;
  - [ST04]: Israel J. Math. 144 (2004), 125–149;
  - [HKPV09]: Univ. Lecture Ser. 51, 2009;
  - [Iva]: companion preprint 2026.

  Every entry is cited, and every citation resolves.

## D. Writing rules, compilation, code

- **Authorship.** Sole author Paata Ivanisvili (l.41, and `pdfauthor`). The PDF Creator and Producer fields are empty, and the figure PDF has no metadata.
- **Names.** A search of `main.tex`, `code/` and the PDF text finds the required acknowledgment sentence only at l.531: the last line before the bibliography, the same placement as the final companion paper. No other company or product names appear in any file under `paper/basin-tails/`, and the directory holds no third-party sources.
- **Compilation.** I compiled a copy in `/tmp/audit1/build` with three passes of pdflatex. The log has no warnings and no overfull or underfull boxes; the result is 13 pages, and its text is identical to the committed `main.pdf`. The figure renders correctly and matches the caption.
- **Code reruns.** All were run on copies in `/tmp/audit1/code` with `taskset` and one BLAS thread, using at most 2 cores:
  - `check_constants.py`, `lemmaG_check.py`, `margins.py`: output byte-identical to the shipped `.txt` files.
  - `figure_flower.py`: both `fig_flower.txt` and `fig_flower.pdf` byte-identical.
  - `sim_flower.py`, full run, 3 min 32 s on one core: all six rows identical to `sim_flower.txt` apart from timings (30/30, 60/60, and 100/100 at scales 1, 30, 300, 3000).
- **§6 numbers.** All agree with the reruns:
  - Part B margins at $N=100$: 0.242, 0.247, 0.133, 0.501, 1.043, 1.043, 1.013, 0.574N, 0.501, 0.360Nr^N, 0.937r^N;
  - model saddle at $\ell+0.0228$;
  - grid areas 3.153 and 3.140–3.142;
  - the Lemma 4.1 excesses.

## Re-review of the revision

### Final verdict: PASS

Both of my required items are fixed correctly. Every other changed passage is accurate, and I found no new errors. The changed script reproduces its output, and the paper compiles cleanly.

**Versions reviewed.**
- The revision described in `REVISIONS.md`: `main.tex` md5 `c07ae1ea…` (560 lines, equal to HEAD) and `main.pdf` `ff190abe…`.
- A later edit to the working tree, made at 18:35 during this re-review, which changes only the author line: `main.tex` md5 `b9b513e0…`, `main.pdf` `84af848a…`.

The diff against the audited version (`c8ace7e1…`) touches new l.47, 49, 69, 118, 122, 367, 422, 485–487, 499, 503, 505, 509, 524 and 538–541. The author-line edit adds l.7, 41 and 544. No theorem, lemma, proof or constant in §§2–5 changed; l.367 and l.422 are remarks.

### My two required items

1. **l.122.** It now reads "$\log\P(N_0=n)=-0.9n^2+O(n)$ for $3\le n\le6$, with second differences of about $-1.8$", which matches l.509. Resolved.
2. **l.367, Remark 3.8(i).** It now states that, for $f\in\cP_0$, one of $B(o),B(b_0),\dots,B(b_{N-1})$ has diameter $\ge\frac12\sqrt{N+1}$ by the argument of Lemma 5.1. It lists exactly the facts that argument needs: the basins are pairwise disjoint with area $\pi$, $0\in B(o)$, and $s_k$ lies in both closures because the separatrices lie in the basins apart from $s_k$.
   - This is correct. If $d$ is the largest of the $N+1$ diameters, then $B(o)\subset\bar D(0,d)$ and each $B(b_k)\subset\bar D(0,2d)$, so $(N+1)\pi\le4\pi d^2$.
   - l.122 now cites Remarks 3.8(i) and 5.3(ii), consistently. Resolved.

### The other changed passages (no new errors)

- **l.47–49, abstract.** "For absolute constants $c,C>0$" and "$-\log C$", consistent with (1.2).
- **l.69.** The quoted sentence is verbatim (NSV `section12.tex`, l.52–53). The claimed failure at double edges, which occur with positive probability, is what [Iva] §1.4 states (l.145–158); it is proved there as Theorem B(i) (l.128). Lemma 2.1 is indeed the corrected statement. Optional: cite [Iva, Theorem B(i)] directly.
- **l.118.** Now correctly a lower bound: the GEF lies in such a neighbourhood with probability at least $\exp(-\frac12N^2\log N-4N^2)$ (Lemma 4.1). The leading-order cost is attributed to [Kri06] via Remark 4.3.
- **l.422, Remark 4.2(i).**
  - The value $1.206N^2$ at $N=10^6$ matches the rerun ($m=1{,}099{,}996$, 1.2058).
  - The new limit $2\log2-\frac14\approx1.136$ is correct. Write $m=N+\delta$ with $\delta\sim2N\log2/\log N$. The $\delta N\log N$ terms of $2(m+1)\Lambda$ and of $\sum\log k!$ cancel, leaving $\frac12N^2\log N+(2\log2-\frac14)N^2+2(\log2)^2N^2/\log N\,(1+o(1))$.
  - The data fit this: $(\text{excess}-1.136)\log N\approx1.03,\ 0.99,\ 0.96$ at $N=10^4,\ 3\cdot10^4,\ 10^6$, against $2(\log2)^2=0.961$.
- **l.485, separatrix tracing.** The robustness claim is now restricted to $N=100$.
  - The rerun gives sup-norm ratios 0.227–0.328 and maxima on $|z|=0.47$ of 0.0079–0.0304. The text states these as 0.22–0.33 and 0.007–0.031, which is correct.
  - "About $680\,\eps_N$" is $0.227\cdot3000$.
- **l.487, stress test.** The description matches `stress_flower.py`:
  - normalisation by the maximum on $|z|=1$ over $2^{14}$ points, computed with an FFT;
  - three types of perturbation: constants, the Blaschke factor at the model saddle (Taylor degree $N+60$), and three Gaussian draws;
  - zeros found by Newton's method from the zeros of $g$ and the companion-matrix roots, with the count $N+1$ checked;
  - $o$ taken as the zero of smallest modulus, and $0\in B(o)$ not tested.

  All counts in the text match the output.
  - The estimate $|o|\approx s\,r/(100N)$ holds because $g\approx-r^Nz$ near 0.
  - Independent 60-digit roots of $z^{N+1}-r^Nz+3000\eps_N$ (phase $\theta=0$) give smallest moduli 0.4861, 0.3750 and 0.1500 for $N=20,40,100$, as stated.
  - The symmetry $\theta\leftrightarrow-\theta$ in the results is consistent with $g$ having real coefficients.
- **l.499, l.503, l.505.** The caption is correct. At l.503, using $|1-P|$ instead of $1+|P|$ is legitimate, since $E=(zh'-h(1-P))/f$ by Lemma 3.1(d). l.505 is correct.
- **l.509.** $1.736\cdot10^{-5}=20/1{,}152{,}023$, with standard error $\sqrt{20}/1{,}152{,}023=0.39\cdot10^{-5}$. The log is $-10.96$ with standard error 0.22, and the second differences are $-1.85$ and $-1.66$. All of this matches `paper/gef-basins/code/montecarlo/analyze_output.txt`.
- **l.524 and [HOR25].** The order $\rho^7$ is stated for the saddle points of $e^{-|z|^2/2}|G|$, which are the saddles of $U$, and is valid for $0<\rho<1$. It is correctly described as a pair-correlation result that does not give (M1). The bibliography entries are correct.
- **Declined optional item.** My optional item 7 was declined with a reasoned explanation, which is acceptable.
- **Author-line edit (18:35).** "Curated by Paata Ivanisvili" in `\author`, `pdfauthor` and the [Iva] entry complies with the updated author rule in `targets/ROLES.md` (l.52). Nothing else changed.

### Code

All reruns used copies in `/tmp/audit1/rr`, at most 2 processes, one BLAS thread each.
- `stress_flower.py`: Part 1 is identical, and all 57 rows of Part 2 are identical to `stress_flower.txt` apart from timings (2 min 57 s for $N=20,40$; 16 min 16 s for $N=100$).
- `lemmaG_check.py`: identical to `lemmaG_check.txt`. The eight earlier rows are unchanged from round 1.
- Every other file in `code/` is byte-identical to the round-1 version, which I reran in round 1.

### Compilation

- Both versions compile in `/tmp/audit1/rr` with three pdflatex passes: no warnings, no undefined references, no overfull or underfull boxes, 13 pages. Each one's text is identical to the corresponding shipped `main.pdf`, and the theorem numbering is unchanged.
- The metadata give the title and the required author line; the Creator and Producer fields are empty.
- The required acknowledgment sentence appears once (l.533), as the last line before the bibliography. No other company or product names appear in `main.tex`, `code/`, `REVISIONS.md` or `STATUS.md`.

**Housekeeping (non-blocking).**
- The md5 table in `REVISIONS.md` predates the author-line edit; the current md5s are `main.tex` `b9b513e0…` and `main.pdf` `84af848a…`.
- A `code/__pycache__/` directory, created at 18:20 by another process, is git-ignored.
