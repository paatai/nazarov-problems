Curated by Paata Ivanisvili

# Hostile audit A: multipliers |ε_J| ≤ 1 and ε_J = ±1 in the weighted weak-type (1,1) problem (N026)

**Files audited:** `constructor_A.md` (md5 938cada9a8c5ea1bc8a9d5e8e33d5204; one-sided level sets {T_εφ ≥ λ}), `constructor_A_twosided.md` (md5 9d44d743134a689366ec08e22d09f271; level sets {|T_εφ| ≥ λ}; it appeared at 23:43 PT while the audit was running and is audited here as well, with separate verdicts), code in `code_A/`.
**Read first:** the sheet N026; arXiv:1506.04710v1 (complete TeX of §§2–4), arXiv:1612.03958v1 (§§1–3), and the published version of the latter, Anal. PDE 11 (2018), 2089–2109 (§§1–2). No statement file or reconstruction made for the independent check was read before the verdicts below were written.
**Times (PT):** 21 December 2026, 23:20 – 22 December 2026, 00:20.

## Verdicts

| claim | verdict |
|---|---|
| Theorem 1 (weight by weight replacement, {ψ ≥ 1}) | **VALID** |
| Theorem 2 (C_{[−1,1]}(Q) = C_±(Q) for every Q ≥ 1, one-sided level sets, on I and on ℝ) | **VALID** |
| Theorem 3 (one-sided Bellman functions coincide for x_3 > \|x_1\|x_5) | **VALID** (for the definition with step functions; fix F3 connects it with the definition of the source) |
| Corollary 4 (two-sided level sets, factor 2) | **VALID**, superseded by Theorem 6 |
| Remark on pairs of weights | valid for step weights; do not use on the sheet (F5) |
| Theorem 5 (weight by weight replacement, {\|ψ\| ≥ 1}) | **VALID** |
| Theorem 6 (equality of the constants for the quasi-norm of L^{1,∞}(w), on I and on ℝ) | **VALID** |
| Theorem 7 (two-sided Bellman functions coincide for x_3 > \|x_1\|x_5) | **VALID** (F3 as for Theorem 3) |
| **the two files together** | **VALID WITH FIXES** (only wording and references, F1–F6; no mathematical change) |
| novelty | **NEW AS FAR AS I CAN TELL** (Theorems 1–3, 5–7); the unweighted case is known (credits in F4) |

**Does it answer the question as asked?** Yes, in both readings.
* In both sources the weak-type estimate is written with one-sided level sets: (3.2) of arXiv:1506.04710 (`> λ`), (1.1) of arXiv:1612.03958 (`≥ λ`), (2-3) of the published version (`> λ`). The words "weak norm estimate" in the question (arXiv:1506.04710, §3.4) refer to the function 𝔹 of (3.2). This is Theorem 2 (and Theorem 3). (`>` and `≥` give the same constants.)
* The sheet writes ‖T_ε‖_{L¹(w)→L^{1,∞}(w)}, i.e. {|T_εφ| > λ}. With the first file alone the answer to the question *of the sheet* would have been only "equal up to the factor 2". Theorem 6 gives equality, so the sheet's question is answered literally.
* Dyadic A_1 on an interval and on ℝ: the constants agree (§3.5; checked, see below).

## The proof, step by step

