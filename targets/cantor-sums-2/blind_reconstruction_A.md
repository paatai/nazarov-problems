Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): sums of two central Cantor sets (N190)

Work started 21 December 2026, 23:26 PT. First version with complete proofs (Sections 2-6 and the program) saved 22 December 2026, 00:03 PT. From this repository only `blind_statements_A.md` was read. The source of the quoted density theorem was opened at 00:12 PT and the literature search started at 00:13 PT, both after the proofs were on file. No search result came from a copy of this repository.

## 1. Verdicts

| Claim | Verdict | How |
|---|---|---|
| Theorem 1 (i) | **VALID** | by hand (Section 3) |
| Theorem 1 (ii) | **VALID** | recurrent set, exact integer arithmetic (Sections 2, 4). Much more is true: `C_a + C_b` contains `[0.0002, 1.9998]` |
| Theorem 1 (iii) | **VALID** | same recurrent set and rescaling (Section 5) |
| Theorem 2 | **VALID**, without any black box | upper semicontinuity, a scaling inequality and Baire (Section 6); the quoted density theorem was checked in its source and is proved in Section 6.1 |

No correction of the statements is needed. **Novelty:** Theorem 2 is already in the literature (preprints of 1 and 7 December 2026), and the phenomenon of Theorem 1 (iii) is known for a neighbouring pair (2015). See Section 8.

## 2. Notation and the recurrence lemma

`K_a = C_a - 1/2`, `K_b = C_b - 1/2`. Both are symmetric: `K_a = -K_a`, because `omega_j -> 1-omega_j` maps `C_a` onto `1-C_a`. Put `alpha = (1-a)/2`, `beta = (1-b)/2`. Then

  `K_a = { sum_{j>=0} s_j alpha a^j : s_j = +-1 }`,  `K_b = { sum_{j>=0} t_j beta b^j : t_j = +-1 }`,  `C_a + mu C_b = (1+mu)/2 + K_a + mu K_b`.

On the set of pairs `(mu,c)`, `mu > 0`, `c` real, consider four maps:

  `A_s(mu,c) = (mu/a, (c - s alpha)/a)`,  `B_t(mu,c) = (b mu, c - t beta mu)`,  `s, t = +-1`.

**Lemma 1.** Let `R` be a set of pairs `(mu,c)` with `0 < mu_0 <= mu <= mu_1` and `|c| <= M` for all `(mu,c)` in `R`. Suppose that every point of `R` is sent into `R` by at least one of the four maps. Then `c` belongs to `K_a + mu K_b` for every `(mu,c)` in `R`.

*Proof.* Let `(mu,c)` be in `R`, and choose maps one after the other so that all images `(mu_N,c_N)` stay in `R`. Let `n = n(N)` and `m = m(N)` be the numbers of maps of type `A` and `B` among the first `N`. By induction on `N`

  `c = sum_{j<n} s_j alpha a^j + mu sum_{j<m} t_j beta b^j + a^n c_N`,  `mu_N = mu b^m a^{-n}`,

where `s_j`, `t_j` are the signs of the maps used. Indeed, if the next map is `A_s`, then `c_N = s alpha + a c_{N+1}` gives the new term `s alpha a^n`; if it is `B_t`, then `c_N = t beta mu_N + c_{N+1}` gives `a^n t beta mu_N = mu t beta b^m`. Since `n+m = N` tends to infinity and `mu b^m a^{-n}` stays in `[mu_0,mu_1]`, both `n` and `m` tend to infinity. So `|a^n c_N| <= a^n M -> 0`, and `c = sum_j s_j alpha a^j + mu sum_j t_j beta b^j`. QED

## 3. Theorem 1 (i)

