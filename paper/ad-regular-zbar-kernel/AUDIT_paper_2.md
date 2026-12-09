# Paper audit 2: N053, "Singular integrals with kernel z̄/z² on self-similar sets"

- Auditor: PAPER AUDITOR 2. Independent of auditor 1; I did not read auditor 1's report.
- Files audited: `main.tex` (md5 b8aa2cebde7c68624e15e389c96f51b5) and `main.pdf` (md5 4447563bda88ceac88e30065b3103cf6), at commit 36780a8d. Both md5s were re-checked at the end; nothing was edited.
- Read: `targets/ROLES.md`, `STATUS.md`, `targets/ad-regular-zbar-kernel/{AUDIT.md, constructor_B.md, audit_hostile_B.md, blind_reconstruction_B2.md, NOTE.md §§1–3}`, `data/src/P094/`.
- Sources checked on the web: arXiv versions of CM14 (1012.2281) and CU15 (1309.6242), the published JM21, and the Hurewicz–Wallman and Mattila theorem numbers. Nothing was saved in the repository.
- Scratch work: `code_audit2/`.

## Verdict: **PASS WITH FIXES**

The mathematics of Theorems A and B and of Propositions C and D is correct as written, with one exception. The proof of Lemma 2.12 rests on a false inclusion, and the constant in that lemma must be doubled (fix F1). The lemma is only ever used through the finiteness of this constant, so no result is affected.

The other required fixes concern presentation and credit:
- Two numerical statements are asserted as facts (F2).
- The principal-value clause of Theorem A is not new, and open problem 3 in §11 is not open. Both follow from Huovinen's theorem, which the paper itself quotes in §1.1, together with Mattila 1982 and a short zero–one law (F3c, F3d).
- The descriptions of Chousionis–Urbański and of Jaye–Merchán are inaccurate (F3a, F3b).
- The verification paragraph overstates what the first stage of the blind reconstruction proved (F4).

The remaining checks were clean:
- All scripts rerun byte-identically.
- The fresh build is clean, at 17 pages.
- Authorship and the acknowledgment are exactly as mandated.

## Required fixes

Each fix gives the location in `main.tex`, the old text and the new text.

### F1. Lemma 2.12 (`lem:ball`): the proof's inclusion is false; double the constant

**Error.** The proof claims that 𝒜 = {y ∈ E : a ≤ |p−y| < b} is contained in E_v∖E_{v′}. But E_{v′} has diameter r_{v′}D, which is larger than a = r_{v′}δ₁, so 𝒜 can meet E_{v′}.

**Counterexample.**
- Take the four-corner set with ratio 1/4, where δ₁ = 1. Let v = ∅, v′ = 1 and p = 1+i (the fixed point of S₁). Then a = 1/4 and b = 1.
- The cylinder E₁₂ ⊂ E₁ lies in [0.5, 0.625]×[0.875, 1], at distance between 0.375 and 0.515 from p. So E₁₂ ⊂ 𝒜, yet E₁₂ is not in E∖E₁. Its mass is 1/16.
- `code_audit2/lemma_ball_check.py` (output in `lemma_ball_check.txt`) checks this.

The missing piece 𝒜 ∩ E_{v′} contributes at most (c₀/a)·r_{v′} = c₀/δ₁. So the correct bound is 2T*_k1(p) + 2c₀/δ₁. (The blind reconstruction B2 has 4c₀/δ₁.)

- **F1a.** Lemma 2.12 statement (line 254).
  - Old: `\Bigl|\int_{E_v\setminus E_{v'}}k(p-y)\dd\mu(y)\Bigr|\le 2T^*_k1(p)+c_0/\delta_1 .`
  - New: `\Bigl|\int_{E_v\setminus E_{v'}}k(p-y)\dd\mu(y)\Bigr|\le 2T^*_k1(p)+2c_0/\delta_1 .`
- **F1b.** Proof of Lemma 2.12 (line 259).
  - Old: `So $\mathcal A=\{y\in E:a\le|p-y|<b\}$ is contained in $E_v\setminus E_{v'}$, and $(E_v\setminus E_{v'})\setminus\mathcal A\subset E_v\cap\{|p-y|\ge b\}$, where $|k(p-y)|\le c_0/b$ and the mass is at most $r_v$.`
  - New: `So $\mathcal A=\{y\in E:a\le|p-y|<b\}$ is contained in $E_v$, and $E_v\setminus E_{v'}\subset\{y:|p-y|\ge a\}$. Hence $(E_v\setminus E_{v'})\setminus\mathcal A\subset E_v\cap\{|p-y|\ge b\}$, where $|k(p-y)|\le c_0/b$ and the mass is at most $r_v$, and $\mathcal A\setminus(E_v\setminus E_{v'})\subset E_{v'}\cap\{|p-y|\ge a\}$, where $|k(p-y)|\le c_0/a$ and the mass is at most $r_{v'}$. So the integrals of $k(p-\cdot)$ over $E_v\setminus E_{v'}$ and over $\mathcal A$ differ by at most $2c_0/\delta_1$.`
  - The first sentence ("Let $a=\dots$ … lie in $E_v$.") and the last sentence ("Finally …") stay as they are.
- **F1c.** Lemma 3.1, "Conclusion" (line 289).
  - Old: `$T^*_k1>(M-c_0/\delta_1)/2$ on $\bigcup_vE_{vw^{n'}}$`
  - New: `$T^*_k1>(M-2c_0/\delta_1)/2$ on $\bigcup_vE_{vw^{n'}}$`
- **F1d.** Remark 6.4 (line 513).
  - Old: `$T^*_k1>(M-c_0/\delta_1)/2$ on $\bigcup_vE_{vt_{L_v}w^{n'}}$`
  - New: `$T^*_k1>(M-2c_0/\delta_1)/2$ on $\bigcup_vE_{vt_{L_v}w^{n'}}$`

