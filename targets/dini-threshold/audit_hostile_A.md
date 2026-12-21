Curated by Paata Ivanisvili

# Hostile audit A — target `dini-threshold` (N180)

Object audited: `targets/dini-threshold/constructor_A.md`, md5 80dc4590d85e83ff4c274a42dfb7fe25, 773 lines (hash re-checked
12:29 and 12:43 PT); code `code_A/`. Auditor: fresh, adversarial. Not opened: `blind_statements_A.md`, `blind_reconstruction_A.md`,
`code_blind_A/`. Own code: `code_audit_A/` (4 scripts with outputs).

**OVERALL VERDICT: VALID WITH FIXES.** I found no error in the mathematics. Theorem D, Corollary D′, Proposition Cm, Claim S,
Proposition WF and the supporting lemmas are correct as stated, and every step I re-derived closes. All fixes F1–F5 concern the
proposed sheet text of §11: one overclaim, imprecise quantifiers, and the credits. The credits need a real change. The Hölder half of
(N), and the Hölder half of the existing item (vii), is a routine consequence of a published multiplier theorem. For A ≥ 0 it is
essentially contained in a 1975 paper of Campanato that neither the report nor the sheet cites.

| Claim | Verdict | Note |
|---|---|---|
| F∞ (Mikhlin bounds, uniform in A) | VALID | §2.1 |
| K (K1), (K2), (K3) | VALID | identity (K2) and its dyadic limit re-derived; also checked on pencils |
| I (interior estimate, uniform in A) | VALID | operator order K(t−s)(I−P_0) kept throughout |
| P / Lemma S (L² Campanato iteration) | VALID | bookkeeping re-derived line by line |
| D (Theorem D, incl. local form §4.2(d)) | VALID | second route to the Lipschitz half: R1 |
| D′ (Hölder endpoint, 0<α<1) | VALID | mathematically correct; novelty: routine consequence of ABB, see §3 |
| Cm (commuting case) | VALID | |
| S (a), (b) | VALID | ranges of τ_n, velocity bound, rank-one D all checked |
| W0 (Lemma W, P_0 = 0) | VALID | C_W = 1/4 |
| WF (Lemma W fails for every γ) | VALID | needs dim H = ∞ (R3) |
| B6-cond | VALID as a conditional statement | vacuous for Lemma W as stated; restate per R2 |
| S′ | VALID as conditional | the missing input is immediate (R4) |
| Literature §9 | VALID WITH FIXES | D: new as far as I can tell; D′: known in substance (F3, F4) |
| Sheet text §11 | VALID WITH FIXES | F1, F2, F3, F5 |

## 1. Fixes (all minor; replacement text is exact)

**F1 (sheet item (N), wording).** (a) ω_R must be nondecreasing (as in report §0). Replace "with $\int_0^1\omega_R(r)\,dr/r<\infty$" by
"with a nondecreasing function $\omega_R$ such that $\int_0^1\omega_R(r)\,dr/r<\infty$". (b) The commuting sentence has no quantifier
for x. Replace "If $D\cG(x(t))$ commutes with $A$ for all $t$, every bounded weak solution is locally Lipschitz, and no modulus is
needed." by "If $x$ is a bounded weak solution for which $D\cG(x(t))$ commutes with $A$ for all $t$, then $x$ is locally Lipschitz;
here no modulus is needed."

**F2 ("Also open", overclaim).** Failure of a frozen bound uniformly over all couplings does not show that a proof "would have to use
the structure along the trajectory": a proof may avoid that bound altogether. Also, the bound is not "the method of (N)", which is a
Campanato iteration; it enters through the absorption argument of Proposition B6-cond. Replace the last sentence of that paragraph
("The frozen-coefficient square-function bound … along the trajectory.") by
"The frozen-coefficient square-function bound from which this would follow by an absorption argument fails, for every
$\gamma\in(0,1)$, for suitable non-commuting couplings of norm at most $\gamma$, so this route does not settle the question."
Optional addition (checked in the source): "For divergence-form elliptic equations a square-Dini modulus does not suffice for
Lipschitz solutions \cite{MM22}."

