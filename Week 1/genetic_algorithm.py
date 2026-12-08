import random
TOTAL_CPU = 10
importance = [5, 8, 3]
def fitness(solution):
    total = sum(solution)
    if total > TOTAL_CPU:
        return 0
    score = 0
    for i in range(3):
        score = score + solution[i] * importance[i]
    return score
population = []
for i in range(6):
    solution = []
    for j in range(3):
        cpu = random.randint(0, 5)
        solution.append(cpu)
    population.append(solution)
for generation in range(20):
    population.sort(key=fitness, reverse=True)
    parent1 = population[0][:]
    parent2 = population[1][:]
    child = [
        parent1[0],
        parent2[1],
        parent1[2]
    ]
    i = random.randint(0, 2)
    child[i] = random.randint(0, 5)
    if sum(child) <= TOTAL_CPU:
        population[-1] = child
best = max(population, key=fitness)
print("\nApplication Resource Allocation")
print("--------------------------------")
print("Browser CPU:", best[0])
print("Database CPU:", best[1])
print("Email CPU:", best[2])
print("--------------------------------")
print("Total CPU:", sum(best))
print("Fitness Score:", fitness(best))