Lemma 7.2 (line 532) needs no change. Lemma 2.12 requires only the size bound, and |K(ζ)| = 1/|ζ|, so the corrected lemma with c₀ = 1 gives 2/δ₁ ≤ 3/δ₁. Suggestion S8 below covers this.

### F2. Label the numerical claims

The bounds in §10 exclude rounding. Exact vanishing at some r₀ would also need a certified sign change plus continuity, which the paper does not give. So these two statements are numerical and must say so.

- **F2a.** §1.3, after Theorem B (line 116).
  - Old: `The witness of Theorem~\ref{thm:A} need not be a single letter: in the example of Section~\ref{sec:numerics} all first-level integrals vanish.`
  - New: `The witness of Theorem~\ref{thm:A} need not be a single letter: in the example $H_7(r_0^*)$ of Section~\ref{sec:numerics} all first-level integrals vanish within the error bounds of Table~\ref{tab:cm} (a numerical statement; the bounds do not include rounding).`
- **F2b.** Remark after Proposition C (line 619).
  - Old: `The opening $\pi/3$ cannot be replaced by $2\pi/3$: the convex hull of the set $H_7(r_0^*)$ of Section~\ref{sec:numerics} is a regular hexagon, whose vertices are fixed points of homotheties of the system, and all first-level integrals of $K$ vanish there (within the error bounds of Table~\ref{tab:cm}). The condition is not necessary either: on the four-corner set of the same section (angles $\pi/2$) the first-level integrals of $K$ do not vanish.`
  - New: `The computations of Section~\ref{sec:numerics}, which are numerical (their error bounds do not include rounding), indicate that the opening $\pi/3$ cannot be replaced by $2\pi/3$: the convex hull of the set $H_7(r_0^*)$ is a regular hexagon, whose vertices are fixed points of homotheties of the system, and all first-level integrals of $K$ vanish there within the error bounds of Table~\ref{tab:cm}. They also indicate that the condition is not necessary: on the four-corner set (angles $\pi/2$) the first-level integrals of $K$ do not vanish (Table~\ref{tab:cm}).`

### F3. Credit and scope

**Background for F3c and F3d.**

*Positive measure.* The paper itself quotes Jaye–Nazarov (§1.1, line 74): by Huovinen's thesis [Huo97], for K = z̄/z², if lim inf μ(B(z,r))/r ∈ (0,∞) μ-a.e., then a.e. existence of the principal values of T_μ1 implies that μ is rectifiable. The source, `data/src/P094/ThreerotationsJulyPV.tex` line 130, confirms that this is said of z̄/z². Line 97 of the paper already draws the positive-measure consequence for a hypothetical example. Independently, [JM21, Theorem 1.1] (published in Adv. Math. 400 (2022), 108297) proves the same for z^k/|z|^{k+1} with k odd under positive finite *upper* density; k = 3 gives K̄. Now take μ = H¹|_E for one of the paper's sets. It is AD-regular and, by [Mat82], not rectifiable. Hence the principal values of T_K1 fail on a set N of positive measure, for every G. (Principal values for K and for K̄ are complex conjugates of each other, since μ is real.)

*Zero–one law.* Let x ∈ E_j and ε < δ₁. Then

T_{K,ε}1(x) = F^K_j(x) + ε_{L_j}(T_{K,ε/r_j}1(S_j⁻¹x)),

by the same change of variables as (KF). Here F^K_j(x) is finite and ε_{L_j} is a bijective ℝ-linear isometry. So x ∈ N exactly when σx = S_{x₁}⁻¹x ∈ N, that is, σ⁻¹N = N in the coding of §2.1. Since the Bernoulli shift is ergodic and μ(N) > 0, μ(N) = 1.

*Consequences.* The principal values of T_K1 fail μ-a.e. for every G, including infinite G. The principal-value clause of Theorem A therefore follows from known results; what is new in Theorem A is the L² unboundedness and T*_K1 = ∞ a.e. The core results are unaffected: failure of principal values does not imply unboundedness, as the Jaye–Nazarov measure itself shows.

**Chousionis–Urbański.** [CU15] does more than §1.2 says:
- Theorem 3.3: on rotation-free *separated* (SSC) sets, every non-zero real-analytic real homogeneous kernel has symbolic principal values that diverge a.e.
- Theorem 3.5: on the same sets, the maximal operator is unbounded on L^∞.
- Theorem 3.6: if the pieces are at distance at least their diameters, the actual principal values fail a.e. This applies to Re K and Im K, hence to K, on, for example, the four-corner set.
- Theorem 4.1: the criterion holds under the OSC for rotation-free systems.

So "Neither result decides a given kernel on a class of sets" is false, except as a statement about L²-boundedness.

- **F3a.** §1.2 (line 99).
  - Old: `Chousionis and Urba\'nski \cite{CU15} showed that for a fixed rotation-free separated set, the kernels for which the criterion applies are open and dense, and that symbolic principal values diverge almost everywhere. Neither result decides a given kernel on a class of sets.`
  - New: `Chousionis and Urba\'nski \cite{CU15} extended the criterion to rotation-free systems with the open set condition \cite[Theorem~4.1]{CU15} and showed that for a fixed rotation-free separated set the kernels for which it applies are open and dense \cite[Corollary~5.2]{CU15}. For every non-zero real kernel $\Omega(z/|z|)/|z|$ with $\Omega$ real-analytic, on a rotation-free separated set, they proved that symbolic principal values diverge almost everywhere and that the maximal operator is unbounded on $L^\infty$ \cite[Theorems~3.3 and 3.5]{CU15}, and that the principal values themselves fail to exist almost everywhere if the pieces are at distance at least their diameters \cite[Theorem~3.6]{CU15}. None of these results decides the $L^2$-boundedness of a given kernel on a class of sets.`