**F3 (novelty and credit paragraph).** Replace the whole paragraph by
```latex
\noindent\emph{Novelty and credit for (N).} We found no earlier statement of the Dini case of (N). \cite{NZ} has no citing works, and
\cite[Remark~1.4]{NZ} gives $C^1$ solutions only for $\cG\in C^2$. The method is standard: freezing of coefficients, an interior
estimate for the frozen problem, and an iteration over dyadic scales that turns a Dini modulus into $\int_0^r\omega(s)\,ds/s$, as for
elliptic equations with Dini-continuous coefficients \cite{DK17,Li17} and, in the $L^2$ form used here, as in the work of Campanato
\cite{Ca75} on $(Ax)'+B(t)x=f$ in Hilbert space with $A\ge0$ injective and $B$ coercive and H\"older continuous. The added ingredient is
an interior estimate for the frozen degenerate equation that is uniform in $A$ and needs no sign of $A$, obtained from the identity
$K'A=-K(I-P(t_0))$. The H\"older statements of (N) and (vii) are not new in substance. By a contraction argument on short time windows
they follow from the operator-valued Fourier multiplier theorem on $C^\alpha$ of \cite[Theorem~5.3]{ABB} (see \cite{Bu15} for degenerate
equations). For $A\ge0$ injective and $\alpha\ne\frac12$ they are contained, after a cut-off in time and one bootstrap step, in
\cite{Ca75}. This argument does not give the Dini case.
```

**F4 (existing credit paragraph for (vii); for the coordinator to decide, since that text is already verified).** Add after "The
methods are standard: …": "The H\"older statement also follows from the $C^\alpha$ multiplier theorem of \cite{ABB} by a contraction
argument on short time windows, and for $A\ge0$ injective and $\alpha\ne\frac12$ it is contained in substance in \cite{Ca75}." The
same remark applies to the novelty sentence for Theorem `thm:holder` in `paper/nonsmooth-decay/main.tex` (§1, Related work). It is a
matter of credit only; the theorem is unaffected.

**F5 (bibitems and consistency with the sheet).** Add
```latex
\bibitem{Ca75} S.~Campanato, \emph{Risultati di regolarit\`a locale e globale per soluzioni di equazioni differenziali del I ordine in spazi di Hilbert.~IV}, Ann.\ Mat.\ Pura Appl.\ (4) \textbf{107} (1975), 211--244.
\bibitem{MM22} V.~Maz'ya, R.~McOwen, \emph{Gilbarg--Serrin equation and Lipschitz regularity}, J.\ Differential Equations \textbf{312} (2022), 45--64; arXiv:2108.05764.
```
(MM22 only if the optional sentence of F2 is used). Label the item (viii), not (N), everywhere: in the item, the mechanism and "Also
open" paragraphs, and the texts of F1–F3 above. Recommended for consistency: in the "Our progress" line of the header, "but not with a $C^{1,\alpha}$ one: if $D\cG$ is
H\"older continuous on bounded sets" → "but not with one whose derivative is Dini continuous (in particular, not with a $C^{1,\alpha}$
one): if $D\cG$ is Dini continuous on bounded sets"; "yes if $D\cG$ is H\"older continuous (item (vii))" → "yes if $D\cG$ is Dini
continuous (item (viii))"; "(vii) shows that a H\"older condition on $D\cG$ restores" → "(vii) and (viii) show that a H\"older, or even
Dini, condition on $D\cG$ restores"; add `targets/dini-threshold/AUDIT.md` to the audit-record line.

## 2. Key steps, re-derived (attack list of report §10)

