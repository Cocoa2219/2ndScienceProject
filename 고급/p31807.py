import sys


def find_period(arr):
    n = len(arr)
    z = [0] * n
    l = r = 0
    # Z-algorithm on array
    for i in range(1, n):
        if i <= r:
            z[i] = min(r - i + 1, z[i - l])
        while i + z[i] < n and arr[z[i]] == arr[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > r:
            l, r = i, i + z[i] - 1

    # minimal period p: arr[i] == arr[i - p] for all i >= p
    for i in range(1, n):
        if z[i] >= n - i:
            return i
    return n  # fallback (should not happen under given constraints)


def main():
    input = sys.stdin.readline

    L = int(input().strip())
    A = list(map(int, input().split()))
    a, b = map(int, input().split())

    # A[i] = ∫_{i}^{i+1} f(x) dx  for i = 0..L-1
    # Find period P of this sequence
    P = find_period(A)

    # Prefix sums over one period
    pre = [0] * (P + 1)
    for i in range(P):
        pre[i + 1] = pre[i] + A[i]
    cycle_sum = pre[P]

    # F(n) = sum_{i=0}^{n-1} g(i) for any integer n, where g is periodic with period P
    def F(n: int) -> int:
        return (n // P) * cycle_sum + pre[n % P]

    # ∫_a^b f(x) dx = sum_{i=a}^{b-1} g(i) = F(b) - F(a)
    ans = F(b) - F(a)
    print(ans)


if __name__ == "__main__":
    main()
