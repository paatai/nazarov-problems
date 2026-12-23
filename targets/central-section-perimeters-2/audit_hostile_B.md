Curated by Paata Ivanisvili

# Second hostile audit of `constructor_A.md` (N115, Gardner's Problem 7.6, uniqueness)

Tuesday 22 December 2026, times in Pacific time. Audited file: `constructor_A.md`, md5 5dd7358867eaae64d3d3e33e6ea75544 (named in `MAIN_READY.txt`); errata appended at 06:33: Section 8. First version 06:30, final version 06:47.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1(a): an origin-symmetric convex body $K_1\subset\mathbb R^3$, $C^\infty$, positive curvature, and a rotation $U$ with $K_2=UK_1\ne K_1$ and equal perimeters of all central sections | **VALID** |
| Theorem 1(b): the same with $K_1$ a body of revolution and $K_2$ not a body of revolution (so $K_1$, $K_2$ are not congruent) | **VALID** |
| Uncountably many pairs; $K_1,K_2$ arbitrarily close in $C^m$ | **VALID** (a stronger statement holds, F7) |
| The claims of Section 12 (numerics, not used in the proof) | confirmed, one digit to correct (F4) |
| Sheet text (Section 15) | **VALID WITH FIXES** (F1, F2: wording) |
| Novelty | new as far as I can tell |

I found no gap. No step of the proof uses numerics. All fixes in Section 5 concern wording, credits or one printed digit.

**What I read.** `constructor_A.md`, `MAIN_READY.txt`, the sheet N115, the cited sources as far as they are accessible. I did not open `code_A/`, `audit_hostile_A.md`, `AUDIT.md` or any `blind_*` file. All programs in `code_audit_B/` are mine.

## 2. The proof, from the end backwards

**Section 10, Steps 5 and 6 (the two bodies are different).**
(a) $g\in X_n^-$, $g\neq0$, so $\Gamma_\tau+g\ne\Gamma_\tau-g$; $\{\Gamma_\tau-g\le1\}=R_{\pi/n}^{-1}\{\Gamma_\tau+g\le1\}$, because $(\Gamma_\tau+g)\circ R_{\pi/n}=\Gamma_\tau-g$. So the two bodies are congruent but different; this answers the literal question. All functions in $X_n^\pm$, $n$ even, are even on the sphere; so the bodies are origin-symmetric. They are convex with positive curvature, because $\mathcal G$ is open in $C^2$ and $g\to0$ in $C^\infty$.
(b) An axis of revolution of an origin-symmetric body passes through the origin. If $e'\ne\pm e_3$ is an axis of $K_2$, then $R_{2\pi/n}e'\neq\pm e'$ (true for $n\ge4$, false for $n=2$; here $n\in4\mathbb N$), and two axes give $SO(3)$. So $K_2$ would be a ball or a body of revolution about $e_3$, and Lemma 4.2 gives $K_1=K_2$. Correct. So the same body is not counted twice and in (b) the bodies are not congruent.

**Section 10, Steps 1–4 (the other modes).** This is the point where a "change of sign in the mode 4" alone would not be enough: at the same parameter other blocks $\mathcal M_{12},\mathcal M_{20},\dots$ may be singular, and their signs are unknown. The parity argument is correct:
- Only finitely many blocks can be singular on the compact family (Lemma 2.2(ii) and $\|g\|_{-1}\le Cj^{-1}\|g\|_0$ on $\mathcal M_j$).
- The choice $s_0<1$ makes every block $j\in4\mathbb N$, $j\ge8$, invertible at $\tau=0$; so these blocks are singular for finitely many $\tau$ only, and the orders of the zeros are finite. (The family is analytic in $s$ on a neighbourhood of $[0,1]$, because $\mathcal G$ is open and convex.)
- $\sum_i\pi_{i,4}$ is odd, since the same function $\mu_0$ serves as determinant at all $\tau_i$.
- For the largest $n=4(2m+1)$ with odd sum, the sums for $3n,5n,\dots$ are even; so $\sum_i\sum_m\pi_{i,(2m+1)n}$ is odd and some $\tau_i$ has an odd total order. The bordered operator on $X_n^-$ is bijective at $\tau_i$ (each block is, and all but finitely many blocks need no bordering), and $\det S$ is the product. In (b) the block $\mathcal M_0$ is never singular by Lemma 4.2, and the same argument works with all multiples $mn$.

