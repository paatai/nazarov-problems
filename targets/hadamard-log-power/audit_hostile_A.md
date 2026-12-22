Curated by Paata Ivanisvili

# Hostile audit A: Hadamard gaps, power 2 in place of 10

Audited text: `paper/rademacher-fourier-exponent-two/main.tex`, draft 1, md5 0f90649b8bc54e2039f6afd7bd7e6bff (unchanged during the audit). Scope: Theorem 3 (`t:hadamard`), Section 7 (`p:hadamard`), Theorem 4 (`t:general`) with Sections 2, 4, 5, 6 for a one-point space Ω. Not audited here: Section 3, Remark 3.2, Section 8.

Notation: H = log(1/|E|), L = log(2/|E|), κ = 1 − 1/q, C(E,Λ) = best constant in ‖f‖² ≤ C ∫_E|f|² for spec f ⊂ Λ, R(Λ) = sup_{r≠0} #{(λ,λ') ∈ Λ² : λ−λ' = r}.

## 0. Departure from the audit rules

The rules forbid the auditor to read any `blind_*` file of the target. While opening the paper I printed `blind_statements_A.md` by mistake. It contains the claims to be reconstructed (the same as Theorem 3 and Proposition 7.1), the remark of the 1995 preprint and a list of permitted tools; it contains no proof. Nothing below uses it, and no other `blind_*` file of this target was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Proposition 7.1: for Hadamard gaps the bad directions of E span a space of dimension ≤ D(q) log(2/\|E\|) | **VALID** |
| Theorem 4 for a one-point Ω: few bad directions imply the power 2 | **VALID**; only \|ζ_m\| = 1 and the dimension bound are used |
| Theorem 3, inequality with power 2, constant C(q) | **VALID** |
| Theorem 3, ∫\|log\|f\|\|^p ≤ (C(q)p)^{2p} | **VALID** |
| Theorem 3, no power below 2 for {2^k}, already for arcs | **VALID** (the paper proves it; it does not rest on the remark of 1995) |
| Novelty | **new as far as I can tell** (Section 6) |

**Required fixes: none.** Optional improvements: Section 9.

## 2. Section 7 line by line

**(e:gap), counting.** For |m| > |l| of the same sign |m|−|l| ≥ κ|m|; for different signs |m−l| = |m|+|l|. In [2^j, 2^{j+1}) consecutive elements of one sign differ by at least κ2^j, so there are fewer than 1+1/κ of them, and at most 2+2/κ ≤ 4/κ for both signs. Negative elements therefore cause no problem, also if −n_k is close to a positive element in absolute value.

**(e:dyadic), (e:s).** |E[e_m|D_l]| = |sin(πm2^{−l})|/(π|m|2^{−l}); the second bound of (e:s) uses 2/π < 1, the third (e_m − E[e_m|G_{i−1}]) and its average over atoms of G_i. Correct, also for i = 1 with l_0 = 0.

**(e:sums).** For m ∈ K_j: Σ_{i<j} ≤ Σ 2^{l_i−l_{j−1}} ≤ 2, s_j ≤ 2, Σ_{i>j} ≤ 4πΣ2^{l_j−l_{i−1}} ≤ 8π. All differences that occur are multiples of B, because only indices i ≥ 1 and l_j with j ≥ 1 enter; the irregular first gap l_1 − l_0 = o never appears in these exponents. The second sum: the same numbers times |K_j| ≤ 4B/κ.

**Entropy, Pinsker.** ρ_0 = 1, since D_0 is trivial. Σ_{i≤k}h_i = E[ρ_k log ρ_k] ≤ H. Pinsker in the form ‖P−Q‖_1 ≤ (2·KL)^{1/2} is used atom by atom, for complex u; correct.

**Step 2.** The bound Σ_m(Σ_i s_i(m)(2h_i)^{1/2})² ≤ CBH/κ is right, and it dominates the Hilbert–Schmidt norms of both maps. The partial sums of g ↦ ΣY_i converge in this norm by dominated convergence, so the map is what the text says for every g ∈ X, not only for polynomials. g = ΣF_i needs 0 ∉ Λ_0, which is assumed there. (e:lower) is two triangle inequalities.

