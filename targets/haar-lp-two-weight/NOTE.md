# N004 (catalogue P011-Q1): two-weight L^p (p ≠ 2) bounds for the Haar multiplier family — is the copied list equivalent?

Curated by Paata Ivanisvili

Role: note-writer (locked note, Step 1). Constructor A's work is in `constructor_A.md`.

## 1. Source

F. Nazarov, S. Treil and A. Volberg, *Bellman functions and two weight inequalities for Haar multipliers*,
J. Amer. Math. Soc. 12 (1999), no. 4, 909–928, DOI 10.1090/S0894-0347-99-00310-0, arXiv:math/9711209
(TeX: `data/src/P011/main.tex`). The question is in §10 "Concluding remarks", item 1), p. 35 of the arXiv PDF
(`main.tex` lines 2430–2440). Verbatim:

> 1) Seems like the case $p=2$ is a true miracle, because in this case we were able to give a finite list of simple
> conditions which are necessary and sufficient for two weight boundedness of our family $T_{\pm}$ of
> Calderón-Zygmund operators. As for $p \neq 2$ case, there are strong indications that the similar list of
> conditions (which can be actually copied from the "$p=2$" case) will not be equivalent to two weights estimate.

The item continues: "Let us notice that there exists an approach through Cotlar-Sadosky theory to two weight
estimate for the Hilbert transform even for $p \neq 2$ (see [CS2])."

The published version (JAMS 12, p. 911) adds: "since the main result of our paper - Sawyer type theorem for Haar
multipliers - fails in any $L^p$ with $p\neq 2$, we decided not to include the corresponding pieces." No proof is given.

The $p=2$ "list" in the source (`main.tex` lines 288–372):
- Theorem 0.1 (Sawyer-type testing): for all $J\in\mathcal D$,
  $\sup_\sigma |J|^{-1}\int_J|T_\sigma(\chi_Jw)|^2v\le C\langle w\rangle_J$ and
  $\sup_\sigma |J|^{-1}\int_J|T_\sigma(\chi_Jv)|^2w\le C\langle v\rangle_J$.
- Theorem 0.2: (1) $\langle v\rangle_J\langle w\rangle_J\le C$; (2) $|J|^{-1}\sum_{I\subseteq J}|\langle v\rangle_{I_-}-\langle v\rangle_{I_+}|^2\langle w\rangle_I|I|\le C\langle v\rangle_J$;
  (3) the same with $v\leftrightarrow w$; (4) $T_0$ is bounded from $L^2(w^{-1})$ to $L^2(v)$, where
  $T_0f=\sum_I|I|^{-1}\alpha_I\langle f\rangle_I\chi_I$ and $\alpha_I=|p_I||q_I||I|$ (notation below).
- Theorem 0.3: (4) holds iff the two Sawyer testing conditions for $T_0$ hold.

## 2. Precise statement (interpretation fixed here)

**Setting.** $\mathcal D$ = dyadic intervals of $\mathbb R$; $I_\pm$ = left/right halves; $\langle f\rangle_I=|I|^{-1}\int_If$;
$h_I=|I|^{-1/2}(\chi_{I_-}-\chi_{I_+})$; for $\sigma\in\{-1,1\}^{\mathcal D}$, $T_\sigma f=\sum_I\sigma_I(f,h_I)h_I$.
Weights $v,w$: locally integrable, positive a.e. $1<p<\infty$, $p'=p/(p-1)$.
Notation: $\Delta_If=\langle f\rangle_{I_-}-\langle f\rangle_{I_+}$ (so $(f,h_I)=\tfrac12|I|^{1/2}\Delta_If$),
$p_I=\Delta_Iv/\langle v\rangle_I$, $q_I=\Delta_Iw/\langle w\rangle_I$, $w(E)=\int_Ew$.