**(K2) and the dyadic limit.** With A on the right, $m\,(i\omega A+I-P_0)=I$ gives $i\omega mA=I-m(I-P_0)$; multiply by
$\varphi(2^{-j}\omega)$ and invert: $K_j'(t)A=2^j\check\varphi(2^jt)I-K_j(t)(I-P_0)$, with $\mathcal F^{-1}[i\omega m_j]=K_j'$. The telescoping
$\sum_{|j|\le J}\varphi(2^{-j}\omega)=\psi(2^{-J}\omega)-\psi(2^{J+1}\omega)$ gives
$2^J\check\psi(2^Jt)-2^{-J-1}\check\psi(2^{-J-1}t)$, which tends to 0 for $t\ne0$: the first term by Schwartz decay, the second because
$\check\psi$ is bounded. $\sum K_j$, $\sum K_j'$ converge in norm locally uniformly off 0, so the limit may be taken on both sides. The
bounds for $K_j,K_j'$ (two, resp. three, integrations by parts, m-derivatives up to order 3, N = 48(1−γ)^{-4}) are right. Second proof
in finite dimensions: off 0, $K(t)=\pm\sum_kR_ke^{s_kt}$ with $R_k=w_kz_k^*/(z_k^*Aw_k)$ and $z_k^*(s_kA+I-P_0)=0$, so
$K'A+K(I-P_0)=\pm\sum e^{s_kt}R_k(s_kA+I-P_0)=0$. Numerics (`check_kernel_pencil.py`): indefinite, singular, multi-scale A in random
bases, up to 13 modes, γ = 0.5, 0.9: relative residual ≤ 1.2e−15 (the pole representation of K agrees with direct inversion to
1.5e−7); $\sup|t|\|K\|\le1.36$ and $\sup t^2\|K'\|\le2.03$, with no growth in the number of scales. A = 0 gives K = 0 off 0, as it must.

**Lemma I.** Step 1: χv ∈ L², A(χv) ∈ H¹ and $(A\chi v)'+(I-P_0)\chi v=\chi'Av$ (bounded, compactly supported), so (FI) and (K3) give v = V for
|t| < 7/8. For |t| ≤ 3/4 the kernel arguments are ≥ 1/8, so $64C_1$ and $8C_0$ dominate two derivatives in t. (K2) is applied as
$K'(t-s)A\,v(s)=-K(t-s)(I-P_0)v(s)$; no commutation is used. Step 2: on U, Av = AV a.e. and AV ∈ C², so the weak derivative of Av is
AV′ = Az. The equation gives Az = −(I−P_0)V on U, both sides continuous; hence Az ∈ C¹ and z = V′ solves the homogeneous equation
classically. Step 3: Step 1 applied to z on U, then one integration by parts in s that moves the derivative from V−q to
$K(t-s)\chi_2'(s)$; signs and the order K(I−P_0) are correct, and constants drop only because z = (V−q)′. Step 4: with
$e=z_0/\|z_0\|$, $\mathrm{Re}\langle z_0t,e\rangle=\|z_0\|t$, and $\int_{-1/2}^{1/2}|\beta+bt|dt\ge|b|/4$ (convex and even in β). Scaling: A ↦ A/r, exponents r^{-3},
r^{-2} correct. Checked special cases: A = 0 (v = 0), A = aI with a → 0+ and a → ∞ (ratio bounded), kernel directions, P_0 = ±γI.
Numerics (`check_interior.py`) of the L² consequence, best constant for each (A, P_0) computed as a matrix norm (up to quadrature):
spectra $\pm2^{-n},\dots,\pm2^n$, n ≤ 10, plus a kernel direction; random, orthogonal, Hilbert (both orientations), shift and bipartite
couplings. The constant stays ≤ 2.3 for γ = 0.5 and ≤ 4.1 for γ = 0.9. The only coupling that grew with n, the forward shift, saturates (n ≤ 20: 4.22 at γ = 0.9, 5.51 at γ = 0.97).

**Lemma S / Proposition P.** v = y−w satisfies (Av)′+(I−P_0)v = 0 on W_r(t_0) and the hypotheses of Lemma I; the term
$(r/\rho)^{1/2}$ in the w-part gives κ^{-1/2}. κ ≤ 1/2 and $2C_I\kappa\le\kappa^\theta\le1/2$. S(r) ≤ ϖ(r) + (log 1/κ)^{-1}∫_0^rϖdσ/σ → 0 needs ϖ
nondecreasing and Dini; ρ_* depends on (γ, θ, ϖ, d) only. Summation: $\sum_{j\le J}\phi_j\le(4+\kappa^{1/2})M_0\le5M_0$, all sums finite before
absorption. The tail sum, the three integral comparisons (including the i = 0 and i = k terms), the passage to all ρ and to two points,
and Ω(2δ) ≤ 4Ω(δ) are correct.

