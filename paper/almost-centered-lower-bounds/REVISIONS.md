Curated by Paata Ivanisvili

# REVISIONS: `paper/almost-centered-lower-bounds`

## Version 2, final (22 December 2026, 12:30 PT)

Reason: part 7 of `targets/almost-centered-lambda` (N029, question (b), sheet item (xvii)) was recorded today. It answers open problem (2) of version 1 for Euclidean balls.

Basis: version 1, final, `main.tex` md5 `845b7d02c2ee5dffd0579b05c841b990`, 18 pages. Result: `main.tex` md5 `948c8af9454ddfb83addc4a506f440ac`, 26 pages; built with three runs of pdflatex, 0 errors, 0 warnings, no overfull or underfull boxes. The abstract has 1822 characters (arXiv limit 1920). Version 1 is kept as `main_v1.tex`, `main_v1.pdf`.

**Second reading.** `AUDIT_paper_3.md` (ACCEPT WITH FIXES: 0 fatal, 0 major, 4 minor) for the draft of 11:42 PT, `main.tex` md5 `b2fb23b79098f1193018d68163934dbb`. The reader derived every step of Section 10 again and read all changed lines. The final version differs from this draft only by his four fixes (`code_audit3/fixes.diff`):

- (a) Section 1.4, the flux is described with the supremum, as in its definition. Old: `We call $r^{n-2}$ times the average of $f$ over $B(x,r)$ the flux of $f$ at $(x,r)$.` New: `We call $r^{n-2}$ times the supremum of the averages of $f$ over the balls $B(x,r')$, $r'\ge r$, the flux of $f$ at $(x,r)$.`
- (b) Section 1.4, only the lower bound for β is proved. Old: `where $\beta$ is of the order $\lambda$. By a stopping time argument` New: `where $\beta\ge c\lambda$. By a stopping time argument`
- (c) Proof of Lemma 10.6(a), superfluous reference. Old: `follow from $\delta\le\max(R,|\cdot-x|)$, and with \eqref{eq:exponents} they give $h\ge\theta\vp(2R)^{2-n}$ on $U$.` New: `follow from $\delta\le\max(R,|\cdot-x|)$, and they give $h\ge\theta\vp(2R)^{2-n}=2^{2-n}\theta S_R(x)$ on $U$.`
- (d) Section 10.4. Old: `Since (N) is false for all small $r$, $g(x)\le` New: `Since $g$ is continuous and (N) is false for all small $r$, $g(x)\le`

**New:** Section 10, "Euclidean balls: the critical exponent" (6½ pages), with Theorem 6: *for n ≥ 3, p = n/(n−2) and Euclidean balls, ‖M_λf‖_p^p ≥ (1+c_nλ)‖f‖_p^p for all 0 ≤ λ ≤ 1 and 0 ≤ f ∈ L^p(ℝⁿ), c_n > 0 depending only on n; so the order of ε*_K(p,λ) is exactly λ.* The proof is complete. "Open problems" is now Section 11. No theorem, proof, constant, or number of a statement or equation of version 1 has changed.

**Where the proof comes from.**

| Paper | Source in `targets/almost-centered-lambda/` | Differences from the source |
|---|---|---|
| Lemma 10.1 | `constructor_A5.md`, Theorem 1 (audited, sheet (xv), Step 1); `constructor_A7.md`, Lemma 1 | the factor (r/\|w−y\|)^β in the error term is dropped; only β ≥ cλ is stated |
| Lemma 10.2 | `constructor_A7.md`, (2.1)–(2.3); part (i) is Lemma 1.1 of `blind_reconstruction_A7.md` | part (i) is proved with the potential formula |
| Lemma 10.3 | `constructor_A7.md`, Lemma 2 (= Statement 1 of the blind reader) | none |
| Lemma 10.4 | `blind_reconstruction_A7.md`, Section 3 (Statement 2 = Lemma 3 of the constructor) | **variant:** near the points of Y the walk makes one jump of radius Λt, not two. So the lemma has A_tA_(Λt)f in place of A_tA_(Λt)A_(Λt)f, Λ ≥ 3 and L = Λ+1 in place of Λ ≥ 1 and L = 2Λ+1, and B(x,8d) in place of B(x,20d) |
| Lemma 10.5 | `blind_reconstruction_A7.md`, Lemma 4.2 | adapted to the variant |
| Sections 10.3–10.5 | `blind_reconstruction_A7.md`, Sections 4.2–4.4; the ideas are those of `constructor_A7.md`, §§3–5 | the constant 40 in place of 100; other letters |

