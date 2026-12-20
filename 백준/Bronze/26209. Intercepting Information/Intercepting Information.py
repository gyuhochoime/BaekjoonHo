import sys
arr = list(map(int, sys.stdin.readline().split()))
if 9 in arr:
    print("F")
else:
    print("S")