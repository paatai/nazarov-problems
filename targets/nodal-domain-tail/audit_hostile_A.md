Curated by Paata Ivanisvili

# Hostile audit A — target `nodal-domain-tail` (N093), file `constructor_A.md`

Audited file: md5 `1240c689eee06f8043f60b46ef891d68` (checked at 00:18 PT, 22 December 2026). No `blind_*` file was read. Own code: `code_audit_hostile_A/` (nothing was taken from `code_A/`).

**Version note.** `constructor_A.md` was changed at 00:28 PT, after I had read it; its md5 is now `3c48ec8473a1817fa73e933e8c186d62`. I compared the two versions line by line. Only the "Not claimed" line and three passages of Section 11 differ (context and status; a reference to the separate target `nodal-domain-bounded` was added). The statements, all proofs, the literature section and the proposed sheet text are identical. So the verdicts below hold for both versions. I have not audited `nodal-domain-bounded`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A, diameter: P{diam(G_0) > R} = R^{−η+o(1)} | **VALID** |
| Theorem A, volume: P{vol(G_0) > t} = t^{−η/(2−η)+o(1)} | **VALID** |
| Proposition C (lattice model, exact order k^{−η}) | **VALID** |
| Proposition B(i) (unit ball meets a domain of diameter ≥ R with probability ≥ 1/(4R)) | **VALID** (one line of proof missing, F2) |
| Proposition B(ii) (random plane wave) | **VALID** (interpretation to be corrected, F3) |
| Match with the question of N093 | partial answer to (b) for a degenerate subclass of the source's class; wording needs F1, F3–F6 |
| Novelty | new as far as I could find (§5) |

Overall: **VALID WITH FIXES.** I found no error in the mathematics. All fixes concern hypotheses that should be verified in the text, and wording that claims slightly too much.

## 2. Match with the question (attacked first)

**What the source asks.** I read Nazarov–Sodin, arXiv:1507.02017v1, §1.1 and Appendix C. F is any continuous translation-invariant Gaussian function on ℝ^m with (ρ1) ∫|λ|⁴dρ < ∞, (ρ2) no atoms, (ρ3) ρ not on a hyperplane; (ρ4) is used only for ν > 0. The sentence of §1.1.3 is about this whole class, in every dimension: they do not know how to prove P{vol(G_0) < ∞} = 1, "not mentioning any efficient tail estimate for its distribution".

**Are additive fields inside the class?** Yes, but this has to be proved, and the audited file does not address it. The spectral measure of g_1(x_1) + g_2(x_2) is ρ_1⊗δ_0 + δ_0⊗ρ_2, dρ_i = |q̂_i|²dλ. It is carried by the two coordinate axes.
- (ρ1): q_i″ ∈ L² gives a finite fourth moment. (ρ2): ρ_i is absolutely continuous. (ρ3): the two axes do not lie in one line.
- (ρ4) is *not* automatic: the source shows that a measure violating (ρ4) must be carried by a quadric, and calls such measures "very degenerate"; the two axes are the quadric λ_1λ_2 = 0. It does hold. Let λ_i ≠ 0 be an accumulation point of spt ρ_i (it exists, since spt ρ_i has positive measure). Cosines with three frequencies of spt ρ_i near λ_i approximate φ_i(x) = (1+κx²)cos(2πλ_ix) uniformly on bounded sets, by second divided differences in the frequency. For small κ > 0, φ_i(0) = 1 = max φ_i on [−a_i,a_i], a_i = 1/(2|λ_i|), and φ_i(±a_i) = −(1+κa_i²) < −1. So φ_1(x_1)+φ_2(x_2) is < 0 on the boundary of [−a_1,a_1]×[−a_2,a_2] and equals 2 at 0. (Checked numerically, `side_checks.py`. It also follows from criteria C.2 and C.3 of the source.)

