# Curated by Paata Ivanisvili
# Audit 1, numerical checks for Sections 2-4 (evidence only): Lemma 2.2, formula (3.1), Lemma 3.1, Proposition 4.1; Lemma 2.2 against Yan 2018, Theorem 2 (k=2).
import numpy as np, itertools
rng = np.random.default_rng(1)
def logcoef(al, M):                       # Taylor coefficients 0..M of log(1+conj(al_0) z f_1), Schur parameters al_0..al_M
    N = M+1; f = np.zeros(N, complex)
    for a in al[:0:-1]:
        zf = np.concatenate([[0], f[:-1]]); num = zf.copy(); num[0] += a; den = np.conj(a)*zf; den[0] += 1; q = np.zeros(N, complex)
        for k in range(N): q[k] = num[k]-sum(den[i]*q[k-i] for i in range(1, k+1))
        f = q
    u = np.conj(al[0])*np.concatenate([[0], f[:-1]]); out = np.zeros(N, complex)
    for k in range(1, N): out[k] = u[k]-sum(j*out[j]*u[k-j] for j in range(1, k))/k
    return out
def h(al, W):                             # local term of Section 2.2
    M = max(W); c = logcoef(np.asarray(al, complex), M); return -W[0].real*np.log(1-abs(al[0])**2)+2*np.real(sum(W[-j]*c[j] for j in range(1, M+1)))
def weight(th, ms, extra=None):
    p = np.array([1.0+0j])
    for t, m in zip(th, ms):
        for _ in range(m): p = np.convolve(p, [-0.5*np.exp(1j*t), 1, -0.5*np.exp(-1j*t)])
    if extra is not None: p = np.convolve(p, extra)
    M = (len(p)-1)//2; return {j: p[j+M] for j in range(-M, M+1)}
Wv = lambda W, t: sum(W[j]*np.exp(1j*j*t) for j in W).real
def kappa4(W, a, b, c, d): return (Wv(W, a)+Wv(W, b)+Wv(W, c)+Wv(W, d)+(Wv(W, c)+Wv(W, d)-Wv(W, a)-Wv(W, b))/np.tan((c-a)/2)/np.tan((c-b)/2))/8
def yan(W, x, y):                         # -(1/2) sum_{p,q} H(a_p b_q)/((1-a_s/a_p)(b_q/b_t-1)),  a_p = prod_{s>=p} y_s prod_{s>p} x_s,  b_q = prod_{s<=q} x_s y_s
    a = [y[0]*y[1]*x[1], y[1]]; b = [x[0]*y[0], x[0]*y[0]*x[1]*y[1]]; H = lambda z: sum(W[j]*z**j for j in W)
    return -sum(H(a[p]*b[q])/((1-a[1-p]/a[p])*(b[q]/b[1-q]-1)) for p in (0, 1) for q in (0, 1))/2
W = weight([0.7, -1.1], [2, 1], [0.2-0.1j, 1, 0.2+0.1j]); M = max(W); a, b, c = 0.3, 1.9, -0.8; d = a+b-c; n = np.arange(M+1); ph = 2*np.pi*np.arange(8)/8
for s in (0.04, 0.02):
    tot = sum(h(s*(np.exp(1j*(p-a*n))+np.exp(1j*(q-b*n))+np.exp(1j*(r-c*n))+np.exp(-1j*d*n)), W)*np.exp(1j*(p+q-r)) for p, q, r in itertools.product(ph, repeat=3))/512/s**4
    print('Lemma 2.2: quartic coefficient from the local terms (amplitude %.2f) %.6f, formula %.6f' % (s, tot.real/4, kappa4(W, a, b, c, d)))
x, y = [np.exp(-1j*c), np.exp(-1j*d)], [np.exp(1j*a), np.exp(1j*b)]
print('Lemma 2.2 against the symmetrized case k=2 of Yan 2018, Theorem 2: %.12f %.12f' % (np.mean([yan(W, (x[i], x[1-i]), (y[j], y[1-j])) for i in (0, 1) for j in (0, 1)]).real, kappa4(W, a, b, c, d)))
def mean(al, W): P = len(al); return np.mean([h([al[(k+i) % P] for i in range(max(W)+1)], W) for k in range(P)])
def lyap(al, W, N=200000):
    t = (np.arange(N)+0.5)*2*np.pi/N; z = np.exp(1j*t); T = [np.ones(N)+0j, np.zeros(N)+0j, np.zeros(N)+0j, np.ones(N)+0j]
    for u in al:
        r = np.sqrt(1-abs(u)**2); m = [z/r, u/r*np.ones(N), np.conj(u)*z/r, np.ones(N)/r]; T = [T[0]*m[0]+T[1]*m[2], T[0]*m[1]+T[1]*m[3], T[2]*m[0]+T[3]*m[2], T[2]*m[1]+T[3]*m[3]]
    tr = T[0]+T[3]; D = np.sqrt(tr**2/4-z**len(al)); return 2/len(al)*np.mean(sum(W[j]*np.exp(1j*j*t) for j in W).real*np.log(np.maximum(abs(tr/2+D), abs(tr/2-D))))
