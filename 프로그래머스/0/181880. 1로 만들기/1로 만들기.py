def solution(num_list):
    answer = 0
    for i in num_list:
        num = i
        cnt = 0
        while num > 1:
            if num % 2 == 0:
                num //= 2
                cnt += 1
            elif num % 2 == 1:
                num = (num - 1) // 2
                cnt += 1
        answer += cnt
    return answer