- **F3b.** §1.2 (line 99).
  - Old: `Jaye and Merch\'an \cite{JM21} studied the kernels $z^n/|z|^{n+1}$ ($n=3$ gives $\bar K$) and proved rectifiability under hypotheses that self-similar sets do not satisfy.`
  - New: `Jaye and Merch\'an \cite[Theorem~1.1]{JM21} proved that for odd $n$ ($n=3$ gives $\bar K$), if the principal values of the operator with kernel $z^n/|z|^{n+1}$ exist almost everywhere with respect to a finite measure of positive and finite upper density, then the measure is rectifiable; under positive lower density this is due to Huovinen \cite{Huo97}. Their criterion for $L^2$-bounded operators \cite[Theorem~1.5]{JM21} also assumes vanishing transportation coefficients.`
  - Also update the bibliography (line 732). Old: `preprint (2021), arXiv:2103.01155.` New: `Adv. Math. \textbf{400} (2022), Paper No.~108297; arXiv:2103.01155.`
- **F3c.** §1.5, novelty (line 134).
  - Old: `Theorem~\ref{thm:A} in this generality (for particular rotation-free gaskets it follows from \cite[Remark~2.5]{CM14}, since $T_K$ and $T_{\bar K}$ are bounded together);`
  - New: `Theorem~\ref{thm:A} in this generality (for particular rotation-free gaskets it follows from \cite[Remark~2.5]{CM14}, since $T_K$ and $T_{\bar K}$ are bounded together), except for its statement on principal values, which follows for every $G$ from Huovinen's theorem quoted in Section~\ref{sec:intro} (see also \cite[Theorem~1.1]{JM21}), \cite{Mat82} and a zero-one law (Section~\ref{sec:open});`
- **F3d.** §11, item 3 (line 699).
  - Old: `\item \emph{Principal values for infinite groups.} For infinite $G$, Theorem~\ref{thm:A} gives unboundedness but not the failure of principal values almost everywhere.`
  - New: `\item \emph{The maximal operator for infinite groups.} For infinite $G$, Theorem~\ref{thm:A} gives unboundedness but not $T^*_K1=\infty$ almost everywhere. The principal values of $T_K1$ fail to exist almost everywhere for every $G$. Since $\mu$ is AD-regular and, by \cite{Mat82}, not rectifiable, Huovinen's theorem quoted in Section~\ref{sec:intro} (see also \cite[Theorem~1.1]{JM21}) shows that they fail on a set $N$ with $\mu(N)>0$. For $x\in E_j$ and $\eps<\delta_1$ one has $T_{K,\eps}1(x)=F^K_j(x)+\eps_{L_j}\bigl(T_{K,\eps/r_j}1(S_j^{-1}x)\bigr)$, so $\sigma^{-1}N=N$ in the coding of Section~\ref{subsec:notation}, and $\mu(N)=1$ by ergodicity of $\sigma$ with respect to $\PP$.`

### F4. Verification paragraph (line 136): the blind reconstruction's first stage

According to the record (`targets/.../AUDIT.md`, lines 22–31), the first (level-1) stage, working from the formulations alone, proved three things:
- S1, which is Proposition C;
- S5, which is Proposition D;
- S2, which is Theorem A for finite G, but only for hull angle ≤ π/3 and, computer-assisted, for the four-corner and hexagonal sets.

Theorems A and B in general were proved only at the second stage, from the lemma statements. The current sentence says the reconstruction "proved the statements from their formulations", which reads as if it proved all of them.

- Old: `an independent blind reconstruction, which proved the statements from their formulations and, at a second stage, from the statements of the key lemmas, without access to the proofs.`
- New: `an independent blind reconstruction without access to the proofs, which from the formulations alone proved Propositions~\ref{prop:C} and \ref{prop:D} and special cases of Theorem~\ref{thm:A}, and at a second stage, given the statements of the key lemmas, proved all the results.`

## Focus 1: my own check of the key steps

All of these were checked line by line against `main.tex`. Unless noted, the constants were re-derived.

**Twist-free fixed-point integrals vanish under boundedness (Lemma 3.1, with rotations and reflections).**
- Let w ∈ W_k, so ε_w = id. Since S_{w^i}x_w = x_w, (KF) gives ∫_{E_{w^i}∖E_{w^{i+1}}} k(x_w−y) dμ = ε_w^i Φ_k(w) = Φ_k(w). Hence Ψ_{w^n}(x_w) = nΦ_k(w).
- By Lemma 2.8(c), |Ψ_{w^n}| ≥ n|Φ_k(w)| − C_osc on E_{w^n}, with C_osc = 20Ac₀D/δ₁ (re-derived: 4 + 16).
- Transport: for p ∈ E_{vw^n}, ∫_{E_v∖E_{vw^n}} k(p−y) dμ = ε_vΨ_{w^n}(S_v⁻¹p), and ε_v is an isometry, so the modulus survives any rotation or reflection in L_v. This is the only place the linear parts enter, and it is why w must be twist-free: for w ∉ W_k the sum Σε_w^iΦ need not grow.
- By Lemma 2.12 as corrected in F1, T*_k1 > (M − 2c₀/δ₁)/2 on ⋃_v E_{vw^{n′}}, a set of full measure by the block lemma (independent blocks under ℙ).
- Cotlar's inequality (Lemma 2.13, via NTV98 and Tolsa's book, vector-valued) gives the contrapositive: boundedness implies Φ_k(w) = 0 for all w ∈ W_k.
- For K, W_K = {L_w a rotation by a cube root of unity} ⊃ W_id. For kernels in the span, only homothety words are used (vector kernel (k∘g)_{g∈G} with permutation twists, W_𝐤 = W_id).

