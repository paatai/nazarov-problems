"""Sign of Im k_l(tau), k_l(tau)=Gamma((l+s+i tau)/2)Gamma((l-1-i tau)/2)/[Gamma((l+d-s-i tau)/2)Gamma((l+d+1+i tau)/2)],
for integer pairs (n,d), l=0..6. b_l(tau)=c(s,d) tau Im k_l(tau), so b_l>=0 iff Im k_l>=0 for tau>0.
Reports, for every l, the pairs for which Im k_l changes sign on a grid of tau>0."""
from mpmath import mp, gamma, mpc, mpf, im
mp.dps = 25
taus = [mpf(10)**(mpf(j)/8) for j in range(-24, 17)]
def k(l, s, d, t):
    return gamma(mpc(l+s, t)/2)*gamma(mpc(l-1, -t)/2)/(gamma(mpc(l+d-s, -t)/2)*gamma(mpc(l+d+1, t)/2))
neg = {l: [] for l in range(7)}
for d in range(3, 31):
    for n in range(2, d):
        for l in range(7):
            m = min(im(k(l, n, d, t)) for t in taus)
            if m < 0: neg[l].append((n, d))
for l in range(7):
    print("l=%d: pairs (n,d), d<=30, with Im k_l<0 somewhere: %d   smallest d: %s   examples %s" % (l, len(neg[l]), min([p[1] for p in neg[l]], default=None), neg[l][:8]))
