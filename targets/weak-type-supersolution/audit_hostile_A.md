Curated by Paata Ivanisvili

# Hostile audit A: an explicit supersolution of size Q log Q for the weighted weak-type (1,1) problem (N027)

**File audited:** `constructor_A.md` (md5 1909e241604e0d6d01a13ddbc9c379d9), code in `code_A/`.
**Read first:** the sheet N027; arXiv:1506.04710v1, §§2–4; arXiv:1612.03958v1, §§1–3; the published version of the latter, Anal. PDE 11 (2018), 2089–2109, §2; arXiv:1711.10578, §§1–3. No statement file or reconstruction made for the independent check was read before the verdicts below were written.
**Times (PT):** 21 December 2026, 23:20 – 22 December 2026, 00:25.

## Verdicts

| claim | verdict |
|---|---|
| Theorem 1 (i) obstacle, (ii) one-step inequality for all admissible splittings (also \|ε_J\| ≤ 1), (iii) size, (iv) symmetries; the same for B_1 | **VALID** |
| Lemma 4 (N_0 ≤ B) | **VALID** (also for φ that is not constant on the two halves, same proof) |
| Corollary 2 (weak-type bound with K(Q) ≤ 174 Q log(1+Q), one- and two-sided level sets) | **VALID** |
| reading of the dynamics (4.1) of arXiv:1506.04710 as a misprint | **VALID** (see below) |
| the file as a whole | **VALID WITH FIXES** (F1–F5, wording and references; no mathematical change) |
| novelty of Theorem 1 | **NEW AS FAR AS I CAN TELL**; Corollary 2 is **KNOWN** (Lerner–Ombrosi–Pérez 2009; Osękowski 2017), the proof is new |

**Does it answer the question as asked?**
* *Source (a)* ("It is left to find our 𝔹 to have a sharp estimate from above in A_1 problem", end of §4). §4 needs a function on Ω = {F ≥ |f|m, m ≤ w ≤ Qm} with the one-step inequality and N_0 ≤ B; "sharp" means the order Q log Q, which cannot be improved. **Yes.** (If "our 𝔹" is read as the exact supremum (3.2), the question is the one of source (b).)
* *Source (b)* (the exact function 𝐁_Q, the Monge–Ampère problem, C(Q)): **no**, and this is said clearly. The weak form on the sheet ("or at least construct a supersolution as in (a) of the sharp size Q log Q"): **yes**.
* So the label on the sheet is **partial**, not "solved".
* One-sided or two-sided level sets: in the sources one-sided (`> λ`, `≥ λ`); the function handles both, because B_1 = w for |1−λ| ≥ 1.

**The dynamics.** Printed in (4.1): V = ½(V_++V_−), |y_{1+}−y_{1−}| = |y_{2+}−y_{2−}|, y_{1,2} = λ±f. Literally this is dλ·df = 0. It is a misprint: Theorem 3.1 of the same paper has (f,λ) → (f±β, λ±β), (f±β, λ∓β) and min(m_+,m_−) in the last coordinate, and Theorem 2.7 of the published version of source (b) states the one-step inequality with λ_± = λ±ta or λ∓ta, f_± = f±a, 0 ≤ t ≤ 1, m = min(m_+,m_−): exactly the "admissible splittings" of the report. The literal reading admits no supersolution of size F/λ: a nonnegative function that is concave in λ ∈ ℝ is constant in λ. The restatement (a) on the sheet repeats the misprint and must be corrected (F3).

