import sys
a, b, c = map(int, sys.stdin.readline().split())
d, e, f = map(int, sys.stdin.readline().split())
n = a * 3 + b * 20 + c * 120
m = d * 3 + e * 20 + f * 120
if n > m:
    print("Max")
elif n < m:
    print("Mel")
else:
    print("Draw")