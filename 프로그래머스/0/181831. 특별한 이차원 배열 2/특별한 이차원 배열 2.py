def solution(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            else:
                if arr[i][j] != arr[j][i]:
                    return 0
    else:
        return 1