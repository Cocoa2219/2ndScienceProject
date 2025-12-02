import sys

input = sys.stdin.readline

class Fenwick:
    __slots__ = ("n", "bit")
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, i, delta):
        n = self.n
        while i <= n:
            self.bit[i] += delta
            i += i & -i

    def sum(self, i):
        if i <= 0:
            return 0
        if i > self.n:
            i = self.n
        s = 0
        bit = self.bit
        while i > 0:
            s += bit[i]
            i -= i & -i
        return s


def main():
    N, Q = map(int, input().split())

    maxT = Q
    size = maxT + 2  # we will use indices up to time+1, time <= Q

    # Fenwicks for rows and columns
    fenwRowCnt = Fenwick(size)
    fenwRowVal = Fenwick(size)
    fenwColCnt = Fenwick(size)
    fenwColVal = Fenwick(size)

    # Arrays for last update time and value
    rowTime = [0] * (N + 1)
    rowVal = [0] * (N + 1)
    colTime = [0] * (N + 1)
    colVal = [0] * (N + 1)

    # Initially, all rows/columns are time 0, value 0
    # We aggregate counts: N rows/cols at time 0 (index 1)
    fenwRowCnt.add(1, N)
    fenwColCnt.add(1, N)
    totalRowVal = 0
    totalColVal = 0

    t = 0
    out_lines = []

    for _ in range(Q):
        q = input().split()
        typ = int(q[0])
        t += 1  # current time = query index

        if typ == 1:
            # set row i to v
            i = int(q[1])
            v = int(q[2])

            old_t = rowTime[i]
            old_v = rowVal[i]

            idx_old = old_t + 1
            fenwRowCnt.add(idx_old, -1)
            fenwRowVal.add(idx_old, -old_v)
            totalRowVal -= old_v

            rowTime[i] = t
            rowVal[i] = v

            idx_new = t + 1
            fenwRowCnt.add(idx_new, 1)
            fenwRowVal.add(idx_new, v)
            totalRowVal += v

        elif typ == 2:
            # set column i to v
            i = int(q[1])
            v = int(q[2])

            old_t = colTime[i]
            old_v = colVal[i]

            idx_old = old_t + 1
            fenwColCnt.add(idx_old, -1)
            fenwColVal.add(idx_old, -old_v)
            totalColVal -= old_v

            colTime[i] = t
            colVal[i] = v

            idx_new = t + 1
            fenwColCnt.add(idx_new, 1)
            fenwColVal.add(idx_new, v)
            totalColVal += v

        elif typ == 3:
            # sum of row i
            i = int(q[1])
            tr = rowTime[i]
            vr = rowVal[i]

            # columns with last column time < tr
            cnt_col_less = fenwColCnt.sum(tr)  # times 0..tr-1 (indices 1..tr)

            # sum of column values with time <= tr
            sum_col_le = fenwColVal.sum(tr + 1)  # times 0..tr (indices 1..tr+1)

            # columns with time > tr
            sum_cols_gt = totalColVal - sum_col_le

            row_sum = vr * cnt_col_less + sum_cols_gt
            out_lines.append(str(row_sum))

        else:  # typ == 4
            # sum of column i
            i = int(q[1])
            tc = colTime[i]
            vc = colVal[i]

            # rows with last row time < tc
            cnt_row_less = fenwRowCnt.sum(tc)  # times 0..tc-1

            # sum of row values with time <= tc
            sum_row_le = fenwRowVal.sum(tc + 1)

            # rows with time > tc
            sum_rows_gt = totalRowVal - sum_row_le

            col_sum = vc * cnt_row_less + sum_rows_gt
            out_lines.append(str(col_sum))

    sys.stdout.write("\n".join(out_lines))


if __name__ == "__main__":
    main()
