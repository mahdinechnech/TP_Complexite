from itertools import permutations
import random
import matplotlib.pyplot as plt
import numpy as np

weights = [
    [0,360,390,500,470,220,180,430,110,600,450,320],
    [360,0,680,820,170,540,520,720,390,450,620,650],
    [390,680,0,160,500,130,230,120,310,420,210,270],
    [500,820,160,0,650,270,350,180,430,550,260,190],
    [470,170,500,650,0,400,560,570,420,520,580,650],
    [220,540,130,270,400,0,120,160,190,480,250,220],
    [180,520,230,350,560,120,0,280,100,530,370,150],
    [430,720,120,180,570,160,280,0,350,390,100,300],
    [110,390,310,430,420,190,100,350,0,570,390,230],
    [600,450,420,550,520,480,530,390,570,0,300,600],
    [450,620,210,260,580,250,370,100,390,300,0,350],
    [320,650,270,190,650,220,150,300,230,600,350,0]
]

adj = np.array([
    [0,360,390,500,470,220,180,430,110,600,450,320],
    [360,0,680,820,170,540,520,720,390,450,620,650],
    [390,680,0,160,500,130,230,120,310,420,210,270],
    [500,820,160,0,650,270,350,180,430,550,260,190],
    [470,170,500,650,0,400,560,570,420,520,580,650],
    [220,540,130,270,400,0,120,160,190,480,250,220],
    [180,520,230,350,560,120,0,280,100,530,370,150],
    [430,720,120,180,570,160,280,0,350,390,100,300],
    [110,390,310,430,420,190,100,350,0,570,390,230],
    [600,450,420,550,520,480,530,390,570,0,300,600],
    [450,620,210,260,580,250,370,100,390,300,0,350],
    [320,650,270,190,650,220,150,300,230,600,350,0]
])

matrix = np.array([
    [0,360,390,500,470,220,180,430,110,600,450,320],
    [360,0,680,820,170,540,520,720,390,450,620,650],
    [390,680,0,160,500,130,230,120,310,420,210,270],
    [500,820,160,0,650,270,350,180,430,550,260,190],
    [470,170,500,650,0,400,560,570,420,520,580,650],
    [220,540,130,270,400,0,120,160,190,480,250,220],
    [180,520,230,350,560,120,0,280,100,530,370,150],
    [430,720,120,180,570,160,280,0,350,390,100,300],
    [110,390,310,430,420,190,100,350,0,570,390,230],
    [600,450,420,550,520,480,530,390,570,0,300,600],
    [450,620,210,260,580,250,370,100,390,300,0,350],
    [320,650,270,190,650,220,150,300,230,600,350,0]
])


dist_matrix = [
    [0,360,390,500,470,220,180,430,110,600,450,320],
    [360,0,680,820,170,540,520,720,390,450,620,650],
    [390,680,0,160,500,130,230,120,310,420,210,270],
    [500,820,160,0,650,270,350,180,430,550,260,190],
    [470,170,500,650,0,400,560,570,420,520,580,650],
    [220,540,130,270,400,0,120,160,190,480,250,220],
    [180,520,230,350,560,120,0,280,100,530,370,150],
    [430,720,120,180,570,160,280,0,350,390,100,300],
    [110,390,310,430,420,190,100,350,0,570,390,230],
    [600,450,420,550,520,480,530,390,570,0,300,600],
    [450,620,210,260,580,250,370,100,390,300,0,350],
    [320,650,270,190,650,220,150,300,230,600,350,0]
]   








# ======= Brute force ==========

def path_cost(mat, seq):
    size = len(seq)
    return sum(mat[seq[idx]][seq[(idx + 1) % size]] for idx in range(size))


num_cities = len(weights)
opt_path = list(range(num_cities))
opt_cost = path_cost(weights, opt_path)
progress = [opt_cost]

for rest in permutations(range(1, num_cities)):
    if rest[0] > rest[-1]:
        continue
    cand_cost = weights[0][rest[0]] + weights[rest[-1]][0]
    for k in range(num_cities - 2):
        cand_cost += weights[rest[k]][rest[k + 1]]
    if cand_cost < opt_cost:
        opt_cost = cand_cost
        opt_path = [0] + list(rest)
        progress.append(opt_cost)

print(opt_path, opt_cost)

plt.plot(progress, marker="o")
plt.title("Brute Force")
plt.xlabel("Improvement step")
plt.ylabel("Cost")
plt.grid(True)
plt.show()







# ======= greedy ==========

def calc_cost(mat, tour):
    n = len(tour)
    return sum(mat[tour[k]][tour[(k + 1) % n]] for k in range(n))


def nearest_unvisited(mat, city, remaining):
    return min(remaining, key=lambda target: mat[city][target])


steps_cost = []
path = [0]
remaining = set(range(1, len(adj)))
running = 0

while remaining:
    pick = nearest_unvisited(adj, path[-1], remaining)
    running += adj[path[-1]][pick]
    path.append(pick)
    remaining.remove(pick)
    steps_cost.append(running)

running += adj[path[-1]][path[0]]
steps_cost.append(running)

final_cost = calc_cost(adj, path)
print(path, final_cost)

plt.plot(steps_cost, marker="o")
plt.title("Greedy")
plt.xlabel("Step")
plt.ylabel("Cost")
plt.grid(True)
plt.show()





# ============ LS ============

def two_opt_swap(route):
    left, right = sorted(np.random.choice(len(route), size=2, replace=False))
    neighbor = list(route)
    neighbor[left:right + 1] = neighbor[left:right + 1][::-1]
    return neighbor


def tour_distance(mat, route):
    n = len(route)
    return sum(mat[route[k]][route[(k + 1) % n]] for k in range(n))


def start_route(n):
    return [idx for idx in range(n)]


trace = []
max_steps = 2000

curr_route = start_route(len(matrix))
curr_cost = tour_distance(matrix, curr_route)

step = 0
while step < max_steps:
    new_route = two_opt_swap(curr_route)
    new_cost = tour_distance(matrix, new_route)

    if new_cost < curr_cost:
        curr_route, curr_cost = new_route, new_cost
    trace.append(curr_cost)
    step += 1

print(curr_route, curr_cost)

plt.plot(trace)
plt.title("Local Search")
plt.xlabel("Iterations")
plt.ylabel("Cost")
plt.grid(True)
plt.show()





# ========= rand ==============

def random_tour(size):
    return random.sample(range(size), size)


def route_length(mat, route):
    total = 0
    size = len(route)
    for idx in range(size):
        total += mat[route[idx]][route[(idx + 1) % size]]
    return total


# =======================
nb_iterations = 10000
num_nodes = len(dist_matrix)

best_route = random_tour(num_nodes)
best_len = route_length(dist_matrix, best_route)
history = []

step = 0
while step < nb_iterations:
    candidate = random_tour(num_nodes)
    cand_len = route_length(dist_matrix, candidate)

    if cand_len < best_len:
        best_len = cand_len
        best_route = candidate
        history.append(best_len)

    step += 1

print("best solution found :", best_route, "\n Cost :", best_len)

plt.plot(history, marker="o")
plt.title("Random Search")
plt.xlabel("Improvement step")
plt.ylabel("Cost")
plt.grid(True)
plt.show()

