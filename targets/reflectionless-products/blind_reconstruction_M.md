# Blind reconstruction M (thirteenth pass, level 1) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 (statements only). Statements: `blind_statements_M.md`, R1–R6. Paper: `paper/reflectionless-products/main.tex`,
version 10 (numbers below are those of the compiled `main.pdf`).

## Verdicts

| Statement | Verdict |
|---|---|
| R1 (straddle bounds everywhere) | **PROVED** |
| R2(a) (a periodic $k$-reflectionless $\nu$ minimizes $\mathcal I_\nu$) | **PROVED** |
| R2(b) (reflectionless $\iff$ $\mathrm{id}$ minimizes $\mathcal I_\nu$) | **PROVED** |
| R3 (minimizers $=$ maps with $T-\mathrm{id}$ constant $\nu$-a.e.) | **PROVED** |
| R4(a) (discrete approximation keeping the first $n$ atoms) | **PROVED** (as stated; moreover the images of the first $n$ atoms converge to the atoms, §5) |
| R4(b) (PLG$(2M/\kappa_\beta^2)$, (H1), $\nu_{\rm na}\le(2M/\kappa_\beta^2)m_1$) | **PROVED** |
| R5(a) (gap next to an atom) | **PROVED** |
| R5(b) (summed gap law) | **PROVED** |
| R5(c) (length of the complement of the support) | **PROVED** (in fact with $2\kappa_\beta^2$ in place of $\kappa_\beta^2$; Remark 7.1) |
| R6(a) ($P$-periodic version) | **PROVED** |
| R6(b) (statement in $\mathbb R^d$) | **PROVED** (if the last coordinate of the rotated $v$ is negative, $P$ means its absolute value) |
| R6(c) ((H1-loc) and singular part purely atomic, periodic case) | **PROVED** |

No statement is false, and no correction is needed. The parenthetical precision in R6(b) (sign of the last coordinate) is a
reading of the wording, not a change of the mathematics.

## Black boxes used (all unmarked in version 10)

* Lemma 3.6 (the periodic kernel $\Phi_1$): $\Phi_1$ is odd, $1$-periodic, vanishes on $\mathbb Z$ and at $\frac12$,
  $\Phi_1>0$ on $(0,\frac12)$ (part (iii)).
* Lemma 2.5(b) is not used directly. Remark 3.8 (translations and dilations preserve $k$-reflectionlessness) is used in R4 and
  R6; its two-line proof is recalled in §8 for completeness.
* Lemma 15.1 (the periodic potential $\mathcal V$): continuous, even, bounded; $C^1$ on $\mathbb R\setminus\mathbb Z$ with
  $\mathcal V'=-\Phi_1$; bound (15.2) $|\Phi_1(z)|\le2|z|_{\mathbb Z}^{-\beta}+C_0$; strictly convex on $[0,1]$. **Not used as a black box:**
  the step of its proof marked ‡ (periodicity of $\mathcal V$); I reprove it in §1.
* Lemma 15.5 (rearrangements; existence of minimizers; $\mathcal I(T+c)=\mathcal I(T)$; push-forward is $1$-periodic with the same mass
  per period).
* Proposition 15.6 (minimizers are reflectionless), for $\nu_\star=\nu$ (R2(b)) and for finite discrete reference measures (R4).
* Lemma 15.7 (no merging), for finite discrete reference measures (R4).
* Proposition 16.2 (straddle characterization), only the implication (a)$\Rightarrow$(c): $X_\nu=\mathcal E_\nu$ ($=\mathcal W_\nu$)
  Lebesgue-a.e. for $k$-reflectionless $\nu$. (Its proof uses the proof of Lemma 15.4, which has one step marked ‡; I checked that
  step: for $m\ge N+R_1$, $j\in\Lambda_m$ gives $j\le N-1-m\le-R_1-1$ and $j+m\ge m-N\ge R_1$; for $m\le-(N+R_1)$, $j\ge-N-m\ge R_1$ and
  $j+m\le N-1+m\le-R_1-1$; so the sum vanishes, as claimed.)
* Lemma 16.5 (PLG $\Rightarrow$ (H1) and $\nu_{\rm na}\le Mm_1$), Lemma 16.7 (discrete approximation), Lemma 16.8 (PLG passes to the
  limit; I also repeat its three-line proof since I apply it to a translated sequence).
* Corollary 17.17 (gap law (DG$_{2\kappa_\beta^2}$) for every $1$-periodic $k$-reflectionless measure with finitely many atoms per
  period and no other mass).
* Theorem A and Remark 2.9(b),(c) (rigid motions; translation-invariant measures are products) — for R6(b).

Not used: Lemma 15.10 (†, uniqueness), Remark 16.4 (†, straddle bounds), Theorem 15.12 (†), Theorem 16.12 (only its *proof idea*
for the discretization $\mu_n$ is repeated, with full details, since Theorem 16.12(a) assumes (1.7) and $\mu\ne0$, which our $\nu$
need not satisfy), Theorem 17.18, Theorem IP$^*$ (only inside the black box Lemma 15.7). No statement assumes (H1).

## Files read

`targets/ROLES.md`; `targets/reflectionless-products/blind_statements_M.md`; `paper/reflectionless-products/main.tex` (§1.1–1.3
definitions and Theorem A; the §1 subsections "Nowhere dense supports" (Theorem ND), "Method", "Scope", "Verification" (for the
markers), "Organization"; §2 reduction; §3 tools; §15 entire; §16 entire; §17 opening, Lemma 17.1,
Lemma 17.2–Cor 17.6 statements, Theorem 17.16, Corollary 17.17, Theorem 17.18, Remark 17.19; §18 statement of (H1-loc));
`main.pdf` (via `pdftotext`, only to read the numbering); `constructor_K.md` lines 85–145 (only to fix the conventions for
$X^\pm$: $\Lambda=(l,r)$, $\Lambda^+=[l,r)$, $\Lambda^-=(l,r]$). I did not open `constructor_M.md`, `code_M/`, `audit_hostile_M.md`,
`AUDIT.md`, `NOTE.md`, `STATE.md` or anything about the thirteenth pass. I did not read `constructor_J/L.md` or
`blind_reconstruction_K/L.md` (not needed).

