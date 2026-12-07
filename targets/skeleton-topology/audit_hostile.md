# Hostile audit (with literature duty): skeleton-topology (P037-Q6, N068)

Curated by Paata Ivanisvili

Status: FINAL for this audit session.

**Version audited.**
- `constructor_A.md` as stopped at 02:41 UTC (535 lines, all sections, with the audit list of its §7).
- The claims ledger of `NOTE.md` (02:41 UTC).
- `code_A/cert_square.py`, `cert_hex.py`, `cert_tri.py` and their stored outputs.
- The lemmas cited by label from `paper/gef-basins/main.tex` and `paper/basin-tails/main.tex` (both project papers, Curated by Paata Ivanisvili).

Auditor code is in `code_audit/`: two scripts and two outputs, each under 10 kB, run on one core.

Target: Nazarov–Sodin–Volberg [NSV07], §12.4, Question 12.5 (twin: [NS10], §2.2.3). Are there non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?

---

## 0. Summary

**No fatal error was found.** Every proved claim survives, some only after a fix. All fixes are minor and fully specified in §5.

**INCOMPLETE as written.**

1. **C4a, the implication (C$_{\rm smooth}$)$\Rightarrow$(B).** It rests on a domain-genericity step: "perturb $D$ … so that all critical points on $\overline D$ are nondegenerate and there are no connections other than those along $\partial D$". This is asserted, not proved, and it is not routine.
   - The corner gap (C$_{\rm wide}$)$\Rightarrow$(C$_{\rm smooth}$) is open, as the constructor says.
   - Consequently three equivalences are overstated; only one direction is proved:
     - "hot-spot lemma $\iff$ a.s. no vertex of degree 1" (§3.6);
     - "it fails if the lemma fails for some smooth domain" (§5);
     - "conjecture $\iff$ max–saddle pairs are born only on edges of $K$" (§3.5').
   - The direction needed for Conjecture A is proved, modulo routine points that are written out below. That direction is: hot-spot lemma for all corner domains $\Rightarrow$ a.s. no vertex of degree 1.
2. **C4d (births).** "The new maximum has degree 1" needs an extra hypothesis: the bulb must lie on the parabolic side and be zero-free. Without it, only "the new saddle is a loop saddle" follows.

**Errors found and fixed (none fatal).**
- **C1''.** "The outer block is nonempty a.s. (`lem:bridge`(ii))" does not follow from `lem:bridge`(ii): the third edge could lie inside the loop. A correct two-line argument is supplied (F3).
- **C1'.** The converse "isthmus $\Rightarrow$ loop saddle" is only hinted at ("by C1(b)"). In an infinite plane graph a cut edge can have different faces on its two sides (example: $\mathbb Z\subset\mathbb R$), so the proof must use that the faces are bounded. A proof is supplied (F2).
- **C4b.** The Proposition is false as stated, because $q\equiv0$ satisfies (1)–(3). The step "strictly, since it is not constant" is unjustified. Both are fixed (F11): the case $\Pi_q\equiv0$ forces a rigid motion, which is impossible.
- **C4a.**
  - (B) must say "at a simple zero".
  - "Distinct after a small perturbation" is unnecessary: the limit directions are automatically distinct, by Poincaré linearisation of the star node.
  - In §3.3(iii), "unimodal" must be strengthened to $b'\neq0$ on $\partial D\setminus\{s,a_0\}$.
  - The disc example of §3.3(iv) is $g=z-a_0$ with $|a_0|=1/\sqrt2$. It is not "the recentred bridge $g_B$", which is $u+1$ with $|a_0|=1$.
- **§3.4 proof.** "Only $\sigma_1$ goes to $s$" should read "only the points of $\delta_1\cup\delta_2\subset\partial D$ have $\alpha$-limit $s$". This is harmless.
- **C1.** The connectivity proof uses local finiteness before proving it, and assumes a transversality it does not need. Fixed by reordering and a clopen argument (F1).

**Computations.**
- C5a is independently re-certified with different special functions (the Weierstrass $\zeta$ and $\wp$ functions of the ball-arithmetic library) and exact rectangle enclosures.
- The constructor's three certificates are rigorous in fact. Their `box()` and their root rectangles are rigorous only because of the outward rounding of radii (F12).

**Auditor addition (proved here, §3; needs its own audit).** The Neumann hot-spot lemma holds for every domain that is star-shaped with respect to the critical point, in the sense $(y-p)\cdot n(y)\ge0$, i.e. Hatcher's "Neumann convexity". In particular it holds for every convex domain. Hence the bulb of a zero-free loop saddle is never convex, and never star-shaped in this sense about any of its interior critical points. This strictly strengthens C4b: it covers, for example, elongated ellipses, where C4b does not apply.

**Literature.**
- Question 12.5 is **still open**. No paper addresses realisability of, or a.s. restrictions on, skeleton patches.
- Novelty of each claim is given in §1 and §4.

---

## 1. FINAL VERDICT

| claim | verdict | novelty |
|---|---|---|
| C1 (K locally finite, connected; faces = basins) | **VALID WITH FIXES** (F1) | Partly KNOWN. The basin partition is [NSV07, Thm 1.2]. [NSV07, §12.4] defines the skeleton as "the connected planar graph …" without proof. The proofs of faces = basins, local finiteness and connectivity are NEW AS FAR AS WE CAN TELL (routine). |
| C1' (loop saddle $\iff$ isthmus; degree 1 $\iff$ zero-free loop saddle) | **VALID WITH FIXES** (F2) | The graph-theoretic core is KNOWN: planar duality [Die17, Prop. 4.6.1], under which a bridge of a plane graph is a loop of its dual. "deg 1 $\Rightarrow$ loop saddle" is the Remark after `lem:maxmod` in the project paper gef-basins. The equivalence with zero-free bulbs is NEW AS FAR AS WE CAN TELL. |
| C1'' (bridge vertex: deg $\ge4$ or an isthmus) | **VALID WITH FIX** (F3) | NEW AS FAR AS WE CAN TELL. It refines the project's `lem:bridge`(ii). |
| C2 (patches satisfy (T1)–(T2)) | **VALID** | Definitional; no novelty claim. |
| C3 (soft realisation) | **VALID WITH FIXES** (F5; the routine points are written out in §2.5) | The method is KNOWN: full support plus structural stability, as in [NSV07, §9], [SW19], [CS19], [GW16], and the certified version in gef-basins (subsection "The skeleton"). The patch version is NEW AS FAR AS WE CAN TELL (routine). |
| C4a (zero-free loops vs Neumann potentials) | (A)$\iff$(B)$\Rightarrow$(C$_{\rm wide}$): **VALID WITH FIXES** (F6–F8). (C$_{\rm smooth}$)$\Rightarrow$(B): **INCOMPLETE** (genericity step; F9). Corner gap: **INCOMPLETE** (acknowledged). The equivalences of §3.6 and §5 are overstated (F10). | NEW AS FAR AS WE CAN TELL. The point-outlet Neumann potential is a KNOWN object: the narrow-escape mean first-passage time, i.e. the surface Neumann Green function [SSH06], [PWPK10], [HS14]. No result on its interior critical points was found. |
| C4b (no radially monotone zero-free bulb) | **VALID WITH FIXES** (F11) | NEW AS FAR AS WE CAN TELL. Strengthened here by Prop. H (§3), also NEW AS FAR AS WE CAN TELL, which uses the method of [Miy09], [Hat25]. |
| C4d (max–saddle births at folds) | **VALID WITH FIXES** for the local fold analysis (F13). The stated "$\iff$" with the conjecture is **INCOMPLETE**. | The local saddle-node unfolding is KNOWN [GH83, §3.4]. Its use for the skeleton is NEW AS FAR AS WE CAN TELL. |
| C5a (all finite patches of the three regular tilings) | **VALID** (computer-assisted; independently re-certified; F12 is cosmetic) | NEW AS FAR AS WE CAN TELL. [Fla18] and [Abr22] contain only a heuristic "double honeycomb" mean picture of zeros and maxima, which is a different lattice, with no positivity statement. |
| C5b (degree $\ge N$; monogons) | **VALID** | Degree $\ge N$ is SUGGESTED in [NSV07, §12.3], whose route is "perturbations of the polynomial $z^n-1$" for the tails of $M$. The written proof is NEW AS FAR AS WE CAN TELL. Monogons follow from the project's gef-basins Thm B. |
| C6 ((R2) excludes digon and theta; both admissible and isthmus-free) | **VALID** | NEW AS FAR AS WE CAN TELL. The underlying question is an open problem of the project paper gef-basins. |
| C4c, C5 (Conjecture A) | not rated (conjectures, numerical support only) | OPEN |
| Question 12.5 | **STILL OPEN** | §4.2 |

---

## 2. Detailed checks

### 2.1 C1 (constructor §1.1)

**(a)** Checked line by line.
- A point outside all basins is a critical point or lies on an ascending separatrix (`prop:global`, last sentence).
- $U$ is superharmonic off $\mathcal Z_f$, so it has no local minima.
- Basins are open, connected and disjoint. They are bounded by (N2).
- $B(a)=\bigcup_t\phi_{-t}(D(a,\delta))$ is an increasing union of open topological discs (`lem:sink`), hence simply connected.

**(b)** This is `lem:sides`(b).

**(c), local finiteness.** I checked the dyadic argument. Suppose $B(a)$ meets $Q(0,2^n)$ and leaves $Q(0,2^{n+2})$.
- If $a\in Q(0,2^{n+1})$, a point of $B(a)$ outside $Q(0,2^{n+2})$ gives a gradient arc realising $E_{n+1}$.
- Otherwise, a point of $B(a)\cap Q(0,2^n)$ realises $E_n$.

The basins meeting $Q(0,2^n)$ are disjoint, have area $\pi$, and lie in $Q(0,2^{n+2})$, so there are finitely many. Each closure contains finitely many saddles (`lem:NS`). Correct.

**(c), connectivity.** The written argument ("join two points of $K$ by a path that meets $K$ finitely often and transversally") is sound in idea, but has two defects:
- it needs local finiteness, which is proved only afterwards;
- "transversally" is neither needed nor available in general (paths through vertices).

F1 replaces it by a clopen argument.

**Verdict: VALID WITH FIXES.**

### 2.2 C1' (constructor §1.2, last remark, and §1.3)

**Loop saddle $\Rightarrow$ isthmus.** The parity argument is correct. A closed curve crossing $e_s$ once (transversally, at an interior point of the edge) and otherwise lying in $B(a)$ meets any cycle of $K$ through $e_s$ exactly once. This contradicts the vanishing of the mod-2 intersection number of two closed curves in the plane.

**Isthmus $\Rightarrow$ loop saddle.** Only "by C1(b)" is written, and this is not automatic for infinite plane graphs. Take the graph with vertices $\mathbb Z\subset\mathbb R$ and the unit segments as edges: every edge is a cut edge, yet its two sides are different faces (the half-planes). The bounded, finite faces of $K$ must be used. Proof (F2):
- Let $e_s$ be a cut edge of $K$ whose sides lie in $B(a_1)$ and $B(a_2)$.
- $\Gamma'=\partial B(a_1)$ is a finite plane graph (`lem:NS`, C1(a)) containing $e_s$. $B(a_1)$ is a face of $\Gamma'$, being connected, disjoint from $\Gamma'$ and with boundary in $\Gamma'$.
- If $a_1\neq a_2$, the face of $\Gamma'$ on the other side of $e_s$ contains $B(a_2)$ and is different from $B(a_1)$.
- In a finite plane graph, an edge with different faces on its two sides lies on a cycle [Die17, Lemma 4.2.2(iii)].
- That cycle is a cycle of $K$ through $e_s$, a contradiction.

**§1.3(i).**
- $J\cap(K-e_s)=\emptyset$: ascending separatrices of other saddles end at those saddles and cannot meet $\delta_i$, which ends at $a_0$; and $a_0\notin K$.
- Components of $K-e_s$ inside $D$ are finite. $K$ is connected and infinite (`lem:S0`).
- Each component of $K-e_s$ contains $m_1$ or $m_2$. Hence there are exactly two components, $K_{in}\ni m_1$ and $K_{out}\ni m_2$. Correct.

**§1.3(ii).**
- A cycle of $K_{in}$ bounds a disc in $D$ containing a basin, hence a zero.
- Conversely, let $b\in D$ be a zero. Then $B(b)\subset D$, because $B(b)\cap J=\emptyset$ ($\delta_i\subset B(a_0)$ and $s\in K$).
- $\partial B(b)\subset K_{in}$: the edge piece $\sigma_1$ has $B(a_0)$ on both sides, so it is not on $\partial B(b)$. As the boundary of a bounded face, $\partial B(b)$ contains a cycle.
- The leaf counting is correct.

**§1.3(iii).** Correct.

**Verdict: VALID WITH FIXES.**

### 2.3 C1'' (constructor §1.3, Corollary)

The cyclic blocks and the labels $B(a_{\rm out})$, $B(a_{\rm in})$ of the sectors adjacent to $e_1,e_2$ are correct (`lem:sides`(b)). So is "a one-edge block is an isthmus".

**Error.** "The outer block is nonempty a.s. (`lem:bridge`(ii))" does not follow. `lem:bridge`(ii) gives one further edge-end at $m$, and it may lie inside $C$.

**Correct argument (F3).** Edges of $K$ cannot cross $C$, and $m$ is the only vertex on $C$. With an empty outer block, all of $K$ would lie in the closed disc bounded by $C$, which contains finitely many critical points. But $K$ is infinite (`lem:S0`) and connected (C1). An alternative uses the simple connectivity of $B(a_{\rm out})$, via a collar curve around $C$.

The inner block may be empty; then the inside of $C$ is a monogon basin, as for $g_B$.

**With the fix, the bounds hold.**
- $\deg(m)=2+|\text{inner}|+|\text{outer}|$ with $|\text{outer}|\ge1$.
- $\deg(m)=3$ forces $|\text{outer}|=1$ and $|\text{inner}|=0$. The outer edge then has $B(a_{\rm out})$ on both sides, so it is an isthmus.
- $K_{in}=\{m\}\cup e_{s'}$ (the "lollipop") is correct.

**Consistency check with the gef-basins data** ($\deg-M=\#$bridges at all maxima; 24 of 950 bridges enclose a zero with $S\ge2$).
- If a bridge has a nonempty inner block, the label $B(a_{\rm in})$ occurs in two sectors at $m$. In the gap count this extra repeat must be charged to a nested loop at $m$; otherwise it is a "blob" in the sense of §5.
- Nested loops at one vertex give exactly $S(a_{\rm in})=2$ with $\deg-M=\#$bridges. So the data are consistent with the corollary.

**Verdict: VALID WITH FIX.**

### 2.4 C2

- (T1) holds by definition of a patch.
- (T2) holds by C1(a), since $B(a)$ is a component of $\mathbb C\setminus\Gamma_F$: it is connected, disjoint from $\Gamma_F\subset K$, and has boundary in $\Gamma_F$.
- `lem:bridge`(ii) from (T1)–(T2): suppose a loop sits at a vertex of degree 2 all of whose sectors are marked. The outer marked face has no further edge at $m$. Its boundary is then either $C$ (and the face is the unbounded exterior) or $C$ plus a part disjoint from $C$ (disconnected, so not a disc).
- The degree-2 remark at the end of §4.2 is correct: a degree-2 vertex is either the middle vertex of a double edge of $G$, or lies on two isthmuses.

**Verdict: VALID.**

### 2.5 C3 (constructor §4.1): the routine points, written out

Setting: $g$ entire, $F_g$ finite, (S1)–(S4) hold. $C_g$ is the finite set of saddles and maxima on $\Gamma_g=\bigcup_{a\in F_g}\partial B_g(a)$.

**R1. Boundary structure.** Each $\partial B_g(a)$ is a finite union of full edges $e_s$ (saddle, both ascending separatrices, and their starting maxima). Proof:
- $\partial B_g(a)$ is compact (S2) and invariant. A non-critical point $z$ of it cannot flow to a zero $b$: then $z\in B_g(b)$, an open set disjoint from $B_g(a)$.
- Its $\omega$-limit is therefore a saddle $s$, and $z\in\sigma_1(s)\cup\sigma_2(s)$. Critical points are isolated on $\partial B_g(a)$ by (S3), so there are finitely many.
- A descending separatrix of $s$ ending at another saddle would lie in $\Gamma_g$, which (S4) excludes. So some $\delta_i(s)$ ends at $a$. Points on both sides of $\delta_i$ near $s$ then flow to $a$, so both $\sigma_1(s)$ and $\sigma_2(s)$ lie in $\partial B_g(a)$.
- Traced backwards, $\sigma_i(s)$ ends at a maximum: not at a saddle (S4), and not at $\infty$ (S2).

**R2. Isolation.** There is a compact neighbourhood $N$ of $\bigcup_a\overline{B_g(a)}$ with $N\cap\mathcal Z_g=F_g$ and $N\cap{\rm Crit}(U_g)=C_g$.
- Zeros not in $F_g$ lie in their own open basins, so they are at positive distance.
- Open basins contain no critical points. The non-critical points of the compact set $\bigcup\overline{B_g(a)}$ minus small discs around $C_g$ have critical-point-free neighbourhoods, and nondegenerate critical points are isolated.

**R3. Control of derivatives.** Let $\sup_{D(0,R)}|f-g|\le\varepsilon$. By Cauchy estimates (`lem:cauchy`), $f^{(j)}-g^{(j)}=O(\varepsilon)$ on $D(0,R-\frac12)$ for $j\le3$. On $N$ minus small discs around $F_g$ we have $|g|\ge c_0>0$, so $G_f-G_g$ and $w_f-w_g$ are $O(\varepsilon)$ in $C^1$ there.

**R4. Implicit function theorem and Rouché.**
- Each $x\in C_g$ continues to a unique $x_f$ of the same type (continuity of $w$).
- There are no other critical points in $N$: $|G_g|\ge c>0$ off small discs around $C_g\cup F_g$, and near the zeros we use the zero-disc estimate `lem:zerodisk`.
- Near each $a\in F_g$ there is one simple zero $a_f$, and $N$ contains no other zero of $f$.

**R5. Uniform trapping discs.**
- Around each maximum $m\in C_g$, a disc $D_m$ that traps the ascending flow of every such $f$, on which $\nabla U_f\cdot n<0$ (`lem:trap`, `lem:maxdisk`).
- Around each $a\in F_g$, a disc $D(a,\delta)$ that traps the descending flow (`lem:zerodisk`).

**R6. Separatrices.** The local stable and unstable manifolds of the saddle $x_f$ depend continuously on $f$ in $C^1$ (stable manifold theorem with parameters). Each separatrix of $x$ reaches the relevant trapping disc in a finite time $T$. Continuous dependence of the flow on $[0,T]$ gives the same for $x_f$, so:
- the perturbed ascending separatrices converge to the perturbed maxima;
- the perturbed descending separatrices converge to the perturbed zeros of the same labels.

**R7. Same plane graph.**
- The perturbed edges are pairwise disjoint except at common endpoints, since they are distinct trajectories.
- Each crosses $\partial D_m$ exactly once, transversally, since the ascending flow enters $D_m$ and never leaves. The crossing points stay in small disjoint arcs around the unperturbed ones, so the rotation system is unchanged.
- The face incidences and nesting are unchanged too. The winding numbers of boundary cycles around the zeros $a_f$ are integer-valued and continuous along $f_t=g+t(f-g)$, $t\in[0,1]$, all of which satisfy R3–R6.
- Hence $\Gamma_f$ is equivalent to $\Gamma_g$ by an orientation-preserving homeomorphism of $\mathbb C$ that maps marked faces to marked faces. An equivalent route is an isotopy of the embedded graph along $f_t$, followed by isotopy extension.

**R8. Marked faces.** Let $\Omega_f$ be the face of $\Gamma_f$ containing $a_f$.
- $\Omega_f\subset N$, and it is invariant, being bounded by trajectories and critical points.
- It contains exactly one zero: apply Rouché on the Jordan curve $\phi_{-T}(\partial D(a,\delta))\subset B_g(a)$, which is close to $\partial B_g(a)$, and use $|g|\ge c_0$ between this curve and $\Gamma_g$.
- It contains no critical point (R4).

**R9. Basins.**
- Every $z\in\Omega_f$ has $\omega$-limit $a_f$. A boundary saddle attracts only its stable separatrices, which lie in $\Gamma_f$; a maximum attracts nothing.
- So $\Omega_f\subset B_f(a_f)$. Conversely, $B_f(a_f)$ is connected, disjoint from $\Gamma_f$ and meets $\Omega_f$, so $B_f(a_f)=\Omega_f$.
- Hence the patch of $F_f=\{a_f\}$ is $(\Gamma_f,\{\Omega_f\})$, which is equivalent to $(\Gamma,\Phi)$.

**R10. Probability.** The ball $\{\sup_{D(0,R)}|f-g|\le\varepsilon\}$ has positive probability (`lem:support`), and $\mathcal P_0$ has full measure.

The only points the sketch omits entirely are R1 and the face/nesting part of R7. Both are standard.

**Verdict: VALID WITH FIXES** (F5: insert R1–R10).

### 2.6 C4a (constructor §3.3, §3.5)

**2.6.1 §3.3(i), (ii) and (v).** All correct.
- $|D|=\theta/2$ by Green's formula, since the flux through the outlet is $-\theta$. The solution is unique up to constants.
- $b$ is strictly decreasing from $s$ along $\delta_i$.
- $U_{\tau n}(s)=0$ (differentiate $U_n\equiv0$ along $\partial D$, using $\nabla U(s)=0$).
- At $s$, $b''=\mathrm{Hess}\,U(\tau,\tau)$ and $\Delta U=U_{\tau\tau}+U_{nn}$. Hence $s$ is a saddle iff $U_{\tau\tau}<-2$, and a local maximum iff $-2<U_{\tau\tau}<0$.
- In (v), with generator $\frac12\Delta$, $u_\varepsilon=\mathbb E_z\tau_\varepsilon$ solves $\Delta u=-2$. The flux identity $-2|D\setminus D_\varepsilon|=-c\theta$ gives the coefficient $c=1$ of $\log|z-a_0|$.

**2.6.2 §3.3(iii): the routine points, written out.**

*(1) Regularity of $h$.* Let $\partial D$ be real-analytic, including at $a_0$, and put $h=U_D+\frac12|z|^2-\log|z-a_0|$.
- $h$ is harmonic in $D$ with Neumann data $\psi=z\cdot n-\partial_n\log|z-a_0|$ on $\partial D\setminus\{a_0\}$.
- Parametrise $\partial D$ by arclength, $\gamma(0)=a_0$. Then $\partial_n\log|z-a_0|=\frac{(\gamma(t)-\gamma(0))\cdot n(t)}{|\gamma(t)-\gamma(0)|^2}$. This is a quotient of real-analytic functions, both vanishing to second order at $t=0$, and equals $\frac{\kappa(a_0)}2+O(t)$. So $\psi$ is real-analytic on all of $\partial D$.
- Compatibility holds: $\int_{\partial D}\psi=2|D|-\pi=0$, the principal-value flux being $\pi$. So $h$ is the (bounded, $C^{1,\alpha}$) solution of a Neumann problem with analytic data, and $U_D-\log|z-a_0|$ is indeed bounded.

*(2) Harmonic extension of $h$.*
- Flatten near any boundary point by a conformal map that is analytic across the boundary.
- Subtract a harmonic function $H$, defined on both sides, with $\partial_yH=\tilde\psi$ on the segment. It exists by Cauchy–Kovalevskaya, e.g. $H=\mathrm{Im}\,\Psi$ with $\Psi$ holomorphic and $\Psi'=\tilde\psi$ on $\mathbb R$.
- Reflect the difference evenly. At the image of $a_0$ the result is a bounded harmonic function in a punctured disc, so the singularity is removable.
- Hence $h$ extends harmonically to a neighbourhood $N$ of $\overline D$. The neighbourhood can be taken simply connected, since a thin neighbourhood of a closed Jordan domain is.

*(3) Runge in $C^2$.* Write $h=\mathrm{Re}\,F$ with $F$ holomorphic on $N$. Apply Runge's theorem on a closed Jordan domain $K'$ with $\overline D\subset\mathrm{int}\,K'\subset K'\subset N$ ([Rud, Thm 13.9]). Cauchy estimates then give $\mathrm{Re}\,p_n\to h$ in $C^2(\overline D)$.

*(4) Trapping disc with a uniform radius.* Put $U_n=\log|z-a_0|+\mathrm{Re}\,p_n-\frac12|z|^2$.
- If $\|\mathrm{Re}\,p_n-\frac12|z|^2\|_{C^1(D(a_0,r_0))}\le C$ for all $n$, then $\partial_rU_n\ge\frac1r-C>0$ on $|z-a_0|=r\le r_1:=\min(r_0,\frac1{2C})$.
- So $D(a_0,r_1)$ is trapping for every $n$. It contains no critical point, since $|\nabla U_n|\ge\frac1r-C$ there, and every trajectory in it converges to $a_0$.

*(5) A missing hypothesis.* "Unimodal" must mean $b'\neq0$ on $\partial D\setminus\{s,a_0\}$. Strict monotonicity alone allows $b'=0$ at an inflection point. That is a degenerate critical point of $U_{\rm ext}$ on the separatrix, and it can break the loop under perturbation (F6).

*(6) Persistence.*
- $s$ is a nondegenerate saddle of $U_{\rm ext}$: $U_{\tau\tau}(s)<-2<0<U_{nn}(s)=-2-U_{\tau\tau}(s)$.
- The two arcs of $\partial D$ outside $D(a_0,r_1)$ are compact regular orbit pieces. The stable manifold theorem plus finite-time continuity give the perturbed loop at $a_0$.
- Its bulb is zero-free, because $g_n=(z-a_0)e^{p_n}$ has one zero.

**2.6.3 §3.3(iv), the disc example.** Take $D=D(0,r_0)$ with $|a_0|=r_0$ and $U=\log|z-a_0|-\frac12|z|^2$.
- On $|z|=r_0$, $\partial_r\log|z-a_0|=\frac1{2r_0}$. So the Neumann condition holds iff $r_0=1/\sqrt2$, which is $|D|=\pi/2$.
- The critical points are $z=-a_0$ (on $\partial D$) and $z=2a_0$ (outside $D$).
- At $-a_0$, $w=-1/(4a_0^2)=-\frac12$, so $U_{\tau\tau}=-\frac12$: a local maximum. This agrees with the constructor.
- But the label "(recentred bridge $g_B$)" is wrong. Recentring $g_B=ze^z$ at its paraboloid vertex gives $\log|u+1|-\frac12|u|^2+{\rm const}$, i.e. $|a_0|=1$, not $1/\sqrt2$. Moreover the loop of $g_B$ is a loop of $K$ (ascending separatrices), not a loop of descending separatrices (F7).

**2.6.4 §3.5: (A)$\iff$(B)$\Rightarrow$(C$_{\rm wide}$).**

*(A)$\Rightarrow$(B).* Correct ($\mathcal P_0$; zeros are a.s. simple).

*(B)$\Rightarrow$(A).* This needs $a_0$ to be a simple zero. If $a_0$ is multiple, a perturbation splits it, and the loop may break or the bulb may acquire zeros. With a simple zero:
- the loop is open (trapping disc at $a_0$, continuity of the unstable manifold of $s$);
- the bulb stays zero-free (Rouché near $\overline D$);
- then the support lemma and §1.3(ii) apply.

Fix: add "at a simple zero" to (B) (F8).

*(B)$\Rightarrow$(C$_{\rm wide}$).*
- $\partial D$ is analytic off $a_0$, including at $s$ (the unstable manifold of an analytic saddle is analytic).
- $D$ contains a maximum. The only points with $\alpha$-limit $s$ are those on $\delta_1\cup\delta_2\subset\partial D$, no point has $\alpha$-limit $a_0$, and the ascending manifolds of interior saddles are null sets.
- $|D|=\theta/2$.
- Angle: $Y=|z-a_0|^2X=-(z-a_0)-|z-a_0|^2\nabla h_0$ is real-analytic near $a_0$, with $h_0=\log|g/(z-a_0)|-\frac12|z|^2$, and its linear part is $-{\rm Id}$. The eigenvalues $(-1,-1)$ lie in the Poincaré domain and are non-resonant ($-1\neq-k$ for $k\ge2$). So $Y$ is analytically linearisable by a map tangent to the identity [Arn, Ch. 5, Poincaré's theorem].
- Hence every trajectory reaching $a_0$ has a limit direction, and distinct trajectories have distinct ones. So $\theta\in(0,2\pi)$ automatically, and "distinct after a small perturbation" should be deleted (F8).

**2.6.5 §3.5: (C$_{\rm smooth}$)$\Rightarrow$(B).**

*Index bookkeeping.* Correct.
- $b\to-\infty$ at both ends of the arc $\partial D\setminus\{a_0\}$, so $R+Q=P+1$.
- R-points are maxima of $U_{\rm ext}$ (index $+1$). Q- and P-points are saddles of $U_{\rm ext}$ (index $-1$). $a_0$ counts $+1$.
- Doubling gives $2(M-S)+R-Q-P+1=2$, i.e. $M-S=Q$.

*Case analysis.* Correct, given genericity:
- descending trajectories in $\overline D$ end at $a_0$, at an interior saddle, or at a Q-point along its inward normal (the stable direction of a Q-point is the normal, since $U_{nn}=-2-U_{\tau\tau}>0$);
- a P-point attracts only along $\partial D$.

*Melnikov sign (case $S=0$, $P\ge1$).* Routine. Along the connection $\gamma$ from $q$ to $p_\pm$ along $\partial D$, the Melnikov integral of $X_\varepsilon=-\nabla(U_{\rm ext}+\varepsilon\eta)$ is
$$\int_{\mathbb R}e^{-2t}\,X_0(\gamma(t))\wedge(-\nabla\eta(\gamma(t)))\,dt$$
([Per01, §4.10]; ${\rm div}X_0=2$ and $\eta$ harmonic, as in gef-basins `lem:melnikov`).
- The integrand is $\pm e^{-2t}|X_0|\,\partial_n\eta$, of constant sign when $\partial_n\eta>0$ on the arc. So the unstable separatrix of $q_\varepsilon$ is displaced into $D$.
- Convergence at $t\to-\infty$ holds because $|X_0|\sim e^{\lambda_ut}$ with $\lambda_u=-U_{\tau\tau}(q)>2$, which is exactly the saddle-type condition. At $t\to+\infty$ it holds because $|X_0|\sim e^{-U_{\tau\tau}(p_\pm)t}$.
- A suitable $\eta$ exists: solve a Neumann problem in $D$ with analytic data that is positive on the two arcs and has mean zero, extend across $\partial D$ as in 2.6.2, and apply Runge.

*The genericity step is not proved.* "Perturb $D$ slightly (analytically, keeping the interior critical point), so that all critical points on $\overline D$ are nondegenerate and there are no connections other than those along $\partial D$" is a parametric transversality statement with two parts:
- (i) the map (domain, point) $\mapsto\nabla U_D$ must be a submersion at critical points (for nondegeneracy);
- (ii) the splitting of interior–interior and interior–boundary connections must be achievable by domain variations. Under an area-preserving normal velocity $V_n$, the shape derivative $U'$ is harmonic in $D$ with $\partial_nU'=\partial_\tau(V_nU_\tau)+2V_n$ on $\partial D\setminus\{a_0\}$, plus an outlet term. One would have to show that the resulting Melnikov functionals do not all vanish.

Neither part is shown. Moreover, a degenerate interior critical point of index $0$ can disappear under perturbation, so "keeping the interior critical point" needs nondegeneracy or nonzero index. **INCOMPLETE** (F9).

*Corner gap.* (C$_{\rm wide}$)$\Rightarrow$(C$_{\rm smooth}$) is open. At a corner the extension argument of 2.6.2 fails: $h$ has corner singular terms. **INCOMPLETE**, as the constructor acknowledges.

*What is proved.* (A)$\iff$(B)$\Rightarrow$(C$_{\rm wide}$), and (C$_{\rm smooth,gen}$)$\Rightarrow$(B) modulo the routine points above. So:
- the hot-spot lemma for all (C$_{\rm wide}$) domains implies a.s. no vertex of degree 1;
- a (C$_{\rm smooth,gen}$) counterexample implies vertices of degree 1 with positive probability.

The statements "lemma $\iff$ a.s. no vertex of degree 1" (§3.6) and "fails if the lemma fails for some smooth domain" (§5) are not proved (F10).

### 2.7 C4b (constructor §3.4)

**Identities.** All correct:
- $G=2\partial_zU$ and $\partial_{\bar z}G=\frac12\Delta U=-1$;
- $\Pi_q={\rm Re}(qG)=Y_q\cdot\nabla U$;
- $\Delta\Pi_q=4\,{\rm Re}\,\partial_z\partial_{\bar z}(qG)=-4\,{\rm Re}\,q'$;
- $\nabla U=-|\nabla U|v$ on $\partial D\setminus\{s,a_0\}$;
- $G=1/(z-a_0)+O(1)$, so $\Pi_q={\rm Re}(q/(z-a_0))+O(1)$.

**Gap 1.** $q\equiv0$ satisfies (1)–(3), so the Proposition as stated is false. Add $q\not\equiv0$.

**Gap 2.** "Strictly, since it is not constant" needs proof. Suppose $\Pi_q\equiv0$ on $D$.
- Then ${\rm Re}\,q'\equiv0$, so $q=icz+d$, which generates rigid motions, and $Y_q\perp\nabla U$ on $D$. By real-analyticity this holds on $\mathbb C\setminus\mathcal Z_f$.
- If $c=0$ (so $d\neq0$), $U$ is invariant under translation by $td$, and $\mathcal Z_f$ would contain the line $a_0+\mathbb Rd$. Impossible.
- If $c\neq0$, $U$ is invariant under rotations about one point. The zero set is discrete, so that point is $a_0$ and $U$ is radial about $a_0$: $U=\log r-\frac12r^2+{\rm const}$. Its critical set is the circle $r=1$, which contains no nondegenerate saddle $s$. Contradiction.
- Special case: the sector $\{|z-a_0|<1,\ \varphi_1<\arg(z-a_0)<\varphi_2\}$ with $U=\log r-\frac12r^2$ is an exact Neumann solution with $\Pi_{i(z-a_0)}\equiv0$. It is excluded only because of its corners and its degenerate critical arc, which shows that strictness does need an argument.

**Gap 3 (wording).** "Only $\sigma_1$ goes to $s$": in backward time only the points of $\delta_1\cup\delta_2\subset\partial D$ converge to $s$, and nothing converges to $a_0$. The conclusion is unaffected.

**Corollary (dilations).** Correct.
- For $q=z-c$: (1) holds, and (2) is equivalent to $|z-c|$ being nonincreasing along $\delta_i$.
- (3): for $c=a_0$, $\Pi\to1$. For $c\neq a_0$, $\Pi=\frac{(a_0-c)\cdot e}{r}+O(1)$, with $e$ the direction of $z-a_0$. This tends to $+\infty$ uniformly provided $(a_0-c)\cdot e\ge\eta>0$ on the closed sector; this uniformity should be stated.
- Heights $q=d$ behave the same way.
- For $\theta=\pi$, only $c=a_0$ is admissible. So on smooth outlets C4b covers only bulbs that are radially monotone about $a_0$.

**Noshiro–Warschawski remark.** Correct: ${\rm Re}\,q'>0$ on a convex domain makes $q$ univalent.

**Verdict: VALID WITH FIXES** (F11). Prop. H (§3) covers the convex case completely.

### 2.8 C4d (constructor §3.5')

**Local analysis.** Checked, including signs.
- On the centre line, $U\approx\frac\alpha6x^3-t\beta x$ (with $t\beta>0$ after the fold). For $\alpha>0$ the new maximum is at $x<0$ (the downhill side, which holds the parabolic sector) and the new saddle at $x>0$.
- The unstable manifold of $s_{\rm new}$ is $C^0$-close to $W^{uu}_\pm(p)$.

**Case $a_+\neq a_-$.** For small $t>0$ the result is a double edge of $G$ with a degree-2 middle vertex. Correct; "for small $t>0$" should be added.

**Case $a_+=a_-$.** $s_{\rm new}$ is a loop saddle for small $t>0$; correct. Its bulb is the bounded side of $J=W^{uu}_+\cup W^{uu}_-\cup\{p,a\}$, and two sub-cases arise:
- **(I)** The bounded side contains the parabolic sector. Then $m_{\rm new}$ is in the bulb. If the bulb is zero-free, §1.3(ii) gives a vertex of degree 1. It is $m_{\rm new}$ if the bulb contains no other critical point.
- **(II)** The bounded side contains the hyperbolic side. That side holds the centre trajectory from upstream, hence the upstream maximum. Then $m_{\rm new}$ lies outside the bulb, and no vertex of degree 1 need appear: the loop is of type (Q-b) if the bulb contains zeros.

The constructor's "the unstable parabolic sector of $p$ is a zero-free region flowing to $a_\pm$" assumes (I) and zero-freeness. Since $W^{uu}_\pm$ bend towards the uphill side (§3.1), (II) is not excluded.

**"Hence the conjecture $\iff$ max–saddle pairs are born only on edges of $K$."**
- "$\Rightarrow$" holds in this form: if a.s. no vertex has degree 1, then by (B)$\Rightarrow$(A) no entire family has a fold of type (I) with zero-free bulb.
- "$\Leftarrow$" is not proved. Loop saddles, and with them vertices of degree 1, can also be created by saddle-connection bifurcations, which are codimension one in families.

**Verdict:** local analysis VALID WITH FIXES (F13); the equivalence is INCOMPLETE.

### 2.9 C5a (constructor §4.2; `code_A/cert_*.py`)

**Reruns.**
- `cert_square.py` and `cert_hex.py` (no arguments) and `cert_tri.py 0.1 0.2` reproduce the stored outputs exactly.
- `cert_tri.py` certifies only when given its two arguments (RHO, R0). The stored output does not record them; they are $0.1$ and $0.2$ (F12).

**Formulas** (square; hex and tri are analogous).
- $f=\theta_1(\sqrt\pi z)e^{z^2/2}$ gives $\log|f|-\frac12|z|^2=\log|\theta_1|-y^2$.
- $G=\sqrt\pi\,\theta_1'/\theta_1+2iy$ and $w=\pi(\theta_1''\theta_1-\theta_1'^2)/\theta_1^2+1$.
- Near $0$: $H=zG=\theta_1'(v)/(\theta_1(v)/v)+2iyz$, with $H(0)=1$.
- $w'=\pi^{3/2}(\theta'''/\theta-3\theta''\theta'/\theta^2+2(\theta'/\theta)^3)$.

**Theta tails.** The code uses $\mathrm{tail}(k)=4(2N+1)^k\exp(-\pi(N+\frac12)^2+(2N+1)Y)$ with $N=8$ and $Y=\frac\pi2+0.5$.
- $Y\ge|{\rm Im}\,v|$ on every box: the largest value is $\sqrt\pi(\frac{\sqrt\pi}2+0.12)=\frac\pi2+0.213$.
- $|\sin kv|,|\cos kv|\le e^{k|{\rm Im}v|}$.
- Consecutive terms have ratio at most $(19/17)^3e^{-18\pi+2Y}<10^{-20}$. So the tail is at most twice the first term, and the coefficient 2 then gives the factor 4.
- The bound is applied as a square $[-T,T]^2$ in $\mathbb C$, which is correct.

**Sinc form.** $\theta_1(v)/v=\sum c_n k\,{\rm sinc}(kv)$, and $|{\rm sinc}\,u|\le\cosh({\rm Im}\,u)\le e^{|{\rm Im}\,u|}$. So the tail uses the $k^1$ bound, correct.

**Mean-value inequalities.**
- $dG=w\,dz-d\bar z$ gives $|G(z)-G(z_b)|\le(\sup_B|w|+1)|z-z_b|$. The radius is the half-diagonal times $(1+2^{-40})$.
- Uniqueness boxes: $|w_0h-\bar h|\ge||w_0|-1||h|$, so $G$ is injective on a convex box when $\sup|w-w_0|<||w_0|-1|$. The code bounds $\sup|w-w_0|$ on $16\times16$ sub-boxes by $|w(z_b)-w_0|+\sup|w'|\cdot{\rm rad}$.

**Box cover.** The skip rules are conservative: boxes strictly outside $T$, boxes inside the uniqueness boxes, and the $H$-region near the zero. Boxes that fail are subdivided down to depth 22; a failure would be reported, and none occurred.

**Rigour of `box()`.** `box()` builds `arb(mid, rad)` from binary64 midpoints and radii, so it is not rigorous by construction. `code_audit/replay_box_containment.py` wraps `box()` and replays all three covers:
- 730, 725 and 809 calls;
- every ball contains its rectangle, with slack at least $6.98\cdot10^{-12}$, $4.82\cdot10^{-12}$ and $5.82\cdot10^{-12}$ respectively, coming from the upward rounding of radii.

**Root rectangles.** These are built from binary64 vertex coordinates.

| certificate | coordinate checked | difference |
|---|---|---|
| square | $s-\sqrt\pi/2$ | $+3.8\cdot10^{-17}$ |
| hex | $e-\omega_1/2$ | $+1.6\cdot10^{-17}$ |
| hex | $c_y-\omega_1/(2\sqrt3)$ | $+2.3\cdot10^{-17}$ |
| tri | $l_z-|Z|$ | $-5.2\cdot10^{-17}$ |
| tri | $l_x-\sqrt3|Z|$ | $+9.8\cdot10^{-17}$ |

So the tri root rectangle misses a sliver of width $5\cdot10^{-17}$ at the zero vertex $Z$. That sliver lies inside the enclosing balls of the adjacent boxes, whose slack is at least $5.8\cdot10^{-12}$. The certificates are therefore rigorous in fact, but only through rounding (F12).

**Independent re-certification** (`code_audit/indep_weierstrass_cert.py`, output `indep_weierstrass_cert_output.txt`, 0.25 s on one core). It uses a different method throughout:
- $G=\sum_p\zeta_\Lambda(z-p)-\bar z$ and $w=-\sum_p\wp_\Lambda(z-p)$, from the library's Weierstrass functions at 96 bits;
- a check of the quasi-periods, $\eta(\omega)=(\pi/{\rm covol})\,\bar\omega$ for $\tau=i$ and $\tau=e^{i\pi/3}$, which makes $\sum\zeta-\bar z$ periodic;
- the fundamental triangle enlarged by $10^{-6}$, with rectangles enclosed exactly as unions of the endpoint balls;
- a zero disc of radius $0.1$;
- uniqueness boxes certified on $24\times24$ grids.

All three models are CERTIFIED:

| model | $w$ at saddle | uniqueness, max box | uniqueness, saddle box | zero-disc bound (vs $1/r=10$) | cover |
|---|---|---|---|---|---|
| square | $-2.1884396$ | $0.54456<1$ | $0.45876<1.1884$ | $0.40487$ | 79 + 114 boxes, depth 5 |
| hex | $-1.6259637$ | $0.98866<1$ | $0.47551<0.62596$ | $0.49751$ | 95 + 151 boxes, depth 6 |
| tri | $-1.6259637+2.8162518i$ ($|w|=3.2519275$) | $0.37767<1$ | $0.86314<2.2519$ | $6.4004$ | 106 + 320 boxes, depth 6 |

**Skeletons.**
- The $U$-invariance under the wallpaper group is correct: for an isometry $\gamma$ of the lattice configuration, $U\circ\gamma-U$ is a bounded harmonic, hence constant, function, and the constant is $0$ for finite order. Reflections work the same way.
- All separatrices lie on mirror lines, and the open mirror segments between the vertices contain no other critical point (certified). Directions follow from $\arg w$, since ${\rm Hess}\,U=-{\rm Id}+{\rm Hess}\,{\rm Re}\log f$ and the latter has the quadratic form ${\rm Re}(wh^2)$:
  - square and hex: $w(E)<0$, so descent is along the real mirror towards the zeros and ascent is vertical towards the maxima;
  - tri: $w(M)=|w|e^{2\pi i/3}$, so ascent is at $120^\circ$ towards $X=c(-\frac14+\frac{\sqrt3}4i)$ and descent is at $30^\circ$ towards $p_2=c(1+\tau)/6$.
- Hence there are no saddle connections, the basins are the tiles, and (S1)–(S4) hold for every finite set of zeros.

**Verdict: VALID** (computer-assisted).

### 2.10 C5b (constructor §4.2)

**Degree $\ge N$ via $g=z^N-1$, $N\ge3$.**
- $w(0)=0$, since $L=Nz^{N-1}/(z^N-1)$ gives $L'(0)=0$ for $N\ge3$. So $0$ is a maximum. For $N=2$, $w(0)=-2$ and $0$ is a saddle, so the restriction $N\ge3$ is needed.
- On the ray at angle $\pi/N$: $U=\log(1+r^N)-\frac{r^2}2$ and $U'=r\,h(r)/(1+r^N)$ with $h=Nr^{N-2}-1-r^N$.
- $h(0)=-1$, $h(1)=N-2$, and $h'=Nr^{N-3}(N-2-r^2)>0$ on $(0,1)$. So there is a unique root $r_1$, with $U_{rr}(r_1)=r_1h'(r_1)/(1+r_1^N)>0$.
- Then $U_{\varphi\varphi}/r^2=-2-U_{rr}<-2$, and $U_{r\varphi}=0$ by the mirror symmetry. So $r_1e^{i\pi/N}$ is a nondegenerate saddle with ascent along the ray towards $0$.
- The $N$ edges at $0$ persist (R6), so $\deg\ge N$ with positive probability.

**Monogon.**
- $g_B$ has only its two real critical points: the critical points solve $1+\bar z=|z|^2$, hence are real.
- For $f$ close enough to $g_B$ (closer than the $10^{-7}$ of `thm:B` if needed), R4 and R8 give one zero and no critical point inside the loop.

**Verdict: VALID.**

### 2.11 C6 (constructor §5, Caveat)

**Digon, checked by hand.**
- Configuration: vertices $m,u,w,v$; edges $mu$, $uw$, $wm$ (a triangle) and two edges $d_1,d_2$ from $m$ to $v$ inside the triangle.
- Faces: the bigon $B_1$ bounded by $d_1\cup d_2$; the face $A$, which is the open triangle minus the closed bigon; and the outer face.
- Marked faces: $B_1$ and $A$.
- (T1) holds: the triangle edges border $A$, and $d_1,d_2$ border $B_1$ and $A$.
- (T2) holds: $B_1$ is a Jordan domain. $A$ is simply connected, because the removed closed bigon touches the triangle's boundary at $m$. Equivalently, $\partial A$ is connected.
- No cut edge: every edge lies on the triangle or on the cycle $d_1d_2$.
- At $m$ the sectors read $A,B_1,A,$ outer. So $\deg(m)-M(m)=1$ with no bridge at $m$, and (R2) fails.

**Theta.** Three edges $t_1,t_2,t_3$ run from $m$ to $v$ inside the triangle.
- Marked faces: the bigons $B_1,B_2$ and $A$.
- $\deg v=3$ and $\deg m=5$.
- At $m$ the sectors read $A,B_1,B_2,A,$ outer, so (R2) fails again.
- Admissible and isthmus-free, by the same reasoning as the digon.

**Proposition "degree-3 maximum with two bigon faces = theta".** Correct.
- Each bigon at $v$ is bounded by two consecutive edges at $v$ with a common far end, so all three edges end at one vertex $m\neq v$.
- The third face is pinched at $m$, and $\deg m\ge4$ because $K$ is infinite.

**Numerics** (labelled as such).
- Per-face rate $p=207/(3\cdot3018)=0.0229$.
- Expected thetas under independence: $3\cdot3018\,p^2\approx4.7$.
- Probability of seeing none: $e^{-4.7}\approx0.009$.
- `cut_vertices.txt` records 12,796 maxima, 1,008 bridges and 0 exceptions, as quoted.

**Verdict: VALID.**

### 2.12 Numerics in general

The numerics are not audited as proofs.
- Spot checks: the stored files exist and match the quoted numbers.
- The constructor's own lesson (optimiser artefacts at $N=384$, re-checked at $N=1024$ and $2048$) is appropriately applied.
- The numerical tags in the ledger are honest.

---

## 3. Auditor addition: Proposition H (hot-spot lemma for Neumann-convex domains)

**Proposition H.** Let $D$ be a bounded Jordan domain and $a_0\in\partial D$. Assume:
- $\partial D\setminus\{a_0\}$ is $C^2$;
- $D\cap D(a_0,r)$ is connected for small $r$ (true at any corner with one-sided tangents);
- $U\in C^2(D)\cap C^1(\overline D\setminus\{a_0\})$ satisfies $\Delta U=-2$ in $D$, $\partial_nU=0$ on $\partial D\setminus\{a_0\}$, and $U(z)\to-\infty$ as $z\to a_0$.

If $p\in D$ is a critical point of $U$, then $(y-p)\cdot n(y)<0$ for some $y\in\partial D\setminus\{a_0\}$. In particular:

- **(a)** If $(D,\{a_0\})$ is Neumann convex in the sense of [Hat25], i.e. $(y-x)\cdot n(y)\ge0$ for all $x\in D$ and $y\in\partial D\setminus\{a_0\}$, then $U_D$ has no critical point in $D$. This covers every convex $D$ and every outlet angle $\theta\le\pi$.
- **(b)** For every entire $f$, the bulb of a zero-free loop saddle of $U_f$ is not star-shaped, in this sense, about any of its interior critical points (it has at least one, a maximum; §2.6.4). Hence it is not convex.

**Proof.** Put $\phi(z)=U(z)-U(p)+\frac12|z-p|^2$.
- $\phi$ is harmonic in $D$, with $\phi(p)=0$ and $\nabla\phi(p)=0$.
- $\phi\to-\infty$ at $a_0$, so $\phi\not\equiv0$.
- On $\partial D\setminus\{a_0\}$, $\partial_n\phi=(y-p)\cdot n(y)$.
- Suppose, for contradiction, that this is $\ge0$ everywhere.

*Step 1: every component $W$ of $\{\phi<0\}\cap D$ has $a_0\in\overline W$.* Otherwise $\overline W$ is a compact subset of $\overline D\setminus\{a_0\}$, and $\phi$ attains its minimum $\phi(y)<0$ over it.
- An interior minimum would make $\phi$ constant on $D$, contradicting $\phi(p)=0$. So $y\in\partial D$.
- For small $r$, $D(y,r)\cap D$ is connected, lies in $\{\phi<0\}$ and meets $W$, so it lies in $W$. Hence $y$ is a minimum of $\phi$ relative to $D(y,r)\cap\overline D$, strict inside by the strong maximum principle.
- Hopf's lemma at $y$ ([GT, Lemma 3.4]; interior ball condition) gives $\partial_n\phi(y)<0$. This contradicts $\partial_n\phi(y)=(y-p)\cdot n(y)\ge0$.

*Step 2: $\{\phi<0\}\cap D$ is connected.* Since $\phi\to-\infty$ at $a_0$, there is $r_0$ such that $V=D\cap D(a_0,r_0)$ is connected and lies in $\{\phi<0\}$. A component $W$ with $a_0\in\overline W$ meets $V$, hence contains $V$. By Step 1 there is exactly one component, $W_0$.

*Step 3: contradiction.* Near $p$, $\phi={\rm Re}(c(z-p)^k)+O(|z-p|^{k+1})$ with $k\ge2$ and $c\neq0$, so $\phi$ has $2k\ge4$ sectors of alternating sign at $p$.
- Take two distinct negative sectors and points $y_1,y_2$ in them on a small circle about $p$.
- Join $y_1$ to $y_2$ by a simple polygonal arc in $W_0$, and close it up with the radial segments to $p$, trimming the arc at its last hit of $[p,y_1]$ and its first hit of $[p,y_2]$. This gives a Jordan curve $\Gamma\subset D$ through $p$, with $\phi<0$ on $\Gamma\setminus\{p\}$.
- Going around $p$ from one segment to the other, in either direction, one passes a positive sector. So the bounded component ${\rm int}\,\Gamma$, which lies in $D$ because $D$ is simply connected, contains a positive sector.
- Let $P$ be its component of $\{\phi>0\}$. $P$ does not meet $\Gamma$, so $P\subset{\rm int}\,\Gamma$ and $\overline P\subset D$ is compact.
- $\phi$ is harmonic on $P$, positive on $P$, and $0$ on $\partial P$, which contradicts the maximum principle. $\square$

**Remarks.**

1. *Method.* This is the comparison argument of Miyamoto [Miy09] and Hatcher [Hat25], who compare with the radial Bessel function $J_0$ centred at the critical point and count nodal domains. Here the comparison function is the radial solution $-\frac12|z-p|^2$ of $\Delta u=-2$, and the difference $\phi$ is exactly harmonic. So no eigenvalue condition such as Hatcher's $\lambda\le(j_0/d)^2$ is needed.
2. *Relation to C4b.*
   - C4b needs monotonicity of $|z-c|$ along the boundary arcs. For a smooth outlet only $c=a_0$ is admissible (§2.7).
   - Prop. H applies to the ellipse $x^2/A^2+y^2/B^2<1$ with $A>\sqrt2B$, normalised to area $\pi/2$, with the outlet at the end of the minor axis. There $|z-a_0|$ is not monotone along the boundary: it peaks at $y^*=B^3/(A^2-B^2)<B$, not at the far end. So C4b does not apply, while Prop. H does.
3. *Scope.* Prop. H does not extend to the interior-sink version (Q-b). With zeros in $D$, negative components may touch the interior zeros instead of $a_0$, and Step 2 fails.
4. *Consistency.* It is consistent with the constructor's numerics: no interior maxima were found in about 1200 boundary-integral cases and 407 conformal-map cases, convex and non-convex.
5. *Status.* Proved here. Under the protocol it needs its own audit and blind reconstruction before it is used.

---

## 4. Literature

### 4.1 Searches done

**(a) Citing works (OpenAlex).**
- Works citing NSV07 (`filter=cites:W2080797741`): 71 returned (cited-by count 74).
- Works citing NS10 (`filter=cites:W2158396684`): 37 returned.
- Titles and abstracts were scanned (61 and 27 have abstracts) for: skeleton, basin, topolog, loop, saddle, local maxim, allocation, gradient flow, graph, Morse, neighbo, realiz/realis, configuration.

The hits are:

| topic | works |
|---|---|
| gravitational allocation | [CPPR10a], [CPPR10b], [HPZ18], [HPZ21]; the bounded-cells allocation paper (2015) |
| maxima and saddle densities | [Abr22] |
| spectrogram geometry (basins of the reassignment field; Voronoi cells of maxima) | the chapters of [Fla18] |
| other | zero/critical-point pairing (random polynomials); "Optimal transport of stationary point processes … gradient flow" (2025; unrelated meaning); "Statistical mechanics of Gaussian fields" (2018); a 2017 survey talk "Topologie des hypersurfaces nodales de fonctions aléatoires gaussiennes"; "Rigidity and tolerance in point processes" (2017) |

None of them treats the topology of the skeleton or the realisability of patches.

**(b) Web searches (topics; outcomes).**

1. *Skeleton or basin-boundary graph of the GEF gradient flow (gravitational allocation; loops, multiple edges, positive probability; 2024–2026).* Only NSV07, NS10 and lecture notes, which restate the question.
2. *Gravitational allocation and gradient flow for random polynomials and the sphere.* [HPZ18] and [HPZ21] contain counts of maxima and allocation distances only. The spherical twin, NSV07 Question 12.6, is also open.
3. *Morse–Smale and gradient-like flows on surfaces (classification and realisation).*
   - Sources: [Pei73], [Fle75], [OS98], [GNP23] (exhaustive realisation of abstract circular schemes), a survey by Kruglov in *Contemporary Mathematics. Fundamental Directions*, and arXiv:2305.00519 (planar graphs of Morse flows on the disc).
   - Every combinatorially admissible gradient-like flow is realised by some smooth flow. So any a.s. restriction for the GEF must come from the analytic constraint ($\Delta U=-2$ off simple logarithmic poles). This is consistent with the reduction C4a.
4. *Harmonic analogue.* For lemniscates, all configurations occur [CP91]; the random lemniscate tree is studied in [EHL20].
5. *Positivity of topological types for random nodal sets.* [SW19], [CS19], [GW16] use the same soft-realisation principle as C3.
6. *Neumann hot spots and mixed problems.*
   - Rauch's conjecture; [BB99], [BW99], [JN00], [AB04], [Miy09], [JM20].
   - [Hat24] (Proc. AMS) and [Hat25] (J. Spectral Theory): mixed eigenfunctions with a small Dirichlet region on convex domains.
   - [BF26], an unrefereed 2026 preprint: torsion on convex curvilinear sectors with a Dirichlet arc, with the hot spot at the Neumann–Neumann vertex.
   - [GHLZ26], an unrefereed 2026 preprint: mixed torsion on right triangles.
   - None treats a point outlet.
7. *Narrow escape / surface Neumann Green function.*
   - [SSH06]: for the disc, the mean first-passage time is maximal at the antipode.
   - [PWPK10]: the regular part $R(x_1;x_1)$ and the optimal outlet location.
   - [HS14]: review.
   - An unrefereed 2026 preprint (arXiv:2610.32829) on narrow escape with deterministic initial conditions.
   - None proves absence of interior critical points of the mean first-passage time for general or convex domains.
8. *Spectrogram geometry.* [Fla18] describes basins of attraction (ascending basins of maxima) and a "double honeycomb" mean model. [Abr22] confirms the densities of maxima and saddles predicted by that model. These are averages and heuristics, with no a.s. restriction and no realisability statement.

### 4.2 Is Question 12.5 still open?

**Yes.** No work in (a) or (b) states an almost-sure topological restriction on finite parts of the skeleton, or a realisation theorem for patches. This agrees with `catalog/openness/C1_random_zeros.md` (block P037-Q6 / P067-Q12, STILL OPEN).

The strongest statements known are in the project's own paper gef-basins:
- Theorem B: a double edge and a loop of $K$ occur with positive probability;
- the a.s. bounds $\deg\ge1$ and bridge degree $\ge3$;
- the remark that the absence of loop saddles would imply $\deg\ge2$.

Theorem B already answers part of the question: loops and 2-edge cuts are not excluded.

### 4.3 Novelty per claim

- **C1.** KNOWN: the basin partition [NSV07, Thm 1.2] and the skeleton's description as a "connected planar graph" ([NSV07, §12.4]; [NS10, §2.2.3]; no proof). NEW AS FAR AS WE CAN TELL: the proof that faces = basins, local finiteness and connectivity. gef-basins states the face correspondence informally and explicitly without proof.
- **C1'.** KNOWN: planar duality [Die17, Prop. 4.6.1], and the Remark "deg 1 $\Rightarrow$ loop saddle" in gef-basins (project). NEW AS FAR AS WE CAN TELL: "degree 1 $\iff$ zero-free loop saddle" and the (Q-a)/(Q-b) split.
- **C1''.** NEW AS FAR AS WE CAN TELL.
- **C3.** Method KNOWN ([NSV07, §9]; [SW19]; [CS19]; [GW16]; gef-basins, subsection "The skeleton"). The patch version is NEW AS FAR AS WE CAN TELL.
- **C4a.** NEW AS FAR AS WE CAN TELL. The object is the narrow-escape mean first-passage time [SSH06], [PWPK10], [HS14]; the question about its interior critical points is not addressed there.
- **C4b.** NEW AS FAR AS WE CAN TELL.
- **Prop. H.** NEW AS FAR AS WE CAN TELL. Method of [Miy09] and [Hat25]; "Neumann convex" is Hatcher's notion. Neither [Hat25] nor [BF26] covers a point outlet.
- **C4d.** The saddle-node unfolding is KNOWN [GH83, §3.4]. The application is NEW AS FAR AS WE CAN TELL.
- **C5a.** NEW AS FAR AS WE CAN TELL. The lattice potentials themselves are classical (Weierstrass $\sigma$ and $\theta_1$).
- **C5b.** Degree $\ge N$ is SUGGESTED in [NSV07, §12.3]: "some lower bound can be extracted from the analysis of perturbations of the polynomial $z^n-1$ similar to the one we did in Section 9". The written proof is NEW AS FAR AS WE CAN TELL. Monogons come from gef-basins Thm B (project).
- **C6.** NEW AS FAR AS WE CAN TELL. It rests on the gef-basins open problem "is $\deg(m)-M(m)$ a.s. the number of bridges at $m$?" (project).

### 4.4 References

- [NSV07] F. Nazarov, M. Sodin, A. Volberg, Transportation to random zeroes by the gradient flow, Geom. Funct. Anal. 17 (2007) 887–935; arXiv:math/0510654.
- [NS10] F. Nazarov, M. Sodin, Random complex zeroes and random nodal lines, Proc. ICM 2010, Vol. III, 1450–1484; arXiv:1003.4237.
- [CPPR10a] S. Chatterjee, R. Peled, Y. Peres, D. Romik, Gravitational allocation to Poisson points, Ann. of Math. 172 (2010) 617–671.
- [CPPR10b] S. Chatterjee, R. Peled, Y. Peres, D. Romik, Phase transitions in gravitational allocation, Geom. Funct. Anal. 20 (2010) 870–917.
- [HPZ18] N. Holden, Y. Peres, A. Zhai, Gravitational allocation on the sphere, Proc. Natl. Acad. Sci. USA 115 (2018) 9666–9671.
- [HPZ21] N. Holden, Y. Peres, A. Zhai, Gravitational allocation for uniform points on the sphere, Ann. Probab. 49 (2021) 287–321.
- [Abr22] L. D. Abreu, Local maxima of white noise spectrograms and Gaussian entire functions, J. Fourier Anal. Appl. 28 (2022).
- [Fla18] P. Flandrin, Explorations in Time-Frequency Analysis, 2018 (chapters "Spectrogram Geometry 1", "Spectrogram Geometry 2", "More on Maxima").
- [Pei73] M. M. Peixoto, On the classification of flows on 2-manifolds, in: Dynamical Systems (Salvador, 1971), 1973, 389–419.
- [Fle75] G. Fleitas, Classification of gradient-like flows on dimensions two and three, Bol. Soc. Brasil. Mat. 6 (1975) 155–183.
- [OS98] A. A. Oshemkov, V. V. Sharko, Classification of Morse–Smale flows on two-dimensional manifolds, Sb. Math. 189 (1998) 1205–1250.
- [GNP23] V. D. Galkin, E. V. Nozdrinova, O. V. Pochinka, Circular Fleitas scheme for gradient-like flows on the surface, Regul. Chaotic Dyn. 28 (2023) 865–877.
- [CP91] F. Catanese, M. Paluszny, Polynomial-lemniscates, trees and braids, Topology 30 (1991) 623–640.
- [EHL20] M. Epstein, B. Hanin, E. Lundberg, The lemniscate tree of a random polynomial, Ann. Inst. Fourier 70 (2020) 1663–1687.
- [SW19] P. Sarnak, I. Wigman, Topologies of nodal sets of random band-limited functions, Comm. Pure Appl. Math. 72 (2019) 275–342.
- [CS19] Y. Canzani, P. Sarnak, Topology and nesting of the zero set components of monochromatic random waves, Comm. Pure Appl. Math. 72 (2019) 343–374.
- [GW16] D. Gayet, J.-Y. Welschinger, Universal components of random nodal sets, Comm. Math. Phys. 347 (2016) 777–797.
- [BB99] R. Bañuelos, K. Burdzy, On the "hot spots" conjecture of J. Rauch, J. Funct. Anal. 164 (1999) 1–33.
- [BW99] K. Burdzy, W. Werner, A counterexample to the "hot spots" conjecture, Ann. of Math. 149 (1999) 309–317.
- [JN00] D. Jerison, N. Nadirashvili, The "hot spots" conjecture for domains with two axes of symmetry, J. Amer. Math. Soc. 13 (2000) 741–772.
- [AB04] R. Atar, K. Burdzy, On Neumann eigenfunctions in lip domains, J. Amer. Math. Soc. 17 (2004) 243–265.
- [Miy09] Y. Miyamoto, The "hot spots" conjecture for a certain class of planar convex domains, J. Math. Phys. 50 (2009) 103530.
- [JM20] C. Judge, S. Mondal, Euclidean triangles have no hot spots, Ann. of Math. 191 (2020) 167–211.
- [Hat24] L. Hatcher, First mixed Laplace eigenfunctions with no hot spots, Proc. Amer. Math. Soc. (2024), doi:10.1090/proc/16939.
- [Hat25] L. Hatcher, A hot spots theorem for the mixed eigenvalue problem with small Dirichlet region, J. Spectral Theory, doi:10.4171/jst/569; arXiv:2409.03908.
- [BF26] D. Bucur, I. Fragalà, Concavity and hot spots in elliptic problems under mixed boundary conditions, arXiv:2606.13029 (unrefereed 2026 preprint).
- [GHLZ26] C. Gui, Y. Hu, Q. Li, C. Zhang, Mixed torsion on right triangles and the Pólya–Szegő monotonicity problem for regular polygons, arXiv:2606.13448 (unrefereed 2026 preprint).
- [SSH06] A. Singer, Z. Schuss, D. Holcman, Narrow escape, Part II: The circular disk, J. Stat. Phys. 122 (2006) 465–489.
- [PWPK10] S. Pillay, M. J. Ward, A. Peirce, T. Kolokolnikov, An asymptotic analysis of the mean first passage time for narrow escape problems. Part I: Two-dimensional domains, Multiscale Model. Simul. 8 (2010) 803–835.
- [HS14] D. Holcman, Z. Schuss, The narrow escape problem, SIAM Rev. 56 (2014) 213–257.
- [Die17] R. Diestel, Graph Theory, 5th ed., 2017, Lemma 4.2.2 and Prop. 4.6.1.
- [GT] D. Gilbarg, N. S. Trudinger, Elliptic Partial Differential Equations of Second Order, Lemma 3.4.
- [Arn] V. I. Arnold, Geometrical Methods in the Theory of Ordinary Differential Equations, Ch. 5 (Poincaré's linearisation theorem).
- [GH83] J. Guckenheimer, P. Holmes, Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields, 1983, §3.4.
- [Per01] L. Perko, Differential Equations and Dynamical Systems, 3rd ed., §4.10.
- [Rud] W. Rudin, Real and Complex Analysis, Thm 13.9.
- Project papers (Curated by Paata Ivanisvili): `paper/gef-basins`, `paper/basin-tails`.

---

## 5. Required fixes (fully specified)

**F1 (C1, §1.1(c)).**
- Prove local finiteness first, as written, and delete "and transversally".
- Replace the connectivity sentence by: "Let $K_1$ be a component of $K$ and $W_1=K_1\cup\bigcup\{B(a):\partial B(a)\subset K_1\}$.
  - $W_1$ is open: for $z\in K_1$, by local finiteness a small disc $D_z$ meets only the edges through $z$. $D_z\setminus K$ is a finite union of sectors, each in a basin $B(a)$ with $z\in\partial B(a)$. $\partial B(a)$ is connected and contains $z$, hence lies in $K_1$, and $D_z\subset W_1$.
  - $W_1$ is closed: a limit point in a basin $B(b)$ forces $B(b)\subset W_1$. A limit point $z\in K$ is a limit of points of $K_1$ (closed), or of points of finitely many basins $B(a)\subset W_1$ with $z\in\partial B(a)\subset K_1$.
  - Hence $W_1=\mathbb C$ and $K=K_1$."

**F2 (C1', §1.2).** After "Conversely (by C1(b))", insert: "Let $e_s$ be a cut edge with sides in $B(a_1),B(a_2)$. $\Gamma'=\partial B(a_1)$ is a finite plane graph, and $B(a_1)$ is one of its faces. If $a_1\neq a_2$, the two faces of $\Gamma'$ at $e_s$ differ, so $e_s$ lies on a cycle of $\Gamma'\subset K$ [Diestel, Lemma 4.2.2(iii)]. Contradiction. (Finiteness of $\Gamma'$ is essential: in the plane graph $\mathbb Z\subset\mathbb R$ every edge is a cut edge with different faces on its two sides.)"

**F3 (C1'', §1.3 Corollary).** Replace "The outer block is nonempty a.s. (`lem:bridge`(ii))" by: "The outer block is nonempty: otherwise all of $K$ would lie in the closed disc bounded by $C$ (edges cannot cross $C$, and $m$ is its only vertex). That disc contains finitely many critical points, while $K$ is infinite and connected (`lem:S0`, C1). The inner block may be empty; then the inside of $C$ is a monogon basin."

**F4 (C2).** None.

**F5 (C3, §4.1).** Insert the routine points R1–R10 of §2.5 of this audit, in particular:
- R1: the boundary of a bounded basin is a finite union of full edges under (S2)–(S4);
- R7: the rotation system plus face/nesting data, or the isotopy along $f_t=g+t(f-g)$, give an orientation-preserving equivalence.

**F6 (C4a, §3.3(iii)).**
- Replace "unimodal boundary values with maximum $s$" by "boundary values $b$ with a unique maximum at $s$ and $b'\neq0$ on $\partial D\setminus\{s,a_0\}$".
- Add the two routine paragraphs of §2.6.2: (1)–(2), the harmonic extension near $a_0$; and (4), the uniform trapping disc $r_1=\min(r_0,1/(2C))$.

**F7 (§3.3(iv)).** Replace "(recentred bridge $g_B$)" by "($g=z-a_0$, $|a_0|=1/\sqrt2$, $D=D(0,1/\sqrt2)$; the recentred $g_B$ is $u+1$, the same family with $|a_0|=1$, and its loop is a loop of $K$)".

**F8 (§3.5).**
- (B) becomes: "some entire function has a nondegenerate loop saddle at a *simple* zero, with zero-free bulb."
- In (B)$\Rightarrow$(C$_{\rm wide}$), replace "which are distinct after a small perturbation" by: "which are distinct: $|z-a_0|^2X$ is real-analytic with linear part $-{\rm Id}$, non-resonant, hence analytically linearisable by a map tangent to the identity (Poincaré), so distinct trajectories have distinct limit directions."

**F9 (§3.5, (C$_{\rm smooth}$)$\Rightarrow$(B)).** Option (a) is the minor fix: it makes the weakened statement VALID. Option (b) would restore the statement as written, but it is new mathematics, so until it is done the claim stays INCOMPLETE.
- **(a)** Replace (C$_{\rm smooth}$) by (C$_{\rm smooth,gen}$): "(C$_{\rm smooth}$) with a nondegenerate critical point of $U_D$ in $D$; moreover every critical point of $U_{\rm ext}$ on $\overline D$ is nondegenerate, and the only saddle connections of $U_{\rm ext}$ in $\overline D$ are the arcs of $\partial D$ between consecutive $b$-critical points." Then delete "perturb $D$ slightly …" and keep the case analysis, which is correct under this hypothesis.
- **(b)** Prove a transversality lemma: "for $D$ as in (C$_{\rm smooth}$) there is a finite-dimensional analytic family of area-preserving perturbations $D_t$, smooth at $a_0$, such that for a.e. small $t$ the potential $U_{D_t}$ satisfies (C$_{\rm gen}$) and keeps an interior nondegenerate critical point." Option (b) is not routine. It needs the shape derivative $\partial_nU'=\partial_\tau(V_nU_\tau)+2V_n$ (plus the outlet term) to produce independent Melnikov functionals.
- Record the corner gap as open (unchanged).

**F10 (constructor §0 item 3, §3.6, §5, §6 row C4a; NOTE ledger C4).**
- §3.6: replace "By §3.5 this lemma $\iff$ a.s. no vertex of degree 1 (Q-a)" by: "By §3.5, the lemma for all (C$_{\rm wide}$) domains implies a.s. no vertex of degree 1. A counterexample satisfying (C$_{\rm smooth,gen}$) implies vertices of degree 1 with positive probability."
- §5: replace "and it fails if the lemma fails for some smooth domain" by "and it fails if the lemma fails for some smooth domain satisfying (C$_{\rm gen}$)".
- §0 item 3: after "a Melnikov sign;" insert "for the converse direction also the genericity step of §3.5 (audit F9);".
- §6 ledger, row C4a: append "+ §3.5 genericity step (converse direction only)" to the status.
- NOTE C4 tag: replace "zero-free case: exact equivalence up to a corner gap" by "zero-free case: lemma $\Rightarrow$ no degree-1 vertices proved modulo routine points (written out in audit_hostile §2.6); converse up to a genericity step and a corner gap".

**F11 (C4b, §3.4).**
- "There is no holomorphic $q\not\equiv0$ near $\overline D$ with (1)–(3)."
- Replace "(strictly, since it is not constant)" by: "If $\Pi_q\equiv0$ then ${\rm Re}\,q'\equiv0$, so $q=icz+d$ is a rigid motion with $Y_q\perp\nabla U$ on $\mathbb C\setminus\mathcal Z_f$. A translation would make $\mathcal Z_f$ contain a line. A rotation would make $U$ radial about $a_0$, i.e. $U=\log r-\frac{r^2}2+$const, whose critical set $r=1$ contains no nondegenerate saddle. Hence $\Pi_q>0$ in $D$."
- Replace "(only $\sigma_1$ goes to $s$)" by "(only the points of $\delta_1\cup\delta_2\subset\partial D$ have $\alpha$-limit $s$)".
- In the Corollary, require $(a_0-c)\cdot e\ge\eta>0$ on the closed sector, and note that for $\theta=\pi$ only $c=a_0$ is admissible.
- Optionally add Prop. H (§3 of this audit) as the convex complement, tagged [proved by the auditor; to be audited].

**F12 (C5a code; cosmetic, conclusions unaffected).**
- `box()`: use `acb(arb(x0).union(arb(x1)), arb(y0).union(arb(y1)))`.
- Root rectangles: round vertex coordinates outward. This means `s` in `cert_square.py`, `e` and `cy` in `cert_hex.py`, and `lz` and `lx` in `cert_tri.py`. For example, use the arb upper bound plus $10^{-12}$; currently $l_z<|Z|$ by $5\cdot10^{-17}$.
- `cert_tri.py`: print RHO and R0 in the output, and state in §4.2 that the stored certificate is `python3 cert_tri.py 0.1 0.2`.
- Mention the independent recheck `code_audit/indep_weierstrass_cert.py`.

**F13 (C4d, §3.5').**
- First bullet: add "for small $t>0$".
- Replace the second bullet by: "If $a_+=a_-$: for small $t>0$ the new saddle is a loop saddle at $a=a_\pm$, with bulb the bounded side of $J=W^{uu}_+(p)\cup W^{uu}_-(p)\cup\{p,a\}$. If that side contains the parabolic sector of $p$ and no zero, the bulb contains $m_{\rm new}$ and §1.3(ii) gives a vertex of degree 1 ($m_{\rm new}$ itself if the bulb contains no other critical point)."
- Replace "Hence the conjecture $\iff$ …" by: "Hence, if a.s. no vertex has degree 1, no entire family has a generic fold of this zero-free parabolic type. The converse is not proved: loop saddles can also arise through saddle-connection bifurcations."
- §6 ledger, row C4d: replace "degree-1 vertex otherwise" by "a loop saddle otherwise, and a degree-1 vertex if moreover the bulb contains the parabolic sector and no zero".

**F14 (NOTE ledger §6 and constructor §0, §6).**
- NOTE row C1'': change the status "[proved] (cA §1.3 Corollary)" to "[proved] (cA §1.3 Corollary, with audit fix F3)".
- NOTE row C5: replace "`cert_tri.py`; unaudited)" by "`cert_tri.py 0.1 0.2`; hostile audit VALID, independently re-certified in `code_audit/`)". Replace "unaudited" by "hostile audit VALID" also in constructor §0 item 4, at the end of the tilings paragraph of §4.2, and in §6 row C5a.
- NOTE row C4: after "a Melnikov sign (cA §3.3, §3.5)" insert "; converse direction also needs a genericity step (audit F9)".
- Add a NOTE row for Prop. H: "convex (more generally Neumann-convex about the critical point) bulbs are impossible | [proved by the hostile auditor, audit_hostile §3; needs audit and blind reconstruction]".
