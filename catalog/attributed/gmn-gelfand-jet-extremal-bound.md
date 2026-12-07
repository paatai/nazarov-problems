# Sharp \(L^\infty\) bound for the extremal solution of the Gelfand-type turbulent-jet problem (left open by Gordon–Moroz–Nazarov) *(borderline)*

**Status: UNCLEAR** (2026; a solution with a matching lower bound is claimed in an unrefereed preprint, see below).

This is borderline because the citing paper describes a gap "left partially unresolved" in a paper Nazarov coauthored; no explicit "question" is quoted. Nazarov also advised the solving project.

## Origin
P. V. Gordon, V. Moroz, F. Nazarov, *Gelfand-type problem for turbulent jets*, J. Differential Equations 269 (2020), 5959–5996. Theorem 1.2/1.3 gives the upper bound on \(u^*_\alpha(0)\) only under additional assumptions on \(f\).

## Citing work (verbatim)
A. Czemerinski, A. Mikheyenko, N. Tannas, P. Yao, *Gelfand-type problem for turbulent jets: sharp \(L^\infty\) bound on extremal solutions*, arXiv:2607.22306 (2026; Kent State REU).
- Abstract:
  > "Our main result closes the gap in [GMN], where the question of finding an explicit sharp bound for the \(L^{\infty}\) norm of the extremal solution in the asymptotic limit of strong flows was left partially unresolved. Namely, we obtain the matching upper and lower bounds under no additional assumptions on the nonlinear reaction rate."
- Introduction:
  > "An upper bound on \(u_\alpha^*(0)\) was established only under additional assumptions on the non-linearity. We show the desired upper bound holds without such additional assumptions and prove a matching lower bound."
- Acknowledgements: "The authors would like to thank Peter Gordon and Fedor Nazarov for their guidance and assistance on the project".

## Restatement
Let \(B\subset\mathbb R^2\) be the unit disc and consider
\[
-\Delta u-\alpha r\varphi(r)\partial_r u=\lambda\psi(r)f(u)\ \text{ in }B,\qquad u>0,\qquad u|_{\partial B}=0.
\]
The assumptions are:
- \(f>0\) is increasing, convex and \(C^1\), with \(K=\int_0^\infty ds/f<\infty\);
- \(\varphi\) and \(\psi\) are decreasing Lipschitz profiles with \(\varphi(0)=\psi(0)=1\), and \(\int_0^1\max_{[0,s]}\psi/\varphi<\infty\).

GMN showed that \(\lambda^*(\alpha)\sim 2K\alpha/\log\alpha\) and that the extremal solution blows up only at the origin as \(\alpha\to\infty\).

**Result:** \(u^*_\alpha(0)\asymp A_\alpha\), where \(f'(A_\alpha)\asymp\log\alpha\). That is, there are constants with \(u^*_\alpha(0)\le cA\), \(f'(A)=C\log\alpha\), and \(u^*_\alpha(0)\ge\tilde c\tilde A\), \(f'(\tilde A)=\tilde C\log\alpha\).

## Related later work (not attributing a question)
T. Guo, P. V. Gordon, *On shifting the thermal explosion threshold by a vortical flow in dimension two*, arXiv:2606.07307 (2026), which thanks Nazarov for discussions.

## Assessment
Precise. Medium, and now solved. Of interest mainly as an example of a "left open" item in a Nazarov paper being closed.
