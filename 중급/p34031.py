import sys

def main():
    A = sys.stdin.readline().strip()
    B = sys.stdin.readline().strip()

    n, m = len(A), len(B)
    N = max(n, m) + 2
    OFFSET = N
    SIZE = 2 * N + 5

    # cnt[v] = number of prefixes of B with:
    #   final sum = v-OFFSET  and  minPrefix >= final sum
    cnt = [0] * SIZE

    # Process B
    s = 0          # current prefix sum
    mn = 0         # minimum prefix sum so far
    for ch in B:
        if ch == '(':
            s += 1
        else:
            s -= 1
        if s < mn:
            mn = s
        if mn >= s:         # minPrefB[j] >= sumB[j]
            cnt[s + OFFSET] += 1

    # Process A and count pairs
    ans = 0
    s = 0
    mn = 0
    for ch in A:
        if ch == '(':
            s += 1
        else:
            s -= 1
        if s < mn:
            mn = s
        # a_i must have all prefix sums >= 0
        if mn >= 0:
            idx = -s + OFFSET   # need y_j = -x_i
            if 0 <= idx < SIZE:
                ans += cnt[idx]

    print(ans)

if __name__ == "__main__":
    main()
