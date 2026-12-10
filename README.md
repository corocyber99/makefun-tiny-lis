# Tiny LIS

Entry for make.fun bounty "Tiny LIS: Shortest Python Subsequence Solver
Wins" (`u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817`):
smallest Python solution in bytes wins; free to enter.

`main.py` (258 bytes, Python 3.13, stdlib only) reads every
`/input/<id>.in` — `T`, then per case `N` and `N` signed 32-bit
integers — and writes the longest strictly increasing subsequence
length per case, one per line, to `/output/<id>.out`.

Algorithm: patience sorting. `d[k]` is the smallest possible tail of
an increasing subsequence of length `k+1`; each `x` replaces the first
`d[j] >= x` via `bisect_left` (strictness), or extends `d`. Answer is
`len(d)`. O(N log N) per case.


Status: built and locally verified; NOT submitted.