## The proof, step by step
(m = 1 where possible; ρ = 1+S|f|, S = 2Q, y = 1−λ, σ = w/S.)
1. *Step 1.* ρw²/(S²m) ≤ ρw/S ≤ w for |f| ≤ ½, w ≤ Sm, S ≥ 2; m ≤ w; so w ≤ A ≤ 3w. Convexity of r ↦ (1+r)log(1+r) on [0,Q] gives 42mρ log ρ ≤ 84(Q+1)log(1+Q)|f|m ≤ (K−4Q)F. Correct.
2. *Step 2.* G ≥ 4QF+y²w; hence B_1 = w for |y| ≥ 1; at |f| = ½, 4QF ≥ 2Qm = Sm ≥ w; continuity across |f| = ½. Correct. (The term 4Q in K is needed here, also on the larger domain w ≤ Sm.)
3. *Step 3.* ∂_mG = y²(ρw²/(S²m²)−1)−42ρ log ρ ≤ (ρ−1)−42ρ log ρ ≤ −41(ρ−1) ≤ 0; all intermediate m are allowed. Correct.
4. *Step 4 (the core).* I derived the second derivative again, in other variables: with e = ρ′ ≠ 0, a = ρ/S, y′ = be/S (|b| ≤ 1), yσ′ = ge/ρ,
   ρG″/e² = 2ab²(3σ−aσ²−1/S) − 4abyσ² + 4g(b(3−2aσ)−yσ) − 2g² − 42 ≤ Φ − 42,
   Φ = 2ab²(3σ−aσ²−1/S) − 4abyσ² + 2(b(3−2aσ)−yσ)².
   Φ is convex in b and in y and even under (b,y) → (−b,−y), so take b = 1, y = ±1; with T = aσ ∈ [0,σ]: Φ ≤ 2(3+σ)²−T(18+4σ)+6T² for y = −1 and 2(3−σ)²−T(18−4σ)+6T² for y = 1; both are convex in T, and the end points give Φ ≤ 32. So **G″ ≤ −10e²/ρ < 0**; the inequality (6) of the report is correct with room to spare (42 could be 32 here). If e = 0, G″ = −2ρy²σ′² ≤ 0. At f = 0 the slope along the segment jumps by −2S|f′|(y²σ²+42) ≤ 0 (concave kink). Correct.
   What is used: |f| ≤ ½ (so ρ ≤ 1+Q ≤ S), w ≤ Sm, |y| ≤ 1. On the set {B_1 < w} all three hold.
5. *Step 5.* h = w−B_1 ≥ 0 is continuous on the segment and convex on the components of {h > 0}; comparison with a nonnegative affine function gives convexity. The part of the segment with |f| > ½ or |y| > 1 is harmless, since h = 0 there. Correct.
6. *Step 6.* The points with m_± replaced by min(m_+,m_−) can have w_± up to 2w ≤ 2Qm; this is why S = 2Q. F_± ≥ |f_±|m remains true. Correct; degenerate cases (m_+ ≠ m_−, w_± = m_±, w_± = Qm_±, F_± = |f_±|m_±, V_+ or V_− on the boundary, f_+f_− < 0, df = 0) need no separate treatment.
7. *Step 7.* The admissible splittings are invariant under δ_t, so an infimum over t of supersolutions is one. For λ ≤ 0, 1−tλ ≥ 1, so B = w. Size: t = 1/λ; if |f/λ| > ½, w ≤ Qm < 2QF/λ. 168+4/log 2 < 174. Correct.
8. *Lemma 4.* If λ_± < 0 then B(V_±) = w_±. Correct. The same holds for B_1 (B_1(V_±) = w_± because 1−λ_± > 1). So **B_1 itself, which is in closed form, satisfies N_0 ≤ B_1 and the one-step inequality, and B_1(F,f,1,w,m) ≤ KF**; this already gives the estimate for all λ by homogeneity. The infimum over t only makes the function homogeneous. This answers the possible objection that B is not explicit.
9. *Step 8.* ess inf over J is the minimum of those over J_±; (V_J,V_{J_+},V_{J_−}) is admissible; |ψ_J| ≥ 1 gives B_1(V_J) = ⟨w⟩_J; Fatou for the limit. Correct.