The pair that results need not contain the mode 4, but this is not claimed. The kernel in a mode $j\in4\mathbb N$ is not produced by a symmetry: rotations of the body act in the mode 1, and dilations in the mode 0.

**Section 3 (degree, Nash–Moser).** $D_\varepsilon\mathbf m(\tau,0)=S(\tau)$ with the right sign: differentiation of $F_{\Gamma_\tau}(\mathbf g)=\sum\mathbf m_kf_k$ gives $\mathsf T\dot g+\sum\dot{\mathbf m}_kf_k=0$. If there were no zero on $|\varepsilon|=r$ for $\tau$ between $\tau_-$ and $\tau_+$, the degree would be constant, but it is $\operatorname{sign}\det S(\tau_\pm)$. No simplicity of the kernel is needed; $d$ is arbitrary. Every small $r$ gives a solution with $|(\ell_k(g_r))|=r$, so $g_r\ne0$, and $g_r\to0$ in $C^\infty$ uniformly in $\tau\in[\tau_-,\tau_+]$.
Hamilton's theorems are quoted correctly: II.1.3 (tame spaces; direct summands), II.2 (tame maps), II.3.1.1 (a continuous tame family of inverses of a smooth tame family is smooth tame), III.1.1.1. The hypothesis "the derivative is invertible for all $f$ in a neighbourhood" is satisfied, because $B_\omega$ is invertible for all $\omega$ in a $C^{m_0}$-neighbourhood of $\omega_1$ with the symmetries of $X$, and $\omega$ in (3.2) has them: for $X_n^-$ it is the mean of $\omega_{\Gamma+g}$ and $\omega_{\Gamma-g}$, which $R_{\pi/n}$ exchanges. I recomputed (3.4): commutation with $X^J$ (Lemma 2.3), Lemma 2.2(ii) for the even function $X^Jg$, interpolation of $\|\omega\|_{C^{m_0+k-i}}\|g\|_i$; the loss $\|\omega\|_{C^{m_0+k}}\le C(1+\|g\|_{m_0+k+4})$ is a fixed number of derivatives, and the constants are uniform on $\mathcal U$. Continuity of the inverses follows as stated.

**Proposition 9.3 (index).** Only necessary conditions at the pole are used. This is enough: a solution of $\mathsf Tg+\mu f_c=0$, $\ell(g)=0$ gives $\mathfrak M_{c,\tau,\delta}(\alpha,c^2\mu)=0$, so $\alpha=0$, $\mu=0$, $a=0$; injectivity and index $0$ give bijectivity, and then the solution of $\mathfrak B(g,\mu)=(0,1)$ must satisfy $c^2\mu=\hat\mu(\tau)$. The algebra is right: $I_0I_4-I_2^2=\pi^2/256$, and the last component of $\mathfrak M_\tau^{-1}(0,0,1)$ is $\tau$. In other words, $c^4\det(D_iA_k)\to\frac{\pi^2}{256}\int_0^\infty\psi_\tau A_*dv$.

**Lemma 9.2 ($c\to\infty$).** Rechecked with all error terms. On $v\le V$ the integrand is $(P^{-2}+c^{-2}\psi_\tau)(1+O_V(c^{-2}))$. For $V<v<v_c$ the two regions give $C/V$ and $Cc^{-1}L(c)$; near the corner $v=P=v_c$ one uses $r\ge v_c(P-v_c)+v_c(v_c-v)$ and the factor $v^{-2}\le Cc^{-2}$ from (9.3). The order of the limits ($c\to\infty$ for fixed $V$, then $V\to\infty$; and $\delta\to0$ for fixed $c$) is correct.

