import sys
a, b, c, d, e = map(int, sys.stdin.readline().split())
f, g, h, i, j = map(int, sys.stdin.readline().split())
lt = rt = 0
lt = a * 6 + b * 3 + c * 2 + d * 1 + e * 2
rt = f * 6 + g * 3 + h * 2 + i * 1 + j * 2
print(lt, rt)