- *Dimension.* `a^6 2^{11} = 1.043... > 1`, so `log_2(1/a) < 11/6`; `8 b^2 = 1.128... > 1`, so `log_2(1/b) < 3/2`. Hence `d_a + d_b > 6/11 + 2/3 = 40/33 > 1`.
- *Irrationality.* If `log b/log a = p/q` with integers `p, q >= 1`, then `(751/2000)^q = (1413/5000)^p`, i.e. `751^q 5000^p = 1413^p 2000^q`. The number 751 is prime and does not divide `1413 = 9*157`, `2000`. The left side is divisible by 751, the right side is not.
- *Thickness.* `tau(a) tau(b) = ab/((1-2a)(1-2b)) = 0.1061163/0.1082652 < 1`.

## 4. Theorem 1 (ii): what the computation verifies

All numbers are multiples of `1/D`, `D = 10^8`. The program below fixes integers `M_0 < M_1 < ... < M_K` (`K = 9602`, `M_0/D = 0.30119421`, `M_K/D = 3.32057938`) and for every `k < K` a finite union `R_k` of closed intervals with integer endpoints (in the unit `1/D`). In total there are 16907 intervals. Put

  `R = union over k of [M_k/D, M_{k+1}/D] x R_k/D`.

**Property (P), verified in exact integer arithmetic:** for every `k` and every `c` in `R_k` there is one map `T` among `A_+, A_-, B_+, B_-` with `T(mu,c)` in `R` for all `mu` in `[M_k/D, M_{k+1}/D]`.

*How (P) is checked.* For slab `k` let `S_A` be the intersection of the `R_j` over all `j` for which `[M_j,M_{j+1}]/D` meets `[M_k/(aD), M_{k+1}/(aD)]`; it is used only if the latter interval lies in `[M_0/D, M_K/D]`. If `[l,r]` is an interval of `S_A` and `c` lies in `[s alpha + a l, s alpha + a r]`, then `A_s(mu,c)` has second coordinate in `[l,r]`, so it lies in `R`, for every `mu` of the slab. Let `S_B` be the same intersection for `[b M_k/D, b M_{k+1}/D]`. If `[l,r]` is an interval of `S_B` and `l + t beta mu <= c <= r + t beta mu` for all `mu` of the slab, then `B_t(mu,c)` lies in `R`. The program forms these intervals with endpoints rounded inwards to integers (`a = 1413/5000`, `alpha = 3587/10000`, `beta = 1249/4000`; floor and ceiling of quotients of integers), takes their union, and tests whether every interval of `R_k` lies in this union. The set `R` itself is found by starting from the strip `|c| <= (1+mu)/2` and removing repeatedly what is not covered; all operations are on integers, so the procedure stops after finitely many steps (22 rounds). The final test is a separate line and does not depend on how `R` was found.

Output of the program (Section 9):

```
slabs 9602 mu range 0.30119421 3.32057938 rounds 22 intervals 16907
check 1 of (P): True  [-0.3,0.3] in the slabs of mu=1: True [[(-0.99982323, 0.99982323)]]
every slab has a nondegenerate interval, range covers a factor 1/b: True
check 2 of (P): boxes 136397 boxes without an image inside R: 0
```

*Second check.* It uses only the numbers `D, M, R` and works in the opposite direction, with exact fractions. Every interval of `R_k` is cut at all points where the image of a box could touch an endpoint of `R`. For each of the resulting 136397 boxes `[M_k/D, M_{k+1}/D] x [u,v]` the program finds one of the four maps such that the smallest box containing the image lies in `R`. This again proves (P).

By (P) and Lemma 1, `c` lies in `K_a + mu K_b` for all `(mu,c)` in `R`. For `mu = 1` this gives `[-0.99982323, 0.99982323]` inside `K_a + K_b`, so `C_a + C_b = 1 + K_a + K_b` contains `[0.00017677, 1.99982323]`, in particular `[0.7, 1.3]`.

## 5. Theorem 1 (iii)

