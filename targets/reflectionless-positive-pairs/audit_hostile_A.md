Curated by Paata Ivanisvili

# Hostile audit A of `targets/reflectionless-positive-pairs/constructor_A.md` (N051, N052(b))

Tuesday 22 December 2026, started 08:06 PT. This version of the report, for the frozen file, was written from 08:52 PT on; it replaces a first version (08:24 PT) that described a withdrawn draft.

**Version audited: md5 `988bae9dc82278f83e37d746a6601d49`** (`MAIN_READY.txt` of 08:26 PT). Checked again at the end.
*Other versions.* My first reading was of a draft with md5 cd176a2c3648d2f7ad12da4d8e739f7c (file time 08:06 PT). The version 842a5851… named in the first order was replaced before I opened the file; I never saw it. Comparison of the draft with the frozen version: Theorem 1, Lemma A, Theorem 2 and Proposition 4 (now 6) have the same content and the same proofs in other words; the old Theorem 3 (cones over C² links) is now contained in Theorem 3(a), and its identity is (9.1); **Theorems 3, 4, Lemma B, Corollary 5 are new** and were read line by line twice.
*Read:* the file; the output files of `code_A/`; [P] = `paper/reflectionless-higher-codimension/main.tex` (md5 6c44dd35…, Sections 1–5, 8 completely; for the new proofs again (F1)–(F6), (2.12), Lemmas 2.3, 2.4, Section 3.2 with (3.4), Theorem 4); [RSF] = `targets/riesz-square-function/constructor_A.md` (md5 6593ef59…, Sections 1–5).
*Disclosure.* While listing the folder I printed the first 300 bytes of `blind_reconstruction_A.md` (title, date, clock times; no mathematics). I read nothing else of any `blind_*` file.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1 (multipliers of 𝖪_{α,β}) | **VALID** |
| Its use as answer to question (1) ("negative answer for the present method") | **VALID WITH FIXES** (F1): the method needs positivity only for *nonnegative* measures; the missing half is short and is supplied in Section 2 (mine) |
| Lemma A, Theorem 2 (cones are singular only at the vertex if (n−1,d−1) is good), list of new pairs | **VALID** |
| Theorem 3 (a), (b), (c), (d) (first variation, all pairs), and the example after it | **VALID** |
| Lemma B, Theorem 4 | **VALID** |
| Corollary 5, the cases of polyhedra and of C² submanifolds, the remark on good pairs | **VALID** |
| Proposition 6 (a), (b), (c) | **VALID** |
| Section 3 (where goodness is used), identity (9.1) | **VALID** |
| Section 11 (text for the sheets) | first paragraph acceptable; the *Remark* is **not accepted** as worded (F2). Accepted wording in Section 7 |

No fatal, no major and no minor error in the proofs. The open question itself (N051, N052(b) for 2 ≤ n ≤ d−2) is not settled, and the file says so.

## 2. Theorem 1, and the claim that the reflectionless identity determines the kernel

*(a)* The two terms −K(y)·K(z) are cancelled by the coefficient α+β; near the diagonal |K(y)−K(z)| ≤ C|y−z|. Correct; [RSF, 4.2, 4.3] use nothing else.
*(b)* 𝖪_{α,β} = (α+β)𝖤−(β/(s−1))𝖡 is correct. [RSF, (4.5), 4.7] hold for all pairs, so 𝖡 contributes 0 at τ = 0 for l ≠ 1. For 𝖤: ε_l = O(e^t) at −∞ for l ≠ 1 (the leading term has degree 1), O(e^{−st}) at +∞; so Λ_l is analytic in −s < Re ζ < 1. The poles of K_l on the closed strip are ζ = −1 for l = 0 (cancelled by 1+ζ), ζ = 0 for l = 1 (excluded) and points of the boundary. So b_l(0) = −(α+β)c_sκ_l, c_s > 0, with κ_0 < 0 and κ_l > 0 for l ≥ 2.
*Own check* (`code_audit_A/multiplier_zero.py`, other method: graded quadrature of the Funk–Hecke coefficients): (s,d) = (2,4), (3,7), (6,12), (5/2,3), (4,16), l = 0, 2, 3, 4, four choices of (α,β): agreement to all five digits.
*(c)* Correct.

