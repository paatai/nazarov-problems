// Curated by Paata Ivanisvili
// Arbitrary sequences on a finite planar set: recursion B(z) <- min(B(z),B(X_j)) + log|X_j-z| - log|X_j-y|; maximise the final value max_z B(z) by annealing over the order.
#include <bits/stdc++.h>
using namespace std; typedef complex<double> cd;
int main(int argc,char**argv){
  string sh=argv[1]; int m=atoi(argv[2]); long it=atol(argv[3]); int sd=atoi(argv[4]); double param=argc>5?atof(argv[5]):0;
  vector<cd> P; cd y=0; const double PI=acos(-1.0);
  auto ray=[&](double ang){ for(int k=1;k<=m;k++) P.push_back(polar((double)k/m,ang)); };
  if(sh=="line"){ray(0);ray(PI);} else if(sh=="cross"){for(int i=0;i<4;i++)ray(i*PI/2);} else if(sh=="T"){ray(0);ray(PI);ray(-PI/2);} else if(sh=="Y"){for(int i=0;i<3;i++)ray(i*2*PI/3);} 
  else if(sh=="star6"){for(int i=0;i<6;i++)ray(i*PI/3);} else if(sh=="corner"){ray(0);ray(param*PI);} else if(sh=="circle"){ for(int k=1;k<m;k++) P.push_back(polar(1.0,2*PI*k/m)-cd(1,0)); }
  else if(sh=="Tside"){ // base point on the bar at distance param from the branch point
     for(int k=-m;k<=m;k++){ double t=(double)k/m; if(fabs(t-param)>1e-9) P.push_back(cd(t-param,0)); } for(int k=1;k<=m;k++) P.push_back(cd(-param,-(double)k/m)); }
  else if(sh=="Lpoly"||sh=="Lconv"||sh=="Lside"||sh=="square"||sh=="wedge"){ vector<cd> V; 
     if(sh=="square") V={cd(0,0),cd(1,0),cd(1,1),cd(0,1)}; else if(sh=="wedge"){ V={cd(0,0),cd(1,0.3),cd(1,1.3),cd(-1,1.3),cd(-1,-1.3),cd(1,-1.3),cd(1,-0.3)}; } else V={cd(0,0),cd(0,1),cd(-1,1),cd(-1,-1),cd(1,-1),cd(1,0)};
     if(sh=="Lconv") y=cd(-1,-1); if(sh=="Lside") y=cd(0,param);
     int n=V.size(); for(int i=0;i<n;i++){ cd A=V[i],B=V[(i+1)%n]; int k=(int)lround(abs(B-A)*m); for(int j=0;j<k;j++){ cd z=A+(B-A)*((double)j/k); if(abs(z-y)>1e-9) P.push_back(z);} } }
  if(sh=="dust"){ // corner Cantor set of ratio param, m generations, base point = a corner
     vector<cd> Q={cd(0,0)}; double len=1; for(int g=0;g<m;g++){ vector<cd> N; double st=len*(1-param); for(auto z:Q) for(int a=0;a<2;a++) for(int b=0;b<2;b++) N.push_back(z+cd(a*st,b*st)); Q=N; len*=param; } for(auto z:Q) if(abs(z)>1e-12) P.push_back(z); }
  if(sh=="dustc"){ vector<cd> Q={cd(0,0)}; double len=1; for(int g=0;g<m;g++){ vector<cd> N; double st=len*(1-param); for(auto z:Q) for(int a=0;a<2;a++) for(int b=0;b<2;b++) N.push_back(z+cd(a*st,b*st)); Q=N; len*=param; }
     // base point: address chosen "inside": alternate the inner corner at each level
     int best=0; double bv=-1; for(size_t i=0;i<Q.size();i++){ // most surrounded point: maximise the minimum over 4 quadrant directions of the harmonic weight
        double q[4]={0,0,0,0}; for(size_t j=0;j<Q.size();j++) if(j!=i){ cd d=Q[j]-Q[i]; int k=(d.real()>=0?0:1)+(d.imag()>=0?0:2); q[k]+=1/norm(d); } double v=min(min(q[0],q[1]),min(q[2],q[3])); if(v>bv){bv=v;best=i;} }
     y=Q[best]; for(size_t i=0;i<Q.size();i++) if((int)i!=best) P.push_back(Q[i]); }
  if(sh=="gridc"){ y=cd(m/2,m/2); for(int a=0;a<m;a++)for(int b=0;b<m;b++) if(!(a==m/2&&b==m/2)) P.push_back(cd(a,b)); }
  if(sh=="grid"){ for(int a=0;a<m;a++)for(int b=0;b<m;b++) if(a||b) P.push_back(cd(a,b)); }
  int p=P.size(); vector<vector<double>> L(p,vector<double>(p)); vector<double> l0(p); for(int i=0;i<p;i++){ l0[i]=log(abs(P[i]-y)); for(int j=0;j<p;j++) L[i][j]=i==j?-1e9:log(abs(P[i]-P[j])); }
  mt19937_64 g(sd); vector<int> o(p); iota(o.begin(),o.end(),0); shuffle(o.begin(),o.end(),g);
  auto eval=[&](const vector<int>&o){ static vector<double> B; B.assign(p,0.0); double best=-1e300; for(int j=0;j<p;j++){ int x=o[j]; double bx=B[x]; best=max(best,bx); for(int i=j+1;i<p;i++){ int z=o[i]; B[z]=min(B[z],bx)+L[x][z]-l0[x]; } } return best; };
  double cur=eval(o),best=cur; auto bo=o; uniform_real_distribution<double> U(0,1);
  for(long t=0;t<it;t++){ double T=0.6*pow(0.01,(double)t/it); int i=g()%p,j=g()%p; if(i==j)continue; auto o2=o; if(U(g)<0.5) swap(o2[i],o2[j]); else { int v=o2[i]; o2.erase(o2.begin()+i); o2.insert(o2.begin()+j,v);} double v=eval(o2); if(v>=cur||U(g)<exp((v-cur)/T)){o=o2;cur=v;if(v>best){best=v;bo=o;}} }
  double D=0,dl=1e9; for(int i=0;i<p;i++){D=max(D,abs(P[i]-y));dl=min(dl,abs(P[i]-y));} printf("%s m=%d p=%d param=%.2f: max B = %.3f, log(D/delta)=%.3f, ratio %.3f\n",sh.c_str(),m,p,param,best,log(D/dl),best/log(D/dl));
}
