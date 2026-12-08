import random
import matplotlib.pyplot as plt
target_makespan = 47
generation = 0
num_generations = 100
population_size = 50
Parent_Num = 2
mutation_rate = 0.2
random.seed(42)
best_fitness_history = []
average_fitness_history = []
population = set()
processing_times = {
    "A1": [4, 3, 2],
    "A2": [2, 5, 3],
    "A3": [3, 2, 4],
    "A4": [6, 4, 3],
    "A5": [5, 7, 2],
    "A6": [3, 6, 5],
    "A7": [7, 3, 4],
    "A8": [4, 5, 6],
    "A9": [2, 4, 7],
    "A10": [6, 2, 5]

}
aircraft = list(processing_times.keys())

def average_fitness(population):
    total_fitness = 0
    for chromosome in population:
        total_fitness += calculate_fitness(chromosome)
    return (total_fitness/len(population))
def new_generation(population):
    new_population = []
    new_population.append(max(population, key=calculate_fitness)[:])
    while len(new_population) < len(population):
        X = parent(population, Parent_Num)
        parent1 = X[0][:]
        parent2 = X[1][:]
        newchild = crossover(parent1, parent2)
        if random.random() < mutation_rate:
            newchild = mutation(newchild)
        new_population.append(newchild)
    return new_population

def mutation(child):
    points = random.sample(range(len(child)), 2)
    child[points[0]],child[points[1]] = child[points[1]],child[points[0]]
    return child

def crossover(parent1, parent2):
    point = random.randint(0, len(parent1) - 1)
    child = [None] * len(parent1)
    child[point] = parent1[point]
    for aircraft in parent2:
     if aircraft not in child:
        position = child.index(None)
        child[position]= aircraft
    return child


def parent(population, Parent_Num):
    parents = [
        selection(population)
        for _ in range(Parent_Num)
    ]

    return parents


def selection(population):

    selecta = random.sample(population, 3)

    winner = max(
        selecta,
        key=calculate_fitness
    )

    return winner


def calculate_fitness(chromosome):

    makespan = calculate_makespan(chromosome)

    fitness = 1 / (1 + makespan)

    return fitness


def calculate_makespan(chromosome):

    num_aircraft = len(chromosome)

    num_stations = len(processing_times[chromosome[0]])

    completion = [
        [0] * num_stations
        for _ in range(num_aircraft)
    ]

    for i in range(num_aircraft):

        aircraft_name = chromosome[i]

        for j in range(num_stations):

            processing_time = processing_times[aircraft_name][j]

            previous_aircraft = (
                completion[i-1][j] if i > 0 else 0
            )

            previous_station = (
                completion[i][j-1] if j > 0 else 0
            )

            completion[i][j] = (
                max(previous_aircraft, previous_station)
                + processing_time
            )

    return completion[-1][-1]


while len(population) < population_size:

    chromosome = aircraft.copy()

    random.shuffle(chromosome)

    population.add(tuple(chromosome))


# Convert tuples back into lists

population = [
    list(chromosome)
    for chromosome in population
]


# print("Initial Population:")

# for i, chromosome in enumerate(population):

#     print(f"Chromosome {i+1}: {chromosome}")

# for chromosome in population:

#     test_chromosom = chromosome

#     print(chromosome)
# X = parent(population, Parent_Num)

# parent1 = X[0][:]

# parent2 = X[1][:]

# print("new perent", parent1, parent2)
# child= crossover(parent1, parent2)
# print(child)
# if calculate_fitness(child) > calculate_fitness(parent1):
#     print("Child is better")
# if random.random() < mutation_rate:
#     child = mutation(child)
#     if calculate_fitness(child) > calculate_fitness(parent1):
#         print("NewChild is better")
#         print("mutation", child)
# print(calculate_fitness(child))

# generation_1 = new_generation(population)
# print("Original population:", population)
# print("New population:", generation_1)
# print("Population size:", len(generation_1))
# best_chromosome_0 = max(population, key=calculate_fitness)
# best_fitness_0 = calculate_fitness(best_chromosome_0)
# best_chromosome_1 = max(generation_1, key=calculate_fitness)
# best_fitness_1 = calculate_fitness(best_chromosome_1)
# print(best_chromosome_0,best_fitness_0,best_chromosome_1,best_fitness_1)
# print("Generation 0 average:", average_fitness(population))
# print("Generation 1 average:", average_fitness(generation_1))
# Evaluate the initial population
best_chromosome = max(population, key=calculate_fitness)
best_fitness = calculate_fitness(best_chromosome)
best_fitness_history.append(best_fitness)
average_fitness_history.append(average_fitness(population))
print("Generation 0:", best_chromosome, best_fitness)
print("Generation 0 average:", average_fitness(population))

while generation < num_generations and calculate_makespan(best_chromosome) > target_makespan:

    population = new_generation(population)
    generation += 1

    best_chromosome = max(population, key=calculate_fitness)
    best_fitness = calculate_fitness(best_chromosome)
    avr_fitness = average_fitness(population)

    best_fitness_history.append(best_fitness)
    average_fitness_history.append(avr_fitness)

    print(f"Generation {generation}: Best Fitness: {best_fitness}")
    print(f"Generation {generation} average: {avr_fitness}")
generations = range(len(best_fitness_history))
print("Final population:", population)
plt.plot(generations, best_fitness_history, label='Best Fitness')
plt.plot(generations, average_fitness_history, label='Average Fitness')
plt.xlabel('Generation')
plt.ylabel('Fitness')
plt.title('Genetic Algorithm Fitness over Generations')
plt.legend()
plt.grid()
print("Best sequence:", best_chromosome)
print("Best makespan:", calculate_makespan(best_chromosome))
plt.show()