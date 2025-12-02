import sys

def main():
    input = sys.stdin.readline

    N = int(input().strip())
    s = input().strip()

    # 1. Parse old grades into normalized tokens (e.g., 'A' -> 'A0')
    grades = []
    i = 0
    L = len(s)
    while i < L and len(grades) < N:
        ch = s[i]  # must be 'A', 'B', or 'C'
        if i + 1 < L and s[i + 1] in '+-0':
            grades.append(ch + s[i + 1])
            i += 2
        else:
            # 'A', 'B', 'C' alone -> treat as 'A0', 'B0', 'C0'
            grades.append(ch + '0')
            i += 1

    # 2. Predefine sets for rule checks
    C_grp = {'C+', 'C0', 'C-'}
    B0_Bminus = {'B0', 'B-'}
    Aminus_Bplus = {'A-', 'B+'}
    B0_Bminus_C_grp = B0_Bminus | C_grp
    prev_for_A0_E = {'A-', 'B+', 'B0', 'B-', 'C+', 'C0', 'C-'}

    # 3. Convert to new grades
    res = []
    for idx, cur in enumerate(grades):
        if cur in C_grp:
            # 평어가 C+, C0, C- 가운데 하나이면, 새로운 평어는 B
            res.append('B')

        elif cur in B0_Bminus:
            # 평어가 B0, B- 가운데 하나이면
            if idx == 0 or grades[idx - 1] in C_grp:
                # 첫 학기이거나 이전 학기의 평어가 C계열이면 D
                res.append('D')
            else:
                # 이전 학기의 평어가 A+, A0, A-, B+, B0, B- 가운데 하나이면 B
                res.append('B')

        elif cur in Aminus_Bplus:
            # 평어가 A-, B+ 가운데 하나이면
            if idx == 0 or grades[idx - 1] in B0_Bminus_C_grp:
                # 첫 학기이거나 이전 학기의 평어가 B0, B-, C계열이면 P
                res.append('P')
            else:
                # 이전 학기의 평어가 A+, A0, A-, B+ 가운데 하나이면 D
                res.append('D')

        elif cur == 'A0':
            # 평어가 A0이면
            if idx == 0 or grades[idx - 1] in prev_for_A0_E:
                # 첫 학기이거나 이전 학기의 평어가
                # A-, B+, B0, B-, C계열이면 E
                res.append('E')
            else:
                # 이전 학기의 평어가 A+, A0 가운데 하나이면 P
                res.append('P')

        else:  # cur == 'A+'
            # 평어가 A+이면 새로운 평어는 E
            res.append('E')

    print(''.join(res))


if __name__ == "__main__":
    main()
