import sys

input = sys.stdin.readline

N, M = map(int, input().split())
wins = [0] * N

for _ in range(M):
    a, b = map(int, input().split())
    wins[a - 1] += 1  # 승자의 승 수만 증가

# 점수들을 오름차순으로 정렬
wins.sort()

# 서로 다른 점수가 되도록 최소한으로 증가시키기
# prev: 지금까지 만든 점수들 중 마지막(가장 큰) 점수
prev = wins[0]
extra_matches = 0

for i in range(1, N):
    if wins[i] <= prev:
        # 이전 점수보다 반드시 커야 하므로 prev+1로 올림
        prev += 1
        extra_matches += prev - wins[i]
    else:
        prev = wins[i]

print(extra_matches)
