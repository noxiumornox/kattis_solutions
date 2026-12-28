import sys

r = 1
for line in sys.stdin:
    r *= int(line)
print(r)