### One-sided case (`constructor_A.md`)
1. *Coordinates.* p = (1−y−x)/2, q = (1−y+x)/2; a step (x,y) → (x±d, y±εd) has Δp·Δq = −(1−ε²)d²; conversely ΔpΔq ≤ 0 gives |ε| ≤ 1 with d = (Δq−Δp)/2. ψ ≥ 1 is p+q ≤ 0, so P ∈ R. Correct.
2. *Class 𝒞_J.* Mean and minimum of w̃ on L are w_J, m_J; label n has the relative measure |n|/|J|; every dyadic subinterval that contains a terminal interval belongs to some 𝒞_{J′}. All nodes J′ occur, because every leaf label occurs and is reached only through its ancestors; so [w̃]_{A_1} = [w]_{A_1}, not only "≤". Correct.
3. *(P1)–(P4).* (P2): for x ≥ 0 and P ∈ R the smaller coordinate is p; with all signs −1 one has 1−ψ̃ = 2p+φ̃, which is 2p ≤ 0 off E; for x < 0 with all signs +1, 1−ψ̃ = 2q−φ̃. The exceptional set E is counted in the defect, and the cost is exactly m_J|x| for every η; so the limit δ → 0 is m_J|x|. Correct.
4. *(P5), (P6).* Waiting on the line q = const; leftover mass 2^{−k} with cost m_J(p+2^{−k}q) in total. Midpoint convexity in p for each fixed q (all of ℝ), local boundedness from (P2), (P5), Bernstein–Doetsch, perspective function. Correct.
5. *Lemma 5.* Case 1: p_+ ≤ 0, q_− ≤ 0, and |x_−| ≥ p_−, |x_+| ≥ q_+. Case 2: P = q_−A+(1−q_−/q_+)½P_+ with A ∈ {q = 1}; the use of (2) (positions in R are paid with m_J ≤ m_{J_±} before the split) is legitimate. Case 3: α/q_++β/p_+ = 1 and α/q_−+β/p_− = (uv−v+v−1)/(uv−1) = 1. Correct; the cases p_+ = p_− or q_+ = q_− are included.
6. *Theorem 1.* Induction over generations; at a leaf either P_n ∈ R (n ∈ T) or no T in n. δ′ = δ/(1+|I| max w) is enough for (b) and (c). Correct.
7. *Theorem 2.* Step functions: δ → 0 at a fixed constant C_±(Q). General φ, w: [E_nw]_{A_1} ≤ Q, |φ_n|w_n ≤ Q E_n(|φ|w) (uniform integrability), ψ_n → ψ a.e. (Burkholder; φ ∈ L¹ because w ≥ ⟨w⟩_I/Q), Fatou, and w = w_n in measure on intervals of generation n. The line: periodic extension of w keeps the A_1 constant on every dyadic interval of ℝ; the ancestors of I contribute x_0(½−Σ_{k≥2}2^{−k}) = 0; in the other direction w(I_{k−1}) ≤ (1−1/(2Q))w(I_k), so the ancestors' terms on I_N are a constant r_N → 0. Correct.
8. *Theorem 3.* Midpoint concavity in x_3 (first Haar coefficient 0), boundedness, hence continuity for x_3 > |x_1|x_5; correction of x_3 on a small terminal interval. Correct. The boundary x_3 = |x_1|x_5 is rightly excluded (there is no room for δ).

### Two-sided case (`constructor_A_twosided.md`)
1. (2): a step with ΔpΔq ≤ 0 and midpoint in the open square C cannot end at O = (0,0) or O′ = (1,1): then ΔpΔq = 4pq or 4(1−p)(1−q) > 0. Correct.
2. (G1)–(G3): as before; for max(p,q) ≥ 1 apply the first case to −ψ. T prescribes only |ψ| ≥ 1, not the sign; this is what makes the statement true (with prescribed signs it fails).
3. *Lemma 8.* 𝒢 ∋ −m_J|x|; lower bound −m_J on C by separate concavity between the two vertical sides of C, which lie in R; so V_J is finite, separately concave, locally bounded, continuous; V_J = −m_J|x| on R. 𝒲_J is attained because V_{J_±} ≤ −m_{J_±}|x| and |P_+−P_−| = |x(P_+)−x(P_−)| for axis-parallel pairs. (iii) −g_J ∈ 𝒢, so g_J ≤ −V_J, which is the direction that is needed. Correct.
4. *Proposition 9* (every superjet of V_J at Z ≠ O, O′ has an eigenvalue ≥ 0). On R, including ∂C∖{O,O′}, V_J is affine on a line through Z (or T-free: constant on x = const). In C, case (α): min(V_J, φ−η) is separately concave (locally, hence globally), still ≥ 𝒲_J, and h_J = −∞ on C since T has a leaf in J; contradiction to minimality. Case (β): maximum of Θ on {q_+ = q_−}; it is interior, c ∈ C gives q_± ∈ (0,1), so Z_± ∉ {O,O′}; penalization; theorem on sums (I compared the statement with Theorem 3.2 of Crandall–Ishii–Lions: it is quoted correctly, and is applied to continuous functions on ℝ² with polynomial Φ); by induction there are d_± ≠ 0 with X_1d_+·d_+, X_2d_−·d_− ≥ 0; one linear condition for (α,β) makes the penalty vanish; the strictly concave φ and the term η give a contradiction for small κ. The constant c_0 does not depend on κ. Correct.
5. *Proposition 10.* sup F is attained if positive (F ≤ −1 for large |P_±|, since |Δp|+|Δq| = |x(P_+)−x(P_−)| when ΔpΔq ≤ 0); F ≤ 0 for ΔpΔq = 0 and for P ∈ R; so a positive maximum lies in the *open* set ΔpΔq < 0, P ∈ C, P_± ∉ {O,O′}. There P_± can be moved in all directions; along (αd_+, βd_−) with ½(αd_++βd_−) parallel to the p-axis, V_{J_±} are not strictly concave and V_J is concave. The theorem on sums makes this rigorous; the quadratic form of the penalty and its image vanish on ξ. Correct. This is the heart of the proof and I tried hard to break it; I found no gap.
6. *Theorems 5–7:* as in the one-sided case. Correct.

