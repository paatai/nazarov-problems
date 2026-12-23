Curated by Paata Ivanisvili

# Proof from the sheet N016 (copied without change, 21 December 2026, for the hostile audit)

Status: checked by its author only. Notation and the black box are in `blind_statements_A.md`; [BMS] = Baernstein-Montgomery-Smith, [AAB] = arXiv:2609.28311v2.

```latex
\begin{proposition*}
Let $1<p<\infty$, $p\ne2$. There is a function $f$ with $Df\in L^p$ such that $I(t)=\int_{\C}B_p(Df_t)\,dA$, where $f_t$ is the heat extension of $f$, satisfies $I(0)=0$ and $I(t)>0$ for all large $t$. So the function $I$, which is nonnegative by \cite{AAB} and tends to $0$ as $t\to\infty$, is not monotone. \textup{(}For $1<p<2$, $B_p(A)=[\frac1{p-1}|a_+|-|a_-|](|a_+|+|a_-|)^{p-1}$.\textup{)}
\end{proposition*}
\noindent For $p>2$ and $\varphi=\bar\partial f$ this means that $t\mapsto\int b(B\varphi_t,\varphi_t)\,dA$ starts at $0$, becomes negative and returns to $0$. A Bellman function proof of (1) with the function $b$ would need that this integral is nondecreasing.

\begin{proof}
Let $0<\alpha<\min\{\frac12,\frac1p\}$, $c=r=\frac12$. Put $f(z)=1/\bar z$ for $|z|\ge1$, $f(z)=\pm c+(z\mp c)\,|(z\mp c)/r|^{-2\alpha}$ in the discs $|z\mp c|<r$, and $f(z)=z$ in the rest of the unit disc. Integration in polar coordinates gives $I(0)=0$ (these are extremal functions of \cite[\S6]{BMS}). The function $\mu=\partial f\ge0$ is even, vanishes outside the unit disc, and $f=\frac1{\pi\bar z}*\mu$. By the mean value property $\int\mu=\pi$ and $\int\omega^2\mu(\omega)\,dA=0$; moreover $\int\omega^2|\omega|^2\mu(\omega)\,dA=-\kappa<0$, $\kappa=\frac{3\pi\alpha c^2r^4}{2-\alpha}$.

Let $\tau=4t$, $g=\partial f_t$, $h=\bar\partial f_t$, $k(\zeta)=\zeta^2E(|\zeta|^2)$, $E(\rho)=\rho^{-2}(1-(1+\rho)e^{-\rho})=\frac12-\frac\rho3+\dots$. Then
\[
\tau g(\sqrt\tau\zeta)=\frac1\pi\int e^{-|\zeta-\omega/\sqrt\tau|^2}\mu(\omega)\,dA,\qquad
\tau h(\sqrt\tau\zeta)=-\frac1\pi\int k(\zeta-\omega/\sqrt\tau)\,\mu(\omega)\,dA .
\]
As $\tau\to\infty$ these functions converge, uniformly with all derivatives, to $e^{-|\zeta|^2}$ and $-k(\zeta)$. Since $e^{-\rho}+\rho E(\rho)=(1-e^{-\rho})/\rho$ is strictly decreasing, the points $\sqrt\tau\zeta$ where $|g|+|h|$ is maximal satisfy $\zeta\to0$. The function $h$ is even, so $\partial h$ is odd, and $\partial_\zeta\bigl(\tau h(\sqrt\tau\zeta)\bigr)$ differs from $-\zeta$ by at most $\frac12|\zeta|$ if $|\zeta|\le\varepsilon$ and $\tau$ is large. So $\partial h\ne0$ for $0<|z|\le\varepsilon\sqrt\tau$, and $h(0)=-\frac{\kappa}{3\pi\tau^3}(1+o(1))\ne0$.

Consequently $h\ne0$ at every maximum point $z_0$ of $|g|+|h|$ if $t$ is large. Indeed, $g>0$ is smooth; if $h(z_0)=0$, add the inequalities $g+|h|\le g(z_0)$ at $z_0+v$ and $z_0-v$. This gives $|h(z_0+v)|+|h(z_0-v)|=O(|v|^2)$, so all first derivatives of $h$ vanish at $z_0$, which was excluded.

Let $J(s)=\int L(Df_t/s)\,dA$, $s>0$. By \cite[Theorem~1]{AAB}, $J\ge0$, and $I(t)$ is a positive multiple of $\int_0^\infty s^{p-1}J(s)\,ds$. Since $\int\det Df_t=0$,
\[
J(s)=\int_{\{|g|+|h|>s\}}\Bigl(1-\frac{|g|-|h|}s\Bigr)\Bigl(\frac{|g|+|h|}s-1\Bigr)dA .
\]
If $s$ is slightly smaller than $m=\max(|g|+|h|)$, then on the set of integration $|h|$ is bounded below by a positive constant and $|g|-|h|\le m-2|h|<s$. So $J(s)>0$ for these $s$, and $I(t)>0$.
\end{proof}


```

## Errata after the audit (21 December 2026, 23:22 PT)

From `audit_hostile_A.md` (F1–F4). They change no step of the proof.
- **F1.** First ∫det Df_t = 0 and the formula for J(s), then the Mellin formula. For p > 2 the pointwise formula is the one for L − det: ∫₀^∞s^(p−1)(L−det)(A/s)ds = 2/(p(p−1)(p−2)) · B_p(A) (with L alone the integral diverges at s = ∞). For 1 < p < 2 it is the one for L: ∫₀^∞s^(p−1)L(A/s)ds = 2/(p(2−p)) · B_p(A).
- **F2.** [AAB, Theorem 1] is stated for smooth periodic perturbations. It is used here with A = 0, after dilation and density, for maps with Df ∈ L².
- **F3.** "so all first derivatives of h vanish at z₀; hence z₀ = 0, which contradicts h(0) ≠ 0."
- **F4.** The sentence "A Bellman function proof of (1) with the function b would need that this integral is nondecreasing" claims too much. Correct: (1) cannot be proved by showing that this integral is monotone in t. Reason for I(t) → 0: |Df_t(z)| ≤ Cτ⁻¹(1+|z|²/τ)⁻¹, so I(t) = O(t^(1−p)).

Note: the sheet N016 now has the second proof (`blind_reconstruction_A.md`), which gives I(t) > 0 for every t > 0. By `audit_hostile_B.md` this conclusion holds for the function above as well.
