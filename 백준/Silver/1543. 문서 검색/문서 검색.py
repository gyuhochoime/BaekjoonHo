import sys
arr = sys.stdin.readline().rstrip()
s = sys.stdin.readline().rstrip()
ja = len(s)
cnt = 0
i = 0
while i < len(arr):
    if arr[i:i+ja] == s:
        cnt += 1
        i += ja
    else:
        i += 1
print(cnt)