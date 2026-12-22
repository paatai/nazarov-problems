Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target beurling-malliavin-real-variable, problem N151)

Audited file: `constructor_A.md`, md5 4c347a17a64c7c11d5eeb56123bdc0cb. Work: 23:32 PT, 21 December 2026, to 00:03 PT, 22 December 2026. Read besides it: the sheet N151, [MNH] (§§0–1, 3.3–3.6), [MP] §§2 and 5, two papers of Koosis (1983), and, for the notion of a mainly increasing function, Baranov–Havin (2006). No `blind_*` file was opened before this report was finished.

## 0. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| (H1)–(H6) | **VALID** | every formula re-derived; (H6) also checked by FFT |
| Lemma 1 (compensation) | **VALID** | it even holds with equality; shorter proof in R1 below |
| Lemma 2 (covering) | **VALID** | |
| Theorem C (one-sided test), (a) and (b) for all pθ < 1 | **VALID** | tested on a measure with atoms up to 89 |
| Lemma 3, Lemma 4 (tree) | **VALID** | |
| Theorem B (explicit one-sided majorant) | **VALID** | every step of the construction implemented and tested |
| Theorem A (energy theorem, 1 ≤ p < ∞ and all ω_ε) | **VALID** | |
| Corollary D (Theorem BM1) | **VALID** | |
| Lemmas 5, 6, Theorem B′ and the second proof of Theorem A (duality) | **VALID** | not in the sense of the question, see Section 1 |
| Remark 2 in 4.5 (the "missing lemma" of the sheet) | **VALID** | |
| "This answers N151: yes" | **CORRECT** | by Sections 3 and 4 of the file |
| Novelty statement | **needs FIXES F1, F2** (credit) | existence of one-sided majorants for finite energy is known in potential-theoretic form |

**Overall: VALID WITH FIXES. All fixes concern credit and wording; none concerns the mathematics.** I found no gap.

## 1. Is it the question, and is the proof of the kind asked for?

*Statement.* [MNH, §3.4] (pp. 729–730 of the translation) states two theorems of Beurling and Malliavin under L(Ω) < ∞ and E(Ω/x) < ∞ only: for each p ∈ [1,∞) a nonzero f ∈ L^p_ω with spectrum of arbitrarily small width, and full admissibility of every ω_ε. Theorem A gives both, with one f for all p ≤ q and all ε. No regularity of Ω is used; Ω may be unbounded and discontinuous, and it need not vanish near 0 ([MNH] assume that without loss of generality). L²-functions with spectrum in [0,σ] that decay like |x|^{-M} are in all the classes in question. So this is exactly the statement asked for.

*Method.* [MNH, §§0.5–0.6] exclude: functions of a complex variable, harmonic and sub- or superharmonic functions, potential theory, conformal maps, the Dirichlet integral, extrema found by weak compactness, least superharmonic majorants; and they want f by an explicit formula. I went through Sections 3 and 4 of the file with this list.
- Used: the L² isometry of H, the algebra of functions with spectrum in [0,∞) (as in [MNH, §§1.8, 3.6]), Vitali's covering lemma, Lebesgue points, averages over dyadic intervals, a finite recursion on a finite tree, the Cauchy–Schwarz inequality.
- E(Ω/x) is the hypothesis. It is used only through Σ|J|^{-2}e_J² < ∞ (Lemma 3(i) and Step 1 of 4.2); there is no quadratic form in the unknown function and no minimization.
- Two places have a potential-theoretic flavour: the caps are truncated logarithms, and the measure of Lemma 4 is the equilibrium measure of a finite tree. Both are proved from nothing in a few lines and are finite computations. I do not count them as potential theory.
- The Poisson kernel occurs because ω_ε is defined by it. The proof of Lemma 1 integrates P_y over 0 < y < ε, that is, over a harmonic extension; this can be avoided (R1).

So Sections 3 and 4 are a real-variable proof in the sense of the source, in its pattern: a majorant with a controlled Hilbert transform, a test, the same formula for f. Section 5 is not: it uses the form ∫g|D|g and weak-* compactness. The file says so; the sheet must say it too.

