# Hostile audit of constructor C (third pass), N053 / P094-Q1

Status: FINAL.

Inputs read in full: `constructor_C.md` (version 8, 1543 lines), `code_C/` (three scripts and their outputs),
`paper/ad-regular-zbar-kernel/main.tex` (statements, lemmas and proofs of Theorems A, B, B∞, credits, open problems),
`AUDIT.md`, `NOTE.md`. The blind reconstruction of this pass was not read. Scratch work is in `code_hostile_C/`
(scripts plus `.txt`/`.out` outputs, all single-threaded at `nice -n 10`). No git writes; no constructor file edited.

**Bottom line.** No fatal or serious error found. Every theorem survives. The most substantive defect is a quantifier
error in Lemma F.3 (§11A): it is stated "for every backward path", but its proof works only for paths with infinitely
many special letters. Restricting to those paths repairs it locally, and Lemma 11.5′ needs only those paths (finding m1).
The numerics are confirmed by an independent 40-digit method, and every claimed error bar holds.

---

## 1. Verdict table

| Item | Verdict |
|---|---|
| Lemma 3.1 (OSC measure facts, AD-regularity) | VALID (cosmetic m8) |
| Lemma 3.2 (PU, total disconnectedness, not in finitely many lines) | VALID (credit Mat82, m7) |
| Lemma 3.3 (good words, margins, E∖E_v ⊂ ℂ∖S_v(O)) | VALID |
| Lemmas 3.4, 3.5 ((KF), C¹/oscillation bounds, ball comparison) | VALID |
| Lemma 4.1 (twisted CM criterion under OSC) | VALID |
| §5: Lemmas 5.1–5.5, Prop. 5.6 (cones may touch E outside O; local rigidity) | VALID |
| §6: Lemmas 6.1, 6.2, Cor. 6.3 | VALID |
| §7: induced first-return system, Lemmas 7.1–7.4 | VALID |
| §8 (infinite G, averaging, MMV96) | VALID |
| Theorem C.1, C.2, C.3 | VALID |
| "Among OSC self-similar 1-sets, T_K bounded iff E lies in a line" | VALID |
| Theorem D (blow-up principle, linear growth only) | VALID |
| (M1)–(M5); Corollaries D′, D″, D‴ | VALID |
| Theorem C-GD (§9A) | VALID WITH FIXES (wording, m9) |
| Lemma 11.0 (uniformly SSC Moran 1-sets never collinear; w_* > 0) | VALID |
| Lemma 11.1 (uniform cylinder bounds over Ω) | VALID |
| Natural extension and skew product (𝔛, 𝔐, T̂) | VALID |
| Lemma 11.2 (non-stationary Livšic) | VALID |
| Lemma 11.2E (random Bernoulli shift over ergodic base is ergodic) | VALID |
| Lemmas 11.3, 11.4, 11.5 | VALID |
| **Theorem E** | **VALID** |
| Lemma F.0 | VALID WITH FIXES (m4, m5, m6) |
| Lemma F.1 | VALID |
| Lemma F.2 | VALID WITH FIXES (constant and notation, m2, m3) |
| Lemma F.3 | VALID WITH FIXES (scope: special paths only, m1) |
| Lemma F.4 | VALID WITH FIXES (write out the sketch, m4) |
| Lemma 11.5′ (Cartan discreteness, touching) | VALID WITH FIXES (state for special paths, m1) |
| **Theorem F** | **VALID WITH FIXES** (m1–m6, all local) |
| §10 numerics T4 / T4R and their labels | VALID (independently confirmed; label wording m10) |

---

## 2. Findings by severity

### Fatal
None.

### Serious
None.

### Minor (each with an exact fix)

