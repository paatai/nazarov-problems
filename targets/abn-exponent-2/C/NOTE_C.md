Curated by Paata Ivanisvili

# N131, constructor C: what the N133 theorem can and cannot do here; a reduction to optimal pairs; tests (29 Dec 21:06 PT)

Notation of A and B: δ(S,Σ)=1−‖P_SP_Σ‖², T=|S||Σ|, F=f^ the minimizer of ∫_{Σ^c}|F|² over F ∈ PW_S, ‖F‖=1. Rate at an end point e of Σ: ω(e)=|F(e)|²/δ = −∂log δ/∂e (outward); rate at an end point of S: the same with S, Σ exchanged.
Intervals: ω=π|S|(1−1/(2πT)+…).

1. **The N133 theorem does not reach the constant π.** [assessment] It bounds the loss of a small exceptional set of density ρ by C(nρ+1)log^c n or n^θ(nρ+1). Here n ~ T and an error o(T) in the exponent is allowed, so parts of S (or Σ) with density ≤ η/log^c T
 on their windows can be dropped at the price e^{ηT}. N234 (loss e^{B(ρ)n}, B(0+)=0) already does this for all densities ≤ ρ(η). The hard case (finitely many intervals, semiclassical limit) is not touched. So N133 gives nothing new for κ*.
2. **It is enough to treat optimal pairs, and only ONE end point.** [proved up to the existence of optimal pairs and the continuity of D, both to be checked] Let D(T)=inf{δ(S,Σ) : |S||Σ|=T} be attained at (S,Σ). Moving one end point e of Σ inwards by h changes T by −|S|h and log δ by ω(e)h+o(h), so
 limsup_{h→0+}[log D(T−h)−log D(T)]/h ≤ min_e ω(e)/|S| (also with the end points of S and |Σ|). So if at every optimal pair one end point of Σ has ω(e) ≤ π|S| (or one of S has ω ≤ π|Σ|), then D(T) ≥ e^{−πT} and κ*=π. Moving outwards gives the reverse inequality;
 so at an optimal pair ALL rates of Σ are equal (=ω_Σ), all rates of S are equal, Σ={|F|²>const}, S={|P_Σf|²>const}, and by scaling ω_Σ|Σ|=ω_S|S|=:V. To prove: V ≤ πT at optimal pairs. The counterexamples to one-sided statements (below, and B's to (RE2)) are far from optimal pairs.
3. **Boole-weighted rates.** With Σ=m^{-1}([−ℓ/2,ℓ/2]) (A, Lemma B) the flow Σ_ℓ keeps m fixed, |Σ_ℓ|=ℓ, and −d log δ/dℓ=½Σ_{e∈∂Σ}ω(e)/m'(e), 1/m'(r_i)=Π_k(r_i−l_k)/(ℓΠ_{k≠i}(r_i−r_k)). R_1:=Σω(e)/m'(e)/(2π|S|), R_2 the same for S.
 [proved] If R_1+R_2 ≤ 2 for all pairs, then δ ≥ e^{−πT} (joint flow S_t=M^{-1}(tJ), Σ_t=m^{-1}(tI); at t → 0 δ → 1).
 [numerical, code_C/rem.py, adv3.py] R_1 ≤ 1 alone is FALSE: S=[−1.4578,0.0005]∪[0.0006,1.4578], Σ=[−1.4583,−0.2362]∪[−0.2358,0.7634]∪[0.7641,1.4583] (T=8.5): R_1=1.022, R_2=0.719. The sum was never larger than for two intervals in adversarial runs (T=6–8.5, up to 3 components each,
 gaps from 1e−10 to 1 of the length; best values 0.978–0.980 for the half sum against 0.980 for intervals). This is the weighted version of B's (RE*); it has the advantage that the flow is canonical and that S_t, Σ_t keep their number of components.
4. **Things that are false** (so they need not be tried again): (a) "adding a piece to the right of S costs at most what the piece costs alone": S=2 teeth of a comb, Σ=comb of density 1−ε gives log 1/δ=3log(1/ε)+O(1) against 2log(1/ε) for the two teeth separately.
 (b) ∂_s∂_ℓ log(1/δ) ≤ π for the two Boole parameters (would give the exact inequality by integration; contradicts R_1=1.022). (c) The pointwise level-set inequality ∫_{|F|≤t}|F|² ≥ t²/(π|S|) for all F ∈ PW_S (it would give δ ≥ e^{−π|S||Σ|} at once, as in the
 Nicola–Tilli proof): for S an interval and F=reproducing kernel of L²(I^c) at an end point of I the left side is ~ t²/(|S|²|I|) (hard edge). At optimal pairs it is exactly the inequality V ≤ πT of item 2.