The program also verifies: every `R_k` contains a nondegenerate interval, and `M_K b >= M_0`. Let `lambda > 0`. Choose `n >= 0` with `lambda a^{-n} >= M_0/D`, and then the least `m >= 0` with `mu := lambda a^{-n} b^m <= M_K/D`. If `m = 0`, then `mu >= M_0/D`. If `m >= 1`, then `mu/b > M_K/D`, so `mu > b M_K/D >= M_0/D`. So `mu` lies in the range of `R`, and `C_a + mu C_b` contains a nondegenerate interval `I`. Since `a^n C_a` is contained in `C_a` and `b^m C_b` in `C_b` (put the first digits equal to 0),

  `C_a + lambda C_b` contains `a^n C_a + lambda b^m C_b = a^n (C_a + mu C_b)`, which contains `a^n I`.

For `lambda < 0` use `C_b = 1 - C_b`: `C_a + lambda C_b = lambda + (C_a + |lambda| C_b)`. QED

(The irrationality of `log b/log a` is not needed for (iii), because the range of `R` covers a factor larger than `1/b`.)

## 6. Theorem 2

Write `f(lambda) = Leb(C_{1/3} + lambda C_{1/4})` for real `lambda`, `K_lambda = C_{1/3} + lambda C_{1/4}` (compact), and `S = A + B`.

**Step 1: f is upper semicontinuous.** If `|lambda' - lambda| <= h`, then `K_{lambda'}` lies in `K_lambda + [-h,h]`. The sets `K_lambda + [-h,h]` are compact and decrease to `K_lambda` as `h -> 0`, so their measures tend to `f(lambda)`. Hence `limsup f(lambda') <= f(lambda)`, and `{f < e}` is open for every `e > 0`.

**Step 2: symmetry.** `C_{1/4} = 1 - C_{1/4}` gives `f(-lambda) = f(lambda)`.

**Step 3: scaling.** For integers `p, q >= 0` and `lambda > 0`: `f(3^p 4^{-q} lambda) <= 3^p f(lambda)`. Indeed `K_lambda` contains `3^{-p} C_{1/3} + lambda 4^{-q} C_{1/4} = 3^{-p} K_{3^p 4^{-q} lambda}`.

**Step 4: small values from the density theorem.** For `n, m >= 1` let `A_n = {sum_{k<n} e_k 3^k}`, `B_m = {sum_{k<m} e_k 4^k}`, `e_k` in `{0,1}`. Splitting the series after `n`, respectively `m`, terms and using `sum_{j>=n} 3^{-j} = 3^{-(n-1)}/2`, `sum_{j>=m} 4^{-j} = 4^{-(m-1)}/3`,

  `C_{1/3}` lies in `2*3^{-n} (A_n + [0,1/2])`,  `C_{1/4}` lies in `3*4^{-m} (B_m + [0,1/3])`.

For `lambda_{n,m} := (2/3) 4^m/3^n` we have `3*4^{-m} lambda_{n,m} = 2*3^{-n}`, so `K_{lambda_{n,m}}` lies in `2*3^{-n} (A_n + B_m + [0,5/6])` and

  `f(lambda_{n,m}) <= (5/3) 3^{-n} #(A_n + B_m)`.

Let `e > 0`. Since the lower density of `S` is 0, there are arbitrarily large `N` with `#(S n [0,N)) <= e N`. Take `3^n <= N < 3^{n+1}` and `4^m <= N < 4^{m+1}`. The largest element of `A_n + B_m` is `(3^n-1)/2 + (4^m-1)/3 < N`, so `A_n + B_m` lies in `S n [0,N)`, and `f(lambda_{n,m}) <= (5/3)(3/N) e N = 5e`. Moreover `1/6 < lambda_{n,m} < 2`. So there are `lambda_i` in `[1/6,2]` with `f(lambda_i) -> 0`.

