Curated by Paata Ivanisvili

# Revisions: paper/bergman-angular-mass-sectors

## Version 1.1 (02:04 PT, 22 December 2026): stronger Corollary 3, three complements; the paper stays FINAL

Reason: the optional statements of the two paper audits, approved by the coordinator on 22 December 2026. Who proved and who checked each of them: `STATUS.md`. Theorems 1 and 2 and their proofs are unchanged. The numbers of all theorems, sections and formulas are the same as in version 1; new are Remarks 4.2 and 5.1.

1. Version line on the first page.
   - New: `\date{Version 1.1, 22 December 2026}`
2. Abstract, the consequence for extremal dilatations.
   - Old: `the arguments of an extremal dilatation $\kappa$ of the disc are dense in the unit circle, unless $\kappa=k|\varphi|/\varphi$ with a constant $k$ and an integrable holomorphic function $\varphi$. This was conjectured by Ortel and Smith.`
   - New: `the essential range of an extremal dilatation $\kappa$ of the disc contains the circle $\{|w|=\|\kappa\|_\infty\}$, unless $\kappa=k|\varphi|/\varphi$ with a constant $k$ and an integrable holomorphic function $\varphi$. In particular, except in this case the arguments of $\kappa$ are dense in the unit circle, as conjectured by Ortel and Smith.`
3. Section 1.2, after Theorem 2: one more sentence.
   - New: `The hypothesis $f\in A^p_\beta$ in~(a) can be omitted: if $f$ is holomorphic in $\D$, $f(0)=0$ and $m(f;\D)=\infty$, then \eqref{e:cond} implies $m\bigl(f;f^{-1}(\Sigma_\eps)\bigr)=\infty$ (Remark~\ref{r:infinite}).`
4. Corollary 3, second alternative.
   - Old: `or for every non-empty open arc $I\subset\T$ the set $\{z\in\D:\kappa(z)\ne0,\ \kappa(z)/|\kappa(z)|\in I\}$ has positive area.`
   - New: `or the essential range of $\kappa$ contains the circle $\{|w|=k\}$; that is, for every $w_0$ with $|w_0|=k$ and every $r>0$ the set $\{z\in\D:|\kappa(z)-w_0|<r\}$ has positive area.`
5. The paragraph after Corollary 3: "In other words" is now "In particular", and one sentence on the theorem of Huang is added.
   - New: `By Corollary~\ref{c:extremal}, his theorem in this form also remains true for every $\theta<\pi$.`
6. Section 1.5.
   - Old: `we have no explicit lower bound for it. The function $f(z)=z$ shows that $\delta(\eps)\le\eps/\pi$. We do not know`
   - New: `we give no explicit lower bound for it. The function $f(z)=z$ shows that $\delta(\eps)\le\eps/\pi$, and Remark~\ref{r:small} shows that $\delta(\eps)\le24\eps^2$ for $\eps\le\frac18$. We do not know`
7. Remark 4.1 (half-plane): the statement is now "if and only if (1.2) holds". The first half of the proof is unchanged. In the second half the single function −(1−iw)^{−α}, which settles only q > 2+β, is replaced by the functions F_a(w) = −(1−iw)^{−a}, α < a < 2, a → α, with an exact formula for their masses.
8. New Remark 4.2 (functions of infinite norm): if (1.2) holds, f(0) = 0 and m(f; 𝔻) = ∞, then m(f; f^{−1}(Σ_ε)) = ∞.
9. New Remark 5.1 (small sectors): for 0 < ε ≤ 1/8 the best constant in Theorem 1 is at most 24ε², even for univalent functions.
10. Proposition 6.1: the same change of the statement as in Corollary 3. Case 1 of the proof is unchanged. Case 2 is new and shorter: if |κ − w_0| ≥ r almost everywhere, w_0 = ke^{it_0}, then Re(κe^{−it_0}) ≤ k − r²/(2k), and Theorem 1 with ε = r²/(4k²) gives a contradiction.

md5: `main.tex` 8003ab015ddbde8f7d0e783af513f408, `main.pdf` 5574c715b15d2ca1b94ed245f451f3be (version 1: 6847dfda9eefc9e56fadb17aa3338c85, 604ace1445c0a9ca22d16995487f1317). 9 pages, 8 before. Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied. No git command that writes was run.
