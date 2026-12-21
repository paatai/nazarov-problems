Curated by Paata Ivanisvili.

# Blind reconstruction A — target `trig-variance-lower` (problem N094), level 1

Role: BLIND RECONSTRUCTOR (`targets/ROLES.md`), **level 1** (hypotheses and claimed conclusions only; no key-lemma
statements were given). Brief: `targets/trig-variance-lower/blind_statements_A.md`.
Started 2026-12-21 06:40 PT.

## 0. Reading record

Files opened (all times PT, 2026-12-21):

| time  | file / source | how |
|-------|---------------|-----|
| 06:40 | `targets/ROLES.md` | read in full |
| 06:40 | `targets/trig-variance-lower/blind_statements_A.md` | read in full |
| 06:41 | `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex` | read in full |
| 06:40 | directory listings only (`ls`, no file opened) of `targets/kostlan-variance/`, `targets/kostlan-variance-lower/`, `targets/trig-variance/`, `problems/N094-*/` | file names only |
| 06:56–07:00 | web searches (literature, allowed): Nazarov–Sodin arXiv:2006.07730 (abstract, statement of the Theorem, definition of a regular ensemble); Rozenshein arXiv:1604.00638 (Proposition 4.5 and its proof in Appendix B.2, by text search in the saved page); arXiv:2409.11800 (Theorems 3.2–3.11, by text search); Beliaev–McAuley–Muirhead arXiv:1908.10708 (abstract, Theorem 2.7, Corollary 2.12); Buckley–Wigman arXiv:1511.04382 (§1.2); Gass arXiv:2103.08002 and Ancona–Letendre arXiv:2112.08247 (abstracts); arXiv:2012.10302 (abstract); arXiv:1903.00538 (introduction) | search summaries and saved page text in the session tool-output folder (not copied into the repository) |
| 07:04 | web search (allowed literature): Azaïs–Wschebor, *Level sets and extrema…* (authors' posted text), to check the numbering and hypotheses of Theorem 6.2 and Propositions 6.5, 6.11, 6.12 | search summary |

Nothing else was opened. In particular I did **not** open `constructor_A.md`, `code_A/`, any `audit_*` file,
`code_audit_A/` or `AUDIT.md` of this target, the in-flight folders listed in the brief, any `*_PASS_CANDIDATES.md`,
`STATE.md`, `PROGRESS.md`, or any git history. I did not open the allowed files of `targets/kostlan-variance*/` and
`targets/trig-variance/` either (not needed: the proof below is self-contained; the only item of the sheet I use is the
finiteness of Var N, from item (3) as stated on the sheet).

Because the written proof (`constructor_A.md`) is forbidden reading for me, the "compare with the written proof" step of
`ROLES.md` cannot be done by me; §6 records, for the coordinator, the structure of my proof so that the comparison can be
made by someone allowed to read both.

## 1. Verdicts

| claim | verdict | where |
|-------|---------|-------|
| V1, m = 2, cube | **VALID** (own complete proof, level 1) | §3 (the proof is uniform in m and in the cutoff) |
| V1, all m ≥ 2, cube and ball | **VALID** (same proof) | §3, §3.10 |
| V2, N ≤ V ≤ N+1 on 𝕋^m, both values occur | **VALID** (own proof) | §4 |
| V2, Var V(f_L) ≥ c′_m L^m | **VALID** (from V1 and V2; in fact any bound \|V−N\| ≤ C suffices) | §4.4 |
| V3, novelty of V1 | **NEW AS FAR AS WE CAN TELL** (for L^m, and for any positive power of L, m ≥ 2, both cutoffs) | §5 |
| V3, V2 in print? | V ≤ N+1 for all m, and N ≤ V+m−1, are **KNOWN** (Rozenshein 2017, Prop. 4.5). For m = 2, \|V−N\| ≤ 1 is stated without proof by Buckley–Wigman (2016); N ≤ V for m = 2 is the genus-one case of a folklore surface argument. The sharp N ≤ V for **m ≥ 3**: not found, NEW AS FAR AS WE CAN TELL (but elementary). | §5 |

Answer to the question "where does the proof of V1 handle the slow, non-integrable decay of K_L": it is **never used
and never needs to be controlled**. See §3.9 for the precise statement. In short: the lower bound comes from an exact
decomposition of f_L into independent, rapidly decaying, band-limited bumps plus an independent remainder; the
first-order Hoeffding projection needs only exact independence, not decorrelation; and every probabilistic estimate
afterwards is a *one-point* Kac–Rice bound or a *one-ball* event, near a single bump. The long-range kernel appears only
inside the law of the remainder, and no estimate involves two distant points.

## 2. Setting, notation, standard tools

### 2.1 Rescaling

Fix m ≥ 2 and a cutoff (cube or ball). Put 𝕋_L := ℝ^m/(2πL ℤ^m) and F(u) := f_L(u/L), u ∈ 𝕋_L. Then F is a centred
stationary Gaussian field on 𝕋_L with covariance

  k_L(u−v) = E F(u)F(v) = D^{−1} Σ_{k∈Λ_L} e^{i(k/L)·(u−v)},

and N(f_L) = N(F) (a dilation is a diffeomorphism). All lengths below are in the rescaled units.

One-point facts (both cutoffs; Λ_L is invariant under coordinate permutations and sign changes):
E F(u)² = 1; E F ∂_iF = 0; E ∂_iF ∂_jF = λ_L δ_ij with λ_L := D^{−1}Σ_{k∈Λ_L}(k_1/L)² ∈ (0,1]; and
Var ∂^αF(u) = D^{−1}Σ_k (k/L)^{2α} ≤ 1 for all α. Since λ_L > 0 for every L ≥ 1 and λ_L → ∫ξ_1² dμ_Q(ξ) > 0
(μ_Q = normalized Lebesgue measure on Q = [−1,1]^m or the unit ball), λ_* := inf_{L≥1} λ_L > 0.

RKHS. H_L := real trigonometric polynomials on 𝕋_L with frequencies k/L, k ∈ Λ_L, with
⟨p,q⟩_H := D Σ_{k∈Λ_L} p̂(k) conj(q̂(k)), where p(u) = Σ_k p̂(k) e^{i(k/L)·u}. Then k_L(·−v) is the reproducing
kernel, F is the standard Gaussian vector of the finite-dimensional Euclidean space H_L (covariance operator = identity),
and for every linear functional ℓ on H_L (point values, derivatives, finite combinations): Var ℓ(F) = ‖ℓ‖²_{H*},
|ℓ(p)| ≤ ‖ℓ‖_{H*}‖p‖_H. For a Gaussian element X of H_L with covariance operator 𝒞 we write 𝒞 ≥ c·I if
Var ℓ(X) ≥ c Var ℓ(F) for all ℓ.

Finiteness. 0 is a.s. a regular value of F (T1 below), so Z(F) is a compact smooth hypersurface and N(F) < ∞ a.s.
By item (3) of the sheet (verified; exact statement used: "Var N(f_L) ≤ C_m L^m(1+L^m‖K_L‖_{L¹}) for every L ≥ 1",
in particular Var N(f_L) < ∞), N(F) ∈ L². (If one prefers not to use item (3): if E N² = ∞ then V1 is trivial, and
E N < ∞ follows from the Kac–Rice bounds below applied on a finite cover of 𝕋_L by balls.)

### 2.2 Standard tools (hypotheses checked where used)

(T1) *Bulinskaya-type lemmas* (Azaïs–Wschebor, *Level sets and extrema of random processes and fields*, 2009):
Proposition 6.11 (a field with C¹ paths on a set of Hausdorff dimension ≤ d, with values in ℝ^{d+k}, k ≥ 1, whose
one-point density is bounded near the level, a.s. does not hit the level) and Proposition 6.5 (a field Z: U → ℝ^d,
U ⊂ ℝ^d compact, with C² paths and one-point density bounded near 0, a.s. has no zero t with det Z′(t) = 0). Numbering
checked on 07:04 PT against the authors' posted text of the book. We apply them on compact coordinate patches of 𝕋_L,
of 𝕋_L × [−1,2] and of spheres, to Gaussian fields with C^∞ paths whose one-point covariance is ≥ c·I uniformly
(so the one-point density is ≤ C).

(T2) *Kac–Rice formula* (same book, Theorem 6.2: Z Gaussian, C¹ paths, Z(t) non-degenerate for every t, and a.s. no
degenerate zeros — the last supplied by T1). For Ξ: U → ℝ^d, U ⊂ ℝ^d open:
E #{u ∈ U : Ξ(u) = 0} = ∫_U E[|det DΞ(u)| | Ξ(u)=0] p_{Ξ(u)}(0) du. On 𝕋_L, 𝕋_L × (0,1) and spheres we apply it chart
by chart (Theorem 6.2 is for Gaussian fields; our fields are Gaussian plus a deterministic C^∞ mean, which is covered,
the mean only shifting the one-point law).

(T3) *Density and conditional moments with a mean.* If Ξ(u) = Ξ_0(u) + m(u) with Ξ_0 centred, c_1 I ≤ Cov Ξ_0(u) ≤ I,
then p_{Ξ(u)}(0) ≤ (2π c_1)^{−d/2} exp(−|m(u)|²/2). If moreover the entries of DΞ_0(u) have variance ≤ 1, then
conditionally on Ξ(u) = 0 each entry of DΞ(u) has mean bounded by |Dm(u)| + c_1^{−1/2}|m(u)| and variance ≤ 1, so by
Hadamard and Hölder E[|det DΞ(u)| | Ξ(u) = 0] ≤ C_d (1 + |m(u)| + |Dm(u)|)^d.
(Regression: the conditional mean of a coordinate Y of DΞ_0 is Cov(Y,Ξ_0)Cov(Ξ_0)^{−1}(−m), of size
≤ (Var Y)^{1/2} c_1^{−1/2}|m|.)

(T4) *Support of a Gaussian measure* (Bogachev, *Gaussian measures*, Thm 3.6.1): the topological support of a centred
Gaussian measure on a separable Banach space is the closure of its Cameron–Martin space; every open ball centred at a
point of the support has positive measure.

(T5) *Morse theory of cobordisms* (Milnor, *Lectures on the h-cobordism theorem*, §3): if W is a compact manifold with
∂W = V_0 ⊔ V_1 and π: W → [0,1] is a Morse function with π^{−1}(i) = V_i and critical points p_1,…,p_r in the interior,
then V_1 is obtained from V_0 by r surgeries (one per critical point, of the type given by its index) followed by a
diffeomorphism.

## 3. V1: Var N(f_L) ≥ c_m L^m (every m ≥ 2, cube and ball)

### 3.1 The bump profile

Fix once and for all a real, even, non-negative, not identically zero ϑ̂ ∈ C_c^∞(ℝ^m) supported in B(0,1/4); let ϑ be
its inverse Fourier transform (real, even, Schwartz) and η := ϑ²/‖ϑ‖²_2. Then η ≥ 0, ∫η = 1, η is Schwartz and
supp η̂ ⊂ B(0,1/2). Fix r_0 ≥ 1 with ∫_{B(0,r_0)} η ≥ 3/4, and put τ(r) := max_{|α|≤3} ∫_{|v|≥r} (η + |∂^αη|)(v) dv,
so τ(r) ≤ C_N(1+r)^{−N} for every N.

For ρ ≥ 1 let ρ_1 := ρ + r_0 and **Φ := 1_{B(0,ρ_1)} * η**. Then:
- (Φ1) Φ ∈ C^∞ is Schwartz, 0 ≤ Φ ≤ 1, supp Φ̂ ⊂ B(0,1/2) (Φ̂ = 1̂_{B}·η̂);
- (Φ2) |∂^αΦ| ≤ ‖∂^αη‖_1 =: C_α, independent of ρ;
- (Φ3) Φ ≥ 3/4 on B(0,ρ) (for |u| ≤ ρ, B(u,r_0) ⊂ B(0,ρ_1));
- (Φ4) for |u| ≥ ρ_1 + r: Φ(u) + max_{|α|≤3}|∂^αΦ(u)| ≤ τ(r);
- (Φ5) (9/16)|B_ρ| ≤ ∫Φ² ≤ ∫Φ = |B_{ρ_1}|.

This is a *plateau* bump: height ≈ 1 on B_ρ, transition layer of width O(1), derivatives bounded independently of ρ.
(The plateau, rather than a Gaussian-shaped bump, is what keeps all Kac–Rice densities in the transition layer bounded
independently of ρ; see §3.8.)

Periodization: φ(u) := Σ_{ν∈ℤ^m} Φ(u + 2πLν), u ∈ 𝕋_L. Its Fourier coefficients are
φ̂(k) = (2πL)^{−m} Φ̂(k/L), non-zero only for |k| < L/2, so **φ ∈ H_L for both cutoffs** (|k|_∞ ≤ |k| < L). For
L ≥ L_a(ρ): φ ≥ Φ ≥ 0 and |∂^αφ − ∂^αΦ| ≤ 1 on the fundamental domain |u|_∞ ≤ πL, |α| ≤ 3 (by (Φ4)).

### 3.2 Gram matrix of translated bumps (Poisson summation)

Let A(w) := ∫Φ(v)Φ(v−w) dv ≥ 0 (so Â = |Φ̂|²) and A_per(w) := Σ_ν A(w + 2πLν). For c, c′ ∈ 𝕋_L and φ_c := φ(· − c):

  ⟨φ_c, φ_{c′}⟩_H = D Σ_k (2πL)^{−2m}|Φ̂(k/L)|² e^{−i(k/L)·(c−c′)} = κ_L A_per(c − c′),   κ_L := D/(2πL)^m,

by the Poisson summation formula Σ_k Â(k/L)e^{i(k/L)·y} = (2πL)^m A_per(y) (A is even and Schwartz). Here
κ_− ≤ κ_L ≤ κ_+ for L ≥ 1, with constants depending on m (cube: κ_L = ((2⌊L⌋+1)/(2πL))^m, L need not be an
integer; ball: D ≍ L^m).

Decay of A: if |w| ≥ 4ρ_1, then for each v one of |v|, |v−w| is ≥ |w|/2 ≥ ρ_1 + |w|/4, so by (Φ4)
A(w) ≤ 2‖Φ‖_1 τ(|w|/4) = 2|B_{ρ_1}| τ(|w|/4).

Grid. Let S_0 = S_0(m,ρ) ≥ 4ρ_1 be so large that 2|B_{ρ_1}| Σ_{j∈ℤ^m∖0} τ(S_0|j|/4) ≤ (1/4)(9/16)|B_ρ|
(possible by the decay of τ, with N = m+1). For L with 2πL ≥ 2S_0 let G := ⌊2πL/S_0⌋ ≥ πL/S_0, S := 2πL/G ≥ S_0,
and c_n := S n, n ∈ {0,…,G−1}^m (a subgroup of 𝕋_L of order G^m). Then for each n

  Σ_{n′≠n} A_per(c_n − c_{n′}) + (A_per(0) − A(0)) = Σ_{w ∈ Sℤ^m∖0} A(w) ≤ (1/4)∫Φ².

So the Gram matrix Γ_{nn′} := ⟨φ_{c_n}, φ_{c_{n′}}⟩_H (entries ≥ 0) has diagonal in [κ_L∫Φ², (5/4)κ_L∫Φ²] and
off-diagonal row sums ≤ (1/4)κ_L∫Φ², hence by Gershgorin ‖Γ‖ ≤ (3/2)κ_+∫Φ². Define

  **a := (6 κ_+ ∫Φ²)^{−1/2}**,  so that a²‖Γ‖ ≤ 1/4, a²‖φ_{c_n}‖²_H ≤ 1/4, and a ≤ C_m ρ^{−m/2} (by (Φ5)).

Note that only the autocorrelation A of the *bump* enters; the kernel k_L does not.

### 3.3 Exact decomposition into independent bumps

**Lemma 1.** Let ζ_n (n ∈ {0,…,G−1}^m) be i.i.d. N(0,1) and, independent of them, let g be a centred Gaussian element
of H_L with covariance operator I − a²TT*, where T: ℝ^{G^m} → H_L, T e_n = φ_n := φ_{c_n}. Then
F′ := g + a Σ_n ζ_n φ_n has the law of F. For each n, h_n := F′ − aζ_nφ_n = g + aΣ_{n′≠n}ζ_{n′}φ_{n′} is independent
of ζ_n and has covariance operator I − a²φ_n⊗φ_n ≥ (3/4)I.

*Proof.* ‖a²TT*‖ = a²‖T*T‖ = a²‖Γ‖ ≤ 1/4, so I − a²TT* ≥ 0 and g exists (H_L is finite-dimensional). The covariance
operator of F′ is (I − a²TT*) + a²TT* = I, the covariance operator of F; both are centred Gaussian, so F′ =_d F.
Independence of h_n and ζ_n is by construction; its covariance is I − a²φ_n⊗φ_n, and for every functional ℓ,
a²ℓ(φ_n)² ≤ a²‖φ_n‖²_H‖ℓ‖²_{H*} ≤ (1/4)Var ℓ(F). ∎

From now on F = F′ (we work on this probability space).

### 3.4 First-order Hoeffding projection; reduction to one bump

**Lemma 2.** If X ∈ L² is a function of independent random elements ζ_1,…,ζ_J, W, then
Var X ≥ Σ_j Var E[X | ζ_j].

*Proof.* Y_j := E[X|ζ_j] − EX are pairwise orthogonal (independence, zero means) and E[(X − EX)Y_j] = E Y_j²; hence
X − EX − Σ_j Y_j ⊥ Y_j for every j and Var X = ‖Σ_jY_j‖² + ‖X−EX−Σ_jY_j‖² ≥ Σ_j E Y_j². ∎

Apply Lemma 2 to X = N(F) with (ζ_n)_n and W = g. Since h_n is independent of ζ_n,
E[N(F) | ζ_n] = Ψ_n(ζ_n) a.s., where Ψ_n(τ) := E N(h_n + τ a φ_n) ∈ [0,∞]. (Measurability: the set of (p,τ) ∈ H_L × ℝ
for which 0 is a regular value of p + τaφ_n is open, N is locally constant on it, and its complement is null for
Law(h_n) ⊗ Lebesgue by T1 and Fubini; put N := 0 on the complement.) Translation by c_n is a unitary map of
H_L that maps φ_n to φ_0 =: φ; hence h_n(· + c_n) has covariance I − a²φ⊗φ, the law of h_0, and Ψ_n = Ψ_0 =: Ψ.
Thus

  Var N(f_L) ≥ G^m Var Ψ(ζ),  ζ ~ N(0,1).   (3.1)

**Lemma 3.** If Ψ(s) − Ψ(t) ≥ 1 for a.e. s ∈ I_1, t ∈ I_2 (disjoint intervals), then Var Ψ(ζ) ≥ γ(I_1)γ(I_2),
γ = N(0,1).

*Proof.* Var Ψ(ζ) = ½E(Ψ(ζ) − Ψ(ζ′))² with ζ′ an independent copy; restrict to the two disjoint events
{ζ∈I_1, ζ′∈I_2}, {ζ∈I_2, ζ′∈I_1}. ∎

So V1 follows from (3.1), Lemma 3 and G^m ≥ (π/S_0)^m L^m once we prove:

**Proposition 4 (one bump).** There are M = M(m), ρ = ρ(m) and L_0 = L_0(m) such that, with a as in §3.2 and
T := M/a, for all L ≥ L_0, all s ∈ [−1,1] with Ψ(s) < ∞ and all t ∈ [T, T+1]: Ψ(t) ≤ Ψ(s) − 1.

(Ψ < ∞ a.e., since E Ψ(ζ) = E N(F) < ∞.) Then Var N(f_L) ≥ (π/S_0)^m γ([−1,1]) γ([T,T+1]) L^m =: c_m L^m for
L ≥ L_0, with c_m > 0 depending only on m (non-effective through p_∞ in §3.7 and the choice of η).

### 3.5 The three fields and the deterministic lemmas

Write h := h_0 (covariance I − a²φ⊗φ ≥ (3/4)I) and recall f := F = h + aζφ with ζ := ζ_0 independent of h.
Radii: ρ_1 = ρ + r_0, ρ_2 := ρ_1 + 1, ρ′ := ρ_2 + 2. Fix a radial χ ∈ C^∞, 0 ≤ χ ≤ 1, χ = 1 on B(0,ρ_2),
supp χ ⊂ B(0,ρ_2+1), with |∂^αχ| ≤ C (|α| ≤ 3) independent of ρ. Take L so large that B(0,ρ′+1) embeds isometrically
in 𝕋_L. For s ∈ [−1,1], t ∈ [T,T+1] (so |sa| ≤ a ≤ 1 and M ≤ ta ≤ M+1):

  F_0 := h + s a φ,   F_½ := h + s a φ + (t−s) a χ φ,   F_1 := h + t a φ,
  G_θ := F_½ + θ ψ,  ψ := (t−s) a (1−χ) φ,  θ ∈ [0,1]   (so G_0 = F_½, G_1 = F_1).

All are h plus a deterministic C^∞ mean μ with ‖μ‖_{C³} ≤ C(M+2) (by (Φ2), §3.1, and the bounds on χ); F_0 has
‖μ‖_{C³} ≤ C a ≤ C; on B(0,ρ) the mean of F_½ and of every G_θ equals t a φ ≥ (3/4)M (by (Φ3), χ = 1 there).

Counting quantities (S′ := ∂B(0,ρ′), B′ := B(0,ρ′)):
- Y := #{components of Z(F_0) contained in B(0,ρ)};
- A_1 := #{components of Z(F_0) ∩ S′} (the zero set of F_0|_{S′});
- A_2 := #{u ∈ B′ : F_½(u) = 0, ∂_2F_½(u) = … = ∂_mF_½(u) = 0};
- A_3 := #{(u,θ) ∈ 𝕋_L × [0,1] : G_θ(u) = 0, ∇G_θ(u) = 0}.

Genericity (a.s., by T1; the one-point laws of (h,∇h), of (h, ∂_2h,…,∂_mh) and of the tangential gradient on S′ have
covariance ≥ (3/4)λ_* I, uniformly in the point and in θ):
(G1) 0 is a regular value of F_0, F_½, F_1 and of F_0|_{S′}, and F_0|_{S′} is a Morse function;
(G2) A_3 < ∞, no point of the set counted by A_3 has θ ∈ {0,1} (by G1), and at each of its points the Jacobian of
(u,θ) ↦ (G_θ(u), ∇G_θ(u)), whose determinant is ±ψ(u) det Hess G_θ(u), is non-singular; so ψ(u) ≠ 0 and
Hess G_θ(u) is non-degenerate there. (T1 applies to the field (u,θ) ↦ (G_θ(u),∇G_θ(u)) on 𝕋_L × (−1,2), an
(m+1)-dimensional field on an (m+1)-manifold; finiteness from non-degeneracy and compactness.)

**Lemma 5 (accounting; deterministic).** Under (G1): N(F_½) − N(F_0) ≤ A_1 + A_2 − Y.

*Proof.* F_½ = F_0 outside K := supp χ ⊂ B(0,ρ_2+1) ⊂ B′. (i) A component Γ of Z(F_½) with Γ ∩ K = ∅ is a component
of Z(F_0) with Γ ∩ K = ∅, and conversely: Γ is compact, so it has an open neighbourhood U disjoint from K on which
F_½ = F_0; Γ is open and closed in Z(F_½) (a compact smooth hypersurface is locally connected), hence open in
Z(F_0) ∩ U, hence in Z(F_0); being compact and connected, Γ is a component of Z(F_0). Therefore
N(F_½) − N(F_0) = #{comp. of Z(F_½) meeting K} − #{comp. of Z(F_0) meeting K}.
(ii) Components of Z(F_0) contained in B(0,ρ) ⊂ {χ = 1} meet K, so the second number is ≥ Y.
(iii) A component of Z(F_½) meeting K ⊂ B′ either meets S′ or is contained in B′. Distinct components meeting S′
contain distinct components of Z(F_½) ∩ S′ = Z(F_0) ∩ S′ (F_½ = F_0 near S′): at most A_1 of them. For a component
Γ ⊂ B′, the coordinate u_1 attains its maximum on Γ at some p; Γ is a smooth hypersurface with normal ∇F_½(p) ≠ 0,
so ∇F_½(p) ∥ e_1, i.e. p is counted by A_2; distinct Γ give distinct p. ∎

**Lemma 6 (crossings; deterministic; m ≥ 2).** Under (G1)–(G2): |N(F_1) − N(F_½)| ≤ A_3.
(For m = 1 the bound would be 2A_3, since S⁰ has two points; only m ≥ 2 is needed.)

*Proof.* W := {(u,θ) ∈ 𝕋_L × [0,1] : G_θ(u) = 0}. The differential of (u,θ) ↦ G_θ(u) is (∇G_θ(u), ψ(u)); it does not
vanish on W (where ∇G_θ = 0 we have ψ ≠ 0 by (G2)), and W meets 𝕋_L × {0,1} transversally (G1). So W is a compact
m-manifold with ∂W = Z(F_½)×{0} ⊔ Z(F_1)×{1}. The critical points of π(u,θ) := θ on W are the points where
T W ⊂ {dθ = 0}, i.e. where ∇G_θ(u) = 0: exactly the A_3 points. Near such a point (u_0,θ_0), W is the graph
θ = ϑ(u) with G_{ϑ(u)}(u) = 0 (implicit function theorem, ψ(u_0) ≠ 0), π|_W = ϑ, ∇ϑ(u_0) = 0 and
Hess ϑ(u_0) = −Hess G_{θ_0}(u_0)/ψ(u_0), non-degenerate. So π|_W is Morse with A_3 interior critical points and, by
T5, Z(F_1) is obtained from Z(F_½) by A_3 surgeries. A surgery of index k on a closed (m−1)-manifold Y,
Y′ = (Y ∖ int E) ∪_∂ E′ with E ≅ S^{k−1}×D^{m−k}, E′ ≅ D^k×S^{m−k−1}, changes the number of components by at most one:
for k = 0 a sphere S^{m−1} (connected, as m ≥ 2) is added, for k = m a sphere component is removed; for 1 ≤ k ≤ m−1
each of E, E′ has at most two
components and each of their components meets the common boundary ∂E ≠ ∅, so, with Y_0 := Y ∖ int E and c_* the number
of components obtained from Y_0 by merging all components of Y_0 that meet ∂E, both #Y and #Y′ lie in {c_*, c_*+1}. ∎

**Lemma 7 (components on a sphere).** If g is a Morse function on a round sphere S^{k}, k ≥ 1, with 0 a regular value,
then #components of Z(g) ≤ #crit(g).

*Proof.* Every component Ω of S^k ∖ Z(g) (a nodal domain) has g ≠ 0 inside and, if Z(g) ≠ ∅, g = 0 on ∂Ω ≠ ∅, so |g|
has an interior maximum in Ω: #domains ≤ #crit(g). For k = 1, Z(g) is a finite set of n points cutting the circle into n
arcs, so #Z ≤ #crit. For k ≥ 2, every component σ of Z(g) separates S^k into exactly two parts (Jordan–Brouwer, after
removing a point of S^k∖σ), so in the graph whose vertices are nodal domains and whose edges are components of Z(g),
every edge is a bridge; the graph is connected, hence a tree, and #components of Z = #domains − 1 ≤ #crit(g). ∎

