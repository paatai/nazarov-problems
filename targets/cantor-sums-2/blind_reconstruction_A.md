Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): sums of two central Cantor sets (N190)

First version saved 22 December 2026, 00:10 PT. Only `blind_statements_A.md` was read. No literature was searched before the proofs below were written down. Work started 21 December 2026, 23:26 PT.

## 1. Verdicts

| Claim | Verdict | How |
|---|---|---|
| Theorem 1 (i) | **VALID** | by hand (Section 3) |
| Theorem 1 (ii) | **VALID** | recurrent set, exact integer arithmetic (Sections 2, 4). Much more is true: `C_a + C_b` contains `[0.0002, 1.9998]` |
| Theorem 1 (iii) | **VALID** | same recurrent set and rescaling (Section 5) |
| Theorem 2 | **VALID**, given the quoted density theorem | upper semicontinuity, a scaling inequality and Baire (Section 6) |

No correction of the statements is needed.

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

Output of the program:

```
slabs 9602 mu range 0.30119421 3.32057938 rounds 22 intervals 16907
(P) every slab interval is covered by preimages: True
slabs containing mu=1: [4800] [[(-0.99982323, 0.99982323)]]  contains [-0.3,0.3]: True
every slab has a nondegenerate interval and mu range covers a factor 1/b: True  shortest longest interval: 0.20167534
```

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

## 7. Program for Theorem 1

Python 3, standard library only, about one second.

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
# ---------- the verification proper (independent of how R was found) ----------
ok=all(meet(R[k],preimage(R,k))==R[k] for k in range(K))
one=[k for k in range(K) if M[k]<=D<=M[k+1]]
ii =all(any(l<=-3*D//10 and r>=3*D//10 for l,r in R[k]) for k in one)
def cover(k): return max((r-l for l,r in R[k]),default=-1)
iii=all(cover(k)>0 for k in range(K)) and 751*M[K]>=2000*M[0]
print("slabs",K,"mu range",M[0]/D,M[K]/D,"rounds",rounds,"intervals",sum(map(len,R)))
print("(P) every slab interval is covered by preimages:",ok)
print("slabs containing mu=1:",one,[[(l/D,r/D) for l,r in R[k]] for k in one]," contains [-0.3,0.3]:",ii)
print("every slab has a nondegenerate interval and mu range covers a factor 1/b:",iii," shortest longest interval:",min(cover(k) for k in range(K))/D)
```
