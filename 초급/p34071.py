import sys

def main():
    input = sys.stdin.readline

    N = int(input().strip())
    difficulties = [int(input().strip()) for _ in range(N)]

    first = difficulties[0]
    mn = min(difficulties)
    mx = max(difficulties)

    if first == mn:
        print("ez")
    elif first == mx:
        print("hard")
    else:
        print("?")

if __name__ == "__main__":
    main()