So A_1 ≤ #crit(F_0|_{S′}) a.s. Combining Lemmas 5 and 6 and taking expectations (all terms are non-negative, and
E N(F_0) = Ψ(s) < ∞):

  Ψ(t) − Ψ(s) ≤ E#crit(F_0|_{S′}) + E A_2 + E A_3 − E Y.   (3.2)

### 3.6 First-moment Kac–Rice bounds

All constants C below depend only on m, λ_*, η and χ (not on L, ρ, M, s, t). The centred part h has one-point
covariances ≥ (3/4)× those of F (Lemma 1) and derivative variances ≤ 1 (because Cov h ≤ Cov F).

**Lemma 8.**
(a) E #crit(F_0|_{S′}) ≤ C ρ′^{m−1}.
(b) E A_2 ≤ ε(M)|B(0,ρ)| + C(M+2)^m |B′ ∖ B(0,ρ)|, with ε(M) := C(M+2)^m e^{−9M²/32} → 0 as M → ∞.
(c) E A_3 ≤ C (M+2)^{m+1} ρ^{m−1}.

*Proof.* (a) Cover S′ by 2m charts {±u_i > ρ′/(2√m)}, each the graph of a function over a ball of ℝ^{m−1} with
bounded distortion (the radius ρ′ ≥ 1, so curvature ≤ 1). In a chart, critical points of F_0|_{S′} are zeros of the
(m−1)-dimensional gradient field; its one-point covariance is ≥ c I (tangential projection of ∇h) and its Jacobian is
the Riemannian Hessian Π Hess F_0 Π − (∂_νF_0/ρ′)Π in coordinates, whose entries have bounded conditional means and
variances (T3 with ‖μ‖_{C²} ≤ C). T2 and T3 give density ≤ C per unit area; area(S′) = |S^{m−1}|ρ′^{m−1}.
(b) T2 for Ξ = (F_½, ∂_2F_½, …, ∂_mF_½) on B′: by T3 the density is ≤ C(1+‖μ‖_{C²})^m exp(−μ(u)²/2), and
‖μ‖_{C²} ≤ C(M+2). On B(0,ρ), μ ≥ (3/4)M, which gives ε(M); on the shell B′ ∖ B(0,ρ) the density is ≤ C(M+2)^m.
(c) T2 for (u,θ) ↦ (G_θ(u), ∇G_θ(u)) on 𝕋_L × (0,1) (chart by chart): the Jacobian determinant is
±ψ(u) det Hess G_θ(u), so by T3 the density at (u,θ) is ≤ C|ψ(u)|(M+2)^m (the mean's C² norm is ≤ C(M+2), the
covariance of (h,∇h) is ≥ (3/4)λ_* I). Since |ψ| ≤ (M+2)(1−χ)φ,
E A_3 ≤ C(M+2)^{m+1} ∫_{𝕋_L}(1−χ)φ du = C(M+2)^{m+1} ∫_{ℝ^m}(1−χ_per)Φ ≤ C(M+2)^{m+1} ∫_{|v|≥ρ_1+1} τ(|v|−ρ_1) dv,
and the last integral is ≤ C(ρ_1^{m−1} + 1) ≤ Cρ^{m−1} (by (Φ4) and τ(r) ≤ C(1+r)^{−m−1}). ∎

