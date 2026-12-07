STATUS (2026-12-07, blind reconstructor, level 1): COMPLETE. T1 VALID; T2 VALID (given MSY); T3 VALID (no MSY); T4 VALID WITH
FIXES (the existence "iff" is right with $\lambda>0$ free; the solution-set clause is false under its literal reading and must pin
$\lambda=c_m(A)$, equivalently the volume of the ellipsoid); T5 VALID (given MSY); T6 VALID in the STRONG form
"$d_{BM}\to1$ or $d_{BM}\to\infty$" (given MSY and FNRZ), and for every star body, origin-symmetric or not.

# Blind reconstruction (level 1) — target intersection-twisted (N107)

Read: `targets/ROLES.md`, `targets/intersection-twisted/blind_statements.md`, `NOTE.md` §§1–3 only (lines 1–101), the FNRZ
sources `data/pdf/P068_arxiv.txt`, `data/pdf/P076.txt`. Not read: `NOTE.md` §4 and later, `constructor_A.md`, `code_A/`,
`AUDIT.md`, any audit file. So no comparison with the constructor's written proofs is possible on this pass. The verdicts
below are on the claims as stated in `blind_statements.md`, each backed by an independent proof written here.

## Verdict table

| Claim | Verdict | Key idea |
|---|---|---|
| T1 | VALID | Lutwak's identity $\tilde V_1(K,IL)=\tilde V_1(L,IK)$ (self-adjointness of the spherical Radon transform) with $L=IK$ gives $\lvert IK\rvert=\tilde V_1(K,I^2K)$; then Hölder, with its equality case. Linear rule via a prism/Jacobian computation. |
| T2 | VALID (uses MSY) | $\beta$ is $GL(n)$-invariant and non-decreasing along $I$; $I^mK=TK$ gives $\beta(K)\le\beta(IK)\le\dots\le\beta(I^mK)=\beta(K)$, so $\beta(IK)=\beta(K)$, so $I^2K=cK$ (T1), so $K$ is a centred ellipsoid (MSY). |
| T3 | VALID (no MSY) | The same squeeze gives $I^2K=c'K$. Comparing with $cRK$ and taking volumes gives $c'=c$ and $RK=K$; then $R(IK)=I(RK)=IK$. Holds for all $n\ge2$. |
| T4 | VALID WITH FIXES | Exact formula $I^m(AB_n)=c_m(A)A^{(m)}B_n$ with $c_m(A)=\omega_{n-1}^{((n-1)^m-1)/(n-2)}\lvert\det A\rvert^{((n-1)^m-(-1)^m)/n}$. The "iff" is right, with $\lambda>0$ free (absorbed by dilating $A$; uses $n\ge3$). But $AB_n$ itself is a solution iff $\lambda=c_m(A)$, so the solution set is the set of compatible ellipsoids of volume $\omega_n\omega_{n-1}^{-n/(n-2)}\lvert\det T\rvert^{1/((n-1)^m-1)}$, not all compatible ellipsoids. For even $m$, $\lambda=\lvert\det T\rvert^{1/n}$ is forced. |
| T5 | VALID (uses MSY) | Busemann's theorem keeps the orbit in the Banach–Mazur compactum (compact by John + Blaschke). $\beta$ is continuous there and monotone along the orbit, so every cluster point $L$ has $\beta(IL)=\beta(L)$, hence is an ellipsoid. Strict increase unless $K$ is an ellipsoid. |
| T6 | VALID, strong form (uses MSY, FNRZ) | (i) A cluster point of the orbit in $(\mathcal S_n,d_{BM})$ is an ellipsoid (T1 + MSY), and FNRZ upgrades a cluster point to convergence: this is the weak form. (ii) Smoothing lemma: $I^p$ ($p=3$ for $n=3$, $p=2$ for $n\ge4$) maps $\{B_n\subseteq L\subseteq MB_n\}$ into a relatively compact set of radial functions. Ingredients: Radon multipliers $\asymp k^{-(n-2)/2}$; Lipschitz maps act on $H^{1/2}$ (Dirichlet principle) and on $H^1$ (rotations); $H^s\subset\subset C$ for $s>(n-1)/2$. So a bounded subsequence of $d_{BM}(I^jK,B_n)$ produces a cluster point. |

Nothing in T1–T3, T5, T6 is false as written. T6 is true in the strong form and for all star bodies. The one false clause is the
solution-set clause of T4 under its literal reading (§4.3).

---

## 0. Conventions, standard facts, cited theorems

**Notation.** $S=S^{n-1}$ with surface measure $d\theta$; $\omega_k=\lvert B_k\rvert$, so $\lvert S^{n-1}\rvert=n\omega_n$ and
$\lvert S^{n-2}\rvert=(n-1)\omega_{n-1}$. A star body $K$ has $\rho_K>0$ continuous on $S$. We extend it to $\mathbb R^n\setminus0$ by
$\rho_K(x)=\lvert x\rvert^{-1}\rho_K(x/\lvert x\rvert)$; this extension is continuous and $(-1)$-homogeneous, and
$K=\{0\}\cup\{x\ne0:\rho_K(x)\ge1\}$. Put $r_K=\min_S\rho_K>0$ and $R_K=\max_S\rho_K$, so $r_KB_n\subseteq K\subseteq R_KB_n$.

**(F0)** For $A\in GL(n)$ and $s>0$: $\rho_{AK}(x)=\rho_K(A^{-1}x)$ and $\rho_{sK}=s\rho_K$. $AK$ is a star body, and
$K\subseteq L\iff\rho_K\le\rho_L$.

$\mathcal R f(u)=\lvert S^{n-2}\rvert^{-1}\int_{S\cap u^\perp}f$ is the normalized spherical Radon transform. Thus
$\rho_{IK}=\omega_{n-1}\mathcal R(\rho_K^{n-1})$.

**Standard facts on $\mathcal R$ and on spherical harmonics** (Groemer, *Geometric Applications of Fourier Series and Spherical
Harmonics*, 1996, Ch. 3; Gardner, *Geometric Tomography*, 2nd ed. 2006, App. C; Stein–Weiss, *Fourier Analysis on Euclidean
Spaces*, Ch. IV):

- **(R1)** $\mathcal R$ maps $C(S)$ to $C(S)$, is positive, satisfies $\mathcal R1=1$, and $\mathcal Rf=\mathcal R(f\circ(-\mathrm{id}))$.
  Hence $IK$ is an origin-symmetric star body with $\omega_{n-1}r_K^{n-1}\le\rho_{IK}\le\omega_{n-1}R_K^{n-1}$. Also
  $I$ is monotone ($K\subseteq L\Rightarrow IK\subseteq IL$) and $I(sK)=s^{n-1}IK$.
