# Low-Hanging Fruit — Research Notes 001–002

**Research record date:** 2026-12-09 (Asia/Taipei). This is the date of the research record, not a claim of an earlier public release.

**Provenance:** An independent AI-assisted research experiment commissioned by the human project initiator. ChatGPT selected the problems, developed the arguments, wrote the code, and ran the checks. Independent human verification and editorial review remain pending. Publication through an account identifies the publisher, not a claim of sole human authorship. No claim of world-first priority is made.

## 001 — Nonexistence of a prime difference for n = 36

Related entries: [OEIS A078202](https://oeis.org/A078202), [OEIS A123701](https://oeis.org/A123701). Indexed copies consulted on 2026-12-09 listed n = 36 as unknown; the current live revision could not be independently retrieved.

**Result.** For every positive integer k, |36^k − k^36| is not prime. Consequently both entries have a(36) = −1 under their stated nonexistence convention.

**Proof.** Put x = 6^k and y = k^18. The difference is |x−y|(x+y). Since x+y > 1, primality requires |x−y| = 1.

For 1 ≤ k ≤ 35, exact integer arithmetic gives min |6^k−k^18| = 5 (see the reproducible check below). For k = 36, x=y, so the original difference is zero.

For k ≥ 36, define R(k)=6^k/k^18. Bernoulli's inequality gives

    R(k+1)/R(k) = 6(1−1/(k+1))^18
                 ≥ 6(1−18/(k+1)) ≥ 114/37 > 3.

Since R(36)=1, R(k)>3 for every k≥37. Hence x−y>2y≥2, so the difference cannot be prime. This covers all positive integers k. QED (with a finite exact-arithmetic check).

## 002 — Exclusion of further exponents through one million

Related entries: [OEIS A050731](https://oeis.org/A050731), [OEIS A050740](https://oeis.org/A050740). An indexed copy of A050731 consulted on 2026-12-09 recorded a search through n=10,000 by Harvey P. Dale; the current live revision could not be independently retrieved.

**Result.** For every integer n from 10,001 through 1,000,000 inclusive, the decimal expansion of 11^n contains at least one pair of equal adjacent digits. The only qualifying exponents from 0 through 1,000,000 are 0, 2, 4, 5, 7, 9, 10, 12, 16.

**Method.** For n≥192, 11^n has at least 200 decimal digits. Its final 200 digits are represented by the zero-padded residue r(n)=11^n mod 10^200, computed by r(0)=1 and r(n+1)=11r(n) mod 10^200. A repeated adjacent digit in this suffix is also a repeated adjacent digit in the full number. For n<192, the residue represents the complete number (11^191<10^200), and no padding is used. Exact integer arithmetic excludes all but the nine listed exponents, whose full expansions were checked. This is a finite computational result, not a proof of finiteness or a claim about n>1,000,000.

## Reproduction

Run `python3 verify.py` (Python 3, standard library only). The source is also included below for a self-contained public record. The SHA-256 digest summarizes the ordered exclusion witnesses; it is not a publication timestamp or a substitute for running the code.


```python
"""Exact-arithmetic checks for research notes 001 and 002; Python 3, no dependencies."""
import re
import hashlib

# Note 001: finite portion of the proof. The infinite tail is proved in README.
gaps = [abs(6**k - k**18) for k in range(1, 36)]
assert min(gaps) == 5
assert 6**36 == 36**18
print('001: k=1..35; minimum absolute gap =', min(gaps))
print('001: k=36; gap = 0; see proof for k>=37')

# Note 002: exact suffixes; for small n use the whole number, without padding.
# 11**192 > 10**199, so it has at least 200 digits for n>=192.
assert 11**192 >= 10**199
assert 11**191 < 10**200
mod = 10**200
r = 1
pattern = re.compile(r'(\d)\1')
found = []
excluded = 0
witnesses = hashlib.sha256()
for n in range(1_000_001):
    s = str(r) if n < 192 else str(r).zfill(200)
    match = pattern.search(s)
    if match is None:
        found.append(n)
    elif n > 10_000:
        excluded += 1
        witnesses.update(f'{n}:{match.start()}:{match.group(0)}\n'.encode('ascii'))
    r = (11*r) % mod
assert found == [0, 2, 4, 5, 7, 9, 10, 12, 16], found
assert excluded == 990_000
print('002: suffix-screen survivors for 0..1000000 =', found)
print('002: all 990000 exponents in 10001..1000000 excluded')
print('002: SHA256 of exclusion witnesses =', witnesses.hexdigest())
```

Observed output:

```text
001: k=1..35; minimum absolute gap = 5
001: k=36; gap = 0; see proof for k>=37
002: suffix-screen survivors for 0..1000000 = [0, 2, 4, 5, 7, 9, 10, 12, 16]
002: all 990000 exponents in 10001..1000000 excluded
002: SHA256 of exclusion witnesses = 650a4885333c8222c9b65f24d151f0a23ce2f8983fadddc6c0a262a0278059ae
```