## 2. Line-by-line check

**3.1.** (H1): the multiplier of |D| is 2π|ξ|; both formulas in (3.1) and the bound O(B/(1+x²)) are right. (H2): kernel identity, (3.2), the bound 4T, consequences (i)–(iv) (for (iv): 1+x² ≤ 2(1+n²)(1+(x−n)²)). (H3): the kernel identity behind (3.4), H[1/(t+i)] = −i/(x+i), c′ = 0 by reality. (H4): (3.5) from the spectrum argument; (hγ_K)′ = −2K/(x²+K²); the constant c_0. (H5): Step 1 power series in 𝓗, Step 2 bounded convergence with (3.4), Step 3: |F_n| ≤ |F|+2γ_1 and e^{F_n} ≤ e^F+(1+x²)^{-1}; both are correct, so the limits are legitimate. (H6): (Φ*m)′ = −πHm+(g_1+g_2)*m; ρ = −H(g_1+g_2) is continuous and bounded because ρ, ρ′ ∈ L²; decay from the formula for |x| ≥ 3; scaling of (3.6) correct. For the cut-off that I used, C_ρ ≈ 7.8.

**Lemma 1.** G = (1/2π)log(1+ε²/s²), (3.8), passage from C_c^∞ to g_τ (the bounds of (H1) are uniform in T), Fatou: correct. **Lemma 2.** With r_0 = e^{2−λ} the two integrals give 2+(λ−2); the radii are ≤ 1, so the 5r-covering lemma applies; Σμ(B_i)² ≤ (Σμ(B_i))². Correct.

**Theorem C.** The density of μ_0 is positive by the choice of K; Lemma 1 applies to u_0 with πσ and μ_0. (3.9) by (H3). Step 2: with t = x∓r the local part of −hs is (1/π)∫(s(x+r)−s(x−r))dr/r; n is nondecreasing, so s(x+r)−s(x−r) ≤ μ_0((x−r,x+r)) for all but countably many r, and it is ≤ π because s takes values in [−π/2,π/2). (3.10): with |s| ≤ π/2 the factor is ½; the splitting is right. Step 3: for ε ≤ 1 what remains is (1/π)∫_ε^1 π dr/r, for ε > 1 nothing; P_ε*γ_K ≥ γ_K−C; (2+|x|)² ≤ 8(x²+K²). Step 4: f = c_1 f̄e^{2πiσx} needs n integer valued and |f| > 0. Step 5: the bracket is θm for m ≤ π and smaller than θπ for m > π; the measure enters Lemma 2 with mass O(1+n²), and the decay exponent M+6 absorbs its square. All correct. The compensation is exact: where μ is concentrated, u exceeds P_ε*u by what is lost in h(s).

**Lemma 3.** Disjointness of the sets Q′×Q″ (smallest common cell). **Lemma 4.** Existence and uniqueness of m(s), both monotonicity statements, the mass identity, and Σμ(Q)² = Σμ(I)V(I): correct; the equality case of (4.1) is what makes the estimate work.

**Theorem B.** Step 1: xk(x)−yk(y) = x(k(x)−k(y))+(x−y)k(y), the constants 4, 5, 8. Step 2: w(I) ≤ 2w(Î) uses Ω ≥ 0; every heavy cell lies in a maximal one; Σe_c² ≤ e_J²; Ω = 0 a.e. off the heavy cells; |c| ≤ 2^{-6}|J| for |J| ≥ 2^N. Step 3: (4.4), (4.5) (constants 2^{-15/4}, 5·2^{3/2}), (4.6), (4.7) (12.25+0.5 ≤ 13), the inclusion of the heavy cells, (4.8) in both cases. Step 4: the tail of a convergent series gives n_a; V(I) ≤ ⟨Ω⟩_a+ΣΔ_Q; the triangle inequality in ℓ² gives μ(a) ≤ w(a); n = 0 is covered. Step 5: Φ ≥ (i+2)log 2 against i+1 cells; support at distance ≥ |J|/8; ∫F_J dP ≤ Cηs_J; the lower bound of (HF_a)′. Step 6: at most two near blocks (checked for x > 0, x < 0 and |x| < 2^N). Convergence in L¹(P) and L²_loc gives hΩ_1. Correct.

