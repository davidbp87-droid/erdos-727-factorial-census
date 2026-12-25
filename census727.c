/* Erdős #727: for k=2..10, count n<=N with ((n+k)!)^2 | (2n)!.
   Equivalent: (prod_{i=1..k}(n+i))^2 | C(2n,n), i.e. for every prime p,
   v_p(C(2n,n)) >= 2*sum_i v_p(n+i). v_p(C) = carries doubling n base p.
   Kmax(n)=largest k with property (property is monotone decreasing in k). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int vp_binom(long n,long p){int c=0,carry=0;while(n){long d=n%p;n/=p;if(2*d+carry>=p){c++;carry=1;}else carry=0;}return c;}
int main(int argc,char**argv){
 long N=atol(argv[1]); const int K=10;
 int *spf=malloc((N+K+1)*sizeof(int)); if(!spf)return 2;
 for(long i=2;i<=N+K;i++){if(!spf[i]){spf[i]=i;if(i*i<=N+K)for(long j=i;j<=N+K;j+=i)if(!spf[j])spf[j]=(int)i;}}
 spf[1]=1;
 long cnt[11]={0},last[11]={0},first[11]={0};
 /* checkpoint counts at powers of 10 */
 for(long n=1;n<=N;n++){
   int primes[128],exps[128],m=0,kmax=0;
   for(int k=1;k<=K;k++){
     long x=n+k; int touched[16],tm=0;
     while(x>1){int p=spf[x],e=0;while(x%p==0){x/=p;e++;}
       int f=-1;for(int j=0;j<m;j++)if(primes[j]==p)f=j;
       if(f<0){f=m;primes[m]=p;exps[m]=e;m++;}else exps[f]+=e;
       touched[tm++]=f;}
     int ok=1; for(int t=0;t<tm;t++){int f=touched[t]; if(vp_binom(n,primes[f])<2*exps[f]){ok=0;break;}}
     if(!ok)break; kmax=k;
   }
   for(int k=2;k<=kmax;k++){cnt[k]++;last[k]=n;if(!first[k])first[k]=n;}
   if(kmax>=4) printf("sol n=%ld kmax=%d\n",n,kmax);
   long t=n; while(t%10==0)t/=10; if(t==1&&n>=1000){printf("checkpoint N=%ld counts k=2..10:",n);for(int k=2;k<=10;k++)printf(" %ld",cnt[k]);printf("\n");fflush(stdout);}
 }
 for(int k=2;k<=10;k++)printf("k=%d count=%ld first=%ld last=%ld\n",k,cnt[k],first[k],last[k]);
 return 0;}
