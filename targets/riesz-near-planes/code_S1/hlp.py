# Curated by Paata Ivanisvili
# warm-started LP with lazy rows (highspy)
import numpy as np, highspy
class LazyLP:
    def __init__(self,A,Aeq,beq,ub=None,b=None,init=None,tol=1e-6):
        self.A=A; self.n=A.shape[1]; self.b=np.ones(len(A)) if b is None else b; self.tol=tol
        h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('threads',1); self.h=h; inf=highspy.kHighsInf
        ubv=np.full(self.n,inf) if ub is None else ub
        h.addVars(self.n,np.zeros(self.n),ubv)
        for r,bb in zip(Aeq,beq): self._row(r,bb,bb)
        self.inside=np.zeros(len(A),bool)
        if init is None: init=np.random.default_rng(0).choice(len(A),min(150,len(A)),replace=False)
        self.add(init)
    def _row(self,r,lo,hi):
        idx=np.where(np.abs(r)>1e-13)[0].astype(np.int32); self.h.addRow(float(lo),float(hi),len(idx),idx,r[idx].astype(float))
    def add(self,I):
        for i in I:
            if not self.inside[i]: self._row(self.A[i],-highspy.kHighsInf,self.b[i]); self.inside[i]=True
    def solve(self,c,maxit=200,batch=60):
        c=c/np.abs(c).max(); n=self.n
        self.h.changeColsCost(n,np.arange(n,dtype=np.int32),c.astype(float))
        for it in range(maxit):
            self.h.run()
            if self.h.getModelStatus()!=highspy.HighsModelStatus.kOptimal: return None
            x=np.array(self.h.getSolution().col_value); v=self.A @ x-self.b; bad=np.where((v>self.tol)&~self.inside)[0]
            if len(bad)==0: return x
            self.add(bad[np.argsort(-v[bad])][:batch])
        return x