*Remark (simplification, optional).* The second proof contains the first: in the one-sided problem V_J is linear on rays from O, so Proposition 9 is immediate for Z ≠ O and Proposition 10 gives Lemma 5.

## Own computations (`code_audit_A/`, written from the statements, independent of `code_A/`)
* `exact_min_cost.py` (log `exact_min_cost.log`), one-sided: g_J restricted to p+q = 1 is a convex piecewise linear function that can be computed *exactly* in rational arithmetic (Minkowski sums and convex hulls). 1500 random weighted trees of depth 1–3: 41 325 pairs (P_+,P_−) with ΔpΔq ≤ 0, including positions on and beyond the axes: 0 violations of Lemma 5, equality in 5696 cases. End to end: 36 133 strategies with |ε_J| ≤ 1 (random and optimized): the minimal ±1 cost is never larger; ratio 1 occurs. Power of the test: with ΔpΔq > 0 the inequality fails in 1987 of 48 675 cases.
* `explicit_replacement.py` (log), one-sided: Theorem 1 carried out in rational arithmetic on 300 random data sets with 3, 5, 7 waiting steps (972 876 nodes in the largest run). A separate routine recomputes everything from the terminal intervals: all steps are exactly ±1, means and the law of w are unchanged, all pairs (mean, minimum) are old ones, the cost never increases, and the lost level set is 3.4·10⁻², 8.6·10⁻³, 2.1·10⁻³ (factor 4 for two more waiting steps, as predicted).
* `twosided_lattice.c` (log), two-sided: minimal costs for ±1 moves and for |ε| ≤ 1 moves on the lattice (1/N)ℤ², split end points outside the square allowed. Depth 1 (100 trees): difference ≤ 5·10⁻¹⁶. Depth 2 (60 trees, N ≤ 48): ≤ 4.2·10⁻⁴; depth 3 (20 trees, N ≤ 36): ≤ 7.7·10⁻⁴. For the trees with a visible difference it behaves like c/N: depth 2: 3.22, 2.35, 1.80, 1.21 ·10⁻⁴ for N = 32, 48, 64, 96 (c ≈ 0.0116); depth 3: 6.79, 5.77, 4.97, 3.85 ·10⁻⁴ for N = 48, 60, 72, 96 (c ≈ 0.041). This is a lattice effect (rescaled positions are not lattice points) and tends to 0 as the theorem says. With |ε| > 1 allowed the gain is ≥ 0.019 and does not depend on N.
* `prescribed_signs.c` (log): the remark that prescribed signs of ψ destroy the equality is right. Two leaves of weight 1, ψ ≥ 1 required on one and ψ ≤ −1 on the other, start φ = 0, ψ = ½: minimal cost 0.5417 for ±1 and 0.5 for |ε| ≤ 1, the same numbers for N = 8, 16, 24.
* `code_A/replace_eps_by_signs.py` was rerun (400 data sets, same result as the log with 4000); the other scripts of `code_A/` were read.

