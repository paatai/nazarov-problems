# Curated by Paata Ivanisvili
# Attempts to refute Statements 1 and 2 with S = one interval of length 1: then A_eta(Sigma,S) = u_Sigma(eta) and A(S,Sigma) = max u_Sigma.
# Clusters = single intervals; r = max sigma_j/d_j with d_j = distance to the longer ones.  Ratio = (max of u_Sigma over K_2,...,K_P)/beta.
import numpy as np
def solve(iv, n=24):
    N = len(iv); c = np.array([(a+b)/2 for a, b in iv]); h = np.array([(b-a)/2 for a, b in iv]); s = np.cos((np.arange(n)+0.5)*np.pi/n); j = np.arange(n)
    U = np.sin((j[None]+1)*np.arccos(s)[:, None])/np.sin(np.arccos(s))[:, None]; A = np.zeros((N*n, N*n))
    for i in range(N):
        x = c[i]+h[i]*s
        for k in range(N):
            if i == k: A[i*n:(i+1)*n, k*n:(k+1)*n] = (j+1)*U/h[i]
            else:
                X = (x-c[k])/h[k]; sg = np.sign(X); X = np.abs(X); q = np.sqrt(X*X-1)
                A[i*n:(i+1)*n, k*n:(k+1)*n] = -(j+1)*(1/(X+q))[:, None]**(j+1)/q[:, None]*(sg[:, None]**j)/h[k]
    co = np.linalg.solve(A, np.ones(N*n)).reshape(N, n); t = (np.arange(200)+0.5)*np.pi/200
    return np.array([(co[k][None]*np.sin((j[None]+1)*t[:, None])).sum(1).max() for k in range(N)])      # max of u on each interval
def order(iv): return sorted(iv, key=lambda p: -(p[1]-p[0]))
def dist(a, b): return max(a[0]-b[1], b[0]-a[1])
def params(iv):
    I = order(iv); s = [b-a for a, b in I]; d = [None]+[min(dist(I[i], I[j]) for i in range(j)) for j in range(1, len(I))]
    return I, np.array(s), d
def beta1(iv):
    I, s, d = params(iv); r = max(s[j]/d[j] for j in range(1, len(I))); h, M = s[0], s[1]; return 0.5*np.sqrt(M*(1+r)*(M+r*h)), r, h, M
def fill(a, b, r, L):
    if L == 0: return []
    G = b-a; s = r*G/(2+r); m = (a+b)/2; return fill(a, m-s/2, r, L-1)+[(m-s/2, m+s/2)]+fill(m+s/2, b, r, L-1)
def report(name, iv):
    I = order(iv); u = solve(iv); lk = {p: v for p, v in zip(iv, u)}; b, r, h, M = beta1(iv); m2 = max(lk[p] for p in I[1:]); m = max(u)
    print('%-44s P=%3d r=%.3f h/M=%.2f  max_{i>=2} u/beta = %.4f   (max u-(h-M)/2)/beta = %.4f' % (name, len(iv), r, h/M, m2/b, (m-(h-M)/2)/b), flush=True); return m2/b
if __name__ == '__main__':
    for r in [.3, 1, 3, 10]:
        for N in [2, 3, 5]:
            for L in [0, 1, 2, 3, 4]:
                if N*2**L > 90: continue
                G = 1/r; iv = []
                for i in range(N):
                    iv.append((i*(1+G), i*(1+G)+1)); 
                    if i < N-1: iv += fill(i*(1+G)+1, (i+1)*(1+G), r, L)
                report('periodic N=%d, Cantor filling depth %d' % (N, L), iv)
