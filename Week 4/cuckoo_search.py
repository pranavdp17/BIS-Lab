import random
import math
import matplotlib.pyplot as plt
def fitness(angle):
    return 100 * math.cos(math.radians(angle - 30))
n = 5
nests = [random.uniform(0, 90) for i in range(n)]
best = max(nests, key=fitness)
best_values = []
for i in range(50):
    for j in range(n):
        new_nest = nests[j] + random.uniform(-10, 10)
        new_nest = max(0, min(90, new_nest))
        if fitness(new_nest) > fitness(nests[j]):
            nests[j] = new_nest
    best = max(nests, key=fitness)
    best_values.append(fitness(best))
print("Best Solar Panel Angle:", round(best, 2), "degrees")
print("Maximum Energy:", round(fitness(best), 2))
plt.plot(best_values)
plt.xlabel("Iterations")
plt.ylabel("Solar Energy")
plt.title("Cuckoo Search - Solar Panel Optimization")
plt.show()