**Theorem D, first pass and local form.** $\int_0^1\omega_R(L_0\sigma^{1/2})d\sigma/\sigma=2\int_0^{L_0}\omega_R(u)du/u$, so the Dini class is stable.
Second pass with ϖ_2(σ) = ω_R(Lσ) gives the stated modulus and the simplified form. Only the values ‖DG(x(t))−DG(x(s))‖, s, t ∈ J, enter,
so the local form (d) holds on any open J with J̄ ⊂ (0,∞) compact; this is what Claim S(a) uses on J = (1−η, 1+η).

**Claim S.** For t ∈ [1−2α_k, 1−α_k), 2^n(1−t) ∈ (2^{n−k}, 2^{n−k+1}], so τ_n ∈ [1,2) for n < k, τ_k ∈ [0,1), τ_n < 0 for n > k; with
|Z′| ≤ Je^{-1} on [1,2) this gives ‖x′‖² ≤ C_x²k. Only g_k is active, so ‖DG(x(t))‖ = Λ|ψ′(τ_k)|/‖x′(t)‖ (`lem:jet`, DG = D on the curve).
$\sum_{j\ge k}2^{-j}j^{1/2}\le2.7\cdot2^{-k}k^{1/2}$, so r_k = 4C_x2^{-k}k^{1/2} is safe. Divergence for p = 1, 2, monotonicity between the r_k and the
upper bound (`rem:C1`(b)) are correct. The numerics (`check_claimS.py`) are pre-asymptotic for k ≤ 40, as the paper notes (crossover near
N ≈ 2400γ_0^{-2}); all values lie within the proved bounds.

**Proposition WF.** Orientation: ζ = K(σ)^*u solves (Aζ)′ = −(I−P_0^*)ζ, Aζ(0+) = u, so $\hat\zeta=(i\omega A+I-Q)^{-1}u$ with Q = P_0^*. Energy identity
$\int\langle A\zeta,\zeta\rangle=2\int\sigma\mathrm{Re}\langle(I-Q)\zeta,\zeta\rangle\le2(1+\gamma)\int\sigma\|\zeta\|^2$. Schur limit: the block S = {k<n} has inverse norm
≤ (|τ|/ε − 2)^{-1} → 0, D_R → iτE_n, and the limit matrix has real part ≥ 1−γ. Cancellations: Q maps odd to even and kills even, so
Q_nn = 0, Q_FF² = 0, Q_nFQ_FF = Q_nFQ_Fn = 0, and the n-th limit coordinate is exactly ((I+T_+Q)u)_n/(1+iτ). ‖Q‖ ≤ γ: the symbol iπe^{-iθ/2} has
modulus π and coefficients 1/(k+1/2). Truncation: ⟨T_+Qu,v⟩ = (γ/πN)Σ(N−k)/(k+1/2) ≥ (γ/π)(log(2N+1)−1). `check_WF.py` (60 digits, N ≤ 4,
ε = 10^{-1}, 10^{-2}, 10^{-4}, γ = 0.5, 0.9): the computed ∫⟨Aζ,ζ⟩ agrees with ½‖(I+T_+Q)u‖² to 4 digits at ε = 10^{-4}. The energy inequality
holds, and the Lemma W quantity exceeds the claimed bound. For the transposed coupling the same u gives exactly 1/4, which confirms the
orientation.

**B6-cond.** (K3) extends to compactly supported L² by truncation (‖K‖ ≤ C_0/ρ at distance ρ). At a Lebesgue point w_near → 0 because
ϖ(0+) = 0. Minkowski with |σ| ≤ 2|σ+τ| gives √(2C_W). The absorption constant 4(C_W∫_0^{r_*}ϖ²dσ/σ)^{1/2} ≤ 1/2 is independent of p, and
finiteness of ‖F‖_p comes from `prop:Lp`.

**Cm.** Spectral projections of A commute with P(t); the energy ẽ_k^± is monotone and comparable to 2^{-k}‖y_k^±‖². Summing over the
orthogonal blocks and both signs gives the bound with constant 2/h.

## 3. Literature: does the Hölder endpoint follow from Arendt–Batty–Bu? Yes, by a routine argument (written out here)

