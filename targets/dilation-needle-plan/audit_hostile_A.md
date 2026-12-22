Curated by Paata Ivanisvili

# Hostile audit A: Monge's map and the sharp dilation inequality (N105)

Target: `targets/dilation-needle-plan/constructor_A.md`, md5 377fdf10edaee5789807c2131ec7dffb (`MAIN_READY.txt` of 06:40 PT). Audit started 22 December 2026, 06:41 PT. First version 06:54 PT.
Read: the target file, its sketch and `MAIN_READY.txt`; the sheet N105; the paper `paper/dilation-transport` (Sections 1.2–1.5, 8.2, Remark 8.12, Problem 11.1). Not opened: the two `blind_*` files of the target.
Sources opened: B. Klartag, *Needle decompositions in Riemannian geometry*, in the arXiv version 1408.6322 and in the version with the page layout of the Memoirs volume (author's page); H. Tsuji, arXiv:2104.04705. Titles of the papers that cite Bobkov–Nazarov 2007 and Tsuji 2021 (citation index); among the papers that cite Klartag's memoir, those whose title or abstract contains "dilation", "Monge" or "transport"; the abstracts of the few that looked related.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (one map $T$ for all $\kappa$-concave $\mu$, all $\kappa\le1$, all Borel $C$; no smoothness, no first moment) | **VALID** |
| Corollary 2 ((1.5) from this map in every dimension) | **VALID** |
| Proposition 3 (uniqueness of $u$ and $T$) | **VALID** |
| Theorem 4 (a second plan, by bisection) | **VALID WITH FIXES** (F1, minor) |
| "The question is answered YES in the literal sense in every dimension" | **ACCEPTED, only with the sentence about localization (F2)**. This does **not** make N105 "solved": see Section 4 |

I found no error in the main proof. All attempts to break it failed; the list of attacks is in Section 2.

## 2. The points of attack

1. **Existence of the potential without a first moment (4.1).** Correct. The truncated problems have compactly supported marginals, so duality is attained. Tightness and the Lipschitz bound give the limit; supports pass to the limit, and so $u(x)-u(y)=|x-y|$ on $\operatorname{supp}\gamma$. Nothing is used about optimality of $\gamma$.
2. **Rays that are points (4.2).** This is the best step of the proof, and it is correct. If a pair $(x,y)$ avoids the end points, then either $x=y$ or both points lie inside one ray. So on $K\setminus S$ both marginals agree with the diagonal part: $\mu_C(B)=\mu(B)$ for $B\subset K\setminus S$. Since $\mu(C)<1$, this forces $\mu(K\setminus S)=0$. No moment condition is needed for this.
3. **(K1)–(K3) for $K$ open and convex and for an arbitrary 1-Lipschitz $u$.** Checked in the memoir.
   * The setting is "geodesically convex" weighted manifolds with a smooth positive density; completeness and finite total mass are not required. Lebesgue measure on $K$ has a constant density, so it is of class $CD(0,n)$ (his convention for $N=n$ requires a constant density).
   * Theorem 1.4 is stated for every $u$ with $\|u\|_{Lip}\le1$. The end points are null for every such $u$: Lemma 4.2 is formulated for a maximizer, but its proof uses only Lemmas 3.8 and 3.15, and both are stated for all 1-Lipschitz functions.
   * With $\kappa=0$, $N=n$, his condition $\Psi''\ge(\Psi')^2/(n-1)$ is the concavity of $e^{-\Psi/(n-1)}$. (Example 3.22 shows that for constant density $f_I$ is a polynomial with real roots.)
4. **Needles are $\kappa$-concave for all $\kappa$ (4.4).** Correct. The device is good: only Lebesgue measure is decomposed, always with $N=n$, and the density is multiplied afterwards. So the case "$N=1/\kappa$ in $(0,1)$" never occurs: $\kappa\le1/n$ always holds after the reduction to the affine hull. For $\alpha<0$ Hölder's inequality has the exponents $\beta/\alpha$ and $-q/\alpha$, both greater than $1$, and $\frac1\beta=\frac1\kappa-1$ is exactly the density exponent of dimension one. A test with random numbers for $n\le8$ and $-1000\le\kappa\le1/n$ found no violation (`code_audit_A/checks.py`).
5. **Balance ray by ray (4.5).** Correct in the form "for almost every ray". Both statements come from the measurable sets of rays $\mathcal G$, for which $x\in S_{\mathcal G}$ and $y\in S_{\mathcal G}$ are equivalent for almost every pair. The inequality for $\{u>s\}$ holds for rational $s$ and then for all $s$, because $\mu_I$ has no atoms.
6. **The map (4.6).** Correct: the push-forward, the direction $u(T(x))\le u(x)$ and the measurability (rational cut points, and $\nabla u$ as the direction of the ray).
7. **The theorem in dimension one, for Borel source sets and almost everywhere.** I checked the argument at the end of Section 8.2 of the paper: the inequality passes to the closure of $C$ because $F_C$ is continuous; the bad points in the closure are null, because $A$ has density $0$ at almost every point outside $A$ and because $F_C-F$ has the derivative $-p\neq0$ at almost every point outside $C$. The almost-everywhere version (replace $D$ by the Borel set $D'$ of the good points; the map does not change) is correct. (D1) covers negative $\kappa$ and unbounded intervals.
8. **Theorem 4.** The dimension argument in 5.2 is correct (a zero of an affine function at a relative interior point of a triangle, with constant sign, forces it to vanish on the triangle). The conditional measures are limits of $\kappa$-concave measures, and they are not point masses because $0<\mu_x(C)<1$. One point needs a repair: F1.
9. **Proposition 3.** The truncation argument in 4.8(i) is correct: with $g=\min(\max(u_2-u_1,-m),m)$ both $u_1+g$ and $u_2-g$ are 1-Lipschitz; so $\int g\,d\mu_C=\int g\,d\mu$, and hence $\nabla u_1=\nabla u_2$ almost everywhere, as in Klartag's Corollary 4.7. That corollary assumes a first moment; the truncation removes it.
10. **Degenerate cases.** $\mu(C)=1$; point masses; support of lower dimension ($\kappa\le1/d$); $n=1$ (the function $u$ with slopes $\pm1$ is well defined, because the segments to the right and to the left meet in at most countably many points). All correct. The example with balls ($C=rK$, $A=RK$) gives equality; I checked it.

## 3. Required fixes (all minor)

* **F1 (Section 5.4).** For $x$ in a null set $\mu_x$ need not be carried by a segment, and then the set of pairs $(x,y)$ can contain several $y$ for one $x$; so it need not be a graph. Fix: let $G$ be a Borel set of full measure on which $\mu_x$ has the properties listed in 5.3, and take only $x\in G\cap C$. Then the set is the graph of $T$ on a Borel set, and $T$ is Borel (a function with a Borel graph between standard Borel spaces is Borel).
* **F2 (interpretation, Section 6 and Section 9).** Wherever the document says that the question is answered "in the literal sense", the same sentence must say that for $n\ge2$ the proof decomposes the measure into the transport rays, that is, into needles, so that it is a localization argument, and that (1.5) was obtained from these needles before (F3).
* **F3 (credit).** Section 7 credits Klartag's inequality only through Tsuji. It is stated by Klartag himself: *Needle decompositions*, Section 5.3, inequality (2), p. 66 of the version that I read (Tsuji cites p. 65). For a geodesically convex manifold of class $CD(0,N)$, $N\in(-\infty,0)\cup[n,\infty]$, with total mass one, he states the sharp dilation inequality. The study of dilations on manifolds "was suggested to us by S. Bobkov", and "a direct generalization to the Riemannian setting of the proofs in" Bobkov–Nazarov and Fradelizi shows the inequality, that is, with his needles in place of the localization lemma.

## 4. The status question

*Does Theorem 1, with the theorem for $n=1$ and the negative results for the Knothe and Brenier maps, answer the question of the source, so that N105 is "solved here"?* **No. Partial, with a new first line.**

* In the literal sense, "whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans" now has the answer *yes in every dimension*: for every $C$ there is one canonical plan (the increasing map for $n=1$, Monge's map for $n\ge2$) such that the density of $A$ on the initial pieces of its segments gives (1.5). This must be said clearly.
* But the source contrasts the two methods: "Instead, here we apply the ... localization lemma". For $n\ge2$ the proof of Theorem 1 is a localization argument, and the needles are Klartag's. In 2017 Klartag stated the sharp inequality with these needles (F3); Tsuji (2021) calls the method localization as well. Neither presents it as an answer to the question about transference plans.
* For (1.5) itself, that is for $C\subset A_\delta$, condition (I$_T$) holds for every map $T$. So the plan contributes only its structure: in dimension one the centres of the gaps, for $n\ge2$ the transport rays. In dimension one no localization is involved, and this is why the result for $n=1$ could be counted as an answer.
* The project's own final paper says that it does not regard this route as an answer (Remark 8.12) and poses the proof without needles as an open problem (Problem 11.1(b)). That problem is still open.

So `result: partial`, `progress: partial`. If the label "solved" is wanted nevertheless, the only wording that I would accept is "solved in the literal sense", with the localization sentence in the same line.

## 5. Novelty and credit

* **Known:** (1.5) itself (Nazarov–Sodin–Volberg for $\kappa=0$, Bobkov–Nazarov, Fradelizi); (1.5) from needles built by $L^1$ transport (Klartag 2017, Section 5.3; Tsuji 2021, where the needles fix the proportion of the dilated set, and with the rearrangement in dimension one, Remark 4.2); transport rays and optimal maps monotone on rays (Evans–Gangbo, Trudinger–Wang, Caffarelli–Feldman–McCann, Ambrosio, Feldman–McCann); uniqueness of the potential with a first moment (Klartag, Corollary 4.7); bisection (Payne–Weinberger, Gromov–Milman, Lovász–Simonovits, Kannan–Lovász–Simonovits).
* **New as far as I can tell** (arXiv, the citation search described at the top, one web search; 22 December 2026): that the information on the initial pieces of the segments of *one* plan suffices in every dimension, for every Borel source set $C$ and every $\kappa\le1$. The new ingredient is the theorem in dimension one of this project; the step from dimension one to $n$ is standard. Theorem 4 is standard bisection combined with the theorem in dimension one. The removal of the moment condition in Proposition 3 is a short new remark.

## 6. Accepted wording for the sheet

*Head line:*

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- partial. The sharp inequality (1.5) follows from the density of $A$ on the initial pieces of the segments of
one transference plan: in \emph{dimension one} from the increasing map (Theorem~\ref{t:one}), and in every \emph{dimension} $n\ge2$ from Monge's map for the cost $|x-y|$
(Theorem~\ref{t:three}). So in the literal sense the question has a positive answer in every dimension. But for $n\ge2$ the proof decomposes $\mu$ into the transport rays of this map, which
are the needles of Klartag; so it is also a localization argument, and the source contrasts transference plans with localization. We therefore count this as a partial result. For the Knothe map
and the Brenier map the same information does not suffice (Theorem~\ref{t:two}). Open for $n\ge2$: a proof by a transference plan that does not decompose the measure into needles.
```

*Theorem and explanation* (the constructor's text; changed: the sentence on the literal answer moves to the head line, and the credit is added):

```latex
\begin{theorem}\label{t:three}
Let $n\ge2$, $-\infty<\kappa\le1$, let $\mu$ be a $\kappa$-concave probability measure on $\R^n$, and let $C$ be a Borel set with $\mu(C)>0$. There are a map $T$ with $T_\#\mu_C=\mu$ and a
$1$-Lipschitz function $u$ with $|x-T(x)|=u(x)-u(T(x))$ for almost every $x\in C$, such that for all $\delta\in(0,1)$ and all Borel sets $A\supset C$ condition \eqref{e:I} implies
$\mu(A)\ge\varphi(\mu(C))$. If $\int|x|\,d\mu<\infty$, then $T$ is optimal for the cost $|x-y|$ (Monge's problem).
\end{theorem}
So \eqref{e:I} is sufficient for Monge's map, and by Theorem~\ref{t:two} it is not sufficient for the Knothe map and the Brenier map. With $C\subset A_\delta$ this gives (1.5) in every dimension
from the segments of one transference plan. \emph{Idea of the proof.} $T$ moves the mass along the transport rays of $u$ and is monotone on each ray. By Klartag's theorem \cite{Kla17}, applied to
the Lebesgue measure, the conditional measures of $\mu$ on the rays are again $\kappa$-concave, and mass balance shows that $C$ has the same proportion $\mu(C)$ on almost every ray.
Theorem~\ref{t:one} on each ray gives the result. A smooth density or a finite first moment is not needed. \emph{Credit.} So this is at the same time a localization argument. The sharp
inequality, also on manifolds, was stated with these needles by Klartag \cite[\S5.3, (2)]{Kla17}, following a suggestion of Bobkov, and it was derived by Tsuji \cite[Remark~4.2]{Tsu21}; the
one-dimensional step there is the rearrangement argument of the earlier proofs.
New as far as we can tell is the statement about one map, which comes from Theorem~\ref{t:one}.
```

*"What remains open"*: the constructor's text is acceptable as it is.

*Index entry, `our_status`:* "verified (passed hostile audit and blind reconstruction) — partial: the sharp dilation inequality follows from the density of A on the initial pieces of the segments of one transference plan, in dimension one from the increasing map and in every dimension n ≥ 2 from Monge's map for the cost |x−y| (all κ-concave measures, κ ≤ 1, no smoothness, no first moment). So the literal question has a positive answer in every dimension; for n ≥ 2, however, the proof is a localization argument along the transport rays of this map (Klartag's needles, with which he already stated this inequality on manifolds in 2017), the method with which the source contrasts transference plans. For the Knothe and Brenier maps the same information does not suffice (counterexamples for every n ≥ 2). Open: a proof for n ≥ 2 by a transference plan without a decomposition into needles."

*Places in `paper/dilation-transport/main.tex` that become outdated in the literal sense* (to be changed only if a task says so): line 163 ("remains open"; also the sentence that restricts the needle route to smooth densities with a finite first moment), lines 865 and 867 (Remark 8.12: the hypotheses; the judgement "not an answer" stays consistent with this audit), line 1232 (Problem 11.1). Line 1235 (Problem 11.1(b), a proof without needles) stays open as stated.

## 7. Files

`code_audit_A/checks.py` (md5 e572e5ac0a45907efd7aa4232e36137b), `code_audit_A/checks.txt` (md5 00ab9596ef7af136579501f91c64fb03): the exponent inequality of 4.4 with random numbers; a radial example in the disc with a greedy choice of $A$; the example with balls. No proof depends on them.

*Final version: 06:56 PT, 22 December 2026.*