**Step 5: small values everywhere.** The numbers `3^p 4^{-q}`, `p, q >= 0`, are dense in `(0,infinity)`: since `log 3/log 4` is irrational (`3^u = 4^v` is impossible for `u, v >= 1` by parity), the numbers `p log 3` with `p >= p_0` are dense modulo `log 4` for every `p_0`, and for a target `x` and large `p` the corresponding integer `q` is positive. Let `V` be an open interval in `(0,infinity)`. For every `lambda` in `[1/6,2]` there is a pair `(p,q)` with `3^p 4^{-q} lambda` in `V`; this holds for an open set of `lambda`; by compactness finitely many pairs suffice for all `lambda` in `[1/6,2]`. Let `P` be the largest `p` among them. For every `i` there is one of these pairs with `lambda_i' := 3^p 4^{-q} lambda_i` in `V`, and `f(lambda_i') <= 3^P f(lambda_i) -> 0` by Step 3. So `inf_V f = 0`.

**Step 6: conclusion.** By Steps 1, 2, 5 the sets `G_k = {lambda != 0 : f(lambda) < 1/k}` are open and dense in the real line. By Baire's theorem `Z = {lambda != 0 : f(lambda) = 0}`, the intersection of the `G_k`, is a dense `G_delta` set. `Z n (0,infinity)` is uncountable: otherwise the sets `(0,infinity) minus {z}`, `z` in `Z`, together with the `G_k` would be countably many dense open sets with empty intersection in `(0,infinity)`. Since `C_{1/4} + lambda C_{1/3} = lambda K_{1/lambda}`, we have `Leb(C_{1/4} + lambda C_{1/3}) = 0` if and only if `1/lambda` is in `Z`; the map `lambda -> 1/lambda` is a bijection of `(0,infinity)`. Finally `d_{1/3} + d_{1/4} = log 2/log 3 + 1/2 > 1`, because `log 2/log 3 > 1/2` (`4 > 3`). QED

### 6.1 The density theorem (so that no black box is needed)

The statement was compared with the source (Appendix B.4 of arXiv:2605.22763v2, "Erdos #125"): same sets `A`, `B`, same conclusion. The proof there is elementary. I read it after my proof of Theorem 2 was on file, checked it, and rewrite it here.

**Lemma 2.** For every `N_0 >= 1` there is `N > N_0` with `#(S n [0,N))/N <= (9/10) #(S n [0,N_0))/N_0`.

*Proof.* Let `k, m >= 1` and `M = min(3^k, 4^m)`. Let `x` be in `S`, `x < M N_0`, and write `x = a+b` with `a = 3^k a' + a''`, `b = 4^m b' + b''`, where `a'` is in `A`, `b'` in `B`, `0 <= a'' <= (3^k-1)/2`, `0 <= b'' <= (4^m-1)/3`. Put `y = a'+b'`, an element of `S`. Then `M y <= x < M N_0`, so `y < N_0`, and also `a', b' < N_0`. The integer `c = x - M y = (3^k-M) a' + (4^m-M) b' + a'' + b''` satisfies

  `0 <= c <= C := |4^m-3^k| N_0 + (3^k-1)/2 + (4^m-1)/3`.

Since `x = M y + c` is determined by `(y,c)`, we get `#(S n [0,M N_0)) <= (C+1) #(S n [0,N_0))`. As `log 3/log 4` is irrational, there are `k, m -> infinity` with `4^m/3^k -> 1`; then `(C+1)/M -> 1/2+1/3 = 5/6 < 9/10`. Take `N = M N_0`. QED

Iterating Lemma 2 gives `N_r -> infinity` with `#(S n [0,N_r))/N_r <= (9/10)^r`. So the lower density of `S` is 0.

*Remark.* The only property of the pair (3,4) used in Section 6 is multiplicative independence and `1/2 + 1/3 < 1`. The same proof works for `C_{1/m} + lambda C_{1/n}` with multiplicatively independent `m, n >= 3`, `1/(m-1) + 1/(n-1) < 1`. The sum of the dimensions exceeds 1 also for the pairs (3,5) and (3,6). (This generality is known, see Section 8.)