## Required fixes (wording and references)
**F1.** The status line, "Not proved: equality for the two-sided level sets …", Corollary 4 and the item "Open" of §4 in `constructor_A.md` are superseded by `constructor_A_twosided.md`. Add an erratum there; the sheet must state the final result (both kinds of level sets).
**F2.** The numbers "Corollary 2.7", "§2.6", "(1.1)", "Lemma 3.1", "Remark 2.5" are those of **arXiv:1612.03958v1**. The published version (Anal. PDE 11 (2018)) is rewritten: it has *no* section on the coincidence of 𝐁_± and 𝐁_ε, its Theorem 2.7 is the one-step inequality with |ε| ≤ 1, its Theorem 2.14 the exact unweighted function. The sheet quotes the published version with the numbers of the preprint; write "arXiv:1612.03958, Corollary 2.7" etc.
**F3.** Theorems 3 and 7 define 𝐁 by step functions φ, w. In the source φ has finitely many Haar coefficients and w is a general A_1 weight. The two definitions agree: for φ of generation N and n ≥ N replace w by E_nw; mean, cost, level set and [·]_{A_1} ≤ Q are kept, and min E_nw ↓ ess inf w; finally 𝐁 is nonincreasing in x_5 (put data that differ only in x_5 on the two halves). One sentence is enough.
**F4.** Credits. (i) The coordinates in which ±1 steps are axis-parallel are Burkholder's zigzag martingales (Ann. Probab. 12 (1984), 647–702, §3). (ii) For w ≡ 1 the equality of the *constants* is classical: both are 2, for {|T_εφ| ≥ λ}, also for dyadic martingales (Burkholder, Ann. Probab. 7 (1979), 858–863, and 1984, Theorem 1.3, §§8, 10). New in arXiv:1612.03958 is the coincidence of the Bellman functions. (iii) Theorem on sums: Crandall–Ishii–Lions; "subaffine" functions: Harvey–Lawson.
**F5.** The remark on pairs of weights holds for step weights by the same proof, and since the maximal function is transported too, for v = Mw. For general weights the approximation depends on the class; not needed, leave it out of the sheet.
**F6.** arXiv:1711.10578 (quoted in §5 for "±1 transforms") uses multipliers with values in {−1, 0} (its (3.2)); so it is a lower bound for |ε_J| ≤ 1. With Theorem 6 the same bound holds for ±1 transforms. Osękowski's explicit bound (Math. Z. 298 (2021)) is for signs.

**Must be said on the sheet:** the *suprema over all weights with [w]_{A_1} ≤ Q* are equal; for one fixed weight nothing is claimed (the proof rearranges the weight).

## Novelty
arXiv API (16 queries: martingale transform(s)/Haar multiplier(s) with weighted, weak-type, A_1; differential subordination with weights; Bellman function with A_1, weak-type; author searches), works citing arXiv:1612.03958 (20), Reznikov–Volberg 2019 (1), Osękowski 2017 (2), arXiv:1711.10578 (2), arXiv:1710.07700 (30), five web queries. Opened: the published version of the source; Osękowski 2017; Brzozowski's thesis (Warsaw 2020; multipliers in [−1,1], constants not compared); Osękowski, arXiv:2609.14430 (square function); arXiv:2605.07667 (unrelated); Burkholder 1984. Reznikov–Volberg 2019: abstract only; unweighted, "the proof uses the precise form of the Bellman function". No statement about equality with weights, and no formula-free proof of the unweighted coincidence, was found.

## Accepted wording for the sheet (LaTeX)

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- solved: allowing $|\varepsilon_J|\le1$
does not change the norm, $C_{[-1,1]}(Q)=C_\pm(Q)$ for every $Q\ge1$. The same holds for the one-sided level sets
$\{T_\varepsilon\varphi>\lambda\}$ used in the source and for the Bellman functions.