**Theorem A.** (ii): P_ε(x−t) ≤ 3P_ε(x−t′) for |t−t′| ≤ ε; A ≥ 3; the cells longer than ε are finitely many blocks away from infinity. (i): Cauchy–Schwarz with 2p, e_I ≤ 1/(2q), θ = 1/A, 2p/A ≤ 2q/(2q+1) < 1; the weights (1+|x|)^{±2} change at most by the factor 2 on a cell. On |x| < 2^N: k ∈ L² there, e_{I_0} < ∞, exponential integrability, f bounded. Correct.

**Corollary D.** 4L_0Ω(x) for the inner integral, 16 and 4 after symmetrization, the loss Ω−P_1*Ω ≤ (2L_0/π)log(2+|x|)+C. Correct.

**Section 5.** Commutator identity x|D|φ = |D|(xφ)−Hφ; ∫xφHφ = (∫φ)²/(2π); E(xφ) ≤ (R+t)² because φ ≥ 0 and |D|φ ≤ tP; the one-sided bound for Hφ; convergence of all integrals from ∫Ω/x² < ∞. Separation argument, sup over 𝓜 equal to ηt, g_φ(∞) = −∫φ ≤ 0. Lemma 6: |hκ_τ| ≤ C on [−T,T] by monotonicity and the two averages. 5.4: E(k^N) → 0. Correct.

*Degenerate cases.* Ω ≡ 0 gives Ω_1 ≡ 0. Ω unbounded at a point: allowed by finite energy, covered by the exponential integrability. For ω itself instead of ω_ε the statement for p = ∞ is false (singularities at a dense set of points), and nothing is claimed. The result is consistent with Proposition B of the sheet: only the lower bound for (hΩ_1)′ is asserted.

## 3. Required fixes (text only)

**F1 (credit, needed).** Section 7 must say precisely what is known about one-sided majorants. P. Koosis, *La plus petite majorante surharmonique et son rapport avec l'existence des fonctions entières de type exponentiel jouant le rôle de multiplicateurs*, Ann. Inst. Fourier 33 (1983), no. 1, 67–107, §2, Lemma 5: if the least superharmonic majorant of F(z) = (1/π)∫|Im z| w(t)|z−t|^{-2}dt − a|Im z| is finite, then its boundary function w_1 ≥ w has a Hilbert transform w̃_1 such that w̃_1+ax is increasing. That is condition (hu)′ ≥ −a. By the theorem of §5 there the majorant is finite for every a > 0 if w ≥ 0 is even and continuous, ∫w/x² < ∞ and w(x)/x has finite energy. In [MP, §5.2] the same condition comes from an extremal problem in the Dirichlet space, for general w_0. So the *existence* of one-sided majorants for finite energy is known in substance; Theorem B′ is a new proof of it. New are the explicit construction without potential theory (Theorem B) and the real-variable test. Koosis' necessary and sufficient condition (Ann. Sci. École Norm. Sup. (4) 16 (1983), no. 3, 375–407, §3) is related but different: it bounds (hω)′ from above off a short system of intervals, and its proof uses the Beurling–Malliavin theorem.

**F2 (credit).** Name the closest real-variable tests: [MNH, §1.11] (any upper bound C for (hΩ)′ is enough, but one is needed) and the theorem on mainly increasing functions (Havin–Mashreghi, Canad. J. Math. 55 (2003), 1264–1301; Baranov–Havin, Funct. Anal. Appl. 40 (2006), Theorem 1.4; [MNH, §3.5.4]), where the derivative may be large but must be level on average between consecutive zeros. They give |f| ≤ Cω. Theorem C has no such condition and gives |f| ≤ C_εe^{−P_ε*u} instead; for measures μ with atoms more is impossible with this f.

