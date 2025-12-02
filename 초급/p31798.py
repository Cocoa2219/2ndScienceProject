import sys
import math

a, b, c = map(int, sys.stdin.readline().split())

if a == 0:
    # a + b = c^2  ->  a = c^2 - b
    ans = c * c - b
elif b == 0:
    # a + b = c^2  ->  b = c^2 - a
    ans = c * c - a
else:
    # c == 0, so a + b = c^2  ->  c = sqrt(a + b)
    s = a + b
    ans = math.isqrt(s)  # guaranteed to be an integer by problem statement

print(ans)