## Own computations (`code_audit_A/`, independent of `code_A/`)
* `second_derivative.py` (log): the formula of item 4 is derived from the definition of G by exact differentiation, for both signs of f; exact proof of Φ ≤ 32; and, without any convexity argument, a rigorous bound by interval arithmetic with rational end points on 40 000 boxes covering 0 ≤ a,σ ≤ 1, |b|,|y| ≤ 1: Φ ≤ 65/2 < 42.
* `one_step_interval.py` (log): the finite one-step inequality for B_1 at rational points, everything exact except the logarithm, which is enclosed by 128-bit ball arithmetic. Q = 1, 5/4, 2, 7/2, 10, 100, 10⁴, 10⁶; 640 000 admissible splittings, half of them on a tensor grid that contains all degenerate cases above, half near the worst direction of item 4 with steps of all sizes. Result: 240 666 cases certified strictly positive, 399 334 certified equalities (B_1 = w at all three points, or G affine), **0 violations, 0 undecided cases.** Power: with 42 replaced by 18 (K changed accordingly) 2908 violations, by 10: 9378, with K/10: 4793.
* `code_A/verify_supersolution.py` was rerun: output identical to the log.

## Required fixes
**F1.** "For w ≡ 1 the construction reduces to the homogenization … of Burkholder's function" (§7, and the "Idea" can be read in this way) is not true: for Q = 1, w = m = 1 the function is KF+y²(3−(1+2|f|)/4−1)−42(1+2|f|)log(1+2|f|). Write "is modelled on".
**F2.** Numbers. (2.8) and Lemma 3.1 are those of arXiv:1612.03958v1; in the published version the exact unweighted function is Theorem 2.14, (2-19) (credited there to Reznikov, Vasyunin and Volberg 2013), the one-step inequality Theorem 2.7. The remark that "the sheet has the arXiv title" of source (b) is wrong (the sheet has the published title); delete it.
**F3.** Correct the restatement (a) on the sheet: means for F, f, λ, w, m = min(m_+,m_−), |λ_+−λ_−| ≤ |f_+−f_−|; mention the misprint in one sentence.
**F4.** §4: arXiv:1711.10578 uses multipliers with values in {−1,0} (its (3.2)), not ±1; as a lower bound for the class |ε_J| ≤ 1, which is the class of N027, it is correct. For signs: Osękowski 2021 (constant 1/432).
**F5.** Say that B_1 is already a supersolution in closed form (item 8).

Not required: 42 may be replaced by 32 (then K = 64(Q+1)log(1+Q)+4Q). The constants are of no interest.

## Novelty
Searches as listed in `targets/weak-type-multipliers/audit_hostile_A.md` (arXiv API 16 queries; citing works of the two sources and of the close papers; five web queries). Closest works: Osękowski, Mathematika 63 (2017), Theorem 5.3 (explicit functions for the *dual L^p* estimate, then stopping and extrapolation; correctly described on the sheet and in the report); Osękowski, Proc. Roy. Soc. Edinburgh A 148 (2018) (dual problem, extrapolation); Brzozowski, thesis, Warsaw 2021, Chapter 3 (explicit function for the weighted weak type (p,p), 1 < p < 2, A_p weights; "This boundary case will not be treated in this thesis" for p = 1): worth adding to the sheet; Osękowski, arXiv:2609.14430 (square function, lower bounds). The published version of source (b) still says that only lower estimates are obtained and gives no supersolution. A search engine summary claiming that arXiv:1506.04710 contains an explicit function and a direct proof of the upper bound is wrong: its §4 ends with the open question. No function of the variables (F,f,λ,w,m) with these properties was found.

## Accepted wording for the sheet (LaTeX)

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- partial: an explicit supersolution of the
sharp size $Q\log Q$ (question (a), and the weak form of the problem). The exact function $\mathbf B_Q$ and the constant $C(Q)$
(question (b)) remain open.

