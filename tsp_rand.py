import random
import matplotlib.pyplot as plt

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