Scratch code: `code_blind_M/check_R1_R2.py` (+ `.out`): on six discrete equilibria and random $T\in\mathcal T$ with jumps at the
atoms, the first equality in (2.4) below (which rests on (2.3)) holds to $10^{-15}$, $X,X^\pm\le\mathcal W$ holds to the solver accuracy $5\cdot10^{-7}$,
and $\mathcal I(T)\ge\mathcal I(\mathrm{id})$. (For discrete equilibria $X^\pm(a)=\mathcal W$ at every atom, so these runs test the
identity, not the slack in the inequality.) `code_blind_M/check_R2_lebesgue.py` (+ `.out`): for $\nu=m_1$ (midpoint rule,
i.e. the equally spaced $1200$-point equilibrium) and $40$ random $T\in\mathcal T$ with jumps, flat pieces and a Cantor part,
$\beta\in\{0.3,0.6,0.9\}$, the minimum of $\mathcal I(T)-\mathcal I(\mathrm{id})$ is $\ge4.5\cdot10^{-4}>0$. Numerics are evidence only;
no proof uses them.

---

## 0. Conventions

$\mathbb T=\mathbb R/\mathbb Z$, $|z|_{\mathbb Z}=\operatorname{dist}(z,\mathbb Z)$; a $1$-periodic locally finite measure is identified with the finite
measure it induces on $\mathbb T$. For $u,v\in\mathbb T$ let $\delta(u,v)=|u-v|_{\mathbb Z}\in[0,\frac12]$. If $0<\delta<\frac12$, the open short
arc is $\Lambda(u,v)=(l,r)$ in the positive orientation: $\{l,r\}=\{u,v\}$, and for a lift $\tilde l\in\mathbb R$ of $l$, $\tilde r=\tilde l+\delta$ is
a lift of $r$. Put $\Lambda^+(u,v)=[l,r)$, $\Lambda^-(u,v)=(l,r]$. If $\delta\in\{0,\frac12\}$, $\Lambda=\Lambda^\pm=\emptyset$. Over ordered pairs,
$$X(p)=\iint_{\mathbb T^2}|\Phi_1(u-v)|\mathbf 1_{\Lambda(u,v)}(p)\,d\nu(u)d\nu(v),\qquad X^\pm(p)=\text{same with }\Lambda^\pm,\qquad
\mathcal W_\nu=\iint_{\mathbb T^2}|\Phi_1(u-v)|\,|u-v|_{\mathbb Z}\,d\nu\,d\nu .$$
By Lemma 3.6, $|\Phi_1(u-v)|=\Phi_1(\delta(u,v))$ (odd, $1$-periodic, $\ge0$ on $[0,\frac12]$), and $\Phi_1(\delta)=0$ for $\delta\in\{0,\frac12\}$.
By (15.2), $0\le\Phi_1(\delta)\delta\le2+C_0$, so $\mathcal W_\nu\le(2+C_0)M^2<\infty$; by Tonelli, $\int_{\mathbb T}X=\mathcal W_\nu$ (this is the
"mean" in the statement, $=\mathcal E_\nu$ of Proposition 16.2). The sets $\{(u,v,p):p\in\Lambda^{(\pm)}(u,v)\}\subset\mathbb T^3$ are Borel (on
each of finitely many pieces of $[0,1)^3$ they are defined by strict/non-strict inequalities between affine functions of the
coordinates), so $X,X^\pm:\mathbb T\to[0,\infty]$ are Borel. Which half-open arc is called "$+$" is immaterial: R1 asserts both bounds.

## 1. Facts about $\mathcal V$ used below (Lemma 15.1 and one reproved step)

(V1) $\mathcal V$ is continuous, even and bounded on $\mathbb R$, of class $C^1$ on $\mathbb R\setminus\mathbb Z$ with $\mathcal V'=-\Phi_1$, and strictly
convex on $[0,1]$ (Lemma 15.1).

(V2) $\mathcal V$ is $1$-periodic. *Proof (replacing the ‡ step).* $h(z)=\mathcal V(z+1)-\mathcal V(z)$ is continuous on $\mathbb R$; on each interval
$(j,j+1)$ it is differentiable with $h'(z)=-\Phi_1(z+1)+\Phi_1(z)=0$ ($\Phi_1$ is $1$-periodic). So $h$ is constant on each $[j,j+1]$
(continuity at the endpoints), hence constant on $\mathbb R$; and $h(-\frac12)=\mathcal V(\frac12)-\mathcal V(-\frac12)=0$ by evenness. $\square$

(V3) *Tangent line.* For $\delta\in(0,\frac12]$ and $\Delta\in[0,1]$:
$$\mathcal V(\Delta)-\mathcal V(\delta)\ \ge\ -\Phi_1(\delta)(\Delta-\delta),\qquad\text{with equality iff }\Delta=\delta. \tag{1.1}$$
*Proof.* $\mathcal V$ is convex on $[0,1]$ and differentiable at the interior point $\delta$ with $\mathcal V'(\delta)=-\Phi_1(\delta)$, so the
tangent line at $\delta$ lies below the graph on $[0,1]$. If equality held at some $\Delta\neq\delta$, the convex function
$\mathcal V-(\text{tangent line})\ge0$ would vanish at $\delta$ and $\Delta$, hence on the segment between them, so $\mathcal V$ would be affine
there, contradicting strict convexity. $\square$

## 2. R1 — PROVED

**Claim.** If $\nu\ne0$ is $1$-periodic, locally finite and $k$-reflectionless, then $X(p)\le\mathcal W_\nu$, $X^+(p)\le\mathcal W_\nu$,
$X^-(p)\le\mathcal W_\nu$ for every $p\in\mathbb T$.

*Proof.* By Proposition 16.2, (a)$\Rightarrow$(c), the Borel set $G=\{p:X(p)=\mathcal W_\nu\}$ has full Lebesgue measure in $\mathbb T$. Hence
every nonempty open arc, in particular every arc $(p,p+\varepsilon)$ and $(p-\varepsilon,p)$, contains points of $G$.

