
import numpy as np
import matplotlib.pyplot as plt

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


# ========================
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