**o depends on g, V does not.** V contains V_o^{(1)} and V_o^{(2)} for all o ∈ {1,…,B}. The choice of o is made after g ⊥ V is fixed. This costs the factor B in the dimension, and B depends only on q. No circularity.

**Boundary frequencies.** With |m| ≥ 2^G the neighbourhood of l_0 = 0 is excluded, and B ≥ 4G makes the windows [l_j−G, l_j+G) disjoint; so "exactly one j ≥ 1" is right, also for small o, when K_1 has no interior elements. For 2^l ≤ |m| < 2^{l+1} the condition is l−G < l_j ≤ l+G, that is at most 2G residues o. (e:offset), the kernel k and (e:bpart) are right; Σk(r) ≤ C uses B ≥ 4G.

**(e:gi).** This is the point where the Lebesgue estimate must hold on *every* atom of G_{i−1}, because ν can sit on few atoms. It does: |E[e_{m−l}|G_{i−1}]| ≤ 2^{l_{i−1}}/(π|m−l|) ≤ 2^{−G}/(πκ) uniformly, and (Σ|a'_m|)² ≤ (4B/κ)x_i². The remainder r_i is a supremum, so it is also uniform.

**Indices with large entropy.** At most H/η indices have h_i > η; their frequencies (at most 4B/κ each) are put into V_o^{(2)}, so x_i = 0 there and the lower bound for these i is not needed. For the others Jensen gives E_ν(2H_i)^{1/2} ≤ (2η)^{1/2}. The inequality ‖(u−r)_+‖ ≥ ‖u‖−‖r‖ in ℓ² is used correctly.

**Order of the choices.** κ; C_6 (absolute, from (e:bpart)); G as a function of κ, with B = ⌈C_6G²/κ⌉ inside, which is possible because 2^{−G}B/κ² → 0; then η. No constant called C depends on G, B, η. Numerically: |a'| ≥ 0.99|a|, (0.99² − 0.01)² − 0.01 = 0.931 ≥ 0.95², and 0.95 − 0.05 − 0.04 = 0.86 ≥ 3/4, (3/4)² ≥ 1/2.

**0 ∈ Λ_0; H small.** Adding the constants costs 1 ≤ 2 log 2 ≤ 2L. For |E| near 1 the spaces V_o^{(i)} shrink to 0, and 4G/κ + 1 is absorbed by L ≥ log 2.

## 3. Theorem 4 for a one-point Ω

I checked every line of Sections 2, 4, 5, 6. Independence of the signs is not used anywhere. What is used: the φ_m are orthonormal (e:shifts), Parseval for each fixed ω (e:parseval), Lemma 4.5(b) (only |ζ_m(ω)| = 1), and Definition 2.1 for one auxiliary set E' at a time. In particular:
- Lemma 4.2: each z is bad for at most 1/4 of (τ/2,τ); more than n+1 bad points occur on at most 1/2; |T| ≥ 3τ/8 leaves measure ≥ τ/8. Correct.
- Proposition 4.3: the measurable choice of c(t) by an open condition, the weights w(Y), and the identity (2n+2)D_{2n+2} = Σw(Y)F(Y) are correct. Λ may contain integers outside the spectrum; this does no harm.
- Lemma 4.5(a): the iterated integral gives s^r/r!; only elements with τ|m−λ| < 1 enter.
- Lemma 5.1: |T| ≥ 3τ/8, |E'| ≥ |E|e^{−h(16c_0)(n+1)}/4, dim V' < 7(n+1)/8 ≤ |J| for n ≥ 5. The sets E', J, V may depend on t in any way.
- Proposition 5.2: |E_2| ≥ |E|/2, the equality |J_x∖E| = c_0|J_x|, the covering, the overlap 2 on the circle, and (for one point) the case δ_* = 1 are correct. U depends on E only, so the iteration is legitimate.
- With b = 0 the extra vector u is 0.

The Turán lemma is quoted correctly: Nazarov 1993, Chapter III, Lemma 3.3, p. 44 of the original (power n − 1/2 for norms, 2n − 1 for squares).

## 4. Moments and sharpness

*Moments.* The inequality for F = {|f| < e^{−λ}} gives |F| ≤ 2e^{−c√λ}, then ∫ ≤ 2Γ(2p+1)c^{−2p} on {|f| < 1} and ≤ p^p on {|f| ≥ 1}. Correct.

*Sharpness.* With |θ| ≤ 2^{−2N−3} one has 2π2^N|θ| ≤ (π/4)2^{−N}, and √N/(N−1)! ≤ 2; so |p| ≤ 2·2^{−N(N−1)} and log(2/|E|) = (2N+3)log 2. Correct.
Warning for the sheets: optimality is proved for {2^k}, not for every Hadamard spectrum. For n_k = 2^{2^k} the same example gives only about L log L.

*Remark (mine).* The bound for the moments is sharp for {2^k} too: take N = ⌈p⌉+2; then |log|p(θ)|| ≥ (N(N−1)−1)log 2 ≥ p² log 2 on a set of measure 2^{−2N−2} ≥ 2^{−2p−8}, so the integral is at least (c'p)^{2p}.

## 5. Numerics (one niced process)

- *Displayed estimates of Section 7*, computed exactly for 36 random multi-scale sets E, ratios 1.15 to 3, both signs, B = 4G, all offsets o (filtration cut at level 18 or earlier): observed/claimed ≤ 0.63 in (e:s) and in the kernel k, ≤ 1.00 in Pinsker, number of boundary offsets/2G ≤ 1, Σh_i ≤ H up to 3·10^{−15}, Hilbert–Schmidt norm² ≤ 0.29·BH/κ, (e:gi) on every atom.
- *Number of bad directions* for sets given by restrictions on blocks of binary digits (arcs, half of every block, random patterns), 63 cases, up to 870 frequencies, |E| down to e^{−66}: at most 2.92·H/log q in every case. For periodic patterns the count grows by a fixed number per block, that is linearly in H.
- *The inequality itself* in high precision: for arcs log C(E,Λ)/log²(2/|E|) settles near 1.7 (q = 2, one sign), 2.9 (q = 1.5, one sign), 3.8 to 4.1 (±2^k), 4.2 to 4.9 (with 0 added), 6.7 to 7.0 (ratio 3/2, both signs); 50 random digit patterns stay below the arc of the same measure.
- *Section 4*: Lemma 4.1 (0.57 against C_0 = 1.29), Lemma 4.5(a) (300 cases, exponent at most 1.3n where 2πn is allowed), Proposition 4.3 with |T| = 3τ/8 (60 cases; the sum is at most e^{−1.2n}ε², so the claimed e^{C_3n}ε² is far away).

A script for the second and third item is in the appendix.

## 6. Novelty

**New as far as I can tell.** Opened or searched:
- *Nazarov 1995* (whole text): power 10; "The power 10 isn't, of course, the best possible one, but it cannot be replaced by any number less than 2 even for arcs E". There B is said to depend on the spectrum.
- *Zygmund*, Trans. AMS 34 (1932), 435–446, Theorem 6 (zero on a set of positive measure implies zero), and Trigonometric Series, Ch. V; *Mikheev*, Math. USSR-Sb. 27 (1975), 481–502, Theorem 1 (abstract); *Ul'yanov*'s survey 1964 (not opened; quoted in the literature for the same uniqueness property): qualitative.
- *Kovrizhkin* (thesis; JMAA 288 (2003), 606–633; arXiv:math/0212129): transfer to the line and polynomial coefficients, constant exp(−(ln CN)N²(C/|E|)^{C(m+1)}); nothing on Hadamard gaps with a logarithmic power.
- *Saucedo–Tikhonov*, arXiv:2603.21950 (Logvinenko–Sereda for lacunary spectra, 2026, whole text): constants C(γ,Δ) without a rate.
- *Sartori*, CMP 402 (2023), 1513–1549: difference set Λ(p), power of 1/|E|.
- Read in excerpts or searched by keyword only: *Londner–Olevskii*, *Londner*, *Bownik–Londner* (Riesz sequences on sets of positive measure; qualitative for Hadamard gaps); *Murai* 1981, 1983 (value distribution); *Belov* 1976 (abstract; arcs); *Aistleitner et al.* (large values of lacunary sums); *Jaming–Saba*, arXiv:2311.17714 (intervals); lecture notes arXiv:2604.24900 (Theorem 2.26, qualitative); arXiv:2606.24823, 2607.10501, 2607.17505 (Remez and Turán type inequalities, nothing on this question).
- 26 arXiv queries, web and Crossref searches: no improvement of the power 10 and no bound O(log(2/|E|)) for the bad directions of a Hadamard spectrum. Three databases could not be used: OpenAlex (daily limit reached), zbMATH and Semantic Scholar (no answer). So the citation search is incomplete.

## 7. Is it useful for the sheets?

| Place | Now | Proposed |
|---|---|---|
| N080, "An older form of the question" | "The results below do not cover this case." | replace the last sentence, see Section 8 |
| N128, "Positive answer for Hadamard gaps" | power 10 | add the sentence of Section 8 |
| N133, "Subclasses", "Best known results now" | "log^{10} for Hadamard gaps" | "log^{10} in the literature, log² here (optimal for {2^k})" |
| N132, "One Zygmund spectrum" | general reference | optional pointer |
| `problems.yaml`, N080, label of the 1995 preprint | "not covered by the theorem" | "power 2: `targets/hadamard-log-power`" |
| `OPEN_STATUS.md` and `catalog/openness/E1_uncertainty.md`, P004-Q4 and P005-Q4 | log^{10} | dated line with the power 2 |
| `targets/rademacher-exponent-2/AUDIT.md`, "Older form" | "Not covered by Theorem S." | still true; add a pointer |
| `paper/log-integrability-spectra`, Remark after the proof of (eq:sqrt) | Hadamard gaps give (eq:sqrt) "with u^{1/10} in place of √u" | outdated: Theorem 3 gives (eq:sqrt) itself for every Hadamard spectrum, and √u is optimal for {2^k} |
| `paper/zygmund-exponent`, "Related work" | power 10 | optional note, as was done there for N080 |

Not useful for: N150 (no lacunary spectra), N134 (the function there has a lacunary head but an arbitrary H² tail; item (7)(a) of the sheet already covers this head), N127 (Λ(p) sets can have infinitely many bad directions, e.g. {4^k} ∪ {4^k+1} on a short arc), N233 (the pairs m, m+1 in the random spectrum already give unboundedly many bad directions), N232 (a different question, about L^p norms on arcs).

**By-product for N133 (mine; NOT audited; needs an independent check before use).** The tools of Sections 4 and 5 lose only e^{Cn} per step. This removes the ε from Nazarov's Theorem 3.6 of 1993 (exponent 2+ε) and from Theorem 2 of the 1995 preprint (exponent 4/p+ε):

> **Proposition B.** Let N: (0,1] → [1,∞) be non-increasing, and suppose that every E' ⊂ 𝕋, |E'| > 0, has at most N(|E'|) bad directions in L²_Λ (Definition 2.1 with N(|E'|) in place of D log(2/|E'|)). Then, with ν_j = 2^j|E| and an absolute constant C, log C(E,Λ) ≤ C Σ_{j≥0, ν_j≤1} (N(ν_j/4) + log(2/ν_j))².
> Hence (i) log C(E,Λ) ≤ C·R(Λ)²/|E|² if 1 ≤ R(Λ) < ∞; (ii) log C(E,Λ) ≤ C(p)R(Λ)²K⁴/|E|^{4/p} if moreover ‖g‖_p ≤ K‖g‖_2 for all g with spectrum in the difference set {λ−λ' : λ ≠ λ'}, p > 2.

*Proof.* Let ‖f‖ = 1, 0 < |E| < 1, I ≥ ∫_E|f|², I > 0, n = ⌈2N(|E|/4) + 2log(2/|E|)⌉ + 8 and c_0 = 1/(16n) ≤ 1/128. Define δ_*, E_1, E_2 as in Proposition 5.2 with this c_0, τ = δ_*/n, and N_t as in Lemma 5.1. As there, ∫_{τ/2}^{τ}∫_{E_1}N_t ≤ c_0nτ|E_1| = τ|E_1|/16, so ∫_{E_1}N_t ≤ |E_1|/2 for all t in a set T ⊂ (τ/2,τ) of measure ≥ 3τ/8. For t ∈ T the integer N_t vanishes on at least half of E_1. Hence E' = ∩_{k=0}^{n}(E−kt) has |E'| ≥ |E|/4 and at most N(|E|/4) ≤ n/2 bad directions, and some unit vector c ∈ ℂ^{n+1} makes g = Σc_kf_{kt} orthogonal to them: ‖g‖² ≤ 2(n+1)I/|E'| ≤ 8(n+1)I/|E| < e^{4n}I. Proposition 4.3 and Lemma 4.5 give Λ' with 2n+1 elements and ∫dist(f(x+·),E(Λ'))²dx ≤ e^{Cn}I. The proof of Proposition 5.2 uses only c_0 ≤ 1/16 and gives: either 1 ≤ e^{Cn}∫_E|f|², or there is U with |U| ≥ (1+c_0/10)|E| = (1+1/(160n))|E| and ∫_U|f|² ≤ e^{Cn}∫_E|f|². Iterate. While the measure lies in [ν_j, 2ν_j), n ≤ n_j := 2N(ν_j/4) + 2log(2/ν_j) + 9, and at most Cn_j steps occur, each at a cost e^{Cn_j}. The sum of the exponents is at most CΣn_j².
(i) The off-diagonal part of (χ̂_{E'}(λ−λ')) has squared Hilbert–Schmidt norm ≤ R|E'|, so at most 4R/|E'| eigenvalues are ≤ −|E'|/2: N(ν) = max(1, 4R/ν), and the sum is geometric. (ii) The same with RK²|E'|^{2−2/p} in place of R|E'|: N(ν) = max(1, 4RK²ν^{−2/p}). ∎

For N133 this means that β = 2 is attained, log D_R(m) ≤ CR²/m²; so far we had an extra factor log(R/m) from reading Nazarov's proof. The question whether β* < 2 is untouched: with N(ν) of order 1/ν the relations on a part of the shifts give no better gain per step.

## 8. Accepted wording

*N080, end of the item "An older form of the question":*
> This case is settled too, by the method of the next section. If $q>1$ and $n_{k+1}\ge qn_k$ for the consecutive positive and for the consecutive negative frequencies (up to sign), then $\int_{\mathbb T}|f|^2\,dm\le\exp(C(q)\log^2\frac2{m(E)})\int_E|f|^2\,dm$ for all measurable $E$ with $m(E)>0$, and $\int_{\mathbb T}|\log|f||^p\,dm\le(C(q)p)^{2p}$ for $p\ge1$ if $\|f\|_2=1$. For the spectrum $\{2^k\}$ the power $2$ cannot be lowered, even for arcs. The constant $C(q)$ is not explicit. As far as we can tell the power $2$ is new for this class.

*N128 and N133, after the sentence on the power 10:*
> (Here: the power $10$ can be replaced by $2$, with a constant that depends only on the ratio of the gaps; for $\{2^k\}$ this is optimal. See \texttt{targets/hadamard-log-power}.)

Do not write "optimal for every Hadamard spectrum", "the 1995 conjecture" (the preprint asks no question about the optimal power) or "sharp constant". Add the state of the blind reconstruction when it is known; I have not looked at it.

## 9. Optional improvements of the paper

1. Section 1.3: the constant of the 1995 preprint is said there to depend on the spectrum; write "with a constant that depends on Λ_0". Cite Zygmund for the qualitative inequality.
2. Step 3: say that |m| ≥ 2^G excludes the point l_0 = 0; this is why only j ≥ 1 occurs.
3. Theorem 3: the moments are sharp for {2^k} (remark in Section 4).
4. Section 8.2(3): a necessary condition is #(Λ_0 ∩ I) ≤ C log M for every interval I of length M ≥ 2. (If I contains K elements, some f with spectrum there, ‖f‖ = 1, vanishes to order K−1 at 0 after a shift of the spectrum; on |θ| ≤ 1/(πM²) one has |f| ≤ 2M^{−(K−1)}, while log(2/|E|) ≤ 4 log M.) Also D(q) ≥ c/log q for q near 1, by arcs.
5. Proposition B, once it has been checked, would fit into Section 8.

## Appendix: script for the second and third item of Section 5

```python
import math, random
import numpy as np, mpmath as mp

def spectrum(p, q, top):                       # +-n_k, n_0 = 1, n_{k+1} = max(n_k + 1, ceil(p n_k / q)) < top
    n, out = 1, []
    while n < top:
        out += [n, -n]; n = max(n + 1, -(-n * p // q))
    return out

def bad_directions(L, blocks, b=4):            # E: r-th block of b binary digits lies in blocks[r]; H = log 1/|E|
    x = np.arange(2 ** b)
    def nu(d):
        z = 1
        for r, A in enumerate(blocks):
            z *= np.exp(-2j * np.pi * ((d % (1 << (r + 1) * b)) / (1 << (r + 1) * b)) * x)[A].mean()
        return z
    memo = {}
    M = np.array([[memo.setdefault(m - l, nu(m - l)) if m - l not in memo else memo[m - l] for l in L] for m in L])
    H = sum(math.log(2 ** b / len(A)) for A in blocks)
    return int((np.linalg.eigvalsh(M) < .5).sum()), H

def log_C_arc(L, a):                           # E = [0, 2^-a), upper bound for log C(E), exact up to log #L
    mp.mp.dps = 60 + 4 * a * a                 # fewer digits give wrong values for ratio 3/2
    nu = lambda d: mp.mpf(1) if d == 0 else (1 - mp.expjpi(-mp.mpf(d) / 2 ** (a - 1))) / (2j * mp.pi * mp.mpf(d) / 2 ** a)
    I = mp.matrix([[nu(m - l) for l in L] for m in L]) ** -1
    return float(mp.log(mp.re(sum(I[i, i] for i in range(len(L)))))) + a * math.log(2)

random.seed(1); full = list(range(16))
for p, q in ((2, 1), (3, 2)):
    for name, A in (('arc', lambda r: [0]), ('half', lambda r: full[:8]), ('random 3 of 16', lambda r: sorted(random.sample(full, 3)))):
        for R in (6, 12):
            n, H = bad_directions(spectrum(p, q, 2 ** (4 * R + 20)), [A(r) for r in range(R)] + [full] * 6)
            print(f'ratio {p}/{q}  {name:15s} H = {H:6.2f}  bad directions {n:4d}  times log(ratio)/H = {n * math.log(p / q) / H:.2f}')
    for a in (4, 8, 12):
        c = log_C_arc(spectrum(p, q, 2 ** (a + 4)), a)
        print(f'ratio {p}/{q}  arc 2^-{a:<2d}  log C(E) / log^2(2/|E|) = {c / ((a + 1) * math.log(2)) ** 2:.2f}')
```

Output: times log(ratio)/H = 1.96, 1.98 (arc), 2.67, 2.83 (half), 2.14, 2.21 (random) for ratio 2; 1.95, 1.97, 0.78, 0.39, 1.17, 0.57 for ratio 3/2. Arcs: 4.05, 4.05, 3.92 for ratio 2 and 7.00, 6.96, 6.71 for ratio 3/2 (both signs).
