import sys
n = int(sys.stdin.readline())
m = 7 + 7 * (n - 1)
print(2024 + m // 12, m % 12 + 1)