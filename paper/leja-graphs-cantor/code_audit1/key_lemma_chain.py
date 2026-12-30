# Curated by Paata Ivanisvili
# Own test of the proof of Corollary 6 on the unit circle, Z = Brownian motion (hits F at the two neighbours of x_0,
# with weights inversely proportional to the arcs; epsilon=1, so C_0=exp(1+log 3)). For random points x_0,...,x_q:
# A = log I_tau (exact, dynamic programming), B = expectation of the right side along the random chain (exact),
# E = the upper bound l + E log|rho_0-x_0|/|x_q-x_0| + sum_{i in S}(C_0+l+log+ r_i/t_i). Checked: A<=B<=E, and
# E/((1+l) log(eD/Delta)) stays bounded. Half of the examples have |x_q-x_0| << Delta.
import numpy as np
rng = np.random.default_rng(3); C0 = np.exp(1+np.log(3)); TAU = 2*np.pi
ch = lambda a, b: 2*abs(np.sin((a-b)/2))
worst = [0, -1e9, -1e9, 0]
for trial in range(3000):
    q = int(rng.integers(1, 60)); tau = [1, .5, .05][trial % 3]; l = np.log(1/tau)
    kind = trial % 4
    r = np.exp(rng.uniform(np.log(1e-4), np.log(3.1), q))*rng.choice([-1, 1], q)
    if kind == 1: r = rng.uniform(.01, 3.1, q)*rng.choice([-1, 1], q)
    if kind >= 2: r[-1] = 10**rng.uniform(-9, -5)*rng.choice([-1, 1])
    x = np.concatenate([[0.], r]); d0 = ch(x[1:], 0); D = d0.max(); Dl = d0[:-1].min() if q > 1 else D
    # exact I_tau: best chain from the right end; f[n]=min over chains n=n_l<...<n_m=q of the products over j>=n
    lg = np.log(np.maximum(ch(x[:, None], x[None, :]), 1e-300)); f = np.full(q+1, np.inf); f[q] = 0
    for n in range(q-1, -1, -1):
        best = np.inf
        for k in range(n+1, q+1):
            best = min(best, f[k]+l+lg[k, n:k].sum())
        f[n] = best
    A = f[0]-np.log(d0).sum()
    # reduction: F_q={x_q}, go down
    def hit(F):                                   # law of the hitting point of F from x_0=0
        pos = np.mod(x[F], TAU); i, j = np.argmin(pos), np.argmax(pos)
        if i == j: return {F[i]: 1.}
        u, v = pos[i], TAU-pos[j]; return {F[i]: v/(u+v), F[j]: u/(u+v)}
    F = [q]; S = []; E = 0; dist = hit(F); mult = {q: l}      # B: expectation of chain sum
    B = 0; law = [None]*q; law[q-1] = dist
    for i in range(q-1, 0, -1):
        cost = sum(p*lg[b, i] for b, p in law[i].items())-np.log(d0[i-1])
        B += cost
        if cost > 1e-13:
            ri = min(ch(x[b], x[i]) for b in F); ti = d0[i-1]
            assert ti < C0*ri*(1+1e-9) and cost <= C0+max(0, np.log(ri/ti))+1e-9
            S.append(i); E += C0+l+max(0, np.log(ri/ti)); F = F+[i]
            new = hit(F); B += l*new.get(i, 0.)     # probability of a new index n_l = i
            law[i-1] = new
        else: law[i-1] = law[i]
    e0 = sum(p*np.log(d0[b-1]) for b, p in law[0].items())-np.log(d0[q-1])
    B += l+e0; E += l+e0
    assert A <= B+1e-8 and B <= E+1e-8, (A, B, E)
    if d0[-1] < Dl: worst[1] = max(worst[1], e0-(np.log(3)+C0))
    else: worst[2] = max(worst[2], e0-np.log(D/Dl))
    worst[0] = max(worst[0], E/((1+l)*np.log(np.e*D/Dl))); worst[3] = max(worst[3], A/((1+l)*np.log(np.e*D/Dl)))
print("3000 examples: A<=B<=E always. max E/((1+l)log(eD/Delta)) = %.2f, max A/((1+l)log(eD/Delta)) = %.2f" % (worst[0], worst[3]))
print("|x_q-x_0|<Delta: max of E log(|rho_0-x_0|/h)-(log 3+C_0) = %.2f (<=0);  otherwise max of E log(..)-log(D/Delta) = %.2f (<=0)" % (worst[1], worst[2]))