**Lemma 9.1, Section 7 (smoothness where the side meets the ends).** The body with exact ends is only $C^{1,1}$ at $v=v_c$, where $G''$ jumps, and $G''=0$ on $[Z,v_c)$. The text does not apply the smooth theory to it. The bodies $\Gamma_{c,\tau,\delta}$ are smooth with $G''>0$, and because $\int e_\delta=\int ve_\delta=0$ they coincide with $\Gamma_{c,\tau}$ for $v\ge v_c+\delta$; so the ends are still parts of the same spheres and Lemma 8.1 stays exact. At $v=Z$ the profile is smooth, since $\psi_\tau\in C^\infty(\mathbb R)$ vanishes for $|v|\ge Z$. At $v=0$ it is an even smooth function. The parameter $\tau$ enters only through $\xi$, which is supported inside $(0,Z)$ and has $\int\xi=\int v\xi=0$; so the family is affine in $\tau$ and the ends do not depend on $\tau$. The majorant in Lemma 9.1 is integrable on $\{v<v_c<P\}$.

**Lemma 8.1 (spherical ends).** Rechecked: $\delta n=\eta/Y$, $\kappa=1/(R_cY)$; $|\mathsf B(X)|=1$; the first coordinate of $\mathsf B(X)$ on the plane is $B/P$; the latitude $v$ goes to the distance $B/v$ from the axis, and $B/v<1$ because $v_c\ge c/R_c>B$; $w_iY^{-2}\sqrt{1-x^2}=x^{2i}$; $\int_0^{2\pi}\cos^{2i}\chi\cos4\chi\,d\chi=0$ exactly for $i=0,1$.

**Section 6.** Lemma 6.1: $\hat\kappa$ is a Stieltjes function as Laplace transform of a completely monotone function; Theorem 7.3 of [SSV12] ($f\in\mathcal{CBF}\Leftrightarrow1/f\in\mathcal S$) and Theorem 6.2 ($f\in\mathcal{CBF}\Leftrightarrow f(\lambda)/\lambda\in\mathcal S$) are quoted correctly. (6.1), (6.2) and Lemma 6.2 are right.
Lemma 6.3: I rechecked each term. The kernel of the part $t\ge\tau_0$ is $\kappa+r^{-1/2}\varphi_t$, so (6.4) follows from Lemma 6.2 for each $t$. The constants depend only on $Z$ and $C_0$: on the long side $c^{-2}r\le4$ is used for $v<Z$, where $G''\ne0$, and (H2) is needed only for $v\ge Z$. The final inequality $M\le CL(t_0)^2+C(M+t_0)(t_0^{-1}L(t_0)^2+\epsilon)$ closes, because $M<\infty$ on $[t_0,\sigma_1]$.
Lemma 6.4: (6.7) and Abel's formula $W=C_W\hat\kappa^6$ are right; $\hat\kappa(0)=2$, so $W(0+)=64C_W\ne0$, while $\mathsf m\equiv0$ would give $W(0+)=0$. From the behaviour at $\lambda\to\infty$ one finds $C_W=-1/(8\pi^2)$ for the basis with data $(1,0),(0,1)$. The change of sign of $A_*$ follows from $\int A_*=0$, not from numerics.

**Section 5.** The operator $J_M$, the cancellations before (5.2) (indicial roots $\frac32,\frac52$; no logarithm) and the fixed point argument are right. The solution space is two-dimensional, and a smooth even $a$ has data.

**Section 4.** Lemma 4.1 rederived by hand. Lemma 4.2 is right.

**Section 2.** The principal symbol of $R^{-1}\mathsf T_\omega$ on even functions is $\omega(\theta,\eta)$ with $\eta\perp\xi$; it is positive for positive $\omega$; the operator is elliptic of order $0$. The index is $0$ on every invariant summand along $(1-s)+s\omega$. The kernel is finite-dimensional and smooth.

**Section 1.** (1.1), Lemma 1.1 rederived.

## 3. The attack points of the task

