Curated by Paata Ivanisvili

# REVISIONS: `paper/almost-centered-lower-bounds`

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