**F3 (wording).** "No analytic or harmonic function […] is used": add that the Poisson kernel is used as a convolution kernel, or use R1. Say on the sheet that the second proof (duality) is not of the kind asked for.

**F4 (wording).** Proposed sheet text: "Finite energy gives Σ|c|²/dist(c,0)² < ∞" should read "Finite energy and L(Ω) < ∞ give". The definitions of h, P, ω_ε and of (hu)′ ≥ −η must precede the statements. Use the text in Section 6.

## 4. Two additions (mine; optional, each needs a second look before it is used)

**R1 (Lemma 1 without harmonic extension, with equality).** Let 0 < κ < ε and g_κ(s) = (1/2π)log((s²+ε²)/(s²+κ²)). By (H4) (for all K > 0), |D|g_κ = (Hg_κ)′ = P_κ−P_ε. The function g_κ is smooth, positive, satisfies the bounds in (H1), and ∫g_κ = ε−κ. So (3.3) for φ = g_κ(x−·) reads P_κ*u(x)−P_ε*u(x) = ∫g_κ(x−t)dμ(t)−η(ε−κ). As κ ↓ 0, g_κ increases to G_ε(s) = (1/2π)log(1+ε²/s²), and P_κ*u(x) → u(x) at Lebesgue points. Hence, at every Lebesgue point of u,
  u(x) = P_ε*u(x) − ηε + ∫G_ε(x−t)dμ(t).
No mollifier, no integral over heights, no Fatou lemma.

**R2 (illustration).** For the spike train Ω = Σ2^j min(1, j^{-2}log_+(1/|x−2^j|)) of the first pass, which has no majorant with (hΩ_1)′ bounded above, a one-sided majorant of Ω−C can be written down at once: Ω_1 = Σ_{j≥j_0} 2^j j^{-2}Φ((x−2^j)/b_j), b_j = 2^j/(ηj²), with j_0 = j_0(η) so large that b_j ≥ 1 and b_j ≤ 2^{j−3} for j ≥ j_0. Indeed Φ(s/b) ≥ log(1/|s|) for |s| ≤ 1 ≤ b; (hΩ_1)′ = Σ2^j j^{-2}(πδ_{2^j}−ρ_{b_j}(x−2^j)) ≥ −Cη; and ∫Ω_1dP ≤ CΣ2^j j^{-2}b_j4^{-j} < ∞. The derivative has atoms of mass π2^j j^{-2} → ∞.

## 5. Numerical tests (`code_audit_A/`; evidence only)

- `capfun.py`: ρ of (H6); ∫ρ = π, decay, and (3.6) for m = 1_{[0,1]} against an FFT: difference < 3·10^{-3}.
- `check_majorant.py`: the whole construction of Theorem B on a normalized block (η = 1, 4096 leaves, exact recursion for Lemma 4), four kinds of Ω (log spikes, random dyadic noise, jumps, a train of cusps), three seeds. (4.4) ≤ 1.9 (bound 2.83); (4.7) ≤ 4.0; (4.8) ≤ 2.3 (bound 4); μ(a)/|β| ≤ 0.67 (bound 1); Ω_1 ≥ 1.5⟨Ω⟩_I where Ω > 0; (HF_J)′ ≥ −3.2η, while its maximum is between 7η and 24η.
- `check_test.py`: Theorem C for a train of ten uncapped logarithms, atoms of μ up to 89 at 2^{12}, πσ = 1.57. F ≤ −P_ε*u_0+πσε+log⁺(1/ε) holds for ε = 1, 0.1, 0.01, 0.001 even without the term C_3log(2+|x|); F+u_0 reaches 6.5, so |f| ≤ e^{−u_0} is false; the part of the spectrum outside the interval has relative energy 6·10^{-21}.
- `check_duality.py`: identities and inequalities of Lemma 5 for 60 random φ (E(xφ)/(R+t)² ≤ 0.31, C_1 ≈ 0.25), R1 in closed form (error 10^{-15}), Lemma 2 for random atomic measures.