| Point | Result |
|---|---|
| Fredholm property and kernel of the weighted transform | correct; index 0 on each block |
| Smoothness of the family, junction of side and ends | correct; smoothing with two moment conditions, $c$ fixed first, then $\delta$ |
| Change of sign | proved without numerics; confirmed independently in three ways (Section 4) |
| Simplicity of the kernel | not needed; the degree argument allows any dimension and singular blocks of other modes |
| Tame estimates | correct; the quoted theorems have exactly the used hypotheses |
| Convexity and symmetry | correct, by $C^2$-smallness of $g$ |
| Are the two bodies different? | yes; in (a) congruent but different, in (b) not congruent |

## 4. Independent computations (`code_audit_B/`)

1. `identities_B.py`. Lemma 4.1 against difference quotients of the arc length: agreement $10^{-12}$ (relative to $10^{-3}$–$1$). Lemma 8.1 for three spheres and random functions $a$ of linear growth: the moments $i=0,1$ are below $2\cdot10^{-13}$, the moment $i=2$ is of size $10^{-1}$. The cancellations of Section 5 symbolically.
2. `cylinder_B.py`. The infinite cylinder by direct collocation and, without any Volterra equation, by the ODE (6.7): $\mathsf m(A_{(1,0)})=0.8767$, $\mathsf m(A_{(0,1)})=0.3524$ in both ways; $W/\hat\kappa^6=-0.0126651480=-1/(8\pi^2)$; $\int v^2A_*=-0.8102$ (up to $v=80$; exact value $-8/\pi^2=-0.8106$); one change of sign of $A_*$, at $v=0.815$; $v^3a(v)$ is bounded.
3. `longbody_B.py`. $c^2D_iA_k$ for exact spherical ends, $c=6,12,24,48$: convergence to the limit of Lemma 9.2. With the profile of Section 12 the determinant vanishes at $w=0.6087,\,0.8587,\,0.9041,\,0.9149$; the limit is $0.9185$. `decay_B.py`: the weighted norms $\sup_{v\le v_c}(1+v)^2|a^0(v)|$ of (9.3) stay between $1.17$ and $2.29$ for $6\le c\le96$, so the constant in Lemma 6.3 does not depend on the length.
4. `capsule_block_B.py`. End-to-end test of Sections 8 and 9: the determinant of the full mode-4 block on the sphere (Galerkin method, no condition at the pole) changes sign at $w=0.6087$ for $c=6$ and at $w=0.8587$ for $c=12$, the same four digits as in item 3.
5. `pairs_B.py`. A different family, $\Gamma_a=(\rho^2+e^2z^2)^{1/2}+(z^2/L^2+a^2\rho^2)^{1/2}$. For $L=6$, $e=0.08$ the mode-4 block is singular at $a_0=0.103605549428$ (stable to 12 digits for degrees $100$ and $120$); the blocks $8$ and $12$ are not singular. Newton's method for the full nonlinear equation gives

| pair | $a$ | $\max\lvert g\rvert/\Gamma_a$ | perimeters | max. difference in 340 random planes | the same for the first-order perturbation (40 planes) | smallest eigenvalue of $D^2\Gamma$ on the tangent planes |
|---|---|---|---|---|---|---|
| type (a) | 0.103593776889 | $3.1\cdot10^{-3}$ | 5.70–16.86 | $4.2\cdot10^{-13}$ | $2.7\cdot10^{-6}$ | 0.083 |
| type (b) | 0.103956087717 | $3.3\cdot10^{-3}$ | 5.70–16.86 | $1.5\cdot10^{-12}$ | $3.5\cdot10^{-4}$ | 0.082 |

   The test evaluates the bodies with other formulas and other grids, and the lengths in two ways (spectral derivative; chords with extrapolation). `convexity_B.py` computes the last column on a grid of the sphere: all bodies of the two pairs have positive curvature.
