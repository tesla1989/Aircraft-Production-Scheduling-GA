# Aircraft Production Scheduling Optimisation Using Genetic Algorithms

## Project Overview

This project explores the application of Genetic Algorithms (GA) to optimise aircraft production scheduling in a multi-stage manufacturing environment.

The objective is to minimise the total production makespan by identifying an efficient aircraft processing sequence.

## Problem Definition

Each aircraft passes through three production stations:

1. Fuselage
2. Wings
3. Engines

Each station can process only one aircraft at a time, while different stations can operate simultaneously.

The processing times are simulated for educational and experimental purposes.

## Genetic Algorithm Methodology

The algorithm implements the following evolutionary optimisation techniques:

- Random initial population generation
- Makespan calculation
- Fitness evaluation
- Tournament selection
- Order-preserving crossover
- Swap mutation
- Elitism
- Fitness convergence visualisation
- Early termination

The fitness function is defined as:

**Fitness = 1 / (1 + Makespan)**

## Project Development

### Version 1 — Initial Implementation

- Three aircraft
- Six possible production sequences
- Fixed population size of six
- 100 generations
- Fitness convergence visualisation

### Version 2 — Scalable Implementation

- Ten aircraft
- 3,628,800 possible production sequences
- Configurable population size
- Dynamic chromosome length
- Early termination based on a target makespan
- Fitness history and performance monitoring

## Results

| Parameter | Version 1 | Version 2 |
|---|---:|---:|
| Aircraft | 3 | 10 |
| Population size | 6 | 50 |
| Best observed makespan | 15 | 47 |
| Best observed fitness | 0.062500 | 0.020833 |

The ten-aircraft experiment demonstrated the algorithm's ability to discover improved production schedules through successive generations.

## Technologies

- Python
- Matplotlib
- Genetic Algorithms
- Evolutionary Computation
- Production Scheduling Optimisation

## Installation

Install the required Python library:

```bash
pip install matplotlib
```

Run the desired version:

```bash
python3 GA_V1.py
```

or:

```bash
python3 GA_V2.py
```

## Future Development

- Automated performance evaluation
- Mutation rate optimisation
- Tournament size optimisation
- Crossover method comparison
- Dynamic theoretical lower-bound calculation
- Production schedule visualisation using Gantt charts
- Larger manufacturing scheduling problems

## Author

Mamdouh Al-Maitah

Engineering | Manufacturing Optimisation | Artificial Intelligence | Python

This project is part of an ongoing exploration of artificial intelligence and evolutionary optimisation techniques applied to engineering problems.