### 3.7 Lower bound for the local count Y

**Lemma 9.** There are p_1 > 0, Z_0 < ∞ (depending only on m and the cutoff) and L_1 such that, if a ≤ 1/(4(Z_0+1))
and L ≥ max(L_1, L_a(ρ)), then E Y ≥ (p_1/2) #(3ℤ^m ∩ B(0,ρ−1)) ≥ c_Y ρ^m for ρ ≥ ρ_min(m), with c_Y = c_Y(m) > 0.

*Proof.* (1) *Local limit.* On B̄(0,2), k_L(u−v) → k_∞(u−v) := ∫ e^{iξ·(u−v)} dμ_Q(ξ) uniformly with derivatives of
order ≤ 2 (Riemann sums). Finite-dimensional laws converge, and E|F(u)−F(v)|^p ≤ C_p m^{p/2}|u−v|^p gives tightness in
C(B̄(0,1)) (Kolmogorov–Chentsov, p > m). So F|_{B̄(0,1)} → F_∞|_{B̄(0,1)} in law, F_∞ the stationary field with
covariance k_∞.
(2) *Positivity.* E := {G ∈ C(B̄(0,1)) : G(0) < −1, min_{∂B(0,1)} G > 1} is open. Under the spectral isometry
F_∞(v) ↔ e^{iξ·v} ∈ L²(μ_Q), the closed span of {F_∞(v) : v ∈ B̄(0,1)} corresponds to the closed span of
{e^{iξ·v} : v ∈ B̄(0,1)}, which is all of L²(μ_Q) (it contains the polynomials in ξ, as L²(μ_Q)-limits of difference
quotients in v, and μ_Q has compact support). So the Cameron–Martin space of F_∞|_{B̄(0,1)} is
{u ↦ ∫ e^{iξ·u} q(ξ) dμ_Q : q ∈ L²(μ_Q), q(−ξ) = conj q(ξ)}. With q_ε := (1_{B(ξ_0,ε)} + 1_{B(−ξ_0,ε)})/(2μ_Q(B(ξ_0,ε)))
(ξ_0 interior to Q) these functions converge to cos(ξ_0·u) uniformly on B̄(0,1); hence 1 and
2ε^{−2}(1 − cos(εu_i)) → u_i² lie in the closure in C(B̄(0,1)), and so does P(u) := 4|u|² − 2. By T4,
p_∞ := P(F_∞ ∈ E) ≥ P(‖F_∞ − P‖_∞ < 1) > 0.
By Portmanteau, P(F|_{B̄(0,1)} ∈ E) ≥ p_∞/2 =: p_1 for L ≥ L_1. By stationarity of F the same holds for the event
E_y := {F(y) < −1, min_{∂B(y,1)} F > 1}, for every y ∈ 𝕋_L.
(3) *Barriers.* If F_0(y) < 0 < min_{∂B(y,1)}F_0, then Z(F_0) has a component contained in B(y,1): the component of
{F_0 < 0} ∩ B(y,1) containing y has non-empty boundary inside the open ball, and the component of Z(F_0) through a
boundary point is connected, disjoint from ∂B(y,1) (where F_0 > 0), hence inside B(y,1). For y ∈ 3ℤ^m ∩ B(0,ρ−1)
the balls B(y,1) ⊂ B(0,ρ) are disjoint, so Y ≥ Σ_y 1{F_0(y) < 0 < min_{∂B(y,1)} F_0}.
(4) *Removing the bump.* F_0 = f − (ζ − s)aφ with f = F. Choose Z_0 with P(|ζ| > Z_0) ≤ p_1/2. On {|ζ| ≤ Z_0},
|(ζ−s)aφ| ≤ 2(Z_0+1)a ≤ 1/2 (φ ≤ 2 for L ≥ L_a(ρ)), so E_y ∩ {|ζ| ≤ Z_0} implies the barrier event for F_0.
Hence P(barrier at y) ≥ p_1 − p_1/2. Finally #(3ℤ^m ∩ B(0,ρ−1)) ≥ c_m ρ^m for ρ ≥ ρ_min. ∎

