import sys
import math

def main():
    data = sys.stdin.read().split()
    if not data:
        return

    A = float(data[0])
    B = int(data[1])

    p = A
    n = B
    q = 1.0 - p

    # P(X = 0)
    prob = q ** n
    cum = prob
    eps = 1e-12

    # Check for c = 0
    if cum >= 0.05 - eps:
        print(0)
        return

    # Compute P(X = k) iteratively and accumulate P(X <= k)
    for k in range(0, n):
        # From P(X = k) to P(X = k+1)
        prob = prob * (n - k) / (k + 1) * p / q
        cum += prob

        if cum >= 0.05 - eps:
            print(k + 1)
            return

    # Fallback (should not really be needed since cum must reach 1 at k = n)
    print(n)

if __name__ == "__main__":
    main()