6. `text_family_B.py`. The example of Section 12: $a_0=0.1554205917$ (text: $0.15542059$); a pair at $a=0.15557621$ with $\max|h|=3.1\cdot10^{-3}$, mode sizes $3.0\cdot10^{-3},\,9.3\cdot10^{-5},\,5.8\cdot10^{-6},\,5.8\cdot10^{-7},\,7.2\cdot10^{-8}$ as in the text; perimeters equal up to $4\cdot10^{-11}$.

## 5. Findings

No FATAL and no MAJOR finding. All of the following are MINOR; none concerns the proof of Theorem 1.

- **F1 (sheet text, "Idea").** "If the determinant of one block changes sign along a path of bodies of revolution, then $\mathrm{per}_{\Gamma+g}=\mathrm{per}_{\Gamma-g}$ has small solutions $g\ne0$ near some body of the path": for an arbitrary path this is not proved, because another block with an odd multiple of $j$ could be singular along the whole path. The proof first changes the path a little (Section 10, Step 2). Write "then, after a small change of the path, …".
- **F2 (sheet text, "Remaining").** The source adds that the question is open "even in a small neighborhood of the unit ball", and the present sheet lists this. The bodies of Theorem 1 are long. Add: "The bodies constructed here are far from the ball. Uniqueness for convex bodies that are only Hausdorff-close to the ball remains open."
- **F3 (Section 11, item 3, and Section 13).** "Origin-symmetric polytopes are determined by the perimeters": the theorem of [Yas10] is uniqueness **within the class** of origin-symmetric convex polytopes. For [HNRZ] the sources differ: [RYZ13] and Gardner's update say "solved in the class of $C^1$ star bodies of revolution", [Yas10] says that the case in which one body is the ball was solved in this class. Use the wording of [RYZ13], as the sheet does. (With Lemma 4.2 two bodies of revolution are determined also if their axes are different: then the perimeter function is invariant under $SO(3)$, so it is constant, and both bodies are equal to the ball with the same perimeters.)
- **F4 (Section 12).** $\mathsf m(A_{(1,0)})=0.8767$, not $0.8762$.
- **F5 (Section 13).** Add the recent related preprint "What maximal section perimeters fail to determine" (Zenodo, 7 December 2026, doi 10.5281/zenodo.24913750): perimeters of maximal, not central, sections near the ball, by a weighted circle transform and the Nash–Moser theorem. It does not treat central sections, but it uses the same tools for perimeters.
- **F6 (Section 10, Step 2).** Say that $s\mapsto\Gamma_{s,\tau}$ is in $\mathcal G_{\rm rev}$ for $s$ in an open interval that contains $[0,1]$; this is needed for "finitely many $s\in[0,1]$" and is clear, since $\mathcal G$ is open.
- **F7 (Theorem 1, last sentence).** "Uncountably many such pairs" is trivial by dilation ($\lambda K_1,\lambda K_2$). The proof gives more: **no two of the pairs $(K_1,K_2)$ obtained for different $r$ are homothetic.** Indeed $\Gamma_\tau(e_3)$ does not depend on $\tau$, because the ends do not. If the gauge functions of the pairs for $r$ and $r'$ differ by a factor $\lambda$, then $\lambda\Gamma_\tau=\Gamma_{\tau'}$ (in (a) take the mean of the two gauge functions, in (b) the gauge function of the body of revolution); so $\lambda=1$, $g_{r'}=\pm g_r$ and $r=r'$. Say this in the theorem.

*Optional remarks (not needed for correctness).*
- O1. Lemma 2.2: one sentence that the symbol seminorms of $e^{-i\pi\Lambda/2}Y_\alpha e^{i\pi\Lambda/2}$ grow at most polynomially in $l_\alpha$, so that the series converges in the operators of order $0$.
- O2. Lemmas 2.1 and 2.2: an explicit even extension is $\tilde\omega(u,\theta)=\omega(\theta',u\times\theta')\,\chi(u\cdot\theta)$, $\theta'$ the normalized projection of $\theta$ to $u^\perp$, $\chi$ an even cut-off.
- O3. All bounds in Section 9 hold for complex $\tau$ in a neighbourhood of $[-\tau_*,\tau_*]$, because $\psi_\tau$ enters linearly and only for $v<Z$. So $\hat\mu\to\tau$ also in $C^1$, and for large $c$ and small $\delta$ the block $\mathcal M_4$ is singular for exactly one $\tau$, with a one-dimensional kernel and a simple zero of $\mu$. The parity argument is then needed only because of the other blocks.

## 6. Literature

Searches on 22 December 2026: arXiv listing queries, Crossref, OpenAlex (works citing [Yas10], [RY13], [RYZ13], [ANRY23]), Zenodo, one further preprint listing (metric geometry), web. Gardner's update, Version 3.0 (14 September 2026), says of Problem 7.6: "The problem as stated, in all its versions, is still open." A public problem list with machine-generated remarks (AIM Problem 20) has only a local statement for finitely many harmonics near the ball. The Zenodo preprint of F5 concerns maximal sections. I found no earlier counterexample with central symmetry. The bibliographic data in Section 13 are correct (checked with Crossref). [RYZ13, Question 1] is quoted correctly ($n=3$, $k=2$, $i=1$).

**Verdict:** Theorem 1 is new as far as I can tell. It answers the question of the sheet (two convex bodies). The case in which one body is a ball is not touched.

## 7. Wording that I accept for the sheet

> **Answer: no.** (a) There are an origin-symmetric convex body $K_1\subset\mathbb R^3$ with $C^\infty$ boundary of positive curvature and a rotation $U$ with $K_2:=UK_1\ne K_1$ such that $K_1\cap u^\perp$ and $K_2\cap u^\perp$ have equal perimeters for every $u\in S^2$. (b) There are such bodies $K_1$, $K_2$ that are not congruent: $K_1$ is a body of revolution and $K_2$ is not. In both cases there are uncountably many pairs, no two of them homothetic, and $K_1,K_2$ can be chosen arbitrarily close to each other in $C^m$ for every $m$.
>
> *Remaining.* The case in which one of the bodies is a ball (N114) is open. The bodies constructed here are far from the ball; uniqueness holds $C^2$-near the ball (statement (i)) and is open for convex bodies that are only Hausdorff-close to it.

The "Idea" of Section 15 is correct with F1.

## 8. The errata appended to the file at 06:33

When this report was complete (06:46), I noticed that `constructor_A.md` had a new section "Errata after the audit" (now md5 fc09eb04138bbc0236feb6e4db0fd3e3; its first 460 lines are the audited text, byte for byte, md5 5dd73588…). Through it I learned points of the first audit, but only after the verdicts and findings above were written. I checked its twelve points; all are correct.

- Points 1, 3, 10, 11, 12 settle O1, F6, F4, F5 with the second half of F3, and F2.
- Point 2 (continuity of the inverses), 4 (axis through the centroid), 5, 6 (what "$c$ large" includes), 9: correct clarifications. Point 7: correct; the jump of $G''$ at $v_c$ has a size that depends on $c$, so the change in $L^1$ is $O_c(\delta)$.
- Point 8 is correct and useful: **(a) follows from (b).** For $K_1$, $K_2$ as in (b), $\mathrm{per}(K_2\cap(R_\beta u)^\perp)=\mathrm{per}(K_1\cap(R_\beta u)^\perp)=\mathrm{per}(K_1\cap u^\perp)=\mathrm{per}(K_2\cap u^\perp)$, so $K_2$ and $R_\beta^{-1}K_2$ have equal perimeters for every $\beta$, and they are different for some $\beta$. So Step 5 of Section 10 and the spaces $X_n^-$ can be omitted. F7 remains true for these pairs: if $K_2(r')=\lambda K_2(r)$, then $K_1(r')$ and $\lambda K_1(r)$ have equal perimeters, so they are equal by Lemma 4.2, and $\lambda=1$, $r=r'$ as before.

**Still to do (all MINOR):** F1 (sheet, "Idea": "after a small change of the path"), the first half of F3 (polytopes: "within the class of origin-symmetric convex polytopes"), F7 ("no two of them homothetic", since uncountably many pairs are trivial by dilation).