## 7. Tests of the program (not part of the proof)

- *Finer partitions.* With 12002 and 19203 slabs (`Q = 5000, 8000`) check 1 holds again, and the interval at `mu = 1` grows to `[-0.99983, 0.99983]` and `[-0.99996, 0.99996]`. With 2402 slabs (`Q = 1000`) the method finds nothing: the partition is too coarse.
- *Explicit digits.* For 60 random `t` in `[0.7,1.3]` and for `t = 0.7, 1, 1.3, 0.0002, 1.9998`, following the maps inside `R` for 40 steps produced digits with `|t-(x+y)| < 3*10^{-10}`; the identity in the proof of Lemma 1 was checked exactly in each case. The same test for `lambda = 1/1000, 37/1000, 9/20, 22/7, 733/100, 5000, -5/2` (after the rescaling of Section 5, 11 points of the interval each) gave no failure.
- *Controls.* For the pair (1/3, 1/4) the same program finds no recurrent set (722 and 2402 slabs), as it must by Theorem 2: a slab with a nondegenerate interval would give positive measure on an open set of `lambda`. For (1/5, 1/5), where the sum of the dimensions is below 1, it finds nothing. For (0.34, 0.34), where the gap lemma applies, it finds a set at once. The method is one-sided: a set that passes check 1 or check 2 is a proof, but finding nothing proves nothing.

## 8. Literature

**Theorem 1.** M. Pourbarat, *Stable intersection of middle-alpha Cantor sets*, Commun. Contemp. Math. 17 (2015), DOI 10.1142/S0219199715500303, arXiv:1306.5879, Theorem 2 and Proposition 3: for `a = 1.0321^{-40} = 0.282571839...`, `b = 1.0321^{-31} = 0.375512917...` the product of the thicknesses is 0.98006, the pair has a stable intersection, and `C_a - lambda C_b` contains an interval for every `lambda != 0`. Here `log b/log a = 31/40` is rational. Y. Takahashi (*Sums of two homogeneous Cantor sets*, arXiv:1710.10066, introduction) quotes this result as giving a nonempty open set of pairs with thickness product below 1 for which `C_a + C_b` has interior. The pair of Theorem 1 is this pair rounded to four decimals (differences `2.8*10^{-5}` and `-1.3*10^{-5}`). So the phenomenon is known, and by stability it holds for some pairs with irrational `log b/log a` near Pourbarat's pair, but I found no explicit size of that neighbourhood and no source that covers the named pair. What Theorem 1 adds: explicit rational ratios with irrational `log b/log a`, an explicit interval, and an exact certificate.
Consistency: by M. Pourbarat, *On the arithmetic difference of middle Cantor sets*, Discrete Contin. Dyn. Syst. 38 (2018), DOI 10.3934/dcds.2018186, Theorem 2 (i), `C_a + lambda C_b` is never the full interval `[0,1+lambda]` when the thickness product is below 1 and `log b/log a` is irrational. This agrees with the interval `[0.00018, 1.99982]` found here.

