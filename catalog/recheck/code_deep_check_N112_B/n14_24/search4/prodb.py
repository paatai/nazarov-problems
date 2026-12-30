# Curated by Paata Ivanisvili
# production driver for the balanced position, 1<=c<=theta, A/c<=S_n (format 3, programs of METHOD.md); state saved after every cell.
# usage: python3 prodb.py n theta b0 tag tlimit      exit code 0: finished, 10: more to do
import sys,os,pickle,time; sys.path.insert(0,"/tmp/work112B/n14"); os.chdir("/tmp/work112B/n14")
import drive_bal,sdp6p,sdp6q; from drive_bal import *; from region import Sn; from export3 import fix
V='/tmp/work112B/n14/v4/'
def main(n,th,b0,tag,tlimit,kw):
    fn=V+'state_%s.pkl'%tag; t0=time.time(); Sm=Sn(n)*(1+1e-9)
    if os.path.exists(fn):
        S=pickle.load(open(fn,'rb')); S['todo']+=[tuple(q)+(3,) for q in S['fail']]; S['fail']=[]      # failed cells are tried again
    else: S=dict(n=n,theta=th,b=b0,todo=[(1.0,th,1.06,Sm,0)]+[(a_,b_,1/b_*(1-1e-12),1.06,1) for a_,b_ in ((.5*(1.01+th),th),(1.01,.5*(1.01+th)),(1.003,1.01),(1.0,1.003))],out=[],fail=[],ns=0,cpu=0.0)
    def save(): pickle.dump(S,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn); open(V+'%s.txt'%tag,'w').write('# Curated by Paata Ivanisvili\n'+''.join(to_text3(D) for D in S['out']))
    while S['todo'] and time.time()-t0<tlimit:
        c0,c1,al1,al2,dep=S['todo'].pop(); near=.05 if (c0==1.0 and al1<=1.0) else None; r=L0(1/al2,n)/np.sqrt(al2*c1); B=Cell(n,c0,c1,min(r,.9995)*(1-1e-9),c1/b0*(1+1e-9),cov=False,a1=al1,a2=al2); tc=time.process_time()
        drive_bal.solve=sdp6q.solve if near else sdp6p.solve      # cells next to the ball: finer sampling at x=1
        D,eps=attempt(B,dict(mode='bal',cell=(al1,al2,0,0)),kw,near=near); ok=False
        if D: D=fix(D); ok=pck(D)
        S['ns']+=1; S['cpu']+=time.process_time()-tc; print("bal n=%d c=[%.4f,%.4f] A/c=[%.4f,%.4f] r=%.3f R=%.3f %s eps=%.2e %s (%d attempts, cpu %.0fs, %.0fs)"%(n,c0,c1,al1,al2,B.r,B.R,'near' if near else '',eps,'ok' if ok else 'FAIL',S['ns'],S['cpu'],time.time()-t0),flush=True)
        if ok: D['kind']='cert'; S['out'].append(D)
        elif dep>=6: S['fail'].append((c0,c1,al1,al2))
        elif al2-al1>.03 and dep%2==0 and not near: md=(al1+al2)/2; S['todo']+=[(c0,c1,md,al2,dep+1),(c0,c1,al1,md,dep+1)]
        else: md=(c0+c1)/2; S['todo']+=[(md,c1,al1,al2,dep+1),(c0,md,al1,al2,dep+1)]
        save()
    print("# balanced n=%d: %s, certificates %d, failures %d, cpu %.0fs"%(n,"time limit" if S['todo'] else "finished",len(S['out']),len(S['fail']),S['cpu']),flush=True); return 10 if S['todo'] else 0
if __name__=="__main__":
    n=int(sys.argv[1]); sys.exit(main(n,float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],float(sys.argv[5]),eval(sys.argv[6]) if len(sys.argv)>6 else {}))