**The two cone fields differ by a constant on E (Lemma 6.2 and (fieldE)).**
- For homothety words, ν_J|_{Y_{−l}} = r_J^{−l}(S_J^{−l})_*μ_J and k(r_J^{−l}ζ) = r_J^l k(ζ). So the exterior field on E is G̃_J(q) = Σ_{l≥1}[F_J(S_J^l q) − Φ(J)]. This converges uniformly because F_J is Lipschitz on N_J and S_J^l q → v_J geometrically.
- Lemma 6.2(a): with w_n = uJ^n and q_n = x_{w_n}, (KF) and (KFp) give 0 = Φ(w_n) = Ψ_u(q_n) + Σ_{i=1}^n F_J(S_J^i q_n). Subtracting Φ(J) = 0 and passing to the limit (Lemma 2.8(b) controls the sum uniformly in n) gives G_J(S_u v_J) = −Ψ_u(S_u v_J).
- Lemma 6.2(b): apply (a) to u = aJ′^n, let n → ∞, and compare with (a) for J′. This gives (G_J − G_{J′})(S_a v_{J′}) = −G_{J′}(v_J) for all a ∈ W_id.
- Density of {S_a v_{J′}} for finite G (Lemma 6.1, L_b of finite order) gives the constant on E. Correct.

**Absolute convergence and bianalyticity (Lemmas 4.1 and 4.2).**
- Far part: on a compact Q off 𝒞^ext_J and for |y − v_J| ≥ 2ρ_Q, |k(z−y) − k(v_J−y)| ≤ 4c₀ρ_Q|y−v_J|⁻². This is integrable since ν_J(B(v_J,R)) ≲ R (Lemma 4.1(c), self-similar growth).
- Near part: on the remaining finite-mass ball the integrand is bounded by c₀/d_Q + c₀/η_J.
- So the integral converges locally uniformly, and differentiation under the integral sign gives G̃ = 𝒜 + z̄ℬ with 𝒜, ℬ holomorphic for k = K. For k in the span, each of K, K̄, C, C̄ is (anti)holomorphic times a polynomial in z̄ or z of degree at most 1.
- The paper's 16ρ_Q in Lemma 4.2 is valid; 6ρ_Q would suffice.
- G̃ is locally integrable across 𝒞^ext because ν_J is locally finite with linear growth and |k| ≤ c₀/|ζ|.