**Attack: does the identity determine the kernel?** The text calls the paragraph "Why this class" an explanation and Theorem 1 a statement about the family only. This is the right claim. What is true:
1. If a kernel is built from a(y)·K(y−z), b(y)(Φ(y−z)−Φ(z)), c(y)·K(z) and is homogeneous and O(d)-invariant, then a, c ∈ ℝK and b ∈ ℝ|·|^{−s−1}. Dropping the invariance does not help: the average over O(d) of a nonnegative kernel is nonnegative and lies in the family.
2. The normalization by decay does not matter: γK(y)·K(z) changes only the part of degree 1, and the conflict between l = 0 and l = 2 remains.
3. Consistency test: for a plane u = 0 on Σ, so the energy per scale of every 𝖪_{α,β} must vanish, that is Σ_{l≠1}κ_l‖σ_l‖² = 0 for the uniform measure σ on S^{n−1} ⊂ S^{d−1}, s = n. The partial sums tend to 0 like 1/L for (2,3), (2,4), (3,5), (4,8), (6,12) (`multiplier_zero.txt`).
4. It does not follow that a null form cannot be controlled at one point by another argument. The file says this.

**(F1) Gap in the use of Theorem 1, with repair (the repair is mine).** Theorem 1(c) gives a *real* density with a negative value. The method uses positivity only for nonnegative measures, and a form can be nonnegative on these although a multiplier is negative. For s ≥ 2, so for all integers n ≥ 2, the stronger statement is true:
> **Addition to Theorem 1.** Let s ≥ 2. Then ∬𝖪_{α,β}(y,z)ρ(y)ρ(z)dydz ≥ 0 for all 0 ≤ ρ ∈ C_c^∞(ℝ^d∖{0}) if and only if α+β = 0, α ≥ 0, and (α = 0 or (s,d) is good).

*Proof.* Let ρ_ε(y) = |y|^{s−d}w(y/|y|)χ(ε log|y|), 0 ≤ χ ∈ C_c^∞(ℝ), χ ≢ 0, 0 ≤ w ∈ C^∞(S^{d−1}). As in [RSF, 4.8], ε∬𝖪_{α,β}ρ_ερ_ε → c_χΣ_lb_l(0)‖w_l‖², c_χ > 0, w_l the component of degree l of w. For even w this is −(α+β)c_sc_χΣ_{l even}κ_l‖w_l‖². If α+β < 0, let w = 1: the limit is a positive multiple of κ_0 < 0. If α+β > 0, let w → δ_θ+δ_{−θ}: then ‖w_l‖² → 4N_l/|S^{d−1}| for even l, where N_l ≍ l^{d−2} is the dimension of the space of harmonics, and κ_l ≍ l^{s−d−1}. As Σl^{s−3} = ∞ for s ≥ 2, Σ_{l even}κ_l‖w_l‖² → +∞, and the limit is negative for a suitable w. If α+β = 0 and α < 0, take w = 1+δY_1: only b_1(0) > 0 of 𝖡 survives. If α+β = 0, α > 0 and (s,d) is not good, take ρ = |y|^{s−d}(1+cos(τ₀log|y|))χ(ε log|y|) with b_0(τ₀) < 0. ∎

For reflectionless measures themselves the sign is still unknown ([P, Section 8]).

## 3. Lemma A and Theorem 2: which class is preserved?

*Lemma A.* (i) correct. (ii) f vanishes outside {|w| < ϱ}, which costs C/ϱ; far along the line only y ∈ supp f contributes; near the diagonal the double integral in t, t' is at most C|w−w'|^{2−n}, integrable because ν has dimension n−1. The kernel becomes c_nw|w|^{−n}, the Riesz kernel of dimension n−1. (iii) correct. So **the class is preserved exactly**: 𝓡(d,n) goes to 𝓡(d−1,n−1), and "u constant on the support" goes to "u affine on the support". The cross-section is not claimed to be conical, and this is not needed.
*Theorem 2.* Blow-ups at θ ≠ 0 are invariant along θ and u = 0 on Σ, both for all pairs ([P, Lemma 5.3 and its proof]); the second property passes to the blow-up. [P, Theorem 3(i)] is available for an *affine* minorant, for all constants, and for dimension n−1 ≥ 2: this is what is used. Flat blow-ups give regularity ([P, Lemma 2.3(i)]). S = ∅ implies flat: correct.
*List of pairs:* recomputed by hand and by `code_audit_A/pairs.py` (d ≤ 120): (4,d) with d ≥ 16, (5,13)–(5,16), (6,12), (6,13), (8,13), (12,16); nothing else. Equality in the criterion does not occur for integers.

## 4. Theorem 3

