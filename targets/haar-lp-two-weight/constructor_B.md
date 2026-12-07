# N004 — Constructor B (attack on the missing lemmas M1, M2)

Curated by Paata Ivanisvili

Status: work in progress (first save). Notation as in `NOTE.md` §2 and `constructor_A.md` §0. $p>2$ throughout
(the case $p<2$ is the dual one), $p'=p/(p-1)$, $r=p/2$, $r'=p/(p-2)$.
For a dyadic interval $I$: $X_I=\langle v\rangle_I$, $Y_I=\langle w\rangle_I$, $p_I=\Delta_Iv/X_I$, $q_I=\Delta_Iw/Y_I$,
$\eta_I=X_IY_I^{p-1}$ (so (B1) is $\sup_I\eta_I\le C_{B1}$).

## 0. Conventions I checked against NOTE.md

- (B1) $X_JY_J^{p-1}\le C_{B1}$.
- (B2) $\int_J(\sum_{I\subseteq J}|\Delta_Iw|^2\chi_I)^{p/2}v\le C_{B2}\,w(J)$.
- (B3) $\int_J(\sum_{I\subseteq J}|\Delta_Iv|^2\chi_I)^{p'/2}w\le C_{B3}\,v(J)$.
- (B4) $\int_J(\sum_{I\subseteq J}|p_Iq_I|Y_I\chi_I)^{p}v\le C_{B4}\,w(J)$; (B5) $\int_J(\sum_{I\subseteq J}|p_Iq_I|X_I\chi_I)^{p'}w\le C_{B5}\,v(J)$.
- (LT_p) $\int_J(\sum_{I\subseteq J}|\Delta_Iw|^2\frac{X_I}{Y_I}\chi_I)^{r'}w\le C_{LT}\,v(J)$
  (constructor A writes $\frac14|\Delta_Iw|^2$; the factor only changes $C_{LT}$ by $4^{-r'}$).
- quadratic $A_p$: $[w,v]_{p,p}$ = best constant in $\|(\sum_Q(a_QY_Q)^2\chi_Q)^{1/2}\|_{L^p(v)}\le C\|(\sum_Qa_Q^2\chi_Q)^{1/2}\|_{L^p(w)}$.

(Sections below are being written.)