**The distributional identity forces equal cone measures (Lemmas 5.1–5.5, Proposition 5.7).**
- Lemma 5.3: with g = z̄/z, ∂_z g = −K and ∂_z̄ g = 1/z hold in 𝒟′ (the boundary terms are O(ε)). So ∂_z̄²K = −∂_z∂_z̄(1/z) = −π∂_zδ₀.
- With 𝒫 = ∂_z²∂_z̄², this gives 𝒫k = Q_k(∂)δ₀, where Q_k = π(−a∂_z³ + b∂_z²∂_z̄ − c∂_z̄³ + d∂_z∂_z̄²). Q_k ≠ 0 for k ≠ 0, since the four monomials are distinct.
- Lemma 5.4: Fubini (absolute integrability, Lemma 4.2(d)) and ∫𝒫φ = 0, which kills the renormalising term, give 𝒫G̃_J = Q_k(∂)ν_J^ext. The degree-3 sign is right: ⟨Q_kδ₀, φ(·+y)⟩ = −Q_kφ(y).
- Suppose G̃_J − G̃_{J′} = c on E. Then G̃_J − G̃_{J′} − c is real-analytic on U = ℂ∖X, with X = 𝒞^ext_J ∪ 𝒞^ext_{J′}, and it vanishes on E.
- Lemma 5.1: at x ∈ E, let P_{k₀} be the lowest non-zero Taylor term. Blowing up along x|n gives P_{k₀}(L(y − x_*)) = 0 on E, so E would lie in finitely many lines, which is impossible. Hence the difference vanishes near E.
- Lemma 5.2: U is connected. X is a countable union of compact 0-dimensional sets (clopen bases, Lemma 2.4(e)). By the sum theorem [HW41, Thm II 2], dim X = 0, and the plane is not separated by a 0-dimensional set [HW41, Ch. IV]. Both citations are verified; see Focus 3.
- Therefore the difference vanishes a.e., and 0 = 𝒫c = Q_k(∂)λ with λ = ν_J^ext − ν_{J′}^ext supported in X. X contains no segment (Baire's theorem on I ∩ Y_m), hence no line.
- Lemma 5.5 (support rigidity): induct on deg Q over linear factors ℓ.
  - If ℓ is a multiple of a real direction θ, then u′ is invariant under translations by ℝθ, so u′ = 0 (otherwise X would contain a line).
  - Otherwise ℓ(∂) is elliptic, so u′ is smooth and vanishes on the dense set ℂ∖X.
  - This covers K and every kernel of the span, real kernels included, which is exactly where Weyl's lemma alone fails.
- So ν_J = μ + ν_J^ext = ν_{J′}.

**The cone measures differ (Lemma 5.6).**
- Suppose ν_J = ν_{J′}. Then 𝒞 := supp ν_J = 𝒞_J = 𝒞_{J′} (Lemma 4.1(b)), which is invariant under S_J^{±1} and S_{J′}^{±1}.
- Hence 𝒞 is invariant under T = S_J S_{J′} S_J⁻¹ S_{J′}⁻¹. T has linear part 1 and is the translation by τ = (1−a_J)(1−a_{J′})(v_J − v_{J′}) ≠ 0 (checked by evaluating at v_{J′}).
- Conjugating by S_J^n gives translations by a_J^nτ. Since 𝒞 is closed, 𝒞 is invariant under the closed group Γ they generate.
- Choose n_i → ∞ with a_J^{n_i}τ/|a_J^{n_i}τ| → e. Then ℝe ⊂ Γ, so v_J + ℝe ⊂ 𝒞.
- But 𝒞 ∩ B(v_J, η_J) = E ∩ B(v_J, η_J) (Lemma 4.1(d)), so E would contain a segment. Contradiction; correct.
- The hypothesis v_J ≠ v_{J′} holds in the applications: J = 1^N and J′ = 2^N for finite G, and J = 11 and J′ = 22, which are rotation words, for Theorem A with any G.

**Livšic step for infinite G (Lemmas 7.2 and 7.3).**
- Recursion: T⁽ⁿ⁾1 = F + U T⁽ⁿ⁻¹⁾1 with U f(x) = ε_{L_{x₁}} f(σx). Lemma 7.2 bounds sup_n |T⁽ⁿ⁾1| by 2Θ + C_osc + 3/δ₁, which stays valid after F1 (c₀ = 1 for the size bound).
- Cesàro means are bounded in L^∞. A weak-* limit h solves h − Uh = F a.e. (U* is an L¹ contraction), with the backward-orbit formula.
- Regularity: Lusin's theorem gives a compact Λ with μ(Λ) > 1/2 on which h is uniformly continuous. The natural extension τ(j,x) = (σj, S_{j₁}x) is conjugate to the inverse two-sided Bernoulli shift, which is ergodic.
- Birkhoff and Fubini give, for a.e. x and x′, common times n with S_{v_n}x, S_{v_n}x′ ∈ Λ and |S_{v_n}x − S_{v_n}x′| → 0. With (lip), L_F = 12/δ₁² (re-derived), this makes h Lipschitz on a full-measure set; extend by continuity. The coboundary formula holds everywhere. Correct.

**Spiral cones.**
- For rotation words J (k = K), (4.x) on line 350 gives ∫_{Y_{−l}} = χ_J^{−l}[F_J(S_J^l q) − Φ(J)], with χ_J = ω_J⁻³ coming from K(r L ζ) = r⁻¹ε_L K(ζ). So G̃_J = Σ_{l≥1} χ_J^{−l}[F_J(S_J^l q) − Φ(J)] on E (line 335). Convergence holds since |χ_J| = 1 and the terms decay geometrically.
- The twisted coboundary h̃ makes G̃_J − G̃_{J′} constant on E (Lemma 7.6).
- Rigidity then runs as for finite G. Lemma 4.2's rotation-word case is exactly where K's twist ε_L(c) = ω⁻³c is absorbed.

**Rotation averaging (Lemma 7.7, Theorem B for any G).**
- If T_k is bounded for k in the span, then so is T_{k∘R} for every R in the closure of the rotation part of G. R ↦ k∘R is continuous in the Hilbert–Schmidt sense, so the bounds are uniform over the closure.
- If G is infinite, the closure contains all rotations. A finite-index argument applies: a finitely generated abelian torsion group is finite.
- Averaging ∫ e^{−inθ}(k∘R_θ) dθ separates the Fourier modes −3, −1, 3, 1, so T_K or T_K̄ would be bounded on that set, contradicting Theorem A. Otherwise only the Cauchy modes C, C̄ remain, which MMV96 excludes.

## Focus 2: scope

- **Hypotheses.**
  - SSC, Σr_j = 1 and "not contained in a line" are used as stated. Remark 2.6, which I checked by a density-point argument, shows that the last hypothesis is automatic under SSC with Σr_j = 1 and more than one map. CU15 make the same observation ("separated ⇒ non-flat", via Schief).
  - The unboundedness statements hold for every AD-regular μ′ with supp μ′ = E. Lemma 2.4(d) compares μ and μ′ on balls centred on E at radii up to D; Lemma 2.13 and the T*1 argument are run for μ, and boundedness transfers between μ and μ′.
  - The statements about a.e. divergence and principal values are made only for H¹|_E, which is correct.
- **What is open.**
  - Non-self-similar sets (item 1) and touching pieces (item 2) are accurately described; Schief 1994 gives the OSC equivalence.
  - Item 3 is not open (F3d).
  - Item 4 (other frequencies) is accurate.
- **Novelty and credit.**
  - CM14 is accurately described. I read the arXiv text: Theorem 2.3 concerns rotation-free, separated systems with real continuous Ω and concludes that ‖T*1‖_∞ = ∞ and T* is unbounded on L². Remark 2.5 says it "follows easily" for z³/|z|⁴ on many simple one-dimensional self-similar sets, the gasket being the most recognizable; suggestion S5 refines the wording.
  - CU15 and JM21 are inaccurate (F3a, F3b).
  - David 2001, Chousionis 2009, Huovinen 2001 (on a subset, via Tolsa 2000), MMV, Léger and the CMPT/Chunaev/CMT papers are fairly credited.
  - The claim that Theorem B is new for K and K̄, for k_t in the window, and for Re(aK+bC) with a b̄³ ∉ ℝ is accurate. I checked that these are exactly the kernels that are not real multiples of a rotated k_t and not of the form Re(bC).
  - "New as far as we can tell" is appropriate once F3c is applied.
- **Verification paragraph.**
  - Accurate except for F4.
  - Minor (S3): the hostile audit checked the scalar form of Lemma 3.1; the vector form (L1′) is checked only in B2.
  - "Witness among homothety words … not covered" is an underclaim: B2 §8 steps 3–4 do cover it.

## Focus 3: the writer's flagged items

- **Book theorem numbers.**
  - Hurewicz–Wallman, Theorem II 2 (a countable union of closed 0-dimensional subspaces is 0-dimensional): verified; two independent papers cite it with this number (PAMS 1961 and arXiv 2602.09897).
  - Hurewicz–Wallman, Ch. IV (a 0-dimensional set does not separate ℝ²): verified; PAMS 1961 cites "[HW, Corollary 2, p. 48]", which is in Ch. IV.
  - Mattila 1995, Theorem 15.19 (approximate tangent lines a.e. on rectifiable sets): verified; two citing papers.
  - Huovinen 2001, Theorem 3.1 and Corollary 3.8: not verified by me (the publisher page timed out). The abstract I read is consistent with "principal values a.e., and L²-bounded on a subset F of positive measure".
- **Remark 2.6:** correct.
- **Remark after Proposition C:** the logic is correct, but the statement is numerical (F2b).
- **Separation details in Proposition D:** correct.
  - Strip width 8r/m_{n+1}.
  - Rectangle Q; horizontal gaps 1/(2m−1) > 1/(2m); vertical gaps (2m−2)/(m(2m−1)).
  - Three fixed points; sign of k_H(1−y); exceptional null sets of measure 2⁻ⁿ and m⁻ⁿ.
  - Hypotheses (H1)–(H3) follow from the construction as described.
- **Numerics labelled numerical:** §10 and §9 are labelled correctly; §1.3 and the remark after Proposition C are not (F2).

## Focus 4: reruns

Copies of the scripts were rerun in `code_audit2/rerun/` with `nice -n 10 timeout 600`, one thread each and at most 2 cores. All exited with code 0. The text outputs were compared with `cmp`.

| script | output | result |
|---|---|---|
| `indep_cm.py` | `indep_cm.txt` | byte-identical to `code/indep_cm.txt` |
| `twisted_scan.py T3 8` | `twisted_scan_T3.txt` | byte-identical |
| `twisted_scan.py Sq4 7` | `twisted_scan_Sq4.txt` | byte-identical |
| `twisted_scan.py H7 5` | `twisted_scan_H7.txt` | byte-identical |

Every number in Table 1 and §10 matches these outputs. Examples:
- Four-corner: Φ(1) = −0.002604204(1+i) ± 2.4e−11 and t* = −0.747185700 ± 2.6e−11.
- H7: r₀* = 0.1764167006 ± 1.7e−10.
- Energy-ratio minima: H7 0.01467 and T3 0.05184.

The code matches the description in §10:
- the Taylor remainders 5|h|²/ρ³ for K and |h|²/ρ³ for C;
- the second moment r_u³V;
- Q_L as ‖T1‖² minus its diagonal;
- J_L = 3(Q_L − Q_{L−1}) with Richardson extrapolation at ρ = 1/m.

## Focus 5: authorship

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 52) and `pdfauthor={Curated by Paata Ivanisvili}` (line 6) are exact.
- The acknowledgment (lines 703–704) is exactly "This work was done with Grok Bot and Cursor agents."
- There are no other company names, e-mail addresses or affiliations in the source.
- pdfinfo of the fresh build: Author "Curated by Paata Ivanisvili"; Creator and Producer empty.

