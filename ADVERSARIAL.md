# Adversarial self-audit (AI, not human peer review)
1. Equivalence ((n+k)!)^2|(2n)! iff (prod_{i=1..k}(n+i))^2 | C(2n,n):
   (2n)!/(n!^2)=C(2n,n) and (n+k)!/n!=prod; checked prime-wise.
2. Monotonicity in k used only to report kmax; counts per k derived from it.
3. Kummer carries vs Legendre: independent Python verifier uses Legendre
   for all solution lines and brute counts to 1e5.
4. Control: k=2 count at 1e5 must equal 913 (OEIS A389396, via #727 thread).
5. Status honesty: k=2 (Davis, Dec 2026, unrefereed) and k=3 (Land, Sep 2026)
   infinitude claims exist; k>=4 remains open in sources checked. This census
   does not prove infinitude for any k. OEIS A343507 already gives single
   witnesses for k up to 12 at huge n; novelty claimed only for exact counts
   / solution lists in n<=1e8, with search caveat.
6. spf sieve: spf[x] set for all x<=N+10 before main loop (smallest prime
   divisor marking); brute-force Legendre counts to 1e5 validate.