## 6. Literature and novelty

*Searched* (21–22 December 2026): arXiv (all papers with "Beurling–Malliavin", admissible majorants, logarithmic integral and Hilbert transform; newest: arXiv:2611.35593 of November 2026, radial multipliers), web (real-variable proof, one-sided condition, duality, obstacle problem), the texts named above. Limani's lecture notes (arXiv:2604.24900, April 2026, Theorem 7.17) refer for the energy theorem to Koosis and to Havin–Jöricke. No real-variable proof of the energy theorem was found. The list of works that cite [MNH] could not be renewed tonight (service refused the request); the sweeps of December 2026 cover it.

*Verdict.* Theorem A as a statement: **known** (1962). A proof of it by the real-variable approach of [MNH]: **new as far as I can tell**. Theorem B: existence known in substance (F1), explicit construction new. Theorem C: known in substance in complex-analytic form (Koosis: discretization of the measure and evaluation at height 1; [MP, §5.1, Corollary] for exponents p < 1); the real-variable proof, the statement for all ε at once and part (b) for all pθ < 1 are new as far as I can tell. Technical novelty: moderate; the idea to give up the upper bound and to compensate it by Lemma 1 is the decisive one.

## 7. Wording that I accept on the sheet

Status line: *solved: yes. The energy theorem has a proof in the pattern of [MNH] by real-variable means only, for 1 ≤ p < ∞ and for all weights ω_ε (p = ∞).* The result of the first pass stays on the sheet after it.

