Curated by Paata Ivanisvili

# N189/N190(a), remaining (transcendental) case: counterexample of Liouville type — constructor L

Started 29 December 2026, 20:30 PST. Tags: [proved] / [heuristic] / [fails: why].

## Question
Is there (0<a,b<1/2 real, d_a+d_b>1, log b/log a irrational) with |C_a+C_b|=0 (N190(a)), or at least mu_a*mu_b singular (N189)? Plan: find an open parameter region in which the pairs with |C_a+C_b|=0 are dense; then Baire (upper semicontinuity of |C_a+C_b|).

## Log
### 20:38 Step 1. Universal resonance on every rational curve [proved]
Let p,q>=1 coprime, 0<t<1, a=t^p, b=t^q (both <1/2), r=t^{pq}=a^q=b^p. Grouping q digits of C_a and p digits of C_b, C_a+C_b = {sum_{k>=0} r^k tau_k : tau_k in T}, T=T_a+T_b, T_a={(1-a)sum_{j<q}e_j a^j}, T_b={(1-b)sum_{i<p}f_i b^i} (e,f binary). The identity
  (1-a)(1+a+...+a^{q-1}) = 1-r = (1-b)(1+b+...+b^{p-1})
makes the pairs (e=1..1,f=0..0) and (e=0..0,f=1..1) give the same translation, so #T<=2^{p+q}-1. Covering by the level-n cylinders: Leb(C_a+C_b)<=2((2^{p+q}-1)r)^n. Hence
  **if 2^{-(p+q)} <= t^{pq} < 1/(2^{p+q}-1), then d_a+d_b >= 1 and Leb(C_a+C_b)=0.**
Examples: a=b in (1/4,1/3) (p=q=1; on the sheet); (a,b)=(t,t^2), t in (8^{-1/2},7^{-1/2})=(0.35355,0.37796); (t^2,t^3), t^6 in (1/32,1/31). On the curve, d_a+d_b=log(2^{p+q})/log(1/r), so these null arcs have 1<=d_a+d_b<log(2^{p+q})/log(2^{p+q}-1)=1+O(2^{-(p+q)}/(p+q)).
Formal check [proved]: for transcendental t these are the ONLY coincidences: writing (1-x)E(x)=sum_m (e_m-e_{m-1})x^m, an identity (1-t^p)ΔE(t^p)+(1-t^q)ΔD(t^q)=0 as power series in t forces ΔE constant c on each q-block and ΔD=-c on the matching p-block (gcd(p,q)=1: the exponents pZ and qZ meet only in pqZ). So for t outside a countable set the reduced system has exactly 2^{p+q}-1 maps per block and no further exact overlaps.
**Consequence for the Liouville plan [proved]:** a point with d_a+d_b>=1+eta meets the universal arcs of only finitely many (p,q). A nested (Liouville/Baire) sequence of universal-arc null pairs on curves with q_k/p_k -> irrational must have p_k+q_k -> infinity, hence its limit lies on the critical line d_a+d_b=1 (where nullness is known anyway). To reach d_a+d_b>1 one needs *deep* null windows (excess >= eta) for unboundedly many (p,q): this requires extra coincidences, i.e. algebraic t.

### 20:50 Step 2. Deeper null windows from Pisot coincidences [numerical, exact integer arithmetic]
Code `code_L/count.py`: for theta=1/t a Pisot number (monic P), a=theta^{-p}, b=theta^{-q}, the level-n cylinder positions times theta^{npq} lie in Z[theta]; N_n = number of distinct ones (exact). For Pisot theta the system has the weak separation property, so dim_H(C_a+C_b)=lim log N_n/(npq log theta) and (Zerner) Leb>0 iff this dimension is 1; N_n r^n -> 0 geometrically means Leb=0.
Results (N_n r^n at the last levels):
- (p,q)=(1,1), a=b: null exactly for a<1/3 (universal window); for a>=1/3 the sum is an interval. No deeper window.
- (1,2), theta=(3+sqrt5)/2: a=0.38197, b=0.14590, d_a+d_b=1.0803, outside the universal window (7/theta^2=1.021>1): N_n r^n = 1.02,1.04,1.02,0.97,0.92,0.86,0.81,0.76 (n=1..8), ratio per block 0.935: **null** (dim ~0.965).
- (1,2), theta root of x^3-2x^2-x-1 (2.54682): a=0.39265, b=0.15417, d=1.1122: N_n r^n -> 0.80 at n=9, ratio 0.94: **null** (dim ~0.967).
- (2,3), theta root of x^3-2x^2+x-1 (1.75488): a=0.32472, b=0.18504, d=1.0271 (universal depth for (2,3) is only 0.0092): ratio ~0.98: null (dim ~0.995; slow, 4 levels).
- Many other Pisot theta in the windows give dim=1 (positive measure), e.g. (1,2) with theta=1+sqrt2 (N_n r^n -> 1.2071 constant).
So **for lambda=1 and rational log b/log a, measure zero with d_a+d_b>1 happens, also beyond the universal resonance** (excess 0.11 for (1,2)).

