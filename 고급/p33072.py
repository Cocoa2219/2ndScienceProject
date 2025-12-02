import sys
from math import gcd

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    it = iter(data)

    N = next(it)
    c = [next(it) for _ in range(N)]
    p = [next(it) for _ in range(N)]

    a = next(it)
    b = next(it)

    # Simplify x = a/b
    g = gcd(a, b)
    a //= g
    b //= g

    # Keep only scrolls that are "good" w.r.t. target ratio
    # d_i = b*p_i - a*c_i > 0  => this scroll improves the inequality
    items = []
    for ci, pi in zip(c, p):
        d = b * pi - a * ci
        if d > 0:
            items.append((pi, d))  # (cost, value)

    # 0/1 knapsack over cost = sum of p_i to maximize value = sum of d_i
    K_max = sum(w for w, _ in items)
    INF = -10**30

    if K_max > 0:
        dp = [INF] * (K_max + 1)
        dp[0] = 0
        cur_max = 0  # maximum cost reachable so far

        # Optimized knapsack: iterate only over reachable costs
        for w, val in items:
            base_dp = dp
            new_max = cur_max + w
            if new_max > K_max:
                new_max = K_max
            for k in range(cur_max, -1, -1):
                vk = base_dp[k]
                if vk == INF:
                    continue
                nk = k + w
                if nk > K_max:
                    continue
                nv = vk + val
                if nv > base_dp[nk]:
                    base_dp[nk] = nv
            cur_max = new_max

        # best[k] = maximum value achievable with cost <= k (prefix max)
        best = [0] * (K_max + 1)
        best[0] = dp[0]
        for k in range(1, K_max + 1):
            v = dp[k]
            pv = best[k - 1]
            best[k] = pv if pv >= v else v

        total_v = best[K_max]
    else:
        # No useful items
        best = [0]
        total_v = 0
        K_max = 0

    Q = next(it)
    out_lines = []

    for _ in range(Q):
        C = next(it)
        P = next(it)

        # Need: (P + Σp) / (C + Σc) >= a/b
        # <=> Σ (b*p_i - a*c_i) >= a*C - b*P
        R = a * C - b * P

        if R <= 0:
            # Already satisfies the condition without any scrolls
            out_lines.append("0")
        elif total_v < R:
            # Even using all good scrolls can't reach required value
            out_lines.append("-1")
        else:
            # Binary search minimal cost k with best[k] >= R
            lo, hi = 1, K_max
            while lo < hi:
                mid = (lo + hi) // 2
                if best[mid] >= R:
                    hi = mid
                else:
                    lo = mid + 1
            out_lines.append(str(lo))

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
