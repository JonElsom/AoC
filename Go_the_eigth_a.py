from math import isqrt

def char_at(p, seed="qwdbpkgr"):
    """Character at 0-based position p of the infinite string."""
    while p >= len(seed):
        q = p - len(seed)
        n = (1 + isqrt(8*q + 1)) // 2   # step that wrote position p
        j = q - n*(n-1)//2              # offset within that step
        p = 2*n - 2 - j                 # where it was copied from
    return seed[p]

start = 100_000_000_001_614 - 1         # 1-based to 0-based
print("".join(char_at(start + i) for i in range(16)))   # edebcaac