Fix $(u,v)$. Since $\Lambda(u,v)$ is open, for every sequence $p_k\to p$ we have
$\mathbf 1_{\Lambda(u,v)}(p)\le\liminf_k\mathbf 1_{\Lambda(u,v)}(p_k)$. If $p_k\downarrow p$ with $p_k\neq p$ (i.e. $p_k\in(p,p+\varepsilon_k)$,
$\varepsilon_k\to0$), then also $\mathbf 1_{\Lambda^+(u,v)}(p)\le\liminf_k\mathbf 1_{\Lambda(u,v)}(p_k)$: if $p\in[l,r)$, then for $k$ large
$p_k\in(l,r)$, because $p_k$ lies strictly to the right of $p\ge l$ and within distance $\varepsilon_k<r-p$ of $p$. Symmetrically, if
$p_k\uparrow p$, $p_k\neq p$, then $\mathbf 1_{\Lambda^-(u,v)}(p)\le\liminf_k\mathbf 1_{\Lambda(u,v)}(p_k)$. (For $\delta\in\{0,\frac12\}$ all
indicators vanish.)

Choose $p_k\in G$ with $p_k\to p$ (resp. $p_k\in G\cap(p,p+\frac1k)$, resp. $p_k\in G\cap(p-\frac1k,p)$). Multiplying by the nonnegative
$|\Phi_1(u-v)|$ and applying Fatou's lemma on $(\mathbb T^2,\nu\otimes\nu)$:
$$X(p)\le\liminf_kX(p_k)=\mathcal W_\nu,\qquad X^+(p)\le\liminf_kX(p_k)=\mathcal W_\nu,\qquad X^-(p)\le\liminf_kX(p_k)=\mathcal W_\nu.\qquad\square$$

## 3. R2(a) — PROVED (the main argument)

**Claim.** $\mathcal I_\nu(T)\ge\mathcal I_\nu(\mathrm{id})$ for every $T\in\mathcal T$.

Fix $T\in\mathcal T$. Throughout, $T$ may have jumps (also at atoms of $\nu$), and may be constant on intervals.

**Step 1 (the energy on the circle).** For $u,v\in\mathbb T$ define the *increment of $T$ along the short arc*:
$\Delta_T(u,v)=T(\tilde r)-T(\tilde l)$ if $0<\delta(u,v)<\frac12$ (independent of the lift, since $T(x+1)=T(x)+1$); $\Delta_T(u,u)=0$;
and for $\delta=\frac12$, $\Delta_T(u,v)=T(\tilde u)-T(\tilde v)$ with lifts $\tilde v<\tilde u<\tilde v+1$. Since $T$ is nondecreasing and
$\tilde r<\tilde l+1$, $0\le\Delta_T\le T(\tilde l+1)-T(\tilde l)=1$; and $\Delta_{\mathrm{id}}=\delta$.

*Claim:* for $x,y\in[0,1)$ with classes $u,v$, $\mathcal V(T(x)-T(y))=\mathcal V(\Delta_T(u,v))$. Indeed, by (V1),(V2) $\mathcal V$ is even and
$1$-periodic. If $0<x-y<\frac12$: $\tilde l=y$, $\tilde r=x$, $\Delta_T=T(x)-T(y)$. If $\frac12<x-y<1$: the short arc runs from $x$ to $y+1$,
$\Delta_T=T(y+1)-T(x)=1-(T(x)-T(y))$, and $\mathcal V(1-z)=\mathcal V(z)$. The cases $y>x$ follow by evenness, $x=y$ is trivial, and for
$|x-y|=\frac12$ one gets $z$ or $z+1$ with $z=T(x)-T(y)$. The function $(x,y)\mapsto\Delta_T$ is Borel on $[0,1)^2$ (piecewise
compositions of the Borel function $T$ with affine maps). Hence
$$\mathcal I_\nu(T)=\tfrac12\iint_{\mathbb T^2}\mathcal V(\Delta_T)\,d\nu\,d\nu,\qquad \mathcal I_\nu(\mathrm{id})=\tfrac12\iint_{\mathbb T^2}\mathcal V(\delta)\,d\nu\,d\nu. \tag{2.1}$$

**Step 2 (pairwise tangent inequality).** By (1.1) with $\delta=\delta(u,v)$, $\Delta=\Delta_T(u,v)$ (and trivially if $u=v$, where both
sides vanish since $\Phi_1(0)=0$), for every $(u,v)\in\mathbb T^2$:
$$\mathcal V(\Delta_T)-\mathcal V(\delta)\ \ge\ \Phi_1(\delta)\,\delta-\Phi_1(\delta)\,\Delta_T . \tag{2.2}$$
Both $\Phi_1(\delta)\delta$ and $\Phi_1(\delta)\Delta_T$ are nonnegative Borel functions ($\delta\in[0,\frac12]$, $\Delta_T\ge0$), and
$\iint\Phi_1(\delta)\delta\,d\nu\,d\nu=\mathcal W_\nu<\infty$ (§0).

