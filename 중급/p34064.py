import sys
from collections import deque

def main():
    input = sys.stdin.readline

    N, M, K = map(int, input().split())

    # True = empty cell, False = star
    grid = [[True] * M for _ in range(N)]
    for _ in range(K):
        x, y = map(int, input().split())
        grid[x - 1][y - 1] = False

    # Read rectangles
    a1, b1 = map(int, input().split())
    a2, b2 = map(int, input().split())
    a3, b3 = map(int, input().split())
    a4, b4 = map(int, input().split())

    visited = [[False] * M for _ in range(N)]

    cntA = []
    cntB = []

    dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))

    for i in range(N):
        gi = grid[i]
        vi = visited[i]
        for j in range(M):
            if gi[j] and not vi[j]:
                vi[j] = True
                q = deque()
                q.append((i, j))

                cntA.append(0)
                cntB.append(0)
                cid = len(cntA) - 1

                while q:
                    x, y = q.popleft()
                    r = x + 1
                    c = y + 1

                    # Check membership in rectangle A
                    if a1 <= r <= a2 and b1 <= c <= b2:
                        cntA[cid] += 1

                    # Check membership in rectangle B
                    if a3 <= r <= a4 and b3 <= c <= b4:
                        cntB[cid] += 1

                    for dx, dy in dirs:
                        nx, ny = x + dx, y + dy
                        if (
                            0 <= nx < N and 0 <= ny < M
                            and grid[nx][ny]
                            and not visited[nx][ny]
                        ):
                            visited[nx][ny] = True
                            q.append((nx, ny))

    ans = 0
    for a_cnt, b_cnt in zip(cntA, cntB):
        ans += a_cnt * b_cnt

    print(ans)

if __name__ == "__main__":
    main()