- **(R2)** Self-adjointness: $\int_S(\mathcal Rf)g=\int_Sf(\mathcal Rg)$ for $f,g\in C(S)$.
  - For $n\ge3$, both sides equal $\lvert S\rvert\int_{SO(n)}f(Ue)g(Ue')\,dU$ for a fixed orthonormal pair $e,e'$. The reason is
    that $SO(n)$ acts transitively on orthonormal pairs, so the incidence manifold $\{(x,y)\in S\times S:x\perp y\}$ carries a
    unique $SO(n)$-invariant probability measure.
  - For $n=2$, $\mathcal Rf(u)=\frac12(f(Ju)+f(-Ju))$ with $J$ the rotation by $\pi/2$, and the identity follows by substituting
    $v=\pm Ju$.
- **(R3)** Funk–Hecke (Groemer, Lemma 3.4.7; FNRZ (2.1)). For $Y\in\mathcal H_k$ (spherical harmonics of degree $k$),
  $\mathcal RY=\mu_{n,k}Y$. Here $\mu_{n,k}=0$ for odd $k$, $\mu_{n,0}=1$, and $\mu_{n,k}=(-1)^{k/2}v_{n,k}$ for even $k$, with
  $$v_{n,k}=\frac{1\cdot3\cdots(k-1)}{(n-1)(n+1)\cdots(n+k-3)}=\frac{\Gamma(\frac{k+1}2)\Gamma(\frac{n-1}2)}{\Gamma(\frac12)\Gamma(\frac{k+n-1}2)}.$$
  Two consequences: $\mathcal R$ is injective on even $L^2$ functions, and $0<v_{n,k}\le C_n(1+k)^{-(n-2)/2}$ (since
  $k^{(n-2)/2}v_{n,k}\to2^{(n-2)/2}\Gamma(\frac{n-1}2)/\sqrt\pi$).
  *Caution:* both FNRZ versions display "$v_{d,k}\approx k^{-(d-2)}$". The correct order is $k^{-(d-2)/2}$; for $d=3$,
  $(k-1)!!/k!!\sim(2/(\pi k))^{1/2}$. This is checked numerically in `code_blind/checks.py`, part (1). Only the correct exponent
  is used below, and nothing taken from FNRZ depends on it.
- **(R4)** $L^2(S)=\bigoplus_k\mathcal H_k$ orthogonally; write $g=\sum_kg_k$. Further facts:
  - $N(n,k):=\dim\mathcal H_k\le C_n(1+k)^{n-2}$.
  - The addition theorem gives $\lVert Y\rVert_\infty\le(N(n,k)/\lvert S\rvert)^{1/2}\lVert Y\rVert_2$ for $Y\in\mathcal H_k$.
  - $-\Delta_SY=k(k+n-2)Y$. By Green's formula, $\int\nabla_SY\cdot\nabla_SY'=k(k+n-2)\int YY'$ for $Y,Y'\in\mathcal H_k$, and
    $=0$ if $Y\in\mathcal H_k$, $Y'\in\mathcal H_l$ with $k\ne l$.
  - Rotations preserve each $\mathcal H_k$ and act isometrically on $L^2(S)$.

**(H) Hölder.** For positive continuous $f,g$ on $S$:
$\frac1n\int f^{n-1}g\le(\frac1n\int f^n)^{(n-1)/n}(\frac1n\int g^n)^{1/n}$. Equality holds iff $g=cf$ for a constant
$c>0$: equality forces $f^n$ and $g^n$ to be proportional a.e., hence everywhere by continuity.

**Cited theorems, used exactly as stated in `blind_statements.md`:**
- [MSY] for $n\ge3$, star bodies in the above sense, origin symmetry not assumed;
- [FNRZ] for $d\ge3$, origin-symmetric star bodies in a $d_{BM}$-neighbourhood of $B_d$;
- Busemann's theorem: origin-symmetric convex $K$ implies $IK$ convex;
- John's theorem: an origin-symmetric convex body $L$ contains a unique maximal-volume ellipsoid $E$, which is centred, and
  $E\subseteq L\subseteq\sqrt nE$;
- Blaschke selection: convex bodies in a fixed ball have a Hausdorff-convergent subsequence.

Where each is used is marked in the text.

---

## 1. T1 — VALID

**Lemma 1.1 (linear rule; $n\ge2$).** For $A\in GL(n)$ and a star body $K$: $I(AK)=\lvert\det A\rvert A^{-t}IK$. Consequently:
- $I(UK)=U\,IK$ for $U\in O(n)$;
- $\lvert I(AK)\rvert=\lvert\det A\rvert^{n-1}\lvert IK\rvert$;
- $\beta(AK)=\beta(K)$.

*Proof.* Fix $u\in S$ and put $w=A^tu$. Since $\langle Ax,u\rangle=\langle x,w\rangle$, we have $A^{-1}(u^\perp)=w^\perp$, so
$AK\cap u^\perp=A(K\cap w^\perp)$.

Jacobian of $A$ restricted to $w^\perp$. Let $e=w/\lvert w\rvert$ and let $P\subset w^\perp$ be Borel. The prism $P+[0,1]e$ has
volume $\lvert P\rvert_{n-1}$. Its image $A(P)+[0,1]Ae$ is a prism over $A(P)\subset u^\perp$ of height
$\lvert\langle Ae,u\rangle\rvert=\lvert\langle e,w\rangle\rvert=\lvert w\rvert$. Hence
$\lvert\det A\rvert\,\lvert P\rvert_{n-1}=\lvert w\rvert\,\lvert A(P)\rvert_{n-1}$. Using (F0) and homogeneity:
$$\rho_{I(AK)}(u)=\frac{\lvert\det A\rvert}{\lvert A^tu\rvert}\,\rho_{IK}\Big(\frac{A^tu}{\lvert A^tu\rvert}\Big)=\lvert\det A\rvert\,\rho_{IK}(A^tu)=\lvert\det A\rvert\,\rho_{A^{-t}IK}(u).$$
The volume identity is $\lvert\det A\rvert^n\lvert\det A^{-t}\rvert=\lvert\det A\rvert^{n-1}$. Since
$\lvert AK\rvert^{n-1}=\lvert\det A\rvert^{n-1}\lvert K\rvert^{n-1}$, we get $\beta(AK)=\beta(K)$. $\square$

**Lemma 1.2 (Lutwak's identity).** $\tilde V_1(K,IL)=\tilde V_1(L,IK)$ for star bodies $K,L$.

*Proof.* $\tilde V_1(K,IL)=\frac{\omega_{n-1}}n\int\rho_K^{n-1}\mathcal R(\rho_L^{n-1})=\frac{\omega_{n-1}}n\int\rho_L^{n-1}\mathcal R(\rho_K^{n-1})=\tilde V_1(L,IK)$
by (R2). $\square$

**Proof of T1.** $IK$ is a star body by (R1). Lemma 1.2 with $L=IK$ gives
$\tilde V_1(K,I^2K)=\tilde V_1(IK,IK)=\frac1n\int\rho_{IK}^n=\lvert IK\rvert$. By (H) with $f=\rho_K$, $g=\rho_{I^2K}$:
$$\lvert IK\rvert=\tfrac1n\textstyle\int\rho_K^{n-1}\rho_{I^2K}\le\lvert K\rvert^{(n-1)/n}\lvert I^2K\rvert^{1/n},$$
i.e. $\lvert IK\rvert^n\le\lvert K\rvert^{n-1}\lvert I^2K\rvert$. Equality holds iff $\rho_{I^2K}=c\rho_K$, i.e. $I^2K=cK$, for some
$c>0$. Dividing by $\lvert IK\rvert^{n-1}\lvert K\rvert^{n-1}>0$ gives the equivalent form $\beta(IK)\ge\beta(K)$. The "moreover"
part is Lemma 1.1. $\square$

*Remarks.*
1. For $n=2$, $\rho_{I^2K}(u)=2(\rho_K(u)+\rho_K(-u))$, so equality holds iff $K=-K$. This is consistent with FNRZ's remark
   that every point of $\mathcal S_2$ is fixed.
2. For $n\ge3$, MSY shows that equality in T1 holds iff $K$ is a centred ellipsoid.
3. No symmetry, convexity or smoothness of $K$ is used.

---

## 2. T2 — VALID (uses MSY)

*Proof.* For every $j\ge0$, $I^jK$ is a star body (R1), origin-symmetric if $j\ge1$. T1 applied to $I^jK$ gives
$\beta(I^{j+1}K)\ge\beta(I^jK)$. If $I^mK=TK$, then $\beta(I^mK)=\beta(TK)=\beta(K)$ by Lemma 1.1, so
$$\beta(K)\le\beta(IK)\le\dots\le\beta(I^mK)=\beta(K).$$
All terms are equal. In particular $\beta(IK)=\beta(K)$, so $I^2K=cK$ by the equality case of T1, and [MSY] ($n\ge3$) shows that
$K$ is a centred ellipsoid. The particular cases are $m=1$ (any $T\in GL(n)$) and $m=2$ with $T=cR$ ($c>0$, $R\in SO(n)$, or
even $R\in O(n)$). $\square$

*Remarks.*
1. Only $\beta(I^mK)\le\beta(K)$ was used. So for $n\ge3$: if $\beta(I^mK)\le\beta(K)$ for some $m\ge1$, then $K$ is a centred
   ellipsoid. Hence $[B_n]$ is the only periodic point of $I$ acting on $GL(n)$-classes of star bodies, symmetric or not.
2. Centred ellipsoids do solve such equations for suitable $T$; see T4.

---

## 3. T3 — VALID (no MSY; $n\ge2$)

*Proof.* Assume $I^2K=cRK$ with $c>0$ and $R\in O(n)$. Then $\beta(I^2K)=\beta(cRK)=\beta(K)$ (Lemma 1.1), and T1 applied to $K$ and
to $IK$ gives $\beta(K)\le\beta(IK)\le\beta(I^2K)=\beta(K)$. Hence $\beta(IK)=\beta(K)$, and by the equality case of T1,
$I^2K=c'K$ for some $c'>0$. So $c'K=cRK$. Taking volumes, $c'^n\lvert K\rvert=c^n\lvert K\rvert$ because $R$ preserves volume, so
$c'=c$ and $RK=K$. Finally $R(IK)=I(RK)=IK$ by Lemma 1.1. $\square$

*Remark.* The same proof gives, without MSY and for all $n\ge2$:
- $I^mK=TK$ for some $m\ge1$ and $T\in GL(n)$ implies $I^2K=cK$;
- $I^2K=TK$ implies $TK=\lvert\det T\rvert^{1/n}K=I^2K$.

---

## 4. T4 — VALID WITH FIXES

**Lemma 4.1 ($I^m$ on ellipsoids).** Let $A\in GL(n)$, $m\ge0$, and $A^{(m)}:=A$ for even $m$, $A^{-t}$ for odd $m$. Then
$$I^m(AB_n)=c_m(A)\,A^{(m)}B_n,\qquad c_m(A)=\omega_{n-1}^{e_m}\lvert\det A\rvert^{f_m},\qquad e_m=\sum_{j<m}(n-1)^j=\frac{(n-1)^m-1}{n-2}\ (n\ge3),\quad f_m=\frac{(n-1)^m-(-1)^m}{n}.$$

*Proof.* Induction on $m$. The case $m=0$ is trivial, and $IB_n=\omega_{n-1}B_n$. Using (R1) and Lemma 1.1:
$$I^{m+1}(AB_n)=c_m^{\,n-1}I(A^{(m)}B_n)=c_m^{\,n-1}\omega_{n-1}\lvert\det A\rvert^{(-1)^m}A^{(m+1)}B_n.$$
So $e_{m+1}=(n-1)e_m+1$ and $f_{m+1}=(n-1)f_m+(-1)^m$, and the stated closed forms solve these recursions. $\square$
(Verified numerically for $n=3$, $m=1,2,3$ to relative error $10^{-12}$; see §8.)

Note that $nf_m=(n-1)^m-1=:N$ for even $m$, $nf_m=N+2$ for odd $m$, and $c_m(sA)=s^{nf_m}c_m(A)$. For $n\ge3$, $m\ge1$ we have
$N\ge1$.

**Theorem 4.2 (exact form of T4).** Let $n\ge3$, $m\ge1$, $T\in GL(n)$, $N=(n-1)^m-1$.

- **(a) Solutions.** A star body $K$ satisfies $I^mK=TK$ iff $K=AB_n$ for some $A\in GL(n)$ with
  $T=c_m(A)\,AVA^{-1}$ ($m$ even), resp. $T=c_m(A)\,A^{-t}VA^{-1}$ ($m$ odd), for some $V\in O(n)$.
- **(b) Existence.** A solution exists iff $T=\lambda AVA^{-1}$ ($m$ even), resp. $T=\lambda A^{-t}VA^{-1}$ ($m$ odd), for some
  $\lambda>0$, $A\in GL(n)$, $V\in O(n)$. Fix such a representation. Then $s_*AB_n$ with $s_*=(\lambda/c_m(A))^{1/N}$ is the
  unique solution among the dilates of $AB_n$. In particular $AB_n$ itself is a solution iff $\lambda=c_m(A)$.
- **(c) Solution set.** Every solution $E$ has $\lvert E\rvert=v_{n,m}(T):=\omega_n\,\omega_{n-1}^{-n/(n-2)}\lvert\det T\rvert^{1/N}$.
  Hence
  $$\mathrm{Sol}(T)=\{E=AB_n\text{ compatible with }T\text{ (as in (b))}:\ \lvert E\rvert=v_{n,m}(T)\}.$$
  Intrinsically:
  - $m$ even: $\mathrm{Sol}(T)$ consists of the centred ellipsoids $E$ with $\lvert\det T\rvert^{-1/n}T\,E=E$ and
    $\lvert E\rvert=v_{n,m}(T)$;
  - $m$ odd: $\mathrm{Sol}(T)$ consists of the centred ellipsoids $E$ with $TE=\mu E^\circ$ for some $\mu>0$ and
    $\lvert E\rvert=v_{n,m}(T)$. Here $E^\circ=A^{-t}B_n$ is the polar of $E=AB_n$.
- **(d) The value of $\lambda$.** For even $m$, every representation has $\lambda=\lvert\det T\rvert^{1/n}$. For odd $m$,
  $\lambda=\lvert\det T\rvert^{1/n}\lvert\det A\rvert^{2/n}$ depends on the representation, and replacing $A$ by
  $\lambda^{-1/2}A$ normalizes it to $1$.

*Proof.*

(a) "$\Leftarrow$": by Lemma 4.1. For even $m$: $I^m(AB_n)=c_m(A)AB_n=c_m(A)AVB_n=T(AB_n)$. For odd $m$:
$I^m(AB_n)=c_m(A)A^{-t}VB_n=T(AB_n)$.
"$\Rightarrow$": by T2, $K=AB_n$ for some $A$. For even $m$, $c_m(A)AB_n=TAB_n$, so $W:=c_m(A)^{-1}A^{-1}TA$ maps $B_n$ onto
$B_n$. A linear map preserving the Euclidean unit ball preserves the norm, so $W\in O(n)$. For odd $m$, the same argument
applies to $W:=c_m(A)^{-1}A^tTA$.

(b) "$\Rightarrow$" is (a) with $\lambda=c_m(A)$. For "$\Leftarrow$", suppose $T=\lambda'A'V'A'^{-1}$ (resp.
$\lambda'A'^{-t}V'A'^{-1}$) and also $T=\lambda A'VA'^{-1}$ (resp. $\lambda A'^{-t}VA'^{-1}$) with the same $A'$. Comparing
$\lvert\det\rvert$ gives $\lambda=\lambda'$. So by (a), $A'B_n$ solves iff $\lambda=c_m(A')$, whichever $V$ is used. Now take
$A'=sA$.
- For even $m$: $(sA)V(sA)^{-1}=AVA^{-1}$, and the condition is $\lambda=c_m(sA)=s^Nc_m(A)$.
- For odd $m$: $(sA)^{-t}V(sA)^{-1}=s^{-2}A^{-t}VA^{-1}$, so $T=\lambda s^2(sA)^{-t}V(sA)^{-1}$, and the condition is
  $\lambda s^2=s^{N+2}c_m(A)$.

In both cases the condition is $s^N=\lambda/c_m(A)$, which has exactly one solution $s>0$ because $N\ge1$.

(c) From (a): $\lvert\det T\rvert=c_m(A)^n$ ($m$ even), resp. $c_m(A)^n\lvert\det A\rvert^{-2}$ ($m$ odd). Both give
$\lvert\det T\rvert=\omega_{n-1}^{ne_m}\lvert\det A\rvert^N$. Since $ne_m/N=n/(n-2)$, this means
$\lvert\det A\rvert=\omega_{n-1}^{-n/(n-2)}\lvert\det T\rvert^{1/N}$, i.e. $\lvert E\rvert=v_{n,m}(T)$.
Conversely, let $AB_n$ be compatible and have this volume:
- even $m$: $\lambda^n=\lvert\det T\rvert=c_m(A)^n$;
- odd $m$: $\lambda^n=\lvert\det T\rvert\,\lvert\det A\rvert^2=c_m(A)^n$.

So $\lambda=c_m(A)$, and $AB_n$ is a solution by (a). For the intrinsic forms:
- $T=\lambda AVA^{-1}$ with $\lambda=\lvert\det T\rvert^{1/n}$ iff $\lvert\det T\rvert^{-1/n}T$ preserves $AB_n$;
- $T=\lambda A^{-t}VA^{-1}$ iff $T(AB_n)=\lambda(AB_n)^\circ$.

(d) Take determinants. $\square$

**4.3 Assessment of T4 as stated.**
1. **The "iff" is exactly right**, with $\lambda>0$ arbitrary. This uses $n\ge3$ through $N\ge1$. For $n=2$ one has $N=0$ and
   $\lambda$ would be pinned, but $n=2$ is not claimed.
2. **"The solutions are then exactly the ellipsoids $AB_n$ compatible with $T$" is false if read literally**, i.e. with
   "compatible" meaning $T=\lambda AVA^{-1}$ (resp. $\lambda A^{-t}VA^{-1}$) for some $\lambda>0$, $V\in O(n)$. The set of
   compatible ellipsoids is closed under dilations; the solution set contains exactly one dilate of each.
   *Counterexample:* $n\ge3$, $m=2$, $T=\mathrm{Id}$. Every centred ellipsoid is compatible ($\lambda=1$, $V=\mathrm{Id}$).
   But $I^2(sB_n)=\omega_{n-1}^ns^{(n-1)^2}B_n$, so among the dilates of $B_n$ only $\omega_{n-1}^{-1/(n-2)}B_n$ solves
   $I^2K=K$. For $n=3$ this is $\pi^{-1}B_3$; numerically $B_3$ fails and $\pi^{-1}B_3$ works (§8).
   **Fix:** add "with $\lambda=c_m(A)$", or equivalently "of volume $v_{n,m}(T)$", as in Theorem 4.2(c).
3. **Value of $\lambda$:** see Theorem 4.2(d).

**Equivalent descriptions of the admissible $T$** (useful for "which $T$ occur"):
- **$m$ even:** $T$ is admissible iff $T$ is diagonalizable over $\mathbb C$ with all eigenvalues of modulus
  $\lvert\det T\rvert^{1/n}$. Indeed, the real Jordan form of such a $T/\lvert\det T\rvert^{1/n}$ consists of blocks $\pm1$ and
  $2\times2$ rotations, so it is orthogonal; the converse is clear because $\lambda V$ is normal.
- **$m$ odd:** $T$ is admissible iff $A^tTA\in O(n)$ for some $A$, i.e. $T$ is congruent to an orthogonal matrix. This forces
  the cosquare $T^{-t}T$ to be similar to $V^2$, hence diagonalizable with unimodular eigenvalues. For example
  $\begin{pmatrix}1&2\\0&-1\end{pmatrix}\oplus1$ (cosquare eigenvalues $3\pm2\sqrt2$) is not admissible.
  Every $T$ with definite symmetric part is admissible. To see this, write $\frac{T+T^t}2=\pm PP^t$. Then
  $\pm P^{-1}TP^{-t}=I+N$ with $N$ skew, and an orthogonal change of basis gives
  $\bigoplus_j\begin{pmatrix}1&a_j\\-a_j&1\end{pmatrix}\oplus I$. Rescaling each block by $(1+a_j^2)^{-1/4}$ yields a rotation.

---

## 5. The space $\mathcal S_n$: metric, continuity of $I$ and $\beta$, the convex compactum

Here $d_{BM}(K,L)=\inf\{\lambda\ge1:\exists T\in GL(n),\ L\subseteq TK\subseteq\lambda L\}$.

**Lemma 5.1.** For star bodies $K,L,M$:

- **(i)** $d_{BM}(K,L)<\infty$; $d_{BM}$ is symmetric and $GL(n)$-invariant in each argument; and
  $d_{BM}(K,M)\le d_{BM}(K,L)\,d_{BM}(L,M)$.
- **(ii)** $d_{BM}(K,L)=1$ iff $L=TK$ for some $T\in GL(n)$. Hence $\log d_{BM}$ is a metric on $\mathcal S_n$ (classes modulo
  $GL(n)$).
- **(iii)** If $\rho_{K_k}\to\rho_K$ uniformly on $S$, then $d_{BM}(K_k,K)\to1$.
- **(iv)** $d_{BM}(IK,IL)\le d_{BM}(K,L)^{n-1}$, so $I$ induces a continuous map of $\mathcal S_n$.
- **(v)** $\lvert\log\beta(K)-\log\beta(L)\rvert\le n(n-1)\log d_{BM}(K,L)$, so $\beta$ induces a continuous function on $\mathcal S_n$.

*Proof.*

(i) Finiteness: with $T=(R_L/r_K)\mathrm{Id}$,
$L\subseteq R_LB_n\subseteq TK\subseteq(R_LR_K/r_K)B_n\subseteq(R_LR_K/(r_Kr_L))L$.
Symmetry: if $L\subseteq TK\subseteq\lambda L$, then $K\subseteq\lambda T^{-1}L\subseteq\lambda K$.
Invariance: reparametrize $T$.
Submultiplicativity: $M\subseteq SL\subseteq\mu M$ and $L\subseteq TK\subseteq\lambda L$ give
$M\subseteq STK\subseteq\lambda\mu M$.

(ii) Suppose $d_{BM}(K,L)=1$, and pick $T_k$ with $L\subseteq T_kK\subseteq(1+\frac1k)L$.
- $T_k(r_KB_n)\subseteq2L\subseteq2R_LB_n$ gives $\lVert T_k\rVert\le2R_L/r_K$.
- $r_LB_n\subseteq T_k(R_KB_n)$ gives $\lVert T_k^{-1}\rVert\le R_K/r_L$.

So a subsequence converges, $T_k\to T\in GL(n)$. Moreover $\rho_{T_kK}(x)=\rho_K(T_k^{-1}x)\to\rho_K(T^{-1}x)$ uniformly on $S$,
because $\rho_K$ is uniformly continuous on the annulus $\{r_K/(2R_L)\le\lvert y\rvert\le R_K/r_L\}$. Passing to the limit in
$\rho_L\le\rho_{T_kK}\le(1+\frac1k)\rho_L$ gives $\rho_{TK}=\rho_L$.

(iii) If $\lvert\rho_{K_k}-\rho_K\rvert\le\varepsilon r_K$, then $(1-\varepsilon)K\subseteq K_k\subseteq(1+\varepsilon)K$, so
$d_{BM}\le\frac{1+\varepsilon}{1-\varepsilon}$.

(iv) If $L\subseteq TK\subseteq\lambda L$, then by (R1) $IL\subseteq I(TK)\subseteq\lambda^{n-1}IL$, and
$I(TK)=\lvert\det T\rvert T^{-t}IK$.

(v) If $L\subseteq TK\subseteq\lambda L$, then $\lvert L\rvert\le\lvert TK\rvert\le\lambda^n\lvert L\rvert$ and
$\lvert IL\rvert\le\lvert I(TK)\rvert\le\lambda^{n(n-1)}\lvert IL\rvert$. Since $\beta(K)=\beta(TK)$,
$\beta(K)\in[\lambda^{-n(n-1)}\beta(L),\lambda^{n(n-1)}\beta(L)]$. $\square$

**Lemma 5.2 (Banach–Mazur compactum).** The set $\mathcal K_n\subset\mathcal S_n$ of classes of origin-symmetric convex bodies is
compact for $d_{BM}$.

*Proof* (John, Blaschke). An origin-symmetric convex body is a star body, since $0$ is interior and its radial function is
continuous. By John's theorem every class has a representative in
$\mathcal C=\{C\text{ symmetric convex}:B_n\subseteq C\subseteq\sqrt nB_n\}$. $\mathcal C$ is closed in the Hausdorff metric
and, by Blaschke selection, sequentially compact. If $C_k\to C$ in Hausdorff distance $\delta_k$ within $\mathcal C$, then
$C_k\subseteq C+\delta_kB_n\subseteq(1+\delta_k)C$, using $B_n\subseteq C$ and convexity, and likewise
$C\subseteq(1+\delta_k)C_k$. So $d_{BM}(C_k,C)\le(1+\delta_k)^2\to1$. $\square$

---

## 6. T5 — VALID (uses MSY)

**Theorem.** Let $n\ge3$ and $K$ an origin-symmetric convex body. Then:
- $d_{BM}(I^jK,B_n)\to1$;
- $\beta(I^jK)$ is non-decreasing and converges to $\beta(B_n)=\omega_{n-1}^n/\omega_n^{n-2}$;
- the increase is strict at every step unless $K$ is a centred ellipsoid, in which case $\beta(I^jK)\equiv\beta(B_n)$.

*Proof.*

1. By Busemann's theorem and induction, every $I^jK$ is an origin-symmetric convex body, so $x_j:=[I^jK]\in\mathcal K_n$.
2. $b_j:=\beta(I^jK)$ is non-decreasing by T1, and bounded because $\beta$ is continuous (Lemma 5.1(v)) on the compact
   $\mathcal K_n$ (Lemma 5.2). So $b_j\uparrow b_\infty<\infty$.
3. Let $[L]$ be a cluster point, $x_{j_k}\to[L]$. By Lemma 5.1(iv), $x_{j_k+1}\to[IL]$. By Lemma 5.1(v),
   $\beta(L)=\lim b_{j_k}=b_\infty=\lim b_{j_k+1}=\beta(IL)$. By the equality case of T1, $I^2L=cL$, and by [MSY] $L$ is a centred
   ellipsoid, i.e. $[L]=[B_n]$.
4. In a compact metric space a sequence with the single cluster point $[B_n]$ converges to it. So $d_{BM}(I^jK,B_n)\to1$, and
   $b_\infty=\beta(B_n)$ by continuity.
5. Strictness. If $b_{j+1}=b_j$, then $I^jK$ is a centred ellipsoid (T1 + MSY). If $IK'=E$ is an ellipsoid with $K'$ symmetric,
   then $K'$ is an ellipsoid: by Lemma 4.1 there is an ellipsoid $E'$ with $IE'=E$, so
   $\mathcal R(\rho_{K'}^{n-1})=\mathcal R(\rho_{E'}^{n-1})$ with both functions even. Injectivity of $\mathcal R$ on even functions
   (R3) gives $K'=E'$. Descending from $I^jK$ shows that $K$ is an ellipsoid. $\square$

*Remarks.*
1. FNRZ is not needed here; compactness replaces it.
2. As a by-product, $\beta(K)\le\beta(B_n)$ for origin-symmetric convex $K$, with equality iff $K$ is an ellipsoid. This is
   Busemann's intersection inequality in this class, re-derived from MSY. The inequality itself is not used.

---

## 7. T6 — VALID in the strong form (uses MSY, FNRZ)

**Lemma 7.1 (cluster points are ellipsoids; MSY).** Let $n\ge3$ and $K$ any star body. If $[L]\in\mathcal S_n$ is a cluster point of
$([I^jK])_{j\ge0}$, i.e. $d_{BM}(I^{j_k}K,L)\to1$ along some $j_k\to\infty$, then $L$ is a centred ellipsoid.

*Proof.* $b_j=\beta(I^jK)$ is non-decreasing (T1). By Lemma 5.1(v), $b_{j_k}\to\beta(L)$, so the whole monotone sequence
converges to $\beta(L)$. By Lemma 5.1(iv), $d_{BM}(I^{j_k+1}K,IL)\to1$, so $\beta(IL)=\lim b_{j_k+1}=\beta(L)$. By T1,
$I^2L=cL$, and by [MSY] $L$ is an ellipsoid. $\square$

**Corollary 7.2 (weak form; FNRZ).** Let $n\ge3$ and $K$ any star body. Either $d_{BM}(I^jK,B_n)\to1$, or $([I^jK])$ has no
cluster point in $\mathcal S_n$.

*Proof.* If there is a cluster point, it is $[B_n]$ by Lemma 7.1. So $d_{BM}(I^{j_0}K,B_n)<1+\delta_n$ for some $j_0\ge1$. The
body $I^{j_0}K$ is an origin-symmetric star body, so [FNRZ] applies to it and gives $d_{BM}(I^{j_0+m}K,B_n)\to1$. $\square$

**Sobolev facts.** For $g\in L^2(S)$ and $s\ge0$ put
$$\lVert g\rVert_{(s)}^2=\sum_k(1+k)^{2s}\lVert g_k\rVert_2^2,\qquad D_{1/2}(g)=\sum_kk\lVert g_k\rVert_2^2,\qquad D_1(g)=\sum_kk(k+n-2)\lVert g_k\rVert_2^2.$$
Then $\lVert g\rVert_{(1/2)}^2=\lVert g\rVert_2^2+D_{1/2}(g)$ and
$\frac12\lVert g\rVert_{(1)}^2\le\lVert g\rVert_2^2+D_1(g)\le(n-1)\lVert g\rVert_{(1)}^2$.

- **(S1) Smoothing.** $\lVert\mathcal Rg\rVert_{(s+(n-2)/2)}\le C_n\lVert g\rVert_{(s)}$. This is immediate from (R3).
- **(S2) Embedding.** If $s>(n-1)/2$, every $\lVert\cdot\rVert_{(s)}$-bounded set is relatively compact in $C(S)$.
  *Proof.* By (R4),
  $$\sum_{k>N}\lVert g_k\rVert_\infty\le\Big(\sum_{k>N}\frac{N(n,k)}{\lvert S\rvert}(1+k)^{-2s}\Big)^{1/2}\lVert g\rVert_{(s)}=:\tau_N\lVert g\rVert_{(s)},$$
  and $\tau_N\to0$ because $n-2-2s<-1$. So $g$ is a uniform limit of continuous partial sums, and the bounded set is
  within $\tau_N$ of a bounded subset of a finite-dimensional space. It is therefore totally bounded in $C(S)$. $\square$
- **(S3) Lipschitz maps act on $H^{1/2}$.** If $a\le g\le b$ a.e. and $\varphi$ is $\Lambda$-Lipschitz on $[a,b]$, then
  $D_{1/2}(\varphi\circ g)\le\Lambda^2D_{1/2}(g)$.
  *Proof (Dirichlet principle).*
  - Let $u(r\theta)=\sum_kr^kg_k(\theta)$ be the harmonic extension to the open ball $B^\circ$. It equals the Poisson integral,
    so $a\le u\le b$. Also $u(r\cdot)\to g$ in $L^2(S)$, since
    $\lVert u(r\cdot)-g\rVert_2^2=\sum(1-r^k)^2\lVert g_k\rVert^2$.
  - *Claim:* if $v\in C^1(B^\circ)$ and $v(r\cdot)\to h$ in $L^2(S)$, then $\int_{B^\circ}\lvert\nabla v\rvert^2\ge D_{1/2}(h)$,
    with equality for $v=u$, $h=g$.
    Let $a_{k,i}(r)=\int_Sv(r\theta)Y_{k,i}(\theta)d\theta$ for an orthonormal basis $(Y_{k,i})$ of $\mathcal H_k$. Write
    $\lvert\nabla v\rvert^2=\lvert\partial_rv\rvert^2+r^{-2}\lvert\nabla_Sv\rvert^2$ in polar coordinates. The family
    $\nabla_SY_{k,i}/\sqrt{k(k+n-2)}$ is orthonormal, by Green's formula. Bessel's inequality then gives
    $$\int_{B^\circ}\lvert\nabla v\rvert^2\ge\sum_{k,i}\int_0^1\big(a'^2+k(k+n-2)a^2/r^2\big)r^{n-1}dr,\qquad a=a_{k,i}.$$
    Expanding $0\le\int_\varepsilon^\rho(a'-ka/r)^2r^{n-1}dr$ and integrating $(a^2)'r^{n-2}$ by parts gives
    $$\int_\varepsilon^\rho\big(a'^2+k(k+n-2)a^2/r^2\big)r^{n-1}dr\ge k\big(a(\rho)^2\rho^{n-2}-a(\varepsilon)^2\varepsilon^{n-2}\big).$$
    Let $\varepsilon\downarrow0$ ($a$ is bounded near $0$ and $n\ge3$) and then $\rho\uparrow1$ (where
    $a(\rho)\to\langle h,Y_{k,i}\rangle$). This gives the claim. For $v=u$, $a=r^k\langle g,Y_{k,i}\rangle$ and every step is an
    equality.
  - For $C^1$ $\varphi$ with $\lvert\varphi'\rvert\le\Lambda$, apply the claim to $v=\varphi\circ u$. Then
    $\lvert\nabla v\rvert\le\Lambda\lvert\nabla u\rvert$ and $v(r\cdot)\to\varphi\circ g$ in $L^2$, so
    $D_{1/2}(\varphi\circ g)\le\Lambda^2\int\lvert\nabla u\rvert^2=\Lambda^2D_{1/2}(g)$.
  - General Lipschitz $\varphi$: mollify a $\Lambda$-Lipschitz extension to $\mathbb R$. $D_{1/2}$ is lower semicontinuous under
    $L^2$ convergence (Fatou on coefficients). $\square$
- **(S4) Lipschitz maps act on $H^1$.** Under the same hypotheses, $D_1(\varphi\circ g)\le\frac{n(n-1)}2\Lambda^2D_1(g)$.
  *Proof (rotations).*
  - For $X\in\mathfrak{so}(n)$ with $\lVert X\rVert_{op}\le1$ and $Y\in\mathcal H_k$: $\frac{d}{dt}Y\circ e^{tX}=(XY)\circ e^{tX}$,
    where $(XY)(x)=\nabla_SY(x)\cdot Xx$ and $\lvert XY\rvert\le\lvert\nabla_SY\rvert$. Hence
    $\lVert Y\circ e^{tX}-Y\rVert_2\le\lvert t\rvert\lVert\nabla_SY\rVert_2$.
  - Summing orthogonally over $k$ (rotations preserve $\mathcal H_k$): $\lVert g\circ e^{tX}-g\rVert_2^2\le t^2D_1(g)$. Therefore
    $\lVert(\varphi\circ g)\circ e^{tX}-\varphi\circ g\rVert_2\le\Lambda\lvert t\rvert D_1(g)^{1/2}$.
  - Put $h=\varphi\circ g$ and $X_{ij}=e_ie_j^t-e_je_i^t$. In each finite-dimensional $\mathcal H_k$,
    $(h_k\circ e^{tX_{ij}}-h_k)/t\to X_{ij}h_k$. Fatou over $k$ gives
    $\sum_k\lVert X_{ij}h_k\rVert^2\le\Lambda^2D_1(g)$.
  - Lagrange's identity, $\sum_{i<j}(\xi_ix_j-\xi_jx_i)^2=\lvert\xi\rvert^2$ for $x\in S$ and $\xi\perp x$, gives
    $\sum_{i<j}\lVert X_{ij}h_k\rVert^2=\lVert\nabla_Sh_k\rVert^2=k(k+n-2)\lVert h_k\rVert^2$. Summing over $i<j$ proves the
    claim. $\square$

**Lemma 7.3 (smoothing/compactness).** Let $n\ge3$, $p=3$ if $n=3$ and $p=2$ if $n\ge4$, $\omega=\omega_{n-1}$, $M\ge1$. Then the
family
$$\mathcal A_M=\{\rho_{I^pL}:L\text{ a star body},\ B_n\subseteq L\subseteq MB_n\}$$
is relatively compact in $C(S)$, and $\omega^{e_p}\le\rho_{I^pL}\le\omega^{e_p}M^{(n-1)^p}$ for every such $L$.

*Proof.* The bounds follow from monotonicity of $I$ (R1) and $I^p(tB_n)=\omega^{e_p}t^{(n-1)^p}B_n$ (Lemma 4.1).
Let $f_0=\rho_L^{n-1}\in[1,M^{n-1}]$, so $\lVert f_0\rVert_2\le M^{n-1}\lvert S\rvert^{1/2}$, and
$\rho_{IL}=\omega\mathcal Rf_0$ takes values in $[\omega,\omega M^{n-1}]$.

*Case $n\ge4$.*
1. By (S1), $\lVert\rho_{IL}\rVert_{(1)}\le\lVert\rho_{IL}\rVert_{((n-2)/2)}\le C(n,M)$, using $(n-2)/2\ge1$.
2. $f_1=\rho_{IL}^{n-1}$: apply (S4) with $\Lambda=(n-1)(\omega M^{n-1})^{n-2}$, together with
   $\lVert f_1\rVert_2\le(\omega M^{n-1})^{n-1}\lvert S\rvert^{1/2}$. This gives $\lVert f_1\rVert_{(1)}\le C(n,M)$.
3. By (S1), $\lVert\rho_{I^2L}\rVert_{(n/2)}=\lVert\omega\mathcal Rf_1\rVert_{(n/2)}\le C(n,M)$. Since $n/2>(n-1)/2$, (S2) applies.

*Case $n=3$* ($\omega=\pi$).
1. $\lVert\rho_{IL}\rVert_{(1/2)}\le C(M)$.
2. $f_1=\rho_{IL}^2$: (S3) with $\Lambda=2\pi M^2$ gives $\lVert f_1\rVert_{(1/2)}\le C(M)$.
3. $\rho_{I^2L}=\pi\mathcal Rf_1$ has $\lVert\cdot\rVert_{(1)}\le C(M)$ and values in $[\pi^3,\pi^3M^4]$.
4. $f_2=\rho_{I^2L}^2$: (S4) with $\Lambda=2\pi^3M^4$ gives $\lVert f_2\rVert_{(1)}\le C(M)$.
5. $\rho_{I^3L}=\pi\mathcal Rf_2$ has $\lVert\cdot\rVert_{(3/2)}\le C(M)$, and $3/2>1$, so (S2) applies. $\square$

*Why one step does not suffice* (sanity check, $n\ge3$). Take $\rho_L^{n-1}=1+(M^{n-1}-1)\mathbf 1_{U_\varepsilon}$, smoothed, where
$U_\varepsilon$ is the $\varepsilon$-neighbourhood of the great subsphere $S\cap u_0^\perp$. Then $\rho_{IL}$ drops from about
$\omega M^{n-1}$ at $u_0$ to about $\omega(1+O(M^{n-1}\varepsilon/\alpha))$ at angle $\alpha\gg\varepsilon$ from $u_0$. So
$\{\rho_{IL}\}$ is not equicontinuous as $\varepsilon\to0$.

This rules out compactness after one step. If $[L_k]\to[L]$ in $d_{BM}$, then representatives $T_kL_k$ have radial functions
converging uniformly to $\rho_L$, and $T_k$ stays in a compact subset of $GL(n)$ when the $L_k$ are sandwiched between two fixed
balls (as in the proof of Lemma 5.1(ii)). Hence $\{\rho_{L_k}\}$ would be equicontinuous. So $\{[IL]:B_n\subseteq L\subseteq MB_n\}$
is not relatively compact, and the extra steps in Lemma 7.3 are genuinely needed.

**Theorem 7.4 (strong dichotomy).** Let $n\ge3$ and $K$ any star body (in particular any origin-symmetric one). Either
$d_{BM}(I^jK,B_n)\to1$ or $d_{BM}(I^jK,B_n)\to\infty$.

*Proof.* Suppose $d_{BM}(I^jK,B_n)\not\to\infty$. Then there are $M<\infty$ and $j_1<j_2<\cdots$ with $d_{BM}(I^{j_k}K,B_n)<M$, so
there are $T_k\in GL(n)$ with $B_n\subseteq L_k:=T_kI^{j_k}K\subseteq MB_n$.
- By Lemma 7.3, after passing to a subsequence, $\rho_{I^pL_k}\to g$ uniformly, with $g$ continuous, even and
  $g\ge\omega^{e_p}>0$. Let $L$ be the origin-symmetric star body with $\rho_L=g$. By Lemma 5.1(iii),
  $d_{BM}(I^pL_k,L)\to1$.
- By Lemma 1.1 iterated, $I^pL_k=c_kS_kI^{j_k+p}K$ with $c_k>0$ and $S_k\in GL(n)$. Hence
  $d_{BM}(I^{j_k+p}K,L)=d_{BM}(I^pL_k,L)\to1$, i.e. $[L]$ is a cluster point of the orbit.
- Corollary 7.2 gives $d_{BM}(I^jK,B_n)\to1$. $\square$

*Remarks on T6.*
1. The strong form holds for all star bodies, symmetric or not, because FNRZ is only applied to the iterates
   $I^{j}K$ with $j\ge1$.
2. The basin $\{[K]:d_{BM}(I^jK,B_n)\to1\}$ is open in $\mathcal S_n$. If $d_{BM}(I^{j_0}K,B_n)<1+\delta_n$, the same holds for
   $K'$ near $K$, by Lemma 5.1(iv) iterated; then apply FNRZ. Its complement, the escape set, is closed, forward-invariant,
   and contains no class with a convex symmetric iterate (T5).
3. What remains open is that the escape set is empty ("no escape"). This proof does not touch it. Along an escaping orbit one
   still has $\beta(I^jK)\uparrow$ a limit, and $d_{BM}(I^{j+1}K,B_n)\le d_{BM}(I^jK,B_n)^{n-1}$. The limit is finite by
   Busemann's intersection inequality for star bodies (`NOTE.md` §3.3), which is used only in this remark. The crude
   Jensen-type bound $\int(\mathcal Rf)^{n-1}\lesssim(\int f)^{n-1}$ fails by a logarithm, e.g. for $f$ concentrated near a great
   subsphere, so some such inequality is genuinely needed for this remark.

---

## 8. Numerical evidence (not proof) — `code_blind/checks.py`, output in `code_blind/checks_out.txt`

Single-threaded, about 50 s. The spectral method on $S^2$ uses real spherical harmonics up to degree 40 on a $64\times128$
Gauss–Legendre × uniform grid, with $\rho_{IK}=\pi\sum_kP_k(0)(\rho_K^2)_k$.

1. **Multipliers.** $k^{(n-2)/2}v_{n,k}$ converges to the predicted constant ($n=3,4,5,7$; $k$ up to $10^5$), while
   $k^{n-2}v_{n,k}\to\infty$. This confirms the exponent $(n-2)/2$ (see the caution in (R3)).
2. **Spectral vs direct.** The spectral $\rho_{IK}$ agrees with direct great-circle quadrature to relative error $5\cdot10^{-15}$.
   The test body is far from symmetric ($\max\lvert\rho(x)-\rho(-x)\rvert=1.41$).
3. **T1.** Four non-symmetric bodies $\rho=\exp(\text{cubic})$, with $\max\rho/\min\rho$ from $2.1$ to $19$:
   - the defects $\lvert K\rvert^2\lvert I^2K\rvert/\lvert IK\rvert^3-1$ are $0.050$, $0.432$, $0.932$, $0.513$, all positive;
   - $\beta(I^jK)$ is strictly increasing for $j=0,\dots,7$ toward $3\pi^2/4=7.4022$;
   - the gap $\beta(B_3)-\beta(I^jK)$ shrinks by factors $0.54\to0.561$, approaching $(3/4)^2=0.5625$. This is consistent with
     the FNRZ linearization factor $(n-1)v_{n,4}=3/4$ for $n=3$ (the $\beta$-gap is quadratic in the deviation);
   - upper bounds for $d_{BM}(I^jK,B_3)$ (isotropic position, $\max\rho/\min\rho$) at $j=1,2,4,6,8$:
     $1.36,1.19,1.10,1.05,1.03$ and $3.12,1.29,1.13,1.07,1.04$.
4. **T4.**
   - $I^m(AB_3)=c_m(A)A^{(m)}B_3$ for $m=1,2,3$ (with $e_m=1,3,7$ and $f_m=1,1,3$) to relative error $10^{-12}$.
   - $T=\mathrm{Id}$, $m=2$: $B_3$ is compatible but not a solution ($\max\lvert\rho_{I^2K}/\rho_K-1\rvert=30$), while
     $\pi^{-1}B_3$ is a solution (error $5\cdot10^{-14}$).

## 9. Flags for the coordinator

1. **T4, solution-set clause.** False under the literal reading; corrected in Theorem 4.2(c). The existence "iff" is right,
   with $\lambda>0$ free. $\lambda=\lvert\det T\rvert^{1/n}$ is forced for even $m$; for odd $m$, $\lambda$ can be normalized to $1$.
2. **T6.** Provable in the strong form, for all star bodies. The extra ingredient beyond the weak form is Lemma 7.3, which
   needs $p=3$ steps of $I$ in $\mathbb R^3$ and $2$ in $\mathbb R^n$, $n\ge4$, and uses the correct Radon decay
   $k^{-(n-2)/2}$. The FNRZ display $k^{-(d-2)}$ is a misprint and must not be used to shortcut Lemma 7.3.
3. **Hypothesis checks.**
   - MSY is used only for $n\ge3$, for star bodies with positive continuous radial function (all iterates qualify); no symmetry
     is needed.
   - FNRZ is used only for origin-symmetric iterates $I^jK$, $j\ge1$.
   - Busemann's theorem is used only for origin-symmetric convex bodies. T5 genuinely uses origin symmetry of $K$, since it
     needs convexity of every iterate. For a non-symmetric convex $K$, convexity of $IK$ is not available from the cited tools,
     and this reconstruction gives only the dichotomy of T6, not convergence.
   - No continuity issues arise: all radial functions are continuous and positive, and every limit is taken in $C(S)$ with a
     positive lower bound.
4. **Further outputs of the same arguments.**
   - $\beta(I^jK)$ is strictly increasing unless $K$ is an ellipsoid (symmetric case), or unless $IK$ is an ellipsoid (general
     case).
   - Without MSY, any twisted periodic point satisfies $I^2K=cK$ (all $n\ge2$).
   - The FNRZ basin is open.