\begin{theorem*}
For every $Q\ge1$
\[
\sup_{[w]_{A_1}\le Q}\ \sup_{|\varepsilon_J|\le1}\|T_\varepsilon\|_{L^1(w)\to L^{1,\infty}(w)}
=\sup_{[w]_{A_1}\le Q}\ \sup_{\varepsilon_J=\pm1}\|T_\varepsilon\|_{L^1(w)\to L^{1,\infty}(w)} .
\]
The same is true if $\|g\|_{L^{1,\infty}(w)}=\sup_\lambda\lambda w\{|g|>\lambda\}$ is replaced by $\sup_\lambda\lambda w\{g>\lambda\}$,
and if $\mathbb R$ is replaced by one dyadic interval.
\end{theorem*}
More precisely, let $w>0$ and $\varphi$ be step functions on a dyadic interval $I$, $|\varepsilon_J|\le1$, $\psi=y_0+T_\varepsilon\varphi$,
$\delta>0$. Then there are step functions $\tilde w,\tilde\varphi$ on $I$ and signs $\tilde\varepsilon_J=\pm1$ such that $\tilde w$ has the same
distribution as $w$, $[\tilde w]_{A_1}=[w]_{A_1}$, $\langle\tilde\varphi\rangle_I=\langle\varphi\rangle_I$,
$\int_I|\tilde\varphi|\tilde w\le\int_I|\varphi|w+\delta$ and, for $\tilde\psi=y_0+T_{\tilde\varepsilon}\tilde\varphi$,
$\tilde w\{|\tilde\psi|\ge1\}\ge w\{|\psi|\ge1\}-\delta$ (there is also a version for $\{\psi\ge1\}$). The weight is rearranged: for a
fixed weight $w$ we do not claim that the two norms are equal.

\emph{Idea of the proof.} Put $p=(1-\psi-\varphi)/2$, $q=(1-\psi+\varphi)/2$. Steps with $\varepsilon=\pm1$ move one of $p,q$ (Burkholder's zigzag
martingales), steps with $|\varepsilon|\le1$ are those with $\Delta p\,\Delta q\le0$, and $|\varphi|+|\psi|<1$ is the square $(0,1)^2$. Fix a finite dyadic
tree for $w$ and the set $T$ of its leaves on which $|\psi|\ge1$; insert additional steps in which the mean of the weight does not
change (this does not change $[w]_{A_1}$). For a node $J$ let $-V_J(p,q)$ be the least value of $\langle|\varphi|w\rangle_J$ over
$\pm1$ strategies that start at $(p,q)$ and reach $|\psi|\ge1$ on $T\cap J$ up to small sets. $V_J$ is concave in $p$ and in $q$, and equals
$-\min_Jw\,|q-p|$ outside the square. Key fact: except at the corners $(0,0)$ and $(1,1)$, $V_J$ is \emph{nowhere strictly concave}, that is, every
second-order superjet has an eigenvalue $\ge0$. This passes from the two halves $J_\pm$ to $J$, because $V_J$ is the smallest separately
concave function above the values of $\pm1$ splits. Suppose now that a step with $\Delta p\,\Delta q<0$ were better than all $\pm1$ steps, and take the best
one, $P=\frac12(P_++P_-)$. There are directions $d_\pm$ in which $V_{J_\pm}$ is not strictly concave at $P_\pm$, and $(\alpha,\beta)\ne0$ such that
$\alpha d_++\beta d_-$ is parallel to the $p$-axis, along which $V_J$ is concave; moving $P_+$ by $\alpha d_+$ and $P_-$ by $\beta d_-$ contradicts
maximality. (The rigorous version uses the theorem on sums of Crandall, Ishii and Lions; the two corners cannot be end points of a step with
$\Delta p\,\Delta q\le0$ from inside the square.) So the cost of every strategy with $|\varepsilon_J|\le1$ is at least $-V_I$. For one-sided level sets
$V_J$ is homogeneous of degree one and there is a short elementary proof.

\textbf{Novelty.} New as far as we can tell. Known before: comparability with the factor $4(1+\log2)$; for $w\equiv1$ both constants are $2$
(Burkholder), and the Bellman functions coincide (arXiv:1612.03958, Corollary~2.7, from the exact formula).

\textbf{What remains open.} Nothing of the question. Not addressed: equality of the two norms for one fixed weight. The value of $C(Q)$ is
the subject of N027.
```
