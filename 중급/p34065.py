import sys

# Fast input
input_data = list(map(int, sys.stdin.buffer.read().split()))
it = iter(input_data)
N = next(it)
K = next(it)

A = [next(it) for _ in range(N)]
B = [next(it) for _ in range(N)]

# Position in B for each value
posB = [0] * (N + 1)
for i, v in enumerate(B, 1):
    posB[v] = i

# P[i] = position in B of the element that is at position i in A
P = [0] * (N + 1)  # 1-indexed
for i in range(1, N + 1):
    P[i] = posB[A[i - 1]]

# invP[val] = index i such that P[i] == val
invP = [0] * (N + 1)
for i in range(1, N + 1):
    invP[P[i]] = i


# Fenwick Tree (BIT) for counts over values 1..N
size = N + 2
bit = [0] * (size)


def bit_add(i, delta):
    while i < size:
        bit[i] += delta
        i += i & -i


def bit_sum(i):
    s = 0
    while i > 0:
        s += bit[i]
        i -= i & -i
    return s


def bit_kth(k):
    """Return smallest idx such that prefix sum >= k (1-based)."""
    idx = 0
    bitmask = 1 << (size.bit_length() - 1)
    while bitmask:
        t = idx + bitmask
        if t < size and bit[t] < k:
            idx = t
            k -= bit[t]
        bitmask >>= 1
    return idx + 1


total_pairs = 0
ans = []

# Process positions in A-order (i is position in A, P[i] is position in B)
for i in range(1, N + 1):
    v = P[i]
    # Number of previous indices j<i with P[j] < P[i]
    cnt_less = bit_sum(v - 1)
    total_pairs += cnt_less

    # Generate pairs while we still need more and there are candidates
    cur_upper = v - 1
    while len(ans) < K:
        c = bit_sum(cur_upper)
        if c == 0:
            break
        y = bit_kth(c)          # y is a P-value of some previous index
        idx = invP[y]           # index in A with P[idx] = y
        # Produce pair (A[idx], A[i]) corresponding to values x,y
        ans.append((A[idx - 1], A[i - 1]))
        cur_upper = y - 1       # next predecessor must be smaller than y

    # Insert current value into BIT
    bit_add(v, 1)

# Output
out_lines = []
if total_pairs < K:
    out_lines.append("No")
else:
    out_lines.append("Yes")
    for x, y in ans:
        out_lines.append(f"{x} {y}")

sys.stdout.write("\n".join(out_lines))