**Step 3 (the Stieltjes measure of $T$, with its jumps split into a left and a right part).** Let $\mu_T$ be the Lebesgue–Stieltjes
measure of the right-continuous function $x\mapsto T(x+)$: $\mu_T((a,b))=T(b-)-T(a+)$ for $a<b$. It is $1$-periodic with
$\mu_T([0,1))=T(1-)-T(0-)=1$. For every $p$ put $j^-(p)=T(p)-T(p-)\ge0$ and $j^+(p)=T(p+)-T(p)\ge0$; they vanish outside the countable
set of discontinuities, and $\mu_T(\{p\})=j^-(p)+j^+(p)$. Define the $1$-periodic measures
$$\mu^-=\sum_pj^-(p)\delta_p,\qquad\mu^+=\sum_pj^+(p)\delta_p,\qquad\mu_c=\mu_T-\mu^--\mu^+\ \ (\ge0,\ \text{no atoms}).$$
For $a<b$:
$$T(b)-T(a)=[T(b)-T(b-)]+[T(b-)-T(a+)]+[T(a+)-T(a)]=j^-(b)+\mu_T((a,b))+j^+(a)=\mu_c((a,b))+\mu^-((a,b])+\mu^+([a,b)).$$
Apply this with $a=\tilde l$, $b=\tilde r$, $b-a=\delta<\frac12$ (so $[a,b]$ projects injectively to $\mathbb T$). With the measures viewed on
$\mathbb T$, for every $(u,v)$ with $0<\delta(u,v)<\frac12$:
$$\Delta_T(u,v)=\mu_c(\Lambda(u,v))+\mu^+(\Lambda^+(u,v))+\mu^-(\Lambda^-(u,v)). \tag{2.3}$$
This is exactly where jumps of $T$ at an endpoint of the arc are counted: a jump at the left end $l$ contributes only its right
part $j^+(l)$, a jump at the right end $r$ only its left part $j^-(r)$, and a jump strictly inside contributes fully.

**Step 4 (Tonelli and R1).** For $\delta\in\{0,\frac12\}$, $\Phi_1(\delta)=0$. So by (2.3), Tonelli's theorem on
$\mathbb T^2\times\mathbb T$ (nonnegative Borel integrands; §0), and R1:
$$\iint_{\mathbb T^2}\Phi_1(\delta)\Delta_T\,d\nu\,d\nu=\int_{\mathbb T}X\,d\mu_c+\int_{\mathbb T}X^+\,d\mu^++\int_{\mathbb T}X^-\,d\mu^-\ \le\ \mathcal W_\nu\bigl(\mu_c+\mu^++\mu^-\bigr)(\mathbb T)=\mathcal W_\nu. \tag{2.4}$$
Here it matters that R1 holds at *every* point: $\mu_c$ may be singular continuous (e.g. $T$ a Cantor function), and $\mu^\pm$ sit at
the jump points of $T$, which may be atoms of $\nu$ — at an atom $a$, $X^\pm(a)$ exceeds $X(a)$ by the interactions of $a$ with the
mass on one side, and R1 controls exactly these.

**Step 5 (conclusion).** Integrating (2.2) against $\nu\otimes\nu$ (left side bounded; right side a difference of two integrable
nonnegative functions by §0 and (2.4)) and using (2.1):
$$\mathcal I_\nu(T)-\mathcal I_\nu(\mathrm{id})\ \ge\ \tfrac12\Bigl[\mathcal W_\nu-\iint\Phi_1(\delta)\Delta_T\,d\nu\,d\nu\Bigr]\ \ge0.\qquad\square \tag{2.5}$$

*Remarks.* (i) No (H1), no structure of $\nu$ and no regularity of $T$ is used; the only input about $\nu$ is R1, i.e.
Proposition 16.2 plus lower semicontinuity. (ii) The proof gives the exact decomposition
$\mathcal I_\nu(T)-\mathcal I_\nu(\mathrm{id})=\frac12\iint B_T\,d\nu\,d\nu+\frac12\bigl[\int(\mathcal W-X)d\mu_c+\int(\mathcal W-X^+)d\mu^++\int(\mathcal W-X^-)d\mu^-\bigr]$
with $B_T=\mathcal V(\Delta_T)-\mathcal V(\delta)+\Phi_1(\delta)(\Delta_T-\delta)\ge0$: a strict-convexity term plus a "straddle deficit" term.
(iii) Heuristically (2.4) is $\Pi_\nu(T-\mathrm{id})=\int X\,d(T-\mathrm{id})'\le0$, the first variation of the energy in the direction $T-\mathrm{id}$,
which is not Lipschitz; the convexity in Step 2 removes the need for any limit $\varepsilon\to0$.

## 4. R2(b) and R3 — PROVED

**R2(b).** ($\Rightarrow$) is R2(a). ($\Leftarrow$): if $\mathrm{id}$ minimizes $\mathcal I_\nu$ over $\mathcal T$, Proposition 15.6 with the reference
measure $\nu_\star=\nu\ne0$ (1-periodic, locally finite) and $T=\mathrm{id}$ shows that $\mathrm{id}_\#\nu=\nu$ is $k$-reflectionless. $\square$

**R3.** Let $\nu$ be as in the standing assumptions. By R2(a), $\min_{\mathcal T}\mathcal I_\nu=\mathcal I_\nu(\mathrm{id})$.

($\Leftarrow$) If $T-\mathrm{id}=c$ $\nu$-a.e. (on $\mathbb R$, equivalently on $[0,1)$, $T-\mathrm{id}$ being $1$-periodic), then
$T(x)-T(y)=x-y$ for $\nu\otimes\nu$-a.e. $(x,y)\in[0,1)^2$, so $\mathcal I_\nu(T)=\mathcal I_\nu(\mathrm{id})$, the minimum.

($\Rightarrow$) Let $T$ be a minimizer, so $\mathcal I_\nu(T)=\mathcal I_\nu(\mathrm{id})$. By Remark (ii) of §3 (i.e. (2.2)–(2.5) written as an
equality of a sum of two nonnegative terms),
$$0=\mathcal I_\nu(T)-\mathcal I_\nu(\mathrm{id})=\tfrac12\iint B_T\,d\nu\,d\nu+\tfrac12\Bigl[\mathcal W_\nu-\iint\Phi_1(\delta)\Delta_T\,d\nu\,d\nu\Bigr],$$
where $B_T\ge0$ by (2.2) and the bracket is $\ge0$ by (2.4); the splitting is legitimate since $\iint\Phi_1(\delta)\Delta_T$ and
$\mathcal W_\nu$ are finite. Hence $B_T=0$ $\nu\otimes\nu$-a.e. By the equality case of (1.1), $\Delta_T(u,v)=\delta(u,v)$ for
$\nu\otimes\nu$-a.e. $(u,v)$ with $0<\delta\le\frac12$ (for $\delta=\frac12$ this reads $T(\tilde u)-T(\tilde v)=\frac12=\tilde u-\tilde v$); and
trivially for $u=v$. With $G=T-\mathrm{id}$ ($1$-periodic), $\Delta_T-\delta=G(\tilde r)-G(\tilde l)=\pm(G(x)-G(y))$, so
$G(x)=G(y)$ for $\nu\otimes\nu$-a.e. $(x,y)\in[0,1)^2$. By Fubini there is $y_0$ with $G(x)=G(y_0)$ for $\nu$-a.e. $x\in[0,1)$; by
periodicity $G=c:=G(y_0)$ $\nu$-a.e. on $\mathbb R$. $\square$

