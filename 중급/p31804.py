import sys
from collections import deque

def main():
    data = sys.stdin.read().strip().split()
    a, b = map(int, data)

    # visited[used_chance][value]
    visited0 = [False] * (b + 1)  # chance! not used
    visited1 = [False] * (b + 1)  # chance! used

    q = deque()
    q.append((a, 0, 0))  # (current value, used_chance (0/1), steps)
    visited0[a] = True

    while q:
        x, used, steps = q.popleft()
        if x == b:
            print(steps)
            return

        ns = steps + 1

        # Operation 1: +1
        nx = x + 1
        if nx <= b:
            if used == 0:
                if not visited0[nx]:
                    visited0[nx] = True
                    q.append((nx, 0, ns))
            else:
                if not visited1[nx]:
                    visited1[nx] = True
                    q.append((nx, 1, ns))

        # Operation 2: *2
        nx = x * 2
        if nx <= b:
            if used == 0:
                if not visited0[nx]:
                    visited0[nx] = True
                    q.append((nx, 0, ns))
            else:
                if not visited1[nx]:
                    visited1[nx] = True
                    q.append((nx, 1, ns))

        # Operation 3: *10 (chance!), only if not used yet
        if used == 0:
            nx = x * 10
            if nx <= b and not visited1[nx]:
                visited1[nx] = True
                q.append((nx, 1, ns))

if __name__ == "__main__":
    main()