### 20:58 Step 3. Rigorous nullness of the deeper examples; local finiteness of Pisot-type curves
**Submultiplicativity [proved].** N_{n+m}<=N_n N_m (level-(n+m) positions are pos_n + r^n pos'_m). Hence if N_n r^n<1 for ONE n, then Leb(C_a+C_b)<=2(N_n r^n)^k -> 0. With exact integer counts this is a finite check:
- (a,b)=(phi^{-2},phi^{-4})=((3-sqrt5)/2,(7-3sqrt5)/2), d_a+d_b=1.0803: N_4=2145<theta^8=2206.99 → **Leb(C_a+C_b)=0** [proved, computer-assisted, exact]. Not covered by the universal resonance (7r=1.021>1).
- theta root of x^3-2x^2-x-1, (a,b)=(theta^{-1},theta^{-2})=(0.39265,0.15417), d=1.1122: N_6=71873, N_6 r^6=0.9651<1 → **null** [proved, same way].
- (3,4), theta root of x^3-x^2-1 (1.46557): a=0.3177, b=0.2168, d=1.0578; scan shows N_n r^n=0.879 at the last level (exact check of <1 recorded in scan_out.txt) → null; universal depth for (3,4) is only 0.0016.
- (2,5), theta=phi: a=0.3820, b=0.0902, d=1.0083, null (0.628).
**Local finiteness of Pisot-type curves [proved].** The smallest Pisot number is theta_0=1.32472 (Siegel 1944; integers >=2 are larger). If a=theta^{-p}, b=theta^{-q} with theta Pisot and (a,b) in a compact Q⊂(0,1/2)^2 with min(a,b)>=c, then max(p,q)<=log(1/c)/log theta_0. So in Q such pairs lie on finitely many curves b=a^{q/p}; on each curve they form a countable closed set (the Pisot numbers form a closed countable set, Salem 1944). Admissibility (a,b<1/2, d_a+d_b>1) also forces 2^{1/min(p,q)}<theta<2^{1/p+1/q}, so 1/p+1/q>log_2 theta_0=0.4057: only (1,q),(2,q),(3,q<=13),(4,5) and their transposes.
**Consequence [proved].** In any compact Q contained in {d_a+d_b>=1+eta}, the null pairs produced by (i) the universal resonance and (ii) exact overlaps with Pisot bases lie on finitely many rational curves: a nowhere dense set. They cannot be dense in an open set, and a Liouville/Baire limit of them inside Q has rational log-ratio.

### 21:00 FIRST DECISION
1. **For lambda=1 and rational log b/log a, measure zero with d_a+d_b>1 does happen** [proved]: the universal resonance hairs (Step 1) for every coprime (p,q), and deeper exact-overlap examples with Pisot bases (Step 3: excess up to 0.11, computer-assisted, exact). So "log b/log a irrational" is really needed in N190(a), also for a≠b.
2. **Density of null pairs in an open set with d_a+d_b>1 is implausible.** All null pairs that any known mechanism produces (universal resonance; exact overlaps with Pisot bases) lie, inside any compact Q⊂{d_a+d_b>=1+eta}, on finitely many rational curves [proved]. A Liouville/Baire limit of them inside Q has rational log-ratio [proved]; using hairs of growing (p,q) the limit falls onto the critical line d_a+d_b=1 [proved].
3. Test of a non-Pisot algebraic base: t=3^{-1/2}, (p,q)=(2,3), (a,b)=(1/3,3^{-3/2}), d=1.0516: N_n=31^n exactly for n<=4, i.e. no coincidence besides the universal one; the reduced system has similarity dimension log31/log27=1.042>1. [numerical] Non-Pisot bases do not seem to create extra overlaps (consistent with the formal computation in Step 1).
4. What a counterexample along these lines would need (both unknown, both against standard expectations): (i) algebraic non-Pisot bases t->1 whose rational-curve sums lose a fixed proportion eta/(1+eta) of entropy to exact overlaps, for unboundedly many (p,q) [heuristic: the analogue for Bernoulli convolutions is expected false, Breuillard–Varjú programme]; or (ii) self-similar sets with similarity dimension >1, no exact overlaps beyond the universal one, and Lebesgue measure zero (transcendental t on a rational curve) [no example of such a set is known].
5. The Pisot mod-1 mechanism (Theorem B(i) of the sheet, null scalings) cannot work at lambda=1 with irrational ratio: it needs T(1-a)a^j and T(1-b)b^i nearly integral for the same T; when one concentration length is <1/2 this forces (finite Pisot lemma) that base to be Pisot, and if both are Pisot then Theorem E gives positive measure. [partly proved, see Step 4 to be written]
**Line taken:** record the rigorous negative results (1, 2, 5) as obstructions; continue looking for a different mechanism for a counterexample (Step 4 onwards), but my present assessment is that the answer to N190(a) is yes.

### 21:10 Step 4. The "type H" (gaps mod 1) mechanism cannot give lambda=1 counterexamples [proved, from Salem's theorem and Theorem E]
**Proposition 4.1.** Let 0<a,b<1/2 with log b/log a irrational and c>0. There is T_0 such that for all real T>=T_0 the set T(C_a+C_b) mod 1 meets every arc of length c.
*Proof.* Suppose T_k->infinity and T_k(C_a+C_b) mod 1 misses an arc G_k of length c. Fix y_0 in C_b; then T_kC_a mod 1 misses the arc G_k-T_ky_0. Salem's theorem (R. Salem, *Algebraic numbers and Fourier analysis*, 1963, Ch. VI; Zygmund, *Trigonometric series* I, Ch. XII §11): for the Cantor–Lebesgue measure mu_a of the symmetric perfect set C_a of constant ratio a, mu_a^(u)->0 as |u|->infinity unless 1/a is a PV number (rational integer or Pisot). If 1/a were not PV, then for every integer m≠0, mu_a^(mT)->0, so the image of mu_a under x->Tx mod 1 converges weakly to Lebesgue measure; with a smooth bump phi_0 of mass c/2 supported in an arc of length c, |∫phi_0(.-s) d(image)-c/2|<=sum_{m≠0}|phi_0^(m)||mu_a^(mT)|->0 uniformly in the shift s, so for large T every arc of length c meets TC_a mod 1 — contradiction. Hence 1/a is PV, and likewise 1/b. So a,b are algebraic with irrational log-ratio, and by Theorem E of the N190 sheet (Theorem 1 of N189 at lambda=1) the measure nu=mu_a*mu_b is absolutely continuous; by Riemann–Lebesgue nu^(mT)->0 for every m≠0, and the same bump argument shows that every arc of length c meets T supp(nu)=T(C_a+C_b) mod 1 for large T. Contradiction. ∎
**Meaning.** The proofs of all known null sums with dimension sum >1 (Theorem B(i) of the sheet, Branch, the anonymous preprint, the Erdős-125 derivation) show that T_k(C_a+lambda C_b) mod 1 misses a fixed arc for infinitely many T_k. Proposition 4.1 shows that at lambda=1 with irrational ratio this structure never occurs, for any (a,b), algebraic or not. Together with Step 3, a counterexample to N190(a) needs a mechanism of measure zero without exact overlaps and without uniform gaps modulo 1 at large scales (gaps would have to depend on the point).

### 21:17 Final text written: constructor_L_final.md (correction: Proposition 4.1 of Step 4 needs d_a+d_b>1, used through Theorem E; stated so in the final text as Proposition 6). blind_statements_L.md, MAIN_READY.txt written.