**m1 (the only finding touching the proof of a [proved] statement). Lemma F.3, proof of Theorem F, Lemma 11.5′.**
F.3 (lines 1399–1400) asserts Ĝ_c(x) = −(h_1(x) − h_1(z_0)) on Y_1 "for every backward path c". The proof lets n → ∞
"through special times", meaning levels n with c_n = j_{ζ_{1−n}}: only there is A_n x ∈ Y_{1−n}, where h_{1−n} is
defined and (F.1) applies. A backward path with only finitely many special letters has no such sequence. Splitting at
its last special time m leaves the cone field of a non-special tail evaluated on Y_{1−m}, and nothing identifies that
with an h-difference. So F.3 is unproved for such paths. The proof of Theorem F (line 1424) then quotes F.3 "for all
backward paths c, c′", and Lemma 11.5′ is stated for all paths. (In §11, line 1272, "all backward paths" is correct,
because there (11.1) holds for every first-level letter.)
*Fix.* (i) In §11A, define 𝒫_s(η̂) as the set of admissible backward paths with c_n = j_{ζ_{1−n}} for infinitely many n.
It is non-empty and closed under changing finitely many entries. (ii) State F.3 for c ∈ 𝒫_s(η̂); the proof is then
verbatim, since at special times (F.1) with w = c_n⋯c_1 gives h_{1−n}(A_n x) = Ψ_{c_n⋯c_1}(A_n x) + ε h_1(x) directly.
(iii) State Lemma 11.5′ as "the cones ν_c, c ∈ 𝒫_s(η̂), are not all equal", and in its step (1) (line 1254) choose all
entries of c other than levels l_1, l_2, l_2 − 1 to be special letters; the swapped path c′ is then also in 𝒫_s. A
transition element A_n^{-1}A′_n depends only on c|n and c′|n, so every element of Γ arises from a pair with a common
special tail. Hence the hypothesis "all ν_c equal on 𝒫_s" still makes all of Γ act on the cone, and steps (2), (3),
Case 1 and Case 2 are unchanged. (iv) In the proof of Theorem F, write "for all c, c′ ∈ 𝒫_s(η̂)". I checked (i)–(iv);
with them Theorem F holds. §7 (Theorem C) and §11 (Theorem E) are unaffected: §7 uses periodic paths made of return
words, and in §11, (11.1) holds for every first-level letter.

**m2. F.2, uniform Lipschitz bound (line 1361; lines 1383–1386).** The mean-value step needs the gradient along the
segment [A_n x, A_n x′], whose length is ≤ ρ_nη_0/2. Along it the margin is only ρ_nη_0/2, so the stated tail bound
∫_{|a|≥t}|a|^{−2}dμ ≤ 4A/t gives C_K·4A/(ρ_nη_0/2) = 8C_K A/(ρ_nη_0), not the 4C_K A/(ρ_nη_0) written. (The
written constant is recovered if A bounds balls with arbitrary centres, since then the sharp layer-cake bound is 2A/t.)
*Fix:* set L = max(8C_K A, 4B_0)/η_0, which is safe in either normalisation of A. Nothing downstream uses the value.

**m3. F.2 notation (lines 1370–1371 and 1390); Lemma 11.2 Step 4 (line 1097).** τ is the map on 𝔜 in Lemma 11.2 and the
first-return time in F.2, and F.2's Step 4 then uses "(𝔜, τ)". *Fix:* rename the return time to n_Y (or the map on 𝔜
to τ_𝔜). Also cite Kakutani's induced-transformation theorem, rather than Kac, for invariance of 𝔐|_Y under T̂_Y.