ABB, Theorem 5.3 (text read): if M ∈ C²(ℝ∖0; L(X,Y)) with $\|M\|_{\mathcal M}=\sup\|M\|+\sup\|\omega M'\|+\sup\|\omega^2M''\|<\infty$, X, Y arbitrary Banach
spaces, then M is a Ċ^β-multiplier for 0<β<1, with $\|Lf\|_\beta\le c_\beta\|M\|_{\mathcal M}\|f\|_\beta$ (their proof). F∞ gives the hypothesis for the frozen
symbol m, uniformly in A.
1. For f ∈ L² ∩ C^β with compact support, T_mf − Lf has Fourier transform supported at 0 (their (5.1)), hence is a polynomial, and by
   growth a constant. So $[T_mf]_\beta\le C[f]_\beta$ and $\|T_mf\|_{L^2}\le(1-\gamma)^{-1}\|f\|_{L^2}$.
2. Let P = DG(x(·)) be C^β near t_0, χ a cut-off to W_h(t_0), χ_1 = 1 on supp χ with support in W_{2h}, v = χy. By (FI),
   v = T_m[χ′Ay] + T_m[Bv] with Bu = χ_1(P−P(t_0))u. On L² ∩ C^β with N(u) = [u]_β + h^{-1/2−β}‖u‖_{L²} one has N(Bu) ≤ C[P]_βh^βN(u), using
   sup_{W_{2h}}‖u‖ ≤ C(h^{-1/2}‖u‖_{L²}+h^β[u]_β). So for small h, T_mB is a contraction on this space and on L². Since Ay = −x+G(x),
   χ′Ay ∈ C^β. The L² solution is unique, so v ∈ C^β.
3. Start with β = α/2 (x ∈ H¹_loc ⊂ C^{1/2}, so P ∈ C^{α/2}): y ∈ C^{α/2}, x is Lipschitz, P ∈ C^α. Repeat with β = α: y ∈ C^α_loc.
   (α = 1: every exponent below 1.)
So Corollary D′ and the C¹/Hölder part of (vii) follow from (H), (C), (FI) and ABB. This does not give the Dini case: Ċ^ω-to-Ċ^ω bounds
lose a factor ∫ω/t.

**Campanato 1975 (not cited by the report).** The paper (text extracted from the published PDF, partly garbled) treats
A(t)u + (Ju)′ = f in a Hilbert space H, where J comes from a dense embedding H ⊂ Q, so J ≥ 0 is injective. A(t) is coercive and
α-Hölder, and f ∈ C^{0,α}, f(0) = 0. Theorems 3.II (0<α<½) and 7.I (½<α<1) give u ∈ C^{0,α}([0,T];H); the introduction says that α = ½
"remains open". The proof freezes A(t_0) and iterates L² mean oscillations over windows, using an energy inequality for the frozen
equation (his Theorem 2.I) in the role of Lemma I. With J = A, A(t) = I−P(t), u = χy, f = χ′Ay (first with exponent α/2, then, once x is Lipschitz, with
α) it gives the Hölder case for A ≥ 0 injective, α ≠ ½. In my judgement the same iteration with a Dini modulus gives Theorem D for such A as
a routine modification. So what is genuinely new in Theorem D is the case of indefinite A, where the energy inequality is not available
and Lemma I replaces it. D′ covers α = ½. I did not check whether
later papers settled α = ½ for J ≥ 0.