Note that Lemma 9 uses only the stationarity of f and its local limit in one unit ball; it does not use any property of
h beyond f = h + aζφ.

### 3.8 Choice of the constants; proof of Proposition 4 and of V1

By (3.2) and Lemmas 8, 9 (|B′ ∖ B(0,ρ)| ≤ Cρ^{m−1}, because ρ′ − ρ = r_0 + 3 is fixed):

  Ψ(t) − Ψ(s) ≤ Cρ^{m−1} + ε(M)|B_1|ρ^m + C(M+2)^m ρ^{m−1} + C(M+2)^{m+1}ρ^{m−1} − c_Y ρ^m.

Choose, in this order and depending only on m:
1. M with ε(M)|B_1| ≤ c_Y/4;
2. ρ ≥ ρ_min with C(1 + (M+2)^m + (M+2)^{m+1}) ρ^{m−1} ≤ (c_Y/4)ρ^m, (c_Y/2)ρ^m ≥ 1, and
   a = (6κ_+∫Φ²)^{−1/2} ≤ C_mρ^{−m/2} ≤ 1/(4(Z_0+1));
3. then a, T = M/a, S_0 (§3.2) are fixed, and L_0 ≥ max(L_1, L_a(ρ), S_0/π) with ρ′+1 < πL_0/2.