The hostile audit and the blind reconstruction checked the sources. The variant (Lemma 10.4, and its use in Lemma 10.5) and the text of Section 10 were written by the hostile auditor of part 7 and then checked line by line by the second reader (`AUDIT_paper_3.md`).

**Changed lines.** Each old text occurs exactly once in version 1, each new text exactly once in this version.

1. **Author line.**
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}} / \date{Version 2, 22 December 2026}`
2. **Subject classes.**
   - Old: `60G44, 60J65}`
   - New: `60G44, 60G50, 60J65}`
3. **Keywords.**
   - Old: `superharmonic functions, fixed points}`
   - New: `superharmonic functions, fixed points, critical exponent, random walks}`
4. **Abstract, last sentence.**
   - Old: `for example for Euclidean balls, and for polytopes it is at most $C\lambda^2\log\frac2\lambda$.`
   - New: `for example for Euclidean balls, and for polytopes it is at most $C\lambda^2\log\frac2\lambda$. For Euclidean balls and $p=\frac n{n-2}$ it is of the order $\lambda$.`
5. **Section 1.2, after Theorem 3.**
   - Old: `the order of $\eps^*_K(p,\lambda)$ is exactly $\lambda^2$ by (a) and (c). By linear invariance the same is true for ellipsoids.`
   - New: `the order of $\eps^*_K(p,\lambda)$ is exactly $\lambda^2$ by (a) and (c). For $p=\frac n{n-2}$ it is exactly $\lambda$; this is Theorem~\ref{thm:critical} in Section~\ref{sec:critical}. By linear invariance the same is true for ellipsoids. So for ellipsoids the order of $\eps^*_K(p,\lambda)$ as $\lambda\to0$ is known for all $n$ and $p$: it is $1$ if $n\le2$ or $p<\frac n{n-2}$, $\lambda$ if $n\ge3$ and $p=\frac n{n-2}$, and $\lambda^2$ if $n\ge3$ and $p>\frac n{n-2}$.`
6. **Section 1.3, the centered operator.**
   - Old: `and for Euclidean balls it is false for $p=\frac n{n-2}$ \cite[Theorem~2]{CLI}.`
   - New: `and for Euclidean balls it is false for $p=\frac n{n-2}$ \cite[Theorem~2]{CLI}, although $M_0$ has no fixed point $f\ne0$ in $L^p(\R^n)$ for this $p$ \cite{Ko}.`
7. **Section 1.3, new results.**
   - Old: `Theorem~\ref{thm:bodies}, and the results of Section~\ref{sec:joint} are new. The problem sheet \cite{N029} contains Theorems~\ref{thm:main}--\ref{thm:bodies}, with short versions or sketches of the proofs.`
   - New: `Theorem~\ref{thm:bodies}, Theorem~\ref{thm:critical}, and the results of Section~\ref{sec:joint} are new. (Section~\ref{sec:critical} was added in version~2 of this paper.) The problem sheet \cite{N029} contains Theorems~\ref{thm:main}--\ref{thm:bodies} and~\ref{thm:critical}, with short versions or sketches of the proofs.`
8. **Section 1.4, new paragraph and plan.**
   - Old: `Sections~\ref{sec:prelim}--\ref{sec:proof} contain the proof of Theorem~\ref{thm:main}.`
   - New: `\emph{Theorem~\ref{thm:critical}.} We call $r^{n-2}$ times the supremum of the averages of $f$ over the balls $B(x,r')$, $r'\ge r$, the flux of $f$ at $(x,r)$. If $f$ is a fixed point of $M_0$, then $f$ is superharmonic, the flux does not decrease in $r$ up to a constant factor, and the fluxes of separated balls add up. We prove inequalities of this kind for every $f$, with an error that is an integral of $M_\lambda f-f$. For this purpose we use random walks that jump from a point $z$ to a uniformly distributed point of a ball with the center $z$; such a jump costs at most $M_\lambda f(z)-f(z)$. The shift of the center that is admissible for $M_\lambda$ improves the monotonicity: towards small scales the flux decreases at least like $r^\beta$, where $\beta\ge c\lambda$. By a stopping time argument we decompose $f$ into \emph{chains}. A chain consists of all places and scales near a given ball at which the flux is at least a small fixed part of the flux of this ball, and it has at most $C/\lambda$ dyadic scales. The parts of $f$ above a chain are small peaks. One of the inequalities for random walks shows that the sum of the $p$-th powers of their fluxes is small in comparison with the $p$-th power of the flux of the chain, and so the sum over all chains is controlled by $M_\lambda f-f$. The tools are standard: random walks on balls and the potentials of their occupation measures, stopping times, and Vitali's covering lemma. /  / Sections~\ref{sec:prelim}--\ref{sec:proof} contain the proof of Theorem~\ref{thm:main}.`
9. **Section 1.4, plan.**
   - Old: `Section~\ref{sec:joint} treats Euclidean balls, and Section~\ref{sec:open} contains open problems.`
   - New: `Sections~\ref{sec:joint} and~\ref{sec:critical} treat Euclidean balls, and Section~\ref{sec:open} contains open problems.`
10. **Section 11 (was 10), (2).**
   - Old: `(2) \emph{The critical exponent for balls.} Let $K$ be a Euclidean ball, $n\ge3$ and $p=\frac n{n-2}$. What is the order of $\eps^*_K(p,\lambda)$ as $\lambda\to0$? It lies between $\lambda^2$ and $\lambda$. The problem sheet \cite[item~(xv)]{N029} contains two partial results for this $p$, which are not included here. If only radial functions that do not increase with $|x|$ are admitted, then the order is $\lambda$. For all $0\le f\in L^p(\R^n)$ there is a quantitative form of Korry's theorem \cite{Ko} that $M_0$ has no fixed point $f\ne0$ in $L^p(\R^n)$. The order is also not known for other bodies with $p_0(K)<\infty$ and $p=p_0(K)$.`
   - New: `(2) \emph{The critical exponent.} The order of $\eps^*_K(p,\lambda)$ as $\lambda\to0$ is not known for $p=p_0(K)$ if $p_0(K)<\infty$ and $K$ is not an ellipsoid. For ellipsoids it is $\lambda$ by Theorem~\ref{thm:critical}, but we do not know how the constant $c_n$ in this theorem depends on $n$.`
11. **New Section 10**, inserted before "Open problems".

## Draft 1 → final version (22 December 2026, 07:23 PT)

Input: `AUDIT_paper_1.md` (ACCEPT WITH FIXES, 0 fatal, 0 major, 6 minor) and `AUDIT_paper_2.md` (ACCEPT WITH FIXES, 0 fatal, 0 major, 4 minor), both for draft 1, `main.tex` md5 `f7157c844c52eacd46ab63b4855bbe1e`. All fixes are applied, in ten replacements. No theorem, formula, number of a statement or number of an equation changed. No audit reports a gap in a proof. The two additions to proofs (numbers 2 and 9) were checked line by line at the merge.

Result: `main.tex` md5 `845b7d02c2ee5dffd0579b05c841b990`, 18 pages. Every old text below occurs exactly once in draft 1, so draft 1 can be restored from this list.

1. **Abstract, last sentence** (audit 2, m4): the constants for general bodies depend on K and p.
   - Old: `If $p>p_0(K)$, then the best $\eps$ is of the order $\lambda^2$ if the boundary`
   - New: `If $p>p_0(K)$, then, with constants that depend on $K$ and $p$, the best $\eps$ is of the order $\lambda^2$ if the boundary`
2. **Section 1.2, after the definition of p₀(K)** (audit 1, m4): one-line proof that the gain of M₀ at q gives a gain at every p < q.
   - Old: `By definition $\eps^*_K(p,0)=0$ for $p>p_0(K)$, and $\eps^*_K(p,0)>0$ for $p<p_0(K)$ by \cite[Proposition~4]{CLI}.`
   - New: `By definition $\eps^*_K(p,0)=0$ for $p>p_0(K)$. If $\eps^*_K(q,0)>0$ and $1<p<q$, then $\eps^*_K(p,0)>0$: apply the inequality for $q$ to $f^{p/q}$ and use Jensen's inequality, see \eqref{eq:power}. So $\eps^*_K(p,0)>0$ for $p<p_0(K)$; see also \cite[Proposition~4]{CLI}.`
3. **Section 1.2, paragraph after Theorem 4** (audit 1, m3 (wording: "nor for" in place of "and for")): another class of bodies with p₀(K) < ∞; compared with Proposition 5 of the companion paper.
   - Old: `it does not happen for bodies close to a ball (Remark~\ref{rem:nonempty}). We also`
   - New: `it does not happen for bodies close to a ball (Remark~\ref{rem:nonempty}), nor for products of a Euclidean ball of dimension at least $3$ and another body \cite[Proposition~5]{CLI}. We also`
4. **Section 1.3, "The centered operator"** (audit 2, m3): credit for p close to 1.
   - Old: `For $n\ge3$ and $1<p<\frac n{n-2}$ this was proved for all $K$ in \cite[Theorem~1]{CLI}, and for Euclidean balls`
   - New: `For $n\ge3$ and $p$ close to $1$ the same follows from the lower bound for $M_1$, as noted in \cite[Section~1]{IZ} and \cite[Section~1]{Zb}. For all $K$ and the whole range $1<p<\frac n{n-2}$ it was proved in \cite[Theorem~1]{CLI}, and for Euclidean balls`
5. **Section 1.3, "Upper bounds for operator norms"** (audit 1, m6(b)): credit for Gaussian kernels; compared with Section 8 of the survey.
   - Old: `We compare them with the heat semigroup. We do not need`
   - New: `We compare them with the heat semigroup; Gaussian kernels play a similar role in \cite{Bo14}, see \cite[Section~8]{DGM}. We do not need`
6. **Section 1.3, last paragraph, first sentence** (audit 2, m2): Theorem 5 added to the list of new results.
   - Old: `As far as we know, Theorem~\ref{thm:main}, Theorem~\ref{thm:upper} for bodies`
   - New: `As far as we know, Theorem~\ref{thm:main} and its refinement Theorem~\ref{thm:rho}, Theorem~\ref{thm:upper} for bodies`
7. **Section 1.3, last paragraph, last sentence** (audit 1, m1 and audit 2, m2 (wording of audit 2)): the problem sheet now has Theorem 4, too (item (xvi)).
   - Old: `The problem sheet \cite{N029} contains the first three of them, with short versions or sketches of the proofs.`
   - New: `The problem sheet \cite{N029} contains Theorems~\ref{thm:main}--\ref{thm:bodies}, with short versions or sketches of the proofs.`
8. **Section 2.4, before (2.7)** (audit 1, m6(a); Section 2.1 of the survey added, where the same martingale is used for the heat semigroup): credit to Rota.
   - Old: `We give short proofs with Brownian motion, since we need the same setting in Section~\ref{sec:small}.`
   - New: `The following proofs with Brownian motion go back to an argument of Rota; see \cite[Sections~1.3, 1.4 and~2.1]{DGM}. We include them, since we need the same setting in Section~\ref{sec:small}.`
9. **Section 4, Step 4** (audit 1, m2): before A_ρ is applied, the integrals converge in L^p only as improper integrals at 0.
   - Old: `where we have put $s=2\sigma$. We apply $A_\rho$ and get`
   - New: `where we have put $s=2\sigma$ and the integrals are improper at $0$. We apply $A_\rho$ and get`
10. **Section 10, (2)** (audit 2, m1, which contains audit 1, m5): item (xv) of the sheet (part A5 of the target) is named as not included; the order at p = p₀(K) for other bodies is named as open.
   - Old: `What is the order of $\eps^*_K(p,\lambda)$ as $\lambda\to0$? It lies between $\lambda^2$ and $\lambda$.`
   - New: `What is the order of $\eps^*_K(p,\lambda)$ as $\lambda\to0$? It lies between $\lambda^2$ and $\lambda$. The problem sheet \cite[item~(xv)]{N029} contains two partial results for this $p$, which are not included here. If only radial functions that do not increase with $|x|$ are admitted, then the order is $\lambda$. For all $0\le f\in L^p(\R^n)$ there is a quantitative form of Korry's theorem \cite{Ko} that $M_0$ has no fixed point $f\ne0$ in $L^p(\R^n)$. The order is also not known for other bodies with $p_0(K)<\infty$ and $p=p_0(K)$.`

Not changed: everything else. Neither audit has an optional diff.