\begin{theorem*}
Let $Q\ge1$, $S=2Q$, $K=84(Q+1)\log(1+Q)+4Q$. For $V=(F,f,\lambda,w,m)$ with $F\ge|f|m$, $0<m\le w\le Qm$ put
\[
G(V)=KF+(1-\lambda)^2\Bigl(3w-\frac{(1+S|f|)\,w^2}{S^2m}-m\Bigr)-42\,m(1+S|f|)\log(1+S|f|),
\]
$B_1(V)=\min\{w,G(V)\}$ if $|f|\le\frac12$, $B_1(V)=w$ if $|f|>\frac12$, and
$B(V)=\inf_{t>0}B_1(tF,tf,t\lambda,w,m)$. Then
\begin{enumerate}
\item[(i)] $0\le B\le w$, and $B=w$ for $\lambda\le0$; hence $N_0\le B$;
\item[(ii)] $B(V)\ge\frac12\bigl(B(V_+)+B(V_-)\bigr)$ whenever $F,f,\lambda,w$ are the means of the corresponding coordinates of
$V_\pm$, $m=\min(m_+,m_-)$ and $|\lambda_+-\lambda_-|\le|f_+-f_-|$ (all three points in the domain);
\item[(iii)] $B(V)\le K\,F/\lambda\le174\,Q\log(1+Q)\,F/\lambda$ for $\lambda>0$.
\end{enumerate}
The function $B_1$ also satisfies (ii), $N_0\le B_1$, and $B_1\le KF$ for $\lambda=1$.
\end{theorem*}
Consequently $\mathbf B_Q\le B$ (with $x_1=f$, $x_2=-\lambda$, $x_3=F$, $x_4=w$, $x_5=m$), and
$w\{t\in I:|\sum_{J\subset I}\varepsilon_J(\varphi,h_J)h_J(t)|\ge\lambda\}\le\frac{K}{\lambda}\int_I|\varphi|w$ for $[w]_{A_1}\le Q$,
$|\varepsilon_J|\le1$: the scheme of \cite{NRVV15}, \S4, gives the sharp order by one Bellman function, without extrapolation.

\emph{Proof in brief.} Put $y=1-\lambda$, $\rho=1+S|f|$. If $B_1<w$, then $|f|<\frac12$ and $|y|<1$. For fixed $m=1$ and $w=S\sigma$, along a
segment with $|dy|\le|df|$ and $e=d\rho$,
\[
G''\le\frac{10e^2}{S}+16|e||y\,d\sigma|-2\rho|y\,d\sigma|^2-\frac{42e^2}{\rho}\le0
\]
(at $f=0$ there is a concave kink). So $w-B_1\ge0$ is convex along such segments, also in the larger domain $m\le w\le2Qm$. Moreover
$\partial_mG\le(\rho-1)-42\rho\log\rho\le0$. If $m_\pm$ is replaced by $m=\min(m_+,m_-)$, then $B_1(V_\pm)$ does not decrease and
$w_\pm\le2w\le2Qm$; this gives (ii) for $B_1$. The dilations $(F,f,\lambda)\mapsto(tF,tf,t\lambda)$ preserve the splittings, so the infimum
satisfies (ii). For (iii) take $t=1/\lambda$; if $|f|>\lambda/2$, then $w\le Qm<2QF/\lambda$.

\textbf{Credit and novelty.} The bound $C(Q)\lesssim Q\log Q$ is due to Lerner, Ombrosi and P\'erez; Os\k{e}kowski proved it by explicit
special functions for the dual $L^p$ estimate and extrapolation. The supersolution above is new as far as we can tell. It is
modelled on the unweighted case, where $\inf_{t>0}[(1-t\lambda)^2-t^2f^2+2tF]$ is the exact function for $\lambda>F$.

\textbf{What remains open.} The exact Bellman function $\mathbf B_Q$, the associated Monge--Amp\`ere boundary value problem, and the exact
value of $C(Q)$. The constants $84$ and $42$ are not optimized.
```