Then Ψ(t) − Ψ(s) ≤ −(c_Y/2)ρ^m ≤ −1, which is Proposition 4. By (3.1) and Lemma 3,
**Var N(f_L) ≥ (π/S_0)^m γ([−1,1]) γ([T,T+1]) L^m for all L ≥ L_0(m)**, for both cutoffs and every m ≥ 2. ∎

Why the plateau: with a Gaussian-shaped bump of height t the dominated region has radius ≈ (2 log t)^{1/2} while the
mean's gradient on its boundary is ≈ (2 log t)^{1/2}·O(1) and its Hessian larger still; the Kac–Rice constants in the
shell then grow with the radius and the boundary-versus-volume comparison has to be done with care. The plateau has
derivatives bounded independently of ρ, so the height M can be fixed first (making the interior density ε(M) small)
and the radius ρ second (making the shell negligible). The price is a tiny probability γ([T,T+1]), T ≍ Mρ^{m/2}, which
is allowed: the constants are not effective anyway.

### 3.9 Where the slow decay of K_L is handled

It is not handled, because it never enters:
- The decomposition (Lemma 1) is exact; positivity of I − a²TT* needs only the Gram matrix of the *bumps*, i.e. the
  autocorrelation A of the Schwartz profile Φ (Poisson summation, §3.2). K_L is never summed over the grid.
