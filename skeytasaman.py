import fileinput
x = []
for line in fileinput.input():
    x.append(str(line.strip()))

print(''.join(x))
