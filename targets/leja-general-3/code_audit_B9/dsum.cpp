// Curated by Paata Ivanisvili
// helper of lab_setup.py: exact sums -sum log|z-x|
#include <cstdio>
#include <vector>
#include <cmath>
int main(){FILE*f=fopen("/tmp/ds_in.bin","rb");double h[2];if(fread(h,8,2,f)!=2)return 1;long a=h[0],b=h[1];std::vector<double>v(2*a+2*b),o(a);if(fread(v.data(),8,v.size(),f)!=v.size())return 1;fclose(f);const double*x=v.data(),*y=x+a,*X=y+a,*Y=X+b;
#pragma omp parallel for schedule(static)
for(long i=0;i<a;i++){double s=0;for(long j=0;j<b;j++){double p=x[i]-X[j],q=y[i]-Y[j];s+=log(p*p+q*q);}o[i]=-.5*s;}
f=fopen("/tmp/ds_out.bin","wb");fwrite(o.data(),8,a,f);fclose(f);}