- Lemma 2 needs exact independence of ζ_n, g; no decorrelation estimate is used.
- Every estimate after the reduction is local: one-point Kac–Rice densities (T2–T3), which use only the one-point
  covariance of (h, ∇h, ∇²h) (bounded above, and below by (3/4)× that of F); one-ball barrier probabilities (local limit
  of k_L on B(0,2)); and the deterministic accounting (Lemmas 5–6). The global count N(F) enters only through the
  identity of components outside supp χ (Lemma 5(i)) and through the crossings of the tail path (Lemma 6), whose
  expected number is weighted by |ψ|, and ψ is rapidly decaying because Φ is.
- The long-range part of the covariance of f (and of h and g) only influences the joint law of distant regions; nothing
  in the proof involves two distant points. This is the essential asymmetry with the upper bound (item (3)), which is a
  two-point (decorrelation) statement and is where ‖K_L‖_{L¹} and the (log L)^m appear.

### 3.10 Remarks on the two cutoffs and on m = 2

The proof is identical for the cube and the ball, and for every m ≥ 2. Cutoff-dependent inputs: (i) supp Φ̂ ⊂ B(0,1/2),
so φ ∈ H_L for both; (ii) κ_± and λ_* (explicit, positive); (iii) the local limit k_∞ (sinc-product for the cube,
normalized Fourier transform of the ball indicator for the ball) and the full support of F_∞, which holds because μ_Q has
non-empty interior. For m = 2 the surgery and sphere lemmas specialize to: circles are born/die at extrema, two arcs are
reconnected at saddles; A_1 counts zeros of F_0 on a circle (≤ number of critical points on it). No part of the argument
uses the exact orthogonality of Dirichlet-kernel translates on the sampling grid (which holds for the cube and would give
an exact decomposition f = Σ_n f(c_n)K_L(·−c_n) with i.i.d. coefficients); I avoided it on purpose because those bumps
are sign-changing with 1/|u| tails, which would make ∫|ψ| in Lemma 8(c) grow like (log L)^m.

## 4. V2: nodal domains versus nodal components on 𝕋^m

**Claim.** Let h ∈ C^∞(𝕋^m), m ≥ 1, with 0 a regular value, N := N(h), V := V(h). Then N ≤ V ≤ N + 1, and both
V = N and V = N + 1 occur.

### 4.1 The adjacency graph

Z := Z(h) is a compact smooth hypersurface with components Γ_1, …, Γ_N. Since ∇h ≠ 0 on Z, each Γ has a collar
c: Γ × (−ε,ε) → 𝕋^m with h(c(x,r)) = r (flow of ∇h/|∇h|²). The half-collars c(Γ×(0,ε)) and c(Γ×(−ε,0)) are connected,
so they lie in single nodal domains Ω_+(Γ) ⊂ {h > 0} and Ω_−(Γ) ⊂ {h < 0}; in particular Ω_+(Γ) ≠ Ω_−(Γ). A nodal
domain Ω with a boundary point on Γ contains points of the collar near it, so Ω ∈ {Ω_+(Γ), Ω_−(Γ)}. If N ≥ 1 every
domain has non-empty boundary in Z, so V ≤ 2N < ∞; if N = 0 then V = 1.

