# Curated by Paata Ivanisvili
"""Exact (nonlinear) section functional for bodies of revolution given by the support function.
  h(t), t=<v,e>;  w=h-t h' (latitudinal radius), r=sqrt(1-t^2) w, x=t h+(1-t^2)h', m=dx/dt=w-(1-t^2)w'/t (meridian radius).
  z=1-<u,e>^2.  Section by the plane of slope lambda=(1-z)/z through the axis point p:
     Gam(t;z,p)=z(1-t^2)w^2-(1-z)(x-p)^2,   J(z,p)=int Gam^nu m dt,  M_K=const*z^{-(d-1)/2} max_p J.
  Projections: P_K is determined by the even part of W=w^{d-1}.  K2: W2=W1+psi (psi odd, zero for |t|<=t0)."""
import numpy as np
from numpy.polynomial import polynomial as Po, chebyshev as Ch, legendre as Le


class Body:
    def __init__(self, d, acoef, t0=None, psi=None, Nc=90):
        """acoef: coefficients of the odd polynomial a(t) (list for t^0,t^1,...); h1=1+a.  psi: callable on [t0,1] returning (psi,psi')."""
        self.d, self.nu = d, (d - 2) / 2
        h = np.array(acoef, float); h[0] += 1
        self.h = h; self.dh = Po.polyder(h); self.ddh = Po.polyder(h, 2)
        self.w1 = Po.polysub(h, Po.polymulx(self.dh)); self.dw1 = Po.polyder(self.w1)
        self.t0 = t0; self.cor = None
        if psi is not None:
            s = np.cos(np.pi * (np.arange(Nc) + .5) / Nc); t = t0 + (1 - t0) * (s + 1) / 2
            P, dP = psi(t); self.cor = {}
            for sg in (1, -1):
                w1, dw1 = Po.polyval(sg * t, self.w1), Po.polyval(sg * t, self.dw1)
                W2 = w1 ** (d - 1) + sg * P
                w2 = W2 ** (1 / (d - 1))
                # derivative with respect to the signed variable
                dw2 = ((d - 1) * w1 ** (d - 2) * dw1 + dP) / ((d - 1) * w2 ** (d - 2))
                cw = Ch.chebfit(s, w2 - w1, Nc - 1); cdw = Ch.chebfit(s, dw2 - dw1, Nc - 1)
                ci = Ch.chebint(Ch.chebfit(s, (w2 - w1) / t ** 2, Nc - 1), lbnd=-1) * (1 - t0) / 2   # int_{t0}^{|t|} (w2-w1)/tau^2
                self.cor[sg] = (cw, cdw, ci)

    def fun(self, t):
        """w, w', x, m at signed t"""
        w, dw, h = Po.polyval(t, self.w1), Po.polyval(t, self.dw1), Po.polyval(t, self.h)
        if self.cor is not None:
            for sg in (1, -1):
                k = sg * t > self.t0
                if np.any(k):
                    s = np.clip(2 * (np.abs(t[k]) - self.t0) / (1 - self.t0) - 1, -1, 1.2)
                    cw, cdw, ci = self.cor[sg]
                    w[k] += Ch.chebval(s, cw); dw[k] += Ch.chebval(s, cdw)
                    h[k] -= np.abs(t[k]) * Ch.chebval(s, ci)
        dhh = -Po.polyval(t, self.ddh)                      # w'/t = -h''  for K1
        q = np.where(np.abs(t) > .05, dw / np.where(np.abs(t) > .05, t, 1), dhh)
        hp = np.where(np.abs(t) > .05, (h - w) / np.where(np.abs(t) > .05, t, 1), Po.polyval(t, self.dh))
        return w, dw, t * h + (1 - t * t) * hp, w - (1 - t * t) * q

    def ends(self, z, p, it=9):
        out = []
        for sg in (1, -1):
            t = sg * np.sqrt(z)
            for _ in range(it):
                w, dw, x, m = self.fun(t)
                G = z * (1 - t * t) * w * w - (1 - z) * (x - p) ** 2
                dG = z * (-2 * t * w * w + 2 * (1 - t * t) * w * dw) - 2 * (1 - z) * (x - p) * m
                t = t - G / dG
            out.append(t)
        return out          # T_+ , -T_-

    def ints(self, z, p, nq=48):
        """(Xi, J): Xi=int Gam^{nu-1}(x-p) m dt , J=int Gam^nu m dt ; also the slope measure data"""
        tp, tm = self.ends(z, p); c, R = (tp + tm) / 2, (tp - tm) / 2
        g, wg = Le.leggauss(nq); t0 = self.t0 if self.t0 is not None else .5
        br = [np.full_like(z, -np.pi / 2), np.arcsin(np.clip((-t0 - c) / R, -1, 1)), np.arcsin(np.clip((t0 - c) / R, -1, 1)), np.full_like(z, np.pi / 2)]
        Xi = np.zeros_like(z); J = np.zeros_like(z)
        for a, b in zip(br, br[1:]):
            th = (a + b)[:, None] / 2 + (b - a)[:, None] / 2 * g[None, :]; W = (b - a)[:, None] / 2 * wg[None, :]
            t = c[:, None] + R[:, None] * np.sin(th)
            w, dw, x, m = self.fun(t)
            G = z[:, None] * (1 - t * t) * w * w - (1 - z[:, None]) * (x - p[:, None]) ** 2
            co = np.maximum(R[:, None] * np.cos(th), 1e-9)
            G0 = np.where(G > 0, G, co ** 2) / co ** 2      # nodes of zero-length pieces carry weight 0
            Xi += (W * G0 ** (self.nu - 1) * co ** (2 * self.nu - 1) * (x - p[:, None]) * m).sum(1)
            J += (W * G0 ** self.nu * co ** (2 * self.nu + 1) * m).sum(1)
        return Xi, J

    def maxJ(self, z, p=None, nq=48):
        z = np.asarray(z, float); p = np.zeros_like(z) if p is None else p.copy()
        for _ in range(7):
            X0, _ = self.ints(z, p, nq); X1, _ = self.ints(z, p + 1e-5, nq)
            dp = -X0 * 1e-5 / (X1 - X0); p = p + dp
            if np.max(np.abs(dp)) < 1e-14:
                break
        return self.ints(z, p, nq)[1], p


def poly_a(d, z0, P, Q, amp, theta=0.0):
    """odd polynomial a with a'=alpha, alpha(w)=sum alpha_k w^k, delta=alpha-abar=amp*[ s(s-1)^2(P+Q s) + theta s ], s=w/z0"""
    from scipy.special import gamma
    nu = (d - 2) / 2
    ck = np.array([gamma(k + .5) * gamma(nu + .5) / (gamma(.5) * gamma(k + nu + .5)) for k in range(5)])
    dl = amp * np.array([0, P + theta, Q - 2 * P, P - 2 * Q, Q]) / z0 ** np.arange(5)
    al = np.zeros(5); al[1:] = dl[1:] / (1 - ck[1:])
    a = np.zeros(10); a[1::2] = al / (2 * np.arange(5) + 1)
    return a, al, al * ck, dl
