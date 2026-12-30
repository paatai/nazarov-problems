// Curated by Paata Ivanisvili
// Lower bounds for S(n) = max share of common pair sums a+a'=b+b' (a<a', b<b') of two disjoint B_2-sets A,B in Z^D, #A=#B=n.
// Simulated annealing; group Z_q (q odd prime or large integer) or Z via q large. Usage: pairsum_overlap n q seconds seed
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int main(int c,char**v){int n=atoi(v[1]);int q=atoi(v[2]);double T=atof(v[3]);mt19937_64 r(atoi(v[4]));bool cyc=c>5&&atoi(v[5]);
 int L=cyc?q:2*q;vector<int>sa(L),sb(L),da(L),db(L);vector<int>A(n),B(n);vector<int>inA(q),inB(q);
 auto ad=[&](int x,int y){int s=x+y;return cyc?s%q:s;};
 long ov=0,pen=0;
 auto upd=[&](vector<int>&P,vector<int>&s,vector<int>&d,vector<int>&s2,vector<int>&in,vector<int>&in2,int i,int sg){int x=P[i];
  auto ch=[&](vector<int>&t,int k,int w){ // t: count array incl. doubles for the B_2 test
    if(sg>0){if(t[k]>0)pen++;t[k]++;}else{t[k]--;if(t[k]>0)pen--;}};
  for(int j=0;j<n;j++)if(j!=i&&P[j]>=0){int k=ad(x,P[j]);ch(d,k,1);
    if(sg>0){if(s[k]==0&&s2[k]>0)ov++;s[k]++;}else{s[k]--;if(s[k]==0&&s2[k]>0)ov--;}}
  ch(d,ad(x,x),1);
  if(sg>0){if(in2[x]||in[x])pen+=3;in[x]++;}else{in[x]--;if(in2[x]||in[x])pen-=3;}};
 fill(A.begin(),A.end(),-1);fill(B.begin(),B.end(),-1);
 for(int i=0;i<n;i++){A[i]=r()%q;upd(A,sa,da,sb,inA,inB,i,1);B[i]=r()%q;upd(B,sb,db,sa,inB,inA,i,1);}
 long best=0;vector<int>bA,bB;auto t0=chrono::steady_clock::now();double el=0;ll it=0;double temp=1;
 uniform_real_distribution<double>U(0,1);double cyclelen=T/6;
 while(el<T){if((it++&1023)==0){el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();double f=fmod(el,cyclelen)/cyclelen;temp=1.2*pow(0.12,f);}
  bool a=r()&1;auto&P=a?A:B;int i=r()%n;int old=P[i];long o0=ov,p0=pen;int x;
  int m=r()%4;auto&Q=a?B:A;auto&P1=P;
  if(m==0)x=r()%q;else{ // make a new coincidence: x+P[j]=Q[k]+Q[l]
    int j=r()%n,k=r()%n,l=r()%n;if(j==i||k==l)continue;ll y=(ll)Q[k]+Q[l]-P1[j];if(cyc)y=((y%q)+q)%q;if(y<0||y>=q)continue;x=y;}
  if(x==old)continue;
  if(a)upd(A,sa,da,sb,inA,inB,i,-1);else upd(B,sb,db,sa,inB,inA,i,-1);P[i]=x;
  if(a)upd(A,sa,da,sb,inA,inB,i,1);else upd(B,sb,db,sa,inB,inA,i,1);
  double dE=(ov-o0)-1.5*(pen-p0);
  if(dE<0&&U(r)>exp(dE/temp)){if(a)upd(A,sa,da,sb,inA,inB,i,-1);else upd(B,sb,db,sa,inB,inA,i,-1);P[i]=old;
    if(a)upd(A,sa,da,sb,inA,inB,i,1);else upd(B,sb,db,sa,inB,inA,i,1);}
  if(pen==0&&ov>best){best=ov;bA=A;bB=B;}}
 sort(bA.begin(),bA.end());sort(bB.begin(),bB.end());
 // independent recount
 set<int>s1,s2;bool ok=true;auto chk=[&](vector<int>&P,set<int>&s){set<int>all;for(int i=0;i<n;i++)for(int j=i;j<n;j++){int k=ad(P[i],P[j]);if(!all.insert(k).second)ok=false;if(j>i)s.insert(k);}};
 if(best){chk(bA,s1);chk(bB,s2);}int common=0;for(int k:s1)common+=s2.count(k);for(int x:bA)if(binary_search(bB.begin(),bB.end(),x))ok=false;
 printf("%s q=%d n=%d best=%ld/%d S=%.3f recount=%d valid=%d its=%lld A:",cyc?"Z_q":"Z",q,n,best,n*(n-1)/2,best/(n*(n-1)/2.0),common,(int)ok,it);for(int x:bA)printf(" %d",x);printf(" B:");for(int x:bB)printf(" %d",x);puts("");}
