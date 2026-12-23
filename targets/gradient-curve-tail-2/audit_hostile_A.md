Curated by Paata Ivanisvili

# Hostile audit A of N064 (target `gradient-curve-tail-2`)

Audited files: `constructor_A.md`, md5 9a73ba4e04f2f70a2e96b0846b9bf39b (checked), and Theorem 1⁺ of `constructor_A2.md`, md5 8e082e1d4fffb0b8bcb76e1fb02ffe3f. Also read: `MAIN_READY.txt`, the sheet N064, the N064 block of `catalog/recheck/sweep2_C1.md`, Nazarov–Sodin–Volberg [NSV] (arXiv v3: Section 1, Lemmas 2.4–2.6, Theorem 4.3, Section 7, Section 12). Not read: `blind_*`. Audit of 21–22 December 2026 (Pacific time). Scripts: `code_audit_A/`.

## 1. Verdict

| Claim | Verdict |
|---|---|
| (F1)–(F6), quoted facts | CORRECT, checked at the source (F5 and F4 also recomputed) |
| Lemma 1 (the good event), Lemma 2 | VALID |
| Step 1 (shallow part), Step 2 (deep curve of diameter ≥ R^{−12}) | VALID |
| Lemma 3, Lemma 4 (length bound) | VALID |
| Step 3 (tiny deep curve has length ≤ 1) | VALID |
| **Theorem 1:** P{ℓ_z > R} ≤ exp(−cR^{4/3}/(log R)³) | **VALID** |
| **Theorem 1⁺ (separate verdict, Section 4):** P{ℓ_z > R} ≤ exp(−cR^{4/3}/log R) | **VALID** |
| Corollary 2: Λ(R)/R → ∞ | VALID |
| Novelty | NEW AS FAR AS I CAN TELL |

**Overall: VALID, no mathematical fix required.** I tried to break every step and found no gap. The fixes below concern credit and wording.

## 2. Fixes (minor)
**W1 (credit, required).** The method of Lemma 4 (compare a gradient trajectory with the curve of minimal |∇f| on the fibres of f, then use the Cauchy–Crofton formula) should be cited to D. D'Acunto, K. Kurdyka, *Bounding the length of gradient trajectories*, Ann. Polon. Math. 127 (2021), 13–50, DOI 10.4064/ap200527-3-6. This is the published version of the preprint that the report mentions. The article in Bull. London Math. Soc. 38 (2006) is about linear projections restricted to algebraic sets. Their theorems are for polynomials, definable families and quasipolynomials (exponentials of linear forms), so Lemma 4, for log|P|−½|z|², is not literally contained in them.
**W2 (statement, recommended).** State Theorem 1⁺ (one logarithm) instead of Theorem 1; the proof is the same. The sweep report already announces this form, so the present report and the catalogue differ.
**W3 (optional).** In the proof of Lemma 4 the finiteness of the set of critical values is not needed: by Sard's theorem almost every v is a regular value, and "almost every" is what is used. In Section 8, item 5, "cost M²/log" should read M²/(log R)³.
**W4.** Section 10 lists more parts of [NSV] than were read; `constructor_A2.md` corrects this.

## 3. The proof, step by step
**(F3) and the start inside the square (attack 5).** Theorem 1.4 of [NSV]: Q(w,s) has side 2s; the probability that some gradient curve joins ∂Q(0,ϱ) and ∂Q(0,2ϱ) is ≤ Ce^{−cϱ(log ϱ)^{3/2}}, ϱ ≥ 1. With ϱ = R²/4 this is ≤ e^{−R^{3/2}}. Γ_0 starts at the centre, so if it leaves Q(0,R²/2) it contains an arc that joins the two boundaries. The use is correct. (F2) is Theorem 1.2, Lemma 7.2 and the compactness statement in Section 7 there.

