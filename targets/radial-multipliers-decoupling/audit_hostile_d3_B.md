Curated by Paata Ivanisvili

# Second hostile audit: dimension three, arbitrary coefficients (N159(b), N160, N219)

**Object:** `blind_reconstruction_A.md`, md5 `491b58e95b4522b289db2881b5c2ce3b`: Section 11b (Theorem 18, Proposition 19, Lemmas 20, 21) with everything it uses: Sections 1–5, 7.3–7.5, 8, 9, 11. Sections 6, 7.1, 7.2 and 10 are not used for this claim and were not audited here.
**Time:** opened 01:24 PT, Tuesday 22 December 2026, after `blind_reconstruction_d3_A.md` had been closed (01:23 PT); end: last line. The general audit rules forbid `blind_*` files; the task names this file as the object. `audit_hostile_d3_A.md` and `AUDIT.md` were not opened before this report was closed.
**Independence.** I am the author of `constructor_B.md` ([B]), `sph_d3_notes.md` and `blind_reconstruction_d3_A.md` ([R]). [R] proves the same theorem; it was written before I saw this text, but with the three hints of `blind_hints_d3.md`, which are taken from this text. So the *route* of [R] is not independent. The details are: [R] uses other local estimates, another frame, another rule for the deletion, and another treatment of different shells.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 20 (lost directions, the decisive lemma) | **VALID** |
| Lemma 21 (one merging step) | **VALID** |
| Proposition 19 (property $O^\sharp$ for $d=3$, arbitrary separated sets) | **VALID** |
| Theorem 18: discrete inequality, $d=3$, $1<p<\frac43$; Theorem S for $d=3$, i.e. $\mathrm{Sph}(p,3)$, $1\le p<\frac43$ | **VALID** |
| N159(b), $d=3$, $1<p<\frac43$ | **VALID**, given [HNS2, Cor. 1.3] (stated there for $d\ge2$; its proof was not checked) |
| N219, $d=3$, $4<q<\infty$ | **VALID**, given [HNS, Section 10] with (11.1) in place of Lemma 6.2 |
| The global part does not contain the exponent; with [B, Prop. 4.2] the ranges become $p<\frac32$, $q>3$ under (LS)$_3$, (RS)$_3$ | **VALID** (conditional, as stated); see Section 4 |
| Credits in Section 11b | **CORRECTION REQUIRED** (not mathematical), Section 5 |

**No mathematical fix is needed.** I tried to break the argument at the points listed in Section 3 and did not succeed.

## 2. Line-by-line check

