import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    N = int(next(it))
    M = int(next(it))

    intervals = []
    max_r = 0
    for _ in range(N):
        l = int(next(it))
        r = int(next(it))
        c = int(next(it))
        intervals.append((c, l, r))
        if r > max_r:
            max_r = r

    # If there is no time at all (shouldn't happen with constraints), answer is 0
    if max_r == 0:
        print(0)
        return

    # s must be in [0, S_MAX] to intersect any team's interval
    S_MAX = max_r - 1

    # Global difference array over s
    diff = [0] * (S_MAX + 3)
    diff_loc = diff  # local alias for speed

    # Sort by team id, then by l
    intervals.sort()  # (c, l, r)

    n = len(intervals)
    idx = 0

    while idx < n:
        c = intervals[idx][0]
        starts = []
        ends = []

        # Collect all intervals for this team (already sorted by l)
        while idx < n and intervals[idx][0] == c:
            _, l, r = intervals[idx]
            # Transform [l, r) into s-range [L, R] where it intersects W
            L = l - M
            R = r - 1
            if R >= 0 and L <= S_MAX:
                if L < 0:
                    L = 0
                if R > S_MAX:
                    R = S_MAX
                if L <= R:
                    starts.append(L)
                    ends.append(R + 1)  # we'll use [L, R] as inclusive, so end event at R+1
            idx += 1

        if len(starts) <= 1:
            # Can't have coverage >= 2 anywhere with <=1 interval
            continue

        # Per-team sweep to find segments where coverage >= 2
        i_s = 0
        i_e = 0
        curr = 0
        prev_pos = 0
        lenS = len(starts)
        lenE = len(ends)
        starts_loc = starts
        ends_loc = ends

        while i_s < lenS or i_e < lenE:
            if i_e == lenE or (i_s < lenS and starts_loc[i_s] <= ends_loc[i_e]):
                pos = starts_loc[i_s]
                delta = 1
                i_s += 1
            else:
                pos = ends_loc[i_e]
                delta = -1
                i_e += 1

            if prev_pos < pos and curr >= 2:
                # coverage >= 2 on [prev_pos, pos-1]
                diff_loc[prev_pos] += 1
                diff_loc[pos] -= 1

            curr += delta
            prev_pos = pos

    # Global sweep to find maximum number of teams for any start time s
    cur = 0
    ans = 0
    # Only s in [0, S_MAX] are valid
    for v in diff_loc[: S_MAX + 1]:
        cur += v
        if cur > ans:
            ans = cur

    sys.stdout.write(str(ans))


if __name__ == "__main__":
    main()
