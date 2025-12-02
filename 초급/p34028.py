import sys
from datetime import date

def is_leap(year: int) -> bool:
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

def main():
    A, B, C = map(int, sys.stdin.read().split())
    debut = date(2015, 1, 16)
    now = date(A, B, C)

    count = 0

    # Winters: start at year sy-12-01, end at (sy+1)-02-(28/29)
    for sy in range(2014, A + 1):
        start = date(sy, 12, 1)
        fy = sy + 1
        last_feb = 29 if is_leap(fy) else 28
        end = date(fy, 2, last_feb)
        if not (end < debut or start > now):
            count += 1

    # Springs, summers, autumns from 2015 to A
    for y in range(2015, A + 1):
        # Spring: 3/1 - 5/31
        s, e = date(y, 3, 1), date(y, 5, 31)
        if not (e < debut or s > now):
            count += 1

        # Summer: 6/1 - 8/31
        s, e = date(y, 6, 1), date(y, 8, 31)
        if not (e < debut or s > now):
            count += 1

        # Autumn: 9/1 - 11/30
        s, e = date(y, 9, 1), date(y, 11, 30)
        if not (e < debut or s > now):
            count += 1

    print(count)

if __name__ == "__main__":
    main()