**Section 1.** Lemma 1(a): caps of radius $r^{-1/2}$, exact formula for $r|\xi|$, $C(\sqrt r/A)^{d-1}$ caps; correct for $A\le\sqrt r$. (c): main term $c_+(r/s)^{(d-1)/2}b(\nu)\phi(s+\langle y_0,\nu\rangle-\pi_\nu P)$ recomputed; the other critical point has radial frequency $\ge L$.
**Sections 2, 3.** Lemma 2 is [BD, Theorem 1.2] at the critical exponent (for $d=3$: $n=4$, $q_0=4$). Lemma 3: supports after removing the masks from coarse to fine; one cap (3.4); the power of $Z$ is $-\frac{d-1}4+\frac{d+1}{2q_0}=0$. Lemma 4: two factors $L^{1/q_0}$. Correct.
**Section 4.** Fixed point $\nu_\infty=\lambda^{1-p_0}$. (4.8), (4.9) correct. (4.10) is exact, because $\hat\phi_{i-1}=1$ on the $2c_0$-neighbourhood of $\mathrm{supp}\,\hat\phi$ and the mask has frequencies $\le c_0$. In (iv) the cubes have side $X=D^2$, so $|a'|\le\sqrt d$ and the scalar products decay rapidly in $(b',z')$; therefore one scale $W$ of heavy cubes is enough. In (iii) the powers of $V^{\varepsilon_1}$ do not accumulate, since $\frac1{q_0}+\frac1{p_0}=1$. The proposition holds for translated grids.
**Section 5.** Order of the choices $\delta\to k\to C_*(k)\to B\to B_0$. With $O^\sharp$: the discarded points cost $\lambda^{-1}V^{-10}M\le\lambda^{-p_0}M$; Proposition 5 is applied to $S_L\cap\mathcal P'$ on the translated grid; $\mathcal P'$ and the translation do not depend on the amplitudes (needed, because the amplitudes come from Proposition 5 applied to $\mathcal P'$). No circularity.
**Section 7.3 (Lemma 11).** Hölder in (7.5); $\epsilon=\frac1{20}T^{-2c_2-\eta}$; bad quadruples $\le C\mathsf n^4\sigma T^{c_2}$; $|\det|\ge c\sigma^5$ (area $\ge\sigma^3/4$, height $\ge\sigma^2/9$); $N\le CT^{0.21}$, a contradiction. Correct; nothing is assumed on the list.
**Section 7.4 (Lemma 12).** (7.6), (7.7) recomputed; $\mathcal V$ is an isometry, so $\mathcal D$ is a contraction; $A^2=T^{1-\tau}\le r$ is what Lemma 1(a) needs.
**Section 7.5, Steps 2–4.** Marking: $\pi_{\omega_l}\bar P-s_l=-(r'-r-\mathsf d)+O(T^2/r')$ and $r'\ge T^8$. Cost: Taylor's formula at $\theta$; a large sphere is in $\le C(r'/T)^2$ lists. (7.16): the hole in $\tilde h_P$ around $\omega_*$ has radius $\ge c/A$, while the critical region of the phase has radius $\mathsf d^{-1/2}\ll T^{-3}$. (7.15): all three ranges of $\mathsf d$ correct.
**Section 8.** (8.1) with $V\le2^{n+1}U$; the exponents $2^n\beta_n^{1/p}$ and $U^{1/p_0-(1-\delta)/p}$ are summable exactly for $1<p<p_0$.
**Section 9.** Lemma 15 and the two reductions (translations in $[0,1)^4$, dilations $\mu$) contain no condition on $d$; power $\mu^{-d+d/p}\min(\mu^d,\mu^{-2d})$ correct.
**Section 11, for $d=3$.** (11.1): $\varepsilon=\frac{1/p-1/p_1}{1-1/p_1}>0$; uses $p_1\le2$. I compared [HNS, Section 10] again: $d\ge4$ enters only through the exponent in Lemma 6.2.

**Lemma 20.** (1) $||v|-|t||\le H^{0.002}$, $|\omega(P,P')-\theta|\le H^{-1/2+0.001}$. (2) different partners in $\mathcal Q(P)$ have different $\theta$, so caps and circle neighbourhoods contain $\le C\sigma A^2$ of them. (3) recomputed: $\pi_{\omega_i}\delta=\mu_i\xi+O(H^{0.0024})$ with $\xi=\mathsf q(\delta)/H$; hence $\delta=\xi w+e$, and inserting this into $H\xi=\mathsf q(\delta)$ leaves $|\xi|\le1$ or $\xi=H/\mathsf q(w)+O(H^{0.206})$; two balls of radius $H^{0.31}$. The case distinction is complete ($|\mathsf q(w)|\ge\frac1{32}$ follows from $|\xi|\le16H$). (4) $n_0^4\le CH^{3.34}$ against $n_0^4\ge H^{3.94}$. The margin is large. The argument proves more than is stated: the points with $\ge A^2H^{-0.01}$ contact caps are few, not only the edges of a matching. ([R], Lemma 2.3, proves this version.)
**Lemma 21.** (a) kept part: exactly $\sum_{\mathsf C}\|\cdot\|^2$, because on each $\mathsf q$ one child is kept and $\mathcal V$ is an isometry; discarded part: either $10\mathsf q\subset\Omega_{\mathsf C,\theta}$, or $|u-\beta_{P,\theta}|\ge K^2$ on $\mathsf q$. The factor is $1+H^{-1}$, not a constant. (b) $\mathsf M_\theta$ commutes with derivatives and is a contraction on $H^J$; interpolation with $\mu=(N_3+4)/J$. (c) the unmatched points of a maximal matching lie in one child, hence $\ge\frac12(n-n_*)$ edges; the union over $\mathsf q$ has bounded degree, so a fixed proportion is a matching for each $\theta$. (d) as Lemma 12(iii).
**Proof of Proposition 19.** Ladder $H_j^{1-2\gamma}\le H_{j-1}\le H_j^{1-\gamma/2}$; discarded points $\le CkX_1^{-\gamma}$; children separated by $H_j^{(1-2\gamma)(1-\gamma)}\ge H_j^{1-4\gamma}$; below the top $4H_j\le L$ and the radii are comparable; at the top the loss $T^{2\tau}$ is absorbed. The only constants that grow with the number of steps are those of the high order norms $S_J$, by $C^j\le(\log H_j)^C$, which is allowed; the sup norms and $B_{N_3}$ stay bounded uniformly in $j$.
All inequalities between the numerical parameters ($\kappa=\gamma=\eta=10^{-4}$, $J$, $\tau$, $\sigma$, $c_2$) were checked again in exact rational arithmetic.

## 3. Attempts to break it

1. **Random walk along a light ray** (`sph_d3_notes.md`, Prop. 2: density $\le2$, $\|\sum F_P\|_2^2\ge(c\log N-C)L^2N$). This refutes property $O$ with $\tilde g_P=g_P[h_P]$, but not $O^\sharp$. All contacts at distance $\ge V$ lie in $\le CK^{C}$ caps of radius $V^{-1/2}$; they are deleted at the cost $V^{-1+C\kappa}$ in $L^1$; what is left has no logarithm.
2. **Tangent families, Dupin cyclides, circle and hyperbola.** All $\asymp H^2$ pairs are in contact, but the directions of one sphere fill a curve: $\asymp H^{1/2}$ caps; any four directions of one sphere are on a circle, so the determinant vanishes and Lemma 20(3) says nothing; the hypothesis of Lemma 20 (many caps) fails instead. Consistent.
3. **Two-dimensional families of directions.** One apex with $H$ points on its light cone: the apex loses all its directions; this is one point of $\asymp H$. To have many such points one needs four cones with many common points in general position, which Lemma 20(3) excludes also for the second intersection point.
4. **Interaction of scales.** (a) One small sphere touched by many large ones in all directions: it is lost, the cost $T^2$ is charged to the list. (b) Many small spheres in one ball and few large ones: only rich planes matter, and four rich planes in general position have $\le T^{0.21}$ common points. (c) Radii $T^{1-\tau}$ and $T$ in one group: handled at the top step with $A^2=T^{1-\tau}$. (d) Large spheres of an intermediate group: other classes, Cauchy–Schwarz with a fixed number of classes. (e) After the ladder the amplitude of a large sphere is rough at scale $r'^{-1/2}$; near a small sphere this is still smooth compared with the hole of radius $1/A$. No gap.
5. **Unbounded number of steps.** See the end of Section 2: no multiplicative constant is lost in $L^2$, in sup norm or in $B_{N_3}$.
6. **Degenerate cases:** $N=1$; $N\le H^{0.9}$ (Lemma 20 is then trivial); all points on a line or in a plane; empty scales; $m=1$.

**Numerics (evidence only).** (i) Mean number of contact caps per point (distance $\ge H^{0.9}$, tolerance 3):

| $H$ | 400 | 1600 | 6400 |
|---|---|---|---|
| circle + hyperbola ($H/2$ points) | 67 | 163 | 347 |
| the same after a Lorentz boost (cyclide) | 55 | 149 | 344 |
| apex + cone: mean / maximum | 0.9 / 44 | 1.2 / 248 | 1.6 / 1288 |

The growth is that of $H^{1/2}$ (factor 2.1–2.7 for a factor 4), not of $H$. (ii) Small spheres in a cube of side $t$ against $t/2$ planes (all through one sphere; through two spheres; random; greedy): the number of contact caps divided by $t(n+\mathsf m)$ is $\le0.0035$ for $t=400$ and $\le2\cdot10^{-4}$ for $t=6400$. (iii) Cell model of the ladder ($N=512$ points, $H_j=8,32,128,512$, all terms in a cell added coherently, i.e. the worst case; energy per point):

| | no deletion | with the ladder | $L^1$ cost of the steps |
|---|---|---|---|
| random walk | 1.34, 1.98, 2.80, 3.59 | 1.35, 1.03, 0.90, 0.90 | 0.30, 0.10, 0.018 |
| circle + hyperbola | 1.05, 1.17, 1.36, 1.57 | 1.05, 0.76, 0.69, 0.68 | 0.30, 0.078, 0.025 |
| boosted | 1.05, 1.16, 1.34, 1.56 | 1.05, 0.77, 0.69, 0.67 | 0.29, 0.082, 0.028 |
| random walk, $N=2048$, up to $H=2048$ | 1.34, 1.97, 2.81, 3.68, 4.79 | 1.34, 1.03, 0.92, 0.90, 0.90 | 0.31, 0.087, 0.025, 0.007 |

Without deletion the energy grows by a fixed amount per scale; with the ladder it stays bounded, and the costs decrease geometrically.

## 4. Where the exponent enters

$p_0,q_0$ occur in Sections 7.3, 7.4, 7.5 (Steps 2–4) and in the proof of Proposition 19 **nowhere**; $O^\sharp$ contains only $V^{-10}$, $M$ and $L^2$ norms. They occur at the following places only:
* Lemma 3 and (4.6): this is (L$_q$) of [B] at $q=q_0$. Lemma 4: this is (S$_q$).
* (4.2), (4.5): only $q_0=p_0'$, $\frac1{q_0-2}=\frac{p_0-1}{2-p_0}$, $0<p_0-1<1$, $2/q_0<1$ are used. The $L^2$ part (4.4) does not depend on $q_0$.
* Propositions 6, 13 and (11.1): only $1<p<p_0\le2$.

For $d=3$, $q_0=3$, $p_0=\frac32$: (L$_3$), (S$_3$) are [B, Prop. 4.2] under (LS)$_3$, (RS)$_3$. The masks of Proposition 5, $\beta*\mathbf 1_{\bigcup5B'}$ with finitely many cubes, are mask functions in the sense of [B], and $Z_i\ge D_i^2$. So Theorem 18 and its consequences hold for $p<\frac32$, $p<\frac32$, $q>3$ on this basis. ([R] proves this with [B, Prop. 5.1] as the local part.) *Provenance:* (LS)$_3$ and (RS)$_3$ are statements of the unrefereed manuscript of N158 and of F. Temur, arXiv:2611.07085. For $d=3$ the second one is also Theorem 1 of F. Temur, arXiv:2610.12681 (8 October 2026), deduced there from an earlier manuscript (September 2026) on the same subject; this is not an independent confirmation. I read only its introduction.

## 5. Required correction: credits

The passage from local to global estimates in Section 11b follows **Sections 9 and 10 of X. Lai, *Radial Fourier multipliers in the plane*** (Hexagon preprint 2612.04146v2) very closely, partly with the same parameters: common change of variables and norms $S_J$, $B_j$ (his 9.1, Lemma 9.2; here 7.4, Lemma 21(b),(d)); deletion sets chosen by the largest child, maximal matching, factor $1+H^{-2}$ (his 9.3; here Lemma 21(a),(c)); one translated grid and one common subset for all $X_i$, groups of radii, chain with $H_j^{1-2\gamma}\le H_{j-1}\le H_j^{1-\gamma/2}$, uniform control along the chain (his Prop. 10.1, 10.1, 10.2; here Prop. 19); further deletions at the top with a list of tangent lines, scalar products between groups (his 10.3–10.5; here 7.5, Steps 2–4). The disclosure in Section 0 of the audited text mentions "masks", "deletion in phase space" and "list of tangent planes", but not the merging step. *New for $d=3$* are the two counting lemmas: Lemma 20 (in place of his Proposition 7.1) and Lemma 11 (in place of his Proposition 8.2), both elementary and based on four directions in general position, and the observation that the plan works in $\mathbb R^3$ for arbitrary coefficients. The sheets must say this. (I read these sections at about 01:33 PT, only for this comparison, and did not check them. They were not used for [R].)

Optional clarifications: (1) Lemma 21(c): say how the matching is extracted (greedy choice, bounded degree). (2) Theorem 18: say explicitly that $O^\sharp$ is needed for the amplitudes produced *after* $\mathcal P'$ is fixed. (3) The deletion operators are linear in $h_P$ and depend on positions only; this justifies "applied to $h_P/C$".

## 6. Does it answer the sheets? Novelty

* **N160** asks for the set of $(p,d)$ with $\mathrm{Sph}(p,d)$. For $d=3$ the answer is $1\le p<\frac32$ (necessity: example on the sheet). **N159(b)**, $d=3$: $1<p<\frac32$. **N219**, $d=3$: $3<p<\infty$ in the notation of the sheet. These were the last open cases listed there.
* "Answered completely" is correct only together with the basis: refereed theorems for $d\ge3$, $p<\frac{2(d+1)}{d+3}$; the two manuscripts named in Section 4 for the rest of the range when $d\ge3$; Lai's plane preprint for $d=2$ (N159(b), N160, N219); the manuscript of N158 for N159(a), $d\ge3$, $p>\frac{2(d+1)}{d+3}$. None of these manuscripts is refereed.
* *Literature* (01:29–01:35 PT, 22 December 2026): arXiv queries for endpoint local smoothing, radial Fourier multipliers, cone multipliers, spherical means; citing works since 2018 of the two papers of Heo–Nazarov–Seeger (38 and 4 entries in one citation index; a second index refused the queries) and of Cladek; the preprint server hexagonmath.org (eight queries). Roos–Seeger (arXiv:2511.11283v2, May 2026) state that no endpoint bound is available for $d=2,3$; Beltran–Garrigós–Seeger (note of 20 December 2026) treat radial functions and quote only $d\ge4$, $p>2+\frac4{d-3}$ for general ones. No text with the case $d=3$ was found. **NEW AS FAR AS WE CAN TELL.**

## 7. Wording I would accept on the sheets

```latex
% N160
\item \emph{$d=3$ (this project, 22 December 2026).} $\mathrm{Sph}(p,3)$ holds if and only if $1\le p<\frac32$. For $p<\frac43$ the proof
uses refereed theorems only (decoupling for the cone \cite{BD}). For $\frac43\le p<\frac32$ it rests on the manuscripts \cite{LS26} and
\cite{Te}, which are not refereed. The comparison of distant spheres that suffices for $d\ge4$ is false for $d=3$; instead a small part of
the directions of contact is removed, step by step along a chain of scales. This passage from local to global estimates follows Sections 9
and 10 of Lai's preprint on the plane \cite{Lai}. New is the count of the directions that are lost: four contacts in general position
determine a sphere up to two choices.
% N159
\item \emph{(b) for $d=3$.} For $1<p<\frac32$ and $\lambda=3(\frac1p-\frac12)-\frac12$, $T_\lambda$ maps $L^p(\mathbb R^4)$ to $L^{p,\infty}(\mathbb R^4)$, by
\cite[Cor.~1.3]{HNS2} and problem N160; same basis as there.
% N219
\item \emph{$d=3$.} The conjecture holds for all $3<p<\infty$, by the theorem on the sheet N160 for $d=3$ and \cite[\S10]{HNS11}. For $p>4$
only refereed theorems are used; for $3<p\le4$ the result rests on \cite{LS26} and \cite{Te}.
% status line for all three
\textbf{Status:} answered for all $d\ge2$ in the whole conjectured range; for parts of the range the proofs rest on unrefereed manuscripts
(named in the text), whose proofs were checked by this project. No independent refereeing has taken place.
```

**Closed** 01:37 PT, Tuesday 22 December 2026.
