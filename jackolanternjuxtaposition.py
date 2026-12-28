import fileinput
r = 1
for line in fileinput.input():
    r *= int(line.strip())
print(r)