## Focus 6: fresh build

- Built in `/tmp/n053_pa2_build/` with pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), 3 passes, all exit 0.
- Log: "Output written on main.pdf (17 pages, 485683 bytes)"; 0 LaTeX warnings; 0 overfull or underfull boxes.
- 17 pages, letter size. The PDF was inspected only with pdfinfo; no binary diff.

## Optional suggestions

- **S1. Abstract.** "(or, when some rotation angle is an irrational multiple of $\pi$, a twisted Livšic argument)" → "(or, when the group generated by the linear parts is infinite, a twisted Livšic argument)". Two reflections whose axes meet at an irrational angle generate an infinite group although each has finite order.
- **S2. §1.4 outline.** Write $\widetilde G_J(z)=\int_{\cC_J^\ext}[K(z-y)-K(v_J-y)]\dd\nu_J(y)$ and "bianalytic off $\cC_J^\ext$", to match (4.x) on line 325.
- **S3. Verification paragraph.**
  - Note that the adversarial audit checked Lemma 3.1 in its scalar form.
  - The witness among homothety words is in fact covered by the second stage of the blind reconstruction.
- **S4. Touching pieces (§11, item 2).** Mention that [CU15, Theorem 4.1] already gives the criterion under the OSC for rotation-free systems, provided the periodic point lies in the open set.
- **S5. CM14 (§1.2).** "they verify it for … on many Sierpiński-type gaskets" → "they note that it applies to $\bar K$ on many simple one-dimensional self-similar sets, such as a Sierpiński-type gasket".
- **S6. Proof of Proposition D.** y is used both for Im z in k_H and as the integration variable; rename one.
- **S7. Lemma 4.2.** 16ρ_Q can be 6ρ_Q (harmless).
- **S8. Lemma 7.2.** Add "(Lemma~\ref{lem:ball} with $c_0=1$, since $|K(\zeta)|=1/|\zeta|$)" so that 3/δ₁ is not read with the twisted constant c₀ = 3.
- **S9. STATUS.md.** The constants table there (Lemma 2.12 "c₀/δ₁") should be updated after F1. Not my file.

## Scratch files (`code_audit2/`)

- `rerun/`: copies of `indep_cm.py`, `ssc_tools.py` and `twisted_scan.py`; run scripts `run_chainA.sh` and `run_chainB.sh`; logs `chainA.log` and `chainB.log`; the four regenerated outputs.
- `lemma_ball_check.py` and `lemma_ball_check.txt`: the counterexample to the inclusion in the proof of Lemma 2.12.

## Confirmation round (revision 1)

