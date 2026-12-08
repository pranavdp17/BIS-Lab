import random
food = {
    "Rice": (200, 4),
    "Egg": (80, 6),
    "Milk": (120, 8),
    "Chicken": (250, 30),
    "Apple": (60, 0)
}
def fitness(diet):
    calories = sum(food[x][0] for x in diet)
    protein = sum(food[x][1] for x in diet)
    return abs(600 - calories) - protein * 2
population = [
    random.choices(list(food.keys()), k=3)
    for _ in range(10)
]
for generation in range(20):
    population.sort(key=fitness)
    best = population[:5]
    new_population = best.copy()
    while len(new_population) < 10:
        p1, p2 = random.sample(best, 2)
        child = p1[:2] + p2[2:]
        child[random.randint(0, 2)] = random.choice(list(food.keys()))
        new_population.append(child)
    population = new_population
best_diet = min(population, key=fitness)
print("Optimised Diet:", best_diet)
print("Total Calories:", sum(food[x][0] for x in best_diet))
print("Total Protein:", sum(food[x][1] for x in best_diet))