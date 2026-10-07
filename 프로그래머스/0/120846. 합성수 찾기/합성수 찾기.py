def solution(n):
    answer = 0
    for i in range(1, n + 1):
        a = i
        cnt = 1
        for j in range(2, n // 2 + 1):
            while a % j == 0:
                a //= j
                cnt += 1
            if cnt >= 3:
                answer += 1
                break
    return answer