**The estimate.**
(E_p) $\ \sup_\sigma\|T_\sigma(fw)\|_{L^p(v)}\le C\|f\|_{L^p(w)}$ for all $f$.
For $p=2$ this is NTV's $\sup_\sigma\|M_v^{1/2}T_\sigma M_w^{1/2}\|<\infty$. Since $T_\sigma$ is self-adjoint,
(E_p) for $(v,w)$ is the same as (E_{p'}) for $(w,v)$. This self-duality also holds for both lists below, so
statements "for all weights at exponent $p$" and "at exponent $p'$" are equivalent. **WLOG $p>2$** when convenient.

**Copied list (a_p)** (literal copy of Theorem 0.1; NTV's normalization $|J|^{-1}\int\le C\langle w\rangle_J$ is $\int\le Cw(J)$):
- (A1_p) $\sup_\sigma\int_J|T_\sigma(\chi_Jw)|^pv\le C\,w(J)$ for all $J$;
- (A2_p) $\sup_\sigma\int_J|T_\sigma(\chi_Jv)|^{p'}w\le C\,v(J)$ for all $J$.

**Copied list (b_p)** (copy of Theorems 0.2–0.3; this interpretation is fixed here):
- (B1_p) joint $A_p$: $\langle v\rangle_J\langle w\rangle_J^{p-1}\le C$;
- (B2_p) $\int_J\big(\sum_{I\subseteq J}|\Delta_Iw|^2\chi_I\big)^{p/2}v\le C\,w(J)$;
- (B3_p) $\int_J\big(\sum_{I\subseteq J}|\Delta_Iv|^2\chi_I\big)^{p'/2}w\le C\,v(J)$;
- (B4_p) $\int_J\big(\sum_{I\subseteq J}|p_Iq_I|\langle w\rangle_I\chi_I\big)^{p}v\le C\,w(J)$;
- (B5_p) $\int_J\big(\sum_{I\subseteq J}|p_Iq_I|\langle v\rangle_I\chi_I\big)^{p'}w\le C\,v(J)$.

Here (B4_p)+(B5_p) together are equivalent to "$T_0(\cdot\,w)$ is bounded $L^p(w)\to L^p(v)$", the copy of
Theorem 0.2(4). This equivalence holds for every $p$ by the positive-operator testing theorem (Lacey–Sawyer–Uriarte-Tuero; Treil).

**Ambiguities and how they are fixed.**
1. *Copy of the Carleson conditions 0.2(2),(3).* At $p=2$,
   $\sum_{I\subseteq J}|\Delta_Iw|^2\langle v\rangle_I|I|=\int_J\sum_{I\subseteq J}|\Delta_Iw|^2\chi_I\,v$, so the Carleson sum and the square-function testing coincide.
   For $p\neq2$ we fix the square-function form (B2_p),(B3_p). This is the form that the testing list (a_p) implies (Khintchine), and Theorem B (constructor) shows that (a_p) and (b_p) are then equivalent.
   Another natural copy is the "$\ell^p$-Carleson" form $\sum_{I\subseteq J}|\Delta_Iw|^p v(I)\le Cw(J)$. For $p\ge2$ it is implied by (B2_p), since $\sum_I|x_I|^p\le(\sum_I|x_I|^2)^{p/2}$; for $p\le2$ the reverse holds. The two forms are not equivalent in general, and we do not treat the $\ell^p$ form.
2. *$I\subset J$ versus $I\subseteq J$, and localized versus full $T_\sigma$ in (A1),(A2).* Given (B1_p), the term $I=J$ and the terms with $I\supsetneq J$ contribute at most $C(p)\,[\text{B1}]\,w(J)$. So these choices change constants only (constructor §1).
3. *Which list.* "The similar list ... copied from the $p=2$ case" can mean (a_p) or (b_p). By Theorem B (constructor) they are one condition for every $p$, so the ambiguity disappears.

**Question (Q_p).** Does (b_p) (equivalently (a_p)) imply (E_p)? The converse (E_p) ⇒ (a_p) is trivial.
The aim is a counterexample, a proof, or the smallest missing lemma.

## 3. Known results (verified in the sources where marked)

- [NTV] $p=2$: (E_2) ⟺ (a_2) ⟺ (b_2) (Theorems 0.1–0.3; verified in `main.tex`).
- [NTV, p. 911] asserts failure of the Sawyer-type theorem for every $p\neq2$, without proof.
- [Vu16] E. Vuorinen, J. Fourier Anal. Appl. 22 (2016) 1059–1075, arXiv:1412.2127, §4 (verified in the TeX). Nazarov's unpublished manuscript gives, for each $p\neq2$, "a certain operator related to Haar multipliers" for which the Sawyer testing conditions with exponent $p$ do not imply the two-weight estimate. Hence no universal constant works for all well-localized operators.
  [Vu16] characterizes well-localized operators by quadratic ($\ell^2$-valued) testing.
- [Vu17] E. Vuorinen, Studia Math. 237 (2017) 25–56, arXiv:1504.05759 (verified in the TeX).
  - *Quadratic $\mathscr A_{p,q}$ condition* $[\sigma,w]_{p,q}$: the best constant in $\|(\sum_Q(a_Q\sigma(Q)/|Q|)^2\chi_Q)^{1/2}\|_{L^q(w)}\le C\|(\sum_Qa_Q^2\chi_Q)^{1/2}\|_{L^p(\sigma)}$.
  - It is comparable to the two-weight Stein inequality constant, and $[\sigma,w]_{p,q}\approx[w,\sigma]_{q',p'}$.
  - It equals the plain $A_{p,q}$ constant if $p\le2\le q$, and is strictly stronger if $p>2$ or $q<2$. In particular it is strictly stronger for $p=q\neq2$ (his example, §6).
  - The dyadic square function $f\mapsto S(f\sigma)$, $L^p(\sigma)\to L^q(w)$, is bounded iff quadratic testing holds and $[\sigma,w]_{p,q}<\infty$; the quadratic $\mathscr A$ is necessary.
  - Dyadic shifts (in an $\mathcal R$-bounded sense) are characterized by direct and dual quadratic testing, given quadratic $\mathscr A$.
- [LT] J. Lai and S. Treil, *Two weight $L^p$ estimates for paraproducts in non-homogeneous settings*, arXiv:1507.05570 (verified in the TeX; published version not checked).
  - For $p\le2$, two-weight paraproducts and "generalized vector paraproducts" $f\mapsto(\sum_I|\langle f\rangle^\mu_I|^2|b_I|^2)^{1/2}$, $L^p(\mu)\to L^p(\nu)$, are characterized by one testing condition.
  - For $p>2$ an extra "adjoint" testing condition for an auxiliary positive operator $\widetilde\Pi$ (acting $L^{p/2}(\mu)\to L^{p/2}(\nu)$) is needed. They give a counterexample showing that it is not implied (§3, triadic Cantor construction).
  - The Rubio de Francia proposition of their §4 shows $\|\Pi\|^2\le\|\widetilde\Pi\|\le4r'\|\Pi\|^2$, with $r=p/2$.
- [LSUT] M. Lacey, E. Sawyer, I. Uriarte-Tuero, arXiv:0911.3437; [Tr12] S. Treil, *A remark on two weight estimates for positive dyadic operators*, arXiv:1201.1455 (main "bilinear embedding" theorem verified in the TeX). For $\alpha_I\ge0$ and Radon measures $\mu,\nu$:
  $\sum_I\alpha_I|\int_If\,d\mu||\int_Ig\,d\nu|\le C_1\|f\|_{L^p(\mu)}\|g\|_{L^{p'}(\nu)}$ iff both local testing conditions hold, with $C_2\le C_1\le C(p)C_2$.
- [AST] M. Alexis, E. Sawyer, I. Uriarte-Tuero, J. Anal. Math. 156 (2025) 27–33, arXiv:2301.10046. The two-weight $T1$ theorem fails for the Hilbert transform when $p\neq2$. The mechanism is an $\ell^2$-versus-$\ell^p$ mismatch with point masses at the zeros of $H\omega$. Remark 2 points to Nazarov's unpublished Bellman note for Haar multipliers.
- [HV18] T. Hytönen, E. Vuorinen, Mathematika 64 (2018) 284–302: two-weight $L^p(\ell^2)\to L^p$ inequalities.
- No published counterexample exists for the uniform family $\{T_\sigma\}$ with the full copied list (openness block P011-Q1).

## 4. Case split / sub-questions

1. **(a_p) versus (b_p).** Are the two copied lists the same condition? *Tractable*: yes for every $p$ (Theorem B, constructor §2).
2. **Structure of (E_p).**
   - Decompose $\sum_I|(fw,h_I)||(gv,h_I)|$ with the disbalanced Haar decomposition.
   - Show that (E_p) is equivalent to: two square-function bounds, plus boundedness of $T_0$.
   - Then, via [Vu17] and [LT], reduce to: (b_p), plus the quadratic $A_p$ condition $[w,v]_{p,p}<\infty$, plus one Lai–Treil adjoint testing condition (the one on the side with exponent $>2$).
   - *Tractable* (Theorems A and C, constructor §3–§4).
3. **Missing lemmas.** Does (b_p) imply
   - (M1) $[w,v]_{p,p}<\infty$, and
   - (M2) for $p>2$, the Lai–Treil condition (LT_p): $\int_J(\sum_{I\subseteq J}\langle v\rangle_I\langle w\rangle_I q_I^2\chi_I)^{p/(p-2)}w\le C v(J)$?

   For $p<2$, (M2) is the dual condition with $(v,w,p)\to(w,v,p')$. Q_p has a positive answer iff both M1 and M2 hold. A counterexample must violate M1 or M2 while keeping (b_p). *Open; this is the core.*
4. $p>2$ versus $p<2$: equivalent by self-duality (for all weights simultaneously).

## 5. Forbidden / false routes

- **A single multiplier is not enough.** A counterexample for one $T_\sigma$ (Nazarov's unpublished one) does not transfer: (a_p) for the family contains the square-function testing (B2_p),(B3_p) through Khintchine. A family counterexample must keep all five conditions.
- **Vuorinen's quadratic-$A$ example ([Vu17] §6)** separates quadratic $A_{p,q}$ from $A_{p,q}$, but it fails the scalar testing conditions. It is not a counterexample here (checked by constructor A, see `constructor_A.md` §6).
- **Lai–Treil's counterexample ([LT] §3)** has a symbol $b$ that is unrelated to $\mu$. Here the paraproduct symbol is forced to be $\Delta_Iw$, the jumps of the input weight itself, and their symbol is a $\nu$-martingale difference, not constant on $I$. It does not transfer directly.
- **Spine (single-chain) weights, $v\equiv$ const, and homogeneous one-scale Cantor models** do not separate. Heuristics and computations are in constructor §6. Separation, if it exists, needs branching at many scales.
- **(LT_p) cannot be derived from (B1)+(B2) alone.** In the critical saturated spine (constructor §6, C10), $C_{B1},C_{B2}$ stay bounded while $C_{LT}\asymp N$. Any proof of M2 must use (B3) (or (B4),(B5)).
- **Plain $A_p$-type reasoning cannot show sufficiency.** The quadratic $A_p$ is strictly stronger than $A_p$ [Vu17], and it is necessary for (E_p) (Theorem A). So any proof of sufficiency must extract $\ell^2$-valued information from the scalar conditions (B2)–(B5).

## 6. Claims ledger

Initial status = as planned at Step 1. Current status = after constructor A (pointers into `constructor_A.md`; audit pending).

| # | Claim | Initial | Current (constructor A) |
|---|---|---|---|
| C1 | Reformulation: $\sup_\sigma\|T_\sigma(\cdot w)\|_{L^p(w)\to L^p(v)}$ = best $C$ in $\sum_I|(fw,h_I)||(gv,h_I)|\le C\|f\|_{L^p(w)}\|g\|_{L^{p'}(v)}$ | [to prove] | [proved] Lemma 1.1 |
| C2 | (A1_p) or (A2_p) ⇒ (B1_p); localization | [to prove] | [proved] Lemma 1.3 |
| C3 | Theorem B: (a_p) ⟺ (b_p) for every $1<p<\infty$, constants depending only on $p$ | [to prove] | [proved] §2 |
| C4 | Theorem A: (E_p) ⟺ $\|S(\cdot w)\|_{L^p(w)\to L^p(v)}+\|S(\cdot v)\|_{L^{p'}(v)\to L^{p'}(w)}+\|T_0(\cdot w)\|_{L^p(w)\to L^p(v)}<\infty$ | [to prove] | [proved] §3 (cites Burkholder, Stein, [Vu17] §3–§4) |
| C5 | Theorem C: for $p>2$, (E_p) ⟺ (b_p) + $[w,v]_{p,p}<\infty$ + (LT_p); dual statement for $p<2$ | [to prove] | [proved] §4 (also cites [Tr12], [LT] §1–§2, Doob; the Rubio de Francia step of [LT] §4 is reproved) |
| C6 | Reduction: (b_p) suffices for (E_p) at exponent $p$ iff (M1) and (M2) hold quantitatively | [to prove] | [proved] Corollary C.1 |
| C7 | $v\equiv$ const: no separation | [to prove] | [proved] §6 |
| C8 | Vuorinen's quadratic-$A$ example fails (B3_p) | — | [proved] §6 |
| C9 | Spine / one-scale Cantor models: no separation | [evidence] | heuristic only (§5–§6) |
| C10 | Saturated spines: (LT_p) and (B3_p) blow up together; hence (B1)+(B2) ⇏ (LT_p) | — | [proved computation in the model] + [numerical] §6 |
| M1 | (b_p) ⇒ $[w,v]_{p,p}<\infty$ | open | open (§5) |
| M2 | (b_p) ⇒ (LT_p) ($p>2$) (equivalent, given M1, to (b_p) + $[w,v]_{p,p}<\infty$ ⇒ (LT_p)) | open | open; sharpened Conjecture M2′: (B1)+(B3) ⇒ (LT_p) (§6) |

## 7. Verification progress (2026-12-07 02:37 PT)
- Hostile audit (`audit_hostile.md`): C1, C3 (Theorem B), C4 (Theorem A), C5 (Theorem C), C6 (Corollary C.1), C8, C10 VALID; C2, C7 VALID WITH FIXES
  (applied as post-audit fixes in `constructor_A.md`). Novelty: Theorem B, Theorem C and Corollary C.1 NEW AS FAR AS WE CAN TELL; Theorem A PARTLY
  KNOWN (p = 2 is NTV's reduction). Killer duty: no counterexample to M1, M2, M2′. Ambiguity 2 dual constants: (B3) C(p)[B1]^{p′−1}v(J).
- Pending: blind reconstruction of Theorems B, C and Corollary C.1; constructor B on M1, M2 (running).
- 2026-12-07 04:57 PT: hostile audit C (`audit_hostile_C.md`): Lemma 1 (+ Cor. 2) VALID; the §4/§7 chain VALID WITH FIXES (cosmetic, applied); M2 VALID;
  Theorem 4 (copied list ⟺ uniform estimate, all 1 < p < ∞) VALID incl. duality; threshold VALID. The result contradicts only the unproved 1999
  sentence (repeated without proof in AST 2025); Nazarov's example is a single multiplier, AST the Hilbert transform, Lai–Treil a paraproduct with
  a free symbol; AST's construction moved to the sign family breaks (B3) and maximal testing. Killer: no counterexample (incl. the 2019
  square-function counterexample, which fails (B3), (B5)). Novelty: Lemma 1, M2, Theorem 4 NEW AS FAR AS WE CAN TELL. Expert reading recommended
  before any public claim. Pending: blind reconstruction of M2.