**m4. F.0(iii) and F.4 (local AD-regularity, PU, finiteness of length) are sketches.** *Fix: write out:*
- each layer piece of A_n^{-1}(E_{ζ_{1−n}}) is a similar copy, of ratio ≥ r_min times the layer scale, of some
  cylinder E^{ζ'}_v with ζ′ ∈ Ω;
- for a layer point y and s below the layer scale, rescaled (M3) gives ν_c(B(y,s)) ≥ s/A; the lower bound passes to
  limit points p ∈ X because B(y, s/2) ⊂ B(p, s) for |p − y| < s/2;
- the upper bound is (a); together with the lower bound, H¹|_X ≤ C(ν_c + ν_{c′})|_X (Mattila Thm 6.9), so compact
  subsets of X have finite length;
- PU: at every p ∈ X and every small s, there is a layer point y with |p − y| < s/100 whose cylinder of size ≈ s has width
  ≳ w_Ω s, and the argument of F.0(iv) applies verbatim.

**m5. F.0(iv) (lines 1336–1337), F.4 (lines 1417–1418), §1 (lines 128–129).** "A non-degenerate continuum of finite
length is rectifiable" is cited to Falconer GFS Lemma 3.12 and Theorem 3.14. In Lemma 3.2 (lines 248–251) the
constructor itself flags the Falconer numbers as "from memory", cites "Lemma 3.2" there, and avoids them. The fact is
true; only the citation is unreliable. *Fix:* use the projection argument of Lemma 3.2, which is already proved and
cited (Besicovitch–Federer, Mattila Thm 18.1). Every projection of a compact connected set with two points p ≠ q, onto
a direction that separates them, is a non-degenerate interval, so a continuum of finite length is not PU. This needs
only H¹(continuum) < ∞, which m4 supplies for X.

**m6. §1 (lines 121–123), F.0(iv) (line 1336).** The general Radon-measure form "σ(A) = 0 ⇒ Θ^{*m}(σ,x) = 0 for
H^m-a.e. x ∈ A" is attributed to Mattila Thm 6.2(2). That theorem is the special case σ = H^m|_B for H^m-measurable B
of finite measure, which is the only case used (σ = H¹|_{E∖F}). The general form is the density comparison theorem
(Mattila Thm 6.9(2), applied to A_λ = {x ∈ A: Θ^{*m}(σ,x) ≥ λ}: λH^m(A_λ) ≤ σ(A_λ) = 0). *Fix:* state the special
case as Thm 6.2(2), or cite Thm 6.9(2) for the general form.

**m7. Lemma 3.2.** Pure unrectifiability of non-collinear OSC self-similar 1-sets is Mattila 1982 (the paper's [Mat82];
restated as CU15 Thm 3.2). *Fix:* add "due to [Mat82]" next to the verbatim use of `lem:pu`, as the paper's credits
paragraph does.

**m8. §3, bounded O (lines 183–184).** Replacing O by O ∩ B(0,R) must keep the SOSC. *Fix:* take
R > max_j |b_j|/(1 − r_j) strictly. Then E ⊂ B̄(0, max_j|b_j|/(1−r_j)) ⊂ B(0,R), so O ∩ B(0,R) ∩ E = O ∩ E ≠ ∅.

**m9. §9A (Theorem C-GD), wording only.**
- (ix), line 900: the sentence "…abelian and infinite, and contains a rotation L_c of infinite order" is the
  contradiction, not a conclusion. Rewrite it: a finitely generated infinite abelian group has an element of infinite
  order, which lies in the cycle semigroup (= G_1), contradicting the assumption.
- (x), lines 827 and 902–905: the proof covers only unboundedness (parts 1–2) for unions of vertex sets, by
  restriction to E_{v_1}, v_1 ∈ V′. Either write "parts 1–2", or add: apply the theorem with base vertex v for each
  v ∈ V′. By (ii), no E_v lies in a line. G_v is conjugate to G_{v_1} by the linear part of a path from v_1 to v, so
  it is finite exactly when G_{v_1} is. Part 3 then holds λ_v-a.e. on each E_v, hence μ′-a.e.
- (vii): add one sentence saying the vector kernel (k∘g)_{g∈G_1} is twisted only along cycles at v_1, and that (KF),
  transport and Lemma 4.1 are used only with cycles (single edges may have L_e ∉ G_1). As written the proof is correct.

**m10. §0/§10/§13 labels.**
- "[numerical, certified]": the bounds exclude floating-point rounding. *Fix:* "[numerical: discretisation error
  rigorously bounded, rounding not bounded; confirmed independently at 40 digits (audit_hostile_C)]".