**Consequence used below (R3$'$).** If $T$ minimizes $\mathcal I_\nu$, then $T_\#\nu=\nu(\cdot-c)$ is the translate of $\nu$ by $c$, and
$T(a)=a+c$ for every atom $a$ of $\nu$ (an atom has positive $\nu$-mass, so the a.e. identity holds at it).

## 5. R4(a) — PROVED

Enumerate the atoms of $\nu$ in $[0,1)$ as $p_1,p_2,\dots$ (finitely many, or none, allowed), $w_i=\nu(\{p_i\})$, $\mu=\nu_{\rm na}$,
$P=\{p_i\}+\mathbb Z$, $P_n=\{p_i:i\le n\}+\mathbb Z$ (all atoms once $n$ exceeds their number). Let $I_{n,i}=[i2^{-n},(i+1)2^{-n})$,
pick $x_{n,i}\in I_{n,i}$ that is not an atom of $\nu$ (atoms are countable), and
$\mu_n=\sum_{i<2^n,\ \mu(I_{n,i})>0}\mu(I_{n,i})\sum_{j}\delta_{x_{n,i}+j}$. Put $\nu_\star^{(n)}=\sum_{p\in P_n}w_p\delta_p+\mu_n$.

*Hypotheses of Lemma 16.7 (with $\nu_\star=\nu$).* $\nu$ is $1$-periodic, locally finite, $\nu=\sum_{p\in P}w_p\delta_p+\mu$ with
$w_{p+1}=w_p>0$; $P_n\uparrow$ with $\sum_{p\in(P\setminus P_n)\cap[0,1)}w_p=\sum_{i>n}w_i\to0$; for continuous $1$-periodic $\varphi$ with
modulus $\omega_\varphi$, $|\int_{[0,1)}\varphi\,d\mu_n-\int_{[0,1)}\varphi\,d\mu|\le\sum_i\int_{I_{n,i}}|\varphi(x_{n,i})-\varphi|\,d\mu\le\omega_\varphi(2^{-n})\mu([0,1))\to0$.

*Minimizers.* $\nu_\star^{(n)}\ne0$ for $n\ge1$ (if $\nu$ has an atom, $P_1\ne\emptyset$; otherwise $\mu\ne0$ and $\mu_n([0,1))=\mu([0,1))>0$).
By Lemma 15.5 (existence; $\mathcal I_n(T+c)=\mathcal I_n(T)$) there are minimizers $T_n$ of $\mathcal I_n$ with $T_n(0)=0$.

*Each $\nu_n=(T_n)_\#\nu_\star^{(n)}$ is a discrete $1$-periodic $k$-reflectionless configuration containing the first $n$ atoms with their
weights.* $\nu_\star^{(n)}$ is purely atomic with finitely many atoms per period, pairwise distinct modulo $1$ (the $p_i$ are distinct
in $[0,1)$; the $x_{n,i}$ lie in distinct cells and are not atoms of $\nu$). By Proposition 15.6, $\nu_n$ is $k$-reflectionless. If two
distinct atoms $b\ne b'$ of $\nu_\star^{(n)}$ in $[0,1)$ had $T_n(b')=T_n(b)+j$, $j\in\mathbb Z$, then $b$ and $b'-j$ would be two point masses
of $\nu_\star^{(n)}|_{J_q}$, $q=T_n(b)$, contradicting Lemma 15.7. Hence $\nu_n=\sum_{b}\nu_\star^{(n)}(\{b\})\sum_j\delta_{T_n(b)+j}$ (sum over
the atoms $b$ of $\nu_\star^{(n)}$ in $[0,1)$), a configuration $\sum_rc_r\sum_j\delta_{q_r+j}$, $q\in\Omega_{n'}$, whose weights are those
of $\nu_\star^{(n)}$; in particular it has atoms $T_n(p_i)$ of weight exactly $w_i$, $i\le n$. Its mass per period is
$M_n=\sum_{i\le n}w_i+\mu([0,1))\le M$ (Lemma 15.5(a)).

*Limit.* By Lemma 16.7, along a subsequence $n_k$: $T_{n_k}\to T$ pointwise, $T$ minimizes $\mathcal I_\nu$, and $\nu_{n_k}\to T_\#\nu$
vaguely. By R3$'$, $T_\#\nu=\nu(\cdot-c)$ and $T(p_i)=p_i+c$. Let $\tilde\nu_k=\nu_{n_k}(\cdot+c)$ (translate by $-c$). Translation is
continuous for vague convergence ($f\in C_c\Rightarrow f(\cdot-c)\in C_c$), so $\tilde\nu_k\to\nu$ vaguely; $\tilde\nu_k$ is $k$-reflectionless
(Remark 3.8, or directly: the equilibrium equations of Corollary 3.7 are translation invariant), discrete, $1$-periodic, of mass
$M_{n_k}\le M$ per period, and contains the atoms $a^{(i)}_k:=T_{n_k}(p_i)-c$ of weight exactly $w_i$ for all $i\le n_k$ (so for all
$i\le k$, as $n_k\ge k$), with
$$a^{(i)}_k\to T(p_i)-c=p_i\qquad(k\to\infty). \tag{5.1}$$
So the $k$-th configuration contains the first $k$ (indeed $n_k$) atoms of $\nu$ with their exact weights, at positions converging to
the atoms. $\square$

*Full sequence, no re-indexing.* If $\nu$ has an atom, normalize instead $T'_n=T_n+s_n$, $s_n=p_1-T_n(p_1)$ (still a minimizer of
$\mathcal I_n$, Lemma 15.5), and put $\nu'_n=(T'_n)_\#\nu_\star^{(n)}=\nu_n(\cdot-s_n)$ (the translate of $\nu_n$ by $s_n$); it is a discrete
$1$-periodic $k$-reflectionless configuration of mass $M_n\le M$ containing the atoms $T'_n(p_i)$ of weight $w_i$, $i\le n$. Given any
subsequence, Lemma 16.7 gives a further subsequence with $T_n\to T$, a minimizer, $\nu_n\to T_\#\nu=\nu(\cdot-c_T)$, and
$s_n\to p_1-T(p_1)=-c_T$ by R3$'$. If $\lambda_n\to\lambda$ vaguely with masses per period $\le M$ and $s_n\to s$, then
$\lambda_n(\cdot-s_n)\to\lambda(\cdot-s)$: for $f\in C_c$, $|\int f(x+s_n)d\lambda_n-\int f(x+s)d\lambda_n|\le\omega_f(|s_n-s|)\lambda_n(K)$
with a fixed compact $K$ and $\lambda_n(K)\le(|K|+2)M$, and $\int f(x+s)d\lambda_n\to\int f(x+s)d\lambda$. Hence $\nu'_n\to\nu(\cdot-c_T)(\cdot+c_T)=\nu$
along the sub-subsequence. The limit does not depend on the subsequence, so the whole sequence $\nu'_n\to\nu$ vaguely, and the
$n$-th configuration contains the first $n$ atoms of $\nu$ with their exact weights, at positions $T'_n(p_i)\to p_i$. Without atoms the
"first $n$ atoms" clause is void, and the subsequence/translation version above already proves R4(a). So R4(a) holds exactly as
stated.

