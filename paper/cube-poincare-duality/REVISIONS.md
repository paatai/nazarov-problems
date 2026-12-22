Curated by Paata Ivanisvili

# Revisions — paper/cube-poincare-duality

Version 1 (FINAL since 16:27 PT, 21 December 2026) and the fixes of its two paper audits are described in `STATUS.md`.

## Version 1.1 (22:45 PT, 21 December 2026): status of the case p = 1

Reason: the paper said that T₁ = √(2/π) is claimed in two unrefereed preprints. The proof has been checked since, independently by two readers of this project, without a gap
(sheet N206; `catalog/recheck/sweep2_G.md`, block N206; `catalog/recheck/second_check_N206.md`). Two places of `main.tex` differ from version 1.

1. §1.2, paragraph on p = 1.
   - Old: "Two unrefereed preprints of 2026 claim $T_1=\sqrt{2/\pi}$ \cite{HW,Tom}."
   - New: "In two preprints of 2026, Tomar \cite{Tom} and, independently, Han and Wang \cite{HW} proved that $T_1=\sqrt{2/\pi}$."
2. Remark 7.2, last paragraph.
   - Old: "The unrefereed preprint \cite[Theorem~2.4 and Corollary~6.1]{HW} claims that $\sqrt{\pi/2}$ is the best constant that does not depend on $n$. With this constant the proof of part~(b) would give $c_p\ge(2/\pi)^{(4-3p)/2}$."
   - New: "The best constant that does not depend on $n$ is $\sqrt{\pi/2}$; this is proved in the preprints \cite[Appendix~A of version~4]{Tom} and \cite[Theorem~2.4 and Corollary~6.1]{HW}. With this constant the proof of part~(b) gives $c_p\ge(2/\pi)^{(4-3p)/2}$."

No theorem, proof or number changed. The bibliography is unchanged, because it already had both preprints. Proposition 1.3(b), $c_p\ge(2/\pi)^{4-3p}$, stays as it is: it does not use the preprints.
All other sentences on p = 1 stay correct. Opened for this version: Appendix A of [Tom] (version 4, 28 November 2026), Theorem 2.4 and Corollary 6.1 of [HW].
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no over- or underfull boxes, no undefined references. 18 pages, metadata unchanged.
md5: `main.tex` 86074e1c28e175bbfbba13ecfbab112a, `main.pdf` 8e1dddab3ad93f8a41ccfc5f9b4c77f0.

## Version 1.1, revision 1 (22 December 2026, 09:16 PT): range of a quoted theorem; no theorem changed

Reason: Theorem 1.10 of [DIR] states ‖∇f‖_p ≥ ‖f − 𝔼f‖_p for all f with values in {0,1} and all p ≥ 1.00114. For p ≥ 5 this is false: for the indicator function f of one point of {−1,1}² one has 2^(p+2)𝔼|∇f|^p = 2^(p/2) + 2 and
2^(p+2)𝔼|f − 𝔼f|^p = (3/2)^p + 3·2^(−p), and the second number is larger. For 1 ≤ p ≤ 2 the inequality is true and follows from Theorem 1.3 of [DIRX]. One place of `main.tex` differs from version 1.1.

1. §1.2, paragraph on p = 1.
   - Old: "For functions with values in $\{0,1\}$ the inequality $\|\nabla f\|_p\ge\|f-\E f\|_p$ is known for $p\ge1.00114$ \cite[Theorem~1.10]{DIR} and for $p=1$ \cite[Theorem~1.3]{DIRX}."
   - New: "For functions with values in $\{0,1\}$ the inequality $\|\nabla f\|_p\ge\|f-\E f\|_p$ is known for $1\le p\le2$. For $p=1$ it is \cite[Theorem~1.3]{DIRX}; the other cases follow, since $2^p\E|\nabla f|^p$ is the mean of the $\frac p2$-th power of an integer-valued function, while $2^p\E|f-\E f|^p$ is convex in $p$ and has the same value for $p=1$ and $p=2$. (In \cite[Theorem~1.10]{DIR} the inequality is stated for all $p\ge1.00114$; for $p\ge5$ it is false, for the indicator function of one point of $\{-1,1\}^2$.)"

No theorem, proof or number of the paper changed; the bibliography is unchanged. The new sentences were not read by the paper auditors. md5: `main.tex` 699eee180f7f7712f8ab770455bf6029, `main.pdf` 46b7d0d5ceb095db788c5c0064bd7056; 18 pages.