- Line 934, "(The corner 0 is a touching point: S_1(0) ∈ E_0.)": 0 lies only in E_0. The touching point is
  S_1(0) = S_0(1+i) = (1+i)/4. Reword as "the corner S_1(0) of E_1 is the touching point".

**Withdrawn after checking (not defects).** Corollary 6.3 does not need an extra hypothesis n ≥ |u_0|: with
y_1, y_2 ∈ E_{u_0} we have |y_1 − y_2| ≤ r_{u_0}D ≤ r_max^{|u_0|}D, so r_max^n D < |y_1 − y_2|/2 already forces
n > |u_0|.

---

## 3. What was checked on the priority items

**Theorem E and Lemmas 11.0–11.5 (priority 1).**
- *Lemma 11.0.* An open segment between nearest points of two sibling sub-cylinders misses E_ζ. This gives
  H¹(E_ζ ∩ B(x,s_n)) ≤ (1 − δ/(2(D+δ)))·2s_n with s_n → 0 at every x, contradicting Lebesgue density in a line.
  w_* > 0 follows from compactness and Hausdorff continuity.
- *Lemma 11.1.* Uses only that ζ ∈ Ω (prefixes recur in ω), (M4) continuity, the margins of (M1) and independence of
  disjoint coding windows. No recurrence or minimality of ω is used.
- *Natural extension and skew product.* Ω̂ is non-empty and compact; m̂ is consistent and ergodic iff m is; 𝔛 is closed
  (Hausdorff continuity of η̂ ↦ E_{ζ_1}); η̂ ↦ μ_{ζ_1} is weak-* continuous, so 𝔐 is Borel; T̂-invariance follows from
  (M2); (Φ_c)_*𝔐 ≪ 𝔐 with explicit density.
- *Lemma 11.2.* Step 2: the Cesàro means h_N of the bounded sums Ŝ_n satisfy h_N − F − Ûh_N = −N^{−1}ÛŜ_N, of sup norm
  ≤ B_0/N. Û is weak-* continuous (its predual is the transfer operator), so a weak-* limit point satisfies
  h = F + Ûh. Step 3: branches of F are L_*/r_j-Lipschitz, and the geometric sum gives L = L_*/(1 − r_max).
  Step 4: Lusin's theorem on compact 𝔛; τ on 𝔜 preserves the product measure; Birkhoff frequencies > 1/2 for x and x′
  under a common c force infinitely many common good times; fibre distance ≤ r_max^n D. Step 5: countably many null
  sets, and supp μ_{ζ_k} = E_{ζ_k}.
- *Lemma 11.2E.* Conditional independence of disjoint windows gives ∫f_M(f_M∘τ^n) = ∫g_M(g_M∘σ̂^{−n}); g is
  σ̂-invariant and hence constant. Correct, and no mixing of the base is needed.
- *Lemma 11.3.* The substitution y = A_n y′, homogeneity −1 and the twist give the rescaled identity. The error is
  ≤ Lρ_nD; dominated convergence uses (a) and the δ-gap (b).
- *Lemma 11.4.* Lowest-order Taylor polynomial along cylinder blow-ups with ζ_{n+1} → ζ′ ∈ Ω; its zero set is finitely
  many lines, contradicting (i). Sum theorem: dim X = 0 and HW41 make U connected. lem:Pfield and lem:R apply (X has
  empty interior and contains no line).
- *Lemma 11.5.* (1) The pigeonhole swap gives isometries moving E^{(0)} by ≥ δ/ρ_{l_2}. (2) The isometric
  self-embedding is onto; the symmetry group is finite, otherwise it contains SO(2) and E^{(0)} contains a circle.
  (3) Commutators of rotations with distinct centres are non-trivial translations. Case 1: conjugation shrinks a
  translation, and the closed non-discrete subgroup of ℝ² contains a line. Case 2: linear growth forces translation rank
  1, so linear parts are ±1, which gives at most four parallel lines, a strip, and width ρ_nW_0 → 0, contradicting w_Ω.
  The second (Cartan) proof of (2) is also correct.
