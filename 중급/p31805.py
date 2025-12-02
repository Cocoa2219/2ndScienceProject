import sys


def main():
    input = sys.stdin.readline

    n_line = input().strip()
    if not n_line:
        return
    n = int(n_line)
    s = input().strip()

    if n == 1:
        print(-1)
        return

    # Count frequencies and store positions for each character
    freq = [0] * 26
    buckets = [[] for _ in range(26)]
    for i, ch in enumerate(s):
        idx = ord(ch) - 97
        freq[idx] += 1
        buckets[idx].append(i)

    maxfreq = max(freq)
    # Existence condition for such a "deranged" string
    if maxfreq > n // 2:
        print(-1)
        return

    swaps = []

    # For odd n, we create one 3-cycle on positions with three distinct characters,
    # and then pair up the rest with 2-cycles.
    if n % 2 == 1:
        F = maxfreq
        types = [c for c in range(26) if freq[c] > 0]
        maxlist = [c for c in types if freq[c] == F]
        tripchars = []

        if n == 3:
            # Just take any three types (there are exactly three distinct chars here)
            for c in types:
                if len(tripchars) < 3:
                    tripchars.append(c)
        else:
            if len(maxlist) == 1:
                # Only one character has maximum frequency: use it and any other two types
                tripchars.append(maxlist[0])
                for c in types:
                    if c != tripchars[0]:
                        tripchars.append(c)
                        if len(tripchars) == 3:
                            break
            else:
                # Two characters have maximum frequency: both must be included
                tripchars.extend(maxlist[:2])
                for c in types:
                    if c not in tripchars:
                        tripchars.append(c)
                        break

        # Take one position from each chosen character to form the 3-cycle
        ps = []
        for c in tripchars:
            ps.append(buckets[c].pop())
            freq[c] -= 1

        a, b, c = ps
        # 3-cycle (a -> b -> c -> a) implemented by two swaps: (a, b), (a, c)
        if a < b:
            swaps.append((a, b))
        else:
            swaps.append((b, a))
        if a < c:
            swaps.append((a, c))
        else:
            swaps.append((c, a))

    # Now pair up all remaining positions in 2-cycles between different characters
    total = sum(freq)
    while total > 0:
        # Choose character with maximum remaining frequency
        c1 = -1
        f1 = -1
        for i in range(26):
            if freq[i] > f1:
                f1 = freq[i]
                c1 = i
        if f1 <= 0:
            break

        # Choose character with second maximum remaining frequency (different from c1)
        c2 = -1
        f2 = -1
        for i in range(26):
            if i != c1 and freq[i] > f2:
                f2 = freq[i]
                c2 = i
        if c2 == -1 or freq[c2] == 0:
            break  # Should not happen for valid inputs satisfying the condition

        i = buckets[c1].pop()
        j = buckets[c2].pop()
        freq[c1] -= 1
        freq[c2] -= 1
        total -= 2

        if i < j:
            swaps.append((i, j))
        else:
            swaps.append((j, i))

    # Output
    print(len(swaps))
    out = sys.stdout
    for i, j in swaps:
        out.write(f"{i + 1} {j + 1}\n")


if __name__ == "__main__":
    main()
