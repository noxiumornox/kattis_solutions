friends, meal = map(int,input().strip().split())
cost = []
for _ in range(meal):
    cost.append(int(input().strip()))

maths = sum(cost) % friends
print(1 if maths is 0 else 0)
