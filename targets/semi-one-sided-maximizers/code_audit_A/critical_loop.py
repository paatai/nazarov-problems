# Curated by Paata Ivanisvili
# Random heads: U at measures that satisfy the first order conditions of a maximizer (runs the program critical.cpp, compiled as ./critical in the working directory).
import subprocess,random,re,math,time
random.seed(8); t0=time.time(); rows=[]; tot=0; cases=0
while time.time()-t0<95:
    n=random.randint(1,5); N=random.randint(max(n,2),18); K=sorted(random.sample(range(1,N+1),n)); M=random.choice([.25,.5,1,2,4,8]); e=subprocess.run(['nice','-n','10','./critical','1.2',str(random.randint(1,10**6)),str(M)]+[str(k) for k in K],capture_output=True,text=True).stderr
    m=re.search(r'(\d+) converged',e); c=int(m[1]) if m else 0; tot+=c; cases+=1; u=re.findall(r'U = ([\d.]+)  log cost - log D = (-?[\d.]+)',e); b=re.search(r'among them (-?[\d.]+)',e)
    if u and c: rows.append((float(u[0][0])/(1+math.sqrt(n/M)),K,M,float(u[0][0]),float(u[0][1]),float(b[1])))
rows.sort(reverse=True); print(cases,'random heads,',tot,'converged critical points; largest U/(1+(n/M)^(1/2)) over all of them:'); [print('  %.4f'%r[0],'K =',r[1],'M =',r[2],'U = %.4f, log cost - log D = %.4f (best %.4f)'%r[3:]) for r in rows[:6]]