- *Theorem E assembly.* It holds for any ω: only Ω ≠ ∅, some ergodic m on Ω and Lemma 11.1 are used. Uniformity:
  A, δ, C_osc, B_0, L, w_* depend only on the finite pattern family and on Θ.

**Theorem F (priority 2).**
- Block grouping: the grouped ω-limit set, ungrouped, lies in Ω, so (F3) passes.
- F.0(ii): special letters occur a.s.; μ(S_u(∂O)) = 0 gives an injective coding mod 0.
- F.0(iv) argument: with Mattila Thm 15.19 and the Thm 6.2 consequence, the logic is right.
- F.1: annulus errors ≤ 1/η_0 each; independence of "u followed by a special letter".
- F.2: induced sums are bounded because only special-time sums occur; Φ_c(Y) ⊂ Y exactly when c_n is special; Step 4
  frequencies p_s − 2ε > 0.
- 11.5′(b′): pieces A_n^{-1}S_v(Ō) miss O.
- 11.5′(1): margin r_minη_0 between S^a_j(O) and S^a_i(Ō).
- Cartan for Isom(ℝ²): its one-parameter subgroups are translations or rotations; an arc in E^{(0)} ∩ O contradicts PU.
- The only defect is m1 (scope), plus wording m2–m6.

**Theorem C (priority 3).**
- Schief: OSC ⇒ SOSC.
- E ∖ E_v ⊂ ℂ ∖ S_v(O).
- Margins r_v dist(S_v^{-1}p, ℂ∖O).
- (KF) under null overlaps.
- Lemma 4.1: annuli, transport, `lem:blocks`.
- Cones: identity 𝒫k = Q_k(∂)δ; support rigidity on X with empty interior and no line.
- §7: unbordered u_0 makes return words i.i.d.; Lipschitz branches L_*/r_w; bounded induced sums; Livšic on Z.
- "Bounded iff collinear": on ℓ = e^{iθ}ℝ, K(e^{iθ}t) = e^{−3iθ}/t, a multiple of the Hilbert kernel, which is
  bounded on L²(H¹|_E) for every E ⊂ ℓ; the converse is C.1.

**Theorem C-GD, Theorem D (priority 4).**
- C-GD: Perron argument h = Ah; Markov measure; strong Markov property for i.i.d. return cycles; the prefix property
  in (v); finite generation of subgroups of finitely generated virtually abelian groups in (ix).
- Theorem D, Step 3: linear growth plus the Besicovitch maximal function suffices to pass between sharp and smooth
  truncations.
- Theorem D, Step 4: weak convergence of (ψμ_i)^{⊗2} and uniform convergence of (k_i)_{φ,ε}; lower semicontinuity
  on open balls.
- Corollaries D′ (V = δ-neighbourhood of Q; (M1) moves the other pieces out), D″ (Lebesgue point plus visits to [u_0])
  and D‴ (full support plus Birkhoff gives a dense orbit a.s.) are correct.

---

## 4. Numerics (§10), rerun and independent check

All runs single-threaded (`OMP_NUM_THREADS=1`), `nice -n 10`, total under 15 s.
- *Rerun.* Copies of `touching_T4.py`, `touching_T4R.py` and `crosscheck_T4.py` in `code_hostile_C/` reproduce the
  constructor's three output files exactly, timing lines aside (`rerun_*.out`, `touching_T4*.txt`, `crosscheck_T4.txt`).