**(F4) (attack 6).** div(−∇U) = 2, so the time-t map multiplies areas by e^{2t} and maps {z ∈ B(a): τ_z > t} onto B(a)∖{a}: area πe^{−2t}; mass transport and density 1/π of zeros give e^{−2t}. Simulation (10⁴ samples): P{τ_0 > t} = 0.369, 0.138, 0.0179 for t = ½, 1, 2 against 0.368, 0.135, 0.0183; Eℓ_0 = 0.785 ± 0.004 against π/4.

**Lemma 1 (attack 3).** (E3): X_w ≤ e^{2R−72} gives |G_w| ≤ e^{R} on |ζ| ≤ 6; P{|ζ_0(w)| < e^{−R²/2}} ≤ e^{−R²}; the sum over CR⁴ points is fine. (E5): on (E3), |G_p| ≤ e^{R+1/4} on |ζ| ≤ 1 for every p in the finer net, so |G_p'|+|G_p''| ≤ (2+8)e^{1/4}e^R < 13e^R on |ζ| ≤ ½. A close pair or a double zero near p gives |ζ_0(p)| ≤ δ_0e^{2R} and |ζ_1(p)| ≤ (½+1)δ_0e^{2R}. ζ_0(p), ζ_1(p) are coefficients of the same Gaussian entire function T_pf, hence independent; probability ≤ 4δ_0⁴e^{8R}; the net has CR⁴δ_0^{−2} points; total CR⁴e^{−2R^{3/2}+8R}. Correct. The net argument uses (E3) only as an intersection of events, which is legitimate.

**Lemma 2.** Number of zeros in D(w,3/2): ≤ (R+R²/2)/log 4 ≤ R². |h(0)| ≥ e^{−R²/2}(3/2)^{−n} ≥ e^{−R²}. Harnack constant (3/2+1)/(3/2−1) = 5; gradient bound (2/½)·10R² = 40R². (iii): r_0^{R²} = e^{−2R^{7/2}}, fine. (iv): |z−b||V| ≤ 2r_0e^{1.5R^{3/2}} = 2e^{−R^{3/2}/2}, so the flow is nearly radial in D(b,2r_0), and every trajectory that enters ends at b, with length ≤ (11/9)r_0. (v): (4e/R⁶)^{k/2} ≤ e^{−4k}. All correct.

**Step 1.** length(Γ_+)² ≤ τ_0(U(0)+M) ≤ 2Mτ_0, so τ_0 ≥ R²/(8M). Correct.

