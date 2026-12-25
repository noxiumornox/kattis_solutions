import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

line = int(line) + 1
for i in range(1,line):
    print(i)