- *Independent method* (`multipole_check.py`, output `multipole_check.txt`). Exact self-similar moment recursion for
  M_{n,0}, M_{n,1}, a multipole expansion of K and C on cylinders with q ≤ 0.4, and N = 70 terms in 40-digit mpmath,
  with rigorous truncation bounds (≤ 10⁻²⁷). It recomputes all 18 tabulated values (T4: 1, 10, 12, 13, 110, 101, 132,
  0, 2, 3; T4R: 11, 101, 110, 112, 113, 121, 131, 011).
- *Error bars* (`compare_bounds.py`, output `compare_bounds.txt`). The full-precision constructor values differ from the
  40-digit values by at most 0.31 × the claimed bound, for both Φ_K and Φ_C. Every claimed bound holds.
- *Identities* (exact to ≤ 10⁻³⁹):
  - T4: Φ(110) = Φ(101), Φ(11) = 2Φ(1), Φ(1111) = 4Φ(1).
  - T4R: Φ_K(11) = Φ_K(1111) = 0, Φ(101) = −Φ(110), Φ(011) = Φ(110), Φ(121) = −Φ(112), Φ(131) = −Φ(113).
- *Labels.*
  - fix S_1 = (1+i)/3 on T4 and (2/5)(1+i) on T4R.
  - On T4R, 101 is a homothety word (L_{101} = (−1)(1)(−1) = 1) with x_{101} = (10/21)(1+i) ∈ O; it is good, and
    |Φ_K(101)| = 0.2523 exceeds the bound by 10⁹.
  - W_K = W_id on T4R, since the half-turn twists K by −1 (K(−ζ) = −K(ζ)).
- *CU15 Theorem 4.1, checked against the arXiv text.* Its hypotheses are:
  - S_i = τ_{q_i}∘δ_{r_i} (rotation-free) with OSC;
  - an s-homogeneous kernel in the sense of CU15 Def. 2.1, k(x,y) = Ω(x^{−1}y)/d(x,y)^s with Ω real, continuous,
    0-homogeneous and not identically zero;
  - a periodic point x_w in an SOSC open set with ∫_{C∖C_w} k(x_w,y)dμ(y) ≠ 0.
  - On T4: with β = −arg Φ_K(1) = 2.56808465726, Ω(ζ) = −cos(β − 3 arg ζ) and k_β(x − y) = Ω(y − x)/|y − x|, the input
    is ∫_{E∖E_1} k_β(x_1 − y)dμ(y) = Re(e^{iβ}Φ_K(1)) = |Φ_K(1)| = 0.736505112986 ≠ 0. The T4 use is legitimate.
  - T4R is outside CU15: S_1(z) = −z/4 + (1+i)/2 has linear part −1/4.

---

## 5. Novelty

Sources checked:
- CM14 (arXiv:1012.2281) and CU15 (arXiv:1309.6242, full text);
- JN18 (arXiv:1307.3678) and Jaye–Nazarov, reflectionless measures (arXiv:1309.6661);
- CMPT12, Chunaev 2017, CMT19, CMT20 and Chunaev's thesis (2018);
- Huovinen 1997 and 2001; Jaye–Merchán (Adv. Math. 2022);
- Chousionis, Publ. Mat. 2009;
- Nazarov–Tolsa–Volberg (Acta 2014, §8), Mattila–Verdera (2009);
- Aaronson–Denker (2001), Bruin–Holland–Nicol (ETDS 2005), arXiv:2508.08972 (random and sequential Livšic regularity);
- web and arXiv searches through Dec 2026 for "z̄/z²", Jaye–Nazarov problem, and singular integrals on self-similar,
  Moran, random-Cantor and graph-directed sets.

No paper resolving the Jaye–Nazarov problem, and no unboundedness result for K on OSC (touching) self-similar sets,
Moran sets or graph-directed sets, was found.

