import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    p = data[0]
    arr = data[1:1 + p]
    a, b = data[1 + p], data[2 + p]

    # Prefix sums over one period: prefix[i] = sum of intervals [0,1),...,[i-1,i)
    prefix = [0] * (p + 1)
    for i in range(p):
        prefix[i + 1] = prefix[i] + arr[i]
    total_period = prefix[p]

    def F(n: int) -> int:
        """
        F(n) = ∫_0^n f(x) dx for integer n.
        Using n = q*p + r (0 <= r < p):
        F(n) = q * (∫_0^p f) + ∫_0^r f
        """
        q, r = divmod(n, p)
        return q * total_period + prefix[r]

    ans = F(b) - F(a)
    print(ans)


if __name__ == "__main__":
    main()
