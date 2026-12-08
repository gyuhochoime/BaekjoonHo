import sys
sys.set_int_max_str_digits(0)
n, m = map(int, sys.stdin.readline().split())
a = int(sys.stdin.readline())
b = int(sys.stdin.readline())
print(a * b)