```latex
\begin{quote}
\textbf{Answer: yes.} The theorem has a proof in the pattern of \cite{MNH}: an explicit majorant $\Omega_1$, a test for its Hilbert
transform, and the formula of \cite{MNH} for $f$. The derivative of $h\Omega_1$ is controlled from below only; by~(1) below, a bound from
above is impossible for some weights of finite energy.

Let $dP=dx/(\pi(1+x^2))$, $P_\varepsilon(s)=\varepsilon/(\pi(s^2+\varepsilon^2))$, so that $\omega_\varepsilon=e^{-P_\varepsilon*\Omega}$, and
$hF(x)=\frac1\pi\,\mathrm{p.v.}\int_\R F(t)\bigl(\frac1{x-t}+\frac t{1+t^2}\bigr)dt$ for $F\in L^1(P)$. For $u\in L^1(P)\cap L^2_{\rm loc}(\R)$ we
write $(hu)'\ge-\eta$ if $hu+\eta x$ is a.e.\ equal to a nondecreasing function; nothing is required from above.

\textbf{Theorem A.} Let $\Omega\ge0$ be measurable, $L(\Omega)<\infty$, $E(\Omega/x)<\infty$, and let $\sigma>0$, $1\le q<\infty$. There is a
nonzero $f\in L^2(\R)$ with spectrum in $[0,\sigma]$ such that $f\in L^p_\omega$ for all $p\in[1,q]$, and $|f|\le C_\varepsilon\omega_\varepsilon$
a.e.\ for every $\varepsilon>0$, with constants $C_\varepsilon<\infty$. In particular every $\omega_\varepsilon$ is fully admissible.

\textbf{Theorem B (one-sided majorant).} There is an absolute constant $C$ such that for $\Omega$ as in Theorem~A, all $\eta>0$ and all
$\kappa_j\in(0,1)$ there are $N$, a partition of $\{|x|\ge2^N\}$ into dyadic intervals $I$ and a continuous $\Omega_1\ge0$, given by an explicit
formula, with $\Omega_1\in L^1(P)$, $(h\Omega_1)'\ge-C\eta$, and, for $I\subset\{2^j\le|x|\le2^{j+1}\}$: $|I|\le\kappa_j$,
$\Omega_1\ge\langle\Omega\rangle_I$ on $I$ and $\frac1{|I|}\int_Ie^{\lambda(\Omega-\langle\Omega\rangle_I)}\le e^{\lambda^2\kappa_j^2/2}$ for all
real $\lambda$. Here $\langle\Omega\rangle_I$ is the mean value of $\Omega$ on $I$.

\textbf{Theorem C (one-sided test).} Let $0\le u\in L^1(P)\cap L^2_{\rm loc}(\R)$, $(hu)'\ge-\eta$ and $\sigma>\eta/\pi$. There is a nonzero
$f\in L^2(\R)$ with spectrum in $[0,\sigma]$ such that $|f|\le C_\varepsilon e^{-P_\varepsilon*u}$ a.e.\ for every $\varepsilon>0$, and
$\int|f|^pe^{p\theta u}dx<\infty$ for all $p\ge1$, $0\le\theta\le1$ with $p\theta<1$.
\end{quote}
\emph{Theorem~A from B and C.} Apply Theorem~C to $u=(2q+1)\Omega_1$ with small $\eta$ and $\kappa_j=\min(2^{-j-1},\frac1{2q})$. Since the intervals
$I$ shrink at infinity, $P_\varepsilon*\Omega\le3P_\varepsilon*\Omega_1+C'_\varepsilon\le P_\varepsilon*u+C'_\varepsilon$. For $p\le q$ the
Cauchy--Schwarz inequality on each $I$ bounds $\int_{|x|\ge2^N}|f|^p\omega^{-p}dx$ by a constant times the square root of
$\int|f|^{2p}e^{2pu/(2q+1)}(1+|x|)^2dx$, and $2p/(2q+1)<1$; the function $f$ of Theorem~C can be chosen so that this holds with any power of
$1+|x|$. On bounded intervals $f$ is bounded and $\omega^{-p}$ is integrable, because $\Omega$ has finite energy there.

\emph{Proof of Theorem~C in brief.} Let $\mu\ge0$ be the derivative of $hu+\eta x$. Let $u_0=u+A\log(x^2+K^2)$ with large $A,K$, let $\varphi$ be
the nondecreasing function $\pi\sigma x+hu_0$, $\mu_0$ its derivative, $n=\lfloor\varphi/\pi\rfloor$, $s=\varphi-\pi n-\frac\pi2$, and
$f=e^{F+ihF}$ with $F=-u_0-hs$, as in \cite{MNH}. Since $h(hs)=-s+{\rm const}$, $hF=\pi\sigma x-\pi n+{\rm const}$; so $f$ and
$\bar fe^{2\pi i\sigma x}=cf$ have spectrum in $[0,\infty)$, and the spectrum of $f$ is in $[0,\sigma]$. As $n$ is nondecreasing and
$|s|\le\frac\pi2$, $-hs(x)\le\frac1\pi\int_0^1\min\{\pi,\mu_0((x-r,x+r))\}\frac{dr}r+C\log(2+|x|)$. This may be large, but
\[
u_0(x)\ \ge\ P_\varepsilon*u_0(x)-\pi\sigma\varepsilon+\frac1\pi\int_0^\varepsilon\mu_0((x-r,x+r))\frac{dr}r\qquad\text{for a.e.\ }x ,
\]
so the two integrals cancel up to $\log^+\frac1\varepsilon$, and $F\le-P_\varepsilon*u+C_\varepsilon$ if $A$ is large. For the second claim the
same comparison leaves $\int e^{p\theta g}$ with $g(x)=\int_0^1\min\{1,\frac1\pi\mu((x-r,x+r))\}\frac{dr}r$, and Vitali's covering lemma gives
$|\{x\in[n,n+1]:g>\lambda\}|\le Ce^{-\lambda}\mu([n-1,n+2])^2$, where $\mu([n-1,n+2])=O(1+n^2)$.

\emph{Proof of Theorem~B in brief.} For a dyadic interval $Q$ let $\Delta_Q$ be half the difference of the mean values of $\Omega$ over its halves and
$e_I^2=\sum_{Q\subseteq I}\Delta_Q^2$. In $J=\{2^j\le|x|<2^{j+1}\}\cap\R_\pm$ call $I$ heavy if $\langle\Omega\rangle_I+e_I\ge\eta|I|$; off the heavy
intervals $\Omega=0$ a.e. Finite energy and $L(\Omega)<\infty$ give $\sum_J|J|^{-2}\sum_c|c|^2<\infty$, $c$ running over the maximal heavy intervals
of $J$. The lengths are regularized: with $\ell(x)=\max_c|c|(1+|x-x_c|/|c|)^{-3/2}$, $J$ is divided into the maximal dyadic intervals $a$ with
$|a|\le4\inf_a\ell$; then $\sum_a|a|^2/(|a|^2+(x-x_a)^2)\le C$ for all $x$, each $c$ lies in one $a$, and $\langle\Omega\rangle_a+e_a\le4\eta|a|$ for
these $a$. On such an $a$ a finite recursion over its dyadic subintervals gives a measure $\mu_a\ge0$ with
$\sum_{I\subseteq Q\subseteq a}\mu_a(Q)\ge\langle\Omega\rangle_I$ for every small $I$, with equality if $\mu_a(I)>0$; by the Cauchy--Schwarz
inequality its mass is at most $\langle\Omega\rangle_a+e_a$. Put
$\Omega_1(x)=\frac1{\log2}\sum_a\int\Phi\bigl(\frac{x-t}{|a|}\bigr)d\mu_a(t)$, where $\Phi(x)=\log\frac4{|x|}$ for $|x|\le1$, cut off smoothly to $0$ at
$|x|=2$. As $\Phi(\frac{x-t}{|a|})/\log2$ exceeds the number of the intervals $Q\subseteq a$ that contain $x$ and $t$, $\Omega_1\ge\langle\Omega\rangle_I$ on
$I$. The Hilbert transform of $\Phi(\cdot/r)$ jumps by $\pi$ at $0$ and otherwise has a derivative $\ge-Cr/(r^2+x^2)$; summation gives
$(h\Omega_1)'\ge-C\eta$.

A second proof of the existence of a one-sided majorant $\Omega_1\ge\Omega$ is by duality and one application of the Cauchy--Schwarz inequality; it is shorter,
but it uses the energy form and weak compactness, so it is not of the kind asked for. For Lipschitz $\Omega$ with $L(\Omega)<\infty$ the energy is
finite (away from $0$), so Theorem~BM1 follows as well. The ``missing lemma'' of the first pass is a by-product.

\emph{Credit.} The theorem is due to Beurling and Malliavin \cite{BM1}; the pattern of the proof, the formula for $f$ and the maximal essential
intervals are from \cite{MNH} (Nazarov) and \cite{Va24}. One-sided majorants are known in potential-theoretic form: the boundary values of the least
superharmonic majorant in Koosis \cite[\S2, Lemma~5 and \S5]{KooF} satisfy $(hu)'\ge-\eta$, for even continuous weights of finite energy, and
Makarov and Poltoratski \cite[\S5.1--5.2]{MP}, after de Branges, obtain them from an extremal problem in the Dirichlet space, with a complex-analytic
test for exponents $p<1$. The explicit majorant, the real-variable test and with them a real-variable proof of the energy theorem are new as far as we
can tell.
```

New bibliography entries:

```latex
\bibitem{KooF} P.~Koosis, \emph{La plus petite majorante surharmonique et son rapport avec l'existence des fonctions enti\`eres de type exponentiel
jouant le r\^ole de multiplicateurs}, Ann.\ Inst.\ Fourier \textbf{33} (1983), no.~1, 67--107; DOI 10.5802/aif.905.
\bibitem{MP} N.~Makarov, A.~Poltoratski, \emph{Beurling--Malliavin theory for Toeplitz kernels}, Invent.\ Math.\ \textbf{180} (2010), no.~3,
443--480; DOI 10.1007/s00222-010-0234-2; arXiv:math/0702497.
```

On the sheet the paragraph "Still open … The missing lemma is …" of the first pass must go (the lemma is proved), and the sentence "hence the two-step method cannot prove the energy theorem" must be restricted: it is the two-step method *with an upper bound for (hΩ_1)′* that cannot.
