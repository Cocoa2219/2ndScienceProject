import sys

input = sys.stdin.readline

N = int(input().strip())
A = list(map(int, input().split()))

S = sorted(A)

# ---------- Operation 1: swap only if sum is odd (different parity) ----------
# In this operation, we can swap only odd-even adjacent pairs.
# Therefore:
#   - Odds never swap with odds.
#   - Evens never swap with evens.
# So the relative order among all odd numbers is fixed,
# and likewise for all even numbers.
# Any reachable array is an interleaving of:
#   - odds of A in original order
#   - evens of A in original order
# Thus, to reach the globally sorted array S,
# the subsequence of odds in S must equal that in A,
# and similarly for evens.

oddA, evenA = [], []
for x in A:
    if x & 1:
        oddA.append(x)
    else:
        evenA.append(x)

oddS, evenS = [], []
for x in S:
    if x & 1:
        oddS.append(x)
    else:
        evenS.append(x)

op1_lucky = (oddA == oddS and evenA == evenS)

# ---------- Operation 2: swap only if sum is even (same parity) ----------
# Here we can swap only odd-odd or even-even adjacent pairs.
# So an odd never crosses an even, and vice versa.
# Hence, the parity at each index is fixed forever.
# Moreover, indices split into maximal same-parity blocks;
# numbers can be permuted arbitrarily only *within* each such block.
#
# Therefore, the sorted array S is reachable iff
# for every maximal same-parity block [l..r],
# the multiset of values in S[l..r] equals that in A[l..r].

op2_lucky = True
i = 0
while i < N and op2_lucky:
    j = i
    p = A[i] & 1
    # find maximal same-parity block [i..j]
    while j + 1 < N and (A[j + 1] & 1) == p:
        j += 1

    blockA = sorted(A[i:j + 1])
    # S is globally sorted, so S[i:j+1] is already sorted.
    if blockA != S[i:j + 1]:
        op2_lucky = False
        break

    i = j + 1

print("So Lucky" if op1_lucky else "Unlucky")
print("So Lucky" if op2_lucky else "Unlucky")