Audited: commit 2a68b30f; `main.tex` md5 c105cadb1560e628f7ba9ce39844a158; `main.pdf` md5 686572e4b0d443e2391a018f3e0cfcaf (18 pp.).
Inputs: `REVISIONS.md` and the text diff `git diff 36780a8d 2a68b30f -- main.tex` (18 hunks; no PDF was diffed). New factual claims
were checked against the sources: the CM14 and CU15 arXiv texts, the reference list of JM21, `blind_reconstruction_B.md` (status
table and §7) and `AUDIT_paper_1.md`.

### Verdict: **PASS**

All four of my required fixes are resolved, both deviations are acceptable, the other changes are correct, and nothing else changed.

### My required fixes

- **F1 (Lemma 2.12).** Resolved.
  - (a) and (b): the statement and proof are my text verbatim.
  - (c): Lemma 3.1 and Remark 6.4 now read $(M-2c_0/\delta_1)/2$.
  - (d): Lemma 7.2 keeps $3/\delta_1$ and now says "(with $c_0=1$, since $|K(\zeta)|=1/|\zeta|$)". This is valid, since $2/\delta_1\le3/\delta_1$.
  - These three are the only places where the bound is used; the other mentions of the lemma (Remark 3.2, §11 item 2, the verification paragraph) use no constant.
- **F2 (numerical labels).**
  - (a): resolved, with auditor 1's wording ("Numerically, … within the error bounds of Table 1, which exclude rounding"). It is acceptable because it says the same thing.
  - (b): resolved, merged with auditor 1's text. "Non-zero by a wide margin relative to the error bounds" fairly describes 0.0026 against bounds of order $10^{-11}$.
- **F3 (credit and prior work).** Resolved.
  - (a): my CU15 text, with "whole" added. This is correct: the theorem fixes the whole iterated function system.
  - (b): merged with auditor 1's text. The new JM21 text is accurate: Theorem 1.1, the upper-density hypothesis, the attribution to Huovinen (JM21's own reference [H] is the 1997 thesis), and "a set of positive measure, but not the unboundedness of $T_K$". The bibliography now has Adv. Math. 400 (2022), 108297.
  - (c): merged. The text is accurate:
    - the failure of principal values on a set of positive measure follows from Huovinen with [Mat82], for every $G$;
    - a zero–one law upgrades this to failure almost everywhere;
    - [CU15, Theorem 3.6] gives a.e. failure under strong separation;
    - what is claimed as new is the $L^2$-unboundedness and, for finite $G$, the divergence of $T^*_K1$ almost everywhere.
  - (d): resolved. Using $\Psi^K_j$ instead of my $F^K_j$ is acceptable and in fact better. $\Psi^k_u(p)=\int_{E\setminus E_u}k(p-y)\,d\mu(y)$ is defined for every word $u$ (compare $A_0=|T^{(n)}1(x)|=|\Psi_u(x)|$ in Lemma 7.2), while $F^k_J$ is introduced only for cone words. I re-derived the identity from $\operatorname{dist}(E_j,E\setminus E_j)\ge\delta_1$, $\mu|_{E_j}=r_j(S_j)_*\mu$ and $K(r_jL_j\zeta)=r_j^{-1}\eps_{L_j}K(\zeta)$. The reference "(Lemma 2.13)" after [Mat82] is right: Lemma 2.13 is `lem:pu`.
- **F4 (verification paragraph).** Resolved. The writer's text is more precise than mine, and it is accurate against the status table of `blind_reconstruction_B.md`:
  - Proposition C: S1 was proved, and "the vertex hypothesis is never used".
  - Proposition D: S5 was proved only for SSC self-similar subsets, by Lemmas U and H of §7. Proposition D covers attractors of arbitrary similarity systems, so the restriction in the text is right.
  - Theorem A: S2 and S3 were proved only in special cases: hull angle at most $\pi/3$, plus computer-assisted proofs for the four-corner set, a hexagonal set and one irrational-rotation system.
  - Theorem B: S4 was proved in special cases (rotation-free $k_t$ with $t\notin(-1,0)$). This also covers $k_{-1}$ on the frozen sets of Proposition D.
  - The second stage proved the lemma chain.
  - "Two independent audits … found no error in Theorems A and B or in Propositions C and D" is consistent with both audit reports, whose errors were confined to Lemmas 2.12 and 4.1(d) and to the text.

### Other changes (auditor 1's F1–F5 and the applied suggestions)