**Step 2 (attack 4).** E is a sub-arc of Γ'∪{a}, compact and connected, of diameter ≥ d/2: for any x ∈ Γ' some point of Γ'∪{a} has distance ≥ d/2 from x. Capacity ≥ d/8. p ≤ log(5/2)+log(8/d) = log(20/d) in D(0,2), p ≥ log(3.5/3) = 0.154 on |ζ| ≤ 1. The function log|G_w|−L+(M−1)p/P_0 is subharmonic in the open set D(0,2)∖E and bounded above; the boundary values are ≤ 0 on |ζ| = 2 and on E (|G_w| is continuous, p ≤ P_0 everywhere). The set need not be connected; the maximum principle holds in each component. So (5.1) holds. Coefficients: for k log k ≤ M', √k!e^{−M'} ≤ e^{−M'/2}; the number of k is ≥ M'/log M'; each event has probability ≤ e^{−M'}. The union bound runs over the fixed net 𝒩 only, not over curves. Ransford's book: the theorem numbers 5.3.2 (capacity ≥ diameter/4 for connected sets) and 3.3.4 (Frostman) are right.

**Lemma 3.** ∫∫# = 2ℋ¹, at most n points on almost every line, parameter interval of length 2d: ℋ¹ ≤ πnd. Correct.

**Lemma 4 (attack 1).** *Degrees:* g = |Q|²/|P|², ∂g has numerator of degree ≤ 4N+1 over |P|⁴, ∂u has numerator of degree ≤ 2N+1 over |P|²; J̃ has degree ≤ 6N+2. *Existence of the minimum:* {z ∈ D: u = v} is compact because u → −∞ at zeros of P. *Boundary:* if z_v ∈ ∂D, then z_v ∈ Y by definition. *Interior:* for a regular value v the level set is a smooth curve near z_v and ∇g ∥ ∇u there. *Coarea:* the weight 1/|∇u| is finite on Y, |∂_{tan}u| ≤ |∇u|, and arcs of Y on which u is constant contribute 0. 1/μ(v) is one term of the sum for almost every v; μ is lower semicontinuous, so the integral is defined. *Non-degeneracy:* J̃ has coefficients polynomial in (Re ζ_k, Im ζ_k); for P = z−1 a symbolic computation gives J̃ = 4y((x−1)²+y²)(x²+y²−x−1) ≢ 0, while J̃ ≡ 0 for P = z^k, so the hypothesis is needed and holds almost surely. *Numerics:* for 24 random polynomials (N = 3, 6, 10, 16; d = 0.3, 1): longest arc of a trajectory in D ≤ ∫dv/μ(v) ≤ ℋ¹(Y) ≤ 6π(N+1)d+2πd in all cases.

**Step 3 (attack 2).** Γ'' stays at distance ≥ r_0 from all zeros by Lemma 2(iv), since Γ' ends at a. *Order of parameters:* errors e^{−1.9N}, threshold κ = e^{−N/2}, Hessian e^{5R⁴}, N ≥ R^{10}: e^{−1.9N} ≪ κ² e^{−5R⁴} and κR² ≪ 1. *Injectivity:* if u, u' ∈ I_3 and V(u) = V(u'), then |u−u'| ≤ 2e^{−1.9N}; |∇U|² changes by at most 4e^{5R⁴−1.9N} ≤ ¾κ² between them (|d|∇U|²/du| ≤ 2‖Hess U‖), so V' ≥ ½ on the whole interval between them, which lies in I. Correct. *Slow part:* ∫_{|∇U|≤κ}|∇U|dτ ≤ κτ_0. *Fast part:* change of variables v = V(u), |∇U_N| ≤ 2|∇U|, and |∇U_N(z(u))| ≥ μ(V(u)) because z(u) ∈ D. Total ≤ 2r_0+κR²+400(N+1)R^{−12} → 0. Correct.

**Conclusion.** If ℓ_0 > R on 𝒢, then length(Γ_+) ≥ R/2, or length(Γ') > R/2 > 1 and then diam Γ' ≥ d. The four terms add up as stated.

## 4. Theorem 1⁺ (one logarithm): separate check and verdict
Claim (`constructor_A2.md`): the same proof with M = R^{2/3}log R gives P{ℓ_z > R} ≤ exp(−cR^{4/3}/log R).

I went through the proof again with this M.
- *Where M occurs.* Only in the definition of Γ_+ and Γ', in Step 1, in Step 2 and in the last sum. The parameters d, N, δ_0, r_0, κ, the net, (E1)–(E6), Lemmas 1–4 and Step 3 do not contain M. Step 3 uses of Γ' only that it is the final piece of the trajectory and has diameter < d.
- *Step 1.* τ_0 ≥ R²/(8M) = R^{4/3}/(8 log R): probability exp(−R^{4/3}/(4 log R)). P{U(0) > M} = exp(−e^{2M}).
- *Step 2.* 2M' = 0.15(M−1)/log(20R^{12}). As log(20R^{12}) lies between 12 log R and 13 log R for R ≥ 20, c_1R^{2/3} ≤ M' ≤ R^{2/3} for large R. So M'²/log M' ≥ c_1²R^{4/3}/log R. The factor CR⁴ and the term exp(−½e^{2M'−8}) are harmless.
- *Sum.* Ce^{−R^{3/2}}+exp(−R^{4/3}/(4 log R))+exp(−e^{2M})+exp(−c_2R^{4/3}/log R) ≤ exp(−cR^{4/3}/log R).
- *Is the choice optimal for this proof?* For M = R^{2/3}(log R)^α the two costs are R^{4/3}(log R)^{−α} and R^{4/3}(log R)^{2α−3}; they balance at α = 1. The last logarithm comes from log(1/d), with d a negative power of R, and stays in this method.

**Verdict on Theorem 1⁺: VALID.** This is one complete check. I have not read the blind reconstruction, so I cannot say whether the other reader has this form.

## 5. Consistency, match, novelty (attacks 7, 8, 9)
*Consistency.* No conflict with the project's lower bound P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}), with exp(−Θ(R^{8/5})) for the distance to the sink, or with the remark on the sheet that the older route cannot beat e^{−4R}: that route used one deep point, this one uses a deep continuum. In the simulation −log P{ℓ_0 > R} = 1.3, 3.3, 6.0, 8.1 for R = 1, 1.5, 2, 2.5 (small R; no evidence about the exponent).

*Match.* Question 12.2 of [NSV] asks for the order of decay of P{ℓ_z > R}. This is a partial answer. It settles the sentence of the sheet "What is missing is a superlinear lower bound: is Λ(R)/R → ∞?": yes. The exact order stays open, between R^{4/3}/log R and R^{3/2}(log R)^{1/4}. The bound covers the length from z to the zero a_z, as in the question.

*Searches (21 December 2026).* Metadata (titles, abstracts) of the DOI registry that contains arXiv and other preprint servers: "gradient curve" with "Gaussian entire" gives one item, on numbers of neighbouring basins (10.5281/zenodo.25026503, December 2026), nothing on lengths; titles of all 32 works in OpenAlex with "Gaussian entire function" in title or abstract; web searches for lengths of steepest descent lines of random fields and gravitational allocation. No result on ℓ_z was found. *Verdict:* new as far as I can tell. The combination (travel time, two-constants theorem with small-ball bound for Taylor coefficients, talweg bound after polynomial approximation) is elementary, and the last ingredient seems new in this subject.

## 6. Wording I accept for the sheet
```latex
\textbf{Upper bound for the tail (third pass).} There are absolute constants $c>0$ and $R_0$ such that
\[
\mathbb P\{\ell_z>R\}\le\exp\Bigl(-\frac{c\,R^{4/3}}{\log R}\Bigr)\qquad(R\ge R_0),
\]
so $\Lambda(R)/R\to\infty$, and $cR^{4/3}/\log R\le\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$ for large $R$.

\emph{Proof in brief.} Put $M=R^{2/3}\log R$. If the part of the curve on which $U>-M$ is longer than $R/2$, then by the Cauchy--Schwarz
inequality the travel time is at least $cR^2/M=cR^{4/3}/\log R$, which has probability $\exp(-cR^{4/3}/\log R)$. Otherwise a connected curve of
length at least $R/2$ lies in $\{U\le-M\}$. If its diameter is at least $R^{-12}$, the two-constants theorem gives $U\le-cM/\log R=-cR^{2/3}$ on
a disc of radius $1$ (off a negligible event), so that about $R^{2/3}/\log R$ Taylor coefficients of a translate of $f$ are at most
$e^{-cR^{2/3}}$; this has probability at most $\exp(-cR^{4/3}/\log R)$. If the diameter is smaller, the length is at most $1$, off an event of probability $e^{-R^{3/2}}$: after
replacing $f$ by its Taylor polynomial of degree $R^{10}$, the length is controlled by the length of the algebraic curve on which $|\nabla U|$
is minimal along the level lines of $U$ (method of D'Acunto and Kurdyka), and Crofton's formula and B\'ezout's theorem apply.

\emph{Still open:} the exact order of $\Lambda(R)$; heuristically $R^{3/2+o(1)}$.
```
If the sheet states the weaker form with (log R)³, put M = R^{2/3} as in Section 12 of `constructor_A.md`; that text is also correct.