**6.1.** nI−rI'+rJ' = ∫Z·dβ: correct; (6.2) follows with open balls.
**6.2, Step 1.** (6.3): trace of D²ũ over T_x⊕ℝe_{d+1} in ℝ^{d+1}; the component of (x−y,s) orthogonal to this space is (x−y)^⊥. (6.4): ϕ = ∂_sΦ, and H_x does not depend on s; so the sign is right. (6.5): u = τ on G is used exactly here. The terms P_x∇ϕ·∇f cancel; Z_s is a smooth field with compact support for every s > 0, so δV(Z_s) = 0 is all that is used about V. Boundary term at s₁: at most Cs₁|X|^{−n−1} on supp ζ, because f ≤ Λs on G; it tends to 0. Shells: |∇ζ| ≤ C/|X|, |ϕ∇f|+|f∇ϕ| ≤ C|X|^{−n}, measure ≤ Cr^{n+1}: bounded, uniformly in a, b. Both terms on the left are ≥ 0 on G. So (6.7) holds, and the base point may be any point of ℝ^d.
**Step 2.** The integral in (6.7) is scale invariant (D_j(x,s) = R_jD(R_jx,R_js): correct), so its part at the scale R_j tends to 0. The lower bound V(B_r) ≥ c₁ω_nrⁿ follows from (6.2) at a point of density. V lives on G only, but D contains all of μ; so the limit shows supp ν ⊂ x+T for the whole blow-down ν. (F5) and (F6) finish the proof. No regularity of S and no positivity of a three-point form is used.
**6.3.** [P, (3.4)] holds at every point of Σ∖S, |∇u_ε| ≤ Λ, 𝓗ⁿ(S) = 0: dominated convergence. The step from C¹ functions θ to Borel functions is the uniqueness of a finite signed measure on ℝ. {u = τ}∖S is open in Σ because u is locally constant on Σ∖S. Correct.
**6.4.** [P, (2.12)] gives a uniform Hölder condition for the tangent planes; with g_j → g this gives Dg_j → Dg. The weights converge weak-*, the first factor uniformly; the bounds c₁, C₁ pass to the limit; S(μ) has measure 0. Correct.
**6.5.** (c) compactness, then a blow-up at 0, then (b); (d) blow-down, (b), (F6). Correct; |δV_{x,r}|(B_R) = r^{1−n}|δV|(B(x,rR)).
*Example after the theorem:* a component G of Σ∖S is relatively closed in Σ∖S, so Ḡ∖G ⊂ S; the cut-off of 7.6 needs only V(B(x,r)) ≤ Crⁿ. Correct.
*Cones over C² minimal links* (Theorem 3 of the draft) are a special case of (b): the vertex is an 𝓗^{n−1}-null set, so V is stationary across it (same cut-off). No C² regularity is needed in Theorem 3 itself; V is a rectifiable varifold with tangent planes on Σ∖S.

*Own checks of (6.6).*
1. By hand, with q ≠ 0: V = 𝓗ⁿ⌞L₁, μ = 𝓗ⁿ⌞(L₁∪L₂), parallel planes at distance 1, base point at distance a > 0 from L₁. With b as in [P, (1.3)], ∫_{L₁}ϕdx = bs(a²+s²)^{−1/2}, f = b(s+(1+s²)^{1/2}−1), ∫_{L₁}q dx = 3a²bs(a²+s²)^{−5/2} = −∂_s²∫_{L₁}ϕdx. The left side is 2b², which is the flux through large half spheres; small spheres contribute 0. For a = 0 one gets b², as in the file.
2. Numerically, for a singular stationary V on a part of the support (`code_audit_A/stationary_y_cone.py`): n = 2, d = 3, Y and Y' two systems of three half-planes at 120° with different edges, μ = 𝓗² on Y∪Y', V = 𝓗² on Y. (6.6) per unit of log-scale: 63.79918 = 63.79918. For a single half-plane of Y, which is not stationary, the two sides differ (22.378/23.365, 18.738/18.375, 22.683/22.059). So the edge contributes exactly when V is not stationary.

*Remark (mine, not needed; for the record).* For δV ≠ 0 the same computation has the additional term ∫_0^∞δV(Z_s)ds, and |Z_s| ≤ C|X|^{−n} on supp V. So ∬(ϕD+fq)dVds ≤ C+C∫|x−x₀|^{1−n}d|δV|(x) for every base point x₀. Hence, for all pairs: *if u is constant on a Borel set G ⊂ Σ∖S, V = ϖ𝓗ⁿ⌞G, limsup_{r→∞}r^{−n}V(B_r) > 0 and ∫(1+|x|)^{1−n}d|δV|(x) < ∞, then μ is flat.* (Take x₀ with ∫|x−x₀|^{1−n}d|δV| < ∞ and argue as in Step 2.) So on a measure that is not flat every level piece that is large at infinity has a boundary or a curvature of divergent size.

