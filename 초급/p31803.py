import sys

def main():
    N = int(sys.stdin.readline().strip())
    
    # We need the double factorial:
    # If N is even:  (N-1)!!
    # If N is odd:   N!!
    if N % 2 == 0:
        limit = N - 1
    else:
        limit = N

    result = 1
    for x in range(limit, 0, -2):
        result *= x

    print(result)

if __name__ == "__main__":
    main()