**Theorem 2 is not new.** F. Nazarov, Y. Peres, P. Shmerkin, *Convolutions of Cantor measures without resonance*, Israel J. Math. 187 (2012), 93-116, arXiv:0905.3850, prove for (1/3, 1/4) that the convolution of the natural measures is singular for a dense `G_delta` set of `lambda` (Theorem 4.1), and write in Section 5: "Theorem 4.1 suggests that C_a + lambda C_b may have zero Lebesgue measure for some nonzero values of lambda if 1/a and 1/b are Pisot numbers, but we do not have a proof." This was answered by
- J. Branch, *Zero-length projections of independent Cantor sets*, preprint, version 1.0.1, 1 December 2026. According to the next item, its Theorem 1(1) gives a dense `G_delta` set of positive `lambda` with `Leb(C_{1/3} + lambda C_{1/4}) = 0`, and the same for digits `0,...,d` in base `p` and `0,...,e` in base `q` with `d/(p-1) + e/(q-1) < 1`. I did not find the text itself, only this description.
- *Zero-length projections of multiplicatively invariant sets*, anonymous preprint (automated assistance disclosed), aiXiv 2612.02339v3, 7 December 2026, Theorems 1.1 and 3.2. I read this proof. It is short and complete, and different from Section 6: if `|lambda 3^n - 4^m|` tends to 0 along a sequence `n, m -> infinity`, then `3^n` times the (rescaled) sum set avoids a fixed interval modulo 1 up to a small error, so the set has measure 0; such `lambda` form a dense `G_delta` set.

Both preprints are earlier than this report and must be cited if Theorem 2 is used. The density theorem quoted in the statements file does not mention the consequence for Cantor sets.

Not claimed and not found: anything about `Leb(C_{1/3} + C_{1/4})`.

## 9. Program for Theorem 1

Python 3, standard library only. Check 1 takes about one second, check 2 about half a minute.

