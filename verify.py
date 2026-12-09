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