Let 𝒢 be the multigraph with vertex set the nodal domains and, for each Γ, an edge joining Ω_+(Γ) and Ω_−(Γ).
𝒢 is connected: for a union 𝒜 of connected components of 𝒢, the set U_𝒜 := ⋃_{Ω∈𝒜} Ω ∪ ⋃_{Γ adjacent to 𝒜} Γ is open
(a point of Γ has the neighbourhood Ω_+(Γ) ∪ Γ ∪ Ω_−(Γ)), the U_𝒜 of different components are disjoint and cover 𝕋^m,
and 𝕋^m is connected. Hence **V ≤ N + 1**, and N − V + 1 = b_1(𝒢) := dim_{ℤ/2} of the cycle space of 𝒢.

### 4.2 b_1(𝒢) ≤ 1 (this gives N ≤ V)

(a) For each component Γ let w_Γ ∈ H¹(𝕋^m; ℤ/2) be the mod-2 Poincaré dual of [Γ] ∈ H_{m−1}(𝕋^m; ℤ/2). For every
closed curve γ transverse to Γ, ⟨w_Γ, [γ]⟩ = #(γ ∩ Γ) mod 2.
(b) If Γ ∩ Γ′ = ∅ then w_Γ ∪ w_{Γ′} = 0 (w_Γ is the image of a class of H¹(𝕋^m, 𝕋^m ∖ U) with U a tubular
neighbourhood of Γ; with disjoint neighbourhoods U, U′ the cup product lies in the image of
H²(𝕋^m, (𝕋^m∖U) ∪ (𝕋^m∖U′)) = H²(𝕋^m, 𝕋^m) = 0).
(c) H*(𝕋^m; ℤ/2) is the exterior algebra on H¹ = (ℤ/2)^m, so for α, β ∈ H¹, α ∪ β = α ∧ β = 0 iff α, β are linearly
dependent, i.e. α = 0, β = 0 or α = β. By (b), any two non-zero w_Γ are equal: W := span{w_Γ} has dim W ≤ 1.
(d) Fix a spanning tree of 𝒢 and its fundamental cycles c_1, …, c_b (b = b_1(𝒢)); each is a simple cycle
Ω_0 –Γ_1– Ω_1 – … –Γ_ℓ– Ω_0. Build a closed curve γ_i: inside each Ω_j (open, connected, hence path-connected) join the
entry and exit points, and cross each Γ_j of the cycle once along a collar segment. Then γ_i meets Z transversally,
exactly once on each Γ ∈ c_i and nowhere else, so ⟨w_Γ, [γ_i]⟩ = 1[Γ ∈ c_i]. The b × N matrix (1[Γ ∈ c_i]) has rank b
(the c_i are linearly independent), and its columns are the images of w_Γ ∈ W under the linear map
w ↦ (⟨w,[γ_i]⟩)_i, so its rank is ≤ dim W ≤ 1. Hence **b_1(𝒢) ≤ 1, i.e. N ≤ V**. ∎

(For m = 1 the same argument applies, H¹(𝕋¹;ℤ/2) being one-dimensional; directly, Z is a set of N points, N even, and
V = N if N ≥ 1, V = 1 if N = 0.)

On a closed orientable surface of genus g the same argument gives b_1(𝒢) ≤ g (disjoint curves span an isotropic
subspace), i.e. N ≤ V + g − 1; for general closed X it gives b_1(𝒢) ≤ max dimension of a subspace of H¹(X;ℤ/2) with
trivial cup products. On 𝕋^m that maximum is 1, which is why the sharp bound holds in every dimension.

### 4.3 Both values occur

- V = N + 1: h(x) = Σ_{ℓ=1}^m cos x_ℓ − (m − ½). Critical values of h lie in ℤ + ½, so 0 is regular; {h > 0} =
  {Σ(1 − cos x_ℓ) < ½} is star-shaped about 0 inside (−π/3, π/3)^m (each 1 − cos(r v_ℓ) increases in r there), so Z is
  one sphere, {h < 0} is connected: N = 1, V = 2.
- V = N: h(x) = sin x_1. Z = {x_1 = 0} ∪ {x_1 = π}, two (m−1)-tori; N = V = 2.
- For the random f_L (any L ≥ 1), both events have positive probability: both examples lie in H_L, the law of f_L has
  full support on the finite-dimensional space H_L, and the pair (N, V) is locally constant on the open set of h ∈ H_L
  with 0 a regular value (isotopy of the zero set under small C¹ perturbations).

### 4.4 Var V(f_L) ≥ c′_m L^m

Since 0 is a.s. a regular value of f_L (T1), V(f_L) = N(f_L) + β with β ∈ {0,1}, so
‖V − EV‖_{L²} ≥ ‖N − EN‖_{L²} − ‖β − Eβ‖_{L²} ≥ (c_m L^m)^{1/2} − ½, hence Var V(f_L) ≥ c_m L^m/2 for
L ≥ L′_0(m). **VALID.** Only |V − N| ≤ C_m is needed here; the bound −(m−1) ≤ V − N ≤ 1 of Rozenshein (§5) would
suffice as well.

## 5. V3: literature and novelty

Searches done (2026-12-21, 06:56–07:00 PT; web search engine, with the saved page texts searched for the relevant
statements):
1. "Nazarov Sodin Fluctuations in the number of nodal domains arXiv 2006.07730 abstract variance lower bound";
2. "variance number of nodal components random trigonometric polynomials torus lower bound";
3. "number of nodal domains versus number of nodal components torus … genus";
4. "Beliaev McAuley Muirhead Fluctuations of the number of excursion sets of planar Gaussian fields variance lower bound
   long-range";
5. "central limit theorem number of nodal components Gaussian random trigonometric polynomials torus dimension 2
   variance 2024 2025";
6. "variance number of connected components zero set Kostlan OR Bargmann-Fock OR band-limited lower bound positive power
   compact manifold".
I also used the bibliography of the problem sheet (NS16, NS20, BMM24, BMM25, McA26, NS09, Roz, DL22), which already
records searches of Dec. 6, 2026 of the 162 works citing NS16.

What is in print (as found):
- Nazarov–Sodin 2020 (J. Math. Phys. 61, 123302; arXiv:2006.07730): Var N(f_L) ≥ L^σ, σ > 0 unquantified, for
  *regular* Gaussian ensembles on the two-dimensional sphere 𝕊²(L): isometry-invariant, C^{3+} kernels, correlations
  decaying like (1+d)^{−γ}; and for random spherical harmonics (via ℝP²). Only m = 2 and only 𝕊²; the trigonometric
  ensembles on 𝕋^m are not covered (not isometry-invariant spherical ensembles; the torus is a different manifold).
- Beliaev–McAuley–Muirhead 2022 (Probab. Math. Phys. 3, 105–144; arXiv:1908.10708): planar stationary fields on ℝ²,
  counts in growing squares D_R; Var ≥ cR^α for excursion sets at levels in a neighbourhood of 0 and for level sets only
  when c′_LS(ℓ) ≠ 0 (for Bargmann–Fock: |ℓ| > 1.03). The nodal level for *level sets* (our N) is not covered, and the
  setting is Euclidean, not the torus.
