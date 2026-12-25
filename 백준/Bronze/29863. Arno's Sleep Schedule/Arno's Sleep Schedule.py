import sys
a = int(sys.stdin.readline())
b = int(sys.stdin.readline())
if a > b:
    print(24 - a + b)
else:
    print(b - a)