**What is answered.** Part (b), in the strongest form (exact exponents), for planar additive fields with equal variances. Part (a) for these fields is Muirhead's theorem (2022), not new. These fields are degenerate members of the class: the covariance K_1(x_1)+K_2(x_2) does not tend to 0 along the axes, and only extreme values of two one-dimensional processes matter. The mechanism says nothing about fields whose covariance tends to 0.

**What stays open** (as far as this target is concerned). (a) and every upper bound in (b) for planar covariances that change sign and tend to 0, in particular the random plane wave; the exact exponents for positively correlated fields; additive fields with different variances; m ≥ 3 except the known negative results. Proposition B does not answer (a) or (b) for the plane wave: B(i) is not about G_0, and B(ii) bounds P{vol(G_0) > t} from below *including the value ∞*, while the sheet asks for P{t < vol(G_0) < ∞}.

## 3. Line-by-line check

**Section 3.** Lemmas 3.1 and 3.2 are correct. The exploration is monotone in M⁰ and depends only on T′ ≤ |t| ≤ T″.

**Section 4 (source of the exponent).** The exponent is *not* quoted from a theorem; it comes from an exact solution given in the file. Checked: (4.1), including the independence of the unseen marks at both ends and the first step with threshold 0; (4.2), by hand and numerically; Lemma 4.1(a),(b),(d) by hand; harmonicity (c) numerically for steps of I and of J at four states, 9 digits (`algebra.py`). Lemma 4.2: optional stopping is legitimate, because H is bounded before σ and the overshoot has a tail 4ℓ/x with η < 1. Lemma 4.3(a): the recursion uses disjoint position ranges, 4e^{−8}2^η < ½; (b): Mecke's formula and the insertion argument are correct. Lemma 4.4: the conditioning is correct; the marks of B^− at the ends of J are known only to exceed s_u < θΛ ≤ U°/2, those of A^− only to exceed V < θΛ.

**Section 5 (from the lattice/Poisson model to the fields).** There is no transfer from the lattice model; the fields are compared with the Poisson model directly. (5.2) is quoted correctly: Muirhead's Proposition 2.3, which refers to Leadbetter–Lindgren–Rootzén, Theorems 9.5.2 and 11.1.5; (H) implies K_i(t) = O(|t|^{−c}) for some c > 0, so K_i(t)log|t| → 0. The normalization E g_i′(0)² = 4π² gives exactly the intensity dt x^{−2}dx in the level coordinate. Lemma 5.1: the error has standard deviation O(R^{−ε(β−1/2)}), fine. Lemma 5.3: the exploration is an a.s. continuous functional of finitely many points of level ≥ ½; uniformity in T ∈ [R^{2ε},R] follows because T(R) is arbitrary; uniformity in h, x from monotonicity and finitely many dyadic values; C_1, c_1 do not depend on Λ, ε, because the limit does not. Hence the o(1) is a limit for a fixed field (R → ∞, then ε → 0, Λ → ∞); nothing uniform in q_i is claimed.

**Section 6.** Lemma 6.1: in (i) the independence of 𝓕_k and (φ_i)_{|t|≥T_k+r} is used correctly, with h = Z_k; η < ½ is needed and true. In (ii) the gap is handled by going back two scales; the four independence statements are correct because T_k − T_{k−1} ≫ r. The induction and Proposition 6.2 are correct.

**Section 7.** (7.1): the invariant "cross in the component of 0" is preserved also when the old maximum is higher than the new one. (7.2): correct; 0.89² · 2 > 1.58 > 1. The product formula: 𝖦_j is independent of all factors except 𝖥_{j−1}, 𝖥_j (and 𝖨), so the correction is O(R^{−ε}log R).

**Section 8 (volume exponent).** Lower bound: two crosses centred in Q = [0,T/2]² meet, so all good points of Q lie in one component; the first-moment argument E[v; v ≥ p|Q|/2] ≥ p|Q|/2 is correct and gives probability ≥ p/2 for volume ≥ pT²/8. Upper bound: the two arm events live on disjoint pieces of both noises if min(|x_1|,|x_2|) ≥ 4R^{2ε}; so P{x ∈ G_0} ≤ R^{o(1)}min(|x_1|,|x_2|)^{−2η}, integrable because 2η < 1; both terms balance at R = t^{1/(2−η)}. Correct.