- Beliaev–McAuley–Muirhead 2024/2025 and McAuley 2026: Euclidean fields with integrable (fast) decay; not the torus, and
  their decay assumptions fail for periodic fields.
- Rozenshein 2017 (IMRN; arXiv:1604.00638): arithmetic random waves on 𝕋^d, exponential concentration of N (upper
  bounds on fluctuations only); no lower bound on Var N. Nazarov–Sodin 2016 (the source) states the variance problem as
  open. 2012.10302: concentration for ARW/RSH/MRW in small balls (upper bounds).
- One-dimensional analogues (zeros of random trigonometric polynomials, m = 1): Granville–Wigman 2011 (Var ~ cL), Gass
  (arXiv:2103.08002), Ancona–Letendre (arXiv:2112.08247, all cumulants). These are m = 1 and count points, not
  components of hypersurfaces.

**Verdict on V1's novelty: NEW AS FAR AS WE CAN TELL**, both for the order L^m and for any positive power of L, for
m ≥ 2 and both cutoffs. (Limits of the search: web search engine plus the sheet's citation search; no systematic
OpenAlex/zbMATH pass of my own.)

**V2 in print?**
- V ≤ N + 1 and N ≤ V + m − 1 on 𝕋^m for smooth h with stable nodal set: **KNOWN**, Rozenshein 2017,
  Proposition 4.5(1) ("r − 1 ≤ k ≤ r + d − 1", k components, r domains; proof by Mayer–Vietoris, Appendix B.2).
- m = 2: Buckley–Wigman 2016 (arXiv:1511.04382, §1.2) state for 𝕋² that the two numbers "may differ by at most 1"
  (no proof given); the sharp N ≤ V ≤ N + 1 for m = 2 is the genus-one case of the classical surface argument
  (b_1 of the adjacency graph ≤ genus). I classify the m = 2 statement as **essentially known / folklore**.
- m ≥ 3, the sharp N ≤ V: **not found; NEW AS FAR AS WE CAN TELL** (Rozenshein's bound allows N − V up to m − 1). The
  proof (§4.2) is short; the key point is that H¹(𝕋^m; ℤ/2) has no two-dimensional subspace with trivial cup
  products.
- The consequence Var V(f_L) ≥ c′L^m is new together with V1 (it follows from V1 and either form of V2).

## 6. Comparison with the sheet's outline (the written proof itself was not read)

The sheet's "Proof in brief" describes, for **Kostlan's ensemble**, two mechanisms: (i) a decomposition into independent
bumps via Gershgorin, the first-order Hoeffding projection, a large bump cut off outside caps and switched back on along
a path, a deterministic accounting inequality with first-moment Kac–Rice bounds, and the Nazarov–Sodin local count;
(ii) a blinking-oval argument. My proof for the torus is of type (i), independently reconstructed, with these
torus-specific choices:
1. bumps are **periodized band-limited plateau profiles** Φ = 1_{B(0,ρ_1)} * η with supp Φ̂ ⊂ B(0,1/2), not kernel
   translates; their Gram matrix is computed exactly by Poisson summation (§3.2). Neither the Dirichlet kernel nor the
   ball kernel is ever summed over the grid;
2. the lower bound uses **two intervals** (Lemma 3: s ∈ [−1,1] versus t ∈ [T,T+1]) rather than a comparison with E N;
3. accounting (Lemma 5) with **no positivity event**: components inside the ball are bounded by a first-moment count of
   "u_1-extremal zeros" (A_2), whose density is exponentially small where the mean is ≥ (3/4)M; components crossing the
   sphere by critical points on the sphere (Lemma 7);
4. the tail of the bump, (1−χ)φ, is switched on along a path and paid for by the crossing count (Lemma 6, Kac–Rice
   weighted by |ψ|);
5. the local count (Lemma 9) uses barrier events for the stationary field f itself, conditioned on |ζ| ≤ Z_0, so no
   local limit of the non-stationary h is needed.
The coordinator (or an auditor allowed to read `constructor_A.md`) should check whether the written proof uses the
same decomposition and, if it uses kernel translates or the exact Dirichlet orthogonality for the cube, how it controls
the ∫|ψ| analogue of Lemma 8(c), which for sign-changing kernel translates with 1/|u| tails is of order (log L)^m.

## 7. Weakest points of this reconstruction (for the auditor)

1. **Standard tools cited, not reproved**: Bulinskaya-type genericity and the Kac–Rice formula for Gaussian fields
   with C^∞ paths (Azaïs–Wschebor 2009, Theorem 6.2, Propositions 6.5 and 6.11), Morse theory of
   cobordisms (Milnor) for Lemma 6, Jordan–Brouwer in Lemma 7, the Gaussian support theorem (Bogachev 3.6.1), and mod-2
   Poincaré duality/cup products on 𝕋^m in §4.2. All hypotheses are one-point non-degeneracy and smoothness, checked in
   §§3.5–3.6; the fields are Gaussian trigonometric polynomials plus smooth deterministic means.
2. **Lemma 6** (surgery count) is given at the level of a careful sketch: W is a cobordism, π|_W is Morse with exactly
   A_3 interior critical points, and each surgery changes the number of components by ≤ 1. Critical points at a common
   level are handled by T5 as stated (perturbation to distinct levels); an auditor may want this written out.
3. **Chart-wise Kac–Rice on the sphere** in Lemma 8(a) (bounded-distortion graph charts) is sketched, not computed;
   only an O(ρ^{m−1}) bound is needed, and any C·area bound suffices.
4. **Constants**: the order of choices (M, then ρ, then a, T, S_0, L_0) must be respected; c_m = (π/S_0)^m
   γ([−1,1]) γ([T,T+1]) is astronomically small and non-effective (p_∞ enters through Z_0 and c_Y). The brief allows
   non-effective constants.
5. **V3** relies on web searches plus the sheet's citation search, not on a fresh OpenAlex/zbMATH pass.
6. **V2 for m ≥ 3**: the cohomological step (c) uses that H*(𝕋^m;ℤ/2) is an exterior algebra (Künneth) and
   PD(Γ)∪PD(Γ′) = 0 for disjoint Γ, Γ′; both standard. No numerics were run for V2.

## 8. Numerics

None run (numerics are optional in the brief and would be evidence only; V1's order L^m is already supported by the
sheet's Monte Carlo values Var N/L² ≈ 0.13–0.16 (cube) and 0.09–0.10 (ball) on 𝕋²). I considered a grid check of
N ≤ V ≤ N+1 for m = 3 and dropped it: counting V by voxel clusters and N by a periodic marching-cubes mesh resolves
ambiguous cells by different rules, so disagreements would be discretization artifacts rather than evidence. The folder
`code_blind_A/` is empty.

Finished 2026-12-21 07:08 PT (level-1 blind reconstruction; started 06:40 PT).
