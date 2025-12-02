import sys

def main():
    input = sys.stdin.readline
    N, M = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(N)]

    # In a bipartite graph (grid), any cycle has even length.
    # Our permutation decomposes into such cycles, so total number
    # of vertices (N*M) must be even.
    if (N * M) % 2 == 1:
        print("No")
        return

    # di[i][j], dj[i][j] = destination cell for student at (i, j)
    di = [[0] * M for _ in range(N)]
    dj = [[0] * M for _ in range(N)]

    if N % 2 == 0:
        # Pair rows in twos: (0,1), (2,3), ...
        for i in range(0, N, 2):
            # Use 2x2 blocks across columns except possibly the last column
            for j in range(0, M - 1, 2):
                # 2x2 block:
                # (i,j)   (i,j+1)
                # (i+1,j) (i+1,j+1)
                # Cycle clockwise
                di[i][j], dj[i][j] = i, j + 1          # a -> b
                di[i][j + 1], dj[i][j + 1] = i + 1, j + 1  # b -> d
                di[i + 1][j + 1], dj[i + 1][j + 1] = i + 1, j  # d -> c
                di[i + 1][j], dj[i + 1][j] = i, j      # c -> a

            # If there is a leftover column (M is odd), swap vertically
            if M % 2 == 1:
                j = M - 1
                di[i][j], dj[i][j] = i + 1, j
                di[i + 1][j], dj[i + 1][j] = i, j
    else:
        # N is odd, so M must be even (since N*M is even)
        # First N-1 rows (even count) in pairs
        for i in range(0, N - 1, 2):
            for j in range(0, M, 2):
                # 2x2 block:
                # (i,j)   (i,j+1)
                # (i+1,j) (i+1,j+1)
                di[i][j], dj[i][j] = i, j + 1
                di[i][j + 1], dj[i][j + 1] = i + 1, j + 1
                di[i + 1][j + 1], dj[i + 1][j + 1] = i + 1, j
                di[i + 1][j], dj[i + 1][j] = i, j

        # Last row (index N-1): pair horizontally
        i = N - 1
        for j in range(0, M, 2):
            di[i][j], dj[i][j] = i, j + 1
            di[i][j + 1], dj[i][j + 1] = i, j

    # Build resulting grid B
    B = [[0] * M for _ in range(N)]
    for i in range(N):
        for j in range(M):
            ni, nj = di[i][j], dj[i][j]
            B[ni][nj] = A[i][j]

    print("Yes")
    for row in B:
        print(" ".join(map(str, row)))

if __name__ == "__main__":
    main()