**Section 9.** The transition matrix is correct. Independent test without any exploration rule: clusters found by graph search reproduce the exact law of the chain for k ≤ 12 (60 000 samples, all within two standard errors).

**Section 10.** (i) Duality and counting are correct. (ii) Non-degeneracy on the complex circle, the bound P(𝒜_q ≤ a) ≤ C_Na^N (count a^{−N}, density a^{21N/16}), and the averaging step are correct.

## 4. Numerics (own code)

| Test | Result |
|---|---|
| Poisson exploration simulated in space, L from 10² to 10⁶ (4·10⁵ runs) | P·L^η = 0.901, 0.900, 0.904, 0.902, 0.895 |
| Exact lattice chain, k^ηP(alive after k), k = 10³, 10⁴, 10⁵ | 1.3928, 1.3929, 1.3929 |
| Lattice cluster volume by labelling | tail slope 0.0848 (theory 0.0856); E\|C ∩ box\|/L^{2−2η} constant within noise |
| **Genuine Gaussian additive fields**, 45 realizations × 150 origins, K = e^{−2π²t²} | local slopes for R from 30 to 10⁴: 0.158, 0.150, 0.162, 0.156, 0.159 |
| Same, strongly sign-changing covariance cos(at)e^{−bt²} | 0.169, 0.167, 0.167, 0.157, 0.158 |

η = 0.1578. The last two rows test the statement of Theorem A itself, not the model.

## 5. Novelty