## 6. R4(b) — PROVED

*Discrete PLG.* Let $\tilde\nu=\sum_rc_r\sum_j\delta_{q_r+j}$ be one of the $\tilde\nu_k$, with mass $M'=\sum_rc_r\le M$ per period and $n'$
particles per period. By Corollary 17.17, $\gamma_l=q_{l+1}-q_l\ge\kappa_\beta^2(c_l+c_{l+1})/M'$ for all $l$. Let $t=q_i$, $0<\rho\le1$. The
particles in $(q_i,q_i+\rho)$ are $q_{i+1},\dots,q_j$ for some $j<i+n'$ (since $q_{i+n'}=q_i+1$); if there are any,
$$\rho>q_j-q_i=\sum_{l=i}^{j-1}\gamma_l\ge\frac{\kappa_\beta^2}{M'}\sum_{l=i}^{j-1}(c_l+c_{l+1})\ge\frac{\kappa_\beta^2}{M'}\sum_{l=i+1}^{j}c_l=\frac{\kappa_\beta^2}{M'}\tilde\nu((q_i,q_i+\rho)).$$
With the mirror bound on $(q_i-\rho,q_i)$: $\tilde\nu(\{0<|\tau-t|<\rho\})\le(2M'/\kappa_\beta^2)\rho\le(2M/\kappa_\beta^2)\rho$. So every $\tilde\nu_k$
satisfies PLG$(2M/\kappa_\beta^2)$.

*Limit (Lemma 16.8; its proof uses only vague convergence, repeated here).* Let $t\in\operatorname{supp}\nu$, $0<r\le1$. For each $j$,
$\liminf_k\tilde\nu_k((t-\frac1j,t+\frac1j))\ge\nu((t-\frac1j,t+\frac1j))>0$ (open sets, vague convergence), so there are
$t_k\in\operatorname{supp}\tilde\nu_k$ with $t_k\to t$. For $0<s<\frac r2$, $U_s=(t-r+s,t-s)\cup(t+s,t+r-s)\subset\{0<|\tau-t_k|<r\}$ once
$|t_k-t|<\frac s2$, so $\nu(U_s)\le\liminf_k\tilde\nu_k(U_s)\le(2M/\kappa_\beta^2)r$; let $s\downarrow0$. So $\nu$ satisfies
PLG$(2M/\kappa_\beta^2)$.

*Consequences.* By Lemma 16.5, $\nu$ satisfies (H1) and $\nu_{\rm na}\le(2M/\kappa_\beta^2)m_1$; hence $\nu_{\rm na}\ll m_1$ and, by
Radon–Nikodym, $\nu_{\rm na}=\rho\,dt$ with $0\le\rho\le2M/\kappa_\beta^2$ a.e. (and after modification on a null set, everywhere). $\square$

## 7. R5 — PROVED

Keep the notation of §5: $\tilde\nu_k\to\nu$ vaguely, $M_{n_k}\le M$, atoms $a_k^{(i)}\to p_i$ of exact weight $w_i$, and each $\tilde\nu_k$
satisfies (DG$_{2\kappa_\beta^2}$) by Corollary 17.17.

**Discrete summed gap law.** For a configuration $\sum_rc_r\sum_j\delta_{q_r+j}$ with (DG$_{2\kappa_\beta^2}$) and total mass $M'$, and
particles $q_i<q_j$ with $q_j-q_i<1$ (so $j-i<n'$ and the particles in $(q_i,q_j)$ are exactly $q_{i+1},\dots,q_{j-1}$, each once):
$$q_j-q_i=\sum_{l=i}^{j-1}\gamma_l\ge\frac{\kappa_\beta^2}{M'}\sum_{l=i}^{j-1}(c_l+c_{l+1})=\frac{\kappa_\beta^2}{M'}\Bigl(c_i+c_j+2\sum_{l=i+1}^{j-1}c_l\Bigr). \tag{7.1}$$

**R5(b).** Let $t<t'$ in $\operatorname{supp}\nu$, $t'-t<1$. Choose $t_k\in\operatorname{supp}\tilde\nu_k$, $t_k\to t$, as follows: if $t$ is an
atom, $t=p_i+j$ for some $i$ and $j\in\mathbb Z$, and we take $t_k=a_k^{(i)}+j$ (defined for $n_k\ge i$), so $\tilde\nu_k(\{t_k\})=w_i=\nu(\{t\})$
by (5.1) and periodicity; otherwise $t_k$ as in §6, and $\tilde\nu_k(\{t_k\})\ge0=\nu(\{t\})$. Same for $t'_k\to t'$. For large $k$,
$t_k<t'_k$, $t'_k-t_k<1$, and for any $\varepsilon\in(0,\frac{t'-t}2)$, $(t+\varepsilon,t'-\varepsilon)\subset(t_k,t'_k)$. By (7.1) and
$M_{n_k}\le M$,
$$t'_k-t_k\ge\frac{\kappa_\beta^2}{M}\Bigl(\tilde\nu_k(\{t_k\})+\tilde\nu_k(\{t'_k\})+2\tilde\nu_k((t+\varepsilon,t'-\varepsilon))\Bigr).$$
Take $\liminf_k$, using $\liminf_k\tilde\nu_k(U)\ge\nu(U)$ for the bounded open set $U=(t+\varepsilon,t'-\varepsilon)$:
$t'-t\ge\frac{\kappa_\beta^2}{M}(\nu(\{t\})+\nu(\{t'\})+2\nu((t+\varepsilon,t'-\varepsilon)))$. Let $\varepsilon\downarrow0$. $\square$

**R5(a).** Let $a$ be an atom, $g=\kappa_\beta^2\nu(\{a\})/M$ ($\le\kappa_\beta^2<1$). If $t'\in\operatorname{supp}\nu\cap(a,a+g)$, R5(b) with
$t=a$ gives $t'-a\ge\kappa_\beta^2\nu(\{a\})/M=g$, a contradiction; similarly on $(a-g,a)$. So the open set $(a-g,a+g)\setminus\{a\}$ misses
$\operatorname{supp}\nu$, i.e. $\nu((a-g,a+g)\setminus\{a\})=0$. (Direct alternative: by Cor. 17.17 both gaps of $\tilde\nu_k$ at $a_k^{(i)}$
exceed $g$; pass to the limit with the open sets $(a+\varepsilon,a+g-\varepsilon)$ as above.) $\square$

**R5(c).** For each atom $a$ (mod $1$) with weight $w_a$ let $g_a=\kappa_\beta^2w_a/M<\frac14$, $L_a=(a-g_a,a)$, $R_a=(a,a+g_a)$, viewed as
arcs of $\mathbb T$. By R5(a), $L_a,R_a\subset\mathbb T\setminus\operatorname{supp}\nu$. They are pairwise disjoint: $L_a\cap R_a=\emptyset$ as
$2g_a<1$. For distinct atoms take lifts $a<b<a+1$. Then $b\in\operatorname{supp}\nu\setminus R_a$, so $b\ge a+g_a$ and $R_a\cap R_b=\emptyset$;
likewise $a+1\ge b+g_b$, and the left arcs are disjoint by the mirror argument; R5(b) with $(t,t')=(a,b)$ gives
$b-a\ge g_a+g_b$, i.e. $R_a\cap L_b=\emptyset$, and with $(t,t')=(b,a+1)$ gives $R_b\cap L_{a+1}=\emptyset$. Hence (countable
additivity)
$$|[0,1)\setminus\operatorname{supp}\nu|=|\mathbb T\setminus\operatorname{supp}\nu|\ \ge\ \sum_a2g_a=\frac{2\kappa_\beta^2\,\nu_{\rm at}([0,1))}{M}\ \ge\ \frac{\kappa_\beta^2\,\nu_{\rm at}([0,1))}{M}.\qquad\square$$

**Remark 7.1.** So R5(c) holds with the constant $2\kappa_\beta^2$; the stated $\kappa_\beta^2$ is weaker and therefore also true. (Sanity
check: for $\nu=\sum_j\delta_j$, the bound $2\kappa_\beta^2<1$ is below the true value $1$; $\kappa_\beta<e^{-1}$.)

## 8. R6 — PROVED

*Dilations (Remark 3.8, recalled).* For $h>0$ and $\nu_h=(D_h)_\#\nu$, the substitution $t=hs$, $\tau=h\sigma$ and
$k(h z)=h^{-\beta}k(z)$ give $B_{\nu_h}(g,\psi)=h^{-\beta}B_\nu(g\circ D_h,\psi\circ D_h)$ and
$k(g\nu_h)(hs)=h^{-\beta}k((g\circ D_h)\nu)(s)$, hence $\ell_{\nu_h}(g)=h^{-\beta}\ell_\nu(g\circ D_h)$ and $\int g\,d\nu_h=\int g\circ D_h\,d\nu$;
restricted growth is preserved. Since $g\mapsto g\circ D_h$ is a bijection of $\mathrm{Lip}_0(\mathbb R)$, $\nu_h$ is $k$-reflectionless iff $\nu$
is. Translations: the same with $t\mapsto t+c$ ($k$ is translation invariant).

**R6(a).** Let $\nu\ne0$ be $P$-periodic and $k$-reflectionless, $\bar D=\nu([0,P))/P>0$. Then $\nu_1=(D_{1/P})_\#\nu$, $\nu_1(B)=\nu(PB)$, is
$1$-periodic, locally finite, $k$-reflectionless, nonzero, with $M_1=\nu_1([0,1))=P\bar D$.
* PLG: for $t\in\operatorname{supp}\nu$, $s=t/P\in\operatorname{supp}\nu_1$, and $0<r\le P$, $\rho=r/P\in(0,1]$, R4(b) gives
  $\nu(\{0<|\tau-t|<r\})=\nu_1(\{0<|\sigma-s|<\rho\})\le\frac{2P\bar D}{\kappa_\beta^2}\cdot\frac rP=\frac{2\bar D}{\kappa_\beta^2}r$.
* (H1): $\iint_{I\times I}|k(t-\tau)|\,d\nu\,d\nu=P^{-\beta}\iint_{I/P\times I/P}|k(s-\sigma)|\,d\nu_1\,d\nu_1<\infty$ by (H1) for $\nu_1$
  (R4(b)). (For $P<1$ one cannot apply Lemma 16.5 to $\nu$ directly, since PLG is only given for $r\le P$; the dilation avoids this.)
* Density: $D_P$ is a bijection, so $\nu_{\rm na}=(D_P)_\#(\nu_1)_{\rm na}$, and for Borel $B$,
  $\nu_{\rm na}(B)=(\nu_1)_{\rm na}(B/P)\le\frac{2P\bar D}{\kappa_\beta^2}|B|/P=\frac{2\bar D}{\kappa_\beta^2}|B|$.
* Atoms: $a$ is an atom of $\nu$ iff $a/P$ is an atom of $\nu_1$, with the same weight $w$; by R5(a) for $\nu_1$,
  $\nu_1((a/P-g,a/P+g)\setminus\{a/P\})=0$ with $g=\kappa_\beta^2w/(P\bar D)$, i.e. $\nu((a-g_a,a+g_a)\setminus\{a\})=0$ with
  $g_a=Pg=\kappa_\beta^2w/\bar D$. $\square$

**R6(b).** Let $L$ be a hyperplane through $0$ (a linear subspace of dimension $d-1$; translation invariance only concerns its
direction), and $O$ a rotation with $O(L)=\mathbb R^{d-1}\times\{0\}$ (an orthogonal map with this property exists; if its determinant is
$-1$ compose with $x_1\mapsto-x_1$, which preserves $\mathbb R^{d-1}\times\{0\}$ as $d\ge2$). Let $\mu'=O_\#\mu$; it is reflectionless (Remark
2.9(b)) and nonzero. For $w\in\mathbb R^{d-1}\times\{0\}$, $O^{-1}w\in L$, so $\mu'(B+w)=\mu(O^{-1}B+O^{-1}w)=\mu'(B)$; likewise $\mu'$ is invariant
under $v'=Ov=(v'',P_0)$, and $P_0\ne0$ because $v\notin L$. By Remark 2.9(c), $\mu'=m_{d-1}\otimes\nu$ with $\nu(E)=\mu'([0,1)^{d-1}\times E)$
locally finite. Invariance under $v'$ and under $(-v'',0)$ gives invariance under $(0,P_0)$, so $\nu(E+P_0)=\nu(E)$: $\nu$ is
$P$-periodic with $P=|P_0|$ (the statement's "$P$ = last coordinate of the rotated $v$" up to sign). By Theorem A, $\nu$ is
$k$-reflectionless, and $\nu\ne0$. By R6(a), $\nu=\sum_a\nu(\{a\})\delta_a+\nu_{\rm na}$ with $\nu_{\rm na}=\rho\,dt$, and we may take a version
with $0\le\rho\le2\bar D/\kappa_\beta^2$ everywhere. By countable additivity of $E\mapsto m_{d-1}\otimes(\cdot)$,
$$\mu'=\sum_a\nu(\{a\})\,m_{d-1}\otimes\delta_a+m_{d-1}\otimes(\rho\,dt)=\sum_a\nu(\{a\})\,\mathcal H^{d-1}|_{\mathbb R^{d-1}\times\{a\}}+\rho(x_d)\,dm_d$$
($\mathcal H^{d-1}$ normalized as Lebesgue measure on hyperplanes, as in the paper). Finally
$\operatorname{supp}(m_{d-1}\otimes\nu)=\mathbb R^{d-1}\times\operatorname{supp}\nu$ (the product neighbourhoods $B'(x',\varepsilon)\times(t-\varepsilon,t+\varepsilon)$
have mass $|B'(x',\varepsilon)|\,\nu((t-\varepsilon,t+\varepsilon))$), and by R6(a) $\operatorname{supp}\nu\cap(a-g_a,a+g_a)=\{a\}$ for every atom
$a$, $g_a=\kappa_\beta^2\nu(\{a\})/\bar D$. Hence $\operatorname{supp}\mu'\cap\{|x_d-a|<g_a\}=\mathbb R^{d-1}\times\{a\}$. $\square$

**R6(c).** Let $\nu$ be $P$-periodic ($P>0$) and $k$-reflectionless. If $\nu=0$ there is nothing to prove ($A'=\emptyset$). Otherwise
$\nu$ satisfies (H1) by R6(a), so $\iint_{(x-r,x+r)^2}|k(t-\tau)|\,d\nu\,d\nu<\infty$ for every $x$ and every $r>0$; in particular (H1-loc)
holds at every $x\in A'$. Write $\nu=\nu_{\rm at}+\nu_{\rm na}$. $\nu_{\rm at}$ is carried by a countable set, hence singular to $m_1$, and
$\nu_{\rm na}\ll m_1$ by R6(a); by uniqueness of the Lebesgue decomposition, $\nu_s=\nu_{\rm at}$ and $\nu_{\rm ac}=\nu_{\rm na}$. So the singular part
is purely atomic (and the singular continuous part vanishes). $\square$

## 9. Logical structure and where the hypotheses enter

R1 uses only Proposition 16.2 ((a)$\Rightarrow$(c)) and Fatou. R2(a) uses R1 and the convexity/differentiability of $\mathcal V$ on
$[0,1]$ (Lemma 15.1, with periodicity reproved). R3 adds the strict convexity of $\mathcal V$. R4 uses Lemma 16.7 for the reference
measure $\nu$ itself together with R3 (this is the point: the limit minimizer $T$ moves $\operatorname{supp}\nu$ rigidly, so $T_\#\nu$ is a
translate of $\nu$, and the atoms of the approximants converge to the atoms of $\nu$), and Corollary 17.17 for the approximants;
nothing of Theorem 16.12/17.18 (which need (1.7) and $\mu\ne0$) is used. R5 and R6 follow by limits, dilation and Theorem A. No
marked (†/‡) result is used; the uniqueness of minimizers (the content of the † Lemma 15.10 in this special situation) is
replaced by R3, proved from scratch.

## 10. Status

All twelve items PROVED (one wording precision in R6(b); R5(c) holds with the better constant $2\kappa_\beta^2$).
