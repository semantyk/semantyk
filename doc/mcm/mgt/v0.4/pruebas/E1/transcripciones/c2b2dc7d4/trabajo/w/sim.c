#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];
static inline uint64_t rotl(const uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){const uint64_t r=rotl(s[1]*5,7)*9;const uint64_t t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double unif(void){return ((nx()>>11)+0.5)*0x1.0p-53;}
static int have=0; static double sv;
static inline double gauss(void){ if(have){have=0;return sv;} double u,v,q; do{u=2*unif()-1;v=2*unif()-1;q=u*u+v*v;}while(q>=1||q==0); double f=sqrt(-2*log(q)/q); sv=v*f; have=1; return u*f;}
static inline double rgamma(double a){ double d=a-1.0/3,c=1/sqrt(9*d); for(;;){double x,v; do{x=gauss();v=1+c*x;}while(v<=0); v=v*v*v; double u=unif(); if(u<1-0.0331*x*x*x*x) return d*v; if(log(u)<0.5*x*x+d*(1-v+log(v))) return d*v;}}
int main(int argc,char**argv){
 // args: rho N seed k p mlo mhi c1 c2 vfam(0=ln,1=gamma)
 double rho=atof(argv[1]); double N=atof(argv[2]); uint64_t seed=atoll(argv[3]);
 double k=atof(argv[4]),p=atof(argv[5]),mlo=atof(argv[6]),mhi=atof(argv[7]),c1=atof(argv[8]),c2=atof(argv[9]); int vf=atoi(argv[10]);
 s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed^0xdeadbeef12345ULL;s[2]=0x1234567;s[3]=seed*7+3; for(int i=0;i<50;i++)nx();
 double s1=sqrt(log(1+c1*c1)),s2=sqrt(log(1+c2*c2)); double mu1=log(mlo)-s1*s1/2,mu2=log(mhi)-s2*s2/2;
 double k1=1/(c1*c1),k2=1/(c2*c2);
 double w=0,sum=0; long burn=(long)(2e6); long n=(long)N; long nz=0;
 for(long i=-burn;i<n;i++){
   double v; if(unif()<p){ v= vf? rgamma(k2)*mhi/k2 : exp(mu2+s2*gauss()); } else { v= vf? rgamma(k1)*mlo/k1 : exp(mu1+s1*gauss()); }
   double a=rgamma(k)/k/rho;
   if(i>=0){sum+=w; if(w>0)nz++;}
   w=w+v-a; if(w<0)w=0;
 }
 printf("%g %.8g %.6g\n",rho,sum/n,(double)nz/n);
 return 0;}