| Item | Verdict |
|---|---|
| Lemma 3.1 (OSC measure facts, AD-regularity) | KNOWN (Hutchinson 1981, Schief 1994) |
| Lemma 3.2 (PU of non-collinear OSC self-similar 1-sets) | KNOWN (Mattila 1982; CU15 Thm 3.2) |
| Lemma 4.1 (twisted fixed-point criterion under OSC) | KNOWN IN SUBSTANCE (CU15 Thm 4.1 for rotation-free real kernels, plus the paper's twisted SSC version) |
| Theorem C.1–C.2 (OSC, any linear parts, every k ∈ 𝒦∖{0}) | NEW AS FAR AS WE CAN TELL for K, K̄, rotated/reflected variants and the window kernels k_t, t ∈ [−√2, −t_0]. KNOWN for k = C (MMV96 on all PU AD-regular sets) and for k_t outside the window (CMPT12, Chu17, CMT19/20). KNOWN IN SUBSTANCE for rotation-free sets with a non-zero periodic integral at an SOSC point (CU15 Thm 4.1; e.g. T4) |
| Theorem C.3 (T^*_K1 = ∞ a.e., finite G) | NEW AS FAR AS WE CAN TELL under OSC. The principal-value part is KNOWN IN SUBSTANCE (Huovinen 1997 and Jaye–Merchán 2022 give failure on a positive-measure set of any PU set of positive finite length; ergodicity upgrades to a.e., as in the paper) |
| "T_K bounded iff E in a line" (OSC self-similar) | NEW AS FAR AS WE CAN TELL (the collinear direction is classical) |
| Induced first-return Livšic theorem (§7) | KNOWN IN SUBSTANCE as a technique (Livšic regularity for Gibbs–Markov/induced systems: Aaronson–Denker Cor. 2.3; Bruin–Holland–Nicol 2005). The application is new |
| Local rigidity (§5: cone fields agree on one cylinder in O) | KNOWN IN SUBSTANCE (the paper's lem:R, lem:taylor, HW41); a technical localisation |
| Theorem D (blow-up principle) | KNOWN IN SUBSTANCE (stability of uniform L² bounds under weak limits: Mattila–Verdera 2009; NTV Acta 2014 §8; Jaye–Nazarov, reflectionless, App. A) |
| Corollaries D′, D″, D‴ (Moran, random Cantor sets) | NEW AS FAR AS WE CAN TELL for K, K̄ and the window kernels; KNOWN for C and the k_t settled by curvature/permutation methods |
| Theorem C-GD (graph-directed OSC) | NEW AS FAR AS WE CAN TELL (measure theory: Mauldin–Williams 1988) |
| Lemma 11.0 (uniformly SSC Moran 1-sets not collinear) | KNOWN IN SUBSTANCE (elementary density argument; the Moran analogue of the paper's rem:noline) |
| Lemma 11.2, Lemma F.2 (non-stationary and induced Livšic) | KNOWN IN SUBSTANCE (Gottschalk–Hedlund/Livšic pattern; random and sequential Livšic regularity in the literature, e.g. arXiv:2508.08972). This twisted, natural-extension form is a routine adaptation |
| Lemma 11.2E (ergodicity of random Bernoulli shifts) | KNOWN (standard) |
| Lemmas 11.5, 11.5′ (transition-group cone separation; Cartan discreteness) | NEW AS FAR AS WE CAN TELL (the tools are standard) |
| **Theorem E** (all finitely-patterned uniformly SSC Moran 1-sets, any ω, kernel K) | **NEW AS FAR AS WE CAN TELL** |
| **Theorem F** (uniformly OSC + SOSC touching Moran sets, kernel K) | **NEW AS FAR AS WE CAN TELL** |
| T4R example (touching plus half-turn, certified Φ_K(101) ≠ 0) | NEW explicit example; the T4 conclusion is KNOWN IN SUBSTANCE (CU15 Thm 4.1 plus the computed value) |

Scope note: Theorems E and F are for K (and K̄) only; extension to all of 𝒦 needs the open lemma (L4), as the
constructor states. For the Cauchy kernel all of these sets are already covered by MMV96 plus PU.
