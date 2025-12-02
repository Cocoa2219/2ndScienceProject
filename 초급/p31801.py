import sys

MAXN = 1_000_000

def is_inc_dec(n: int) -> bool:
    # Convert to digits from most significant to least
    s = str(n)
    k = len(s)
    if k < 3:
        return False  # need at least 3 digits to have a peak in the middle

    inc_count = 0  # number of strictly increasing steps
    dec_count = 0  # number of strictly decreasing steps
    state = 0      # 0: increasing, 1: decreasing

    prev = ord(s[0]) - 48  # digit

    for i in range(1, k):
        cur = ord(s[i]) - 48
        if cur == prev:
            return False  # equal neighbors not allowed

        if state == 0:
            if cur > prev:
                inc_count += 1
            else:  # cur < prev
                if inc_count == 0:
                    return False  # started decreasing before any increase
                state = 1
                dec_count += 1
        else:  # state == 1 (already decreasing)
            if cur >= prev:
                return False  # cannot increase or stay equal after start of decrease
            dec_count += 1

        prev = cur

    # must have both an increasing and decreasing part and end in decreasing state
    return state == 1 and inc_count > 0 and dec_count > 0


def precompute():
    good = [0] * (MAXN + 1)
    for n in range(1, MAXN + 1):
        if is_inc_dec(n):
            good[n] = 1

    pref = [0] * (MAXN + 1)
    cnt = 0
    for i in range(1, MAXN + 1):
        cnt += good[i]
        pref[i] = cnt
    return pref


def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    pref = precompute()
    out_lines = []
    idx = 1
    for _ in range(t):
        a = int(data[idx]); b = int(data[idx + 1])
        idx += 2
        res = pref[b] - pref[a - 1]
        out_lines.append(str(res))
    sys.stdout.write("\n".join(out_lines))


if __name__ == "__main__":
    main()
