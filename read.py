import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    # Example: two integers per line (like "A Different Problem")
    a, b = map(int, line.split())
    print(abs(a - b))

