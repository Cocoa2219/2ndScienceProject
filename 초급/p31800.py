import sys

def main():
    input = sys.stdin.readline

    N = int(input().strip())
    profits = list(map(int, input().split()))
    _ = input()  # prices line, not needed for the final formula

    # Find largest and second largest profit, and count of the largest
    max1 = -1
    max2 = -1
    cnt_max1 = 0

    for v in profits:
        if v > max1:
            max2 = max1
            max1 = v
            cnt_max1 = 1
        elif v == max1:
            cnt_max1 += 1
        elif v > max2:
            max2 = v

    # net_i = profits[i] - max_{j != i}(profits[j])
    res = []
    for v in profits:
        if v == max1:
            if cnt_max1 >= 2:
                other_max = max1
            else:
                other_max = max2
        else:
            other_max = max1
        res.append(str(v - other_max))

    print(" ".join(res))

if __name__ == "__main__":
    main()