W = weight([np.pi/3, -np.pi/3, np.pi], [2, 2, 1]); al = 0.2*(rng.normal(size=5)+1j*rng.normal(size=5)); print('(3.1): mean of the local terms %.10f, (2/P) int W log r %.10f' % (mean(al, W), lyap(al, W)))
def frozen(t2, t1, zeta, t, P):
    W = weight(t2+t1, [2]*len(t2)+[1]*len(t1)); n = np.arange(P); taus = []
    for b, c, d in itertools.product(t2, repeat=3):
        if all(abs(np.exp(1j*(c+d-b))-np.exp(1j*x)) > 1e-6 for x in t2+t1+taus): taus.append(c+d-b)
    k = 2*len(taus); f = lambda v: mean(t*sum(z*np.exp(-1j*x*n) for z, x in zip(zeta, t2))+t**3*sum((v[2*i]+1j*v[2*i+1])*np.exp(-1j*x*n) for i, x in enumerate(taus)), W)/t**6
    if k:
        I = np.eye(k); g = np.array([(f(e)-f(-e))/2 for e in I]); Q = np.array([[(f(e+u)-f(e-u)-f(u-e)+f(-e-u))/4 for u in I] for e in I]); v = -np.linalg.solve(Q, g)
    else: v = np.zeros(0)
    wk = lambda x: (Wv(W, x+1e-2)+Wv(W, x-1e-2))/2e-8; return f(v), 2*sum(wk(x)*abs(z)**6 for x, z in zip(t2, zeta)), len(taus)
for t2, t1, P in (([0.0, np.pi], [], 2), ([0.0, 2*np.pi/3], [], 3), ([0.0, 2*np.pi/5, -2*np.pi/5], [np.pi], 10), ([np.pi/6, -np.pi/6, np.pi], [0.0], 12), ([np.pi/4, 3*np.pi/4, -np.pi/4], [5*np.pi/4], 8)):
    z = (rng.normal(size=len(t2))+1j*rng.normal(size=len(t2)))/1.4; r = [frozen(t2, t1, z, t, P) for t in (0.06, 0.03)]
    print('Lemma 3.1, %d points of type 2, #Theta=%d: min over v of mean/t^6 at t=0.06, 0.03: %.5f %.5f; bound 2 sum w|zeta|^6 = %.5f' % (len(t2), r[0][2], r[0][0], r[1][0], r[1][1]))
def Hint(al, W):
    n = len(al); N = 8*(n+max(W)+4); t = 2*np.pi*np.arange(N)/N; z = np.exp(1j*t); f = np.zeros(N, complex); lg = np.zeros(N)
    for u in al[::-1]: zf = z*f; den = 1+np.conj(u)*zf; f = (u+zf)/den; lg += -np.log(1-abs(u)**2)+2*np.log(abs(den))
    return np.mean(sum(W[j]*np.exp(1j*j*t) for j in W).real*lg)
def Dcal(al, th, ms, d0=0.12):
    N = 4*len(al); fa = np.fft.ifft(np.concatenate([al, np.zeros(N-len(al))]))*N; phi = 2*np.pi*np.arange(N)/N; wr = lambda x: (x+np.pi) % (2*np.pi)-np.pi
    chi = lambda x: np.where(abs(x) <= 1, 1.0, np.where(abs(x) >= 2, 0.0, 0.5*(1+np.cos(np.pi*(abs(x)-1))))); v = fa.copy(); E = 0
    for t, m in zip(th, ms): b = chi(wr(phi-t)/d0)*fa; v = v-b; E += np.mean(abs(wr(phi-t)**m*b)**2)+np.sum(abs(np.fft.fft(b)/N)**(2*m+2))
    return E+np.mean(abs(v)**2)
th, ms = [0.9, -1.7, 2.6], [2, 1, 2]; W = weight(th, ms); q = []
for k in range(45):
    L = int(rng.choice([60, 150, 300])); n = np.arange(8*L); env = np.exp(-((n-4*L)/L)**2/2); e = rng.choice([0.03, 0.06, 0.1])
    al = sum(e*(rng.normal()+1j*rng.normal())/2*np.exp(1j*rng.normal()*n/L)*env*np.exp(-1j*t0*n) for t0 in th)
    if k % 3 == 0: al = al+e**3*(rng.normal(size=len(n))+1j*rng.normal(size=len(n)))*env
    if k % 3 == 1: al = al+3*e**3*np.exp(-1j*(th[0]+th[2]-th[1])*n)*env
    q.append(Hint(al, W)/Dcal(al, th, ms))
print('Proposition 4.1, critical points 0.9 (2), -1.7 (1), 2.6 (2), complex wave packets: H/D between %.3f and %.3f' % (min(q), max(q)))