Read or searched: Muirhead 2022 (arXiv:2111.09059v2); Moseman–Winkler 2008 (author's version) and the papers citing it; Brightwell–Winkler, *Submodular percolation*, SIAM J. Discrete Math. 23 (2009), §8.5; Pete 2008; Muirhead–Rivera–Vanneuville 2023; Dewan–Muirhead 2023; arXiv listings for "coordinate percolation", "corner percolation", "additive Gaussian field(s)"; web searches for exponents of row-plus-column percolation. The citation index used for the other papers was not reachable tonight, so their citing works were checked only through web searches.
- The quotations are correct: Muirhead (§1.3) conjectures that the exponents differ from those of Bernoulli percolation "also … in the stationary case"; Pete's exponent is (5−√17)/4; Moseman–Winkler prove β = (3−√5)/2 for the *percolation probability* Θ(t) as t ↓ 1 in one quadrant.
- I found no exponent for the full plane and no exact exponent for a smooth planar Gaussian field. One gap in the search: E. Moseman's thesis (*The Combinatorics of Coordinate Percolation*, Dartmouth College, 2007) was not accessible; its public abstract speaks of positive orthants only.
- Proposition B(i) is standard; B(ii) is elementary, I did not find it stated.

**Novelty verdict:** Theorem A and the full-plane exponent are new as far as I can tell.

## 6. Required fixes (all minor)

- **F1.** State and prove that the fields of Theorem A satisfy (ρ1)–(ρ4) (argument in §2), and say that they are degenerate: spectral measure on two lines, covariance not tending to 0 along the axes.
- **F2.** B(i): add why (ρ1)–(ρ3) suffice. For a ≠ 0 in ℝ², (ρ3) gives Var⟨a,∇(F|_Π)⟩ = 4π²∫(a_1λ_1+a_2λ_2)²dρ > 0, so (F,∇F|_Π) is non-degenerate at every point, and F ∈ C^{1+α} for all α < 1 by (ρ1); Bulinskaya's lemma then applies in Q and on its sides.
- **F3.** B(ii), and wherever it is used: P{vol(G_0) > t} includes the value ∞, which is not excluded for the plane wave. So this is not a lower bound for P{t < vol(G_0) < ∞}.
- **F4.** Do not write "lower bounds for all fields" (status line, title of the sheet text). For general fields only B(i) is proved, and it concerns some domain near the origin, not G_0.
- **F5.** Section 11: delete "this is all that is known at level 0 for the plane wave" (for instance Muirhead–Rivera–Vanneuville 2023, Section 4.2, prove that a.s. the nodal set in a slab has no unbounded component, and in a half-plane none that meets its boundary). Replace "the only known class of smooth planar fields with sign-changing covariance for which G_0 is known to be bounded" (status line) by "the first such class (Muirhead 2022)"; the present version of Section 11 itself announces another class. Add "as far as we know" to "the first class … for which the exponents are known" and to "the first exact tail exponents".
- **F6.** Say "with equal variances" in every short form of Theorem A.
- **F7.** For Moseman–Winkler write "critical exponent of the percolation probability Θ(t) as t ↓ t_c". Either cite `LLR83` in the sheet text or drop the entry.

## 7. Wording I would accept on the sheet

```latex
\begin{quote}
\textbf{Partial result on (b): exact tail exponents for additive planar fields with equal variances; lower bounds for the random plane wave.}

Put $\eta=\frac12\bigl(5-\sqrt{13+4\sqrt5}\bigr)=0.15776\ldots$
\begin{itemize}
\item[(1)] Let $m=2$ and $F(x_1,x_2)=g_1(x_1)+g_2(x_2)$, where $g_i=q_i*W_i$ are independent stationary Gaussian processes of equal variance, $W_i$ white noise on $\R$, $q_i\in C^3$ and
$|q_i^{(j)}(t)|\le C(1+|t|)^{-\beta}$ for $j\le3$ and some $\beta>\frac12$. No sign condition is imposed; an example is $K_i(t)=\cos(t)e^{-t^2}$. Then
\[
\P\{\operatorname{diam}(G_0)>R\}=R^{-\eta+o(1)},\qquad\P\{\operatorname{vol}(G_0)>t\}=t^{-\eta/(2-\eta)+o(1)},\qquad\tfrac{\eta}{2-\eta}=0.0856\ldots
\]
These fields satisfy $(\rho1)$--$(\rho4)$, but they are degenerate: the spectral measure is carried by two lines, and the covariance $K_1(x_1)+K_2(x_2)$ does not tend to $0$ along the coordinate axes. The exponents differ from those of Bernoulli percolation ($\frac5{48}$ for the diameter).
\item[(2)] For the random plane wave, $\P\{\operatorname{diam}(G_0)>R\}\ge c_\varepsilon R^{-1-\varepsilon}$ and $\P\{\operatorname{vol}(G_0)>t\}\ge c_\varepsilon t^{-1-\varepsilon}$ for every $\varepsilon>0$; it is not excluded here that $G_0$ is unbounded with positive probability. For every centred stationary Gaussian field with $(\rho1)$--$(\rho3)$, $m\ge2$, the unit ball meets some nodal domain (not necessarily $G_0$) of diameter $\ge R$ with probability at least $1/(4R)$.
\end{itemize}
Still open in general: part (a), and upper bounds for the tail, for planar covariances that change sign and tend to $0$; in particular nothing of this kind is known for the random plane wave. Also open: the exact exponents for positively correlated fields; additive fields with different variances.
\end{quote}
```

The parts "Proof in brief" and "Novelty and credit" of the constructor's text are acceptable with F7. In the section on previous results, the bullet "What remains" should then read for (b): "the exact exponents for nonnegative planar covariances that tend to 0, and upper bounds for general planar covariances that tend to 0 and change sign, in particular for the random plane wave." (If `nodal-domain-bounded` is verified, both sentences must be harmonized with its result.) The literature status stays PARTIALLY SOLVED.

## 8. Optional remarks

1. The constant 1/(4R) in B(i) and the choice of B(ii) are not optimized; no change is needed.
2. For the lattice model in one quadrant the tail exponent at criticality is also (3−√5)/2 (top eigenvalue of the 2×2 matrix with rows (−1,1), (1,−2)); this supports the remark at the end of Section 9.

Completed on Tuesday 22 December 2026, 00:52 PT.
