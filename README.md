# Erdős #727 — exact census n<=10^8 for ((n+k)!)^2 | (2n)!, k=2..10; unique k=7 solution

**Status (checked 2026-12-25):** Erdős Problem #727 (erdosproblems.com/727,
Erdős–Graham–Ruzsa–Straus 1975): for each k>=2, are there infinitely many n
with ((n+k)!)^2 | (2n)!? Unrefereed 2026 claims cover k=2 (Davis, Dec 2026,
positive lower density) and k=3 (Land, Sep 2026, quadratic family);
k>=4 remains open in the sources checked. This package is exact finite
data only; it proves infinitude for no k. No prize.

## Result (exact counts, 1<=n<=10^8)
| k | count | first n | last n<=10^8 |
|---|---|---|---|
| 2 | 1,364,676 | 208 | 99,999,871 |
| 3 | 139,975 | 3,475 | 99,999,870 |
| 4 | 13,188 | 8,174 | 99,999,869 |
| 5 | 1,012 | 252,965 | 99,920,135 |
| 6 | 63 | 3,648,835 | 98,426,731 |
| 7 | **1** | **72,286,092** | 72,286,092 |
| 8..10 | 0 | — | — |

So n=72,286,092 is the unique n<=10^8 with ((n+7)!)^2 | (2n)!, and there is
no n<=10^8 for k>=8. Checkpoint counts at 10^3..10^8 and the full list of
13,188 n with kmax>=4 are in census.log. Control: k=2 count at 10^5 is
913, matching OEIS A389396 as reported in the #727 discussion thread.

## Method / reproduction
((n+k)!)^2|(2n)! iff (prod_{i=1..k}(n+i))^2 | C(2n,n) iff for every prime
p, v_p(C(2n,n)) >= 2*sum_i v_p(n+i); v_p(C(2n,n)) = carries when doubling
n in base p (Kummer). SPF sieve + incremental kmax.
  gcc -O2 -o census727 census727.c && nice -n 10 ./census727 100000000
  python3 verify727.py census.log
Verifier is independent of Kummer: Legendre's formula, brute counts
k=2..5 to 10^5, and re-checks all 13,188 solution lines (holds at kmax,
fails at kmax+1). See ADVERSARIAL.md.

## Novelty check (2026-12-25)
OEIS A389396 (k=2, 913 values <=10^5) and A343507 (least n for each k,
terms to k=12 at n up to 1.49·10^12, extended Nov 2026) give existence
data, not counts/lists in a range. Zenodo/DataCite/web searches found no
exact census of this range for k>=4. Bounded search caveat as usual.

## Disclosure
Produced with AI assistance by Muse (Meta) Spark 1.3 under the
authorisation of David Balsa <davidbp87@gmail.com>, who authorised the
work and publication but did not personally check the mathematics.
Not human peer reviewed.