## 5. Lemma B, Theorem 4, Corollary 5

**Lemma B.** Case 1: signs of the boundary terms are right; the weights ϖ_i are bounded above and below. Case 2: the alternative is Stiemke's lemma, σ can be taken in W^⊥; the hypothesis of (F4) holds with e = −σ for every ϱ because y·σ ≥ 0 on Σ; the integral over a cone in P_{i₀} is ∫dt/t. Correct.
**7.1.** 𝓒 is closed under rescaling at points of supp m and under limits: checked for both density bounds with open balls, for 0 ∈ supp m and for supp m ⊂ S(ν) ([P, Lemma 2.3(iii)]).
**7.2.** [Mat95, Theorem 6.9] is used in the right directions: infinite upper density only on an 𝓗^{n−1}-null set, since λ is finite; λ(S_M) ≥ c𝓗^{n−1}(S_M). The lower bound for λ at points of S_M is Theorem 3(c). Points of supp m are limits of rescaled points of S_M because λ_j of the complement tends to 0. Correct.
**7.3.** Since σ₀ is constant, (y−x)·σ₀ is antisymmetric and the double integral over B_R×B_R vanishes; the rest is at most Mrⁿm(B_R∖B_{R−r}); averaging over R ∈ [2,3] gives Mm(B_3). Correct.
**7.4.** Scaling of the double integral, choice of a Lebesgue point of the countably many functions A_{1/k}, A_{1/k}(x) → 0: correct. The product measures converge because (6.8) contains the tangent planes. (7.2) follows.
**7.5.** W ⊂ T_y and y ∈ T_y almost everywhere. dim W ≥ n−1 by the upper bound for m¹. dim W = n: Σ¹ ⊂ W, (F5). dim W = n−1: S(ν¹) ⊂ supp m¹ by Theorem 3(c) for ν¹, |δV¹| = m¹; so N = Σ¹∖W is a closed C¹ submanifold of ℝ^d∖W with T_y = W⊕ℝy at *all* its points, by continuity. The flow argument is correct for a C¹ manifold (existence in N by Peano's theorem, uniqueness in ℝ^d). The set of directions is compact and discrete. Lemma B gives the contradiction. Correct.
**7.6, 7.7.** Correct. For polyhedra: 𝓗ⁿ⌞Σ is a locally finite sum over the n-planes that occur, so δV is carried by faces; on Σ∖S the tangent plane is continuous with locally finitely many values, so δV = 0 there; then β = 0, V is stationary, and Theorem 3(b) applies.
*Good pairs:* [P, Theorem 4(i)] gives dimension ≥ n−1+α for S∩B(x,r), so 𝓗^{n−1}(S∩B(x,r)) > 0 and |δV|(B(x,r)) = ∞ by Theorem 4. Correct.
*Consistency:* on a cone over a C² link h is homogeneous of degree −1, so it lies in weak Lⁿ but, unless h = 0, not in Lⁿ near the vertex. So Corollary 5 says nothing about such cones; they are open for the remaining pairs.

## 6. Proposition 6, Section 3, (9.1)

*Proposition 6.* (a) mixed term: far pairs ∬e^{−|t−t'|} over a corner, comparable pairs in a bounded number of scales; F_x(b) → ∞ by [P, Lemma 5.4(ii), Theorem 3(ii)] and (F6). (b) antisymmetry and an annulus of small measure; C does not depend on b. (c) (F3) for the linear part. Correct.
*Corollary of (c) (mine), good pairs:* μ is flat if u(y) ≥ ℓ(y)−C(1+|y|)^{1−δ} on Σ for an affine function ℓ and some C, δ > 0. (The integrand in (c) is then at most C_x|y−x|^{−n−δ}.) This improves [P, Theorem 3(i)], and it does not follow from the descending curves of [P, Theorem 4(iii)].
*Section 3.* The table is correct where I checked it; the exception [P, Theorem 5(iii)] is now listed.
*(9.1).* No boundary term at the vertex occurs, because everything is evaluated at |x| = 1 and the height s plays the role of the radius. Own check in codimension two with non-uniform density (`code_audit_A/cone_identity_curve.py`, cone over (a cos φ, a sin φ, b cos 2φ, b sin 2φ), right side ∫_{Σ_1}u): 5.797830/5.797823, 19.844855/19.844838, 28.212902/28.212866, 21.165569/21.165505 for a = 0.95, 0.8, 0.5, 0.3.

## 7. What deserves a place on the sheets

- **Theorem 3, the main part of Theorem 4 and the two cases of Corollary 5: yes**, as one new theorem on N051 and one sentence on N052. It gives flatness for *all* pairs under conditions on the regularity of the support; so far the sheet has such a result only for the pairs with d ≤ 11 or min(n,d−n) ≤ 3 (smooth supports, supports with a boundary of locally finite mass).
- **Theorem 2: yes**, one sentence on N051.
- **Theorem 1: at most one sentence** under "What remains open" on N051, not as a result.
- **Corollary of Proposition 6(c): optional**, half a sentence in Theorem C(iv) of N051.
- Lemmas A, B, (9.1), the rest of Proposition 6, Section 9: no.

**Accepted wording, N051** (after Theorem E; the letter for the support is G there):
```latex
\begin{theorem}[first variation of the support, all pairs]\label{thm:F}
Let $2\le n<d$, and let $\mu$, $c_0$, $C_0$, $G$, $S$ and $u$ be as in Theorem~\ref{thm:D}. For a Borel set $A\subset G\setminus S$ and a vector field
$Z\in C^1_c(\R^d;\R^d)$ let $\delta_A(Z)=\int_A\operatorname{div}_GZ\,d\mathcal H^n$, where $\operatorname{div}_G$ is the divergence along the tangent spaces of $G$.
Let $|\delta_A|(U)\in[0,\infty]$ be the total variation of $\delta_A$ in an open set $U$.
\begin{enumerate}
\item[\textup{(i)}] $\mu$ is flat if $\delta_{G\setminus S}=0$, and also if $\delta_A=0$ for some $A$ with $\mathcal H^n(A)>0$ on which $u$ is constant. For example,
$\mu$ is flat if one connected component of $G\setminus S$ is a minimal submanifold of class $C^2$ that is closed in $\R^d$.
\item[\textup{(ii)}] There is $c=c(d,n,c_0,C_0)>0$ such that $|\delta_{G\setminus S}|(B(x,r))\ge c\,r^{n-1}$ for all $x\in S$ and $r>0$. If
$R^{1-n}|\delta_{G\setminus S}|(B(0,R))\to0$ as $R\to\infty$, then $\mu$ is flat.
\item[\textup{(iii)}] If $|\delta_{G\setminus S}|(U)<\infty$ for an open set $U$, then $\mathcal H^{n-1}(S\cap U)=0$.
\item[\textup{(iv)}] $\mu$ is flat if $G$ is a locally finite union of closed $n$-dimensional convex polyhedra, or a closed submanifold of class $C^2$ whose mean curvature
belongs to $L^n(\mathcal H^n|_G)$.
\end{enumerate}
\end{theorem}
\noindent\emph{Idea.} Let $u=\tau$ on $A$, and let $f(x,s)$ be the potential of $\mu$ at height $s$ over $\R^d$, minus $\tau$. On $A\times(0,\infty)$ we have
$0\le f\le Cs$; the trace of $D^2f$ on the tangent space of $A\times\R$ is $D(x,s)=(n+1)\int|(x-y)^\perp|^2(|x-y|^2+s^2)^{-(n+3)/2}d\mu(y)\ge0$, and the same trace for
$\phi=s(|x|^2+s^2)^{-(n+1)/2}$ is $\le0$. If $\delta_A=0$, Green's formula on the part $\rho<(|x|^2+s^2)^{1/2}<R$ of $A\times(0,\infty)$ bounds
$\iint\phi D$ by a constant that does not depend on $\rho$ and $R$. The integral is scale invariant, so its part at large scales is small; hence one blow-down of $\mu$
lies in an $n$-plane, and Theorem~\ref{thm:B} applies. If $\delta_{G\setminus S}=0$, then $\delta_A=0$ for every level set $A$ of $u$. Part (ii)
follows by compactness. In (iii) two blow-ups and the monotonicity formula lead to a union of half-planes with a common edge, which is excluded by (i) and by an
estimate at points with a touching ball.

\noindent For conical measures and more pairs: if $n\ge3$, and $d\le12$ or $\min(n-1,d-n)\le3$ (for example $n=4$ and every $d$), then a conical $\mu$ that is not flat
has $S=\{0\}$. (A blow-up at $x\in G\setminus\{0\}$ is the product of a line and a measure of the class for $(n-1,d-1)$ whose potential is affine on its support, so
Theorem~\ref{thm:C}(iv) applies to it.)
```
*"What remains open" on N051:* replace "only (i)–(iii) of Theorems C and D and (iv) of Theorem E are known" by "only (i)–(iii) of Theorems C and D, (iv) of Theorem E and Theorem F are known", and add after this sentence:
```latex
The quadratic forms that are known to be positive for more pairs (problem N041) contain terms that cancel only after integration over the base point. At a fixed point
the reflectionless condition controls a two-parameter family of kernels, and in this family only the positive multiples of the kernel $B$ of the outline above give a
nonnegative form, and only for these pairs.
```
("These pairs": d ≤ 11 or min(n,d−n) ≤ 3, and the additional pairs with min(n,d−n) = 4, d ≤ 15 and min(n,d−n) = 5, d = 12 that the preceding sentences name. When recording, write them out if the order of the sentences changes.)
*Optional, second case of Theorem C(iv) on N051:* "the potential satisfies $u(y)\ge\ell(y)-C(1+|y|)^{1-\delta}$ on $G$ for an affine function $\ell$ and some $C,\delta>0$, in particular if it is bounded below on $G$ by an affine function".
*N052,* one sentence after Theorem D: "For all $2\le n<d$, $\mu$ is also flat if $\mathcal H^n|_G$ is a stationary varifold (a generalized minimal submanifold), if $G$ is a locally finite union of convex polyhedra, or if $G$ is a closed $C^2$ submanifold with mean curvature in $L^n$ (problem N051, Theorem F)."
*`our_status`, N051 (one clause, recommended):* after "almost constant on the support" insert "if the support is a locally finite union of convex polyhedra or a stationary varifold (a generalized minimal submanifold)". N052: no change. The label stays "partial".

**Not accepted:** the *Remark* in Section 11 of the file ("there only the kernel with ψ(…) ≤ … is available"). It says more than Theorem 1 proves, and a reader of the sheet cannot decode it. The sentence above replaces it.

## 8. Fixes (all minor and completely specified)

- **F1** Add the *Addition to Theorem 1* of Section 2 as an erratum or remark to the file, or restrict the answer to question (1) by "for real densities".
- **F2** Replace the *Remark* of Section 11 by the sentence accepted above.
- F3 (optional) 6.2: say that G in Step 1 may be any Borel set with u = τ on it and that the base point need not belong to G; Step 2 is the only place where a point of density is used.

Nothing in the statements of Theorems 1–4, Corollary 5, Proposition 6 has to be changed.

## 9. Novelty

- **Theorem 3, 4, Corollary 5: new as far as I can tell.** The tools are classical: Green's formula, the monotonicity formula, tangent varifolds, the trace of the Hessian of |x−y|^{1−n} on (n+1)-planes. The use of s|X|^{−n−1} as a positive supersolution on A×(0,∞) and the splitting of the first variation by the level sets of u are the new steps. For n = d−1 everything is contained in the flatness theorem in codimension one; new content only for 2 ≤ n ≤ d−2.
- **Theorem 2:** Federer's dimension reduction combined with [P, Theorem 3(i)]; the statement is new as far as I can tell. **Theorem 1:** a computation with the classical formula for Riesz potentials of |z|^{−b}Y_l; new as a statement about this family, of interest only for the method. **Proposition 6:** new, auxiliary.
- *Searches* (08:20 and 08:47 PT): arXiv abstracts, "reflectionless measures" (9 hits, all titles read), and "Riesz transform", "Riesz kernel", "Riesz potential", "singular integrals", "reflectionless", "uniform measures" combined with "stationary varifold", "first variation", "minimal submanifold", "mean curvature", "varifold", "cone": no relevant hit; three web searches. In the full texts of arXiv:2609.32179 (Chen–Liu–Liu: graphs, finite orthogonal energy, exterior flatness), arXiv:1307.1156, 1409.8556, 1507.08329 (Jaye–Nazarov), of Tolsa's survey and of the preprint on uniform rectifiability in higher codimension the words varifold, first variation, mean curvature, minimal surface/submanifold/cone do not occur in this connection. The known theorems on Riesz potentials that are constant on a boundary (Fraenkel, Reichel) concern volume potentials of domains. The search was short.

*Times* (PT): 08:06 start; 08:24 first version (draft); 08:26 new frozen version; 08:52 this version; end of the audit 08:55, md5 of `constructor_A.md` unchanged.
