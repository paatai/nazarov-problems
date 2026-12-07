# Hostile audit of constructor B (with literature-novelty duty) — N031 / P114-Q2

Version audited: `constructor_B.md` as of 2026-12-07 11:45 (44061 bytes), with `code_B/dp3.py` and `code_B/dp2_check.py`.
Scratch code: `code_auditB/` (independent of `code_B/`). DP26 = arXiv:2611.29784v1, downloaded afresh to `/tmp/auditB/dp26/`
(TeX `SurpriseW_v1_arXiv.tex`, 983 lines; identical to the copy used by constructor B). Not saved in the repository.

STATUS: in progress (first save). Sections below are filled as the audit proceeds.

## 0. DP26 facts used by constructor B, checked against the preprint

DP26 environments share one counter: Theorem 1 `thm:main`, Theorem 2 `thm:alternating-size-three`, Lemma 3 `lem:trace`,
Lemma 4 `lem:stopping`, Lemma 5 `lem:center`, Lemma 6 `lem:refine`, Proposition 7 `prop:selection`, Corollary 8 `cor:sibupper`,
Lemma 9? — no: the counter continues with Lemma `lem:binary`, Lemma `lem:exampleQ`, Lemma `lem:drift`, Lemma `lem:log`.
(Exact numbers are fixed in §0.1 below after counting.)

| used by B | DP26 location | agrees? |
|---|---|---|
| characteristic $\sup_{I\in\mathcal D}\|\langle W\rangle_I^{1/2}\langle V\rangle_I^{1/2}\|^2$ | (eq:A2), §1 | yes, = NOTE's $[W]^{dy}_{\mathbf A_2}$ |
| size-3 weight: active steps, $p=2^j/\sqrt N$ on exits of step $j$, $2^N/\sqrt N$ on intervals reaching step $N$, $b=\sum_{j<N}2^{-j/2}\sum_{\mathcal I_j}\eta_I$, quadratic form | §4 "The weight" (TeX l. 783–811) | yes, verbatim |
| $p_I=\frac{2^j}{\sqrt N}(1+\frac{N-j}2)$ | (eq:three-p-average) | yes |
| $f=Ve_1=p(1,b,b^2/2)^t$, $g=We_3=p(b^2/2,-b,1)^t$, $f\cdot g=0$, $\|f\|^2_W=\|g\|^2_V=p_{R_0}$ | §4 (l. 815–821) | yes |
| trace formula $\mathrm{tr}(W(x)V(y))=1+\frac{p_x}{p_y}+\frac{p_y}{p_x}+(p_x+p_y)d^2+\frac14p_xp_yd^4$ | §4 "The characteristic" (l. 870–875) | yes (re-derived independently) |
| DP26's own bound $cN\le[W]\le C_0N$ for the size-3 weight | §4 (l. 876–898), constants not explicit | B re-proves it with explicit constants (Lemma 2.2) |
| size-2 weight (two continuing grandchildren, mass table, `eq:path`, `eq:example`) | §3.1 (l. 564–591) | yes |
| Lemma `lem:binary` (binary second moment) | l. 556–561, proof §3.3 | statement quoted correctly |
| Lemma `lem:exampleQ` ($N/8\le[W]\le C_0N$, uniform in biases) | l. 593–612 | statement quoted correctly |
| Lemma `lem:drift` | l. 621–640 | statement quoted correctly; B re-proves it with $w_k=\gamma_k$ |
| $\mathbb P_a$ mass of a sign path $2^{-j}\Lambda_j$, conditional law $(1+\omega a_j)/2$ | l. 613–620 | yes |
| `eq:testsplit` (testing split in Schur coordinates) | l. 230–236 | yes; B uses it with $L_{\mathcal I}$ in place of $T^R$ (an algebraic identity, valid for any linear operator acting coordinatewise) |
