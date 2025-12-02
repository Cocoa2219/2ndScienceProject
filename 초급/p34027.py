import sys
input = sys.stdin.readline

T = int(input())
out = []
for _ in range(T):
    n = int(input())
    r = int(n**0.5)        # sqrt as float is safe for 1e9
    out.append("1" if r*r == n else "0")

print("\n".join(out))
