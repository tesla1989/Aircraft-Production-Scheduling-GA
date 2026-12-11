import random
import matplotlib.pyplot as plt
import statistics
import time
import pandas as pd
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
num_experiments = 1000


def run_experiments():
    execution_time_results = []
    makespan_results = []
    fitness_results = []
    generation_results = []
    successful_runs = 0
    for _ in range(num_experiments):
        start_time = time.perf_counter()
        (
            best_chromosome,
            best_fitness_history,
            average_fitness_history,
            best_fitness,
            best_makespan,
            final_generation
        ) = run_ga()
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        execution_time_results.append(execution_time)
        makespan_results.append(best_makespan)
        fitness_results.append(best_fitness)
        generation_results.append(final_generation)
    min_time = min(execution_time_results)
    max_time = max(execution_time_results)
    avg_time = sum(execution_time_results) / len(execution_time_results)
    min_generations = min(generation_results)
    max_generations = max(generation_results)
    avg_generations = sum(generation_results) / len(generation_results)
    mean_generations = statistics.mean(generation_results)
    median_generations = statistics.median(generation_results)
    stdev_generations = statistics.stdev(generation_results)
    for makespan in makespan_results:
        if makespan <= target_makespan:
            successful_runs += 1
    success_rate = (successful_runs / num_experiments) * 100
    # print("Success rate:", success_rate, "%")
    # print(f"Minimum execution time: {min_time:.4f} seconds")
    # print(f"Maximum execution time: {max_time:.4f} seconds")
    # print(f"Average execution time: {avg_time:.4f} seconds")
    # print(f"Minimum generations: {min_generations}")
    # print(f"Maximum generations: {max_generations}")
    # print(f"Average generations: {avg_generations}")
    # print(f"Mean generations: {mean_generations}")
    # print(f"Median generations: {median_generations}")
    # print(f"Standard deviation of generations: {stdev_generations}")
    return {
        "success_rate": success_rate,
        "mean_generations": mean_generations,
        "avg_time": avg_time
    }
def run_ga():
    population = set()
    generation = 0
    best_fitness_history = []
    average_fitness_history = []
    while len(population) < population_size:
        chromosome = aircraft.copy()
        random.shuffle(chromosome)
        population.add(tuple(chromosome))
    population = [list(chromosome) for chromosome in population]
    best_chromosome = max(population, key=calculate_fitness)
    best_fitness = calculate_fitness(best_chromosome)
    best_fitness_history.append(best_fitness)
    average_fitness_history.append(average_fitness(population))
    while generation < num_generations and calculate_makespan(best_chromosome) > target_makespan:
        population = new_generation(population)
        generation += 1
        best_chromosome = max(population, key=calculate_fitness)
        best_fitness = calculate_fitness(best_chromosome)
        avr_fitness = average_fitness(population)
        best_fitness_history.append(best_fitness)
        average_fitness_history.append(avr_fitness)
    return (
        best_chromosome,
        best_fitness_history,
        average_fitness_history,
        best_fitness,
        calculate_makespan(best_chromosome),
        generation
    )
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

all_results = []
# print("Makespan results:", makespan_results)
# print("Fitness results:", fitness_results)
# print("Generation results:", generation_results)
mutation_rates = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]

for rate in mutation_rates:
    mutation_rate = rate
    results = run_experiments()
    results["mutation_rate"] = rate
    all_results.append(results)
    # print(f"\nMutation rate: {mutation_rate}")
    # print(results)
df = pd.DataFrame(all_results)

df = df.sort_values(
    by=["success_rate", "mean_generations"],
    ascending=[False, True]
)
df = df.reset_index(drop=True)
print(df)
# print("Minimum generations:", min_generations)
# print("Maximum generations:", max_generations)
# print("Average generations:", avg_generations)
# # generations = range(len(best_fitness_history))
# print("Final population:", population)
# plt.plot(generations, best_fitness_history, label='Best Fitness')
# plt.plot(generations, average_fitness_history, label='Average Fitness')
# plt.xlabel('Generation')
# plt.ylabel('Fitness')
# plt.title('Genetic Algorithm Fitness over Generations')
# plt.legend()
# plt.grid()
# print("Best sequence:", best_chromosome)
# print("Best makespan:", calculate_makespan(best_chromosome))
# plt.show()