**Verdicts.** Theorem D: NEW AS FAR AS I CAN TELL (for A ≥ 0 a routine Dini version of Campanato's argument). D′: KNOWN IN SUBSTANCE,
not found stated. [NZ] has no citing works: 0 in an open citation index and 0 in the DOI registry, both queried today. The JFA 2024
paper of Sukhtayev and Zumbrun, which a web search suggested, does not mention Nazarov. Dini-mean-oscillation theory (Dong–Kim 2017,
Li 2017): elliptic only; not implied. Li's proof is a perturbation scheme over scales 4^{-k} with constant-coefficient correctors, not
literally a Campanato iteration, hence "iteration over dyadic scales" in F3. Square-Dini: known to fail for Lipschitz regularity in
divergence-form elliptic equations: Maz'ya–McOwen 2022, coefficients with modulus |log r|^{-γ} at the origin, ½<γ≤1, and a weak solution
not Lipschitz there (their Proposition 3 and example (52); read in the text). In the opposite direction, an unrefereed preprint dated
November 2026 shows that a square-Dini modulus of a prescribed forcing F suffices, and is essentially sharp, for u′ + A^su = F on the torus,
A = I−Δ, where all operators commute. For the present equation, B6 is OPEN AS FAR AS I CAN TELL. DOI-registry data for DK17, Li17, ABB, Bu15, McIntosh 1972 and Maz'ya–McOwen 2011 agree with
the report. One web summary attributed a Dini-type result to Acquistapace and Terreni; the paper's text has no Dini condition, so it is
not used.

## 4. Remarks (non-blocking)

- **R1 (second route to the Lipschitz half of Theorem D).** In Step 1 of B6-cond use the plain bound ‖K_ρ(σ)‖ ≤ 2C_0/|σ| (|σ| ≥ 2ρ)
  instead of Lemma W: $\|y(t_0)\|\le C_V(⨍_{W_r}\|y\|^2)^{1/2}+2C_0\int_{|\sigma|<r}\varpi(|\sigma|)|\sigma|^{-1}\|y(t_0-\sigma)\|d\sigma$ a.e. Step 2, with Young in L^p and
  finiteness from `prop:Lp`, then gives y ∈ L^∞_loc when ϖ is Dini. This needs no Campanato iteration and agrees with Theorem D.
- **R2.** B6-cond needs J̄ compact in (0,∞) (its proof uses |J| < ∞). Since Lemma W is false in general, state the hypothesis as: Lemma W
  holds with one constant for the given A and all P_0 = DG(x(t)), t ∈ J. The proof uses only this; it is item (i) of §6.3.
- **R3.** Proposition WF needs dim H = ∞, or Lemma W read uniformly over all Hilbert spaces.
- **R4 (S′).** The variable-amplitude chord bound is immediate: for n ≤ N(s) each mode is λ_n times the constant-amplitude mode, so
  ‖x(s)−x(t)‖ ≥ ΛJe^{-2}(t̃−s)S_{N(s)}^{1/2}. On [1−2α_k, ∞) only modes n ≥ k force, so g is Λm_1λ_k-Lipschitz there. So S′ can be upgraded to
  [proved] by writing out `lem:jet` with amplitudes; it is not needed for the sheet.
- **R5.** The one-line justification of the last inequality for Ω covers δ ≤ 1. For δ > 1 it still holds, because δ^{θ/2} ≥ 1.
- **R6.** In the sheet text, "of exact order (log 1/r)^{-1/2}" is about the G of (v) at the single point x(1); this is what is proved.

## 5. Reading record

Repository: `targets/ROLES.md`; `targets/dini-threshold/constructor_A.md`, `AUDIT.md`, `code_A/` (`lemmaW_bipartite.py`, `lemmaW_freq.py`,
`lemmaW_growth.py`, `weighted_kernel.py`, `weighted_kernel_hilbert.py`; the other two scripts not opened);
`problems/N180-*/problem.tex`; `paper/nonsmooth-decay/main.tex` (abstract, §§1–3, §§10–13, start of the bibliography);
`targets/nonsmooth-decay/constructor_B.md` (§§7–11, partly); directory listings. Third-party texts (not saved in the repository): ABB
2004 (§§1–2, 5–6), Campanato 1975 IV, Nazarov–Zumbrun (introduction), Li 2017 (proof), Maz'ya–McOwen 2022 (extracts), Acquistapace–Terreni
(search for "Dini" only), the 2026 square-Dini preprint (extracts), Sukhtayev–Zumbrun 2024 (search for "Nazarov"), abstracts of Bu 2015
and Dong–Kim 2017. Searches: 7 web searches (ABB; Bu 2015; works citing [NZ]; Sukhtayev–Zumbrun; Dini coefficients in abstract evolution
equations, two; square-Dini counterexamples), one open citation index, the DOI registry; a second citation index was rate-limited.

## 6. Progress log (PT)

- 12:15 start; report, sheet and paper read. 12:28 (K1)–(K2) numerics. 12:36 checkpoint. 12:37 Lemma I and WF numerics.
- 12:38–12:43 literature: ABB Theorem 5.3, Campanato 1975, square-Dini counterexamples, citation counts, bibliographic data.
- 12:41–12:44 Claim S numerics; outputs saved in `code_audit_A/`. 12:45 full file written. 12:47 figures and quotations re-checked
  against the outputs and sources; F2 tightened to what Proposition WF proves.