All are correct:
- **Lemma 4.1(d)** (auditor 1's F1): correct. The sets $Y_m$ with $m\ge0$ accumulate at $v_J$, so the finiteness claim is restricted to $m<0$. The cone $\cC_J=E\cup\cC_J^\ext$ is closed, and $\eta_J>0$ still holds.
- **Numerical labels** (auditor 1's F2): the §10 H7 paragraph and the Table 1 entry "$\approx0$ (within the bound)" are correct. No computed number changed, so the scripts were not rerun.
- **Abstract:** "the group generated by the linear parts is infinite" is correct.
- **Outline:** the integral is now over $\cC_J^\ext$, which is correct.
- **Lemma 4.2(c):** the constant $6\rho_Q$ is correct.
- **Remark 3.2:** the new fourth change is accurate. The CM14 proof only gives $\mu(\{T^*1>M\})>\tfrac12\mu(C)$.
- **Proof of Proposition D:**
  - The renaming to $q$ is consistent: $k_H(1-q)=(1-\operatorname{Re}q)(\operatorname{Im}q)^2/|1-q|^4$.
  - "[CM14, Theorem 2.3] together with Lemma 2.11" is correct, because CM conclude that $T^*$ is unbounded.
- **§1.2:**
  - The $k_t$ sentence is narrowed to $\cH|_E$, and to measures of linear growth for CMT20. It is narrower than before, so it overclaims nothing.
  - The CM Remark 2.5 wording matches the source.
- **§11 item 2:** the sentence matches CU15 Theorem 4.1 (open set condition, fixed point in the open set, $T^*1=\infty$ a.e.).
- **Bibliography:** the CM14 and CU15 entries now say which version the theorem numbers refer to.

The 18 hunks are exactly the items of `REVISIONS.md`; nothing else in `main.tex` changed. All nine of my suggestions were applied, including the `STATUS.md` constants row.

### Build

- Scratch copy: `/tmp/n053_pa2_conf_build/`.
- Three `pdflatex` passes, all exiting with code 0.
- The log reports "Output written on main.pdf (18 pages, 491922 bytes)"; the committed PDF has the same size according to `git diff --stat`.
- The log is clean:
  - no LaTeX or package warnings;
  - no overfull or underfull boxes;
  - nothing undefined;
  - no rerun request (only `rerunfilecheck` info lines).
- `pdfinfo` gives Author "Curated by Paata Ivanisvili", empty Creator and Producer, and 18 pages.
- The author line, `pdfauthor` and the acknowledgment are unchanged and exact. There are no company names, e-mail addresses or affiliations.
- All 62 `\newlabel` numbers are identical to my round-1 build.

### Optional

- **O1.** For the particular gaskets of [CM14, Remark 2.5], the divergence of $T^*_K1$ almost everywhere also follows from [CU15, Theorem 4.1], applied to a real part of $\bar K$ with CM's witness. The novelty sentence of §1.5 could add "in this generality" to the divergence clause as well.

### Erratum to round 1

In Focus 1 and Focus 2 I called Cotlar's inequality "Lemma 2.13". It is Lemma 2.11 (`lem:cotlar`); Lemma 2.13 is pure unrectifiability (`lem:pu`). No required fix depended on this.

## Confirmation round 2 (revision 2)

Audited: commit 151eb9fa; `main.tex` md5 7b87984ead8abd55cd5768cb7e6e0ca5 (the working tree equals `git show 151eb9fa:`);
`main.pdf` md5 748522c7683377ae4b4bc00d359040f7 (18 pp.). Inputs: `REVISIONS.md` ("Revision 2") and the text diff
`git diff 2a68b30f 151eb9fa -- main.tex`. The source checked was the LaTeX source of CMT20 (arXiv:1803.02854), read in `/tmp` only.

### Verdict: **PASS**

### What changed

The diff is a single hunk that changes exactly two lines of §1.2, and nothing else in `main.tex` changed:
- **Line 91, the David–Léger clause.** "rectifiability for measures of linear growth" now reads "rectifiability for $\cH|_E$ with $0<\cH(E)<\infty$". `REVISIONS.md` and the request give this as line 93. The clause is at line 91 in both revisions, which does not matter for the change.
- **Line 95, the $k_t$ sentence.** The parenthetical "(and, in \cite{CMT20}, for every measure of linear growth)" is removed. The CMT20 item now ends "\cite{CMT20}, via the $L^2$-boundedness of $T_C$, which they obtain for every measure of linear growth;".

### The new wording is correct

- **The old wording was false (auditor 1's C1).** Take area measure on a square $Q$:
  - It has linear growth.
  - $|k_t(z)|\le(1+|t|)/|z|$ and $|C(z)|=1/|z|$ are integrable on $B(0,\operatorname{diam}Q)$ with respect to area. By Young's inequality, all truncations of $T_{k_t}$ and $T_C$ are therefore bounded on $L^2$, uniformly in $\eps$.
  - The measure is not rectifiable, since rectifiable sets have $\sigma$-finite $\cH$ and hence zero area.
- **Line 91.** CMT20 state the David–Léger theorem as their (A): for a 1-set $E$, boundedness on $L^2(\cH^1\lfloor E)$ implies that $E$ is rectifiable, "proved for the Cauchy kernel originally". This is exactly the new scope.
- **Line 95.** The new clause matches CMT20:
  - Their Theorem 1.2 says: "Let $\mu$ be a measure with linear growth and $t\in(-t_0,0)$. If the SIO $T_{k_t}$ is $L^2(\mu)$-bounded, then the Cauchy transform $C_\mu$ is also $L^2(\mu)$-bounded."
  - Their Corollary 1.3 gives rectifiability only for $\cH^1\lfloor E$, through (A).
  - The new sentence keeps the rectifiability claims at the $\cH|_E$ scope, and the clause about linear growth says correctly what CMT20 prove in general.
- **The rest of §1.2 has no other scope problem.** The only other occurrence of "linear growth" (line 82, the meaning of boundedness) is unchanged and correct. The AD-regular clauses (MMV96; CMT19 and CMT20 for uniform rectifiability) are unchanged and correct.

### Build

- Scratch copy: `/tmp/n053_pa2_conf2_build/`.
- Three `pdflatex` passes, all exiting with code 0.
- The log reports "Output written on main.pdf (18 pages, 491988 bytes)"; the committed PDF has the same size according to `git diff --stat`.
- The log is clean: no LaTeX or package warnings, no overfull or underfull boxes, nothing undefined, no rerun request.
- `pdfinfo` gives Author "Curated by Paata Ivanisvili" and 18 pages.
- All 62 `\newlabel` numbers are identical to my revision-1 build.

### Erratum to the earlier rounds

- In round 1 I missed that the David–Léger clause (line 91, present since the first version) claimed rectifiability for every measure of linear growth.
- In the revision-1 confirmation I wrote that the new $k_t$ sentence "overclaims nothing". That was wrong: its CMT20 parenthetical made the same false claim.
- Auditor 1's C1 is correct, and revision 2 fixes both places.
