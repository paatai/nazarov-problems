# N004 — Hostile audit (with literature-novelty duty)

Curated by Paata Ivanisvili

Role: hostile auditor. Audited version: `constructor_A.md` and `NOTE.md` as of 2026-12-07 09:51 UTC (files dated Dec 7 09:51).
Scratch code: `code_audit/`. Third-party sources were read in `/tmp` only (arXiv 1504.05759, 1507.05570, 1201.1455, 1412.2127).

Status of this file: IN PROGRESS (saved incrementally).

---

## 0. Fidelity of the statement (NOTE §1–§2)

- The quotation (NTV §10, item 1) and the p = 2 list (Theorems 0.1–0.3, `main.tex` l. 288–372) are copied correctly.
  The N005 list (`targets/five-conditions/NOTE.md` §2: (1.1), (1.2), (1.3), (T0-1), (T0-2)) matches (B1_2)–(B5_2):
  (B2_2) = N005 (1.2) = NTV Thm 0.2(3); (B3_2) = N005 (1.3) = NTV Thm 0.2(2); (B4_2), (B5_2) = (T0-1), (T0-2),
  using $|I|^{-1}\alpha_I=|p_Iq_I|$.
- (E_p) is the natural Sawyer-type L^p form of NTV's $M_v^{1/2}T_\sigma M_w^{1/2}$ (substitute $g=w^{1/2}f$ at p = 2;
  for general p it is $T_\sigma:L^p(u)\to L^p(v)$ with $w=u^{1-p'}$). Correct.
- (A1_p), (A2_p) are the literal Sawyer copies of Theorem 0.1 for $T_\sigma(\cdot w):L^p(w)\to L^p(v)$ and its adjoint. Correct.
- Square-function copy of the Carleson conditions (NOTE ambiguity 1). I agree with the choice, and add a reason the NOTE
  does not give: it is exactly what NTV's own derivation of (1.2), (1.3) (TeX l. 459–488: random signs, then $g=\chi_Jw$)
  produces at exponent p. The alternative $\ell^p$-Carleson copy is **not even necessary** for (E_p) on the side whose
  exponent is < 2. Example: one-weight case $w=v^{1-p'}$, $v$ a dyadic Riesz product $\prod_k(1+\epsilon_kr_k)$ with
  $\sum\epsilon_k^2<\infty=\sum\epsilon_k^{p'}$ (p > 2), small $\epsilon_k$: then $v\in A_p$, so (E_p) holds, but
  $\sum_{I\subseteq J}|\Delta_Iv|^{p'}w(I)\approx|J|\sum_k\epsilon_k^{p'}=\infty$. (Sketch; not needed for the verdict.)
  So the $\ell^p$ reading is not a list of necessary conditions, and the NOTE's reading is the sensible one.
- Minor: the user-facing task text says "T. Vuorinen"; the papers [Vu16], [Vu17] are by **E. (Emil) Vuorinen**. NOTE has it right.
- Minor inconsistency: NOTE ledger row M2 reads "(b_p) + $[w,v]_{p,p}<\infty$ ⇒ (LT_p)", constructor Cor. C.1 uses
  "(b_p) ⇒ (LT_p)". Given M1, the two are equivalent, so the reduction "Q_p ⟺ M1 ∧ M2" is correct with either; the
  ledger should use one form.

## 1. Cited results: exact statements checked

| Tool | Source checked | Verdict |
|---|---|---|
| (T1) Burkholder, $\|S^uf\|_{L^s(u)}\le(s^*-1)\|f\|_{L^s(u)}$ | Burkholder 1984 (differential subordination, Hilbert-space valued: take $g_n=(d_1,\dots,d_n)\in\ell^2$); the reduction to the dyadic filtration of $u\,dx$ on ℝ (atoms of length $2^N$, monotone convergence) is correct | OK |
| (T2) Khintchine | standard | OK |
| (T3) one-weight Stein | stated, **not used** anywhere in the proofs (only the two-weight form (T4a) is used) | harmless |
| (T4a) $[\sigma,w]_{s,s}\le\mathscr S\lesssim_s[\sigma,w]_{s,s}$ | [Vu17] Lemma `square&Stein` (TeX l. 380–394), Radon measures; the two-weight Stein form there is $\|(\sum_Q(\int_Qf_Q\,d\sigma/|Q|)^21_Q)^{1/2}\|_{L^q(w)}\le\mathscr S\|(\sum f_Q^21_Q)^{1/2}\|_{L^p(\sigma)}$, which is the constructor's form since $\int_Qf_Qd\sigma/|Q|=\langle\sigma\rangle_Q\langle f_Q\rangle^\sigma_Q$ | OK |
| (T4b) $[\sigma,w]_{s,s}\approx[w,\sigma]_{s',s'}$ | [Vu17] symmetry lemma (l. 350–368) | OK |
| (T4c) $[\sigma,w]_{s,s}\lesssim\|S(\cdot\sigma)\|_{L^s(\sigma)\to L^s(w)}$ | [Vu17] Theorem `two weight square` (l. 496–501: $\|S^\sigma_b\|\simeq\mathfrak S_{glob}\simeq\mathfrak S_{loc}+[\sigma,w]^b_{p,q}$) and its proof "global testing implies $\mathscr A^b$" (l. 552–578). In 1D, $|\delta_Q(f\sigma)|=\frac12|\Delta_Q(f\sigma)|1_Q$, so $S^\sigma_1(f)=S(f\sigma)$ | OK |
| (T5) bilinear embedding | [Tr12] Theorem `t-main` (l. 385–419): $\alpha_I\ge0$, Radon $\mu,\nu$, $C_2\le C_1\le C(p)C_2$, testing over $I\subset I_0$ | OK |
| (T6) Doob | standard; holds for the dyadic $u$-maximal operator on ℝ also when $u(\mathbb R_\pm)<\infty$ (increasing union of truncated maximal functions) | OK |
| (T7) LT, $1<s\le2$ | [LT] Theorem `t:SqPara-p<2` (l. 390–407), with $b_I=c_I1_I$ (constant on both children); constants $B\le A\le C(p)B$; general σ-finite atomic filtrations (covers dyadic + arbitrary Radon measures). Also [Cu] (Cascante–Ortega–Verbitsky), per [LT] Remark `r:Cu` | OK |
| [LT] §4 Rubio de Francia | Proposition `p:Pi-WtPi` (l. 770–779): $\|\Pi\|^q\le\|\widetilde\Pi\|\le4p(p-q)^{-1}\|\Pi\|^q$; with q = 2 this is $4r'$. [LT] l. 747 states explicitly that for $b_I$ constant on $I$, $\widetilde\Pi$ is a positive dyadic operator | OK |

Additional remark: for $b_I=\tfrac12\Delta_Iw\,1_I$ (constant on $I$), [LT] Theorem `t:SqPara-p>2` (l. 411–427) **directly**
gives Lemma 4.3's first bullet: its condition (TestAdjPi) with $\mu=w,\nu=v$ is literally (LT_p), and
$\max\{B,c(p)B_*^{1/2}\}\le A\le C(p)\max\{B,B_*^{1/2}\}$. The constructor's route (Lemma 4.2 + [Tr12]) is the easy
special case of [LT] and is correct.

(continued below)