```python
# Exact integer certificate for Theorem 1.  Unit of length 1/D.  a=1413/5000, b=751/2000.
import sys
D  = 10**8
Q  = int(sys.argv[1]) if len(sys.argv)>1 else 4000        # slabs mu_{k+1} = mu_k + floor(mu_k/Q)
lo = int(sys.argv[2]) if len(sys.argv)>2 else 30119421    # mu_0   = lo/D
hi = int(sys.argv[3]) if len(sys.argv)>3 else 332011692   # last grid point is the first one >= hi/D
al = 3587*D//10000                                        # alpha = (1-a)/2 = 3587/10000 exactly
fl = lambda p,q: p//q                                     # exact floor and ceiling for q>0
ce = lambda p,q: -((-p)//q)
M=[lo]
while M[-1]<hi: M.append(M[-1]+M[-1]//Q)
K=len(M)-1
def slabs(num_lo,num_hi,den):
    """all j such that [M_j,M_{j+1}] meets [num_lo/den,num_hi/den]; None if this interval is not inside [M_0,M_K]"""
    if num_lo<den*M[0] or num_hi>den*M[K]: return None
    l,r=0,K-1
    while l<r:                                            # smallest j with M_{j+1} >= num_lo/den
        m=(l+r)//2
        if den*M[m+1]>=num_lo: r=m
        else: l=m+1
    j=l; out=[]
    while j<K and den*M[j]<=num_hi: out.append(j); j+=1
    return out
SA=[slabs(5000*M[k],5000*M[k+1],1413) for k in range(K)]  # slabs met by mu/a
SB=[slabs(751*M[k],751*M[k+1],2000)   for k in range(K)]  # slabs met by b*mu
def meet(x,y):
    out=[]; i=j=0
    while i<len(x) and j<len(y):
        l=max(x[i][0],y[j][0]); r=min(x[i][1],y[j][1])
        if l<=r: out.append((l,r))
        if x[i][1]<y[j][1]: i+=1
        else: j+=1
    return out
def join(v):
    v.sort(); out=[]
    for l,r in v:
        if l>r: continue
        if out and l<=out[-1][1]: out[-1]=(out[-1][0],max(out[-1][1],r))
        else: out.append((l,r))
    return out
def preimage(R,k):
    """subset of {c : for every mu in slab k one fixed map A+,A-,B+ or B- sends (mu,c) into R}"""
    J=[]
    if SA[k]:
        S=R[SA[k][0]]
        for j in SA[k][1:]: S=meet(S,R[j])
        for l,r in S:                                     # c = +-alpha + a*c'
            u=ce(1413*l,5000); v=fl(1413*r,5000)
            J.append((u+al,v+al)); J.append((u-al,v-al))
    if SB[k]:
        S=R[SB[k][0]]
        for j in SB[k][1:]: S=meet(S,R[j])
        bh=ce(1249*M[k+1],4000); bl=fl(1249*M[k],4000)    # beta*mu lies in [bl,bh], beta=1249/4000
        for l,r in S: J.append((l+bh,r+bl)); J.append((l-bl,r-bh))   # c = c' +- beta*mu
    return join(J)
R=[[(-(D+M[k])//2-1,(D+M[k])//2+1)] for k in range(K)]
dep=[(SA[k] or [])+(SB[k] or []) for k in range(K)]
dirty=[True]*K; rounds=0
while any(dirty):
    new=[False]*K; rounds+=1
    for k in range(K):
        if dirty[k] or any(new[j] for j in dep[k]):
            n=meet(R[k],preimage(R,k))
            if n!=R[k]: R[k]=n; new[k]=True
    dirty=[any(new[j] for j in dep[k]) for k in range(K)]
# ---------- check 1 of (P): preimages, integers only ----------
ok=all(meet(R[k],preimage(R,k))==R[k] for k in range(K))
one=[k for k in range(K) if M[k]<=D<=M[k+1]]
ii =all(any(l<=-3*D//10 and r>=3*D//10 for l,r in R[k]) for k in one)
def cover(k): return max((r-l for l,r in R[k]),default=-1)
iii=all(cover(k)>0 for k in range(K)) and 751*M[K]>=2000*M[0]
print("slabs",K,"mu range",M[0]/D,M[K]/D,"rounds",rounds,"intervals",sum(map(len,R)))
print("check 1 of (P):",ok," [-0.3,0.3] in the slabs of mu=1:",ii,[[(l/D,r/D) for l,r in R[k]] for k in one])
print("every slab has a nondegenerate interval, range covers a factor 1/b:",iii)
# ---------- check 2 of (P): forward images of small boxes, exact fractions; uses only D, M, R ----------
from fractions import Fraction as F
from bisect import bisect_left
a,b=F(2826,10000),F(3755,10000); mu=[F(x,D) for x in M]; S=[[(F(l,D),F(r,D)) for l,r in x] for x in R]
def touched(m0,m1):                                       # slabs that meet [m0,m1]
    j=max(bisect_left(mu,m0)-1,0)
    while j<K and mu[j]<=m1:
        if mu[j+1]>=m0: yield j
        j+=1
def inside(m0,m1,c0,c1):                                  # is the box [m0,m1]x[c0,c1] contained in R ?
    return m0>=mu[0] and m1<=mu[K] and all(any(l<=c0 and c1<=r for l,r in S[j]) for j in touched(m0,m1))
def images(m0,m1,c0,c1):                                  # smallest boxes containing the four images of a box
    for s in (1,-1): yield m0/a,m1/a,(c0-s*(1-a)/2)/a,(c1-s*(1-a)/2)/a
    for t in (1,-1):
        v=[c-t*(1-b)/2*m for c in (c0,c1) for m in (m0,m1)]; yield b*m0,b*m1,min(v),max(v)
boxes=bad=0
for k in range(K):
    P=set()                                               # cut points where an image box can touch an endpoint of R
    for s in (1,-1):
        for j in touched(mu[k]/a,mu[k+1]/a): P|={a*e+s*(1-a)/2 for I in S[j] for e in I}
        for j in touched(mu[k]*b,mu[k+1]*b): P|={e+s*(1-b)/2*m for I in S[j] for e in I for m in (mu[k],mu[k+1])}
    for l,r in S[k]:
        c=[l]+sorted(p for p in P if l<p<r)+[r]
        for u,v in zip(c,c[1:]):
            boxes+=1; bad+=not any(inside(*x) for x in images(mu[k],mu[k+1],u,v))
print("check 2 of (P): boxes",boxes,"boxes without an image inside R:",bad)
```
